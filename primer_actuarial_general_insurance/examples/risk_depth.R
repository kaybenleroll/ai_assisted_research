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
deductible <- 20
payment_limit <- 100
policies <- tibble(policy = c("A", "B"), damage = c(180, 120)) |>
  mutate(insured = insured(damage, deductible, payment_limit))
event <- sum(policies$insured)
retention <- 100
occurrence_limit <- 150
ceded <- layer(event, retention, occurrence_limit)

cat("Policy losses (£000):\n")
print(policies)
physical <- sum(policies$damage)
wrong_recovery <- layer(physical, retention, occurrence_limit)
retained <- event - ceded
cat("Physical damage, insured, ceded, retained and wrong recovery (£000):",
    physical, event, ceded, retained, wrong_recovery, "\n")
events <- c(200, 200)
# The shared annual cap makes the sequence of recoveries matter.
uncapped <- layer(events, retention, occurrence_limit)
annual_cap <- 150
remaining <- annual_cap
capped <- numeric(length(events))
for (i in seq_along(events)) {
  capped[i] <- min(uncapped[i], remaining)
  remaining <- remaining - capped[i]
}

retained_before_cap <- sum(events) - sum(uncapped)
retained_after_cap <- sum(events) - sum(capped)
cat("Annual retained before and after the cap (£000):", retained_before_cap, retained_after_cap, "\n")
print(list(uncapped_recoveries = uncapped, capped_recoveries = capped))

# Verify the policy and treaty boundaries.
stopifnot(
  all(policies$insured == c(100, 100)), event == 200,
  ceded == 100, event - ceded == 100,
  insured(20, 20, 100) == 0, insured(200, 20, 100) == 100
)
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

periods <- periods |> mutate(absolute_error = abs(residual))
totals <- periods |> summarise(across(-period, sum))
print(periods)
print(totals)

# Verify that a perfect total conceals period errors.
stopifnot(
  sum(predicted) == 30, sum(actual) == 30,
  all(residuals == c(-2, 0, 2)), sum(abs(residuals)) == 4
)
# Separate liquidity vignette in £000. Only receipts reduce the receivable.
opening_cash <- 100
payment <- 80
receipts <- c(40, 20)
cash_floor <- 30
cash_stages <- tibble(
  date = as.Date(c("2025-05-01", "2025-06-01", "2025-07-01", "2025-10-01")),
  stage = c("opening", "claim paid", "first recovery", "final recovery"),
  flow = c(opening_cash, -payment, receipts),
  collected = c(0, 0, receipts)
) |>
  mutate(cash = cumsum(flow), receivable = sum(receipts) - cumsum(collected))
print(cash_stages)
claim_cash <- cash_stages |>
  filter(stage == "claim paid") |>
  pull(cash)
floor_gap <- max(cash_floor - claim_cash, 0)
cat("Claim-date floor gap (£000):", floor_gap, "\n")

# The maturity arrives after the claim. Only 10 is committed.
maturity <- 25
facility <- 10
required <- floor_gap
draw <- min(required, facility)
unfunded <- required - draw
stress <- tibble(
  date = as.Date(c("2025-05-01", "2025-06-01", "2025-07-01", "2025-07-15", "2025-10-01")),
  stage = c("opening", "claim paid", "maturity", "first recovery", "final recovery"),
  flow = c(opening_cash, -payment, maturity, receipts),
  borrowing = c(0, draw, -draw, 0, 0),
  extra_if_arranged = c(0, unfunded, -unfunded, 0, 0),
  collected = c(0, 0, 0, receipts)
) |>
  mutate(
    uncorrected = cumsum(flow),
    committed = cumsum(flow + borrowing),
    conditional = cumsum(flow + borrowing + extra_if_arranged),
    receivable = sum(receipts) - cumsum(collected)
  )
cat("Required, committed draw and shortfall (£000):", required, draw, unfunded, "\n")
cat("Stress (£000); conditional cash assumes extra borrowing:\n")
print(stress, width = Inf)

# Independent transfer: historical claims and future events differ.
paid <- 60
incurred <- 100
factor <- 1.2
exposure <- 200
ultimate <- incurred * factor
unpaid <- ultimate - paid
ordinary_base <- ultimate - 40
ordinary <- ordinary_base * 1.05
loss_share <- 1 - .20 - .05
future_loss <- ordinary + 16
rate <- future_loss * 1000 / exposure / loss_share
cat("Ordinary base, trended and future loss (£000):", ordinary_base, ordinary, future_loss, "\n")
cat("Historical ultimate and unpaid (£000), rate (£ per policy-year):",
    ultimate, unpaid, rate, "\n")

# Settle that historical unpaid amount before collecting its recovery.
transfer_opening <- 50
transfer_receivable <- 20
transfer_receipt <- transfer_receivable
transfer_floor <- 20
transfer_cash <- transfer_opening - unpaid
transfer_draw <- max(transfer_floor - transfer_cash, 0)
transfer_funded <- transfer_cash + transfer_draw
before_repayment <- transfer_funded + transfer_receipt
after_repayment <- before_repayment - transfer_draw
cat("1 June transfer cash before funding, draw and funded cash (£000):",
    transfer_cash, transfer_draw, transfer_funded, "\n")
cat("Transfer cash before and after full repayment (£000):",
    before_repayment, after_repayment, "\n")
repayment_gap <- max(transfer_floor - after_repayment, 0)
debt_before_repayment <- transfer_draw
receivable_after_collection <- transfer_receivable - transfer_receipt
cat("1 September debt, receivable after collection, floor gap (£000):",
    debt_before_repayment, receivable_after_collection, repayment_gap, "\n")

# Future event recoveries do not enter the historical cash schedule.
events <- tibble(year = c(2, 2, 3), loss = c(40, 30, 100))
transfer_retention <- 30
transfer_limit <- 20
events <- events |>
  mutate(recovery = layer(loss, transfer_retention, transfer_limit))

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
annual_totals <- annual$total
recoveries <- annual$recovery
net <- annual$net
counts <- c(sum(maxima > 50), sum(annual_totals > 50))

year_two <- annual |> filter(year == 2) |> pull(total)
annual_recovery_error <- layer(year_two, transfer_retention, transfer_limit)
proportions <- counts / nrow(annual)
overstatement <- annual_recovery_error - sum(recoveries[annual$year == 2])
print(list(counts = counts, proportions = proportions,
           incorrect_annual_recovery = annual_recovery_error, overstatement = overstatement))

# Fixed checks for the original cash schedules and transfer.
stopifnot(
  all(cash_stages$cash == c(100, 20, 60, 80)),
  all(cash_stages$receivable == c(60, 60, 20, 0)),
  all(stress$uncorrected == c(100, 20, 45, 85, 105)),
  required == 10, draw == 10, unfunded == 0, all(stress$committed == c(100, 30, 45, 85, 105)),
  min(stress$conditional) >= cash_floor,
  transfer_cash == -10, transfer_draw == 30, transfer_funded == 20,
  before_repayment == 40, after_repayment == 10, after_repayment < transfer_floor,
  ultimate == 120, unpaid == 60, ordinary == 84, future_loss == 100,
  abs(rate - 2000 / 3) < 1e-10, all(maxima == c(0, 40, 100)),
  all(annual_totals == c(0, 70, 100)), all(counts == c(1, 2)),
  all(recoveries == c(0, 10, 20)), all(net == c(0, 60, 80)),
  annual_recovery_error == 20
)

# sync:end risk_depth-second
