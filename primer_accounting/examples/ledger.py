"""Harbour: turn source documents into a journal and two management closes."""

from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent


def read(name, dates=()):
    return pd.read_csv(DATA / f"{name}.csv", parse_dates=list(dates))


def inputs():
    return {
        "events": read("events", ["event_date", "posting_date", "due_date"]),
        "bank": read("bank", ["cleared_date"]),
        "warehouse": read("warehouse", ["date"]),
        "closes": read("close_inputs", ["close_date"]),
        "evidence": read("open_items_evidence", ["close_date"]),
    }


def pairs_to_lines(pairs):
    # Every posting has two lines with the same source and posting reference.
    lines = pairs.melt(
        id_vars=["source_id", "posting", "posting_date", "cash_flow", "amount"],
        value_vars=["debit", "credit"], var_name="side", value_name="account",
    )
    # A negative adjustment reverses the original debit and credit.
    lines["side"] = lines["side"].where(
        lines["amount"] >= 0, lines["side"].map({"debit": "credit", "credit": "debit"}),
    )
    lines["amount"] = lines["amount"].abs()
    lines["signed"] = lines["amount"].where(lines["side"] == "debit", -lines["amount"])
    assert (lines.groupby(["source_id", "posting", "posting_date"])["signed"].sum() == 0).all()
    return lines.drop(columns="amount")


def trial_balance(journal):
    accounts = read("accounts").set_index("account")
    assert journal["account"].isin(accounts.index).all()
    balances = journal.groupby("account")["signed"].sum()
    return accounts.assign(balance=balances).fillna({"balance": 0}).assign(
        balance=lambda t: t["balance"].astype(int),
        debit=lambda t: t["balance"].clip(lower=0).astype(int),
        credit=lambda t: -t["balance"].clip(upper=0).astype(int),
    )


def ordinary_journal(events, warehouse):
    assert events["source_id"].is_unique
    assert warehouse["warehouse_id"].is_unique
    assert (events["posting_date"] == events["event_date"]).all()

    stock_events = events.loc[events["units"].notna()].copy()
    assert (stock_events["units"] * stock_events["unit_price"] == stock_events["amount"]).all()

    # Quantities and costs come from the independent warehouse documents.
    movements = stock_events.merge(warehouse, on="source_id", validate="one_to_one",
                                  suffixes=("", "_warehouse"), how="outer", indicator=True)
    assert (movements["_merge"] == "both").all()
    assert (movements["party"] == movements["party_warehouse"]).all()
    assert (movements["event_date"] == movements["date"]).all()
    expected_units = movements["units"].where(
        movements["event_type"] == "purchase", -movements["units"],
    )
    assert (expected_units == movements["units_warehouse"]).all()
    assert (movements.loc[movements["event_type"] == "purchase", "unit_price"] == 200).all()
    assert (movements["unit_cost"] == 200).all()

    # The settlement reference must identify an invoice for the same party.
    invoices = events.loc[events["event_type"].isin(["credit_sale", "purchase"])]
    settlements = events.loc[events["event_type"].isin(["receipt", "supplier_payment"])]
    matched = settlements.merge(
        invoices, left_on="settles", right_on="source_id", how="left",
        suffixes=("", "_invoice"), validate="many_to_one",
    )
    assert (matched["party"] == matched["party_invoice"]).all()
    assert (matched["event_date"] >= matched["event_date_invoice"]).all()
    assert (matched["event_type_invoice"] ==
            matched["event_type"].map({"receipt": "credit_sale",
                                       "supplier_payment": "purchase"})).all()

    # Recognition rules map one event to one or two postings. Cash and
    # credit sales both remove inventory, independent of the payment date.
    pairs = events.merge(read("posting_rules"), on="event_type", how="left")
    assert pairs["posting"].notna().all()
    pairs = pairs.merge(warehouse[["source_id", "unit_cost"]],
                        on="source_id", how="left", validate="many_to_one")
    pairs["amount"] = pairs["amount"].astype(float).where(
        pairs["basis"] == "amount", pairs["units"] * pairs["unit_cost"],
    ).astype(int)
    return pairs_to_lines(pairs)


