# sync:begin medical-records
library(dplyr)
library(tibble)
library(tidyr)

# In 2024 every member has a full year of cover. Each group has a fixed
# number of visits per month. Admissions occur once a month from January
# for the number of months shown.
groups <- tribble(
  ~group, ~members, ~users, ~visits_per_month, ~admission_months,
  "A",          75,     65,                15,                 9,
  "B",          25,     22,                10,                12
)

# Allowed amounts and excesses are in currency units per service.
terms <- tribble(
  ~service,    ~allowed, ~excess,
  "visit",          100,      20,
  "admission",     2100,     100
)

# Start with the full roster so non-users contribute exposure too.
# Cover includes the start date and excludes the end date.
months <- seq(as.Date("2024-01-01"), by = "month", length.out = 12)
month_ends <- seq(as.Date("2024-02-01"), by = "month", length.out = 12) - 1
enrolment <- groups |>
  uncount(members, .id = "number") |>
  transmute(
    member = sprintf("%s%03d", group, number),
    group, policy = paste0("P", row_number()),
    start = min(months), end = max(month_ends) + 1
  )

# Assign each service to the 15th and each report to month end.
# Cycle through the first 65 members in A and 22 in B. This stipulated
# allocation leaves the other covered members with no services.
calendar <- tibble(month = 1:12, service_date = months + 14, reported = month_ends)
lines <- groups |>
  cross_join(calendar) |>
  mutate(count = visits_per_month + (month <= admission_months)) |>
  uncount(count, .id = "sequence") |>
  mutate(
    user_number = (row_number() - 1) %% users + 1,
    member = sprintf("%s%03d", group, user_number),
    .by = group
  ) |>
  transmute(
    member, service_date, reported,
    service = if_else(sequence <= visits_per_month, "visit", "admission"),
    line_id = paste0(if_else(service == "visit", "V", "A"), row_number()),
    report_id = paste0("R", row_number())
  )

# A partial month earns the covered fraction of its calendar days.
# Use the same exclusive end convention for cover and calendar months.
covered_months <- function(roster) {
  stopifnot(!anyNA(roster$start), !anyNA(roster$end), all(roster$start < roster$end))
  roster |>
    cross_join(tibble(month = months, next_month = month_ends + 1)) |>
    mutate(
      first_day = pmax(start, month),
      after_last_day = pmin(end, next_month),
      days = pmax(0, as.numeric(after_last_day - first_day)),
      fraction = days / as.numeric(next_month - month)
    ) |>
    summarise(months = sum(fraction), .by = member)
}

# Match each service to one enrolment and one benefit schedule.
# Cover depends on the treatment date, even if the report arrives later.
claims <- lines |>
  left_join(enrolment, by = "member", relationship = "many-to-one") |>
  left_join(terms, by = "service", relationship = "many-to-one")
stopifnot(
  !anyNA(claims),
  all(claims$start <= claims$service_date),
  all(claims$service_date < claims$end)
)

# The insurer pays 80% of the balance above the excess on each line.
# The member pays the rest of the allowed amount.
benefit <- function(allowed, excess) {
  pmax(allowed - excess, 0) * 0.80
}

claims <- claims |>
  mutate(insurer = benefit(allowed, excess), member_share = allowed - insurer)

# Aggregate first so a person with several services contributes exposure once.
cost <- claims |>
  summarise(insurer = sum(insurer), member_share = sum(member_share), .by = member)

# A covered member absent from the complete service file has zero cost.
member_costs <- function(roster) {
  roster |>
    left_join(covered_months(roster), by = "member") |>
    left_join(cost, by = "member") |>
    replace_na(list(insurer = 0, member_share = 0))
}

by_group <- function(members) {
  members |>
    summarise(across(c(months, insurer, member_share), sum), .by = group) |>
    mutate(per_member_month = insurer / months)
}

members <- member_costs(enrolment)
non_users <- members |> anti_join(cost, by = "member") |> pull(member)
annual <- by_group(members)

# Pool the totals so each group's weight reflects its covered months.
average <- sum(annual$insurer) / sum(annual$months)

cat("Member-months and annual costs in currency units\n")
print(annual)
cat("Members without services:", paste(non_users, collapse = ", "), "\n")
cat(sprintf("Total insurer benefit: %.2f\n", sum(annual$insurer)))
cat(sprintf("Insurer cost per member-month: %.2f\n", average))

