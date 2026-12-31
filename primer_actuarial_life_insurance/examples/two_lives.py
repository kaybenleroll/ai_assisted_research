import pandas as pd

# Each successive payment grows by 3% and requires at least one survivor.
annuity = pd.DataFrame({"year": [1, 2]})
annuity["payment"] = 1000 * 1.03 ** (annuity.year - 1)
annuity["survival_a"] = 0.9 ** annuity.year
annuity["survival_b"] = 0.8 ** annuity.year

# Independence lets us multiply the probabilities of both having died.
annuity["either_alive"] = 1 - (1 - annuity.survival_a) * (1 - annuity.survival_b)
annuity["expected_payment"] = annuity.payment * annuity.either_alive
annuity["present_value"] = annuity.expected_payment / 1.05 ** annuity.year
print(annuity.to_string(index=False))
print(f"Income value £{annuity.present_value.sum():.2f}")
assert abs(annuity.present_value.sum() - (980 / 1.05 + 959.548 / 1.05**2)) < 1e-8
