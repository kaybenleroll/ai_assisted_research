# sync:begin income-duration
library(dplyr)
library(tibble)

# All 100 spells begin on 1 January 2026 among 5,000 people initially in work.
# The first two months are unpaid. There is no benefit after month five.
exposed <- 5000
onsets <- 100
deferred <- 2
benefit <- 1200   # per continuing claim at each eligible month end
interest <- 0.01  # effective monthly rate

# Only recoveries after deferral differ. Both scenarios use the same deaths.
month_ends <- seq(as.Date("2026-02-01"), by = "month", length.out = 5) - 1
schedule <- tribble(
  ~month, ~recovered, ~slower_recovery, ~died,
      1L,         18,               18,     2,
      2L,         18,               18,     2,
      3L,          9,                7,     1,
      4L,          9,                7,     1,
      5L,         18,               14,     2
) |>
  mutate(due = month_ends, .after = month)

exits <- schedule |> select(month, due, recovered, died)

duration <- function(records, rate = interest) {
  # Cumulative exits and discounting must follow the same five months.
  if (!is.numeric(records$month) || length(records$month) != 5 ||
      anyNA(records$month) || !all(records$month == 1:5))
    stop("Supply months 1 to 5 once each in order")
  if (!identical(records$due, month_ends))
    stop("Match each month to its scheduled assessment date")

  # A negative or fractional exit in one category can hide in the total.
  counts <- as.matrix(select(records, recovered, died))
  stopifnot(all(is.finite(counts)), all(counts >= 0), all(counts == floor(counts)))

  # Both kinds of exit occur before payment. Only survivors enter the next month.
  rows <- records |>
    mutate(
      end = onsets - cumsum(recovered + died),
      start = lag(end, default = onsets)
    )
  stopifnot(all(rows$end >= 0))

  # Each month's denominator is the number still disabled at its start.
  # Once the cohort is exhausted, later undefined fractions leave zero unchanged.
  rows |>
    mutate(
      conditional = end / na_if(start, 0),
      from_onset = cumprod(coalesce(conditional, 1))
    ) |>
    mutate(
      payable = if_else(month > deferred, benefit, 0),
      cash = end * payable,
      expected = from_onset * payable,
      pv = expected / (1 + rate)^month
    )
}

base <- duration(exits)
slow <- schedule |>
  select(month, due, recovered = slower_recovery, died) |>
  duration()

cat("Disability spells, exits and total cash by payment date\n")
base |>
  select(due, start, recovered, died, end, cash) |>
  print()
cat("Monthly and cumulative continuance, expected payment and value at onset\n")
base |>
  select(month, conditional, from_onset, expected, pv) |>
  as.data.frame() |>
  print()

# A person initially in work incurs this cost only if a spell begins.
comparison <- bind_rows(base = base, slower = slow, .id = "scenario") |>
  summarise(
    end_counts = paste(end, collapse = ", "),
    per_onset = sum(pv),
    per_exposed = per_onset * onsets / exposed,
    .by = scenario
  )

cat("Month-end counts and costs at onset by recovery assumption\n")
comparison |> as.data.frame() |> print(digits = 7, row.names = FALSE)

# At the end of deferral, only continuing claims share the remaining cash.
# Month three is now one month away.
at_deferral <- base |> filter(month == deferred) |> pull(end)
remaining <- base |>
  filter(month > deferred) |>
  mutate(value_now = cash / (1 + interest)^(month - deferred))
conditional_value <- sum(remaining$value_now) / at_deferral
cat(sprintf("Per continuing claim at end of month two: %.2f\n", conditional_value))

# Separate ten-spell file. C was still disabled when follow-up ended.
# The four open spells remain disabled at the second assessment.
follow_up <- tribble(
  ~spell, ~last_month, ~status,
  "A",             1L, "recovered",
  "B",             1L, "died",
  "C",             1L, "censored",
  "D",             1L, "recovered",
  "E",             2L, "recovered",
  "F",             2L, "died",
  "G",             2L, "open",
  "H",             2L, "open",
  "I",             2L, "open",
  "J",             2L, "open"
) |>
  left_join(select(exits, month, last_seen = due), by = c("last_month" = "month"))

