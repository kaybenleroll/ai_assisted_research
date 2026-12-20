# sync:begin capital-liquidity-dependence
# Synthetic dependence and cash decisions, in thousands of pounds.
library(dplyr)
library(tibble)

# A covariance calculation describes spread, not a regulatory capital charge.
first_sd <- 100
second_sd <- 60
correlations <- tibble(correlation = c(.25, 1)) |>
  mutate(
    aggregate_sd = sqrt(
      first_sd^2 + second_sd^2 + 2 * correlation * first_sd * second_sd
    )
  )
print(correlations)

# Both risks have a 10% marginal event probability; their joint tails differ.
tail <- tibble(
  scenario = c("independent", "same event"),
  both_events = c(.01, .10),
  one_event = c(.18, 0),
  neither_event = c(.81, .90)
)
print(tail)

# sync:end capital-liquidity-dependence
# sync:begin capital-liquidity-cash
# A recovery estimate does not fund cash until it is collected.
gross_unpaid <- 200
expected_recovery <- 140
opening_cash <- 80
payment_due <- 200
net_unpaid <- gross_unpaid - expected_recovery
# The stress adds the change in spread to the claim due before collection.
baseline_sd <- correlations |> filter(correlation == .25) |> pull(aggregate_sd)
funding <- correlations |>
  mutate(
    payment = payment_due + (aggregate_sd - baseline_sd),
    required = pmax(payment - opening_cash, 0),
    draw = pmin(required, 140),
    unfunded = required - draw
  )
cat("Required funding, draw on a 140 facility and unfunded gap (£000):\n")
funding |>
  mutate(across(where(is.numeric), ~ round(.x, 3))) |>
  as.data.frame() |>
  print(row.names = FALSE)
stopifnot(
  all(round(funding$required, 3) == c(120, 151.159)),
  all(funding$draw == c(120, 140)),
  all(round(funding$unfunded, 3) == c(0, 11.159))
)

# Freeze the revised forecast before revealing the fourth period.
validation <- tibble(forecast = 100, actual = c(80, 90, 130)) |>
  mutate(error = actual - forecast)
holdout <- tibble(model = c("original", "revised"), forecast = c(100, 120)) |>
  mutate(absolute_error = abs(115 - forecast))
print(validation)
print(holdout)
stopifnot(
  all(validation$error == c(-20, -10, 30)), sum(validation$error) == 0,
  all(holdout$absolute_error == c(15, 5))
)

cash_cases <- tibble(
  scenario = c(
    "recovery before payment", "recovery after payment",
    "after payment with 20 shortfall"
  ),
  recovery_before_payment = c(140, 0, 0),
  eventual_recovery = c(140, 140, 120)
) |>
  mutate(
    cash_after_payment = opening_cash + recovery_before_payment - payment_due,
    funding_needed = pmax(-cash_after_payment, 0),
    cash_after_funding = cash_after_payment + funding_needed,
    recovery_after_payment = eventual_recovery - recovery_before_payment,
    cash_before_repayment = cash_after_funding + recovery_after_payment,
    debt_repaid = pmin(cash_before_repayment, funding_needed),
    remaining_debt = funding_needed - debt_repaid,
    cash_after_repayment = cash_before_repayment - debt_repaid
  )
print(tibble(gross_unpaid, expected_recovery, net_unpaid))

# Compact stages retain the scenario label without hiding columns at normal
# width.
payment_stage <- cash_cases |>
  transmute(scenario,
    received = recovery_before_payment,
    balance = cash_after_payment, borrowed = funding_needed
  )
repayment_stage <- cash_cases |>
  transmute(scenario,
    collected = recovery_after_payment, before = cash_before_repayment,
    repaid = debt_repaid,
    debt_left = remaining_debt, cash_left = cash_after_repayment
  )
cat("At payment: received, pre-funding balance and borrowed (£000):\n")
print(as.data.frame(payment_stage), row.names = FALSE)
cat("Later receipts, pre-repayment cash, repayment, debt and cash left (£000):\n")
print(as.data.frame(repayment_stage), row.names = FALSE)

# Independent hand targets; these are not statutory measurements.
stopifnot(
  abs((correlations |> filter(correlation == .25) |> pull(aggregate_sd)) -
        sqrt(16600)) < 1e-10,
  (correlations |> filter(correlation == 1) |> pull(aggregate_sd)) == 160,
  all(abs(tail$both_events + tail$one_event + tail$neither_event - 1) < 1e-10),
  net_unpaid == 60,
  all(cash_cases$funding_needed == c(0, 120, 120)),
  all(cash_cases$cash_before_repayment == c(20, 140, 120)),
  all(cash_cases$remaining_debt == c(0, 0, 0)),
  all(cash_cases$cash_after_repayment == c(20, 20, 0))
)
# sync:end capital-liquidity-cash
