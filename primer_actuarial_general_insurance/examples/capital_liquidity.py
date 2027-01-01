# sync:begin capital-liquidity-dependence
"""Synthetic dependence and cash decisions, in thousands of pounds."""

import math

import pandas as pd

# A covariance calculation describes spread, not a regulatory capital charge.
first_sd = 100.0
second_sd = 60.0
correlations = pd.DataFrame({
    'scenario': ['base', 'stress'], 'correlation': [.25, 1.0]
})
correlations["covariance"] = correlations.correlation * first_sd * second_sd
correlations["variance"] = first_sd ** 2 + second_sd ** 2 + 2 * correlations.covariance
correlations["aggregate_sd"] = correlations.variance ** .5
print('Risk aggregation (£000):')
print(correlations.to_string(index=False))

# Both risks have marginal event probability 10%; dependence changes the joint tail.
marginal = .10
tail = pd.DataFrame({
    "scenario": ["independent", "same event"],
    "both_events": [marginal ** 2, marginal],
    "one_event": [2 * marginal * (1 - marginal), 0],
    "neither_event": [(1 - marginal) ** 2, 1 - marginal],
}).set_index("scenario")
joint_ratio = 1 / marginal
print("Common-event to independent joint probability ratio:", joint_ratio)
print('Joint event probabilities:')
print(tail.to_string())

# sync:end capital-liquidity-dependence
# sync:begin capital-liquidity-cash
# The recovery is an asset or estimate, but it does not fund cash until collected.
gross_unpaid = 200.0
expected_recovery = 140.0
opening_cash = 80.0
payment_due = gross_unpaid
facility = 140.0
net_unpaid = gross_unpaid - expected_recovery
# The stress adds the change in spread to the claim due before collection.
baseline_sd = correlations.set_index("scenario").loc["base", "aggregate_sd"]
funding = correlations.copy()
funding["increment"] = funding.aggregate_sd - baseline_sd
funding["payment"] = payment_due + funding.increment
funding["required"] = (funding.payment - opening_cash).clip(lower=0)
funding["draw"] = funding.required.clip(upper=facility)
funding["unfunded"] = funding.required - funding.draw
print(f"Required funding, draw on a {facility:g} facility and unfunded gap (£000):")
print(funding.round(3).to_string(index=False))

# Freeze the revised forecast before revealing the fourth period.
original_forecast = 100
validation = pd.DataFrame({"period": [1, 2, 3], "forecast": original_forecast,
                           "actual": [80, 90, 130]})
validation["error"] = validation.actual - validation.forecast
totals = validation[['forecast', 'actual', 'error']].sum()
print("Matched period totals (£000):", totals)
forecasts = pd.Series({"original": original_forecast, "revised": 120})
absolute_error = (115 - forecasts).abs()
print("Period errors and subsequent absolute errors (£000):")
print(validation.to_string(index=False))
print(absolute_error)
assert validation.error.tolist() == [-20, -10, 30] and validation.error.sum() == 0
assert absolute_error.to_dict() == {"original": 15, "revised": 5}

cash_cases = pd.DataFrame({
    'scenario': ['recovery before payment', 'recovery after payment',
                 'after payment with reduced recovery'],
    'recovery_before_payment': [expected_recovery, 0.0, 0.0],
    'eventual_recovery': [expected_recovery, expected_recovery, 120.0],
})
cash_cases['cash_after_payment'] = (
    opening_cash + cash_cases['recovery_before_payment'] - payment_due
)
cash_cases['funding_needed'] = (-cash_cases['cash_after_payment']).clip(lower=0)
# Borrow the shortfall at payment, then collect any later recovery.
# Repay the borrowing on collection, with no financing costs in this example.
cash_cases['cash_after_funding'] = (
    cash_cases['cash_after_payment'] + cash_cases['funding_needed']
)
cash_cases['recovery_after_payment'] = (
    cash_cases['eventual_recovery'] - cash_cases['recovery_before_payment']
)
cash_cases['cash_before_repayment'] = (
    cash_cases['cash_after_funding'] + cash_cases['recovery_after_payment']
)
cash_cases['debt_repaid'] = (
    cash_cases[['cash_before_repayment', 'funding_needed']].min(axis=1)
)
cash_cases['remaining_debt'] = cash_cases['funding_needed'] - cash_cases['debt_repaid']
cash_cases['cash_after_repayment'] = (
    cash_cases['cash_before_repayment'] - cash_cases['debt_repaid']
)
print('Gross, recoverable and net unpaid (£000):',
      gross_unpaid, expected_recovery, net_unpaid)
# Show the same scenarios in compact stages that fit a normal terminal.
payment_stage = cash_cases[['scenario', 'recovery_before_payment',
                            'cash_after_payment', 'funding_needed']].rename(columns={
    'recovery_before_payment': 'received', 'cash_after_payment': 'balance',
    'funding_needed': 'borrowed',
})
repayment_stage = cash_cases[[
    'scenario', 'recovery_after_payment', 'cash_before_repayment',
    'debt_repaid', 'remaining_debt', 'cash_after_repayment',
]].rename(columns={
    'recovery_after_payment': 'collected', 'cash_before_repayment': 'before',
    'debt_repaid': 'repaid',
    'remaining_debt': 'debt_left', 'cash_after_repayment': 'cash_left',
})
print('At payment: received, pre-funding balance and borrowed (£000):')
print(payment_stage.to_string(index=False))
print('Later receipts, pre-repayment cash, repayment, debt and cash left (£000):')
print(repayment_stage.to_string(index=False))

# Separate frozen stress: the asset matures after payment and collection.
delayed = cash_cases.set_index("scenario").loc["recovery after payment"]
dated = pd.DataFrame({
    "date": ["2025-02-01", "2025-03-01"],
    "cash": [delayed.cash_after_funding, delayed.cash_after_repayment],
    "debt": [delayed.funding_needed, delayed.remaining_debt],
})
print("Frozen payment and repayment (£000):\n", dated.to_string(index=False))
print("Asset maturity: 2025-04-01; no proceeds included in the bridge.")

# Independent hand targets; the illustrations are not statutory measurements.
assert funding.required.round(3).tolist() == [120, 151.159]
assert funding.draw.tolist() == [120, 140]
assert funding.unfunded.round(3).tolist() == [0, 11.159]
assert joint_ratio == 10 and abs(tail.loc["independent", "both_events"] - .01) < 1e-12
assert math.isclose(baseline_sd, math.sqrt(16600))
assert correlations.set_index("scenario").loc["stress", "aggregate_sd"] == 160
assert all(abs(tail[['both_events', 'one_event', 'neither_event']].sum(axis=1) - 1) < 1e-12)
assert net_unpaid == 60
assert cash_cases['funding_needed'].tolist() == [0, 120, 120]
assert cash_cases['cash_before_repayment'].tolist() == [20, 140, 120]
assert cash_cases['remaining_debt'].tolist() == [0, 0, 0]
assert cash_cases['cash_after_repayment'].tolist() == [20, 20, 0]
# sync:end capital-liquidity-cash
