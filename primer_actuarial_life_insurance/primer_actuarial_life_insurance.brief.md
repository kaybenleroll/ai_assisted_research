# Primer brief: actuarial life insurance

- Issue and milestone: #1001, planning trial.
- Brief revision: life-plan-1; base commit d3fdf82.
- Tracked path: `primer_actuarial_life_insurance/primer_actuarial_life_insurance.brief.md`.
- Reader: repository owner; general technical literacy, no assumed actuarial training.
- Prerequisites: general technical literacy; introduce the algebra, elementary probability, discounted cash flow, survival notation and conditional expectation needed for the examples inline. Python and R familiarity helps reproduce examples, but neither is needed to follow calculations.
- Problem: promises contingent on survival extend over decades; pricing and financing them require consistent probabilities, timing and economic assumptions.
- Outcome: construct and interpret a small policy model, explain its pricing and reserve movements, and distinguish economic, accounting and regulatory perspectives.
- Scope: survival and mortality, cash flows, premiums, reserves, annuities, assumptions, investments, guarantees, reinsurance, IFRS 17 and regional differences. Exclude product-specific advice, complete accounting implementation and professional qualification syllabus.
- Depth: derive the central calculations and explain their decisions and limits; rough 18,000–25,000 words, not a cap. Calibration against actual teaching passages remains outstanding.
- Case contract: `primer_actuarial_life_insurance/case-contract.md`. Synthetic inputs are pedagogical, not market observations.

- Source revision: 00c811b4a2f405bedcbbc5a4370b00674b72ee8f
- Problem and motivation: Long-term life insurance promises require consistent event, timing and economic assumptions.
- Intended outcome: Construct and interpret a small policy model and distinguish pricing, accounting and regulatory perspectives.
- Exclusions: Product-specific advice, complete accounting implementation and professional qualification syllabus.
- Proposed dependency-led route: Survival, cash flows, premiums and reserves, annuities, risk management, then reporting.
- Teaching-case contract: primer_actuarial_life_insurance/case-contract.md
- Core-concept depth matrix: Core-concept depth matrix and additional core-concept matrix below.
- Route classification and teaching spines: Routes and trace below; R1–R6 primary and R7 reference-only.

## Reader-facing outline

1. **The promise and its model**: contract events and timing; conditional survival and mortality. This boundary establishes the random events before valuation.
2. **From lives to cash flows**: life tables, cohorts, discounting and expected present value. Siblings connect a probability model to a monetary model.
3. **Price and reserve**: equivalence premium, expense and profit loading; prospective and retrospective reserves and movement. Pricing precedes the liability remaining after issue.
4. **Annuities and options**: survival-contingent income, guarantees and policyholder behaviour. These extend the same cash-flow model and expose limitations of deterministic assumptions.
5. **Managing the promise**: investments, asset-liability mismatch, reinsurance and assumption sensitivity. Each changes risk rather than the underlying promise.
6. **Reporting and context**: IFRS 17 measurement concepts and selected regional differences; reconcile reporting perspectives without equating reserve definitions. This is separate because accounting and regulation have distinct purposes.

## Routes and trace

| route_id | tier | spine and case handoff |
|---|---|---|
| R1 | primary | Survival model: construct conditional probabilities from illustrative annual mortality, calculate survivors and death probabilities, interpret selection and table limits; hands probabilities to R2. |
| R2 | primary | Value benefits and premiums using R1 probabilities and discount factors; solve equivalence premium; interpret sensitivity and timing boundary; hands cash-flow schedule to R3. |
| R3 | primary | Revalue remaining case cash flows prospectively and reconcile reserve movement; test changed mortality and revisit assumptions; model reserve is not an accounting liability. |
| R4 | primary | Extend cohort to survival annuity and guaranteed benefit; compare baseline and stressed scenarios, explain option and behaviour limits; hand changed liabilities to R5. |
| R5 | primary | Compare asset and liability cash flows and quota-share reinsurance on case; interpret retained exposure and counterparty risk; hand assumptions to R6. |
| R6 | primary | Map case cash flows and risk adjustment conceptually into IFRS 17 building blocks; compare regional regulatory perspectives with cited sources. Illustrative mapping is not an IFRS 17 calculation or jurisdictional advice. |

