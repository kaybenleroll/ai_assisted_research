# Beacon and Quay: advance receipts, service and incurred-claim schedules.

source("examples/ledger.R")

service_schedule <- function(contracts, company_name, start_override = NULL, renew = TRUE) {
  contract <- contracts |> filter(company == company_name)
  start <- if (is.null(start_override)) contract$start_date else start_override

  # A later activation shifts the full twelve months, including the end date.
  service_dates <- seq.Date(start, by = "month", length.out = contract$months)
  dates <- seq.Date(contract$receipt_date, max(service_dates), by = "month")
  schedule <- tibble(month = dates) |>
    mutate(
      cash_receipt = if_else(month == contract$receipt_date, contract$amount, 0),
      revenue = if_else(month %in% service_dates, contract$amount / contract$months, 0),
      hosting = contract$monthly_hosting,
      remaining_service = cumsum(cash_receipt - revenue),
      cash = contract$opening_equity + cumsum(cash_receipt - hosting),
      equity = contract$opening_equity + cumsum(revenue - hosting),
      active_monthly_rate = revenue,
      renewal_forecast = if (renew) contract$amount else 0
    )
  stopifnot(all(schedule$cash == schedule$remaining_service + schedule$equity))
  schedule
}

claims_schedule <- function(contracts, claims) {
  coverage <- service_schedule(contracts, "Quay")
  opening_equity <- contracts |> filter(company == "Quay") |> pull(opening_equity)
  recorded <- claims |> mutate(month = as.Date(format(record_date, "%Y-%m-01")))
  stopifnot(!anyDuplicated(recorded$record_id),
            all(recorded$kind %in% c("estimate_change", "payment")),
            all(recorded$month >= min(coverage$month)))
  changes <- recorded |>
    summarise(
      estimate_change = sum(amount[kind == "estimate_change"]),
      payment = sum(amount[kind == "payment"]),
      .by = month
    )

  # Keep the whole claims run-off, including months after coverage has expired.
  # An estimate revision affects profit. Settlement uses cash and reduces
  # the incurred claim obligation; it earns no additional service revenue.
  months <- seq.Date(min(coverage$month), max(c(coverage$month, recorded$month)), by = "month")
  schedule <- coverage |>
    select(month, cash_receipt, revenue, hosting) |>
    full_join(changes, by = "month", relationship = "one-to-one") |>
    complete(month = months, fill = list(cash_receipt = 0, revenue = 0, hosting = 0,
                                         estimate_change = 0, payment = 0)) |>
    arrange(month) |>
    mutate(
      remaining_service = cumsum(cash_receipt - revenue),
      incurred_claims = cumsum(estimate_change - payment),
      cash = opening_equity + cumsum(cash_receipt - hosting - payment),
      equity = opening_equity + cumsum(revenue - hosting - estimate_change),
      service_result = revenue - estimate_change
    )
  stopifnot(all(schedule$incurred_claims >= 0),
            all(schedule$cash ==
                  schedule$remaining_service + schedule$incurred_claims + schedule$equity))
  schedule
}


if (sys.nframe() == 0L) {
  contracts <- read_table("service_contracts", c("receipt_date", "start_date"))
  claims <- read_table("claims", "record_date")
  feb <- as.Date("2026-02-01")
  jan <- as.Date("2026-01-01")

  beacon <- service_schedule(contracts, "Beacon")
  delayed <- service_schedule(contracts, "Beacon", start_override = feb)
  cancelled <- service_schedule(contracts, "Beacon", renew = FALSE)
  quay <- claims_schedule(contracts, claims)
  omitted <- claims_schedule(contracts, filter(claims, record_id != "IBNR-FEB"))

  feb_beacon <- filter(beacon, month == feb)
  feb_delayed <- filter(delayed, month == feb)
  feb_cancelled <- filter(cancelled, month == feb)
  feb_quay <- filter(quay, month == feb)
  stopifnot(feb_beacon$cash == 6140, feb_beacon$remaining_service == 1000,
            feb_beacon$equity == 5140,
            feb_delayed$remaining_service == 1100, feb_delayed$equity == 5040,
            sum(delayed$revenue) == 1200, max(delayed$month) == as.Date("2027-01-01"),
            feb_cancelled$remaining_service == 1000, feb_cancelled$renewal_forecast == 0,
            filter(quay, month == jan)$incurred_claims == 800,
            feb_quay$incurred_claims == 1200, feb_quay$remaining_service == 10000,
            feb_quay$cash == 16300, feb_quay$equity == 5100,
            filter(omitted, month == feb)$equity == 5600)

  # Revised fire evidence and a separately delivered workshop change profit,
  # without producing any further cash in February.
  revised_claims <- bind_rows(claims, tibble(
    record_id = "NEW-FIRE-BI", record_date = as.Date("2026-02-28"),
    event_id = "FIRE", coverage = "Interruption", kind = "estimate_change", amount = 600
  ))
  revised_quay <- claims_schedule(contracts, revised_claims)
  feb_revised <- filter(revised_quay, month == feb)
  feb_workshop_profit <- feb_beacon$revenue - feb_beacon$hosting + 600
  stopifnot(feb_revised$incurred_claims == 1800, feb_revised$equity == 4500,
            feb_revised$cash == 16300, feb_workshop_profit == 670)

  # Separate run-off scenario for the January 2026 fire. The first
  # settlement comes over twelve months later, outside the period of cover.
  runoff <- claims_schedule(contracts, bind_rows(claims, read_table("claims_runoff", "record_date")))
  after_expiry <- runoff |> filter(month >= as.Date("2027-01-01"))
  january_runoff <- after_expiry |> filter(month == as.Date("2027-01-01"))
  february_runoff <- after_expiry |> filter(month == as.Date("2027-02-01"))
  march_runoff <- after_expiry |> filter(month == as.Date("2027-03-01"))
  stopifnot(all(after_expiry$revenue == 0), all(after_expiry$remaining_service == 0),
            january_runoff$payment == 400, january_runoff$cash == 15900,
            january_runoff$equity == 15100, february_runoff$incurred_claims == 800,
            march_runoff$incurred_claims == 700, march_runoff$cash == 15600,
            march_runoff$equity == 14900, march_runoff$service_result == -200)

  cat("Dates identify the service or run-off month; revenue and expenses cover that month.\n")
  cat("Cash, service owed, incurred claims and equity are balances at month-end.\n")
  cat("Beacon monthly access schedule (£)\n")
  print(beacon, n = Inf, width = Inf)
  cat("\nBeacon with February activation (£)\n")
  print(delayed, n = Inf, width = Inf)
  cat("\nQuay through February (£)\n")
  print(filter(quay, month <= feb), width = Inf)
  cat("\nQuay with omitted IBNR (£)\n")
  print(filter(omitted, month <= feb), width = Inf)
  cat("\nQuay revised January fire estimate (£)\n")
  print(filter(revised_quay, month <= feb), width = Inf)
  cat("\nBeacon February profit after separate workshop (£)", feb_workshop_profit, "\n")
  cat("\nQuay post-coverage claims run-off (£)\n")
  print(filter(runoff, month >= as.Date("2026-12-01")), width = Inf)
}
