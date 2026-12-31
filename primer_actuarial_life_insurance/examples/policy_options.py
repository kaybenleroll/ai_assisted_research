import pandas as pd

# Each row gives the start premium and charge (£), then the price return.
terms = pd.DataFrame({
    "year": [1, 2],
    "premium": [1000.0, 1000.0],
    "charge": [30, 40],
    "price_return": [0.10, -0.10],
})


minimum = 3000


def project(schedule):
    units, price = 100.0, 10.0
    rows = []
    for row in schedule.sort_values("year").itertuples():
        if min(row.premium, row.charge) < 0 or row.price_return <= -1:
            raise ValueError("Require non-negative cash inputs and positive prices")

        # Buy first. Never cancel more units than the policy owns.
        bought = row.premium / price
        available = units + bought
        # Suppress floating-point noise at exact payment.
        balance = round(available * price - row.charge, 10)
        shortfall = max(-balance, 0)
        covered = balance >= 0
        units = max(balance, 0) / price
        cancelled = available - units

        price *= 1 + row.price_return
        fund = units * price
        rows.append({
            "year": row.year, "bought": bought, "cancelled": cancelled,
            "units": units, "price": price, "fund": fund,
            "shortfall": shortfall, "covered": covered,
        })
        if not covered:
            break  # Immediate termination, no automatic reinstatement.

    # Test the year-two death benefit only if cover continues.
    death_benefit = max(fund, minimum) if covered else 0
    return pd.DataFrame(rows), death_benefit


# A missed second premium makes the severe price fall consequential.
stress = terms.copy()
stress.loc[stress.year == 1, "price_return"] = -0.99
stress.loc[stress.year == 2, "premium"] = 0

# Pay just enough at the second charge date to preserve cover.
missed, _ = project(stress)
exact = stress.copy()
exact.loc[exact.year == 2, "premium"] = missed.set_index("year").loc[2, "shortfall"]

results = {}
for label, schedule in [("base", terms), ("stress", stress), ("exact", exact)]:
    ledger, benefit = project(schedule)
    results[label] = (ledger.set_index("year"), benefit)
    print(label)
    print(ledger.round(6).to_string(index=False))
    print(f"Year-two death benefit £{benefit:.2f}")
    assert (ledger.units >= 0).all() and (ledger.fund >= 0).all()


# Only the top-up is outside the unit account in the base contract.
base, benefit = results["base"]
fund = base.loc[2, "fund"]
top_up = benefit - fund
alternative = fund + minimum
death_probability, admin_expense, interest = 0.01, 45, 0.03
charge = terms.set_index("year").loc[2, "charge"]
expected_top_up = death_probability * top_up
non_unit = (admin_expense + expected_top_up) / (1 + interest) - charge
print("Year-two opening unit reserve (£):", base.loc[1, "fund"])
print("Base top-up, alternative benefit, expected top-up and non-unit reserve (£):",
      top_up, alternative, expected_top_up, non_unit)
print("Exact premium (£):", exact.set_index("year").loc[2, "premium"])

assert abs(top_up - 185.70) < 1e-8 and abs(alternative - 5814.30) < 1e-8
assert abs(non_unit - 5.492233009708734) < 1e-8
assert results["stress"][1] == 0 and results["exact"][1] == minimum
assert results["exact"][0].loc[2, "fund"] == 0
assert results["exact"][0].loc[2, "covered"]
