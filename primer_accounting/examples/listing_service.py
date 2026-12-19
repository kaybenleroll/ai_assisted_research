import pandas as pd

contracts = pd.read_csv("examples/service_contracts.csv",
                        parse_dates=["receipt_date", "start_date"])
beacon = contracts.set_index("company", verify_integrity=True).loc["Beacon"]
receipt_month = beacon["receipt_date"].to_period("M").to_timestamp()
service_months = pd.date_range(
    beacon["start_date"], periods=int(beacon["months"]), freq="MS",
)
months = pd.date_range(
    min(receipt_month, service_months.min()), service_months.max(), freq="MS",
)

# Split the price in pence; the earliest service months receive any spare pennies.
price = round(beacon["amount"] * 100)
base, spare = divmod(price, len(service_months))
earned = pd.Series(base, index=service_months)
earned.iloc[:spare] += 1
schedule = pd.DataFrame(index=months.rename("month"))
schedule["cash_receipt"] = (months == receipt_month) * price
schedule["revenue"] = earned.reindex(months, fill_value=0)
schedule["remaining_service"] = (schedule["cash_receipt"] - schedule["revenue"]).cumsum()
assert len(schedule) == len(months)
assert schedule["cash_receipt"].sum() == schedule["revenue"].sum() == price
assert schedule["remaining_service"].iloc[-1] == 0

# Check the worked January-start cases in pence, without fixing other inputs.
if beacon["start_date"] == pd.Timestamp("2026-01-01") and beacon["months"] == 12:
    february = schedule.loc["2026-02-01", "remaining_service"]
    if price == 120000 and beacon["receipt_date"] == pd.Timestamp("2026-01-01"):
        assert len(schedule) == 12 and february == 100000
    if price == 120601 and beacon["receipt_date"] == pd.Timestamp("2025-12-31"):
        assert len(schedule) == 13 and schedule["cash_receipt"].iloc[0] == 120601
        assert schedule["revenue"].tolist() == [0, 10051] + [10050] * 11
        assert february == 100500

# The receipt belongs to its calendar month; the liability is a closing balance.
schedule = schedule / 100
print("Beacon subscription schedule (£)")
print(schedule.to_string(float_format="{:.2f}".format))
