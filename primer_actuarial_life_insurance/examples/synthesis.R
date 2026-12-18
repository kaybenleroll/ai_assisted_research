library(dplyr)

# Compare immediate surrender payments with the remaining obligations.
exercise <- tibble(fraction = c(0.2, 0.6)) |>
  mutate(
    surrender = 1000 * fraction * 500,
    continuation = 1000 * (1 - fraction) * 650,
    total = surrender + continuation
  )

# Isolate one adverse future-service change in an accounting group.
bridge <- tibble(adverse_change = c(30000, 120000)) |>
  mutate(
    closing_csm = pmax(100000 - adverse_change, 0),
    loss = pmax(adverse_change - 100000, 0),
    liability = 500000 + adverse_change + closing_csm
  )

# Compare expected claims before and after the mortality revision.
claims <- tibble(mortality = c(0.01, 0.015)) |>
  mutate(
    gross = 1000 * mortality * 100000,
    recovery = 0.4 * gross,
    retained = gross - recovery
  )

print(exercise)
print(bridge)
print(claims)

# Hand checks for the three independent scenarios.
stopifnot(all(exercise$total == c(620000, 560000)))
stopifnot(all(bridge$loss == c(0, 20000)))
stopifnot(all(claims$retained == c(600000, 900000)))
