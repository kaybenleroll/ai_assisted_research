# sync:begin legacy-aggregate
# Two independent claim indicators and independent severities of 100 or 300.
sizes <- c(100, 300)
expected_severity <- mean(sizes)
count_masses <- dbinom(0:2, 2, 0.5)
expected_count <- sum((0:2) * count_masses)
print(list(count_masses = count_masses, expected_count = expected_count,
           expected_severity = expected_severity))
outcomes <- expand.grid(n1 = 0:1, n2 = 0:1, s1 = sizes, s2 = sizes)
losses <- outcomes$n1 * outcomes$s1 + outcomes$n2 * outcomes$s2

print(list(aggregate_loss_outcomes = sort(losses), mean_loss = mean(losses)))

loss_counts <- vapply(
  c(0, 100, 200, 300, 400, 600),
  function(x) sum(losses == x), integer(1)
)
exceedance <- mean(losses > 300)
print(list(allocations = table(losses), exceedance = exceedance))
stopifnot(abs(mean(losses) - expected_count * expected_severity) < 1e-10)
fixed <- expand.grid(n1 = 0:1, n2 = 0:1)
fixed_losses <- expected_severity * (fixed$n1 + fixed$n2)

fixed_exceedance <- mean(fixed_losses > 300)
print(list(fixed_severity = expected_severity, fixed_mean = mean(fixed_losses),
           fixed_exceedance = fixed_exceedance))

# Seeded simulation estimates the enumerated probability; not model validation.
set.seed(417)
trials <- 16000
sim <- replicate(
  trials,
  sum(sample(sizes, 2, replace = TRUE) *
        sample(0:1, 2, replace = TRUE)) > 300
)
simulated <- mean(sim)

print(list(simulated_exceedance_probability = simulated))

stopifnot(all(loss_counts == c(4, 4, 1, 4, 2, 1)),
          mean(losses) == 200, sum(losses > 300) == 3)
stopifnot(mean(fixed_losses) == 200, sum(fixed_losses > 300) == 1)
stopifnot(abs(simulated - exceedance) < .02)

# Chosen credibility weight: no claim that either hypothetical group truth is
# known.
# The stipulated weight combines own and complementary experience; it is not
# estimated here.
own <- 600
complement <- 400
weight <- .25
blend <- weight * own + (1 - weight) * complement

print(list(credibility_blend = blend, bias_if_own_true = blend - own,
           bias_if_complement_true = blend - complement))

stopifnot(blend == 450, blend - own == -150, blend - complement == 50)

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
short_days <- as.numeric(mid - start)
exposure <- 1 + short_days / days
loss <- 300
earned_cost <- loss / exposure
count_cost <- loss / 2
print(list(covered_days = c(days, short_days)))
cat(sprintf("Loss per earned year and per contract (£): %.2f %.2f\n",
            earned_cost, count_cost))

print(list(earned_exposure_policy_years = exposure))

stopifnot(
  days == 366, as.numeric(mid - start) == 182,
  abs(exposure - 274 / 183) < 1e-12,
  abs(earned_cost - 27450 / 137) < 1e-10, count_cost == 150
)

# Equal earned policy-years under explicitly observed rates, not equal calendar
# time.
# On-levelling changes premium to a common rate, not earned exposure.
periods <- tibble(counts = c(500, 500), rates = c(630, 770)) |>
  mutate(earned_premium = counts * rates, on_level_premium = counts * last(rates))
counts <- periods$counts
rates <- periods$rates
old_premium <- sum(periods$earned_premium)
on_level <- sum(periods$on_level_premium)

on_level_factor <- on_level / old_premium
print(periods)
cat("On-level factor:", on_level_factor, "\n")
print(list(earned_premium = old_premium, on_level_premium = on_level))

stopifnot(
  all(counts * rates == c(315000, 385000)), old_premium == 700000,
  on_level == 770000, abs(on_level_factor - 1.1) < 1e-10
)

# sync:end legacy-exposure

# sync:begin legacy-reserve
# 2024 total broad IBNR: stipulated components, not inferred from triangle.
pure_ibnr <- 0
ibner <- 100000

print(list(pure_ibnr = pure_ibnr, ibner = ibner, broad_ibnr = pure_ibnr + ibner))

stopifnot(pure_ibnr + ibner == 100000)

# Counterfactual delay removes 20 identical C1 claims from the snapshot.
valuation <- as.Date("2024-12-31")

# (claim count, report date, payment date); £4,000 paid and £1,000 case each.
original <- tibble(
  n = 100, report = as.Date("2024-03-05"),
  payment = as.Date("2024-06-01")
)
moved <- 20
delayed <- tibble(
  n = c(original$n - moved, moved), report = as.Date(c("2024-03-05", "2025-01-10")),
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

original_totals <- dated_snapshot(original)
delayed_totals <- dated_snapshot(delayed)
moved_paid <- original_totals$paid - delayed_totals$paid
moved_case <- original_totals$incurred - delayed_totals$incurred - moved_paid
print(list(original = original_totals, delayed = delayed_totals,
           moved_paid = moved_paid, moved_case = moved_case))
paid <- delayed_totals$paid
incurred <- delayed_totals$incurred
prior <- 650000
old_cdf <- 1.2
revised_cdf <- 1.5
old_chain <- incurred * old_cdf
old_bf <- incurred + prior * (1 - 1 / old_cdf)
new_chain <- incurred * revised_cdf
new_bf <- incurred + prior * (1 - 1 / revised_cdf)

increase <- new_chain - old_chain
print(list(old_chain = old_chain, old_bf = old_bf,
           new_chain = new_chain, new_bf = new_bf, increase = increase))
print(list(
  old_chain_unpaid = old_chain - paid, old_bf_unpaid = old_bf - paid,
  new_chain_unpaid = new_chain - paid, new_bf_unpaid = new_bf - paid
))

# Fixed checks on the original displacement and reserve results.
stopifnot(moved_paid == 80000, moved_case == 20000)
stopifnot(
  all(unlist(dated_snapshot(original), use.names = FALSE) == c(400000, 500000)),
  all(unlist(dated_snapshot(delayed), use.names = FALSE) == c(320000, 400000))
)
stopifnot(
  abs(old_chain - paid - 160000) < 1e-8, abs(old_bf - paid - 565000 / 3) < 1e-8,
  abs(new_chain - paid - 280000) < 1e-8, abs(new_bf - paid - 890000 / 3) < 1e-8,
  abs(increase - 120000) < 1e-8
)
# sync:end legacy-reserve