# Starting with the service file loses exposure but keeps all benefits.
# Compare the resulting inflated rate with the full-roster rate.
users <- members |> semi_join(cost, by = "member")
users_only_rate <- sum(users$insurer) / sum(users$months)
cat(sprintf("Users only: %d people, %g member-months\n", nrow(users), sum(users$months)))
cat(sprintf("Apparent cost per member-month: %.2f\n", users_only_rate))
cat(sprintf("Restore all covered members: %.2f per member-month\n", average))
cat(sprintf("Member share: %.2f\n", sum(annual$member_share)))
cat(sprintf("Allowed charges: %.2f\n", sum(claims$allowed)))
# sync:end medical-records

# Reconcile the closed year independently of the member allocation.
reserved <- c(sprintf("A%03d", 66:75), "B023", "B024", "B025")
stopifnot(
  !anyDuplicated(enrolment$member), !anyDuplicated(enrolment$policy),
  !anyDuplicated(lines$line_id), !anyDuplicated(lines$report_id),
  nrow(members) == 100, all(members$months == 12),
  identical(non_users, reserved),
  all(benefit(c(15, 20, 100, 2100), c(20, 20, 20, 100)) == c(0, 0, 64, 1600))
)

expected <- tribble(
  ~group, ~months, ~visit, ~admission, ~per_member_month,
  "A",        900,    180,          9,              28.8,
  "B",        300,    120,         12,              89.6
) |>
  mutate(insurer = visit * 64 + admission * 1600,
         member_share = visit * 36 + admission * 500)
counts <- claims |>
  count(group, service) |>
  pivot_wider(names_from = service, values_from = n)
observed <- annual |> left_join(counts, by = "group")
stopifnot(
  setequal(observed, expected),
  sum(annual$insurer) == 9 * 4800 + 3 * 3200,
  sum(annual$insurer) == 52800,
  sum(annual$insurer + annual$member_share) == 300 * 100 + 21 * 2100,
  average == 44
)

# Count service lines before splitting benefits into payment instalments.
monthly <- claims |>
  mutate(month = format(service_date, "%Y-%m")) |>
  summarise(visit = sum(service == "visit"), admission = sum(service == "admission"),
            benefits = sum(insurer), .by = month)
january_services <- filter(monthly, month == "2024-01")
cat("January 2024 services and insurer benefits in currency units\n")
print(january_services)
# Group A has no October admission. Cross-check all months at the two unit costs.
stopifnot(
  nrow(january_services) == 1, january_services$visit == 15 + 10,
  january_services$admission == 1 + 1, january_services$benefits == 4800,
  identical(monthly$admission[monthly$month == "2024-10"], 1L),
  all(monthly$benefits == monthly$visit * 64 + monthly$admission * 1600)
)

# The benefit is owed once, even though cash arrives in three instalments.
# These percentages give exact minor units for each of the two benefits.
parts <- tribble(
  ~lag, ~percent,
    0L,       80,
    1L,       15,
    2L,        5
)
pay_dates <- seq(as.Date("2024-02-01"), by = "month", length.out = 14) - 1
payments <- claims |>
  select(line_id, reported, insurer) |>
  cross_join(parts) |>
  mutate(
    payment_id = row_number(),
    paid_on = pay_dates[match(reported, month_ends) + lag],
    # Percent of a currency unit equals the same number of cents.
    cents = insurer * percent
  )

cash_by_line <- function(cutoff) {
  payments |>
    filter(reported <= cutoff, paid_on <= cutoff) |>
    summarise(cents = sum(cents), .by = line_id)
}

closed <- claims |> left_join(cash_by_line(as.Date("2025-02-28")), by = "line_id")
january <- cash_by_line(as.Date("2024-01-31"))
stopifnot(
  !anyDuplicated(payments$payment_id),
  all(closed$cents == 100 * closed$insurer),
  sum(january$cents) == 4800 * 80
)

# Compare one visit before and after the allowed fee changes.
visit <- terms |> filter(service == "visit")
bills <- tribble(
  ~terms,       ~allowed,
  "Historical", visit$allowed,
  "Revised",    visit$allowed * 1.05
) |>
  mutate(
    write_off = 150 - allowed, balance = allowed - visit$excess,
    benefit = benefit(allowed, visit$excess), member = allowed - benefit
  )
cat("Clinic bill of 150, historical and revised terms\n")
print(bills)
original <- bills |> filter(terms == "Historical") |> pull(benefit)
revised <- bills |> filter(terms == "Revised") |> pull(benefit)
growth <- revised / original - 1
shortcut <- original * 1.05
cat(sprintf("Benefit growth: %.2f%%. Incorrect direct uplift: %.2f\n", 100 * growth, shortcut))
stopifnot(
  all(bills$member == c(36, 37)), all(bills$write_off == c(50, 45)),
  150 - original == 86, (150 - original) - 36 == 50,
  revised - original == 4, growth == 1 / 16, shortcut == 67.20
)

