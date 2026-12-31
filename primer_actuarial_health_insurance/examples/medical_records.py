# sync:begin medical-records
from itertools import cycle

import pandas as pd

# Year -1 is 2024. Cover includes the start and excludes the end.
groups = pd.DataFrame(
    [("A", 75, 65, 15, 9), ("B", 25, 22, 10, 12)],
    columns=["group", "members", "users", "visits_per_month", "admission_months"],
)
terms = pd.DataFrame(
    [("visit", 100, 20), ("admission", 2100, 100)],
    columns=["service", "allowed", "excess"],
)
months = pd.date_range("2024-01-01", periods=12, freq="MS")

# Cycle only through users. This allocation is stipulated, not estimated.
roster, events = [], []
for group in groups.itertuples():
    ids = [f"{group.group}{i:03d}" for i in range(1, group.members + 1)]
    roster.extend((member, group.group) for member in ids)
    users = cycle(ids[:group.users])

    for month in months:
        services = ["visit"] * group.visits_per_month
        if month.month <= group.admission_months:
            services.append("admission")
        for service in services:
            events.append((next(users), month + pd.Timedelta(days=14), service))

enrolment = pd.DataFrame(roster, columns=["member", "group"])
enrolment["policy"] = "P" + (enrolment.index + 1).astype(str)
enrolment["start"] = months.min()
enrolment["end"] = months.max() + pd.offsets.MonthBegin()
lines = pd.DataFrame(events, columns=["member", "service_date", "service"])
number = (lines.index + 1).astype(str)
lines["line_id"] = lines.service.map({"visit": "V", "admission": "A"}) + number
lines["report_id"] = "R" + number
lines["reported"] = lines.service_date + pd.offsets.MonthEnd()

# Intersect each cover interval with each month. Both end dates are exclusive.
def covered_months(roster):
    calendar = pd.DataFrame({"month": months, "next_month": months + pd.offsets.MonthBegin()})
    assert roster[["start", "end"]].notna().all().all()
    assert (roster.start < roster.end).all()
    exposure = roster.merge(calendar, how="cross")
    start = exposure[["start", "month"]].max(axis=1)
    end = exposure[["end", "next_month"]].min(axis=1)
    days = (end - start).dt.days.clip(lower=0)
    exposure["months"] = days / (exposure.next_month - exposure.month).dt.days
    return exposure.groupby("member").months.sum()


# Check cover on the service date and apply the excess to each line.
claims = lines.merge(enrolment, how="left", validate="many_to_one")
claims = claims.merge(terms, how="left", validate="many_to_one")
assert claims.notna().all().all()
assert ((claims.start <= claims.service_date) & (claims.service_date < claims.end)).all()


def benefit(allowed, excess):
    return (allowed - excess).clip(lower=0) * 0.80


claims["insurer"] = benefit(claims.allowed, claims.excess)
claims["member_share"] = claims.allowed - claims.insurer

# Aggregate first so a person with several services contributes exposure once.
cost = claims.groupby("member")[["insurer", "member_share"]].sum()


def member_costs(roster):
    exposure = covered_months(roster)
    joined = roster.set_index("member").join(exposure).join(cost)
    return joined.fillna({"insurer": 0, "member_share": 0})


def by_group(members):
    annual = members.groupby("group")[["months", "insurer", "member_share"]].sum()
    annual["per_member_month"] = annual.insurer / annual.months
    return annual


members = member_costs(enrolment)
non_users = members.index.difference(cost.index)
annual = by_group(members)
average = annual.insurer.sum() / annual.months.sum()

print("Member-months and annual costs in currency units")
print(annual.to_string())
print("Members without services:", ", ".join(non_users))
print(f"Total insurer benefit: {annual.insurer.sum():,.2f}")
print(f"Insurer cost per member-month: {average:.2f}")

# What disappears if we start with people in the service file?
users = members.loc[members.index.isin(cost.index)]
users_only_rate = users.insurer.sum() / users.months.sum()
print(f"Users only: {len(users)} people, {users.months.sum():g} member-months")
print(f"Apparent cost per member-month: {users_only_rate:.2f}")
print(f"Restore all covered members: {average:.2f} per member-month")
print(f"Member share: {annual.member_share.sum():,.2f}")
print(f"Allowed charges: {claims.allowed.sum():,.2f}")
# sync:end medical-records

