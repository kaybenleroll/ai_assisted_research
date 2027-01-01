# Event-year transfer; losses and recoveries in £000.

# Keep empty years when counting annual exceedances; they are part of the
# denominator.

library(dplyr)
library(tidyr)
library(tibble)
threshold <- 100
retention <- 50
limit <- 60
recover <- function(loss) pmin(pmax(loss - retention, 0), limit)
events <- tibble(year = c(2, 2, 3, 4, 4), loss = c(80, 70, 120, 100, 100)) |>
  mutate(ceded = recover(loss))
# Group only after applying the layer to each occurrence.
annual <- events |>
  group_by(year) |>
  summarise(
    maximum = max(loss), total = sum(loss), ceded = sum(ceded),
    .groups = "drop"
  ) |>
  complete(year = 1:4, fill = list(maximum = 0, total = 0, ceded = 0)) |>
  mutate(net = total - ceded)
# Compare strict and inclusive thresholds because events exactly at the
# threshold differ.
counts <- annual |>
  summarise(
    occurrence_strict = sum(maximum > threshold),
    occurrence_inclusive = sum(maximum >= threshold),
    aggregate_strict = sum(total > threshold),
    aggregate_inclusive = sum(total >= threshold)
  )

print("Annual event results (£000):")
print(annual)
print("Occurrence and aggregate counts, strict and inclusive:")
proportions <- counts / nrow(annual)
print(events)
print(counts)
print(proportions)
year_four <- annual |> filter(year == 4)

wrong_recovery <- recover(year_four$total)
overstatement <- year_four$ceded - wrong_recovery
print(list(
  overstatement = overstatement,
  per_event_ceded = year_four$ceded,
  annual_application = recover(year_four$total)
))

# Independent hand targets, including the zero year and attachment/exhaustion.

stopifnot(
  all(annual$maximum == c(0, 80, 120, 100)),
  all(annual$total == c(0, 150, 120, 200)),
  all(unlist(counts, use.names = FALSE) == c(1, 2, 3, 3)), nrow(annual) == 4,
  all(recover(c(0, 50, 80, 100, 110, 120)) == c(0, 0, 30, 50, 60, 60)),
  all(annual$ceded == c(0, 50, 60, 100)),
  all(annual$net == c(0, 100, 60, 100))
)

stopifnot(
  recover(year_four$total) == 60,
  year_four$ceded - recover(year_four$total) == 40
)
