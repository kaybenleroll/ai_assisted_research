import pandas as pd

# Cash grows at a factor between the two possible fund returns.
initial_fund = 100.0
up, down = 1.20, 0.80
growth = 1.05
assert 0 < down < growth < up
market_up = (growth - down) / (up - down)
physical_up = 0.55

# Each branch has a fund factor and two different weights.
branches = pd.DataFrame({
    "move": ["U", "D"],
    "factor": [up, down],
    "market": [market_up, 1 - market_up],
    "physical": [physical_up, 1 - physical_up],
})
paths = branches.merge(branches, how="cross", suffixes=("_1", "_2"))
paths["path"] = paths.move_1 + paths.move_2
paths["terminal_fund"] = initial_fund * paths.factor_1 * paths.factor_2
paths["market"] = paths.market_1 * paths.market_2
paths["physical"] = paths.physical_1 * paths.physical_2
paths = paths.set_index("path")[["terminal_fund", "market", "physical"]]


def hedge(fund, pay_up, pay_down):
    # Subtract the two payoff equations to eliminate the cash account.
    units = (pay_up - pay_down) / (fund * up - fund * down)
    cash = (pay_down - units * fund * down) / growth
    value = units * fund + cash

    # Both branches must be funded, including the cost of rebalancing.
    assert abs(units * fund * up + cash * growth - pay_up) < 1e-8
    assert abs(units * fund * down + cash * growth - pay_down) < 1e-8
    return {"units": units, "cash": cash, "value": value}


for floor in (100, 96):
    paths["top_up"] = (floor - paths.terminal_fund).clip(lower=0)
    payoff = paths.top_up
    after_up = hedge(initial_fund * up, payoff["UU"], payoff["UD"])
    after_down = hedge(initial_fund * down, payoff["DU"], payoff["DD"])
    issue = hedge(initial_fund, after_up["value"], after_down["value"])

    # Check replication against a separate weighted sum of terminal payoffs.
    market_maturity = sum(paths.market * payoff)
    physical_maturity = sum(paths.physical * payoff)
    market_value = market_maturity / growth**2
    physical_value = physical_maturity / growth**2
    assert abs(issue["value"] - market_value) < 1e-8

    positions = pd.DataFrame({"issue": issue, "U": after_up, "D": after_down})
    print(f"Floor £{floor}")
    print("Market and physical maturity expectations (£):",
          market_maturity, physical_maturity)
    print("Issue hedge after U and D (£):",
          issue["units"] * initial_fund * up + issue["cash"] * growth,
          issue["units"] * initial_fund * down + issue["cash"] * growth)
    print(paths.to_string())
    print(positions.T.to_string())
    print(f"Market value £{market_value:.4f}, "
          f"discounted physical expectation £{physical_value:.4f}")
