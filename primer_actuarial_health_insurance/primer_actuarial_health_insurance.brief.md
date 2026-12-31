# Primer Brief: Actuarial Health Insurance

- Issue and milestone: #1007 (planning); related #1008 (integration), #1016 (medical pricing), #1017 (liabilities and monitoring), #1018 (other health products), #1009 (independent audit).
- Brief revision: health-plan-1, in preparation.
- Source revision: no primer source exists; repository baseline `7314bd24bfe976c70e08d64f8973ab0b7d1c76de`.
- Tracked path: `primer_actuarial_health_insurance/primer_actuarial_health_insurance.brief.md`.
- Reader: the project owner, with general technical literacy and no assumed actuarial or healthcare expertise. The issue records the reader and preference for a substantial practical introduction rather than an exam guide.
- Prerequisites: arithmetic and basic comfort with tables; explain probability, rates, exposure, discounting and conditional survival as needed. Familiarity with Python or R helps reproduce examples, but neither is needed to follow the reasoning. The user's actuarial background is not assumed.
- Problem and motivation: healthcare and lost income produce uncertain costs, at different times and for different people. Insurance pools and finances some of those costs, but contract wording, medical practice, behaviour and data delays determine what the insurer actually pays.
- Intended outcome: read a benefit design and policy and claims records; turn them into a defensible estimate and price; interpret emerging claims, liabilities, capital and management decisions; and explain how disability and care products differ.
- Scope: medical expense insurance from contract and exposure to pricing, incurred claims, liabilities, monitoring and decisions; distinct worked income protection, critical illness and long-term care routes; reinsurance, uncertainty, financial reporting and regulatory context, and international differences.
- Exclusions: examination preparation; individual medical, legal, tax or insurance advice; exhaustive jurisdictional rules, full public healthcare finance, complete IFRS 17 or regulatory capital implementation, and statistical or GLM theory already explained elsewhere.
- Proposed dependency-led route: start with a person's medical bill and contractual payment; build the portfolio and data foundations; project benefit cost and price; follow actual claims and their reporting delay into liabilities, management action and risk; then develop long-duration health products and compare reporting perspectives. Reader-facing order below may change after independent review.
- Approximate depth: sufficient to carry each reader action and case through calculation, interpretation, limits and a changed-input challenge. The issue's 20,000–30,000 words is an early comparison, not a target or ceiling.
- Worked examples: a synthetic medical insurer throughout; separate synthetic disability, critical illness and long-term care policies where their triggers and time dynamics cannot be represented by the medical case. Inputs are illustrative, not empirical market estimates.
- Teaching-case contract: `primer_actuarial_health_insurance/case-contract.md`, in preparation.
- Worked-case trace: `maintenance/docs/plans/health-insurance-traces-1007.md`; the detailed trace remains subject to independent review and open-input resolution.
- Core-concept depth matrix: below; initial inventory subject to coverage research and independent review.
- Figures, tables and equations: policy and claim records; benefit payment waterfall; exposures and utilisation; frequency/severity and cost trends; a claims development triangle; pricing bridge and sensitivities; disability state transitions and benefit durations; comparative cash-flow timelines. Every proposed figure must answer a reader question and have an accessible alternative.
- Languages and examples: complete equivalent standalone Python using pandas and R using tidyverse, with readable stages, whitespace and explanatory comments. Embed paired language examples with HTML tabs and no-JavaScript and print access. Pinned containers and example manifests; independent hand, identity or separately derived checks, not language agreement alone.
- Evidence plan: current primary actuarial, regulator and accounting sources for material claims; independently verified synthetic arithmetic; provenance, date, limits and units. Research and current-source verification are in progress.
- Open decisions: none yet escalated to the reader; coverage crosswalk, teaching-case design and independent challenge are in progress. Do not treat this preliminary outline as draft-ready.

## Reader-Facing Outline

