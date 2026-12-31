# sync:begin illness-events
library(dplyr)
library(tibble)

# One first event at most per entrant. Entitlement depends on survival,
# but all completed claims in this example are paid at year end.
entrants <- tibble(person = 1:10000)
lump_sum <- 50000
interest <- 0.05  # effective annual rate

# Forty candidate events occur on day 100. The evidence flags are synthetic;
# both must pass. The first 30 meet the definition, and three die on day 120.
reports <- tibble(
  person = 1:40,
  report = 101:140,
  event_day = 100,
  clinical = person <= 35,
  biomarker = person <= 30,
  last_alive = if_else(person <= 3, 119, 130),
  death_day = if_else(person <= 3, 120, NA_real_)
)

# Person 4 has two report IDs for the same event. Keep both in the register.
# If their evidence disagrees, the duplicate person check stops the calculation.
duplicate <- reports |> filter(person == 4) |> mutate(report = 141)
register <- bind_rows(reports, duplicate)
events <- register |> select(-report) |> distinct()
stopifnot(!anyDuplicated(register$report), !anyDuplicated(events$person))

cat("Reports and unique events:", nrow(register), nrow(events), "\n")

classify <- function(records, days) {
  # Measure elapsed whole days from the event, never from the report.
  stopifnot(
    length(days) == 1, is.finite(days), days >= 0, days == floor(days),
    !anyNA(records$event_day)
  )
  dates <- as.matrix(select(records, event_day, last_alive, death_day))
  stopifnot(all(is.na(dates) | (is.finite(dates) & dates >= 0 & dates == floor(dates))))

  before_event <- records$last_alive < records$event_day |
    records$death_day < records$event_day
  alive_after_death <- records$last_alive >= records$death_day
  stopifnot(!any(before_event, na.rm = TRUE), !any(alive_after_death, na.rm = TRUE))

  # The member must be alive through the end of the test day.
  # Missing evidence leaves the decision pending unless a condition has failed.
  records |>
    mutate(
      test_day = event_day + days,
      decision = case_when(
        !clinical | !biomarker ~ "definition failed",
        death_day <= test_day ~ "survival failed",
        is.na(clinical) | is.na(biomarker) ~ "pending",
        # A confirmed later death also establishes survival through the test day.
        last_alive >= test_day | death_day > test_day ~ "payable",
        .default = "pending"
      )
    )
}

closed_year <- function(days, candidates = events) {
  # A left join alone would silently discard an unrecognised person.
  stopifnot(!anyNA(entrants$person), !anyDuplicated(entrants$person))
  unmatched <- anti_join(candidates, entrants, by = "person", na_matches = "never")
  if (nrow(unmatched) > 0)
    stop("Reconcile unmatched events before assigning no event")

  # The year-end ledger can use only survival evidence through day 365.
  year_end <- 365
  known <- candidates |>
    mutate(across(c(last_alive, death_day), ~ if_else(.x <= year_end, .x, NA_real_)))
  decisions <- classify(known, days) |>
    mutate(decision = if_else(between(event_day, 1, year_end), decision, "outside cover"))

  # Include people without an event in the cost per entrant.
  entrants |>
    left_join(decisions, by = "person", relationship = "one-to-one") |>
    mutate(
      decision = coalesce(decision, "no event"),
      cash = if_else(decision == "payable", lump_sum, 0)
    )
}

# Keep the same events and shorten only the survival requirement.
base <- closed_year(30)
short <- closed_year(10)
stopifnot(!any(base$decision == "pending"), !any(short$decision == "pending"))

outcomes <- base |>
  summarise(people = n(), paid = sum(cash), .by = decision)
cat("Year-end payments under the 30-day clause\n")
print(outcomes)

# Discount from the common payment date, even for earlier entitlements.
valuation <- bind_rows(standard = base, shorter = short, .id = "terms") |>
  summarise(
    paid = sum(cash),
    cost_per_entrant = mean(cash) / (1 + interest),
    .by = terms
  )

cat("Total year-end cash and value per entrant for 30-day and 10-day terms\n")
valuation |> as.data.frame() |> print(row.names = FALSE)

# Double the event count in the same cohort under the original 30-day clause.
# Keep both conditional proportions fixed, using people from the base ledger.
event_composition <- function(ledger) {
  # Exclude events outside the policy year from the observed incidence.
  counts <- ledger |>
    filter(decision %in% c("definition failed", "survival failed", "payable")) |>
    summarise(
      candidates = n(),
      covered = sum(decision %in% c("survival failed", "payable")),
      qualifying = sum(decision == "payable")
    )

  # These observed proportions are undefined without candidates or covered cases.
  stopifnot(counts$candidates > 0, counts$covered > 0)
  counts |>
    mutate(
      definition_rate = covered / candidates,
      survival_rate = qualifying / covered
    )
}

