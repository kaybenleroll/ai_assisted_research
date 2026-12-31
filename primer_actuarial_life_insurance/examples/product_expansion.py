import pandas as pd

# Fund expenses are already reflected in each unit price.
fund = pd.DataFrame({
    "stage": ["purchase", "later"],
    "assets": [1_050_000, 950_000],
    "accrued_expenses": [50_000, 50_000],
    "units_outstanding": [500_000, 500_000],
}).set_index("stage")

fund["unit_price"] = (
    (fund["assets"] - fund["accrued_expenses"])
    / fund["units_outstanding"]
)
purchase_price = fund.loc["purchase", "unit_price"]
later_price = fund.loc["later", "unit_price"]

# Entry and policy charges are separate from the fund expenses above.
premium, entry_charge, policy_charge = 1000, 50, 18
if not (0 <= entry_charge <= premium and purchase_price > 0 and later_price > 0):
    raise ValueError("Check purchase terms and fund prices")
purchase_units = (premium - entry_charge) / purchase_price
later_value = purchase_units * later_price
if not 0 <= policy_charge <= later_value:
    raise ValueError("Charge outside this example's fully funded terms")
remaining_units = max(0, purchase_units - policy_charge / later_price)
net_policy_value = remaining_units * later_price

# Roll forward this illustrative asset share, not an individual account.
balance = 1_000 + 200 - 40
investment_return = balance * 0.05
asset_share = balance + investment_return
guaranteed = 1_000 + 100
bonus = guaranteed * 0.02
vested_benefit = guaranteed + bonus
print("Investment return and compound bonus (£):", investment_return, bonus)
final_bonus = 78
maturity_payment = vested_benefit + final_bonus
smoothing_difference = maturity_payment - asset_share

print("Unit-linked fund and policy")
print(fund.to_string())
print(f"Units purchased: {purchase_units:.0f}")
print(f"Later value: £{later_value:.2f}")
print(f"Units after policy charge: {remaining_units:g}")
print(f"Value after policy charge: £{net_policy_value:.2f}")

print("\nWith-profits policy")
print(f"Asset share: £{asset_share:.2f}")
print(f"Vested maturity benefit: £{vested_benefit:.2f}")
print(f"Maturity payment: £{maturity_payment:.2f}")
print(f"Payment less asset share: £{smoothing_difference:.2f}")

# Check independently stated results from the worked example.
assert purchase_price == 2 and later_price == 1.8
assert purchase_units == 475 and later_value == 855
assert remaining_units == 465 and net_policy_value == 837
assert abs(asset_share - 1218) < 1e-9
assert abs(vested_benefit - 1122) < 1e-9
assert abs(maturity_payment - 1200) < 1e-9
assert abs(smoothing_difference + 18) < 1e-9
