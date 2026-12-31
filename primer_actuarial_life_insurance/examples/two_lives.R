library(dplyr)

# Each successive payment grows by 3% and requires at least one survivor.
annuity <- tibble(year = 1:2) |>
  mutate(
    payment = 1000 * 1.03^(year - 1),
    survival_a = 0.9^year,
    survival_b = 0.8^year
  )

# Independence lets us multiply the probabilities of both having died.
income <- annuity |>
  mutate(
    either_alive = 1 - (1 - survival_a) * (1 - survival_b),
    expected_payment = payment * either_alive,
    present_value = expected_payment / 1.05^year
  )
print(as.data.frame(income), digits = 10)
cat(sprintf("Income value £%.2f\n", sum(income$present_value)))
stopifnot(abs(sum(income$present_value) - (980 / 1.05 + 959.548 / 1.05^2)) < 1e-8)
