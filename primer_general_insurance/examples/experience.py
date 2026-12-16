"""Synthetic dated ledger and pricing checks; money is in pounds."""
from datetime import date
from itertools import product
from math import isclose

D = date.fromisoformat
start, end = D('2024-01-01'), D('2025-01-01')  # end is exclusive
policies = [(1000, start, end)]
claims = [(100, D('2024-03-01'), D('2024-03-05'),
           D('2024-06-01'), 4000, 1000),
          (1, D('2024-12-20'), D('2025-01-10'),
           D('2025-02-01'), 10000, 30000)]
assert all(n > 0 and a < b for n, a, b in policies)
assert all(n > 0 and occ <= report <= pay and paid >= 0 and case >= 0
           for n, occ, report, pay, paid, case in claims)
exposure = sum(n * (b - a).days / (end - start).days for n, a, b in policies)
def snapshot(valuation):
    if valuation not in (D('2024-12-31'), D('2025-02-01')):
        raise ValueError('only the two stipulated valuation dates are supported')
    included = [c for c in claims if start <= c[1] < end and c[2] <= valuation]
    count = sum(c[0] for c in included)
    paid = sum(c[0] * c[4] for c in included if c[3] <= valuation)
    case = sum(c[0] * c[5] for c in included)
    return count, paid, paid + case

old = snapshot(D('2024-12-31'))
updated = snapshot(D('2025-02-01'))
try:
    snapshot(D('2025-01-15'))
except ValueError:
    pass
else:
    raise AssertionError('unsupported valuation accepted')
assert exposure == 1000 and old == (100, 400000, 500000)
assert updated == (101, 410000, 540000)
# The factor is deliberately held fixed to isolate the changed snapshot.
def gross_rate(incurred, factor=1.2):
    return ((incurred * factor - 300000) * 1.05 + 210000) / exposure / .70
assert isclose(gross_rate(old[2]), 750) and isclose(gross_rate(updated[2]), 822)
# Hypothetical later-age selection: 540000 * 1.1 = 594000;
# (294000 * 1.05 + 210000) / (1000 * .70) = 741.
assert isclose(gross_rate(updated[2], 1.1), 741)
on_level_premium = 700000 * 1.10
loss_ratio = 525000 / on_level_premium
change = loss_ratio / .70 - 1
assert isclose(change, -2 / 77)
assert isclose(on_level_premium * (1 + change) / exposure, 750)
# Four equiprobable outcomes: each policy independently incurs zero or 100.
losses = [100 * sum(outcome) for outcome in product((0, 1), repeat=2)]
mean = sum(losses) / len(losses)
variance = sum((x - mean) ** 2 for x in losses) / len(losses)
assert sorted(losses) == [0, 100, 100, 200]
assert [(x - mean) ** 2 for x in losses] == [10000, 0, 0, 10000]
assert mean == 100 and variance == 5000  # also 2 * .5 * .5 * 100**2
weight, own, complement = .25, 600, 400
blend = weight * own + (1 - weight) * complement
assert blend == 450 and min(own, complement) <= blend <= max(own, complement)
assert 0 * own + 1 * complement == complement and 1 * own + 0 * complement == own
print('exposure and snapshots:', exposure, old, updated)
print('gross indications:', gross_rate(old[2]), gross_rate(updated[2]), gross_rate(updated[2], 1.1))
print('loss ratio, indicated change:', loss_ratio, change)
print('illustrative aggregate mean, variance, credibility blend:', mean, variance, blend)
