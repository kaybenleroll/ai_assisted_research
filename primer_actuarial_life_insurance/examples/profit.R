library(dplyr)

# Premium is fixed at issue; compare two subsequent mortality assumptions.
premium <- 100000 * 0.01 / 1.03 + 30
for (mortality in c(0.01, 0.015)) {
  # Start-of-year net premiums earn interest before year-end claims.
  years <- tibble(year = 1:10) |>
    mutate(in_force = 1000 * (1 - mortality)^(year - 1),
           start_net = in_force * (premium - 20),
           claims = in_force * mortality * 100000,
           year_end_surplus = start_net * 1.03 - claims)

  # Independent benchmarks from the allowance and geometric cash-flow sums.
  expected_first <- if (mortality == 0.01) 10300 else -489700
  expected_pv <- if (mortality == 0.01) 84216.6113 else -3920644.9488
  present_value <- sum(years$year_end_surplus / 1.03^years$year)
  stopifnot(abs(years$year_end_surplus[1] - expected_first) < 0.01,
            abs(present_value - expected_pv) < 0.01)

  cat('\nmortality =', mortality, '\n')
  print(years, n = 10)
  cat('issue-date PV:', sum(years$year_end_surplus / 1.03^years$year), '\n')
}
