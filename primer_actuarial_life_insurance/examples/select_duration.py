import pandas as pd

# Each row represents 500 policies at the start of an observation year.
experience = pd.DataFrame(
    {
        "duration": ["early select", "later ultimate"],
        "exposure": [500, 500],
        "reference_rate": [0.01, 0.02],
        "observed_deaths": [10, 10],
    }
)

# Apply each duration-specific reference rate to its exposed policies.
experience["expected_deaths"] = (
    experience["exposure"] * experience["reference_rate"]
)

# Fit one aggregate multiplier, then inspect the residual by duration.
multiplier = (
    experience["observed_deaths"].sum()
    / experience["expected_deaths"].sum()
)

experience["flat_adjusted_expected"] = (
    experience["expected_deaths"] * multiplier
)
experience["observed_minus_adjusted"] = (
    experience["observed_deaths"] - experience["flat_adjusted_expected"]
)

print(experience.to_string(index=False))
print(f"Aggregate multiplier: {multiplier:.6f}")

# Independent hand benchmarks: 20/15, 10 - 20/3, and 10 - 40/3.
assert abs(multiplier - 4 / 3) < 1e-12
assert abs(experience.loc[0, "observed_minus_adjusted"] - 10 / 3) < 1e-12
assert abs(experience.loc[1, "observed_minus_adjusted"] + 10 / 3) < 1e-12
