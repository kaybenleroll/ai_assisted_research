library(dplyr)

# Fix the issue price before changing the mortality used to project claims.
issue_q <- 0.01
benefit <- 100000
expense <- 20
allowance <- 10
interest <- 0.03
premium <- benefit * issue_q / (1 + interest) + expense + allowance
cat(sprintf("Issue premium per policy (£): %.6f\n", premium))

# One row per mortality assumption and year. Start flows earn interest.
scenarios <- tibble(mortality = c(issue_q, 0.012, 0.015)) |> distinct()
years <- cross_join(scenarios, tibble(year = 1:10)) |>
  mutate(
    in_force = 1000 * (1 - mortality) ^ (year - 1),
    start_net = in_force * (premium - expense),
    claims = in_force * mortality * benefit,
    year_end_surplus = start_net * (1 + interest) - claims,
    present_value = year_end_surplus / (1 + interest) ^ year
  )
results <- years |>
  summarise(
    first_year = year_end_surplus[year == 1],
    issue_date_pv = sum(present_value),
    .by = mortality
  )
print(as.data.frame(years), digits = 10)
print(as.data.frame(results), digits = 10)

# Independent allowance and geometric-sum targets for the original cases.
targets <- tibble(
  mortality = c(0.01, 0.015),
  expected_first = c(10300, -489700),
  expected_pv = c(84216.6113, -3920644.9488)
)
checks <- inner_join(results, targets, by = "mortality",
                     relationship = "one-to-one")
stopifnot(all(abs(checks$first_year - checks$expected_first) < 0.01))
stopifnot(all(abs(checks$issue_date_pv - checks$expected_pv) < 0.01))
