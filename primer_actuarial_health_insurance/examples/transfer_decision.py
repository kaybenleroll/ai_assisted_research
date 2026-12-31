# sync:begin transfer-decision
import pandas as pd

# These are expected service counts for the whole group in one month.
# The half admission is an average over possible outcomes.
member_months = 40
services = pd.DataFrame(
    [("visit", 8, 68), ("admission", 0.5, 1684)],
    columns=["service", "expected_count", "benefit"],
)
services["expected_cost"] = services.expected_count * services.benefit
expected = services.expected_cost.sum()

print(f"Covered exposure: {member_months} member-months")
print(f"Expected benefits by service (monthly total: {expected:,.2f})")
print(services.to_string(index=False))

# At month end the cash is known. A slower settlement assumption makes
# the same cash a smaller fraction of the final bill.
paid = 800
completion = pd.DataFrame(
    [("historical", 0.80), ("delay", 0.55)],
    columns=["scenario", "fraction_paid"],
)
completion["estimated_ultimate"] = paid / completion.fraction_paid
completion["difference_from_expected"] = completion.estimated_ultimate - expected

# A positive difference means a cost above forecast. The sign reverses
# under delay, so check the payment pattern before cutting the price.
print(f"Alternative estimates from the same paid cash: {paid:,.2f}")
print(completion.to_string(index=False))
# sync:end transfer-decision

# Check that both estimates reproduce the same observed cash.
implied_cash = completion.estimated_ultimate * completion.fraction_paid
assert len(implied_cash) == 2 and (implied_cash - paid).abs().lt(1e-8).all()
assert expected == 8 * 68 + 0.5 * 1684 == 1386

# The pricing decision depends on which side of the forecast each estimate lies.
estimates = completion.set_index("scenario", verify_integrity=True).estimated_ultimate
assert estimates["historical"] == 1000 and round(estimates["delay"], 2) == 1454.55

differences = completion.set_index("scenario").difference_from_expected
assert differences["historical"] < 0 < differences["delay"]
assert member_months == 40
