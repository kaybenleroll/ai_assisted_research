"""A separate synthetic portfolio transfer exercise; amounts in £000."""
from math import isclose

exposure, paid, incurred, factor = 500, 200, 300, 1.25
historical_event, future_event_mean, trend = 150, 100, .04
expense, margin = .25, .05
ultimate = incurred * factor
unpaid = ultimate - paid
ordinary = (ultimate - historical_event) * (1 + trend)
future_loss = ordinary + future_event_mean
rate = future_loss * 1000 / exposure / (1 - expense - margin)
assert ultimate == 375 and unpaid == 175 and ordinary == 234 and future_loss == 334
assert isclose(rate, 6680 / 7, rel_tol=0, abs_tol=1e-8)
# The proposed internal limit is a decision trigger, not a capital requirement.
trigger = 160
assert unpaid > trigger and unpaid - trigger == 15
print('ultimate, unpaid, future loss (£000):', ultimate, unpaid, future_loss)
print('gross rate (£/policy-year), excess over trigger (£000):', rate, unpaid-trigger)
