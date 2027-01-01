library(dplyr)

# Cash grows at a factor between the two possible fund returns.
initial_fund <- 100
up <- 1.20
down <- 0.80
growth <- 1.05
stopifnot(0 < down, down < growth, growth < up)
market_up <- (growth - down) / (up - down)
physical_up <- 0.55

# Each branch has a fund factor and two different weights.
branches <- tibble(
  move = c("U", "D"),
  factor = c(up, down),
  market = c(market_up, 1 - market_up),
  physical = c(physical_up, 1 - physical_up)
)
paths <- cross_join(branches, branches, suffix = c("_1", "_2")) |>
  transmute(
    path = paste0(move_1, move_2),
    terminal_fund = initial_fund * factor_1 * factor_2,
    market = market_1 * market_2,
    physical = physical_1 * physical_2
  )

hedge <- function(fund, pay_up, pay_down) {
  # Subtract the two payoff equations to eliminate the cash account.
  units <- (pay_up - pay_down) / (fund * up - fund * down)
  cash <- (pay_down - units * fund * down) / growth
  value <- units * fund + cash

  # Both branches must be funded, including the cost of rebalancing.
  stopifnot(
    abs(units * fund * up + cash * growth - pay_up) < 1e-8,
    abs(units * fund * down + cash * growth - pay_down) < 1e-8
  )
  tibble(units, cash, value)
}

for (guarantee in c(100, 96)) {
  outcomes <- paths |> mutate(top_up = pmax(guarantee - terminal_fund, 0))
  payoff <- setNames(outcomes$top_up, outcomes$path)
  after_up <- hedge(initial_fund * up, payoff[["UU"]], payoff[["UD"]])
  after_down <- hedge(initial_fund * down, payoff[["DU"]], payoff[["DD"]])
  issue <- hedge(initial_fund, after_up$value, after_down$value)

  # Check replication against a separate weighted sum of terminal payoffs.
  values <- outcomes |>
    summarise(
      market_maturity = sum(market * top_up),
      physical_maturity = sum(physical * top_up),
      market_value = market_maturity / growth^2,
      physical_value = physical_maturity / growth^2
    )
  stopifnot(abs(issue$value - values$market_value) < 1e-8)

  positions <- bind_rows(issue = issue, U = after_up, D = after_down,
                         .id = "node")
  cat("Floor (£):", guarantee, "\n")
  print(values)
  cat("Issue hedge after U and D (£):",
      issue$units * initial_fund * up + issue$cash * growth,
      issue$units * initial_fund * down + issue$cash * growth, "\n")
  print(outcomes)
  print(as.data.frame(positions), digits = 7)
  cat(sprintf("Market value £%.4f, discounted physical expectation £%.4f\n",
              values$market_value, values$physical_value))
}
