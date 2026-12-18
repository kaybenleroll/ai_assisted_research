# sync:begin teaching_repairs-first
# Additional synthetic comparisons; pounds or £000 as labelled.

# The sections are independent illustrative decisions; do not combine their
# totals.

# Renewal mix: loss costs in pounds per policy-year.
library(dplyr)
segments <- tibble(segment = c("low", "high"), cost = c(100, 300))
renewal_mix <- tibble(
  scenario = c("old", "old", "new", "new"),
  segment = c("low", "high", "low", "high"),
  count = c(80, 20, 20, 80)
)

# Match each count to its segment before weighting the loss costs.
indications <- renewal_mix |>
  left_join(segments, by = "segment", relationship = "many-to-one") |>
  group_by(scenario) |>
  summarise(loss_cost = sum(count * cost) / sum(count), .groups = "drop")
print(indications)

# Verify the hand-worked loss costs by scenario.
old_mix <- indications |>
  filter(scenario == "old") |>
  pull(loss_cost)
new_mix <- indications |>
  filter(scenario == "new") |>
  pull(loss_cost)
stopifnot(old_mix == 140, new_mix == 260)

# Independent losses of £0 or £100 per policy.
distribution <- function(p) c((1 - p)^2, 2 * p * (1 - p), p^2)

print(list(loss_probabilities = distribution(.5)))

# Verify the probabilities and expected loss.
stopifnot(
  all(distribution(.5) == c(.25, .5, .25)),
  all(distribution(.25) == c(.5625, .375, .0625)),
  sum(c(0, 100, 200) * distribution(.5)) == 100,
  sum(c(0, 100, 200) * distribution(.25)) == 50
)

# Treaty reinstatement: event losses and recoveries in £000.
events <- c(250, 250, 250)
recoveries <- function(restorations) {
  remaining <- 150
  restored <- 0
  result <- numeric(length(events))
  for (i in seq_along(events)) {
    if (remaining == 0 && restored < restorations) {
      remaining <- 150
      restored <- restored + 1
    }
    result[i] <- min(max(events[i] - 100, 0), 150, remaining)
    remaining <- remaining - result[i]
  }
  result
}

print(list(recoveries_with_reinstatement = recoveries(1)))

# Verify the treaty and separate expense/salvage examples.

print(list(
  unpaid_with_expenses = 200 + 8 + 12,
  unpaid_after_salvage = 200 + 8 + 12 - 10
))

stopifnot(
  all(recoveries(0) == c(150, 0, 0)),
  all(recoveries(1) == c(150, 150, 0)),
  sum(recoveries(1)) - 15 == 285,
  200 + 8 + 12 == 220, 200 + 8 + 12 - 10 == 210
)

# Two locations: damage and treaty amounts in £000.
# Compare two locations before applying the treaty to their combined event loss.
spatial <- function(intensities) {
  damage <- 100 * intensities * .5
  insured <- pmax(damage - 5, 0)
  event <- sum(insured)
  ceded <- min(max(event - 10, 0), 20)
  c(damage, event, ceded, event - ceded)
}

print(list(location_damage_and_recovery = spatial(c(.5, .1))))

# Verify both event intensity scenarios.
stopifnot(
  all(spatial(c(.5, .1)) == c(25, 5, 20, 10, 10)),
  all(spatial(c(.5, .5)) == c(25, 25, 40, 20, 20))
)

# sync:end teaching_repairs-first
# sync:begin teaching_repairs-second
# Practice: 360-day exposure year; claims in £000.
exposure <- 360 / 360 + 180 / 360
paid <- 40
case <- 30
ultimate <- 100
incurred <- paid + case
ibnr <- ultimate - incurred
unpaid <- ultimate - paid

print(list(exposure = exposure, incurred = incurred, ibnr = ibnr,
           unpaid = unpaid))

# Verify the reserve calculation.
stopifnot(exposure == 1.5, incurred == 70, ibnr == 30, unpaid == 60)
# Compare methods using the same prior and paid amount (£000).
prior <- 100
old_cl <- incurred * 1.25
new_cl <- incurred * 1.5
old_bf <- incurred + prior * (1 - 1 / 1.25)
new_bf <- incurred + prior * (1 - 1 / 1.5)

stopifnot(
  old_cl == 87.5, old_bf == 90, new_cl == 105,
  abs(new_bf - 310 / 3) < 1e-10,
  all(c(old_cl, old_bf, new_cl) - paid == c(47.5, 50, 65)),
  abs(new_bf - paid - 190 / 3) < 1e-10,
  600 + 200 == 800, 600 - 300 + 200 == 500
)

# Separate financial-purpose illustration, £000.
present_value <- 100 / 1.05
resources <- 130 - 100
requirement <- 25

print(list(present_value = present_value, resources = resources,
           requirement = requirement))

# Verify the financial-purpose calculation.
stopifnot(
  abs(present_value - 2000 / 21) < 1e-10,
  resources == 30, resources / requirement == 1.2
)
# sync:end teaching_repairs-second
