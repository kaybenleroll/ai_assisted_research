# Inventory Replenishment

A warehouse can have plenty of stock today and still run out before the next delivery. Replenishment is a decision about *when* to order and *how much* to order, under uncertain demand and uncertain supply. This primer follows one synthetic item from daily demand records to a reorder policy and a simulation. The same methods apply to spare parts and retail goods, but their cost of a shortage can differ sharply.

The reader needs arithmetic and a basic understanding of averages and variability. We start with a single item at one location, a fixed supplier lead time and backorders that will eventually be filled. We do not model perishable goods, shared capacity, supplier minimums, substitution or multiple sites. Treat the results as a policy design exercise, not a forecast of a real warehouse.

## From records to a decision

Suppose a storeroom sells one type of replacement filter. A useful demand table contains a date, an item identifier, units requested and units fulfilled. Requests and sales are not interchangeable: if the store has no stock, observed sales can be lower than demand. Recording only sales during stockouts makes a naïve average too low and can cause the next policy to repeat the shortage. Returns, promotions, closures and changes in customer mix also need identification before treating history as a stable sample.

Lead time starts when an order is placed and ends when its stock becomes usable. A purchase order may arrive at the loading bay before inspection and put-away; the latter delay matters to the customer. Use consistent units: if demand is measured per day, lead time and the holding cost used later must use compatible periods. Look at individual delivery times, not just a contractual target.

A policy must respond to the **inventory position**, not just the visible stock:

$$\text{position} = \text{on hand} + \text{on order} - \text{backorders}.$$

For example, 40 units on hand, 60 in transit and 10 owed to customers give a position of 90. Ordering based only on the 40 on the shelf would ignore the incoming delivery; ignoring the 10 owed would count stock already promised to someone else. If reservations, damaged goods or multiple purchase orders exist, define how the system treats each. Reconcile this position against a ledger before automating orders.

## Decide when and how much to order

A continuous-review $(s,Q)$ policy orders a fixed quantity $Q$ when inventory position reaches or falls below reorder point $s$. In a computer system that checks once daily, a large day of demand can take the position well below the threshold before it is noticed. An implementation must define whether multiple orders may be placed on the same review and whether outstanding orders can overlap. A periodic-review policy, which orders up to a target at each scheduled review, is a different policy: it must protect the additional time until the next review as well as supplier lead time.

The reorder point covers expected demand during replenishment plus a buffer. For independent daily demand with mean $\mu$, standard deviation $\sigma$, and fixed lead time $L$ days, a common normal approximation is

$$s = \mu L + z\sigma\sqrt L.$$

The first term is expected demand while waiting; the second is safety stock. The square root follows because independent daily variances add. With $\mu=10$ units per day, $\sigma=3$, $L=4$ and $z=1.645$, expected demand is 40, the buffer is about 9.9 and rounding up gives $s=50$. This is an illustration, not a fitted result. Under the assumed normal lead-time-demand distribution, 1.645 corresponds to about a 95% chance that lead-time demand does not exceed the threshold. It is not a guarantee of a 95% unit fill rate: cycle service and the proportion of units immediately supplied answer different questions.

This formula is fragile if demand is seasonal, autocorrelated or intermittent, or if lead time varies. If an unusually busy day makes another busy day more likely, multiplying daily variance by $L$ understates uncertainty. Where lead times are uncertain, demand over the random lead time must be modelled as a combined distribution. Empirical lead-time demand, a forecast-error model or resampling can be preferable. A target should be chosen from customer consequences and cost, not by accepting a default $z$ without checking its meaning.

The economic order quantity offers a starting point for $Q$. Let $D$ be annual demand, $K$ cost per order and $h$ annual holding cost per unit. Under stable demand, instantaneous replenishment and constant costs, annual ordering plus cycle-stock holding cost is approximately $DK/Q+hQ/2$. Differentiating gives $Q=\sqrt{2DK/h}$. For $D=3,650$, $K=50$ and $h=5$, this gives about 270 units. A supplier pack size may require rounding; a minimum order, discount, shelf-life limit or storage constraint can make the unconstrained optimum infeasible. EOQ does not price shortages in that formula. Use it to expose the trade-off, then evaluate feasible choices under the actual operating assumptions.

