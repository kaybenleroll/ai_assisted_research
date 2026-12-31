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

# Check that both estimates reproduce the same observed cash.
implied_cash = completion.estimated_ultimate * completion.fraction_paid
assert len(implied_cash) == 2 and (implied_cash - paid).abs().lt(1e-8).all()
assert expected == 8 * 68 + 0.5 * 1684 == 1386
estimates = completion.set_index("scenario", verify_integrity=True).estimated_ultimate
assert estimates["historical"] == 1000 and round(estimates["delay"], 2) == 1454.55

assert member_months == 40
