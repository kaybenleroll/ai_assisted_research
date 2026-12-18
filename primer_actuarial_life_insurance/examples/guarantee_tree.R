library(dplyr)

# A 5% risk-free return lies between the fund's down and up factors.
up_factor <- 1.20
down_factor <- 0.80
risk_free_factor <- 1.05
market_up <- (risk_free_factor - down_factor) / (up_factor - down_factor)
physical_up <- 0.55

paths <- tibble(
  path = c("UU", "UD", "DU", "DD"),
  terminal_fund = c(144, 96, 96, 64),
  market_probability = c(
    market_up^2, market_up * (1 - market_up),
    (1 - market_up) * market_up, (1 - market_up)^2
  ),
  physical_probability = c(
    physical_up^2, physical_up * (1 - physical_up),
    (1 - physical_up) * physical_up, (1 - physical_up)^2
  )
) |>
  mutate(top_up = pmax(100 - terminal_fund, 0))
print(paths)

market_value <- sum(paths$market_probability * paths$top_up) /
  risk_free_factor^2
physical_value <- sum(paths$physical_probability * paths$top_up) /
  risk_free_factor^2
print(c(hedge_value = market_value, physical_expectation = physical_value))

# First value each year-one node, then replicate those two values at issue.
up_value <- (1 - market_up) * 4 / risk_free_factor
down_value <- (market_up * 4 + (1 - market_up) * 36) / risk_free_factor
initial_units <- (up_value - down_value) / (120 - 80)
initial_cash <- (down_value - initial_units * 80) / risk_free_factor
print(c(initial_units = initial_units, initial_cash = initial_cash))

# Verify the initial portfolio funds each rebalanced node.
stopifnot(abs(initial_units * 120 + initial_cash * risk_free_factor -
  up_value) < 1e-10)
stopifnot(abs(initial_units * 80 + initial_cash * risk_free_factor -
  down_value) < 1e-10)

# Rebalance at each node and check both possible terminal payments.
up_units <- -1 / 12
up_cash <- up_value - up_units * 120
down_units <- -1
down_cash <- down_value - down_units * 80
print(c(up_units = up_units, up_cash = up_cash))
print(c(down_units = down_units, down_cash = down_cash))
terminal_hedges <- c(
  up_units * 144 + up_cash * risk_free_factor,
  up_units * 96 + up_cash * risk_free_factor,
  down_units * 96 + down_cash * risk_free_factor,
  down_units * 64 + down_cash * risk_free_factor
)
stopifnot(all(abs(terminal_hedges - c(0, 4, 4, 36)) < 1e-10))

transfer_top_up <- pmax(96 - paths$terminal_fund, 0)
transfer_value <- sum(paths$market_probability * transfer_top_up) /
  risk_free_factor^2
print(c(transfer_hedge_value = transfer_value))
stopifnot(abs(transfer_value - 4.081632653061225) < 1e-10)
stopifnot(abs(market_value - 6.292517006802721) < 1e-10)
stopifnot(abs(initial_units * 100 + initial_cash - market_value) < 1e-10)
stopifnot(abs(physical_value - 8.40816326530612) < 1e-10)