Each route uses the case stages in the contract; planned evidence is illustrative except reproducible calculations, which will be executable. No empirical measurements are claimed.

## Core-concept depth matrix

| route_id | route tier | concept_id | concept | reader action | mechanism or reasoning | significance | teaching device | worked evidence | interpretation | limitations | downstream use | Evidence/source plan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | primary | C1 | Mortality and survival | Calculate survival and death probabilities | Conditional annual probabilities multiply | Time and selection matter | Cohort table | Synthetic 10-year cohort | Expected counts differ from individual outcome | Constant assumptions are illustrative | Cash flows | Verify notation against actuarial textbook |
| R2 | primary | C2 | Present value and premium | Solve level premium | Discount probability-weighted benefits and premiums | Timing determines price | Cash-flow table | Term assurance example | Equivalence is a model price | Expenses and capital need additions | Reserve | Compare each implementation against a separately derived hand or analytic benchmark |
| R3 | primary | C3 | Reserves | Calculate prospective reserve and reconcile movement | Future benefits less future premiums | Liability changes with time | Roll-forward | Same policy year five | Reserve is conditional on survival | Basis and timing affect result | Sensitivity and reporting | Actuarial reference and independent calculation |
| R4 | primary | C4 | Annuities and guarantees | Value survival income and compare guarantee | Payments depend on survival and contract terms | Longevity and options change exposure | Scenario comparison | Same cohort annuity | Higher longevity raises income cost | Deterministic stress is not option valuation | Asset matching | Actuarial reference and reproducible table |
| R5 | primary | C5 | Assets and reinsurance | Compare mismatch and retained cash flows | Timing and risk transfer alter exposures | Assets and liabilities interact | Cash-flow comparison | Quota share and asset schedule | Transfer reduces retained risk for a cost | Counterparty and basis risk remain | Reporting | Verify with primary regulatory and reinsurance sources |
| R6 | primary | C6 | IFRS 17 and regions | Explain distinct measurement and regulation purposes | Fulfilment cash flows, risk adjustment and contractual service margin interact | Accounting is not pricing or solvency | Mapping and comparison | Case cash-flow mapping | No numerical IFRS result claimed | Regional rules and dates vary | Interpret reports | IFRS Foundation and current regulators; verify dates and jurisdiction |
| R1 | primary | C7 | Product design | Compare death, survival and income products | Contract triggers and duration determine payment | Different needs create different exposures | Timeline comparison | Term assurance versus annuity | Identify whose risk is transferred | Simplified terms omit charges | Construct cash flows | IFoA SP2 products verified as scope lead; product detail planned |
| R1 | primary | C8 | Conditional probability and exposure | Calculate conditional and unconditional death probabilities | Survival to a period changes its denominator | Wrong denominators misstate rates | Cohort table | First two years of case | Expected lives are not observed lives | Selection and missing records matter | Project in-force policies | Probability reference planned |
| R1 | primary | C9 | Competing decrements | Calculate deaths and lapses from in-force lives | Mutually exclusive year-end events partition exposure | Lapses change future premium and benefit exposures | Competing-event table | One percent death and two percent lapse | Separate event-specific and total exit probabilities | Other decrement conventions require conversion | Price revised schedule | Decrement reference planned |
| R1 | primary | C10 | Data and experience | Compare observed and expected mortality | Exposure and event counts determine actual-to-expected ratio | Experience informs assumptions | Data-quality counterexample | Synthetic missing deaths and exposures | A discrepancy prompts investigation, not automatic refitting | Small samples and selection limit inference | Update and stress assumptions | IFoA SP2 monitoring verified as scope lead; data guidance planned |
| R2 | primary | C11 | Interest and discounting | Discount a future benefit | Compound interest reverses to a present value | Payment timing changes cost | Cash-flow timeline | One-year benefit at three percent | Present value is basis dependent | Fixed rates omit yield curve uncertainty | Value all expected flows | Interest reference and independent arithmetic planned |
| R2 | primary | C12 | Gross premium | Add expense and profit assumptions to net premium | Additional outflows and target margins alter equivalence | Net premium is not commercial price | Pricing reconciliation | Per-policy expense and margin stress | Separate assumptions from realised profit | Simplified loading excludes capital and tax | Construct reserve inputs | Pricing reference planned |
| R3 | primary | C13 | Reserve movement | Reconcile reserve across one year | Premium, interest, deaths and closing liabilities must share timing and basis | Movement tests model consistency | Roll-forward and counterexample | Year-four to year-five case | Differences expose assumptions or errors | Prospective and retrospective agreement requires consistent basis | Assess experience and capital | Independent calculations and actuarial reference planned |
| R4 | primary | C14 | Options and behaviour | Explain a guaranteed payment and the effect of a guarantee | Payments continue under stated guarantee while policyholder behaviour can change exposure | Options can create asymmetric risk | Scenario comparison | Five-year certain annuity | Guarantee increases or preserves expected payments | Deterministic stress is not stochastic option valuation | Assess assets and capital | IFoA SP2 option topic verified as scope lead; technical reference planned |
| R5 | primary | C15 | Capital and adverse experience | Compare stressed losses with available resources | Adverse deviation can exceed expected liabilities | Capital absorbs unexpected loss | Stress table | Mortality and recovery stress | Funding gap is an illustrative risk measure | Not a prescribed regulatory capital calculation | Compare solvency purposes | Regulatory sources planned |
| R5 | primary | C16 | Reinsurance | Reconcile gross, ceded and retained cash flows | Quota share allocates benefits and premiums | Risk transfer changes exposure and introduces counterparty risk | Treaty table and shortfall | Forty percent quota share and recovery failure | Retained cost rises on shortfall | Actual terms and timing control recovery | Risk and reporting | Treaty and regulator references planned |
| R6 | primary | C17 | Risk adjustment | Explain compensation for non-financial uncertainty | Uncertain cash flows require a separate adjustment in the measurement framework | Expected value alone omits uncertainty | Qualitative mapping | Case mortality uncertainty | Adjustment reflects uncertainty rather than expected claims | No numerical method or estimate asserted | Interpret fulfilment cash flows | IFRS 17 primary standard technical verification planned |
| R6 | primary | C18 | Regional frameworks | Compare financial reporting and solvency purposes | Different legal frameworks specify different measures | A single number cannot answer every reporting question | Dated jurisdiction comparison | Case mapped to accounting and selected regulatory purposes | Different results may reflect different objectives | Rules and adoption change by jurisdiction | Interpret reports | IFRS page verified as source lead; regulator and jurisdiction claims planned |
| R6 | primary | C19 | Service margin and losses | Explain unearned profit and loss-making contracts | Service margin and recognition rules affect timing of earnings | Pricing profit is not immediate reported profit | Conceptual mapping | Case cash flows and illustrative margin | Distinguish future service from recognised result | No complete accounting calculation asserted | Interpret financial statements | IFRS 17 primary standard technical verification planned |
| R7 | reference-only | C20 | Specialist risk-adjustment methods | Locate further authoritative methods | Methods translate uncertainty into an adjustment using additional choices | Different approaches can yield different results | Referenced comparison | Named method references planned | Method choice needs evidence and judgement | Reference only; no applied calculation promised | Further specialist study | IFRS primary text and authoritative implementation guidance planned |

