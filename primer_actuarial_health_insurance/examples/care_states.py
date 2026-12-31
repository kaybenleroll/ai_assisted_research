# sync:begin care-states
from itertools import product
from math import isclose, isfinite
from numbers import Real

import pandas as pd

# Both activities must require help to trigger care. Missing evidence
# postpones the decision even when help with bathing is established.
assessments = pd.DataFrame(
    [(False, True), (False, False), (False, None)],
    columns=["bath_unaided", "dress_unaided"],
)


def assess(row):
    # Member IDs and other administrative fields are not assessment evidence.
    activities = row[["bath_unaided", "dress_unaided"]]
    if activities.isna().any():
        return "await evidence"
    return "care" if not activities.any() else "independent"


assessments["decision"] = assessments.apply(assess, axis=1)
print("Illustrative assessments of living members")
print(assessments.to_string(index=False))

# Each row starts in one state. Columns describe the next anniversary.
# Each year the same probabilities apply to everyone in the same current state.
states = ["independent", "care", "dead"]
base = pd.DataFrame.from_dict(
    {
        "independent": [0.85, 0.10, 0.05],
        "care": [0.20, 0.60, 0.20],
        "dead": [0, 0, 1],
    },
    orient="index",
    columns=states,
)

# The first year's invoice grows annually. The annual limit stays fixed.
invoice = 18000
growth = 0.10
annual_cap = 20000
interest = 0.05


def validate(matrix):
    if list(matrix.index) != states or list(matrix.columns) != states:
        raise ValueError("Use independent, care, dead in both dimensions")

    # Nullable comparisons can omit missing entries when reduced with all().
    if matrix.isna().any().any() or not matrix.dtypes.map(
        pd.api.types.is_numeric_dtype
    ).all():
        raise ValueError("All transition probabilities must be present and numeric")
    if not ((matrix >= 0) & (matrix <= 1)).all().all():
        raise ValueError("An entry is outside [0, 1]")
    if (matrix.sum(axis=1) - 1).abs().max() > 1e-12:
        raise ValueError("Each row must sum to one")
    if matrix.loc["dead"].tolist() != [0, 0, 1]:
        raise ValueError("Death must be absorbing")
    if matrix.at["care", "independent"] == 0 or matrix.at["care", "dead"] == 0:
        raise ValueError("This model requires recovery and death from care")


def project(matrix, cap=None):
    validate(matrix)
    if cap is None:
        cap = annual_cap
    if not isinstance(cap, Real) or not isfinite(cap) or cap < 0:
        raise ValueError("The annual cap must be finite and non-negative")

    # Every entrant starts independent. Propagate the full distribution
    # so that recovery and later re-entry both contribute to occupancy.
    current = pd.Series({"independent": 1.0, "care": 0.0, "dead": 0.0})
    rows = []
    for year in range(1, 4):
        current = current @ matrix

        # Each year has a fresh limit. Cap a claimant's bill before
        # weighting by the chance of being in care at the anniversary.
        bill = invoice * (1 + growth) ** (year - 1)
        eligible = min(bill, cap)
        expected = current["care"] * eligible
        rows.append({
            "year": year,
            **current.to_dict(),
            "invoice": bill,
            "capped": eligible,
            "expected": expected,
            "pv": expected / (1 + interest) ** year,
        })
    return pd.DataFrame(rows)


def change_care(row):
    # Reject scalar broadcasting and mislabelled replacement probabilities.
    if not isinstance(row, (list, tuple, pd.Series)) or len(row) != len(states):
        raise ValueError("Supply one probability per destination")
    if isinstance(row, pd.Series) and list(row.index) != states:
        raise ValueError("Use independent, care, dead for the replacement row")
    alternative = base.copy()
    alternative.loc["care"] = row
    return alternative


# Both errors must stop valuation. The second row still sums to one.
for row in [[0.10, 0.60, 0.20], [0, 1, 0]]:
    try:
        project(change_care(row))
    except ValueError as error:
        print("Rejected", row, "-", error)
    else:
        raise AssertionError("Invalid care row accepted")

