# A separate synthetic portfolio transfer exercise; amounts in £000.
exposure <- 500; paid <- 200; incurred <- 300; factor <- 1.25
historical_event <- 150; future_event_mean <- 100; trend <- .04
expense <- .25; margin <- .05
ultimate <- incurred * factor; unpaid <- ultimate - paid
ordinary <- (ultimate - historical_event) * (1 + trend)
future_loss <- ordinary + future_event_mean
rate <- future_loss * 1000 / exposure / (1 - expense - margin)
stopifnot(ultimate == 375, unpaid == 175, ordinary == 234, future_loss == 334,
          abs(rate - 6680 / 7) < 1e-8)
# The proposed internal limit is a decision trigger, not a capital requirement.
trigger <- 160
stopifnot(unpaid > trigger, unpaid - trigger == 15)
print(list(ultimate = ultimate, unpaid = unpaid, future_loss = future_loss,
           gross_rate = rate, excess = unpaid - trigger))
