import pandas as pd

# The same proportional share applies to gross premium and expected claims.
premium = 1000 * (100000 * 0.01 / 1.03 + 30)
claims = 1000 * 0.01 * 100000
shares = pd.DataFrame({"share": [0.0, 0.4, 0.6, 1.0]})
shares["gross_premium"] = premium
shares["ceded_premium"] = premium * shares["share"]
shares["retained_premium"] = premium * (1 - shares["share"])
shares["gross_claim"] = claims
shares["ceded_claim"] = claims * shares["share"]
shares["retained_claim"] = claims * (1 - shares["share"])
print(shares.round(2).to_string(index=False))

# Compare the life-only and five-year-certain income schedules.
v = 1 / 1.03
rows = []
for q in (0.01, 0.005):
    p = 1 - q
    plain = sum(10000 * v**t * p**t for t in range(1, 11))
    guaranteed = sum(
        10000 * v**t * (1 if t <= 5 else p**t)
        for t in range(1, 11)
    )
    rows.append((q, plain, guaranteed, guaranteed - plain))

annuity = pd.DataFrame(
    rows, columns=["mortality", "plain", "guaranteed", "uplift"]
)
print(
    annuity.to_string(
        index=False,
        formatters={
            "mortality": "{:.3f}".format,
            "plain": "{:.2f}".format,
            "guaranteed": "{:.2f}".format,
            "uplift": "{:.2f}".format,
        },
    )
)

# Check independently derived geometric sums and cession boundaries.
assert abs(annuity.loc[0, "plain"] - 80946.063307958) < 1e-8
assert abs(annuity.loc[0, "uplift"] - 1329.333671100) < 1e-8
assert abs(annuity.loc[1, "plain"] - 83092.375950334) < 1e-8
assert abs(annuity.loc[1, "uplift"] - 669.029214000) < 1e-6
assert shares.loc[0, "ceded_claim"] == 0
assert shares.loc[1, "ceded_claim"] == 400000
assert shares.loc[3, "retained_claim"] == 0

# Compare permanent failure with a payment delay in the liquidity sleeve.
treaty = shares.set_index("share").loc[0.4]
recovery = treaty.ceded_claim
failed = 0.2 * recovery
opening_cash = 10000
expenses = 20000
asset_maturity = 20000
buffer = (
    opening_cash + treaty.retained_premium - expenses
    + asset_maturity - treaty.retained_claim
)
delay_gap = max(recovery - buffer, 0)
print(f"Failed recovery={failed:.2f}; delay funding gap={delay_gap:.2f}")
assert failed == 80000
assert abs(delay_gap - 389475.728155) < 1e-6
# First-year certain income and the stipulated year-two asset maturity.
annuity_cash = pd.DataFrame(
    {"year": [1, 2], "payment": [10000, 10000],
     "asset_receipt": [0, 10000]}
)
annuity_cash["net_cash"] = (
    annuity_cash["asset_receipt"] - annuity_cash["payment"]
)
first_year_gap = -annuity_cash.loc[0, "net_cash"]
print(f"Annuity first-year funding gap={first_year_gap:.2f}")
assert first_year_gap == 10000
