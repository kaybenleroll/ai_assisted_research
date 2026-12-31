# sync:begin transfer-decision
library(dplyr)
library(tibble)

# One month of cover for 40 members. Counts are expected totals for the group.
member_months <- 40
services <- tribble(
  ~service,    ~expected_count, ~benefit,
  "visit",                  8,       68,
  "admission",            0.5,     1684
) |>
  mutate(expected_cost = expected_count * benefit)

expected <- sum(services$expected_cost)
cat(sprintf("Covered exposure: %d member-months\n", member_months))
cat("Expected benefits by service\n")
services |> as.data.frame() |> print(row.names = FALSE)
cat(sprintf("Expected benefits for the month: %.2f\n", expected))

# The same cash can represent different shares of the final cost.
# Both assumptions refer to the end of the first month.
paid <- 800
completion <- tribble(
  ~scenario,    ~fraction_paid,
  "historical",           0.80,
  "delay",                0.55
) |>
  mutate(
    estimated_ultimate = paid / fraction_paid,
    difference_from_expected = estimated_ultimate - expected
  )

cat(sprintf("Estimated ultimate benefits from %.2f paid by month end\n", paid))
completion |> as.data.frame() |> print(row.names = FALSE)

# The estimates straddle the forecast. Defer the price cut until the
# payment pattern can be checked against this group's experience.
# sync:end transfer-decision

# Check that both estimates reproduce the same observed cash.
implied_cash <- completion$estimated_ultimate * completion$fraction_paid
estimates <- setNames(completion$estimated_ultimate, completion$scenario)
stopifnot(
  expected == 8 * 68 + 0.5 * 1684, expected == 1386,
  setequal(completion$scenario, c("historical", "delay")),
  estimates[["historical"]] == 1000,
  length(implied_cash) == 2, all(abs(implied_cash - paid) < 1e-8),
  round(estimates[["delay"]], 2) == 1454.55,
  member_months == 40
)
