# Primer brief: General Insurance Actuarial Practice

- Issue and milestone: #1004, [General insurance actuarial primer](https://github.com/kaybenleroll/ai_assisted_research/milestone/2); related implementation issues #1005, #1013, #1014, #1015 and #1006. The code revision follows [#1083](https://github.com/kaybenleroll/ai_assisted_research/issues/1083). Continuing-case corrections follow [#1049](https://github.com/kaybenleroll/ai_assisted_research/issues/1049).
- Brief revision: `general-insurance-code-1083-v3`.
- Source revision: eba6a76426f392ce17160570ccb19fa6b7d05d2a
- Source SHA-256: e385a71dc4fdf0512ba1a36fe3cb34ac36fa231003dd599ab1d03163a60e9759
- Original planning baseline: `672d7a9d57b480bc1989758007d7dc9d1e0f7b4d`.
- Tracked path: `primer_actuarial_general_insurance/primer_actuarial_general_insurance.brief.md`; the case remains under `maintenance/docs/plans/`, and the draft is `primer_actuarial_general_insurance/primer_actuarial_general_insurance.md`.
- State: The author review for #1083 covers 21 pairs of examples, the revised publication and the numerical inventory. Earlier approvals apply to their reviewed revisions. Independent assessment, combined validation and release remain open.
- Numerical coverage: all | python,r | exposure,policySnapshot,policyBook,policyHoldout,policyEvent,matched,ledger,twoPolicies,finite,indicators,prospective,onLevel,mix,workshop,selection,split,reprice,blend,sampling,triangle,movement,caseAdequacy,delay,tail,paidTail,expenses,mack,prediction,dispersion,bootstrap,catalogue,policyTreaty,reinstate,spatial,exceedance,omittedPeril,wilson,validation,higherValue,compound,credibility,layer,limited,inward,quotaStop,accounts,ranks,recoverable,collections,frozenStress,currentStress,financial,sale,liquidity,dependence,facility,holdout,transfer,eventTransfer,integrated,practice
- Reader: the project owner, based on the request and established project reader guidance. Assume general technical literacy; do not assume actuarial expertise or prior calculus. The primer is also useful to a technically literate reader approaching insurance for the first time.
- Prerequisites: comfort reading elementary algebra and charts is a working assumption, not a claim about the owner's training. Explain probability, expected values, discounting, distributions, uncertainty and necessary notation where first used. Do not require specialist actuarial texts, another primer, access to proprietary data, or knowledge of calculus. Introduce any derivatives used and their purpose before use.
- Problem and motivation: an insurer must set a price for uncertain future claims, estimate what it still owes on past claims, and manage exposure to rare correlated losses. These decisions use related but different data, time horizons and assumptions; confusing them produces misleading prices, liabilities or capital decisions.
- Intended outcome: follow a portfolio from policy and claim records to an exposure base, price indication, unpaid claim estimate and catastrophe/reinsurance decision; explain the assumptions, interpretation, uncertainty and limits; distinguish management, financial-reporting and prudential measures; recognise when specialist judgement or jurisdiction-specific rules are needed.
- Scope: insurance contracts and operations; exposure, data and claims; probability, frequency, severity and aggregate loss; pricing and risk classification; claims development and reserving; uncertainty and model diagnostics; catastrophe risk, reinsurance and portfolio capital; control cycle, professional judgement and material international differences.
- Exclusions: building a full hazard or engineering vulnerability model; a comprehensive accounting standard, tax guide or jurisdiction-specific filing procedure; complete coverage of every product, specialist line or stochastic reserving method; qualification or examination preparation. The primer is educational and does not confer an actuarial qualification.
- Proposed dependency-led route: define the insurance promise and data before estimating claims; introduce probability and cash flows before pricing; distinguish future coverage from historical claims before reserving; then connect gross losses to catastrophe, reinsurance and capital decisions and revisit the control cycle. Independent specialist sections can be read with their local recaps.
- Approximate depth: substantial standalone explanatory treatment, with derivations, assumptions, small worked examples, a continuous portfolio case and failure/correction. Coverage and reader outcomes determine length. The earlier 20,000–30,000-word estimate is a provisional planning ballpark, not a target or ceiling; comparable existing primers are about 27,600–34,700 word-like tokens outside fenced code, including equations and references.
- Worked examples: small exposure and probability examples; portfolio price and unpaid claims; alternative development assumptions; occurrence and aggregate catastrophe losses; excess-of-loss treaty and portfolio stress; simplified reporting/capital comparison. All numerical results are to be generated by code and independently checked.
- Real-world cases: the core calculations use a synthetic portfolio. The source-led qualitative fallback is the FEMA 6 September 2017 Louisiana Harvey claims-process notice; it is not a dataset or evidence calibrating the synthetic portfolio. Source accessibility and provenance still require independent review.
- Teaching-case contract: [general-insurance.case.md](../maintenance/docs/plans/general-insurance.case.md); see the [feasibility probe](../maintenance/docs/plans/general-insurance.feasibility.md) for connected Python and R evidence and its limits. The integrated fixture uses 100 identical synthetic reported claims, dated records and stipulated event allocation; it is not observed or calibrated experience.
- Worked-case trace: route-keyed stages below; a single synthetic portfolio supplies linked inputs, with a separate simulated event set for catastrophe probabilities. Illustrative values are design proposals, not measured evidence.
- Core-concept depth matrix: this document, below; stable concept IDs must carry into the audit.
- Route classification and teaching spines: ten primary routes and two reference-only routes appear below. The specialist boundaries define where the worked examples end.
- Figures, tables, and equations: policy-to-claim timeline; exposure and claims data lineage; price build-up; development triangle and maturity; frequency/severity and aggregate loss; occurrence versus aggregate exceedance curves; treaty layer; control-cycle diagram; comparison of pricing, reporting and capital measures. Each must support an argument and have accessible descriptions.
- Languages and executable examples: show reader-facing Python and R code in the document and provide complete standalone runnable examples in both languages. Use the existing pinned runtimes and manifest runner to execute the standalone files. Implement a fail-closed correspondence check: classify every Python and R fence exactly once as mapped or clearly illustrative; map each marked complete fence to a script or explicitly labelled region of a manifest-executed standalone script. Reject missing, duplicate or unknown mappings, absent files or regions, and unmatched markers. Compare actual text, normalising only the final newline. Illustrative snippets are not claimed to be independently runnable. Every published numerical calculation must be reproducible in code and checked against independent analytic identities, separately derived benchmarks or explicit small hand-derived expectations, not cross-language agreement alone. Record seeds, units, tolerances and numerical edge cases. Verify runtime feasibility before promising packages; connected synthetic case probes have run in Python and R. The draft now has reader-facing code, a manifest and a correspondence checker; their existence is not an independent content audit.
- Language presentation: equivalent Python/R implementations must follow Style Guide M9: consecutive complete fenced blocks with explicit standalone language labels, grouped as HTML tabs; both remain readable with JavaScript disabled and sequentially in PDF. Test actual rendered groups, keyboard, ARIA, fragment activation, no-JavaScript and representative PDF boundaries; record screen-reader and assistive-technology checks not performed.
- Evidence plan: use the dated [source and syllabus crosswalk](../maintenance/docs/plans/general-insurance.sources.md) as a starting map and the revision-bound [professional syllabus crosswalk](../maintenance/docs/plans/general-insurance-syllabus-crosswalk.md) for the current IFoA leaf screen and its stated international limitations; extend the evidence to new concepts and verify detailed method sources during implementation; cite primary professional, regulatory, accounting and technical sources for material claims, with edition/date and jurisdiction. Verify current documents and permission for datasets. Trace every displayed number to executable code and an independent check. Distinguish educational simplifications from authoritative requirements.
- Open decisions: develop the independent inventory gaps and comparator-led improvements below, verify primary sources and numerical handoffs, then repeat the qualitative checkpoint and independent audit. No core route is demoted.

## Reader-Facing Outline and Teaching Purposes

The following is the original planning hierarchy, retained as historical design context; the actual current hierarchy and reasons for consolidation are recorded in the current checkpoint below. Each numbered parent is an H2 and each indented child an H3. Children form a connected argument rather than a list of independent definitions. Introduce notation in the orientation and define each symbol again at its first meaningful use; keep a compact reference there, not a glossary that must be read as a prerequisite. Accessible descriptions accompany diagrams and tables.

1. **Orientation and the Insurer's Problem** — establish the promise and the reader's three decisions before introducing the machinery. This boundary gives the case a purpose without forcing insurance terminology into a detached glossary.
   - **Cover, uncertainty and the portfolio** — connect policy terms, parties, exclusions and underwriting to the running case.
   - **Three questions, one control cycle** — contrast price, unpaid claims and resilience; introduce the route through the case and notation used throughout.
2. **Insurance Data, Exposure and Time** — establish records and denominators before either pricing or reserving. The children follow a policy into a claim and then check the resulting evidence; their order prevents confusing exposure with claim development.
   - **Policies, coverage and earned exposure** — compare occurrence and claims-made triggers, exposure and earning.
   - **Claims and their development** — follow occurrence, reporting, payment and case estimates over short and long tails.
   - **Constructing and checking the portfolio evidence** — reconcile records, dates and data quality with the case.
3. **Modelling Claims and Uncertainty** — provide shared probability tools before applying them to separate decisions. The children progress from uncertainty in one quantity to count and size, then the total and its tail.
   - **Probability, expectation and variation** — introduce the required notation and interpretation from elementary examples.
   - **Frequency, severity and aggregate loss** — build a loss model from counts and sizes, including dependence.
   - **Uncertainty, tails and model limitations** — compare expected loss and adverse outcomes, including sampling and model uncertainty.
4. **From Experience to a Price** — isolate the prospective coverage decision from the historical obligations in the next section. Its children follow evidence through adjustments, indication and implementation judgement.
   - **Preparing experience for the future period** — develop and trend claims, on-level premium and normalise historical catastrophe experience.
   - **Building and comparing indications** — reconcile pure-premium and loss-ratio methods, expense and profit loads, prospective catastrophe allowance and reinsurance costs.
   - **From indication to decision** — examine classification, credibility, fairness and operational constraints without treating an indication as a mandated rate.
5. **Estimating Unpaid Claims** — answer what remains owed on past events, using a distinct valuation date and basis from pricing. Children move from the claims ledger to competing estimates and diagnostics.
   - **From claim records to development triangles** — reconcile paid, case outstanding, incurred, IBNR including IBNER and unpaid.
   - **Development and an expected-loss alternative** — select development and tail factors and compare chain ladder with Bornhuetter–Ferguson, including expense and recovery boundaries.
   - **Diagnosing and communicating reserve uncertainty** — consider maturity, sparse data and changes in claims handling before selecting and interpreting estimates.
6. **Catastrophes, Reinsurance and Portfolio Risk** — group event aggregation with the transfer decision it informs. The children follow a supplied event catalogue to loss measures and treaty outcomes; full hazard and vulnerability construction remains outside scope.
   - **From events to portfolio losses** — explain hazard, exposure and vulnerability and the limitations of supplied event assumptions.
   - **Occurrence and aggregate exceedance** — construct and interpret annual maxima, sums and exceedance curves.
   - **Transferring event losses** — apply an occurrence layer and reconcile gross, ceded and net; explain attachment basis, reinstatements and recoverability.
7. **Capital, Reporting and the Control Cycle** — distinguish purposes and time bases before combining outputs in a stress and revisiting assumptions. This is separate from the preceding event calculation because a treaty result alone is not a capital or reporting measure.
   - **Different measures for different decisions** — compare pricing, incurred claims, remaining coverage, accounting and prudential capital; bound IFRS 17 and regional examples and explain timing, inflation, discounting and investment income.
   - **Stress, liquidity and uncertainty** — reconcile dates, gross/net bases and overlaps; explore a simplified buffer and asset/liability timing without claiming regulatory capital.
   - **Monitoring and feedback** — revisit price and reserves using experience, adverse selection and the insurance cycle; communicate assumptions and model limitations.
8. **Putting the Analysis Together** — require the reader to make a decision using competing evidence after the methods have been taught; retain this separate boundary because synthesis and transfer require more than repeating the prior calculations.
   - **A portfolio decision and its limits** — choose and justify an action from the case, including uncertainty and missing information.
   - **Transfer to a changed scenario** — work a different set of assumptions with feedback and explain what changes in the decision.
9. **Further Reading and Specialist Boundaries** — provide a reference destination after the teaching route, not a prerequisite. Its children distinguish where the simplified treatment stops from where to find authoritative next steps.
   - **When specialist methods or local advice are needed** — identify advanced reserving, catastrophe construction and jurisdiction-specific filing boundaries.
   - **Sources and next steps** — link authoritative sources and first-use explanations; retain the compact notation reference in orientation.

## Route Classification and Teaching Spines

| route_id | tier | Reader problem and organising model | Application, interpretation and boundary |
|---|---|---|---|
| GI-PRICING | primary | Price future exposure using policy records, expected frequency and severity, development and trend. | The portfolio price indication connects data to a loaded premium; interpret it as an assumption-dependent estimate, not the premium mandated by a regulator. Sparse data and changing exposure can invalidate it. |
| GI-RESERVING | primary | Estimate unpaid past claims from loss development and paid amounts. | Construct an age-indexed triangle and compare chain ladder with an expected-loss alternative; reconcile ultimate, IBNR and unpaid. Claims process changes and immature data limit extrapolation. |
| GI-CAT | primary | Understand correlated event losses and potential reinsurance recovery. | Map a synthetic event set to portfolio occurrence and annual aggregate losses, exceedance probabilities and treaty recoveries; interpret modelling and sampling uncertainty. Toy intensity and susceptibility generate the supplied event catalogue; these are stipulated assumptions, not a calibrated hazard model. |
| GI-RISK | primary | Use price, unpaid claims and event results to explain management decisions, reporting measures and risk capital. | Combine outputs in a simplified stress and feedback case; distinguish obligations, accounting measures and capital. Illustrative quantities are not an IFRS 17 or regulatory capital calculation. |
| GI-REF | reference-only | Recognise where specialist models, detailed standards or actuarial advice are required. | Give boundary examples and sources for stochastic methods beyond the newly planned Mack/ODP teaching, full catastrophe model construction, jurisdiction-specific filings and specialist lines; no comprehensive fitting or compliance route is promised. |
| GI-AGGREGATE | primary | Use count and severity to understand aggregate annual loss. | Derive mean, simulate distribution and inspect tail; independence and finite simulation limit transfer. |
| GI-STOCHASTIC | primary | Quantify reserve prediction uncertainty beyond deterministic selections. | Compare chain ladder, Mack standard error and ODP bootstrap; distributions and tails depend on assumptions. |
| GI-CREDIBILITY | primary | Select a credibility weight rather than stipulate it. | Derive a variance-based blend and compare Bayesian interpretation; heterogeneity and estimated variances matter. |
| GI-REINS-PRICE | primary | Price occurrence, proportional and aggregate cover using appropriate experience, exposure and contract information. | Compare burning cost and synthetic limited-loss exposure pricing; derive quota-share premium after commission and reinsurer expenses, and an aggregate stop-loss premium from a separate stipulated annual loss distribution. State the distinct data bases, treaty terms and uncertainty; limited experience does not establish a market price. |
| GI-CAPITAL-MODEL | primary | Aggregate risks and assess model sensitivity and validation. | Calculate dependence sensitivity, run diagnostics and communicate tail and calibration limitations. |
| GI-RECOVERABLE-ALM | primary | Relate gross and ceded reserves to cash, reporting and investment. | Reconcile recoverables and project a liquidity mismatch; reporting and local regulations differ. |
| GI-ENVIRONMENT | reference-only | Recognise business, professional, legal and market boundaries. | Identify jurisdiction-specific next steps without claiming professional compliance. |

## Core-concept depth matrix

