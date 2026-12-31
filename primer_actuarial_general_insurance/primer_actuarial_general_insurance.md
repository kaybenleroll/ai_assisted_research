# General Insurance Actuarial Practice

## Orientation and Status

A general insurer takes on specified financial consequences of uncertain events in return for premium. The policy describes whose loss is covered, the period, limits, deductibles and exclusions. These terms matter before any calculation: a fire that is covered under one contract may be excluded under another, and a deductible leaves the policyholder responsible for the first part of a covered loss. Insurance transfers specified financial risk; it does not prevent the event or promise to pay every cost associated with it.

This primer develops exposure, pricing, unpaid claims, catastrophe and reinsurance, reporting and portfolio decisions through a connected teaching case. The numerical case is synthetic, expressed in pounds and designed to expose assumptions; the catastrophe illustration is not a calibrated model. The material is not a quotation or professional advice, and reading it does not confer an actuarial qualification.

Pricing asks what premium is appropriate for future coverage. Reserving instead estimates obligations from past coverage, while capital concerns resources against adverse outcomes under a specified framework. All three use claims information, but they answer different questions and their numbers cannot be substituted for one another. We start with the terms of a policy and a common unit of risk, then move from observed claims to an explicitly conditional future price.

The reader needs elementary algebra and comfort with tables, but no actuarial training or calculus. The Python examples use pandas and NumPy, and the R examples use dplyr, tidyr, and tibble. The stochastic reserving examples also use Python's chainladder or R's ChainLadder. The repository provides pinned runtimes for these dependencies. Choose one language and run each standalone script in a fresh session. Where a script appears in stages, keep its session open between stages and follow its links. Other scripts reuse names for different examples. No input files or network access are required once the dependencies are installed. Read the policy, exposure and claim-record sections first; they define the common units and dates. The pricing and unpaid-claims sections then answer different questions using that record. The catastrophe section follows events through policy and reinsurance terms, and the financial-decision section brings the separate results into reporting and liquidity discussions. Readers seeking a particular decision can use the contents and local recaps; complete Python and R checks can be read after the associated reasoning. Further Reading identifies sources and the questions they help answer.

For a sensitivity test, change one input in a fresh copy. Predict which results should move and which should stay fixed. Read the named results before the checks against the original data. A changed input can make a check fail and stop the script before the next stage. Restore the original input to continue, or revise the expected result only after calculating it independently.

An occurrence-triggered liability policy generally responds to a covered occurrence during its period even when the claim is reported later, subject to its wording. A claims-made policy generally requires a claim to be made during the policy period, and its retroactive date, notice conditions and any extended reporting period can restrict or extend the result. For example, an event in December and a first claim in January straddle two calendar years: an occurrence policy covering December may respond, while a claims-made policy expiring in December may not respond to the January claim unless its terms provide otherwise. These are simplified alternatives, not a coverage opinion; the event, claim, notice and definitions must all satisfy the actual contract. The [NAIC's medical malpractice insurance overview](https://content.naic.org/insurance-topics/medical-malpractice-insurance) describes these two broad policy types. Different triggers also change the appropriate cohort and data needed for pricing or reserving.

**Source verification.** Verified against primary sources for sections 1–9; unverified claims are flagged inline. Check current versions and local applicability before use.

## Policies, Exposure and the Claims Record

A policy has an inception and an expiry. Written premium is associated with coverage issued; earned premium is the portion attributed to coverage already provided under a stated earning rule. **Exposure** measures the amount of risk coverage supplied. For homogeneous annual policies, a policy-year is one policy covered for a full year; a half-year of otherwise comparable cover contributes half a policy-year. This time weighting assumes risk is uniform through the year. Seasonal weather, changing sums insured or cancellations can make that approximation misleading. Written policy counts alone do not measure earned exposure, and a different exposure unit may be more appropriate for another product.

A small denominator example makes the boundary concrete. One policy runs from 1 January 2024 up to 1 January 2025 and another from 1 January up to 1 July 2024; end dates are excluded. The leap year has 366 days and the shorter interval has 182. Under a uniform time-on-risk convention they earn 1 + 182/366, approximately 1.4973 policy-years, not two. If the same coverage-period losses were £300, their loss per earned policy-year would be approximately £200.36. Two policy counts would give £150, a different and misleading denominator for that exposure measure. The convention can fail for seasonal risk; match the loss period, coverage and unit to the exposure rather than assuming time is always the right base.

### What Different Policies Promise

Start with three fictional customers. A household property policy may cover specified damage to a house during its policy period, subject to perils, exclusions, deductible and limit. A motor policy may cover a driver's liability to another person, damage to the insured vehicle, or both, depending on the purchased sections and local requirements. A business professional-liability policy may respond to a claim alleging an error in professional services. These are different promises: the same flood can damage a house and a car, while a professional-liability dispute need not involve physical damage. A product name alone cannot establish coverage; the actual wording, insured interest and local law decide.

The date that triggers a liability policy can change which contract is examined. Suppose a professional does work in December and the client first makes a claim the following February. If the stipulated occurrence trigger is satisfied in December, the contract covering that occurrence may respond even though notice arrives later. Under a claims-made contract, the February claim must generally satisfy the applicable reporting period and retroactive-date conditions; an extended reporting endorsement may alter the period. Establish what the contract calls an occurrence or claim and when notice was given before assigning a policy year. The [NAIC discussion of medical malpractice cover](https://content.naic.org/cipr-topics/medical-malpractice-insurance) describes these broad alternatives in a US context; other jurisdictions and individual wordings differ.

### An Individual Policy and Claims Extract

Before using an aggregate portfolio, inspect the records that could produce one. The following separate synthetic example has three policies: P1 runs for all of leap-year 2024, P2 ends on 1 July, and P3 has no claims. P1 has two claims, including C2, reported after the first valuation. Each policy has a premium in pounds; all three premiums are assumed earned over their effective coverage. The dates and values are teaching inputs, not an extract from a real insurer.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<12\baselineskip\newpage\fi
```

The first rows are shown here before the code. Dates use the ISO year-month-day format and monetary amounts are pounds.

| Policy | Start | End (exclusive) | Premium |
|---|---|---|---:|
| P1 | 2024-01-01 | 2025-01-01 | 366 |
| P2 | 2024-01-01 | 2024-07-01 | 182 |
| P3 | 2024-01-01 | 2025-01-01 | 366 |

| Claim | Policy | Occurred | Reported |
|---|---|---|---|
| C1 | P1 | 2024-03-01 | 2024-03-05 |
| C2 | P1 | 2024-12-20 | 2025-01-10 |
| C3 | P2 | 2024-05-01 | 2024-05-04 |

| Claim | Date | Incremental payment | Case estimate after movement |
|---|---|---:|---:|
| C1 | 2024-03-05 | 0 | 200 |
| C1 | 2024-06-01 | 100 | 150 |
| C2 | 2025-01-10 | 0 | 300 |
| C3 | 2024-05-04 | 0 | 100 |

The claims table links each event to its policy. The movements table records incremental payments and replacement case estimates. At 31 December C2 is not yet known: C1 has £100 paid and £150 outstanding, and C3 has £100 outstanding, giving £350 incurred. At 1 February the late report adds £300, giving £650. The earlier snapshot must not include that later information. Dividing the two reported claims by 2 + 182/366 earned policy-years gives an observed frequency of about 0.801 claims per policy-year; £350 divided by two gives observed incurred severity of £175. These are immature observed amounts, not ultimate losses or a future price. The policy with no claims remains in the exposure denominator.

Try changing only the 1 June case estimate for C1 from £150 to £160. Both snapshots gain £10 of incurred loss, but the December claim count and exposure stay fixed. The December severity rises to £180. Read the results before the checks against the original records.

The complete examples print the records and check their links and dates. They use a uniform earning convention and exclude the coverage end date. A cancellation, seasonal risk, endorsements or inconsistent reporting would need further treatment. The scripts also generate the same 300-policy synthetic book in each language using deterministic arithmetic rules. Policy dates, limits, deductibles and premiums vary; each policy has zero, one or two claims, with varying report delays and case estimates. For example, policy P001 starts on 2 January, has 181 days of cover, a £200 deductible and one generated claim; its claim occurs on 1 February and is reported on 13 February with an initial £735 estimate. The generator assigns counts and terms using modular arithmetic, which deliberately balances the deductible groups; their similar frequencies are built into the fixture, not evidence about customer behaviour. These deliberately simple relationships are not calibrated and must not be interpreted as realistic statistical dependence.

For the larger book, the examples compare reported-claim frequency by deductible in calendar 2024. They clip each policy at 1 January 2025 before dividing covered days by 366; later coverage belongs to a different period. A difference in observed frequency is a prompt to investigate mix and reporting, not evidence that the deductible caused it. For a deliberately simplified indication, the examples divide each group’s initial reported case estimates by its reported claims for severity, and by earned exposure for pure premium. Dividing pure premium by 0.70 adds a stipulated 30% expense and margin share of premium. For the £100 deductible group, £74,440 over 19,314/366 policy-years gives approximately £1,411 per policy-year, or £2,015 after that loading. This is a diagnostic calculation, not an actual quote: reported cases are immature, and no development, trend or unreported claims are included. This small case is independent of the aggregate case that follows.

To reconcile premium, treat the premium field as the full term amount written at inception. Earn it uniformly over the actual term. For example, P154 runs from 4 February 2024 up to 3 January 2025, excluding the end date. Of 334 covered days, 332 fall in 2024. The exposure is 332/366 policy-years, but the earned premium is £235 × 332/334 = £233.59 to the nearest penny. The remaining £1.41 belongs to 2025. Using 366 as the premium denominator would leave part of the £235 unearned even after expiry.

Across the book, 26 policies extend into 2025. Sum the unrounded amounts before rounding to pennies. Of £101,790 written, £101,074.04 is earned in 2024 and £715.96 remains unearned at year end. This calculation assumes no endorsements, cancellations, or return premiums. A mid-term change would require matching each premium adjustment to the cover it buys.

Each deductible group has 75 policies and 75 reported claims. Earned exposure differs slightly, from about 52.12 to 52.77 policy-years, giving observed frequencies of about 1.42–1.44. The similarity here follows the constructed inputs; it is not a finding about actual policyholders. The figure uses the same calculated table as the Python example.

![Bar chart of reported claims per earned policy-year for four synthetic deductible groups, all close to 1.4.](figures/policy_frequency.png){width=80%}

The same synthetic claims can also be followed into reserving. The scripts add an initial case estimate at report, a payment of 40% of that estimate 30 days later, and settlement of the remaining 60% 90 days after report. The first payment determines both the revised case estimate and the final payment. For a 30 September valuation, use only payments through that date to build the paid development triangle. Withhold the complete settlement histories from the projection. The example requires this valuation date. At 30 June the age-three observation for Q1 would still be missing, so the script rejects the change. Accident-quarter rows and development-quarter columns show cumulative paid amounts. The examples select the first quarter's age-two to age-three factor to project the second quarter's age-two paid amount, then subtract that paid amount to obtain a simplified unpaid estimate. The observed cumulative amounts (pounds) are:

| Accident quarter | Age 1 | Age 2 | Age 3 |
|---|---:|---:|---:|
| Q1 | 9,996 | 178,626 | 233,790 |
| Q2 | 24,916 | 62,290 | Not yet observed |
| Q3 | 0 | Not yet observed | Not yet observed |

The zero for Q3 is observed in this synthetic ledger: the generator stipulates that the entire book has no Q3 occurrences. In an actual valuation, unreported Q3 claims may still exist. Later development cells are unobserved, not zero. The selected factor is 233,790 / 178,626, about 1.309. Applied to £62,290, it gives an ultimate of about £81,527 and unpaid of about £19,237. One observed link cannot establish a stable pattern: the generated settlement rules are artificial, the factor may not persist and unreported claims and expenses need separate consideration. Freeze that projection before opening the full histories.

Now audit the result. Select claims by occurrence from 1 April to 30 June, then sum all payments and inspect the last movement on each claim. All 50 Q2 claims occurred by 29 April. The last report was on 31 May, so the final 90-day settlement fell on 29 August. Every closing case estimate is zero. Full payments total £62,290, with no Q2 payments after 30 September. The realised age-three cumulative amount is therefore £62,290, a factor of 1.00. The estimate overstates unpaid by about £19,237.

The holdout here is the eventual outcome, including the absence of further payments. No payment rows were hidden after September. At valuation you could already see the closed claims and question whether Q1's later emergence applied to this unusually early cluster of Q2 occurrences. You could not establish the absence of future late reports or reopenings from the paid triangle alone. In this synthetic book the generator excludes them. Test a revised selection on another cohort before relying on it. The later [pricing](#from-experience-to-a-future-indication) and [reserving](#estimating-unpaid-claims) sections develop these decisions further using a separate aggregate case.



The stages below run in order: later snippets use tables created earlier. The complete standalone scripts contain all five stages. First, inspect the three-policy example and reconstruct what was known at each date.

**Python:**

```{.python #policy-records-python}
"""Follow individual synthetic policies into dated claims experience."""
import pandas as pd

# Dates use an inclusive start and an exclusive coverage end.
policies = pd.DataFrame({
    "policy_id": ["P1", "P2", "P3"],
    "start": pd.to_datetime(["2024-01-01"] * 3),
    "end": pd.to_datetime(["2025-01-01", "2024-07-01", "2025-01-01"]),
    "premium": [366, 182, 366],
})

claims = pd.DataFrame({
    "claim_id": ["C1", "C2", "C3"],
    "policy_id": ["P1", "P1", "P2"],
    "occurred": pd.to_datetime(["2024-03-01", "2024-12-20", "2024-05-01"]),
    "reported": pd.to_datetime(["2024-03-05", "2025-01-10", "2024-05-04"]),
})

# Payments are incremental; case estimates replace earlier snapshots.
movements = pd.DataFrame({
    "claim_id": ["C1", "C1", "C2", "C3"],
    "date": pd.to_datetime(["2024-03-05", "2024-06-01", "2025-01-10", "2024-05-04"]),
    "payment": [0, 100, 0, 0],
    "case": [200, 150, 300, 100],
})

# Check links and dates before aggregating, including the no-claim policy.
unique_policy_ids = policies.policy_id.is_unique
unique_claim_ids = claims.claim_id.is_unique
assert unique_policy_ids and unique_claim_ids
linked = claims.merge(policies, on="policy_id", how="left", validate="many_to_one")
assert linked.start.notna().all()
assert ((linked.occurred >= linked.start) & (linked.occurred < linked.end)).all()
reports_follow_occurrence = (linked.reported >= linked.occurred).all()
assert reports_follow_occurrence
movements_have_claims = movements.claim_id.isin(claims.claim_id).all()
assert movements_have_claims
report_dates = movements.claim_id.map(claims.set_index("claim_id").reported)
assert (movements.date >= report_dates).all()

policies["exposure"] = (policies.end - policies.start).dt.days / 366
print("Policies and earned exposure:\n", policies.to_string(index=False))
print("Claims:\n", claims.to_string(index=False))
print("Movements:\n", movements.to_string(index=False))


def claim_snapshot(valuation):
    known = claims.loc[claims.reported <= valuation, ["claim_id", "policy_id"]]
    history = movements.loc[movements.date <= valuation].merge(known, on="claim_id")
    paid = history.groupby("claim_id")["payment"].sum()
    case = history.sort_values("date").groupby("claim_id")["case"].last()
    return {"claims": len(known), "incurred": (paid + case).sum()}


december = claim_snapshot(pd.Timestamp("2024-12-31"))
february = claim_snapshot(pd.Timestamp("2025-02-01"))
print("December snapshot (£):", december)
print("February snapshot (£):", february)

# Use the December reports for both rates, including P3 in earned exposure.
exposure = policies.exposure.sum()
print("Earned policy-years:", exposure)
frequency = december["claims"] / exposure
severity = december["incurred"] / december["claims"]
print("December claims per policy-year:", frequency)
print("December incurred per claim (£):", severity)

# Hand targets for the original fixture.
assert abs(exposure - (2 + 182 / 366)) < 1e-12
assert december == {"claims": 2, "incurred": 350}
assert february == {"claims": 3, "incurred": 650}
assert severity == 175
```

**R:**

```{.r #policy-records-r}
# Follow individual synthetic policies into dated claims experience.
library(dplyr)
library(tibble)

# Dates use an inclusive start and an exclusive coverage end.
policies <- tibble(
  policy_id = c("P1", "P2", "P3"),
  start = as.Date(rep("2024-01-01", 3)),
  end = as.Date(c("2025-01-01", "2024-07-01", "2025-01-01")),
  premium = c(366, 182, 366)
)

claims <- tibble(
  claim_id = c("C1", "C2", "C3"),
  policy_id = c("P1", "P1", "P2"),
  occurred = as.Date(c("2024-03-01", "2024-12-20", "2024-05-01")),
  reported = as.Date(c("2024-03-05", "2025-01-10", "2024-05-04"))
)

# Payments are incremental; case estimates replace earlier snapshots.
movements <- tibble(
  claim_id = c("C1", "C1", "C2", "C3"),
  date = as.Date(c("2024-03-05", "2024-06-01", "2025-01-10", "2024-05-04")),
  payment = c(0, 100, 0, 0),
  case = c(200, 150, 300, 100)
)

# Check links and dates before aggregating, including the no-claim policy.
unique_policy_ids <- !anyDuplicated(policies$policy_id)
unique_claim_ids <- !anyDuplicated(claims$claim_id)
stopifnot(unique_policy_ids, unique_claim_ids)
linked <- claims |> left_join(policies, by = "policy_id")
known_policies <- !anyNA(linked$start)
within_coverage <- all(
  linked$occurred >= linked$start & linked$occurred < linked$end
)
reports_follow_occurrence <- all(linked$reported >= linked$occurred)

stopifnot(known_policies, within_coverage, reports_follow_occurrence)
checked_movements <- movements |> left_join(claims, by = "claim_id")
stopifnot(
  !anyNA(checked_movements$reported),
  all(checked_movements$date >= checked_movements$reported)
)

policies <- policies |> mutate(exposure = as.numeric(end - start) / 366)
print(policies)
print(claims)
print(movements)

claim_snapshot <- function(valuation) {
  known <- claims |>
    filter(reported <= valuation) |>
    select(claim_id, policy_id)
  history <- movements |>
    filter(date <= valuation) |>
    inner_join(known, by = "claim_id")
  summary <- history |>
    arrange(date) |>
    group_by(claim_id) |>
    summarise(paid = sum(payment), case = last(case), .groups = "drop")
  list(claims = nrow(known), incurred = sum(summary$paid + summary$case))
}

december <- claim_snapshot(as.Date("2024-12-31"))
february <- claim_snapshot(as.Date("2025-02-01"))
print(list(december = december, february = february))

# Use the December reports for both rates, including P3 in earned exposure.
exposure <- sum(policies$exposure)
cat("Earned policy-years:", exposure, "\n")
frequency <- december$claims / exposure
severity <- december$incurred / december$claims
cat("December claims per policy-year:", frequency, "\n")
cat("December incurred per claim (£):", severity, "\n")

# Hand targets for the original fixture.
stopifnot(
  abs(exposure - (2 + 182 / 366)) < 1e-12,
  december$claims == 2, december$incurred == 350,
  february$claims == 3, february$incurred == 650, severity == 175
)
```

Next, construct a larger synthetic book with varied terms and linked claims.

**Python:**

```{.python #policy-portfolio-python}
# Construct the same varied synthetic book in both languages. These simple
# arithmetic rules are teaching assumptions, not calibrated distributions.
ids = pd.Series(range(1, 301))
large_policies = pd.DataFrame({
    "policy_id": ids.map(lambda n: f"P{n:03d}"),
    "start": pd.Timestamp("2024-01-01") + pd.to_timedelta(ids % 60, unit="D"),
    "duration": 180 + ids % 181,
    "premium": 200 + (ids % 9) * 35,
    "deductible": 100 + (ids % 4) * 100,
    "limit": 10000 + (ids % 5) * 5000,
})
large_policies["end"] = (
    large_policies.start + pd.to_timedelta(large_policies.duration, unit="D")
)

# Some policies have no claims, some one, and some two.
large_claims = large_policies.loc[large_policies.index.repeat(ids % 3)].copy()
large_claims["claim_number"] = large_claims.groupby("policy_id").cumcount() + 1
large_claims["claim_id"] = (
    large_claims.policy_id + "-C" + large_claims.claim_number.astype(str)
)
large_claims["occurred"] = large_claims.start + pd.to_timedelta(
    30 * large_claims.claim_number, unit="D"
)
large_claims["reported"] = large_claims.occurred + pd.to_timedelta(
    2 + large_claims["premium"] % 45, unit="D"
)
large_claims["case"] = 500 + large_claims["premium"] * large_claims.claim_number
large_movements = large_claims[["claim_id", "reported", "case"]].rename(
    columns={"reported": "date"}
)
large_movements = large_movements.assign(payment=0)
assert large_policies.policy_id.is_unique and large_claims.claim_id.is_unique
assert large_claims.policy_id.isin(large_policies.policy_id).all()
assert (
    (large_claims.occurred >= large_claims.start)
    & (large_claims.occurred < large_claims.end)
).all()
assert (large_claims.reported >= large_claims.occurred).all()
assert len(large_policies) == 300 and len(large_claims) == 300
print("Synthetic portfolio sample:\n", large_policies.head().to_string(index=False))
print("Synthetic claim sample:\n", large_claims.head().to_string(index=False))

```

**R:**

```{.r #policy-portfolio-r}
# Construct the same varied synthetic book in both languages. These simple
# arithmetic rules are teaching assumptions, not calibrated distributions.
ids <- 1:300
large_policies <- tibble(
  policy_id = sprintf("P%03d", ids),
  start = as.Date("2024-01-01") + ids %% 60,
  duration = 180 + ids %% 181,
  premium = 200 + (ids %% 9) * 35,
  deductible = 100 + (ids %% 4) * 100,
  limit = 10000 + (ids %% 5) * 5000
) |> mutate(end = start + duration)

# Some policies have no claims, some one, and some two.
large_claims <- large_policies |>
  mutate(claim_count = ids %% 3) |>
  tidyr::uncount(claim_count) |>
  group_by(policy_id) |>
  mutate(claim_number = row_number()) |>
  ungroup() |>
  mutate(
    claim_id = paste0(policy_id, "-C", claim_number),
    occurred = start + 30 * claim_number,
    reported = occurred + 2 + premium %% 45,
    case = 500 + premium * claim_number
  )
large_movements <- large_claims |>
  transmute(claim_id, date = reported, case, payment = 0)
stopifnot(
  !anyDuplicated(large_policies$policy_id),
  !anyDuplicated(large_claims$claim_id),
  all(large_claims$policy_id %in% large_policies$policy_id),
  all(large_claims$occurred >= large_claims$start),
  all(large_claims$occurred < large_claims$end),
  all(large_claims$reported >= large_claims$occurred),
  nrow(large_policies) == 300, nrow(large_claims) == 300
)
print(head(large_policies))
print(large_claims |>
        select(policy_id, claim_id, occurred, reported, case) |>
        head() |> as.data.frame())

```

Then measure exposure and observed experience by deductible, and turn these immature costs into a deliberately simplified indication.

**Python:**

```{.python #policy-pricing-python}
# Restrict earned exposure to calendar 2024; policies may continue into 2025.
end_of_year = pd.Timestamp("2025-01-01")
large_policies["earned_days"] = (
    large_policies.end.clip(upper=end_of_year) - large_policies.start
).dt.days
large_policies["exposure_2024"] = large_policies.earned_days / 366
# Allocate each term premium over its own duration, including days in 2025.
large_policies["earned"] = (
    large_policies.premium * large_policies.earned_days / large_policies.duration
)
large_policies["deferred"] = large_policies.premium - large_policies.earned
premium_totals = large_policies[["premium", "earned", "deferred"]].sum()
print("Written, earned in 2024 and deferred to 2025 (£):")
print(premium_totals.round(2))
crossing = large_policies.set_index("policy_id").loc["P154"]
crossings = (large_policies.end > end_of_year).sum()
print("Policies extending into 2025:", crossings)
print("P154:", crossing.to_dict())

observed = large_claims.loc[large_claims.reported < end_of_year]
experience = large_policies.groupby("deductible", as_index=False).agg(
    policies=("policy_id", "size"), exposure=("exposure_2024", "sum")
)
claim_counts = observed.groupby("deductible").size().rename("claims")
experience = experience.join(claim_counts, on="deductible").fillna({"claims": 0})
experience["frequency"] = experience.claims / experience.exposure
print("2024 experience by deductible:\n", experience.to_string(index=False))

# Treat the initial case estimates as observed costs, not developed ultimates.
costs = observed.groupby("deductible")["case"].sum().rename("observed_cost")
experience = experience.join(costs, on="deductible")
experience["severity"] = experience.observed_cost / experience.claims
experience["pure_premium"] = experience.observed_cost / experience.exposure
# A stipulated 30% of premium covers expenses and margin.
experience["indicated_rate"] = experience.pure_premium / 0.70

print("Illustrative experience and indications:\n", experience.to_string(index=False))

# Fixed checks for the original policy and claim records.
assert crossing.earned_days == 332 and crossing.duration == 334
assert round(crossing.earned, 2) == 233.59 and round(crossing.deferred, 2) == 1.41
assert crossings == 26
assert premium_totals.round(2).tolist() == [101790, 101074.04, 715.96]
assert experience.policies.sum() == 300 and experience.claims.sum() == len(observed)
assert (large_policies.earned_days <= large_policies.duration).all()
# Independently enumerated integer day and claim-cost totals, by deductible.
assert experience.policies.tolist() == [75, 75, 75, 75]
assert experience.claims.tolist() == [75, 75, 75, 75]
assert experience.observed_cost.tolist() == [74440, 74020, 73705, 73915]
assert all(abs(experience.exposure * 366 - [19314, 19077, 19138, 19199]) < 1e-8)

```

**R:**

```{.r #policy-pricing-r}
# Restrict earned exposure to calendar 2024; policies may continue into 2025.
end_of_year <- as.Date("2025-01-01")
large_policies <- large_policies |>
  mutate(
    earned_days = as.numeric(pmin(end, end_of_year) - start),
    exposure_2024 = earned_days / 366,
    # Premium is for the full term, including any days in 2025.
    earned = premium * earned_days / duration,
    deferred = premium - earned
  )
premium_totals <- large_policies |>
  summarise(written = sum(premium), earned = sum(earned), deferred = sum(deferred))
cat(sprintf("Written, earned in 2024 and deferred to 2025 (£): %.2f %.2f %.2f\n",
            premium_totals$written, premium_totals$earned, premium_totals$deferred))
crossing_policy <- large_policies |> filter(policy_id == "P154")
crossings <- sum(large_policies$end > end_of_year)
cat("Policies extending into 2025:", crossings, "\n")
print(as.data.frame(crossing_policy), digits = 10)

observed <- large_claims |> filter(reported < end_of_year)
experience <- large_policies |>
  group_by(deductible) |>
  summarise(policies = n(), exposure = sum(exposure_2024), .groups = "drop") |>
  left_join(observed |> count(deductible, name = "claims"),
            by = "deductible") |>
  mutate(claims = coalesce(claims, 0L), frequency = claims / exposure)
print(experience)

# Treat initial case estimates as observed costs, not developed ultimates.
costs <- observed |>
  group_by(deductible) |>
  summarise(observed_cost = sum(case), .groups = "drop")
experience <- experience |>
  left_join(costs, by = "deductible") |>
  mutate(
    severity = observed_cost / claims,
    pure_premium = observed_cost / exposure,
    # A stipulated 30% of premium covers expenses and margin.
    indicated_rate = pure_premium / 0.70
  )

print(as.data.frame(experience), digits = 10)

# Fixed checks for the original policy and claim records.
stopifnot(
  nrow(crossing_policy) == 1, crossing_policy$earned_days == 332,
  crossing_policy$duration == 334, round(crossing_policy$earned, 2) == 233.59,
  round(crossing_policy$deferred, 2) == 1.41,
  crossings == 26,
  premium_totals$written == 101790,
  round(premium_totals$earned, 2) == 101074.04,
  round(premium_totals$deferred, 2) == 715.96
)
stopifnot(
  sum(experience$policies) == 300, sum(experience$claims) == nrow(observed),
  all(large_policies$earned_days <= large_policies$duration)
)
# Independently enumerated integer day and claim-cost totals, by deductible.
stopifnot(
  all(experience$policies == c(75, 75, 75, 75)),
  all(experience$claims == c(75, 75, 75, 75)),
  all(experience$observed_cost == c(74440, 74020, 73705, 73915)),
  all(abs(experience$exposure * 366 - c(19314, 19077, 19138, 19199)) < 1e-8)
)

```

In this fourth stage, construct dated payments and a development triangle at 30 September. Freeze the unpaid estimate before checking the settlement histories. The fifth stage considers a separate shared event.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<8\baselineskip\newpage\fi
```

**Python:**

```{.python #policy-reserving-python}
# Extend each generated claim with dated payments and replacement case estimates.
# These are synthetic transaction histories, not forecasts or observed data.
initial = large_claims[["claim_id", "reported", "occurred", "case"]].copy()
initial = initial.rename(columns={"reported": "date"})
initial["payment"] = 0.0
first_share = 0.4
remaining_share = 1 - first_share
assert 0 <= first_share <= 1
first = initial.copy()
first["date"] = first.date + pd.Timedelta(days=30)
first["payment"] = first.case * first_share
first["case"] = first.case * remaining_share
settlement = initial.copy()
settlement["date"] = settlement.date + pd.Timedelta(days=90)
settlement["payment"] = settlement.case * remaining_share
settlement["case"] = 0.0
ledger = pd.concat([initial, first, settlement], ignore_index=True)

def snapshot(as_at):
    known = ledger.loc[ledger.date <= pd.Timestamp(as_at)]
    return known.groupby("claim_id")["payment"].sum().sum()

valuation = pd.Timestamp("2024-09-30")
if valuation != pd.Timestamp("2024-09-30"):
    raise ValueError("This triangle requires 30 September 2024 and the Q1 age-3 link.")
paid_june = snapshot("2024-06-30")
paid_september = snapshot(valuation)
print("Paid by 30 June and 30 September (£):", paid_june, paid_september)

# Calendar-quarter origin and development, observed only to 30 September.
observed_payments = ledger.loc[(ledger.date <= valuation) & (ledger.payment > 0)].copy()
observed_payments["origin"] = observed_payments.occurred.dt.quarter
observed_payments["age"] = observed_payments.date.dt.quarter - observed_payments.origin + 1
incremental = observed_payments.groupby(["origin", "age"])["payment"].sum()
triangle = (
    incremental.unstack(fill_value=0)
    .reindex(index=[1, 2, 3], columns=[1, 2, 3], fill_value=0)
    .cumsum(axis=1)
)
for origin in triangle.index:
    for age in triangle.columns:
        if origin + age > 4:
            triangle.loc[origin, age] = float("nan")
print("Cumulative paid triangle (unobserved cells are blank):\n", triangle)

# Only origin Q1 has an observed age-2 to age-3 link at this valuation.
factor = triangle.loc[1, 3] / triangle.loc[1, 2]
print("Q1 age-2 to age-3 factor:", factor)
q2_latest = triangle.loc[2, 2]
q2_ultimate = q2_latest * factor
q2_unpaid = q2_ultimate - q2_latest
print("Q2 projected ultimate and unpaid (£):", q2_ultimate, q2_unpaid)

# Freeze the projection before checking the complete Q2 settlement histories.
q2 = ledger.loc[ledger.occurred.dt.quarter == 2]
final = q2.sort_values("date").groupby("claim_id").agg(
    settled=("date", "last"), paid=("payment", "sum"), case=("case", "last")
)
later_paid = q2.loc[q2.date > valuation, "payment"].sum()
overestimate = q2_unpaid - later_paid
last_report = q2.groupby("claim_id").date.min().max()
realised_factor = final.paid.sum() / q2_latest
print("Q2 claims:", len(final), "last occurrence:", q2.occurred.max().date(),
      "last report:", last_report.date(), "last settlement:", final.settled.max().date())
print("Q2 paid (£):", final.paid.sum(), "realised factor:", realised_factor)
print("Later cash and unpaid overestimate (£):", later_paid, overestimate)
# Compare the frozen estimate and later settlement with the fixture.
assert paid_june <= paid_september
assert abs(triangle.loc[1, 1] - 9996) < 1e-8
assert abs(triangle.loc[2, 1] - 24916) < 1e-8
assert triangle.isna().sum().sum() == 3
assert abs(triangle.loc[1, 2] - 178626) < 1e-8
assert abs(triangle.loc[1, 3] - 233790) < 1e-8
assert abs(triangle.loc[2, 2] - 62290) < 1e-8
assert triangle.loc[3, 1] == 0
assert abs(q2_ultimate - 81526.648416244) < 1e-6
assert abs(q2_unpaid - 19236.648416244) < 1e-6
assert q2.occurred.max() == pd.Timestamp("2024-04-29")
assert last_report == pd.Timestamp("2024-05-31")
assert len(final) == 50 and final.settled.max() == pd.Timestamp("2024-08-29")
assert (final.case == 0).all() and final.paid.sum() == 62290
assert realised_factor == 1
assert later_paid == 0 and round(overestimate) == 19237
```

**R:**

```{.r #policy-reserving-r}
# Extend each generated claim with dated payments and replacement case
# estimates.
# These are synthetic transaction histories, not forecasts or observed data.
initial <- large_claims |>
  transmute(claim_id, date = reported, occurred, case, payment = 0)
first_share <- 0.4
remaining_share <- 1 - first_share
stopifnot(first_share >= 0, first_share <= 1)
first <- initial |>
  mutate(date = date + 30, payment = case * first_share, case = case * remaining_share)
settlement <- initial |>
  mutate(date = date + 90, payment = case * remaining_share, case = 0)
ledger <- bind_rows(initial, first, settlement)
snapshot <- function(as_at) {
  ledger |>
    filter(date <= as.Date(as_at)) |>
    summarise(paid = sum(payment)) |>
    pull(paid)
}
valuation <- as.Date("2024-09-30")
if (valuation != as.Date("2024-09-30")) {
  stop("This triangle requires 30 September 2024 and the Q1 age-3 link.")
}
paid_june <- snapshot("2024-06-30")
paid_september <- snapshot(valuation)
cat("Paid by 30 June and 30 September (£):", paid_june, paid_september, "\n")

# Calendar-quarter origin and development, observed only to 30 September.
observed_payments <- ledger |>
  filter(date <= valuation, payment > 0) |>
  mutate(
    origin = (as.integer(format(occurred, "%m")) - 1) %/% 3 + 1,
    age = (as.integer(format(date, "%m")) - 1) %/% 3 + 2 - origin
  )
triangle <- observed_payments |>
  group_by(origin, age) |>
  summarise(incremental = sum(payment), .groups = "drop") |>
  tidyr::complete(origin = 1:3, age = 1:3, fill = list(incremental = 0)) |>
  arrange(origin, age) |>
  group_by(origin) |>
  mutate(cumulative = cumsum(incremental)) |>
  ungroup() |>
  filter(origin + age <= 4)
print(triangle)
q1_age2 <- triangle |>
  filter(origin == 1, age == 2) |>
  pull(cumulative)
q1_age3 <- triangle |>
  filter(origin == 1, age == 3) |>
  pull(cumulative)
q2_latest <- triangle |>
  filter(origin == 2, age == 2) |>
  pull(cumulative)
factor <- q1_age3 / q1_age2
cat("Q1 age-2 to age-3 factor:", factor, "\n")
q2_ultimate <- q2_latest * factor
q2_unpaid <- q2_ultimate - q2_latest
cat("Q2 projected ultimate and unpaid (£):", q2_ultimate, q2_unpaid, "\n")

# Freeze the projection before checking the complete Q2 settlement histories.
q2 <- ledger |>
  filter(occurred >= as.Date("2024-04-01"), occurred < as.Date("2024-07-01"))
final <- q2 |>
  arrange(date) |>
  summarise(reported = first(date), settled = last(date),
            paid = sum(payment), case = last(case),
            .by = claim_id)
later_paid <- q2 |>
  filter(date > valuation) |>
  summarise(amount = sum(payment)) |>
  pull(amount)
overestimate <- q2_unpaid - later_paid
realised_factor <- sum(final$paid) / q2_latest
print(list(
  claims = nrow(final), last_occurrence = max(q2$occurred),
  last_report = max(final$reported), last_settlement = max(final$settled),
  realised_factor = realised_factor,
  paid = sum(final$paid), later_paid = later_paid, overestimate = overestimate
))

# Compare the frozen estimate and later settlement with the fixture.
stopifnot(
  paid_june <= paid_september,
  nrow(triangle) == 6,
  (triangle |> filter(origin == 1, age == 1) |> pull(cumulative)) == 9996,
  (triangle |> filter(origin == 2, age == 1) |> pull(cumulative)) == 24916,
  abs(q1_age2 - 178626) < 1e-8,
  abs(q1_age3 - 233790) < 1e-8,
  abs(q2_latest - 62290) < 1e-8
)
stopifnot(
  (triangle |> filter(origin == 3, age == 1) |> pull(cumulative)) == 0,
  abs(q2_ultimate - 81526.648416244) < 1e-6,
  abs(q2_unpaid - 19236.648416244) < 1e-6
)
stopifnot(
  max(q2$occurred) == as.Date("2024-04-29"),
  max(final$reported) == as.Date("2024-05-31"),
  nrow(final) == 50, max(final$settled) == as.Date("2024-08-29"),
  all(final$case == 0), sum(final$paid) == 62290,
  realised_factor == 1, later_paid == 0, round(overestimate) == 19237
)
```



### A Shared Event Across Policy Locations

The larger synthetic book supplies policy terms for a simple event. Suppose one event on 1 April 2024 damages three distinct locations, with stipulated damage of £500, £1,200 and zero. The locations are invented mappings to the first three policies; the event date lies within all three end-exclusive coverage periods. This is a separate hypothetical event, absent from the earlier claims ledger and pricing and reserving results, so do not add it to those results without updating their inputs. The first three policies have deductibles of £200, £300 and £400; their limits exceed these losses. Applying each deductible first produces covered losses of £300, £900 and zero. The insurer's total event loss is £1,200. A single occurrence treaty covering £500 above £400 pays £500, leaving £700 with the insurer; assume its period covers 1 January 2024 to 1 January 2025, end-exclusive. If P002 instead suffers £25,000 damage, its £20,000 policy limit binds after the £300 deductible. P001 and P003 are unchanged, so gross event loss is £20,300, the treaty still pays £500, and retained loss is £19,800. Apply the treaty to the whole occurrence, not separately to each policy. This is an invented scenario, not a calibrated catastrophe model; actual contracts may apply different terms or event definitions.

The damage records identify the policies by ID. Reordering the policy table should leave both event results unchanged. The second calculation changes only the damage at P002. Use the original event for the funding decision.

This fifth and final stage uses the [larger policy table](#policy-portfolio-python) created earlier in each script.

**Python:**

```{.python #policy-catastrophe-python}
# A stipulated event affects three distinct synthetic policy locations.
damage = pd.DataFrame([
    ("P001", "L1", 500),
    ("P002", "L2", 1200),
    ("P003", "L3", 0),
], columns=["policy_id", "location", "damage"])
event_date = pd.Timestamp("2024-04-01")
attachment, treaty_limit = 400, 500


def event_losses(damage):
    event = damage.merge(large_policies, on="policy_id", how="left",
                         validate="one_to_one")
    assert ((event.start <= event_date) & (event_date < event.end)).all()

    # Each policy responds after its own deductible, up to its own limit.
    after_deductible = (event.damage - event.deductible).clip(lower=0)
    event["gross"] = after_deductible.clip(upper=event.limit)
    gross = event.gross.sum()

    # Apply the occurrence layer once to the whole event.
    ceded = min(max(gross - attachment, 0), treaty_limit)
    columns = ["policy_id", "location", "damage", "deductible", "limit", "gross"]
    print(event[columns].to_string(index=False))
    print("Gross, ceded and retained (£):", gross, ceded, gross - ceded)
    return gross, ceded


print("Original event (£):")
gross, ceded = event_losses(damage)

# Change just P002's damage and reuse the same policy and treaty terms.
limited_damage = damage.copy()
limited_damage.loc[limited_damage.policy_id == "P002", "damage"] = 25000
print("Event with larger P002 damage (£):")
limited_gross, limited_ceded = event_losses(limited_damage)
# Separate dated liquidity scenario for this event; pounds.
# Gross claims fall due before the treaty recovery is received.
opening_cash = 1000
claim_date_cash = opening_cash - gross
required_funding = max(-claim_date_cash, 0)
committed = 200
facility_draw = min(required_funding, committed)
unfunded = required_funding - facility_draw
print("Required funding, committed draw, unfunded (£):",
      required_funding, facility_draw, unfunded)
print("1 May cash with committed draw (£):", claim_date_cash + facility_draw)

# Assume any shortfall is financed on the same terms before payment.
short_recovery = 250
after_recovery = claim_date_cash + ceded
after_short_recovery = claim_date_cash + short_recovery
print("1 July cash after full funding and repayment (£):",
      "full recovery:", after_recovery, "short recovery:", after_short_recovery)
# Fixed checks for both events and the original event's funding.
assert (gross, ceded, gross - ceded) == (1200, 500, 700)
assert (limited_gross, limited_ceded, limited_gross - limited_ceded) == (
    20300, 500, 19800
)
assert required_funding == 200 and unfunded == 0
assert (facility_draw, after_recovery, after_short_recovery) == (200, 300, 50)
```

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<8\baselineskip\newpage\fi
```

**R:**

```{.r #policy-catastrophe-r}
# A stipulated event affects three distinct synthetic policy locations.
damage <- tribble(
  ~policy_id, ~location, ~damage,
  "P001", "L1", 500,
  "P002", "L2", 1200,
  "P003", "L3", 0
)
event_date <- as.Date("2024-04-01")
attachment <- 400
treaty_limit <- 500

event_losses <- function(damage) {
  event <- damage |>
    left_join(large_policies, by = "policy_id", relationship = "one-to-one")
  stopifnot(all(event$start <= event_date), all(event_date < event$end))

  # Each policy responds after its own deductible, up to its own limit.
  event <- event |>
    mutate(gross = pmin(pmax(damage - deductible, 0), limit))
  gross <- sum(event$gross)

  # Apply the occurrence layer once to the whole event.
  ceded <- min(max(gross - attachment, 0), treaty_limit)
  print(event |> select(policy_id, location, damage, deductible, limit, gross))
  cat("Gross, ceded and retained (£):", gross, ceded, gross - ceded, "\n")
  list(gross = gross, ceded = ceded, retained = gross - ceded)
}

cat("Original event (£):\n")
original <- event_losses(damage)

# Change just P002's damage and reuse the same policy and treaty terms.
limited_damage <- damage |>
  mutate(damage = if_else(policy_id == "P002", 25000, damage))
cat("Event with larger P002 damage (£):\n")
limited <- event_losses(limited_damage)
# Separate dated liquidity scenario for this event; pounds.
# Gross claims fall due before the treaty recovery is received.
opening_cash <- 1000
claim_date_cash <- opening_cash - original$gross
required_funding <- max(-claim_date_cash, 0)
committed <- 200
facility_draw <- min(required_funding, committed)
unfunded <- required_funding - facility_draw
cat("Required funding, committed draw, unfunded (£):",
    required_funding, facility_draw, unfunded, "\n")
cat("1 May cash with committed draw (£):", claim_date_cash + facility_draw, "\n")

# Assume any shortfall is financed on the same terms before payment.
short_recovery <- 250
after_recovery <- claim_date_cash + original$ceded
after_short_recovery <- claim_date_cash + short_recovery
cat("1 July cash after full funding and repayment (£):",
    "full recovery:", after_recovery, "short recovery:", after_short_recovery, "\n")
# Fixed checks for both events and the original event's funding.
stopifnot(
  original$gross == 1200, original$ceded == 500, original$retained == 700,
  limited$gross == 20300, limited$ceded == 500, limited$retained == 19800,
  required_funding == 200, unfunded == 0,
  facility_draw == 200, after_recovery == 300, after_short_recovery == 50
)
```

### A Decision from the Synthetic Book

The following bridge makes the case's boundaries explicit. All rows use the generated policy terms, but the event and funding position are additional stipulated scenarios, not claims already included in the observed ledger.

| Decision input | Date or period | What it establishes | What it does not establish |
|---|---|---|---|
| Reported experience and simplified indication | 2024 coverage and reports received by year end | Observed costs per earned policy-year under stated loading | Developed ultimate costs or a final quote |
| Paid development estimate | 30 September 2024 valuation | A conditional unpaid estimate for Q2 using one selected link | The later year-end reserve or a second loss to add to pricing |
| Hypothetical common event | 1 April 2024 occurrence | Gross £1,200 and treaty recovery £500 under stipulated terms | An event already included in the generated claims ledger |
| Hypothetical funding | Claims paid 1 May; recovery 1 July 2024 | Funding and collection sensitivity for that event | The actual cash position or timing of other portfolio claims |

A fully reconciled end-to-end financial forecast would require a single valuation date, a ledger containing that event, developed costs, future coverage assumptions and all relevant cash flows. Those inputs are not supplied here. The following decision is deliberately limited to funding the stipulated event, while the other results identify what must be investigated for pricing and reserve selection.

Imagine a pricing and risk meeting after the experience analysis. The team can use the deductible-group indications as a starting point for investigation, but should not quote them as final rates: their reported case estimates are immature and omit development, trend and other pricing adjustments. The September paid triangle is an earlier valuation snapshot, so its Q2 estimate concerns past occurrences. The outcome check exposed a £19,237 overestimate. Investigate the timing of settlements before reusing that factor and keep this reserve estimate out of full-year pricing costs. Reconcile the valuation date, claim definition and gross/net basis before using reserve development to improve the indication.

The event calculation is a separate hypothetical stress, not an actual claim in that ledger. Its £700 retained loss illustrates what remains after the stipulated treaty; it should not be added to historical claims or treated as an expected annual loss. Management could compare revised pricing and the treaty with a credible event distribution, verify the treaty wording and counterparty, and ask treasury to model when gross claims fall due and when recovery is collected. The preceding event calculation supplies neither a calibrated event probability nor a recovery date, so it cannot by itself establish a premium, required capital or funding amount. The next decision is to obtain those inputs and reconcile the records before approving rates or relying on a liquidity plan. For one concrete funding decision, suppose the insurer holds £1,000 cash immediately before paying this event's £1,200 gross claims on 1 May 2024. The £500 treaty recovery arrives on 1 July; assume no other flows, charges or minimum balance. A committed £200 facility avoids negative cash on 1 May. After receiving £500 and repaying that facility, cash is £300. If only £250 is collected, cash after repayment falls to £50. The decision is to confirm at least £200 of available funding and investigate recovery timing and collectability before payment; if the facility is unavailable, the stipulated plan fails. This cash illustration uses the same event loss and treaty but is a separate assumed cash position, not the historical pricing or reserve balance.

### A Matched Reconciliation and Decision

To see what a connected calculation needs, construct a **new hypothetical scenario** for the three-policy example. Explicitly add the common event to that small ledger: assume P1, P2 and P3 have the three event terms illustrated above and that the event is not already among C1, C2 and C3. Keep the three policies' original earned exposure of 2 + 182/366 policy-years. At 31 December 2024, assume the original reported claims have £350 incurred and £100 paid; select £350 as their ultimate with no further development. Allow £300 as an estimate at that valuation for a claim not yet reported, rather than treating its later report as known at year end; the added event has £1,200 ultimate and paid, with £500 reinsurance recovered by year end. These inputs are stipulated for this reconciliation; the earlier 300-policy triangle is not being added to it.

Gross ultimate is £1,850 and net ultimate £1,350. Gross and net unpaid both equal £550 because the event is settled and its recovery collected; the remaining amount is the original claims and late-report allowance. For a deliberately crude future indication, assume this adjusted net experience repeats per policy-year and 30% of premium covers expenses and margin: £1,350 divided by 2 + 182/366 and then by 0.70 gives approximately £772 per policy-year. There is no trend, development uncertainty, treaty premium, capital charge or mix adjustment, so it is not a quote. If the event should already be in the original claims record, remove its duplicate before calculating these totals.

For the same added event, retain the separate cash assumption: £1,000 available on 1 May, £1,200 gross paid that day, a £200 facility, and £500 recovered on 1 July before repaying the facility. With no other cash flows in that funding vignette, £300 remains; only £50 remains if recovery is £250. The management action is to verify the facility and recovery terms and investigate the simplified rate before renewal. This connects the stipulated claims, treaty and cash decisions on named dates; it is not a complete company cash-flow forecast.

Enter the event loss and recovery once. Full settlement makes them the year-end paid amounts as well as the ultimate amounts. The short collection applies only to the cash sensitivity. Raise the event loss to £1,210 and keep the recovery at £500. On 1 May the insurer needs £210, but the committed facility supplies only £200. The £10 shortfall prevents payment in full. If treasury secures that extra £10 on the same terms before payment, July cash after repayment is £290 with full collection or £40 with short collection.

**Python:**

```{.python #matched-decision-python}
"""One explicitly reconciled synthetic 2024 underwriting and cash scenario."""
import pandas as pd

# Premium and claims are for the three-policy example, in pounds.
# Add the separate event as an explicitly new claim; do not add it twice.
# Assume £350 reported incurred is selected ultimate with no further development.
# The £300 late claim is an as-at estimate, not a report known at year end.
# The added event is settled in full by year end on both sides.
event_loss = 1200
event_recovery = 500
ledger = pd.DataFrame([
    ("original reported", 350, 100, 0, 0),
    ("late-reported allowance", 300, 0, 0, 0),
    ("new event", event_loss, event_loss, event_recovery, event_recovery),
], columns=["component", "gross_ultimate", "paid_by_year_end",
            "ceded_ultimate", "ceded_paid"])

ledger["gross_unpaid"] = ledger.gross_ultimate - ledger.paid_by_year_end
ledger["net_ultimate"] = ledger.gross_ultimate - ledger.ceded_ultimate
ledger["net_unpaid"] = ledger.gross_unpaid - (ledger.ceded_ultimate - ledger.ceded_paid)
print("Reconciled ledger:\n", ledger.to_string(index=False))

# This deliberately simple retrospective indication assumes future costs match
# the adjusted past and allocates 30% of premium to expenses and margin.
exposure = 2 + 182 / 366
totals = ledger.drop(columns="component").sum()
print("Ledger totals (£):\n", totals)
net_cost = totals.net_ultimate
indicated_rate = net_cost / exposure / 0.70
print("Net cost (£) and indicative rate (£ per policy-year):", net_cost, indicated_rate)

# On 1 May pay the event before its 1 July reinsurance recovery.
# Exclude all other flows. The facility has a committed cap.
opening_cash = 1000
facility = 200
short_recovery = 250
claim_date_cash = opening_cash - event_loss
required = max(0, -claim_date_cash)
draw = min(required, facility)
unfunded = required - draw
committed_cash = claim_date_cash + draw
print("1 May (£): opening, before funding, required, committed draw, gap, balance:",
      opening_cash, claim_date_cash, required, draw, unfunded, committed_cash)

# Repayment assumes the extra borrowing is arranged if the cap falls short.
funded_cash = committed_cash + unfunded
july_cash = funded_cash + event_recovery - required
short_cash = funded_cash + short_recovery - required
print("Conditional on full funding (£): 1 May cash, 1 July full/short after repayment:",
      funded_cash, july_cash, short_cash)

# Fixed checks for the original ledger and funding scenario.
assert required == 200 and unfunded == 0 and draw == 200 and funded_cash == 0
assert ledger.gross_ultimate.sum() == 1850
assert net_cost == 1350 and ledger.net_unpaid.sum() == 550
assert abs(indicated_rate - (2470500 / 3199)) < 1e-10
assert july_cash == 300 and short_cash == 50
```

**R:**

```{.r #matched-decision-r}
# One explicitly reconciled synthetic 2024 underwriting and cash scenario.
library(dplyr)
library(tibble)

# Premium and claims are for the three-policy example, in pounds.
# Add the separate event as an explicitly new claim; do not add it twice.
# Assume £350 reported incurred is selected ultimate with no further
# development.
# The £300 late claim is an as-at estimate, not a report known at year end.
# The added event is settled in full by year end on both sides.
event_loss <- 1200
event_recovery <- 500
ledger <- tribble(
  ~component, ~gross_ultimate, ~paid_by_year_end, ~ceded_ultimate, ~ceded_paid,
  "original reported", 350, 100, 0, 0,
  "late-reported allowance", 300, 0, 0, 0,
  "new event", event_loss, event_loss, event_recovery, event_recovery
) |>
  mutate(
    gross_unpaid = gross_ultimate - paid_by_year_end,
    net_ultimate = gross_ultimate - ceded_ultimate,
    net_unpaid = gross_unpaid - (ceded_ultimate - ceded_paid)
  )
print(ledger, width = Inf)

# This simple retrospective indication assumes future costs match the
# adjusted past and allocates 30% of premium to expenses and margin.
exposure <- 2 + 182 / 366
totals <- ledger |> summarise(across(where(is.numeric), sum))
print(totals, width = Inf)
net_cost <- totals$net_ultimate
indicated_rate <- net_cost / exposure / 0.70
cat("Net cost (£) and indicative rate (£ per policy-year):", net_cost, indicated_rate, "\n")

# On 1 May pay the event before its 1 July reinsurance recovery.
# Exclude all other flows. The facility has a committed cap.
opening_cash <- 1000
facility <- 200
short_recovery <- 250
claim_date_cash <- opening_cash - event_loss
required <- max(0, -claim_date_cash)
draw <- min(required, facility)
unfunded <- required - draw
committed_cash <- claim_date_cash + draw
cat("1 May (£): opening, before funding, required, committed draw, gap, balance:",
    opening_cash, claim_date_cash, required, draw, unfunded, committed_cash, "\n")

# Repayment assumes the extra borrowing is arranged if the cap falls short.
funded_cash <- committed_cash + unfunded
july_cash <- funded_cash + event_recovery - required
short_cash <- funded_cash + short_recovery - required
cat("Conditional on full funding (£): 1 May cash, 1 July full/short after repayment:",
    funded_cash, july_cash, short_cash, "\n")

# Fixed checks for the original ledger and funding scenario.
stopifnot(required == 200, unfunded == 0, draw == 200, funded_cash == 0)
stopifnot(
  sum(ledger$gross_ultimate) == 1850, net_cost == 1350,
  sum(ledger$net_unpaid) == 550,
  abs(indicated_rate - (2470500 / 3199)) < 1e-10
)
stopifnot(july_cash == 300, short_cash == 50)
```

The next aggregate example is a separate stipulated portfolio, not a continuation or aggregation of the individual-policy case above.

The case begins with 1,000 annual policies starting together on 1 January. At the end of their coverage year they have earned 1,000 policy-years. The valuation at that date contains 100 reported claims, £400,000 paid and £500,000 incurred. Here incurred means paid plus the current case estimates for reported claims, not the eventual total. A later report or revision can change the total. Occurrence date, report date, payment date and valuation date answer different questions: accident-year claims group events by occurrence, while calendar-year payments group cash paid in a calendar period. Comparing either with exposure from another period without adjustment can distort the result. Check duplicates, missing dates, zero or negative records, changes in cover and the reconciliation to source ledgers before treating an extract as experience.

Suppose a selected development factor of 1.2 converts this incurred snapshot to an ultimate estimate of £600,000. It is an assumption, not something established by a single snapshot. Development addresses the maturity of past claims; it is distinct from trend, which projects costs to a future period. The reserving section develops and challenges a selected factor. The difference between ultimate and paid is not all newly reported claims: it includes the amounts still expected on claims already reported.

The dated case has a policy-to-claim lineage. End dates for coverage are exclusive; a report or payment can fall after that coverage period. The C2 row is known retrospectively, so it is absent from the first valuation and present at the later one.

| Stage | Case date or period | Record and consequence |
|---|---|---|
| Coverage | 1 January 2024–1 January 2025 (end excluded) | Policy records supply earned exposure for the accident-year cohort. |
| Occurrence | 20 December 2024 | C2 belongs to the 2024 accident year under the stipulated occurrence basis. |
| First valuation | 31 December 2024 | C2 has not been reported and is absent from observed reported claims. |
| Report | 10 January 2025 | C2 enters the reported-claim record with a case estimate. |
| Payment and later valuation | 1 February 2025 | C2's payment and still-outstanding estimate enter the revised snapshot. |

This order connects the policy denominator to the claims ledger, reported incurred, selected ultimate and the future-price or unpaid-claims decision. It does not imply that every policy uses an occurrence trigger or that all claims follow this reporting pattern.

### How the Operating Record Reaches a Decision

Insurance is a sequence of connected decisions. An underwriter considers the risk and terms, quotes a premium and, if accepted, records the bound policy. As time passes the insurer earns exposure; claims staff record reports, investigate cover and loss, set case estimates and make payments. Finance reconciles those records to cash and ledgers. Reinsurance staff identify the applicable treaty and pursue recoveries; actuarial analysis uses a dated, reconciled extract to estimate future price or unpaid loss. These are illustrative responsibilities: one person may perform several, outsourcing can change the handoffs, and contract and local rules govern actual obligations. A quote is not automatically a bound policy; a case estimate is not a payment; an expected recovery is not cash.

C2 shows why each handoff needs a date and a version. On 31 December 2024 the claims extract excludes C2 because it had not been reported. On 10 January 2025 the claims team records its report and £30,000 case estimate. By 1 February, £10,000 has been paid and the case estimate remains £30,000: C2 adds £40,000 incurred to the original £500,000 snapshot. The finance owner checks that the payment appears in both claims and cash records; the actuarial owner then uses the £540,000 updated incurred on the later valuation date, while reinsurance staff investigate whether the event is ceded. If the cash ledger lacks the £10,000 entry, a named reconciliation owner records the exception, asks finance and claims to resolve it by the hypothetical 3 February review meeting, and communicates any unresolved difference and its effect. These owners and deadline are hypothetical controls, not prescribed roles. The earlier extract remains a record of what was known then; backdating C2 into it would conceal the reporting lag.

The commercial decision starts before a price is quoted. A proposer supplies information about the property or liability, and the underwriter checks whether the proposed activity, location and cover fit the insurer's appetite. Missing information can justify requesting evidence or declining to quote; an indication from an aggregate model does not itself establish that the specific risk is acceptable. If the proposer accepts, the insurer records the policy terms and effective dates. Written premium is associated with that contract, but receipt of cash, earning of premium and future claim payments need not happen together. Instalments, cancellation and collection failure create separate operational questions.

When a loss is reported, claims staff determine whether the reported event meets the policy trigger and investigate loss and coverage. They may request documents, appoint an adjuster, make a partial payment or revise an estimate as evidence arrives. A case estimate represents the amount still expected on a known claim under its stated basis; paying part of it does not always reduce the estimate by the same amount if new information increases expected total loss. Staff distinguish reopening or a duplicate report from a new claim and record the reason for a change. Reinsurance recovery depends on the event and treaty terms as well as the gross claim; a delayed or disputed recovery does not itself remove the insurer's obligations to the policyholder. A later review compares what was expected with what happened and returns the finding to pricing, underwriting and reserving, with any action subject to authority and local rules.

At renewal, a changed address, limit or deductible can change both premium and event exposure. A prudent handoff checks policy effective dates and terms against the exposure file before aggregating by segment or location. Underwriting, claims, finance and reinsurance can each have a correct figure for a different date or gross/net basis; reconciliation starts by explaining those definitions rather than forcing the figures to match. The later C2 decision uses a stipulated allocation and factor, not a discovery made by this illustrative workflow.

![C2 occurs on 20 December 2024, after which the 31 December valuation precedes its report on 10 January 2025 and payment and updated snapshot on 1 February.](figures/claim_timeline.png){width=100%}

The timeline shows why C2 belongs to the accident cohort but is absent from the December reported snapshot. The dated ledger below gives the corresponding amounts.

## From Experience to a Future Indication

The ledger gives a cost for a past cohort. To turn that into a price, first separate how often claims arise from how much each costs. Then ask which parts of that experience should recur, what future cover will cost, and how much premium remains after expenses and margin.

### Frequency, Severity and the Cost of Claims

For the same cohort and claim definition, frequency is claim count divided by earned exposure, and average severity is the corresponding loss divided by that count. With 100 claims and 1,000 policy-years, the observed reported frequency is 0.1 claims per policy-year. If, solely for this illustration, the selected ultimate loss is allocated to those same 100 claims, its average is £6,000 per claim. Multiplying frequency by severity gives £600 per policy-year, the same result as ultimate divided by exposure. This identity reconciles totals; it does not show that the observed count is ultimate. If unreported future claims are expected, their count must also be developed before interpreting frequency and severity as ultimate estimates. Payments and claims counts must use compatible coverage, period and gross or net definitions.

A mean does not describe the distribution around it. Many modest losses and a portfolio with rare severe losses can share an average yet require different risk decisions. Exposure changes, a new claims handling process, inflation and random variation can each move the observed average. A small segment may have unstable experience; pooling with a relevant broader group can reduce sampling variation but can also hide genuine differences. Risk classification requires judgement about predictive value, data quality, fairness and applicable local rules, not just a mechanically stable average.

### From Claim Probabilities to an Aggregate

A probability describes uncertainty before an outcome is known; it is not the fraction of a single policy's eventual claim. Consider two otherwise comparable policy-years. For each, suppose independently that there is either no claim or one claim of exactly £100, each with probability one-half. The possibilities for the total are £0, £100 and £200. There is one way out of four to get no claims, two ways to get one and one way to get two, so their probabilities are one-quarter, one-half and one-quarter. Multiplying each possible total by its probability and adding gives expected total loss £100, or £50 per policy-year. The expected count is one claim across the two policy-years; multiplying it by the fixed £100 severity gives the same total. This frequency–severity identity requires the count and severity to describe compatible claims and exposure.

The expectation does not say the insurer will actually pay £100. The chance of £200 in this stipulated model is one-quarter; the mean alone would not reveal that tail. If each policy instead has a one-quarter claim probability and the same fixed severity, the probabilities of £0, £100 and £200 become 9/16, 6/16 and 1/16, with expected loss £50 across both policies. This is a **parameter sensitivity**: we have stipulated a different probability, not learned its true value from two observations. Uncertainty about that probability and structural uncertainty about the independence and fixed-severity assumptions are different. A common storm can make the two claims occur together; varying repair costs or allowing multiple claims changes the distribution again.

For a pricing decision, expected loss per consistent unit contributes to the indication. For a liquidity or reinsurance decision, the frequency of high aggregate outcomes also matters. Changing a model's probability can change both, but a small sample does not tell us which parameter is right. Compare observations on matched exposure and claim definitions, investigate dependence and test plausible alternatives. The [OpenStax binomial discussion](https://openstax.org/books/introductory-statistics/pages/4-3-binomial-distribution) describes the fixed-trial and independence assumptions; this toy is not a fitted model of the portfolio.

A practical count model asks how many covered claims arise in a stated exposure period. A severity model asks how large a covered claim is, conditional on its occurrence and on the same definition of claim. The two distributions are inputs to an aggregate model: draw a count, draw that many severities and add them; when the count is zero the sum is zero. A count distribution allowing more than one claim per policy can describe repeat claims that a single yes/no indicator cannot. A severity distribution with a long upper tail can place substantial total cost in a few claims even if its median is modest. Policy limits and deductibles change the insured severity, so gross ground-up loss cannot be substituted for insurer payment without applying those terms.

When expected severity is the same for each claim conditional on the count, expected aggregate loss equals expected count times expected severity. That condition matters: if a storm produces many claims and each is unusually expensive because repair capacity is scarce, the count and claim sizes can move together. Drawing independent counts and sizes would suppress that mechanism and may understate the upper tail. Conversely, dependence can have different effects in other portfolios; it is not a universal direction of error. Compare an independent model with a justified common-event scenario, retaining the zero-claim outcomes and policy terms. The difference is model sensitivity, not a probability calibrated by the comparison. Individual losses, number of claims, exposure denominators and event links must be checked before interpreting historical data as evidence for either model.

For a worked count-and-size model, suppose an annual count is zero with probability 1/2, one with probability 1/4 and two with probability 1/4. Each claim independently costs either £100 or £300 with equal probability, independently of the count. Expected count is 0.75 and expected severity is £200, so expected aggregate is £150. The aggregate outcomes £0, £100, £200, £300, £400 and £600 have probabilities 8/16, 2/16, 1/16, 2/16, 2/16 and 1/16 respectively. Thus the probability of exceeding £300 is 3/16: it arises only when two claims include at least one £300 claim. This finite model permits repeat claims but still excludes larger counts and severities; it is a transparent teaching distribution, not a fitted model. The complete [probability checks in the dated experience scripts](#experience-probability-python) verify the outcomes; Both programmes enumerate the severity combinations for each count. For two claims, the two orders of £100 and £300 each contribute 1/16 to the £400 outcome. A common-event dependence assumption would require a different joint distribution; the independence calculation cannot validate it.

![Probability of annual aggregate losses 0, 100, 200, 300, 400 and 600 pounds: respective probabilities are 8, 2, 1, 2, 2 and 1 sixteenths. The last two bars exceed 300 pounds and sum to 3/16.](figures/aggregate_distribution.png){width=100%}

The plot shows why the mean alone hides the upper outcomes: the two bars above £300 sum to 3/16. The values come from the finite model just described, not from observed claims.

The expected aggregate informs the cost provision in a price, while a high aggregate outcome informs how much protection or readily available funding may be needed. Neither conclusion follows from an assumed distribution alone. Parameter uncertainty asks how results change when plausible frequencies or severities change; model uncertainty asks whether the assumed family, dependence and event process are suitable at all. Historical data may omit events that can occur, and a fitted curve cannot make those omissions disappear. Check historical periods, coverage and inflation, investigate large observations rather than automatically deleting them, and compare the resulting decisions under defensible alternatives.

### Checking Aggregate Outcomes and Credibility

Change just the count model. Each of two policies can now have one claim independently with probability one-half. The count probabilities for zero, one, and two are 1/4, 1/2, and 1/4, so the mean count rises from 0.75 to one. With the same equally likely £100 and £300 severities, expected loss rises from £150 to £200. The chance of exceeding £300 stays at 3/16 because both models put probability 1/4 on two claims and three of the four possible severity pairs then exceed £300. Check the mass at zero as well as the tail when reproducing a model.

The first stage of the `pricing_reserving_depth` scripts enumerates these two independent indicators and compares the calculation with a seeded simulation. Fixing severity at £200 instead preserves the mean but raises the exceedance probability to 1/4. The final calculation blends a group's £600 loss cost with a £400 comparison cost, giving the group a stipulated quarter weight. The resulting £450 illustrates [credibility weighting](#uncertainty-and-pooling). You can run this stage on its own. The [exposure stage](#pricing-reserving-depth-python) follows later.

**Python:**

```{.python #legacy-aggregate-python}
from itertools import product
from random import Random

# Two independent claim indicators and independent severities of 100 or 300.
sizes = (100, 300)
expected_severity = sum(sizes) / len(sizes)
indicators = list(product((0, 1), repeat=2))
counts = [sum(pair) for pair in indicators]
count_masses = [counts.count(n) / len(counts) for n in range(3)]
expected_count = sum(count * mass for count, mass in enumerate(count_masses))
print("Count masses, expected count and severity (£):",
      count_masses, expected_count, expected_severity)
losses = []
for occurrence in indicators:
    for severity in product(sizes, repeat=2):
        losses.append(sum(n * x for n, x in zip(occurrence, severity)))

print('Aggregate loss outcomes (£):', sorted(losses))
loss_counts = {x: losses.count(x) for x in sorted(set(losses))}
mean_loss = sum(losses) / len(losses)
exceedance = sum(x > 300 for x in losses) / len(losses)
print("Allocations by loss (£):", loss_counts)
print("Mean loss (£) and probability above £300:", mean_loss, exceedance)
assert abs(mean_loss - expected_count * expected_severity) < 1e-10

fixed_losses = [expected_severity * sum(x) for x in indicators]

fixed_exceedance = sum(x > 300 for x in fixed_losses) / len(fixed_losses)
print("Fixed severity (£), mean loss (£) and probability above £300:",
      expected_severity, sum(fixed_losses) / len(fixed_losses), fixed_exceedance)
# Seeded simulation estimates the enumerated probability; not model validation.
rng = Random(417)
trials = 16000
exceedances = 0
for _ in range(trials):
    aggregate = 0
    for _ in range(2):
        severity = sizes[rng.randrange(len(sizes))]
        claim_occurred = rng.randrange(2)
        aggregate += severity * claim_occurred
    exceedances += aggregate > 300
simulated = exceedances / trials

print('Simulated probability of loss above £300:', simulated)

assert [losses.count(x) for x in (0, 100, 200, 300, 400, 600)] == [4,4,1,4,2,1]
assert sum(losses) / len(losses) == 200 and sum(x > 300 for x in losses) == 3
assert sum(fixed_losses) / 4 == 200 and sum(x > 300 for x in fixed_losses) == 1
assert abs(simulated - exceedance) < .02
# Chosen credibility weight: no claim that either hypothetical group truth is known.
# The stipulated weight combines own and complementary experience; it is not estimated here.
own, complement, weight = 600, 400, .25
blend = weight * own + (1 - weight) * complement

print("Blend (£), bias if own or complement true (£):", blend, blend - own, blend - complement)

assert blend == 450 and blend - own == -150 and blend - complement == 50
```

**R:**

```{.r #legacy-aggregate-r}
# Two independent claim indicators and independent severities of 100 or 300.
sizes <- c(100, 300)
expected_severity <- mean(sizes)
count_masses <- dbinom(0:2, 2, 0.5)
expected_count <- sum((0:2) * count_masses)
print(list(count_masses = count_masses, expected_count = expected_count,
           expected_severity = expected_severity))
outcomes <- expand.grid(n1 = 0:1, n2 = 0:1, s1 = sizes, s2 = sizes)
losses <- outcomes$n1 * outcomes$s1 + outcomes$n2 * outcomes$s2

print(list(aggregate_loss_outcomes = sort(losses), mean_loss = mean(losses)))

loss_counts <- vapply(
  c(0, 100, 200, 300, 400, 600),
  function(x) sum(losses == x), integer(1)
)
exceedance <- mean(losses > 300)
print(list(allocations = table(losses), exceedance = exceedance))
stopifnot(abs(mean(losses) - expected_count * expected_severity) < 1e-10)
fixed <- expand.grid(n1 = 0:1, n2 = 0:1)
fixed_losses <- expected_severity * (fixed$n1 + fixed$n2)

fixed_exceedance <- mean(fixed_losses > 300)
print(list(fixed_severity = expected_severity, fixed_mean = mean(fixed_losses),
           fixed_exceedance = fixed_exceedance))

# Seeded simulation estimates the enumerated probability; not model validation.
set.seed(417)
trials <- 16000
sim <- replicate(
  trials,
  sum(sample(sizes, 2, replace = TRUE) *
        sample(0:1, 2, replace = TRUE)) > 300
)
simulated <- mean(sim)

print(list(simulated_exceedance_probability = simulated))

stopifnot(all(loss_counts == c(4, 4, 1, 4, 2, 1)),
          mean(losses) == 200, sum(losses > 300) == 3)
stopifnot(mean(fixed_losses) == 200, sum(fixed_losses > 300) == 1)
stopifnot(abs(simulated - exceedance) < .02)

# Chosen credibility weight: no claim that either hypothetical group truth is
# known.
# The stipulated weight combines own and complementary experience; it is not
# estimated here.
own <- 600
complement <- 400
weight <- .25
blend <- weight * own + (1 - weight) * complement

print(list(credibility_blend = blend, bias_if_own_true = blend - own,
           bias_if_complement_true = blend - complement))

stopifnot(blend == 450, blend - own == -150, blend - complement == 50)

```

### Preparing Experience for a Future Indication

The historical £600 per policy-year contains a stipulated £300,000 catastrophe occurrence within the £600,000 ultimate, allocated to 50 claims in the [dated reconciliation](#from-dated-records-to-a-price-check); it is not an additional loss. The historical event and future events belong to different periods. The error arises if its historical component is retained in the future loss estimate while a separate future catastrophe allowance is also included. The illustration removes it, trends the remaining £300,000 ordinary ultimate by 5% over a stipulated one-year interval between the average cost dates underlying the historical ultimate and future losses, and obtains £315,000. The selected ultimate must not already include this same future inflation; otherwise the trend would count it twice. This trend is a chosen teaching input, not a forecast supported by the data. A real projection would examine separate frequency and severity movements, timing and changes in exposure mix.

To illustrate a replacement rather than a model, take five stipulated annual event sets in the code below, including a year with no event. Their gross annual mean is £210,000. They are a toy catalogue, not enough evidence for the tail or a calibrated catastrophe model. Adding that mean to the trended ordinary amount gives £525,000 expected gross loss for the 1,000 future policy-years. We assume the exposure basis and mix remain comparable. In practice, analyse both ordinary and catastrophe risk, avoid overlap, and account for uncertainty and policy conditions.

Assume variable expenses are 25% of premium and a target margin is 5% of premium. The remaining 70% must fund expected loss. Dividing £525,000 by 1,000 and then by 0.70 gives a gross indication of £750 per policy-year. These percentages are assumptions on premium, not additions to loss. A fixed expense per policy would enter the numerator; treating it as both fixed and a percentage would count it twice. Investment income, taxes and other costs are omitted. The denominator must remain positive. An indication is a conditional calculation for a future period, not automatically a filed rate, actual premium or regulatory decision. The CAS study note on [premium trend](https://www.casact.org/abstract/introduction-premium-trend) explains the prospective balance and why average premium per exposure can change even without a rate change.

An occurrence excess-of-loss treaty illustrates a separate net basis. For each event, recovery is the loss above a £100,000 retention, capped at £150,000. Applying it event by event gives a £100,000 mean annual ceded loss in this toy catalogue. Subtract that from the gross expected loss and add an assumed £110,000 treaty cost: the net cost basis is £535,000, and the same expense and margin assumptions give approximately £764.29 per policy-year. Net is higher here because the assumed treaty cost exceeds mean recovery; this says nothing about whether the protection is worth buying. We assume full recovery and omit reinstatements, timing, counterparty risk and other treaty terms. The gross indication excludes treaty cost and recoveries; the net indication includes both. A recovery cannot be subtracted from a gross loss and then ignored when interpreting the resulting rate.

![Pricing basis in thousands of pounds for 1,000 policy-years: gross consists of 315 ordinary and 210 catastrophe, totalling 525; net consists of 315 ordinary, 110 retained catastrophe and 110 treaty cost, totalling 535.](figures/pricing_basis.png){width=100%}

The net basis is £10,000 higher because the £110,000 treaty cost exceeds the £100,000 mean recovery. This comparison excludes the expense and margin percentages used to turn each cost basis into a premium.

### Comparing the Indication with Existing Premium

An indicated rate and a rate change are different quantities. To construct the on-level factor in this toy example, suppose the historical earned data contain 500 policy-years at £630 and 500 at £770, with otherwise identical coverage and mix. Their actual earned premium is £315,000 + £385,000 = £700,000. Re-rating all 1,000 policy-years at the current £770 gives £770,000, so the factor is 770,000/700,000 = 1.10. Assume the first rate applies to the explicitly identified old-rate exposures and the second to the current-rate exposures; these earned quantities are given, not inferred from a mid-year rate change. A real rate change affects policies as they renew and earn, so its effective date alone does not establish an equal earned split. The [CAS on-level discussion](https://www.casact.org/sites/default/files/2021-10/syllabus_ch3.pdf) describes re-rating and the simplifying assumptions of aggregate methods.

Suppose historical earned premium was £700,000 and an on-levelling factor of 1.10 adjusts it to £770,000 at the selected current rate level, with the same exposure and mix. The indicated gross premium for that exposure is £750,000, so the implied change is approximately −2.60%. The rate-period exposures and rates are stipulated; the 1.10 factor is calculated from them. Actual on-levelling requires the timing and earning of each rate change, and changes in mix and premium trend can require further adjustment. On-levelling removes the effect of past rate changes from the comparison; it is not a loss inflation trend. The CAS paper on [earned premium rate adjustment factors](https://www.casact.org/abstract/generalized-earned-premium-rate-adjustment-factors) is a further source on this question, but its full text was not accessible for this review. The directly checked McClenahan discussion above supports the re-rating method; verify the paper separately before relying on its details. The comparison assumes the current premium and indicated cost refer to compatible coverage, exposure and gross basis. Changing those assumptions changes the answer.

### Reproducing Earned Exposure and On-Level Premium

This second stage of `pricing_reserving_depth` calculates partial-year exposure and re-rates premium to a common level. It includes its own imports. Keep these for the [reporting delay stage](#legacy-reserve-python).

**Python:**

```{.python #pricing-reserving-depth-python}
"""Synthetic micro-examples; monetary amounts in pounds unless stated."""
# Each small case below isolates a distinct assumption; its results are not one forecast.

from datetime import date
from math import isclose

import pandas as pd

D = date.fromisoformat
# One full and one half-year contract: intervals are start-inclusive, end-exclusive.
year_start, year_end = D('2024-01-01'), D('2025-01-01')
intervals = [(year_start, year_end), (year_start, D('2024-07-01'))]
days = (year_end - year_start).days
exposure = sum((b - a).days / days for a, b in intervals)

loss = 300
earned_cost = loss / exposure
count_cost = loss / len(intervals)
print("Covered days:", [(b - a).days for a, b in intervals])
print("Loss per earned year and per contract (£):", earned_cost, count_cost)
print('Earned exposure (policy-years):', exposure)

assert days == 366 and (intervals[1][1] - year_start).days == 182
assert isclose(exposure, 274 / 183, abs_tol=1e-12)
assert isclose(earned_cost, 27450 / 137, abs_tol=1e-10) and count_cost == 150
# Equal earned policy-years under explicitly observed rates, not equal calendar time.
# On-levelling changes premium to a common rate, not earned exposure.
periods = pd.DataFrame({"exposure": [500, 500], "rate": [630, 770]})
periods["earned_premium"] = periods["exposure"] * periods["rate"]
periods["on_level_premium"] = periods["exposure"] * periods["rate"].iloc[-1]
old_premium = periods["earned_premium"].sum()
on_level = periods["on_level_premium"].sum()

on_level_factor = on_level / old_premium
print(periods.to_string(index=False))
print("On-level factor:", on_level_factor)
print('Earned and on-level premium (£):', old_premium, on_level)

assert periods["earned_premium"].tolist() == [315000, 385000]
assert old_premium == 700000 and on_level == 770000
assert isclose(on_level_factor, 1.1)
```

**R:**

```{.r #pricing-reserving-depth-r}
# Synthetic micro-examples; monetary amounts in pounds unless stated.

# Each small case below isolates a distinct assumption; its results are not one
# forecast.

library(dplyr)
library(tibble)
start <- as.Date("2024-01-01")
end <- as.Date("2025-01-01")
mid <- as.Date("2024-07-01")
days <- as.numeric(end - start)
short_days <- as.numeric(mid - start)
exposure <- 1 + short_days / days
loss <- 300
earned_cost <- loss / exposure
count_cost <- loss / 2
print(list(covered_days = c(days, short_days)))
cat(sprintf("Loss per earned year and per contract (£): %.2f %.2f\n",
            earned_cost, count_cost))

print(list(earned_exposure_policy_years = exposure))

stopifnot(
  days == 366, as.numeric(mid - start) == 182,
  abs(exposure - 274 / 183) < 1e-12,
  abs(earned_cost - 27450 / 137) < 1e-10, count_cost == 150
)

# Equal earned policy-years under explicitly observed rates, not equal calendar
# time.
# On-levelling changes premium to a common rate, not earned exposure.
periods <- tibble(counts = c(500, 500), rates = c(630, 770)) |>
  mutate(earned_premium = counts * rates, on_level_premium = counts * last(rates))
counts <- periods$counts
rates <- periods$rates
old_premium <- sum(periods$earned_premium)
on_level <- sum(periods$on_level_premium)

on_level_factor <- on_level / old_premium
print(periods)
cat("On-level factor:", on_level_factor, "\n")
print(list(earned_premium = old_premium, on_level_premium = on_level))

stopifnot(
  all(counts * rates == c(315000, 385000)), old_premium == 700000,
  on_level == 770000, abs(on_level_factor - 1.1) < 1e-10
)

```

### Separate Mix, Rate Level and Cost Trend

An average can move even if no individual segment changes. Consider a separate illustrative book with two segments, A and B. Each cost and rate below is pounds per earned policy-year on the same gross coverage and cost-date basis. Initially 80% of exposure is A and 20% is B; prospective exposure is 20% A and 80% B. Suppose A's expected loss cost is £100 and B's is £300 at the historical cost level. The weighted average is 0.8 × £100 + 0.2 × £300 = £140 for the old mix, but 0.2 × £100 + 0.8 × £300 = £260 for the new mix. Nothing happened to either segment's cost: the book contains more B. This is a composition effect, not evidence that claims became more expensive within a segment.

The same arithmetic can also create an **apparent improvement**. Reverse the transition: begin with 20% A and 80% B, then move to 80% A and 20% B. The average loss cost falls from £260 to £140, although A remains £100 and B remains £300. A manager who attributes the whole fall to better underwriting would be wrong: no within-segment improvement is supplied. Compare each segment on the same exposure and cost-date basis, investigate why B's share fell, and monitor renewal and selection before changing the rating plan. The new mix is a different hypothetical period, not an observed reversal of the main portfolio.

Why might the mix move? A distribution partner may send more B business, A policies may not renew, or underwriting may change which risks it accepts. These possibilities have different consequences: a decline in A renewal could signal price or service friction, while a new B channel may bring risks unlike the older B experience. Investigate quote, bind and renewal counts by segment and period before treating the prospective weights as stable. Within each segment, expected loss cost can be understood as claim frequency per earned policy-year multiplied by average severity for the same claim definition and cost basis. A cost change can therefore come from more claims, larger claims, or both; shifts in reporting or coverage can imitate either. This decomposition supports a question to investigate, not proof of causation or a substitute for developing immature claims.

Now suppose the current segment rates are £150 and £350, unchanged throughout. Applying those same rates to the two mixes gives £190 and £310 respectively. Average premium per exposure has risen even though no rate change was implemented. On-levelling asks what the historical exposure would have earned at current rates; it does not by itself convert the old mix into the future mix. Here the segment rates and weights are given, with no mid-period rate change. The CAS [premium trend discussion](https://www.casact.org/abstract/introduction-premium-trend) explains why average premium per exposure may change without a rate change. In practice, compare segments on consistent cover and exposure, and investigate shifts within each segment rather than assuming these two groups are homogeneous.

Suppose the average cost dates are exactly one year apart and a 5% cost trend applies once to each segment, with no inflation already in the historical costs. Future segment costs are £105 and £315; on the prospective mix they average £273. If 20% of premium funds variable expenses and 5% is the target margin, 75% remains for loss. The gross indicated rate is £273 / 0.75 = £364 per policy-year. Current rates applied to that same prospective mix produce £310, so the indicated change is £364 / £310 − 1, approximately 17.42%. The equivalent loss-ratio calculation divides £273 / £310 by the permissible 0.75 and subtracts one. A misleading comparison of £364 with the old-mix £190 would combine a mix change with the rate indication.

This calculation assumes all expenses vary with premium, no fixed expenses or investment income, a stable segment definition and a prospective mix known in advance. Rate adequacy by segment need not follow from the aggregate result. Changing rates can itself alter who buys or renews: monitor the actual mix, retention and claims after implementation. Trend, competitive response and lawful use of classification require evidence and local judgement; this illustrative rate is not a filing or recommendation. The [paired checks](#checks-for-mix-and-development-comparisons) follow immediately. Their second half previews the [paid and incurred comparison](#when-paid-and-incurred-tell-different-stories) in the reserving section.

### Comparing Portfolio Mix and Development Methods {#checks-for-mix-and-development-comparisons}

These standalone programmes independently reproduce the mix, prospective indication and separate paid/incurred comparison. The expected values are hand-derived targets, not fitted estimates; prices are pounds per policy-year and the reserving example uses £000. The comparisons assume non-zero denominators, matching dates and bases, and a paid tail of 1.25 and an incurred tail of one after 24 months. The [development comparison](#when-paid-and-incurred-tell-different-stories) explains why they differ.

The segment table and separate paid/incurred inputs describe the portfolio and reporting bases. Follow the named segment weights into the comparison of mix and the paid/incurred alternatives; a change in the portfolio mix can change the aggregate even when each segment is unchanged.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<10\baselineskip\newpage\fi
```

**Python:**

```{.python #operating-depth-python}
"""Mix costs and rates in £ per earned policy-year. Reserves in £000."""
# Portfolio mix and reserving method can change the aggregate for different reasons.

from math import isclose

import pandas as pd

segments = pd.DataFrame({"segment": ["A", "B"],
                         "old_weight": [.8, .2], "new_weight": [.2, .8],
                         "cost": [100, 300], "rate": [150, 350]})

def weighted_average(weight_column, value_column):
    return (segments[weight_column] * segments[value_column]).sum()

old_cost = weighted_average('old_weight', 'cost')
new_cost = weighted_average('new_weight', 'cost')
old_rate = weighted_average('old_weight', 'rate')
new_rate = weighted_average('new_weight', 'rate')
# Trend the new mix cost before loading for expenses and margin.
segments["future_cost"] = segments["cost"] * 1.05
future_cost = weighted_average("new_weight", "future_cost")
print("Current and trended segment costs (£ per earned policy-year):")
print(segments.to_string(index=False))
indication = future_cost / .75
change = indication / new_rate - 1

print('Mix costs and rates (£ per earned policy-year):',
      old_cost, new_cost, old_rate, new_rate)
print('Future cost, indicated rate and change:', future_cost, indication, change)

ratio_change = (future_cost / new_rate) / .75 - 1
print("Loss-ratio change:", ratio_change)
print("Reversed cost and rate transition:", new_cost, old_cost, new_rate, old_rate)
assert segments["future_cost"].tolist() == [105, 315]
assert (old_cost, new_cost, old_rate, new_rate, future_cost) == (140, 260, 190, 310, 273)
assert indication == 364 and isclose(change, 54 / 310, abs_tol=1e-12)
# Reverse the mix; neither segment changes.
assert weighted_average('new_weight', 'cost') == 260
assert weighted_average('old_weight', 'cost') == 140
assert isclose(ratio_change, change, abs_tol=1e-12)


# Separately, compare paid and incurred development for the same cohort.
older = pd.DataFrame({"age": [12, 24], "paid": [40, 80],
                      "incurred": [80, 100]}).set_index("age")
age_12 = older.loc[12]
age_24 = older.loc[24]
paid = 30
incurred = 90
prior = 100
# Compare the projections before selecting an ultimate.
paid_factor = age_24.paid / age_12.paid
incurred_factor = age_24.incurred / age_12.incurred
# At 24 months, the older case balance of 20 is assumed paid in full later.
paid_tail = age_24.incurred / age_24.paid
paid_at_24 = paid * paid_factor
paid_ultimate = paid_at_24 * paid_tail
older_case = age_24.incurred - age_24.paid
print("Age factors, older case (£000), incurred tail:", paid_factor,
      incurred_factor, older_case, 1)
print("Older incurred if case released (£000):", age_24.incurred - older_case)
print("Paid at 24 months (£000), paid tail:", paid_at_24, paid_tail)
incurred_ultimate = incurred * incurred_factor
case = incurred - paid
emerged = 1 / incurred_factor
prior_unemerged = prior * (1 - emerged)
bf_ultimate = incurred + prior_unemerged
revised_ultimate = incurred * 1.20

print('Paid, incurred and BF ultimates (£000):',
      paid_ultimate, incurred_ultimate, bf_ultimate)

print('Revised ultimate (£000):', revised_ultimate)
print("Current case and implied paid-method IBNR (£000):", case, paid_ultimate - incurred)
print("Emerged proportion and remaining prior (£000):", emerged, prior_unemerged)
print("Paid, incurred, BF and revised unpaid (£000):",
      paid_ultimate - paid, incurred_ultimate - paid, bf_ultimate - paid, revised_ultimate - paid)

assert paid_at_24 == 60 and paid_tail == 1.25
assert older_case == 20
assert paid_ultimate - incurred == -15
assert (paid_factor, incurred_factor) == (2, 1.25)
assert (case, paid_ultimate, incurred_ultimate, bf_ultimate,
        revised_ultimate) == (60, 75, 112.5, 110, 108)
assert (paid_ultimate - paid, incurred_ultimate - paid,
        bf_ultimate - paid, revised_ultimate - paid) == (45, 82.5, 80, 78)
assert paid_ultimate - paid < case  # investigate, do not automatically select
```

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<8\baselineskip\newpage\fi
```

**R:**

```{.r #operating-depth-r}
# Mix costs and rates in £ per earned policy-year. Reserves in £000.

# Portfolio mix and reserving method can change the aggregate for different
# reasons.

library(dplyr)
library(tibble)
segments <- tibble(
  segment = c("A", "B"), old_weight = c(.8, .2),
  new_weight = c(.2, .8), cost = c(100, 300),
  rate = c(150, 350)
)
segments <- segments |> mutate(future_cost = cost * 1.05)
print(segments)
summary <- segments |>
  summarise(
    old_cost = sum(old_weight * cost), new_cost = sum(new_weight * cost),
    old_rate = sum(old_weight * rate), new_rate = sum(new_weight * rate),
    future_cost = sum(new_weight * future_cost)
  )
old_weights <- segments$old_weight
new_weights <- segments$new_weight
costs <- segments$cost
average <- function(weights, values) sum(weights * values)
old_cost <- summary$old_cost
new_cost <- summary$new_cost
old_rate <- summary$old_rate
new_rate <- summary$new_rate
# Trend the new mix cost before loading for expenses and margin.
future_cost <- summary$future_cost
indication <- future_cost / .75
change <- indication / new_rate - 1

print("Mix costs and rates (£ per earned policy-year), proportional change:")
print(list(
  old_cost = old_cost, new_cost = new_cost, old_rate = old_rate,
  new_rate = new_rate, future_cost = future_cost, indication = indication,
  change = change, ratio_change = (future_cost / new_rate) / .75 - 1,
  reverse_cost = c(new_cost, old_cost), reverse_rate = c(new_rate, old_rate)
))

stopifnot(
  all(segments$future_cost == c(105, 315)),
  all(c(old_cost, new_cost, old_rate, new_rate, future_cost) ==
        c(140, 260, 190, 310, 273)),
  indication == 364, abs(change - 54 / 310) < 1e-12,
  average(new_weights, costs) == 260,
  average(old_weights, costs) == 140,
  abs((future_cost / new_rate) / .75 - 1 - change) < 1e-12
)

# Separately, compare paid and incurred development for the same cohort.
older <- tibble(
  age = c(12, 24), paid = c(40, 80),
  incurred = c(80, 100)
)
paid <- 30
incurred <- 90
prior <- 100
# Paid and incurred development can imply different ultimates; neither is
# automatically selected.
age_12 <- older |> filter(age == 12)
age_24 <- older |> filter(age == 24)
paid_factor <- age_24$paid / age_12$paid
incurred_factor <- age_24$incurred / age_12$incurred
# Assume the older cohort pays its outstanding 20 after age 24.
paid_tail <- age_24$incurred / age_24$paid
paid_at_24 <- paid * paid_factor
paid_ultimate <- paid_at_24 * paid_tail
older_case <- age_24$incurred - age_24$paid
print(list(paid_factor = paid_factor, incurred_factor = incurred_factor,
           older_case = older_case, incurred_tail = 1,
           incurred_if_released = age_24$incurred - older_case))
print(list(paid_at_24 = paid_at_24, paid_tail = paid_tail))
incurred_ultimate <- incurred * incurred_factor
case <- incurred - paid
emerged <- 1 / incurred_factor
prior_unemerged <- prior * (1 - emerged)
bf_ultimate <- incurred + prior_unemerged
revised_ultimate <- incurred * 1.20

print(list(
  paid_ultimate = paid_ultimate, incurred_ultimate = incurred_ultimate,
  bf_ultimate = bf_ultimate, revised_ultimate = revised_ultimate,
  current_case = case, implied_ibnr = paid_ultimate - incurred,
  emerged = emerged, prior_unemerged = prior_unemerged,
  paid_unpaid = paid_ultimate - paid, incurred_unpaid = incurred_ultimate - paid,
  bf_unpaid = bf_ultimate - paid, revised_unpaid = revised_ultimate - paid
))

stopifnot(
  paid_at_24 == 60, paid_tail == 1.25, older_case == 20,
  paid_ultimate - incurred == -15
)
stopifnot(
  paid_factor == 2, incurred_factor == 1.25,
  all(c(
    case, paid_ultimate, incurred_ultimate, bf_ultimate,
    revised_ultimate
  ) == c(60, 75, 112.5, 110, 108)),
  all(c(
    paid_ultimate, incurred_ultimate, bf_ultimate,
    revised_ultimate
  ) - paid == c(45, 82.5, 80, 78)),
  paid_ultimate - paid < case
) # investigate, do not automatically select
```

### Checking Renewal, Claims and Event Terms

Start the `teaching_repairs` scripts with the renewal mix and simple claim probabilities just covered. The remaining checks preview [treaty reinstatement](#reinstating-an-exhausted-layer), [claims expenses and salvage](#expenses-recoveries-and-boundaries) and [losses across locations](#a-spatial-sensitivity-before-financial-terms). Keep these examples separate. The [second stage](#checks-for-the-additional-teaching-cases) covers practice and financial purpose.

**Python:**

```{.python #teaching-repairs-python}
"""Additional synthetic comparisons; pounds or £000 as labelled."""
# The sections are independent illustrative decisions; do not combine their totals.

from math import isclose

# Renewal mix: group loss costs in pounds per policy-year.
costs = (100, 300)

def weighted(counts):
    return sum(n * x for n, x in zip(counts, costs)) / sum(counts)

mix = {"initial": (1, 1), "old": (80, 20), "new": (20, 80)}
loss_costs = {label: weighted(counts) for label, counts in mix.items()}
margins = {label: 200 - cost for label, cost in loss_costs.items()}
print("Loss costs and premium less loss (£ per policy-year):", loss_costs, margins)
assert loss_costs == {"initial": 200, "old": 140, "new": 260}

# Two independent policies, each loss 0 or £100.

def distribution(p):
    return ((1 - p) ** 2, 2 * p * (1 - p), p ** 2)

severity = 100
for p in (.5, .25):
    probabilities = distribution(p)
    expected_count = sum(k * mass for k, mass in enumerate(probabilities))
    expected_loss = expected_count * severity
    unit_cost = expected_loss / 2
    pairs = [0, severity, severity, 2 * severity]
    squared = [(loss - expected_loss) ** 2 for loss in pairs]
    variance = 2 * p * (1 - p) * severity ** 2
    print("Probability, masses, count, loss, unit cost and variance (£ and £²):",
          p, probabilities, expected_count, expected_loss, unit_cost, variance)
    if p == .5:
        print("Equal-weight losses and squared deviations:", pairs, squared)
        assert sum(squared) / 4 == variance

assert distribution(.5) == (.25, .5, .25)
assert distribution(.25) == (.5625, .375, .0625)

# One stipulated treaty reinstatement; amounts in £000.
events = (250, 250, 250)

def recoveries(restorations):
    remaining, restored, result = 150, 0, []
    for event in events:
        if remaining == 0 and restored < restorations:
            remaining = 150
            restored += 1
        recovery = min(max(event - 100, 0), 150, remaining)
        result.append(recovery)
        remaining -= recovery
    return result

without = recoveries(0)
with_one = recoveries(1)
total_recovered = sum(with_one)
net_recovered = total_recovered - 15
print("Without and with reinstatement, total and after charge (£000):",
      without, with_one, total_recovered, net_recovered)
assert without == [150, 0, 0] and with_one == [150, 150, 0]
assert net_recovered == 285

# Separately identified claim expenses and salvage; £000.
expenses = 8 + 12
gross = 200 + expenses
after_salvage = gross - 10
print("Expenses, unpaid before and after salvage (£000):", expenses, gross, after_salvage)
assert (expenses, gross, after_salvage) == (20, 220, 210)

# Compare two locations (100 exposure each) before applying the event treaty.
def spatial(intensities):
    damage = [100 * x * .5 for x in intensities]
    insured = [max(x - 5, 0) for x in damage]
    event = sum(insured)
    ceded = min(max(event - 10, 0), 20)
    return damage, insured, event, ceded, event - ceded

print("Dispersed and concentrated (£000):", spatial((.5, .1)), spatial((.5, .5)))
# Check the changed-intensity scenario too.
assert spatial((.5, .1)) == ([25, 5], [20, 0], 20, 10, 10)
assert spatial((.5, .5)) == ([25, 25], [20, 20], 40, 20, 20)

```

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<8\baselineskip\newpage\fi
```

**R:**

```{.r #teaching-repairs-r}
# Additional synthetic comparisons; pounds or £000 as labelled.

# The sections are independent illustrative decisions; do not combine their
# totals.

# Renewal mix: loss costs in pounds per policy-year.
library(dplyr)
segments <- tibble(segment = c("low", "high"), cost = c(100, 300))
renewal_mix <- tibble(
  scenario = c("old", "old", "new", "new"),
  segment = c("low", "high", "low", "high"),
  count = c(80, 20, 20, 80)
)

# Match each count to its segment before weighting the loss costs.
indications <- renewal_mix |>
  left_join(segments, by = "segment", relationship = "many-to-one") |>
  group_by(scenario) |>
  summarise(loss_cost = sum(count * cost) / sum(count), .groups = "drop")
initial <- mean(segments$cost)
indications <- indications |> mutate(margin = 200 - loss_cost)
print(list(initial = initial, initial_margin = 200 - initial, renewal = indications))

# Verify the hand-worked loss costs by scenario.
old_mix <- indications |>
  filter(scenario == "old") |>
  pull(loss_cost)
new_mix <- indications |>
  filter(scenario == "new") |>
  pull(loss_cost)
stopifnot(old_mix == 140, new_mix == 260)

# Independent losses of £0 or £100 per policy.
distribution <- function(p) c((1 - p)^2, 2 * p * (1 - p), p^2)

severity <- 100
losses <- c(0, severity, severity, 2 * severity)
outcomes <- tibble(p = c(.5, .25)) |>
  rowwise() |>
  mutate(
    masses = list(distribution(p)),
    expected_count = sum((0:2) * masses),
    expected_loss = expected_count * severity,
    unit_cost = expected_loss / 2,
    variance = 2 * p * (1 - p) * severity^2
  ) |>
  ungroup()
squared <- (losses - outcomes$expected_loss[outcomes$p == .5])^2
print(outcomes, width = Inf)
print(outcomes$masses)
print(list(losses = losses, squared = squared))
stopifnot(
  all(distribution(.5) == c(.25, .5, .25)),
  all(distribution(.25) == c(.5625, .375, .0625)),
  mean(squared) == outcomes$variance[outcomes$p == .5]
)

# Treaty reinstatement: event losses and recoveries in £000.
events <- c(250, 250, 250)
recoveries <- function(restorations) {
  remaining <- 150
  restored <- 0
  result <- numeric(length(events))
  for (i in seq_along(events)) {
    if (remaining == 0 && restored < restorations) {
      remaining <- 150
      restored <- restored + 1
    }
    result[i] <- min(max(events[i] - 100, 0), 150, remaining)
    remaining <- remaining - result[i]
  }
  result
}

without <- recoveries(0)
with_one <- recoveries(1)
total_recovered <- sum(with_one)
net_recovered <- total_recovered - 15
expenses <- 8 + 12
gross <- 200 + expenses
after_salvage <- gross - 10
print(list(without = without, with_one = with_one, total = total_recovered,
           after_charge = net_recovered, expenses = expenses,
           unpaid_with_expenses = gross, unpaid_after_salvage = after_salvage))
stopifnot(
  all(without == c(150, 0, 0)), all(with_one == c(150, 150, 0)),
  net_recovered == 285, gross == 220, after_salvage == 210
)

# Two locations: damage and treaty amounts in £000.
# Compare two locations before applying the treaty to their combined event loss.
spatial <- function(intensities) {
  damage <- 100 * intensities * .5
  insured <- pmax(damage - 5, 0)
  event <- sum(insured)
  ceded <- min(max(event - 10, 0), 20)
  list(damage = damage, insured = insured, event = event, ceded = ceded, retained = event - ceded)
}

print(list(dispersed = spatial(c(.5, .1)), concentrated = spatial(c(.5, .5))))

# Verify both event intensity scenarios.
stopifnot(
  all(unlist(spatial(c(.5, .1))) == c(25, 5, 20, 0, 20, 10, 10)),
  all(unlist(spatial(c(.5, .5))) == c(25, 25, 20, 20, 40, 20, 20))
)

```

### Pricing One Workshop

A fictional renewal record identifies policy W001, a metalworking workshop in York, for 1 January 2025 to 1 January 2026 (end-exclusive), with £500,000 insured property value and a £100,000 payment limit after deductible. Assume the expiring annual premium was £1,600 on comparable cover with the same £1,000 deductible. The simplified quote covers specified fire damage and excludes flood; liability and business interruption are not included. Verify actual wording, valuation and underwriting information before relying on this summary. The quote record is:

| Field | Stipulated value |
|---|---|
| Policy, trade and location | W001; metalworking workshop; York |
| Coverage period | 1 January 2025 to 1 January 2026, end-exclusive |
| Insured property value | £500,000 |
| Fire cover and exclusions | Specified fire damage; flood, liability and business interruption excluded |
| Proposed and expiring deductible | £1,000 per claim |
| Payment limit after deductible | £100,000 |
| Expiring premium | £1,600 a year on comparable cover |

The insured value and limit are different: the limit caps the insurer's payment, while the property value describes the exposure. Suppose annual claim frequency is 0.2 and gross claim severity is equally likely to be £2,000 or £12,000. With a £1,000 deductible, the insured amounts are £1,000 and £11,000; the average insured severity is £6,000 and expected annual loss is £1,200. Add £100 fixed expense and divide by 0.70 because variable expenses and margin together take 30% of premium: the indication is approximately £1,857.14.

At renewal, a £3,000 deductible instead gives insured amounts £0 and £9,000, expected loss £900 and indication approximately £1,428.57 under the same assumptions. A zero insurer payment is retained in this gross-claim count convention. Against the £1,600 expiring premium on comparable cover, £1,857.14 is an increase of approximately 16.07%; the £3,000 deductible indication changes the cover and therefore is not a like-for-like renewal. For a £150,000 covered gross loss, the £1,000 deductible leaves £149,000 before the £100,000 payment limit caps the insurer payment at £100,000. Neither indication is a quote: frequency, severity, expenses, cover, customer behaviour and the policy wording need evidence, and no separate capital or catastrophe charge is included. The limit does not bind in these two loss examples. The contract, not insured value alone, decides the payment.

| Gross claim | Insured after £1,000 deductible | Insured after £3,000 deductible |
|---:|---:|---:|
| £2,000 | £1,000 | £0 |
| £12,000 | £11,000 | £9,000 |

The stages below are parts of complete standalone scripts; run them in order so later examples retain their imports.

Compare both terms for policy W001. If the renewal deductible rises to £1,500, the two payments become £500 and £10,500. Expected annual loss falls to £1,100, while the higher-deductible alternative stays at £900. The indication falls to approximately £1,714.29. The scripts suppress the like-for-like percentage because the new deductible differs from the expiring £1,000.

**Python:**

```{.python #practical-workshop-python}
"""Four separate synthetic actuarial decisions; amounts as labelled."""
import pandas as pd

# A £500,000 workshop has a £100,000 payment limit after deductible.
# Annual claim frequency is 0.2; each gross severity is equally likely.
workshop = pd.DataFrame({"gross": [2000, 12000], "probability": [0.5, 0.5]})

# W001 has two possible terms. Keep the same gross claims, including
# those that produce zero payment under the higher deductible.
terms = pd.DataFrame([
    ("W001", "renewal", 1000),
    ("W001", "higher deductible", 3000),
], columns=["policy_id", "scenario", "deductible"])
limit = 100000
frequency = 0.2
covered = terms.merge(workshop, how="cross")
covered["insured"] = (covered.gross - covered.deductible).clip(lower=0, upper=limit)
covered["weighted_loss"] = covered.insured * covered.probability
indications = (
    covered.groupby(["policy_id", "scenario", "deductible"])["weighted_loss"]
    .sum()
    .rename("mean_insured")
    .reset_index()
)
indications["expected_loss"] = frequency * indications.mean_insured
indications["premium"] = (indications.expected_loss + 100) / 0.70
print("W001 claims and indications (£):")
print(covered.to_string(index=False))
print(indications.to_string(index=False))

# Compare only the like-for-like renewal with the expiring premium.
by_scenario = indications.set_index(["policy_id", "scenario"])
renewal = by_scenario.loc["W001", "renewal"]
expiring_deductible = 1000
if renewal.deductible == expiring_deductible:
    renewal_change = (renewal.premium / 1600 - 1) * 100
    print("Like-for-like renewal change (%):", renewal_change)
else:
    renewal_change = None
    print("Deductible changed; no like-for-like comparison.")

before_limit = max(150000 - renewal.deductible, 0)
binding_payment = min(before_limit, limit)
print("Payment before and after the limit (£):", before_limit, binding_payment)

# Fixed checks for the original W001 terms.
higher = by_scenario.loc["W001", "higher deductible"]
assert renewal.expected_loss == 1200 and abs(renewal.premium - 13000 / 7) < 1e-10
assert higher.expected_loss == 900 and abs(higher.premium - 10000 / 7) < 1e-10
assert renewal_change is not None and abs(renewal_change - 225 / 14) < 1e-10
assert binding_payment == 100000
```

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<8\baselineskip\newpage\fi
```

**R:**

```{.r #practical-workshop-r}
# Four separate synthetic actuarial decisions; amounts as labelled.
library(dplyr)
library(tibble)

# A £500,000 workshop has a £100,000 payment limit after deductible.
# Annual claim frequency is 0.2; each gross severity is equally likely.
workshop <- tibble(gross = c(2000, 12000), probability = c(0.5, 0.5))

# W001 has two possible terms. Keep the same gross claims, including
# those that produce zero payment under the higher deductible.
terms <- tribble(
  ~policy_id, ~scenario, ~deductible,
  "W001", "renewal", 1000,
  "W001", "higher deductible", 3000
)
limit <- 100000
frequency <- 0.2
covered <- cross_join(terms, workshop) |>
  mutate(insured = pmin(pmax(gross - deductible, 0), limit))

indications <- covered |>
  summarise(
    mean_insured = sum(insured * probability),
    .by = c(policy_id, scenario, deductible)
  ) |>
  mutate(
    expected_loss = frequency * mean_insured,
    premium = (expected_loss + 100) / 0.70
  )
cat("W001 claims and indications (£):\n")
print(covered)
print(as.data.frame(indications))

# Compare only the like-for-like renewal with the expiring premium.
renewal <- indications |>
  filter(policy_id == "W001", scenario == "renewal")
expiring_deductible <- 1000
if (renewal$deductible == expiring_deductible) {
  renewal_change <- (renewal$premium / 1600 - 1) * 100
  cat("Like-for-like renewal change (%):", renewal_change, "\n")
} else {
  renewal_change <- NA_real_
  cat("Deductible changed; no like-for-like comparison.\n")
}

before_limit <- max(150000 - renewal$deductible, 0)
binding_payment <- min(before_limit, limit)
cat("Payment before and after the limit (£):", before_limit, binding_payment, "\n")

# Fixed checks for the original W001 terms.
higher <- indications |>
  filter(policy_id == "W001", scenario == "higher deductible")
stopifnot(
  renewal$expected_loss == 1200, abs(renewal$premium - 13000 / 7) < 1e-10,
  higher$expected_loss == 900, abs(higher$premium - 10000 / 7) < 1e-10,
  abs(renewal_change - 225 / 14) < 1e-10, binding_payment == 100000
)
```

### Selection, Renewal and the Underwriting Cycle

A change in the distribution of policies is **mix change**; it is not automatically adverse selection. Adverse selection is a mechanism in which take-up or retention differs by risk in a way that leaves the insurer with a less favourable group at the terms offered, especially where the customer knows something relevant that the price does not reflect. To see the distinction, suppose two initially equal groups have expected loss costs £100 and £300 per policy-year, and both are offered a single £200 premium before expenses. If 80 lower-cost and 20 higher-cost customers renew, their expected average loss is £140. If instead 20 lower-cost and 80 higher-cost customers renew, it is £260. The second mix has a higher expected cost, but these totals alone do not prove why customers left or that private information caused their choices. The £200 is not an adequate expense-loaded rate merely because it equals the initial average.

Suppose further, purely as a behavioural hypothesis, lower-risk customers have better outside offers and are more likely to leave after a price increase while higher-risk customers remain. The average cost of the retained book can rise; a further uniform increase may then change retention again. The insurer should compare quotes, acceptance, renewal, coverage and later developed claims by relevant group, examine competing explanations and assess lawful and fair use of data. Do not infer individual intent or causation from a single renewal cycle. The US [ASOP 12 on risk classification](https://www.actuarialstandardsboard.org/asops/risk-classification-practice-areas/) discusses adverse selection and risk classes in its professional context; it does not prescribe a universal classification. Segmentation can help match expected cost, but small samples, prohibited variables and changing behaviour can make a classification unreliable or inappropriate.

The **underwriting cycle** is a broader pattern in which market pricing, capacity and profitability can change over time. In a competitive period, premiums may fall or terms broaden; after poor results or reduced capacity, insurers may raise prices or tighten terms. Reporting delays, reserve revisions, capital, reinsurance and competition can interact, and different lines can behave differently. It is not a guaranteed clock or a rule that prices must turn on a particular date. A manager compares a prospective indication with market and operational evidence, documents the decision and monitors actual mix and claims rather than assuming either that the model dictates the price or that low current losses prove lasting adequacy. The CAS [underwriting-cycle abstract](https://www.casact.org/abstract/underwriting-cycles-and-business-strategies-0) identifies fluctuations in premiums and profitability; the hypothetical renewal example is not evidence that a specific market follows that mechanism.

### Reproducing the Calculation

The standalone Python and R programmes below use the same stipulated inputs, including the two-event fourth year. They check hand-derived benchmarks and the frequency–severity identity independently of agreement between languages. Values are pounds unless described as rates or proportions; rates are per policy-year. Assertions allow absolute tolerance 0.00000001 and relative tolerance 0.0000000001. The checks include treaty attachment and exhaustion. They test arithmetic, not the adequacy of the assumptions. The examples require no input files or network. To continue the narrative first, go to [the dated-record price check](#from-dated-records-to-a-price-check); return here for the complete code.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<14\baselineskip\newpage\fi
```

The listings begin with the portfolio and treaty assumptions, develop the historical claims, then calculate event recoveries before grouping them by year. The printed annual table includes the empty first year. The subsequent rate calculation shows £600,000 developed ultimate, £315,000 trended ordinary losses and a gross rate of £750 per policy-year; the net rate includes the treaty cost. The checks at the end compare these results with the hand calculation.

**Python:**

```{.python #pricing-python}
"""Synthetic portfolio, pounds and policy-years; not a commercial quote."""
# Keep the observed portfolio separate from the treaty and pricing assumptions.

from math import isclose

import pandas as pd

# Portfolio inputs: money in pounds, exposure in policy-years.
exposure = 1000
claims = 100
incurred = 500000
paid = 400000
factor = 1.2
event_ultimate = 300000
trend = 0.05

# Reinsurance and pricing assumptions.
retention = 100000
limit = 150000
treaty_cost = 110000
expense = 0.25
margin = 0.05
historical_premium = 700000
on_level_factor = 1.10

assert exposure > 0 and claims > 0 and 0 <= expense + margin < 1

# Develop past claims and isolate ordinary losses.
ultimate = incurred * factor
frequency = claims / exposure
severity = ultimate / claims
# Replace the historical event with the prospective allowance to avoid double counting.
historical_ordinary = ultimate - event_ultimate
ordinary = historical_ordinary * (1 + trend)

# Apply the occurrence treaty to each event before grouping by year.
events = pd.DataFrame({"year": [2, 3, 4, 4, 5],
                       "gross": [100000, 300000, 200000, 200000, 250000]})
events["ceded"] = (events["gross"] - retention).clip(lower=0, upper=limit)
# Preserve the empty year so the event mean uses all five years.
annual = (events.groupby("year", as_index=True)[["gross", "ceded"]].sum()
          .reindex(range(1, 6), fill_value=0))
annual["net"] = annual["gross"] - annual["ceded"]

print('Annual event losses by year (pounds):')
print(annual)

# Build rates from ordinary losses, event losses and treaty cost.
mean_gross = annual['gross'].mean()
mean_ceded = annual['ceded'].mean()
gross_loss = ordinary + mean_gross
mean_retained = mean_gross - mean_ceded
net_loss = ordinary + mean_retained + treaty_cost
net_excess = net_loss - gross_loss
loss_share = 1 - expense - margin
# Losses use the share of premium left after expense and margin.
gross_rate = gross_loss / exposure / loss_share
net_rate = net_loss / exposure / loss_share
on_level = historical_premium * on_level_factor
indicated_premium = gross_rate * exposure
rate_change = indicated_premium / on_level - 1
loss_ratio = gross_loss / on_level
ratio_change = loss_ratio / loss_share - 1

print("Frequency, severity (£), historical pure premium (£):",
      frequency, severity, frequency * severity)
print("Historical ordinary losses (£):", historical_ordinary)
print("Annual gross, ceded and retained means (£):", mean_gross, mean_ceded, mean_retained)
print("Gross and net bases and excess (£):", gross_loss, net_loss, net_excess)
print("Loss share, projected loss ratio and indicated change:", loss_share, loss_ratio, ratio_change)
print("On-level and indicated premiums (£):", on_level, indicated_premium)

print(f"Developed ultimate: £{ultimate:,.0f}")
print(f"Trended ordinary losses: £{ordinary:,.0f}")
print(f"Gross rate per policy-year: £{gross_rate:,.2f}")
print(f"Net rate per policy-year: £{net_rate:,.2f}")

# Verify the event table against the hand-calculated case.
assert annual.loc[1, 'gross'] == 0
assert events.loc[events['year'] == 4, 'gross'].tolist() == [200000, 200000]
assert annual['gross'].tolist() == [0, 100000, 300000, 400000, 250000]
assert events['gross'].max() == 300000
assert annual['gross'].max() == 400000 and annual['net'].max() == 200000
assert annual['net'].max() - annual['net'].mean() == 90000
# Hand-derived benchmarks in pounds, policy-years and proportions.
expected = [600000, .1, 6000, 315000, 210000, 100000,
            750, 5350 / 7, 770000, -2 / 77]
actual = [ultimate, frequency, severity, ordinary, mean_gross, mean_ceded,
          gross_rate, net_rate, on_level, rate_change]

assert all(isclose(a, b, rel_tol=1e-10, abs_tol=1e-8)
           for a, b in zip(actual, expected))
assert (gross_loss, net_loss, net_excess) == (525000, 535000, 10000)
assert isclose(ratio_change, rate_change)
assert isclose(on_level * (1 + ratio_change), indicated_premium)
assert isclose(frequency * severity, ultimate / exposure)
assert paid <= incurred <= ultimate and event_ultimate <= ultimate
assert min(max(50000 - retention, 0), limit) == 0
assert min(max(200000 - retention, 0), limit) == 100000
assert min(max(300000 - retention, 0), limit) == limit
```

**R:**

```{.r #pricing-r}
# Synthetic portfolio, pounds and policy-years; not a commercial quote.

# Separate the observed portfolio from treaty and pricing assumptions: the rate
# depends on both.

library(dplyr)
library(tidyr)
library(tibble)

# Portfolio inputs: money in pounds, exposure in policy-years.
exposure <- 1000
claims <- 100
incurred <- 500000
paid <- 400000
factor <- 1.2
event_ultimate <- 300000
trend <- 0.05

# Reinsurance and pricing assumptions.
retention <- 100000
limit <- 150000
treaty_cost <- 110000
expense <- 0.25
margin <- 0.05
historical_premium <- 700000
on_level_factor <- 1.10

stopifnot(exposure > 0, claims > 0, expense + margin >= 0, expense + margin < 1)

# Develop past claims and isolate ordinary losses.
ultimate <- incurred * factor
frequency <- claims / exposure
severity <- ultimate / claims
# Remove the historical catastrophe before adding a future event allowance to
# avoid double counting.
historical_ordinary <- ultimate - event_ultimate
ordinary <- historical_ordinary * (1 + trend)

# Apply the occurrence treaty before grouping by year.
events <- tibble(
  year = c(2, 3, 4, 4, 5),
  gross = c(100000, 300000, 200000, 200000, 250000)
) |>
  mutate(ceded = pmin(pmax(gross - retention, 0), limit))
# Preserve the empty year so the event mean uses all five years.
annual <- events |>
  group_by(year) |>
  summarise(gross = sum(gross), ceded = sum(ceded), .groups = "drop") |>
  complete(year = 1:5, fill = list(gross = 0, ceded = 0)) |>
  mutate(net = gross - ceded)

print("Annual event losses by year (pounds):")
print(annual)

annual_gross <- annual$gross
annual_ceded <- annual$ceded
annual_net <- annual$net
# Build rates from ordinary losses, event losses and treaty cost.
mean_gross <- mean(annual_gross)
mean_ceded <- mean(annual_ceded)
gross_loss <- ordinary + mean_gross
mean_retained <- mean_gross - mean_ceded
net_loss <- ordinary + mean_retained + treaty_cost
net_excess <- net_loss - gross_loss
loss_share <- 1 - expense - margin
# Losses use the share of premium left after expense and margin.
gross_rate <- gross_loss / exposure / loss_share
net_rate <- net_loss / exposure / loss_share
on_level <- historical_premium * on_level_factor
indicated_premium <- gross_rate * exposure
rate_change <- indicated_premium / on_level - 1
loss_ratio <- gross_loss / on_level
ratio_change <- loss_ratio / loss_share - 1

print(list(frequency = frequency, severity = severity,
           historical_pure = frequency * severity, historical_ordinary = historical_ordinary,
           mean_gross = mean_gross, mean_ceded = mean_ceded, mean_retained = mean_retained,
           gross_loss = gross_loss, net_loss = net_loss, net_excess = net_excess,
           loss_share = loss_share, loss_ratio = loss_ratio, ratio_change = ratio_change,
           on_level = on_level, indicated_premium = indicated_premium))
cat(sprintf("Developed ultimate: £%.0f\n", ultimate))
cat(sprintf("Trended ordinary losses: £%.0f\n", ordinary))
cat(sprintf("Gross rate per policy-year: £%.2f\n", gross_rate))
cat(sprintf("Net rate per policy-year: £%.2f\n", net_rate))

# Year 1 is empty; year 4 contains two separate occurrences.

stopifnot(
  (annual |> filter(year == 1) |> pull(gross)) == 0,
  all((events |> filter(year == 4) |> pull(gross)) == c(200000, 200000))
)
stopifnot(
  identical(annual_gross, c(0, 100000, 300000, 400000, 250000)),
  max(events$gross) == 300000, max(annual_gross) == 400000,
  max(annual_net) == 200000, max(annual_net) - mean(annual_net) == 90000
)
# Hand-derived benchmarks in pounds, policy-years and proportions.
expected <- c(
  600000, .1, 6000, 315000, 210000, 100000,
  750, 5350 / 7, 770000, -2 / 77
)
actual <- c(
  ultimate, frequency, severity, ordinary, mean_gross, mean_ceded,
  gross_rate, net_rate, on_level, rate_change
)

stopifnot(all(abs(actual - expected) <= 1e-8 + 1e-10 * abs(expected)))

stopifnot(
  gross_loss == 525000, net_loss == 535000, net_excess == 10000,
  abs(ratio_change - rate_change) < 1e-10,
  abs(on_level * (1 + ratio_change) - indicated_premium) < 1e-8,
  abs(frequency * severity - ultimate / exposure) < 1e-8,
  paid <= incurred, incurred <= ultimate, event_ultimate <= ultimate
)
recover <- function(x) min(max(x - retention, 0), limit)

stopifnot(recover(50000) == 0, recover(200000) == 100000,
          recover(300000) == limit)
```

The two programmes reproduce the arithmetic rather than establishing that the catalogue, trend or treaty cost is suitable. The prospective ordinary loss and event allowance must be revisited if the portfolio, cover or risk environment changes. In particular, five stipulated years cannot establish a dependable catastrophe distribution. The reserving section derives the historical ultimate from a deliberately small triangle; a defensible event model and broader sensitivities are still needed before a decision is made.

### From Dated Records to a Price Check

The cohort totals can be traced to a compact synthetic ledger, rather than accepted as unexplained inputs. The example programme represents 1,000 identical policies, each active from 1 January 2024 up to but excluding 1 January 2025. Because the full leap-year coverage interval is the denominator, these earn 1,000 policy-years. A row represents 100 identical claims: each occurs on 1 March, is reported on 5 March, pays £4,000 on 1 June and has a £1,000 outstanding case estimate at the year-end valuation. The row thus represents 100 reported claims, £400,000 paid and £500,000 incurred. This compression is a teaching convenience, not evidence that real claims are identical. The dates and values are synthetic; for real records, reconcile the extract to the policy and claims ledgers and check the meaning and effective dates of every case estimate.

One further claim, C2, occurs on 20 December but is reported only on 10 January 2025, and £10,000 is paid on 1 February while the £30,000 case estimate remains outstanding; the payment therefore increases incurred by £10,000. At the December valuation it is not known to the insurer and must not enter the reported snapshot. On 1 February it is included in the same accident-year cohort: the snapshot becomes 101 reported claims, £410,000 paid and £540,000 incurred. Its policy-year and accident-year membership follows its occurrence within the cohort, but its report and payment belong to the following calendar year. The ledger supports only those two valuation dates and rejects other dates; it does not reconstruct the case estimate on intervening dates. A retrospectively known late claim is not proof that all unreported claims are known.

Now attach an occurrence identifier to the compressed claims. Number the C1 records 1 to 100. Assume records 1–50 belong to one catastrophe, and records 51–100 are unrelated ordinary losses. Sharing a date and amount cannot establish that connection. A real allocation needs cause, location, and the treaty's occurrence definition. Keep C2 ordinary when it appears.

The following reconciliation uses £000. Each group of 50 contributes 50 × 4 paid and 50 × 1 case outstanding. Hold the event ultimate at 300 and allocate the rest of each selected portfolio ultimate to ordinary losses. Development is ultimate less paid and case, while gross unpaid includes the case balance.

| Valuation and group | Paid | Case | Development | Ultimate | Unpaid |
|---|---:|---:|---:|---:|---:|
| 31 December, event | 200 | 50 | 50 | 300 | 100 |
| 31 December, ordinary | 200 | 50 | 50 | 300 | 100 |
| 1 February, event | 200 | 50 | 50 | 300 | 100 |
| 1 February, ordinary + C2 | 210 | 80 | 4 | 294 | 84 |

The December selection uses 500 × 1.20 = 600. February uses the alternative 540 × 1.10 = 594 developed below. C2 adds 40 to ordinary incurred, but the remaining allowance for ordinary development falls from 50 to 4. That reduction of 46 more than offsets the new report. Ask for evidence supporting it before releasing any reserve. The [triangle checks](#reserving-triangle-python) expand the dated records and reproduce the split.

#### Reconcile Two Pricing Views

The pure-premium method divides future expected gross loss by future exposure, then loads it for variable expenses and margin. A loss-ratio view starts from the same £525,000 expected gross loss and the £770,000 on-level premium for comparable exposure. The projected loss ratio is approximately 68.18%; the permissible ratio under the stated expense and margin assumptions is 70%. Dividing the former by the latter and subtracting one produces the same approximately −2.60% change. Applying that change to the on-level premium gives £750,000, or £750 per policy-year. This reconciliation works because the two views use the same future loss, exposure, cost level and gross basis. It is not a second independent estimate of loss, and does not establish that the stipulated on-level factor or future loss is correct.

The comparison is easy to misuse: an on-level premium adjusts the observed portfolio to a common rate level, whereas changes in mix or exposure may still change future premium per unit. A different earning pattern or coverage changes the appropriate adjustment. Distinguish the experience-period on-levelling step from a projection of premium per exposure and from a trend in losses. Both the pure-premium and loss-ratio views need a consistent prospective basis.

#### From Experience to Segment Decisions

For an experience-based segment indication, first define the period, coverage, exposure and claim basis. Reconcile earned policy-years and reported claims to the source records, estimate ultimate claims on that same basis, and bring historical costs to the prospective cost period. Divide developed, trended losses by earned exposure to obtain an experience loss cost. Apply the same expense and margin conventions used for the overall indication before comparing it with the current premium for that segment. The aggregate indication can be adequate while a segment is not: use the expected future mix to reconcile segment indications back to the portfolio, rather than comparing different mixes.

The raw segment estimate may be noisy. Credibility blends it with a complement, such as a broader comparable portfolio, using a weight on the segment estimate and the remaining weight on the complement. More relevant, stable experience may justify more weight, but exposure alone does not establish credibility: claim volatility, concentration, development maturity and changes in the segment also matter. The complement must be on a compatible coverage, period and cost basis. A stable but systematically different complement can pull the estimate towards the wrong answer. Compare the segment-only, complement-only and blended indications; investigate whether the decision changes, and monitor subsequent experience. The stipulated weights in the example below illustrate this trade-off, not an estimated optimal weight.

A generalised linear model (GLM) offers another way to relate expected claims or claim costs to several characteristics at once. In pricing, an analyst might fit claim frequency with earned exposure as an offset, so a longer observation period is not mistaken for a higher rate per policy-year, and model positive claim severity separately, then combine the predictions on consistent coverage and time bases. The resulting relativities are conditional on the model, available variables and data; correlated characteristics, sparse cells, shifts in portfolio mix and omitted drivers can distort them. Validate predictions on suitably separated data, inspect segment errors and large claims, and assess fairness and permitted use locally before applying a rating factor. This is a practical overview, not a derivation or a fitted pricing model; the [GLM primer](../primer_glm/primer_glm.html) develops the statistical machinery. A model prediction remains an input to actuarial judgement, expenses and the commercial decision, not a guarantee of an adequate or lawful price.

#### A Failed Assumption and a Revision

For this comparison, suppose future coverage runs from 1 March 2025 to 1 March 2026, after both valuations. Stipulate that the same one-year interval separates the average cost dates underlying each selected historical ultimate and the future costs; the 5% trend does not duplicate inflation already included in either ultimate. These are simplifying assumptions, not dates inferred from the valuation. Suppose we assumed no more claims from the cohort would be reported. The late report falsifies that assumption; it does not by itself prove the selected ultimate factor wrong. Replacing the old snapshot with the later one and mechanically retaining the same 1.2 factor, £300,000 catastrophe attribution, trend and other price assumptions gives an illustrative gross indication of £822 per policy-year instead of £750. This is a sensitivity, not a recommended new selection: the older and later snapshots have different development ages, and blindly using the same age-to-ultimate factor may itself overstate the result. For a transparent alternative, suppose instead that a 1.1 later-age factor is selected: £540,000 becomes £594,000 ultimate, and removing £300,000, trending the remainder and adding £210,000 gives £518,700 of expected gross loss. With the same exposure and loading, the revised indication is £741 per policy-year. The 1.1 factor is hypothetical, not estimated from these records; it changes the indication by £81 from the fixed-factor sensitivity, and by £9 from the original indication. In practice, estimate development at the later age, review the additional claim and its case estimate, and check whether it belongs in the catastrophe attribution. The revision is conditional on those unverified selections, not a recommended price.

#### Uncertainty and Pooling

A separate miniature probability model makes the difference between average cost and variation visible. Consider two independent, identical policies, each with a one-half chance of one £100 loss and otherwise no loss. The four equally likely pairs produce aggregate losses £0, £100, £100 and £200. The mean is £100. To measure spread around that mean, subtract £100 from each possible aggregate loss, square each difference and average the results using the outcome probabilities. This average squared deviation is the **population variance**: the four squared deviations are 10,000, 0, 0 and 10,000, so their average is 5,000 squared pounds. Squaring prevents positive and negative deviations from cancelling, but changes the unit from pounds to pounds squared. The square root, called the standard deviation, returns to pounds; neither measure alone describes the tail.

Equivalently, the claim count has a binomial distribution: a count of successes in a fixed number of independent trials with the same success probability. Its variance is the number of trials times the success probability times the failure probability. Here that is two times one-half times one-half; multiplying by £100 squared gives the same loss variance, 5,000 squared pounds. This is a hand-check on the enumeration, not a fit to the portfolio. Each policy can have at most one claim of a fixed size. A shared storm can cause losses to occur together, creating positive co-movement and increasing aggregate variance relative to otherwise comparable independent losses. Other forms of dependence can be negative and reduce aggregate variance; the direction must be established for the risks being modelled. Real frequency, severity and their dependence require their own evidence. See [OpenStax, *Introductory Statistics*, section 4.3](https://openstax.org/books/introductory-statistics/pages/4-3-binomial-distribution) for the conditions of this distribution.

A small group's observed estimate may fluctuate so much that a related broader estimate is useful. Suppose a group's loss cost is £600 and a comparable external complement is £400 per policy-year on the same gross, period and cost basis. Assigning a stipulated weight of 25% to the group and 75% to the complement yields £450. At zero weight the result is the complement; at full weight it is the group. This illustrates credibility weighting, not a calculated credibility standard: the weight is not estimated from data. Assess the relevance, overlap and homogeneity of the complement, and distinguish sampling uncertainty from systematic change or unfair classification. The US [Actuarial Standard of Practice No. 25, December 2013, sections 3.2–3.5](https://www.actuarialstandardsboard.org/wp-content/uploads/2014/02/asop025_174.pdf) discusses selecting experience and applying credibility procedures; it is professional guidance in its jurisdiction, not a universal rule for this arbitrary example.

The frequency–severity identity for totals is not a full distribution. For each of two independent exposures, let a claim occur with probability one-half; conditional on a claim, let its severity be £100 or £300 with equal probability, independently of the count and of the other exposure. Aggregate loss is the sum of the severities of claims that occur. Enumerating all 16 equally likely indicator and severity combinations gives counts 4, 4, 1, 4, 2 and 1 at losses £0, £100, £200, £300, £400 and £600 respectively. The mean is £200 and the chance of loss strictly above £300 is 3/16. If every claim instead costs £200, the mean remains £200 but the strict exceedance probability is 1/4. The example shows that a mean does not fix a tail; it does not imply that changing severity variability always changes every threshold in the same direction. Shared storms and dependent claim sizes violate the independent construction, and actual exposure need not permit at most one claim per policy. The accompanying seeded simulation estimates 3/16 with 16,000 trials and a tolerance of 0.02 as a check on enumeration, not as evidence that the portfolio follows this model.

Carry that blend through to a segment rate. In a separate synthetic segment, suppose 100 earned policy-years have £60,000 selected ultimate loss after development and trend to the future cost level. Its experience loss cost is £600 per policy-year. On the same basis, the comparable complement is £400; the selected 25% segment weight gives £450. With the earlier assumption that 30% of premium funds expenses and margin, divide each loss cost by 0.70. The segment-only indication is £857.14, the complement-only indication £571.43 and the blended indication £642.86. Against a current segment premium of £800 on the same future exposure and coverage basis, these imply approximately +7.14%, −28.57% and −19.64%, respectively. The sign of the indicated change depends on the weighting assumption, so the small-group estimate and complement both deserve investigation before choosing a rate. These are conditional gross indications, not actual premiums or evidence that a reduction is appropriate. The £60,000 is a stipulated developed and trended amount, not a result reconstructed from claim records; check its development, trend and exposure reconciliation in real work. The assumption of variable expenses and margin excludes fixed costs and investment income. The [paired experience programmes](#experience-python) check the arithmetic.

For the credibility blend, the 25% weight is selected solely to make the trade-off visible; no sample size, variance or calibrated formula supports it here. If the small group's actual underlying expected loss cost were £600, blending its £600 estimate with a £400 complement would pull the £450 result £150 below that hypothetical truth. If its true cost were £400, the same blend would be £50 above it. Pooling can reduce sampling variation but a mismatched complement can introduce systematic error. Neither hypothetical truth is observed, and one example does not prove which weight is best. Compare cover, period, exposure, gross/net and cost level before pooling; distinguish predictive accuracy from lawful and fair use.

To see the stability trade-off rather than only one blended estimate, imagine repeated samples from a group with true expected cost £600 per policy-year. In this deliberately simple population, the group's estimate is equally likely to be £0 or £1,200. Its mean is £600 and its variance is 360,000 squared pounds per policy-year squared. Blend each observation with the same fixed £400 complement using the stipulated 25% group weight. The two possible blends are £300 and £600, with mean £450 and variance 22,500. The blend fluctuates less, but its mean is £150 below this group's assumed true cost. To measure error against the assumed £600 truth, subtract £600 from each blend, square those errors and average them: the errors are −£300 and £0, their squares are 90,000 and 0, and their average is 45,000. This is the **mean squared error** (MSE), in squared pounds per policy-year squared. It combines fluctuation around the blend's own mean with systematic displacement from the truth. Here the two squared deviations from the £450 blend mean are 22,500 and 22,500, giving variance 22,500; the bias is £450 − £600 = −£150, whose square is 22,500. Adding variance and squared bias gives the same MSE of 45,000. The unblended estimate's mean squared error here is 360,000. This advantage follows from the deliberately chosen high sample variability, complement and weight; it is not a universal result.

For contrast, suppose a different group's true cost is £400 and its estimate is equally likely to be £0 or £800. With the same complement and weight, the two blends are £300 and £500, their mean is £400 and variance is 10,000, compared with 160,000 for the unblended estimate. The complement happens to match this group's truth; in the first group it does not. These are exact enumerations of two hypothetical sampling distributions, not fitted credibility models. A real weight depends on data volume, variation and the predictive relevance of the complement; a smaller variance does not by itself establish fairness, calibration or lower error in every setting. The [US Actuarial Standard of Practice No. 25](https://www.actuarialstandardsboard.org/wp-content/uploads/2014/02/asop025_174.pdf) discusses selecting relevant experience and credibility procedures in its jurisdiction.

The standalone programmes check both price views against hand totals and use binomial variance as a separate check on the probability model. The selected factor and catastrophe allowance remain assumptions.

Follow reported claims through paid and case amounts to incurred. With the factor fixed, C2 raises incurred from £500,000 to £540,000 and the gross rate from £750 to £822. The segment, aggregate distribution, and reserve sensitivities are separate checks.

Change the late claim case amount from £30,000 to £40,000. The December price and its loss-ratio reconciliation stay fixed. The two February rates become £840 with the original factor and £757.50 with the later-age factor. The historical event attribution and the prospective allowance stay fixed in both calculations.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<14\baselineskip\newpage\fi
```

**Stage 1 — Ledger.** Run stages in order; the complete standalone scripts contain all stages.

**Python:**

```{.python #experience-python}
"""Synthetic dated ledger and pricing checks; money is in pounds."""
# Compare what was known at each valuation before drawing conclusions about the rate.

from datetime import date
from itertools import product
from math import isclose

import pandas as pd

D = date.fromisoformat
start = D('2024-01-01')
end = D('2025-01-01')  # end is exclusive

policies = pd.DataFrame([{"count": 1000, "start": start, "end": end}])
claims = pd.DataFrame([
    {"count": 100, "occurrence": D('2024-03-01'), "report": D('2024-03-05'),
     "payment": D('2024-06-01'), "paid": 4000, "case": 1000},
    {"count": 1, "occurrence": D('2024-12-20'), "report": D('2025-01-10'),
     "payment": D('2025-02-01'), "paid": 10000, "case": 30000},
])

assert ((policies['count'] > 0) & (policies['start'] < policies['end'])).all()
assert ((claims['count'] > 0) & (claims['occurrence'] <= claims['report']) &
        (claims['report'] <= claims['payment']) & (claims['paid'] >= 0) &
        (claims['case'] >= 0)).all()

# Convert covered days to policy-years before calculating a rate.
policy_days = (policies['end'] - policies['start']).map(
    lambda duration: duration.days)
exposure = (policies['count'] * policy_days / (end - start).days).sum()


def snapshot(valuation):
    if valuation not in (D('2024-12-31'), D('2025-02-01')):
        raise ValueError('only the two stipulated valuation dates are supported')
    included = claims.loc[(claims['occurrence'] >= start) &
                          (claims['occurrence'] < end) &
                          (claims['report'] <= valuation)].copy()
    included['paid_to_date'] = included['count'] * included['paid'].where(
        included['payment'] <= valuation, 0)
    included['case_total'] = included['count'] * included['case']
    paid = included['paid_to_date'].sum()
    return {'count': included['count'].sum(), 'paid': paid,
            'incurred': paid + included['case_total'].sum()}


old = snapshot(D('2024-12-31'))
updated = snapshot(D('2025-02-01'))

# Compare information available at the two valuation dates.
print('Valuation snapshots (count, paid and incurred):')
print('31 December:', old)
print('1 February:', updated)

# Replace historical catastrophe by a separate prospective allowance.
historical_event = 300000
trend = 1.05
future_events = 210000
loss_share = .70
fixed_factor = 1.2
later_factor = 1.1


def price(incurred, factor):
    ultimate = incurred * factor
    future_loss = (ultimate - historical_event) * trend + future_events
    rate = future_loss / exposure / loss_share
    return {"ultimate": ultimate, "future_loss": future_loss, "rate": rate}


# Hold development fixed first, then change only the later-age selection.
december = price(old["incurred"], fixed_factor)
february_fixed = price(updated["incurred"], fixed_factor)
february_later = price(updated["incurred"], later_factor)
frequency = old["count"] / exposure
severity = december["ultimate"] / old["count"]
pure_premium = frequency * severity
print("Earned policy-years, reported frequency, allocated severity and pure premium:",
      exposure, frequency, severity, pure_premium)
fixed_reduction = february_fixed["rate"] - february_later["rate"]
original_reduction = december["rate"] - february_later["rate"]
print("Later selection reduction from fixed and original rates (£):",
      fixed_reduction, original_reduction)
print("Ultimate and future loss (£), rate (£ per policy-year):")
print(pd.DataFrame({
    "December": december,
    "February, fixed factor": february_fixed,
    "February, later factor": february_later,
}).T)

# Reconcile on-level premium to the same December prospective loss.
on_level_premium = 700000 * 1.10
loss_ratio = december["future_loss"] / on_level_premium
change = loss_ratio / loss_share - 1
on_level_rate = on_level_premium * (1 + change) / exposure
print("December loss ratio, proportional change and rate:",
      loss_ratio, change, on_level_rate)

# Fixed checks for the two snapshots and the three selections.
try:
    snapshot(D('2025-01-15'))
except ValueError:
    pass
else:
    raise AssertionError('unsupported valuation accepted')

assert exposure == 1000 and old == {'count': 100, 'paid': 400000, 'incurred': 500000}
assert updated == {'count': 101, 'paid': 410000, 'incurred': 540000}
assert isclose(frequency, 0.1) and severity == 6000 and pure_premium == 600
assert isclose(fixed_reduction, 81) and isclose(original_reduction, 9)
assert isclose(december["rate"], 750)
assert isclose(february_fixed["rate"], 822)
assert isclose(february_later["rate"], 741)
assert isclose(change, -2 / 77)
assert isclose(on_level_rate, december["rate"])
```

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<8\baselineskip\newpage\fi
```

**R:**

```{.r #experience-r}
# Synthetic dated ledger and pricing checks; money is in pounds.

# Compare what was known at each valuation before drawing conclusions about the
# rate.

library(dplyr)
library(tibble)

start <- as.Date("2024-01-01")
end <- as.Date("2025-01-01") # end exclusive
policies <- tibble(n = 1000, start = start, end = end)
claims <- tibble(
  n = c(100, 1), occurrence = as.Date(c("2024-03-01", "2024-12-20")),
  report = as.Date(c("2024-03-05", "2025-01-10")),
  payment = as.Date(c("2024-06-01", "2025-02-01")),
  paid = c(4000, 10000), case = c(1000, 30000)
)

stopifnot(
  all(policies$n > 0), all(policies$start < policies$end),
  all(claims$n > 0), all(claims$occurrence <= claims$report),
  all(claims$report <= claims$payment), all(claims$paid >= 0),
  all(claims$case >= 0)
)

# Convert covered days to policy-years before calculating a rate.
exposure <- sum(
  policies$n * as.numeric(policies$end - policies$start) /
    as.numeric(end - start)
)

snapshot <- function(valuation) {
  if (!(valuation %in% as.Date(c("2024-12-31", "2025-02-01")))) {
    stop("only the two stipulated valuation dates are supported")
  }
  totals <- claims |>
    filter(occurrence >= start, occurrence < end, report <= valuation) |>
    mutate(
      paid_to_date = n * if_else(payment <= valuation, paid, 0),
      case_total = n * case
    ) |>
    summarise(
      count = sum(n), paid = sum(paid_to_date),
      incurred = paid + sum(case_total)
    )
  unlist(totals, use.names = TRUE)
}

old <- snapshot(as.Date("2024-12-31"))
updated <- snapshot(as.Date("2025-02-01"))

# Compare information available at the two valuation dates.
print("Valuation snapshots (count, paid and incurred):")
print(list(december = old, february = updated))

# Replace historical catastrophe by a separate prospective allowance.
historical_event <- 300000
trend <- 1.05
future_events <- 210000
loss_share <- .70
fixed_factor <- 1.2
later_factor <- 1.1

price <- function(incurred, factor) {
  ultimate <- incurred * factor
  future_loss <- (ultimate - historical_event) * trend + future_events
  rate <- future_loss / exposure / loss_share
  list(ultimate = ultimate, future_loss = future_loss, rate = rate)
}

# Hold development fixed first, then change only the later-age selection.
december <- price(old["incurred"], fixed_factor)
february_fixed <- price(updated["incurred"], fixed_factor)
february_later <- price(updated["incurred"], later_factor)
frequency <- old[["count"]] / exposure
severity <- december$ultimate / old[["count"]]
pure_premium <- frequency * severity
print(list(exposure = exposure, frequency = frequency, severity = severity,
           pure_premium = pure_premium))
fixed_reduction <- february_fixed$rate - february_later$rate
original_reduction <- december$rate - february_later$rate
cat("Later selection reduction from fixed and original rates (£):",
    fixed_reduction, original_reduction, "\n")
cat("Ultimate and future loss (£), rate (£ per policy-year):\n")
selections <- bind_rows(
  December = december, February_fixed = february_fixed,
  February_later = february_later, .id = "selection"
)
print(as.data.frame(selections))

# Reconcile on-level premium to the same December prospective loss.
on_level_premium <- 700000 * 1.10
loss_ratio <- december$future_loss / on_level_premium
change <- loss_ratio / loss_share - 1
on_level_rate <- on_level_premium * (1 + change) / exposure
cat("December loss ratio, proportional change and rate:",
    loss_ratio, change, on_level_rate, "\n")

# Fixed checks for the two snapshots and the three selections.
stopifnot(
  inherits(try(snapshot(as.Date("2025-01-15")), silent = TRUE), "try-error"),
  exposure == 1000, all(old == c(100, 400000, 500000)),
  all(updated == c(101, 410000, 540000)),
  frequency == 0.1, severity == 6000, pure_premium == 600,
  abs(fixed_reduction - 81) < 1e-8, abs(original_reduction - 9) < 1e-8,
  abs(december$rate - 750) < 1e-8,
  abs(february_fixed$rate - 822) < 1e-8,
  abs(february_later$rate - 741) < 1e-8,
  abs(change - (-2 / 77)) < 1e-10,
  abs(on_level_rate - december$rate) < 1e-8
)
```

**Stage 2 — Probability.** Continue from the preceding stage; inputs and imports carry forward.

**Python:**

```{.python #experience-probability-python}
# Four equiprobable outcomes: each policy independently incurs zero or 100.
fixed_severity = 100
losses = [fixed_severity * sum(pair) for pair in product((0, 1), repeat=2)]
mean = sum(losses) / len(losses)
squared_deviations = [(x - mean) ** 2 for x in losses]
variance = sum(squared_deviations) / len(losses)
print("Pair losses (£), squared deviations (£²) and population variance (£²):",
      losses, squared_deviations, variance)

# Compare the two independent claim probabilities on the same exposure.
for probability in (0.5, 0.25):
    masses = [(1 - probability) ** 2, 2 * probability * (1 - probability),
              probability ** 2]
    expected_count = 2 * probability
    expected_loss = expected_count * fixed_severity
    print("Claim probability:", probability, "masses at counts 0, 1, 2:", masses,
          "expected count:", expected_count, "total (£):", expected_loss,
          "per policy-year (£):", expected_loss / 2)

assert sorted(losses) == [0, 100, 100, 200]
assert squared_deviations == [10000, 0, 0, 10000]
assert mean == 100 and variance == 5000  # also 2 * .5 * .5 * 100**2
assert masses == [9/16, 6/16, 1/16] and expected_loss == 50
# Blend the segment loss cost with a separate complementary estimate.
weight = .25
segment_exposure = 100
segment_ultimate = 60000
segment_cost = segment_ultimate / segment_exposure
complement = 400
blend = weight * segment_cost + (1 - weight) * complement


print("Segment, complement and blend (£ per policy-year):", segment_cost, complement, blend)
print("Blend less each hypothetical true cost (£):", blend - segment_cost, blend - complement)

# Illustrative segment rate: hand targets 857.14, 571.43 and 642.86.
current_rate = 800
segment_rates = [cost / loss_share for cost in (segment_cost, complement, blend)]
segment_changes = [rate / current_rate - 1 for rate in segment_rates]

print("Segment, complement and blended rates (£ per policy-year):", segment_rates)
print("Proportional changes from the current rate:", segment_changes)

# Fixed checks for the stipulated segment and complement.
assert segment_cost == 600 and blend == 450
assert min(segment_cost, complement) <= blend <= max(segment_cost, complement)
assert 0 * segment_cost + 1 * complement == complement
assert 1 * segment_cost + 0 * complement == segment_cost
assert all(abs(a - b) < 1e-10 for a, b in zip(segment_rates, (6000/7, 4000/7, 4500/7)))
assert all(abs(a - b) < 1e-10 for a, b in zip(segment_changes, (1/14, -2/7, -11/56)))
# Count/size enumeration, independent severity draws for each count.
sizes = (100, 300)
count_weights = [(0, 8), (1, 4), (2, 4)]
expected_severity = sum(sizes) / len(sizes)
expected_count = sum(count * weight for count, weight in count_weights) / 16
aggregate_prob = {}
for count, weight in count_weights:
    combinations = list(product(sizes, repeat=count))
    for severities in combinations:
        total = sum(severities)
        path_mass = weight / 16 / len(combinations)
        print("Count:", count, "sizes:", severities, "loss (£):", total, "mass:", path_mass)
        aggregate_prob[total] = aggregate_prob.get(total, 0) + path_mass

aggregate_mean = sum(x * mass for x, mass in aggregate_prob.items())
exceedance = sum(mass for x, mass in aggregate_prob.items() if x > 300)
print("Aggregate loss probabilities:", dict(sorted(aggregate_prob.items())))
print("Expected count, severity (£), aggregate (£), probability above £300:",
      expected_count, expected_severity, aggregate_mean, exceedance)

# Check the distribution against hand enumeration.
assert [aggregate_prob[x] for x in (0, 100, 200, 300, 400, 600)] == [
    8/16, 2/16, 1/16, 2/16, 2/16, 1/16]
assert expected_count == 0.75 and expected_severity == 200
assert aggregate_mean == expected_count * expected_severity == 150
assert exceedance == 3/16
```

**R:**

```{.r #experience-probability-r}
# Four equiprobable outcomes: each policy independently incurs zero or 100.
fixed_severity <- 100
outcomes <- expand.grid(a = 0:1, b = 0:1)
losses <- fixed_severity * (outcomes$a + outcomes$b)
mean_loss <- mean(losses)
squared_deviations <- (losses - mean_loss)^2
variance <- mean(squared_deviations)
print(list(pair_losses = losses, squared_deviations = squared_deviations,
           mean_loss = mean_loss, variance = variance))

# Compare the two independent claim probabilities on the same exposure.
for (probability in c(0.5, 0.25)) {
  masses <- dbinom(0:2, size = 2, prob = probability)
  expected_count <- sum((0:2) * masses)
  expected_loss <- expected_count * fixed_severity
  print(list(claim_probability = probability, count_masses = masses,
             expected_count = expected_count, total = expected_loss,
             per_policy_year = expected_loss / 2))
}
stopifnot(
  all(sort(losses) == c(0, 100, 100, 200)), mean_loss == 100, variance == 5000,
  all(sort(squared_deviations) == c(0, 0, 10000, 10000)),
  all(masses == c(9/16, 6/16, 1/16)), expected_loss == 50
)
# Blend the segment loss cost with a separate complementary estimate.
weight <- .25
segment_exposure <- 100
segment_ultimate <- 60000
segment_cost <- segment_ultimate / segment_exposure
complement <- 400

blend <- weight * segment_cost + (1 - weight) * complement
print(list(segment_cost = segment_cost, complement = complement, blend = blend,
           bias_if_segment_true = blend - segment_cost,
           bias_if_complement_true = blend - complement))
# Illustrative segment rate: hand targets 857.14, 571.43 and 642.86.
current_rate <- 800
segment_rates <- c(segment_cost, complement, blend) / loss_share
segment_changes <- segment_rates / current_rate - 1

print(list(segment_rates = segment_rates, changes = segment_changes))

# Verify each segment indication.
stopifnot(
  segment_cost == 600, blend == 450,
  blend >= min(segment_cost, complement), blend <= max(segment_cost, complement),
  0 * segment_cost + 1 * complement == complement,
  1 * segment_cost + 0 * complement == segment_cost,
  all(abs(segment_rates - c(6000 / 7, 4000 / 7, 4500 / 7)) < 1e-10),
  all(abs(segment_changes - c(1 / 14, -2 / 7, -11 / 56)) < 1e-10)
)


# Count/size enumeration, independent severity draws for each count.
sizes <- c(100, 300)
count_weights <- c(8, 4, 4)
expected_severity <- mean(sizes)
expected_count <- sum((0:2) * count_weights) / 16
paths <- list()
for (count in 0:2) {
  # The empty sequence contributes one path with zero loss.
  totals <- 0
  if (count > 0) {
    draws <- expand.grid(rep(list(sizes), count))
    totals <- rowSums(draws)
  }
  paths[[count + 1]] <- tibble(
    count = count, outcome = totals,
    probability = count_weights[count + 1] / 16 / length(totals)
  )
}
aggregate_paths <- bind_rows(paths)
print(aggregate_paths)
aggregate_prob <- aggregate_paths |>
  summarise(mass = sum(probability), .by = outcome) |>
  arrange(outcome)
aggregate_mean <- sum(aggregate_prob$outcome * aggregate_prob$mass)
exceedance <- sum(aggregate_prob$mass[aggregate_prob$outcome > 300])
print(aggregate_prob)
print(list(expected_count = expected_count, expected_severity = expected_severity,
           aggregate_mean = aggregate_mean, exceedance = exceedance))

# Verify the stated aggregate distribution.
stopifnot(
  all(aggregate_prob$outcome == c(0, 100, 200, 300, 400, 600)),
  all(aggregate_prob$mass == c(8, 2, 1, 2, 2, 1) / 16),
  sum(aggregate_prob$mass) == 1, expected_count == 0.75, expected_severity == 200,
  aggregate_mean == expected_count * expected_severity, aggregate_mean == 150,
  exceedance == 3 / 16
)
```

**Stage 3 — Tail.** Continue from the preceding stage; inputs and imports carry forward.

**Python:**

```{.python #experience-tail-python}
# Tail selection is hypothetical; values in £000.
at_last_observed_age = 90
to_age_24 = 1.25
before_tail = at_last_observed_age * to_age_24
no_tail = 1
selected_tail = 1.1
tail_factors = (no_tail, selected_tail, 1.2)
paid = 30
ultimate_tail = [before_tail * factor for factor in tail_factors]
unpaid_tail = [ultimate - paid for ultimate in ultimate_tail]
combined_factor = to_age_24 * selected_tail
tail_difference = unpaid_tail[2] - unpaid_tail[1]
print("Combined factor:", combined_factor, "tail difference (£000):", tail_difference)
print("Tail ultimates and unpaid (£000):", ultimate_tail, unpaid_tail)

# Joint conditional tail and inflation, £000; increase unpaid only.
tail_unpaid = before_tail * selected_tail - paid
no_tail_unpaid = before_tail * no_tail - paid
inflation = 1.05
joint_unpaid = tail_unpaid * inflation
inflation_only_unpaid = no_tail_unpaid * inflation
print("Unpaid after tail and inflation (£000):", joint_unpaid)
print("Inflation-only unpaid (£000):", inflation_only_unpaid)
print("Joint ultimate and inflation increase (£000):",
      paid + joint_unpaid, joint_unpaid - tail_unpaid)
assert isclose(combined_factor, 1.375) and isclose(tail_difference, 11.25)

assert all(abs(a - b) < 1e-10 for a, b in zip(ultimate_tail, (112.5, 123.75, 135)))
assert all(
    abs(a - b) < 1e-10 for a, b in zip((x - paid for x in ultimate_tail), (82.5, 93.75, 105))
)
# Verify combined and inflation-only sensitivities.
assert abs(joint_unpaid - 98.4375) < 1e-10
assert abs(joint_unpaid + paid - 128.4375) < 1e-10
assert abs(inflation_only_unpaid - 86.625) < 1e-10
assert abs(joint_unpaid - tail_unpaid - 4.6875) < 1e-10

```

**R:**

```{.r #experience-tail-r}
# Tail selection is hypothetical; values in £000.
at_last_observed_age <- 90
to_age_24 <- 1.25
before_tail <- at_last_observed_age * to_age_24
no_tail <- 1
selected_tail <- 1.1
tail_factors <- c(no_tail, selected_tail, 1.2)
paid <- 30
ultimate_tail <- before_tail * tail_factors
unpaid_tail <- ultimate_tail - paid
combined_factor <- to_age_24 * selected_tail
tail_difference <- unpaid_tail[3] - unpaid_tail[2]
print(list(combined_factor = combined_factor, tail_difference = tail_difference,
           ultimate_tail = ultimate_tail, unpaid_tail = unpaid_tail))

# Joint conditional tail and inflation, £000; increase unpaid only.
tail_unpaid <- before_tail * selected_tail - paid
no_tail_unpaid <- before_tail * no_tail - paid
inflation <- 1.05
joint_unpaid <- tail_unpaid * inflation
inflation_only_unpaid <- no_tail_unpaid * inflation
print(list(joint_unpaid = joint_unpaid, inflation_only = inflation_only_unpaid))
print(list(joint_ultimate = paid + joint_unpaid,
           inflation_increase = joint_unpaid - tail_unpaid))
stopifnot(abs(combined_factor - 1.375) < 1e-10, abs(tail_difference - 11.25) < 1e-10)

stopifnot(
  all(abs(ultimate_tail - c(112.5, 123.75, 135)) < 1e-10),
  all(abs(ultimate_tail - paid - c(82.5, 93.75, 105)) < 1e-10)
)
# Verify the combined sensitivity.
stopifnot(
  abs(joint_unpaid - 98.4375) < 1e-10,
  abs(joint_unpaid + paid - 128.4375) < 1e-10,
  abs(inflation_only_unpaid - 86.625) < 1e-10,
  abs(joint_unpaid - tail_unpaid - 4.6875) < 1e-10
)
```



The later [compound risk, credibility and layer-pricing case](#compound-risk-credibility-and-layer-pricing) develops these methods beyond the stipulated initial indication.

## Estimating Unpaid Claims

Pricing looks forward from a proposed coverage period. An unpaid-claims estimate instead concerns events already covered before a valuation date, including claims not yet reported or settled. The estimate can inform financial reporting and management, but its measurement basis must be chosen for that purpose. A pricing ultimate, a booked reporting liability and capital are not interchangeable. Accounting requirements can require discounting, risk adjustments or other components absent from the simple undiscounted loss estimates here. This section does not implement IFRS 17 or a jurisdiction's filing rules.

For a particular cohort, **paid** is cumulative claims payment through valuation. A **case estimate** is the current outstanding amount on known claims; **reported incurred** is paid plus case outstanding. The case estimate can change as a claim is investigated. **Ultimate** is the selected estimate of final loss for the cohort. Total incurred but not reported, commonly abbreviated IBNR, is ultimate less reported incurred; in this broad use it includes both claims not yet reported and development on known claims, often called incurred but not enough reported, or IBNER. Terminology varies: ask whether a source uses IBNR narrowly for entirely unreported claims. Unpaid is ultimate less paid, so it includes both case outstanding and total IBNR. Subtracting incurred instead of paid when asked for all unpaid would omit the case amounts.

Our loss-only case at 31 December 2024 has £400,000 paid and £100,000 case outstanding, hence £500,000 reported incurred. An assumed ultimate of £600,000 gives £100,000 total IBNR and £200,000 unpaid. These are estimates for the 2024 accident year, not amounts available for future-year pricing without the adjustments already described. Later reports may change both the observed data and the selection. The US [Actuarial Standard of Practice No. 43, *Property/Casualty Unpaid Claim Estimates*](https://www.actuarialstandardsboard.org/asops/propertycasualty-unpaid-claim-estimates/), distinguishes the purpose and scope of an unpaid estimate; its professional terminology and requirements apply in its jurisdiction, not automatically everywhere.

### A Long-Tail Claim: What Is Known at Each Date

Consider a fictional liability policy covering an occurrence during 2020. A covered exposure happens that year, but injury is not recognised until 2024 and the claim is first reported in 2025. At the end of 2023 the insurer has no individual claim file for it. It may nevertheless need an estimate for events that have occurred but have not yet been reported, based on the relevant portfolio and valuation basis; the future report cannot simply be inserted into the 2023 snapshot. After notification, the claims team sets and revises a case estimate as investigation and legal evidence develop. Payment can occur still later. Whether this particular claim is covered, which occurrence date applies and how much is owed depend on evidence, wording and law; the dates alone do not settle those questions.

Long reporting and settlement delays make recent accident periods immature. A triangle that appears stable before these late notifications can understate ultimate loss when diagnosis, litigation, reporting practice or law changes. Compare development by cohort, investigate reporting lags and case-estimate practices, and test plausible changes against an exposure-based or other independent view. Additional development data can improve a selection but cannot reveal all future legal or social changes. The [NAIC glossary](https://content.naic.org/glossary-insurance-terms?id=37) defines pure incurred-but-not-reported claims; the broader term can be used differently, so specify whether revisions to known claims are included.

### Build and Read a Triangle

A triangle places each accident-year cohort in a row and successive ages at the end of each calendar year in columns. Entries below are cumulative incurred losses in £000; a dash means not observed by 31 December 2024, not a zero loss. Age 12 is the first year-end for the cohort, age 24 the next, and age 36 the following year-end. These are grouped annual ages, not exact elapsed months for every individual claim. The programmes reconstruct each cell from synthetic claim occurrence and report dates, dated payments and successive outstanding case estimates. Each estimate replaces its predecessor. The 2024 row is the pricing case: one compressed record represents 100 identical claims, each contributing the same payment and case history; a separately recorded late claim is withheld at the 2024 valuation because it is not yet reported. Older individual records supply the additional history. This compression is stipulated for teaching; real records and data extraction need reconciliation and validation.

| Accident year | Age 12 | Age 24 | Age 36 |
|---|---:|---:|---:|
| 2022 | 500 | 550 | 600 |
| 2023 | 400 | 440 | — |
| 2024 | 500 | — | — |

![Observed cumulative incurred losses by age in thousands of pounds: 2022 rises from 500 to 550 to 600; 2023 rises from 400 to 440; 2024 has only 500 at age 12.](figures/incurred_development.png){width=100%}

The plot makes the unequal maturity visible: only the 2022 line reaches age 36. A missing point means unobserved, not a zero or an estimated ultimate. The table above provides the same values for calculating the factors.

For the 12-to-24 link, use only rows observed at both ages: divide the sum at 24 by the sum at 12, giving 990/900 = 1.10. For the 24-to-36 link only the 2022 row is available: 600/550 = 12/11. Their product is 1.20. Multiplying 2024's £500,000 incurred by that cumulative factor gives the £600,000 ultimate used above. This is a volume-weighted selection from very little data, not a statistical validation. The arithmetic assumes comparable coverage, claim definitions, case adequacy and development across cohorts. A zero denominator must not be used; missing cells cannot be filled with zero to manufacture a link.

The corresponding cumulative **paid** triangle, reconstructed from the same dated payment records, is in £000. The difference between paid and incurred in an observed cell is its current case outstanding; it is not the whole unpaid estimate. The 2022 cohort reaches £600,000 paid at age 36 with no outstanding case estimate in this fixture, while 2023 at age 24 has £400,000 paid and £40,000 case outstanding. A dash again means the cell is not yet observed, not that no payments will occur.

| Accident year | Age 12 | Age 24 | Age 36 |
|---|---:|---:|---:|
| 2022 | 400 | 500 | 600 |
| 2023 | 300 | 400 | — |
| 2024 | 400 | — | — |

The selected tail beyond age 36 is 1.00: we assume no further development for this demonstration, not that the oldest cohort has truly finished. Longer-tailed business needs evidence for development beyond observed ages, an explicit tail assumption and sensitivity to it. Negative development or recoveries can also occur; the simplified non-negative fixture does not establish a general rule that incurred losses always increase. Paid and incurred triangles provide different views of settlement and case estimation. Compare both, claim counts and individual large losses rather than relying on a single incurred triangle.

<a id="compare-a-prior-based-alternative"></a>

Bornhuetter–Ferguson combines observed incurred loss with an expected amount for the portion not yet emerged. Suppose the prior expectation is £650,000, stipulated independently as 1,000 policy-years at £650 per policy-year on the same gross loss basis. The selected 1.20 cumulative factor implies an emerged proportion of 1/1.20, or five-sixths. Multiplying the prior by the remaining one-sixth and adding the £500,000 observed incurred yields approximately £608,333 ultimate and £208,333 unpaid after subtracting £400,000 paid. This does not add the entire prior to the observed loss. The CAS text [*Estimating Unpaid Claims*, chapter 9](https://www.casact.org/sites/default/files/database/studynotes_friedland_estimating.pdf) explains the reported and paid versions.

The comparison is informative because the methods respond differently to a surprising early observation. The development method scales observed incurred; the prior-based method adds the prior's expected unreported portion. Neither is automatically conservative or correct. A prior derived from the same immature data may not provide independent information, and an outdated premium, exposure mix or cost level can make it misleading. The emerged proportion also comes from the chosen development pattern, so this alternative does not eliminate pattern risk.

### Reserve Movement and a Separate Cohort Comparison

A reserve roll-forward reconciles the opening and closing amounts on a common gross basis. Suppose opening unpaid at 31 December 2023 is £200,000, payments during 2024 are £70,000 and closing unpaid at 31 December 2024 is £160,000. Opening cumulative paid was £100,000, so opening ultimate was £300,000; closing cumulative paid is £170,000 and closing ultimate £330,000. On the opening expectation, £60,000 would be paid and closing unpaid would be £150,000, producing expected emergence of £10,000. The implied incurred emergence is £70,000 + £160,000 − £200,000 = £30,000. If the opening expectation for that movement was £10,000, the £20,000 difference is adverse under this loss convention. It is a prompt to investigate settlement, new information, claim mix and data, not proof of any one cause. The closing estimate is selected at the later date and remains uncertain.

A **separate** cohort at one valuation has 120 expected claims at £1,800 average ultimate severity, giving £216,000 ultimate by frequency and severity. On the same cohort and basis, £160,000 incurred and a selected 1.25 factor give £200,000 chain-ladder ultimate. With £100,000 paid under either method, unpaid is respectively £116,000 and £100,000. Investigate reporting, severity inflation, exposure and case adequacy before choosing; neither method is automatically correct, and this comparison is not the roll-forward above.

Continue the standalone scripts from the workshop stage; amounts in this code are £000.

**Python:**

```{.python #practical-reserve-python}
# Roll forward the same gross unpaid obligation, in £000.
opening_paid, opening_unpaid = 100, 200
paid, closing_unpaid = 70, 160
expected_paid, expected_closing = 60, 150

opening_ultimate = opening_paid + opening_unpaid
closing_paid = opening_paid + paid
closing_ultimate = closing_paid + closing_unpaid
emergence = closing_ultimate - opening_ultimate
expected_emergence = expected_paid + expected_closing - opening_unpaid
adverse_variance = emergence - expected_emergence
print("Closing cumulative paid (£000):", closing_paid)
print("Opening and closing ultimate (£000):", opening_ultimate, closing_ultimate)
print("Actual and expected emergence, adverse variance (£000):",
      emergence, expected_emergence, adverse_variance)

# Fixed checks for the original roll-forward.
assert opening_ultimate == 300 and closing_ultimate == 330
assert emergence == 30 and expected_emergence == 10 and adverse_variance == 20
# This is a separate matched cohort and valuation, not the roll-forward above.
frequency_severity = 120 * 1.8
chain_ladder = 160 * 1.25
paid_to_date = 100
frequency_unpaid = frequency_severity - paid_to_date
chain_unpaid = chain_ladder - paid_to_date
print("Frequency/severity and chain-ladder ultimate (£000):",
      frequency_severity, chain_ladder)
print("Corresponding unpaid (£000):",
      frequency_unpaid, chain_unpaid)
assert frequency_severity == 216 and chain_ladder == 200
assert frequency_severity - paid_to_date == 116 and chain_ladder - paid_to_date == 100
```

**R:**

```{.r #practical-reserve-r}
# Roll forward the same gross unpaid obligation, in £000.
opening_paid <- 100
opening_unpaid <- 200
paid <- 70
closing_unpaid <- 160
expected_paid <- 60
expected_closing <- 150

opening_ultimate <- opening_paid + opening_unpaid
closing_paid <- opening_paid + paid
closing_ultimate <- closing_paid + closing_unpaid
emergence <- closing_ultimate - opening_ultimate
expected_emergence <- expected_paid + expected_closing - opening_unpaid
adverse_variance <- emergence - expected_emergence
cat("Closing cumulative paid (£000):", closing_paid, "\n")
cat("Opening and closing ultimate (£000):", opening_ultimate, closing_ultimate, "\n")
cat("Actual and expected emergence, adverse variance (£000):",
    emergence, expected_emergence, adverse_variance, "\n")

# Fixed checks for the original roll-forward.
stopifnot(
  opening_ultimate == 300, closing_ultimate == 330,
  emergence == 30, expected_emergence == 10, adverse_variance == 20
)
# This is a separate matched cohort and valuation, not the roll-forward above.
frequency_severity <- 120 * 1.8
chain_ladder <- 160 * 1.25
paid_to_date <- 100
frequency_unpaid <- frequency_severity - paid_to_date
chain_unpaid <- chain_ladder - paid_to_date
cat(
  "Frequency/severity and chain-ladder ultimate (£000):",
  frequency_severity, chain_ladder, "\n"
)
cat(
  "Corresponding unpaid (£000):",
  frequency_unpaid, chain_unpaid, "\n"
)
stopifnot(
  frequency_severity == 216, chain_ladder == 200,
  frequency_severity - paid_to_date == 116, chain_ladder - paid_to_date == 100
)
```

### Diagnose Change and Reassess

Suppose a review finds the 2024 valuation case estimates understated by £50,000, with paid unchanged. The revised 2024 incurred is £550,000. Applying the unchanged 1.20 factor mechanically yields £660,000 ultimate; the prior-based method with the same pattern yields approximately £658,333. A change in claims handling or a stronger case-reserving policy, however, may make the old development pattern unsuitable: this recalculation is a warning, not proof that the revision is valid. Review claim-level changes, report and settlement lags, historical case adequacy, inflation, exposure mix and large losses; reconcile paid and incurred movements against the source system before selecting a method.

As a separate sensitivity, retain the revised incurred and prior but stipulate a 1.10 cumulative factor, implying more loss has emerged. The prior-based ultimate becomes approximately £609,091 and unpaid approximately £209,091. This alternative is not estimated from the tiny triangle and is not a calibrated range or probability interval. It demonstrates how the pattern selection affects the answer while paid remains fixed. Investigate whether a different factor is justified before adopting it; a prior can also be wrong. The two scenarios are conditional examples, not bounds on the true liability.

The broad £100,000 IBNR bridge does not itself reveal its components. As a counterfactual estimate at 31 December 2024, suppose the entire £100,000 is future development on already reported claims (IBNER) and pure IBNR is zero. The allocation assigns £50,000 of development to the catastrophe and £50,000 to ordinary reported claims. The aggregate triangle cannot identify this split. The later C2 claim demonstrates why an initial zero estimate for completely unreported claims can be wrong: its observed later payment and case estimate do not retroactively change what was known at the earlier valuation. Other decompositions could produce the same total IBNR; assess the individual claim evidence and methodology before selecting one. The [CAS discussion of pure IBNR and IBNER](https://www.casact.org/abstract/reserving-two-steps-total-ibnr-pure-ibnr-ibner) notes the distinction; terminology must be stated when comparing sources.

Consider a separate counterfactual reporting slowdown for the same accident-year scale. Suppose 20 of the identical C1 claims, with £80,000 paid and £20,000 case outstanding in the original snapshot, are instead reported and paid after 31 December 2024. At the valuation the observed paid falls from £400,000 to £320,000 and reported incurred from £500,000 to £400,000; all other observed records are unchanged. The later payment and estimate histories for those claims are stipulated rather than observed. The earlier cohorts still produce a 1.20 factor, but they describe the earlier reporting process. Mechanically applying it gives £480,000 ultimate and £160,000 unpaid. Using the £650,000 prior with the same factor gives approximately £508,333 ultimate and £188,333 unpaid. Both amounts are conditional on a pattern that the assumed process change calls into question.

Suppose a separately investigated, hypothetical later reporting pattern suggests that only two-thirds of ultimate has emerged at this age, giving a 1.50 cumulative factor. Applying that explicitly selected pattern to the £400,000 observed incurred yields £600,000 ultimate and £280,000 unpaid; the prior-based alternative yields approximately £616,667 ultimate and £296,667 unpaid. The chain-ladder unpaid rises by £120,000 from the stale-pattern result while paid remains £320,000. The two-thirds assumption is stipulated for this exercise, not estimated or validated by the tiny triangle. A prudent decision-maker would not release the £120,000 difference as surplus on the old pattern: investigate the operational change and maintain a range of conditional estimates while collecting evidence. A genuine correction requires dated claim-level reporting and payment histories, a justified comparable pattern and review of case adequacy; these scenarios are not calibrated bounds.

#### Selecting Development and a Tail in Practice

A development factor is a selection about future emergence, not a property guaranteed by the latest triangle. Start with cumulative values at consistent ages, identify missing cells, and calculate age-to-age ratios only where both observations exist. A volume-weighted selection combines the corresponding later amounts and divides by the earlier amounts; inspect individual cohort ratios as well, because a large cohort can dominate the aggregate. Compare several plausible selections and investigate exceptional claims and changes in reporting or settlement. An observation should not be discarded merely because it makes the answer inconvenient: document its cause and whether it is representative of the obligation being estimated.

The last observed age is not necessarily ultimate. A tail factor extends the selected pattern beyond available development, and its impact is the developed amount before the tail multiplied by the excess of that factor over one. A factor of one assumes no further development; it does not demonstrate that later payments or reopenings cannot occur. Seek older comparable cohorts, claim-level closure and reopening information, industry evidence where appropriate, and changes in contract terms or inflation. A short-tail line and a long-tail liability book may require very different evidence. Apply an alternative tail to the same selected base and carry the difference into ultimate and unpaid amounts. If the tail is applied to an already ultimate estimate, it double counts development.

Apply a tail to the separate paid/incurred diagnostic below. Its current incurred amount is £90,000, its selected age-to-age factor is 1.25 and paid is £30,000. If the remaining selected factor after that age is hypothetically 1.10, the total factor is 1.375, ultimate is £123,750 and unpaid is £93,750. With a 1.20 tail instead, ultimate is £135,000 and unpaid £105,000. These are two conditional selections, not confidence limits or a statistical range: the tail changes unpaid by £11,250 with the same observed claims and initial factor. An incurred tail of 1.00 gives the baseline £112,500 ultimate and £82,500 unpaid; it should be chosen only with evidence that later development is negligible. The [experience programmes](#experience-python) check this arithmetic; the diagnostic has one older cohort and cannot support an empirically validated selection.

Now combine two assumptions rather than changing the tail alone. Suppose the selected 1.10 tail excludes a further 5% cost increase, and that this increase applies only to the unpaid amount, not the £30,000 already paid. Tail-only unpaid is £93,750; multiplying it by 1.05 gives £98,437.50 unpaid and adding paid gives £128,437.50 ultimate. Without the tail, the £82,500 unpaid becomes £86,625 with the same inflation assumption. Relative to the tail-only result, the combined conditional unpaid is £4,687.50 higher. A manager can use the comparison to test whether that difference changes a decision, not to establish a prudent reserve: the factors and their relationship are stipulated. Check payment timing, the inflation already embedded in development and the evidence connecting inflation to the tail; applying inflation twice would overstate the result. The [experience checks](#experience-python) reproduce the arithmetic.

![Unpaid claim estimates in thousands of pounds: no incurred tail 82.5, 1.10 tail 93.75, 1.20 tail 105, and 1.10 tail with 5 percent inflation on unpaid claims 98.4375.](figures/reserve_sensitivity.png){width=100%}

These conditional estimates isolate selections; they are not probability bounds. The orange bar combines the 1.10 tail with inflation applied only to unpaid claims, as calculated above.

In the earlier slowdown scenario, the stale and alternative reporting patterns produce materially different unpaid estimates while the observed paid amount is unchanged. The comparison isolates one assumption; it is not a confidence interval. A fuller uncertainty assessment varies tail, large-claim treatment, inflation and prior expectation separately and, where plausible, together. Joint scenarios matter because a common inflation shock may affect both severity and the remaining development. Avoid treating the most favourable result as a best estimate merely because it releases funds. Document why a selected method and assumptions are reasonable, the evidence that would change them, and the implications for decisions; a stochastic model can supplement this assessment but also needs assumptions and validation.

### When Paid and Incurred Tell Different Stories

A paid triangle and an incurred triangle record different processes. Paid losses emerge as claims are settled; incurred losses also include case estimates on reported claims. Faster settlement can change paid development without changing final claim cost, while a change in case-estimation practice can change incurred development before any extra cash is paid. Compare the same accident cohorts at the same ages, with consistent coverage and gross/net treatment. Missing future cells are unknown, not zero.

Use a separate small diagnostic in £000, not a replacement for the main case. An older cohort has cumulative paid 40 at age 12 months and 80 at age 24; incurred is 80 then 100. The observed paid age-to-age factor is 80/40 = 2; the incurred factor is 100/80 = 1.25. With several cohorts a volume-weighted factor is the sum at the later age divided by the sum at the earlier age, not an unweighted average of ratios. One older cohort cannot establish a dependable pattern.

At 24 months, 100 incurred less 80 paid leaves 20 in case estimates. Suppose it is settled in full with no other changes. Incurred stays at 100, a tail factor of one, while paid rises from 80 to 100, a tail factor of 1.25. Calling both age-24 amounts ultimate would give two different final costs for the same cohort. A paid tail of one would instead require the outstanding 20 to be released in full, reducing incurred to 80. Check settlement and closure records before choosing either pattern.

The current cohort at age 12 has paid 30 and incurred 90, so its reported case outstanding is 60. Project paid to age 24 as 30 × 2 = 60. Applying the paid tail gives ultimate 60 × 1.25 = 75 and unpaid 75 − 30 = 45. That is 15 below the existing case estimate of 60, implying broad IBNR of −15. Negative development is possible, but adopting it without explanation would assume the known claims are materially overstated or recoveries change the basis. With no further incurred development after 24 months, the incurred projection gives 90 × 1.25 = 112.5 ultimate and 82.5 unpaid. The disagreement is a reason to check case adequacy, settlement speed, large claims, recoveries and the older cohort's comparability, not a reason to average the two automatically.

As a separate comparison, stipulate an independently selected prior ultimate of 100 on the same exposure, gross and cost basis. With the incurred factor 1.25, the implied emerged proportion is 1/1.25 = 0.8. Bornhuetter–Ferguson adds the prior's remaining 20%, or 20, to incurred 90, giving ultimate 110 and unpaid 80. The prior is not estimated from this tiny triangle. If investigation suggested a different but still hypothetical incurred factor of 1.20, incurred development would give ultimate 108 and unpaid 78. The earlier 112.5 and this 108 are conditional sensitivities, not statistically calibrated bounds.

To distinguish the competing explanations, compare claim-level report and settlement dates by accident cohort, coverage and size, and examine open and closed claim counts at the same age. If similar claims close sooner and case estimates at comparable stages remain adequate, faster settlement is a plausible contributor to an accelerated paid pattern. If payment timing is stable but initial case estimates have systematically become higher or lower relative to later outcomes, a change in case adequacy is a plausible contributor to the incurred pattern. Large claims, inflation, exposure mix, recoveries and incomplete recent outcomes can produce similar signals. Compare like with like, document the data and test alternative explanations before selecting factors; neither single observation proves a process change.

A responsible selection would retain the conflicting results for discussion, reconcile payment and case movements, check whether a process or mix change explains the difference, and seek comparable cohorts and tail evidence before choosing a basis. For a provisional decision, do not release the difference between the paid and incurred results merely because the paid calculation is lower. The case estimate itself is uncertain, and a negative IBNR is not automatically an error. The CAS text [*Estimating Unpaid Claims Using Basic Techniques*](https://www.casact.org/sites/default/files/database/studynotes_friedland_estimating.pdf), version 3 (2010), discusses alternative methods and data limitations; the US [ASOP 43](https://www.actuarialstandardsboard.org/asops/propertycasualty-unpaid-claim-estimates/) addresses methods, assumptions and changing conditions within its professional scope. Neither validates this illustrative selection or determines a local reporting rule.

### Expenses, Recoveries and Boundaries

The £200,000 unpaid amount above excludes claims handling expenses and is gross of salvage and reinsurance. For a separate, deliberately simplified boundary illustration, suppose £20,000 of future claim expenses and £10,000 salvage recovery remain outstanding and are not already included in the loss figures. Adding expenses gives £220,000 gross; deducting the separate salvage gives £210,000 net of that recovery. This is not net of reinsurance. Allocated expenses attached to claims and unallocated claims-handling expenses may need different data and methods; salvage, subrogation and reinsurance can be uncertain, delayed or disputed. Confirm collectability, timing, counterparty and whether the same item is already in paid or case data before adjusting. Applicable accounting and regulatory conventions determine presentation and measurement.

A further distinction matters before adding a single expense allowance. An external adjuster's invoice attributable to one named claim is an example of an **allocated loss adjustment expense** (ALAE); the shared costs of operating a claims department that cannot be assigned directly to individual claims are an example of **unallocated loss adjustment expense** (ULAE). The classification depends on the organisation's accounting and allocation rules, and the same cost must not appear in both. A [1991 NAIC examination of NCCI](https://content.naic.org/sites/default/files/publication-ncs-zo-executive-summary.pdf#page=187), printed page 84, gives claim-file and shared claims-department examples in its workers-compensation context and notes that definitions and treatment vary. Suppose the separate £20,000 future expense allowance above consists of £8,000 of such claim-specific costs and £12,000 of shared costs. They sum to £20,000; adding them to the £200,000 loss-only unpaid gives £220,000, and deducting the separately collectible £10,000 salvage gives £210,000. They are a breakdown of the earlier allowance, not an additional £20,000. Timing, collectability and the applicable reporting basis still matter. US [ASOP 43](https://www.actuarialstandardsboard.org/asops/propertycasualty-unpaid-claim-estimates/) includes associated claim adjustment expenses in its defined scope unless otherwise stated; its professional scope does not dictate every jurisdiction's accounting.

The standalone examples below reconstruct both observed triangles from the claim histories, check hand targets, compare methods and calculate the expense boundary. Money is in £000. They assert the selected factors and benchmarks to an absolute tolerance of 0.00000001 for non-integral results. Missing triangle cells are absent, and the toy scenarios do not provide stochastic uncertainty or actuarial sign-off. To continue the reserving narrative before the complete listings, go to [reserve prediction error and a bootstrap diagnostic](#reserve-prediction-error-and-a-bootstrap-diagnostic); return here to inspect the code.

Start with claim, payment and case-estimate records in £000. Each snapshot selects information available at its valuation date; the development table collects those snapshots by accident year and age. Follow the selected link factors into ultimate, IBNR and unpaid: for 2024 the example produces £600,000 ultimate and £200,000 unpaid. The Bornhuetter–Ferguson comparison uses a separate prior, not a second observation of the same claims.

For a separate check, raise the case estimate on C2 from 30 to 40 in £000. The December triangle and its factors stay fixed because the report arrives in January. In February the ordinary unpaid amount rises from 84 to 95. The stipulated event ultimate stays at 300, so all 11 of the increase belongs to ordinary claims.

**Stage 1 — Records.** Run stages in order; the complete standalone scripts contain all stages.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<10\baselineskip\newpage\fi
```

**Python:**

```{.python #reserving-python}
"""Dated synthetic claim histories, £000; excluded expenses and recoveries."""
# A valuation uses only reports, payments and estimates available by that date.

from datetime import date
from math import isclose as _isclose

import pandas as pd

def isclose(a, b):
    return _isclose(a, b, rel_tol=0, abs_tol=1e-8)

D = date.fromisoformat
# C1 represents 100 identical, separately reported claims.
# Each input row is one claim type; dates are occurrence and first report.
claims = pd.DataFrame([
    ("A1", 1, "2022-03-01", "2022-03-05"),
    ("A2", 1, "2022-05-01", "2022-05-05"),
    ("B1", 1, "2023-03-01", "2023-03-05"),
    ("B2", 1, "2023-05-01", "2023-05-05"),
    ("C1", 100, "2024-03-01", "2024-03-05"),
    ("C2", 1, "2024-12-20", "2025-01-10"),
], columns=["id", "n", "occurrence", "report"])
claims["occurrence"] = pd.to_datetime(claims["occurrence"])
claims["report"] = pd.to_datetime(claims["report"])

# Incremental payments per claim; amounts are £000.
payments = pd.DataFrame([
    ("A1", "2022-06-01", 300), ("A1", "2023-06-01", 80),
    ("A1", "2024-06-01", 80), ("A2", "2022-06-01", 100),
    ("A2", "2023-06-01", 20), ("A2", "2024-06-01", 20),
    ("B1", "2023-06-01", 200), ("B1", "2024-06-01", 80),
    ("B2", "2023-06-01", 100), ("B2", "2024-06-01", 20),
    ("C1", "2024-06-01", 4), ("C2", "2025-02-01", 10),
], columns=["id", "date", "amount"])
payments["date"] = pd.to_datetime(payments["date"])

# Each case estimate replaces the previous estimate; values are not incremental.
estimates = pd.DataFrame([
    ("A1", "2022-12-01", 80), ("A1", "2023-12-01", 40),
    ("A1", "2024-12-01", 0), ("A2", "2022-12-01", 20),
    ("A2", "2023-12-01", 10), ("A2", "2024-12-01", 0),
    ("B1", "2023-12-01", 80), ("B1", "2024-12-01", 30),
    ("B2", "2023-12-01", 20), ("B2", "2024-12-01", 10),
    ("C1", "2024-12-01", 1), ("C2", "2025-01-10", 30),
], columns=["id", "date", "amount"])
estimates["date"] = pd.to_datetime(estimates["date"])

assert claims["id"].is_unique and (claims["n"] > 0).all()
assert (claims["occurrence"] <= claims["report"]).all()

def validate_history(history):
    if not history["id"].isin(claims["id"]).all():
        raise ValueError('history references an unknown claim')
    checked = history.merge(claims[["id", "report"]], on="id", validate="many_to_one")
    assert not history.duplicated(["id", "date"]).any()
    assert (checked["amount"] >= 0).all() and (checked["date"] >= checked["report"]).all()

for history in (payments, estimates):
    validate_history(history)

def claim_rows(year, valuation):
    valuation = pd.Timestamp(valuation)
    # Select only claims occurring in this year and reported by the valuation date.
    selected = claims.loc[(claims["occurrence"].dt.year == year) &
                          (claims["report"] <= valuation)]

    # Sum payments recorded by the valuation date for each claim.
    paid = (payments.loc[payments["date"] <= valuation].groupby("id")["amount"]
            .sum().rename("paid"))

    # Retain the latest case estimate available at that same date.
    latest = (estimates.loc[estimates["date"] <= valuation].sort_values("date")
              .drop_duplicates("id", keep="last").set_index("id")["amount"]
              .rename("case"))

    # Combine the amounts with reported claims before applying claim counts.
    joined = selected.join(paid, on="id").join(latest, on="id")
    if joined["case"].isna().any():
        raise ValueError('missing case estimate at valuation')
    joined["paid"] = joined["paid"].fillna(0)
    return joined

def snapshot(year, valuation):
    joined = claim_rows(year, valuation)
    return {"count": joined["n"].sum(),
            "paid": (joined["n"] * joined["paid"]).sum(),
            "case": (joined["n"] * joined["case"]).sum()}

```

**R:**

```{.r #reserving-r}
# Dated synthetic claim histories, £000; excluded expenses and recoveries.

# A valuation uses only reports, payments and estimates available by that date.

library(dplyr)
library(tibble)
library(tidyr)
# One row per claim type; C1 represents 100 identical reported claims.
claims <- tribble(
  ~id, ~n, ~occurrence, ~report,
  "A1", 1, "2022-03-01", "2022-03-05",
  "A2", 1, "2022-05-01", "2022-05-05",
  "B1", 1, "2023-03-01", "2023-03-05",
  "B2", 1, "2023-05-01", "2023-05-05",
  "C1", 100, "2024-03-01", "2024-03-05",
  "C2", 1, "2024-12-20", "2025-01-10"
) |>
  mutate(across(c(occurrence, report), as.Date))

# Payment histories are incremental amounts per claim in £000.
payments <- tribble(
  ~id, ~date, ~amount,
  "A1", "2022-06-01", 300,
  "A1", "2023-06-01", 80,
  "A1", "2024-06-01", 80,
  "A2", "2022-06-01", 100,
  "A2", "2023-06-01", 20,
  "A2", "2024-06-01", 20,
  "B1", "2023-06-01", 200,
  "B1", "2024-06-01", 80,
  "B2", "2023-06-01", 100,
  "B2", "2024-06-01", 20,
  "C1", "2024-06-01", 4,
  "C2", "2025-02-01", 10
) |>
  mutate(date = as.Date(date))

# Each case estimate replaces the previous estimate; it is not incremental.
estimates <- tribble(
  ~id, ~date, ~amount,
  "A1", "2022-12-01", 80,
  "A1", "2023-12-01", 40,
  "A1", "2024-12-01", 0,
  "A2", "2022-12-01", 20,
  "A2", "2023-12-01", 10,
  "A2", "2024-12-01", 0,
  "B1", "2023-12-01", 80,
  "B1", "2024-12-01", 30,
  "B2", "2023-12-01", 20,
  "B2", "2024-12-01", 10,
  "C1", "2024-12-01", 1,
  "C2", "2025-01-10", 30
) |>
  mutate(date = as.Date(date))

stopifnot(!anyDuplicated(claims$id), all(claims$n > 0),
          all(claims$occurrence <= claims$report))
for (history in list(payments, estimates)) {
  stopifnot(
    !anyDuplicated(history[c("id", "date")]), all(history$amount >= 0),
    all(history$id %in% claims$id),
    all(history$date >= claims$report[match(history$id, claims$id)])
  )
}
claim_rows <- function(year, valuation) {
  # Select only claims occurring in this year and reported by the valuation
  # date.
  selected <- claims |>
    filter(as.integer(format(occurrence, "%Y")) == year, report <= valuation)
  # Accumulate payments made by the valuation, regardless of later payments.
  paid_by_claim <- payments |>
    filter(date <= valuation) |>
    group_by(id) |>
    summarise(paid_amount = sum(amount), .groups = "drop")

  # Select the most recent case estimate available at that valuation.
  latest_case <- estimates |>
    filter(date <= valuation) |>
    group_by(id) |>
    slice_max(date, n = 1, with_ties = FALSE) |>
    ungroup() |>
    select(id, case_amount = amount)

  # Join paid and case amounts to reported claims before applying claim counts.
  joined <- selected |>
    left_join(paid_by_claim, by = "id") |>
    left_join(latest_case, by = "id")
  if (any(is.na(joined$case_amount))) stop("missing case estimate at valuation")

  joined |> mutate(paid_amount = coalesce(paid_amount, 0))
}

snapshot <- function(year, valuation) {
  joined <- claim_rows(year, valuation)
  c(
    count = sum(joined$n), paid = sum(joined$n * joined$paid_amount),
    case = sum(joined$n * joined$case_amount)
  )
}
```

**Stage 2 — Triangle.** Continue from the preceding stage; inputs and imports carry forward.

**Python:**

```{.python #reserving-triangle-python}
cells = []
for year in (2022, 2023, 2024):
    for calendar in range(year, 2025):
        totals = snapshot(year, D(f'{calendar}-12-31'))
        cells.append({"year": year, "age": calendar - year + 1,
                      "paid": totals['paid'],
                      "incurred": totals['paid'] + totals['case']})
development = pd.DataFrame(cells).set_index(["year", "age"])

print("Observed development cells (£000):")
print(development)

def link(numerator, denominator):
    if denominator <= 0:
        raise ValueError('development denominator must be positive')
    return numerator / denominator

matched = development["incurred"].unstack("age").dropna(subset=[1, 2])
f12 = link(matched[2].sum(), matched[1].sum())
f23 = link(development.loc[(2022, 3), "incurred"], development.loc[(2022, 2), "incurred"])
cdf = f12 * f23  # tail after age 36 is stipulated to be 1
print("Selected factors:", f12, f23)
print("Cumulative factor:", cdf)

# Unpaid includes both case reserves and IBNR; it is not ultimate.
paid, incurred = development.loc[(2024, 1), ["paid", "incurred"]]
ultimate = incurred * cdf
ibnr = ultimate - incurred
unpaid = ultimate - paid

print('Chain-ladder ultimate, IBNR and unpaid (£000):', ultimate, ibnr, unpaid)

# Expand reported records before assigning the first 50 C1 claims to one event.
def allocation(day, factor):
    rows = claim_rows(2024, day)
    details = rows.loc[rows.index.repeat(rows.n)].copy()
    details["serial"] = details.groupby("id").cumcount() + 1
    event = (details.id == "C1") & (details.serial <= 50)
    details["group"] = event.map({True: "event", False: "ordinary"})
    amounts = details.groupby("group")[["paid", "case"]].sum()

    # Hold the selected event ultimate fixed and allocate the residual.
    total = (amounts.paid + amounts.case).sum() * factor
    amounts.loc["event", "ultimate"] = event_ultimate
    amounts.loc["ordinary", "ultimate"] = total - event_ultimate
    amounts["unpaid"] = amounts.ultimate - amounts.paid
    amounts["development"] = amounts.unpaid - amounts.case
    assert (amounts.unpaid >= 0).all()
    print(day, "gross allocation (£000):")
    print(amounts)
    return amounts

event_ultimate = 300
december = allocation("2024-12-31", cdf)
february = allocation("2025-02-01", 1.10)
development_drop = (december.loc["ordinary", "development"]
                    - february.loc["ordinary", "development"])
print("Reduction in ordinary development (£000):", development_drop)
print("December and February totals (£000):")
print(pd.DataFrame({"December": december.sum(), "February": february.sum()}).T)

```

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<8\baselineskip\newpage\fi
```

**R:**

```{.r #reserving-triangle-r}
records <- crossing(year = 2022:2024, calendar = 2022:2024) |>
  filter(calendar >= year) |>
  rowwise() |>
  mutate(
    age = calendar - year + 1,
    values = list(snapshot(year, as.Date(sprintf("%d-12-31", calendar)))),
    paid = unname(values["paid"]),
    incurred = unname(values["paid"] + values["case"])
  ) |>
  ungroup() |>
  select(year, age, paid, incurred)

print("Observed development cells (£000):")
print(records)

cell <- function(year, age, field, data = records) {
  values <- data |>
    filter(.data$year == .env$year, .data$age == .env$age) |>
    pull(all_of(field))
  if (length(values) != 1) stop("missing or duplicate cell")

  values
}
link <- function(numerator, denominator) {
  if (denominator <= 0) stop("development denominator must be positive")
  numerator / denominator
}
f12 <- link(
  cell(2022, 2, "incurred") + cell(2023, 2, "incurred"),
  cell(2022, 1, "incurred") + cell(2023, 1, "incurred")
)
f23 <- link(cell(2022, 3, "incurred"), cell(2022, 2, "incurred"))
cdf <- f12 * f23 # tail after age 36 is stipulated to be 1

print(list(age_1_to_2 = f12, age_2_to_3 = f23, cumulative = cdf))

# Unpaid includes both case reserves and IBNR; it is not ultimate.
paid <- cell(2024, 1, "paid")
incurred <- cell(2024, 1, "incurred")
ultimate <- incurred * cdf
ibnr <- ultimate - incurred
unpaid <- ultimate - paid

print(list(ultimate = ultimate, ibnr = ibnr, unpaid = unpaid))

# Expand reported records before assigning the first 50 C1 claims to one event.
allocation <- function(day, factor) {
  amounts <- claim_rows(2024, as.Date(day)) |>
    uncount(n, .id = "serial") |>
    mutate(group = if_else(id == "C1" & serial <= 50, "event", "ordinary")) |>
    summarise(paid = sum(paid_amount), case = sum(case_amount), .by = group)

  # Hold the selected event ultimate fixed and allocate the residual.
  total <- sum(amounts$paid + amounts$case) * factor
  split <- amounts |>
    mutate(
      ultimate = if_else(group == "event", event_ultimate,
                         total - event_ultimate),
      unpaid = ultimate - paid, development = unpaid - case
    )
  stopifnot(all(split$unpaid >= 0))
  cat(day, "gross allocation (£000):\n")
  print(split)
  split
}

event_ultimate <- 300
december <- allocation("2024-12-31", cdf)
february <- allocation("2025-02-01", 1.10)
development_drop <- december$development[december$group == "ordinary"] -
  february$development[february$group == "ordinary"]
cat("Reduction in ordinary development (£000):", development_drop, "\n")
print(bind_rows(December = december, February = february, .id = "date") |>
        summarise(across(where(is.numeric), sum), .by = date))

```

**Stage 3 — Diagnostics.** Continue from the preceding stage; inputs and imports carry forward.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<8\baselineskip\newpage\fi
```

**Python:**

```{.python #reserving-diagnostics-python}
# Prior: 1,000 policy-years at 0.65 (£000) per policy-year.
prior = 1000 * .65
emerged = 1 / cdf
bf = incurred + prior * (1 - emerged)
print("Prior (£000), emerged proportion and remaining prior (£000):",
      prior, emerged, prior * (1 - emerged))

# Revised case adequacy: £50k higher incurred, paid unchanged.
changed = incurred + 50
chain_changed = changed * cdf
bf_changed = changed + prior * (1 - 1 / cdf)
# Selected alternative pattern is a sensitivity, not a measured correction.
alternative_cdf = 1.1
bf_alternative = changed + prior * (1 - 1 / alternative_cdf)

# Separate outstanding expenses and salvage, not included in loss estimate.
claim_specific, shared = 8, 12
expense = claim_specific + shared
salvage = 10
print("Claim-specific, shared and total expenses (£000):", claim_specific, shared, expense)
gross_with_expense = unpaid + expense
net_after_salvage = gross_with_expense - salvage

print("Revised paid, case and incurred (£000):", paid, changed - paid, changed)
print("Alternative BF unpaid (£000):", bf_alternative - paid)
print("BF ultimate and unpaid (£000):", bf, bf - paid)
print("Revised chain/BF and alternative BF ultimate (£000):",
      chain_changed, bf_changed, bf_alternative)
print("Gross with expenses, net of salvage (£000):",
      gross_with_expense, net_after_salvage)

# Fixed checks for the original records and the lookup guards.
assert isclose(development_drop, 46)
try:
    link(1, 0)
except ValueError:
    pass
else:
    raise AssertionError('zero development denominator accepted')
assert isclose(f12, 1.1) and isclose(f23, 12 / 11) and isclose(cdf, 1.2)
assert isclose(ultimate, 600) and isclose(ibnr, 100) and isclose(unpaid, 200)
assert isclose(unpaid, (incurred - paid) + ibnr)
assert development["paid"].tolist() == [400, 500, 600, 300, 400, 400]
assert development["incurred"].tolist() == [500, 550, 600, 400, 440, 500]
assert snapshot(2024, D('2024-12-31')) == {'count': 100, 'paid': 400, 'case': 100}
assert snapshot(2024, D('2025-02-01')) == {'count': 101, 'paid': 410, 'case': 130}
assert (2024, 2) not in development.index  # unobserved, not zero
unknown_claim = payments.iloc[[0]].copy()
unknown_claim.loc[:, "id"] = "unknown"
try:
    validate_history(unknown_claim)
except ValueError:
    pass
else:
    raise AssertionError('history with unknown claim accepted')
for split in (december, february):
    assert split.loc["event", ["paid", "case"]].tolist() == [200, 50]
    assert split.loc["event", "unpaid"] == 100
assert isclose(december.unpaid.sum(), unpaid)
assert isclose(february.loc["ordinary", "unpaid"], 84)
assert isclose(february.loc["ordinary", "development"], 4)
assert isclose(february.unpaid.sum(), 184)
# Fixed checks for the original assumptions.
assert isclose(emerged, 5/6) and changed == 550 and expense == 20
assert isclose(bf, 1825 / 3) and isclose(bf - paid, 625 / 3)
assert isclose(chain_changed, 660) and isclose(bf_changed, 1975 / 3)
assert isclose(bf_alternative, 6700 / 11) and isclose(bf_alternative - paid, 2300 / 11)
assert gross_with_expense == 220 and net_after_salvage == 210
```

**R:**

```{.r #reserving-diagnostics-r}
# Prior: 1,000 policy-years at 0.65 (£000) per policy-year.
prior <- 1000 * .65
emerged <- 1 / cdf
bf <- incurred + prior * (1 - emerged)
print(list(prior = prior, emerged = emerged, remaining_prior = prior * (1 - emerged)))

# Revised case adequacy: £50k higher incurred, paid unchanged.
changed <- incurred + 50
chain_changed <- changed * cdf
bf_changed <- changed + prior * (1 - 1 / cdf)
alternative_cdf <- 1.1 # sensitivity, not a measured correction
bf_alternative <- changed + prior * (1 - 1 / alternative_cdf)

# Separate outstanding expenses and salvage, not included in loss estimate.
claim_specific <- 8
shared <- 12
expense <- claim_specific + shared
print(list(claim_specific = claim_specific, shared = shared, expense = expense))
salvage <- 10
gross_with_expense <- unpaid + expense
net_after_salvage <- gross_with_expense - salvage

print(list(
  bf_ultimate = bf, bf_unpaid = bf - paid,
  revised_paid = paid, revised_case = changed - paid, revised_incurred = changed,
  alternative_bf_unpaid = bf_alternative - paid,
  revised_chain = chain_changed, revised_bf = bf_changed,
  alternative_bf = bf_alternative, gross_with_expense = gross_with_expense,
  net_after_salvage = net_after_salvage
))

# Fixed checks for the original observations.
stopifnot(abs(development_drop - 46) < 1e-8)
stopifnot(
  all(records$paid == c(400, 500, 600, 300, 400, 400)),
  all(records$incurred == c(500, 550, 600, 400, 440, 500)),
  all(snapshot(2024, as.Date("2024-12-31")) == c(100, 400, 100)),
  all(snapshot(2024, as.Date("2025-02-01")) == c(101, 410, 130)),
  nrow(records[records$year == 2024 & records$age == 2, ]) == 0
)
# Check the lookup and factor guards after displaying the selected factors.

stopifnot(
  is.numeric(cell(2022, 1, "incurred")),
  inherits(try(cell(2024, 2, "incurred"), silent = TRUE), "try-error")
)
duplicate_cell <- filter(records, year == 2022, age == 1)
duplicated_records <- bind_rows(records, duplicate_cell)

duplicate_result <- try(
  cell(2022, 1, "incurred", duplicated_records), silent = TRUE
)
stopifnot(inherits(duplicate_result, "try-error"))

stopifnot(inherits(try(link(1, 0), silent = TRUE), "try-error"))

stopifnot(abs(f12 - 1.1) < 1e-10, abs(f23 - 12 / 11) < 1e-10,
          abs(cdf - 1.2) < 1e-10)

stopifnot(
  abs(ultimate - 600) < 1e-8, abs(ibnr - 100) < 1e-8,
  abs(unpaid - 200) < 1e-8, abs(unpaid - (incurred - paid + ibnr)) < 1e-8
)
events <- bind_rows(december, february) |> filter(group == "event")
ordinary <- february |> filter(group == "ordinary")
stopifnot(
  nrow(events) == 2, all(events$paid == 200), all(events$case == 50),
  all(events$unpaid == 100), abs(sum(december$unpaid) - unpaid) < 1e-8,
  nrow(ordinary) == 1, abs(ordinary$unpaid - 84) < 1e-8,
  abs(ordinary$development - 4) < 1e-8, abs(sum(february$unpaid) - 184) < 1e-8
)
# Fixed checks for the original assumptions.
stopifnot(abs(emerged - 5/6) < 1e-8, changed == 550, expense == 20)
stopifnot(abs(bf - 1825 / 3) < 1e-8, abs(bf - paid - 625 / 3) < 1e-8)
stopifnot(
  abs(chain_changed - 660) < 1e-8, abs(bf_changed - 1975 / 3) < 1e-8,
  abs(bf_alternative - 6700 / 11) < 1e-8,
  abs(bf_alternative - paid - 2300 / 11) < 1e-8
)
stopifnot(gross_with_expense == 220, net_after_salvage == 210)
```



### Reporting Delay and Reserve Diagnostics {#executable-checks-for-pricing-and-reserving}

The following stage compares stipulated IBNR components and recalculates reserves after a reporting delay. It follows the earlier aggregate and exposure stages in the complete standalone scripts, and uses the same imports. The illustrative factor and IBNR split remain assumptions; these cases are not a single forecast.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<10\baselineskip\newpage\fi
```

**Python:**

```{.python #legacy-reserve-python}
# 2024 total broad IBNR: stipulated components, not inferred from triangle.
pure_ibnr, ibner = 0, 100000

print("Pure IBNR, IBNER and broad IBNR (£):", pure_ibnr, ibner, pure_ibnr + ibner)

assert pure_ibnr + ibner == 100000
# Counterfactual delay removes 20 identical C1 claims from the snapshot.
valuation = D('2024-12-31')
# (claim count, report date, payment date); £4,000 paid and £1,000 case each.
original = pd.DataFrame({'count': [100], 'report': [D('2024-03-05')],
                         'payment': [D('2024-06-01')]})
moved = 20
delayed = pd.DataFrame({'count': [original['count'].sum() - moved, moved],
                        'report': [D('2024-03-05'), D('2025-01-10')],
                        'payment': [D('2024-06-01'), D('2025-02-01')]})

def dated_snapshot(claims):
    reported = claims.loc[claims['report'] <= valuation]
    paid = (reported.loc[reported['payment'] <= valuation, 'count'] * 4000).sum()
    return {'paid': paid, 'incurred': paid + reported['count'].sum() * 1000}

original_totals = dated_snapshot(original)
snapshot = dated_snapshot(delayed)
moved_paid = original_totals["paid"] - snapshot["paid"]
moved_case = original_totals["incurred"] - snapshot["incurred"] - moved_paid
print("Displaced paid and case (£):", moved_paid, moved_case)
print('Original and delayed snapshots (£):',
      original_totals, snapshot)

paid, incurred = snapshot['paid'], snapshot['incurred']
prior = 650000
old_cdf, revised_cdf = 1.2, 1.5
old_chain = incurred * old_cdf
old_bf = incurred + prior * (1 - 1 / old_cdf)
new_chain = incurred * revised_cdf
new_bf = incurred + prior * (1 - 1 / revised_cdf)

increase = new_chain - old_chain
print("Old/new chain and BF ultimate (£):", old_chain, old_bf, new_chain, new_bf)
print("Increase in chain-ladder unpaid (£):", increase)
print('Old/new chain and BF unpaid (£):',
      old_chain - paid, old_bf - paid, new_chain - paid, new_bf - paid)

# Fixed checks on the original displacement and reserve results.
assert moved_paid == 80000 and moved_case == 20000
assert dated_snapshot(original) == {'paid': 400000, 'incurred': 500000}
assert dated_snapshot(delayed) == {'paid': 320000, 'incurred': 400000}
assert isclose(old_chain - paid, 160000)
assert isclose(old_bf - paid, 565000 / 3)
assert isclose(new_chain - paid, 280000)
assert isclose(new_bf - paid, 890000 / 3)
assert isclose(increase, 120000)
```

**R:**

```{.r #legacy-reserve-r}
# 2024 total broad IBNR: stipulated components, not inferred from triangle.
pure_ibnr <- 0
ibner <- 100000

print(list(pure_ibnr = pure_ibnr, ibner = ibner, broad_ibnr = pure_ibnr + ibner))

stopifnot(pure_ibnr + ibner == 100000)

# Counterfactual delay removes 20 identical C1 claims from the snapshot.
valuation <- as.Date("2024-12-31")

# (claim count, report date, payment date); £4,000 paid and £1,000 case each.
original <- tibble(
  n = 100, report = as.Date("2024-03-05"),
  payment = as.Date("2024-06-01")
)
moved <- 20
delayed <- tibble(
  n = c(original$n - moved, moved), report = as.Date(c("2024-03-05", "2025-01-10")),
  payment = as.Date(c("2024-06-01", "2025-02-01"))
)
dated_snapshot <- function(rows) {
  rows |>
    filter(report <= valuation) |>
    summarise(
      paid = sum(n * 4000 * (payment <= valuation)),
      incurred = paid + sum(n) * 1000
    )
}

original_totals <- dated_snapshot(original)
delayed_totals <- dated_snapshot(delayed)
moved_paid <- original_totals$paid - delayed_totals$paid
moved_case <- original_totals$incurred - delayed_totals$incurred - moved_paid
print(list(original = original_totals, delayed = delayed_totals,
           moved_paid = moved_paid, moved_case = moved_case))
paid <- delayed_totals$paid
incurred <- delayed_totals$incurred
prior <- 650000
old_cdf <- 1.2
revised_cdf <- 1.5
old_chain <- incurred * old_cdf
old_bf <- incurred + prior * (1 - 1 / old_cdf)
new_chain <- incurred * revised_cdf
new_bf <- incurred + prior * (1 - 1 / revised_cdf)

increase <- new_chain - old_chain
print(list(old_chain = old_chain, old_bf = old_bf,
           new_chain = new_chain, new_bf = new_bf, increase = increase))
print(list(
  old_chain_unpaid = old_chain - paid, old_bf_unpaid = old_bf - paid,
  new_chain_unpaid = new_chain - paid, new_bf_unpaid = new_bf - paid
))

# Fixed checks on the original displacement and reserve results.
stopifnot(moved_paid == 80000, moved_case == 20000)
stopifnot(
  all(unlist(dated_snapshot(original), use.names = FALSE) == c(400000, 500000)),
  all(unlist(dated_snapshot(delayed), use.names = FALSE) == c(320000, 400000))
)
stopifnot(
  abs(old_chain - paid - 160000) < 1e-8, abs(old_bf - paid - 565000 / 3) < 1e-8,
  abs(new_chain - paid - 280000) < 1e-8, abs(new_bf - paid - 890000 / 3) < 1e-8,
  abs(increase - 120000) < 1e-8
)
```

### Reserve Prediction Error and a Bootstrap Diagnostic

This section extends the deterministic reserving route above. The later guarded bootstrap uses a separate triangle; continue through its assumptions before interpreting either reserve-uncertainty example.

The deterministic chain-ladder estimate answers what the selected development pattern projects. It does not by itself quantify prediction error. To make that distinction concrete, extend the loss history to the following separate synthetic cumulative paid-loss triangle in thousands of pounds. Blank cells are unobserved, not zero.

| Accident year | 12 months | 24 months | 36 months | 48 months |
|---|---:|---:|---:|---:|
| 2020 | 100 | 150 | 180 | 198 |
| 2021 | 120 | 168 | 193.2 | — |
| 2022 | 80 | 120 | — | — |
| 2023 | 110 | — | — | — |

Volume-weighted factors are (150 + 168 + 120)/(100 + 120 + 80) = 1.46, (180 + 193.2)/(150 + 168) ≈ 1.17358, and 198/180 = 1.10. Applying them to the latest observation in each row gives projected ultimates 198, 212.52, 154.913 and 207.326, totalling 772.759. Latest observations total 621.2, so projected unpaid is 151.559. The example uses these four rows only; it is not the earlier C2 triangle or additional real evidence about that portfolio. The later diagonal keeps this fixed four-cohort run-off and excludes any new 2024 origin; it is not the whole insurer reserve. Because the triangle is cumulative paid loss, the difference between projected ultimate and latest paid is an unpaid estimate; using cumulative incurred instead would require a separate paid amount to calculate unpaid.

Now suppose one further year of paid development is observed: the 2021 cohort reaches 220 at 48 months, 2022 reaches 144 at 36 months, and 2023 reaches 165 at 24 months. Refit the factors using all available pairs: 603/410 ≈ 1.47073, 517.2/438 ≈ 1.18082, and 418/373.2 ≈ 1.12004. Updated projected ultimates are 198, 220, 161.286 and 218.224, or 797.510 in total. The latest cumulative paid total is now 727, leaving 70.510 unpaid. The ultimate increases by approximately 24.752 from the prior 772.759, while unpaid falls from 151.559 because an additional 105.8 of payments have emerged. It would be wrong to treat the fall in unpaid alone as evidence that the earlier estimate was excessive: the valuation date and paid-to-date amount also changed. Investigate the drivers of the new diagonal and compare the selected pattern against other evidence before adopting the new projection.

To test the calculation, change only the new 2023 observation from 165 to 166. The first link rises to 604/410, but 2023 has already reached 24 months. Its remaining factor is the product of the unchanged 24–36 and 36–48 links, about 1.32257. The 2023 ultimate rises by that amount and unpaid rises by about 0.32257 because one more unit has already been paid. The other three projections stay fixed. Read the revised totals of about 798.833 ultimate and 70.833 unpaid before the checks against the original fixture.

Mack's model supplements these factors with conditional moment assumptions. It assumes independent origin years and a common expected development factor at each age, with conditional variance governed by the preceding cumulative amount and an age-specific variance parameter under the stated weighting. Subject to those assumptions, its prediction-error calculation includes process and parameter components. For the original triangle, before the extra diagonal, both programmes report aggregate Mack prediction standard error approximately 20.956. It is a standard error around a prediction, not a distribution-free 95% interval: a quantile needs further distributional assumptions. It also excludes uncertainty about model choice, inflation changes and any unmodelled tail. [Mack's original paper](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/E8D207F9A4DCE30300A76780FE510437/S0515036100011764a.pdf/distributionfree_calculation_of_the_standard_error_of_chain_ladder_reserve_estimates.pdf) develops the assumptions and calculation.

To see where the uncertainty enters, predict just one step for 2023 using the original triangle. The three complete 12–24 month links are 1.50, 1.40, and 1.50 on starting volumes 100, 120, and 80. Their volume-weighted factor is 1.46, so the forecast for cumulative paid at 24 months is 110 × 1.46 = 160.6. Under this version of Mack's model the variance of the next cumulative amount is the current amount times an age-specific scale, denoted by σ². Dividing by the square of the current amount gives the variance of the link ratio. Larger starting volumes therefore give more precise ratios under the model.

Estimate the scale by weighting each squared ratio deviation by its starting volume. Divide by two because we used three links to fit one common factor. This gives (100 × 0.04² + 120 × 0.06² + 80 × 0.04²)/2 = 0.36. Two sources of prediction error now have different effects.

- **Process variation** remains even if we know the true factor. The next payment experience can depart from its conditional mean. For starting volume 110, the estimated variance is 110 × 0.36 = 39.60.
- **Parameter uncertainty** arises because another set of older cohorts would give a different fitted factor. The older starting volumes sum to 300. Their independent next amounts have combined variance estimated as 300 × 0.36. Dividing their total by 300 to estimate the factor divides this variance by 300 squared, giving 0.36/300. Multiplying the fitted factor by 110 then contributes 110² × 0.36/300 = 14.52 to prediction variance.

For this single step the new origin is independent of the older ones. Add the variances in squared thousands of pounds, then take the square root of 54.12 to obtain a prediction standard error of about £7,357. Doubling the historical volume at the same scale halves the parameter contribution but leaves the process contribution unchanged. For the entire reserve, later development propagates uncertainty and several origins share fitted factors. Their estimation errors can move together. Adding separate origin variances without those covariance terms would miss part of the aggregate uncertainty.

The last development factor here has only one observed link. There is no sample of multiple final-age residuals from which to estimate its variance directly. The examples use the packages' Mack final-age variance extrapolation convention (`est.sigma = "Mack"` in R); the R fit reports an extrapolated final-age sigma of approximately 0.33019, and the result of 20.956 depends on that convention and the fitted prior ages. Treating the extrapolated value as observed evidence would overstate what this triangle can establish. An added diagonal, an external tail assumption or different variance selection can change both the projection and uncertainty. Investigate origin-year dependence, calendar-year effects and changing claim practices before using the model for a decision.

An over-dispersed Poisson bootstrap asks a different question by generating model-dependent possible outcomes. First fit expected incremental claims to the observed triangle and calculate scaled Pearson residuals. Resample those residuals to form pseudo-histories and refit the development model: this step propagates parameter estimation variation. Then simulate future incremental claims conditional on each refit: this second step adds process variation. Aggregate future increments, inspect warnings and non-finite results, and compare the resulting distribution and diagnostics with the data and with alternative assumptions. Correlated years, negative increments, changing inflation and tail development require explicit treatment; repeating a simulation does not establish that its intervals are calibrated.

Here the very small triangle exposes a concrete failure. In an exploratory R package run its estimated dispersion was approximately 0.689, below one. The package's `od.pois` process implementation attempted negative-binomial draws with an invalid size parameter, emitted NA warnings and returned zero simulated totals. Those zeros are invalid and must not be reported as a reserve interval. A gamma-process experiment can run on the same triangle, but it is a different process assumption and does not repair or validate the ODP calculation. This primer therefore does not present a validated ODP interval for this triangle. A real bootstrap application must select an appropriate data set and process model, guard against warnings and invalid values, test residuals and reproduce results independently. The [CAS ODP bootstrap back-test](https://www.casact.org/abstract/back-testing-odp-bootstrap-paid-chain-ladder-model-actual-historical-claims-data) provides context for checking a model against later observations.

The paired standalone programmes below fit Mack to the same triangle using the documented `chainladder` and `ChainLadder` packages. Each prints observed cells, projected ultimates, unpaid amounts and aggregate standard error. Their benchmark checks support the numerical example; package agreement is not independent validation of its actuarial assumptions. Installation requires the separate pinned reserving runtimes documented with the examples. To continue the narrative before these complete listings, go to [the guarded bootstrap on a different triangle](#a-guarded-bootstrap-on-a-different-triangle); return here to run the Mack programmes.

**Python:**

```{.python #stochastic-reserving-python}
"""Mack's chain-ladder prediction error for a small synthetic triangle (£000)."""

import numpy as np
import pandas as pd
import chainladder as cl

# One row per observed cumulative cell; missing future cells are not zero.
cells = pd.DataFrame([
    (2020, 12, 100.0), (2020, 24, 150.0),
    (2020, 36, 180.0), (2020, 48, 198.0),
    (2021, 12, 120.0), (2021, 24, 168.0), (2021, 36, 193.2),
    (2022, 12, 80.0), (2022, 24, 120.0),
    (2023, 12, 110.0),
], columns=['origin_year', 'age_months', 'cumulative'])
cells['valuation'] = pd.to_datetime(
    (cells['origin_year'] + cells['age_months'] // 12 - 1).astype(str) + '-12-31'
)
cells['origin'] = pd.to_datetime(cells['origin_year'].astype(str) + '-01-01')
triangle = cl.Triangle(cells, origin='origin', development='valuation',
                       columns='cumulative', cumulative=True)

def latest_observations(wide):
    # Each origin starts its forecast at its last observed age.
    observed = wide.stack(future_stack=True).dropna().rename("latest")
    return observed.reset_index().groupby("origin_year").last()


# Mack supplies a conditional prediction-error estimate around chain ladder.
wide = cells.pivot(index="origin_year", columns="age_months", values="cumulative")
model = cl.MackChainladder().fit(triangle)
result = latest_observations(wide)
result["ultimate"] = pd.Series(
    model.ultimate_.values.reshape(-1), index=model.ultimate_.origin.year
)
result["unpaid"] = result.ultimate - result.latest
aggregate_se = float(model.total_mack_std_err_.values.reshape(-1)[0])

print('Observed cumulative triangle (£000):')
print(triangle)
print('Latest, projected ultimate and unpaid by origin (£000):')
print(result)
original_totals = result[["latest", "ultimate", "unpaid"]].sum()
print("Original totals (£000):", original_totals.to_dict())
print('Total unpaid and Mack prediction standard error (£000):',
      result.unpaid.sum(), aggregate_se)

# Isolate one step for 2023 using only the three complete 12–24 links.
links = wide[[12, 24]].dropna()
volume = links[12].sum()
factor = links[24].sum() / volume
weighted_errors = links[12] * (links[24] / links[12] - factor) ** 2
sigma_sq = weighted_errors.sum() / (len(links) - 1)

current = wide.loc[2023, 12]
process = current * sigma_sq
parameter = current ** 2 * sigma_sq / volume
one_step_se = np.sqrt(process + parameter)
print("Starting volumes, 12–24 links, selected factor and sigma squared:",
      links[12].tolist(), (links[24] / links[12]).tolist(), factor, sigma_sq)
print("Combined variance (squared £000) and one-step standard error (£):",
      process + parameter, one_step_se * 1000)
print("Parameter variance at twice the historical volume:", parameter / 2)
print("2023 age-24 forecast and prediction standard error (£000):",
      current * factor, one_step_se)
print("Process and parameter variance in squared £000:", process, parameter)


# Add one genuinely observed diagonal and refit the volume-weighted factors.
new_cells = pd.DataFrame([
    (2021, 48, 220.0), (2022, 36, 144.0), (2023, 24, 165.0),
], columns=['origin_year', 'age_months', 'cumulative'])
updated_cells = pd.concat([cells[['origin_year', 'age_months', 'cumulative']],
                           new_cells], ignore_index=True)
updated_triangle = updated_cells.pivot(index='origin_year', columns='age_months',
                                       values='cumulative')

def selected_factor(table, first_age, second_age):
    pairs = table[[first_age, second_age]].dropna()
    return pairs[second_age].sum() / pairs[first_age].sum()

original_factors = pd.Series({
    age: selected_factor(wide, age, age + 12) for age in (12, 24, 36)
})
# Index each link by its starting age. At 48 months no further link applies.
factors = pd.Series({
    12: selected_factor(updated_triangle, 12, 24),
    24: selected_factor(updated_triangle, 24, 36),
    36: selected_factor(updated_triangle, 36, 48),
    48: 1.0,
})
to_ultimate = factors.iloc[::-1].cumprod().sort_index()
updated = latest_observations(updated_triangle)
updated["factor"] = updated.age_months.map(to_ultimate)
updated["ultimate"] = updated.latest * updated.factor
updated["unpaid"] = updated.ultimate - updated.latest
print('New diagonal observations (£000):')
print(new_cells.to_string(index=False))
print("Links by starting age and factors to ultimate:")
print("Original links:", original_factors.to_dict())
print(pd.DataFrame({"link": factors, "to_ultimate": to_ultimate}))
print("Updated projections by origin (£000):")
print(updated)
print("Updated ultimate and unpaid (£000):", updated.ultimate.sum(), updated.unpaid.sum())

updated_totals = updated[["latest", "ultimate", "unpaid"]].sum()
movement = updated_totals - original_totals
print("Updated totals (£000):", updated_totals.to_dict())
print("Changes from original (£000):", movement.to_dict())
# Fixed checks for the original observations, after both valuations.
assert np.allclose(original_factors, [438/300, 373.2/318, 198/180])
assert np.allclose(factors, [603/410, 517.2/438, 418/373.2, 1])
assert np.allclose(movement, [105.8, 24.75170015, -81.04829985])
assert np.allclose([sigma_sq, process, parameter], [.36, 39.6, 14.52])
assert np.isclose(one_step_se, np.sqrt(54.12))
assert len(updated_cells) == len(cells) + 3
assert np.isclose(updated.unpaid.sum(), 70.51041712549)
assert np.isclose(updated.ultimate.sum(), 797.51041712549)

# Independent hand targets; the uncertainty result also depends on sigma selection.
assert np.allclose(result.ultimate, [198, 212.52, 154.9132075, 207.3255094])
assert abs(result.unpaid.sum() - 151.55871698) < 1e-6
assert abs(aggregate_se - 20.9556667) < 1e-5
```

**R:**

```{.r #stochastic-reserving-r}
# Mack's chain-ladder prediction error for a small synthetic triangle (£000).
library(ChainLadder)
library(dplyr)
library(tibble)

# Rows are accident years and columns are ages; missing future cells are not
# zero.
triangle <- matrix(
  c(
    100, 150, 180, 198,
    120, 168, 193.2, NA,
    80, 120, NA, NA,
    110, NA, NA, NA
  ),
  nrow = 4, byrow = TRUE,
  dimnames = list(2020:2023, c("12", "24", "36", "48"))
)

latest_observations <- function(triangle) {
  # Each origin starts its forecast at its last observed age.
  ages <- as.numeric(colnames(triangle))
  latest_age <- apply(triangle, 1, function(row) max(ages[!is.na(row)]))
  origins <- rownames(triangle)
  coordinates <- cbind(origins, as.character(latest_age))
  tibble(
    origin = origins, age_months = latest_age,
    latest = triangle[coordinates]
  )
}

# Use Mack's final-age sigma extrapolation, not a fully observed final variance.
model <- MackChainLadder(triangle, est.sigma = "Mack")
result <- latest_observations(triangle) |>
  mutate(ultimate = model$FullTriangle[origin, "48"],
         unpaid = ultimate - latest)
aggregate_se <- as.numeric(model$Total.Mack.S.E)
cat("Observed cumulative triangle (£000):\n")
print(triangle)
cat("Latest, projected ultimate and unpaid by origin (£000):\n")
print(as.data.frame(result))
cat("Fitted and extrapolated age sigmas:", model$sigma, "\n")
original_totals <- colSums(result[c("latest", "ultimate", "unpaid")])
print(original_totals)
cat("Total unpaid and Mack prediction standard error (£000):", sum(result$unpaid),
    aggregate_se, "\n")

# Isolate one step for 2023 using only the three complete 12–24 links.
links <- tibble(start = triangle[, "12"], finish = triangle[, "24"]) |>
  filter(!is.na(finish))
volume <- sum(links$start)
factor <- sum(links$finish) / volume
weighted_errors <- links$start * (links$finish / links$start - factor)^2
sigma_sq <- sum(weighted_errors) / (nrow(links) - 1)

current <- triangle["2023", "12"]
process <- current * sigma_sq
parameter <- current^2 * sigma_sq / volume
one_step_se <- sqrt(process + parameter)
print(list(starting_volumes = links$start, individual_links = links$finish / links$start,
           selected_factor = factor, sigma_sq = sigma_sq,
           combined_variance = process + parameter, prediction_se_pounds = one_step_se * 1000,
           parameter_at_double_volume = parameter / 2))
print(list(
  forecast_24 = current * factor, prediction_se = one_step_se,
  process_variance = process, parameter_variance = parameter
))

# Add a genuinely observed diagonal and refit the volume-weighted factors.
new_cells <- tribble(
  ~origin, ~age_months, ~cumulative,
  2021, 48, 220,
  2022, 36, 144,
  2023, 24, 165
)
# Row names identify origin years; columns identify development ages in months.
updated_triangle <- triangle
# Matrix coordinates come from each record's origin and age, not row order.
for (row in seq_len(nrow(new_cells))) {
  cell <- new_cells[row, ]
  updated_triangle[as.character(cell$origin), as.character(cell$age_months)] <-
    cell$cumulative
}
selected_factor <- function(table, first_age, second_age) {
observed_pair <- !is.na(table[, first_age]) & !is.na(table[, second_age])
pairs <- table[observed_pair, , drop = FALSE]
  sum(pairs[, second_age]) / sum(pairs[, first_age])
}
original_factors <- c(
  "12" = selected_factor(triangle, "12", "24"),
  "24" = selected_factor(triangle, "24", "36"),
  "36" = selected_factor(triangle, "36", "48")
)
print(original_factors)
# Index each link by its starting age. At 48 months no further link applies.
factors <- c(
  "12" = selected_factor(updated_triangle, "12", "24"),
  "24" = selected_factor(updated_triangle, "24", "36"),
  "36" = selected_factor(updated_triangle, "36", "48"),
  "48" = 1
)
to_ultimate <- rev(cumprod(rev(factors)))
updated <- latest_observations(updated_triangle) |>
  mutate(
    factor = to_ultimate[as.character(age_months)],
    ultimate = latest * factor,
    unpaid = ultimate - latest
  )
cat("New diagonal observations (£000):\n")
print(new_cells)
cat("Links by starting age and factors to ultimate:\n")
print(cbind(link = factors, to_ultimate))
cat("Updated projections by origin (£000):\n")
print(as.data.frame(updated))
cat("Updated ultimate and unpaid (£000):", sum(updated$ultimate),
    sum(updated$unpaid), "\n")

updated_totals <- colSums(updated[c("latest", "ultimate", "unpaid")])
movement <- updated_totals - original_totals
print(list(updated_totals = updated_totals, change_from_original = movement))

# Fixed checks for the original observations, after both valuations.
stopifnot(
  all(abs(original_factors - c(438/300, 373.2/318, 198/180)) < 1e-8),
  all(abs(factors - c(603/410, 517.2/438, 418/373.2, 1)) < 1e-8),
  all(abs(movement - c(105.8, 24.75170015, -81.04829985)) < 1e-6)
)
stopifnot(
  abs(sigma_sq - .36) < 1e-8, abs(process - 39.6) < 1e-8,
  abs(parameter - 14.52) < 1e-8, abs(one_step_se - sqrt(54.12)) < 1e-8
)
stopifnot(
  abs(sum(updated$unpaid) - 70.51041712549) < 1e-6,
  abs(sum(updated$ultimate) - 797.51041712549) < 1e-6
)

# Independent hand targets; the uncertainty result also depends on sigma
# selection.
stopifnot(
  all(abs(result$ultimate - c(198, 212.52, 154.9132075, 207.3255094)) < 1e-6),
  abs(sum(result$unpaid) - 151.55871698) < 1e-6,
  abs(aggregate_se - 20.9556667) < 1e-5,
  abs(model$sigma[3] - 0.3301887) < 1e-6
)
```

### A Guarded Bootstrap on a Different Triangle {#a-guarded-bootstrap-on-a-different-triangle}

The failure above is not a reason to interpret invalid zeros as a result. Instead, use a separate, deliberately more variable cumulative paid triangle, in £000, with rows [100, 150, 180, 198], [120, 180, 240], [80, 100] and [110]. Its fitted dispersion is approximately 3.57165. This example asks what the selected procedure produces under this stipulated data and model; it does not repair the underdispersed triangle or establish predictive coverage.

Each bootstrap first constructs fitted incremental means and adjusted residuals. A resampled residual generates an observed-cell pseudo-history; the programme refits development factors to that history, producing future incremental means. For each future mean μ, the process stage draws a negative-binomial variate with size μ/(φ−1) and probability 1/φ, where φ is dispersion. For φ > 1 this parameterisation has mean μ and variance φμ. Here numerical claim amounts are treated as count-like units of £1,000: changing the measurement unit changes this simulation convention and needs a corresponding model and scale review. This is a practical ODP-style process construction, not a proof that actual claims are negative-binomial counts.

The R package uses a global residual adjustment; the Python programme explicitly selects `hat_adj=False`, its non-hat adjustment. These are not asserted to be identical. Their random number generators also differ. R sets its random seed once before the package call and passes `seed = NULL`, avoiding restarting the same random stream for the process stage. With seed 42 and 2,000 simulations, the Python example produces a predictive mean near 175 and a sample 95th percentile near 237; the R example produces a mean near 175 and percentile near 258, all £000. The difference is not a competition to pick a more reassuring interval: residual adjustment, random draws and small-sample behaviour differ. The displayed rank band around each sample percentile reflects only Monte Carlo variation conditional on that simulation, not parameter uncertainty about the process model or a guarantee of 95% coverage. As a concrete sensitivity rather than a correction known to be right, the Python programme also repeats the resampling with its hat adjustment enabled, retaining the seed and process convention. In the pinned run its mean is approximately 176.54 and its sample 95th percentile approximately 260.05, compared with 175.13 and 237.05 under the non-hat adjustment. The same seed does not eliminate Monte Carlo noise, and the two adjustments encode different residual treatments. Enabling the Python hat adjustment does not make it the same adjustment as the R implementation. A decision sensitive to the estimated upper tail should therefore investigate this modelling choice and additional data rather than report either sample percentile as a uniquely determined reserve. Both programmes also change the 2021 age-36 cumulative paid value from 240 to 250, holding their other inputs and their respective methods fixed. In the pinned runs, dispersion rises from approximately 3.572 to 4.669; the Python sample 95th percentile changes from about 237 to 256 and the R percentile from about 258 to 291 (£000). These are separate Monte Carlo comparisons, not evidence that the two implementations have identical residual adjustments or that the change is statistically significant. Investigate the changed observation and rerun with more simulations and appropriate model diagnostics before making a decision.

Before simulation, both examples check that estimated dispersion is finite and greater than one. The Python programme rejects invalid observed pseudo-increments before refitting, then checks future means. In R, input incremental values and fitted means are checked before calling the package; warnings are errors, but the package returns pseudo-histories only after it has already refitted and simulated. The subsequent checks reject invalid observed pseudo-cells, returned process arrays and an all-zero set of simulated totals for this positive-data case; they cannot prove that every possible internal failure was caught. These guards matter because the R package can replace missing process cells with zero: an invalid draw must not be allowed to masquerade as a valid zero. The first printed pseudo-history, its refitted future values or parameter-stage total, and its process total make the two stages observable. The fixed four-origin triangle excludes future new origins. Residual exchangeability, common development, positive incremental values, the last-age selection, process distribution and the tiny sample are material assumptions. Test sensitivity to them and to a further valuation before interpreting a modelled range; in practice use appropriate historical data and independent validation.

The complete paired programmes below print the triangle, estimated dispersion, one pseudo-history and its two stages, and simulation summaries. They intentionally do not force matching draws or quantiles. The [R package reference](https://mages.github.io/ChainLadder/reference/BootChainLadder.html) and [Python bootstrap reference](https://chainladder-python.readthedocs.io/main/library/generated/chainladder.BootstrapODPSample.html) describe the respective implementations and should be consulted alongside the assumptions above. To continue the narrative before the complete listings, go to [catastrophe events and risk transfer](#catastrophe-events-and-risk-transfer); return here to run the bootstrap programmes.

**Stage 1 — Prepare the triangle and guards.** The two libraries organise their inputs differently. Python defines guards on dispersion and pseudo-increments; R reconstructs dispersion before its package call. Both calculate dispersion for the original Mack triangle before any process draws. The fitted value of about 0.689 fails the guard. The separate, more variable triangle passes it. Run the stages in order or use the complete standalone scripts.

**Python:**

```{.python #odp-bootstrap-python}
"""Illustrative two-stage ODP bootstrap; values are in £000."""

import warnings
import math

import chainladder as cl
import numpy as np
import pandas as pd

# A separate over-dispersed example, not the earlier Mack triangle.
cells = pd.DataFrame([
    (2020, 12, 100.0), (2020, 24, 150.0),
    (2020, 36, 180.0), (2020, 48, 198.0),
    (2021, 12, 120.0), (2021, 24, 180.0), (2021, 36, 240.0),
    (2022, 12, 80.0), (2022, 24, 100.0),
    (2023, 12, 110.0),
], columns=['origin_year', 'age_months', 'cumulative'])
cells['valuation'] = pd.to_datetime(
    (cells['origin_year'] + cells['age_months'] // 12 - 1).astype(str) + '-12-31'
)
cells['origin'] = pd.to_datetime(cells['origin_year'].astype(str) + '-01-01')
triangle = cl.Triangle(cells, origin='origin', development='valuation',
                       columns='cumulative', cumulative=True)

# Keep the simulation design fixed across the three comparisons.
simulations = 2000
seed = 42
ages = cells.age_months.nunique()
observed_mask = np.isfinite(triangle.values[0, 0, :, :ages])
future_mask = ~observed_mask

# Resample adjusted residuals into pseudo-histories. Use the library's
# non-hat adjustment; this differs from the R implementation's adjustment.
def require_overdispersion(value):
    if not np.isfinite(value) or value <= 1:
        raise ValueError('negative-binomial ODP process requires dispersion > 1')


def validate_pseudo_increments(pseudo_triangle):
    # Only the observed upper triangle has values; structural missing cells are expected.
    # Array axes are simulation, one value column, origin and development.
    # The upper triangle has 4 + 3 + 2 + 1 = 10 observed cells.
    incremental = np.asarray(pseudo_triangle.cum_to_incr().values)[:, 0, :, :ages]
    observed = incremental[:, observed_mask]
    if (observed.shape != (simulations, observed_mask.sum())
            or not np.isfinite(observed).all() or (observed <= 0).any()):
        raise ValueError('pseudo-history contains invalid observed increments')
    return observed


# Fit the original Mack example without sampling residuals or process draws.
mack = np.array([
    [100, 150, 180, 198], [120, 168, 193.2, np.nan],
    [80, 120, np.nan, np.nan], [110, np.nan, np.nan, np.nan],
])
observed = np.isfinite(mack)
paired = np.where(observed[:, 1:], mack[:, :-1], 0)
links = np.nansum(mack[:, 1:], axis=0) / paired.sum(axis=0)
to_ultimate = np.r_[np.cumprod(links[::-1])[::-1], 1]
latest_age = observed.sum(axis=1) - 1
latest = mack[np.arange(len(mack)), latest_age]
fitted = (latest * to_ultimate[latest_age])[:, None] / to_ultimate
actual_increments = np.diff(mack, axis=1, prepend=0)[observed]
fitted_increments = np.diff(fitted, axis=1, prepend=0)[observed]
degrees_freedom = observed.sum() - sum(mack.shape) + 1
mack_dispersion = np.sum((actual_increments - fitted_increments)**2 /
                         fitted_increments) / degrees_freedom
print("Original Mack triangle dispersion:", mack_dispersion)
assert abs(mack_dispersion - 0.6891480513) < 1e-9

# Confirm the invalid under-dispersed case is rejected before process draws.
try:
    require_overdispersion(mack_dispersion)
except ValueError:
    pass
else:
    raise AssertionError('under-dispersion was not rejected')

```

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<8\baselineskip\newpage\fi
```

**R:**

```{.r #odp-bootstrap-r}
# Illustrative two-stage ODP bootstrap; amounts are in £000.
suppressPackageStartupMessages(library(ChainLadder))
library(tibble)

# Separate over-dispersed example; blanks are unobserved, not zero.
triangle <- matrix(
  c(
    100, 150, 180, 198,
    120, 180, 240, NA,
    80, 100, NA, NA,
    110, NA, NA, NA
  ),
  nrow = 4, byrow = TRUE,
  dimnames = list(2020:2023, c("12", "24", "36", "48"))
)

# Use the same simulation design for both observations.
simulations <- 2000
seed <- 42

# Reconstruct the package's pre-simulation dispersion from the fitted mean
# triangle.  This prevents its ODP process from silently zeroing invalid draws.
estimate_dispersion <- function(triangle) {
  # These internal helper names belong to ChainLadder 0.2.21; verify them
  # when changing package version. They expose the package's fitting steps.
  ns <- asNamespace("ChainLadder")
  # Convert cumulative paid amounts to increments before fitting.
  ages <- ncol(triangle)
  triangle_array <- array(triangle, c(nrow(triangle), ages, 1))
  inc <- get("getIncremental", ns)(triangle_array)
  # Fit volume-weighted links and project each origin's ultimate.
  individual <- get("getIndivDFs", ns)(triangle_array)
  factors <- get("getAvDFs", ns)(individual, triangle_array)
  ultimate_factors <- get("getUltDFs", ns)(factors)
  latest <- get("getDiagonal", ns)(triangle_array, ages)
  ultimates <- get("getUltimates", ns)(latest, ultimate_factors)
  # Reconstruct fitted increments and Pearson residuals for dispersion.
  fitted_cumulative <- get("getExpected", ns)(ultimates, 1 / ultimate_factors)
  expected <- get("getIncremental", ns)(fitted_cumulative)
  observed <- !is.na(inc)
  if (any(!is.finite(inc[observed])) || any(inc[observed] <= 0) ||
        any(!is.finite(expected[observed])) || any(expected[observed] <= 0)) {
    stop("invalid observed increments or fitted incremental means")
  }
  expected[!observed] <- NA
  residuals <- (inc - expected) / sqrt(abs(expected))
  if (any(!is.finite(residuals[observed]))) stop("invalid observed residuals")
  # One origin and one age effect per row and column, with one constraint.
  degrees_freedom <- sum(observed) - nrow(triangle) - ages + 1
  sum(residuals[observed]^2) / degrees_freedom
}
dispersion <- estimate_dispersion(triangle)
require_overdispersion <- function(value) {
  if (!is.finite(value) || value <= 1) {
    stop("negative-binomial ODP process requires finite dispersion > 1")
  }
}
# Fit the original Mack example without sampling residuals or process draws.
mack <- matrix(c(
  100, 150, 180, 198, 120, 168, 193.2, NA,
  80, 120, NA, NA, 110, NA, NA, NA
), nrow = 4, byrow = TRUE)
mack_dispersion <- estimate_dispersion(mack)
cat("Original Mack triangle dispersion:", mack_dispersion, "\n")
stopifnot(abs(mack_dispersion - 0.6891480513) < 1e-9)
# Confirm the under-dispersed case is rejected before calling the package.
stopifnot(inherits(
  try(require_overdispersion(mack_dispersion), silent = TRUE), "try-error"
))
require_overdispersion(dispersion)

```

**Stage 2 — Resample, refit and simulate.** Python checks observed pseudo-increments before refitting and drawing the process variation; R checks results after the package call and treats warnings as errors. Their residual adjustments differ. The Python stage also tests its alternative adjustment; the examples do not assert identical draws or quantiles.

**Python:**

```{.python #odp-bootstrap-process-python}
with warnings.catch_warnings():
    warnings.simplefilter('error')
    bootstrap = cl.BootstrapODPSample(
        n_sims=simulations, random_state=seed, hat_adj=False
    ).fit(triangle)
    dispersion = float(bootstrap.scale_)
    require_overdispersion(dispersion)

    # Reject invalid observed pseudo-increments before refitting.
    pseudo_observed = validate_pseudo_increments(bootstrap.resampled_triangles_)

    # Refit each pseudo-history. Future incremental means feed process draws.
    refit = cl.Chainladder().fit(bootstrap.resampled_triangles_)
    incremental = np.asarray(refit.full_triangle_.cum_to_incr().values)[:, 0, :, :ages]
    # Row 0 has no future cells; rows 1, 2 and 3 have 1, 2 and 3.
    future_means = incremental[:, future_mask]
    if (future_means.shape != (simulations, future_mask.sum()) or not np.isfinite(future_means).all()
            or (future_means <= 0).any()):
        raise ValueError('invalid fitted future incremental means')

    # NB(size=mu/(phi-1), p=1/phi) has mean mu and variance phi*mu.
    # This construction assumes numerical amounts are counts in £000 units.
    rng = np.random.default_rng(seed)
    process_draws = rng.negative_binomial(future_means / (dispersion - 1), 1 / dispersion)
    totals = process_draws.sum(axis=1)
    if not np.isfinite(totals).all() or (totals < 0).any() or not (totals > 0).any():
        raise ValueError('invalid or degenerate simulated totals')

print('Observed cumulative triangle (£000):')
print(triangle)
print('Dispersion and simulation count:', dispersion, len(totals))
print('First pseudo-history, cumulative observed cells (£000):')
print(bootstrap.resampled_triangles_.values[0, 0])
print('First pseudo-history: future incremental means (£000):', future_means[0])
print('First pseudo-history: process draws and total (£000):', process_draws[0], totals[0])
def predictive_summary(values):
    mean = values.mean()
    q95 = np.quantile(values, .95)
    # Check type-7 interpolation directly from the ordered simulated totals.
    ordered = sorted(values)
    position = .95 * (len(ordered) - 1)
    lower = math.floor(position)
    interpolated = ordered[lower] + (position - lower) * (ordered[lower + 1] - ordered[lower])
    assert math.isclose(mean, math.fsum(values) / len(values), abs_tol=1e-10)
    assert math.isclose(q95, interpolated, abs_tol=1e-10)
    return mean, q95


base_mean, base_q95 = predictive_summary(totals)
print('Parameter-only mean; predictive mean and 95% sample quantile (£000):',
      future_means.sum(axis=1).mean(), base_mean, base_q95)

# Approximate Monte Carlo rank band for the 95% sample quantile.
rank_error = 1.96 * math.sqrt(.95 * .05 / len(totals))
print('Approximate Monte Carlo rank band for q95 (£000):',
      np.quantile(totals, [.95 - rank_error, .95 + rank_error]))

# Refit a changed residual adjustment under the same seed as a sensitivity.
with warnings.catch_warnings():
    warnings.simplefilter('error')
    adjusted = cl.BootstrapODPSample(
        n_sims=simulations, random_state=seed, hat_adj=True
    ).fit(triangle)
    adjusted_dispersion = float(adjusted.scale_)
    require_overdispersion(adjusted_dispersion)
    validate_pseudo_increments(adjusted.resampled_triangles_)
    adjusted_refit = cl.Chainladder().fit(adjusted.resampled_triangles_)
    adjusted_incremental = np.asarray(
        adjusted_refit.full_triangle_.cum_to_incr().values
    )[:, 0, :, :ages]
    adjusted_means = adjusted_incremental[:, future_mask]
    if (adjusted_means.shape != future_means.shape
            or not np.isfinite(adjusted_means).all() or (adjusted_means <= 0).any()):
        raise ValueError('invalid fitted means under alternate residual adjustment')
    adjusted_rng = np.random.default_rng(seed)
    adjusted_draws = adjusted_rng.negative_binomial(
        adjusted_means / (adjusted_dispersion - 1), 1 / adjusted_dispersion
    )
    adjusted_totals = adjusted_draws.sum(axis=1)
    if not np.isfinite(adjusted_totals).all() or not (adjusted_totals > 0).any():
        raise ValueError('invalid alternate-adjustment totals')
adjusted_mean, adjusted_q95 = predictive_summary(adjusted_totals)
print('Alternate hat adjustment: predictive mean and 95% sample quantile (£000):',
      adjusted_mean, adjusted_q95)

```

**R:**

```{.r #odp-bootstrap-process-r}
# Treat every warning as failure: the package can otherwise replace invalid NA
# process draws by zeros. Structural NA cells in pseudo-histories are expected.
set.seed(seed)
result <- withCallingHandlers(
  BootChainLadder(triangle, R = simulations, process.distr = "od.pois", seed = NULL),
  warning = function(w) stop(conditionMessage(w))
)
validate_result <- function(result, triangle) {
  observed_mask <- !is.na(triangle)
  observed_simulations <- result$simClaims[rep(observed_mask, simulations)]
  if (
    any(!is.finite(observed_simulations)) ||
      any(observed_simulations <= 0) ||
      any(!is.finite(result$IBNR.Triangles)) ||
      any(result$IBNR.Triangles < 0) ||
      any(!is.finite(result$ParamDist.ByOrigin)) ||
      any(result$ParamDist.ByOrigin < 0) ||
      any(!is.finite(result$IBNR.Totals)) ||
      !any(result$IBNR.Totals > 0)
  ) {
    stop("invalid pseudo-history or process output")
  }
}
validate_result(result, triangle)

# The first pseudo-history is refitted before process variation is added.
cat("Observed cumulative triangle (£000):\n")
print(triangle)
cat("Dispersion and simulation count:", dispersion,
    length(result$IBNR.Totals), "\n")
cat("First pseudo-history, observed incremental cells (£000):\n")
print(result$simClaims[, , 1])
cat(
  "First pseudo-history: parameter-stage unpaid and process total (£000):",
  sum(result$ParamDist.ByOrigin[, 1, 1]), result$IBNR.Totals[1], "\n"
)
cat(
  "First pseudo-history: 2021 age-48 process increment (£000):",
  result$IBNR.Triangles[2, 4, 1], "\n"
)
predictive_summary <- function(values) {
  average <- mean(values)
  q95 <- unname(quantile(values, .95))
  # Check type-7 interpolation directly from the ordered simulated totals.
  ordered <- sort(values)
  position <- 1 + .95 * (length(ordered) - 1)
  lower <- floor(position)
  interpolated <- ordered[lower] +
    (position - lower) * (ordered[lower + 1] - ordered[lower])
  stopifnot(abs(average - sum(values) / length(values)) < 1e-10,
            abs(q95 - interpolated) < 1e-10)
  c(mean = average, q95 = q95)
}

base_summary <- predictive_summary(result$IBNR.Totals)
cat(
  "Parameter-only mean; predictive mean and 95% sample quantile (£000):",
  mean(apply(result$ParamDist.ByOrigin, 3, sum)), base_summary, "\n"
)

# Approximate Monte Carlo rank band for the 95% sample quantile.
rank_error <- 1.96 * sqrt(.95 * .05 / length(result$IBNR.Totals))
cat(
  "Approximate Monte Carlo rank band for q95 (£000):",
  quantile(result$IBNR.Totals, c(.95 - rank_error, .95 + rank_error)), "\n"
)

```

**Stage 3 — Changed observed cell.** Continue from the preceding stage; inputs and imports carry forward. Both implementations change the observed age-36 cumulative value, retaining their stated package-specific methods.

**Python:**

```{.python #odp-bootstrap-sensitivity-python}
# Change 2021 at 36 months only, keeping the original residual adjustment.
changed_cells = cells.copy()
target = (changed_cells.origin_year == 2021) & (changed_cells.age_months == 36)
changed_cells.loc[target, "cumulative"] = 250
print("Revised observation (£000):")
print(changed_cells.loc[target, ["origin_year", "age_months", "cumulative"]])
changed_triangle = cl.Triangle(changed_cells, origin='origin', development='valuation',
                               columns='cumulative', cumulative=True)
with warnings.catch_warnings():
    warnings.simplefilter('error')
    changed_bootstrap = cl.BootstrapODPSample(
        n_sims=simulations, random_state=seed, hat_adj=False
    ).fit(changed_triangle)
    changed_dispersion = float(changed_bootstrap.scale_)
    require_overdispersion(changed_dispersion)
    validate_pseudo_increments(changed_bootstrap.resampled_triangles_)
    changed_refit = cl.Chainladder().fit(changed_bootstrap.resampled_triangles_)
    changed_incremental = np.asarray(
        changed_refit.full_triangle_.cum_to_incr().values
    )[:, 0, :, :ages]
    changed_means = changed_incremental[:, future_mask]
    if (changed_means.shape != future_means.shape
            or not np.isfinite(changed_means).all() or (changed_means <= 0).any()):
        raise ValueError('invalid fitted means under changed observed cell')
    changed_rng = np.random.default_rng(seed)
    changed_draws = changed_rng.negative_binomial(
        changed_means / (changed_dispersion - 1), 1 / changed_dispersion
    )
    changed_totals = changed_draws.sum(axis=1)
    if not np.isfinite(changed_totals).all() or not (changed_totals > 0).any():
        raise ValueError('invalid totals under changed observed cell')
changed_mean, changed_q95 = predictive_summary(changed_totals)
print('Changed observed cell: dispersion, predictive mean and q95 (£000):',
      changed_dispersion, changed_mean, changed_q95)

# Test that both negative and non-finite observed pseudo-increments are rejected.
class _FakeTriangle:
    def __init__(self, value):
        self.values = np.ones((simulations, 1, *observed_mask.shape))
        self.values[0, 0, 0, 0] = value

    def cum_to_incr(self):
        return self


for invalid in [-1.0, np.nan]:
    try:
        validate_pseudo_increments(_FakeTriangle(invalid))
    except ValueError:
        pass
    else:
        raise AssertionError('invalid pseudo-increment accepted')

# Broad regression checks catch broken runs, not calibration or model validity.
assert abs(dispersion - 3.571648) < 1e-5
assert 140 < totals.mean() < 210
assert np.quantile(totals, .95) > np.median(totals)
```

**R:**

```{.r #odp-bootstrap-sensitivity-r}
# Sensitivity: change one observed age-36 cumulative value from 240 to 250.
# This is an input scenario, not the Python hat-adjustment sensitivity.
changed_triangle <- triangle
changed_triangle["2021", "36"] <- 250
cat("Revised observation for 2021 at 36 months (£000):",
    changed_triangle["2021", "36"], "\n")
changed_dispersion <- estimate_dispersion(changed_triangle)
require_overdispersion(changed_dispersion)
set.seed(seed)
changed_result <- withCallingHandlers(
  BootChainLadder(
    changed_triangle, R = simulations, process.distr = "od.pois", seed = NULL
  ),
  warning = function(w) stop(conditionMessage(w))
)
validate_result(changed_result, changed_triangle)
changed_summary <- predictive_summary(changed_result$IBNR.Totals)
cat(
  "Changed observed cell: dispersion, predictive mean and q95 (£000):",
  changed_dispersion, changed_summary, "\n"
)

# Regression checks catch a broken run, not model validity or interval coverage.
stopifnot(
  abs(dispersion - 3.571648) < 1e-5,
  mean(result$IBNR.Totals) > 140, mean(result$IBNR.Totals) < 210,
  quantile(result$IBNR.Totals, .95) > median(result$IBNR.Totals)
)
```



## Catastrophe Events and Risk Transfer {#catastrophe-events-and-risk-transfer}

A catastrophe can affect many insured risks at once. Treating each policy as an independent ordinary claim can miss the shared event and the concentration of exposure. A catastrophe model connects a description of events and their intensity, the assets exposed, their susceptibility to damage, and policy and treaty terms. The [National Association of Insurance Commissioners' catastrophe model overview](https://content.naic.org/cipr_topics/topic_catastrophe_models.htm) describes these components and their role in financial losses. Here we use a deliberately simple arithmetic proxy; we do not construct a hazard model, estimate an engineering damage function or claim a calibrated forecast.

Suppose the portfolio has an aggregate insured-value proxy of £1 million. It represents value exposed to each event, not the 1,000 policy-years used as the pricing denominator. Assign every event an intensity of 0.5 and assign successive event susceptibilities 0.2, 0.6, 0.4, 0.4 and 0.5. Multiplying value by intensity and susceptibility gives the stipulated gross losses in the table. These dimensionless factors are synthetic, not an asserted physical law. They omit location, uncertainty in event intensity, damage correlations, policy deductibles and limits. Assume full repair between events, including two in one year, and no erosion of the exposed value. Actual models must apply the relevant policy terms before treaty recovery and must justify their event catalogue and exposure data.

To see what the first £100,000 event loss assumes, split the £1 million proxy into two hypothetical locations, A and B, worth £600,000 and £400,000. Suppose both experience the same stipulated intensity 0.5 and have the same stipulated susceptibility 0.2. The assumed damaged share at each is 0.5 × 0.2 = 10%: £60,000 at A and £40,000 at B, giving the £100,000 event total before financial terms. The two locations share the event, so the portfolio total is the sum of their losses in that one event, not two independent annual scenarios. Here the proxy assumes those amounts are already the covered gross loss; deductibles, limits, insurance-to-value and exclusions would have to be applied explicitly for real policies. The intensity and susceptibility are chosen inputs, not estimates inferred from the postcode or calibrated vulnerability curves. Splitting value differently while holding the same intensity and response would leave this total unchanged; allowing location-specific intensities or responses could change it even with the same £1 million insured value.

The five illustrative years are equally weighted, including the year without an event. They are alternative prospective years, not extra losses to add to the historical £300,000 catastrophe occurrence in the reserving cohort. Year 4 has two separate events. Values in the table are £000; a dash denotes no event, and annual maximum and sum are zero in that year.

| Year | Gross events | Largest event | Gross annual sum | Ceded annual sum | Net annual sum |
|---|---|---:|---:|---:|---:|
| 1 | — | 0 | 0 | 0 | 0 |
| 2 | 100 | 100 | 100 | 0 | 100 |
| 3 | 300 | 300 | 300 | 150 | 150 |
| 4 | 200, 200 | 200 | 400 | 200 | 200 |
| 5 | 250 | 250 | 250 | 150 | 100 |

### Apply the Treaty to Each Occurrence

The assumed occurrence excess-of-loss treaty has £100,000 retention and £150,000 limit. For each event, subtract the retention, floor the result at zero and cap recovery at the limit. A £100,000 event produces no recovery, a £200,000 event recovers £100,000, and a £250,000 or larger event exhausts the £150,000 limit. Net event loss is gross less ceded recovery. The table sums these event-level results by year; gross equals ceded plus net for each year under assumed full collectability.

![Treaty layer: the first £100,000 of each occurrence is retained; the next £150,000 is covered by the treaty; amounts above £250,000 are retained again.](figures/treaty_layer.png){width=100%}

The diagram shows the portion of a single covered occurrence allocated to each layer, not the recovery on an annual total. At £200,000, the treaty pays the £100,000 between attachment and the loss amount.

Year 4 reveals a common error. Applying the occurrence layer once to the £400,000 annual sum would produce £150,000 recovery. Applying it correctly to each £200,000 event gives £100,000 twice, or £200,000. Which events count as one occurrence is determined by the actual treaty, not by this table. We assume a fresh limit for each event with no reinstatement constraint or premium, no annual aggregate cap and no exclusions or counterparty failure. Any of these terms can change the recovery and its timing. Do not equate an estimated future ceded amount with cash already received.

<a id="from-locations-and-policy-terms-to-the-treaty"></a>

The aggregate proxy above starts after a difficult practical step: the insurer must know what is exposed and which policy terms apply. Consider a separate two-location event in £000. Stipulate physical damage of 180 at location A and 120 at B. Each location has a policy deductible of 20 and a limit of 100 on the insurer's payment after the deductible. The covered losses are therefore min(180 − 20, 100) = 100 and min(120 − 20, 100) = 100. The occurrence gross loss is 200. Applying the existing 100 retention and 150 limit to that event gives 100 ceded and 100 retained. Applying the treaty directly to the 300 physical damage would ignore policy terms and produce a different answer. In real contracts the deductible, limit and aggregation may apply differently; check the wording rather than importing this ordering as a legal rule.

The same total insured value can create different event losses when locations are clustered in one affected area rather than spread across different hazards. To investigate that, the analyst needs location, construction, occupancy, value and policy-term data, an event's local intensity and a relationship between intensity and damage. An incorrect postcode or missing limit can propagate through every later calculation. The [NAIC catastrophe model overview](https://content.naic.org/cipr_topics/topic_catastrophe_models.htm) describes hazard, exposure, vulnerability and financial components. Our two assumed damages demonstrate the financial handoff; they do not estimate the hazard, physical vulnerability or dependence. Multiple locations can be affected by the same event, so independent policy outcomes are not a safe default.

Now return to the original catalogue's fourth year, with two distinct 200 events. The original treaty has a fresh per-event limit, so recovery is 100 plus 100 and annual retained loss is 200. As a *separate hypothetical contract*, add an annual aggregate recovery cap of 150 and apply it in event order. The first recovery is 100; only 50 of annual cap remains for the second, so the two recoveries are 100 and 50 and retained annual loss is 400 − 150 = 250. This illustrates how an apparent per-event protection can erode over a year. It is an explicitly stipulated cap, not an automatic feature of an occurrence treaty or a synonym for a reinstatement. Actual event definition, reinstatement rights and premiums, aggregate terms, prior utilisation, collectability and contract dates can all change the result.

### Checking Policy and Treaty Boundaries

This first stage applies policy terms and a treaty annual cap to stipulated event losses. The later stage of the same scripts checks separate validation and liquidity decisions. Run the stages in order or use the complete standalone scripts.

**Python:**

```{.python #risk-depth-python}
"""Catastrophe, validation and transfer examples; amounts in £000."""
# Apply policy terms before treaty terms, and keep recovery timing separate from loss.

import pandas as pd

def layer(loss, retention, limit):
    return min(max(loss - retention, 0), limit)

def insured(damage, deductible, limit):
    return min(max(damage - deductible, 0), limit)

# Separate two-location event: apply policy terms before the treaty.
policies = pd.DataFrame({
    "policy": ["A", "B"],
    "damage": [180, 120],
})
deductible, payment_limit = 20, 100
policies["insured"] = policies.damage.map(
    lambda damage: insured(damage, deductible, payment_limit)
)
event = policies.insured.sum()
retention, occurrence_limit = 100, 150
ceded = layer(event, retention, occurrence_limit)
print("Policy losses (£000):")
print(policies)
physical = policies.damage.sum()
wrong_recovery = layer(physical, retention, occurrence_limit)
retained = event - ceded
print("Physical damage, insured, ceded, retained and wrong recovery (£000):",
      physical, event, ceded, retained, wrong_recovery)

# Main catalogue year 4: cap the aggregate annual recovery at 150.
events = [200, 200]
# The shared annual cap makes the sequence of recoveries matter.
uncapped = [layer(x, retention, occurrence_limit) for x in events]
annual_cap = 150
remaining = annual_cap
capped = []
for amount in uncapped:
    recovery = min(amount, remaining)
    capped.append(recovery)
    remaining -= recovery

retained_before_cap = sum(events) - sum(uncapped)
retained_after_cap = sum(events) - sum(capped)
print("Annual retained before and after the cap (£000):", retained_before_cap, retained_after_cap)
print('Per-event recoveries before and after the annual cap (£000):', uncapped, capped)
# Verify the aggregate cap.
# Verify the policy and treaty boundaries.
assert policies.insured.tolist() == [100, 100]
assert (event, ceded, event - ceded) == (200, 100, 100)
assert insured(20, 20, 100) == 0 and insured(200, 20, 100) == 100
assert uncapped == [100, 100] and capped == [100, 50]
assert sum(events) - sum(capped) == 250 and remaining == 0

```

**R:**

```{.r #risk-depth-r}
# Catastrophe, validation and transfer examples; amounts in £000.

# Apply policy terms before treaty terms, and keep recovery timing separate from
# loss.

library(dplyr)
library(tibble)
library(tidyr)
layer <- function(loss, retention, limit) pmin(pmax(loss - retention, 0), limit)
insured <- function(damage, deductible, limit) {
  pmin(pmax(damage - deductible, 0), limit)
}
deductible <- 20
payment_limit <- 100
policies <- tibble(policy = c("A", "B"), damage = c(180, 120)) |>
  mutate(insured = insured(damage, deductible, payment_limit))
event <- sum(policies$insured)
retention <- 100
occurrence_limit <- 150
ceded <- layer(event, retention, occurrence_limit)

cat("Policy losses (£000):\n")
print(policies)
physical <- sum(policies$damage)
wrong_recovery <- layer(physical, retention, occurrence_limit)
retained <- event - ceded
cat("Physical damage, insured, ceded, retained and wrong recovery (£000):",
    physical, event, ceded, retained, wrong_recovery, "\n")
events <- c(200, 200)
# The shared annual cap makes the sequence of recoveries matter.
uncapped <- layer(events, retention, occurrence_limit)
annual_cap <- 150
remaining <- annual_cap
capped <- numeric(length(events))
for (i in seq_along(events)) {
  capped[i] <- min(uncapped[i], remaining)
  remaining <- remaining - capped[i]
}

retained_before_cap <- sum(events) - sum(uncapped)
retained_after_cap <- sum(events) - sum(capped)
cat("Annual retained before and after the cap (£000):", retained_before_cap, retained_after_cap, "\n")
print(list(uncapped_recoveries = uncapped, capped_recoveries = capped))

# Verify the policy and treaty boundaries.
stopifnot(
  all(policies$insured == c(100, 100)), event == 200,
  ceded == 100, event - ceded == 100,
  insured(20, 20, 100) == 0, insured(200, 20, 100) == 100
)
# Verify the aggregate cap.
stopifnot(
  all(uncapped == c(100, 100)), all(capped == c(100, 50)),
  sum(events) - sum(capped) == 250, remaining == 0
)
```

### Reinstating an Exhausted Layer

A per-occurrence limit says how much a layer can pay for one event; it does not by itself tell us how much capacity remains for later events. A **reinstatement** can restore some or all exhausted cover under the treaty's conditions, sometimes for an additional premium. This differs from an annual aggregate cap, which limits total recovery across the year. Neither feature should be inferred without reading the contract.

Consider a separate treaty paying up to £150,000 excess of £100,000, with three successive £250,000 covered events. Suppose its initial £150,000 capacity is exhausted by the first event. With no reinstatement and no other available capacity, recoveries are £150,000, zero and zero. With one stipulated full reinstatement available after the first event, recoveries are £150,000, £150,000 and zero: the second exhausts the restored capacity and no further restoration is available. If this particular contract charges a fixed £15,000 to restore it, the two recoveries total £300,000 and recovery less that separate charge is £285,000. The premium is a separate cash flow, not a reduction in gross event loss.

This simple example assumes each event meets the treaty definition, no aggregate cap or exclusions, full collectability and restoration before the second event. Other treaties can restore only part of a layer, specify proportional charges or different timing, or cap annual recoveries. The [CAS 2016 Exam 8 examiner's report](https://www.casact.org/sites/default/files/2021-02/admissions_studytools_exam8_16-8.pdf#page=77), question 20, illustrates one stipulated reinstatement and no cover after the layer is filled twice; it is an example, not a universal contract term. Compare the contract's remaining capacity after each event before deciding what protection remains; do not treat the earlier aggregate-cap scenario as a reinstatement. [Lloyd's outwards-reinsurance requirements](https://www.lloyds.com/market-resources/requirements-and-standards/lloyds-requirements-of-the-council/operating-at-lloyds/performance-management/outwards-reinsurance) recognise allocation of reinstatement premiums and recoveries in their stated context; actual treaty wording governs this illustration.

### A Spatial Sensitivity Before Financial Terms

The two-location calculation above starts with stipulated damage. To expose one possible earlier handoff, suppose a different toy book has two locations, each with £100,000 insured value. Let a dimensionless intensity multiplied by a stipulated susceptibility of 0.5 give the damaged share. In a dispersed scenario the intensities are 0.5 and 0.1, so physical damages are £25,000 and £5,000. With a separate £5,000 deductible at each location and no policy limit binding, covered losses are £20,000 and zero. An occurrence treaty paying up to £20,000 above a £10,000 retention recovers £10,000 and leaves £10,000 retained.

In a concentrated scenario, suppose both locations instead experience intensity 0.5; their physical damages are £25,000 each and covered losses £20,000 each. The same treaty recovers its £20,000 limit, leaving £20,000 retained. The change is caused by stipulated joint event intensity and location response, not by an increase in total insured value. A model must investigate where insured assets are, whether one event affects them together, the uncertainty in local intensity, response and rebuilding, and how policy terms aggregate. The simple multiplication is a teaching device, not an engineering vulnerability function or a forecast; changing concentration can change results in ways this two-location example does not capture.

### Occurrence and Aggregate Exceedance

For an annual **occurrence exceedance** measure, take each year's largest event and count the years in which it exceeds a threshold. For **aggregate exceedance**, sum all events in each year first. The [CAS Syllabus Committee's 2021 clarification](https://www.casact.org/sites/default/files/2021-05/8_Grossi_Kunreuther_Errata_2021.pdf) distinguishes these annual measures from the severity of a single event. At a £200,000 threshold and a strict greater-than test, two of five annual maxima exceed it, versus three of five annual sums: 40% and 60% respectively. With a greater-than-or-equal test, both counts are three of five, or 60%. The difference at the boundary is intentional: year 4's maximum equals the threshold but its sum exceeds it.

Include the zero-event year in the five-year denominator. At a zero threshold, four annual sums are strictly positive but all five are at least zero. These proportions describe this small, equally weighted teaching catalogue; they are not reliable estimates of real-world annual probabilities or return periods. A larger simulated catalogue can have sampling error, and changing the event generation, exposure, vulnerability or terms changes the answer. A reciprocal probability, even when meaningful under an appropriate model, is an average frequency interpretation rather than a schedule of guaranteed events.

![Strict exceedance for five equally weighted years: at £200,000 the occurrence proportion is 40% and the aggregate proportion is 60%; the curves coincide below that threshold.](figures/exceedance.png){width=100%}

The step plot uses strict exceedance: a point at a threshold shows the proportion strictly above it. The difference at £200,000 arises because one year has two £200,000 events. The tabulated values below also show the inclusive convention and the higher-value scenario.

The following step tables give every distinct annual maximum or aggregate loss in either scenario and compare the baseline with the 10% higher insured-value scenario developed next. Each entry is a count out of five equally weighted years, not a count of events; divide by five for the empirical proportion. Occurrence uses the annual maximum and aggregate uses the annual sum. The two comparisons are shown separately so ties cannot be silently assigned to one side of the threshold.

Strict exceedance (greater than):

| Threshold (£000) | Base occurrence | Base aggregate | Higher occurrence | Higher aggregate |
|---:|---:|---:|---:|---:|
| 0 | 4 | 4 | 4 | 4 |
| 100 | 3 | 3 | 4 | 4 |
| 110 | 3 | 3 | 3 | 3 |
| 200 | 2 | 3 | 3 | 3 |
| 220 | 2 | 3 | 2 | 3 |
| 250 | 1 | 2 | 2 | 3 |
| 275 | 1 | 2 | 1 | 2 |
| 300 | 0 | 1 | 1 | 2 |
| 330 | 0 | 1 | 0 | 1 |
| 400 | 0 | 0 | 0 | 1 |
| 440 | 0 | 0 | 0 | 0 |

Inclusive comparison (greater than or equal to):

| Threshold (£000) | Base occurrence | Base aggregate | Higher occurrence | Higher aggregate |
|---:|---:|---:|---:|---:|
| 0 | 5 | 5 | 5 | 5 |
| 100 | 4 | 4 | 4 | 4 |
| 110 | 3 | 3 | 4 | 4 |
| 200 | 3 | 3 | 3 | 3 |
| 220 | 2 | 3 | 3 | 3 |
| 250 | 2 | 3 | 2 | 3 |
| 275 | 1 | 2 | 2 | 3 |
| 300 | 1 | 2 | 1 | 2 |
| 330 | 0 | 1 | 1 | 2 |
| 400 | 0 | 1 | 0 | 1 |
| 440 | 0 | 0 | 0 | 1 |


For example, above £300,000 the baseline has no annual maximum and one annual aggregate exceeding the threshold; the higher-value scenario has one and two respectively. At exactly £300,000 the baseline includes its tied event only under the inclusive comparison. Between these ordered breakpoints the strict and inclusive proportions remain constant; beyond the largest breakpoint they are zero. The tables give the complete finite-catalogue steps, not a fitted curve or a probability assigned to unobserved events. Event losses are rounded to eight decimal places in £000 before threshold comparisons to avoid floating-point tie errors; this does not change any stated event loss.

### Climate, Exposure and Changing Vulnerability

A changing climate can alter a weather peril, but changes in insured loss need not come from hazard alone. For a fictional coastal property book, compare three questions: has storm or flood intensity changed at the locations, have more or more valuable properties entered exposed areas, and have construction or mitigation measures changed the damage expected at a given intensity? Policy limits, deductibles and exclusions then determine the insured share. Rising claim costs cannot be attributed to climate solely because the latest loss is larger: property values, portfolio mix, repair costs and adaptation may also have changed. The [IAIS and BIS discussion of reinsurance and the climate protection gap](https://www.iais.org/uploads/2025/03/FSI-Insights-65-Mind-the-climate-related-protection-gap-reinsurance-pricing-and-underwriting-considerations.pdf) separates hazard, exposure and vulnerability in this way.

For pricing, check location, insured values and terms at the date they apply, compare historical experience on a consistent exposure and price basis, and test alternative future hazard and vulnerability assumptions. For reserving, distinguish changes to the cost and settlement of events that have already occurred from assumptions about future events; applying a future-event frequency change directly to an old claim would mix the two questions. Reinsurance decisions then test how the revised gross event loss reaches each layer and whether the counterparty and contract respond. Liquidity analysis asks when the insurer must pay and when the recovery is actually collected. A scenario is a conditional decision test, not a forecast or a probability: model structure, limited local observations and the future rate of adaptation remain uncertain. The [IAIS climate-risk application paper](https://www.iais.org/uploads/2025/04/Application-Paper-on-the-supervision-of-climate-related-risks-in-the-insurance-sector.pdf) discusses incorporating climate risk into underwriting; it does not prescribe a single portfolio-specific result.

### An Omitted Peril and Catalogue Uncertainty

The event catalogue can be wrong before any arithmetic begins. Hazard describes where, when and how often damaging events may occur and their intensity; exposure locates and characterises insured assets, while vulnerability relates intensity to damage for those assets. A portfolio clustered in one flood plain can have correlated losses even if its aggregate value equals that of a geographically dispersed book. Uncertain local hazard frequency, outdated locations and different building response each affect the estimated annual distribution; a single aggregate susceptibility cannot distinguish them. The original catalogue deliberately leaves those mechanisms stipulated rather than estimated.

Suppose a review identifies an omitted peril and, solely as a correction exercise, adds a separate £150,000 event to year 2. This changes that year from one £100,000 event to £100,000 and £150,000. Applying the same occurrence layer to each, year 2 gross rises from £100,000 to £250,000 and ceded from zero to £50,000; all other years remain unchanged. Mean annual gross rises from £210,000 to £240,000 and mean ceded from £100,000 to £110,000. Holding the ordinary loss, treaty cost, expense load and 1,000 policy-years fixed, both the gross and net indications become approximately £792.86 per policy-year. This is a new scenario, not a reconstruction of actual experience or a validated correction for every missing peril.

At the strict £200,000 threshold, annual aggregate exceedance increases from three of five years to four, while occurrence exceedance remains two of five: the added event changes a year sum but its largest individual loss remains below the threshold. This illustrates how frequency and co-occurrence can affect an annual aggregate without creating a larger individual event. Reassess event definitions, dependence, susceptibility and policy and treaty terms before interpreting the change. The added event's assigned year and loss are assumptions, not a frequency estimate.

The complete step comparison for the original and omitted-peril catalogues uses the union of their distinct annual maxima and annual sums. Entries are counts out of five years; divide by five to obtain the proportion. The zero-event year remains in the denominator. Between adjacent listed breakpoints the count is constant, and beyond £400,000 it is zero. These are finite-catalogue steps, not an extrapolation to unobserved losses.

Strict exceedance (greater than):

| Threshold (£000) | Base occurrence | Base aggregate | Revised occurrence | Revised aggregate |
|---:|---:|---:|---:|---:|
| 0 | 4 | 4 | 4 | 4 |
| 100 | 3 | 3 | 4 | 4 |
| 150 | 3 | 3 | 3 | 4 |
| 200 | 2 | 3 | 2 | 4 |
| 250 | 1 | 2 | 1 | 2 |
| 300 | 0 | 1 | 0 | 1 |
| 400 | 0 | 0 | 0 | 0 |

Inclusive comparison (greater than or equal to):

| Threshold (£000) | Base occurrence | Base aggregate | Revised occurrence | Revised aggregate |
|---:|---:|---:|---:|---:|
| 0 | 5 | 5 | 5 | 5 |
| 100 | 4 | 4 | 4 | 4 |
| 150 | 3 | 3 | 4 | 4 |
| 200 | 3 | 3 | 3 | 4 |
| 250 | 2 | 3 | 2 | 4 |
| 300 | 1 | 2 | 1 | 2 |
| 400 | 0 | 1 | 0 | 1 |

For example, the new year-2 maximum is exactly £150,000: it changes the strict occurrence count at £100,000 but only the inclusive occurrence count at £150,000. Its new £250,000 annual sum changes the strict aggregate count at £200,000 and the inclusive count at £250,000. Neither catalogue gains a loss above £300,000 as an annual maximum. This comparison does not imply a measured increase in real-world event frequency.

A finite set also creates statistical uncertainty if it is treated as a sample. As a *separate hypothetical*, if five independent identically distributed annual outcomes had been sampled from a stable population and three exceeded a fixed threshold, a 95% Wilson binomial interval would be approximately 23.1% to 88.2%. The [NIST discussion of binomial confidence intervals](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm) explains the Wilson construction. Under the assumed sampling model, the procedure is designed for approximately 95% repeated-sample coverage; this does not mean there is a 95% probability that a fixed unknown parameter is inside this particular interval. Its width warns against reading 3/5 as a precise probability. This catalogue was stipulated rather than sampled, so that interval is not a confidence interval for the case or a statement about a real peril. Independence, stationarity, exposure and model error need separate examination; increasing simulation runs cannot remove structural model bias.

A real qualitative illustration is [FEMA's 6 September 2017 notice on the National Flood Insurance Program's response to Tropical Storm Harvey in Louisiana](https://www.fema.gov/print/pdf/node/314605). FEMA described temporary advances before an adjuster visit and a modified initial proof-of-loss process, with advances deducted from final settlement. The notice was checked through its indexed PDF text; direct opening was unreliable. This primary historical notice illustrates why a catastrophe can change both payment timing and claim-handling procedures, and why an old development pattern may need review. It does not supply an event-loss distribution, validate the synthetic figures or establish current policy terms.

### Reproducing the Omitted-Peril Comparison

The first stage compares the base catalogue with a revised catalogue containing an additional peril, retaining empty years, and illustrates a sampling interval. Its assumptions and hand targets do not calibrate a catastrophe model. The complete standalone scripts also contain the later, separate financial-decision stage.

**Python:**

```{.python #model-risk-python}
"""Synthetic omitted-peril and updated-cohort examples; £000 unless noted."""
# Changing the event catalogue changes the distribution even if the treaty stays fixed.

from math import sqrt, isclose

import pandas as pd

def recovery(x):
    return min(max(x - 100, 0), 150)

base = pd.DataFrame({'year': [2, 3, 4, 4, 5],
                     'loss': [100, 300, 200, 200, 250]})
# Add a separate £150k omitted-peril event to year 2; retain the other events.
revised = pd.concat([base, pd.DataFrame({'year': [2], 'loss': [150]})],
                    ignore_index=True)

def summary(events):
    events = events.assign(ceded=(events['loss'] - 100).clip(lower=0, upper=150))
    return (events.groupby('year').agg(gross=('loss', 'sum'),
            ceded=('ceded', 'sum'), maximum=('loss', 'max'))
            .reindex(range(1, 6), fill_value=0))

base_annual = summary(base)

revised_annual = summary(revised)

print('Base annual catalogue (£000):')
print(base_annual)
print('Revised annual catalogue (£000):')
print(revised_annual)
print('Year 2 gross and ceded change (£000):')
print(revised_annual.loc[2, ['gross', 'ceded']] -
      base_annual.loc[2, ['gross', 'ceded']])

# Count each threshold on a named row, retaining both catalogue versions.
thresholds = [0, 100, 150, 200, 250, 300, 400]

def counts(values, inclusive=False):
    return [sum(x >= t if inclusive else x > t for x in values) for t in thresholds]

comparison = pd.DataFrame({"threshold": thresholds})
for label, annual in [("base", base_annual), ("revised", revised_annual)]:
    for measure, column in [("occurrence", "maximum"), ("aggregate", "gross")]:
        comparison[f"{label}_{measure}_strict"] = counts(annual[column])
        comparison[f"{label}_{measure}_inclusive"] = counts(annual[column], True)

proportions = comparison.set_index("threshold") / len(base_annual)
print("Exceedance proportions:\n", proportions.to_string())
print("Exceedance counts by threshold (£000):")
print(comparison.to_string(index=False))

pricing = pd.DataFrame([
    base_annual[["gross", "ceded"]].mean(),
    revised_annual[["gross", "ceded"]].mean(),
], index=["base", "revised"])
pricing["retained"] = pricing.gross - pricing.ceded
ordinary_allowance, treaty_cost, loss_share = 315, 110, .70
pricing["gross_rate"] = (ordinary_allowance + pricing.gross) / loss_share
pricing["net_rate"] = (ordinary_allowance + pricing.retained + treaty_cost) / loss_share
print("Annual means (£000) and prices (£ per policy-year):\n", pricing)

# Wilson interval for a hypothetical iid Bernoulli sample: k=3, n=5, z=1.96.
n = 5
k = 3
z = 1.96
p = k / n
centre = (p + z*z / (2*n)) / (1 + z*z/n)
half = z * sqrt(p*(1-p)/n + z*z/(4*n*n)) / (1 + z*z/n)

interval = (centre - half, centre + half)
print("Wilson centre, half-width and interval:", centre, half, interval)
assert .230 < centre-half < .232 and .882 < centre+half < .883

```

**R:**

```{.r #model-risk-r}
# Synthetic omitted-peril and updated-cohort examples; £000 unless noted.

# Changing the event catalogue changes the distribution even if the treaty stays
# fixed.

library(dplyr)
library(tidyr)
library(tibble)
recovery <- function(x) pmin(pmax(x - 100, 0), 150)
base <- tibble(year = c(2, 3, 4, 4, 5), loss = c(100, 300, 200, 200, 250))
# Add a peril to an existing year, preserving the rest of the catalogue.
revised <- bind_rows(base, tibble(year = 2, loss = 150))
summary_years <- function(events) {
  events |>
    mutate(ceded = recovery(loss)) |>
    group_by(year) |>
    summarise(
      maximum = max(loss), gross = sum(loss), ceded = sum(ceded),
      .groups = "drop"
    ) |>
    complete(year = 1:5, fill = list(maximum = 0, gross = 0, ceded = 0))
}
b <- summary_years(base)
r <- summary_years(revised)

print("Base annual catalogue (£000):")
print(b)
print("Revised annual catalogue (£000):")
print(r)
print("Year 2 gross and ceded values before and after the omitted peril:")
print(bind_rows(
  base = filter(b, year == 2), revised = filter(r, year == 2),
  .id = "scenario"
))

# Count each threshold on a named row for each catalogue.
thresholds <- c(0, 100, 150, 200, 250, 300, 400)
counts <- function(values, inclusive = FALSE) {
  vapply(thresholds, function(t) {
    sum(if (inclusive) values >= t else values > t)
  }, numeric(1))
}
comparison <- tibble(
  threshold = thresholds,
  base_occurrence_strict = counts(b$maximum),
  base_aggregate_strict = counts(b$gross),
  revised_occurrence_strict = counts(r$maximum),
  revised_aggregate_strict = counts(r$gross),
  base_occurrence_inclusive = counts(b$maximum, TRUE),
  base_aggregate_inclusive = counts(b$gross, TRUE),
  revised_occurrence_inclusive = counts(r$maximum, TRUE),
  revised_aggregate_inclusive = counts(r$gross, TRUE)
)
print("Exceedance counts by threshold (£000):")
print(comparison, width = Inf)
proportions <- comparison |> mutate(across(-threshold, ~ .x / nrow(b)))
print(proportions, width = Inf)
ordinary_allowance <- 315
treaty_cost <- 110
loss_share <- .70
pricing <- bind_rows(base = b, revised = r, .id = "scenario") |>
  summarise(gross = mean(gross), ceded = mean(ceded), .by = scenario) |>
  mutate(retained = gross - ceded, gross_rate = (ordinary_allowance + gross) / loss_share,
         net_rate = (ordinary_allowance + retained + treaty_cost) / loss_share)
print(pricing, width = Inf)

# Wilson interval for a hypothetical iid Bernoulli sample: k=3, n=5, z=1.96.
n <- 5
k <- 3
z <- 1.96
p <- k / n
centre <- (p + z^2 / (2 * n)) / (1 + z^2 / n)
half <- z * sqrt(p * (1 - p) / n + z^2 / (4 * n^2)) / (1 + z^2 / n)

interval <- c(centre - half, centre + half)
print(list(centre = centre, half_width = half, interval = interval))
stopifnot(centre - half > .230, centre - half < .232, centre + half > .882,
          centre + half < .883)

```

### Check a Model Before Using Its Output

Start with the intended decision. A model suitable for comparing two ordinary-loss assumptions may not contain the data or dependence needed to estimate a catastrophe tail. **Implementation verification** asks whether the calculation follows its specification: for example, does a loss at the attachment produce zero recovery and does the policy limit bind? The assertions in this primer test such properties. **Input checks** ask whether exposure, dates, policy terms and claims reconcile to authoritative records. Neither proves that the underlying assumptions describe the world.

**Output validation** compares predictions with suitable independent evidence and investigates discrepancies. Suppose a model predicted 10 claims in each of three comparable periods, while the actual counts were 8, 10 and 12 on matched exposure and claim definitions. Both totals are 30, so an aggregate-only reconciliation looks perfect. Actual minus predicted is −2, 0 and +2; their absolute differences sum to 4. The pattern warrants investigation of a changing mix, reporting delay, trend or chance before relying on a stable-period assumption. A fictional model owner records the data vintage, checks the denominator and dates with claims and underwriting, and pauses the proposed automatic use until the discrepancy is explained or a limitation and monitoring decision are accepted. There are only three invented observations here: the pattern does not establish a trend, quantify predictive accuracy or validate rare-event tails.

A genuine validation plan states the purpose and the proposed decision first, then checks implementation, data, assumptions and outputs separately. It may compare with hold-out data not used to fit the model, perform sensitivity and stress tests, reconcile changes against a prior model version, and examine whether dependencies and omitted perils matter. Historical outcomes are informative only when the modelled exposure, terms and time period match them; a short record may contain no relevant severe event. More simulations reduce Monte Carlo noise under the chosen model but cannot repair missing perils, biased exposure or an incorrect vulnerability relationship. Document who can approve use, unresolved limitations and when new evidence triggers review. US [ASOP 56, *Modeling*](https://www.actuarialstandardsboard.org/asops/modeling-3/) discusses purpose, model testing and output validation in its professional scope; it is not a universal legal rule or a guarantee of prediction.

### Carry the Change into Price and Retained Stress

The baseline mean gross catastrophe loss is £210,000 per year and mean ceded recovery is £100,000. These are the prospective allowances used in the pricing bridge: adding the £315,000 ordinary expected loss and applying the stated load gives £750 gross per policy-year; subtracting recovery and adding the £110,000 treaty cost gives approximately £764.29 net. The historical occurrence was removed from the historical basis before the prospective allowance was added. Neither the future event set nor the future premium is an additional past-claims reserve.

Now increase only the insured-value proxy by 10%, leaving intensity, susceptibility, event years, treaty terms, ordinary loss, treaty cost, exposure and expense assumptions fixed. The gross annual losses become £0, £110,000, £330,000, £440,000 and £275,000; per-event application changes annual ceded recoveries to £0, £10,000, £150,000, £240,000 and £150,000. The mean gross allowance rises to £231,000 and mean ceded to £110,000. Under the unchanged pricing assumptions, both the gross and net indications become £780 per policy-year. In practice treaty cost, deductibles, limits and exposure mix could change too; holding them fixed isolates this one input rather than forecasting the revised price.

For this finite set, the highest annual net catastrophe loss remains £200,000. The baseline mean net catastrophe loss is £110,000, so the increment above that mean is £90,000; after the value increase, the mean is £121,000 and the increment is £79,000. This is a comparison of annual retained event losses, not a regulatory capital requirement or a probability-based capital model. If a later cash scenario already funds the mean future net catastrophe loss, adding the full stress on top of it would double count that mean: use the increment for that specific scenario and state all other cash flows and timing separately.

The standalone programmes reproduce the table, threshold counts, treaty edge cases and value sensitivity. Losses are in £000; the two rate outputs are pounds per policy-year because the case uses 1,000 policy-years. The assertions use hand-derived annual vectors and layer boundary values, with numerical tolerance for the sensitivity. They test this toy transformation and do not validate the assumptions.

For the next case using these results, continue to [compound risk, credibility and layer pricing](#compound-risk-credibility-and-layer-pricing); return here to run the event-year calculations.

The event table gives each loss a year; the programme applies the occurrence treaty to each event before grouping gross, ceded and retained amounts by year. The printed annual rows include the empty first year. Compare the fourth-year recovery with applying the layer once to the annual total, then read the exceedance counts and illustrative gross and net quantiles. The five years are an illustrative catalogue, not fitted probabilities.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<10\baselineskip\newpage\fi
```

**Python:**

```{.python #catastrophe-python}
"""Synthetic event years; monetary inputs and results in £000 unless noted."""
# Apply the occurrence treaty to each event before summing losses within a year.

from math import ceil, isclose

import pandas as pd

retention, limit = 100, 150
intensity = .5

def recovery(loss):
    if loss < 0:
        raise ValueError('loss cannot be negative')
    return min(max(loss - retention, 0), limit)

def catalogue(value):
    if value < 0:
        raise ValueError('insured value cannot be negative')
    events = pd.DataFrame({'year': [2, 3, 4, 4, 5],
                           'susceptibility': [.2, .6, .4, .4, .5]})
    events['gross'] = (value * intensity * events['susceptibility']).round(8)
    return events

def calculate(value):
    events = catalogue(value)
    events["ceded"] = events.gross.map(recovery)
    annual = (events.groupby("year").agg(gross=("gross", "sum"),
              ceded=("ceded", "sum"), maximum=("gross", "max"))
              .reindex(range(1, 6), fill_value=0))
    annual["net"] = annual["gross"] - annual["ceded"]
    mean_gross, mean_ceded, mean_net = annual[["gross", "ceded", "net"]].mean()
    gross_rate = (315 + mean_gross) / .70
    net_rate = (315 + mean_net + 110) / .70
    maximum_net = annual.net.max()
    return {"events": events, "annual": annual, "mean_gross": mean_gross,
            "mean_ceded": mean_ceded, "mean_net": mean_net,
            "maximum_net": maximum_net, "increment": maximum_net - mean_net,
            "gross_rate": gross_rate, "net_rate": net_rate}

location_values = pd.Series({"A": 600, "B": 400})
portfolio_value = location_values.sum()
base = calculate(portfolio_value)
first_share = intensity * base["events"].loc[base["events"].year == 2, "susceptibility"].item()
location_losses = location_values * first_share
print("Damage share, location losses and events (£000):",
      first_share, location_losses, base["events"])
assert isclose(location_losses.sum(), base["annual"].loc[2, "gross"], abs_tol=1e-8)

# Inspect the annual outcomes before comparing thresholds.

print('Base annual gross, ceded and net losses (£000):')
print(base['annual'])
higher = calculate(portfolio_value * 1.10)

# Hand-counted steps: counts out of five years, including the zero-event year.
# Strict exceedance excludes equality; inclusive counts include it.
thresholds = [0, 100, 110, 200, 220, 250, 275, 300, 330, 400, 440]

def steps(values, inclusive=False):
    return [sum(x >= t if inclusive else x > t for x in values) for t in thresholds]

print('thresholds (£000):', thresholds)
for label, scenario in [('base', base), ('higher', higher)]:
    annual = scenario["annual"]
    proportions = pd.DataFrame({
        "threshold": thresholds,
        "occurrence": steps(annual.maximum),
        "aggregate": steps(annual.gross),
    })
    proportions[["occurrence", "aggregate"]] /= len(annual)
    print(label, "strict proportions:", proportions.to_string(index=False))
    proportions["occurrence"] = steps(annual.maximum, True)
    proportions["aggregate"] = steps(annual.gross, True)
    proportions[["occurrence", "aggregate"]] /= len(annual)
    print(label, "inclusive proportions:", proportions.to_string(index=False))
    print(label, 'strict occurrence/aggregate:',
          steps(scenario["annual"]["maximum"]),
          steps(scenario["annual"]["gross"]))
    print(label, 'inclusive occurrence/aggregate:',
          steps(scenario["annual"]["maximum"], True),
          steps(scenario["annual"]["gross"], True))

print('gross/net rate (£ per policy-year):',
      [base[name] for name in ("gross_rate", "net_rate")])
print('higher-value gross, ceded, net annual:', higher["annual"][["gross", "ceded", "net"]])
print('higher-value gross/net rate (£ per policy-year):',
      [higher[name] for name in ("gross_rate", "net_rate")])

# The fourth ordered value is the nearest-rank 80% quantile for five equally weighted years.
gross_ranks = sorted(base["annual"]["gross"])
net_ranks = sorted(base["annual"]["net"])
rank = ceil(.8 * len(gross_ranks))
gross_q = gross_ranks[rank - 1]
net_q = net_ranks[rank - 1]
top_means = {"gross": sum(gross_ranks[rank:]) / (len(gross_ranks) - rank),
             "net": sum(net_ranks[rank:]) / (len(net_ranks) - rank)}
print("Ranks and top-fifth means (£000):", gross_ranks, net_ranks, top_means)
wrong_recovery = recovery(base["annual"].loc[4, "gross"])
print("Incorrect annual recovery (£000):", wrong_recovery)
for case in (base, higher):
    print("Means, maximum and increment (£000):",
          {name: case[name] for name in ("mean_gross", "mean_ceded", "mean_net",
                                         "maximum_net", "increment")})

gross_excess = gross_q - base['annual']['gross'].mean()
net_excess = net_q - base['annual']['net'].mean()
print('80% gross/net quantile and excess over mean:',
      gross_q, net_q, gross_excess, net_excess)

# Compare two buffers against the same funded mean, in £000.
annual = base["annual"]
funded = annual.net.mean() + 35
required = net_q - annual.net.mean()
gap = max(net_q - funded, 0)
worst_gap = annual.net.max() - (annual.net.mean() + required)
print("Funded, quantile gap, required buffer and revised worst gap (£000):",
      funded, gap, required, worst_gap)

# Verify event, annual, exceedance and quantile results against hand values.
occ, agg = base["annual"]["maximum"], base["annual"]["gross"]

assert base['events']['gross'].tolist() == [100, 300, 200, 200, 250]
assert base['annual'].loc[1, 'gross'] == 0  # zero-event year
assert base['events'].loc[base['events']['year'] == 4, 'gross'].tolist() == [200, 200]
assert base["annual"]["gross"].tolist() == [0, 100, 300, 400, 250]
assert base["annual"]["ceded"].tolist() == [0, 0, 150, 200, 150]
assert base["annual"]["net"].tolist() == [0, 100, 150, 200, 100]
assert base["annual"]["maximum"].tolist() == [0, 100, 300, 200, 250]
assert [recovery(x) for x in (50, 100, 200, 250, 300)] == [0, 0, 100, 150, 150]
# Applying the layer once to an annual sum is wrong for this treaty.
assert recovery(base['annual'].loc[4, 'gross']) == 150
assert base['annual'].loc[4, 'ceded'] == 200
assert sum(x > 200 for x in occ) == 2 and sum(x > 200 for x in agg) == 3
assert sum(x >= 200 for x in occ) == 3 and sum(x >= 200 for x in agg) == 3
assert sum(x > 0 for x in agg) == 4 and sum(x >= 0 for x in agg) == 5
assert isclose(base["gross_rate"], 750) and isclose(base["net_rate"], 5350 / 7)
assert max(base["annual"]["net"]) == 200
assert max(base["annual"]["net"]) - sum(base["annual"]["net"]) / 5 == 90
assert all(isclose(a, b) for a, b in zip(higher["annual"]["gross"], [0, 110, 330, 440, 275]))
assert all(isclose(a, b) for a, b in zip(higher["annual"]["ceded"], [0, 10, 150, 240, 150]))
assert isclose(higher["gross_rate"], 780) and isclose(higher["net_rate"], 780)
assert isclose(max(higher["annual"]["net"]), 200)
assert isclose(max(higher["annual"]["net"]) -
               sum(higher["annual"]["net"]) / 5, 79)
assert steps(base["annual"]["maximum"]) == [4, 3, 3, 2, 2, 1, 1, 0, 0, 0, 0]
assert steps(base["annual"]["gross"]) == [4, 3, 3, 3, 3, 2, 2, 1, 1, 0, 0]
assert steps(base["annual"]["maximum"], True) == [5, 4, 3, 3, 2, 2, 1, 1, 0, 0, 0]
assert steps(base["annual"]["gross"], True) == [5, 4, 3, 3, 3, 3, 2, 2, 1, 1, 0]
assert steps(higher["annual"]["maximum"]) == [4, 4, 3, 3, 2, 2, 1, 1, 0, 0, 0]
assert steps(higher["annual"]["gross"]) == [4, 4, 3, 3, 3, 3, 2, 2, 1, 1, 0]
assert steps(higher["annual"]["maximum"], True) == [5, 4, 4, 3, 3, 2, 2, 1, 1, 0, 0]
assert steps(higher["annual"]["gross"], True) == [5, 4, 4, 3, 3, 3, 3, 2, 2, 1, 1]
assert (gross_q, net_q) == (300, 150)
assert (gross_q - sum(base["annual"]["gross"]) / 5,
        net_q - sum(base["annual"]["net"]) / 5) == (90, 40)

assert (funded, gap, required, worst_gap) == (145, 5, 40, 50)
assert (annual.gross.max(), annual.net.max()) == (400, 200)
```

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<8\baselineskip\newpage\fi
```

**R:**

```{.r #catastrophe-r}
# Synthetic event years; monetary inputs and results in £000 unless noted.

# Apply the occurrence treaty to each event before summing losses within a year.

library(dplyr)
library(tidyr)
library(tibble)
retention <- 100
limit <- 150
intensity <- .5
recovery <- function(loss) {
  if (any(loss < 0)) stop("loss cannot be negative")
  pmin(pmax(loss - retention, 0), limit)
}

calculate <- function(value) {
  events <- tibble(
    year = c(2, 3, 4, 4, 5),
    susceptibility = c(.2, .6, .4, .4, .5)
  ) |>
    mutate(
      gross = round(value * intensity * susceptibility, 8),
      ceded = recovery(gross)
    )
  annual <- events |>
    group_by(year) |>
    summarise(
      maximum = max(gross), gross = sum(gross),
      ceded = sum(ceded), .groups = "drop"
    ) |>
    complete(year = 1:5, fill = list(gross = 0, ceded = 0, maximum = 0)) |>
    mutate(net = gross - ceded)
  list(events = events, annual = annual)
}
location_values <- c(A = 600, B = 400)
portfolio_value <- sum(location_values)
base_case <- calculate(portfolio_value)
base <- base_case$annual
first_share <- intensity * base_case$events$susceptibility[base_case$events$year == 2]
location_losses <- location_values * first_share
print(list(share = first_share, losses = location_losses, events = base_case$events))
stopifnot(abs(sum(location_losses) - base$gross[base$year == 2]) < 1e-8)

# Inspect the annual outcomes before comparing thresholds.

print("Base annual gross, ceded and net losses (£000):")
print(base)

higher_case <- calculate(portfolio_value * 1.10)
higher <- higher_case$annual

# Hand-counted steps: counts out of five years, including the zero-event year.
# Strict exceedance excludes equality; inclusive counts include it.
thresholds <- c(0, 100, 110, 200, 220, 250, 275, 300, 330, 400, 440)
steps <- function(values, inclusive = FALSE) {
  vapply(thresholds, function(t) {
    sum(if (inclusive) values >= t else values > t)
  }, numeric(1))
}

# Keep each threshold beside its counts so comparisons survive reordering.
exceedance <- tibble(threshold = thresholds) |>
  mutate(
    base_occurrence = steps(base$maximum),
    base_aggregate = steps(base$gross),
    higher_occurrence = steps(higher$maximum),
    higher_aggregate = steps(higher$gross)
  )
print(exceedance, n = Inf, width = Inf)
proportions <- exceedance |> mutate(across(-threshold, ~ .x / nrow(base)))
print(proportions, n = Inf, width = Inf)
inclusive_proportions <- tibble(
  threshold = thresholds,
  base_occurrence = steps(base$maximum, TRUE), base_aggregate = steps(base$gross, TRUE),
  higher_occurrence = steps(higher$maximum, TRUE), higher_aggregate = steps(higher$gross, TRUE)
) |> mutate(across(-threshold, ~ .x / nrow(base)))
print(inclusive_proportions, n = Inf, width = Inf)

print(higher)
print(higher_case$events)
summary_results <- bind_rows(base = base, higher = higher, .id = "scenario") |>
  summarise(mean_gross = mean(gross), mean_ceded = mean(ceded),
            mean_net = mean(net), maximum_net = max(net), .by = scenario) |>
  mutate(increment = maximum_net - mean_net,
         gross_rate = (315 + mean_gross) / .70,
         net_rate = (315 + mean_net + 110) / .70)
print(summary_results, width = Inf)
wrong_recovery <- recovery(base$gross[base$year == 4])
print(wrong_recovery)

# The fourth ordered value is the nearest-rank 80% quantile for five equally
# weighted years.
gross_ranks <- sort(base$gross)
net_ranks <- sort(base$net)
rank <- ceiling(.8 * nrow(base))
gross_q <- gross_ranks[rank]
net_q <- net_ranks[rank]
top_means <- c(gross = mean(tail(gross_ranks, nrow(base) - rank)),
               net = mean(tail(net_ranks, nrow(base) - rank)))
print(list(gross_ranks = gross_ranks, net_ranks = net_ranks, top_means = top_means))

gross_excess <- gross_q - mean(base$gross)
net_excess <- net_q - mean(base$net)
print(list(
  gross_q = gross_q, net_q = net_q,
  gross_excess = gross_excess, net_excess = net_excess
))

print(list(
  inclusive_occurrence = steps(base$maximum, TRUE),
  inclusive_aggregate = steps(base$gross, TRUE),
  higher_inclusive_occurrence = steps(higher$maximum, TRUE),
  higher_inclusive_aggregate = steps(higher$gross, TRUE),
  higher_gross_rate = (315 + mean(higher$gross)) / .70,
  higher_net_rate = (315 + mean(higher$net) + 110) / .70,
  gross_rate = (315 + mean(base$gross)) / .70,
  net_rate = (315 + mean(base$net) + 110) / .70
))

# Compare two buffers against the same funded mean, in £000.
funded <- mean(base$net) + 35
required <- net_q - mean(base$net)
gap <- max(net_q - funded, 0)
worst_gap <- max(base$net) - (mean(base$net) + required)
print(list(funded = funded, quantile_gap = gap, required_buffer = required,
           revised_worst_gap = worst_gap))

# Verify annual outcomes, treaty recovery, exceedance and quantile hand values.
stopifnot(
  all(base$gross == c(0, 100, 300, 400, 250)), all(base$ceded == c(
    0, 0, 150, 200, 150
  )),
  all(base$net == c(0, 100, 150, 200, 100)), all(base$maximum == c(
    0, 100, 300, 200, 250
  )),
  all(recovery(c(50, 100, 200, 250, 300)) == c(0, 0, 100, 150, 150))
)

stopifnot(
  recovery(base |> filter(year == 4) |> pull(gross)) == 150,
  (base |> filter(year == 4) |> pull(ceded)) == 200
)

stopifnot(
  sum(base$maximum > 200) == 2, sum(base$gross > 200) == 3,
  sum(base$maximum >= 200) == 3, sum(base$gross >= 200) == 3,
  sum(base$gross > 0) == 4, sum(base$gross >= 0) == 5
)

stopifnot(
  abs(((315 + mean(base$gross)) / .70) - 750) < 1e-8,
  abs(((315 + mean(base$net) + 110) / .70) - 5350 / 7) < 1e-8,
  max(base$net) == 200, max(base$net) - mean(base$net) == 90
)

stopifnot(
  all(abs(higher$gross - c(0, 110, 330, 440, 275)) < 1e-8),
  all(abs(higher$ceded - c(0, 10, 150, 240, 150)) < 1e-8),
  abs(((315 + mean(higher$gross)) / .70) - 780) < 1e-8,
  abs(((315 + mean(higher$net) + 110) / .70) - 780) < 1e-8,
  abs(max(higher$net) - 200) < 1e-8,
  abs(max(higher$net) - mean(higher$net) - 79) < 1e-8
)

stopifnot(
  all(steps(base$maximum) == c(4, 3, 3, 2, 2, 1, 1, 0, 0, 0, 0)),
  all(steps(base$gross) == c(4, 3, 3, 3, 3, 2, 2, 1, 1, 0, 0)),
  all(steps(base$maximum, TRUE) == c(5, 4, 3, 3, 2, 2, 1, 1, 0, 0, 0)),
  all(steps(base$gross, TRUE) == c(5, 4, 3, 3, 3, 3, 2, 2, 1, 1, 0)),
  all(steps(higher$maximum) == c(4, 4, 3, 3, 2, 2, 1, 1, 0, 0, 0)),
  all(steps(higher$gross) == c(4, 4, 3, 3, 3, 3, 2, 2, 1, 1, 0)),
  all(steps(higher$maximum, TRUE) == c(5, 4, 4, 3, 3, 2, 2, 1, 1, 0, 0)),
  all(steps(higher$gross, TRUE) == c(5, 4, 4, 3, 3, 3, 3, 2, 2, 1, 1))
)

stopifnot(
  all(top_means == c(400, 200)), gross_q == 300, net_q == 150,
  gross_q - mean(base$gross) == 90, net_q - mean(base$net) == 40
)

stopifnot(
  funded == 145, required == 40, gap == 5, worst_gap == 50,
  max(base$gross) == 400, max(base$net) == 200
)
```

## Compound Risk, Credibility and Layer Pricing

The `syllabus_foundations` scripts develop three earlier ideas in sequence. Run the [compound loss](#syllabus-foundations-python), [credibility](#syllabus-foundations-credibility-python) and [layer pricing](#syllabus-foundations-layer-python) stages in order, or run the complete script in your chosen language. Each stage follows its explanation. The selected sample and base frequency have names so that changing an observation count or a frequency keeps the same scenario in the calculation. The separate sampling example uses its own script.

### Annual Compound Loss

The earlier finite distribution established how a mean and a tail answer different questions. Now suppose the number of claims in one year is Poisson with mean two, and each claim independently costs either £100 or £300 with equal probability. Assume the amounts are independent of the count. Expected severity is £200, so expected annual loss is 2 × £200 = £400. The probability of no claim is exp(−2), approximately 13.5%.

Write X for one claim amount in pounds. Its **second moment** E[X²] is the average squared amount, (100² + 300²)/2 = 50,000 in squared pounds. Subtract the squared mean to get the severity variance, 50,000 − 200² = 10,000. Two sources of variation enter the annual total.

- With a fixed count of k independent claims, the variance is k × 10,000. Averaging over counts gives 2 × 10,000 = 20,000.
- The expected total for k claims is 200 × k. A Poisson count has variance equal to its mean, here two, so variation in the count adds 200² × 2 = 80,000.

The total variance is 100,000 in squared pounds. This explains why multiplying the mean count by E[X²] works for this Poisson model. A different count variance would change the second contribution.

Simulating 100,000 years checks the calculation under the stipulated distributions. For samples of n = 1,000, 10,000 and 100,000 simulated years, the programme reports the sample mean alongside its theoretical standard error, √(100,000/n). It also replaces the £300 severity with £500, increasing the expected annual loss to £600 and changing the simulated probability of exceeding £600. More simulation reduces Monte Carlo error; it does not reduce uncertainty about the model or its parameters.

Return to the original £100 and £300 claim amounts. The exact probability of annual loss at most £900 is approximately 0.9387 and at most £1,000 is approximately 0.9641, so the smallest loss with cumulative probability at least 95% is £1,000. It exceeds the £400 mean by £600. A decision-maker can compare that conditional buffer with available resources, but this stipulated-model quantile is not a calibrated capital requirement.

![Compound annual loss probabilities under the stipulated Poisson and two-point severity model; zero loss has probability approximately 13.5% and the mean is £400.](figures/compound_poisson.png){width=95%}

The plotted spikes are exact model probabilities. Assigning each claim independently to either size with equal probability splits the Poisson count into two independent Poisson counts, each with mean 2 × ½ = 1. For a given total, add the probabilities of all pairs of counts that produce it. For example, £300 can come from three £100 claims or one £300 claim. The synthetic figure is reproducible with `figures/compound_distribution.py`. The displayed horizontal range omits very small far-tail probabilities; the graph is not a fitted claims distribution.

**Code stage: Compound.** This first stage begins the complete standalone scripts.

**Python:**

```{.python #syllabus-foundations-python}
"""Three synthetic decisions: compound risk, credibility and a treaty price."""

import math

import numpy as np
import pandas as pd

# Annual frequency and independent severity: pounds, not thousands.
frequency = 2.0
severity = np.array([100.0, 300.0])
expected_annual = frequency * severity.mean()
second_moment = np.mean(severity ** 2)
severity_variance = second_moment - severity.mean() ** 2
print("Severity mean, second moment and variance (£ and £²):",
      severity.mean(), second_moment, severity_variance)
variance_annual = frequency * second_moment
# The Poisson count has variance equal to its mean.
size_component = frequency * np.mean((severity - severity.mean()) ** 2)
count_component = frequency * severity.mean() ** 2
print('Severity and count components (£²):', size_component, count_component)
assert np.isclose(size_component + count_component, variance_annual)
zero_probability = math.exp(-frequency)

# Simulate event counts then severities within each annual count.
rng = np.random.default_rng(20261217)
counts = rng.poisson(frequency, size=100_000)
event_sizes = rng.choice(severity, size=counts.sum())
year = np.repeat(np.arange(len(counts)), counts)
annual = pd.Series(event_sizes).groupby(year).sum().reindex(
    range(len(counts)), fill_value=0
)
simulation_mean = annual.mean()
simulation_variance = annual.var(ddof=0)
simulation_zero = (annual == 0).mean()
print('Compound loss: theoretical mean, variance and zero probability:',
      expected_annual, variance_annual, zero_probability)
print('Simulated mean, variance and zero fraction:',
      annual.mean(), annual.var(ddof=0), (annual == 0).mean())

# Increasing the number of simulated years reduces Monte Carlo noise only.
for years in [1_000, 10_000, 100_000]:
    standard_error = math.sqrt(variance_annual / years)
    print(f'{years} years: mean {annual.iloc[:years].mean():.2f}; '
          f'mean standard error {standard_error:.2f}')

# Changing the high severity changes both expected loss and the tail.
higher_severity = 500.0
higher_expected = frequency * (min(severity) + higher_severity) / 2
higher_sizes = np.where(event_sizes == max(severity), higher_severity, event_sizes)
print("Higher expected annual loss (£):", higher_expected)
higher_annual = pd.Series(higher_sizes).groupby(year).sum().reindex(
    range(len(counts)), fill_value=0
)
base_tail = (annual > 600).mean()
higher_tail = (higher_annual > 600).mean()
print('Mean and probability above £600, base:', simulation_mean, base_tail)
print('Mean and probability above £600, higher severity:',
      higher_annual.mean(), higher_tail)

```

**R:**

```{.r #syllabus-foundations-r}
# Three synthetic decisions: compound risk, credibility and a treaty price.
library(dplyr)
library(tibble)

# Annual frequency and independent severity: pounds, not thousands.
frequency <- 2
severity <- c(100, 300)
expected_annual <- frequency * mean(severity)
second_moment <- mean(severity^2)
severity_variance <- second_moment - mean(severity)^2
cat("Severity mean, second moment and variance (£ and £²):",
    mean(severity), second_moment, severity_variance, "\n")
variance_annual <- frequency * second_moment
# The Poisson count has variance equal to its mean.
size_component <- frequency * mean((severity - mean(severity))^2)
count_component <- frequency * mean(severity)^2
cat("Severity and count components (£²):", size_component, count_component, "\n")
stopifnot(abs(size_component + count_component - variance_annual) < 1e-8)
zero_probability <- exp(-frequency)

# Retain empty years when grouping simulated event losses.
set.seed(20261217)
counts <- rpois(100000, frequency)
events_simulated <- tibble(
  year = rep(seq_along(counts), counts),
  loss = sample(severity, sum(counts), replace = TRUE)
)
annual <- events_simulated |>
  summarise(loss = sum(loss), .by = year) |>
  tidyr::complete(year = seq_along(counts), fill = list(loss = 0))
simulation_mean <- mean(annual$loss)
simulation_variance <- mean((annual$loss - simulation_mean)^2)
simulation_zero <- mean(annual$loss == 0)
cat(
  "Compound theoretical mean, variance and zero probability:",
  expected_annual, variance_annual, zero_probability, "\n"
)
cat(
  "Simulated mean, variance and zero fraction:",
  mean(annual$loss), mean((annual$loss - mean(annual$loss))^2),
  mean(annual$loss == 0), "\n"
)

# More simulated years reduce Monte Carlo error, not model uncertainty.
for (years in c(1000, 10000, 100000)) {
  cat(
    years, "years: mean", mean(annual$loss[seq_len(years)]),
    "; mean standard error", sqrt(variance_annual / years), "\n"
  )
}

# Increase the high severity and retain the same simulated event years.
higher_severity <- 500
higher_expected <- frequency * (min(severity) + higher_severity) / 2
cat("Higher expected annual loss (£):", higher_expected, "\n")
higher_annual <- events_simulated |>
  mutate(loss = if_else(loss == max(severity), higher_severity, loss)) |>
  summarise(loss = sum(loss), .by = year) |>
  tidyr::complete(year = seq_along(counts), fill = list(loss = 0))
base_tail <- mean(annual$loss > 600)
higher_tail <- mean(higher_annual$loss > 600)
cat(
  "Mean and probability above £600, base:", simulation_mean,
  base_tail, "\n"
)
cat(
  "Mean and probability above £600, higher severity:", mean(higher_annual$loss),
  higher_tail, "\n"
)

```

### Learning from Segment Experience

The earlier segment example stipulated a credibility weight. To see where a weight can come from, let the unknown true segment loss cost be θ. Before seeing this segment's observations, represent uncertainty about θ by a normal **prior distribution** with mean £400 and standard deviation £100. The prior mean is the centre of our starting estimate, not a second observation of this particular segment. Its variance is £100² = 10,000 squared pounds. A suitable complementary population might inform it, but only if its exposure definitions and risk characteristics are comparable.

Suppose we observe four loss-cost measurements whose average is £600. Given a fixed value of θ, assume the four measurements are independent and each follows a normal distribution with mean θ, standard deviation £200 and variance 40,000. In notation, each observation conditional on θ is Normal(θ, 200²). Their errors can be positive or negative; independence means that knowing one error provides no information about another once θ is fixed. Averaging four such independent measurements reduces the variance of their average to 40,000 / 4 = 10,000. This is the uncertainty in the sample mean *conditional on θ*, not a claim that the unknown segment cost itself has variance 10,000 for the same reason. Correlated observations or different exposures would require a different calculation.

**Precision** means the reciprocal of variance: a more precise estimate receives more weight. Here the prior precision is 1/10,000, and the sample-mean precision is also 1/10,000. Combining two equally precise sources gives each half the weight. More generally, if the prior variance is τ² and an average of n independent observations has variance σ²/n, the sample's share of the total precision is

$$
Z = \frac{1/(\sigma^2/n)}{1/\tau^2 + 1/(\sigma^2/n)}
  = \frac{\tau^2}{\tau^2 + \sigma^2/n}.
$$

With τ² = 10,000, σ² = 40,000 and n = 4, Z = 0.5. Weight the observed mean by Z and the prior mean by 1 − Z: 0.5 × £600 + 0.5 × £400 = £500. The **posterior distribution** is the updated uncertainty about θ after combining the stated prior and observations. Under these normal assumptions its precision is the sum of the two precisions, so its variance is (1/10,000 + 4/40,000)⁻¹ = 5,000 squared pounds. This variance describes the remaining uncertainty about θ under the model; it is not the variance of an individual future claim.

With one observation at £600, the sample mean's conditional variance is 40,000 rather than 10,000. Its weight falls to 10,000 / (10,000 + 40,000) = 0.2, giving 0.2 × £600 + 0.8 × £400 = £440. The less precise evidence moves the starting estimate less. With four observations the resulting £500 selected loss cost, divided by a stipulated 70% loss-ratio target, gives an indicative gross premium of approximately £714.29 per exposure before further adjustments. Changing the observation variance, independence assumption or prior changes that indication.

For a classical Bühlmann comparison, suppose the expected within-risk variance is 40,000 and the variance of risk means is 10,000. Their ratio is K = 4, so Z = n / (n + K): with n = 4 the classical credibility is also 0.5 and the estimate is £500; with n = 1 it is 0.2 and the estimate is £440. The two estimates coincide under these selected components, but the classical formula is a best linear predictor under its assumptions, while the normal calculation specifies a prior and likelihood and gives a full normal posterior. The numerical agreement does not make the models interchangeable. The normal model permits negative values, so it is a transparent calculation rather than a suitable universal model of positive claim amounts. Both the assumed prior and observation variation require evidence; an incompatible pooled population can bias the answer.

### Comparing Sampling Populations

This first stage enumerates two stipulated populations and compares an individual estimate with a complementary estimate using a stipulated credibility weight. Loss costs are in pounds per policy-year and squared errors in pounds squared. The checks are hand-derived, not fitted actuarial selections. The standalone scripts also contain the later, separate cash-timing stage.

**Python:**

```{.python #credibility-recovery-python}
"""Illustrative exact sampling and recovery timing; money is £000 unless noted."""
# A credibility estimate and the timing of a recovery answer different questions.

from datetime import date
from math import isclose

import pandas as pd

# Loss costs in pounds per policy-year, two equally likely samples per population.

def comparison(outcomes, truth, complement=400, weight=.25):
    blended = [weight * x + (1 - weight) * complement for x in outcomes]
    mean = sum(blended) / len(blended)
    errors = [x - truth for x in blended]
    squared_errors = [x ** 2 for x in errors]
    deviations = [(x - mean) ** 2 for x in blended]
    raw_mean = sum(outcomes) / len(outcomes)
    return {
        "blended": blended, "mean": mean, "variance": sum(deviations) / len(blended),
        "errors": errors, "squared_errors": squared_errors, "squared_deviations": deviations,
        "bias": mean - truth, "bias_squared": (mean - truth) ** 2,
        "mse": sum(squared_errors) / len(blended),
        "raw_mean": raw_mean, "raw_variance": sum((x - raw_mean) ** 2 for x in outcomes) / len(outcomes),
        "raw_mse": sum((x - truth) ** 2 for x in outcomes) / len(outcomes),
    }

heterogeneous = comparison([0, 1200], 600)
homogeneous = comparison([0, 800], 400)

print('Heterogeneous and homogeneous population results:',
      heterogeneous, homogeneous)

assert heterogeneous["blended"] == [300, 600] and heterogeneous["mean"] == 450
assert heterogeneous["squared_deviations"] == [22500, 22500]
assert heterogeneous["squared_errors"] == [90000, 0]
assert homogeneous["blended"] == [300, 500] and homogeneous["mean"] == 400
assert heterogeneous["raw_mse"] == 360000 and homogeneous["raw_mse"] == 160000
assert heterogeneous["mse"] == 45000 and homogeneous["mse"] == 10000
for result in (heterogeneous, homogeneous):
    assert result["mse"] == result["variance"] + result["bias_squared"]

```

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<8\baselineskip\newpage\fi
```

**R:**

```{.r #credibility-recovery-r}
# Illustrative exact sampling and recovery timing; money is £000 unless noted.

# A credibility estimate and the timing of a recovery answer different
# questions.

library(dplyr)
library(tibble)

# Loss costs in pounds per policy-year, two equally likely samples per
# population.
comparison <- function(outcomes, truth, complement = 400, weight = .25) {
  blended <- weight * outcomes + (1 - weight) * complement
  centre <- mean(blended)
  errors <- blended - truth
  bias <- centre - truth
  list(
    blended = blended, mean = centre, variance = mean((blended - centre)^2),
    errors = errors, squared_errors = errors^2, squared_deviations = (blended - centre)^2,
    bias = bias, bias_squared = bias^2, mse = mean(errors^2),
    raw_mean = mean(outcomes), raw_variance = mean((outcomes - mean(outcomes))^2),
    raw_mse = mean((outcomes - truth)^2)
  )
}
heterogeneous <- comparison(c(0, 1200), 600)
homogeneous <- comparison(c(0, 800), 400)

print(list(heterogeneous = heterogeneous, homogeneous = homogeneous))

stopifnot(
  all(heterogeneous$blended == c(300, 600)), heterogeneous$mean == 450,
  heterogeneous$variance == 22500, heterogeneous$mse == 45000,
  all((heterogeneous$blended - 450)^2 == c(22500, 22500)),
  all((heterogeneous$blended - 600)^2 == c(90000, 0)),
  all(homogeneous$blended == c(300, 500)), homogeneous$mean == 400,
  homogeneous$variance == 10000, homogeneous$mse == 10000,
  heterogeneous$raw_mse == 360000, homogeneous$raw_mse == 160000,
  heterogeneous$mse == heterogeneous$variance + (heterogeneous$mean - 600)^2
)

```

**Code stage: Credibility.** Continue from the earlier [compound code stage](#syllabus-foundations-python), which supplies the imports used here; the intervening sampling example is a separate script. The complete standalone scripts contain all stages.

**Python:**

```{.python #syllabus-foundations-credibility-python}
# A normal prior and a normal observation model give a precision-weighted mean.
prior_mean = 400.0
prior_variance = 100.0 ** 2
observation_variance = 200.0 ** 2
observed_mean = 600.0
sample_sizes = pd.DataFrame({
    'scenario': ['selected', 'alternative'], 'observations': [4, 1]
})
sample_sizes['weight'] = prior_variance / (
    prior_variance + observation_variance / sample_sizes['observations']
)
sample_sizes['posterior_mean'] = (
    sample_sizes['weight'] * observed_mean
    + (1 - sample_sizes['weight']) * prior_mean
)
sample_sizes['posterior_variance'] = (
    1 - sample_sizes['weight']
) * prior_variance
sample_sizes["sampling_variance"] = observation_variance / sample_sizes.observations
sample_sizes["sampling_precision"] = 1 / sample_sizes.sampling_variance
prior_precision = 1 / prior_variance
sample_sizes["posterior_precision"] = prior_precision + sample_sizes.sampling_precision
within_risk, between_risk = 40000, 10000
K = within_risk / between_risk
sample_sizes["classical_weight"] = sample_sizes.observations / (sample_sizes.observations + K)
sample_sizes["classical_estimate"] = (
    prior_mean + sample_sizes.classical_weight * (observed_mean - prior_mean)
)
print("Prior precision and classical K:", prior_precision, K)
print('Credibility and normal posterior:')
print(sample_sizes.to_string(index=False))

# Use the selected posterior loss cost in a 70% loss-ratio indication.
by_scenario = sample_sizes.set_index("scenario")
selected_loss_cost = by_scenario.loc["selected", "posterior_mean"]
selected_premium = selected_loss_cost / .70
print('Selected loss cost and gross premium per exposure (£):',
      selected_loss_cost, selected_premium)

```

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<8\baselineskip\newpage\fi
```

**R:**

```{.r #syllabus-foundations-credibility-r}
# A normal prior and normal observations yield a precision-weighted mean.
prior_mean <- 400
prior_variance <- 100^2
observation_variance <- 200^2
observed_mean <- 600
credibility <- tibble(
  scenario = c("selected", "alternative"), observations = c(4, 1)
) |>
  mutate(
    weight = prior_variance /
      (prior_variance + observation_variance / observations),
    posterior_mean = weight * observed_mean + (1 - weight) * prior_mean,
    posterior_variance = (1 - weight) * prior_variance
  )
prior_precision <- 1 / prior_variance
within_risk <- 40000
between_risk <- 10000
K <- within_risk / between_risk
credibility <- credibility |>
  mutate(
    sampling_variance = observation_variance / observations,
    sampling_precision = 1 / sampling_variance,
    posterior_precision = prior_precision + sampling_precision,
    classical_weight = observations / (observations + K),
    classical_estimate = prior_mean + classical_weight * (observed_mean - prior_mean)
  )
cat("Prior precision and classical K:", prior_precision, K, "\n")
print(credibility, width = Inf)

# Use the selected posterior in a 70% loss-ratio indication.
selected_loss_cost <- credibility |>
  filter(scenario == "selected") |>
  pull(posterior_mean)
selected_premium <- selected_loss_cost / .70
cat(
  "Selected loss cost and gross premium per exposure (£):",
  selected_loss_cost, selected_premium, "\n"
)

```

### Pricing an Occurrence Layer

For an exposure-based treaty indication, use event losses of £100,000, £200,000 or £300,000 with equal probability, an annual event frequency of 1.2 and the existing £150,000 excess of £100,000 occurrence layer. Per-event recoveries are £0, £100,000 and £150,000, so their mean is £83,333 and the expected annual recovery is £100,000. If expense and margin are 20% and 10% of premium, the illustrative premium is £100,000 / 0.70 = £142,857. At frequency 1.5 the expected recovery rises to £125,000 and the same loading gives £178,571.

The earlier five equally weighted years form a **prospective** catalogue. They give a gross annual mean of £210,000, ceded mean of £100,000, and retained mean of £110,000. The exposure model above instead gives 1.2 × £200,000 = £240,000 gross and £140,000 retained. Their matching ceded means are a constructed coincidence. Neither model supplies observed historical recoveries or cash receipts.

A **burning cost** estimate starts from historical losses. For a separate synthetic history, suppose four equally exposed past years have zero events in the first year and one event apiece of £150,000, £200,000, and £300,000 in the other years. Assume losses are already developed to ultimate and adjusted to the prospective cost level and cover. Applying the same layer to each occurrence gives annual recoveries of £0, £50,000, £100,000, and £150,000. Including the empty year gives an annual burning cost of £75,000 in money terms, or approximately £107,143 of premium with the same loading. Omitting that year would inflate the cost to £100,000 and create spurious agreement with the prospective models. With unequal exposure, first relate adjusted losses to comparable exposure and apply the resulting rate to the future book. Check how changing limits affect that comparison, as discussed in the [CAS study of limits drift in experience rating](https://forum.casact.org/article/165186-a-practitioner-s-guide-to-adjusting-for-limits-drift-in-experience-rating). Four years provide little evidence for rare events.

Return to the three equally likely prospective severities, in £000. For attachment 100, the unlimited payment above attachment is 0, 100, or 200. Its **unconditional expected excess** is 300/3 = 100 per event. The [conditional mean excess](https://nonlifemaths.github.io/chap14.html) averages only over losses strictly above attachment, giving 300/2 = 150. Multiply 150 by the exceedance probability 2/3 to recover 100. At attachment 250, only the 300 loss exceeds it. Conditional mean excess is 50 and unconditional expected excess is 50/3, about 16.67. If no losses can exceed the attachment, expected payment is zero but there is no conditional mean to calculate.

Subtract the unconditional expectations at 100 and 250 to remove payments above the layer limit. The result is 100 − 50/3 = 83⅓ per event, matching the direct calculation. Subtracting the conditional means would use different denominators. These stipulated losses cannot validate a market curve. Reinstatements, exposure change, uncertainty, brokerage, discounting, and capital loadings are excluded, so the indications are illustrative.

![Three equally likely gross event losses of £100k, £200k and £300k have layer recoveries of £0, £100k and £150k respectively.](figures/layer_pricing.png){width=95%}

The synthetic layer diagram, generated by `figures/layer_pricing.py`, keeps the gross event and its recovery together: each event is treated separately before annual aggregation. The recovery stops increasing at the stated £150,000 limit.

Together the three stages print the compound moment check, the two credibility weights and the layer-recovery table. They use independent language-specific random generators with the same stated seed; their individual simulations need not match. Both use the same distributions and broad tolerances around the analytic targets. Losses in the first two exercises are in pounds; the treaty table is in thousands of pounds. The tests check the declared example, not the assumptions behind it.



**Code stage: Layer.** Continue from the [credibility stage](#syllabus-foundations-credibility-python). The final checks also use the simulated losses and imports from the [compound stage](#syllabus-foundations-python).

**Python:**

```{.python #syllabus-foundations-layer-python}
# Apply an occurrence layer before multiplying by annual frequency (£000).
events = pd.DataFrame({'gross_loss': [100.0, 200.0, 300.0]})
events['probability'] = 1 / 3
events['layer_recovery'] = (events['gross_loss'] - 100).clip(lower=0, upper=150)
mean_recovery = (events['probability'] * events['layer_recovery']).sum()
scenarios = pd.DataFrame({
    'scenario': ['base', 'higher'], 'annual_frequency': [1.2, 1.5]
})
scenarios['annual_recovery'] = scenarios['annual_frequency'] * mean_recovery
scenarios['premium'] = scenarios['annual_recovery'] / (1 - .20 - .10)
print('Exposure-based occurrence layer (£000):')
print(events.to_string(index=False))
print(scenarios.to_string(index=False))

# Compare separate gross and ceded bases; equal ceded means do not equate models.
base = scenarios.set_index("scenario").loc["base"]
exposure_gross_mean = base.annual_frequency * events['gross_loss'].mean()
exposure_ceded_mean = base.annual_recovery
exposure_retained_mean = exposure_gross_mean - exposure_ceded_mean
# Frozen comparison from the separate five-year catalogue.
catalogue_gross_mean = 210.0
catalogue_ceded_mean = 100.0
catalogue_retained_mean = catalogue_gross_mean - catalogue_ceded_mean
print('Exposure-model gross, ceded, retained (£000):',
      exposure_gross_mean, exposure_ceded_mean, exposure_retained_mean)
print('Prospective catalogue gross, ceded, retained (£000):',
      catalogue_gross_mean, catalogue_ceded_mean, catalogue_retained_mean)

# Separate historical annual losses, developed and on today's basis.
# Each year has equal exposure and at most one occurrence. Year 1 is empty.
history = pd.DataFrame({"year": [1, 2, 3, 4], "gross": [0, 150, 200, 300]})
history["ceded"] = (history.gross - 100).clip(lower=0, upper=150)
burning_cost = history.ceded.mean()
biased_cost = history.loc[history.gross > 0, "ceded"].mean()
print("Burning cost omitting the empty year (£000):", biased_cost)
print("Historical annual burning cost and loaded premium (£000):",
      burning_cost, burning_cost / .70)
# Average over every event for pricing, or only exceedances for mean excess.
unconditional = {}
conditional_means = {}
for attachment in (100, 250):
    excess = (events.gross_loss - attachment).clip(lower=0)
    above = excess > 0
    unconditional[attachment] = excess.mean()
    conditional = excess[above].mean()
    conditional_means[attachment] = conditional
    print("Excess amounts and probability of exceedance:", excess.tolist(), above.mean())
    print("Attachment, expected excess and conditional mean excess (£000):",
          attachment, excess.mean(), conditional)
    assert np.isclose(excess.mean(), above.mean() * conditional)

excess_difference = unconditional[100] - unconditional[250]
print("Difference of unconditional excesses (£000):", excess_difference)
assert np.isclose(excess_difference, mean_recovery)
assert conditional_means == {100: 150, 250: 50} and biased_cost == 100

# Thin into two independent Poisson counts. Use the same frequency and sizes.
unit = int(min(severity))
large_units = int(max(severity) / unit)
assert large_units * unit == max(severity)
split_mean = frequency / 2
probabilities = [
    sum(math.exp(-frequency) * split_mean ** (small + j) /
        (math.factorial(small) * math.factorial(j))
        for j in range(k // large_units + 1)
        for small in [k - large_units * j])
    for k in range(25)
]
cumulative = np.cumsum(probabilities)
quantile_95 = unit * int(np.flatnonzero(cumulative >= .95)[0])
cdf_endpoints = {amount: cumulative[amount // unit] for amount in (900, 1000)}
print("Split frequency and CDF at £900 and £1,000:", split_mean, cdf_endpoints)
print("Loss probabilities (£100 units from zero):", probabilities)
print('95% aggregate quantile and excess over mean (£):',
      quantile_95, quantile_95 - expected_annual)

assert np.isclose(burning_cost / .70, 750 / 7)

# Hand checks and generous Monte Carlo tolerances are not model validation.
assert history.ceded.tolist() == [0, 50, 100, 150] and burning_cost == 75
assert np.allclose(sample_sizes.classical_estimate, [500, 440])
assert (second_moment, size_component, count_component) == (50_000, 20_000, 80_000)
assert expected_annual == 400 and variance_annual == 100_000
assert abs(annual.mean() - expected_annual) < 5
assert abs(annual.var(ddof=0) - variance_annual) < 4_000
assert abs((annual == 0).mean() - zero_probability) < .005
assert higher_expected == 600 and abs(higher_annual.mean() - higher_expected) < 8
assert selected_loss_cost == 500 and np.isclose(selected_premium, 500 / .7)
assert np.isclose(exposure_retained_mean, 140)
assert catalogue_retained_mean == 110
assert quantile_95 == 1000
assert np.allclose(sample_sizes['weight'], [.5, .2])
assert np.allclose(sample_sizes['posterior_mean'], [500, 440])
assert np.isclose(by_scenario.loc["selected", "posterior_variance"], 5000)
assert np.allclose(events['layer_recovery'], [0, 100, 150])
assert np.allclose(scenarios['annual_recovery'], [100, 125])
assert np.allclose(scenarios['premium'], [100 / .7, 125 / .7])
```

**R:**

```{.r #syllabus-foundations-layer-r}
# Apply the occurrence layer to each severity before allowing for frequency
# (£000).
layer_events <- tibble(gross_loss = c(100, 200, 300), probability = 1 / 3) |>
  mutate(layer_recovery = pmin(pmax(gross_loss - 100, 0), 150))
mean_recovery <- sum(layer_events$probability * layer_events$layer_recovery)
scenarios <- tibble(
  scenario = c("base", "higher"), annual_frequency = c(1.2, 1.5)
) |>
  mutate(
    annual_recovery = annual_frequency * mean_recovery,
    premium = annual_recovery / (1 - .20 - .10)
  )
print(layer_events)
print(scenarios)

# Compare two separate bases; equal ceded means do not equate the models.
base <- scenarios |> filter(scenario == "base")
exposure_gross_mean <- base$annual_frequency * mean(layer_events$gross_loss)
exposure_ceded_mean <- base$annual_recovery
exposure_retained_mean <- exposure_gross_mean - exposure_ceded_mean
# Frozen comparison from the separate five-year catalogue.
catalogue_gross_mean <- 210
catalogue_ceded_mean <- 100
catalogue_retained_mean <- catalogue_gross_mean - catalogue_ceded_mean
cat(
  "Exposure-model gross, ceded, retained (£000):",
  exposure_gross_mean, exposure_ceded_mean, exposure_retained_mean, "\n"
)
cat(
  "Prospective catalogue gross, ceded, retained (£000):",
  catalogue_gross_mean, catalogue_ceded_mean, catalogue_retained_mean, "\n"
)

# Separate historical annual losses, developed and on today's basis.
# Each year has equal exposure and at most one occurrence. Year 1 is empty.
history <- tibble(year = 1:4, gross = c(0, 150, 200, 300)) |>
  mutate(ceded = pmin(pmax(gross - 100, 0), 150))
burning_cost <- mean(history$ceded)
biased_cost <- mean(history$ceded[history$gross > 0])
cat("Burning cost omitting the empty year (£000):", biased_cost, "\n")
print(list(annual_burning_cost = burning_cost, premium = burning_cost / .70))

# Average over every event for pricing, or only exceedances for mean excess.
excess <- tidyr::crossing(attachment = c(100, 250), loss = layer_events$gross_loss) |>
  mutate(amount = pmax(loss - attachment, 0)) |>
  summarise(
    expected = mean(amount), probability = mean(amount > 0),
    conditional = mean(amount[amount > 0]), .by = attachment
  )
print(excess)
excess_difference <- sum(excess$expected[excess$attachment == 100]) -
  sum(excess$expected[excess$attachment == 250])
cat("Difference of unconditional excesses (£000):", excess_difference, "\n")
stopifnot(abs(excess_difference - mean_recovery) < 1e-10, biased_cost == 100)
stopifnot(
  all(excess$conditional == c(150, 50)),
  all(abs(excess$expected - excess$probability * excess$conditional) < 1e-8)
)

# Thin into two independent Poisson counts. Use the same frequency and sizes.
unit <- min(severity)
large_units <- max(severity) / unit
stopifnot(large_units == floor(large_units))
split_mean <- frequency / 2
probabilities <- vapply(0:24, function(k) {
  large <- 0:(k %/% large_units)
  small <- k - large_units * large
  sum(dpois(small, split_mean) * dpois(large, split_mean))
}, numeric(1))
cumulative <- cumsum(probabilities)
quantile_95 <- unit * (which(cumulative >= .95)[1] - 1)
cdf_endpoints <- cumulative[c(900, 1000) %/% unit + 1]
cat("Split frequency and CDF at £900 and £1,000:", split_mean, cdf_endpoints, "\n")
print(probabilities)
cat(
  "95% aggregate quantile and excess over mean (£):",
  quantile_95, quantile_95 - expected_annual, "\n"
)

selected_variance <- credibility |>
  filter(scenario == "selected") |>
  pull(posterior_variance)

# Check arithmetic and broad simulation tolerances, not model validity.
stopifnot(
  all(history$ceded == c(0, 50, 100, 150)), burning_cost == 75,
  abs(burning_cost / .70 - 750 / 7) < 1e-8,
  second_moment == 50000, size_component == 20000, count_component == 80000,
  expected_annual == 400, variance_annual == 100000,
  higher_expected == 600, abs(mean(higher_annual$loss) - higher_expected) < 8,
  selected_loss_cost == 500, abs(selected_premium - 500 / .7) < 1e-10,
  abs(exposure_retained_mean - 140) < 1e-10,
  catalogue_retained_mean == 110, quantile_95 == 1000,
  abs(mean(annual$loss) - expected_annual) < 5,
  abs(mean((annual$loss - mean(annual$loss))^2) - variance_annual) < 4000,
  abs(mean(annual$loss == 0) - zero_probability) < .005,
  all(abs(credibility$weight - c(.5, .2)) < 1e-10),
  all(abs(credibility$posterior_mean - c(500, 440)) < 1e-10),
  selected_variance == 5000,
  all(abs(credibility$classical_estimate - c(500, 440)) < 1e-10),
  all(layer_events$layer_recovery == c(0, 100, 150)),
  all(abs(scenarios$annual_recovery - c(100, 125)) < 1e-10),
  all(abs(scenarios$premium - c(100 / .7, 125 / .7)) < 1e-10)
)
```

### From a Limited-Loss Curve to a Layer

A normalised limited-loss curve shows the share of total expected loss retained in the limited expected loss at each limit; it is not the probability that a claim is below that limit. This synthetic example uses absolute losses of £100,000, £200,000 and £300,000, each equally likely. Define L(x) = E[min(X, x)] / E[X]. The mean severity is £200,000. At £100,000, all three limited losses are £100,000, so L(100) = 0.5. At £200,000 the limited amounts are 100, 200 and 200 (£000), giving L(200) = (100 + 200 + 200) / (3 × 200) = 5/6. The slope falls there because only the £300,000 loss can increase further. At £250,000 the limited amounts are 100, 200 and 250 (£000), giving L(250) = 11/12. The difference, multiplied by £200,000, gives £83,333 expected recovery per event for a £150,000 layer excess of £100,000. Directly applying the layer gives 0, 100 and 150 (£000), confirming the same mean.

At stipulated annual event frequency 1.2, expected annual recovery is £100,000; if expenses and margin take 30% of premium, divide by 0.70 for an illustrative £142,857 indication. This curve is a discrete, normalised severity illustration, not a calibrated property market original-loss curve or a fitting procedure. Loss scale, exposure, policy limits, inflation and underlying distribution matter; these values do not validate a market curve. See [Clark, *Basics of Reinsurance Pricing*](https://www.casact.org/sites/default/files/2021-03/8_Clark.pdf) for reinsurance pricing methods and their assumptions.

| Limit (£000) | Normalised limited expected loss |
|---:|---:|
| 0 | 0 |
| 100 | 0.5 |
| 200 | 5/6 |
| 250 | 11/12 |
| 300 | 1 |

![Synthetic normalised limited-loss curve increasing from zero to one, with markers at 100 and 250 thousand pounds.](figures/practical_curve.png){width=80%}

Return to the `practical_expansion` scripts. The [workshop stage](#practical-workshop-python) supplies the imports used here and in the [treaty stage](#practical-treaty-python). Amounts in this calculation are £000.

**Python:**

```{.python #practical-curve-python}
# Discrete gross severity in £000. This is not a fitted market curve.
severity = pd.Series([100.0, 200.0, 300.0])
mean_severity = severity.mean()
attachments = pd.DataFrame({"limit": [0.0, 100.0, 200.0, 250.0, 300.0]})
limited = pd.DataFrame({limit: severity.clip(upper=limit) for limit in attachments.limit})
attachments["limited_mean"] = limited.mean().to_numpy()
direct_recovery = (severity - 100).clip(lower=0, upper=150)
print("Limited losses by knot and direct recovery (£000):\n", limited, direct_recovery)
attachments["normalized"] = attachments.limited_mean / mean_severity
curve = attachments.set_index("limit")["normalized"]
layer_mean = mean_severity * (curve.loc[250] - curve.loc[100])
annual_layer = 1.2 * layer_mean
layer_premium = annual_layer / 0.70
print("Synthetic limited-loss curve:\n", attachments.to_string(index=False))
print("Layer mean per event, annual recovery, premium (£000):",
      layer_mean, annual_layer, layer_premium)
assert mean_severity == 200
assert all(abs(actual - expected) < 1e-12 for actual, expected in zip(
    attachments.normalized, [0, 0.5, 5 / 6, 11 / 12, 1]
))
assert abs(layer_mean - 250 / 3) < 1e-10
assert abs(annual_layer - 100) < 1e-10 and abs(layer_premium - 1000 / 7) < 1e-10
```

**R:**

```{.r #practical-curve-r}
# Discrete gross severity in £000. This is not a fitted market curve.
severity <- c(100, 200, 300)
mean_severity <- mean(severity)
attachments <- tibble(limit = c(0, 100, 200, 250, 300)) |>
  rowwise() |>
  mutate(
    limited_mean = mean(pmin(severity, limit)),
    normalized = limited_mean / mean_severity
  ) |>
  ungroup()
limited <- tidyr::crossing(limit = attachments$limit, loss = severity) |>
  mutate(limited_loss = pmin(loss, limit))
direct_recovery <- pmin(pmax(severity - 100, 0), 150)
print(limited, n = Inf)
print(direct_recovery)
upper <- attachments |>
  filter(limit == 250) |>
  pull(normalized)
lower <- attachments |>
  filter(limit == 100) |>
  pull(normalized)
layer_mean <- mean_severity * (upper - lower)
annual_layer <- 1.2 * layer_mean
layer_premium <- annual_layer / 0.70
print(attachments)
cat(
  "Layer mean per event, annual recovery, premium (£000):",
  layer_mean, annual_layer, layer_premium, "\n"
)
stopifnot(
  mean_severity == 200,
  all(abs(attachments$normalized - c(0, .5, 5 / 6, 11 / 12, 1)) < 1e-12),
  abs(layer_mean - 250 / 3) < 1e-10,
  abs(annual_layer - 100) < 1e-10, abs(layer_premium - 1000 / 7) < 1e-10
)
```

### Comparing Treaty Structures and Inward Reports

A proportional quota share transfers an agreed share of each covered loss and premium, subject to treaty terms and commission. An occurrence excess layer responds only to the loss from each defined occurrence above its attachment; an aggregate stop-loss instead responds to total covered loss over the contract period. The basis matters: reinstatements, exclusions, expenses, commissions and aggregate limits can alter actual recoveries and premiums.

Suppose three separate events cost £100,000, £200,000 and £300,000. A 25% quota share cedes £150,000 in total. A £50,000 layer excess of £100,000 per occurrence cedes £0, £50,000 and £50,000, or £100,000. Assume the layer limit is available for both paying occurrences, including any needed reinstatement, with no additional reinstatement premium. A £200,000 aggregate cover excess of £300,000 pays £200,000 against the £600,000 annual total. These are recoveries, not premiums: compare an expected recovery with expenses, commission, capital and profit before quoting a treaty. For a simplified pricing comparison, suppose subject direct premium is £1,000,000: the 25% quota share passes £250,000 to the reinsurer before a stipulated 20% ceding commission, leaving £200,000 of reinsurer premium net of ceding commission. Separately, if the £100,000 occurrence recovery is stipulated as expected annual loss and expenses plus margin are 20% of premium, divide by 0.80 for an indicated layer premium of £125,000. One year is not a credible expected loss by itself; rate changes, uncertainty, brokerage, reinstatement and capital may matter. These structures cannot be priced interchangeably by applying the same percentage to their recoveries.

The delayed-report illustration uses the following hypothetical inputs (£000); the development factor for Q2 comes from a separate historical quarter.

| Quarter | Reported ultimate | Selected factor | Paid |
|---|---:|---:|---:|
| Q1 | 100 | 1.00 | 100 |
| Q2 | 200 | 400/350 | 80 |

An inward reinsurer relies on a cedant's reports, which can arrive after the underlying claims occur and change as the cedant revises its estimates. A quarterly bordereau, its valuation date, treaty terms and a reconciliation to paid cash are therefore inputs to a reserve, not proof that every loss has been reported. Suppose Q2 reported ultimate is £200,000, paid is £80,000, and a stipulated final-to-reported factor from a separate comparable historical quarter is 400/350. That historical quarter is not Q1 in the table above. Estimated Q2 ultimate is £228,571 and unpaid is £148,571. This includes expected later reporting as well as amounts on known claims; it is not simply reported outstanding. One historical ratio is weak evidence, a change in cedant reporting or treaty terms can invalidate it, and the estimate is conditional on the same cover and units. Seek current reports, assess reporting delay and compare against an independent exposure or claims-based estimate before selecting a reserve.

### Pricing Proportional and Aggregate Cover

For a quota share with £1,000,000 subject premium, a 25% cession passes £250,000 premium to the reinsurer. A 20% ceding commission on that ceded premium is £50,000, leaving £200,000 reinsurer premium net of commission. That is not profit: claim costs, reinsurer expenses and capital remain. If expected ceded losses are £140,000, fixed reinsurer expenses £20,000, commission is 20% of gross ceded premium and target margin is 10% of that premium, required gross ceded premium is (140 + 20) / (1 − 0.20 − 0.10) = £228,571. At the stipulated £250,000 gross ceded premium, the expected remainder after commission, loss and fixed expenses is £40,000 versus a £25,000 target margin; those inputs exclude additional costs and uncertainty. This is a separate premium basis from an excess-layer loss indication.

For an aggregate stop-loss, suppose four equally likely annual gross losses are £0, £100,000, £300,000 and £600,000. A £200,000 annual layer excess of £200,000 pays £0, £0, £100,000 and £200,000, respectively. Mean annual recovery is £75,000. If expenses and margin consume 20% of premium, the indication is £75,000 / 0.80 = £93,750. The contract attaches to the **annual aggregate**, not separately to each occurrence; the four outcomes are stipulated, not a fitted experience distribution. No annual cap beyond the layer limit, reinstatement, premium adjustment or counterparty failure is modelled. Compare terms and current exposure before using either indication. [Clark's CAS study note](https://www.casact.org/sites/default/files/2021-03/8_Clark.pdf) discusses proportional and excess reinsurance pricing.

| Annual loss (£000) | Aggregate recovery (£000) |
|---:|---:|
| 0 | 0 |
| 100 | 0 |
| 300 | 100 |
| 600 | 200 |

Continue the `practical_expansion` scripts from the [limited-loss curve stage](#practical-curve-python), retaining the imports from the [workshop stage](#practical-workshop-python).

**Python:**

```{.python #practical-treaty-python}
# Quota share: subject premium £1m; commission is a share of ceded premium.
ceded_premium = 1000 * 0.25
commission_rate = 0.20
commission = ceded_premium * commission_rate
net_reinsurer_premium = ceded_premium - commission
print("Quota premium, commission, reinsurer net (£000):",
      ceded_premium, commission, net_reinsurer_premium)

# Expected covered losses 140 and fixed reinsurer expenses 20; commission
# is 20% and desired margin 10% of gross ceded premium.
expected_losses, fixed_expenses = 140, 20
margin = 0.10
cost = expected_losses + fixed_expenses
required_gross = cost / (1 - commission_rate - margin)
actual_profit = net_reinsurer_premium - cost
target_profit = ceded_premium * margin
print("Required gross premium and actual/target profit (£000):",
      required_gross, actual_profit, target_profit)

# Check the quota-share results before moving to the separate stop-loss.
assert (ceded_premium, commission, net_reinsurer_premium) == (250, 50, 200)
assert abs(required_gross - 1600 / 7) < 1e-10
assert actual_profit == 40 and target_profit == 25

# Four equally likely annual totals. Stop-loss £200,000 excess of £200,000.
years = pd.DataFrame({"annual_loss": [0, 100, 300, 600]})
years["recovery"] = (years.annual_loss - 200).clip(lower=0, upper=200)
expected_recovery = years.recovery.mean()
stop_premium = expected_recovery / 0.80
print("Aggregate stop-loss outcomes (£000):\n", years.to_string(index=False))
print("Mean recovery and premium (£000):", expected_recovery, stop_premium)
assert years.recovery.tolist() == [0, 0, 100, 200]
assert expected_recovery == 75 and stop_premium == 93.75
```

**R:**

```{.r #practical-treaty-r}
# Quota share: subject premium £1m; commission is a share of ceded premium.
ceded_premium <- 1000 * 0.25
commission_rate <- 0.20
commission <- ceded_premium * commission_rate
net_reinsurer_premium <- ceded_premium - commission
cat(
  "Quota premium, commission, reinsurer net (£000):",
  ceded_premium, commission, net_reinsurer_premium, "\n"
)

# Expected covered losses 140 and fixed reinsurer expenses 20; commission
# is 20% and desired margin 10% of gross ceded premium.
expected_losses <- 140
fixed_expenses <- 20
margin <- 0.10
cost <- expected_losses + fixed_expenses
required_gross <- cost / (1 - commission_rate - margin)
actual_profit <- net_reinsurer_premium - cost
target_profit <- ceded_premium * margin
cat(
  "Required gross premium and actual/target profit (£000):",
  required_gross, actual_profit, target_profit, "\n"
)

# Check the quota-share results before moving to the separate stop-loss.
stopifnot(ceded_premium == 250, commission == 50, net_reinsurer_premium == 200)
stopifnot(
  abs(required_gross - 1600 / 7) < 1e-10,
  actual_profit == 40, target_profit == 25
)

# Four equally likely annual totals. Stop-loss £200,000 excess of £200,000.
years <- tibble(annual_loss = c(0, 100, 300, 600)) |>
  mutate(recovery = pmin(pmax(annual_loss - 200, 0), 200))
expected_recovery <- mean(years$recovery)
stop_premium <- expected_recovery / 0.80
print(years)
cat("Mean recovery and premium (£000):", expected_recovery, stop_premium, "\n")
stopifnot(
  all(years$recovery == c(0, 0, 100, 200)),
  expected_recovery == 75, stop_premium == 93.75
)
```

### Reading a Simplified Insurance Result

Earned premium and incurred claims describe coverage and loss on a stated period and basis; cash can move on different dates. With £1,000,000 earned premium, £650,000 incurred claims and £250,000 expenses, a simplified underwriting result is £100,000. If all the premium and expenses are paid in cash and only £400,000 of claims has been paid, the cash change is £350,000. The £250,000 difference reflects incurred claims not yet paid in this deliberately simplified example. Cash is not profit: the unpaid obligation remains, and investment income, reinsurance, taxes, acquisition costs and other cash flows would change the comparison. This is not an IFRS 17 statement or a complete set of accounts; accounting measurement, grouping, discounting and local requirements need their own treatment.

The following standalone examples reproduce all three calculations. Amounts are in £000.

**Python:**

```{.python #reinsurance-accounts-python}
"""Synthetic reinsurance and insurance-result comparisons; amounts in £000."""
import pandas as pd

# Three claims belong to the same annual aggregate, each a separate occurrence.
# The occurrence layer has sufficient reinstatement, at zero added premium.
events = pd.DataFrame({"event": ["A", "B", "C"], "gross": [100.0, 200.0, 300.0]})
quota = 0.25
events["quota_share"] = events.gross * quota
events["occurrence_layer"] = (events.gross - 100).clip(lower=0, upper=50)
annual_gross = events.gross.sum()
quota_total = events.quota_share.sum()
occurrence_total = events.occurrence_layer.sum()
print("Annual gross, quota and occurrence totals (£000):", annual_gross, quota_total, occurrence_total)
stop_loss = min(max(annual_gross - 300, 0), 200)
print("Event recoveries:\n", events.to_string(index=False))
print("Annual aggregate stop-loss recovery:", stop_loss)

# Illustrative annual prices: quota premium less commission, and an
# occurrence layer using this single year as a stipulated expected recovery.
quota_premium = 1000 * quota
commission = quota_premium * .20
quota_net_premium = quota_premium - commission
print("Gross ceded premium and commission (£000):", quota_premium, commission)
layer_premium = occurrence_total / (1 - 0.20)
print("Reinsurer quota premium net of ceding commission:", quota_net_premium)
print("Occurrence-layer indication:", layer_premium)
assert events.quota_share.sum() == 150
assert events.occurrence_layer.sum() == 100
assert stop_loss == 200
assert quota_net_premium == 200 and layer_premium == 125

# A separate comparable historical quarter supplies 400 / 350.
# The cedant reports a delayed quarter: historical final/reported ratio is
# stipulated rather than estimated from a reliable sample.
inward = pd.DataFrame({"quarter": ["Q1", "Q2"], "reported": [100.0, 200.0],
                       "selected_factor": [1.0, 400 / 350], "paid": [100.0, 80.0]})
inward["ultimate"] = inward.reported * inward.selected_factor
inward["unpaid"] = inward.ultimate - inward.paid
print("Inward reinsurance estimate:\n", inward.to_string(index=False))
delayed_quarter = inward.set_index("quarter").loc["Q2"]
assert abs(delayed_quarter["ultimate"] - 1600 / 7) < 1e-10
assert abs(delayed_quarter["unpaid"] - 1040 / 7) < 1e-10

# Compare a loss-and-expense underwriting result with cash on the same book.
# Assume all premiums and expenses are paid in cash and no other cash flows.
accounts = pd.DataFrame({"earned_premium": [1000.0], "incurred_loss": [650.0],
                         "expenses": [250.0], "claims_paid": [400.0]})
accounts["underwriting_result"] = (
    accounts.earned_premium - accounts.incurred_loss - accounts.expenses
)
accounts["cash_change"] = accounts.earned_premium - accounts.claims_paid - accounts.expenses
accounts["cash_less_underwriting"] = accounts.cash_change - accounts.underwriting_result
accounts["incurred_unpaid"] = accounts.incurred_loss - accounts.claims_paid
assert accounts.cash_less_underwriting.equals(accounts.incurred_unpaid)
print("Simplified financial comparison:\n", accounts.to_string(index=False))
assert accounts.loc[0, "underwriting_result"] == 100
assert accounts.loc[0, "cash_change"] == 350
```

**R:**

```{.r #reinsurance-accounts-r}
# Synthetic reinsurance and insurance-result comparisons; amounts in £000.
library(dplyr)
library(tibble)

# Three claims belong to the same annual aggregate, each a separate occurrence.
# The occurrence layer has sufficient reinstatement, at zero added premium.
quota <- 0.25
events <- tibble(event = c("A", "B", "C"), gross = c(100, 200, 300)) |>
  mutate(
    quota_share = gross * quota,
    occurrence_layer = pmin(pmax(gross - 100, 0), 50)
  )
annual_gross <- sum(events$gross)
quota_total <- sum(events$quota_share)
occurrence_total <- sum(events$occurrence_layer)
cat("Annual gross, quota and occurrence totals (£000):", annual_gross, quota_total, occurrence_total, "\n")
stop_loss <- min(max(annual_gross - 300, 0), 200)
print(events)
cat("Annual aggregate stop-loss recovery:", stop_loss, "\n")

# Illustrative annual prices: quota premium less commission, and an
# occurrence layer using this single year as a stipulated expected recovery.
quota_premium <- 1000 * quota
commission <- quota_premium * .20
quota_net_premium <- quota_premium - commission
cat("Gross ceded premium and commission (£000):", quota_premium, commission, "\n")
layer_premium <- occurrence_total / (1 - 0.20)
cat("Reinsurer quota premium net of ceding commission:", quota_net_premium,
    "\n")
cat("Occurrence-layer indication:", layer_premium, "\n")
stopifnot(
  sum(events$quota_share) == 150, sum(events$occurrence_layer) == 100,
  stop_loss == 200
)
stopifnot(quota_net_premium == 200, layer_premium == 125)

# A separate comparable historical quarter supplies 400 / 350.
# The cedant reports a delayed quarter: the historical final/reported ratio
# is stipulated rather than estimated from a reliable sample.
inward <- tibble(
  quarter = c("Q1", "Q2"), reported = c(100, 200),
  selected_factor = c(1, 400 / 350), paid = c(100, 80)
) |>
  mutate(ultimate = reported * selected_factor, unpaid = ultimate - paid)
print(inward)
delayed_quarter <- inward |> filter(quarter == "Q2")
stopifnot(
  abs(delayed_quarter$ultimate - 1600 / 7) < 1e-10,
  abs(delayed_quarter$unpaid - 1040 / 7) < 1e-10
)

# Compare a loss-and-expense underwriting result with cash on the same book.
# Assume all premiums and expenses are paid in cash and no other cash flows.
accounts <- tibble(
  earned_premium = 1000, incurred_loss = 650,
  expenses = 250, claims_paid = 400
) |>
  mutate(
    underwriting_result = earned_premium - incurred_loss - expenses,
    cash_change = earned_premium - claims_paid - expenses,
    cash_less_underwriting = cash_change - underwriting_result,
    incurred_unpaid = incurred_loss - claims_paid
  )
print(accounts, width = Inf)
stopifnot(accounts$cash_less_underwriting == accounts$incurred_unpaid)
stopifnot(accounts$underwriting_result == 100, accounts$cash_change == 350)
```

## From Estimates to Financial Decisions {#from-estimates-to-financial-decisions}

The same contract can produce several numbers at one date. A **price** is an estimate of the premium needed for future cover under selected assumptions; it is not an amount already owed for an incurred claim. The £200,000 unpaid claims estimate in the reserving example concerns past events and is nominal, undiscounted and loss-only. A **remaining-coverage liability** concerns services and obligations still to be provided. An accounting liability depends on the applicable reporting rules, while **capital** is a buffer or requirement defined for a particular purpose and risk horizon. Neither is the premium or the unpaid amount. The distinction matters when communicating a model result: a management cash forecast, an accounting balance and a regulatory capital requirement have different boundaries even when they share data.

The IFRS Foundation's [IFRS 17 key terms](https://www.ifrs.org/supporting-implementation/supporting-materials-by-ifrs-standards/ifrs-17/key-terms/) distinguish liability for remaining coverage from liability for incurred claims. Its [2018 educational overview of the general accounting model](https://www.ifrs.org/content/dam/ifrs/project/insurance-contracts/ifrs-standard/ifrs-17-accounting-model-a3-jan-2018.pdf) shows fulfilment cash flows, including time value and an adjustment for non-financial risk, and the contractual service margin for remaining service. Other rules and eligible simplified approaches also matter. The following cash illustration is not an IFRS 17 measurement, and its simple shortfall is not an IFRS provision. Check the standard, local adoption and reporting date before applying an accounting treatment.

Prudential requirements also differ. As checked on 16 December 2026, the [Bank of England's insurance aggregate data report](https://www.bankofengland.co.uk/statistics/insurance-aggregate-data-report) reports solvency capital requirement (SCR) coverage as eligible own funds divided by SCR and separately lists technical provisions among liabilities. Australia's [APRA GPS 110](https://www.apra.gov.au/standards/gps-110) sets a prudential capital requirement using a prescribed capital amount and any supervisory adjustment; its standard method includes several risk charges and an aggregation benefit. In the United States, the [NAIC's risk-based capital overview](https://content.naic.org/insurance-topics/risk-based-capital) describes a statutory minimum linked to insurer size and risk and cautions against using it alone to determine solvency. These are high-level comparisons, not interchangeable formulas; scope, effective version, entity and local rules matter.

The same £200,000 unpaid estimate should be read alongside the other questions, not substituted for them. The comparison uses the case's dates and assumptions; the reporting rows describe purposes rather than calculated statutory balances.

| Measure | Question and date | Basis and limitation |
|---|---|---|
| Price | What premium for cover beginning 1 March 2025? | Prospective loss, expenses and margin; the indication depends on the selected trend and catastrophe allowance. |
| Incurred-claims estimate | What remains for the 2024 accident year at 31 December 2024? | £200,000 gross nominal unpaid, based on a selected ultimate; not a booked accounting balance. |
| Reporting liability | What is measured for incurred claims and remaining service at a reporting date? | Applicable accounting rules define cash flows, timing and risk adjustments; the nominal case alone is insufficient. |
| Prudential capital | What eligible resources and requirement apply at a prudential valuation date? | Jurisdiction-specific measures and risks; neither the nominal reserve nor the toy stress is an SCR. |

### From an Annual Loss Distribution to a Risk Measure

A single stress asks what happens under one specified outcome. A loss distribution assigns probabilities to a set of possible outcomes over a defined horizon and basis. To use one for capital planning, state the horizon, whether losses are gross or retained after reinsurance, which expenses and existing obligations are included, and what resources already fund the expected loss. Rank the annual losses from smallest to largest and accumulate their probabilities. A quantile at a chosen probability is the smallest loss at which the cumulative probability reaches that level. In a discrete catalogue, several probability levels may select the same loss, and the convention for ties matters.

The difference between that quantile and the mean already funded is an illustrative unexpected-loss buffer under those assumptions. It is not the quantile of profit if premiums, expenses, assets or other liabilities also vary. Nor does it describe how severe outcomes beyond the quantile can be. A tail average, defined with a stated convention for probability mass at the threshold, considers losses beyond that point and may lead to a different decision. Apply the treaty to every event in every model year before recomputing annual retained losses: subtracting an average recovery from a gross quantile is generally not equivalent. Reinstatement terms, aggregate caps, recovery delays and counterparty default can alter the retained distribution or the available cash.

For a concrete calculation, use the five equally weighted annual catastrophe totals in the earlier table, in £000. Sorted gross totals are 0, 100, 250, 300 and 400; sorted retained totals are 0, 100, 100, 150 and 200. At an 80% threshold the fourth observation is the smallest value whose cumulative probability reaches that level: 300 gross and 150 retained. The gross mean is 210 and the retained mean is 110, so the respective excesses over the funded means are 90 and 40. The [paired catastrophe checks](#catastrophe-python) reproduce these values. They measure catastrophe loss only: they omit ordinary-loss variation, assets, other risks, treaty cost and recovery failure. The treaty reduces this particular excess, but five stipulated years cannot establish the true effect on an extreme tail.

![Five ordered annual catastrophe losses in thousands of pounds: gross 0, 100, 250, 300 and 400; retained 0, 100, 100, 150 and 200. The fourth rank is the 80 percent quantile.](figures/gross_retained_rank.png){width=100%}

Suppose management has funded the retained mean of £110,000 and can set aside a further £35,000 for this loss alone. Under this five-year illustration, the 80% retained quantile of £150,000 is £5,000 above the £145,000 total funding, so the proposed buffer falls short of that particular threshold. A £40,000 buffer reaches it, but the highest illustrated retained year is £200,000: that year still exceeds mean plus buffer by £50,000. With equal 20% year weights and no tie at the retained threshold, the average of the top 20% of observations is £200,000; the corresponding gross top-20% average is £400,000. These tail averages describe just one observation each, so neither the apparent reduction nor a threshold pass establishes reliable protection. Before choosing an action, check other risks, dependence, treaty cost and collectability, the decision horizon and the effect of replacing or reweighting a severe year; this illustration supplies no regulatory confidence level.

The ranked curves compare distributions, not matched years: at the fourth rank the gross loss is 300 and the retained loss is 150. The table above retains the year-by-year pairing.

The small event-year catalogue in the catastrophe section makes the mechanics visible but cannot support a reliable extreme quantile: changing a single stipulated year can change the selected tail outcome substantially. Compare the gross and treaty-adjusted annual results and their assumptions before drawing a conclusion about protection. A management buffer based on this illustration is not regulatory capital: a prudential requirement has its own confidence standard, risk aggregation, valuation and eligible-resource rules. The dated cash stress below instead answers whether specified cash flows meet a management trigger. A portfolio can pass that stress and still have material unexamined outcomes, or have sufficient long-term resources while facing a near-term liquidity shortfall.

### Historical Recovery Is Not Cash

Return to the 31 December 2024 accident-year snapshot. Of the £600,000 gross ultimate, stipulate that the historical catastrophe event accounts for £200,000 paid, £50,000 case outstanding, and a further £50,000 development to ultimate. The event's £300,000 ultimate is a subset of the portfolio ultimate. The stated occurrence layer recovers £150,000 at ultimate; assume no recovery has yet been collected and the full amount is recoverable. Gross portfolio unpaid is £200,000; subtracting the £150,000 expected outstanding recovery gives a net unpaid economic comparison of £50,000. Gross ultimate less ceded ultimate is £450,000 and, with no recovery collected, net paid is £400,000. These are loss-only nominal figures, not a conclusion that a particular reporting framework permits net presentation or recognises precisely this asset.

Why can the £150,000 receivable exceed the event's £100,000 remaining gross payments? With £200,000 already paid on the occurrence, £100,000 of payments lie above the retention. We assume no reimbursement yet. A further £50,000 of the future £100,000 exhausts the layer. The event alone contributes −£50,000 to the net unpaid comparison, offset by £100,000 ordinary gross unpaid. This is a timing effect on recoveries. Both groups still have positive gross unpaid.

A reinsurance recoverable needs its own estimate: treaty attachment, event definition, claim allocation, timing, collateral, counterparty and collectability can all matter. The insurer still owes valid policyholder claims even if the reinsurer pays late or defaults. The [NAIC reinsurance overview](https://content.naic.org/insurance-topics/reinsurance) discusses risk transfer and regulatory credit; requirements depend on the jurisdiction and arrangements. A receivable is not cash. For comparison, the prior-based reserving method gives about £608,333 gross ultimate and £208,333 gross unpaid. Do not automatically combine that alternative portfolio estimate with the chain-ladder event allocation: a consistent event-level alternative and treaty analysis would be needed.

A separate allocation sensitivity holds the portfolio's £600,000 gross ultimate and £400,000 paid fixed but supposes the selected historical event ultimate is £240,000 rather than £300,000; the £60,000 difference is attributed to other loss. Keeping £200,000 paid and £50,000 case on the same 50 claims leaves £40,000 event unpaid, implying a £10,000 release. Ordinary unpaid rises to £160,000. Under the same occurrence layer, recovery falls from £150,000 to £140,000, so gross unpaid remains £200,000 while the loss-only net unpaid comparison rises from £50,000 to £60,000. This is an allocation assumption, not evidence that the revised split is correct. If the £140,000 is collectible but received after the cash horizon, it can remain an estimated receivable while contributing no cash during that horizon; accounting recognition and discounting require their own basis. The allocation and settlement date can therefore change reinsurance and liquidity conclusions without changing gross loss.

A dated reconciliation makes the timing distinction concrete. This is a separate loss-only vignette, not an extra flow in the later cash scenario. At 31 December 2024, suppose opening cash is £1 million and gross unpaid is £200,000. In the baseline, the selected £150,000 recovery is fully collectible and received on 31 December 2025. In the alternative allocation, the £140,000 recovery is fully collectible but not received until 1 March 2026. Stipulate that the full £200,000 gross claim is paid on 1 June 2025, no other flows occur, and both recoverables are recognised at their nominal stated amounts for this comparison. At the 2025 year-end horizon, baseline cash is £950,000 and its receivable is zero; alternative cash is £800,000 and its receivable is £140,000. Gross unpaid is zero in both. Cash plus the assumed receivable is therefore £950,000 versus £940,000: the £10,000 difference is the changed allocation, while the £140,000 timing delay explains the much larger cash difference. On 1 March 2026, assuming no other flows and full collection, the alternative has £940,000 cash and no receivable. These are undiscounted bookkeeping assumptions, not an accounting opinion: recognition, present value, credit risk, payment date and treaty terms require separate evidence and applicable rules.

**Code stage: Recovery.** This first stage begins the complete standalone scripts.

**Python:**

```{.python #risk-python}
"""Synthetic dated cash and liability comparisons, amounts £000 unless noted."""
# A recoverable and available cash serve different purposes in a liquidity decision.

from datetime import date
from math import isclose as _isclose

import pandas as pd

def isclose(a, b, abs_tol=1e-8):
    return _isclose(a, b, rel_tol=0, abs_tol=abs_tol)

# Historical 2024 accident year at 31 December 2024, loss-only.
paid = 400
incurred = 500
ultimate = 600
prior = 650
cdf = 1.2
bf = incurred + prior * (1 - 1 / cdf)
# The first 50 C1 records share the event. Each has 4 paid and 1 in case.
event_paid, event_case, event_ultimate = 50 * 4, 50 * 1, 300

assert 0 <= event_paid <= event_ultimate <= ultimate and event_case >= 0
recover = min(max(event_ultimate - 100, 0), 150)
# Subtract paid claims first; a recoverable reduces net unpaid, not gross.
gross_unpaid = ultimate - paid
collected = 0
receivable = recover - collected
net_unpaid = gross_unpaid - receivable
net_paid = paid - collected
net_ultimate = ultimate - recover
event_development = event_ultimate - event_paid - event_case
event_net_unpaid = event_ultimate - event_paid - receivable
ordinary_unpaid = gross_unpaid - (event_ultimate - event_paid)
print("Net paid, ultimate, event development, event and ordinary unpaid (£000):",
      net_paid, net_ultimate, event_development, event_net_unpaid, ordinary_unpaid)

print('BF ultimate and unpaid (£000):', bf, bf - paid)
print('Gross unpaid, recoverable and net unpaid (£000):',
      gross_unpaid, receivable, net_unpaid)

```

**R:**

```{.r #risk-r}
# Synthetic dated cash and liability comparisons, amounts £000 unless noted.

# A recoverable and available cash serve different purposes in a liquidity
# decision.

library(dplyr)
library(tibble)
paid <- 400
incurred <- 500
ultimate <- 600
prior <- 650
cdf <- 1.2
bf <- incurred + prior * (1 - 1 / cdf)
# The first 50 C1 records share the event. Each has 4 paid and 1 in case.
event_paid <- 50 * 4
event_case <- 50 * 1
event_ultimate <- 300

stopifnot(event_paid >= 0, event_paid <= event_ultimate,
          event_ultimate <= ultimate, event_case >= 0)
recover <- min(max(event_ultimate - 100, 0), 150)
# Subtract paid claims first; a recoverable reduces net unpaid, not gross.
gross_unpaid <- ultimate - paid
collected <- 0
receivable <- recover - collected
net_unpaid <- gross_unpaid - receivable
net_paid <- paid - collected
net_ultimate <- ultimate - recover
event_development <- event_ultimate - event_paid - event_case
event_net_unpaid <- event_ultimate - event_paid - receivable
ordinary_unpaid <- gross_unpaid - (event_ultimate - event_paid)
print(list(net_paid = net_paid, net_ultimate = net_ultimate,
           event_development = event_development, event_net_unpaid = event_net_unpaid,
           ordinary_unpaid = ordinary_unpaid))

print(list(bf = bf, bf_unpaid = bf - paid))
print(list(
  gross_unpaid = gross_unpaid, recoverable = receivable,
  net_unpaid = net_unpaid
))

```

### A Dated Cash and Stress Scenario

The following is a projection **from the 31 December 2024 snapshot through 1 March 2026**, with money in £000. It deliberately freezes that snapshot and ignores the later C2 report already introduced; this is a counterfactual illustration, not a 2025 actual result. In an actual 2025 review, include the newly reported claim, update the development age and event allocation, and reselect assumptions. Suppose opening cash is 1,000, other liabilities are 300, and the assumed fully collectible historical recovery is recorded as a 150 asset against 200 gross unpaid. This simplified opening surplus is 650. It omits discounting, tax, investment income, asset changes and other accounting adjustments.

For the future coverage case, suppose 1,000 policy-years are written at the earlier net indication of £764.29 per policy-year, giving approximately 764.29 premium. Treat 25% of premium as cash expenses, approximately 191.07. Stipulate that the historical 200 gross unpaid is paid and the 150 recovery is collected in 2025; no further historical loss or recovery remains. Future expected ordinary losses, retained catastrophe losses and treaty cost total 535, using the earlier net pricing basis. Suppose all future premium, expenses, losses and treaty cost also settle in the period, with no closing insurance reserves. These timing assumptions are intentionally unrealistic for many books and are essential to this arithmetic; the scenario treats cash flows through the end of the future coverage period as nominal amounts without intra-period timing.

The base closing cash is approximately 988.21. The highest retained catastrophe year is 200, compared with the 110 mean already included in the future cost. Subtract the **incremental** 90 stress to obtain approximately 898.21 cash. After the other 300 liability, the simplified closing surplus is approximately 598.21. Paying historical claims and funding a future loss can both appear because they concern different periods. Subtracting the full 200 stress after already including the 110 expected catastrophe cost would count that mean twice. The result is a cash arithmetic scenario, not an actual or forecast outcome, a solvency capital requirement, an IFRS result or a calibrated risk measure.

Now suppose only 120 of the historical recovery is collected during the period and no later recovery is assumed: stressed closing surplus falls by 30 to approximately 568.21, other inputs fixed. The lost 30 is not an additional gross claim payment. Alternatively, the 10% higher insured-value catastrophe case gives net premium 780, expected future net cost 546 and incremental stress 79; under the same simplified cash assumptions, stressed closing surplus is 610. This does not say higher insured value improves risk in general: the assumed premium and treaty cost are held to the simplified calculations and the finite event set has a changing mean. Suppose management has chosen a purely internal trigger of 580 for this defined stressed closing surplus. The baseline 598.21 is about 18.21 above it, so management provisionally continues the plan but monitors recovery and liquidity; passing this test is not a solvency conclusion. Later, evidence suggests only 120 of the recovery will be collected with no later receipt. The revised 568.21 is about 11.79 below the trigger. Management pauses a proposed discretionary distribution, investigates the treaty and counterparty, and updates the cash forecast and alternatives before deciding whether to arrange funding or reduce exposure. The trigger is hypothetical, not a regulatory threshold or a recommended level; the estimate and the adverse recovery assumption remain uncertain. The higher-value scenario's 610 exceeds the trigger under different assumptions, but is not evidence that the portfolio is safer. These scenarios are not confidence limits.

<a id="update-the-decision-after-c2"></a>

Return to the 1 February 2025 ledger and vary the recovery assumption separately from the C2 update. Start with full collection as a comparison, then carry forward the warning about £120,000 receipts. The observed ledger contains £410,000 paid and £540,000 incurred. Use the already introduced hypothetical later-age 1.10 factor, giving £594,000 ultimate and £184,000 remaining gross unpaid. Keep C2 in the ordinary group. Assume no recovery has been collected and the full £150,000 is still collectible. Assume the £10,000 C2 payment was made from the former £1 million opening cash, leaving £990,000, with no other intervening flows. These explicit assumptions are required for an updated calculation; the historical event allocation and pattern still need evidence. The event still has £100,000 gross unpaid. Ordinary gross unpaid is £294,000 less £210,000 paid, or £84,000. Deducting the uncollected £150,000 from the combined £184,000 leaves £34,000 net unpaid.

For the same prospective 1,000 policy-years and one-year cost trend, the revised ordinary allowance is £308,700. Add the £110,000 retained catastrophe mean and £110,000 treaty cost to get £528,700 net expected loss and treaty cost, before the same expense and margin load. The gross indication is (£308,700 + £210,000) / (0.70 × 1,000) = £741 per policy-year. The net indication becomes approximately £755.29 per policy-year. On the deliberately simplified settlement basis used earlier, collect £150,000, pay the £184,000 outstanding historical claims, receive this premium, pay 25% premium expenses and £528,700 expected future cost, and add the £90,000 incremental catastrophe stress. After the same £300,000 other liability the stressed closing surplus is approximately £603,764. This calculation assumes no closing claim or coverage reserves and ignores investment, tax and intra-period timing; it is not an accounting balance or regulatory capital figure.

If the earlier collection warning still applies, use £120,000 with no further receipt. The gross unpaid and future prices stay fixed. Net unpaid rises to £184,000 − £120,000 = £64,000. The £30,000 reduction in receipts lowers stressed surplus to about £573,764, leaving a gap of £6,236 below the £580,000 trigger. The [February checks](#model-decision-python) show both scenarios.

Full collection clears the trigger only on the stated assumptions. The late report itself warrants checking reporting lags and case adequacy before authorising a distribution. With reduced receipts the trigger also fails. Management pauses the proposed distribution, checks the treaty and counterparty evidence and updates the funding plan. Compare £603,764 with the frozen £598,214 only under full collection at both dates. The £10,000 payment, revised factor and prospective premium have changed together. Neither surplus is an observed outcome.

**Code stage: Cash.** Continue from the [recovery stage](#risk-python) for the frozen December scenarios. Read the opening surplus, all three stressed surpluses and trigger margins before the checks against the original amounts. The separate [February checks](#model-decision-python) use the updated ledger.

**Python:**

```{.python #risk-cash-python}
# Nominal scenario cash, not an accounting or regulatory valuation.
opening_cash, other_liability = 1000, 300
# Compare assets and liabilities at the same valuation date before applying stresses.
opening_surplus = opening_cash + receivable - gross_unpaid - other_liability
print("Opening surplus (£000):", opening_surplus)

# For the recovery shortfall, hold future cost and stress fixed.
def cash_scenario(net_rate, future_cost, stress_increment, recovery_cash=receivable):
    premium = net_rate * 1000 / 1000  # 1,000 policy-years; pounds to £000
    expenses = premium * .25
    base = (opening_cash - gross_unpaid + recovery_cash + premium
            - expenses - future_cost)
    stress = base - stress_increment
    return {"premium": premium, "expenses": expenses, "base_cash": base,
            "stressed_cash": stress, "stressed_surplus": stress - other_liability}

# Use the earlier pricing inputs for this frozen snapshot.
ordinary_cost, treaty_cost = 315, 110
retained_mean, higher_mean, worst_retained = 110, 121, 200
base_cost = ordinary_cost + retained_mean + treaty_cost
base_stress = worst_retained - retained_mean
base = cash_scenario(base_cost / .70, base_cost, base_stress)

# Sensitivity: only £120k recovery collected; assumptions otherwise fixed.
reduced_receipt = 120
shortfall = cash_scenario(base_cost / .70, base_cost, base_stress, reduced_receipt)
reduced_net_unpaid = gross_unpaid - reduced_receipt
lost_receipt = receivable - reduced_receipt
print("Reduced net unpaid and lost recovery (£000):", reduced_net_unpaid, lost_receipt)

# Higher insured-value event catalogue: expected cost £546k; stress increment £79k.
higher_cost = ordinary_cost + higher_mean + treaty_cost
higher_stress = worst_retained - higher_mean
higher = cash_scenario(higher_cost / .70, higher_cost, higher_stress)

scenarios = pd.DataFrame.from_dict({"base": base, "shortfall": shortfall,
                                    "higher": higher}, orient="index")

print('Cash scenarios (£000):')
print(scenarios.to_string())
print("Costs and incremental stresses (£000):", base_cost, base_stress, higher_cost, higher_stress)

surpluses = scenarios["stressed_surplus"]
# Management trigger is hypothetical and applies to stressed closing surplus.
trigger = 580
trigger_margins = surpluses - trigger
print("Margins above trigger (£000):", trigger_margins)
print('Trigger gaps (£000):', base["stressed_surplus"] - trigger,
      trigger - shortfall["stressed_surplus"])

# Fixed checks for the original historical allocation and cash scenarios.
assert event_development == 50
assert (gross_unpaid, recover, receivable, net_unpaid) == (200, 150, 150, 50)
assert isclose(bf, 1825 / 3) and isclose(bf - paid, 625 / 3)
assert opening_surplus == 650
assert all(isclose(a, b, abs_tol=1e-8) for a, b in zip(
    base.values(), [5350 / 7, 2675 / 14, 13835 / 14, 12575 / 14, 8375 / 14]))
assert reduced_net_unpaid == 80
assert isclose(shortfall["stressed_surplus"], base["stressed_surplus"] - 30)
assert all(
    isclose(a, b, abs_tol=1e-8) for a, b in zip(higher.values(), [780,195,989,910,610])
)
assert surpluses["shortfall"] < surpluses["base"]
assert base["stressed_surplus"] > trigger and shortfall["stressed_surplus"] < trigger
assert isclose(base["stressed_surplus"] - trigger, 255 / 14)
assert isclose(trigger - shortfall["stressed_surplus"], 165 / 14)
```

**R:**

```{.r #risk-cash-r}
# Nominal scenario cash, not an accounting or regulatory valuation.
opening_cash <- 1000
other_liability <- 300
# Compare assets and liabilities at the same valuation date before applying
# stresses.
opening_surplus <- opening_cash + receivable - gross_unpaid - other_liability
print(list(opening_surplus = opening_surplus))
# For the recovery shortfall, hold future cost and stress fixed.
cash_scenario <- function(
  net_rate, future_cost, stress_increment, recovery_cash = receivable
) {
  premium <- net_rate * 1000 / 1000 # 1,000 policy-years, pounds to £000
  expenses <- premium * .25
  base <- opening_cash - gross_unpaid + recovery_cash + premium -
    expenses - future_cost
  stress <- base - stress_increment
  tibble(
    premium = premium, expenses = expenses, base_cash = base,
    stressed_cash = stress, stressed_surplus = stress - other_liability
  )
}
# Use the earlier pricing inputs for this frozen snapshot.
ordinary_cost <- 315
treaty_cost <- 110
retained_mean <- 110
higher_mean <- 121
worst_retained <- 200
base_cost <- ordinary_cost + retained_mean + treaty_cost
base_stress <- worst_retained - retained_mean
base <- cash_scenario(base_cost / .70, base_cost, base_stress)

reduced_receipt <- 120
shortfall <- cash_scenario(base_cost / .70, base_cost, base_stress, reduced_receipt)
reduced_net_unpaid <- gross_unpaid - reduced_receipt
lost_receipt <- receivable - reduced_receipt
print(list(reduced_net_unpaid = reduced_net_unpaid, lost_receipt = lost_receipt))

higher_cost <- ordinary_cost + higher_mean + treaty_cost
higher_stress <- worst_retained - higher_mean
higher <- cash_scenario(higher_cost / .70, higher_cost, higher_stress)

scenarios <- bind_rows(
  base = base, shortfall = shortfall,
  higher = higher, .id = "scenario"
)

print("Cash scenarios (£000):")
print(as.data.frame(scenarios))
cat("Costs and incremental stresses (£000):", base_cost, base_stress, higher_cost, higher_stress, "\n")

# Management trigger is hypothetical and applies to stressed closing surplus.
trigger <- 580
trigger_margins <- scenarios |> transmute(scenario, margin = stressed_surplus - trigger)
print(trigger_margins)
print(list(
  trigger_above = base$stressed_surplus - trigger,
  trigger_below = trigger - shortfall$stressed_surplus
))

# Fixed checks for the original historical allocation and cash scenarios.
stopifnot(event_development == 50)
stopifnot(
  gross_unpaid == 200, recover == 150, receivable == 150, net_unpaid == 50,
  abs(bf - 1825 / 3) < 1e-8, abs(bf - paid - 625 / 3) < 1e-8
)
stopifnot(
  opening_surplus == 650,
  all(abs(unlist(base, use.names = FALSE) -
    c(
      5350 / 7, 2675 / 14, 13835 / 14, 12575 / 14,
      8375 / 14
    )) < 1e-8)
)
stopifnot(
  reduced_net_unpaid == 80,
  abs(shortfall$stressed_surplus -
        (base$stressed_surplus - 30)) < 1e-8
)
higher_targets <- c(780, 195, 989, 910, 610)
stopifnot(all(abs(unlist(higher, use.names = FALSE) - higher_targets) < 1e-8))
stopifnot(scenarios$stressed_surplus[scenarios$scenario == "shortfall"] <
            scenarios$stressed_surplus[scenarios$scenario == "base"])
stopifnot(
  base$stressed_surplus > trigger, shortfall$stressed_surplus < trigger,
  abs(base$stressed_surplus - trigger - 255 / 14) < 1e-8,
  abs(trigger - shortfall$stressed_surplus - 165 / 14) < 1e-8
)

```

### Time, Inflation and Liquidity

Cash paid later has a different value today. As a separate example, a certain £100,000 payment in exactly one year discounted at an assumed annual 5% has a present value of approximately £95,238. This is 100,000 divided by 1.05. The rate, timing and certainty are assumptions; an appropriate reporting discount rate depends on the valuation purpose and applicable rules. Higher expected claims inflation can increase nominal future payments, while a higher discount rate can reduce their present value; neither effect should be counted twice if already embedded in projected cash flows. Discounting a nominal estimate without matching the cash-flow basis and dates is not a complete valuation.

For a side-by-side purpose check, the £184,000 updated unpaid amount is an undiscounted selected claim estimate. Under the IFRS 17 general model, the incurred-claims liability involves fulfilment cash flows including timing and non-financial risk adjustment; the remaining-coverage liability addresses future service and may include a contractual service margin. The illustrative nominal £184,000 alone therefore does not determine either IFRS balance. For prudential analysis, technical provisions and eligible own funds are measured under the applicable regulatory rules and assessed against the SCR; the PRA's report separates those balance-sheet and coverage measures. An accounting adjustment, a prudential risk measure and the management cash surplus answer different questions; we have not supplied the inputs to calculate actual IFRS balances, eligible own funds or SCR.

The preceding discounted payment is a time-value calculation, not an IFRS 17 balance: it supplies neither complete cash flows nor the required risk adjustment and other measurement inputs. Separately suppose a management illustration has assets of £130,000 and liabilities of £100,000 on a consistent stated basis, leaving £30,000, and compares that amount with a hypothetical internal requirement of £25,000. The ratio is 120%. This only explains the arithmetic of a coverage comparison. Accounting assets less liabilities are not automatically eligible regulatory own funds, the £25,000 is not an SCR, and no jurisdiction's capital formula has been applied. Ask which measurement basis, date, recoverability and rule each question needs before combining figures.

A simple future-cover comparison also needs a boundary. If expected future premium is £90,000 and expected cost is £100,000 on a consistent nominal basis, the £10,000 gap is a warning to investigate an unprofitable remaining obligation. It is not by itself a calculated unexpired-risk provision or an IFRS 17 onerous-group loss: expenses, existing balances, contract grouping, discounting and applicable rules can change the result. A policy can have both an old-claim obligation and remaining cover, so identify the period and cash flows before adding any figures.

To show the conditional logic of a provision on one *specified simplified basis*, suppose expected claims and related expenses for unexpired policies are £100,000, the relevant unearned premium provision is £90,000, deferred acquisition costs and further premiums receivable are zero, and no other adjustment applies. The excess is £10,000; if expected costs were £80,000 instead, this simple excess would be zero. The [HMRC general insurance manual's unexpired-risk discussion](https://www.gov.uk/hmrc-internal-manuals/general-insurance-manual/gim2130) describes the relevant comparison in its annual-accounting context. This is an illustration of that stated comparison, not a claim that the calculation is an IFRS 17 onerous-group measure or that the manual supplies every current reporting rule. Verify the applicable accounting basis, aggregation, balances and effective requirements.

A separate investment comparison shows why assumed return matters. If £100,000 earns a certain 5% for one year it becomes £105,000; at a certain 3% it becomes £103,000. Against an assumed £104,000 payment at that same date, the first leaves £1,000 and the second is £1,000 short. These are stipulated annual returns and a certain payment, with no tax, default, reinvestment, price change or intervening cash flow. A higher assumed return is not a free correction for an underfunded or illiquid obligation; assets and liabilities can change together. Reinvestment rates and liquidity may differ materially from either fixed assumption.

Asset–liability management asks whether assets can meet liabilities as they fall due as well as whether their total values appear adequate. Long-dated assets, a concentrated reinsurer receivable or unexpectedly fast claim payments can create a liquidity problem even when a simplified surplus is positive. Examine payment timing, asset maturities, marketability, collateral and adverse scenarios together; a liquid cash balance at the end of one toy scenario says nothing about a shortfall earlier in the year. [IAIS's asset–liability management definition](https://www.iais.org/?glossary=asset-liability-management-alm) describes this as coordinated management of assets and liabilities. This illustration does not prescribe an investment strategy.

Consider a separate illustrative cash schedule, not an extra cash flow in the preceding scenario. At 1 June 2025 there is £20,000 available cash and a £50,000 claim payment due that day. A £100,000 asset matures on 1 July 2025, with no other cash flows assumed. The claim-date gap is £30,000 despite the asset's larger nominal maturity value. One hypothetical response is to arrange £30,000 of temporary funding until maturity, subject to availability, repayment and financing costs. Alternatively, if part of the asset can be sold immediately for 98% of its face amount, selling approximately £30,612 of face value yields £30,000 before other costs: the implied discount is about £612. These are arithmetic choices under stipulated terms, not a recommendation or evidence that funding or a sale is available. The example does not model intraday flows, market risk, collateral, other liabilities or future liquidity.

<a id="a-recovery-can-be-an-asset-and-still-arrive-too-late"></a>

Use a separate hypothetical stress, with amounts in £000, not extra flows in the earlier case. At 1 May 2025 cash is 100 and a fully collectible 60 recovery is recognised at its nominal amount; there are no other flows. Pay 80 of gross claims on 1 June: cash becomes 20, while the 60 receivable remains. Receive 40 on 1 July and the remaining 20 on 1 October; cash then becomes 60 and 80, and the receivable falls to 20 and zero. Gross claim payment and ceded recovery are distinct flows. Counting the 60 receivable as cash on 1 June would hide the gap; counting it again when received would double count the asset. The assumed recognition and full collection are teaching assumptions, not an accounting opinion.

Suppose management's internal minimum cash balance for this particular exercise is 30. The balance falls 10 below that threshold on 1 June, even though it recovers above the threshold in July. A fictional claims lead confirms payment timing, the reinsurance lead checks treaty documentation and collection dates, and the treasury owner tests committed funding or an asset sale before the claim falls due. If the facility is discretionary or collateral is required, the team tests those conditions under the same stress instead of assuming it will be available. The finance and risk owners report the timing, assumptions and remaining uncertainty to the person authorised to decide; they revisit the plan when receipts or payments change. Roles, threshold and flows are illustrative and do not establish a regulatory liquidity requirement.

Now combine an asset maturity with a delayed recovery in a *separate* stress. At 1 May 2025 cash is 100 and a further asset of 25 is due to mature on 1 July. A gross claim of 80 is payable on 1 June. A fully collectible historical recovery of 60 is assumed recognised at face value: 40 will arrive on 15 July and 20 on 1 October. No other flows, financing costs or investment changes occur. Without funding, cash moves from 100 to 20 on 1 June, then to 45 on 1 July after maturity, 85 on 15 July and 105 on 1 October. The receivable is 60 until 15 July, then 20 until October. The maturity improves cash before the recovery arrives but cannot meet the claim-date floor of 30: the shortfall is 10 on 1 June. Counting the maturity or the recovery as available on 1 June is the failure.

Suppose an authorised treasury officer can draw a committed 10 facility on 1 June and repay it from the 1 July maturity, with no interest or fees in this arithmetic. Cash is then 30 on 1 June, 45 after maturity and repayment, 85 after the first recovery and 105 after the second. The borrowing is a liability until repaid; it is not income or a new recovery. The officer verifies the facility's availability and maturity before the claim falls due, tells the risk owner about the temporary breach avoided, and obtains approval under the hypothetical delegation. If the facility is unavailable or the maturity delayed, the contingency is to seek authorised alternative funding or a sale on verified terms; its availability and cost are not assumed. Monitor claim timing and collection and recalculate before releasing cash. This is a liquidity decision under stipulated dates, not a financial-reporting or regulatory solvency calculation.

Solvency and liquidity are connected but distinct. A receivable, an accounting liability and eligible regulatory own funds each depend on their respective recognition and valuation rules; this cash schedule computes none of them. The PRA's [2026 Dynamic General Insurance Stress Test](https://www.bankofengland.co.uk/prudential-regulation/publication/2026/november/dygist-2026) describes timing of claims and recoveries, dependency on reinsurance and the executability of management actions under its particular scenario. Its results cannot be transferred as probabilities or capital requirements for this synthetic book. The IAIS [Insurance Core Principles, ICP 16](https://www.iais.org/uploads/2024/12/IAIS-ICPs-and-ComFrame-adopted-in-December-2024.pdf) discuss risk appetite and interdependent risks as supervisory principles; local rules and the insurer's circumstances govern their application.

**Code stage: Liquidity.** Continue from the preceding stage; its inputs and imports are needed. The complete standalone scripts contain all stages.

**Python:**

```{.python #risk-liquidity-python}
# Separate liquidity vignette, not a component of the preceding cash scenario.
claim_date = date(2025, 6, 1)
maturity_date = date(2025, 7, 1)
liquid_cash, claim_due, maturing_asset = 20, 50, 100

assert claim_date < maturity_date and maturing_asset > claim_due
liquidity_gap = max(claim_due - liquid_cash, 0)
sale_proceeds_fraction = .98
sale_principal = liquidity_gap / sale_proceeds_fraction

sale_proceeds = sale_principal * sale_proceeds_fraction
sale_discount = sale_principal - sale_proceeds
print("Sale proceeds and discount (£000):", sale_proceeds, sale_discount)
print('Liquidity gap and asset sale principal (£000):', liquidity_gap, sale_principal)

assert liquidity_gap == 30 and isclose(sale_principal, 1500 / 49)
assert isclose(sale_principal * sale_proceeds_fraction, liquidity_gap)
assert isclose(sale_principal - liquidity_gap, 30 / 49)
# Separate time-value and remaining-coverage illustrations, not IFRS 17 measures.
pv = 100 / 1.05
future_premium, future_cost = 90, 100

print('One-year present value and simple coverage shortfall (£000):',
      pv, future_cost - future_premium)

assert isclose(pv, 2000 / 21) and future_cost - future_premium == 10
```

**R:**

```{.r #risk-liquidity-r}
# Separate liquidity vignette, not a component of the preceding cash scenario.
claim_date <- as.Date("2025-06-01")
maturity_date <- as.Date("2025-07-01")
liquid_cash <- 20
claim_due <- 50
maturing_asset <- 100

stopifnot(claim_date < maturity_date, maturing_asset > claim_due)
liquidity_gap <- max(claim_due - liquid_cash, 0)
sale_fraction <- .98
sale_principal <- liquidity_gap / sale_fraction

sale_proceeds <- sale_principal * sale_fraction
sale_discount <- sale_principal - sale_proceeds
print(list(proceeds = sale_proceeds, discount = sale_discount))
print(list(liquidity_gap = liquidity_gap, sale_principal = sale_principal))

stopifnot(
  liquidity_gap == 30, abs(sale_principal - 1500 / 49) < 1e-8,
  abs(sale_principal * sale_fraction - liquidity_gap) < 1e-8,
  abs(sale_principal - liquidity_gap - 30 / 49) < 1e-8
)

# Separate time-value and remaining-coverage illustrations, not IFRS 17
# measures.
pv <- 100 / 1.05
future_premium <- 90
future_cost <- 100

print(list(pv = pv, gap = future_cost - future_premium))

stopifnot(abs(pv - 2000 / 21) < 1e-8, future_cost - future_premium == 10)
```

### Monitor, Explain and Revise

![Control cycle: monitor a new report, diagnose reporting lag, re-select assumptions, recalculate reserve and price, and decide and monitor; new evidence returns the process to monitoring.](figures/control_cycle.png){width=100%}

The feedback arrow makes the decision provisional: a further report can start the cycle again.

A control cycle sets assumptions, compares observed exposure, claims, payment lags and recoveries with them, investigates material differences, updates the estimate and communicates the change. The late claim in the ledger is a trigger to review reporting and case adequacy; it does not automatically validate the hypothetical revised factor. Record the valuation date, model version, gross or net basis, responsible judgement and unresolved data gaps, and compare revised outputs with the prior decision. Adverse selection, inflation, exposure mix, catastrophe clustering and counterparty deterioration can affect different parts of the model together. Professional judgement and local requirements remain necessary; checking arithmetic is not professional sign-off.

The C2 example shows the feedback path in a compact form. Each row passes a question to the next; the re-selection remains hypothetical until the relevant evidence is reviewed.

| Control step | C2 action and handoff |
|---|---|
| Monitor | The January report contradicts the assumption that no further claims will be reported. |
| Diagnose | Check the report lag, case estimate, event allocation and other claims for a change in process. |
| Re-select | Compare a later-age pattern and prior with the earlier factor; document why any selection is appropriate. |
| Recalculate | Update the unpaid estimate and the future price on their respective dates and bases. |
| Decide and monitor again | Pause a discretionary distribution pending investigation; revisit the decision as evidence and cash timing change. |

### Exercises and Worked Answers

1. If no historical recovery has been collected and only £120,000 is expected to be collectible, what is the net unpaid comparison? **Answer:** £200,000 gross unpaid less £120,000 expected recovery is £80,000. The separate cash scenario's stressed surplus falls by £30,000 only under its stated settlement assumptions; assess whether recognition and timing also change.
2. A colleague adds the full £200,000 stressed future catastrophe loss to costs already including the £110,000 mean. What is the correction? **Answer:** under this scenario replace the funded mean by the stress, adding only £90,000. Do not apply this shortcut if the base cost did not already include that same mean or if the comparison uses another basis.
3. Would a positive closing surplus prove that a firm can pay an earlier claim? **Answer:** no. An earlier payment can precede premium or reinsurance collection; inspect dated cash flows and liquid assets, not only the closing balance.

The staged standalone programmes implement the historical bridge, both reserving methods, the conditional cash scenarios and the separate time-value examples. Monetary values are £000 except the stated rate in pounds per policy-year. Hand-derived totals and reconciliation identities are checked with absolute tolerance 0.00000001 where needed. These are synthetic inputs, not evidence that the estimates or assumptions are suitable.

To continue the financial-decision narrative before the remaining listings, go to [diversification, model validation and the timing of recoveries](#diversification-model-validation-and-the-timing-of-recoveries). Return here for the implementations and the subsequent sensitivity checks.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<8\baselineskip\newpage\fi
```

The inputs distinguish an unpaid claim, the corresponding recovery and the cash available when payment falls due. The scenario results compare the same claim under different recovery timing assumptions; read the named cash and surplus outputs separately. These are illustrative cash stresses, not a regulatory capital calculation.



### Financial Decision Sensitivities {#model-and-decision-sensitivity-checks}

Run the [omitted-peril stage](#model-risk-python) of `model_risk` first for the base catalogue, treaty function and imports. This second stage checks the historical event allocation and both C2 cash scenarios, then the simplified provision and investment comparisons. Amounts are £000 except the rates in pounds per policy-year. The original catalogue checks follow the February outputs because the base events also set the prospective costs. The hand targets do not establish an accounting treatment.

**Python:**

```{.python #model-decision-python}
# Historical allocation at 31 December. Only the event selection changes.
portfolio_ultimate, portfolio_paid = 600, 400
event_paid, event_case = 200, 50
allocation = pd.DataFrame({"event_ultimate": [300, 240]}, index=["base", "alternative"])
allocation["event_unpaid"] = allocation.event_ultimate - event_paid
allocation["development"] = allocation.event_unpaid - event_case
allocation["ordinary_ultimate"] = portfolio_ultimate - allocation.event_ultimate
allocation["ordinary_paid"] = portfolio_paid - event_paid
allocation["ordinary_unpaid"] = allocation.ordinary_ultimate - allocation.ordinary_paid
allocation["gross_unpaid"] = allocation.event_unpaid + allocation.ordinary_unpaid
allocation["recovery"] = allocation.event_ultimate.map(recovery)
allocation["already_in_layer"] = recovery(event_paid)
allocation["future_recovery"] = allocation.recovery - allocation.already_in_layer
# No collection yet. The paid layer is still part of the receivable.
allocation["event_net_unpaid"] = allocation.event_unpaid - allocation.recovery
allocation["net_paid"] = portfolio_paid
allocation["net_ultimate"] = portfolio_ultimate - allocation.recovery
allocation["net_unpaid"] = allocation.event_net_unpaid + allocation.ordinary_unpaid
print("Historical allocation (£000):\n", allocation.T)
print("Event paid and case (£000):", event_paid, event_case)
assert (allocation.gross_unpaid == portfolio_ultimate - portfolio_paid).all()
assert (allocation.net_unpaid == allocation.net_ultimate - allocation.net_paid).all()

# On 1 February the £10,000 C2 payment reduces the £1 million opening cash.
c2_payment = 10
paid = portfolio_paid + c2_payment
original_case = 100
c2_case = 30
incurred = paid + original_case + c2_case
factor = 1.1
event_ultimate = allocation.loc["base", "event_ultimate"]
ultimate = incurred * factor
unpaid = ultimate - paid
ordinary_base = ultimate - event_ultimate
ordinary_paid = paid - event_paid
ordinary_unpaid = ordinary_base - ordinary_paid
event_unpaid = event_ultimate - event_paid
ordinary = ordinary_base * 1.05
# Reuse the prospective catalogue, separate from the historical event.
gross_cost = ordinary + base_annual.gross.mean()
cost = gross_cost - base_annual.ceded.mean() + treaty_cost  # include treaty premium
# For 1,000 policy-years, £000 of premium equals £ per policy-year numerically.
gross_rate = gross_cost / loss_share
rate = cost / loss_share
expense = rate * .25
opening_cash = 1000 - c2_payment
receivable = recovery(event_ultimate)
other = 300
retained = base_annual.gross - base_annual.ceded
stress = retained.max() - retained.mean()
print("Paid, incurred, cash, event and ordinary unpaid (£000):",
      paid, incurred, opening_cash, event_unpaid, ordinary_unpaid)
print("Ordinary base, trended, net cost, expense and stress (£000):",
      ordinary_base, ordinary, cost, expense, stress)
# Compare full and reduced receipts on the same updated valuation basis.
trigger = 580
receipts = pd.Series({"full": receivable, "reduced": 120})
february = pd.DataFrame({"receipts": receipts})
february["net_unpaid"] = unpaid - receipts
february["surplus"] = (
    opening_cash - february.net_unpaid + rate - expense - cost - stress - other
)
february["trigger_gap"] = (trigger - february.surplus).clip(lower=0)
print("February gross ultimate and gross unpaid (£000):", ultimate, unpaid)
print(f"Gross and net rates (£ per policy-year): {gross_rate:.2f} {rate:.2f}")
print("February receipts, net unpaid, stressed surplus and trigger gap (£000):")
print(february.round(3).to_string())

# Fixed checks for the original catalogue, allocation and cash scenarios.
assert base_annual.loc[1, 'gross'] == 0
assert base.loc[base['year'] == 4, 'loss'].tolist() == [200, 200]
assert revised_annual['gross'].tolist() == [0,250,300,400,250]
assert revised_annual['ceded'].tolist() == [0,50,150,200,150]
assert sum(base_annual['gross']) / 5 == 210 and sum(base_annual['ceded']) / 5 == 100
assert sum(revised_annual['gross']) / 5 == 240 and sum(revised_annual['ceded']) / 5 == 110
assert sum(x > 200 for x in base_annual['gross']) == 3
assert sum(x > 200 for x in revised_annual['gross']) == 4
assert sum(x > 200 for x in base_annual['maximum']) == 2
assert sum(x > 200 for x in revised_annual['maximum']) == 2
assert isclose((315 + sum(revised_annual['gross']) / 5) / .70, 5550 / 7)
assert isclose((315 + (sum(revised_annual['gross']) -
                       sum(revised_annual['ceded'])) / 5 + 110) / .70,
               5550 / 7)

assert counts(base_annual['maximum']) == [4,3,3,2,1,0,0]
assert counts(base_annual['gross']) == [4,3,3,3,2,1,0]
assert counts(revised_annual['maximum']) == [4,4,3,2,1,0,0]
assert counts(revised_annual['gross']) == [4,4,4,4,2,1,0]
assert counts(base_annual['maximum'], True) == [5,4,3,3,2,1,0]
assert counts(base_annual['gross'], True) == [5,4,3,3,3,2,1]
assert counts(revised_annual['maximum'], True) == [5,4,4,3,2,1,0]
assert counts(revised_annual['gross'], True) == [5,4,4,4,4,2,1]
assert allocation.net_unpaid.tolist() == [50, 60]
assert allocation.development.tolist() == [50, -10]
assert isclose(event_unpaid + ordinary_unpaid, unpaid)
assert isclose(february.loc["full", "net_unpaid"], 34) and isclose(gross_rate, 741)
assert isclose(february.loc["reduced", "net_unpaid"], 64)
assert isclose(ultimate, 594) and isclose(unpaid, 184) and isclose(ordinary, 308.7)
assert isclose(cost, 528.7) and isclose(rate, 5287 / 7)
assert isclose(february.loc["full", "surplus"], 84527 / 140)
assert isclose(february.loc["reduced", "surplus"], 80327 / 140)
assert february.loc["full", "trigger_gap"] == 0
assert isclose(february.loc["reduced", "trigger_gap"], 873 / 140)

# Explicitly simplified remaining-coverage and investment illustrations.
unearned_premium, deferred_cost = 90, 0
costs = pd.Series([100, 80], name="expected_cost")
provision = (costs - (unearned_premium - deferred_cost)).clip(lower=0)
asset, payment = 100, 104
rates = pd.Series([.05, .03], name="rate")
future_values = asset * (1 + rates)
balances = future_values - payment
print("Simple provisions (£000):", provision.tolist())
print("Asset values and balances after payment (£000):",
      future_values.tolist(), balances.tolist())
assert provision.tolist() == [10, 0]
assert future_values.tolist() == [105, 103] and balances.tolist() == [1, -1]
```

**R:**

```{.r #model-decision-r}
# Historical allocation at 31 December. Only the event selection changes.
portfolio_ultimate <- 600
portfolio_paid <- 400
event_paid <- 200
event_case <- 50
allocation <- tibble(scenario = c("base", "alternative"), event_ultimate = c(300, 240)) |>
  mutate(
    event_unpaid = event_ultimate - event_paid,
    development = event_unpaid - event_case,
    ordinary_ultimate = portfolio_ultimate - event_ultimate,
    ordinary_paid = portfolio_paid - event_paid,
    ordinary_unpaid = ordinary_ultimate - ordinary_paid,
    gross_unpaid = event_unpaid + ordinary_unpaid,
    recovery = recovery(event_ultimate),
    already_in_layer = recovery(event_paid),
    future_recovery = recovery - already_in_layer,
    # No collection yet. The paid layer remains part of the receivable.
    event_net_unpaid = event_unpaid - recovery,
    net_paid = portfolio_paid,
    net_ultimate = portfolio_ultimate - recovery,
    net_unpaid = event_net_unpaid + ordinary_unpaid
  )
print(as.data.frame(allocation), row.names = FALSE)
cat("Event paid and case (£000):", event_paid, event_case, "\n")

# On 1 February the £10,000 C2 payment reduces the £1 million opening cash.
c2_payment <- 10
paid <- portfolio_paid + c2_payment
original_case <- 100
c2_case <- 30
incurred <- paid + original_case + c2_case
factor <- 1.1
event_ultimate <- allocation |> filter(scenario == "base") |> pull(event_ultimate)
ultimate <- incurred * factor
unpaid <- ultimate - paid
ordinary_base <- ultimate - event_ultimate
ordinary_paid <- paid - event_paid
ordinary_unpaid <- ordinary_base - ordinary_paid
event_unpaid <- event_ultimate - event_paid
ordinary <- ordinary_base * 1.05
# Reuse the prospective catalogue, separate from the historical event.
gross_cost <- ordinary + mean(b$gross)
cost <- gross_cost - mean(b$ceded) + treaty_cost # include treaty premium
# Over 1,000 policy-years, £000 of premium equals £ per policy-year numerically.
gross_rate <- gross_cost / loss_share
rate <- cost / loss_share
expense <- rate * .25
opening_cash <- 1000 - c2_payment
receivable <- recovery(event_ultimate)
other <- 300
retained <- b$gross - b$ceded
stress <- max(retained) - mean(retained)
cat("Paid, incurred, cash, event and ordinary unpaid (£000):",
    paid, incurred, opening_cash, event_unpaid, ordinary_unpaid, "\n")
cat("Ordinary base, trended, net cost, expense and stress (£000):",
    ordinary_base, ordinary, cost, expense, stress, "\n")
# Compare full and reduced receipts on the same updated valuation basis.
trigger <- 580
february <- tibble(
  scenario = c("full", "reduced"), receipts = c(receivable, 120)
) |>
  mutate(
    net_unpaid = unpaid - receipts,
    surplus = opening_cash - net_unpaid + rate - expense - cost - stress - other,
    trigger_gap = pmax(trigger - surplus, 0)
  )
cat("February gross ultimate and gross unpaid (£000):", ultimate, unpaid, "\n")
cat("Gross and net rates (£ per policy-year):",
    round(gross_rate, 2), round(rate, 2), "\n")
cat("February receipts, net unpaid, stressed surplus and trigger gap (£000):\n")
february |>
  mutate(across(where(is.numeric), ~ round(.x, 3))) |>
  as.data.frame() |>
  print(row.names = FALSE)

# Fixed checks for the original catalogue, allocation and cash scenarios.
stopifnot(
  all(r$gross == c(0, 250, 300, 400, 250)), all(r$ceded == c(
    0, 50, 150, 200, 150
  )),
  mean(b$gross) == 210, mean(b$ceded) == 100, mean(r$gross) == 240,
  mean(r$ceded) == 110, sum(b$gross > 200) == 3, sum(r$gross > 200) == 4,
  sum(b$maximum > 200) == 2, sum(r$maximum > 200) == 2,
  abs((315 + mean(r$gross)) / .70 - 5550 / 7) < 1e-8,
  abs((315 + mean(r$gross - r$ceded) + 110) / .70 - 5550 / 7) < 1e-8
)
stopifnot(
  all(counts(b$maximum) == c(4, 3, 3, 2, 1, 0, 0)),
  all(counts(b$gross) == c(4, 3, 3, 3, 2, 1, 0)),
  all(counts(r$maximum) == c(4, 4, 3, 2, 1, 0, 0)),
  all(counts(r$gross) == c(4, 4, 4, 4, 2, 1, 0)),
  all(counts(b$maximum, TRUE) == c(5, 4, 3, 3, 2, 1, 0)),
  all(counts(b$gross, TRUE) == c(5, 4, 3, 3, 3, 2, 1)),
  all(counts(r$maximum, TRUE) == c(5, 4, 4, 3, 2, 1, 0)),
  all(counts(r$gross, TRUE) == c(5, 4, 4, 4, 4, 2, 1))
)
stopifnot(
  all(allocation$gross_unpaid == portfolio_ultimate - portfolio_paid),
  all(allocation$net_unpaid == allocation$net_ultimate - allocation$net_paid),
  all(allocation$net_unpaid == c(50, 60)), all(allocation$development == c(50, -10))
)
stopifnot(
  abs(event_unpaid + ordinary_unpaid - unpaid) < 1e-8,
  all(abs(february$net_unpaid - c(34, 64)) < 1e-8),
  abs(gross_rate - 741) < 1e-8,
  abs(ultimate - 594) < 1e-8, abs(unpaid - 184) < 1e-8,
  abs(ordinary - 308.7) < 1e-8, abs(cost - 528.7) < 1e-8,
  abs(rate - 5287 / 7) < 1e-8,
  all(abs(february$surplus - c(84527, 80327) / 140) < 1e-8),
  all(abs(february$trigger_gap - c(0, 873 / 140)) < 1e-8)
)

# Explicitly simplified remaining-coverage and investment illustrations.
unearned_premium <- 90
deferred_cost <- 0
costs <- c(100, 80)
provision <- pmax(costs - (unearned_premium - deferred_cost), 0)
asset <- 100
payment <- 104
rates <- c(.05, .03)
future_values <- asset * (1 + rates)
balances <- future_values - payment
print(list(provisions = provision, future_values = future_values, balances = balances))
stopifnot(
  all(provision == c(10, 0)), all(future_values == c(105, 103)),
  all(balances == c(1, -1))
)
```

### Recovery Timing Checks {#credibility-and-recovery-timing-checks}

This second stage follows the dated recovery and cash positions separately from the sampling comparison. Amounts are in £000; a booked recovery is not necessarily cash available today. Run the [sampling stage](#credibility-recovery-python) of `credibility_recovery` first for its imports, or use the complete standalone scripts. Hand-derived checks verify the hypothetical amounts, not their accounting treatment.

**Python:**

```{.python #credibility-cash-python}
# A separate dated cash vignette: recoverable value is not yet available cash.
# This is a loss-only illustration, not a financial-reporting measurement.
valuation = date(2024, 12, 31)
payment_date = date(2025, 6, 1)
horizon = date(2025, 12, 31)
late_receipt = date(2026, 3, 1)

assert valuation < payment_date <= horizon < late_receipt
opening_cash, gross_unpaid = 1000, 200

# Track cash separately from receivables so receipt timing remains visible.
def position(recoverable, receipt_date, as_of):
    assert 0 <= recoverable <= gross_unpaid and valuation <= as_of
    paid = gross_unpaid if as_of >= payment_date else 0
    collected = recoverable if as_of >= receipt_date else 0
    return {"cash": opening_cash - paid + collected,
            "receivable": recoverable - collected, "unpaid": gross_unpaid - paid}

# A receivable is recognised before it is collected as cash.
base_recovery, delayed_recovery = 150, 140
opening_base = position(base_recovery, horizon, valuation)
opening_delayed = position(delayed_recovery, late_receipt, valuation)

base = position(base_recovery, horizon, horizon)
delayed = position(delayed_recovery, late_receipt, horizon)
settled = position(delayed_recovery, late_receipt, late_receipt)

base_total = base["cash"] + base["receivable"]
delayed_total = delayed["cash"] + delayed["receivable"]
allocation_difference = base_total - delayed_total
timing_difference = delayed["receivable"]
print("Cash plus receivable, allocation and timing differences (£000):",
      base_total, delayed_total, allocation_difference, timing_difference)
print('Cash, receivable and unpaid by recovery scenario (£000):')
print(pd.DataFrame.from_dict(
    {'base': base, 'delayed': delayed, 'settled': settled}, orient='index'))

print("Opening positions (£000):", opening_base, opening_delayed)

assert opening_base == {'cash': 1000, 'receivable': 150, 'unpaid': 200}
assert tuple(opening_delayed.values()) == (1000, 140, 200)
assert opening_base["cash"] + opening_base["receivable"] - opening_base["unpaid"] == 950
assert (
    opening_delayed["cash"] + opening_delayed["receivable"] - opening_delayed["unpaid"] == 940
)
assert tuple(base.values()) == (950, 0, 0) and tuple(delayed.values()) == (800, 140, 0)
assert tuple(settled.values()) == (940, 0, 0)
assert allocation_difference == 10 and timing_difference == 140
assert isclose(
    delayed["cash"] + delayed["receivable"],
    settled["cash"] + settled["receivable"]
)
positions = pd.DataFrame.from_dict({"base": base, "delayed": delayed,
                                    "settled": settled}, orient="index")

assert positions.loc["delayed", "cash"] == 800
```

**R:**

```{.r #credibility-cash-r}
# A separate dated cash vignette: recoverable value is not yet available cash.
# This is a loss-only illustration, not a financial-reporting measurement.
valuation <- as.Date("2024-12-31")
payment_date <- as.Date("2025-06-01")
horizon <- as.Date("2025-12-31")
late_receipt <- as.Date("2026-03-01")

stopifnot(valuation < payment_date, payment_date <= horizon,
          horizon < late_receipt)
opening_cash <- 1000
gross_unpaid <- 200
# Track cash separately from receivables so receipt timing remains visible.
position <- function(recoverable, receipt_date, as_of) {
  stopifnot(recoverable >= 0, recoverable <= gross_unpaid, as_of >= valuation)
  paid <- if (as_of >= payment_date) gross_unpaid else 0
  collected <- if (as_of >= receipt_date) recoverable else 0
  tibble(
    cash = opening_cash - paid + collected,
    receivable = recoverable - collected,
    unpaid = gross_unpaid - paid
  )
}
# A receivable is recognised before it is collected as cash.
base_recovery <- 150
delayed_recovery <- 140
opening_base <- position(base_recovery, horizon, valuation)
opening_delayed <- position(delayed_recovery, late_receipt, valuation)

base <- position(base_recovery, horizon, horizon)
delayed <- position(delayed_recovery, late_receipt, horizon)
settled <- position(delayed_recovery, late_receipt, late_receipt)

base_total <- base$cash + base$receivable
delayed_total <- delayed$cash + delayed$receivable
allocation_difference <- base_total - delayed_total
timing_difference <- delayed$receivable
print(list(base_total = base_total, delayed_total = delayed_total,
           allocation_difference = allocation_difference, timing_difference = timing_difference))
print("Cash, receivable and unpaid by recovery scenario (£000):")
print(bind_rows(
  base = base, delayed = delayed, settled = settled, .id = "scenario"
))

print(list(opening_base = opening_base, opening_delayed = opening_delayed))

stopifnot(
  all(unlist(opening_base, use.names = FALSE) == c(1000, 150, 200)),
  all(unlist(opening_delayed, use.names = FALSE) == c(1000, 140, 200)),
  opening_base$cash + opening_base$receivable - opening_base$unpaid == 950,
  opening_delayed$cash + opening_delayed$receivable -
    opening_delayed$unpaid == 940
)
stopifnot(
  all(unlist(base, use.names = FALSE) == c(950, 0, 0)),
  all(unlist(delayed, use.names = FALSE) == c(800, 140, 0)),
  all(unlist(settled, use.names = FALSE) == c(940, 0, 0)),
  allocation_difference == 10, timing_difference == 140,
  delayed$cash + delayed$receivable == settled$cash + settled$receivable
)
positions <- bind_rows(
  base = base, delayed = delayed,
  settled = settled, .id = "scenario"
)

stopifnot(positions$cash[positions$scenario == "delayed"] == 800)
```

### Diversification, Model Validation and the Timing of Recoveries

This section develops the financial decisions above. The paired complete programmes follow the worked comparisons; to continue directly to independent exercises, see [putting the analysis together](#putting-the-analysis-together).

The five-year quantile above is a description of a tiny stipulated catalogue. A capital model must additionally identify relevant risks, choose and justify distributions and dependence, combine them, test the resulting model and communicate uncertainty. Suppose two centred loss components, in thousands of pounds, have standard deviations 100 and 60. If their correlation is 0.25, the variance of their sum is 100² + 60² + 2 × 0.25 × 100 × 60 = 16,600; its standard deviation is approximately 128.84. Perfect positive correlation gives 160. The difference is a diversification effect on standard deviation, not an amount of regulatory capital. In particular, two portfolios with the same standard deviations and correlation need not have the same extreme losses.

To see why dependence matters to a tail, suppose each of two loss events has a 10% chance. If independent, both occur with probability 1%, exactly one with probability 18%, and neither with probability 81%. If the events always occur together, both occur with probability 10% and neither with probability 90%. The marginal probabilities are unchanged but the probability of the combined loss increases tenfold. This is a deliberately discrete comparison, not a realistic fitted joint model. A linear correlation or a covariance matrix alone does not establish a tail dependency model, and a normal quantile would require an additional distributional assumption.

![Aggregate standard deviations are £128.84k and £160k at correlations 0.25 and 1; in a separate Bernoulli example joint event probabilities are 1% and 10%.](figures/dependence.png){width=95%}

The synthetic figure is generated by `figures/dependence.py`. The left panel compares spreads under two correlations; the right panel is a separate binary-event example, not a tail probability derived from those correlations.

Parameterisation starts with a documented decision purpose, data period, exposure, loss development, inflation and treatment of extreme events. Separate process variation from uncertainty about estimated parameters and the model itself. Investigate data quality, compare predicted and observed results by period and segment, test whether the fitted model reproduces features it is intended to explain, and assess out-of-sample or rolling-origin performance where enough data exist. Stress the dependence and tail assumptions as well as central estimates; explain when a model that matches the aggregate may conceal offsetting errors. Sparse catastrophes and structural change can make historical back-tests inconclusive. The [EIOPA study of diversification in internal models](https://www.eiopa.europa.eu/eiopa-study-diversification-between-risks-internal-models-underlines-importance-continued-2024-01-24_en) illustrates why the choice and validation of dependency assumptions matter in practice; it is not a calibration for this synthetic case.

**Code stage: Dependence.** This first stage begins the complete standalone scripts.

**Python:**

```{.python #capital-liquidity-python}
"""Synthetic dependence and cash decisions, in thousands of pounds."""

import math

import pandas as pd

# A covariance calculation describes spread, not a regulatory capital charge.
first_sd = 100.0
second_sd = 60.0
correlations = pd.DataFrame({
    'scenario': ['base', 'stress'], 'correlation': [.25, 1.0]
})
correlations["covariance"] = correlations.correlation * first_sd * second_sd
correlations["variance"] = first_sd ** 2 + second_sd ** 2 + 2 * correlations.covariance
correlations["aggregate_sd"] = correlations.variance ** .5
print('Risk aggregation (£000):')
print(correlations.to_string(index=False))

# Both risks have marginal event probability 10%; dependence changes the joint tail.
marginal = .10
tail = pd.DataFrame({
    "scenario": ["independent", "same event"],
    "both_events": [marginal ** 2, marginal],
    "one_event": [2 * marginal * (1 - marginal), 0],
    "neither_event": [(1 - marginal) ** 2, 1 - marginal],
}).set_index("scenario")
joint_ratio = 1 / marginal
print("Common-event to independent joint probability ratio:", joint_ratio)
print('Joint event probabilities:')
print(tail.to_string())

```

**R:**

```{.r #capital-liquidity-r}
# Synthetic dependence and cash decisions, in thousands of pounds.
library(dplyr)
library(tibble)

# A covariance calculation describes spread, not a regulatory capital charge.
first_sd <- 100
second_sd <- 60
correlations <- tibble(scenario = c("base", "stress"), correlation = c(.25, 1)) |>
  mutate(
    covariance = correlation * first_sd * second_sd,
    variance = first_sd^2 + second_sd^2 + 2 * covariance,
    aggregate_sd = sqrt(variance)
  )
print(correlations)

# Both risks have a 10% marginal event probability; their joint tails differ.
marginal <- .10
tail <- tibble(
  scenario = c("independent", "same event"),
  both_events = c(marginal^2, marginal),
  one_event = c(2 * marginal * (1 - marginal), 0),
  neither_event = c((1 - marginal)^2, 1 - marginal)
)
joint_ratio <- 1 / marginal
cat("Common-event to independent joint probability ratio:", joint_ratio, "\n")
print(tail)

```

Now consider the historical unpaid claims, not prospective catastrophe events. Suppose gross unpaid is £200,000 and the expected reinsurance recovery is £140,000. A simplified gross-less-ceded reconciliation gives net unpaid £60,000, conditional on the treaty allocation and recoverability assumptions. This is not a calculation of an IFRS 17 liability or any jurisdiction's statutory reserve. Allocating individual unpaid claims to occurrence, treaty year and limits matters; a separate gross and ceded triangle, contract-level calculation or other method may be appropriate depending on the data. Counterparty default, disputes and reinstatements can make the expected recoverable differ from a simple application of the layer. The [IFoA SP7 syllabus](https://actuaries.org.uk/media/1ssii5qx/sp7-general-insurance-reserving-and-capital-modelling-syllabus-2027.pdf) identifies different approaches to outward and inward reinsurance reserving; choosing between them requires the relevant contract and claims data.

To carry the dependence sensitivity into a decision, define a conditional stress rather than calling a standard deviation a quantile. Assume a £200,000 payment and £80,000 available cash before a delayed recovery. The funding gap is £120,000. Suppose, purely as a management sensitivity, the increase from correlation 0.25 to 1 is represented by adding one difference in aggregate standard deviation to that payment: £160,000 − £128,841 ≈ £31,159. Under this *chosen stress rule*, payment becomes approximately £231,159 and the gap rises to £151,159 before recovery. It is not a probability statement, a VaR, or a calibrated correlation-to-payment model; the assumed connection must be justified before use. If the facility is capped at £140,000, it covers the original gap but leaves approximately £11,159 unfunded in the sensitivity. Reducing the assumed correlation back to 0.25 restores the original £120,000 gap under this particular rule. A different dependency model or payment-timing assumption requires a new calculation.

A small holdout exercise shows what validation can and cannot reveal. Suppose three held-out period predictions are £100,000 each and observed amounts are £80,000, £90,000 and £130,000. Both totals are £300,000, so a total-only check looks perfect, yet the period errors are −£20,000, −£10,000 and +£30,000. Investigate whether the last period reflects mix, reporting or cost changes rather than simply assuming the model is sound. If investigation supports a revised £120,000 prediction for a *subsequent*, separately held-out period and the subsequent outcome is £115,000, its absolute error is £5,000 instead of £15,000 for the unchanged £100,000 prediction. This toy sequence illustrates a correction and a new check, not statistical proof: one later observation cannot establish stable performance, and revisions chosen after inspecting the same observation would not be an independent test.

An estimate also does not tell us when cash arrives. Assume £80,000 cash now and £200,000 due for claims. If the full £140,000 recovery arrives before payment, cash after payment is £20,000. If it arrives afterwards, borrow £120,000 at the claim date to meet the payment. After a later £140,000 collection, cash before repayment is £140,000 and debt is £120,000; repaying it leaves £20,000 cash and no debt, assuming no financing cost. If only £120,000 is eventually collected, the same £120,000 borrowing is repaid and cash after repayment is zero. If collection were below the debt, the unpaid borrowing would remain; the example does not assume it disappears. These cases isolate timing and collectability: they are not added to the earlier vignettes as new losses. An asset that matures after the claim date cannot by itself meet the payment; an asset–liability projection should place cash flows by date, include uncertainty in settlements and recoveries, and compare available cash, maturities and funding facilities. Recalculate when payment or recovery dates change.

**Code stage: Cash.** Continue from the [dependence stage](#capital-liquidity-python) in `capital_liquidity`. The stress uses the spread of the named base scenario. The checks apply the stress to funding, score the separate holdout and compare cash before and after each collection.

**Python:**

```{.python #capital-liquidity-cash-python}
# The recovery is an asset or estimate, but it does not fund cash until collected.
gross_unpaid = 200.0
expected_recovery = 140.0
opening_cash = 80.0
payment_due = gross_unpaid
facility = 140.0
net_unpaid = gross_unpaid - expected_recovery
# The stress adds the change in spread to the claim due before collection.
baseline_sd = correlations.set_index("scenario").loc["base", "aggregate_sd"]
funding = correlations.copy()
funding["increment"] = funding.aggregate_sd - baseline_sd
funding["payment"] = payment_due + funding.increment
funding["required"] = (funding.payment - opening_cash).clip(lower=0)
funding["draw"] = funding.required.clip(upper=facility)
funding["unfunded"] = funding.required - funding.draw
print(f"Required funding, draw on a {facility:g} facility and unfunded gap (£000):")
print(funding.round(3).to_string(index=False))

# Freeze the revised forecast before revealing the fourth period.
original_forecast = 100
validation = pd.DataFrame({"period": [1, 2, 3], "forecast": original_forecast,
                           "actual": [80, 90, 130]})
validation["error"] = validation.actual - validation.forecast
totals = validation[['forecast', 'actual', 'error']].sum()
print("Matched period totals (£000):", totals)
forecasts = pd.Series({"original": original_forecast, "revised": 120})
absolute_error = (115 - forecasts).abs()
print("Period errors and subsequent absolute errors (£000):")
print(validation.to_string(index=False))
print(absolute_error)
assert validation.error.tolist() == [-20, -10, 30] and validation.error.sum() == 0
assert absolute_error.to_dict() == {"original": 15, "revised": 5}

cash_cases = pd.DataFrame({
    'scenario': ['recovery before payment', 'recovery after payment',
                 'after payment with reduced recovery'],
    'recovery_before_payment': [expected_recovery, 0.0, 0.0],
    'eventual_recovery': [expected_recovery, expected_recovery, 120.0],
})
cash_cases['cash_after_payment'] = (
    opening_cash + cash_cases['recovery_before_payment'] - payment_due
)
cash_cases['funding_needed'] = (-cash_cases['cash_after_payment']).clip(lower=0)
# Borrow the shortfall at payment, then collect any later recovery.
# Repay the borrowing on collection, with no financing costs in this example.
cash_cases['cash_after_funding'] = (
    cash_cases['cash_after_payment'] + cash_cases['funding_needed']
)
cash_cases['recovery_after_payment'] = (
    cash_cases['eventual_recovery'] - cash_cases['recovery_before_payment']
)
cash_cases['cash_before_repayment'] = (
    cash_cases['cash_after_funding'] + cash_cases['recovery_after_payment']
)
cash_cases['debt_repaid'] = (
    cash_cases[['cash_before_repayment', 'funding_needed']].min(axis=1)
)
cash_cases['remaining_debt'] = cash_cases['funding_needed'] - cash_cases['debt_repaid']
cash_cases['cash_after_repayment'] = (
    cash_cases['cash_before_repayment'] - cash_cases['debt_repaid']
)
print('Gross, recoverable and net unpaid (£000):',
      gross_unpaid, expected_recovery, net_unpaid)
# Show the same scenarios in compact stages that fit a normal terminal.
payment_stage = cash_cases[['scenario', 'recovery_before_payment',
                            'cash_after_payment', 'funding_needed']].rename(columns={
    'recovery_before_payment': 'received', 'cash_after_payment': 'balance',
    'funding_needed': 'borrowed',
})
repayment_stage = cash_cases[[
    'scenario', 'recovery_after_payment', 'cash_before_repayment',
    'debt_repaid', 'remaining_debt', 'cash_after_repayment',
]].rename(columns={
    'recovery_after_payment': 'collected', 'cash_before_repayment': 'before',
    'debt_repaid': 'repaid',
    'remaining_debt': 'debt_left', 'cash_after_repayment': 'cash_left',
})
print('At payment: received, pre-funding balance and borrowed (£000):')
print(payment_stage.to_string(index=False))
print('Later receipts, pre-repayment cash, repayment, debt and cash left (£000):')
print(repayment_stage.to_string(index=False))

# Separate frozen stress: the asset matures after payment and collection.
delayed = cash_cases.set_index("scenario").loc["recovery after payment"]
dated = pd.DataFrame({
    "date": ["2025-02-01", "2025-03-01"],
    "cash": [delayed.cash_after_funding, delayed.cash_after_repayment],
    "debt": [delayed.funding_needed, delayed.remaining_debt],
})
print("Frozen payment and repayment (£000):\n", dated.to_string(index=False))
print("Asset maturity: 2025-04-01; no proceeds included in the bridge.")

# Independent hand targets; the illustrations are not statutory measurements.
assert funding.required.round(3).tolist() == [120, 151.159]
assert funding.draw.tolist() == [120, 140]
assert funding.unfunded.round(3).tolist() == [0, 11.159]
assert joint_ratio == 10 and abs(tail.loc["independent", "both_events"] - .01) < 1e-12
assert math.isclose(baseline_sd, math.sqrt(16600))
assert correlations.set_index("scenario").loc["stress", "aggregate_sd"] == 160
assert all(abs(tail[['both_events', 'one_event', 'neither_event']].sum(axis=1) - 1) < 1e-12)
assert net_unpaid == 60
assert cash_cases['funding_needed'].tolist() == [0, 120, 120]
assert cash_cases['cash_before_repayment'].tolist() == [20, 140, 120]
assert cash_cases['remaining_debt'].tolist() == [0, 0, 0]
assert cash_cases['cash_after_repayment'].tolist() == [20, 20, 0]
```

**R:**

```{.r #capital-liquidity-cash-r}
# A recovery estimate does not fund cash until it is collected.
gross_unpaid <- 200
expected_recovery <- 140
opening_cash <- 80
payment_due <- gross_unpaid
facility <- 140
net_unpaid <- gross_unpaid - expected_recovery
# The stress adds the change in spread to the claim due before collection.
baseline_sd <- correlations |> filter(scenario == "base") |> pull(aggregate_sd)
funding <- correlations |>
  mutate(
    increment = aggregate_sd - baseline_sd,
    payment = payment_due + increment,
    required = pmax(payment - opening_cash, 0),
    draw = pmin(required, facility),
    unfunded = required - draw
  )
cat("Required funding, draw on a", facility, "facility and unfunded gap (£000):\n")
funding |>
  mutate(across(where(is.numeric), ~ round(.x, 3))) |>
  as.data.frame() |>
  print(row.names = FALSE)

# Freeze the revised forecast before revealing the fourth period.
original_forecast <- 100
validation <- tibble(period = 1:3, forecast = original_forecast, actual = c(80, 90, 130)) |>
  mutate(error = actual - forecast)
totals <- validation |> summarise(across(-period, sum))
print(totals)
holdout <- tibble(model = c("original", "revised"), forecast = c(original_forecast, 120)) |>
  mutate(absolute_error = abs(115 - forecast))
print(validation)
print(holdout)
stopifnot(
  all(validation$error == c(-20, -10, 30)), sum(validation$error) == 0,
  all(holdout$absolute_error == c(15, 5))
)

cash_cases <- tibble(
  scenario = c(
    "recovery before payment", "recovery after payment",
    "after payment with reduced recovery"
  ),
  recovery_before_payment = c(expected_recovery, 0, 0),
  eventual_recovery = c(expected_recovery, expected_recovery, 120)
) |>
  mutate(
    cash_after_payment = opening_cash + recovery_before_payment - payment_due,
    funding_needed = pmax(-cash_after_payment, 0),
    cash_after_funding = cash_after_payment + funding_needed,
    recovery_after_payment = eventual_recovery - recovery_before_payment,
    cash_before_repayment = cash_after_funding + recovery_after_payment,
    debt_repaid = pmin(cash_before_repayment, funding_needed),
    remaining_debt = funding_needed - debt_repaid,
    cash_after_repayment = cash_before_repayment - debt_repaid
  )
print(tibble(gross_unpaid, expected_recovery, net_unpaid))

# Compact stages retain the scenario label without hiding columns at normal
# width.
payment_stage <- cash_cases |>
  transmute(scenario,
    received = recovery_before_payment,
    balance = cash_after_payment, borrowed = funding_needed
  )
repayment_stage <- cash_cases |>
  transmute(scenario,
    collected = recovery_after_payment, before = cash_before_repayment,
    repaid = debt_repaid,
    debt_left = remaining_debt, cash_left = cash_after_repayment
  )
cat("At payment: received, pre-funding balance and borrowed (£000):\n")
print(as.data.frame(payment_stage), row.names = FALSE)
cat("Later receipts, pre-repayment cash, repayment, debt and cash left (£000):\n")
print(as.data.frame(repayment_stage), row.names = FALSE)

# Separate frozen stress: the asset matures after payment and collection.
delayed <- cash_cases |> filter(scenario == "recovery after payment")
dated <- tibble(
  date = as.Date(c("2025-02-01", "2025-03-01")),
  cash = c(delayed$cash_after_funding, delayed$cash_after_repayment),
  debt = c(delayed$funding_needed, delayed$remaining_debt)
)
print(dated)
cat("Asset maturity: 2025-04-01; no proceeds included in the bridge.\n")

# Independent hand targets; these are not statutory measurements.
stopifnot(
  all(round(funding$required, 3) == c(120, 151.159)),
  all(funding$draw == c(120, 140)),
  all(round(funding$unfunded, 3) == c(0, 11.159))
)
stopifnot(
  joint_ratio == 10, abs(tail$both_events[tail$scenario == "independent"] - .01) < 1e-12,
  abs(baseline_sd - sqrt(16600)) < 1e-10,
  (correlations |> filter(scenario == "stress") |> pull(aggregate_sd)) == 160,
  all(abs(tail$both_events + tail$one_event + tail$neither_event - 1) < 1e-10),
  net_unpaid == 60,
  all(cash_cases$funding_needed == c(0, 120, 120)),
  all(cash_cases$cash_before_repayment == c(20, 140, 120)),
  all(cash_cases$remaining_debt == c(0, 0, 0)),
  all(cash_cases$cash_after_repayment == c(20, 20, 0))
)
```

A pricing indication concerns future cover and its proposed premium; an insurance-reporting measurement follows the applicable accounting basis; prudential capital addresses a specified solvency framework; and the liquidity schedule asks whether cash is available on particular dates. These are related but cannot be substituted for one another. The [IFRS 17 overview](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/) describes one reporting standard; actual recognition, discounting and local adoption require the applicable current rules and detailed contract facts. Products also change the analysis: a short-tail property policy, a long-tail liability policy and inward reinsurance have different reporting delays, limits and data; a motor book and a weather-exposed property book may react differently to inflation and climate. Legal, tax, capital and professional requirements depend on the jurisdiction. Before turning a synthetic indication into a decision, establish the applicable product wording, valuation purpose, data and local professional requirements instead of assuming one market's rules apply everywhere.

A jurisdiction comparison illustrates the next question without replacing local advice. For a UK insurer within the relevant PRA regime, consult the current [PRA supervisory statement on solvency and minimum capital requirements](https://www.bankofengland.co.uk/prudential-regulation/publication/2015/solvency2-the-solvency-and-minimum-capital-requirements-ss) and applicable rulebook before interpreting a solvency result. For a US property/casualty insurer, the [NAIC risk-based capital overview](https://content.naic.org/insurance-topics/risk-based-capital) describes a different regulatory monitoring framework; determine the applicable state requirements and current filing instructions. Neither the £128,841 standard deviation nor the toy quantile above is an input-ready answer to either framework. First identify the legal entity, valuation date and purpose, then obtain the correct rules, accounting basis and professional judgement. These references illustrate where to investigate, not an exhaustive cross-border comparison or a statement that all insurers in either country follow identical rules.

For a dated version of the liquidity handoff, retain the earlier C2 dates: the event occurred on 20 December 2024, was reported on 10 January 2025 and had a payment recorded on 1 February 2025. As a *separate frozen-snapshot funding stress*, suppose the £200,000 gross unpaid figure from the older triangle were payable on 1 February, the £140,000 recovery arrived on 1 March, and an asset matured on 1 April. The asset is not included in the £80,000 opening cash; it is unavailable on the claim date. Borrowing £120,000 bridges the payment, the March recovery allows repayment without assumed costs, and the April maturity is too late to avert the February gap. This intentionally does not assert that the older £200,000 reserve remained appropriate after the C2 report: update the valuation before a real decision and recalculate recovery, payment and asset schedules consistently.

The £600 excess over the mean in the preceding compound model is a separate small-pound distribution example. It cannot be added to the £000 catastrophe or reserve balances. Its handoff is a *decision procedure*: identify a stated loss distribution, choose a risk statistic, subtract a stated funded mean if appropriate, compare the result with available resources, and test assumptions. Apply that procedure to the existing five-year retained catastrophe catalogue on its own £000 basis: its 80% quantile is 150, its mean is 110, and the excess is 40. A proposed 35 buffer falls short by 5 under those stipulated outcomes; the worst retained year is 200. Neither the five-year statistic nor the covariance standard deviation is a prescribed capital requirement. To reassess, vary event frequency or dependence, recalculate the chosen distribution and repeat the funding comparison rather than adding the unrelated £600 figure.

The funding table distinguishes the amount required from the draw available under the £140,000 cap. In the separate cash timing example the original £200,000 payment can be funded in every scenario. The first cash table gives the balance before borrowing and the amount borrowed. The second shows later receipts, cash immediately before repayment, the repayment itself, remaining debt and final cash. These checks assume no borrowing costs. The dated example above illustrates the same ordering of payments and receipts.



## Putting the Analysis Together {#putting-the-analysis-together}

Transfer the case logic to a different synthetic book. Keep the historical claims, prospective coverage and management trigger separate, and identify which assumptions need evidence before acting.

### A Transfer Exercise

A portfolio has 500 earned policy-years, £200,000 paid and £300,000 reported incurred at a 31 December 2024 valuation. Future coverage runs from 1 March 2025 up to 1 March 2026. A selected factor of 1.25 applies to incurred. Of the resulting historical ultimate, £150,000 is a catastrophe occurrence. For future cover, remove that occurrence, trend the remaining ordinary loss by 4%, and add an independently stipulated £100,000 prospective catastrophe mean. The 4% is a cumulative adjustment over a stipulated one-year interval between the average cost dates underlying the historical ultimate and future losses; assume that this future inflation is not already included in the selected ultimate. Assume expenses are 25% of premium and the target margin is 5%; ignore other costs and use the same 500 future policy-years. A management team considers a provisional £160,000 internal trigger for gross unpaid claims. What are unpaid claims and the gross indicated rate, and what should the team investigate?

**Worked answer.** The selected ultimate is £375,000 and unpaid is £175,000 after subtracting the £200,000 already paid. Removing the historical occurrence leaves £225,000; applying the stipulated trend gives £234,000. Adding the prospective allowance gives £334,000 expected gross loss. Dividing by 500 policy-years and by the 70% of premium available for loss gives approximately £954.29 per policy-year. The historical event is replaced, not added again. Unpaid is £15,000 above the hypothetical trigger, so pause a discretionary release and investigate the development selection, claim mix, catastrophe allowance and expense assumptions; the trigger is not a regulatory capital requirement. This scenario gives neither a net-of-reinsurance price nor a probability of breaching the trigger. A different factor, timing or policy mix may change the result.

The complete standalone programmes below check the arithmetic against hand-derived targets. Amounts are £000 except the rate; the choices are synthetic, not calibrated evidence.

This compact calculation applies the stated exposure and claim assumptions in sequence. Follow the named result and compare it with the worked answer in the surrounding text; it is a transfer exercise rather than an estimated portfolio.

**Python:**

```{.python #transfer-python}
"""A separate synthetic portfolio transfer exercise; amounts in £000."""
# Compare unpaid claims with the decision trigger; it is not a capital requirement.

from math import isclose

# Exposure is in policy-years; claim amounts are in £000.
exposure = 500
paid = 200
incurred = 300
factor = 1.25
historical_event = 150
future_event_mean = 100
trend = .04
expense = .25
margin = .05
ultimate = incurred * factor
unpaid = ultimate - paid
# Remove the historical event before trending ordinary loss; add a future mean.
ordinary_base = ultimate - historical_event
ordinary = ordinary_base * (1 + trend)
print("Ordinary before and after trend (£000):", ordinary_base, ordinary)
future_loss = ordinary + future_event_mean
# The retained premium fraction covers the indicated loss after expense and margin loadings.
rate = future_loss * 1000 / exposure / (1 - expense - margin)

print('Ultimate, unpaid and future loss (£000):', ultimate, unpaid, future_loss)
print('Gross rate (£ per policy-year):', rate)

# The proposed internal limit is a decision trigger, not a capital requirement.
trigger = 160
trigger_gap = unpaid - trigger

print('Unpaid excess over decision trigger (£000):', trigger_gap)

assert ultimate == 375 and unpaid == 175 and ordinary == 234 and future_loss == 334
assert isclose(rate, 6680 / 7, rel_tol=0, abs_tol=1e-8)
assert trigger_gap == 15
```

**R:**

```{.r #transfer-r}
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

# The proposed internal limit is a decision trigger, not a capital requirement.
trigger <- 160
trigger_gap <- unpaid - trigger

print(list(unpaid_excess_over_trigger = trigger_gap))

stopifnot(
  ultimate == 375, unpaid == 175, ordinary == 234, future_loss == 334,
  abs(rate - 6680 / 7) < 1e-8
)
stopifnot(trigger_gap == 15)
```

### A New Event-Year Exercise

A different synthetic four-year catalogue contains no event in year 1, losses of £80,000 and £70,000 in year 2, £120,000 in year 3, and two £100,000 losses in year 4. At a £100,000 threshold, calculate the occurrence and aggregate exceedance proportions using both strict greater-than and inclusive greater-than-or-equal tests. A treaty pays up to £60,000 per occurrence above a £50,000 retention, with no aggregate cap or reinstatement restriction. Calculate annual ceded and net losses. What goes wrong if the layer is applied once to year 4's annual total?

**Worked answer.** Annual maxima in £000 are 0, 80, 120 and 100; annual sums are 0, 150, 120 and 200. Only year 3's maximum is strictly above 100, so occurrence exceedance is 1/4; including equality adds year 4, giving 2/4. Three annual sums exceed 100, so aggregate exceedance is 3/4 under either test. The zero-event year remains in the denominator. These are proportions of a stipulated catalogue, not estimates of real-world probabilities.

Apply the layer separately to each event: recoveries are 30 and 20 in year 2, 60 in year 3, and 50 and 50 in year 4. Annual ceded losses are therefore 0, 50, 60 and 100, leaving annual net losses of 0, 100, 60 and 100, all in £000. Applying the layer once to year 4's £200,000 total incorrectly gives £60,000 recovery: it misses the second occurrence's recovery and overstates retained loss by £40,000. Correct the operation to per-event application and re-evaluate; actual cover also depends on event definition, reinstatements, aggregate limits and collectability.

The standalone examples check the hand-derived counts and recoveries, including attachment and exhaustion. The input has two separate event rows for year 4. Apply the layer to each row before grouping by year. The printed annual table restores year 1 with zero losses and combines the two year 4 events in one row. Compare their total recovery with the incorrect recovery from applying the layer once to the annual loss.

**Python:**

```{.python #event-transfer-python}
"""Event-year transfer; losses and recoveries in £000."""
# Keep empty years when counting annual exceedances; they are part of the denominator.

import pandas as pd

threshold = 100
retention = 50
limit = 60

def recover(loss):
    return min(max(loss - retention, 0), limit)

# One row per event. Year 1 deliberately has no events.
events = pd.DataFrame({'year': [2, 2, 3, 4, 4],
                       'loss': [80, 70, 120, 100, 100]})
events['ceded'] = (events['loss'] - retention).clip(lower=0, upper=limit)
# Group only after applying the layer to each occurrence.
annual = (events.groupby('year').agg(maximum=('loss', 'max'),
          total=('loss', 'sum'), ceded=('ceded', 'sum'))
          .reindex(range(1, 5), fill_value=0))
annual['net'] = annual['total'] - annual['ceded']
# Compare strict and inclusive thresholds because events exactly at the threshold differ.
counts = [(annual['maximum'] > threshold).sum(),
          (annual['maximum'] >= threshold).sum(),
          (annual['total'] > threshold).sum(),
          (annual['total'] >= threshold).sum()]

proportions = [count / len(annual) for count in counts]
wrong_recovery = recover(annual.loc[4, "total"])
overstatement = annual.loc[4, "ceded"] - wrong_recovery
print("Event recoveries (£000):\n", events)
print("Exceedance proportions and retained overstatement (£000):", proportions, overstatement)
print('Annual event results (£000):\n', annual)
print('Occurrence >, >= and aggregate >, >= counts:', counts)
print('Year 4 per-event ceded and annual-application recovery (£000):',
      annual.loc[4, 'ceded'], recover(annual.loc[4, 'total']))

# Independent hand targets, including the zero year and attachment/exhaustion.

assert annual.loc[1, 'total'] == 0
assert events.loc[events['year'] == 4, 'loss'].tolist() == [100, 100]
assert annual['maximum'].tolist() == [0, 80, 120, 100]
assert annual['total'].tolist() == [0, 150, 120, 200]
assert counts == [1, 2, 3, 3] and len(annual) == 4
assert [recover(x) for x in (0, 50, 80, 100, 110, 120)] == [0, 0, 30, 50, 60, 60]
assert annual['ceded'].tolist() == [0, 50, 60, 100]
assert annual['net'].tolist() == [0, 100, 60, 100]
assert recover(annual.loc[4, 'total']) == 60
assert overstatement == 40
```

**R:**

```{.r #event-transfer-r}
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
```

### An Integrated Exercise for a Different Book

A separate book earns 200 policy-years in 2024. At 31 December 2024 it has paid 60 and incurred 100, in £000; a selected 1.20 incurred factor is stipulated. Of the resulting historical ultimate, 40 belongs to a catastrophe occurrence. Future cover runs for one year beginning 1 March 2025. Remove the historical catastrophe from the ordinary estimate, apply a 5% cumulative ordinary-cost adjustment over an assumed one-year interval between the historical and prospective average cost dates, and add an independent prospective catastrophe mean of 16. Assume the historical ultimate does not already contain that future inflation. Expenses are 20% of premium and the target margin 5%, both variable; future exposure is 200 policy-years. Calculate unpaid and gross rate.

For a separate prospective event catalogue, three equally weighted years have events [], [40, 30] and [100], in £000. At a strict threshold of 50, calculate occurrence and aggregate exceedance proportions, including the zero year. An occurrence treaty pays up to 20 above a 30 retention for each event, with a fresh limit, no cap or reinstatement cost and full collectability. Calculate annual gross, ceded and net. A colleague applies the treaty once to the second year's total of 70. Identify the mistake and explain what further information is needed before making a decision.

For this same book, assume the 60 historical unpaid is paid on 1 June 2025, starting cash on that date before payment is 50, and a separate historical treaty receivable of 20 is fully collectible but arrives only on 1 September. The historical receivable is not one of the future catalogue recoveries. A hypothetical management floor is 20 and no other cash flows occur in this illustration. How much funding is needed on 1 June, and can it be repaid at receipt without breaching the floor?

**Worked answer.** Ultimate is 100 × 1.20 = 120 and unpaid is 120 − 60 = 60. Ordinary historical ultimate is 120 − 40 = 80; after trend it is 84. Adding the separate future catastrophe mean gives expected gross loss 100. The 75% of premium available for loss gives an indicated rate of £100,000 / 200 / 0.75, approximately £666.67 per policy-year. The historical event and future allowance refer to different periods; retaining the former and adding the latter would double count the catastrophe component in this estimate. The factor, trend, allowance and future exposure are selected assumptions, not observed outcomes.

Annual maxima are 0, 40 and 100, so one of three exceeds 50. Annual sums are 0, 70 and 100, so two of three exceed it. Per-event recoveries are zero in the first year, 10 and zero in the second, and 20 in the third. Annual gross totals are 0, 70, 100; ceded totals 0, 10, 20; net totals 0, 60, 80. The colleague's annual application gives min(70 − 30, 20) = 20 in year two and overstates recovery by 10. Correct by applying the terms to each event before summing. The proportions describe only the stipulated three years, and the separate mean allowance of 16 is not derived from this tiny catalogue. Before a pricing or risk decision, investigate the development selection, expense basis, event definitions, dependence, treaty wording, timing and collectability. No regulatory capital result follows.

For the dated cash question, ignoring funding produces a notional 50 − 60 = −10 on 1 June: there is insufficient cash even before the 20 floor. Treating the 20 receivable as cash at that date would incorrectly conceal part of the gap. A 30 facility drawn before payment leaves 20 cash, exactly at the hypothetical floor. On 1 September the historical recovery arrives, cash becomes 40 and the receivable becomes zero, while 30 principal is still owed. Repaying the full facility immediately would leave 10, below the floor; management must arrange a later repayment or further funding, subject to agreement and costs, and investigate whether the recovery date and collectability are reliable. The 30 is a borrowing, not a premium or additional recovery. These dates and complete settlement are assumptions, not an accounting opinion or solvency determination.

### Practice: Reconstruct, Diagnose and Correct

Use a new hypothetical book and the stated 360-day exposure-year convention. One policy is covered for 360 days and another for 180 days in the valuation period; assume risk is earned uniformly. At the valuation, paid claims are £40,000 and case outstanding on known claims is £30,000. A separately selected ultimate is £100,000. Calculate earned exposure, incurred, broad IBNR and unpaid. A colleague says unpaid is £30,000 because that is ultimate less incurred. What was omitted?

**Worked answer.** Earned exposure is 360/360 + 180/360 = 1.5 policy-years. Incurred is £40,000 + £30,000 = £70,000. Broad IBNR is £100,000 − £70,000 = £30,000, whereas unpaid is £100,000 − £40,000 = £60,000. The colleague omitted the £30,000 case outstanding. The 360-day convention and uniform risk are explicit simplifications; a different time convention or seasonal exposure can change the denominator. The selected ultimate is not validated by the ledger.

Now suppose the same £70,000 incurred and £40,000 paid are observed after a reporting-process slowdown. An earlier pattern gives an incurred factor of 1.25; an independently stipulated expected ultimate is £100,000. A separately hypothesised slower pattern has factor 1.50. Calculate ultimate and unpaid by chain ladder and Bornhuetter–Ferguson under both patterns, then explain whether to release funds based on the old result.

**Worked answer.** The old chain-ladder calculation gives ultimate £87,500 and unpaid £47,500. Bornhuetter–Ferguson adds the prior's unreported one-fifth to incurred, giving ultimate £90,000 and unpaid £50,000. With the hypothesised slower factor of 1.50, chain ladder gives ultimate £105,000 and unpaid £65,000; the prior-based result is approximately £103,333 ultimate and £63,333 unpaid. A decision to release funds based only on the old incurred pattern needs review because the data-generating process changed. Compare reporting lags, exposure, case estimates and comparable cohorts before selecting a factor; these are conditional sensitivities, not a validated reserve range.

Finally, another analyst projects future catastrophe cost by taking a £600,000 historical ultimate that includes a £300,000 historical catastrophe and adding a separate £200,000 future catastrophe allowance, producing £800,000 before trend. If the other £300,000 is the ordinary base and both figures are on the same future cost level, how would you correct the indication?

**Worked answer.** Correct the double count: £600,000 − £300,000 + £200,000 = £500,000. The historical event and future losses are different periods; the error is retaining the historic component in the future estimate while adding a separate future allowance. Whether normalisation is appropriate and what allowance to select depend on evidence and purpose; no historical event alone establishes future frequency.

### Practice and Financial-Purpose Checks {#checks-for-the-additional-teaching-cases}

This continuation checks exposure, reserve methods and a separate financial-purpose illustration. Run the [renewal, claim and event stage](#teaching-repairs-python) of `teaching_repairs` first. Units and inputs remain as stated in the practice cases.

**Python:**

```{.python #teaching-repairs-continuation-python}
# Practice: 360-day exposure year; claims in £000.
exposure = 360 / 360 + 180 / 360
paid = 40
case = 30
ultimate = 100
incurred = paid + case
ibnr, unpaid = ultimate - incurred, ultimate - paid

print('Practice exposure, incurred, IBNR and unpaid:', exposure, incurred, ibnr, unpaid)
# Check the dated-claims arithmetic.
# Compare methods using the same prior and paid amount (£000).
prior = 100
old_factor, new_factor = 1.25, 1.50
old_cl, new_cl = incurred * old_factor, incurred * new_factor
old_bf = incurred + prior * (1 - 1 / old_factor)
new_bf = incurred + prior * (1 - 1 / new_factor)
estimates = {"old CL": old_cl, "old BF": old_bf, "new CL": new_cl, "new BF": new_bf}
remaining = {method: value - paid for method, value in estimates.items()}
omitted_case = unpaid - ibnr
print("Ultimate and unpaid (£000):", estimates, remaining)
print("Omitted case (£000):", omitted_case)
assert (exposure, incurred, ibnr, unpaid) == (1.5, 70, 30, 60)
assert (old_cl, old_bf, new_cl) == (87.5, 90, 105)
assert isclose(new_bf, 310 / 3, abs_tol=1e-10)
assert (old_cl - paid, old_bf - paid, new_cl - paid) == (47.5, 50, 65)
assert isclose(new_bf - paid, 190 / 3, abs_tol=1e-10)

historical, historical_event, prospective_event = 600, 300, 200
wrong = historical + prospective_event
corrected = historical - historical_event + prospective_event
print("Double-counted and corrected future losses (£000):", wrong, corrected)
assert (wrong, corrected) == (800, 500)

# Separate purpose illustration, £000; not IFRS or regulatory capital.
present_value = 100 / 1.05
resources, requirement = 130 - 100, 25
coverage_ratio = resources / requirement
print('Resources to requirement ratio:', coverage_ratio)

print('Present value, resources and requirement (£000):',
      present_value, resources, requirement)
# Check the separate financial-purpose illustration.
assert isclose(present_value, 2000 / 21, abs_tol=1e-10)
assert resources == 30 and coverage_ratio == 1.2
```

**R:**

```{.r #teaching-repairs-continuation-r}
# Practice: 360-day exposure year; claims in £000.
exposure <- 360 / 360 + 180 / 360
paid <- 40
case <- 30
ultimate <- 100
incurred <- paid + case
ibnr <- ultimate - incurred
unpaid <- ultimate - paid

print(list(exposure = exposure, incurred = incurred, ibnr = ibnr,
           unpaid = unpaid))

# Compare methods using the same prior and paid amount (£000).
prior <- 100
old_factor <- 1.25
new_factor <- 1.50
old_cl <- incurred * old_factor
new_cl <- incurred * new_factor
old_bf <- incurred + prior * (1 - 1 / old_factor)
new_bf <- incurred + prior * (1 - 1 / new_factor)
estimates <- c(old_cl = old_cl, old_bf = old_bf, new_cl = new_cl, new_bf = new_bf)
remaining <- estimates - paid
omitted_case <- unpaid - ibnr
print(list(ultimate = estimates, unpaid = remaining, omitted_case = omitted_case))
# Verify the reserve calculation.
stopifnot(exposure == 1.5, incurred == 70, ibnr == 30, unpaid == 60)
stopifnot(
  old_cl == 87.5, old_bf == 90, new_cl == 105,
  abs(new_bf - 310 / 3) < 1e-10,
  all(c(old_cl, old_bf, new_cl) - paid == c(47.5, 50, 65)),
  abs(new_bf - paid - 190 / 3) < 1e-10
)
historical <- 600
historical_event <- 300
prospective_event <- 200
wrong <- historical + prospective_event
corrected <- historical - historical_event + prospective_event
print(list(double_count = wrong, corrected = corrected))
stopifnot(wrong == 800, corrected == 500)

# Separate financial-purpose illustration, £000.
present_value <- 100 / 1.05
resources <- 130 - 100
requirement <- 25
coverage_ratio <- resources / requirement
print(coverage_ratio)

print(list(present_value = present_value, resources = resources,
           requirement = requirement))

# Verify the financial-purpose calculation.
stopifnot(
  abs(present_value - 2000 / 21) < 1e-10,
  resources == 30, resources / requirement == 1.2
)
```

### Validation, Liquidity and Transfer Checks {#executable-checks-for-the-expanded-risk-examples}

This continuation checks period-level validation, liquidity and transfer exercises. Run the [policy and treaty stage](#risk-depth-python) of `risk_depth` first for its imports and inputs, or run the complete script. All numbers remain stipulated examples.

For a cash sensitivity, change the payment in the liquidity vignette from 80 to 81 in £000. The claim-date balance falls to 19. Restoring the floor of 30 requires 11, but the committed facility of 10 brings cash only to 29. Treasury must secure another 1 by 1 June to meet the floor. If it does so on the same terms, the maturity covers repayment of all 11, leaving 44 before the first collection. With only the committed draw, cash also reaches 44 after repayment, but the June breach has already occurred. The separate transfer uses its own historical unpaid amount and floor.

**Python:**

```{.python #risk-depth-continuation-python}
# A correct aggregate total can hide offsetting errors in individual periods.
periods = pd.DataFrame({"period": [1, 2, 3], "predicted": [10, 10, 10],
                        "actual": [8, 10, 12]})
periods["residual"] = periods["actual"] - periods["predicted"]
predicted, actual = periods["predicted"], periods["actual"]
residuals = periods["residual"].tolist()

print('Predicted, actual and residual by period:')
periods["absolute_error"] = periods.residual.abs()
totals = periods[["predicted", "actual", "residual", "absolute_error"]].sum()
print(periods)
print("Totals:\n", totals)
# Verify that a perfect total conceals period errors.
assert sum(predicted) == sum(actual) == 30
assert residuals == [-2, 0, 2] and sum(map(abs, residuals)) == 4

# Separate liquidity vignette in £000. Only receipts reduce the receivable.
opening_cash = 100
payment = 80
receipts = [40, 20]
cash_floor = 30
claim_cash = opening_cash - payment
cash = [opening_cash, claim_cash]
outstanding = sum(receipts)
receivable = [outstanding, outstanding]
for receipt in receipts:
    cash.append(cash[-1] + receipt)
    receivable.append(receivable[-1] - receipt)

floor_gap = max(cash_floor - claim_cash, 0)
print("Claim-date floor gap (£000):", floor_gap)
print("Cash and receivable over time (£000):")
print(pd.DataFrame({
    "date": ["2025-05-01", "2025-06-01", "2025-07-01", "2025-10-01"],
    "cash": cash, "receivable": receivable,
}))

# The maturity arrives after the claim. Only 10 is committed.
maturity = 25
facility = 10
required = floor_gap
draw = min(required, facility)
unfunded = required - draw
flows = [opening_cash, -payment, maturity, *receipts]
stress = pd.DataFrame({
    "date": ["2025-05-01", "2025-06-01", "2025-07-01", "2025-07-15", "2025-10-01"],
    "stage": ["opening", "claim paid", "maturity", "first recovery", "final recovery"],
    "flow": flows,
    "borrowing": [0, draw, -draw, 0, 0],
    "extra_if_arranged": [0, unfunded, -unfunded, 0, 0],
})
stress["uncorrected"] = stress.flow.cumsum()
stress["committed"] = (stress.flow + stress.borrowing).cumsum()
stress["conditional"] = (stress.flow + stress.borrowing + stress.extra_if_arranged).cumsum()
stress["receivable"] = [outstanding, outstanding, outstanding, *receivable[2:]]
print("Required, committed draw and shortfall (£000):", required, draw, unfunded)
print("Stress (£000); conditional cash assumes extra borrowing:\n",
      stress.to_string(index=False))

# Independent transfer: historical claims and future events differ.
paid = 60
incurred = 100
factor = 1.2
exposure = 200
ultimate = incurred * factor
unpaid = ultimate - paid
ordinary_base = ultimate - 40
ordinary = ordinary_base * 1.05
loss_share = 1 - .20 - .05
future_loss = ordinary + 16
rate = future_loss * 1000 / exposure / loss_share
print("Ordinary base, trended and future loss (£000):", ordinary_base, ordinary, future_loss)
print("Historical ultimate and unpaid (£000), rate (£ per policy-year):",
      ultimate, unpaid, rate)

# Settle that historical unpaid amount before collecting its recovery.
transfer_opening = 50
transfer_receivable = 20
transfer_receipt = transfer_receivable
transfer_floor = 20
transfer_cash = transfer_opening - unpaid
transfer_draw = max(transfer_floor - transfer_cash, 0)
transfer_funded = transfer_cash + transfer_draw
before_repayment = transfer_funded + transfer_receipt
after_repayment = before_repayment - transfer_draw
print("1 June transfer cash before funding, draw and funded cash (£000):",
      transfer_cash, transfer_draw, transfer_funded)
print("Transfer cash before and after full repayment (£000):",
      before_repayment, after_repayment)
repayment_gap = max(transfer_floor - after_repayment, 0)
debt_before_repayment = transfer_draw
receivable_after_collection = transfer_receivable - transfer_receipt
print("1 September debt, receivable after collection, floor gap (£000):",
      debt_before_repayment, receivable_after_collection, repayment_gap)

# Future event recoveries do not enter the historical cash schedule.
events = pd.DataFrame({'year': [2, 2, 3], 'loss': [40, 30, 100]})
transfer_retention, transfer_limit = 30, 20
events['recovery'] = (events['loss'] - transfer_retention).clip(
    lower=0, upper=transfer_limit
)

print('Event losses and per-occurrence recoveries (£000):')
print(events)
annual = (events.groupby('year').agg(maximum=('loss', 'max'),
          total=('loss', 'sum'), recovery=('recovery', 'sum'))
          .reindex([1, 2, 3], fill_value=0))
annual['net'] = annual['total'] - annual['recovery']

print('Annual maximum, total, recovery and net (£000):')
print(annual)
counts = [(annual['maximum'] > 50).sum(), (annual['total'] > 50).sum()]

annual_recovery_error = layer(annual.loc[2, 'total'], transfer_retention, transfer_limit)
print("Exceedance counts and incorrect year-2 annual recovery (£000):",
      counts, annual_recovery_error)
proportions = [count / len(annual) for count in counts]
overstatement = annual_recovery_error - annual.loc[2, "recovery"]
print("Occurrence and aggregate proportions, recovery overstatement (£000):",
      proportions, overstatement)

# Fixed checks for the original cash schedules and transfer.
assert cash == [100, 20, 60, 80] and receivable == [60, 60, 20, 0]
assert cash[1] < cash_floor <= cash[2]
assert stress.uncorrected.tolist() == [100, 20, 45, 85, 105]
assert required == draw == 10 and unfunded == 0
assert stress.committed.tolist() == [100, 30, 45, 85, 105]
assert min(stress.conditional) >= cash_floor
assert (transfer_cash, transfer_draw, transfer_funded) == (-10, 30, 20)
assert (before_repayment, after_repayment) == (40, 10)
assert after_repayment < transfer_floor
assert (ultimate, unpaid, ordinary, future_loss) == (120, 60, 84, 100)
assert abs(rate - 2000 / 3) < 1e-10
assert annual['maximum'].tolist() == [0, 40, 100]
assert annual['total'].tolist() == [0, 70, 100]
assert counts == [1, 2] and annual['recovery'].tolist() == [0, 10, 20]
assert annual['net'].tolist() == [0, 60, 80]
assert annual_recovery_error == 20
```

**R:**

```{.r #risk-depth-continuation-r}
# A correct aggregate total can hide offsetting errors in individual periods.
periods <- tibble(
  period = 1:3, predicted = c(10, 10, 10),
  actual = c(8, 10, 12)
) |>
  mutate(residual = actual - predicted)
predicted <- periods$predicted
actual <- periods$actual
residuals <- periods$residual

periods <- periods |> mutate(absolute_error = abs(residual))
totals <- periods |> summarise(across(-period, sum))
print(periods)
print(totals)

# Verify that a perfect total conceals period errors.
stopifnot(
  sum(predicted) == 30, sum(actual) == 30,
  all(residuals == c(-2, 0, 2)), sum(abs(residuals)) == 4
)
# Separate liquidity vignette in £000. Only receipts reduce the receivable.
opening_cash <- 100
payment <- 80
receipts <- c(40, 20)
cash_floor <- 30
cash_stages <- tibble(
  date = as.Date(c("2025-05-01", "2025-06-01", "2025-07-01", "2025-10-01")),
  stage = c("opening", "claim paid", "first recovery", "final recovery"),
  flow = c(opening_cash, -payment, receipts),
  collected = c(0, 0, receipts)
) |>
  mutate(cash = cumsum(flow), receivable = sum(receipts) - cumsum(collected))
print(cash_stages)
claim_cash <- cash_stages |>
  filter(stage == "claim paid") |>
  pull(cash)
floor_gap <- max(cash_floor - claim_cash, 0)
cat("Claim-date floor gap (£000):", floor_gap, "\n")

# The maturity arrives after the claim. Only 10 is committed.
maturity <- 25
facility <- 10
required <- floor_gap
draw <- min(required, facility)
unfunded <- required - draw
stress <- tibble(
  date = as.Date(c("2025-05-01", "2025-06-01", "2025-07-01", "2025-07-15", "2025-10-01")),
  stage = c("opening", "claim paid", "maturity", "first recovery", "final recovery"),
  flow = c(opening_cash, -payment, maturity, receipts),
  borrowing = c(0, draw, -draw, 0, 0),
  extra_if_arranged = c(0, unfunded, -unfunded, 0, 0),
  collected = c(0, 0, 0, receipts)
) |>
  mutate(
    uncorrected = cumsum(flow),
    committed = cumsum(flow + borrowing),
    conditional = cumsum(flow + borrowing + extra_if_arranged),
    receivable = sum(receipts) - cumsum(collected)
  )
cat("Required, committed draw and shortfall (£000):", required, draw, unfunded, "\n")
cat("Stress (£000); conditional cash assumes extra borrowing:\n")
print(stress, width = Inf)

# Independent transfer: historical claims and future events differ.
paid <- 60
incurred <- 100
factor <- 1.2
exposure <- 200
ultimate <- incurred * factor
unpaid <- ultimate - paid
ordinary_base <- ultimate - 40
ordinary <- ordinary_base * 1.05
loss_share <- 1 - .20 - .05
future_loss <- ordinary + 16
rate <- future_loss * 1000 / exposure / loss_share
cat("Ordinary base, trended and future loss (£000):", ordinary_base, ordinary, future_loss, "\n")
cat("Historical ultimate and unpaid (£000), rate (£ per policy-year):",
    ultimate, unpaid, rate, "\n")

# Settle that historical unpaid amount before collecting its recovery.
transfer_opening <- 50
transfer_receivable <- 20
transfer_receipt <- transfer_receivable
transfer_floor <- 20
transfer_cash <- transfer_opening - unpaid
transfer_draw <- max(transfer_floor - transfer_cash, 0)
transfer_funded <- transfer_cash + transfer_draw
before_repayment <- transfer_funded + transfer_receipt
after_repayment <- before_repayment - transfer_draw
cat("1 June transfer cash before funding, draw and funded cash (£000):",
    transfer_cash, transfer_draw, transfer_funded, "\n")
cat("Transfer cash before and after full repayment (£000):",
    before_repayment, after_repayment, "\n")
repayment_gap <- max(transfer_floor - after_repayment, 0)
debt_before_repayment <- transfer_draw
receivable_after_collection <- transfer_receivable - transfer_receipt
cat("1 September debt, receivable after collection, floor gap (£000):",
    debt_before_repayment, receivable_after_collection, repayment_gap, "\n")

# Future event recoveries do not enter the historical cash schedule.
events <- tibble(year = c(2, 2, 3), loss = c(40, 30, 100))
transfer_retention <- 30
transfer_limit <- 20
events <- events |>
  mutate(recovery = layer(loss, transfer_retention, transfer_limit))

print("Event losses and per-occurrence recoveries (£000):")
print(events)
annual <- events |>
  group_by(year) |>
  summarise(
    maximum = max(loss), total = sum(loss),
    recovery = sum(recovery), .groups = "drop"
  ) |>
  complete(year = 1:3, fill = list(maximum = 0, total = 0, recovery = 0)) |>
  mutate(net = total - recovery)

print("Annual maximum, total, recovery and net (£000):")
print(annual)
maxima <- annual$maximum
annual_totals <- annual$total
recoveries <- annual$recovery
net <- annual$net
counts <- c(sum(maxima > 50), sum(annual_totals > 50))

year_two <- annual |> filter(year == 2) |> pull(total)
annual_recovery_error <- layer(year_two, transfer_retention, transfer_limit)
proportions <- counts / nrow(annual)
overstatement <- annual_recovery_error - sum(recoveries[annual$year == 2])
print(list(counts = counts, proportions = proportions,
           incorrect_annual_recovery = annual_recovery_error, overstatement = overstatement))

# Fixed checks for the original cash schedules and transfer.
stopifnot(
  all(cash_stages$cash == c(100, 20, 60, 80)),
  all(cash_stages$receivable == c(60, 60, 20, 0)),
  all(stress$uncorrected == c(100, 20, 45, 85, 105)),
  required == 10, draw == 10, unfunded == 0, all(stress$committed == c(100, 30, 45, 85, 105)),
  min(stress$conditional) >= cash_floor,
  transfer_cash == -10, transfer_draw == 30, transfer_funded == 20,
  before_repayment == 40, after_repayment == 10, after_repayment < transfer_floor,
  ultimate == 120, unpaid == 60, ordinary == 84, future_loss == 100,
  abs(rate - 2000 / 3) < 1e-10, all(maxima == c(0, 40, 100)),
  all(annual_totals == c(0, 70, 100)), all(counts == c(1, 2)),
  all(recoveries == c(0, 10, 20)), all(net == c(0, 60, 80)),
  annual_recovery_error == 20
)

```

## Further Reading

- [Friedland, *Estimating Unpaid Claims Using Basic Techniques*](https://www.casact.org/sites/default/files/database/studynotes_friedland_estimating.pdf), chapter 9: development and Bornhuetter–Ferguson methods. This instructional text is not a substitute for current local reporting requirements.
- [IFRS Foundation, IFRS 17 key terms](https://www.ifrs.org/supporting-implementation/supporting-materials-by-ifrs-standards/ifrs-17/key-terms/): definitions of incurred claims, remaining coverage and related measures. Consult the applicable standard and local adoption for measurement.
- [NAIC, catastrophe models](https://content.naic.org/cipr_topics/topic_catastrophe_models.htm): an overview of model components and their uses and limits; the toy catalogue in this primer is not an implementation of a full model.
- [PRA, Dynamic General Insurance Stress Test: 2026 results](https://www.bankofengland.co.uk/prudential-regulation/publication/2026/november/dygist-2026): a documented supervisory stress exercise and discussion of reinsurance dependencies. Results reflect the exercise and participants, not a forecast or a parameter set for the synthetic case.
- [FEMA's 2017 Harvey claims-process notice](https://www.fema.gov/print/pdf/node/314605): a historical primary example of a temporary change to claim advances and reporting procedures, useful when considering development-pattern stability.

```{=latex}
\ifdim\dimexpr\pagegoal-\pagetotal\relax<16\baselineskip\newpage\fi
```

- [ASOP 56, *Modeling*](https://www.actuarialstandardsboard.org/asops/modeling-3/): purpose, model testing and validation from a US actuarial practice perspective; use it to frame a model review, not as evidence that the toy model is calibrated.
- [CAS premium trend](https://www.casact.org/abstract/introduction-premium-trend): why average premium per exposure can move without a rate change; pair with the on-level example when investigating mix.
- [OpenStax binomial distribution](https://openstax.org/books/introductory-statistics/pages/4-3-binomial-distribution): a starting point for the fixed-trial, common-probability and independence assumptions used in the small aggregate example.
