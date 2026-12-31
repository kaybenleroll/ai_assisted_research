# sync:begin medical-renewal
library(dplyr)
library(tidyr)
library(tibble)

# Completed 2024 records. Exposure includes members who made no claims.
history <- tribble(
  ~group, ~member_months, ~visit, ~admission,
  "A",               900,    180,          9,
  "B",               300,    120,         12
)
cat("Covered months and service counts in 2024\n")
print(history)

# Within each group, visit frequency rises 10%; admission frequency stays fixed.
# Both allowed fees rise 5%. The insurer pays 80% after the fixed excess.
terms <- tribble(
  ~service,    ~allowed, ~excess, ~use_factor,
  "visit",          100,      20,        1.10,
  "admission",     2100,     100,        1.00
) |>
  mutate(
    new_allowed = allowed * 1.05,
    old_benefit = 0.80 * pmax(allowed - excess, 0),
    new_benefit = 0.80 * pmax(new_allowed - excess, 0)
  )
cat("Fee, fixed excess and insurer benefit per service\n")
print(terms, width = Inf)

# Each group's service counts share the full exposure denominator.
# Frequency is services per member-month. Cost rate is currency per member-month.
rates <- history |>
  pivot_longer(c(visit, admission), names_to = "service", values_to = "count") |>
  left_join(terms, by = "service", relationship = "many-to-one") |>
  mutate(
    frequency = count / member_months,
    cost_rate = frequency * old_benefit,
    new_frequency = frequency * use_factor
  )
cat("Historical and projected services and historical cost per member-month\n")
rates |>
  select(group, service, frequency, cost_rate, new_frequency) |>
  print(width = Inf)

# With a full year of cover, dividing by 12 recovers the original membership.
original <- history |> transmute(group, members = member_months / 12)

# Keep the 60 A and 40 B members fixed for the later benefit illustration.
# To test another quote, change only the assignment to renewal below.
trial_members <- tribble(
  ~group, ~members,
  "A",          60,
  "B",          40
)

renewal <- trial_members

project <- function(membership, service_rates = rates) {
  stopifnot(!anyNA(membership$group), !anyDuplicated(membership$group))
  counts <- membership[["members"]]
  if (!is.numeric(counts) || !all(is.finite(counts)) || any(counts < 0)) {
    stop("Membership counts must be finite and non-negative")
  }
  if (!any(counts > 0)) stop("At least one group must have members")

  # Each enrolled group needs a rate for every service, even at zero use.
  rows <- membership |>
    cross_join(select(terms, service)) |>
    left_join(service_rates, by = c("group", "service"), relationship = "one-to-one")
  stopifnot(!anyNA(select(rows, frequency, new_frequency, old_benefit, new_benefit)))

  # One month of cover per member. Change mix first, then use, then fees.
  # The final step prices all projected services at the revised benefit.
  rows |>
    transmute(
      group, service,
      mix_count = members * frequency,
      mix_cost = mix_count * old_benefit,
      new_count = members * new_frequency,
      use_cost = new_count * old_benefit,
      new_cost = new_count * new_benefit
    )
}

base <- project(renewal)
alternative <- project(original)
cat("Renewal month by group and service, costs in currency units\n")
base |> as.data.frame() |> print(row.names = FALSE)

# Compare the two memberships at identical projected use and benefits.
by_service <- base |>
  summarise(count = sum(new_count), cost = sum(new_cost), .by = service)
alt_service <- alternative |>
  summarise(count = sum(new_count), cost = sum(new_cost), .by = service)
cat("Renewal totals by service\n")
by_service |> as.data.frame() |> print(row.names = FALSE)
cat("Original mix at new fees and use, monthly totals by service\n")
alt_service |> as.data.frame() |> print(row.names = FALSE)

