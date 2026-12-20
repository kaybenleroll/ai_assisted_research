"""Use the corrected close for a flexible budget and indivisible order decision."""

import pandas as pd

from bridge import statements
from ledger import close_case, inputs, read


def budget_comparison(summary, events):
    budget = read("budget").assign(scenario="Original").set_index("scenario")
    actual_units = events.loc[
        (events["posting_date"].dt.to_period("M") == pd.Period("2026-02", freq="M")) &
        events["event_type"].isin(["credit_sale", "cash_sale"]), "units"
    ].sum()
    # Hold prices and costs fixed while changing only volume.
    flexible = budget.rename(index={"Original": "Flexible"}).assign(units=actual_units)
    plans = pd.concat([budget, flexible])
    amounts = plans.assign(
        revenue=plans["units"] * plans["price"],
        cost_of_sales=plans["units"] * plans["unit_cost"],
        utilities=plans["utilities_fixed"] + plans["units"] * plans["unit_power"],
    )
    columns = ["revenue", "cost_of_sales", "wages", "storage", "utilities",
               "depreciation", "credit_loss", "shortage", "interest"]
    actual = summary.loc[["2026-02"], columns].rename(index={"2026-02": "Actual"})
    comparison = pd.concat([amounts[columns], actual])
    comparison["gross_profit"] = comparison["revenue"] - comparison["cost_of_sales"]
    expenses = ["wages", "storage", "utilities", "depreciation", "credit_loss", "shortage", "interest"]
    comparison["profit"] = comparison["gross_profit"] - comparison[expenses].sum(axis=1)
    variance = pd.Series({
        "Volume": comparison.loc["Flexible", "profit"] - comparison.loc["Original", "profit"],
        "Price": comparison.loc["Actual", "revenue"] - comparison.loc["Flexible", "revenue"],
        **{name: comparison.loc["Flexible", name] - comparison.loc["Actual", name]
           for name in ["cost_of_sales", *expenses]},
    }, name="Profit change (£)")
    assert comparison.loc["Original", "profit"] + variance.sum() == comparison.loc["Actual", "profit"]
    assert comparison.loc["Actual", "profit"] == 7900
    assert variance.loc["Volume"] == 2100 and variance.loc["Price"] == 1200
    return comparison, variance


def order_scenarios(opening_bank, overdue, extra_a_freight=800):
    commitments = read("march_commitments", ["date"])
    offer_dates = ["purchase_date", "delivery_date", "receipt_date", "expenses_date"]
    offers = read("offers", offer_dates)

    # Declining uses the same decision dates with zero new costs, revenue
    # and crew hours. Its existing commitments still fall due on their dates.
    decline = offers[offer_dates].drop_duplicates()
    assert len(decline) == 1
    decline = decline.assign(offer="Decline", units=0, price=0, crew_hours=0,
                             unit_cost=0, unit_power=0, freight=0)
    offers = pd.concat([offers, decline], ignore_index=True)
    scenarios = pd.DataFrame([
        ("Unpaid J17", 0, 0, False),
        ("J17 collected", overdue, 0, False),
        ("J17 collected; A freight rises", overdue, extra_a_freight, False),
        ("Own receipts delayed", 0, 0, True),
    ], columns=["scenario", "collection", "extra_a_freight", "delayed"])
    comparisons = []
    calendars = []
    as_of = pd.Timestamp("2026-03-17")

    for scenario in scenarios.itertuples(index=False):
        for offer in offers.itertuples(index=False):
            freight = offer.freight + (scenario.extra_a_freight if offer.offer == "A" else 0)
            purchase = offer.units * offer.unit_cost
            proceeds = offer.units * offer.price
            expenses = offer.units * offer.unit_power + freight
            contribution = proceeds - purchase - expenses

            # Committed March outflows apply whichever offer Harbour accepts.
            # Delayed proceeds lie outside this horizon, without changing contribution.
            receipt_date = offer.receipt_date + pd.Timedelta(days=4 if scenario.delayed else 0)
            flows = pd.DataFrame([
                (pd.Timestamp("2026-03-05"), "J17 collection", scenario.collection),
                (offer.purchase_date, "New stock", -purchase),
                (offer.delivery_date, "Delivery", 0),
                (receipt_date, "Offer receipt", proceeds),
                (offer.expenses_date, "Incremental costs", -expenses),
            ], columns=["date", "description", "amount"])
            calendar = pd.concat([commitments, flows]).query("date <= @as_of")
            calendar = calendar.groupby("date", as_index=False)["amount"].sum()
            calendar["cash"] = opening_bank + calendar["amount"].cumsum()
            comparisons.append({
                "scenario": scenario.scenario, "offer": offer.offer,
                "contribution": contribution,
                "per_hour": contribution / offer.crew_hours if offer.crew_hours else float("nan"),
                "cash_after_purchase": calendar.loc[calendar["date"] == offer.purchase_date, "cash"].sum(),
                "minimum_cash": calendar["cash"].min(),
                "cash_at_17_march": calendar.loc[calendar["date"] == as_of, "cash"].sum(),
                "feasible": (calendar["cash"] >= 0).all() and offer.crew_hours <= 8,
            })
            calendars.append(calendar.assign(scenario=scenario.scenario, offer=offer.offer))

    comparison = pd.DataFrame(comparisons)
    feasible = comparison.loc[comparison["feasible"]]
    best = feasible.groupby("scenario")["contribution"].transform("max")
    # Equal contribution leaves an economic tie among feasible orders.
    winners = feasible.loc[feasible["contribution"] == best].set_index("scenario")["offer"]
    return comparison, pd.concat(calendars), winners


