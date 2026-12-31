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
    result.loc[~definition, "decision"] = "definition failed"
    result.loc[definition & early_death, "decision"] = "survival failed"
    result.loc[definition & survived & ~early_death, "decision"] = "payable"
    return result


# The closed cohort contains at most one first event per entrant.
def closed_year(days):
    decisions = classify(events, days)
    ledger = entrants.merge(decisions, on="person", how="left", validate="one_to_one")
    ledger["decision"] = ledger.decision.fillna("no event")
    assert not ledger.decision.eq("pending").any()
    ledger["cash"] = ledger.decision.eq("payable") * lump_sum
    return ledger


base = closed_year(30)
print("Year-end result by outcome")
print(base.groupby("decision").agg(people=("person", "size"), cash=("cash", "sum")))

# Change the clause separately from the incidence assumption.
short = closed_year(10)
for days, ledger in [(30, base), (10, short)]:
    cost = ledger.cash.mean() / (1 + interest)
    print(f"{days}-day survival: {ledger.cash.sum():,.0f} paid, {cost:.2f} per entrant")

candidates = 80
covered = candidates * (30 / 40)
qualifying = covered * (27 / 30)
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
check(higher_cost, 2 * base.cash.mean() / 1.05)
assert set(short.loc[short.cash.gt(base.cash), "person"]) == {1, 2, 3}
check(short.cash.sum() - base.cash.sum(), 3 * 50000)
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
assert cover.remaining.tolist() == [0, 100000, 50000]
