# Synthetic event years; monetary inputs and results in £000 unless noted.
library(dplyr)
library(tidyr)
library(tibble)
recovery <- function(loss) {
  if (any(loss < 0)) stop('loss cannot be negative')
  pmin(pmax(loss - 100, 0), 150)
}

calculate <- function(value) {
  events <- tibble(year = c(2, 3, 4, 4, 5),
                   susceptibility = c(.2, .6, .4, .4, .5)) |>
    mutate(gross = round(value * .5 * susceptibility, 8),
           ceded = recovery(gross))
  annual <- events |>
    group_by(year) |>
    summarise(maximum = max(gross), gross = sum(gross),
              ceded = sum(ceded), .groups = "drop") |>
    complete(year = 1:5, fill = list(gross = 0, ceded = 0, maximum = 0)) |>
    mutate(net = gross - ceded)
  years <- split(events$gross, factor(events$year, levels = 1:5))
  gross <- annual$gross
  ceded <- annual$ceded
  net <- annual$net
  maximum <- annual$maximum
  list(years = years, gross = gross, ceded = ceded, net = net, maximum = maximum,
       gross_rate = (315 + mean(gross)) / .70, net_rate = (315 + mean(net) + 110) / .70)
}
base <- calculate(1000)
stopifnot(all(base$gross == c(0,100,300,400,250)), all(base$ceded == c(0,0,150,200,150)),
          all(base$net == c(0,100,150,200,100)), all(base$maximum == c(0,100,300,200,250)),
          all(recovery(c(50,100,200,250,300)) == c(0,0,100,150,150)))
stopifnot(recovery(sum(base$years[[4]])) == 150, base$ceded[4] == 200)
stopifnot(sum(base$maximum > 200) == 2, sum(base$gross > 200) == 3,
          sum(base$maximum >= 200) == 3, sum(base$gross >= 200) == 3,
          sum(base$gross > 0) == 4, sum(base$gross >= 0) == 5)
stopifnot(abs(base$gross_rate - 750) < 1e-8, abs(base$net_rate - 5350 / 7) < 1e-8,
          max(base$net) == 200, max(base$net) - mean(base$net) == 90)
higher <- calculate(1100)
stopifnot(all(abs(higher$gross - c(0,110,330,440,275)) < 1e-8),
          all(abs(higher$ceded - c(0,10,150,240,150)) < 1e-8),
          abs(higher$gross_rate - 780) < 1e-8, abs(higher$net_rate - 780) < 1e-8,
          abs(max(higher$net) - 200) < 1e-8, abs(max(higher$net) - mean(higher$net) - 79) < 1e-8)
# Hand-counted steps: counts out of five years, including the zero-event year.
thresholds <- c(0, 100, 110, 200, 220, 250, 275, 300, 330, 400, 440)
steps <- function(values, inclusive = FALSE) {
  vapply(thresholds, function(t) sum(if (inclusive) values >= t else values > t), numeric(1))
}
stopifnot(all(steps(base$maximum) == c(4,3,3,2,2,1,1,0,0,0,0)),
          all(steps(base$gross) == c(4,3,3,3,3,2,2,1,1,0,0)),
          all(steps(base$maximum, TRUE) == c(5,4,3,3,2,2,1,1,0,0,0)),
          all(steps(base$gross, TRUE) == c(5,4,3,3,3,3,2,2,1,1,0)),
          all(steps(higher$maximum) == c(4,4,3,3,2,2,1,1,0,0,0)),
          all(steps(higher$gross) == c(4,4,3,3,3,3,2,2,1,1,0)),
          all(steps(higher$maximum, TRUE) == c(5,4,4,3,3,2,2,1,1,0,0)),
          all(steps(higher$gross, TRUE) == c(5,4,4,3,3,3,3,2,2,1,1)))
print(list(thresholds = thresholds, base_strict = steps(base$maximum),
           base_aggregate = steps(base$gross), higher_strict = steps(higher$maximum),
           higher_aggregate = steps(higher$gross)))
print(base)
print(higher)

# Nearest-rank 80% annual aggregate quantile, five equally weighted years.
gross_q <- sort(base$gross)[4]
net_q <- sort(base$net)[4]
stopifnot(gross_q == 300, net_q == 150,
          gross_q - mean(base$gross) == 90, net_q - mean(base$net) == 40)
print(list(gross_q = gross_q, net_q = net_q, gross_excess = 90, net_excess = 40))
