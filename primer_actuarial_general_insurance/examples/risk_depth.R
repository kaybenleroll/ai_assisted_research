# sync:begin risk_depth-first
# Catastrophe, validation and transfer examples; amounts in £000.

# Apply policy terms before treaty terms, and keep recovery timing separate from
# loss.

library(dplyr)
library(tibble)
library(tidyr)
layer <- function(loss, retention, limit) pmin(pmax(loss - retention, 0), limit)
insured <- function(damage, deductible, limit) {
  pmin(pmax(damage - deductible, 0), limit)
}
damage <- c(180, 120)
policy_losses <- insured(damage, 20, 100)
event <- sum(policy_losses)
ceded <- layer(event, 100, 150)

print(list(policy_losses = policy_losses, event = event, ceded = ceded))

# Verify the policy and treaty boundaries.
stopifnot(
  all(policy_losses == c(100, 100)), event == 200,
  ceded == 100, event - ceded == 100,
  insured(20, 20, 100) == 0, insured(200, 20, 100) == 100
)
events <- c(200, 200)
# The shared annual cap makes the sequence of recoveries matter.
uncapped <- layer(events, 100, 150)
remaining <- 150
capped <- numeric(length(events))
for (i in seq_along(events)) {
  capped[i] <- min(uncapped[i], remaining)
  remaining <- remaining - capped[i]
}

print(list(uncapped_recoveries = uncapped, capped_recoveries = capped))

# Verify the aggregate cap.
stopifnot(
  all(uncapped == c(100, 100)), all(capped == c(100, 50)),
  sum(events) - sum(capped) == 250, remaining == 0
)
# sync:end risk_depth-first
# sync:begin risk_depth-second
# A correct aggregate total can hide offsetting errors in individual periods.
periods <- tibble(
  period = 1:3, predicted = c(10, 10, 10),
  actual = c(8, 10, 12)
) |>
  mutate(residual = actual - predicted)
predicted <- periods$predicted
actual <- periods$actual
residuals <- periods$residual

print(periods)

# Verify that a perfect total conceals period errors.
stopifnot(
  sum(predicted) == 30, sum(actual) == 30,
  all(residuals == c(-2, 0, 2)), sum(abs(residuals)) == 4
)
cash <- c(100, 100 - 80, 100 - 80 + 40, 100 - 80 + 40 + 20)
receivable <- c(60, 60, 20, 0)

cash_stages <- tibble(
  stage = c("opening", "claim paid", "first recovery", "final recovery"),
  cash = cash,
  receivable = receivable
)
print(cash_stages)

# Verify the liquidity threshold.
stopifnot(
  all(cash == c(100, 20, 60, 80)),
  all(receivable == c(60, 60, 20, 0)), cash[2] < 30, cash[3] >= 30
)

# Joint stress: asset matures before the delayed recovery.
uncorrected <- c(100, 20, 20 + 25, 20 + 25 + 40, 20 + 25 + 40 + 20)
funded <- c(
  100, 20 + 10, 20 + 10 + 25 - 10,
  20 + 25 + 40, 20 + 25 + 40 + 20
)

print(list(uncorrected_cash = uncorrected, funded_cash = funded))

# Verify the funding decision.
stopifnot(
  all(uncorrected == c(100, 20, 45, 85, 105)),
  all(funded == c(100, 30, 45, 85, 105)),
  uncorrected[2] < 30, min(funded) >= 30
)

# Transfer: historical settlement and recovery, not future events.
transfer_unfunded <- c(50, 50 - 60, 50 - 60 + 20)
transfer_funded <- c(50, 50 - 60 + 30, 50 - 60 + 30 + 20)
transfer_receivable <- c(20, 20, 0)

print(list(unfunded_transfer = transfer_unfunded,
           funded_transfer = transfer_funded))

# Verify the historical recovery timing.
stopifnot(
  all(transfer_unfunded == c(50, -10, 10)),
  all(transfer_funded == c(50, 20, 40)),
  all(transfer_receivable == c(20, 20, 0)),
  transfer_funded[2] == 20, transfer_funded[3] - 30 == 10
)
paid <- 60
incurred <- 100
factor <- 1.2
exposure <- 200
ultimate <- incurred * factor
unpaid <- ultimate - paid
ordinary <- (ultimate - 40) * 1.05
future_loss <- ordinary + 16
rate <- future_loss * 1000 / exposure / .75
events <- tibble(year = c(2, 2, 3), loss = c(40, 30, 100))
events <- events |> mutate(recovery = layer(loss, 30, 20))

print("Event losses and per-occurrence recoveries (£000):")
print(events)
annual <- events |>
  group_by(year) |>
  summarise(
    maximum = max(loss), total = sum(loss),
    recovery = sum(recovery), .groups = "drop"
  ) |>
  complete(year = 1:3, fill = list(maximum = 0, total = 0, recovery = 0)) |>
  mutate(net = total - recovery)

print("Annual maximum, total, recovery and net (£000):")
print(annual)
maxima <- annual$maximum
totals <- annual$total
recoveries <- annual$recovery
net <- annual$net
counts <- c(sum(maxima > 50), sum(totals > 50))

stopifnot(
  ultimate == 120, unpaid == 60, ordinary == 84, future_loss == 100,
  abs(rate - 2000 / 3) < 1e-10, all(maxima == c(0, 40, 100)),
  all(totals == c(0, 70, 100)), all(counts == c(1, 2)),
  all(recoveries == c(0, 10, 20)), all(net == c(0, 60, 80)),
  layer(annual |> filter(year == 2) |> pull(total), 30, 20) == 20
)

print(list(ultimate = ultimate, unpaid = unpaid, rate = rate, counts = counts))
# sync:end risk_depth-second
