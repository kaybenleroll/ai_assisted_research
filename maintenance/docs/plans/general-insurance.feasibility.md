# General insurance: numerical feasibility probe

Issue #1004. This is a small synthetic feasibility check, not an actuarial calibration or a completed implementation. Amounts below are £000 unless stated. The cohort and event-year examples have different time bases and must not be added together.

## Cohort triangle

Accident years (AY) 2022–2024 are valued on 31 December 2024; columns are 12, 24 and 36 months after the start of each accident year. Each row represents cumulative amounts at successive 31 December valuations, and omitted cells are not yet observed.

| AY | Paid 12 | Paid 24 | Paid 36 | Incurred 12 | Incurred 24 | Incurred 36 |
|---|---:|---:|---:|---:|---:|---:|
| 2022 | 400 | 500 | 600 | 500 | 550 | 600 |
| 2023 | 300 | 400 | — | 400 | 440 | — |
| 2024 | 400 | — | — | 500 | — | — |

Case estimates are incurred less paid, respectively 100, 50, 0; 100, 40; and 100. The claim-level Python fixture described below reconstructs these aggregate histories from dated records. The latest row matches the provisional case's £400,000 paid and £500,000 incurred; the assumed occurrence is a subset of its ultimate, not an additional claim.

Volume-weighted incurred link ratios are (550 + 440)/(500 + 400) = 1.1 and 600/550 = 12/11. With no tail beyond 36 months, cumulative development factors are 1.2 and 12/11. Chain-ladder incurred ultimates are 600, 480 and 600; latest AY IBNR inclusive of IBNER is 100 and total unpaid is 200. Paid link ratios are 900/700 = 9/7 and 600/500 = 6/5; the paid chain-ladder ultimate for 2024 is 4320/7 = 617.143. Its difference from incurred chain ladder is expected: the methods use different observed patterns and neither is a validation of the other.

For Bornhuetter–Ferguson, independently assume 1,000 earned policy-years and an expected ultimate cost of £650 per policy-year, giving a £650,000 prior. At 12 months the incurred reported proportion is 1/1.2; BF ultimate is 500 + 650 × (1 − 1/1.2) = 608⅓, so BF IBNR inclusive of IBNER is 108⅓ and unpaid is 208⅓. The prior is stipulated independently of the triangle, although the unreported proportion uses its development factors. Small samples and an assumed zero tail make the outputs illustrations only.

## Separate event-year catalogue

Five equally weighted prospective synthetic event years have occurrence losses [], [100], [300], [200, 200], and [250]. The empty year has no event; each year has probability 1/5. The maximum occurrence losses are 0, 100, 300, 200, 250 and annual aggregate losses are 0, 100, 300, 400, 250. For the strict threshold £250,000, occurrence exceedance probability is 1/5 and aggregate exceedance probability is 2/5. Including equality gives 2/5 and 3/5 respectively. Equality is excluded; the convention must be stated when plotting a curve. This is an explicitly enumerated toy distribution, not a fitted model. The £300,000 historical occurrence is compatible in magnitude with one catalogue event but does not establish its probability or make this catalogue a forecast.

For the £100,000 per-occurrence retention and £150,000 limit, recovery is min(max(loss − 100, 0), 150). Losses 50, 100, 200, 250 and 300 produce recoveries 0, 0, 100, 150 and 150. The two £200,000 events in the fourth year recover 100 each: apply the occurrence layer separately, subject to the case's simplifying assumption of no annual aggregate restriction or reinstatement cost. Gross equals ceded plus net for each event. No future catalogue loss is added to historical reserves; prospective pricing must replace or normalise the historical catastrophe component before adding a forward allowance.

## Execution and limits

Command: `python3 maintenance/docs/plans/general-insurance.feasibility.py`. It ran successfully using the Python standard library and exact rational arithmetic; output: incurred factors 11/10, 12/11; incurred ultimates 600, 480, 600; paid factors 9/7, 6/5; paid latest ultimate 4320/7; BF 1825/3; OEP 0.2, AEP 0.4; inclusive OEP 0.4 and AEP 0.6; two-event gross/ceded/net 400/200/200; recoveries 0, 0, 100, 150, 150. Assertions check the stated hand-derived targets. These Python assertions check arithmetic against hand-derived targets. The script and this note are provisional planning artefacts; publication requires fuller independent language implementations and tests, authoritative method sources, and the repository's normal evidence and rendering gates.


