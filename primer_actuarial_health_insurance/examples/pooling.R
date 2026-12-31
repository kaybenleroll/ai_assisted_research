# sync:begin pooling
library(tibble)

# Each person's marginal probability and benefit are unchanged.
probability <- 0.10
benefit <- 100
scenarios <- tibble(
  assumption = c("Independent claims", "Shared shock"),
  both_claim = c(probability^2, probability),
  expected_total = rep(2 * probability * benefit, 2),
  maximum_total = rep(2 * benefit, 2)
)
print(as.data.frame(scenarios), row.names = FALSE)
# sync:end pooling

# The expected cost also follows from each possible aggregate payment.
stopifnot(
  abs(2 * probability * (1 - probability) * benefit +
        probability^2 * 2 * benefit - 20) < 1e-10,
  probability * 2 * benefit == 20,
  abs(scenarios$both_claim[1] - 0.01) < 1e-10,
  scenarios$both_claim[2] == 0.10
)

stopifnot(all(scenarios$expected_total == 20), all(scenarios$maximum_total == 200))