1. **Why Health Insurance Exists and What It Pays** — a person, a bill and a policy introduce risk pooling, coverage, exclusions, cost sharing and the role of public provision before any pricing formula.
2. **From Individual Policies to Usable Experience** — policy, member, exposure, claim and payment records; joining and cleaning them; event dates, denominators, incomplete data and selection. This is where individual contracts become portfolio evidence.
3. **Estimating Medical Costs and Setting a Price** — utilisation and unit cost, frequency and severity, mix, trend, expenses and margins. A worked case converts records into a forward-looking premium and tests a changed assumption.
4. **From Claims to Liabilities and Decisions** — incurred versus paid, reporting and settlement delay, a development triangle, uncertainty, monitoring and corrections; distinguish a modelled claims estimate from a prescribed financial reporting liability.
5. **Managing Risk and Financial Results** — volatility, concentration, reinsurance, capital and liquidity; connect premium, claims and expenses to a practical management decision while separating expected costs from adverse scenarios.
6. **Income Protection and Critical Illness** — distinct triggers and benefits, disability incidence, duration, recovery, waiting periods, guarantees, policyholder behaviour, asset-liability timing and lump-sum illness benefits; compare products without treating their different event definitions as interchangeable.
7. **Long-Term Care and Longer Promises** — care-needs states, persistence and duration, benefit and inflation assumptions, discounting and sensitivity; compare it with disability and medical insurance.
8. **Reporting, Regulation and International Context** — compare pricing, financial reporting and solvency purposes; explain simplified IFRS 17 concepts and selected regional differences with dates and sources, without pretending one synthetic number is all three.
9. **Putting the Pieces Together and Further Reading** — return to the case, decisions and limits; annotated sources and routes to further study.

Each top-level boundary represents a reader task or a distinct product decision. Child headings will be developed after the case and coverage review; sections must explain their organising question and avoid isolated fragments.


## Planned Child Headings and Purpose

- **Why Health Insurance Exists and What It Pays:** From a Bill to a Covered Benefit; Pooling, Funding and Public Provision; Reading the Promise. Start with a concrete need, then give the reader the model and contract vocabulary to understand payment.
- **From Individual Policies to Usable Experience:** Policy and Member Records; Claims, Reports and Payments; Exposure and Data Checks; Selection and Changing Mix. Move from individual records to defensible denominators and connect data errors to decisions.
- **Estimating Medical Costs and Setting a Price:** Utilisation and Unit Cost; Benefit Design and Medical Trend; A Renewal Premium; Sparse Data and Sensitivity; Provider Payment and Funding Arrangements. Develop cost mechanics before the price, then challenge the assumptions and compare alternate arrangements.
- **From Claims to Liabilities and Decisions:** Incurred, Reported and Paid; A Frozen Development Triangle; Delay Stress and Later Emergence; Monitoring and Correction. Distinguish the estimate made at the time from information discovered afterwards.
- **Managing Risk and Financial Results:** Gross, Ceded and Retained; Cash, Capital and Timing; Explaining Surplus and Taking Action. Compare different management purposes using reconciled cash flows and explicit limits.
- **Income Protection and Critical Illness:** Disability Onset, Deferral and Recovery; Valuing Dated Disability Benefits; Matching Assets to Longer Promises; Diagnosis, Definitions and Lump Sums; Guarantees, Behaviour and Riders. Give each product its own trigger and calculation before comparisons.
- **Long-Term Care and Longer Promises:** Care Eligibility and States; Transitioning Through Time; Benefits, Inflation and Present Value; Stress and Interpretation. Build a small state model and identify where it stops being realistic.
- **Reporting, Regulation and International Context:** Price, Past Claims, Future Coverage and Capital; A Simplified Financial Reporting Map; Provision and Product Differences. Explain purpose and timing before regional examples and avoid treating the map as a complete accounting calculation.
- **Putting the Pieces Together and Further Reading:** A Decision Revisited; What the Model Cannot Tell You; Annotated Further Reading. Synthesis ties the case together and directs the reader to reliable next sources.

These are provisional, subject to qualitative structure review; a heading must carry a distinct decision or concept, and an introductory paragraph must frame parent sections.

## Route Classification and Teaching Spines

| route_id | tier | spine and handoff |
|---|---|---|
| R1 | primary | Medical benefit design and clean policy, member and claims records; hands exposures and eligible costs to R2. |
| R2 | primary | Project utilisation and cost, construct a premium and test an assumption; hands a baseline to R3. |
| R3 | primary | Follow claims through reporting and payment, estimate unpaid amounts, compare experience with expectations and correct a data or assumption failure; hands results to R4. |
| R4 | primary | Relate pricing, claims and cash flows to risk, reinsurance and a management decision; distinguish uncertainty, capital and liquidity. |
| R5 | alternative | Income protection: trace a disability claim from event and waiting period through projected payments, recovery and an assumption sensitivity. |
| R6 | alternative | Critical illness: apply a named covered-event definition, calculate a lump-sum benefit and expected cost, and investigate non-covered and changed incidence cases. |
| R7 | alternative | Long-term care: trace care-needs states and benefit payments over time, value a bounded simplified promise and test persistence or cost inflation. |
| R8 | primary | Map the medical case to financial reporting and solvency purposes, with a sourced IFRS 17 conceptual illustration and regional comparison; no complete standard calculation claimed. |

