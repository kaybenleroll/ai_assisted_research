import pandas as pd

# Expected cohort flows; all amounts are pounds.
policies = 1000.0
assets = 8_000_000.0
premium = 100_000 * 0.01 / 1.03 + 30
rows = []
for year in range(1, 11):
    gross_premium = policies * premium
    expense = policies * 20
    ceded_premium = 0.4 * gross_premium
    claims = policies * 0.01 * 100_000
    recovery = 0.4 * claims
    opening = assets
    assets = (
        (opening + gross_premium - expense - ceded_premium) * 1.03
        - claims + recovery
    )
    rows.append(
        (year, policies, opening, gross_premium, expense,
         ceded_premium, claims, recovery, assets)
    )
    policies *= 0.99

ledger = pd.DataFrame(
    rows,
    columns=[
        "year", "policies", "opening", "premium", "expense",
        "ceded_premium", "claims", "recovery", "closing",
    ],
)
print(ledger.round(2).to_string(index=False))
shortfall = ledger.loc[0, "recovery"] * 0.2
print(f"Year-one recovery shortfall: {shortfall:.2f}")
stressed_closing = ledger.loc[0, "closing"] - shortfall
print(f"Stressed year-one closing assets: {stressed_closing:.2f}")
assert abs(shortfall - 80_000) < 1e-8
assert abs(ledger.loc[0, "closing"] - 8_237_940) < 1e-8

# Separate liquidity illustration: assets and claims are due at year end.
ladder = pd.DataFrame({
    "year": [1, 2, 3],
    "asset_cash": [200_000, 200_000, 1_200_000],
    "claim_cash": [500_000, 500_000, 500_000],
})
ladder["net_cash"] = ladder.asset_cash - ladder.claim_cash
ladder["liquidity"] = 100_000 + ladder.net_cash.cumsum()
print(ladder.to_string(index=False))
assert ladder.loc[1, "liquidity"] == -500_000
assert ladder.loc[2, "liquidity"] == 200_000

# Alternative liquidity sleeve for the same cohort, with no interest or sales.
sleeve = pd.DataFrame(
    {
        "year": [1, 2],
        "opening_policies": [1000, 990],
        "asset_maturity": [20000, 10000],
    }
)
sleeve["net_start"] = sleeve["opening_policies"] * (0.6 * premium - 20)
sleeve["retained_claims"] = sleeve["opening_policies"] * 0.01 * 100000 * 0.6
sleeve["net_flow"] = (
    sleeve["net_start"] + sleeve["asset_maturity"]
    - sleeve["retained_claims"]
)
sleeve["cash_after_claims"] = 10000 + sleeve["net_flow"].cumsum()
print(sleeve.to_string(index=False))
assert abs(sleeve.loc[0, "cash_after_claims"] - 10524.27184466) < 1e-6
assert abs(sleeve.loc[1, "cash_after_claims"] - 1243.30097087) < 1e-6