# Reconcile the member's admission bill with the independent insurer calculation.
admission <- terms |>
  filter(service == "admission") |>
  mutate(
    shareable = pmax(allowed - excess, 0),
    member_coinsurance = 0.20 * shareable,
    member_total = excess + member_coinsurance
  )
cat("Admission after excess, member coinsurance and total payable by the member\n")
admission |>
  select(shareable, member_coinsurance, member_total) |>
  print()
stopifnot(
  nrow(admission) == 1,
  admission$member_total == admission$allowed - benefit(admission$allowed, admission$excess),
  admission$shareable == 2000, admission$member_coinsurance == 400, admission$member_total == 500
)

service_totals <- claims |> summarise(benefits = sum(insurer), .by = service)
cat("Annual benefits from the historical service ledger\n")
print(service_totals)
stopifnot(
  setequal(service_totals$service, c("visit", "admission")),
  service_totals$benefits[service_totals$service == "visit"] == 300 * 64,
  service_totals$benefits[service_totals$service == "admission"] == 21 * 1600,
  sum(service_totals$benefits) == sum(annual$insurer)
)

# Alternative policy. The first 100 is deductible each year. After that
# the member pays 20% until total spending reaches 110, including the deductible.
# Take differences in the running totals to get the charge for each visit.
# Grouping by year resets both limits at the start of a new policy year.
annual_shares <- function(years) {
  tibble(year = years, allowed = 80) |>
    mutate(
      deductible_to_date = pmin(cumsum(allowed), 100),
      deductible = deductible_to_date - lag(deductible_to_date, default = 0),
      member_to_date = pmin(deductible_to_date + cumsum(allowed - deductible) * 0.20, 110),
      member = member_to_date - lag(member_to_date, default = 0),
      coinsurance = member - deductible,
      shared = coinsurance / 0.20,
      insurer_shared = shared - coinsurance,
      fully_covered = allowed - deductible - shared,
      insurer = allowed - member,
      .by = year
    ) |>
    select(year, deductible, coinsurance, shared, insurer_shared,
           fully_covered, insurer, member_to_date)
}

same_year <- annual_shares(c(2024, 2024))
reset <- annual_shares(c(2024, 2025))
cat("Two visits of 80, first in one year and then across a reset\n")
same_year |> as.data.frame() |> print(row.names = FALSE)
reset |> as.data.frame() |> print(row.names = FALSE)
stopifnot(
  all(same_year$insurer == c(0, 160 - 110)),
  all(same_year$member_to_date == c(80, 110)),
  all(same_year$deductible == c(80, 20)),
  all(same_year$coinsurance == c(0, 10)),
  sum(reset$insurer) == 0, all(reset$member_to_date == 80),
  # Once the deductible is met, only 10 of the member's spending limit remains.
  same_year$shared[2] == (110 - 100) / 0.20,
  same_year$insurer_shared[2] == 0.80 * 50,
  same_year$fully_covered[2] == 80 - 20 - 50,
  all(same_year$insurer == same_year$insurer_shared + same_year$fully_covered),
  all(reset$shared == 0), all(reset$fully_covered == 0)
)

# Add the two visits without counting the running member totals twice.
same_total <- sum(same_year$deductible + same_year$coinsurance + same_year$insurer)
reset_member <- sum(reset$deductible + reset$coinsurance)
cat(sprintf("Two visits: %.2f allowed, %.2f paid by the member after reset\n",
            same_total, reset_member))
stopifnot(same_total == 2 * 80, reset_member == same_total - sum(reset$insurer))

# The figure divides both services by the full exposure of each group.
rates <- claims |>
  summarise(benefit = sum(insurer), .by = c(group, service)) |>
  left_join(select(annual, group, months, per_member_month), by = "group") |>
  mutate(cost = benefit / months) |>
  pivot_wider(id_cols = c(group, per_member_month), names_from = service, values_from = cost)
cat("Insurer cost per member-month by service\n")
print(rates)
stopifnot(
  all(rates$visit + rates$admission == rates$per_member_month),
  setequal(select(rates, group, visit, admission), tribble(
    ~group, ~visit,         ~admission,
    "A",    180 * 64 / 900, 9 * 1600 / 900,
    "B",    120 * 64 / 300, 12 * 1600 / 300
  ))
)

# Count services from the ledger and people from the roster.
service_counts <- claims |>
  count(service) |>
  left_join(service_totals, by = "service", relationship = "one-to-one")
