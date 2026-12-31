import pandas as pd

# Synthetic conditional annual mortality, indexed by policy year.
rates = [
    0.005, 0.006, 0.007, 0.008, 0.009,
    0.010, 0.011, 0.012, 0.013, 0.014,
]
benefit = 100000
expense, allowance = 20, 10
issue_q = 0.01
v = 1 / 1.03
survival = 1.0
rows = []
for year, q in enumerate(rates, start=1):
    rows.append(
        (year, q, survival, survival * q, v ** (year - 1), v ** year)
    )
    survival *= 1 - q

# Assemble discounted benefits and premium contributions.
schedule = pd.DataFrame(
    rows,
    columns=[
        "year", "q", "survival", "death",
        "premium_discount", "claim_discount",
    ],
)
schedule["benefit_pv"] = benefit * schedule["death"] * schedule["claim_discount"]
schedule["premium_factor"] = schedule["survival"] * schedule["premium_discount"]

benefit_value = schedule["benefit_pv"].sum()
annuity_factor = schedule["premium_factor"].sum()
net = benefit_value / annuity_factor
premium = net + expense + allowance

# Keep the original premium in force; exclude the £10 allowance from outgo.
original_premium = benefit * issue_q * v + expense + allowance
reserve = 0.0
for q in reversed(schedule.loc[schedule.year > 5, "q"].tolist()):
    reserve = benefit * q * v + (1 - q) * v * reserve - original_premium + expense

baseline_reserve = 0.0
for _ in range(5):
    baseline_reserve = (
        benefit * issue_q * v + (1 - issue_q) * v * baseline_reserve
        - original_premium + expense
    )
print(f"baseline V5={baseline_reserve:.6f}")
print(f"original gross={original_premium:.6f}")

# Bound an unspecified post-year-ten whole-life death benefit by assuming
# it can be paid no earlier than year eleven, with non-negative interest.
tail_bound = benefit * survival * v ** 11
print(schedule.round(6).to_string(index=False))
print(f"benefit={benefit_value:.6f} factor={annuity_factor:.6f}")
print(f"net={net:.6f} gross={premium:.6f}")
print(f"fixed-premium V5={reserve:.6f} survival10={survival:.9f}")
print(f"tail_bound={tail_bound:.6f}")
print("Whole-life benefit EPV bounds (£):",
      benefit_value, benefit_value + tail_bound)
assert abs(schedule.set_index("year").loc[2, "death"] - 0.995 * 0.006) < 1e-12
assert 0 <= tail_bound <= benefit * v ** 11

# Benchmarks from an independent high-precision forward cash-flow sum.
assert abs(benefit_value - 7585.969901372861) < 1e-8
assert abs(annuity_factor - 8.508386798082586) < 1e-10
assert abs(net - 891.587333932962) < 1e-8
assert abs(reserve - 813.633900851941) < 1e-8
assert abs(survival - 0.908921839353909) < 1e-12
assert abs(tail_bound - 65662.44755145461) < 1e-8