## Figures, examples and verification

Plan cohort survival curve, cash-flow timeline, reserve roll-forward, asset-liability mismatch and IFRS 17 building-block diagram. Python and R implement the same complete examples with labelled paired HTML presentation; both remain visible without JavaScript and in print. Check numerical agreement, edge cases and units. Verify current primary accounting and regulatory sources before writing; distinguish effective dates and jurisdictions. Review the rendered HTML and PDF, equations, accessible figures, links, paired examples and print behaviour. The curriculum and IFRS landing pages identified below were opened; technical accounting and regulatory claims remain unverified. No example has yet been executed.

## Review and decisions

Optional regional detail is confined to a sourced comparison; it displaces exhaustive jurisdictional rules, preserving the main teaching spine. Expand each concept above into mechanism, worked operation, interpretation and failure; reject catalogue-only treatment. Independently inventory all reader actions against issue and brief, test unfamiliar cases, and record gaps and source revision in the audit. Compare teaching depth with existing primer passages and seek feedback on a representative slice before broad drafting. Post-draft trace, reader checkpoint, source revision and audit remain not checked. Draft readiness is provisional: source claims, comparator calibration and route-by-route detailed trace still require review; no published draft is authorised by this planning artefact alone.

## Calibration and source leads

The general insurance brief's recorded finding (lines 469–479 at base revision) is that topic labels and identities failed to teach novice probability. Therefore introduce mortality, survival, interest, lapse and competing decrements with explicit inputs, operations, intermediate quantities, answers, interpretation, failure, correction and limits before pricing; include unfamiliar transfer questions. Benchmark calculations independently and provide idiomatic standalone Python and R examples, with rendered language pairing checked. The comparator passage was inspected in this worktree; it records a historical finding and does not establish a current life-primer result.

