# Mack's chain-ladder prediction error for a small synthetic triangle (£000).
library(ChainLadder)
library(dplyr)
library(tibble)

# Rows are accident years and columns are ages; missing future cells are not
# zero.
triangle <- matrix(
  c(
    100, 150, 180, 198,
    120, 168, 193.2, NA,
    80, 120, NA, NA,
    110, NA, NA, NA
  ),
  nrow = 4, byrow = TRUE,
  dimnames = list(2020:2023, c("12", "24", "36", "48"))
)

# Use Mack's final-age sigma extrapolation, not a fully observed final variance.
model <- MackChainLadder(triangle, est.sigma = "Mack")
ultimate <- as.numeric(model$FullTriangle[, 4])
latest <- c(198, 193.2, 120, 110)
unpaid <- ultimate - latest
aggregate_se <- as.numeric(model$Total.Mack.S.E)
result <- tibble(origin = 2020:2023, latest, ultimate, unpaid)
cat("Observed cumulative triangle (£000):\n")
print(triangle)
cat("Latest, projected ultimate and unpaid by origin (£000):\n")
print(result)
cat("Fitted and extrapolated age sigmas:", model$sigma, "\n")
cat("Total unpaid and Mack prediction standard error (£000):", sum(unpaid),
    aggregate_se, "\n")

# Isolate one step for 2023 using only the three complete 12–24 links.
links <- tibble(start = triangle[, "12"], finish = triangle[, "24"]) |>
  filter(!is.na(finish))
volume <- sum(links$start)
factor <- sum(links$finish) / volume
weighted_errors <- links$start * (links$finish / links$start - factor)^2
sigma_sq <- sum(weighted_errors) / (nrow(links) - 1)

current <- triangle["2023", "12"]
process <- current * sigma_sq
parameter <- current^2 * sigma_sq / volume
one_step_se <- sqrt(process + parameter)
print(list(
  forecast_24 = current * factor, prediction_se = one_step_se,
  process_variance = process, parameter_variance = parameter
))
stopifnot(
  abs(sigma_sq - .36) < 1e-8, abs(process - 39.6) < 1e-8,
  abs(parameter - 14.52) < 1e-8, abs(one_step_se - sqrt(54.12)) < 1e-8
)

# Add a genuinely observed diagonal and refit the volume-weighted factors.
new_cells <- tribble(
  ~origin, ~age_months, ~cumulative,
  2021, 48, 220,
  2022, 36, 144,
  2023, 24, 165
)
# Row names identify origin years; columns identify development ages in months.
updated_triangle <- triangle
# Matrix coordinates come from each record's origin and age, not row order.
for (row in seq_len(nrow(new_cells))) {
  cell <- new_cells[row, ]
  updated_triangle[as.character(cell$origin), as.character(cell$age_months)] <-
    cell$cumulative
}
selected_factor <- function(first_age, second_age) {
  observed_pair <- !is.na(updated_triangle[, second_age])
  pairs <- updated_triangle[observed_pair, , drop = FALSE]
  sum(pairs[, second_age]) / sum(pairs[, first_age])
}
updated_factor_12 <- selected_factor(1, 2)
updated_factor_23 <- selected_factor(2, 3)
updated_factor_34 <- selected_factor(3, 4)
updated_ultimate <- c(
  198, 220, 144 * updated_factor_34,
  165 * updated_factor_23 * updated_factor_34
)
updated_latest <- c(198, 220, 144, 165)
updated_unpaid <- sum(updated_ultimate - updated_latest)
cat("New diagonal observations (£000):\n")
print(new_cells)
cat("Updated age factors:", updated_factor_12, updated_factor_23,
    updated_factor_34, "\n")
cat("Updated ultimate and unpaid (£000):", sum(updated_ultimate),
    updated_unpaid, "\n")
stopifnot(
  abs(updated_unpaid - 70.51041712549) < 1e-6,
  abs(sum(updated_ultimate) - 797.51041712549) < 1e-6
)

# Independent hand targets; the uncertainty result also depends on sigma
# selection.
stopifnot(
  all(abs(ultimate - c(198, 212.52, 154.9132075, 207.3255094)) < 1e-6),
  abs(sum(unpaid) - 151.55871698) < 1e-6,
  abs(aggregate_se - 20.9556667) < 1e-5,
  abs(model$sigma[3] - 0.3301887) < 1e-6
)
