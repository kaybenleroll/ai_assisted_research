"""Synthetic portfolio, pounds and policy-years; not a commercial quote."""
# Keep the observed portfolio separate from the treaty and pricing assumptions.

from math import isclose

import pandas as pd

# Portfolio inputs: money in pounds, exposure in policy-years.
exposure = 1000
claims = 100
incurred = 500000
paid = 400000
factor = 1.2
event_ultimate = 300000
trend = 0.05

# Reinsurance and pricing assumptions.
retention = 100000
limit = 150000
treaty_cost = 110000
expense = 0.25
margin = 0.05
historical_premium = 700000
on_level_factor = 1.10

assert exposure > 0 and claims > 0 and 0 <= expense + margin < 1

# Develop past claims and isolate ordinary losses.
ultimate = incurred * factor
frequency = claims / exposure
severity = ultimate / claims
# Replace the historical event with the prospective allowance to avoid double counting.
historical_ordinary = ultimate - event_ultimate
ordinary = historical_ordinary * (1 + trend)

# Apply the occurrence treaty to each event before grouping by year.
events = pd.DataFrame({"year": [2, 3, 4, 4, 5],
                       "gross": [100000, 300000, 200000, 200000, 250000]})
events["ceded"] = (events["gross"] - retention).clip(lower=0, upper=limit)
# Preserve the empty year so the event mean uses all five years.
annual = (events.groupby("year", as_index=True)[["gross", "ceded"]].sum()
          .reindex(range(1, 6), fill_value=0))
annual["net"] = annual["gross"] - annual["ceded"]

print('Annual event losses by year (pounds):')
print(annual)

# Build rates from ordinary losses, event losses and treaty cost.
mean_gross = annual['gross'].mean()
mean_ceded = annual['ceded'].mean()
gross_loss = ordinary + mean_gross
mean_retained = mean_gross - mean_ceded
net_loss = ordinary + mean_retained + treaty_cost
net_excess = net_loss - gross_loss
loss_share = 1 - expense - margin
# Losses use the share of premium left after expense and margin.
gross_rate = gross_loss / exposure / loss_share
net_rate = net_loss / exposure / loss_share
on_level = historical_premium * on_level_factor
indicated_premium = gross_rate * exposure
rate_change = indicated_premium / on_level - 1
loss_ratio = gross_loss / on_level
ratio_change = loss_ratio / loss_share - 1

print("Frequency, severity (£), historical pure premium (£):",
      frequency, severity, frequency * severity)
print("Historical ordinary losses (£):", historical_ordinary)
print("Annual gross, ceded and retained means (£):", mean_gross, mean_ceded, mean_retained)
print("Gross and net bases and excess (£):", gross_loss, net_loss, net_excess)
print("Loss share, projected loss ratio and indicated change:", loss_share, loss_ratio, ratio_change)
print("On-level and indicated premiums (£):", on_level, indicated_premium)

print(f"Developed ultimate: £{ultimate:,.0f}")
print(f"Trended ordinary losses: £{ordinary:,.0f}")
print(f"Gross rate per policy-year: £{gross_rate:,.2f}")
print(f"Net rate per policy-year: £{net_rate:,.2f}")

# Verify the event table against the hand-calculated case.
assert annual.loc[1, 'gross'] == 0
assert events.loc[events['year'] == 4, 'gross'].tolist() == [200000, 200000]
assert annual['gross'].tolist() == [0, 100000, 300000, 400000, 250000]
assert events['gross'].max() == 300000
assert annual['gross'].max() == 400000 and annual['net'].max() == 200000
assert annual['net'].max() - annual['net'].mean() == 90000
# Hand-derived benchmarks in pounds, policy-years and proportions.
expected = [600000, .1, 6000, 315000, 210000, 100000,
            750, 5350 / 7, 770000, -2 / 77]
actual = [ultimate, frequency, severity, ordinary, mean_gross, mean_ceded,
          gross_rate, net_rate, on_level, rate_change]

assert all(isclose(a, b, rel_tol=1e-10, abs_tol=1e-8)
           for a, b in zip(actual, expected))
assert (gross_loss, net_loss, net_excess) == (525000, 535000, 10000)
assert isclose(ratio_change, rate_change)
assert isclose(on_level * (1 + ratio_change), indicated_premium)
assert isclose(frequency * severity, ultimate / exposure)
assert paid <= incurred <= ultimate and event_ultimate <= ultimate
assert min(max(50000 - retention, 0), limit) == 0
assert min(max(200000 - retention, 0), limit) == 100000
assert min(max(300000 - retention, 0), limit) == limit
