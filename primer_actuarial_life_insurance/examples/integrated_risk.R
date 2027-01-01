library(dplyr)

# £000, with policy and treaty flows at year end.
opening_cash <- 80
bond_book <- 20
ceded_share <- 0.4
stressed_claims <- 80
years <- tibble(
  year = 1:2,
  premium = c(120, 120),
  claims = c(40, 60),
  maintenance = c(20, 20),
  reserve_close = c(50, 0),
  capital_close = c(70, 0),
  treaty_premium = c(18, 26)
) |>
  mutate(
    policy_net = premium - claims - maintenance,
    target = reserve_close + capital_close,
    expected_recovery = ceded_share * claims,
    treaty_loading = treaty_premium - expected_recovery
  )
print(years, width = Inf)

# The unreinsured base releases assets above target each year.
base <- years |>
  arrange(year) |>
  mutate(
    opening = lag(target, default = opening_cash + bond_book),
    before_release = opening + policy_net,
    release = before_release - target
  ) |>
  select(year, opening, policy_net, before_release, target, release)
print(base)

# Value the fixed cash flows separately from the book balances.
valuation <- tibble(rate = c(0.03, 0.02)) |>
  rowwise() |>
  mutate(
    bond = bond_book / (1 + rate)^2,
    claims = sum(years$claims / (1 + rate)^years$year),
    net_outgo = -sum(years$policy_net / (1 + rate)^years$year)
  ) |>
  ungroup()
print(valuation)

# Suspend distributions. The delayed recovery cannot pay year-one claims.
first_year <- years |> filter(year == 1)
second_year <- years |> filter(year == 2)
year_one_cash <- opening_cash + first_year$premium - stressed_claims -
  first_year$maintenance - first_year$treaty_premium
receivable <- stressed_claims * ceded_share
cat("Delayed recovery (£000):", receivable, "\n")
eligible_backing <- year_one_cash + bond_book
nominal_assets <- eligible_backing + receivable
market_assets <- year_one_cash + (bond_book + receivable) / 1.03

# Only a deficit triggers funding. A surplus stays in the business.
injection <- max(first_year$target - eligible_backing, 0)
cat("Year-one cash before injection:", year_one_cash, "\n")
cat("Eligible backing and target:", eligible_backing, first_year$target, "\n")
cat("Nominal assets including receivable:", nominal_assets, "\n")
cat("Illustrative discounted assets:", round(market_assets, 2), "\n")
cat("Injection for management target:", injection, "\n")

# The bond matures at book amount. Count the delayed receipt exactly once.
cash_after_injection <- year_one_cash + injection
cat("Year-one cash after injection:", cash_after_injection, "\n")
without_receipt <- cash_after_injection + bond_book + second_year$policy_net -
  second_year$treaty_premium + second_year$expected_recovery
year_two_cash <- without_receipt + receivable
cat("Year-two cash with recovery:", year_two_cash, "\n")
cat("Year-two cash on default:", without_receipt, "\n")
cat("Year-one backing without treaty or distribution (£000):",
    opening_cash + bond_book + first_year$premium -
      stressed_claims - first_year$maintenance, "\n")
stopifnot(eligible_backing + injection >= first_year$target)
