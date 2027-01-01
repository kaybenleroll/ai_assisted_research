# Synthetic event years; monetary inputs and results in £000 unless noted.

# Apply the occurrence treaty to each event before summing losses within a year.

library(dplyr)
library(tidyr)
library(tibble)
retention <- 100
limit <- 150
intensity <- .5
recovery <- function(loss) {
  if (any(loss < 0)) stop("loss cannot be negative")
  pmin(pmax(loss - retention, 0), limit)
}

calculate <- function(value) {
  events <- tibble(
    year = c(2, 3, 4, 4, 5),
    susceptibility = c(.2, .6, .4, .4, .5)
  ) |>
    mutate(
      gross = round(value * intensity * susceptibility, 8),
      ceded = recovery(gross)
    )
  annual <- events |>
    group_by(year) |>
    summarise(
      maximum = max(gross), gross = sum(gross),
      ceded = sum(ceded), .groups = "drop"
    ) |>
    complete(year = 1:5, fill = list(gross = 0, ceded = 0, maximum = 0)) |>
    mutate(net = gross - ceded)
  list(events = events, annual = annual)
}
location_values <- c(A = 600, B = 400)
portfolio_value <- sum(location_values)
base_case <- calculate(portfolio_value)
base <- base_case$annual
first_share <- intensity * base_case$events$susceptibility[base_case$events$year == 2]
location_losses <- location_values * first_share
print(list(share = first_share, losses = location_losses, events = base_case$events))
stopifnot(abs(sum(location_losses) - base$gross[base$year == 2]) < 1e-8)

# Inspect the annual outcomes before comparing thresholds.

print("Base annual gross, ceded and net losses (£000):")
print(base)

higher_case <- calculate(portfolio_value * 1.10)
higher <- higher_case$annual

# Hand-counted steps: counts out of five years, including the zero-event year.
# Strict exceedance excludes equality; inclusive counts include it.
thresholds <- c(0, 100, 110, 200, 220, 250, 275, 300, 330, 400, 440)
steps <- function(values, inclusive = FALSE) {
  vapply(thresholds, function(t) {
    sum(if (inclusive) values >= t else values > t)
  }, numeric(1))
}

# Keep each threshold beside its counts so comparisons survive reordering.
exceedance <- tibble(threshold = thresholds) |>
  mutate(
    base_occurrence = steps(base$maximum),
    base_aggregate = steps(base$gross),
    higher_occurrence = steps(higher$maximum),
    higher_aggregate = steps(higher$gross)
  )
print(exceedance, n = Inf, width = Inf)
proportions <- exceedance |> mutate(across(-threshold, ~ .x / nrow(base)))
print(proportions, n = Inf, width = Inf)
inclusive_proportions <- tibble(
  threshold = thresholds,
  base_occurrence = steps(base$maximum, TRUE), base_aggregate = steps(base$gross, TRUE),
  higher_occurrence = steps(higher$maximum, TRUE), higher_aggregate = steps(higher$gross, TRUE)
) |> mutate(across(-threshold, ~ .x / nrow(base)))
print(inclusive_proportions, n = Inf, width = Inf)

print(higher)
print(higher_case$events)
summary_results <- bind_rows(base = base, higher = higher, .id = "scenario") |>
  summarise(mean_gross = mean(gross), mean_ceded = mean(ceded),
            mean_net = mean(net), maximum_net = max(net), .by = scenario) |>
  mutate(increment = maximum_net - mean_net,
         gross_rate = (315 + mean_gross) / .70,
         net_rate = (315 + mean_net + 110) / .70)
print(summary_results, width = Inf)
wrong_recovery <- recovery(base$gross[base$year == 4])
print(wrong_recovery)

# The fourth ordered value is the nearest-rank 80% quantile for five equally
# weighted years.
gross_ranks <- sort(base$gross)
net_ranks <- sort(base$net)
rank <- ceiling(.8 * nrow(base))
gross_q <- gross_ranks[rank]
net_q <- net_ranks[rank]
top_means <- c(gross = mean(tail(gross_ranks, nrow(base) - rank)),
               net = mean(tail(net_ranks, nrow(base) - rank)))
print(list(gross_ranks = gross_ranks, net_ranks = net_ranks, top_means = top_means))

