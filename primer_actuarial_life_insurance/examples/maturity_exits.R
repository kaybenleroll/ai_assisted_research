library(dplyr)

# Two deaths and three lapses lose the maturity guarantee.
opening <- 100
deaths <- 2
lapses <- 3
remaining <- opening - deaths - lapses
scenarios <- tibble(
  fund = c(80, 120),
  probability = c(0.5, 0.5),
  selected_remaining = c(48, 47)
) |>
  mutate(top_up = pmax(100 - fund, 0))
stopifnot(sum(scenarios$selected_remaining) == remaining)

# Compare the same number of survivors under two retention patterns.
totals <- scenarios |>
  summarise(
    uniform_total = remaining * sum(probability * top_up),
    selected_total = sum(selected_remaining * top_up),
    uniform_pv_per_entrant = uniform_total / opening / 1.05
  )
print(scenarios)
cat("Totals and issue-date value per opening policy (£)\n")
print(as.data.frame(totals), digits = 7)
