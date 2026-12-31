# sync:begin risk_depth-first
"""Catastrophe, validation and transfer examples; amounts in £000."""
# Apply policy terms before treaty terms, and keep recovery timing separate from loss.

import pandas as pd


def layer(loss, retention, limit):
    return min(max(loss - retention, 0), limit)


def insured(damage, deductible, limit):
    return min(max(damage - deductible, 0), limit)

# Separate two-location event: apply policy terms before the treaty.
policies = pd.DataFrame({
    "policy": ["A", "B"],
    "damage": [180, 120],
})
deductible, payment_limit = 20, 100
policies["insured"] = policies.damage.map(
    lambda damage: insured(damage, deductible, payment_limit)
)
event = policies.insured.sum()
retention, occurrence_limit = 100, 150
ceded = layer(event, retention, occurrence_limit)
print("Policy losses (£000):")
print(policies)
physical = policies.damage.sum()
wrong_recovery = layer(physical, retention, occurrence_limit)
retained = event - ceded
print("Physical damage, insured, ceded, retained and wrong recovery (£000):",
      physical, event, ceded, retained, wrong_recovery)
# Verify the policy and treaty boundaries.
assert policies.insured.tolist() == [100, 100]
assert (event, ceded, event - ceded) == (200, 100, 100)
assert insured(20, 20, 100) == 0 and insured(200, 20, 100) == 100

# Main catalogue year 4: cap the aggregate annual recovery at 150.
events = [200, 200]
# The shared annual cap makes the sequence of recoveries matter.
uncapped = [layer(x, retention, occurrence_limit) for x in events]
annual_cap = 150
remaining = annual_cap
capped = []
for amount in uncapped:
    recovery = min(amount, remaining)
    capped.append(recovery)
    remaining -= recovery

retained_before_cap = sum(events) - sum(uncapped)
retained_after_cap = sum(events) - sum(capped)
print("Annual retained before and after the cap (£000):", retained_before_cap, retained_after_cap)
print('Per-event recoveries before and after the annual cap (£000):', uncapped, capped)
# Verify the aggregate cap.
assert uncapped == [100, 100] and capped == [100, 50]
assert sum(events) - sum(capped) == 250 and remaining == 0

# sync:end risk_depth-first
# sync:begin risk_depth-second
# A correct aggregate total can hide offsetting errors in individual periods.
periods = pd.DataFrame({"period": [1, 2, 3], "predicted": [10, 10, 10],
                        "actual": [8, 10, 12]})
periods["residual"] = periods["actual"] - periods["predicted"]
predicted, actual = periods["predicted"], periods["actual"]
residuals = periods["residual"].tolist()

print('Predicted, actual and residual by period:')
periods["absolute_error"] = periods.residual.abs()
totals = periods[["predicted", "actual", "residual", "absolute_error"]].sum()
print(periods)
print("Totals:\n", totals)
# Verify that a perfect total conceals period errors.
assert sum(predicted) == sum(actual) == 30
assert residuals == [-2, 0, 2] and sum(map(abs, residuals)) == 4

# Separate liquidity vignette in £000. Only receipts reduce the receivable.
opening_cash = 100
payment = 80
receipts = [40, 20]
cash_floor = 30
claim_cash = opening_cash - payment
cash = [opening_cash, claim_cash]
outstanding = sum(receipts)
receivable = [outstanding, outstanding]
for receipt in receipts:
    cash.append(cash[-1] + receipt)
    receivable.append(receivable[-1] - receipt)

floor_gap = max(cash_floor - claim_cash, 0)
print("Claim-date floor gap (£000):", floor_gap)
print("Cash and receivable over time (£000):")
print(pd.DataFrame({
    "date": ["2025-05-01", "2025-06-01", "2025-07-01", "2025-10-01"],
    "cash": cash, "receivable": receivable,
}))

# The maturity arrives after the claim. Only 10 is committed.
maturity = 25
facility = 10
required = floor_gap
draw = min(required, facility)
unfunded = required - draw
flows = [opening_cash, -payment, maturity, *receipts]
stress = pd.DataFrame({
    "date": ["2025-05-01", "2025-06-01", "2025-07-01", "2025-07-15", "2025-10-01"],
    "stage": ["opening", "claim paid", "maturity", "first recovery", "final recovery"],
    "flow": flows,
    "borrowing": [0, draw, -draw, 0, 0],
    "extra_if_arranged": [0, unfunded, -unfunded, 0, 0],
})
stress["uncorrected"] = stress.flow.cumsum()
stress["committed"] = (stress.flow + stress.borrowing).cumsum()
stress["conditional"] = (stress.flow + stress.borrowing + stress.extra_if_arranged).cumsum()
stress["receivable"] = [outstanding, outstanding, outstanding, *receivable[2:]]
print("Required, committed draw and shortfall (£000):", required, draw, unfunded)
print("Stress (£000); conditional cash assumes extra borrowing:\n",
      stress.to_string(index=False))