An independently written base-R implementation is in [general-insurance.feasibility.R](general-insurance.feasibility.R). Run it with the repository's executable-example R runtime:

```sh
podman run --rm --network=none -v "$PWD/maintenance/docs/plans:/work:ro" --entrypoint Rscript localhost/primers-r-runtime:4.5.3 --vanilla /work/general-insurance.feasibility.R
```

The runtime is built from the digest-pinned base documented in `maintenance/build/runtime/r/Containerfile`. The R assertions passed: incurred factors 1.1 and 1.090909, ultimates 600, 480 and 600; paid factors 1.285714 and 1.2, latest ultimate 617.1429; BF 608.3333; strict and inclusive OEP/AEP 0.2, 0.4, 0.4 and 0.6; two-event gross/ceded/net 400/200/200; and recoveries 0, 0, 100, 150 and 150. These agree with the Python output and independently check the stated analytical targets, but both implementations share the synthetic inputs and assumptions. This is not validation of those assumptions. The separate claim-level and pricing checks are described below.

## Claim-level reconstruction

Run `python3 maintenance/docs/plans/general-insurance.claims-feasibility.py`. The Python standard-library fixture ran successfully and reproduced the paid and incurred rows in the table above against separately specified hand-added targets. It contains two claims per accident year, dated occurrence and report records, payments and replacing case-estimate histories. Checks cover unique IDs, chronological and non-negative histories, rejection of a payment before reporting, and detection of a changed payment.

One claim occurred in December 2024 but was reported in January 2025. It is included retrospectively to illustrate a late report, but excluded from the triangle at the 31 December 2024 valuation: the insurer could not identify it individually at that date. These six synthetic records are a deliberately simplified fixture: only one 2024 claim is reported at valuation, whereas the separate illustrative case stipulates 100 reported claims. They reproduce aggregate monetary targets, not that claim count; they do not represent claim development or validate reserving assumptions. An independent base-R reconstruction of the same records also passed the hand-derived targets and date and amount mutation checks.

## Independent claim and price checks

The independently transcribed R claim fixture and the pricing checks ran with:

```sh
python3 maintenance/docs/plans/general-insurance.price-feasibility.py
podman run --rm --network=none --entrypoint Rscript -v "$PWD:/work:ro" localhost/primers-r-runtime:4.5.3 /work/maintenance/docs/plans/general-insurance.claims-feasibility.R
```

Both implementations calculate £600,000 / 1,000 policy-years × 1.05 / (1 − 0.25 − 0.05) = £900, and reject zero exposure and zero, negative or near-zero premium denominators. The denominator policy rejects values at or below 1e-12 to avoid treating floating-point residuals as meaningful positive denominators. The Python and R implementations share assumptions and hand-derived targets; agreement does not validate the assumptions. This is a simplified gross historical-loss diagnostic, not a prospective rate: catastrophe normalisation and a prospective allowance remain necessary.

## Prospective pricing bridge

A synthetic bridge replaces the historical catastrophe rather than adding a second catastrophe allowance to it. All amounts in this paragraph are £000. The 2024 cohort has incurred 500 and developed ultimate 600. Assume the historical catastrophe has paid 100, case estimate 100 and ultimate 300: its incurred is 200 and its IBNER is 100. Ordinary incurred and ultimate are both 300 (factor 1), while aggregate incurred develops by 1.2. Trend the ordinary ultimate by 5% over one year to 315. The separate prospective event-year catalogue has annual mean gross loss (0 + 100 + 300 + 400 + 250) / 5 = 210 and mean ceded loss (0 + 0 + 150 + 200 + 150) / 5 = 100. Its losses are already expressed at the prospective cost period and receive no additional trend.

Assume the future annual price period covers 1,000 policy-years with unchanged exposure and mix. The catalogue and a stipulated treaty premium of 110 apply to that same annual period and exposure. The per-occurrence treaty has retention 100 and limit 150, with no annual restrictions or reinstatement cost, and no ordinary loss recovery. With a common 25% expense and 5% margin denominator on gross and net premium, the gross indication is (315 + 210) / 1,000 × 1,000 / 0.7 = £750 per policy-year. The net indication subtracts expected ceded loss once and adds treaty premium once: (315 + 210 − 100 + 110) / 1,000 × 1,000 / 0.7 = £764.29. The catalogue probabilities, development split and treaty premium are stipulated and uncalibrated; this does not establish an adequate commercial rate.

