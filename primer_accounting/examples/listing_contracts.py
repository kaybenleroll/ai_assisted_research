import pandas as pd

claims = pd.read_csv("examples/claims.csv", parse_dates=["record_date"])
claims["month"] = claims["record_date"].dt.to_period("M")

# Group by record month. A payment reduces the liability, not the expense.
monthly = claims.pivot_table(
    index="month", columns="kind", values="amount",
    aggfunc="sum", fill_value=0,
)
# Carry the balance forward in chronological order.
monthly = monthly.sort_index()
movement = monthly["estimate_change"] - monthly["payment"]
monthly["incurred_claims"] = movement.cumsum()

print("Quay incurred claims roll-forward (£)")
print(monthly.to_string())

# Check the original schedule or the March settlement exercise.
january = monthly.loc[pd.Period("2026-01")]
february = monthly.loc[pd.Period("2026-02")]
settlement = claims.set_index("record_id", verify_integrity=True).loc["PAY-P2"]
assert january["incurred_claims"] == 800
assert february["estimate_change"] == 700
if settlement["month"] == pd.Period("2026-03"):
    assert february["incurred_claims"] == 1500
else:
    assert february["incurred_claims"] == 1200
