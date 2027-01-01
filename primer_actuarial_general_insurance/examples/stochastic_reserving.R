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

latest_observations <- function(triangle) {
  # Each origin starts its forecast at its last observed age.
  ages <- as.numeric(colnames(triangle))
  latest_age <- apply(triangle, 1, function(row) max(ages[!is.na(row)]))
  origins <- rownames(triangle)
  coordinates <- cbind(origins, as.character(latest_age))
  tibble(
    origin = origins, age_months = latest_age,
    latest = triangle[coordinates]
  )
}

# Use Mack's final-age sigma extrapolation, not a fully observed final variance.
model <- MackChainLadder(triangle, est.sigma = "Mack")
result <- latest_observations(triangle) |>
  mutate(ultimate = model$FullTriangle[origin, "48"],
         unpaid = ultimate - latest)
aggregate_se <- as.numeric(model$Total.Mack.S.E)
cat("Observed cumulative triangle (£000):\n")
print(triangle)
cat("Latest, projected ultimate and unpaid by origin (£000):\n")
print(as.data.frame(result))
cat("Fitted and extrapolated age sigmas:", model$sigma, "\n")
original_totals <- colSums(result[c("latest", "ultimate", "unpaid")])
print(original_totals)
cat("Total unpaid and Mack prediction standard error (£000):", sum(result$unpaid),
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
print(list(starting_volumes = links$start, individual_links = links$finish / links$start,
           selected_factor = factor, sigma_sq = sigma_sq,
           combined_variance = process + parameter, prediction_se_pounds = one_step_se * 1000,
           parameter_at_double_volume = parameter / 2))
print(list(
  forecast_24 = current * factor, prediction_se = one_step_se,
  process_variance = process, parameter_variance = parameter
))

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
selected_factor <- function(table, first_age, second_age) {
observed_pair <- !is.na(table[, first_age]) & !is.na(table[, second_age])
pairs <- table[observed_pair, , drop = FALSE]
  sum(pairs[, second_age]) / sum(pairs[, first_age])
}
original_factors <- c(
  "12" = selected_factor(triangle, "12", "24"),
  "24" = selected_factor(triangle, "24", "36"),
  "36" = selected_factor(triangle, "36", "48")
)
print(original_factors)
# Index each link by its starting age. At 48 months no further link applies.
factors <- c(
  "12" = selected_factor(updated_triangle, "12", "24"),
  "24" = selected_factor(updated_triangle, "24", "36"),
  "36" = selected_factor(updated_triangle, "36", "48"),
  "48" = 1
)
to_ultimate <- rev(cumprod(rev(factors)))
updated <- latest_observations(updated_triangle) |>
  mutate(
    factor = to_ultimate[as.character(age_months)],
    ultimate = latest * factor,
    unpaid = ultimate - latest
  )
cat("New diagonal observations (£000):\n")
print(new_cells)
cat("Links by starting age and factors to ultimate:\n")
print(cbind(link = factors, to_ultimate))
cat("Updated projections by origin (£000):\n")
print(as.data.frame(updated))
cat("Updated ultimate and unpaid (£000):", sum(updated$ultimate),
    sum(updated$unpaid), "\n")

updated_totals <- colSums(updated[c("latest", "ultimate", "unpaid")])
movement <- updated_totals - original_totals
print(list(updated_totals = updated_totals, change_from_original = movement))

# Fixed checks for the original observations, after both valuations.
stopifnot(
  all(abs(original_factors - c(438/300, 373.2/318, 198/180)) < 1e-8),
  all(abs(factors - c(603/410, 517.2/438, 418/373.2, 1)) < 1e-8),
  all(abs(movement - c(105.8, 24.75170015, -81.04829985)) < 1e-6)
)
stopifnot(
  abs(sigma_sq - .36) < 1e-8, abs(process - 39.6) < 1e-8,
  abs(parameter - 14.52) < 1e-8, abs(one_step_se - sqrt(54.12)) < 1e-8
)
stopifnot(
  abs(sum(updated$unpaid) - 70.51041712549) < 1e-6,
  abs(sum(updated$ultimate) - 797.51041712549) < 1e-6
)

# Independent hand targets; the uncertainty result also depends on sigma
# selection.
stopifnot(
  all(abs(result$ultimate - c(198, 212.52, 154.9132075, 207.3255094)) < 1e-6),
  abs(sum(result$unpaid) - 151.55871698) < 1e-6,
  abs(aggregate_se - 20.9556667) < 1e-5,
  abs(model$sigma[3] - 0.3301887) < 1e-6
)