## Worked-Case Trace

Detailed per-route inputs, operations, handoffs, modes, checks, boundary and correction are recorded in `maintenance/docs/plans/health-insurance-traces-1007.md`; the initial independent review is complete and specific implementation inputs and claim-level verification remain open. A named route or an illustrative source alone is not evidence that the route teaches its promised action.

## Optional Branches and Unresolved Concepts

Regional comparisons explain how the same insurance need can be met differently; they displace an exhaustive country-by-country catalogue. Full GLM theory is cross-referenced rather than repeated, preserving room for practical assumptions and interpretation. Coverage gaps and scope decisions will be recorded after the independent source crosswalk.

## Review Plan

Review the complete brief independently against practitioner tasks, authoritative outlines, the reader promise and the entire proposed outline; map uncovered actions to stable concept IDs. Check each taught route from input through operation, intermediate results, interpretation, failure and correction. Challenge similar examples for unnecessary duplication and each visual for reader value. Compare representative actual passages in existing primers using the same counting method and discuss a representative teaching slice before broad drafting. Later audit the complete source revision, including unfamiliar challenges and rendered HTML/PDF, independent code checks, language pairing, accessibility and issue acceptance. Distinguish an instruction's existence from observed execution and actual quality.

Planning used the `primer-plan` skill manually; catalogue availability alone is not evidence of automatic activation. Requested Astra/high for bounded source research and teaching-case design, Sol/high for workflow inventory; observed execution model and effort are not independently visible. Escalate unresolved specialist claims to a capable independent reviewer and primary sources; do not infer correctness from model selection.

## First-Draft Reader Checkpoint

- Checkpoint schema: 2
- Subcheck coverage: not-checked | Draft exists; the revision-bound full checkpoint remains incomplete.
- Subcheck reader-depth: not-checked | Draft exists; the revision-bound full checkpoint remains incomplete.
- Subcheck data: not-checked | Draft exists; the revision-bound full checkpoint remains incomplete.
- Subcheck calculations: not-checked | Draft exists; the revision-bound full checkpoint remains incomplete.
- Subcheck code: not-checked | Draft exists; the revision-bound full checkpoint remains incomplete.
- Subcheck standalone: not-checked | Draft exists; the revision-bound full checkpoint remains incomplete.
- Subcheck language-presentation: not-checked | Draft exists; the revision-bound full checkpoint remains incomplete.
- Subcheck figure-coverage: not-checked | Draft exists; the revision-bound full checkpoint remains incomplete.
- Subcheck figure-presentation: not-checked | Draft exists; the revision-bound full checkpoint remains incomplete.
- Subcheck issue-progress: not-checked | Draft exists; the revision-bound full checkpoint remains incomplete.
- Subcheck acceptance-criteria: not-checked | Draft exists; the revision-bound full checkpoint remains incomplete.
- Source revision: not yet available.
- Source path: not yet available.
- Source SHA-256: not yet available.
- Brief SHA-256: not yet available.

| Category | Status | Evidence or rationale |
|---|---|---|
| coverage-depth | not-checked | Draft exists; the revision-bound full checkpoint remains incomplete. |
| practical-data | not-checked | Draft exists; the revision-bound full checkpoint remains incomplete. |
| languages | not-checked | Draft exists; the revision-bound full checkpoint remains incomplete. |
| figures | not-checked | Draft exists; the revision-bound full checkpoint remains incomplete. |
| issues | not-checked | Draft exists; the revision-bound full checkpoint remains incomplete. |

## Post-Draft Teaching-Depth Checkpoint

A draft exists and route reviews were performed against revision 5b0d84d; corrections are in progress and the full revision-bound checkpoint is not complete.

## Core-Concept Depth Matrix

The initial matrix below is provisional. Independent coverage review and route-level traces have been performed; implementation and challenge-case verification remain incomplete; a filled row is not evidence that the planned explanation will work.

