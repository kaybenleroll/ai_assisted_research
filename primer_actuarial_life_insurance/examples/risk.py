import pandas as pd

# Expected cohort flows; all amounts are pounds.
policies = 1000.0
assets = 8_000_000.0
benefit = 100_000
issue_q = 0.01
interest = 0.03
annual_expense, allowance = 20, 10
premium = benefit * issue_q / (1 + interest) + annual_expense + allowance
mortality = issue_q
cession = 0.4
failure_share = 0.2
assert 0 <= cession <= 1 and 0 <= failure_share <= 1
rows = []
for year in range(1, 11):
    gross_premium = policies * premium
    expense = policies * annual_expense
    ceded_premium = cession * gross_premium
    claims = policies * mortality * benefit
    recovery = cession * claims
    opening = assets
    start_balance = opening + gross_premium - expense - ceded_premium
    earned_interest = start_balance * interest
    assets = start_balance + earned_interest - claims + recovery
    rows.append(
        (year, policies, opening, gross_premium, expense,
         ceded_premium, earned_interest, claims, recovery, assets)
    )
    policies *= 1 - mortality

ledger = pd.DataFrame(
    rows,
    columns=[
        "year", "policies", "opening", "premium", "expense",
        "ceded_premium", "interest", "claims", "recovery", "closing",
    ],
)
print(ledger.round(2).to_string(index=False))
first = ledger.set_index("year").loc[1]
shortfall = first.recovery * failure_share
actual_recovery = first.recovery - shortfall
retained_cost = first.claims - actual_recovery
print(f"Year-one actual recovery: {actual_recovery:.2f}; retained cost: {retained_cost:.2f}")
print(f"Year-one recovery shortfall: {shortfall:.2f}")
stressed_closing = first.closing - shortfall
print(f"Stressed year-one closing assets: {stressed_closing:.2f}")
# Separate liquidity illustration: assets and claims are due at year end.
ladder = pd.DataFrame({
    "year": [1, 2, 3],
    "asset_cash": [200_000, 200_000, 1_200_000],
    "claim_cash": [500_000, 500_000, 500_000],
})
ladder["net_cash"] = ladder.asset_cash - ladder.claim_cash
ladder["liquidity"] = 100_000 + ladder.net_cash.cumsum()
print(ladder.to_string(index=False))
# Alternative liquidity sleeve for the same cohort, with no interest or sales.
maturities = pd.DataFrame({"year": [1, 2], "asset_maturity": [20000, 10000]})
sleeve = maturities.merge(ledger, on="year", validate="one_to_one")
sleeve = sleeve.sort_values("year")
sleeve["net_start"] = sleeve.premium - sleeve.ceded_premium - sleeve.expense
sleeve["retained_claims"] = sleeve.claims - sleeve.recovery
sleeve["net_flow"] = (
    sleeve["net_start"] + sleeve["asset_maturity"]
    - sleeve["retained_claims"]
)
sleeve["cash_after_claims"] = 10000 + sleeve["net_flow"].cumsum()
columns = ["year", "policies", "asset_maturity", "net_start", "retained_claims",
           "net_flow", "cash_after_claims"]
print(sleeve[columns].round(2).to_string(index=False))
cash = sleeve.set_index("year").cash_after_claims

# Fixed benchmarks for the original treaty, ladder and sleeve.
assert abs(shortfall - 80_000) < 1e-8
assert abs(first.closing - 8_237_940) < 1e-8
assert ladder.set_index("year").loc[2, "liquidity"] == -500_000
assert ladder.set_index("year").loc[3, "liquidity"] == 200_000
assert abs(cash.loc[1] - 10524.27184466) < 1e-6
assert abs(cash.loc[2] - 1243.30097087) < 1e-6
