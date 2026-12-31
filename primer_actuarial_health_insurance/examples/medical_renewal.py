# sync:begin medical-renewal
import math

import numpy as np
import pandas as pd

# Completed 2024 records. Exposure includes members who made no claims.
history = pd.DataFrame(
    [("A", 900, 180, 9), ("B", 300, 120, 12)],
    columns=["group", "member_months", "visit", "admission"],
)
print("Covered months and service counts in 2024")
print(history.to_string(index=False))

# Only visit frequency changes within each group. The use and fee changes
# apply once over the entire interval from 2024 to the 2026 renewal.
terms = pd.DataFrame(
    [("visit", 100, 20, 1.10), ("admission", 2100, 100, 1.00)],
    columns=["service", "allowed", "excess", "use_factor"],
)

# Reapply the fixed excess to each fee. Increasing the old benefit by
# 5% would also increase the excess and understate the new benefit.
terms["new_allowed"] = terms.allowed * 1.05
terms["old_benefit"] = 0.80 * (terms.allowed - terms.excess).clip(lower=0)
terms["new_benefit"] = 0.80 * (terms.new_allowed - terms.excess).clip(lower=0)

print("Fee, fixed excess and insurer benefit per service")
print(terms.to_string(index=False))

# A group supplies the same exposure denominator for both services.
# Summing these repeated member-months would count each person twice.
rates = history.melt(
    id_vars=["group", "member_months"],
    value_vars=["visit", "admission"],
    var_name="service",
    value_name="count",
).merge(terms, on="service", validate="many_to_one")

# Frequency is services per member-month. Multiplying by the benefit
# gives the historical cost in currency units per member-month.
rates["frequency"] = rates["count"] / rates.member_months
rates["cost_rate"] = rates.frequency * rates.old_benefit
rates["new_frequency"] = rates.frequency * rates.use_factor

print("Service frequency and historical benefit cost per member-month")
print(rates[["group", "service", "frequency", "cost_rate", "new_frequency"]])


def project(membership, service_rates=rates):
    if membership.group.isna().any() or not membership.group.is_unique:
        raise ValueError("Check group labels")

    counts = membership.get("members")
    if not isinstance(counts, pd.Series) or counts.dtype.kind not in "iuf":
        raise ValueError("Supply numeric membership counts")
    if counts.isna().any() or not np.isfinite(counts).all() or counts.lt(0).any():
        raise ValueError("Membership counts must be finite and non-negative")
    if not counts.gt(0).any():
        raise ValueError("At least one group must have members")

    # Each enrolled group needs a rate for every service, even at zero use.
    required = membership.merge(terms[["service"]], how="cross")
    rows = required.merge(
        service_rates, on=["group", "service"], how="left", validate="one_to_one"
    )
    required_rates = ["frequency", "new_frequency", "old_benefit", "new_benefit"]
    if rows[required_rates].isna().any().any():
        raise ValueError("Missing service rates for a renewal group")

    # One renewal month gives one member-month per person. Apply each
    # group's own historical frequency and benefit to the new membership.
    rows["mix_count"] = rows.members * rows.frequency
    rows["mix_cost"] = rows.mix_count * rows.old_benefit

    # First vary use at old prices, then reprice all projected services.
    # This order assigns the higher fee on extra visits to the fee step.
    rows["new_count"] = rows.members * rows.new_frequency
    rows["use_cost"] = rows.new_count * rows.old_benefit
    rows["new_cost"] = rows.new_count * rows.new_benefit
    return rows


# Edit renewal for a different quote. Keep the 60/40 trial independent.
trial_members = pd.DataFrame({"group": ["A", "B"], "members": [60, 40]})
renewal = trial_members.copy()

# Twelve months of cover per member recover the original group sizes.
original = history[["group"]].assign(members=history.member_months / 12)
base = project(renewal)
alternative = project(original)

print("Renewal month by group and service")
print(base[["group", "service", "mix_count", "mix_cost", "new_count", "new_cost"]])

# Compare the two memberships at identical renewal rates.
for label, rows in [("Renewal", base), ("Original mix at new fees and use", alternative)]:
    print(f"{label}: monthly service counts and insurer costs")
    print(rows.groupby("service")[["new_count", "new_cost"]].sum())