continuance <- function(records) {
  # Each spell contributes one terminal record to the risk set.
  ids <- trimws(as.character(records[["spell"]]))
  if (length(ids) != nrow(records) || anyNA(ids) || any(!nzchar(ids)) ||
      anyDuplicated(ids))
    stop("Supply one non-empty ID per spell")

  statuses <- c("recovered", "died", "censored", "open")
  stopifnot(!anyNA(records$last_seen), all(records$status %in% statuses))

  # Count exits before censoring. Only earlier last observations reduce
  # today's risk set, so C contributes to month one but not month two.
  by_date <- records |>
    summarise(
      recovered = sum(status == "recovered"),
      died = sum(status == "died"),
      censored = sum(status == "censored"),
      open = sum(status == "open"),
      .by = last_seen
    ) |>
    arrange(last_seen)

  by_date |>
    mutate(
      last_records_to_date = cumsum(recovered + died + censored + open),
      risk = nrow(records) - lag(last_records_to_date, default = 0L),
      continuing = risk - recovered - died,
      estimate = cumprod(continuing / risk)
    ) |>
    select(-last_records_to_date)
}

# Closing C's file as a recovery would remove one continuing spell too early.
miscoded <- follow_up |>
  mutate(status = if_else(spell == "C", "recovered", status))
month_two <- exits |> filter(month == 2) |> pull(due)

month_two_estimate <- function(summary) {
  observed <- summary |> filter(last_seen == month_two)
  stopifnot(nrow(observed) == 1)
  observed$estimate
}

wrong <- month_two_estimate(continuance(miscoded))
correct <- continuance(follow_up)

cat(sprintf("Incorrect month-two estimate on %s: %.1f%%\n", month_two, 100 * wrong))
cat("After restoring C's last observed status\n")
correct |>
  select(last_seen, risk, recovered, died, continuing, censored, estimate) |>
  print()

# The estimate assumes those still followed represent C's later experience.

# Separate fixed cash flows of 1,000 each. The receipt precedes the payment,
# so a positive monthly rate discounts the liability for longer.
timing <- tibble(
  rate = c(0, 0.01, 0.02),
  asset = 1000 / (1 + rate)^3,
  liability = 1000 / (1 + rate)^5
)

cat("Values at onset of the month-three receipt and month-five payment\n")
timing |> as.data.frame() |> print(row.names = FALSE)

# Separate annual contracts. Hold expected claims at 110 per retained member.
# Equal retention isolates the price effect. Retention is an assumption.
renewal <- tribble(
  ~terms,                     ~retained, ~price,
  "guaranteed",                      90,    100,
  "revised",                         80,    120,
  "revised, equal retention",        90,    120
) |>
  mutate(
    premium = retained * price,
    claims = retained * 110,
    balance = premium - claims
  )

cat("Year two, from 100 members paying 100 each in year one\n")
print(renewal, width = Inf)
# sync:end income-duration

check <- function(actual, target) {
  stopifnot(length(actual) == length(target), all(abs(actual - target) < 1e-9))
}

# One starting risk set supplies both cause-specific proportions.
incidence <- onsets / exposed
causes <- base |>
  transmute(month, due, recovery = recovered / na_if(start, 0), death = died / na_if(start, 0))
cat(sprintf("Incidence among those initially at work: %.1f%%\n", 100 * incidence))
cat("Recovery and death proportions among those still disabled at each month's start\n")
print(causes)
third <- causes |> filter(month == 3)
check(incidence, 1 / 50)
check(third$recovery, 9 / (100 - 20 - 20))
check(third$death, 1 / (100 - 20 - 20))
check(third$recovery + third$death, 1 - 50 / 60)

# Consecutive differences in the numbers reaching each payment give
# spells with exactly zero, one, two and three payments.
payment_counts <- function(rows) {
  reached <- c(onsets, rows$end[rows$payable > 0], 0)
  counts <- -diff(reached)
  # Count terminations directly, including pre-payment exits in the first bin.
  exits_by_month <- rows$recovered + rows$died
  check(counts, c(sum(exits_by_month[1:3]), exits_by_month[4:5], rows$end[5]))
  counts
}

# Value the paths separately from the monthly cash-flow projection.
path_value <- function(counts) {
  payments <- 1200 / 1.01^(3:5)
  sum(counts * c(0, cumsum(payments))) / 100
}