event_mix <- event_composition(base)

higher <- event_mix |>
  transmute(
    candidates = 2 * candidates,
    covered = candidates * definition_rate,
    qualifying = covered * survival_rate,
    cost_per_entrant = qualifying * lump_sum / nrow(entrants) / (1 + interest)
  )

cat("Double incidence with the original 30-day terms\n")
higher |> as.data.frame() |> print(row.names = FALSE)

# One separate event on day 350. Keep the year-end record and consider
# two alternative updates. A later payment would need its own settlement date.
late <- tribble(
  ~last_alive, ~death_day,
          365,   NA_real_,
          380,   NA_real_,
          369,        370
) |>
  mutate(person = "L", event_day = 350, clinical = TRUE, biomarker = TRUE, .before = 1)

updates <- classify(late, 30)
cat("Year-end evidence and two possible later outcomes for person L\n")
updates |>
  select(person, last_alive, death_day, test_day, decision) |>
  print()

# A standalone policy has no death benefit. Only an accelerated rider
# reduces the death benefit by the amount paid for illness.
cover <- tribble(
  ~arrangement,  ~death_cover,
  "standalone",             0,
  "additional",        100000,
  "accelerated",       100000
) |>
  mutate(
    illness = lump_sum,
    remaining = death_cover - if_else(arrangement == "accelerated", illness, 0)
  ) |>
  relocate(illness, .after = arrangement)

cat("Death cover remaining after payment of the illness benefit\n")
print(cover)
# sync:end illness-events

# Count elapsed days at year end, keeping later evidence out of the decision.
year_end <- updates |>
  filter(last_alive == 365) |>
  mutate(elapsed = last_alive - event_day, remaining_days = test_day - last_alive)
stopifnot(nrow(year_end) == 1, year_end$decision == "pending",
          year_end$elapsed == 30 - year_end$remaining_days, year_end$elapsed == 15)
cat(sprintf("Day 365: %g days elapsed, %g still required\n",
            year_end$elapsed, year_end$remaining_days))

check <- function(actual, target) {
  stopifnot(length(actual) == length(target), all(abs(actual - target) < 1e-9))
}

# The mutually exclusive entrant sets come from the original case design.
people <- split(base$person, base$decision)
stopifnot(
  identical(people[["no event"]], 41:10000),
  identical(people[["definition failed"]], 31:40),
  identical(people[["survival failed"]], 1:3),
  identical(people[["payable"]], 4:30),
  nrow(register) == 41, nrow(events) == 40, nrow(base) == 10000,
  sum(base$cash) == 1350000
)
chain <- (40 / 10000) * (30 / 40) * (27 / 30)
check(mean(base$cash) / 1.05, chain * 50000 / 1.05)

# Double the number of people with events, retaining the observed outcome mix.
doubled_counts <- function(ledger) {
  ledger |>
    summarise(
      candidates = 2 * sum(decision %in% c("definition failed", "survival failed", "payable")),
      covered = 2 * sum(decision %in% c("survival failed", "payable")),
      qualifying = 2 * sum(decision == "payable")
    )
}

doubled <- doubled_counts(base)
cat("Doubled incidence from observed counts\n")
print(doubled)
check(doubled$candidates, 2 * nrow(events))
check(doubled$candidates, higher$candidates)
check(doubled$covered, higher$covered)
check(doubled$qualifying, higher$qualifying)
check(higher$cost_per_entrant, 2 * mean(base$cash) / 1.05)

# Moving this event beyond year end removes one candidate, covered event and payee.
outside_events <- events |>
  mutate(
    event_day = if_else(person == 4, 370, event_day),
    last_alive = if_else(person == 4, 400, last_alive)
  )
outside <- closed_year(30, outside_events)
outside_mix <- event_composition(outside)
stopifnot(
  outside$decision[outside$person == 4] == "outside cover",
  outside_mix$candidates == 39, outside_mix$covered == 29,
  outside_mix$qualifying == 26,
  doubled_counts(outside)$candidates == 78
)
# Losing one payable event removes two people from each projected count.
fewer <- closed_year(30, filter(events, person != 4)) |> doubled_counts()
check(fewer$candidates, doubled$candidates - 2)
check(fewer$covered, doubled$covered - 2)
check(fewer$qualifying, doubled$qualifying - 2)

