# Reconcile Harbour's monthly profit, position, and cash flows.

source("examples/ledger.R")

statements <- function(results) {
  # Each month's adjusted trial balance has current-period income and expenses.
  summary <- bind_rows(lapply(names(results), function(month) {
    result <- results[[month]]
    tb <- result$adjusted
    revenue <- -balance_of(tb, "Revenue")
    cost <- balance_of(tb, "Cost of sales")
    profit <- -sum(filter(tb, class %in% c("income", "expense"))$balance)
    operating_profit <- profit + balance_of(tb, "Interest")

    assets <- sum(filter(tb, class == "asset")$balance)
    liabilities <- -sum(filter(tb, class == "liability")$balance)
    retained <- -balance_of(result$closed, "Retained earnings")
    equity <- -balance_of(tb, "Share capital") + retained

    # Direct cash flow comes from actual bank postings.
    flows <- result$period |>
      filter(account == "Bank") |>
      summarise(cash = sum(signed), .by = cash_flow) |>
      complete(cash_flow = c("Operating", "Investing", "Financing"),
               fill = list(cash = 0))
    flow <- function(category) flows |> filter(cash_flow == category) |> pull(cash)
    stopifnot(assets == liabilities + equity)

    tibble(
      month = month, revenue = revenue, cost_of_sales = cost,
      gross_profit = revenue - cost, shortage = balance_of(tb, "Shortage"),
      wages = balance_of(tb, "Wages"), storage = balance_of(tb, "Storage"),
      utilities = balance_of(tb, "Utilities"), depreciation = balance_of(tb, "Depreciation"),
      credit_loss = balance_of(tb, "Credit loss"), interest = balance_of(tb, "Interest"),
      operating_profit = operating_profit, profit = profit,
      cash = balance_of(tb, "Bank"), gross_receivables = balance_of(tb, "Gross receivables"),
      allowance = -balance_of(tb, "Loss allowance"),
      net_receivables = gross_receivables - allowance,
      inventory = balance_of(tb, "Inventory"), prepayments = balance_of(tb, "Prepayments"),
      equipment_net = balance_of(tb, "Equipment") + balance_of(tb, "Accumulated depreciation"),
      assets = assets, payables = -balance_of(tb, "Trade payables"),
      utilities_due = -balance_of(tb, "Utilities due"), interest_due = -balance_of(tb, "Interest due"),
      loan = -balance_of(tb, "Loan"), liabilities = liabilities,
      capital = -balance_of(tb, "Share capital"), retained = retained, equity = equity,
      operating_cash = flow("Operating"), investing_cash = flow("Investing"),
      financing_cash = flow("Financing")
    )
  }))

  # The reduction in inventory includes the shortage. The change in net
  # receivables includes credit loss. Neither expense needs a second add-back.
  # In the bridge these columns are signed cash effects, not balances.
  movement <- function(stock) stock - lag(stock, default = 0)
  bridge <- summary |>
    transmute(
      month, operating_profit, depreciation,
      net_receivables = -movement(net_receivables),
      inventory = -movement(inventory), prepayments = -movement(prepayments),
      payables = movement(payables), utilities_due = movement(utilities_due),
      operating_cash = operating_profit + depreciation + net_receivables +
        inventory + prepayments + payables + utilities_due,
      investing_cash, financing_cash,
      change_in_bank = operating_cash + investing_cash + financing_cash
    )
  stopifnot(all(bridge$operating_cash == summary$operating_cash),
            all(bridge$change_in_bank == movement(summary$cash)),
            all(summary$retained == cumsum(summary$profit)))
  list(summary = summary, bridge = bridge)
}

check_controls <- function(summary) {
  expected <- tribble(
    ~month, ~revenue, ~gross_profit, ~operating_profit, ~profit, ~cash,
    ~gross_receivables, ~net_receivables, ~assets, ~liabilities, ~equity,
    ~operating_cash, ~investing_cash, ~financing_cash,
    "2026-01", 24000, 8000, 3000, 2900, 40000, 16000, 15800, 79600, 36700, 42900,
    -8000, -12000, 60000,
    "2026-02", 38400, 14400, 8000, 7900, 23200, 42000, 41200, 85600, 34800, 50800,
    -16700, 0, -100
  )
  stopifnot(isTRUE(all.equal(select(summary, all_of(names(expected))), expected)))
}

if (sys.nframe() == 0L) {
  records <- inputs()
  closes <- close_case(records)
  result <- statements(closes)
  cat("Comparative statements (£)\n")
  print(pivot_longer(result$summary, -month, names_to = "measure") |>
          pivot_wider(names_from = month), n = Inf)
  cat("\nIndirect cash reconciliation (£)\n")
  print(pivot_longer(result$bridge, -month, names_to = "measure") |>
          pivot_wider(names_from = month), n = Inf)
  check_controls(result$summary)
}
