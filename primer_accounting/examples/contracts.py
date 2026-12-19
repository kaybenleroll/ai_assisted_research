"""Beacon and Quay: advance receipts, service and incurred-claim schedules."""

import pandas as pd

from ledger import read


def service_schedule(contracts, company, *, start_override=None, renew=True):
    contract = contracts.set_index("company").loc[company]
    start = start_override or contract["start_date"]
    # One equal unit of service each month. A later activation shifts
    # the whole promised year, including its end date.
    service_dates = pd.date_range(start, periods=int(contract["months"]), freq="MS")
    dates = pd.date_range(contract["receipt_date"], end=service_dates.max(), freq="MS")
    schedule = pd.DataFrame({"month": dates})
    schedule["cash_receipt"] = schedule["month"].eq(contract["receipt_date"]) * contract["amount"]
    schedule["revenue"] = schedule["month"].isin(service_dates) * (
        contract["amount"] // contract["months"]
    )
    schedule["hosting"] = contract["monthly_hosting"]
    schedule["remaining_service"] = (schedule["cash_receipt"] - schedule["revenue"]).cumsum()
    schedule["cash"] = contract["opening_equity"] + (
        schedule["cash_receipt"] - schedule["hosting"]
    ).cumsum()
    schedule["equity"] = contract["opening_equity"] + (
        schedule["revenue"] - schedule["hosting"]
    ).cumsum()
    schedule["active_monthly_rate"] = schedule["revenue"]
    schedule["renewal_forecast"] = contract["amount"] if renew else 0
    assert (schedule["cash"] == schedule["remaining_service"] + schedule["equity"]).all()
    return schedule.set_index("month")


def claims_schedule(contracts, claims):
    coverage = service_schedule(contracts, "Quay")
    opening_equity = contracts.set_index("company").loc["Quay", "opening_equity"]
    recorded = claims.assign(month=claims["record_date"].dt.to_period("M").dt.to_timestamp())
    assert recorded["record_id"].is_unique
    assert recorded["kind"].isin(["estimate_change", "payment"]).all()
    assert (recorded["month"] >= coverage.index.min()).all()
    changes = recorded.pivot_table(index="month", columns="kind", values="amount",
                                   aggfunc="sum", fill_value=0)
    changes = changes.reindex(columns=["estimate_change", "payment"], fill_value=0)

    # Claims can run off well after the end of coverage. Include every month
    # through the latest claim record, with zero service revenue after expiry.
    # A revision of estimated incurred claims affects profit; payment settles
    # the liability and affects cash.
    last_month = max(coverage.index.max(), recorded["month"].max())
    months = pd.date_range(coverage.index.min(), last_month, freq="MS", name="month")
    schedule = coverage[["cash_receipt", "revenue", "hosting"]].join(changes, how="outer")
    schedule = schedule.reindex(months).fillna(0).astype(int)
    schedule["remaining_service"] = (schedule["cash_receipt"] - schedule["revenue"]).cumsum()
    schedule["incurred_claims"] = (schedule["estimate_change"] - schedule["payment"]).cumsum()
    schedule["cash"] = opening_equity + (
        schedule["cash_receipt"] - schedule["hosting"] - schedule["payment"]
    ).cumsum()
    schedule["equity"] = opening_equity + (
        schedule["revenue"] - schedule["hosting"] - schedule["estimate_change"]
    ).cumsum()
    schedule["service_result"] = schedule["revenue"] - schedule["estimate_change"]
    assert (schedule["incurred_claims"] >= 0).all()
    assert (schedule["cash"] == schedule["remaining_service"] +
            schedule["incurred_claims"] + schedule["equity"]).all()
    return schedule


