# Synthetic dated ledger and pricing checks; money is in pounds.
start <- as.Date('2024-01-01'); end <- as.Date('2025-01-01') # end exclusive
policies <- data.frame(n = 1000, start = start, end = end)
claims <- data.frame(n = c(100, 1), occurrence = as.Date(c('2024-03-01', '2024-12-20')),
                     report = as.Date(c('2024-03-05', '2025-01-10')),
                     payment = as.Date(c('2024-06-01', '2025-02-01')),
                     paid = c(4000, 10000), case = c(1000, 30000))
stopifnot(all(policies$n > 0), all(policies$start < policies$end),
          all(claims$n > 0), all(claims$occurrence <= claims$report),
          all(claims$report <= claims$payment), all(claims$paid >= 0), all(claims$case >= 0))
exposure <- sum(policies$n * as.numeric(policies$end - policies$start) / as.numeric(end - start))
snapshot <- function(valuation) {
  if (!(valuation %in% as.Date(c('2024-12-31', '2025-02-01'))))
    stop('only the two stipulated valuation dates are supported')
  c <- claims[claims$occurrence >= start & claims$occurrence < end & claims$report <= valuation, ]
  paid <- sum(c$n * c$paid * (c$payment <= valuation))
  c(count = sum(c$n), paid = paid, incurred = paid + sum(c$n * c$case))
}
old <- snapshot(as.Date('2024-12-31')); updated <- snapshot(as.Date('2025-02-01'))
stopifnot(inherits(try(snapshot(as.Date('2025-01-15')), silent = TRUE), 'try-error'))
stopifnot(exposure == 1000, all(old == c(100, 400000, 500000)),
          all(updated == c(101, 410000, 540000)))
# Hold the selected factor fixed to isolate the changed snapshot.
gross_rate <- function(incurred, factor = 1.2) ((incurred * factor - 300000) * 1.05 + 210000) / exposure / .70
stopifnot(abs(gross_rate(old[3]) - 750) < 1e-8, abs(gross_rate(updated[3]) - 822) < 1e-8)
# Hypothetical 1.1 factor gives 594000 ultimate and a 741 rate.
stopifnot(abs(gross_rate(updated[3], 1.1) - 741) < 1e-8)
on_level_premium <- 700000 * 1.10
loss_ratio <- 525000 / on_level_premium; change <- loss_ratio / .70 - 1
stopifnot(abs(change - (-2 / 77)) < 1e-10,
          abs(on_level_premium * (1 + change) / exposure - 750) < 1e-8)
# Four equiprobable outcomes: each policy independently incurs zero or 100.
outcomes <- expand.grid(a = 0:1, b = 0:1)
losses <- 100 * (outcomes$a + outcomes$b)
mean_loss <- mean(losses); variance <- mean((losses - mean_loss)^2)
stopifnot(all(sort(losses) == c(0, 100, 100, 200)), mean_loss == 100, variance == 5000,
          all(sort((losses - mean_loss)^2) == c(0, 0, 10000, 10000)))
weight <- .25; own <- 600; complement <- 400
blend <- weight * own + (1 - weight) * complement
stopifnot(blend == 450, blend >= min(own, complement), blend <= max(own, complement),
          0 * own + 1 * complement == complement, 1 * own + 0 * complement == own)
print(list(exposure = exposure, old = old, updated = updated,
           rates = c(gross_rate(old[3]), gross_rate(updated[3]), gross_rate(updated[3], 1.1)),
           loss_ratio = loss_ratio, change = change, mean = mean_loss,
           variance = variance, blend = blend))