# Reconcile the closed year independently of the member allocation.
assert enrolment.member.is_unique and enrolment.policy.is_unique
assert lines.line_id.is_unique and lines.report_id.is_unique
assert len(members) == 100 and members.months.eq(12).all()
reserved = [f"A{i:03d}" for i in range(66, 76)] + ["B023", "B024", "B025"]
assert list(non_users) == reserved
assert annual.months.to_dict() == {"A": 900, "B": 300}
assert claims.groupby(["group", "service"]).size().to_dict() == {
    ("A", "visit"): 180, ("A", "admission"): 9,
    ("B", "visit"): 120, ("B", "admission"): 12,
}
assert benefit(pd.Series([15, 20, 100, 2100]), pd.Series([20, 20, 20, 100])).tolist() == [
    0, 0, 64, 1600
]
assert annual.insurer.to_dict() == {"A": 180 * 64 + 9 * 1600, "B": 120 * 64 + 12 * 1600}
assert annual.member_share.to_dict() == {"A": 180 * 36 + 9 * 500, "B": 120 * 36 + 12 * 500}
assert annual.per_member_month.to_dict() == {"A": 28.8, "B": 89.6}
assert annual.insurer.sum() == 9 * 4800 + 3 * 3200 == 52800
assert annual.insurer.sum() + annual.member_share.sum() == 300 * 100 + 21 * 2100
assert average == 44

# Count service lines before splitting benefits into payment instalments.
service_month = claims.service_date.dt.to_period("M")
monthly = claims.groupby([service_month, "service"]).size().unstack(fill_value=0)
monthly["benefits"] = claims.groupby(service_month).insurer.sum()
print("January 2024 services and insurer benefits in currency units")
print(monthly.loc[["2024-01"]].to_string())
assert monthly.loc["2024-01", "visit"] == 15 + 10
assert monthly.loc["2024-01", "admission"] == 1 + 1
assert monthly.loc["2024-01", "benefits"] == 4800
# Group A has no October admission. Cross-check all months at the two unit costs.
assert monthly.loc["2024-10", "admission"] == 1
assert monthly.benefits.eq(monthly.visit * 64 + monthly.admission * 1600).all()

# The benefit is owed once, even though cash arrives in three instalments.
# These percentages give exact minor units for each of the two benefits.
parts = pd.DataFrame({"lag": [0, 1, 2], "percent": [80, 15, 5]})
payments = claims[["line_id", "reported", "insurer"]].merge(parts, how="cross")
payments["payment_id"] = payments.index + 1
payments["paid_on"] = [
    date + pd.offsets.MonthEnd(lag)
    for date, lag in zip(payments.reported, payments.lag)
]
payments["cents"] = (payments.insurer * payments.percent).astype(int)


def cash_by_line(cutoff):
    visible = payments.query("reported <= @cutoff and paid_on <= @cutoff")
    return visible.groupby("line_id").cents.sum()


assert payments.payment_id.is_unique
closed = cash_by_line(pd.Timestamp("2025-02-28"))
assert closed.eq(100 * claims.set_index("line_id").insurer).all()
assert cash_by_line(pd.Timestamp("2024-01-31")).sum() == 4800 * 80

# Compare one visit before and after the allowed fee changes.
visit = terms.set_index("service").loc["visit"]
bills = pd.DataFrame({"allowed": [visit.allowed, visit.allowed * 1.05]})
bills["write_off"] = 150 - bills.allowed
bills["balance"] = bills.allowed - visit.excess
bills["benefit"] = benefit(bills.allowed, visit.excess)
bills["member"] = bills.allowed - bills.benefit
print("Clinic bill of 150, historical and revised terms")
print(bills.to_string(index=False))
original, revised = bills.benefit
growth = revised / original - 1
shortcut = original * 1.05
print(f"Benefit growth: {growth:.2%}. Incorrect direct uplift: {shortcut:.2f}")
assert bills.member.tolist() == [36, 37] and bills.write_off.tolist() == [50, 45]
assert 150 - original == 86 and (150 - original) - 36 == 50
assert revised - original == 4 and growth == 1 / 16 and shortcut == 67.20

