# Primer teaching-case contract: general insurance portfolio

- Issue and milestone: #1004, general insurance primer planning.
- Reader capability: trace a portfolio from earned exposure and claims through an illustrative price indication, reserve and catastrophe reinsurance calculation, and identify what each result can and cannot support.
- Case purpose: use one cohort to make the relationships between pricing, reserving, catastrophe and risk transfer visible, including the danger of mixing time bases or counting the same loss twice.
- Case boundary: synthetic annual policies and claims, expressed in pounds; all inputs, factors and treaty terms below are provisional teaching assumptions, not observations or calibrated estimates. No investment income, discounting, taxes, reinstatement premium, aggregate cover, counterparty default or model uncertainty is quantified. The case is not a commercial price, reserve opinion or catastrophe model.

## Trace

| Stage | Description | Evidence or artefact | Status |
|---|---|---|---|
| Source inputs or assumptions | 1,000 annual policies start on 1 January and earn uniformly over the calendar year. At 31 December, 100 claims are reported, with £400,000 paid and £500,000 cumulative incurred, including case reserves. | Synthetic cohort and valuation snapshot, age 12 months. | Provisional illustrative inputs. |
| Construction, extraction, or transformation decisions | Select an illustrative age-12-to-ultimate incurred development factor of 1.2. Assume one catastrophe occurrence accounts for £300,000 of the resulting ultimate and £100,000 of paid claims. | Accident-year claims at a stated valuation date; occurrence attribution is an assumed subset, not an extra loss. | Provisional assumptions. |
| Intermediate records or representation | Earned exposure is 1,000 policy-years. Developed gross ultimate is £500,000 × 1.2 = £600,000. Gross IBNR including IBNER is £100,000 (ultimate less reported incurred); gross unpaid is £200,000 (ultimate less paid). | Cohort-level exposure and claims bridge, retaining paid, incurred and ultimate separately. | The aggregate probes reproduce the stated ultimate, IBNR and unpaid targets; exposure and the complete bridge remain untested. |
| Stored or computed result | Apply an occurrence excess-of-loss treaty with £100,000 retention and £150,000 limit to the £300,000 catastrophe ultimate: ceded £150,000, net catastrophe £150,000. Gross portfolio ultimate £600,000 less ceded £150,000 gives net £450,000. With no recoveries yet paid, net paid is £400,000 and net unpaid £50,000. | Gross, ceded and net ultimate and unpaid bridge. | Both aggregate probes check the £150,000 event recovery and event-level gross/ceded/net identity; the full portfolio net-unpaid bridge remains untested. |
| Reader-facing query or operation | GI-PRICING: develop before dividing by exposure, giving £600 per policy-year. Assume a 5% trend over a stated one-year valuation-to-future-cost interval, then 25% of premium for expenses and 5% for target margin: £600 × 1.05 / (1 − 0.25 − 0.05) = £900 per policy-year. GI-RESERVING: reconcile ultimate to paid and incurred. GI-CAT and GI-RISK: apply the treaty and reconcile gross to net. | Worked calculations and Python and R component probes on the same assumptions. | Both languages check the £900 historical gross diagnostic; this is not a complete prospective rate. Aggregate reserving, treaty and claim-level probes also passed. |
| Interpretation of the result | The reserve bridge distinguishes IBNR from total unpaid. The treaty covers only its specified occurrence layer. The price is a simplified gross historical-loss indication, not a fully specified forward quote. | Reader checks each output against its input and unit. | Planned teaching interpretation. |
| Failure mode or scope limit | Using incurred as ultimate understates the example's developed loss; calling IBNR the entire unpaid amount omits case reserves. Adding the catastrophe occurrence again double counts it. A prospective price needs a justified catastrophe allowance, reinsurance cost and consistent gross or net basis; the historical event and treaty recovery cannot simply be added to this indication. | Explicit correction and qualified conclusion. | Planned failure exercise. |

## Teaching decisions

