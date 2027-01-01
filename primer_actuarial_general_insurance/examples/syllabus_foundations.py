# sync:begin syllabus-foundations-compound
"""Three synthetic decisions: compound risk, credibility and a treaty price."""

import math

import numpy as np
import pandas as pd

# Annual frequency and independent severity: pounds, not thousands.
frequency = 2.0
severity = np.array([100.0, 300.0])
expected_annual = frequency * severity.mean()
second_moment = np.mean(severity ** 2)
severity_variance = second_moment - severity.mean() ** 2
print("Severity mean, second moment and variance (£ and £²):",
      severity.mean(), second_moment, severity_variance)
variance_annual = frequency * second_moment
# The Poisson count has variance equal to its mean.
size_component = frequency * np.mean((severity - severity.mean()) ** 2)
count_component = frequency * severity.mean() ** 2
print('Severity and count components (£²):', size_component, count_component)
assert np.isclose(size_component + count_component, variance_annual)
zero_probability = math.exp(-frequency)

# Simulate event counts then severities within each annual count.
rng = np.random.default_rng(20261217)
counts = rng.poisson(frequency, size=100_000)
event_sizes = rng.choice(severity, size=counts.sum())
year = np.repeat(np.arange(len(counts)), counts)
annual = pd.Series(event_sizes).groupby(year).sum().reindex(
    range(len(counts)), fill_value=0
)
simulation_mean = annual.mean()
simulation_variance = annual.var(ddof=0)
simulation_zero = (annual == 0).mean()
print('Compound loss: theoretical mean, variance and zero probability:',
      expected_annual, variance_annual, zero_probability)
print('Simulated mean, variance and zero fraction:',
      annual.mean(), annual.var(ddof=0), (annual == 0).mean())

# Increasing the number of simulated years reduces Monte Carlo noise only.
for years in [1_000, 10_000, 100_000]:
    standard_error = math.sqrt(variance_annual / years)
    print(f'{years} years: mean {annual.iloc[:years].mean():.2f}; '
          f'mean standard error {standard_error:.2f}')

# Changing the high severity changes both expected loss and the tail.
higher_severity = 500.0
higher_expected = frequency * (min(severity) + higher_severity) / 2
higher_sizes = np.where(event_sizes == max(severity), higher_severity, event_sizes)
print("Higher expected annual loss (£):", higher_expected)
higher_annual = pd.Series(higher_sizes).groupby(year).sum().reindex(
    range(len(counts)), fill_value=0
)
base_tail = (annual > 600).mean()
higher_tail = (higher_annual > 600).mean()
print('Mean and probability above £600, base:', simulation_mean, base_tail)
print('Mean and probability above £600, higher severity:',
      higher_annual.mean(), higher_tail)

# sync:end syllabus-foundations-compound
# sync:begin syllabus-foundations-credibility
# A normal prior and a normal observation model give a precision-weighted mean.
prior_mean = 400.0
prior_variance = 100.0 ** 2
observation_variance = 200.0 ** 2
observed_mean = 600.0
sample_sizes = pd.DataFrame({
    'scenario': ['selected', 'alternative'], 'observations': [4, 1]
})
sample_sizes['weight'] = prior_variance / (
    prior_variance + observation_variance / sample_sizes['observations']
)
sample_sizes['posterior_mean'] = (
    sample_sizes['weight'] * observed_mean
    + (1 - sample_sizes['weight']) * prior_mean
)
sample_sizes['posterior_variance'] = (
    1 - sample_sizes['weight']
) * prior_variance
sample_sizes["sampling_variance"] = observation_variance / sample_sizes.observations
sample_sizes["sampling_precision"] = 1 / sample_sizes.sampling_variance
prior_precision = 1 / prior_variance
sample_sizes["posterior_precision"] = prior_precision + sample_sizes.sampling_precision
within_risk, between_risk = 40000, 10000
K = within_risk / between_risk
sample_sizes["classical_weight"] = sample_sizes.observations / (sample_sizes.observations + K)
sample_sizes["classical_estimate"] = (
    prior_mean + sample_sizes.classical_weight * (observed_mean - prior_mean)
)
print("Prior precision and classical K:", prior_precision, K)
print('Credibility and normal posterior:')
print(sample_sizes.to_string(index=False))

# Use the selected posterior loss cost in a 70% loss-ratio indication.
by_scenario = sample_sizes.set_index("scenario")
selected_loss_cost = by_scenario.loc["selected", "posterior_mean"]
selected_premium = selected_loss_cost / .70
print('Selected loss cost and gross premium per exposure (£):',
      selected_loss_cost, selected_premium)

# sync:end syllabus-foundations-credibility
# sync:begin syllabus-foundations-layer
# Apply an occurrence layer before multiplying by annual frequency (£000).
events = pd.DataFrame({'gross_loss': [100.0, 200.0, 300.0]})
events['probability'] = 1 / 3
events['layer_recovery'] = (events['gross_loss'] - 100).clip(lower=0, upper=150)
mean_recovery = (events['probability'] * events['layer_recovery']).sum()
scenarios = pd.DataFrame({
    'scenario': ['base', 'higher'], 'annual_frequency': [1.2, 1.5]
})
scenarios['annual_recovery'] = scenarios['annual_frequency'] * mean_recovery
scenarios['premium'] = scenarios['annual_recovery'] / (1 - .20 - .10)
print('Exposure-based occurrence layer (£000):')
print(events.to_string(index=False))
print(scenarios.to_string(index=False))

