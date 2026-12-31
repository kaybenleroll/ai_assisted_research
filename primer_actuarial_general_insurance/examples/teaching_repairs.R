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
initial <- mean(segments$cost)
indications <- indications |> mutate(margin = 200 - loss_cost)
print(list(initial = initial, initial_margin = 200 - initial, renewal = indications))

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

severity <- 100
losses <- c(0, severity, severity, 2 * severity)
outcomes <- tibble(p = c(.5, .25)) |>
  rowwise() |>
  mutate(
    masses = list(distribution(p)),
    expected_count = sum((0:2) * masses),
    expected_loss = expected_count * severity,
    unit_cost = expected_loss / 2,
    variance = 2 * p * (1 - p) * severity^2
  ) |>
  ungroup()
squared <- (losses - outcomes$expected_loss[outcomes$p == .5])^2
print(outcomes, width = Inf)
print(outcomes$masses)
print(list(losses = losses, squared = squared))
stopifnot(
  all(distribution(.5) == c(.25, .5, .25)),
  all(distribution(.25) == c(.5625, .375, .0625)),
  mean(squared) == outcomes$variance[outcomes$p == .5]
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

without <- recoveries(0)
with_one <- recoveries(1)
total_recovered <- sum(with_one)
net_recovered <- total_recovered - 15
expenses <- 8 + 12
gross <- 200 + expenses
after_salvage <- gross - 10
print(list(without = without, with_one = with_one, total = total_recovered,
           after_charge = net_recovered, expenses = expenses,
           unpaid_with_expenses = gross, unpaid_after_salvage = after_salvage))
stopifnot(
  all(without == c(150, 0, 0)), all(with_one == c(150, 150, 0)),
  net_recovered == 285, gross == 220, after_salvage == 210
)

# Two locations: damage and treaty amounts in £000.
# Compare two locations before applying the treaty to their combined event loss.
spatial <- function(intensities) {
  damage <- 100 * intensities * .5
  insured <- pmax(damage - 5, 0)
  event <- sum(insured)
  ceded <- min(max(event - 10, 0), 20)
  list(damage = damage, insured = insured, event = event, ceded = ceded, retained = event - ceded)
}

print(list(dispersed = spatial(c(.5, .1)), concentrated = spatial(c(.5, .5))))

# Verify both event intensity scenarios.
stopifnot(
  all(unlist(spatial(c(.5, .1))) == c(25, 5, 20, 0, 20, 10, 10)),
  all(unlist(spatial(c(.5, .5))) == c(25, 25, 20, 20, 40, 20, 20))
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
old_factor <- 1.25
new_factor <- 1.50
old_cl <- incurred * old_factor
new_cl <- incurred * new_factor
old_bf <- incurred + prior * (1 - 1 / old_factor)
new_bf <- incurred + prior * (1 - 1 / new_factor)
estimates <- c(old_cl = old_cl, old_bf = old_bf, new_cl = new_cl, new_bf = new_bf)
remaining <- estimates - paid
omitted_case <- unpaid - ibnr
print(list(ultimate = estimates, unpaid = remaining, omitted_case = omitted_case))
stopifnot(
  old_cl == 87.5, old_bf == 90, new_cl == 105,
  abs(new_bf - 310 / 3) < 1e-10,
  all(c(old_cl, old_bf, new_cl) - paid == c(47.5, 50, 65)),
  abs(new_bf - paid - 190 / 3) < 1e-10
)
historical <- 600
historical_event <- 300
prospective_event <- 200
wrong <- historical + prospective_event
corrected <- historical - historical_event + prospective_event
print(list(double_count = wrong, corrected = corrected))
stopifnot(wrong == 800, corrected == 500)

# Separate financial-purpose illustration, £000.
present_value <- 100 / 1.05
resources <- 130 - 100
requirement <- 25
coverage_ratio <- resources / requirement
print(coverage_ratio)

print(list(present_value = present_value, resources = resources,
           requirement = requirement))

# Verify the financial-purpose calculation.
stopifnot(
  abs(present_value - 2000 / 21) < 1e-10,
  resources == 30, resources / requirement == 1.2
)
# sync:end teaching_repairs-second
