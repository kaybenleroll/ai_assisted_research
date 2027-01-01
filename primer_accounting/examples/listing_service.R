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
schedule_pence <- tibble(month = months) |>
  left_join(service, by = "month", relationship = "one-to-one") |>
  mutate(
    cash_receipt = if_else(month == receipt_month, price, 0),
    revenue = coalesce(revenue, 0),
    remaining_service = cumsum(cash_receipt - revenue)
  )

# The receipt belongs to its calendar month; the liability is a closing balance.
schedule <- schedule_pence |> mutate(across(-month, ~ .x / 100))
cat("Beacon subscription schedule (£)\n")
print(mutate(schedule, across(-month, ~ sprintf("%.2f", .x))), n = Inf)

# Check the original pence amounts, independent of display rounding.
stopifnot(nrow(schedule_pence) == length(months),
          sum(schedule_pence$cash_receipt) == price, sum(schedule_pence$revenue) == price,
          last(schedule_pence$remaining_service) == 0)

# Check the worked January-start cases in pence, without fixing other inputs.
if (beacon$start_date == as.Date("2026-01-01") && beacon$months == 12) {
  february <- filter(schedule_pence, month == as.Date("2026-02-01"))
  stopifnot(nrow(february) == 1)
  if (price == 120000 && beacon$receipt_date == as.Date("2026-01-01")) {
    stopifnot(nrow(schedule_pence) == 12, february$remaining_service == 100000)
  }
  if (price == 120601 && beacon$receipt_date == as.Date("2025-12-31")) {
    stopifnot(nrow(schedule_pence) == 13, first(schedule_pence$cash_receipt) == 120601,
              all(schedule_pence$revenue == c(0, 10051, rep(10050, 11))),
              february$remaining_service == 100500)
  }
}
