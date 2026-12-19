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

The economic order quantity offers a starting point for $Q$. Let $D$ be annual demand, $K$ cost per order and $h$ annual holding cost per unit. Under stable demand, instantaneous replenishment and constant costs, annual ordering plus cycle-stock holding cost is approximately $DK/Q+hQ/2$. Balancing these two terms gives $Q=\sqrt{2DK/h}$: small orders cost more to process and large orders cost more to hold. For $D=3,650$, $K=50$ and $h=5$, this gives about 270 units. A supplier pack size may require rounding; a minimum order, discount, shelf-life limit or storage constraint can make the unconstrained optimum infeasible. For a concrete comparison with these same inputs, an order of 141 units costs about £1,294 in annual ordering and £353 in cycle-stock holding, or £1,647 combined; an order of 270 costs about £676 and £675, or £1,351 combined. This calculation ignores safety stock and shortages, so it explains the trade-off rather than establishing total business cost. EOQ does not price shortages in that formula. Use it to expose the trade-off, then evaluate feasible choices under the actual operating assumptions.

## Simulate the policy

A simulation carries each day's closing position into the next day's opening state. Its order of events is part of the model: receive scheduled orders, satisfy new demand and any backlog according to the stated rule, then review the position and place orders. Moving the review before demand, or allowing a delivery on its order date, changes exposure and can change which policy appears better. Trace a few days by hand before trusting a large run.

Compare candidate policies on the *same* demand path. Measure units filled immediately divided by units requested, the number or duration of stockouts, average on-hand inventory, order count and costs. Fill rate is unit-weighted; a 95% cycle service level counts replenishment cycles without a stockout. Neither alone captures the cost of a particularly important missed order. A backlog cost per unit per day also differs from a one-off lost-sale penalty. Specify which is used and avoid treating an arbitrary penalty as a measured commercial cost.

Separate policy fitting from evaluation: use an earlier period to estimate parameters and later demand to test them. If only one short synthetic path is available, the comparison illustrates mechanics and is not evidence that a policy will perform similarly in production. Repeat with demand surges and longer deliveries; use repeated independent simulations to understand sampling variation. Starting stock can dominate a short run, so report the initial state, consider a warm-up and compare long enough horizons. An apparently cheaper policy can simply defer backlog beyond the end of the run; include terminal backlog and remaining inventory in the interpretation.

## Worked synthetic comparison

The supplied `examples/daily_demand.csv` contains day and requested-demand columns for 112 synthetic daily observations. It assumes requests remain observable even during shortages; it contains no fulfilment field and cannot demonstrate how to recover censored demand from sales. In real records, join requests, fulfilment and stockout indicators before estimating demand. The first 56 estimate demand; days 57–112 evaluate two policies on the same path. For a concrete ledger, suppose opening stock is 100, a delivery of 40 arrives, and requests total 30: closing stock is 110. With no backlog and a further 60 already on order, position is 170. If the threshold is 99, no order is placed. On a later day with closing stock 30, no backlog and 60 on order, position is 90, so the policy orders its fixed quantity; position then rises by that order quantity. This arithmetic illustrates the event order independently of the synthetic path.

The estimate is 20.04 units per day with sample standard deviation 5.54. With a fixed four-day lead time the candidate uses a reorder point of 99 and quantity 141; the comparison policy uses 80 and 100. The quantity 141 rounds up seven days of estimated demand: it is an illustrative purchasing convention, not the EOQ derived earlier. Compare this convention with cost-based and supplier-feasible quantities before making a decision. Both start with 140 units and no orders in transit. The example uses a £20 order charge, £0.05 per unit per day on positive stock and £1 per unit per day of backlog. These amounts are illustrative, not cost estimates.

A separate standard-library implementation of these conventions calculated £375.45 and one backlog day for the comparison policy, versus £406.95 and no backlog days for the candidate. The candidate trades higher total cost for avoiding a backlog on this particular path; neither observation establishes an optimum or general service level. The scripts below implement the analysis and create a stock trajectory plot. Both scripts produced matching values in the available Python and R containers. Baseline immediate fill was 1,100 of 1,107 requested units (99.37%); the candidate filled all 1,107 immediately. Adding 40 units of demand on day 80 gave the candidate a cost of £418.50 and full immediate fill; extending actual lead time from four to six days without changing its policy raised cost to £431.10 and reduced immediate fill to 1,020 of 1,107 units (92.14%), with seven backlog days. With an eight-day actual lead time, the same policy costs £929.85 and immediately fills 740 of 1,107 units, with 21 backlog days. These are single-path scenarios, not probability estimates. The R run used an existing tidyverse image rather than the pinned graph runtime; the example remains a synthetic demonstration.

![End-of-day stock under each policy on the same held-out synthetic demand path. Values below zero are backorders.](examples/inventory_comparison.png)

```{=latex}
\clearpage
```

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
# A weekly order is an illustrative operating choice, not an EOQ.
order_quantity <- ceiling(mean_demand * 7)