cat("Annual services across both groups\n")
print(service_counts)
cat(sprintf("Members with no services: %d\n", length(non_users)))
stopifnot(
  length(non_users) == nrow(members) - nrow(users), length(non_users) == 13,
  setequal(service_counts$service, c("visit", "admission")),
  service_counts$n[service_counts$service == "visit"] == 12 * (15 + 10),
  service_counts$n[service_counts$service == "admission"] == 9 + 12,
  all(service_counts$benefits == service_counts$n *
        if_else(service_counts$service == "visit", 64, 1600))
)

# A group's share of months can differ from its share of benefits.
b_months <- annual$months[annual$group == "B"] / sum(annual$months)
b_benefits <- annual$insurer[annual$group == "B"] / sum(annual$insurer)
relative_months <- annual$months[annual$group == "A"] / annual$months[annual$group == "B"]
gap <- rates |>
  summarise(across(c(visit, admission), ~ .x[group == "B"] - .x[group == "A"]))
cat(sprintf("B share of months: %.2f%%. B share of benefits: %.2f%%\n",
            100 * b_months, 100 * b_benefits))
cat(sprintf("A months divided by B months: %g\n", relative_months))
cat("Additional cost per member-month in B by service\n")
print(gap)
stopifnot(
  b_months == 25 / (75 + 25), relative_months == (1 - b_months) / b_months,
  b_benefits > 0.5, annual$insurer[annual$group == "B"] > annual$insurer[annual$group == "A"],
  gap$admission > gap$visit, gap$visit > 0
)

# Rebuild the denominator after changing a non-user's start date.
late <- enrolment |>
  mutate(start = if_else(member == "A066", as.Date("2024-01-16"), start))
stopifnot(!any(claims$member == "A066"))
late_members <- member_costs(late)
late_annual <- by_group(late_members)
late_months <- sum(late_annual$months)
late_average <- sum(late_annual$insurer) / late_months
cat("A066 joins on 16 January. Revised group experience\n")
late_annual |> as.data.frame() |> print(digits = 9, row.names = FALSE)
cat(sprintf("Revised portfolio member-months: %.6f\n", late_months))
cat(sprintf("Revised insurer cost per member-month: %.6f\n", late_average))

# Reconcile the portfolio loss with the days excluded from A066's cover.
lost_months <- sum(annual$months) - late_months
original_start <- enrolment$start[enrolment$member == "A066"]
new_start <- late$start[late$member == "A066"]
excluded_days <- as.integer(new_start - original_start)
january_days <- as.integer(month_ends[1] - months[1]) + 1L
cat(sprintf("Lost exposure: %d/%d of a member-month\n", excluded_days, january_days))
stopifnot(abs(lost_months - excluded_days / january_days) < 1e-10)

# Independently count 16 days of January and 11 full months.
changed_member <- late_members |> filter(member == "A066")
changed_group <- late_annual |> filter(group == "A")
stopifnot(
  abs(changed_member$months - (11 + 16 / 31)) < 1e-10,
  abs(changed_group$months - (900 - 15 / 31)) < 1e-10,
  abs(late_months - (1200 - 15 / 31)) < 1e-10,
  identical(filter(late_annual, group == "B"), filter(annual, group == "B")),
  identical(late_annual$insurer, annual$insurer),
  abs(changed_group$per_member_month - 25920 / (900 - 15 / 31)) < 1e-8,
  abs(late_average - 52800 / (1200 - 15 / 31)) < 1e-8
)

first_visit <- payments |>
  filter(line_id == "V1") |>
  mutate(outstanding_cents = 100 * original - cumsum(cents)) |>
  select(payment_id, paid_on, cents, outstanding_cents)
cat("First visit instalments and outstanding benefit in minor units\n")
print(first_visit)
stopifnot(
  identical(first_visit$payment_id, 1:3),
  identical(first_visit$paid_on, as.Date(c("2024-01-31", "2024-02-29", "2024-03-31"))),
  all(first_visit$cents == c(5120, 960, 320)),
  all(first_visit$outstanding_cents == c(1280, 320, 0))
)

# The 13 omitted members each have 12 months and zero benefits.
stopifnot(
  nrow(users) == 65 + 22, sum(users$months) == 1200 - 13 * 12,
  sum(users$insurer) == sum(annual$insurer),
  abs(users_only_rate - 52800 / 1044) < 1e-10, users_only_rate > average,
  sum(annual$member_share) == 300 * 36 + 21 * 500,
  sum(annual$member_share) == 21300, sum(claims$allowed) == 52800 + 21300
)
