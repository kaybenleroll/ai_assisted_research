# An actuarial primer on life insurance

\clearpage

Life insurance promises depend on events and cash flows that can extend across many years. This primer builds a synthetic ten-year contract from conditional mortality and premium pricing through reserves, annuities, risk management and reporting perspectives. It assumes general technical literacy and introduces actuarial notation as needed. Its figures and rates are illustrative; it does not provide a market quotation, regulatory calculation or full accounting implementation. Familiarity with percentages, basic algebra and tables is useful; the text introduces conditional probability, discounting and their application. The examples use Python with pandas and R with dplyr, but the worked arithmetic can be followed without running code. Start with the contract and price, then follow the experience investigation, assumption-setting discussion and reserve calculation. The annuity section changes the payment trigger; the funding and reporting sections return to the term contract and distinguish cash, risk and measurement purposes.

*Verified against primary sources for sections 10–11; unverified claims are flagged inline.*

## From a life insurance promise to a premium

An insurer receives premiums while a policy is in force and pays a benefit if the insured person dies within a fixed term. How much annual premium funds the promised benefit on a stated set of assumptions? We will construct the answer from a synthetic cohort, then change one assumption to see what the model does. The following sections extend this pricing foundation to reserves, investment, risk and reporting.

### The contract and its records

Consider 1,000 identical policies issued to people aged 40. Each promises £100,000 if the insured person dies within ten years; the benefit is paid at the end of the year of death. A level premium, the same amount at each payment date, is paid at the beginning of each year provided the policy remains in force. Cover ends on death, lapse or expiry. A lapse means the policy ends without a death benefit; this example pays no surrender benefit. Assume 3% effective annual interest. Ignore tax and reinsurance. The base has no lapse. Later we introduce a 2% annual lapse probability alongside 1% annual mortality. These probabilities are stipulated, constant and conditional on being in force at the start of the year; they are not fitted observations or a real age-40 table.

A policy record needs an identifier, issue date, insured person's age, benefit, premium, term, and event date and type. At each year start, a cohort extract identifies those still covered; events during the year determine who leaves. Use consistent dates and avoid counting a death after termination. An actual dataset would need checks for missing dates, duplicates, changes in cover and exposure time. The 1,000 policies here are an initial count, not a claim that later expected fractional counts represent actual people.

A small event extract illustrates how records become model inputs. Dates are illustrative; all policies start on 1 January 2027 and are observed through 31 December 2027. These three records are an operational example, not the 1,000-policy model's actual outcomes.

| Policy | Event during year | Date | Covered at year end? |
|---|---|---|---|
| A | Death | 30 June 2027 | No |
| B | Lapse | 30 September 2027 | No |
| C | None recorded | — | Yes, subject to reconciliation |

Under this extract's rules the start-of-year count is three, with one recorded death and one lapse. It would be wrong to infer a reliable 33% mortality probability from one death in three records: the sample is tiny and the other 997 policies are absent. An event date after the observation end is not a year-one event; a missing event is not proof of survival. Check the event source against policy status and reconcile the opening count plus entries, less exits, to the closing count. Duplicate death records must be resolved against their source, not simply counted twice.

Exposure is the time a policy was at risk during the observation period. Count days from issue inclusive to exit exclusive, or to 1 January 2028 exclusive for C. The death on 30 June and lapse on 30 September contribute 180/365 and 272/365 of a year, approximately half and three quarters. C contributes 365/365, a full year. This differs from counting three start-of-year policies: the appropriate denominator depends on the rate being estimated. A central death rate formed as deaths divided by person-years is not automatically a one-year death probability. The model below takes the conditional probabilities as inputs and does not estimate them from this fragment.

The timeline makes the valuation convention explicit:

```text
start of year t                 end of year t
premium and £20 expense  --->  death benefit or lapse, if applicable
       time t-1                         time t
```

### Conditional death and survival

The probability of death in year two from issue is not 1%: the person must first remain covered through year one. With no lapses, the probability of surviving year one is 0.99; the probability of death in year two is 0.99 × 0.01 = 0.0099. From 1,000 identical policies the expected year-one deaths are 10, the expected year-two deaths are 9.9, and expected in-force counts at the next two year starts are 990 and 980.1. Expectation is a model average, not a prediction that a fraction of a person dies. Dependence between lives does not change this expected total, but it affects portfolio variability.

A life table organises these relationships. Let $l_0$ = 1,000 and let q be the conditional annual death probability. For the no-lapse model, $l_t$ = $l_{t-1}$(1 − q); expected deaths during year t are $l_{t-1}$q. An actual mortality table varies by age and possibly other characteristics, and a table's population, period, selection and exposure definitions must fit the intended use. The flat assumption illustrates the calculation; it is not evidence that mortality is flat.

### Selection and a table that does not match the portfolio

A mortality table summarises a specified population and period. The people who buy or keep a particular contract may differ from that population. This is selection: the process determining who appears in the insured group can also change the mix of risks. For example, underwriting may select healthier applicants at issue; conversely, people with information about their own health may be more likely to buy cover. Neither effect follows automatically from the presence of insurance: its direction and size depend on the selection process and evidence.

Suppose a reference population contains equal numbers of two groups whose stipulated one-year death probabilities are 0.5% and 1.5%. Its average is 1%. A portfolio instead contains 200 people from the first group and 800 from the second. Its expected deaths are 200 × 0.005 + 800 × 0.015 = 13, or 1.3% of 1,000. Applying the reference 1% directly gives 10 expected deaths, understating this stipulated portfolio expectation by three. The example changes only group proportions; it does not establish why they differ or prove that actual policyholders selected on private information. Age, policy duration, underwriting, calendar period and data quality can also cause a table mismatch. Compare like exposures and investigate those differences before attributing a residual to selection.

### Competing exits

Now suppose that in each year an in-force policy has probability 0.01 of death and 0.02 of lapse, with these events mutually exclusive. The probability of staying in force is 1 − 0.01 − 0.02 = 0.97. After the first year the expected cohort has 10 deaths, 20 lapses and 970 still in force. Year-two expected deaths are 970 × 0.01 = 9.7. These event probabilities are *already competing* probabilities: multiplying 0.01 by 0.98 would add an unassumed ordering. If the inputs instead describe standalone death and lapse processes, a joint timing model is needed to derive competing probabilities. Check that they are non-negative and sum to at most one.

Transfer check: for 500 entrants, conditional death probability 0.02 and competing lapse probability 0.03, calculate the expected year-two deaths before reading the feedback below.

### Discount expected cash flows

At 3% effective interest, £1 invested today grows to £1.03 after a year. Working backwards, £1 due in one year has present value v = 1/1.03. A year-t payment has value $v^t$. We weight the benefit in each year by its unconditional probability: start-of-year in-force probability multiplied by that year's conditional death probability. Sum the ten discounted amounts to obtain the expected present value (EPV) of the benefit. The first premium is paid immediately, the second only if still in force one year later, and so on. The sum of those ten probability-weighted discount factors is the premium annuity factor: the present value of £1 paid at each eligible premium date.

For the base, the benefit expected present value per issued policy is £8,176.37 and the annuity factor is 8.421661. Equating expected premium and benefit present values gives the net annual premium £8,176.37 / 8.421661 = **£970.87**. The cohort values at issue are 1,000 times the per-policy values, before rounding. Equivalence is an expectation on the specified basis; it does not ensure every policy, or even the realised cohort, breaks even.

Suppose a £20 expense and a £10 profit allowance are each incurred or targeted at every premium date while the policy is in force. Their present values are respectively 20 and 10 times the same annuity factor. The gross premium solving expected premiums = benefits + expenses + allowance is therefore net premium + £30 = **£1,000.87**. The £10 is a stipulated cash-flow target, not a return on capital or evidence of adequacy. Acquisition costs, commission, capital costs and tax would require explicit timing and assumptions; simply adding £30 is valid here only because all three annual amounts have identical contingencies and timing.

With the competing 2% lapse, benefit EPV becomes £7,521.45 and the annuity factor 7.747097. Both fall because fewer policies remain covered. Yet the net premium stays £970.87. Here constant mortality and a constant death benefit make each year's benefit EPV exactly 100,000 × 0.01 × v times its corresponding unit premium EPV. The cancellation is a feature of this simplified contract, not a general rule: varying mortality, surrender benefits or payment timing can change the lapse effect on the net premium. Expenses can also change the lapse effect on the gross premium.

For a pricing decision, the annual table separates the mechanics from the choice of assumptions. In year one each issued policy has a 0.01 chance of the £100,000 claim, so the undiscounted expected benefit is £1,000; payment one year later makes its present value £970.87. The first £1 of premium is certain and has present value £1. In year two, both the benefit and premium require the policy to have remained in force through year one; the year-two benefit is additionally contingent on death in year two and is discounted for one more year than the premium. Summing the contributions, rather than discounting a total at an arbitrary average date, preserves these distinctions.

An analyst could compare the gross model premium with a proposed charge, investigate the assumptions driving any difference and decide what further expense, capital and uncertainty analysis is needed. A difference alone does not establish profit: the model has no acquisition expense or cost of capital and its mortality is not calibrated. A central estimate alone cannot tell you what level of aggregate loss would be exceeded only one year in twenty. Changing one input at a time is a diagnostic; a decision also needs a coherent range of scenarios and consideration of correlations and model error.

A timing correction also changes the answer. If premiums are instead paid at each year end only by policies still in force after that year's exits, their annuity factor is the advance factor multiplied by 0.99v in the no-lapse base. The net premium becomes £970.873786 / (0.99/1.03) = £1,010.10. This comparison assumes death payments and all other terms stay fixed. It is not a quoted price.

### Reproduce the schedule

The examples begin with the three records and the two population mixes. In the pricing table, compare opening `in_force` with `after_year` after deaths and lapses. The last row gives the count immediately before expiry. The premium calculation uses the opening count, except in the arrears comparison. The transfer uses its own 500 entrants. Python requires pandas and R requires dplyr. Values are rounded for display only.

To test a change, edit one named input and read the labelled result before the original hand checks. A check against the original figures can then stop the run. Restore the original input before continuing to another case. A changed result needs its own arithmetic check.

**Python:**

```python
import pandas as pd


cohort_size = 1000
# Three-policy extract. Count days from issue up to, but excluding, exit.
start = pd.Timestamp("2027-01-01")
end = pd.Timestamp("2028-01-01")
extract = pd.DataFrame({
    "policy": ["A", "B", "C"],
    "event": ["death", "lapse", "none"],
    "exit_date": pd.to_datetime(["2027-06-30", "2027-09-30", None]),
})
extract["covered_at_end"] = extract.exit_date.isna()
extract["days"] = (extract.exit_date.fillna(end) - start).dt.days
extract["person_years"] = extract.days / (end - start).days
event_counts = extract.event.value_counts()
print(extract.to_string(index=False))
print("Opening, deaths, lapses and closing:", len(extract),
      event_counts["death"], event_counts["lapse"], extract.covered_at_end.sum())

fragment_fraction = event_counts["death"] / len(extract)
absent_records = cohort_size - len(extract)
print("Fragment death fraction and absent records:",
      fragment_fraction, absent_records)

# Same two rates, different population weights.
mix = pd.DataFrame({"q": [0.005, 0.015], "portfolio": [200, 800]})
reference_q = mix.q.mean()
mix["deaths"] = mix.portfolio * mix.q
portfolio_q = mix.deaths.sum() / mix.portfolio.sum()
reference_deaths = reference_q * mix.portfolio.sum()
print("Reference and portfolio probabilities:", reference_q, portfolio_q)
print("Expected deaths by group:", mix.deaths.tolist())
print("Reference, portfolio and understatement:", reference_deaths,
      mix.deaths.sum(), mix.deaths.sum() - reference_deaths)

# The main contract and the smaller transfer case use the same timing.
interest = 0.03
death_benefit = 100000
expense, allowance = 20, 10
issue_q = 0.01

def price(q, lapse, entrants=cohort_size):
    # Both inputs describe mutually exclusive exits in the same year.
    if not (0 <= q <= 1 and 0 <= lapse <= 1 and q + lapse <= 1):
        raise ValueError("q and lapse must be non-negative and sum to at most one")

    year = pd.Series(range(1, 11))
    in_force_probability = (1 - q - lapse) ** (year - 1)
    death_probability = in_force_probability * q
    lapse_probability = in_force_probability * lapse
    discount_factor = 1 / (1 + interest)

    # Counts describe the cohort; present values are per issued policy.
    table = pd.DataFrame(
        {
            "year": year,
            "in_force": entrants * in_force_probability,
            "deaths": entrants * death_probability,
            "lapses": entrants * lapse_probability,
            "benefit_pv": death_benefit * death_probability * discount_factor**year,
            "premium_unit_pv": in_force_probability * discount_factor ** (year - 1),
        }
    )

    table["after_year"] = table.in_force - table.deaths - table.lapses

    # Equate the expected present values of benefits and premiums.
    benefit = table["benefit_pv"].sum()
    annuity = table["premium_unit_pv"].sum()
    net_premium = benefit / annuity

    return table, benefit, annuity, net_premium


for label, lapse in [("base", 0), ("lapse", 0.02)]:
    table, benefit, annuity, net = price(q=issue_q, lapse=lapse)
    gross = net + expense + allowance

    print(label)
    print(table.to_string(index=False, float_format=lambda x: f"{x:.6f}"))
    print(
        f"benefit={benefit:.6f} annuity={annuity:.6f} "
        f"net={net:.6f} gross={gross:.6f}"
    )

# Move each premium to year end, conditional on surviving that year.
base, benefit, annuity, net = price(issue_q, 0)
arrears_factor = annuity * (1 - issue_q) / (1 + interest)
arrears_premium = benefit / arrears_factor
print("Base arrears premium (£):", arrears_premium)

# Different entrants and competing probabilities, same count convention.
transfer, _, _, _ = price(0.02, 0.03, entrants=500)
transfer = transfer.set_index("year")
print("Transfer: remaining after year one and deaths in year two:",
      transfer.loc[1, "after_year"], transfer.loc[2, "deaths"])

# Independent benchmark for the stated base assumptions.
assert abs(net - 970.873786407767) < 1e-8
assert abs(arrears_premium - 100000 / 99) < 1e-8
assert transfer.loc[1, "after_year"] == 475 and transfer.loc[2, "deaths"] == 9.5
assert event_counts["death"] == event_counts["lapse"] == 1
assert extract.covered_at_end.sum() == 1 and extract.days.sum() == 817
assert abs(reference_q - 0.01) < 1e-12 and abs(portfolio_q - 0.013) < 1e-12
assert abs(mix.deaths.sum() - reference_deaths - 3) < 1e-12
```

**R:**

```r
library(dplyr)


cohort_size <- 1000
# Three-policy extract. Count days from issue up to, but excluding, exit.
start <- as.Date("2027-01-01")
end <- as.Date("2028-01-01")
extract <- tibble(
  policy = c("A", "B", "C"), event = c("death", "lapse", "none"),
  exit_date = as.Date(c("2027-06-30", "2027-09-30", NA))
) |>
  mutate(
    covered_at_end = is.na(exit_date),
    days = as.numeric(coalesce(exit_date, end) - start),
    person_years = days / as.numeric(end - start)
  )
print(extract)
cat("Opening, deaths, lapses and closing:", nrow(extract),
    sum(extract$event == "death"),
    sum(extract$event == "lapse"), sum(extract$covered_at_end), "\n")

fragment_fraction <- sum(extract$event == "death") / nrow(extract)
absent_records <- cohort_size - nrow(extract)
cat("Fragment death fraction and absent records:",
    fragment_fraction, absent_records, "\n")

# Same two rates, different population weights.
mix <- tibble(q = c(0.005, 0.015), portfolio = c(200, 800)) |>
  mutate(deaths = portfolio * q)
reference_q <- mean(mix$q)
portfolio_q <- sum(mix$deaths) / sum(mix$portfolio)
reference_deaths <- reference_q * sum(mix$portfolio)
print(mix)
print(list(reference_q = reference_q, portfolio_q = portfolio_q,
           reference_deaths = reference_deaths, portfolio_deaths = sum(mix$deaths),
           understatement = sum(mix$deaths) - reference_deaths))

# The main contract and the smaller transfer case use the same timing.
interest <- 0.03
death_benefit <- 100000
expense <- 20
allowance <- 10
issue_q <- 0.01

price <- function(q, lapse, entrants = cohort_size) {
  # Both inputs describe mutually exclusive exits in the same year.
  if (length(q) != 1 || length(lapse) != 1 || is.na(q) || is.na(lapse) ||
        q < 0 || lapse < 0 || q + lapse > 1) {
    stop("q and lapse must be non-negative and sum to at most one")
  }

  discount_factor <- 1 / (1 + interest)

  # Counts describe the cohort; present values are per issued policy.
  table <- tibble(year = 1:10) |>
    mutate(
      in_force_probability = (1 - q - lapse) ^ (year - 1),
      death_probability = in_force_probability * q,
      lapse_probability = in_force_probability * lapse,
      in_force = entrants * in_force_probability,
      deaths = entrants * death_probability,
      lapses = entrants * lapse_probability,
      after_year = in_force - deaths - lapses,
      benefit_pv = death_benefit * death_probability * discount_factor ^ year,
      premium_unit_pv = in_force_probability * discount_factor ^ (year - 1)
    ) |>
    select(year, in_force, deaths, lapses, after_year, benefit_pv, premium_unit_pv)

  # Equate the expected present values of benefits and premiums.
  benefit <- sum(table$benefit_pv)
  annuity <- sum(table$premium_unit_pv)
  net_premium <- benefit / annuity
  gross_premium <- net_premium + expense + allowance
  list(table = table, benefit = benefit, annuity = annuity,
       net_premium = net_premium, gross_premium = gross_premium)
}

show_price <- function(result) {
  print(as.data.frame(result$table), digits = 10)
  cat(sprintf(
    "benefit=%.6f annuity=%.6f net=%.6f gross=%.6f\n",
    result$benefit, result$annuity, result$net_premium, result$gross_premium
  ))
}

cat("base\n")
base <- price(q = issue_q, lapse = 0)
show_price(base)

cat("lapse\n")
lapse_case <- price(q = issue_q, lapse = 0.02)
show_price(lapse_case)

# Move each premium to year end, conditional on surviving that year.
arrears_factor <- base$annuity * (1 - issue_q) / (1 + interest)
arrears_premium <- base$benefit / arrears_factor
cat("Base arrears premium (£):", arrears_premium, "\n")

# Different entrants and competing probabilities, same count convention.
transfer <- price(0.02, 0.03, entrants = 500)$table
transfer_end <- filter(transfer, year == 1)$after_year
transfer_deaths <- filter(transfer, year == 2)$deaths
cat("Transfer: remaining after year one and deaths in year two:",
    transfer_end, transfer_deaths, "\n")

# Independent benchmark for the stated base assumptions.
stopifnot(abs(base$net_premium - 970.873786407767) < 1e-8,
          abs(arrears_premium - 100000 / 99) < 1e-8,
          transfer_end == 475, transfer_deaths == 9.5,
          sum(extract$event == "death") == 1, sum(extract$event == "lapse") == 1,
          sum(extract$covered_at_end) == 1, sum(extract$days) == 817,
          abs(reference_q - 0.01) < 1e-12, abs(portfolio_q - 0.013) < 1e-12,
          abs(sum(mix$deaths) - reference_deaths - 3) < 1e-12)
```

![Expected policies in force fall from 1,000 at issue to about 904 with no lapse and 737 with 2% lapse at year ten.](figures/in-force.svg)

The plot uses expected counts immediately after each year; it is not the start-of-year table shifted without explanation. By the end of year ten the no-lapse count is 1,000 × $0.99^{10}$ approximately 904, versus 1,000 × $0.97^{10}$ approximately 737 with lapse. The difference is not exclusively a count of lapses: some people who lapse would otherwise subsequently die. At expiry all remaining policies end; the plotted year-ten value is immediately before expiry.

**Transfer feedback:** Year-one remaining expected policies are 500 × 0.95 = 475, so year-two expected deaths are 475 × 0.02 = 9.5. This is not a forecast of the actual number.


### Testing how the pricing surplus emerges

The £10 allowance is a target built into the price, not profit already earned. A profit test projects the cash flows and timing before deciding whether the price meets a chosen return objective. Use the existing 1,000-policy, ten-year case, with no lapse, 3% annual accumulation, £20 expense at each year start, and the unrounded fixed premium £1,000.873786. For each year, multiply the expected in-force count by the premium less expense, accumulate that start-of-year amount for one year at 3%, then subtract expected end-of-year claims. Treat the resulting surplus as released at that year end. This deliberately simple test sets opening and closing reserves and required capital to zero: this teaching-only cash-flow contribution is not distributable earnings or accounting profit. Setting reserves to zero does not extinguish the continuing obligations.

| Year | Expected in force at start | Base surplus at year end (£) | 1.5% mortality surplus (£) |
|---:|---:|---:|---:|
| 1 | 1,000.00 | 10,300 | −489,700 |
| 2 | 990.00 | 10,197 | −482,355 |
| 3 | 980.10 | 10,095 | −475,119 |
| 4 | 970.30 | 9,994 | −467,992 |
| 5 | 960.60 | 9,894 | −460,973 |
| 6 | 950.99 | 9,795 | −454,058 |
| 7 | 941.48 | 9,697 | −447,247 |
| 8 | 932.07 | 9,600 | −440,538 |
| 9 | 922.74 | 9,504 | −433,930 |
| 10 | 913.52 | 9,409 | −427,421 |

The in-force column is the base at 1% mortality; the sensitivity has different in-force counts, calculated in the code. Independently, year one base surplus is 1,000 × £10 × 1.03 = £10,300: the net premium accumulated at 3% covers the £1 million expected claim, leaving the accumulated allowance. Year two is 99% of that, £10,197. At 1.5% mortality, year-one claims are £1.5 million while premium and expense are unchanged, so the surplus is £10,300 − £500,000 = −£489,700. This revised mortality is stipulated for all ten years, not evidence about the portfolio. Discounting each year's contribution at 3% gives £84,216.61 base and −£3,920,644.95 under the sensitivity. The base also checks as £10 × 1,000 × the earlier 8.421661 annuity factor. These are expected values, not realised annual earnings; actual deaths, expenses and investment returns differ.

Try 1.2% projection mortality between the two cases. Keep the issue premium fixed. Year-one claims rise to £1,200,000, so surplus falls to −£189,700. Discounting all ten annual surpluses gives −£1,538,045.72 at issue. Find this row by mortality in the summary, then trace its ten years in the schedule. The original targets are keyed by mortality and checked after display.

