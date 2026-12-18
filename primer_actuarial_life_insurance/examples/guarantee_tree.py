import pandas as pd


# A 5% risk-free return lies between the fund's down and up factors.
up_factor = 1.20
down_factor = 0.80
risk_free_factor = 1.05
market_up = (risk_free_factor - down_factor) / (up_factor - down_factor)
physical_up = 0.55

paths = pd.DataFrame({
    "path": ["UU", "UD", "DU", "DD"],
    "terminal_fund": [144.0, 96.0, 96.0, 64.0],
    "market_probability": [
        market_up**2, market_up * (1 - market_up),
        (1 - market_up) * market_up, (1 - market_up)**2,
    ],
    "physical_probability": [
        physical_up**2, physical_up * (1 - physical_up),
        (1 - physical_up) * physical_up, (1 - physical_up)**2,
    ],
})
paths["top_up"] = (100 - paths["terminal_fund"]).clip(lower=0)
print(paths.to_string(index=False))

market_value = (
    (paths["market_probability"] * paths["top_up"]).sum()
    / risk_free_factor**2
)
physical_value = (
    (paths["physical_probability"] * paths["top_up"]).sum()
    / risk_free_factor**2
)
print("Hedge value:", market_value)
print("Discounted physical expectation:", physical_value)

# First value each year-one node, then replicate those two values at issue.
up_value = (1 - market_up) * 4 / risk_free_factor
down_value = (market_up * 4 + (1 - market_up) * 36) / risk_free_factor
initial_units = (up_value - down_value) / (120 - 80)
initial_cash = (down_value - initial_units * 80) / risk_free_factor
print("Initial fund units and cash:", initial_units, initial_cash)

# Verify the initial portfolio funds each rebalanced node.
assert abs(
    initial_units * 120 + initial_cash * risk_free_factor - up_value
) < 1e-10
assert abs(
    initial_units * 80 + initial_cash * risk_free_factor - down_value
) < 1e-10

# Rebalance at each node and check both possible terminal payments.
up_units = -1 / 12
up_cash = up_value - up_units * 120
down_units = -1.0
down_cash = down_value - down_units * 80
print("Up-node units and cash:", up_units, up_cash)
print("Down-node units and cash:", down_units, down_cash)
for actual, expected in [
    (up_units * 144 + up_cash * risk_free_factor, 0),
    (up_units * 96 + up_cash * risk_free_factor, 4),
    (down_units * 96 + down_cash * risk_free_factor, 4),
    (down_units * 64 + down_cash * risk_free_factor, 36),
]:
    assert abs(actual - expected) < 1e-10

transfer_top_up = (96 - paths["terminal_fund"]).clip(lower=0)
transfer_value = (
    (paths["market_probability"] * transfer_top_up).sum()
    / risk_free_factor**2
)
print("Hedge value with £96 floor:", transfer_value)
assert abs(transfer_value - 4.081632653061225) < 1e-10
assert abs(market_value - 6.292517006802721) < 1e-10
assert abs(initial_units * 100 + initial_cash - market_value) < 1e-10
assert abs(physical_value - 8.40816326530612) < 1e-10
