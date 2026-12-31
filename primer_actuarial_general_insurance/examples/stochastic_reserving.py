"""Mack's chain-ladder prediction error for a small synthetic triangle (£000)."""

import numpy as np
import pandas as pd
import chainladder as cl

# One row per observed cumulative cell; missing future cells are not zero.
cells = pd.DataFrame([
    (2020, 12, 100.0), (2020, 24, 150.0),
    (2020, 36, 180.0), (2020, 48, 198.0),
    (2021, 12, 120.0), (2021, 24, 168.0), (2021, 36, 193.2),
    (2022, 12, 80.0), (2022, 24, 120.0),
    (2023, 12, 110.0),
], columns=['origin_year', 'age_months', 'cumulative'])
cells['valuation'] = pd.to_datetime(
    (cells['origin_year'] + cells['age_months'] // 12 - 1).astype(str) + '-12-31'
)
cells['origin'] = pd.to_datetime(cells['origin_year'].astype(str) + '-01-01')
triangle = cl.Triangle(cells, origin='origin', development='valuation',
                       columns='cumulative', cumulative=True)

def latest_observations(wide):
    # Each origin starts its forecast at its last observed age.
    observed = wide.stack(future_stack=True).dropna().rename("latest")
    return observed.reset_index().groupby("origin_year").last()


# Mack supplies a conditional prediction-error estimate around chain ladder.
wide = cells.pivot(index="origin_year", columns="age_months", values="cumulative")
model = cl.MackChainladder().fit(triangle)
result = latest_observations(wide)
result["ultimate"] = pd.Series(
    model.ultimate_.values.reshape(-1), index=model.ultimate_.origin.year
)
result["unpaid"] = result.ultimate - result.latest
aggregate_se = float(model.total_mack_std_err_.values.reshape(-1)[0])

print('Observed cumulative triangle (£000):')
print(triangle)
print('Latest, projected ultimate and unpaid by origin (£000):')
print(result)
print('Total unpaid and Mack prediction standard error (£000):',
      result.unpaid.sum(), aggregate_se)

# Isolate one step for 2023 using only the three complete 12–24 links.
links = wide[[12, 24]].dropna()
volume = links[12].sum()
factor = links[24].sum() / volume
weighted_errors = links[12] * (links[24] / links[12] - factor) ** 2
sigma_sq = weighted_errors.sum() / (len(links) - 1)

current = wide.loc[2023, 12]
process = current * sigma_sq
parameter = current ** 2 * sigma_sq / volume
one_step_se = np.sqrt(process + parameter)
print("2023 age-24 forecast and prediction standard error (£000):",
      current * factor, one_step_se)
print("Process and parameter variance in squared £000:", process, parameter)


# Add one genuinely observed diagonal and refit the volume-weighted factors.
new_cells = pd.DataFrame([
    (2021, 48, 220.0), (2022, 36, 144.0), (2023, 24, 165.0),
], columns=['origin_year', 'age_months', 'cumulative'])
updated_cells = pd.concat([cells[['origin_year', 'age_months', 'cumulative']],
                           new_cells], ignore_index=True)
updated_triangle = updated_cells.pivot(index='origin_year', columns='age_months',
                                       values='cumulative')

def selected_factor(first_age, second_age):
    pairs = updated_triangle[[first_age, second_age]].dropna()
    return pairs[second_age].sum() / pairs[first_age].sum()

# Index each link by its starting age. At 48 months no further link applies.
factors = pd.Series({
    12: selected_factor(12, 24),
    24: selected_factor(24, 36),
    36: selected_factor(36, 48),
    48: 1.0,
})
to_ultimate = factors.iloc[::-1].cumprod().sort_index()
updated = latest_observations(updated_triangle)
updated["factor"] = updated.age_months.map(to_ultimate)
updated["ultimate"] = updated.latest * updated.factor
updated["unpaid"] = updated.ultimate - updated.latest
print('New diagonal observations (£000):')
print(new_cells.to_string(index=False))
print("Links by starting age and factors to ultimate:")
print(pd.DataFrame({"link": factors, "to_ultimate": to_ultimate}))
print("Updated projections by origin (£000):")
print(updated)
print("Updated ultimate and unpaid (£000):", updated.ultimate.sum(), updated.unpaid.sum())

# Fixed checks for the original observations, after both valuations.
assert np.allclose([sigma_sq, process, parameter], [.36, 39.6, 14.52])
assert np.isclose(one_step_se, np.sqrt(54.12))
assert len(updated_cells) == len(cells) + 3
assert np.isclose(updated.unpaid.sum(), 70.51041712549)
assert np.isclose(updated.ultimate.sum(), 797.51041712549)

# Independent hand targets; the uncertainty result also depends on sigma selection.
assert np.allclose(result.ultimate, [198, 212.52, 154.9132075, 207.3255094])
assert abs(result.unpaid.sum() - 151.55871698) < 1e-6
assert abs(aggregate_se - 20.9556667) < 1e-5
