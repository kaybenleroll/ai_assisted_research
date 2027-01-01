library(dplyr)


# A synthetic closed cohort: coverage begins 1 January 2027.
start <- as.Date("2027-01-01")
end <- as.Date("2028-01-01")
cutoff <- as.Date("2028-01-31")
death_date <- as.Date("2027-06-30")

policies <- tibble(policy_id = 1:1000) |>
  mutate(
    issue_date = start,
    termination_date = if_else(policy_id <= 14, death_date, as.Date(NA))
  )

# Claims are reported separately: two arrive after the extract cutoff.
claims <- tibble(policy_id = 1:14) |>
  mutate(
    death_date = death_date,
    reported_date = if_else(
      policy_id >= 13, as.Date("2028-02-01"), as.Date("2027-12-01")
    )
  )

stopifnot(!anyDuplicated(policies$policy_id))
stopifnot(!anyDuplicated(claims$policy_id))
stopifnot(all(claims$policy_id %in% policies$policy_id))

# Count days from issue inclusive to termination exclusive, bounded by the year.
policies <- policies |>
  mutate(
    exposure_start = pmax(issue_date, start),
    exposure_end = pmin(coalesce(termination_date, end), end),
    exposure_days = as.numeric(exposure_end - exposure_start)
  )
stopifnot(all(policies$exposure_days >= 0))
person_years <- sum(policies$exposure_days) / 365

initial_claims <- claims |> filter(reported_date <= cutoff)
terminations <- policies |> filter(!is.na(termination_date))
missing <- anti_join(terminations, initial_claims, by = "policy_id")
corrected_claims <- inner_join(
  claims, terminations, by = "policy_id", relationship = "one-to-one"
)
stopifnot(
  nrow(corrected_claims) == nrow(claims),
  nrow(claims) == nrow(terminations)
)
stopifnot(all(corrected_claims$death_date == corrected_claims$termination_date))
stopifnot(all(corrected_claims$reported_date >= corrected_claims$death_date))

table_probability <- 0.01
expected <- nrow(policies) * table_probability
initial <- nrow(initial_claims)
corrected <- nrow(corrected_claims)
cat(sprintf("person-years=%.6f; missing IDs=%s\n", person_years,
            paste(missing$policy_id, collapse = ", ")))
cat(sprintf(
  "expected=%g; initial=%d; corrected=%d\n", expected, initial, corrected
))
cat(sprintf("A/E initial=%.2f%%; corrected=%.2f%%\n", 100 * initial / expected,
            100 * corrected / expected))
full_year_count <- sum(is.na(policies$termination_date))
initial_proportion <- initial / nrow(policies)
cat(sprintf("Full years=%d; initial death proportion=%.2f%%\n",
            full_year_count, 100 * initial_proportion))
observed_proportion <- corrected / nrow(policies)
cat(sprintf(
  "corrected observed one-year death proportion=%.4f%%\n",
  100 * observed_proportion
))
cat(sprintf(
  "corrected central rate=%.6f per person-year\n", corrected / person_years
))

# An illustrative weight, not a calibrated credibility model.
weight <- 0.5
illustrative_assumption <- weight * observed_proportion +
  (1 - weight) * table_probability
cat(sprintf(
  "illustrative weighted assumption=%.2f%%\n", 100 * illustrative_assumption
))

weights <- c(0, weight, 1)
blends <- weights * observed_proportion + (1 - weights) * table_probability
print(data.frame(weight = weights, blend = blends))

# Hand benchmarks: 986 full years plus 14 periods of 180 days.
stopifnot(abs(person_years - (986 + 14 * 180 / 365)) < 1e-10)
stopifnot(identical(missing$policy_id, 13:14))
stopifnot(initial == 12, corrected == 14, expected == 10)
stopifnot(corrected / expected == 1.4)
stopifnot(observed_proportion == 0.014)
stopifnot(abs(illustrative_assumption - 0.012) < 1e-12)