# Each step retains the previous changes. The mix step also includes a size
# effect if the revised total membership differs from the original 100.
# Applying fees last puts the fee increase on extra visits in the fee step.
steps <- tribble(
  ~step,                  ~cost,
  "2024 monthly average", sum(rates$count * rates$old_benefit) / 12,
  "Change mix",           sum(base$mix_cost),
  "Change visit use",     sum(base$use_cost),
  "Change fees",          sum(base$new_cost)
) |>
  mutate(increase = cost - lag(cost))
cat("Monthly insurer cost and change from the preceding step\n")
steps |>
  mutate(increase = if_else(is.na(increase), "-", sprintf("%.2f", increase))) |>
  as.data.frame() |>
  print(row.names = FALSE)

# Fixed expense is 6 per member-month. After spending 10% of premium,
# the remaining 90% must cover claims and fixed expense with no margin.
fixed <- 6
proportional <- 0.10

quote_month <- function(rows, membership) {
  rows |>
    summarise(
      monthly_claims = sum(new_cost),
      per_member = monthly_claims / sum(membership$members),
      premium = (per_member + fixed) / (1 - proportional)
    )
}

quotes <- bind_rows(
  renewal = quote_month(base, renewal),
  original_mix = quote_month(alternative, original),
  .id = "scenario"
)

# The first-quarter forecast assumes the same membership in all three months.
quarter <- 3 * sum(base$new_cost)
cat("Monthly claims, claims per member and premium per member\n")
quotes |> as.data.frame() |> print(digits = 8, row.names = FALSE)
cat(sprintf("Expected first-quarter benefits at renewal: %.2f\n", quarter))

# In this separate example the two populations must count the same kind
# of visit. Use member-years for both and vary the weight on own experience.
own_rate <- 4 / 20
reference_rate <- 150 / 1000

blend <- function(weight, comparable = TRUE) {
  stopifnot(comparable, all(weight >= 0 & weight <= 1))
  weight * own_rate + (1 - weight) * reference_rate
}

sensitivity <- tibble(
  own_weight = c(0, 0.25, 1),
  visits_per_member_year = blend(own_weight)
)
cat("Sensitivity of visit frequency to the weight on own experience\n")
sensitivity |> as.data.frame() |> print(row.names = FALSE)

# Isolate the effect of a lower excess at unchanged use. Then assume one
# extra visit in A to test the cost of a possible change in behaviour.
# This is a sensitivity, not evidence that the lower excess causes extra use.
trial_rows <- project(trial_members)
new_fee <- terms |> filter(service == "visit") |> pull(new_allowed)
generous_benefit <- 0.80 * max(new_fee - 10, 0)
trial <- trial_rows |>
  filter(service == "visit") |>
  mutate(
    same_use = new_count * generous_benefit,
    extra_visit = new_count + if_else(group == "A", 1, 0),
    higher_use = extra_visit * generous_benefit
  )

design_change <- sum(trial$same_use - trial$new_cost)
use_change <- sum(trial$higher_use - trial$same_use)
cat("Separate visit illustration: 60 members in A and 40 in B\n")
cat(sprintf("Benefit per visit with excess 10: %.2f\n", generous_benefit))
cat(sprintf("Additional monthly cost at unchanged use: %.2f\n", design_change))
cat(sprintf("Further cost for one extra visit in A: %.2f\n", use_change))
cat(sprintf("Combined increase: %.2f\n", design_change + use_change))
# sync:end medical-renewal

# Absolute tolerances allow binary rounding only. Do not round the quote.
check <- function(actual, expected) {
  stopifnot(length(actual) == length(expected), all(abs(actual - expected) < 1e-9))
}

# Scale the historical visit frequency, keeping non-users in the denominator.
visit_rates <- rates |>
  filter(service == "visit") |>
  transmute(group, per_hundred = 100 * frequency)
per_hundred <- setNames(visit_rates$per_hundred, visit_rates$group)
relative_rate <- per_hundred[["B"]] / per_hundred[["A"]]
cat("Historical visits per 100 member-months\n")
print(visit_rates)
cat(sprintf("Group B to A visit frequency ratio: %g\n", relative_rate))
check(per_hundred[["B"]], 100 * 10 / 25)
check(relative_rate, (10 / 25) / (15 / 75))

