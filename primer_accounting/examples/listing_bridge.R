source("examples/bridge.R")

# Rebuild the comparative statements from the dated source records.
records <- inputs()
closes <- close_case(records)
comparison <- statements(closes)
summary <- comparison$summary

january <- summary |> filter(month == "2026-01")
february <- summary |> filter(month == "2026-02")

# Subtract increases in operating assets and add increases in liabilities.
# Add back depreciation because it used no cash.
operating_cash <- with(february, operating_profit + depreciation -
  (net_receivables - january$net_receivables) -
  (inventory - january$inventory) -
  (prepayments - january$prepayments) +
  (payables - january$payables) +
  (utilities_due - january$utilities_due))

cat("February indirect operating cash (£)", operating_cash, "\n")
cat("February direct operating cash (£)", february$operating_cash, "\n")

# Check the original fixture after reporting the result.
stopifnot(operating_cash == february$operating_cash, operating_cash == -16700)
