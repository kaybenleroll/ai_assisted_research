import pandas as pd

# Same synthetic death cover and survival basis as the main case.
q = 0.01
p = 1 - q
v = 1 / 1.03
benefit = 100000

# Discount death benefits by year; endowment also pays on survival to year ten.
years = pd.DataFrame({"year": range(1, 11)})
years["death_probability"] = p ** (years["year"] - 1) * q
years["death_pv"] = benefit * years["death_probability"] * v ** years["year"]
term = years["death_pv"].sum()
survival = p ** 10
maturity = benefit * survival * v ** 10
endowment = term + maturity

print(f"term death EPV={term:.6f}")
print(f"survival probability={survival:.9f} maturity EPV={maturity:.6f}")
print(f"endowment benefit EPV={endowment:.6f}")

# Independent constant-rate geometric sum and maturity identity.
term_check = benefit * q * v * (1 - (p * v) ** 10) / (1 - p * v)
assert abs(term - term_check) < 1e-8
assert abs(endowment - term - benefit * (p * v) ** 10) < 1e-8

# Illustrative unit-linked contract: charge deducted before unit purchase.
premium = 1000
charge = 50
initial_price = 2
ending_price = 1.8

if not (0 <= charge <= premium and initial_price > 0 and ending_price >= 0):
    raise ValueError("Check entry charge, premium and prices before purchase")
units = (premium - charge) / initial_price
ending_benefit = units * ending_price

print(f"units={units:.2f} ending benefit={ending_benefit:.2f}")

assert units == 475
assert abs(ending_benefit - 855) < 1e-8
