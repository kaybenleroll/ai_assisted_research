import pandas as pd

# The same proportional share applies to gross premium and expected claims.
policies = 1000
issue_q = 0.01
benefit = 100000
interest = 0.03
annual_expense = 20
allowance = 10
premium = policies * (
    benefit * issue_q / (1 + interest) + annual_expense + allowance
)
claims = policies * issue_q * benefit
shares = pd.DataFrame({"share": [0.0, 0.4, 0.6, 1.0]})
shares["gross_premium"] = premium
shares["ceded_premium"] = premium * shares["share"]
shares["retained_premium"] = premium * (1 - shares["share"])
shares["gross_claim"] = claims
shares["ceded_claim"] = claims * shares["share"]
shares["retained_claim"] = claims * (1 - shares["share"])
print(shares.round(2).to_string(index=False))

# Compare the life-only and five-year-certain income schedules.
v = 1 / (1 + interest)
rows = []
for q in (issue_q, 0.005):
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

annuity_by_q = annuity.set_index("mortality")
by_share = shares.set_index("share")
# Compare permanent failure with a payment delay in the liquidity sleeve.
treaty_share = 0.4
treaty = by_share.loc[treaty_share]
recovery = treaty.ceded_claim
failure_share = 0.2
failed = failure_share * recovery
opening_cash = 10000
expenses = policies * annual_expense
asset_maturity = 20000
buffer = (
    opening_cash + treaty.retained_premium - expenses
    + asset_maturity - treaty.retained_claim
)
delay_gap = max(recovery - buffer, 0)
print(f"Failed recovery={failed:.2f}; delay funding gap={delay_gap:.2f}")
# First-year certain income and the stipulated year-two asset maturity.
annuity_cash = pd.DataFrame(
    {"year": [1, 2], "payment": [10000, 10000],
     "asset_receipt": [0, 10000]}
)
annuity_cash["net_cash"] = (
    annuity_cash["asset_receipt"] - annuity_cash["payment"]
)
first_year_gap = -annuity_cash.set_index("year").loc[1, "net_cash"]
print(f"Annuity first-year funding gap={first_year_gap:.2f}")
assert first_year_gap == 10000

assert failed == 80000
assert abs(delay_gap - 389475.728155) < 1e-6
# Check independently derived geometric sums and cession boundaries.
assert abs(annuity_by_q.loc[0.01, "plain"] - 80946.063307958) < 1e-8
assert abs(annuity_by_q.loc[0.01, "uplift"] - 1329.333671100) < 1e-8
assert abs(annuity_by_q.loc[0.005, "plain"] - 83092.375950334) < 1e-8
assert abs(annuity_by_q.loc[0.005, "uplift"] - 669.029214000) < 1e-6
assert by_share.loc[0.0, "ceded_claim"] == 0
assert by_share.loc[0.4, "ceded_claim"] == 400000
assert by_share.loc[1.0, "retained_claim"] == 0