- Executable stages: planned independent Python and R calculations for exposure, development, IBNR, unpaid, price and treaty recovery; assign manifest and test IDs when implementation is designed. Check recovery as `min(max(loss - retention, 0), limit)` below attachment, within the layer and above exhaustion, and reconcile gross = ceded + net. Aggregate development, IBNR, unpaid and treaty checks passed in both languages; both languages also check the historical gross price and synthetic prospective bridge; the complete end-to-end case remains unimplemented.
- Illustrative stages: the single-cohort input, development factor, trend, expense and margin assumptions, occurrence attribution and treaty terms. The stated outputs are arithmetic targets, not empirical measurements.
- Measured stages: none. No portfolio experience, model performance or external result has been measured.
- Required alternatives: Python and R must independently reproduce the same case and numerical targets, units and rounding; neither language's output is evidence that the actuarial assumptions are suitable.
- Expected abstentions or failures: decline to infer a reliable development factor from one valuation, a catastrophe distribution from one occurrence, or an adequate prospective premium from these assumptions. Flag missing treaty and timing terms before generalising the net reserve.
- Evidence and freshness plan: before primer publication, verify definitions and methods against named authoritative sources and record versions, access dates and relevant locators in the source plan. Preserve synthetic assumptions separately from sourced claims. After implementation, bind current source revision, digest and locators according to the case-contract template; no current evidence is bound here.

The accident year is the calendar year of the cohort; the valuation is at 12 months, the development factor runs from that age to ultimate, and the occurrence treaty attaches to the assumed event within that year. The pricing trend interval is a simplifying one-year assumption, not a derivation from policy inception or payment dates.

## Required Fixture Extensions and Corrections

The single cohort above is a small arithmetic subset, not the complete fixture. The reserving route requires multiple accident-year cohorts and dated payment, report and case-estimate histories, from which paid and incurred triangles can be reconstructed at successive valuations. Its expected-loss prior must be independently specified from exposure and prospective assumptions, not inferred from the same development factors.

The separate synthetic event-year catalogue includes a zero-event year and stipulated probabilities; its relationship to the historical occurrence is an assumption, not a forecast. Future simulated annual losses are not added to the historical reserve or treated as the same balance-sheet amount.

The £100,000 described above as IBNR means IBNR inclusive of incurred but not enough reported (IBNER): ultimate less reported incurred includes development on known claims as well as wholly unreported claims. Use explicit terminology throughout and distinguish total IBNR from its components.

The net unpaid calculation assumes the full £150,000 ceded amount is recoverable, no recoveries have yet been paid, and gross paid amounts belong to the same cohort and treaty basis. Other payment patterns can produce a negative net unpaid for a cohort and require explanation.

For the simplified price illustration, assume the historical average cost date and the future average cost date are exactly one year apart and the 5% trend is defined on a consistent ultimate-cost basis; it must not be applied again to settlement inflation already included in that basis. These are assumptions, not dates derived from the cohort.

The £900 price is a deliberately simplified gross historical-loss calculation, not the final prospective pricing method. For the actual teaching route, remove or normalise the historical catastrophe component in the ordinary-loss estimate, add a separately estimated prospective catastrophe allowance on a consistent basis, and include prospective reinsurance cost if pricing net of cover. State the relationship to the event-year fixture and test that no historical event, allowance or recovery is counted twice.

## Handoffs and outstanding work

The [feasibility probe](general-insurance.feasibility.md) checks a small aggregate triangle and separate event-year catalogue in Python and R against hand-derived targets. Python and R fixtures reconstruct the triangle from dated claim histories, and both check the historical gross price and prospective bridge. The bridge gives £750 gross and £764.29 net per policy-year using stipulated assumptions; independent review checked its arithmetic. Complete and check end-to-end case handoffs before claiming the full case works.

The £900 calculation is a diagnostic starting point. The checked synthetic prospective bridge replaces the historical catastrophe component, adds a separately stipulated prospective allowance, and includes reinsurance cost consistently with the gross or net loss basis. Explain each transition and test against double counting. The historical occurrence does not establish prospective event probabilities.

For the capital illustration, label each input by valuation date, period, gross or net basis and measurement purpose. Historical unpaid claims, future pricing losses and prospective catastrophe scenarios can overlap: reconcile the covered exposures and show the incremental stress before combining any amounts. A scenario and buffer are not a statutory capital calculation.

All example amounts are nominal and undiscounted; settlement timing, inflation, discounting and investment income can change pricing and valuation. Explain those mechanisms and the consequences of the simplification in the primer, without presenting the example as a complete reporting or prudential measurement. Provide exercises with worked solutions that test reconciliation, diagnosis, correction and transfer to different assumptions.
