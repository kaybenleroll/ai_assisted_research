library(dplyr)
library(tibble)

# Reprice fixed cash flows on the same flat annual-effective yield curve.
flows <- tibble(
  kind = c("asset", "liability"),
  year = c(1, 5),
  payment = c(8884.87, 10000)
) |>
  mutate(
    pv_03 = payment / 1.03^year,
    pv_02 = payment / 1.02^year
  )
print(flows)
liability_value <- flows |>
  filter(kind == "liability") |>
  pull(pv_03)
stopifnot(abs(liability_value - 8626.09) < .02)
asset_change <- flows |>
  filter(kind == "asset") |>
  summarise(change = pv_02 - pv_03) |>
  pull(change)
liability_change <- flows |>
  filter(kind == "liability") |>
  summarise(change = pv_02 - pv_03) |>
  pull(change)
stopifnot(abs(liability_change - asset_change - 346.65) < .01)

# Average the guarantee payoff across scenarios, not the underlying fund first.
scenarios <- tibble(fund = c(80, 120), probability = c(.5, .5)) |>
  mutate(payout = pmax(fund, 100))
scenario_summary <- scenarios |>
  summarise(
    expected_fund = sum(fund * probability),
    expected_payout = sum(payout * probability)
  )
expected_fund <- scenario_summary$expected_fund
expected_payout <- scenario_summary$expected_payout
print(c(expected_fund = expected_fund, expected_payout = expected_payout))
stopifnot(expected_payout - expected_fund == 10)

# Expected deaths by underwriting class; no simulation is needed.
classes <- tibble(applicants = c(90, 10), mortality = c(.01, .05))
expected_deaths <- classes |>
  summarise(total = sum(applicants * mortality)) |>
  pull(total)
gross_claims <- expected_deaths * 100000
retained_claims <- gross_claims * .6
print(c(expected_deaths = expected_deaths,
        gross_claims = gross_claims, retained_claims = retained_claims))
stopifnot(
  abs(expected_deaths - 1.4) < 1e-12,
  abs(retained_claims - 84000) < 1e-8
)

# A simple reserve movement; all amounts are consistently in pounds.
opening_reserve <- 100
premium <- 20
interest <- 3
claims <- 5
expense <- 4
closing_reserve <- 110
surplus <- opening_reserve + premium + interest - claims - expense - closing_reserve
embedded_value <- 100 + 50 - 5
new_business_value <- 12 - 2
print(c(surplus = surplus, embedded_value = embedded_value,
        new_business_value = new_business_value))
# A discrete loss distribution: use the first cumulative probability at 95%.
losses <- tibble(loss = c(0, 100, 400),
                 weight_percent = c(80, 15, 5)) |>
  arrange(loss) |>
  mutate(cumulative = cumsum(weight_percent))
print(losses)
expected_loss <- sum(losses$loss * losses$weight_percent) / 100
percentile <- losses |>
  filter(cumulative >= 95) |>
  summarise(value = min(loss)) |>
  pull(value)
unexpected_loss <- percentile - expected_loss
resources <- 80
print(c(expected_loss = expected_loss, percentile = percentile,
        unexpected_loss = unexpected_loss,
        margin = resources - unexpected_loss))
stopifnot(abs(expected_loss - 35) < 1e-9, percentile == 100,
          abs(unexpected_loss - 65) < 1e-9,
          abs(resources - unexpected_loss - 15) < 1e-9)

# Tax is hypothetical cash tax, not a rule for a particular jurisdiction.
pretax_cash <- 100
cash_tax <- 20
post_tax_cash <- pretax_cash - cash_tax
print(c(pretax_cash = pretax_cash, cash_tax = cash_tax,
        post_tax_cash = post_tax_cash))
stopifnot(post_tax_cash == 80)

# Discount cash available after the insurer's tax payment.
discounted_post_tax <- post_tax_cash / 1.05
discounted_higher_tax <- (pretax_cash - 30) / 1.05
print(c(discounted_post_tax = discounted_post_tax,
        discounted_higher_tax = discounted_higher_tax))
stopifnot(abs(discounted_post_tax - 76.19047619) < 1e-8,
          abs(discounted_higher_tax - 66.66666667) < 1e-8)

# Compare treaty recoveries on one covered claim, before reinsurance cost.
claim <- 80000
attachment <- 50000
per_risk_limit <- 40000
excess_recovery <- min(max(claim - attachment, 0), per_risk_limit)
excess_retained <- claim - excess_recovery
quota_recovery <- claim * .40
quota_retained <- claim - quota_recovery
print(c(excess_recovery = excess_recovery, excess_retained = excess_retained,
        quota_recovery = quota_recovery, quota_retained = quota_retained))
stopifnot(excess_recovery == 30000, excess_retained == 50000,
          quota_recovery == 32000, quota_retained == 48000)

# Add stipulated, pre-tax deviations to the expected surplus.
expected_surplus <- 25000
investment_deviation <- 10000
expense_deviation <- -4000
claims_deviation <- -2000
actual_surplus <- expected_surplus + investment_deviation +
  expense_deviation + claims_deviation
print(c(actual_surplus = actual_surplus))
stopifnot(actual_surplus == 29000)

stopifnot(surplus == 4, embedded_value == 145, new_business_value == 10)
