"""Reconcile Harbour's monthly profit, position, and cash flows."""

import pandas as pd

from ledger import close_case, inputs


def statements(results):
    rows = []
    for month, result in results.items():
        balance = result["adjusted"]["balance"]
        # Income has a credit balance; expenses have debit balances.
        revenue = -balance.loc["Revenue"]
        cost = balance.loc["Cost of sales"]
        profit = -result["adjusted"].loc[
            result["adjusted"]["class"].isin(["income", "expense"]), "balance"
        ].sum()
        operating_profit = profit + balance.loc["Interest"]

        # Contra-assets are already signed as credits.
        assets = result["adjusted"].loc[result["adjusted"]["class"] == "asset"]["balance"].sum()
        liabilities = -result["adjusted"].loc[result["adjusted"]["class"] == "liability"]["balance"].sum()
        retained = -result["closed"].loc["Retained earnings", "balance"]
        equity = -balance.loc["Share capital"] + retained

        # Use bank postings to compute direct cash flows. Interest paid is
        # financing in this pre-IFRS 18 teaching presentation.
        direct = result["period"].loc[result["period"]["account"] == "Bank"]
        flows = direct.groupby("cash_flow")["signed"].sum().reindex(
            ["Operating", "Investing", "Financing"], fill_value=0,
        )
        rows.append({
            "month": month, "revenue": revenue, "cost_of_sales": cost,
            "gross_profit": revenue - cost, "shortage": balance.loc["Shortage"],
            "wages": balance.loc["Wages"], "storage": balance.loc["Storage"],
            "utilities": balance.loc["Utilities"], "depreciation": balance.loc["Depreciation"],
            "credit_loss": balance.loc["Credit loss"], "interest": balance.loc["Interest"],
            "operating_profit": operating_profit, "profit": profit,
            "cash": balance.loc["Bank"],
            "gross_receivables": balance.loc["Gross receivables"],
            "allowance": -balance.loc["Loss allowance"],
            "net_receivables": balance.loc["Gross receivables"] + balance.loc["Loss allowance"],
            "inventory": balance.loc["Inventory"], "prepayments": balance.loc["Prepayments"],
            "equipment_net": balance.loc["Equipment"] + balance.loc["Accumulated depreciation"],
            "assets": assets, "payables": -balance.loc["Trade payables"],
            "utilities_due": -balance.loc["Utilities due"], "interest_due": -balance.loc["Interest due"],
            "loan": -balance.loc["Loan"], "liabilities": liabilities,
            "capital": -balance.loc["Share capital"], "retained": retained, "equity": equity,
            "operating_cash": flows.loc["Operating"], "investing_cash": flows.loc["Investing"],
            "financing_cash": flows.loc["Financing"],
        })
        assert assets == liabilities + equity

    summary = pd.DataFrame(rows).set_index("month")
    # Working capital changes must use opening and closing balances.
    # January opens with zero. Inventory already includes shortage; net
    # receivables already include the allowance. Adding these back is double count.
    stocks = summary[["net_receivables", "inventory", "prepayments", "payables", "utilities_due"]]
    movement = stocks - stocks.shift(1, fill_value=0)
    bridge = pd.DataFrame({
        "Operating profit": summary["operating_profit"],
        "Depreciation": summary["depreciation"],
        "Net receivables": -movement["net_receivables"],
        "Inventory": -movement["inventory"],
        "Prepayments": -movement["prepayments"],
        "Trade payables": movement["payables"],
        "Utilities due": movement["utilities_due"],
    })
    bridge["Operating cash"] = bridge.sum(axis=1)
    bridge["Investing cash"] = summary["investing_cash"]
    bridge["Financing cash"] = summary["financing_cash"]
    bridge["Change in bank"] = (
        bridge["Operating cash"] + bridge["Investing cash"] + bridge["Financing cash"]
    )
    assert (bridge["Operating cash"] == summary["operating_cash"]).all()
    assert (bridge["Change in bank"] == summary["cash"] - summary["cash"].shift(1, fill_value=0)).all()
    assert (summary["retained"] == summary["profit"].cumsum()).all()
    return summary, bridge


def check_controls(summary):
    expected = pd.DataFrame({
        "month": ["2026-01", "2026-02"],
        "revenue": [24000, 38400], "gross_profit": [8000, 14400],
        "operating_profit": [3000, 8000], "profit": [2900, 7900],
        "cash": [40000, 23200], "gross_receivables": [16000, 42000],
        "net_receivables": [15800, 41200], "assets": [79600, 85600],
        "liabilities": [36700, 34800], "equity": [42900, 50800],
        "operating_cash": [-8000, -16700], "investing_cash": [-12000, 0],
        "financing_cash": [60000, -100],
    }).set_index("month")
    pd.testing.assert_frame_equal(summary[expected.columns], expected, check_dtype=False)


if __name__ == "__main__":
    records = inputs()
    closes = close_case(records)
    summary, bridge = statements(closes)
    print("Comparative statements (£)\n", summary.T.to_string())
    print("\nIndirect cash reconciliation (£)\n", bridge.T.to_string())
    check_controls(summary)
