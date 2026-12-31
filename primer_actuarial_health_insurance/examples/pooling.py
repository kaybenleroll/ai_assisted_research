# sync:begin pooling
import pandas as pd

# Each person's marginal probability and benefit are unchanged.
probability = 0.10
benefit = 100
scenarios = pd.DataFrame(
    {
        "assumption": ["Independent claims", "Shared shock"],
        "both_claim": [probability**2, probability],
        "expected_total": [2 * probability * benefit] * 2,
        "maximum_total": [2 * benefit] * 2,
    }
)
print(scenarios.to_string(index=False))
# sync:end pooling

# The concentration comparison concerns the chance of paying both benefits.
joint = scenarios.set_index("assumption").both_claim
per_person = probability * benefit
multiple = joint["Shared shock"] / joint["Independent claims"]
print(f"Expected benefit per person: {per_person:.2f}")
print(f"Likelihood of paying both benefits under a shared shock: {multiple:g} times as high")
# Given one claim, the second is certain under a shared shock.
assert abs(multiple * probability - 1) < 1e-10
assert scenarios.expected_total.eq(2 * per_person).all()

# The expected cost also follows from each possible aggregate payment.
assert abs(2 * probability * (1 - probability) * benefit
           + probability**2 * 2 * benefit - 20) < 1e-10
assert probability * 2 * benefit == 20
assert abs(scenarios.both_claim.iloc[0] - 0.01) < 1e-10
assert scenarios.both_claim.iloc[1] == 0.10

assert scenarios.expected_total.tolist() == [20, 20]
assert scenarios.maximum_total.tolist() == [200, 200]
