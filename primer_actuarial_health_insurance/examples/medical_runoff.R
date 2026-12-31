# sync:begin medical-ledger
library(dplyr)
library(tidyr)
library(tibble)

# Each service has one report, approved on receipt. Keep benefits and
# payments in cents until the monthly totals are ready for display.
service_lines <- function(batch, treated, reported_on, visits_a, visits_b,
                          admits_a, admits_b) {
  # Each count expands to individual lines, with IDs unique across batches.
  tribble(
    ~group, ~service,    ~count,
    "A",    "visit",     visits_a,
    "B",    "visit",     visits_b,
    "A",    "admission", admits_a,
    "B",    "admission", admits_b
  ) |>
    uncount(count, .id = "number") |>
    transmute(
      line_id = paste(batch, group, service, number, sep = "-"),
      group, service,
      service_date = as.Date(treated),
      reported = as.Date(reported_on),
      month = format(service_date, "%Y-%m"),
      # The renewal pays 68 per visit and 1,684 per admission.
      benefit = if_else(service == "visit", 6800, 168400)
    )
}

# At most one payment per line per day, so the line and date identify
# an instalment. Supply a cent amount for each line or one common amount.
transfer <- function(lines, date, amount) {
  tibble(
    line_id = lines$line_id,
    payment_id = paste(line_id, date, sep = ":"),
    paid_on = as.Date(date),
    cents = amount
  )
}

# Only services reported by 31 March enter this ledger. Each batch shares
# a treatment date and a report date.
jan <- service_lines(
  "J", treated = "2026-01-15", reported_on = "2026-01-31",
  visits_a = 12, visits_b = 18, admits_a = 1, admits_b = 1
)
feb <- service_lines(
  "F", treated = "2026-02-15", reported_on = "2026-02-28",
  visits_a = 14, visits_b = 18, admits_a = 0, admits_b = 2
)
mar <- service_lines(
  "M", treated = "2026-03-15", reported_on = "2026-03-31",
  visits_a = 5, visits_b = 6, admits_a = 1, admits_b = 1
)
reports <- bind_rows(jan, feb, mar)

# The March B admission has only 1,284 of 1,684 paid.
# All other March reports are settled in full.
partial <- mar |> filter(group == "B", service == "admission")
settled <- mar |> anti_join(partial, by = "line_id")

# January has all three instalments. February has only the first two.
payments <- bind_rows(
  transfer(jan, "2026-01-31", jan$benefit * 80 / 100),
  transfer(jan, "2026-02-28", jan$benefit * 15 / 100),
  transfer(jan, "2026-03-31", jan$benefit * 5 / 100),
  transfer(feb, "2026-02-28", feb$benefit * 80 / 100),
  transfer(feb, "2026-03-31", feb$benefit * 15 / 100),
  transfer(settled, "2026-03-31", settled$benefit),
  transfer(partial, "2026-03-31", 128400)
)
# sync:end medical-ledger

# sync:begin medical-runoff
period_start <- as.Date("2026-01-01")
period_end <- as.Date("2026-03-31")

quarter_services <- function(reports) {
  # Derive the month from the service date, even if a stored label is stale.
  reports |>
    filter(between(service_date, period_start, period_end)) |>
    mutate(month = format(service_date, "%Y-%m"))
}

check_cents <- function(values) {
  stopifnot(
    is.numeric(values), all(is.finite(values)),
    all(values >= 0), all(values == floor(values))
  )
}

