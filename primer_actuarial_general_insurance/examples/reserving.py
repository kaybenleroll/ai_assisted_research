# sync:begin reserving-records
"""Dated synthetic claim histories, £000; excluded expenses and recoveries."""
# A valuation uses only reports, payments and estimates available by that date.

from datetime import date
from math import isclose as _isclose

import pandas as pd

def isclose(a, b):
    return _isclose(a, b, rel_tol=0, abs_tol=1e-8)

D = date.fromisoformat
# C1 represents 100 identical, separately reported claims.
# Each input row is one claim type; dates are occurrence and first report.
claims = pd.DataFrame([
    ("A1", 1, "2022-03-01", "2022-03-05"),
    ("A2", 1, "2022-05-01", "2022-05-05"),
    ("B1", 1, "2023-03-01", "2023-03-05"),
    ("B2", 1, "2023-05-01", "2023-05-05"),
    ("C1", 100, "2024-03-01", "2024-03-05"),
    ("C2", 1, "2024-12-20", "2025-01-10"),
], columns=["id", "n", "occurrence", "report"])
claims["occurrence"] = pd.to_datetime(claims["occurrence"])
claims["report"] = pd.to_datetime(claims["report"])

# Incremental payments per claim; amounts are £000.
payments = pd.DataFrame([
    ("A1", "2022-06-01", 300), ("A1", "2023-06-01", 80),
    ("A1", "2024-06-01", 80), ("A2", "2022-06-01", 100),
    ("A2", "2023-06-01", 20), ("A2", "2024-06-01", 20),
    ("B1", "2023-06-01", 200), ("B1", "2024-06-01", 80),
    ("B2", "2023-06-01", 100), ("B2", "2024-06-01", 20),
    ("C1", "2024-06-01", 4), ("C2", "2025-02-01", 10),
], columns=["id", "date", "amount"])
payments["date"] = pd.to_datetime(payments["date"])

# Each case estimate replaces the previous estimate; values are not incremental.
estimates = pd.DataFrame([
    ("A1", "2022-12-01", 80), ("A1", "2023-12-01", 40),
    ("A1", "2024-12-01", 0), ("A2", "2022-12-01", 20),
    ("A2", "2023-12-01", 10), ("A2", "2024-12-01", 0),
    ("B1", "2023-12-01", 80), ("B1", "2024-12-01", 30),
    ("B2", "2023-12-01", 20), ("B2", "2024-12-01", 10),
    ("C1", "2024-12-01", 1), ("C2", "2025-01-10", 30),
], columns=["id", "date", "amount"])
estimates["date"] = pd.to_datetime(estimates["date"])

assert claims["id"].is_unique and (claims["n"] > 0).all()
assert (claims["occurrence"] <= claims["report"]).all()

def validate_history(history):
    if not history["id"].isin(claims["id"]).all():
        raise ValueError('history references an unknown claim')
    checked = history.merge(claims[["id", "report"]], on="id", validate="many_to_one")
    assert not history.duplicated(["id", "date"]).any()
    assert (checked["amount"] >= 0).all() and (checked["date"] >= checked["report"]).all()

for history in (payments, estimates):
    validate_history(history)


def claim_rows(year, valuation):
    valuation = pd.Timestamp(valuation)
    # Select only claims occurring in this year and reported by the valuation date.
    selected = claims.loc[(claims["occurrence"].dt.year == year) &
                          (claims["report"] <= valuation)]

    # Sum payments recorded by the valuation date for each claim.
    paid = (payments.loc[payments["date"] <= valuation].groupby("id")["amount"]
            .sum().rename("paid"))

    # Retain the latest case estimate available at that same date.
    latest = (estimates.loc[estimates["date"] <= valuation].sort_values("date")
              .drop_duplicates("id", keep="last").set_index("id")["amount"]
              .rename("case"))

    # Combine the amounts with reported claims before applying claim counts.
    joined = selected.join(paid, on="id").join(latest, on="id")
    if joined["case"].isna().any():
        raise ValueError('missing case estimate at valuation')
    joined["paid"] = joined["paid"].fillna(0)
    return joined


def snapshot(year, valuation):
    joined = claim_rows(year, valuation)
    return {"count": joined["n"].sum(),
            "paid": (joined["n"] * joined["paid"]).sum(),
            "case": (joined["n"] * joined["case"]).sum()}

# sync:end reserving-records
# sync:begin reserving-triangle
cells = []
for year in (2022, 2023, 2024):
    for calendar in range(year, 2025):
        totals = snapshot(year, D(f'{calendar}-12-31'))
        cells.append({"year": year, "age": calendar - year + 1,
                      "paid": totals['paid'],
                      "incurred": totals['paid'] + totals['case']})
development = pd.DataFrame(cells).set_index(["year", "age"])

print("Observed development cells (£000):")
print(development)

def link(numerator, denominator):
    if denominator <= 0:
        raise ValueError('development denominator must be positive')
    return numerator / denominator


matched = development["incurred"].unstack("age").dropna(subset=[1, 2])
f12 = link(matched[2].sum(), matched[1].sum())
f23 = link(development.loc[(2022, 3), "incurred"], development.loc[(2022, 2), "incurred"])
cdf = f12 * f23  # tail after age 36 is stipulated to be 1
print("Selected factors:", f12, f23)
print("Cumulative factor:", cdf)

