library(dplyr)

# £000; all policy flows and treaty premiums occur at year end.
years <- tibble(
  year = c(1, 2),
  premium = c(120, 120),
  claims = c(40, 60),
  maintenance = c(20, 20),
  reserve_close = c(50, 0),
  capital_close = c(70, 0),
  treaty_premium = c(18, 26)
) |>
  mutate(expected_recovery = 0.4 * claims)
print(years)

# Gross asset and liability cash flows are valued separately from reserve.
valuation <- tibble(rate = c(0.03, 0.02)) |>
  rowwise() |>
  mutate(
    bond = 20 / (1 + rate)^2,
    claims = sum(years$claims / (1 + rate)^years$year),
    net_outgo = sum((years$claims + years$maintenance - years$premium) /
      (1 + rate)^years$year)
  ) |>
  ungroup()
print(valuation)

# The management target accepts the bond at book value but excludes the
# delayed receivable. It is an eligible-backing test, not a liquidity test.
year_one_cash <- 80 + 120 - 80 - 20 - 18
bond_book <- 20
receivable <- 32
eligible_backing <- year_one_cash + bond_book
nominal_assets <- eligible_backing + receivable
injection <- 120 - eligible_backing

# An illustrative 3% market valuation discounts both year-two payments.
market_assets <- year_one_cash + bond_book / 1.03 + receivable / 1.03
print(paste("Cash:", year_one_cash))
print(paste("Eligible backing before injection:", eligible_backing))
print(paste("Nominal assets including receivable:", nominal_assets))
print(paste("Illustrative discounted assets:", round(market_assets, 2)))
print(paste("Injection for management target:", injection))

# After injection, the bond matures and the full recovery arrives in year two.
year_two_cash <- 120 + 120 - 60 - 20 - 26 + 24 + 32
print(paste("Year-two cash before shareholder distribution:", year_two_cash))

stopifnot(eligible_backing == 102, nominal_assets == 134)
stopifnot(injection == 18, year_two_cash == 190)
stopifnot(80 + 20 + 120 - 40 - 20 - 40 == 120)
stopifnot(120 + 120 - 60 - 20 == 160)
