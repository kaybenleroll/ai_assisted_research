# sync:begin legacy-aggregate
# Two independent claim indicators and independent severities of 100 or 300.
outcomes <- expand.grid(n1 = 0:1, n2 = 0:1, s1 = c(100, 300), s2 = c(100, 300))
losses <- outcomes$n1 * outcomes$s1 + outcomes$n2 * outcomes$s2

print(list(aggregate_loss_outcomes = sort(losses), mean_loss = mean(losses)))

loss_counts <- vapply(
  c(0, 100, 200, 300, 400, 600),
  function(x) sum(losses == x), integer(1)
)
stopifnot(all(loss_counts == c(4, 4, 1, 4, 2, 1)),
          mean(losses) == 200, sum(losses > 300) == 3)
fixed <- expand.grid(n1 = 0:1, n2 = 0:1)
fixed_losses <- 200 * (fixed$n1 + fixed$n2)

stopifnot(mean(fixed_losses) == 200, sum(fixed_losses > 300) == 1)

# Seeded simulation estimates the enumerated probability; not model validation.
set.seed(417)
trials <- 16000
sim <- replicate(
  trials,
  sum(sample(c(100, 300), 2, replace = TRUE) *
        sample(0:1, 2, replace = TRUE)) > 300
)
simulated <- mean(sim)

print(list(simulated_exceedance_probability = simulated))

stopifnot(abs(simulated - 3 / 16) < .02)

# Chosen credibility weight: no claim that either hypothetical group truth is
# known.
# The stipulated weight combines own and complementary experience; it is not
# estimated here.
blend <- .25 * 600 + .75 * 400

print(list(credibility_blend = blend))

stopifnot(blend == 450, blend - 600 == -150, blend - 400 == 50)

# sync:end legacy-aggregate

# sync:begin legacy-exposure
# Synthetic micro-examples; monetary amounts in pounds unless stated.

# Each small case below isolates a distinct assumption; its results are not one
# forecast.

library(dplyr)
library(tibble)
start <- as.Date("2024-01-01")
end <- as.Date("2025-01-01")
mid <- as.Date("2024-07-01")
days <- as.numeric(end - start)
exposure <- 1 + as.numeric(mid - start) / days

print(list(earned_exposure_policy_years = exposure))

stopifnot(
  days == 366, as.numeric(mid - start) == 182,
  abs(exposure - 274 / 183) < 1e-12,
  abs(300 / exposure - 27450 / 137) < 1e-10, 300 / 2 == 150
)

# Equal earned policy-years under explicitly observed rates, not equal calendar
# time.
# On-levelling changes premium to a common rate, not earned exposure.
periods <- tibble(counts = c(500, 500), rates = c(630, 770)) |>
  mutate(earned_premium = counts * rates, on_level_premium = counts * 770)
counts <- periods$counts
rates <- periods$rates
old_premium <- sum(periods$earned_premium)
on_level <- sum(periods$on_level_premium)

print(list(earned_premium = old_premium, on_level_premium = on_level))

stopifnot(
  all(counts * rates == c(315000, 385000)), old_premium == 700000,
  on_level == 770000, abs(on_level / old_premium - 1.1) < 1e-10
)

# sync:end legacy-exposure

# sync:begin legacy-reserve
# 2024 total broad IBNR: stipulated components, not inferred from triangle.
pure_ibnr <- 0
ibner <- 100000

print(list(broad_ibnr = pure_ibnr + ibner))

stopifnot(pure_ibnr + ibner == 100000)

# Counterfactual delay removes 20 identical C1 claims from the snapshot.
valuation <- as.Date("2024-12-31")

# (claim count, report date, payment date); £4,000 paid and £1,000 case each.
original <- tibble(
  n = 100, report = as.Date("2024-03-05"),
  payment = as.Date("2024-06-01")
)
delayed <- tibble(
  n = c(80, 20), report = as.Date(c("2024-03-05", "2025-01-10")),
  payment = as.Date(c("2024-06-01", "2025-02-01"))
)
dated_snapshot <- function(rows) {
  rows |>
    filter(report <= valuation) |>
    summarise(
      paid = sum(n * 4000 * (payment <= valuation)),
      incurred = paid + sum(n) * 1000
    )
}

print(list(original = dated_snapshot(original),
           delayed = dated_snapshot(delayed)))

stopifnot(
  all(unlist(dated_snapshot(original), use.names = FALSE) == c(400000, 500000)),
  all(unlist(dated_snapshot(delayed), use.names = FALSE) == c(320000, 400000))
)
delayed_totals <- dated_snapshot(delayed)
paid <- delayed_totals$paid
incurred <- delayed_totals$incurred
prior <- 650000
old_cdf <- 1.2
revised_cdf <- 1.5
old_chain <- incurred * old_cdf
old_bf <- incurred + prior * (1 - 1 / old_cdf)
new_chain <- incurred * revised_cdf
new_bf <- incurred + prior * (1 - 1 / revised_cdf)

print(list(
  old_chain_unpaid = old_chain - paid, old_bf_unpaid = old_bf - paid,
  new_chain_unpaid = new_chain - paid, new_bf_unpaid = new_bf - paid
))

stopifnot(
  abs(old_chain - paid - 160000) < 1e-8, abs(old_bf - paid - 565000 / 3) < 1e-8,
  abs(new_chain - paid - 280000) < 1e-8, abs(new_bf - paid - 890000 / 3) < 1e-8,
  abs(new_chain - old_chain - 120000) < 1e-8
)
# sync:end legacy-reserve
