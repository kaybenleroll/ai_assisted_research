# sync:begin policy-records
# Follow individual synthetic policies into dated claims experience.
library(dplyr)
library(tibble)

# Dates use an inclusive start and an exclusive coverage end.
policies <- tibble(
  policy_id = c("P1", "P2", "P3"),
  start = as.Date(rep("2024-01-01", 3)),
  end = as.Date(c("2025-01-01", "2024-07-01", "2025-01-01")),
  premium = c(366, 182, 366)
)

claims <- tibble(
  claim_id = c("C1", "C2", "C3"),
  policy_id = c("P1", "P1", "P2"),
  occurred = as.Date(c("2024-03-01", "2024-12-20", "2024-05-01")),
  reported = as.Date(c("2024-03-05", "2025-01-10", "2024-05-04"))
)

# Payments are incremental; case estimates replace earlier snapshots.
movements <- tibble(
  claim_id = c("C1", "C1", "C2", "C3"),
  date = as.Date(c("2024-03-05", "2024-06-01", "2025-01-10", "2024-05-04")),
  payment = c(0, 100, 0, 0),
  case = c(200, 150, 300, 100)
)

# Check links and dates before aggregating, including the no-claim policy.
unique_policy_ids <- !anyDuplicated(policies$policy_id)
unique_claim_ids <- !anyDuplicated(claims$claim_id)
stopifnot(unique_policy_ids, unique_claim_ids)
linked <- claims |> left_join(policies, by = "policy_id")
known_policies <- !anyNA(linked$start)
within_coverage <- all(
  linked$occurred >= linked$start & linked$occurred < linked$end
)
reports_follow_occurrence <- all(linked$reported >= linked$occurred)

stopifnot(known_policies, within_coverage, reports_follow_occurrence)
checked_movements <- movements |> left_join(claims, by = "claim_id")
stopifnot(
  !anyNA(checked_movements$reported),
  all(checked_movements$date >= checked_movements$reported)
)

policies <- policies |> mutate(exposure = as.numeric(end - start) / 366)
print(policies)
print(claims)
print(movements)

claim_snapshot <- function(valuation) {
  known <- claims |>
    filter(reported <= valuation) |>
    select(claim_id, policy_id)
  history <- movements |>
    filter(date <= valuation) |>
    inner_join(known, by = "claim_id")
  summary <- history |>
    arrange(date) |>
    group_by(claim_id) |>
    summarise(paid = sum(payment), case = last(case), .groups = "drop")
  list(claims = nrow(known), incurred = sum(summary$paid + summary$case))
}

december <- claim_snapshot(as.Date("2024-12-31"))
february <- claim_snapshot(as.Date("2025-02-01"))
print(list(december = december, february = february))

# Use the December reports for both rates, including P3 in earned exposure.
exposure <- sum(policies$exposure)
cat("Earned policy-years:", exposure, "\n")
frequency <- december$claims / exposure
severity <- december$incurred / december$claims
cat("December claims per policy-year:", frequency, "\n")
cat("December incurred per claim (£):", severity, "\n")

# Hand targets for the original fixture.
stopifnot(
  abs(exposure - (2 + 182 / 366)) < 1e-12,
  december$claims == 2, december$incurred == 350,
  february$claims == 3, february$incurred == 650, severity == 175
)
# sync:end policy-records
# sync:begin policy-portfolio
# Construct the same varied synthetic book in both languages. These simple
# arithmetic rules are teaching assumptions, not calibrated distributions.
ids <- 1:300
large_policies <- tibble(
  policy_id = sprintf("P%03d", ids),
  start = as.Date("2024-01-01") + ids %% 60,
  duration = 180 + ids %% 181,
  premium = 200 + (ids %% 9) * 35,
  deductible = 100 + (ids %% 4) * 100,
  limit = 10000 + (ids %% 5) * 5000
) |> mutate(end = start + duration)

# Some policies have no claims, some one, and some two.
large_claims <- large_policies |>
  mutate(claim_count = ids %% 3) |>
  tidyr::uncount(claim_count) |>
  group_by(policy_id) |>
  mutate(claim_number = row_number()) |>
  ungroup() |>
  mutate(
    claim_id = paste0(policy_id, "-C", claim_number),
    occurred = start + 30 * claim_number,
    reported = occurred + 2 + premium %% 45,
    case = 500 + premium * claim_number
  )
large_movements <- large_claims |>
  transmute(claim_id, date = reported, case, payment = 0)
stopifnot(
  !anyDuplicated(large_policies$policy_id),
  !anyDuplicated(large_claims$claim_id),
  all(large_claims$policy_id %in% large_policies$policy_id),
  all(large_claims$occurred >= large_claims$start),
  all(large_claims$occurred < large_claims$end),
  all(large_claims$reported >= large_claims$occurred),
  nrow(large_policies) == 300, nrow(large_claims) == 300
)
print(head(large_policies))
print(large_claims |>
        select(policy_id, claim_id, occurred, reported, case) |>
        head() |> as.data.frame())

