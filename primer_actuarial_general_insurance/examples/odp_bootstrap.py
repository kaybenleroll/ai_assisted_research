# sync:begin odp-bootstrap-fit
"""Illustrative two-stage ODP bootstrap; values are in £000."""

import warnings
import math

import chainladder as cl
import numpy as np
import pandas as pd

# A separate over-dispersed example, not the earlier Mack triangle.
cells = pd.DataFrame([
    (2020, 12, 100.0), (2020, 24, 150.0), (2020, 36, 180.0), (2020, 48, 198.0),
    (2021, 12, 120.0), (2021, 24, 180.0), (2021, 36, 240.0),
    (2022, 12, 80.0), (2022, 24, 100.0), (2023, 12, 110.0),
], columns=['origin_year', 'age_months', 'cumulative'])
cells['valuation'] = pd.to_datetime(
    (cells['origin_year'] + cells['age_months'] // 12 - 1).astype(str) + '-12-31'
)
cells['origin'] = pd.to_datetime(cells['origin_year'].astype(str) + '-01-01')
triangle = cl.Triangle(cells, origin='origin', development='valuation',
                       columns='cumulative', cumulative=True)

# Resample adjusted residuals into pseudo-histories.  Use the library's
# non-hat adjustment; this differs from the R implementation's adjustment.
def require_overdispersion(value):
    if not np.isfinite(value) or value <= 1:
        raise ValueError('negative-binomial ODP process requires dispersion > 1')


def validate_pseudo_increments(pseudo_triangle):
    # Only the observed upper triangle has values; structural missing cells are expected.
    # Array axes are simulation, one value column, origin and development.
    # The upper triangle has 4 + 3 + 2 + 1 = 10 observed cells.
    incremental = np.asarray(pseudo_triangle.cum_to_incr().values)[:, 0, :, :4]
    observed_mask = np.add.outer(np.arange(4), np.arange(4)) < 4
    observed = incremental[:, observed_mask]
    if (observed.shape != (incremental.shape[0], 10)
            or not np.isfinite(observed).all() or (observed <= 0).any()):
        raise ValueError('pseudo-history contains invalid observed increments')
    return observed


# Confirm the invalid under-dispersed case is rejected before process draws.
try:
    require_overdispersion(.689)
except ValueError:
    pass
else:
    raise AssertionError('under-dispersion was not rejected')

# sync:end odp-bootstrap-fit
# sync:begin odp-bootstrap-process
with warnings.catch_warnings():
    warnings.simplefilter('error')
    bootstrap = cl.BootstrapODPSample(
        n_sims=2000, random_state=42, hat_adj=False
    ).fit(triangle)
    dispersion = float(bootstrap.scale_)
    require_overdispersion(dispersion)

    # Reject invalid observed pseudo-increments before refitting.
    pseudo_observed = validate_pseudo_increments(bootstrap.resampled_triangles_)

    # Refit each pseudo-history. Future incremental means feed process draws.
    refit = cl.Chainladder().fit(bootstrap.resampled_triangles_)
    incremental = np.asarray(refit.full_triangle_.cum_to_incr().values)[:, 0, :, :4]
    # Row 0 has no future cells; rows 1, 2 and 3 have 1, 2 and 3.
    future_mask = np.add.outer(np.arange(4), np.arange(4)) >= 4
    future_means = incremental[:, future_mask]
    if (future_means.shape != (2000, 6) or not np.isfinite(future_means).all()
            or (future_means <= 0).any()):
        raise ValueError('invalid fitted future incremental means')

    # NB(size=mu/(phi-1), p=1/phi) has mean mu and variance phi*mu.
    # This construction assumes numerical amounts are counts in £000 units.
    rng = np.random.default_rng(42)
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
print('Parameter-only mean; predictive mean and 95% sample quantile (£000):',
      future_means.sum(axis=1).mean(), totals.mean(), np.quantile(totals, .95))

# Approximate Monte Carlo rank band for the 95% sample quantile.
rank_error = 1.96 * math.sqrt(.95 * .05 / len(totals))
print('Approximate Monte Carlo rank band for q95 (£000):',
      np.quantile(totals, [.95 - rank_error, .95 + rank_error]))

# Refit a changed residual adjustment under the same seed as a sensitivity.
with warnings.catch_warnings():
    warnings.simplefilter('error')
    adjusted = cl.BootstrapODPSample(
        n_sims=2000, random_state=42, hat_adj=True
    ).fit(triangle)
    adjusted_dispersion = float(adjusted.scale_)
    require_overdispersion(adjusted_dispersion)
    validate_pseudo_increments(adjusted.resampled_triangles_)
    adjusted_refit = cl.Chainladder().fit(adjusted.resampled_triangles_)
    adjusted_incremental = np.asarray(
        adjusted_refit.full_triangle_.cum_to_incr().values
    )[:, 0, :, :4]
    adjusted_means = adjusted_incremental[:, future_mask]
    if not np.isfinite(adjusted_means).all() or (adjusted_means <= 0).any():
        raise ValueError('invalid fitted means under alternate residual adjustment')
    adjusted_rng = np.random.default_rng(42)
    adjusted_draws = adjusted_rng.negative_binomial(
        adjusted_means / (adjusted_dispersion - 1), 1 / adjusted_dispersion
    )
    adjusted_totals = adjusted_draws.sum(axis=1)
    if not np.isfinite(adjusted_totals).all() or not (adjusted_totals > 0).any():
        raise ValueError('invalid alternate-adjustment totals')
print('Alternate hat adjustment: predictive mean and 95% sample quantile (£000):',
      adjusted_totals.mean(), np.quantile(adjusted_totals, .95))

# sync:end odp-bootstrap-process
# sync:begin odp-bootstrap-sensitivity
# Sensitivity to a changed observed cumulative cell, independently of the
# residual-adjustment comparison: 2021 at 36 months is 250, not 240.
changed_cells = cells.copy()
changed_cells.loc[(changed_cells['origin_year'] == 2021)
                  & (changed_cells['age_months'] == 36), 'cumulative'] = 250
changed_triangle = cl.Triangle(changed_cells, origin='origin', development='valuation',
                               columns='cumulative', cumulative=True)
with warnings.catch_warnings():
    warnings.simplefilter('error')
    changed_bootstrap = cl.BootstrapODPSample(
        n_sims=2000, random_state=42, hat_adj=False
    ).fit(changed_triangle)
    changed_dispersion = float(changed_bootstrap.scale_)
    require_overdispersion(changed_dispersion)
    validate_pseudo_increments(changed_bootstrap.resampled_triangles_)
    changed_refit = cl.Chainladder().fit(changed_bootstrap.resampled_triangles_)
    changed_incremental = np.asarray(
        changed_refit.full_triangle_.cum_to_incr().values
    )[:, 0, :, :4]
    changed_means = changed_incremental[:, future_mask]
    if not np.isfinite(changed_means).all() or (changed_means <= 0).any():
        raise ValueError('invalid fitted means under changed observed cell')
    changed_rng = np.random.default_rng(42)
    changed_draws = changed_rng.negative_binomial(
        changed_means / (changed_dispersion - 1), 1 / changed_dispersion
    )
    changed_totals = changed_draws.sum(axis=1)
    if not np.isfinite(changed_totals).all() or not (changed_totals > 0).any():
        raise ValueError('invalid totals under changed observed cell')
print('Changed observed cell: dispersion, predictive mean and q95 (£000):',
      changed_dispersion, changed_totals.mean(), np.quantile(changed_totals, .95))

# Test that both negative and non-finite observed pseudo-increments are rejected.
class _FakeTriangle:
    def __init__(self, value):
        self.values = np.ones((1, 1, 4, 4))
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
