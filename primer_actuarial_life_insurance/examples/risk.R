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
  assets <- (opening + gross_premium - expense - ceded_premium) * 1.03 -
    claims + recovery
  rows[[year]] <- tibble(
    year, policies, opening, premium = gross_premium, expense,
    ceded_premium, claims, recovery, closing = assets
  )
  policies <- policies * 0.99
}
ledger <- bind_rows(rows)
print(ledger, n = 10, width = Inf)
shortfall <- (ledger |> filter(year == 1) |> pull(recovery)) * 0.2
cat(sprintf("Year-one recovery shortfall: %.2f\n", shortfall))
stressed_closing <- (ledger |> filter(year == 1) |> pull(closing)) - shortfall
cat(sprintf("Stressed year-one closing assets: %.2f\n", stressed_closing))
stopifnot(abs(shortfall - 80000) < 1e-8)
stopifnot(abs((ledger |> filter(year == 1) |> pull(closing)) - 8237940) < 1e-8)

# Separate liquidity illustration: assets and claims are due at year end.
ladder <- tibble(
  year = 1:3,
  asset_cash = c(200000, 200000, 1200000),
  claim_cash = c(500000, 500000, 500000)
) |>
  mutate(
    net_cash = asset_cash - claim_cash,
    liquidity = 100000 + cumsum(net_cash)
  )
print(ladder, n = 3)
stopifnot((ladder |> filter(year == 2) |> pull(liquidity)) == -500000)
stopifnot((ladder |> filter(year == 3) |> pull(liquidity)) == 200000)

# Alternative liquidity sleeve for the same cohort, with no interest or sales.
sleeve <- tibble(
  year = 1:2,
  opening_policies = c(1000, 990),
  asset_maturity = c(20000, 10000)
) |>
  mutate(
    net_start = opening_policies * (0.6 * premium - 20),
    retained_claims = opening_policies * 0.01 * 100000 * 0.6,
    net_flow = net_start + asset_maturity - retained_claims,
    cash_after_claims = 10000 + cumsum(net_flow)
  )
print(sleeve, n = Inf)
year_one_cash <- sleeve |> filter(year == 1) |> pull(cash_after_claims)
stopifnot(abs(year_one_cash - 10524.27184466) < 1e-6)
year_two_cash <- sleeve |> filter(year == 2) |> pull(cash_after_claims)
stopifnot(abs(year_two_cash - 1243.30097087) < 1e-6)
