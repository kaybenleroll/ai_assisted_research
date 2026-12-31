library(dplyr)

# Same synthetic death cover and survival basis as the main case.
q <- 0.01
p <- 1 - q
v <- 1 / 1.03
benefit <- 100000

# Discount death benefits by year; endowment also pays on survival to year ten.
years <- tibble(year = 1:10) |>
  mutate(
    death_probability = p ^ (year - 1) * q,
    death_pv = benefit * death_probability * v ^ year
  )
term <- sum(years$death_pv)
survival <- p ^ 10
maturity <- benefit * survival * v ^ 10
endowment <- term + maturity

cat(sprintf("term death EPV=%.6f\n", term))
cat(sprintf(
  "survival probability=%.9f maturity EPV=%.6f\n", survival, maturity
))
cat(sprintf("endowment benefit EPV=%.6f\n", endowment))

# Independent constant-rate geometric sum and maturity identity.
term_check <- benefit * q * v * (1 - (p * v) ^ 10) / (1 - p * v)
stopifnot(abs(term - term_check) < 1e-8)
stopifnot(abs(endowment - term - benefit * (p * v) ^ 10) < 1e-8)

# Illustrative unit-linked contract: charge deducted before unit purchase.
premium <- 1000
charge <- 50
initial_price <- 2
ending_price <- 1.8

stopifnot(charge >= 0, charge <= premium, initial_price > 0, ending_price >= 0)
units <- (premium - charge) / initial_price
ending_benefit <- units * ending_price

cat(sprintf("units=%.2f ending benefit=%.2f\n", units, ending_benefit))

stopifnot(units == 475)
stopifnot(abs(ending_benefit - 855) < 1e-8)


# Separate index-linked promise and fixed value of backing assets at maturity.
initial_index <- 200
floor <- 1000
assets <- 1100
index_cases <- tibble(index = c(230, 180)) |>
  mutate(formula = floor * index / initial_index, payment = pmax(formula, floor),
         gap = pmax(payment - assets, 0))
print(index_cases)

# Two paid-up bases for a certain payment in one year.
transfer_value <- 940
alteration_expense <- 10
surrender_quote <- 900
guarantee <- 1100
waived_premium <- 100
available <- transfer_value - alteration_expense
paid_up <- available / v
surrender_difference <- available - surrender_quote
alternative_value <- guarantee * v - waived_premium
waived_and_fee <- waived_premium + alteration_expense
alternative_paid_up <- guarantee - waived_and_fee / v
cat("Waived premium and alteration fee (£):", waived_and_fee, "\n")
print(list(available = available, paid_up = paid_up,
           surrender_difference = surrender_difference,
           alternative_value = alternative_value,
           alternative_paid_up = alternative_paid_up))

# A different fund: the unit price already allows for accrued expenses.
fund_assets <- 2100000
accrued <- 100000
outstanding <- 1000000
held <- 300
policy_charge <- 20
net_assets <- fund_assets - accrued
unit_price <- net_assets / outstanding
holding_value <- held * unit_price
expense_per_unit <- accrued / outstanding
cat("Starting holding and accrued expense per unit (£):",
    holding_value, expense_per_unit, "\n")
cancelled <- policy_charge / unit_price
remaining <- held - cancelled
value <- remaining * unit_price
double_charge <- value - policy_charge
double_expense <- value - held * expense_per_unit
print(list(net_assets = net_assets, unit_price = unit_price, cancelled = cancelled,
           remaining = remaining, value = value, double_charge = double_charge,
           double_expense = double_expense))

rising <- filter(index_cases, index == 230)
falling <- filter(index_cases, index == 180)
stopifnot(rising$payment == 1150, rising$gap == 50,
          falling$formula == 900, falling$payment == 1000,
          abs(paid_up - 957.90) < 1e-8, surrender_difference == 30,
          abs(alternative_paid_up - 986.70) < 1e-8,
          remaining == 290, value == 580,
          double_charge == 560, double_expense == 550)
