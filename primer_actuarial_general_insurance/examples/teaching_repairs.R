# Additional synthetic comparisons; pounds or £000 as labelled.
costs <- c(100, 300)
weighted <- function(counts) sum(counts * costs) / sum(counts)
stopifnot(weighted(c(80, 20)) == 140, weighted(c(20, 80)) == 260)
distribution <- function(p) c((1-p)^2, 2*p*(1-p), p^2)
stopifnot(all(distribution(.5) == c(.25, .5, .25)),
          all(distribution(.25) == c(.5625, .375, .0625)),
          sum(c(0, 100, 200) * distribution(.5)) == 100,
          sum(c(0, 100, 200) * distribution(.25)) == 50)
events <- c(250, 250, 250)
recoveries <- function(restorations) {
  remaining <- 150; restored <- 0; result <- numeric(length(events))
  for (i in seq_along(events)) {
    if (remaining == 0 && restored < restorations) {
      remaining <- 150; restored <- restored + 1
    }
    result[i] <- min(max(events[i] - 100, 0), 150, remaining)
    remaining <- remaining - result[i]
  }
  result
}
stopifnot(all(recoveries(0) == c(150, 0, 0)),
          all(recoveries(1) == c(150, 150, 0)),
          sum(recoveries(1)) - 15 == 285,
          200 + 8 + 12 == 220, 200 + 8 + 12 - 10 == 210)
spatial <- function(intensities) {
  damage <- 100 * intensities * .5
  insured <- pmax(damage - 5, 0)
  event <- sum(insured); ceded <- min(max(event - 10, 0), 20)
  c(damage, event, ceded, event - ceded)
}
stopifnot(all(spatial(c(.5, .1)) == c(25, 5, 20, 10, 10)),
          all(spatial(c(.5, .5)) == c(25, 25, 40, 20, 20)))
exposure <- 360/360 + 180/360; paid <- 40; case <- 30; ultimate <- 100
incurred <- paid + case; ibnr <- ultimate - incurred; unpaid <- ultimate - paid
stopifnot(exposure == 1.5, incurred == 70, ibnr == 30, unpaid == 60)
prior <- 100; old_cl <- incurred * 1.25; new_cl <- incurred * 1.5
old_bf <- incurred + prior * (1 - 1/1.25)
new_bf <- incurred + prior * (1 - 1/1.5)
stopifnot(old_cl == 87.5, old_bf == 90, new_cl == 105,
          abs(new_bf - 310/3) < 1e-10,
          all(c(old_cl, old_bf, new_cl) - paid == c(47.5, 50, 65)),
          abs(new_bf - paid - 190/3) < 1e-10,
          600 + 200 == 800, 600 - 300 + 200 == 500)
present_value <- 100 / 1.05; resources <- 130 - 100; requirement <- 25
stopifnot(abs(present_value - 2000/21) < 1e-10,
          resources == 30, resources/requirement == 1.2)
print(list(selection = c(weighted(c(80, 20)), weighted(c(20, 80))),
           reinstated = recoveries(1), exposure = exposure,
           ibnr = ibnr, unpaid = unpaid))