# Independent transfer: historical claims and future events differ.
paid = 60
incurred = 100
factor = 1.2
exposure = 200
ultimate = incurred * factor
unpaid = ultimate - paid
ordinary_base = ultimate - 40
ordinary = ordinary_base * 1.05
loss_share = 1 - .20 - .05
future_loss = ordinary + 16
rate = future_loss * 1000 / exposure / loss_share
print("Ordinary base, trended and future loss (£000):", ordinary_base, ordinary, future_loss)
print("Historical ultimate and unpaid (£000), rate (£ per policy-year):",
      ultimate, unpaid, rate)

# Settle that historical unpaid amount before collecting its recovery.
transfer_opening = 50
transfer_receivable = 20
transfer_receipt = transfer_receivable
transfer_floor = 20
transfer_cash = transfer_opening - unpaid
transfer_draw = max(transfer_floor - transfer_cash, 0)
transfer_funded = transfer_cash + transfer_draw
before_repayment = transfer_funded + transfer_receipt
after_repayment = before_repayment - transfer_draw
print("1 June transfer cash before funding, draw and funded cash (£000):",
      transfer_cash, transfer_draw, transfer_funded)
print("Transfer cash before and after full repayment (£000):",
      before_repayment, after_repayment)
repayment_gap = max(transfer_floor - after_repayment, 0)
debt_before_repayment = transfer_draw
receivable_after_collection = transfer_receivable - transfer_receipt
print("1 September debt, receivable after collection, floor gap (£000):",
      debt_before_repayment, receivable_after_collection, repayment_gap)

# Future event recoveries do not enter the historical cash schedule.
events = pd.DataFrame({'year': [2, 2, 3], 'loss': [40, 30, 100]})
transfer_retention, transfer_limit = 30, 20
events['recovery'] = (events['loss'] - transfer_retention).clip(
    lower=0, upper=transfer_limit
)

print('Event losses and per-occurrence recoveries (£000):')
print(events)
annual = (events.groupby('year').agg(maximum=('loss', 'max'),
          total=('loss', 'sum'), recovery=('recovery', 'sum'))
          .reindex([1, 2, 3], fill_value=0))
annual['net'] = annual['total'] - annual['recovery']

print('Annual maximum, total, recovery and net (£000):')
print(annual)
counts = [(annual['maximum'] > 50).sum(), (annual['total'] > 50).sum()]

annual_recovery_error = layer(annual.loc[2, 'total'], transfer_retention, transfer_limit)
print("Exceedance counts and incorrect year-2 annual recovery (£000):",
      counts, annual_recovery_error)
proportions = [count / len(annual) for count in counts]
overstatement = annual_recovery_error - annual.loc[2, "recovery"]
print("Occurrence and aggregate proportions, recovery overstatement (£000):",
      proportions, overstatement)

# Fixed checks for the original cash schedules and transfer.
assert cash == [100, 20, 60, 80] and receivable == [60, 60, 20, 0]
assert cash[1] < cash_floor <= cash[2]
assert stress.uncorrected.tolist() == [100, 20, 45, 85, 105]
assert required == draw == 10 and unfunded == 0
assert stress.committed.tolist() == [100, 30, 45, 85, 105]
assert min(stress.conditional) >= cash_floor
assert (transfer_cash, transfer_draw, transfer_funded) == (-10, 30, 20)
assert (before_repayment, after_repayment) == (40, 10)
assert after_repayment < transfer_floor
assert (ultimate, unpaid, ordinary, future_loss) == (120, 60, 84, 100)
assert abs(rate - 2000 / 3) < 1e-10
assert annual['maximum'].tolist() == [0, 40, 100]
assert annual['total'].tolist() == [0, 70, 100]
assert counts == [1, 2] and annual['recovery'].tolist() == [0, 10, 20]
assert annual['net'].tolist() == [0, 60, 80]
assert annual_recovery_error == 20
# sync:end risk_depth-second
