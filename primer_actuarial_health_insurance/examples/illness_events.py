# sync:begin illness-events
import math

import pandas as pd

# Synthetic evidence flags represent assessor decisions, not diagnostic tests.
entrants = pd.DataFrame({"person": range(1, 10001)})
lump_sum, interest = 50000, 0.05
reports = pd.DataFrame({
    "person": range(1, 41),
    "report": range(101, 141),
    "event_day": 100,
    "clinical": [True] * 35 + [False] * 5,
    "biomarker": [True] * 30 + [False] * 10,
    "last_alive": [119] * 3 + [130] * 37,
    "death_day": [120] * 3 + [None] * 37,
})

# One person can have two reports for the same event. Keep both report IDs.
repeat = reports.loc[reports.person.eq(4)].assign(report=141)
register = pd.concat([reports, repeat], ignore_index=True)
key = ["person", "event_day"]
evidence = ["clinical", "biomarker", "last_alive", "death_day"]
assert register.report.is_unique
assert register.groupby(key)[evidence].nunique(dropna=False).le(1).all().all()
events = register.drop_duplicates(key)
print("Reports and unique events:", len(register), len(events))


def classify(records, days):
    if pd.isna(days) or not math.isfinite(days) or days < 0 or days % 1:
        raise ValueError("Survival days must be a non-negative whole number")
    result = records.copy()
    # Use one nullable representation for absent life and death observations.
    dates = result[["event_day", "last_alive", "death_day"]].astype("Float64")
    valid_days = dates.ge(0) & dates.mod(1).eq(0)
    if dates.event_day.isna().any() or not valid_days.all().all():
        raise ValueError("Expected non-negative whole days and a known event date")

    before_event = dates.last_alive.lt(dates.event_day) | dates.death_day.lt(dates.event_day)
    alive_after_death = dates.last_alive.ge(dates.death_day)
    if before_event.fillna(False).any() or alive_after_death.fillna(False).any():
        raise ValueError("Inconsistent event, life or death dates")

    result["test_day"] = result.event_day + days
    # A missing assessment leaves the definition unresolved.
    definition = result.clinical.astype("boolean") & result.biomarker.astype("boolean")
    # A missing death date does not itself establish survival.
    early_death = dates.death_day.le(result.test_day).fillna(False)
    # A confirmed later death also establishes survival through the test day.
    survived = (
        dates.last_alive.ge(result.test_day) | dates.death_day.gt(result.test_day)
    ).fillna(False)

    result["decision"] = "pending"
    # A known early death rules out payment even if a flag is unresolved.
    result.loc[early_death, "decision"] = "survival failed"
    result.loc[~definition, "decision"] = "definition failed"
    result.loc[definition & survived & ~early_death, "decision"] = "payable"
    return result


# The closed cohort contains at most one first event per entrant.
def closed_year(days, candidates=None):
    if candidates is None:
        candidates = events
    # A left join alone would silently discard an unrecognised person.
    if entrants.person.isna().any() or not entrants.person.is_unique:
        raise ValueError("Check entrant IDs")
    if not candidates.person.isin(entrants.person).all():
        raise ValueError("Reconcile unmatched events before assigning no event")
    # The year-end ledger can use only survival evidence through day 365.
    year_end = 365
    known = candidates.copy()
    for field in ["last_alive", "death_day"]:
        known[field] = known[field].where(known[field].le(year_end))
    decisions = classify(known, days)
    outside = ~decisions.event_day.between(1, year_end)
    decisions.loc[outside, "decision"] = "outside cover"
    ledger = entrants.merge(decisions, on="person", how="left", validate="one_to_one")
    ledger["decision"] = ledger.decision.fillna("no event")
    ledger["cash"] = ledger.decision.eq("payable") * lump_sum
    return ledger


base = closed_year(30)
assert not base.decision.eq("pending").any()
print("Year-end result by outcome")
print(base.groupby("decision").agg(people=("person", "size"), cash=("cash", "sum")))

# Change the clause separately from the incidence assumption.
short = closed_year(10)
assert not short.decision.eq("pending").any()
for days, ledger in [(30, base), (10, short)]:
    cost = ledger.cash.mean() / (1 + interest)
    print(f"{days}-day survival: {ledger.cash.sum():,.0f} paid, {cost:.2f} per entrant")

