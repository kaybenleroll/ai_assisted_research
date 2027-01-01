library(dplyr)
library(tidyr)

claims <- read.csv("examples/claims.csv") |>
  mutate(month = format(as.Date(record_date), "%Y-%m"))

# Group by record month. A payment reduces the liability, not the expense.
monthly <- claims |>
  summarise(amount = sum(amount), .by = c(month, kind)) |>
  pivot_wider(names_from = kind, values_from = amount, values_fill = 0) |>
  # Carry the balance forward in chronological order.
  arrange(month) |>
  mutate(incurred_claims = cumsum(estimate_change - payment))

cat("Quay incurred claims roll-forward (£)\n")
print(monthly)

# Check the original schedule or the March settlement exercise.
january <- filter(monthly, month == "2026-01")
february <- filter(monthly, month == "2026-02")
settlement <- filter(claims, record_id == "PAY-P2")
stopifnot(nrow(january) == 1, nrow(february) == 1, nrow(settlement) == 1,
          january$incurred_claims == 800, february$estimate_change == 700)
if (settlement$month == "2026-03") {
  stopifnot(february$incurred_claims == 1500)
} else {
  stopifnot(february$incurred_claims == 1200)
}
