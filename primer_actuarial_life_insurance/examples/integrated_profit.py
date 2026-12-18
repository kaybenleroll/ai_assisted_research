"""Illustrative two-year shareholder cash flow; portfolio amounts in £000."""
import pandas as pd

premium = 120.0  # Aggregate annual premium, £000.
rate = 0.10
# All amounts below occur at year end; reserves and capital are closing balances.
years = pd.DataFrame({
    "year": [1, 2],
    "claims": [40.0, 60.0],
    "expenses": [20.0, 20.0],
    "reserve_open": [0.0, 50.0],
    "reserve_close": [50.0, 0.0],
    "capital_open": [100.0, 70.0],
    "capital_close": [70.0, 0.0],
})
# Reserve and capital releases are opening balances less closing balances.
years["cash_to_shareholder"] = (
    premium - years["claims"] - years["expenses"]
    + years["reserve_open"] - years["reserve_close"]
    + years["capital_open"] - years["capital_close"]
)
years["present_value"] = (
    years["cash_to_shareholder"] / (1 + rate) ** years["year"]
)

initial = -150.0 - 100.0  # Acquisition expense and capital funded at issue.
npv = initial + years["present_value"].sum()

# Each equal annual premium increment has this present-value factor.
factor = sum(1 / (1 + rate) ** t for t in years["year"])
required_premium = premium - npv / factor

assert years["cash_to_shareholder"].tolist() == [40.0, 160.0]
assert abs(npv - (-81.40495867768595)) < 1e-10
assert abs(required_premium - 3505 / 21) < 1e-10

# Keep more capital through year one and release it at expiry.
transfer_npv = initial + 20 / 1.10 + 180 / 1.10**2
assert abs(transfer_npv - (-83.05785123966942)) < 1e-10
assert abs(npv - transfer_npv - (20 / 1.10 - 20 / 1.10**2)) < 1e-10
print(years.to_string(index=False))
print(f"issue cash: {initial:.2f}; NPV: {npv:.2f}")
print(f"break-even annual premium: {required_premium:.2f}")
