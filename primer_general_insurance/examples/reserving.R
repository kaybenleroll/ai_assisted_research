# Dated synthetic claim histories, £000; excluded expenses and recoveries.
claims <- data.frame(id = c('A1','A2','B1','B2','C1','C2'), n = c(1,1,1,1,100,1),
  occurrence = as.Date(c('2022-03-01','2022-05-01','2023-03-01','2023-05-01',
                         '2024-03-01','2024-12-20')),
  report = as.Date(c('2022-03-05','2022-05-05','2023-03-05','2023-05-05',
                    '2024-03-05','2025-01-10')))
# C1 represents 100 identical separately reported claims.
payments <- data.frame(id = c('A1','A1','A1','A2','A2','A2','B1','B1','B2','B2','C1','C2'),
  date = as.Date(c('2022-06-01','2023-06-01','2024-06-01','2022-06-01','2023-06-01','2024-06-01',
                   '2023-06-01','2024-06-01','2023-06-01','2024-06-01','2024-06-01','2025-02-01')),
  amount = c(300,80,80,100,20,20,200,80,100,20,4,10))
estimates <- data.frame(id = c('A1','A1','A1','A2','A2','A2','B1','B1','B2','B2','C1','C2'),
  date = as.Date(c('2022-12-01','2023-12-01','2024-12-01','2022-12-01','2023-12-01','2024-12-01',
                   '2023-12-01','2024-12-01','2023-12-01','2024-12-01','2024-12-01','2025-01-10')),
  amount = c(80,40,0,20,10,0,80,30,20,10,1,30))
stopifnot(!anyDuplicated(claims$id), all(claims$n > 0), all(claims$occurrence <= claims$report))
for (history in list(payments, estimates)) {
  stopifnot(!anyDuplicated(history[c('id','date')]), all(history$amount >= 0),
            all(history$id %in% claims$id),
            all(history$date >= claims$report[match(history$id, claims$id)]))
}
snapshot <- function(year, valuation) {
  selected <- claims[as.integer(format(claims$occurrence, '%Y')) == year &
                     claims$report <= valuation, ]
  count <- sum(selected$n); paid <- case <- 0
  for (i in seq_len(nrow(selected))) {
    id <- selected$id[i]; n <- selected$n[i]
    p <- payments[payments$id == id & payments$date <= valuation, ]
    e <- estimates[estimates$id == id & estimates$date <= valuation, ]
    if (nrow(e) == 0) stop('missing case estimate at valuation')
    paid <- paid + n * sum(p$amount)
    case <- case + n * e$amount[which.max(e$date)] # latest replaces prior estimates
  }
  c(count = count, paid = paid, case = case)
}
records <- data.frame(year = integer(), age = integer(), paid = numeric(), incurred = numeric())
for (year in 2022:2024) for (calendar in year:2024) {
  x <- snapshot(year, as.Date(sprintf('%d-12-31', calendar)))
  records <- rbind(records, data.frame(year = year, age = calendar-year+1,
                                       paid = unname(x['paid']),
                                       incurred = unname(x['paid'] + x['case'])))
}
stopifnot(all(records$paid == c(400,500,600,300,400,400)),
          all(records$incurred == c(500,550,600,400,440,500)),
          all(snapshot(2024, as.Date('2024-12-31')) == c(100,400,100)),
          all(snapshot(2024, as.Date('2025-02-01')) == c(101,410,130)),
          nrow(records[records$year == 2024 & records$age == 2, ]) == 0)
cell <- function(year, age, field) {
  row <- records[records$year == year & records$age == age, field]
  if (length(row) != 1) stop('missing or duplicate cell')
  row
}
link <- function(numerator, denominator) {
  if (denominator <= 0) stop('development denominator must be positive')
  numerator / denominator
}
stopifnot(inherits(try(link(1, 0), silent = TRUE), 'try-error'))
f12 <- link(cell(2022, 2, 'incurred') + cell(2023, 2, 'incurred'),
            cell(2022, 1, 'incurred') + cell(2023, 1, 'incurred'))
f23 <- link(cell(2022, 3, 'incurred'), cell(2022, 2, 'incurred'))
cdf <- f12 * f23 # tail after age 36 is stipulated to be 1
stopifnot(abs(f12 - 1.1) < 1e-10, abs(f23 - 12 / 11) < 1e-10, abs(cdf - 1.2) < 1e-10)
paid <- cell(2024, 1, 'paid'); incurred <- cell(2024, 1, 'incurred')
ultimate <- incurred * cdf; ibnr <- ultimate - incurred; unpaid <- ultimate - paid
stopifnot(abs(ultimate - 600) < 1e-8, abs(ibnr - 100) < 1e-8,
          abs(unpaid - 200) < 1e-8, abs(unpaid - (incurred - paid + ibnr)) < 1e-8)
# Prior: 1,000 policy-years at 0.65 (£000) per policy-year.
prior <- 1000 * .65
bf <- incurred + prior * (1 - 1 / cdf)
stopifnot(abs(bf - 1825 / 3) < 1e-8, abs(bf - paid - 625 / 3) < 1e-8)
# Revised case adequacy: £50k higher incurred, paid unchanged.
changed <- incurred + 50
chain_changed <- changed * cdf; bf_changed <- changed + prior * (1 - 1 / cdf)
alternative_cdf <- 1.1 # sensitivity, not a measured correction
bf_alternative <- changed + prior * (1 - 1 / alternative_cdf)
stopifnot(abs(chain_changed - 660) < 1e-8, abs(bf_changed - 1975 / 3) < 1e-8,
          abs(bf_alternative - 6700 / 11) < 1e-8, abs(bf_alternative - paid - 2300 / 11) < 1e-8)
# Separate outstanding expenses and salvage, not included in loss estimate.
expense <- 20; salvage <- 10
gross_with_expense <- unpaid + expense; net_after_salvage <- gross_with_expense - salvage
stopifnot(gross_with_expense == 220, net_after_salvage == 210)
print(list(factors = c(f12, f23), ultimate = ultimate, ibnr = ibnr, unpaid = unpaid,
           bf = bf, changed = c(chain_changed, bf_changed, bf_alternative),
           expenses_and_salvage = c(gross_with_expense, net_after_salvage)))