Source leads reported by the coordinating session on 18 December 2026: [IFoA life insurance curriculum](https://actuaries.org.uk/qualify/curriculum/life-insurance/), [SOA ILA 101 syllabus](https://www.soa.org/globalassets/assets/files/edu/2026/ila-101/2026-2027-ila-101-syllabus.pdf), [Australian life insurance applications](https://www.actuaries.asn.au/learning/microcredentials/life-insurance-applications), and [IFRS 17](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/). The IFoA 2027 syllabus and SOA syllabus were opened and mapped below; the Australian page and IFRS landing page were opened as leads. Specific technical and jurisdictional claims remain to be verified; no complete syllabus coverage is claimed.

## Detailed case handoffs and transfer tests

All quantities below are synthetic and planned, not yet independently checked. Each transformation and calculation is planned in standalone Python and R, with hand benchmarks independently checked. Illustrative interpretation accompanies each result.

| route_id | Inputs → operation → intermediate → answer → interpretation → failure/correction → boundary |
|---|---|
| R1 | 1,000 entrants, annual conditional mortality 0.01 and zero lapse → multiply by 0.99 annually → 990 in force after year 1, 980.1 after year 2; 10 and 9.9 expected deaths → distinguish expected fractional counts from realised individuals → adding 0.02 lapse as a competing year-end event gives 970 in force, not 990; recompute death and survival → illustrative constant rates and stipulated mutually exclusive events are not fitted data. Transfer: determine year-two expected deaths for 500 entrants at mortality 0.02 and lapse 0.03. |
| R2 | R1 probabilities, £100,000 benefit, 3% annual effective interest → weight each year-end death benefit by probability and discount factor; weight each advance premium by start-of-year survival and discount → sum ten terms → solve premium as benefit EPV divided by premium annuity EPV → price depends on timing → correct a year-end premium assumption and recompute → excludes expenses, profit and capital. Transfer: change death benefit timing or rate and explain direction. |
| R3 | R2 premium and year-five conditional survivors → project remaining benefit and premiums conditional on survival at time five → discounted future net flows → prospective reserve immediately before premium → reconcile one-year movement using interest, premium and expected deaths → change mortality and recompute on a consistent basis → retrospective reconciliation requires matching assumptions and timing. Transfer: detect an omitted premium in a year-four roll-forward. |
| R4 | R1 survival and annual £10,000 income for ten years in arrears → multiply payments by survival and discount → annuity EPV → compare higher longevity and five-year certain payments → guarantee protects beneficiaries and changes cost → correct omission of payments after death within guarantee period → no stochastic option value claimed. A separate surrender option compares £500 immediate cash with £600 then £400 continuation value, changing the exercise decision and resulting cash flows. Transfer: compare a three-year guarantee with no guarantee and reassess exercise under a new continuation value. |
| R5 | R2 liability schedule, 40% quota share with proportional premium and benefit, and £8 million initial cohort assets earning 3% → allocate gross flows into ceded and retained amounts → compare asset inflows with retained expected outflows → identify funding gap and counterparty exposure → stress 20% shortfall in ceded recovery and recompute retained outgo → expected cash-flow matching does not remove tail, liquidity or basis risk. Transfer: change ceded fraction and explain effect. |
| R6 | R2 projected cash flows plus illustrative non-financial risk adjustment and service margin → map to fulfilment cash flows and explain subsequent service release qualitatively → compare pricing basis, financial reporting and solvency purpose → identify why same policy has different measures → correct an attempt to equate net premium reserve with IFRS liability → no numerical IFRS 17 or jurisdiction-specific capital calculation implied. Transfer: identify what extra data and judgements are needed for accounting. |

## Additional core-concept matrix

C1–C6 above are retained as broad anchor IDs. C7–C20 are separate observable actions; all IDs remain stable. Numerical case results throughout this brief are unverified planning targets.

The C7–C20 rows appear in the core-concept depth matrix above.

R7 is reference-only: specialist methods are demoted because full implementation would displace the core cash-flow spine. IFRS risk-adjustment concepts remain primary under C17.

## Verified curriculum context and calibration

Opened 18 December 2026: [IFoA SP2 2027 syllabus](https://actuaries.org.uk/media/v0begfzt/sp2-life-insurance-principles-syllabus-2027.pdf), April 2026, covers products, design, risk management, models and valuation, and experience monitoring. R1/R4 map to products; R2/R3 to valuation; R5 to risk; C10 to monitoring. [SOA ILA 101 syllabus](https://www.soa.org/globalassets/assets/files/edu/2026/ila-101/2026-2027-ila-101-syllabus.pdf) identifies life and annuity product design and pricing. Neither mapping claims complete syllabus coverage. [IFRS 17 standard page](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/) is a primary starting point; individual technical claims and regional rules remain to be verified against current authoritative texts.

At base revision, general-insurance brief line 471 identifies information-theory lines 52–92 and GLM lines 184–218 as comparator passages developing probability into worked reasoning; its line 473 identifies the need for elementary probability before aggregate identities. This calibration points to a representative life-contingency slice from conditional probability through a numerical premium and interpretive boundary, followed by reader feedback. A representative slice exists as supporting local trial evidence, not a durable source; it was independently reviewed and revised, its Python and R examples run, and a bounded render performed. Sample Chromium checks passed for R selection, ArrowLeft return, and both blocks with JavaScript off; other keys, screen reader, full print and HTML visual checks remain untested. These results apply only to the sample, not the future primer. This does not establish the depth of a complete primer.

## Planning review: remaining gaps and execution evidence

The route traces above are planned, not observed. For R1–R5 the input table, transformation, intermediate schedule, operation, corrected scenario and numerical result are **executable** in each language, checked against separately derived hand or analytic targets. Interpretation, failure diagnosis and limitations are **illustrative**, with worked tables and explanatory prose as planned evidence. For R6 every stage is **illustrative**: use a case mapping and a worked comparison of purposes, verified against the cited standard and jurisdictional authorities; no executable accounting measurement is promised. R7 is reference-only and supplies pointers to specialist methods rather than an applied case.

The following review findings are addressed in the specification below where possible; independent verification and the stated evidence remain outstanding:

- **Timing and case coherence:** independently review the specified premium and reserve timing, conditional cash flows and R3 roll-forward, and reconcile the R5 asset ledger before treating results as evidence.
- **Case connections:** independently check the specified C10 experience correction, C12 gross premium and C15 adverse-loss comparison and their handoffs.
- **Source and region:** choose jurisdictions and dated primary regulators, verify individual IFRS and regional claims, and map their limits. An opened landing page does not verify a technical proposition.
- **Visual and calculation evidence:** specify numerical benchmarks and concrete rendered and accessibility checks for each planned figure. Independently derive benchmarks before running either language.
- **Outline review:** assess whether the child headings and grouping specified below give each route and concept enough explanatory space.
- **Calibration:** the comparator identifies the desired reasoning progression, but the separate teaching slice was independently reviewed and revised, its Python and R examples run, and a bounded render performed; sample Chromium checks passed for R selection, ArrowLeft return, and both blocks with JavaScript off; other keys, screen reader, full print and HTML visual checks remain untested. These results apply only to the sample, not the future primer. Route teaching quality and the full source inventory remain unassessed.

## Case specification for implementation

At time 0, 1,000 identical policies enter; all figures are per policy unless identified as cohort totals. Each year begins with a premium and £20 expense while the policy is in force. Annual mortality 0.01 and lapse 0.02 are stipulated mutually exclusive probabilities conditional on being in force at the start; death and lapse are settled at year end, death benefit £100,000, no surrender benefit. The ten-year base price uses lapse zero to isolate survival; the competing-decrement variant uses lapse 0.02. Discount and accumulation use 3% effective annually. Solve the gross premium by equating present values of benefits, expenses and a stipulated £10 annual profit allowance while in force. The allowance is a simple cash-flow target, not return on capital. All numerical outcomes are planned and unverified.

For reserve timing let V_t be the prospective value immediately **before** the premium at time t, conditional on being in force, with V_10 = 0. For t = 0,…,9, on a fixed basis: V_t = benefit × q/(1+i) + p V_(t+1)/(1+i) − premium + expense, with p = 1 − q − lapse. The £10 profit allowance is excluded from this illustrative best-estimate reserve; therefore the premium basis and reserve basis differ and V_0 need not be zero. Show an alternative matched-basis reconciliation with allowance included before comparing bases. At the final boundary no premium is paid. A year-end roll-forward multiplies the opening net balance by 1+i, pays expected deaths and assigns the residual to survivors; explain lapse release and negative reserves rather than silently flooring them. Confirm arithmetic and sign conventions independently.

For C10 hand the R1 cohort of 1,000 start-of-year exposures and 10 expected deaths to an experience check: stipulate 12 observed deaths, calculate 120% actual-to-expected, then correct two omitted deaths to 14 and 140%; the resulting investigation may motivate a mortality stress but neither ratio establishes a reliable trend. For C12 hand the R2 benefit EPV and premium annuity EPV into gross pricing: add the present value of £20 annual expense and £10 annual profit allowance while in force to the numerator, divide by the same premium annuity EPV, then compare with net premium. Pass that premium to R3, explicitly excluding the allowance from its reserve basis. For C15 hand the R5 retained cohort ledger to a separate adverse-loss stress and take £1 million illustrative available resources at cohort level and a stipulated £1.2 million adverse mortality loss relative to the base: the £0.2 million shortfall demonstrates a stress comparison, not regulatory capital; correct by adding £0.3 million resources and recalculate. Loss is stipulated, not a result derived from the mortality table.

For R5 start with £8 million cohort assets, earning 3% annually; collect gross premium, pay the £20 insurer operating expense per in-force policy and cede 40% of gross premium at each year start; pay gross benefit and receive 40% reinsurance recovery at the same year end, and track these movements in the cohort ledger. The treaty has no commission, and the base assumes no reinsurance counterparty default; then reduce a specified recovery by 20% in the stress. This deliberately simple treaty and asset model does not establish a viable investment strategy; reconcile cash flows and asset balance before interpreting liquidity.

## Child outline and figure checks

1. **The promise and its model**: (a) product triggers and cash-flow timeline; (b) events, conditional probability and selection. These siblings connect the contract to a probability model.
2. **From lives to cash flows**: (a) mortality and lapse with competing exits; (b) discounting and expected values; (c) assumptions and experience. The cohort and interest inputs jointly produce a monetary schedule; experience explains their limitations.
3. **Price and reserve**: (a) net and gross premium; (b) prospective reserve and roll-forward; (c) assumption changes. This group follows the same contract from issue to later measurement.
4. **Annuities and options**: (a) survival income; (b) certain payments and guarantees; (c) behaviour and option risk. The guarantee extends the annuity before introducing the harder optionality boundary.
5. **Managing the promise**: (a) asset and liability cash flows; (b) reinsurance; (c) stress and capital. Each is a distinct risk response, and their shared boundary is the insurer's exposure.
6. **Reporting and context**: (a) IFRS 17 concepts; (b) UK and US prudential purposes; (c) basis comparison. Group these to prevent the pricing reserve being mistaken for either accounting or regulatory measurement.

For the survival plot check endpoints against hand-derived year-zero and year-one counts, units, labels and non-negative monotonic values. For the cash-flow timeline check premium and claim timing against the contract table. For the reserve figure reconcile each displayed year to the roll-forward and check sign and currency units. For asset-liability and reinsurance diagrams reconcile each arrow to the ledger and show gross, ceded and retained amounts. For the IFRS diagram check labels and arrows against the primary standard after verification. Inspect each HTML and PDF rendering at readable size, including labels, contrast, alt text, print layout and whether the prose conveys the essential conclusion without colour or image. Both language implementations must agree with independently derived benchmarks; their mutual agreement is not an independent benchmark.

## Jurisdiction comparison: scoped evidence

Use the UK and US as a comparison of prudential context, not a complete legal survey. The [PRA's 2025 life stress-test report](https://www.bankofengland.co.uk/prudential-regulation/publication/2025/november/list-2025-results-report) describes the UK prudential regime as Solvency UK and the exercise as assessing UK life entities' solvency. The [NAIC risk-based capital overview](https://content.naic.org/insurance-topics/risk-based-capital), updated 30 June 2026, describes US risk-based capital as a regulatory minimum linked to size and risk; implementation depends on state law. Both sources were accessed on 18 December 2026. Compare purpose and governance, not numerical capital requirements: the synthetic stress above is neither jurisdiction's calculation. Before publication verify current binding rules and jurisdiction-specific financial reporting requirements; these overview sources alone do not establish detailed legal requirements or IFRS adoption.

## Behavioural option and trace reconciliation

R4's certain annuity illustrates a guarantee, not an exercise choice. Add a separate illustrative surrender option at year five: the policyholder can take £500 immediately or retain a contract with a stated £600 personal continuation value, so the stipulated decision is to continue. If circumstances change the continuation value to £400, exercise yields £500; compare the insurer cash-flow consequences and rerun the case with a stipulated exercise proportion. Values are hypothetical decision inputs, not actuarial market valuations. Explain that heterogeneous preferences, selection and future behaviour make a fixed exercise rule a limitation. The guaranteed-annuity extension remains separate from this option example.

R1 hands expected deaths to C10's observed-versus-expected investigation; R2 hands its benefit and premium present values to C12's loaded premium and then R3; R5 hands its retained ledger to C15's stipulated cohort loss stress. These are planned transitions, not observed calculations. The separate teaching slice, supporting local trial evidence rather than a durable source, was independently reviewed and revised, its Python and R examples run, and a bounded render performed; sample Chromium checks passed for R selection, ArrowLeft return, and both blocks with JavaScript off; other keys, screen reader, full print and HTML visual checks remain untested. These results apply only to the sample, not the future primer.

## First-draft reader checkpoint

- Source revision: 00c811b4a2f405bedcbbc5a4370b00674b72ee8f
- Source path: primer_actuarial_life_insurance/primer_actuarial_life_insurance.md
- Source SHA-256: aac08c8d448c6a3054b83f6e2c05ac9e41316bc00e2cb01cd76f2d0db6641952
- Brief SHA-256: 7a4f938d49a5bc476fe793d473feecf1a2535a7ebca93bfd615cb6e9c11fb2e8

| Category | Status | Evidence or rationale |
|---|---|---|
| coverage-depth | checked | Independent whole-reader review at 1bd5840 found the bounded primary teaching routes and reader-scale development sufficient; source and release checks remain separate. |
| practical-data | checked | Dated synthetic policies and claims, exposure, late-report reconciliation and A/E are shown; independent review inspected arithmetic and limits. |
| languages | checked | At 1bd5840 all 24 examples passed; all 12 rendered groups and IDs were inspected, with representative click, ArrowLeft and fragment checks, and 24 blocks visible without JavaScript. Screen-reader and full print inspection remain outstanding. |
| figures | checked | All six figures and adjacent PDF pages 10, 15, 30, 44, 50 and 60 were inspected with legible labels; prose and alt text give alternatives. Full PDF and screen-reader inspection remain outstanding. |
| issues | checked | Issues #1001, #1010, #1011 and #1023 have progress comments and remain open; incomplete acceptance criteria and release work remain open. |

## Current source binding

- Source revision: 00c811b4a2f405bedcbbc5a4370b00674b72ee8f

The checkpoint carries forward the bounded observations at 1bd5840 after review of the sole source change: the accounting bridge now specifies a qualifying non-financial assumption change and unchanged discount rates. Its numerical example and other passages are unchanged. Rendered outputs were regenerated but visual, accessibility and language interaction checks have not been repeated at 72f88d6; the category evidence above remains historical. Independent source and release review remain incomplete. The earlier checkpoint concerned source 3acc39fe77a29207b95f6717afdbf56a9d7265f0.

The 7057dfd source revision adds a lapse reserve roll-forward and a treaty eligibility comparison, and revises example presentation. Earlier checkpoint observations and visual checks are historical; current output review remains outstanding.

The 3c56f0e source wraps valuation code and removes forced page breaks; source-level changes were reviewed, but current output review remains outstanding.

At 00c811b two syllabus URLs and two pagination commands change; the full read at 3c56f0e carries forward for unchanged prose. Output reinspection remains pending.