Independent Python and R implementations check those hand-derived benchmarks. Raising the 300 event to 350 raises mean gross catastrophe loss by 10 while its recovery remains capped, increasing both gross and net indications by £14.29. Raising the historical catastrophe component from 300 to 310 reduces both indications by £15 under the fixed total historical ultimate and 5% ordinary trend. Removing the assumed treaty premium lowers the net indication by £157.14. These are arithmetic sensitivities, not empirical validation. The following commands ran successfully; the R command uses the existing pinned executable-example runtime:

```sh
python3 maintenance/docs/plans/general-insurance.bridge-feasibility.py
podman run --rm --network=none --entrypoint Rscript -v "$PWD:/work:ro" localhost/primers-r-runtime:4.5.3 /work/maintenance/docs/plans/general-insurance.bridge-feasibility.R
```

## Connected partial pipeline

`python3 maintenance/docs/plans/general-insurance.pipeline-feasibility.py` ran successfully. It derives 1,000 policy-years from dated 2025 policy records, reconstructs the claim triangles, develops the 2024 cohort to ultimate 600, and passes that result into the prospective bridge and event-year treaty calculation. The resulting IBNR inclusive of IBNER is 100 and gross unpaid is 200 (£000); ordinary, prospective catastrophe and ceded expectations are 315, 210 and 100; gross and net indications are £750 and £764.29 per policy-year.

The event attribution within claim C1 is stipulated, not recorded as an event identifier: event paid 100 and case estimate 100 fit within C1's total paid 400 and case estimate 100, and event ultimate 300 includes 100 IBNER. The future catalogue is a separate synthetic 2025 model with no empirical calibration. A 10 increase in C1 paid raises ultimate by 12 and both prices by £18; raising the prospective 300 event to 350 raises mean catastrophe loss by 10, leaves expected recovery unchanged and raises both prices by £100/7. The worst synthetic net event-year loss is 200, or 90 above its mean 110 (£000); this increment assumes that the mean is already funded and is not a capital measure.

This remains a partial pipeline: historical net unpaid, Bornhuetter–Ferguson, balance-sheet integration and an integrated R pipeline are not implemented. Historical gross unpaid and future net stress have different bases and are not added. The separate R checks above do not establish end-to-end R execution.

## Extended synthetic handoff

The connected Python probe extends the partial pipeline with a separately stipulated historical treaty and a BF comparison. The calculated development factor and stipulated event allocation pass from the claim calculation to these stages. At 31 December 2024, assume a historical occurrence treaty with retention 100 and limit 150 (£000), no recovery collected, and full collectability: event ultimate 300 implies projected recovery 150; gross unpaid 200 less that projected recoverable gives net unpaid 50. Recognising the recoverable as an asset is an assumption of this example, not an accounting conclusion. The independent BF prior of 650 and calculated cumulative factor 1.2 give gross ultimate 608⅓ and gross unpaid 208⅓. No BF net allocation is assumed.

For a simplified cash and balance-sheet illustration, assume opening cash 1,000, other liabilities 300, gross unpaid 200 and a recognised recovery asset 150, giving opening surplus 650. Assume all historical claims and recoveries, 2025 premium, expenses, treaty cost and future claims settle in 2025, no closing claim reserves, unchanged other liabilities, and no tax, investment income or discounting. At the net premium indication of 764.286 and 25% premium expenses, expected future net losses plus treaty cost are 535; baseline closing cash is 988.214. A future net catastrophe increment of 90 over its already-funded expectation reduces closing cash to 898.214 and illustrative surplus to 598.214. This is a stipulated scenario, not prescribed capital, a liquidity assessment or a reporting measurement.

