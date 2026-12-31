# sync:begin cred-sampling
# Illustrative exact sampling and recovery timing; money is £000 unless noted.

# A credibility estimate and the timing of a recovery answer different
# questions.

library(dplyr)
library(tibble)

# Loss costs in pounds per policy-year, two equally likely samples per
# population.
comparison <- function(outcomes, truth, complement = 400, weight = .25) {
  blended <- weight * outcomes + (1 - weight) * complement
  centre <- mean(blended)
  errors <- blended - truth
  bias <- centre - truth
  list(
    blended = blended, mean = centre, variance = mean((blended - centre)^2),
    errors = errors, squared_errors = errors^2, squared_deviations = (blended - centre)^2,
    bias = bias, bias_squared = bias^2, mse = mean(errors^2),
    raw_mean = mean(outcomes), raw_variance = mean((outcomes - mean(outcomes))^2),
    raw_mse = mean((outcomes - truth)^2)
  )
}
heterogeneous <- comparison(c(0, 1200), 600)
homogeneous <- comparison(c(0, 800), 400)

print(list(heterogeneous = heterogeneous, homogeneous = homogeneous))

stopifnot(
  all(heterogeneous$blended == c(300, 600)), heterogeneous$mean == 450,
  heterogeneous$variance == 22500, heterogeneous$mse == 45000,
  all((heterogeneous$blended - 450)^2 == c(22500, 22500)),
  all((heterogeneous$blended - 600)^2 == c(90000, 0)),
  all(homogeneous$blended == c(300, 500)), homogeneous$mean == 400,
  homogeneous$variance == 10000, homogeneous$mse == 10000,
  heterogeneous$raw_mse == 360000, homogeneous$raw_mse == 160000,
  heterogeneous$mse == heterogeneous$variance + (heterogeneous$mean - 600)^2
)

# sync:end cred-sampling
# sync:begin cred-cash
# A separate dated cash vignette: recoverable value is not yet available cash.
# This is a loss-only illustration, not a financial-reporting measurement.
valuation <- as.Date("2024-12-31")
payment_date <- as.Date("2025-06-01")
horizon <- as.Date("2025-12-31")
late_receipt <- as.Date("2026-03-01")

stopifnot(valuation < payment_date, payment_date <= horizon,
          horizon < late_receipt)
opening_cash <- 1000
gross_unpaid <- 200
# Track cash separately from receivables so receipt timing remains visible.
position <- function(recoverable, receipt_date, as_of) {
  stopifnot(recoverable >= 0, recoverable <= gross_unpaid, as_of >= valuation)
  paid <- if (as_of >= payment_date) gross_unpaid else 0
  collected <- if (as_of >= receipt_date) recoverable else 0
  tibble(
    cash = opening_cash - paid + collected,
    receivable = recoverable - collected,
    unpaid = gross_unpaid - paid
  )
}
# A receivable is recognised before it is collected as cash.
base_recovery <- 150
delayed_recovery <- 140
opening_base <- position(base_recovery, horizon, valuation)
opening_delayed <- position(delayed_recovery, late_receipt, valuation)

base <- position(base_recovery, horizon, horizon)
delayed <- position(delayed_recovery, late_receipt, horizon)
settled <- position(delayed_recovery, late_receipt, late_receipt)

base_total <- base$cash + base$receivable
delayed_total <- delayed$cash + delayed$receivable
allocation_difference <- base_total - delayed_total
timing_difference <- delayed$receivable
print(list(base_total = base_total, delayed_total = delayed_total,
           allocation_difference = allocation_difference, timing_difference = timing_difference))
print("Cash, receivable and unpaid by recovery scenario (£000):")
print(bind_rows(
  base = base, delayed = delayed, settled = settled, .id = "scenario"
))

print(list(opening_base = opening_base, opening_delayed = opening_delayed))

stopifnot(
  all(unlist(opening_base, use.names = FALSE) == c(1000, 150, 200)),
  all(unlist(opening_delayed, use.names = FALSE) == c(1000, 140, 200)),
  opening_base$cash + opening_base$receivable - opening_base$unpaid == 950,
  opening_delayed$cash + opening_delayed$receivable -
    opening_delayed$unpaid == 940
)
stopifnot(
  all(unlist(base, use.names = FALSE) == c(950, 0, 0)),
  all(unlist(delayed, use.names = FALSE) == c(800, 140, 0)),
  all(unlist(settled, use.names = FALSE) == c(940, 0, 0)),
  allocation_difference == 10, timing_difference == 140,
  delayed$cash + delayed$receivable == settled$cash + settled$receivable
)
positions <- bind_rows(
  base = base, delayed = delayed,
  settled = settled, .id = "scenario"
)

stopifnot(positions$cash[positions$scenario == "delayed"] == 800)
# sync:end cred-cash