# Removing all three survival failures leaves only payable covered events.
without_failures <- base |> filter(decision != "survival failed") |> doubled_counts()
check(without_failures$candidates, 74)
check(without_failures$covered, 54)
check(without_failures$qualifying, 54)
empty <- base |> slice_head(n = 0) |> doubled_counts()
check(empty$candidates, 0)
check(empty$covered, 0)
check(empty$qualifying, 0)

# Count people entitled to payment under each survival clause.
short_payees <- sum(short$decision == "payable")
extra_payees <- short_payees - sum(base$decision == "payable")
cat(sprintf("10-day clause: %d payees, %d more than under 30 days\n", short_payees, extra_payees))
stopifnot(short_payees == 30, extra_payees == 3)
check(short$person[short$cash > base$cash], 1:3)
check(sum(short$cash) - sum(base$cash), extra_payees * lump_sum)

boundary <- late |> slice(1) |> mutate(death_day = 380, last_alive = 379)
nullable <- late |> mutate(across(c(last_alive, death_day), as.integer))
unknown <- nullable |> slice(1) |> mutate(last_alive = NA_integer_)
later_death <- boundary |> mutate(last_alive = 380, death_day = 381)
missing_flag <- late |> slice(2) |> mutate(clinical = NA)
missing_biomarker <- late |> mutate(biomarker = NA)
failed <- boundary |> mutate(biomarker = FALSE)
stopifnot(
  identical(classify(missing_biomarker, 30)$decision, c("pending", "pending", "survival failed")),
  classify(failed, 30)$decision == "definition failed",
  identical(updates$decision, c("pending", "payable", "survival failed")),
  identical(classify(nullable, 30)$decision, updates$decision),
  classify(unknown, 30)$decision == "pending",
  classify(later_death, 30)$decision == "payable",
  classify(mutate(later_death, last_alive = 365), 30)$decision == "payable",
  classify(mutate(later_death, last_alive = NA_real_), 30)$decision == "payable",
  classify(boundary, 30)$decision == "survival failed",
  classify(missing_flag, 30)$decision == "pending"
)

expect_invalid <- function(records, days) {
  result <- try(classify(records, days), silent = TRUE)
  stopifnot(inherits(result, "try-error"))
}

for (days in c(-1, 0.5, NA_real_)) expect_invalid(late, days)
expect_invalid(mutate(boundary, event_day = NA_real_), 30)
expect_invalid(mutate(boundary, event_day = -1), 30)
expect_invalid(mutate(boundary, last_alive = 349), 30)
expect_invalid(mutate(boundary, last_alive = 379.5), 30)
expect_invalid(mutate(boundary, death_day = 349), 30)
expect_invalid(mutate(boundary, last_alive = 380), 30)
expect_invalid(mutate(boundary, last_alive = 381), 30)
check(cover$remaining, c(0, 100000, 50000))

# A mistyped ID must not turn a payable event into an apparent non-claim.
for (unknown in c(10001L, NA_integer_)) {
  unmatched <- events |> mutate(person = replace(person, person == 4, unknown))
  failure <- try(closed_year(30, unmatched), silent = TRUE)
  stopifnot(inherits(failure, "try-error"), grepl("unmatched events", failure))
}
check(closed_year(30, arrange(events, desc(person)))$cash, base$cash)

# Only the first event qualifies for the year-end payment.
year_boundary <- events |>
  filter(person %in% 4:6) |>
  mutate(event_day = c(335, 350, 370), last_alive = c(365, 380, 400))
at_close <- closed_year(30, year_boundary) |> filter(person %in% 4:6)
check(at_close$test_day, c(365, 380, 400))
stopifnot(identical(at_close$decision, c("payable", "pending", "outside cover")))
check(at_close$cash, c(50000, 0, 0))
stopifnot(classify(slice(year_boundary, 2), 30)$decision == "payable")

# Later evidence alone cannot resolve an earlier snapshot.
first_event <- slice(year_boundary, 1)
for (evidence in list(
  mutate(first_event, last_alive = 366),
  mutate(first_event, last_alive = 364, death_day = 366)
)) {
  at_close <- closed_year(30, evidence) |> filter(person == 4)
  stopifnot(at_close$decision == "pending", at_close$cash == 0,
            classify(evidence, 30)$decision == "payable")
}

# Preserve the day-365 extract separately from a later follow-up observation.
frozen_event <- slice(year_boundary, 1)
frozen_decision <- closed_year(30, frozen_event) |> filter(person == 4) |> pull(decision)
later_event <- mutate(frozen_event, last_alive = 380)
stopifnot(classify(later_event, 30)$decision == "payable",
          closed_year(30, frozen_event) |> filter(person == 4) |> pull(decision) == frozen_decision,
          frozen_decision == "payable")
