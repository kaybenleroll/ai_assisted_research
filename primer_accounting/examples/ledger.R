# Harbour: turn source documents into a journal and two management closes.

library(dplyr)
library(tidyr)

read_table <- function(name, dates = character()) {
  data <- read.csv(
    file.path("examples", paste0(name, ".csv")), na.strings = c("", "NA")
  )
  data |> mutate(across(all_of(dates), as.Date)) |> as_tibble()
}

inputs <- function() {
  list(
    events = read_table("events", c("event_date", "posting_date", "due_date")),
    bank = read_table("bank", "cleared_date"),
    warehouse = read_table("warehouse", "date"),
    closes = read_table("close_inputs", "close_date"),
    evidence = read_table("open_items_evidence", "close_date")
  )
}

pairs_to_lines <- function(pairs) {
  # Keep both journal lines tied to the same source and posting reference.
  lines <- pairs |>
    select(source_id, posting, posting_date, cash_flow, amount, debit, credit) |>
    pivot_longer(c(debit, credit), names_to = "side", values_to = "account") |>
    mutate(
      # A negative adjustment reverses the original debit and credit.
      side = if_else(amount >= 0, side, if_else(side == "debit", "credit", "debit")),
      amount = abs(amount),
      signed = if_else(side == "debit", amount, -amount)
    ) |>
    select(-amount)
  balanced <- lines |> summarise(total = sum(signed), .by = c(source_id, posting, posting_date))
  stopifnot(all(balanced$total == 0))
  lines
}

trial_balance <- function(journal) {
  accounts <- read_table("accounts")
  stopifnot(all(journal$account %in% accounts$account))
  balances <- journal |> summarise(balance = sum(signed), .by = account)
  accounts |>
    left_join(balances, by = "account") |>
    mutate(
      balance = coalesce(balance, 0),
      debit = pmax(balance, 0),
      credit = pmax(-balance, 0)
    )
}

balance_of <- function(tb, name) {
  # Each account appears exactly once, including accounts with zero balance.
  tb |> filter(account == name) |> pull(balance)
}

ordinary_journal <- function(events, warehouse) {
  stopifnot(!anyDuplicated(events$source_id), !anyDuplicated(warehouse$warehouse_id))
  stopifnot(all(events$posting_date == events$event_date))

  stock_events <- events |> filter(!is.na(units))
  stopifnot(all(stock_events$units * stock_events$unit_price == stock_events$amount))

  # Match signed receipt/dispatch quantities against separate warehouse evidence.
  movements <- stock_events |>
    full_join(warehouse, by = "source_id", suffix = c("", "_warehouse"),
              relationship = "one-to-one") |>
    mutate(expected_units = if_else(event_type == "purchase", units, -units))
  stopifnot(all(movements$party == movements$party_warehouse))
  stopifnot(all(movements$event_date == movements$date))
  stopifnot(all(movements$expected_units == movements$units_warehouse))
  stopifnot(all(movements$unit_cost == 200))
  stopifnot(all(filter(movements, event_type == "purchase")$unit_price == 200))

  invoices <- events |> filter(event_type %in% c("credit_sale", "purchase"))
  settlements <- events |> filter(event_type %in% c("receipt", "supplier_payment"))
  matched <- settlements |>
    left_join(invoices, by = join_by(settles == source_id),
              suffix = c("", "_invoice"), relationship = "many-to-one") |>
    mutate(expected_type = if_else(event_type == "receipt", "credit_sale", "purchase"))
  stopifnot(all(matched$party == matched$party_invoice))
  stopifnot(all(matched$event_date >= matched$event_date_invoice))
  stopifnot(all(matched$expected_type == matched$event_type_invoice))

  # Delivery generates revenue and inventory cost, irrespective of settlement.
  pairs <- events |>
    left_join(read_table("posting_rules"), by = "event_type",
              relationship = "many-to-many") |>
    left_join(select(warehouse, source_id, unit_cost), by = "source_id",
              relationship = "many-to-one") |>
    mutate(amount = if_else(basis == "amount", amount, units * unit_cost))
  stopifnot(!anyNA(pairs$posting))

  pairs_to_lines(pairs)
}

