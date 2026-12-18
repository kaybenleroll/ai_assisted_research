import pandas as pd


# A synthetic closed cohort: coverage begins 1 January 2027.
start = pd.Timestamp("2027-01-01")
end = pd.Timestamp("2028-01-01")
cutoff = pd.Timestamp("2028-01-31")
death_date = pd.Timestamp("2027-06-30")

policies = pd.DataFrame({"policy_id": range(1, 1001)})
policies["issue_date"] = start
policies["termination_date"] = pd.NaT
policies.loc[policies["policy_id"] <= 14, "termination_date"] = death_date

# Claims are reported separately: two arrive after the extract cutoff.
claims = pd.DataFrame({"policy_id": range(1, 15)})
claims["death_date"] = death_date
claims["reported_date"] = pd.Timestamp("2027-12-01")
claims.loc[claims["policy_id"] >= 13, "reported_date"] = pd.Timestamp(
    "2028-02-01"
)

assert policies["policy_id"].is_unique
assert claims["policy_id"].is_unique
assert claims["policy_id"].isin(policies["policy_id"]).all()

# Count days from issue inclusive to termination exclusive, bounded by the year.
policies["exposure_end"] = (
    policies["termination_date"].fillna(end).clip(upper=end)
)
policies["exposure_start"] = policies["issue_date"].clip(lower=start)
policies["exposure_days"] = (
    policies["exposure_end"] - policies["exposure_start"]
).dt.days
assert (policies["exposure_days"] >= 0).all()
person_years = policies["exposure_days"].sum() / 365

initial_claims = claims.loc[claims["reported_date"] <= cutoff]
terminations = policies.loc[
    policies["termination_date"].notna(),
    ["policy_id", "termination_date"],
]
reconciled = terminations.merge(
    initial_claims[["policy_id", "death_date"]],
    on="policy_id",
    how="left",
    indicator=True,
    validate="one_to_one",
)
missing = reconciled.loc[reconciled["_merge"] == "left_only", "policy_id"]
corrected_claims = claims.merge(
    terminations, on="policy_id", validate="one_to_one"
)
assert len(corrected_claims) == len(claims) == len(terminations)
assert (
    corrected_claims["death_date"] == corrected_claims["termination_date"]
).all()
assert (
    corrected_claims["reported_date"] >= corrected_claims["death_date"]
).all()

expected = len(policies) * 0.01
initial = len(initial_claims)
corrected = len(corrected_claims)
print(f"person-years={person_years:.6f}; missing IDs={missing.tolist()}")
print(f"expected={expected:.0f}; initial={initial}; corrected={corrected}")
print(
    f"A/E initial={initial / expected:.2%}; "
    f"corrected={corrected / expected:.2%}"
)
observed_proportion = corrected / len(policies)
print(f"corrected observed one-year death proportion={observed_proportion:.4%}")
print(f"corrected central rate={corrected / person_years:.6f} per person-year")

# Hand benchmarks: 986 full years plus 14 periods of 180 days.
assert abs(person_years - (986 + 14 * 180 / 365)) < 1e-10
assert missing.tolist() == [13, 14]
assert (initial, corrected, expected) == (12, 14, 10)
assert corrected / expected == 1.4
assert corrected / len(policies) == 0.014

# An illustrative weight, not a calibrated credibility model.
table_probability = 0.01
observed_proportion = corrected / len(policies)
weight = 0.5
illustrative_assumption = (
    weight * observed_proportion + (1 - weight) * table_probability
)
print(f"illustrative weighted assumption={illustrative_assumption:.2%}")
assert abs(illustrative_assumption - 0.012) < 1e-12
