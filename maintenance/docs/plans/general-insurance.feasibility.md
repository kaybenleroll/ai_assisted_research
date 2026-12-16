# General insurance: numerical feasibility probe

Issue #1004. This is a small synthetic feasibility check, not an actuarial calibration or a completed implementation. Amounts below are £000 unless stated. The cohort and event-year examples have different time bases and must not be added together.

## Cohort triangle

Accident years (AY) 2022–2024 are valued on 31 December 2024; columns are 12, 24 and 36 months after the start of each accident year. Each row represents cumulative amounts at successive 31 December valuations, and omitted cells are not yet observed.

| AY | Paid 12 | Paid 24 | Paid 36 | Incurred 12 | Incurred 24 | Incurred 36 |
|---|---:|---:|---:|---:|---:|---:|
| 2022 | 400 | 500 | 600 | 500 | 550 | 600 |
| 2023 | 300 | 400 | — | 400 | 440 | — |
| 2024 | 400 | — | — | 500 | — | — |

Case estimates are incurred less paid, respectively 100, 50, 0; 100, 40; and 100. This specifies aggregate dated paid and case-estimate histories, not individual claim or report histories: an implementation must add coherent claim-level report dates before claiming it can reconstruct triangles from claims. The latest row matches the provisional case's £400,000 paid and £500,000 incurred; the assumed occurrence is a subset of its ultimate, not an additional claim.

Volume-weighted incurred link ratios are (550 + 440)/(500 + 400) = 1.1 and 600/550 = 12/11. With no tail beyond 36 months, cumulative development factors are 1.2 and 12/11. Chain-ladder incurred ultimates are 600, 480 and 600; latest AY IBNR inclusive of IBNER is 100 and total unpaid is 200. Paid link ratios are 900/700 = 9/7 and 600/500 = 6/5; the paid chain-ladder ultimate for 2024 is 4320/7 = 617.143. Its difference from incurred chain ladder is expected: the methods use different observed patterns and neither is a validation of the other.

For Bornhuetter–Ferguson, independently assume 1,000 earned policy-years and an expected ultimate cost of £650 per policy-year, giving a £650,000 prior. At 12 months the incurred reported proportion is 1/1.2; BF ultimate is 500 + 650 × (1 − 1/1.2) = 608⅓, so BF IBNR inclusive of IBNER is 108⅓ and unpaid is 208⅓. The prior is stipulated independently of the triangle, although the unreported proportion uses its development factors. Small samples and an assumed zero tail make the outputs illustrations only.

## Separate event-year catalogue

Five equally weighted prospective synthetic event years have occurrence losses [], [100], [300], [200, 200], and [250]. The empty year has no event; each year has probability 1/5. The maximum occurrence losses are 0, 100, 300, 200, 250 and annual aggregate losses are 0, 100, 300, 400, 250. For the strict threshold £250,000, occurrence exceedance probability is 1/5 and aggregate exceedance probability is 2/5. Including equality gives 2/5 and 3/5 respectively. Equality is excluded; the convention must be stated when plotting a curve. This is an explicitly enumerated toy distribution, not a fitted model. The £300,000 historical occurrence is compatible in magnitude with one catalogue event but does not establish its probability or make this catalogue a forecast.

For the £100,000 per-occurrence retention and £150,000 limit, recovery is min(max(loss − 100, 0), 150). Losses 50, 100, 200, 250 and 300 produce recoveries 0, 0, 100, 150 and 150. The two £200,000 events in the fourth year recover 100 each: apply the occurrence layer separately, subject to the case's simplifying assumption of no annual aggregate restriction or reinstatement cost. Gross equals ceded plus net for each event. No future catalogue loss is added to historical reserves; prospective pricing must replace or normalise the historical catastrophe component before adding a forward allowance.

## Execution and limits

Command: `python3 maintenance/docs/plans/general-insurance.feasibility.py`. It ran successfully using the Python standard library and exact rational arithmetic; output: incurred factors 11/10, 12/11; incurred ultimates 600, 480, 600; paid factors 9/7, 6/5; paid latest ultimate 4320/7; BF 1825/3; OEP 0.2, AEP 0.4; inclusive OEP 0.4 and AEP 0.6; two-event gross/ceded/net 400/200/200; recoveries 0, 0, 100, 150, 150. Assertions check the stated hand-derived targets. This independently checks arithmetic within one Python implementation; it is not Python/R parity and no R implementation or runtime has been checked. The script and this note are provisional planning artefacts; publication requires durable fixtures, claim-level histories, independent language implementations and tests, authoritative method sources, and the repository's normal evidence and rendering gates.
