import pandas as pd

# All amounts are per policy, except probabilities and discount factors.
q = 0.01
p = 1 - q
i = 0.03
benefit = 100_000
expense = 20
allowance = 10
v = 1 / (1 + i)

table = pd.DataFrame({"year": range(1, 11)})
table["survival_start"] = p ** (table["year"] - 1)
table["death_probability"] = table["survival_start"] * q
table["discount"] = v ** table["year"]
table["benefit_pv"] = benefit * table["death_probability"] * table["discount"]
table["premium_pv"] = table["survival_start"] * v ** (table["year"] - 1)

benefit_value = table["benefit_pv"].sum()
premium_factor = table["premium_pv"].sum()
net = benefit_value / premium_factor
premium = net + expense + allowance

# Work backwards from the end of cover. Index t denotes V_t.
reserves = [0.0] * 11
for t in range(9, -1, -1):
    reserves[t] = benefit * q * v + p * reserves[t + 1] * v - premium + expense

table["reserve_before"] = reserves[:10]
table["reserve_next"] = reserves[1:]
left = (reserves[4] + premium - expense) * (1 + i)
right = benefit * q + p * reserves[5]

print(table.round(4).to_string(index=False))
print(
    f"B={benefit_value:.6f} a={premium_factor:.6f} "
    f"net={net:.6f} gross={premium:.6f}"
)
print(f"V0={reserves[0]:.6f} V4={reserves[4]:.6f} V5={reserves[5]:.6f}")
print(f"rollforward={left:.6f}={right:.6f}")
# Revalue the remaining five years at 2% mortality, keeping the premium.
stress_q = 0.02
stress_p = 1 - stress_q
stress_reserve = 0.0
for t in range(9, 4, -1):
    stress_reserve = (benefit * stress_q * v + stress_p * stress_reserve * v
                      - premium + expense)

# Accumulate matched-basis historical cash flows per surviving policy.
retrospective = 0.0
for t in range(4):
    retrospective = ((retrospective + premium - expense - allowance) * (1 + i)
                     - benefit * q) / p
matched_prospective = reserves[4] + allowance * sum((p * v) ** k for k in range(6))
stress_increase = stress_reserve - reserves[5]
matched_v5 = reserves[5] + allowance * sum((p * v) ** k for k in range(5))
print(f"V5 increase={stress_increase:.6f}; matched prospective V5={matched_v5:.6f}")
print(f"stress q={stress_q:.2%} fixed premium={premium:.6f} "
      f"V5={stress_reserve:.6f}")
print(
    f"matched retrospective V4={retrospective:.6f} "
    f"prospective V4={matched_prospective:.6f}"
)
# Diagnose the missing start-of-year premium in the time-four roll-forward.
omitted_left = (reserves[4] - expense) * (1 + i)
expected_right = benefit * q + p * reserves[5]
omitted_gap = expected_right - omitted_left
print(f"omitted premium: left={omitted_left:.6f} right={expected_right:.6f}")
print(f"gap={omitted_gap:.6f}")

# Competing exits: a lapse pays nothing and carries no future reserve.
lapse, surrender_payment = 0.02, 0
continuation = 1 - q - lapse
lapse_reserves = {10: 0.0}
for t in range(9, 3, -1):
    lapse_reserves[t] = (
        (benefit * q + lapse * surrender_payment
         + continuation * lapse_reserves[t + 1]) * v
        - premium + expense
    )
lapse_left = (lapse_reserves[4] + premium - expense) * (1 + i)
continuing_value = continuation * lapse_reserves[5]
lapse_right = benefit * q + lapse * surrender_payment + continuing_value
print("Competing exits: continuation, V4, V5, continuing value and lapse payment:",
      continuation, lapse_reserves[4], lapse_reserves[5],
      continuing_value, lapse * surrender_payment)
print("Competing-exit roll-forward (£):", lapse_left, lapse_right)
print("No-lapse survivor contribution (£):", p * reserves[5])
assert abs(lapse_left - lapse_right) < 1e-8
assert abs(lapse_reserves[4] + 51.911839) < 1e-6
assert abs(lapse_reserves[5] + 44.504323) < 1e-6

assert abs(left - right) < 1e-8
assert abs(net - benefit * q * v) < 1e-8
assert abs(reserves[0] + allowance * premium_factor) < 1e-8
assert abs(stress_reserve - 4360.023989915428) < 1e-8
assert abs(retrospective - matched_prospective) < 1e-8
# Independent Decimal forward-sum targets, rounded only at the end.
assert abs(omitted_left - (-76.701770346)) < 1e-7
assert abs(expected_right - 954.198229655) < 1e-7
assert abs(omitted_gap - 1030.9) < 1e-7
