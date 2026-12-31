# sync:begin medical-risk
import numpy as np
import pandas as pd

# Compare the forecast and completed quarter on the same exposure basis.
member_months = 300
# Per member-month, 90% of premium covers benefits and the fixed expense.
premium = (57.992 + 6) / 0.90
premium_income = premium * member_months
percentage_expense = 0.10 * premium_income
fixed_expense = 6 * member_months

# Hold premium income fixed. First change claims, then the expense per month.
quarter = pd.DataFrame(
    [
        ("Expected", 17397.60, fixed_expense),
        ("Closed claims", 18384.00, fixed_expense),
        ("Higher fixed expense", 18384.00, 6.30 * member_months),
    ],
    columns=["scenario", "benefits", "fixed_expense"],
)


def compare_results(rows):
    # The forecast is identified by its label, regardless of display order.
    expected = rows.scenario.eq("Expected")
    if expected.sum() != 1:
        raise ValueError("Supply exactly one Expected scenario")
    result = premium_income - percentage_expense - rows.fixed_expense - rows.benefits
    baseline = result.loc[expected].item()
    return rows.assign(result=result, change_from_expected=result - baseline)


quarter = compare_results(quarter)
print("Quarterly underwriting comparison, currency units")
print(quarter.to_string(index=False, float_format=lambda x: f"{x:,.2f}"))

# Rebuild the forecast for a smaller quarter at the same price and mix.
# Only visit frequency carries the 10% uplift. Both rates are monthly.
smaller = pd.DataFrame(
    [("A", 54, 0.20 * 1.10, 0.01), ("B", 36, 0.40 * 1.10, 0.04)],
    columns=["group", "members", "visit_rate", "admission_rate"],
)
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
ceded_fraction = 0.40
recoverable = gross_claim * ceded_fraction
retained = gross_claim - recoverable

# The treaty creates a receivable. It supplies no cash on the claim date.
opening_cash = 7000
without_draw = opening_cash - gross_claim
# Draw only enough to cover the immediate shortfall.
facility = max(0, -without_draw)
after_claim = opening_cash + facility - gross_claim

# The lender collects the 1% fee with the principal at month end.
fee = facility * 0.01
repayment = facility + fee

# The second claim tests the treaty terms. Keep it out of the October cash flows.
second_claim = 5000
second_ceded = second_claim * ceded_fraction
second_retained = second_claim - second_ceded
print(f"Separate claim: {second_claim} = {second_ceded:g} ceded + {second_retained:g} retained")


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

    # On 31 October count receipts before repaying the facility. A negative
    # balance measures the gap before any additional funding arrives.
    rows["cash_received"] = recoverable * fractions
    rows["before_repayment"] = after_claim + rows.cash_received
    rows["after_repayment"] = rows.before_repayment - repayment
    rows["additional_cash_needed"] = (-rows.after_repayment).clip(lower=0)
    return rows


receipts_due = pd.DataFrame(
    [("Full", 1), ("Partial", 0.75), ("Delayed", 0)],
    columns=["scenario", "fraction_received"],
)
recovery = repayment_position(receipts_due)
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
named = quarter.set_index("scenario", verify_integrity=True)
extra_expense = (named.at["Higher fixed expense", "fixed_expense"]
                 - named.at["Closed claims", "fixed_expense"])
print(f"Extra fixed expense during the quarter: {extra_expense:.2f}")
assert abs(extra_expense - (6.30 - 6) * member_months) < 1e-8
assert abs(named.at["Expected", "result"]) < 1e-8
assert abs(named.at["Closed claims", "change_from_expected"] - (17397.60 - 18384)) < 1e-8
assert abs(named.at["Higher fixed expense", "change_from_expected"] + 986.40 + extra_expense) < 1e-8

reordered = compare_results(quarter.iloc[::-1].reset_index(drop=True))
pd.testing.assert_frame_equal(reordered.set_index("scenario").sort_index(), named.sort_index())
forecast = quarter.loc[quarter.scenario.eq("Expected")]
for invalid in [quarter.loc[quarter.scenario.ne("Expected")], pd.concat([quarter, forecast])]:
    try:
        compare_results(invalid)
    except ValueError as error:
        assert "exactly one Expected" in str(error)
    else:
        raise AssertionError("Missing or repeated forecast accepted")

# Retention is the contractual share after full recovery, before financing.
retained_share = retained / gross_claim
print(f"Retained share of each eligible claim: {retained_share:.0%}")
assert abs(retained_share - (1 - ceded_fraction)) < 1e-8
assert retained * second_claim == second_retained * gross_claim
assert gross_claim == recoverable + retained
assert (recoverable, retained) == (4400, 6600)
assert (second_ceded, second_retained) == (2000, 3000)

# Keep a fixed half-payment check even if the reader changes the trial.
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
receipts = {"Full": 4400, "Partial": 3300, "Delayed": 0}
balances = {"Full": 360, "Partial": -740, "Delayed": -4040}
assert recovery.set_index("scenario").cash_received.to_dict() == receipts
for row in recovery.itertuples():
    available = 7000 + 4000 - 11000 + receipts[row.scenario]
    assert row.before_repayment == available
    assert row.after_repayment == available - 4000 - 40 == balances[row.scenario]
    assert row.additional_cash_needed == max(0, -balances[row.scenario])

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


# Each quoted member contributes three months of cover.
def quarter_exposure(members):
    return 3 * members


quoted_members = pd.Series({"A": 60, "B": 40})
quoted_months = quarter_exposure(quoted_members)
quoted_total = quoted_months.sum()
print(f"Original quarter: {quoted_total} member-months")
assert quoted_months.to_dict() == {"A": 180, "B": 120}
assert quoted_total == member_months == 180 + 120

# Five more members in B add fifteen months even when the groups are reversed.
changed_members = quoted_members.loc[["B", "A"]].copy()
changed_members["B"] += 5
changed_months = quarter_exposure(changed_members)
assert changed_months.to_dict() == {"A": 180, "B": 135}
assert changed_months.sum() == quoted_total + 15

# Match each group's smaller exposure to its original three-month forecast.
reduction = 1 - smaller.set_index("group").member_months / quoted_months
print("Fall in member-months from the original forecast by group")
print(reduction.map("{:.1%}".format).to_string())
assert reduction.index.is_unique and set(reduction.index) == {"A", "B"}
assert (reduction - 0.10).abs().lt(1e-8).all()
assert (reduction - (1 - cost / 17397.60)).abs().lt(1e-8).all()

# Both groups shrink by 10%, so the four expected totals should fall together.
visits, admissions = smaller.visits.sum(), smaller.admissions.sum()
print(f"Smaller quarter: {visits:.2f} expected visits and {admissions:.2f} expected admissions")
assert abs(visits - 0.90 * 92.4) < 1e-8 and abs(admissions - 0.90 * 6.6) < 1e-8
assert months == 270
assert abs(cost - 0.90 * 17397.60) < 1e-8
assert abs(income - 19197.60) < 1e-8
assert abs(0.10 * income - 1919.76) < 1e-8
assert 6 * months == 1620
assert abs(income - 0.10 * income - 6 * months - cost) < 1e-8
