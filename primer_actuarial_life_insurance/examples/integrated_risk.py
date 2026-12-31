import pandas as pd

# £000, with policy and treaty flows at year end.
opening_cash = 80
bond_book = 20
ceded_share = 0.4
stressed_claims = 80
years = pd.DataFrame({
    "year": [1, 2],
    "premium": [120.0, 120.0],
    "claims": [40.0, 60.0],
    "maintenance": [20.0, 20.0],
    "reserve_close": [50.0, 0.0],
    "capital_close": [70.0, 0.0],
    "treaty_premium": [18.0, 26.0],
}).set_index("year").sort_index()
years["policy_net"] = years.premium - years.claims - years.maintenance
years["target"] = years.reserve_close + years.capital_close
years["expected_recovery"] = ceded_share * years.claims
years["treaty_loading"] = years.treaty_premium - years.expected_recovery
print(years.to_string())

# The unreinsured base releases assets above target each year.
first = years.loc[1]
second = years.loc[2]
base = years[["policy_net", "target"]].copy()
base["opening"] = base.target.shift(fill_value=opening_cash + bond_book)
base["before_release"] = base.opening + base.policy_net
base["release"] = base.before_release - base.target
print("Unreinsured base (£000):")
print(base.to_string())

# Value the fixed cash flows separately from the book balances.
for rate in (0.03, 0.02):
    discount = (1 + rate) ** -years.index
    bond = bond_book / (1 + rate) ** 2
    claims = sum(years.claims * discount)
    net_outgo = -sum(years.policy_net * discount)
    print(f"Rate {rate:.0%}: bond {bond:.2f}, claims {claims:.2f}, "
          f"net outgo {net_outgo:.2f}")

# Suspend distributions. The delayed recovery cannot pay year-one claims.
year_one_cash = (
    opening_cash + first.premium - stressed_claims
    - first.maintenance - first.treaty_premium
)
receivable = stressed_claims * ceded_share
print("Delayed recovery (£000):", receivable)
eligible_backing = year_one_cash + bond_book
nominal_assets = eligible_backing + receivable
market_assets = year_one_cash + (bond_book + receivable) / 1.03

# Only a deficit triggers funding. A surplus stays in the business.
injection = max(first.target - eligible_backing, 0)
print("Year-one cash before injection:", year_one_cash)
print("Eligible backing and target:", eligible_backing, first.target)
print("Nominal assets including receivable:", nominal_assets)
print("Illustrative discounted assets:", round(market_assets, 2))
print("Injection for management target:", injection)

# The bond matures at book amount. Count the delayed receipt exactly once.
cash_after_injection = year_one_cash + injection
print("Year-one cash after injection:", cash_after_injection)
without_receipt = (
    cash_after_injection + bond_book + second.policy_net
    - second.treaty_premium + second.expected_recovery
)
year_two_cash = without_receipt + receivable
print("Year-two cash with recovery:", year_two_cash)
print("Year-two cash on default:", without_receipt)
print("Year-one backing without treaty or distribution (£000):",
      opening_cash + bond_book + first.premium
      - stressed_claims - first.maintenance)
assert eligible_backing + injection >= first.target