snapshot <- function(reports, payments, cutoff) {
  stopifnot(
    inherits(cutoff, "Date"), length(cutoff) == 1, !is.na(cutoff),
    cutoff >= period_start,
    !anyNA(reports$reported), !anyNA(payments$paid_on)
  )

  # Report and cash dates are also the dates of first availability here.
  known <- reports |> filter(reported <= cutoff)
  visible <- payments |> filter(paid_on <= cutoff)

  # Missing IDs could falsely link cash to a report. Validate only the
  # records available so far, before restricting the service period.
  for (ids in list(known[["line_id"]], visible[["line_id"]], visible[["payment_id"]])) {
    if (is.null(ids) || anyNA(ids) || any(trimws(ids) == "")) {
      stop("Missing or blank service or payment ID")
    }
  }
  check_cents(known[["benefit"]])
  check_cents(visible[["cents"]])
  stopifnot(
    !anyNA(known$service_date),
    !anyDuplicated(known$line_id), !anyDuplicated(visible$payment_id),
    all(visible$line_id %in% known$line_id),
    all(known$service_date <= known$reported)
  )

  # A payment cannot precede approval on the report date.
  dated <- visible |>
    left_join(
      select(known, line_id, reported),
      by = "line_id", relationship = "many-to-one"
    )
  stopifnot(all(dated$paid_on >= dated$reported))

  # Keep the service period fixed even when the cut-off moves to May.
  known <- quarter_services(known)
  visible <- visible |> semi_join(known, by = "line_id")

  # Sum instalments before joining, keeping reports with no payment yet.
  paid <- visible |> summarise(paid = sum(cents), .by = line_id)
  lines <- known |>
    left_join(paid, by = "line_id", relationship = "one-to-one") |>
    replace_na(list(paid = 0))
  stopifnot(all(lines$paid <= lines$benefit))

  # Convert to currency units only after aggregating the booked cents.
  lines |>
    summarise(across(c(benefit, paid), ~ sum(.x) / 100), .by = month) |>
    mutate(known_unpaid = benefit - paid)
}

# Freeze the March view before looking at any later records.
cutoff <- period_end
frozen <- snapshot(reports, payments, cutoff)
cat("Reported benefits and cash at 31 March, in currency units\n")
frozen |> as.data.frame() |> print(row.names = FALSE)

# Each month-end snapshot supplies one triangle diagonal. Age counts
# month ends since the service month. At 31 March the ages are 2, 1 and 0
# for January, February and March services respectively.
dates <- seq(as.Date("2026-02-01"), by = "month", length.out = 3) - 1
service_months <- format(dates, "%Y-%m")
diagonals <- lapply(seq_along(dates), function(i) {
  snapshot(reports, payments, dates[i]) |>
    transmute(month, age = i - match(month, service_months), paid)
})

triangle <- bind_rows(diagonals) |>
  pivot_wider(names_from = age, names_prefix = "age_", values_from = paid)
# Blank cells represent future observations, so leave them unfilled.
cat("Cumulative cash by service month and age, in currency units\n")
display <- triangle |>
  mutate(across(starts_with("age_"), ~ if_else(is.na(.x), "", sprintf("%.2f", .x))))
display |> as.data.frame() |> print(row.names = FALSE)

# Use the closed January 2024 experience as the historical assumption.
# Completion is the cumulative share paid by each age, not one instalment.
january_cost <- 25 * 64 + 2 * 1600
history <- tribble(
  ~age, ~instalment,
    0L,          80,
    1L,          15,
    2L,           5
) |>
  mutate(
    cash = january_cost * instalment / 100,
    paid_to_date = cumsum(cash),
    completion = paid_to_date / january_cost
  )
cat("January 2024 settlement by age, in currency units\n")
history |> as.data.frame() |> print(row.names = FALSE)

# At 31 March, match each service month to its historical paid fraction.
historical <- history |> select(age, completion)
basis <- frozen |>
  mutate(age = length(dates) - match(month, service_months)) |>
  left_join(historical, by = "age", relationship = "many-to-one")

# Keep the renewal forecast fixed across both scenarios. Multiply each
# monthly service count by its benefit and allow for three months.
expected <- 3 * (30.8 * 68 + 2.2 * 1684)

estimate <- function(data) {
  # The quarter must contain one completion fraction for each service month.
  fractions <- data[["completion"]]
  stopifnot(
    identical(sort(data[["month"]], na.last = TRUE), service_months),
    is.numeric(fractions), all(is.finite(fractions)),
    all(fractions > 0 & fractions <= 1)
  )

  # Divide cash by its assumed share of ultimate. With reported benefits
  # fixed, the excess over those benefits represents unseen claims.
  result <- data |>
    mutate(
      ultimate = paid / completion,
      unpaid = ultimate - paid,
      unseen = ultimate - benefit
    )
  if (any(result$unseen < -1e-8)) stop("Estimate below fixed reported benefits")
  result
}

