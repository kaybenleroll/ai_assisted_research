#!/usr/bin/env python3
"""Independent arithmetic checks for the illustrative primer values."""
from math import exp, log

def near(actual, expected, tolerance=0.00006):
    assert abs(actual - expected) < tolerance, (actual, expected)

rate = 2 / (200 + 700 + 8 * 1000)
near(exp(-rate * 1000), .7987, .001)
pump = exp(-.0001 * 1000)
parallel = 1 - (1 - pump) ** 2
near(pump, .9048)
near(parallel, .9909)
near(parallel * .98, .9711)
near(500 / 505, .9901)
near(.0001 * 100 / 2, .005)
near(-log(.05) / 10000, .0003, .000001)
near(exp(log(.05) / 10), .7411)
near(.005 + .995 * .01, .01495)
near(.95 * (1 - (1 - .9)**2), .9405)
for loss, expected in [(100000, [8000, 6000, 5500, 5700]), (50000, [4000, 4000, 4500, 3950])]:
    totals = [p * loss + c for p, c in zip([.08, .04, .02, .035], [0, 2000, 3500, 2200])]
    assert totals == expected, totals
print('All illustrative arithmetic checks passed.')
