"""Synthetic event years; monetary inputs and results in £000 unless noted."""
# Apply the occurrence treaty to each event before summing losses within a year.

from math import isclose

import pandas as pd

def recovery(loss):
    if loss < 0:
        raise ValueError('loss cannot be negative')
    return min(max(loss - 100, 0), 150)

def catalogue(value):
    if value < 0:
        raise ValueError('insured value cannot be negative')
    events = pd.DataFrame({'year': [2, 3, 4, 4, 5],
                           'susceptibility': [.2, .6, .4, .4, .5]})
    events['gross'] = (value * .5 * events['susceptibility']).round(8)
    return events

def calculate(value):
    events = catalogue(value)
    events["ceded"] = (events["gross"] - 100).clip(lower=0, upper=150)
    annual = (events.groupby("year").agg(gross=("gross", "sum"),
              ceded=("ceded", "sum"), maximum=("gross", "max"))
              .reindex(range(1, 6), fill_value=0))
    annual["net"] = annual["gross"] - annual["ceded"]
    mean_gross, mean_ceded, mean_net = annual[["gross", "ceded", "net"]].mean()
    gross_rate = (315 + mean_gross) / .70
    net_rate = (315 + mean_net + 110) / .70
    return {"events": events, "annual": annual,
            "gross_rate": gross_rate, "net_rate": net_rate}

base = calculate(1000)

# Inspect the annual outcomes before comparing thresholds.

print('Base annual gross, ceded and net losses (£000):')
print(base['annual'])
higher = calculate(1100)

# Hand-counted steps: counts out of five years, including the zero-event year.
# Strict exceedance excludes equality; inclusive counts include it.
thresholds = [0, 100, 110, 200, 220, 250, 275, 300, 330, 400, 440]

def steps(values, inclusive=False):
    return [sum(x >= t if inclusive else x > t for x in values) for t in thresholds]

print('thresholds (£000):', thresholds)
for label, scenario in [('base', base), ('higher', higher)]:
    print(label, 'strict occurrence/aggregate:',
          steps(scenario["annual"]["maximum"]),
          steps(scenario["annual"]["gross"]))
    print(label, 'inclusive occurrence/aggregate:',
          steps(scenario["annual"]["maximum"], True),
          steps(scenario["annual"]["gross"], True))

print('gross/net rate (£ per policy-year):',
      [base[name] for name in ("gross_rate", "net_rate")])
print('higher-value gross, ceded, net annual:', higher["annual"][["gross", "ceded", "net"]])
print('higher-value gross/net rate (£ per policy-year):',
      [higher[name] for name in ("gross_rate", "net_rate")])

# The fourth ordered value is the nearest-rank 80% quantile for five equally weighted years.
gross_q = sorted(base["annual"]["gross"])[3]
net_q = sorted(base["annual"]["net"])[3]

gross_excess = gross_q - base['annual']['gross'].mean()
net_excess = net_q - base['annual']['net'].mean()
print('80% gross/net quantile and excess over mean:',
      gross_q, net_q, gross_excess, net_excess)

# Verify event, annual, exceedance and quantile results against hand values.
occ, agg = base["annual"]["maximum"], base["annual"]["gross"]

assert base['events']['gross'].tolist() == [100, 300, 200, 200, 250]
assert base['annual'].loc[1, 'gross'] == 0  # zero-event year
assert base['events'].loc[base['events']['year'] == 4, 'gross'].tolist() == [200, 200]
assert base["annual"]["gross"].tolist() == [0, 100, 300, 400, 250]
assert base["annual"]["ceded"].tolist() == [0, 0, 150, 200, 150]
assert base["annual"]["net"].tolist() == [0, 100, 150, 200, 100]
assert base["annual"]["maximum"].tolist() == [0, 100, 300, 200, 250]
assert [recovery(x) for x in (50, 100, 200, 250, 300)] == [0, 0, 100, 150, 150]
# Applying the layer once to an annual sum is wrong for this treaty.
assert recovery(base['annual'].loc[4, 'gross']) == 150
assert base['annual'].loc[4, 'ceded'] == 200
assert sum(x > 200 for x in occ) == 2 and sum(x > 200 for x in agg) == 3
assert sum(x >= 200 for x in occ) == 3 and sum(x >= 200 for x in agg) == 3
assert sum(x > 0 for x in agg) == 4 and sum(x >= 0 for x in agg) == 5
assert isclose(base["gross_rate"], 750) and isclose(base["net_rate"], 5350 / 7)
assert max(base["annual"]["net"]) == 200
assert max(base["annual"]["net"]) - sum(base["annual"]["net"]) / 5 == 90
assert all(isclose(a, b) for a, b in zip(higher["annual"]["gross"], [0, 110, 330, 440, 275]))
assert all(isclose(a, b) for a, b in zip(higher["annual"]["ceded"], [0, 10, 150, 240, 150]))
assert isclose(higher["gross_rate"], 780) and isclose(higher["net_rate"], 780)
assert isclose(max(higher["annual"]["net"]), 200)
assert isclose(max(higher["annual"]["net"]) -
               sum(higher["annual"]["net"]) / 5, 79)
assert steps(base["annual"]["maximum"]) == [4, 3, 3, 2, 2, 1, 1, 0, 0, 0, 0]
assert steps(base["annual"]["gross"]) == [4, 3, 3, 3, 3, 2, 2, 1, 1, 0, 0]
assert steps(base["annual"]["maximum"], True) == [5, 4, 3, 3, 2, 2, 1, 1, 0, 0, 0]
assert steps(base["annual"]["gross"], True) == [5, 4, 3, 3, 3, 3, 2, 2, 1, 1, 0]
assert steps(higher["annual"]["maximum"]) == [4, 4, 3, 3, 2, 2, 1, 1, 0, 0, 0]
assert steps(higher["annual"]["gross"]) == [4, 4, 3, 3, 3, 3, 2, 2, 1, 1, 0]
assert steps(higher["annual"]["maximum"], True) == [5, 4, 4, 3, 3, 2, 2, 1, 1, 0, 0]
assert steps(higher["annual"]["gross"], True) == [5, 4, 4, 3, 3, 3, 3, 2, 2, 1, 1]
assert (gross_q, net_q) == (300, 150)
assert (gross_q - sum(base["annual"]["gross"]) / 5,
        net_q - sum(base["annual"]["net"]) / 5) == (90, 40)

# Compare two buffers against the same funded mean, in £000.
annual = base["annual"]
funded = annual.net.mean() + 35
required = net_q - annual.net.mean()
gap = max(net_q - funded, 0)
worst_gap = annual.net.max() - (annual.net.mean() + required)
print("Funding, quantile gap, worst gap after increasing the buffer (£000):",
      funded, gap, worst_gap)
assert (funded, gap, required, worst_gap) == (145, 5, 40, 50)
assert (annual.gross.max(), annual.net.max()) == (400, 200)
