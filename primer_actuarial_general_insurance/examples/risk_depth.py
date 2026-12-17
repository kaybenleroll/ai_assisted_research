# sync:begin risk_depth-first
"""Catastrophe, validation and transfer examples; amounts in £000."""
# Apply policy terms before treaty terms, and keep recovery timing separate from loss.

import pandas as pd

def layer(loss, retention, limit):
    return min(max(loss - retention, 0), limit)

def insured(damage, deductible, limit):
    return min(max(damage - deductible, 0), limit)

# Separate two-location event: apply policy terms before the treaty.
damage = [180, 120]
policy_losses = [insured(x, 20, 100) for x in damage]
event = sum(policy_losses)
ceded = layer(event, 100, 150)

print('Policy losses, event loss and treaty recovery (£000):',
      policy_losses, event, ceded)
# Verify the policy and treaty boundaries.
assert policy_losses == [100, 100]
assert (event, ceded, event - ceded) == (200, 100, 100)
assert insured(20, 20, 100) == 0 and insured(200, 20, 100) == 100

# Main catalogue year 4: cap the aggregate annual recovery at 150.
events = [200, 200]
# The shared annual cap makes the sequence of recoveries matter.
uncapped = [layer(x, 100, 150) for x in events]
remaining = 150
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
# Hypothetical matched periods: a perfect total conceals period errors.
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

# Separate liquidity vignette, not an additional main-case cash flow.
cash = [100, 100 - 80, 100 - 80 + 40, 100 - 80 + 40 + 20]
receivable = [60, 60, 20, 0]

print('Cash and receivable over time (£000):', cash, receivable)
# Verify the liquidity threshold.
assert cash == [100, 20, 60, 80] and receivable == [60, 60, 20, 0]
assert cash[1] < 30 and cash[2] >= 30

# Joint stress: asset matures before the delayed recovery.
uncorrected = [100, 100 - 80, 100 - 80 + 25,
               100 - 80 + 25 + 40, 100 - 80 + 25 + 40 + 20]
funded = [100, 100 - 80 + 10, 100 - 80 + 10 + 25 - 10,
          100 - 80 + 25 + 40, 100 - 80 + 25 + 40 + 20]

print('Cash under joint stress, before and after funding (£000):', uncorrected, funded)
# Verify the funding decision.
assert uncorrected == [100, 20, 45, 85, 105]
assert funded == [100, 30, 45, 85, 105]
assert uncorrected[1] < 30 and min(funded) >= 30

# Transfer: historical settlement and historical recovery, not future events.
transfer_unfunded = [50, 50 - 60, 50 - 60 + 20]
transfer_funded = [50, 50 - 60 + 30, 50 - 60 + 30 + 20]
transfer_receivable = [20, 20, 0]

print('Transfer cash without and with funding (£000):', transfer_unfunded, transfer_funded)
# Verify the historical recovery timing.
assert transfer_unfunded == [50, -10, 10]
assert transfer_funded == [50, 20, 40]
assert transfer_receivable == [20, 20, 0]
assert transfer_funded[1] == 20 and transfer_funded[2] - 30 == 10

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
events = pd.DataFrame({'year': [2, 2, 3], 'loss': [40, 30, 100]})
events['recovery'] = (events['loss'] - 30).clip(lower=0, upper=20)

print('Event losses and per-occurrence recoveries (£000):')
print(events)
annual = (events.groupby('year').agg(maximum=('loss', 'max'),
          total=('loss', 'sum'), recovery=('recovery', 'sum'))
          .reindex([1, 2, 3], fill_value=0))
annual['net'] = annual['total'] - annual['recovery']

print('Annual maximum, total, recovery and net (£000):')
print(annual)
counts = [(annual['maximum'] > 50).sum(), (annual['total'] > 50).sum()]

assert (ultimate, unpaid, ordinary, future_loss) == (120, 60, 84, 100)
assert abs(rate - 2000 / 3) < 1e-10
assert annual['maximum'].tolist() == [0, 40, 100]
assert annual['total'].tolist() == [0, 70, 100]
assert counts == [1, 2] and annual['recovery'].tolist() == [0, 10, 20]
assert annual['net'].tolist() == [0, 60, 80]
assert layer(annual.loc[2, 'total'], 30, 20) == 20

print('transfer ultimate, unpaid, rate, counts:', ultimate, unpaid, rate, counts)
# sync:end risk_depth-second
