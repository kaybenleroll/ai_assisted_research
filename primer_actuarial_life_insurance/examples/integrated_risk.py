import pandas as pd

# £000; all policy flows and treaty premiums occur at year end.
years = pd.DataFrame({
    "year": [1, 2],
    "premium": [120.0, 120.0],
    "claims": [40.0, 60.0],
    "maintenance": [20.0, 20.0],
    "reserve_close": [50.0, 0.0],
    "capital_close": [70.0, 0.0],
    "treaty_premium": [18.0, 26.0],
})
years["expected_recovery"] = 0.4 * years["claims"]
print(years.to_string(index=False))

# Gross asset and liability cash flows are valued separately from reserve.
for rate in (0.03, 0.02):
    bond = 20 / (1 + rate) ** 2
    claims = sum(years.claims / (1 + rate) ** years.year)
    net_policy = sum((years.claims + years.maintenance - years.premium)
                     / (1 + rate) ** years.year)
    print(f"Rate {rate:.0%}: bond {bond:.2f}, claims {claims:.2f}, net outgo {net_policy:.2f}")

# The management target accepts the bond at book value but excludes the
# delayed receivable. It is an eligible-backing test, not a liquidity test.
year_one_cash = 80 + 120 - 80 - 20 - 18
bond_book = 20
receivable = 32
eligible_backing = year_one_cash + bond_book
nominal_assets = eligible_backing + receivable
injection = 120 - eligible_backing

# An illustrative 3% market valuation discounts both year-two payments.
market_assets = year_one_cash + bond_book / 1.03 + receivable / 1.03
print("Cash:", year_one_cash)
print("Eligible backing before injection:", eligible_backing)
print("Nominal assets including receivable:", nominal_assets)
print("Illustrative discounted assets:", round(market_assets, 2))
print("Injection for management target:", injection)

# After injection, the bond matures and the full recovery arrives in year two.
year_two_cash = 120 + 120 - 60 - 20 - 26 + 24 + 32
print("Year-two cash before shareholder distribution:", year_two_cash)

assert eligible_backing == 102
assert nominal_assets == 134
assert injection == 18
assert year_two_cash == 190
assert 80 + 20 + 120 - 40 - 20 - 40 == 120
assert 120 + 120 - 60 - 20 == 160
