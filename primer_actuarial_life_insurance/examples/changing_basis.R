library(dplyr)

# Synthetic conditional annual mortality, indexed by policy year.
rates <- c(
  0.005, 0.006, 0.007, 0.008, 0.009,
  0.010, 0.011, 0.012, 0.013, 0.014
)
benefit <- 100000
expense <- 20
allowance <- 10
issue_q <- 0.01
v <- 1 / 1.03
# Earlier years' survival determines each year's opening exposure.
schedule <- tibble(year = seq_along(rates), q = rates) |>
  mutate(
    survival = lag(cumprod(1 - q), default = 1),
    death = survival * q,
    premium_discount = v ^ (year - 1),
    claim_discount = v ^ year,
    benefit_pv = benefit * death * claim_discount,
    premium_factor = survival * premium_discount
  )

# The post-term bound uses survival through the final year.
survival <- prod(1 - schedule$q)

benefit_value <- sum(schedule$benefit_pv)
annuity_factor <- sum(schedule$premium_factor)
net <- benefit_value / annuity_factor
premium <- net + expense + allowance

# Keep the original premium in force; exclude the £10 allowance from outgo.
# Each reserve depends on the next year, so calculate backwards recursively.
original_premium <- benefit * issue_q * v + expense + allowance
reserve <- 0
for (q in rev(schedule$q[schedule$year > 5])) {
  reserve <- benefit * q * v + (1 - q) * v * reserve - original_premium + expense
}

baseline_reserve <- 0
for (year in 1:5) {
  baseline_reserve <- benefit * issue_q * v +
    (1 - issue_q) * v * baseline_reserve - original_premium + expense
}
cat(sprintf("baseline V5=%.6f\n", baseline_reserve))
cat(sprintf("original gross=%.6f\n", original_premium))

# Earliest post-term payment is year eleven, with non-negative interest.
tail_bound <- benefit * survival * v ^ 11
print(as.data.frame(schedule), digits = 9)
cat(sprintf("benefit=%.6f factor=%.6f\n", benefit_value, annuity_factor))
cat(sprintf("net=%.6f gross=%.6f\n", net, premium))
cat(sprintf("fixed-premium V5=%.6f survival10=%.9f\n", reserve, survival))
cat(sprintf("tail_bound=%.6f\n", tail_bound))
cat("Whole-life benefit EPV bounds (£):",
    benefit_value, benefit_value + tail_bound, "\n")
stopifnot(abs(schedule$death[schedule$year == 2] - 0.995 * 0.006) < 1e-12)
stopifnot(tail_bound >= 0, tail_bound <= benefit * v ^ 11)

# Benchmarks from an independent high-precision forward cash-flow sum.
stopifnot(abs(benefit_value - 7585.969901372861) < 1e-8)
stopifnot(abs(annuity_factor - 8.508386798082586) < 1e-10)
stopifnot(abs(net - 891.587333932962) < 1e-8)
stopifnot(abs(reserve - 813.633900851941) < 1e-8)
stopifnot(abs(survival - 0.908921839353909) < 1e-12)
stopifnot(abs(tail_bound - 65662.44755145461) < 1e-8)
