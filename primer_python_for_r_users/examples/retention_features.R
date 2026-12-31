library(dplyr)
library(lubridate)

# The shared fixture uses UTC calendar dates and amounts in currency units.
txns <- tibble::tribble(
  ~customer_id, ~txn_date,    ~amount,
             1, "2024-12-01",    10.0,
             2, "2024-12-01",    30.0,
             3, "2024-12-01",    20.0,
             4, "2024-12-01",    40.0,
             5, "2025-02-01",    15.0,
             6, "2025-02-01",    35.0,
             7, "2024-12-01",    12.0,
             8, "2025-02-01",    22.0
) |>
  mutate(txn_date = as.Date(txn_date))

aggregate_transactions <- function(txns) {
  if (anyNA(txns[c("customer_id", "txn_date", "amount")])) {
    stop("Missing transaction ID, date or amount")
  }

  dated <- txns |>
    mutate(feature_month = floor_date(txn_date, "month"))
  if (anyDuplicated(dated[c("customer_id", "feature_month")])) {
    stop("Expected one transaction per customer-month")
  }

  dated |>
    group_by(customer_id, feature_month) |>
    summarise(
      orders = n(),
      revenue = sum(amount),
      avg_basket = mean(amount),
      .groups = "drop"
    )
}

features <- aggregate_transactions(txns)
print(features)


# Verification
stopifnot(
  nrow(features) == 8,
  all(features$orders == 1),
  sum(features$revenue) == 184,
  identical(features, aggregate_transactions(txns[8:1, ]))
)

raised <- function(expr) inherits(try(expr, silent = TRUE), "try-error")
stopifnot(
  raised(aggregate_transactions(bind_rows(txns, txns[1, ]))),
  raised(aggregate_transactions(mutate(txns, customer_id = NA_integer_))),
  raised(aggregate_transactions(mutate(txns, amount = NA_real_)))
)

changed <- txns |>
  mutate(amount = if_else(customer_id == 5, 30, amount)) |>
  aggregate_transactions()
customer_5 <- changed |> filter(customer_id == 5)
stopifnot(
  customer_5$orders == 1,
  customer_5$revenue == 30,
  customer_5$avg_basket == 30,
  identical(filter(changed, customer_id != 5), filter(features, customer_id != 5))
)

moved <- txns |>
  mutate(txn_date = if_else(customer_id == 5, as.Date("2025-02-28"), txn_date))
stopifnot(identical(features, aggregate_transactions(moved)))
march <- moved |>
  mutate(txn_date = if_else(customer_id == 5, as.Date("2025-03-01"), txn_date)) |>
  aggregate_transactions() |>
  filter(customer_id == 5)
stopifnot(march$feature_month == as.Date("2025-03-01"))
