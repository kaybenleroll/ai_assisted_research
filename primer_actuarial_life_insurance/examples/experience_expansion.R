# Synthetic experience study; monetary amounts are pounds.
library(dplyr)

# Reconcile event counts before interpreting the observed lapse rate.
portfolio <- tibble(
  opening = 1000,
  deaths = 20,
  lapses = 30,
  closing = 950,
  policy_years = 1000,
  maintenance_cost = 24000
)

stopifnot(with(portfolio, all(opening - deaths - lapses == closing)))
observed_lapse_rate <- sum(portfolio$lapses) / sum(portfolio$opening)
expected_lapses <- sum(portfolio$opening * 0.02)
lapse_actual_to_expected <- sum(portfolio$lapses) / expected_lapses

# Compare costs on the same exposure and investment values on the same basis.
expense_per_year <- sum(portfolio$maintenance_cost) /
  sum(portfolio$policy_years)
expense_variance <- sum(portfolio$maintenance_cost) -
  sum(portfolio$policy_years) * 20
opening_assets <- 1000000
closing_assets <- 1040000
investment_return <- closing_assets / opening_assets - 1
investment_variance <- closing_assets - opening_assets * 1.03

# Equal exposures make this simple average equal to the pooled central rate.
table <- tibble(
  age = 40:42,
  exposure = rep(10000, 3),
  deaths = c(80, 120, 100)
) |>
  mutate(crude_rate = deaths / exposure)
smoothed_rate <- mean(table$crude_rate)
annual_probability <- -expm1(-smoothed_rate)
expected_deaths <- 100000 * annual_probability

# The chosen tolerance determines the limited-fluctuation threshold.
full_credibility <- (1.96 / 0.05)^2
expected_claims <- full_credibility / 4
weight <- min(1, sqrt(expected_claims / full_credibility))
weighted_rate <- weight * 0.012 + (1 - weight) * 0.01

# Check independent identities and simple arithmetic benchmarks.
pooled_rate <- sum(table$deaths) / sum(table$exposure)
stopifnot(isTRUE(all.equal(smoothed_rate, pooled_rate)))
stopifnot(isTRUE(all.equal(exp(-smoothed_rate), 1 - annual_probability)))
stopifnot(isTRUE(all.equal(weighted_rate, 0.011)))
stopifnot(isTRUE(all.equal(investment_variance, 10000)))

cat(sprintf("Lapses: %.1f%%, A/E %.0f%%\n",
            100 * observed_lapse_rate, 100 * lapse_actual_to_expected))
cat(sprintf("Maintenance: £%.2f per policy-year; adverse £%.0f\n",
            expense_per_year, expense_variance))
cat(sprintf("Investment: %.1f%%; favourable £%.0f\n",
            100 * investment_return, investment_variance))
print(table)
cat(sprintf("Smoothed rate %.3f%%; q %.5f%%; deaths %.2f\n",
            100 * smoothed_rate, 100 * annual_probability, expected_deaths))
cat(sprintf("Credibility weight %.2f; weighted rate %.2f%%\n",
            weight, 100 * weighted_rate))
