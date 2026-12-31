# sync:begin medical-risk
import numpy as np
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

# Rebuild the forecast for a smaller quarter at the same price and mix.
smaller = pd.DataFrame({
    "group": ["A", "B"], "members": [54, 36],
    "visit_rate": [0.20 * 1.10, 0.40 * 1.10], "admission_rate": [0.01, 0.04],
})
smaller["member_months"] = 3 * smaller.members
smaller["visits"] = smaller.member_months * smaller.visit_rate
smaller["admissions"] = smaller.member_months * smaller.admission_rate
print("Smaller quarter: exposure and expected services by group")
print(smaller.round(2).to_string(index=False))

months = smaller.member_months.sum()
income = months * premium
cost = 68 * smaller.visits.sum() + 1684 * smaller.admissions.sum()
print(f"Member-months: {months}. Expected benefits: {cost:,.2f}")
print(f"Premium income: {income:,.2f}. Variable expense: {0.10 * income:,.2f}")
print(f"Fixed expense: {6 * months:,.2f}")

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

# The second claim tests the treaty terms. Keep it out of the October cash flows.
second_claim = 5000
second_ceded = second_claim * ceded_fraction
second_retained = second_claim - second_ceded
print(f"Separate claim: {second_claim} = {second_ceded:g} ceded + {second_retained:g} retained")

# Receipts precede repayment on 31 October. A negative balance is a funding gap.
def repayment_position(scenarios):
    rows = scenarios.copy()
    # Missing evidence is different from confirmation of a zero receipt.
    fractions = rows.get("fraction_received")
    if not isinstance(fractions, pd.Series) or fractions.dtype.kind not in "iuf":
        raise ValueError("Supply numeric recovery fractions")
    if fractions.isna().any() or not np.isfinite(fractions).all():
        raise ValueError("Supply complete, finite recovery fractions")
    if not fractions.between(0, 1).all():
        raise ValueError("Use a recovery fraction between zero and one")
    rows["cash_received"] = recoverable * rows.fraction_received
    rows["before_repayment"] = after_claim + rows.cash_received
    rows["after_repayment"] = rows.before_repayment - repayment
    rows["additional_cash_needed"] = (-rows.after_repayment).clip(lower=0)
    return rows


recovery = repayment_position(pd.DataFrame({
    "scenario": ["Full", "Partial", "Delayed"],
    "fraction_received": [1, 0.75, 0],
}))
print(f"Gross {gross_claim:,.2f} = ceded {recoverable:,.2f} + retained {retained:,.2f}")
print(f"1 October: opening cash {opening_cash:,.2f}; without draw {without_draw:,.2f}")
print(f"Draw {facility:,.2f}; after claim {after_claim:,.2f}")
print(f"31 October: principal and fee due {repayment:,.2f}")
print(recovery.to_string(index=False))

# Change only this fraction to try another settlement. Preserve the three cases.
trial_fraction = 0.50
trial = repayment_position(pd.DataFrame({
    "scenario": ["Separate trial"], "fraction_received": [trial_fraction],
}))
print(trial.to_string(index=False))
# sync:end medical-risk

# Independent checks: reconcile each result from its underlying differences.
assert abs(quarter.loc[0, "result"]) < 1e-8
assert abs(quarter.loc[1, "change_from_expected"] - (17397.60 - 18384)) < 1e-8
assert abs(quarter.loc[2, "change_from_expected"] - (-986.40 - 90)) < 1e-8
assert gross_claim == recoverable + retained
assert (recoverable, retained) == (4400, 6600)
assert (second_ceded, second_retained) == (2000, 3000)
half = repayment_position(pd.DataFrame({"fraction_received": [0.50]}))
assert half.cash_received.item() == 2200
assert half.after_repayment.item() == 7000 + 4000 - 11000 + 2200 - 4040
assert half.additional_cash_needed.item() == 1840
trial_gap = max(0, 4040 - 4400 * trial_fraction)
assert abs(trial.additional_cash_needed.item() - trial_gap) < 1e-8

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

# A quarter of 4,400 arrives before the principal and fee fall due.
quarter_receipt = repayment_position(pd.DataFrame({
    "fraction_received": pd.Series([0.25], dtype="Float64"),
}))
assert quarter_receipt.cash_received.item() == 1100
assert quarter_receipt.additional_cash_needed.item() == 2940

for invalid in [
    pd.Series([True]), pd.Series([False], dtype="boolean"),
    pd.Series([0.25, pd.NA], dtype="Float64"), pd.Series([np.nan]),
    pd.Series([np.inf]), pd.Series([-np.inf]), pd.Series([-0.01]), pd.Series([1.01]),
]:
    try:
        repayment_position(pd.DataFrame({"fraction_received": invalid}))
    except ValueError:
        continue
    raise AssertionError("Invalid receipt fraction accepted")

# Both groups shrink by 10%, so the four expected totals should fall together.
assert months == 270
assert abs(cost - 0.90 * 17397.60) < 1e-8
assert abs(income - 19197.60) < 1e-8
assert abs(0.10 * income - 1919.76) < 1e-8
assert 6 * months == 1620
assert abs(income - 0.10 * income - 6 * months - cost) < 1e-8
