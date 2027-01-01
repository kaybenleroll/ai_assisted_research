# sync:begin risk-recovery
"""Synthetic dated cash and liability comparisons, amounts £000 unless noted."""
# A recoverable and available cash serve different purposes in a liquidity decision.

from datetime import date
from math import isclose as _isclose

import pandas as pd

def isclose(a, b, abs_tol=1e-8):
    return _isclose(a, b, rel_tol=0, abs_tol=abs_tol)

# Historical 2024 accident year at 31 December 2024, loss-only.
paid = 400
incurred = 500
ultimate = 600
prior = 650
cdf = 1.2
bf = incurred + prior * (1 - 1 / cdf)
# The first 50 C1 records share the event. Each has 4 paid and 1 in case.
event_paid, event_case, event_ultimate = 50 * 4, 50 * 1, 300

assert 0 <= event_paid <= event_ultimate <= ultimate and event_case >= 0
recover = min(max(event_ultimate - 100, 0), 150)
# Subtract paid claims first; a recoverable reduces net unpaid, not gross.
gross_unpaid = ultimate - paid
collected = 0
receivable = recover - collected
net_unpaid = gross_unpaid - receivable
net_paid = paid - collected
net_ultimate = ultimate - recover
event_development = event_ultimate - event_paid - event_case
event_net_unpaid = event_ultimate - event_paid - receivable
ordinary_unpaid = gross_unpaid - (event_ultimate - event_paid)
print("Net paid, ultimate, event development, event and ordinary unpaid (£000):",
      net_paid, net_ultimate, event_development, event_net_unpaid, ordinary_unpaid)

print('BF ultimate and unpaid (£000):', bf, bf - paid)
print('Gross unpaid, recoverable and net unpaid (£000):',
      gross_unpaid, receivable, net_unpaid)

# sync:end risk-recovery
# sync:begin risk-cash
# Nominal scenario cash, not an accounting or regulatory valuation.
opening_cash, other_liability = 1000, 300
# Compare assets and liabilities at the same valuation date before applying stresses.
opening_surplus = opening_cash + receivable - gross_unpaid - other_liability
print("Opening surplus (£000):", opening_surplus)

# For the recovery shortfall, hold future cost and stress fixed.
def cash_scenario(net_rate, future_cost, stress_increment, recovery_cash=receivable):
    premium = net_rate * 1000 / 1000  # 1,000 policy-years; pounds to £000
    expenses = premium * .25
    base = (opening_cash - gross_unpaid + recovery_cash + premium
            - expenses - future_cost)
    stress = base - stress_increment
    return {"premium": premium, "expenses": expenses, "base_cash": base,
            "stressed_cash": stress, "stressed_surplus": stress - other_liability}

# Use the earlier pricing inputs for this frozen snapshot.
ordinary_cost, treaty_cost = 315, 110
retained_mean, higher_mean, worst_retained = 110, 121, 200
base_cost = ordinary_cost + retained_mean + treaty_cost
base_stress = worst_retained - retained_mean
base = cash_scenario(base_cost / .70, base_cost, base_stress)

# Sensitivity: only £120k recovery collected; assumptions otherwise fixed.
reduced_receipt = 120
shortfall = cash_scenario(base_cost / .70, base_cost, base_stress, reduced_receipt)
reduced_net_unpaid = gross_unpaid - reduced_receipt
lost_receipt = receivable - reduced_receipt
print("Reduced net unpaid and lost recovery (£000):", reduced_net_unpaid, lost_receipt)

# Higher insured-value event catalogue: expected cost £546k; stress increment £79k.
higher_cost = ordinary_cost + higher_mean + treaty_cost
higher_stress = worst_retained - higher_mean
higher = cash_scenario(higher_cost / .70, higher_cost, higher_stress)

scenarios = pd.DataFrame.from_dict({"base": base, "shortfall": shortfall,
                                    "higher": higher}, orient="index")

print('Cash scenarios (£000):')
print(scenarios.to_string())
print("Costs and incremental stresses (£000):", base_cost, base_stress, higher_cost, higher_stress)

surpluses = scenarios["stressed_surplus"]
# Management trigger is hypothetical and applies to stressed closing surplus.
trigger = 580
trigger_margins = surpluses - trigger
print("Margins above trigger (£000):", trigger_margins)
print('Trigger gaps (£000):', base["stressed_surplus"] - trigger,
      trigger - shortfall["stressed_surplus"])

# Fixed checks for the original historical allocation and cash scenarios.
assert event_development == 50
assert (gross_unpaid, recover, receivable, net_unpaid) == (200, 150, 150, 50)
assert isclose(bf, 1825 / 3) and isclose(bf - paid, 625 / 3)
assert opening_surplus == 650
assert all(isclose(a, b, abs_tol=1e-8) for a, b in zip(
    base.values(), [5350 / 7, 2675 / 14, 13835 / 14, 12575 / 14, 8375 / 14]))
assert reduced_net_unpaid == 80
assert isclose(shortfall["stressed_surplus"], base["stressed_surplus"] - 30)
assert all(
    isclose(a, b, abs_tol=1e-8) for a, b in zip(higher.values(), [780,195,989,910,610])
)
assert surpluses["shortfall"] < surpluses["base"]
assert base["stressed_surplus"] > trigger and shortfall["stressed_surplus"] < trigger
assert isclose(base["stressed_surplus"] - trigger, 255 / 14)
assert isclose(trigger - shortfall["stressed_surplus"], 165 / 14)
# sync:end risk-cash
# sync:begin risk-liquidity
# Separate liquidity vignette, not a component of the preceding cash scenario.
claim_date = date(2025, 6, 1)
maturity_date = date(2025, 7, 1)
liquid_cash, claim_due, maturing_asset = 20, 50, 100

assert claim_date < maturity_date and maturing_asset > claim_due
liquidity_gap = max(claim_due - liquid_cash, 0)
sale_proceeds_fraction = .98
sale_principal = liquidity_gap / sale_proceeds_fraction

sale_proceeds = sale_principal * sale_proceeds_fraction
sale_discount = sale_principal - sale_proceeds
print("Sale proceeds and discount (£000):", sale_proceeds, sale_discount)
print('Liquidity gap and asset sale principal (£000):', liquidity_gap, sale_principal)

assert liquidity_gap == 30 and isclose(sale_principal, 1500 / 49)
assert isclose(sale_principal * sale_proceeds_fraction, liquidity_gap)
assert isclose(sale_principal - liquidity_gap, 30 / 49)
# Separate time-value and remaining-coverage illustrations, not IFRS 17 measures.
pv = 100 / 1.05
future_premium, future_cost = 90, 100

print('One-year present value and simple coverage shortfall (£000):',
      pv, future_cost - future_premium)

assert isclose(pv, 2000 / 21) and future_cost - future_premium == 10
# sync:end risk-liquidity
