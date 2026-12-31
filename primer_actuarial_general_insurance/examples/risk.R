# sync:begin risk-recovery
# Synthetic dated cash and liability comparisons, amounts £000 unless noted.

# A recoverable and available cash serve different purposes in a liquidity
# decision.

library(dplyr)
library(tibble)
paid <- 400
incurred <- 500
ultimate <- 600
prior <- 650
cdf <- 1.2
bf <- incurred + prior * (1 - 1 / cdf)
# The first 50 C1 records share the event. Each has 4 paid and 1 in case.
event_paid <- 50 * 4
event_case <- 50 * 1
event_ultimate <- 300

stopifnot(event_paid >= 0, event_paid <= event_ultimate,
          event_ultimate <= ultimate, event_case >= 0)
recover <- min(max(event_ultimate - 100, 0), 150)
# Subtract paid claims first; a recoverable reduces net unpaid, not gross.
gross_unpaid <- ultimate - paid
collected <- 0
receivable <- recover - collected
net_unpaid <- gross_unpaid - receivable
net_paid <- paid - collected
net_ultimate <- ultimate - recover
event_development <- event_ultimate - event_paid - event_case
event_net_unpaid <- event_ultimate - event_paid - receivable
ordinary_unpaid <- gross_unpaid - (event_ultimate - event_paid)
print(list(net_paid = net_paid, net_ultimate = net_ultimate,
           event_development = event_development, event_net_unpaid = event_net_unpaid,
           ordinary_unpaid = ordinary_unpaid))

print(list(bf = bf, bf_unpaid = bf - paid))
print(list(
  gross_unpaid = gross_unpaid, recoverable = receivable,
  net_unpaid = net_unpaid
))

# sync:end risk-recovery
# sync:begin risk-cash
# Nominal scenario cash, not an accounting or regulatory valuation.
opening_cash <- 1000
other_liability <- 300
# Compare assets and liabilities at the same valuation date before applying
# stresses.
opening_surplus <- opening_cash + receivable - gross_unpaid - other_liability
print(list(opening_surplus = opening_surplus))
# For the recovery shortfall, hold future cost and stress fixed.
cash_scenario <- function(
  net_rate, future_cost, stress_increment, recovery_cash = receivable
) {
  premium <- net_rate * 1000 / 1000 # 1,000 policy-years, pounds to £000
  expenses <- premium * .25
  base <- opening_cash - gross_unpaid + recovery_cash + premium -
    expenses - future_cost
  stress <- base - stress_increment
  tibble(
    premium = premium, expenses = expenses, base_cash = base,
    stressed_cash = stress, stressed_surplus = stress - other_liability
  )
}
# Use the earlier pricing inputs for this frozen snapshot.
ordinary_cost <- 315
treaty_cost <- 110
retained_mean <- 110
higher_mean <- 121
worst_retained <- 200
base_cost <- ordinary_cost + retained_mean + treaty_cost
base_stress <- worst_retained - retained_mean
base <- cash_scenario(base_cost / .70, base_cost, base_stress)

reduced_receipt <- 120
shortfall <- cash_scenario(base_cost / .70, base_cost, base_stress, reduced_receipt)
reduced_net_unpaid <- gross_unpaid - reduced_receipt
lost_receipt <- receivable - reduced_receipt
print(list(reduced_net_unpaid = reduced_net_unpaid, lost_receipt = lost_receipt))

higher_cost <- ordinary_cost + higher_mean + treaty_cost
higher_stress <- worst_retained - higher_mean
higher <- cash_scenario(higher_cost / .70, higher_cost, higher_stress)

scenarios <- bind_rows(
  base = base, shortfall = shortfall,
  higher = higher, .id = "scenario"
)

print("Cash scenarios (£000):")
print(as.data.frame(scenarios))
cat("Costs and incremental stresses (£000):", base_cost, base_stress, higher_cost, higher_stress, "\n")

# Management trigger is hypothetical and applies to stressed closing surplus.
trigger <- 580
trigger_margins <- scenarios |> transmute(scenario, margin = stressed_surplus - trigger)
print(trigger_margins)
print(list(
  trigger_above = base$stressed_surplus - trigger,
  trigger_below = trigger - shortfall$stressed_surplus
))

# Fixed checks for the original historical allocation and cash scenarios.
stopifnot(event_development == 50)
stopifnot(
  gross_unpaid == 200, recover == 150, receivable == 150, net_unpaid == 50,
  abs(bf - 1825 / 3) < 1e-8, abs(bf - paid - 625 / 3) < 1e-8
)
stopifnot(
  opening_surplus == 650,
  all(abs(unlist(base, use.names = FALSE) -
    c(
      5350 / 7, 2675 / 14, 13835 / 14, 12575 / 14,
      8375 / 14
    )) < 1e-8)
)
stopifnot(
  reduced_net_unpaid == 80,
  abs(shortfall$stressed_surplus -
        (base$stressed_surplus - 30)) < 1e-8
)
higher_targets <- c(780, 195, 989, 910, 610)
stopifnot(all(abs(unlist(higher, use.names = FALSE) - higher_targets) < 1e-8))
stopifnot(scenarios$stressed_surplus[scenarios$scenario == "shortfall"] <
            scenarios$stressed_surplus[scenarios$scenario == "base"])
stopifnot(
  base$stressed_surplus > trigger, shortfall$stressed_surplus < trigger,
  abs(base$stressed_surplus - trigger - 255 / 14) < 1e-8,
  abs(trigger - shortfall$stressed_surplus - 165 / 14) < 1e-8
)

# sync:end risk-cash
# sync:begin risk-liquidity
# Separate liquidity vignette, not a component of the preceding cash scenario.
claim_date <- as.Date("2025-06-01")
maturity_date <- as.Date("2025-07-01")
liquid_cash <- 20
claim_due <- 50
maturing_asset <- 100

stopifnot(claim_date < maturity_date, maturing_asset > claim_due)
liquidity_gap <- max(claim_due - liquid_cash, 0)
sale_fraction <- .98
sale_principal <- liquidity_gap / sale_fraction

sale_proceeds <- sale_principal * sale_fraction
sale_discount <- sale_principal - sale_proceeds
print(list(proceeds = sale_proceeds, discount = sale_discount))
print(list(liquidity_gap = liquidity_gap, sale_principal = sale_principal))

stopifnot(
  liquidity_gap == 30, abs(sale_principal - 1500 / 49) < 1e-8,
  abs(sale_principal * sale_fraction - liquidity_gap) < 1e-8,
  abs(sale_principal - liquidity_gap - 30 / 49) < 1e-8
)

# Separate time-value and remaining-coverage illustrations, not IFRS 17
# measures.
pv <- 100 / 1.05
future_premium <- 90
future_cost <- 100

print(list(pv = pv, gap = future_cost - future_premium))

stopifnot(abs(pv - 2000 / 21) < 1e-8, future_cost - future_premium == 10)
# sync:end risk-liquidity
