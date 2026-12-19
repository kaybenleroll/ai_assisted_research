library(dplyr)

contracts <- read.csv("examples/service_contracts.csv")
beacon <- contracts |> filter(company == "Beacon")
stopifnot(nrow(beacon) == 1)

# Pay once, earn revenue month by month as access is provided.
# Each row represents a whole service month, with service owed at its end.
schedule <- tibble(
  service_month = format(
    seq.Date(as.Date(beacon$start_date), by = "month", length.out = beacon$months),
    "%Y-%m"
  ),
  revenue_earned_in_month = beacon$amount / beacon$months
) |>
  mutate(service_owed_at_month_end = beacon$amount - cumsum(revenue_earned_in_month))

cat("Beacon subscription schedule (£)\n")
print(schedule, n = Inf)
february <- filter(schedule, service_month == "2026-02")
stopifnot(nrow(february) == 1, february$service_owed_at_month_end == 1000)