# Successive differences isolate the cost of each change. If the total
# membership changes too, the first step includes the effect of size.
steps = pd.Series({
    "2024 monthly average": (rates["count"] * rates.old_benefit).sum() / 12,
    "Change mix": base.mix_cost.sum(),
    "Change visit use": base.use_cost.sum(),
    "Change allowed fees": base.new_cost.sum(),
})
bridge = pd.DataFrame({"cost": steps, "increase": steps.diff()})

print("Monthly insurer cost and change from the preceding step")
print(bridge.to_string(na_rep="-"))

# Of every unit of premium, only 0.90 remains for claims and administration.
fixed = 6            # Currency units per member-month.
proportional = 0.10  # Share of premium income.


def quote(rows, membership):
    # Count members once, across groups, before adding fixed expense.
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
# Keep the initial rates for comparison when we add one visit to each group.
experience = pd.DataFrame.from_dict(
    {"own": (4, 20), "reference": (150, 1000)},
    orient="index",
    columns=["visits", "member_years"],
)
experience["before"] = experience.visits / experience.member_years


def blend(weight, comparable=True):
    if not comparable or not 0 <= weight <= 1:
        raise ValueError("Check visit definitions and the credibility weight")
    own_rate = experience.at["own", "before"]
    reference_rate = experience.at["reference", "before"]
    return weight * own_rate + (1 - weight) * reference_rate


for weight in [0, 0.25, 1]:
    print(f"Own weight {weight:.0%}: {blend(weight):.4f} visits per member-year")

# In the fixed trial, lower the visit excess to 10 before changing use.
trial = project(trial_members)
new_fee = terms.set_index("service").loc["visit", "new_allowed"]
generous_benefit = 0.80 * max(new_fee - 10, 0)
trial_visits = trial.loc[trial.service == "visit"].set_index("group")
same_use = trial_visits.new_count * generous_benefit

# Hold the new benefit fixed to isolate the cost of one extra visit in A.
extra_visit = trial_visits.new_count.copy()
extra_visit.loc["A"] += 1
higher_use = extra_visit * generous_benefit

design_change = (same_use - trial_visits.new_cost).sum()
use_change = (higher_use - same_use).sum()

print("Separate visit illustration: 60 members in A and 40 in B")
print(f"Benefit per visit with excess 10: {generous_benefit:.2f}")
print(f"Additional monthly cost at unchanged use: {design_change:.2f}")
print(f"Further cost for one extra visit in A: {use_change:.2f}")
print(f"Combined increase: {design_change + use_change:.2f}")
# sync:end medical-renewal

# Absolute tolerances allow binary rounding only. Do not round the quote.

def check(actual, expected):
    assert math.isclose(actual, expected, abs_tol=1e-9, rel_tol=0), (actual, expected)


# Scale the historical visit frequency, keeping non-users in the denominator.
per_hundred = 100 * rates.loc[rates.service.eq("visit")].set_index("group").frequency
relative_rate = per_hundred["B"] / per_hundred["A"]
print("Historical visits per 100 member-months")
print(per_hundred.to_string())
print(f"Group B to A visit frequency ratio: {relative_rate:g}")
check(per_hundred["B"], 100 * 10 / 25)
check(relative_rate, (10 / 25) / (15 / 75))

# The text's 60/40 illustration is independent of edits to the live quote.
mix_by_group = trial.groupby("group").mix_cost.sum()
extra_visits = (trial_visits.new_count - trial_visits.mix_count).sum()
change = terms.set_index("service")
admission_uplift = change.at["admission", "new_benefit"] - change.at["admission", "old_benefit"]
visit_uplift = generous_benefit - change.at["visit", "new_benefit"]
print("Monthly claims after the mix change alone, for 60 A and 40 B")
print(mix_by_group.to_string())
print(f"Extra visits from higher use: {extra_visits:.1f}")
print(f"Admission benefit increase from fees: {admission_uplift:.2f}")
print(f"Visit benefit increase from the lower excess: {visit_uplift:.2f}")
check(mix_by_group["A"], 60 * 28.80)
check(mix_by_group["B"], 40 * 89.60)
check(extra_visits, 0.10 * (12 + 16))
check(admission_uplift, 0.80 * 0.05 * 2100)
check(visit_uplift, 0.80 * (20 - 10))

