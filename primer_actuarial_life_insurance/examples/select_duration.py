from math import exp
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

experience["observed_rate"] = experience.observed_deaths / experience.exposure
by_duration = experience.set_index("duration")
slope = (by_duration.loc["later ultimate", "reference_rate"]
         / by_duration.loc["early select", "reference_rate"])
print("Totals: opening, expected, observed and adjusted deaths:",
      experience.exposure.sum(), experience.expected_deaths.sum(),
      experience.observed_deaths.sum(), experience.flat_adjusted_expected.sum())
print("Reference later-to-early ratio:", slope)
print(experience.to_string(index=False))
print(f"Aggregate multiplier: {multiplier:.6f}")

# Separate monitoring examples. Keep the study size fixed when changing tolerance.
expected_events = 384.16
local_rate, external_rate = 0.012, 0.01
for tolerance in (0.05, 0.025):
    threshold = (1.96 / tolerance) ** 2
    weight = min(1, (expected_events / threshold) ** 0.5)
    blend = weight * local_rate + (1 - weight) * external_rate
    print("Tolerance, threshold, weight and blended rate:",
          tolerance, threshold, weight, blend)

# Convert the illustrative central rate under a constant force.
force, steps, lives = 0.01, 12, 100000
monthly_survival = (1 - force / steps) ** steps
annual_survival = exp(-force)
annual_death = 1 - annual_survival
survivors = lives * annual_survival
deaths = lives * annual_death
print("Steps, approximate survival, limiting survival "
      "and annual death probability:", steps,
      monthly_survival, annual_survival, annual_death)
print("Expected deaths and survivors:", deaths, survivors)

# Separate opening cohort, with no person-year conversion.
opening, lapses, expected_rate = 800, 24, 0.04
observed_rate = lapses / opening
expected_lapses = opening * expected_rate
actual_to_expected = lapses / expected_lapses
print("Transfer: lapse rate, expected lapses, A/E:",
      observed_rate, expected_lapses, actual_to_expected)

# Independent hand benchmarks: 20/15, 10 - 20/3, and 10 - 40/3.
assert abs(multiplier - 4 / 3) < 1e-12
assert slope == 2 and experience.observed_rate.eq(0.02).all()
assert abs(threshold - 6146.56) < 1e-8 and abs(weight - 0.25) < 1e-12
assert abs(blend - 0.0105) < 1e-12
assert abs(survivors - 99004.9833749168) < 1e-8
assert expected_lapses == 32 and actual_to_expected == 0.75
assert abs(by_duration.loc["early select", "observed_minus_adjusted"]
           - 10 / 3) < 1e-12
assert abs(by_duration.loc["later ultimate", "observed_minus_adjusted"]
           + 10 / 3) < 1e-12
