"""Mix costs and rates in £ per earned policy-year. Reserves in £000."""
# Portfolio mix and reserving method can change the aggregate for different reasons.

from math import isclose

import pandas as pd

segments = pd.DataFrame({"segment": ["A", "B"],
                         "old_weight": [.8, .2], "new_weight": [.2, .8],
                         "cost": [100, 300], "rate": [150, 350]})

def weighted_average(weight_column, value_column):
    return (segments[weight_column] * segments[value_column]).sum()

old_cost = weighted_average('old_weight', 'cost')
new_cost = weighted_average('new_weight', 'cost')
old_rate = weighted_average('old_weight', 'rate')
new_rate = weighted_average('new_weight', 'rate')
# Trend the new mix cost before loading for expenses and margin.
future_cost = new_cost * 1.05
indication = future_cost / .75
change = indication / new_rate - 1

print('Mix costs and rates (£ per earned policy-year):',
      old_cost, new_cost, old_rate, new_rate)
print('Future cost, indicated rate and change:', future_cost, indication, change)

assert (old_cost, new_cost, old_rate, new_rate, future_cost) == (140, 260, 190, 310, 273)
assert indication == 364 and isclose(change, 54 / 310, abs_tol=1e-12)
# Reverse the mix; neither segment changes.
assert weighted_average('new_weight', 'cost') == 260
assert weighted_average('old_weight', 'cost') == 140
assert isclose((future_cost / new_rate) / .75 - 1, change, abs_tol=1e-12)


# Separately, compare paid and incurred development for the same cohort.
older_paid = (40, 80)
older_incurred = (80, 100)
paid = 30
incurred = 90
prior = 100
# Compare the projections before selecting an ultimate.
paid_factor = older_paid[1] / older_paid[0]
incurred_factor = older_incurred[1] / older_incurred[0]
# At 24 months, the older case balance of 20 is assumed paid in full later.
paid_tail = older_incurred[1] / older_paid[1]
paid_at_24 = paid * paid_factor
paid_ultimate = paid_at_24 * paid_tail
print("Paid at 24 months (£000), paid tail:", paid_at_24, paid_tail)
assert paid_at_24 == 60 and paid_tail == 1.25
assert older_incurred[1] - older_paid[1] == 20
assert paid_ultimate - incurred == -15

incurred_ultimate = incurred * incurred_factor
case = incurred - paid
bf_ultimate = incurred + prior * (1 - 1 / incurred_factor)
revised_ultimate = incurred * 1.20

print('Paid, incurred and BF ultimates (£000):',
      paid_ultimate, incurred_ultimate, bf_ultimate)

print('Revised ultimate (£000):', revised_ultimate)

assert (paid_factor, incurred_factor) == (2, 1.25)
assert (case, paid_ultimate, incurred_ultimate, bf_ultimate,
        revised_ultimate) == (60, 75, 112.5, 110, 108)
assert (paid_ultimate - paid, incurred_ultimate - paid,
        bf_ultimate - paid, revised_ultimate - paid) == (45, 82.5, 80, 78)
assert paid_ultimate - paid < case  # investigate, do not automatically select
