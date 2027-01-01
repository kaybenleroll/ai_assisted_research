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
segments["future_cost"] = segments["cost"] * 1.05
future_cost = weighted_average("new_weight", "future_cost")
print("Current and trended segment costs (£ per earned policy-year):")
print(segments.to_string(index=False))
indication = future_cost / .75
change = indication / new_rate - 1

print('Mix costs and rates (£ per earned policy-year):',
      old_cost, new_cost, old_rate, new_rate)
print('Future cost, indicated rate and change:', future_cost, indication, change)

ratio_change = (future_cost / new_rate) / .75 - 1
print("Loss-ratio change:", ratio_change)
print("Reversed cost and rate transition:", new_cost, old_cost, new_rate, old_rate)
assert segments["future_cost"].tolist() == [105, 315]
assert (old_cost, new_cost, old_rate, new_rate, future_cost) == (140, 260, 190, 310, 273)
assert indication == 364 and isclose(change, 54 / 310, abs_tol=1e-12)
# Reverse the mix; neither segment changes.
assert weighted_average('new_weight', 'cost') == 260
assert weighted_average('old_weight', 'cost') == 140
assert isclose(ratio_change, change, abs_tol=1e-12)


# Separately, compare paid and incurred development for the same cohort.
older = pd.DataFrame({"age": [12, 24], "paid": [40, 80],
                      "incurred": [80, 100]}).set_index("age")
age_12 = older.loc[12]
age_24 = older.loc[24]
paid = 30
incurred = 90
prior = 100
# Compare the projections before selecting an ultimate.
paid_factor = age_24.paid / age_12.paid
incurred_factor = age_24.incurred / age_12.incurred
# At 24 months, the older case balance of 20 is assumed paid in full later.
paid_tail = age_24.incurred / age_24.paid
paid_at_24 = paid * paid_factor
paid_ultimate = paid_at_24 * paid_tail
older_case = age_24.incurred - age_24.paid
print("Age factors, older case (£000), incurred tail:", paid_factor,
      incurred_factor, older_case, 1)
print("Older incurred if case released (£000):", age_24.incurred - older_case)
print("Paid at 24 months (£000), paid tail:", paid_at_24, paid_tail)
incurred_ultimate = incurred * incurred_factor
case = incurred - paid
emerged = 1 / incurred_factor
prior_unemerged = prior * (1 - emerged)
bf_ultimate = incurred + prior_unemerged
revised_ultimate = incurred * 1.20

print('Paid, incurred and BF ultimates (£000):',
      paid_ultimate, incurred_ultimate, bf_ultimate)

print('Revised ultimate (£000):', revised_ultimate)
print("Current case and implied paid-method IBNR (£000):", case, paid_ultimate - incurred)
print("Emerged proportion and remaining prior (£000):", emerged, prior_unemerged)
print("Paid, incurred, BF and revised unpaid (£000):",
      paid_ultimate - paid, incurred_ultimate - paid, bf_ultimate - paid, revised_ultimate - paid)

assert paid_at_24 == 60 and paid_tail == 1.25
assert older_case == 20
assert paid_ultimate - incurred == -15
assert (paid_factor, incurred_factor) == (2, 1.25)
assert (case, paid_ultimate, incurred_ultimate, bf_ultimate,
        revised_ultimate) == (60, 75, 112.5, 110, 108)
assert (paid_ultimate - paid, incurred_ultimate - paid,
        bf_ultimate - paid, revised_ultimate - paid) == (45, 82.5, 80, 78)
assert paid_ultimate - paid < case  # investigate, do not automatically select
