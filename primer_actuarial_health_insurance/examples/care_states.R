# sync:begin care-states
library(dplyr)
library(tidyr)
library(tibble)

# A living member qualifies only if both activities require help.
# An unknown answer leaves the assessment open.
assess <- function(records) {
  # Only the named activities supply evidence, even if IDs are present.
  records |>
    select(bath_unaided, dress_unaided) |>
    mutate(
      decision = case_when(
        is.na(bath_unaided) | is.na(dress_unaided) ~ "await evidence",
        !bath_unaided & !dress_unaided ~ "care",
        .default = "independent"
      )
    ) |>
    pull(decision)
}

assessments <- tribble(
  ~bath_unaided, ~dress_unaided,
  FALSE,         TRUE,
  FALSE,         FALSE,
  FALSE,         NA
)
assessments$decision <- assess(assessments)

cat("Illustrative assessments of living members\n")
print(assessments)

# Use the same one-year probabilities at each anniversary. Only the current
# state matters, so the model ignores time already spent in care.
states <- c("independent", "care", "dead")
base <- rbind(
  # From          To independent, care, dead
  independent = c(          0.85, 0.10, 0.05),
  care        = c(          0.20, 0.60, 0.20),
  dead        = c(          0.00, 0.00, 1.00)
)
colnames(base) <- states

# The invoice grows by calendar year. Each anniversary has its own cap.
invoice <- 18000  # year-one bill for a qualifying member
growth <- 0.10    # annual invoice increase
annual_cap <- 20000
interest <- 0.05  # effective annual rate

validate <- function(transitions) {
  # Multiplication pairs the current proportions with rows in state order.
  if (!identical(rownames(transitions), states) ||
      !identical(colnames(transitions), states))
    stop("Use independent, care, dead in both dimensions")
  if (!is.numeric(transitions) || anyNA(transitions))
    stop("All transition probabilities must be present and numeric")
  if (any(transitions < 0 | transitions > 1))
    stop("An entry is outside [0, 1]")
  if (any(abs(rowSums(transitions) - 1) > 1e-12))
    stop("Each row must sum to one")

  # A row can sum to one while allowing a return from death or ruling out recovery.
  if (any(transitions["dead", ] != c(0, 0, 1)))
    stop("Death must be absorbing")
  if (any(transitions["care", c("independent", "dead")] == 0))
    stop("This model requires recovery and death from care")
}

project <- function(transitions, cap = annual_cap) {
  validate(transitions)
  if (!is.numeric(cap) || length(cap) != 1 || !is.finite(cap) || cap < 0)
    stop("The annual cap must be finite and non-negative")

  # All entrants start independent. Each anniversary inherits the full
  # distribution from the last one, including members who could return to care.
  current <- c(independent = 1, care = 0, dead = 0)
  occupancy <- matrix(0, nrow = 3, ncol = 3, dimnames = list(NULL, states))
  for (year in 1:3) {
    current <- current %*% transitions
    occupancy[year, ] <- current
  }

  # Apply the cap to each qualifying invoice before averaging over all entrants.
  # Payment follows the assessment, so discount back by the full number of years.
  as_tibble(occupancy) |>
    mutate(
      year = row_number(),
      bill = invoice * (1 + growth)^(year - 1),
      capped = pmin(bill, cap),
      expected = care * capped,
      pv = expected / (1 + interest)^year
    ) |>
    relocate(year)
}

change_care <- function(row) {
  # Reject vector recycling and mislabelled replacement probabilities.
  if (!is.numeric(row) || !is.null(dim(row)) || length(row) != length(states))
    stop("Supply one probability per destination")
  if (!is.null(names(row)) && !identical(names(row), states))
    stop("Use independent, care, dead for the replacement row")
  alternative <- base
  alternative["care", ] <- row
  alternative
}

# Reducing recovery alone loses probability. Assigning everyone to care
# preserves the total but removes both recovery and death.
for (row in list(c(0.10, 0.60, 0.20), c(0, 1, 0))) {
  result <- tryCatch(project(change_care(row)), error = identity)
  stopifnot(inherits(result, "error"))
  cat("Rejected", row, "-", conditionMessage(result), "\n")
}

