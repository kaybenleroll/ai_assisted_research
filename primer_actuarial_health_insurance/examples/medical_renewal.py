# sync:begin medical-renewal
import math

import pandas as pd

# Completed 2024 records. Exposure includes members who made no claims.
history = pd.DataFrame(
    [("A", 900, 180, 9), ("B", 300, 120, 12)],
    columns=["group", "member_months", "visit", "admission"],
)
print("Covered months and service counts in 2024")
print(history.to_string(index=False))

# These changes apply once over the whole interval to the 2026 renewal.
terms = pd.DataFrame(
    [("visit", 100, 20, 1.10), ("admission", 2100, 100, 1.00)],
    columns=["service", "allowed", "excess", "use_factor"],
)
terms["new_allowed"] = terms.allowed * 1.05
for charge, benefit in [("allowed", "old_benefit"), ("new_allowed", "new_benefit")]:
    balance = (terms[charge] - terms.excess).clip(lower=0)
    terms[benefit] = 0.80 * balance

print("Fee, fixed excess and insurer benefit per service")
print(terms.to_string(index=False))

# Put each service on its own row. Never add exposure across these rows.
rates = history.melt(
    id_vars=["group", "member_months"], var_name="service", value_name="count"
).merge(terms, on="service", validate="many_to_one")
rates["frequency"] = rates["count"] / rates.member_months
rates["cost_rate"] = rates.frequency * rates.old_benefit
rates["new_frequency"] = rates.frequency * rates.use_factor
print("Service frequency and historical benefit cost per member-month")
print(rates[["group", "service", "frequency", "cost_rate", "new_frequency"]])

# First vary membership alone. Next change use, then apply the revised fees.

def project(membership, service_rates=rates):
    if (
        membership.group.isna().any()
        or not membership.group.is_unique
        or not membership.members.ge(0).all()
        or membership.members.sum() <= 0
    ):
        raise ValueError("Check group labels and membership counts")

    # Each enrolled group needs a rate for every service, even at zero use.
    required = membership.merge(terms[["service"]], how="cross")
    rows = required.merge(
        service_rates, on=["group", "service"], how="left", validate="one_to_one"
    )
    required_rates = ["frequency", "new_frequency", "old_benefit", "new_benefit"]
    if rows[required_rates].isna().any().any():
        raise ValueError("Missing service rates for a renewal group")

    rows["mix_count"] = rows.members * rows.frequency
    rows["mix_cost"] = rows.mix_count * rows.old_benefit
    rows["new_count"] = rows.members * rows.new_frequency
    rows["use_cost"] = rows.new_count * rows.old_benefit
    rows["new_cost"] = rows.new_count * rows.new_benefit
    return rows


renewal = pd.DataFrame({"group": ["A", "B"], "members": [60, 40]})
original = history[["group"]].copy()
original["members"] = history.member_months / 12
base = project(renewal)
alternative = project(original)

print("Renewal month by group and service")
print(base[["group", "service", "mix_count", "mix_cost", "new_count", "new_cost"]])
for label, rows in [("Renewal", base), ("Original mix at new fees and use", alternative)]:
    print(f"{label}: monthly service counts and insurer costs")
    print(rows.groupby("service")[["new_count", "new_cost"]].sum())

steps = pd.Series({
    "2024 monthly average": (rates["count"] * rates.old_benefit).sum() / 12,
    "Change mix": base.mix_cost.sum(),
    "Change visit use": base.use_cost.sum(),
    "Change allowed fees": base.new_cost.sum(),
})
print("Monthly insurer cost and change from the preceding step")
bridge = pd.DataFrame({"cost": steps, "increase": steps.diff()})
print(bridge.to_string(na_rep="-"))

# Of every unit of premium, only 0.90 remains for claims and administration.
fixed, proportional = 6, 0.10


def quote(rows, membership):
    claims = rows.new_cost.sum()
    per_member = claims / membership.members.sum()
    premium = (per_member + fixed) / (1 - proportional)
    return {"monthly_claims": claims, "per_member": per_member, "premium": premium}


quotes = pd.DataFrame({
    "renewal": quote(base, renewal),
    "original_mix": quote(alternative, original),
}).T
quarter = 3 * quotes.loc["renewal", "monthly_claims"]
print("Monthly claims, claims per member and premium per member")
print(quotes.to_string(float_format=lambda x: f"{x:,.6f}"))
print(f"Expected first-quarter benefits at renewal: {quarter:,.2f}")

# Separate example in member-years. Both groups must count comparable visits.
def blend(weight, comparable=True):
    if not comparable or not 0 <= weight <= 1:
        raise ValueError("Check visit definitions and the credibility weight")
    return weight * (4 / 20) + (1 - weight) * (150 / 1000)