open_items <- function(events, close_date, invoice_type, payment_type) {
  posted <- events |> filter(posting_date <= close_date)
  invoices <- posted |>
    filter(event_type == invoice_type) |>
    select(invoice = source_id, party, due_date, billed = amount)
  paid <- posted |>
    filter(event_type == payment_type) |>
    summarise(paid = sum(amount), .by = settles)
  items <- invoices |>
    left_join(paid, by = join_by(invoice == settles), relationship = "one-to-one") |>
    mutate(
      paid = coalesce(paid, 0),
      outstanding = billed - paid,
      days_overdue = pmax(as.integer(close_date - due_date), 0)
    )
  stopifnot(all(items$outstanding >= 0))
  items
}

bank_reconciliation <- function(journal, bank, close_date) {
  stopifnot(!anyDuplicated(bank$bank_id))
  book <- journal |>
    filter(account == "Bank", posting_date <= close_date) |>
    summarise(book = sum(signed), .by = source_id)
  statement <- bank |>
    filter(cleared_date <= close_date) |>
    summarise(statement = sum(amount), .by = source_id)

  full_join(book, statement, by = "source_id") |>
    mutate(across(c(book, statement), ~ coalesce(.x, 0)),
           difference = book - statement)
}

validate_accrual_settlements <- function(events, closes) {
  # The close register identifies each accrued bill and its expected payee.
  bills <- bind_rows(
    closes |> transmute(bill = utility_bill_id, close_date, billed = utility_incurred,
                        expected_type = "utility_payment", expected_party = "Utility provider"),
    closes |> transmute(bill = interest_statement_id, close_date, billed = interest_incurred,
                        expected_type = "interest_payment", expected_party = "Bank")
  )
  stopifnot(!anyNA(bills$bill), !anyDuplicated(bills$bill),
            !any(bills$bill %in% events$source_id), all(bills$billed >= 0))
  matched <- events |>
    filter(event_type %in% c("utility_payment", "interest_payment")) |>
    left_join(bills, by = join_by(settles == bill), relationship = "many-to-one")
  stopifnot(all(matched$event_type == matched$expected_type),
            all(matched$party == matched$expected_party),
            all(matched$posting_date > matched$close_date),
            all(matched$amount > 0))
  # Match all part-payments to the individual bill, rather than the control total.
  paid <- matched |> summarise(paid = sum(amount), .by = c(settles, billed))
  stopifnot(all(paid$paid <= paid$billed))
}

