# sync:begin odp-bootstrap-fit
# Illustrative two-stage ODP bootstrap; amounts are in £000.
suppressPackageStartupMessages(library(ChainLadder))
library(tibble)

# Separate over-dispersed example; blanks are unobserved, not zero.
triangle <- matrix(
  c(
    100, 150, 180, 198,
    120, 180, 240, NA,
    80, 100, NA, NA,
    110, NA, NA, NA
  ),
  nrow = 4, byrow = TRUE,
  dimnames = list(2020:2023, c("12", "24", "36", "48"))
)

# Use the same simulation design for both observations.
simulations <- 2000
seed <- 42

# Reconstruct the package's pre-simulation dispersion from the fitted mean
# triangle.  This prevents its ODP process from silently zeroing invalid draws.
estimate_dispersion <- function(triangle) {
  # These internal helper names belong to ChainLadder 0.2.21; verify them
  # when changing package version. They expose the package's fitting steps.
  ns <- asNamespace("ChainLadder")
  # Convert cumulative paid amounts to increments before fitting.
  ages <- ncol(triangle)
  triangle_array <- array(triangle, c(nrow(triangle), ages, 1))
  inc <- get("getIncremental", ns)(triangle_array)
  # Fit volume-weighted links and project each origin's ultimate.
  individual <- get("getIndivDFs", ns)(triangle_array)
  factors <- get("getAvDFs", ns)(individual, triangle_array)
  ultimate_factors <- get("getUltDFs", ns)(factors)
  latest <- get("getDiagonal", ns)(triangle_array, ages)
  ultimates <- get("getUltimates", ns)(latest, ultimate_factors)
  # Reconstruct fitted increments and Pearson residuals for dispersion.
  fitted_cumulative <- get("getExpected", ns)(ultimates, 1 / ultimate_factors)
  expected <- get("getIncremental", ns)(fitted_cumulative)
  observed <- !is.na(inc)
  if (any(!is.finite(inc[observed])) || any(inc[observed] <= 0) ||
        any(!is.finite(expected[observed])) || any(expected[observed] <= 0)) {
    stop("invalid observed increments or fitted incremental means")
  }
  expected[!observed] <- NA
  residuals <- (inc - expected) / sqrt(abs(expected))
  if (any(!is.finite(residuals[observed]))) stop("invalid observed residuals")
  # One origin and one age effect per row and column, with one constraint.
  degrees_freedom <- sum(observed) - nrow(triangle) - ages + 1
  sum(residuals[observed]^2) / degrees_freedom
}
dispersion <- estimate_dispersion(triangle)
require_overdispersion <- function(value) {
  if (!is.finite(value) || value <= 1) {
    stop("negative-binomial ODP process requires finite dispersion > 1")
  }
}
# Fit the original Mack example without sampling residuals or process draws.
mack <- matrix(c(
  100, 150, 180, 198, 120, 168, 193.2, NA,
  80, 120, NA, NA, 110, NA, NA, NA
), nrow = 4, byrow = TRUE)
mack_dispersion <- estimate_dispersion(mack)
cat("Original Mack triangle dispersion:", mack_dispersion, "\n")
stopifnot(abs(mack_dispersion - 0.6891480513) < 1e-9)
# Confirm the under-dispersed case is rejected before calling the package.
stopifnot(inherits(
  try(require_overdispersion(mack_dispersion), silent = TRUE), "try-error"
))
require_overdispersion(dispersion)

