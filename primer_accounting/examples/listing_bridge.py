from bridge import statements
from ledger import close_case, inputs

# Rebuild the comparative statements from the source records.
summary, _ = statements(close_case(inputs()))
change = summary.loc["2026-02"] - summary.loc["2026-01"]
february = summary.loc["2026-02"]

# Net receivables and inventory already reflect the closing estimates.
operating_cash = (
    february["operating_profit"] + february["depreciation"]
    - change["net_receivables"] - change["inventory"] - change["prepayments"]
    + change["payables"] + change["utilities_due"]
)
print(f"February indirect operating cash (£): {operating_cash:,.0f}")
print(f"February direct operating cash (£): {february['operating_cash']:,.0f}")
assert operating_cash == february["operating_cash"] == -16700
