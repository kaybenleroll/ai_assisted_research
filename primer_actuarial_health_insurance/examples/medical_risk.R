# sync:begin medical-risk
library(dplyr)
library(tibble)

# Compare the forecast and completed quarter on the same exposure basis.
member_months <- 300
premium <- (57.992 + 6) / 0.90
premium_income <- premium * member_months
percentage_expense <- 0.10 * premium_income
fixed_expense <- 6 * member_months

quarter <- tibble(
  scenario = c("Expected", "Closed claims", "Higher fixed expense"),
  benefits = c(17397.60, 18384.00, 18384.00),
  fixed_expense = c(fixed_expense, fixed_expense, 6.30 * member_months)
)

compare_results <- function(rows) {
  # The forecast is identified by its label, regardless of display order.
  expected <- which(rows$scenario == "Expected")
  if (length(expected) != 1) stop("Supply exactly one Expected scenario")
  rows |>
    mutate(
      result = premium_income - percentage_expense - fixed_expense - benefits,
      change_from_expected = result - result[.env$expected]
    )
}

quarter <- compare_results(quarter)
cat("Quarterly underwriting comparison, currency units\n")
quarter |>
  mutate(across(where(is.numeric), ~ round(.x, 2))) |>
  as.data.frame() |>
  print(row.names = FALSE)

# Rebuild the forecast for a smaller quarter at the same price and mix.
smaller <- tibble(
  group = c("A", "B"), members = c(54, 36),
  visit_rate = c(0.20 * 1.10, 0.40 * 1.10), admission_rate = c(0.01, 0.04)
) |>
  mutate(
    member_months = 3 * members,
    visits = member_months * visit_rate,
    admissions = member_months * admission_rate
  )
cat("Smaller quarter: exposure and expected services by group\n")
print(as.data.frame(smaller), row.names = FALSE)

months <- sum(smaller$member_months)
income <- months * premium
cost <- 68 * sum(smaller$visits) + 1684 * sum(smaller$admissions)
cat(sprintf("Member-months: %d. Expected benefits: %.2f\n", months, cost))
cat(sprintf("Premium income: %.2f. Variable expense: %.2f\n", income, 0.10 * income))
cat(sprintf("Fixed expense: %.2f\n", 6 * months))

# A separate 1 October stress: the insurer pays the full covered claim first.
gross_claim <- 11000
opening_cash <- 7000
ceded_fraction <- 0.40
recoverable <- gross_claim * ceded_fraction
retained <- gross_claim - recoverable
without_draw <- opening_cash - gross_claim
facility <- max(0, -without_draw)
after_claim <- opening_cash + facility - gross_claim
fee <- facility * 0.01
repayment <- facility + fee

# The second claim tests the treaty terms. Keep it out of the October cash flows.
second_claim <- 5000
second_ceded <- second_claim * ceded_fraction
second_retained <- second_claim - second_ceded
cat(sprintf("Separate claim: %g = %g ceded + %g retained\n",
            second_claim, second_ceded, second_retained))

# Receipts precede repayment on 31 October. A negative balance is a funding gap.
repayment_position <- function(scenarios) {
  # Missing evidence is different from confirmation of a zero receipt.
  fractions <- scenarios[["fraction_received"]]
  if (!is.numeric(fractions) || anyNA(fractions) || !all(is.finite(fractions)))
    stop("Supply complete, finite numeric recovery fractions")
  if (!all(between(fractions, 0, 1)))
    stop("Use a recovery fraction between zero and one")
  scenarios |>
    mutate(
      cash_received = recoverable * fraction_received,
      before_repayment = after_claim + cash_received,
      after_repayment = before_repayment - repayment,
      additional_cash_needed = pmax(-after_repayment, 0)
    )
}

recovery <- tibble(
  scenario = c("Full", "Partial", "Delayed"),
  fraction_received = c(1, 0.75, 0)
) |>
  repayment_position()
cat(sprintf("Gross %.2f = ceded %.2f + retained %.2f\n", gross_claim, recoverable, retained))
cat(sprintf("1 October: opening cash %.2f; without draw %.2f\n", opening_cash, without_draw))
cat(sprintf("Draw %.2f; after claim %.2f\n", facility, after_claim))
cat(sprintf("31 October: principal and fee due %.2f\n", repayment))
print(as.data.frame(recovery), row.names = FALSE)

# Change only this fraction to try another settlement. Preserve the three cases.
trial_fraction <- 0.50
trial <- tibble(scenario = "Separate trial", fraction_received = trial_fraction) |>
  repayment_position()
print(as.data.frame(trial), row.names = FALSE)
# sync:end medical-risk

# Independent checks reconcile each result from its underlying differences.
half <- repayment_position(tibble(fraction_received = 0.50))
trial_gap <- max(0, 4040 - 4400 * trial_fraction)
stopifnot(
  second_ceded == 2000, second_retained == 3000,
  half$cash_received == 2200,
  half$after_repayment == 7000 + 4000 - 11000 + 2200 - 4040,
  half$additional_cash_needed == 1840,
  abs(trial$additional_cash_needed - trial_gap) < 1e-8
)