simulate <- function(label, threshold, quantity, days = 4, spike = FALSE) {
  # Receive orders, fulfil demand, then order using stock position.
  stock <- 140
  arrivals <- numeric(max(test$day) + days)
  rows <- vector("list", nrow(test))

  for (i in seq_len(nrow(test))) {
    day <- test$day[i]
    stock <- stock + arrivals[day]
    arrivals[day] <- 0
    units <- test$demand_units[i]
    if (spike && day == 80) units <- units + 40
    filled <- min(max(stock, 0), units)
    stock <- stock - units # Negative stock is backordered.
    position <- stock + sum(arrivals)
    ordered <- 0

    if (position <= threshold) {
      ordered <- quantity
      arrivals[day + days] <- arrivals[day + days] + ordered
    }

    # Illustrative daily holding and backlog costs; orders cost a fixed £20.
    cost <- max(stock, 0) * 0.05 + max(-stock, 0) + if_else(ordered > 0, 20, 0)
    rows[[i]] <- tibble(
      policy = label, day = day, stock = stock, ordered = ordered,
      cost = cost, filled = filled, demand = units
    )
  }
  bind_rows(rows)
}

# Baseline uses an 80-unit trigger and 100-unit orders.
results <- bind_rows(
  simulate("Baseline", 80, 100),
  simulate("Candidate", reorder_point, order_quantity),
  simulate("Demand spike", reorder_point, order_quantity, spike = TRUE),
  simulate("Six-day lead", reorder_point, order_quantity, days = 6),
  simulate("Eight-day lead", reorder_point, order_quantity, days = 8)
)
summary <- results |>
  group_by(policy) |>
  summarise(
    total_cost = sum(cost), backlog_days = sum(stock < 0),
    orders = sum(ordered > 0), fill_rate = sum(filled) / sum(demand)
  )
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

## Diagnose demand and supply before fitting

A historical row is useful only if it represents the decision being forecast. Suppose a customer requests 12 units but only seven are shipped because five are unavailable. A sales-only system records seven; if unfilled demand disappears from the data, the policy treats the shortage as evidence of weak demand. A request ledger recording 12 requested and seven immediately fulfilled makes the difference visible. If customers abandon without a recorded request, even that ledger understates demand. Flag such periods and use an explicit assumption or external evidence; do not silently substitute zero for unknown demand.

Likewise, lead time should be measured from order placement to stock available for use. A supplier's promised four days and the warehouse's actual receipt dates can differ. Plot the distribution, note missed deliveries and investigate whether delays coincide with unusually high demand. Dividing annual sales by 365 assumes operation every day; use business days consistently when a supplier ships only on those days. A random lead time and correlated demand cannot be reduced to an average delay without losing the risk that matters to safety stock.

## Test an assumption before committing money

Return to the earlier illustrative mean of ten units per day and daily standard deviation of three. At a fixed four-day lead time, a 95% normal approximation gives a threshold of 50 units. If the true fixed lead time becomes six days, holding all other assumptions constant, the same calculation gives $60 + 1.645(3)\sqrt{6}$, or about 73 units after rounding up. Keeping the old threshold leaves only 50 units against an expected 60 units of lead-time demand. This is a scenario comparison, not a measured probability: it excludes changes in demand and cannot tell us the realised backlog. It does show why a supplier delay can invalidate an otherwise reasonable decision.

A cost comparison also depends on the units and duration of shortage. Suppose 100 units are requested today, 90 can be supplied immediately, and ten remain backordered. The unit fill rate for this request is 90%; a later delivery that clears the backlog does not retroactively make those ten units immediately available. If five units wait one day and five wait two, the backlog totals 15 unit-days. A £1 per unit-day penalty assigns £15, while a £1 per missing unit one-off penalty assigns £10. Neither number is intrinsic to the data: it encodes a decision about customer impact. In a daily model that clears older backlog before serving new requests, immediate fulfilment must be computed after backlog is served, and a negative closing balance alone does not reveal the number of today's immediately filled units.

For practical adoption, compare the policy on several held-out periods and stress cases rather than only the one illustrated here. Investigate how many decisions change under longer lead times and a demand uplift, then consider capacity and supplier constraints. If the reorder threshold is crossed in a single large demand batch, the system's once-per-day review can place an order below the intended threshold; this overshoot creates extra risk. The order rule must also state how it handles multiple overdue orders and the backlog at the end of the evaluation window. Report those assumptions alongside the result so that a user can reproduce the decision.

## Put the result into practice

Before using a recommendation, reconcile demand, inventory and receipt records; agree on service and shortage definitions; and check lead-time reliability with the supplier. Choose feasible lot sizes, test the policy against recent and stressful periods, and let an operator inspect proposed orders. Monitor realised lead time, forecast error, fill rate and stockout duration. Investigate sustained deviations and revise the model rather than silently increasing buffers forever.

The simple model assumes one item, independent demand and a fixed lead time. A promotion, a common disruption affecting several suppliers or a constraint shared across items breaks that picture. The right next step is to model the material dependency or run a targeted scenario, not to give extra decimal places to an estimate based on inappropriate assumptions.

## Further reading

- [Oracle Inventory: reorder point planning](https://docs.oracle.com/cd/A60725_05/html/comnls/us/inv/roplan.htm) describes the reorder-point and economic-order-quantity logic in an operational system.
- [US Government Accountability Office: Economics of Inventory Control](https://www.gao.gov/assets/economics_of_inventory_control.pdf) discusses lead-time demand, safety stock and ordering and holding cost trade-offs.
