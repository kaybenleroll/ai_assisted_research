# sync:begin teaching_repairs-first
"""Additional synthetic comparisons; pounds or £000 as labelled."""
# The sections are independent illustrative decisions; do not combine their totals.

from math import isclose

# Renewal mix: group loss costs in pounds per policy-year.
costs = (100, 300)

def weighted(counts):
    return sum(n * x for n, x in zip(counts, costs)) / sum(counts)

mix = {"initial": (1, 1), "old": (80, 20), "new": (20, 80)}
loss_costs = {label: weighted(counts) for label, counts in mix.items()}
margins = {label: 200 - cost for label, cost in loss_costs.items()}
print("Loss costs and premium less loss (£ per policy-year):", loss_costs, margins)
assert loss_costs == {"initial": 200, "old": 140, "new": 260}

# Two independent policies, each loss 0 or £100.

def distribution(p):
    return ((1 - p) ** 2, 2 * p * (1 - p), p ** 2)

severity = 100
for p in (.5, .25):
    probabilities = distribution(p)
    expected_count = sum(k * mass for k, mass in enumerate(probabilities))
    expected_loss = expected_count * severity
    unit_cost = expected_loss / 2
    pairs = [0, severity, severity, 2 * severity]
    squared = [(loss - expected_loss) ** 2 for loss in pairs]
    variance = 2 * p * (1 - p) * severity ** 2
    print("Probability, masses, count, loss, unit cost and variance (£ and £²):",
          p, probabilities, expected_count, expected_loss, unit_cost, variance)
    if p == .5:
        print("Equal-weight losses and squared deviations:", pairs, squared)
        assert sum(squared) / 4 == variance

assert distribution(.5) == (.25, .5, .25)
assert distribution(.25) == (.5625, .375, .0625)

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

without = recoveries(0)
with_one = recoveries(1)
total_recovered = sum(with_one)
net_recovered = total_recovered - 15
print("Without and with reinstatement, total and after charge (£000):",
      without, with_one, total_recovered, net_recovered)
assert without == [150, 0, 0] and with_one == [150, 150, 0]
assert net_recovered == 285

# Separately identified claim expenses and salvage; £000.
expenses = 8 + 12
gross = 200 + expenses
after_salvage = gross - 10
print("Expenses, unpaid before and after salvage (£000):", expenses, gross, after_salvage)
assert (expenses, gross, after_salvage) == (20, 220, 210)

# Compare two locations (100 exposure each) before applying the event treaty.
def spatial(intensities):
    damage = [100 * x * .5 for x in intensities]
    insured = [max(x - 5, 0) for x in damage]
    event = sum(insured)
    ceded = min(max(event - 10, 0), 20)
    return damage, insured, event, ceded, event - ceded

print("Dispersed and concentrated (£000):", spatial((.5, .1)), spatial((.5, .5)))
# Check the changed-intensity scenario too.
assert spatial((.5, .1)) == ([25, 5], [20, 0], 20, 10, 10)
assert spatial((.5, .5)) == ([25, 25], [20, 20], 40, 20, 20)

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
old_factor, new_factor = 1.25, 1.50
old_cl, new_cl = incurred * old_factor, incurred * new_factor
old_bf = incurred + prior * (1 - 1 / old_factor)
new_bf = incurred + prior * (1 - 1 / new_factor)
estimates = {"old CL": old_cl, "old BF": old_bf, "new CL": new_cl, "new BF": new_bf}
remaining = {method: value - paid for method, value in estimates.items()}
omitted_case = unpaid - ibnr
print("Ultimate and unpaid (£000):", estimates, remaining)
print("Omitted case (£000):", omitted_case)
assert (old_cl, old_bf, new_cl) == (87.5, 90, 105)
assert isclose(new_bf, 310 / 3, abs_tol=1e-10)
assert (old_cl - paid, old_bf - paid, new_cl - paid) == (47.5, 50, 65)
assert isclose(new_bf - paid, 190 / 3, abs_tol=1e-10)

historical, historical_event, prospective_event = 600, 300, 200
wrong = historical + prospective_event
corrected = historical - historical_event + prospective_event
print("Double-counted and corrected future losses (£000):", wrong, corrected)
assert (wrong, corrected) == (800, 500)

# Separate purpose illustration, £000; not IFRS or regulatory capital.
present_value = 100 / 1.05
resources, requirement = 130 - 100, 25
coverage_ratio = resources / requirement
print('Resources to requirement ratio:', coverage_ratio)

print('Present value, resources and requirement (£000):',
      present_value, resources, requirement)
# Check the separate financial-purpose illustration.
assert isclose(present_value, 2000 / 21, abs_tol=1e-10)
assert resources == 30 and coverage_ratio == 1.2
# sync:end teaching_repairs-second
