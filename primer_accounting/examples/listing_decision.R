source("examples/bridge.R")

records <- inputs()
closes <- close_case(records)
comparison <- statements(closes)
summary <- comparison$summary

february <- summary |> filter(month == "2026-02")
stopifnot(nrow(february) == 1)
cash <- february$cash
commitments <- read_table("march_commitments", "date") |>
  filter(date <= as.Date("2026-03-06"))
available <- cash + sum(commitments$amount)

# Contribution measures the gain. Cash and crew determine feasibility.
# Later receipts and outlays belong to the full dated cash calendar.
offers <- read_table("offers") |>
  mutate(
    purchase = units * unit_cost,
    contribution = units * (price - unit_cost - unit_power) - freight,
    cash_after_purchase = available - purchase,
    passes_screen = cash_after_purchase >= 0 & crew_hours <= 8
  )
screened <- offers |> filter(passes_screen)

cat("6 March purchase funding and capacity screen, J17 unpaid (£, hours)\n")
offers |>
  select(offer, contribution, cash_after_purchase, crew_hours, passes_screen) |>
  print()
cat("Check subsequent dated payments and the decline option before choosing.\n")

# Check the original fixture after reporting the result.
stopifnot(identical(screened$offer, "B"))
