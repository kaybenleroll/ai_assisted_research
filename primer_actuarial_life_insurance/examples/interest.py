import pandas as pd

# Keep the issue premium fixed while changing the valuation interest rate.
q = 0.01
benefit = 100000
expense, allowance = 20, 10
issue_rate = 0.03
premium = benefit * q / (1 + issue_rate) + expense + allowance
expected_claims = benefit * q
print(f"Issue premium per policy (£): {premium:.6f}")

rows = []
for interest in sorted({0.01, 0.02, issue_rate}):
    reserve = 0.0  # No further cash flows at time ten.
    for time in range(9, 3, -1):
        next_reserve = reserve
        # Discount the year-end claim and the reserve for continuing policies.
        continuation = (1 - q) * next_reserve
        future_outgo = (expected_claims + continuation) / (1 + interest)
        reserve = future_outgo - premium + expense
        rows.append((interest, time, reserve, next_reserve))

table = pd.DataFrame(rows, columns=["interest", "time", "reserve", "next_reserve"])
table = table.sort_values(["interest", "time"])
at_four = table.loc[table.time == 4].set_index("interest")
at_four["left"] = (at_four.reserve + premium - expense) * (1 + at_four.index)
at_four["right"] = expected_claims + (1 - q) * at_four.next_reserve
print(table.round(6).to_string(index=False))
print("Year-four roll-forward (£):")
print(at_four.round(6).to_string())

if 0.01 in at_four.index and issue_rate in at_four.index:
    reserve_increase = (
        at_four.loc[0.01, "reserve"] - at_four.loc[issue_rate, "reserve"]
    )
    print("V4 increase at 1% compared with issue rate (£):", reserve_increase)

# Compare only the original rates with their independent geometric sums.
assert (abs(at_four.left - at_four.right) < 1e-8).all()
targets = {
    0.01: (52.68245718, 44.33515760, 1043.891806),
    0.03: (-54.46773820, -46.26441449, 954.198230),
}
for rate, (v4, v5, rollforward) in targets.items():
    if rate in at_four.index:
        row = at_four.loc[rate]
        assert abs(row.reserve - v4) < 1e-5
        assert abs(row.next_reserve - v5) < 1e-5
        assert abs(row.left - rollforward) < 1e-5