# The text's 60/40 illustration is independent of edits to the live quote.
mix_by_group <- trial_rows |> summarise(cost = sum(mix_cost), .by = group)
extra_visits <- sum(trial$new_count - trial$mix_count)
admission <- terms |> filter(service == "admission")
admission_uplift <- admission$new_benefit - admission$old_benefit
visit_uplift <- generous_benefit - terms$new_benefit[terms$service == "visit"]
cat("Monthly claims after the mix change alone, for 60 A and 40 B\n")
print(mix_by_group)
cat(sprintf("Extra visits from higher use: %.1f\n", extra_visits))
cat(sprintf("Admission benefit increase from fees: %.2f\n", admission_uplift))
cat(sprintf("Visit benefit increase from the lower excess: %.2f\n", visit_uplift))
check(mix_by_group$cost[mix_by_group$group == "A"], 60 * 28.80)
check(mix_by_group$cost[mix_by_group$group == "B"], 40 * 89.60)
check(extra_visits, 0.10 * (12 + 16))
check(admission_uplift, 0.80 * 0.05 * 2100)
check(visit_uplift, 0.80 * (20 - 10))

# Compare growth against the original benefit, and the excess against the fee.
leverage <- terms |>
  transmute(service, benefit_growth = new_benefit / old_benefit - 1,
            excess_share = excess / allowed)
cat("Benefit growth and fixed excess as a share of the original fee\n")
leverage |>
  mutate(across(where(is.numeric), ~ sprintf("%.4f%%", 100 * .x))) |>
  print()
# A fixed excess leaves the entire fee increase in the covered balance.
visit_terms <- filter(leverage, service == "visit")
admission_terms <- filter(leverage, service == "admission")
check(visit_terms$benefit_growth, 5 / 80)
check(admission_terms$benefit_growth, 105 / 2000)
check(visit_terms$excess_share, 1 / 5)
check(admission_terms$excess_share, 1 / 21)
stopifnot(visit_terms$benefit_growth > admission_terms$benefit_growth,
          visit_terms$excess_share > admission_terms$excess_share)

# Compare volumes before the change in use, on the two fixed memberships.
volume <- alternative |>
  summarise(historical = sum(mix_count), .by = service) |>
  left_join(
    trial_rows |> summarise(trial = sum(mix_count), .by = service),
    by = "service", relationship = "one-to-one"
  )
cat("Expected monthly services before changing use, historical and 60 A, 40 B\n")
print(volume)
check(volume$historical[volume$service == "visit"], sum(history$visit) / 12)
check(volume$historical[volume$service == "admission"], sum(history$admission) / 12)
check(volume$trial[volume$service == "visit"], 12 + 16)
check(volume$trial[volume$service == "admission"], 0.60 + 1.60)

# The 60/40 trial transfers exposure between groups without changing total size.
movement <- trial_members |>
  left_join(original, by = "group", suffix = c("_trial", "_original"),
            relationship = "one-to-one") |>
  mutate(change = members_trial - members_original)
cost_rate <- rates |> summarise(cost = sum(cost_rate), .by = group)
gain <- movement$change[movement$group == "B"]
mix_increase <- gain * (cost_rate$cost[cost_rate$group == "B"] -
                        cost_rate$cost[cost_rate$group == "A"])
cat(sprintf("Member-months transferred from A to B: %g\n", gain))
cat(sprintf("Extra monthly benefit cost from that transfer: %.2f\n", mix_increase))
check(-movement$change[movement$group == "A"], gain)
check(gain, 75 - 60)
check(mix_increase, sum(trial_rows$mix_cost) - sum(alternative$mix_cost))

# Reprice each transferred member-month at the new use and fee assumptions.
new_rates <- rates |>
  summarise(cost = sum(new_frequency * new_benefit), .by = group)
