# sync:begin capital-liquidity-dependence
# Synthetic dependence and cash decisions, in thousands of pounds.
library(dplyr)
library(tibble)

# A covariance calculation describes spread, not a regulatory capital charge.
first_sd <- 100
second_sd <- 60
correlations <- tibble(correlation = c(.25, 1)) |>
  mutate(aggregate_sd = sqrt(first_sd^2 + second_sd^2 +
                               2 * correlation * first_sd * second_sd))
print(correlations)

# Both risks have a 10% marginal event probability; their joint tails differ.
tail <- tibble(
  scenario = c('independent', 'same event'),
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
cash_cases <- tibble(
  scenario = c('recovery before payment', 'recovery after payment',
               'after payment with 20 shortfall'),
  recovery_before_payment = c(140, 0, 0),
  eventual_recovery = c(140, 140, 120)
) |>
  mutate(cash_after_payment = opening_cash + recovery_before_payment - payment_due,
         funding_needed = pmax(-cash_after_payment, 0),
         cash_after_funding = cash_after_payment + funding_needed,
         recovery_after_payment = eventual_recovery - recovery_before_payment,
         cash_before_repayment = cash_after_funding + recovery_after_payment,
         debt_repaid = pmin(cash_before_repayment, funding_needed),
         remaining_debt = funding_needed - debt_repaid,
         cash_after_repayment = cash_before_repayment - debt_repaid)
print(tibble(gross_unpaid, expected_recovery, net_unpaid))

# Compact stages retain the scenario label without hiding columns at normal width.
payment_stage <- cash_cases |>
  transmute(scenario, received = recovery_before_payment,
            balance = cash_after_payment, borrowed = funding_needed)
repayment_stage <- cash_cases |>
  transmute(scenario, collected = recovery_after_payment, repaid = debt_repaid,
            debt_left = remaining_debt, cash_left = cash_after_repayment)
cat('At payment: received, pre-funding balance and borrowed (£000):\n')
print(as.data.frame(payment_stage), row.names = FALSE)
cat('After payment: collected, repaid, remaining debt and cash (£000):\n')
print(as.data.frame(repayment_stage), row.names = FALSE)

# Independent hand targets; these are not statutory measurements.
stopifnot(abs(correlations$aggregate_sd[1] - sqrt(16600)) < 1e-10,
          correlations$aggregate_sd[2] == 160,
          all(abs(tail$both_events + tail$one_event + tail$neither_event - 1) < 1e-10),
          net_unpaid == 60,
          all(cash_cases$funding_needed == c(0, 120, 120)),
          all(cash_cases$cash_before_repayment == c(20, 140, 120)),
          all(cash_cases$remaining_debt == c(0, 0, 0)),
          all(cash_cases$cash_after_repayment == c(20, 20, 0)))
# sync:end capital-liquidity-cash
