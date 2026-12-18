# Illustrative two-year shareholder cash flow; portfolio amounts in £000.
library(dplyr)

premium <- 120 # Aggregate annual premium, £000.
rate <- 0.10
# All amounts below occur at year end; reserves and capital are closing balances.
years <- tibble(
  year = c(1, 2),
  claims = c(40, 60),
  expenses = c(20, 20),
  reserve_open = c(0, 50),
  reserve_close = c(50, 0),
  capital_open = c(100, 70),
  capital_close = c(70, 0)
) |>
  # Reserve and capital releases equal opening less closing balances.
  mutate(
    cash_to_shareholder = premium - claims - expenses +
      reserve_open - reserve_close + capital_open - capital_close,
    present_value = cash_to_shareholder / (1 + rate)^year
  )

initial <- -150 - 100 # Acquisition expense and capital funded at issue.
npv <- initial + sum(years$present_value)

# Each equal annual premium increment has this present-value factor.
factor <- sum(1 / (1 + rate)^years$year)
required_premium <- premium - npv / factor

stopifnot(all(years$cash_to_shareholder == c(40, 160)))
stopifnot(abs(npv - (-81.40495867768595)) < 1e-10)
stopifnot(abs(required_premium - 3505 / 21) < 1e-10)

# Keep more capital through year one and release it at expiry.
transfer_npv <- initial + 20 / 1.10 + 180 / 1.10^2
stopifnot(abs(transfer_npv - (-83.05785123966942)) < 1e-10)
stopifnot(abs(npv - transfer_npv - (20 / 1.10 - 20 / 1.10^2)) < 1e-10)
print(years, n = Inf)
cat(sprintf("issue cash: %.2f; NPV: %.2f\n", initial, npv))
cat(sprintf("break-even annual premium: %.2f\n", required_premium))
