# sync:begin transfer-decision
library(dplyr)
library(tibble)

# Expected counts and benefits are hypothetical, for one month.
member_months <- 40
cat(sprintf("Covered exposure: %d member-months\n", member_months))
services <- tibble(service = c("visit", "admission"),
                   expected_count = c(8, 0.5), benefit = c(68, 1684)) |>
  mutate(expected_cost = expected_count * benefit)
expected <- sum(services$expected_cost)
paid <- 800
completion <- tibble(scenario = c("historical", "delay"),
                     fraction_paid = c(0.80, 0.55)) |>
  mutate(estimated_ultimate = paid / fraction_paid,
         difference_from_expected = estimated_ultimate - expected)
cat("Expected benefits by service\n")
print(as.data.frame(services), row.names = FALSE)
cat("Alternative estimates from the same paid cash\n")
print(as.data.frame(completion), row.names = FALSE)
# sync:end transfer-decision

# Check that both estimates reproduce the same observed cash.
implied_cash <- completion$estimated_ultimate * completion$fraction_paid
stopifnot(
  expected == 8 * 68 + 0.5 * 1684, expected == 1386,
  setequal(completion$scenario, c("historical", "delay")),
  completion$estimated_ultimate[completion$scenario == "historical"] == 1000,
  length(implied_cash) == 2, all(abs(implied_cash - paid) < 1e-8),
  round(completion$estimated_ultimate[completion$scenario == "delay"], 2) == 1454.55
)

stopifnot(member_months == 40)
