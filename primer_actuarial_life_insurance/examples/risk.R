library(dplyr)

# Expected cohort flows; all amounts are pounds.
policies <- 1000
assets <- 8000000
premium <- 100000 * 0.01 / 1.03 + 30
rows <- vector("list", 10)
for (year in 1:10) {
  gross_premium <- policies * premium
  expense <- policies * 20
  ceded_premium <- 0.4 * gross_premium
  claims <- policies * 0.01 * 100000
  recovery <- 0.4 * claims
  opening <- assets
  assets <- (opening + gross_premium - expense - ceded_premium) * 1.03 - claims + recovery
  rows[[year]] <- tibble(year, policies, opening, premium = gross_premium,
                         expense, ceded_premium, claims, recovery, closing = assets)
  policies <- policies * 0.99
}
ledger <- bind_rows(rows)
print(ledger, n = 10, width = Inf)
shortfall <- ledger$recovery[1] * 0.2
cat(sprintf("Year-one recovery shortfall: %.2f\n", shortfall))
cat(sprintf("Stressed year-one closing assets: %.2f\n", ledger$closing[1] - shortfall))
stopifnot(abs(shortfall - 80000) < 1e-8)
stopifnot(abs(ledger$closing[1] - 8237940) < 1e-8)

# Separate liquidity illustration: assets and claims are due at year end.
ladder <- tibble(
  year = 1:3,
  asset_cash = c(200000, 200000, 1200000),
  claim_cash = c(500000, 500000, 500000)
) |>
  mutate(net_cash = asset_cash - claim_cash,
         liquidity = 100000 + cumsum(net_cash))
print(ladder, n = 3)
stopifnot(ladder$liquidity[2] == -500000)
stopifnot(ladder$liquidity[3] == 200000)
