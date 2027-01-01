# sync:begin odp-bootstrap-fit
"""Illustrative two-stage ODP bootstrap; values are in £000."""

import warnings
import math

import chainladder as cl
import numpy as np
import pandas as pd

# A separate over-dispersed example, not the earlier Mack triangle.
cells = pd.DataFrame([
    (2020, 12, 100.0), (2020, 24, 150.0),
    (2020, 36, 180.0), (2020, 48, 198.0),
    (2021, 12, 120.0), (2021, 24, 180.0), (2021, 36, 240.0),
    (2022, 12, 80.0), (2022, 24, 100.0),
    (2023, 12, 110.0),
], columns=['origin_year', 'age_months', 'cumulative'])
cells['valuation'] = pd.to_datetime(
    (cells['origin_year'] + cells['age_months'] // 12 - 1).astype(str) + '-12-31'
)
cells['origin'] = pd.to_datetime(cells['origin_year'].astype(str) + '-01-01')
triangle = cl.Triangle(cells, origin='origin', development='valuation',
                       columns='cumulative', cumulative=True)

# Keep the simulation design fixed across the three comparisons.
simulations = 2000
seed = 42
ages = cells.age_months.nunique()
observed_mask = np.isfinite(triangle.values[0, 0, :, :ages])
future_mask = ~observed_mask

# Resample adjusted residuals into pseudo-histories. Use the library's
# non-hat adjustment; this differs from the R implementation's adjustment.
def require_overdispersion(value):
    if not np.isfinite(value) or value <= 1:
        raise ValueError('negative-binomial ODP process requires dispersion > 1')


def validate_pseudo_increments(pseudo_triangle):
    # Only the observed upper triangle has values; structural missing cells are expected.
    # Array axes are simulation, one value column, origin and development.
    # The upper triangle has 4 + 3 + 2 + 1 = 10 observed cells.
    incremental = np.asarray(pseudo_triangle.cum_to_incr().values)[:, 0, :, :ages]
    observed = incremental[:, observed_mask]
    if (observed.shape != (simulations, observed_mask.sum())
            or not np.isfinite(observed).all() or (observed <= 0).any()):
        raise ValueError('pseudo-history contains invalid observed increments')
    return observed


# Fit the original Mack example without sampling residuals or process draws.
mack = np.array([
    [100, 150, 180, 198], [120, 168, 193.2, np.nan],
    [80, 120, np.nan, np.nan], [110, np.nan, np.nan, np.nan],
])
observed = np.isfinite(mack)
paired = np.where(observed[:, 1:], mack[:, :-1], 0)
links = np.nansum(mack[:, 1:], axis=0) / paired.sum(axis=0)
to_ultimate = np.r_[np.cumprod(links[::-1])[::-1], 1]
latest_age = observed.sum(axis=1) - 1
latest = mack[np.arange(len(mack)), latest_age]
fitted = (latest * to_ultimate[latest_age])[:, None] / to_ultimate
actual_increments = np.diff(mack, axis=1, prepend=0)[observed]
fitted_increments = np.diff(fitted, axis=1, prepend=0)[observed]
degrees_freedom = observed.sum() - sum(mack.shape) + 1
mack_dispersion = np.sum((actual_increments - fitted_increments)**2 /
                         fitted_increments) / degrees_freedom
print("Original Mack triangle dispersion:", mack_dispersion)
assert abs(mack_dispersion - 0.6891480513) < 1e-9

# Confirm the invalid under-dispersed case is rejected before process draws.
try:
    require_overdispersion(mack_dispersion)
except ValueError:
    pass
else:
    raise AssertionError('under-dispersion was not rejected')

# sync:end odp-bootstrap-fit
# sync:begin odp-bootstrap-process
with warnings.catch_warnings():
    warnings.simplefilter('error')
    bootstrap = cl.BootstrapODPSample(
        n_sims=simulations, random_state=seed, hat_adj=False
    ).fit(triangle)
    dispersion = float(bootstrap.scale_)
    require_overdispersion(dispersion)

    # Reject invalid observed pseudo-increments before refitting.
    pseudo_observed = validate_pseudo_increments(bootstrap.resampled_triangles_)

    # Refit each pseudo-history. Future incremental means feed process draws.
    refit = cl.Chainladder().fit(bootstrap.resampled_triangles_)
    incremental = np.asarray(refit.full_triangle_.cum_to_incr().values)[:, 0, :, :ages]
    # Row 0 has no future cells; rows 1, 2 and 3 have 1, 2 and 3.
    future_means = incremental[:, future_mask]
    if (future_means.shape != (simulations, future_mask.sum()) or not np.isfinite(future_means).all()
            or (future_means <= 0).any()):
        raise ValueError('invalid fitted future incremental means')

    # NB(size=mu/(phi-1), p=1/phi) has mean mu and variance phi*mu.
    # This construction assumes numerical amounts are counts in £000 units.
    rng = np.random.default_rng(seed)
    process_draws = rng.negative_binomial(future_means / (dispersion - 1), 1 / dispersion)
    totals = process_draws.sum(axis=1)
    if not np.isfinite(totals).all() or (totals < 0).any() or not (totals > 0).any():
        raise ValueError('invalid or degenerate simulated totals')

print('Observed cumulative triangle (£000):')
print(triangle)
print('Dispersion and simulation count:', dispersion, len(totals))
print('First pseudo-history, cumulative observed cells (£000):')
print(bootstrap.resampled_triangles_.values[0, 0])
print('First pseudo-history: future incremental means (£000):', future_means[0])
print('First pseudo-history: process draws and total (£000):', process_draws[0], totals[0])
def predictive_summary(values):
    mean = values.mean()
    q95 = np.quantile(values, .95)
    # Check type-7 interpolation directly from the ordered simulated totals.
    ordered = sorted(values)
    position = .95 * (len(ordered) - 1)
    lower = math.floor(position)
    interpolated = ordered[lower] + (position - lower) * (ordered[lower + 1] - ordered[lower])
    assert math.isclose(mean, math.fsum(values) / len(values), abs_tol=1e-10)
    assert math.isclose(q95, interpolated, abs_tol=1e-10)
    return mean, q95


base_mean, base_q95 = predictive_summary(totals)
print('Parameter-only mean; predictive mean and 95% sample quantile (£000):',
      future_means.sum(axis=1).mean(), base_mean, base_q95)

# Approximate Monte Carlo rank band for the 95% sample quantile.
rank_error = 1.96 * math.sqrt(.95 * .05 / len(totals))
print('Approximate Monte Carlo rank band for q95 (£000):',
      np.quantile(totals, [.95 - rank_error, .95 + rank_error]))

# Refit a changed residual adjustment under the same seed as a sensitivity.
with warnings.catch_warnings():
    warnings.simplefilter('error')
    adjusted = cl.BootstrapODPSample(
        n_sims=simulations, random_state=seed, hat_adj=True
    ).fit(triangle)
    adjusted_dispersion = float(adjusted.scale_)
    require_overdispersion(adjusted_dispersion)
    validate_pseudo_increments(adjusted.resampled_triangles_)
    adjusted_refit = cl.Chainladder().fit(adjusted.resampled_triangles_)
    adjusted_incremental = np.asarray(
        adjusted_refit.full_triangle_.cum_to_incr().values
    )[:, 0, :, :ages]
    adjusted_means = adjusted_incremental[:, future_mask]
    if (adjusted_means.shape != future_means.shape
            or not np.isfinite(adjusted_means).all() or (adjusted_means <= 0).any()):
        raise ValueError('invalid fitted means under alternate residual adjustment')
    adjusted_rng = np.random.default_rng(seed)
    adjusted_draws = adjusted_rng.negative_binomial(
        adjusted_means / (adjusted_dispersion - 1), 1 / adjusted_dispersion
    )
    adjusted_totals = adjusted_draws.sum(axis=1)
    if not np.isfinite(adjusted_totals).all() or not (adjusted_totals > 0).any():
        raise ValueError('invalid alternate-adjustment totals')
adjusted_mean, adjusted_q95 = predictive_summary(adjusted_totals)
print('Alternate hat adjustment: predictive mean and 95% sample quantile (£000):',
      adjusted_mean, adjusted_q95)

# sync:end odp-bootstrap-process
# sync:begin odp-bootstrap-sensitivity
# Change 2021 at 36 months only, keeping the original residual adjustment.
changed_cells = cells.copy()
target = (changed_cells.origin_year == 2021) & (changed_cells.age_months == 36)
changed_cells.loc[target, "cumulative"] = 250
print("Revised observation (£000):")
print(changed_cells.loc[target, ["origin_year", "age_months", "cumulative"]])
changed_triangle = cl.Triangle(changed_cells, origin='origin', development='valuation',
                               columns='cumulative', cumulative=True)
with warnings.catch_warnings():
    warnings.simplefilter('error')
    changed_bootstrap = cl.BootstrapODPSample(
        n_sims=simulations, random_state=seed, hat_adj=False
    ).fit(changed_triangle)
    changed_dispersion = float(changed_bootstrap.scale_)
    require_overdispersion(changed_dispersion)
    validate_pseudo_increments(changed_bootstrap.resampled_triangles_)
    changed_refit = cl.Chainladder().fit(changed_bootstrap.resampled_triangles_)
    changed_incremental = np.asarray(
        changed_refit.full_triangle_.cum_to_incr().values
    )[:, 0, :, :ages]
    changed_means = changed_incremental[:, future_mask]
    if (changed_means.shape != future_means.shape
            or not np.isfinite(changed_means).all() or (changed_means <= 0).any()):
        raise ValueError('invalid fitted means under changed observed cell')
    changed_rng = np.random.default_rng(seed)
    changed_draws = changed_rng.negative_binomial(
        changed_means / (changed_dispersion - 1), 1 / changed_dispersion
    )
    changed_totals = changed_draws.sum(axis=1)
    if not np.isfinite(changed_totals).all() or not (changed_totals > 0).any():
        raise ValueError('invalid totals under changed observed cell')
changed_mean, changed_q95 = predictive_summary(changed_totals)
print('Changed observed cell: dispersion, predictive mean and q95 (£000):',
      changed_dispersion, changed_mean, changed_q95)

# Test that both negative and non-finite observed pseudo-increments are rejected.
class _FakeTriangle:
    def __init__(self, value):
        self.values = np.ones((simulations, 1, *observed_mask.shape))
        self.values[0, 0, 0, 0] = value

    def cum_to_incr(self):
        return self


for invalid in [-1.0, np.nan]:
    try:
        validate_pseudo_increments(_FakeTriangle(invalid))
    except ValueError:
        pass
    else:
        raise AssertionError('invalid pseudo-increment accepted')

# Broad regression checks catch broken runs, not calibration or model validity.
assert abs(dispersion - 3.571648) < 1e-5
assert 140 < totals.mean() < 210
assert np.quantile(totals, .95) > np.median(totals)
# sync:end odp-bootstrap-sensitivity
