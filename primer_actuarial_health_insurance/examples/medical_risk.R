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
) |>
  mutate(
    result = premium_income - percentage_expense - fixed_expense - benefits,
    change_from_expected = result - first(result)
  )
cat("Quarterly underwriting comparison, currency units\n")
quarter |>
  mutate(across(where(is.numeric), ~ round(.x, 2))) |>
  as.data.frame() |>
  print(row.names = FALSE)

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

# Recovery arrives before repayment when it is paid on 31 October.
recovery <- tibble(
  scenario = c("Full", "75 percent", "Delayed"),
  fraction_received = c(1, 0.75, 0)
) |>
  mutate(
    cash_received = recoverable * fraction_received,
    before_repayment = after_claim + cash_received,
    after_repayment = before_repayment - repayment,
    additional_cash_needed = pmax(-after_repayment, 0)
  )
cat(sprintf("Gross %.2f = ceded %.2f + retained %.2f\n", gross_claim, recoverable, retained))
cat(sprintf("1 October: opening cash %.2f; without draw %.2f\n", opening_cash, without_draw))
cat(sprintf("Draw %.2f; after claim %.2f\n", facility, after_claim))
cat(sprintf("31 October: principal and fee due %.2f\n", repayment))
print(as.data.frame(recovery), row.names = FALSE)
# sync:end medical-risk

# Independent checks reconcile each result from its underlying differences.
# Check a second eligible claim separately from the liquidity stress.
second_claim <- 5000
second_ceded <- second_claim * ceded_fraction

# Independently add the dated cash flows. A shortfall is measured before funding.
receipts <- c(4400, 3300, 0)
balances <- 7000 + 4000 - 11000 + receipts - 4000 - 40
stopifnot(
  abs(quarter$result[1]) < 1e-8,
  abs(quarter$change_from_expected[2] - (17397.60 - 18384)) < 1e-8,
  abs(quarter$change_from_expected[3] - (-986.40 - 90)) < 1e-8,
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
