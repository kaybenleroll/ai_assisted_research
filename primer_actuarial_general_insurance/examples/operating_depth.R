# Mix costs and rates in £ per earned policy-year. Reserves in £000.

# Portfolio mix and reserving method can change the aggregate for different
# reasons.

library(dplyr)
library(tibble)
segments <- tibble(
  segment = c("A", "B"), old_weight = c(.8, .2),
  new_weight = c(.2, .8), cost = c(100, 300),
  rate = c(150, 350)
)
segments <- segments |> mutate(future_cost = cost * 1.05)
print(segments)
summary <- segments |>
  summarise(
    old_cost = sum(old_weight * cost), new_cost = sum(new_weight * cost),
    old_rate = sum(old_weight * rate), new_rate = sum(new_weight * rate),
    future_cost = sum(new_weight * future_cost)
  )
old_weights <- segments$old_weight
new_weights <- segments$new_weight
costs <- segments$cost
average <- function(weights, values) sum(weights * values)
old_cost <- summary$old_cost
new_cost <- summary$new_cost
old_rate <- summary$old_rate
new_rate <- summary$new_rate
# Trend the new mix cost before loading for expenses and margin.
future_cost <- summary$future_cost
indication <- future_cost / .75
change <- indication / new_rate - 1

print("Mix costs and rates (£ per earned policy-year), proportional change:")
print(list(
  old_cost = old_cost, new_cost = new_cost, old_rate = old_rate,
  new_rate = new_rate, future_cost = future_cost, indication = indication,
  change = change, ratio_change = (future_cost / new_rate) / .75 - 1,
  reverse_cost = c(new_cost, old_cost), reverse_rate = c(new_rate, old_rate)
))

stopifnot(
  all(segments$future_cost == c(105, 315)),
  all(c(old_cost, new_cost, old_rate, new_rate, future_cost) ==
        c(140, 260, 190, 310, 273)),
  indication == 364, abs(change - 54 / 310) < 1e-12,
  average(new_weights, costs) == 260,
  average(old_weights, costs) == 140,
  abs((future_cost / new_rate) / .75 - 1 - change) < 1e-12
)

# Separately, compare paid and incurred development for the same cohort.
older <- tibble(
  age = c(12, 24), paid = c(40, 80),
  incurred = c(80, 100)
)
paid <- 30
incurred <- 90
prior <- 100
# Paid and incurred development can imply different ultimates; neither is
# automatically selected.
age_12 <- older |> filter(age == 12)
age_24 <- older |> filter(age == 24)
paid_factor <- age_24$paid / age_12$paid
incurred_factor <- age_24$incurred / age_12$incurred
# Assume the older cohort pays its outstanding 20 after age 24.
paid_tail <- age_24$incurred / age_24$paid
paid_at_24 <- paid * paid_factor
paid_ultimate <- paid_at_24 * paid_tail
older_case <- age_24$incurred - age_24$paid
print(list(paid_factor = paid_factor, incurred_factor = incurred_factor,
           older_case = older_case, incurred_tail = 1,
           incurred_if_released = age_24$incurred - older_case))
print(list(paid_at_24 = paid_at_24, paid_tail = paid_tail))
incurred_ultimate <- incurred * incurred_factor
case <- incurred - paid
emerged <- 1 / incurred_factor
prior_unemerged <- prior * (1 - emerged)
bf_ultimate <- incurred + prior_unemerged
revised_ultimate <- incurred * 1.20

print(list(
  paid_ultimate = paid_ultimate, incurred_ultimate = incurred_ultimate,
  bf_ultimate = bf_ultimate, revised_ultimate = revised_ultimate,
  current_case = case, implied_ibnr = paid_ultimate - incurred,
  emerged = emerged, prior_unemerged = prior_unemerged,
  paid_unpaid = paid_ultimate - paid, incurred_unpaid = incurred_ultimate - paid,
  bf_unpaid = bf_ultimate - paid, revised_unpaid = revised_ultimate - paid
))

stopifnot(
  paid_at_24 == 60, paid_tail == 1.25, older_case == 20,
  paid_ultimate - incurred == -15
)
stopifnot(
  paid_factor == 2, incurred_factor == 1.25,
  all(c(
    case, paid_ultimate, incurred_ultimate, bf_ultimate,
    revised_ultimate
  ) == c(60, 75, 112.5, 110, 108)),
  all(c(
    paid_ultimate, incurred_ultimate, bf_ultimate,
    revised_ultimate
  ) - paid == c(45, 82.5, 80, 78)),
  paid_ultimate - paid < case
) # investigate, do not automatically select