# Keep the observed definition and survival proportions when incidence doubles.
# Events outside the policy year do not belong to this year's incidence.
observed = base.decision
candidate_count = observed.isin(["definition failed", "survival failed", "payable"]).sum()
covered_count = observed.isin(["survival failed", "payable"]).sum()
qualifying_count = observed.eq("payable").sum()
assert candidate_count > 0 and covered_count > 0

candidates = 2 * candidate_count
covered = candidates * (covered_count / candidate_count)
qualifying = covered * (qualifying_count / covered_count)
higher_cost = qualifying * lump_sum / len(entrants) / (1 + interest)
print(f"Double incidence: {covered:g} meet definition, {qualifying:g} qualify")
print(f"Discounted cost per entrant: {higher_cost:.2f}")

# Separate follow-up scenarios. No settlement date is assumed after year end.
late = pd.DataFrame({
    "person": ["L", "L", "L"],
    "event_day": 350,
    "clinical": True,
    "biomarker": True,
    "last_alive": [365, 380, 369],
    "death_day": [None, None, 370],
})
updates = classify(late, 30)
print("One pending record and two possible resolutions")
columns = ["person", "last_alive", "death_day", "test_day", "decision"]
print(updates[columns].to_string(index=False, na_rep="-"))

# Only the accelerated rider uses part of a separate death benefit.
cover = pd.DataFrame({
    "arrangement": ["standalone", "additional", "accelerated"],
    "illness": lump_sum,
    "death_cover": [0, 100000, 100000],
})
used = cover.illness.where(cover.arrangement.eq("accelerated"), 0)
cover["remaining"] = cover.death_cover - used
print("Death cover remaining after payment of the illness benefit")
print(cover.to_string(index=False))
# sync:end illness-events

# Count elapsed days at year end, keeping later evidence out of the decision.
year_end = updates.loc[updates.last_alive.eq(365)]
elapsed = (year_end.last_alive - year_end.event_day).item()
remaining_days = (year_end.test_day - year_end.last_alive).item()
print(f"Day 365: {elapsed:g} days elapsed, {remaining_days:g} still required")
assert elapsed == 30 - remaining_days == 15
assert year_end.decision.item() == "pending"


def check(actual, target):
    assert math.isclose(actual, target, rel_tol=0, abs_tol=1e-9), (actual, target)


# The mutually exclusive entrant sets come from the original case design.
expected = {
    "no event": range(41, 10001),
    "definition failed": range(31, 41),
    "survival failed": range(1, 4),
    "payable": range(4, 31),
}
for outcome, people in expected.items():
    assert set(base.loc[base.decision.eq(outcome), "person"]) == set(people)

assert len(events) == 40 and len(register) == 41 and len(base) == 10000
assert base.cash.sum() == 1350000
chain = (40 / 10000) * (30 / 40) * (27 / 30)
check(base.cash.mean() / 1.05, chain * 50000 / 1.05)

# Double the number of people with events, retaining the observed outcome mix.
def doubled_counts(ledger):
    decisions = ledger.decision
    return {
        "candidates": 2 * decisions.isin(["definition failed", "survival failed", "payable"]).sum(),
        "covered": 2 * decisions.isin(["survival failed", "payable"]).sum(),
        "qualifying": 2 * decisions.eq("payable").sum(),
    }


doubled = doubled_counts(base)
print("Doubled incidence from observed counts:", doubled)
assert doubled["candidates"] == 2 * len(events) == candidates
check(doubled["covered"], covered)
check(doubled["qualifying"], qualifying)
check(higher_cost, 2 * base.cash.mean() / 1.05)
# Losing one payable event removes two people from each projected count.
fewer = closed_year(30, events.loc[events.person.ne(4)])
assert doubled_counts(fewer) == {"candidates": 78, "covered": 58, "qualifying": 52}

# Events outside the policy year are not part of its incidence mix.
outside_events = events.copy()
outside_events.loc[outside_events.person.eq(4), ["event_day", "last_alive"]] = [370, 400]
outside = closed_year(30, outside_events)
assert outside.loc[outside.person.eq(4), "decision"].item() == "outside cover"
assert doubled_counts(outside) == {"candidates": 78, "covered": 58, "qualifying": 52}

# Removing all three survival failures leaves only payable covered events.
without_failures = base.loc[base.decision.ne("survival failed")]
assert doubled_counts(without_failures) == {"candidates": 74, "covered": 54, "qualifying": 54}
assert doubled_counts(base.iloc[:0]) == {"candidates": 0, "covered": 0, "qualifying": 0}