# Compare separate gross and ceded bases; equal ceded means do not equate models.
base = scenarios.set_index("scenario").loc["base"]
exposure_gross_mean = base.annual_frequency * events['gross_loss'].mean()
exposure_ceded_mean = base.annual_recovery
exposure_retained_mean = exposure_gross_mean - exposure_ceded_mean
# Frozen comparison from the separate five-year catalogue.
catalogue_gross_mean = 210.0
catalogue_ceded_mean = 100.0
catalogue_retained_mean = catalogue_gross_mean - catalogue_ceded_mean
print('Exposure-model gross, ceded, retained (£000):',
      exposure_gross_mean, exposure_ceded_mean, exposure_retained_mean)
print('Prospective catalogue gross, ceded, retained (£000):',
      catalogue_gross_mean, catalogue_ceded_mean, catalogue_retained_mean)

# Separate historical annual losses, developed and on today's basis.
# Each year has equal exposure and at most one occurrence. Year 1 is empty.
history = pd.DataFrame({"year": [1, 2, 3, 4], "gross": [0, 150, 200, 300]})
history["ceded"] = (history.gross - 100).clip(lower=0, upper=150)
burning_cost = history.ceded.mean()
biased_cost = history.loc[history.gross > 0, "ceded"].mean()
print("Burning cost omitting the empty year (£000):", biased_cost)
print("Historical annual burning cost and loaded premium (£000):",
      burning_cost, burning_cost / .70)
# Average over every event for pricing, or only exceedances for mean excess.
unconditional = {}
conditional_means = {}
for attachment in (100, 250):
    excess = (events.gross_loss - attachment).clip(lower=0)
    above = excess > 0
    unconditional[attachment] = excess.mean()
    conditional = excess[above].mean()
    conditional_means[attachment] = conditional
    print("Excess amounts and probability of exceedance:", excess.tolist(), above.mean())
    print("Attachment, expected excess and conditional mean excess (£000):",
          attachment, excess.mean(), conditional)
    assert np.isclose(excess.mean(), above.mean() * conditional)

excess_difference = unconditional[100] - unconditional[250]
print("Difference of unconditional excesses (£000):", excess_difference)
assert np.isclose(excess_difference, mean_recovery)
assert conditional_means == {100: 150, 250: 50} and biased_cost == 100

# Thin into two independent Poisson counts. Use the same frequency and sizes.
unit = int(min(severity))
large_units = int(max(severity) / unit)
assert large_units * unit == max(severity)
split_mean = frequency / 2
probabilities = [
    sum(math.exp(-frequency) * split_mean ** (small + j) /
        (math.factorial(small) * math.factorial(j))
        for j in range(k // large_units + 1)
        for small in [k - large_units * j])
    for k in range(25)
]
cumulative = np.cumsum(probabilities)
quantile_95 = unit * int(np.flatnonzero(cumulative >= .95)[0])
cdf_endpoints = {amount: cumulative[amount // unit] for amount in (900, 1000)}
print("Split frequency and CDF at £900 and £1,000:", split_mean, cdf_endpoints)
print("Loss probabilities (£100 units from zero):", probabilities)
print('95% aggregate quantile and excess over mean (£):',
      quantile_95, quantile_95 - expected_annual)

assert np.isclose(burning_cost / .70, 750 / 7)

# Hand checks and generous Monte Carlo tolerances are not model validation.
assert history.ceded.tolist() == [0, 50, 100, 150] and burning_cost == 75
assert np.allclose(sample_sizes.classical_estimate, [500, 440])
assert (second_moment, size_component, count_component) == (50_000, 20_000, 80_000)
assert expected_annual == 400 and variance_annual == 100_000
assert abs(annual.mean() - expected_annual) < 5
assert abs(annual.var(ddof=0) - variance_annual) < 4_000
assert abs((annual == 0).mean() - zero_probability) < .005
assert higher_expected == 600 and abs(higher_annual.mean() - higher_expected) < 8
assert selected_loss_cost == 500 and np.isclose(selected_premium, 500 / .7)
assert np.isclose(exposure_retained_mean, 140)
assert catalogue_retained_mean == 110
assert quantile_95 == 1000
assert np.allclose(sample_sizes['weight'], [.5, .2])
assert np.allclose(sample_sizes['posterior_mean'], [500, 440])
assert np.isclose(by_scenario.loc["selected", "posterior_variance"], 5000)
assert np.allclose(events['layer_recovery'], [0, 100, 150])
assert np.allclose(scenarios['annual_recovery'], [100, 125])
assert np.allclose(scenarios['premium'], [100 / .7, 125 / .7])
# sync:end syllabus-foundations-layer
