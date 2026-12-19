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

for (day in c("2024-12-31", "2025-02-01")) {
  valuation <- as.Date(day)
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
  incurred <- sum(summary$paid + summary$case)
  cat("At", day, ":", nrow(known), "claims, incurred £", incurred, "\n")
  if (day == "2024-12-31") stopifnot(incurred == 350)
}

# Hand targets: 2 + 182/366 policy-years, £350 then £650 incurred.
stopifnot(
  abs(sum(policies$exposure) - (2 + 182 / 366)) < 1e-12,
  sum(claims$reported <= as.Date("2024-12-31")) == 2, incurred == 650
)
cat("Observed frequency:", 2 / sum(policies$exposure), "\n")
cat("Observed incurred severity: £", 350 / 2, "\n")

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
print(head(large_claims))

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
print(as.list(premium_totals))
crossing_policy <- large_policies |> filter(policy_id == "P154")
stopifnot(
  nrow(crossing_policy) == 1, crossing_policy$earned_days == 332,
  crossing_policy$duration == 334, round(crossing_policy$earned, 2) == 233.59,
  round(crossing_policy$deferred, 2) == 1.41,
  sum(large_policies$end > end_of_year) == 26,
  premium_totals$written == 101790,
  round(premium_totals$earned, 2) == 101074.04,
  round(premium_totals$deferred, 2) == 715.96
)

observed <- large_claims |> filter(reported < end_of_year)
experience <- large_policies |>
  group_by(deductible) |>
  summarise(policies = n(), exposure = sum(exposure_2024), .groups = "drop") |>
  left_join(observed |> count(deductible, name = "claims"),
            by = "deductible") |>
  mutate(claims = coalesce(claims, 0L), frequency = claims / exposure)
stopifnot(
  sum(experience$policies) == 300, sum(experience$claims) == nrow(observed),
  all(large_policies$earned_days <= large_policies$duration)
)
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

# Independently enumerated integer day and claim-cost totals, by deductible.
stopifnot(
  all(experience$policies == c(75, 75, 75, 75)),
  all(experience$claims == c(75, 75, 75, 75)),
  all(experience$observed_cost == c(74440, 74020, 73705, 73915)),
  all(abs(experience$exposure * 366 - c(19314, 19077, 19138, 19199)) < 1e-8)
)
print(experience)

# sync:end policy-pricing
# sync:begin policy-reserving
# Extend each generated claim with dated payments and replacement case
# estimates.
# These are synthetic transaction histories, not forecasts or observed data.
initial <- large_claims |>
  transmute(claim_id, date = reported, occurred, case, payment = 0)
first <- initial |>
  mutate(date = date + 30, payment = case * 0.4, case = case * 0.6)
settlement <- initial |>
  mutate(date = date + 90, payment = case * 0.6, case = 0)
ledger <- bind_rows(initial, first, settlement)
snapshot <- function(as_at) {
  ledger |>
    filter(date <= as.Date(as_at)) |>
    summarise(paid = sum(payment)) |>
    pull(paid)
}
cat("Paid by 30 June:", snapshot("2024-06-30"), "\n")
cat("Paid by 30 September:", snapshot("2024-09-30"), "\n")
stopifnot(snapshot("2024-06-30") <= snapshot("2024-09-30"))

# Calendar-quarter origin and development, observed only to 30 September.
observed_payments <- ledger |>
  filter(date <= as.Date("2024-09-30"), payment > 0) |>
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
stopifnot(
  abs(q1_age2 - 178626) < 1e-8,
  abs(q1_age3 - 233790) < 1e-8,
  abs(q2_latest - 62290) < 1e-8
)
factor <- q1_age3 / q1_age2
q2_ultimate <- q2_latest * factor
cat("Q2 selected ultimate:", q2_ultimate, "unpaid:", q2_ultimate - q2_latest,
    "\n")
stopifnot(
  (triangle |> filter(origin == 3, age == 1) |> pull(cumulative)) == 0,
  abs(q2_ultimate - 81526.648416244) < 1e-6,
  abs((q2_ultimate - q2_latest) - 19236.648416244) < 1e-6
)

# Freeze the projection before checking the complete Q2 settlement histories.
q2 <- ledger |>
  filter(occurred >= as.Date("2024-04-01"), occurred < as.Date("2024-07-01"))
final <- q2 |>
  arrange(date) |>
  summarise(reported = first(date), settled = last(date),
            paid = sum(payment), case = last(case),
            .by = claim_id)
later_paid <- q2 |>
  filter(date > as.Date("2024-09-30")) |>
  summarise(amount = sum(payment)) |>
  pull(amount)
overestimate <- q2_ultimate - q2_latest - later_paid
print(list(
  claims = nrow(final), last_settlement = max(final$settled),
  paid = sum(final$paid), later_paid = later_paid, overestimate = overestimate
))
stopifnot(
  max(q2$occurred) == as.Date("2024-04-29"),
  max(final$reported) == as.Date("2024-05-31"),
  nrow(final) == 50, max(final$settled) == as.Date("2024-08-29"),
  all(final$case == 0), sum(final$paid) == 62290,
  later_paid == 0, round(overestimate) == 19237
)
# sync:end policy-reserving

# sync:begin policy-catastrophe
# A stipulated event affects three distinct synthetic policy locations.
event <- large_policies |>
  slice_head(n = 3) |>
  mutate(location = c("L1", "L2", "L3"), damage = c(500, 1200, 0))
event_date <- as.Date("2024-04-01")
stopifnot(all(event$start <= event_date), all(event_date < event$end))

# Each policy responds after its own deductible, up to its own limit.
event <- event |> mutate(gross = pmin(pmax(damage - deductible, 0), limit))
gross <- sum(event$gross)

# An occurrence treaty pays up to £500 above £400 of aggregate event loss.
ceded <- min(max(gross - 400, 0), 500)
retained <- gross - ceded
print(event |> select(policy_id, location, damage, deductible, limit, gross))
cat("Event gross, ceded and retained:", gross, ceded, retained, "\n")

# Hand calculation: 300 + 900 + 0 = 1200; layer pays 500.
stopifnot(
  all(event$gross == c(300, 900, 0)),
  gross == 1200, ceded == 500, retained == 700
)

# A larger P002 damage binds its £20,000 policy limit.
limited_gross <- 300 + min(25000 - 300, 20000)
limited_ceded <- min(max(limited_gross - 400, 0), 500)
stopifnot(
  limited_gross == 20300, limited_ceded == 500,
  limited_gross - limited_ceded == 19800
)
# Separate dated liquidity scenario for this event; pounds.
# Gross claims fall due before the treaty recovery is received.
opening_cash <- 1000
claim_date_cash <- opening_cash - gross
facility_draw <- max(-claim_date_cash, 0)
after_recovery <- claim_date_cash + facility_draw + ceded - facility_draw
short_recovery <- 250
after_short_recovery <- claim_date_cash + facility_draw + short_recovery -
  facility_draw
cat(
  "Facility draw, cash after full and short recoveries:",
  facility_draw, after_recovery, after_short_recovery, "\n"
)
stopifnot(facility_draw == 200, after_recovery == 300,
          after_short_recovery == 50)
# sync:end policy-catastrophe
