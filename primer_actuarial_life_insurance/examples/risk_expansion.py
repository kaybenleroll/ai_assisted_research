import pandas as pd

# Reprice fixed cash flows on the same flat annual-effective yield curve.
flows = pd.DataFrame({
    'kind': ['asset', 'liability'],
    'year': [1, 5],
    'payment': [8884.87, 10000.],
}).set_index('kind')
for rate in (0.03, 0.02):
    flows[f'pv_{rate:.2f}'] = flows["payment"] / (1 + rate) ** flows["year"]
print('Cash-flow repricing (£):\n', flows.round(2).to_string())
assert abs(flows.loc['liability', 'pv_0.03'] - 8626.09) < .02
asset_change = (
    flows.loc['asset', 'pv_0.02'] - flows.loc['asset', 'pv_0.03']
)
liability_change = (
    flows.loc['liability', 'pv_0.02']
    - flows.loc['liability', 'pv_0.03']
)
print("Asset increase, liability increase, funding gap (£):",
      asset_change, liability_change, liability_change - asset_change)
assert abs(liability_change - asset_change - 346.65) < .01

# Average the guarantee payoff across scenarios, not the underlying fund first.
floor = 100
scenarios = pd.DataFrame({'fund': [80., 120.], 'probability': [.5, .5]})
scenarios['payout'] = scenarios["fund"].clip(lower=floor)
expected_fund = (scenarios["fund"] * scenarios["probability"]).sum()
expected_payout = (scenarios["payout"] * scenarios["probability"]).sum()
payoff_at_average = max(expected_fund, floor)
missed_top_up = expected_payout - payoff_at_average
expected_top_up = expected_payout - expected_fund
print("Expected top-up (£):", expected_top_up)
print("Payoff at average fund and missed top-up (£):",
      payoff_at_average, missed_top_up)
print('Expected fund and guaranteed payout:', expected_fund, expected_payout)
wider = scenarios.copy()
wider["fund"] = [60, 140]
wider["payout"] = wider.fund.clip(lower=floor)
wider_average = sum(wider.fund * wider.probability)
wider_payout = sum(wider.payout * wider.probability)
print("Wider fund and payout averages:", wider_average, wider_payout)
# Expected deaths by underwriting class; no simulation is needed.
classes = pd.DataFrame({'applicants': [90, 10], 'mortality': [.01, .05]})
expected_deaths = (classes["applicants"] * classes["mortality"]).sum()
gross_claims = expected_deaths * 100000
cession = 0.4
retained_claims = gross_claims * (1 - cession)
expected_recovery = gross_claims * cession
uniform_claims = classes.applicants.sum() * 0.01 * 100000
revised = classes.copy()
revised.loc[revised.mortality == 0.05, "mortality"] = 0.10
revised_deaths = sum(revised.applicants * revised.mortality)
revised_claims = revised_deaths * 100000
revised_retained = revised_claims * (1 - cession)
print("Recovery, uniform claims and understatement (£):",
      expected_recovery, uniform_claims, gross_claims - uniform_claims)
print("Revised deaths, gross and retained claims:",
      revised_deaths, revised_claims, revised_retained)
print('Expected deaths, gross claims, retained claims:',
      expected_deaths, gross_claims, retained_claims)
# A simple reserve movement; all amounts are consistently in pounds.
opening_reserve = 100
premium = 20
interest = 3
claims = 5
expense = 4
closing_reserve = 110
surplus = opening_reserve + premium + interest - claims - expense - closing_reserve
higher_reserve = 115
revised_surplus = surplus - (higher_reserve - closing_reserve)
print("Residual with changed closing reserve:", revised_surplus)
embedded_value = 100 + 50 - 5
new_business_value = 12 - 2
print('Surplus, embedded value, new-business value:',
      surplus, embedded_value, new_business_value)
