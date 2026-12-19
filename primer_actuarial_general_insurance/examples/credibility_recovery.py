# sync:begin cred-sampling
"""Illustrative exact sampling and recovery timing; money is £000 unless noted."""
# A credibility estimate and the timing of a recovery answer different questions.

from datetime import date
from math import isclose

import pandas as pd

# Loss costs in pounds per policy-year, two equally likely samples per population.

def comparison(outcomes, truth, complement=400, weight=.25):
    blended = [weight * x + (1 - weight) * complement for x in outcomes]
    mean = sum(blended) / len(blended)
    variance = sum((x - mean) ** 2 for x in blended) / len(blended)
    mse = sum((x - truth) ** 2 for x in blended) / len(blended)
    return {"blended": blended, "mean": mean, "variance": variance, "mse": mse}

heterogeneous = comparison([0, 1200], 600)
homogeneous = comparison([0, 800], 400)

print('Heterogeneous and homogeneous population results:',
      heterogeneous, homogeneous)

assert heterogeneous == {"blended": [300, 600], "mean": 450, "variance": 22500, "mse": 45000}
assert [(x - 450) ** 2 for x in heterogeneous["blended"]] == [22500, 22500]
assert [(x - 600) ** 2 for x in heterogeneous["blended"]] == [90000, 0]
assert homogeneous == {"blended": [300, 500], "mean": 400, "variance": 10000, "mse": 10000}
assert sum((x - 600) ** 2 for x in [0, 1200]) / 2 == 360000
assert sum((x - 400) ** 2 for x in [0, 800]) / 2 == 160000
assert heterogeneous["mse"] == heterogeneous["variance"] + (heterogeneous["mean"] - 600) ** 2

# sync:end cred-sampling
# sync:begin cred-cash
# A separate dated cash vignette: recoverable value is not yet available cash.
# This is a loss-only illustration, not a financial-reporting measurement.
valuation = date(2024, 12, 31)
payment_date = date(2025, 6, 1)
horizon = date(2025, 12, 31)
late_receipt = date(2026, 3, 1)

assert valuation < payment_date <= horizon < late_receipt
opening_cash, gross_unpaid = 1000, 200

# Track cash separately from receivables so receipt timing remains visible.
def position(recoverable, receipt_date, as_of):
    assert 0 <= recoverable <= gross_unpaid and valuation <= as_of
    paid = gross_unpaid if as_of >= payment_date else 0
    collected = recoverable if as_of >= receipt_date else 0
    return {"cash": opening_cash - paid + collected,
            "receivable": recoverable - collected, "unpaid": gross_unpaid - paid}

# A receivable is recognised before it is collected as cash.
opening_base = position(150, horizon, valuation)
opening_delayed = position(140, late_receipt, valuation)

assert tuple(opening_base.values()) == (1000, 150, 200)
assert tuple(opening_delayed.values()) == (1000, 140, 200)
assert opening_base["cash"] + opening_base["receivable"] - opening_base["unpaid"] == 950
assert (
    opening_delayed["cash"] + opening_delayed["receivable"] - opening_delayed["unpaid"] == 940
)
base = position(150, horizon, horizon)
delayed = position(140, late_receipt, horizon)
settled = position(140, late_receipt, late_receipt)

print('Cash, receivable and unpaid by recovery scenario (£000):')
print(pd.DataFrame.from_dict(
    {'base': base, 'delayed': delayed, 'settled': settled}, orient='index'))

assert tuple(base.values()) == (950, 0, 0) and tuple(delayed.values()) == (800, 140, 0)
assert tuple(settled.values()) == (940, 0, 0)
assert sum(base.values()) - sum(delayed.values()) == 10
assert isclose(
    delayed["cash"] + delayed["receivable"],
    settled["cash"] + settled["receivable"]
)
positions = pd.DataFrame.from_dict({"base": base, "delayed": delayed,
                                    "settled": settled}, orient="index")

assert positions.loc["delayed", "cash"] == 800
# sync:end cred-cash