# Test slower March settlement at 55% paid. This stipulated sensitivity
# changes only the assumed share. Both estimates use the same frozen ledger.
stress <- basis |>
  mutate(completion = if_else(month == "2026-03", 0.55, completion))
estimates <- bind_rows(
  historical = estimate(basis), delay = estimate(stress), .id = "scenario"
)
quarter <- estimates |>
  summarise(
    across(c(ultimate, paid, known_unpaid, unseen, unpaid), sum),
    .by = scenario
  ) |>
  mutate(expected = expected, actual_to_expected_pct = 100 * ultimate / expected)

# Keep full precision in the calculations. Round only the display tables.
round_values <- function(data) {
  data |> mutate(across(where(is.numeric), ~ round(.x, 2)))
}
cat("Estimated benefits by month and scenario, in currency units\n")
estimates |>
  round_values() |>
  as.data.frame() |>
  print(row.names = FALSE)
cat("First-quarter estimates at 31 March, before later reports\n")
quarter |>
  round_values() |>
  as.data.frame() |>
  print(row.names = FALSE)
# sync:end medical-runoff

# sync:begin medical-closure
# The separate May file contains later evidence about the same quarter.
late <- service_lines(
  "L", treated = "2026-03-15", reported_on = "2026-04-30",
  visits_a = 10, visits_b = 14, admits_a = 0, admits_b = 1
)
late_visits <- late |> filter(service == "visit")
late_admission <- late |> filter(service == "admission")

# April clears the known balances and pays all late visits. Only the
# newly reported B admission needs a final instalment in May.
later_cash <- bind_rows(
  transfer(feb, "2026-04-30", feb$benefit * 5 / 100),
  transfer(partial, "2026-04-30", 40000),
  transfer(late_visits, "2026-04-30", late_visits$benefit),
  transfer(late_admission, "2026-04-30", 131240),
  transfer(late_admission, "2026-05-31", 37160)
)

all_reports <- bind_rows(reports, late)
all_cash <- bind_rows(payments, later_cash)
closure <- as.Date("2026-05-31")
closed <- snapshot(all_reports, all_cash, closure)

# Reconstruct what was unpaid in March from subsequent payments on
# first-quarter services. Exclude payments for later treatment.
quarter_reports <- all_reports |> filter(reported <= closure) |> quarter_services()
quarter_cash <- all_cash |>
  filter(paid_on <= closure) |>
  semi_join(quarter_reports, by = "line_id")
paid_later <- quarter_cash |>
  filter(paid_on > cutoff) |>
  summarise(cash = sum(cents) / 100, .by = paid_on)

# Compare the closed quarter with all benefits approved by 31 March.
# The difference is the cost of services unseen at the cut-off.
actual <- sum(closed$benefit)
unseen_at_cutoff <- actual - sum(frozen$benefit)

# Compare each March estimate with the eventual closed-quarter total.
errors <- quarter |> transmute(scenario, shortfall = actual - ultimate)

cat(sprintf("At May closure review, unpaid at 31 March: %.2f. Unseen then: %.2f.\n",
            sum(paid_later$cash), unseen_at_cutoff))
cat("Cash paid after 31 March for first-quarter services\n")
paid_later |> as.data.frame() |> print(row.names = FALSE)
cat("Benefits at 31 May and earlier estimates' shortfalls\n")
closed |> as.data.frame() |> print(row.names = FALSE)
errors |>
  round_values() |>
  as.data.frame() |>
  print(row.names = FALSE)
cat(sprintf("Closed claims: %.2f. Actual to expected: %.2f%%\n",
            actual, 100 * actual / expected))

# Use quoted membership until actual enrolment has been verified.
# Frequencies are per member-month. Price the difference in counts
# at the same benefit per service to isolate the effect of volume.
forecast <- tribble(
  ~group, ~service,    ~members, ~frequency,  ~unit_cost,
  "A",    "visit",           60, 0.20 * 1.10,         68,
  "A",    "admission",       60, 0.01,              1684,
  "B",    "visit",           40, 0.40 * 1.10,         68,
  "B",    "admission",       40, 0.04,              1684
) |>
  mutate(expected = 3 * members * frequency)

