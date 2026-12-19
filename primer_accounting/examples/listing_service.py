import pandas as pd

contracts = pd.read_csv("examples/service_contracts.csv", parse_dates=["start_date"])
beacon = contracts.set_index("company", verify_integrity=True).loc["Beacon"]

# Pay once, earn revenue month by month as access is provided.
# Each row represents a whole service month, with service owed at its end.
service_months = pd.date_range(
    beacon["start_date"], periods=int(beacon["months"]), freq="MS",
).to_period("M")
schedule = pd.DataFrame({
    "service_month": service_months,
    "revenue_earned_in_month": beacon["amount"] // beacon["months"],
})
schedule["service_owed_at_month_end"] = (
    beacon["amount"] - schedule["revenue_earned_in_month"].cumsum()
)

print("Beacon subscription schedule (£)")
print(schedule.to_string(index=False))
february = schedule.loc[schedule["service_month"] == pd.Period("2026-02", freq="M")]
assert len(february) == 1 and february["service_owed_at_month_end"].sum() == 1000