# sync:end policy-portfolio
# sync:begin policy-pricing
# Restrict earned exposure to calendar 2024; policies may continue into 2025.
end_of_year <- as.Date("2025-01-01")
large_policies <- large_policies |>
  mutate(
    earned_days = as.numeric(pmin(end, end_of_year) - start),
    exposure_2024 = earned_days / 366,
    # Premium is for the full term, including any days in 2025.
    earned = premium * earned_days / duration,
    deferred = premium - earned
  )
premium_totals <- large_policies |>
  summarise(written = sum(premium), earned = sum(earned), deferred = sum(deferred))
cat(sprintf("Written, earned in 2024 and deferred to 2025 (£): %.2f %.2f %.2f\n",
            premium_totals$written, premium_totals$earned, premium_totals$deferred))
crossing_policy <- large_policies |> filter(policy_id == "P154")
crossings <- sum(large_policies$end > end_of_year)
cat("Policies extending into 2025:", crossings, "\n")
print(as.data.frame(crossing_policy), digits = 10)

observed <- large_claims |> filter(reported < end_of_year)
experience <- large_policies |>
  group_by(deductible) |>
  summarise(policies = n(), exposure = sum(exposure_2024), .groups = "drop") |>
  left_join(observed |> count(deductible, name = "claims"),
            by = "deductible") |>
  mutate(claims = coalesce(claims, 0L), frequency = claims / exposure)
print(experience)

# Treat initial case estimates as observed costs, not developed ultimates.
costs <- observed |>
  group_by(deductible) |>
  summarise(observed_cost = sum(case), .groups = "drop")
experience <- experience |>
  left_join(costs, by = "deductible") |>
  mutate(
    severity = observed_cost / claims,
    pure_premium = observed_cost / exposure,
    # A stipulated 30% of premium covers expenses and margin.
    indicated_rate = pure_premium / 0.70
  )

print(as.data.frame(experience), digits = 10)

# Fixed checks for the original policy and claim records.
stopifnot(
  nrow(crossing_policy) == 1, crossing_policy$earned_days == 332,
  crossing_policy$duration == 334, round(crossing_policy$earned, 2) == 233.59,
  round(crossing_policy$deferred, 2) == 1.41,
  crossings == 26,
  premium_totals$written == 101790,
  round(premium_totals$earned, 2) == 101074.04,
  round(premium_totals$deferred, 2) == 715.96
)
stopifnot(
  sum(experience$policies) == 300, sum(experience$claims) == nrow(observed),
  all(large_policies$earned_days <= large_policies$duration)
)
# Independently enumerated integer day and claim-cost totals, by deductible.
stopifnot(
  all(experience$policies == c(75, 75, 75, 75)),
  all(experience$claims == c(75, 75, 75, 75)),
  all(experience$observed_cost == c(74440, 74020, 73705, 73915)),
  all(abs(experience$exposure * 366 - c(19314, 19077, 19138, 19199)) < 1e-8)
)

# sync:end policy-pricing
# sync:begin policy-reserving
# Extend each generated claim with dated payments and replacement case
# estimates.
# These are synthetic transaction histories, not forecasts or observed data.
initial <- large_claims |>
  transmute(claim_id, date = reported, occurred, case, payment = 0)
first_share <- 0.4
remaining_share <- 1 - first_share
stopifnot(first_share >= 0, first_share <= 1)
first <- initial |>
  mutate(date = date + 30, payment = case * first_share, case = case * remaining_share)
settlement <- initial |>
  mutate(date = date + 90, payment = case * remaining_share, case = 0)
ledger <- bind_rows(initial, first, settlement)
snapshot <- function(as_at) {
  ledger |>
    filter(date <= as.Date(as_at)) |>
    summarise(paid = sum(payment)) |>
    pull(paid)
}
valuation <- as.Date("2024-09-30")
if (valuation != as.Date("2024-09-30")) {
  stop("This triangle requires 30 September 2024 and the Q1 age-3 link.")
}
paid_june <- snapshot("2024-06-30")
paid_september <- snapshot(valuation)
cat("Paid by 30 June and 30 September (£):", paid_june, paid_september, "\n")

# Calendar-quarter origin and development, observed only to 30 September.
observed_payments <- ledger |>
  filter(date <= valuation, payment > 0) |>
  mutate(
    origin = (as.integer(format(occurred, "%m")) - 1) %/% 3 + 1,
    age = (as.integer(format(date, "%m")) - 1) %/% 3 + 2 - origin
  )
triangle <- observed_payments |>
  group_by(origin, age) |>
  summarise(incremental = sum(payment), .groups = "drop") |>
  tidyr::complete(origin = 1:3, age = 1:3, fill = list(incremental = 0)) |>
  arrange(origin, age) |>
  group_by(origin) |>
  mutate(cumulative = cumsum(incremental)) |>
  ungroup() |>
  filter(origin + age <= 4)
print(triangle)
q1_age2 <- triangle |>
  filter(origin == 1, age == 2) |>
  pull(cumulative)
q1_age3 <- triangle |>
  filter(origin == 1, age == 3) |>
  pull(cumulative)