| route_id | route tier | concept_id | concept | reader action | mechanism or reasoning | significance | teaching device | worked evidence | interpretation | limitations | downstream use | Evidence/source plan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | primary | H01 | Pooling and provision | Explain what is pooled and who pays | Contributions fund uncertain covered losses; public provision changes residual exposure | A medical bill and insurance payment differ | Household bill and provision comparison | Same service under two funding arrangements | Insurance covers specified costs, not all healthcare | Contract and system dependent | Benefit design | `IFoA` SP1; authoritative public-system sources |
| R1 | primary | H02 | Benefit design | Reconcile allowed charge and payment | Eligibility, deductible, coinsurance and limits apply in contractual order | Benefits control cost and patient burden | Payment waterfall and accumulated deductible | Two services with annual accumulator | Identify member, insurer and excluded amounts | Contracts vary; illustrative order only | Price plan variations | Contract definitions and primary product documents |
| R1 | primary | H03 | Policy and exposure records | Build member-months including non-claimants | Enrolment dates define time at risk independently of claims | Claims-only denominators bias rates | Synthetic policy and enrolment tables | Partial months and zero users | Explain the denominator and units | Incomplete coverage dates require investigation | Utilisation and pricing | Actuarial data guidance; hand reconciliation |
| R1 | primary | H04 | Claims data and timing | Join service, report and payment records without duplication | Event dates, instalments and reversals represent different stages | Leakage and duplicates distort trends | Dated ledger and cut-off exercise | Reported and paid snapshots | Separate known and unseen claims | Data latency and coding differences | Development and monitoring | ASOP 5 and independently reconciled ledger |
| R1 | primary | H05 | Selection and underwriting | Explain who enters and remains covered | Benefit choices, underwriting, selection and lapse alter composition | Past experience may not match renewal | Cohort comparison and counterexample | Group mix changes | Distinguish composition from underlying risk | Legal constraints differ | Pricing and fairness | `IFoA` SP1; regulator sources |
| R2 | primary | H06 | Utilisation and unit cost | Calculate covered cost per exposure | Frequency times cost, applied by service and segment | Volume and price respond differently | Table and cost decomposition | Visits and admissions | Attribute drivers without confusing correlation with cause | Small samples and changing mix | Renewal projection | `IFoA` SP1; independent arithmetic |
| R2 | primary | H07 | Trend and benefit leverage | Project cost after inflation and contract terms | Trend changes allowed amounts and fixed deductibles change insurer share nonlinearly | Medical inflation is not always claim inflation | Benefit waterfall before and after trend | Fixed-excess renewal | Explain why insurer cost moves differently | Stipulated trend is not forecast evidence | Pricing sensitivity | `IFoA` SP1 and hand checks |
| R2 | primary | H08 | Premium and funding | Derive a premium with fixed and premium-linked expenses | Premium finances expected benefit, fixed costs and percentage loads | Percentage load requires solving an equation | Pricing bridge | Medical renewal premium | Explain each component and profit assumption | Tax, commission and margins vary | Pricing decision | SOA GH101; algebraic benchmark |
| R2 | primary | H09 | Credibility and uncertainty | Combine or compare small-group experience and a reference | Sampling variation and bias differ; weights are assumption-dependent | Tiny samples are unstable | Sensitivity and counterexample | Small group compared with a reference | Explain what a weight does and does not correct | No universal weight or causal claim | Assumption selection | `IFoA` SP1; appropriate credibility source |
| R3 | primary | H10 | Incurred, reported and paid | Reconcile payment, known outstanding and unreported claims | Different dates and stages determine observed amounts | Cash paid is not total cost | Dated claims ledger | Frozen valuation snapshot | Separate flows and stocks | Estimates and case reserves depend on definitions | Claims liability estimation | ASOP 5; ledger identities |
| R3 | primary | H11 | Development and unpaid claims | Estimate ultimate and unpaid amounts | Completion factors extrapolate incomplete periods on an explicit basis | Reporting delay creates hidden liabilities | Development triangle | Mature history and immature months | Show expected ultimate less paid | Delay shifts or sparse data invalidate factors | Monitoring and reporting | ASOP 5; independent factor calculations |
| R3 | primary | H12 | Experience and correction | Investigate actual against expected | Mix, trend, timing and data quality can produce the same ratio | A deterioration signal is not its cause | Frozen forecast, delay stress and later emergence | Case backlog and correction | Explain management action and remaining uncertainty | Later observations cannot inform earlier prediction | Reset assumptions and reserves | ASOP 5; frozen snapshot checks |
| R4 | primary | H13 | Reinsurance | Reconcile gross, ceded and retained outcomes | Treaty terms allocate covered losses and introduce recovery risk | Risk transfer has a cost and counterparty | Threshold or quota-share comparison | Two claim sizes and recovery | Identify retained tail and recoverable | Simplified treaty and timing | Risk decisions | IAIS guidance; independent identities |
| R4 | primary | H14 | Risk, capital and liquidity | Compare adverse outcomes and available resources | Expected cost, risk capital and cash availability address different questions | Solvent projections may still face cash stress | Stress and cash timeline | Delayed recovery scenario | Identify a management response | Not a regulatory capital calculation | Management and solvency | IAIS risk guidance; reconciled scenario |
| R4 | primary | H15 | Governance and fairness | Explain assumptions and consequences of pricing or benefits | Data quality, selection, regulation and incentives shape decisions | Aggregate averages can hide unequal outcomes | Segment comparison | Changed mix and sparse subgroup | Distinguish observed differences and normative choices | Legal rules and causal claims need care | Communicate uncertainty | `IFoA` SP1; dated regulator sources |
| R5 | alternative | H16 | Disability benefit and duration | Calculate dated benefits from onset to recovery or death | Deferral and conditional continuance determine eligibility at each date | Incidence alone does not determine cost | State timeline and duration table | Synthetic disability cohort | Contrast value per onset and per exposed life | Definitions, censoring and competing exits | Price and monitor protection | SOA disability study; independent exit-path sum |
| R6 | alternative | H17 | Critical illness | Determine whether and when a lump sum is payable | Covered definition, exclusions and survival condition govern events | Diagnosis is not synonymous with payment | Eligibility decision table | Candidate diagnoses and payable cases | Explain accelerated versus additional benefits | Wording and jurisdiction vary | Estimate benefit cost | ABI definitions; independent disjoint path count |
| R7 | alternative | H18 | Care needs and long duration | Project state occupancy and care payments | Transitions, recovery, death, inflation and caps determine dated cost | Small long-term assumption changes compound | State diagram and occupancy table | Independent, care and death states | Explain discounted value and sensitivity | Toy transition model is not a forecast | Product design and liability | SOA LTC caveats; enumerated paths |
| R8 | primary | H19 | Reporting perspectives | Distinguish price, unpaid estimate, accounting liability and capital | Different purposes, measurement bases and timing answer different questions | Identical labels can conceal incompatible values | Case-based mapping and comparison | Case cash-flow categories | State what each number does and does not represent | No full IFRS 17 or solvency implementation | Read insurer reports | IFRS 17 standard and regulator primary sources |
| R8 | primary | H20 | International context | Explain a material difference in provision or regulation | Public coverage and local rules alter residual benefits and funding | Product designs are not universally transferable | Dated comparison | Comparable service in selected systems | Identify relevant contract and jurisdiction | Avoid exhaustive or static rule catalogue | Interpret real products | Current official health and regulatory sources |
| R1 | primary | H21 | Insurance and employer funding | Compare insured and self-funded benefits | The employer or insurer bears claims risk subject to contractual protection | An administrator is not necessarily the risk carrier | Cash and risk flow comparison | Employer stop-loss and insurer reinsurance | Identify risk bearer and counterparty | Definitions and regulations vary | Design and risk transfer | SOA GH101; current official sources |
| R2 | primary | H22 | Provider payment and incentives | Compare fee-for-service and a prospective payment | Payment method changes the exposure to utilisation and unit cost | A frequency times fee model cannot explain every arrangement | Contrasting provider agreements | Same treatment under two payment bases | Explain incentives without asserting provider behaviour | Quality and risk adjustment need evidence | Cost projection | `IFoA` SP1; health-system primary sources |

