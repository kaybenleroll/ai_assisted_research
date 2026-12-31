# sync:begin medical-reporting
library(dplyr)
library(tibble)

# At 31 March, paid cash and approved benefits are in currency units.
# Completion is the assumed share of ultimate paid for each service month.
paid <- tribble(
  ~month,      ~paid, ~approved, ~completion,
  "January",  5408.00, 5408.00,        1.00,
  "February", 5266.80, 5544.00,        0.95,
  "March",    3716.00, 4116.00,        0.80
)

unpaid <- function(rows) {
  required <- c("month", "paid", "approved", "completion")
  stopifnot(
    is.data.frame(rows), !anyDuplicated(names(rows)), all(required %in% names(rows)),
    identical(rows$month, c("January", "February", "March")),
    is.numeric(rows$paid), is.numeric(rows$approved), is.numeric(rows$completion),
    all(is.finite(rows$paid)), all(rows$paid >= 0),
    all(is.finite(rows$approved)), all(rows$paid <= rows$approved),
    all(is.finite(rows$completion)), all(rows$completion > 0),
    all(rows$completion <= 1)
  )

  # Each month's ultimate must cover its own approved benefits.
  # Subtract cash once to include both known unpaid and unreported claims.
  ultimate <- rows$paid / rows$completion
  if (any(ultimate < rows$approved - 1e-8)) {
    stop("Estimated ultimate below approved benefits")
  }

  sum(ultimate - rows$paid)
}

# Keep the March snapshot fixed. Only the assumed March completion changes.
delay <- paid |>
  mutate(completion = if_else(month == "March", 0.55, completion))
baseline_unpaid <- unpaid(paid)
delay_unpaid <- unpaid(delay)

# Per member-month, 90% of premium must cover 57.992 in expected
# benefits and 6 in fixed costs. Keep the unrounded price.
renewal_price <- (57.992 + 6) / 0.90

# The October claim falls due before any recovery arrives.
cash_need <- 11000 - 7000

# Stipulated for the remaining cover after March.
future_service <- 45000

# Dates, units and purposes differ, so the register has no meaningful total.
register <- tribble(
  ~item,                             ~date,            ~amount,         ~unit,
  "Renewal price",                   "Before 2026",    renewal_price,   "per member-month",
  "Baseline unpaid estimate",        "31 March 2026",  baseline_unpaid, "currency units",
  "Delay-scenario unpaid estimate",  "31 March 2026",  delay_unpaid,    "currency units",
  "Cash need in separate stress",    "1 October 2026", cash_need,       "currency units",
  "Stipulated future-service input", "31 March 2026",  future_service,  "currency units"
)
register |> as.data.frame() |> print(digits = 8, row.names = FALSE)
# sync:end medical-reporting

# Independently reconcile reported and unseen portions; no May data are used.
amounts <- setNames(register$amount, register$item)
premium_income <- amounts[["Renewal price"]] * 300
available <- premium_income - 0.10 * premium_income - 1800
stopifnot(
  abs(amounts[["Baseline unpaid estimate"]] - (277.20 + 400 + 529)) < 1e-8,
  abs(amounts[["Delay-scenario unpaid estimate"]] -
        (277.20 + 400 + (3716 / 0.55 - 4116))) < 1e-8,
  abs(available - 3 * (30.8 * 68 + 2.2 * 1684)) < 1e-8,
  amounts[["Cash need in separate stress"]] == 4000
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
    invalid[[column]][invalid$month == "March"] <- value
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

# The service and expected payment months are known, but the days are not.
# The shortest interval pairs the latest service with the earliest payment.
# For this illustration a 29 February anniversary falls on 28 February.
timing <- tribble(
  ~case,              ~service,     ~expected_payment,
  "Shortest",         "2026-03-31", "2027-05-01",
  "Longest",          "2026-03-01", "2027-05-31",
  "Across leap day",  "2027-03-01", "2028-03-01",
  "Leap day service", "2028-02-29", "2029-02-28",
  "One day later",    "2028-02-29", "2029-03-01"
) |>
  mutate(
    across(c(service, expected_payment), as.Date),
    next_year = as.integer(format(service, "%Y")) + 1L,
    month_day = format(service, "%m-%d"),
    anniversary_day = if_else(month_day == "02-29", "02-28", month_day),
    anniversary = as.Date(paste(next_year, anniversary_day, sep = "-")),
    after_anniversary = expected_payment > anniversary
  ) |>
  select(case, service, expected_payment, anniversary, after_anniversary)
cat("Calendar comparison only. Contract eligibility is not assessed.\n")
timing |> as.data.frame() |> print(row.names = FALSE)

# Check against calendar dates directly. A year spanning leap day has 366 days.
expected_dates <- as.Date(c(
  "2027-03-31", "2027-03-01", "2028-03-01", "2029-02-28", "2029-02-28"
))
elapsed <- as.integer(timing$expected_payment - timing$service)
stopifnot(
  all(timing$anniversary == expected_dates),
  identical(timing$after_anniversary, c(TRUE, TRUE, FALSE, FALSE, TRUE)),
  all(elapsed == c(365 + 31, 365 + 31 + 30 + 30, 366, 365, 366))
)
