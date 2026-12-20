library(dplyr)

# Each row gives the start premium and charge (£), then the price return.
terms <- tibble(
  year = 1:2,
  premium = c(1000, 1000),
  charge = c(30, 40),
  price_return = c(0.10, -0.10)
)

project <- function(schedule) {
  units <- 100
  price <- 10
  rows <- list()
  for (period in schedule$year) {
    step <- schedule |> filter(year == period)
    stopifnot(step$premium >= 0, step$charge >= 0, step$price_return > -1)

    # Buy first. Never cancel more units than the policy owns.
    bought <- step$premium / price
    available <- units + bought
    # Suppress floating-point noise at exact payment.
    balance <- round(available * price - step$charge, 10)
    shortfall <- max(-balance, 0)
    covered <- balance >= 0
    units <- max(balance, 0) / price
    cancelled <- available - units

    price <- price * (1 + step$price_return)
    fund <- units * price
    rows[[as.character(period)]] <- tibble(
      year = period, bought, cancelled, units, price, fund, shortfall, covered
    )
    if (!covered) break  # Immediate termination, no automatic reinstatement.
  }

  # Test the year-two death benefit only if cover continues.
  death_benefit <- if (covered) max(fund, 3000) else 0
  list(ledger = bind_rows(rows), benefit = death_benefit)
}

# A missed second premium makes the severe price fall consequential.
stress <- terms |>
  mutate(
    price_return = if_else(year == 1, -0.99, price_return),
    premium = if_else(year == 2, 0, premium)
  )

cases <- list(base = terms, stress = stress)
for (label in names(cases)) {
  result <- project(cases[[label]])
  cat(label, "\n")
  print(as.data.frame(result$ledger), digits = 8)
  cat(sprintf("Year-two death benefit £%.2f\n", result$benefit))
  stopifnot(all(result$ledger$units >= 0), all(result$ledger$fund >= 0))
}
