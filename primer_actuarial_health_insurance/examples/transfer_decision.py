# sync:begin transfer-decision
import pandas as pd

# Expected counts and benefits are hypothetical, for one month.
member_months = 40
print(f"Covered exposure: {member_months} member-months")
services = pd.DataFrame({"service": ["visit", "admission"],
                         "expected_count": [8, 0.5], "benefit": [68, 1684]})
services["expected_cost"] = services.expected_count * services.benefit
expected = services.expected_cost.sum()
paid = 800
completion = pd.DataFrame({"scenario": ["historical", "delay"],
                           "fraction_paid": [0.80, 0.55]})
completion["estimated_ultimate"] = paid / completion.fraction_paid
completion["difference_from_expected"] = completion.estimated_ultimate - expected
print("Expected benefits by service")
print(services.to_string(index=False))
print("Alternative estimates from the same paid cash")
print(completion.to_string(index=False))
# sync:end transfer-decision

# Reconstruct the expected total and the delay scenario independently.
assert expected == 8 * 68 + 0.5 * 1684 == 1386
assert completion.estimated_ultimate.iloc[0] == 1000
assert abs(completion.estimated_ultimate.iloc[1] - (80000 / 55)) < 1e-8

assert member_months == 40
