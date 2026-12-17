"""Synthetic event years; monetary inputs and results in £000 unless noted."""
from math import isclose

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
    gross = [sum(y) for y in years]
    ceded = [sum(recovery(x) for x in y) for y in years]
    net = [g - c for g, c in zip(gross, ceded)]
    maximum = [max(y, default=0) for y in years]
    mean_gross, mean_ceded, mean_net = (sum(x) / 5 for x in (gross, ceded, net))
    gross_rate = (315 + mean_gross) / .70
    net_rate = (315 + mean_net + 110) / .70
    return years, gross, ceded, net, maximum, gross_rate, net_rate

base = calculate(1000)
assert base[:5] == ([[], [100], [300], [200, 200], [250]],
                    [0, 100, 300, 400, 250], [0, 0, 150, 200, 150],
                    [0, 100, 150, 200, 100], [0, 100, 300, 200, 250])
assert [recovery(x) for x in (50, 100, 200, 250, 300)] == [0, 0, 100, 150, 150]
assert recovery(sum(base[0][3])) == 150 != base[2][3]  # wrong annual application
occ, agg = base[4], base[1]
assert sum(x > 200 for x in occ) == 2 and sum(x > 200 for x in agg) == 3
assert sum(x >= 200 for x in occ) == 3 and sum(x >= 200 for x in agg) == 3
assert sum(x > 0 for x in agg) == 4 and sum(x >= 0 for x in agg) == 5
assert isclose(base[5], 750) and isclose(base[6], 5350 / 7)
assert max(base[3]) == 200 and max(base[3]) - sum(base[3]) / 5 == 90
higher = calculate(1100)
assert all(isclose(a, b) for a, b in zip(higher[1], [0, 110, 330, 440, 275]))
assert all(isclose(a, b) for a, b in zip(higher[2], [0, 10, 150, 240, 150]))
assert isclose(higher[5], 780) and isclose(higher[6], 780)
assert isclose(max(higher[3]), 200) and isclose(max(higher[3]) - sum(higher[3]) / 5, 79)
# Hand-counted steps: counts out of five years, including the zero-event year.
thresholds = [0, 100, 110, 200, 220, 250, 275, 300, 330, 400, 440]
def steps(values, inclusive=False):
    return [sum(x >= t if inclusive else x > t for x in values) for t in thresholds]
assert steps(base[4]) == [4, 3, 3, 2, 2, 1, 1, 0, 0, 0, 0]
assert steps(base[1]) == [4, 3, 3, 3, 3, 2, 2, 1, 1, 0, 0]
assert steps(base[4], True) == [5, 4, 3, 3, 2, 2, 1, 1, 0, 0, 0]
assert steps(base[1], True) == [5, 4, 3, 3, 3, 3, 2, 2, 1, 1, 0]
assert steps(higher[4]) == [4, 4, 3, 3, 2, 2, 1, 1, 0, 0, 0]
assert steps(higher[1]) == [4, 4, 3, 3, 3, 3, 2, 2, 1, 1, 0]
assert steps(higher[4], True) == [5, 4, 4, 3, 3, 2, 2, 1, 1, 0, 0]
assert steps(higher[1], True) == [5, 4, 4, 3, 3, 3, 3, 2, 2, 1, 1]
print('thresholds (£000):', thresholds)
for label, scenario in [('base', base), ('higher', higher)]:
    print(label, 'strict occurrence/aggregate:', steps(scenario[4]), steps(scenario[1]))
    print(label, 'inclusive occurrence/aggregate:', steps(scenario[4], True), steps(scenario[1], True))
print('base gross, ceded, net annual:', base[1:4])
print('gross/net rate (£ per policy-year):', base[5:7])
print('higher-value gross, ceded, net annual:', higher[1:4])
print('higher-value gross/net rate (£ per policy-year):', higher[5:7])

# Nearest-rank 80% annual aggregate quantile, five equally weighted years.
gross_q = sorted(base[1])[3]
net_q = sorted(base[3])[3]
assert (gross_q, net_q) == (300, 150)
assert (gross_q - sum(base[1]) / 5, net_q - sum(base[3]) / 5) == (90, 40)
print('80% gross/net quantile and excess over mean:', gross_q, net_q, 90, 40)