if __name__ == "__main__":
    contracts = read("service_contracts", ["receipt_date", "start_date"])
    claims = read("claims", ["record_date"])

    beacon = service_schedule(contracts, "Beacon")
    delayed = service_schedule(contracts, "Beacon", start_override=pd.Timestamp("2026-02-01"))
    cancelled = service_schedule(contracts, "Beacon", renew=False)
    quay = claims_schedule(contracts, claims)
    omitted = claims_schedule(contracts, claims.loc[claims["record_id"] != "IBNR-FEB"])
    feb = pd.Timestamp("2026-02-01")
    jan = pd.Timestamp("2026-01-01")

    assert beacon.loc[feb, "cash"] == 6140
    assert beacon.loc[feb, "remaining_service"] == 1000
    assert beacon.loc[feb, "equity"] == 5140
    assert delayed.loc[feb, "remaining_service"] == 1100
    assert delayed.loc[feb, "equity"] == 5040
    assert delayed["revenue"].sum() == 1200
    assert delayed.index.max() == pd.Timestamp("2027-01-01")
    assert cancelled.loc[feb, "remaining_service"] == 1000
    assert cancelled.loc[feb, "renewal_forecast"] == 0
    assert quay.loc[jan, "incurred_claims"] == 800
    assert quay.loc[feb, "incurred_claims"] == 1200
    assert quay.loc[feb, "remaining_service"] == 10000
    assert quay.loc[feb, "cash"] == 16300
    assert quay.loc[feb, "equity"] == 5100
    assert omitted.loc[feb, "equity"] == 5600

    # The additional fire estimate belongs to February's close under the
    # case convention. No cash changes. A delivered workshop creates a debt.
    revised_claims = pd.concat([claims, pd.DataFrame([{
        "record_id": "NEW-FIRE-BI", "record_date": pd.Timestamp("2026-02-28"),
        "event_id": "FIRE", "coverage": "Interruption",
        "kind": "estimate_change", "amount": 600,
    }])], ignore_index=True)
    revised_quay = claims_schedule(contracts, revised_claims)
    feb_workshop_profit = beacon.loc[feb, "revenue"] - beacon.loc[feb, "hosting"] + 600
    assert revised_quay.loc[feb, "incurred_claims"] == 1800
    assert revised_quay.loc[feb, "equity"] == 4500
    assert revised_quay.loc[feb, "cash"] == 16300
    assert feb_workshop_profit == 670

    # Separate run-off scenario for the January 2026 fire. Settlement more
    # than twelve months later changes cash and incurred claims without
    # reopening cover or earning additional premium.
    runoff_records = read("claims_runoff", ["record_date"])
    runoff = claims_schedule(contracts, pd.concat([claims, runoff_records], ignore_index=True))
    after_expiry = runoff.loc["2027-01":"2027-03"]
    assert after_expiry["revenue"].eq(0).all()
    assert after_expiry["remaining_service"].eq(0).all()
    assert after_expiry.loc["2027-01-01", "payment"] == 400
    assert after_expiry.loc["2027-01-01", "cash"] == 15900
    assert after_expiry.loc["2027-01-01", "equity"] == 15100
    assert after_expiry.loc["2027-02-01", "incurred_claims"] == 800
    assert after_expiry.loc["2027-03-01", "incurred_claims"] == 700
    assert after_expiry.loc["2027-03-01", "cash"] == 15600
    assert after_expiry.loc["2027-03-01", "equity"] == 14900
    assert after_expiry.loc["2027-03-01", "service_result"] == -200

    print("Dates identify the service or run-off month; revenue and expenses cover that month.")
    print("Cash, service owed, incurred claims and equity are balances at month-end.")
    print("Beacon monthly access schedule (£)\n", beacon.to_string())
    print("\nBeacon with February activation (£)\n", delayed.to_string())
    print("\nQuay through February (£)\n", quay.loc[:feb].to_string())
    print("\nQuay with omitted IBNR (£)\n", omitted.loc[:feb].to_string())
    print("\nQuay revised January fire estimate (£)\n", revised_quay.loc[:feb].to_string())
    print(f"\nBeacon February profit after separate workshop (£) {feb_workshop_profit}")
    print("\nQuay post-coverage claims run-off (£)\n", runoff.loc["2026-12":"2027-03"].to_string())
