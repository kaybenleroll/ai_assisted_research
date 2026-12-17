"""Mix, pricing and reserving diagnostic; money in £000 unless stated."""
from math import isclose

import pandas as pd

segments = pd.DataFrame({"segment": ["A", "B"],
                         "old_weight": [.8, .2], "new_weight": [.2, .8],
                         "cost": [100, 300], "rate": [150, 350]})
old_weights, new_weights = segments["old_weight"], segments["new_weight"]
costs, rates = segments["cost"], segments["rate"]
def average(weights, values):
    return sum(w * v for w, v in zip(weights, values))
old_cost, new_cost = average(old_weights, costs), average(new_weights, costs)
old_rate, new_rate = average(old_weights, rates), average(new_weights, rates)
future_cost = average(new_weights, costs * 1.05)
indication = future_cost / .75
change = indication / new_rate - 1
assert (old_cost, new_cost, old_rate, new_rate, future_cost) == (140, 260, 190, 310, 273)
assert indication == 364 and isclose(change, 54 / 310, abs_tol=1e-12)
# Reverse the mix; neither segment changes.
assert average(new_weights, costs) == 260
assert average(old_weights, costs) == 140
assert isclose((future_cost / new_rate) / .75 - 1, change, abs_tol=1e-12)

older_paid = (40, 80); older_incurred = (80, 100)
paid, incurred, prior = 30, 90, 100
paid_factor = older_paid[1] / older_paid[0]
incurred_factor = older_incurred[1] / older_incurred[0]
paid_ultimate = paid * paid_factor
incurred_ultimate = incurred * incurred_factor
case = incurred - paid
bf_ultimate = incurred + prior * (1 - 1 / incurred_factor)
revised_ultimate = incurred * 1.20
assert (paid_factor, incurred_factor) == (2, 1.25)
assert (case, paid_ultimate, incurred_ultimate, bf_ultimate,
        revised_ultimate) == (60, 60, 112.5, 110, 108)
assert (paid_ultimate - paid, incurred_ultimate - paid,
        bf_ultimate - paid, revised_ultimate - paid) == (30, 82.5, 80, 78)
assert paid_ultimate - paid < case  # investigate, do not automatically select
print('mix costs and rates:', old_cost, new_cost, old_rate, new_rate)
print('future cost, indication, change:', future_cost, indication, change)
print('ultimate (£000):', paid_ultimate, incurred_ultimate,
      bf_ultimate, revised_ultimate)
