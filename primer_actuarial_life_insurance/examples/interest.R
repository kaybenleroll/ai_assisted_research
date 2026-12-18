library(dplyr)

# Keep the issue premium fixed while changing the valuation interest rate.
premium <- 100000 * 0.01 / 1.03 + 30
for (interest in c(0.01, 0.03)) {
  reserve <- 0
  rows <- list()
  for (year in 9:4) {
    next_reserve <- reserve
    # Discount expected year-end claims and the survivors' next reserve.
    expected_claims <- 1000
    continuation <- 0.99 * next_reserve
    future_outgo <- (expected_claims + continuation) / (1 + interest)

    # Premium and expense occur at the start of the year.
    reserve <- future_outgo - premium + 20
    rows[[length(rows) + 1]] <- tibble(
      time = year, reserve = reserve, next_reserve = next_reserve
    )
  }

  table <- bind_rows(rows) |> arrange(time)

  # Independent geometric-sum and roll-forward benchmarks.
  targets <- if (interest == 0.01) c(52.68245718, 44.33515760, 1043.891806) else
    c(-54.46773820, -46.26441449, 954.198230)
  reserve_at_four <- table |> filter(time == 4) |> pull(reserve)
  next_reserve <- table |> filter(time == 4) |> pull(next_reserve)
  left <- (reserve_at_four + premium - 20) * (1 + interest)
  right <- 1000 + 0.99 * next_reserve
  actual <- c(reserve_at_four, next_reserve, left)
  stopifnot(all(abs(actual - targets) < 0.00001))

  cat("\ninterest", interest, "\n")
  print(table, n = 6)
  cat("year-four roll-forward:", left, "=", right, "\n")
}
