"""A separate synthetic portfolio transfer exercise; amounts in £000."""
# Compare unpaid claims with the decision trigger; it is not a capital requirement.

from math import isclose

# Exposure is in policy-years; claim amounts are in £000.
exposure = 500
paid = 200
incurred = 300
factor = 1.25
historical_event = 150
future_event_mean = 100
trend = .04
expense = .25
margin = .05
ultimate = incurred * factor
unpaid = ultimate - paid
# Remove the historical event before trending ordinary loss; add a future mean.
ordinary_base = ultimate - historical_event
ordinary = ordinary_base * (1 + trend)
print("Ordinary before and after trend (£000):", ordinary_base, ordinary)
future_loss = ordinary + future_event_mean
# The retained premium fraction covers the indicated loss after expense and margin loadings.
rate = future_loss * 1000 / exposure / (1 - expense - margin)

print('Ultimate, unpaid and future loss (£000):', ultimate, unpaid, future_loss)
print('Gross rate (£ per policy-year):', rate)

assert ultimate == 375 and unpaid == 175 and ordinary == 234 and future_loss == 334
assert isclose(rate, 6680 / 7, rel_tol=0, abs_tol=1e-8)
# The proposed internal limit is a decision trigger, not a capital requirement.
trigger = 160
trigger_gap = unpaid - trigger

assert unpaid > trigger and unpaid - trigger == 15

print('Unpaid excess over decision trigger (£000):', unpaid - trigger)
