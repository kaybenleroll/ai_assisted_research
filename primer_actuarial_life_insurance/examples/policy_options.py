import pandas as pd


# Premiums buy units at the start-of-year price. Charges cancel units
# at the same price; the investment return then changes the unit price.
units = 100.0
unit_price = 10.0
annual_premium = 1000.0
policy_rows = []

for year, investment_return, charge in [(1, 0.10, 30), (2, -0.10, 40)]:
    units_bought = annual_premium / unit_price
    units_cancelled = charge / unit_price
    units += units_bought - units_cancelled
    unit_price *= 1 + investment_return
    fund_value = units * unit_price

    policy_rows.append({
        "year": year,
        "units_bought": units_bought,
        "units_cancelled": units_cancelled,
        "closing_units": units,
        "closing_price": unit_price,
        "fund_value": fund_value,
    })

policy = pd.DataFrame(policy_rows)
print(policy.to_string(index=False))
assert abs(policy.loc[0, "fund_value"] - 2167) < 1e-8
assert abs(policy.loc[1, "fund_value"] - 2814.30) < 1e-8

# This contract pays the greater of the fund and £3,000 on death.
death_benefit = max(policy.loc[1, "fund_value"], 3000)
print("Year-two death benefit:", death_benefit)
assert death_benefit == 3000


# Death and lapse precede maturity; 95% remain for the guarantee.
scenarios = pd.DataFrame({
    "fund": [80.0, 120.0],
    "probability": [0.5, 0.5],
})
scenarios["top_up"] = (100 - scenarios["fund"]).clip(lower=0)
expected_top_up = (scenarios["probability"] * scenarios["top_up"]).sum()
present_value = 0.95 * expected_top_up / 1.05
print(scenarios.to_string(index=False))
print("Discounted top-up per opening policy:", round(present_value, 4))
assert abs(present_value - 9.047619047619047) < 1e-10


# Independent lives: income is paid when at least one survives.
annuity = pd.DataFrame({
    "year": [1, 2],
    "payment": [1000.0, 1030.0],
    "survival_a": [0.9, 0.81],
    "survival_b": [0.8, 0.64],
})
annuity["either_alive"] = 1 - (1 - annuity["survival_a"]) * (1 - annuity["survival_b"])
annuity["present_value"] = (
    annuity["payment"] * annuity["either_alive"] / 1.05 ** annuity["year"]
)
print(annuity.to_string(index=False))
assert abs(annuity["present_value"].sum() - 1803.6716553287981) < 1e-8
