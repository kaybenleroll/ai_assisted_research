library(dplyr)

# Compare immediate surrender payments with the remaining obligations.
exercise <- tibble(fraction = c(0.2, 0.6)) |>
  mutate(
    surrendered = 1000 * fraction, continuing = 1000 - surrendered,
    surrender = surrendered * 500, continuation = continuing * 650,
    total = surrender + continuation
  )

# Isolate one adverse future-service change in an accounting group.
bridge <- tibble(adverse_change = c(30000, 120000)) |>
  mutate(
    closing_csm = pmax(100000 - adverse_change, 0),
    loss = pmax(adverse_change - 100000, 0),
    fulfilment = 500000 + adverse_change,
    liability = fulfilment + closing_csm,
    liability_change = liability - (500000 + 100000)
  )

# Compare expected claims before and after the mortality revision.
claims <- tibble(mortality = c(0.01, 0.015)) |>
  mutate(
    gross = 1000 * mortality * 100000,
    recovery = 0.4 * gross,
    retained = gross - recovery
  )

print(as.data.frame(exercise))
print(as.data.frame(bridge))
print(claims)

# Compare named rows even if the scenario order changes.
low <- filter(exercise, fraction == 0.2)
high <- filter(exercise, fraction == 0.6)
change <- high - low
base <- filter(claims, mortality == 0.01)
revised <- filter(claims, mortality == 0.015)
claim_change <- revised - base
print(change[c("surrender", "continuation", "total")])
print(claim_change)
cat("Undiscounted cash-flow change (£):", -claim_change$retained, "\n")
stopifnot(change$surrender == 200000, change$total == -60000,
          claim_change$gross == 500000, claim_change$retained == 300000)

# Hand checks for the three independent scenarios.
stopifnot(low$total == 620000, high$total == 560000)
stopifnot(all(arrange(bridge, adverse_change)$loss == c(0, 20000)))
stopifnot(base$retained == 600000, revised$retained == 900000)
