"""One explicitly reconciled synthetic 2024 underwriting and cash scenario."""
import pandas as pd

# Premium and claims are for the three-policy example, in pounds.
# Add the separate event as an explicitly new claim; do not add it twice.
# Assume £350 reported incurred is selected ultimate with no further development.
# The £300 late claim is an as-at estimate, not a report known at year end.
ledger = pd.DataFrame({
    "component": ["original reported", "late-reported allowance", "new event"],
    "gross_ultimate": [350, 300, 1200],
    "paid_by_year_end": [100, 0, 1200],
    "ceded_ultimate": [0, 0, 500],
    "ceded_paid": [0, 0, 500],
})
ledger["gross_unpaid"] = ledger.gross_ultimate - ledger.paid_by_year_end
ledger["net_ultimate"] = ledger.gross_ultimate - ledger.ceded_ultimate
ledger["net_unpaid"] = ledger.gross_unpaid - (ledger.ceded_ultimate - ledger.ceded_paid)
print("Reconciled ledger:\n", ledger.to_string(index=False))

# This deliberately simple retrospective indication assumes future costs match
# the adjusted past and allocates 30% of premium to expenses and margin.
exposure = 2 + 182 / 366
net_cost = ledger.net_ultimate.sum()
indicated_rate = net_cost / exposure / 0.70
print("Net cost and indicative rate:", net_cost, indicated_rate)
assert ledger.gross_ultimate.sum() == 1850
assert net_cost == 1350 and ledger.net_unpaid.sum() == 550
assert abs(indicated_rate - (2470500 / 3199)) < 1e-10

# On 1 May pay the event before its 1 July reinsurance recovery.
# Exclude all other flows and repay the £200 facility on recovery.
opening_cash = 1000
draw = 200
july_cash = opening_cash + draw - 1200 + 500 - draw
short_cash = opening_cash + draw - 1200 + 250 - draw
print("Cash after repayment, full/short recovery:", july_cash, short_cash)
assert july_cash == 300 and short_cash == 50
