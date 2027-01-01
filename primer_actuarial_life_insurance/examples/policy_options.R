library(dplyr)

# Each row gives the start premium and charge (£), then the price return.
terms <- tibble(
  year = 1:2,
  premium = c(1000, 1000),
  charge = c(30, 40),
  price_return = c(0.10, -0.10)
)

minimum <- 3000

project <- function(schedule) {
  units <- 100
  price <- 10
  rows <- list()
  for (period in sort(schedule$year)) {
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
  death_benefit <- if (covered) max(fund, minimum) else 0
  list(ledger = bind_rows(rows), benefit = death_benefit)
}

# A missed second premium makes the severe price fall consequential.
stress <- terms |>
  mutate(
    price_return = if_else(year == 1, -0.99, price_return),
    premium = if_else(year == 2, 0, premium)
  )

# Pay just enough at the second charge date to preserve cover.
missed <- project(stress)$ledger
exact_amount <- filter(missed, year == 2)$shortfall
exact <- stress |> mutate(premium = if_else(year == 2, exact_amount, premium))
cases <- list(base = terms, stress = stress, exact = exact)
results <- list()
for (label in names(cases)) {
  result <- project(cases[[label]])
  results[[label]] <- result
  cat(label, "\n")
  print(as.data.frame(result$ledger), digits = 8)
  cat(sprintf("Year-two death benefit £%.2f\n", result$benefit))
  stopifnot(all(result$ledger$units >= 0), all(result$ledger$fund >= 0))
}


# Only the top-up is outside the unit account in the base contract.
base <- results$base$ledger
fund <- filter(base, year == 2)$fund
top_up <- results$base$benefit - fund
alternative <- fund + minimum
death_probability <- 0.01
admin_expense <- 45
interest <- 0.03
charge <- filter(terms, year == 2)$charge
expected_top_up <- death_probability * top_up
non_unit <- (admin_expense + expected_top_up) / (1 + interest) - charge
print(list(opening_unit_reserve = filter(base, year == 1)$fund, top_up = top_up,
           alternative = alternative, expected_top_up = expected_top_up,
           non_unit = non_unit, exact_premium = exact_amount))

last <- filter(results$exact$ledger, year == 2)
stopifnot(abs(top_up - 185.70) < 1e-8, abs(alternative - 5814.30) < 1e-8,
          abs(non_unit - 5.492233009708734) < 1e-8,
          results$stress$benefit == 0, results$exact$benefit == minimum,
          last$fund == 0, last$covered)
