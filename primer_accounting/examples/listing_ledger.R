library(dplyr)

events <- read.csv("examples/events.csv") |>
  mutate(across(c(posting_date, due_date), as.Date))
close <- as.Date("2026-02-28")
posted <- events |> filter(posting_date <= close)

# Start from credit invoices; attach what each customer has paid against them.
invoices <- posted |>
  filter(event_type == "credit_sale") |>
  select(invoice = source_id, party, due_date, billed = amount)
paid <- posted |>
  filter(event_type == "receipt") |>
  summarise(paid = sum(amount), .by = settles)

open_items <- invoices |>
  left_join(paid, by = join_by(invoice == settles), relationship = "one-to-one") |>
  mutate(
    paid = coalesce(paid, 0),
    outstanding = billed - paid,
    days_overdue = pmax(as.integer(close - due_date), 0)
  )

cat("Customer ledger at 28 February 2026 (£)\n")
print(open_items)

# Check the original fixture after reporting the result.
stopifnot(sum(open_items$outstanding) == 42000)
