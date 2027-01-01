import pandas as pd

# Fix the issue price before changing the mortality used to project claims.
issue_q = 0.01
benefit = 100000
expense, allowance = 20, 10
interest = 0.03
premium = benefit * issue_q / (1 + interest) + expense + allowance
print(f"Issue premium per policy (£): {premium:.6f}")

# One row per mortality assumption and year. Start flows earn interest.
scenarios = pd.DataFrame({"mortality": [issue_q, 0.012, 0.015]}).drop_duplicates()
years = scenarios.merge(pd.DataFrame({"year": range(1, 11)}), how="cross")
years["in_force"] = 1000 * (1 - years.mortality) ** (years.year - 1)
years["start_net"] = years.in_force * (premium - expense)
years["claims"] = years.in_force * years.mortality * benefit
years["year_end_surplus"] = years.start_net * (1 + interest) - years.claims
years["present_value"] = years.year_end_surplus / (1 + interest) ** years.year

first_year = years.loc[years.year == 1].set_index("mortality")
results = pd.DataFrame({
    "first_year": first_year.year_end_surplus,
    "issue_date_pv": years.groupby("mortality").present_value.sum(),
})
print(years.round(2).to_string(index=False))
print(results.round(2).to_string())

# Independent allowance and geometric-sum targets for the original cases.
targets = {0.01: (10300, 84216.6113), 0.015: (-489700, -3920644.9488)}
for mortality, (first, pv) in targets.items():
    if mortality in results.index:
        assert abs(results.loc[mortality, "first_year"] - first) < 0.01
        assert abs(results.loc[mortality, "issue_date_pv"] - pv) < 0.01
