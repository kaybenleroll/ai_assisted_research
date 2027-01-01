import pandas as pd

# Two deaths and three lapses lose the maturity guarantee.
opening, deaths, lapses = 100, 2, 3
remaining = opening - deaths - lapses
scenarios = pd.DataFrame({
    "fund": [80.0, 120.0],
    "probability": [0.5, 0.5],
    "selected_remaining": [48, 47],
})
scenarios["top_up"] = (100 - scenarios.fund).clip(lower=0)
assert scenarios.selected_remaining.sum() == remaining

# Compare the same number of survivors under two retention patterns.
expected_top_up = sum(scenarios.probability * scenarios.top_up)
uniform_total = remaining * expected_top_up
selected_total = sum(scenarios.selected_remaining * scenarios.top_up)
per_opening = uniform_total / opening
print("Remaining, expected top-up per remaining and per opening policy:",
      remaining, expected_top_up, per_opening)
print(scenarios.to_string(index=False))
print("Uniform and selective totals (£):", uniform_total, selected_total)
print("Uniform present value per opening policy (£):",
      round(uniform_total / opening / 1.05, 4))
assert remaining == 95 and expected_top_up == 10
assert uniform_total == 950 and selected_total == 960
assert abs(per_opening / 1.05 - 190/21) < 1e-10
