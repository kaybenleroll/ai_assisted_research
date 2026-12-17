# One explicitly reconciled synthetic 2024 underwriting and cash scenario.
library(dplyr)
library(tibble)

# Premium and claims are for the three-policy example, in pounds.
# Add the separate event as an explicitly new claim; do not add it twice.
# Assume £350 reported incurred is selected ultimate with no further development.
# The £300 late claim is an as-at estimate, not a report known at year end.
ledger <- tibble(
  component = c("original reported", "late-reported allowance", "new event"),
  gross_ultimate = c(350, 300, 1200),
  paid_by_year_end = c(100, 0, 1200),
  ceded_ultimate = c(0, 0, 500),
  ceded_paid = c(0, 0, 500)
) |>
  mutate(gross_unpaid = gross_ultimate - paid_by_year_end,
         net_ultimate = gross_ultimate - ceded_ultimate,
         net_unpaid = gross_unpaid - (ceded_ultimate - ceded_paid))
print(ledger)

# This simple retrospective indication assumes future costs match the
# adjusted past and allocates 30% of premium to expenses and margin.
exposure <- 2 + 182 / 366
net_cost <- sum(ledger$net_ultimate)
indicated_rate <- net_cost / exposure / 0.70
cat("Net cost and indicative rate:", net_cost, indicated_rate, "\n")
stopifnot(sum(ledger$gross_ultimate) == 1850, net_cost == 1350,
          sum(ledger$net_unpaid) == 550,
          abs(indicated_rate - (2470500 / 3199)) < 1e-10)

# On 1 May pay the event before its 1 July reinsurance recovery.
# Exclude all other flows and repay the £200 facility on recovery.
opening_cash <- 1000
draw <- 200
july_cash <- opening_cash + draw - 1200 + 500 - draw
short_cash <- opening_cash + draw - 1200 + 250 - draw
cat("Cash after repayment, full/short recovery:", july_cash, short_cash, "\n")
stopifnot(july_cash == 300, short_cash == 50)
