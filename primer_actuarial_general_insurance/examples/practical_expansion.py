# sync:begin practical-workshop
"""Four separate synthetic actuarial decisions; amounts as labelled."""
import pandas as pd

# A £500,000 workshop has a £100,000 payment limit after deductible.
# Annual claim frequency is 0.2; each gross severity is equally likely.
workshop = pd.DataFrame({"gross": [2000, 12000], "probability": [0.5, 0.5]})

for deductible in [1000, 3000]:
    workshop["insured"] = (workshop.gross - deductible).clip(lower=0, upper=100000)
    expected_loss = 0.2 * (workshop.insured * workshop.probability).sum()
    premium = (expected_loss + 100) / 0.70
    print("Deductible, expected annual loss, premium (£):",
          deductible, expected_loss, premium)

    # Hand targets distinguish insured loss from the insured property value.
    if deductible == 1000:
        base_premium = premium
        assert workshop.insured.tolist() == [1000, 11000]
        assert expected_loss == 1200 and abs(premium - 13000 / 7) < 1e-10
    else:
        assert workshop.insured.tolist() == [0, 9000]
        assert expected_loss == 900 and abs(premium - 10000 / 7) < 1e-10
# Renewal comparison uses a stipulated expiring annual premium of £1,600.
renewal_change = (base_premium / 1600 - 1) * 100
binding_payment = min(max(150000 - 1000, 0), 100000)
print("Renewal percentage change, capped payment:", renewal_change, binding_payment)
assert abs(renewal_change - 225 / 14) < 1e-10
assert binding_payment == 100000
# sync:end practical-workshop

# sync:begin practical-reserve
# Roll forward the same gross unpaid obligation, in £000.
opening_unpaid, paid, closing_unpaid = 200, 70, 160
emergence = paid + closing_unpaid - opening_unpaid
expected_emergence = 10
adverse_variance = emergence - expected_emergence
print("Emergence and adverse variance (£000):", emergence, adverse_variance)
assert emergence == 30 and adverse_variance == 20

# Opening paid is £100k; expected payments and closing unpaid are 60 and 150.
opening_paid, expected_paid, expected_closing = 100, 60, 150
opening_ultimate = opening_paid + opening_unpaid
closing_ultimate = opening_paid + paid + closing_unpaid
assert opening_ultimate == 300 and closing_ultimate == 330
assert expected_paid + expected_closing - opening_unpaid == 10

# This is a separate matched cohort and valuation, not the roll-forward above.
frequency_severity = 120 * 1.8
chain_ladder = 160 * 1.25
paid_to_date = 100
print("Frequency/severity and chain-ladder ultimate (£000):",
      frequency_severity, chain_ladder)
print("Corresponding unpaid (£000):",
      frequency_severity - paid_to_date, chain_ladder - paid_to_date)
assert frequency_severity == 216 and chain_ladder == 200
assert frequency_severity - paid_to_date == 116 and chain_ladder - paid_to_date == 100
# sync:end practical-reserve

# sync:begin practical-curve
# Discrete gross severity in £000. This is not a fitted market curve.
severity = pd.Series([100.0, 200.0, 300.0])
mean_severity = severity.mean()
attachments = pd.DataFrame({"limit": [0.0, 100.0, 250.0, 300.0]})
attachments["limited_mean"] = attachments.limit.map(
    lambda x: severity.clip(upper=x).mean()
)
attachments["normalized"] = attachments.limited_mean / mean_severity
curve = attachments.set_index("limit")["normalized"]
layer_mean = mean_severity * (curve.loc[250] - curve.loc[100])
annual_layer = 1.2 * layer_mean
layer_premium = annual_layer / 0.70
print("Synthetic limited-loss curve:\n", attachments.to_string(index=False))
print("Layer mean per event, annual recovery, premium (£000):",
      layer_mean, annual_layer, layer_premium)
assert mean_severity == 200
assert all(abs(actual - expected) < 1e-12 for actual, expected in zip(
    attachments.normalized, [0, 0.5, 11 / 12, 1]
))
assert abs(layer_mean - 250 / 3) < 1e-10
assert abs(annual_layer - 100) < 1e-10 and abs(layer_premium - 1000 / 7) < 1e-10
# sync:end practical-curve

# sync:begin practical-treaty
# Quota share: subject premium £1m; commission is a share of ceded premium.
ceded_premium = 1000 * 0.25
commission = ceded_premium * 0.20
net_reinsurer_premium = ceded_premium - commission
print("Quota premium, commission, reinsurer net (£000):",
      ceded_premium, commission, net_reinsurer_premium)
assert (ceded_premium, commission, net_reinsurer_premium) == (250, 50, 200)

# Expected covered losses 140 and fixed reinsurer expenses 20; commission
# is 20% and desired margin 10% of gross ceded premium.
required_gross = (140 + 20) / (1 - 0.20 - 0.10)
actual_profit = ceded_premium - commission - 140 - 20
target_profit = ceded_premium * 0.10
print("Required gross premium and actual/target profit (£000):",
      required_gross, actual_profit, target_profit)
assert abs(required_gross - 1600 / 7) < 1e-10
assert actual_profit == 40 and target_profit == 25

# Four equally likely annual totals. Stop-loss £200,000 excess of £200,000.
years = pd.DataFrame({"annual_loss": [0, 100, 300, 600]})
years["recovery"] = (years.annual_loss - 200).clip(lower=0, upper=200)
expected_recovery = years.recovery.mean()
stop_premium = expected_recovery / 0.80
print("Aggregate stop-loss outcomes (£000):\n", years.to_string(index=False))
print("Mean recovery and premium (£000):", expected_recovery, stop_premium)
assert years.recovery.tolist() == [0, 0, 100, 200]
assert expected_recovery == 75 and stop_premium == 93.75
# sync:end practical-treaty
