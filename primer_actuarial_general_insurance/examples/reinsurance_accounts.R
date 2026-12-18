# Synthetic reinsurance and insurance-result comparisons; amounts in £000.
library(dplyr)
library(tibble)

# Three claims belong to the same annual aggregate, each a separate occurrence.
# The occurrence layer has sufficient reinstatement, at zero added premium.
events <- tibble(event = c("A", "B", "C"), gross = c(100, 200, 300)) |>
  mutate(
    quota_share = gross * 0.25,
    occurrence_layer = pmin(pmax(gross - 100, 0), 50)
  )
annual_gross <- sum(events$gross)
stop_loss <- min(max(annual_gross - 300, 0), 200)
print(events)
cat("Annual aggregate stop-loss recovery:", stop_loss, "\n")
stopifnot(
  sum(events$quota_share) == 150, sum(events$occurrence_layer) == 100,
  stop_loss == 200
)

# Illustrative annual prices: quota premium less commission, and an
# occurrence layer using this single year as a stipulated expected recovery.
quota_net_premium <- 1000 * 0.25 * (1 - 0.20)
layer_premium <- sum(events$occurrence_layer) / (1 - 0.20)
cat("Reinsurer quota premium net of ceding commission:", quota_net_premium,
    "\n")
cat("Occurrence-layer indication:", layer_premium, "\n")
stopifnot(quota_net_premium == 200, layer_premium == 125)

# A separate comparable historical quarter supplies 400 / 350.
# The cedant reports a delayed quarter: the historical final/reported ratio
# is stipulated rather than estimated from a reliable sample.
inward <- tibble(
  quarter = c("Q1", "Q2"), reported = c(100, 200),
  selected_factor = c(1, 400 / 350), paid = c(100, 80)
) |>
  mutate(ultimate = reported * selected_factor, unpaid = ultimate - paid)
print(inward)
delayed_quarter <- inward |> filter(quarter == "Q2")
stopifnot(
  abs(delayed_quarter$ultimate - 1600 / 7) < 1e-10,
  abs(delayed_quarter$unpaid - 1040 / 7) < 1e-10
)

# Compare a loss-and-expense underwriting result with cash on the same book.
# Assume all premiums and expenses are paid in cash and no other cash flows.
accounts <- tibble(
  earned_premium = 1000, incurred_loss = 650,
  expenses = 250, claims_paid = 400
) |>
  mutate(
    underwriting_result = earned_premium - incurred_loss - expenses,
    cash_change = earned_premium - claims_paid - expenses
  )
print(accounts)
stopifnot(accounts$underwriting_result == 100, accounts$cash_change == 350)