close_case <- function(data, reconcile = TRUE) {
  events <- data$events
  warehouse <- data$warehouse
  validate_accrual_settlements(events, data$closes)
  ordinary <- ordinary_journal(events, warehouse)
  journal <- ordinary |> filter(FALSE)
  results <- list()
  previous_close <- as.Date("2025-12-31")
  previous_count <- 0

  # Acquisition/availability and payment/service start coincide on the first
  # of a month. Allocate only months within the recorded service or asset life.
  allocations <- events |>
    filter(event_type %in% c("equipment", "storage")) |>
    mutate(monthly = amount / terms_months)
  stopifnot(all(format(allocations$event_date, "%d") == "01"),
            all(allocations$terms_months > 0),
            all(allocations$terms_months %% 1 == 0),
            all(allocations$monthly %% 1 == 0))
  allocations <- allocations |>
    inner_join(tribble(
      ~event_type, ~posting, ~debit, ~credit,
      "storage", "monthly_service", "Storage", "Prepayments",
      "equipment", "depreciation", "Depreciation", "Accumulated depreciation"
    ), by = "event_type", relationship = "many-to-one")

  # Iterate chronologically because February starts from January's closed books.
  for (date_text in as.character(sort(data$closes$close_date))) {
    date <- as.Date(date_text)
    close <- data$closes |> filter(close_date == date)
    period <- ordinary |> filter(posting_date > previous_close, posting_date <= date)
    journal <- bind_rows(journal, period)
    unadjusted <- trial_balance(journal)

    count_expected <- previous_count + sum(warehouse |>
      filter(.data$date > previous_close, .data$date <= .env$date) |> pull(units))
    stopifnot(balance_of(unadjusted, "Inventory") == count_expected * 200)
    shortage <- (count_expected - close$physical_units) * 200

    # Charge the difference to the new allowance target, rather than the target.
    loss_change <- close$closing_allowance + balance_of(unadjusted, "Loss allowance")
    adjustments <- tibble(
      source_id = c(close$utility_bill_id, close$interest_statement_id,
                    close$count_id, close$allowance_id),
      posting = c("accrual", "accrual", "shortage", "allowance"),
      debit = c("Utilities", "Interest", "Shortage", "Credit loss"),
      credit = c("Utilities due", "Interest due", "Inventory", "Loss allowance"),
      amount = c(close$utility_incurred, close$interest_incurred, shortage, loss_change)
    )
    # Count months from the actual source date, including only active terms.
    monthly <- allocations |>
      mutate(elapsed = 12 * (as.integer(format(date, "%Y")) -
                              as.integer(format(event_date, "%Y"))) +
               as.integer(format(date, "%m")) - as.integer(format(event_date, "%m"))) |>
      filter(elapsed >= 0, elapsed < terms_months) |>
      transmute(source_id, posting, debit, credit, amount = monthly)
    adjustments <- bind_rows(adjustments, monthly) |>
      mutate(posting_date = date, cash_flow = "") |>
      pairs_to_lines()
    journal <- bind_rows(journal, adjustments)
    adjusted <- trial_balance(journal)

    customers <- open_items(events, date, "credit_sale", "receipt")
    suppliers <- open_items(events, date, "purchase", "supplier_payment")
    bank_tie <- bank_reconciliation(journal, data$bank, date)
    stopifnot(sum(adjusted$debit) == sum(adjusted$credit))
    stopifnot(sum(customers$outstanding) == balance_of(adjusted, "Gross receivables"))
    stopifnot(sum(suppliers$outstanding) == -balance_of(adjusted, "Trade payables"))

    if (reconcile) {
      stopifnot(all(bank_tie$difference == 0))
      items <- bind_rows(mutate(customers, kind = "customer"),
                         mutate(suppliers, kind = "supplier"))
      evidence <- data$evidence |> filter(close_date == date)
      check <- full_join(items, evidence, by = c("party", "invoice", "kind"),
                         relationship = "one-to-one")
      stopifnot(all(check$outstanding == check$confirmed_amount))
    }

    # Close only temporary accounts. Their balances reappear in retained earnings.
    closing <- adjusted |>
      filter(class %in% c("income", "expense")) |>
      transmute(account, signed = -balance, posting = account)
    retained <- closing |> transmute(account = "Retained earnings", signed = -signed, posting)
    closing <- bind_rows(closing, retained) |>
      mutate(
        source_id = paste0("CLOSE-", format(date, "%Y-%m")),
        posting_date = date,
        cash_flow = "",
        side = if_else(signed >= 0, "debit", "credit")
      )
    next_journal <- bind_rows(journal, closing)
    closed <- trial_balance(next_journal)
    stopifnot(all(filter(closed, class %in% c("income", "expense"))$balance == 0))
    stopifnot(sum(closed$balance) == 0)

    results[[format(date, "%Y-%m")]] <- list(
      unadjusted = unadjusted, adjustments = adjustments, adjusted = adjusted,
      closing = closing, closed = closed, journal = journal,
      customers = customers, suppliers = suppliers, bank_tie = bank_tie,
      period = period, count_expected = count_expected
    )
    journal <- next_journal
    previous_close <- date
    previous_count <- close$physical_units
  }

  results
}