check_unit_costs <- function(rows) {
  # Even a row with no reports needs a benefit to value its forecast.
  costs <- rows[["unit_cost"]]
  if (!is.numeric(costs) || anyNA(costs) || !all(is.finite(costs))) {
    stop("Supply complete, finite numeric unit costs")
  }
}

compare_groups <- function(reports) {
  check_unit_costs(forecast)
  keys <- c("group", "service")

  # A missing or unknown pair must not disappear in a left join.
  unmatched <- anti_join(reports, forecast, by = keys, na_matches = "never")
  if (nrow(unmatched) > 0) stop("Reconcile group and service with the forecast")

  counts <- reports |> count(group, service, name = "observed")
  forecast |>
    left_join(counts, by = keys, relationship = "one-to-one") |>
    mutate(
      # Only a quoted pair with no reported service gets a count of zero.
      observed = replace_na(observed, 0L),
      difference = (observed - expected) * unit_cost
    )
}

service_totals <- function(comparison) {
  # Start with every quoted pair, including those with no reports.
  check_unit_costs(comparison)
  benefits <- comparison |> distinct(service, unit_cost)
  if (anyDuplicated(benefits$service)) {
    stop("Check that each service has one quoted benefit")
  }

  comparison |>
    summarise(
      observed = sum(observed),
      expected = sum(expected),
      unit_cost = first(unit_cost),
      difference = sum(difference),
      .by = service
    ) |>
    arrange(service)
}

comparison <- compare_groups(quarter_reports)
drivers <- service_totals(comparison)
cat("Contribution to the difference from the renewal forecast\n")
drivers |> as.data.frame() |> print(row.names = FALSE)
cat(sprintf("Total excess over forecast: %.2f\n", sum(drivers$difference)))

cat("Closed quarter against the quoted mix, subject to enrolment checks\n")
comparison |>
  select(group, service, expected, observed, difference) |>
  as.data.frame() |>
  print(row.names = FALSE)
# sync:end medical-closure

# Independent checks from the service counts and the approved unpaid balances.
check <- function(value, target) {
  stopifnot(length(value) == length(target), all(abs(value - target) < 1e-8))
}
stopifnot(
  all(reports$service_date <= reports$reported),
  all(rowSums(!is.na(select(triangle, starts_with("age_")))) == 3:1),
  all(payments$cents == trunc(payments$cents)),
  sum(payments$cents) == 1439080
)
check(history$paid_to_date, c(3840, 4560, 4800))
check(triangle$age_0, c(4326.40, 4435.20, 3716))
check(na.omit(triangle$age_1), c(5137.60, 5266.80))
check(na.omit(triangle$age_2), 5408)
check(frozen$benefit, c(30 * 68 + 2 * 1684, 32 * 68 + 2 * 1684, 4116))
check(sum(frozen$paid), sum(payments$cents) / 100)
# Check the unpaid share against the unpaid amount on the same March basis.
march_estimate <- estimates |> filter(scenario == "historical", month == "2026-03")
stopifnot(nrow(march_estimate) == 1)
unpaid_share <- 1 - march_estimate$completion
cat(sprintf("March share of ultimate still unpaid on the historical basis: %.0f%%\n",
            100 * unpaid_share))
check(unpaid_share, march_estimate$unpaid / march_estimate$ultimate)
check(march_estimate$ultimate * march_estimate$completion, march_estimate$paid)

# Wrong shortcut: applying the unpaid share to cash misses that share of unpaid costs.
march_cases <- estimates |>
  filter(month == "2026-03") |>
  mutate(share = 1 - completion, wrong_ultimate = paid * (1 + share))
stopifnot(nrow(march_cases) == 2, all(march_cases$wrong_ultimate < march_cases$ultimate))
check(march_cases$ultimate - march_cases$wrong_ultimate, march_cases$unpaid * march_cases$share)
cat("Adding the unpaid percentage of cash understates both March estimates.\n")

