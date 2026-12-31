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


# Separate index-linked promise and fixed value of backing assets at maturity.
initial_index, floor, assets = 200, 1000, 1100
index_cases = pd.DataFrame({"index": [230, 180]})
index_cases["formula"] = floor * index_cases["index"] / initial_index
index_cases["payment"] = index_cases.formula.clip(lower=floor)
index_cases["gap"] = (index_cases.payment - assets).clip(lower=0)
print("Index-linked maturity (£):")
print(index_cases.to_string(index=False))

# Two paid-up bases for a certain payment in one year.
transfer_value, alteration_expense, surrender_quote = 940, 10, 900
guarantee, waived_premium = 1100, 100
available = transfer_value - alteration_expense
paid_up = available / v
surrender_difference = available - surrender_quote
alternative_value = guarantee * v - waived_premium
waived_and_fee = waived_premium + alteration_expense
alternative_paid_up = guarantee - waived_and_fee / v
print("Waived premium and alteration fee (£):", waived_and_fee)
print("Transfer basis: value now, paid-up benefit, excess over surrender (£):",
      available, paid_up, surrender_difference)
print("Guarantee basis: value before expenses, paid-up benefit (£):",
      alternative_value, alternative_paid_up)

# A different fund: the unit price already allows for accrued expenses.
fund_assets, accrued, outstanding = 2100000, 100000, 1000000
held, policy_charge = 300, 20
net_assets = fund_assets - accrued
unit_price = net_assets / outstanding
holding_value = held * unit_price
expense_per_unit = accrued / outstanding
print("Starting holding and accrued expense per unit (£):",
      holding_value, expense_per_unit)
cancelled = policy_charge / unit_price
remaining = held - cancelled
value = remaining * unit_price
double_charge = value - policy_charge
double_expense = value - held * expense_per_unit
print("Fund transfer: net assets, price, cancelled, remaining and value:",
      net_assets, unit_price, cancelled, remaining, value)
print("Double charge and double fund expense errors (£):",
      double_charge, double_expense)

by_index = index_cases.set_index("index")
assert by_index.loc[230, "payment"] == 1150 and by_index.loc[230, "gap"] == 50
assert by_index.loc[180, "formula"] == 900 and by_index.loc[180, "payment"] == 1000
assert abs(paid_up - 957.90) < 1e-8 and surrender_difference == 30
assert abs(alternative_paid_up - 986.70) < 1e-8
assert (remaining, value, double_charge, double_expense) == (290, 580, 560, 550)
