# sync:begin policy-records
"""Follow individual synthetic policies into dated claims experience."""
import pandas as pd

# Dates use an inclusive start and an exclusive coverage end.
policies = pd.DataFrame({
    "policy_id": ["P1", "P2", "P3"],
    "start": pd.to_datetime(["2024-01-01"] * 3),
    "end": pd.to_datetime(["2025-01-01", "2024-07-01", "2025-01-01"]),
    "premium": [366, 182, 366],
})

claims = pd.DataFrame({
    "claim_id": ["C1", "C2", "C3"],
    "policy_id": ["P1", "P1", "P2"],
    "occurred": pd.to_datetime(["2024-03-01", "2024-12-20", "2024-05-01"]),
    "reported": pd.to_datetime(["2024-03-05", "2025-01-10", "2024-05-04"]),
})

# Payments are incremental; case estimates replace earlier snapshots.
movements = pd.DataFrame({
    "claim_id": ["C1", "C1", "C2", "C3"],
    "date": pd.to_datetime(["2024-03-05", "2024-06-01", "2025-01-10", "2024-05-04"]),
    "payment": [0, 100, 0, 0],
    "case": [200, 150, 300, 100],
})

# Check links and dates before aggregating, including the no-claim policy.
unique_policy_ids = policies.policy_id.is_unique
unique_claim_ids = claims.claim_id.is_unique
assert unique_policy_ids and unique_claim_ids
linked = claims.merge(policies, on="policy_id", how="left", validate="many_to_one")
assert linked.start.notna().all()
assert ((linked.occurred >= linked.start) & (linked.occurred < linked.end)).all()
reports_follow_occurrence = (linked.reported >= linked.occurred).all()
assert reports_follow_occurrence
movements_have_claims = movements.claim_id.isin(claims.claim_id).all()
assert movements_have_claims
report_dates = movements.claim_id.map(claims.set_index("claim_id").reported)
assert (movements.date >= report_dates).all()

policies["exposure"] = (policies.end - policies.start).dt.days / 366
print("Policies and earned exposure:\n", policies.to_string(index=False))
print("Claims:\n", claims.to_string(index=False))
print("Movements:\n", movements.to_string(index=False))


def claim_snapshot(valuation):
    known = claims.loc[claims.reported <= valuation, ["claim_id", "policy_id"]]
    history = movements.loc[movements.date <= valuation].merge(known, on="claim_id")
    paid = history.groupby("claim_id")["payment"].sum()
    case = history.sort_values("date").groupby("claim_id")["case"].last()
    return {"claims": len(known), "incurred": (paid + case).sum()}


december = claim_snapshot(pd.Timestamp("2024-12-31"))
february = claim_snapshot(pd.Timestamp("2025-02-01"))
print("December snapshot (£):", december)
print("February snapshot (£):", february)

# Use the December reports for both rates, including P3 in earned exposure.
exposure = policies.exposure.sum()
print("Earned policy-years:", exposure)
frequency = december["claims"] / exposure
severity = december["incurred"] / december["claims"]
print("December claims per policy-year:", frequency)
print("December incurred per claim (£):", severity)

# Hand targets for the original fixture.
assert abs(exposure - (2 + 182 / 366)) < 1e-12
assert december == {"claims": 2, "incurred": 350}
assert february == {"claims": 3, "incurred": 650}
assert severity == 175
# sync:end policy-records
# sync:begin policy-portfolio
# Construct the same varied synthetic book in both languages. These simple
# arithmetic rules are teaching assumptions, not calibrated distributions.
ids = pd.Series(range(1, 301))
large_policies = pd.DataFrame({
    "policy_id": ids.map(lambda n: f"P{n:03d}"),
    "start": pd.Timestamp("2024-01-01") + pd.to_timedelta(ids % 60, unit="D"),
    "duration": 180 + ids % 181,
    "premium": 200 + (ids % 9) * 35,
    "deductible": 100 + (ids % 4) * 100,
    "limit": 10000 + (ids % 5) * 5000,
})
large_policies["end"] = (
    large_policies.start + pd.to_timedelta(large_policies.duration, unit="D")
)

