# sync:begin pooling
library(tibble)

# Each of two people has a 10% chance of receiving a benefit of 100.
probability <- 0.10
benefit <- 100

# With independence, multiply the two claim probabilities. A single shock
# triggers both claims, so its probability alone governs the joint payment.
scenarios <- tribble(
  ~assumption,          ~both_claim,
  "Independent claims", probability^2,
  "Shared shock",       probability
)

# The total expectation adds individual expectations in either case.
scenarios$expected_total <- 2 * probability * benefit
scenarios$maximum_total <- 2 * benefit

cat("Probability of paying both benefits and total cost by assumption\n")
scenarios |> as.data.frame() |> print(row.names = FALSE)
# sync:end pooling

# The concentration comparison concerns the chance of paying both benefits.
joint <- setNames(scenarios$both_claim, scenarios$assumption)
per_person <- probability * benefit
multiple <- joint[["Shared shock"]] / joint[["Independent claims"]]

cat(sprintf("Expected benefit per person: %.2f\n", per_person))
cat(sprintf("Shared shock versus independence: both claim %g times as often\n", multiple))

# Given one claim, the second is certain under a shared shock.
stopifnot(abs(multiple * probability - 1) < 1e-10,
          all(scenarios$expected_total == 2 * per_person))

# The expected cost also follows from each possible aggregate payment.
stopifnot(
  abs(2 * probability * (1 - probability) * benefit +
        probability^2 * 2 * benefit - 20) < 1e-10,
  probability * 2 * benefit == 20,
  abs(joint[["Independent claims"]] - 0.01) < 1e-10,
  joint[["Shared shock"]] == 0.10
)

stopifnot(all(scenarios$expected_total == 20), all(scenarios$maximum_total == 200))