| R5 | alternative | H23 | Asset and liability timing | Compare asset receipts with health benefit outgo over time | Term and uncertainty of payments determine mismatch and liquidity exposure | Short medical liabilities and long disability promises require different assets | Dated cash-flow comparison | Synthetic short and long benefit streams with one interest stress | Explain a potential matching decision | Illustrative assets omit credit and optionality | Investment and capital | `IFoA` SP1 section 3.5; independently reconciled cash flows |
| R5 | alternative | H24 | Guarantees and policyholder behaviour | Explain how a guaranteed premium or renewable benefit changes risk | Guaranteed terms and selective retention change future cash flows | Long-term promises may constrain repricing | Contrasting scenarios | Same disability policy with and without a renewal guarantee | Explain insurer exposure and policyholder choice | Simplified behaviour is not a fitted model | Product design and stress | `IFoA` SP1 sections 3–4; primary product terms |
| R4 | primary | H25 | Experience and surplus | Reconcile expected and actual underwriting results | Claims and expense deviations feed a surplus bridge at fixed exposure | A ratio alone does not explain profitability | Reconciled bridge | Medical case expected and observed components | Identify the two drivers at fixed exposure and avoid treating income as distributable profit | Not a complete embedded-value or accounting analysis | Management action | `IFoA` SP1 section 5; independently checked bridge |

