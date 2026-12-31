# sync:begin reserving-records
# Dated synthetic claim histories, £000; excluded expenses and recoveries.

# A valuation uses only reports, payments and estimates available by that date.

library(dplyr)
library(tibble)
library(tidyr)
# One row per claim type; C1 represents 100 identical reported claims.
claims <- tribble(
  ~id, ~n, ~occurrence, ~report,
  "A1", 1, "2022-03-01", "2022-03-05",
  "A2", 1, "2022-05-01", "2022-05-05",
  "B1", 1, "2023-03-01", "2023-03-05",
  "B2", 1, "2023-05-01", "2023-05-05",
  "C1", 100, "2024-03-01", "2024-03-05",
  "C2", 1, "2024-12-20", "2025-01-10"
) |>
  mutate(across(c(occurrence, report), as.Date))

# Payment histories are incremental amounts per claim in £000.
payments <- tribble(
  ~id, ~date, ~amount,
  "A1", "2022-06-01", 300,
  "A1", "2023-06-01", 80,
  "A1", "2024-06-01", 80,
  "A2", "2022-06-01", 100,
  "A2", "2023-06-01", 20,
  "A2", "2024-06-01", 20,
  "B1", "2023-06-01", 200,
  "B1", "2024-06-01", 80,
  "B2", "2023-06-01", 100,
  "B2", "2024-06-01", 20,
  "C1", "2024-06-01", 4,
  "C2", "2025-02-01", 10
) |>
  mutate(date = as.Date(date))

# Each case estimate replaces the previous estimate; it is not incremental.
estimates <- tribble(
  ~id, ~date, ~amount,
  "A1", "2022-12-01", 80,
  "A1", "2023-12-01", 40,
  "A1", "2024-12-01", 0,
  "A2", "2022-12-01", 20,
  "A2", "2023-12-01", 10,
  "A2", "2024-12-01", 0,
  "B1", "2023-12-01", 80,
  "B1", "2024-12-01", 30,
  "B2", "2023-12-01", 20,
  "B2", "2024-12-01", 10,
  "C1", "2024-12-01", 1,
  "C2", "2025-01-10", 30
) |>
  mutate(date = as.Date(date))

stopifnot(!anyDuplicated(claims$id), all(claims$n > 0),
          all(claims$occurrence <= claims$report))
for (history in list(payments, estimates)) {
  stopifnot(
    !anyDuplicated(history[c("id", "date")]), all(history$amount >= 0),
    all(history$id %in% claims$id),
    all(history$date >= claims$report[match(history$id, claims$id)])
  )
}
claim_rows <- function(year, valuation) {
  # Select only claims occurring in this year and reported by the valuation
  # date.
  selected <- claims |>
    filter(as.integer(format(occurrence, "%Y")) == year, report <= valuation)
  # Accumulate payments made by the valuation, regardless of later payments.
  paid_by_claim <- payments |>
    filter(date <= valuation) |>
    group_by(id) |>
    summarise(paid_amount = sum(amount), .groups = "drop")

  # Select the most recent case estimate available at that valuation.
  latest_case <- estimates |>
    filter(date <= valuation) |>
    group_by(id) |>
    slice_max(date, n = 1, with_ties = FALSE) |>
    ungroup() |>
    select(id, case_amount = amount)

  # Join paid and case amounts to reported claims before applying claim counts.
  joined <- selected |>
    left_join(paid_by_claim, by = "id") |>
    left_join(latest_case, by = "id")
  if (any(is.na(joined$case_amount))) stop("missing case estimate at valuation")

  joined |> mutate(paid_amount = coalesce(paid_amount, 0))
}

snapshot <- function(year, valuation) {
  joined <- claim_rows(year, valuation)
  c(
    count = sum(joined$n), paid = sum(joined$n * joined$paid_amount),
    case = sum(joined$n * joined$case_amount)
  )
}
# sync:end reserving-records
# sync:begin reserving-triangle
records <- crossing(year = 2022:2024, calendar = 2022:2024) |>
  filter(calendar >= year) |>
  rowwise() |>
  mutate(
    age = calendar - year + 1,
    values = list(snapshot(year, as.Date(sprintf("%d-12-31", calendar)))),
    paid = unname(values["paid"]),
    incurred = unname(values["paid"] + values["case"])
  ) |>
  ungroup() |>
  select(year, age, paid, incurred)

print("Observed development cells (£000):")
print(records)


cell <- function(year, age, field, data = records) {
  values <- data |>
    filter(.data$year == .env$year, .data$age == .env$age) |>
    pull(all_of(field))
  if (length(values) != 1) stop("missing or duplicate cell")

  values
}
link <- function(numerator, denominator) {
  if (denominator <= 0) stop("development denominator must be positive")
  numerator / denominator
}
f12 <- link(
  cell(2022, 2, "incurred") + cell(2023, 2, "incurred"),
  cell(2022, 1, "incurred") + cell(2023, 1, "incurred")
)
f23 <- link(cell(2022, 3, "incurred"), cell(2022, 2, "incurred"))
cdf <- f12 * f23 # tail after age 36 is stipulated to be 1

print(list(age_1_to_2 = f12, age_2_to_3 = f23, cumulative = cdf))

# Unpaid includes both case reserves and IBNR; it is not ultimate.
paid <- cell(2024, 1, "paid")
incurred <- cell(2024, 1, "incurred")
ultimate <- incurred * cdf
ibnr <- ultimate - incurred
unpaid <- ultimate - paid

