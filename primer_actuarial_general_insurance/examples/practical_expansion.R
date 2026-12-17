# Four separate synthetic actuarial decisions; amounts as labelled.
# sync:begin practical-workshop
library(dplyr)
library(tibble)

# A £500,000 workshop has a £100,000 payment limit after deductible.
# Annual claim frequency is 0.2; each gross severity is equally likely.
workshop <- tibble(gross = c(2000, 12000), probability = c(0.5, 0.5))

for (deductible in c(1000, 3000)) {
  covered <- workshop |>
    mutate(insured = pmin(pmax(gross - deductible, 0), 100000))
  expected_loss <- 0.2 * sum(covered$insured * covered$probability)
  premium <- (expected_loss + 100) / 0.70
  cat('Deductible, expected annual loss, premium (£):',
      deductible, expected_loss, premium, '\n')

  # Hand targets distinguish insured loss from the insured property value.
  if (deductible == 1000) {
    base_premium <- premium
    stopifnot(all(covered$insured == c(1000, 11000)), expected_loss == 1200,
              abs(premium - 13000 / 7) < 1e-10)
  } else {
    stopifnot(all(covered$insured == c(0, 9000)), expected_loss == 900,
              abs(premium - 10000 / 7) < 1e-10)
  }
}
# Renewal comparison uses a stipulated expiring annual premium of £1,600.
renewal_change <- (base_premium / 1600 - 1) * 100
binding_payment <- min(max(150000 - 1000, 0), 100000)
cat('Renewal percentage change, capped payment:', renewal_change, binding_payment, '\n')
stopifnot(abs(renewal_change - 225 / 14) < 1e-10, binding_payment == 100000)
# sync:end practical-workshop

# sync:begin practical-reserve
# Roll forward the same gross unpaid obligation, in £000.
opening_unpaid <- 200
paid <- 70
closing_unpaid <- 160
emergence <- paid + closing_unpaid - opening_unpaid
expected_emergence <- 10
adverse_variance <- emergence - expected_emergence
cat('Emergence and adverse variance (£000):', emergence, adverse_variance, '\n')
stopifnot(emergence == 30, adverse_variance == 20)

# Opening paid is £100k; expected payments and closing unpaid are 60 and 150.
opening_paid <- 100
expected_paid <- 60
expected_closing <- 150
opening_ultimate <- opening_paid + opening_unpaid
closing_ultimate <- opening_paid + paid + closing_unpaid
stopifnot(opening_ultimate == 300, closing_ultimate == 330,
          expected_paid + expected_closing - opening_unpaid == 10)

# This is a separate matched cohort and valuation, not the roll-forward above.
frequency_severity <- 120 * 1.8
chain_ladder <- 160 * 1.25
paid_to_date <- 100
cat('Frequency/severity and chain-ladder ultimate (£000):',
    frequency_severity, chain_ladder, '\n')
cat('Corresponding unpaid (£000):',
    frequency_severity - paid_to_date, chain_ladder - paid_to_date, '\n')
stopifnot(frequency_severity == 216, chain_ladder == 200,
          frequency_severity - paid_to_date == 116, chain_ladder - paid_to_date == 100)
# sync:end practical-reserve

# sync:begin practical-curve
# Discrete gross severity in £000. This is not a fitted market curve.
severity <- c(100, 200, 300)
mean_severity <- mean(severity)
attachments <- tibble(limit = c(0, 100, 250, 300)) |>
  rowwise() |>
  mutate(limited_mean = mean(pmin(severity, limit)),
         normalized = limited_mean / mean_severity) |>
  ungroup()
layer_mean <- mean_severity * (attachments$normalized[3] - attachments$normalized[2])
annual_layer <- 1.2 * layer_mean
layer_premium <- annual_layer / 0.70
print(attachments)
cat('Layer mean per event, annual recovery, premium (£000):',
    layer_mean, annual_layer, layer_premium, '\n')
stopifnot(mean_severity == 200,
          all(abs(attachments$normalized - c(0, .5, 11 / 12, 1)) < 1e-12),
          abs(layer_mean - 250 / 3) < 1e-10,
          abs(annual_layer - 100) < 1e-10, abs(layer_premium - 1000 / 7) < 1e-10)
# sync:end practical-curve

# sync:begin practical-treaty
# Quota share: subject premium £1m; commission is a share of ceded premium.
ceded_premium <- 1000 * 0.25
commission <- ceded_premium * 0.20
net_reinsurer_premium <- ceded_premium - commission
cat('Quota premium, commission, reinsurer net (£000):',
    ceded_premium, commission, net_reinsurer_premium, '\n')
stopifnot(ceded_premium == 250, commission == 50, net_reinsurer_premium == 200)

# Expected covered losses 140 and fixed reinsurer expenses 20; commission
# is 20% and desired margin 10% of gross ceded premium.
required_gross <- (140 + 20) / (1 - 0.20 - 0.10)
actual_profit <- ceded_premium - commission - 140 - 20
target_profit <- ceded_premium * 0.10
cat('Required gross premium and actual/target profit (£000):',
    required_gross, actual_profit, target_profit, '\n')
stopifnot(abs(required_gross - 1600 / 7) < 1e-10,
          actual_profit == 40, target_profit == 25)

# Four equally likely annual aggregate losses; stop-loss £200 xs £200.
years <- tibble(annual_loss = c(0, 100, 300, 600)) |>
  mutate(recovery = pmin(pmax(annual_loss - 200, 0), 200))
expected_recovery <- mean(years$recovery)
stop_premium <- expected_recovery / 0.80
print(years)
cat('Mean recovery and premium (£000):', expected_recovery, stop_premium, '\n')
stopifnot(all(years$recovery == c(0, 0, 100, 200)),
          expected_recovery == 75, stop_premium == 93.75)
# sync:end practical-treaty