# Reconcile the member's admission bill with the independent insurer calculation.
admission = terms.set_index("service").loc["admission"]
shareable = max(admission.allowed - admission.excess, 0)
member_coinsurance = 0.20 * shareable
member_total = admission.excess + member_coinsurance
print(f"Admission after excess: {shareable:,.2f}. Member coinsurance: {member_coinsurance:,.2f}")
print(f"Total payable by the member: {member_total:,.2f}")
admission_benefits = claims.loc[claims.service.eq("admission"), "insurer"]
assert len(admission_benefits) == 21
assert admission_benefits.eq(admission.allowed - member_total).all()
assert (shareable, member_coinsurance, member_total) == (2000, 400, 500)

service_totals = claims.groupby("service").insurer.sum()
print("Annual benefits from the historical service ledger")
print(service_totals.to_string())
assert service_totals.to_dict() == {"visit": 300 * 64, "admission": 21 * 1600}
assert service_totals.sum() == annual.insurer.sum()


# Alternative policy. Track running amounts separately in each policy year.
def annual_shares(years):
    deductible_left, limit_left = 100, 110
    previous_year = None
    rows = []
    for year in years:
        if year != previous_year:
            deductible_left, limit_left = 100, 110
        deductible = min(80, deductible_left)
        balance = 80 - deductible
        shared = min(balance, (limit_left - deductible) / 0.20)
        coinsurance = shared * 0.20
        insurer_shared = 0.80 * shared
        fully_covered = balance - shared
        insurer = insurer_shared + fully_covered
        deductible_left -= deductible
        limit_left -= deductible + coinsurance
        rows.append((
            year, deductible, coinsurance, shared, insurer_shared,
            fully_covered, insurer, 110 - limit_left,
        ))
        previous_year = year
    return pd.DataFrame(rows, columns=[
        "year", "deductible", "coinsurance", "shared", "insurer_shared",
        "fully_covered", "insurer", "member_to_date",
    ])


same_year = annual_shares([2024, 2024])
reset = annual_shares([2024, 2025])
print("Two visits of 80, first in one year and then across a reset")
print(same_year.to_string(index=False))
print(reset.to_string(index=False))
assert same_year.insurer.tolist() == [0, 160 - 110]
assert same_year.member_to_date.tolist() == [80, 110]
assert same_year.deductible.tolist() == [80, 20]
assert same_year.coinsurance.tolist() == [0, 10]
assert reset.insurer.sum() == 0 and reset.member_to_date.tolist() == [80, 80]
# Once the deductible is met, only 10 of the member's spending limit remains.
second = same_year.iloc[1]
assert second.shared == (110 - 100) / 0.20
assert second.insurer_shared == second.shared - second.coinsurance == 40
assert second.fully_covered == 80 - second.deductible - second.shared == 10
assert (same_year.deductible + same_year.coinsurance + same_year.insurer).eq(80).all()
assert reset.shared.eq(0).all() and reset.fully_covered.eq(0).all()

# Add the two visits without counting the running member totals twice.
same_total = (same_year.deductible + same_year.coinsurance + same_year.insurer).sum()
reset_member = (reset.deductible + reset.coinsurance).sum()
print(f"Two visits: {same_total:.2f} allowed, {reset_member:.2f} paid by the member after reset")
assert same_total == 2 * 80
assert reset_member == same_total - reset.insurer.sum()

# The figure divides both services by the full exposure of each group.
service_cost = claims.groupby(["group", "service"]).insurer.sum().unstack()
rates = service_cost.div(annual.months, axis="index")
print("Insurer cost per member-month by service")
print(rates.to_string())
assert rates.visit.to_dict() == {"A": 180 * 64 / 900, "B": 120 * 64 / 300}
assert rates.admission.to_dict() == {"A": 9 * 1600 / 900, "B": 12 * 1600 / 300}
assert rates.sum(axis=1).eq(annual.per_member_month).all()

