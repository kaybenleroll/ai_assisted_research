# sync:begin model-peril
# Synthetic omitted-peril and updated-cohort examples; £000 unless noted.

# Changing the event catalogue changes the distribution even if the treaty stays
# fixed.

library(dplyr)
library(tidyr)
library(tibble)
recovery <- function(x) pmin(pmax(x - 100, 0), 150)
base <- tibble(year = c(2, 3, 4, 4, 5), loss = c(100, 300, 200, 200, 250))
# Add a peril to an existing year, preserving the rest of the catalogue.
revised <- bind_rows(base, tibble(year = 2, loss = 150))
summary_years <- function(events) {
  events |>
    mutate(ceded = recovery(loss)) |>
    group_by(year) |>
    summarise(
      maximum = max(loss), gross = sum(loss), ceded = sum(ceded),
      .groups = "drop"
    ) |>
    complete(year = 1:5, fill = list(maximum = 0, gross = 0, ceded = 0))
}
b <- summary_years(base)
r <- summary_years(revised)

print("Base annual catalogue (£000):")
print(b)
print("Revised annual catalogue (£000):")
print(r)
print("Year 2 gross and ceded values before and after the omitted peril:")
print(bind_rows(
  base = filter(b, year == 2), revised = filter(r, year == 2),
  .id = "scenario"
))

# Count each threshold on a named row for each catalogue.
thresholds <- c(0, 100, 150, 200, 250, 300, 400)
counts <- function(values, inclusive = FALSE) {
  vapply(thresholds, function(t) {
    sum(if (inclusive) values >= t else values > t)
  }, numeric(1))
}
comparison <- tibble(
  threshold = thresholds,
  base_occurrence_strict = counts(b$maximum),
  base_aggregate_strict = counts(b$gross),
  revised_occurrence_strict = counts(r$maximum),
  revised_aggregate_strict = counts(r$gross),
  base_occurrence_inclusive = counts(b$maximum, TRUE),
  base_aggregate_inclusive = counts(b$gross, TRUE),
  revised_occurrence_inclusive = counts(r$maximum, TRUE),
  revised_aggregate_inclusive = counts(r$gross, TRUE)
)
print("Exceedance counts by threshold (£000):")
print(comparison, width = Inf)

stopifnot(
  all(r$gross == c(0, 250, 300, 400, 250)), all(r$ceded == c(
    0, 50, 150, 200, 150
  )),
  mean(b$gross) == 210, mean(b$ceded) == 100, mean(r$gross) == 240,
  mean(r$ceded) == 110, sum(b$gross > 200) == 3, sum(r$gross > 200) == 4,
  sum(b$maximum > 200) == 2, sum(r$maximum > 200) == 2,
  abs((315 + mean(r$gross)) / .70 - 5550 / 7) < 1e-8,
  abs((315 + mean(r$gross - r$ceded) + 110) / .70 - 5550 / 7) < 1e-8
)


stopifnot(
  all(counts(b$maximum) == c(4, 3, 3, 2, 1, 0, 0)),
  all(counts(b$gross) == c(4, 3, 3, 3, 2, 1, 0)),
  all(counts(r$maximum) == c(4, 4, 3, 2, 1, 0, 0)),
  all(counts(r$gross) == c(4, 4, 4, 4, 2, 1, 0)),
  all(counts(b$maximum, TRUE) == c(5, 4, 3, 3, 2, 1, 0)),
  all(counts(b$gross, TRUE) == c(5, 4, 3, 3, 3, 2, 1)),
  all(counts(r$maximum, TRUE) == c(5, 4, 4, 3, 2, 1, 0)),
  all(counts(r$gross, TRUE) == c(5, 4, 4, 4, 4, 2, 1))
)

# Wilson interval for a hypothetical iid Bernoulli sample: k=3, n=5, z=1.96.
n <- 5
k <- 3
z <- 1.96
p <- k / n
centre <- (p + z^2 / (2 * n)) / (1 + z^2 / n)
half <- z * sqrt(p * (1 - p) / n + z^2 / (4 * n^2)) / (1 + z^2 / n)

stopifnot(centre - half > .230, centre - half < .232, centre + half > .882,
          centre + half < .883)

# sync:end model-peril
# sync:begin model-decision
# Historical event allocation sensitivity, keeping total ultimate and paid
# fixed.

stopifnot(
  recovery(300) == 150, recovery(240) == 140,
  200 - recovery(240) == 60, 150 - 140 == 10
)

# On 1 February the £10,000 C2 payment reduces the £1 million opening cash.
paid <- 400 + 10
incurred <- paid + 100 + 30
factor <- 1.1
event_ultimate <- 300
ultimate <- incurred * factor
unpaid <- ultimate - paid
ordinary <- (ultimate - event_ultimate) * 1.05
# Reuse the prospective catalogue, separate from the historical event.
gross_cost <- ordinary + mean(b$gross)
cost <- gross_cost - mean(b$ceded) + 110 # include treaty premium
# Over 1,000 policy-years, £000 of premium equals £ per policy-year numerically.
gross_rate <- gross_cost / .70
rate <- cost / .70
expense <- rate * .25
opening_cash <- 1000 - 10
receivable <- recovery(event_ultimate)
other <- 300
stress <- 200 - 110
# Compare full and reduced receipts on the same updated valuation basis.
trigger <- 580
february <- tibble(
  scenario = c("full", "reduced"), receipts = c(receivable, 120)
) |>
  mutate(
    net_unpaid = unpaid - receipts,
    surplus = opening_cash - net_unpaid + rate - expense - cost - stress - other,
    trigger_gap = pmax(trigger - surplus, 0)
  )
cat("February gross ultimate and gross unpaid (£000):", ultimate, unpaid, "\n")
cat("Gross and net rates (£ per policy-year):",
    round(gross_rate, 2), round(rate, 2), "\n")
cat("February receipts, net unpaid, stressed surplus and trigger gap (£000):\n")
february |>
  mutate(across(where(is.numeric), ~ round(.x, 3))) |>
  as.data.frame() |>
  print(row.names = FALSE)

stopifnot(
  all(abs(february$net_unpaid - c(34, 64)) < 1e-8),
  abs(gross_rate - 741) < 1e-8,
  abs(ultimate - 594) < 1e-8, abs(unpaid - 184) < 1e-8,
  abs(ordinary - 308.7) < 1e-8, abs(cost - 528.7) < 1e-8,
  abs(rate - 5287 / 7) < 1e-8,
  all(abs(february$surplus - c(84527, 80327) / 140) < 1e-8),
  all(abs(february$trigger_gap - c(0, 873 / 140)) < 1e-8)
)

# Explicitly simplified remaining-coverage and investment illustrations.
claims_expenses <- 100
unearned_premium <- 90
deferred_cost <- 0
provision <- max(claims_expenses - (unearned_premium - deferred_cost), 0)

stopifnot(provision == 10, max(80 - (unearned_premium - deferred_cost), 0) == 0)
asset <- 100

stopifnot(
  asset * 1.05 == 105, asset * 1.03 == 103,
  asset * 1.05 - 104 == 1, asset * 1.03 - 104 == -1
)

print(list(
  interval = c(centre - half, centre + half),
  provision = provision, future_asset_values = c(105, 103)
))
# sync:end model-decision
