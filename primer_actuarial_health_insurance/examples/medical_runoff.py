# sync:begin medical-ledger
from math import isclose

import numpy as np
import pandas as pd


# The insurer approves one benefit per service on receipt of the report.
# Keep both approved amounts and cash in whole cents until aggregation.
benefit_cents = {"visit": 68 * 100, "admission": 1684 * 100}


def service_lines(batch, treated, reported, visits_a, visits_b, admits_a, admits_b):
    counts = [
        ("A", "visit", visits_a),
        ("B", "visit", visits_b),
        ("A", "admission", admits_a),
        ("B", "admission", admits_b),
    ]
    rows = [
        (f"{batch}-{group}-{service}-{i}", group, service)
        for group, service, count in counts
        for i in range(1, count + 1)
    ]
    lines = pd.DataFrame(rows, columns=["line_id", "group", "service"])
    lines["service_date"] = pd.Timestamp(treated)
    lines["reported"] = pd.Timestamp(reported)
    lines["month"] = lines.service_date.dt.to_period("M")
    lines["benefit"] = lines.service.map(benefit_cents)
    return lines


# No payment date appears twice for one line in this example.
def transfer(lines, date, cents):
    cash = lines[["line_id"]].copy()
    cash["payment_id"] = cash.line_id + ":" + date
    cash["paid_on"] = pd.Timestamp(date)
    cash["cents"] = cents
    return cash


jan = service_lines(
    "J", treated="2026-01-15", reported="2026-01-31",
    visits_a=12, visits_b=18, admits_a=1, admits_b=1,
)
feb = service_lines(
    "F", treated="2026-02-15", reported="2026-02-28",
    visits_a=14, visits_b=18, admits_a=0, admits_b=2,
)
mar = service_lines(
    "M", treated="2026-03-15", reported="2026-03-31",
    visits_a=5, visits_b=6, admits_a=1, admits_b=1,
)
reports = pd.concat([jan, feb, mar], ignore_index=True)

# The March B admission is only partly settled. Other known March lines are paid.
partial = (mar.group == "B") & (mar.service == "admission")
march_paid = mar.benefit.mask(partial, 1284 * 100)

