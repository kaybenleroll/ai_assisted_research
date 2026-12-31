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

# Replace historical catastrophe by a separate prospective allowance.
historical_event <- 300000
trend <- 1.05
future_events <- 210000
loss_share <- .70
fixed_factor <- 1.2
later_factor <- 1.1

price <- function(incurred, factor) {
  ultimate <- incurred * factor
  future_loss <- (ultimate - historical_event) * trend + future_events
  rate <- future_loss / exposure / loss_share
  list(ultimate = ultimate, future_loss = future_loss, rate = rate)
}

# Hold development fixed first, then change only the later-age selection.
december <- price(old["incurred"], fixed_factor)
february_fixed <- price(updated["incurred"], fixed_factor)
february_later <- price(updated["incurred"], later_factor)
cat("Ultimate and future loss (£), rate (£ per policy-year):\n")
selections <- bind_rows(
  December = december, February_fixed = february_fixed,
  February_later = february_later, .id = "selection"
)
print(as.data.frame(selections))

# Reconcile on-level premium to the same December prospective loss.
on_level_premium <- 700000 * 1.10
loss_ratio <- december$future_loss / on_level_premium
change <- loss_ratio / loss_share - 1
on_level_rate <- on_level_premium * (1 + change) / exposure
cat("December loss ratio, proportional change and rate:",
    loss_ratio, change, on_level_rate, "\n")

# Fixed checks for the two snapshots and the three selections.
stopifnot(
  inherits(try(snapshot(as.Date("2025-01-15")), silent = TRUE), "try-error"),
  exposure == 1000, all(old == c(100, 400000, 500000)),
  all(updated == c(101, 410000, 540000)),
  abs(december$rate - 750) < 1e-8,
  abs(february_fixed$rate - 822) < 1e-8,
  abs(february_later$rate - 741) < 1e-8,
  abs(change - (-2 / 77)) < 1e-10,
  abs(on_level_rate - december$rate) < 1e-8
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

# Blend the segment loss cost with a separate complementary estimate.
weight <- .25
segment_exposure <- 100
segment_ultimate <- 60000
segment_cost <- segment_ultimate / segment_exposure
complement <- 400

blend <- weight * segment_cost + (1 - weight) * complement
print(list(mean = mean_loss, variance = variance, blend = blend))
# Illustrative segment rate: hand targets 857.14, 571.43 and 642.86.
current_rate <- 800
segment_rates <- c(segment_cost, complement, blend) / .70
segment_changes <- segment_rates / current_rate - 1

print(list(segment_rates = segment_rates, changes = segment_changes))

# Verify each segment indication.
stopifnot(
  segment_cost == 600, blend == 450,
  blend >= min(segment_cost, complement), blend <= max(segment_cost, complement),
  0 * segment_cost + 1 * complement == complement,
  1 * segment_cost + 0 * complement == segment_cost,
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
at_last_observed_age <- 90
to_age_24 <- 1.25
before_tail <- at_last_observed_age * to_age_24
no_tail <- 1
selected_tail <- 1.1
tail_factors <- c(no_tail, selected_tail, 1.2)
paid <- 30
ultimate_tail <- before_tail * tail_factors
print(list(ultimate_tail = ultimate_tail))

# Joint conditional tail and inflation, £000; increase unpaid only.
tail_unpaid <- before_tail * selected_tail - paid
no_tail_unpaid <- before_tail * no_tail - paid
inflation <- 1.05
joint_unpaid <- tail_unpaid * inflation
inflation_only_unpaid <- no_tail_unpaid * inflation
print(list(joint_unpaid = joint_unpaid, inflation_only = inflation_only_unpaid))

stopifnot(
  all(abs(ultimate_tail - c(112.5, 123.75, 135)) < 1e-10),
  all(abs(ultimate_tail - paid - c(82.5, 93.75, 105)) < 1e-10)
)
# Verify the combined sensitivity.
stopifnot(
  abs(joint_unpaid - 98.4375) < 1e-10,
  abs(joint_unpaid + paid - 128.4375) < 1e-10,
  abs(inflation_only_unpaid - 86.625) < 1e-10,
  abs(joint_unpaid - tail_unpaid - 4.6875) < 1e-10
)
# sync:end experience-tail
