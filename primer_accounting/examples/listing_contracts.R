library(dplyr)
library(tidyr)

claims <- read.csv("examples/claims.csv") |>
  mutate(month = format(as.Date(record_date), "%Y-%m"))

# Estimate changes raise incurred claims; payments settle recognisable debts.
monthly <- claims |>
  summarise(amount = sum(amount), .by = c(month, kind)) |>
  pivot_wider(names_from = kind, values_from = amount, values_fill = 0) |>
  arrange(month) |>
  mutate(incurred_claims = cumsum(estimate_change - payment))
cat("Quay incurred claims roll-forward (£)\n")
print(monthly)
february <- filter(monthly, month == "2026-02")
stopifnot(nrow(february) == 1, february$incurred_claims == 1200)
