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
    errors = [x - truth for x in blended]
    squared_errors = [x ** 2 for x in errors]
    deviations = [(x - mean) ** 2 for x in blended]
    raw_mean = sum(outcomes) / len(outcomes)
    return {
        "blended": blended, "mean": mean, "variance": sum(deviations) / len(blended),
        "errors": errors, "squared_errors": squared_errors, "squared_deviations": deviations,
        "bias": mean - truth, "bias_squared": (mean - truth) ** 2,
        "mse": sum(squared_errors) / len(blended),
        "raw_mean": raw_mean, "raw_variance": sum((x - raw_mean) ** 2 for x in outcomes) / len(outcomes),
        "raw_mse": sum((x - truth) ** 2 for x in outcomes) / len(outcomes),
    }

heterogeneous = comparison([0, 1200], 600)
homogeneous = comparison([0, 800], 400)

print('Heterogeneous and homogeneous population results:',
      heterogeneous, homogeneous)

assert heterogeneous["blended"] == [300, 600] and heterogeneous["mean"] == 450
assert heterogeneous["squared_deviations"] == [22500, 22500]
assert heterogeneous["squared_errors"] == [90000, 0]
assert homogeneous["blended"] == [300, 500] and homogeneous["mean"] == 400
assert heterogeneous["raw_mse"] == 360000 and homogeneous["raw_mse"] == 160000
assert heterogeneous["mse"] == 45000 and homogeneous["mse"] == 10000
for result in (heterogeneous, homogeneous):
    assert result["mse"] == result["variance"] + result["bias_squared"]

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
base_recovery, delayed_recovery = 150, 140
opening_base = position(base_recovery, horizon, valuation)
opening_delayed = position(delayed_recovery, late_receipt, valuation)

base = position(base_recovery, horizon, horizon)
delayed = position(delayed_recovery, late_receipt, horizon)
settled = position(delayed_recovery, late_receipt, late_receipt)

base_total = base["cash"] + base["receivable"]
delayed_total = delayed["cash"] + delayed["receivable"]
allocation_difference = base_total - delayed_total
timing_difference = delayed["receivable"]
print("Cash plus receivable, allocation and timing differences (£000):",
      base_total, delayed_total, allocation_difference, timing_difference)
print('Cash, receivable and unpaid by recovery scenario (£000):')
print(pd.DataFrame.from_dict(
    {'base': base, 'delayed': delayed, 'settled': settled}, orient='index'))

print("Opening positions (£000):", opening_base, opening_delayed)

assert opening_base == {'cash': 1000, 'receivable': 150, 'unpaid': 200}
assert tuple(opening_delayed.values()) == (1000, 140, 200)
assert opening_base["cash"] + opening_base["receivable"] - opening_base["unpaid"] == 950
assert (
    opening_delayed["cash"] + opening_delayed["receivable"] - opening_delayed["unpaid"] == 940
)
assert tuple(base.values()) == (950, 0, 0) and tuple(delayed.values()) == (800, 140, 0)
assert tuple(settled.values()) == (940, 0, 0)
assert allocation_difference == 10 and timing_difference == 140
assert isclose(
    delayed["cash"] + delayed["receivable"],
    settled["cash"] + settled["receivable"]
)
positions = pd.DataFrame.from_dict({"base": base, "delayed": delayed,
                                    "settled": settled}, orient="index")

assert positions.loc["delayed", "cash"] == 800
# sync:end cred-cash