# The 80%, 15% and 5% instalments each give whole cents for these benefits.
# Stop at 31 March, even for February lines with a final instalment due.
payments = pd.concat([
    transfer(jan, "2026-01-31", jan.benefit * 80 // 100),
    transfer(jan, "2026-02-28", jan.benefit * 15 // 100),
    transfer(jan, "2026-03-31", jan.benefit * 5 // 100),
    transfer(feb, "2026-02-28", feb.benefit * 80 // 100),
    transfer(feb, "2026-03-31", feb.benefit * 15 // 100),
    transfer(mar, "2026-03-31", march_paid),
], ignore_index=True)
# sync:end medical-ledger

# sync:begin medical-runoff
period_start = pd.Timestamp("2026-01-01")
period_end = pd.Timestamp("2026-03-31")


def quarter_services(reports):
    # Derive the month from the service date, even if a stored label is stale.
    selected = reports.loc[reports.service_date.between(period_start, period_end)]
    return selected.assign(month=selected.service_date.dt.to_period("M"))


def check_cents(values):
    if not isinstance(values, pd.Series) or values.dtype.kind not in "iuf":
        raise ValueError("Supply numeric amounts in cents")
    if values.isna().any() or not np.isfinite(values).all():
        raise ValueError("Missing or non-finite amount")
    if values.lt(0).any() or not values.mod(1).eq(0).all():
        raise ValueError("Use non-negative whole cents")


def snapshot(reports, payments, cutoff):
    if not isinstance(cutoff, pd.Timestamp) or cutoff < period_start:
        raise ValueError("Expected a cut-off date on or after the start of the quarter")
    if reports.reported.isna().any() or payments.paid_on.isna().any():
        raise ValueError("Missing report or payment date")

    # Freeze the evidence before checking the records. In this example each
    # report and payment first becomes available on its transaction date.
    known = reports.loc[reports.reported <= cutoff]
    visible = payments.loc[payments.paid_on <= cutoff]
    if known.service_date.isna().any():
        raise ValueError("Missing service date on a visible report")

    # Do not let two absent identifiers match, or omit an unknown benefit.
    for ids in [known.get("line_id"), visible.get("line_id"), visible.get("payment_id")]:
        if ids is None or ids.isna().any() or ids.astype("string").str.strip().eq("").any():
            raise ValueError("Missing or blank service or payment ID")
    check_cents(known.get("benefit"))
    check_cents(visible.get("cents"))
    if not known.line_id.is_unique or not visible.payment_id.is_unique:
        raise ValueError("Duplicate service or payment")
    if not visible.line_id.isin(known.line_id).all():
        raise ValueError("Payment without a visible report")

    # Each visible payment must follow or coincide with its own report.
    if (known.service_date > known.reported).any():
        raise ValueError("Report before service")
    report_dates = known.set_index("line_id").reported
    if (visible.paid_on < visible.line_id.map(report_dates)).any():
        raise ValueError("Payment before report")

    # Keep the service period fixed even when the cut-off moves to May.
    known = quarter_services(known)
    visible = visible.loc[visible.line_id.isin(known.line_id)]

    # Sum instalments before joining, keeping reports with no payment yet.
    paid = visible.groupby("line_id").cents.sum().rename("paid")
    lines = known.join(paid, on="line_id", validate="one_to_one")
    lines["paid"] = lines.paid.fillna(0).astype("int64")
    if (lines.paid > lines.benefit).any():
        raise ValueError("Cash exceeds approved benefit")

    # Present the monthly balances in currency units.
    totals = lines.groupby("month")[["benefit", "paid"]].sum() / 100
    totals["known_unpaid"] = totals.benefit - totals.paid
    return totals


# Each diagonal contains only payments visible at that month end.
cutoff = pd.Timestamp("2026-03-31")
frozen = snapshot(reports, payments, cutoff)

# Age zero is the service month. Leave future ages blank, even for paid lines.
diagonals = []
for date in pd.date_range("2026-01-31", cutoff, freq="ME"):
    row = snapshot(reports, payments, date).reset_index()
    row["age"] = date.to_period("M").ordinal - row.month.astype(int)
    diagonals.append(row)

triangle = pd.concat(diagonals).pivot(index="month", columns="age", values="paid")
print("Cumulative cash by service month and age, in currency units")
print(triangle.to_string(na_rep=""))
print("Reports and cash at 31 March")
print(frozen.to_string())

# The instalments belong to the closed 2024 experience, not a fit to 2026.
visit_cost_2024 = 25 * 64
admission_cost_2024 = 2 * 1600
january_cost = visit_cost_2024 + admission_cost_2024
history = pd.DataFrame({"age": [0, 1, 2], "instalment": [80, 15, 5]})
history["cash"] = january_cost * history.instalment / 100
history["paid_to_date"] = history.cash.cumsum()
history["completion"] = history.paid_to_date / january_cost
print("January 2024 settlement by age, in currency units")
print(history.to_string(index=False))

# Apply the historical fraction for the age reached by each month at cut-off.
historical = history.set_index("age").completion
ages = cutoff.to_period("M").ordinal - frozen.index.astype(int)
completion = pd.Series(ages, index=frozen.index).map(historical)

# The renewal quote gives monthly volumes for the whole group.
quoted_visits = 30.8
quoted_admissions = 2.2
expected = 3 * (quoted_visits * 68 + quoted_admissions * 1684)

service_months = pd.period_range(period_start, period_end, freq="M")


def estimate(fractions):
    # A missing month could disappear when pandas totals the quarter.
    if not isinstance(fractions, pd.Series) or fractions.dtype.kind not in "iuf":
        raise ValueError("Supply numeric completion fractions indexed by service month")
    for months in [frozen.index, fractions.index]:
        if not months.sort_values().equals(service_months):
            raise ValueError("Supply one row per quarter service month")
    if fractions.isna().any() or not np.isfinite(fractions).all():
        raise ValueError("Supply complete, finite fractions")
    if not fractions.between(0, 1, inclusive="right").all():
        raise ValueError("Completion must be positive and at most one")

    # Match fractions by service month. Unpaid includes approved balances,
    # whereas unseen covers only the amount above reported benefits.
    result = frozen.assign(completion=fractions)
    result["ultimate"] = result.paid / result.completion
    result["unpaid"] = result.ultimate - result.paid
    result["unseen"] = result.ultimate - result.benefit
    if (result.unseen < -1e-8).any():
        raise ValueError("Estimate below fixed reported benefits")
    return result


# Change only March. Store both estimates before obtaining the later records.
stress = completion.copy()
stress.loc["2026-03"] = 0.55
estimates = pd.concat(
    {"historical": estimate(completion), "delay": estimate(stress)},
    names=["scenario", "month"],
)
quarter = estimates.groupby(level="scenario", sort=False)[
    ["ultimate", "paid", "known_unpaid", "unseen", "unpaid"]
].sum()
quarter["expected"] = expected
quarter["actual_to_expected_pct"] = 100 * quarter.ultimate / expected

print("Estimated benefits by month and scenario")
print(estimates.round(2).to_string())
print("First-quarter estimates at 31 March, before later reports")
print(quarter.round(2).to_string())
# sync:end medical-runoff

# Independent checks from the service counts and the approved unpaid balances.
def check(value, target):
    assert isclose(value, target, rel_tol=0, abs_tol=1e-8), (value, target)


assert reports.service_date.le(reports.reported).all()
assert history.paid_to_date.tolist() == [3840, 4560, 4800]
assert triangle.notna().sum(axis=1).tolist() == [3, 2, 1]
assert triangle.loc["2026-01"].tolist() == [4326.40, 5137.60, 5408]
assert triangle.loc["2026-02"].dropna().tolist() == [4435.20, 5266.80]
assert triangle.loc["2026-03"].dropna().tolist() == [3716]
assert frozen.benefit.tolist() == [30 * 68 + 2 * 1684, 32 * 68 + 2 * 1684, 4116]
assert round(frozen.paid.sum() * 100) == payments.cents.sum() == 1439080

# Check the unpaid share against the unpaid amount on the same March basis.
march_estimate = estimates.loc["historical"].loc["2026-03"]
unpaid_share = 1 - march_estimate.completion
print(f"March share of ultimate still unpaid on the historical basis: {unpaid_share:.0%}")
check(unpaid_share, march_estimate.unpaid / march_estimate.ultimate)
check(march_estimate.ultimate * march_estimate.completion, march_estimate.paid)

# Wrong shortcut: applying the unpaid share to cash misses that share of unpaid costs.
march_cases = estimates.xs(pd.Period("2026-03", freq="M"), level="month")
for row in march_cases.itertuples():
    share = 1 - row.completion
    wrong_ultimate = row.paid * (1 + share)
    assert wrong_ultimate < row.ultimate
    check(row.ultimate - wrong_ultimate, row.unpaid * share)
print("Adding the unpaid percentage of cash understates both March estimates.")

# Group by payment month, independently of the service-month triangle.
cash_month = payments.groupby(payments.paid_on.dt.to_period("M")).cents.sum()
assert cash_month.index.astype(str).tolist() == ["2026-01", "2026-02", "2026-03"]
assert cash_month.tolist() == [432640, 524640, 481800]
check(cash_month.sum() / 100, frozen.paid.sum())


# Reconcile each estimate before opening the later file.
check(frozen.known_unpaid.sum(), 277.20 + 400)
check(expected, 17397.60)
for scenario, unseen in [("historical", 529), ("delay", 3716 * 100 / 55 - 4116)]:
    result = quarter.loc[scenario]
    check(result.unseen, unseen)
    check(result.unpaid, 677.20 + unseen)
    check(result.ultimate, 15068 + unseen)
    check(result.ultimate, result.unpaid + 14390.80)
    check(result.actual_to_expected_pct, (15068 + unseen) / 17397.60 * 100)

# sync:begin medical-closure
# The separate May file contains later evidence about the same quarter.
late = service_lines(
    "L", treated="2026-03-15", reported="2026-04-30",
    visits_a=10, visits_b=14, admits_a=0, admits_b=1,
)
late_visits = late.loc[late.service == "visit"]
late_admission = late.loc[late.service == "admission"]

# Clear the remaining 400 on the known admission. The late admission has
# its own instalments of 1,312.40 in April and 371.60 in May.
march_balance = 400 * 100
april_instalment = 131_240
may_instalment = 37_160
later_cash = pd.concat([
    transfer(feb, "2026-04-30", feb.benefit * 5 // 100),
    transfer(mar.loc[partial], "2026-04-30", march_balance),
    transfer(late_visits, "2026-04-30", late_visits.benefit),
    transfer(late_admission, "2026-04-30", april_instalment),
    transfer(late_admission, "2026-05-31", may_instalment),
], ignore_index=True)

all_reports = pd.concat([reports, late], ignore_index=True)
all_cash = pd.concat([payments, later_cash], ignore_index=True)
closure = pd.Timestamp("2026-05-31")
closed = snapshot(all_reports, all_cash, closure)

# Trace subsequent cash back to the original service quarter by line ID.
quarter_reports = quarter_services(all_reports.loc[all_reports.reported <= closure])
quarter_cash = all_cash.loc[
    all_cash.line_id.isin(quarter_reports.line_id) & (all_cash.paid_on <= closure)
]
after_march = quarter_cash.loc[quarter_cash.paid_on > cutoff]
paid_later = after_march.groupby("paid_on").cents.sum() / 100

# A positive shortfall means the March estimate was too low.
actual = closed.benefit.sum()
error = (actual - quarter.ultimate).rename("shortfall")

print(f"At May closure review, unpaid at 31 March: {paid_later.sum():,.2f}. "
      f"Unseen then: {actual - frozen.benefit.sum():,.2f}.")
print("Cash paid after 31 March for first-quarter services")
print(paid_later.to_string())
print("Benefits at 31 May and earlier estimates' shortfalls")
print(closed.to_string())
print(error.round(2).to_string())
print(f"Closed claims: {actual:,.2f}. Actual to expected: {actual / expected:.2%}")

# Use the quoted member-months until actual enrolment has been verified.
forecast = pd.DataFrame(
    [
        ("A", "visit", 60, 0.20 * 1.10, 68),
        ("A", "admission", 60, 0.01, 1684),
        ("B", "visit", 40, 0.40 * 1.10, 68),
        ("B", "admission", 40, 0.04, 1684),
    ],
    columns=["group", "service", "members", "frequency", "unit_cost"],
)
# Each quoted member contributes three months at the monthly service rate.
forecast["expected"] = 3 * forecast.members * forecast.frequency


def check_unit_costs(rows):
    # A missing benefit would silently remove a cost from a pandas sum.
    costs = rows.get("unit_cost")
    if not isinstance(costs, pd.Series) or costs.dtype.kind not in "iuf":
        raise ValueError("Supply numeric unit costs")
    if costs.isna().any() or not np.isfinite(costs).all():
        raise ValueError("Supply complete, finite unit costs")


def compare_groups(reports):
    check_unit_costs(forecast)
    keys = ["group", "service"]

    # A missing or unknown pair must not disappear in a left join.
    reported = pd.MultiIndex.from_frame(reports[keys])
    quoted = pd.MultiIndex.from_frame(forecast[keys])
    if not reported.isin(quoted).all():
        raise ValueError("Reconcile group and service with the forecast")

    counts = reports.groupby(keys, observed=True).size().rename("observed")
    rows = forecast.join(counts, on=keys, validate="one_to_one")

    # Only a quoted pair with no reported service gets a count of zero.
    rows["observed"] = rows.observed.fillna(0).astype(int)
    rows["difference"] = (rows.observed - rows.expected) * rows.unit_cost
    return rows


def service_totals(comparison):
    # Start with every quoted pair, including those with no reports.
    check_unit_costs(comparison)
    services = comparison.groupby("service")
    if not services.unit_cost.nunique().eq(1).all():
        raise ValueError("Check that each service has one quoted benefit")
    return services.agg(
        observed=("observed", "sum"),
        expected=("expected", "sum"),
        unit_cost=("unit_cost", "first"),
        difference=("difference", "sum"),
    )


comparison = compare_groups(quarter_reports)
drivers = service_totals(comparison)
print("Contribution to the difference from the renewal forecast")
print(drivers.round(2).to_string())
print(f"Total excess over forecast: {drivers.difference.sum():,.2f}")

print("Closed quarter against the quoted mix, subject to enrolment checks")
print(comparison[["group", "service", "expected", "observed", "difference"]])
# sync:end medical-closure

# An April report still counts towards the month of treatment.
monthly_counts = (
    quarter_reports.assign(by_cutoff=quarter_reports.reported.le(cutoff))
    .groupby(["month", "group", "service"])
    .agg(closed=("line_id", "size"), by_cutoff=("by_cutoff", "sum"))
)
b_admissions = monthly_counts.xs(("B", "admission"), level=["group", "service"])
print("Group B admissions by service month at closure and at 31 March")
print(b_admissions.to_string())
assert b_admissions.index.equals(service_months)
assert b_admissions.closed.tolist() == [1, 2, 2]
assert b_admissions.by_cutoff.tolist() == [1, 2, 1]
assert late_admission.reported.dt.strftime("%Y-%m").tolist() == ["2026-04"]

# Separate the visits already reported in March from those first seen in April.
known_visits = mar.loc[mar.service == "visit"]
late_cost = late_visits.benefit.sum() / 100
april_visits = after_march.loc[
    after_march.line_id.isin(late_visits.line_id) & (after_march.paid_on < "2026-05-01")
]
print(f"March visits reported by the cut-off: {len(known_visits)}")
print(f"March visits reported later: {len(late_visits)}. Benefits: {late_cost:.2f}")
assert len(known_visits) == 5 + 6 and len(late_visits) == 10 + 14
check(late_cost, april_visits.cents.sum() / 100)
check(late_cost, actual - frozen.benefit.sum() - 1684)

# Rebuild the final percentage from service counts and the monthly quote.
check(actual / expected, (97 * 68 + 7 * 1684) / (3 * 5799.20))
count_gap = drivers.observed - drivers.expected
group_gap = comparison.set_index(["group", "service"])
by_group = group_gap.observed - group_gap.expected
print("Closed service counts above the forecast")
print(count_gap.round(2).to_string())
print("Admission count above forecast by group")
print(by_group.xs("admission", level="service").round(2).to_string())
check(count_gap["visit"], 97 - 3 * 30.8)
check(count_gap["admission"], 7 - 3 * 2.2)
check(by_group["B", "admission"], b_admissions.closed.sum() - 120 * 0.04)
for service, gap in count_gap.items():
    check(gap, by_group.xs(service, level="service").sum())

# The later file must not affect a reconstructed March snapshot.
pd.testing.assert_frame_equal(snapshot(all_reports, all_cash, cutoff), frozen)

# A paid April visit belongs outside the first quarter, even at closure.
april = service_lines(
    "X", treated="2026-04-15", reported="2026-04-30",
    visits_a=1, visits_b=0, admits_a=0, admits_b=0,
)
extra_reports = pd.concat([all_reports, april], ignore_index=True)
extra_cash = pd.concat([all_cash, transfer(april, "2026-04-30", 6800)], ignore_index=True)
pd.testing.assert_frame_equal(snapshot(extra_reports, extra_cash, closure), closed)

# At closure the cumulative payments settle the full approved amount.
assert closed.known_unpaid.eq(0).all()
assert paid_later.tolist() == [3621.60, 371.60]
assert quarter_cash.cents.sum() == 100 * (97 * 68 + 7 * 1684) == 1838400
assert drivers.observed.to_dict() == {"admission": 7, "visit": 97}
check(paid_later.sum(), 3993.20)
check(actual - expected, 986.40)
check(actual, frozen.paid.sum() + paid_later.sum())
check(actual - frozen.benefit.sum(), 24 * 68 + 1684)
check(closed.loc["2026-03", "benefit"], 35 * 68 + 3 * 1684)
check(frozen.loc["2026-03", "paid"] / closed.loc["2026-03", "benefit"], 0.50)

# Reconcile estimation errors separately from the excess over the quote.
check(error.historical, 2787)
check(error.delay, 7432 - 3716 / 0.55)
check(drivers.difference.sum(), actual - expected)
check(drivers.loc["visit", "difference"], 312.80)
check(drivers.loc["admission", "difference"], 673.60)

# Rebuild counts by service month. Use the quoted monthly volumes as a cross-check.
benchmarks = {
    ("A", "visit"): (12 + 14 + 15, 13.2 * 3, 95.20),
    ("A", "admission"): (1 + 0 + 1, 0.60 * 3, 336.80),
    ("B", "visit"): (18 + 18 + 20, 17.6 * 3, 217.60),
    ("B", "admission"): (b_admissions.closed.sum(), 1.60 * 3, 336.80),
}
assert comparison.observed.sum() == len(quarter_reports)
for row in comparison.itertuples():
    observed, projected, difference = benchmarks[row.group, row.service]
    assert row.observed == observed
    check(row.expected, projected)
    check(row.difference, difference)
check(comparison.difference.sum(), actual - expected)

# Reject an unmatched report, but preserve quoted groups with no services.
for column, value in [("group", "X"), ("service", "unknown"), ("group", pd.NA)]:
    altered = quarter_reports.copy()
    altered.loc[altered.index[0], column] = value
    try:
        compare_groups(altered)
    except ValueError as exc:
        assert "group and service" in str(exc)
    else:
        raise AssertionError("An unpriced service was dropped")

only_a = quarter_reports.loc[quarter_reports.group.eq("A")]
subset = compare_groups(only_a)
assert subset.loc[subset.group.eq("B"), "observed"].tolist() == [0, 0]
assert subset.observed.sum() == len(only_a)

# With no reports for a service, its entire quoted cost is still in the forecast.
for visits, admissions in [(97, 0), (0, 7), (0, 0)]:
    keep = []
    if visits:
        keep.append("visit")
    if admissions:
        keep.append("admission")
    trial = quarter_reports.loc[quarter_reports.service.isin(keep)]
    groups = compare_groups(trial)
    totals = service_totals(groups)
    assert totals.observed.to_dict() == {"visit": visits, "admission": admissions}
    check(totals.loc["visit", "difference"], (visits - 92.4) * 68)
    check(totals.loc["admission", "difference"], (admissions - 6.6) * 1684)
    check(totals.difference.sum(), visits * 68 + admissions * 1684 - 17397.60)
    check(totals.difference.sum(), groups.difference.sum())

# A single benefit in a service row would misstate different quotes by group.
mixed = comparison.copy()
mixed.loc[0, "unit_cost"] = 69
try:
    service_totals(mixed)
except ValueError as exc:
    assert "one quoted benefit" in str(exc)
else:
    raise AssertionError("Different benefits were reported as a single quote")

# Even if only B reports services, A's expected visits still have a cost.
only_b = quarter_reports.loc[quarter_reports.group.eq("B")]
b_groups = compare_groups(only_b)
a_visit = b_groups.group.eq("A") & b_groups.service.eq("visit")
assert b_groups.loc[a_visit, "observed"].item() == 0
check(b_groups.loc[a_visit, "difference"].item(), -39.6 * 68)
for invalid in [pd.NA, np.nan, np.inf, -np.inf]:
    dtype = "Float64" if invalid is pd.NA else "float64"
    missing_cost = b_groups.astype({"unit_cost": dtype})
    missing_cost.loc[a_visit, "unit_cost"] = invalid
    try:
        service_totals(missing_cost)
    except ValueError as exc:
        assert "complete, finite unit costs" in str(exc)
    else:
        raise AssertionError("Invalid unit cost accepted for an unobserved service")


# Test which dates and amounts a snapshot can use at a given cut-off.
def expect_invalid_snapshot(reports, payments, date):
    try:
        snapshot(reports, payments, date)
    except ValueError:
        return
    raise AssertionError("Invalid snapshot accepted")


expect_invalid_snapshot(reports, payments, pd.NaT)
expect_invalid_snapshot(reports, payments, pd.Timestamp("2025-12-31"))
for field in ["service_date", "reported"]:
    undated = reports.copy()
    undated.loc[0, field] = pd.NaT
    expect_invalid_snapshot(undated, payments, cutoff)
for date in [pd.NaT, pd.Timestamp("2026-01-30")]:
    invalid_cash = payments.copy()
    invalid_cash.loc[0, "paid_on"] = date
    expect_invalid_snapshot(reports, invalid_cash, cutoff)

for amount in [pd.NA, np.inf, -1, 0.5]:
    invalid_cash = payments.astype({"cents": "Float64"})
    invalid_cash.loc[0, "cents"] = amount
    expect_invalid_snapshot(reports, invalid_cash, cutoff)

# Correct a service date while leaving its old January label in the file.
shifted = service_lines(
    "S", treated="2026-01-15", reported="2026-02-28",
    visits_a=1, visits_b=0, admits_a=0, admits_b=0,
)
shifted["service_date"] = pd.Timestamp("2026-02-15")
shifted_cash = transfer(shifted, "2026-02-28", 6800)
reclassified = snapshot(shifted, shifted_cash, cutoff)
assert reclassified.index.astype(str).tolist() == ["2026-02"]
assert reclassified.loc["2026-02", ["benefit", "paid"]].tolist() == [68, 68]

# The missing service date matters only once the report is available.
future = shifted.assign(reported=pd.Timestamp("2026-04-30"))
extended = pd.concat([reports, future], ignore_index=True)
extended.loc[extended.line_id.isin(future.line_id), "service_date"] = pd.NaT
pd.testing.assert_frame_equal(snapshot(extended, payments, cutoff), frozen)
expect_invalid_snapshot(extended, payments, pd.Timestamp("2026-04-30"))

# A single missing ID can otherwise pass a uniqueness check.
for missing in [None, "", "   "]:
    unnamed = reports.copy()
    unnamed.loc[0, "line_id"] = missing
    expect_invalid_snapshot(unnamed, payments.iloc[0:0], cutoff)
    for field in ["line_id", "payment_id"]:
        unnamed_cash = payments.copy()
        unnamed_cash.loc[0, field] = missing
        expect_invalid_snapshot(reports, unnamed_cash, cutoff)

for invalid in [pd.NA, np.nan, np.inf, -np.inf, -1, 0.5]:
    bad = reports.astype({"benefit": "Float64"})
    bad.loc[0, "benefit"] = invalid
    expect_invalid_snapshot(bad, payments.iloc[0:0], cutoff)
for invalid in [True, "6800"]:
    expect_invalid_snapshot(reports.assign(benefit=invalid), payments, cutoff)
expect_invalid_snapshot(reports.drop(columns="benefit"), payments, cutoff)


def expect_invalid_completion(fractions):
    try:
        estimate(fractions)
    except ValueError:
        return
    raise AssertionError("Invalid quarterly completion data accepted")


# At 100% March cash would be the whole cost, below approved benefits.
for invalid in [0, 1, pd.NA, np.nan, np.inf, -np.inf, -0.01, 1.01]:
    bad = completion.astype("Float64")
    bad.loc["2026-03"] = invalid
    expect_invalid_completion(bad)

# Missing, duplicated and displaced service months all change the quarter.
expect_invalid_completion(completion.iloc[:2])
expect_invalid_completion(completion.iloc[[0, 1, 1]])
expect_invalid_completion(completion.set_axis(service_months + 1))
expect_invalid_completion(pd.concat([completion, completion.iloc[:1]]))
expect_invalid_completion(completion.astype(bool))

# Alignment is by service month, regardless of the order of the fractions.
check(estimate(completion.iloc[::-1]).ultimate.sum(), 15597)
