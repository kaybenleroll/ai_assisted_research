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
print(list(asset_change = asset_change, liability_change = liability_change,
           gap = liability_change - asset_change))
stopifnot(abs(liability_change - asset_change - 346.65) < .01)

# Average the guarantee payoff across scenarios, not the underlying fund first.
floor <- 100
scenarios <- tibble(fund = c(80, 120), probability = c(.5, .5)) |>
  mutate(payout = pmax(fund, floor))
scenario_summary <- scenarios |>
  summarise(
    expected_fund = sum(fund * probability),
    expected_payout = sum(payout * probability)
  )
expected_fund <- scenario_summary$expected_fund
expected_payout <- scenario_summary$expected_payout
payoff_at_average <- max(expected_fund, floor)
missed_top_up <- expected_payout - payoff_at_average
expected_top_up <- expected_payout - expected_fund
cat("Expected top-up (£):", expected_top_up, "\n")
cat("Payoff at average fund and missed top-up (£):",
    payoff_at_average, missed_top_up, "\n")
print(c(expected_fund = expected_fund, expected_payout = expected_payout))
wider <- scenarios |> mutate(fund = c(60, 140), payout = pmax(fund, floor))
wider_average <- sum(wider$fund * wider$probability)
wider_payout <- sum(wider$payout * wider$probability)
print(list(wider_average = wider_average, wider_payout = wider_payout))
# Expected deaths by underwriting class; no simulation is needed.
classes <- tibble(applicants = c(90, 10), mortality = c(.01, .05))
expected_deaths <- classes |>
  summarise(total = sum(applicants * mortality)) |>
  pull(total)
gross_claims <- expected_deaths * 100000
cession <- 0.4
retained_claims <- gross_claims * (1 - cession)
expected_recovery <- gross_claims * cession
uniform_claims <- sum(classes$applicants) * 0.01 * 100000
revised <- classes |>
  mutate(mortality = if_else(mortality == 0.05, 0.10, mortality))
revised_deaths <- sum(revised$applicants * revised$mortality)
revised_claims <- revised_deaths * 100000
revised_retained <- revised_claims * (1 - cession)
print(list(expected_recovery = expected_recovery, uniform_claims = uniform_claims,
           understatement = gross_claims - uniform_claims,
           revised_deaths = revised_deaths,
           revised_claims = revised_claims, revised_retained = revised_retained))
print(c(expected_deaths = expected_deaths,
        gross_claims = gross_claims, retained_claims = retained_claims))
# A simple reserve movement; all amounts are consistently in pounds.
opening_reserve <- 100
premium <- 20
interest <- 3
claims <- 5
expense <- 4
closing_reserve <- 110
surplus <- opening_reserve + premium + interest - claims - expense - closing_reserve
higher_reserve <- 115
revised_surplus <- surplus - (higher_reserve - closing_reserve)
cat("Residual with changed closing reserve:", revised_surplus, "\n")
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
# Resources and losses here are in £000. Only part of the resources is liquid.
liquid_resources <- 20
available <- expected_loss + resources
extreme_gap <- max(losses$loss) - available
liquid <- expected_loss + liquid_resources
liquidity_gap <- percentile - liquid
lower_resources <- 60
print(list(available = available, extreme_gap = extreme_gap, liquid = liquid,
           liquidity_gap = liquidity_gap, other = resources - liquid_resources,
           lower_margin = lower_resources - unexpected_loss))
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
print(list(higher_tax_cash = pretax_cash - 30,
           omitted_tax_value = pretax_cash / 1.05))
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
quota_recovery <- claim * cession
quota_retained <- claim - quota_recovery
print(c(excess_recovery = excess_recovery, excess_retained = excess_retained,
        quota_recovery = quota_recovery, quota_retained = quota_retained))
larger_claim <- 120000
larger_excess <- larger_claim - attachment
larger_recovery <- min(max(larger_excess, 0), per_risk_limit)
larger_retained <- larger_claim - larger_recovery
print(list(larger_excess = larger_excess, larger_recovery = larger_recovery,
           larger_retained = larger_retained))

# Add stipulated, pre-tax deviations to the expected surplus.
expected_surplus <- 25000
investment_deviation <- 10000
expense_deviation <- -4000
claims_deviation <- -2000
actual_surplus <- expected_surplus + investment_deviation +
  expense_deviation + claims_deviation
print(c(actual_surplus = actual_surplus))
stopifnot(actual_surplus == 29000)

stopifnot(excess_recovery == 30000, excess_retained == 50000,
          quota_recovery == 32000, quota_retained == 48000)
stopifnot(
  abs(expected_deaths - 1.4) < 1e-12,
  abs(retained_claims - 84000) < 1e-8
)
stopifnot(missed_top_up == 10)
stopifnot(surplus == 4, embedded_value == 145, new_business_value == 10)
stopifnot(wider_average == 100, wider_payout == 120,
          abs(revised_deaths - 1.9) < 1e-10, revised_retained == 114000,
          extreme_gap == 285, liquidity_gap == 45,
          lower_resources - unexpected_loss == -5,
          larger_recovery == 40000, larger_retained == 80000)