# Group by payment month, independently of the service-month triangle.
cash_month <- payments |>
  mutate(month = format(paid_on, "%Y-%m")) |>
  summarise(cents = sum(cents), .by = month)
stopifnot(identical(cash_month$month, c("2026-01", "2026-02", "2026-03")))
check(cash_month$cents, c(432640, 524640, 481800))
check(sum(cash_month$cents) / 100, sum(frozen$paid))

expect_invalid_snapshot <- function(reports, payments, date) {
  failed <- try(snapshot(reports, payments, date), silent = TRUE)
  stopifnot(inherits(failed, "try-error"))
}

expect_invalid_snapshot(reports, payments, as.Date(NA))
expect_invalid_snapshot(reports, payments, as.Date("2025-12-31"))
for (field in c("service_date", "reported")) {
  undated <- reports
  undated[[field]][1] <- as.Date(NA)
  expect_invalid_snapshot(undated, payments, cutoff)
}
for (date in list(as.Date(NA), as.Date("2026-01-30"))) {
  invalid_cash <- payments
  invalid_cash$paid_on[1] <- date
  expect_invalid_snapshot(reports, invalid_cash, cutoff)
}

for (amount in c(NA_real_, Inf, -1, 0.5)) {
  invalid_cash <- payments
  invalid_cash$cents[1] <- amount
  expect_invalid_snapshot(reports, invalid_cash, cutoff)
}

# Correct a service date while leaving its old January label in the file.
shifted <- service_lines(
  "S", "2026-01-15", "2026-02-28",
  visits_a = 1, visits_b = 0, admits_a = 0, admits_b = 0
) |>
  mutate(service_date = as.Date("2026-02-15"))
shifted_cash <- transfer(shifted, "2026-02-28", 6800)
reclassified <- snapshot(shifted, shifted_cash, cutoff)
stopifnot(identical(reclassified$month, "2026-02"))
check(reclassified$benefit, 68)
check(reclassified$paid, 68)

# The missing service date matters only once the report is available.
future <- shifted |> mutate(reported = as.Date("2026-04-30"), service_date = as.Date(NA))
extended <- bind_rows(reports, future)
stopifnot(identical(snapshot(extended, payments, cutoff), frozen))
expect_invalid_snapshot(extended, payments, as.Date("2026-04-30"))

check(sum(frozen$known_unpaid), 277.20 + 400)
check(expected, 17397.60)
benchmarks <- tribble(
  ~scenario,    ~residual,
  "historical", 529,
  "delay",      3716 * 100 / 55 - 4116
)
tested <- quarter |> left_join(benchmarks, by = "scenario")
check(tested$unseen, tested$residual)
check(tested$unpaid, 677.20 + tested$residual)
check(tested$ultimate, 15068 + tested$residual)
check(tested$ultimate, tested$unpaid + 14390.80)
check(tested$actual_to_expected_pct, (15068 + tested$residual) / 17397.60 * 100)

for (invalid in c(0, 1)) {
  # At 100% March cash would be the whole cost, below approved benefits.
  bad <- basis |> mutate(completion = if_else(month == "2026-03", invalid, completion))
  stopifnot(inherits(try(estimate(bad), silent = TRUE), "try-error"))
}

# An April report still counts towards the month of treatment.
monthly_counts <- quarter_reports |>
  summarise(closed = n(), by_cutoff = sum(reported <= cutoff), .by = c(month, group, service))
b_admissions <- monthly_counts |>
  filter(group == "B", service == "admission") |>
  arrange(month)
cat("Group B admissions by service month at closure and at 31 March\n")
print(b_admissions)
stopifnot(identical(b_admissions$month, service_months),
          identical(format(late_admission$reported, "%Y-%m"), "2026-04"))
check(b_admissions$closed, c(1, 2, 2))
check(b_admissions$by_cutoff, c(1, 2, 1))

# Separate the visits already reported in March from those first seen in April.
known_visits <- mar |> filter(service == "visit")
late_cost <- sum(late_visits$benefit) / 100
april_visits <- quarter_cash |>
  filter(paid_on > cutoff, paid_on < as.Date("2026-05-01")) |>
  semi_join(late_visits, by = "line_id")