## Preliminary Route Handoffs and Transfer Challenges

These routes are planned, not implemented; selected arithmetic was independently checked. Quantitative stages are intended to be executable in both languages; interpretation and regulatory mapping are illustrative. Manifest stems are proposed in the detailed traces; complete independent benchmarks remain to be implemented.

| route_id | Inputs and transformation | Intermediate result and reader operation | Interpretation, boundary and correction |
|---|---|---|---|
| R1 | Enrolment, service and plan records; calculate coverage time and payment per service. | Member-month and insurer-paid tables feed R2; change a partial-year member or deductible. | Separate allowed and excluded amounts; investigate missing coverage and recalculate. |
| R2 | R1 exposure and cost by service and segment; apply stipulated mix, utilisation and cost trends. | Project claims and solve a premium including fixed and percentage expenses; change one assumption. | Decompose drivers; a small synthetic portfolio is not an empirically credible market tariff. |
| R3 | Frozen reported and paid records, R2 projected baseline and mature historical patterns. | Derive development factors, ultimate and unpaid amounts; compare baseline and specified delay stress. | Explain the gap between a delay assumption and actual later emergence; correct the assumption or records and recalculate without hindsight. |
| R4 | R2 premiums and R3 claims, synthetic treaty, expense and cash assumptions. | Reconcile gross, ceded and retained cash by date and compare a stress with available resources. | Choose and justify a management action; distinguish a shortfall of cash from a prescribed capital measure, then test delayed reinsurance recovery. The case contract proposes facility and recovery dates; independent validation and full treaty terms remain open. |
| R5 | Onsets, duration counts, deferred period, benefit and discount rate. | Build survival to each payment date, calculate payments and value per onset and exposed life. | Explain conditional survival, censoring and competing exits; correct an open spell incorrectly treated as recovered. |
| R6 | Candidate first diagnoses, covered definitions, survival clause and benefit. | Classify payable events and calculate a dated expected cost; compare accelerated and additional cover. | A diagnosis or report is not necessarily a payable event; correct a duplicate or pending claim and re-evaluate. |
| R7 | Independent, care and death transitions; care eligibility, benefits, cap and discount rate. | Project occupancy and dated payments, then change recovery or inflation. | Explain state and rate sensitivity; reject a transition row that does not sum to one and recompute. |
| R8 | R2 price, R3 unpaid estimate and R4 stress and cash flows, plus sourced reporting concepts. | Classify future service, incurred claims and capital by purpose, then correct a deliberately mislabelled amount. | Explain why accounting measurement is not simply price or regulatory capital; source each claim and avoid presenting the mapping as a full IFRS 17 calculation. The case contract proposes a dated classification exercise; applicability and measurement claims remain to be verified. |

## Preliminary Planning Evidence

