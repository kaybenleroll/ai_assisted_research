# sync:begin practical-workshop
"""Four separate synthetic actuarial decisions; amounts as labelled."""
import pandas as pd

# A £500,000 workshop has a £100,000 payment limit after deductible.
# Annual claim frequency is 0.2; each gross severity is equally likely.
workshop = pd.DataFrame({"gross": [2000, 12000], "probability": [0.5, 0.5]})

# W001 has two possible terms. Keep the same gross claims, including
# those that produce zero payment under the higher deductible.
terms = pd.DataFrame([
    ("W001", "renewal", 1000),
    ("W001", "higher deductible", 3000),
], columns=["policy_id", "scenario", "deductible"])
limit = 100000
frequency = 0.2
covered = terms.merge(workshop, how="cross")
covered["insured"] = (covered.gross - covered.deductible).clip(lower=0, upper=limit)
covered["weighted_loss"] = covered.insured * covered.probability
indications = (
    covered.groupby(["policy_id", "scenario", "deductible"])["weighted_loss"]
    .sum()
    .rename("mean_insured")
    .reset_index()
)
indications["expected_loss"] = frequency * indications.mean_insured
indications["premium"] = (indications.expected_loss + 100) / 0.70
print("W001 claims and indications (£):")
print(covered.to_string(index=False))
print(indications.to_string(index=False))

# Compare only the like-for-like renewal with the expiring premium.
by_scenario = indications.set_index(["policy_id", "scenario"])
renewal = by_scenario.loc["W001", "renewal"]
expiring_deductible = 1000
if renewal.deductible == expiring_deductible:
    renewal_change = (renewal.premium / 1600 - 1) * 100
    print("Like-for-like renewal change (%):", renewal_change)
else:
    renewal_change = None
    print("Deductible changed; no like-for-like comparison.")

before_limit = max(150000 - renewal.deductible, 0)
binding_payment = min(before_limit, limit)
print("Payment before and after the limit (£):", before_limit, binding_payment)

# Fixed checks for the original W001 terms.
higher = by_scenario.loc["W001", "higher deductible"]
assert renewal.expected_loss == 1200 and abs(renewal.premium - 13000 / 7) < 1e-10
assert higher.expected_loss == 900 and abs(higher.premium - 10000 / 7) < 1e-10
assert renewal_change is not None and abs(renewal_change - 225 / 14) < 1e-10
assert binding_payment == 100000
# sync:end practical-workshop

# sync:begin practical-reserve
# Roll forward the same gross unpaid obligation, in £000.
opening_paid, opening_unpaid = 100, 200
paid, closing_unpaid = 70, 160
expected_paid, expected_closing = 60, 150

opening_ultimate = opening_paid + opening_unpaid
closing_paid = opening_paid + paid
closing_ultimate = closing_paid + closing_unpaid
emergence = closing_ultimate - opening_ultimate
expected_emergence = expected_paid + expected_closing - opening_unpaid
adverse_variance = emergence - expected_emergence
print("Closing cumulative paid (£000):", closing_paid)
print("Opening and closing ultimate (£000):", opening_ultimate, closing_ultimate)
print("Actual and expected emergence, adverse variance (£000):",
      emergence, expected_emergence, adverse_variance)

# Fixed checks for the original roll-forward.
assert opening_ultimate == 300 and closing_ultimate == 330
assert emergence == 30 and expected_emergence == 10 and adverse_variance == 20
# This is a separate matched cohort and valuation, not the roll-forward above.
frequency_severity = 120 * 1.8
chain_ladder = 160 * 1.25
paid_to_date = 100
frequency_unpaid = frequency_severity - paid_to_date
chain_unpaid = chain_ladder - paid_to_date
print("Frequency/severity and chain-ladder ultimate (£000):",
      frequency_severity, chain_ladder)
print("Corresponding unpaid (£000):",
      frequency_unpaid, chain_unpaid)
assert frequency_severity == 216 and chain_ladder == 200
assert frequency_severity - paid_to_date == 116 and chain_ladder - paid_to_date == 100
# sync:end practical-reserve

# sync:begin practical-curve
# Discrete gross severity in £000. This is not a fitted market curve.
severity = pd.Series([100.0, 200.0, 300.0])
mean_severity = severity.mean()
attachments = pd.DataFrame({"limit": [0.0, 100.0, 200.0, 250.0, 300.0]})
limited = pd.DataFrame({limit: severity.clip(upper=limit) for limit in attachments.limit})
attachments["limited_mean"] = limited.mean().to_numpy()
direct_recovery = (severity - 100).clip(lower=0, upper=150)
print("Limited losses by knot and direct recovery (£000):\n", limited, direct_recovery)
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
    attachments.normalized, [0, 0.5, 5 / 6, 11 / 12, 1]
))
assert abs(layer_mean - 250 / 3) < 1e-10
assert abs(annual_layer - 100) < 1e-10 and abs(layer_premium - 1000 / 7) < 1e-10
# sync:end practical-curve

# sync:begin practical-treaty
# Quota share: subject premium £1m; commission is a share of ceded premium.
ceded_premium = 1000 * 0.25
commission_rate = 0.20
commission = ceded_premium * commission_rate
net_reinsurer_premium = ceded_premium - commission
print("Quota premium, commission, reinsurer net (£000):",
      ceded_premium, commission, net_reinsurer_premium)

# Expected covered losses 140 and fixed reinsurer expenses 20; commission
# is 20% and desired margin 10% of gross ceded premium.
expected_losses, fixed_expenses = 140, 20
margin = 0.10
cost = expected_losses + fixed_expenses
required_gross = cost / (1 - commission_rate - margin)
actual_profit = net_reinsurer_premium - cost
target_profit = ceded_premium * margin
print("Required gross premium and actual/target profit (£000):",
      required_gross, actual_profit, target_profit)

# Check the quota-share results before moving to the separate stop-loss.
assert (ceded_premium, commission, net_reinsurer_premium) == (250, 50, 200)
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
