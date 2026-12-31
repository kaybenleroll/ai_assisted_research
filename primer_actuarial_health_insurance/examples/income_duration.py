# sync:begin income-duration
import math

import pandas as pd

# All onsets occur on 1 January 2026 among people initially at work.
exposed = 5000
onsets = 100

# Assess exits before each payment. The first two month ends pay nothing.
deferred = 2
benefit = 1200
interest = 0.01  # Effective monthly rate.
month_ends = pd.date_range("2026-01-31", periods=5, freq="ME")
exits = pd.DataFrame({
    "month": range(1, 6),
    "due": month_ends,
    "recovered": [18, 18, 9, 9, 18],
    "died": [2, 2, 1, 1, 2],
})


def duration(records, rate=interest):
    # Cumulative exits and discounting must follow the same five months.
    if not pd.Index(records.month).equals(pd.RangeIndex(1, 6)):
        raise ValueError("Supply months 1 to 5 once each in order")
    if not pd.Index(records.due).equals(month_ends):
        raise ValueError("Match each month to its scheduled assessment date")

    rows = records.copy()
    counts = rows[["recovered", "died"]]
    if counts.isna().any().any() or not (counts.ge(0) & counts.mod(1).eq(0)).all().all():
        raise ValueError("Exit counts must be non-negative whole numbers")

    rows["end"] = onsets - (rows.recovered + rows.died).cumsum()
    rows["start"] = rows.end.shift(fill_value=onsets)
    if rows.end.lt(0).any():
        raise ValueError("Exits exceed the starting risk set")

    # Condition on spells still open at the start of this month. After
    # exhaustion the ratio is undefined and the cumulative product is zero.
    rows["conditional"] = rows.end / rows.start.where(rows.start.gt(0))
    rows["from_onset"] = rows.conditional.fillna(1).cumprod()

    # Cash covers the whole cohort. Value one original onset by weighting
    # each payment by the probability of reaching that assessment.
    rows["payable"] = rows.month.gt(deferred) * benefit
    rows["cash"] = rows.end * rows.payable
    rows["expected"] = rows.from_onset * rows.payable
    rows["pv"] = rows.expected / (1 + rate) ** rows.month
    return rows


base = duration(exits)
# Change recoveries after deferral, keeping deaths and payment dates fixed.
slow = duration(exits.assign(recovered=[18, 18, 7, 7, 14]))

print("Disability spells, exits and total cash by payment date")
print(base[["due", "start", "recovered", "died", "end", "cash"]])
print("Continuance, expected payment and present value per onset")
print(base[["month", "conditional", "from_onset", "expected", "pv"]])

for name, rows in [("Base", base), ("Slower recovery", slow)]:
    cost = rows.pv.sum()
    per_exposed = cost * onsets / exposed
    print(name, "disabled at month ends:", rows.end.tolist())
    print(f"Per onset: {cost:.2f}   Per exposed person: {per_exposed:.2f}")

# Just after deferral, only the continuing claims need a valuation.
at_deferral = base.loc[base.month.eq(deferred), "end"].item()
later = base.loc[base.month.gt(deferred)]
months_ahead = later.month - deferred
remaining = later.cash / (1 + interest) ** months_ahead
conditional_value = remaining.sum() / at_deferral
print(f"Per continuing claim at end of month two: {conditional_value:.2f}")

# Separate ten-spell file. C was still disabled at its last assessment.
follow_up = pd.DataFrame(
    [
        ("A", 1, "recovered"),
        ("B", 1, "died"),
        ("C", 1, "censored"),
        ("D", 1, "recovered"),
        ("E", 2, "recovered"),
        ("F", 2, "died"),
        ("G", 2, "open"),
        ("H", 2, "open"),
        ("I", 2, "open"),
        ("J", 2, "open"),
    ],
    columns=["spell", "last_month", "status"],
)
follow_up["last_seen"] = follow_up.last_month.map(exits.set_index("month").due)


