library(dplyr)


cohort_size <- 1000
# Separate three-policy extract. Count days from issue up to, but not including, exit.
start <- as.Date("2027-01-01")
end <- as.Date("2028-01-01")
extract <- tibble(
  policy = c("A", "B", "C"), event = c("death", "lapse", "none"),
  exit_date = as.Date(c("2027-06-30", "2027-09-30", NA))
) |>
  mutate(
    covered_at_end = is.na(exit_date),
    days = as.numeric(coalesce(exit_date, end) - start),
    person_years = days / as.numeric(end - start)
  )
print(extract)
cat("Opening, deaths, lapses and closing:", nrow(extract), sum(extract$event == "death"),
    sum(extract$event == "lapse"), sum(extract$covered_at_end), "\n")

fragment_fraction <- sum(extract$event == "death") / nrow(extract)
absent_records <- cohort_size - nrow(extract)
cat("Fragment death fraction and absent records:", fragment_fraction, absent_records, "\n")

# Same two rates, different population weights.
mix <- tibble(q = c(0.005, 0.015), portfolio = c(200, 800)) |>
  mutate(deaths = portfolio * q)
reference_q <- mean(mix$q)
portfolio_q <- sum(mix$deaths) / sum(mix$portfolio)
reference_deaths <- reference_q * sum(mix$portfolio)
print(mix)
print(list(reference_q = reference_q, portfolio_q = portfolio_q,
           reference_deaths = reference_deaths, portfolio_deaths = sum(mix$deaths),
           understatement = sum(mix$deaths) - reference_deaths))

# The main contract and the smaller transfer case use the same timing.
interest <- 0.03
death_benefit <- 100000
expense <- 20
allowance <- 10
issue_q <- 0.01

price <- function(q, lapse, entrants = cohort_size) {
  # Both inputs describe mutually exclusive exits in the same year.
  if (length(q) != 1 || length(lapse) != 1 || is.na(q) || is.na(lapse) ||
        q < 0 || lapse < 0 || q + lapse > 1) {
    stop("q and lapse must be non-negative and sum to at most one")
  }

  discount_factor <- 1 / (1 + interest)

  # Counts describe the cohort; present values are per issued policy.
  table <- tibble(year = 1:10) |>
    mutate(
      in_force_probability = (1 - q - lapse) ^ (year - 1),
      death_probability = in_force_probability * q,
      lapse_probability = in_force_probability * lapse,
      in_force = entrants * in_force_probability,
      deaths = entrants * death_probability,
      lapses = entrants * lapse_probability,
      after_year = in_force - deaths - lapses,
      benefit_pv = death_benefit * death_probability * discount_factor ^ year,
      premium_unit_pv = in_force_probability * discount_factor ^ (year - 1)
    ) |>
    select(year, in_force, deaths, lapses, after_year, benefit_pv, premium_unit_pv)

  # Equate the expected present values of benefits and premiums.
  benefit <- sum(table$benefit_pv)
  annuity <- sum(table$premium_unit_pv)
  net_premium <- benefit / annuity
  gross_premium <- net_premium + expense + allowance
  list(table = table, benefit = benefit, annuity = annuity,
       net_premium = net_premium, gross_premium = gross_premium)
}

show_price <- function(result) {
  print(as.data.frame(result$table), digits = 10)
  cat(sprintf(
    "benefit=%.6f annuity=%.6f net=%.6f gross=%.6f\n",
    result$benefit, result$annuity, result$net_premium, result$gross_premium
  ))
}

cat("base\n")
base <- price(q = issue_q, lapse = 0)
show_price(base)

cat("lapse\n")
lapse_case <- price(q = issue_q, lapse = 0.02)
show_price(lapse_case)

# Move each premium to year end, conditional on surviving that year.
arrears_factor <- base$annuity * (1 - issue_q) / (1 + interest)
arrears_premium <- base$benefit / arrears_factor
cat("Base arrears premium (£):", arrears_premium, "\n")

# Different entrants and competing probabilities, same count convention.
transfer <- price(0.02, 0.03, entrants = 500)$table
transfer_end <- filter(transfer, year == 1)$after_year
transfer_deaths <- filter(transfer, year == 2)$deaths
cat("Transfer: remaining after year one and deaths in year two:",
    transfer_end, transfer_deaths, "\n")

# Independent benchmark for the stated base assumptions.
stopifnot(abs(base$net_premium - 970.873786407767) < 1e-8,
          abs(arrears_premium - 100000 / 99) < 1e-8,
          transfer_end == 475, transfer_deaths == 9.5,
          sum(extract$event == "death") == 1, sum(extract$event == "lapse") == 1,
          sum(extract$covered_at_end) == 1, sum(extract$days) == 817,
          abs(reference_q - 0.01) < 1e-12, abs(portfolio_q - 0.013) < 1e-12,
          abs(sum(mix$deaths) - reference_deaths - 3) < 1e-12)
