# Mix, pricing and reserving diagnostic; money in £000 unless stated.
old_weights <- c(.8, .2); new_weights <- c(.2, .8)
costs <- c(100, 300); rates <- c(150, 350) # pounds per policy-year
average <- function(weights, values) sum(weights * values)
old_cost <- average(old_weights, costs); new_cost <- average(new_weights, costs)
old_rate <- average(old_weights, rates); new_rate <- average(new_weights, rates)
future_cost <- average(new_weights, costs * 1.05)
indication <- future_cost / .75; change <- indication / new_rate - 1
stopifnot(all(c(old_cost, new_cost, old_rate, new_rate, future_cost) ==
              c(140, 260, 190, 310, 273)),
          indication == 364, abs(change - 54 / 310) < 1e-12,
          average(new_weights, costs) == 260,
          average(old_weights, costs) == 140,
          abs((future_cost / new_rate) / .75 - 1 - change) < 1e-12)
older_paid <- c(40, 80); older_incurred <- c(80, 100)
paid <- 30; incurred <- 90; prior <- 100
paid_factor <- older_paid[2] / older_paid[1]
incurred_factor <- older_incurred[2] / older_incurred[1]
paid_ultimate <- paid * paid_factor; incurred_ultimate <- incurred * incurred_factor
case <- incurred - paid
bf_ultimate <- incurred + prior * (1 - 1 / incurred_factor)
revised_ultimate <- incurred * 1.20
stopifnot(paid_factor == 2, incurred_factor == 1.25,
          all(c(case, paid_ultimate, incurred_ultimate, bf_ultimate,
                revised_ultimate) == c(60, 60, 112.5, 110, 108)),
          all(c(paid_ultimate, incurred_ultimate, bf_ultimate,
                revised_ultimate) - paid == c(30, 82.5, 80, 78)),
          paid_ultimate - paid < case) # investigate, do not automatically select
print(list(old_cost = old_cost, new_cost = new_cost, old_rate = old_rate, new_rate = new_rate,
           future_cost = future_cost, indication = indication, change = change,
           paid = paid_ultimate, incurred = incurred_ultimate, bf = bf_ultimate, revised = revised_ultimate))
