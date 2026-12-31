library(dplyr)

# Fund expenses are already reflected in each unit price.
fund <- tibble(
  stage = c("purchase", "later"),
  assets = c(1050000, 950000),
  accrued_expenses = c(50000, 50000),
  units_outstanding = c(500000, 500000)
) |>
  mutate(unit_price = (assets - accrued_expenses) / units_outstanding)

purchase_price <- fund |> filter(stage == "purchase") |> pull(unit_price)
later_price <- fund |> filter(stage == "later") |> pull(unit_price)

# Entry and policy charges are separate from the fund expenses above.
premium <- 1000
entry_charge <- 50
policy_charge <- 18
stopifnot(entry_charge >= 0, entry_charge <= premium,
          purchase_price > 0, later_price > 0)
purchase_units <- (premium - entry_charge) / purchase_price
later_value <- purchase_units * later_price
stopifnot(policy_charge >= 0, policy_charge <= later_value)
remaining_units <- max(0, purchase_units - policy_charge / later_price)
net_policy_value <- remaining_units * later_price

# Roll forward this illustrative asset share, not an individual account.
balance <- 1000 + 200 - 40
investment_return <- balance * 0.05
asset_share <- balance + investment_return
guaranteed <- 1000 + 100
bonus <- guaranteed * 0.02
vested_benefit <- guaranteed + bonus
cat("Investment return and compound bonus (£):", investment_return, bonus, "\n")
final_bonus <- 78
maturity_payment <- vested_benefit + final_bonus
smoothing_difference <- maturity_payment - asset_share

cat("Unit-linked fund and policy\n")
print(fund)
cat(sprintf("Units purchased: %.0f\n", purchase_units))
cat(sprintf("Later value: £%.2f\n", later_value))
cat(sprintf("Units after policy charge: %g\n", remaining_units))
cat(sprintf("Value after policy charge: £%.2f\n", net_policy_value))

cat("\nWith-profits policy\n")
cat(sprintf("Asset share: £%.2f\n", asset_share))
cat(sprintf("Vested maturity benefit: £%.2f\n", vested_benefit))
cat(sprintf("Maturity payment: £%.2f\n", maturity_payment))
cat(sprintf("Payment less asset share: £%.2f\n", smoothing_difference))

# Check independently stated results from the worked example.
stopifnot(purchase_price == 2, later_price == 1.8)
stopifnot(purchase_units == 475, later_value == 855)
stopifnot(remaining_units == 465, net_policy_value == 837)
stopifnot(isTRUE(all.equal(asset_share, 1218)))
stopifnot(isTRUE(all.equal(vested_benefit, 1122)))
stopifnot(isTRUE(all.equal(maturity_payment, 1200)))
stopifnot(isTRUE(all.equal(smoothing_difference, -18)))
