"""Two-year shareholder cash flows and values in £000."""
import pandas as pd

premium = 120.0
acquisition = 150.0
initial_capital = 100.0
rate = 0.10
years = pd.DataFrame({
    "year": [1, 2],
    "claims": [40.0, 60.0],
    "expenses": [20.0, 20.0],
    "reserve_close": [50.0, 0.0],
    "capital_close": [70.0, 0.0],
}).set_index("year").sort_index()

# Acquisition and the first capital contribution both occur at issue.
initial = -acquisition - initial_capital
discount = (1 + rate) ** -years.index
print(f"Issue cash (£000): {initial:.2f}")


def project(schedule):
    # Every closing balance becomes the next year's opening balance.
    flows = schedule.sort_index().copy()
    reserve = flows["reserve_close"]
    capital = flows["capital_close"]
    flows["reserve_open"] = reserve.shift(fill_value=0)
    flows["reserve_release"] = flows.reserve_open - reserve
    flows["capital_open"] = capital.shift(fill_value=initial_capital)
    flows["capital_release"] = flows.capital_open - capital

    flows["claims_and_maintenance"] = flows.claims + flows.expenses
    flows["cash_to_shareholder"] = (
        premium - flows.claims_and_maintenance
        + flows["reserve_release"] + flows["capital_release"]
    )
    flows["present_value"] = flows["cash_to_shareholder"] * discount
    return flows


# Each extra £1,000 of annual premium adds the sum of the discount factors.
base = project(years)
npv = initial + base["present_value"].sum()
premium_factor = sum(discount)
premium_increase = -npv / premium_factor
required_premium = premium + premium_increase
print("Premium factor and annual increase (£000):",
      premium_factor, premium_increase)
print("Base (£000)")
print(base.round(4).to_string())
print(f"NPV: {npv:.2f}, break-even annual premium: {required_premium:.2f}")

# Delay part of the capital release and revalue the entire schedule.
revised = years.copy()
revised.loc[1, "capital_close"] = 90.0
transfer = project(revised)
transfer_npv = initial + transfer["present_value"].sum()
transfer_change = transfer_npv - npv
delayed_capital = revised.loc[1, "capital_close"] - years.loc[1, "capital_close"]
print("Delayed capital and value lost (£000):", delayed_capital, -transfer_change)
print("Revised capital (£000)")
print(transfer.round(4).to_string())
print(f"Revised NPV: {transfer_npv:.2f}, change: {transfer_change:.2f}")

# With unchanged expiry balances, changing release dates preserves total cash.
base_total = base.cash_to_shareholder.sum()
total_change = base_total - transfer.cash_to_shareholder.sum()
assert abs(total_change) < 1e-8