# Reassign the missing probability to persistence, leaving deaths unchanged.
slow = change_care([0.10, 0.70, 0.20])
ordinary = project(base)
revised = project(slow)
for name, table in [("Base", ordinary), ("Lower recovery", revised)]:
    print(name, "year-end occupancy, cash and value per original entrant")
    print(table.to_string(index=False, formatters={"pv": "{:,.2f}".format}))
    print(f"Present value at entry: {table.pv.sum():,.2f}")
print(f"Increase from lower recovery: {revised.pv.sum() - ordinary.pv.sum():,.2f}")


# Independent check. Enumerate every sequence of three year-end states.
def enumerate_paths(matrix):
    capped_by_year = {1: 18000, 2: 19800, 3: 20000}
    rows = []
    for path in product(states, repeat=3):
        start, probability, value = "independent", 1.0, 0.0
        for year, end in enumerate(path, start=1):
            probability *= matrix.at[start, end]
            if end == "care":
                # Hand-capped invoices use calendar year, even after re-entry.
                value += capped_by_year[year] / 1.05 ** year
            start = end
        rows.append((*path, probability, value))
    return pd.DataFrame(rows, columns=["year1", "year2", "year3", "probability", "pv"])


for name, matrix in [("Base", base), ("Lower recovery", slow)]:
    paths = enumerate_paths(matrix)
    final_care = paths.loc[paths.year3.eq("care") & paths.probability.gt(0)]
    print(name, "paths ending in care and their values before weighting")
    print(final_care.to_string(index=False))

    # Earlier years can pay even if the member ends outside care.
    print(f"All paths weighted: {paths.probability.dot(paths.pv):,.2f}")
# sync:end care-states

from fractions import Fraction


def check(actual, target):
    assert isclose(actual, target, rel_tol=0, abs_tol=1e-9), (actual, target)


# Reduce recovery alone, then assign the shortfall to continued care.
def restore_persistence(recovery):
    proposed = base.loc["care"].copy()
    proposed["independent"] = recovery
    total = proposed.sum()
    shortfall = 1 - total
    corrected = proposed.copy()
    corrected["care"] += shortfall
    return total, shortfall, corrected


row_total, shortfall, corrected = restore_persistence(slow.at["care", "independent"])
print(f"Proposed row total: {row_total:.2f}. Missing probability: {shortfall:.2f}")
print(f"Corrected probability of remaining in care: {corrected['care']:.2f}")
# The missing mass equals the reduction in recoveries. Death is unchanged.
check(shortfall, base.at["care", "independent"] - corrected["independent"])
check(corrected["care"], 1 - corrected["independent"] - base.at["care", "dead"])
assert (corrected - slow.loc["care"]).abs().max() < 1e-9
_, larger_shortfall, alternative_row = restore_persistence(0.05)
check(larger_shortfall, 0.15)
check(alternative_row["care"], 0.75)
validate(change_care(alternative_row))

assert assessments.decision.tolist() == ["independent", "care", "await evidence"]
assert project(change_care([0.20, 0.60, 0.20])).equals(ordinary)
for table, cash in [(ordinary, [1800, 2871, 3225]), (revised, [1800, 3069, 3635])]:
    assert (table.expected - cash).abs().max() < 1e-9
assert ordinary.capped.tolist() == [18000, 19800, 20000]
assert ordinary.invoice.gt(annual_cap).tolist() == [False, False, True]

by_year = ordinary.set_index("year", verify_integrity=True)
lower_recovery = revised.set_index("year", verify_integrity=True)
check(by_year.at[3, "invoice"] - annual_cap, 1780)
check(lower_recovery.at[3, "expected"] - by_year.at[3, "expected"], 410)

