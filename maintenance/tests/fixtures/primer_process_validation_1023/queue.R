library(dplyr)

arrival_rate <- 8
service_rates <- tibble(service_rate = c(9, 10, 12))

# Compare the same arrival rate with three service capacities.
comparison <- service_rates |>
  mutate(
    utilisation = arrival_rate / service_rate,
    wait_minutes = 60 * arrival_rate / (service_rate * (service_rate - arrival_rate))
  )
print(comparison)

# Advance each arrival and its service start through the queue.
set.seed(2026)
arrivals <- cumsum(rexp(110000, arrival_rate))
services <- rexp(110000, 10)
departure <- 0
waits <- numeric(length(arrivals))
for (i in seq_along(arrivals)) {
  start <- max(arrivals[i], departure)
  waits[i] <- start - arrivals[i]
  departure <- start + services[i]
}
cat('Simulated mean wait (minutes):', 60 * mean(waits[10001:110000]), '\n')
