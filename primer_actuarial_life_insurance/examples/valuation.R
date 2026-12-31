library(dplyr)

# All amounts are per policy, except probabilities and discount factors.
q <- 0.01
p <- 1 - q
i <- 0.03
benefit <- 100000
expense <- 20
allowance <- 10
v <- 1 / (1 + i)

table <- tibble(year = 1:10) |>
  mutate(
    survival_start = p ^ (year - 1),
    death_probability = survival_start * q,
    discount = v ^ year,
    benefit_pv = benefit * death_probability * discount,
    premium_pv = survival_start * v ^ (year - 1)
  )

benefit_value <- sum(table$benefit_pv)
premium_factor <- sum(table$premium_pv)
net <- benefit_value / premium_factor
premium <- net + expense + allowance

# R index t + 1 holds V_t; work backwards from the end of cover.
reserves <- numeric(11)
for (t in 9:0) {
  reserves[t + 1] <- benefit * q * v + p * reserves[t + 2] * v -
    premium + expense
}

table <- table |>
  mutate(reserve_before = reserves[1:10], reserve_next = reserves[2:11])
left <- (reserves[5] + premium - expense) * (1 + i)
right <- benefit * q + p * reserves[6]

print(table, n = 10, width = Inf)
cat(sprintf(
  "B=%.6f a=%.6f net=%.6f gross=%.6f\n",
  benefit_value, premium_factor, net, premium
))
cat(sprintf("V0=%.6f V4=%.6f V5=%.6f\n", reserves[1], reserves[5], reserves[6]))
cat(sprintf("rollforward=%.6f=%.6f\n", left, right))
# Revalue the remaining five years at 2% mortality, keeping the premium.
stress_q <- 0.02
stress_p <- 1 - stress_q
stress_reserve <- 0
for (t in 9:5) {
  stress_reserve <- benefit * stress_q * v + stress_p * stress_reserve * v -
    premium + expense
}

# Accumulate matched-basis historical cash flows per surviving policy.
retrospective <- 0
for (t in 0:3) {
  retrospective <- (
    (retrospective + premium - expense - allowance) * (1 + i) - benefit * q
  ) / p
}
matched_prospective <- reserves[5] + allowance * sum((p * v) ^ (0:5))
stress_increase <- stress_reserve - reserves[6]
matched_v5 <- reserves[6] + allowance * sum((p * v) ^ (0:4))
cat(sprintf("V5 increase=%.6f; matched prospective V5=%.6f\n",
            stress_increase, matched_v5))
cat(sprintf("stress q=%.2f%% fixed premium=%.6f V5=%.6f\n",
            100 * stress_q, premium, stress_reserve))
cat(sprintf(
  "matched retrospective V4=%.6f prospective V4=%.6f\n",
  retrospective, matched_prospective
))
# Diagnose the missing start-of-year premium in the time-four roll-forward.
omitted_left <- (reserves[5] - expense) * (1 + i)
expected_right <- benefit * q + p * reserves[6]
omitted_gap <- expected_right - omitted_left
cat(sprintf(
  "omitted premium: left=%.6f right=%.6f\n", omitted_left, expected_right
))
cat(sprintf("gap=%.6f\n", omitted_gap))

# Competing exits: a lapse pays nothing and carries no future reserve.
lapse <- 0.02
surrender_payment <- 0
continuation <- 1 - q - lapse
lapse_reserves <- setNames(numeric(7), 4:10)
for (t in 9:4) {
  lapse_reserves[as.character(t)] <-
    (benefit * q + lapse * surrender_payment +
       continuation * lapse_reserves[as.character(t + 1)]) * v - premium + expense
}
lapse_left <- (lapse_reserves[["4"]] + premium - expense) * (1 + i)
continuing_value <- continuation * lapse_reserves[["5"]]
lapse_right <- benefit * q + lapse * surrender_payment + continuing_value
print(list(continuation = continuation, V4 = lapse_reserves[["4"]],
           V5 = lapse_reserves[["5"]], continuing_value = continuing_value,
           lapse_payment = lapse * surrender_payment,
           left = lapse_left, right = lapse_right,
           no_lapse_survivor = p * reserves[6]))
stopifnot(abs(lapse_left - lapse_right) < 1e-8,
          abs(lapse_reserves[["4"]] + 51.911839) < 1e-6,
          abs(lapse_reserves[["5"]] + 44.504323) < 1e-6)

stopifnot(abs(left - right) < 1e-8)
stopifnot(abs(net - benefit * q * v) < 1e-8)
stopifnot(abs(reserves[1] + allowance * premium_factor) < 1e-8)
stopifnot(abs(stress_reserve - 4360.023989915428) < 1e-8)
stopifnot(abs(retrospective - matched_prospective) < 1e-8)
# Independent Decimal forward-sum targets, rounded only at the end.
stopifnot(abs(omitted_left - (-76.701770346)) < 1e-7)
stopifnot(abs(expected_right - 954.198229655) < 1e-7)
stopifnot(abs(omitted_gap - 1030.9) < 1e-7)
