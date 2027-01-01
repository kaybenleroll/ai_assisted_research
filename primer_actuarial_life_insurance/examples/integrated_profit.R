# Two-year shareholder cash flows and values in £000.
library(dplyr)

premium <- 120
acquisition <- 150
initial_capital <- 100
rate <- 0.10
years <- tibble(
  year = 1:2,
  claims = c(40, 60),
  expenses = c(20, 20),
  reserve_close = c(50, 0),
  capital_close = c(70, 0)
)

# Acquisition and the first capital contribution both occur at issue.
initial <- -acquisition - initial_capital
cat("Issue cash (£000):", initial, "\n")

# Delay part of the capital release while keeping the expiry balances.
scenarios <- bind_rows(
  base = years,
  revised = years |>
    mutate(capital_close = if_else(year == 1, 90, capital_close)),
  .id = "scenario"
)

# Carry each closing balance forward within its own scenario.
flows <- scenarios |>
  group_by(scenario) |>
  arrange(year, .by_group = TRUE) |>
  mutate(
    reserve_open = lag(reserve_close, default = 0),
    capital_open = lag(capital_close, default = initial_capital),
    reserve_release = reserve_open - reserve_close,
    capital_release = capital_open - capital_close,
    claims_and_maintenance = claims + expenses,
    cash_to_shareholder = premium - claims_and_maintenance +
      reserve_release + capital_release,
    discount = (1 + rate)^(-year),
    present_value = cash_to_shareholder * discount
  )
print(as.data.frame(flows), digits = 9)

# Each extra £1,000 of annual premium adds the sum of the discount factors.
values <- flows |>
  summarise(
    total_cash = initial + sum(cash_to_shareholder),
    npv = initial + sum(present_value),
    premium_factor = sum(discount),
    premium_increase = -npv / premium_factor,
    required_premium = premium + premium_increase
  ) |>
  mutate(change = npv - npv[scenario == "base"])
print(as.data.frame(values), digits = 9)
delayed_capital <- filter(flows, scenario == "revised", year == 1)$capital_close -
  filter(flows, scenario == "base", year == 1)$capital_close
cat("Delayed capital and value lost (£000):", delayed_capital,
    -filter(values, scenario == "revised")$change, "\n")

# With unchanged expiry balances, changing release dates preserves total cash.
stopifnot(diff(range(values$total_cash)) < 1e-8)
