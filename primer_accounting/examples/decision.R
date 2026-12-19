# Use the corrected close for a flexible budget and indivisible order decision.

source("examples/bridge.R")

budget_comparison <- function(summary, events) {
  budget <- read_table("budget") |> mutate(scenario = "Original")
  actual_units <- events |>
    filter(format(posting_date, "%Y-%m") == "2026-02",
           event_type %in% c("credit_sale", "cash_sale")) |>
    summarise(units = sum(units)) |> pull(units)

  # Flex volume alone, preserving budgeted prices and cost behaviour.
  flexible <- budget |> mutate(units = actual_units, scenario = "Flexible")
  columns <- c("revenue", "cost_of_sales", "wages", "storage", "utilities",
               "depreciation", "credit_loss", "shortage", "interest")
  plans <- bind_rows(budget, flexible) |>
    mutate(
      revenue = units * price,
      cost_of_sales = units * unit_cost,
      utilities = utilities_fixed + units * unit_power
    ) |> select(scenario, all_of(columns))
  actual <- summary |> filter(month == "2026-02") |>
    transmute(scenario = "Actual", across(all_of(columns)))
  expenses <- c("wages", "storage", "utilities", "depreciation", "credit_loss",
                "shortage", "interest")
  comparison <- bind_rows(plans, actual) |>
    mutate(gross_profit = revenue - cost_of_sales,
           profit = gross_profit - rowSums(pick(all_of(expenses))))
  variances <- comparison |>
    pivot_longer(-scenario, names_to = "measure") |>
    pivot_wider(names_from = scenario)
  volume <- variances |> filter(measure == "profit") |> transmute(
    measure = "Volume", change = Flexible - Original
  )
  price <- variances |> filter(measure == "revenue") |> transmute(
    measure = "Price", change = Actual - Flexible
  )
  variance <- bind_rows(volume, price, variances |>
    filter(measure %in% c("cost_of_sales", expenses)) |>
    transmute(measure, change = Flexible - Actual))
  stopifnot(sum(variance$change) == 2400, volume$change == 2100, price$change == 1200)
  list(comparison = comparison, variance = variance)
}

order_scenarios <- function(opening_bank, overdue, freight_increase = 800) {
  commitments <- read_table("march_commitments", "date")
  offer_dates <- c("purchase_date", "delivery_date", "receipt_date", "expenses_date")
  offers <- read_table("offers", offer_dates)

  # Declining has zero new costs, revenue and crew hours but uses the
  # same calendar as accepting either offer, including existing commitments.
  decline <- offers |> distinct(across(all_of(offer_dates)))
  stopifnot(nrow(decline) == 1)
  decline <- decline |>
    mutate(offer = "Decline", units = 0, price = 0, crew_hours = 0,
           unit_cost = 0, unit_power = 0, freight = 0)
  offers <- bind_rows(offers, decline)

  scenarios <- tribble(
    ~scenario, ~collection, ~extra_a_freight, ~delayed,
    "Unpaid J17", 0, 0, FALSE,
    "J17 collected", overdue, 0, FALSE,
    "J17 collected; A freight rises", overdue, freight_increase, FALSE,
    "Own receipts delayed", 0, 0, TRUE
  )
  options <- cross_join(scenarios, offers) |>
    mutate(
      freight = freight + if_else(offer == "A", extra_a_freight, 0),
      purchase = units * unit_cost,
      proceeds = units * price,
      expenses = units * unit_power + freight,
      contribution = proceeds - purchase - expenses,
      per_hour = if_else(crew_hours > 0, contribution / crew_hours, NA_real_),
      receipt_date = receipt_date + if_else(delayed, 4, 0)
    )

  # Build a dated cash calendar for each indivisible offer and scenario.
  # The minimum cash balance, as well as crew hours, determines feasibility.
  calendars <- options |>
    group_by(scenario, offer) |>
    group_modify(function(option, key) {
      flows <- tibble(
        date = c(as.Date("2026-03-05"), option$purchase_date, option$delivery_date,
                 option$receipt_date, option$expenses_date),
        description = c("J17 collection", "New stock", "Delivery", "Offer receipt",
                        "Incremental costs"),
        amount = c(option$collection, -option$purchase, 0, option$proceeds, -option$expenses)
      )
      bind_rows(commitments, flows) |>
        filter(date <= as.Date("2026-03-17")) |>
        summarise(amount = sum(amount), .by = date) |>
        arrange(date) |>
        mutate(cash = opening_bank + cumsum(amount))
    }) |> ungroup()

  comparison <- calendars |>
    left_join(options, by = c("scenario", "offer"), relationship = "many-to-one") |>
    summarise(
      contribution = unique(contribution),
      per_hour = unique(per_hour),
      cash_after_purchase = cash[date == purchase_date],
      minimum_cash = min(cash),
      cash_at_17_march = cash[date == as.Date("2026-03-17")],
      feasible = all(cash >= 0 & crew_hours <= 8),
      .by = c(scenario, offer)
    )
  winners <- comparison |>
    filter(feasible) |>
    slice_max(contribution, by = scenario, n = 1, with_ties = TRUE) |>
    select(scenario, offer)
  list(comparison = comparison, calendars = calendars, winners = winners)
}

