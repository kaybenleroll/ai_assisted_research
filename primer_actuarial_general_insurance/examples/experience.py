# sync:begin experience-ledger
"""Synthetic dated ledger and pricing checks; money is in pounds."""
# Compare what was known at each valuation before drawing conclusions about the rate.

from datetime import date
from itertools import product
from math import isclose

import pandas as pd

D = date.fromisoformat
start = D('2024-01-01')
end = D('2025-01-01')  # end is exclusive

policies = pd.DataFrame([{"count": 1000, "start": start, "end": end}])
claims = pd.DataFrame([
    {"count": 100, "occurrence": D('2024-03-01'), "report": D('2024-03-05'),
     "payment": D('2024-06-01'), "paid": 4000, "case": 1000},
    {"count": 1, "occurrence": D('2024-12-20'), "report": D('2025-01-10'),
     "payment": D('2025-02-01'), "paid": 10000, "case": 30000},
])

assert ((policies['count'] > 0) & (policies['start'] < policies['end'])).all()
assert ((claims['count'] > 0) & (claims['occurrence'] <= claims['report']) &
        (claims['report'] <= claims['payment']) & (claims['paid'] >= 0) &
        (claims['case'] >= 0)).all()

# Convert covered days to policy-years before calculating a rate.
policy_days = (policies['end'] - policies['start']).map(
    lambda duration: duration.days)
exposure = (policies['count'] * policy_days / (end - start).days).sum()


def snapshot(valuation):
    if valuation not in (D('2024-12-31'), D('2025-02-01')):
        raise ValueError('only the two stipulated valuation dates are supported')
    included = claims.loc[(claims['occurrence'] >= start) &
                          (claims['occurrence'] < end) &
                          (claims['report'] <= valuation)].copy()
    included['paid_to_date'] = included['count'] * included['paid'].where(
        included['payment'] <= valuation, 0)
    included['case_total'] = included['count'] * included['case']
    paid = included['paid_to_date'].sum()
    return {'count': included['count'].sum(), 'paid': paid,
            'incurred': paid + included['case_total'].sum()}


old = snapshot(D('2024-12-31'))
updated = snapshot(D('2025-02-01'))

# Compare information available at the two valuation dates.
print('Valuation snapshots (count, paid and incurred):')
print('31 December:', old)
print('1 February:', updated)

# Replace historical catastrophe by a separate prospective allowance.
historical_event = 300000
trend = 1.05
future_events = 210000
loss_share = .70
fixed_factor = 1.2
later_factor = 1.1


def price(incurred, factor):
    ultimate = incurred * factor
    future_loss = (ultimate - historical_event) * trend + future_events
    rate = future_loss / exposure / loss_share
    return {"ultimate": ultimate, "future_loss": future_loss, "rate": rate}


# Hold development fixed first, then change only the later-age selection.
december = price(old["incurred"], fixed_factor)
february_fixed = price(updated["incurred"], fixed_factor)
february_later = price(updated["incurred"], later_factor)
frequency = old["count"] / exposure
severity = december["ultimate"] / old["count"]
pure_premium = frequency * severity
print("Earned policy-years, reported frequency, allocated severity and pure premium:",
      exposure, frequency, severity, pure_premium)
fixed_reduction = february_fixed["rate"] - february_later["rate"]
original_reduction = december["rate"] - february_later["rate"]
print("Later selection reduction from fixed and original rates (£):",
      fixed_reduction, original_reduction)
print("Ultimate and future loss (£), rate (£ per policy-year):")
print(pd.DataFrame({
    "December": december,
    "February, fixed factor": february_fixed,
    "February, later factor": february_later,
}).T)

# Reconcile on-level premium to the same December prospective loss.
on_level_premium = 700000 * 1.10
loss_ratio = december["future_loss"] / on_level_premium
change = loss_ratio / loss_share - 1
on_level_rate = on_level_premium * (1 + change) / exposure
print("December loss ratio, proportional change and rate:",
      loss_ratio, change, on_level_rate)

# Fixed checks for the two snapshots and the three selections.
try:
    snapshot(D('2025-01-15'))
except ValueError:
    pass
else:
    raise AssertionError('unsupported valuation accepted')

assert exposure == 1000 and old == {'count': 100, 'paid': 400000, 'incurred': 500000}
assert updated == {'count': 101, 'paid': 410000, 'incurred': 540000}
assert isclose(frequency, 0.1) and severity == 6000 and pure_premium == 600
assert isclose(fixed_reduction, 81) and isclose(original_reduction, 9)
assert isclose(december["rate"], 750)
assert isclose(february_fixed["rate"], 822)
assert isclose(february_later["rate"], 741)
assert isclose(change, -2 / 77)
assert isclose(on_level_rate, december["rate"])
# sync:end experience-ledger
# sync:begin experience-probability
# Four equiprobable outcomes: each policy independently incurs zero or 100.
fixed_severity = 100
losses = [fixed_severity * sum(pair) for pair in product((0, 1), repeat=2)]
mean = sum(losses) / len(losses)
squared_deviations = [(x - mean) ** 2 for x in losses]
variance = sum(squared_deviations) / len(losses)
print("Pair losses (£), squared deviations (£²) and population variance (£²):",
      losses, squared_deviations, variance)

