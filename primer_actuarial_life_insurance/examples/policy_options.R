library(dplyr)

# Premiums buy units at the start-of-year price. Charges cancel units
# at the same price; the investment return then changes the unit price.
units <- 100
unit_price <- 10
annual_premium <- 1000
# Records bind each year's return and charge before the stateful roll-forward.
inputs <- tibble(
  year = c(1, 2),
  investment_return = c(0.10, -0.10),
  charge = c(30, 40)
)
policy_rows <- list()

for (loop_year in inputs$year) {
  investment_return <- inputs |>
    filter(year == loop_year) |>
    pull(investment_return)
  charge <- inputs |> filter(year == loop_year) |> pull(charge)
  units_bought <- annual_premium / unit_price
  units_cancelled <- charge / unit_price
  units <- units + units_bought - units_cancelled
  unit_price <- unit_price * (1 + investment_return)
  fund_value <- units * unit_price

  policy_rows[[as.character(loop_year)]] <- tibble(
    year = loop_year,
    units_bought = units_bought,
    units_cancelled = units_cancelled,
    closing_units = units,
    closing_price = unit_price,
    fund_value = fund_value
  )
}

policy <- bind_rows(policy_rows)
print(policy)
stopifnot(abs((policy |> filter(year == 1) |> pull(fund_value)) - 2167) < 1e-8)
year_two_fund <- policy |> filter(year == 2) |> pull(fund_value)
stopifnot(abs(year_two_fund - 2814.30) < 1e-8)

# This contract pays the greater of the fund and £3,000 on death.
death_benefit <- max(year_two_fund, 3000)
cat("Death benefit:", death_benefit, "\n")
stopifnot(death_benefit == 3000)

# Death and lapse precede maturity; 95% remain for the guarantee.
scenarios <- tibble(
  fund = c(80, 120),
  probability = c(0.5, 0.5)
) |>
  mutate(top_up = pmax(100 - fund, 0))

expected_top_up <- sum(scenarios$probability * scenarios$top_up)
present_value <- 0.95 * expected_top_up / 1.05
print(scenarios)
cat("Discounted expected top-up:", present_value, "\n")
stopifnot(abs(present_value - 9.047619047619047) < 1e-10)

# Independent lives: income is paid when at least one survives.
annuity <- tibble(
  year = 1:2,
  payment = c(1000, 1030),
  survival_a = c(0.9, 0.81),
  survival_b = c(0.8, 0.64)
) |>
  mutate(
    either_alive = 1 - (1 - survival_a) * (1 - survival_b),
    present_value = payment * either_alive / 1.05 ^ year
  )

print(annuity)
stopifnot(abs(sum(annuity$present_value) - 1803.6716553287981) < 1e-8)