# Compare growth against the original benefit, and the excess against the fee.
leverage = pd.DataFrame({
    "benefit_growth": change.new_benefit / change.old_benefit - 1,
    "excess_share": change.excess / change.allowed,
})
print("Benefit growth and fixed excess as a share of the original fee")
print(leverage.to_string(float_format=lambda x: f"{x:.4%}"))
# A fixed excess leaves the entire fee increase in the covered balance.
check(leverage.at["visit", "benefit_growth"], 5 / 80)
check(leverage.at["admission", "benefit_growth"], 105 / 2000)
check(leverage.at["visit", "excess_share"], 1 / 5)
check(leverage.at["admission", "excess_share"], 1 / 21)
assert leverage.loc["visit"].gt(leverage.loc["admission"]).all()


# Compare volumes before the change in use, on the two fixed memberships.
historical_volume = alternative.groupby("service").mix_count.sum()
trial_volume = trial.groupby("service").mix_count.sum()
print("Expected monthly services before changing use")
print(pd.DataFrame({"historical": historical_volume, "60 A, 40 B": trial_volume}))
check(historical_volume["visit"], history.visit.sum() / 12)
check(historical_volume["admission"], history.admission.sum() / 12)
check(trial_volume["visit"], 12 + 16)
check(trial_volume["admission"], 0.60 + 1.60)

# The 60/40 trial transfers exposure between groups without changing total size.
movement = trial_members.set_index("group").members - original.set_index("group").members
cost_rate = rates.groupby("group").cost_rate.sum()
mix_increase = movement["B"] * (cost_rate["B"] - cost_rate["A"])
print(f"Member-months transferred from A to B: {movement['B']:g}")
print(f"Extra monthly benefit cost from that transfer: {mix_increase:.2f}")
check(-movement["A"], movement["B"])
check(movement["B"], 75 - 60)
check(mix_increase, trial.mix_cost.sum() - alternative.mix_cost.sum())

# Reprice each transferred member-month at the new use and fee assumptions.
new_rate = (rates.new_frequency * rates.new_benefit).groupby(rates.group).sum()
new_mix_increase = movement["B"] * (new_rate["B"] - new_rate["A"])
print("Renewal benefit cost per member-month")
print(new_rate.to_string(float_format=lambda x: f"{x:.2f}"))
print(f"Extra monthly cost of the same transfer at renewal: {new_mix_increase:.2f}")
check(new_rate["A"], (180 * 1.10 * 68 + 9 * 1684) / 900)
check(new_rate["B"], (120 * 1.10 * 68 + 12 * 1684) / 300)
check(new_mix_increase, trial.new_cost.sum() - alternative.new_cost.sum())
assert new_mix_increase > mix_increase


# Attribute each monthly increase twice. The second change takes the interaction.
def attribute(rows):
    mixed = rows.mix_cost.sum()
    final = rows.new_cost.sum()
    mix_change = mixed - alternative.mix_cost.sum()

    # Each intermediate cost changes one assumption while holding the
    # other fixed. Either order must produce the same final cost.
    use_first = rows.use_cost.sum()
    fees_first = (rows.mix_count * rows.new_benefit).sum()
    extra_use = ((rows.new_count - rows.mix_count) * rows.new_benefit).sum()
    check(fees_first + extra_use, final)

    return pd.DataFrame.from_dict({
        "Use first": {
            "mix": mix_change, "use": use_first - mixed, "fees": final - use_first,
        },
        "Fees first": {
            "mix": mix_change, "use": extra_use, "fees": fees_first - mixed,
        },
    }, orient="index")


increases = attribute(trial)
print("Monthly increases by attribution order")
print(increases.assign(largest=increases.idxmax(axis=1)).to_string(
    float_format=lambda x: f"{x:.2f}"
))
check(increases.at["Fees first", "fees"], 28 * 4 + 2.2 * 84)
check(increases.at["Fees first", "use"], 2.8 * 68)
check(increases.at["Use first", "use"], 2.8 * 64)
check(increases.at["Use first", "fees"], 30.8 * 4 + 2.2 * 84)
for increase in increases.sum(axis=1):
    check(4400 + increase, 5799.20)
assert increases.idxmax(axis=1).eq("mix").all()

# Without a transfer, fees dominate both orders.
unchanged_mix = attribute(alternative)
check(unchanged_mix.at["Fees first", "use"], 2.5 * 68)
assert unchanged_mix.idxmax(axis=1).eq("fees").all()


# Rebuild the old cost and mix step from annual group totals and exposure.
annual_a = 180 * 64 + 9 * 1600
annual_b = 120 * 64 + 12 * 1600
check(steps["2024 monthly average"], (annual_a + annual_b) / 12)

