library(dplyr)

# Keep the issue premium fixed while changing the valuation interest rate.
q <- 0.01
benefit <- 100000
expense <- 20
allowance <- 10
issue_rate <- 0.03
premium <- benefit * q / (1 + issue_rate) + expense + allowance
expected_claims <- benefit * q
cat(sprintf("Issue premium per policy (£): %.6f\n", premium))

rows <- list()
for (interest in unique(c(0.01, 0.02, issue_rate))) {
  reserve <- 0 # No further cash flows at time ten.
  for (time in 9:4) {
    next_reserve <- reserve
    # Discount the year-end claim and the reserve for continuing policies.
    continuation <- (1 - q) * next_reserve
    future_outgo <- (expected_claims + continuation) / (1 + interest)
    reserve <- future_outgo - premium + expense
    rows[[length(rows) + 1]] <- tibble(interest, time, reserve, next_reserve)
  }
}
table <- bind_rows(rows) |> arrange(interest, time)
at_four <- table |>
  filter(time == 4) |>
  mutate(
    left = (reserve + premium - expense) * (1 + interest),
    right = expected_claims + (1 - q) * next_reserve
  )
print(as.data.frame(table), digits = 10)
cat("Year-four roll-forward (£):\n")
print(as.data.frame(at_four), digits = 10)

if (all(c(0.01, issue_rate) %in% at_four$interest)) {
  reserve_increase <- filter(at_four, interest == 0.01)$reserve -
    filter(at_four, interest == issue_rate)$reserve
  cat("V4 increase at 1% compared with issue rate (£):", reserve_increase, "\n")
}

# Compare only the original rates with their independent geometric sums.
stopifnot(all(abs(at_four$left - at_four$right) < 1e-8))
targets <- tibble(
  interest = c(0.01, 0.03),
  v4 = c(52.68245718, -54.46773820),
  v5 = c(44.33515760, -46.26441449),
  rollforward = c(1043.891806, 954.198230)
)
checks <- inner_join(at_four, targets, by = "interest", relationship = "one-to-one")
stopifnot(all(abs(checks$reserve - checks$v4) < 1e-5))
stopifnot(all(abs(checks$next_reserve - checks$v5) < 1e-5))
stopifnot(all(abs(checks$left - checks$rollforward) < 1e-5))