results <- setNames(quarter$result, quarter$scenario)
changes <- setNames(quarter$change_from_expected, quarter$scenario)
expenses <- setNames(quarter$fixed_expense, quarter$scenario)
extra_expense <- expenses[["Higher fixed expense"]] - expenses[["Closed claims"]]
cat(sprintf("Extra fixed expense during the quarter: %.2f\n", extra_expense))
stopifnot(
  abs(extra_expense - (6.30 - 6) * member_months) < 1e-8,
  abs(results[["Expected"]]) < 1e-8,
  abs(changes[["Closed claims"]] - (17397.60 - 18384)) < 1e-8,
  abs(changes[["Higher fixed expense"]] + 986.40 + extra_expense) < 1e-8
)

reordered <- quarter |> arrange(scenario) |> compare_results()
stopifnot(identical(reordered, arrange(quarter, scenario)))
forecast <- quarter |> filter(scenario == "Expected")
for (invalid in list(filter(quarter, scenario != "Expected"), bind_rows(quarter, forecast))) {
  failure <- try(compare_results(invalid), silent = TRUE)
  stopifnot(inherits(failure, "try-error"), grepl("exactly one Expected", failure))
}

# Retention is the contractual share after full recovery, before financing.
retained_share <- retained / gross_claim
cat(sprintf("Retained share of each eligible claim: %.0f%%\n", 100 * retained_share))
stopifnot(abs(retained_share - (1 - ceded_fraction)) < 1e-8,
          retained * second_claim == second_retained * gross_claim)

# Independently add the dated cash flows. A shortfall is measured before funding.
receipts <- c(4400, 3300, 0)
balances <- 7000 + 4000 - 11000 + receipts - 4000 - 40
stopifnot(
  gross_claim == recoverable + retained,
  recoverable == 4400, retained == 6600,
  second_ceded == 2000, second_claim - second_ceded == 3000,
  without_draw == 7000 - 11000,
  facility == 4000, after_claim == 7000 + 4000 - 11000,
  fee == 40, repayment == 4040,
  all(recovery$cash_received == receipts),
  all(recovery$before_repayment == 7000 + 4000 - 11000 + receipts),
  all(recovery$after_repayment == balances), all(balances == c(360, -740, -4040)),
  all(recovery$additional_cash_needed == c(0, 740, 4040))
)

# A quarter of 4,400 arrives before the principal and fee fall due.
quarter_receipt <- repayment_position(tibble(fraction_received = 0.25))
stopifnot(
  quarter_receipt$cash_received == 1100,
  quarter_receipt$additional_cash_needed == 2940
)

for (invalid in list(TRUE, FALSE, c(0.25, NA_real_), NaN, Inf, -Inf, -0.01, 1.01)) {
  failure <- try(repayment_position(tibble(fraction_received = invalid)), silent = TRUE)
  stopifnot(inherits(failure, "try-error"))
}

# Each quoted member contributes three months of cover.
quarter_exposure <- function(membership) {
  membership |> mutate(quoted_months = 3 * quoted_members)
}

quoted <- tibble(group = c("A", "B"), quoted_members = c(60, 40))
exposure <- quarter_exposure(quoted)
quoted_total <- sum(exposure$quoted_months)
cat(sprintf("Original quarter: %d member-months\n", quoted_total))
by_group <- setNames(exposure$quoted_months, exposure$group)
stopifnot(
  by_group[["A"]] == 180, by_group[["B"]] == 120,
  quoted_total == member_months, quoted_total == 180 + 120
)

# Five more members in B add fifteen months even when the groups are reversed.
changed <- quoted |>
  arrange(desc(group)) |>
  mutate(quoted_members = quoted_members + if_else(group == "B", 5, 0)) |>
  quarter_exposure()
changed_months <- setNames(changed$quoted_months, changed$group)
stopifnot(
  changed_months[["A"]] == 180, changed_months[["B"]] == 135,
  sum(changed_months) == quoted_total + 15
)

# Match each group's smaller exposure to its original three-month forecast.
reduction <- smaller |>
  full_join(exposure, by = "group", relationship = "one-to-one") |>
  transmute(group, fall = 1 - member_months / quoted_months)
cat("Fall in member-months from the original forecast by group\n")
print(mutate(reduction, fall = sprintf("%.1f%%", 100 * fall)))
stopifnot(
  nrow(reduction) == 2, all(abs(reduction$fall - 0.10) < 1e-8),
  all(abs(reduction$fall - (1 - cost / 17397.60)) < 1e-8)
)

# Both groups shrink by 10%, so the four expected totals should fall together.
visits <- sum(smaller$visits)
admissions <- sum(smaller$admissions)
cat(sprintf("Smaller quarter: %.2f expected visits and %.2f expected admissions\n",
            visits, admissions))
stopifnot(
  abs(visits - 0.90 * 92.4) < 1e-8, abs(admissions - 0.90 * 6.6) < 1e-8,
  months == 270,
  abs(cost - 0.90 * 17397.60) < 1e-8,
  abs(income - 19197.60) < 1e-8,
  abs(0.10 * income - 1919.76) < 1e-8,
  6 * months == 1620,
  abs(income - 0.10 * income - 6 * months - cost) < 1e-8
)
