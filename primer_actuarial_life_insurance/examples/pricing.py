import pandas as pd


cohort_size = 1000
# Separate three-policy extract. Count days from issue up to, but not including, exit.
start = pd.Timestamp("2027-01-01")
end = pd.Timestamp("2028-01-01")
extract = pd.DataFrame({
    "policy": ["A", "B", "C"],
    "event": ["death", "lapse", "none"],
    "exit_date": pd.to_datetime(["2027-06-30", "2027-09-30", None]),
})
extract["covered_at_end"] = extract.exit_date.isna()
extract["days"] = (extract.exit_date.fillna(end) - start).dt.days
extract["person_years"] = extract.days / (end - start).days
event_counts = extract.event.value_counts()
print(extract.to_string(index=False))
print("Opening, deaths, lapses and closing:", len(extract),
      event_counts["death"], event_counts["lapse"], extract.covered_at_end.sum())

fragment_fraction = event_counts["death"] / len(extract)
absent_records = cohort_size - len(extract)
print("Fragment death fraction and absent records:", fragment_fraction, absent_records)

# Same two rates, different population weights.
mix = pd.DataFrame({"q": [0.005, 0.015], "portfolio": [200, 800]})
reference_q = mix.q.mean()
mix["deaths"] = mix.portfolio * mix.q
portfolio_q = mix.deaths.sum() / mix.portfolio.sum()
reference_deaths = reference_q * mix.portfolio.sum()
print("Reference and portfolio probabilities:", reference_q, portfolio_q)
print("Expected deaths by group:", mix.deaths.tolist())
print("Reference, portfolio and understatement:", reference_deaths,
      mix.deaths.sum(), mix.deaths.sum() - reference_deaths)

# The main contract and the smaller transfer case use the same timing.
interest = 0.03
death_benefit = 100000
expense, allowance = 20, 10
issue_q = 0.01

def price(q, lapse, entrants=cohort_size):
    # Both inputs describe mutually exclusive exits in the same year.
    if not (0 <= q <= 1 and 0 <= lapse <= 1 and q + lapse <= 1):
        raise ValueError("q and lapse must be non-negative and sum to at most one")

    year = pd.Series(range(1, 11))
    in_force_probability = (1 - q - lapse) ** (year - 1)
    death_probability = in_force_probability * q
    lapse_probability = in_force_probability * lapse
    discount_factor = 1 / (1 + interest)

    # Counts describe the cohort; present values are per issued policy.
    table = pd.DataFrame(
        {
            "year": year,
            "in_force": entrants * in_force_probability,
            "deaths": entrants * death_probability,
            "lapses": entrants * lapse_probability,
            "benefit_pv": death_benefit * death_probability * discount_factor**year,
            "premium_unit_pv": in_force_probability * discount_factor ** (year - 1),
        }
    )

    table["after_year"] = table.in_force - table.deaths - table.lapses

    # Equate the expected present values of benefits and premiums.
    benefit = table["benefit_pv"].sum()
    annuity = table["premium_unit_pv"].sum()
    net_premium = benefit / annuity

    return table, benefit, annuity, net_premium


for label, lapse in [("base", 0), ("lapse", 0.02)]:
    table, benefit, annuity, net = price(q=issue_q, lapse=lapse)
    gross = net + expense + allowance

    print(label)
    print(table.to_string(index=False, float_format=lambda x: f"{x:.6f}"))
    print(
        f"benefit={benefit:.6f} annuity={annuity:.6f} "
        f"net={net:.6f} gross={gross:.6f}"
    )

# Move each premium to year end, conditional on surviving that year.
base, benefit, annuity, net = price(issue_q, 0)
arrears_factor = annuity * (1 - issue_q) / (1 + interest)
arrears_premium = benefit / arrears_factor
print("Base arrears premium (£):", arrears_premium)

# Different entrants and competing probabilities, same count convention.
transfer, _, _, _ = price(0.02, 0.03, entrants=500)
transfer = transfer.set_index("year")
print("Transfer: remaining after year one and deaths in year two:",
      transfer.loc[1, "after_year"], transfer.loc[2, "deaths"])

# Independent benchmark for the stated base assumptions.
assert abs(net - 970.873786407767) < 1e-8
assert abs(arrears_premium - 100000 / 99) < 1e-8
assert transfer.loc[1, "after_year"] == 475 and transfer.loc[2, "deaths"] == 9.5
assert event_counts["death"] == event_counts["lapse"] == 1
assert extract.covered_at_end.sum() == 1 and extract.days.sum() == 817
assert abs(reference_q - 0.01) < 1e-12 and abs(portfolio_q - 0.013) < 1e-12
assert abs(mix.deaths.sum() - reference_deaths - 3) < 1e-12