cat(sprintf("March visits reported by the cut-off: %d\n", nrow(known_visits)))
cat(sprintf("March visits reported later: %d. Benefits: %.2f\n", nrow(late_visits), late_cost))
stopifnot(nrow(known_visits) == 5 + 6, nrow(late_visits) == 10 + 14)
check(late_cost, sum(april_visits$cents) / 100)
check(late_cost, actual - sum(frozen$benefit) - 1684)

# Rebuild the final percentage from service counts and the monthly quote.
check(actual / expected, (97 * 68 + 7 * 1684) / (3 * 5799.20))
count_gap <- drivers |> transmute(service, extra = observed - expected)
group_gap <- comparison |> transmute(group, service, extra = observed - expected)
cat("Closed service counts above the forecast\n")
print(count_gap)
cat("Admission count above forecast by group\n")
group_gap |>
  filter(service == "admission") |>
  print()
check(count_gap$extra[count_gap$service == "visit"], 97 - 3 * 30.8)
check(count_gap$extra[count_gap$service == "admission"], 7 - 3 * 2.2)
check(group_gap$extra[group_gap$group == "B" & group_gap$service == "admission"],
      sum(b_admissions$closed) - 120 * 0.04)
for (kind in count_gap$service) {
  check(count_gap$extra[count_gap$service == kind], sum(group_gap$extra[group_gap$service == kind]))
}

# The later file must not affect a reconstructed March snapshot.
# A paid April visit belongs outside the first quarter, even at closure.
april <- service_lines(
  "X", "2026-04-15", "2026-04-30",
  visits_a = 1, visits_b = 0, admits_a = 0, admits_b = 0
)
extra_reports <- bind_rows(all_reports, april)
extra_cash <- bind_rows(all_cash, transfer(april, "2026-04-30", 6800))
stopifnot(
  identical(snapshot(all_reports, all_cash, cutoff), frozen),
  identical(snapshot(extra_reports, extra_cash, closure), closed),
  all(closed$known_unpaid == 0),
  sum(quarter_cash$cents) == 100 * (97 * 68 + 7 * 1684),
  sum(quarter_cash$cents) == 1838400
)
check(paid_later$cash, c(3621.60, 371.60))
check(sum(paid_later$cash), 3993.20)
check(actual, sum(frozen$paid) + sum(paid_later$cash))
check(actual - sum(frozen$benefit), 24 * 68 + 1684)
march <- closed |> filter(month == "2026-03")
check(march$benefit, 35 * 68 + 3 * 1684)
check(frozen$paid[frozen$month == "2026-03"] / march$benefit, 0.50)
check(errors$shortfall[errors$scenario == "historical"], 2787)
check(errors$shortfall[errors$scenario == "delay"], 7432 - 3716 / 0.55)
check(sum(drivers$difference), actual - expected)
check(actual - expected, 986.40)
check(drivers$difference[drivers$service == "visit"], 312.80)
check(drivers$difference[drivers$service == "admission"], 673.60)

# Rebuild counts by service month. Use the quoted monthly volumes as a cross-check.
benchmarks <- tribble(
  ~group, ~service,    ~count,        ~projected, ~cost_gap,
  "A",    "visit",     12 + 14 + 15,  13.2 * 3,      95.20,
  "A",    "admission", 1 + 0 + 1,     0.60 * 3,     336.80,
  "B",    "visit",     18 + 18 + 20,  17.6 * 3,     217.60,
  "B",    "admission", sum(b_admissions$closed), 1.60 * 3, 336.80
)
matched <- comparison |>
  full_join(benchmarks, by = c("group", "service"), relationship = "one-to-one")
stopifnot(sum(comparison$observed) == nrow(quarter_reports))
check(matched$observed, matched$count)
check(matched$expected, matched$projected)
check(matched$difference, matched$cost_gap)
check(sum(comparison$difference), actual - expected)