if (sys.nframe() == 0L) {
  data <- inputs()
  closes <- close_case(data)
  summary <- statements(closes)$summary
  budget <- budget_comparison(summary, data$events)

  # Flex only the units sold within the February 2026 reporting period.
  other_year <- data$events |> filter(source_id == "F24") |>
    mutate(source_id = "F24-2027", posting_date = as.Date("2027-02-24"))
  stopifnot(nrow(other_year) == 1)
  cross_year <- budget_comparison(summary, bind_rows(data$events, other_year))
  stopifnot(identical(cross_year, budget))

  feb_bank <- summary |> filter(month == "2026-02") |> pull(cash)
  overdue <- closes[["2026-02"]]$customers |>
    filter(days_overdue > 0) |> summarise(amount = sum(outstanding)) |> pull(amount)
  orders <- order_scenarios(feb_bank, overdue)

  cat("Original, flexible and actual February budget (£)\n")
  print(budget$comparison |> pivot_longer(-scenario, names_to = "measure") |>
          pivot_wider(names_from = scenario), n = Inf)
  cat("\nProfit variances (£)\n")
  print(budget$variance)
  cat("\nOrder feasibility and contribution (£; £/hour)\n")
  print(orders$comparison, n = Inf, width = Inf)
  cat("\nDated cash calendars (£)\n")
  print(orders$calendars, n = Inf)
  cat("\nBest feasible offers\n")
  print(orders$winners)

  expected <- tribble(
    ~scenario, ~offer,
    "Unpaid J17", "B",
    "J17 collected", "A",
    "J17 collected; A freight rises", "B",
    "Own receipts delayed", "B"
  )
  stopifnot(nrow(anti_join(expected, orders$winners, by = c("scenario", "offer"))) == 0)
  stopifnot(filter(orders$comparison, scenario == "Unpaid J17", offer == "A")$cash_after_purchase == -2100)
  stopifnot(filter(orders$comparison, scenario == "J17 collected", offer == "A")$cash_after_purchase == 7900)
  stopifnot(filter(orders$comparison, scenario == "Own receipts delayed", offer == "B")$cash_at_17_march == 1700)

  # At £1,000 freight, both feasible offers contribute £3,600.
  tie <- order_scenarios(23200, 10000, freight_increase = 600)
  tied <- tie$comparison |>
    filter(scenario == "J17 collected; A freight rises", offer %in% c("A", "B"))
  tied_winners <- tie$winners |> filter(scenario == "J17 collected; A freight rises")
  stopifnot(nrow(tied) == 2, all(tied$contribution == 3600), all(tied$feasible),
            nrow(tied_winners) == 2, setequal(tied_winners$offer, c("A", "B")))
  cat("£1,000 freight: A and B tie on contribution and both are feasible\n")

  # Collection on 5 March cannot fund the payment due on 4 March.
  collected_decline <- filter(
    orders$comparison, scenario == "J17 collected", offer == "Decline"
  )
  stopifnot(nrow(collected_decline) == 1, collected_decline$minimum_cash == 5900,
            collected_decline$cash_at_17_march == 15900)
  lower_bank <- order_scenarios(17200, overdue)
  stopifnot(all(lower_bank$comparison$minimum_cash <= -100),
            !any(lower_bank$comparison$feasible), nrow(lower_bank$winners) == 0)
  decline_low <- filter(lower_bank$calendars, scenario == "J17 collected",
                        offer == "Decline", date == as.Date("2026-03-04"))
  stopifnot(nrow(decline_low) == 1, decline_low$cash == -100)
  lower_decline <- filter(lower_bank$comparison, scenario == "J17 collected",
                          offer == "Decline")
  stopifnot(nrow(lower_decline) == 1, lower_decline$cash_at_17_march == 9900)

  revised <- order_scenarios(feb_bank + 600, overdue - 600)
  stopifnot(filter(revised$comparison, scenario == "Unpaid J17", offer == "A")$cash_after_purchase == -1500)
}
