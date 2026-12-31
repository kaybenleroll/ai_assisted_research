# sync:begin syllabus-foundations-compound
# Three synthetic decisions: compound risk, credibility and a treaty price.
library(dplyr)
library(tibble)

# Annual frequency and independent severity: pounds, not thousands.
frequency <- 2
severity <- c(100, 300)
expected_annual <- frequency * mean(severity)
second_moment <- mean(severity^2)
severity_variance <- second_moment - mean(severity)^2
cat("Severity mean, second moment and variance (£ and £²):",
    mean(severity), second_moment, severity_variance, "\n")
variance_annual <- frequency * second_moment
# The Poisson count has variance equal to its mean.
size_component <- frequency * mean((severity - mean(severity))^2)
count_component <- frequency * mean(severity)^2
cat("Severity and count components (£²):", size_component, count_component, "\n")
stopifnot(abs(size_component + count_component - variance_annual) < 1e-8)
zero_probability <- exp(-frequency)

# Retain empty years when grouping simulated event losses.
set.seed(20261217)
counts <- rpois(100000, frequency)
events_simulated <- tibble(
  year = rep(seq_along(counts), counts),
  loss = sample(severity, sum(counts), replace = TRUE)
)
annual <- events_simulated |>
  summarise(loss = sum(loss), .by = year) |>
  tidyr::complete(year = seq_along(counts), fill = list(loss = 0))
simulation_mean <- mean(annual$loss)
simulation_variance <- mean((annual$loss - simulation_mean)^2)
simulation_zero <- mean(annual$loss == 0)
cat(
  "Compound theoretical mean, variance and zero probability:",
  expected_annual, variance_annual, zero_probability, "\n"
)
cat(
  "Simulated mean, variance and zero fraction:",
  mean(annual$loss), mean((annual$loss - mean(annual$loss))^2),
  mean(annual$loss == 0), "\n"
)

# More simulated years reduce Monte Carlo error, not model uncertainty.
for (years in c(1000, 10000, 100000)) {
  cat(
    years, "years: mean", mean(annual$loss[seq_len(years)]),
    "; mean standard error", sqrt(variance_annual / years), "\n"
  )
}

# Increase the high severity and retain the same simulated event years.
higher_severity <- 500
higher_expected <- frequency * (min(severity) + higher_severity) / 2
cat("Higher expected annual loss (£):", higher_expected, "\n")
higher_annual <- events_simulated |>
  mutate(loss = if_else(loss == max(severity), higher_severity, loss)) |>
  summarise(loss = sum(loss), .by = year) |>
  tidyr::complete(year = seq_along(counts), fill = list(loss = 0))
base_tail <- mean(annual$loss > 600)
higher_tail <- mean(higher_annual$loss > 600)
cat(
  "Mean and probability above £600, base:", simulation_mean,
  base_tail, "\n"
)
cat(
  "Mean and probability above £600, higher severity:", mean(higher_annual$loss),
  higher_tail, "\n"
)

# sync:end syllabus-foundations-compound
# sync:begin syllabus-foundations-credibility
# A normal prior and normal observations yield a precision-weighted mean.
prior_mean <- 400
prior_variance <- 100^2
observation_variance <- 200^2
observed_mean <- 600
credibility <- tibble(
  scenario = c("selected", "alternative"), observations = c(4, 1)
) |>
  mutate(
    weight = prior_variance /
      (prior_variance + observation_variance / observations),
    posterior_mean = weight * observed_mean + (1 - weight) * prior_mean,
    posterior_variance = (1 - weight) * prior_variance
  )
prior_precision <- 1 / prior_variance
within_risk <- 40000
between_risk <- 10000
K <- within_risk / between_risk
credibility <- credibility |>
  mutate(
    sampling_variance = observation_variance / observations,
    sampling_precision = 1 / sampling_variance,
    posterior_precision = prior_precision + sampling_precision,
    classical_weight = observations / (observations + K),
    classical_estimate = prior_mean + classical_weight * (observed_mean - prior_mean)
  )
cat("Prior precision and classical K:", prior_precision, K, "\n")
print(credibility, width = Inf)

# Use the selected posterior in a 70% loss-ratio indication.
selected_loss_cost <- credibility |>
  filter(scenario == "selected") |>
  pull(posterior_mean)
selected_premium <- selected_loss_cost / .70
cat(
  "Selected loss cost and gross premium per exposure (£):",
  selected_loss_cost, selected_premium, "\n"
)

# sync:end syllabus-foundations-credibility
# sync:begin syllabus-foundations-layer
# Apply the occurrence layer to each severity before allowing for frequency
# (£000).
layer_events <- tibble(gross_loss = c(100, 200, 300), probability = 1 / 3) |>
  mutate(layer_recovery = pmin(pmax(gross_loss - 100, 0), 150))