def open_items(events, close_date, invoice_type, payment_type):
    posted = events.loc[events["posting_date"] <= close_date]
    invoices = posted.loc[posted["event_type"] == invoice_type,
                          ["source_id", "party", "due_date", "amount"]]
    paid = posted.loc[posted["event_type"] == payment_type].groupby("settles")["amount"].sum()
    items = invoices.rename(columns={"source_id": "invoice", "amount": "billed"}).merge(
        paid.rename("paid"), left_on="invoice", right_index=True,
        how="left", validate="one_to_one",
    )
    items["paid"] = items["paid"].fillna(0).astype(int)
    items["outstanding"] = items["billed"] - items["paid"]
    assert (items["outstanding"] >= 0).all()
    items["days_overdue"] = (close_date - items["due_date"]).dt.days.clip(lower=0)
    return items


def bank_reconciliation(journal, bank, close_date):
    assert bank["bank_id"].is_unique
    book = journal.loc[(journal["account"] == "Bank") &
                       (journal["posting_date"] <= close_date)]
    statement = bank.loc[bank["cleared_date"] <= close_date]
    return pd.concat([
        book.groupby("source_id")["signed"].sum().rename("book"),
        statement.groupby("source_id")["amount"].sum().rename("statement"),
    ], axis=1).fillna(0).astype(int).assign(difference=lambda t: t["book"] - t["statement"])


def validate_accrual_settlements(events, closes):
    # The close register is the evidence for these two accrued obligations.
    # The payee and payment type are fixed by the case's bill conventions.
    bills = pd.concat([
        closes[["utility_bill_id", "close_date", "utility_incurred"]].rename(
            columns={"utility_bill_id": "bill", "utility_incurred": "billed"}
        ).assign(expected_type="utility_payment", expected_party="Utility provider"),
        closes[["interest_statement_id", "close_date", "interest_incurred"]].rename(
            columns={"interest_statement_id": "bill", "interest_incurred": "billed"}
        ).assign(expected_type="interest_payment", expected_party="Bank"),
    ], ignore_index=True)
    assert bills["bill"].notna().all() and bills["bill"].is_unique
    assert not bills["bill"].isin(events["source_id"]).any()
    assert (bills["billed"] >= 0).all()
    payments = events.loc[events["event_type"].isin(["utility_payment", "interest_payment"])]
    matched = payments.merge(bills, left_on="settles", right_on="bill", how="left",
                             validate="many_to_one")
    assert matched["bill"].notna().all()
    assert (matched["event_type"] == matched["expected_type"]).all()
    assert (matched["party"] == matched["expected_party"]).all()
    assert (matched["posting_date"] > matched["close_date"]).all()
    assert (matched["amount"] > 0).all()
    # Several part-payments may settle one bill, but cannot exceed it.
    paid = matched.groupby("bill")["amount"].sum()
    assert (paid <= bills.set_index("bill").loc[paid.index, "billed"]).all()


