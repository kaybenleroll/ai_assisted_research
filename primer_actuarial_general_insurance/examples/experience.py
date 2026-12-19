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
# The factor is deliberately held fixed to isolate the changed snapshot.

def gross_rate(incurred, factor=1.2):
    return ((incurred * factor - 300000) * 1.05 + 210000) / exposure / .70

print('Gross rates at the two valuations (£ per policy-year):',
      gross_rate(old['incurred']), gross_rate(updated['incurred']))
# Verify the dated snapshots after displaying their rate implications.
try:
    snapshot(D('2025-01-15'))
except ValueError:
    pass
else:
    raise AssertionError('unsupported valuation accepted')

assert exposure == 1000 and old == {'count': 100, 'paid': 400000, 'incurred': 500000}
assert updated == {'count': 101, 'paid': 410000, 'incurred': 540000}

# Verify the fixed-factor comparison.
assert isclose(gross_rate(old['incurred']), 750)
assert isclose(gross_rate(updated['incurred']), 822)
# Hypothetical later-age selection: 540000 * 1.1 = 594000;
# (294000 * 1.05 + 210000) / (1000 * .70) = 741.
assert isclose(gross_rate(updated['incurred'], 1.1), 741)
# Bring historical premium to current rates before comparing it with the indicated loss ratio.
on_level_premium = 700000 * 1.10
loss_ratio = 525000 / on_level_premium
change = loss_ratio / .70 - 1

assert isclose(change, -2 / 77)
assert isclose(on_level_premium * (1 + change) / exposure, 750)
# sync:end experience-ledger
# sync:begin experience-probability
# Four equiprobable outcomes: each policy independently incurs zero or 100.
losses = [100 * sum(outcome) for outcome in product((0, 1), repeat=2)]
mean = sum(losses) / len(losses)
variance = sum((x - mean) ** 2 for x in losses) / len(losses)

assert sorted(losses) == [0, 100, 100, 200]
assert [(x - mean) ** 2 for x in losses] == [10000, 0, 0, 10000]
assert mean == 100 and variance == 5000  # also 2 * .5 * .5 * 100**2

# Separate credibility example: blend own and complementary loss costs.
weight = .25
own = 600
complement = 400
blend = weight * own + (1 - weight) * complement

assert blend == 450 and min(own, complement) <= blend <= max(own, complement)
assert 0 * own + 1 * complement == complement and 1 * own + 0 * complement == own

print('Gross rate with reselected factor (£ per policy-year):',
      gross_rate(updated['incurred'], 1.1))

print('loss ratio, indicated change:', loss_ratio, change)
print('illustrative aggregate mean, variance, credibility blend:', mean, variance, blend)

# Illustrative segment rate: hand targets 857.14, 571.43 and 642.86.
segment_exposure = 100
segment_ultimate = 60000
current_rate = 800
segment_cost = segment_ultimate / segment_exposure
segment_rates = [cost / .70 for cost in (segment_cost, complement, blend)]
segment_changes = [rate / current_rate - 1 for rate in segment_rates]

print('Segment own, complement and blended rates:', segment_rates)
# Verify each rate and its change from the current rate.
assert segment_cost == own
assert all(abs(a - b) < 1e-10 for a, b in zip(segment_rates, (6000/7, 4000/7, 4500/7)))
assert all(abs(a - b) < 1e-10 for a, b in zip(segment_changes, (1/14, -2/7, -11/56)))

print('Segment changes from current rate:', segment_changes)

# Count/size enumeration, independent severity draws for each count.
from itertools import product
count_weights = [(0, 8), (1, 4), (2, 4)]
aggregate_prob = {}
for count, weight in count_weights:
    combinations = list(product((100, 300), repeat=count))
    for severities in combinations:
        total = sum(severities)
        aggregate_prob[total] = aggregate_prob.get(total, 0) + weight / 16 / len(combinations)

print('Aggregate loss probabilities:', aggregate_prob)
# Check the distribution against hand enumeration.
assert [aggregate_prob[x] for x in (0, 100, 200, 300, 400, 600)] == [
    8/16, 2/16, 1/16, 2/16, 2/16, 1/16]
assert sum(x * probability for x, probability in aggregate_prob.items()) == 150
assert sum(probability for x, probability in aggregate_prob.items() if x > 300) == 3/16
# sync:end experience-probability
# sync:begin experience-tail
# Tail selection is hypothetical; values in £000.
ultimate_tail = [90 * 1.25 * factor for factor in (1, 1.1, 1.2)]

assert all(abs(a - b) < 1e-10 for a, b in zip(ultimate_tail, (112.5, 123.75, 135)))
assert all(
    abs(a - b) < 1e-10 for a, b in zip((x - 30 for x in ultimate_tail), (82.5, 93.75, 105))
)

print('Tail ultimates (£000):', ultimate_tail)

# Joint conditional tail and inflation, £000; increase unpaid only.
tail_unpaid = 90 * 1.25 * 1.1 - 30
no_tail_unpaid = 90 * 1.25 - 30
joint_unpaid = tail_unpaid * 1.05
inflation_only_unpaid = no_tail_unpaid * 1.05

print('Unpaid after tail and inflation (£000):', joint_unpaid)
# Verify combined and inflation-only sensitivities.
assert abs(joint_unpaid - 98.4375) < 1e-10
assert abs(joint_unpaid + 30 - 128.4375) < 1e-10
assert abs(inflation_only_unpaid - 86.625) < 1e-10
assert abs(joint_unpaid - tail_unpaid - 4.6875) < 1e-10

print('Inflation-only unpaid (£000):', inflation_only_unpaid)
# sync:end experience-tail
