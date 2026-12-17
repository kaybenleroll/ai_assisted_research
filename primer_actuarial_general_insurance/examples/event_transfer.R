# Event-year transfer; losses and recoveries in £000.
library(dplyr)
library(tidyr)
library(tibble)
years <- list(numeric(0), c(80, 70), 120, c(100, 100))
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
maxima <- annual$maximum
totals <- annual$total
ceded <- annual$ceded
net <- annual$net
counts <- c(sum(maxima > threshold), sum(maxima >= threshold),
            sum(totals > threshold), sum(totals >= threshold))
# Independent hand targets, including the zero year and attachment/exhaustion.
stopifnot(all(maxima == c(0, 80, 120, 100)), all(totals == c(0, 150, 120, 200)),
          all(counts == c(1, 2, 3, 3)), length(years) == 4,
          all(recover(c(0, 50, 80, 100, 110, 120)) == c(0, 0, 30, 50, 60, 60)),
          all(ceded == c(0, 50, 60, 100)), all(net == c(0, 100, 60, 100)),
          recover(totals[4]) == 60, ceded[4] - recover(totals[4]) == 40)
print(list(maxima = maxima, totals = totals, ceded = ceded, net = net, counts = counts))