new_rate <- setNames(new_rates$cost, new_rates$group)
new_mix_increase <- gain * (new_rate[["B"]] - new_rate[["A"]])
cat("Renewal benefit cost per member-month\n")
new_rates |>
  mutate(cost = sprintf("%.2f", cost)) |>
  print()
cat(sprintf("Extra monthly cost of the same transfer at renewal: %.2f\n", new_mix_increase))
check(new_rate[["A"]], (180 * 1.10 * 68 + 9 * 1684) / 900)
check(new_rate[["B"]], (120 * 1.10 * 68 + 12 * 1684) / 300)
check(new_mix_increase, sum(trial_rows$new_cost) - sum(alternative$new_cost))
stopifnot(new_mix_increase > mix_increase)

# Attribute each monthly increase twice. The second change takes the interaction.
attribute <- function(rows) {
  priced <- rows |>
    left_join(select(terms, service, new_benefit), by = "service",
              relationship = "many-to-one")
  mixed <- sum(rows$mix_cost)
  fees_first <- sum(priced$mix_count * priced$new_benefit)
  extra_use <- sum((priced$new_count - priced$mix_count) * priced$new_benefit)
  check(fees_first + extra_use, sum(rows$new_cost))
  mix_effect <- mixed - sum(alternative$mix_cost)
  after_use <- sum(rows$use_cost)
  tribble(
    ~order,       ~mix,        ~use,              ~fees,
    "Use first",  mix_effect,  after_use - mixed, sum(rows$new_cost) - after_use,
    "Fees first", mix_effect,  extra_use,         fees_first - mixed
  ) |>
    mutate(
      largest = case_when(
        mix >= use & mix >= fees ~ "mix",
        use >= fees ~ "use",
        TRUE ~ "fees"
      )
    )
}

increases <- attribute(trial_rows)
cat("Monthly increases by attribution order\n")
increases |> as.data.frame() |> print(row.names = FALSE)
check(increases$fees, c(30.8 * 4 + 2.2 * 84, 28 * 4 + 2.2 * 84))
check(increases$use, c(2.8 * 64, 2.8 * 68))
check(4400 + increases$mix + increases$use + increases$fees, rep(5799.20, 2))
stopifnot(all(increases$largest == "mix"))
# Without a transfer, fees dominate both orders.
unchanged_mix <- attribute(alternative)
check(unchanged_mix$use[unchanged_mix$order == "Fees first"], 2.5 * 68)
stopifnot(all(unchanged_mix$largest == "fees"))

# Scale annual service counts directly, allowing an omitted group to have no members.
a <- sum(renewal$members[renewal$group == "A"])
b <- sum(renewal$members[renewal$group == "B"])
visits <- (180 * a / 75 + 120 * b / 25) * 1.10 / 12
admissions <- (9 * a / 75 + 12 * b / 25) / 12
old_month <- (300 * 64 + 21 * 1600) / 12
mix_month <- a * 28.80 + b * 89.60
use_month <- visits * 64 + admissions * 1600
fee_month <- visits * 68 + admissions * 1684
step_costs <- setNames(steps$cost, steps$step)
check(step_costs[["2024 monthly average"]], old_month)
check(step_costs[["Change mix"]], mix_month)
check(step_costs[["Change visit use"]], use_month)
check(step_costs[["Change fees"]], fee_month)
check(by_service$count[by_service$service == "visit"], visits)
check(by_service$count[by_service$service == "admission"], admissions)
check(quarter, 3 * (visits * 68 + admissions * 1684))

# Reprice the original mix separately. Check each quote by balancing cash.
check(sum(alternative$mix_cost), 4400)
check(sum(alternative$new_cost), (300 * 1.10 * 68 + 21 * 1684) / 12)
prices <- setNames(quotes$premium, quotes$scenario)
check((0.90 * prices["renewal"] - 6) * (a + b), fee_month)
check((0.90 * prices["original_mix"] - 6) * 100, 4817)
check(quotes$per_member[quotes$scenario == "renewal"], fee_month / (a + b))
check(quotes$per_member[quotes$scenario == "original_mix"], 48.17)

