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
variance_annual = frequency * second_moment
# The Poisson count has variance equal to its mean.
size_component = frequency * np.mean((severity - severity.mean()) ** 2)
count_component = frequency * severity.mean() ** 2
assert (second_moment, size_component, count_component) == (50_000, 20_000, 80_000)
assert size_component + count_component == variance_annual
zero_probability = math.exp(-frequency)

# Simulate event counts then severities within each annual count.
rng = np.random.default_rng(20261217)
counts = rng.poisson(frequency, size=100_000)
event_sizes = rng.choice(severity, size=counts.sum())
year = np.repeat(np.arange(len(counts)), counts)
annual = pd.Series(event_sizes).groupby(year).sum().reindex(
    range(len(counts)), fill_value=0
)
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
higher_sizes = np.where(event_sizes == 300, 500.0, 100.0)
higher_annual = pd.Series(higher_sizes).groupby(year).sum().reindex(
    range(len(counts)), fill_value=0
)
print('Mean and probability above £600, base:', annual.mean(), (annual > 600).mean())
print('Mean and probability above £600, higher severity:',
      higher_annual.mean(), (higher_annual > 600).mean())


# sync:end syllabus-foundations-compound
# sync:begin syllabus-foundations-credibility
# A normal prior and a normal observation model give a precision-weighted mean.
prior_mean = 400.0
prior_variance = 100.0 ** 2
observation_variance = 200.0 ** 2
observed_mean = 600.0
sample_sizes = pd.DataFrame({'observations': [4, 1]})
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
print('Credibility and normal posterior:')
print(sample_sizes.to_string(index=False))

# Use the four-observation posterior loss cost in a 70% loss-ratio indication.
by_size = sample_sizes.set_index("observations")
selected_loss_cost = by_size.loc[4, "posterior_mean"]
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
scenarios = pd.DataFrame({'annual_frequency': [1.2, 1.5]})
scenarios['annual_recovery'] = scenarios['annual_frequency'] * mean_recovery
scenarios['premium'] = scenarios['annual_recovery'] / (1 - .20 - .10)
print('Exposure-based occurrence layer (£000):')
print(events.to_string(index=False))
print(scenarios.to_string(index=False))

# Compare separate gross and ceded bases; equal ceded means do not equate models.
exposure_gross_mean = 1.2 * events['gross_loss'].mean()
by_frequency = scenarios.set_index("annual_frequency")
exposure_ceded_mean = by_frequency.loc[1.2, "annual_recovery"]
exposure_retained_mean = exposure_gross_mean - exposure_ceded_mean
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
print("Historical annual burning cost and loaded premium (£000):",
      burning_cost, burning_cost / .70)
assert history.ceded.tolist() == [0, 50, 100, 150] and burning_cost == 75
assert np.isclose(burning_cost / .70, 750 / 7)

# Average over every event for pricing, or only exceedances for mean excess.
for attachment, target in [(100, 150), (250, 50)]:
    excess = (events.gross_loss - attachment).clip(lower=0)
    above = excess > 0
    conditional = excess[above].mean()
    print("Attachment, expected excess and conditional mean excess (£000):",
          attachment, excess.mean(), conditional)
    assert conditional == target
    assert np.isclose(excess.mean(), above.mean() * conditional)

# Thinning gives independent Poisson(1) counts: k £100 units arise from
# k - 3j small claims and j large claims, for j = 0,...,floor(k/3).
probabilities = [sum(math.exp(-2) / (math.factorial(k - 3 * j) * math.factorial(j))
                     for j in range(k // 3 + 1)) for k in range(25)]
cumulative = np.cumsum(probabilities)
quantile_95 = 100 * int(np.flatnonzero(cumulative >= .95)[0])
print('95% aggregate quantile and excess over mean (£):',
      quantile_95, quantile_95 - expected_annual)

# Hand checks and generous Monte Carlo tolerances are not model validation.
assert expected_annual == 400 and variance_annual == 100_000
assert abs(annual.mean() - expected_annual) < 5
assert abs(annual.var(ddof=0) - variance_annual) < 4_000
assert abs((annual == 0).mean() - zero_probability) < .005
assert abs(higher_annual.mean() - 600) < 8
assert selected_loss_cost == 500 and np.isclose(selected_premium, 500 / .7)
assert np.isclose(exposure_retained_mean, 140)
assert catalogue_retained_mean == 110
assert quantile_95 == 1000
assert np.allclose(sample_sizes['weight'], [.5, .2])
assert np.allclose(sample_sizes['posterior_mean'], [500, 440])
assert np.isclose(by_size.loc[4, "posterior_variance"], 5000)
assert np.allclose(events['layer_recovery'], [0, 100, 150])
assert np.allclose(scenarios['annual_recovery'], [100, 125])
assert np.allclose(scenarios['premium'], [100 / .7, 125 / .7])
# sync:end syllabus-foundations-layer