def close_case(data, reconcile=True):
    events, warehouse = data["events"], data["warehouse"]
    validate_accrual_settlements(events, data["closes"])
    ordinary = ordinary_journal(events, warehouse)
    journal = ordinary.head(0).copy()
    results = {}
    previous_close = pd.Timestamp("2025-12-31")

    # In this case acquisition/availability and payment/service start coincide
    # on the first of a month. Allocate only months within the recorded term.
    allocations = events.loc[events["event_type"].isin(["equipment", "storage"])].copy()
    assert (allocations["event_date"].dt.day == 1).all()
    assert (allocations["terms_months"] > 0).all()
    assert (allocations["terms_months"] % 1 == 0).all()
    assert (allocations["amount"] % allocations["terms_months"] == 0).all()
    allocations["monthly"] = allocations["amount"] / allocations["terms_months"]
    allocations = allocations.merge(pd.DataFrame([
        ("storage", "monthly_service", "Storage", "Prepayments"),
        ("equipment", "depreciation", "Depreciation", "Accumulated depreciation"),
    ], columns=["event_type", "posting", "debit", "credit"]), on="event_type")
    previous_count = 0

    for close in data["closes"].sort_values("close_date").itertuples(index=False):
        date = close.close_date
        period = ordinary.loc[ordinary["posting_date"].between(
            previous_close, date, inclusive="right")]
        journal = pd.concat([journal, period], ignore_index=True)
        unadjusted = trial_balance(journal)

        count_expected = previous_count + warehouse.loc[
            warehouse["date"].between(previous_close, date, inclusive="right"), "units"
        ].sum()
        assert unadjusted.loc["Inventory", "balance"] == count_expected * 200
        shortage = (count_expected - close.physical_units) * 200
        # The allowance is a closing target. The adjustment is the change
        # from the existing credit balance; charging the target twice is wrong.
        loss_change = close.closing_allowance + unadjusted.loc["Loss allowance", "balance"]
        adjustments = pd.DataFrame([
            (close.utility_bill_id, "accrual", "Utilities", "Utilities due", close.utility_incurred),
            (close.interest_statement_id, "accrual", "Interest", "Interest due", close.interest_incurred),
            (close.count_id, "shortage", "Shortage", "Inventory", shortage),
            (close.allowance_id, "allowance", "Credit loss", "Loss allowance", loss_change),
        ], columns=["source_id", "posting", "debit", "credit", "amount"])
        # Select this month's service units using the source dates, not the
        # existence of an invoice somewhere in the full-year register.
        elapsed = (12 * (date.year - allocations["event_date"].dt.year)
                   + date.month - allocations["event_date"].dt.month)
        monthly = allocations.loc[elapsed.ge(0) & elapsed.lt(allocations["terms_months"]),
                                  ["source_id", "posting", "debit", "credit", "monthly"]]
        monthly = monthly.rename(columns={"monthly": "amount"})
        adjustments = pd.concat([adjustments, monthly], ignore_index=True)
        adjustments = pairs_to_lines(adjustments.assign(posting_date=date, cash_flow=""))
        journal = pd.concat([journal, adjustments], ignore_index=True)
        adjusted = trial_balance(journal)

        customers = open_items(events, date, "credit_sale", "receipt")
        suppliers = open_items(events, date, "purchase", "supplier_payment")
        bank_tie = bank_reconciliation(journal, data["bank"], date)
        assert adjusted["debit"].sum() == adjusted["credit"].sum()
        assert customers["outstanding"].sum() == adjusted.loc["Gross receivables", "balance"]
        assert suppliers["outstanding"].sum() == -adjusted.loc["Trade payables", "balance"]
        if reconcile:
            assert (bank_tie["difference"] == 0).all()
            items = pd.concat([customers.assign(kind="customer"),
                               suppliers.assign(kind="supplier")])
            evidence = data["evidence"].loc[data["evidence"]["close_date"] == date]
            check = items.merge(evidence, on=["party", "invoice", "kind"],
                                validate="one_to_one", how="outer")
            assert (check["outstanding"] == check["confirmed_amount"]).all()

        # Transfer this month's income and expenses to retained earnings.
        # The next month opens with only continuing balances.
        temporary = adjusted.loc[adjusted["class"].isin(["income", "expense"])]
        closing = temporary.reset_index()[["account", "balance"]].rename(
            columns={"balance": "signed"})
        closing["signed"] = -closing["signed"]
        closing["posting"] = closing["account"]
        retained = closing.assign(account="Retained earnings", signed=-closing["signed"])
        closing = pd.concat([closing, retained], ignore_index=True)
        closing = closing.assign(
            source_id=f"CLOSE-{date:%Y-%m}", posting_date=date, cash_flow="",
            side=closing["signed"].map(lambda amount: "debit" if amount >= 0 else "credit"),
        )
        next_journal = pd.concat([journal, closing], ignore_index=True)
        closed = trial_balance(next_journal)
        assert (closed.loc[temporary.index, "balance"] == 0).all()
        assert closed["balance"].sum() == 0

        results[date.strftime("%Y-%m")] = {
            "unadjusted": unadjusted, "adjustments": adjustments, "adjusted": adjusted,
            "closing": closing, "closed": closed, "journal": journal,
            "customers": customers, "suppliers": suppliers, "bank_tie": bank_tie,
            "period": period, "count_expected": count_expected,
        }
        journal = next_journal
        previous_close = date
        previous_count = close.physical_units

    return results