The coordinator inspected the [2027 Institute and Faculty of Actuaries health and care outline](https://actuaries.org.uk/media/jyal0gah/sp1-health-and-care-principles-syllabus-2027.pdf), which identifies product design, risk, valuation and monitoring as topic areas, and the [US ASOP 5](https://www.actuarialstandardsboard.org/asops/incurred-health-and-disability-claims_186/), which identifies distinctions including exposure, valuation date and claims development. These are comparison sources, not a curriculum requirement or a universal jurisdictional standard. The [IFRS 17 overview](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/) was opened as a source lead; individual technical claims and adoption by jurisdiction remain unchecked. Delegated source findings and their limits are recorded in `maintenance/docs/plans/health-insurance-sources-1007.md`.

A calculator check of the proposed medical case independently recomputed 52,800 historical covered cost, 44 per member-month, 5,799.20 projected monthly claims and 71.102222... premium per member-month under the stipulated inputs. Using the stipulated paid amounts, historical completion and stress scenario yielded baseline unpaid 1,206.20 and stressed unpaid approximately 3,317.56. These isolated arithmetic checks do not establish that the ledger, source data, code, methodology or all scenario assumptions are complete or correct.

An independent preliminary plan review identified an ambiguous March payment convention and missing route-specific R4 and R8 exercises. The case now separates slow payment and late reporting; a reviewer independently reconciled the proposed R4 and R8 numerical inputs; accounting and regional interpretation still require source-backed verification. The reviewer rechecked the corrected dependency and censoring findings, but implemented teaching and examples do not yet exist.

Independent arithmetic on the proposed longer-term inputs gives approximately 1,271.98 per income-protection onset and 25.44 per exposed life, 128.57 per critical-illness entrant, and 7,104.24 per long-term care entrant. These are preliminary calculations from stated inputs, not verified implementations or independent actuarial assumptions. The reviewer also computed first-quarter expected medical cost of 17,397.60 under a uniform renewal assumption; baseline and delay-scenario estimates imply actual-to-expected ratios of approximately 89.65% and 101.79%. The reversal motivates investigation before a pricing change, not a conclusion that one estimate is correct.

## Visual Decisions and Reader Questions

| Proposed figure | Question answered | Planned data and alternative | Decision and limit |
|---|---|---|---|
| Medical payment waterfall | How does an allowed charge become an insurer payment and a member share? | Contract example, matching table and prose. | Plot if it clarifies the order; distinguish written-off charges from covered cost. |
| Utilisation and cost decomposition | Did mix, use or service cost move the projected claim? | Medical exposure and service table with a numerical bridge. | Plot service and group contributions; explain that attribution is not causal. |
| Claims run-off and delay | How does known experience change with development age and reporting assumptions? | Frozen triangle, baseline and delay stress with accessible table. | Plot cumulative paid and projected outcomes; disclose that the most recent points are estimated. |
| Risk cash timeline | When do claim payments and reinsurance recoveries fall due? | Dated risk scenario and cash balance table. | Use a timeline because totals alone conceal liquidity; label dates and treaty assumptions. |
| Disability continuance | Why does a deferred benefit depend on duration? | Duration counts and benefit schedule with text and table. | Plot proportion disabled and payment start; distinguish censoring and assumed rates. |
| Care states and occupancy | How can recovery, care and death change projected payments? | Transition table, state diagram and annual occupancy. | Pair diagram and table; the toy states are not empirical forecasts. |
| Reporting purposes | Which inputs support pricing, past claims, future coverage and capital? | Case map and explicit definitions. | Use a comparison table if it is clearer than a diagram; never imply equality between bases. |

Review actual rendered figures, not merely this plan; provide alt text and a tabular or textual equivalent and use the case data. The choice of plot is provisional until the teaching slice and data are implemented.

## Planning Scope Decisions

- **Operational and concentration risks:** expand the main medical risk route to explain claims backlogs, provider dependency, fraud and a common shock using case-based comparisons. Work through the backlog and a correlated-loss pooling example; treat the other risks as supported interpretation and management context rather than promise a separate enterprise risk model.
- **Experience monitoring:** expand the medical case's claim, exposure and expense bridge and compare the questions posed by morbidity, mortality, lapse, investment and expense monitoring for the longer-term products. Illustrate disability duration directly; do not imply that one actual-to-expected ratio explains every source of surplus.
- **Depth and length:** the medical policy-to-decision case and its data, worked code and visual interpretation carry the main route; the three longer-term products each need a complete smaller worked spine, not a few definitions. The current issue's rough 20,000–30,000 prose-word range remains a planning estimate after this outline, not a ceiling or a criterion that overrides coverage. Comparable passages and the independently checked teaching slice are recorded in the source map; reader feedback was requested and has not yet been received.
- **Accounting and regional limits:** use dated, sourced explanatory comparisons and the separate stipulated classification exercise; do not imply completion of IFRS 17 measurement, statutory reporting, or comprehensive public-system coverage. Verify each claim and jurisdiction before publication.
- **Planning versus execution:** independent reviewers checked the proposed numerical cases and identified and corrected dependency and handoff gaps. Numerical scripts, record generators, scenario sensitivities, claim-level citations, the whole-reader checkpoint and rendered outputs remain unimplemented and unchecked. Drafting was authorised directly by the user; the planning issue alone would not have authorised it.