# Count services from the ledger and people from the roster.
counts = claims.groupby("service").size()
print("Annual services across both groups")
print(counts.to_string())
print(f"Members with no services: {len(non_users)}")
assert len(non_users) == len(members) - len(users) == 13
assert counts.to_dict() == {"visit": 12 * (15 + 10), "admission": 9 + 12}
assert counts["visit"] * 64 == service_totals["visit"]
assert counts["admission"] * 1600 == service_totals["admission"]

# A group's share of months can differ from its share of benefits.
b_months = annual.at["B", "months"] / annual.months.sum()
b_benefits = annual.at["B", "insurer"] / annual.insurer.sum()
relative_months = annual.at["A", "months"] / annual.at["B", "months"]
gap = rates.loc["B"] - rates.loc["A"]
print(f"B share of months: {b_months:.2%}. B share of benefits: {b_benefits:.2%}")
print(f"A months divided by B months: {relative_months:g}")
print("Additional cost per member-month in B by service")
print(gap.to_string())
assert b_months == 25 / (75 + 25) and relative_months == (1 - b_months) / b_months
assert b_benefits > 0.5 and annual.at["B", "insurer"] > annual.at["A", "insurer"]
assert gap["admission"] > gap["visit"] > 0

# Rebuild the denominator after changing a non-user's start date.
late = enrolment.copy()
late.loc[late.member == "A066", "start"] = pd.Timestamp("2024-01-16")
assert not claims.member.eq("A066").any()
late_members = member_costs(late)
late_annual = by_group(late_members)
late_months = late_annual.months.sum()
late_average = late_annual.insurer.sum() / late_months
print("A066 joins on 16 January. Revised group experience")
print(late_annual.to_string())
print(f"Revised portfolio member-months: {late_months:.6f}")
print(f"Revised insurer cost per member-month: {late_average:.6f}")

# Reconcile the portfolio loss with the days excluded from A066's cover.
lost_months = annual.months.sum() - late_months
original_start = enrolment.loc[enrolment.member == "A066", "start"].item()
new_start = late.loc[late.member == "A066", "start"].item()
excluded_days = (new_start - original_start).days
january_days = original_start.days_in_month
print(f"Lost exposure: {excluded_days}/{january_days} of a member-month")
assert abs(lost_months - excluded_days / january_days) < 1e-10

# Independently count 16 days of January and 11 full months.
assert abs(late_members.loc["A066", "months"] - (11 + 16 / 31)) < 1e-10
assert abs(late_annual.loc["A", "months"] - (900 - 15 / 31)) < 1e-10
assert abs(late_months - (1200 - 15 / 31)) < 1e-10
assert late_annual.loc["B"].equals(annual.loc["B"])
assert late_annual.insurer.equals(annual.insurer)
assert abs(late_annual.loc["A", "per_member_month"] - 25920 / (900 - 15 / 31)) < 1e-8
assert abs(late_average - 52800 / (1200 - 15 / 31)) < 1e-8

first = payments.loc[payments.line_id == "V1"].copy()
first["outstanding_cents"] = 100 * original - first.cents.cumsum()
print("First visit instalments and outstanding benefit in minor units")
print(first[["payment_id", "paid_on", "cents", "outstanding_cents"]].to_string(index=False))
assert first.payment_id.tolist() == [1, 2, 3]
assert first.paid_on.dt.strftime("%Y-%m-%d").tolist() == [
    "2024-01-31", "2024-02-29", "2024-03-31"
]
assert first.cents.tolist() == [5120, 960, 320]
assert first.outstanding_cents.tolist() == [1280, 320, 0]

# The 13 omitted members each have 12 months and zero benefits.
assert len(users) == 65 + 22 and users.months.sum() == 1200 - 13 * 12
assert users.insurer.sum() == annual.insurer.sum()
assert abs(users_only_rate - 52800 / 1044) < 1e-10
assert users_only_rate > average
assert annual.member_share.sum() == 300 * 36 + 21 * 500 == 21300
assert claims.allowed.sum() == 52800 + 21300 == 74100