# Move ten percentage points from recovery to continued care.
# Death and all transitions from independence stay unchanged.
slow <- change_care(c(independent = 0.10, care = 0.70, dead = 0.20))
ordinary <- project(base)
revised <- project(slow)
results <- bind_rows(base = ordinary, lower_recovery = revised, .id = "scenario")

cat("Year-end occupancy, cash and present value per original entrant\n")
results |>
  mutate(pv = sprintf("%.2f", pv)) |>
  as.data.frame() |>
  print(row.names = FALSE, width = 110)

# Sum before rounding. Only the three anniversary payments are valued.
cat("Present value at entry by scenario\n")
results |>
  summarise(value = sprintf("%.2f", sum(pv)), .by = scenario) |>
  as.data.frame() |>
  print(row.names = FALSE)
cat(sprintf("Increase from lower recovery: %.2f\n", sum(revised$pv - ordinary$pv)))

# Check the projection by enumerating each three-year path. Multiply the
# probabilities of successive moves and value only the years spent in care
# at assessment. The capped payments are calculated separately by hand.
enumerate_paths <- function(transitions) {
  expand_grid(year1 = states, year2 = states, year3 = states) |>
    mutate(
      probability = transitions["independent", year1] *
        transitions[cbind(year1, year2)] * transitions[cbind(year2, year3)],
      pv = (year1 == "care") * 18000 / 1.05 +
        (year2 == "care") * 19800 / 1.05^2 +
        (year3 == "care") * 20000 / 1.05^3
    )
}

paths <- bind_rows(
  base = enumerate_paths(base),
  lower_recovery = enumerate_paths(slow),
  .id = "scenario"
)

# Paths ending in care illustrate recovery and return. The total must
# also include paths with earlier payments that end outside care.
cat("Paths ending in care and their values before weighting\n")
paths |>
  filter(year3 == "care", probability > 0) |>
  as.data.frame() |>
  print(row.names = FALSE)

cat("All paths weighted by their probabilities\n")
paths |>
  summarise(value = sprintf("%.2f", sum(probability * pv)), .by = scenario) |>
  as.data.frame() |>
  print(row.names = FALSE)
# sync:end care-states

check <- function(actual, target) {
  stopifnot(length(actual) == length(target), all(abs(actual - target) < 1e-9))
}

# Reduce recovery alone, then assign the shortfall to continued care.
restore_persistence <- function(recovery) {
  proposed <- base["care", ]
  proposed["independent"] <- recovery
  total <- sum(proposed)
  missing <- 1 - total
  corrected <- proposed
  corrected["care"] <- corrected["care"] + missing
  list(total = total, missing = missing, corrected = corrected)
}

repair <- restore_persistence(slow["care", "independent"])
cat(sprintf("Proposed row total: %.2f. Missing probability: %.2f\n",
            repair$total, repair$missing))
cat(sprintf("Corrected probability of remaining in care: %.2f\n", repair$corrected["care"]))
# The missing mass equals the reduction in recoveries. Death is unchanged.
check(repair$missing, base["care", "independent"] - repair$corrected["independent"])
check(repair$corrected["care"], 1 - repair$corrected["independent"] - base["care", "dead"])
check(repair$corrected, slow["care", ])
alternative <- restore_persistence(0.05)
check(alternative$missing, 0.15)
check(alternative$corrected["care"], 0.75)
validate(change_care(alternative$corrected))

stopifnot(
  identical(assessments$decision, c("independent", "care", "await evidence")),
  identical(project(change_care(c(0.20, 0.60, 0.20))), ordinary),
  identical(ordinary$bill > annual_cap, c(FALSE, FALSE, TRUE))
)
check(ordinary$expected, c(1800, 2871, 3225))
check(revised$expected, c(1800, 3069, 3635))
check(ordinary$capped, c(18000, 19800, 20000))
check(last(ordinary$bill) - annual_cap, 1780)
check(last(revised$expected) - last(ordinary$expected), 410)