# Some policies have no claims, some one, and some two.
large_claims = large_policies.loc[large_policies.index.repeat(ids % 3)].copy()
large_claims["claim_number"] = large_claims.groupby("policy_id").cumcount() + 1
large_claims["claim_id"] = (
    large_claims.policy_id + "-C" + large_claims.claim_number.astype(str)
)
large_claims["occurred"] = large_claims.start + pd.to_timedelta(
    30 * large_claims.claim_number, unit="D"
)
large_claims["reported"] = large_claims.occurred + pd.to_timedelta(
    2 + large_claims["premium"] % 45, unit="D"
)
large_claims["case"] = 500 + large_claims["premium"] * large_claims.claim_number
large_movements = large_claims[["claim_id", "reported", "case"]].rename(
    columns={"reported": "date"}
)
large_movements = large_movements.assign(payment=0)
assert large_policies.policy_id.is_unique and large_claims.claim_id.is_unique
assert large_claims.policy_id.isin(large_policies.policy_id).all()
assert (
    (large_claims.occurred >= large_claims.start)
    & (large_claims.occurred < large_claims.end)
).all()
assert (large_claims.reported >= large_claims.occurred).all()
assert len(large_policies) == 300 and len(large_claims) == 300
print("Synthetic portfolio sample:\n", large_policies.head().to_string(index=False))
print("Synthetic claim sample:\n", large_claims.head().to_string(index=False))

# sync:end policy-portfolio
# sync:begin policy-pricing
# Restrict earned exposure to calendar 2024; policies may continue into 2025.
end_of_year = pd.Timestamp("2025-01-01")
large_policies["earned_days"] = (
    large_policies.end.clip(upper=end_of_year) - large_policies.start
).dt.days
large_policies["exposure_2024"] = large_policies.earned_days / 366
# Allocate each term premium over its own duration, including days in 2025.
large_policies["earned"] = (
    large_policies.premium * large_policies.earned_days / large_policies.duration
)
large_policies["deferred"] = large_policies.premium - large_policies.earned
premium_totals = large_policies[["premium", "earned", "deferred"]].sum()
print("Written, earned in 2024 and deferred to 2025 (£):")
print(premium_totals.round(2))
crossing = large_policies.set_index("policy_id").loc["P154"]
crossings = (large_policies.end > end_of_year).sum()
print("Policies extending into 2025:", crossings)
print("P154:", crossing.to_dict())

observed = large_claims.loc[large_claims.reported < end_of_year]
experience = large_policies.groupby("deductible", as_index=False).agg(
    policies=("policy_id", "size"), exposure=("exposure_2024", "sum")
)
claim_counts = observed.groupby("deductible").size().rename("claims")
experience = experience.join(claim_counts, on="deductible").fillna({"claims": 0})
experience["frequency"] = experience.claims / experience.exposure
print("2024 experience by deductible:\n", experience.to_string(index=False))

# Treat the initial case estimates as observed costs, not developed ultimates.
costs = observed.groupby("deductible")["case"].sum().rename("observed_cost")
experience = experience.join(costs, on="deductible")
experience["severity"] = experience.observed_cost / experience.claims
experience["pure_premium"] = experience.observed_cost / experience.exposure
# A stipulated 30% of premium covers expenses and margin.
experience["indicated_rate"] = experience.pure_premium / 0.70

print("Illustrative experience and indications:\n", experience.to_string(index=False))

