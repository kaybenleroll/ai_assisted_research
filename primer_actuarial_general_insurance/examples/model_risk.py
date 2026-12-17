"""Synthetic omitted-peril and updated-cohort examples; £000 unless noted."""
from math import sqrt, isclose

import pandas as pd

def recovery(x):
    return min(max(x - 100, 0), 150)

base = [[], [100], [300], [200, 200], [250]]
# A stipulated omitted peril adds a separate 150 event in the second year.
revised = [[], [100, 150], [300], [200, 200], [250]]
def summary(years):
    events = pd.DataFrame([{"year": year, "loss": loss}
                           for year, losses in enumerate(years) for loss in losses])
    events["ceded"] = (events["loss"] - 100).clip(lower=0, upper=150)
    annual = (events.groupby("year").agg(gross=("loss", "sum"),
              ceded=("ceded", "sum"), maximum=("loss", "max"))
              .reindex(range(len(years)), fill_value=0))
    return annual

base_annual = summary(base)
revised_annual = summary(revised)
bg, bc, bm = (base_annual[col] for col in ("gross", "ceded", "maximum"))
rg, rc, rm = (revised_annual[col] for col in ("gross", "ceded", "maximum"))
assert rg.tolist() == [0,250,300,400,250] and rc.tolist() == [0,50,150,200,150]
assert sum(bg) / 5 == 210 and sum(bc) / 5 == 100
assert sum(rg) / 5 == 240 and sum(rc) / 5 == 110
assert sum(x > 200 for x in bg) == 3 and sum(x > 200 for x in rg) == 4
assert sum(x > 200 for x in bm) == sum(x > 200 for x in rm) == 2
assert isclose((315 + sum(rg) / 5) / .70, 5550 / 7)
assert isclose((315 + (sum(rg)-sum(rc)) / 5 + 110) / .70, 5550 / 7)
# Every distinct annual maximum or aggregate in either event catalogue.
thresholds = [0, 100, 150, 200, 250, 300, 400]
def counts(values, inclusive=False):
    return [sum(x >= t if inclusive else x > t for x in values) for t in thresholds]
assert counts(bm) == [4,3,3,2,1,0,0]
assert counts(bg) == [4,3,3,3,2,1,0]
assert counts(rm) == [4,4,3,2,1,0,0]
assert counts(rg) == [4,4,4,4,2,1,0]
assert counts(bm, True) == [5,4,3,3,2,1,0]
assert counts(bg, True) == [5,4,3,3,3,2,1]
assert counts(rm, True) == [5,4,4,3,2,1,0]
assert counts(rg, True) == [5,4,4,4,4,2,1]
print('breakpoints (£000):', thresholds)
for label, maximum, aggregate in [('base', bm, bg), ('revised', rm, rg)]:
    print(label, 'strict:', counts(maximum), counts(aggregate))
    print(label, 'inclusive:', counts(maximum, True), counts(aggregate, True))
# Wilson interval for a hypothetical iid Bernoulli sample: k=3, n=5, z=1.96.
n, k, z = 5, 3, 1.96
p = k / n
centre = (p + z*z / (2*n)) / (1 + z*z/n)
half = z * sqrt(p*(1-p)/n + z*z/(4*n*n)) / (1 + z*z/n)
assert .230 < centre-half < .232 and .882 < centre+half < .883
# Historical event allocation sensitivity, keeping total ultimate and paid fixed.
assert recovery(300) == 150 and recovery(240) == 140
assert 200 - recovery(240) == 60 and (150 - 140) == 10
# C2 observation on 1 February: prior £10 paid out of the £1,000 opening cash.
paid, incurred, factor, event_ultimate = 410, 540, 1.1, 300
ultimate = incurred * factor; unpaid = ultimate - paid
ordinary = (ultimate - event_ultimate) * 1.05
cost = ordinary + 110 + 110  # retained catastrophe mean and treaty premium
rate = cost / .70  # 1,000 policy-years, £000 and pounds per policy-year
expense = rate * .25
opening_cash, receivable, other, stress = 990, 150, 300, 90
closing = opening_cash - unpaid + receivable + rate - expense - cost - stress - other
assert isclose(ultimate, 594) and isclose(unpaid, 184) and isclose(ordinary, 308.7)
assert isclose(cost, 528.7) and isclose(rate, 5287 / 7)
assert isclose(closing, 84527 / 140) and closing > 580
# Explicitly simplified remaining-coverage and investment illustrations.
claims_expenses, unearned_premium, deferred_cost = 100, 90, 0
provision = max(claims_expenses - (unearned_premium - deferred_cost), 0)
assert provision == 10 and max(80 - (unearned_premium - deferred_cost), 0) == 0
asset = 100
assert asset * 1.05 == 105 and asset * 1.03 == 103
assert asset * 1.05 - 104 == 1 and asset * 1.03 - 104 == -1
print('revised gross/ceded/max:', rg, rc, rm)
print('hypothetical Wilson interval:', centre-half, centre+half)
print('updated ultimate, unpaid, rate, stressed surplus:', ultimate, unpaid, rate, closing)
print('simple provision and future asset values:', provision, 105, 103)
