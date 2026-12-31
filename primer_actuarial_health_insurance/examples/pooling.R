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

# The concentration comparison concerns the chance of paying both benefits.
joint <- setNames(scenarios$both_claim, scenarios$assumption)
per_person <- probability * benefit
multiple <- joint[["Shared shock"]] / joint[["Independent claims"]]
cat(sprintf("Expected benefit per person: %.2f\n", per_person))
cat(sprintf("Likelihood of paying both benefits under a shared shock: %g times as high\n",
            multiple))
# Given one claim, the second is certain under a shared shock.
stopifnot(abs(multiple * probability - 1) < 1e-10,
          all(scenarios$expected_total == 2 * per_person))

# The expected cost also follows from each possible aggregate payment.
stopifnot(
  abs(2 * probability * (1 - probability) * benefit +
        probability^2 * 2 * benefit - 20) < 1e-10,
  probability * 2 * benefit == 20,
  abs(scenarios$both_claim[1] - 0.01) < 1e-10,
  scenarios$both_claim[2] == 0.10
)

stopifnot(all(scenarios$expected_total == 20), all(scenarios$maximum_total == 200))