A fuller profit test introduces acquisition costs, reserves, tax, capital held and released, investment assumptions, reinsurance and alternative scenarios. Their timing affects amounts available to shareholders. For example, initial capital committed and later releases change the projected shareholder cash flows even when policy cash flows are unchanged. A pricing internal rate of return (IRR) solves for the discount rate making those shareholder cash flows' present value zero; it may be absent or non-unique when signs change repeatedly. Value of new business (VNB) can express the present value of projected future distributable profit on a specified basis; discount rate, risk treatment and capital assumptions must accompany it. Return on equity (ROE) relates profit to equity over a period, and depends on the profit and equity definitions. None is calculable as such from this zero-capital test. The US Actuarial Standards Board's adopted [Actuarial Standard of Practice (ASOP) No. 54, *Pricing of Life Insurance and Annuity Products*](https://www.actuarialstandardsboard.org/asops/pricing-of-life-insurance-and-annuity-products/) describes these profitability measures and modelling considerations.

Accounting profit follows its reporting basis and timing; regulatory capital follows its applicable prudential rules and stresses. Neither equals this cash contribution by definition. For example, the [IFRS Foundation](https://www.ifrs.org/supporting-implementation/supporting-materials-by-ifrs-standards/ifrs-17/key-terms/) describes the contractual service margin as unearned profit recognised as services are provided. It is not the £10 pricing allowance. The test assumes a flat mortality rate, no lapse or selection, no tax, capital, acquisition cost, reinsurance or stochastic variability, and a single deterministic investment rate; it is not a statutory calculation.

### Reproduce the profit test

**Python:**

```python
import pandas as pd

# Fix the issue price before changing the mortality used to project claims.
issue_q = 0.01
benefit = 100000
expense, allowance = 20, 10
interest = 0.03
premium = benefit * issue_q / (1 + interest) + expense + allowance
print(f"Issue premium per policy (£): {premium:.6f}")

# One row per mortality assumption and year. Start flows earn interest.
scenarios = pd.DataFrame({"mortality": [issue_q, 0.012, 0.015]}).drop_duplicates()
years = scenarios.merge(pd.DataFrame({"year": range(1, 11)}), how="cross")
years["in_force"] = 1000 * (1 - years.mortality) ** (years.year - 1)
years["start_net"] = years.in_force * (premium - expense)
years["claims"] = years.in_force * years.mortality * benefit
years["year_end_surplus"] = years.start_net * (1 + interest) - years.claims
years["present_value"] = years.year_end_surplus / (1 + interest) ** years.year

first_year = years.loc[years.year == 1].set_index("mortality")
results = pd.DataFrame({
    "first_year": first_year.year_end_surplus,
    "issue_date_pv": years.groupby("mortality").present_value.sum(),
})
print(years.round(2).to_string(index=False))
print(results.round(2).to_string())

# Independent allowance and geometric-sum targets for the original cases.
targets = {0.01: (10300, 84216.6113), 0.015: (-489700, -3920644.9488)}
for mortality, (first, pv) in targets.items():
    if mortality in results.index:
        assert abs(results.loc[mortality, "first_year"] - first) < 0.01
        assert abs(results.loc[mortality, "issue_date_pv"] - pv) < 0.01
```

**R:**

```r
library(dplyr)

# Fix the issue price before changing the mortality used to project claims.
issue_q <- 0.01
benefit <- 100000
expense <- 20
allowance <- 10
interest <- 0.03
premium <- benefit * issue_q / (1 + interest) + expense + allowance
cat(sprintf("Issue premium per policy (£): %.6f\n", premium))

# One row per mortality assumption and year. Start flows earn interest.
scenarios <- tibble(mortality = c(issue_q, 0.012, 0.015)) |> distinct()
years <- cross_join(scenarios, tibble(year = 1:10)) |>
  mutate(
    in_force = 1000 * (1 - mortality) ^ (year - 1),
    start_net = in_force * (premium - expense),
    claims = in_force * mortality * benefit,
    year_end_surplus = start_net * (1 + interest) - claims,
    present_value = year_end_surplus / (1 + interest) ^ year
  )
results <- years |>
  summarise(
    first_year = year_end_surplus[year == 1],
    issue_date_pv = sum(present_value),
    .by = mortality
  )
print(as.data.frame(years), digits = 10)
print(as.data.frame(results), digits = 10)

# Independent allowance and geometric-sum targets for the original cases.
targets <- tibble(
  mortality = c(0.01, 0.015),
  expected_first = c(10300, -489700),
  expected_pv = c(84216.6113, -3920644.9488)
)
checks <- inner_join(results, targets, by = "mortality",
                     relationship = "one-to-one")
stopifnot(all(abs(checks$first_year - checks$expected_first) < 0.01))
stopifnot(all(abs(checks$issue_date_pv - checks$expected_pv) < 0.01))
```


### From acquisition strain to a pricing decision

[Financing the same two-year portfolio](#financing-the-same-two-year-portfolio) follows this case into a balance-sheet and reinsurance scenario.

A profitable-looking annual contribution can hide the cost of setting up a contract and holding resources against its obligations. Consider a separate synthetic two-year portfolio of 1,000 policies. All amounts in the table and calculations are in £000 for the portfolio. Assume its expected premium is 120 each year, claims are 40 then 60, and maintenance expense is 20 each year. These are stipulated expected aggregate flows after deaths and any other exits have been accounted for; they do not imply that all 1,000 policies remain in force. This is not the earlier ten-year term contract. All are paid at each year end; the simplified portfolio has no lapses, tax, investment earnings, reinsurance or other policy or investment cash flows beyond those shown. At issue shareholders pay 150 in acquisition expense and contribute 100 of required capital. The reserve starts at zero, is 50 at the end of year one and zero after expiry. Required capital is 70 at the end of year one and zero at expiry. The reserve path is an arbitrary management assumption, not a prospective liability calculated from these inputs; the capital path is also stipulated. Neither is a regulatory capital or accounting calculation.

Amounts below are £000. The shareholder cash flow is premium less claims and maintenance expense, plus the opening reserve less the closing reserve, plus opening capital less closing capital. At issue the two distinct outflows total 250. The reserve is money retained to meet future obligations; capital is additional money committed for this exercise. They are separate balances here, so neither is deducted twice. In a real model establish whether assets backing reserves also count as eligible capital and reconcile the allocation before using this arithmetic.

| Time | Premium | Claims and maintenance | Reserve change | Capital released | Shareholder cash flow |
|---|---:|---:|---:|---:|---:|
| Issue | — | −150 acquisition | 0 | −100 contribution | −250 |
| End of year 1 | 120 | −60 | −50 | 30 | 40 |
| End of year 2 | 120 | −80 | +50 | 70 | 160 |

![Shareholder cash flow is an outflow of £250,000 at issue, followed by inflows of £40,000 and £160,000.](figures/integrated-profit.svg)

For example, year one contributes 120 − 40 − 20 − 50 + (100 − 70) = 40. In year two the 50 reserve and 70 capital are released because both closing balances are zero; the release is available only under the stated assumptions after the final claims and expenses. The resulting cash flows are modelled as available to shareholders solely for this test; the calculation does not establish legal distributability or override capital restrictions. The acquisition expense is a separate issue-date cost, not a closing reserve. These projected shareholder flows exclude earnings on assets backing reserves or capital; adding investment income would require specifying its timing and ownership. No earlier cohort cash flows are added to this separate case.

The stipulated 10% annual shareholder discount rate is a required return for valuing shareholder flows, not a return earned by the assets backing reserves or capital. At that rate, the net present value is −250 + 40/1.10 + 160/1.10² = **−81.40**. The second year releases more than the first, but the time-zero cost is larger on this basis. If the two stipulated expected premiums increase by the same amount, with every other assumption and both balances held fixed, the premium adjustment has present-value factor 1/1.10 + 1/1.10² = 1.735537. The increase needed to reach zero is 81.404959 / 1.735537 = 46.90 per year, giving a break-even aggregate premium of approximately **166.90 thousand per year**. This is a conditional calculation, not a market quotation. Test affordability, acquisition volume, lapse, claims, expenses, tax, capital and competition before choosing a price; a changed price may change take-up and invalidate the fixed-portfolio assumption.

A common error is to subtract the initial 100 capital contribution and also treat its eventual release as new profit without accounting for the changing capital balance. The schedule includes each change once. Another is to subtract the full 50 closing reserve in both years: year two instead releases the opening 50 when the closing reserve falls to zero. A positive year-two cash flow does not establish a positive issue-date value.

**Try a transfer.** If the year-one closing capital is 90 instead of 70, with every other input unchanged and capital still released at year two, what happens to shareholder cash flows and value?

**Feedback.** Year-one capital release falls from 30 to 10, so its cash flow falls to 20; year-two release rises from 70 to 90, so its cash flow rises to 180. The same 100 is returned overall, but 20 arrives one year later. Value falls by 20/1.10 − 20/1.10² = 1.65, to approximately −83.06. This is a timing cost under the chosen rate; it is not a calibrated cost of capital or a prescribed capital requirement.

Sections 3.2 and 3.3 of [ASOP No. 54](https://www.actuarialstandardsboard.org/asops/pricing-of-life-insurance-and-annuity-products/) discuss choosing profitability measures and modelling the cash flows and capital they require. This example is a simplified illustration rather than a prescribed pricing method.

The scripts take each opening balance from the previous close. Change just the year-one closing capital and both releases change. Compare total cash before comparing net present value (NPV). The totals should agree because both scenarios finish with zero capital. All monetary output is in £000.

**Python:**

```python
"""Two-year shareholder cash flows and values in £000."""
import pandas as pd

premium = 120.0
acquisition = 150.0
initial_capital = 100.0
rate = 0.10
years = pd.DataFrame({
    "year": [1, 2],
    "claims": [40.0, 60.0],
    "expenses": [20.0, 20.0],
    "reserve_close": [50.0, 0.0],
    "capital_close": [70.0, 0.0],
}).set_index("year").sort_index()

# Acquisition and the first capital contribution both occur at issue.
initial = -acquisition - initial_capital
discount = (1 + rate) ** -years.index
print(f"Issue cash (£000): {initial:.2f}")


def project(schedule):
    # Every closing balance becomes the next year's opening balance.
    flows = schedule.sort_index().copy()
    reserve = flows["reserve_close"]
    capital = flows["capital_close"]
    flows["reserve_open"] = reserve.shift(fill_value=0)
    flows["reserve_release"] = flows.reserve_open - reserve
    flows["capital_open"] = capital.shift(fill_value=initial_capital)
    flows["capital_release"] = flows.capital_open - capital

    flows["claims_and_maintenance"] = flows.claims + flows.expenses
    flows["cash_to_shareholder"] = (
        premium - flows.claims_and_maintenance
        + flows["reserve_release"] + flows["capital_release"]
    )
    flows["present_value"] = flows["cash_to_shareholder"] * discount
    return flows


# Each extra £1,000 of annual premium adds the sum of the discount factors.
base = project(years)
npv = initial + base["present_value"].sum()
premium_factor = sum(discount)
premium_increase = -npv / premium_factor
required_premium = premium + premium_increase
print("Premium factor and annual increase (£000):",
      premium_factor, premium_increase)
print("Base (£000)")
print(base.round(4).to_string())
print(f"NPV: {npv:.2f}, break-even annual premium: {required_premium:.2f}")

# Delay part of the capital release and revalue the entire schedule.
revised = years.copy()
revised.loc[1, "capital_close"] = 90.0
transfer = project(revised)
transfer_npv = initial + transfer["present_value"].sum()
transfer_change = transfer_npv - npv
delayed_capital = revised.loc[1, "capital_close"] - years.loc[1, "capital_close"]
print("Delayed capital and value lost (£000):", delayed_capital, -transfer_change)
print("Revised capital (£000)")
print(transfer.round(4).to_string())
print(f"Revised NPV: {transfer_npv:.2f}, change: {transfer_change:.2f}")

# With unchanged expiry balances, changing release dates preserves total cash.
base_total = base.cash_to_shareholder.sum()
total_change = base_total - transfer.cash_to_shareholder.sum()
assert abs(total_change) < 1e-8
```

**R:**

```r
# Two-year shareholder cash flows and values in £000.
library(dplyr)

premium <- 120
acquisition <- 150
initial_capital <- 100
rate <- 0.10
years <- tibble(
  year = 1:2,
  claims = c(40, 60),
  expenses = c(20, 20),
  reserve_close = c(50, 0),
  capital_close = c(70, 0)
)

# Acquisition and the first capital contribution both occur at issue.
initial <- -acquisition - initial_capital
cat("Issue cash (£000):", initial, "\n")

# Delay part of the capital release while keeping the expiry balances.
scenarios <- bind_rows(
  base = years,
  revised = years |>
    mutate(capital_close = if_else(year == 1, 90, capital_close)),
  .id = "scenario"
)

# Carry each closing balance forward within its own scenario.
flows <- scenarios |>
  group_by(scenario) |>
  arrange(year, .by_group = TRUE) |>
  mutate(
    reserve_open = lag(reserve_close, default = 0),
    capital_open = lag(capital_close, default = initial_capital),
    reserve_release = reserve_open - reserve_close,
    capital_release = capital_open - capital_close,
    claims_and_maintenance = claims + expenses,
    cash_to_shareholder = premium - claims_and_maintenance +
      reserve_release + capital_release,
    discount = (1 + rate)^(-year),
    present_value = cash_to_shareholder * discount
  )
print(as.data.frame(flows), digits = 9)

# Each extra £1,000 of annual premium adds the sum of the discount factors.
values <- flows |>
  summarise(
    total_cash = initial + sum(cash_to_shareholder),
    npv = initial + sum(present_value),
    premium_factor = sum(discount),
    premium_increase = -npv / premium_factor,
    required_premium = premium + premium_increase
  ) |>
  mutate(change = npv - npv[scenario == "base"])
print(as.data.frame(values), digits = 9)
delayed_capital <- filter(flows, scenario == "revised", year == 1)$capital_close -
  filter(flows, scenario == "base", year == 1)$capital_close
cat("Delayed capital and value lost (£000):", delayed_capital,
    -filter(values, scenario == "revised")$change, "\n")

# With unchanged expiry balances, changing release dates preserves total cash.
stopifnot(diff(range(values$total_cash)) < 1e-8)
```

## Investigating experience before changing assumptions

The 1% mortality assumption is an input to the pricing model. In practice an analyst would compare expected outcomes with experience, investigate data quality and assess whether an assumption change is justified. The [IFoA Continuous Mortality Investigation](https://www.actuaries.org.uk/learn-and-develop/continuous-mortality-investigation/cmi-data/uses-data) describes using experience data to compare actual and expected outcomes. The following synthetic first-year investigation uses the same 1,000 starting policies. It is an illustration of the workflow, not evidence about real mortality.

### From dated records to exposure

The synthetic policy table has 1,000 unique identifiers, all issued on 1 January 2027. Fourteen show termination on 30 June 2027, with the remaining 986 in force at the end of the observation year. A separate claim table records a death on 30 June for each of those 14 policies. Twelve are reported on 1 December 2027; the other two are reported on 1 February 2028, after the initial extract cutoff of 31 January. These dates and identifiers are invented. The termination records are assumed to indicate death, and the final claim table is assumed complete: those are fixture assumptions, not facts established by the code.

| Record or convention | Synthetic value |
|---|---|
| Observation interval | 1 January 2027 inclusive to 1 January 2028 exclusive |
| Policy issue | All 1,000 at the interval start |
| Death termination | 14 on 30 June 2027 |
| Claim report cutoff | 31 January 2028; two reports arrive 1 February |
| Exposure convention | Issue inclusive, termination exclusive, actual days divided by 365 |

The [CMI working paper on mortality data](https://www.actuaries.org.uk/system/files/field/document/cmiwp85-v2.pdf#page=26) describes deriving time at risk from dated entries and exits; the particular interval and actual/365 convention here are illustrative. Under that convention each death contributes 180 days and each other policy 365 days. Thus exposure is 986 + 14 × 180 / 365 = **992.904110 person-years**. The first-day starting cohort remains 1,000; these are different denominators for different measures. The code clips coverage to the observation interval, checks non-negative exposure, identifies claims known at the cutoff and compares them with the termination list. An anti-match identifies policy IDs 13 and 14; their later claim reports explain the discrepancy. Matching the complete claims to terminations and comparing event dates is a reconciliation under the stipulated complete-source assumption. In real work investigate unmatched records, duplicates, coverage changes, event dates and source completeness before accepting either file; a termination is not necessarily a death.

### Compare and interpret

The pricing assumption is a one-year conditional death probability for the 1,000 policies at the start, so it expects 1,000 × 0.01 = 10 deaths. Initially the actual-to-expected ratio is 12 / 10 = 120%; after the two late reports it is 14 / 10 = 140%. The corrected observed one-year death proportion is 14 / 1,000 = 1.4%, versus 1.2% from the incomplete extract. The ratio compares count to expectation, not a probability that the assumption is wrong. The change from 120% to 140% is a reporting correction, not new mortality emerging between two periods.

The corrected central death rate is 14 / 992.904110 = **0.014100 per person-year**. It uses time at risk, while 1.4% uses the closed cohort at the start. The [ONS life-table guide](https://www.ons.gov.uk/peoplepopulationandcommunity/healthandsocialcare/healthandlifeexpectancies/methodologies/guidetocalculatingnationallifetables) distinguishes central rates from death probabilities. Do not compare this central rate directly with the assumed one-year death probability without a conversion model; nor substitute the shortened person-year denominator into the 10 expected deaths, which were derived from the annual probability and initial cohort. These conventions are illustrative, not a universal exposure method.

![Expected deaths 10, initial recorded deaths 12, and corrected deaths 14 among 1,000 starting policies.](figures/experience.svg)

A practitioner should retain the 1% model assumption provisionally while investigating source completeness, cohort definition, age and underwriting mix, and experience over additional years and comparable populations. A single corrected count is too small to establish a trend or justify setting the assumption mechanically to 1.4%. One useful sensitivity, used later in the reserve section, changes mortality to 2% while holding the existing premium fixed; it measures a stipulated scenario, not an estimate derived from these 14 deaths. Document the investigation, decision and date, and revisit them as further evidence becomes available. A next step is to assemble several years of comparable, reconciled exposures and deaths, stratify by age and duration, and compare them with a relevant external table. The choice of how much weight to place on the small portfolio versus external experience requires a justified credibility method and evidence about comparability; this case does not fit such a method or produce a revised best estimate. To see the choice of weight, suppose a comparison table supplies 1% and assign the observed 1.4% and table each weight 0.5. The illustrative blend is 0.5 × 1.4% + 0.5 × 1% = **1.2%**; a weight of zero gives 1%, while a weight of one gives 1.4%. This shows sensitivity to the weight, not a fitted credibility model or a recommendation to adopt 1.2%. The single small cohort, possible non-comparability and uncertainty about late reporting remain material. The decision remains provisional until the broader analysis is done.

The complete examples construct both dated tables, compute exposure and reconcile records. Python requires pandas and R requires dplyr. They check unique identifiers, event matching and dates for this simple fixture; they are not production ingestion or a complete data-quality control system.

Move the report cut-off to 1 February 2028. Both late reports now appear in the initial extract, so the count rises to 14 and no IDs are missing. The time at risk and corrected 1.4% proportion stay fixed. Changing the table probability instead affects the expected count and the blend. The same `table_probability` feeds both.

**Python:**

```python
import pandas as pd


# A synthetic closed cohort: coverage begins 1 January 2027.
start = pd.Timestamp("2027-01-01")
end = pd.Timestamp("2028-01-01")
cutoff = pd.Timestamp("2028-01-31")
death_date = pd.Timestamp("2027-06-30")

policies = pd.DataFrame({"policy_id": range(1, 1001)})
policies["issue_date"] = start
policies["termination_date"] = pd.NaT
policies.loc[policies["policy_id"] <= 14, "termination_date"] = death_date

# Claims are reported separately: two arrive after the extract cutoff.
claims = pd.DataFrame({"policy_id": range(1, 15)})
claims["death_date"] = death_date
claims["reported_date"] = pd.Timestamp("2027-12-01")
claims.loc[claims["policy_id"] >= 13, "reported_date"] = pd.Timestamp(
    "2028-02-01"
)

assert policies["policy_id"].is_unique
assert claims["policy_id"].is_unique
assert claims["policy_id"].isin(policies["policy_id"]).all()

# Count days from issue inclusive to termination exclusive, bounded by the year.
policies["exposure_end"] = (
    policies["termination_date"].fillna(end).clip(upper=end)
)
policies["exposure_start"] = policies["issue_date"].clip(lower=start)
policies["exposure_days"] = (
    policies["exposure_end"] - policies["exposure_start"]
).dt.days
assert (policies["exposure_days"] >= 0).all()
person_years = policies["exposure_days"].sum() / 365

initial_claims = claims.loc[claims["reported_date"] <= cutoff]
terminations = policies.loc[
    policies["termination_date"].notna(),
    ["policy_id", "termination_date"],
]
reconciled = terminations.merge(
    initial_claims[["policy_id", "death_date"]],
    on="policy_id",
    how="left",
    indicator=True,
    validate="one_to_one",
)
missing = reconciled.loc[reconciled["_merge"] == "left_only", "policy_id"]
corrected_claims = claims.merge(
    terminations, on="policy_id", validate="one_to_one"
)
assert len(corrected_claims) == len(claims) == len(terminations)
assert (
    corrected_claims["death_date"] == corrected_claims["termination_date"]
).all()
assert (
    corrected_claims["reported_date"] >= corrected_claims["death_date"]
).all()

table_probability = 0.01
expected = len(policies) * table_probability
initial = len(initial_claims)
corrected = len(corrected_claims)
print(f"person-years={person_years:.6f}; missing IDs={missing.tolist()}")
print(f"expected={expected:g}; initial={initial}; corrected={corrected}")
print(
    f"A/E initial={initial / expected:.2%}; "
    f"corrected={corrected / expected:.2%}"
)
full_year_count = policies.termination_date.isna().sum()
initial_proportion = initial / len(policies)
print(f"Full years={full_year_count}; "
      f"initial death proportion={initial_proportion:.2%}")
observed_proportion = corrected / len(policies)
print(f"corrected observed one-year death proportion={observed_proportion:.4%}")
print(f"corrected central rate={corrected / person_years:.6f} per person-year")

# An illustrative weight, not a calibrated credibility model.
weight = 0.5
illustrative_assumption = (
    weight * observed_proportion + (1 - weight) * table_probability
)
print(f"illustrative weighted assumption={illustrative_assumption:.2%}")

weights = pd.Series([0, weight, 1], name="weight")
blends = weights * observed_proportion + (1 - weights) * table_probability
print("Weight and blended probability:")
print(pd.DataFrame({"weight": weights, "blend": blends}).to_string(index=False))

# Hand benchmarks: 986 full years plus 14 periods of 180 days.
assert abs(person_years - (986 + 14 * 180 / 365)) < 1e-10
assert missing.tolist() == [13, 14]
assert (initial, corrected, expected) == (12, 14, 10)
assert corrected / expected == 1.4
assert observed_proportion == 0.014
assert abs(illustrative_assumption - 0.012) < 1e-12
```

**R:**

```r
library(dplyr)


# A synthetic closed cohort: coverage begins 1 January 2027.
start <- as.Date("2027-01-01")
end <- as.Date("2028-01-01")
cutoff <- as.Date("2028-01-31")
death_date <- as.Date("2027-06-30")

policies <- tibble(policy_id = 1:1000) |>
  mutate(
    issue_date = start,
    termination_date = if_else(policy_id <= 14, death_date, as.Date(NA))
  )

# Claims are reported separately: two arrive after the extract cutoff.
claims <- tibble(policy_id = 1:14) |>
  mutate(
    death_date = death_date,
    reported_date = if_else(
      policy_id >= 13, as.Date("2028-02-01"), as.Date("2027-12-01")
    )
  )

stopifnot(!anyDuplicated(policies$policy_id))
stopifnot(!anyDuplicated(claims$policy_id))
stopifnot(all(claims$policy_id %in% policies$policy_id))

# Count days from issue inclusive to termination exclusive, bounded by the year.
policies <- policies |>
  mutate(
    exposure_start = pmax(issue_date, start),
    exposure_end = pmin(coalesce(termination_date, end), end),
    exposure_days = as.numeric(exposure_end - exposure_start)
  )
stopifnot(all(policies$exposure_days >= 0))
person_years <- sum(policies$exposure_days) / 365

initial_claims <- claims |> filter(reported_date <= cutoff)
terminations <- policies |> filter(!is.na(termination_date))
missing <- anti_join(terminations, initial_claims, by = "policy_id")
corrected_claims <- inner_join(
  claims, terminations, by = "policy_id", relationship = "one-to-one"
)
stopifnot(
  nrow(corrected_claims) == nrow(claims),
  nrow(claims) == nrow(terminations)
)
stopifnot(all(corrected_claims$death_date == corrected_claims$termination_date))
stopifnot(all(corrected_claims$reported_date >= corrected_claims$death_date))

table_probability <- 0.01
expected <- nrow(policies) * table_probability
initial <- nrow(initial_claims)
corrected <- nrow(corrected_claims)
cat(sprintf("person-years=%.6f; missing IDs=%s\n", person_years,
            paste(missing$policy_id, collapse = ", ")))
cat(sprintf(
  "expected=%g; initial=%d; corrected=%d\n", expected, initial, corrected
))
cat(sprintf("A/E initial=%.2f%%; corrected=%.2f%%\n", 100 * initial / expected,
            100 * corrected / expected))
full_year_count <- sum(is.na(policies$termination_date))
initial_proportion <- initial / nrow(policies)
cat(sprintf("Full years=%d; initial death proportion=%.2f%%\n",
            full_year_count, 100 * initial_proportion))
observed_proportion <- corrected / nrow(policies)
cat(sprintf(
  "corrected observed one-year death proportion=%.4f%%\n",
  100 * observed_proportion
))
cat(sprintf(
  "corrected central rate=%.6f per person-year\n", corrected / person_years
))

# An illustrative weight, not a calibrated credibility model.
weight <- 0.5
illustrative_assumption <- weight * observed_proportion +
  (1 - weight) * table_probability
cat(sprintf(
  "illustrative weighted assumption=%.2f%%\n", 100 * illustrative_assumption
))

weights <- c(0, weight, 1)
blends <- weights * observed_proportion + (1 - weights) * table_probability
print(data.frame(weight = weights, blend = blends))

# Hand benchmarks: 986 full years plus 14 periods of 180 days.
stopifnot(abs(person_years - (986 + 14 * 180 / 365)) < 1e-10)
stopifnot(identical(missing$policy_id, 13:14))
stopifnot(initial == 12, corrected == 14, expected == 10)
stopifnot(corrected / expected == 1.4)
stopifnot(observed_proportion == 0.014)
stopifnot(abs(illustrative_assumption - 0.012) < 1e-12)
```

## Making assumptions useful for a life contract

The preceding case is a ten-year term assurance: it pays only if death occurs during cover. The same person might instead buy a life annuity to protect income against living longer, or whole-life assurance for a death benefit without a fixed ten-year expiry. These contracts do not merely label the same risk differently. Higher mortality tends to increase the term assurance's expected claims but reduces the number of survival-contingent annuity payments. Whether an individual needs either contract depends on their circumstances; neither expected cost alone nor the buyer's age establishes suitability.

### Underwriting changes who enters the table

The case labels its cohort age 40 but stipulates a flat mortality rate. A real insurer must ask what lives are represented. Imagine two otherwise similar offers: one requires health questions and further evidence for some applicants; the other asks fewer questions and is available more quickly. If people know relevant information the insurer does not, the mix of people who apply, accept an offer and remain insured can differ between offers. The additional information can improve risk classification, but adds time, expense and potential barriers to access; it does not eliminate unexpected deaths or guarantee that every classification is correct.

A table derived from extensively underwritten policies is therefore not automatically suitable for a lightly underwritten cohort. Nor is the mortality of all residents necessarily the mortality of applicants who chose to buy insurance. The [SOA Research Institute's underwriting study](https://www.soa.org/globalassets/assets/files/resources/research-report/2020/simplified-issue-underwriting.pdf) reports practitioners' use of industry tables, adjustments and monitoring in simplified-issue business; its surveyed practices are context, not a recommendation that those assumptions apply to this case. Ask what changed in distribution, eligibility, applicant evidence and the share of offers accepted before attributing an observed difference to the underwriting rule itself. Selection can change after issue too: people who expect to need cover may be more likely to retain it, so the remaining lives are not a random sample of initial entrants.

Health evidence can also affect the terms of a rider, a benefit added to the life policy. Suppose an applicant discloses a previous illness. Check which evidence the insurer needs for the death benefit and which it needs for the rider. If the policy later pays for a qualifying critical illness, an accelerated rider brings part of the death benefit forward and reduces the cover left for beneficiaries. An additional rider pays separately and leaves the death benefit intact under these terms. To project both payments, check the covered diagnosis, any waiting or survival period, exclusions, the amount payable and what remains after a claim. The [health insurance primer](../primer_actuarial_health_insurance/primer_actuarial_health_insurance.html) develops disability, critical illness and long-term care examples.

### Choosing and challenging a mortality basis

Start by defining the use: a pricing assumption for new business is not automatically suitable for financial reporting or a regulatory calculation. For pricing this case, identify a reference dataset with comparable product, underwriting, age, duration since issue, benefit size and market. Examine whether rates vary with attained age and duration rather than simply multiplying an aggregate rate by a single factor. A select-and-ultimate table distinguishes time since underwriting from attained age; the select effect may change with underwriting practice and need not follow one fixed duration. The [SOA select-period study](https://www.soa.org/globalassets/assets/Files/Research/Projects/research-2014-select-period-mortality.pdf) reports varied assumptions and advises examining both level and slope in light of each company's circumstances; its older survey is evidence of variation, not current market rates.

Now return to the case's experience check: corrected claims are above the expected number based on the stipulated assumption. Before changing the rate, reconcile claim dates and exposure, assess reporting delays, check whether underwriting or distribution changed, and compare the affected durations and classes with a suitable external benchmark. A single observed-to-expected ratio is a diagnostic signal, not a self-explanatory new mortality table. The cause might be a data correction, random variation, a different mix, or a genuine change in mortality; several can coexist.

Credibility formalises how much information an experience sample contributes relative to a chosen reference or prior estimate. More observations do not fix a systematically unsuitable comparison group. Nor does a single credibility weight reveal whether the ages and durations in the sample match future business. Examine variation, concentration of claims and the choice of reference, then retain judgement and sensitivity analysis. The [SOA credibility practice paper](https://www.soa.org/globalassets/assets/files/research/projects/research-cred-theory-pract.pdf) emphasises that the base estimate influences the outcome and that an aggregate mortality ratio alone is insufficient for the methods discussed. Its 2009 methods discussion illustrates a framework; it does not supply a current calibrated weight for this synthetic portfolio.

#### A flat multiplier can hide a shape problem

The existing case's correction from 12 reported deaths to 14 reconciled deaths changes its first-year count; it does not reveal how mortality varies by duration. For a separate, deliberately stipulated two-duration investigation, suppose each row contains 500 policies in force at the beginning of a year, with no exits other than death. Reference rates are conditional annual death probabilities and deaths are counted over that year. The 500 is an initial policy count, not person-years of exposure. The rows are different populations, not a division of those 14 case deaths.

\PrimerNeedSpace{12\baselineskip}

| Duration | Exposures | Reference annual probability | Expected deaths | Observed deaths |
|---|---:|---:|---:|---:|
| Early select | 500 | 1% | 5 | 10 |
| Later ultimate | 500 | 2% | 10 | 10 |
| Total | 1,000 | — | 15 | 20 |

A flat adjustment of observed to expected is 20/15 = 4/3. It fits the aggregate 20 deaths exactly, but predicts 6⅔ early deaths and 13⅓ later deaths. Observed minus adjusted is therefore +3⅓ early and −3⅓ later. The reference later-to-early probability ratio remains two under a common multiplier, whereas the two observed proportions are equal. A good aggregate fit has hidden a duration-pattern discrepancy; using it without inspection would project the reference slope rather than the observed one.

This is not evidence that the underlying rates are equal: ten events in each row are sparse, and the rows can differ in age, underwriting, selection, period or data quality. First check cohort composition and exposure definitions, then compare a suitable external reference and further years of experience. Consider alternative duration patterns and test their pricing and reserve consequences. Credibility calibration, statistical uncertainty intervals and a fitted basis are outside this illustration. The SOA select-period study supports checking both level and slope; it does not validate these invented numbers.

Independent arithmetic: 500 × 1% = 5, 500 × 2% = 10, and multiplying each by 4/3 gives 20/3 and 40/3, which sum to 20. The following standalone examples reproduce the arithmetic.

The final stages of these scripts also reproduce the separate credibility, constant-force and lapse comparisons in the next section. They use their own study sizes and do not pool the two duration groups with those examples.

**Python:**

```python
from math import exp
import pandas as pd

# Each row represents 500 policies at the start of an observation year.
experience = pd.DataFrame(
    {
        "duration": ["early select", "later ultimate"],
        "exposure": [500, 500],
        "reference_rate": [0.01, 0.02],
        "observed_deaths": [10, 10],
    }
)

# Apply each duration-specific reference rate to its exposed policies.
experience["expected_deaths"] = (
    experience["exposure"] * experience["reference_rate"]
)

# Fit one aggregate multiplier, then inspect the residual by duration.
multiplier = (
    experience["observed_deaths"].sum()
    / experience["expected_deaths"].sum()
)

experience["flat_adjusted_expected"] = (
    experience["expected_deaths"] * multiplier
)
experience["observed_minus_adjusted"] = (
    experience["observed_deaths"] - experience["flat_adjusted_expected"]
)

experience["observed_rate"] = experience.observed_deaths / experience.exposure
by_duration = experience.set_index("duration")
slope = (by_duration.loc["later ultimate", "reference_rate"]
         / by_duration.loc["early select", "reference_rate"])
print("Totals: opening, expected, observed and adjusted deaths:",
      experience.exposure.sum(), experience.expected_deaths.sum(),
      experience.observed_deaths.sum(), experience.flat_adjusted_expected.sum())
print("Reference later-to-early ratio:", slope)
print(experience.to_string(index=False))
print(f"Aggregate multiplier: {multiplier:.6f}")

# Separate monitoring examples. Keep the study size fixed when changing tolerance.
expected_events = 384.16
local_rate, external_rate = 0.012, 0.01
for tolerance in (0.05, 0.025):
    threshold = (1.96 / tolerance) ** 2
    weight = min(1, (expected_events / threshold) ** 0.5)
    blend = weight * local_rate + (1 - weight) * external_rate
    print("Tolerance, threshold, weight and blended rate:",
          tolerance, threshold, weight, blend)

# Convert the illustrative central rate under a constant force.
force, steps, lives = 0.01, 12, 100000
monthly_survival = (1 - force / steps) ** steps
annual_survival = exp(-force)
annual_death = 1 - annual_survival
survivors = lives * annual_survival
deaths = lives * annual_death
print("Steps, approximate survival, limiting survival "
      "and annual death probability:", steps,
      monthly_survival, annual_survival, annual_death)
print("Expected deaths and survivors:", deaths, survivors)

# Separate opening cohort, with no person-year conversion.
opening, lapses, expected_rate = 800, 24, 0.04
observed_rate = lapses / opening
expected_lapses = opening * expected_rate
actual_to_expected = lapses / expected_lapses
print("Transfer: lapse rate, expected lapses, A/E:",
      observed_rate, expected_lapses, actual_to_expected)

# Independent hand benchmarks: 20/15, 10 - 20/3, and 10 - 40/3.
assert abs(multiplier - 4 / 3) < 1e-12
assert slope == 2 and experience.observed_rate.eq(0.02).all()
assert abs(threshold - 6146.56) < 1e-8 and abs(weight - 0.25) < 1e-12
assert abs(blend - 0.0105) < 1e-12
assert abs(survivors - 99004.9833749168) < 1e-8
assert expected_lapses == 32 and actual_to_expected == 0.75
assert abs(by_duration.loc["early select", "observed_minus_adjusted"]
           - 10 / 3) < 1e-12
assert abs(by_duration.loc["later ultimate", "observed_minus_adjusted"]
           + 10 / 3) < 1e-12
```

**R:**

```r
library(dplyr)

# Each row represents 500 policies at the start of an observation year.
experience <- tibble(
  duration = c("early select", "later ultimate"),
  exposure = c(500, 500),
  reference_rate = c(0.01, 0.02),
  observed_deaths = c(10, 10)
)

# Apply each duration-specific reference rate to its exposed policies.
experience <- experience |>
  mutate(expected_deaths = exposure * reference_rate)

# Fit one aggregate multiplier, then inspect the residual by duration.
multiplier <- sum(experience$observed_deaths) / sum(experience$expected_deaths)

experience <- experience |>
  mutate(
    flat_adjusted_expected = expected_deaths * multiplier,
    observed_minus_adjusted = observed_deaths - flat_adjusted_expected
  )

experience <- experience |> mutate(observed_rate = observed_deaths / exposure)
early <- filter(experience, duration == "early select")
later <- filter(experience, duration == "later ultimate")
slope <- later$reference_rate / early$reference_rate
print(list(opening = sum(experience$exposure),
           expected = sum(experience$expected_deaths),
           observed = sum(experience$observed_deaths),
           adjusted = sum(experience$flat_adjusted_expected), slope = slope))
print(as.data.frame(experience), digits = 9)
cat(sprintf("Aggregate multiplier: %.6f\n", multiplier))

# Separate monitoring examples. Keep the study size fixed when changing tolerance.
expected_events <- 384.16
local_rate <- 0.012
external_rate <- 0.01
for (tolerance in c(0.05, 0.025)) {
  threshold <- (1.96 / tolerance)^2
  weight <- min(1, sqrt(expected_events / threshold))
  blend <- weight * local_rate + (1 - weight) * external_rate
  print(list(tolerance = tolerance, threshold = threshold,
             weight = weight, blend = blend))
}

# Convert the illustrative central rate under a constant force.
force <- 0.01
steps <- 12
lives <- 100000
monthly_survival <- (1 - force / steps)^steps
annual_survival <- exp(-force)
annual_death <- 1 - annual_survival
survivors <- lives * annual_survival
deaths <- lives * annual_death
print(list(monthly_survival = monthly_survival, annual_survival = annual_survival,
           annual_death = annual_death, deaths = deaths, survivors = survivors))

# Separate opening cohort, with no person-year conversion.
opening <- 800
lapses <- 24
expected_rate <- 0.04
observed_rate <- lapses / opening
expected_lapses <- opening * expected_rate
actual_to_expected <- lapses / expected_lapses
print(list(observed_rate = observed_rate, expected_lapses = expected_lapses,
           actual_to_expected = actual_to_expected))

# Independent hand benchmarks: 20/15, 10 - 20/3, and 10 - 40/3.
stopifnot(abs(multiplier - 4 / 3) < 1e-12)
stopifnot(slope == 2, all(experience$observed_rate == 0.02),
          abs(threshold - 6146.56) < 1e-8, weight == 0.25,
          abs(blend - 0.0105) < 1e-12,
          abs(survivors - 99004.9833749168) < 1e-8,
          expected_lapses == 32, actual_to_expected == 0.75)
stopifnot(abs(early$observed_minus_adjusted - 10 / 3) < 1e-12)
stopifnot(abs(later$observed_minus_adjusted + 10 / 3) < 1e-12)
```

### A lapse competes with a death claim

As in the pricing case, death and lapse are mutually exclusive events conditional on being in force at the start of the year. A lapse stops subsequent premiums; claim and surrender terms depend on the contract. Do not automatically add rates estimated separately in no-death and no-lapse populations: timing, convention and dependence determine the joint probabilities. Lower persistency reduces future premiums and expenses as well as future claims; its effect on value depends on which change dominates. If healthier lives leave disproportionately, mortality among remaining policies can rise. Test combined mortality and lapse scenarios and state their limitations.

### Monitoring and deciding what to change

A useful monitoring cycle begins by agreeing the question and population before calculating a ratio: which policies, time window, exposures, claim status and benefit amounts belong in the comparison? The preceding investigation illustrates reconciling policy, claim and termination sources, including deaths reported after the observation date. The [CMI description of its data uses](https://www.actuaries.org.uk/learn-and-develop/continuous-mortality-investigation/cmi-data/uses-data) identifies comparison of actual and expected experience as a purpose of its investigations; it does not certify the case's synthetic rates.

Then separate descriptive evidence from a decision. A shortfall in reported claims may indicate delay, changing exposure or lower mortality. Investigate before updating; if evidence is weak, retain a defensible baseline while documenting alternative scenarios and the information that would change the decision. If a credible change is supported, update the projection appropriate to its purpose and recompute pricing and reserve sensitivity without rewriting the existing policy's contractual premium. Record the date, dataset, method, exclusions, uncertainty, reviewer and next review trigger. Check later whether the decision improved predictions, and do not treat a good fit to the same data used to choose the assumption as independent validation.

These are teaching decisions, not a fitted experience study, underwriting manual or professional standard. The synthetic cohort lacks detailed policy histories, underwriting evidence and enough information to calibrate a mortality or lapse model. The cited studies are historical examples; legal, professional, data and market requirements must be checked for the actual jurisdiction and date. The two-duration calculations use stipulated inputs and do not produce a calibrated assumption.



### Turning experience into assumptions

A monitoring report should first reconcile the population and then explain what changed relative to the basis used for a decision. Consider an invented one-year portfolio with 1,000 policies at the start, no entries, 20 deaths, 30 lapses and 950 policies at the end. All exits occur at the year end, so the cohort contributes 1,000 policy-years. Events are mutually exclusive and the record assigns each exit to its first event. The reconciliation 1,000 − 20 − 30 = 950 checks the count, although it cannot establish that the event classifications or dates are correct. Late notifications, reinstatements and duplicate records need explicit rules and reconciliation to source systems.

The observed competing lapse probability on this opening cohort is 30/1,000 = 3%. If the prior basis expected 2% for this same cohort and period, expected lapses are 20 and actual-to-expected (A/E) is 30/20 = 150%. This does not mean that each policy was 50% more likely to lapse, nor does it identify a cause. Compare duration, product, premium changes and distribution channel against their own expected counts before changing an assumption. The opening-count denominator is appropriate to this complete cohort's one-year competing probability; a study with entries and exits throughout the year may use policy-years to estimate a central rate, which is not the same quantity. The observed 3% is not a standalone lapse probability with death removed. More lapses can reduce future premiums as well as future claims; the direction of their effect on value depends on policy terms and the valuation basis.

Suppose maintenance expenses are £24,000 for 1,000 policy-years. Actual cost is £24 per policy-year against an expected £20, giving an adverse £4,000. Separate acquisition from maintenance, identify fixed and variable costs, and investigate allocation, inflation and unusual projects before projecting £24 indefinitely. A unit cost can rise when volumes fall even if total overhead is unchanged. The denominator must correspond to the expense and period: a claim-handling cost may be better related to claims than policy-years.

For investment monitoring, suppose opening assets of £1 million become £1.04 million with no external flows, on a consistent market-value basis and before fees and tax. Total return is 4%; against 3% on the same opening assets the favourable difference is £10,000. With contributions or benefit payments during the year, timing matters: simply dividing the change in asset value by opening assets would mix return with flows. Check the asset scope, valuation dates, income, fees and benchmark; distinguish realised income from market-value movements. This isolated comparison is not an attribution of total insurance profit, because liabilities and other experience may also change.

The scripts report actual less expected for both amounts. A negative cost difference saves money, while a negative investment difference indicates a shortfall. At £19,000 maintenance cost, the difference is −£1,000 and the cost is £19 per policy-year.

**How much weight should local data receive?** In a separate study the observed mortality rate is 1.2% and the comparable external rate is 1.0%. Credibility is the weight given to local experience when blending the two rates. To choose a weight by the limited-fluctuation method, first ask how much experience would make the local rate sufficiently stable on its own. Here we want a count within 5% of its expected value in about 95% of repetitions of the study. For 400 expected deaths, the tolerance would be 20 deaths either side of 400. It is a relative tolerance, so at a rate of 1% it corresponds to 0.05 percentage points.

For independent lives with the same one-year death probability, each life can contribute either zero or one death. The resulting count has a binomial distribution. For many lives and a small probability we approximate it by a **Poisson** count, a model for the number of rare events in a fixed exposure. If the expected count is $n$, the Poisson variance, the average squared deviation from the mean, is also $n$. The standard deviation, a measure of spread in counts, is therefore $\sqrt{n}$. The exact binomial variance is $n(1-q)$ for annual probability $q$. Ignoring this factor has little effect at 1% but would overstate the spread appreciably at 50%.

For a large expected count the distribution is approximately bell-shaped. The standard normal distribution measures distance from the mean in standard deviations. Its 97.5th percentile, or quantile, is about 1.96, meaning 97.5% lies below that point. Symmetry leaves 2.5% below −1.96 and 2.5% above 1.96. Thus the central 95% spans about $1.96\sqrt{n}$ deaths either side of the mean. At 400 expected deaths this is about 39, wider than the permitted 20. Full credibility requires $1.96\sqrt{n} \leq 0.05n$. Dividing by $\sqrt{n}$ and squaring gives the threshold $(1.96/0.05)^2 = 1,536.64$ expected events.

Suppose the study has 384.16 expected events, one quarter of this threshold. Because relative spread falls as $1/\sqrt{n}$, the local rate fluctuates about twice as much as the target permits. The conventional square-root rule gives it weight $\sqrt{384.16/1,536.64}=0.5$, capped at one for studies above the threshold. This halves the local fluctuation if we hold the reference fixed. The blend is 0.5 × 1.2% + 0.5 × 1.0% = **1.1%**. Halving the permitted error to 2.5% would quadruple the threshold and halve the weight to 0.25, giving 1.05%. Choosing the tolerance is a judgement.

The calculation addresses random fluctuation in counts. A biased reference, dependence between lives, or changing mix can invalidate the decision. Unequal benefit amounts require a separate analysis of monetary variation. Sections 2.2.2–2.2.3 of the [Society of Actuaries' credibility study](https://www.soa.org/globalassets/assets/files/resources/tables-calcs-tools/credibility-methods-life-health-pensions.pdf#page=11) compare the Poisson and binomial calculations using a 90% criterion. We chose 95% and a stipulated expected count here.

**From observations to a mortality table.** Consider synthetic central exposures of 10,000 person-years at each of ages 40, 41 and 42, with 80, 120 and 100 deaths respectively. The crude central rates are 0.8%, 1.2% and 1.0%. As a deliberately simple smoothing illustration, the centred three-age average for age 41 is 1.0%; equal exposures make it the same as 300/30,000. It is not a complete graduated table. Unequal exposures require an appropriate weighted method, and smoothing can hide a real pattern as well as reduce noise. Check the fit and residuals, and decide how to handle boundaries, sparse ages, selection and differences between the observed and intended populations. The [Continuous Mortality Investigation](https://blog.actuaries.org.uk/the-cmi-s-approach-to-the-use-of-2020-2021-data/) describes graduation and extension where data are limited; its [table guidance](https://www.actuaries.org.uk/learn-and-develop/continuous-mortality-investigation/cmi-working-papers/annuities/cmi-wp-21-22) stresses fitness for purpose.

The smoothed rate is deaths per person-year. To convert it to a probability, suppose the **force of mortality**, the instantaneous death rate conditional on being alive, stays constant throughout the year. On this basis we use the central rate $m=0.01$ per year to estimate that force. Over a short interval of length $1/k$ years, a survivor's death probability is approximately $m/k$. Surviving all $k$ intervals therefore has probability approximately $(1-m/k)^k$. As the intervals shrink, this product approaches the exponential $\exp(-m)$. For example, twelve monthly steps give $(1-0.01/12)^{12}=0.990046$ against the limiting survival probability 0.990050. Subtract survival from one to obtain the annual death probability $q=1-\exp(-m)=0.00995017$. A hypothetical 100,000 lives at the start then yield 995.02 expected deaths and 99,004.98 survivors. These fractional values are expectations. A different within-year mortality model gives a different conversion; a period table also does not by itself project future mortality improvements. Record the population, calendar period, age and exposure definitions and any projection separately so a reviewer can judge whether the result fits the application.

**Transfer.** A comparable cohort has 800 opening policies and 24 lapses; its expected competing lapse probability was 4%. What are the observed rate and A/E, and does the result justify assuming future lapse is 3%?

**Feedback.** The observed rate is 24/800 = 3%; expected lapses are 32, so A/E is 75%. This alone does not justify a future 3% assumption: check cohort mix, completeness, random variation and any change in conditions. The 3% here is a competing probability on an opening cohort, not a central rate or a standalone decrement.

The chart compares the three crude rates with the illustrative smoothed value at age 41.

![Crude mortality rates at ages 40, 41 and 42 are 0.8%, 1.2% and 1.0%. The smoothed rate at age 41 is 1.0%.](figures/mortality-experience.svg)

\PrimerNeedSpace{6\baselineskip}

**Python:**

```python
"""Synthetic experience study; monetary amounts are pounds."""
import math

import pandas as pd

# Reconcile event counts before interpreting the observed lapse rate.
portfolio = pd.DataFrame({
    "opening": [1000],
    "deaths": [20],
    "lapses": [30],
    "closing": [950],
    "policy_years": [1000],
    "maintenance_cost": [24000],
})

assert (portfolio.opening - portfolio.deaths - portfolio.lapses
        == portfolio.closing).all()
observed_lapse_rate = portfolio.lapses.sum() / portfolio.opening.sum()
expected_lapses = (portfolio.opening * 0.02).sum()
lapse_actual_to_expected = portfolio.lapses.sum() / expected_lapses

# Compare costs on the same exposure and investment values on the same basis.
expense_per_year = (portfolio.maintenance_cost.sum()
                    / portfolio.policy_years.sum())
expense_variance = (portfolio.maintenance_cost.sum()
                    - portfolio.policy_years.sum() * 20)
opening_assets = 1_000_000
closing_assets = 1_040_000
investment_return = closing_assets / opening_assets - 1
investment_variance = closing_assets - opening_assets * 1.03

# Equal exposures make this simple average equal to the pooled central rate.
table = pd.DataFrame({
    "age": [40, 41, 42],
    "exposure": [10000, 10000, 10000],
    "deaths": [80, 120, 100],
})
table["crude_rate"] = table.deaths / table.exposure
smoothed_rate = table.crude_rate.mean()
annual_probability = -math.expm1(-smoothed_rate)
expected_deaths = 100000 * annual_probability

# The chosen tolerance determines the limited-fluctuation threshold.
normal_cutoff = 1.96  # Central 95% of the standard normal distribution.
tolerance = 0.05
full_credibility = (normal_cutoff / tolerance) ** 2
expected_claims = 384.16  # Separate stipulated study size.
weight = min(1, math.sqrt(expected_claims / full_credibility))
reference_rate = 0.01
weighted_rate = weight * 0.012 + (1 - weight) * reference_rate
permitted_points = 100 * reference_rate * tolerance
print("Permitted deviation (percentage points):", permitted_points)

# Illustrate the normal approximation at a separate count of 400.
count = 400
spread = normal_cutoff * math.sqrt(count)
permitted = tolerance * count
print("Count, approximate half-width and permitted deviation:",
      count, spread, permitted)
print("Expected survivors under the constant force:", 100000 - expected_deaths)

# Check independent identities and simple arithmetic benchmarks.
pooled_rate = table.deaths.sum() / table.exposure.sum()
assert math.isclose(smoothed_rate, pooled_rate)
assert math.isclose(math.exp(-smoothed_rate), 1 - annual_probability)
assert 0 <= weight <= 1
assert math.isclose(investment_variance, 10000)

print(f"Lapses: {observed_lapse_rate:.1%}, "
      f"A/E {lapse_actual_to_expected:.0%}")
print(f"Maintenance: £{expense_per_year:.2f} per policy-year; "
      f"actual less expected (£): {expense_variance:+,.0f}")
print(f"Investment: {investment_return:.1%}; "
      f"actual less expected (£): {investment_variance:+,.0f}")
print(table.to_string(index=False))
print(f"Smoothed central rate {smoothed_rate:.3%}; "
      f"q {annual_probability:.5%}; deaths {expected_deaths:.2f}")
print(f"Full credibility at {full_credibility:.2f} expected events")
print(f"Credibility weight {weight:.2f}; weighted rate {weighted_rate:.2%}")
```

**R:**

```r
# Synthetic experience study; monetary amounts are pounds.
library(dplyr)

# Reconcile event counts before interpreting the observed lapse rate.
portfolio <- tibble(
  opening = 1000,
  deaths = 20,
  lapses = 30,
  closing = 950,
  policy_years = 1000,
  maintenance_cost = 24000
)

stopifnot(with(portfolio, all(opening - deaths - lapses == closing)))
observed_lapse_rate <- sum(portfolio$lapses) / sum(portfolio$opening)
expected_lapses <- sum(portfolio$opening * 0.02)
lapse_actual_to_expected <- sum(portfolio$lapses) / expected_lapses

# Compare costs on the same exposure and investment values on the same basis.
expense_per_year <- sum(portfolio$maintenance_cost) /
  sum(portfolio$policy_years)
expense_variance <- sum(portfolio$maintenance_cost) -
  sum(portfolio$policy_years) * 20
opening_assets <- 1000000
closing_assets <- 1040000
investment_return <- closing_assets / opening_assets - 1
investment_variance <- closing_assets - opening_assets * 1.03

# Equal exposures make this simple average equal to the pooled central rate.
table <- tibble(
  age = 40:42,
  exposure = rep(10000, 3),
  deaths = c(80, 120, 100)
) |>
  mutate(crude_rate = deaths / exposure)
smoothed_rate <- mean(table$crude_rate)
annual_probability <- -expm1(-smoothed_rate)
expected_deaths <- 100000 * annual_probability

# The chosen tolerance determines the limited-fluctuation threshold.
normal_cutoff <- 1.96  # Central 95% of the standard normal distribution.
tolerance <- 0.05
full_credibility <- (normal_cutoff / tolerance)^2
expected_claims <- 384.16  # Separate stipulated study size.
weight <- min(1, sqrt(expected_claims / full_credibility))
reference_rate <- 0.01
weighted_rate <- weight * 0.012 + (1 - weight) * reference_rate
permitted_points <- 100 * reference_rate * tolerance
cat("Permitted deviation (percentage points):", permitted_points, "\n")

# Illustrate the normal approximation at a separate count of 400.
count <- 400
spread <- normal_cutoff * sqrt(count)
permitted <- tolerance * count
print(list(count = count, spread = spread, permitted = permitted,
           survivors = 100000 - expected_deaths))

# Check independent identities and simple arithmetic benchmarks.
pooled_rate <- sum(table$deaths) / sum(table$exposure)
stopifnot(isTRUE(all.equal(smoothed_rate, pooled_rate)))
stopifnot(isTRUE(all.equal(exp(-smoothed_rate), 1 - annual_probability)))
stopifnot(weight >= 0, weight <= 1)
stopifnot(isTRUE(all.equal(investment_variance, 10000)))

cat(sprintf("Lapses: %.1f%%, A/E %.0f%%\n",
            100 * observed_lapse_rate, 100 * lapse_actual_to_expected))
cat(sprintf("Maintenance: £%.2f per policy-year; actual less expected (£): %+.0f\n",
            expense_per_year, expense_variance))
cat(sprintf("Investment: %.1f%%; actual less expected (£): %+.0f\n",
            100 * investment_return, investment_variance))
print(table)
cat(sprintf("Smoothed rate %.3f%%; q %.5f%%; deaths %.2f\n",
            100 * smoothed_rate, 100 * annual_probability, expected_deaths))
cat("Full credibility at", full_credibility, "expected events\n")
cat(sprintf("Credibility weight %.2f; weighted rate %.2f%%\n",
            weight, 100 * weighted_rate))
```

## Pricing a promise and tracking its reserve

The section “From a life insurance promise to a premium” priced the ten-year death benefit using the unrounded gross premium £1,000.873786. Now consider an existing policy that remains in force: its contractual premium is fixed, but its remaining cash flows change as time passes. Continue with 1% annual conditional mortality, no lapse and 3% effective annual interest. Write q = 0.01, p = 0.99 and v = 1/1.03.

### What remains after four years?

A reserve measures future cash flows for a policy still in force, conditional on being alive at the valuation date. Let V_t be the prospective value immediately before premium at time t. Set V_10=0 because cover and premium payments have ended. On the original basis, with the gross premium fixed and the £10 profit allowance excluded from future outgo,

$$
V_t = 100000 q v + p v V_{t+1} - 1000.873786 + 20.
$$

The first term is next year's expected claim discounted; the second is the expected reserve for survivors discounted. Subtract the premium due now and add the expense due now. Working backwards yields V_5 = -£46.26 and V_4 = -£54.47. Negative values arise because the gross premium contains a loading for future profit which is not an outgo in this reserve calculation. They are a legitimate result of this simplified mathematical basis; a reporting framework may impose different rules. They do not mean the insurer can pay negative claims.

Reconcile one year per policy in force at time 4. Start with V_4, collect the gross premium, pay £20 expense and accumulate the balance at 3%. This produces approximately £954.20 at year end. Expected death claims are £1,000 per opening policy; the remaining amount equals p times V_5, approximately -£45.80. Equivalently, (V_4 + premium - 20) × 1.03 = 100000q + pV_5. The negative survivor reserve makes this identity possible. Do not divide by p until the final step, where it converts the total for opening policies to the value per surviving policy.

The reserve is not the price of buying cover at year four: the existing contract already fixes the premium. Changing the valuation mortality or interest basis while retaining that premium changes the projected future flows and reserve. Nor is this reserve automatically an accounting liability or solvency requirement. Data quality, selection, lapses, expenses, guarantees, capital and tax matter in practice; none is calibrated here. The [IFRS 17 standard](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/) describes its own grouping, fulfilment cash flows and service margin.

For a lapse roll-forward, instead stipulate competing annual probabilities of 1% death and 2% lapse, a zero surrender payment, and 97% remaining in force. Keep the same premium, expense, interest and reserve basis. The six-year and five-year values immediately before premium are respectively $V_4=-£51.911839$ and $V_5=-£44.504323$. Per policy in force at time four, the accumulated opening balance is $(V_4+1,000.873786-20)\times1.03=£956.830806$. At year end this equals the £1,000 expected death claim plus $0.97V_5=-£43.169194$ for continuing policies; the lapse contribution is $0.02\times£0=£0$. The lapse probability reduces the number carrying the next reserve; it does not create an additional cash payment under these terms. The figures follow independently from $V_t=-10\sum_{k=0}^{9-t}(0.97/1.03)^k$, because the fixed net premium still equals the discounted one-year expected death claim on this flat basis.

The effect is not always a positive release: here the next reserve is negative, so removing a continuing policy also removes a negative value. A positive surrender payment, different mortality or expense assumptions, or a different reserve basis would change the calculation. The equation uses probabilities conditional on being in force at the start and assumes the stipulated competing events; it is not a general rule for separately estimated decrement rates.

### Try a roll-forward diagnosis

A colleague checks a policy still in force at time 4 on the same gross-premium reserve basis. They use $V_4=-54.467738$, $V_5=-46.264414$, 3% interest, £20 start-of-year expense and 1% death probability, but write $(V_4-20)\times1.03=1000+0.99V_5$. The two sides do not agree. Before reading the feedback below, calculate the discrepancy, identify the omitted cash flow and repair the equation. Why does simply changing $V_5$ to force equality answer the wrong question?

### Independent checks

The geometric sum gives a = (1-(pv)^10)/(1-pv), and B = 100000 q v a, so the net premium must be 100000 q v = £970.873786 irrespective of term *only under these flat assumptions and timing*. The gross premium exceeds net plus expense by £10. Therefore, under the stated reserve basis V_t = -10 Σ(k=0 to 9-t)(pv)^k; in particular V_0=-10a and V_10=0. This closed form is separate from the backward recursion and checks every reserve, not just the year-four movement. At q=0 the net premium should be zero. At i=0 the discount factors should all be one. These are diagnostic identities, not evidence that the assumptions reflect a population.

The standalone pandas and tidyverse files print the complete annual schedule and test the closed-form price, initial reserve and roll-forward. Their results should agree, but agreement between them is not by itself independent evidence.


### Roll-forward feedback

The colleague's left side is approximately £−76.70; the right side is £954.20. The gap is £1,030.90, which is the omitted £1,000.873786 premium accumulated for one year at 3%. Adding it at time 4 gives $(V_4+1000.873786-20)\times1.03=954.20$, matching the expected claim plus survivor reserve. The arithmetic uses unrounded values, with the displayed figures rounded. The exercise assumes the premium is due immediately before the year begins: a different payment convention needs a different equation. Altering $V_5$ to conceal the gap would change the independently specified future reserve rather than correct the omitted cash flow.

### Changing the valuation basis

Suppose the policy is still in force at time 5, and a review changes the conditional annual mortality assumption from 1% to 2% for each remaining year. Keep interest, the £1,000.87 contractual premium and £20 expense unchanged. The five-year prospective reserve becomes £4,360.02. This follows by discounting £2,000 expected death claims per opening policy per year, multiplying later years by survival 0.98, and subtracting the **contractual gross premium less expense**, £1,000.873786 − £20 = £980.873786, at the beginning of each covered year. The £970.873786 net premium defined at issue excludes both the expense and the £10 allowance. Using it here would discard part of the actual receipt. The reserve rises by £4,406.29 relative to -£46.26; it is a sensitivity, not an observed loss. This assumption change has no lapse or selection effects and the constant rates do not describe an actual portfolio.

Return to the original 1% mortality basis. To compare like bases, include the £10 allowance as a future outgo in the reserve as well as the pricing calculation. The resulting matched-basis reserve at time 5 is zero: under these constant assumptions each year's net premium, £970.873786, equals the discounted expected death benefit per opening policy. The difference from -£46.26 is precisely the present value of five future £10 allowances. This comparison illustrates how a basis choice changes the answer without changing the contractual cash flows.

### Interest sensitivity with the premium fixed

At time four, before the next premium, compare the original 3% valuation interest with 1%. Keep the contractual gross premium £1,000.873786, 1% mortality, £20 expense, no lapses and the same timing and remaining six years. Exclude the £10 pricing allowance from future outgo on both bases. The prospective reserve per surviving policy is −£54.47 at 3% and £52.68 at 1%; at time five the respective values are −£46.26 and £44.34. Under these assumptions the lower rate increases the time-four reserve by £107.15. It changes the valuation basis, not the fixed premium or the benefit.

The year-four roll-forward checks timing: at 1%, (52.6825 + 1,000.873786 − 20) × 1.01 = 1,043.8918, matching £1,000 expected death claims plus 0.99 × £44.3352 for survivors. At 3%, the same identity gives £954.1982 on each side. Values shown are rounded after calculation.

At 2% valuation interest, the same fixed premium gives V_4 = −£2.685445 and V_5 = −£2.270597. Both sides of the year-four identity give £997.752109. In the table, select time four and the required interest before comparing the two reserves. The six remaining years are valued separately for each rate.

An independent direct check avoids the recursion. With six remaining years, set v = 1/(1+i), a = Σ from k=0 to 5 of (0.99v)^k, and $V_4$ = [1,000v − (1,000.873786 − 20)]a. This yields £52.6825 at 1% and −£54.4677 at 3%. The result reflects discounting both claims and future premiums, with their different timing; a lower rate does not necessarily increase every contract's net liability. This is a deterministic sensitivity, not a prediction of market movements or an IFRS 17 or prudential measurement. Actual valuation depends on cash-flow characteristics, discount-rate requirements and other assumptions; see the [IFRS Foundation overview](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/).

### Reproduce the sensitivity

**Python:**

```python
import pandas as pd

# Keep the issue premium fixed while changing the valuation interest rate.
q = 0.01
benefit = 100000
expense, allowance = 20, 10
issue_rate = 0.03
premium = benefit * q / (1 + issue_rate) + expense + allowance
expected_claims = benefit * q
print(f"Issue premium per policy (£): {premium:.6f}")

rows = []
for interest in sorted({0.01, 0.02, issue_rate}):
    reserve = 0.0  # No further cash flows at time ten.
    for time in range(9, 3, -1):
        next_reserve = reserve
        # Discount the year-end claim and the reserve for continuing policies.
        continuation = (1 - q) * next_reserve
        future_outgo = (expected_claims + continuation) / (1 + interest)
        reserve = future_outgo - premium + expense
        rows.append((interest, time, reserve, next_reserve))

table = pd.DataFrame(rows, columns=["interest", "time", "reserve", "next_reserve"])
table = table.sort_values(["interest", "time"])
at_four = table.loc[table.time == 4].set_index("interest")
at_four["left"] = (at_four.reserve + premium - expense) * (1 + at_four.index)
at_four["right"] = expected_claims + (1 - q) * at_four.next_reserve
print(table.round(6).to_string(index=False))
print("Year-four roll-forward (£):")
print(at_four.round(6).to_string())

if 0.01 in at_four.index and issue_rate in at_four.index:
    reserve_increase = (
        at_four.loc[0.01, "reserve"] - at_four.loc[issue_rate, "reserve"]
    )
    print("V4 increase at 1% compared with issue rate (£):", reserve_increase)

# Compare only the original rates with their independent geometric sums.
assert (abs(at_four.left - at_four.right) < 1e-8).all()
targets = {
    0.01: (52.68245718, 44.33515760, 1043.891806),
    0.03: (-54.46773820, -46.26441449, 954.198230),
}
for rate, (v4, v5, rollforward) in targets.items():
    if rate in at_four.index:
        row = at_four.loc[rate]
        assert abs(row.reserve - v4) < 1e-5
        assert abs(row.next_reserve - v5) < 1e-5
        assert abs(row.left - rollforward) < 1e-5
```

**R:**

```r
library(dplyr)

# Keep the issue premium fixed while changing the valuation interest rate.
q <- 0.01
benefit <- 100000
expense <- 20
allowance <- 10
issue_rate <- 0.03
premium <- benefit * q / (1 + issue_rate) + expense + allowance
expected_claims <- benefit * q
cat(sprintf("Issue premium per policy (£): %.6f\n", premium))

rows <- list()
for (interest in unique(c(0.01, 0.02, issue_rate))) {
  reserve <- 0 # No further cash flows at time ten.
  for (time in 9:4) {
    next_reserve <- reserve
    # Discount the year-end claim and the reserve for continuing policies.
    continuation <- (1 - q) * next_reserve
    future_outgo <- (expected_claims + continuation) / (1 + interest)
    reserve <- future_outgo - premium + expense
    rows[[length(rows) + 1]] <- tibble(interest, time, reserve, next_reserve)
  }
}
table <- bind_rows(rows) |> arrange(interest, time)
at_four <- table |>
  filter(time == 4) |>
  mutate(
    left = (reserve + premium - expense) * (1 + interest),
    right = expected_claims + (1 - q) * next_reserve
  )
print(as.data.frame(table), digits = 10)
cat("Year-four roll-forward (£):\n")
print(as.data.frame(at_four), digits = 10)

if (all(c(0.01, issue_rate) %in% at_four$interest)) {
  reserve_increase <- filter(at_four, interest == 0.01)$reserve -
    filter(at_four, interest == issue_rate)$reserve
  cat("V4 increase at 1% compared with issue rate (£):", reserve_increase, "\n")
}

# Compare only the original rates with their independent geometric sums.
stopifnot(all(abs(at_four$left - at_four$right) < 1e-8))
targets <- tibble(
  interest = c(0.01, 0.03),
  v4 = c(52.68245718, -54.46773820),
  v5 = c(44.33515760, -46.26441449),
  rollforward = c(1043.891806, 954.198230)
)
checks <- inner_join(at_four, targets, by = "interest", relationship = "one-to-one")
stopifnot(all(abs(checks$reserve - checks$v4) < 1e-5))
stopifnot(all(abs(checks$next_reserve - checks$v5) < 1e-5))
stopifnot(all(abs(checks$left - checks$rollforward) < 1e-5))
```


### Looking backwards on a matched basis

The retrospective reserve starts at zero and accumulates past premiums less expenses, the £10 allowance, and expected death benefits, divided by the probability of surviving to the next year. Per surviving policy, let R_0 = 0 and R_(t+1) = ((R_t + premium - 20 - 10) × 1.03 - 100000q) / p. Since (premium - 30) × 1.03 = 100000q exactly on this constant basis, every R_t is zero. At time four, R_4 = £0, matching the prospective reserve when the allowance is included as an outgo. Comparing this retrospective result with the original -£54.47 prospective reserve would mix bases; its difference is the present value of six future £10 allowances. This equivalence depends on matching assumptions, timing and initial funding; it is not an identity for arbitrary observed experience. The [SOA discussion of reserves](https://www.soa.org/globalassets/assets/files/pubs/apf0702_03.pdf#page=37) discusses prospective and retrospective equivalence under a net-premium basis; our example makes its timing and funding assumptions explicit.

The stress also has an independent geometric benchmark. Set r = 0.98 / 1.03 and A = (1 - r^5) / (1 - r). Five remaining annual claim values and gross premium receipts after expenses give V_5 = (2000 / 1.03 - premium + 20) A = £4,360.023990. This is separate from the backwards iteration in both programs.

### Calculation timeline

![Timeline showing V4 before the premium, claims and V5 at time 5, and the end of cover at time 10.](figures/timeline.svg)

```text
Time 4                    Time 5                         Time 10
  |                           |                              |
  | premium and expense       | next premium and expense     | cover ends
  |---------------------------|                              |
  V4 before premium           V5 before premium              V10 = 0
       accumulate at 3%; settle deaths at year end
```

This timeline is a text figure, so its timing is available without colour or graphics. Each reserve label refers to the instant before the premium at that time; the final boundary has no premium.

### Reproduce the calculation

The examples are standalone alternatives. Both construct the ten-year schedule and calculate the reserves backwards. The year column is the coverage year, so `reserve_before` is V_(year-1), while `reserve_next` is V_year. Outputs are rounded for display only.

Change `q` from 0.01 to 0.012 to reprice at issue. Survival to the start of year two becomes 0.988, with death probability 0.011856 in that year. The benefit EPV is £9,729.335075, gross premium £1,195.048544 and V_5 −£46.085242. The separate 2% stress holds that new premium fixed and gives £3,478.944069. The earlier profit test changed projection mortality after issue, so it kept the original premium. The competing-exit calculation uses `continuation` equal to one less both exit probabilities.

**Python:**

```python
import pandas as pd

# All amounts are per policy, except probabilities and discount factors.
q = 0.01
p = 1 - q
i = 0.03
benefit = 100_000
expense = 20
allowance = 10
v = 1 / (1 + i)

table = pd.DataFrame({"year": range(1, 11)})
table["survival_start"] = p ** (table["year"] - 1)
table["death_probability"] = table["survival_start"] * q
table["discount"] = v ** table["year"]
table["benefit_pv"] = benefit * table["death_probability"] * table["discount"]
table["premium_pv"] = table["survival_start"] * v ** (table["year"] - 1)

benefit_value = table["benefit_pv"].sum()
premium_factor = table["premium_pv"].sum()
net = benefit_value / premium_factor
premium = net + expense + allowance

# Work backwards from the end of cover. Index t denotes V_t.
reserves = [0.0] * 11
for t in range(9, -1, -1):
    reserves[t] = benefit * q * v + p * reserves[t + 1] * v - premium + expense

table["reserve_before"] = reserves[:10]
table["reserve_next"] = reserves[1:]
left = (reserves[4] + premium - expense) * (1 + i)
right = benefit * q + p * reserves[5]

print(table.round(4).to_string(index=False))
print(
    f"B={benefit_value:.6f} a={premium_factor:.6f} "
    f"net={net:.6f} gross={premium:.6f}"
)
print(f"V0={reserves[0]:.6f} V4={reserves[4]:.6f} V5={reserves[5]:.6f}")
print(f"rollforward={left:.6f}={right:.6f}")
# Revalue the remaining five years at 2% mortality, keeping the premium.
stress_q = 0.02
stress_p = 1 - stress_q
stress_reserve = 0.0
for t in range(9, 4, -1):
    stress_reserve = (benefit * stress_q * v + stress_p * stress_reserve * v
                      - premium + expense)

# Accumulate matched-basis historical cash flows per surviving policy.
retrospective = 0.0
for t in range(4):
    retrospective = ((retrospective + premium - expense - allowance) * (1 + i)
                     - benefit * q) / p
matched_prospective = reserves[4] + allowance * sum((p * v) ** k for k in range(6))
stress_increase = stress_reserve - reserves[5]
matched_v5 = reserves[5] + allowance * sum((p * v) ** k for k in range(5))
print(f"V5 increase={stress_increase:.6f}; matched prospective V5={matched_v5:.6f}")
print(f"stress q={stress_q:.2%} fixed premium={premium:.6f} "
      f"V5={stress_reserve:.6f}")
print(
    f"matched retrospective V4={retrospective:.6f} "
    f"prospective V4={matched_prospective:.6f}"
)
# Diagnose the missing start-of-year premium in the time-four roll-forward.
omitted_left = (reserves[4] - expense) * (1 + i)
expected_right = benefit * q + p * reserves[5]
omitted_gap = expected_right - omitted_left
print(f"omitted premium: left={omitted_left:.6f} right={expected_right:.6f}")
print(f"gap={omitted_gap:.6f}")

# Competing exits: a lapse pays nothing and carries no future reserve.
lapse, surrender_payment = 0.02, 0
continuation = 1 - q - lapse
lapse_reserves = {10: 0.0}
for t in range(9, 3, -1):
    lapse_reserves[t] = (
        (benefit * q + lapse * surrender_payment
         + continuation * lapse_reserves[t + 1]) * v
        - premium + expense
    )
lapse_left = (lapse_reserves[4] + premium - expense) * (1 + i)
continuing_value = continuation * lapse_reserves[5]
lapse_right = benefit * q + lapse * surrender_payment + continuing_value
print("Competing exits: continuation, V4, V5, continuing value and lapse payment:",
      continuation, lapse_reserves[4], lapse_reserves[5],
      continuing_value, lapse * surrender_payment)
print("Competing-exit roll-forward (£):", lapse_left, lapse_right)
print("No-lapse survivor contribution (£):", p * reserves[5])
assert abs(lapse_left - lapse_right) < 1e-8
assert abs(lapse_reserves[4] + 51.911839) < 1e-6
assert abs(lapse_reserves[5] + 44.504323) < 1e-6

assert abs(left - right) < 1e-8
assert abs(net - benefit * q * v) < 1e-8
assert abs(reserves[0] + allowance * premium_factor) < 1e-8
assert abs(stress_reserve - 4360.023989915428) < 1e-8
assert abs(retrospective - matched_prospective) < 1e-8
# Independent Decimal forward-sum targets, rounded only at the end.
assert abs(omitted_left - (-76.701770346)) < 1e-7
assert abs(expected_right - 954.198229655) < 1e-7
assert abs(omitted_gap - 1030.9) < 1e-7
```

**R:**

```r
library(dplyr)

# All amounts are per policy, except probabilities and discount factors.
q <- 0.01
p <- 1 - q
i <- 0.03
benefit <- 100000
expense <- 20
allowance <- 10
v <- 1 / (1 + i)

table <- tibble(year = 1:10) |>
  mutate(
    survival_start = p ^ (year - 1),
    death_probability = survival_start * q,
    discount = v ^ year,
    benefit_pv = benefit * death_probability * discount,
    premium_pv = survival_start * v ^ (year - 1)
  )

benefit_value <- sum(table$benefit_pv)
premium_factor <- sum(table$premium_pv)
net <- benefit_value / premium_factor
premium <- net + expense + allowance

# R index t + 1 holds V_t; work backwards from the end of cover.
reserves <- numeric(11)
for (t in 9:0) {
  reserves[t + 1] <- benefit * q * v + p * reserves[t + 2] * v -
    premium + expense
}

table <- table |>
  mutate(reserve_before = reserves[1:10], reserve_next = reserves[2:11])
left <- (reserves[5] + premium - expense) * (1 + i)
right <- benefit * q + p * reserves[6]

print(table, n = 10, width = Inf)
cat(sprintf(
  "B=%.6f a=%.6f net=%.6f gross=%.6f\n",
  benefit_value, premium_factor, net, premium
))
cat(sprintf("V0=%.6f V4=%.6f V5=%.6f\n", reserves[1], reserves[5], reserves[6]))
cat(sprintf("rollforward=%.6f=%.6f\n", left, right))
# Revalue the remaining five years at 2% mortality, keeping the premium.
stress_q <- 0.02
stress_p <- 1 - stress_q
stress_reserve <- 0
for (t in 9:5) {
  stress_reserve <- benefit * stress_q * v + stress_p * stress_reserve * v -
    premium + expense
}

# Accumulate matched-basis historical cash flows per surviving policy.
retrospective <- 0
for (t in 0:3) {
  retrospective <- (
    (retrospective + premium - expense - allowance) * (1 + i) - benefit * q
  ) / p
}
matched_prospective <- reserves[5] + allowance * sum((p * v) ^ (0:5))
stress_increase <- stress_reserve - reserves[6]
matched_v5 <- reserves[6] + allowance * sum((p * v) ^ (0:4))
cat(sprintf("V5 increase=%.6f; matched prospective V5=%.6f\n",
            stress_increase, matched_v5))
cat(sprintf("stress q=%.2f%% fixed premium=%.6f V5=%.6f\n",
            100 * stress_q, premium, stress_reserve))
cat(sprintf(
  "matched retrospective V4=%.6f prospective V4=%.6f\n",
  retrospective, matched_prospective
))
# Diagnose the missing start-of-year premium in the time-four roll-forward.
omitted_left <- (reserves[5] - expense) * (1 + i)
expected_right <- benefit * q + p * reserves[6]
omitted_gap <- expected_right - omitted_left
cat(sprintf(
  "omitted premium: left=%.6f right=%.6f\n", omitted_left, expected_right
))
cat(sprintf("gap=%.6f\n", omitted_gap))

# Competing exits: a lapse pays nothing and carries no future reserve.
lapse <- 0.02
surrender_payment <- 0
continuation <- 1 - q - lapse
lapse_reserves <- setNames(numeric(7), 4:10)
for (t in 9:4) {
  lapse_reserves[as.character(t)] <-
    (benefit * q + lapse * surrender_payment +
       continuation * lapse_reserves[as.character(t + 1)]) * v - premium + expense
}
lapse_left <- (lapse_reserves[["4"]] + premium - expense) * (1 + i)
continuing_value <- continuation * lapse_reserves[["5"]]
lapse_right <- benefit * q + lapse * surrender_payment + continuing_value
print(list(continuation = continuation, V4 = lapse_reserves[["4"]],
           V5 = lapse_reserves[["5"]], continuing_value = continuing_value,
           lapse_payment = lapse * surrender_payment,
           left = lapse_left, right = lapse_right,
           no_lapse_survivor = p * reserves[6]))
stopifnot(abs(lapse_left - lapse_right) < 1e-8,
          abs(lapse_reserves[["4"]] + 51.911839) < 1e-6,
          abs(lapse_reserves[["5"]] + 44.504323) < 1e-6)

stopifnot(abs(left - right) < 1e-8)
stopifnot(abs(net - benefit * q * v) < 1e-8)
stopifnot(abs(reserves[1] + allowance * premium_factor) < 1e-8)
stopifnot(abs(stress_reserve - 4360.023989915428) < 1e-8)
stopifnot(abs(retrospective - matched_prospective) < 1e-8)
# Independent Decimal forward-sum targets, rounded only at the end.
stopifnot(abs(omitted_left - (-76.701770346)) < 1e-7)
stopifnot(abs(expected_right - 954.198229655) < 1e-7)
stopifnot(abs(omitted_gap - 1030.9) < 1e-7)
```

## A changing mortality basis and a longer promise

The flat 1% annual mortality in the case isolates timing, but gives an unusual result: its level net premium is the same for every term. That is a consequence of constant conditional death probability, constant interest and the stipulated timing, not a general rule. To see the effect of a changing basis, retain the ten-year £100,000 death benefit, start-of-year premiums, £20 annual expense, £10 pricing allowance and 3% interest. Replace the mortality assumption with the following **invented** schedule; no lapse is assumed. The issue age remains 40, so policy year one begins at age 40 and each later row is one year older and one year further from issue. These rates vary with policy year; the example does not identify separate age and duration effects or fit a table.

| Policy year | Conditional death probability | Policy year | Conditional death probability |
|---:|---:|---:|---:|
| 1 | 0.5% | 6 | 1.0% |
| 2 | 0.6% | 7 | 1.1% |
| 3 | 0.7% | 8 | 1.2% |
| 4 | 0.8% | 9 | 1.3% |
| 5 | 0.9% | 10 | 1.4% |

Year-two death probability at issue is survival through year one times the conditional year-two probability: 0.995 × 0.006 = 0.00597. Expected death benefits at each year end use the product of all earlier survival probabilities and that year's conditional death probability; premium payments use survival to each year start. The schedule in both programs shows these quantities and the discounted contributions. Summing them gives a benefit EPV of £7,585.97 and premium factor 8.508387. Their ratio is a net premium of £891.59; adding the £20 expense and £10 allowance per in-force year gives £921.59. This is lower than the original flat-basis gross premium £1,000.87 for this particular schedule, not a general result for rising rates.

### Revalue an existing contract

Suppose the contract was already sold at the original unrounded £1,000.873786 annual gross premium, and at time five the insurer adopts the new schedule for years six to ten. The original premium stays fixed. Conditional on the policy being in force at time five, project each remaining death benefit and each remaining premium and expense using the revised year-specific probabilities. Exclude the £10 allowance from reserve outgo, as in the original illustrative reserve. The result immediately before the time-five premium is **£813.63**, compared with **−£46.26** under the original flat basis. This is a change in the model's assumed future cash flows, not a realised loss, IFRS 17 measurement or regulatory reserve. A reserve recalculated using the new-business premium £921.59 would answer a different question; it would silently change the contract.

A separate forward check sums, for each remaining year, the conditional survival to its start multiplied by the discounted expected death benefit plus the discounted £20 expense less the fixed premium. An independent high-precision Decimal forward sum gives £813.633900852; the benchmark values for the benefit, premium factor, survival and tail are also calculated using direct Decimal products and sums. The programs use the backward one-year recursion instead; the two approaches share inputs but not the calculation order. At time five the first revised mortality probability is the year-six 1% rate, not the issue-year 0.5% rate. The reserve depends on the basis and payment boundary; changing either requires a fresh calculation.

### Term assurance and a whole-life tail

A whole-life death benefit can be paid after year ten; the ten-year term benefit cannot. Give both contracts the same £100,000 death benefit, annual year-end death settlement, and the same mortality schedule through year ten. Their first-ten-year expected benefit cash flows are identical. On this basis their shared first-ten-year benefit EPV is £7,585.97. This is a comparison of benefit cash flows only: a whole-life premium and its expenses are not specified and cannot be inferred from the term premium.

The schedule does not specify mortality after year ten. The probability of surviving to that point is approximately 0.908922, but this alone cannot determine when the whole-life benefit is paid. With 3% interest and the earliest post-term payment at the end of year eleven, the omitted post-term EPV lies between zero and £65,662.45 per initial policy: £100,000 × survival to year ten × v¹¹ is the upper bound. The lower bound is deliberately conservative; the upper bound assumes every year-ten survivor dies in year eleven. Thus the whole-life benefit EPV lies between the first-ten-year value and that value plus the bound. This is a wide bound, not a calculated whole-life price. It depends on positive interest, a fixed benefit and year-end settlement; negative interest, changing benefits or other payment timing require a different bound.

For actuarial context the [SOA FAM syllabus](https://www.soa.org/globalassets/assets/files/edu/2026/spring/syllabi/2026-02-fam-syllabus.pdf#page=7) identifies present-value, premium and policy-value calculations for long-term coverages. It is a syllabus, not a source for the invented rates or a validation of these outputs. The [SOA discussion of reserves](https://www.soa.org/globalassets/assets/files/pubs/apf0702_03.pdf#page=37) explains the distinction between prospective and retrospective reserves under net-premium assumptions. Further data, underwriting context and professional judgement are needed to select an actual basis.

### Reproduce the schedule

The following standalone alternatives calculate the same quantities. Monetary figures in the prose are rounded; calculations retain full precision.

**Python:**

```python
import pandas as pd

# Synthetic conditional annual mortality, indexed by policy year.
rates = [
    0.005, 0.006, 0.007, 0.008, 0.009,
    0.010, 0.011, 0.012, 0.013, 0.014,
]
benefit = 100000
expense, allowance = 20, 10
issue_q = 0.01
v = 1 / 1.03
survival = 1.0
rows = []
for year, q in enumerate(rates, start=1):
    rows.append(
        (year, q, survival, survival * q, v ** (year - 1), v ** year)
    )
    survival *= 1 - q

# Assemble discounted benefits and premium contributions.
schedule = pd.DataFrame(
    rows,
    columns=[
        "year", "q", "survival", "death",
        "premium_discount", "claim_discount",
    ],
)
schedule["benefit_pv"] = benefit * schedule["death"] * schedule["claim_discount"]
schedule["premium_factor"] = schedule["survival"] * schedule["premium_discount"]

benefit_value = schedule["benefit_pv"].sum()
annuity_factor = schedule["premium_factor"].sum()
net = benefit_value / annuity_factor
premium = net + expense + allowance

# Keep the original premium in force; exclude the £10 allowance from outgo.
original_premium = benefit * issue_q * v + expense + allowance
reserve = 0.0
for q in reversed(schedule.loc[schedule.year > 5, "q"].tolist()):
    reserve = benefit * q * v + (1 - q) * v * reserve - original_premium + expense

baseline_reserve = 0.0
for _ in range(5):
    baseline_reserve = (
        benefit * issue_q * v + (1 - issue_q) * v * baseline_reserve
        - original_premium + expense
    )
print(f"baseline V5={baseline_reserve:.6f}")
print(f"original gross={original_premium:.6f}")

# Bound an unspecified post-year-ten whole-life death benefit by assuming
# it can be paid no earlier than year eleven, with non-negative interest.
tail_bound = benefit * survival * v ** 11
print(schedule.round(6).to_string(index=False))
print(f"benefit={benefit_value:.6f} factor={annuity_factor:.6f}")
print(f"net={net:.6f} gross={premium:.6f}")
print(f"fixed-premium V5={reserve:.6f} survival10={survival:.9f}")
print(f"tail_bound={tail_bound:.6f}")
print("Whole-life benefit EPV bounds (£):",
      benefit_value, benefit_value + tail_bound)
assert abs(schedule.set_index("year").loc[2, "death"] - 0.995 * 0.006) < 1e-12
assert 0 <= tail_bound <= benefit * v ** 11

# Benchmarks from an independent high-precision forward cash-flow sum.
assert abs(benefit_value - 7585.969901372861) < 1e-8
assert abs(annuity_factor - 8.508386798082586) < 1e-10
assert abs(net - 891.587333932962) < 1e-8
assert abs(reserve - 813.633900851941) < 1e-8
assert abs(survival - 0.908921839353909) < 1e-12
assert abs(tail_bound - 65662.44755145461) < 1e-8
```

**R:**

```r
library(dplyr)

# Synthetic conditional annual mortality, indexed by policy year.
rates <- c(
  0.005, 0.006, 0.007, 0.008, 0.009,
  0.010, 0.011, 0.012, 0.013, 0.014
)
benefit <- 100000
expense <- 20
allowance <- 10
issue_q <- 0.01
v <- 1 / 1.03
# Earlier years' survival determines each year's opening exposure.
schedule <- tibble(year = seq_along(rates), q = rates) |>
  mutate(
    survival = lag(cumprod(1 - q), default = 1),
    death = survival * q,
    premium_discount = v ^ (year - 1),
    claim_discount = v ^ year,
    benefit_pv = benefit * death * claim_discount,
    premium_factor = survival * premium_discount
  )

# The post-term bound uses survival through the final year.
survival <- prod(1 - schedule$q)

benefit_value <- sum(schedule$benefit_pv)
annuity_factor <- sum(schedule$premium_factor)
net <- benefit_value / annuity_factor
premium <- net + expense + allowance

# Keep the original premium in force; exclude the £10 allowance from outgo.
# Each reserve depends on the next year, so calculate backwards recursively.
original_premium <- benefit * issue_q * v + expense + allowance
reserve <- 0
for (q in rev(schedule$q[schedule$year > 5])) {
  reserve <- benefit * q * v + (1 - q) * v * reserve - original_premium + expense
}

baseline_reserve <- 0
for (year in 1:5) {
  baseline_reserve <- benefit * issue_q * v +
    (1 - issue_q) * v * baseline_reserve - original_premium + expense
}
cat(sprintf("baseline V5=%.6f\n", baseline_reserve))
cat(sprintf("original gross=%.6f\n", original_premium))

# Earliest post-term payment is year eleven, with non-negative interest.
tail_bound <- benefit * survival * v ^ 11
print(as.data.frame(schedule), digits = 9)
cat(sprintf("benefit=%.6f factor=%.6f\n", benefit_value, annuity_factor))
cat(sprintf("net=%.6f gross=%.6f\n", net, premium))
cat(sprintf("fixed-premium V5=%.6f survival10=%.9f\n", reserve, survival))
cat(sprintf("tail_bound=%.6f\n", tail_bound))
cat("Whole-life benefit EPV bounds (£):",
    benefit_value, benefit_value + tail_bound, "\n")
stopifnot(abs(schedule$death[schedule$year == 2] - 0.995 * 0.006) < 1e-12)
stopifnot(tail_bound >= 0, tail_bound <= benefit * v ^ 11)

# Benchmarks from an independent high-precision forward cash-flow sum.
stopifnot(abs(benefit_value - 7585.969901372861) < 1e-8)
stopifnot(abs(annuity_factor - 8.508386798082586) < 1e-10)
stopifnot(abs(net - 891.587333932962) < 1e-8)
stopifnot(abs(reserve - 813.633900851941) < 1e-8)
stopifnot(abs(survival - 0.908921839353909) < 1e-12)
stopifnot(abs(tail_bound - 65662.44755145461) < 1e-8)
```



## Choosing the promise and the investment basis

The case's term assurance pays on death during ten years and ends without a survival payment. A whole-life assurance instead promises a death benefit whenever death occurs, subject to the particular policy remaining in force and its terms. Its longer tail creates exposure to mortality, expenses and investment conditions beyond the term. The earlier bounded-tail example shows why the first ten years alone cannot establish its value. A customer who needs protection for a finite debt may value a term aligned with that debt; a need expected to last for life raises different questions about the duration and affordability of premiums. Neither label establishes suitability or a guaranteed premium pattern. [MoneyHelper's life-insurance guide](https://www.moneyhelper.org.uk/en/everyday-money/insurance/what-is-life-insurance) describes these product types for UK consumers.

An endowment assurance combines a death benefit during a defined term with a benefit on survival to maturity. It changes the cash-flow question: surviving to maturity now triggers a payment rather than ending the contract without one. A savings goal and the need for death protection can coexist, but the terms may tie the benefit to investment performance or contain guarantees and charges. Read the maturity promise rather than assuming a product name specifies it.

### A benefit comparison on the case basis

For a deliberately simple fixed-benefit comparison, use the existing case's £100,000 death payment at year end, ten-year term, 1% conditional annual mortality and 3% effective interest. Add a £100,000 payment at time ten **only if alive** for the endowment. There are no lapses or expenses in this benefit-only calculation; both contracts have the same death benefit and timing. A death and the maturity payment cannot both occur for one policy under these terms.

The term's expected present value of death benefits is £8,176.37 per entrant. Survival to maturity is $0.99^{10}$ = 0.904382075; the extra maturity benefit therefore has EPV £100,000 × $0.99^{10}$ / $1.03^{10}$ = £67,294.52. Their sum, £75,470.89, is the endowment's benefit EPV. The gap is the survival payment, not a free addition to the term contract. These are expected benefits, **not premiums**: premium timing, expenses, taxes, profit and capital are not included. They are illustrative rather than market quotes.

An independent geometric check writes v = 1/1.03 and values the death benefits as £100,000 × 0.01 × v × [1 − $(0.99v)^{10}$] / [1 − 0.99v]. The maturity term is £100,000 × $(0.99v)^{10}$. Decimal arithmetic gives £8,176.370031 and £67,294.519876 respectively; the examples below sum annual death cash flows and check these identities.

### Unit-linked and with-profits are investment bases

A unit-linked policy allocates premiums to investment units after applicable charges; its unit value depends on the number of units and their price. The policy's terms determine whether additional death cover or a guarantee applies. A fund fall can reduce the unit value, while charges and withdrawals also affect what remains. This contrasts with the fixed maturity benefit stipulated above; a unit-linked endowment need not promise that fixed amount. The [FCA glossary in its life-insurance guidance](https://www.fca.org.uk/publication/finalised-guidance/fg16-8.pdf#page=65) describes unit-linked and with-profits policies; the guidance is UK-specific and historical.

For a separate stipulated unit-linked illustration, suppose a £1,000 single premium incurs a £50 charge before purchase. The remaining £950 buys 475 units at £2 each. If the unit price later falls to £1.80 and the stipulated benefit is exactly the unit value, the ending benefit is 475 × £1.80 = £855. The independent check is (£1,000 − £50) × (£1.80 / £2) = £855. This example assumes no further charges, withdrawals, death benefit or guarantee; actual policies may differ. The loss reflects both the initial charge and the assumed unit-price fall. It is not a forecast.

With-profits policies participate in a fund's distributable surplus under their terms, commonly through declared bonuses. The insurer may use smoothing when setting payouts; smoothing does not make all outcomes or all future bonuses guaranteed. Some contracts guarantee particular benefits or already declared bonuses at specified events, while other amounts can depend on future declarations and terms. A guarantee at maturity is not necessarily a guarantee of the same value on early exit. The [FCA's with-profits handbook](https://handbook.fca.org.uk/handbook/cobs20) discusses payout, smoothing and market-value-reduction rules for relevant UK business; applicable rules and contract wording must be checked for the policy and date.

These categories describe different dimensions: an endowment can be unit-linked or with-profits, and a whole-life policy can have different investment and guarantee terms. Before comparing illustrations, identify what triggers each payment, whose investment outcome changes it, which amounts are guaranteed and when, and what charges apply. A projected value is an outcome under stated assumptions; it is not itself a contractual minimum.

An **index-linked** promise can expose the insurer to a different risk. Suppose a £1,000 maturity benefit increases in proportion to a published price index, with a minimum payment of £1,000 and no cap. If the index rises from 200 to 230, the benefit is £1,000 × 230/200 = £1,150. If it falls to 180, the formula gives £900 before the floor restores £1,000. The trigger is the change between the specified index readings. A portfolio worth £1,100 at maturity would leave £50 to find in the rising-index case, even if it had earned a positive return. Check which index, observation dates, publication lag, cap, and floor govern the promise before selecting assets. The two index readings alone tell you nothing about a unit-linked policy's fund.

### Surrender or alter the contract

Suppose a customer needs cash before maturity. Obtain the actual surrender quote and date, ask whether cover and guarantees cease, and compare the immediate proceeds with the uncertain future benefits and remaining premium commitments. A surrender value can differ from a reserve or maturity illustration. In some with-profits contracts a market value reduction may apply under the relevant terms and rules; in unit-linked business the value may move with unit prices and charges. A customer who still needs death cover must consider whether replacement cover is available, at what cost and on what terms; health or circumstances may have changed. Reducing cover, making a policy paid-up, or other alterations may be available but their effects depend on the contract. Do not equate the cash quote with the personal value of future cover or assume a policy offers an alteration.

How might an insurer set altered terms? Consider a separate fixed-benefit policy with one year remaining. Suppose an agreed transfer value of £940 is available today if premiums cease. After a £10 alteration expense, £930 can finance a reduced **paid-up** benefit, meaning cover continues with no further premiums. Assume the same payment at year end on death or survival, 3% interest, and no other costs. The payment is certain, so equating its present value to £930 gives £957.90. A £900 immediate surrender quote would pay £30 less than the present value of that benefit. It would also terminate the contract and provide cash a year sooner.

A second possible basis starts with the existing guarantee and deducts the value of the premiums forgone. If the original payment were £1,100 and a final £100 premium due today were waived, deducting both that premium and the £10 expense at today's value would give £1,100 − £110 × 1.03 = £986.70 at year end. The implied value available before expenses is £1,100/1.03 − £100 = £967.96, above the first basis's £940. The two offers differ because they start from different rights or amounts credited. Check contractual minima, the permitted charges, the cost to continuing policyholders, and whether customers with different risks are likely to take up the offer. If death and survival benefits differ, value both contingencies before solving for the reduced benefit. These invented bases illustrate how to compare terms, without establishing an entitlement or a suitable choice.

The [IFoA SP2 2027 syllabus](https://actuaries.org.uk/media/v0begfzt/sp2-life-insurance-principles-syllabus-2027.pdf) includes product bases, with-profits, unit pricing and discontinuance as areas of actuarial practice. This short comparison does not calculate a real surrender value or cover the full syllabus. These examples do not give product recommendations, and jurisdictional tax, conduct and contractual rules vary.

### Reproduce the benefit comparison

The examples value the death and maturity benefits, then calculate the unit-linked benefit, index floor and the two paid-up offers. The final fund transfer uses the separate balances in the next section. Its two erroneous deductions illustrate how to diagnose a discrepancy. Calculations retain full precision.

**Python:**

```python
import pandas as pd

# Same synthetic death cover and survival basis as the main case.
q = 0.01
p = 1 - q
v = 1 / 1.03
benefit = 100000

# Discount death benefits by year; endowment also pays on survival to year ten.
years = pd.DataFrame({"year": range(1, 11)})
years["death_probability"] = p ** (years["year"] - 1) * q
years["death_pv"] = benefit * years["death_probability"] * v ** years["year"]
term = years["death_pv"].sum()
survival = p ** 10
maturity = benefit * survival * v ** 10
endowment = term + maturity

print(f"term death EPV={term:.6f}")
print(f"survival probability={survival:.9f} maturity EPV={maturity:.6f}")
print(f"endowment benefit EPV={endowment:.6f}")

# Independent constant-rate geometric sum and maturity identity.
term_check = benefit * q * v * (1 - (p * v) ** 10) / (1 - p * v)
assert abs(term - term_check) < 1e-8
assert abs(endowment - term - benefit * (p * v) ** 10) < 1e-8

# Illustrative unit-linked contract: charge deducted before unit purchase.
premium = 1000
charge = 50
initial_price = 2
ending_price = 1.8

if not (0 <= charge <= premium and initial_price > 0 and ending_price >= 0):
    raise ValueError("Check entry charge, premium and prices before purchase")
units = (premium - charge) / initial_price
ending_benefit = units * ending_price

print(f"units={units:.2f} ending benefit={ending_benefit:.2f}")

assert units == 475
assert abs(ending_benefit - 855) < 1e-8


# Separate index-linked promise and fixed value of backing assets at maturity.
initial_index, floor, assets = 200, 1000, 1100
index_cases = pd.DataFrame({"index": [230, 180]})
index_cases["formula"] = floor * index_cases["index"] / initial_index
index_cases["payment"] = index_cases.formula.clip(lower=floor)
index_cases["gap"] = (index_cases.payment - assets).clip(lower=0)
print("Index-linked maturity (£):")
print(index_cases.to_string(index=False))

# Two paid-up bases for a certain payment in one year.
transfer_value, alteration_expense, surrender_quote = 940, 10, 900
guarantee, waived_premium = 1100, 100
available = transfer_value - alteration_expense
paid_up = available / v
surrender_difference = available - surrender_quote
alternative_value = guarantee * v - waived_premium
waived_and_fee = waived_premium + alteration_expense
alternative_paid_up = guarantee - waived_and_fee / v
print("Waived premium and alteration fee (£):", waived_and_fee)
print("Transfer basis: value now, paid-up benefit, excess over surrender (£):",
      available, paid_up, surrender_difference)
print("Guarantee basis: value before expenses, paid-up benefit (£):",
      alternative_value, alternative_paid_up)

# A different fund: the unit price already allows for accrued expenses.
fund_assets, accrued, outstanding = 2100000, 100000, 1000000
held, policy_charge = 300, 20
net_assets = fund_assets - accrued
unit_price = net_assets / outstanding
holding_value = held * unit_price
expense_per_unit = accrued / outstanding
print("Starting holding and accrued expense per unit (£):",
      holding_value, expense_per_unit)
cancelled = policy_charge / unit_price
remaining = held - cancelled
value = remaining * unit_price
double_charge = value - policy_charge
double_expense = value - held * expense_per_unit
print("Fund transfer: net assets, price, cancelled, remaining and value:",
      net_assets, unit_price, cancelled, remaining, value)
print("Double charge and double fund expense errors (£):",
      double_charge, double_expense)

by_index = index_cases.set_index("index")
assert by_index.loc[230, "payment"] == 1150 and by_index.loc[230, "gap"] == 50
assert by_index.loc[180, "formula"] == 900 and by_index.loc[180, "payment"] == 1000
assert abs(paid_up - 957.90) < 1e-8 and surrender_difference == 30
assert abs(alternative_paid_up - 986.70) < 1e-8
assert (remaining, value, double_charge, double_expense) == (290, 580, 560, 550)
```

**R:**

```r
library(dplyr)

# Same synthetic death cover and survival basis as the main case.
q <- 0.01
p <- 1 - q
v <- 1 / 1.03
benefit <- 100000

# Discount death benefits by year; endowment also pays on survival to year ten.
years <- tibble(year = 1:10) |>
  mutate(
    death_probability = p ^ (year - 1) * q,
    death_pv = benefit * death_probability * v ^ year
  )
term <- sum(years$death_pv)
survival <- p ^ 10
maturity <- benefit * survival * v ^ 10
endowment <- term + maturity

cat(sprintf("term death EPV=%.6f\n", term))
cat(sprintf(
  "survival probability=%.9f maturity EPV=%.6f\n", survival, maturity
))
cat(sprintf("endowment benefit EPV=%.6f\n", endowment))

# Independent constant-rate geometric sum and maturity identity.
term_check <- benefit * q * v * (1 - (p * v) ^ 10) / (1 - p * v)
stopifnot(abs(term - term_check) < 1e-8)
stopifnot(abs(endowment - term - benefit * (p * v) ^ 10) < 1e-8)

# Illustrative unit-linked contract: charge deducted before unit purchase.
premium <- 1000
charge <- 50
initial_price <- 2
ending_price <- 1.8

stopifnot(charge >= 0, charge <= premium, initial_price > 0, ending_price >= 0)
units <- (premium - charge) / initial_price
ending_benefit <- units * ending_price

cat(sprintf("units=%.2f ending benefit=%.2f\n", units, ending_benefit))

stopifnot(units == 475)
stopifnot(abs(ending_benefit - 855) < 1e-8)


# Separate index-linked promise and fixed value of backing assets at maturity.
initial_index <- 200
floor <- 1000
assets <- 1100
index_cases <- tibble(index = c(230, 180)) |>
  mutate(formula = floor * index / initial_index, payment = pmax(formula, floor),
         gap = pmax(payment - assets, 0))
print(index_cases)

# Two paid-up bases for a certain payment in one year.
transfer_value <- 940
alteration_expense <- 10
surrender_quote <- 900
guarantee <- 1100
waived_premium <- 100
available <- transfer_value - alteration_expense
paid_up <- available / v
surrender_difference <- available - surrender_quote
alternative_value <- guarantee * v - waived_premium
waived_and_fee <- waived_premium + alteration_expense
alternative_paid_up <- guarantee - waived_and_fee / v
cat("Waived premium and alteration fee (£):", waived_and_fee, "\n")
print(list(available = available, paid_up = paid_up,
           surrender_difference = surrender_difference,
           alternative_value = alternative_value,
           alternative_paid_up = alternative_paid_up))

# A different fund: the unit price already allows for accrued expenses.
fund_assets <- 2100000
accrued <- 100000
outstanding <- 1000000
held <- 300
policy_charge <- 20
net_assets <- fund_assets - accrued
unit_price <- net_assets / outstanding
holding_value <- held * unit_price
expense_per_unit <- accrued / outstanding
cat("Starting holding and accrued expense per unit (£):",
    holding_value, expense_per_unit, "\n")
cancelled <- policy_charge / unit_price
remaining <- held - cancelled
value <- remaining * unit_price
double_charge <- value - policy_charge
double_expense <- value - held * expense_per_unit
print(list(net_assets = net_assets, unit_price = unit_price, cancelled = cancelled,
           remaining = remaining, value = value, double_charge = double_charge,
           double_expense = double_expense))

rising <- filter(index_cases, index == 230)
falling <- filter(index_cases, index == 180)
stopifnot(rising$payment == 1150, rising$gap == 50,
          falling$formula == 900, falling$payment == 1000,
          abs(paid_up - 957.90) < 1e-8, surrender_difference == 30,
          abs(alternative_paid_up - 986.70) < 1e-8,
          remaining == 290, value == 580,
          double_charge == 560, double_expense == 550)
```




### Reading a policy's investment value and exit options

A unit price and a with-profits asset share answer different questions. A unit price converts a policy's units into a value at a valuation date. An asset share estimates the accumulated experience attributable to a policy or representative group; it informs decisions about payouts but is not a personal bank account or automatically the amount payable. Both calculations depend on the policy terms and the insurer's methodology.

Consider a unit-linked fund with £1,050,000 of assets, £50,000 of accrued expenses and 500,000 units outstanding. Its illustrative price is (£1,050,000 − £50,000) / 500,000 = £2.00. Immediately before purchase the price is also £2.00; a £1,000 premium, less a separate £50 entry charge, buys 475 newly issued units. The stated assets, expenses and 500,000 units are measured immediately after that purchase and include the issuance. Later, assume assets are £950,000, accrued expenses £50,000 and the number of units is unchanged. The price is £1.80 and those units are worth £855. A separate £18 policy charge, collected by cancelling 10 units at that price, leaves 465 units worth £837. This comparison assumes sufficient units to pay the whole charge. The [two-year example](#a-unit-linked-contract-over-two-years) considers what happens when the fund runs out. The fund expense is already included in the price; deducting it again from the policy value would double count it. Actual valuation dates, asset valuations, tax, charges and transaction costs matter. Some contracts use different buying and selling prices; check the price applicable to the transaction rather than assuming a single price. The [FCA guidance](https://handbook.fca.org.uk/handbook/cobs4) distinguishes pricing bases when reporting unit-linked performance.

Now consider a separate, simplified with-profits policy. Its opening asset share is £1,000. A £200 premium arrives, £40 is deducted for expenses and risk, and the balance earns 5%: (£1,000 + £200 − £40) × 1.05 = £1,218. The order and timing of cash flows are assumptions, not a general formula. Real asset shares can include other allocations and deductions, and may be estimated using representative policies.

![Asset-share bridge: opening £1,000, plus premium £200, less expenses and risk £40, plus return £58, gives £1,218.](figures/asset-share-bridge.svg)

Suppose the contract's guaranteed maturity sum is £1,000 and previously vested bonuses add £100. A declared 2% compound reversionary bonus on that £1,100 adds £22, making the guaranteed maturity benefit £1,122 under these terms. The insurer additionally declares a £78 final bonus at maturity, so the payment is £1,200. The £1,200 payment is £18 below the unsmoothed asset share; in this example, stipulate that the £18 difference is a smoothing adjustment. A difference from asset share need not in general arise solely from smoothing, and this is not a formula for setting a final bonus. A different bonus basis, guarantee, fund experience or smoothing decision changes the result. A final bonus is discretionary and a maturity guarantee need not apply to early exit. The [FCA with-profits rules and guidance](https://handbook.fca.org.uk/handbook/cobs20) describe asset-share methodology, smoothing and bonus distributions for relevant UK business; they do not promise every policyholder a payout equal to their asset share.

Before altering a policy, compare actual dated options. Suppose, at an earlier date, the insurer quotes £950 for immediate surrender, or a paid-up guaranteed maturity benefit of £800 with no further premiums. Continuing instead requires one further £200 premium and provides a stipulated £1,122 maturity guarantee. These figures are deliberately separate from the later realised payout above: the surrender quote cannot be calculated from the later asset share. The cash amounts occur at different dates, and the options may have different death benefits, final bonuses and guarantees. Ask for the maturity date, death cover under each option, any charges or market value reduction, tax consequences, and whether replacement cover is available before deciding. A present-value comparison can clarify timing once a suitable discount rate and benefit scenarios are supplied; it cannot resolve the value of needed protection or uncertain bonuses on its own.

**Try a transfer.** A fund has £2.1 million in assets, £100,000 in accrued expenses and one million units. A policy holds 300 units; a separate £20 charge is collected by cancellation at the calculated price. What remains? Net assets are £2 million, so the price is £2, the charge cancels 10 units, and 290 units worth £580 remain. A result of £560 is consistent with deducting the separate £20 policy charge twice from £600. The accrued fund expense is £0.10 per unit, already in the price. Subtracting that expense again on all 300 original units and taking the charge once would leave £550. This is a stipulated single-price example, not a quote.

The paired scripts below calculate the unit price and with-profits payment. For the transfer and the two double deductions, return to the last stage of the benefit comparison scripts.

**Python:**

```python
import pandas as pd

# Fund expenses are already reflected in each unit price.
fund = pd.DataFrame({
    "stage": ["purchase", "later"],
    "assets": [1_050_000, 950_000],
    "accrued_expenses": [50_000, 50_000],
    "units_outstanding": [500_000, 500_000],
}).set_index("stage")

fund["unit_price"] = (
    (fund["assets"] - fund["accrued_expenses"])
    / fund["units_outstanding"]
)
purchase_price = fund.loc["purchase", "unit_price"]
later_price = fund.loc["later", "unit_price"]

# Entry and policy charges are separate from the fund expenses above.
premium, entry_charge, policy_charge = 1000, 50, 18
if not (0 <= entry_charge <= premium and purchase_price > 0 and later_price > 0):
    raise ValueError("Check purchase terms and fund prices")
purchase_units = (premium - entry_charge) / purchase_price
later_value = purchase_units * later_price
if not 0 <= policy_charge <= later_value:
    raise ValueError("Charge outside this example's fully funded terms")
remaining_units = max(0, purchase_units - policy_charge / later_price)
net_policy_value = remaining_units * later_price

# Roll forward this illustrative asset share, not an individual account.
balance = 1_000 + 200 - 40
investment_return = balance * 0.05
asset_share = balance + investment_return
guaranteed = 1_000 + 100
bonus = guaranteed * 0.02
vested_benefit = guaranteed + bonus
print("Investment return and compound bonus (£):", investment_return, bonus)
final_bonus = 78
maturity_payment = vested_benefit + final_bonus
smoothing_difference = maturity_payment - asset_share

print("Unit-linked fund and policy")
print(fund.to_string())
print(f"Units purchased: {purchase_units:.0f}")
print(f"Later value: £{later_value:.2f}")
print(f"Units after policy charge: {remaining_units:g}")
print(f"Value after policy charge: £{net_policy_value:.2f}")

print("\nWith-profits policy")
print(f"Asset share: £{asset_share:.2f}")
print(f"Vested maturity benefit: £{vested_benefit:.2f}")
print(f"Maturity payment: £{maturity_payment:.2f}")
print(f"Payment less asset share: £{smoothing_difference:.2f}")

# Check independently stated results from the worked example.
assert purchase_price == 2 and later_price == 1.8
assert purchase_units == 475 and later_value == 855
assert remaining_units == 465 and net_policy_value == 837
assert abs(asset_share - 1218) < 1e-9
assert abs(vested_benefit - 1122) < 1e-9
assert abs(maturity_payment - 1200) < 1e-9
assert abs(smoothing_difference + 18) < 1e-9
```

**R:**

```r
library(dplyr)

# Fund expenses are already reflected in each unit price.
fund <- tibble(
  stage = c("purchase", "later"),
  assets = c(1050000, 950000),
  accrued_expenses = c(50000, 50000),
  units_outstanding = c(500000, 500000)
) |>
  mutate(unit_price = (assets - accrued_expenses) / units_outstanding)

purchase_price <- fund |> filter(stage == "purchase") |> pull(unit_price)
later_price <- fund |> filter(stage == "later") |> pull(unit_price)

# Entry and policy charges are separate from the fund expenses above.
premium <- 1000
entry_charge <- 50
policy_charge <- 18
stopifnot(entry_charge >= 0, entry_charge <= premium,
          purchase_price > 0, later_price > 0)
purchase_units <- (premium - entry_charge) / purchase_price
later_value <- purchase_units * later_price
stopifnot(policy_charge >= 0, policy_charge <= later_value)
remaining_units <- max(0, purchase_units - policy_charge / later_price)
net_policy_value <- remaining_units * later_price

# Roll forward this illustrative asset share, not an individual account.
balance <- 1000 + 200 - 40
investment_return <- balance * 0.05
asset_share <- balance + investment_return
guaranteed <- 1000 + 100
bonus <- guaranteed * 0.02
vested_benefit <- guaranteed + bonus
cat("Investment return and compound bonus (£):", investment_return, bonus, "\n")
final_bonus <- 78
maturity_payment <- vested_benefit + final_bonus
smoothing_difference <- maturity_payment - asset_share

cat("Unit-linked fund and policy\n")
print(fund)
cat(sprintf("Units purchased: %.0f\n", purchase_units))
cat(sprintf("Later value: £%.2f\n", later_value))
cat(sprintf("Units after policy charge: %g\n", remaining_units))
cat(sprintf("Value after policy charge: £%.2f\n", net_policy_value))

cat("\nWith-profits policy\n")
cat(sprintf("Asset share: £%.2f\n", asset_share))
cat(sprintf("Vested maturity benefit: £%.2f\n", vested_benefit))
cat(sprintf("Maturity payment: £%.2f\n", maturity_payment))
cat(sprintf("Payment less asset share: £%.2f\n", smoothing_difference))

# Check independently stated results from the worked example.
stopifnot(purchase_price == 2, later_price == 1.8)
stopifnot(purchase_units == 475, later_value == 855)
stopifnot(remaining_units == 465, net_policy_value == 837)
stopifnot(isTRUE(all.equal(asset_share, 1218)))
stopifnot(isTRUE(all.equal(vested_benefit, 1122)))
stopifnot(isTRUE(all.equal(maturity_payment, 1200)))
stopifnot(isTRUE(all.equal(smoothing_difference, -18)))
```

### A unit-linked contract over two years

This separate synthetic contract is not the earlier cohort. Its start fund is 100 units at £10. At each year start, a £1,000 premium buys units at the current price, then a fixed policy and mortality charge cancels units at that same price. The price rises 10% during year one and falls 10% during year two. Assume no other charges, exits or fund transactions. Actual contracts may calculate mortality charges using age, sum at risk and other factors; these fixed charges are illustrative.

In year one the premium buys 100 units and the £30 charge cancels three. The 197 units at £11 are worth £2,167. In year two the premium buys 90.909091 units and the £40 charge cancels 3.636364, leaving 284.272727 units. The price falls to £9.90 and the fund is £2,814.30. A 10% rise followed by a 10% fall does not restore the price: 11 × 0.9 = 9.9. The charges contribute towards expenses and insurance risk; they are not another deduction from the already reduced fund.

Suppose the contract pays the greater of the fund and £3,000 on death at the end of year two. The benefit is £3,000, including a £185.70 top-up over the fund. A contract paying fund plus £3,000 would instead pay £5,814.30; its premium and risk are different. If the person survives, the fund continues and the death benefit is not paid. This account alone cannot tell us whether the charges cover the insurer's costs.

**When the fund runs out.** Suppose a premium can be missed and the following rule applies at each charge date. After crediting any premium, collect at most the value of the available units. If the full charge is paid, even exactly, cover continues for the year. If any amount remains unpaid, the insurer waives the shortfall, the policy terminates immediately, and no death benefit is payable thereafter. There is no reinstatement in this model. Check the actual grace period, rights to pay arrears, and any separate guarantee of continuing cover before applying a rule to a real policy. This is a deliberately severe illustrative rule.

Replace the first year's return by −99% and omit the second premium. The 197 units now enter year two at £0.10 each. The £40 charge would require 400 units, but only 197 can be cancelled. The insurer collects **£19.70**, leaving **£20.30 unpaid**. Both the unit balance and the fund fall to zero. A death at the end of year two pays zero under the termination rule. Applying a £3,000 minimum to the empty fund without checking cover would create a claim after termination. A £20.30 premium at the charge date would instead buy the missing 203 units. All 400 would be cancelled, leaving the same empty fund **with** cover, and a qualifying death would pay £3,000. The fund balance alone cannot identify the insurance obligation.

The scripts follow one policy in date order because each purchase depends on the previous price and each cancellation on the units still held. They assume positive prices throughout and round the balance after charges to ten decimal places in pounds. This prevents a tiny numerical error at exact payment from ending cover. A production system needs the contractual rounding rule. If a fund can become worthless, the model needs a separate rule for purchases and cancellations at zero price.

The exact-payment case uses the shortfall from the missed-premium case. Compare `covered` at the same zero closing balance. Only the exact-payment case still pays the minimum death benefit. The final calculation uses the original fund path for the top-up and non-unit reserve below.

**Python:**

```python
import pandas as pd

# Each row gives the start premium and charge (£), then the price return.
terms = pd.DataFrame({
    "year": [1, 2],
    "premium": [1000.0, 1000.0],
    "charge": [30, 40],
    "price_return": [0.10, -0.10],
})


minimum = 3000


def project(schedule):
    units, price = 100.0, 10.0
    rows = []
    for row in schedule.sort_values("year").itertuples():
        if min(row.premium, row.charge) < 0 or row.price_return <= -1:
            raise ValueError("Require non-negative cash inputs and positive prices")

        # Buy first. Never cancel more units than the policy owns.
        bought = row.premium / price
        available = units + bought
        # Suppress floating-point noise at exact payment.
        balance = round(available * price - row.charge, 10)
        shortfall = max(-balance, 0)
        covered = balance >= 0
        units = max(balance, 0) / price
        cancelled = available - units

        price *= 1 + row.price_return
        fund = units * price
        rows.append({
            "year": row.year, "bought": bought, "cancelled": cancelled,
            "units": units, "price": price, "fund": fund,
            "shortfall": shortfall, "covered": covered,
        })
        if not covered:
            break  # Immediate termination, no automatic reinstatement.

    # Test the year-two death benefit only if cover continues.
    death_benefit = max(fund, minimum) if covered else 0
    return pd.DataFrame(rows), death_benefit


# A missed second premium makes the severe price fall consequential.
stress = terms.copy()
stress.loc[stress.year == 1, "price_return"] = -0.99
stress.loc[stress.year == 2, "premium"] = 0

# Pay just enough at the second charge date to preserve cover.
missed, _ = project(stress)
exact = stress.copy()
exact.loc[exact.year == 2, "premium"] = missed.set_index("year").loc[2, "shortfall"]

results = {}
for label, schedule in [("base", terms), ("stress", stress), ("exact", exact)]:
    ledger, benefit = project(schedule)
    results[label] = (ledger.set_index("year"), benefit)
    print(label)
    print(ledger.round(6).to_string(index=False))
    print(f"Year-two death benefit £{benefit:.2f}")
    assert (ledger.units >= 0).all() and (ledger.fund >= 0).all()


# Only the top-up is outside the unit account in the base contract.
base, benefit = results["base"]
fund = base.loc[2, "fund"]
top_up = benefit - fund
alternative = fund + minimum
death_probability, admin_expense, interest = 0.01, 45, 0.03
charge = terms.set_index("year").loc[2, "charge"]
expected_top_up = death_probability * top_up
non_unit = (admin_expense + expected_top_up) / (1 + interest) - charge
print("Year-two opening unit reserve (£):", base.loc[1, "fund"])
print("Base top-up, alternative benefit, expected top-up and non-unit reserve (£):",
      top_up, alternative, expected_top_up, non_unit)
print("Exact premium (£):", exact.set_index("year").loc[2, "premium"])

assert abs(top_up - 185.70) < 1e-8 and abs(alternative - 5814.30) < 1e-8
assert abs(non_unit - 5.492233009708734) < 1e-8
assert results["stress"][1] == 0 and results["exact"][1] == minimum
assert results["exact"][0].loc[2, "fund"] == 0
assert results["exact"][0].loc[2, "covered"]
```

**R:**

```r
library(dplyr)

# Each row gives the start premium and charge (£), then the price return.
terms <- tibble(
  year = 1:2,
  premium = c(1000, 1000),
  charge = c(30, 40),
  price_return = c(0.10, -0.10)
)

minimum <- 3000

project <- function(schedule) {
  units <- 100
  price <- 10
  rows <- list()
  for (period in sort(schedule$year)) {
    step <- schedule |> filter(year == period)
    stopifnot(step$premium >= 0, step$charge >= 0, step$price_return > -1)

    # Buy first. Never cancel more units than the policy owns.
    bought <- step$premium / price
    available <- units + bought
    # Suppress floating-point noise at exact payment.
    balance <- round(available * price - step$charge, 10)
    shortfall <- max(-balance, 0)
    covered <- balance >= 0
    units <- max(balance, 0) / price
    cancelled <- available - units

    price <- price * (1 + step$price_return)
    fund <- units * price
    rows[[as.character(period)]] <- tibble(
      year = period, bought, cancelled, units, price, fund, shortfall, covered
    )
    if (!covered) break  # Immediate termination, no automatic reinstatement.
  }

  # Test the year-two death benefit only if cover continues.
  death_benefit <- if (covered) max(fund, minimum) else 0
  list(ledger = bind_rows(rows), benefit = death_benefit)
}

# A missed second premium makes the severe price fall consequential.
stress <- terms |>
  mutate(
    price_return = if_else(year == 1, -0.99, price_return),
    premium = if_else(year == 2, 0, premium)
  )

# Pay just enough at the second charge date to preserve cover.
missed <- project(stress)$ledger
exact_amount <- filter(missed, year == 2)$shortfall
exact <- stress |> mutate(premium = if_else(year == 2, exact_amount, premium))
cases <- list(base = terms, stress = stress, exact = exact)
results <- list()
for (label in names(cases)) {
  result <- project(cases[[label]])
  results[[label]] <- result
  cat(label, "\n")
  print(as.data.frame(result$ledger), digits = 8)
  cat(sprintf("Year-two death benefit £%.2f\n", result$benefit))
  stopifnot(all(result$ledger$units >= 0), all(result$ledger$fund >= 0))
}


# Only the top-up is outside the unit account in the base contract.
base <- results$base$ledger
fund <- filter(base, year == 2)$fund
top_up <- results$base$benefit - fund
alternative <- fund + minimum
death_probability <- 0.01
admin_expense <- 45
interest <- 0.03
charge <- filter(terms, year == 2)$charge
expected_top_up <- death_probability * top_up
non_unit <- (admin_expense + expected_top_up) / (1 + interest) - charge
print(list(opening_unit_reserve = filter(base, year == 1)$fund, top_up = top_up,
           alternative = alternative, expected_top_up = expected_top_up,
           non_unit = non_unit, exact_premium = exact_amount))

last <- filter(results$exact$ledger, year == 2)
stopifnot(abs(top_up - 185.70) < 1e-8, abs(alternative - 5814.30) < 1e-8,
          abs(non_unit - 5.492233009708734) < 1e-8,
          results$stress$benefit == 0, results$exact$benefit == minimum,
          last$fund == 0, last$covered)
```

**What else must the insurer provide for?** Return to the base case immediately before the year-two premium. The unit reserve here reflects the obligation represented by 197 units worth £2,167. If matching assets back the units, a change in unit price moves both together. The insurer still has expenses and the risk of paying more than the units are worth. A **non-unit reserve** values the remaining outgo less receipts outside the unit account. The historical [*Life Office Practice Definitions*](https://www.actuaries.org.uk/system/files/documents/pdf/LifeOfficeDefinitions.pdf#page=15) distinguishes these two components.

To isolate the difference, end the projection after year two with the fund paid on survival. Assume the stated fund path, 1% probability of death at year end, £45 year-end administration expense per opening policy, no lapses, and a 3% discount rate. The whole premium buys units, so only the £40 cancellation charge is available now for non-unit costs. The expected death top-up is 0.01 × £185.70 = £1.857. The illustrative prospective non-unit reserve is (£45 + £1.857)/1.03 − £40 = **£5.49**. Including the full £3,000 death payment in this calculation would count the portion already backed by units twice. A lower fund increases the top-up while cover remains, but depletion can also remove charges and end cover. Reproject both under the same policy rules. This single-path calculation omits investment uncertainty, future years, tax, and any required valuation margins.

### A dated guarantee and exits

A different contract guarantees a maturity fund of at least £100 at the end of one year. From 100 opening policies, suppose 2 die and 3 lapse before maturity, as mutually exclusive events. On those exits the fund is paid without this maturity guarantee; 95 remain. Conditional on remaining, the maturity fund is £80 or £120 with equal probability. The top-up is respectively £20 or zero. Expected top-up per remaining policy is £10 and per opening policy is 0.95 × £10 = £9.50 at maturity. At 5% effective interest its issue-date value is £9.50 / 1.05 = £9.0476. This is the expected guarantee top-up on the stipulated physical scenarios, not the whole benefit or its market-consistent price. The latter requires appropriate market-consistent scenarios and discounting, where available; hedging, expenses and capital also matter. The example assumes exit probabilities do not depend on fund outcomes. If low-fund policyholders are more likely to stay for the guarantee, that independence fails and the top-up can be understated.

For instance, take 50 opening policies in each fund state; if 48 low-fund and 47 high-fund policies remain, expected aggregate top-up is 48 × £20 = £960, rather than £950 under uniform 95% retention. Both have 95 remaining, but selection changes the guarantee exposure. This illustrates a possible dependence, not a forecast of behaviour.

The two implementations keep the number remaining fixed and change its distribution between fund states. Compare the total top-ups before discounting the uniform case per opening policy.

**Python:**

```python
import pandas as pd

# Two deaths and three lapses lose the maturity guarantee.
opening, deaths, lapses = 100, 2, 3
remaining = opening - deaths - lapses
scenarios = pd.DataFrame({
    "fund": [80.0, 120.0],
    "probability": [0.5, 0.5],
    "selected_remaining": [48, 47],
})
scenarios["top_up"] = (100 - scenarios.fund).clip(lower=0)
assert scenarios.selected_remaining.sum() == remaining

# Compare the same number of survivors under two retention patterns.
expected_top_up = sum(scenarios.probability * scenarios.top_up)
uniform_total = remaining * expected_top_up
selected_total = sum(scenarios.selected_remaining * scenarios.top_up)
per_opening = uniform_total / opening
print("Remaining, expected top-up per remaining and per opening policy:",
      remaining, expected_top_up, per_opening)
print(scenarios.to_string(index=False))
print("Uniform and selective totals (£):", uniform_total, selected_total)
print("Uniform present value per opening policy (£):",
      round(uniform_total / opening / 1.05, 4))
assert remaining == 95 and expected_top_up == 10
assert uniform_total == 950 and selected_total == 960
assert abs(per_opening / 1.05 - 190/21) < 1e-10
```

**R:**

```r
library(dplyr)

# Two deaths and three lapses lose the maturity guarantee.
opening <- 100
deaths <- 2
lapses <- 3
remaining <- opening - deaths - lapses
scenarios <- tibble(
  fund = c(80, 120),
  probability = c(0.5, 0.5),
  selected_remaining = c(48, 47)
) |>
  mutate(top_up = pmax(100 - fund, 0))
stopifnot(sum(scenarios$selected_remaining) == remaining)

# Compare the same number of survivors under two retention patterns.
totals <- scenarios |>
  summarise(
    expected_top_up = sum(probability * top_up),
    per_opening = remaining * expected_top_up / opening,
    uniform_total = remaining * sum(probability * top_up),
    selected_total = sum(selected_remaining * top_up),
    uniform_pv_per_entrant = uniform_total / opening / 1.05
  )
print(scenarios)
cat("Totals and issue-date value per opening policy (£)\n")
print(as.data.frame(totals), digits = 7)
stopifnot(remaining == 95, totals$expected_top_up == 10,
          totals$uniform_total == 950, totals$selected_total == 960,
          abs(totals$uniform_pv_per_entrant - 190/21) < 1e-10)
```

### Valuing a maturity guarantee over two periods

Consider a separate synthetic unit-linked contract with fund £100 and a guarantee paying the shortfall below £100 at maturity in two years. No death, lapse, charges or withdrawals occur before maturity; the guarantee is always in force. Each year the fund moves up by 20% or down by 20%, and cash earns 5% annually. Trading and borrowing at that rate and fractional fund units are possible without costs or restrictions. In this two-state model we can reproduce either pair of next-year payments by choosing amounts of fund and cash. The cash growth factor lies strictly between the two fund growth factors, 0.8 < 1.05 < 1.2, so neither investment always beats the other. They are not a real fund model or a quote.

![A two-period fund tree starts at £100, rises or falls by 20% each year, and ends at £144, £96 or £64; the £100 floor gives top-ups of £0, £4 and £36.](figures/guarantee-tree.svg)

Write U for an up move and D for a down move. The four fund paths UU, UD, DU and DD end at £144, £96, £96 and £64. Their guarantee top-ups are £0, £4, £4 and £36. With an illustrative conditional physical up probability of 0.55 at every node, the expected top-up is £9.27 at maturity, or £8.4082 discounted at 5%. This is a discounted physical expectation, not the hedge price. To value a portfolio of fund and cash by discounted averaging, the weights must recover both traded prices today. Cash grows by 1.05 in either state. For the fund we therefore require an up weight $w$ satisfying $1.2w + 0.8(1-w)=1.05$. Solving gives the risk-neutral weight (1.05 − 0.8)/(1.2 − 0.8) = 0.625. It is not an arbitrary forecast of returns. These weights give a £6.9375 expected top-up at maturity and a **£6.2925** issue-date hedge value after discounting twice.

**Construct the hedge.** Work back one year from the payments. Let $S_u$ and $S_d$ be the two possible next fund prices, and $H_u$ and $H_d$ the amounts the hedge must deliver. Hold $h$ fund units and £$b$ cash now. The two requirements are

$$
h S_u + 1.05 b = H_u \quad \text{and} \quad h S_d + 1.05 b = H_d.
$$

Subtract the second equation from the first. Cash cancels because it earns the same return in both states. The difference in the required payments must therefore be financed entirely by the difference in fund values. Solve for the units, then use the down state to find the required cash,

$$
h = \frac{H_u-H_d}{S_u-S_d}, \qquad b = \frac{H_d-hS_d}{1.05}.
$$

With today's fund price $S$, the hedge costs $hS+b$. A negative holding means selling borrowed units and buying them back later. The top-up grows as the fund falls, so a short position has the right direction. In this model a different price for exactly the same future payments would allow you to buy the cheaper position and sell the dearer one, locking in the difference without a future net payment. That is why the replication cost supplies the no-arbitrage value.

After U the fund is £120. The top-ups at £144 and £96 are £0 and £4, giving $h=(0-4)/(144-96)=-1/12$. In the down state we need £4 for the benefit and £8 to buy back the borrowed units, so cash at that node is (£4 + £8)/1.05 = £11.4286. The hedge costs £11.4286 − £120/12 = **£1.4286**. After D the fund is £80. The payoffs at £96 and £64 are £4 and £36. We need (4 − 36)/(96 − 64) = −1 unit and (£36 + £64)/1.05 = £95.2381 cash, worth **£15.2381** together.

At issue the two required payments are now the costs of these replacement portfolios. Apply the same subtraction to obtain (1.4286 − 15.2381)/(120 − 80) ≈ −0.345238 units and (15.2381 + 0.345238 × 80)/1.05 ≈ £40.8163 cash. The net cost is £6.2925 using unrounded holdings. After U the position is worth approximately −0.345238 × £120 + £40.8163 × 1.05 = £1.4286. After D the same calculation at £80 gives £15.2381. Each amount buys precisely the next hedge without adding money. This is a self-financing strategy under the trading assumptions.

**Transfer.** If the maturity floor falls to £96, what is the value at issue? What fund and cash holdings are needed initially and after each first move? Check the middle paths before calculating.

Only DD pays, now £32. After U both possible payments are zero, so hold no fund or cash. After D the holding is (0 − 32)/(96 − 64) = −1 unit, backed by (£32 + £64)/1.05 = £91.4286 cash. Its value is £11.4286. At issue this means (0 − 11.4286)/(120 − 80) ≈ −0.285714 units and (11.4286 + 0.285714 × 80)/1.05 ≈ £32.6531 cash. The net cost is **£4.0816**, also obtained as (0.375² × 32)/1.05². Keeping the old holdings would still fund £4 on each middle path and £36 after DD, overpaying for the revised promise.

The result is a model guarantee value, not the total policy premium: expenses, capital, profit and any death or lapse benefits remain separate. If lapse depends on the fund or the guarantee also pays on death, the payoff and hedge change; mortality and behavioural risks need assumptions and may not be hedgeable by the fund and cash alone. Real markets have transaction costs, discrete trading, model error and constraints, and may be incomplete. Calibration and applicable valuation rules matter; the two-state model alone does not establish a market-consistent price in practice.

Section 3.4.5 of [ASOP No. 54](https://www.actuarialstandardsboard.org/asops/pricing-of-life-insurance-and-annuity-products/) discusses comparison with market prices when liquid instruments can replicate a benefit. The stylised model above has no observed market quote against which to check its assumptions.

The scripts construct all four paths from the two possible returns. For each floor they solve the two payment equations at each node, test both next payments, and compare the issue cost with the discounted weighted sum. Values in the prose are rounded after calculation.

**Python:**

```python
import pandas as pd

# Cash grows at a factor between the two possible fund returns.
initial_fund = 100.0
up, down = 1.20, 0.80
growth = 1.05
assert 0 < down < growth < up
market_up = (growth - down) / (up - down)
physical_up = 0.55

# Each branch has a fund factor and two different weights.
branches = pd.DataFrame({
    "move": ["U", "D"],
    "factor": [up, down],
    "market": [market_up, 1 - market_up],
    "physical": [physical_up, 1 - physical_up],
})
paths = branches.merge(branches, how="cross", suffixes=("_1", "_2"))
paths["path"] = paths.move_1 + paths.move_2
paths["terminal_fund"] = initial_fund * paths.factor_1 * paths.factor_2
paths["market"] = paths.market_1 * paths.market_2
paths["physical"] = paths.physical_1 * paths.physical_2
paths = paths.set_index("path")[["terminal_fund", "market", "physical"]]


def hedge(fund, pay_up, pay_down):
    # Subtract the two payoff equations to eliminate the cash account.
    units = (pay_up - pay_down) / (fund * up - fund * down)
    cash = (pay_down - units * fund * down) / growth
    value = units * fund + cash

    # Both branches must be funded, including the cost of rebalancing.
    assert abs(units * fund * up + cash * growth - pay_up) < 1e-8
    assert abs(units * fund * down + cash * growth - pay_down) < 1e-8
    return {"units": units, "cash": cash, "value": value}


for floor in (100, 96):
    paths["top_up"] = (floor - paths.terminal_fund).clip(lower=0)
    payoff = paths.top_up
    after_up = hedge(initial_fund * up, payoff["UU"], payoff["UD"])
    after_down = hedge(initial_fund * down, payoff["DU"], payoff["DD"])
    issue = hedge(initial_fund, after_up["value"], after_down["value"])

    # Check replication against a separate weighted sum of terminal payoffs.
    market_maturity = sum(paths.market * payoff)
    physical_maturity = sum(paths.physical * payoff)
    market_value = market_maturity / growth**2
    physical_value = physical_maturity / growth**2
    assert abs(issue["value"] - market_value) < 1e-8

    positions = pd.DataFrame({"issue": issue, "U": after_up, "D": after_down})
    print(f"Floor £{floor}")
    print("Market and physical maturity expectations (£):",
          market_maturity, physical_maturity)
    print("Issue hedge after U and D (£):",
          issue["units"] * initial_fund * up + issue["cash"] * growth,
          issue["units"] * initial_fund * down + issue["cash"] * growth)
    print(paths.to_string())
    print(positions.T.to_string())
    print(f"Market value £{market_value:.4f}, "
          f"discounted physical expectation £{physical_value:.4f}")
```

**R:**

```r
library(dplyr)

# Cash grows at a factor between the two possible fund returns.
initial_fund <- 100
up <- 1.20
down <- 0.80
growth <- 1.05
stopifnot(0 < down, down < growth, growth < up)
market_up <- (growth - down) / (up - down)
physical_up <- 0.55

# Each branch has a fund factor and two different weights.
branches <- tibble(
  move = c("U", "D"),
  factor = c(up, down),
  market = c(market_up, 1 - market_up),
  physical = c(physical_up, 1 - physical_up)
)
paths <- cross_join(branches, branches, suffix = c("_1", "_2")) |>
  transmute(
    path = paste0(move_1, move_2),
    terminal_fund = initial_fund * factor_1 * factor_2,
    market = market_1 * market_2,
    physical = physical_1 * physical_2
  )

hedge <- function(fund, pay_up, pay_down) {
  # Subtract the two payoff equations to eliminate the cash account.
  units <- (pay_up - pay_down) / (fund * up - fund * down)
  cash <- (pay_down - units * fund * down) / growth
  value <- units * fund + cash

  # Both branches must be funded, including the cost of rebalancing.
  stopifnot(
    abs(units * fund * up + cash * growth - pay_up) < 1e-8,
    abs(units * fund * down + cash * growth - pay_down) < 1e-8
  )
  tibble(units, cash, value)
}

for (guarantee in c(100, 96)) {
  outcomes <- paths |> mutate(top_up = pmax(guarantee - terminal_fund, 0))
  payoff <- setNames(outcomes$top_up, outcomes$path)
  after_up <- hedge(initial_fund * up, payoff[["UU"]], payoff[["UD"]])
  after_down <- hedge(initial_fund * down, payoff[["DU"]], payoff[["DD"]])
  issue <- hedge(initial_fund, after_up$value, after_down$value)

  # Check replication against a separate weighted sum of terminal payoffs.
  values <- outcomes |>
    summarise(
      market_maturity = sum(market * top_up),
      physical_maturity = sum(physical * top_up),
      market_value = market_maturity / growth^2,
      physical_value = physical_maturity / growth^2
    )
  stopifnot(abs(issue$value - values$market_value) < 1e-8)

  positions <- bind_rows(issue = issue, U = after_up, D = after_down,
                         .id = "node")
  cat("Floor (£):", guarantee, "\n")
  print(values)
  cat("Issue hedge after U and D (£):",
      issue$units * initial_fund * up + issue$cash * growth,
      issue$units * initial_fund * down + issue$cash * growth, "\n")
  print(outcomes)
  print(as.data.frame(positions), digits = 7)
  cat(sprintf("Market value £%.4f, discounted physical expectation £%.4f\n",
              values$market_value, values$physical_value))
}
```

### Income for two lives

For another independent illustration, an annuity pays £1,000 at the end of year one and £1,030 at the end of year two if at least one of two named people is alive. Suppose each person's annual conditional survival is constant, 0.9 and 0.8 respectively, and their survivals are independent. At year one the probability at least one survives is 1 − 0.1 × 0.2 = 0.98. At year two it is 1 − (1 − 0.81)(1 − 0.64) = 0.9316. At 5% the two-payment value is 980/1.05 + 959.548/1.05² = £1,803.67. This is a joint-survivor promise: a contract paying only while both live would use the product of their survival probabilities instead. Dependence, age, payment escalation terms and continuation percentage matter; this two-year calculation does not value a lifetime pension.

The scripts derive each person's survival from the annual probability and discount the escalating payments. Check the independence assumption before using the product of the two death probabilities.

**Python:**

```python
import pandas as pd

# Each successive payment grows by 3% and requires at least one survivor.
annuity = pd.DataFrame({"year": [1, 2]})
annuity["payment"] = 1000 * 1.03 ** (annuity.year - 1)
annuity["survival_a"] = 0.9 ** annuity.year
annuity["survival_b"] = 0.8 ** annuity.year

# Independence lets us multiply the probabilities of both having died.
annuity["either_alive"] = 1 - (1 - annuity.survival_a) * (1 - annuity.survival_b)
annuity["expected_payment"] = annuity.payment * annuity.either_alive
annuity["present_value"] = annuity.expected_payment / 1.05 ** annuity.year
print(annuity.to_string(index=False))
print(f"Income value £{annuity.present_value.sum():.2f}")
assert abs(annuity.present_value.sum() - (980 / 1.05 + 959.548 / 1.05**2)) < 1e-8
```

**R:**

```r
library(dplyr)

# Each successive payment grows by 3% and requires at least one survivor.
annuity <- tibble(year = 1:2) |>
  mutate(
    payment = 1000 * 1.03^(year - 1),
    survival_a = 0.9^year,
    survival_b = 0.8^year
  )

# Independence lets us multiply the probabilities of both having died.
income <- annuity |>
  mutate(
    either_alive = 1 - (1 - survival_a) * (1 - survival_b),
    expected_payment = payment * either_alive,
    present_value = expected_payment / 1.05^year
  )
print(as.data.frame(income), digits = 10)
cat(sprintf("Income value £%.2f\n", sum(income$present_value)))
stopifnot(abs(sum(income$present_value) - (980 / 1.05 + 959.548 / 1.05^2)) < 1e-8)
```

## Annuities, guarantees and policyholder choice

A life annuity turns a premium or accumulated fund into income contingent on survival. The insurer must finance payments for people who live longer than expected. This section follows the same synthetic 1,000 entrants aged 40 as the term-insurance case, but examines a separate ten-year income contract: £10,000 is paid at each year end if the recipient is alive at that date. Flat annual mortality is 1%, conditional on survival at the previous year end; interest is 3% effective annually. The annuity ends at year ten even if the person survives. There are no expenses, tax, investment defaults or lapses in this income calculation. These are assumptions for teaching, not population data or product terms.

### From survival to income

At issue, survival probability is one. Under the stipulated constant year-to-year conditional rate, survival to the end of year one is 0.99 and survival to the end of year two is 0.99 × 0.99 = 0.9801. The multiplication uses conditional probabilities; it does not require independence between different people's deaths. In year two the £10,000 payment is made only on that survival event, so its expected amount per entrant is £9,801. For 1,000 identical entrants the expected number receiving it is 980.1, and the expected aggregate payment is £9.801 million. Fractional expected people are averages, not actual individuals.

At 3% effective interest, £1 in one year has present value $v=1/1.03$; a payment at year end t is discounted by $v^t$. Each expected income payment must be discounted at its own date. For example, the year-two contribution is £10,000 × 0.9801 / $1.03^2$ = £9,238.38. The ten-year life-only expected present value per entrant is

$$10,000\sum_{t=1}^{10}(0.99/1.03)^t = £80,946.06.$$

The [Society of Actuaries publication on financial mathematics](https://www.soa.org/globalassets/assets/files/static-pages/research/arch/2005/arch05v39n2_3.pdf#page=15) derives an annual life-annuity identity with payments at year ends and explains its finite-term extension. The timing matches this example; its inputs and computed values are synthetic. At issue the expected present value for 1,000 identical entrants is £80.946 million. The total is an expectation even if lives are dependent; a risk assessment must separately consider dependence and uncertainty. This number is a modelled benefit value, not automatically a commercial premium or accounting liability.

| End of year | Survival probability | Expected recipients per 1,000 | Expected payment per entrant | Discount factor | Present value per entrant |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.990000 | 990.0 | £9,900.00 | 0.970874 | £9,611.65 |
| 2 | 0.980100 | 980.1 | £9,801.00 | 0.942596 | £9,238.38 |

The contract and timing matter as much as the arithmetic. An advance annuity paying at issue has a certain first payment and a different factor. An annuity continuing for life beyond year ten needs mortality and discount assumptions for later years. Changing only a label while leaving the schedule unchanged would value the wrong promise.

For retirement income, suppose the buyer wants payments for as long as they live. The ten-year schedule stops even if the buyer is still alive. To extend it, project survival and payments beyond year ten, specify any increases and whether a survivor continues to receive income, and compare the resulting payment dates with the assets available to fund them. A fixed term leaves the buyer to finance any later years.

![Expected income per entrant declines over time; the lower mortality scenario stays above the base.](figures/income.svg)

The figure shows undiscounted expected income, not actual payments to any one person. With 0.5% mortality more recipients remain at every year end than with 1% mortality.

### A five-year certain guarantee

Now retain the same income and term, but guarantee the first five year-end payments. If the recipient dies during that period, the remaining guaranteed payments through year five go to a named beneficiary. Payments after year five occur only if the original recipient is alive at the payment date; the guarantee does not restart at death. Thus the payment probability in each of years one to five is one; from year six onwards it is the original recipient's survival probability. Death at the year-end payment instant is assumed to occur before payment eligibility is tested. For the guaranteed part that ordering makes no difference; for the life-only part it is part of the convention.

\PrimerNeedSpace{8\baselineskip}

| Year | Life-only probability | Five-year certain probability |
|---:|---:|---:|
| 1 | 0.99 | 1.00 |
| 2 | 0.9801 | 1.00 |
| 6 | 0.941480 | 0.941480 |

In years one and two the beneficiary receives the payment if the recipient has already died. In year six the guarantee has ended, so the original recipient must be alive.

The guaranteed value is £82,275.40, an increase of £1,329.33 before rounding. Derive the difference by summing £10,000 × (1 − survival probability) × discount factor for years one to five. This identifies the additional payments: they arise only after death and only inside the certain period. A common error is to value the same life-only payments and add a full five-year annuity; that double counts payments to survivors. Another is to replace survival by one for all ten years, extending the guarantee beyond its stated duration.

A guarantee cannot reduce this model's payment at any date, so its expected present value must be at least that of life-only income when discounted at positive factors. It can be equal, for example if mortality is zero during the certain period. This is a useful check on any implementation, not a guarantee of actual insurer profit.

### Longevity and decision consequences

Reduce the annual death probability to 0.5%, keeping the other assumptions fixed. The life-only annuity value rises to £83,092.38, an increase of £2,146.31: more people remain eligible for later payments. Under the same independent change, the separate £100,000 ten-year term death benefit from the pricing case falls from £8,176.37 to £4,175.50. These outcomes use opposite triggers: living to a payment date versus dying during a covered year. The comparison is a deterministic stress, not a probability distribution of outcomes or an estimate of the cost of hedging longevity.

| Annual mortality | Plain annuity EPV | Five-year-certain EPV | Guarantee uplift |
|---|---:|---:|---:|
| 1% | £80,946.06 | £82,275.40 | £1,329.33 |
| 0.5% | £83,092.38 | £83,761.41 | £669.03 |

Lower mortality raises the cost of the plain annuity because more payments are made to surviving annuitants, but reduces the incremental guarantee cost because fewer deaths occur during the certain period. The table changes mortality alone; no fitted longevity improvement, payment escalation or dependence is modelled. This guaranteed payment is not an exercise option: it does not depend on a policyholder choosing whether to surrender.

A separate hand check uses v = 1/1.03 and p = 1 − q. The plain value is £10,000 times the ten-term geometric sum of (vp)^t, t = 1,…,10. The guarantee uplift is £10,000 times the sum of v^t(1 − p^t) for t = 1,…,5. Decimal arithmetic on these sums gives £80,946.063308 and £1,329.333671 at q = 1%, and £83,092.375950 and £669.029214 at q = 0.5%. Adding each pair gives the guaranteed values. The [SOA financial mathematics paper](https://www.soa.org/globalassets/assets/files/static-pages/research/arch/2005/arch05v39n2_3.pdf#page=15) derives the annual life-annuity survival-weighted value and its finite-term extension; the certain-period comparison is this example's own calculation.


A decision-maker could use the changed payment schedule to compare liabilities with assets expected at corresponding dates. A higher present value alone does not establish a liquidity shortfall: actual payment timing, asset cash flows, variability, capital and contractual expenses also matter. Mortality uncertainty affects the whole cohort and may be correlated across people; diversification of individual outcomes does not eliminate a shared assumption error. Age, selection, improvements over time and the underlying population require evidence before any practical use.

### A different guarantee: surrender choice

A five-year certain period is automatic; it does not ask the recipient to choose. To see behavioural optionality, consider a separate hypothetical policy at a decision date. Its holder can surrender for £500 immediately or continue. Suppose the holder values continuation personally at £600 on that date: under the stipulated rule of choosing the higher personal value, they continue. If circumstances change that value to £400, they surrender for £500. The personal continuation value is an input to a simplified decision, not necessarily the insurer's expected liability or an observable market price.

Suppose 1,000 policies face this choice and, in one stipulated scenario, 20% surrender. Immediate insurer outgo is 200 × £500 = £100,000 and 800 policies remain for subsequent cash flows. At 60% exercise the immediate outgo is £300,000 and 400 remain. Those calculations describe scenario cash flows only: without specifying and valuing the remaining contracts, we cannot compare total insurer cost. A rational choice under the assumed personal values is not proof of actual behaviour. Liquidity needs, health, information, charges and selection can affect exercise, and market conditions may change both the attractiveness of the option and the insurer's exposure. Valuing the option requires a model of future states and exercise, not merely the maximum of two arbitrary point estimates.

### Try the transfer

Before looking at the feedback after the examples, calculate the value of the same income with three years certain. Is it between life-only and five years certain? In the separate surrender example, what immediate outgo and continuing count result if 35% of 1,000 policies exercise? Explain why that outgo alone does not establish the option's total cost.

### Reproduce the annual schedules

Both complete examples use the same assumptions and output a table for each scenario. Python requires pandas; R requires dplyr. Values are rounded only for display. The certain-period input is a number of whole years between zero and ten; the supplied examples use integers.

The comparison also values the separate term death benefit under both mortality assumptions. For the 35% surrender exercise, it reports counts and cash at the decision date only. The later comparison of total obligations adds a stipulated value for continuing policies.

**Python:**

```python
import pandas as pd


entrants = 1000

def value_annuity(q, certain_years):
    if not 0 <= q <= 1 or certain_years not in range(11):
        raise ValueError("q and certain years outside supported range")

    year = pd.Series(range(1, 11))
    survival = (1 - q) ** year
    discount = (1 / 1.03) ** year
    payment_probability = survival.where(year > certain_years, 1.0)

    # The certain-period payment continues to a beneficiary after death.
    table = pd.DataFrame(
        {
            "year": year,
            "survival": survival,
            "payment_probability": payment_probability,
            "discount": discount,
            "recipients": entrants * payment_probability,
            "expected_income": 10000 * payment_probability,
        }
    )

    table["cohort_income"] = entrants * table.expected_income
    table["payment_pv"] = table.expected_income * discount
    return table, table["payment_pv"].sum()


values = {}
for label, q, certain in [
    ("life only", 0.01, 0),
    ("five years certain", 0.01, 5),
    ("lower mortality", 0.005, 0),
    ("lower mortality, five years certain", 0.005, 5),
    ("three years certain", 0.01, 3),
]:
    schedule, value = value_annuity(q, certain)
    values[q, certain] = value
    print(label)
    print(schedule.to_string(index=False, float_format=lambda x: f"{x:.6f}"))
    print(f"expected present value={value:.2f}")

# Separate life-only income from the death benefit at the same mortality.
for q in (0.01, 0.005):
    term = sum(100000 * (1 - q)**(year - 1) * q / 1.03**year
               for year in range(1, 11))
    uplift = values[q, 5] - values[q, 0]
    print("Mortality, term EPV, life-only EPV and five-year uplift (£):",
          q, term, values[q, 0], uplift)
print("Life-only increase (£):", values[0.005, 0] - values[0.01, 0])
print("Base life-only cohort EPV (£):", entrants * values[0.01, 0])

# A different policy offers immediate surrender. No continuation value is assumed.
opening, fraction, payment = 1000, 0.35, 500
surrendered = opening * fraction
print("Surrendered, continuing and immediate outgo (£):",
      surrendered, opening - surrendered, surrendered * payment)
assert surrendered == 350 and surrendered * payment == 175000
assert abs(term - 4175.50) < 0.005
assert abs(values[0.01, 3] - 81502.53) < 0.005

# Geometric-series benchmark for the five-year certain contract.
assert abs(value_annuity(0.01, 5)[1] - 82275.39697905781) < 1e-8
```

**R:**

```r
library(dplyr)


entrants <- 1000

value_annuity <- function(q, certain_years) {
  if (length(q) != 1 || length(certain_years) != 1 ||
        is.na(q) || is.na(certain_years) || q < 0 || q > 1 ||
        certain_years < 0 || certain_years > 10 ||
        certain_years != floor(certain_years)) {
    stop("q and certain years outside supported range")
  }

  # The certain-period payment continues to a beneficiary after death.
  table <- tibble(year = 1:10) |>
    mutate(
      survival = (1 - q) ^ year,
      discount = (1 / 1.03) ^ year,
      payment_probability = if_else(year <= certain_years, 1, survival),
      recipients = entrants * payment_probability,
      expected_income = 10000 * payment_probability,
      cohort_income = entrants * expected_income,
      payment_pv = expected_income * discount
    ) |>
    select(year, survival, payment_probability, discount, recipients,
           expected_income, cohort_income, payment_pv)

  list(table = table, value = sum(table$payment_pv))
}

show_annuity <- function(result) {
  print(as.data.frame(result$table), digits = 10)
  cat(sprintf("expected present value=%.2f\n", result$value))
}

cases <- tibble(
  mortality = c(0.01, 0.01, 0.005, 0.005, 0.01),
  certain = c(0, 5, 0, 5, 3)
)
cases$value <- NA_real_
for (row in seq_len(nrow(cases))) {
  q <- cases$mortality[row]
  certain <- cases$certain[row]
  cat("Mortality and certain years:", q, certain, "\n")
  result <- value_annuity(q, certain)
  show_annuity(result)
  cases$value[row] <- result$value
}

# Separate life-only income from the death benefit at the same mortality.
comparison <- cases |>
  filter(certain == 0) |>
  rename(plain = value) |>
  left_join(filter(cases, certain == 5) |> select(mortality, guaranteed = value),
            by = "mortality", relationship = "one-to-one") |>
  rowwise() |>
  mutate(term = sum(100000 * (1 - mortality)^(0:9) * mortality / 1.03^(1:10)),
         uplift = guaranteed - plain) |>
  ungroup()
print(as.data.frame(comparison), digits = 10)
base <- filter(comparison, mortality == 0.01)
lower <- filter(comparison, mortality == 0.005)
cat("Life-only increase (£):", lower$plain - base$plain, "\n")
cat("Base life-only cohort EPV (£):", entrants * base$plain, "\n")

# A different policy offers immediate surrender. No continuation value is assumed.
opening <- 1000
fraction <- 0.35
payment <- 500
surrendered <- opening * fraction
cat("Surrendered, continuing and immediate outgo (£):",
    surrendered, opening - surrendered, surrendered * payment, "\n")
stopifnot(surrendered == 350, surrendered * payment == 175000,
          abs(lower$term - 4175.50) < 0.005,
          abs(filter(cases, certain == 3)$value - 81502.53) < 0.005)
# Geometric-series benchmark for the five-year certain contract.
stopifnot(abs(value_annuity(0.01, 5)$value - 82275.39697905781) < 1e-8)
```

**Transfer feedback:** Three years certain has value £81,502.53, between £80,946.06 and £82,275.40. It adds only the first three years of post-death payments, a subset of the five-year guarantee. If 35% exercise, 350 payments of £500 total £175,000 and 650 policies continue. The future liability on those continuing policies is not specified; the immediate outgo is therefore not the total option cost.

## Financing and managing the promise

An insurer can price a policy so expected discounted premiums meet expected outgo and still lack cash when claims fall due. Pricing and funding answer different questions: the first values expected flows on an assumed basis; the second asks what assets are available when payments occur. A solvent balance sheet can also face a liquidity shortage if its assets cannot be sold quickly at their assumed values.

Use the existing synthetic cohort: 1,000 policies, each with a £100,000 death benefit, 1% annual mortality, 3% interest, and no lapse. Gross annual premium is £1,000.873786 per policy and insurer expense is £20 per in-force policy. Premium and expense occur at year start, death claims at year end. Premium is shown rounded below but calculations retain full precision. Start with £8 million invested in an idealised account earning 3% each year; this is a teaching device, not a realistic asset portfolio or market quotation.

### Sharing the death claim

A quota-share treaty cedes 40% of every premium and pays the insurer 40% of every death claim. The insurer keeps all operating expenses; there is no commission. This is a deliberately simplified treaty. The policyholder's full claim remains the insurer's obligation: recovery is a separate receivable from the reinsurer. For 10 expected deaths in year one, gross claims are £1 million; promised recovery is £400,000 and the retained claim is £600,000. Premium ceded is 40% of £1,000,873.79, or £400,349.51. Expenses remain £20,000.

Coverage mismatch is a separate risk from counterparty failure. For example, suppose a different treaty pays 40% only on eligible claims, and one £100,000 claim is excluded by its terms. On ten actual claims of £100,000 each, the insurer pays £1 million but the treaty promises 40% of £900,000, or £360,000; the insurer retains £640,000. A fully performing reinsurer pays that £360,000: the £40,000 difference from the original treaty's recovery arises from coverage, not default. Actual eligibility depends on the policy and treaty wording; this comparison does not change the original ledger below.

![Year-one expected premium, cession, expense, claim and reinsurance recovery timings.](figures/flows.svg)

| Year-one movement | Expected amount (£) |
|---|---:|
| Opening assets | 8,000,000.00 |
| Gross premium received | 1,000,873.79 |
| Ceded premium paid | -400,349.51 |
| Expenses paid | -20,000.00 |
| Interest at 3% on balance after start flows | 257,415.73 |
| Gross death claims | -1,000,000.00 |
| Reinsurance recovery | 400,000.00 |
| Closing assets | 8,237,940.00 |

Independently, combine the start flows before applying interest: (8,000,000 + 0.6 × 1,000,873.7864 − 20,000) × 1.03 − 1,000,000 + 400,000 = £8,237,940. The ledger in both examples extends this recurrence for ten years. Each year's expected deaths reduce the next year's policies by 1%; actual claims and investment returns will vary. This is a cash ledger, not the insurer's profit or a valuation of its outstanding obligations.

Suppose 20% of the promised year-one recovery fails: the shortfall is 0.2 × £400,000 = £80,000. Claims remain £1 million, actual recovery falls to £320,000 and retained claim cost rises to £680,000. If the shortfall is immediate and no other flows change, year-end assets fall to £8,157,940. The stress illustrates counterparty exposure, not a forecast of default. In practice treaty wording, timing, collateral, other recoveries and the reinsurer's financial condition matter.

### Choosing the ceded share

Gross premium is £1,000,873.79 and gross claims are £1,000,000 in each scenario. The premium split is:

| Ceded share | Ceded premium | Retained premium |
|---|---:|---:|
| 0% | £0 | £1,000,873.79 |
| 40% | £400,349.51 | £600,524.27 |
| 60% | £600,524.27 | £400,349.51 |
| 100% | £1,000,873.79 | £0 |

The expected claim split, before any recovery failure, is:

| Ceded share | Reinsurance recovery | Retained claims |
|---|---:|---:|
| 0% | £0 | £1,000,000 |
| 40% | £400,000 | £600,000 |
| 60% | £600,000 | £400,000 |
| 100% | £1,000,000 | £0 |

Before rounding, gross equals ceded plus retained in each row; displayed pennies can differ by one penny because the components are rounded separately. The zero and full-cession rows check the boundaries. Independently, 40% of £1 million is £400,000 and 60% is £600,000; applying the same proportions to the unrounded premium gives the displayed values. A larger share reduces retained claim exposure but also transfers premium and increases reliance on the reinsurer. It does not erase the policyholder's claim on the insurer. Treaty terms, cost, collateral, counterparty concentration and capital effects all matter to the decision; the proportional example establishes no optimal share.


The tables compare alternative shares on the same first-year expected flows. The 40% row is the treaty used in the ledger above; the other rows are scenarios.

### Risk beyond the expected ledger

The same cohort ledger gives a two-year cash-flow ladder on the 40% quota-share basis. Premium and expense occur at each year start, and claims and recovery at year end. These expected flows are not a reserve or a guarantee of liquidity. Amounts below are pounds, rounded to the nearest pound; the examples use unrounded premium.

| Cohort flow | Year 1 | Year 2 |
|---|---:|---:|
| Policies at year start | 1,000 | 990 |
| Gross premium received at start | 1,000,874 | 990,865 |
| Premium ceded at start | -400,350 | -396,346 |
| Expense at start | -20,000 | -19,800 |
| Net start inflow | 580,524 | 574,719 |
| Gross claims at end | -1,000,000 | -990,000 |
| Reinsurance recovery at end | 400,000 | 396,000 |
| Retained claims at end | -600,000 | -594,000 |
| Start and end flows combined, before interest | -19,476 | -19,281 |

Year two begins with 990 expected policies: 990 × 1% × £100,000 = £990,000 gross claims, of which 40% is recoverable. The year-two net start inflow is 60% of £990,865 less £19,800 expense, or £574,719. In the actual illustrative £8 million ledger, start inflows join opening assets, the balance earns 3%, and then retained claims are paid; it therefore has a different closing balance from simply adding the two rows without interest.

For a concrete maturity comparison, replace the idealised 3% account with a stipulated alternative asset arrangement for this same cohort. Earmark £10,000 cash from the initial £8 million and two assets, also within that £8 million, that pay £20,000 at the end of year one and £10,000 at the end of year two. The remaining assets are excluded from this sleeve; no sale, borrowing, interest or other cash flow is allowed within it. Apply the cohort net start flows and retained claims in the table to this sleeve, with each asset payment and reinsurance recovery available before the end-of-year claim. These are stipulated maturities, not a decomposition of the earlier interest-earning account.

| Liquidity sleeve | Year 1 | Year 2 |
|---|---:|---:|
| Opening cash | £10,000 | £10,524 |
| Net start inflow | £580,524 | £574,719 |
| Asset maturity at year end | £20,000 | £10,000 |
| Retained claims at year end | -£600,000 | -£594,000 |
| Cash after claims | £10,524 | £1,243 |

Using unrounded flows, year one closes at £10,524.27 and year two at £1,243.30. The cushion is positive on this expected path but small relative to claims. A delayed £400,000 year-one reinsurance recovery, for example, would require £389,475.73 of interim cash at that claim date under these stipulated flows. Unlike the £80,000 permanent recovery failure above, this delay assumes eventual full recovery. The insurer would need to consider liquid assets, sale costs, borrowing and recovery timing; actual claims and asset receipts may differ from expectations. This is a timing comparison, not a solvency or capital calculation, and the alternative sleeve does not reproduce the original 3% ledger's asset balance. The separate three-year ladder below illustrates how different maturities can create a funding gap; it is not another projection of this cohort.

A single 3% account hides maturity and market risk. Consider a claim due in ten years funded by assets paying cash in twenty: equal present values today do not ensure cash is available at the claim date. Selling early can realise a loss. A cash-flow ladder compares expected outflows with asset payments in each period; test adverse mortality, rate changes and correlated market or counterparty shocks as well as the expected path. Matching expected cash flows reduces some timing exposure but cannot eliminate uncertainty in when people die or in actual asset proceeds.

To see the timing problem numerically, consider a **separate** three-year example, not another component of the £8 million cohort ledger. At time zero hold £100,000 cash and three bonds: two pay £200,000 at the ends of years one and two, and one pays £1.2 million at the end of year three. They pay no other cash flows. Expected claims are £500,000 at the end of each year. Suppose the bond proceeds and claims occur together; no interest on cash, borrowing, early sale, or other cash flow is assumed.

| Year end | Bond proceeds | Claims | Net flow | Cash after flow (£) |
|---|---:|---:|---:|---:|
| 1 | £200,000 | £500,000 | -£300,000 | -£200,000 |
| 2 | £200,000 | £500,000 | -£300,000 | -£500,000 |
| 3 | £1,200,000 | £500,000 | £700,000 | £200,000 |

The independent running-sum check is £100,000 + £200,000 − £500,000 = −£200,000 after year one, then −£500,000 after year two. A negative figure is a **funding requirement**, not a negative bank balance that can be spent. At least £500,000 of interim financing is needed by year two under these assumptions; the late maturity restores £200,000 surplus at year three before financing costs. The total £1.6 million bond proceeds plus initial cash exceed £1.5 million claims, yet the timing still creates a gap. A sale, borrowing facility or different maturities can fill it; each brings its own costs and risks. This example does not model market values or establish that a sale is available.

Capital is a buffer against adverse outcomes, distinct from expected outgo. If an illustrative stress loss is £1.2 million and resources available to absorb it are £1 million, the gap is £200,000; adding £300,000 resources makes the margin £100,000. These stipulated amounts do not arise from this ledger and are not a regulatory capital calculation. A regulator's solvency requirement uses its own specified scope, valuation and risk rules. Financial reporting also has its own measurement purposes: IFRS 17 describes risk-adjusted fulfilment cash flows and a contractual service margin for groups of contracts. Neither a pricing premium nor this asset balance alone is an IFRS 17 liability or regulatory capital measure.

For professional context, the [SOA ILA 101 syllabus](https://www.soa.org/globalassets/assets/files/edu/2026/ila-101/2026-2027-ila-101-syllabus.pdf) includes asset-liability management and reinsurance, and the [IFoA life insurance curriculum](https://actuaries.org.uk/qualify/curriculum/life-insurance/) includes life insurer risk management. The [IFRS Foundation overview](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/) describes the accounting framework. For prudential context, the [PRA life stress-test report](https://www.bankofengland.co.uk/prudential-regulation/publication/2025/november/list-2025-results-report) and [NAIC risk-based capital overview](https://content.naic.org/insurance-topics/risk-based-capital) describe UK and US approaches respectively; their rules are jurisdiction-specific and this illustration implements neither.

### A timing decision for the annuity

Consider the guaranteed annuity, separately from the term treaty. The year-one payment of £10,000 is certain under its guarantee. An asset that pays £10,000 only at the end of year two cannot alone fund that first payment, even though its nominal proceeds match the year-one obligation. Assume no cash or other year-one funding is available. The insurer must obtain funding, or sell or borrow against the asset if feasible. The funding gap at the payment date is £10,000 before financing costs. This is a timing comparison, not a market valuation; no price, yield, sale proceeds or regulatory capital result is assumed. The actual insurer would also model the other annuity payments, mortality, reinvestment and liquidity under stress.


### Reproduce the ledger

Both examples are standalone and produce the same expected ledger. Each tests the independent year-one balance and recovery shortfall above. Rounding is for display.

Change only `cession` from 0.4 to 0.6. Gross claims stay at £1 million, while promised recovery rises to £600,000 and the 20% shortfall becomes £120,000. Closing assets fall from £8,231,760 before failure to £8,111,760 after it. The sleeve joins the first two ledger years to their maturities and uses those same retained flows. Its cash after claims is now £10,349.51 and £895.53. The separate three-year ladder still needs £500,000 by year two.

**Python:**

```python
import pandas as pd

# Expected cohort flows; all amounts are pounds.
policies = 1000.0
assets = 8_000_000.0
benefit = 100_000
issue_q = 0.01
interest = 0.03
annual_expense, allowance = 20, 10
premium = benefit * issue_q / (1 + interest) + annual_expense + allowance
mortality = issue_q
cession = 0.4
failure_share = 0.2
assert 0 <= cession <= 1 and 0 <= failure_share <= 1
rows = []
for year in range(1, 11):
    gross_premium = policies * premium
    expense = policies * annual_expense
    ceded_premium = cession * gross_premium
    claims = policies * mortality * benefit
    recovery = cession * claims
    opening = assets
    start_balance = opening + gross_premium - expense - ceded_premium
    earned_interest = start_balance * interest
    assets = start_balance + earned_interest - claims + recovery
    rows.append(
        (year, policies, opening, gross_premium, expense,
         ceded_premium, earned_interest, claims, recovery, assets)
    )
    policies *= 1 - mortality

ledger = pd.DataFrame(
    rows,
    columns=[
        "year", "policies", "opening", "premium", "expense",
        "ceded_premium", "interest", "claims", "recovery", "closing",
    ],
)
ledger["net_start"] = ledger.premium - ledger.ceded_premium - ledger.expense
ledger["retained_claims"] = ledger.claims - ledger.recovery
ledger["net_before_interest"] = ledger.net_start - ledger.retained_claims
print(ledger.round(2).to_string(index=False))
first = ledger.set_index("year").loc[1]
shortfall = first.recovery * failure_share
actual_recovery = first.recovery - shortfall
retained_cost = first.claims - actual_recovery
print(f"Year-one actual recovery: {actual_recovery:.2f}; "
      f"retained cost: {retained_cost:.2f}")
print(f"Year-one recovery shortfall: {shortfall:.2f}")
stressed_closing = first.closing - shortfall
print(f"Stressed year-one closing assets: {stressed_closing:.2f}")
# Separate liquidity illustration: assets and claims are due at year end.
ladder = pd.DataFrame({
    "year": [1, 2, 3],
    "asset_cash": [200_000, 200_000, 1_200_000],
    "claim_cash": [500_000, 500_000, 500_000],
})
ladder["net_cash"] = ladder.asset_cash - ladder.claim_cash
ladder["liquidity"] = 100_000 + ladder.net_cash.cumsum()
print(ladder.to_string(index=False))
# Alternative liquidity sleeve for the same cohort, with no interest or sales.
maturities = pd.DataFrame({"year": [1, 2], "asset_maturity": [20000, 10000]})
sleeve = maturities.merge(ledger, on="year", validate="one_to_one")
sleeve = sleeve.sort_values("year")

sleeve["net_flow"] = (
    sleeve["net_start"] + sleeve["asset_maturity"]
    - sleeve["retained_claims"]
)
sleeve["cash_after_claims"] = 10000 + sleeve["net_flow"].cumsum()
sleeve["opening_cash"] = sleeve.cash_after_claims.shift(fill_value=10000)
columns = ["year", "policies", "opening_cash", "asset_maturity",
           "net_start", "retained_claims",
           "net_flow", "cash_after_claims"]
print(sleeve[columns].round(2).to_string(index=False))
cash = sleeve.set_index("year").cash_after_claims

# Separate coverage exclusion, with no counterparty failure.
actual_claims, excluded_claims = 10, 1
eligible = (actual_claims - excluded_claims) * benefit
covered_recovery = cession * eligible
retained = actual_claims * benefit - covered_recovery
coverage_gap = cession * excluded_claims * benefit
print("Eligible, recovered, retained and excluded recovery (£):",
      eligible, covered_recovery, retained, coverage_gap)

# Separate stipulated stress loss and available capital.
stress_loss, resources, extra = 1200000, 1000000, 300000
gap = stress_loss - resources
margin = resources + extra - stress_loss
print("Capital gap and margin after extra resources (£):", gap, margin)
print("Ladder financing required (£):", max(0, -ladder.liquidity.min()))
print("Ladder payments: assets and claims (£):",
      ladder.asset_cash.sum(), ladder.claim_cash.sum())
# Fixed benchmarks for the original treaty, ladder and sleeve.
assert (covered_recovery, retained, coverage_gap) == (360000, 640000, 40000)
assert gap == 200000 and margin == 100000
assert abs(shortfall - 80_000) < 1e-8
assert abs(first.closing - 8_237_940) < 1e-8
assert ladder.set_index("year").loc[2, "liquidity"] == -500_000
assert ladder.set_index("year").loc[3, "liquidity"] == 200_000
assert abs(cash.loc[1] - 10524.27184466) < 1e-6
assert abs(cash.loc[2] - 1243.30097087) < 1e-6
```

**R:**

```r
library(dplyr)

# Expected cohort flows; all amounts are pounds.
policies <- 1000
assets <- 8000000
benefit <- 100000
issue_q <- 0.01
interest <- 0.03
annual_expense <- 20
allowance <- 10
premium <- benefit * issue_q / (1 + interest) + annual_expense + allowance
mortality <- issue_q
cession <- 0.4
failure_share <- 0.2
stopifnot(cession >= 0, cession <= 1, failure_share >= 0, failure_share <= 1)
rows <- vector("list", 10)
for (year in 1:10) {
  gross_premium <- policies * premium
  expense <- policies * annual_expense
  ceded_premium <- cession * gross_premium
  claims <- policies * mortality * benefit
  recovery <- cession * claims
  opening <- assets
  start_balance <- opening + gross_premium - expense - ceded_premium
  earned_interest <- start_balance * interest
  assets <- start_balance + earned_interest - claims + recovery
  rows[[year]] <- tibble(
    year, policies, opening, premium = gross_premium, expense,
    ceded_premium, interest = earned_interest, claims, recovery, closing = assets
  )
  policies <- policies * (1 - mortality)
}
ledger <- bind_rows(rows)
ledger <- ledger |>
  mutate(net_start = premium - ceded_premium - expense,
         retained_claims = claims - recovery,
         net_before_interest = net_start - retained_claims)
print(as.data.frame(ledger), digits = 12)
first <- ledger |> filter(year == 1)
shortfall <- first$recovery * failure_share
actual_recovery <- first$recovery - shortfall
retained_cost <- first$claims - actual_recovery
cat(sprintf("Year-one actual recovery: %.2f; retained cost: %.2f\n",
            actual_recovery, retained_cost))
cat(sprintf("Year-one recovery shortfall: %.2f\n", shortfall))
stressed_closing <- first$closing - shortfall
cat(sprintf("Stressed year-one closing assets: %.2f\n", stressed_closing))
# Separate liquidity illustration: assets and claims are due at year end.
ladder <- tibble(
  year = 1:3,
  asset_cash = c(200000, 200000, 1200000),
  claim_cash = c(500000, 500000, 500000)
) |>
  mutate(
    net_cash = asset_cash - claim_cash,
    liquidity = 100000 + cumsum(net_cash)
  )
print(ladder, n = 3)
# Alternative liquidity sleeve for the same cohort, with no interest or sales.
maturities <- tibble(year = 1:2, asset_maturity = c(20000, 10000))
sleeve <- maturities |>
  inner_join(ledger, by = "year", relationship = "one-to-one") |>
  arrange(year) |>
  mutate(
    net_flow = net_start + asset_maturity - retained_claims,
    cash_after_claims = 10000 + cumsum(net_flow),
    opening_cash = lag(cash_after_claims, default = 10000)
  )
print(sleeve |>
        select(year, policies, opening_cash, asset_maturity,
               net_start, retained_claims,
               net_flow, cash_after_claims) |> as.data.frame(), digits = 10)

# Separate coverage exclusion, with no counterparty failure.
actual_claims <- 10
excluded_claims <- 1
eligible <- (actual_claims - excluded_claims) * benefit
covered_recovery <- cession * eligible
retained <- actual_claims * benefit - covered_recovery
coverage_gap <- cession * excluded_claims * benefit
print(list(eligible = eligible, covered_recovery = covered_recovery,
           retained = retained, coverage_gap = coverage_gap))

# Separate stipulated stress loss and available capital.
stress_loss <- 1200000
resources <- 1000000
extra <- 300000
gap <- stress_loss - resources
margin <- resources + extra - stress_loss
print(list(gap = gap, margin = margin, funding = max(0, -min(ladder$liquidity)),
           assets = sum(ladder$asset_cash), claims = sum(ladder$claim_cash)))
# Fixed benchmarks for the original treaty, ladder and sleeve.
stopifnot(covered_recovery == 360000, retained == 640000, coverage_gap == 40000,
          gap == 200000, margin == 100000)
stopifnot(abs(shortfall - 80000) < 1e-8)
stopifnot(abs(first$closing - 8237940) < 1e-8)
stopifnot((ladder |> filter(year == 2) |> pull(liquidity)) == -500000)
stopifnot((ladder |> filter(year == 3) |> pull(liquidity)) == 200000)
year_one_cash <- sleeve |> filter(year == 1) |> pull(cash_after_claims)
stopifnot(abs(year_one_cash - 10524.27184466) < 1e-6)
year_two_cash <- sleeve |> filter(year == 2) |> pull(cash_after_claims)
stopifnot(abs(year_two_cash - 1243.30097087) < 1e-6)
```


### Reproduce the guarantee and cession comparisons

These standalone examples check the geometric-sum and proportional-cession benchmarks above. They also check the sleeve delay amount; the annuity timing gap is a separately stipulated cash-flow comparison.

Reorder the cession rows and find the 40% treaty by its share. The delay gap stays £389,475.73. If only 10% of promised recovery fails, the permanent loss falls to £40,000. The delay still concerns the full promised receipt.

\PrimerNeedSpace{5\baselineskip}

**Python:**

```python
import pandas as pd

# The same proportional share applies to gross premium and expected claims.
policies = 1000
issue_q = 0.01
benefit = 100000
interest = 0.03
annual_expense = 20
allowance = 10
premium = policies * (
    benefit * issue_q / (1 + interest) + annual_expense + allowance
)
claims = policies * issue_q * benefit
shares = pd.DataFrame({"share": [0.0, 0.4, 0.6, 1.0]})
shares["gross_premium"] = premium
shares["ceded_premium"] = premium * shares["share"]
shares["retained_premium"] = premium * (1 - shares["share"])
shares["gross_claim"] = claims
shares["ceded_claim"] = claims * shares["share"]
shares["retained_claim"] = claims * (1 - shares["share"])
print(shares.round(2).to_string(index=False))

# Compare the life-only and five-year-certain income schedules.
v = 1 / (1 + interest)
rows = []
for q in (issue_q, 0.005):
    p = 1 - q
    plain = sum(10000 * v**t * p**t for t in range(1, 11))
    guaranteed = sum(
        10000 * v**t * (1 if t <= 5 else p**t)
        for t in range(1, 11)
    )
    rows.append((q, plain, guaranteed, guaranteed - plain))

annuity = pd.DataFrame(
    rows, columns=["mortality", "plain", "guaranteed", "uplift"]
)
print(
    annuity.to_string(
        index=False,
        formatters={
            "mortality": "{:.3f}".format,
            "plain": "{:.2f}".format,
            "guaranteed": "{:.2f}".format,
            "uplift": "{:.2f}".format,
        },
    )
)

annuity_by_q = annuity.set_index("mortality")
by_share = shares.set_index("share")
# Compare permanent failure with a payment delay in the liquidity sleeve.
treaty_share = 0.4
treaty = by_share.loc[treaty_share]
recovery = treaty.ceded_claim
failure_share = 0.2
failed = failure_share * recovery
opening_cash = 10000
expenses = policies * annual_expense
asset_maturity = 20000
buffer = (
    opening_cash + treaty.retained_premium - expenses
    + asset_maturity - treaty.retained_claim
)
delay_gap = max(recovery - buffer, 0)
print(f"Failed recovery={failed:.2f}; delay funding gap={delay_gap:.2f}")
# First-year certain income and the stipulated year-two asset maturity.
annuity_cash = pd.DataFrame(
    {"year": [1, 2], "payment": [10000, 10000],
     "asset_receipt": [0, 10000]}
)
annuity_cash["net_cash"] = (
    annuity_cash["asset_receipt"] - annuity_cash["payment"]
)
first_year_gap = -annuity_cash.set_index("year").loc[1, "net_cash"]
print(f"Annuity first-year funding gap={first_year_gap:.2f}")
assert first_year_gap == 10000

assert failed == 80000
assert abs(delay_gap - 389475.728155) < 1e-6
# Check independently derived geometric sums and cession boundaries.
assert abs(annuity_by_q.loc[0.01, "plain"] - 80946.063307958) < 1e-8
assert abs(annuity_by_q.loc[0.01, "uplift"] - 1329.333671100) < 1e-8
assert abs(annuity_by_q.loc[0.005, "plain"] - 83092.375950334) < 1e-8
assert abs(annuity_by_q.loc[0.005, "uplift"] - 669.029214000) < 1e-6
assert by_share.loc[0.0, "ceded_claim"] == 0
assert by_share.loc[0.4, "ceded_claim"] == 400000
assert by_share.loc[1.0, "retained_claim"] == 0
```

**R:**

```r
library(dplyr)

# The same proportional share applies to gross premium and expected claims.
policies <- 1000
issue_q <- 0.01
benefit <- 100000
interest <- 0.03
annual_expense <- 20
allowance <- 10
premium <- policies * (benefit * issue_q / (1 + interest) +
                       annual_expense + allowance)
claims <- policies * issue_q * benefit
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
v <- 1 / (1 + interest)
annuity <- tibble(mortality = c(issue_q, 0.005)) |>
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

# Compare permanent failure with a payment delay in the liquidity sleeve.
treaty_share <- 0.4
treaty <- shares |> filter(share == treaty_share)
recovery <- treaty$ceded_claim
failure_share <- 0.2
failed <- failure_share * recovery
opening_cash <- 10000
expenses <- policies * annual_expense
asset_maturity <- 20000
buffer <- opening_cash + treaty$retained_premium - expenses +
  asset_maturity - treaty$retained_claim
delay_gap <- max(recovery - buffer, 0)
cat(sprintf(
  "Failed recovery=%.2f; delay funding gap=%.2f\n", failed, delay_gap
))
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

stopifnot(failed == 80000)
stopifnot(abs(delay_gap - 389475.728155) < 1e-6)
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
```


## From policy cash flows to business decisions

A sound policy price does not by itself establish that an insurer can pay claims when due, produce distributable profit or meet a capital requirement. These questions use connected projections, but different boundaries. Follow four decisions an insurer might make for a small portfolio. The figures below are synthetic and independent of the earlier cohort unless stated otherwise.

### Funding the promise

Suppose a certain £10,000 payment is due in five years. A zero-coupon asset pays £8,884.87 in one year. At a flat annual effective yield of 3%, each has present value approximately £8,626.09. Equal present values do not mean the cash flows match: the asset matures four years early and its proceeds must be reinvested. If all yields fall to 2%, the payment's value rises to £9,057.31 and the asset's to £8,710.66. The liability's increase exceeds the asset's by approximately £346.65. This compares exact discounted values with a parallel yield change, fixed payments and no credit risk; it is not a forecast of reinvestment returns.

The portfolio manager must consider the dates, currency and certainty of payments, the assets available, liquidity and how these interact under stress. A longer asset may reduce rate sensitivity while introducing credit risk or an inconvenient maturity. A policyholder option can change the liability cash flows precisely when rates change, so a static match can fail. The [IAIS Insurance Core Principles](https://www.iais.org/icp-online-tool/) discuss these interactions and recognise that perfect matching is often unavailable.

### When does profit emerge?

Take a one-year reserve roll-forward, in pounds: opening reserve 100, premium received 20, interest credited 3, claim paid 5, expense paid 4 and closing reserve required 110. The residual is 100 + 20 + 3 − 5 − 4 − 110 = 4. A higher closing reserve of 115 instead gives a loss of 1, even though no cash receipt or payment changed. The chosen reserve basis matters. The 3 is stipulated interest on the funds over the period; no separate timing formula is implied. This residual is an illustrative reserve-basis surplus, not automatically cash distributable to shareholders or reported accounting profit. Future obligations and capital restrictions can prevent distribution.

A separate valuation asks what existing business is worth to shareholders. Suppose available net assets are 100, the present value of future distributable profits from existing contracts is 50, and a separately calculated frictional cost of holding capital is 5. On this deliberately simple basis embedded value is 145. A cohort sold today has present value of future distributable profits 12 and capital friction 2, yielding value of new business 10. The latter is a flow for a defined sales period; opening embedded value is a stock for business already in force. Once the cohort is in force, its value enters a subsequent in-force valuation, subject to experience and basis changes. The example assumes each item is consistently valued and excludes double counting of assets or capital costs. Real disclosures need the valuation date, tax, option costs, treatment of required capital and the particular methodology. The [International Actuarial Association's IFRS 17 note](https://actuaries.org/app/uploads/2025/04/IAA_IAN100_31August2021.pdf) explains why embedded value is not directly the IFRS 17 fair value of liabilities.

### The guarantee changes the average

A maturity fund has two equally likely outcomes, 80 and 120. A guarantee pays the greater of the fund and 100. The two payouts are 100 and 120, averaging 110; the average fund is 100. Applying the guarantee to that average gives only 100, missing the 10 average top-up. The asymmetry matters: the insurer pays the shortfall in the low state but does not recover it from the high state. This is a one-period expected payoff under stipulated probabilities, without discounting. Physical probabilities describe expected real-world outcomes; market-consistent valuation instead calibrates risk-neutral scenarios and discounting to relevant market prices, where available. Hedging, policyholder behaviour and model error still matter. The earlier certain-period annuity guarantee has different mechanics: it continues payments after death rather than topping up a fund.

Try changing the lower fund to 60 while keeping the higher fund at 120. The average fund is now 90, so applying the floor to that average pays 100. Averaging the actual payouts of 100 and 120 still gives 110. Compare the two payoffs directly. Subtracting the average fund instead would give 20, which measures the expected top-up rather than the error from applying the floor too late.

### Selection, transfer and resilience

Consider 100 applicants: 90 have annual mortality 1%, and 10 have 5%. Expected deaths are 90 × 0.01 + 10 × 0.05 = 1.4. At £100,000 per death, expected gross claims are £140,000. Treating everyone as 1% would give £100,000 and miss £40,000 of expected claims. Underwriting helps identify risk and price or manage selection; it is not a promise that individual outcomes follow their averages. Data quality, consent, applicable rules and changing applicant behaviour affect the decision.

A simple 40% quota share of those claims leaves £84,000 expected claims with the insurer and £56,000 expected recovery, before reinsurance premium, expenses, limits and default. The contract still obliges the insurer to its policyholders; a delayed recovery can create a liquidity need even where ultimate recovery is expected. Assess concentration and counterparty strength as well as the reduction in expected retained claims. See [IAIS guidance on reinsurance and risk transfer](https://www.iais.org/icp-online-tool/13524-icp-13reinsurance-and-other-forms-of-risk-transfer/).

Expected claims are not capital. A capital assessment considers adverse deviations, available resources and the relevant framework's valuation, risk aggregation and eligibility rules. Tax changes distributable cash flows and timing; accounting changes the measurement and recognition of reported results. Neither can be inferred from the gross claims or surplus above. The practical task is to specify the legal entity, reporting date, contract terms and applicable rules, then reconcile the different measures rather than forcing them to agree.

A different treaty responds to the size of an individual covered claim. For a separate £80,000 claim, assume a per-risk excess-of-loss treaty attaches above £50,000 and pays at most £40,000 per risk. Its recovery is the smaller of £40,000 and the £30,000 excess, so the insurer retains £50,000. The earlier 40% quota share, applied to this same claim, would recover £32,000 and leave £48,000. These amounts exclude reinsurance premiums and expenses, and assume each treaty covers the claim, pays promptly and has no other restrictions. The quota share transfers a proportion of each covered claim; the excess layer protects above its attachment but stops at its limit. Comparing only this claim does not establish which treaty is cheaper or more effective for the portfolio. The insurer remains responsible for its policy obligations.

Change only the quota share from 40% to 60% in the examples below. The insurer retains £56,000 of the £140,000 portfolio claims. On the separate £80,000 claim the quota recovery becomes £48,000, leaving £32,000. The excess layer still pays £30,000. Read both comparisons before the checks against the original share.

### Explaining the change in surplus

Suppose a separate portfolio's expected pre-tax surplus for a year is £25,000 on a specified opening basis. An end-of-year analysis attributes deviations from that expectation to £10,000 favourable investment experience, £4,000 adverse expenses and £2,000 adverse claims, giving £25,000 + £10,000 − £4,000 − £2,000 = £29,000 actual surplus. Each component is stipulated on the same basis and at the same valuation date, with interactions and other deviations assumed zero. The bridge helps management ask why experience differed from plan; it is not the earlier per-policy reserve roll-forward, a cash distribution, or a prescribed accounting attribution. In practice the chosen ordering and allocation of interacting effects can change the attribution even when the total movement is unchanged.

### A capital and liquidity decision

Consider a separate one-year loss distribution, in thousands of pounds: loss 0 with probability 80%, 100 with probability 15%, and 400 with probability 5%. The expected loss is 0 × 0.80 + 100 × 0.15 + 400 × 0.05 = 35. Using the smallest loss whose cumulative probability reaches 95%, the 95th percentile is 100; the excess over the expected loss is 65. Suppose £35,000 is already funded for expected loss and £80,000 of additional resources are available: the illustrative margin over unexpected loss is £15,000. In the 5% extreme outcome, total funding of £115,000 falls £285,000 short of the £400,000 loss. The percentile does not measure the severity beyond it.

Suppose only £20,000 of the additional resources is liquid when claims fall due and the £35,000 expected-loss funding is liquid. At the £100,000 outcome, £55,000 is immediately available and £45,000 must be raised or payments financed; the other £60,000 may eventually be realised, subject to sale terms. Solvency resources and cash available on a date answer different questions. This simplified percentile is a management illustration, not a prescribed capital requirement: actual requirements specify their own valuation, time horizon, confidence level, aggregation, eligible resources and other rules. The probabilities are assumptions, not estimated experience.

### Tax and reporting change the bridge

Suppose an insurer has £100 of pre-tax shareholder cash at year end and pays £20 insurer cash tax on it at the same time, leaving £80 available for shareholders. Any further tax payable by shareholders is excluded. At a 5% annual discount rate its present value is £80 / 1.05 = £76.19; discounting the £100 and forgetting tax would give £95.24. If tax is paid later, its timing also matters. The 20% is a hypothetical effective cash tax assumption; actual tax depends on the entity, taxable base, reliefs and jurisdiction. The cash is assumed available for distribution after tax and after all required capital, unlike the reserve-basis surplus above.

Reporting and solvency measures have distinct purposes. For annual periods beginning on or after 1 January 2023, [IFRS 17](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/) measures insurance contracts using current fulfilment cash flows and recognises profit as services are provided, subject to its requirements. A UK insurer applying that standard must also consider its prudential reporting basis. In the US, financial statements using US GAAP and state statutory accounting can differ; the [NAIC's 2026 statutory accounting overview](https://content.naic.org/insurance-topics/statutory-accounting-principles) describes statutory reporting's solvency focus and state variation. A reconciliation starts with the same underlying contract data but maps cash flows, assumptions and recognition to each applicable basis; neither accounting profit nor the simple capital margin above determines tax or distributable cash by itself.

### Transfer: test the decisions

1. If the higher-risk group instead has 10% mortality, calculate expected deaths, gross claims and the 60% retained under the same treaty. Does the cession remove selection risk?
2. If the guarantee states become 60 and 140, each with probability one half, calculate the average fund and payout. What changed?
3. If the closing reserve rises from 110 to 115, calculate the change in surplus. Does the result prove immediate insolvency?
4. If additional resources fall to £60,000, what is the margin over the 95th-percentile unexpected loss? What happens to the extreme loss?
5. If insurer cash tax rises to £30, what post-tax cash remains and what is its present value at 5%?
6. If a covered claim is £120,000 under the same per-risk excess-of-loss treaty, what are the recovery and retained claim?

\PrimerNeedSpace{5\baselineskip}

**Feedback.**

1. Expected deaths are 0.9 + 1.0 = 1.9; gross expected claims are £190,000 and 60% retained is £114,000. This assumes unchanged membership and treaty terms. A 40% cession does not remove selection risk.
2. The average fund remains 100 but average payout rises to 120. The increase from 110 illustrates exposure to dispersion, assuming the same floor and probabilities.
3. Surplus changes from 4 to −1. The loss is a basis-dependent period result, not proof of immediate insolvency.

4. If the resources above fall to £60,000, the illustrative percentile margin is −£5,000, while the extreme £400,000 outcome is unchanged. The shortfall is relative to the chosen 95th-percentile measure, not a regulatory verdict.
5. If the hypothetical year-end cash tax is £30 instead of £20, post-tax cash is £70 and its value at 5% is £66.67. The result assumes unchanged pre-tax cash and no change to capital or timing.
6. The loss exceeds the £50,000 attachment by £70,000, but the £40,000 per-risk limit caps recovery at £40,000. The insurer retains £80,000 before premiums and expenses.

### Reproduce the calculations

Both implementations use the same fixed assumptions and check independent hand results. The chart compares the two present values; the table supplies the same values in text.

The loss rows are ordered by amount before accumulating probabilities. Compare the £100,000 percentile with cash available on the claim date, then compare the £400,000 outcome with all resources. The two gaps answer different questions.

![Bar chart comparing asset and liability present values at 3% and 2% yields. Both are about £8,626 at 3%; at 2% the asset is £8,711 and the liability £9,057.](figures/alm-repricing.svg)

| Yield | Asset present value | Liability present value |
|---|---:|---:|
| 3% | £8,626.09 | £8,626.09 |
| 2% | £8,710.66 | £9,057.31 |

\PrimerNeedSpace{6\baselineskip}

**Python:**

```python
import pandas as pd

# Reprice fixed cash flows on the same flat annual-effective yield curve.
flows = pd.DataFrame({
    'kind': ['asset', 'liability'],
    'year': [1, 5],
    'payment': [8884.87, 10000.],
}).set_index('kind')
for rate in (0.03, 0.02):
    flows[f'pv_{rate:.2f}'] = flows["payment"] / (1 + rate) ** flows["year"]
print('Cash-flow repricing (£):\n', flows.round(2).to_string())
assert abs(flows.loc['liability', 'pv_0.03'] - 8626.09) < .02
asset_change = (
    flows.loc['asset', 'pv_0.02'] - flows.loc['asset', 'pv_0.03']
)
liability_change = (
    flows.loc['liability', 'pv_0.02']
    - flows.loc['liability', 'pv_0.03']
)
print("Asset increase, liability increase, funding gap (£):",
      asset_change, liability_change, liability_change - asset_change)
assert abs(liability_change - asset_change - 346.65) < .01

# Average the guarantee payoff across scenarios, not the underlying fund first.
floor = 100
scenarios = pd.DataFrame({'fund': [80., 120.], 'probability': [.5, .5]})
scenarios['payout'] = scenarios["fund"].clip(lower=floor)
expected_fund = (scenarios["fund"] * scenarios["probability"]).sum()
expected_payout = (scenarios["payout"] * scenarios["probability"]).sum()
payoff_at_average = max(expected_fund, floor)
missed_top_up = expected_payout - payoff_at_average
expected_top_up = expected_payout - expected_fund
print("Expected top-up (£):", expected_top_up)
print("Payoff at average fund and missed top-up (£):",
      payoff_at_average, missed_top_up)
print('Expected fund and guaranteed payout:', expected_fund, expected_payout)
wider = scenarios.copy()
wider["fund"] = [60, 140]
wider["payout"] = wider.fund.clip(lower=floor)
wider_average = sum(wider.fund * wider.probability)
wider_payout = sum(wider.payout * wider.probability)
print("Wider fund and payout averages:", wider_average, wider_payout)
# Expected deaths by underwriting class; no simulation is needed.
classes = pd.DataFrame({'applicants': [90, 10], 'mortality': [.01, .05]})
expected_deaths = (classes["applicants"] * classes["mortality"]).sum()
gross_claims = expected_deaths * 100000
cession = 0.4
retained_claims = gross_claims * (1 - cession)
expected_recovery = gross_claims * cession
uniform_claims = classes.applicants.sum() * 0.01 * 100000
revised = classes.copy()
revised.loc[revised.mortality == 0.05, "mortality"] = 0.10
revised_deaths = sum(revised.applicants * revised.mortality)
revised_claims = revised_deaths * 100000
revised_retained = revised_claims * (1 - cession)
print("Recovery, uniform claims and understatement (£):",
      expected_recovery, uniform_claims, gross_claims - uniform_claims)
print("Revised deaths, gross and retained claims:",
      revised_deaths, revised_claims, revised_retained)
print('Expected deaths, gross claims, retained claims:',
      expected_deaths, gross_claims, retained_claims)
# A simple reserve movement; all amounts are consistently in pounds.
opening_reserve = 100
premium = 20
interest = 3
claims = 5
expense = 4
closing_reserve = 110
surplus = opening_reserve + premium + interest - claims - expense - closing_reserve
higher_reserve = 115
revised_surplus = surplus - (higher_reserve - closing_reserve)
print("Residual with changed closing reserve:", revised_surplus)
embedded_value = 100 + 50 - 5
new_business_value = 12 - 2
print('Surplus, embedded value, new-business value:',
      surplus, embedded_value, new_business_value)
# A discrete loss distribution: use the first cumulative probability at 95%.
losses = pd.DataFrame({
    'loss': [0, 100, 400],
    'weight_percent': [80, 15, 5],
})
losses = losses.sort_values("loss")
losses["cumulative"] = losses.weight_percent.cumsum()
expected_loss = (losses['loss'] * losses['weight_percent']).sum() / 100
percentile = losses.loc[losses.cumulative >= 95, "loss"].min()
print("Losses and cumulative weights (%):")
print(losses.to_string(index=False))
unexpected_loss = percentile - expected_loss
resources = 80
print('Expected loss, 95th percentile, unexpected loss, margin:',
      expected_loss, percentile, unexpected_loss, resources - unexpected_loss)
# Resources and losses here are in £000. Only part of the resources is liquid.
liquid_resources = 20
available = expected_loss + resources
extreme_gap = losses.loss.max() - available
liquid = expected_loss + liquid_resources
liquidity_gap = percentile - liquid
lower_resources = 60
print("Total resources, extreme gap, liquid funds and liquidity gap:",
      available, extreme_gap, liquid, liquidity_gap)
print("Other resources and margin with lower resources:",
      resources - liquid_resources, lower_resources - unexpected_loss)
assert abs(expected_loss - 35) < 1e-9
assert percentile == 100 and abs(unexpected_loss - 65) < 1e-9
assert abs(resources - unexpected_loss - 15) < 1e-9

# Tax is hypothetical cash tax, not a rule for a particular jurisdiction.
pretax_cash = 100
cash_tax = 20
post_tax_cash = pretax_cash - cash_tax
print('Pre-tax cash, tax and post-tax cash:',
      pretax_cash, cash_tax, post_tax_cash)
assert post_tax_cash == 80

# Discount cash available after the insurer's tax payment.
discounted_post_tax = post_tax_cash / 1.05
discounted_higher_tax = (pretax_cash - 30) / 1.05
print("Higher-tax cash and value with tax omitted (£):",
      pretax_cash - 30, pretax_cash / 1.05)
print('Discounted post-tax cash:', discounted_post_tax,
      discounted_higher_tax)
assert abs(discounted_post_tax - 76.19047619) < 1e-8
assert abs(discounted_higher_tax - 66.66666667) < 1e-8

# Compare treaty recoveries on one covered claim, before reinsurance cost.
claim = 80_000
attachment = 50_000
per_risk_limit = 40_000
excess_recovery = min(max(claim - attachment, 0), per_risk_limit)
excess_retained = claim - excess_recovery
quota_recovery = claim * cession
quota_retained = claim - quota_recovery
print('Excess recovery and retained:', excess_recovery, excess_retained)
print('Quota recovery and retained:', quota_recovery, quota_retained)
larger_claim = 120000
larger_excess = larger_claim - attachment
larger_recovery = min(max(larger_excess, 0), per_risk_limit)
larger_retained = larger_claim - larger_recovery
print("Larger claim: excess, recovery and retained (£):",
      larger_excess, larger_recovery, larger_retained)

# Add stipulated, pre-tax deviations to the expected surplus.
expected_surplus = 25_000
investment_deviation = 10_000
expense_deviation = -4_000
claims_deviation = -2_000
actual_surplus = (expected_surplus + investment_deviation
                  + expense_deviation + claims_deviation)
print('Attributed actual surplus:', actual_surplus)
assert actual_surplus == 29_000

assert (excess_recovery, excess_retained) == (30_000, 50_000)
assert (quota_recovery, quota_retained) == (32_000, 48_000)
assert abs(expected_deaths - 1.4) < 1e-12
assert abs(retained_claims - 84000) < 1e-8
assert missed_top_up == 10
assert (surplus, embedded_value, new_business_value) == (4, 145, 10)
assert wider_average == 100 and wider_payout == 120
assert abs(revised_deaths - 1.9) < 1e-10 and revised_retained == 114000
assert (extreme_gap, liquidity_gap) == (285, 45)
assert lower_resources - unexpected_loss == -5
assert (larger_recovery, larger_retained) == (40000, 80000)
```

**R:**

```r
library(dplyr)
library(tibble)

# Reprice fixed cash flows on the same flat annual-effective yield curve.
flows <- tibble(
  kind = c("asset", "liability"),
  year = c(1, 5),
  payment = c(8884.87, 10000)
) |>
  mutate(
    pv_03 = payment / 1.03^year,
    pv_02 = payment / 1.02^year
  )
print(flows)
liability_value <- flows |>
  filter(kind == "liability") |>
  pull(pv_03)
stopifnot(abs(liability_value - 8626.09) < .02)
asset_change <- flows |>
  filter(kind == "asset") |>
  summarise(change = pv_02 - pv_03) |>
  pull(change)
liability_change <- flows |>
  filter(kind == "liability") |>
  summarise(change = pv_02 - pv_03) |>
  pull(change)
print(list(asset_change = asset_change, liability_change = liability_change,
           gap = liability_change - asset_change))
stopifnot(abs(liability_change - asset_change - 346.65) < .01)

# Average the guarantee payoff across scenarios, not the underlying fund first.
floor <- 100
scenarios <- tibble(fund = c(80, 120), probability = c(.5, .5)) |>
  mutate(payout = pmax(fund, floor))
scenario_summary <- scenarios |>
  summarise(
    expected_fund = sum(fund * probability),
    expected_payout = sum(payout * probability)
  )
expected_fund <- scenario_summary$expected_fund
expected_payout <- scenario_summary$expected_payout
payoff_at_average <- max(expected_fund, floor)
missed_top_up <- expected_payout - payoff_at_average
expected_top_up <- expected_payout - expected_fund
cat("Expected top-up (£):", expected_top_up, "\n")
cat("Payoff at average fund and missed top-up (£):",
    payoff_at_average, missed_top_up, "\n")
print(c(expected_fund = expected_fund, expected_payout = expected_payout))
wider <- scenarios |> mutate(fund = c(60, 140), payout = pmax(fund, floor))
wider_average <- sum(wider$fund * wider$probability)
wider_payout <- sum(wider$payout * wider$probability)
print(list(wider_average = wider_average, wider_payout = wider_payout))
# Expected deaths by underwriting class; no simulation is needed.
classes <- tibble(applicants = c(90, 10), mortality = c(.01, .05))
expected_deaths <- classes |>
  summarise(total = sum(applicants * mortality)) |>
  pull(total)
gross_claims <- expected_deaths * 100000
cession <- 0.4
retained_claims <- gross_claims * (1 - cession)
expected_recovery <- gross_claims * cession
uniform_claims <- sum(classes$applicants) * 0.01 * 100000
revised <- classes |>
  mutate(mortality = if_else(mortality == 0.05, 0.10, mortality))
revised_deaths <- sum(revised$applicants * revised$mortality)
revised_claims <- revised_deaths * 100000
revised_retained <- revised_claims * (1 - cession)
print(list(expected_recovery = expected_recovery, uniform_claims = uniform_claims,
           understatement = gross_claims - uniform_claims,
           revised_deaths = revised_deaths,
           revised_claims = revised_claims, revised_retained = revised_retained))
print(c(expected_deaths = expected_deaths,
        gross_claims = gross_claims, retained_claims = retained_claims))
# A simple reserve movement; all amounts are consistently in pounds.
opening_reserve <- 100
premium <- 20
interest <- 3
claims <- 5
expense <- 4
closing_reserve <- 110
surplus <- opening_reserve + premium + interest - claims - expense - closing_reserve
higher_reserve <- 115
revised_surplus <- surplus - (higher_reserve - closing_reserve)
cat("Residual with changed closing reserve:", revised_surplus, "\n")
embedded_value <- 100 + 50 - 5
new_business_value <- 12 - 2
print(c(surplus = surplus, embedded_value = embedded_value,
        new_business_value = new_business_value))
# A discrete loss distribution: use the first cumulative probability at 95%.
losses <- tibble(loss = c(0, 100, 400),
                 weight_percent = c(80, 15, 5)) |>
  arrange(loss) |>
  mutate(cumulative = cumsum(weight_percent))
print(losses)
expected_loss <- sum(losses$loss * losses$weight_percent) / 100
percentile <- losses |>
  filter(cumulative >= 95) |>
  summarise(value = min(loss)) |>
  pull(value)
unexpected_loss <- percentile - expected_loss
resources <- 80
print(c(expected_loss = expected_loss, percentile = percentile,
        unexpected_loss = unexpected_loss,
        margin = resources - unexpected_loss))
# Resources and losses here are in £000. Only part of the resources is liquid.
liquid_resources <- 20
available <- expected_loss + resources
extreme_gap <- max(losses$loss) - available
liquid <- expected_loss + liquid_resources
liquidity_gap <- percentile - liquid
lower_resources <- 60
print(list(available = available, extreme_gap = extreme_gap, liquid = liquid,
           liquidity_gap = liquidity_gap, other = resources - liquid_resources,
           lower_margin = lower_resources - unexpected_loss))
stopifnot(abs(expected_loss - 35) < 1e-9, percentile == 100,
          abs(unexpected_loss - 65) < 1e-9,
          abs(resources - unexpected_loss - 15) < 1e-9)

# Tax is hypothetical cash tax, not a rule for a particular jurisdiction.
pretax_cash <- 100
cash_tax <- 20
post_tax_cash <- pretax_cash - cash_tax
print(c(pretax_cash = pretax_cash, cash_tax = cash_tax,
        post_tax_cash = post_tax_cash))
stopifnot(post_tax_cash == 80)

# Discount cash available after the insurer's tax payment.
discounted_post_tax <- post_tax_cash / 1.05
discounted_higher_tax <- (pretax_cash - 30) / 1.05
print(list(higher_tax_cash = pretax_cash - 30,
           omitted_tax_value = pretax_cash / 1.05))
print(c(discounted_post_tax = discounted_post_tax,
        discounted_higher_tax = discounted_higher_tax))
stopifnot(abs(discounted_post_tax - 76.19047619) < 1e-8,
          abs(discounted_higher_tax - 66.66666667) < 1e-8)

# Compare treaty recoveries on one covered claim, before reinsurance cost.
claim <- 80000
attachment <- 50000
per_risk_limit <- 40000
excess_recovery <- min(max(claim - attachment, 0), per_risk_limit)
excess_retained <- claim - excess_recovery
quota_recovery <- claim * cession
quota_retained <- claim - quota_recovery
print(c(excess_recovery = excess_recovery, excess_retained = excess_retained,
        quota_recovery = quota_recovery, quota_retained = quota_retained))
larger_claim <- 120000
larger_excess <- larger_claim - attachment
larger_recovery <- min(max(larger_excess, 0), per_risk_limit)
larger_retained <- larger_claim - larger_recovery
print(list(larger_excess = larger_excess, larger_recovery = larger_recovery,
           larger_retained = larger_retained))

# Add stipulated, pre-tax deviations to the expected surplus.
expected_surplus <- 25000
investment_deviation <- 10000
expense_deviation <- -4000
claims_deviation <- -2000
actual_surplus <- expected_surplus + investment_deviation +
  expense_deviation + claims_deviation
print(c(actual_surplus = actual_surplus))
stopifnot(actual_surplus == 29000)

stopifnot(excess_recovery == 30000, excess_retained == 50000,
          quota_recovery == 32000, quota_retained == 48000)
stopifnot(
  abs(expected_deaths - 1.4) < 1e-12,
  abs(retained_claims - 84000) < 1e-8
)
stopifnot(missed_top_up == 10)
stopifnot(surplus == 4, embedded_value == 145, new_business_value == 10)
stopifnot(wider_average == 100, wider_payout == 120,
          abs(revised_deaths - 1.9) < 1e-10, revised_retained == 114000,
          extreme_gap == 285, liquidity_gap == 45,
          lower_resources - unexpected_loss == -5,
          larger_recovery == 40000, larger_retained == 80000)
```

### Financing the same two-year portfolio

[From acquisition strain to a pricing decision](#from-acquisition-strain-to-a-pricing-decision) introduces this portfolio and its shareholder cash flows.

Continue the 1,000-policy portfolio in the pricing decision. Amounts are £000. Expected year-end premiums are 120 in each year, claims 40 then 60, and maintenance 20 each year. Closing reserves are 50 then zero; required capital is 70 then zero. These balances are stipulated management measures, not calculated regulatory or accounting values. At issue shareholders separately pay the 150 acquisition cost and contribute 100 capital. To connect that shareholder schedule to a balance sheet, assume the 100 becomes 80 cash and a zero-interest bond paying 20 at the end of year two. The bond is recorded at a stipulated book amount of 20; its acquisition and any difference between book and market value are outside the earlier profit model. No other assets, investment earnings, tax or cash flows are assumed. In reality the allocation and ownership of backing assets, eligibility of capital and distributions need reconciliation.

On the original un-reinsured base, year-one assets before distribution are 100 + 120 − 40 − 20 = 160. Pay the stipulated 40 to shareholders, leaving 120: 50 backing the reserve and 70 backing capital. Year two begins with these assets; the bond matures, and 120 + 120 − 60 − 20 = 160 is available after expiry. This reproduces the earlier 40 and 160 shareholder flows, provided the assumed distributions are permitted. It is not a full regulatory balance sheet.

The 20 bond pays only in year two; at a 3% annual rate it is worth 18.85 at issue, and at 2% it is worth 19.22. Gross claims have present values 95.39 and 96.89 respectively. Including the same premiums and maintenance, the present value of net policy outgo is −95.96 at 3% and −97.27 at 2%: future premiums exceed these outflows. These discounted values are a separate fixed-flow illustration; do not substitute them for the stipulated reserve of 50. Neither the 10% shareholder discount rate used earlier nor the zero coupon payment establishes the current market price of the bond; the rates here are hypothetical valuation bases. Changes in rates, policyholder behaviour and actual cash flows can change the result.

Now consider a separate treaty scenario. A 40% quota share covers both years; annual premiums of 18 and 26 are paid at year end. Expected recoveries are 16 and 24, so each premium includes an illustrative 2 loading. There is no commission; all claims remain the insurer's obligation. This scenario changes the earlier profit schedule and is not included in its shareholder NPV. A quotation and decision would also require treaty wording, counterparty and capital treatment.

Suppose year-one claims rise from 40 to 80, while the 32 recovery is delayed to year two. Premium, maintenance and the first treaty premium are still paid at year end. With no shareholder distribution, cash after year-one flows is 80 + 120 − 80 − 20 − 18 = 82; the bond remains at book amount 20. The delayed recovery is also a receivable: if the treaty covers the claim and recovery is recognised in full, nominal assets total 82 + 20 + 32 = 134. Its recognition and value depend on the applicable basis, credit risk and expected payment date. For comparison only, discounting the bond and recovery due in one year at 3% gives 82 + 20/1.03 + 32/1.03 = 132.49, assuming full payment and no credit adjustment. That is not the book total.

For this management test, assume a target of 120 of eligible backing, equal to the stipulated reserve plus capital, that counts cash and the bond at its book amount but excludes the delayed receivable. Eligible backing is therefore 102 and the target shortfall is 18; an injection of 18 restores it, leaving cash 100 and bond 20 plus the separate receivable. This is a deliberately specified eligibility policy, not a claim that the receivable has no value or that the bond is liquid. Claims have already been paid and cash is positive; the injection meets this backing target, not an immediate payment shortfall. The unchanged target, book amount and eligibility need independent review under stress and are not a regulatory capital assessment. Without the treaty, cancelling the 40 distribution leaves 120 assets in the same claim stress, but retains all claims; treaty cost and delay affect liquidity even when ultimate recovery is valuable.

![Before injection, eligible cash and bond total 102 against a 120 target, while the 32 receivable raises nominal assets to 134; amounts are £000.](figures/integrated-risk.svg)

In year two, the bond matures and the insurer receives 32 delayed recovery plus 24 on the second year's claim. Starting cash and bond of 120, together with a separate receivable of 32, produce 120 + 120 − 60 − 20 − 26 + 24 + 32 = 190 of cash. Collecting the 32 converts that receivable to cash; it is not new income. With both stipulated closing balances zero, 190 remains before any further costs, taxes, financing charges or restrictions. The 18 injected at year one is additional shareholder funding; do not describe the 190 as profit without accounting for it and the original contributions. No year-one shareholder distribution is assumed in this stress. If the recovery fails instead of arriving late, year-two assets fall by 32 to 158. A committee could suspend distribution, obtain the 18 funding and check recovery timing and collateral, then reassess the treaty's premium and the target capital under the wider loss distribution. One scenario cannot establish an optimal treaty or adequate capital.

The [International Actuarial Association’s asset–liability management chapter](https://actuaries.org/app/uploads/2025/08/IAARiskBook_AssetLiabilityMgmt_2025_07.pdf) discusses how cash-flow timing, investment risk and the insurance obligations interact. The assumptions above are a deliberately small teaching case.

**Try a different treaty price.** Raise just the first treaty premium from 18 to 23. With the same claim stress, should year-two cash fall by five?

Year-one cash falls to 77, eligible backing to 97, and nominal assets to 129. Restoring backing to 120 now requires 23. The additional injection absorbs the five, so year-two cash remains 190 if recovery arrives. Shareholders have provided five more. Comparing the year-two balances alone would miss the higher cost. If eligible backing already exceeds the target, the injection is zero and this stress scenario retains the surplus. If cash would run out before claims are paid, arrange interim funding first. A later injection cannot settle an earlier payment.

The examples derive the backing target from the two stipulated closing balances. They distinguish that target from a prescribed capital measure and do not estimate the probability of the stress.

Change the first treaty premium alone. The extra payment reduces cash before funding, but the injection rises by the same amount. Compare the eligible backing, nominal assets and year-two cash separately. Amounts here are in £000.

\PrimerNeedSpace{8\baselineskip}

**Python:**

```python
import pandas as pd

# £000, with policy and treaty flows at year end.
opening_cash = 80
bond_book = 20
ceded_share = 0.4
stressed_claims = 80
years = pd.DataFrame({
    "year": [1, 2],
    "premium": [120.0, 120.0],
    "claims": [40.0, 60.0],
    "maintenance": [20.0, 20.0],
    "reserve_close": [50.0, 0.0],
    "capital_close": [70.0, 0.0],
    "treaty_premium": [18.0, 26.0],
}).set_index("year").sort_index()
years["policy_net"] = years.premium - years.claims - years.maintenance
years["target"] = years.reserve_close + years.capital_close
years["expected_recovery"] = ceded_share * years.claims
years["treaty_loading"] = years.treaty_premium - years.expected_recovery
print(years.to_string())

# The unreinsured base releases assets above target each year.
first = years.loc[1]
second = years.loc[2]
base = years[["policy_net", "target"]].copy()
base["opening"] = base.target.shift(fill_value=opening_cash + bond_book)
base["before_release"] = base.opening + base.policy_net
base["release"] = base.before_release - base.target
print("Unreinsured base (£000):")
print(base.to_string())

# Value the fixed cash flows separately from the book balances.
for rate in (0.03, 0.02):
    discount = (1 + rate) ** -years.index
    bond = bond_book / (1 + rate) ** 2
    claims = sum(years.claims * discount)
    net_outgo = -sum(years.policy_net * discount)
    print(f"Rate {rate:.0%}: bond {bond:.2f}, claims {claims:.2f}, "
          f"net outgo {net_outgo:.2f}")

# Suspend distributions. The delayed recovery cannot pay year-one claims.
year_one_cash = (
    opening_cash + first.premium - stressed_claims
    - first.maintenance - first.treaty_premium
)
receivable = stressed_claims * ceded_share
print("Delayed recovery (£000):", receivable)
eligible_backing = year_one_cash + bond_book
nominal_assets = eligible_backing + receivable
market_assets = year_one_cash + (bond_book + receivable) / 1.03

# Only a deficit triggers funding. A surplus stays in the business.
injection = max(first.target - eligible_backing, 0)
print("Year-one cash before injection:", year_one_cash)
print("Eligible backing and target:", eligible_backing, first.target)
print("Nominal assets including receivable:", nominal_assets)
print("Illustrative discounted assets:", round(market_assets, 2))
print("Injection for management target:", injection)

# The bond matures at book amount. Count the delayed receipt exactly once.
cash_after_injection = year_one_cash + injection
print("Year-one cash after injection:", cash_after_injection)
without_receipt = (
    cash_after_injection + bond_book + second.policy_net
    - second.treaty_premium + second.expected_recovery
)
year_two_cash = without_receipt + receivable
print("Year-two cash with recovery:", year_two_cash)
print("Year-two cash on default:", without_receipt)
print("Year-one backing without treaty or distribution (£000):",
      opening_cash + bond_book + first.premium
      - stressed_claims - first.maintenance)
assert eligible_backing + injection >= first.target
```

**R:**

```r
library(dplyr)

# £000, with policy and treaty flows at year end.
opening_cash <- 80
bond_book <- 20
ceded_share <- 0.4
stressed_claims <- 80
years <- tibble(
  year = 1:2,
  premium = c(120, 120),
  claims = c(40, 60),
  maintenance = c(20, 20),
  reserve_close = c(50, 0),
  capital_close = c(70, 0),
  treaty_premium = c(18, 26)
) |>
  mutate(
    policy_net = premium - claims - maintenance,
    target = reserve_close + capital_close,
    expected_recovery = ceded_share * claims,
    treaty_loading = treaty_premium - expected_recovery
  )
print(years, width = Inf)

# The unreinsured base releases assets above target each year.
base <- years |>
  arrange(year) |>
  mutate(
    opening = lag(target, default = opening_cash + bond_book),
    before_release = opening + policy_net,
    release = before_release - target
  ) |>
  select(year, opening, policy_net, before_release, target, release)
print(base)

# Value the fixed cash flows separately from the book balances.
valuation <- tibble(rate = c(0.03, 0.02)) |>
  rowwise() |>
  mutate(
    bond = bond_book / (1 + rate)^2,
    claims = sum(years$claims / (1 + rate)^years$year),
    net_outgo = -sum(years$policy_net / (1 + rate)^years$year)
  ) |>
  ungroup()
print(valuation)

# Suspend distributions. The delayed recovery cannot pay year-one claims.
first_year <- years |> filter(year == 1)
second_year <- years |> filter(year == 2)
year_one_cash <- opening_cash + first_year$premium - stressed_claims -
  first_year$maintenance - first_year$treaty_premium
receivable <- stressed_claims * ceded_share
cat("Delayed recovery (£000):", receivable, "\n")
eligible_backing <- year_one_cash + bond_book
nominal_assets <- eligible_backing + receivable
market_assets <- year_one_cash + (bond_book + receivable) / 1.03

# Only a deficit triggers funding. A surplus stays in the business.
injection <- max(first_year$target - eligible_backing, 0)
cat("Year-one cash before injection:", year_one_cash, "\n")
cat("Eligible backing and target:", eligible_backing, first_year$target, "\n")
cat("Nominal assets including receivable:", nominal_assets, "\n")
cat("Illustrative discounted assets:", round(market_assets, 2), "\n")
cat("Injection for management target:", injection, "\n")

# The bond matures at book amount. Count the delayed receipt exactly once.
cash_after_injection <- year_one_cash + injection
cat("Year-one cash after injection:", cash_after_injection, "\n")
without_receipt <- cash_after_injection + bond_book + second_year$policy_net -
  second_year$treaty_premium + second_year$expected_recovery
year_two_cash <- without_receipt + receivable
cat("Year-two cash with recovery:", year_two_cash, "\n")
cat("Year-two cash on default:", without_receipt, "\n")
cat("Year-one backing without treaty or distribution (£000):",
    opening_cash + bond_book + first_year$premium -
      stressed_claims - first_year$maintenance, "\n")
stopifnot(eligible_backing + injection >= first_year$target)
```

## Reporting the same promise for different purposes

The synthetic ten-year policy promises £100,000 on death, receives annual premiums while in force, and incurs expenses. Its pricing model values those cash flows using stipulated mortality and interest assumptions. A financial statement and a prudential assessment also draw on information about the promise, but answer different questions and apply different bases. The case does not contain enough information to calculate either an IFRS 17 liability or regulatory capital.

![The case cash flows feed three distinct questions: pricing, financial reporting and prudential assessment.](figures/perspectives.svg)

| Perspective | Decision or question | What the case contributes | What is missing |
|---|---|---|---|
| Pricing | What terms are viable on the chosen pricing basis? | Expected claims, premium timing, expenses and the stated profit allowance | Market, distribution, capital, tax and commercial inputs |
| IFRS 17 financial reporting | How are groups of insurance contracts measured and results reported over service? | A starting projection of future premiums, benefits and relevant expenses | Grouping, contract boundaries, current assumptions, discounting, risk adjustment, service pattern and other required judgements |
| Prudential | How resilient is the insurer and what does the applicable regulator require? | Mortality exposure and a reinsurance counterparty scenario | Eligible resources, prescribed valuation, risk measures and jurisdiction-specific rules |

### Mapping the cash flows to IFRS 17

The [IFRS Foundation's overview](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/) states that IFRS 17 measures groups using risk-adjusted present values of future cash flows, called fulfilment cash flows, and a contractual service margin representing unearned profit. In the case, expected future death benefits and relevant expenses are potential outflows; future premiums are potential inflows. Discounting reflects their timing. Actual inclusion and measurement depend on the standard's requirements, including contract boundaries and grouping: the case's ten-year pricing spreadsheet is not itself an IFRS 17 calculation.

The [risk adjustment for non-financial risk](https://www.ifrs.org/supporting-implementation/supporting-materials-by-ifrs-standards/ifrs-17/key-terms/) reflects compensation the entity requires for bearing uncertainty in the amount and timing of cash flows arising from non-financial risk. The case's mortality uncertainty is an example of a risk to consider, but neither a mortality rate nor the £10 pricing allowance determines a risk adjustment. For reference, the [UK government IFRS 17 application guidance](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/1170057/IFRS_17_Insurance_Contracts_Application_Guidance.pdf#page=22) lists confidence-level, tail value-at-risk and cost-of-capital techniques as possible methods; it also states that the standard does not prescribe one.  Choosing and calibrating either requires a model and judgement about the entity's risk; this primer does not fit or calculate an adjustment. The guidance names these methods without explaining them in detail; it is not a substitute for the applicable standard. A group can have unearned profit represented by the contractual service margin (CSM), recognised as insurance contract services are provided. The £10 annual pricing allowance is not the CSM: it is merely a stipulated pricing target per in-force policy. IFRS 17 requires an immediate loss when a group is or becomes loss-making. These are conceptual descriptions, not instructions for a complete measurement or subsequent movement analysis.

### A worked mapping at the end of year five

Take the surviving policies in the synthetic cohort at the end of year five. In the pricing model, the remaining inputs are the stipulated £100,000 death benefit, premiums due at the start of years six to ten, £20 annual expense, mortality assumptions and discount rate. To construct an accounting estimate, first identify the appropriate IFRS 17 group and contract boundary; do not assume the surviving model cohort is automatically that group. Then project eligible premium inflows and claims and expenses using current estimates for that group, reflect timing and financial assumptions, and separately assess the non-financial risk adjustment. These make the fulfilment cash flows. Separately determine any CSM for future service under the applicable measurement rules. The pricing reserve and £10 allowance provide comparison points, not the accounting answer. The illustrative 3% pricing rate is not automatically an appropriate IFRS discount rate.

Now suppose the investigation supports higher expected mortality for the remaining coverage, holding other case inputs fixed for this thought experiment. More expected death claims increase the estimated future claim outflows; changes in the number of survivors can also affect future premium and expense projections. Assess the net change and any change in the risk adjustment instead of inferring the total from claims alone. For a profitable group of contracts **without direct participation features**, an adverse change in fulfilment cash flows that relates to future service generally reduces the CSM, subject to the standard's conditions and measurement requirements. If the adverse change exceeds the available CSM, the excess is recognised as a loss. Thus a higher expected claim cost need not all become an immediate loss, but an exhausted margin cannot absorb unlimited deterioration. The [IFRS Foundation's accounting-model overview](https://www.ifrs.org/content/dam/ifrs/project/insurance-contracts/ifrs-standard/ifrs-17-accounting-model-a3-jan-2018.pdf) and [standard paragraphs 44 and B96–B97](https://www.ifrs.org/content/dam/ifrs/project/amendments-to-ifrs-17/ifrs-17-incorporating-the-june-2020-amendments.pdf) distinguish future-service changes from other changes. The linked standard incorporates amendments as at July 2020; check the current issued text and local adoption for practice.

Contrast an unexpected claim for a death already incurred: it concerns past service and is not simply the same future-service CSM adjustment. A change in discount rates or financial risk also has different treatment under the general model. The exact reporting result depends on classification, grouping, existing CSM and other facts not provided here. Similarly, a reinsurer recovery failure cannot simply be deducted from the CSM to obtain an IFRS result. The preceding expected cash-flow and stress examples show why inputs matter; they do not supply the required accounting judgements.

### Prudential context and regional boundaries

In the UK, the [PRA's 2025 life stress-test report](https://www.bankofengland.co.uk/prudential-regulation/publication/2025/november/list-2025-results-report), published 17 November 2025, describes the exercise under Solvency UK and distinguishes it from setting capital requirements or buffers. It examined severe market stresses and also explored funded reinsurance risks. A firm's own capital planning and stress tests remain important; the case's stipulated loss and resources are only an illustration, not a Solvency UK calculation.

In the US, the [NAIC risk-based capital overview](https://content.naic.org/insurance-topics/risk-based-capital), updated 30 June 2026, describes risk-based capital as a regulatory minimum related to insurer size and risk and as a tool for identifying potentially weakly capitalised insurers. It is not a stand-alone measure of solvency. State law and applicable reporting requirements matter; this high-level comparison does not calculate US statutory reserves or capital and does not assume IFRS 17 is the US statutory reporting basis.

For the case, an actuary might use the pricing model to compare a proposed premium, the reporting model to explain movements in the financial statements, and a prudential model to assess resilience to mortality, market or counterparty stresses. A different answer from each is not automatically an error: first check each measure's purpose, unit of account, assumptions, timing and rules. Conversely, these differences do not excuse unexplained mismatches; reconcile shared underlying data and document the basis changes. Sources accessed 18 December 2026; verify current local requirements and the applicable standard before use in practice. No jurisdiction-specific legal or accounting advice is implied.

## Bringing the decisions together

When a projection changes, ask which amount is due immediately, which future obligations remain, and which change reaches the accounts. First vary the number of people surrendering, then test how much deterioration a group's service margin absorbs. Use those distinctions to explain a mortality revision when the insurer has already fixed its premium and must wait for reinsurance cash.

### Surrender and the obligations that remain

Return to the 1,000 policies in the [surrender choice](#a-different-guarantee-surrender-choice) at the decision date. Suppose, purely for this comparison, that each continuing policy has £650 present value of future insurer outgo net of future premiums, measured at that date. This is an insurer value, distinct from the holder's personal continuation value. The surrender payment is £500 immediately. At 20% exercise, surrender costs £100,000 and the 800 remaining policies contribute £520,000, totalling £620,000. At 60% exercise these are £300,000 and £260,000, totalling £560,000. Under these stipulated values, higher exercise reduces the insurer's total by £60,000 even while immediate cash outgo rises by £200,000. If the continuing obligation were less than £500 per policy, the direction would reverse. This deterministic comparison does not price the option: it assumes both the exercise fractions and identical continuation values, with no future states, selection or interaction between exercise and value.

### A group accounting bridge

Consider a separate illustrative group of insurance contracts without direct participation features, under the general measurement model. At a measurement date, suppose fulfilment cash flows for remaining coverage are a £500,000 liability and the contractual service margin (CSM) is £100,000. The combined liability is £600,000. Assume no existing loss component and isolate one qualifying adverse change in non-financial assumptions relating to future service, with discount rates unchanged since initial recognition and all other movements held fixed.

| Adverse change | Fulfilment cash flows | Closing CSM | Loss recognised | Combined liability |
|---:|---:|---:|---:|---:|
| £30,000 | £530,000 | £70,000 | £0 | £600,000 |
| £120,000 | £620,000 | £0 | £20,000 | £620,000 |

In the first scenario the CSM absorbs the change. In the second it is exhausted and the excess is recognised as a loss, with a loss component established. This is a deliberately isolated bridge, not a statutory calculation; applicable discount rates, risk adjustment, coverage units, interest, service release, grouping and existing loss components matter in practice. The accounting CSM represents unrecognised profit for future service; it is not the £10 per-policy annual pricing allowance in the earlier example. Reinsurance held is accounted for separately and is not netted into this simple issued-contract bridge. See IFRS 17 paragraphs 44 and 48 and B96–B100 in the [IFRS Foundation standard](https://www.ifrs.org/content/dam/ifrs/project/amendments-to-ifrs-17/ifrs-17-incorporating-the-june-2020-amendments.pdf).

### Decision: mortality changes after the premium is fixed

After investigation, a manager revises stipulated year-one conditional mortality from 1% to 1.5% for 1,000 policies. The £100,000 death benefit and already-set premium do not change; assume no lapse for this single-year comparison and a 40% quota share with full recovery. What changes, and does reinsurance settle the liquidity question?

### Worked feedback

Expected gross claims rise from £1,000,000 to £1,500,000. Expected recovery rises from £400,000 to £600,000, leaving £600,000 and £900,000 respectively: the insurer retains £300,000 of the £500,000 increase. The premium is unchanged for the existing policies, so the extra expected retained claims reduce the same-year undiscounted expected cash-flow result by £300,000 before any other changes, assuming the same payment date. This is not a reserve or accounting profit calculation. If recovery is delayed, the insurer must fund gross claims until it arrives: the extra expected gross payment is £500,000 even though the ultimate extra retained amount is £300,000. Actual outcomes vary, and this calculation assumes the treaty covers these claims and ignores default and other changes.

The manager should compare claim-payment dates with liquid funds and recovery dates, then assess whether the revised assumptions require changes to the longer-term projections. Neither the £300,000 cash-flow change nor the temporary funding need is automatically an IFRS 17 loss or a regulatory capital requirement: the former depends on the accounting measurement and service classification, while the latter depends on the applicable prudential framework and stresses. The accounting bridge above illustrates a different, stipulated group-level change and cannot be substituted for this one-year claim calculation.

### Reproduce the comparisons

The scripts compare the named exercise fractions, adverse changes and mortality assumptions. Read the change in immediate surrender cash alongside the change in total obligations. For mortality, compare the gross payment needed before recovery with the eventual retained cost.

**Python:**

```python
import pandas as pd

# Compare immediate surrender payments with the remaining obligations.
exercise = pd.DataFrame({'fraction': [0.2, 0.6]})
exercise["surrendered"] = 1000 * exercise.fraction
exercise["continuing"] = 1000 - exercise.surrendered
exercise["surrender"] = exercise.surrendered * 500
exercise['continuation'] = exercise.continuing * 650
exercise['total'] = exercise['surrender'] + exercise['continuation']

# Isolate one adverse future-service change in an accounting group.
bridge = pd.DataFrame({'adverse_change': [30_000, 120_000]})
bridge['closing_csm'] = (100_000 - bridge['adverse_change']).clip(lower=0)
bridge['loss'] = (bridge['adverse_change'] - 100_000).clip(lower=0)
bridge["fulfilment"] = 500000 + bridge.adverse_change
bridge["liability"] = bridge.fulfilment + bridge.closing_csm
bridge["liability_change"] = bridge.liability - (500000 + 100000)

# Compare expected claims before and after the mortality revision.
claims = pd.DataFrame({'mortality': [0.01, 0.015]})
claims['gross'] = 1_000 * claims['mortality'] * 100_000
claims['recovery'] = 0.4 * claims['gross']
claims['retained'] = claims['gross'] - claims['recovery']

print(exercise.to_string(index=False))
print(bridge.to_string(index=False))
print(claims.to_string(index=False))

# Compare named rows even if the scenario order changes.
by_fraction = exercise.set_index("fraction")
by_mortality = claims.set_index("mortality")
change = by_fraction.loc[0.6] - by_fraction.loc[0.2]
claim_change = by_mortality.loc[0.015] - by_mortality.loc[0.01]
print("Change in surrender cash and continuing and total obligations (£):")
print(change[["surrender", "continuation", "total"]])
print("Change in expected claims and recovery (£):")
print(claim_change)
print("Undiscounted cash-flow change (£):", -claim_change.retained)
assert change.surrender == 200000 and change.total == -60000
assert claim_change.gross == 500000 and claim_change.retained == 300000

# Hand checks for the three independent scenarios.
assert by_fraction.total.to_dict() == {0.2: 620000, 0.6: 560000}
assert bridge.set_index("adverse_change").loss.to_dict() == {
    30000: 0, 120000: 20000
}
assert by_mortality.retained.to_dict() == {0.01: 600000, 0.015: 900000}
```

**R:**

```r
library(dplyr)

# Compare immediate surrender payments with the remaining obligations.
exercise <- tibble(fraction = c(0.2, 0.6)) |>
  mutate(
    surrendered = 1000 * fraction, continuing = 1000 - surrendered,
    surrender = surrendered * 500, continuation = continuing * 650,
    total = surrender + continuation
  )

# Isolate one adverse future-service change in an accounting group.
bridge <- tibble(adverse_change = c(30000, 120000)) |>
  mutate(
    closing_csm = pmax(100000 - adverse_change, 0),
    loss = pmax(adverse_change - 100000, 0),
    fulfilment = 500000 + adverse_change,
    liability = fulfilment + closing_csm,
    liability_change = liability - (500000 + 100000)
  )

# Compare expected claims before and after the mortality revision.
claims <- tibble(mortality = c(0.01, 0.015)) |>
  mutate(
    gross = 1000 * mortality * 100000,
    recovery = 0.4 * gross,
    retained = gross - recovery
  )

print(as.data.frame(exercise))
print(as.data.frame(bridge))
print(claims)

# Compare named rows even if the scenario order changes.
low <- filter(exercise, fraction == 0.2)
high <- filter(exercise, fraction == 0.6)
change <- high - low
base <- filter(claims, mortality == 0.01)
revised <- filter(claims, mortality == 0.015)
claim_change <- revised - base
print(change[c("surrender", "continuation", "total")])
print(claim_change)
cat("Undiscounted cash-flow change (£):", -claim_change$retained, "\n")
stopifnot(change$surrender == 200000, change$total == -60000,
          claim_change$gross == 500000, claim_change$retained == 300000)

# Hand checks for the three independent scenarios.
stopifnot(low$total == 620000, high$total == 560000)
stopifnot(all(arrange(bridge, adverse_change)$loss == c(0, 20000)))
stopifnot(base$retained == 600000, revised$retained == 900000)
```


\PrimerNeedSpace{20\baselineskip}

## Further work and sources

The examples use synthetic data and stipulated assumptions; they do not calibrate a mortality or lapse model, establish a commercial price, or implement a complete accounting or prudential calculation. Product terms, guarantees, experience data and asset cash flows require evidence and judgement for the contract and purpose under consideration. Specialist methods and jurisdiction-specific implementation are outside these illustrations. The [SOA Fundamentals of Actuarial Mathematics syllabus](https://www.soa.org/globalassets/assets/files/edu/2026/spring/syllabi/2026-02-fam-syllabus.pdf#page=7) identifies relevant life-contingency coverage, not a derivation or validation of this case. The professional curricula cited above identify areas of practice; they do not certify syllabus coverage. The exposure convention and reserve calculations are illustrative; the reserve reference supports the matched-basis comparison, not the numerical case. Current standards and local requirements must be checked before applying reporting descriptions.
