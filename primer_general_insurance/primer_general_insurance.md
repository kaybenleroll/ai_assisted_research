# General Insurance Actuarial Practice

## Orientation and Status

A general insurer takes on specified financial consequences of uncertain events in return for premium. The policy describes whose loss is covered, the period, limits, deductibles and exclusions. These terms matter before any calculation: a fire that is covered under one contract may be excluded under another, and a deductible leaves the policyholder responsible for the first part of a covered loss. Insurance transfers specified financial risk; it does not prevent the event or promise to pay every cost associated with it.

This primer is **work in progress**. This first instalment introduces exposure, claims and a pricing bridge. Reserving, experience monitoring, catastrophe modelling, reinsurance and capital require further teaching and independent audit. The numerical case is synthetic, expressed in pounds and designed to expose assumptions; it is not a quotation or professional advice. No actuarial qualification follows from reading it.

Pricing asks what premium is appropriate for future coverage. Reserving instead estimates obligations from past coverage, while capital concerns resources against adverse outcomes under a specified framework. All three use claims information, but they answer different questions and their numbers cannot be substituted for one another. We start with the terms of a policy and a common unit of risk, then move from observed claims to an explicitly conditional future price.

## Policies, Exposure and the Claims Record

A policy has an inception and an expiry. Written premium is associated with coverage issued; earned premium is the portion attributed to coverage already provided under a stated earning rule. **Exposure** measures the amount of risk coverage supplied. For homogeneous annual policies, a policy-year is one policy covered for a full year; a half-year of otherwise comparable cover contributes half a policy-year. This time weighting assumes risk is uniform through the year. Seasonal weather, changing sums insured or cancellations can make that approximation misleading. Written policy counts alone do not measure earned exposure, and a different exposure unit may be more appropriate for another product.

The case begins with 1,000 annual policies starting together on 1 January. At the end of their coverage year they have earned 1,000 policy-years. The valuation at that date contains 100 reported claims, £400,000 paid and £500,000 incurred. Here incurred means paid plus the current case estimates for reported claims, not the eventual total. A later report or revision can change the total. Occurrence date, report date, payment date and valuation date answer different questions: accident-year claims group events by occurrence, while calendar-year payments group cash paid in a calendar period. Comparing either with exposure from another period without adjustment can distort the result. Check duplicates, missing dates, zero or negative records, changes in cover and the reconciliation to source ledgers before treating an extract as experience.

Suppose a selected development factor of 1.2 converts this incurred snapshot to an ultimate estimate of £600,000. It is an assumption, not something established by a single snapshot. Development addresses the maturity of past claims; it is distinct from trend, which projects costs to a future period. Later reserving work must explain how a factor is selected and challenged. The difference between ultimate and paid is not all newly reported claims: it includes the amounts still expected on claims already reported.

## Frequency, Severity and the Cost of Claims

For the same cohort and claim definition, frequency is claim count divided by earned exposure, and average severity is the corresponding loss divided by that count. With 100 claims and 1,000 policy-years, the observed reported frequency is 0.1 claims per policy-year. If, solely for this illustration, the selected ultimate loss is allocated to those same 100 claims, its average is £6,000 per claim. Multiplying frequency by severity gives £600 per policy-year, the same result as ultimate divided by exposure. This identity reconciles totals; it does not show that the observed count is ultimate. If unreported future claims are expected, their count must also be developed before interpreting frequency and severity as ultimate estimates. Payments and claims counts must use compatible coverage, period and gross or net definitions.

A mean does not describe the distribution around it. Many modest losses and a portfolio with rare severe losses can share an average yet require different risk decisions. Exposure changes, a new claims handling process, inflation and random variation can each move the observed average. A small segment may have unstable experience; pooling with a relevant broader group can reduce sampling variation but can also hide genuine differences. Risk classification requires judgement about predictive value, data quality, fairness and applicable local rules, not just a mechanically stable average.

## From Experience to a Future Indication

The historical £600 per policy-year contains a stipulated £300,000 catastrophe occurrence within the £600,000 ultimate; it is not an additional loss. The historical event and future events belong to different periods. The error arises if its historical component is retained in the future loss estimate while a separate future catastrophe allowance is also included. The illustration removes it, trends the remaining £300,000 ordinary ultimate by 5% over a stipulated one-year interval between the average cost dates underlying the historical ultimate and future losses, and obtains £315,000. The selected ultimate must not already include this same future inflation; otherwise the trend would count it twice. This trend is a chosen teaching input, not a forecast supported by the data. A real projection would examine separate frequency and severity movements, timing and changes in exposure mix.

