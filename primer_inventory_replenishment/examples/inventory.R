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