# Scale annual service counts directly, allowing an omitted group to have no members.
by_group = renewal.set_index("group").members
a = by_group.get("A", 0)
b = by_group.get("B", 0)
visits_before_trend = (180 * a / 75 + 120 * b / 25) / 12
visits = visits_before_trend * 1.10
admissions = (9 * a / 75 + 12 * b / 25) / 12
monthly_claims = visits * 68 + admissions * 1684
check(steps["Change mix"], a * annual_a / 900 + b * annual_b / 300)
check(steps["Change visit use"], visits * 64 + admissions * 1600)
check(steps["Change allowed fees"], monthly_claims)
counts = base.groupby("service").new_count.sum()
check(counts["visit"], visits)
check(counts["admission"], admissions)
check(quarter, 3 * (visits * 68 + admissions * 1684))

# Unchanged inputs must reproduce 2024. Reprice the original mix separately.
check(alternative.mix_cost.sum(), 4400)
check(alternative.new_cost.sum(), (300 * 1.10 * 68 + 21 * 1684) / 12)
for scenario, lives, monthly in [("renewal", a + b, monthly_claims), ("original_mix", 100, 4817)]:
    amount = quotes.loc[scenario, "premium"] * lives
    check(amount - 0.10 * amount - 6 * lives, monthly)
check(quotes.loc["renewal", "per_member"], monthly_claims / (a + b))
check(quotes.loc["original_mix", "per_member"], 48.17)

# Wrong shortcut: adding 10% of cost ignores the expense on the addition itself.
required = quotes.per_member + fixed
wrong_premium = required * (1 + proportional)
retained = wrong_premium * (1 - proportional)
assert wrong_premium.lt(quotes.premium).all()
assert retained.lt(required).all()
for scenario in quotes.index:
    check(required[scenario] - retained[scenario], required[scenario] * proportional**2)
print("Adding 10% of cost leaves both quotes short after the premium expense.")

# The group order is immaterial. A group with no members may be omitted.
reversed_groups = trial_members.iloc[::-1]
check(quote(project(reversed_groups), reversed_groups)["monthly_claims"], 5799.20)
changed = pd.DataFrame({"group": ["B", "A"], "members": [50, 40]})
check(quote(project(changed), changed)["monthly_claims"], 40 * 31.80 + 50 * 97.28)
only_a = pd.DataFrame({"group": ["A"], "members": [90]})
check(quote(project(only_a), only_a)["premium"], 42)
only_b = pd.DataFrame({"group": ["B"], "members": [90]})
zero_a = pd.DataFrame({"group": ["A", "B"], "members": [0, 90]})
for membership in [only_b, zero_a]:
    b_quote = quote(project(membership), membership)
    check(b_quote["monthly_claims"], 90 * 97.28)
    check(b_quote["premium"], (97.28 + 6) / 0.90)
    check(use_change, 76)  # The separate exercise still adds one visit in A.


def expect_rejection(membership, service_rates=rates):
    try:
        project(membership, service_rates)
    except ValueError:
        return
    raise AssertionError("Invalid renewal inputs accepted")


expect_rejection(pd.DataFrame({"group": ["A", "C"], "members": [90, 10]}))
expect_rejection(pd.DataFrame({"group": ["A", "A"], "members": [90, 10]}))
expect_rejection(pd.DataFrame({"group": ["A", "B"], "members": [90, -10]}))
for invalid in [np.inf, -np.inf, np.nan, pd.NA, True, False, "40"]:
    expect_rejection(only_b.assign(members=invalid))
expect_rejection(zero_a.assign(members=0))
expect_rejection(zero_a.assign(members=pd.Series([pd.NA, 90], dtype="Int64")))
expect_rejection(trial_members, rates.query("group != 'A' or service != 'visit'"))
print("Reversed groups and A only checked. Invalid membership and missing rates rejected.")

# Recount the same experience with one more visit and unchanged exposure.
experience["after"] = (experience.visits + 1) / experience.member_years
experience["increase"] = experience.after - experience.before
print("Effect of one extra visit on visits per member-year")
print(experience.to_string())
check(experience.at["own", "before"], blend(1))
check(experience.at["reference", "before"], blend(0))
check(experience.at["own", "increase"], 1 / 20)
check(experience.at["reference", "increase"], 1 / 1000)
assert experience.at["own", "increase"] > experience.at["reference", "increase"]


# The limiting weights reproduce the reference and own rates.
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
check(trial.new_cost.sum(), 5799.20)
check(quote(trial, trial_members)["per_member"], 57.992)
check(3 * trial.new_cost.sum(), 17397.60)
