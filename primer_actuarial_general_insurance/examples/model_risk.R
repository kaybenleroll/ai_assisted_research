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
proportions <- comparison |> mutate(across(-threshold, ~ .x / nrow(b)))
print(proportions, width = Inf)
ordinary_allowance <- 315
treaty_cost <- 110
loss_share <- .70
pricing <- bind_rows(base = b, revised = r, .id = "scenario") |>
  summarise(gross = mean(gross), ceded = mean(ceded), .by = scenario) |>
  mutate(retained = gross - ceded, gross_rate = (ordinary_allowance + gross) / loss_share,
         net_rate = (ordinary_allowance + retained + treaty_cost) / loss_share)
print(pricing, width = Inf)

# Wilson interval for a hypothetical iid Bernoulli sample: k=3, n=5, z=1.96.
n <- 5
k <- 3
z <- 1.96
p <- k / n
centre <- (p + z^2 / (2 * n)) / (1 + z^2 / n)
half <- z * sqrt(p * (1 - p) / n + z^2 / (4 * n^2)) / (1 + z^2 / n)

interval <- c(centre - half, centre + half)
print(list(centre = centre, half_width = half, interval = interval))
stopifnot(centre - half > .230, centre - half < .232, centre + half > .882,
          centre + half < .883)

# sync:end model-peril
# sync:begin model-decision
# Historical allocation at 31 December. Only the event selection changes.
portfolio_ultimate <- 600
portfolio_paid <- 400
event_paid <- 200
event_case <- 50
allocation <- tibble(scenario = c("base", "alternative"), event_ultimate = c(300, 240)) |>
  mutate(
    event_unpaid = event_ultimate - event_paid,
    development = event_unpaid - event_case,
    ordinary_ultimate = portfolio_ultimate - event_ultimate,
    ordinary_paid = portfolio_paid - event_paid,
    ordinary_unpaid = ordinary_ultimate - ordinary_paid,
    gross_unpaid = event_unpaid + ordinary_unpaid,
    recovery = recovery(event_ultimate),
    already_in_layer = recovery(event_paid),
    future_recovery = recovery - already_in_layer,
    # No collection yet. The paid layer remains part of the receivable.
    event_net_unpaid = event_unpaid - recovery,
    net_paid = portfolio_paid,
    net_ultimate = portfolio_ultimate - recovery,
    net_unpaid = event_net_unpaid + ordinary_unpaid
  )
print(as.data.frame(allocation), row.names = FALSE)
cat("Event paid and case (£000):", event_paid, event_case, "\n")

# On 1 February the £10,000 C2 payment reduces the £1 million opening cash.
c2_payment <- 10
paid <- portfolio_paid + c2_payment
original_case <- 100
c2_case <- 30
incurred <- paid + original_case + c2_case
factor <- 1.1
event_ultimate <- allocation |> filter(scenario == "base") |> pull(event_ultimate)
ultimate <- incurred * factor
unpaid <- ultimate - paid
ordinary_base <- ultimate - event_ultimate
ordinary_paid <- paid - event_paid
ordinary_unpaid <- ordinary_base - ordinary_paid
event_unpaid <- event_ultimate - event_paid
ordinary <- ordinary_base * 1.05
# Reuse the prospective catalogue, separate from the historical event.
gross_cost <- ordinary + mean(b$gross)
cost <- gross_cost - mean(b$ceded) + treaty_cost # include treaty premium
# Over 1,000 policy-years, £000 of premium equals £ per policy-year numerically.
gross_rate <- gross_cost / loss_share
rate <- cost / loss_share
expense <- rate * .25
opening_cash <- 1000 - c2_payment
receivable <- recovery(event_ultimate)
other <- 300
retained <- b$gross - b$ceded
stress <- max(retained) - mean(retained)
cat("Paid, incurred, cash, event and ordinary unpaid (£000):",
    paid, incurred, opening_cash, event_unpaid, ordinary_unpaid, "\n")
cat("Ordinary base, trended, net cost, expense and stress (£000):",
    ordinary_base, ordinary, cost, expense, stress, "\n")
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

# Fixed checks for the original catalogue, allocation and cash scenarios.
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
stopifnot(
  all(allocation$gross_unpaid == portfolio_ultimate - portfolio_paid),
  all(allocation$net_unpaid == allocation$net_ultimate - allocation$net_paid),
  all(allocation$net_unpaid == c(50, 60)), all(allocation$development == c(50, -10))
)
stopifnot(
  abs(event_unpaid + ordinary_unpaid - unpaid) < 1e-8,
  all(abs(february$net_unpaid - c(34, 64)) < 1e-8),
  abs(gross_rate - 741) < 1e-8,
  abs(ultimate - 594) < 1e-8, abs(unpaid - 184) < 1e-8,
  abs(ordinary - 308.7) < 1e-8, abs(cost - 528.7) < 1e-8,
  abs(rate - 5287 / 7) < 1e-8,
  all(abs(february$surplus - c(84527, 80327) / 140) < 1e-8),
  all(abs(february$trigger_gap - c(0, 873 / 140)) < 1e-8)
)

# Explicitly simplified remaining-coverage and investment illustrations.
unearned_premium <- 90
deferred_cost <- 0
costs <- c(100, 80)
provision <- pmax(costs - (unearned_premium - deferred_cost), 0)
asset <- 100
payment <- 104
rates <- c(.05, .03)
future_values <- asset * (1 + rates)
balances <- future_values - payment
print(list(provisions = provision, future_values = future_values, balances = balances))
stopifnot(
  all(provision == c(10, 0)), all(future_values == c(105, 103)),
  all(balances == c(1, -1))
)
# sync:end model-decision
