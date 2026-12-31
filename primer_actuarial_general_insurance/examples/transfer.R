# A separate synthetic portfolio transfer exercise; amounts in £000.

# Compare unpaid claims with the decision trigger; it is not a capital
# requirement.

exposure <- 500
paid <- 200
incurred <- 300
factor <- 1.25
historical_event <- 150
future_event_mean <- 100
trend <- .04
expense <- .25
margin <- .05
ultimate <- incurred * factor
unpaid <- ultimate - paid
# Remove the historical event before trending ordinary loss; add a future mean.
ordinary_base <- ultimate - historical_event
ordinary <- ordinary_base * (1 + trend)
cat("Ordinary before and after trend (£000):", ordinary_base, ordinary, "\n")
future_loss <- ordinary + future_event_mean
# The retained premium fraction covers the indicated loss after expense and
# margin loadings.
rate <- future_loss * 1000 / exposure / (1 - expense - margin)

print(list(
  ultimate = ultimate, unpaid = unpaid, future_loss = future_loss,
  gross_rate = rate
))

stopifnot(
  ultimate == 375, unpaid == 175, ordinary == 234, future_loss == 334,
  abs(rate - 6680 / 7) < 1e-8
)

# The proposed internal limit is a decision trigger, not a capital requirement.
trigger <- 160
trigger_gap <- unpaid - trigger

stopifnot(unpaid > trigger, unpaid - trigger == 15)

print(list(unpaid_excess_over_trigger = unpaid - trigger))