for weight in [0, 0.25, 1]:
    print(f"Own weight {weight:.0%}: {blend(weight):.4f} visits per member-year")

# Separate illustration. Reprice the visits first, then add one visit in A.
new_fee = terms.set_index("service").loc["visit", "new_allowed"]
generous_benefit = 0.80 * max(new_fee - 10, 0)
trial_visits = base.loc[base.service == "visit"].set_index("group")
same_use = trial_visits.new_count * generous_benefit
extra_visit = trial_visits.new_count.copy()
extra_visit.loc["A"] += 1
higher_use = extra_visit * generous_benefit
design_change = (same_use - trial_visits.new_cost).sum()
use_change = (higher_use - same_use).sum()
print(f"Benefit per visit with excess 10: {generous_benefit:.2f}")
print(f"Additional monthly cost at unchanged use: {design_change:.2f}")
print(f"Further cost for one extra visit in A: {use_change:.2f}")
print(f"Combined increase: {design_change + use_change:.2f}")
# sync:end medical-renewal

# Absolute tolerances allow binary rounding only. Do not round the quote.

def check(actual, expected):
    assert math.isclose(actual, expected, abs_tol=1e-9, rel_tol=0), (actual, expected)


# Rebuild the old cost and mix step from annual group totals and exposure.
annual_a = 180 * 64 + 9 * 1600
annual_b = 120 * 64 + 12 * 1600
check(steps["2024 monthly average"], (annual_a + annual_b) / 12)
check(steps["Change mix"], 60 * annual_a / 900 + 40 * annual_b / 300)
check(steps["Change visit use"], 5312 + 2.8 * 64)
check(steps["Change allowed fees"], 5491.2 + 30.8 * 4 + 2.2 * 84)

# Scale the annual service counts directly to the new group sizes.
visits = (180 * 60 / 75 + 120 * 40 / 25) * 1.10 / 12
admissions = (9 * 60 / 75 + 12 * 40 / 25) / 12
counts = base.groupby("service").new_count.sum()
check(counts["visit"], visits)
check(counts["admission"], admissions)
check(quarter, 3 * (visits * 68 + admissions * 1684))

# Unchanged inputs must reproduce 2024. Reprice the original mix separately.
check(alternative.mix_cost.sum(), 4400)
check(alternative.new_cost.sum(), (300 * 1.10 * 68 + 21 * 1684) / 12)
for scenario, monthly in [("renewal", 5799.20), ("original_mix", 4817)]:
    amount = quotes.loc[scenario, "premium"] * 100
    check(amount - 0.10 * amount - 600, monthly)
check(quotes.loc["renewal", "per_member"], 57.992)
check(quotes.loc["original_mix", "per_member"], 48.17)

# The group order is immaterial. A group with no members may be omitted.
reversed_groups = renewal.iloc[::-1]
check(quote(project(reversed_groups), reversed_groups)["monthly_claims"], 5799.20)
changed = pd.DataFrame({"group": ["B", "A"], "members": [50, 40]})
check(quote(project(changed), changed)["monthly_claims"], 40 * 31.80 + 50 * 97.28)
only_a = pd.DataFrame({"group": ["A"], "members": [90]})
check(quote(project(only_a), only_a)["premium"], 42)


def expect_rejection(membership, service_rates=rates):
    try:
        project(membership, service_rates)
    except ValueError:
        return
    raise AssertionError("Invalid renewal inputs accepted")


expect_rejection(pd.DataFrame({"group": ["A", "C"], "members": [90, 10]}))
expect_rejection(pd.DataFrame({"group": ["A", "A"], "members": [90, 10]}))
expect_rejection(pd.DataFrame({"group": ["A", "B"], "members": [90, -10]}))
expect_rejection(renewal, rates.query("group != 'A' or service != 'visit'"))
print("Reversed groups and A only checked. Invalid membership and missing rates rejected.")

check(blend(0), 0.15)
check(blend(0.25), 0.15 + (0.20 - 0.15) / 4)
check(blend(1), 0.20)
try:
    blend(0.25, comparable=False)  # Reference includes excluded telephone visits.
except ValueError:
    print("Incompatible reference rejected")
else:
    raise AssertionError("Incompatible visit definitions must prevent blending")

# Rebuild the alternative from the original group counts and member share.
check(generous_benefit, 105 - (10 + 0.20 * 95))
check(design_change, (13.2 + 17.6) * (76 - 68))
check(use_change, 76)
check(extra_visit.loc["A"], 14.2)
check(extra_visit.loc["B"], 17.6)
check(design_change + use_change, 31.8 * 76 - 30.8 * 68)
check(quarter, 17397.60)