def error_exercises(data, results):
    january = results["2026-01"]
    february = results["2026-02"]
    jan_date = pd.Timestamp("2026-01-31")
    feb_date = pd.Timestamp("2026-02-28")

    # An unbalanced export lacks the customer credit. Restore that line only.
    export = january["journal"].copy()
    missing = (export["source_id"] == "R29") & (export["account"] == "Gross receivables")
    broken = export.loc[~missing]
    assert broken["signed"].sum() == 5000
    suspense = export.loc[missing].assign(account="Suspense")
    repaired = pd.concat([broken, suspense,
                          suspense.assign(signed=5000, side="debit", source_id="FIX-SUSPENSE"),
                          export.loc[missing].assign(source_id="FIX-SUSPENSE")])
    repaired_tb = trial_balance(repaired)
    assert repaired_tb.loc["Suspense", "balance"] == 0
    assert repaired_tb.loc["Gross receivables", "balance"] == 16000
    assert repaired_tb.loc["Bank", "balance"] == 40000

    # A balanced duplicate passes the trial balance and fails the bank tie.
    duplicate = february["journal"].loc[february["journal"]["source_id"] == "R20"]
    duplicate = duplicate.assign(posting="duplicate")
    wrong = pd.concat([february["journal"], duplicate])
    wrong_tb = trial_balance(wrong)
    assert wrong_tb["balance"].sum() == 0
    assert wrong_tb.loc["Bank", "balance"] == 29200
    assert wrong_tb.loc["Gross receivables", "balance"] == 36000
    mismatch = bank_reconciliation(wrong, data["bank"], feb_date)
    assert mismatch.loc["R20", "difference"] == 6000
    reversal = duplicate.assign(signed=-duplicate["signed"], posting="reverse_duplicate",
                                side=duplicate["side"].map({"debit": "credit", "credit": "debit"}))
    corrected = pd.concat([wrong, reversal])
    assert trial_balance(corrected).equals(february["adjusted"])
    assert (bank_reconciliation(corrected, data["bank"], feb_date)["difference"] == 0).all()

    # A valid bank timing item needs reconciliation, not another posting.
    later_clearing = data["bank"].copy()
    later_clearing.loc[later_clearing["source_id"] == "R29", "cleared_date"] = "2026-02-01"
    timing = bank_reconciliation(january["journal"], later_clearing, jan_date)
    assert timing["statement"].sum() + timing.loc["R29", "difference"] == 40000

    # Move the receipt itself past February, in both event and bank evidence.
    later_events = data["events"].copy()
    later_events.loc[later_events["source_id"] == "R20",
                     ["event_date", "posting_date"]] = pd.Timestamp("2026-03-01")
    later_bank = data["bank"].copy()
    later_bank.loc[later_bank["source_id"] == "R20", "cleared_date"] = "2026-03-01"
    changed = close_case(dict(data, events=later_events, bank=later_bank), reconcile=False)
    assert changed["2026-02"]["adjusted"].loc["Bank", "balance"] == 17200
    assert changed["2026-02"]["adjusted"].loc["Gross receivables", "balance"] == 48000
    assert (changed["2026-02"]["bank_tie"]["difference"] == 0).all()

    # An unmatched remittance ID must be rejected before journals are made.
    bad_events = data["events"].copy()
    bad_events.loc[bad_events["source_id"] == "R20", "settles"] = "UNKNOWN"
    try:
        ordinary_journal(bad_events, data["warehouse"])
    except AssertionError:
        pass
    else:
        raise AssertionError("Unmatched remittance was accepted")

    # An erroneous extra £200 charge would raise the allowance to £1,000.
    wrong_allowance = february["adjustments"].loc[
        february["adjustments"]["source_id"] == "ALLOW-FEB"].copy()
    wrong_allowance["signed"] = wrong_allowance["signed"] // 3
    wrong_loss = trial_balance(pd.concat([february["journal"], wrong_allowance]))
    assert wrong_loss.loc["Loss allowance", "balance"] == -1000
    assert wrong_loss.loc["Credit loss", "balance"] == 800

    print("\nFebruary duplicate bank mismatch (£)\n", mismatch.loc[["R20"]].to_string())
    print("\nJanuary timing item (£)\n", timing.loc[["R29"]].to_string())
    print("\nChanged receipt date (£)\n",
          changed["2026-02"]["adjusted"].loc[["Bank", "Gross receivables"]].to_string())