# Count people entitled to payment under each survival clause.
short_payees = short.decision.eq("payable").sum()
extra_payees = short_payees - base.decision.eq("payable").sum()
print(f"10-day clause: {short_payees} payees, {extra_payees} more than under 30 days")
assert short_payees == 30 and extra_payees == 3
assert set(short.loc[short.cash.gt(base.cash), "person"]) == {1, 2, 3}
check(short.cash.sum() - base.cash.sum(), extra_payees * lump_sum)
assert updates.decision.tolist() == ["pending", "payable", "survival failed"]
boundary = late.head(1).assign(death_day=380, last_alive=379)
assert classify(boundary, 30).decision.item() == "survival failed"
nullable = late.astype({"last_alive": "Int64", "death_day": "Int64"})
assert classify(nullable, 30).decision.tolist() == updates.decision.tolist()
unknown = nullable.head(1).assign(last_alive=pd.NA)
assert classify(unknown, 30).decision.item() == "pending"
later_death = boundary.assign(last_alive=380, death_day=381)
assert classify(later_death, 30).decision.item() == "payable"
for last_alive in [365, pd.NA]:
    evidence_at_death = later_death.assign(last_alive=last_alive)
    assert classify(evidence_at_death, 30).decision.item() == "payable"


def expect_invalid(records, days):
    try:
        classify(records, days)
    except ValueError:
        return
    raise AssertionError("Invalid survival period or dates accepted")


for days in [-1, 0.5, pd.NA]:
    expect_invalid(late, days)
for invalid in [
    boundary.assign(event_day=pd.NA),
    boundary.assign(event_day=-1),
    boundary.assign(last_alive=349),
    boundary.assign(last_alive=379.5),
    boundary.assign(death_day=349),
    boundary.assign(last_alive=380),
    boundary.assign(last_alive=381),
]:
    expect_invalid(invalid, 30)

missing_flag = late.loc[late.last_alive.eq(380)].assign(clinical=pd.NA)
assert classify(missing_flag, 30).decision.item() == "pending"
missing_biomarker = late.assign(biomarker=pd.NA)
assert classify(missing_biomarker, 30).decision.tolist() == [
    "pending", "pending", "survival failed"
]
failed = boundary.assign(biomarker=False)
assert classify(failed, 30).decision.item() == "definition failed"
assert cover.remaining.tolist() == [0, 100000, 50000]

# A mistyped ID must not turn a payable event into an apparent non-claim.
for unknown in [10001, pd.NA]:
    unmatched = events.copy()
    unmatched.loc[unmatched.person.eq(4), "person"] = unknown
    try:
        closed_year(30, unmatched)
    except ValueError as error:
        assert "unmatched events" in str(error)
    else:
        raise AssertionError("Unmatched candidate accepted")
assert closed_year(30, events.iloc[::-1]).cash.equals(base.cash)

# Only the first event qualifies for the year-end payment.
year_boundary = events.loc[events.person.isin([4, 5, 6])].assign(
    event_day=[335, 350, 370], last_alive=[365, 380, 400]
)
at_close = closed_year(30, year_boundary).set_index("person").loc[[4, 5, 6]]
assert at_close.test_day.tolist() == [365, 380, 400]
assert at_close.decision.tolist() == ["payable", "pending", "outside cover"]
assert at_close.cash.tolist() == [50000, 0, 0]
assert classify(year_boundary.iloc[[1]], 30).decision.item() == "payable"

# Later evidence alone cannot resolve an earlier snapshot.
for evidence in [
    year_boundary.iloc[[0]].assign(last_alive=366),
    year_boundary.iloc[[0]].assign(last_alive=364, death_day=366),
]:
    at_close = closed_year(30, evidence).set_index("person").loc[4]
    assert at_close.decision == "pending" and at_close.cash == 0
    assert classify(evidence, 30).decision.item() == "payable"

# Preserve the day-365 extract separately from a later follow-up observation.
frozen_event = year_boundary.iloc[[0]].copy()
frozen_decision = closed_year(30, frozen_event).set_index("person").loc[4, "decision"]
later_event = frozen_event.assign(last_alive=380)
assert classify(later_event, 30).decision.item() == "payable"
assert closed_year(30, frozen_event).set_index("person").loc[4, "decision"] == frozen_decision == "payable"
