import pandas as pd

# Each row gives the start premium and charge (£), then the price return.
terms = pd.DataFrame({
    "year": [1, 2],
    "premium": [1000, 1000],
    "charge": [30, 40],
    "price_return": [0.10, -0.10],
})


def project(schedule):
    units, price = 100.0, 10.0
    rows = []
    for row in schedule.itertuples():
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
    death_benefit = max(fund, 3000) if covered else 0
    return pd.DataFrame(rows), death_benefit


# A missed second premium makes the severe price fall consequential.
stress = terms.copy()
stress.loc[stress.year == 1, "price_return"] = -0.99
stress.loc[stress.year == 2, "premium"] = 0

for label, schedule in [("base", terms), ("stress", stress)]:
    ledger, benefit = project(schedule)
    print(label)
    print(ledger.round(6).to_string(index=False))
    print(f"Year-two death benefit £{benefit:.2f}")
    assert (ledger.units >= 0).all() and (ledger.fund >= 0).all()
