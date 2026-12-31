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
print("Event loss and treaty recovery (£000):", event, ceded)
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
    payment = min(amount, remaining)
    capped.append(payment)
    remaining -= payment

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
print(periods)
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

print("Cash and receivable over time (£000):", cash, receivable)

# The maturity arrives after the claim. Borrow only enough to meet the
# floor and repay from the maturity before either recovery arrives.
maturity = 25
draw = max(cash_floor - claim_cash, 0)
flows = [opening_cash, -payment, maturity, *receipts]
borrowing = [0, draw, -draw, 0, 0]
uncorrected = []
funded = []
balance = funded_balance = 0
for flow, finance in zip(flows, borrowing):
    balance += flow
    funded_balance += flow + finance
    uncorrected.append(balance)
    funded.append(funded_balance)
print("Stress before funding (£000):", uncorrected)
print("Draw and cash after repayment at maturity (£000):", draw, funded)
# Independent transfer: historical claims and future events differ.
paid = 60
incurred = 100
factor = 1.2
exposure = 200
ultimate = incurred * factor
unpaid = ultimate - paid
ordinary = (ultimate - 40) * 1.05
future_loss = ordinary + 16
rate = future_loss * 1000 / exposure / .75
print("Historical ultimate and unpaid (£000), rate (£ per policy-year):",
      ultimate, unpaid, rate)

# Settle that historical unpaid amount before collecting its recovery.
transfer_opening = 50
transfer_receipt = 20
transfer_floor = 20
transfer_cash = transfer_opening - unpaid
transfer_draw = max(transfer_floor - transfer_cash, 0)
transfer_funded = transfer_cash + transfer_draw
before_repayment = transfer_funded + transfer_receipt
after_repayment = before_repayment - transfer_draw
print("Transfer cash before funding, draw and funded cash (£000):",
      transfer_cash, transfer_draw, transfer_funded)
print("Transfer cash before and after full repayment (£000):",
      before_repayment, after_repayment)
print("Repayment shortfall against floor (£000):",
      max(transfer_floor - after_repayment, 0))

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

# Fixed checks for the original cash schedules and transfer.
assert cash == [100, 20, 60, 80] and receivable == [60, 60, 20, 0]
assert cash[1] < cash_floor <= cash[2]
assert uncorrected == [100, 20, 45, 85, 105]
assert draw == 10 and funded == [100, 30, 45, 85, 105]
assert min(funded) >= cash_floor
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