# Wrong shortcut: adding 10% of cost ignores the expense on the addition itself.
comparison <- quotes |>
  mutate(required = per_member + fixed,
         wrong_premium = required * (1 + proportional),
         retained = wrong_premium * (1 - proportional))
stopifnot(all(comparison$wrong_premium < comparison$premium),
          all(comparison$retained < comparison$required))
check(comparison$required - comparison$retained, comparison$required * proportional^2)
cat("Adding 10% of cost leaves both quotes short after the premium expense.\n")

# The group order is immaterial. A group with no members may be omitted.
reversed_groups <- trial_members |> arrange(desc(group))
check(quote_month(project(reversed_groups), reversed_groups)$monthly_claims, 5799.20)
changed <- tribble(~group, ~members, "B", 50, "A", 40)
check(quote_month(project(changed), changed)$monthly_claims, 40 * 31.80 + 50 * 97.28)
only_a <- tibble(group = "A", members = 90)
check(quote_month(project(only_a), only_a)$premium, 42)
only_b <- tibble(group = "B", members = 90)
zero_a <- tribble(~group, ~members, "A", 0, "B", 90)
for (membership in list(only_b, zero_a)) {
  b_quote <- quote_month(project(membership), membership)
  check(b_quote$monthly_claims, 90 * 97.28)
  check(b_quote$premium, (97.28 + 6) / 0.90)
  check(use_change, 76)  # The separate exercise still adds one visit in A.
}

expect_rejection <- function(membership, service_rates = rates) {
  result <- try(project(membership, service_rates), silent = TRUE)
  stopifnot(inherits(result, "try-error"))
}

expect_rejection(tribble(~group, ~members, "A", 90, "C", 10))
expect_rejection(tribble(~group, ~members, "A", 90, "A", 10))
expect_rejection(tribble(~group, ~members, "A", 90, "B", -10))
for (invalid in list(Inf, -Inf, NaN, NA_real_, TRUE, FALSE, "40")) {
  expect_rejection(mutate(only_b, members = invalid))
}
expect_rejection(mutate(zero_a, members = 0))
expect_rejection(mutate(zero_a, members = c(NA_real_, 90)))
expect_rejection(trial_members, filter(rates, group != "A" | service != "visit"))
cat("Reversed groups and A only checked. Invalid membership and missing rates rejected\n")

# Recount the same experience with one more visit and unchanged exposure.
experience <- tribble(
  ~population, ~visits, ~member_years,
  "own",             4,            20,
  "reference",     150,          1000
) |>
  mutate(before = visits / member_years, after = (visits + 1) / member_years,
         increase = after - before)
cat("Effect of one extra visit on visits per member-year\n")
experience |> as.data.frame() |> print(row.names = FALSE)
check(experience$before, blend(c(1, 0)))
check(experience$increase, c(1 / 20, 1 / 1000))
stopifnot(experience$increase[experience$population == "own"] >
            experience$increase[experience$population == "reference"])

check(blend(c(0, 0.25, 1)), c(0.15, 0.15 + (0.20 - 0.15) / 4, 0.20))
# The reference now includes telephone visits excluded from the subgroup.
rejected <- try(blend(0.25, comparable = FALSE), silent = TRUE)
stopifnot(inherits(rejected, "try-error"))
cat("Incompatible reference rejected\n")

# Rebuild the alternative from the original group counts and member share.
check(generous_benefit, 105 - (10 + 0.20 * 95))
check(design_change, (13.2 + 17.6) * (76 - 68))
check(use_change, 76)
check(trial$extra_visit[trial$group == "A"], 14.2)
check(trial$extra_visit[trial$group == "B"], 17.6)
check(design_change + use_change, 31.8 * 76 - 30.8 * 68)
check(sum(trial_rows$new_cost), 5799.20)
check(quote_month(trial_rows, trial_members)$per_member, 57.992)
check(3 * sum(trial_rows$new_cost), 17397.60)
