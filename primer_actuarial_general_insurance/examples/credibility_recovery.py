"""Illustrative exact sampling and recovery timing; money is £000 unless noted."""
from datetime import date
from math import isclose

# Loss costs in pounds per policy-year, two equally likely samples per population.
def comparison(outcomes, truth, complement=400, weight=.25):
    blended = [weight * x + (1 - weight) * complement for x in outcomes]
    mean = sum(blended) / len(blended)
    variance = sum((x - mean) ** 2 for x in blended) / len(blended)
    mse = sum((x - truth) ** 2 for x in blended) / len(blended)
    return blended, mean, variance, mse

heterogeneous = comparison([0, 1200], 600)
homogeneous = comparison([0, 800], 400)
assert heterogeneous == ([300, 600], 450, 22500, 45000)
assert [(x - 450) ** 2 for x in heterogeneous[0]] == [22500, 22500]
assert [(x - 600) ** 2 for x in heterogeneous[0]] == [90000, 0]
assert homogeneous == ([300, 500], 400, 10000, 10000)
assert sum((x - 600) ** 2 for x in [0, 1200]) / 2 == 360000
assert sum((x - 400) ** 2 for x in [0, 800]) / 2 == 160000
assert heterogeneous[3] == heterogeneous[2] + (heterogeneous[1] - 600) ** 2
# Dated, loss-only cash vignette, not a financial-reporting measurement.
valuation = date(2024, 12, 31)
payment_date = date(2025, 6, 1)
horizon = date(2025, 12, 31)
late_receipt = date(2026, 3, 1)
assert valuation < payment_date <= horizon < late_receipt
opening_cash, gross_unpaid = 1000, 200

def position(recoverable, receipt_date, as_of):
    assert 0 <= recoverable <= gross_unpaid and valuation <= as_of
    paid = gross_unpaid if as_of >= payment_date else 0
    collected = recoverable if as_of >= receipt_date else 0
    return opening_cash - paid + collected, recoverable - collected, gross_unpaid - paid

opening_base = position(150, horizon, valuation)
opening_delayed = position(140, late_receipt, valuation)
assert opening_base == (1000, 150, 200) and opening_delayed == (1000, 140, 200)
assert opening_base[0] + opening_base[1] - opening_base[2] == 950
assert opening_delayed[0] + opening_delayed[1] - opening_delayed[2] == 940
base = position(150, horizon, horizon)
delayed = position(140, late_receipt, horizon)
settled = position(140, late_receipt, late_receipt)
assert base == (950, 0, 0) and delayed == (800, 140, 0)
assert settled == (940, 0, 0)
assert sum(base) - sum(delayed) == 10
assert isclose(delayed[0] + delayed[1], settled[0] + settled[1])
print('heterogeneous and homogeneous blends:', heterogeneous, homogeneous)
print('cash, receivable, unpaid at horizon and later:', base, delayed, settled)
