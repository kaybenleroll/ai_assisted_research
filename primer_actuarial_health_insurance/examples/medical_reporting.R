# sync:begin medical-reporting
library(dplyr)
library(tibble)

# The March snapshot is fixed. No later reports enter either scenario.
paid <- tibble(
  month = c("January", "February", "March"),
  paid = c(5408.00, 5266.80, 3716.00),
  approved = c(5408.00, 5544.00, 4116.00),
  completion = c(1.00, 0.95, 0.80)
)

unpaid <- function(rows) {
  required <- c("month", "paid", "approved", "completion")
  stopifnot(is.data.frame(rows), !anyDuplicated(names(rows)), all(required %in% names(rows)))
  stopifnot(
    identical(rows$month, c("January", "February", "March")),
    is.numeric(rows$paid), is.numeric(rows$approved), is.numeric(rows$completion),
    all(is.finite(rows$paid)), all(rows$paid >= 0),
    all(is.finite(rows$approved)), all(rows$paid <= rows$approved),
    all(is.finite(rows$completion)), all(rows$completion > 0),
    all(rows$completion <= 1)
  )
  # Check each month before summing. One month's excess cannot offset another's gap.
  ultimate <- rows$paid / rows$completion
  if (any(ultimate < rows$approved - 1e-8)) stop("Estimated ultimate below approved benefits")
  sum(ultimate - rows$paid)
}

# These values have distinct dates, units and purposes; do not sum them.
delay <- paid |> mutate(completion = if_else(month == "March", 0.55, completion))
register <- tribble(
  ~item, ~date, ~amount, ~unit,
  "Renewal price", "Before 2026", (57.992 + 6) / 0.90, "per member-month",
  "Baseline unpaid estimate", "31 March 2026", unpaid(paid), "currency units",
  "Delay-scenario unpaid estimate", "31 March 2026", unpaid(delay), "currency units",
  "Cash need in separate stress", "1 October 2026", 11000 - 7000, "currency units",
  "Stipulated future-service input", "31 March 2026", 45000, "currency units"
)
print(as.data.frame(register), row.names = FALSE)
# sync:end medical-reporting

# Independently reconcile reported and unseen portions; no May data are used.
# Work backwards from the quote to the quarterly service forecast.
premium_income <- register$amount[1] * 300
available <- premium_income - 0.10 * premium_income - 1800
stopifnot(
  abs(unpaid(paid) - (277.20 + 400 + 529)) < 1e-8,
  abs(unpaid(delay) - (277.20 + 400 + (3716 / 0.55 - 4116))) < 1e-8,
  abs(available - 3 * (30.8 * 68 + 2.2 * 1684)) < 1e-8,
  register$amount[4] == 4000
)

expect_invalid <- function(rows) {
  result <- try(unpaid(rows), silent = TRUE)
  stopifnot(inherits(result, "try-error"))
}

for (column in c("paid", "approved", "completion")) {
  expect_invalid(paid |> select(-all_of(column)))
  expect_invalid(paid |> mutate(across(all_of(column), as.character)))
  for (value in c(NA_real_, NaN, Inf, -Inf, -1)) {
    invalid <- paid
    invalid[[column]][3] <- value
    expect_invalid(invalid)
  }
}
for (value in c(0, 1.01, 1)) {
  expect_invalid(paid |> mutate(completion = if_else(month == "March", value, completion)))
}
expect_invalid(paid |> mutate(completion = if_else(month == "February", 1, completion)))
at_minimum <- paid |> mutate(completion = paid / approved)
stopifnot(abs(unpaid(at_minimum) - 677.20) < 1e-8)
expect_invalid(paid |> select(-month))
expect_invalid(paid |> slice(1:2))
expect_invalid(paid |> mutate(month = c("January", "February", "February")))
expect_invalid(paid |> slice(3:1))
