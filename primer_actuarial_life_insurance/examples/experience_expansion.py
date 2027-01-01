"""Synthetic experience study; monetary amounts are pounds."""
import math

import pandas as pd

# Reconcile event counts before interpreting the observed lapse rate.
portfolio = pd.DataFrame({
    "opening": [1000],
    "deaths": [20],
    "lapses": [30],
    "closing": [950],
    "policy_years": [1000],
    "maintenance_cost": [24000],
})

assert (portfolio.opening - portfolio.deaths - portfolio.lapses
        == portfolio.closing).all()
observed_lapse_rate = portfolio.lapses.sum() / portfolio.opening.sum()
expected_lapses = (portfolio.opening * 0.02).sum()
lapse_actual_to_expected = portfolio.lapses.sum() / expected_lapses

# Compare costs on the same exposure and investment values on the same basis.
expense_per_year = (portfolio.maintenance_cost.sum()
                    / portfolio.policy_years.sum())
expense_variance = (portfolio.maintenance_cost.sum()
                    - portfolio.policy_years.sum() * 20)
opening_assets = 1_000_000
closing_assets = 1_040_000
investment_return = closing_assets / opening_assets - 1
investment_variance = closing_assets - opening_assets * 1.03

# Equal exposures make this simple average equal to the pooled central rate.
table = pd.DataFrame({
    "age": [40, 41, 42],
    "exposure": [10000, 10000, 10000],
    "deaths": [80, 120, 100],
})
table["crude_rate"] = table.deaths / table.exposure
smoothed_rate = table.crude_rate.mean()
annual_probability = -math.expm1(-smoothed_rate)
expected_deaths = 100000 * annual_probability

# The chosen tolerance determines the limited-fluctuation threshold.
normal_cutoff = 1.96  # Central 95% of the standard normal distribution.
tolerance = 0.05
full_credibility = (normal_cutoff / tolerance) ** 2
expected_claims = 384.16  # Separate stipulated study size.
weight = min(1, math.sqrt(expected_claims / full_credibility))
reference_rate = 0.01
weighted_rate = weight * 0.012 + (1 - weight) * reference_rate
permitted_points = 100 * reference_rate * tolerance
print("Permitted deviation (percentage points):", permitted_points)

# Illustrate the normal approximation at a separate count of 400.
count = 400
spread = normal_cutoff * math.sqrt(count)
permitted = tolerance * count
print("Count, approximate half-width and permitted deviation:",
      count, spread, permitted)
print("Expected survivors under the constant force:", 100000 - expected_deaths)

# Check independent identities and simple arithmetic benchmarks.
pooled_rate = table.deaths.sum() / table.exposure.sum()
assert math.isclose(smoothed_rate, pooled_rate)
assert math.isclose(math.exp(-smoothed_rate), 1 - annual_probability)
assert 0 <= weight <= 1
assert math.isclose(investment_variance, 10000)

print(f"Lapses: {observed_lapse_rate:.1%}, "
      f"A/E {lapse_actual_to_expected:.0%}")
print(f"Maintenance: £{expense_per_year:.2f} per policy-year; "
      f"actual less expected (£): {expense_variance:+,.0f}")
print(f"Investment: {investment_return:.1%}; "
      f"actual less expected (£): {investment_variance:+,.0f}")
print(table.to_string(index=False))
print(f"Smoothed central rate {smoothed_rate:.3%}; "
      f"q {annual_probability:.5%}; deaths {expected_deaths:.2f}")
print(f"Full credibility at {full_credibility:.2f} expected events")
print(f"Credibility weight {weight:.2f}; weighted rate {weighted_rate:.2%}")
