"""Dated synthetic claim histories, £000; excluded expenses and recoveries."""
from datetime import date
from math import isclose as _isclose

def isclose(a, b):
    return _isclose(a, b, rel_tol=0, abs_tol=1e-8)

D = date.fromisoformat
# A claim row with n=100 represents 100 identical, separately reported claims.
claims = [
    ('A1', 1, '2022-03-01', '2022-03-05',
     [('2022-06-01',300),('2023-06-01',80),('2024-06-01',80)],
     [('2022-12-01',80),('2023-12-01',40),('2024-12-01',0)]),
    ('A2', 1, '2022-05-01', '2022-05-05',
     [('2022-06-01',100),('2023-06-01',20),('2024-06-01',20)],
     [('2022-12-01',20),('2023-12-01',10),('2024-12-01',0)]),
    ('B1', 1, '2023-03-01', '2023-03-05',
     [('2023-06-01',200),('2024-06-01',80)],
     [('2023-12-01',80),('2024-12-01',30)]),
    ('B2', 1, '2023-05-01', '2023-05-05',
     [('2023-06-01',100),('2024-06-01',20)],
     [('2023-12-01',20),('2024-12-01',10)]),
    ('C1', 100, '2024-03-01', '2024-03-05', [('2024-06-01',4)], [('2024-12-01',1)]),
    ('C2', 1, '2024-12-20', '2025-01-10', [('2025-02-01',10)], [('2025-01-10',30)])]
assert len({c[0] for c in claims}) == len(claims)
for _, n, occ, report, payments, estimates in claims:
    assert n > 0 and D(occ) <= D(report)
    for history in (payments, estimates):
        dates = [D(t) for t, _ in history]
        assert dates == sorted(set(dates)) and all(t >= D(report) for t in dates)
        assert all(amount >= 0 for _, amount in history)
def snapshot(year, valuation):
    paid = case = count = 0
    for _, n, occ, report, payments, estimates in claims:
        if D(occ).year != year or D(report) > valuation:
            continue
        count += n
        paid += n * sum(x for t, x in payments if D(t) <= valuation)
        known = [x for t, x in estimates if D(t) <= valuation]
        if not known:
            raise ValueError('missing case estimate at valuation')
        case += n * known[-1]  # estimates replace, rather than add to, prior values
    return count, paid, case

triangle = {}
for year in (2022, 2023, 2024):
    for calendar in range(year, 2025):
        _, paid, case = snapshot(year, D(f'{calendar}-12-31'))
        triangle[year, calendar-year+1] = (paid, paid + case)
assert triangle == {(2022, 1): (400, 500), (2022, 2): (500, 550),
                    (2022, 3): (600, 600), (2023, 1): (300, 400),
                    (2023, 2): (400, 440), (2024, 1): (400, 500)}
assert snapshot(2024, D('2024-12-31')) == (100, 400, 100)
assert snapshot(2024, D('2025-02-01')) == (101, 410, 130)
assert (2024, 2) not in triangle  # unobserved, not zero
def link(numerator, denominator):
    if denominator <= 0:
        raise ValueError('development denominator must be positive')
    return numerator / denominator
try:
    link(1, 0)
except ValueError:
    pass
else:
    raise AssertionError('zero development denominator accepted')
f12 = link(triangle[2022, 2][1] + triangle[2023, 2][1],
           triangle[2022, 1][1] + triangle[2023, 1][1])
f23 = link(triangle[2022, 3][1], triangle[2022, 2][1])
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
