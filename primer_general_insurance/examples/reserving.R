# Dated aggregate snapshots, £000; excluded expenses and recoveries.
records <- data.frame(year = c(2022, 2022, 2022, 2023, 2023, 2024),
  valuation = as.Date(c('2022-12-31', '2023-12-31', '2024-12-31',
                        '2023-12-31', '2024-12-31', '2024-12-31')),
  paid = c(400, 500, 600, 300, 400, 400), case = c(100, 50, 0, 100, 40, 100))
records$age <- as.integer(format(records$valuation, '%Y')) - records$year + 1
stopifnot(all(format(records$valuation, '%m-%d') == '12-31'), all(records$age > 0),
          all(records$paid >= 0), all(records$case >= 0),
          !anyDuplicated(records[c('year', 'age')]))
records$incurred <- records$paid + records$case
cell <- function(year, age, field) {
  row <- records[records$year == year & records$age == age, field]
  if (length(row) != 1) stop('missing or duplicate cell')
  row
}
stopifnot(all(records$incurred == c(500, 550, 600, 400, 440, 500)),
          nrow(records[records$year == 2024 & records$age == 2, ]) == 0)
f12 <- (cell(2022, 2, 'incurred') + cell(2023, 2, 'incurred')) /
       (cell(2022, 1, 'incurred') + cell(2023, 1, 'incurred'))
f23 <- cell(2022, 3, 'incurred') / cell(2022, 2, 'incurred')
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
