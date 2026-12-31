# Synthetic reinsurance and insurance-result comparisons; amounts in £000.
library(dplyr)
library(tibble)

# Three claims belong to the same annual aggregate, each a separate occurrence.
# The occurrence layer has sufficient reinstatement, at zero added premium.
quota <- 0.25
events <- tibble(event = c("A", "B", "C"), gross = c(100, 200, 300)) |>
  mutate(
    quota_share = gross * quota,
    occurrence_layer = pmin(pmax(gross - 100, 0), 50)
  )
annual_gross <- sum(events$gross)
quota_total <- sum(events$quota_share)
occurrence_total <- sum(events$occurrence_layer)
cat("Annual gross, quota and occurrence totals (£000):", annual_gross, quota_total, occurrence_total, "\n")
stop_loss <- min(max(annual_gross - 300, 0), 200)
print(events)
cat("Annual aggregate stop-loss recovery:", stop_loss, "\n")
stopifnot(
  sum(events$quota_share) == 150, sum(events$occurrence_layer) == 100,
  stop_loss == 200
)

# Illustrative annual prices: quota premium less commission, and an
# occurrence layer using this single year as a stipulated expected recovery.
quota_premium <- 1000 * quota
commission <- quota_premium * .20
quota_net_premium <- quota_premium - commission
cat("Gross ceded premium and commission (£000):", quota_premium, commission, "\n")
layer_premium <- occurrence_total / (1 - 0.20)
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
    cash_change = earned_premium - claims_paid - expenses,
    cash_less_underwriting = cash_change - underwriting_result,
    incurred_unpaid = incurred_loss - claims_paid
  )
print(accounts, width = Inf)
stopifnot(accounts$cash_less_underwriting == accounts$incurred_unpaid)
stopifnot(accounts$underwriting_result == 100, accounts$cash_change == 350)
