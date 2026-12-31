# sync:begin income-duration
library(dplyr)
library(tibble)

# Place all 100 onsets on 1 January 2026. Exit before the month-end payment.
exposed <- 5000
onsets <- 100
deferred <- 2
benefit <- 1200
interest <- 0.01
month_ends <- seq(as.Date("2026-02-01"), by = "month", length.out = 5) - 1
exits <- tibble(
  month = 1:5,
  due = month_ends,
  recovered = c(18, 18, 9, 9, 18),
  died = c(2, 2, 1, 1, 2)
)

duration <- function(records, rate = interest) {
  # Cumulative exits and discounting must follow the same five months.
  if (!is.numeric(records$month) || length(records$month) != 5 ||
      anyNA(records$month) || !all(records$month == 1:5))
    stop("Supply months 1 to 5 once each in order")
  if (!identical(records$due, month_ends))
    stop("Match each month to its scheduled assessment date")

  counts <- as.matrix(select(records, recovered, died))
  stopifnot(all(is.finite(counts)), all(counts >= 0), all(counts == floor(counts)))
  rows <- records |>
    mutate(
      end = onsets - cumsum(recovered + died),
      start = lag(end, default = onsets)
    )
  stopifnot(all(rows$end >= 0))

  rows |>
    mutate(
      # The chance of continuing this month depends on who is still disabled.
      conditional = end / na_if(start, 0),
      # Once everyone has left, the conditional fraction is undefined.
      from_onset = cumprod(coalesce(conditional, 1)),
      payable = if_else(month > deferred, benefit, 0),
      cash = end * payable,
      expected = from_onset * payable,
      pv = expected / (1 + rate)^month
    )
}

base <- duration(exits)
slow <- exits |> mutate(recovered = c(18, 18, 7, 7, 14)) |> duration()
cat("Disability spells, exits and total cash by payment date\n")
print(select(base, due, start, recovered, died, end, cash))
cat("Continuance, expected payment and present value per onset\n")
print(as.data.frame(select(base, month, conditional, from_onset, expected, pv)))

comparison <- bind_rows(base = base, slower = slow, .id = "scenario") |>
  summarise(
    end_counts = paste(end, collapse = ", "),
    per_onset = sum(pv),
    per_exposed = per_onset * onsets / exposed,
    .by = scenario
  )
cat("Month-end counts and discounted costs by recovery assumption\n")
print(as.data.frame(comparison), digits = 7, row.names = FALSE)

# Both the denominator and the discount origin change at the end of month two.
at_deferral <- base |> filter(month == deferred) |> pull(end)
remaining <- base |>
  filter(month > deferred) |>
  mutate(value_now = cash / (1 + interest)^(month - deferred))
conditional_value <- sum(remaining$value_now) / at_deferral
cat(sprintf("Per continuing claim at end of month two: %.2f\n", conditional_value))

# Separate ten-spell file. C was still disabled at its last assessment.
follow_up <- tibble(
  spell = LETTERS[1:10],
  last_month = rep(1:2, c(4, 6)),
  status = c("recovered", "died", "censored", "recovered",
             "recovered", "died", rep("open", 4))
) |>
  left_join(select(exits, month, due), by = c("last_month" = "month")) |>
  rename(last_seen = due)

continuance <- function(records) {
  # Each spell contributes one terminal record to the risk set.
  ids <- trimws(as.character(records[["spell"]]))
  if (length(ids) != nrow(records) || anyNA(ids) || any(!nzchar(ids)) ||
      anyDuplicated(ids))
    stop("Supply one non-empty ID per spell")

  # Count exits first, then remove those lost to follow-up.
  statuses <- c("recovered", "died", "censored", "open")
  stopifnot(!anyNA(records$last_seen), all(records$status %in% statuses))
  records |>
    summarise(
      recovered = sum(status == "recovered"),
      died = sum(status == "died"),
      censored = sum(status == "censored"),
      open = sum(status == "open"),
      .by = last_seen
    ) |>
    arrange(last_seen) |>
    mutate(
      risk = vapply(last_seen, function(day) sum(records$last_seen >= day), 0L),
      continuing = risk - recovered - died,
      estimate = cumprod(continuing / risk)
    )
}

miscoded <- follow_up |>
  mutate(status = if_else(spell == "C", "recovered", status))
month_two <- exits$due[exits$month == 2]
month_two_estimate <- function(summary) {
  observed <- summary |> filter(last_seen == month_two)
  stopifnot(nrow(observed) == 1)
  observed$estimate
}
wrong <- month_two_estimate(continuance(miscoded))
correct <- continuance(follow_up)
cat(sprintf("Incorrect month-two estimate on %s: %.1f%%\n", month_two, 100 * wrong))
cat("After restoring C's last observed status\n")
print(select(correct, last_seen, risk, recovered, died, continuing, estimate))

# Isolate two known cash flows. Rates here are effective monthly rates.
timing <- tibble(
  rate = c(0, 0.01, 0.02),
  asset = 1000 / (1 + rate)^3,
  liability = 1000 / (1 + rate)^5
)
cat("Present values of month-three receipt and month-five payment\n")
print(as.data.frame(timing), row.names = FALSE)

# Separate annual contracts. The numbers staying are scenario assumptions.
renewal <- tribble(
  ~terms,                     ~retained, ~price,
  "guaranteed",                      90,    100,
  "revised",                         80,    120,
  "revised, equal retention",        90,    120
) |>
  mutate(premium = retained * price, claims = retained * 110,
         balance = premium - claims)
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
