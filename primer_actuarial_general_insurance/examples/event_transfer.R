# Event-year transfer; losses and recoveries in £000.
library(dplyr)
library(tidyr)
library(tibble)
threshold <- 100
retention <- 50
limit <- 60
recover <- function(loss) pmin(pmax(loss - retention, 0), limit)
events <- tibble(year = c(2, 2, 3, 4, 4), loss = c(80, 70, 120, 100, 100)) |>
  mutate(ceded = recover(loss))
annual <- events |>
  group_by(year) |>
  summarise(maximum = max(loss), total = sum(loss), ceded = sum(ceded),
            .groups = "drop") |>
  complete(year = 1:4, fill = list(maximum = 0, total = 0, ceded = 0)) |>
  mutate(net = total - ceded)
counts <- annual |>
  summarise(occurrence_strict = sum(maximum > threshold),
            occurrence_inclusive = sum(maximum >= threshold),
            aggregate_strict = sum(total > threshold),
            aggregate_inclusive = sum(total >= threshold))
# Independent hand targets, including the zero year and attachment/exhaustion.
stopifnot(all(annual$maximum == c(0, 80, 120, 100)),
          all(annual$total == c(0, 150, 120, 200)),
          all(unlist(counts, use.names = FALSE) == c(1, 2, 3, 3)), nrow(annual) == 4,
          all(recover(c(0, 50, 80, 100, 110, 120)) == c(0, 0, 30, 50, 60, 60)),
          all(annual$ceded == c(0, 50, 60, 100)),
          all(annual$net == c(0, 100, 60, 100)))
year_four <- annual |> filter(year == 4)
stopifnot(recover(year_four$total) == 60,
          year_four$ceded - recover(year_four$total) == 40)
print(annual)
print(counts)