# Round to cents once. Rounding each row first changes the total.
row_cents = (100 * ordinary.pv).round().astype(int)
total_cents = round(100 * ordinary.pv.sum())
overstatement = row_cents.sum() - total_cents
print(f"Rounded rows: {row_cents.sum() / 100:,.2f}. Rounded total: {total_cents / 100:,.2f}")
print(f"Overstatement from adding rounded rows: {overstatement / 100:.2f}")

# At 5% the exact one-year discount factor is 20/21. Rebuild cash in cents
# from the three checked cash amounts, without using the projected PV column.
discounted = [
    100 * cash * Fraction(20, 21) ** year
    for year, cash in enumerate([1800, 2871, 3225], start=1)
]
assert row_cents.tolist() == [round(amount) for amount in discounted]
assert total_cents == round(sum(discounted)) and overstatement == 1

# Match the same anniversary in each scenario. Report absolute percentage points.
occupancy = pd.concat({
    "base": by_year.care,
    "slower": lower_recovery.care,
}, axis=1).sort_index()
occupancy["point_change"] = 100 * (occupancy.slower - occupancy.base)
print("Care probabilities and change in percentage points")
print(occupancy.round(5).to_string())

# Year three inherits a different starting mix and a higher persistence rate.
mix_effect = 0.01 * (0.60 - 0.10)
persistence_effect = 0.155 * 0.10
check(occupancy.at[1, "point_change"], 0)
check(occupancy.at[2, "point_change"], 100 * 0.10 * 0.10)
check(occupancy.at[3, "point_change"], 100 * (mix_effect + persistence_effect))

# Compare every occupancy, including death, with the path distribution.
for matrix, table in [(base, ordinary), (slow, revised)]:
    paths = enumerate_paths(matrix)
    check(paths.probability.sum(), 1)
    check(paths.probability.dot(paths.pv), table.pv.sum())
    assert table[states].ge(0).all().all() and table.dead.is_monotonic_increasing
    assert (table[states].sum(axis=1) - 1).abs().max() < 1e-12
    for row in table.itertuples():
        mass = paths.groupby(f"year{row.year}").probability.sum()
        for state in states:
            check(mass[state], getattr(row, state))
    path = paths.set_index(["year1", "year2", "year3"])
    returning = path.loc[("care", "independent", "care")]
    check(returning.probability, 0.002 if matrix is base else 0.001)
    check(returning.pv, 18000 / 1.05 + 20000 / 1.05 ** 3)
    check(path.loc[("independent", "dead", "dead"), "pv"], 0)

# Contrast a lifetime cap on the same recovery-and-return path.
remaining_limit = annual_cap - by_year.at[1, "capped"]
check(min(by_year.at[3, "invoice"], remaining_limit), 2000)

# An absorbing state cannot release a member back into the living states.
invalid = base.copy()
invalid.loc["dead"] = [0.1, 0, 0.9]
try:
    validate(invalid)
except ValueError as error:
    assert "absorbing" in str(error)
else:
    raise AssertionError("A return from death was accepted")


# Regression checks for inputs that might otherwise change the model silently.
def reject(operation):
    try:
        operation()
    except ValueError:
        return
    raise AssertionError("Invalid input accepted")


tagged = assessments.assign(member_id=[101, 102, 103], comment=None)
assert tagged.apply(assess, axis=1).equals(assessments.decision)
reject(lambda: project(base.iloc[::-1]))
reject(lambda: project(base.iloc[:, ::-1]))
reject(lambda: project(base.rename(columns={"dead": "lost"})))
missing = base.astype("Float64")
missing.at["dead", "care"] = pd.NA  # Other entries in this row still sum to one.
reject(lambda: project(missing))
reject(lambda: change_care(1 / 3))
reject(lambda: change_care([0.20]))
reject(lambda: change_care([0.10, 0.60, 0.20, 0.10]))
reject(lambda: change_care(base.loc["care"].iloc[::-1]))
reject(lambda: project(base, cap=-1))
assert project(base, cap=0).expected.eq(0).all()
assert project(base, cap=19800).capped.tolist() == [18000, 19800, 19800]
