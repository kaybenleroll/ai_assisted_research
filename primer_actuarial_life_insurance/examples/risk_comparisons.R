library(dplyr)

# The same proportional share applies to gross premium and expected claims.
premium <- 1000 * (100000 * 0.01 / 1.03 + 30)
claims <- 1000 * 0.01 * 100000
shares <- tibble(share = c(0, 0.4, 0.6, 1)) |>
  mutate(
    gross_premium = premium,
    ceded_premium = premium * share,
    retained_premium = premium * (1 - share),
    gross_claim = claims,
    ceded_claim = claims * share,
    retained_claim = claims * (1 - share)
  )
print(shares, n = 4, width = Inf)

# Compare the life-only and five-year-certain income schedules.
v <- 1 / 1.03
annuity <- tibble(mortality = c(0.01, 0.005)) |>
  rowwise() |>
  mutate(
    plain = sum(10000 * v ^ (1:10) * (1 - mortality) ^ (1:10)),
    guaranteed = sum(
      10000 * v ^ (1:10) *
        ifelse(1:10 <= 5, 1, (1 - mortality) ^ (1:10))
    ),
    uplift = guaranteed - plain
  ) |>
  ungroup()
print(annuity, n = 2, width = Inf)

# Check independently derived geometric sums and cession boundaries.
uplift_0_005 <- annuity |> filter(mortality == 0.005) |> pull(uplift)
plain_0_005 <- annuity |> filter(mortality == 0.005) |> pull(plain)
uplift_0_01 <- annuity |> filter(mortality == 0.01) |> pull(uplift)
plain_0_01 <- annuity |> filter(mortality == 0.01) |> pull(plain)
stopifnot(abs(plain_0_01 - 80946.063307958) < 1e-8)
stopifnot(abs(uplift_0_01 - 1329.333671100) < 1e-8)
stopifnot(abs(plain_0_005 - 83092.375950334) < 1e-8)
stopifnot(abs(uplift_0_005 - 669.029214000) < 1e-6)
stopifnot((shares |> filter(share == 0) |> pull(ceded_claim)) == 0)
stopifnot((shares |> filter(share == 0.4) |> pull(ceded_claim)) == 400000)
stopifnot((shares |> filter(share == 1) |> pull(retained_claim)) == 0)

# Compare permanent failure with a payment delay in the liquidity sleeve.
recovery <- (shares |> filter(share == 0.4) |> pull(ceded_claim))
failed <- 0.2 * recovery
opening_cash <- 10000
retained_premium <- premium * 0.6
expenses <- 20000
asset_maturity <- 20000
retained_claims <- 600000
buffer <- opening_cash + retained_premium - expenses +
  asset_maturity - retained_claims
delay_gap <- recovery - buffer
cat(sprintf(
  "Failed recovery=%.2f; delay funding gap=%.2f\n", failed, delay_gap
))
stopifnot(failed == 80000)
stopifnot(abs(delay_gap - 389475.728155) < 1e-6)
# First-year certain income and the stipulated year-two asset maturity.
annuity_cash <- tibble(
  year = c(1, 2),
  payment = c(10000, 10000),
  asset_receipt = c(0, 10000)
) |>
  mutate(net_cash = asset_receipt - payment)
first_year_gap <- -(annuity_cash |> filter(year == 1) |> pull(net_cash))
cat(sprintf("Annuity first-year funding gap=%.2f\n", first_year_gap))
stopifnot(first_year_gap == 10000)
