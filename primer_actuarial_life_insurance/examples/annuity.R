library(dplyr)


value_annuity <- function(q, certain_years) {
  if (length(q) != 1 || length(certain_years) != 1 ||
        is.na(q) || is.na(certain_years) || q < 0 || q > 1 ||
        certain_years < 0 || certain_years > 10 ||
        certain_years != floor(certain_years)) {
    stop("q and certain years outside supported range")
  }

  # The certain-period payment continues to a beneficiary after death.
  table <- tibble(year = 1:10) |>
    mutate(
      survival = (1 - q) ^ year,
      discount = (1 / 1.03) ^ year,
      payment_probability = if_else(year <= certain_years, 1, survival),
      payment_pv = 10000 * payment_probability * discount
    ) |>
    select(year, survival, payment_probability, discount, payment_pv)

  list(table = table, value = sum(table$payment_pv))
}

show_annuity <- function(result) {
  print(result$table, n = Inf, width = Inf)
  cat(sprintf("expected present value=%.2f\n", result$value))
}

cat("life only\n")
show_annuity(value_annuity(q = 0.01, certain_years = 0))

cat("five years certain\n")
show_annuity(value_annuity(q = 0.01, certain_years = 5))

cat("lower mortality\n")
show_annuity(value_annuity(q = 0.005, certain_years = 0))

cat("three years certain\n")
show_annuity(value_annuity(q = 0.01, certain_years = 3))

# Geometric-series benchmark for the five-year certain contract.
stopifnot(abs(value_annuity(0.01, 5)$value - 82275.39697905781) < 1e-8)
