library(dplyr)


price <- function(q, lapse) {
  # Both inputs describe mutually exclusive exits in the same year.
  if (length(q) != 1 || length(lapse) != 1 || is.na(q) || is.na(lapse) ||
        q < 0 || lapse < 0 || q + lapse > 1) {
    stop("q and lapse must be non-negative and sum to at most one")
  }

  discount_factor <- 1 / 1.03

  # Counts describe the cohort; present values are per issued policy.
  table <- tibble(year = 1:10) |>
    mutate(
      in_force_probability = (1 - q - lapse) ^ (year - 1),
      death_probability = in_force_probability * q,
      lapse_probability = in_force_probability * lapse,
      in_force = 1000 * in_force_probability,
      deaths = 1000 * death_probability,
      lapses = 1000 * lapse_probability,
      benefit_pv = 100000 * death_probability * discount_factor ^ year,
      premium_unit_pv = in_force_probability * discount_factor ^ (year - 1)
    ) |>
    select(year, in_force, deaths, lapses, benefit_pv, premium_unit_pv)

  # Equate the expected present values of benefits and premiums.
  benefit <- sum(table$benefit_pv)
  annuity <- sum(table$premium_unit_pv)
  net_premium <- benefit / annuity
  gross_premium <- net_premium + 20 + 10
  list(table = table, benefit = benefit, annuity = annuity,
       net_premium = net_premium, gross_premium = gross_premium)
}

show_price <- function(result) {
  print(result$table, n = Inf, width = Inf)
  cat(sprintf(
    "benefit=%.6f annuity=%.6f net=%.6f gross=%.6f\n",
    result$benefit, result$annuity, result$net_premium, result$gross_premium
  ))
}

cat("base\n")
show_price(price(q = 0.01, lapse = 0))

cat("lapse\n")
show_price(price(q = 0.01, lapse = 0.02))

# Independent benchmark for the stated base assumptions.
stopifnot(abs(price(0.01, 0)$net_premium - 970.873786407767) < 1e-8)
