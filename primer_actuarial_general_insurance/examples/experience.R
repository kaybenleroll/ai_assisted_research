# sync:begin experience-ledger
# Synthetic dated ledger and pricing checks; money is in pounds.

# Compare what was known at each valuation before drawing conclusions about the
# rate.

library(dplyr)
library(tibble)

start <- as.Date("2024-01-01")
end <- as.Date("2025-01-01") # end exclusive
policies <- tibble(n = 1000, start = start, end = end)
claims <- tibble(
  n = c(100, 1), occurrence = as.Date(c("2024-03-01", "2024-12-20")),
  report = as.Date(c("2024-03-05", "2025-01-10")),
  payment = as.Date(c("2024-06-01", "2025-02-01")),
  paid = c(4000, 10000), case = c(1000, 30000)
)

stopifnot(
  all(policies$n > 0), all(policies$start < policies$end),
  all(claims$n > 0), all(claims$occurrence <= claims$report),
  all(claims$report <= claims$payment), all(claims$paid >= 0),
  all(claims$case >= 0)
)
# Convert covered days to policy-years before calculating a rate.
exposure <- sum(
  policies$n * as.numeric(policies$end - policies$start) /
    as.numeric(end - start)
)
snapshot <- function(valuation) {
  if (!(valuation %in% as.Date(c("2024-12-31", "2025-02-01")))) {
    stop("only the two stipulated valuation dates are supported")
  }
  totals <- claims |>
    filter(occurrence >= start, occurrence < end, report <= valuation) |>
    mutate(
      paid_to_date = n * if_else(payment <= valuation, paid, 0),
      case_total = n * case
    ) |>
    summarise(
      count = sum(n), paid = sum(paid_to_date),
      incurred = paid + sum(case_total)
    )
  unlist(totals, use.names = TRUE)
}
old <- snapshot(as.Date("2024-12-31"))
updated <- snapshot(as.Date("2025-02-01"))

# Compare information available at the two valuation dates.

print("Valuation snapshots (count, paid and incurred):")
print(list(december = old, february = updated))

stopifnot(inherits(
  try(snapshot(as.Date("2025-01-15")), silent = TRUE), "try-error"
))

stopifnot(
  exposure == 1000, all(old == c(100, 400000, 500000)),
  all(updated == c(101, 410000, 540000))
)

# Hold the selected factor fixed to isolate the changed snapshot.
gross_rate <- function(incurred, factor = 1.2) {
  ((incurred * factor - 300000) * 1.05 + 210000) / exposure / .70
}

print(list(gross_rates = c(
  old = gross_rate(old["incurred"]),
  updated = gross_rate(updated["incurred"])
)))

# Verify the fixed-factor comparison.
stopifnot(
  abs(gross_rate(old["incurred"]) - 750) < 1e-8,
  abs(gross_rate(updated["incurred"]) - 822) < 1e-8
)

# Hypothetical 1.1 factor gives 594000 ultimate and a 741 rate.

stopifnot(abs(gross_rate(updated["incurred"], 1.1) - 741) < 1e-8)
# Bring historical premium to current rates before comparing it with the
# indicated loss ratio.
on_level_premium <- 700000 * 1.10
loss_ratio <- 525000 / on_level_premium
change <- loss_ratio / .70 - 1

stopifnot(
  abs(change - (-2 / 77)) < 1e-10,
  abs(on_level_premium * (1 + change) / exposure - 750) < 1e-8
)

# sync:end experience-ledger
# sync:begin experience-probability
# Four equiprobable outcomes: each policy independently incurs zero or 100.
outcomes <- expand.grid(a = 0:1, b = 0:1)
losses <- 100 * (outcomes$a + outcomes$b)
mean_loss <- mean(losses)
variance <- mean((losses - mean_loss)^2)

stopifnot(
  all(sort(losses) == c(0, 100, 100, 200)), mean_loss == 100, variance == 5000,
  all(sort((losses - mean_loss)^2) == c(0, 0, 10000, 10000))
)

# Separate credibility example: blend own and complementary loss costs.
weight <- .25
own <- 600
complement <- 400

# Now use a stipulated credibility weight; this is a separate estimate.
# Blend own and complementary loss costs using that weight.
blend <- weight * own + (1 - weight) * complement

stopifnot(
  blend == 450, blend >= min(own, complement), blend <= max(own, complement),
  0 * own + 1 * complement == complement, 1 * own + 0 * complement == own
)

print(list(
  loss_ratio = loss_ratio, change = change, mean = mean_loss,
  variance = variance, blend = blend
))

# Illustrative segment rate: hand targets 857.14, 571.43 and 642.86.
segment_exposure <- 100
segment_ultimate <- 60000
current_rate <- 800
segment_cost <- segment_ultimate / segment_exposure
segment_rates <- c(segment_cost, complement, blend) / .70
segment_changes <- segment_rates / current_rate - 1

print(list(segment_rates = segment_rates, changes = segment_changes))

# Verify each segment indication.
stopifnot(
  segment_cost == own,
  all(abs(segment_rates - c(6000 / 7, 4000 / 7, 4500 / 7)) < 1e-10),
  all(abs(segment_changes - c(1 / 14, -2 / 7, -11 / 56)) < 1e-10)
)


# Count/size enumeration, independent severity draws for each count.
aggregate_paths <- tibble(
  outcome = c(0, 100, 300, 200, 400, 400, 600),
  probability = c(8 / 16, 2 / 16, 2 / 16, 1 / 16, 1 / 16, 1 / 16, 1 / 16)
)
# Keep duplicate outcomes as separate paths; each has its own probability.
outcomes <- aggregate_paths$outcome
probabilities <- aggregate_paths$probability
print(aggregate_paths)

# Verify the stated aggregate distribution.
stopifnot(
  sum(probabilities) == 1, sum(outcomes * probabilities) == 150,
  sum(probabilities[outcomes > 300]) == 3 / 16
)

# sync:end experience-probability
# sync:begin experience-tail
# Tail selection is hypothetical; values in £000.
ultimate_tail <- 90 * 1.25 * c(1, 1.1, 1.2)

stopifnot(
  all(abs(ultimate_tail - c(112.5, 123.75, 135)) < 1e-10),
  all(abs(ultimate_tail - 30 - c(82.5, 93.75, 105)) < 1e-10)
)

print(list(ultimate_tail = ultimate_tail))

# Joint conditional tail and inflation, £000; increase unpaid only.
tail_unpaid <- 90 * 1.25 * 1.1 - 30
no_tail_unpaid <- 90 * 1.25 - 30
joint_unpaid <- tail_unpaid * 1.05
inflation_only_unpaid <- no_tail_unpaid * 1.05

print(list(joint_unpaid = joint_unpaid, inflation_only = inflation_only_unpaid))

# Verify the combined sensitivity.
stopifnot(
  abs(joint_unpaid - 98.4375) < 1e-10,
  abs(joint_unpaid + 30 - 128.4375) < 1e-10,
  abs(inflation_only_unpaid - 86.625) < 1e-10,
  abs(joint_unpaid - tail_unpaid - 4.6875) < 1e-10
)
# sync:end experience-tail
