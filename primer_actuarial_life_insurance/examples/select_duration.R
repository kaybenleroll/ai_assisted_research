library(dplyr)

# Each row represents 500 policies at the start of an observation year.
experience <- tibble(
  duration = c("early select", "later ultimate"),
  exposure = c(500, 500),
  reference_rate = c(0.01, 0.02),
  observed_deaths = c(10, 10)
)

# Apply each duration-specific reference rate to its exposed policies.
experience <- experience |>
  mutate(expected_deaths = exposure * reference_rate)

# Fit one aggregate multiplier, then inspect the residual by duration.
multiplier <- sum(experience$observed_deaths) / sum(experience$expected_deaths)

experience <- experience |>
  mutate(
    flat_adjusted_expected = expected_deaths * multiplier,
    observed_minus_adjusted = observed_deaths - flat_adjusted_expected
  )

print(experience, n = 2)
cat(sprintf("Aggregate multiplier: %.6f\n", multiplier))

# Independent hand benchmarks: 20/15, 10 - 20/3, and 10 - 40/3.
stopifnot(abs(multiplier - 4 / 3) < 1e-12)
stopifnot(abs(experience$observed_minus_adjusted[1] - 10 / 3) < 1e-12)
stopifnot(abs(experience$observed_minus_adjusted[2] + 10 / 3) < 1e-12)
