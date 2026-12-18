library(dplyr)

# Premiums buy units at the start-of-year price. Charges cancel units
# at the same price; the investment return then changes the unit price.
units <- 100
unit_price <- 10
annual_premium <- 1000
policy_rows <- list()

for (year in 1:2) {
  investment_return <- c(0.10, -0.10)[year]
  charge <- c(30, 40)[year]
  units_bought <- annual_premium / unit_price
  units_cancelled <- charge / unit_price
  units <- units + units_bought - units_cancelled
  unit_price <- unit_price * (1 + investment_return)
  fund_value <- units * unit_price

  policy_rows[[year]] <- tibble(
    year = year,
    units_bought = units_bought,
    units_cancelled = units_cancelled,
    closing_units = units,
    closing_price = unit_price,
    fund_value = fund_value
  )
}

policy <- bind_rows(policy_rows)
print(policy)
stopifnot(abs(policy$fund_value[1] - 2167) < 1e-8)
stopifnot(abs(policy$fund_value[2] - 2814.30) < 1e-8)

# This contract pays the greater of the fund and £3,000 on death.
death_benefit <- max(policy$fund_value[2], 3000)
print(death_benefit)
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
print(present_value)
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
