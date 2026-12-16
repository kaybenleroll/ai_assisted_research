"""Dated aggregate snapshots, £000; excluded expenses and recoveries."""
from datetime import date
from math import isclose as _isclose

def isclose(a, b):
    return _isclose(a, b, rel_tol=0, abs_tol=1e-8)

D = date.fromisoformat
# (accident year, valuation, cumulative paid, outstanding case)
records = [(2022, '2022-12-31', 400, 100), (2022, '2023-12-31', 500, 50),
           (2022, '2024-12-31', 600, 0), (2023, '2023-12-31', 300, 100),
           (2023, '2024-12-31', 400, 40), (2024, '2024-12-31', 400, 100)]
triangle = {}
for year, valuation, paid, case in records:
    v = D(valuation)
    assert v.month == 12 and v.day == 31 and 2022 <= year <= v.year <= 2024
    assert paid >= 0 and case >= 0 and (year, v.year - year + 1) not in triangle
    triangle[year, v.year - year + 1] = (paid, paid + case)
assert triangle == {(2022, 1): (400, 500), (2022, 2): (500, 550),
                    (2022, 3): (600, 600), (2023, 1): (300, 400),
                    (2023, 2): (400, 440), (2024, 1): (400, 500)}
assert (2024, 2) not in triangle  # unobserved, not zero
f12 = (triangle[2022, 2][1] + triangle[2023, 2][1]) / (triangle[2022, 1][1] + triangle[2023, 1][1])
f23 = triangle[2022, 3][1] / triangle[2022, 2][1]
cdf = f12 * f23  # tail after age 36 is stipulated to be 1
assert isclose(f12, 1.1) and isclose(f23, 12 / 11) and isclose(cdf, 1.2)
paid, incurred = triangle[2024, 1]
ultimate = incurred * cdf
ibnr = ultimate - incurred
unpaid = ultimate - paid
assert isclose(ultimate, 600) and isclose(ibnr, 100) and isclose(unpaid, 200)
assert isclose(unpaid, (incurred - paid) + ibnr)
# Prior: 1,000 policy-years at 0.65 (£000) per policy-year.
prior = 1000 * .65
bf = incurred + prior * (1 - 1 / cdf)
assert isclose(bf, 1825 / 3) and isclose(bf - paid, 625 / 3)
# Revised case adequacy: £50k higher incurred, paid unchanged.
changed = incurred + 50
chain_changed = changed * cdf
bf_changed = changed + prior * (1 - 1 / cdf)
# Selected alternative pattern is a sensitivity, not a measured correction.
alternative_cdf = 1.1
bf_alternative = changed + prior * (1 - 1 / alternative_cdf)
assert isclose(chain_changed, 660) and isclose(bf_changed, 1975 / 3)
assert isclose(bf_alternative, 6700 / 11) and isclose(bf_alternative - paid, 2300 / 11)
# Separate outstanding expenses and salvage, not included in loss estimate.
expense, salvage = 20, 10
gross_with_expense = unpaid + expense
net_after_salvage = gross_with_expense - salvage
assert gross_with_expense == 220 and net_after_salvage == 210
print('factors, chain ultimate, IBNR, unpaid, BF ultimate:', f12, f23, ultimate, ibnr, unpaid, bf)
print('changed chain/BF, alternative BF:', chain_changed, bf_changed, bf_alternative)
print('gross with expenses, net of salvage:', gross_with_expense, net_after_salvage)
