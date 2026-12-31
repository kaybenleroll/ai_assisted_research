# Actuarial Health Insurance: A Practical Primer

## Introduction

A clinic sends a bill for 150. The patient's statement says they owe 36. The insurer's claims department has approved 64, but its bank statement shows a payment of only 51.20. Can all four figures be right? Which would you use to price next year's cover?

An actuary has to explain what the insurer has promised, estimate how much those promises will cost, and judge how much confidence to place in the estimate. We will follow this visit from the clinic's bill to the insurer's records, combine it with other people's experience, and work out a price for renewing their cover. Then we will revisit the price as claims arrive. A spell of low payments could mean fewer people needed treatment. It could also mean that staff have fallen behind in processing claims. The distinction matters if you are about to recommend a price cut.

The people, contracts, and transactions in the worked cases are fictional. All money amounts are in currency units. You need only arithmetic, percentages, and the ability to read a table to begin. We develop the probability and financial ideas as we use them. Follow the records first, then use either Python or R to explore how the results change.

The medical case builds in sequence. For income protection, critical illness, and long-term care, start with the event each contract covers. A medical bill alone tells us little about how long somebody will be unable to work or whether they will qualify for a lump sum. The final comparison separates the price of new cover from the amounts needed to report obligations and withstand losses. This primer introduces actuarial reasoning. It does not prepare you for a professional qualification or tell you which policy to buy.

The reporting and regional examples in “A Map of IFRS 17” and “Why the Same Service Can Be Funded Differently” were checked against primary sources. The fictional policy terms are assumptions.

### Running or Skipping the Code

The explanations, tables and figures can be read without running code. Each paired listing has Python and R tabs in HTML; choose either language, or continue to the next explanation. In PDF both languages appear in sequence. The complete standalone scripts include the inputs and checks that are omitted from some staged listings.

| Example | Python | R |
|---|---|---|
| Pooling | [pooling.py](examples/pooling.py) | [pooling.R](examples/pooling.R) |
| Policy and service records | [medical_records.py](examples/medical_records.py) | [medical_records.R](examples/medical_records.R) |
| Reversal and reissue | [medical_reversal.py](examples/medical_reversal.py) | [medical_reversal.R](examples/medical_reversal.R) |
| Renewal premium | [medical_renewal.py](examples/medical_renewal.py) | [medical_renewal.R](examples/medical_renewal.R) |
| Claims development | [medical_runoff.py](examples/medical_runoff.py) | [medical_runoff.R](examples/medical_runoff.R) |
| Risk and liquidity | [medical_risk.py](examples/medical_risk.py) | [medical_risk.R](examples/medical_risk.R) |
| Disability duration | [income_duration.py](examples/income_duration.py) | [income_duration.R](examples/income_duration.R) |
| Critical illness | [illness_events.py](examples/illness_events.py) | [illness_events.R](examples/illness_events.R) |
| Care states | [care_states.py](examples/care_states.py) | [care_states.R](examples/care_states.R) |
| Reporting register | [medical_reporting.py](examples/medical_reporting.py) | [medical_reporting.R](examples/medical_reporting.R) |
| Transfer exercise | [transfer_decision.py](examples/transfer_decision.py) | [transfer_decision.R](examples/transfer_decision.R) |

From the repository root, `just examples actuarial_health_insurance` runs all registered examples in the pinned containers. The output is synthetic and the checks do not replace judgement about real contracts or data.

## Why Health Insurance Exists and What It Pays

Suppose you can budget for a clinic visit but would struggle to pay for a hospital admission. Before you know which you will need, you can pay a known amount, the **premium**, in exchange for an insurer's promise to meet specified expenses if they arise. The written agreement is the **policy**. To see how much uncertainty you have passed to the insurer, start with what the policy leaves you to pay.

### From a Bill to a Covered Benefit

The patient is a **member**, a person covered by the policy. The clinic is the **provider**, the organisation supplying the service. In our example the member had cover on the day of the visit, the visit was a type covered by the policy, and this clinic had agreed to accept 100 in full settlement. We call 100 the **allowed amount**. The clinic writes off the other 50. It cannot collect that difference from the member under our assumed agreement.

We can now divide the 100. The policy requires the member to meet the first 20 of each eligible visit. This is the **excess**. The insurer meets 80% of what remains and the member meets 20%. Sharing a cost in these proportions is called **coinsurance**. The insurer's share of the covered expense is its **benefit**. Approval establishes the amount due. Settlement can take longer.

Work through the bill from top to bottom. Some rows show intermediate amounts, so adding the entire column would count the same money several times.

| Step | Amount | How the amount arises |
|---|---:|---|
| Clinic bill | 150 | The clinic's initial charge |
| Provider write-off | 50 | The clinic accepts 100 in full |
| Allowed amount | 100 | The starting point for sharing the cost |
| Excess | 20 | The member pays this first |
| Balance to share | 80 | Subtract 20 from 100 |
| Insurer benefit | 64 | The insurer owes 80% of 80 |
| Member's total | 36 | The member owes 20 plus 20% of 80 |

Two checks answer different questions. The insurer and member together owe 64 + 36 = 100, the amount the clinic can collect. Including the 50 written off brings us back to 150, the original bill. If you had subtracted the benefit from the bill and charged the member 86, the arithmetic would have balanced. You would still have charged the member 50 too much.

An **exclusion** is a term that puts a service or circumstance outside the policy's cover. Imagine that the clinic also supplied an excluded item. We would set it aside before calculating the benefit, then establish separately what the clinic can charge the patient for it. A provider write-off and an exclusion both remove amounts from the benefit calculation. Only the write-off in our example establishes that the clinic has given up its right to payment.

The same policy covers hospital admissions. Here are the terms we need for the historical year. Each admission counts as one service, however many days it lasts. The final column applies the terms to one eligible service at the stated allowed amount.

| Service | Allowed amount | Excess per service | Insurer share after excess | Benefit |
|---|---:|---:|---:|---:|
| Clinic visit | 100 | 20 | 80% | 64 |
| Hospital admission | 2,100 | 100 | 80% | 1,600 |

On admission, the member meets the first 100 and a further 400 of the remaining 2,000. The resulting 500 is still a substantial expense for someone who struggled to afford the full bill. A statement that the plan "covers hospital care" leaves that household with an unanswered question about affordability.

If the allowed amount falls below the excess, the member pays at most the allowed amount. The insurer's benefit stops at zero. A covered visit can therefore produce no insurer payment at all. You need the service record to distinguish that visit from one that never happened.

**Try a change in the clinic agreement.** The clinic still bills 150 but now accepts 105, a 5% increase in the allowed amount. The policy terms stay fixed. Would adding 5% to the old benefit give the right answer?

The member still pays the first 20, leaving 85 to share. The insurer owes 68, the member owes 37, and the clinic writes off 45. The extra 4 on the previous benefit of 64 is a 6.25% increase. Increasing the old benefit by 5% would give 67.20 because that calculation effectively increases the excess too. When we price a renewal, we will need to apply the policy to the new charges, even if the wording has remained exactly the same.

### Pooling, Funding, and Public Provision

