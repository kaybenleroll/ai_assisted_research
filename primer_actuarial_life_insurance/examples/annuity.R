library(dplyr)


entrants <- 1000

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
      recipients = entrants * payment_probability,
      expected_income = 10000 * payment_probability,
      cohort_income = entrants * expected_income,
      payment_pv = expected_income * discount
    ) |>
    select(year, survival, payment_probability, discount, recipients,
           expected_income, cohort_income, payment_pv)

  list(table = table, value = sum(table$payment_pv))
}

show_annuity <- function(result) {
  print(as.data.frame(result$table), digits = 10)
  cat(sprintf("expected present value=%.2f\n", result$value))
}

cases <- tibble(
  mortality = c(0.01, 0.01, 0.005, 0.005, 0.01),
  certain = c(0, 5, 0, 5, 3)
)
cases$value <- NA_real_
for (row in seq_len(nrow(cases))) {
  q <- cases$mortality[row]
  certain <- cases$certain[row]
  cat("Mortality and certain years:", q, certain, "\n")
  result <- value_annuity(q, certain)
  show_annuity(result)
  cases$value[row] <- result$value
}

# Separate life-only income from the death benefit at the same mortality.
comparison <- cases |>
  filter(certain == 0) |>
  rename(plain = value) |>
  left_join(filter(cases, certain == 5) |> select(mortality, guaranteed = value),
            by = "mortality", relationship = "one-to-one") |>
  rowwise() |>
  mutate(term = sum(100000 * (1 - mortality)^(0:9) * mortality / 1.03^(1:10)),
         uplift = guaranteed - plain) |>
  ungroup()
print(as.data.frame(comparison), digits = 10)
base <- filter(comparison, mortality == 0.01)
lower <- filter(comparison, mortality == 0.005)
cat("Life-only increase (£):", lower$plain - base$plain, "\n")
cat("Base life-only cohort EPV (£):", entrants * base$plain, "\n")

# A different policy offers immediate surrender. No continuation value is assumed.
opening <- 1000
fraction <- 0.35
payment <- 500
surrendered <- opening * fraction
cat("Surrendered, continuing and immediate outgo (£):",
    surrendered, opening - surrendered, surrendered * payment, "\n")
stopifnot(surrendered == 350, surrendered * payment == 175000,
          abs(lower$term - 4175.50) < 0.005,
          abs(filter(cases, certain == 3)$value - 81502.53) < 0.005)
# Geometric-series benchmark for the five-year certain contract.
stopifnot(abs(value_annuity(0.01, 5)$value - 82275.39697905781) < 1e-8)