# Fixed checks for the original policy and claim records.
assert crossing.earned_days == 332 and crossing.duration == 334
assert round(crossing.earned, 2) == 233.59 and round(crossing.deferred, 2) == 1.41
assert crossings == 26
assert premium_totals.round(2).tolist() == [101790, 101074.04, 715.96]
assert experience.policies.sum() == 300 and experience.claims.sum() == len(observed)
assert (large_policies.earned_days <= large_policies.duration).all()
# Independently enumerated integer day and claim-cost totals, by deductible.
assert experience.policies.tolist() == [75, 75, 75, 75]
assert experience.claims.tolist() == [75, 75, 75, 75]
assert experience.observed_cost.tolist() == [74440, 74020, 73705, 73915]
assert all(abs(experience.exposure * 366 - [19314, 19077, 19138, 19199]) < 1e-8)

# sync:end policy-pricing
# sync:begin policy-reserving
# Extend each generated claim with dated payments and replacement case estimates.
# These are synthetic transaction histories, not forecasts or observed data.
initial = large_claims[["claim_id", "reported", "occurred", "case"]].copy()
initial = initial.rename(columns={"reported": "date"})
initial["payment"] = 0.0
first_share = 0.4
remaining_share = 1 - first_share
assert 0 <= first_share <= 1
first = initial.copy()
first["date"] = first.date + pd.Timedelta(days=30)
first["payment"] = first.case * first_share
first["case"] = first.case * remaining_share
settlement = initial.copy()
settlement["date"] = settlement.date + pd.Timedelta(days=90)
settlement["payment"] = settlement.case * remaining_share
settlement["case"] = 0.0
ledger = pd.concat([initial, first, settlement], ignore_index=True)

def snapshot(as_at):
    known = ledger.loc[ledger.date <= pd.Timestamp(as_at)]
    return known.groupby("claim_id")["payment"].sum().sum()

valuation = pd.Timestamp("2024-09-30")
if valuation != pd.Timestamp("2024-09-30"):
    raise ValueError("This triangle requires 30 September 2024 and the Q1 age-3 link.")
paid_june = snapshot("2024-06-30")
paid_september = snapshot(valuation)
print("Paid by 30 June and 30 September (£):", paid_june, paid_september)

# Calendar-quarter origin and development, observed only to 30 September.
observed_payments = ledger.loc[(ledger.date <= valuation) & (ledger.payment > 0)].copy()
observed_payments["origin"] = observed_payments.occurred.dt.quarter
observed_payments["age"] = observed_payments.date.dt.quarter - observed_payments.origin + 1
incremental = observed_payments.groupby(["origin", "age"])["payment"].sum()
triangle = (
    incremental.unstack(fill_value=0)
    .reindex(index=[1, 2, 3], columns=[1, 2, 3], fill_value=0)
    .cumsum(axis=1)
)
for origin in triangle.index:
    for age in triangle.columns:
        if origin + age > 4:
            triangle.loc[origin, age] = float("nan")
print("Cumulative paid triangle (unobserved cells are blank):\n", triangle)

# Only origin Q1 has an observed age-2 to age-3 link at this valuation.
factor = triangle.loc[1, 3] / triangle.loc[1, 2]
print("Q1 age-2 to age-3 factor:", factor)
q2_latest = triangle.loc[2, 2]
q2_ultimate = q2_latest * factor
q2_unpaid = q2_ultimate - q2_latest
print("Q2 projected ultimate and unpaid (£):", q2_ultimate, q2_unpaid)

# Freeze the projection before checking the complete Q2 settlement histories.
q2 = ledger.loc[ledger.occurred.dt.quarter == 2]
final = q2.sort_values("date").groupby("claim_id").agg(
    settled=("date", "last"), paid=("payment", "sum"), case=("case", "last")
)
later_paid = q2.loc[q2.date > valuation, "payment"].sum()
overestimate = q2_unpaid - later_paid
last_report = q2.groupby("claim_id").date.min().max()
realised_factor = final.paid.sum() / q2_latest
print("Q2 claims:", len(final), "last occurrence:", q2.occurred.max().date(),
      "last report:", last_report.date(), "last settlement:", final.settled.max().date())