def changed_input_checks(data):
    # Purchase equipment in February, and move its independent bank evidence.
    # January keeps the £12,000 and has no asset or depreciation. February
    # ends with one £200 charge, a net equipment balance of £11,800.
    moved = {**data, "events": data["events"].copy(), "bank": data["bank"].copy()}
    moved["events"].loc[moved["events"]["source_id"] == "E01",
                        ["event_date", "posting_date"]] = pd.Timestamp("2026-02-01")
    moved["bank"].loc[moved["bank"]["source_id"] == "E01", "cleared_date"] = "2026-02-01"
    result = close_case(moved)
    january = result["2026-01"]["adjusted"]["balance"]
    february = result["2026-02"]["adjusted"]["balance"]
    assert january[["Equipment", "Depreciation", "Accumulated depreciation"]].eq(0).all()
    assert january["Bank"] == 52000
    assert february["Equipment"] == 12000 and february["Depreciation"] == 200
    assert february["Accumulated depreciation"] == -200 and february["Bank"] == 23200
    assert result["2026-02"]["closed"].loc["Retained earnings", "balance"] == -11000

    # One month of £6,000 storage ends in January. No further release is due.
    short = data["events"].copy()
    short.loc[short["source_id"] == "W01", "terms_months"] = 1
    result = close_case(dict(data, events=short))
    assert result["2026-01"]["adjusted"].loc["Storage", "balance"] == 6000
    assert result["2026-02"]["adjusted"].loc["Storage", "balance"] == 0
    assert result["2026-02"]["adjusted"].loc["Prepayments", "balance"] == 0

    # Reject nonexistent, wrong-type, premature and excessive settlements.
    # Disable outside confirmations to exercise the reference check itself.
    for source, field, value in [
        ("UPF", "settles", "UNKNOWN"), ("IPF", "settles", "UNKNOWN"),
        ("UPF", "settles", "I-JAN"), ("IPF", "settles", "U-JAN"),
        ("UPF", "settles", "U-FEB"), ("IPF", "settles", "I-FEB"),
        ("UPF", "party", "Bank"), ("IPF", "party", "Utility provider"),
        ("UPF", "amount", 601), ("IPF", "amount", 101),
    ]:
        bad = data["events"].copy()
        bad.loc[bad["source_id"] == source, field] = value
        try:
            close_case(dict(data, events=bad), reconcile=False)
        except AssertionError:
            pass
        else:
            raise AssertionError(f"Accepted invalid settlement: {source}, {field}, {value}")

    # Even individually plausible parts must not overpay in aggregate.
    extra = data["events"].loc[data["events"]["source_id"] == "UPF"].assign(
        source_id="UPF-EXTRA", amount=1,
    )
    excessive = pd.concat([data["events"], extra], ignore_index=True)
    try:
        close_case(dict(data, events=excessive), reconcile=False)
    except AssertionError:
        pass
    else:
        raise AssertionError("Aggregate bill overpayment was accepted")

    # A legitimate £250 part-payment against £600 leaves £350 of the January
    # bill plus £700 February accrual outstanding. Update the bank likewise.
    partial = {**data, "events": data["events"].copy(), "bank": data["bank"].copy()}
    partial["events"].loc[partial["events"]["source_id"] == "UPF", "amount"] = 250
    partial["bank"].loc[partial["bank"]["source_id"] == "UPF", "amount"] = -250
    february = close_case(partial)["2026-02"]["adjusted"]["balance"]
    assert february["Utilities due"] == -1050 and february["Bank"] == 23550
    print("Changed acquisition, expired service, and settlement references: passed")


if __name__ == "__main__":
    data = inputs()
    results = close_case(data)

    for month, result in results.items():
        print(f"\n{month} journal of ordinary transactions (£)\n",
              result["period"].sort_values(["posting_date", "source_id", "posting"]).to_string(index=False))
        print(f"\n{month} unadjusted trial balance (£)\n",
              result["unadjusted"][["debit", "credit"]].to_string())
        print(f"\n{month} adjustments (£)\n", result["adjustments"].to_string(index=False))
        print(f"\n{month} adjusted trial balance (£)\n",
              result["adjusted"][["debit", "credit"]].to_string())
        print(f"\n{month} closing entries (£)\n", result["closing"].to_string(index=False))
        print(f"\n{month} customer open items (£)\n", result["customers"].to_string(index=False))
        print(f"\n{month} supplier open items (£)\n", result["suppliers"].to_string(index=False))
        print(f"\n{month} bank tie (£)\n", result["bank_tie"].to_string())

    assert results["2026-01"]["adjusted"]["debit"].sum() == 101100
    assert results["2026-02"]["adjusted"]["debit"].sum() == 117300
    assert results["2026-02"]["closed"].loc["Retained earnings", "balance"] == -10800
    error_exercises(data, results)
    changed_input_checks(data)
