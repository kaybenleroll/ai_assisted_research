# Synthetic event years; monetary inputs and results in £000 unless noted.

# Apply the occurrence treaty to each event before summing losses within a year.

library(dplyr)
library(tidyr)
library(tibble)
recovery <- function(loss) {
  if (any(loss < 0)) stop("loss cannot be negative")
  pmin(pmax(loss - 100, 0), 150)
}

calculate <- function(value) {
  events <- tibble(
    year = c(2, 3, 4, 4, 5),
    susceptibility = c(.2, .6, .4, .4, .5)
  ) |>
    mutate(
      gross = round(value * .5 * susceptibility, 8),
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
  annual
}
base <- calculate(1000)

# Inspect the annual outcomes before comparing thresholds.

print("Base annual gross, ceded and net losses (£000):")
print(base)

higher <- calculate(1100)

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

print(higher)

# The fourth ordered value is the nearest-rank 80% quantile for five equally
# weighted years.
gross_q <- sort(base$gross)[4]
net_q <- sort(base$net)[4]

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
  gross_q == 300, net_q == 150,
  gross_q - mean(base$gross) == 90, net_q - mean(base$net) == 40
)

# Compare two buffers against the same funded mean, in £000.
funded <- mean(base$net) + 35
required <- net_q - mean(base$net)
gap <- max(net_q - funded, 0)
worst_gap <- max(base$net) - (mean(base$net) + required)
print(list(funded = funded, quantile_gap = gap, revised_worst_gap = worst_gap))
stopifnot(
  funded == 145, required == 40, gap == 5, worst_gap == 50,
  max(base$gross) == 400, max(base$net) == 200
)