print("Q2 paid (£):", final.paid.sum(), "realised factor:", realised_factor)
print("Later cash and unpaid overestimate (£):", later_paid, overestimate)
# Compare the frozen estimate and later settlement with the fixture.
assert paid_june <= paid_september
assert abs(triangle.loc[1, 1] - 9996) < 1e-8
assert abs(triangle.loc[2, 1] - 24916) < 1e-8
assert triangle.isna().sum().sum() == 3
assert abs(triangle.loc[1, 2] - 178626) < 1e-8
assert abs(triangle.loc[1, 3] - 233790) < 1e-8
assert abs(triangle.loc[2, 2] - 62290) < 1e-8
assert triangle.loc[3, 1] == 0
assert abs(q2_ultimate - 81526.648416244) < 1e-6
assert abs(q2_unpaid - 19236.648416244) < 1e-6
assert q2.occurred.max() == pd.Timestamp("2024-04-29")
assert last_report == pd.Timestamp("2024-05-31")
assert len(final) == 50 and final.settled.max() == pd.Timestamp("2024-08-29")
assert (final.case == 0).all() and final.paid.sum() == 62290
assert realised_factor == 1
assert later_paid == 0 and round(overestimate) == 19237
# sync:end policy-reserving

# sync:begin policy-catastrophe
# A stipulated event affects three distinct synthetic policy locations.
damage = pd.DataFrame([
    ("P001", "L1", 500),
    ("P002", "L2", 1200),
    ("P003", "L3", 0),
], columns=["policy_id", "location", "damage"])
event_date = pd.Timestamp("2024-04-01")
attachment, treaty_limit = 400, 500


def event_losses(damage):
    event = damage.merge(large_policies, on="policy_id", how="left",
                         validate="one_to_one")
    assert ((event.start <= event_date) & (event_date < event.end)).all()

    # Each policy responds after its own deductible, up to its own limit.
    after_deductible = (event.damage - event.deductible).clip(lower=0)
    event["gross"] = after_deductible.clip(upper=event.limit)
    gross = event.gross.sum()

    # Apply the occurrence layer once to the whole event.
    ceded = min(max(gross - attachment, 0), treaty_limit)
    columns = ["policy_id", "location", "damage", "deductible", "limit", "gross"]
    print(event[columns].to_string(index=False))
    print("Gross, ceded and retained (£):", gross, ceded, gross - ceded)
    return gross, ceded


print("Original event (£):")
gross, ceded = event_losses(damage)

# Change just P002's damage and reuse the same policy and treaty terms.
limited_damage = damage.copy()
limited_damage.loc[limited_damage.policy_id == "P002", "damage"] = 25000
print("Event with larger P002 damage (£):")
limited_gross, limited_ceded = event_losses(limited_damage)
# Separate dated liquidity scenario for this event; pounds.
# Gross claims fall due before the treaty recovery is received.
opening_cash = 1000
claim_date_cash = opening_cash - gross
required_funding = max(-claim_date_cash, 0)
committed = 200
facility_draw = min(required_funding, committed)
unfunded = required_funding - facility_draw
print("Required funding, committed draw, unfunded (£):",
      required_funding, facility_draw, unfunded)
print("1 May cash with committed draw (£):", claim_date_cash + facility_draw)

# Assume any shortfall is financed on the same terms before payment.
short_recovery = 250
after_recovery = claim_date_cash + ceded
after_short_recovery = claim_date_cash + short_recovery
print("1 July cash after full funding and repayment (£):",
      "full recovery:", after_recovery, "short recovery:", after_short_recovery)
# Fixed checks for both events and the original event's funding.
assert (gross, ceded, gross - ceded) == (1200, 500, 700)
assert (limited_gross, limited_ceded, limited_gross - limited_ceded) == (
    20300, 500, 19800
)
assert required_funding == 200 and unfunded == 0
assert (facility_draw, after_recovery, after_short_recovery) == (200, 300, 50)
# sync:end policy-catastrophe