## Simulate the policy

A simulation carries each day's closing position into the next day's opening state. Its order of events is part of the model: receive scheduled orders, satisfy new demand and any backlog according to the stated rule, then review the position and place orders. Moving the review before demand, or allowing a delivery on its order date, changes exposure and can change which policy appears better. Trace a few days by hand before trusting a large run.

Compare candidate policies on the *same* demand path. Measure units filled immediately divided by units requested, the number or duration of stockouts, average on-hand inventory, order count and costs. Fill rate is unit-weighted; a 95% cycle service level counts replenishment cycles without a stockout. Neither alone captures the cost of a particularly important missed order. A backlog cost per unit per day also differs from a one-off lost-sale penalty. Specify which is used and avoid treating an arbitrary penalty as a measured commercial cost.

Separate policy fitting from evaluation: use an earlier period to estimate parameters and later demand to test them. If only one short synthetic path is available, the comparison illustrates mechanics and is not evidence that a policy will perform similarly in production. Repeat with demand surges and longer deliveries; use repeated independent simulations to understand sampling variation. Starting stock can dominate a short run, so report the initial state, consider a warm-up and compare long enough horizons. An apparently cheaper policy can simply defer backlog beyond the end of the run; include terminal backlog and remaining inventory in the interpretation.

## Worked synthetic comparison

The supplied `examples/daily_demand.csv` contains 112 synthetic daily observations. The first 56 estimate demand; days 57–112 evaluate two policies on the same path. The estimate is 20.04 units per day with sample standard deviation 5.54. With a fixed four-day lead time the candidate uses a reorder point of 99 and quantity 141; the comparison policy uses 80 and 100. Both start with 140 units and no orders in transit. The example uses a £20 order charge, £0.05 per unit per day on positive stock and £1 per unit per day of backlog. These amounts are illustrative, not cost estimates.

A separate standard-library implementation of these conventions calculated £375.45 and one backlog day for the comparison policy, versus £406.95 and no backlog days for the candidate. The candidate trades higher total cost for avoiding a backlog on this particular path; neither observation establishes an optimum or general service level. The scripts below implement the analysis and create a stock trajectory plot. Both scripts produced matching values in the available Python and R containers. The R run used an existing tidyverse image rather than the pinned graph runtime; the example remains a synthetic demonstration.

![End-of-day stock under each policy on the same held-out synthetic demand path. Values below zero are backorders.](examples/inventory_comparison.png)

**Python:**

```python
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
order_quantity = math.ceil(mean_demand * 7)


def simulate(label, threshold, quantity):
    """Receive orders, fulfil demand, then order using stock position."""
    stock = 140
    arrivals = {}
    rows = []

    for day, units in test[["day", "demand_units"]].itertuples(index=False, name=None):
        stock += arrivals.pop(day, 0)
        stock -= units  # Negative stock is a backorder, not a lost sale.
        pipeline = sum(arrivals.values())
        position = stock + pipeline
        ordered = 0

        if position <= threshold:
            ordered = quantity
            arrivals[day + lead_days] = arrivals.get(day + lead_days, 0) + ordered

        # Illustrative daily holding and backlog costs; orders cost a fixed £20.
        cost = max(stock, 0) * 0.05 + max(-stock, 0) * 1.0 + (20 if ordered else 0)
        rows.append((label, day, stock, ordered, cost))

    return pd.DataFrame(rows, columns=["policy", "day", "stock", "ordered", "cost"])


# Baseline uses an 80-unit trigger and 100-unit orders.
results = pd.concat([
    simulate("Baseline", 80, 100),
    simulate("Candidate", reorder_point, order_quantity),
], ignore_index=True)

summary = results.groupby("policy").agg(
    total_cost=("cost", "sum"),
    backlog_days=("stock", lambda values: (values < 0).sum()),
    orders=("ordered", lambda values: (values > 0).sum()),
)
print(f"Candidate reorder point: {reorder_point} units; order quantity: {order_quantity} units")
print(summary.round(2).to_string())

fig, ax = plt.subplots(figsize=(9, 4))
for policy, group in results.groupby("policy"):
    ax.plot(group["day"], group["stock"], label=policy)
ax.axhline(0, color="black", linewidth=0.8)
ax.set(title="Held-out inventory: negative values are backorders", xlabel="Day", ylabel="End-of-day units")
ax.legend()
fig.tight_layout()
fig.savefig("inventory_comparison.png", dpi=150)
```