# sync:end odp-bootstrap-fit
# sync:begin odp-bootstrap-process
# Treat every warning as failure: the package can otherwise replace invalid NA
# process draws by zeros. Structural NA cells in pseudo-histories are expected.
set.seed(seed)
result <- withCallingHandlers(
  BootChainLadder(triangle, R = simulations, process.distr = "od.pois", seed = NULL),
  warning = function(w) stop(conditionMessage(w))
)
validate_result <- function(result, triangle) {
  observed_mask <- !is.na(triangle)
  observed_simulations <- result$simClaims[rep(observed_mask, simulations)]
  if (
    any(!is.finite(observed_simulations)) ||
      any(observed_simulations <= 0) ||
      any(!is.finite(result$IBNR.Triangles)) ||
      any(result$IBNR.Triangles < 0) ||
      any(!is.finite(result$ParamDist.ByOrigin)) ||
      any(result$ParamDist.ByOrigin < 0) ||
      any(!is.finite(result$IBNR.Totals)) ||
      !any(result$IBNR.Totals > 0)
  ) {
    stop("invalid pseudo-history or process output")
  }
}
validate_result(result, triangle)

# The first pseudo-history is refitted before process variation is added.
cat("Observed cumulative triangle (£000):\n")
print(triangle)
cat("Dispersion and simulation count:", dispersion,
    length(result$IBNR.Totals), "\n")
cat("First pseudo-history, observed incremental cells (£000):\n")
print(result$simClaims[, , 1])
cat(
  "First pseudo-history: parameter-stage unpaid and process total (£000):",
  sum(result$ParamDist.ByOrigin[, 1, 1]), result$IBNR.Totals[1], "\n"
)
cat(
  "First pseudo-history: 2021 age-48 process increment (£000):",
  result$IBNR.Triangles[2, 4, 1], "\n"
)
predictive_summary <- function(values) {
  average <- mean(values)
  q95 <- unname(quantile(values, .95))
  # Check type-7 interpolation directly from the ordered simulated totals.
  ordered <- sort(values)
  position <- 1 + .95 * (length(ordered) - 1)
  lower <- floor(position)
  interpolated <- ordered[lower] +
    (position - lower) * (ordered[lower + 1] - ordered[lower])
  stopifnot(abs(average - sum(values) / length(values)) < 1e-10,
            abs(q95 - interpolated) < 1e-10)
  c(mean = average, q95 = q95)
}

base_summary <- predictive_summary(result$IBNR.Totals)
cat(
  "Parameter-only mean; predictive mean and 95% sample quantile (£000):",
  mean(apply(result$ParamDist.ByOrigin, 3, sum)), base_summary, "\n"
)

# Approximate Monte Carlo rank band for the 95% sample quantile.
rank_error <- 1.96 * sqrt(.95 * .05 / length(result$IBNR.Totals))
cat(
  "Approximate Monte Carlo rank band for q95 (£000):",
  quantile(result$IBNR.Totals, c(.95 - rank_error, .95 + rank_error)), "\n"
)

# sync:end odp-bootstrap-process
# sync:begin odp-bootstrap-sensitivity
# Sensitivity: change one observed age-36 cumulative value from 240 to 250.
# This is an input scenario, not the Python hat-adjustment sensitivity.
changed_triangle <- triangle
changed_triangle["2021", "36"] <- 250
cat("Revised observation for 2021 at 36 months (£000):",
    changed_triangle["2021", "36"], "\n")
changed_dispersion <- estimate_dispersion(changed_triangle)
require_overdispersion(changed_dispersion)
set.seed(seed)
changed_result <- withCallingHandlers(
  BootChainLadder(
    changed_triangle, R = simulations, process.distr = "od.pois", seed = NULL
  ),
  warning = function(w) stop(conditionMessage(w))
)
validate_result(changed_result, changed_triangle)
changed_summary <- predictive_summary(changed_result$IBNR.Totals)
cat(
  "Changed observed cell: dispersion, predictive mean and q95 (£000):",
  changed_dispersion, changed_summary, "\n"
)

# Regression checks catch a broken run, not model validity or interval coverage.
stopifnot(
  abs(dispersion - 3.571648) < 1e-5,
  mean(result$IBNR.Totals) > 140, mean(result$IBNR.Totals) < 210,
  quantile(result$IBNR.Totals, .95) > median(result$IBNR.Totals)
)
# sync:end odp-bootstrap-sensitivity