def continuance(records):
    # Each spell contributes one terminal record to the risk set.
    ids = records.spell.astype("string").str.strip()
    if ids.isna().any() or ids.eq("").any() or not ids.is_unique:
        raise ValueError("Supply one non-empty ID per spell")

    # Censoring occurs after the exits at this assessment.
    statuses = ["recovered", "died", "censored", "open"]
    if records.last_seen.isna().any() or not records.status.isin(statuses).all():
        raise ValueError("Check follow-up dates and outcomes")
    summary = pd.crosstab(records.last_seen, records.status).reindex(
        columns=statuses, fill_value=0
    )

    # C counts as continuing in month one, then leaves observation before
    # month two. Only recovery and death reduce this month's continuance.
    last_observations = summary.sum(axis=1)
    previously_ended = last_observations.cumsum().shift(fill_value=0)
    summary["risk"] = len(records) - previously_ended
    summary["continuing"] = summary.risk - summary.recovered - summary.died
    summary["estimate"] = (summary.continuing / summary.risk).cumprod()
    return summary


miscoded = follow_up.copy()
miscoded.loc[miscoded.spell.eq("C"), "status"] = "recovered"
month_two = exits.loc[exits.month.eq(2), "due"].item()
wrong = continuance(miscoded).at[month_two, "estimate"]
print(f"Incorrect month-two estimate on {month_two.date()}: {wrong:.1%}")
correct = continuance(follow_up)
print("After restoring C's last observed status")
print(correct[["risk", "recovered", "died", "continuing", "estimate"]])

# Isolate two known cash flows. Rates here are effective monthly rates.
timing = pd.DataFrame({"rate": [0.00, 0.01, 0.02]})
timing["asset"] = 1000 / (1 + timing.rate) ** 3
timing["liability"] = 1000 / (1 + timing.rate) ** 5
print("Present values of month-three receipt and month-five payment")
print(timing.round(2))

# Separate annual contracts. The numbers staying are scenario assumptions.
# The last case retains 90 members, as under guaranteed terms, to isolate
# the effect of the revised price on the year-two balance.
annual_claims_per_retained_member = 110
renewal = pd.DataFrame(
    [
        ("guaranteed", 90, 100),
        ("revised", 80, 120),
        ("revised, equal retention", 90, 120),
    ],
    columns=["terms", "retained", "price"],
)
renewal["premium"] = renewal.retained * renewal.price
renewal["claims"] = renewal.retained * annual_claims_per_retained_member
renewal["balance"] = renewal.premium - renewal.claims
print("Year two, from 100 members paying 100 each in year one")
print(renewal.to_string(index=False))
# sync:end income-duration


def check(actual, target):
    assert math.isclose(actual, target, rel_tol=0, abs_tol=1e-9), (actual, target)


# One starting risk set supplies both cause-specific proportions.
incidence = onsets / exposed
risk = base.start.where(base.start.gt(0))
causes = base[["month", "due"]].assign(recovery=base.recovered / risk, death=base.died / risk)
print(f"Incidence among those initially at work: {incidence:.1%}")
print("Recovery and death proportions among those still disabled at each month's start")
print(causes.to_string(index=False))
third = causes.set_index("month").loc[3]
check(incidence, 1 / 50)
check(third.recovery, 9 / (100 - 20 - 20))
check(third.death, 1 / (100 - 20 - 20))
check(third.recovery + third.death, 1 - 50 / 60)

# Consecutive differences in the numbers reaching each payment give
# spells with exactly zero, one, two and three payments.
def payment_counts(rows):
    reached = [onsets, *rows.loc[rows.payable.gt(0), "end"], 0]
    return [before - after for before, after in zip(reached, reached[1:])]


# Value the paths separately from the monthly cash-flow projection.
def path_value(counts):
    total = 0
    for payments, people in enumerate(counts):
        dates = range(3, 3 + payments)
        total += people * sum(1200 / 1.01 ** month for month in dates)
    return total / 100


assert base.end.tolist() == [80, 60, 50, 40, 20]
assert slow.end.tolist() == [80, 60, 52, 44, 28]
assert base.cash.tolist() == [0, 0, 60000, 48000, 24000]
for name, rows in [("Base", base), ("Slower recovery", slow)]:
    counts = payment_counts(rows)
    print(name, "spells with zero, one, two and three payments:", counts)
    # Count terminations directly, including pre-payment exits in the first bin.
    exits_by_month = rows.recovered + rows.died
    before_first_payment = exits_by_month[rows.month.le(3)].sum()
    later_exits = exits_by_month[rows.month.gt(3)]
    final_survivors = rows.loc[rows.month.eq(5), "end"].item()
    assert counts == [before_first_payment, *later_exits, final_survivors]
    assert (rows.from_onset - rows.end / 100).abs().max() < 1e-9
    check(rows.pv.sum(), path_value(counts))
    check(rows.pv.sum() * onsets / exposed, path_value(counts) / 50)