gross_excess <- gross_q - mean(base$gross)
net_excess <- net_q - mean(base$net)
print(list(
  gross_q = gross_q, net_q = net_q,
  gross_excess = gross_excess, net_excess = net_excess
))

print(list(
  inclusive_occurrence = steps(base$maximum, TRUE),
  inclusive_aggregate = steps(base$gross, TRUE),
  higher_inclusive_occurrence = steps(higher$maximum, TRUE),
  higher_inclusive_aggregate = steps(higher$gross, TRUE),
  higher_gross_rate = (315 + mean(higher$gross)) / .70,
  higher_net_rate = (315 + mean(higher$net) + 110) / .70,
  gross_rate = (315 + mean(base$gross)) / .70,
  net_rate = (315 + mean(base$net) + 110) / .70
))

# Compare two buffers against the same funded mean, in £000.
funded <- mean(base$net) + 35
required <- net_q - mean(base$net)
gap <- max(net_q - funded, 0)
worst_gap <- max(base$net) - (mean(base$net) + required)
print(list(funded = funded, quantile_gap = gap, required_buffer = required,
           revised_worst_gap = worst_gap))

# Verify annual outcomes, treaty recovery, exceedance and quantile hand values.
stopifnot(
  all(base$gross == c(0, 100, 300, 400, 250)), all(base$ceded == c(
    0, 0, 150, 200, 150
  )),
  all(base$net == c(0, 100, 150, 200, 100)), all(base$maximum == c(
    0, 100, 300, 200, 250
  )),
  all(recovery(c(50, 100, 200, 250, 300)) == c(0, 0, 100, 150, 150))
)

stopifnot(
  recovery(base |> filter(year == 4) |> pull(gross)) == 150,
  (base |> filter(year == 4) |> pull(ceded)) == 200
)

stopifnot(
  sum(base$maximum > 200) == 2, sum(base$gross > 200) == 3,
  sum(base$maximum >= 200) == 3, sum(base$gross >= 200) == 3,
  sum(base$gross > 0) == 4, sum(base$gross >= 0) == 5
)

stopifnot(
  abs(((315 + mean(base$gross)) / .70) - 750) < 1e-8,
  abs(((315 + mean(base$net) + 110) / .70) - 5350 / 7) < 1e-8,
  max(base$net) == 200, max(base$net) - mean(base$net) == 90
)

stopifnot(
  all(abs(higher$gross - c(0, 110, 330, 440, 275)) < 1e-8),
  all(abs(higher$ceded - c(0, 10, 150, 240, 150)) < 1e-8),
  abs(((315 + mean(higher$gross)) / .70) - 780) < 1e-8,
  abs(((315 + mean(higher$net) + 110) / .70) - 780) < 1e-8,
  abs(max(higher$net) - 200) < 1e-8,
  abs(max(higher$net) - mean(higher$net) - 79) < 1e-8
)

stopifnot(
  all(steps(base$maximum) == c(4, 3, 3, 2, 2, 1, 1, 0, 0, 0, 0)),
  all(steps(base$gross) == c(4, 3, 3, 3, 3, 2, 2, 1, 1, 0, 0)),
  all(steps(base$maximum, TRUE) == c(5, 4, 3, 3, 2, 2, 1, 1, 0, 0, 0)),
  all(steps(base$gross, TRUE) == c(5, 4, 3, 3, 3, 3, 2, 2, 1, 1, 0)),
  all(steps(higher$maximum) == c(4, 4, 3, 3, 2, 2, 1, 1, 0, 0, 0)),
  all(steps(higher$gross) == c(4, 4, 3, 3, 3, 3, 2, 2, 1, 1, 0)),
  all(steps(higher$maximum, TRUE) == c(5, 4, 4, 3, 3, 2, 2, 1, 1, 0, 0)),
  all(steps(higher$gross, TRUE) == c(5, 4, 4, 3, 3, 3, 3, 2, 2, 1, 1))
)

stopifnot(
  all(top_means == c(400, 200)), gross_q == 300, net_q == 150,
  gross_q - mean(base$gross) == 90, net_q - mean(base$net) == 40
)

stopifnot(
  funded == 145, required == 40, gap == 5, worst_gap == 50,
  max(base$gross) == 400, max(base$net) == 200
)
