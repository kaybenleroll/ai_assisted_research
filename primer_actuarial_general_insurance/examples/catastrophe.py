"""Synthetic event years; monetary inputs and results in £000 unless noted."""
from math import isclose

import pandas as pd

def recovery(loss):
    if loss < 0:
        raise ValueError('loss cannot be negative')
    return min(max(loss - 100, 0), 150)

def catalogue(value):
    if value < 0:
        raise ValueError('insured value cannot be negative')
    rows = [(1, .2), (2, .6), (3, .4), (3, .4), (4, .5)]
    years = [[] for _ in range(5)]
    for year, susceptibility in rows:
        years[year].append(round(value * .5 * susceptibility, 8))
    return years

def calculate(value):
    years = catalogue(value)
    events = pd.DataFrame([
        {"year": year, "gross": loss}
        for year, losses in enumerate(years) for loss in losses
    ])
    events["ceded"] = (events["gross"] - 100).clip(lower=0, upper=150)
    annual = (events.groupby("year").agg(gross=("gross", "sum"),
              ceded=("ceded", "sum"), maximum=("gross", "max"))
              .reindex(range(5), fill_value=0))
    annual["net"] = annual["gross"] - annual["ceded"]
    gross, ceded, net, maximum = (annual[col].tolist()
                                  for col in ("gross", "ceded", "net", "maximum"))
    mean_gross, mean_ceded, mean_net = annual[["gross", "ceded", "net"]].mean()
    gross_rate = (315 + mean_gross) / .70
    net_rate = (315 + mean_net + 110) / .70
    return {"years": years, "gross": gross, "ceded": ceded, "net": net,
            "maximum": maximum, "gross_rate": gross_rate, "net_rate": net_rate}

base = calculate(1000)
assert base["years"] == [[], [100], [300], [200, 200], [250]]
assert base["gross"] == [0, 100, 300, 400, 250]
assert base["ceded"] == [0, 0, 150, 200, 150]
assert base["net"] == [0, 100, 150, 200, 100]
assert base["maximum"] == [0, 100, 300, 200, 250]
assert [recovery(x) for x in (50, 100, 200, 250, 300)] == [0, 0, 100, 150, 150]
assert recovery(sum(base["years"][3])) == 150 != base["ceded"][3]  # wrong annual application
occ, agg = base["maximum"], base["gross"]
assert sum(x > 200 for x in occ) == 2 and sum(x > 200 for x in agg) == 3
assert sum(x >= 200 for x in occ) == 3 and sum(x >= 200 for x in agg) == 3
assert sum(x > 0 for x in agg) == 4 and sum(x >= 0 for x in agg) == 5
assert isclose(base["gross_rate"], 750) and isclose(base["net_rate"], 5350 / 7)
assert max(base["net"]) == 200 and max(base["net"]) - sum(base["net"]) / 5 == 90
higher = calculate(1100)
assert all(isclose(a, b) for a, b in zip(higher["gross"], [0, 110, 330, 440, 275]))
assert all(isclose(a, b) for a, b in zip(higher["ceded"], [0, 10, 150, 240, 150]))
assert isclose(higher["gross_rate"], 780) and isclose(higher["net_rate"], 780)
assert isclose(max(higher["net"]), 200) and isclose(max(higher["net"]) - sum(higher["net"]) / 5, 79)
# Hand-counted steps: counts out of five years, including the zero-event year.
thresholds = [0, 100, 110, 200, 220, 250, 275, 300, 330, 400, 440]
def steps(values, inclusive=False):
    return [sum(x >= t if inclusive else x > t for x in values) for t in thresholds]
assert steps(base["maximum"]) == [4, 3, 3, 2, 2, 1, 1, 0, 0, 0, 0]
assert steps(base["gross"]) == [4, 3, 3, 3, 3, 2, 2, 1, 1, 0, 0]
assert steps(base["maximum"], True) == [5, 4, 3, 3, 2, 2, 1, 1, 0, 0, 0]
assert steps(base["gross"], True) == [5, 4, 3, 3, 3, 3, 2, 2, 1, 1, 0]
assert steps(higher["maximum"]) == [4, 4, 3, 3, 2, 2, 1, 1, 0, 0, 0]
assert steps(higher["gross"]) == [4, 4, 3, 3, 3, 3, 2, 2, 1, 1, 0]
assert steps(higher["maximum"], True) == [5, 4, 4, 3, 3, 2, 2, 1, 1, 0, 0]
assert steps(higher["gross"], True) == [5, 4, 4, 3, 3, 3, 3, 2, 2, 1, 1]
print('thresholds (£000):', thresholds)
for label, scenario in [('base', base), ('higher', higher)]:
    print(label, 'strict occurrence/aggregate:', steps(scenario["maximum"]), steps(scenario["gross"]))
    print(label, 'inclusive occurrence/aggregate:', steps(scenario["maximum"], True), steps(scenario["gross"], True))
print('base gross, ceded, net annual:', [base[name] for name in ("gross", "ceded", "net")])
print('gross/net rate (£ per policy-year):', [base[name] for name in ("gross_rate", "net_rate")])
print('higher-value gross, ceded, net annual:', [higher[name] for name in ("gross", "ceded", "net")])
print('higher-value gross/net rate (£ per policy-year):', [higher[name] for name in ("gross_rate", "net_rate")])

# Nearest-rank 80% annual aggregate quantile, five equally weighted years.
gross_q = sorted(base["gross"])[3]
net_q = sorted(base["net"])[3]
assert (gross_q, net_q) == (300, 150)
assert (gross_q - sum(base["gross"]) / 5, net_q - sum(base["net"]) / 5) == (90, 40)
print('80% gross/net quantile and excess over mean:', gross_q, net_q, 90, 40)