check(base$end, c(80, 60, 50, 40, 20))
check(slow$end, c(80, 60, 52, 44, 28))
check(base$cash, c(0, 0, 60000, 48000, 24000))
check(base$from_onset, base$end / 100)
check(slow$from_onset, slow$end / 100)
paths <- list(base = payment_counts(base), slower = payment_counts(slow))
cat("Spells with zero, one, two and three payments\n")
print(paths)
benchmark <- vapply(paths, path_value, 0)
check(comparison$per_onset, benchmark)
check(comparison$per_exposed, benchmark / 50)
check(sum(duration(exits, rate = 0)$pv), 1320)
check(conditional_value, sum(base$pv) * 100 * 1.01^2 / 60)
check(correct$risk, c(10, 6))
check(wrong, 4 / 10)
check(month_two_estimate(correct), 7 / 15)
# Extending one open spell adds a later row without changing month two.
extended <- follow_up
open_id <- which(extended$status == "open")[1]
extended$last_month[open_id] <- 3
extended$last_seen[open_id] <- exits$due[exits$month == 3]
extended$status[open_id] <- "recovered"
later <- continuance(extended)
check(month_two_estimate(later), 7 / 15)
stopifnot(max(later$last_seen) > month_two, min(later$estimate) == 0)

# Reject impossible exits even when the other category offsets the error.
for (pair in list(c(-1, 2), c(2, -1), c(0.5, 1.5), c(99, 2), c(60, 2))) {
  invalid <- exits
  invalid$recovered[2] <- pair[1]
  invalid$died[2] <- pair[2]
  stopifnot(inherits(try(duration(invalid), silent = TRUE), "try-error"))
}
exhausted <- exits |> mutate(recovered = c(100, 0, 0, 0, 0), died = 0) |> duration()
stopifnot(all(exhausted$from_onset == 0), all(exhausted$pv == 0),
          all(is.na(exhausted$conditional[-1])))

# Reclassify the other exit type as censored after each month's exits.
for (absent in c("died", "recovered")) {
  sample <- follow_up |> mutate(status = if_else(status == absent, "censored", status))
  observed <- continuance(sample)
  stopifnot(all(observed[[absent]] == 0))
  expected <- if (absent == "died") 8 / 10 * 5 / 6 else 9 / 10 * 5 / 6
  check(month_two_estimate(observed), expected)
}

# Measure the gap between month-end cash flows in calendar months.
timing_gap <- function(schedule, receipt_month, payment_month) {
  dates <- schedule |>
    mutate(period = 12 * as.integer(format(due, "%Y")) + as.integer(format(due, "%m")))
  receipt <- dates |> filter(month == receipt_month) |> pull(period)
  payment <- dates |> filter(month == payment_month) |> pull(period)
  stopifnot(length(receipt) == 1, length(payment) == 1)
  payment - receipt
}

gap <- timing_gap(exits, 3, 5)
cat(sprintf("Months between the asset receipt and the benefit payment: %d\n", gap))
check(gap, 5 - 3)
check(timing_gap(arrange(exits, desc(month)), 4, 5), 1)
check(timing$asset * (1 + timing$rate)^3, rep(1000, 3))
check(timing$liability * (1 + timing$rate)^5, rep(1000, 3))
check(timing$asset / timing$liability, (1 + timing$rate)^gap)
check(renewal$balance, c(-900, 800, 900))
margin <- renewal |> transmute(terms, margin = balance / retained)
cat("Year-two margin per retained member\n")
print(margin)
check(margin$margin, renewal$price - 110)

# Compare the two stated retention assumptions, keeping the initial cohort fixed.
leavers <- setNames(100 - renewal$retained, renewal$terms)
extra_leavers <- leavers[["revised"]] - leavers[["guaranteed"]]
claims <- setNames(renewal$claims, renewal$terms)
cat(sprintf("Additional leavers under the revised-price assumption: %d\n", extra_leavers))
check(extra_leavers, (claims[["guaranteed"]] - claims[["revised"]]) / 110)
check(leavers[["revised, equal retention"]], leavers[["guaranteed"]])

# Reordering an extract or repeating a terminal observation must not reprice it.
require_rejection <- function(operation, records) {
  failure <- try(operation(records), silent = TRUE)
  stopifnot(inherits(failure, "try-error"))
}

require_rejection(duration, arrange(exits, desc(month)))
require_rejection(duration, mutate(exits, month = c(1, 2, 2, 4, 5)))
require_rejection(duration, slice(exits, -5))
require_rejection(duration, mutate(exits, due = due + 1))
repeated_c <- bind_rows(follow_up, filter(follow_up, spell == "C"))
require_rejection(continuance, repeated_c)
for (missing_id in c(NA_character_, " ")) {
  damaged <- follow_up |> mutate(spell = replace(spell, spell == "C", missing_id))
  require_rejection(continuance, damaged)
}
check(month_two_estimate(continuance(arrange(follow_up, desc(spell)))), 7 / 15)
