# Synthetic portfolio, pounds and policy-years; not a commercial quote.

# Separate the observed portfolio from treaty and pricing assumptions: the rate depends on both.

library(dplyr)
library(tidyr)
library(tibble)

# Portfolio inputs: money in pounds, exposure in policy-years.
exposure <- 1000
claims <- 100
incurred <- 500000
paid <- 400000
factor <- 1.2
event_ultimate <- 300000
trend <- 0.05

# Reinsurance and pricing assumptions.
retention <- 100000
limit <- 150000
treaty_cost <- 110000
expense <- 0.25
margin <- 0.05
historical_premium <- 700000
on_level_factor <- 1.10

stopifnot(exposure > 0, claims > 0, expense + margin >= 0, expense + margin < 1)

# Develop past claims and isolate ordinary losses.
ultimate <- incurred * factor
frequency <- claims / exposure
severity <- ultimate / claims
# Remove the historical catastrophe before adding a future event allowance to avoid double counting.
ordinary <- (ultimate - event_ultimate) * (1 + trend)

# Apply the occurrence treaty before grouping by year.
events <- tibble(year = c(2, 3, 4, 4, 5),
                 gross = c(100000, 300000, 200000, 200000, 250000)) |>
  mutate(ceded = pmin(pmax(gross - retention, 0), limit))
# Preserve the empty year so the event mean uses all five years.
annual <- events |>
  group_by(year) |>
  summarise(gross = sum(gross), ceded = sum(ceded), .groups = "drop") |>
  complete(year = 1:5, fill = list(gross = 0, ceded = 0)) |>
  mutate(net = gross - ceded)

print("Annual event losses by year (pounds):")
print(annual)

# Year 1 is empty; year 4 contains two separate occurrences.

stopifnot((annual |> filter(year == 1) |> pull(gross)) == 0,
          all((events |> filter(year == 4) |> pull(gross)) == c(200000, 200000)))
annual_gross <- annual$gross
annual_ceded <- annual$ceded
annual_net <- annual$net

stopifnot(identical(annual_gross, c(0, 100000, 300000, 400000, 250000)),
          max(events$gross) == 300000, max(annual_gross) == 400000,
          max(annual_net) == 200000, max(annual_net) - mean(annual_net) == 90000)

# Build rates from ordinary losses, event losses and treaty cost.
mean_gross <- mean(annual_gross)
mean_ceded <- mean(annual_ceded)
gross_loss <- ordinary + mean_gross
net_loss <- gross_loss - mean_ceded + treaty_cost
# Losses use the share of premium left after expense and margin.
gross_rate <- gross_loss / exposure / (1 - expense - margin)
net_rate <- net_loss / exposure / (1 - expense - margin)
on_level <- historical_premium * on_level_factor
rate_change <- gross_rate * exposure / on_level - 1
cat(sprintf("Developed ultimate: £%.0f\n", ultimate))
cat(sprintf("Trended ordinary losses: £%.0f\n", ordinary))
cat(sprintf("Gross rate per policy-year: £%.2f\n", gross_rate))
cat(sprintf("Net rate per policy-year: £%.2f\n", net_rate))

# Hand-derived benchmarks in pounds, policy-years and proportions.
expected <- c(600000, .1, 6000, 315000, 210000, 100000,
              750, 5350 / 7, 770000, -2 / 77)
actual <- c(ultimate, frequency, severity, ordinary, mean_gross, mean_ceded,
            gross_rate, net_rate, on_level, rate_change)

stopifnot(all(abs(actual - expected) <= 1e-8 + 1e-10 * abs(expected)))

stopifnot(abs(frequency * severity - ultimate / exposure) < 1e-8,
          paid <= incurred, incurred <= ultimate, event_ultimate <= ultimate)
recover <- function(x) min(max(x - retention, 0), limit)

stopifnot(recover(50000) == 0, recover(200000) == 100000, recover(300000) == limit)
names(actual) <- c("ultimate", "frequency", "severity", "ordinary", "cat mean",
                   "ceded mean", "gross rate", "net rate", "on-level premium", "rate change")

print(round(actual, 4))