# A discrete loss distribution: use the first cumulative probability at 95%.
losses = pd.DataFrame({
    'loss': [0, 100, 400],
    'weight_percent': [80, 15, 5],
})
losses = losses.sort_values("loss")
losses["cumulative"] = losses.weight_percent.cumsum()
expected_loss = (losses['loss'] * losses['weight_percent']).sum() / 100
percentile = losses.loc[losses.cumulative >= 95, "loss"].min()
print("Losses and cumulative weights (%):")
print(losses.to_string(index=False))
unexpected_loss = percentile - expected_loss
resources = 80
print('Expected loss, 95th percentile, unexpected loss, margin:',
      expected_loss, percentile, unexpected_loss, resources - unexpected_loss)
# Resources and losses here are in £000. Only part of the resources is liquid.
liquid_resources = 20
available = expected_loss + resources
extreme_gap = losses.loss.max() - available
liquid = expected_loss + liquid_resources
liquidity_gap = percentile - liquid
lower_resources = 60
print("Total resources, extreme gap, liquid funds and liquidity gap:",
      available, extreme_gap, liquid, liquidity_gap)
print("Other resources and margin with lower resources:",
      resources - liquid_resources, lower_resources - unexpected_loss)
assert abs(expected_loss - 35) < 1e-9
assert percentile == 100 and abs(unexpected_loss - 65) < 1e-9
assert abs(resources - unexpected_loss - 15) < 1e-9

# Tax is hypothetical cash tax, not a rule for a particular jurisdiction.
pretax_cash = 100
cash_tax = 20
post_tax_cash = pretax_cash - cash_tax
print('Pre-tax cash, tax and post-tax cash:',
      pretax_cash, cash_tax, post_tax_cash)
assert post_tax_cash == 80

# Discount cash available after the insurer's tax payment.
discounted_post_tax = post_tax_cash / 1.05
discounted_higher_tax = (pretax_cash - 30) / 1.05
print("Higher-tax cash and value with tax omitted (£):",
      pretax_cash - 30, pretax_cash / 1.05)
print('Discounted post-tax cash:', discounted_post_tax,
      discounted_higher_tax)
assert abs(discounted_post_tax - 76.19047619) < 1e-8
assert abs(discounted_higher_tax - 66.66666667) < 1e-8

# Compare treaty recoveries on one covered claim, before reinsurance cost.
claim = 80_000
attachment = 50_000
per_risk_limit = 40_000
excess_recovery = min(max(claim - attachment, 0), per_risk_limit)
excess_retained = claim - excess_recovery
quota_recovery = claim * cession
quota_retained = claim - quota_recovery
print('Excess recovery and retained:', excess_recovery, excess_retained)
print('Quota recovery and retained:', quota_recovery, quota_retained)
larger_claim = 120000
larger_excess = larger_claim - attachment
larger_recovery = min(max(larger_excess, 0), per_risk_limit)
larger_retained = larger_claim - larger_recovery
print("Larger claim: excess, recovery and retained (£):",
      larger_excess, larger_recovery, larger_retained)

# Add stipulated, pre-tax deviations to the expected surplus.
expected_surplus = 25_000
investment_deviation = 10_000
expense_deviation = -4_000
claims_deviation = -2_000
actual_surplus = (expected_surplus + investment_deviation
                  + expense_deviation + claims_deviation)
print('Attributed actual surplus:', actual_surplus)
assert actual_surplus == 29_000

assert (excess_recovery, excess_retained) == (30_000, 50_000)
assert (quota_recovery, quota_retained) == (32_000, 48_000)
assert abs(expected_deaths - 1.4) < 1e-12
assert abs(retained_claims - 84000) < 1e-8
assert missed_top_up == 10
assert (surplus, embedded_value, new_business_value) == (4, 145, 10)
assert wider_average == 100 and wider_payout == 120
assert abs(revised_deaths - 1.9) < 1e-10 and revised_retained == 114000
assert (extreme_gap, liquidity_gap) == (285, 45)
assert lower_resources - unexpected_loss == -5
assert (larger_recovery, larger_retained) == (40000, 80000)