Both commands below ran successfully. Python checks that changes in the calculated development factor affect BF and that changing the event allocation affects its recoverable. The R script independently checks downstream arithmetic using stipulated summary inputs; it is not an integrated R pipeline. The fixture has six individual claim records across all cohorts, whereas the teaching case stipulates 100 claims for its 2024 cohort; that earlier fixture does not reconcile claim counts; see the integrated fixture below. Claim event attribution, treaty terms, settlement and collectability are stipulated and uncalibrated.

```sh
python3 maintenance/docs/plans/general-insurance.extended-feasibility.py
podman run --rm --network=none --entrypoint Rscript -v "$PWD:/work:ro" localhost/primers-r-runtime:4.5.3 /work/maintenance/docs/plans/general-insurance.extended-feasibility.R
```

## Integrated count and scenario probe

The later integrated Python and independently transcribed R probes replace the earlier C1 aggregate with 100 uniquely identified, identical synthetic splits. Each has £4,000 paid and £1,000 case estimate. Together they reproduce the 2024 count and amounts, while the retrospectively known late-reported C2 remains excluded at valuation; prior cohorts and triangle cells are preserved. Each split has a stipulated event allocation of £1,000 paid, £1,000 case and £3,000 ultimate. These allocations and the 100 cloned histories are illustrative assumptions, not observed claim experience. The event ultimate is bounded by the aggregate cohort ultimate; no separate claim ultimate is supplied. Recovery recognition and collectability, policy exposure and cash settlement remain stipulated.

```sh
python3 maintenance/docs/plans/general-insurance.integrated-feasibility.py
podman run --rm --network=none --entrypoint Rscript -v "$PWD:/work:ro" localhost/primers-r-runtime:4.5.3 /work/maintenance/docs/plans/general-insurance.integrated-feasibility.R
```

Both commands passed. The probes reproduce the hand-derived triangles, 100 reported claims, event paid/case/ultimate of £100,000/£100,000/£300,000, gross and net unpaid of £200,000/£50,000, BF ultimate £608,333.33, gross and net per-policy indications £750/£764.2857, and stressed closing surplus £598,214.29. The independent R implementation also checks dated payment, case and reporting changes, treaty boundaries and rejection of an out-of-cohort event. Python checks invalid payment dates and allocations, and tests propagation of a changed development factor to BF separately from its cash scenario. Both use common synthetic assumptions and analytical targets; agreement is arithmetic evidence, not actuarial validation.

An independent code reviewer identified that the earlier Python cash calculation treated a per-policy premium as a total. The integrated version multiplies the indication by earned exposure and divides by 1,000 to obtain £000. A halved-exposure sensitivity confirms that, with aggregate costs held fixed, the per-policy indication doubles and total premium and cash remain unchanged; an event-ultimate sensitivity flows through recovery and closing cash. This corrects the probe's dimensional calculation but does not establish realistic exposure-dependent costs. A bounded independent agent reviewed the mathematical case and its lineage without claiming actuarial credentials. A bounded independent generalist also reviewed reader depth, coverage and the source map; this is not professional actuarial review and did not independently validate every source or detailed method. Resolve its findings and verify authoritative methods during drafting; fuller case validation remains outstanding.

The integrated probes calculate the prospective event catalogue from a stipulated toy damage ratio: dimensionless hazard intensity multiplied by susceptibility, applied to a £1 million aggregate insured-value proxy for the same book. The proxy is distinct from the 1,000 policy-years used for pricing. Intensity is 0.5 for each event; susceptibilities 0.2, 0.6, 0.4, 0.4 and 0.5 produce event losses of £100,000, £300,000, £200,000, £200,000 and £250,000 in years 2, 3, 4, 4 and 5, with no event in year 1. The calculated losses feed the prospective pricing, per-occurrence reinsurance and stress calculations; the historical event allocation remains separate. These selected values reproduce the illustrative catalogue, not a calibrated physical hazard or vulnerability model. The calculation assumes no policy limits and full repair and reinstatement between events, including the two events in year 4; it does not model depletion or repair costs.

Both commands above passed after this connection. As a conditional sensitivity, increasing the insured-value proxy by 10% while keeping policy-years and all other assumptions fixed changes the gross and net indications to £780 per policy-year each and the retained stress increment to £79,000. The original indications are £750 and £764.29, and the original increment is £90,000. The event-year values and sensitivities are illustrative arithmetic checks, not evidence that these assumptions describe an actual portfolio.