# Reject an unmatched report, but preserve quoted groups with no services.
for (altered in list(
  mutate(quarter_reports, group = replace(group, 1, "X")),
  mutate(quarter_reports, service = replace(service, 1, "unknown")),
  mutate(quarter_reports, group = replace(group, 1, NA_character_))
)) {
  failure <- try(compare_groups(altered), silent = TRUE)
  stopifnot(inherits(failure, "try-error"), grepl("group and service", failure))
}

only_a <- quarter_reports |> filter(group == "A")
subset_a <- compare_groups(only_a)
check(subset_a$observed[subset_a$group == "B"], c(0, 0))
stopifnot(sum(subset_a$observed) == nrow(only_a))

# With no reports for a service, its entire quoted cost is still in the forecast.
for (counts in list(c(97, 0), c(0, 7), c(0, 0))) {
  visits <- counts[1]
  admissions <- counts[2]
  keep <- c("visit", "admission")[counts > 0]
  trial <- quarter_reports |> filter(service %in% keep)
  groups <- compare_groups(trial)
  totals <- service_totals(groups)
  check(totals$observed[totals$service == "visit"], visits)
  check(totals$observed[totals$service == "admission"], admissions)
  check(totals$difference[totals$service == "visit"], (visits - 92.4) * 68)
  check(totals$difference[totals$service == "admission"], (admissions - 6.6) * 1684)
  check(sum(totals$difference), visits * 68 + admissions * 1684 - 17397.60)
  check(sum(totals$difference), sum(groups$difference))
}

# A single benefit in a service row would misstate different quotes by group.
mixed <- comparison |> mutate(unit_cost = replace(unit_cost, 1, 69))
failure <- try(service_totals(mixed), silent = TRUE)
stopifnot(inherits(failure, "try-error"), grepl("one quoted benefit", failure))

# Even if only B reports services, A's expected visits still have a cost.
only_b <- quarter_reports |> filter(group == "B")
b_groups <- compare_groups(only_b)
a_visit <- b_groups$group == "A" & b_groups$service == "visit"
check(b_groups$observed[a_visit], 0)
check(b_groups$difference[a_visit], -39.6 * 68)
for (invalid in list(NA_real_, NaN, Inf, -Inf)) {
  missing_cost <- b_groups
  missing_cost$unit_cost[a_visit] <- invalid
  failure <- try(service_totals(missing_cost), silent = TRUE)
  stopifnot(inherits(failure, "try-error"), grepl("complete, finite", failure))
}

# A single missing ID can otherwise pass a uniqueness check.
for (missing_id in list(NA_character_, "", "   ")) {
  unnamed <- reports
  unnamed$line_id[1] <- missing_id
  expect_invalid_snapshot(unnamed, payments[0, ], cutoff)
  for (field in c("line_id", "payment_id")) {
    unnamed_cash <- payments
    unnamed_cash[[field]][1] <- missing_id
    expect_invalid_snapshot(reports, unnamed_cash, cutoff)
  }
}

for (invalid in list(NA_real_, NaN, Inf, -Inf, -1, 0.5)) {
  bad <- reports
  bad$benefit[1] <- invalid
  expect_invalid_snapshot(bad, payments[0, ], cutoff)
}
for (invalid in list(TRUE, "6800")) {
  expect_invalid_snapshot(mutate(reports, benefit = invalid), payments, cutoff)
}
expect_invalid_snapshot(select(reports, -benefit), payments, cutoff)

expect_invalid_completion <- function(data) {
  stopifnot(inherits(try(estimate(data), silent = TRUE), "try-error"))
}

for (invalid in list(NA_real_, NaN, Inf, -Inf, -0.01, 1.01)) {
  bad <- basis
  bad$completion[bad$month == "2026-03"] <- invalid
  expect_invalid_completion(bad)
}
expect_invalid_completion(slice(basis, 1:2))
expect_invalid_completion(slice(basis, 1, 2, 2))
expect_invalid_completion(mutate(basis, month = replace(month, 1, "2026-04")))
expect_invalid_completion(bind_rows(basis, basis[1, ]))
expect_invalid_completion(mutate(basis, completion = TRUE))
# The service month travels with its completion, regardless of row order.
check(sum(estimate(arrange(basis, desc(month)))$ultimate), 15597)
