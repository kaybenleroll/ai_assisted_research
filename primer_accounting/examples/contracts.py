"""Beacon and Quay: advance receipts, service and incurred-claim schedules."""

import pandas as pd

from ledger import read


def service_schedule(contracts, company, *, start_override=None, renew=True):
    contract = contracts.set_index("company", verify_integrity=True).loc[company]
    start = start_override or contract["start_date"]
    receipt_month = contract["receipt_date"].to_period("M").to_timestamp()
    hosting_start = min(contract["start_date"], start)
    months = int(contract["months"])
    assert months == contract["months"] and months > 0
    assert start.day == hosting_start.day == 1
    assert contract["receipt_date"] <= start

    # Keep whole monthly service units. Include earlier cash receipts even
    # when they fall on the last day of the previous reporting month.
    service_dates = pd.date_range(start, periods=months, freq="MS")
    dates = pd.date_range(min(receipt_month, hosting_start), service_dates.max(), freq="MS")
    schedule = pd.DataFrame({"month": dates})

    # Work in integer pence. Allocate any spare pennies to the earliest
    # service months so the contract liability finishes at exactly zero.
    price, opening, hosting = (round(contract[name] * 100) for name in
                               ["amount", "opening_equity", "monthly_hosting"])
    assert price >= 0 and hosting >= 0
    base, spare = divmod(price, months)
    service = pd.Series(base, index=service_dates)
    service.iloc[:spare] += 1
    schedule["cash_receipt"] = schedule["month"].eq(receipt_month) * price
    schedule["revenue"] = schedule["month"].map(service).fillna(0).astype(int)
    # Hosting begins at the planned activation, even if access is delayed.
    schedule["hosting"] = schedule["month"].ge(hosting_start) * hosting
    schedule["remaining_service"] = (schedule["cash_receipt"] - schedule["revenue"]).cumsum()
    schedule["cash"] = opening + (schedule["cash_receipt"] - schedule["hosting"]).cumsum()
    schedule["equity"] = opening + (schedule["revenue"] - schedule["hosting"]).cumsum()
    assert (schedule["cash"] == schedule["remaining_service"] + schedule["equity"]).all()
    assert schedule["remaining_service"].iloc[-1] == 0

    # Return monetary columns in pounds. The contract's recurring rate is
    # the equal monthly price, independent of the timing of penny allocation.
    schedule = schedule.set_index("month") / 100
    schedule["active_monthly_rate"] = schedule.index.isin(service_dates) * (price / 100 / months)
    schedule["renewal_forecast"] = price / 100 if renew else 0
    return schedule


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
    # Combine the schedules in pence, including any fractional-pound amounts.
    schedule = (schedule.reindex(months).fillna(0) * 100).round().astype(int)
    opening_equity = round(opening_equity * 100)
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
    return schedule / 100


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

    # Receipt before the reporting year creates an opening liability. £1,206
    # earns £100.50 each month, with no hosting charge in December.
    prepaid = contracts.copy()
    prepaid.loc[prepaid["company"] == "Beacon", "receipt_date"] = pd.Timestamp("2025-12-31")
    prepaid.loc[prepaid["company"] == "Beacon", "amount"] = 1206
    early = service_schedule(prepaid, "Beacon")
    december = early.loc["2025-12-01"]
    assert december["cash_receipt"] == 1206 and december["remaining_service"] == 1206
    assert december["revenue"] == december["hosting"] == 0
    assert december["cash"] == 6206 and december["equity"] == 5000
    assert early.loc[jan, "revenue"] == 100.50 and early.loc[jan, "cash_receipt"] == 0
    assert early.loc[feb, "remaining_service"] == 1005 and early.loc[feb, "cash"] == 6146
    assert early.loc[feb, "equity"] == 5141
    assert early["revenue"].sum() == 1206 and early.iloc[-1]["remaining_service"] == 0

    # A spare penny is recognised once, in January, and never left as a residual.
    prepaid = prepaid.astype({"amount": float})
    prepaid.loc[prepaid["company"] == "Beacon", "amount"] = 1206.01
    pennies = service_schedule(prepaid, "Beacon")
    assert pennies.loc[jan, "revenue"] == 100.51 and pennies.loc[feb, "revenue"] == 100.50
    assert round(pennies["revenue"].sum() * 100) == 120601
    assert pennies.iloc[-1]["remaining_service"] == 0
    assert pennies.iloc[-1]["cash"] == 5846.01
    print("Beacon early receipt and uneven-penny schedule (£)")
    print(pennies[["cash_receipt", "revenue", "remaining_service"]].to_string())
    print(f"Total allocated revenue (£): {pennies['revenue'].sum():.2f}")

    # The additional fire estimate belongs to February's close under the
    # case convention. No cash changes. A delivered workshop creates a debt.
    revised_claims = pd.concat([claims, pd.DataFrame([{
        "record_id": "NEW-FIRE-BI", "record_date": pd.Timestamp("2026-02-28"),
        "event_id": "FIRE", "occurrence_date": "2026-01-12",
        "notification_date": "2026-01-20", "coverage": "Interruption",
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
