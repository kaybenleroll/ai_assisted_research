source("examples/bridge.R")

summary <- statements(close_case(inputs()))$summary
february <- summary |> filter(month == "2026-02")
stopifnot(nrow(february) == 1)
cash <- february$cash
commitments <- read_table("march_commitments", "date") |>
  filter(date <= as.Date("2026-03-06"))
available <- cash + sum(commitments$amount)

# Screen funding at the 6 March purchase and check crew capacity.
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
print(select(offers, offer, contribution, cash_after_purchase, crew_hours, passes_screen))
cat("Check subsequent dated payments and the decline option before choosing.\n")
stopifnot(identical(screened$offer, "B"))
