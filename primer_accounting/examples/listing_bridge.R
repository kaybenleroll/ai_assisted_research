source("examples/bridge.R")

# Rebuild the comparative statements from the dated source records.
summary <- statements(close_case(inputs()))$summary
january <- summary |> filter(month == "2026-01")
february <- summary |> filter(month == "2026-02")

# Each movement has its own cash sign. Depreciation is non-cash.
operating_cash <- with(february, operating_profit + depreciation -
  (net_receivables - january$net_receivables) -
  (inventory - january$inventory) -
  (prepayments - january$prepayments) +
  (payables - january$payables) +
  (utilities_due - january$utilities_due))

cat("February indirect operating cash (£)", operating_cash, "\n")
cat("February direct operating cash (£)", february$operating_cash, "\n")
stopifnot(operating_cash == february$operating_cash, operating_cash == -16700)