# Compare the two independent claim probabilities on the same exposure.
for probability in (0.5, 0.25):
    masses = [(1 - probability) ** 2, 2 * probability * (1 - probability),
              probability ** 2]
    expected_count = 2 * probability
    expected_loss = expected_count * fixed_severity
    print("Claim probability:", probability, "masses at counts 0, 1, 2:", masses,
          "expected count:", expected_count, "total (£):", expected_loss,
          "per policy-year (£):", expected_loss / 2)

assert sorted(losses) == [0, 100, 100, 200]
assert squared_deviations == [10000, 0, 0, 10000]
assert mean == 100 and variance == 5000  # also 2 * .5 * .5 * 100**2
assert masses == [9/16, 6/16, 1/16] and expected_loss == 50
# Blend the segment loss cost with a separate complementary estimate.
weight = .25
segment_exposure = 100
segment_ultimate = 60000
segment_cost = segment_ultimate / segment_exposure
complement = 400
blend = weight * segment_cost + (1 - weight) * complement


print("Segment, complement and blend (£ per policy-year):", segment_cost, complement, blend)
print("Blend less each hypothetical true cost (£):", blend - segment_cost, blend - complement)

# Illustrative segment rate: hand targets 857.14, 571.43 and 642.86.
current_rate = 800
segment_rates = [cost / loss_share for cost in (segment_cost, complement, blend)]
segment_changes = [rate / current_rate - 1 for rate in segment_rates]

print("Segment, complement and blended rates (£ per policy-year):", segment_rates)
print("Proportional changes from the current rate:", segment_changes)

# Fixed checks for the stipulated segment and complement.
assert segment_cost == 600 and blend == 450
assert min(segment_cost, complement) <= blend <= max(segment_cost, complement)
assert 0 * segment_cost + 1 * complement == complement
assert 1 * segment_cost + 0 * complement == segment_cost
assert all(abs(a - b) < 1e-10 for a, b in zip(segment_rates, (6000/7, 4000/7, 4500/7)))
assert all(abs(a - b) < 1e-10 for a, b in zip(segment_changes, (1/14, -2/7, -11/56)))
# Count/size enumeration, independent severity draws for each count.
sizes = (100, 300)
count_weights = [(0, 8), (1, 4), (2, 4)]
expected_severity = sum(sizes) / len(sizes)
expected_count = sum(count * weight for count, weight in count_weights) / 16
aggregate_prob = {}
for count, weight in count_weights:
    combinations = list(product(sizes, repeat=count))
    for severities in combinations:
        total = sum(severities)
        path_mass = weight / 16 / len(combinations)
        print("Count:", count, "sizes:", severities, "loss (£):", total, "mass:", path_mass)
        aggregate_prob[total] = aggregate_prob.get(total, 0) + path_mass

aggregate_mean = sum(x * mass for x, mass in aggregate_prob.items())
exceedance = sum(mass for x, mass in aggregate_prob.items() if x > 300)
print("Aggregate loss probabilities:", dict(sorted(aggregate_prob.items())))
print("Expected count, severity (£), aggregate (£), probability above £300:",
      expected_count, expected_severity, aggregate_mean, exceedance)

# Check the distribution against hand enumeration.
assert [aggregate_prob[x] for x in (0, 100, 200, 300, 400, 600)] == [
    8/16, 2/16, 1/16, 2/16, 2/16, 1/16]
assert expected_count == 0.75 and expected_severity == 200
assert aggregate_mean == expected_count * expected_severity == 150
assert exceedance == 3/16
# sync:end experience-probability
# sync:begin experience-tail
# Tail selection is hypothetical; values in £000.
at_last_observed_age = 90
to_age_24 = 1.25
before_tail = at_last_observed_age * to_age_24
no_tail = 1
selected_tail = 1.1
tail_factors = (no_tail, selected_tail, 1.2)
paid = 30
ultimate_tail = [before_tail * factor for factor in tail_factors]
unpaid_tail = [ultimate - paid for ultimate in ultimate_tail]
combined_factor = to_age_24 * selected_tail
tail_difference = unpaid_tail[2] - unpaid_tail[1]
print("Combined factor:", combined_factor, "tail difference (£000):", tail_difference)
print("Tail ultimates and unpaid (£000):", ultimate_tail, unpaid_tail)

# Joint conditional tail and inflation, £000; increase unpaid only.
tail_unpaid = before_tail * selected_tail - paid
no_tail_unpaid = before_tail * no_tail - paid
inflation = 1.05
joint_unpaid = tail_unpaid * inflation
inflation_only_unpaid = no_tail_unpaid * inflation
print("Unpaid after tail and inflation (£000):", joint_unpaid)
print("Inflation-only unpaid (£000):", inflation_only_unpaid)
print("Joint ultimate and inflation increase (£000):",
      paid + joint_unpaid, joint_unpaid - tail_unpaid)
assert isclose(combined_factor, 1.375) and isclose(tail_difference, 11.25)

assert all(abs(a - b) < 1e-10 for a, b in zip(ultimate_tail, (112.5, 123.75, 135)))
assert all(
    abs(a - b) < 1e-10 for a, b in zip((x - paid for x in ultimate_tail), (82.5, 93.75, 105))
)
# Verify combined and inflation-only sensitivities.
assert abs(joint_unpaid - 98.4375) < 1e-10
assert abs(joint_unpaid + paid - 128.4375) < 1e-10
assert abs(inflation_only_unpaid - 86.625) < 1e-10
assert abs(joint_unpaid - tail_unpaid - 4.6875) < 1e-10

# sync:end experience-tail