To illustrate a replacement rather than a model, take five stipulated annual event sets in the code below, including a year with no event. Their gross annual mean is £210,000. They are a toy catalogue, not enough evidence for the tail or a calibrated catastrophe model. Adding that mean to the trended ordinary amount gives £525,000 expected gross loss for the 1,000 future policy-years. We assume the exposure basis and mix remain comparable. In practice, analyse both ordinary and catastrophe risk, avoid overlap, and account for uncertainty and policy conditions.

Assume variable expenses are 25% of premium and a target margin is 5% of premium. The remaining 70% must fund expected loss. Dividing £525,000 by 1,000 and then by 0.70 gives a gross indication of £750 per policy-year. These percentages are assumptions on premium, not additions to loss. A fixed expense per policy would enter the numerator; treating it as both fixed and a percentage would count it twice. Investment income, taxes and other costs are omitted. The denominator must remain positive. An indication is a conditional calculation for a future period, not automatically a filed rate, actual premium or regulatory decision. The CAS study note on [premium trend](https://www.casact.org/abstract/introduction-premium-trend) explains the prospective balance and why average premium per exposure can change even without a rate change.

An occurrence excess-of-loss treaty illustrates a separate net basis. For each event, recovery is the loss above a £100,000 retention, capped at £150,000. Applying it event by event gives a £100,000 mean annual ceded loss in this toy catalogue. Subtract that from the gross expected loss and add an assumed £110,000 treaty cost: the net cost basis is £535,000, and the same expense and margin assumptions give approximately £764.29 per policy-year. Net is higher here because the assumed treaty cost exceeds mean recovery; this says nothing about whether the protection is worth buying. We assume full recovery and omit reinstatements, timing, counterparty risk and other treaty terms. The gross indication excludes treaty cost and recoveries; the net indication includes both. A recovery cannot be subtracted from a gross loss and then ignored when interpreting the resulting rate.

### Comparing the Indication with Existing Premium

An indicated rate and a rate change are different quantities. Suppose historical earned premium was £700,000 and an on-levelling factor of 1.10 adjusts it to £770,000 at the selected current rate level, with the same exposure and mix. The indicated gross premium for that exposure is £750,000, so the implied change is approximately −2.60%. This is a deliberately supplied aggregate factor: actual on-levelling requires the timing and earning of each rate change, and changes in mix and premium trend can require further adjustment. On-levelling removes the effect of past rate changes from the comparison; it is not a loss inflation trend. The CAS paper on [earned premium rate adjustment factors](https://www.casact.org/abstract/generalized-earned-premium-rate-adjustment-factors) discusses how policy terms and the timing of rate changes affect the adjustment. The comparison assumes the current premium and indicated cost refer to compatible coverage, exposure and gross basis. Changing those assumptions changes the answer.

## Reproducing the Calculation

The standalone Python and R programmes below use the same stipulated inputs, including the two-event fourth year. They check hand-derived benchmarks and the frequency–severity identity independently of agreement between languages. Values are pounds unless described as rates or proportions; rates are per policy-year. Assertions allow absolute tolerance 0.00000001 and relative tolerance 0.0000000001. The checks include treaty attachment and exhaustion. They test arithmetic, not the adequacy of the assumptions. The examples require no input files or network.

```{.python #pricing-python}
"""Synthetic portfolio, pounds and policy-years; not a commercial quote."""
from math import isclose

exposure, claims, incurred, paid = 1000, 100, 500000, 400000
factor, event_ultimate, trend = 1.2, 300000, 0.05
annual_events = [[], [100000], [300000], [200000, 200000], [250000]]
retention, limit, treaty_cost = 100000, 150000, 110000
expense, margin = 0.25, 0.05
historical_premium, on_level_factor = 700000, 1.10
assert exposure > 0 and claims > 0 and 0 <= expense + margin < 1
ultimate = incurred * factor
frequency, severity = claims / exposure, ultimate / claims
ordinary = (ultimate - event_ultimate) * (1 + trend)
annual_gross = [sum(year) for year in annual_events]
annual_ceded = [sum(min(max(x - retention, 0), limit) for x in year)
                for year in annual_events]
annual_net = [g - c for g, c in zip(annual_gross, annual_ceded)]
assert annual_gross == [0, 100000, 300000, 400000, 250000]
assert max(x for year in annual_events for x in year) == 300000
assert max(annual_gross) == 400000 and max(annual_net) == 200000
assert max(annual_net) - sum(annual_net) / len(annual_net) == 90000
mean_gross = sum(annual_gross) / len(annual_gross)
mean_ceded = sum(annual_ceded) / len(annual_ceded)
gross_loss = ordinary + mean_gross
net_loss = gross_loss - mean_ceded + treaty_cost
gross_rate = gross_loss / exposure / (1 - expense - margin)
net_rate = net_loss / exposure / (1 - expense - margin)
on_level = historical_premium * on_level_factor
rate_change = gross_rate * exposure / on_level - 1
# Hand-derived benchmarks in pounds, policy-years and proportions.
expected = [600000, .1, 6000, 315000, 210000, 100000,
            750, 5350 / 7, 770000, -2 / 77]
actual = [ultimate, frequency, severity, ordinary, mean_gross, mean_ceded,
          gross_rate, net_rate, on_level, rate_change]
assert all(isclose(a, b, rel_tol=1e-10, abs_tol=1e-8)
           for a, b in zip(actual, expected))
assert isclose(frequency * severity, ultimate / exposure)
assert paid <= incurred <= ultimate and event_ultimate <= ultimate
assert min(max(50000 - retention, 0), limit) == 0
assert min(max(200000 - retention, 0), limit) == 100000
assert min(max(300000 - retention, 0), limit) == limit
for name, value in zip(["ultimate", "frequency", "severity", "ordinary",
                        "cat mean", "ceded mean", "gross rate", "net rate",
                        "on-level premium", "rate change"], actual):
    print(f"{name}: {value:.4f}")
```

The equivalent R programme uses base R and the same hand targets:

```{.r #pricing-r}
# Synthetic portfolio, pounds and policy-years; not a commercial quote.
exposure <- 1000; claims <- 100; incurred <- 500000; paid <- 400000
factor <- 1.2; event_ultimate <- 300000; trend <- 0.05
annual_events <- list(numeric(0), c(100000), c(300000), c(200000, 200000), c(250000))
retention <- 100000; limit <- 150000; treaty_cost <- 110000
expense <- 0.25; margin <- 0.05
historical_premium <- 700000; on_level_factor <- 1.10
stopifnot(exposure > 0, claims > 0, expense + margin >= 0, expense + margin < 1)
ultimate <- incurred * factor
frequency <- claims / exposure; severity <- ultimate / claims
ordinary <- (ultimate - event_ultimate) * (1 + trend)
annual_gross <- vapply(annual_events, sum, numeric(1))
annual_ceded <- vapply(annual_events, function(y) sum(pmin(pmax(y - retention, 0), limit)), numeric(1))
annual_net <- annual_gross - annual_ceded
stopifnot(identical(annual_gross, c(0, 100000, 300000, 400000, 250000)),
          max(unlist(annual_events)) == 300000, max(annual_gross) == 400000,
          max(annual_net) == 200000, max(annual_net) - mean(annual_net) == 90000)
mean_gross <- mean(annual_gross); mean_ceded <- mean(annual_ceded)
gross_loss <- ordinary + mean_gross
net_loss <- gross_loss - mean_ceded + treaty_cost
gross_rate <- gross_loss / exposure / (1 - expense - margin)
net_rate <- net_loss / exposure / (1 - expense - margin)
on_level <- historical_premium * on_level_factor
rate_change <- gross_rate * exposure / on_level - 1
# Hand-derived benchmarks in pounds, policy-years and proportions.
expected <- c(600000, .1, 6000, 315000, 210000, 100000,
              750, 5350 / 7, 770000, -2 / 77)
actual <- c(ultimate, frequency, severity, ordinary, mean_gross, mean_ceded,
            gross_rate, net_rate, on_level, rate_change)
stopifnot(all(abs(actual - expected) <= 1e-8 + 1e-10 * abs(expected)))
stopifnot(abs(frequency * severity - ultimate / exposure) < 1e-8,
          paid <= incurred, incurred <= ultimate, event_ultimate <= ultimate)
recover <- function(x) min(max(x - retention, 0), limit)
stopifnot(recover(50000) == 0, recover(200000) == 100000, recover(300000) == limit)
names(actual) <- c("ultimate", "frequency", "severity", "ordinary", "cat mean",
                   "ceded mean", "gross rate", "net rate", "on-level premium", "rate change")
print(round(actual, 4))
```

The two programmes reproduce the arithmetic rather than establishing that the catalogue, trend or treaty cost is suitable. The prospective ordinary loss and event allowance must be revisited if the portfolio, cover or risk environment changes. In particular, five stipulated years cannot establish a dependable catastrophe distribution. Later work must connect the selected historical ultimate to a documented reserving method, build a defensible event model and examine sensitivities before a decision is made.
