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
schedule_pence = pd.DataFrame(index=months.rename("month"))
schedule_pence["cash_receipt"] = (months == receipt_month) * price
schedule_pence["revenue"] = earned.reindex(months, fill_value=0)
movement = schedule_pence["cash_receipt"] - schedule_pence["revenue"]
schedule_pence["remaining_service"] = movement.cumsum()

# The receipt belongs to its calendar month; the liability is a closing balance.
schedule = schedule_pence / 100
print("Beacon subscription schedule (£)")
print(schedule.to_string(float_format="{:.2f}".format))

# Check the original pence amounts, independent of display rounding.
assert len(schedule_pence) == len(months)
assert schedule_pence["cash_receipt"].sum() == schedule_pence["revenue"].sum() == price
assert schedule_pence["remaining_service"].iloc[-1] == 0

# Check the worked January-start cases in pence, without fixing other inputs.
if beacon["start_date"] == pd.Timestamp("2026-01-01") and beacon["months"] == 12:
    february = schedule_pence.loc["2026-02-01", "remaining_service"]
    if price == 120000 and beacon["receipt_date"] == pd.Timestamp("2026-01-01"):
        assert len(schedule_pence) == 12 and february == 100000
    if price == 120601 and beacon["receipt_date"] == pd.Timestamp("2025-12-31"):
        assert len(schedule_pence) == 13
        assert schedule_pence["cash_receipt"].iloc[0] == 120601
        assert schedule_pence["revenue"].tolist() == [0, 10051] + [10050] * 11
        assert february == 100500
