# sync:begin pooling
import pandas as pd

# Each person has the same chance of claiming the same benefit.
probability = 0.10
benefit = 100

# For independent claims, multiply the two probabilities to get the chance
# of paying both benefits. With a shared shock, one event triggers both.
scenarios = pd.DataFrame(
    [
        ("Independent claims", probability**2),
        ("Shared shock", probability),
    ],
    columns=["assumption", "both_claim"],
)

# Dependence changes the chance of the maximum loss, but each person's
# expected benefit is unchanged. Add the two expectations in either case.
scenarios["expected_total"] = 2 * probability * benefit
scenarios["maximum_total"] = 2 * benefit

print(scenarios.to_string(index=False))
# sync:end pooling

# The concentration comparison concerns the chance of paying both benefits.
joint = scenarios.set_index("assumption", verify_integrity=True).both_claim
per_person = probability * benefit
multiple = joint["Shared shock"] / joint["Independent claims"]

print(f"Expected benefit per person: {per_person:.2f}")
print(f"Likelihood of paying both benefits under a shared shock: {multiple:g} times as high")

# Given one claim, the second is certain under a shared shock.
assert abs(multiple * probability - 1) < 1e-10
assert scenarios.expected_total.eq(2 * per_person).all()

# The expected cost also follows from each possible aggregate payment.
exactly_one = 2 * probability * (1 - probability)
independent_cost = exactly_one * benefit + probability**2 * 2 * benefit
assert abs(independent_cost - 20) < 1e-10
assert probability * 2 * benefit == 20
assert abs(joint["Independent claims"] - 0.01) < 1e-10
assert joint["Shared shock"] == 0.10

assert scenarios.expected_total.tolist() == [20, 20]
assert scenarios.maximum_total.tolist() == [200, 200]
