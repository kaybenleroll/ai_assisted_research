"""One explicitly reconciled synthetic 2024 underwriting and cash scenario."""
import pandas as pd

# Premium and claims are for the three-policy example, in pounds.
# Add the separate event as an explicitly new claim; do not add it twice.
# Assume £350 reported incurred is selected ultimate with no further development.
# The £300 late claim is an as-at estimate, not a report known at year end.
# The added event is settled in full by year end on both sides.
event_loss = 1200
event_recovery = 500
ledger = pd.DataFrame([
    ("original reported", 350, 100, 0, 0),
    ("late-reported allowance", 300, 0, 0, 0),
    ("new event", event_loss, event_loss, event_recovery, event_recovery),
], columns=["component", "gross_ultimate", "paid_by_year_end",
            "ceded_ultimate", "ceded_paid"])

ledger["gross_unpaid"] = ledger.gross_ultimate - ledger.paid_by_year_end
ledger["net_ultimate"] = ledger.gross_ultimate - ledger.ceded_ultimate
ledger["net_unpaid"] = ledger.gross_unpaid - (ledger.ceded_ultimate - ledger.ceded_paid)
print("Reconciled ledger:\n", ledger.to_string(index=False))

# This deliberately simple retrospective indication assumes future costs match
# the adjusted past and allocates 30% of premium to expenses and margin.
exposure = 2 + 182 / 366
net_cost = ledger.net_ultimate.sum()
indicated_rate = net_cost / exposure / 0.70
print("Net cost (£) and indicative rate (£ per policy-year):", net_cost, indicated_rate)

# On 1 May pay the event before its 1 July reinsurance recovery.
# Exclude all other flows. The facility covers the gap to a zero floor.
opening_cash = 1000
short_recovery = 250
claim_date_cash = opening_cash - event_loss
draw = max(0, -claim_date_cash)
funded_cash = claim_date_cash + draw
july_cash = funded_cash + event_recovery - draw
short_cash = funded_cash + short_recovery - draw
print("1 May cash before funding, draw and funded cash (£):",
      claim_date_cash, draw, funded_cash)
print("1 July cash after repayment, full/short recovery (£):", july_cash, short_cash)

# Fixed checks for the original ledger and funding scenario.
assert draw == 200 and funded_cash == 0
assert ledger.gross_ultimate.sum() == 1850
assert net_cost == 1350 and ledger.net_unpaid.sum() == 550
assert abs(indicated_rate - (2470500 / 3199)) < 1e-10
assert july_cash == 300 and short_cash == 50