error_exercises <- function(data, results) {
  january <- results[["2026-01"]]
  february <- results[["2026-02"]]
  jan_date <- as.Date("2026-01-31")
  feb_date <- as.Date("2026-02-28")

  # Reject the unbalanced export. If suspense has been posted, reverse suspense
  # and restore only the customer credit without repeating the bank debit.
  missing <- january$journal |> filter(source_id == "R29", account == "Gross receivables")
  broken <- january$journal |> anti_join(missing, by = c("source_id", "account"))
  stopifnot(sum(broken$signed) == 5000)
  suspense <- missing |> mutate(account = "Suspense")
  repaired <- bind_rows(
    broken, suspense,
    mutate(suspense, signed = 5000, side = "debit", source_id = "FIX-SUSPENSE"),
    mutate(missing, source_id = "FIX-SUSPENSE")
  ) |> trial_balance()
  stopifnot(balance_of(repaired, "Suspense") == 0,
            balance_of(repaired, "Gross receivables") == 16000,
            balance_of(repaired, "Bank") == 40000)

  # A duplicate balances but leaves an unmatched bank entry.
  duplicate <- february$journal |> filter(source_id == "R20") |> mutate(posting = "duplicate")
  wrong <- bind_rows(february$journal, duplicate)
  wrong_tb <- trial_balance(wrong)
  stopifnot(sum(wrong_tb$balance) == 0,
            balance_of(wrong_tb, "Bank") == 29200,
            balance_of(wrong_tb, "Gross receivables") == 36000)
  mismatch <- bank_reconciliation(wrong, data$bank, feb_date) |> filter(source_id == "R20")
  stopifnot(mismatch$difference == 6000)

  reversal <- duplicate |>
    mutate(signed = -signed, posting = "reverse_duplicate",
           side = if_else(side == "debit", "credit", "debit"))
  corrected <- bind_rows(wrong, reversal)
  stopifnot(all(trial_balance(corrected)$balance == february$adjusted$balance))
  stopifnot(all(bank_reconciliation(corrected, data$bank, feb_date)$difference == 0))

  # A genuine timing difference requires no entry in the ledger.
  later_clearing <- data$bank |>
    mutate(cleared_date = if_else(source_id == "R29", as.Date("2026-02-01"), cleared_date))
  timing <- bank_reconciliation(january$journal, later_clearing, jan_date)
  stopifnot(sum(timing$statement) + sum(filter(timing, source_id == "R29")$difference) == 40000)

  # Change the receipt date itself and move the corroborating bank line.
  later <- data
  later$events <- data$events |>
    mutate(across(c(event_date, posting_date),
                  ~ if_else(source_id == "R20", as.Date("2026-03-01"), .x)))
  later$bank <- data$bank |>
    mutate(cleared_date = if_else(source_id == "R20", as.Date("2026-03-01"), cleared_date))
  changed <- close_case(later, reconcile = FALSE)
  stopifnot(balance_of(changed[["2026-02"]]$adjusted, "Bank") == 17200,
            balance_of(changed[["2026-02"]]$adjusted, "Gross receivables") == 48000,
            all(changed[["2026-02"]]$bank_tie$difference == 0))

  # Reject a remittance with no matching invoice before posting it.
  bad_events <- data$events |>
    mutate(settles = if_else(source_id == "R20", "UNKNOWN", settles))
  stopifnot(inherits(try(ordinary_journal(bad_events, data$warehouse), silent = TRUE),
                     "try-error"))

  # Simulate charging £800 instead of £600, on top of the £200 allowance.
  wrong_allowance <- february$adjustments |>
    filter(source_id == "ALLOW-FEB") |> mutate(signed = signed / 3)
  wrong_loss <- bind_rows(february$journal, wrong_allowance) |> trial_balance()
  stopifnot(balance_of(wrong_loss, "Loss allowance") == -1000,
            balance_of(wrong_loss, "Credit loss") == 800)

  cat("\nFebruary duplicate bank mismatch (£)\n")
  print(mismatch)
  cat("\nJanuary timing item (£)\n")
  print(filter(timing, source_id == "R29"))
  cat("\nChanged receipt date (£)\n")
  print(filter(changed[["2026-02"]]$adjusted, account %in% c("Bank", "Gross receivables")))
}

