# sync:begin legacy-aggregate
from itertools import product
from random import Random

# Two independent claim indicators and independent severities of 100 or 300.
sizes = (100, 300)
expected_severity = sum(sizes) / len(sizes)
indicators = list(product((0, 1), repeat=2))
counts = [sum(pair) for pair in indicators]
count_masses = [counts.count(n) / len(counts) for n in range(3)]
expected_count = sum(count * mass for count, mass in enumerate(count_masses))
print("Count masses, expected count and severity (£):",
      count_masses, expected_count, expected_severity)
losses = []
for occurrence in indicators:
    for severity in product(sizes, repeat=2):
        losses.append(sum(n * x for n, x in zip(occurrence, severity)))

print('Aggregate loss outcomes (£):', sorted(losses))
loss_counts = {x: losses.count(x) for x in sorted(set(losses))}
mean_loss = sum(losses) / len(losses)
exceedance = sum(x > 300 for x in losses) / len(losses)
print("Allocations by loss (£):", loss_counts)
print("Mean loss (£) and probability above £300:", mean_loss, exceedance)
assert abs(mean_loss - expected_count * expected_severity) < 1e-10

fixed_losses = [expected_severity * sum(x) for x in indicators]

fixed_exceedance = sum(x > 300 for x in fixed_losses) / len(fixed_losses)
print("Fixed severity (£), mean loss (£) and probability above £300:",
      expected_severity, sum(fixed_losses) / len(fixed_losses), fixed_exceedance)
# Seeded simulation estimates the enumerated probability; not model validation.
rng = Random(417)
trials = 16000
exceedances = 0
for _ in range(trials):
    aggregate = 0
    for _ in range(2):
        severity = sizes[rng.randrange(len(sizes))]
        claim_occurred = rng.randrange(2)
        aggregate += severity * claim_occurred
    exceedances += aggregate > 300
simulated = exceedances / trials

print('Simulated probability of loss above £300:', simulated)

assert [losses.count(x) for x in (0, 100, 200, 300, 400, 600)] == [4,4,1,4,2,1]
assert sum(losses) / len(losses) == 200 and sum(x > 300 for x in losses) == 3
assert sum(fixed_losses) / 4 == 200 and sum(x > 300 for x in fixed_losses) == 1
assert abs(simulated - exceedance) < .02
# Chosen credibility weight: no claim that either hypothetical group truth is known.
# The stipulated weight combines own and complementary experience; it is not estimated here.
own, complement, weight = 600, 400, .25
blend = weight * own + (1 - weight) * complement

print("Blend (£), bias if own or complement true (£):", blend, blend - own, blend - complement)

assert blend == 450 and blend - own == -150 and blend - complement == 50
# sync:end legacy-aggregate

# sync:begin legacy-exposure
"""Synthetic micro-examples; monetary amounts in pounds unless stated."""
# Each small case below isolates a distinct assumption; its results are not one forecast.

from datetime import date
from math import isclose

import pandas as pd

D = date.fromisoformat
# One full and one half-year contract: intervals are start-inclusive, end-exclusive.
year_start, year_end = D('2024-01-01'), D('2025-01-01')
intervals = [(year_start, year_end), (year_start, D('2024-07-01'))]
days = (year_end - year_start).days
exposure = sum((b - a).days / days for a, b in intervals)

loss = 300
earned_cost = loss / exposure
count_cost = loss / len(intervals)
print("Covered days:", [(b - a).days for a, b in intervals])
print("Loss per earned year and per contract (£):", earned_cost, count_cost)
print('Earned exposure (policy-years):', exposure)

assert days == 366 and (intervals[1][1] - year_start).days == 182
assert isclose(exposure, 274 / 183, abs_tol=1e-12)
assert isclose(earned_cost, 27450 / 137, abs_tol=1e-10) and count_cost == 150
# Equal earned policy-years under explicitly observed rates, not equal calendar time.
# On-levelling changes premium to a common rate, not earned exposure.
periods = pd.DataFrame({"exposure": [500, 500], "rate": [630, 770]})
periods["earned_premium"] = periods["exposure"] * periods["rate"]
periods["on_level_premium"] = periods["exposure"] * periods["rate"].iloc[-1]
old_premium = periods["earned_premium"].sum()
on_level = periods["on_level_premium"].sum()

on_level_factor = on_level / old_premium
print(periods.to_string(index=False))
print("On-level factor:", on_level_factor)
print('Earned and on-level premium (£):', old_premium, on_level)

assert periods["earned_premium"].tolist() == [315000, 385000]
assert old_premium == 700000 and on_level == 770000
assert isclose(on_level_factor, 1.1)
# sync:end legacy-exposure

# sync:begin legacy-reserve
# 2024 total broad IBNR: stipulated components, not inferred from triangle.
pure_ibnr, ibner = 0, 100000

print("Pure IBNR, IBNER and broad IBNR (£):", pure_ibnr, ibner, pure_ibnr + ibner)

assert pure_ibnr + ibner == 100000
# Counterfactual delay removes 20 identical C1 claims from the snapshot.
valuation = D('2024-12-31')
# (claim count, report date, payment date); £4,000 paid and £1,000 case each.
original = pd.DataFrame({'count': [100], 'report': [D('2024-03-05')],
                         'payment': [D('2024-06-01')]})
moved = 20
delayed = pd.DataFrame({'count': [original['count'].sum() - moved, moved],
                        'report': [D('2024-03-05'), D('2025-01-10')],
                        'payment': [D('2024-06-01'), D('2025-02-01')]})

def dated_snapshot(claims):
    reported = claims.loc[claims['report'] <= valuation]
    paid = (reported.loc[reported['payment'] <= valuation, 'count'] * 4000).sum()
    return {'paid': paid, 'incurred': paid + reported['count'].sum() * 1000}

original_totals = dated_snapshot(original)
snapshot = dated_snapshot(delayed)
moved_paid = original_totals["paid"] - snapshot["paid"]
moved_case = original_totals["incurred"] - snapshot["incurred"] - moved_paid
print("Displaced paid and case (£):", moved_paid, moved_case)
print('Original and delayed snapshots (£):',
      original_totals, snapshot)

paid, incurred = snapshot['paid'], snapshot['incurred']
prior = 650000
old_cdf, revised_cdf = 1.2, 1.5
old_chain = incurred * old_cdf
old_bf = incurred + prior * (1 - 1 / old_cdf)
new_chain = incurred * revised_cdf
new_bf = incurred + prior * (1 - 1 / revised_cdf)

increase = new_chain - old_chain
print("Old/new chain and BF ultimate (£):", old_chain, old_bf, new_chain, new_bf)
print("Increase in chain-ladder unpaid (£):", increase)
print('Old/new chain and BF unpaid (£):',
      old_chain - paid, old_bf - paid, new_chain - paid, new_bf - paid)

# Fixed checks on the original displacement and reserve results.
assert moved_paid == 80000 and moved_case == 20000
assert dated_snapshot(original) == {'paid': 400000, 'incurred': 500000}
assert dated_snapshot(delayed) == {'paid': 320000, 'incurred': 400000}
assert isclose(old_chain - paid, 160000)
assert isclose(old_bf - paid, 565000 / 3)
assert isclose(new_chain - paid, 280000)
assert isclose(new_bf - paid, 890000 / 3)
assert isclose(increase, 120000)
# sync:end legacy-reserve
