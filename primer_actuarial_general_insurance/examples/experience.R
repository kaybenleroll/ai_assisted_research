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
frequency <- old[["count"]] / exposure
severity <- december$ultimate / old[["count"]]
pure_premium <- frequency * severity
print(list(exposure = exposure, frequency = frequency, severity = severity,
           pure_premium = pure_premium))
fixed_reduction <- february_fixed$rate - february_later$rate
original_reduction <- december$rate - february_later$rate
cat("Later selection reduction from fixed and original rates (£):",
    fixed_reduction, original_reduction, "\n")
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
  frequency == 0.1, severity == 6000, pure_premium == 600,
  abs(fixed_reduction - 81) < 1e-8, abs(original_reduction - 9) < 1e-8,
  abs(december$rate - 750) < 1e-8,
  abs(february_fixed$rate - 822) < 1e-8,
  abs(february_later$rate - 741) < 1e-8,
  abs(change - (-2 / 77)) < 1e-10,
  abs(on_level_rate - december$rate) < 1e-8
)
# sync:end experience-ledger
# sync:begin experience-probability
# Four equiprobable outcomes: each policy independently incurs zero or 100.
fixed_severity <- 100
outcomes <- expand.grid(a = 0:1, b = 0:1)
losses <- fixed_severity * (outcomes$a + outcomes$b)
mean_loss <- mean(losses)
squared_deviations <- (losses - mean_loss)^2
variance <- mean(squared_deviations)
print(list(pair_losses = losses, squared_deviations = squared_deviations,
           mean_loss = mean_loss, variance = variance))

# Compare the two independent claim probabilities on the same exposure.
for (probability in c(0.5, 0.25)) {
  masses <- dbinom(0:2, size = 2, prob = probability)
  expected_count <- sum((0:2) * masses)
  expected_loss <- expected_count * fixed_severity
  print(list(claim_probability = probability, count_masses = masses,
             expected_count = expected_count, total = expected_loss,
             per_policy_year = expected_loss / 2))
}
stopifnot(
  all(sort(losses) == c(0, 100, 100, 200)), mean_loss == 100, variance == 5000,
  all(sort(squared_deviations) == c(0, 0, 10000, 10000)),
  all(masses == c(9/16, 6/16, 1/16)), expected_loss == 50
)
# Blend the segment loss cost with a separate complementary estimate.
weight <- .25
segment_exposure <- 100
segment_ultimate <- 60000
segment_cost <- segment_ultimate / segment_exposure
complement <- 400

blend <- weight * segment_cost + (1 - weight) * complement
print(list(segment_cost = segment_cost, complement = complement, blend = blend,
           bias_if_segment_true = blend - segment_cost,
           bias_if_complement_true = blend - complement))
# Illustrative segment rate: hand targets 857.14, 571.43 and 642.86.
current_rate <- 800
segment_rates <- c(segment_cost, complement, blend) / loss_share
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
sizes <- c(100, 300)
count_weights <- c(8, 4, 4)
expected_severity <- mean(sizes)
expected_count <- sum((0:2) * count_weights) / 16
paths <- list()
for (count in 0:2) {
  # The empty sequence contributes one path with zero loss.
  totals <- 0
  if (count > 0) {
    draws <- expand.grid(rep(list(sizes), count))
    totals <- rowSums(draws)
  }
  paths[[count + 1]] <- tibble(
    count = count, outcome = totals,
    probability = count_weights[count + 1] / 16 / length(totals)
  )
}
aggregate_paths <- bind_rows(paths)
print(aggregate_paths)
aggregate_prob <- aggregate_paths |>
  summarise(mass = sum(probability), .by = outcome) |>
  arrange(outcome)
aggregate_mean <- sum(aggregate_prob$outcome * aggregate_prob$mass)
exceedance <- sum(aggregate_prob$mass[aggregate_prob$outcome > 300])
print(aggregate_prob)
print(list(expected_count = expected_count, expected_severity = expected_severity,
           aggregate_mean = aggregate_mean, exceedance = exceedance))

# Verify the stated aggregate distribution.
stopifnot(
  all(aggregate_prob$outcome == c(0, 100, 200, 300, 400, 600)),
  all(aggregate_prob$mass == c(8, 2, 1, 2, 2, 1) / 16),
  sum(aggregate_prob$mass) == 1, expected_count == 0.75, expected_severity == 200,
  aggregate_mean == expected_count * expected_severity, aggregate_mean == 150,
  exceedance == 3 / 16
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
unpaid_tail <- ultimate_tail - paid
combined_factor <- to_age_24 * selected_tail
tail_difference <- unpaid_tail[3] - unpaid_tail[2]
print(list(combined_factor = combined_factor, tail_difference = tail_difference,
           ultimate_tail = ultimate_tail, unpaid_tail = unpaid_tail))

# Joint conditional tail and inflation, £000; increase unpaid only.
tail_unpaid <- before_tail * selected_tail - paid
no_tail_unpaid <- before_tail * no_tail - paid
inflation <- 1.05
joint_unpaid <- tail_unpaid * inflation
inflation_only_unpaid <- no_tail_unpaid * inflation
print(list(joint_unpaid = joint_unpaid, inflation_only = inflation_only_unpaid))
print(list(joint_ultimate = paid + joint_unpaid,
           inflation_increase = joint_unpaid - tail_unpaid))
stopifnot(abs(combined_factor - 1.375) < 1e-10, abs(tail_difference - 11.25) < 1e-10)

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