Source keys: CAS = [CAS Exam 5](https://www.casact.org/exam/exam-5-basic-ratemaking-and-est-claim-liabilities); IFoA = [general insurance curriculum](https://communities.actuaries.org.uk/qualify/curriculum/general-insurance/); AI = [Actuaries Institute fellowship programme](https://www.actuaries.asn.au/learning/fellowship-program); IFRS = [IFRS 17 standard overview](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/). These are initial source leads; the exact current objective and the source supporting each final claim require verification.

| route_id | route tier | concept_id | concept | reader action | mechanism or reasoning | significance | teaching device | worked evidence | interpretation | limitations | downstream use | Evidence/source plan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GI-PRICING | primary | GI-C01 | Insurance contract and risk transfer | Identify covered loss and parties | Conditions and exclusions define the obligation | Data and claims reflect contract terms | Contract comparison | Synthetic policy wording | Coverage determines what enters a claim | Simplified wording omits legal detail | Exposure and claims | CAS, IFoA; source contract example |
| GI-PRICING | primary | GI-C02 | Exposure and earning | Compute earned exposure and premium across a year end | Divide covered days by year length for exposure and term length for the share of written premium earned | Count of policies alone can mislead | Timeline | Partial-year policies | Rate is per declared exposure | Earned and written exposure differ | Rate indication | CAS, AI |
| GI-PRICING | primary | GI-C03 | Data and time bases | Assign claim and premium records to time periods | Accident, report, policy and calendar years classify different events | Mismatched bases bias comparisons | Record-to-table trace | Portfolio claim timestamps | Explain what each cohort includes | Incomplete reporting and changing mix | Pricing and triangles | CAS, IFoA |
| GI-PRICING | primary | GI-C04 | Frequency and severity | Derive expected loss per exposure | Expected frequency times mean severity under explicit definitions | Connects claims to price | Small calculation | Synthetic counts and losses | Separate probability of claim from claim size | Dependence and selection matter | Aggregate loss and rating | CAS; probability reference |
| GI-PRICING | primary | GI-C05 | Aggregate loss and uncertainty | Explain mean, variation and tail | Count and severity distributions combine into aggregate loss | Mean alone does not describe risk | Distribution comparison | Small analytic and simulation checks | Tail and expected loss answer different questions | Simulation depends on model and seed | Catastrophe and capital | IFoA; primary probability source |
| GI-PRICING | primary | GI-C06 | Development and trend for pricing | Adjust historical loss to expected future cost | Maturity and cost trends address different time changes | Historical paid amounts are not future cost | Stepwise price bridge | Portfolio developed losses | Read each adjustment and its period | Structural change can break trend | Rate indication | CAS, IFoA |
| GI-PRICING | primary | GI-C07 | Premium indication | Calculate and compare indications | Loss cost and expense/profit loads combine under stated conventions | Connects model to business decision | Pure-premium and loss-ratio comparison | Reconciled portfolio indication | Indication is not automatically implemented rate | Expense basis, constraints and reinsurance matter | Monitoring | CAS; actuarial pricing reference |
| GI-PRICING | primary | GI-C08 | Classification and credibility | Compare data pooling and segmentation | Homogeneity competes with sampling uncertainty | Affects both stability and equity | Counterexample and simple weighting | Small group versus portfolio | Explain a weighted estimate and fairness limits | Credibility formulas do not establish causal fairness | Rate selection | CAS, current professional guidance |
| GI-RESERVING | primary | GI-C09 | Claims liabilities and components | Reconcile paid, case outstanding, incurred, IBNR and unpaid | Ultimate minus paid differs from ultimate minus reported incurred | Prevents undercounting outstanding obligations | Ledger and timeline | Linked claims records | IBNR and unpaid are not synonyms | Terminology and scope vary | Development | CAS, IFoA |
| GI-RESERVING | primary | GI-C10 | Development triangles | Construct and read a triangle | Cohort and development ages organise incomplete observations | Makes maturity visible | Table construction | Claims records to paid and incurred triangles | Observed cells versus future estimates | Changes in claims handling distort patterns | Factor selection | CAS, IFoA |
| GI-RESERVING | primary | GI-C11 | Development and alternative estimates | Estimate ultimate with two methods | Selected link ratios project maturity; expected-loss method brings an external prior estimate | Reveals model and assumption risk | Chain-ladder versus Bornhuetter–Ferguson | Same triangle and exposure-based prior | Explain reasons for differences | Tail and external prior uncertainty | Unpaid and sensitivities | CAS, IFoA |
| GI-RESERVING | primary | GI-C12 | Diagnostics and uncertainty | Detect a change and reassess the estimate | Reporting speed, inflation and case adequacy change development | A single point estimate can be misleading | Failure, correction and sensitivity | Altered reporting process in synthetic cohort | Contrast conditional scenarios | Scenarios are not calibrated predictive distributions | Reporting and control | IFoA, AI |
| GI-CAT | primary | GI-C13 | Hazard, exposure and vulnerability | Trace event inputs to gross losses | Hazard intensity and asset susceptibility act on portfolio exposure | Explains what a catastrophe model assumes | Pipeline and small event table | Synthetic hazards and vulnerability factors | Event losses depend on all three inputs | Inputs are illustrative, not validated hazard estimates | Event aggregation | AI catastrophe guidance; IFoA |
| GI-CAT | primary | GI-C14 | Occurrence and aggregate risk | Calculate and compare exceedance probabilities | Largest event and annual sum are different random variables | Treaty and capital decisions require the right loss measure | Event-year table and plot | Fixed synthetic event-year set | Distinguish empirical proportions from modelled probabilities | Event catalogue and Monte Carlo uncertainty | Capital and treaty design | AI catastrophe guidance; source for definitions |
| GI-CAT | primary | GI-C15 | Reinsurance | Apply an occurrence excess-of-loss layer | Recovery is bounded by attachment, limit and treaty terms | Changes retained tail exposure | Layer diagram and boundary cases | Event recoveries below, within and above layer | Reconcile gross, ceded and net | Aggregates, exclusions, reinstatements and counterparty risk can change recovery | Net risk and pricing | CAS, AI professional guidance |
| GI-RISK | primary | GI-C16 | Valuation purposes | Explain differences between price, reporting liability and capital | Incurred claims and remaining coverage have different purposes, bases and time horizons | Prevents adding or comparing unlike figures | Side-by-side example | Portfolio summary under named assumptions | Explain what each number can answer | Simplified example is not statutory measurement | Decision and reporting | IFRS; current regional regulators |
| GI-RISK | primary | GI-C17 | Control cycle and communication | Revise a decision when observations change | Monitoring compares experience with assumptions and informs action | Makes models accountable over time | Scenario, feedback and correction | Drift in claims and revised selection | Explain residual uncertainty and limitations | No feedback eliminates model risk | Decision, professional judgement | AI, IFoA |
| GI-RISK | primary | GI-C18 | Stress and capital | Compare retained loss scenarios and a simplified buffer | Correlation, tail assumptions and reinsurance change portfolio exposure | Connects uncertainty to resilience | Sensitivity and stress | Gross and net event outcomes | Scenario loss is not a prescribed capital requirement | Dependence and calibration dominate results | Risk decision | IFoA, AI, current regulator |
| GI-REF | reference-only | GI-C19 | Specialist boundaries | Recognise need for advanced or local expertise | Different models and legal requirements answer different questions | Prevents unsupported application | Boundary decision table | Example of unmodelled exposure or local filing | Identify next information or specialist | No full fitting or compliance competence | Further study | IFoA, CAS, AI and relevant regulators |
| GI-PRICING | primary | GI-C20 | Premium on-levelling and large losses | Put historical premium on a consistent rate basis and identify exceptional losses | Rate changes and unusual losses distort experience comparisons | A fair loss-ratio indication needs comparable premium and loss bases | Rate-change bridge and counterexample | Small historical premium adjustment alongside the portfolio | Explain what is adjusted and why | Simplified assumptions do not establish future rates | Loss-ratio indication | CAS Exam 5 A7 and A6–11; detailed pricing reference |
| GI-RESERVING | primary | GI-C21 | Claims expenses and recoveries | Identify allocated and unallocated claims expenses, salvage and other recoveries in the liability boundary | Costs of handling claims and recoveries affect net amounts and may have different timing | Prevents omission or inconsistent netting | Reconciliation and boundary example | Small stated expense and recovery assumptions | Explain gross and net obligations | Treatment varies by purpose and jurisdiction | Unpaid estimate and reporting | CAS Exam 5 B13–15; applicable reporting guidance |
| GI-RISK | primary | GI-C22 | Timing and remaining coverage | Explain discounting and identify a potential unexpired risk provision | Payment timing changes present value; future coverage may require an additional provision when expected costs exceed the relevant remaining premium | Distinguishes past claims from future obligations | Timeline and small discounted cash flow and remaining-coverage comparison | Stated payment dates, rate and expected costs | Explain why timing and valuation purpose matter | Discount rate and provision rules depend on purpose and jurisdiction | Liability comparison | IFoA SP7 3.3; applicable reporting guidance |
| GI-RISK | primary | GI-C23 | Investments and liquidity | Explain why assets and liabilities should be considered together | Claim payment timing and uncertainty affect liquidity and investment choices | Connects reserves to financial resilience | Cash-flow timeline | Synthetic claim payments and asset maturities | Identify a potential mismatch | Simplified illustration is not an investment strategy | Management decision | IFoA SP7 5.8; investment source |
| GI-CAT | primary | GI-C24 | Reinsurance recoverables | Explain why expected recoveries on unpaid claims need separate estimation | Treaty terms, claim timing and counterparty collectability affect gross and net amounts | Prevents treating an event recovery as a settled receivable | Gross-to-net reconciliation | Illustrative unpaid claim and treaty terms | Identify assumptions and recoverability uncertainty | No full outwards or inwards reinsurance reserving | Liability and retained risk | IFoA SP7 5.6–5.7; applicable reporting guidance |
| GI-AGGREGATE | primary | GI-C25 | Compound aggregate | Calculate expected aggregate and simulate a tail | Count and severity combine under stated independence | A mean does not determine tail exposure | Analytic check and simulation | Synthetic count/severity and zero claims | Compare simulated and analytic mean | Dependence, finite simulation and severity tail | Capital stress | IFoA SP8 2.4 |
| GI-STOCHASTIC | primary | GI-C26 | Mack uncertainty | Calculate and interpret prediction standard error | Conditional moments and development variation generate uncertainty | Point reserves omit risk | Triangle and factor comparison | Synthetic cumulative triangle, analytical one-step process and parameter variances, and Mack aggregate standard error | Distinguish standard error from predictive quantile | Small triangle, independence and tail assumptions | Reserve range | Mack original paper; IFoA SP7 3.4 |
| GI-STOCHASTIC | primary | GI-C27 | ODP bootstrap | Trace residual resampling, refitting and process simulation | Refitting represents parameter uncertainty and process simulation adds volatility | Distinguishes uncertainty sources | Reproducible simulation and diagnostics | Stated triangle, seed and checks | Interpret model-dependent range | Residual, negative-increment and correlation assumptions | Reserve challenge | CAS ODP back-test; IFoA SP7 3.4 |
| GI-CREDIBILITY | primary | GI-C28 | Credibility selection | Derive a variance-based weight and compare Bayesian blend | Within and between risk variation govern shrinkage | Stipulated weights hide assumptions | Worked weighting comparison | Synthetic variance components and prior | Explain shrinkage and bias | Heterogeneity and estimation risk | Segment rate | IFoA SP8 4.1–4.3 |
| GI-REINS-PRICE | primary | GI-C29 | Reinsurance pricing | Calculate an occurrence-layer burning cost and exposure indication, and compare separately based quota-share and aggregate stop-loss premiums | Per-occurrence recovery, ceded premium and commission, annual aggregate recovery, and premium loads determine different prices | Treaty structure and data basis change the decision | Event table, normalised limited-loss curve, quota premium bridge and annual stop-loss table | Four synthetic past years, a five-year prospective catalogue and a separate severity model, with distinct subject-premium and annual-aggregate examples | Interpret the 107.143k historical and 142.857k prospective occurrence indications, quota required gross premium and 93.75k stop-loss indication on their own assumptions | Reinstatements, exposure changes, limited years, commission, expenses and stipulated annual probabilities limit use | Treaty purchasing and retained risk | IFoA SP8 4.4–4.6; CAS Clark and experience/exposure rating |
| GI-CAPITAL-MODEL | primary | GI-C30 | Diversification and validation | Calculate aggregation sensitivity and design validation | Correlation controls variance while dependence and tails govern risk | Single stress is not capital modelling | Variance comparison and counterexample | SDs 100k and 60k, correlation 0.25 | Aggregate SD approximately 128.84k vs 160k at one | Not regulatory capital or tail calibration | Capital decision | IFoA SP7 4; EIOPA diversification study |
| GI-RECOVERABLE-ALM | primary | GI-C31 | Recoverables and asset liability matching | Reconcile gross, ceded and net unpaid then compare settlement cash and asset maturity | Treaty terms, recoverability and payment timing alter liquidity | Accounting value and cash are distinct | Dated cash-flow and valuation comparison | Existing C2 reserve, recovery timing and maturity | Identify shortfall and next information | Not statutory accounting or filing; counterparty risk | Financial decision | IFoA SP7 5; IFRS 17 and local regulators |
| GI-ENVIRONMENT | reference-only | GI-C32 | Business and professional boundaries | Identify when local product, law or practice changes the decision | Legal and business contexts alter assumptions | Prevents false universality | Boundary comparison | Two jurisdictions and specified questions | Locate relevant professional source | Reference only, no compliance competence | Specialist referral | IFoA SP7 1–2 and SP8 1–2 |

## Worked-Case Trace

Rows describe planned case evidence; connected synthetic probes cover selected handoffs, but the complete teaching case and publication examples are not implemented or measured. `Executable` means both language implementations and independent checks are planned; no manifest IDs exist yet. `Illustrative` means the prose and underlying assumptions are synthetic and will be checked against the code where they determine a published number.

| route_id | stage | case input or prior result | decision, operation, or observed result | output handed onwards | stage mode | planned evidence or check |
|---|---|---|---|---|---|---|
| GI-PRICING | Input or assumptions | Synthetic policies, dates, claims and expenses | Define annual earned exposure, coverage and valuation date | Cohort and cost records | executable | Reconcile policy durations and claims to ledgers |
| GI-PRICING | Transformation | Cohort records | Group exposure and claims on compatible time bases | Exposure, paid and incurred totals | executable | Independent hand-derived micro-ledger |
| GI-PRICING | Intermediate representation | Totals and maturity selections | Develop claims, normalise historical catastrophe losses and apply an explicitly timed prospective trend; add prospective catastrophe allowance separately | Future expected loss per exposure | executable | Separate development and trend identities |
| GI-PRICING | Reader-facing operation | Expected loss and expense assumptions | Calculate pure-premium and loss-ratio indications on a consistent gross or net basis, including prospective reinsurance cost when applicable | Proposed premium and comparison | executable | Independently derived small benchmark and units |
| GI-PRICING | Interpretation | Indication and assumptions | Explain load, intended period and sources of uncertainty | Pricing decision for risk route | illustrative | Prose traces each term to its source |
| GI-PRICING | Failure or boundary | Shift in claim reporting or exposure mix | Identify incorrect assumptions and their impact | Diagnosis | executable | Deliberate perturbation and sensitivity |
| GI-PRICING | Correction and re-evaluation | Diagnosis | Revise selected data or assumptions and recalculate | Revised indication and remaining uncertainty | executable | Compare original and revised totals |
| GI-RESERVING | Input or assumptions | Multiple portfolio cohorts with occurrence, reporting, payment and case-estimate histories | Declare valuation date and cohort basis | Individual claim history | executable | Audit records and date consistency; Python and R fixtures reconstruct aggregate histories against hand-derived targets |
| GI-RESERVING | Transformation | Claim history | Aggregate paid and incurred by accident year and development age | Partially observed triangles | executable | Reconcile triangle cells to records |
| GI-RESERVING | Intermediate representation | Triangles | Select development factors and expected-loss prior | Two ultimate estimates | executable | Hand-derived tiny triangle and factor checks |
| GI-RESERVING | Reader-facing operation | Ultimate estimates and paid/incurred amounts | Calculate unpaid and IBNR separately | Liability estimates and reconciliation | executable | Accounting identities and independent benchmark |
| GI-RESERVING | Interpretation | Estimates and assumptions | Explain method difference and maturity | Reserving decision for risk route | illustrative | Trace choices and interpretation in prose |
| GI-RESERVING | Failure or boundary | Changed reporting or case adequacy | Diagnose unstable historical development | Identified model failure | executable | Perturb data and compare methods |
| GI-RESERVING | Correction and re-evaluation | Diagnosis | Select justified alternative or sensitivity | Revised range of scenarios | executable | Reconcile to unchanged paid amounts |
| GI-CAT | Input or assumptions | Same portfolio plus a separate synthetic event-year catalogue, including zero-event years, hazard and vulnerability inputs | Specify model boundary, timing, frequency and event losses | Event and exposure tables | executable | Validate units and event-year mappings |
| GI-CAT | Transformation | Event and exposure tables | Combine losses and apply occurrence treaty layer | Gross, ceded and net event losses | executable | Independent layer formula and edge cases |
| GI-CAT | Intermediate representation | Event-year losses | Aggregate events by simulated year and take annual maxima | Annual aggregate and occurrence loss series | executable | Zero, one and multiple-event year checks |
| GI-CAT | Reader-facing operation | Annual loss series | Calculate empirical occurrence and aggregate exceedance probabilities | Curves and treaty comparison | executable | Manual rank/proportion benchmark |
| GI-CAT | Interpretation | Curves and assumptions | Explain probabilities, finite catalogue and retained risk | Risk inputs for capital route | illustrative | Prose distinguishes empirical and modelled results |
| GI-CAT | Failure or boundary | Missing peril, biased vulnerability or treaty exclusions | Show a stress and qualification | Model risk identified | executable | Insured-value sensitivity in the current probe; event severity and frequency changes require further checks |
| GI-CAT | Correction and re-evaluation | Identified limitation | Add a stated scenario or amend treaty assumptions | Revised curves and caveats | executable | Check gross/ceded/net reconciliation |
| GI-RISK | Input or assumptions | Pricing, reserve and net catastrophe outputs | Set common valuation dates and measures; supply explicitly simplified balance-sheet assumptions | Reconciled decision inputs | illustrative | Trace date, gross/net, units and overlap for each input; do not add prospective event losses to historical reserves |
| GI-RISK | Transformation | Decision inputs | Separate estimates for management, reporting and prudential purposes | Comparable labelled measures | illustrative | Source-supported measurement distinctions |
| GI-RISK | Intermediate representation | Labelled measures and stress assumptions | Construct a simplified scenario and buffer | Stress and solvency illustration | executable | Independently derived arithmetic and units |
| GI-RISK | Reader-facing operation | Stress results and monitoring data | Choose a response and update assumptions | Decision and revised scenario | executable | Scenario reconciliation and sensitivity |
| GI-RISK | Interpretation | Decision and measures | Communicate uncertainty, limitations and jurisdiction | Decision narrative | illustrative | Check that no illustrative measure is called statutory |
| GI-RISK | Failure or boundary | Unmodelled dependence or changed claims process | Explain why original decision may fail | Trigger for reassessment | illustrative | Identify affected case assumption and consequence |
| GI-RISK | Correction and re-evaluation | Changed assumption or new evidence | Rerun applicable scenario and revise decision | Updated result and limitations | executable | Compare before/after inputs and outputs |
| GI-AGGREGATE | Input or assumptions | Declared synthetic portfolio and valuation | Specify exposure, terms and uncertainty assumptions | Named case inputs | illustrative | Paired readable scripts, hand-checkable values and independent review |
| GI-AGGREGATE | Transformation | Named case inputs | Use count and severity to understand aggregate annual loss. | Intermediate quantities | executable | Paired readable scripts, hand-checkable values and independent review |
| GI-AGGREGATE | Reader-facing operation | Intermediate quantities | Derive mean, simulate distribution and inspect tail; independence and finite simulation limit transfer. | Reported result and comparison | executable | Paired readable scripts, hand-checkable values and independent review |
| GI-AGGREGATE | Interpretation | Reported result and comparison | Explain decision, assumptions and material limit | Decision and uncertainty | illustrative | Paired readable scripts, hand-checkable values and independent review |
| GI-AGGREGATE | Failure or boundary | Changed assumptions or evidence | Identify why the result may fail | Investigation trigger | illustrative | Paired readable scripts, hand-checkable values and independent review |
| GI-AGGREGATE | Correction and re-evaluation | Investigation trigger | Recalculate an explicit sensitivity | Updated decision | executable | Paired readable scripts, hand-checkable values and independent review |
| GI-STOCHASTIC | Input or assumptions | Declared synthetic portfolio and valuation | Specify exposure, terms and uncertainty assumptions | Named case inputs | illustrative | Paired readable scripts, hand-checkable values and independent review |
| GI-STOCHASTIC | Transformation | Named case inputs | Quantify reserve prediction uncertainty beyond deterministic selections. | Intermediate quantities | executable | Paired readable scripts, hand-checkable values and independent review |
| GI-STOCHASTIC | Reader-facing operation | Intermediate quantities | Compare chain ladder, Mack standard error and ODP bootstrap; distributions and tails depend on assumptions. | Reported result and comparison | executable | Paired readable scripts, hand-checkable values and independent review |
| GI-STOCHASTIC | Interpretation | Reported result and comparison | Explain decision, assumptions and material limit | Decision and uncertainty | illustrative | Paired readable scripts, hand-checkable values and independent review |
| GI-STOCHASTIC | Failure or boundary | Changed assumptions or evidence | Identify why the result may fail | Investigation trigger | illustrative | Paired readable scripts, hand-checkable values and independent review |
| GI-STOCHASTIC | Correction and re-evaluation | Investigation trigger | Recalculate an explicit sensitivity | Updated decision | executable | Paired readable scripts, hand-checkable values and independent review |
| GI-CREDIBILITY | Input or assumptions | Declared synthetic portfolio and valuation | Specify exposure, terms and uncertainty assumptions | Named case inputs | illustrative | Paired readable scripts, hand-checkable values and independent review |
| GI-CREDIBILITY | Transformation | Named case inputs | Select a credibility weight rather than stipulate it. | Intermediate quantities | executable | Paired readable scripts, hand-checkable values and independent review |
| GI-CREDIBILITY | Reader-facing operation | Intermediate quantities | Derive a variance-based blend and compare Bayesian interpretation; heterogeneity and estimated variances matter. | Reported result and comparison | executable | Paired readable scripts, hand-checkable values and independent review |
| GI-CREDIBILITY | Interpretation | Reported result and comparison | Explain decision, assumptions and material limit | Decision and uncertainty | illustrative | Paired readable scripts, hand-checkable values and independent review |
| GI-CREDIBILITY | Failure or boundary | Changed assumptions or evidence | Identify why the result may fail | Investigation trigger | illustrative | Paired readable scripts, hand-checkable values and independent review |
| GI-CREDIBILITY | Correction and re-evaluation | Investigation trigger | Recalculate an explicit sensitivity | Updated decision | executable | Paired readable scripts, hand-checkable values and independent review |
| GI-REINS-PRICE | Input or assumptions | Declared synthetic portfolio and valuation | Specify exposure, terms and uncertainty assumptions | Named case inputs | illustrative | Paired readable scripts, hand-checkable values and independent review |
| GI-REINS-PRICE | Transformation | Named case inputs | Price a treaty layer with experience and exposure information. | Intermediate quantities | executable | Paired readable scripts, hand-checkable values and independent review |
| GI-REINS-PRICE | Reader-facing operation | Intermediate quantities | Develop burning cost and compare exposure/original loss curve; terms and scarcity constrain conclusions. | Reported result and comparison | executable | Paired readable scripts, hand-checkable values and independent review |
| GI-REINS-PRICE | Interpretation | Reported result and comparison | Explain decision, assumptions and material limit | Decision and uncertainty | illustrative | Paired readable scripts, hand-checkable values and independent review |
| GI-REINS-PRICE | Failure or boundary | Changed assumptions or evidence | Identify why the result may fail | Investigation trigger | illustrative | Paired readable scripts, hand-checkable values and independent review |
| GI-REINS-PRICE | Correction and re-evaluation | Investigation trigger | Recalculate an explicit sensitivity | Updated decision | executable | Paired readable scripts, hand-checkable values and independent review |
| GI-CAPITAL-MODEL | Input or assumptions | Declared synthetic portfolio and valuation | Specify exposure, terms and uncertainty assumptions | Named case inputs | illustrative | Paired readable scripts, hand-checkable values and independent review |
| GI-CAPITAL-MODEL | Transformation | Named case inputs | Aggregate risks and assess model sensitivity and validation. | Intermediate quantities | executable | Paired readable scripts, hand-checkable values and independent review |
| GI-CAPITAL-MODEL | Reader-facing operation | Intermediate quantities | Calculate dependence sensitivity, run diagnostics and communicate tail and calibration limitations. | Reported result and comparison | executable | Paired readable scripts, hand-checkable values and independent review |
| GI-CAPITAL-MODEL | Interpretation | Reported result and comparison | Explain decision, assumptions and material limit | Decision and uncertainty | illustrative | Paired readable scripts, hand-checkable values and independent review |
| GI-CAPITAL-MODEL | Failure or boundary | Changed assumptions or evidence | Identify why the result may fail | Investigation trigger | illustrative | Paired readable scripts, hand-checkable values and independent review |
| GI-CAPITAL-MODEL | Correction and re-evaluation | Investigation trigger | Recalculate an explicit sensitivity | Updated decision | executable | Paired readable scripts, hand-checkable values and independent review |
| GI-RECOVERABLE-ALM | Input or assumptions | Declared synthetic portfolio and valuation | Specify exposure, terms and uncertainty assumptions | Named case inputs | illustrative | Paired readable scripts, hand-checkable values and independent review |
| GI-RECOVERABLE-ALM | Transformation | Named case inputs | Relate gross and ceded reserves to cash, reporting and investment. | Intermediate quantities | executable | Paired readable scripts, hand-checkable values and independent review |
| GI-RECOVERABLE-ALM | Reader-facing operation | Intermediate quantities | Reconcile recoverables and project a liquidity mismatch; reporting and local regulations differ. | Reported result and comparison | executable | Paired readable scripts, hand-checkable values and independent review |
| GI-RECOVERABLE-ALM | Interpretation | Reported result and comparison | Explain decision, assumptions and material limit | Decision and uncertainty | illustrative | Paired readable scripts, hand-checkable values and independent review |
| GI-RECOVERABLE-ALM | Failure or boundary | Changed assumptions or evidence | Identify why the result may fail | Investigation trigger | illustrative | Paired readable scripts, hand-checkable values and independent review |
| GI-RECOVERABLE-ALM | Correction and re-evaluation | Investigation trigger | Recalculate an explicit sensitivity | Updated decision | executable | Paired readable scripts, hand-checkable values and independent review |
| GI-ENVIRONMENT | Boundary | Local jurisdiction and business context | Identify what requires authoritative local evidence | Referral and next information | reference-only | Compare two contexts without claiming compliance |

## Exercises and feedback

Plan exercises with worked solutions that explain reasoning and common errors: reconcile exposure, incurred, IBNR and unpaid; diagnose a changed reporting pattern and compare reserving methods; correct a price that double counts catastrophe loss; calculate occurrence and aggregate exceedance and treaty recovery for a new event year; and recommend a response to a stress while identifying overlapping exposures and missing information. Use a transfer scenario with different assumptions, not merely the case numbers.

## Optional Branches and Unresolved Concepts

| route_id | optional branch | reader need | worked evidence added | material displaced or shortened | scope decision and reason |
|---|---|---|---|---|---|
| GI-PRICING | Formal GLM fitting | Recognise how risk groups can be modelled | Small comparison to simple rate groups if feasible | Detailed model-selection and coding coverage | Narrow to an interpreted illustration; retain manual price spine and link to GLM primer. |
| GI-RESERVING | Full stochastic reserving | Recognise that point estimates omit distributional risk | Scenario comparison on the same triangle | Specialist stochastic fitting | Reference-only beyond sensitivity; core two-method comparison remains taught. |
| GI-CAT | Full hazard and vulnerability model construction | Understand where event inputs come from | Synthetic inputs and transformation trace | Engineering and scientific model fitting | Exclude construction; teach model inputs and limitations. |
| GI-RISK | Detailed IFRS 17 or jurisdictional filing | Distinguish measurement purposes | Simplified comparison with named assumptions | Full legal and accounting procedures | Narrow to principles, current sources and regional differences. |

| route_id | concept_id | unresolved gap | decision and reason | effect on reader outcome |
|---|---|---|---|---|
| GI-PRICING | GI-C08 | Precise credibility method and fairness comparison need case design | Expand with a simple transparent weight; select exact method only after source check | Reader can explain pooling and limits without a complete credibility syllabus. |
| GI-RESERVING | GI-C11 | Bornhuetter–Ferguson prior and triangle require coherent synthetic data | Expand using a reproducible prior linked to exposure and state its independence assumptions | Reader can compare two methods without treating the prior as observed truth. |
| GI-CAT | GI-C14 | Event-year fixture and probability denominator not yet designed | Expand and verify zero-event years, event selection and simulated horizon before drafting | Reader can distinguish occurrence from aggregate exceedance. |
| GI-RISK | GI-C16 | Current regional sources and simplified accounting illustration need verification | Expand source map; limit illustration to explicitly non-statutory measures | Reader understands purpose without a misleading IFRS calculation. |

## Planning Evidence and Remaining Gates

- Coverage crosswalk: the [dated source review](../maintenance/docs/plans/general-insurance.sources.md) maps inspected 2027 IFoA SP7 and SP8, CAS Exam 5 and Australian objectives to planned concepts, with explicit scope limits. GI-C22–24 expand the plan for timing, remaining coverage, investments and reinsurance recoverables. The crosswalk is a coverage guide, not proof of technical correctness or examination readiness.
- Case feasibility: the [integrated probe](../maintenance/docs/plans/general-insurance.feasibility.md#integrated-count-and-scenario-probe) connects dated claims, triangles, pricing, recovery, BF and a stylised cash scenario in Python and independently transcribed R against hand-derived targets. A £1 million insured-value proxy, intensity 0.5 and stipulated susceptibilities generate event losses passed to price, reinsurance and stress; only insured-value sensitivity is currently checked. No policy limits, full repair between events and no calibration are assumed. Its 100 reported claims are identical synthetic splits; event allocation, recovery and settlement are stipulated. Earlier six-record probes are historical component evidence. Python checks BF sensitivity separately from its cash scenario; no claim of a unified BF-to-cash sensitivity is made. This is feasibility evidence for selected handoffs, not a validated full teaching case.
- Review: a bounded independent agent review checked the integrated calculations, dates, event assumptions, selected sensitivities and case lineage; it is not professional actuarial sign-off. Its identified cash scaling, gross-price and date-filter issues were corrected in the probes. The matrix, reader depth, outline boundaries, sources and exclusions still need independent review; resolve findings before declaring the plan ready.
- Test: verify brief/case links and Markdown; the paired brief/audit checker and source-bound audit cannot validate a pre-source plan as a completed audit. Run them when those artefacts exist. Mechanical shape checks do not prove teaching quality.
- Decision: planning work is in progress. Complete the remaining independent reader and scope review, resolve its findings and agree the reader-facing scope before drafting. Verify detailed method sources during implementation and complete publication examples and checks before release.

## First-draft reader checkpoint

- Checkpoint schema: 2
- Subcheck coverage: checked | Compared the original numerical promise with the 61 result families and the risk, pricing and reserving routes.
- Subcheck reader-depth: checked | Traced changed observations to the revised estimate, price and funding decision. The route table locates each handoff.
- Subcheck data: checked | Checked policy and claim keys, event years, development ages, valuation dates, cash and treaty assumptions against their stated cases.
- Subcheck calculations: checked | The author inventory links the 61 families to named outputs in both languages, benchmarks, units and changed inputs. Independent review remains open.
- Subcheck code: checked | The M2 rows cover all 42 published scripts and six checker exceptions. Affected fixtures follow the linked outputs. The 15 changed-input findings were checked in both languages.
- Subcheck standalone: checked | The 26 revised scripts passed in their pinned profiles. The other 16 retain their execution evidence on identical script bytes. The correspondence check matched 90 listings to their scripts.
- Subcheck language-presentation: checked | Checked 45 rendered pairs, complete code with and without JavaScript, print visibility and one keyboard and fragment sample.
- Subcheck figure-coverage: checked | Mapped 13 quantitative images to their result families and checked all 14 image references. Four affected figure checks passed.
- Subcheck figure-presentation: checked | Checked the revised figure pages, the page 8 chart at 120 dpi and the limited-loss curve on pages 144–146.
- Subcheck issue-progress: checked | Checked the revised scenario keys, funding comparisons, reserve calculations and limited-loss curve against the changed inputs.
- Subcheck acceptance-criteria: checked | Reconciled the two languages, revised outputs and author evidence against the declared families. Independent judgement remains open.
- Source revision: eba6a76426f392ce17160570ccb19fa6b7d05d2a
- Source path: primer_actuarial_general_insurance/primer_actuarial_general_insurance.md
- Source SHA-256: e385a71dc4fdf0512ba1a36fe3cb34ac36fa231003dd599ab1d03163a60e9759
- Brief SHA-256: bfe00a6c5261ab321f0829d14996d2f41480dcb283aa85431f2304bd0f3f57ce
- Script revision: eba6a76426f392ce17160570ccb19fa6b7d05d2a

| Category | Status | Evidence or rationale |
|---|---|---|
| coverage-depth | checked | The author review follows the changed inputs through their linked results and compares them with hand targets. |
| practical-data | checked | Dated claims, policy keys, observed cells and separate cash schedules determine the revised results. |
| languages | checked | The paired examples, correspondence and rendered code are recorded separately. |
| figures | checked | The four affected checks passed. The limited-loss curve now includes the bend at 200. |
| issues | checked | The author review separates the initial defect, fixture checks and independent calculations. |

- M2 python | #policy-records-python, #policy-portfolio-python, #policy-pricing-python, #policy-reserving-python, #policy-catastrophe-python | examples/policy_records.py | revised | Separate the small snapshots from the generated book. The comments distinguish calendar earning and the frozen September estimate from later payments. | `claim_snapshot` feeds December severity. `large_claims` supplies the exposure case. `observed_cost` uses initial cases. `q2_unpaid` precedes the holdout. `event_losses` joins damage by policy ID.
- M2 r | #policy-records-r, #policy-portfolio-r, #policy-pricing-r, #policy-reserving-r, #policy-catastrophe-r | examples/policy_records.R | revised | The two dated returns precede the larger book. The holdout and event comments identify the timing and unit changes. | `claim_snapshot` returns named totals. `large_claims` expands counts. `observed_cost` uses reported cases. `q2_unpaid` is frozen before settlement. `event_losses` uses a one-to-one policy join.
- M2 python | #matched-decision-python | examples/matched_decision.py | revised | The settlement comment states why one amount appears on both sides. A separate cash stage leads to the original checks. | `event_loss` feeds both the ledger and the draw. At £1,210, `required` exceeds `draw` by £10. The extra funding is conditional.
- M2 r | #matched-decision-r | examples/matched_decision.R | revised | The ledger rows put each component beside its paid and ultimate values. The zero-floor comment precedes funding. | `event_recovery` sets the full receipt. The `unfunded` amount is separate from the draw. The short collection changes July cash only.
- M2 python | #experience-python, #experience-probability-python, #experience-tail-python | examples/experience.py | revised | Valuation, price, segment and tail stages have distinct purposes. A comment explains why the loss-ratio reconciliation uses December. | `december` supplies the prospective loss. `segment_cost` drives the blend. `selected_tail` determines unpaid before inflation. The February case increase leaves December unchanged.
- M2 r | #experience-r, #experience-probability-r, #experience-tail-r | examples/experience.R | revised | The snapshot pipe filters reports before summarising. The separate tail stage explains why inflation applies only to unpaid. | `selections` exposes all three rates. `segment_cost` supplies the own estimate. `selected_tail` shares the tail assumption with the inflation comparison.
- M2 python | #reserving-python, #reserving-triangle-python, #reserving-diagnostics-python | examples/reserving.py | revised | The replacement-estimate comment precedes the latest-date selection. The allocation and diagnostics print before the fixture comparisons. | `claim_rows` joins by claim ID. `event_ultimate` determines the residual allocation. `bf_alternative` changes only the assumed pattern.
- M2 r | #reserving-r, #reserving-triangle-r, #reserving-diagnostics-r | examples/reserving.R | revised | The ordered selection and joined counts identify what is known. The fixed checks follow the diagnostics. The allocation and diagnostic comments distinguish fixed event and prior assumptions. | `claim_rows` keeps reported records. `event_ultimate` fixes the event split. `bf_alternative` uses the revised case basis and a separate factor.
- M2 python | #stochastic-reserving-python | examples/stochastic_reserving.py | revised | The original Mack fit precedes the revised paid diagonal. A comment explains the terminal factor of one. | `latest_observations` removes unobserved cells and groups by origin. `to_ultimate` maps the last observed age to the remaining links. Changing 165 to 166 leaves the 2022 projection fixed.
- M2 r | #stochastic-reserving-r | examples/stochastic_reserving.R | revised | The matrix labels identify ages and origins. The comment beside the update explains why row order is immaterial. | `latest_observations` extracts the last non-missing age. `to_ultimate` supplies its factor by name. A one-unit increase adds about 0.323 to unpaid in thousands of pounds.
- M2 python | #odp-bootstrap-python, #odp-bootstrap-sensitivity-python, #odp-bootstrap-process-python | examples/odp_bootstrap.py | revised | The comments distinguish the observed mask, parameter fit, process simulation and the alternate residual adjustment. | `observed_mask` uses the actual triangle. `future_means` remains separate from the draws. `changed_cells` isolates the revised 2021 observation.
- M2 r | #odp-bootstrap-r, #odp-bootstrap-sensitivity-r, #odp-bootstrap-process-r | examples/odp_bootstrap.R | revised | The comments explain why the package calculation needs a preflight dispersion check. The process and sensitivity stages keep the same seed. | `degrees_freedom` counts observed cells and effects. `validate_result` checks returned arrays. `changed_triangle` uses origin and age labels for the sensitivity.
- M2 python | #practical-workshop-python, #practical-reserve-python, #practical-curve-python, #practical-treaty-python | examples/practical_expansion.py | revised | The workshop, movement, curve and treaty have separate units and assumptions. The deductible condition tests comparability before the renewal comparison. | `by_scenario` selects W001 by policy and terms. A changed deductible suppresses the comparison. `expected_emergence` follows expected flows. `attachments` includes the 200 bend. `layer_mean` uses the 100 and 250 endpoints. `commission_rate` governs both quota calculations.
- M2 r | #practical-workshop-r, #practical-reserve-r, #practical-curve-r, #practical-treaty-r | examples/practical_expansion.R | revised | The same workshop claim distribution feeds both terms. The roll-forward and quota-share comments distinguish the separate comparisons. | `renewal` selects W001. A changed deductible suppresses the comparison. `expected_emergence` comes from expected payments and closing unpaid. `attachments` includes the 200 bend. `layer_mean` uses the 100 and 250 endpoints. `commission_rate` keeps the reinsurer margin distinct.
- M2 python | #risk-depth-python, #risk-depth-continuation-python | examples/risk_depth.py | revised | The policy and treaty stages retain separate limits. The cash comments distinguish receipt, maturity and repayment timing. | `annual_cap` carries remaining capacity through ordered events. `transfer_draw` follows historical unpaid. The changed payment raises `required` to eleven. The committed draw stays at ten.
- M2 r | #risk-depth-r, #risk-depth-continuation-r | examples/risk_depth.R | revised | The event calculation precedes the funding exercise. The maturity comment explains why borrowing is needed first. | `annual_cap` governs the sequential recovery. `cash_stages` accumulates dated flows. `transfer_draw` uses historical unpaid and the separate floor. The future catalogue retains year one. The `committed` and `conditional` columns show the June shortfall.
- M2 python | #pricing-python | examples/pricing.py | revised | Gross and ceded events sit between the historical development and pricing stages. The exposure and treaty basis are explicit. | `annual` includes the empty year. `net_loss` subtracts ceded cost before adding treaty premium. A higher treaty cost changes the net rate alone.
- M2 r | #pricing-r | examples/pricing.R | revised | The input block gives the historical and treaty assumptions before the annual pipe. The rate calculations follow the means. | `annual` retains all years. `net_loss` separates the treaty premium. Increasing that premium leaves the gross rate fixed.
- M2 python | #catastrophe-python | examples/catastrophe.py | revised | The funding totals follow the threshold comparisons and precede the fixed checks. The comments separate strict and inclusive cases. | `base` and `higher` reuse the same event rules. `net_q` uses the fourth ordered value of five. A higher insured value leaves the empty year intact.
- M2 r | #catastrophe-r | examples/catastrophe.R | revised | The annual aggregation precedes the exceedance table. The funding totals print before the fixed checks. The order-statistic comment identifies the intended discrete convention. | `exceedance` retains threshold labels. `net_q` is the fourth order statistic. Replacing the higher exposure leaves the base table unchanged.
- M2 python | #risk-python, #risk-cash-python, #risk-liquidity-python | examples/risk.py | revised | The recovery, cash and sale calculations use distinct blocks. The date comparison identifies the funding problem. | `receivable` deducts collections. `cash_scenario` separates stress from premium. `sale_principal` uses the proceeds fraction. Lower collection reduces stressed cash. `trigger_margins` reports the shortfall before the fixture checks.
- M2 r | #risk-r, #risk-cash-r, #risk-liquidity-r | examples/risk.R | revised | The gross and net obligations precede the cash function. The later sale uses its own dated facts. | `receivable` is outstanding recovery. `cash_scenario` returns a comparison by scenario. `sale_principal` converts a gap to face value. A lower sale fraction increases principal. `trigger_margins` shows the deficit before the fixture checks.
- M2 python | #pricing-reserving-depth-python, #legacy-aggregate-python, #legacy-reserve-python | examples/pricing_reserving_depth.py | revised | The aggregate, exposure and delayed reporting stages are separate. The delayed cohort is explicitly conditional. | `fixed_losses` contrasts the random size distribution. `own` and `complement` set both the blend and its biases. `on_level` uses period exposures. `dated_snapshot` filters reports at valuation. Moving a report past year end reduces the observed count.
- M2 r | #pricing-reserving-depth-r, #legacy-aggregate-r, #legacy-reserve-r | examples/pricing_reserving_depth.R | revised | The enumeration, earned periods and delayed claim tables remain distinct. The dated filter precedes the alternative reserve assumptions. | `fixed_losses` uses the two-policy outcomes. `own` and `complement` set both the blend and its biases. `on_level` follows earned premium. `dated_snapshot` separates reports and payments. The prior remains stipulated.
- M2 python | #model-risk-python, #model-decision-python | examples/model_risk.py | revised | The extra peril precedes the model comparison. A comment marks the treaty price in the later decision. | `revised_annual` shows the additional event. `gross_cost` uses the original annual mean for the separate decision. Varying the extra event leaves that base unchanged. The catalogue checks follow the February results.
- M2 r | #model-risk-r, #model-decision-r | examples/model_risk.R | revised | The paired annual tables precede the probability calculation. The later cash comparison starts from the February snapshot. | `summary_years` builds each catalogue. `gross_cost` uses the base table. The revised event changes the comparison without replacing the base decision. The catalogue checks follow the February results.
- M2 python | #credibility-recovery-python, #credibility-cash-python | examples/credibility_recovery.py | revised | The sampling and cash headings distinguish pounds per policy-year from thousands of pounds. The second stage gives explicit dates. | `heterogeneous` and `homogeneous` show the effect of a mismatched complement. `position` keeps uncollected amounts outside cash. A later receipt leaves the liability estimate fixed.
- M2 r | #credibility-recovery-r, #credibility-cash-r | examples/credibility_recovery.R | revised | The comparison returns a named list. The timing code starts with valuation, payment and horizon dates. | `heterogeneous` shows the biased estimate. `position` checks receipt against the horizon. Delaying collection preserves the recognised amount under the stated assumptions.
- M2 python | #transfer-python | examples/transfer.py | revised | The historical and prospective steps are separated by the comment about removing the historical event. | `trigger_gap` compares unpaid with the trigger before the fixture checks. `future_event_mean` enters only the forward price. Increasing it leaves historical unpaid fixed.
- M2 r | #transfer-r | examples/transfer.R | revised | Historical inputs precede the trend calculation. The expense and margin comments explain the pricing denominator. | `trigger_gap` compares unpaid with the trigger before the fixture checks. `future_event_mean` is independent of historical unpaid. A higher trend changes the ordinary projection alone.
- M2 python | #event-transfer-python | examples/event_transfer.py | revised | The ordered code applies the occurrence layer before grouping years. The threshold check follows the annual table. | `annual` reindexes the complete period. A larger event can change aggregate exceedance without changing the zero year.
- M2 r | #event-transfer-r | examples/event_transfer.R | revised | The event pipe and annual summary occupy separate stages. The annual threshold is an explicit input. | `annual` includes the empty year. `year_four` isolates the annual aggregation error. A higher threshold leaves recovery fixed.
- M2 python | #operating-depth-python | examples/operating_depth.py | revised | The mix and reserve examples state their different units. The older cohort comment explains a paid tail applied to the current cohort. | `weighted_average` holds segment costs fixed. `paid_tail` uses the older age-24 amounts. Reversing weights changes the mix without redistributing claims.
- M2 r | #operating-depth-r | examples/operating_depth.R | revised | The separate valuation comment introduces the older rows. The age labels make the comparison explicit. | `summary` exposes the mix. `paid_tail` uses the age-24 row. A different older ultimate changes the paid projection with current paid fixed.
- M2 python | #teaching-repairs-python, #teaching-repairs-continuation-python | examples/teaching_repairs.py | revised | The renewal and reinstatement examples precede the separate financial transfer stage. The input comments distinguish the two books. | `costs` supplies the segment contrast. `present_value` uses the independent discount example. Changing retention weights leaves the discount calculation fixed.
- M2 r | #teaching-repairs-r, #teaching-repairs-continuation-r | examples/teaching_repairs.R | revised | Separate renewal, occurrence and transfer stages expose their own assumptions. The stateful loop makes reinstatement order visible. | `renewal_mix` changes the weighted cost. `present_value` uses a separate amount and rate. A second restoration changes treaty capacity alone.
- M2 python | #syllabus-foundations-python, #syllabus-foundations-credibility-python, #syllabus-foundations-layer-python | examples/syllabus_foundations.py | revised | The simulation, credibility and layer stages distinguish the gross count model from the pricing examples. The comments explain the independent Poisson check. | `counts` includes years without claims. `by_scenario` selects the posterior by name. `base` supplies the exposure-model frequency. `burning_cost` includes the empty year. Changing sample size leaves the layer calculation fixed.
- M2 r | #syllabus-foundations-r, #syllabus-foundations-credibility-r, #syllabus-foundations-layer-r | examples/syllabus_foundations.R | revised | The simulation and posterior tables precede the pricing comparison. The thinning comment explains the discrete quantile. | `counts` supplies the event sample. `credibility` distinguishes the selected sample from its alternative. `base` supplies the exposure-model frequency. `burning_cost` includes the empty year. Changing frequency leaves the historical mean fixed.
- M2 python | #capital-liquidity-python, #capital-liquidity-cash-python | examples/capital_liquidity.py | revised | The dependence comparison precedes the cash scenarios. Payment and repayment are printed as separate stages. | `correlations` identifies the base spread by name. `payment_stage` shows the amount drawn. The `funding` table caps the draw and shows the gap. A delayed receipt changes borrowing in the separate timing case.
- M2 r | #capital-liquidity-r, #capital-liquidity-cash-r | examples/capital_liquidity.R | revised | The separate dependence table and cash pipe make the scenario boundary visible. The repayment stage reports any remaining debt. | `correlations` names both scenarios. `baseline_sd` uses the base scenario for the stress increment. `funding` exposes the facility constraint. `payment_stage` shows actual borrowing for the separate timing case. A later receipt changes cash timing rather than the opening estimate.
- M2 python | #reinsurance-accounts-python | examples/reinsurance_accounts.py | revised | The occurrence and aggregate comparisons precede the inward report and underwriting result. The opening comment fixes reinstatement assumptions. The quota checks follow both the recovery and premium. | `stop_loss` applies to the annual sum. `inward` uses quarter labels. A change to Q2 reporting affects the inward estimate and its unpaid amount.
- M2 r | #reinsurance-accounts-r | examples/reinsurance_accounts.R | revised | The treaty calculations precede the inward report and cash comparison. The quota checks follow both the recovery and premium. The Q2 filter names the delayed quarter. | `delayed_quarter` isolates the observed report. `accounts` compares cash with incurred loss. Changing paid claims changes cash and unpaid, with incurred loss fixed.
- M2 python | - | examples/sync_check.py | exception | The parser and pair checks are distinct from the correspondence test. | `check_pairs` enforces authored adjacency and labels. | Checker only. No published counterpart.
- M2 python | - | examples/test_sync_check.py | exception | Tests separate the synthetic failure cases from the ordinary fixture. | `SyncTests` exercises the checker independently of the primer inputs. | Checker tests only. No published counterpart.
- M2 python | - | figures/check_case_data.py | exception | The check separates literal figure values from reconstructed case results. | `observed` links the reserving development table to the plotted data. | Figure verification only. No published listing.
- M2 python | - | figures/check_new_figures.py | exception | The setup isolates the figure output directory. The comment explains why teaching output is captured. | `output_dir` receives the regenerated figures for comparison. | Figure verification only. No published listing.
- M2 python | - | figures/check_policy_frequency.py | exception | The comment gives the exposure-day basis before the plot comparison. | `days` independently determines the denominator. | Figure verification only. No published listing.
- M2 python | - | figures/check_practical_curve.py | exception | The benchmark values precede byte comparison. | `plot` exposes the indexed curve values at the two limits. | Figure verification only. No published listing.

## Author review for issue #1083

The revised examples carry inputs through to the published result before testing the original fixture. The author inventory covers 61 result families, including 13 quantitative figures. It links the source locations to the Python and R producers, units, rounding, independent targets and input changes. The remaining figure illustrates the control cycle. The independent review of `d746ac2` found duplicated scenario inputs, early fixture comparisons and a missing bend in the limited-loss example. The revised scripts address those findings. This checkpoint covers all 21 pairs and their handoffs. The independent reviewer must reconcile the declaration with the publication and verify each member in both languages.

### Reader checks

- The small policy snapshots use the same reported claims for frequency and severity. A June C1 estimate of £160 gives £360 and £660 incurred and December severity of £180. The two claims and 457/183 policy-years keep frequency at 366/457. Reversing the policy table preserves the original and P002 limit cases at £1,200 and £20,300 gross.
- At £1,210 gross and £500 recovered the matched event contributes £710 net. The full ledger still has £550 net unpaid. The £210 requirement exceeds the £200 facility. July cash of £290 or £40 depends on securing the missing £10 before payment.
- The C2 case increase from £30,000 to £40,000 leaves December unchanged. The two later prices become £840 and £757.50. Ordinary unpaid rises to £95,000. The separate payment sensitivity increases the payment to £15,000 and gives £184,500 unpaid, with stressed closing surpluses of about £598,677 and £568,677.
- The paid diagonal at 165 and 166 gives first links of 603/410 and 604/410. The 2023 projection starts at age 24. Multiply its observed paid value by (517.2/438) × (418/373.2). This gives 218.224243 and 219.546815 in thousands of pounds. The other three projections are unchanged. Total ultimate rises from 797.510417 to 798.832988. Unpaid rises from 70.510417 to 70.832988.
- With a renewal deductible of £1,500, the workshop payments are £500 and £10,500. Expected annual loss is £1,100 and the indication is £1,714.29. The separate alternative stays at £900 expected loss. The changed terms rule out a like-for-like comparison.
- A claim payment of 81 in the separate liquidity vignette gives cash of 100, 19, 59 and 79 in thousands of pounds before borrowing. The receivable remains 60, 60, 20 and zero. The floor requires 11. The committed draw of 10 leaves a shortfall of 1. Conditional funding restores 30. Both paths reach 44 after repayment, but only one meets the floor on the claim date.
- With the facility reduced to £100,000, the original and stressed gaps after drawing are £20,000 and about £51,159. The two funding requirements are £120,000 and about £151,159. A separate comparison varies receipt timing and shows principal repaid and debt outstanding.
- The separate bootstrap gives dispersion 3.571648 for the original 240 and 5.921095 for 260 at 36 months. The independent target uses volume-weighted links, fitted increments and Pearson residuals over three degrees of freedom. The simulation checks use each package's own draws. They recompute the mean and interpolate between ordered totals 1,900 and 1,901. The two residual adjustments remain distinct.

- A selected sample of five gives weight 5/9, cost £511.11 and indication £730.16. The one-observation alternative remains £440. At base exposure frequency 1.3, gross, ceded and retained means are 260, 108⅓ and 151⅔ in £000. The separate catalogue remains at 210, 100 and 110.
- Changing the base correlation to 0.20 gives a spread of √16,000. The stress adds about £33,509 to the payment. The £153,509 requirement exceeds the facility by £13,509. Changing opening cash to £90,000 instead gives requirements of £110,000 and £141,159. After repayment the separate timing examples leave £30,000, £30,000 and £10,000.
- A segment estimate of £700 gives a blend of £475 and biases of −£225 and £75. With high severity £400 in the separate two-policy model, the mean is £250. The random-size and fixed-size exceedance probabilities are 7/16 and 1/4. The seeded simulations give 0.4408125 in Python and 0.4336875 in R.
- Intensity 0.4 gives losses of 48 and 32 at the locations, in £000. The retained annual losses are 0, 80, 100, 200 and 100. Their mean is 96 and rank four is 100. Funding of 131 clears the quantile. The required buffer is 4 and the worst gap after funding only that buffer is 100.
- Moving ten claims gives delayed paid and incurred amounts of £360,000 and £450,000. Chain-ladder and prior-based unpaid estimates are £180,000 and £198,333.33 at factor 1.2, then £315,000 and £306,666.67 at factor 1.5. In the separate practice exercise a case estimate of 32 gives incurred 72 and IBNR 28. The two chain-ladder estimates are 90 and 108, and the prior-based estimates are 92 and 105⅓ in £000.
- With receipt 130 in the frozen cash scenario, net unpaid is 70, stressed surplus is 578.214 and the margin is −1.786 in £000. In the separate timing case, receipt 130 leaves cash 800 and a receivable of 130 at the horizon, then cash of 930 after collection. The allocation and timing differences are 20 and 130.
- A 30% cession gives quota recovery 180, ceded premium 300, commission 60 and net premium 240 in £000. At retention 110 the uncapped recoveries are 90 and 90. The cap gives 90 and 60, raising retained losses from 220 to 250. Changing the first year-four event to 210 gives gross and ceded means of 212 and 102 in the base catalogue and 242 and 112 after adding the omitted event. In the separate transfer, paid 210 leaves 165 unpaid and a gap of 5.
- The limited-loss curve has a bend at 200. Its normalised value is 5/6. Changing the largest severity to 400 gives 5/7 there. The mean recovery on the 100–250 layer remains 250/3 in £000.

### Execution and presentation

At `5f76e88`, replacing 165 with 166 changed the first link while both scripts still accepted the old totals. On the revised scripts, the printed results precede the fixed checks. The 26 revised scripts passed their original fixtures. In 56 one-input runs, both languages printed the linked results before the original comparisons stopped execution. The author compared the named outputs with hand calculations, including the 15 input changes from the independent review. The earlier probes used temporary copies with separate targets. The original profiles use Python data 2.3.3, R graph 4.5.3, Python chain 0.10.1 and R chain 0.2.21. The other 16 scripts retain passing results on the same bytes. Four figure checks passed. The correspondence check covered all 90 listings.

The pinned Pandoc 3.11 build produced 76 HTML headings and 14 images. Chromium 149.0.7827.55 with Playwright 1.61.1 checked the 90 labelled bodies with and without JavaScript, 45 groups, keyboard selection, clicking, the inactive R fragment in the Mack pair and print visibility.

The 200-page XeLaTeX PDF uses 7.5-point highlighted code and 11-point prose. All text boxes fall within the 612 by 792 point sheet. The maximum right edge is 529.51 points. I inspected the changed pages on contact sheets and the curve and its two listings on pages 144–146. The 120 dpi samples on pages 1, 6, 8 and 46 show the opening, tables, frequency chart and R examples. The earlier inspection covers the identical pages. No clipping was visible. The PDF is untagged. Screen-reader testing and renewed external source checks remain outside this pass.

## Post-draft teaching-depth checkpoint

- Draft source revision: `eba6a76426f392ce17160570ccb19fa6b7d05d2a`
- Brief revision reviewed: `general-insurance-code-1083-v3`
- The original case, reader and scope still apply. The author compared the revised inputs, results and interpretations with the earlier source. The independent review must check the teaching and numerical evidence against this revision.

| route_id | brief trace or teaching device | draft locators and transition findings | decision and rationale | scope reduction and effect on reader promise |
|---|---|---|---|---|
| GI-PRICING | Dated reports, exposure and rate selection | Lines 31–165 and 1741–1889 show the observed denominator and two terms for W001. Lines 2139–2444 carry the revised claims into three prices. | Retain the single December loss for both pricing methods. February adds the late report and compares two development assumptions. | None. The indication remains conditional. |
| GI-RESERVING | Dated claim history, projected unpaid and holdout | Lines 482–684 freeze the September projection. Lines 2728–2759 and 2901–3426 separate the fitted triangle, the split and the prior. | Retain the observed cut-off and display the revised allocation before the hand checks. The C2 change leaves December fixed. | None. The small triangle illustrates the selection. |
| GI-CAT | Location damage, policy terms and treaty | Lines 685–828 join damage to policy terms. Lines 4352–4475 distinguish the per-event limit from the annual cap. | Retain the isolated P002 limit case and the ordered cap. The original event alone feeds its funding scenario. | None. The exposure and event assumptions are stipulated. |
| GI-RISK | Gross claims, recovery and stress | Lines 846–1002 reconcile the matched event with its cash position. Lines 7632–7933 show the stress and separate transfer. | Retain the original settlement and shorter receipt as distinct scenarios. The committed draw is capped. A further draw needs separate agreement. | None. The arithmetic covers only the stated flows. |
| GI-AGGREGATE | Frequency and severity, annual count and size | Lines 2178–2184 compare fixed and variable claim sizes. Lines 5135–5294 carry counts through the annual loss simulation. | Retain the zero year and the distinct frequency assumptions. A fixed claim size changes the distribution. | None. The simulation remains illustrative. |
| GI-STOCHASTIC | Development links, uncertainty and bootstrap | Lines 3563–3875 compare the original Mack fit with the added diagonal. Lines 3876–4315 use a separate over-dispersed triangle. | Retain the 165 to 166 challenge. The 2023 projection uses only the remaining links. The bootstrap retains the package-specific adjustments. | None. The sample does not establish predictive coverage. |
| GI-CREDIBILITY | Sampling variation and credibility | Lines 2182–2192 use a segment loss cost for the stipulated blend. Lines 5295–5506 examine sampling error and precision. | Retain the distinction between the selected weight and the posterior calculation. | None. The hypothetical populations remain separate. |
| GI-REINS-PRICE | Occurrence, quota share and aggregate pricing | Lines 5507–6077 compare annual and event bases. The curve includes the 200 bend. The quota calculations share a commission rate and a cost basis. | Retain distinct recovery and premium measures. The aggregate example keeps its own annual losses. | None. The examples omit a market quote. |
| GI-CAPITAL-MODEL | Stress, calibration and validation | Lines 6931–7254 compare model sensitivities. Lines 7632–7933 show period errors and the funding consequence of a changed payment. | Keep the period-level errors. With the original base correlation the conditional stress exceeds the facility by £11,159. | None. The stress is a management assumption. |
| GI-RECOVERABLE-ALM | Historical unpaid, collection and settlement | Lines 6111–6216 explain the timing mismatch. Lines 7491–7504 and 7632–7933 link historical unpaid to the transfer draw. | Retain the receivable until collection. The separate transfer tests the cash floor before and after repayment. | None. The transfer omits financing costs. |

## Historical Post-Draft Teaching-Depth Checkpoint for Issue #1049

The first historical checkpoint below records the earlier evidence at `e7dde11`; the subsequent historical decisions apply to their own revisions.

- Draft source revision: `e7dde11` (`primer_actuarial_general_insurance/primer_actuarial_general_insurance.md`; line locators below refer to that revision).
- Brief revision reviewed: `general-insurance-plan-v1`; this stable identifier names the reviewed plan, not the commit containing this checkpoint. The case contract is `maintenance/docs/plans/general-insurance.case.md`. No source, case or reader promise is altered by this checkpoint.
- Result: **not ready for audit handoff**. Each primary route has a discernible case spine, but the gaps below leave promised reader transitions or teaching devices incomplete. Resolve them in the draft and repeat this checkpoint before independent audit. This is a qualitative comparison, not a claim that the numerical checks or independent audit have passed.

| route_id | brief trace or teaching device | draft locators and transition findings | decision and rationale | scope reduction and effect on reader promise |
|---|---|---|---|---|
| GI-PRICING | Policy and claim records → exposure and time bases → developed/trended loss and catastrophe replacement → gross/net and on-level indication → interpretation → failed assumption and revised selection. | Input and time bases: source lines 11–17, 39–43; frequency/severity identity lines 19–23; ordinary and catastrophe bridge, loads and on-levelling lines 25–37; reconciliation lines 45–49; late report, invalid factor and hypothetical correction lines 51–53; scripts lines 64–174 and 790–878. The reader can follow the synthetic portfolio to its conditional rate and identify the later-age limitation. **Gaps:** GI-C01 promises a contract comparison, but line 5 gives only a fire/deductible contrast and no occurrence-versus-claims-made trigger; GI-C02 promises a worked partial-year policy, while lines 13 and 41 supply a verbal half-year and only full-year code; GI-C05's two-policy fixed-severity enumeration at lines 55–59 does not teach a general random count–severity aggregate construction or compare tail behaviour, and the planned simulation check is absent. GI-C08's stipulated blend at line 59 states fairness and pooling limits but lacks the planned group-level counterexample showing the homogeneity–sampling trade-off. The on-level factor is stipulated (lines 35–37), not constructed from dated rate changes. | Expand these promised teaching transitions and executable checks; keep the linked case, hypothetical factor and gross/net boundaries. Independently review whether the late-report example and dated future-coverage assumptions are sufficiently reconciled for a novice. | None authorised. Retain all concept and route IDs and the existing reader promise. |
| GI-RESERVING | Dated claims → paid/incurred triangles → factor selection and prior → development/Bornhuetter–Ferguson ultimate → IBNR/unpaid → case-adequacy failure and alternative sensitivity. | Definitions and valuation at lines 176–182; reconstruction, paid/incurred tables and missing cells lines 184–204, claim-history scripts lines 224–411; factors/tail lines 194–204; prior and method comparison lines 206–210; £50,000 case change and hypothetical 1.10 sensitivity lines 212–216; expense and salvage boundary lines 218–222. The late report is withheld at valuation and later snapshot reconciled in the script. **Gaps:** GI-C12 promises an altered reporting-process failure; the draft changes case adequacy and mentions reporting speed, but does not show a dated reporting-speed change, diagnose it against the earlier triangle and re-evaluate a justified selection. The alternative factor is expressly stipulated, not a demonstrated correction, so lines 212–216 cannot establish a supported diagnostic-to-correction transition for that promised failure. GI-C09 distinguishes broad IBNR and IBNER in words (lines 178–180), but does not quantify a separate pure-IBNR/IBNER split; the reader may mistake the aggregate bridge for such an allocation. | Expand the process-change diagnosis and a traceable re-evaluation; explain or explicitly demonstrate what the available data can and cannot split. Keep BF prior and tail assumptions clearly hypothetical. | None authorised. No demotion of GI-C09–12 or GI-C21. |
| GI-CAT | Exposure and stipulated event inputs → occurrence losses and treaty recovery → annual maxima/sums → strict/inclusive exceedance steps → interpretation → treaty mistake and value sensitivity. | Input, proxy and finite event-year table lines 413–427; per-occurrence treaty and incorrect annual application lines 429–433; full baseline/higher breakpoints and ties lines 435–476; sensitivity into price and retained stress lines 478–486; scripts lines 488–615; historical recoverable distinction lines 625–629. The stated inputs flow through the catalogue, layer, step tables and downstream quantities, with no calibrated-probability claim. **Gaps:** GI-C13 gives a stipulated intensity–susceptibility product, but does not develop how hazard frequency, spatial exposure and vulnerability uncertainty enter a real model beyond listing omissions; GI-C14 notes sampling/model limits but gives no concrete finite-catalogue uncertainty comparison. The value-only sensitivity at lines 482–484 does not test the planned missing-peril, event-frequency or biased-vulnerability failure, so it is not a correction of those omissions. GI-C24 supplies a single full-collectability recovery and separate shortfall, but not a worked change in treaty allocation or timing to demonstrate why recoverable selection changes independently of gross loss. | Expand a model-input failure and a corrected/re-evaluated event or treaty scenario with traceable consequences; strengthen the recoverable example without claiming full reinsurance reserving. Preserve zero-year denominator, event/annual distinction and historical/future separation. | None authorised. Finite step tables are an alternative to a plotted curve only if the reader can interpret every step; they do not narrow the promised occurrence/aggregate action. |
| GI-RISK | Dated gross/net price, reserve and event inputs → labelled reporting/management measures → cash and stress → management decision → adverse recovery evidence and revised action; separate timing and liquidity. | Purpose and regional boundaries lines 617–623; historical recovery and BF comparison lines 625–629; frozen-snapshot cash scenario lines 631–639; discount, coverage shortfall and dated liquidity lines 641–649; control and exercises lines 651–659; scripts lines 663–788. The £580,000 management trigger and £120,000 recovery scenario show an explicit changed action, and the text labels the C2 omission as counterfactual. **Gaps:** GI-C16–18 distinguishes IFRS concepts and regulatory examples, but has no worked, source-grounded side-by-side accounting-versus-prudential measurement; the nominal cash result cannot fill that role. The cash result assumes all future losses settle and no closing reserves and deliberately freezes known late claim C2, so the reader cannot trace an updated observed portfolio through a fully consistent decision without a second scenario. GI-C22's £90,000/£100,000 gap (line 645) is explicitly not a provision calculation; it signals risk but does not show when a relevant basis would require an additional provision. GI-C23 has a date-mismatch and sale/funding calculation (line 649) but no investment-return/reinvestment comparison. GI-C17 lists drift (line 653) but the worked decision changes recoverability rather than demonstrating a claim-process monitoring loop. | Expand the missing distinctions and a coherent updated-observation-to-decision case, using verified jurisdiction and reporting sources; retain the existing counterfactual as a labelled teaching contrast. Do not equate any simplified measure with IFRS or regulatory capital. | None authorised. GI-C16–18 and GI-C22–23 remain primary. |

### Cross-route and scope decisions

- The worked case is synthetic and stages are executable or illustrative as described in the trace, not measured evidence. Script names in the primer's example manifest identify executable counterparts; their existence is not proof of reader comprehension or a current run result.
- C2's later report is used in the pricing revision (lines 41–53), while the subsequent cash projection expressly freezes the 2024 snapshot and excludes C2 (lines 631–635). The draft labels this counterfactual; it does not yet complete the planned updated-case handoff into the management decision. Do not silently treat the £598,214.29 scenario as the outcome of the revised £741 price.
- The brief's planned timeline, lineage, price build-up, treaty layer and control-cycle figures and an annotated Further Reading section are not present as such. Tables and prose carry parts of those tasks, but their sufficiency and the missing reader navigation/source synthesis need explicit editorial review; no figure or reading requirement is silently waived.
- The proposed sourced qualitative real-world case has not been selected or integrated. The draft's source links do not by themselves provide that case. Resolve the planned fallback or record an authorised scope decision before claiming the planned case requirement complete.
- The existing optional-branch decisions in this brief remain planning decisions, not newly approved reductions. No primary or alternative route, concept ID or reader outcome is demoted or removed here. The original source map, pre-draft status statements and outline describe planning history and need reconciliation when the draft is revised; this checkpoint does not certify their currency.
- Source gap from independent review: the PRA technical-information URL cited at source line 623 supports technical-provision interest rates, not the stated solvency capital requirement buffer claim. Replace or substantiate that claim with a directly supporting current primary source during draft revision; this checkpoint does not verify the remainder of the source map.
- Independent whole-document/source/numerical review, publication accessibility and release gates are separate and have not been performed by this checkpoint. The current published-document registration and incomplete warning must not be interpreted as release readiness.


## Historical Post-Draft Checkpoint: `d4dd963`

- Draft source revision: `d4dd963f1cf329b280f605ad045edf594ca2c5b7`; all source-line locators below refer to `primer_actuarial_general_insurance/primer_actuarial_general_insurance.md` at that revision.
- Brief revision reviewed: `general-insurance-plan-v1`; this stable identifier does not purport to be the commit containing this checkpoint. The case is `maintenance/docs/plans/general-insurance.case.md`. The previous checkpoint at `e7dde11` is historical; its gaps were reassessed against this draft.
- Result: **not ready for independent audit handoff**. Each primary route now has a substantial conditional teaching spine, but the outstanding reader-evidence and planning/source reconciliation items below need resolution or an explicit authorised scope decision first. This checkpoint does not certify calculations, current legal or professional requirements, rendered accessibility, or the independent audit.
- Route modes: the portfolio and scenarios are **synthetic, stipulated examples**; the reader-facing Python/R scripts are manifest-selected executable demonstrations with hand targets. Interpretations and decisions are illustrative. No portfolio, model accuracy or catastrophe probabilities have been measured. The FEMA notice is a historical primary source for a qualitative operational example, not measured evidence for the synthetic portfolio.

| route_id | input → operation → intermediate → result → interpretation → failure and correction | current finding and decision | scope reduction and reader effect |
|---|---|---|---|
| GI-PRICING | Contracts and partial-year exposure (lines 11–19) lead to the dated cohort and late C2 snapshot (47–49); frequency/severity and aggregate construction (23–27, 61–69) feed developed and trended ordinary loss plus the prospective event mean (29–37); rate-period re-rating and pure-premium/loss-ratio reconciliation are at 39–55. Lines 57–59 expose the stale factor and present a hypothetical later-age selection. The complete additional scripts and independent hand targets are at 958–1098. | The previous missing trigger, partial exposure, aggregate enumeration/simulation and constructed on-level examples now appear. GI-C08 explains a chosen weight and alternative group truths (line 69), but the draft does not demonstrate the promised sampling-variation versus homogeneity trade-off with changing observed group samples: the same fixed group estimate is compared with two stipulated truths. A reader sees bias but cannot follow how pooling stabilises a noisy estimate or when that benefit is outweighed. Expand this comparison or record an authorised narrowing before handoff. The source-map and optional GLM navigation issues below also apply. | None made. GI-C01–08 and GI-C20 remain primary; the sample-weight example is not evidence that the 25% weight is calibrated or fair. |
| GI-RESERVING | Claims, case estimates and age-indexed paid/incurred records form triangles (lines 186–214, 240–427); link factors and a stipulated prior produce chain-ladder/Bornhuetter–Ferguson ultimate and unpaid amounts (216–220). Case-adequacy sensitivity is at 222–226; IBNR split and dated C1 reporting delay, stale pattern and hypothetical later-age re-evaluation are at 228–232, with companion scripts at 958–1098; expenses and salvage boundary are at 234–238. | The earlier unsupported reporting-speed transition now has a counterfactual dated input, two methods, conditional revised factor, decision and explicit limits. The zero pure-IBNR/100,000 IBNER split is labelled a counterfactual selection and C2 exposes its failure; it is not inferred from the triangle or presented as a realised split. The 1.50 factor is explicitly hypothetical, not an empirically validated correction. No remaining route-spine gap identified in this checkpoint; independent technical and reader-depth review remains required. | None. GI-C09–12 and GI-C21 stay primary; full stochastic fitting remains the already planned reference-only branch. |
| GI-CAT | Exposure proxy, event construction and gross/ceded/net table are at lines 429–449; annual maximum versus aggregate and strict/inclusive full breakpoints at 451–492. A new omitted peril changes event, treaty, full comparison steps and indicated prices at 494–528; hypothetical Wilson interval and FEMA qualitative case at 530–532; value sensitivity and retained stress at 534–542. Historical event allocation and timing are at 681–687; executable checks at 544–671 and 1100–1247. | Previous omissions have conditional examples: revised strict/inclusive steps preserve the zero-event year, and the interval is explicitly for an iid hypothetical sample, not the curated catalogue. GI-C24's £300,000-to-£240,000 allocation produces a worked recoverable change, but line 687's later-than-horizon receipt is only asserted verbally; the planned executable timing handoff does not calculate both cash-at-horizon and outstanding receivable under that later receipt. Add a dated reconciliation or obtain an explicit scope decision before handoff, so the reader can distinguish collectability, recognition and cash timing rather than infer the accounting result. | None. GI-C13–15 and GI-C24 remain primary; the finite step tables are an illustrated representation, not a demotion to reference-only or a calibrated model. |
| GI-RISK | Purpose boundaries and regional comparison (lines 673–679) precede the historical gross/ceded/net bridge (681–687), frozen-snapshot cash and management response (689–697), and updated C2-to-price-to-decision case (699–705). Timing, conditional provision, investment return and liquidity examples are at 707–721; monitoring and exercises at 723–731; scripts at 735–860 and 1100–1247. | The prior C2 handoff, process-monitoring action, UK PRA citation replacement, unexpired-risk comparison and dated investment/liquidity examples are now present. Lines 677–679 and 711 contrast IFRS and prudential purposes qualitatively, but deliberately do not compute actual IFRS 17 balances or eligible own funds/SCR; that is consistent with the planned exclusion of detailed reporting and must not be re-labelled as a worked compliance calculation. All cash numbers retain the unrealistic stated no-closing-reserves and settlement assumptions. No remaining route-spine gap identified here, subject to independent review of the revised case, source support and hand targets. | None. GI-C16–18 and GI-C22–23 remain primary; detailed jurisdictional filing remains the previously planned reference-only boundary. |

### Concept and scope reconciliation

- Matrix review against the source: GI-C01 at line 11; GI-C02–03 at 13–21 and 45–49; GI-C04–05 at 23–27 and 61–69; GI-C06–07 and GI-C20 at 29–55; GI-C08 at 61–69 (remaining sampling-stability gap above). GI-C09 at 186–192 and 228; GI-C10 at 194–214; GI-C11 at 216–220; GI-C12 at 222–232; GI-C21 at 234–238. These locators identify teaching evidence, not independent verified audit rows.
- GI-C13–15 at 429–542, with GI-C24 at 681–687 (timing handoff gap above); GI-C16 at 673–679 and 711; GI-C17–18 at 689–705 and 723–731; GI-C22 at 707–715; GI-C23 at 717–721. GI-C19 remains reference-only; specialist cautions are distributed through the draft, but the planned boundary decision table is not present. Reconcile this navigation choice during whole-document review, without treating it as a primary-route pass.
- The prior checkpoint's missing qualitative case is addressed by the FEMA notice at line 532 and annotated Further Reading at 1249–1255. The 6 September 2017 Louisiana notice is the source of the historical process example; its indexed PDF text, including the deduction from final settlement, was inspected during drafting and independently located by source review. Some web clients failed on direct re-open; preserve that access limitation and verify an accessible copy during source audit. The notice is not empirical support for the toy numbers.
- The prior PRA link issue was changed in the draft: line 679 cites the Bank of England insurance aggregate report for eligible-own-funds/SCR coverage and separately listed technical provisions. This checkpoint notes the replacement but does not independently certify the entire claim or source's current applicability.
- `general-insurance.sources.md` is a planning crosswalk checked 16 December 2026; it does not yet record the draft's full NIST, FEMA, HMRC, PRA and other source-to-claim locators, editions or individual access results. Refresh and verify that map against the exact revised source before handoff; do not treat indexed snippets or an inaccessible full CAS text as full-document inspection. This is a source-evidence blocker, not proof that any particular cited claim is false.
- The planned timeline, lineage, price build-up, treaty layer and control-cycle figures are not present as such. Prose and tables carry parts of those functions; their substitution, reader benefit and accessibility need an explicit outline/visual decision. The original draft remains marked work in progress. A Further Reading section exists, but whole-document structure and navigation still require review.
- The optional GLM branch was planned as a narrow illustration and link to the GLM primer; the current source provides a credibility illustration but no clear GLM link or interpreted GLM comparison. Decide and record the previously planned optional scope and reader impact; no primary route or stable ID is removed. Other prior optional exclusions (full hazard model, full stochastic reserving and detailed filings) remain unchanged.
- The original outline, unresolved-concept table and case contract describe planning history, including statements that publication examples do not yet exist. Reconcile those artefacts with the actual draft and retain the conditional assumptions and stable IDs; this checkpoint does not silently rewrite history or grant a scope reduction.
- Independent whole-document technical, numerical, source and accessibility review and publication/release gates have not been performed by this checkpoint. No run result, approval to publish, or actuarial sign-off is asserted here.


## Historical Post-Draft Checkpoint: `c3dca3f`

- Historical source revision: `c3dca3f19b74c41cd6eab8656f589f12fb7fb9f1` (`primer_actuarial_general_insurance/primer_actuarial_general_insurance.md`); all source-line locators in this checkpoint refer to that revision.
- Brief revision: `general-insurance-plan-v1`; this stable identifier does not refer to the commit containing this checkpoint. The case contract is `maintenance/docs/plans/general-insurance.case.md`. Earlier checkpoints at `e7dde11` and `d4dd963` remain historical and do not describe the current draft.
- Result: **not ready for audit handoff**. The four primary route spines now have conditional explanations and executable examples, including the two previously flagged C08/C24 gaps. The new transfer exercise has an unresolved time-basis transition: its 4% trend is applied to future cost without stating the interval between its historical and prospective cost dates (lines 1391–1395). State the interval or a clearly defined cumulative adjustment and keep both language examples consistent before claiming the reader can transfer the time-matching discipline. No source or output edit is made in this checkpoint.
- **Additional reader-depth blocker:** at source line 171 the variance of the four outcomes and binomial variance formula are asserted before variance is defined or derived; lines 179–181 then use variance and mean squared error without first explaining squared deviations, averaging and units. The stated reader need not know probability in advance. Introduce and calculate those concepts before using the results, and connect the MSE bias–variance identity to the enumerated outcomes. The same line says a common storm can raise or lower aggregate variation: dependence in general can have either sign, but the example should explain how a shared storm creates positive co-movement instead of suggesting that this mechanism itself typically reduces variation. These unsupported reader transitions block handoff; the present task records rather than repairs them.
- This is a draft-versus-brief comparison, not an independent audit, current source certification, actuarial opinion or release approval. Synthetic values and hypothetical management actions are illustrative; no real portfolio, fitted model or measured catastrophe probability is asserted. The executable scripts and hand targets support arithmetic but do not demonstrate reader understanding or assumption validity by themselves.

| route_id | input → operation → result and interpretation → failure/correction | current finding and decision | scope reduction and reader effect |
|---|---|---|---|
| GI-PRICING | Contract triggers and dates (lines 3–33), frequency/severity (35–39), historical-to-future bridge, gross/net and on-level comparison (41–55), and dated case/revision (153–167). Credibility and two exact sampling populations (169–183) compare variance and bias; scripts are at 185–298, 543–683 and 1288–1385. | The `d4dd963` sampling-stability example is now present: line 179 shows variance reduction and bias under a mismatched complement, line 181 contrasts a matching complement, and the choice of weight remains hypothetical. However, the unintroduced variance and mean-squared-error reasoning at lines 171 and 179 is a reader-depth blocker as recorded above; the figures alone do not teach their construction. The optional GLM connection and local primer link are at line 183 without claiming a fitted model. The new transfer exercise at 1391–1395 still needs a stated trend interval and dated/period basis as above. | None made. GI-C01–08 and GI-C20 remain primary; preserve the manual case and no claim of calibrated credibility. |
| GI-RESERVING | Dated individual histories and paid/incurred triangles (300–328; scripts 354–542) lead to factors and BF prior (330–334), IBNR/unpaid, case adequacy and reporting-delay alternatives (336–346), and expense/recovery boundaries (348–352). The combined pricing/reserving scripts are at 543–683. | The prior reporting-speed and pure IBNR/IBNER concerns remain addressed as counterfactual, explicitly stipulated examples. The later factor is a hypothetical sensitivity rather than an empirical correction. No new unsupported primary-route transition was identified in this comparison; independent substantive and numerical review remains required. | None. GI-C09–12 and GI-C21 stay primary; full stochastic fitting retains its prior reference-only boundary. |
| GI-CAT | Exposure proxy, event construction and treaty (685–705) lead to occurrence/aggregate steps (707–748); omitted-peril correction, revised complete steps, hypothetical sampling interval and FEMA qualitative case are at 750–788; event-to-price/stress handoff is 790–798. Historical recovery allocation and dated cash/receivable comparisons are at 946–954, with paired scripts at 1288–1385. | The prior GI-C24 timing gap is addressed: line 954 and the scripts reconcile gross payment, £150,000 on-time versus £140,000 delayed recovery, horizon cash and remaining receivable. Full collectability, nominal recognition and no other flows are explicit assumptions, not an accounting opinion. No new unsupported primary-route transition identified in this comparison; independent source and method review remain. | None. GI-C13–15 and GI-C24 remain primary; finite steps are an explicit table representation, not a calibrated forecast. |
| GI-RISK | Purpose and jurisdiction framing (929–944) precedes the historical gross/net and recovery comparison (946–954), frozen-snapshot cash and changed-recovery decision (956–964), updated C2 decision (966–972), and discount, provision and liquidity examples (974–988). C2 control-cycle table is at 990–1002; exercises and scripts follow at 1004–1137 and 1139–1385. | The C2 observation now reaches an updated price, cash result and provisional management action with the earlier cash scenario clearly counterfactual. No closing reserves, full collectability and the selected factor are stated assumptions. The comparison at 929–944 and 974–980 explains reporting and prudential purposes but does not calculate IFRS 17 or actual capital; that remains the planned boundary. Independent review must assess the scenario and sourced jurisdiction statements. | None. GI-C16–18 and GI-C22–23 remain primary; detailed accounting and filings remain reference-only as planned. |

### Outline and teaching-device reconciliation

The current reader-facing H2 sequence is Orientation and Status; Policies, Exposure and the Claims Record; Frequency, Severity and the Cost of Claims; From Experience to a Future Indication; Estimating Unpaid Claims; Catastrophe Events and Risk Transfer; From Estimates to Financial Decisions; Putting the Analysis Together; Further Reading. The former standalone executable-check H2s are now H3 children of pricing, reserving or financial decisions; the dated-record comparison and its three subtopics are H3/H4 under the pricing parent. This groups code with the decision it supports while retaining its paired fences. The synthesis and transfer exercise remain a distinct H2 so readers can apply the case to unfamiliar inputs. The original proposed outline above remains a record of planning, not a claim of literal heading identity.

The source now uses an accessible-text policy/claim timeline and lineage table (23–33), purpose/date/basis comparison (937–944), and C2 control-cycle table (990–1002). Existing triangle, event-year and full exceedance-step tables carry the maturity, treaty and occurrence/aggregate comparisons (308–328 and 685–788); prose gives the price and layer build-up. These are **table/prose substitutions**, not a decision to remove any reader outcome or to claim visual accessibility has been independently proven. They avoid redundant diagrams where the exact dated or numeric relationship is the teaching device. Whole-document editorial and accessible-render review must judge their sufficiency; no plot, figure or concept ID is silently retired.

The transfer exercise at 1387–1438 supplies a separate portfolio, worked answer and paired code, but its 4% cost adjustment needs the time-basis repair noted above. The existing qualitative FEMA case at line 788 and annotated Further Reading at 1440–1446 satisfy the planned sourced qualitative fallback in form. FEMA's indexed primary PDF text was inspected during drafting, including its 2017 release and advance-settlement statement; some clients could not reopen the direct URL. Confirm access and support during independent source audit. The notice does not validate synthetic losses.

### Concept, scope and evidence reconciliation

- Stable primary concept coverage: GI-C01 at 3–11; GI-C02–03 at 13–33 and 153–157; GI-C04–05 at 35–39 and 169–175; GI-C06–08 and GI-C20 at 41–55 and 159–183; GI-C09 at 300–306 and 342; GI-C10 at 308–328; GI-C11 at 330–334; GI-C12 at 336–346; GI-C21 at 348–352; GI-C13–15 at 685–798; GI-C24 at 946–954; GI-C16 at 929–944 and 974–982; GI-C17–18 at 956–972 and 990–1002; GI-C22 at 974–982; GI-C23 at 982–988. These are draft locators, not verified audit dispositions. GI-C19 remains reference-only; specialist cautions and Further Reading are distributed rather than a separate decision table.
- The optional GLM branch is now a compact explained connection and link at line 183. It supports the existing manual route and does not claim to fit or validate a GLM; formal model fitting and detailed comparison remain the pre-existing specialist boundary. The earlier unresolved concept rows in the historical planning table record the design problem, not an instruction to reintroduce a full syllabus.
- The source crosswalk has a draft-claim reconciliation bound to `4a6043b`, including FEMA indexed access and the replacement PRA source; the current source was reorganised and extended after that revision. Rebind its claim locators and verify any new or moved source and the actual version/access status before independent source conclusions. In particular, do not claim a full-text inspection where only an abstract or search excerpt was available. The previously flagged PRA technical-information URL is no longer the citation for SCR coverage (current line 935).
- The case's original trace and feasibility probes remain historical planning evidence. Its current implementation note identifies where the published draft carries the same synthetic case and where the frozen snapshot, updated C2 scenario and transfer exercise diverge. No observed portfolio or validated model is claimed.
- The independently reviewed publication, mathematics, accessibility and release gates are not discharged by this checkpoint. In particular, the PDF is untagged and interactive accessibility has not been established here. Preserve the draft's work-in-progress status and do not open a release audit as ready while the explicit transfer time-basis blocker or source-evidence rebinding remains unresolved.


## Historical Post-Draft Checkpoint: `dd33852`

- Historical source revision: `dd338525901abb22a0a735d09fbf3bc09a68a5bc`; locators refer to `primer_actuarial_general_insurance/primer_actuarial_general_insurance.md` at that revision. Brief revision remains `general-insurance-plan-v1`; this is not a self-referential commit identifier. The preceding checkpoints retain their historical findings and line numbers.
- Decision: **ready for qualitative post-draft handoff to independent review**, subject to that review and the separate release gates. The three reader-transition blockers recorded at `c3dca3f` are resolved in source; the claim/source navigation map is rebound below and in the source plan. This is not an independent audit, source recertification, actuarial opinion, accessibility pass or approval to publish. The primer remains explicitly incomplete.
- Variance is introduced from four squared deviations and their average before the binomial identity (171–173). Mean squared error is calculated from the two actual errors, then reconciled to variance plus squared bias (181); the contrast and limits follow (183). The common-storm example specifies positive co-movement, while other dependence can reduce variance (173). The transfer specifies a 31 December 2024 valuation, 1 March 2025–1 March 2026 future coverage and a stipulated one-year average-cost-date interval with no duplicate inflation (1401–1403).

| Route | Current input → operation → result, interpretation and correction | Decision and boundary |
|---|---|---|
| GI-PRICING | Contract and timeline 11–33; frequency, severity and price 35–55; dated ledger, reconciliation and revised selection 153–167; uncertainty, credibility, exact variance and MSE 169–185; corresponding checks 187–302 and 547–687. Transfer inputs and answer 1395–1405, paired code 1407–1446. | Previously blocked probability and transfer transitions now have explicit arithmetic and bases. Weight, cost dates and factors remain stipulated, not calibrated; independent reader and numerical review remains. GI-C01–08 and GI-C20 retained. |
| GI-RESERVING | Claims definitions and dated paid/incurred triangles 304–332; factors and BF prior 334–338; case inadequacy, IBNR split and delayed reporting with hypothetical re-selection 340–350; expense and recovery boundary 352–356; record reconstruction and paired checks 358–687. | The failure and conditional re-evaluation remain visible; assumed prior, split and factor are not observations or validated corrections. GI-C09–12 and GI-C21 retained. |
| GI-CAT | Exposure and stipulated event catalogue, occurrence treaty and complete step tables 689–753; omitted peril, corrected steps, hypothetical sampling interval and FEMA qualitative case 754–792; downstream price and stress 794–802; recovery allocation and dated cash/receivable reconciliation 950–958. | Zero-event year, strict and inclusive thresholds, and separate historical/prospective periods remain explicit. Finite catalogue and source-led case do not establish calibrated probabilities. GI-C13–15 and GI-C24 retained. |
| GI-RISK | Reporting/prudential purpose and jurisdiction comparison 933–948; historical recoverables 950–958; frozen snapshot and updated C2 management decisions 960–976; time, provision, investment and liquidity 978–992; monitoring and control cycle 994–1006. | C2 evidence reaches a re-selection and provisional decision; simplifications and no-closing-reserves assumption remain material. The examples are neither IFRS 17 measurements nor regulatory capital. GI-C16–18 and GI-C22–23 retained. |

The table/prose substitutions, optional GLM connection, and concept/outline decisions in the preceding checkpoint continue unchanged; the extra four source lines shift subsequent locators. The FEMA notice is a historical Louisiana source, not a calibration dataset: indexed primary PDF text was inspected during drafting, while some direct access attempts failed. The revised source crosswalk preserves the earlier source-access qualifications; professional applicability and accessibility need independent verification. A pinned example/build/QA run was reported for the source revision, but passing arithmetic and rendering checks does not prove reader comprehension, assumptions or source validity. The PDF remains untagged and interactive accessibility was not established. Independent technical, numerical, source, visual/accessibility and publication reviews remain outstanding.


## Historical Post-Draft Checkpoint: `411d6d8`

Source revision `411d6d8037d142d74e562230e16ca1e7f299ef42`; brief revision remains `general-insurance-plan-v1`. Earlier route, concept, outline and scope decisions remain as recorded at `dd33852`; their source locators before line 1448 are unchanged. The prior assessment overlooked the brief's distinct promise of an unfamiliar event-year exercise. The new exercise resolves that omission without changing the existing main case.

| Route | Current teaching transition and decision |
|---|---|
| GI-PRICING | The 1399–1446 independent transfer continues from dated unpaid claims to prospective price and management trigger; trend interval and basis remain stipulated. No new gap identified in this bounded comparison. |
| GI-RESERVING | Claims-to-triangle and factor-to-unpaid transitions remain at 304–356, with the dated-record checks at 358–687. The stipulated alternative and split remain sensitivities, not validated estimates. |
| GI-CAT | The main event-year and treaty route remains at 689–802. The distinct GI-C14/15 transfer at 1448–1456 gives four new event years, asks for strict and inclusive occurrence and aggregate proportions and per-occurrence treaty recovery, derives annual maxima/sums and ceded/net outcomes, diagnoses annual-total treaty application and corrects it. The zero year and tied threshold are explicit. Complete paired code and independent expected counts/recoveries follow at 1458–1499. The catalogue is stipulated, not a calibrated probability model; actual treaty terms require evidence. This supplies the previously missed reader exercise rather than reducing the promise. |
| GI-RISK | Reporting, recoverables, updated C2 and control-cycle handoffs remain at 933–1006. Their management and reporting boundaries are unchanged. |

**Handoff decision:** qualitative post-draft comparison is ready for independent review, with no remaining blocker identified in this bounded reassessment. This is not an independent audit, actuarial opinion or release approval. Independent review must assess the whole reader route, mathematics, sources, visual/accessibility and release gates; the PDF remains untagged and interactive accessibility has not been established. The synthetic and jurisdictional limitations and source-access caveats recorded at `dd33852` remain. Further Reading now begins at 1501; the source map records its shifted citations.


## Historical Post-Draft Checkpoint: `0251257`

Source revision `0251257290c8679082858377a024c5e3bdfd4041`, SHA-256 `494c589232e85c73e6f001ff1749f7dab8d6cd1adb6f25ee440cecbf9519e430`; brief revision remains `general-insurance-plan-v1`. The source diff from `411d6d8` changes only the status paragraph at line 7: it describes the existing coverage and completed independent review while retaining the incomplete-draft and not-publication-ready warning. The synthetic and non-calibrated boundaries remain explicit. This corrects a stale claim that later subjects were still forthcoming; it does not assert owner review or release approval.

No source lines were added or removed. The prior route locators and scope decisions at `411d6d8` remain applicable to the unchanged text: GI-PRICING 1399–1446, GI-RESERVING 304–356 and 358–687, GI-CAT 689–802 and 1448–1499, and GI-RISK 933–1006. This is a scoped opening-status comparison, not a fresh whole-document audit or re-verification of those carried-forward teaching judgements. The independent audit records the actual review, its source binding and remaining gates separately. The qualitative planning handoff remains coherent; release is not authorised and final-head checks remain outstanding.


## Historical Post-Draft Checkpoint: `a5b1557`

Source revision `a5b1557178e63f1d38bf54b6cd4a3c456428b10c`, SHA-256 `aae61bb26d18b2f6bfd2faa16c36f1281c140148f88010505abb52db96f2823a`; brief revision remains `general-insurance-plan-v1`. The source diff from `0251257` changes only line 7: publication wording removes draft-status and outstanding-approval statements while retaining the case description and synthetic, uncalibrated and professional boundaries. Publication preparation is authorised; this planning note does not certify final CI, evidence binding, source applicability or release readiness.

No source lines were added or removed. The prior route locators and scope decisions remain applicable: GI-PRICING 1399–1446, GI-RESERVING 304–356 and 358–687, GI-CAT 689–802 and 1448–1499, and GI-RISK 933–1006. This is a scoped comparison of the opening, not a fresh whole-document audit or re-verification of carried-forward teaching judgements. Consult the independent audit for its exact revision, evidence and release gates; earlier incomplete-draft statements in historical checkpoints describe their dates, not the current publication wording.


## Authorised Reader-Depth Expansion

The original reader promise was a substantial, accessible treatment enabling a technically literate non-actuary to follow decisions and their limits, not just definitions and calculations. The earlier independent audit pass addressed the then-recorded route and concept criteria at its named revision; subsequent reader feedback identified material depth gaps those criteria did not capture. Preserve that pass as historical evidence, not proof this expansion has been delivered. The present section is a plan, not an audit or a claim that the following examples have been implemented. Retain all primary routes, stable GI-C01–24 IDs, existing substantive material and the original case catalogue. No PR or push is part of this planning task.

### Expanded dependency-led outline

1. **Operating model and contracts (GI-C01–03, GI-C17):** show quote → bind → earn → report → assess/pay → recover → close/reopen with underwriting, claims, finance and reinsurance handoffs. An illustrative ownership/exception ledger records effective date, version, reconciled totals, escalation, decision and follow-up. Explain how a late correction changes later snapshots rather than rewriting the earlier valuation.
2. **Pricing and mix (GI-C02–08, GI-C20):** follow earned exposure by segment and date to comparable cost level, separate rate change from mix and loss trend, derive a current-rate premium and compare loss-ratio and pure-premium indications. Make the denominator and time interval visible; diagnose an apparent portfolio improvement caused solely by changed mix before choosing an action. Show selection uncertainty, adverse selection and expense bases, not a universal fairness or rate-filing rule.
3. **Claims and unpaid (GI-C09–12, GI-C21):** build matched paid, case and incurred triangles, interpret how settlement speed or case adequacy changes their signals, compare volume-weighted paid and incurred development and BF using a genuinely separate prior, and document a selected range/decision rather than implying the method chooses itself. Include reported/not-yet-reported, reopened claims, tail, expenses and recoveries with dates and missing lower triangle cells. Demonstrate a process change, stale selection, revised assumption and re-evaluation; no toy factor is a calibrated estimate.
4. **Catastrophe and validation (GI-C13–15, GI-C24):** retain the original catalogue and full OEP/AEP steps. Add location exposure → event damage → policy deductible/limit → occurrence aggregation → treaty → annual retained loss, plus a shared aggregate cap sensitivity. Separate implementation tests, input reconciliation, independent historical/holdout comparisons, sensitivity, structural uncertainty and governance. Sparse evidence cannot validate a tail or a physical model.
5. **Risk, reporting and operations (GI-C16–18, GI-C22–24):** compare future pricing, incurred unpaid, coverage liability, accounting and prudential measures on explicit dates and bases. A dated stress combines gross claims, delayed recovery, asset maturity, management limits, delegated authority and contingency; reconcile cash and receivable without adding expected losses twice. Distinguish forecast from observed settlement and management threshold from applicable rules; show limitations of simplified IFRS and capital discussion.
6. **Unfamiliar end-to-end transfer:** provide independent data and a worked solution requiring exposure, ultimate/unpaid, prospective price, per-event treaty, annual OEP/AEP and dated liquidity/decision, including an intentional error and correction. Cross-reference earlier methods but make the required inputs self-contained; require judgement on missing terms and evidence, not only arithmetic.

The companion case plan gives provisional inputs and hand targets. Implement complete standalone Python and R programmes matched to full displayed fences through the existing manifest and fail-closed map; derive and document independent hand targets and edge cases before coding, check both languages in pinned runtimes and no network, then build source/HTML/PDF together. Preserve uncertainty and scope boundaries; authoritative source checks must be dated and specific, not inferred from code agreement. After expansion, complete the route-by-route post-draft checkpoint and independent audit against the exact revised source, then render, accessibility, link and final-head release checks.


## Historical Expansion Post-Draft Checkpoint: `788d91d`

Source revision `788d91d994a0c139a5883f0a03747a16a4b38555`, SHA-256 `bce910ab12c57b5a70d59960cb357233cc3f35e73f0059b25c6b0520c7ad87bb`; expanded plan baseline `db39e69`, stable brief `general-insurance-plan-v1`. Earlier post-draft checkpoints and prior independent audit remain historical; this is a source-to-plan comparison, not an independent audit or release decision. Reader-facing examples and assumptions are synthetic, not observed or calibrated.

**Handoff verdict: not ready for full independent audit handoff.** The expanded outline has three unresolved handoffs, including the unfamiliar end-to-end exercise to connect its own inputs to a dated liquidity decision. At 1636–1644 the new book transfers historical unpaid, prospective price, event exceedance and treaty correction, but supplies no claim payment, recovery dates, starting cash or threshold and asks only what further information is needed. A separate hypothetical liquidity vignette at 1121–1127 does not make that decision for the unfamiliar book. Add consistent dated cash/receivable inputs and a worked decision and correction with matching independent checks, or obtain an explicit scope decision; do not silently treat the separate vignette as the promised integrated handoff.

Two further expanded-plan handoffs are incomplete. First, the mix example at 71–79 increases the average cost from £140 to £260; it does not demonstrate the promised **apparent improvement caused solely by changed mix**, or the specific decision that follows from diagnosing that improvement. Add a consistent opposite-direction scenario with a worked interpretation and action, without implying the existing calculation is wrong. Second, the dated asset maturity example at 1119 and delayed-recovery scenario at 1121–1127 are separate; the plan promises a combined stress connecting both with a management threshold, authority and contingency. The separate examples do not show whether an asset matures before the delayed recovery or a claim payment, so a reader cannot evaluate the combined timing decision. Add a consistent joint schedule and worked response, avoiding double counting and unsupported accounting claims. Both block the planned handoff.

The reader route also needs a navigation review: long complete code listings interrupt the narrative between related explanations (for example 81–175 before the dated price check, and 394–726 before the expanded mix/reserving checks). The figures and examples must remain intact; assess integrated headings, explicit cross-references or placement without deleting complete code. This is a structural review concern, not a finding that a particular reorganisation is already required or that a visual audit has passed.

| Route | Source trace: input → operation → result → interpretation/failure/correction/limit | Comparison against expanded plan |
|---|---|---|
| GI-PRICING / operations | Contract and earned exposure 11–33; quote, bind, claims, finance and reinsurance ownership, C2 exception and dated decision 35–45; frequency/severity 47–51; prospective price and on-level 53–67; mix, segment movement, one-year trend, pure-premium/loss-ratio reconciliation and misleading comparison 69–79; ledger correction 177–191; paired arithmetic checks 727–798. | Source now has the requested operational and mix reasoning, including 3 February exception deadline, frequency/severity drivers and conditional decisions. The new mix fixture is separate from the main case; its selected rates and trend are illustrative. Assess whether the non-actuary can follow the sequencing in independent review. GI-C01–08, GI-C17 and GI-C20 retained. |
| GI-RESERVING | Claims definitions and dated paid/incurred record → triangles 328–356; selected factor and BF 358–362; case/reporting process failure and hypothetical 1.50 re-evaluation 364–374; separate paid/incurred conflict, prior and 1.20 alternative 376–388; expense/recovery boundary 390–394; complete examples 396–798. | The reader sees paid ultimate below incurred, investigates negative IBNR, compares prior-based estimate, and distinguishes evidence for settlement speed from case adequacy; assumptions and lack of calibrated bounds are explicit. Further independent reader and numerical review remains; GI-C09–12 and GI-C21 retained. |
| GI-CAT / model validation | Main catalogue and event treaty 800–820; two-location damage → policy deductible/limit → occurrence/treaty and annual recovery cap 822–828; finite occurrence/aggregate steps 830–872; omitted-peril correction and uncertainty 873–911; implementation/input/output validation, matched residual counterexample and action 913–919; price/stress handoff 921–929; paired added checks 1646–1759. | Inputs, intermediate financial terms, failure and re-evaluation are taught without calibrating a physical model. Original catalogue retained; cap is an explicitly separate contract, not conflated with reinstatements. Model validation's small invented series and ASOP 56 jurisdiction limit are explicit. Independent source and numerical review remain; GI-C13–15 and GI-C24 retained. |
| GI-RISK | Reporting/purpose comparison 1060–1075; historical gross/net and alternative allocation/recovery timing 1077–1085; frozen and C2-updated cash decisions 1087–1103; discount/provision/ALM 1105–1119; dated £000 recovery, cash floor, management escalation and reporting limits 1121–1127; control cycle 1129–1141; paired calculations 1646–1759. | The separate vignette distinguishes cash and receivable, date and decision, and explicitly avoids IFRS/SCR or legal claims from toy values. Roles, recognition, collectability and floor are stipulated. It does not complete the unfamiliar exercise's own handoff identified above. GI-C16–18 and GI-C22–24 retained. |
| Cross-route synthesis | Existing price/unpaid and event exercises 1534–1634; new unfamiliar integrated book 1636–1644; paired Python/R 1646–1759. | Historical ultimate 120/unpaid 60 → ordinary 84 → prospective loss 100 → £666.67 rate; separate three-year event maxima/sums and event treaty correct annual-application error. The mean allowance is expressly independent of that catalogue. Dated liquidity/management decision remains missing as stated above. No existing teaching route or stable concept ID is demoted. |

The full manifest and correspondence checker ran in pinned Python 3.12.15/R 4.5.3 during implementation; 24 examples, sync, seven checker unit tests, pinned render, automated render QA and offline link/lint checks were reported passing. A later one-sentence unit clarification was followed by rebuild/sync/render QA, not a new whole-document audit. Sampled PDF pages included the expanded routes and code; the PDF is untagged and interactive accessibility was not tested. These implementation reports check arithmetic/outputs, not reader comprehension or professional validity. The source map records prior source inspections and outstanding independent claim/version checks; no new external source verification is asserted in this checkpoint.


## Historical Expansion Post-Draft Checkpoint: `b125cc6`

Source revision `b125cc644278b6fe0556fe37b4bb25e001c8ad75`, SHA-256 `fea3ad84b145687494da447dc4ab5862156d0f0267e8aeba9278032b46be803f`; expanded plan `db39e69` and stable brief `general-insurance-plan-v1`. The prior `788d91d` checkpoint and its three blockers remain a historical record. This scoped source-to-plan reassessment is not an independent audit, actuarial opinion or approval to release.

**Handoff decision: ready for independent qualitative audit.** The three previously identified missing handoffs now have conditional inputs, operations, results, reader decisions and limits. No remaining route-spine blocker was identified in this comparison. An independent reviewer must judge the whole expanded reader journey and numerical/source evidence; passing code and this checkpoint do not establish that it teaches effectively or that release gates are satisfied.

| Route | Current teaching path, locators and boundaries |
|---|---|
| GI-PRICING / operations | Contracts and exposure 11–33; quote/bind, claims, finance/reinsurance, C2 exception and deadline 35–45; frequency/severity 47–51; pricing and on-level 53–67; mix/trend and pure-premium/loss-ratio reconciliation 69–81. At 73 the reverse mix lowers average loss cost £260 to £140 with unchanged segment costs, warns against attributing the result to better underwriting, and directs segment, renewal and selection investigation. Date/basis, no fitted rates and local classification constraints remain. Complete paired checks 729–805; C2 price failure/revision and uncertainty 179–211. |
| GI-RESERVING | Claims definitions and dated paid/incurred records → triangles 330–358; BF prior and process-change sensitivity 360–376; paid/incurred conflict, prior, conditional selection and evidence distinguishing case adequacy from settlement speed 378–390; expenses/recoveries 392–396; paired record and diagnostic code 398–805. A hypothetical factor and tiny cohort are not calibrated bounds; negative IBNR warrants investigation, not automatic rejection. |
| GI-CAT / model validation | Event-year catalogue and occurrence treaty 807–827; location damage, policy terms and annual cap 829–835; OEP/AEP steps and omitted peril 837–918; purpose/input/implementation/output validation and investigation 920–926; catastrophe price/stress handoff 928–936. The toy financial module is not physical calibration, and a matched three-period example cannot validate a tail. Risk example code 1661–1807; original event catalogue retained. |
| GI-RISK | Reporting, prudential and management purposes 1067–1083; historical gross/net recoverable 1084–1093; dated cash and C2 decision 1094–1111; discount, provision and ALM 1112–1127. At 1134–1136 a separate joint stress follows 100 cash, claim 80, 25 asset maturity and delayed 60 recovery through a 30 floor, hypothetical 10 facility, authorised repayment and contingency; the receivable is not cash and no IFRS/SCR result is asserted. Monitoring and control cycle 1140–1153; paired checks 1661–1807. |
| Cross-route synthesis | Existing transfers 1545–1645; unfamiliar book 1647–1659 connects earned exposure, unpaid and price to event/annual exceedance and treaty correction. Its own historical claim payment and historical receivable produce a £30,000 facility need at the floor; on later receipt full repayment would breach that floor, prompting a conditional management response. Historical and future treaty flows are separate. The independently specified prospective catastrophe mean is not derived from the three-year catalogue. Paired checks 1661–1807. |

Earlier navigation concern has a concrete mitigation: source 85 links past the pricing listings to the dated price check, source 396 links past the reserving listings to catastrophe, and source 81 links to the mix/development checks. Full code is retained. Offline links passed during implementation; interactive keyboard, screen-reader and focus behaviour were not tested. Independent structural review should judge whether the jump links and ordering suffice; this checkpoint does not mark accessibility as passed.

Implementation reported all 24 pinned Python/R examples passing, seven correspondence unit tests, sync, pinned render, automated render QA, offline links, Markdown/spelling/prose lint and `git diff --check`. PDF sample pages 10, 33, 53–54 and 67–69 covered the repaired material and code; PDF is untagged and interactive accessibility untested. The linked source map records prior primary-source verification and remaining access/version limitations; this checkpoint does not represent renewed external verification.


## Historical Expansion Post-Draft Checkpoint: `c10baa3`

Source revision `c10baa399be2caad110ddc28cfaca41448e3e4d4`, SHA-256 `667ca74eec723190e855a61a4e0696cf91d3af22403aa074e2f102ace744fad6`; stable brief `general-insurance-plan-v1`, expansion plan `db39e69`. The earlier audit and the `b125cc6` checkpoint missed the Style Guide M9 user-facing requirement: ordinary prose separated equivalent language blocks, so HTML did not form tabs. That is a presentation and interaction finding, not evidence that the earlier content or arithmetic was false. It is now repaired in source; preserve the historical audit and its actual scope rather than retroactively asserting it checked M9.

**Handoff decision: ready for independent qualitative audit**, subject to whole-document content, presentation, source and release review. This planning comparison is not an independent audit or release approval. All 12 equivalent Python/R pairs have explicit language labels, adjacent blocks and preserved complete scripts; PDF shows both sequentially. The risk-depth R label uses a PDF-only page break to keep it with its listing. The template creates HTML tabs on the rendered page, rather than relying solely on source adjacency.

| Route | Current source trace and conditional boundaries |
|---|---|
| GI-PRICING / operations | Contract/exposure 11–33; operations and C2 as-of reconciliation 35–45; frequency, price and on-level 47–67; mix/trend and apparent improvement 69–81; dated price, revision and uncertainty 183–215; paired checks 745–825. No calibrated rates or mandatory fictional roles. |
| GI-RESERVING | Definitions, triangles and BF 338–373; process change and conditional re-selection 374–384; paid/incurred comparison and diagnostic evidence 386–398; expenses/recovery 400–404; paired record and diagnostic code 410–825. Factors and prior remain stipulated; negative IBNR requires investigation. |
| GI-CAT / validation | Catalogue and occurrence treaty 827–847; location/policy terms and capped treaty 849–855; OEP/AEP, omitted-peril correction and finite-sample limits 857–938; model validation 940–946; price/stress handoff 948–956. Independent risk checks are at 1705–1859; no physical calibration or tail validation claimed. |
| GI-RISK | Reporting purposes 1091–1107; recoverable and cash/C2 decisions 1108–1135; discount/provision/ALM 1136–1151; combined maturity, delayed recovery, threshold, funding and contingency 1152–1163; monitoring 1164–1177. Terms, cash and receivable remain explicitly stipulated and not an IFRS/SCR calculation. |
| Cross-route synthesis | Existing transfers 1581–1689; integrated unfamiliar book and its own dated settlement/receivable/borrowing decision 1691–1703; complete paired checks 1705–1859. Historical and future treaty flows are separate; the future mean is independent of the three-year catalogue. |

The implementation reported all 24 pinned Python/R examples, sync, seven checker unit tests, pinned HTML/PDF build, render QA, offline links and lint passing. On the final HTML, Playwright 1.61.1 / Chromium 149 checked 12 pairs, labels, selected/hidden states, ARIA relationships, arrow/Home/End navigation, an R fragment, an accessibility-tree sample, and JavaScript-disabled visibility; the general browser QA checked skip link, landmarks and contents controls. These are scoped browser observations, not accessibility certification: representative screen-reader and assistive-technology tests were not performed. PDF is untagged; sampled pages and the final language-label break were inspected or text-checked, not an exhaustive visual audit. Source access/version caveats remain in the companion source map; no fresh external source audit is asserted.


## Independent Promise Inventory and Correction Plan: `c10baa3`

Inventory constructed from the available user request, the whole tracked brief including original and expanded outlines, scope, exercises, matrix and route traces, and the teaching-case contract; source revision `c10baa399be2caad110ddc28cfaca41448e3e4d4`, brief `general-insurance-plan-v1`, plan baseline `db39e69`, audit `62ce6b8`, workflow `af2e179`. Stable IDs are retained. The original source exclusions remain: no full hazard or engineering model, comprehensive filing/accounting implementation, all specialist lines, or qualification promise. Previously recorded audit pass is withdrawn; this inventory is planning analysis, not a fresh independent audit. Historical checkpoints remain historical.

Each row names a distinct material action; combined IDs share a connected action rather than asserting that one example clears all actions under those IDs. `Present` means a candidate teaching passage exists, not verified audit status; `gap` means the promised action lacks sufficient support; `not checked` means this bounded planning comparison cannot establish it. Example challenges and expected answers are reviewer probes, not a requirement for a new exercise at every row. All limits and interpretations below remain conditional.

| Route / concept IDs and material promise | Unfamiliar challenge → expected answer and limit | Current source evidence / disposition |
|---|---|---|
| GI-PRICING C01: cover and parties, occurrence/claims-made | Event before expiry, claim after: occurrence may respond; claims-made depends on report/retroactive terms. | 3–11; present, wording and jurisdiction limit. |
| GI-PRICING C02: earn partial exposure | Combine two unequal coverage periods; add earned fractions, not policy counts; seasonal risk can defeat uniform earning. | 13–17; present worked case; independent transfer practice gap below. |
| GI-PRICING C03: classify and reconcile dates | Late report belongs to earlier accident cohort but later reported snapshot; never backdate knowledge. | 19–45, 183–187; present C2 workflow; historical/future records remain separate. |
| GI-PRICING C04: frequency × severity | Consistent counts/loss/earned exposure yield loss cost; reported count may be immature. | 47–51; present identity; richer model derivation below remains depth review. |
| GI-PRICING C05: probability, mean, variance, dependence and tail | Same mean with different severity distributions can have different exceedance; common shocks alter dependence. | 199–209; present discrete enumeration, variance and limitations; broader frequency/severity reasoning marked not checked against comparator below. |
| GI-PRICING C06: maturity vs future cost trend | Develop historical claims then trend between stated average cost dates; avoid duplicated inflation. | 53–61, 183–197; present conditional bridge; factors are selected, not observed truth. |
| GI-PRICING C07: price, expenses, margin and profit | Divide expected loss by premium share left for loss; a fixed expense has a different base. | 57–61, 77–81; present; no automatic filed rate. |
| GI-PRICING C07/C20: on-level and loss-ratio reconciliation | Re-rate historical exposures at current rates; compare comparable gross/date/exposure bases with permissible loss ratio. | 63–67, 189–193; present; mix and premium trend are distinct. |
| GI-PRICING C20: unusual historical catastrophe | Remove historical catastrophe from ordinary cost before separately adding future allowance; periods differ. | 53–59; present demonstration; unfamiliar correction practice below is gap. |
| GI-PRICING C08: credibility, comparability and fairness | A noisy small group may gain stability from a comparable complement but a mismatched complement adds bias; weighting does not prove fairness. | 201–213; present exact scenarios, stipulated weight. |
| GI-PRICING C08/GI-RISK C17: adverse selection and insurance cycle | Distinguish a changed mix from differential take-up within price/risk groups; follow renewal, cost and pricing feedback without assuming an inevitable spiral. | 75–81, 1166 mention mix/selection but do not teach mechanism or cycle; **gap**, reader cannot explain/act on renewal evidence. Expand using stipulated comparable groups and a feedback narrative. |
| GI-RESERVING C09: claims bridge | From paid, case and ultimate compute incurred, broad IBNR including IBNER and unpaid separately; split pure IBNR only with additional evidence. | 338–344, 380; present, terminology and estimated split vary. |
| GI-RESERVING C10: reconstruct paid/incurred triangles | Aggregate dated claim records by cohort/age, with future cells missing rather than zero. | 346–366, 410–597; present paired reconstruction, synthetic compressed records. |
| GI-RESERVING C11: select development, tail and BF prior | Compare paid/incurred maturity and independent prior; ultimate minus paid gives unpaid; no tail=1 without evidence. | 360–372, 386–398; present conditional comparisons; factor/prior not calibrated. |
| GI-RESERVING C12: changed process and revised decision | A slower report process invalidates a prior maturity pattern; compare alternative selection/BF and investigate rather than release difference. | 374–398; present worked diagnosis; unfamiliar independent practice below is gap. |
| GI-RESERVING C21: ALAE/ULAE | Classify a claim-specific adjuster invoice versus shared claims operation, reconcile both without double counting. | 400–404 names allocated/unallocated but does not explain classification; **gap**, reader cannot make the promised distinction. Expenses/gross/net depend on purpose. |
| GI-RESERVING C21: salvage/recoveries | Distinguish claim expenses, salvage and reinsurance; check whether already included and when collectible. | 400–404, 1108–1117; present boundary calculation; no universal presentation rule. |
| GI-CAT C13: hazard, exposure, vulnerability and policy | Trace event intensity and location susceptibility to damage, apply policy deductible and limit before treaty; no toy physics claimed. | 827–855; present two-location handoff; spatial model depth below not checked. |
| GI-CAT C14: event vs annual distribution and uncertainty | Given zero and multiple-event years, compare maxima/sums and strict/inclusive thresholds; empirical proportions do not validate return periods. | 857–938, 1634–1689; present tables and transfer; finite catalogue is stipulated. |
| GI-CAT C15: occurrence layer and exclusions | Apply retention/limit per occurrence, compare annual cap and recoverability; occurrence wording matters. | 843–855; present layer and cap; distinct reinstatement promise remains gap below. |
| GI-CAT C15: reinstatement | After one layer is exhausted, explain whether and on what terms cover is restored before a later event; compare no reinstatement and one stipulated restoration, premium if specified. | 847, 855 name/exclude reinstatements but do not explain mechanism; **gap**, later event protection cannot be evaluated. |
| GI-CAT C24: unpaid recovery | Distinguish gross unpaid, ceded ultimate, outstanding receivable and delayed cash under stated treaty and collectability. | 1108–1117, 1152–1163; present separate timing and allocation cases, not a net accounting opinion. |
| GI-RISK C16: price, incurred, coverage, accounting and capital | Choose correct purpose and date; nominal unpaid is not IFRS 17 liability or eligible capital. | 1091–1107, 1140–1146; present conceptual table; deeper side-by-side illustration not checked below. |
| GI-RISK C17: monitor, control and explain | A late C2 report changes snapshot and selected conditional decision; record assumptions, responsibility and remaining uncertainty. | 1128–1135, 1164–1177; present control cycle. Market-cycle and adverse-selection mechanism separately gap above. |
| GI-RISK C18: stress, dependence, incremental loss and capital boundary | Subtract only incremental stress beyond funded mean, explain gross/net and why management buffer is not regulatory capital. | 1118–1135; present synthetic scenarios; no calibrated capital model. |
| GI-RISK C22: timing and remaining coverage | Discount a dated payment and identify a conditional unexpired-risk excess on a stated basis; IFRS terms require their own inputs. | 1136–1146; present simplified comparisons, jurisdiction/version matter. |
| GI-RISK C23: ALM and liquidity | A claim can fall due before asset maturity/recovery; calculate funding floor and communicate authority and contingency. | 1148–1163; present joint dated case; availability/cost stipulated. |
| GI-REF C19: specialist boundary | Recognise missing hazard, reserve or local accounting expertise and identify next evidence; no specialist fitting or filing promised. | Distributed limitations and Further Reading 1861–1867; dedicated boundary-action sufficiency **not checked**, assess rather than silently demote. |
| Cross-route: unfamiliar exposure/IBNR/unpaid practice | Construct earned exposure from policy dates, then derive incurred, IBNR and unpaid from new claim inputs; explain difference. | 1691–1703 stipulates earned exposure and asks unpaid without IBNR; **gap** in promised independent practice. |
| Cross-route: unfamiliar reporting change and reserve revision | New reporting pattern → competing factors/prior → conditional reserve change and management response; identify evidence still missing. | Main worked case 374–384; synthesis 1577–1703 does not require independent changed-pattern decision; **gap** against exercise plan. |
| Cross-route: unfamiliar catastrophe double-count correction | Given erroneous price retaining historical catastrophe plus future allowance, remove historical component and recalculate; distinct periods. | 53–59 teach it; synthesis 1691–1703 instructs removal rather than asks reader to repair error; **gap** in promised practice. |
| Orientation and reading (S3/R6) | New reader can identify background assumed, route through methods, limits and which time-sensitive claims were actually verified. | 3–11 has purpose/limits but lacks background and reading route; dated prudential claims 1097 have no R6 source-verification note. **Gap**; note only after source check and accurately bound verified sections. |
| Presentation, examples and evidence | Independently run mapped Python/R, inspect actual tabs, keyboard/no-JS, source/HTML/PDF and accessible alternatives. | 12 pairs and implementation/browser checks reported at `c10baa3`; code correspondence is not teaching proof. Screen reader untested, PDF untagged; accessibility review remains open. |
| Figures, tables and Further Reading | Explain causal/time/financial relationships visually or accessibly, and choose a source for the next question. | Existing timeline/triangle/step tables and reading at 1861–1867; suitability and planned diagram substitutions **not checked** against fuller reader needs. Evaluate below without quotas. |

### Comparator-informed depth and implementation decisions

A same-method contextual count on 17 December 2026 counted word-like tokens outside fenced code: this source 17,039, information-theory primer 27,632, GLM primer 34,371. The simple fence-aware regex is approximate and does not measure comprehension or set a target. Direct comparator passages: `primer_information_theory/primer_information_theory.md:52–92` builds sample space → joint/marginal law → dependence → worked dice; `primer_glm/primer_glm.md:184–218` connects denominator, probability, independence, likelihood, worked comparison and interpretive boundary. In contrast GI 47–51 gives a brief frequency/severity identity and 199–209 offers discrete examples, with limited novice-facing bridge from count distribution and severity to aggregate and decisions. These passages justify a representative teaching slice and reader-depth review, not a required length or a claim that the comparator is ideal. User has requested substantial treatment and continuation; use that authorisation, and surface any genuine consequential depth uncertainty rather than inventing a new approval gate.

- **Probability/frequency/severity (C04–05):** build an elementary sequence from events and conditional probability to expected count and severity, matching exposure/time and count/severity definitions; derive aggregate expectation under stated assumptions, compare equal means with different tail shapes and dependence, and show how the choice changes a decision. Plan a small enumerated distribution with hand benchmarks, complete paired Python/R, tie/zero-event edge cases and no calculus prerequisite. Verify accessible primary probability sources and explicitly label assumptions.
- **Spatial hazard and vulnerability (C13–15):** extend the existing two-location financial module with a transparent hypothetical spatial intensity and susceptibility comparison. Show same total exposure but different location concentration → damage → policy terms → occurrence recovery/net; preserve catalogue and do not claim engineering physics, calibrated forecasts or a full hazard model. Test scenario assumptions and independently verify each number.
- **Reporting and prudential comparisons (C16/C18/C22–24):** deepen the labelled purpose/date/basis bridge with an explicitly non-IFRS illustrative cash-flow reconciliation showing why nominal unpaid, discounted cash flows, coverage and prudential resources differ. Actual IFRS 17 / SCR and local reporting calculations remain excluded; cite verified primary material and explain recognition/collectability and management-action limits.
- **Orientation, reading and figures:** write one S3 orientation naming assumed background and suggested paths; an R6 note directly after orientation must follow the actual documented claim-by-claim verification and must not imply unverified topics were checked. Expand annotated reading with purpose, scope and limitations; use accessible figures or tables only when they materially clarify case lineage, development, treaty and cash/risk decisions, with descriptions and provenance. Decide navigation around long paired code without deleting it; preserve M9 tabs, JS-off and PDF availability.
- **Known mechanism repairs and independent practice:** implement the C08/C17, C15 and C21 gaps and the three unfamiliar practice actions in the inventory using the fixtures below; each requires input → operation → intermediate → answer → interpretation → failure/correction and material limit. Do not equate name-checks with teaching. Use full Python/R standalone code where numerical, explicit hand targets, existing manifest/sync mapping, pinned no-network runtimes and M9 labels.

After implementation, rebuild HTML/PDF with pinned container; run examples, sync, independent arithmetic, render/link/lint and interaction/accessibility checks. Re-read all new/changed routes and the whole promise inventory; rebind exact locators and source claims, then request independent audit. Any unresolved required action or unchecked scope remains blocking. No figures, sources, examples or concepts may be silently dropped to meet a size target.


## Historical Independent Promise Reassessment: `fffc13c`

Source revision `fffc13c7f5cadd28630dd035a7375f346787ff78`, SHA-256 `911acea3d5d27969bd96af13f7cfb491169d67bdc49af82c77178c3a2841ce35`; independently constructed full promise inventory at plan `58f0c9a` from the available request, whole brief/outline/scope/case and matrix, stable IDs `general-insurance-plan-v1`; revised workflow `af2e179`; prior independent audit `62ce6b8` withdrew its content pass. Historical findings and blind-test failures are preserved. This source-to-plan comparison does not repeat independent audit, source verification or certify reader comprehension.

**Handoff decision: not yet ready for full independent audit handoff**, pending reconciliation of the R6 verification note with actual claim-by-claim source evidence. Source line 15 truthfully limits its positive claim to three regulatory descriptions, but says other time-sensitive or jurisdiction-specific claims require their own checks without identifying which remain unverified inline. R6 calls for the verified scope and inline flags for unverified claims. The current source map contains mixed direct inspections, indexed snippets and access failures; this checkpoint cannot establish that all remaining time-sensitive claims are verified or flagged. Complete a claim/version/access inventory, verify or flag each relevant claim and make the note accurately match that evidence before handoff; do not broaden the note beyond checks performed. This is a source-assurance gap, not evidence that every other claim is false.

The table independently revisits each material promise inventoried at `58f0c9a`; `present` denotes candidate teaching, not verified audit status. Each probe gives the expected reader operation and limit; absence of a full independent claim, numeric or accessibility audit is not treated as a pass.

| Route / ID and promised action | Unfamiliar probe → expected answer / limit | Current source and disposition |
|---|---|---|
| GI-PRICING C01: contract trigger/parties | Event before expiry and later report: occurrence may respond, claims-made depends on wording. | 3–15; present, contract/local terms govern. |
| C02: exposure | Two different durations: sum earned fractions rather than policies; time uniformity is an assumption. | 17–21, 1743–1747; present worked and new practice. |
| C03: date and ledger lineage | Late report belongs to original accident year but later snapshot; preserve what was known at valuation. | 23–49, 203–207; present, synthetic records. |
| C04: frequency/severity identity | Match claim count, severity and exposure before multiplying; immature reported count is not ultimate. | 51–63; present, fixed severity and independence are stipulated. |
| C05: probability/aggregate/uncertainty | Compare p=1/2 and p=1/4 totals; altered parameter changes expected loss/tail but is not an estimate of truth. | 57–63, 219–235; present small derivation and separate heterogeneous severity enumeration; structural dependence and sample limitations explicit. |
| C06: development vs trend | Develop historical claim maturity and then project to a future cost date; do not trend inflation twice. | 65–73, 203–217; present, dates/factors stipulated. |
| C07: loaded price | Divide expected loss by premium share after variable expenses/margin; fixed costs require a different base. | 69–73, 85–93; present, not a filed rate. |
| C07/C20: on-level and loss ratio | Re-rate historical exposure at current rates, align gross/mix/date and reconcile pure-premium and loss-ratio views. | 75–93, 209–213; present, no general assumption equal mix. |
| C20: catastrophe in price | Correct £800k by removing £300k historical component then adding independent £200k allowance → £500k. | 65–71, 1753–1755; present new independent practice; same-cost-level assumption. |
| C08: credibility and fairness | Compare sampling stability and bias when complement differs; stipulated weight does not establish fairness. | 225–235; present exact scenarios. |
| C08/C17: adverse selection and cycle | Distinguish take-up related to risk from ordinary mix shift; trace retention/price feedback and market conditions without asserting inevitable cycle. | 95–101; present two-group £140/£260 contrast, behavioural hypothesis and monitoring; no causal proof. |
| GI-RESERVING C09: claims bridge | Paid + case = incurred; ultimate − incurred is broad IBNR, ultimate − paid is unpaid. | 358–364, 1743–1747; present new practice, split and terminology need evidence. |
| C10: paid/incurred triangles | Reconstruct dated cohort/age records and withhold missing future cells. | 366–386, 428–619; present, synthetic compressed histories. |
| C11: development, tail and BF | Compare selected maturity factors with independent prior; tail and maturity selection require evidence. | 388–392, 406–418, 1749–1751; present worked comparison and new independent practice; hypothetical not validated. |
| C12: reporting change and selection | A slower report process changes comparative ultimate/unpaid; investigate rather than release funds on stale pattern. | 394–418, 1749–1751; present conditional changed-pattern practice; no calibrated range. |
| C21: ALAE/ULAE | Identify specific adjuster cost vs shared claims-team cost; £8k+£12k decomposes, not duplicates, £20k allowance. | 420–424; present classification and reconciliation, accounting allocation varies. |
| C21: salvage and recovery | Apply separate collectible salvage and avoid repeated expense or recovery. | 420–424, 1144–1153; present loss-only/gross/net boundary, no universal accounting presentation. |
| GI-CAT C13: spatial hazard/vulnerability/policy | Same exposure, different joint intensities changes damage, deductible, treaty and retained outcome; no fitted physics. | 849–857, 871–877, 887–891; present separate stipulated examples. |
| C14: annual occurrence/aggregate and uncertainty | Include zero year, distinguish maximum from sum and strict/inclusive ties; finite proportions are not calibrated forecasts. | 893–974, 1672–1727; present full steps and independent exercise. |
| C15: occurrence treaty and aggregate cap | Apply retention/limit per event then compare explicitly stipulated annual cap; event definition and collectability matter. | 865–877; present case and failure/correction. |
| C15: reinstatement | Three losses with one restoration → 150,150,0 vs 150,0,0 without; £15 charge separate from gross loss. | 879–885; present assumptions and distinction from annual cap; actual wording and reinstatement premium terms require source/contract review. |
| C24: recovery | Separate gross unpaid, estimated ceded recovery, receivable and delayed cash; do not call unpaid net of reinsurance an accounting balance. | 1144–1153, 1190–1200; present, recognition and collectability stipulated. |
| GI-RISK C16: price, reporting and prudential purpose | Match date/purpose: illustrative discounted £100k payment and £30k/£25k management ratio do not compute IFRS or SCR. | 1127–1143, 1172–1183; present illustrative distinction; R6 source scope remains unresolved. |
| C17: control cycle | C2 monitoring → investigation → hypothetical re-selection → conditional decision; adverse selection/cycle are distinct actions above. | 1164–1171, 1202–1215; present, fictional controls not universal law. |
| C18: stress and capital | Add only incremental stress beyond already funded mean, separate scenario from capital requirement. | 1154–1171; present, dependence and recovery assumptions limit inference. |
| C22: timing/remaining cover | Discount a dated flow and compare a stipulated unexpired-risk basis; actual IFRS/other requirements require separate inputs. | 1172–1184; present conditional example; applicable basis/version essential. |
| C23: liquidity/ALM | Given claim due before maturity and delayed recovery, calculate shortfall and contingency with authority. | 1186–1200; present joint dated case, facility and collectability stipulated. |
| GI-REF C19: boundaries/reading | Identify missing specialist method or local standard and next source; no fitting or compliance promise. | 2049–2059; annotated sources and distributed caveats present, specific unfamiliar boundary-action sufficiency **not checked**; reference-only full spine not required. |
| Practice: unfamiliar exposure/IBNR/unpaid | 360/360 + 180/360 = 1.5; paid 40 + case 30 = 70, IBNR 30, unpaid 60. | 1743–1747; present self-contained challenge and correction; stipulated convention. |
| Practice: changed reporting and reserve | Compare old 1.25 to hypothetical 1.50 using CL/BF; review old release decision and need for evidence. | 1749–1751; present independent inputs and feedback; no proof factor is correct. |
| Practice: catastrophe double count | Repair historical component plus prospective allowance on same cost level. | 1753–1755; present explicit question and answer; historical/future distinct. |
| S3 opening and R6 verification | Identify background/reading path and which claims actually checked; unverified time-sensitive claims require accurate inline flagging. | S3 3–13 now present; note at 15 has limited positive scope but unverified-claim inventory/inline flags unresolved, **source-assurance gap**. |
| M9 examples and figures/reading | Equivalent Python/R as real tabs, no-JS/print visibility; visual device explains actual relation, sources support next step. | 1757–1891 and all paired fences; 2049–2059 reading; reported browser/visual sample, untagged PDF and screen reader untested. Whole-reader navigation/diagram sufficiency **not checked** independently. |

### Comparator and evidence assessment

The `58f0c9a` same-method non-fenced word-like counts and comparator passages remain contextual only. Information theory 52–92 develops probability through joint and marginal distributions and an explicit dice comparison; GLM 184–218 connects denominator, count, model assumption and worked likelihood. The new GI 57–63 gives finite outcomes, expectation and a parameter sensitivity with decisions and boundaries; 219–235 separately contrasts severity and credibility. Spatial intensity → damage → policy/treaty is now at 887–891, and the non-IFRS purpose comparison at 1178–1183. These additions improve the identified teaching sequence; no claim is made that they match comparator depth in every respect or meet a token target. An independent whole-journey reader review should assess whether conditional probability, severity, parameter uncertainty, spatial uncertainty and reporting contrasts are sufficiently connected, and whether current tables/figures/navigation carry the promised jobs.

Implementation reported 26 pinned Python/R examples passing, sync and eight checker unit tests, pinned HTML/PDF build, render QA, offline links and lint; final prose-only prompt edit was followed by another build/sync/render QA/offline link check. Scoped Chromium/Playwright check reported 13 tabs, keyboard, ARIA, R fragment and no-JavaScript; screen-reader/AT testing was not performed and PDF is untagged. These are execution and rendering observations, not independent technical review. Source provenance and direct/indexed access qualifications are rebound in the source map. The original cases, scope exclusions and stable IDs remain; do not use prior withdrawn audit or passing code as a content pass.


## Historical Independent Promise Reassessment: `01a373f`

Source revision `01a373f5db924aca9bee260296d0bc9b06ae3134`, SHA-256 `443ae04e6a01ad43aebdcca5d1c860f6da4ba5a91c0814b779f23c0eb7b01edf`; the independently constructed `58f0c9a` inventory of the available request, whole brief/outline/scope/case and matrix and its `fffc13c` item-by-item challenges remain the baseline. Stable route and concept IDs and the original exclusions are unchanged. The earlier audit `62ce6b8` withdrew its content pass; its partial blind tests and earlier checkpoints retain their original scope and are not rewritten as passes.

**Handoff decision: ready for independent qualitative audit**, not an audit pass, professional opinion or release approval. The prior source-assurance blocker is addressed for handoff: the undated line-15 note states that selected cited claims in sections 1–9 were checked against primary sources and warns that unverified claims are flagged inline; source 79 identifies the inaccessible CAS paper and the directly checked McClenahan fallback, while source 974 distinguishes indexed FEMA PDF text from unreliable direct opening. This scoped wording does not certify every uncited claim, complete source document, legal applicability or future currency. The source map below identifies the selected claims and the reported direct/indexed review methods; an independent source reviewer must assess the note, each actual claim, relevant version and local application.

The table reconciles every inventoried material action to the current source; each row incorporates the unfamiliar challenge, answer and limit detailed in the immediately preceding historical inventory. `Present` means a candidate teaching path is available, not an independent `verified` disposition. The `01a373f` source diff changes only the note and citations/access qualifications at lines 15, 79, 424, 885 and 974, without changing line counts; other locators and their prior scoped comparison remain applicable.

| Route / action | Current evidence and scoped disposition |
|---|---|
| GI-PRICING C01 contract trigger/parties | 3–15: occurrence/claims-made example; present, wording and jurisdiction limit. |
| C02 earned exposure | 17–21, 1743–1747: fractions and unfamiliar practice; present, earning convention stipulated. |
| C03 dates/ledger | 23–49, 203–207: C2 snapshot and reconciliation; present, no backdating. |
| C04 frequency/severity | 51–63: consistent unit, count and loss; present, fixed severity and independence stipulated. |
| C05 aggregate/uncertainty | 57–63, 219–235: finite distribution, sensitivity and credibility; present, not fitted. |
| C06 development/trend | 65–73, 203–217: maturity versus cost-date projection; present, selected assumptions. |
| C07 premium/load | 69–73, 85–93: variable expense, margin and fixed-cost distinction; present, not a filing. |
| C07/C20 on-level/loss ratio | 75–93, 209–213: matched rates, mix and bases; present, CAS full text unavailable is flagged at 79 and independently checked McClenahan method cited. |
| C20 catastrophe normalisation | 65–71, 1753–1755: historical removal and independent future allowance; present, same cost basis stipulated. |
| C08 credibility/fairness | 225–235: stability/bias comparison; present, arbitrary weight does not establish fairness. |
| C08/C17 selection/cycle | 95–101: take-up, mix and conditional feedback; present, no inferred causation or deterministic cycle. |
| GI-RESERVING C09 paid/case/IBNR/unpaid | 358–364, 1743–1747: bridge and independent practice; present, terminology and split vary. |
| C10 triangles | 366–386, 428–619: dated records to paid/incurred; present, missing cells remain unknown. |
| C11 development/BF/tail | 388–392, 406–418, 1749–1751: factor and independent prior comparisons; present, toy selection not validated. |
| C12 reporting change | 394–418, 1749–1751: stale factor, alternative and decision; present, no calibrated range. |
| C21 allocated/unallocated expenses | 420–424: £8k/£12k decomposition; present; directly inspected 1991 NAIC workers-compensation context added at 424 and conventions can vary. |
| C21 salvage/recoveries | 420–424, 1144–1153: gross/net and double-count boundary; present, no universal accounting presentation. |
| GI-CAT C13 spatial/policy | 849–857, 871–877, 887–891: intensity, damage and terms; present, no fitted physical model. |
| C14 event/annual exceedance | 893–974, 1672–1727: zero year, thresholds and uncertainty; present, finite catalogue uncalibrated. |
| C15 occurrence/cap | 865–877: per-event layer and stated annual cap; present, wording and collectability matter. |
| C15 reinstatement | 879–885: one stipulated restoration and separate premium; present; directly inspected CAS 2016 question 20 cited at 885, not a universal contract. |
| C24 recoverable | 1144–1153, 1190–1200: gross, ceded, receivable and timing; present, collectability/recognition stipulated. |
| GI-RISK C16 purposes | 1127–1143, 1172–1183: nominal, discounted and internal-ratio contrasts; present, no IFRS/SCR result. |
| C17 feedback | 1164–1171, 1202–1215: C2 monitoring and re-selection; present, fictional controls. |
| C18 stress/capital | 1154–1171: incremental stress after funded mean; present, scenario is not capital. |
| C22 timing/remaining coverage | 1172–1184: discount and conditional provision comparison; present, applicable rules matter. |
| C23 liquidity/ALM | 1186–1200: claim, maturity, recovery and facility; present, availability is stipulated. |
| GI-REF C19 specialist boundaries | 2049–2059 and distributed limits: sources and next-step cautions present; sufficiency of unfamiliar boundary-action feedback remains **not checked**. The specialist fitting/filing route remains reference-only. |
| Practice exposure/IBNR/unpaid | 1743–1747: 1.5 policy-years, incurred 70, IBNR 30, unpaid 60; present with convention. |
| Practice reporting/reserve | 1749–1751: old and slower CL/BF plus decision; present, factors hypothetical. |
| Practice catastrophe double count | 1753–1755: correct 800 to 500 under stipulated basis; present, different periods. |
| S3/R6 | 3–15: background and route present; scoped R6 note and CAS/FEMA access qualifications present. Independent source reviewer must assess exact support and note wording. |
| M9/navigation/figures/reading | 1757–1891 and all paired fences, 2049–2059: 13 paired examples and annotated reading; implementation reported browser checks and sampled PDF. Screen-reader and full visual/reader navigation sufficiency remain **not checked**; PDF untagged. |

The comparator analysis at `58f0c9a` and `fffc13c` remains contextual: information-theory and GLM passages support assessment of reasoning depth, not a word quota. The current finite-probability, heterogeneous-severity, spatial and purpose comparisons provide candidate paths, but an independent reader review must judge their depth and relationships. Implementation reported 26 pinned examples, sync, eight unit tests, build, render QA, offline links and lint at `fffc13c`, with scoped 13-tab browser checks; `01a373f` prose-only source verification repair was followed by pinned build/sync/render QA, offline links and lint, and sampled PDF pages. These are execution/render observations, not current independent teaching or source audit.


## Independent Promise Reassessment: `b69fa2a`

Source revision `b69fa2a73b61fcdf14d9340109d2c1a26976c885`, SHA-256 `d4ea2cb445748c3e0e4f3c1e66db186c8d2dfef879690c4bce575def3f728625`; stable brief `general-insurance-plan-v1`, independent inventory `58f0c9a`. The source diff from `01a373f` changes only line 15's R6 note to the Style Guide's prescribed section-range wording; the rendered contents labels the orientation as section 1 and Further Reading as section 9. No source lines moved, so the preceding item-by-item route, concept, practice and presentation locators and their limits remain applicable. The complete historical `01a373f` inventory, withdrawn content pass, and partial/truncated blind-test findings remain historical, not retroactive passes.

An independent source reviewer reports a section-by-section time-sensitive and jurisdictional sweep of `01a373f`: `git show` source ranges 1–205, 206–420, 421–850, 851–1025, 1026–1205, 1206–1500, 1501–1800 and 1801–2059; the initially truncated 851–1205 read was repeated as the two smaller ranges listed. They report no concrete unflagged time-sensitive or jurisdictional claim in that sweep. The source map records the reported per-claim primary/abstract/dated-source checks and the CAS and FEMA access limits. This is not exhaustive verification of every general technical assertion, complete PDFs, statutory adoption or current local legal application, numerical code, or professional sign-off. The current line-15 wording follows R6's requested section range; unverified source access is qualified inline and current/local applicability remains cautioned. Its breadth and supporting evidence remain for the independent audit to judge.

**Handoff decision: ready for independent qualitative audit**, not a content pass or release approval. The previous R6 evidence concern is resolved for handoff by the reported complete time/jurisdiction sweep and scoped source checks, subject to independent review of their claims and the note. Reference-only boundary-action sufficiency, independent whole-reader/comparator depth, representative assistive-technology use and untagged PDF remain not checked as described in the prior inventory; no primary route is demoted. The source-note edit was followed by pinned build/sync/render QA and sampled PDF page 3, not a new whole-document audit.

## Revision scope after reader feedback

The owner approved the `primer_actuarial_` naming family and requested substantially stronger coverage, with only a high-level GLM overview because the statistical theory is taught in the separate GLM primer. Retain the standalone actuarial decision path: the link is supplementary, not a prerequisite for understanding the pricing application.

Expand GI-C04–05 from a frequency identity to count and conditional severity distributions, zero counts, terms, aggregate expectation, dependence and sensitivity. Expand GI-C08 from stipulated blending to a segment indication, comparability and practical model validation. Expand GI-C11–12 with factor and tail selection, investigation and combined assumption sensitivity. Expand GI-C16–18 with annual loss distributions, quantiles, treaty application, funded means and the distinction between capital measures and single stresses. Preserve the existing case's dates and gross/net bases and the distinct exercise lessons. Do not equate illustrative capital with prudential requirements or claim the toy catalogue calibrates a tail.

**Draft checkpoint: incomplete.** Additional explanations and numerical examples have been drafted for segment pricing, count/severity aggregation, tail selection and distribution-based capital. They require an independent reader-journey review, fresh source and semantic locator checks, execution of both language examples in the pinned environment, and regenerated outputs. Existing audit locators and prior readiness conclusions do not apply automatically to the modified source. No existing exercise was removed without a comparison establishing redundant reader outcomes.

The working draft now includes a treaty-layer diagram, strict occurrence/aggregate exceedance plot and case-specific control-cycle diagram. These visual aids are generated from the stated synthetic example; their reader value, accessibility and rendered placement remain for independent review. The visual-device decisions below disposition the remaining promised jobs; their adequacy remains subject to independent review.

### Visual-device decisions after reader review

The C2 timeline makes occurrence, valuation, reporting and payment order visible without pretending the schematic spacing is elapsed time; the dated lineage table remains necessary for coverage and data fields. The treaty-layer graphic and strict-exceedance curves add spatial and distributional interpretation beyond the numerical tables. The cycle diagram sits beside the monitoring discussion and makes the feedback loop explicit.

The remaining planned visual jobs are served by existing tables or equations rather than separate diagrams: the dated policy-to-claim lineage table identifies coverage and each record's contribution and the dated-ledger walkthrough constructs exposure and claims (data lineage); the price build-up in the future-indication calculation explicitly reconciles ordinary and catastrophe amounts, loss per exposure and premium loading (equation and worked numerical sequence); the paid and incurred age-by-accident-year triangle tables show observed versus missing cells and maturity directly (triangles); the frequency/severity identity and finite aggregate-outcome distribution show count, size and aggregate numerically (equations and distribution table in prose); the price/claims/reporting/capital comparison table aligns purpose and limits side by side. These forms retain the actual values and enable checking, whereas additional schematic boxes could obscure the quantitative transformations. Independent review must judge whether the devices and explanations suffice; these decisions do not assert visual or accessibility QA has passed.

The tail sensitivity now combines a stipulated tail and an additional inflation assumption, calculates the conditional unpaid amount and explains double-counting and decision limits. The duplicate GLM overview and repeated discount calculation were consolidated, retaining the exposure-offset point in the first overview and preserving the distinct reporting-purpose comparison.


## Data-code readability revision in progress

The reader requested idiomatic tidyverse R and pandas or polars Python for data work, with more visualisation. The working revision uses pandas and tidyverse data transformations in pricing, experience, reserving, catastrophe, event transfer, operating-depth, model-risk, risk-depth and pricing-reserving-depth. Four remaining pairs currently retain small scalar or vector calculations; their readability and whether their transformations merit tables require independent review. Code remains fully inline and standalone. The 26 standalone examples passed in the pinned profiles after these edits. This is not a renewed content or rendered-output audit; figures, reader evaluation, output rebuild, current revision binding and audit remain outstanding.

### Visualisation revision

The gross and net pricing build-up, finite aggregate distribution, conditional reserve sensitivity, and ranked gross versus retained annual losses are plotted from the numerical cases in the source. Each figure has a textual interpretation, stated limitations, and numeric alternative in the adjoining prose; the ranked plot does not imply paired year ranks. Independent review and rendered inspection remain required.

Visual decisions by quantitative case: the count/severity distribution, price basis, incurred development, reserve sensitivity, catastrophe exceedance and ranked retained loss each use a plot to expose a decision-relevant pattern. The rate-level and mix comparisons retain adjacent numerical tables and equations: their two stipulated segments and rates support direct reconstruction, while a further chart would add no distinct decision. The cash and recovery timing case uses dated tables and the control-cycle diagram because ordering of settlement, rather than a fitted trend, is the reader's decision. Policy terms and occurrence layers use the treaty diagram. Exercise cases retain their unfamiliar tables for the reader to interpret before consulting answers. These are editorial decisions, subject to independent review rather than fixed visual quotas. The figure-data example compares the chart generator's event and triangle inputs with independently reconstructed standalone Python examples; it does not check every figure or visual rendering.

### Current revision checkpoint: 16a6bef

The tabular examples use pandas and tidyverse-style R; five additional quantitative plots address the user feedback. The independent changed-route review and outstanding review are recorded in the audit. Earlier source-bound evidence remains historical.

### Current revision checkpoint: ebea799

The pricing and reserving R examples were corrected following independent review. Current validation and remaining gates are recorded in the companion audit; the user must review before a PR.

### Reader-route editorial revision

The catastrophe route now bridges a two-location exposure and stipulated common
hazard intensity to the first aggregate event loss, distinguishing physical
assumptions from covered loss and explaining what location-specific responses
could change. The distribution route uses a funded mean and a proposed buffer to
show both an 80% threshold decision and the residual worst-year exposure, with a
stated discrete tail-average convention and its five-year limitation. Local
links permit readers to continue the narrative before returning to complete
standalone code. The cash schedules were compared for redundancy: the asset
sale example addresses a claim-date gap, the recovery schedule distinguishes
receivable from cash, and the funded schedule tests a maturity and facility;
retain each distinct decision rather than delete its teaching outcome. An
independent reader and rendered-output review remain necessary.

### Code comprehension revision checkpoint

The current working draft adds an input, operation, output and limitation map before each paired listing. The pricing pair now separates assumptions and displays its annual table and intermediate rates; the experience, reserving and catastrophe pairs also display selected intermediate results earlier. The longer experience and teaching-repairs programmes still combine several decisions, now separated by labelled sections and intermediate outputs before their checks. Assertions are retained, and some listings remain long; an independent reader should judge whether their flow is clear enough. An independent reader review, rendered inspection and revision-bound audit remain necessary. The standalone examples and inline listings must remain complete and paired.

A follow-up removes repeated outputs, places catastrophe verification after the displayed threshold and quantile results, labels the expense/salvage output, and displays event and annual risk tables. Reserving displays selected factors before testing error guards. All substantive assertions are retained; independent reader and rendered-output review remain necessary.

The remaining seven paired examples now present labelled intermediate results at the relevant calculation, before their retained verification checks. These outputs cover exposure and on-level premium, catalogue comparisons, segment mix and reserves, recovery timing, event-year transfer, cash scenarios and the separate transfer exercise. The complete inline and standalone listings remain paired; independent review and rendered inspection are still required.

A further readability pass adds whitespace around top-level sections, outputs and verification blocks in both language versions of all thirteen examples, plus a short domain-purpose comment at each example opening. Existing explanatory comments and validations remain. This is a first formatting pass: independent review must judge whether the amount and placement of explanation throughout the longer listings meet the reader's request; no such conclusion is inferred from execution.

A subsequent pass adds a context-specific actuarial reason at a calculation stage in each paired example and expands selected dense Python scalar assignments. Existing checks and output semantics remain. It does not claim that every possible dense input table or compact assignment has been rewritten; an independent reader review and rendered inspection remain required.

## Expansion plan: specialist principles as a worked foundation

The owner has now authorised filling the previously identified topic gaps. This
supersedes the earlier exclusion of a complete stochastic-reserving route and
the reference-only treatment of advanced models **for the bounded teaching
below**. Existing route and concept identifiers remain historical and are not
reused. The additions are intended to build practical understanding, not to
promise coverage of every professional examination objective. GLM theory stays
with the separate GLM primer; this document retains its applied overview.

The planning comparison is the IFoA's 2027 [SP7 syllabus](https://actuaries.org.uk/media/1ssii5qx/sp7-general-insurance-reserving-and-capital-modelling-syllabus-2027.pdf)
and [SP8 syllabus](https://actuaries.org.uk/media/ukyacaq3/sp8-general-insurance-pricing-principles-syllabus-2027.pdf).
These identify omitted reader actions, not a mandatory single-jurisdiction
syllabus or a numerical coverage score. The existing dated C2 portfolio, event
years and financial decisions remain the organising case. Synthetic extensions
must identify units, periods, inputs, assumptions and what is and is not fitted.

| Addition and tier | Reader action and worked teaching | Decision, limit and evidence plan |
|---|---|---|
| Aggregate risk: primary | Construct an annual compound count–severity loss distribution, distinguish zero claims and mean from tail, simulate a reproducible synthetic case, and compare simulated mean with an analytic expectation. | Show convergence, Monte Carlo error, dependence and severity-tail sensitivity; do not imply independence or a toy distribution is calibrated. Provide paired standalone Python/R code and an accessible distribution figure. |
| Reserve uncertainty: primary | Extend the observed triangle to a suitable synthetic cumulative triangle; compare deterministic reserve with a Mack prediction standard error and trace one resampling/refitting and process-simulation path for an ODP bootstrap. Explain process versus parameter uncertainty, assumptions, diagnostics, negative increments and tail selection. | Show an interpreted range and sensitivity, and when its assumptions fail. Mack is conditional-moment based, not assumption-free quantiles; bootstrap outcomes are model dependent, not guaranteed coverage. Independently verify calculations against [Mack's original paper](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/E8D207F9A4DCE30300A76780FE510437/S0515036100011764a.pdf/distributionfree_calculation_of_the_standard_error_of_chain_ladder_reserve_estimates.pdf) and a documented [ODP bootstrap back-test](https://www.casact.org/abstract/back-testing-odp-bootstrap-paid-chain-ladder-model-actual-historical-claims-data). If software or a statistically defensible triangle cannot be verified, explicitly mark that route incomplete rather than implying a fit. |
| Credibility: primary | Derive a weight from a transparent variance model and compare its shrinkage with the existing stipulated blend; contrast classical and Bayesian reasoning with an interpretable numerical example. | Explain heterogeneity, comparability, uncertainty in variance estimates and when pooling misleads. Code uses a stated synthetic prior/variance, not a calibrated portfolio. |
| Reinsurance pricing: primary | Use four equally exposed synthetic past years for a burning cost of £75,000. Dividing by 0.70 for stipulated 20% expense and 10% margin shares gives about £107,143. Keep the five prospective years separate. Compare with exposure rating and a simple original-loss-curve interpretation. | State which occurrence terms, reinstatements, exposure changes, uncertainty, capital and broker costs are excluded; differentiate a gross/direct indication from a layer premium. Plot event losses and layer recoveries; include a counterexample for applying terms annually. |
| Capital modelling: primary | Aggregate two centred risk components with standard deviations £100,000 and £60,000 at correlation 0.25, yielding approximately £128,841 versus £160,000 at correlation one; connect dependence, diversification and existing gross/net loss decisions. | Show parameterisation, sensitivity, independent validation/back-testing and a tail-dependence failure. A standard deviation is not regulatory capital; any quantile requires an explicit distribution and purpose. |
| Recoverables, reporting and ALM: primary | Trace gross unpaid, ceded recoverable and net unpaid on a common valuation date, then distinguish a recoverable from collected cash. Compare an illustrative cash-flow projection and asset maturity with insurance and financial-reporting quantities. | Contrast solvency, accounting and internal views without presenting a toy calculation as a jurisdiction's filing; explain matching, credit risk, inflation and date/basis differences. Use current authoritative sources and mark jurisdiction-specific examples and verification dates. |
| Business environment and advanced practice: reference-only | Orient the reader to product, professional, legal, tax and market differences and show where those change assumptions or require local investigation. | No full legal, accounting, professional or examination preparation is promised; link authoritative routes and avoid universalising local rules. |

### Implementation and audit obligations

Update the reader-facing outline and case trace before drafting: preserve the
existing pricing → reserving → event → financial decision progression, add
uncertainty after deterministic reserving, and make each new result feed an
interpreted decision. Introduce explicit stable route/concept identifiers and
complete the tracked schema for every promoted teaching action before claiming
planning readiness. The writer must supply meaningful headings, dependency
ordering, hand-checkable intermediate results, labelled units, purposeful
figures and alt-text alternatives. Use idiomatic, spacious, explanatory pandas
and tidyverse implementations when data work is needed; both complete scripts
remain inline as labelled adjacent language tabs and independently runnable.
Simulations in different languages need not share draws: document seeds,
distribution and tolerance and check a theoretical or hand-calculated quantity.

The present user-requested code-output gaps remain implementation blockers:
display the Python development triangle and the R strict/inclusive and rate
results, and move obstructive checks away from the core reader journey while
retaining them. Add a named threshold comparison. Independently check the
revised numerical work, changed code outputs and prose, source claims, figures,
M9 browser/no-JavaScript behaviour, PDF page boundaries and full current-source
reader journey. Prior audit passes are revision-bound historical evidence;
update the tracked audit after the final source revision. Do not open a PR until
the owner has reviewed the proposed draft. Planning matrix and case traces now contain stable IDs GI-C25–GI-C32 and the
new routes. These are planned teaching promises, not evidence that the draft
implements them; independent review of feasibility and mathematical detail is
required before claiming planning readiness.

The earned-exposure example also needs a terminology repair: 500 + 500 earned policy-years multiplied by rates gives earned premium, not written premium. Correct the Python `written_premium` variable and displayed label, inspect and correct the R counterpart, and verify both outputs and surrounding prose before audit.

### Expansion case inputs and feasibility checkpoint

These named synthetic inputs specify the planned reader operations and independent
hand targets; they are not observed portfolio experience. Amounts are £000 except
where explicitly stated. All stochastic code must state its random generator, seed,
replication count and tolerances; matching R and Python draws are not required.

| Route / concept | Explicit input → operation → result → downstream handoff | Limit and independent check |
|---|---|---|
| GI-AGGREGATE / GI-C25 | Annual count N is Poisson(2); each independent severity is £100 or £300 with equal probability. Compute E[N] = 2, E[X] = £200, E[X²] = £50,000, so E[S] = £400, Var(S) = £100,000 and P(S = 0) = exp(−2). Simulate 100,000 years using a recorded seed and compare its mean, variance and zero fraction with these targets; use a declared numerical tolerance appropriate to Monte Carlo error. Hand the annual distribution to the capital illustration. | The target variance has units £². Independence, fixed parameters and a two-point severity are stipulated; Monte Carlo error is not parameter or model uncertainty. Verify moment derivation and chosen tolerances independently before treating an apparent pass as evidence. |
| GI-CREDIBILITY / GI-C28 | Let θ ~ Normal(400, 100²), with four conditionally independent observations of standard deviation 200 and observed mean 600. Posterior precision gives Z = 0.5, posterior mean 500 and variance 5,000. With one observation of 600, Z = 0.2 and mean 440. Compare shrinkage and hand the selected cost to the segment-rate illustration. | This is an explicitly normal-normal Bayesian illustration, including negative support; it is not a realistic positive-loss severity model or a fitted portfolio. Explain that a classical variance-based weight has analogous structure but does not make the models identical. |
| GI-REINS-PRICE / GI-C29 | Event count per year has mean 1.2 and independent gross event losses of 100, 200 or 300, each with probability one third. For a 150 excess of 100 occurrence layer, recoveries are 0, 100 and 150: mean per event 83⅓ and annual mean 100. With expense and margin shares of 20% and 10% of premium, divide by 0.70 to obtain an illustrative premium 142.857. At mean count 1.5, annual recovery is 125 and the analogous premium 178.571. Compare this exposure calculation with four synthetic historical years of layer payments and the five prospective years. Carry the prospective catalogue into net risk and distinguish expected recovery from collection in the liquidity discussion. | The same annual mean under two approaches is illustrative, not independent validation. No event correlation, changing exposure, reinstatement, brokerage, discounting or capital load is included. Original loss curves need explicit loss-scale, occurrence terms and source evidence; do not imply this three-point example fits a curve. |
| GI-CAPITAL-MODEL / GI-C30 | Centred component losses have standard deviations 100 and 60 with correlation 0.25: aggregate variance is 10,000 + 3,600 + 3,000 = 16,600, standard deviation approximately 128.841; at correlation one it is 160. Compare this with the existing retained-loss decision and hand a proposed stress to the funding timeline. Contrast correlation with a transparent dependent Bernoulli tail example using fully stated joint probabilities. | This is a second-moment calculation, not VaR or regulatory capital. Specify both Bernoulli marginals and joint probabilities before calculating any tail; compare an independent case and verify that probabilities sum to one. No tail distribution follows from correlation alone. |
| GI-STOCHASTIC / GI-C26–27 | Use cumulative rows [100, 150, 180, 198], [120, 168, 193.2], [80, 120], [110]. Volume-weighted chain-ladder factors are 1.46, 373.2/318 and 1.10. Fitted ultimate values by row are [198, 212.52, 154.9132075, 207.3255094], total 772.75871698 and unpaid 151.55871698. Hand the point estimate and model-dependent uncertainty to the capital/communication discussion. Show how a new diagonal observation changes the selection. | The final development age has one observed link: Mack variance there cannot be estimated from a sample variance without an explicit selected tail-age variance rule. **Implementation blocker:** independently derive and validate the chosen Mack final-age treatment and complete prediction-error calculation. For ODP bootstrap, independently validate residual scaling, resampling, refitting and subsequent process simulation with declared treatment of negative increments and tail, before claiming a numerical interval. Do not invent stochastic targets or assert calibrated coverage; separate process and parameter uncertainty and sensitivity to assumptions. |
| GI-RECOVERABLE-ALM / GI-C31 | Carry the existing gross unpaid and treaty-recovery assumptions to a dated gross → ceded → net bridge. Use the existing claim and recovery dates and asset maturity in the case; show separately what is owed, the recoverable and available cash, then compare maturity and payment dates. | A receivable is not collected cash; include counterparty shortfall and a later-recovery scenario. Label each illustration as an internal cash-flow comparison, not IFRS 17 or a statutory capital calculation; independently verify the relevant reporting and local regulatory statements. |
| GI-ENVIRONMENT / GI-C32 | Compare named business and regulatory questions for two jurisdictions as a reference exercise, identify the authoritative local rule and professional input needed, and return the resulting assumption or unresolved boundary to the case decision. | Reference-only: no legal opinion, local filing competence or comprehensive treatment of market regulation is promised. Date-check sources before making current claims. |

Before drafting, independent reviewers must validate the triangle arithmetic,
compound moments, credibility posterior, layer terms and capital calculations;
confirm the chosen simulation tolerances; and resolve the stochastic-reserving
blocker above. A route is not complete because an algorithm or library is named.
Use genuine input → transformation → output → interpretation → failure and
re-evaluation transitions in the prose and both paired standalone implementations.

### Expansion draft checkpoint: compound risk, credibility and layer pricing

A worked combined case and complete paired scripts now implement GI-C25,
GI-C28 and GI-C29 using the feasibility inputs above. An analytic compound
Poisson probability figure complements the labelled printed results. The
catastrophe R output now includes the higher-value inclusive counts and rates.
The three changed/new examples passed their pinned-container runs, and the
inline/standalone correspondence check passed. The added figure, teaching
transitions, simulation tolerances and numerical claims require independent
review; no source-bound content pass, rendered-output check or audit renewal is
claimed. Other expansion routes remain unimplemented.

### Expansion draft checkpoint: dependence, liquidity and phase-A handoffs

The working draft now adds two-risk variance aggregation, a separately specified
binary joint-tail comparison, model parameterisation and validation, gross/ceded
unpaid and dated recovery cash scenarios, and international product/reporting
boundaries. Complete `capital-liquidity` paired scripts reproduce the calculations;
a two-panel figure makes clear that the correlation and binary-event examples are
separate. Compound-risk code now compares three simulation sizes and an increased
severity; the credibility estimate feeds an indicative premium; the layer mean
feeds the retained annual event mean. The loss layer has an event/recovery plot.
A classical variance-component comparison and two mean-excess attachment points
make the credibility and original-loss-curve discussion concrete, without claiming
that either is a fitted model. The displayed compound distribution probabilities
are calculated by finite exact sums for each displayed value; the visual omits
very small far-tail values outside its range. Phase-A and phase-B paired examples
passed pinned container runs after a floating-point tolerance correction; the
compound and dependence figures were regenerated with the installed matplotlib
without installing software. Independent review of all calculations, sources,
case handoffs, generated figures and current rendered outputs remains required.

### Expansion corrections and reserving runtime feasibility

The exposure-rated catastrophe model and historical event catalogue now keep
their separate bases: the former has gross/ceded/retained annual means
£240k/£100k/£140k, the latter £210k/£100k/£110k. Their equal ceded means
are stipulated coincidences, not grounds to combine their gross components. The
compound example's £1,000 95% quantile and £600 excess over its £400 mean
are explicitly separate from the £000 catastrophe case; the handoff is a
comparison procedure, not an arithmetic addition. The delayed-recovery cash
case shows borrowing, cash before repayment, repayment and remaining debt,
assuming funding is available at zero cost. A separate frozen-snapshot timeline
connects the C2 dates to hypothetical payment, recovery and asset maturity while
warning against treating the older reserve as a current valuation. UK PRA and
US NAIC links provide named examples of where jurisdiction-specific capital
questions begin, not a local filing calculation.

Python `chainladder` 0.10.1 and R `ChainLadder` 0.2.21 optional container
profiles have been built from pinned-version locks and an inherited dated R
snapshot. Offline probes check the four-row triangle's Mack ultimate values and
aggregate standard error 20.955667; Python's probe also checks residual
resampling shape. These do not validate process simulation or a bootstrap
interval. An exploratory R ODP process run on the stipulated tiny triangle
estimated dispersion below one and emitted `rnbinom` NA warnings with all-zero
simulated totals; those totals are invalid. A gamma-process experiment is a
different process model and is not an ODP resolution. The ODP teaching route
remains blocked until an independently validated specification and suitable
triangle are available. Python artifact hashes and immutable local base image
identities are not pinned, and R transitive versions depend on snapshot
availability; these limit reproducibility. No simulated interval is endorsed.

### Stochastic and decision teaching checkpoint

Paired Mack examples now fit the declared synthetic triangle and display the
ultimate, unpaid and aggregate prediction standard error 20.955667. The R
example prints the package's extrapolated final-age sigma, approximately
0.33019. ODP bootstrap mechanics and the invalid underdispersed process result
are explained, but no validated ODP interval is claimed; an independently
validated process implementation remains a material outstanding gap. The
capital discussion now carries an explicitly selected one-standard-deviation
difference into the earlier funding-gap decision, without calling it a VaR,
and supplies an out-of-sample toy diagnostic and reassessment. These additions
need independent technical, reader, source and rendered review before the audit
can verify the promoted concepts.

The stochastic teaching triangle is explicitly cumulative **paid** loss, so
ultimate minus latest paid is an unpaid estimate. The new diagonal (220, 144,
165) refits factors 1.47073, 1.18082 and 1.12004; ultimate rises from 772.759
to 797.510 while latest paid rises from 621.2 to 727, leaving 70.510 unpaid.
This is a changed valuation, not proof the previous reserve was excessive.
Both language examples calculate the factors from the updated triangle; their
pinned checks passed. Independent review remains required. The attachment
example is explicitly a mean-excess illustration, not a fitted original-loss
curve; the normal Bayesian and classical variance-component models are
separately described, not treated as identical.

### Guarded ODP alternative: later draft checkpoint

The underdispersed four-row triangle's invalid `od.pois` simulation remains
invalid and is not reported as an interval. A **separate**, more-variable
four-row triangle now supports a guarded illustrative ODP-style negative-binomial
process run with dispersion approximately 3.57165. Both complete paired
programmes expose a pseudo-history, refit/parameter-stage output, process
result and aggregate summary; they reject underdispersion before process draws,
reject warnings and invalid outputs, and report a Monte Carlo rank band. The
Python non-hat and R global residual adjustments are stated separately; their
quantiles are not represented as equal. Both pinned examples pass. This is a
later draft implementation, not evidence that the earlier underdispersed route
works or that any modelled quantile is calibrated. Independent review must
validate the process guards, positive mean assumptions, unit convention,
residual adjustment, output and stated limitations before any readiness pass.

### Expanded reader-journey draft checkpoint

The expanded source places Mack and the guarded bootstrap after deterministic
reserving and before catastrophe, a distinct cross-route compound-risk,
credibility and layer-pricing section after catastrophe and before financial
decisions, and dependence and recoverability before the independent exercises.
Cross-links allow readers to continue the narrative before returning to full
paired listings. This ordering makes prerequisite terms available before each
application; the cross-route heading keeps the combined case from appearing as
an unexplained continuation of the catastrophe chapter. The later stochastic
and financial additions remain unreviewed and their source-bound locators have
not been reconciled. The compound, layer and dependence plots have descriptive
alternatives and identify their synthetic generator scripts; independent review
must check mathematical inputs, provenance, source links, page placement and
colour-independent reading. GI-C25–32 have draft teaching candidates but are
not thereby verified: notably GI-C27's residual-adjustment and process guards,
the selected input units, and original-loss-curve scope require independent
methods review. The previous audit's reader actions and other sections remain
subject to affected-scope re-review; a source reordering is not a content pass.

The expansion sections have now been placed in prerequisite order: reserve
prediction error and the guarded bootstrap follow deterministic reserving;
compound risk, credibility and layer pricing follow the catastrophe model and
precede financial decisions; dependence and recovery timing extend the financial
section before independent practice. A Python hat-adjustment sensitivity now
repeats the bootstrap with a named changed assumption; R prints a representative
future process increment. Pinned paired bootstrap runs passed, but independent
review must still assess the assumptions, any warning/NA handling and whether
this sensitivity meets the stated reader action. The case is not evidence that
an ODP interval is calibrated or that R and Python adjustments are equivalent.

A final reader review identified two issues in the expanded draft: an early
navigation link skipped the new primary calculations, and the credibility
example stated weights and posterior variance without teaching the precision
update. The early link is removed; the later link after the calculations remains.
The credibility route now explains conditional independence, the variance of a
sample mean, precision, the normal posterior variance, one- versus four-observation
weights and the indication handoff. This revision needs a fresh independent
review and revision-bound audit; the earlier finding is not silently cleared.

## Proposed revision: policy-level practical journey and syllabus gaps

**Planning status:** this section proposes work; it does not claim that the
revised examples, structure or syllabus coverage are implemented or audited.
The reader has identified insufficient policy-level practicality, uneven
section depth and possible missing topics. Existing route and concept IDs
remain in force and must be remapped to revised source locations. Prior audit
results do not settle the adequacy of the proposed revision.

### Reader-facing structure

1. **The insurance lifecycle and the data:** underwriting, binding, policy
   terms and records, exposure and premium earning, claims and valuation dates;
   inspect individual records, joins and reconciliation before aggregation.
2. **Understanding experience and setting a price:** frequency, severity,
   pure premium, segmentation, on-levelling, trend, expenses and margin,
   credibility and a high-level GLM application. Follow a segment from data to
   indication and a renewal decision; retain uncertainty and selection.
3. **Estimating unpaid claims:** dated snapshots, incurred and IBNR, triangle
   construction, paid and incurred development, selected factors and tails,
   Bornhuetter–Ferguson, diagnostics, prediction error and guarded bootstrap.
4. **Catastrophes and reinsurance:** locations and policy terms, shared events,
   catastrophe models and exceedance, treaties and reinstatement, layer
   pricing, and limitations; apply policy terms before treaty recovery.
5. **Capital, financial decisions and monitoring:** aggregate distributions,
   dependence and diversification, risk measures, liquidity and recoveries,
   investment and liability timing, scenarios, validation and communication.
6. **Integrated case and exercises:** connect pricing, reserves, reinsurance
   and liquidity to a management decision, then update it after new evidence.

Consolidate related short sections where that improves the argument and move
executable demonstrations beside their explanations. Preserve substantive
coverage, figures, sensitivity analyses and exercises; preserve anchors where
practicable and verify links after reorganisation. Maintain complete paired
inline R/Python tabs and standalone scripts.

### Planned policy-level case

Show a small, hand-checkable excerpt before generating a larger synthetic book.
A common generated fixture or an equivalent deterministic data contract must
let both languages analyse the same records without assuming their random
number generators agree. Use readable tidyverse and pandas transformations,
with named intermediate tables, explanatory comments and whitespace.

- Policies: policy ID, inception, exclusive expiry, cancellation/effective end,
  segment, location, written premium, deductible, insured limit and value.
  Include a part-year policy and a policy with no claim; explain the earning
  convention and treatment of endorsements.
- Claims: claim ID, policy ID, event ID where relevant, occurrence and report
  dates, status and coverage decision. Include a late report and a policy with
  multiple claims. Check occurrence against effective coverage; reporting and
  settlement may happen later.
- Movements: claim ID, transaction date, payments and separately identified
  case-reserve snapshots. Explain that snapshots replace earlier estimates.
  Reconstruct at least two valuation-date views without hindsight leakage.
- Locations and events: synthetic locations and stipulated event-specific
  intensity or damage; show policy terms and aggregation to occurrence before
  applying a treaty. Do not present stipulated damage as a calibrated model.

Display and explain the joins, validate keys and dates, reconcile exposure and
premium, derive frequency and severity, construct a dated triangle, and track
one event through gross, ceded and retained loss. Tests must cover these
invariants as well as readable output and both language implementations.

The existing 1,000-policy/100-reported-claims aggregate case, compressed C1
claim row, catastrophe catalogue and bootstrap triangle were stipulated
independently. They are not outputs of this microdata. Either keep them clearly
labelled as separate examples or redesign and reconcile every dependent
number, figure, explanation and check before claiming a single integrated case.
Synthetic examples demonstrate mechanics, not fitted commercial estimates.

### Prioritised practical coverage candidates

The 17 December 2026 targeted comparison against IFoA SP7, SP8 and selected SA3
objectives identifies partial or missing topics; it is not an exhaustive
objective-by-objective audit, an exam-readiness assessment or a universal
actuarial syllabus. Validate the following candidates against the reader's
needs and the final outline rather than treating a reference as adequate depth.

1. **Core practical workflow:** richer policy and claims systems and data
   quality; an individual commercial risk through exposure, pricing and
   catastrophe terms; a real experience investigation; and a connected
   financial plan showing price, reserves, reinsurance and liquidity.
2. **High-value application gaps:** compare product and market types and
   reinsurance structures; include a worked proportional or stop-loss
   contrast, direct versus reinsurance data and pricing, and a long-tail or
   latent-claim vignette. Explain reserve ranges and their communication, and
   the role of capital or return on capital in an indication.
3. **Context and boundaries:** explain Lloyd's market structure, broaden risk
   taxonomy and capital-model purposes, and give a practical introduction to
   accounts and valuation purposes where appropriate. Inward reinsurance
   reserving and asset–liability strategy merit assessment for an appropriate
   introductory treatment. Advanced tax, regulation, professional roles and
   detailed accounting depend on jurisdiction and need explicit scoping.

GLM theory remains a high-level overview because it is covered elsewhere; the
GI application should still make the data and decision clear. Before claiming
coverage, complete and record a source-bound mapping of relevant objectives,
including the unreviewed sub-objectives and any intentionally deferred topics;
reassess the reader journey, mathematical examples, rendered outputs and
standalone code after revision. Do not infer completion percentages from the
preliminary comparison.

### First policy-record teaching slice: implementation design

The first new slice serves GI-PRICING and GI-RESERVING: demonstrate how
individual records become a dated exposure and reported-claim extract before
any rate or reserve selection. Use end-exclusive coverage intervals, a
calendar-year denominator of 366 days for 2024, uniform earning and no
endorsements; a cancellation replaces the scheduled end date. Payments are
incremental; case reserves are dated replacement snapshots, never increments.
Filter reports, payments and case snapshots by valuation date before joining.

A hand-checkable core contains policy P1, full 2024 cover, premium £366;
P2, 1 January to 1 July 2024, premium £182; and P3, full 2024 cover,
premium £366. The policies earn respectively 1, 182/366 and 1 policy-years.
P1 has two claims, one reported during 2024 and one reported in January 2025;
P2 has one reported claim, and P3 none. The 2024 view therefore contains two
reported claims, not three. A later view includes the late report. Validate
unique IDs, coverage dates, foreign keys, report and transaction timing, and
independent hand targets. Supply an identical generated fixture to both
languages without assuming their random generators agree. Explain that this
case is separate from the existing stipulated aggregate case until all
dependent examples have been deliberately reconciled.

This is a proposed design, not evidence that a fixture, language examples,
rendering or reader audit has been completed.


### Adopted structural adjustments (working draft)

The current source groups frequency, severity and the future indication under
one parent; the existing frequency heading remains as a child. The related
prior-based reserve comparison, policy-to-treaty bridge, C2 update and recovery
timing discussion now flow within their surrounding sections, retaining their
original fragment anchors. Compound risk, credibility and layer pricing have
separate descriptive child headings. These structural edits preserve examples
and figures; independent reader-depth review remains necessary, as do the
other substantive syllabus and case expansions.


### Practical coverage addition (working draft)

The draft now compares quota share, occurrence excess and aggregate stop-loss
recoveries; illustrates a delayed inward reinsurance estimate; and compares a
simplified underwriting result with cash. The treaty recovery examples are not
quotes, the inward reporting factor is stipulated, and the accounts comparison
is not IFRS 17. Independent actuarial/content review and the full syllabus
comparison remain outstanding.


### Additional practical explanations (working draft)

Added product and trigger comparison, a dated long-tail claim scenario, and
climate hazard/exposure/vulnerability implications across pricing, reserving,
reinsurance and liquidity. Cases are qualitative and contract-dependent; no
new numerical calculation is asserted. Sources are linked in the draft;
independent review and broader syllabus mapping remain outstanding.


### Legacy listing restructuring (working draft)

The former combined exposure, aggregate and reserve diagnostic listing is
split into three mapped pairs beside the corresponding explanations. All
stages remain in each runnable standalone script; later stages depend on
earlier imports. The mix and development comparison is moved to the pricing
mix discussion, with its original anchor retained. Other long mixed listings
and reader-scale depth still require independent review and may need further
restructuring; these edits do not claim a whole-document resolution.


### Additional listing split (working draft)

The previously combined credibility and recovery listing now places the
sampling comparison alongside credibility and retains the cash scenario near
liquidity. Both language scripts remain complete and region-mapped; later
examples share imports. Other mixed checks remain and require further
restructuring and independent reader review.

The omitted-peril and financial-sensitivity listing has also been split and
mapped to its concept and decision sections. The later stage depends on the
first; complete scripts remain executable. The additional-teaching and
expanded-risk listings still mix topics and need further review. The case
bridge explicitly limits its decision to the stipulated event funding; the
portfolio is not yet a fully reconciled end-to-end financial forecast.


### Matched scenario and remaining mixed listings

A separately stipulated three-policy 2024 scenario adds the event once to
the small ledger and reconciles gross and net ultimate, unpaid, simplified
indication and event funding. It is not the earlier 300-policy triangle or a
complete financial forecast; the added event, late-report allowance and
funding assumptions are explicit. The additional-teaching and expanded-risk
listings are now split into mapped paired stages at related discussions.
Independent technical, reader-path and rendered review remains outstanding.

### Planned practical expansion: individual rating, reserve movement and treaty pricing

Working plan: retain existing route and concept identifiers. The additions
below extend those existing actions rather than introducing new route IDs;
independent review and revision-bound audit must reassess the affected rows.
All cases are stipulated, use pounds or £000 as labelled, and require paired
inline and standalone pandas/tidyverse examples and independent hand targets.

| Existing route / concepts | Reader action and mechanism | Device, interpretation, limits and downstream use | Source plan |
|---|---|---|---|
| GI-PRICING / GI-C01, GI-C04, GI-C07 | Apply a workshop's policy terms to severity, multiply by frequency, load fixed and percentage expenses, then compare a deductible change. | Two-severity contract table, loss cost and indicative premium; distinguish insured value, payment limit and premium. Assumptions exclude calibration, selection and other cover; hand results to renewal. | [CAS October 2026 Exam 5 content outline](https://www.casact.org/sites/default/files/2026-03/Exam_5_CO_2026_Fall.pdf), ratemaking tasks 9 and 14; product wording is stipulated. |
| GI-RESERVING / GI-C09, GI-C11, GI-C12 | Reconcile opening unpaid, payments and closing unpaid and compare emergence to a stated expectation (GI-C09 and GI-C12). Separately compare frequency/severity with chain ladder on a matched cohort (GI-C11). | Dated bridge and separate cohort calculation; explain variance and avoid equating data bases. Both are selected assumptions; investigate rather than infer cause. | IFoA SP7; CAS Friedland. |
| GI-REINS-PRICE / GI-C29 | Compute a normalised limited-loss curve and use differences to price an occurrence layer; distinguish it from a calibrated property market curve. | Discrete severity table, limit curve and layer comparison; frequency and premium load produce an indication. Fixed scale and equal probabilities are artificial; use as a sensitivity not market evidence. | [CAS Clark](https://www.casact.org/sites/default/files/2021-03/8_Clark.pdf). |
| GI-REINS-PRICE / GI-C29 | Compare quota premium net of commission with aggregate stop-loss expected recovery and load. | Separate stipulated quota-premium and annual stop-loss outcome examples with hand checks; subject premium, treaty and expense bases remain distinct. Four equally likely stipulated years are not fitted probabilities; use for treaty discussion. | CAS Clark; IFoA SP8. |

Post-draft audit must trace each addition through mechanism, output,
interpretation, limitations and downstream use. Do not treat successful code
or a curve figure as an independent content review.

## Author Review for Issue #1049

The earlier checkpoint for `8f3d5b6` remains in the brief at the review baseline
`739f4f4`. Its findings and the historical plans below it describe earlier
drafts. The following checks apply to the source identified above. They cover
the corrections and their consequences. The reviewer must assess them
independently. No route has changed tier and no concept has been dropped.

| Route | Source lines and reader check |
|---|---|
| GI-PRICING | 64–84, 1826–1861 and 5333–5339. For P154, earn 332/334 of the term premium and count 332/366 of a policy-year. The book reconciles £101,790 written to £101,074.04 earned and £715.96 unearned. In the separate 1,000-policy case a £46,000 fall in ordinary development offsets £40,000 new incurred. Challenge the assumption behind the lower £741 gross and £755.29 net rates. |
| GI-RESERVING | 72–84, 2290–2320 and 2430–2444. Freeze the Q2 projection before opening all 50 histories. Final settlement on 29 August leaves no unpaid at 30 September and exposes a £19,237 overestimate. In the separate age-24 example the remaining £20,000 case balance reconciles paid 80 to incurred 100 in £000. Projected unpaid is 45 on paid development and 82.5 on incurred. Investigate the implied negative development before releasing anything. |
| GI-CAT | 1826–1843, 3656–3690, 4089–4097 and 5233. Expand C1 using event membership for records 1–50. Both groups have £200,000 paid and £50,000 case before C2. Keep the existing event ultimate and the future catalogue distinct. The alternative £240,000 event ultimate leaves £40,000 event unpaid. As an additional author challenge, carrying £360,000 of ordinary ultimate into the pricing rule gives £840 gross. |
| GI-RISK | 5209–5223 and 5321–5341. Funding of £145,000 leaves £5,000 to the retained quantile. Even £150,000 leaves £50,000 to the worst year. Compare the frozen and February stressed surpluses of about £598,214 and £603,764. A £30,000 short collection gives £568,214 and £573,764. Both fall below £580,000. Pause the distribution and investigate. |
| GI-AGGREGATE | 880–905 and 4390–4409. Moving count mass from zero to one raises the mean from £150 to £200 with the same 3/16 chance above £300. The later Poisson model has its own mean of £400. Its variance in squared pounds comprises 20,000 from severity and 80,000 from count. Check stage imports before simulation. |
| GI-STOCHASTIC | 3061–3095 and 3293–3305. One-step variance in squared thousands of pounds is 39.60 process plus 14.52 parameter. Doubling historical volume at fixed scale halves only the latter to 7.26. Separate this calculation from the aggregate Mack result and the bootstrap on another triangle. |
| GI-CREDIBILITY | 4534–4555. Compare the prior and conditional sampling variances. Changing the sample size from four observations to one moves the estimate from £500 to £440. The illustrative complement still needs a comparable population. |
| GI-REINS-PRICE | 4704–4724 and 4894–4909. Including the empty historical year gives £75,000 burning cost. Omitting it produces spurious agreement with the £100,000 prospective ceded means. At attachments 100 and 250 in £000, subtract unconditional excesses of 100 and 50/3 to price the layer. The corresponding conditional means of 150 and 50 have different denominators. |
| GI-CAPITAL-MODEL | 5863–5875 and 5940–5946. A £140,000 facility leaves about £11,159 unfunded in the stressed case. Errors of −20, −10 and +30 in £000 cancel in total. The next holdout has absolute error 5 versus 15. One observation gives little evidence of stable performance. |
| GI-RECOVERABLE-ALM | 5225–5235, 5333–5339, 5459–5487 and 6140–6144. In February £100,000 event and £84,000 ordinary gross unpaid less an uncollected £150,000 recovery leave £34,000 net. The recovery includes amounts relating to claims already paid. Compare the timing of payment, collection and borrowing separately. |

The author separately enumerated the dated claims and recalculated the
selected amounts with exact fractions. Keeping a factor of 1.20 in February
gave £238,000 gross unpaid and a gross price of £822. A factor of 0.90
failed the ordinary gross unpaid check. In the separate Q2 fixture, delaying
final payments by 45 days left £7,008 unpaid at 30 September. Changing the
older paid cohort's ultimate from 100 to 90 in £000 reduced the current
paid projection from 75 to 67.5. These challenges test the arithmetic and
the consequences of assumptions. They do not validate the assumptions.

The pinned render produced a 196-page print companion. In addition to
the figure pages, the author inspected the opening, table, code and
figure candidates and sampled revised page breaks. The PDF is untagged.
The browser checks used Playwright 1.61.1 and Chromium 149.0.7827.55.
The author did not conduct a screen-reader trial, a fresh verification of
all external sources or a complete independent audit of unchanged material.

The first review at `128791c` found misleading monetary labels, a missing
February comparison under reduced receipts, ambiguous facility and table
outputs and misleading stage directions. The author corrected those items,
named the Python selection keys and included the workshop introduction in
the mapped stages. The revised checks at 5603–5745 return both surplus
results. At 5963–5969 and 6057–6069 the stressed funding requirement of
£151,159 leads to a £140,000 draw. The repayment tables at 6019–6030 and
6111–6120 show cash before repayment. These are the author's scoped checks
with the final references reconciled by the independent reviewer. The audit
records independent challenges separately.