Why would anyone pay a premium in a year when they never visited the clinic? Consider the decision at the start of the year. A household knows what a hospital admission would cost under the policy, but it does not know whether anyone will need one. By collecting premiums from many households, the insurer can use money contributed by those who stay well to meet expenses for those who need treatment. This sharing of uncertain costs is **pooling**. The [World Health Organization's explanation of pooling](https://www.who.int/activities/pooling) describes how collecting funds in advance allows health costs to be shared across people.

The insurer gains something from pooling too. When one household's need for an admission tells us little about another's, we can estimate the fraction of a large group needing admission more precisely than we can predict the outcome for one household. An outbreak affecting many households together undermines that reasoning. A rise in the price every hospital charges for an admission can also raise the cost of many claims together, even if the number of admissions does not change. Adding more households exposed to the same change cannot make it disappear.

A small counterexample makes the shared-risk problem visible. Suppose two covered people each have a 10% chance of a covered 100 benefit. In both of the scenarios below, each person has the same 10% chance and expected total benefits are 20. What changes is how their outcomes occur together.

| Assumption | Probability that both claim | Expected total benefit | Maximum benefit |
|---|---:|---:|---:|
| Independent claims | 1% | 20 | 200 |
| One shared shock triggers both | 10% | 20 | 200 |

With independence, multiply 0.10 by 0.10 to get a 0.01 chance of both claiming. In the shared-shock scenario the same event, with probability 0.10, causes both claims. The expected benefit for each person is still 0.10 × 100 = 10, and the total expected benefit is 20 in either scenario. Yet a 200 payout is ten times as likely under the shared shock. The average alone cannot describe the concentration of loss.

A provider concentration can create a related exposure even without simultaneous illnesses. If many insured people use the same hospital, a contract dispute, service interruption or fee change can affect many expected costs at once. The insurer needs to examine the hospital's share of its business and possible alternatives; the two-person probabilities above are assumptions, not an estimate of that exposure. Risk pooling does not guarantee independent claims or eliminate shared price changes.

The short standalone examples calculate the comparison. Their final checks use the probabilities of exactly one and two claims as a separate route to the independent-case expectation.

**Python:**

```{.python #pooling-python}
import pandas as pd

# Each person has the same chance of claiming the same benefit.
probability = 0.10
benefit = 100

# For independent claims, multiply the two probabilities to get the chance
# of paying both benefits. With a shared shock, one event triggers both.
scenarios = pd.DataFrame(
    [
        ("Independent claims", probability**2),
        ("Shared shock", probability),
    ],
    columns=["assumption", "both_claim"],
)

# Dependence changes the chance of the maximum loss, but each person's
# expected benefit is unchanged. Add the two expectations in either case.
scenarios["expected_total"] = 2 * probability * benefit
scenarios["maximum_total"] = 2 * benefit

print(scenarios.to_string(index=False))
```

**R:**

```{.r #pooling-r}
library(tibble)

# Each of two people has a 10% chance of receiving a benefit of 100.
probability <- 0.10
benefit <- 100

# With independence, multiply the two claim probabilities. A single shock
# triggers both claims, so its probability alone governs the joint payment.
scenarios <- tribble(
  ~assumption,          ~both_claim,
  "Independent claims", probability^2,
  "Shared shock",       probability
)

# The total expectation adds individual expectations in either case.
scenarios$expected_total <- 2 * probability * benefit
scenarios$maximum_total <- 2 * benefit

cat("Probability of paying both benefits and total cost by assumption\n")
scenarios |> as.data.frame() |> print(row.names = FALSE)
```

Now consider the same consultation under a different arrangement. Suppose a public scheme pays the clinic the full agreed fee for an eligible patient and the private policy reimburses only eligible expense left to the patient. The clinic still provided care. There is no expense left for this private policy to reimburse. In another arrangement the patient might choose a private appointment outside the public scheme and face the original division of the bill. Before counting either consultation as a cost to the insurer, establish who was eligible, which route they used, who paid first, and what the private policy covers after that payment. These are hypothetical arrangements. The medical case uses the private appointment with no contribution from another payer.

It also matters who bears the risk when more people seek care than expected. In our case an insurer accepts a premium and owes the benefits. Imagine instead that an employer promises the same benefits to staff, pays the claims from its own funds, and hires a company to process bills. The same company name could appear on the member's statement in both arrangements. In the second one, a surge in claims falls on the employer, even if the processing company's fee stays fixed. To identify who needs protection against unusually high claims, trace the obligation to fund them.

### When Earlier Visits Change Today's Benefit

The per-visit excess makes our first policy easy to calculate. You can decide what the insurer owes on today's visit without seeing yesterday's bill. To see when that shortcut fails, set the original policy aside for a separate example.

Under a different policy the member meets the first 100 of eligible spending **over the policy year**. This annual **deductible** can be used up over several visits. After that, the member pays 20% until their own eligible spending, including the deductible, reaches an **out-of-pocket limit** of 110. The insurer then meets all further eligible expenses that year. Both running totals start at zero each policy year. No other charges arise.

Suppose two visits each have an allowed amount of 80. The first uses 80 of the deductible. At the second visit, use 20 to finish the deductible. The member has now spent 100 of the limit of 110. How much of the remaining 60 can be shared before the insurer takes over entirely?

The member has room to pay another 10. At 20% that takes 50 of shared expense, of which the insurer pays 40. The final 10 of the visit falls entirely to the insurer. The running totals explain why two apparently identical visits produce different benefits.

| Visit | Towards deductible | Member coinsurance | Insurer benefit | Member spending to date |
|---|---:|---:|---:|---:|
| First | 80 | 0 | 0 | 80 |
| Second | 20 | 10 | 50 | 110 |

Check the two visits together. The member owes 110 and the insurer owes 50, accounting for the full 160. Applying the deductible afresh on each visit would have left the member paying all 160. Even carrying forward the deductible alone would miss the point at which the member's share stops.

Move the second visit to the first day of a new policy year. The member again meets all 80 because the deductible has reset. If you want to compare the cost of the two policy designs, knowing the total amount spent at the clinic is insufficient. You also need to know which visits belong to the same person and which occurred in the same policy year.

## From Individual Policies to Usable Experience

Return to the original policy with its excess on each service. The insurer wants to learn from everyone it covered last year, including people who sent no bills. We need to connect three different kinds of evidence. The enrolment record establishes who could claim. The service record tells us what happened. The payment record tells us when money changed hands. Confusing the three can change the price we recommend.

### Policy and Member Records

We use 2024 as our historical year (year −1). We prepare the quote in December 2025 (year 0) for cover in 2026 (year +1). Each member has a separate policy. All use the visit and admission terms above throughout year −1. A member identifier lets us follow one person, and the policy identifier tells us which terms to apply. Groups A and B label two sets of members whose use of services we will compare. The labels say nothing about anyone's medical condition.

Here is a short extract from the enrolment file. The end column gives the first day without cover under this record. A service on that day would require another record showing that cover had continued.

| Member | Policy | Group | First covered day | First day outside cover |
|---|---|---|---|---|
| A001 | P1 | A | 1 January 2024 | 1 January 2025 |
| A066 | P66 | A | 1 January 2024 | 1 January 2025 |
| B001 | P76 | B | 1 January 2024 | 1 January 2025 |

The full file has 75 people in A and 25 in B, all covered throughout year −1. A **member-month** is one person's cover for one month. We call the amount of time covered the **exposure**. The two groups contribute 900 and 300 member-months respectively, giving 1,200 member-months in which the insurer provided cover.

Member A066 has no visits or admissions in the completed records. That member still contributes 12 member-months. If you start with a list of people who claimed, you lose A066 and everyone else like them. Dividing the same benefit total by fewer months then makes cover look more expensive per month. Start with enrolment and attach the services you can match to it. Treat an empty service history as evidence of no use only after checking that the records are complete for the question you are asking.

**Change one cover date.** In a separate copy of the records, let A066 join on 16 January 2024. Count covered days in a partial month and divide by the number of calendar days in that month. The member contributes 16/31 of January, including both 16 and 31 January, and all eleven remaining months. The original exposure falls by 15/31 of a member-month. The benefit total stays the same because this member had no services. A blank joining date would be a different problem. We would have to recover the date before assigning an exposure.

### Claims, Reports, and Payments

A **claim** is a request for a benefit. For this visit we need the date the patient received care, the date the insurer learned of it, and each date on which the insurer paid money. Each record has its own identifier so we can follow it even if the same person returns to the same clinic.

Here is the visit behind the opening bill. All dates in this extract fall in 2024. The service line identifies a single item of care. We label line 1 as V1 and link it to report R1. For simplicity we place each historical service on the fifteenth of its month and its report on the last day of the same month.

| Record | Reference | Date | Evidence |
|---|---|---|---|
| Service V1 | Member A001 | 15 January | Clinic visit billed at 150 and allowed at 100 |
| Report R1 | Service V1 | 31 January | Claim received and benefit of 64 approved |

First check that A001 was enrolled on 15 January. Then use P1's terms for a visit on that date. Here we assume the insurer approved the claim on receipt. In another file you might find an earlier report with the amount still under review. Treating every reported claim as approved would overstate what the claims team had established.

For this historical case the insurer settles each benefit in three instalments of 80%, 15%, and 5%, starting at the end of the service month. We use this artificial schedule so that you can trace the timing exactly. There are two separate uses of 80% in this visit. One determines how much the insurer owes after the excess. The other determines how much of that obligation it settles in January.

The payment file records each transfer against the same service line. The final column shows how much of the approved benefit remains unpaid after that transfer.

| Payment | Service | Date | Cash paid | Still owed |
|---|---|---|---:|---:|
| 1 | V1 | 31 January | 51.20 | 12.80 |
| 2 | V1 | 29 February | 9.60 | 3.20 |
| 3 | V1 | 31 March | 3.20 | 0 |

At 31 January, the insurer has incurred an obligation of 64 for care already provided and has paid 51.20. The remaining 12.80 is known at that date. The clinic's bill of 150 and the member's share of 36 answer other questions. For a renewal estimate based on this completed visit, use 64 as the cost of the insurer's promise. For a January cash budget, use 51.20. Counting only January cash as the cost of January treatment would lose both later instalments.

Now try assembling the files. If you copy the service details onto every payment row and total the benefit column, you will count the 64 three times. Instead, select the payments available by the date of interest, total them for each service, and attach that one total to the service record. Preserve services with no payment yet. You should recover one visit, one approved benefit, and three transfers once settlement is complete.

There is a limit to what this check can establish. A reported visit awaiting payment is visible in the claims file. A visit that has happened but has yet to be reported can be absent altogether. For a closed year we can trace services through to settlement. When we repeat the exercise partway through the renewal year, we will have to estimate the cost of care that has yet to appear in the records.

### When a Transfer Is Reversed and Reissued

Take a separate copy of the first payment for V1. Suppose the bank returns the 51.20 because the account details were wrong. The insurer corrects those details and sends the same amount again. The approved benefit remains 64. This illustration uses a signed transaction history alongside the main claims ledger, where payments are non-negative. Do not add these entries to that ledger.

Each posting has its own identifier. A positive amount means the insurer paid cash out. A negative amount means cash came back. The reversal points to the original transfer, and the reissue points to the reversal that made a replacement necessary.

| Posted in 2024 | Transaction | Type | Linked transaction | Cash paid out |
|---|---|---|---|---:|
| 31 January | T1 | Transfer | — | 51.20 |
| 1 February | T2 | Reversal | T1 | −51.20 |
| 2 February | T3 | Reissue | T2 | 51.20 |

At each cut-off, use only postings through the end of that day. Check the identifiers before summing. The scripts use whole cents and print the net cash at four successive cut-offs.

| End of day in 2024 | Visible transactions | Net cash paid |
|---|---|---:|
| 30 January | None | 0.00 |
| 31 January | T1 | 51.20 |
| 1 February | T1, T2 | 0.00 |
| 2 February | T1, T2, T3 | 51.20 |

Deleting T1 would change the January snapshot. Counting both outgoing transfers without the reversal would give 102.40. With the full history, the first instalment contributes 51.20 once. The later instalments of 9.60 and 3.20 then bring the total to 64.

Try omitting T1. The reversal is now an orphan because it points to a missing transaction. Restore the original posting from the bank record before recalculating. If T1 appears twice, check both rows against the bank record and resolve the duplicate identifier before summing. The scripts reject both faulty histories.

**Python:**

```{.python #medical-reversal-python}
import numpy as np
import pandas as pd

# A first instalment is paid, reversed and reissued for the same visit.
# Keep the original posting. A reversal returns cash to the insurer.
transactions = pd.DataFrame([
    ("T1", "V1", "2024-01-31", "transfer", None, 5120),
    ("T2", "V1", "2024-02-01", "reversal", "T1", -5120),
    ("T3", "V1", "2024-02-02", "reissue", "T2", 5120),
], columns=["id", "service", "posted", "kind", "linked_to", "cents"])
transactions["posted"] = pd.to_datetime(transactions.posted)


def net_cash(records, cutoff):
    # A midnight timestamp represents a whole day, including all its postings.
    if not isinstance(cutoff, pd.Timestamp) or cutoff.tz is not None:
        raise ValueError("Expected a date-only cut-off")
    if cutoff != cutoff.normalize():
        raise ValueError("Expected a date-only cut-off")

    posted = records.posted
    if not pd.api.types.is_datetime64_any_dtype(posted) or posted.dt.tz is not None:
        raise ValueError("Expected date-only postings")
    if posted.isna().any() or not posted.eq(posted.dt.normalize()).all():
        raise ValueError("Missing or invalid posting date")

    # Freeze the history first. A future correction cannot change today's cash.
    visible = records.loc[records.posted <= cutoff]
    if visible.id.isna().any() or not visible.id.is_unique:
        raise ValueError("Missing or duplicate transaction ID")
    kinds = ["transfer", "reversal", "reissue"]
    if visible.service.isna().any() or not visible.kind.isin(kinds).all():
        raise ValueError("Missing service or invalid transaction type")
    if not visible.linked_to.isna().eq(visible.kind.eq("transfer")).all():
        raise ValueError("Only transfers may omit a link")

    # Work in whole cents. Only reversals have negative cash flow here.
    cents = visible.cents
    if cents.dtype.kind not in "iuf" or cents.isna().any() or not np.isfinite(cents).all():
        raise ValueError("Expected finite amounts")
    if not cents.mod(1).eq(0).all():
        raise ValueError("Expected whole cents")
    reversal = visible.kind.eq("reversal")
    if cents.eq(0).any() or not cents.lt(0).eq(reversal).all():
        raise ValueError("Incorrect transaction sign")

    # Each correction must point to a visible, earlier posting for this service.
    corrections = visible.loc[visible.kind.ne("transfer")]
    if not corrections.linked_to.is_unique:
        raise ValueError("Repeated correction link")
    links = corrections.merge(
        visible, left_on="linked_to", right_on="id", how="left",
        suffixes=("", "_prior"), validate="one_to_one",
    )
    if links.id_prior.isna().any():
        raise ValueError("Orphan correction")

    # Reverse a transfer, then reissue against its reversal. Each pair
    # must cancel exactly and refer to the same service in date order.
    expected = links.kind.map({"reversal": "transfer", "reissue": "reversal"})
    valid = (
        links.kind_prior.eq(expected)
        & links.service.eq(links.service_prior)
        & links.posted.gt(links.posted_prior)
        & links.cents.eq(-links.cents_prior)
    )
    if not valid.all():
        raise ValueError("Inconsistent correction")

    return visible.cents.sum()


# Compare the day before payment with each day on which a posting arrives.
dates = pd.date_range("2024-01-30", "2024-02-02")
snapshots = pd.DataFrame({"as_of": dates})
snapshots["net_cents"] = [net_cash(transactions, date) for date in dates]

print(transactions.to_string(index=False))
print(snapshots.to_string(index=False))
```

**R:**

```{.r #medical-reversal-r}
library(dplyr)
library(tibble)

# One visit, separate from the claims ledger. The original payment and
# its replacement are cash outflows. The reversal cancels the first outflow.
transactions <- tribble(
  ~id,  ~service, ~posted,      ~kind,      ~linked_to, ~cents,
  "T1", "V1",     "2024-01-31", "transfer", NA,          5120,
  "T2", "V1",     "2024-02-01", "reversal", "T1",       -5120,
  "T3", "V1",     "2024-02-02", "reissue",  "T2",        5120
) |>
  mutate(posted = as.Date(posted))

net_cash <- function(records, cutoff) {
  # The cut-off includes the entire posting day. Intraday times would
  # require a separate rule for the order of postings on the same day.
  date_only <- function(x) {
    inherits(x, "Date") && all(is.finite(x)) && all(as.numeric(x) %% 1 == 0)
  }

  if (length(cutoff) != 1 || !date_only(cutoff)) stop("Expected a date-only cut-off")
  if (!date_only(records$posted)) stop("Missing or invalid posting date")

  # A later correction cannot change an earlier snapshot.
  visible <- records |> filter(posted <= cutoff)

  if (anyNA(visible$id) || anyDuplicated(visible$id)) {
    stop("Missing or duplicate transaction ID")
  }
  kinds <- c("transfer", "reversal", "reissue")
  if (anyNA(visible$service) || !all(visible$kind %in% kinds)) {
    stop("Missing service or invalid transaction type")
  }
  if (!all(is.na(visible$linked_to) == (visible$kind == "transfer"))) {
    stop("Only transfers may omit a link")
  }

  # Positive cents are paid out. Whole cents allow exact cancellation.
  cents <- visible$cents
  if (!is.numeric(cents) || !all(is.finite(cents))) stop("Expected finite amounts")
  if (!all(cents == floor(cents))) stop("Expected whole cents")
  if (!all(if_else(visible$kind == "reversal", cents < 0, cents > 0))) {
    stop("Incorrect transaction sign")
  }

  # Match each correction to exactly one earlier posting for this service.
  # A second correction against the same posting would count it twice.
  corrections <- visible |> filter(kind != "transfer")
  if (anyDuplicated(corrections$linked_to)) stop("Repeated correction link")
  links <- corrections |>
    left_join(
      visible, by = c("linked_to" = "id"), keep = TRUE,
      suffix = c("", "_prior"), relationship = "one-to-one"
    )
  if (anyNA(links$id_prior)) stop("Orphan correction")

  # Only full corrections are allowed here. A reversal cancels a transfer
  # and a reissue cancels that reversal, each for the opposite signed amount.
  expected <- recode(links$kind, reversal = "transfer", reissue = "reversal")
  valid <- links$kind_prior == expected &
    links$service == links$service_prior &
    links$posted > links$posted_prior &
    links$cents == -links$cents_prior
  if (!all(valid)) stop("Inconsistent correction")

  sum(visible$cents)
}

# Take one snapshot per day, starting before the first transfer.
dates <- seq(as.Date("2024-01-30"), as.Date("2024-02-02"), by = "day")
snapshots <- tibble(
  as_of = dates,
  net_cents = vapply(dates, function(date) net_cash(transactions, date), 0)
)
cat("Signed postings in cents\n")
print(transactions)
cat("Cumulative net cash paid in cents at each day end\n")
print(snapshots)
```

### Reproducing the Closed-Year Records

The input table for each group supplies five fields: its label, number of members, number eligible to be assigned a synthetic service, visits per month, and the number of months with one admission. For example, group A has 75 members, 65 possible users, 15 visits a month and one admission in each of the first nine months. The generator assigns services cyclically among the possible users. It deliberately reserves A066–A075 and B023–B025 as the 13 non-users, so that a join beginning with claims can be tested against the full enrolment file. This allocation is a fixture design, not an estimate of real member behaviour.

The scripts count covered days divided by calendar days for each month. Every base member has full-year cover, so the resulting exposure is 1,200 member-months. In the separate A066 example, joining on 16 January leaves 1,200 − 15/31 member-months in total; insurer benefits are unchanged because A066 has no services. The scripts rebuild the exposure and calculate the resulting portfolio rate. A shortcut that counts only members covered at the start of January would lose the entire partial month.

The complete standalone scripts generate the same historical policy and service records, then aggregate exposure and insurer benefits. The first stage below shows the core calculation in each language. Select either tab in HTML; both listings appear in print. The full scripts also check the bill, payment dates, annual deductible and partial-month examples above. The repeating service allocation is a synthetic construction rule, not evidence about individual patterns of care.

**Python:**

```{.python #medical-records-python}
from itertools import cycle

import pandas as pd

# Each member has cover throughout 2024. Visits occur every month.
# Group A has one admission a month through September, B throughout the year.
groups = pd.DataFrame(
    [
        ("A", 75, 65, 15, 9),
        ("B", 25, 22, 10, 12),
    ],
    columns=["group", "members", "users", "visits_per_month", "admission_months"],
)

# The allowed charge and excess are currency amounts per service.
terms = pd.DataFrame(
    [("visit", 100, 20), ("admission", 2100, 100)],
    columns=["service", "allowed", "excess"],
)
months = pd.date_range("2024-01-01", periods=12, freq="MS")

# Build the full roster before assigning services. The first day of
# cover counts, but the end date is the first day without cover.
roster = [
    (f"{row.group}{number:03d}", row.group)
    for row in groups.itertuples()
    for number in range(1, row.members + 1)
]
enrolment = pd.DataFrame(roster, columns=["member", "group"])
enrolment["policy"] = "P" + (enrolment.index + 1).astype(str)
enrolment["start"] = months.min()
enrolment["end"] = months.max() + pd.offsets.MonthBegin()

# Cycle through the designated users in each group across months.
# The other members have exposure but no claims.
events = []
for row in groups.itertuples():
    group_ids = enrolment.loc[enrolment.group.eq(row.group), "member"]
    users = cycle(group_ids.head(row.users))

    for month in months:
        services = ["visit"] * row.visits_per_month
        if month.month <= row.admission_months:
            services.append("admission")

        # Treat on the 15th and report at month end in this synthetic file.
        treatment = month + pd.Timedelta(days=14)
        events.extend((next(users), treatment, service) for service in services)

lines = pd.DataFrame(events, columns=["member", "service_date", "service"])
number = (lines.index + 1).astype(str)
lines["line_id"] = lines.service.map({"visit": "V", "admission": "A"}) + number
lines["report_id"] = "R" + number
lines["reported"] = lines.service_date + pd.offsets.MonthEnd()


def covered_months(roster):
    # Intersect two intervals with exclusive ends. A day outside cover
    # contributes nothing, even when the policy starts after the month.
    assert roster[["start", "end"]].notna().all().all()
    assert (roster.start < roster.end).all()

    calendar = pd.DataFrame({
        "month": months,
        "next_month": months + pd.offsets.MonthBegin(),
    })
    exposure = roster.merge(calendar, how="cross")
    first_day = exposure[["start", "month"]].max(axis=1)
    after_last_day = exposure[["end", "next_month"]].min(axis=1)

    # Divide by the actual days in each month, including leap-year February.
    days_covered = (after_last_day - first_day).dt.days.clip(lower=0)
    days_in_month = (exposure.next_month - exposure.month).dt.days
    exposure["months"] = days_covered / days_in_month
    return exposure.groupby("member").months.sum()


# Eligibility depends on the treatment date, even if the report arrives later.
# Keep unmatched lines visible so a missing member or term fails the check.
claims = lines.merge(enrolment, on="member", how="left", validate="many_to_one")
claims = claims.merge(terms, on="service", how="left", validate="many_to_one")
assert claims.notna().all().all()
assert ((claims.start <= claims.service_date) & (claims.service_date < claims.end)).all()


def benefit(allowed, excess):
    # The insurer pays 80% of the positive balance on each service.
    balance = (allowed - excess).clip(lower=0)
    return 0.80 * balance


claims["insurer"] = benefit(claims.allowed, claims.excess)
claims["member_share"] = claims.allowed - claims.insurer

# Aggregate first so a person with several services contributes exposure once.
cost = claims.groupby("member")[["insurer", "member_share"]].sum()


def member_costs(roster):
    exposure = covered_months(roster)
    # Left joins retain the non-users. Only a complete service ledger
    # justifies treating their missing costs as zero.
    joined = roster.set_index("member", verify_integrity=True).join(exposure).join(cost)
    return joined.fillna({"insurer": 0, "member_share": 0})


def by_group(members):
    annual = members.groupby("group")[["months", "insurer", "member_share"]].sum()
    annual["per_member_month"] = annual.insurer / annual.months
    return annual


members = member_costs(enrolment)
non_users = members.index.difference(cost.index)
annual = by_group(members)

# Pool the totals to weight the group rates by exposure.
average = annual.insurer.sum() / annual.months.sum()

print("Member-months and annual costs in currency units")
print(annual.to_string())
print("Members without services:", ", ".join(non_users))
print(f"Total insurer benefit: {annual.insurer.sum():,.2f}")
print(f"Insurer cost per member-month: {average:.2f}")

# Starting with the service file would keep all benefits but omit
# the months of cover for people with no services. Compare both rates.
users = members.loc[members.index.isin(cost.index)]
users_only_rate = users.insurer.sum() / users.months.sum()

print(f"Users only: {len(users)} people, {users.months.sum():g} member-months")
print(f"Apparent cost per member-month: {users_only_rate:.2f}")
print(f"Restore all covered members: {average:.2f} per member-month")
print(f"Member share: {annual.member_share.sum():,.2f}")
print(f"Allowed charges: {claims.allowed.sum():,.2f}")
```

**R:**

```{.r #medical-records-r}
library(dplyr)
library(tibble)
library(tidyr)

# In 2024 every member has a full year of cover. Each group has a fixed
# number of visits per month. Admissions occur once a month from January
# for the number of months shown.
groups <- tribble(
  ~group, ~members, ~users, ~visits_per_month, ~admission_months,
  "A",          75,     65,                15,                 9,
  "B",          25,     22,                10,                12
)

# Allowed amounts and excesses are in currency units per service.
terms <- tribble(
  ~service,    ~allowed, ~excess,
  "visit",          100,      20,
  "admission",     2100,     100
)

# Start with the full roster so non-users contribute exposure too.
# Cover includes the start date and excludes the end date.
months <- seq(as.Date("2024-01-01"), by = "month", length.out = 12)
month_ends <- seq(as.Date("2024-02-01"), by = "month", length.out = 12) - 1
enrolment <- groups |>
  uncount(members, .id = "number") |>
  transmute(
    member = sprintf("%s%03d", group, number),
    group, policy = paste0("P", row_number()),
    start = min(months), end = max(month_ends) + 1
  )

# Assign each service to the 15th and each report to month end.
# Cycle through the first 65 members in A and 22 in B. This stipulated
# allocation leaves the other covered members with no services.
calendar <- tibble(month = 1:12, service_date = months + 14, reported = month_ends)
lines <- groups |>
  cross_join(calendar) |>
  mutate(count = visits_per_month + (month <= admission_months)) |>
  uncount(count, .id = "sequence") |>
  mutate(
    user_number = (row_number() - 1) %% users + 1,
    member = sprintf("%s%03d", group, user_number),
    .by = group
  ) |>
  transmute(
    member, service_date, reported,
    service = if_else(sequence <= visits_per_month, "visit", "admission"),
    line_id = paste0(if_else(service == "visit", "V", "A"), row_number()),
    report_id = paste0("R", row_number())
  )

# A partial month earns the covered fraction of its calendar days.
# Use the same exclusive end convention for cover and calendar months.
covered_months <- function(roster) {
  stopifnot(!anyNA(roster$start), !anyNA(roster$end), all(roster$start < roster$end))
  roster |>
    cross_join(tibble(month = months, next_month = month_ends + 1)) |>
    mutate(
      first_day = pmax(start, month),
      after_last_day = pmin(end, next_month),
      days = pmax(0, as.numeric(after_last_day - first_day)),
      fraction = days / as.numeric(next_month - month)
    ) |>
    summarise(months = sum(fraction), .by = member)
}

# Match each service to one enrolment and one benefit schedule.
# Cover depends on the treatment date, even if the report arrives later.
claims <- lines |>
  left_join(enrolment, by = "member", relationship = "many-to-one") |>
  left_join(terms, by = "service", relationship = "many-to-one")
stopifnot(
  !anyNA(claims),
  all(claims$start <= claims$service_date),
  all(claims$service_date < claims$end)
)

# The insurer pays 80% of the balance above the excess on each line.
# The member pays the rest of the allowed amount.
benefit <- function(allowed, excess) {
  pmax(allowed - excess, 0) * 0.80
}

claims <- claims |>
  mutate(insurer = benefit(allowed, excess), member_share = allowed - insurer)

# Aggregate first so a person with several services contributes exposure once.
cost <- claims |>
  summarise(insurer = sum(insurer), member_share = sum(member_share), .by = member)

# A covered member absent from the complete service file has zero cost.
member_costs <- function(roster) {
  roster |>
    left_join(covered_months(roster), by = "member") |>
    left_join(cost, by = "member") |>
    replace_na(list(insurer = 0, member_share = 0))
}

by_group <- function(members) {
  members |>
    summarise(across(c(months, insurer, member_share), sum), .by = group) |>
    mutate(per_member_month = insurer / months)
}

members <- member_costs(enrolment)
non_users <- members |> anti_join(cost, by = "member") |> pull(member)
annual <- by_group(members)

# Pool the totals so each group's weight reflects its covered months.
average <- sum(annual$insurer) / sum(annual$months)

cat("Member-months and annual costs in currency units\n")
print(annual)
cat("Members without services:", paste(non_users, collapse = ", "), "\n")
cat(sprintf("Total insurer benefit: %.2f\n", sum(annual$insurer)))
cat(sprintf("Insurer cost per member-month: %.2f\n", average))

# Starting with the service file loses exposure but keeps all benefits.
# Compare the resulting inflated rate with the full-roster rate.
users <- members |> semi_join(cost, by = "member")
users_only_rate <- sum(users$insurer) / sum(users$months)
cat(sprintf("Users only: %d people, %g member-months\n", nrow(users), sum(users$months)))
cat(sprintf("Apparent cost per member-month: %.2f\n", users_only_rate))
cat(sprintf("Restore all covered members: %.2f per member-month\n", average))
cat(sprintf("Member share: %.2f\n", sum(annual$member_share)))
cat(sprintf("Allowed charges: %.2f\n", sum(claims$allowed)))
```

The resulting annual table gives 900 member-months and 25,920 of insurer benefits for group A, compared with 300 member-months and 26,880 for group B. Across both groups, 52,800 divided by 1,200 is 44 per member-month. Group B's higher amount per month reflects the stipulated services and mix; it does not identify a cause or establish what another population will cost.

Check the split of the year's allowed charges. The members owe 36 for each of 300 visits and 500 for each of 21 admissions, or 21,300. Together with the insurer's 52,800 that accounts for all 74,100 of allowed charges.

What if we had kept only people with a service record? Losing the 13 non-users would leave 87 people and 1,044 member-months. The same 52,800 divided by 1,044 gives an apparent cost of 50.57 per member-month. Restore the 13 people from enrolment, including their 12 months each and zero benefits, and the rate returns to 44. No treatment or payment changed.

The next step is to turn these historical rates into a forward-looking renewal estimate.

## Estimating Medical Costs and Setting a Price

In December 2025 the insurer must quote for another year of cover. Suppose an employer arranges these individual policies for its staff and asks for a single price per member-month. It expects to cover 100 people each month, just as in 2024. The clinic and hospital both expect their agreed charges to rise by 5%. A first attempt might be to take the average monthly benefit cost per person in 2024 and increase it by 5%. Before you recommend that price, ask which people are renewing, how frequently they will need each service, and how the policy will divide the new bill.

### Utilisation and Unit Cost

Start with the completed 2024 records. We have allowed time for the last instalments on December services to arrive in February 2025. We count each visit and admission once, in the year the care took place. We include all the benefits due for that care, even when the insurer paid part of the money in the following year.

**Utilisation** describes how much care people use. To compare groups of different sizes, we need a frequency, the number of services divided by the time people were covered. An admission and a visit cost very different amounts, so keep separate counts for them. The service records give us these totals alongside the exposure from enrolment.

| Group | Member-months | Visits | Admissions | Visits per member-month | Admissions per member-month |
|---|---:|---:|---:|---:|---:|
| A | 900 | 180 | 9 | 0.20 | 0.01 |
| B | 300 | 120 | 12 | 0.40 | 0.04 |

Which group used the clinic more? A generated more visits in total. Yet B had twice as many visits for the same amount of cover. Divide 120 visits by 300 member-months to get 0.40 visits per member-month. That is equivalent to 40 visits per 100 member-months. The same person can visit several times, so the frequency alone cannot tell you the proportion of members who attended.

With many groups and periods, you could use a **generalised linear model** (GLM) to estimate visit rates while allowing for several characteristics at once. In a Poisson model for visit counts with a **log link**, you model the logarithm of the expected count. Include the logarithm of positive member-months as an **offset**, a term with a fixed coefficient of one. At the same rate, twice the exposure then gives twice the expected count. The [GLM primer's worked example](../primer_glm/primer_glm.html#poisson-counts-and-a-worked-offset) develops that calculation. Our two group totals alone cannot tell us which characteristics explain the difference.

The **unit cost** depends on whose accounts you are reading. The clinic accepts 100 per visit, of which the insurer owes 64. We want the insurer's cost, so we multiply the visit frequency by 64. The units tell us why the calculation works. Visits per member-month multiplied by currency units per visit gives currency units per member-month. Repeat the calculation for admissions at an insurer benefit of 1,600 each, then add the two contributions.

The first three cost columns below give amounts per member-month. The last column multiplies each group's combined cost by its own exposure to recover the year's benefits.

| Group | Visit cost | Admission cost | Combined | Full-year benefits |
|---|---:|---:|---:|---:|
| A | 12.80 | 16.00 | 28.80 | 25,920 |
| B | 25.60 | 64.00 | 89.60 | 26,880 |

B contributed only a quarter of the exposure but accounted for slightly more than half of the benefits. The admission column explains most of the difference in cost per member-month. Even an infrequent event can drive a premium when each occurrence costs the insurer a great deal.

The figure shows the same service costs per member-month as the table. The longer admission bars account for most of the gap; the numbers are synthetic and do not tell us why the groups used different amounts of care.

![Group B has higher insurer costs per member-month for both services. The gap is larger for hospital admissions than for clinic visits.](figures/medical_service_costs.png)


Together the groups cost 52,800 over 1,200 member-months, or 44 per member-month. As a check, ignore the group labels and go back to the service counts. The insurer owes 64 for each of 300 visits and 1,600 for each of 21 admissions. That gives 19,200 for visits and 33,600 for admissions, again totalling 52,800. Taking a simple average of the two group rates would give each group equal influence even though A supplied three times as much exposure.

### Who Will Use the Cover Next Year?

For the renewal, assume that each month brings 60 members in A and 40 in B. Keep each group's historical frequencies and benefits for the moment. The following table asks what a month would cost if only the membership changed.

| Group | Members | Expected visits | Expected admissions | Expected benefits |
|---|---:|---:|---:|---:|
| A | 60 | 12 | 0.60 | 1,728 |
| B | 40 | 16 | 1.60 | 3,584 |
| Total | 100 | 28 | 2.20 | 5,312 |

For A, 60 member-months at 0.01 admissions per member-month give 0.60 expected admissions. An **expected count** is an average over the possible outcomes we have allowed for. Each actual month will have a whole number of admissions. A value of 0.60 by itself tells us neither the probability of at least one admission nor how often several will happen together.

There is a second way to see the effect of the change in **mix**, the proportions of the two groups in the portfolio. We have replaced 15 member-months costing 28.80 each with 15 costing 89.60 each. The difference is 15 × (89.60 − 28.80) = 912. That explains the whole increase from the old average of 4,400 a month to 5,312. Nobody in either group had to use more care for this increase to arise.

The new mix is an assumption supplied for the quote. To investigate a real change, start by separating people who joined from people whose cover ended. A **lapse** occurs when a policy ceases before its scheduled end, for example because the policyholder stops paying premiums. A decision to let cover expire at renewal can also change the membership. If people who expect to use more care are especially likely to keep a generous plan, that **selection** can raise the average cost among those remaining. An employer transferring an entire department into the plan could also change the mix, without anyone choosing cover on the basis of expected treatment. The totals alone cannot distinguish the two explanations.

An insurer's process for assessing proposed risks and deciding what terms to offer is called **underwriting**. Before using a historical difference to change anyone's terms, establish how membership was determined, what the group labels mean, and what the applicable rules and contract permit. Here we use A and B to estimate one combined cost. We have no basis for charging an individual the historical average for their group.

### Benefit Design and Medical Trend

We now add two assumptions about change over time, often called **trend**. Within each group, visits per member-month rise by 10% and admissions per member-month stay unchanged. Allowed charges for both services rise by 5%. These are assumed changes across the entire interval from the historical experience to the renewal year. Apply each once. We have only one year of experience here and cannot estimate a rate of growth from it.

For the projected membership, the 12 visits in A become 13.2 and the 16 in B become 17.6. Together that gives 30.8 expected visits a month. One possible reason to investigate higher use would be a change in access to appointments. If the policy had reduced what people pay at the clinic, that too could affect attendance. In this example we have stipulated the change in use and held the policy fixed. The arithmetic supplies no evidence for either explanation.

Now return to the agreement with each provider. Increase the allowed charge first, then deduct the original fixed excess and take the insurer's 80% share of the balance.

| Service | New allowed amount | Fixed excess | Balance | New insurer benefit |
|---|---:|---:|---:|---:|
| Visit | 105 | 20 | 85 | 68 |
| Admission | 2,205 | 100 | 2,105 | 1,684 |

The visit benefit rises by 4 on a base of 64. The admission benefit rises by 84 on a base of 1,600. Both providers increased their fees by the same percentage, yet the visit benefit grew faster in percentage terms. The excess absorbed a larger fraction of the original visit fee than of the admission fee. Holding that amount fixed leaves the insurer exposed to more of the increase relative to its original payment. This amplification is sometimes called **benefit leverage**.

We can now put the projected service counts and the new benefits together for one renewal month.

| Service | Expected count | Benefit per service | Expected monthly cost |
|---|---:|---:|---:|
| Visit | 30.8 | 68 | 2,094.40 |
| Admission | 2.2 | 1,684 | 3,704.80 |
| Total | | | 5,799.20 |

To explain a proposed increase to the employer, change one assumption at a time. Each row keeps the changes made in all the rows above it. The final column compares the row with the one immediately before it.

| Assumptions in force | Monthly benefits | Increase |
|---|---:|---:|
| Historical average | 4,400.00 | |
| Renewal membership mix | 5,312.00 | 912.00 |
| Higher visit frequency | 5,491.20 | 179.20 |
| Higher allowed charges | 5,799.20 | 308.00 |

The extra 2.8 visits cost 64 each in the frequency step. The final step then allows for higher fees on all 30.8 visits, including the extra ones. If we changed fees first, the frequency step would value the extra visits at 68 each. The final cost would be the same, but we would allocate the interaction between higher use and higher fees differently. State the order whenever you attribute a change to its components.

The largest increase in this calculation comes from the proposed membership. Before arguing about the last decimal place in the fee increase, check the employer's expected enrolment. An outdated list could move the quote materially even if every fee were known with certainty.

**Would more generous cover change the cost even if nobody changed their behaviour?** In a separate proposal, cut the visit excess from 20 to 10 for both groups. Keep the allowed fee at 105 and leave hospital terms and membership unchanged. The insurer would owe 80% of 95, or 76, on each visit. At the same 30.8 expected visits, the extra 8 per visit would add 246.40 a month.

Now suppose group A makes one extra visit a month on average, taking its expected count from 13.2 to 14.2. B stays at 17.6. The extra visit adds a further 76, bringing the increase to 322.40. The first step follows from the new terms. The second depends on an assumption about use. A rise in visits after a change in cover could also reflect easier access to appointments. Keep the original excess of 20 and the original 30.8 visits for the quote.

### A Renewal Premium

The expected monthly claim cost for 100 members is 5,799.20, or 57.992 per member-month. Suppose administration costs another 6 per member-month regardless of premium. A separate expense takes 10% of whatever premium the insurer collects. We will solve for the premium that covers these costs on average, with no further margin.

Let $P$ denote the premium per member-month. After the percentage expense, each unit of premium leaves 0.90 to pay for claims and administration. Matching the money available to the money needed gives

$$
0.90 P = 57.992 + 6 = 63.992.
$$

Divide both sides by 0.90. The resulting premium is $P = \frac{63.992}{0.90} = 71.102222\ldots$ per member-month. A useful check is to work in reverse. Retain 90% of the unrounded premium and deduct 6. The remaining 57.992 gives exactly 5,799.20 for 100 members. Adding 10% of 63.992 would fall short because the expense is charged on the entire premium, including the amount collected to cover the expense itself.

Keep the unrounded premium for the later comparison with experience. A quote issued in whole cents would need a rounding convention. There is also a more important decision before offering terms. If admissions exceed expectations, the insurer can lose money even when the calculation is correct. We have allowed no separate amount for bearing that risk, remunerating the providers of capital, or earning a profit. We have also ignored tax and the timing of investment income. This is a break-even calculation under stated assumptions.

Under the quoted membership and uniform monthly assumptions, our expected benefits for the first three months of 2026 are 3 × 5,799.20 = 17,397.60. Save that figure with the assumptions and the date of the quote. When we examine the first quarter's records, we will need to know what we expected before seeing them.

**Try a different renewal.** The employer now expects the original 75 members in A and 25 in B each month. Keep both fee increases, the increase in visit use, and both expense terms. Which parts of the calculation should you repeat?

Start with volumes. At the historical mix the monthly average was 25 visits and 1.75 admissions. Increasing only visit use gives 27.5 visits. At the revised benefits the visits cost 1,870 and the admissions cost 2,947, giving 4,817 in all. The alternative premium is $\frac{48.17 + 6}{0.90} = 60.188888\ldots$ per member-month. The historical mix removes more than the 912 shown in the earlier table because we are now comparing the groups at the new frequencies and fees. Keep this alternative separate from the original quote when judging the first quarter.

**What if a new employer has no claims history?** A **rating manual** sets out rates and the rules for choosing and adjusting them. Suppose the insurer's illustrative 2026 manual gives a single premium for each of the two membership mixes above. Check the effective date, benefit terms, provider network and expected membership against the manual. For 60 members in A and 40 in B on the quoted terms, select the entry of 71.102222... per member-month. For 75 in A and 25 in B, select 60.188888... instead.

Here we have stipulated that the manual entries equal the two premiums already calculated. They include the fee changes, higher visit use and expenses, so applying those adjustments again would double count them. If the employer requests the lower visit excess, neither entry applies as written. Check the manual for a corresponding adjustment or price the revised cover separately. A manual rate gives a starting point for the quote, not independent evidence that this employer will match the assumed use.

### How Much Weight Should a Small Group Carry?

The calculations so far have treated each group's observed frequency as a useful starting point for the future. A small number of events can make that choice fragile. Consider a separate, smaller group with four covered visits in 20 **member-years**, where one member-year is the equivalent of one person covered for a year. Use years for both groups in this comparison. Keep these records separate from the monthly renewal example.

The observed frequency is 4 / 20 = 0.20 visits per member-year. Suppose we also have a larger group with the same cover, a similar membership, and experience over the same period. Its 150 visits over 1,000 member-years give 0.15 visits per member-year. One extra visit would alter the small group's estimate much more than the larger group's. Yet the small group's experience concerns the very people we want to price.

A **credibility weight** specifies how much influence to give the group's own experience when combining it with a suitable reference. For illustration, give the small group 25% of the weight and the reference 75%. This gives 0.25 × 0.20 + 0.75 × 0.15 = 0.1625 visits per member-year. At zero weight we would use the reference alone. At full weight we would return to 0.20. The chosen weight illustrates how the calculation works. We have no evidence here that 25% gives the best prediction.

Now discover that the reference count includes telephone consultations that the smaller group's policy excludes. The larger file gives us more observations of a different quantity. Recover comparable visit counts, check the exposure period and membership again, and only then reconsider the weight. If the records cannot distinguish telephone consultations, set that reference aside. The US Actuarial Standards Board's [*Credibility Procedures*, section 3.3](https://www.actuarialstandardsboard.org/wp-content/uploads/2014/02/asop025_174.pdf) discusses the choice of relevant experience and the limits of adjustment.

### When the Provider Receives a Fixed Payment

The renewal calculation assumes the clinic earns a fee for every visit. Imagine that an enrolled member needs an extra consultation. Under our **fee-for-service** agreement the insurer owes another 68 for that consultation. The clinic receives additional revenue and must supply the staff time to earn it.

Consider a separate agreement under which the insurer pays the clinic a fixed amount in advance per enrolled member per month for all covered clinic consultations. Assume there is no further payment from either insurer or patient for an extra covered visit and that hospital care remains outside this agreement. This arrangement is called **capitation**. The [US Centers for Medicare & Medicaid Services' explanation of capitation](https://www.cms.gov/priorities/innovation/key-concepts/capitation-and-pre-payment) describes how the payment depends on the patient, the period, and the agreed services.

For the same extra consultation, the clinic now supplies more staff time for unchanged revenue. The insurer would budget for clinic payments using member-months and the agreed monthly amount. It would still need visit data to assess whether the clinic can serve the population, whether access has changed, and what price the clinic might seek next time. The contract changes who bears the immediate cost of extra use. It cannot tell us whether the clinic will change how it treats patients. Investigating that would require evidence about patient needs, waiting times, and outcomes.

Keep the original fee-for-service agreement for the first-quarter review. The next question is how much of the care already provided will be visible when we open the claims records at the end of March.

### Reproducing the Renewal

Each standalone script starts from the same labelled 2024 group totals, so you can run it without executing the earlier example. It calculates service rates, projects the changed membership and benefits, and prints the successive steps in the price bridge. The 2024 data have full years of cover, so dividing each group's member-months by 12 recovers its original monthly membership. The credibility comparison is a separate, deliberately small example in member-years.

**Python:**

```{.python #medical-renewal-python}
import math

import numpy as np
import pandas as pd

# Completed 2024 records. Exposure includes members who made no claims.
history = pd.DataFrame(
    [("A", 900, 180, 9), ("B", 300, 120, 12)],
    columns=["group", "member_months", "visit", "admission"],
)
print("Covered months and service counts in 2024")
print(history.to_string(index=False))

# Only visit frequency changes within each group. The use and fee changes
# apply once over the entire interval from 2024 to the 2026 renewal.
terms = pd.DataFrame(
    [("visit", 100, 20, 1.10), ("admission", 2100, 100, 1.00)],
    columns=["service", "allowed", "excess", "use_factor"],
)

# Reapply the fixed excess to each fee. Increasing the old benefit by
# 5% would also increase the excess and understate the new benefit.
terms["new_allowed"] = terms.allowed * 1.05
terms["old_benefit"] = 0.80 * (terms.allowed - terms.excess).clip(lower=0)
terms["new_benefit"] = 0.80 * (terms.new_allowed - terms.excess).clip(lower=0)

print("Fee, fixed excess and insurer benefit per service")
print(terms.to_string(index=False))

# A group supplies the same exposure denominator for both services.
# Summing these repeated member-months would count each person twice.
rates = history.melt(
    id_vars=["group", "member_months"],
    value_vars=["visit", "admission"],
    var_name="service",
    value_name="count",
).merge(terms, on="service", validate="many_to_one")

# Frequency is services per member-month. Multiplying by the benefit
# gives the historical cost in currency units per member-month.
rates["frequency"] = rates["count"] / rates.member_months
rates["cost_rate"] = rates.frequency * rates.old_benefit
rates["new_frequency"] = rates.frequency * rates.use_factor

print("Service frequency and historical benefit cost per member-month")
print(rates[["group", "service", "frequency", "cost_rate", "new_frequency"]])


def project(membership, service_rates=rates):
    if membership.group.isna().any() or not membership.group.is_unique:
        raise ValueError("Check group labels")

    counts = membership.get("members")
    if not isinstance(counts, pd.Series) or counts.dtype.kind not in "iuf":
        raise ValueError("Supply numeric membership counts")
    if counts.isna().any() or not np.isfinite(counts).all() or counts.lt(0).any():
        raise ValueError("Membership counts must be finite and non-negative")
    if not counts.gt(0).any():
        raise ValueError("At least one group must have members")

    # Each enrolled group needs a rate for every service, even at zero use.
    required = membership.merge(terms[["service"]], how="cross")
    rows = required.merge(
        service_rates, on=["group", "service"], how="left", validate="one_to_one"
    )
    required_rates = ["frequency", "new_frequency", "old_benefit", "new_benefit"]
    if rows[required_rates].isna().any().any():
        raise ValueError("Missing service rates for a renewal group")

    # One renewal month gives one member-month per person. Apply each
    # group's own historical frequency and benefit to the new membership.
    rows["mix_count"] = rows.members * rows.frequency
    rows["mix_cost"] = rows.mix_count * rows.old_benefit

    # First vary use at old prices, then reprice all projected services.
    # This order assigns the higher fee on extra visits to the fee step.
    rows["new_count"] = rows.members * rows.new_frequency
    rows["use_cost"] = rows.new_count * rows.old_benefit
    rows["new_cost"] = rows.new_count * rows.new_benefit
    return rows


# Edit renewal for a different quote. Keep the 60/40 trial independent.
trial_members = pd.DataFrame({"group": ["A", "B"], "members": [60, 40]})
renewal = trial_members.copy()

# Twelve months of cover per member recover the original group sizes.
original = history[["group"]].assign(members=history.member_months / 12)
base = project(renewal)
alternative = project(original)

print("Renewal month by group and service")
print(base[["group", "service", "mix_count", "mix_cost", "new_count", "new_cost"]])

# Compare the two memberships at identical renewal rates.
for label, rows in [("Renewal", base), ("Original mix at new fees and use", alternative)]:
    print(f"{label}: monthly service counts and insurer costs")
    print(rows.groupby("service")[["new_count", "new_cost"]].sum())

# Successive differences isolate the cost of each change. If the total
# membership changes too, the first step includes the effect of size.
steps = pd.Series({
    "2024 monthly average": (rates["count"] * rates.old_benefit).sum() / 12,
    "Change mix": base.mix_cost.sum(),
    "Change visit use": base.use_cost.sum(),
    "Change allowed fees": base.new_cost.sum(),
})
bridge = pd.DataFrame({"cost": steps, "increase": steps.diff()})

print("Monthly insurer cost and change from the preceding step")
print(bridge.to_string(na_rep="-"))

# Of every unit of premium, only 0.90 remains for claims and administration.
fixed = 6            # Currency units per member-month.
proportional = 0.10  # Share of premium income.


def quote(rows, membership):
    # Count members once, across groups, before adding fixed expense.
    claims = rows.new_cost.sum()
    per_member = claims / membership.members.sum()
    premium = (per_member + fixed) / (1 - proportional)
    return {"monthly_claims": claims, "per_member": per_member, "premium": premium}


quotes = pd.DataFrame({
    "renewal": quote(base, renewal),
    "original_mix": quote(alternative, original),
}).T
quarter = 3 * quotes.loc["renewal", "monthly_claims"]

print("Monthly claims, claims per member and premium per member")
print(quotes.to_string(float_format=lambda x: f"{x:,.6f}"))
print(f"Expected first-quarter benefits at renewal: {quarter:,.2f}")


# Separate example in member-years. Both groups must count comparable visits.
# Keep the initial rates for comparison when we add one visit to each group.
experience = pd.DataFrame.from_dict(
    {"own": (4, 20), "reference": (150, 1000)},
    orient="index",
    columns=["visits", "member_years"],
)
experience["before"] = experience.visits / experience.member_years


def blend(weight, comparable=True):
    if not comparable or not 0 <= weight <= 1:
        raise ValueError("Check visit definitions and the credibility weight")
    own_rate = experience.at["own", "before"]
    reference_rate = experience.at["reference", "before"]
    return weight * own_rate + (1 - weight) * reference_rate


for weight in [0, 0.25, 1]:
    print(f"Own weight {weight:.0%}: {blend(weight):.4f} visits per member-year")

# In the fixed trial, lower the visit excess to 10 before changing use.
trial = project(trial_members)
new_fee = terms.set_index("service").loc["visit", "new_allowed"]
generous_benefit = 0.80 * max(new_fee - 10, 0)
trial_visits = trial.loc[trial.service == "visit"].set_index("group")
same_use = trial_visits.new_count * generous_benefit

# Hold the new benefit fixed to isolate the cost of one extra visit in A.
extra_visit = trial_visits.new_count.copy()
extra_visit.loc["A"] += 1
higher_use = extra_visit * generous_benefit

design_change = (same_use - trial_visits.new_cost).sum()
use_change = (higher_use - same_use).sum()

print("Separate visit illustration: 60 members in A and 40 in B")
print(f"Benefit per visit with excess 10: {generous_benefit:.2f}")
print(f"Additional monthly cost at unchanged use: {design_change:.2f}")
print(f"Further cost for one extra visit in A: {use_change:.2f}")
print(f"Combined increase: {design_change + use_change:.2f}")
```

**R:**

```{.r #medical-renewal-r}
library(dplyr)
library(tidyr)
library(tibble)

# Completed 2024 records. Exposure includes members who made no claims.
history <- tribble(
  ~group, ~member_months, ~visit, ~admission,
  "A",               900,    180,          9,
  "B",               300,    120,         12
)
cat("Covered months and service counts in 2024\n")
print(history)

# Within each group, visit frequency rises 10%; admission frequency stays fixed.
# Both allowed fees rise 5%. The insurer pays 80% after the fixed excess.
terms <- tribble(
  ~service,    ~allowed, ~excess, ~use_factor,
  "visit",          100,      20,        1.10,
  "admission",     2100,     100,        1.00
) |>
  mutate(
    new_allowed = allowed * 1.05,
    old_benefit = 0.80 * pmax(allowed - excess, 0),
    new_benefit = 0.80 * pmax(new_allowed - excess, 0)
  )
cat("Fee, fixed excess and insurer benefit per service\n")
print(terms, width = Inf)

# Each group's service counts share the full exposure denominator.
# Frequency is services per member-month. Cost rate is currency per member-month.
rates <- history |>
  pivot_longer(c(visit, admission), names_to = "service", values_to = "count") |>
  left_join(terms, by = "service", relationship = "many-to-one") |>
  mutate(
    frequency = count / member_months,
    cost_rate = frequency * old_benefit,
    new_frequency = frequency * use_factor
  )
cat("Historical and projected services and historical cost per member-month\n")
rates |>
  select(group, service, frequency, cost_rate, new_frequency) |>
  print(width = Inf)

# With a full year of cover, dividing by 12 recovers the original membership.
original <- history |> transmute(group, members = member_months / 12)

# Keep the 60 A and 40 B members fixed for the later benefit illustration.
# To test another quote, change only the assignment to renewal below.
trial_members <- tribble(
  ~group, ~members,
  "A",          60,
  "B",          40
)

renewal <- trial_members

project <- function(membership, service_rates = rates) {
  stopifnot(!anyNA(membership$group), !anyDuplicated(membership$group))
  counts <- membership[["members"]]
  if (!is.numeric(counts) || !all(is.finite(counts)) || any(counts < 0)) {
    stop("Membership counts must be finite and non-negative")
  }
  if (!any(counts > 0)) stop("At least one group must have members")

  # Each enrolled group needs a rate for every service, even at zero use.
  rows <- membership |>
    cross_join(select(terms, service)) |>
    left_join(service_rates, by = c("group", "service"), relationship = "one-to-one")
  stopifnot(!anyNA(select(rows, frequency, new_frequency, old_benefit, new_benefit)))

  # One month of cover per member. Change mix first, then use, then fees.
  # The final step prices all projected services at the revised benefit.
  rows |>
    transmute(
      group, service,
      mix_count = members * frequency,
      mix_cost = mix_count * old_benefit,
      new_count = members * new_frequency,
      use_cost = new_count * old_benefit,
      new_cost = new_count * new_benefit
    )
}

base <- project(renewal)
alternative <- project(original)
cat("Renewal month by group and service, costs in currency units\n")
base |> as.data.frame() |> print(row.names = FALSE)

# Compare the two memberships at identical projected use and benefits.
by_service <- base |>
  summarise(count = sum(new_count), cost = sum(new_cost), .by = service)
alt_service <- alternative |>
  summarise(count = sum(new_count), cost = sum(new_cost), .by = service)
cat("Renewal totals by service\n")
by_service |> as.data.frame() |> print(row.names = FALSE)
cat("Original mix at new fees and use, monthly totals by service\n")
alt_service |> as.data.frame() |> print(row.names = FALSE)

# Each step retains the previous changes. The mix step also includes a size
# effect if the revised total membership differs from the original 100.
# Applying fees last puts the fee increase on extra visits in the fee step.
steps <- tribble(
  ~step,                  ~cost,
  "2024 monthly average", sum(rates$count * rates$old_benefit) / 12,
  "Change mix",           sum(base$mix_cost),
  "Change visit use",     sum(base$use_cost),
  "Change fees",          sum(base$new_cost)
) |>
  mutate(increase = cost - lag(cost))
cat("Monthly insurer cost and change from the preceding step\n")
steps |>
  mutate(increase = if_else(is.na(increase), "-", sprintf("%.2f", increase))) |>
  as.data.frame() |>
  print(row.names = FALSE)

# Fixed expense is 6 per member-month. After spending 10% of premium,
# the remaining 90% must cover claims and fixed expense with no margin.
fixed <- 6
proportional <- 0.10

quote_month <- function(rows, membership) {
  rows |>
    summarise(
      monthly_claims = sum(new_cost),
      per_member = monthly_claims / sum(membership$members),
      premium = (per_member + fixed) / (1 - proportional)
    )
}

quotes <- bind_rows(
  renewal = quote_month(base, renewal),
  original_mix = quote_month(alternative, original),
  .id = "scenario"
)

# The first-quarter forecast assumes the same membership in all three months.
quarter <- 3 * sum(base$new_cost)
cat("Monthly claims, claims per member and premium per member\n")
quotes |> as.data.frame() |> print(digits = 8, row.names = FALSE)
cat(sprintf("Expected first-quarter benefits at renewal: %.2f\n", quarter))

# In this separate example the two populations must count the same kind
# of visit. Use member-years for both and vary the weight on own experience.
own_rate <- 4 / 20
reference_rate <- 150 / 1000

blend <- function(weight, comparable = TRUE) {
  stopifnot(comparable, all(weight >= 0 & weight <= 1))
  weight * own_rate + (1 - weight) * reference_rate
}

sensitivity <- tibble(
  own_weight = c(0, 0.25, 1),
  visits_per_member_year = blend(own_weight)
)
cat("Sensitivity of visit frequency to the weight on own experience\n")
sensitivity |> as.data.frame() |> print(row.names = FALSE)

# Isolate the effect of a lower excess at unchanged use. Then assume one
# extra visit in A to test the cost of a possible change in behaviour.
# This is a sensitivity, not evidence that the lower excess causes extra use.
trial_rows <- project(trial_members)
new_fee <- terms |> filter(service == "visit") |> pull(new_allowed)
generous_benefit <- 0.80 * max(new_fee - 10, 0)
trial <- trial_rows |>
  filter(service == "visit") |>
  mutate(
    same_use = new_count * generous_benefit,
    extra_visit = new_count + if_else(group == "A", 1, 0),
    higher_use = extra_visit * generous_benefit
  )

design_change <- sum(trial$same_use - trial$new_cost)
use_change <- sum(trial$higher_use - trial$same_use)
cat("Separate visit illustration: 60 members in A and 40 in B\n")
cat(sprintf("Benefit per visit with excess 10: %.2f\n", generous_benefit))
cat(sprintf("Additional monthly cost at unchanged use: %.2f\n", design_change))
cat(sprintf("Further cost for one extra visit in A: %.2f\n", use_change))
cat(sprintf("Combined increase: %.2f\n", design_change + use_change))
```

The full scripts also check the bridge using a separate rescaling of the original counts and reverse the quoted premium to confirm that claims and expenses are funded. Try the alternative membership and compare the labelled results. To explore a different fee assumption, change a copy of the displayed listing; the standalone scripts keep fixed benchmarks for the original case. The projection starts from the requested membership and refuses a group without both service rates; it also rejects duplicate groups and invalid counts. Removing a known group is different from including an unknown one. Neither the checks nor the two language versions establish that the stipulated trend or the reference group is appropriate for a real portfolio.

## From Claims to Liabilities and Decisions

On 31 March 2026 the insurer has paid 14,390.80 towards care provided in the first quarter. We expected that care to cost 17,397.60. A manager asks whether there is room to cut the premium. Before answering, we need to establish how much the insurer still owes for those three months. Some of the evidence is already in the claims file. Some of it will arrive after the manager needs an answer.

### Incurred, Reported, and Paid

Consider a hospital admission in March. Under our contract the insurer incurs the cost when the member receives the covered care. The hospital can send its bill later, and the insurer can pay in instalments. All those payments belong to March when we measure the cost of March care. Each belongs to its own payment month when we prepare the cash budget.

Set **31 March 2026** as the **valuation date**, the date at which we want to measure the outstanding obligation. For this exercise we also stop collecting information at the close of that day. Save a copy of the records then available. A report received in April must stay outside that copy even if it gives a March service date. This reconstructs what the analyst knew on 31 March; it does not decide whether later evidence requires an adjustment to financial statements before authorisation. [International Accounting Standard (IAS) 10](https://www.ifrs.org/content/dam/ifrs/publications/html-standards/english/2026/issued/ias10.html) distinguishes relevant adjusting and non-adjusting events. A payment scheduled for April is still unpaid. If you rebuild the file later, check when each record first became available as well as the dates it describes.

Select services from January to March that the insurer has heard about by the cut-off. As in the historical example, assume it approves the full contractual benefit on receipt and never revises that amount. Total the payments available by the cut-off for each service before joining them to its report. Keep a reported service even if it has no payments. Group the results by the month of care.

| Service month | Reported benefit | Paid to 31 March | Known unpaid |
|---|---:|---:|---:|
| January | 5,408.00 | 5,408.00 | 0.00 |
| February | 5,544.00 | 5,266.80 | 277.20 |
| March | 4,116.00 | 3,716.00 | 400.00 |
| Quarter | 15,068.00 | 14,390.80 | 677.20 |

January's reports cover 12 visits from group A, 18 from group B, and one admission from each. February has 14 visits from A, 18 from B, and two admissions from B. Each visit attracts the same benefit in both groups, as does each admission. Keeping the groups separate will let us check later whether use has changed within a group or the mix of members has changed.

You can reconstruct the March row from individual services. The insurer has received reports of five visits from A and six from B at 68 each, plus one admission from each group at 1,684 each. It has settled all eleven visits and one admission in full. It has paid 1,284 towards the other admission. The remaining 400 is the unpaid part of a bill that the insurer already knows about.

Suppose another hospital has yet to submit its March bills. You cannot measure those benefits by subtracting payments from the reported total. Neither column includes the missing bills. We call the cost of covered care already received but still to be reported **incurred but not reported** claims. We use that term here only for unseen claims. In a system where reported amounts can change, we would also need to estimate revisions to known claims.

The **ultimate cost** of the quarter is the total benefit the insurer will owe for all the quarter's covered care once every claim is settled. At 31 March we know two parts of that total, the 14,390.80 paid and the 677.20 still due on reported claims. Estimating the third part lets us estimate the **unpaid claims liability** for the quarter. Our calculation includes benefits only, before reinsurance, with no allowance for interest or claims handling costs. A financial reporting calculation needs its own measurement rules.

### A Frozen Development Triangle

How much of a month's eventual cost has usually been paid by the time we see it? January has had two more months for bills to arrive and payments to clear than March has. To compare like with like, count months from the month of care. Call the end of that month **age zero**, the end of the next month **age one**, and so on. The way the recorded amounts change with age is called **claims development**.

Start with January 2024, a month we have already seen through to settlement. Its 25 visits at 64 and two admissions at 1,600 cost 4,800. The insurer paid 80% in January, another 15% in February, and the last 5% in March. Follow the cumulative column down the table to see how much had been paid by each date.

| Date | Age in months | Paid that month | Paid to date | Share of final cost |
|---|---:|---:|---:|---:|
| 31 January 2024 | 0 | 3,840 | 3,840 | 80% |
| 29 February 2024 | 1 | 720 | 4,560 | 95% |
| 31 March 2024 | 2 | 240 | 4,800 | 100% |

Divide cumulative payments at each age by the final cost to obtain the **paid completion fraction**. We can calculate it in hindsight for 2024 because we have the payments through February 2025, when even December's claims had settled. Every historical month follows the same instalment rule by construction. The twelve months give us no evidence about how much that rule would vary in practice.

Now return to the frozen 2026 records. January and February payments in this example follow the historical instalment schedule so far. For March we have the individual payments described above. Put each service month on its own row and enter cumulative payments at each age we can observe. The progressively shorter rows give this table its name, a **development triangle**.

| Month of care | Age zero | Age one | Age two |
|---|---:|---:|---:|
| January 2026 | 4,326.40 | 5,137.60 | 5,408.00 |
| February 2026 | 4,435.20 | 5,266.80 | |
| March 2026 | 3,716.00 | | |

Read across January. The 5,137.60 at the end of February already includes the 4,326.40 paid in January. Adding the two cells would count the first instalment twice. To recover the quarter's payments at 31 March, take the last observed cell from each row. The three amounts add to 14,390.80. Leave the other cells blank. A zero in February's age-two cell would say we had observed the end of April and found that nothing at all had been paid for February care.

For our first estimate, assume the historical fractions still apply to the total cost of each service month. If 3,716 represents 80% of March's eventual cost, the whole amount is 3,716 divided by 0.80, or 4,645. Multiplying 4,645 by 0.80 gives us back the observed cash. The remaining 20% is a share of the whole amount, so adding 20% of the cash would give too little.

Apply the same reasoning at each month's latest observed age. Subtract paid cash from each estimated ultimate to obtain the full unpaid amount. Then subtract the known unpaid benefits to see what the estimate allows for unseen claims.

| Month | Assumed paid share | Estimated ultimate | Estimated unpaid | Estimate for unseen claims |
|---|---:|---:|---:|---:|
| January | 100% | 5,408.00 | 0.00 | 0.00 |
| February | 95% | 5,544.00 | 277.20 | 0.00 |
| March | 80% | 4,645.00 | 929.00 | 529.00 |
| Quarter | | 15,597.00 | 1,206.20 | 529.00 |

Check the last row in two ways. The estimated ultimate of 15,597 less cash of 14,390.80 leaves 1,206.20. The same amount consists of 677.20 known to be outstanding and an estimated 529 on unseen claims. If you add the 677.20 again to 1,206.20, you provide twice for the same bills.

The zero estimate for unseen February claims follows from the chosen fraction. The records alone cannot prove that every February claim has arrived. A useful check is to compare each estimated ultimate with the benefits already approved. If the estimate falls below that minimum under our fixed approvals, investigate the dates, payments, and assumed fraction before using it. If the assumed fraction is zero, division cannot tell us the ultimate at all.

### A Delay That Changes the Decision

The historical file has an unusual feature. Every service was reported in its own month. The old payment fractions therefore reflect the pace of settlement once the insurer knew about the bills. This March some reported services have already been paid in full. Meanwhile a delay in submissions could leave entire bills out of view. A single fraction applied to cash mixes both effects.

Suppose the claims team warns of a possible backlog. Test the consequences if the cash paid by 31 March represents only **55%** of March's eventual benefit. This is a stipulated sensitivity test. We have no measurement of the backlog that would justify selecting 55% as our best estimate. Keep January and February unchanged. Dividing 3,716 by 0.55 gives about 6,756.36 for March. The insurer has approved 4,116 of that amount, leaving an estimated 2,640.36 on unseen claims.

Compare both quarter estimates with the same 17,397.60 forecast saved at renewal. Divide estimated ultimate benefits by expected benefits to get an **actual-to-expected ratio**. At this date the numerator still contains an estimate. A ratio above 100% means the estimated cost exceeds the forecast. Keep full precision in the calculations and round only for display.

| March paid share | Quarter ultimate estimate | Quarter unpaid estimate | Actual to expected |
|---|---:|---:|---:|
| Historical 80% | 15,597.00 | 1,206.20 | 89.65% |
| Delay scenario 55% | 17,708.36 | 3,317.56 | 101.79% |

The same observed cash supports an estimate below forecast under one assumption and above forecast under the other. Defer the proposed price cut until you have investigated the delay. Ask the claims team to compare the dates of treatment, submission, and receipt for the main providers. Check whether a provider file is missing, whether a batch was received but left unprocessed, and whether approved transfers appear in the bank records. A queue of unpaid approved bills calls for a different correction from a missing file of admissions.

If the latest payment pattern is unreliable, use the expected cost per member-month with checked enrolment as a second way to judge the size of the estimate. First establish whether cover, membership, and seasonal use still resemble the forecast. That check can miss a genuine change in treatment costs. The US Actuarial Standards Board discusses the choice between development and projection methods, including the use of projections for immature experience, in [*Incurred Health and Disability Claims*, sections 3.4.1–3.4.2](https://www.actuarialstandardsboard.org/asops/incurred-health-and-disability-claims_186/). The fractions in our example are specific to the synthetic records.

Record both estimates, their assumptions, the forecast, and the questions for the claims team before opening the later file. The two results show the effect of one changed assumption. They do not set upper and lower bounds on what the insurer can owe.

### Reconstructing the Frozen Estimate

These stages build the known reports and dated payments, then take the 31 March snapshot and calculate both completion scenarios. They use minor currency units for booked cash. Report and payment dates also stand for the dates when the insurer first had those records; a real system may need separate arrival and correction timestamps. Run the stages in order in either language, or use the complete standalone script.

**Python:**

```{.python #medical-ledger-python}
from math import isclose

import numpy as np
import pandas as pd


# The insurer approves one benefit per service on receipt of the report.
# Keep both approved amounts and cash in whole cents until aggregation.
benefit_cents = {"visit": 68 * 100, "admission": 1684 * 100}


def service_lines(batch, treated, reported, visits_a, visits_b, admits_a, admits_b):
    counts = [
        ("A", "visit", visits_a),
        ("B", "visit", visits_b),
        ("A", "admission", admits_a),
        ("B", "admission", admits_b),
    ]
    rows = [
        (f"{batch}-{group}-{service}-{i}", group, service)
        for group, service, count in counts
        for i in range(1, count + 1)
    ]
    lines = pd.DataFrame(rows, columns=["line_id", "group", "service"])
    lines["service_date"] = pd.Timestamp(treated)
    lines["reported"] = pd.Timestamp(reported)
    lines["month"] = lines.service_date.dt.to_period("M")
    lines["benefit"] = lines.service.map(benefit_cents)
    return lines


# No payment date appears twice for one line in this example.
def transfer(lines, date, cents):
    cash = lines[["line_id"]].copy()
    cash["payment_id"] = cash.line_id + ":" + date
    cash["paid_on"] = pd.Timestamp(date)
    cash["cents"] = cents
    return cash


jan = service_lines(
    "J", treated="2026-01-15", reported="2026-01-31",
    visits_a=12, visits_b=18, admits_a=1, admits_b=1,
)
feb = service_lines(
    "F", treated="2026-02-15", reported="2026-02-28",
    visits_a=14, visits_b=18, admits_a=0, admits_b=2,
)
mar = service_lines(
    "M", treated="2026-03-15", reported="2026-03-31",
    visits_a=5, visits_b=6, admits_a=1, admits_b=1,
)
reports = pd.concat([jan, feb, mar], ignore_index=True)

# The March B admission is only partly settled. Other known March lines are paid.
partial = (mar.group == "B") & (mar.service == "admission")
march_paid = mar.benefit.mask(partial, 1284 * 100)

# The 80%, 15% and 5% instalments each give whole cents for these benefits.
# Stop at 31 March, even for February lines with a final instalment due.
payments = pd.concat([
    transfer(jan, "2026-01-31", jan.benefit * 80 // 100),
    transfer(jan, "2026-02-28", jan.benefit * 15 // 100),
    transfer(jan, "2026-03-31", jan.benefit * 5 // 100),
    transfer(feb, "2026-02-28", feb.benefit * 80 // 100),
    transfer(feb, "2026-03-31", feb.benefit * 15 // 100),
    transfer(mar, "2026-03-31", march_paid),
], ignore_index=True)
```

**R:**

```{.r #medical-ledger-r}
library(dplyr)
library(tidyr)
library(tibble)

# Each service has one report, approved on receipt. Keep benefits and
# payments in cents until the monthly totals are ready for display.
service_lines <- function(batch, treated, reported_on, visits_a, visits_b,
                          admits_a, admits_b) {
  # Each count expands to individual lines, with IDs unique across batches.
  tribble(
    ~group, ~service,    ~count,
    "A",    "visit",     visits_a,
    "B",    "visit",     visits_b,
    "A",    "admission", admits_a,
    "B",    "admission", admits_b
  ) |>
    uncount(count, .id = "number") |>
    transmute(
      line_id = paste(batch, group, service, number, sep = "-"),
      group, service,
      service_date = as.Date(treated),
      reported = as.Date(reported_on),
      month = format(service_date, "%Y-%m"),
      # The renewal pays 68 per visit and 1,684 per admission.
      benefit = if_else(service == "visit", 6800, 168400)
    )
}

# At most one payment per line per day, so the line and date identify
# an instalment. Supply a cent amount for each line or one common amount.
transfer <- function(lines, date, amount) {
  tibble(
    line_id = lines$line_id,
    payment_id = paste(line_id, date, sep = ":"),
    paid_on = as.Date(date),
    cents = amount
  )
}

# Only services reported by 31 March enter this ledger. Each batch shares
# a treatment date and a report date.
jan <- service_lines(
  "J", treated = "2026-01-15", reported_on = "2026-01-31",
  visits_a = 12, visits_b = 18, admits_a = 1, admits_b = 1
)
feb <- service_lines(
  "F", treated = "2026-02-15", reported_on = "2026-02-28",
  visits_a = 14, visits_b = 18, admits_a = 0, admits_b = 2
)
mar <- service_lines(
  "M", treated = "2026-03-15", reported_on = "2026-03-31",
  visits_a = 5, visits_b = 6, admits_a = 1, admits_b = 1
)
reports <- bind_rows(jan, feb, mar)

# The March B admission has only 1,284 of 1,684 paid.
# All other March reports are settled in full.
partial <- mar |> filter(group == "B", service == "admission")
settled <- mar |> anti_join(partial, by = "line_id")

# January has all three instalments. February has only the first two.
payments <- bind_rows(
  transfer(jan, "2026-01-31", jan$benefit * 80 / 100),
  transfer(jan, "2026-02-28", jan$benefit * 15 / 100),
  transfer(jan, "2026-03-31", jan$benefit * 5 / 100),
  transfer(feb, "2026-02-28", feb$benefit * 80 / 100),
  transfer(feb, "2026-03-31", feb$benefit * 15 / 100),
  transfer(settled, "2026-03-31", settled$benefit),
  transfer(partial, "2026-03-31", 128400)
)
```

The snapshot stage totals payments by service before joining them to reports, and retains reports with no payment. Blank triangle cells are unobserved, not zero. The separate closure stage appears after we discuss the information learned in May.

**Python:**

```{.python #medical-runoff-python}
period_start = pd.Timestamp("2026-01-01")
period_end = pd.Timestamp("2026-03-31")


def quarter_services(reports):
    # Derive the month from the service date, even if a stored label is stale.
    selected = reports.loc[reports.service_date.between(period_start, period_end)]
    return selected.assign(month=selected.service_date.dt.to_period("M"))


def check_cents(values):
    if not isinstance(values, pd.Series) or values.dtype.kind not in "iuf":
        raise ValueError("Supply numeric amounts in cents")
    if values.isna().any() or not np.isfinite(values).all():
        raise ValueError("Missing or non-finite amount")
    if values.lt(0).any() or not values.mod(1).eq(0).all():
        raise ValueError("Use non-negative whole cents")


def snapshot(reports, payments, cutoff):
    if not isinstance(cutoff, pd.Timestamp) or cutoff < period_start:
        raise ValueError("Expected a cut-off date on or after the start of the quarter")
    if reports.reported.isna().any() or payments.paid_on.isna().any():
        raise ValueError("Missing report or payment date")

    # Freeze the evidence before checking the records. In this example each
    # report and payment first becomes available on its transaction date.
    known = reports.loc[reports.reported <= cutoff]
    visible = payments.loc[payments.paid_on <= cutoff]
    if known.service_date.isna().any():
        raise ValueError("Missing service date on a visible report")

    # Do not let two absent identifiers match, or omit an unknown benefit.
    for ids in [known.get("line_id"), visible.get("line_id"), visible.get("payment_id")]:
        if ids is None or ids.isna().any() or ids.astype("string").str.strip().eq("").any():
            raise ValueError("Missing or blank service or payment ID")
    check_cents(known.get("benefit"))
    check_cents(visible.get("cents"))
    if not known.line_id.is_unique or not visible.payment_id.is_unique:
        raise ValueError("Duplicate service or payment")
    if not visible.line_id.isin(known.line_id).all():
        raise ValueError("Payment without a visible report")

    # Each visible payment must follow or coincide with its own report.
    if (known.service_date > known.reported).any():
        raise ValueError("Report before service")
    report_dates = known.set_index("line_id").reported
    if (visible.paid_on < visible.line_id.map(report_dates)).any():
        raise ValueError("Payment before report")

    # Keep the service period fixed even when the cut-off moves to May.
    known = quarter_services(known)
    visible = visible.loc[visible.line_id.isin(known.line_id)]

    # Sum instalments before joining, keeping reports with no payment yet.
    paid = visible.groupby("line_id").cents.sum().rename("paid")
    lines = known.join(paid, on="line_id", validate="one_to_one")
    lines["paid"] = lines.paid.fillna(0).astype("int64")
    if (lines.paid > lines.benefit).any():
        raise ValueError("Cash exceeds approved benefit")

    # Present the monthly balances in currency units.
    totals = lines.groupby("month")[["benefit", "paid"]].sum() / 100
    totals["known_unpaid"] = totals.benefit - totals.paid
    return totals


# Each diagonal contains only payments visible at that month end.
cutoff = pd.Timestamp("2026-03-31")
frozen = snapshot(reports, payments, cutoff)

# Age zero is the service month. Leave future ages blank, even for paid lines.
diagonals = []
for date in pd.date_range("2026-01-31", cutoff, freq="ME"):
    row = snapshot(reports, payments, date).reset_index()
    row["age"] = date.to_period("M").ordinal - row.month.astype(int)
    diagonals.append(row)

triangle = pd.concat(diagonals).pivot(index="month", columns="age", values="paid")
print("Cumulative cash by service month and age, in currency units")
print(triangle.to_string(na_rep=""))
print("Reports and cash at 31 March")
print(frozen.to_string())

# The instalments belong to the closed 2024 experience, not a fit to 2026.
visit_cost_2024 = 25 * 64
admission_cost_2024 = 2 * 1600
january_cost = visit_cost_2024 + admission_cost_2024
history = pd.DataFrame({"age": [0, 1, 2], "instalment": [80, 15, 5]})
history["cash"] = january_cost * history.instalment / 100
history["paid_to_date"] = history.cash.cumsum()
history["completion"] = history.paid_to_date / january_cost
print("January 2024 settlement by age, in currency units")
print(history.to_string(index=False))

# Apply the historical fraction for the age reached by each month at cut-off.
historical = history.set_index("age").completion
ages = cutoff.to_period("M").ordinal - frozen.index.astype(int)
completion = pd.Series(ages, index=frozen.index).map(historical)

# The renewal quote gives monthly volumes for the whole group.
quoted_visits = 30.8
quoted_admissions = 2.2
expected = 3 * (quoted_visits * 68 + quoted_admissions * 1684)

service_months = pd.period_range(period_start, period_end, freq="M")


def estimate(fractions):
    # A missing month could disappear when pandas totals the quarter.
    if not isinstance(fractions, pd.Series) or fractions.dtype.kind not in "iuf":
        raise ValueError("Supply numeric completion fractions indexed by service month")
    for months in [frozen.index, fractions.index]:
        if not months.sort_values().equals(service_months):
            raise ValueError("Supply one row per quarter service month")
    if fractions.isna().any() or not np.isfinite(fractions).all():
        raise ValueError("Supply complete, finite fractions")
    if not fractions.between(0, 1, inclusive="right").all():
        raise ValueError("Completion must be positive and at most one")

    # Match fractions by service month. Unpaid includes approved balances,
    # whereas unseen covers only the amount above reported benefits.
    result = frozen.assign(completion=fractions)
    result["ultimate"] = result.paid / result.completion
    result["unpaid"] = result.ultimate - result.paid
    result["unseen"] = result.ultimate - result.benefit
    if (result.unseen < -1e-8).any():
        raise ValueError("Estimate below fixed reported benefits")
    return result


# Change only March. Store both estimates before obtaining the later records.
stress = completion.copy()
stress.loc["2026-03"] = 0.55
estimates = pd.concat(
    {"historical": estimate(completion), "delay": estimate(stress)},
    names=["scenario", "month"],
)
quarter = estimates.groupby(level="scenario", sort=False)[
    ["ultimate", "paid", "known_unpaid", "unseen", "unpaid"]
].sum()
quarter["expected"] = expected
quarter["actual_to_expected_pct"] = 100 * quarter.ultimate / expected

print("Estimated benefits by month and scenario")
print(estimates.round(2).to_string())
print("First-quarter estimates at 31 March, before later reports")
print(quarter.round(2).to_string())
```

**R:**

```{.r #medical-runoff-r}
period_start <- as.Date("2026-01-01")
period_end <- as.Date("2026-03-31")

quarter_services <- function(reports) {
  # Derive the month from the service date, even if a stored label is stale.
  reports |>
    filter(between(service_date, period_start, period_end)) |>
    mutate(month = format(service_date, "%Y-%m"))
}

check_cents <- function(values) {
  stopifnot(
    is.numeric(values), all(is.finite(values)),
    all(values >= 0), all(values == floor(values))
  )
}

snapshot <- function(reports, payments, cutoff) {
  stopifnot(
    inherits(cutoff, "Date"), length(cutoff) == 1, !is.na(cutoff),
    cutoff >= period_start,
    !anyNA(reports$reported), !anyNA(payments$paid_on)
  )

  # Report and cash dates are also the dates of first availability here.
  known <- reports |> filter(reported <= cutoff)
  visible <- payments |> filter(paid_on <= cutoff)

  # Missing IDs could falsely link cash to a report. Validate only the
  # records available so far, before restricting the service period.
  for (ids in list(known[["line_id"]], visible[["line_id"]], visible[["payment_id"]])) {
    if (is.null(ids) || anyNA(ids) || any(trimws(ids) == "")) {
      stop("Missing or blank service or payment ID")
    }
  }
  check_cents(known[["benefit"]])
  check_cents(visible[["cents"]])
  stopifnot(
    !anyNA(known$service_date),
    !anyDuplicated(known$line_id), !anyDuplicated(visible$payment_id),
    all(visible$line_id %in% known$line_id),
    all(known$service_date <= known$reported)
  )

  # A payment cannot precede approval on the report date.
  dated <- visible |>
    left_join(
      select(known, line_id, reported),
      by = "line_id", relationship = "many-to-one"
    )
  stopifnot(all(dated$paid_on >= dated$reported))

  # Keep the service period fixed even when the cut-off moves to May.
  known <- quarter_services(known)
  visible <- visible |> semi_join(known, by = "line_id")

  # Sum instalments before joining, keeping reports with no payment yet.
  paid <- visible |> summarise(paid = sum(cents), .by = line_id)
  lines <- known |>
    left_join(paid, by = "line_id", relationship = "one-to-one") |>
    replace_na(list(paid = 0))
  stopifnot(all(lines$paid <= lines$benefit))

  # Convert to currency units only after aggregating the booked cents.
  lines |>
    summarise(across(c(benefit, paid), ~ sum(.x) / 100), .by = month) |>
    mutate(known_unpaid = benefit - paid)
}

# Freeze the March view before looking at any later records.
cutoff <- period_end
frozen <- snapshot(reports, payments, cutoff)
cat("Reported benefits and cash at 31 March, in currency units\n")
frozen |> as.data.frame() |> print(row.names = FALSE)

# Each month-end snapshot supplies one triangle diagonal. Age counts
# month ends since the service month. At 31 March the ages are 2, 1 and 0
# for January, February and March services respectively.
dates <- seq(as.Date("2026-02-01"), by = "month", length.out = 3) - 1
service_months <- format(dates, "%Y-%m")
diagonals <- lapply(seq_along(dates), function(i) {
  snapshot(reports, payments, dates[i]) |>
    transmute(month, age = i - match(month, service_months), paid)
})

triangle <- bind_rows(diagonals) |>
  pivot_wider(names_from = age, names_prefix = "age_", values_from = paid)
# Blank cells represent future observations, so leave them unfilled.
cat("Cumulative cash by service month and age, in currency units\n")
display <- triangle |>
  mutate(across(starts_with("age_"), ~ if_else(is.na(.x), "", sprintf("%.2f", .x))))
display |> as.data.frame() |> print(row.names = FALSE)

# Use the closed January 2024 experience as the historical assumption.
# Completion is the cumulative share paid by each age, not one instalment.
january_cost <- 25 * 64 + 2 * 1600
history <- tribble(
  ~age, ~instalment,
    0L,          80,
    1L,          15,
    2L,           5
) |>
  mutate(
    cash = january_cost * instalment / 100,
    paid_to_date = cumsum(cash),
    completion = paid_to_date / january_cost
  )
cat("January 2024 settlement by age, in currency units\n")
history |> as.data.frame() |> print(row.names = FALSE)

# At 31 March, match each service month to its historical paid fraction.
historical <- history |> select(age, completion)
basis <- frozen |>
  mutate(age = length(dates) - match(month, service_months)) |>
  left_join(historical, by = "age", relationship = "many-to-one")

# Keep the renewal forecast fixed across both scenarios. Multiply each
# monthly service count by its benefit and allow for three months.
expected <- 3 * (30.8 * 68 + 2.2 * 1684)

estimate <- function(data) {
  # The quarter must contain one completion fraction for each service month.
  fractions <- data[["completion"]]
  stopifnot(
    identical(sort(data[["month"]], na.last = TRUE), service_months),
    is.numeric(fractions), all(is.finite(fractions)),
    all(fractions > 0 & fractions <= 1)
  )

  # Divide cash by its assumed share of ultimate. With reported benefits
  # fixed, the excess over those benefits represents unseen claims.
  result <- data |>
    mutate(
      ultimate = paid / completion,
      unpaid = ultimate - paid,
      unseen = ultimate - benefit
    )
  if (any(result$unseen < -1e-8)) stop("Estimate below fixed reported benefits")
  result
}

# Test slower March settlement at 55% paid. This stipulated sensitivity
# changes only the assumed share. Both estimates use the same frozen ledger.
stress <- basis |>
  mutate(completion = if_else(month == "2026-03", 0.55, completion))
estimates <- bind_rows(
  historical = estimate(basis), delay = estimate(stress), .id = "scenario"
)
quarter <- estimates |>
  summarise(
    across(c(ultimate, paid, known_unpaid, unseen, unpaid), sum),
    .by = scenario
  ) |>
  mutate(expected = expected, actual_to_expected_pct = 100 * ultimate / expected)

# Keep full precision in the calculations. Round only the display tables.
round_values <- function(data) {
  data |> mutate(across(where(is.numeric), ~ round(.x, 2)))
}
cat("Estimated benefits by month and scenario, in currency units\n")
estimates |>
  round_values() |>
  as.data.frame() |>
  print(row.names = FALSE)
cat("First-quarter estimates at 31 March, before later reports\n")
quarter |>
  round_values() |>
  as.data.frame() |>
  print(row.names = FALSE)
```

### What the Later Records Reveal

Move the cut-off to **31 May 2026**. Keep the service period fixed at January to March. We want to see what became of those claims, so exclude care received in April and May even though we now have payments from both months.

In April the insurer received reports of ten more March visits from group A, fourteen from group B, and one March admission from group B. The 24 visits cost 1,632 and the admission cost 1,684. Together they add 3,316 to the 4,116 already reported for March. The final March benefit is 7,432. Only now can we see that the 3,716 paid by 31 March covered exactly half of it.

Trace the cash separately. April includes the 277.20 already due for February and the 400 due on the partly settled March admission. It also includes all the newly reported visits and part of the newly reported admission. The following table tracks only payments still to be made at 31 March.

| Reason for payment | Paid in April | Paid in May |
|---|---:|---:|
| February balance | 277.20 | 0.00 |
| Known March balance | 400.00 | 0.00 |
| March visits reported in April | 1,632.00 | 0.00 |
| March admission reported in April | 1,312.40 | 371.60 |
| Total | 3,621.60 | 371.60 |

So the amount actually unpaid at 31 March was 3,993.20. We can now reconcile it to the 677.20 already known and 3,316 reported later. Adding the later cash to 14,390.80 gives **18,384** for the quarter, with nothing left unpaid by 31 May under our closure assumption. An independent check from the completed service records gives 97 visits at 68 and seven admissions at 1,684, the same 18,384.

The historical estimate fell short by 2,787. The delay scenario fell short by about 675.64. Both missed part of the cost of unseen claims. Save those errors against the original estimates. Replacing the March assumption with 50% in the original file would erase the evidence we need to judge the method.

**Would faster payment have removed the excess over the forecast?** Moving the settlement dates would change the cash available to observe in March. It would leave the final count of visits and admissions unchanged. We expected 30.8 visits and 2.2 admissions a month, or 92.4 visits and 6.6 admissions over the quarter. Actual use exceeded those expectations by 4.6 visits and 0.4 admissions. Fractional differences arise because we are comparing whole events with averages. At the quoted benefits those differences cost 312.80 and 673.60 respectively. They explain the 986.40 by which the quarter exceeded the forecast.

The final ratio is 105.67%. We have established that the early cash understated the eventual cost and that realised use exceeded the forecast. One quarter with seven admissions gives little evidence about a lasting change in admission rates. Check exposure and group mix against the quote, investigate why the March reports arrived in April, and repeat the comparison as further months settle. Carry the closed cost of 18,384 into the review of the quarter's underwriting result. Keep the dated payment schedule for a separate question about when the insurer needs cash.

After the 31 May review we can see which part of each March estimate fell short. Both estimates included the full balance on the bills the insurer had received. The difference comes from the allowance for bills still to arrive.

![At 31 March the insurer knew it owed 677.20 on reported claims. Both estimates understated the cost of unreported care, which later came to 3,316.](figures/medical_claims_development.png)

The table compares amounts unpaid at 31 March 2026 for first-quarter care, in currency units. The percentages refer to the assumed share of March's cost already paid.

| Basis | Reported but unpaid | Unreported | Total unpaid |
|---|---:|---:|---:|
| 31 March estimate at 80% | 677.20 | 529.00 | 1,206.20 |
| 31 March estimate at 55% | 677.20 | 2,640.36 | 3,317.56 |
| Reconstructed on 31 May | 677.20 | 3,316.00 | 3,993.20 |

The final row reconstructs a past obligation. By 31 May the insurer had paid it in full.

**Which assumption should we use next time?** Match the April reports to the provider's submission log by batch and service line. Reconcile the counts and benefits to the claims register, then match the payments to the bank records. The March shortfall tells us how much arrived late, but it does not tell us whether the delay will recur. Consider two possible findings.

- **A single missed batch.** Suppose the provider confirms a one-off transmission failure, the missing lines account for the 3,316, and subsequent batches arrive and settle on the usual timetable. Keep 80% as the provisional same-month payment assumption for unaffected months, subject to checking that the historical pattern still fits. Track any known missing batch separately until it clears.
- **A sustained delay.** Suppose the provider now submits at the end of the following month and later reconciled records confirm the change. If payment requires submission, the paid share at age zero is zero even after many months have settled. The scripts reject zero because dividing cash by zero cannot estimate the cost. For those services, multiply checked member-months by the expected cost per member-month under the current terms. At age zero the whole estimate is unpaid. At later ages, use completed months under the new schedule to estimate the paid share. Divide cash by that share only when it is positive and credible. Until then, use the exposure projection and deduct cash already paid. Neither the 55% stress nor March's eventual 50% is a measured rate for future months.

Record the decision and its effective date with the next valuation. Reassess the unpaid estimate for open months using the evidence then available. Keep both 31 March estimates and the original forecast for comparison.

### Reconstructing the Later Closure

Only after saving the March estimate do we add the April reports and later payments. This stage uses the variables established by the earlier two stages; the complete standalone script runs them in sequence. It reconstructs the March snapshot again as a check that later information has not changed what was knowable at the time.

**Python:**

```{.python #medical-closure-python}
# The separate May file contains later evidence about the same quarter.
late = service_lines(
    "L", treated="2026-03-15", reported="2026-04-30",
    visits_a=10, visits_b=14, admits_a=0, admits_b=1,
)
late_visits = late.loc[late.service == "visit"]
late_admission = late.loc[late.service == "admission"]

# Clear the remaining 400 on the known admission. The late admission has
# its own instalments of 1,312.40 in April and 371.60 in May.
march_balance = 400 * 100
april_instalment = 131_240
may_instalment = 37_160
later_cash = pd.concat([
    transfer(feb, "2026-04-30", feb.benefit * 5 // 100),
    transfer(mar.loc[partial], "2026-04-30", march_balance),
    transfer(late_visits, "2026-04-30", late_visits.benefit),
    transfer(late_admission, "2026-04-30", april_instalment),
    transfer(late_admission, "2026-05-31", may_instalment),
], ignore_index=True)

all_reports = pd.concat([reports, late], ignore_index=True)
all_cash = pd.concat([payments, later_cash], ignore_index=True)
closure = pd.Timestamp("2026-05-31")
closed = snapshot(all_reports, all_cash, closure)

# Trace subsequent cash back to the original service quarter by line ID.
quarter_reports = quarter_services(all_reports.loc[all_reports.reported <= closure])
quarter_cash = all_cash.loc[
    all_cash.line_id.isin(quarter_reports.line_id) & (all_cash.paid_on <= closure)
]
after_march = quarter_cash.loc[quarter_cash.paid_on > cutoff]
paid_later = after_march.groupby("paid_on").cents.sum() / 100

# A positive shortfall means the March estimate was too low.
actual = closed.benefit.sum()
error = (actual - quarter.ultimate).rename("shortfall")

print(f"At May closure review, unpaid at 31 March: {paid_later.sum():,.2f}. "
      f"Unseen then: {actual - frozen.benefit.sum():,.2f}.")
print("Cash paid after 31 March for first-quarter services")
print(paid_later.to_string())
print("Benefits at 31 May and earlier estimates' shortfalls")
print(closed.to_string())
print(error.round(2).to_string())
print(f"Closed claims: {actual:,.2f}. Actual to expected: {actual / expected:.2%}")

# Use the quoted member-months until actual enrolment has been verified.
forecast = pd.DataFrame(
    [
        ("A", "visit", 60, 0.20 * 1.10, 68),
        ("A", "admission", 60, 0.01, 1684),
        ("B", "visit", 40, 0.40 * 1.10, 68),
        ("B", "admission", 40, 0.04, 1684),
    ],
    columns=["group", "service", "members", "frequency", "unit_cost"],
)
# Each quoted member contributes three months at the monthly service rate.
forecast["expected"] = 3 * forecast.members * forecast.frequency


def check_unit_costs(rows):
    # A missing benefit would silently remove a cost from a pandas sum.
    costs = rows.get("unit_cost")
    if not isinstance(costs, pd.Series) or costs.dtype.kind not in "iuf":
        raise ValueError("Supply numeric unit costs")
    if costs.isna().any() or not np.isfinite(costs).all():
        raise ValueError("Supply complete, finite unit costs")


def compare_groups(reports):
    check_unit_costs(forecast)
    keys = ["group", "service"]

    # A missing or unknown pair must not disappear in a left join.
    reported = pd.MultiIndex.from_frame(reports[keys])
    quoted = pd.MultiIndex.from_frame(forecast[keys])
    if not reported.isin(quoted).all():
        raise ValueError("Reconcile group and service with the forecast")

    counts = reports.groupby(keys, observed=True).size().rename("observed")
    rows = forecast.join(counts, on=keys, validate="one_to_one")

    # Only a quoted pair with no reported service gets a count of zero.
    rows["observed"] = rows.observed.fillna(0).astype(int)
    rows["difference"] = (rows.observed - rows.expected) * rows.unit_cost
    return rows


def service_totals(comparison):
    # Start with every quoted pair, including those with no reports.
    check_unit_costs(comparison)
    services = comparison.groupby("service")
    if not services.unit_cost.nunique().eq(1).all():
        raise ValueError("Check that each service has one quoted benefit")
    return services.agg(
        observed=("observed", "sum"),
        expected=("expected", "sum"),
        unit_cost=("unit_cost", "first"),
        difference=("difference", "sum"),
    )


comparison = compare_groups(quarter_reports)
drivers = service_totals(comparison)
print("Contribution to the difference from the renewal forecast")
print(drivers.round(2).to_string())
print(f"Total excess over forecast: {drivers.difference.sum():,.2f}")

print("Closed quarter against the quoted mix, subject to enrolment checks")
print(comparison[["group", "service", "expected", "observed", "difference"]])
```

**R:**

```{.r #medical-closure-r}
# The separate May file contains later evidence about the same quarter.
late <- service_lines(
  "L", treated = "2026-03-15", reported_on = "2026-04-30",
  visits_a = 10, visits_b = 14, admits_a = 0, admits_b = 1
)
late_visits <- late |> filter(service == "visit")
late_admission <- late |> filter(service == "admission")

# April clears the known balances and pays all late visits. Only the
# newly reported B admission needs a final instalment in May.
later_cash <- bind_rows(
  transfer(feb, "2026-04-30", feb$benefit * 5 / 100),
  transfer(partial, "2026-04-30", 40000),
  transfer(late_visits, "2026-04-30", late_visits$benefit),
  transfer(late_admission, "2026-04-30", 131240),
  transfer(late_admission, "2026-05-31", 37160)
)

all_reports <- bind_rows(reports, late)
all_cash <- bind_rows(payments, later_cash)
closure <- as.Date("2026-05-31")
closed <- snapshot(all_reports, all_cash, closure)

# Reconstruct what was unpaid in March from subsequent payments on
# first-quarter services. Exclude payments for later treatment.
quarter_reports <- all_reports |> filter(reported <= closure) |> quarter_services()
quarter_cash <- all_cash |>
  filter(paid_on <= closure) |>
  semi_join(quarter_reports, by = "line_id")
paid_later <- quarter_cash |>
  filter(paid_on > cutoff) |>
  summarise(cash = sum(cents) / 100, .by = paid_on)

# Compare the closed quarter with all benefits approved by 31 March.
# The difference is the cost of services unseen at the cut-off.
actual <- sum(closed$benefit)
unseen_at_cutoff <- actual - sum(frozen$benefit)

# Compare each March estimate with the eventual closed-quarter total.
errors <- quarter |> transmute(scenario, shortfall = actual - ultimate)

cat(sprintf("At May closure review, unpaid at 31 March: %.2f. Unseen then: %.2f.\n",
            sum(paid_later$cash), unseen_at_cutoff))
cat("Cash paid after 31 March for first-quarter services\n")
paid_later |> as.data.frame() |> print(row.names = FALSE)
cat("Benefits at 31 May and earlier estimates' shortfalls\n")
closed |> as.data.frame() |> print(row.names = FALSE)
errors |>
  round_values() |>
  as.data.frame() |>
  print(row.names = FALSE)
cat(sprintf("Closed claims: %.2f. Actual to expected: %.2f%%\n",
            actual, 100 * actual / expected))

# Use quoted membership until actual enrolment has been verified.
# Frequencies are per member-month. Price the difference in counts
# at the same benefit per service to isolate the effect of volume.
forecast <- tribble(
  ~group, ~service,    ~members, ~frequency,  ~unit_cost,
  "A",    "visit",           60, 0.20 * 1.10,         68,
  "A",    "admission",       60, 0.01,              1684,
  "B",    "visit",           40, 0.40 * 1.10,         68,
  "B",    "admission",       40, 0.04,              1684
) |>
  mutate(expected = 3 * members * frequency)

check_unit_costs <- function(rows) {
  # Even a row with no reports needs a benefit to value its forecast.
  costs <- rows[["unit_cost"]]
  if (!is.numeric(costs) || anyNA(costs) || !all(is.finite(costs))) {
    stop("Supply complete, finite numeric unit costs")
  }
}

compare_groups <- function(reports) {
  check_unit_costs(forecast)
  keys <- c("group", "service")

  # A missing or unknown pair must not disappear in a left join.
  unmatched <- anti_join(reports, forecast, by = keys, na_matches = "never")
  if (nrow(unmatched) > 0) stop("Reconcile group and service with the forecast")

  counts <- reports |> count(group, service, name = "observed")
  forecast |>
    left_join(counts, by = keys, relationship = "one-to-one") |>
    mutate(
      # Only a quoted pair with no reported service gets a count of zero.
      observed = replace_na(observed, 0L),
      difference = (observed - expected) * unit_cost
    )
}

service_totals <- function(comparison) {
  # Start with every quoted pair, including those with no reports.
  check_unit_costs(comparison)
  benefits <- comparison |> distinct(service, unit_cost)
  if (anyDuplicated(benefits$service)) {
    stop("Check that each service has one quoted benefit")
  }

  comparison |>
    summarise(
      observed = sum(observed),
      expected = sum(expected),
      unit_cost = first(unit_cost),
      difference = sum(difference),
      .by = service
    ) |>
    arrange(service)
}

comparison <- compare_groups(quarter_reports)
drivers <- service_totals(comparison)
cat("Contribution to the difference from the renewal forecast\n")
drivers |> as.data.frame() |> print(row.names = FALSE)
cat(sprintf("Total excess over forecast: %.2f\n", sum(drivers$difference)))

cat("Closed quarter against the quoted mix, subject to enrolment checks\n")
comparison |>
  select(group, service, expected, observed, difference) |>
  as.data.frame() |>
  print(row.names = FALSE)
```

## Managing Risk and Financial Results

The March estimate tells us something about obligations for care already received. It does not by itself tell us whether the insurer can pay every bill on time or how much unexpected loss it can bear. To make those decisions, follow the money as well as the estimated cost. We will first explain the result from the completed quarter, then put a separate claim stress on a cash timeline.

### From Expected Cost to an Underwriting Result

At renewal we chose a premium of 71.102222... per member-month to cover expected benefits of 57.992, fixed expenses of 6, and an expense equal to 10% of premium. The calculation left no separate profit margin. With 100 members for three months and the same assumptions, premium less the two expenses would equal the expected benefit of 17,397.60. Now replace that expected cost with the 18,384 that emerged by the end of May.

The quarter's benefit cost is 986.40 higher than expected. With exposure, premium and expenses held at their assumed amounts, the underwriting result is therefore 986.40 lower than the break-even projection. We can attribute that difference to benefits only because we held the other quantities fixed. This is a simplified underwriting bridge before investment income, tax and other items, not a financial statement or the amount that can be distributed to shareholders.

Change one more input. Suppose fixed administration costs were 6.30 rather than 6 per member-month. Across 300 member-months the additional expense is 90. Together with the 986.40 benefit difference, the result is 1,076.40 below the original projection. Had membership changed, both expected premium and expected claims would need to be rebuilt using the new exposure before attributing the difference. Comparing totals alone would mix a change in portfolio size with a change in experience.

A bridge identifies where to investigate, not necessarily why a difference happened. The detailed service records showed more visits and admissions than projected, but the records do not establish whether the causes were chance, a change in membership, treatment practice or another factor. A sustained repricing decision needs more periods and an assessment of those possibilities.

**What if only 54 members in A and 36 in B were covered each month?** Build a separate forecast for the smaller quarter. Keep the original premium per member-month, service rates and benefits. Over three months A contributes 162 member-months and B contributes 108, giving 270 in all.

For visits, multiply 162 by 0.22 and 108 by 0.44. The two groups together account for 83.16 expected visits. For admissions, use 0.01 and 0.04 respectively to obtain 5.94 expected admissions. At 68 per visit and 1,684 per admission the expected benefit is 15,657.84.

At the unrounded premium, 270 member-months bring in 19,197.60. The expense linked to premium takes 1,919.76 and administration costs 270 × 6 = 1,620. That leaves 15,657.84 for benefits. Both groups shrank by 10%, so the fall in expected claims reflects fewer months of cover. Comparing the original quarter's 18,384 of closed claims with this smaller forecast would mix two different populations. To judge the smaller quarter, obtain the claims for those same 270 member-months.

### Investigating the Result Before Repricing

Suppose a manager proposes a sharp price increase for B because five of the quarter's seven admissions were in that group. How many had we expected there? For now assume the quoted 60 members in A and 40 in B were covered in each of the three months. Check this against enrolment before interpreting any difference as a change in use.

For B, 40 members over three months at 0.04 admissions per member-month give 4.8 expected admissions. Count one in January, two in February and two in March, including the admission reported in April. The excess over expectation is 0.2 admissions. At 1,684 per admission that adds 336.80. Repeat the comparison for each service and group using the closed records.

| Group | Service | Expected count | Observed count | Extra benefit cost |
|---|---|---:|---:|---:|
| A | Visit | 39.6 | 41 | 95.20 |
| A | Admission | 1.8 | 2 | 336.80 |
| B | Visit | 52.8 | 56 | 217.60 |
| B | Admission | 4.8 | 5 | 336.80 |

The four differences add to 986.40. Both groups contributed equally to the excess admission cost despite their different counts. If actual enrolment differs, rebuild the expected counts for that exposure and retain the original forecast for comparison. Defer the proposed increase. Seven admissions give little evidence for a lasting change, and the group labels alone cannot justify different prices. The following table sets out who could investigate each concern. Roles and authority vary by organisation.

| Observation | Evidence to obtain | Accountable review and possible action |
|---|---|---|
| Group B's observed admissions exceed the forecast | Verify eligibility, dates, duplicates, terms and member mix; compare a longer period and a suitable reference. | The pricing actuary reviews credibility and permitted rating rules before proposing any change. |
| A provider submits claims late | Compare service, submission and processing dates and reconcile missing batches. | The claims operations lead investigates; the valuation actuary re-estimates unpaid claims without altering the frozen forecast. |
| Several lines have the same provider or unusual identifiers | Compare original records, authorisations and payment movements. | A claims or fraud specialist investigates; an unusual pattern alone is not evidence of fraud. |
| A major hospital changes its terms or becomes unavailable | Estimate the share of services affected, alternatives and contractual notice. | Provider-contract and risk teams assess concentration and continuity of care before changing assumptions. |

Document the source, valuation date, checks, decision and follow-up. If evidence remains insufficient, qualify the result or defer the change rather than presenting a causal explanation as established fact. A later period can test whether the original action worked; it should not rewrite the evidence available at the earlier decision.

### Transferring Part of a Loss

A health insurer may buy **reinsurance**, insurance that transfers some of its own contractual risk to another insurer. It still owes its members the benefits promised by their policies. The reinsurance contract separately defines what the reinsurer pays, when and under what conditions. The [International Association of Insurance Supervisors](https://www.iais.org/uploads/2025/06/IAIS-ICPs-and-ComFrame-December-2024.pdf#page=153), in principle 13.5, discusses both the insurer's continuing obligation and liquidity risks when recoveries are delayed.

For a simple example, suppose a **quota-share** treaty pays 40% of an eligible gross claim. An eligible claim of 11,000 produces a reinsurance recovery of 4,400 and leaves a retained amount of 6,600. The gross amount is what the insurer owes before recovery; retained is what remains after a full recovery. Their reconciliation is 11,000 = 4,400 + 6,600.

**Try a smaller claim.** On a separate eligible claim of 5,000 the reinsurer owes 40% of 5,000, or 2,000, and the insurer retains 3,000 if paid in full. The retained share stays at 60% as the claim grows. The insurer therefore still bears more loss in currency units on the larger claim. Use only the 11,000 claim for the cash exercise.

The treaty does not make the loss disappear. The insurer would normally pay a reinsurance premium and the agreement might exclude some claims or apply limits. We omit those terms from this isolated calculation. If the reinsurer pays only part of its obligation, the insurer remains responsible for its members and bears the resulting shortfall. Comparing a treaty with retaining the risk requires both its price and the losses and services it covers, not just the percentage transferred.

An employer that funds its own benefit plan may instead purchase **stop-loss cover** for claims above an agreed threshold. The employer's cover can help it meet its plan costs, while insurer reinsurance protects an insurer against risks it has accepted. Check who owes the original benefit, who buys the protection, the trigger, exclusions and recovery timing. A stop-loss payment does not automatically make the administrator the risk carrier, and a reinsurance treaty does not replace the insurer's obligation to its policyholders.

### Cash, Timing, and Capital

For the same stress, suppose that on 1 October the insurer has 7,000 available in cash and must pay the full eligible claim of 11,000 that day. It expects the 4,400 reinsurance recovery on 31 October. Even though the expected retained cost is 6,600, the insurer needs 4,000 more cash on 1 October to make the payment. The later recovery cannot pay a bill before it arrives.

Suppose a committed facility advances 4,000 before the claim payment. It charges 1% for the month, so 4,000 of principal and 40 of fees fall due on 31 October. Follow the three possible receipts across the table. Each column gives the cash balance in currency units after the stated event. A negative final balance shows how much extra money we must find before repayment.

| Date in 2026 | Event | Full | 75% | Delayed |
|---|---|---:|---:|---:|
| 1 October | Opening cash | 7,000 | 7,000 | 7,000 |
| 1 October | Draw 4,000 | 11,000 | 11,000 | 11,000 |
| 1 October | Pay claim | 0 | 0 | 0 |
| 31 October | Recovery received | 4,400 | 3,300 | 0 |
| 31 October | Repay with fee | 360 | −740 | −4,040 |

What would you arrange for the middle column? Confirm that at least 740 of other cash can be released before repayment, or arrange further borrowing in advance and check its cost and due date. Without either source the insurer cannot repay in full on time. Investigate whether the missing part of the recovery will arrive later or has been lost. Even a full recovery arriving after the repayment deadline would leave a need for 4,040 at that deadline.

**Try a separate 50% receipt.** How much cash must be available from other sources? Half of the 4,400 entitlement brings in 2,200 before repayment. Subtract that from 4,040 to find the remaining need of 1,840. The claim still costs 11,000 on 1 October in every case.

The insurer should investigate the treaty terms and counterparty, arrange access to funds in advance, and test alternatives if the facility is unavailable. The example ignores its other assets, additional cash flows and facility conditions. A committed facility is an assumption, not a claim that one would be available on these terms.

This cash gap is not a regulatory capital requirement. **Liquidity** concerns having money available when payments fall due. **Capital** is a broader source of financial capacity to absorb losses, assessed using a stated purpose and measurement basis. A business might have assets exceeding its estimated liabilities yet be unable to turn enough of them into cash in time. Conversely, access to a short-term loan does not prove that the business can absorb the ultimate loss. The longer disability payments later in this primer let us compare a different pattern of benefit dates with asset receipts.

### Reproducing the Risk Comparisons

The scripts keep the quarter's underwriting comparison separate from the October stress. To test another receipt, change only `trial_fraction` in the separate trial. Use a value from zero to one and compare the funding need with the three original cases. The calculations do not implement a regulatory capital standard.

**Python:**

```{.python #medical-risk-python}
import numpy as np
import pandas as pd

# Compare the forecast and completed quarter on the same exposure basis.
member_months = 300
# Per member-month, 90% of premium covers benefits and the fixed expense.
premium = (57.992 + 6) / 0.90
premium_income = premium * member_months
percentage_expense = 0.10 * premium_income
fixed_expense = 6 * member_months

# Hold premium income fixed. First change claims, then the expense per month.
quarter = pd.DataFrame(
    [
        ("Expected", 17397.60, fixed_expense),
        ("Closed claims", 18384.00, fixed_expense),
        ("Higher fixed expense", 18384.00, 6.30 * member_months),
    ],
    columns=["scenario", "benefits", "fixed_expense"],
)


def compare_results(rows):
    # The forecast is identified by its label, regardless of display order.
    expected = rows.scenario.eq("Expected")
    if expected.sum() != 1:
        raise ValueError("Supply exactly one Expected scenario")
    result = premium_income - percentage_expense - rows.fixed_expense - rows.benefits
    baseline = result.loc[expected].item()
    return rows.assign(result=result, change_from_expected=result - baseline)


quarter = compare_results(quarter)
print("Quarterly underwriting comparison, currency units")
print(quarter.to_string(index=False, float_format=lambda x: f"{x:,.2f}"))

# Rebuild the forecast for a smaller quarter at the same price and mix.
# Only visit frequency carries the 10% uplift. Both rates are monthly.
smaller = pd.DataFrame(
    [("A", 54, 0.20 * 1.10, 0.01), ("B", 36, 0.40 * 1.10, 0.04)],
    columns=["group", "members", "visit_rate", "admission_rate"],
)
smaller["member_months"] = 3 * smaller.members
smaller["visits"] = smaller.member_months * smaller.visit_rate
smaller["admissions"] = smaller.member_months * smaller.admission_rate
print("Smaller quarter: exposure and expected services by group")
print(smaller.round(2).to_string(index=False))

months = smaller.member_months.sum()
income = months * premium
cost = 68 * smaller.visits.sum() + 1684 * smaller.admissions.sum()
print(f"Member-months: {months}. Expected benefits: {cost:,.2f}")
print(f"Premium income: {income:,.2f}. Variable expense: {0.10 * income:,.2f}")
print(f"Fixed expense: {6 * months:,.2f}")

# A separate 1 October stress: the insurer pays the full covered claim first.
gross_claim = 11000
ceded_fraction = 0.40
recoverable = gross_claim * ceded_fraction
retained = gross_claim - recoverable

# The treaty creates a receivable. It supplies no cash on the claim date.
opening_cash = 7000
without_draw = opening_cash - gross_claim
# Draw only enough to cover the immediate shortfall.
facility = max(0, -without_draw)
after_claim = opening_cash + facility - gross_claim

# The lender collects the 1% fee with the principal at month end.
fee = facility * 0.01
repayment = facility + fee

# The second claim tests the treaty terms. Keep it out of the October cash flows.
second_claim = 5000
second_ceded = second_claim * ceded_fraction
second_retained = second_claim - second_ceded
print(f"Separate claim: {second_claim} = {second_ceded:g} ceded + {second_retained:g} retained")


def repayment_position(scenarios):
    rows = scenarios.copy()

    # Missing evidence is different from confirmation of a zero receipt.
    fractions = rows.get("fraction_received")
    if not isinstance(fractions, pd.Series) or fractions.dtype.kind not in "iuf":
        raise ValueError("Supply numeric recovery fractions")
    if fractions.isna().any() or not np.isfinite(fractions).all():
        raise ValueError("Supply complete, finite recovery fractions")
    if not fractions.between(0, 1).all():
        raise ValueError("Use a recovery fraction between zero and one")

    # On 31 October count receipts before repaying the facility. A negative
    # balance measures the gap before any additional funding arrives.
    rows["cash_received"] = recoverable * fractions
    rows["before_repayment"] = after_claim + rows.cash_received
    rows["after_repayment"] = rows.before_repayment - repayment
    rows["additional_cash_needed"] = (-rows.after_repayment).clip(lower=0)
    return rows


receipts_due = pd.DataFrame(
    [("Full", 1), ("Partial", 0.75), ("Delayed", 0)],
    columns=["scenario", "fraction_received"],
)
recovery = repayment_position(receipts_due)
print(f"Gross {gross_claim:,.2f} = ceded {recoverable:,.2f} + retained {retained:,.2f}")
print(f"1 October: opening cash {opening_cash:,.2f}; without draw {without_draw:,.2f}")
print(f"Draw {facility:,.2f}; after claim {after_claim:,.2f}")
print(f"31 October: principal and fee due {repayment:,.2f}")
print(recovery.to_string(index=False))

# Change only this fraction to try another settlement. Preserve the three cases.
trial_fraction = 0.50
trial = repayment_position(pd.DataFrame({
    "scenario": ["Separate trial"], "fraction_received": [trial_fraction],
}))
print(trial.to_string(index=False))
```

**R:**

```{.r #medical-risk-r}
library(dplyr)
library(tibble)

# Hold the unrounded renewal price and 300 member-months fixed.
# The 10% expense is a share of premium. Fixed costs are per member-month.
member_months <- 300
premium <- (57.992 + 6) / 0.90
premium_income <- premium * member_months
percentage_expense <- 0.10 * premium_income
fixed_expense <- 6 * member_months

# Replace forecast claims with closed claims, then vary only the fixed expense.
quarter <- tribble(
  ~scenario,              ~benefits, ~fixed_expense,
  "Expected",              17397.60, fixed_expense,
  "Closed claims",         18384.00, fixed_expense,
  "Higher fixed expense",  18384.00, 6.30 * member_months
)

compare_results <- function(rows) {
  # Compare each result with the labelled forecast, even after reordering.
  results <- rows |>
    mutate(result = premium_income - percentage_expense - fixed_expense - benefits)
  expected <- results |> filter(scenario == "Expected") |> pull(result)
  if (length(expected) != 1) stop("Supply exactly one Expected scenario")

  results |> mutate(change_from_expected = result - .env$expected)
}

quarter <- compare_results(quarter)
cat("Quarterly underwriting comparison before other income and costs, currency units\n")
quarter |>
  mutate(across(where(is.numeric), ~ round(.x, 2))) |>
  as.data.frame() |>
  print(row.names = FALSE)

# Both groups shrink by 10%. Apply renewal frequencies per member-month
# to three months of cover for each remaining member.
smaller <- tribble(
  ~group, ~members, ~visit_rate, ~admission_rate,
  "A",          54, 0.20 * 1.10,            0.01,
  "B",          36, 0.40 * 1.10,            0.04
) |>
  mutate(
    member_months = 3 * members,
    visits = member_months * visit_rate,
    admissions = member_months * admission_rate
  )
cat("Smaller quarter: exposure and expected services by group\n")
smaller |> as.data.frame() |> print(row.names = FALSE)

# Recalculate expected costs at the same benefits per service and premium.
months <- sum(smaller$member_months)
income <- months * premium
cost <- 68 * sum(smaller$visits) + 1684 * sum(smaller$admissions)
cat(sprintf("Member-months: %d. Expected benefits: %.2f\n", months, cost))
cat(sprintf("Premium income: %.2f. Variable expense: %.2f\n", income, 0.10 * income))
cat(sprintf("Fixed expense: %.2f\n", 6 * months))

# Separate October stress, in currency units. The treaty fixes the share
# recoverable on each eligible claim. Receipt may come after repayment.
gross_claim <- 11000
ceded_fraction <- 0.40
recoverable <- gross_claim * ceded_fraction
retained <- gross_claim - recoverable

# On 1 October the insurer pays the full claim before any recovery.
# Draw only enough to cover the shortfall.
opening_cash <- 7000
without_draw <- opening_cash - gross_claim
facility <- max(0, -without_draw)
after_claim <- opening_cash + facility - gross_claim

# The facility charges 1% of the draw once, due with principal on 31 October.
fee <- facility * 0.01
repayment <- facility + fee
cat(sprintf("Gross %.2f = ceded %.2f + retained %.2f\n",
            gross_claim, recoverable, retained))
cat(sprintf("1 October: opening cash %.2f, without draw %.2f\n",
            opening_cash, without_draw))
cat(sprintf("Draw %.2f, after claim %.2f\n", facility, after_claim))
cat(sprintf("31 October: principal and fee due %.2f\n", repayment))

# The second claim tests the treaty terms. Keep it out of the October cash flows.
second_claim <- 5000
second_ceded <- second_claim * ceded_fraction
second_retained <- second_claim - second_ceded
cat(sprintf("Separate claim: %g = %g ceded + %g retained\n",
            second_claim, second_ceded, second_retained))

# A receivable cannot fund repayment until the cash arrives. Compare the
# amount received by 31 October with the principal and fee due that day.
repayment_position <- function(scenarios) {
  # Missing evidence is different from confirmation of a zero receipt.
  fractions <- scenarios[["fraction_received"]]
  if (!is.numeric(fractions) || anyNA(fractions) || !all(is.finite(fractions))) {
    stop("Supply complete, finite numeric recovery fractions")
  }
  if (!all(between(fractions, 0, 1))) {
    stop("Use a recovery fraction between zero and one")
  }

  scenarios |>
    mutate(
      cash_received = recoverable * fraction_received,
      before_repayment = after_claim + cash_received,
      after_repayment = before_repayment - repayment,
      additional_cash_needed = pmax(-after_repayment, 0)
    )
}

recovery <- tribble(
  ~scenario, ~fraction_received,
  "Full",                  1.00,
  "Partial",               0.75,
  "Delayed",               0.00
) |>
  repayment_position()
cat("Cash available by 31 October and funding needed at repayment\n")
recovery |> as.data.frame() |> print(row.names = FALSE)

# Vary the fraction received by repayment without changing the three cases.
trial_fraction <- 0.50
trial <- tibble(scenario = "Separate trial", fraction_received = trial_fraction) |>
  repayment_position()
trial |> as.data.frame() |> print(row.names = FALSE)
```

## Income Protection and Critical Illness

Consider a hospital patient who cannot return to work for several months. The hospital's invoice tells us something about the cost of treatment. It tells us very little about the patient's lost earnings. Even if someone else settles the whole bill, the household may still need money for rent and food.

An **income protection** policy can pay a regular benefit while a person remains unable to work under the policy's definition. A **critical illness** policy can pay a lump sum when an illness meets the contract's requirements. The same hospital admission could lead to both benefits, either one, or neither. To estimate the cost, decide what evidence starts the insurer's obligation and what can bring it to an end.

### When Does Income Protection Start Paying?

Imagine a camera operator whose injury prevents them from carrying equipment and filming on location. They can still do some desk work. In this example the contract asks whether the person can perform the essential duties of their own occupation. We stipulate that the injury prevents those duties. A contract testing ability to perform a wider range of work would require a separate assessment. A record saying only "injury" would be inadequate for either decision.

The **onset** is the date the person first meets the definition of disability. A continuous period meeting it is a **spell**. Our policy requires two complete months of disability before benefits can start. During this **deferred period** the household must find another way to cover lost earnings. The policy pays 1,200 at the end of each of months three, four, and five if the person is then alive and still disabled. It pays nothing for the first two months, even if the spell lasts much longer. There is no part-month payment, recurrence, or further benefit after month five in this example.

Assume that 100 of 5,000 people initially in work begin a qualifying spell. For ease of comparison we place all the onsets at the same starting date and follow each for five months. The **incidence** here is 100 / 5,000 = 2% of those initially exposed. We have specified one opportunity for onset per person. We cannot interpret this percentage as an annual rate without specifying a period over which the onsets arose.

At each month end, first record recoveries and deaths, then decide who is eligible for payment. Recovery here means that the person ceases to meet the disability definition. The 100 spells in this example are fully observed up to exit or the end of month five. All counts are synthetic.

| Month | Disabled at start | Recoveries | Deaths | Disabled at end | Benefit due |
|---|---:|---:|---:|---:|---:|
| 1 | 100 | 18 | 2 | 80 | 0 |
| 2 | 80 | 18 | 2 | 60 | 0 |
| 3 | 60 | 9 | 1 | 50 | 60,000 |
| 4 | 50 | 9 | 1 | 40 | 48,000 |
| 5 | 40 | 18 | 2 | 20 | 24,000 |

Why are there only 50 first payments when 60 people completed the deferral? Ten spells ended during the first month for which a payment was possible. Someone who recovers during month three has met the waiting requirement but fails the month-end test. At the other end of the schedule, 20 people remain disabled when benefits run out. Recording those 20 as recoveries would give a misleading impression of how long disability lasts.

Recovery and death are **competing exits**. Each ends the spell and removes that person from the group who could experience the other exit during this spell. In month three the recovery proportion is 9 / 60 and the death proportion is 1 / 60, both measured against the same starting group. The distinction matters if you want to test a change in recovery while leaving deaths alone. The [Society of Actuaries and LIMRA study of group disability claim terminations](https://www.soa.org/resources/experience-studies/2026/2015-2024-group-long-term-disability-term) illustrates the separate recording of recoveries and deaths. The numbers here are invented for the example.

### From Duration to the Value of a Claim

Suppose you know that a person was still disabled at the end of month two. What chance would you assign to their receiving the first payment? If we use the proportions in the table to model a similar spell, 50 of the 60 people still disabled at that point reach the end of month three. The **conditional probability** of continuing for that month is therefore 50 / 60. The condition tells us which people to count in the denominator.

At onset we know much less. We must first allow for the possibility of leaving during either deferred month. Multiplying the successive fractions gives the chance of remaining disabled from onset through the first payment date,

$$
\frac{80}{100} \times \frac{60}{80} \times \frac{50}{60}
= \frac{50}{100}.
$$

You can check the answer directly because all 100 spells were followed. Repeating the calculation to months four and five gives 40 / 100 and 20 / 100. Multiplying each probability by 1,200 gives expected payments of 600, 480, and 240 per onset. An individual who qualifies receives the full 1,200 at that date. These smaller amounts spread the cost over everyone who began a spell.

To compare payments due at different times, choose a common date. Suppose money earns 1% each month, with each month's interest carried forward. Money held at onset grows by a factor of 1.01 in one month and by $1.01^3$ in three months. To find the amount needed at onset to fund a particular month-three payment, work backwards and divide by $1.01^3$. This is **discounting**. The amount at the chosen date is the **present value**. Our rate is an assumption for learning the calculation.

The expected present value per onset is therefore

$$
\frac{600}{1.01^3} + \frac{480}{1.01^4} + \frac{240}{1.01^5}
\approx 1{,}271.98.
$$

At zero interest the same payments total 1,320 per onset. The lower value at positive interest makes sense because the money has time to earn interest before payment. Even a small change in timing matters. Discounting the first payment for only one month would implicitly move the valuation date to the end of month two.

A second way to account for every payment is to group people by the number of payments they receive. Of the original 100, 50 receive none. Ten collect once before exiting in month four, 20 collect twice before exiting in month five, and 20 collect all three payments. Adding the dated payments along these mutually exclusive paths must give the same total as adding the payments in the last three rows of the duration table.

Now choose a denominator that matches the decision. For someone initially in work, allow for the chance of onset as well as the cost once disabled. Multiplying the unrounded value per onset by 100 / 5,000 gives **25.44 per exposed person**. This is the expected cost of the specified benefits before expenses and other allowances.

For a claimant still disabled just after month two, onset and survival through the deferral are already known. There are 60 such claimants and the next possible payment is only one month away. Divide the remaining cash flows by 60 and discount from the new valuation date,

$$
\frac{1}{60}
\left(
  \frac{60{,}000}{1.01}
  + \frac{48{,}000}{1.01^2}
  + \frac{24{,}000}{1.01^3}
\right)
\approx 2{,}162.57.
$$

Using 25.44 to estimate the remaining cost for this claimant would allow for thousands of people who never began a spell. Even 1,271.98 would still allow for people known to have left during the deferred period. The cost estimate changes because the question and the information available have both changed.

**Try slower recovery.** Keep the first two months and all death counts unchanged. Replace the recoveries in months three to five with seven, seven, and 14. Start with the same 60 people. After seven recoveries and one death, 52 remain. Carry those 52 into month four. The next two month-end counts are 44 and 28. Discounting the revised payments gives 1,432.74 per onset, or 28.65 per exposed person. Incidence has stayed at 2% throughout. An insurer monitoring only new claims would miss the increase in cost.

The figure shows how the two stipulated recovery patterns change the number still disabled at each month end. The shaded region marks the months in which this example pays benefits; neither curve is an estimate from actual claims.

![Both scenarios have 80 and 60 people still disabled at months one and two. The slower-recovery scenario has 52, 44 and 28 at months three to five, compared with 50, 40 and 20 in the base.](figures/income_duration.png)

The same counts are shown below, out of the original 100 onsets.

| Month end | Base recovery | Slower recovery |
|---|---:|---:|
| 1 | 80 | 80 |
| 2 | 60 | 60 |
| 3 | 50 | 52 |
| 4 | 40 | 44 |
| 5 | 20 | 28 |

### What If Follow-Up Ends Early?

In a separate file, ten people begin disability spells. At the end of month one, two have recovered and one has died. Of the seven still disabled, one moves out of follow-up immediately after that assessment. The last record says "still disabled". There is no later record for that person. In month two we observe one recovery and one death among the six people we can still follow.

Check the reason for the last entry before counting an exit. Here is a small extract from this separate file.

| Spell | Last observation | What the record establishes |
|---|---|---|
| A | Month one, recovery confirmed | Disability ended in month one |
| B | Month one, death confirmed | Disability ended in month one through death |
| C | Month one, still disabled, follow-up ended | Disability lasted through month one. Later status is unknown |

Suppose the system has coded C as a recovery merely because the file was closed. That would leave only six of ten continuing at month one. Multiplying by the four of six continuing through month two gives 4 / 10. The count of four known ongoing spells is correct. The calculation has turned an unknown outcome into a known exit.

Correct C's status to **right-censored**. We know the spell lasted at least to its last observation. We use its information up to that point and remove it from later comparisons. The **risk set** at each date contains the people still observed and able to experience the exit in question. Here we count exits before censoring at the first assessment.

| Month | Starting risk set | Recoveries | Deaths | Continuing before censoring | Lost to follow-up afterwards |
|---|---:|---:|---:|---:|---:|
| 1 | 10 | 2 | 1 | 7 | 1 |
| 2 | 6 | 1 | 1 | 4 | 0 |

The corrected estimate of continuing through month two is $(7/10) \times (4/6) = 7/15$, about 46.7%. This is the [Kaplan–Meier product-limit method](https://www.itl.nist.gov/div898/handbook/apr/section2/apr215.htm) applied to time until disability ends for either reason. It uses the first month's information on all ten people, then the second month's experience of those still followed.

The calculation assumes that the people still observed give a fair indication of the subsequent experience of those lost to follow-up. If people tend to stop responding because they have already returned to work, that assumption is doubtful. Investigate how follow-up ended before carrying this estimate into a valuation. Keep this small example separate from the fully observed 100 spells.

### Matching Assets to Benefit Dates

The first clinic claim was settled in instalments over a few months. An income protection promise could continue for years if the contract allowed it. In both cases the insurer needs cash when benefits fall due. The five-month illustration lets us isolate the effect of timing before considering uncertain payment amounts.

Suppose a separate investment, the **asset**, will pay the insurer 1,000 at the end of month three. The insurer must pay a known benefit, the **liability**, of 1,000 at the end of month five. Both amounts are certain for this exercise. Discount each from its own payment date to the start of month one.

| Assumed monthly rate | Asset value today | Liability value today |
|---|---:|---:|
| 0% | 1,000.00 | 1,000.00 |
| 1% | 970.59 | 951.47 |
| 2% | 942.32 | 905.73 |

At zero interest the values agree even though the receipt comes two months early. At a positive rate the later payment is discounted for longer, so its value falls further as the rate rises. The insurer must decide where to hold the proceeds for those two months. Keeping the full 1,000 safely available would cover the nominal payment in this example. Relying on an extra return during the gap would introduce uncertainty about the terms available for reinvestment.

An asset paying at month five could remove that gap for this fixed promise. With actual income protection claims, the number of people still eligible at month five is uncertain. Matching one expected payment date leaves exposure to slower recovery, earlier cash needs, and the possibility that an investment fails to pay.

### Who Bears the Cost of a Renewal Guarantee?

A benefit guarantee and a premium guarantee answer different questions. Consider two contracts that preserve the same 1,200 monthly benefit and the same eligibility rules for a spell beginning during cover. The first fixes the renewal premium for the coming year. The second permits the insurer to revise the premium for the next year of cover. In this example neither allows a change to the payment schedule on a spell already in progress.

For a separate two-year comparison, both contracts start with 100 members paying 100 each in year one. Assume expected claims have risen to 110 per retained member for year two. These are new annual cost assumptions, independent of the five-month calculation. Ignore expenses, interest, and new entrants. We stipulate how many people stay under each contract.

| Year-two terms | Members retained | Premium each | Total premium | Expected claims | Premium less claims |
|---|---:|---:|---:|---:|---:|
| Guaranteed premium | 90 | 100 | 9,000 | 9,900 | −900 |
| Revised premium | 80 | 120 | 9,600 | 8,800 | 800 |

The guarantee gives the member a known renewal price and leaves the insurer bearing the increase in expected cost. In the second contract each retained member contributes 10 more than the assumed claim cost. If 90 stayed under both contracts, the revised premium would bring in 10,800 against expected claims of 9,900, leaving 900. Comparing at equal membership isolates the effect of the price difference under the stipulated common cost.

We cannot deduce that the higher premium caused ten more people to leave. Nor can we assume the common claim cost will survive a price change. If people expecting fewer claims are especially likely to leave, the retained group may cost more than 110 per member. Compare the characteristics and subsequent experience of those who stay with the assumptions behind the renewal price. The right to change rates depends on the contract and applicable rules.

### Reproducing the Disability Calculations

The complete scripts follow the closed cohort, the separate censored file and the two renewal contracts. The duration table retains a label for each month and shows the remaining lives before the payment is calculated. Both versions use the stipulated inputs and independently check the total against payment paths; neither estimates disability experience from a real population.

**Python:**

```{.python #income-duration-python}
import math

import pandas as pd

# All onsets occur on 1 January 2026 among people initially at work.
exposed = 5000
onsets = 100

# Assess exits before each payment. The first two month ends pay nothing.
deferred = 2
benefit = 1200
interest = 0.01  # Effective monthly rate.
month_ends = pd.date_range("2026-01-31", periods=5, freq="ME")
exits = pd.DataFrame({
    "month": range(1, 6),
    "due": month_ends,
    "recovered": [18, 18, 9, 9, 18],
    "died": [2, 2, 1, 1, 2],
})


def duration(records, rate=interest):
    # Cumulative exits and discounting must follow the same five months.
    if not pd.Index(records.month).equals(pd.RangeIndex(1, 6)):
        raise ValueError("Supply months 1 to 5 once each in order")
    if not pd.Index(records.due).equals(month_ends):
        raise ValueError("Match each month to its scheduled assessment date")

    rows = records.copy()
    counts = rows[["recovered", "died"]]
    if counts.isna().any().any() or not (counts.ge(0) & counts.mod(1).eq(0)).all().all():
        raise ValueError("Exit counts must be non-negative whole numbers")

    rows["end"] = onsets - (rows.recovered + rows.died).cumsum()
    rows["start"] = rows.end.shift(fill_value=onsets)
    if rows.end.lt(0).any():
        raise ValueError("Exits exceed the starting risk set")

    # Condition on spells still open at the start of this month. After
    # exhaustion the ratio is undefined and the cumulative product is zero.
    rows["conditional"] = rows.end / rows.start.where(rows.start.gt(0))
    rows["from_onset"] = rows.conditional.fillna(1).cumprod()

    # Cash covers the whole cohort. Value one original onset by weighting
    # each payment by the probability of reaching that assessment.
    rows["payable"] = rows.month.gt(deferred) * benefit
    rows["cash"] = rows.end * rows.payable
    rows["expected"] = rows.from_onset * rows.payable
    rows["pv"] = rows.expected / (1 + rate) ** rows.month
    return rows


base = duration(exits)
# Change recoveries after deferral, keeping deaths and payment dates fixed.
slow = duration(exits.assign(recovered=[18, 18, 7, 7, 14]))

print("Disability spells, exits and total cash by payment date")
print(base[["due", "start", "recovered", "died", "end", "cash"]])
print("Continuance, expected payment and present value per onset")
print(base[["month", "conditional", "from_onset", "expected", "pv"]])

for name, rows in [("Base", base), ("Slower recovery", slow)]:
    cost = rows.pv.sum()
    per_exposed = cost * onsets / exposed
    print(name, "disabled at month ends:", rows.end.tolist())
    print(f"Per onset: {cost:.2f}   Per exposed person: {per_exposed:.2f}")

# Just after deferral, only the continuing claims need a valuation.
at_deferral = base.loc[base.month.eq(deferred), "end"].item()
later = base.loc[base.month.gt(deferred)]
months_ahead = later.month - deferred
remaining = later.cash / (1 + interest) ** months_ahead
conditional_value = remaining.sum() / at_deferral
print(f"Per continuing claim at end of month two: {conditional_value:.2f}")

# Separate ten-spell file. C was still disabled at its last assessment.
follow_up = pd.DataFrame(
    [
        ("A", 1, "recovered"),
        ("B", 1, "died"),
        ("C", 1, "censored"),
        ("D", 1, "recovered"),
        ("E", 2, "recovered"),
        ("F", 2, "died"),
        ("G", 2, "open"),
        ("H", 2, "open"),
        ("I", 2, "open"),
        ("J", 2, "open"),
    ],
    columns=["spell", "last_month", "status"],
)
follow_up["last_seen"] = follow_up.last_month.map(exits.set_index("month").due)


def continuance(records):
    # Each spell contributes one terminal record to the risk set.
    ids = records.spell.astype("string").str.strip()
    if ids.isna().any() or ids.eq("").any() or not ids.is_unique:
        raise ValueError("Supply one non-empty ID per spell")

    # Censoring occurs after the exits at this assessment.
    statuses = ["recovered", "died", "censored", "open"]
    if records.last_seen.isna().any() or not records.status.isin(statuses).all():
        raise ValueError("Check follow-up dates and outcomes")
    summary = pd.crosstab(records.last_seen, records.status).reindex(
        columns=statuses, fill_value=0
    )

    # C counts as continuing in month one, then leaves observation before
    # month two. Only recovery and death reduce this month's continuance.
    last_observations = summary.sum(axis=1)
    previously_ended = last_observations.cumsum().shift(fill_value=0)
    summary["risk"] = len(records) - previously_ended
    summary["continuing"] = summary.risk - summary.recovered - summary.died
    summary["estimate"] = (summary.continuing / summary.risk).cumprod()
    return summary


miscoded = follow_up.copy()
miscoded.loc[miscoded.spell.eq("C"), "status"] = "recovered"
month_two = exits.loc[exits.month.eq(2), "due"].item()
wrong = continuance(miscoded).at[month_two, "estimate"]
print(f"Incorrect month-two estimate on {month_two.date()}: {wrong:.1%}")
correct = continuance(follow_up)
print("After restoring C's last observed status")
print(correct[["risk", "recovered", "died", "continuing", "estimate"]])

# Isolate two known cash flows. Rates here are effective monthly rates.
timing = pd.DataFrame({"rate": [0.00, 0.01, 0.02]})
timing["asset"] = 1000 / (1 + timing.rate) ** 3
timing["liability"] = 1000 / (1 + timing.rate) ** 5
print("Present values of month-three receipt and month-five payment")
print(timing.round(2))

# Separate annual contracts. The numbers staying are scenario assumptions.
# The last case retains 90 members, as under guaranteed terms, to isolate
# the effect of the revised price on the year-two balance.
annual_claims_per_retained_member = 110
renewal = pd.DataFrame(
    [
        ("guaranteed", 90, 100),
        ("revised", 80, 120),
        ("revised, equal retention", 90, 120),
    ],
    columns=["terms", "retained", "price"],
)
renewal["premium"] = renewal.retained * renewal.price
renewal["claims"] = renewal.retained * annual_claims_per_retained_member
renewal["balance"] = renewal.premium - renewal.claims
print("Year two, from 100 members paying 100 each in year one")
print(renewal.to_string(index=False))
```

**R:**

```{.r #income-duration-r}
library(dplyr)
library(tibble)

# All 100 spells begin on 1 January 2026 among 5,000 people initially in work.
# The first two months are unpaid. There is no benefit after month five.
exposed <- 5000
onsets <- 100
deferred <- 2
benefit <- 1200   # per continuing claim at each eligible month end
interest <- 0.01  # effective monthly rate

# Only recoveries after deferral differ. Both scenarios use the same deaths.
month_ends <- seq(as.Date("2026-02-01"), by = "month", length.out = 5) - 1
schedule <- tribble(
  ~month, ~recovered, ~slower_recovery, ~died,
      1L,         18,               18,     2,
      2L,         18,               18,     2,
      3L,          9,                7,     1,
      4L,          9,                7,     1,
      5L,         18,               14,     2
) |>
  mutate(due = month_ends, .after = month)

exits <- schedule |> select(month, due, recovered, died)

duration <- function(records, rate = interest) {
  # Cumulative exits and discounting must follow the same five months.
  if (!is.numeric(records$month) || length(records$month) != 5 ||
      anyNA(records$month) || !all(records$month == 1:5))
    stop("Supply months 1 to 5 once each in order")
  if (!identical(records$due, month_ends))
    stop("Match each month to its scheduled assessment date")

  # A negative or fractional exit in one category can hide in the total.
  counts <- as.matrix(select(records, recovered, died))
  stopifnot(all(is.finite(counts)), all(counts >= 0), all(counts == floor(counts)))

  # Both kinds of exit occur before payment. Only survivors enter the next month.
  rows <- records |>
    mutate(
      end = onsets - cumsum(recovered + died),
      start = lag(end, default = onsets)
    )
  stopifnot(all(rows$end >= 0))

  # Each month's denominator is the number still disabled at its start.
  # Once the cohort is exhausted, later undefined fractions leave zero unchanged.
  rows |>
    mutate(
      conditional = end / na_if(start, 0),
      from_onset = cumprod(coalesce(conditional, 1))
    ) |>
    mutate(
      payable = if_else(month > deferred, benefit, 0),
      cash = end * payable,
      expected = from_onset * payable,
      pv = expected / (1 + rate)^month
    )
}

base <- duration(exits)
slow <- schedule |>
  select(month, due, recovered = slower_recovery, died) |>
  duration()

cat("Disability spells, exits and total cash by payment date\n")
base |>
  select(due, start, recovered, died, end, cash) |>
  print()
cat("Monthly and cumulative continuance, expected payment and value at onset\n")
base |>
  select(month, conditional, from_onset, expected, pv) |>
  as.data.frame() |>
  print()

# A person initially in work incurs this cost only if a spell begins.
comparison <- bind_rows(base = base, slower = slow, .id = "scenario") |>
  summarise(
    end_counts = paste(end, collapse = ", "),
    per_onset = sum(pv),
    per_exposed = per_onset * onsets / exposed,
    .by = scenario
  )

cat("Month-end counts and costs at onset by recovery assumption\n")
comparison |> as.data.frame() |> print(digits = 7, row.names = FALSE)

# At the end of deferral, only continuing claims share the remaining cash.
# Month three is now one month away.
at_deferral <- base |> filter(month == deferred) |> pull(end)
remaining <- base |>
  filter(month > deferred) |>
  mutate(value_now = cash / (1 + interest)^(month - deferred))
conditional_value <- sum(remaining$value_now) / at_deferral
cat(sprintf("Per continuing claim at end of month two: %.2f\n", conditional_value))

# Separate ten-spell file. C was still disabled when follow-up ended.
# The four open spells remain disabled at the second assessment.
follow_up <- tribble(
  ~spell, ~last_month, ~status,
  "A",             1L, "recovered",
  "B",             1L, "died",
  "C",             1L, "censored",
  "D",             1L, "recovered",
  "E",             2L, "recovered",
  "F",             2L, "died",
  "G",             2L, "open",
  "H",             2L, "open",
  "I",             2L, "open",
  "J",             2L, "open"
) |>
  left_join(select(exits, month, last_seen = due), by = c("last_month" = "month"))

continuance <- function(records) {
  # Each spell contributes one terminal record to the risk set.
  ids <- trimws(as.character(records[["spell"]]))
  if (length(ids) != nrow(records) || anyNA(ids) || any(!nzchar(ids)) ||
      anyDuplicated(ids))
    stop("Supply one non-empty ID per spell")

  statuses <- c("recovered", "died", "censored", "open")
  stopifnot(!anyNA(records$last_seen), all(records$status %in% statuses))

  # Count exits before censoring. Only earlier last observations reduce
  # today's risk set, so C contributes to month one but not month two.
  by_date <- records |>
    summarise(
      recovered = sum(status == "recovered"),
      died = sum(status == "died"),
      censored = sum(status == "censored"),
      open = sum(status == "open"),
      .by = last_seen
    ) |>
    arrange(last_seen)

  by_date |>
    mutate(
      last_records_to_date = cumsum(recovered + died + censored + open),
      risk = nrow(records) - lag(last_records_to_date, default = 0L),
      continuing = risk - recovered - died,
      estimate = cumprod(continuing / risk)
    ) |>
    select(-last_records_to_date)
}

# Closing C's file as a recovery would remove one continuing spell too early.
miscoded <- follow_up |>
  mutate(status = if_else(spell == "C", "recovered", status))
month_two <- exits |> filter(month == 2) |> pull(due)

month_two_estimate <- function(summary) {
  observed <- summary |> filter(last_seen == month_two)
  stopifnot(nrow(observed) == 1)
  observed$estimate
}

wrong <- month_two_estimate(continuance(miscoded))
correct <- continuance(follow_up)

cat(sprintf("Incorrect month-two estimate on %s: %.1f%%\n", month_two, 100 * wrong))
cat("After restoring C's last observed status\n")
correct |>
  select(last_seen, risk, recovered, died, continuing, censored, estimate) |>
  print()

# The estimate assumes those still followed represent C's later experience.

# Separate fixed cash flows of 1,000 each. The receipt precedes the payment,
# so a positive monthly rate discounts the liability for longer.
timing <- tibble(
  rate = c(0, 0.01, 0.02),
  asset = 1000 / (1 + rate)^3,
  liability = 1000 / (1 + rate)^5
)

cat("Values at onset of the month-three receipt and month-five payment\n")
timing |> as.data.frame() |> print(row.names = FALSE)

# Separate annual contracts. Hold expected claims at 110 per retained member.
# Equal retention isolates the price effect. Retention is an assumption.
renewal <- tribble(
  ~terms,                     ~retained, ~price,
  "guaranteed",                      90,    100,
  "revised",                         80,    120,
  "revised, equal retention",        90,    120
) |>
  mutate(
    premium = retained * price,
    claims = retained * 110,
    balance = premium - claims
  )

cat("Year two, from 100 members paying 100 each in year one\n")
print(renewal, width = Inf)
```

### Which Illness Reports Lead to a Lump Sum?

An income protection calculation needs the duration of a spell. For the next policy the question is whether a single qualifying event has occurred. Someone who returns to work quickly can still qualify for the lump sum. Someone unable to work for months could fail the policy's definition of a covered illness.

Use a fictional critical illness policy covering a first heart attack during the year. For this exercise the assessor must confirm both a **biomarker evidence** condition and a **clinical evidence** condition. The file records each decision as met, failed, or awaiting evidence. The policy excludes a chest-pain admission alone without the required evidence. These labels specify the records we will use for a payment decision. They give no medical test for diagnosing a heart attack. For an example of how wording matters, see section 3.2.2 of the [Association of British Insurers' guide to minimum standards for critical illness cover](https://www.abi.org.uk/policy-and-guidance/insurance/health-protection-insurance/protection-insurance/critical-illness-cover), published in 2022 and updated in April 2023.

The contract also requires the member to be alive 30 days after the event. Count elapsed days from the event date, even if the report arrives later. For a qualifying event on day 100 the test is being alive through the end of day 130; a death on that day does not meet this illustrative condition. Once that test is met the right to 50,000 is fixed. For ease of discounting, the insurer pays all such benefits together at year end. A subsequent death does not cancel an established entitlement under these illustrative terms.

Start with 10,000 people covered at the beginning of the year. In the fully observed case, 40 distinct people have a first candidate event on day 100. Thirty satisfy both evidence conditions. The other ten have a confirmed failure of the definition. Of the 30, three die on day 120 and 27 are alive on day 130. Each entrant belongs in exactly one row. The last column shows the payment per person at year end.

| Outcome | People | Payment each |
|---|---:|---:|
| No candidate event | 9,960 | 0 |
| Candidate fails the covered definition | 10 | 0 |
| Meets definition but dies before the survival date | 3 | 0 |
| Meets definition and survives to the required date | 27 | 50,000 |

The 27 payments total 1,350,000. Dividing by all 10,000 entrants gives 135 per entrant at year end. With an assumed effective annual interest rate of 5%, the value at the start of the year is $135 / 1.05 \approx 128.57$ per entrant. We discount for a year because that is when payment falls due. Using day 130 as the payment date would treat the entitlement date as the cash date.

To check the result, follow an entrant through the three decisions. The chance of a candidate event is 40 / 10,000. Among candidates, 30 / 40 meet the definition. Among those meeting it, 27 / 30 satisfy the survival requirement. Multiplying these conditional proportions gives

$$
\frac{40}{10{,}000} \times \frac{30}{40} \times \frac{27}{30}
= \frac{27}{10{,}000}.
$$

Multiplying by the discounted lump sum gives the same cost per entrant. Applying the full lump sum to every candidate would overlook both the coverage test and the survival requirement. Applying the survival proportion a second time to the 27 approved events would understate the cost.

### Duplicate Reports, Missing Evidence, and Changed Terms

For one concrete record, the synthetic file receives two reports about person 4's same event. They have separate report identifiers but agree on the person, event day and evidence.

| Report ID | Person | Event day | Evidence conditions | Alive through day 130? |
|---|---:|---:|---|---|
| 104 | 4 | 100 | Both met | Yes |
| 141 | 4 | 100 | Both met | Yes |

The report IDs are distinct, but the person-and-event key is the same. Treat these rows as one event and one potential payment; check conflicting evidence rather than silently discarding it. In this example, the full register has 41 reports for 40 distinct events. The duplicate does not create an additional qualifying person.


Suppose the hospital and the member each submit a report about the same event. Keep both report identifiers, link them to the same person and event, and record a single benefit decision. Matching on the date alone would merge the separate people in our example, all of whom had an event on day 100. Matching only on the report identifier would allow the second submission to create another payment.

Now set the closed cohort aside. A separate person meets the evidence conditions on day 350. At day 365 only 15 days have passed. Keep the claim pending. If later evidence confirms survival through day 380, the person meets the survival condition. A confirmed death on day 370 would instead end the claim without payment. Identify the contractual payment date for a claim resolved after year end before valuing it. We have specified a common year-end settlement only for the completed example.

**Change one assumption at a time.** First suppose the number of candidate events doubles to 80 out of the same 10,000 entrants. Hold the conditional proportions fixed. We now expect 60 to satisfy the definition and 54 to meet the survival test. The present value per entrant doubles to 257.14. A rise in reports alone would give little reason to adopt this assumption until we had checked for duplicate submissions and changes in reporting practice.

Next restore the original 40 candidates and change the wording instead. Shorten the required survival period to ten days. The three people who died on day 120 were alive on day 110. Under the revised clause all 30 who met the evidence conditions acquire the right to payment. With the same year-end payment date, the value per entrant becomes $30 \times 50{,}000 / (10{,}000 \times 1.05) \approx 142.86$. The entire difference comes from three additional payments. There has been no change in the incidence of illness.

### Does an Illness Payment Reduce Life Cover?

A standalone critical illness contract pays its own benefit. A **rider** is a provision added to another policy. Suppose a life policy promises 100,000 on a covered death while the policy is in force. A member qualifies for the 50,000 illness benefit and receives it before a later covered death. What death benefit remains?

| Arrangement | Illness payment | Remaining death benefit under the arrangement |
|---|---:|---:|
| Standalone critical illness | 50,000 | No death cover in this contract |
| Additional illness rider | 50,000 | 100,000 |
| Accelerated illness rider | 50,000 | 50,000 |

An additional rider leaves the death benefit intact. An accelerated rider brings part of it forward. Paying 50,000 today can still increase the insurer's cost under acceleration because payment happens earlier and a covered death during the term was never certain. To value that rider, we would need to follow the same person's illness, subsequent survival, death, and remaining cover. Adding the standalone illness cost to an unchanged life benefit would count a promise the accelerated policy no longer makes.

The [life insurance primer](../primer_actuarial_life_insurance/primer_actuarial_life_insurance.html#from-a-life-insurance-promise-to-a-premium) develops the underlying death benefit and its timing. For the next health product, the question changes again. A person may need help with everyday activities, recover some independence, and later need care again. A single first-event payment cannot capture that sequence.

### Reproducing the Illness Decision

The separate standalone scripts classify unique people, distinguish pending records from the closed cohort and compare the benefit arrangements. Preserve the year-end extract as it was known then; retain later observations separately. Replacing an earlier survival observation with a later one in a single overwritten field loses information needed to reconstruct the earlier decision. The medical evidence flags are artificial categories: they are not criteria for diagnosing an illness or wording for a real contract. Check the boundary on the survival date before changing the delay.

**Python:**

```{.python #illness-events-python}
import math

import pandas as pd

entrants = pd.DataFrame({"person": range(1, 10001)})
lump_sum = 50000
interest = 0.05  # Annual rate for payment at year end.

# These flags record synthetic assessor decisions about the policy criteria.
# No diagnostic tests are performed. Of 40 initial reports, the first 35
# meet the clinical criterion and the first 30 meet both criteria.
reports = pd.DataFrame({
    "person": range(1, 41),
    "report": range(101, 141),
    "event_day": 100,
})
reports["clinical"] = reports.person.le(35)
reports["biomarker"] = reports.person.le(30)

# Three of those meeting both criteria die before day 130. The others
# have an observation of survival through the 30-day test.
early = reports.person.le(3)
reports["last_alive"] = 130
reports.loc[early, "last_alive"] = 119
reports["death_day"] = float("nan")
reports.loc[early, "death_day"] = 120

# Retain both reports in the register. Collapse only after checking agreement.
repeat = reports.loc[reports.person.eq(4)].assign(report=141)
register = pd.concat([reports, repeat], ignore_index=True)
key = ["person", "event_day"]
evidence = ["clinical", "biomarker", "last_alive", "death_day"]
assert register.report.is_unique
assert register.groupby(key)[evidence].nunique(dropna=False).le(1).all().all()
events = register.drop_duplicates(key)
print("Reports and unique events:", len(register), len(events))


def classify(records, days):
    if pd.isna(days) or not math.isfinite(days) or days < 0 or days % 1:
        raise ValueError("Survival days must be a non-negative whole number")
    result = records.copy()

    # Use one nullable representation for absent life and death observations.
    dates = result[["event_day", "last_alive", "death_day"]].astype("Float64")
    valid_days = dates.ge(0) & dates.mod(1).eq(0)
    if dates.event_day.isna().any() or not valid_days.all().all():
        raise ValueError("Expected non-negative whole days and a known event date")

    before_event = dates.last_alive.lt(dates.event_day) | dates.death_day.lt(dates.event_day)
    alive_after_death = dates.last_alive.ge(dates.death_day)
    if before_event.fillna(False).any() or alive_after_death.fillna(False).any():
        raise ValueError("Inconsistent event, life or death dates")

    # Both assessments must pass. An unresolved flag can leave the case pending.
    definition = result.clinical.astype("boolean") & result.biomarker.astype("boolean")

    # Death on the test day fails the clause. Missing death evidence alone
    # cannot establish survival through that day.
    result["test_day"] = result.event_day + days
    early_death = dates.death_day.le(result.test_day).fillna(False)
    survived = (
        dates.last_alive.ge(result.test_day) | dates.death_day.gt(result.test_day)
    ).fillna(False)

    # A definite failure settles the case even if other evidence is missing.
    # If both tests fail, report the failure to meet the definition.
    result["decision"] = "pending"
    result.loc[early_death, "decision"] = "survival failed"
    result.loc[~definition, "decision"] = "definition failed"
    result.loc[definition & survived & ~early_death, "decision"] = "payable"
    return result


# The closed cohort contains at most one first event per entrant.
def closed_year(days, candidates=None):
    if candidates is None:
        candidates = events

    # A left join alone would silently discard an unrecognised person.
    if entrants.person.isna().any() or not entrants.person.is_unique:
        raise ValueError("Check entrant IDs")
    if not candidates.person.isin(entrants.person).all():
        raise ValueError("Reconcile unmatched events before assigning no event")

    # The year-end ledger can use only survival evidence through day 365.
    year_end = 365
    known = candidates.copy()
    for field in ["last_alive", "death_day"]:
        known[field] = known[field].where(known[field].le(year_end))
    decisions = classify(known, days)
    outside = ~decisions.event_day.between(1, year_end)
    decisions.loc[outside, "decision"] = "outside cover"

    # Include everyone in the cost denominator, including those without events.
    ledger = entrants.merge(decisions, on="person", how="left", validate="one_to_one")
    ledger["decision"] = ledger.decision.fillna("no event")
    ledger["cash"] = ledger.decision.eq("payable") * lump_sum
    return ledger


base = closed_year(30)
assert not base.decision.eq("pending").any()
print("Year-end result by outcome")
print(base.groupby("decision").agg(people=("person", "size"), cash=("cash", "sum")))

# Change the clause separately from the incidence assumption.
short = closed_year(10)
assert not short.decision.eq("pending").any()
for days, ledger in [(30, base), (10, short)]:
    cost = ledger.cash.mean() / (1 + interest)
    print(f"{days}-day survival: {ledger.cash.sum():,.0f} paid, {cost:.2f} per entrant")

# Keep the observed definition and survival proportions when incidence doubles.
# Events outside the policy year do not belong to this year's incidence.
observed = base.decision
candidate_count = observed.isin(["definition failed", "survival failed", "payable"]).sum()
covered_count = observed.isin(["survival failed", "payable"]).sum()
qualifying_count = observed.eq("payable").sum()
assert candidate_count > 0 and covered_count > 0

candidates = 2 * candidate_count
definition_rate = covered_count / candidate_count
survival_rate = qualifying_count / covered_count
covered = candidates * definition_rate
qualifying = covered * survival_rate
higher_cost = qualifying * lump_sum / len(entrants) / (1 + interest)
print(f"Double incidence: {covered:g} meet definition, {qualifying:g} qualify")
print(f"Discounted cost per entrant: {higher_cost:.2f}")

# One event on day 350. At year end only 15 days have elapsed. The other
# rows show alternative later observations, with no assumed payment date.
late = pd.DataFrame(
    [(365, None), (380, None), (369, 370)],
    columns=["last_alive", "death_day"],
).assign(person="L", event_day=350, clinical=True, biomarker=True)
updates = classify(late, 30)
print("One pending record and two possible resolutions")
columns = ["person", "last_alive", "death_day", "test_day", "decision"]
print(updates[columns].to_string(index=False, na_rep="-"))

# Only the accelerated rider uses part of a separate death benefit.
cover = pd.DataFrame(
    [
        ("standalone", lump_sum, 0),
        ("additional", lump_sum, 100000),
        ("accelerated", lump_sum, 100000),
    ],
    columns=["arrangement", "illness", "death_cover"],
)
used = cover.illness.where(cover.arrangement.eq("accelerated"), 0)
cover["remaining"] = cover.death_cover - used
print("Death cover remaining after payment of the illness benefit")
print(cover.to_string(index=False))
```

**R:**

```{.r #illness-events-r}
library(dplyr)
library(tibble)

# One first event at most per entrant. Entitlement depends on survival,
# but all completed claims in this example are paid at year end.
entrants <- tibble(person = 1:10000)
lump_sum <- 50000
interest <- 0.05  # effective annual rate

# Forty candidate events occur on day 100. The evidence flags are synthetic;
# both must pass. The first 30 meet the definition, and three die on day 120.
reports <- tibble(
  person = 1:40,
  report = 101:140,
  event_day = 100,
  clinical = person <= 35,
  biomarker = person <= 30,
  last_alive = if_else(person <= 3, 119, 130),
  death_day = if_else(person <= 3, 120, NA_real_)
)

# Person 4 has two report IDs for the same event. Keep both in the register.
# If their evidence disagrees, the duplicate person check stops the calculation.
duplicate <- reports |> filter(person == 4) |> mutate(report = 141)
register <- bind_rows(reports, duplicate)
events <- register |> select(-report) |> distinct()
stopifnot(!anyDuplicated(register$report), !anyDuplicated(events$person))

cat("Reports and unique events:", nrow(register), nrow(events), "\n")

classify <- function(records, days) {
  # Measure elapsed whole days from the event, never from the report.
  stopifnot(
    length(days) == 1, is.finite(days), days >= 0, days == floor(days),
    !anyNA(records$event_day)
  )
  dates <- as.matrix(select(records, event_day, last_alive, death_day))
  stopifnot(all(is.na(dates) | (is.finite(dates) & dates >= 0 & dates == floor(dates))))

  before_event <- records$last_alive < records$event_day |
    records$death_day < records$event_day
  alive_after_death <- records$last_alive >= records$death_day
  stopifnot(!any(before_event, na.rm = TRUE), !any(alive_after_death, na.rm = TRUE))

  # The member must be alive through the end of the test day.
  # Missing evidence leaves the decision pending unless a condition has failed.
  records |>
    mutate(
      test_day = event_day + days,
      decision = case_when(
        !clinical | !biomarker ~ "definition failed",
        death_day <= test_day ~ "survival failed",
        is.na(clinical) | is.na(biomarker) ~ "pending",
        # A confirmed later death also establishes survival through the test day.
        last_alive >= test_day | death_day > test_day ~ "payable",
        .default = "pending"
      )
    )
}

closed_year <- function(days, candidates = events) {
  # A left join alone would silently discard an unrecognised person.
  stopifnot(!anyNA(entrants$person), !anyDuplicated(entrants$person))
  unmatched <- anti_join(candidates, entrants, by = "person", na_matches = "never")
  if (nrow(unmatched) > 0)
    stop("Reconcile unmatched events before assigning no event")

  # The year-end ledger can use only survival evidence through day 365.
  year_end <- 365
  known <- candidates |>
    mutate(across(c(last_alive, death_day), ~ if_else(.x <= year_end, .x, NA_real_)))
  decisions <- classify(known, days) |>
    mutate(decision = if_else(between(event_day, 1, year_end), decision, "outside cover"))

  # Include people without an event in the cost per entrant.
  entrants |>
    left_join(decisions, by = "person", relationship = "one-to-one") |>
    mutate(
      decision = coalesce(decision, "no event"),
      cash = if_else(decision == "payable", lump_sum, 0)
    )
}

# Keep the same events and shorten only the survival requirement.
base <- closed_year(30)
short <- closed_year(10)
stopifnot(!any(base$decision == "pending"), !any(short$decision == "pending"))

outcomes <- base |>
  summarise(people = n(), paid = sum(cash), .by = decision)
cat("Year-end payments under the 30-day clause\n")
print(outcomes)

# Discount from the common payment date, even for earlier entitlements.
valuation <- bind_rows(standard = base, shorter = short, .id = "terms") |>
  summarise(
    paid = sum(cash),
    cost_per_entrant = mean(cash) / (1 + interest),
    .by = terms
  )

cat("Total year-end cash and value per entrant for 30-day and 10-day terms\n")
valuation |> as.data.frame() |> print(row.names = FALSE)

# Double the event count in the same cohort under the original 30-day clause.
# Keep both conditional proportions fixed, using people from the base ledger.
event_composition <- function(ledger) {
  # Exclude events outside the policy year from the observed incidence.
  counts <- ledger |>
    filter(decision %in% c("definition failed", "survival failed", "payable")) |>
    summarise(
      candidates = n(),
      covered = sum(decision %in% c("survival failed", "payable")),
      qualifying = sum(decision == "payable")
    )

  # These observed proportions are undefined without candidates or covered cases.
  stopifnot(counts$candidates > 0, counts$covered > 0)
  counts |>
    mutate(
      definition_rate = covered / candidates,
      survival_rate = qualifying / covered
    )
}

event_mix <- event_composition(base)

higher <- event_mix |>
  transmute(
    candidates = 2 * candidates,
    covered = candidates * definition_rate,
    qualifying = covered * survival_rate,
    cost_per_entrant = qualifying * lump_sum / nrow(entrants) / (1 + interest)
  )

cat("Double incidence with the original 30-day terms\n")
higher |> as.data.frame() |> print(row.names = FALSE)

# One separate event on day 350. Keep the year-end record and consider
# two alternative updates. A later payment would need its own settlement date.
late <- tribble(
  ~last_alive, ~death_day,
          365,   NA_real_,
          380,   NA_real_,
          369,        370
) |>
  mutate(person = "L", event_day = 350, clinical = TRUE, biomarker = TRUE, .before = 1)

updates <- classify(late, 30)
cat("Year-end evidence and two possible later outcomes for person L\n")
updates |>
  select(person, last_alive, death_day, test_day, decision) |>
  print()

# A standalone policy has no death benefit. Only an accelerated rider
# reduces the death benefit by the amount paid for illness.
cover <- tribble(
  ~arrangement,  ~death_cover,
  "standalone",             0,
  "additional",        100000,
  "accelerated",       100000
) |>
  mutate(
    illness = lump_sum,
    remaining = death_cover - if_else(arrangement == "accelerated", illness, 0)
  ) |>
  relocate(illness, .after = arrangement)

cat("Death cover remaining after payment of the illness benefit\n")
print(cover)
```

## Long-Term Care and Longer Promises

Suppose a member needs help with bathing and dressing at the end of the first year. A year later the member can dress unaided. At the third assessment the member needs help with both activities again. Which invoices will the insurer pay?

The answer depends on what the policy asks at each assessment. A critical illness policy might pay once when a covered diagnosis meets its conditions. Here the insurer must decide afresh each year whether the member qualifies and how much of the bill to reimburse.

### What Counts as a Need for Care?

Our illustrative policy covers three years. At each year end an assessor records whether the member can bathe and dress without another person's physical help. The policy requires inability to perform at least two of these activities unaided. Since it names only bathing and dressing, both must meet that test. This is a stipulated contract, with no separate waiting period or minimum duration of need.

For a living member, the assessment determines whether the insurer will consider the invoice. The table shows how the same need for help with bathing can lead to different decisions.

| Can bathe unaided? | Can dress unaided? | Assessment | Invoice eligible? |
|---|---|---|---|
| No | Yes | Help needed with one activity | No |
| No | No | Help needed with both activities | Yes |
| No | Unknown | Evidence incomplete | Await evidence |

An empty field for dressing leaves the decision open. Obtain the dated assessment before classifying the member. For payment, check that the invoice belongs to the same member and year and covers the agreed care. We assume complete assessments and valid invoices for all qualifying members in the projection.

We use three **states** to describe the member at an assessment. *Independent* means alive and below the policy threshold. It includes the person who needs help with bathing alone. *Care* means alive and meeting the threshold. *Dead* means the member has died by the assessment date. The last state ends eligibility for any further payment under these terms.

The member in the opening example moves from care to independent and back to care. The second assessment stops payment for that year. The third allows a new payment. To value the policy at entry, we need to allow for this path and all the others the contract permits.

### How Members Move Between States

Start with everyone independent at entry. At each anniversary, first establish the new state, then settle the invoice due at that date. A **transition** describes the change from one assessment to the next, including the possibility of staying in the same state.

The diagram shows the possible moves. The two living states allow movement in both directions. Each also allows death, and each state can persist to the next assessment.

```text
Independent  ── qualifies ──────►  Care
Independent  ◄─ recovers ────────  Care
      │                              │
      └────────────► Dead ◄──────────┘
```

In this model, *recovery* means falling below the benefit threshold. We assume the member's current state supplies all the history we need for the next projection step. Someone newly in care and someone who has qualified for several years therefore face the same annual probabilities. We also hold those probabilities fixed across the three years.

The **transition matrix** is a table of conditional probabilities. Read across the row for the starting state to find the probabilities of the three possible destinations one year later.

| Starting state | Independent next year | Care next year | Dead next year |
|---|---:|---:|---:|
| Independent | 0.85 | 0.10 | 0.05 |
| Care | 0.20 | 0.60 | 0.20 |
| Dead | 0 | 0 | 1 |

For a member starting in care, the probability of still qualifying at the next assessment is 0.60. Of the remaining probability, 0.20 goes to recovery and 0.20 to death. These are mutually exclusive outcomes at the assessment. Every entry must be between zero and one, and the entries in each row must sum to one because every member has exactly one destination.

The death row has a further restriction. Anyone already dead must remain in that state. We call such a state **absorbing**. A row can sum to one and still violate the model. For example, assigning everyone in care to care again would rule out both recovery and death for those members. Check the destinations against the intended assumptions as well as checking the arithmetic.

### Who Qualifies at Each Anniversary?

The **occupancy** of a state is the probability that an original entrant is in that state on a particular date. We keep the original entrants as the denominator throughout, including those who have died. The first anniversary distribution is the independent row of the matrix because everyone starts there.

At the second anniversary, two groups can qualify. Among the 0.85 who were independent at the first assessment, a proportion of 0.10 now qualifies. Among the 0.10 who were in care, a proportion of 0.60 qualifies again. The two contributions come from disjoint groups, so we add them.

$$
0.85 \times 0.10 + 0.10 \times 0.60 = 0.085 + 0.060 = 0.145.
$$

The second contribution is the probability of qualifying at both dates. Counting only that group would miss everyone first qualifying at the second assessment. For the independent column, add those who remain independent and those who recover. For the death column, carry forward earlier deaths and add deaths from both living states.

Write the three occupancies after year $t$ as a row $p_t$ in independent, care, dead order. With $P$ denoting the transition matrix, the calculation for all three destinations is

$$
p_{t+1} = p_t P, \qquad p_0 = (1, 0, 0).
$$

For each destination, multiply the three entries of the current row by the corresponding entries down that destination's column and add. Repeating this operation gives the following probabilities per original entrant.

| Assessment | Independent | Care | Dead |
|---|---:|---:|---:|
| Entry | 1 | 0 | 0 |
| End of year 1 | 0.85 | 0.10 | 0.05 |
| End of year 2 | 0.7425 | 0.145 | 0.1125 |
| End of year 3 | 0.660125 | 0.16125 | 0.178625 |

Each row totals one. The death probability rises because the column includes every earlier death. The care probability rises here even though some members leave care, because the new arrivals outweigh the departures.

We can check the final care probability by listing the paths that end in care. Multiply successive conditional probabilities along each path. The path in the opening example has probability $0.10 \times 0.20 \times 0.10 = 0.002$.

The four possible paths below all begin with an independent entrant. Any path involving death before the third assessment has zero probability of ending in care.

| Year 1 | Year 2 | Year 3 | Path probability |
|---|---|---|---:|
| Independent | Independent | Care | 0.07225 |
| Independent | Care | Care | 0.051 |
| Care | Independent | Care | 0.002 |
| Care | Care | Care | 0.036 |

Their sum is 0.16125, as in the occupancy table. The path check also tells us what an occupancy alone cannot. A member in care at year three could be receiving a first payment, a second payment after recovery, or a third consecutive payment.

### An Annual Cap and the Value at Entry

Assume the eligible invoice is 18,000 at the end of year one and grows by 10% each year. This is a calendar schedule for the whole cohort. A member first qualifying in year three faces the same invoice as someone who qualified in both earlier years.

The insurer reimburses the invoice up to 20,000 each year. Take the smaller of the invoice and the cap for a qualifying member, then multiply by the probability of care. Applying the cap to the expected invoice across all entrants would hide the shortfall for those actually receiving care.

The insurer pays at each anniversary. At an annual discount rate of 5%, divide a payment due after $t$ years by $1.05^t$ to express its value at entry. The table shows the amounts conditional on qualifying and the expected amounts per entrant.

| Year end | Eligible invoice | Payment if in care | Probability of care | Expected payment | Value at entry |
|---|---:|---:|---:|---:|---:|
| 1 | 18,000 | 18,000 | 0.10 | 1,800 | 1,714.29 |
| 2 | 19,800 | 19,800 | 0.145 | 2,871 | 2,604.08 |
| 3 | 21,780 | 20,000 | 0.16125 | 3,225 | 2,785.88 |

The third invoice exceeds the cap by 1,780. The member bears that amount under our assumptions. The insurer's expected payment is $0.16125 \times 20{,}000 = 3{,}225$. Its value at entry is $3{,}225 / 1.05^3$. Summing the three unrounded values gives **7,104.24 per entrant**. Rounding each row before adding would give a cent more.

The member in the opening example receives 18,000 in year one, nothing in year two and 20,000 in year three. The annual cap resets even after a payment. With a single lifetime limit of 20,000, only 2,000 would remain for the third invoice. To value that alternative we would have to track the unused limit alongside the care state.

### What If Recovery Becomes Less Likely?

Suppose the probability of recovery from care falls from 0.20 to 0.10. A proposed replacement row of $(0.10, 0.60, 0.20)$ sums to 0.90. Reject it before projecting any payments. Otherwise one tenth of the probability starting in care would simply disappear at the next assessment.

The intended change is that more members remain in care, with the probability of death from care unchanged. Move the missing 0.10 to the care column. The corrected row is $(0.10, 0.70, 0.20)$. Dividing every entry of the deficient row by 0.90 would also change the death probability.

Try the projection again from entry. The first year is unchanged because everyone starts independent. In year two the care probability is $0.85 \times 0.10 + 0.10 \times 0.70 = 0.155$. For year three, use the revised year-two distribution, including the smaller proportion who recovered.

The table keeps the invoices, annual cap and discount rate fixed so that the difference comes from the changed transition probabilities.

| Year end | Independent | Care | Dead | Expected payment | Value at entry |
|---|---:|---:|---:|---:|---:|
| 1 | 0.85 | 0.10 | 0.05 | 1,800 | 1,714.29 |
| 2 | 0.7325 | 0.155 | 0.1125 | 3,069 | 2,783.67 |
| 3 | 0.638125 | 0.18175 | 0.180125 | 3,635 | 3,140.05 |

The revised value is **7,638.01 per entrant**, an increase of 533.77. The year-three payment rises by 410 despite the cap because more people qualify. The probability of death by year three also rises slightly. More members start that year in care, where the assumed probability of death is higher than in the independent state.

To check the sensitivity, return to the four paths ending in care. The recovery and return path now has probability $0.10 \times 0.10 \times 0.10 = 0.001$. The path with three successive care assessments rises to $0.10 \times 0.70 \times 0.70 = 0.049$. Combining all four gives 0.18175. A check on the whole value can weight each path's discounted payments by its probability, including paths that end outside care after earlier payments.

When does the change in recovery first affect the number of people qualifying for care? Compare the share of the original entrants in care at each anniversary, keeping those who have died in the denominator.

![Both scenarios start with 10% in care at year one. Slower recovery raises the share in care by one percentage point in year two and 2.05 percentage points in year three.](figures/care_occupancy.png)

The table compares the same two projections. The final column subtracts the base percentage from the percentage under slower recovery.

| Year end | Base | Slower recovery | Difference in percentage points |
|---|---:|---:|---:|
| 1 | 10% | 10% | 0.00 |
| 2 | 14.5% | 15.5% | 1.00 |
| 3 | 16.125% | 18.175% | 2.05 |

Everyone starts independent, so nobody can recover from care during the first step of this model. By the second step some members are already in care. More of them continue to qualify when recovery is less likely. The widening gap follows from these synthetic transition probabilities and annual assessments. It tells us nothing about how many people needed help between assessments.

### What the Three-Year Value Leaves Out

The assessment dates matter. Someone who needs help with both activities between anniversaries and recovers before the next assessment can receive nothing here. A policy paying for each eligible month would require information about when care began and ended. An income protection calculation for one disability spell can stop at recovery. This care policy allows a later return, so we keep tracking the member.

Before using experience to select probabilities, compare the policy definitions, assessment dates and reasons for claim closure. A claim can end when the benefit limit is exhausted even though the member still needs care. The [Society of Actuaries' 2017 guidance on long-term care experience tables](https://www.soa.org/globalassets/assets/Files/Research/Exp-Study/2017-caveats-ltc-basic-tables.pdf) explains how its historical study distinguished exhaustion from recovery and death. It also cautions against applying the study's experience to other portfolios without checking comparability.

The probabilities and invoice increases here are assumptions. We have omitted lapses, expenses and any benefit after the third anniversary. A longer promise would require evidence about how needs change with age and time in care, how often members use the available benefit, and how the cap changes over time. The three-year result values the specified payments alone.

```{=latex}
\clearpage
```

### Monitoring Different Kinds of Experience

A claims ratio is useful only when its denominator and question are clear. A health insurer with several products needs to monitor different events as well as money. The comparisons below use matched periods and groups; investigate each signal before changing an assumption.

| Experience | Denominator and signal | A competing explanation | Possible response |
|---|---|---|---|
| Morbidity or disability onset | New qualifying spells per exposed person-time, compared with the pricing basis. | A definition or reporting process changed, or a new occupation group joined. | Check eligibility and exposure, then assess whether incidence assumptions need changing. |
| Recovery and death during a spell | Exits by cause per time or number at risk at each duration. | Follow-up ended early, or the mix of claim durations changed. | Investigate censoring and compare duration-matched cohorts before changing continuation. |
| Lapse or non-renewal | Policies ending or not renewing divided by the appropriate in-force or renewal opportunities. | A group contract ended or an administrative change removed records. | Reconcile policy movements and test the retained mix. |
| Expenses | Acquisition or maintenance cost per appropriate policy, claim or unit of premium. | A one-off systems cost or an increase in complex claims. | Separate fixed, variable and exceptional costs before revising the loading. |
| Investment | Returns and cash receipts relative to the assets and period actually held. | A cash flow, valuation change or credit event affects the comparison. | Reconcile holdings and cash flows, then reassess timing and risk rather than applying a headline return to every liability. |

The earlier disability incidence was a probability for one stipulated onset opportunity among people initially in work. It is not automatically comparable with a rate per person-year in this table. Convert or model the timing and match the populations before comparing them. Likewise, death during an active disability spell uses a different at-risk group from mortality across all insured members.

A small cohort can produce a large percentage change by chance. Matching the population, time period and definition is a prerequisite for interpreting the signal; none of these ratios proves a cause on its own. The medical case's fixed-exposure bridge explains claims and expenses only. It is not a complete analysis of surplus across all these sources.

### Reproducing the Care-State Projection

The standalone scripts validate the transition matrix, project state occupancy and calculate the dated benefit at each anniversary. They also enumerate distinct paths as an independent check and reject invalid transition rows. The model uses stipulated probabilities and costs; it does not estimate a real person's need for care.

**Python:**

```{.python #care-states-python}
from itertools import product
from math import isclose, isfinite
from numbers import Real

import pandas as pd

# Both activities must require help to trigger care. Missing evidence
# postpones the decision even when help with bathing is established.
assessments = pd.DataFrame(
    [(False, True), (False, False), (False, None)],
    columns=["bath_unaided", "dress_unaided"],
)


def assess(row):
    # Member IDs and other administrative fields are not assessment evidence.
    activities = row[["bath_unaided", "dress_unaided"]]
    if activities.isna().any():
        return "await evidence"
    return "care" if not activities.any() else "independent"


assessments["decision"] = assessments.apply(assess, axis=1)
print("Illustrative assessments of living members")
print(assessments.to_string(index=False))

# Each row starts in one state. Columns describe the next anniversary.
# Each year the same probabilities apply to everyone in the same current state.
states = ["independent", "care", "dead"]
base = pd.DataFrame.from_dict(
    {
        "independent": [0.85, 0.10, 0.05],
        "care": [0.20, 0.60, 0.20],
        "dead": [0, 0, 1],
    },
    orient="index",
    columns=states,
)

# The first year's invoice grows annually. The annual limit stays fixed.
invoice = 18000
growth = 0.10
annual_cap = 20000
interest = 0.05


def validate(matrix):
    if list(matrix.index) != states or list(matrix.columns) != states:
        raise ValueError("Use independent, care, dead in both dimensions")

    # Nullable comparisons can omit missing entries when reduced with all().
    if matrix.isna().any().any() or not matrix.dtypes.map(
        pd.api.types.is_numeric_dtype
    ).all():
        raise ValueError("All transition probabilities must be present and numeric")
    if not ((matrix >= 0) & (matrix <= 1)).all().all():
        raise ValueError("An entry is outside [0, 1]")
    if (matrix.sum(axis=1) - 1).abs().max() > 1e-12:
        raise ValueError("Each row must sum to one")
    if matrix.loc["dead"].tolist() != [0, 0, 1]:
        raise ValueError("Death must be absorbing")
    if matrix.at["care", "independent"] == 0 or matrix.at["care", "dead"] == 0:
        raise ValueError("This model requires recovery and death from care")


def project(matrix, cap=None):
    validate(matrix)
    if cap is None:
        cap = annual_cap
    if not isinstance(cap, Real) or not isfinite(cap) or cap < 0:
        raise ValueError("The annual cap must be finite and non-negative")

    # Every entrant starts independent. Propagate the full distribution
    # so that recovery and later re-entry both contribute to occupancy.
    current = pd.Series({"independent": 1.0, "care": 0.0, "dead": 0.0})
    rows = []
    for year in range(1, 4):
        current = current @ matrix

        # Each year has a fresh limit. Cap a claimant's bill before
        # weighting by the chance of being in care at the anniversary.
        bill = invoice * (1 + growth) ** (year - 1)
        eligible = min(bill, cap)
        expected = current["care"] * eligible
        rows.append({
            "year": year,
            **current.to_dict(),
            "invoice": bill,
            "capped": eligible,
            "expected": expected,
            "pv": expected / (1 + interest) ** year,
        })
    return pd.DataFrame(rows)


def change_care(row):
    # Reject scalar broadcasting and mislabelled replacement probabilities.
    if not isinstance(row, (list, tuple, pd.Series)) or len(row) != len(states):
        raise ValueError("Supply one probability per destination")
    if isinstance(row, pd.Series) and list(row.index) != states:
        raise ValueError("Use independent, care, dead for the replacement row")
    alternative = base.copy()
    alternative.loc["care"] = row
    return alternative


# Both errors must stop valuation. The second row still sums to one.
for row in [[0.10, 0.60, 0.20], [0, 1, 0]]:
    try:
        project(change_care(row))
    except ValueError as error:
        print("Rejected", row, "-", error)
    else:
        raise AssertionError("Invalid care row accepted")

# Reassign the missing probability to persistence, leaving deaths unchanged.
slow = change_care([0.10, 0.70, 0.20])
ordinary = project(base)
revised = project(slow)
for name, table in [("Base", ordinary), ("Lower recovery", revised)]:
    print(name, "year-end occupancy, cash and value per original entrant")
    print(table.to_string(index=False, formatters={"pv": "{:,.2f}".format}))
    print(f"Present value at entry: {table.pv.sum():,.2f}")
print(f"Increase from lower recovery: {revised.pv.sum() - ordinary.pv.sum():,.2f}")


# Independent check. Enumerate every sequence of three year-end states.
def enumerate_paths(matrix):
    capped_by_year = {1: 18000, 2: 19800, 3: 20000}
    rows = []
    for path in product(states, repeat=3):
        start, probability, value = "independent", 1.0, 0.0
        for year, end in enumerate(path, start=1):
            probability *= matrix.at[start, end]
            if end == "care":
                # Hand-capped invoices use calendar year, even after re-entry.
                value += capped_by_year[year] / 1.05 ** year
            start = end
        rows.append((*path, probability, value))
    return pd.DataFrame(rows, columns=["year1", "year2", "year3", "probability", "pv"])


for name, matrix in [("Base", base), ("Lower recovery", slow)]:
    paths = enumerate_paths(matrix)
    final_care = paths.loc[paths.year3.eq("care") & paths.probability.gt(0)]
    print(name, "paths ending in care and their values before weighting")
    print(final_care.to_string(index=False))

    # Earlier years can pay even if the member ends outside care.
    print(f"All paths weighted: {paths.probability.dot(paths.pv):,.2f}")
```

**R:**

```{.r #care-states-r}
library(dplyr)
library(tidyr)
library(tibble)

# A living member qualifies only if both activities require help.
# An unknown answer leaves the assessment open.
assess <- function(records) {
  # Only the named activities supply evidence, even if IDs are present.
  records |>
    select(bath_unaided, dress_unaided) |>
    mutate(
      decision = case_when(
        is.na(bath_unaided) | is.na(dress_unaided) ~ "await evidence",
        !bath_unaided & !dress_unaided ~ "care",
        .default = "independent"
      )
    ) |>
    pull(decision)
}

assessments <- tribble(
  ~bath_unaided, ~dress_unaided,
  FALSE,         TRUE,
  FALSE,         FALSE,
  FALSE,         NA
)
assessments$decision <- assess(assessments)

cat("Illustrative assessments of living members\n")
print(assessments)

# Use the same one-year probabilities at each anniversary. Only the current
# state matters, so the model ignores time already spent in care.
states <- c("independent", "care", "dead")
base <- rbind(
  # From          To independent, care, dead
  independent = c(          0.85, 0.10, 0.05),
  care        = c(          0.20, 0.60, 0.20),
  dead        = c(          0.00, 0.00, 1.00)
)
colnames(base) <- states

# The invoice grows by calendar year. Each anniversary has its own cap.
invoice <- 18000  # year-one bill for a qualifying member
growth <- 0.10    # annual invoice increase
annual_cap <- 20000
interest <- 0.05  # effective annual rate

validate <- function(transitions) {
  # Multiplication pairs the current proportions with rows in state order.
  if (!identical(rownames(transitions), states) ||
      !identical(colnames(transitions), states))
    stop("Use independent, care, dead in both dimensions")
  if (!is.numeric(transitions) || anyNA(transitions))
    stop("All transition probabilities must be present and numeric")
  if (any(transitions < 0 | transitions > 1))
    stop("An entry is outside [0, 1]")
  if (any(abs(rowSums(transitions) - 1) > 1e-12))
    stop("Each row must sum to one")

  # A row can sum to one while allowing a return from death or ruling out recovery.
  if (any(transitions["dead", ] != c(0, 0, 1)))
    stop("Death must be absorbing")
  if (any(transitions["care", c("independent", "dead")] == 0))
    stop("This model requires recovery and death from care")
}

project <- function(transitions, cap = annual_cap) {
  validate(transitions)
  if (!is.numeric(cap) || length(cap) != 1 || !is.finite(cap) || cap < 0)
    stop("The annual cap must be finite and non-negative")

  # All entrants start independent. Each anniversary inherits the full
  # distribution from the last one, including members who could return to care.
  current <- c(independent = 1, care = 0, dead = 0)
  occupancy <- matrix(0, nrow = 3, ncol = 3, dimnames = list(NULL, states))
  for (year in 1:3) {
    current <- current %*% transitions
    occupancy[year, ] <- current
  }

  # Apply the cap to each qualifying invoice before averaging over all entrants.
  # Payment follows the assessment, so discount back by the full number of years.
  as_tibble(occupancy) |>
    mutate(
      year = row_number(),
      bill = invoice * (1 + growth)^(year - 1),
      capped = pmin(bill, cap),
      expected = care * capped,
      pv = expected / (1 + interest)^year
    ) |>
    relocate(year)
}

change_care <- function(row) {
  # Reject vector recycling and mislabelled replacement probabilities.
  if (!is.numeric(row) || !is.null(dim(row)) || length(row) != length(states))
    stop("Supply one probability per destination")
  if (!is.null(names(row)) && !identical(names(row), states))
    stop("Use independent, care, dead for the replacement row")
  alternative <- base
  alternative["care", ] <- row
  alternative
}

# Reducing recovery alone loses probability. Assigning everyone to care
# preserves the total but removes both recovery and death.
for (row in list(c(0.10, 0.60, 0.20), c(0, 1, 0))) {
  result <- tryCatch(project(change_care(row)), error = identity)
  stopifnot(inherits(result, "error"))
  cat("Rejected", row, "-", conditionMessage(result), "\n")
}

# Move ten percentage points from recovery to continued care.
# Death and all transitions from independence stay unchanged.
slow <- change_care(c(independent = 0.10, care = 0.70, dead = 0.20))
ordinary <- project(base)
revised <- project(slow)
results <- bind_rows(base = ordinary, lower_recovery = revised, .id = "scenario")

cat("Year-end occupancy, cash and present value per original entrant\n")
results |>
  mutate(pv = sprintf("%.2f", pv)) |>
  as.data.frame() |>
  print(row.names = FALSE, width = 110)

# Sum before rounding. Only the three anniversary payments are valued.
cat("Present value at entry by scenario\n")
results |>
  summarise(value = sprintf("%.2f", sum(pv)), .by = scenario) |>
  as.data.frame() |>
  print(row.names = FALSE)
cat(sprintf("Increase from lower recovery: %.2f\n", sum(revised$pv - ordinary$pv)))

# Check the projection by enumerating each three-year path. Multiply the
# probabilities of successive moves and value only the years spent in care
# at assessment. The capped payments are calculated separately by hand.
enumerate_paths <- function(transitions) {
  expand_grid(year1 = states, year2 = states, year3 = states) |>
    mutate(
      probability = transitions["independent", year1] *
        transitions[cbind(year1, year2)] * transitions[cbind(year2, year3)],
      pv = (year1 == "care") * 18000 / 1.05 +
        (year2 == "care") * 19800 / 1.05^2 +
        (year3 == "care") * 20000 / 1.05^3
    )
}

paths <- bind_rows(
  base = enumerate_paths(base),
  lower_recovery = enumerate_paths(slow),
  .id = "scenario"
)

# Paths ending in care illustrate recovery and return. The total must
# also include paths with earlier payments that end outside care.
cat("Paths ending in care and their values before weighting\n")
paths |>
  filter(year3 == "care", probability > 0) |>
  as.data.frame() |>
  print(row.names = FALSE)

cat("All paths weighted by their probabilities\n")
paths |>
  summarise(value = sprintf("%.2f", sum(probability * pv)), .by = scenario) |>
  as.data.frame() |>
  print(row.names = FALSE)
```

The full scripts compare the base value with the lower-recovery scenario, check the annual benefit cap and verify that the death state is absorbing. Agreement between the languages is useful, but the path enumeration and hand calculations provide separate checks on the model.

## Reporting, Regulation, and International Context

By now we have several numbers for the same insurer: a renewal price, an estimate of unpaid claims, a later underwriting result and a cash shortfall under stress. A reader of its accounts or regulatory reports needs to know which question each number answers. Calling all of them a reserve would hide differences in timing, assumptions and purpose.

### The Same Promise, Different Questions

Return to 31 March. The price of 71.102222... per member-month was set before the year began to fund expected future costs and specified expenses. Our estimate of 1,206.20 was the unpaid part of benefits for care already received in January to March, under one development assumption. The 4,000 cash gap belonged to a separate October stress, not to the March estimate. None of these is a measure of the others.

There is also a continuing obligation to provide coverage after 31 March. For a classification exercise only, stipulate a figure of 45,000 for an amount associated with that future promise. We have not calculated it under an accounting standard and cannot add it mechanically to the 1,206.20. Both relate to 31 March, but they describe different service periods and use incompatible measurement bases. Before presenting an accounting balance, determine the relevant future premiums, expenses, uncertainty, timing and reporting rules. Properly measured components for the same group may then be combined under the applicable framework.

The following register keeps the dates, units and purpose visible. The final row is the separately stipulated classification input, not an accounting measurement.

| Item | Basis or date | Amount | Question answered |
|---|---|---:|---|
| Renewal premium | Quote before 2026 | 71.102222... per member-month | What price covers the stipulated expected costs and expenses? |
| Baseline unpaid estimate | 31 March 2026, 80% March completion | 1,206.20 | What part of first-quarter benefits is estimated unpaid? |
| Delay-scenario unpaid estimate | 31 March 2026, 55% March completion | 3,317.56 | How would that estimate change under the stipulated delay? |
| Cash need | Separate 1 October stress | 4,000 | What immediate funding gap arises before recovery? |
| Future-service input | Stipulated at 31 March 2026 | 45,000 | What amount did we assume for this classification exercise? |

Changing the completion assumption changes the unpaid estimate; it does not retroactively change the renewal quote or the separately stated October stress. Neither estimate uses the April reports or the April and May payments. The register does not turn the 45,000 into a liability under International Financial Reporting Standard (IFRS) 17.

Suppose a report calls 1,206.20 the entire liability for future coverage and calls the 4,000 stress gap required regulatory capital. Both labels need correction. The first amount estimates unpaid benefits for past services; the insurer also has a future coverage promise. The second amount measures a particular timing shortfall in one assumed scenario; it does not apply the jurisdiction's capital rules. The 45,000 is a stipulated teaching input, not a way to repair the reported accounting number. Ask for the contract, valuation date, accounting basis and solvency requirements before putting a figure in a financial report.

### Reproducing the Dated Register

The standalone scripts reconstruct the two estimates from the frozen cash amounts and label each number with its date, unit and purpose. They do not measure an IFRS 17 liability. Changing the March completion assumption changes only the estimate derived from that assumption; it does not change the earlier quote or the separate cash stress.

**Python:**

```{.python #medical-reporting-python}
import numpy as np
import pandas as pd

# Cash and approved benefits are in currency units at 31 March. Each
# completion fraction estimates how much of that month's final cost is paid.
snapshot = pd.DataFrame(
    [
        ("January",  5408.00, 5408.00, 1.00),
        ("February", 5266.80, 5544.00, 0.95),
        ("March",    3716.00, 4116.00, 0.80),
    ],
    columns=["month", "paid", "approved", "completion"],
).set_index("month", verify_integrity=True)
paid = snapshot.paid
approved = snapshot.approved
completion = snapshot.completion


def unpaid(fractions, payments=paid):
    months = ["January", "February", "March"]
    # Require the same three service months on both sides of the calculation.
    for values in (payments, approved, fractions):
        if values.index.tolist() != months:
            raise ValueError("Expected January, February and March in order")
        if (values.dtype.kind not in "iuf" or values.isna().any()
                or not np.isfinite(values).all()):
            raise ValueError("Amounts and completion fractions must be finite numbers")

    if payments.lt(0).any() or payments.gt(approved).any():
        raise ValueError("Payments must be between zero and the approved benefit")
    if not fractions.between(0, 1, inclusive="right").all():
        raise ValueError("Completion must be positive and at most one")

    # Each estimate must cover that month's approvals before we add months.
    ultimate = payments / fractions
    if (ultimate < approved - 1e-8).any():
        raise ValueError("Estimated ultimate below approved benefits")

    # Deduct cash once. The balance includes known unpaid and unseen claims.
    return (ultimate - payments).sum()


# Keep the cash and approvals fixed. Change only March settlement speed.
delay = completion.copy()
delay.loc["March"] = 0.55
baseline_unpaid = unpaid(completion)
delay_unpaid = unpaid(delay)

# After the premium expense, 90% remains for claims and administration.
renewal_price = (57.992 + 6) / 0.90

# The insurer must fund October's claim before the recovery arrives.
cash_need = 11000 - 7000
future_service = 45000  # Stipulated for cover remaining after March.

# The entries have different dates, units and purposes. Do not total them.
register = pd.DataFrame(
    [
        ("Renewal price", "Before 2026", renewal_price, "per member-month"),
        ("Baseline unpaid estimate", "31 March 2026", baseline_unpaid, "currency units"),
        ("Delay-scenario unpaid estimate", "31 March 2026", delay_unpaid, "currency units"),
        ("Cash need in separate stress", "1 October 2026", cash_need, "currency units"),
        ("Stipulated future-service input", "31 March 2026", future_service, "currency units"),
    ],
    columns=["item", "date", "amount", "unit"],
)

print(register.to_string(index=False))
```

**R:**

```{.r #medical-reporting-r}
library(dplyr)
library(tibble)

# At 31 March, paid cash and approved benefits are in currency units.
# Completion is the assumed share of ultimate paid for each service month.
paid <- tribble(
  ~month,      ~paid, ~approved, ~completion,
  "January",  5408.00, 5408.00,        1.00,
  "February", 5266.80, 5544.00,        0.95,
  "March",    3716.00, 4116.00,        0.80
)

unpaid <- function(rows) {
  required <- c("month", "paid", "approved", "completion")
  stopifnot(
    is.data.frame(rows), !anyDuplicated(names(rows)), all(required %in% names(rows)),
    identical(rows$month, c("January", "February", "March")),
    is.numeric(rows$paid), is.numeric(rows$approved), is.numeric(rows$completion),
    all(is.finite(rows$paid)), all(rows$paid >= 0),
    all(is.finite(rows$approved)), all(rows$paid <= rows$approved),
    all(is.finite(rows$completion)), all(rows$completion > 0),
    all(rows$completion <= 1)
  )

  # Each month's ultimate must cover its own approved benefits.
  # Subtract cash once to include both known unpaid and unreported claims.
  ultimate <- rows$paid / rows$completion
  if (any(ultimate < rows$approved - 1e-8)) {
    stop("Estimated ultimate below approved benefits")
  }

  sum(ultimate - rows$paid)
}

# Keep the March snapshot fixed. Only the assumed March completion changes.
delay <- paid |>
  mutate(completion = if_else(month == "March", 0.55, completion))
baseline_unpaid <- unpaid(paid)
delay_unpaid <- unpaid(delay)

# Per member-month, 90% of premium must cover 57.992 in expected
# benefits and 6 in fixed costs. Keep the unrounded price.
renewal_price <- (57.992 + 6) / 0.90

# The October claim falls due before any recovery arrives.
cash_need <- 11000 - 7000

# Stipulated for the remaining cover after March.
future_service <- 45000

# Dates, units and purposes differ, so the register has no meaningful total.
register <- tribble(
  ~item,                             ~date,            ~amount,         ~unit,
  "Renewal price",                   "Before 2026",    renewal_price,   "per member-month",
  "Baseline unpaid estimate",        "31 March 2026",  baseline_unpaid, "currency units",
  "Delay-scenario unpaid estimate",  "31 March 2026",  delay_unpaid,    "currency units",
  "Cash need in separate stress",    "1 October 2026", cash_need,       "currency units",
  "Stipulated future-service input", "31 March 2026",  future_service,  "currency units"
)
register |> as.data.frame() |> print(digits = 8, row.names = FALSE)
```

The 45,000 remains a stipulated input. A complete financial reporting calculation would need the applicable contract details and measurement requirements, including amounts not supplied in this example.

### A Map of IFRS 17

Where an insurer applies [IFRS 17 Insurance Contracts](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/), its financial reporting follows a defined measurement model. The IFRS Foundation's [overview of the accounting model](https://www.ifrs.org/content/dam/ifrs/supporting-implementation/ifrs-17/11-ifrs-17-accounting-model-a3-jan-2018.pdf) distinguishes a liability for remaining coverage from a liability for incurred claims. Under IFRS 17 the carrying amount of a group is the sum of those two measured components. This is a useful starting point for reading a report, but our cash-flow exercise is not a full implementation of the standard.

For the remaining coverage part, the accounting question concerns obligations and service still to be provided. For the incurred claims part, it concerns claims for insured events that have already happened, including payments still due. Our 31 March estimate is relevant evidence about the latter, but is not automatically the reported IFRS amount. The liability for incurred claims comprises the fulfilment cash flows for past service, including a risk adjustment for non-financial risk. Under the premium allocation approach, an insurer need not adjust for time value and financial risk if those cash flows are expected to be paid or received within one year of incurrence. Past services can also affect subsequent estimates and the result reported in a later period.

In this context, **fulfilment cash flows** are the model's estimates of the future cash flows needed to fulfil the contracts, adjusted for their timing and the relevant risks under the standard. For March's incurred claims, begin with the expected remaining claim and expense payments. Then consider the required adjustment for non-financial risk and the applicable treatment of timing. Our 1,206.20 estimate omitted claims handling costs and did not calculate that adjustment, so it cannot be read directly as the IFRS 17 carrying amount. The adjustment is not an extra payment to a particular claimant; it reflects compensation required for bearing the uncertainty in non-financial cash flows.

The **contract boundary** determines which future cash flows belong to an existing contract for this measurement. Do not automatically include a possible later renewal or exclude a premium merely because it has not yet been paid. Examine the actual rights and obligations under the standard. Our stipulated 2026 cover is a starting point for that question, not enough information to settle the boundary for a real group of contracts.

Under the general model, IFRS 17 also uses a **contractual service margin** to represent unearned profit for future service, subject to the standard's conditions. An eligible group may instead use the **premium allocation approach**, a simplification for the remaining-coverage measurement. At inception, eligibility includes groups whose contracts have coverage periods of one year or less, including services arising from all premiums within the contract boundary at that date, or for which the simplification is expected not to differ materially from the general-model measurement of the liability for remaining coverage, subject to the standard's further conditions. A one-year coverage period and payment within a year of incurrence are different tests. For example, a covered service in March 2026 is expected to be paid in May 2027: the contract may meet the coverage-period condition, while that claim cash flow is not expected to settle within a year of incurrence. It would be wrong to assume that every health policy uses the approach, or that a premium or our 45,000 teaching assumption equals the reported remaining-coverage balance. See [IFRS 17 paragraphs 40, 53–54 and 59(b)](https://www.ifrs.org/content/dam/ifrs/publications/html-standards/english/2026/issued/ifrs17.html) for the applicable conditions. The [IFRS Foundation's key terms](https://www.ifrs.org/supporting-implementation/supporting-materials-by-ifrs-standards/ifrs-17/key-terms/) provide definitions and links to the standard.

A financial statement and a solvency assessment can use different assumptions because they serve different purposes and may be governed by different rules. For one bounded example, [Solvency II Article 101](https://www.eiopa.europa.eu/rulebook/solvency-ii-single-rulebook/article-2188_en) defines a solvency capital requirement for insurers subject to that regime. The requirement concerns the capacity needed for specified risks; an assessment also considers the resources available against that requirement. It does not turn our 4,000 cash gap into the requirement or establish whether the insurer meets it. Reinsurance also creates separate contractual rights and obligations; the timing of a recovery cannot be assumed from the gross claim. Consult the reporting framework and regulator applicable to the insurer before comparing published amounts across entities or countries. The [accounting primer](../primer_accounting/primer_accounting.html) gives additional background on financial statements and accruals.

### Why the Same Service Can Be Funded Differently

Imagine a medically necessary outpatient specialist consultation. As of December 2026, suppose the person in Ireland holds a valid medical card and the consultation qualifies for the relevant public outpatient service. The [Health Service Executive](https://www2.hse.ie/services/schemes-allowances/medical-cards/about-the-medical-card/what-it-covers/) lists public outpatient and inpatient services among medical-card benefits. A separate decision to seek private care requires checking the particular policy, provider and terms; it does not automatically produce the same cost split as our synthetic contract.

Consider a different person in the United States enrolled in Original Medicare Parts A and B, using an eligible provider who accepts assignment for a covered consultation. [Accepting assignment](https://www.medicare.gov/basics/costs/medicare-costs/provider-accept-Medicare) means agreeing to take the Medicare-approved amount as full payment for the covered service. Suppose Medicare is the primary payer and there is no other primary coverage. [Original Medicare](https://www.medicare.gov/providers-services/original-medicare) describes covered services and beneficiary cost sharing. An existing applicable [Medigap policy](https://www.medicare.gov/health-drug-plans/medigap/basics/how-medigap-works) may help pay some remaining eligible costs. In this case Medicare pays its share first and an applicable Medigap policy may pay some eligible residual cost sharing. The private insurer estimates the part of that residual covered by its policy; the person pays any remaining balance. A Medigap policy is not interchangeable with an Irish private policy. The two examples describe particular eligible routes, not every person's coverage in either country. This comparison explains payment order and Irish community rating; it does not establish the US rating or oversight rules for a particular private policy. Check the applicable US programme, state and contract before proposing a price.

For the renewal model, the funding route changes what the private insurer expects to pay per eligible service and may change which services and members belong in its exposure. Rebuild those inputs from the applicable coverage before using the frequency and price bridge; do not copy the synthetic 68 benefit into either real arrangement. For an actual bill, check the service, eligibility, provider, contract, timing and order of payment. Also separate estimating risk from deciding which price can lawfully be charged. Ireland's [Health Insurance Authority](https://www.hia.ie/regulations/how-we-regulate/community-rating) describes community rating and its qualifications. For the same Irish cover, a person's current age does not ordinarily determine the premium; a loading related to the age at which someone first enters the market may apply, subject to the rules. Our A and B cost averages are therefore not, by themselves, permissible individual tariffs. Check the exact policy and applicable exceptions before quoting. Rules and benefit designs can change, so check the current official texts and policy before drawing a jurisdiction-specific conclusion.

## Putting the Pieces Together

Return to the first clinic visit. Its bill of 150 became an allowed charge of 100, a member share of 36 and an insurer benefit of 64. The benefit then appeared in several dated payments. Those were different views of one transaction, not four separate costs. When the insurer combined the visit with the other synthetic records, it also had to retain the members who made no claim in the exposure denominator.

At renewal, a shift in the membership mix, higher visit use and higher provider charges produced a projected cost. Applying the unchanged fixed excess to the new fees mattered: the insurer's share did not simply rise by the same percentage as the allowed charge. The resulting price covered the stated expected benefits and expenses, with no margin for profit or risk. It was conditional on the assumptions, not a promise that the quarter would break even.

On 31 March, paid cash alone did not reveal the full cost of care already received. The two completion assumptions produced different estimates and different impressions of performance against the quote. Only later did the synthetic reports and payments reveal what had happened. A useful management response separates investigation of data and processing from an actual change in risk. It records what was knowable when the decision was made.

The protection and care examples change the event and the timing. A disability benefit depends on continuing to meet a definition after a deferred period; a critical illness benefit depends on a covered event and the policy's conditions; care benefits depend on an assessed need and can stop and restart. Each requires a different denominator and cash-flow schedule. Reusing the medical cost formula without checking the promise would miss those differences.

For any unfamiliar health product, begin with five practical questions:

1. Who is covered, for what period, and what event triggers a payment?
2. What share of an eligible cost, income or stated sum does each party bear?
3. What records and exposures are available, and what is missing or delayed?
4. Which assumptions connect those records to the decision, and what happens when they change?
5. Is the resulting number a price, a cash need, an estimate of past claims, an accounting amount or a capital measure?

The examples show how to answer those questions on small synthetic records. Real work adds uncertain data, multiple products and providers, contract interpretation, market evidence and legal requirements. The same discipline still applies: preserve the dates, show the assumptions and intermediate results, check the calculation independently, and explain what the result cannot tell you.

### Try an Unfamiliar Decision

A small employer has 40 covered members for one month. Its insurer expects 8 eligible clinic visits and 0.5 admissions on average, with benefits of 68 per visit and 1,684 per admission. At the end of that month it has paid 800. Compare a historical assumption that 80% of ultimate benefits are paid by this age with a separate delay scenario of 55%. The manager proposes a price cut because cash paid is well below the expected benefit. What would you recommend?

The expected benefit is 8 × 68 + 0.5 × 1,684 = 1,386. If historical information suggests that 80% of ultimate benefits are paid by this age, the simple development estimate is 800 / 0.80 = 1,000. A separate delay scenario of 55% gives approximately 1,454.55. The same 800 of cash is compatible with an estimate below or above the forecast, depending on the payment assumption. Neither assumption is established merely by performing the calculation.

Defer the cut. First check whether the 40 members were actually covered, reconcile reported benefits and cash, ask whether provider submissions and payment processing changed, and compare the old completion pattern with this product and period. Record both estimates and the evidence available before obtaining later claims. If additional information supports one pattern, update the estimate and reassess; if it does not, explain the uncertainty and seek a longer period or a suitable external reference. The exercise isolates the decision: it does not establish a premium without expenses, a benefit design, funding and risk assumptions.

The standalone examples calculate the comparison in each language. They keep the exposure, expected cost and alternative completion assumptions labelled separately.

**Python:**

```{.python #transfer-decision-python}
import pandas as pd

# These are expected service counts for the whole group in one month.
# The half admission is an average over possible outcomes.
member_months = 40
services = pd.DataFrame(
    [("visit", 8, 68), ("admission", 0.5, 1684)],
    columns=["service", "expected_count", "benefit"],
)
services["expected_cost"] = services.expected_count * services.benefit
expected = services.expected_cost.sum()

print(f"Covered exposure: {member_months} member-months")
print(f"Expected benefits by service (monthly total: {expected:,.2f})")
print(services.to_string(index=False))

# At month end the cash is known. A slower settlement assumption makes
# the same cash a smaller fraction of the final bill.
paid = 800
completion = pd.DataFrame(
    [("historical", 0.80), ("delay", 0.55)],
    columns=["scenario", "fraction_paid"],
)
completion["estimated_ultimate"] = paid / completion.fraction_paid
completion["difference_from_expected"] = completion.estimated_ultimate - expected

# A positive difference means a cost above forecast. The sign reverses
# under delay, so check the payment pattern before cutting the price.
print(f"Alternative estimates from the same paid cash: {paid:,.2f}")
print(completion.to_string(index=False))
```

**R:**

```{.r #transfer-decision-r}
library(dplyr)
library(tibble)

# One month of cover for 40 members. Counts are expected totals for the group.
member_months <- 40
services <- tribble(
  ~service,    ~expected_count, ~benefit,
  "visit",                  8,       68,
  "admission",            0.5,     1684
) |>
  mutate(expected_cost = expected_count * benefit)

expected <- sum(services$expected_cost)
cat(sprintf("Covered exposure: %d member-months\n", member_months))
cat("Expected benefits by service\n")
services |> as.data.frame() |> print(row.names = FALSE)
cat(sprintf("Expected benefits for the month: %.2f\n", expected))

# The same cash can represent different shares of the final cost.
# Both assumptions refer to the end of the first month.
paid <- 800
completion <- tribble(
  ~scenario,    ~fraction_paid,
  "historical",           0.80,
  "delay",                0.55
) |>
  mutate(
    estimated_ultimate = paid / fraction_paid,
    difference_from_expected = estimated_ultimate - expected
  )

cat(sprintf("Estimated ultimate benefits from %.2f paid by month end\n", paid))
completion |> as.data.frame() |> print(row.names = FALSE)

# The estimates straddle the forecast. Defer the price cut until the
# payment pattern can be checked against this group's experience.
```

## Further Reading

- [World Health Organization: Pooling Revenues and Reducing Fragmentation](https://www.who.int/activities/pooling) explains why prepaid health funds can share financial risk and why fragmented pools have limitations.
- [Institute and Faculty of Actuaries: Health and Care Principles, 2027](https://actuaries.org.uk/media/jyal0gah/sp1-health-and-care-principles-syllabus-2027.pdf) provides a broader topic map for products, risk management, models and experience. Use it as a route to further topics, not as the purpose of this primer.
- [Actuarial Standards Board: Incurred Health and Disability Claims](https://www.actuarialstandardsboard.org/asops/incurred-health-and-disability-claims_186/) discusses US actuarial practice for claims estimates, data and methods. Check its scope and current status before applying it.
- [Society of Actuaries and LIMRA: Group Long-Term Disability Terminations](https://www.soa.org/resources/experience-studies/2026/2015-2024-group-long-term-disability-term) provides an example of real experience research, including separate recovery and death outcomes; its populations and period need to fit any proposed use.
- [IFRS Foundation: IFRS 17 Insurance Contracts](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/) links to the standard and implementation material for financial reporting. Jurisdiction and entity applicability must be checked.
- [Life insurance](../primer_actuarial_life_insurance/primer_actuarial_life_insurance.html) develops life-contingent cash flows; [accounting](../primer_accounting/primer_accounting.html) introduces financial statements.
