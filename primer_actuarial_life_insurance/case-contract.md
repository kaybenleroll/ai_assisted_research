# Teaching-case contract: life insurance

- Issue and milestone: #1001 planning trial.
- Reader capability: build and interpret contingent cash flows, price and reserve them, then assess risk and reporting perspectives.
- Purpose: follow one synthetic cohort from mortality assumptions through valuation and risk management.
- Boundary: 1,000 entrants age 40, ten-year term, £100,000 death benefit paid at year end, level premium paid at year start while in force; 1% annual conditional mortality, 3% effective annual interest, no lapse in the base and 2% mutually exclusive annual lapse in a variant. Age is a label: the flat mortality is stipulated, not a population table. Tax and surrender benefits are excluded from the base. £20 annual expense and £10 annual profit allowance per in-force policy enter gross pricing. A separate surrender option and annuity extension are hypothetical comparisons, not features silently added to the base contract.
- Stress assumptions: 2% mortality replaces 1% in a sensitivity; 1% interest replaces 3% in a separate sensitivity; 20% of a specified ceded recovery fails; and a separately stipulated £1.2 million adverse cohort loss is compared with £1 million resources. Recompute each independently; none is a calibrated probability or regulatory capital requirement.

| Stage | Description | Evidence or artefact | Status |
|---|---|---|---|
| Inputs | Contract, cohort, rates, expenses, allowance and timing above | Assumption table and timeline | illustrative; drafted |
| Transformation | Multiply conditional survival; derive death and lapse probabilities and discount factors | Cohort and timing table | executable; Python and R examples run |
| Intermediate | Combine probabilities with benefits, expense and premium cash flows | Annual expected cash-flow schedule | executable; examples run |
| Result | Sum present values and solve net and gross level premiums | Each implementation checked against separately derived hand or analytic targets | executable; examples run |
| Operation | Revalue year-five remaining flows, compare annuity and exercise option; trace £8 million initial assets, retained flows and year-end reinsurance recoveries | Reserve roll-forward and scenario ledgers | executable; examples run |
| Interpretation | Explain reserve movement, experience, longevity, exercise and retained risk; map to reporting concepts | Annotated tables and IFRS 17 conceptual mapping | illustrative; drafted |
| Boundary and correction | Stress mortality, interest and recovery; identify option behaviour and accounting limits; recompute changed inputs | Baseline and stress comparison | executable and illustrative; drafted |

Each language uses the same assumptions and discloses rounding. The independently derived targets are separate from either implementation. An independent recalculation checked the main valuation results; individual fixture transformations and every ledger row have not been independently checked. No measured evidence exists. Do not infer market prices, capital adequacy or an IFRS 17 liability from this fixture. Verify technical IFRS and regulatory claims against current primary sources before publication. The detailed reserve basis, treaty timing and scenario connections are in the brief; retain independent review of their detailed implementation before publication.

## Connected pricing and risk case

A separate synthetic two-year portfolio of 1,000 policies connects the expanded pricing and financing examples. It does not silently reuse the ten-year term contract above. Figures are portfolio amounts in £000. Expected premium is 120 each year, claims are 40 then 60, and maintenance is 20 each year; those aggregate flows allow for exits. The issue-date acquisition expense is 150, required capital 100, and the stipulated closing reserve and capital are 50 and 70 in year one and both zero at expiry. No tax or asset earnings are assumed in the shareholder schedule.

| Stage | Handoff and reader operation | Evidence and mode |
|---|---|---|
| Inputs | Expected policy cash flows, acquisition cost, reserve and capital path, and timing | Portfolio table; illustrative inputs |
| Profit projection | Reconcile issue outlay, reserve changes and capital releases to shareholder cash flows −250, 40 and 160 | Paired executable scripts and independent hand targets |
| Value and decision | Discount the same flows, test the premium and delay part of the capital release | Paired scripts and a transfer with feedback |
| Asset backing | Place the initial capital in cash and a bond; reconcile base asset movements with the same 40 and 160 releases | Paired scripts and worked asset bridge |
| Treaty and stress | Apply an explicitly priced quota share, increased claims and delayed recovery; distinguish the receivable from eligible backing | Paired scripts, cash and asset reconciliation and diagram |
| Decision and limits | Explain the stipulated funding action, subsequent recovery and what remains uncertain or outside the model | Scenario interpretation and management response; illustrative |

A unit-linked policy, guarantee scenarios and two-life annuity are separate contracts and are labelled as such. Their differing benefits and timing do not share the two-year protection portfolio's totals. All figures are invented; individual cash flows and the target eligibility rule are not market data, a regulatory calculation or prescribed policy advice.
