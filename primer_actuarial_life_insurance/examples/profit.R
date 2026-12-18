library(dplyr)

# The issue premium stays fixed in both mortality scenarios.
premium <- 100000 * 0.01 / 1.03 + 30

# Targets are independently calculated from the allowance and geometric sums.
scenarios <- tibble(
  scenario = c("base", "higher mortality"),
  mortality = c(0.01, 0.015),
  expected_first = c(10300, -489700),
  expected_pv = c(84216.6113, -3920644.9488)
)

# One row per scenario and year; all amounts are expected cohort cash flows.
years <- cross_join(scenarios, tibble(year = 1:10)) |>
  mutate(
    in_force = 1000 * (1 - mortality) ^ (year - 1),
    start_net = in_force * (premium - 20),
    claims = in_force * mortality * 100000,
    year_end_surplus = start_net * 1.03 - claims,
    present_value = year_end_surplus / 1.03 ^ year
  )

# Compare each scenario's first year and total value with its own targets.
checks <- years |>
  group_by(scenario, mortality, expected_first, expected_pv) |>
  summarise(
    first_year = first(year_end_surplus, order_by = year),
    issue_date_pv = sum(present_value),
    .groups = "drop"
  )

stopifnot(all(abs(checks$first_year - checks$expected_first) < 0.01))
stopifnot(all(abs(checks$issue_date_pv - checks$expected_pv) < 0.01))

print(years, n = Inf, width = Inf)
print(checks, n = Inf, width = Inf)