print(list(ultimate = ultimate, ibnr = ibnr, unpaid = unpaid))

# Expand reported records before assigning the first 50 C1 claims to one event.
allocation <- function(day, factor) {
  amounts <- claim_rows(2024, as.Date(day)) |>
    uncount(n, .id = "serial") |>
    mutate(group = if_else(id == "C1" & serial <= 50, "event", "ordinary")) |>
    summarise(paid = sum(paid_amount), case = sum(case_amount), .by = group)

  # Hold the selected event ultimate fixed and allocate the residual.
  total <- sum(amounts$paid + amounts$case) * factor
  split <- amounts |>
    mutate(
      ultimate = if_else(group == "event", event_ultimate,
                         total - event_ultimate),
      unpaid = ultimate - paid, development = unpaid - case
    )
  stopifnot(all(split$unpaid >= 0))
  cat(day, "gross allocation (£000):\n")
  print(split)
  split
}

event_ultimate <- 300
december <- allocation("2024-12-31", cdf)
february <- allocation("2025-02-01", 1.10)
development_drop <- december$development[december$group == "ordinary"] -
  february$development[february$group == "ordinary"]
cat("Reduction in ordinary development (£000):", development_drop, "\n")
print(bind_rows(December = december, February = february, .id = "date") |>
        summarise(across(where(is.numeric), sum), .by = date))

# Fixed checks for the original observations.
stopifnot(abs(development_drop - 46) < 1e-8)
stopifnot(
  all(records$paid == c(400, 500, 600, 300, 400, 400)),
  all(records$incurred == c(500, 550, 600, 400, 440, 500)),
  all(snapshot(2024, as.Date("2024-12-31")) == c(100, 400, 100)),
  all(snapshot(2024, as.Date("2025-02-01")) == c(101, 410, 130)),
  nrow(records[records$year == 2024 & records$age == 2, ]) == 0
)
# Check the lookup and factor guards after displaying the selected factors.

stopifnot(
  is.numeric(cell(2022, 1, "incurred")),
  inherits(try(cell(2024, 2, "incurred"), silent = TRUE), "try-error")
)
duplicate_cell <- filter(records, year == 2022, age == 1)
duplicated_records <- bind_rows(records, duplicate_cell)

duplicate_result <- try(
  cell(2022, 1, "incurred", duplicated_records), silent = TRUE
)
stopifnot(inherits(duplicate_result, "try-error"))

stopifnot(inherits(try(link(1, 0), silent = TRUE), "try-error"))

stopifnot(abs(f12 - 1.1) < 1e-10, abs(f23 - 12 / 11) < 1e-10,
          abs(cdf - 1.2) < 1e-10)

stopifnot(
  abs(ultimate - 600) < 1e-8, abs(ibnr - 100) < 1e-8,
  abs(unpaid - 200) < 1e-8, abs(unpaid - (incurred - paid + ibnr)) < 1e-8
)
events <- bind_rows(december, february) |> filter(group == "event")
ordinary <- february |> filter(group == "ordinary")
stopifnot(
  nrow(events) == 2, all(events$paid == 200), all(events$case == 50),
  all(events$unpaid == 100), abs(sum(december$unpaid) - unpaid) < 1e-8,
  nrow(ordinary) == 1, abs(ordinary$unpaid - 84) < 1e-8,
  abs(ordinary$development - 4) < 1e-8, abs(sum(february$unpaid) - 184) < 1e-8
)
# sync:end reserving-triangle
# sync:begin reserving-diagnostics
# Prior: 1,000 policy-years at 0.65 (£000) per policy-year.
prior <- 1000 * .65
emerged <- 1 / cdf
bf <- incurred + prior * (1 - emerged)
print(list(prior = prior, emerged = emerged, remaining_prior = prior * (1 - emerged)))


# Revised case adequacy: £50k higher incurred, paid unchanged.
changed <- incurred + 50
chain_changed <- changed * cdf
bf_changed <- changed + prior * (1 - 1 / cdf)
alternative_cdf <- 1.1 # sensitivity, not a measured correction
bf_alternative <- changed + prior * (1 - 1 / alternative_cdf)


# Separate outstanding expenses and salvage, not included in loss estimate.
claim_specific <- 8
shared <- 12
expense <- claim_specific + shared
print(list(claim_specific = claim_specific, shared = shared, expense = expense))
salvage <- 10
gross_with_expense <- unpaid + expense
net_after_salvage <- gross_with_expense - salvage


print(list(
  bf_ultimate = bf, bf_unpaid = bf - paid,
  revised_paid = paid, revised_case = changed - paid, revised_incurred = changed,
  alternative_bf_unpaid = bf_alternative - paid,
  revised_chain = chain_changed, revised_bf = bf_changed,
  alternative_bf = bf_alternative, gross_with_expense = gross_with_expense,
  net_after_salvage = net_after_salvage
))

# Fixed checks for the original assumptions.
stopifnot(abs(emerged - 5/6) < 1e-8, changed == 550, expense == 20)
stopifnot(abs(bf - 1825 / 3) < 1e-8, abs(bf - paid - 625 / 3) < 1e-8)
stopifnot(
  abs(chain_changed - 660) < 1e-8, abs(bf_changed - 1975 / 3) < 1e-8,
  abs(bf_alternative - 6700 / 11) < 1e-8,
  abs(bf_alternative - paid - 2300 / 11) < 1e-8
)
stopifnot(gross_with_expense == 220, net_after_salvage == 210)
# sync:end reserving-diagnostics