if __name__ == "__main__":
    data = inputs()
    results = close_case(data)
    summary, _ = statements(results)
    comparison, variance = budget_comparison(summary, data["events"])

    # A February sale in another reporting year must not change this budget.
    other_year = data["events"].loc[data["events"]["source_id"] == "F24"].assign(
        source_id="F24-2027", posting_date=pd.Timestamp("2027-02-24"),
    )
    cross_year = pd.concat([data["events"], other_year], ignore_index=True)
    cross_year_budget, cross_year_variance = budget_comparison(summary, cross_year)
    pd.testing.assert_frame_equal(cross_year_budget, comparison)
    pd.testing.assert_series_equal(cross_year_variance, variance)

    overdue = results["2026-02"]["customers"].query("days_overdue > 0")["outstanding"].sum()
    scenario_table, calendar, winners = order_scenarios(summary.loc["2026-02", "cash"], overdue)

    print("Original, flexible and actual February budget (£)\n", comparison.T.to_string())
    print("\nProfit variances (£)\n", variance.to_string())
    print("\nOrder feasibility and contribution (£; £/hour)\n", scenario_table.to_string(index=False))
    print("\nDated cash calendars (£)\n", calendar.to_string(index=False))
    print("\nBest feasible offers\n", winners.to_string())

    assert winners.to_dict() == {
        "Unpaid J17": "B", "J17 collected": "A",
        "J17 collected; A freight rises": "B", "Own receipts delayed": "B",
    }
    # At £1,000 freight (an increase of £600), both funded offers earn £3,600.
    tie, _, tied_winners = order_scenarios(23200, 10000, extra_a_freight=600)
    scenario = "J17 collected; A freight rises"
    tied = tie.loc[(tie["scenario"] == scenario) & tie["offer"].isin(["A", "B"])]
    assert tied["contribution"].eq(3600).all() and tied["feasible"].all()
    assert set(tied_winners.loc[scenario]) == {"A", "B"}
    assert len(tied_winners.loc[scenario]) == 2
    print("£1,000 freight: A and B tie on contribution and both are feasible")

    cash = scenario_table.set_index(["scenario", "offer"])
    assert cash.loc[("Unpaid J17", "A"), "cash_after_purchase"] == -2100
    assert cash.loc[("J17 collected", "A"), "cash_after_purchase"] == 7900
    assert cash.loc[("Own receipts delayed", "B"), "cash_at_17_march"] == 1700

    # Collection on 5 March cannot fund a payment made on 4 March.
    assert cash.loc[("J17 collected", "Decline"), "minimum_cash"] == 5900
    assert cash.loc[("J17 collected", "Decline"), "cash_at_17_march"] == 15900
    lower_bank, lower_calendar, lower_winners = order_scenarios(17200, overdue)
    assert lower_bank["minimum_cash"].le(-100).all()
    assert not lower_bank["feasible"].any() and lower_winners.empty
    decline_low = lower_calendar.loc[
        (lower_calendar["scenario"] == "J17 collected") &
        (lower_calendar["offer"] == "Decline")
    ].set_index("date")
    assert decline_low.loc[pd.Timestamp("2026-03-04"), "cash"] == -100
    assert lower_bank.set_index(["scenario", "offer"]).loc[
        ("J17 collected", "Decline"), "cash_at_17_march"
    ] == 9900

    # If new February evidence reveals a £600 collection, A's shortfall
    # falls by exactly £600. The extra receipt remains outside the base close.
    revised, _, _ = order_scenarios(summary.loc["2026-02", "cash"] + 600, overdue - 600)
    assert revised.set_index(["scenario", "offer"]).loc[
        ("Unpaid J17", "A"), "cash_after_purchase"
    ] == -1500