mean_recovery <- sum(layer_events$probability * layer_events$layer_recovery)
scenarios <- tibble(
  scenario = c("base", "higher"), annual_frequency = c(1.2, 1.5)
) |>
  mutate(
    annual_recovery = annual_frequency * mean_recovery,
    premium = annual_recovery / (1 - .20 - .10)
  )
print(layer_events)
print(scenarios)

# Compare two separate bases; equal ceded means do not equate the models.
base <- scenarios |> filter(scenario == "base")
exposure_gross_mean <- base$annual_frequency * mean(layer_events$gross_loss)
exposure_ceded_mean <- base$annual_recovery
exposure_retained_mean <- exposure_gross_mean - exposure_ceded_mean
# Frozen comparison from the separate five-year catalogue.
catalogue_gross_mean <- 210
catalogue_ceded_mean <- 100
catalogue_retained_mean <- catalogue_gross_mean - catalogue_ceded_mean
cat(
  "Exposure-model gross, ceded, retained (£000):",
  exposure_gross_mean, exposure_ceded_mean, exposure_retained_mean, "\n"
)
cat(
  "Prospective catalogue gross, ceded, retained (£000):",
  catalogue_gross_mean, catalogue_ceded_mean, catalogue_retained_mean, "\n"
)

# Separate historical annual losses, developed and on today's basis.
# Each year has equal exposure and at most one occurrence. Year 1 is empty.
history <- tibble(year = 1:4, gross = c(0, 150, 200, 300)) |>
  mutate(ceded = pmin(pmax(gross - 100, 0), 150))
burning_cost <- mean(history$ceded)
biased_cost <- mean(history$ceded[history$gross > 0])
cat("Burning cost omitting the empty year (£000):", biased_cost, "\n")
print(list(annual_burning_cost = burning_cost, premium = burning_cost / .70))

# Average over every event for pricing, or only exceedances for mean excess.
excess <- tidyr::crossing(attachment = c(100, 250), loss = layer_events$gross_loss) |>
  mutate(amount = pmax(loss - attachment, 0)) |>
  summarise(
    expected = mean(amount), probability = mean(amount > 0),
    conditional = mean(amount[amount > 0]), .by = attachment
  )
print(excess)
excess_difference <- sum(excess$expected[excess$attachment == 100]) -
  sum(excess$expected[excess$attachment == 250])
cat("Difference of unconditional excesses (£000):", excess_difference, "\n")
stopifnot(abs(excess_difference - mean_recovery) < 1e-10, biased_cost == 100)
stopifnot(
  all(excess$conditional == c(150, 50)),
  all(abs(excess$expected - excess$probability * excess$conditional) < 1e-8)
)

# Thin into two independent Poisson counts. Use the same frequency and sizes.
unit <- min(severity)
large_units <- max(severity) / unit
stopifnot(large_units == floor(large_units))
split_mean <- frequency / 2
probabilities <- vapply(0:24, function(k) {
  large <- 0:(k %/% large_units)
  small <- k - large_units * large
  sum(dpois(small, split_mean) * dpois(large, split_mean))
}, numeric(1))
cumulative <- cumsum(probabilities)
quantile_95 <- unit * (which(cumulative >= .95)[1] - 1)
cdf_endpoints <- cumulative[c(900, 1000) %/% unit + 1]
cat("Split frequency and CDF at £900 and £1,000:", split_mean, cdf_endpoints, "\n")
print(probabilities)
cat(
  "95% aggregate quantile and excess over mean (£):",
  quantile_95, quantile_95 - expected_annual, "\n"
)

selected_variance <- credibility |>
  filter(scenario == "selected") |>
  pull(posterior_variance)

# Check arithmetic and broad simulation tolerances, not model validity.
stopifnot(
  all(history$ceded == c(0, 50, 100, 150)), burning_cost == 75,
  abs(burning_cost / .70 - 750 / 7) < 1e-8,
  second_moment == 50000, size_component == 20000, count_component == 80000,
  expected_annual == 400, variance_annual == 100000,
  higher_expected == 600, abs(mean(higher_annual$loss) - higher_expected) < 8,
  selected_loss_cost == 500, abs(selected_premium - 500 / .7) < 1e-10,
  abs(exposure_retained_mean - 140) < 1e-10,
  catalogue_retained_mean == 110, quantile_95 == 1000,
  abs(mean(annual$loss) - expected_annual) < 5,
  abs(mean((annual$loss - mean(annual$loss))^2) - variance_annual) < 4000,
  abs(mean(annual$loss == 0) - zero_probability) < .005,
  all(abs(credibility$weight - c(.5, .2)) < 1e-10),
  all(abs(credibility$posterior_mean - c(500, 440)) < 1e-10),
  selected_variance == 5000,
  all(abs(credibility$classical_estimate - c(500, 440)) < 1e-10),
  all(layer_events$layer_recovery == c(0, 100, 150)),
  all(abs(scenarios$annual_recovery - c(100, 125)) < 1e-10),
  all(abs(scenarios$premium - c(100 / .7, 125 / .7)) < 1e-10)
)
# sync:end syllabus-foundations-layer