**R:**

```r
# Compare policies on held-out synthetic demand.
# Run from this directory: Rscript inventory.R
# Requires tidyverse; writes inventory_comparison_r.png.
library(tidyverse)

# Use the first 56 days to choose the policy, then test on the rest.
demand <- read_csv("daily_demand.csv", show_col_types = FALSE)
training <- demand |> slice_head(n = 56)
test <- demand |> slice_tail(n = 56)
lead_days <- 4
mean_demand <- mean(training$demand_units)
sd_demand <- sd(training$demand_units)

# Normal approximation: independent daily demand and fixed lead time.
reorder_point <- ceiling(mean_demand * lead_days + 1.65 * sd_demand * sqrt(lead_days))
order_quantity <- ceiling(mean_demand * 7)

simulate <- function(label, threshold, quantity) {
  # Receive orders, fulfil demand, then order using stock position.
  stock <- 140
  arrivals <- numeric(max(test$day) + lead_days)
  rows <- vector("list", nrow(test))

  for (i in seq_len(nrow(test))) {
    day <- test$day[i]
    stock <- stock + arrivals[day]
    arrivals[day] <- 0
    stock <- stock - test$demand_units[i] # Negative stock is backordered.
    position <- stock + sum(arrivals)
    ordered <- 0

    if (position <= threshold) {
      ordered <- quantity
      arrivals[day + lead_days] <- arrivals[day + lead_days] + ordered
    }

    # Illustrative daily holding and backlog costs; orders cost a fixed £20.
    cost <- max(stock, 0) * 0.05 + max(-stock, 0) + if_else(ordered > 0, 20, 0)
    rows[[i]] <- tibble(policy = label, day = day, stock = stock, ordered = ordered, cost = cost)
  }
  bind_rows(rows)
}

# Baseline uses an 80-unit trigger and 100-unit orders.
results <- bind_rows(
  simulate("Baseline", 80, 100),
  simulate("Candidate", reorder_point, order_quantity)
)
summary <- results |>
  group_by(policy) |>
  summarise(total_cost = sum(cost), backlog_days = sum(stock < 0), orders = sum(ordered > 0))
cat("Candidate reorder point:", reorder_point, "units; order quantity:", order_quantity, "units\n")
print(summary)

plot <- results |>
  ggplot(aes(day, stock, colour = policy)) +
  geom_hline(yintercept = 0, linewidth = 0.3) +
  geom_line() +
  labs(title = "Held-out inventory: negative values are backorders", x = "Day", y = "End-of-day units") +
  theme_minimal()
ggsave("inventory_comparison_r.png", plot, width = 9, height = 4, dpi = 150)
```

## Put the result into practice

Before using a recommendation, reconcile demand, inventory and receipt records; agree on service and shortage definitions; and check lead-time reliability with the supplier. Choose feasible lot sizes, test the policy against recent and stressful periods, and let an operator inspect proposed orders. Monitor realised lead time, forecast error, fill rate and stockout duration. Investigate sustained deviations and revise the model rather than silently increasing buffers forever.

The simple model assumes one item, independent demand and a fixed lead time. A promotion, a common disruption affecting several suppliers or a constraint shared across items breaks that picture. The right next step is to model the material dependency or run a targeted scenario, not to give extra decimal places to an estimate based on inappropriate assumptions.

## Further reading

- [Oracle Inventory: reorder point planning](https://docs.oracle.com/cd/A60725_05/html/comnls/us/inv/roplan.htm) describes the reorder-point and economic-order-quantity logic in an operational system.
- [US Government Accountability Office: Economics of Inventory Control](https://www.gao.gov/assets/economics_of_inventory_control.pdf) discusses lead-time demand, safety stock and ordering and holding cost trade-offs.
