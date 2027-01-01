from bridge import statements
from ledger import close_case, inputs

# Rebuild the comparative statements from the source records.
records = inputs()
closes = close_case(records)
summary, bridge = statements(closes)

change = summary.loc["2026-02"] - summary.loc["2026-01"]
february = summary.loc["2026-02"]

# Subtract increases in operating assets and add increases in liabilities.
# Net receivables and inventory already reflect the closing estimates.
operating_cash = (
    february["operating_profit"] + february["depreciation"]
    - change["net_receivables"] - change["inventory"] - change["prepayments"]
    + change["payables"] + change["utilities_due"]
)

print(f"February indirect operating cash (£): {operating_cash:,.0f}")
print(f"February direct operating cash (£): {february['operating_cash']:,.0f}")

# Check the original fixture after reporting the result.
assert operating_cash == february["operating_cash"] == -16700
