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

proportions = comparison.set_index("threshold") / len(base_annual)
print("Exceedance proportions:\n", proportions.to_string())
print("Exceedance counts by threshold (£000):")
print(comparison.to_string(index=False))

pricing = pd.DataFrame([
    base_annual[["gross", "ceded"]].mean(),
    revised_annual[["gross", "ceded"]].mean(),
], index=["base", "revised"])
pricing["retained"] = pricing.gross - pricing.ceded
ordinary_allowance, treaty_cost, loss_share = 315, 110, .70
pricing["gross_rate"] = (ordinary_allowance + pricing.gross) / loss_share
pricing["net_rate"] = (ordinary_allowance + pricing.retained + treaty_cost) / loss_share
print("Annual means (£000) and prices (£ per policy-year):\n", pricing)

# Wilson interval for a hypothetical iid Bernoulli sample: k=3, n=5, z=1.96.
n = 5
k = 3
z = 1.96
p = k / n
centre = (p + z*z / (2*n)) / (1 + z*z/n)
half = z * sqrt(p*(1-p)/n + z*z/(4*n*n)) / (1 + z*z/n)

interval = (centre - half, centre + half)
print("Wilson centre, half-width and interval:", centre, half, interval)
assert .230 < centre-half < .232 and .882 < centre+half < .883

# sync:end model-peril
# sync:begin model-decision
# Historical allocation at 31 December. Only the event selection changes.
portfolio_ultimate, portfolio_paid = 600, 400
event_paid, event_case = 200, 50
allocation = pd.DataFrame({"event_ultimate": [300, 240]}, index=["base", "alternative"])
allocation["event_unpaid"] = allocation.event_ultimate - event_paid
allocation["development"] = allocation.event_unpaid - event_case
allocation["ordinary_ultimate"] = portfolio_ultimate - allocation.event_ultimate
allocation["ordinary_paid"] = portfolio_paid - event_paid
allocation["ordinary_unpaid"] = allocation.ordinary_ultimate - allocation.ordinary_paid
allocation["gross_unpaid"] = allocation.event_unpaid + allocation.ordinary_unpaid
allocation["recovery"] = allocation.event_ultimate.map(recovery)
allocation["already_in_layer"] = recovery(event_paid)
allocation["future_recovery"] = allocation.recovery - allocation.already_in_layer
# No collection yet. The paid layer is still part of the receivable.
allocation["event_net_unpaid"] = allocation.event_unpaid - allocation.recovery
allocation["net_paid"] = portfolio_paid
allocation["net_ultimate"] = portfolio_ultimate - allocation.recovery
allocation["net_unpaid"] = allocation.event_net_unpaid + allocation.ordinary_unpaid
print("Historical allocation (£000):\n", allocation.T)
print("Event paid and case (£000):", event_paid, event_case)
assert (allocation.gross_unpaid == portfolio_ultimate - portfolio_paid).all()
assert (allocation.net_unpaid == allocation.net_ultimate - allocation.net_paid).all()

# On 1 February the £10,000 C2 payment reduces the £1 million opening cash.
c2_payment = 10
paid = portfolio_paid + c2_payment
original_case = 100
c2_case = 30
incurred = paid + original_case + c2_case
factor = 1.1
event_ultimate = allocation.loc["base", "event_ultimate"]
ultimate = incurred * factor
unpaid = ultimate - paid
ordinary_base = ultimate - event_ultimate
ordinary_paid = paid - event_paid
ordinary_unpaid = ordinary_base - ordinary_paid
event_unpaid = event_ultimate - event_paid
ordinary = ordinary_base * 1.05
# Reuse the prospective catalogue, separate from the historical event.
gross_cost = ordinary + base_annual.gross.mean()
cost = gross_cost - base_annual.ceded.mean() + treaty_cost  # include treaty premium
# For 1,000 policy-years, £000 of premium equals £ per policy-year numerically.
gross_rate = gross_cost / loss_share
rate = cost / loss_share
expense = rate * .25
opening_cash = 1000 - c2_payment
receivable = recovery(event_ultimate)
other = 300
retained = base_annual.gross - base_annual.ceded
stress = retained.max() - retained.mean()
print("Paid, incurred, cash, event and ordinary unpaid (£000):",
      paid, incurred, opening_cash, event_unpaid, ordinary_unpaid)
print("Ordinary base, trended, net cost, expense and stress (£000):",
      ordinary_base, ordinary, cost, expense, stress)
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

# Fixed checks for the original catalogue, allocation and cash scenarios.
assert base_annual.loc[1, 'gross'] == 0
assert base.loc[base['year'] == 4, 'loss'].tolist() == [200, 200]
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
assert allocation.net_unpaid.tolist() == [50, 60]
assert allocation.development.tolist() == [50, -10]
assert isclose(event_unpaid + ordinary_unpaid, unpaid)
assert isclose(february.loc["full", "net_unpaid"], 34) and isclose(gross_rate, 741)
assert isclose(february.loc["reduced", "net_unpaid"], 64)
assert isclose(ultimate, 594) and isclose(unpaid, 184) and isclose(ordinary, 308.7)
assert isclose(cost, 528.7) and isclose(rate, 5287 / 7)
assert isclose(february.loc["full", "surplus"], 84527 / 140)
assert isclose(february.loc["reduced", "surplus"], 80327 / 140)
assert february.loc["full", "trigger_gap"] == 0
assert isclose(february.loc["reduced", "trigger_gap"], 873 / 140)

# Explicitly simplified remaining-coverage and investment illustrations.
unearned_premium, deferred_cost = 90, 0
costs = pd.Series([100, 80], name="expected_cost")
provision = (costs - (unearned_premium - deferred_cost)).clip(lower=0)
asset, payment = 100, 104
rates = pd.Series([.05, .03], name="rate")
future_values = asset * (1 + rates)
balances = future_values - payment
print("Simple provisions (£000):", provision.tolist())
print("Asset values and balances after payment (£000):",
      future_values.tolist(), balances.tolist())
assert provision.tolist() == [10, 0]
assert future_values.tolist() == [105, 103] and balances.tolist() == [1, -1]
# sync:end model-decision