q2_latest <- triangle |>
  filter(origin == 2, age == 2) |>
  pull(cumulative)
factor <- q1_age3 / q1_age2
cat("Q1 age-2 to age-3 factor:", factor, "\n")
q2_ultimate <- q2_latest * factor
q2_unpaid <- q2_ultimate - q2_latest
cat("Q2 projected ultimate and unpaid (£):", q2_ultimate, q2_unpaid, "\n")

# Freeze the projection before checking the complete Q2 settlement histories.
q2 <- ledger |>
  filter(occurred >= as.Date("2024-04-01"), occurred < as.Date("2024-07-01"))
final <- q2 |>
  arrange(date) |>
  summarise(reported = first(date), settled = last(date),
            paid = sum(payment), case = last(case),
            .by = claim_id)
later_paid <- q2 |>
  filter(date > valuation) |>
  summarise(amount = sum(payment)) |>
  pull(amount)
overestimate <- q2_unpaid - later_paid
realised_factor <- sum(final$paid) / q2_latest
print(list(
  claims = nrow(final), last_occurrence = max(q2$occurred),
  last_report = max(final$reported), last_settlement = max(final$settled),
  realised_factor = realised_factor,
  paid = sum(final$paid), later_paid = later_paid, overestimate = overestimate
))

# Compare the frozen estimate and later settlement with the fixture.
stopifnot(
  paid_june <= paid_september,
  nrow(triangle) == 6,
  (triangle |> filter(origin == 1, age == 1) |> pull(cumulative)) == 9996,
  (triangle |> filter(origin == 2, age == 1) |> pull(cumulative)) == 24916,
  abs(q1_age2 - 178626) < 1e-8,
  abs(q1_age3 - 233790) < 1e-8,
  abs(q2_latest - 62290) < 1e-8
)
stopifnot(
  (triangle |> filter(origin == 3, age == 1) |> pull(cumulative)) == 0,
  abs(q2_ultimate - 81526.648416244) < 1e-6,
  abs(q2_unpaid - 19236.648416244) < 1e-6
)
stopifnot(
  max(q2$occurred) == as.Date("2024-04-29"),
  max(final$reported) == as.Date("2024-05-31"),
  nrow(final) == 50, max(final$settled) == as.Date("2024-08-29"),
  all(final$case == 0), sum(final$paid) == 62290,
  realised_factor == 1, later_paid == 0, round(overestimate) == 19237
)
# sync:end policy-reserving

# sync:begin policy-catastrophe
# A stipulated event affects three distinct synthetic policy locations.
damage <- tribble(
  ~policy_id, ~location, ~damage,
  "P001", "L1", 500,
  "P002", "L2", 1200,
  "P003", "L3", 0
)
event_date <- as.Date("2024-04-01")
attachment <- 400
treaty_limit <- 500

event_losses <- function(damage) {
  event <- damage |>
    left_join(large_policies, by = "policy_id", relationship = "one-to-one")
  stopifnot(all(event$start <= event_date), all(event_date < event$end))

  # Each policy responds after its own deductible, up to its own limit.
  event <- event |>
    mutate(gross = pmin(pmax(damage - deductible, 0), limit))
  gross <- sum(event$gross)

  # Apply the occurrence layer once to the whole event.
  ceded <- min(max(gross - attachment, 0), treaty_limit)
  print(event |> select(policy_id, location, damage, deductible, limit, gross))
  cat("Gross, ceded and retained (£):", gross, ceded, gross - ceded, "\n")
  list(gross = gross, ceded = ceded, retained = gross - ceded)
}

cat("Original event (£):\n")
original <- event_losses(damage)

# Change just P002's damage and reuse the same policy and treaty terms.
limited_damage <- damage |>
  mutate(damage = if_else(policy_id == "P002", 25000, damage))
cat("Event with larger P002 damage (£):\n")
limited <- event_losses(limited_damage)
# Separate dated liquidity scenario for this event; pounds.
# Gross claims fall due before the treaty recovery is received.
opening_cash <- 1000
claim_date_cash <- opening_cash - original$gross
required_funding <- max(-claim_date_cash, 0)
committed <- 200
facility_draw <- min(required_funding, committed)
unfunded <- required_funding - facility_draw
cat("Required funding, committed draw, unfunded (£):",
    required_funding, facility_draw, unfunded, "\n")
cat("1 May cash with committed draw (£):", claim_date_cash + facility_draw, "\n")

# Assume any shortfall is financed on the same terms before payment.
short_recovery <- 250
after_recovery <- claim_date_cash + original$ceded
after_short_recovery <- claim_date_cash + short_recovery
cat("1 July cash after full funding and repayment (£):",
    "full recovery:", after_recovery, "short recovery:", after_short_recovery, "\n")
# Fixed checks for both events and the original event's funding.
stopifnot(
  original$gross == 1200, original$ceded == 500, original$retained == 700,
  limited$gross == 20300, limited$ceded == 500, limited$retained == 19800,
  required_funding == 200, unfunded == 0,
  facility_draw == 200, after_recovery == 300, after_short_recovery == 50
)
# sync:end policy-catastrophe