# Unpaid includes both case reserves and IBNR; it is not ultimate.
paid, incurred = development.loc[(2024, 1), ["paid", "incurred"]]
ultimate = incurred * cdf
ibnr = ultimate - incurred
unpaid = ultimate - paid

print('Chain-ladder ultimate, IBNR and unpaid (£000):', ultimate, ibnr, unpaid)

# Expand reported records before assigning the first 50 C1 claims to one event.
def allocation(day, factor):
    rows = claim_rows(2024, day)
    details = rows.loc[rows.index.repeat(rows.n)].copy()
    details["serial"] = details.groupby("id").cumcount() + 1
    event = (details.id == "C1") & (details.serial <= 50)
    details["group"] = event.map({True: "event", False: "ordinary"})
    amounts = details.groupby("group")[["paid", "case"]].sum()

    # Hold the selected event ultimate fixed and allocate the residual.
    total = (amounts.paid + amounts.case).sum() * factor
    amounts.loc["event", "ultimate"] = event_ultimate
    amounts.loc["ordinary", "ultimate"] = total - event_ultimate
    amounts["unpaid"] = amounts.ultimate - amounts.paid
    amounts["development"] = amounts.unpaid - amounts.case
    assert (amounts.unpaid >= 0).all()
    print(day, "gross allocation (£000):")
    print(amounts)
    return amounts


event_ultimate = 300
december = allocation("2024-12-31", cdf)
february = allocation("2025-02-01", 1.10)
development_drop = (december.loc["ordinary", "development"]
                    - february.loc["ordinary", "development"])
print("Reduction in ordinary development (£000):", development_drop)
print("December and February totals (£000):")
print(pd.DataFrame({"December": december.sum(), "February": february.sum()}).T)

# Fixed checks for the original records and the lookup guards.
assert isclose(development_drop, 46)
try:
    link(1, 0)
except ValueError:
    pass
else:
    raise AssertionError('zero development denominator accepted')
assert isclose(f12, 1.1) and isclose(f23, 12 / 11) and isclose(cdf, 1.2)
assert isclose(ultimate, 600) and isclose(ibnr, 100) and isclose(unpaid, 200)
assert isclose(unpaid, (incurred - paid) + ibnr)
assert development["paid"].tolist() == [400, 500, 600, 300, 400, 400]
assert development["incurred"].tolist() == [500, 550, 600, 400, 440, 500]
assert snapshot(2024, D('2024-12-31')) == {'count': 100, 'paid': 400, 'case': 100}
assert snapshot(2024, D('2025-02-01')) == {'count': 101, 'paid': 410, 'case': 130}
assert (2024, 2) not in development.index  # unobserved, not zero
unknown_claim = payments.iloc[[0]].copy()
unknown_claim.loc[:, "id"] = "unknown"
try:
    validate_history(unknown_claim)
except ValueError:
    pass
else:
    raise AssertionError('history with unknown claim accepted')
for split in (december, february):
    assert split.loc["event", ["paid", "case"]].tolist() == [200, 50]
    assert split.loc["event", "unpaid"] == 100
assert isclose(december.unpaid.sum(), unpaid)
assert isclose(february.loc["ordinary", "unpaid"], 84)
assert isclose(february.loc["ordinary", "development"], 4)
assert isclose(february.unpaid.sum(), 184)
# sync:end reserving-triangle
# sync:begin reserving-diagnostics
# Prior: 1,000 policy-years at 0.65 (£000) per policy-year.
prior = 1000 * .65
emerged = 1 / cdf
bf = incurred + prior * (1 - emerged)
print("Prior (£000), emerged proportion and remaining prior (£000):",
      prior, emerged, prior * (1 - emerged))

# Revised case adequacy: £50k higher incurred, paid unchanged.
changed = incurred + 50
chain_changed = changed * cdf
bf_changed = changed + prior * (1 - 1 / cdf)
# Selected alternative pattern is a sensitivity, not a measured correction.
alternative_cdf = 1.1
bf_alternative = changed + prior * (1 - 1 / alternative_cdf)

# Separate outstanding expenses and salvage, not included in loss estimate.
claim_specific, shared = 8, 12
expense = claim_specific + shared
salvage = 10
print("Claim-specific, shared and total expenses (£000):", claim_specific, shared, expense)
gross_with_expense = unpaid + expense
net_after_salvage = gross_with_expense - salvage

print("Revised paid, case and incurred (£000):", paid, changed - paid, changed)
print("Alternative BF unpaid (£000):", bf_alternative - paid)
print("BF ultimate and unpaid (£000):", bf, bf - paid)
print("Revised chain/BF and alternative BF ultimate (£000):",
      chain_changed, bf_changed, bf_alternative)
print("Gross with expenses, net of salvage (£000):",
      gross_with_expense, net_after_salvage)

# Fixed checks for the original assumptions.
assert isclose(emerged, 5/6) and changed == 550 and expense == 20
assert isclose(bf, 1825 / 3) and isclose(bf - paid, 625 / 3)
assert isclose(chain_changed, 660) and isclose(bf_changed, 1975 / 3)
assert isclose(bf_alternative, 6700 / 11) and isclose(bf_alternative - paid, 2300 / 11)
assert gross_with_expense == 220 and net_after_salvage == 210
# sync:end reserving-diagnostics