check(duration(exits, rate=0).pv.sum(), 1320)
check(conditional_value, path_value(payment_counts(base)) * 100 * 1.01 ** 2 / 60)

# Check the risk sets against the ten terminal observations.
assert correct.risk.tolist() == [10, 6]
check(wrong, 4 / 10)
check(correct.at[month_two, "estimate"], 7 / 15)

# Extending one open spell adds a later row without changing month two.
extended = follow_up.copy()
extended.loc[extended.spell.eq("G"), ["last_month", "last_seen", "status"]] = [
    3, exits.loc[exits.month.eq(3), "due"].item(), "recovered"
]
later = continuance(extended)
check(later.at[month_two, "estimate"], 7 / 15)
assert later.index.max() > month_two and later.estimate.min() == 0

# Reject impossible exits even when the other category offsets the error.
for recovered, died in [(-1, 2), (2, -1), (0.5, 1.5), (99, 2), (60, 2)]:
    invalid = exits.astype({"recovered": float, "died": float})
    invalid.loc[1, ["recovered", "died"]] = [recovered, died]
    try:
        duration(invalid)
    except ValueError:
        continue
    raise AssertionError("Invalid exits accepted")

exhausted = duration(exits.assign(recovered=[100, 0, 0, 0, 0], died=0))
assert exhausted.from_onset.eq(0).all() and exhausted.pv.eq(0).all()
assert exhausted.conditional.iloc[1:].isna().all()

# Reclassify the other exit type as censored after each month's exits.
for absent, expected in [("died", 8 / 10 * 5 / 6), ("recovered", 9 / 10 * 5 / 6)]:
    sample = follow_up.replace({"status": {absent: "censored"}})
    observed = continuance(sample)
    assert observed[absent].eq(0).all()
    check(observed.at[month_two, "estimate"], expected)

# Measure the gap between month-end cash flows in calendar months.
def timing_gap(schedule, receipt_month, payment_month):
    dates = schedule.set_index("month", verify_integrity=True).due
    receipt = dates.at[receipt_month].to_period("M")
    payment = dates.at[payment_month].to_period("M")
    return payment.ordinal - receipt.ordinal


gap = timing_gap(exits, 3, 5)
print(f"Months between the asset receipt and the benefit payment: {gap}")
assert gap == 5 - 3
assert timing_gap(exits.iloc[::-1], 4, 5) == 1
for row in timing.itertuples():
    check(row.asset * (1 + row.rate) ** 3, 1000)
    check(row.liability * (1 + row.rate) ** 5, 1000)
    check(row.asset / row.liability, (1 + row.rate) ** gap)

# Compare retained members on the same claim cost per head.
assert renewal.balance.tolist() == [-900, 800, 900]
margin = renewal.balance / renewal.retained
print("Year-two margin per retained member")
print(renewal[["terms"]].assign(margin=margin).to_string(index=False))
assert margin.eq(renewal.price - 110).all()


# Compare the two stated retention assumptions, keeping the initial cohort fixed.
leavers = 100 - renewal.set_index("terms").retained
extra_leavers = leavers["revised"] - leavers["guaranteed"]
claims = renewal.set_index("terms").claims
print(f"Additional leavers under the revised-price assumption: {extra_leavers}")
check(extra_leavers, (claims["guaranteed"] - claims["revised"]) / 110)
check(leavers["revised, equal retention"], leavers["guaranteed"])

# Reordering an extract or repeating a terminal observation must not reprice it.
def require_rejection(operation, records):
    try:
        operation(records)
    except ValueError:
        return
    raise AssertionError("Invalid timeline or spell ID accepted")


require_rejection(duration, exits.iloc[::-1])
require_rejection(duration, exits.assign(month=[1, 2, 2, 4, 5]))
require_rejection(duration, exits.iloc[:-1])
require_rejection(duration, exits.assign(due=month_ends + pd.Timedelta(days=1)))
repeated_c = pd.concat([follow_up, follow_up.loc[follow_up.spell.eq("C")]])
require_rejection(continuance, repeated_c)
for missing in [pd.NA, " "]:
    damaged = follow_up.copy()
    damaged.loc[damaged.spell.eq("C"), "spell"] = missing
    require_rejection(continuance, damaged)
check(continuance(follow_up.iloc[::-1]).at[month_two, "estimate"], 7 / 15)
