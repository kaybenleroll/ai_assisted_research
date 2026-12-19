import pandas as pd

claims = pd.read_csv("examples/claims.csv", parse_dates=["record_date"])
claims["month"] = claims["record_date"].dt.to_period("M")

# The estimates are changes in incurred losses, not payments.
monthly = claims.pivot_table(
    index="month", columns="kind", values="amount",
    aggfunc="sum", fill_value=0,
)
monthly["incurred_claims"] = (monthly["estimate_change"] - monthly["payment"]).cumsum()
print("Quay incurred claims roll-forward (£)")
print(monthly.to_string())
assert monthly.loc[pd.Period("2026-02"), "incurred_claims"] == 1200
