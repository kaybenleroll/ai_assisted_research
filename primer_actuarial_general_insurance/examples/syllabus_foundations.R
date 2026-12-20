# sync:begin syllabus-foundations-compound
# Three synthetic decisions: compound risk, credibility and a treaty price.
library(dplyr)
library(tibble)

# Annual frequency and independent severity: pounds, not thousands.
frequency <- 2
severity <- c(100, 300)
expected_annual <- frequency * mean(severity)
second_moment <- mean(severity^2)
variance_annual <- frequency * second_moment
# The Poisson count has variance equal to its mean.
size_component <- frequency * mean((severity - mean(severity))^2)
count_component <- frequency * mean(severity)^2
stopifnot(
  second_moment == 50000, size_component == 20000, count_component == 80000,
  size_component + count_component == variance_annual
)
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
higher_annual <- events_simulated |>
  mutate(loss = if_else(loss == 300, 500, 100)) |>
  summarise(loss = sum(loss), .by = year) |>
  tidyr::complete(year = seq_along(counts), fill = list(loss = 0))
cat(
  "Mean and probability above £600, base:", mean(annual$loss),
  mean(annual$loss > 600), "\n"
)
cat(
  "Mean and probability above £600, higher severity:", mean(higher_annual$loss),
  mean(higher_annual$loss > 600), "\n"
)


# sync:end syllabus-foundations-compound
# sync:begin syllabus-foundations-credibility
# A normal prior and normal observations yield a precision-weighted mean.
prior_mean <- 400
prior_variance <- 100^2
observation_variance <- 200^2
observed_mean <- 600
credibility <- tibble(observations = c(4, 1)) |>
  mutate(
    weight = prior_variance /
      (prior_variance + observation_variance / observations),
    posterior_mean = weight * observed_mean + (1 - weight) * prior_mean,
    posterior_variance = (1 - weight) * prior_variance
  )
print(credibility)

# Use the four-observation posterior in a 70% loss-ratio indication.
selected_loss_cost <- credibility |>
  filter(observations == 4) |>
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
scenarios <- tibble(annual_frequency = c(1.2, 1.5)) |>
  mutate(
    annual_recovery = annual_frequency * mean_recovery,
    premium = annual_recovery / (1 - .20 - .10)
  )
print(layer_events)
print(scenarios)

# Compare two separate bases; equal ceded means do not equate the models.
exposure_gross_mean <- 1.2 * mean(layer_events$gross_loss)
exposure_ceded_mean <- scenarios |>
  filter(annual_frequency == 1.2) |>
  pull(annual_recovery)
exposure_retained_mean <- exposure_gross_mean - exposure_ceded_mean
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
print(list(annual_burning_cost = burning_cost, premium = burning_cost / .70))
stopifnot(
  all(history$ceded == c(0, 50, 100, 150)), burning_cost == 75,
  abs(burning_cost / .70 - 750 / 7) < 1e-8
)

# Average over every event for pricing, or only exceedances for mean excess.
excess <- tidyr::crossing(attachment = c(100, 250), loss = layer_events$gross_loss) |>
  mutate(amount = pmax(loss - attachment, 0)) |>
  summarise(
    expected = mean(amount), probability = mean(amount > 0),
    conditional = mean(amount[amount > 0]), .by = attachment
  )
print(excess)
stopifnot(
  all(excess$conditional == c(150, 50)),
  all(abs(excess$expected - excess$probability * excess$conditional) < 1e-8)
)

# Thinning gives independent Poisson(1) counts: k £100 units arise from
# k - 3j small claims and j large claims, for j = 0,...,floor(k/3).
probabilities <- vapply(0:24, function(k) {
  sum(vapply(0:(k %/% 3), function(j) dpois(k - 3 * j, 1) * dpois(j, 1),
             numeric(1)))
}, numeric(1))
quantile_95 <- 100 * (which(cumsum(probabilities) >= .95)[1] - 1)
cat(
  "95% aggregate quantile and excess over mean (£):",
  quantile_95, quantile_95 - expected_annual, "\n"
)

posterior_four <- credibility |>
  filter(observations == 4) |>
  pull(posterior_variance)

# Check arithmetic and broad simulation tolerances, not model validity.
stopifnot(
  expected_annual == 400, variance_annual == 100000,
  abs(mean(higher_annual$loss) - 600) < 8,
  selected_loss_cost == 500, abs(selected_premium - 500 / .7) < 1e-10,
  abs(exposure_retained_mean - 140) < 1e-10,
  catalogue_retained_mean == 110, quantile_95 == 1000,
  abs(mean(annual$loss) - expected_annual) < 5,
  abs(mean((annual$loss - mean(annual$loss))^2) - variance_annual) < 4000,
  abs(mean(annual$loss == 0) - zero_probability) < .005,
  all(abs(credibility$weight - c(.5, .2)) < 1e-10),
  all(abs(credibility$posterior_mean - c(500, 440)) < 1e-10),
  posterior_four == 5000,
  all(layer_events$layer_recovery == c(0, 100, 150)),
  all(abs(scenarios$annual_recovery - c(100, 125)) < 1e-10),
  all(abs(scenarios$premium - c(100 / .7, 125 / .7)) < 1e-10)
)
# sync:end syllabus-foundations-layer
