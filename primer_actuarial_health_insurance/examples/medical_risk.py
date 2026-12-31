# sync:begin medical-risk
import pandas as pd

# Compare the forecast and completed quarter on the same exposure basis.
member_months = 300
premium = (57.992 + 6) / 0.90
premium_income = premium * member_months
percentage_expense = 0.10 * premium_income
fixed_expense = 6 * member_months

quarter = pd.DataFrame(
    {
        "scenario": ["Expected", "Closed claims", "Higher fixed expense"],
        "benefits": [17397.60, 18384.00, 18384.00],
        "fixed_expense": [fixed_expense, fixed_expense, 6.30 * member_months],
    }
)
quarter["result"] = (
    premium_income - percentage_expense - quarter.fixed_expense - quarter.benefits
)
quarter["change_from_expected"] = quarter.result - quarter.loc[0, "result"]
print("Quarterly underwriting comparison, currency units")
print(quarter.to_string(index=False, float_format=lambda x: f"{x:,.2f}"))

# A separate 1 October stress: the insurer pays the full covered claim first.
gross_claim = 11000
opening_cash = 7000
ceded_fraction = 0.40
recoverable = gross_claim * ceded_fraction
retained = gross_claim - recoverable
without_draw = opening_cash - gross_claim
facility = max(0, -without_draw)
after_claim = opening_cash + facility - gross_claim
fee = facility * 0.01
repayment = facility + fee

# Recovery arrives before repayment when it is paid on 31 October.
recovery = pd.DataFrame(
    {"scenario": ["Full", "75 percent", "Delayed"], "fraction_received": [1, 0.75, 0]}
)
recovery["cash_received"] = recoverable * recovery.fraction_received
recovery["before_repayment"] = after_claim + recovery.cash_received
recovery["after_repayment"] = recovery.before_repayment - repayment
recovery["additional_cash_needed"] = (-recovery.after_repayment).clip(lower=0)

print(f"Gross {gross_claim:,.2f} = ceded {recoverable:,.2f} + retained {retained:,.2f}")
print(f"1 October: opening cash {opening_cash:,.2f}; without draw {without_draw:,.2f}")
print(f"Draw {facility:,.2f}; after claim {after_claim:,.2f}")
print(f"31 October: principal and fee due {repayment:,.2f}")
print(recovery.to_string(index=False, float_format=lambda x: f"{x:,.2f}"))
# sync:end medical-risk

# Independent checks: reconcile each result from its underlying differences.
assert abs(quarter.loc[0, "result"]) < 1e-8
assert abs(quarter.loc[1, "change_from_expected"] - (17397.60 - 18384)) < 1e-8
assert abs(quarter.loc[2, "change_from_expected"] - (-986.40 - 90)) < 1e-8
assert gross_claim == recoverable + retained
assert (recoverable, retained) == (4400, 6600)
# Check a second eligible claim separately from the liquidity stress.
second_claim = 5000
second_ceded = second_claim * ceded_fraction
assert (second_ceded, second_claim - second_ceded) == (2000, 3000)

# Independently add the dated cash flows. A shortfall is measured before funding.
assert without_draw == 7000 - 11000
assert facility == 4000 and after_claim == 7000 + 4000 - 11000
assert fee == 40 and repayment == 4040
receipts = [4400, 3300, 0]
assert recovery.cash_received.tolist() == receipts
assert recovery.before_repayment.tolist() == [7000 + 4000 - 11000 + cash for cash in receipts]
balances = [7000 + 4000 - 11000 + cash - 4000 - 40 for cash in receipts]
assert recovery.after_repayment.tolist() == balances == [360, -740, -4040]
assert recovery.additional_cash_needed.tolist() == [0, 740, 4040]