changed_input_checks <- function(data) {
  # The February asset purchase leaves no equipment or depreciation in January.
  moved <- data
  moved$events <- data$events |>
    mutate(across(c(event_date, posting_date),
                  ~ if_else(source_id == "E01", as.Date("2026-02-01"), .x)))
  moved$bank <- data$bank |>
    mutate(cleared_date = if_else(source_id == "E01", as.Date("2026-02-01"), cleared_date))
  result <- close_case(moved)
  january <- result[["2026-01"]]$adjusted
  february <- result[["2026-02"]]$adjusted
  stopifnot(all(filter(january, account %in% c("Equipment", "Depreciation",
                                              "Accumulated depreciation"))$balance == 0),
            balance_of(january, "Bank") == 52000,
            balance_of(february, "Equipment") == 12000,
            balance_of(february, "Depreciation") == 200,
            balance_of(february, "Accumulated depreciation") == -200,
            balance_of(february, "Bank") == 23200,
            balance_of(result[["2026-02"]]$closed, "Retained earnings") == -11000)

  # Service is consumed in January if its term is shortened to one month.
  short <- data
  short$events <- data$events |> mutate(terms_months = if_else(source_id == "W01", 1, terms_months))
  result <- close_case(short)
  stopifnot(balance_of(result[["2026-01"]]$adjusted, "Storage") == 6000,
            balance_of(result[["2026-02"]]$adjusted, "Storage") == 0,
            balance_of(result[["2026-02"]]$adjusted, "Prepayments") == 0)

  # Reject unknown, wrong-type and future bills for both settlement types.
  for (payment in c("UPF", "IPF")) {
    wrong_bills <- if (payment == "UPF") c("UNKNOWN", "I-JAN", "U-FEB") else
      c("UNKNOWN", "U-JAN", "I-FEB")
    for (bill in wrong_bills) {
      bad <- data
      bad$events <- data$events |> mutate(settles = if_else(source_id == payment, bill, settles))
      stopifnot(inherits(try(close_case(bad, reconcile = FALSE), silent = TRUE), "try-error"))
    }
    bad <- data
    bad$events <- data$events |> mutate(party = if_else(source_id == payment, "Other", party))
    stopifnot(inherits(try(close_case(bad, reconcile = FALSE), silent = TRUE), "try-error"))
    bad$events <- data$events |> mutate(amount = if_else(source_id == payment, amount + 1, amount))
    stopifnot(inherits(try(close_case(bad, reconcile = FALSE), silent = TRUE), "try-error"))
  }

  # Several individually plausible payments can still overpay in total.
  excessive <- data
  extra <- data$events |> filter(source_id == "UPF") |>
    mutate(source_id = "UPF-EXTRA", amount = 1)
  excessive$events <- bind_rows(data$events, extra)
  stopifnot(inherits(try(close_case(excessive, reconcile = FALSE), silent = TRUE), "try-error"))

  # A valid part-payment keeps the unpaid January portion alongside February's bill.
  partial <- data
  partial$events <- data$events |> mutate(amount = if_else(source_id == "UPF", 250, amount))
  partial$bank <- data$bank |> mutate(amount = if_else(source_id == "UPF", -250, amount))
  february <- close_case(partial)[["2026-02"]]$adjusted
  stopifnot(balance_of(february, "Utilities due") == -1050, balance_of(february, "Bank") == 23550)
  cat("Changed acquisition, expired service, and settlement references: passed\n")
}


if (sys.nframe() == 0L) {
  data <- inputs()
  results <- close_case(data)

  for (month in names(results)) {
    result <- results[[month]]
    cat("\n", month, " journal of ordinary transactions (£)\n", sep = "")
    print(arrange(result$period, posting_date, source_id, posting), n = Inf, width = Inf)
    cat("\n", month, " unadjusted trial balance (£)\n", sep = "")
    print(select(result$unadjusted, account, debit, credit), n = Inf)
    cat("\n", month, " adjustments (£)\n", sep = "")
    print(result$adjustments, n = Inf, width = Inf)
    cat("\n", month, " adjusted trial balance (£)\n", sep = "")
    print(select(result$adjusted, account, debit, credit), n = Inf)
    cat("\n", month, " closing entries (£)\n", sep = "")
    print(result$closing, n = Inf, width = Inf)
    cat("\n", month, " customer open items (£)\n", sep = "")
    print(result$customers, width = Inf)
    cat("\n", month, " supplier open items (£)\n", sep = "")
    print(result$suppliers, width = Inf)
    cat("\n", month, " bank tie (£)\n", sep = "")
    print(result$bank_tie, n = Inf)
  }

  stopifnot(sum(results[["2026-01"]]$adjusted$debit) == 101100,
            sum(results[["2026-02"]]$adjusted$debit) == 117300,
            balance_of(results[["2026-02"]]$closed, "Retained earnings") == -10800)
  error_exercises(data, results)
  changed_input_checks(data)
}
