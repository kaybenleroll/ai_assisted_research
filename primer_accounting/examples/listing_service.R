library(dplyr)

contracts <- read.csv("examples/service_contracts.csv") |>
  mutate(across(c(receipt_date, start_date), as.Date))
beacon <- contracts |> filter(company == "Beacon")
stopifnot(nrow(beacon) == 1)
receipt_month <- as.Date(format(beacon$receipt_date, "%Y-%m-01"))
service_months <- seq.Date(beacon$start_date, by = "month",
                           length.out = beacon$months)
months <- seq.Date(min(receipt_month, min(service_months)),
                   max(service_months), by = "month")

# Split the price in pence; the earliest service months receive any spare pennies.
price <- round(beacon$amount * 100)
service <- tibble(
  month = service_months,
  revenue = price %/% beacon$months +
    (seq_along(service_months) <= price %% beacon$months)
)
schedule <- tibble(month = months) |>
  left_join(service, by = "month") |>
  mutate(cash_receipt = if_else(month == receipt_month, price, 0),
         revenue = coalesce(revenue, 0),
         remaining_service = cumsum(cash_receipt - revenue))
stopifnot(sum(schedule$revenue) == price, last(schedule$remaining_service) == 0)

# The receipt belongs to its calendar month; the liability is a closing balance.
schedule <- schedule |> mutate(across(-month, ~ .x / 100))
cat("Beacon subscription schedule (£)\n")
print(select(schedule, month, cash_receipt, revenue, remaining_service), n = Inf)
february <- filter(schedule, month == as.Date("2026-02-01"))
stopifnot(nrow(february) == 1, february$remaining_service == 1000)
