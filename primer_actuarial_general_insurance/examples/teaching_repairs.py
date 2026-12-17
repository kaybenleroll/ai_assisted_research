# sync:begin teaching_repairs-first
"""Additional synthetic comparisons; pounds or £000 as labelled."""
# The sections are independent illustrative decisions; do not combine their totals.

from math import isclose

# Renewal mix: group loss costs in pounds per policy-year.
costs = (100, 300)

def weighted(counts):
    return sum(n * x for n, x in zip(counts, costs)) / sum(counts)

print('Renewal loss cost, old and new mix (£ per policy-year):',
      weighted((80, 20)), weighted((20, 80)))
# Check the calculation against the hand-worked values.
assert weighted((80, 20)) == 140
assert weighted((20, 80)) == 260

# Two independent policies, each loss 0 or £100.

def distribution(p):
    return ((1 - p) ** 2, 2 * p * (1 - p), p ** 2)

print('Loss probabilities for 0, 100 and 200 (£), p=0.5:', distribution(.5))
# Check both probability and expected-loss calculations.
assert distribution(.5) == (.25, .5, .25)
assert distribution(.25) == (.5625, .375, .0625)
assert sum(x * p for x, p in zip((0, 100, 200), distribution(.5))) == 100
assert sum(x * p for x, p in zip((0, 100, 200), distribution(.25))) == 50

# One stipulated treaty reinstatement; amounts in £000.
events = (250, 250, 250)

def recoveries(restorations):
    remaining, restored, result = 150, 0, []
    for event in events:
        if remaining == 0 and restored < restorations:
            remaining = 150
            restored += 1
        recovery = min(max(event - 100, 0), 150, remaining)
        result.append(recovery)
        remaining -= recovery
    return result

print('Event recoveries with one reinstatement (£000):', recoveries(1))
# Check recovery with and without reinstatement.
assert recoveries(0) == [150, 0, 0]
assert recoveries(1) == [150, 150, 0]
assert sum(recoveries(1)) - 15 == 285

# Separately identified claim expenses and salvage; £000.

print('Unpaid with expenses, before and after salvage (£000):',
      200 + 8 + 12, 200 + 8 + 12 - 10)

assert 200 + 8 + 12 == 220
assert 200 + 8 + 12 - 10 == 210

# Compare two locations (100 exposure each) before applying the event treaty.
def spatial(intensities):
    damage = [100 * x * .5 for x in intensities]
    insured = [max(x - 5, 0) for x in damage]
    event = sum(insured)
    ceded = min(max(event - 10, 0), 20)
    return damage, event, ceded, event - ceded

print('Two-location damage, event, ceded and retained (£000):', spatial((.5, .1)))
# Check the changed-intensity scenario too.
assert spatial((.5, .1)) == ([25, 5], 20, 10, 10)
assert spatial((.5, .5)) == ([25, 25], 40, 20, 20)

# sync:end teaching_repairs-first
# sync:begin teaching_repairs-second
# Practice: 360-day exposure year; claims in £000.
exposure = 360 / 360 + 180 / 360
paid = 40
case = 30
ultimate = 100
incurred = paid + case
ibnr, unpaid = ultimate - incurred, ultimate - paid

print('Practice exposure, incurred, IBNR and unpaid:', exposure, incurred, ibnr, unpaid)
# Check the dated-claims arithmetic.
assert (exposure, incurred, ibnr, unpaid) == (1.5, 70, 30, 60)
# Compare methods using the same prior and paid amount (£000).
prior = 100
old_cl, new_cl = incurred * 1.25, incurred * 1.5
old_bf = incurred + prior * (1 - 1 / 1.25)
new_bf = incurred + prior * (1 - 1 / 1.5)

assert (old_cl, old_bf, new_cl) == (87.5, 90, 105)
assert isclose(new_bf, 310 / 3, abs_tol=1e-10)
assert (old_cl - paid, old_bf - paid, new_cl - paid) == (47.5, 50, 65)
assert isclose(new_bf - paid, 190 / 3, abs_tol=1e-10)
assert 600 + 200 == 800 and 600 - 300 + 200 == 500

# Separate purpose illustration, £000; not IFRS or regulatory capital.
present_value = 100 / 1.05
resources, requirement = 130 - 100, 25

print('Present value, resources and requirement (£000):',
      present_value, resources, requirement)
# Check the separate financial-purpose illustration.
assert isclose(present_value, 2000 / 21, abs_tol=1e-10)
assert resources == 30 and resources / requirement == 1.2
# sync:end teaching_repairs-second
