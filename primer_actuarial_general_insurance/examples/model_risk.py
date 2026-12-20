# sync:begin model-peril
"""Synthetic omitted-peril and updated-cohort examples; £000 unless noted."""
# Changing the event catalogue changes the distribution even if the treaty stays fixed.

from math import sqrt, isclose

import pandas as pd

def recovery(x):
    return min(max(x - 100, 0), 150)

base = pd.DataFrame({'year': [2, 3, 4, 4, 5],
                     'loss': [100, 300, 200, 200, 250]})
# Add a separate £150k omitted-peril event to year 2; retain the other events.
revised = pd.concat([base, pd.DataFrame({'year': [2], 'loss': [150]})],
                    ignore_index=True)

def summary(events):
    events = events.assign(ceded=(events['loss'] - 100).clip(lower=0, upper=150))
    return (events.groupby('year').agg(gross=('loss', 'sum'),
            ceded=('ceded', 'sum'), maximum=('loss', 'max'))
            .reindex(range(1, 6), fill_value=0))

base_annual = summary(base)

assert base_annual.loc[1, 'gross'] == 0
assert base.loc[base['year'] == 4, 'loss'].tolist() == [200, 200]
revised_annual = summary(revised)

print('Base annual catalogue (£000):')
print(base_annual)
print('Revised annual catalogue (£000):')
print(revised_annual)
print('Year 2 gross and ceded change (£000):')
print(revised_annual.loc[2, ['gross', 'ceded']] -
      base_annual.loc[2, ['gross', 'ceded']])

# Count each threshold on a named row, retaining both catalogue versions.
thresholds = [0, 100, 150, 200, 250, 300, 400]

def counts(values, inclusive=False):
    return [sum(x >= t if inclusive else x > t for x in values) for t in thresholds]

comparison = pd.DataFrame({"threshold": thresholds})
for label, annual in [("base", base_annual), ("revised", revised_annual)]:
    for measure, column in [("occurrence", "maximum"), ("aggregate", "gross")]:
        comparison[f"{label}_{measure}_strict"] = counts(annual[column])
        comparison[f"{label}_{measure}_inclusive"] = counts(annual[column], True)

print("Exceedance counts by threshold (£000):")
print(comparison.to_string(index=False))

assert revised_annual['gross'].tolist() == [0,250,300,400,250]
assert revised_annual['ceded'].tolist() == [0,50,150,200,150]
assert sum(base_annual['gross']) / 5 == 210 and sum(base_annual['ceded']) / 5 == 100
assert sum(revised_annual['gross']) / 5 == 240 and sum(revised_annual['ceded']) / 5 == 110
assert sum(x > 200 for x in base_annual['gross']) == 3
assert sum(x > 200 for x in revised_annual['gross']) == 4
assert sum(x > 200 for x in base_annual['maximum']) == 2
assert sum(x > 200 for x in revised_annual['maximum']) == 2
assert isclose((315 + sum(revised_annual['gross']) / 5) / .70, 5550 / 7)
assert isclose((315 + (sum(revised_annual['gross']) -
                       sum(revised_annual['ceded'])) / 5 + 110) / .70,
               5550 / 7)

assert counts(base_annual['maximum']) == [4,3,3,2,1,0,0]
assert counts(base_annual['gross']) == [4,3,3,3,2,1,0]
assert counts(revised_annual['maximum']) == [4,4,3,2,1,0,0]
assert counts(revised_annual['gross']) == [4,4,4,4,2,1,0]
assert counts(base_annual['maximum'], True) == [5,4,3,3,2,1,0]
assert counts(base_annual['gross'], True) == [5,4,3,3,3,2,1]
assert counts(revised_annual['maximum'], True) == [5,4,4,3,2,1,0]
assert counts(revised_annual['gross'], True) == [5,4,4,4,4,2,1]
# Wilson interval for a hypothetical iid Bernoulli sample: k=3, n=5, z=1.96.
n = 5
k = 3
z = 1.96
p = k / n
centre = (p + z*z / (2*n)) / (1 + z*z/n)
half = z * sqrt(p*(1-p)/n + z*z/(4*n*n)) / (1 + z*z/n)

assert .230 < centre-half < .232 and .882 < centre+half < .883

# sync:end model-peril
# sync:begin model-decision
# Historical event allocation sensitivity, keeping total ultimate and paid fixed.
assert recovery(300) == 150 and recovery(240) == 140
assert 200 - recovery(240) == 60 and (150 - 140) == 10

# On 1 February the £10,000 C2 payment reduces the £1 million opening cash.
paid = 400 + 10
incurred = paid + 100 + 30
factor = 1.1
event_ultimate = 300
ultimate = incurred * factor
unpaid = ultimate - paid
ordinary = (ultimate - event_ultimate) * 1.05
# Reuse the prospective catalogue, separate from the historical event.
gross_cost = ordinary + base_annual.gross.mean()
cost = gross_cost - base_annual.ceded.mean() + 110  # include treaty premium
# For 1,000 policy-years, £000 of premium equals £ per policy-year numerically.
gross_rate = gross_cost / .70
rate = cost / .70
expense = rate * .25
opening_cash = 1000 - 10
receivable = recovery(event_ultimate)
other = 300
stress = 200 - 110
# Compare full and reduced receipts on the same updated valuation basis.
trigger = 580
receipts = pd.Series({"full": receivable, "reduced": 120})
february = pd.DataFrame({"receipts": receipts})
february["net_unpaid"] = unpaid - receipts
february["surplus"] = (
    opening_cash - february.net_unpaid + rate - expense - cost - stress - other
)
february["trigger_gap"] = (trigger - february.surplus).clip(lower=0)
print("February gross ultimate and gross unpaid (£000):", ultimate, unpaid)
print(f"Gross and net rates (£ per policy-year): {gross_rate:.2f} {rate:.2f}")
print("February receipts, net unpaid, stressed surplus and trigger gap (£000):")
print(february.round(3).to_string())

assert isclose(february.loc["full", "net_unpaid"], 34) and isclose(gross_rate, 741)
assert isclose(february.loc["reduced", "net_unpaid"], 64)
assert isclose(ultimate, 594) and isclose(unpaid, 184) and isclose(ordinary, 308.7)
assert isclose(cost, 528.7) and isclose(rate, 5287 / 7)
assert isclose(february.loc["full", "surplus"], 84527 / 140)
assert isclose(february.loc["reduced", "surplus"], 80327 / 140)
assert february.loc["full", "trigger_gap"] == 0
assert isclose(february.loc["reduced", "trigger_gap"], 873 / 140)

# Explicitly simplified remaining-coverage and investment illustrations.
claims_expenses, unearned_premium, deferred_cost = 100, 90, 0
provision = max(claims_expenses - (unearned_premium - deferred_cost), 0)

assert provision == 10 and max(80 - (unearned_premium - deferred_cost), 0) == 0
asset = 100

assert asset * 1.05 == 105 and asset * 1.03 == 103
assert asset * 1.05 - 104 == 1 and asset * 1.03 - 104 == -1

print('hypothetical Wilson interval:', centre-half, centre+half)
print('simple provision and future asset values:', provision, 105, 103)
# sync:end model-decision