# Round to cents once. Rounding each row first changes the total.
row_cents <- round(100 * ordinary$pv)
total_cents <- round(100 * sum(ordinary$pv))
overstatement <- sum(row_cents) - total_cents
cat(sprintf("Rounded rows: %.2f. Rounded total: %.2f\n", sum(row_cents) / 100, total_cents / 100))
cat(sprintf("Overstatement from adding rounded rows: %.2f\n", overstatement / 100))

# At 5% the exact one-year discount factor is 20/21. Put the three cash
# amounts over a common denominator and round by integer division.
year <- 1:3
denominator <- 21^3
numerators <- 100 * c(1800, 2871, 3225) * 20^year * 21^(3 - year)
nearest_cent <- function(n) (2 * n + denominator) %/% (2 * denominator)
check(row_cents, nearest_cent(numerators))
check(total_cents, nearest_cent(sum(numerators)))
stopifnot(overstatement == 1)

# Match the same anniversary in each scenario. Report absolute percentage points.
occupancy <- ordinary |>
  select(year, base = care) |>
  full_join(select(revised, year, slower = care), by = "year", relationship = "one-to-one") |>
  arrange(year) |>
  mutate(point_change = 100 * (slower - base))
cat("Care probabilities and change in percentage points\n")
occupancy |> as.data.frame() |> print(row.names = FALSE)
# Year three inherits a different starting mix and a higher persistence rate.
mix_effect <- 0.01 * (0.60 - 0.10)
persistence_effect <- 0.155 * 0.10
check(occupancy$year, 1:3)
check(occupancy$point_change, 100 * c(0, 0.10 * 0.10, mix_effect + persistence_effect))

# Compare every occupancy, including death, with the path distribution.
for (name in c("base", "lower_recovery")) {
  table <- results |> filter(scenario == name)
  outcome <- paths |> filter(scenario == name)
  check(sum(outcome$probability), 1)
  check(sum(outcome$probability * outcome$pv), sum(table$pv))
  stopifnot(all(table[states] >= 0), all(diff(table$dead) >= 0))
  check(rowSums(table[states]), rep(1, 3))

  for (year in 1:3) {
    mass <- tapply(outcome$probability, outcome[[paste0("year", year)]], sum)
    check(mass[states], unlist(table[year, states]))
  }
}
returning <- paths |>
  filter(year1 == "care", year2 == "independent", year3 == "care")
check(returning$probability, c(0.002, 0.001))
check(returning$pv, rep(18000 / 1.05 + 20000 / 1.05^3, 2))
unpaid <- paths |>
  filter(year1 == "independent", year2 == "dead", year3 == "dead")
check(unpaid$pv, c(0, 0))

# Contrast a lifetime cap on the same recovery-and-return path.
check(min(last(ordinary$bill), annual_cap - first(ordinary$capped)), 2000)
invalid <- base
invalid["dead", ] <- c(0.1, 0, 0.9)
failure <- tryCatch(validate(invalid), error = identity)
stopifnot(inherits(failure, "error"), grepl("absorbing", conditionMessage(failure)))

# Regression checks for inputs that might otherwise change the model silently.
reject <- function(operation) {
  failure <- tryCatch(force(operation), error = identity)
  stopifnot(inherits(failure, "error"))
}

tagged <- assessments |> mutate(member_id = 101:103, comment = NA)
stopifnot(identical(assess(tagged), assessments$decision))
reject(project(base[3:1, ]))
reject(project(base[, 3:1]))
mislabelled <- base
colnames(mislabelled)[3] <- "lost"
reject(project(mislabelled))
missing_entry <- base
missing_entry["dead", "care"] <- NA_real_  # Other entries still sum to one.
reject(project(missing_entry))
reject(change_care(1 / 3))
reject(change_care(c(0.20, 0.80)))
reject(change_care(c(0.10, 0.60, 0.20, 0.10)))
reject(change_care(rev(base["care", ])))
reject(project(base, cap = -1))
check(project(base, cap = 0)$expected, c(0, 0, 0))
check(project(base, cap = 19800)$capped, c(18000, 19800, 19800))
