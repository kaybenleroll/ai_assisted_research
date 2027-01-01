# sync:begin practical-workshop
# Four separate synthetic actuarial decisions; amounts as labelled.
library(dplyr)
library(tibble)

# A £500,000 workshop has a £100,000 payment limit after deductible.
# Annual claim frequency is 0.2; each gross severity is equally likely.
workshop <- tibble(gross = c(2000, 12000), probability = c(0.5, 0.5))

# W001 has two possible terms. Keep the same gross claims, including
# those that produce zero payment under the higher deductible.
terms <- tribble(
  ~policy_id, ~scenario, ~deductible,
  "W001", "renewal", 1000,
  "W001", "higher deductible", 3000
)
limit <- 100000
frequency <- 0.2
covered <- cross_join(terms, workshop) |>
  mutate(insured = pmin(pmax(gross - deductible, 0), limit))

indications <- covered |>
  summarise(
    mean_insured = sum(insured * probability),
    .by = c(policy_id, scenario, deductible)
  ) |>
  mutate(
    expected_loss = frequency * mean_insured,
    premium = (expected_loss + 100) / 0.70
  )
cat("W001 claims and indications (£):\n")
print(covered)
print(as.data.frame(indications))

# Compare only the like-for-like renewal with the expiring premium.
renewal <- indications |>
  filter(policy_id == "W001", scenario == "renewal")
expiring_deductible <- 1000
if (renewal$deductible == expiring_deductible) {
  renewal_change <- (renewal$premium / 1600 - 1) * 100
  cat("Like-for-like renewal change (%):", renewal_change, "\n")
} else {
  renewal_change <- NA_real_
  cat("Deductible changed; no like-for-like comparison.\n")
}

before_limit <- max(150000 - renewal$deductible, 0)
binding_payment <- min(before_limit, limit)
cat("Payment before and after the limit (£):", before_limit, binding_payment, "\n")

# Fixed checks for the original W001 terms.
higher <- indications |>
  filter(policy_id == "W001", scenario == "higher deductible")
stopifnot(
  renewal$expected_loss == 1200, abs(renewal$premium - 13000 / 7) < 1e-10,
  higher$expected_loss == 900, abs(higher$premium - 10000 / 7) < 1e-10,
  abs(renewal_change - 225 / 14) < 1e-10, binding_payment == 100000
)
# sync:end practical-workshop

# sync:begin practical-reserve
# Roll forward the same gross unpaid obligation, in £000.
opening_paid <- 100
opening_unpaid <- 200
paid <- 70
closing_unpaid <- 160
expected_paid <- 60
expected_closing <- 150

opening_ultimate <- opening_paid + opening_unpaid
closing_paid <- opening_paid + paid
closing_ultimate <- closing_paid + closing_unpaid
emergence <- closing_ultimate - opening_ultimate
expected_emergence <- expected_paid + expected_closing - opening_unpaid
adverse_variance <- emergence - expected_emergence
cat("Closing cumulative paid (£000):", closing_paid, "\n")
cat("Opening and closing ultimate (£000):", opening_ultimate, closing_ultimate, "\n")
cat("Actual and expected emergence, adverse variance (£000):",
    emergence, expected_emergence, adverse_variance, "\n")

# Fixed checks for the original roll-forward.
stopifnot(
  opening_ultimate == 300, closing_ultimate == 330,
  emergence == 30, expected_emergence == 10, adverse_variance == 20
)
# This is a separate matched cohort and valuation, not the roll-forward above.
frequency_severity <- 120 * 1.8
chain_ladder <- 160 * 1.25
paid_to_date <- 100
frequency_unpaid <- frequency_severity - paid_to_date
chain_unpaid <- chain_ladder - paid_to_date
cat(
  "Frequency/severity and chain-ladder ultimate (£000):",
  frequency_severity, chain_ladder, "\n"
)
cat(
  "Corresponding unpaid (£000):",
  frequency_unpaid, chain_unpaid, "\n"
)
stopifnot(
  frequency_severity == 216, chain_ladder == 200,
  frequency_severity - paid_to_date == 116, chain_ladder - paid_to_date == 100
)
# sync:end practical-reserve

# sync:begin practical-curve
# Discrete gross severity in £000. This is not a fitted market curve.
severity <- c(100, 200, 300)
mean_severity <- mean(severity)
attachments <- tibble(limit = c(0, 100, 200, 250, 300)) |>
  rowwise() |>
  mutate(
    limited_mean = mean(pmin(severity, limit)),
    normalized = limited_mean / mean_severity
  ) |>
  ungroup()
limited <- tidyr::crossing(limit = attachments$limit, loss = severity) |>
  mutate(limited_loss = pmin(loss, limit))
direct_recovery <- pmin(pmax(severity - 100, 0), 150)
print(limited, n = Inf)
print(direct_recovery)
upper <- attachments |>
  filter(limit == 250) |>
  pull(normalized)
lower <- attachments |>
  filter(limit == 100) |>
  pull(normalized)
layer_mean <- mean_severity * (upper - lower)
annual_layer <- 1.2 * layer_mean
layer_premium <- annual_layer / 0.70
print(attachments)
cat(
  "Layer mean per event, annual recovery, premium (£000):",
  layer_mean, annual_layer, layer_premium, "\n"
)
stopifnot(
  mean_severity == 200,
  all(abs(attachments$normalized - c(0, .5, 5 / 6, 11 / 12, 1)) < 1e-12),
  abs(layer_mean - 250 / 3) < 1e-10,
  abs(annual_layer - 100) < 1e-10, abs(layer_premium - 1000 / 7) < 1e-10
)
# sync:end practical-curve

# sync:begin practical-treaty
# Quota share: subject premium £1m; commission is a share of ceded premium.
ceded_premium <- 1000 * 0.25
commission_rate <- 0.20
commission <- ceded_premium * commission_rate
net_reinsurer_premium <- ceded_premium - commission
cat(
  "Quota premium, commission, reinsurer net (£000):",
  ceded_premium, commission, net_reinsurer_premium, "\n"
)

# Expected covered losses 140 and fixed reinsurer expenses 20; commission
# is 20% and desired margin 10% of gross ceded premium.
expected_losses <- 140
fixed_expenses <- 20
margin <- 0.10
cost <- expected_losses + fixed_expenses
required_gross <- cost / (1 - commission_rate - margin)
actual_profit <- net_reinsurer_premium - cost
target_profit <- ceded_premium * margin
cat(
  "Required gross premium and actual/target profit (£000):",
  required_gross, actual_profit, target_profit, "\n"
)

# Check the quota-share results before moving to the separate stop-loss.
stopifnot(ceded_premium == 250, commission == 50, net_reinsurer_premium == 200)
stopifnot(
  abs(required_gross - 1600 / 7) < 1e-10,
  actual_profit == 40, target_profit == 25
)

# Four equally likely annual totals. Stop-loss £200,000 excess of £200,000.
years <- tibble(annual_loss = c(0, 100, 300, 600)) |>
  mutate(recovery = pmin(pmax(annual_loss - 200, 0), 200))
expected_recovery <- mean(years$recovery)
stop_premium <- expected_recovery / 0.80
print(years)
cat("Mean recovery and premium (£000):", expected_recovery, stop_premium, "\n")
stopifnot(
  all(years$recovery == c(0, 0, 100, 200)),
  expected_recovery == 75, stop_premium == 93.75
)
# sync:end practical-treaty
