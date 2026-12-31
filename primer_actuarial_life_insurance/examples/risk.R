library(dplyr)

# Expected cohort flows; all amounts are pounds.
policies <- 1000
assets <- 8000000
benefit <- 100000
issue_q <- 0.01
interest <- 0.03
annual_expense <- 20
allowance <- 10
premium <- benefit * issue_q / (1 + interest) + annual_expense + allowance
mortality <- issue_q
cession <- 0.4
failure_share <- 0.2
stopifnot(cession >= 0, cession <= 1, failure_share >= 0, failure_share <= 1)
rows <- vector("list", 10)
for (year in 1:10) {
  gross_premium <- policies * premium
  expense <- policies * annual_expense
  ceded_premium <- cession * gross_premium
  claims <- policies * mortality * benefit
  recovery <- cession * claims
  opening <- assets
  start_balance <- opening + gross_premium - expense - ceded_premium
  earned_interest <- start_balance * interest
  assets <- start_balance + earned_interest - claims + recovery
  rows[[year]] <- tibble(
    year, policies, opening, premium = gross_premium, expense,
    ceded_premium, interest = earned_interest, claims, recovery, closing = assets
  )
  policies <- policies * (1 - mortality)
}
ledger <- bind_rows(rows)
print(as.data.frame(ledger), digits = 12)
first <- ledger |> filter(year == 1)
shortfall <- first$recovery * failure_share
actual_recovery <- first$recovery - shortfall
retained_cost <- first$claims - actual_recovery
cat(sprintf("Year-one actual recovery: %.2f; retained cost: %.2f\n",
            actual_recovery, retained_cost))
cat(sprintf("Year-one recovery shortfall: %.2f\n", shortfall))
stressed_closing <- first$closing - shortfall
cat(sprintf("Stressed year-one closing assets: %.2f\n", stressed_closing))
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
# Alternative liquidity sleeve for the same cohort, with no interest or sales.
maturities <- tibble(year = 1:2, asset_maturity = c(20000, 10000))
sleeve <- maturities |>
  inner_join(ledger, by = "year", relationship = "one-to-one") |>
  arrange(year) |>
  mutate(
    net_start = premium - ceded_premium - expense,
    retained_claims = claims - recovery,
    net_flow = net_start + asset_maturity - retained_claims,
    cash_after_claims = 10000 + cumsum(net_flow)
  )
print(sleeve |>
        select(year, policies, asset_maturity, net_start, retained_claims,
               net_flow, cash_after_claims) |> as.data.frame(), digits = 10)

# Fixed benchmarks for the original treaty, ladder and sleeve.
stopifnot(abs(shortfall - 80000) < 1e-8)
stopifnot(abs(first$closing - 8237940) < 1e-8)
stopifnot((ladder |> filter(year == 2) |> pull(liquidity)) == -500000)
stopifnot((ladder |> filter(year == 3) |> pull(liquidity)) == 200000)
year_one_cash <- sleeve |> filter(year == 1) |> pull(cash_after_claims)
stopifnot(abs(year_one_cash - 10524.27184466) < 1e-6)
year_two_cash <- sleeve |> filter(year == 2) |> pull(cash_after_claims)
stopifnot(abs(year_two_cash - 1243.30097087) < 1e-6)
