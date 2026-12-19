"""Compare inventory policies on held-out synthetic daily demand.

Run from this directory: python inventory.py
Requires pandas and matplotlib. Writes inventory_comparison.png.
"""

import math

import matplotlib.pyplot as plt
import pandas as pd


# The first 56 days set the policy; the last 56 days test it.
demand = pd.read_csv("daily_demand.csv")
training = demand.iloc[:56]
test = demand.iloc[56:]
lead_days = 4
mean_demand = training["demand_units"].mean()
sd_demand = training["demand_units"].std(ddof=1)

# Normal approximation: independent daily demand and fixed lead time.
reorder_point = math.ceil(mean_demand * lead_days + 1.65 * sd_demand * math.sqrt(lead_days))
# A weekly order is an illustrative operating choice, not an EOQ.
order_quantity = math.ceil(mean_demand * 7)


def simulate(label, threshold, quantity, days=4, spike=False):
    """Receive orders, fulfil demand, then order using stock position."""
    stock = 140
    arrivals = {}
    rows = []

    for day, units in test[["day", "demand_units"]].itertuples(index=False, name=None):
        stock += arrivals.pop(day, 0)
        if spike and day == 80:
            units += 40
        filled = min(max(stock, 0), units)
        stock -= units  # Negative stock is a backorder, not a lost sale.
        pipeline = sum(arrivals.values())
        position = stock + pipeline
        ordered = 0

        if position <= threshold:
            ordered = quantity
            arrivals[day + days] = arrivals.get(day + days, 0) + ordered

        # Illustrative daily holding and backlog costs; orders cost a fixed £20.
        cost = max(stock, 0) * 0.05 + max(-stock, 0) * 1.0 + (20 if ordered else 0)
        rows.append((label, day, stock, ordered, cost, filled, units))

    return pd.DataFrame(rows, columns=["policy", "day", "stock", "ordered", "cost", "filled", "demand"])


# Baseline uses an 80-unit trigger and 100-unit orders.
results = pd.concat([
    simulate("Baseline", 80, 100),
    simulate("Candidate", reorder_point, order_quantity),
    simulate("Demand spike", reorder_point, order_quantity, spike=True),
    simulate("Six-day lead", reorder_point, order_quantity, days=6),
    simulate("Eight-day lead", reorder_point, order_quantity, days=8),
], ignore_index=True)

summary = results.groupby("policy").agg(
    total_cost=("cost", "sum"),
    backlog_days=("stock", lambda values: (values < 0).sum()),
    orders=("ordered", lambda values: (values > 0).sum()),
    filled=("filled", "sum"),
    demand=("demand", "sum"),
)
summary["fill_rate"] = summary["filled"] / summary["demand"]
print(f"Candidate reorder point: {reorder_point} units; "
      f"order quantity: {order_quantity} units")
print(summary.round(2).to_string())

fig, ax = plt.subplots(figsize=(9, 4))
for policy, group in results.groupby("policy"):
    ax.plot(group["day"], group["stock"], label=policy)
ax.axhline(0, color="black", linewidth=0.8)
ax.set(
    title="Held-out inventory: negative values are backorders",
    xlabel="Day", ylabel="End-of-day units",
)
ax.legend()
fig.tight_layout()
fig.savefig("inventory_comparison.png", dpi=150)
