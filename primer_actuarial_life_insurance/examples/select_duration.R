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

experience <- experience |> mutate(observed_rate = observed_deaths / exposure)
early <- filter(experience, duration == "early select")
later <- filter(experience, duration == "later ultimate")
slope <- later$reference_rate / early$reference_rate
print(list(opening = sum(experience$exposure),
           expected = sum(experience$expected_deaths),
           observed = sum(experience$observed_deaths),
           adjusted = sum(experience$flat_adjusted_expected), slope = slope))
print(as.data.frame(experience), digits = 9)
cat(sprintf("Aggregate multiplier: %.6f\n", multiplier))

# Separate monitoring examples. Keep the study size fixed when changing tolerance.
expected_events <- 384.16
local_rate <- 0.012
external_rate <- 0.01
for (tolerance in c(0.05, 0.025)) {
  threshold <- (1.96 / tolerance)^2
  weight <- min(1, sqrt(expected_events / threshold))
  blend <- weight * local_rate + (1 - weight) * external_rate
  print(list(tolerance = tolerance, threshold = threshold,
             weight = weight, blend = blend))
}

# Convert the illustrative central rate under a constant force.
force <- 0.01
steps <- 12
lives <- 100000
monthly_survival <- (1 - force / steps)^steps
annual_survival <- exp(-force)
annual_death <- 1 - annual_survival
survivors <- lives * annual_survival
deaths <- lives * annual_death
print(list(monthly_survival = monthly_survival, annual_survival = annual_survival,
           annual_death = annual_death, deaths = deaths, survivors = survivors))

# Separate opening cohort, with no person-year conversion.
opening <- 800
lapses <- 24
expected_rate <- 0.04
observed_rate <- lapses / opening
expected_lapses <- opening * expected_rate
actual_to_expected <- lapses / expected_lapses
print(list(observed_rate = observed_rate, expected_lapses = expected_lapses,
           actual_to_expected = actual_to_expected))

# Independent hand benchmarks: 20/15, 10 - 20/3, and 10 - 40/3.
stopifnot(abs(multiplier - 4 / 3) < 1e-12)
stopifnot(slope == 2, all(experience$observed_rate == 0.02),
          abs(threshold - 6146.56) < 1e-8, weight == 0.25,
          abs(blend - 0.0105) < 1e-12,
          abs(survivors - 99004.9833749168) < 1e-8,
          expected_lapses == 32, actual_to_expected == 0.75)
stopifnot(abs(early$observed_minus_adjusted - 10 / 3) < 1e-12)
stopifnot(abs(later$observed_minus_adjusted + 10 / 3) < 1e-12)
