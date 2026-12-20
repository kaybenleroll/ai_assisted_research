# Primer audit: Generalised linear models and their extensions

- Issue and milestone: #468 primer; #467 planning.
- Audit revision: glm-content-audit-v17
- Audit schema: 2
- Source revision: 2a7a50cbe9423d1a8ffd87a23f526d920c126d56
- Source SHA-256: aeba704cd8640192ffeadcf1c47513f2bbf9025d2044aa9ab2885cc69e27df0c
- Tracked path: primer_glm/primer_glm.audit.md
- Starting branch: docs/468-glm-primer
- Reviewer(s): independent editorial/content reviewer; evidence assembled separately by implementation agent.
- Date: 2026-11-22
- Reviewed revision: 2a7a50cbe9423d1a8ffd87a23f526d920c126d56
- Brief reviewed: primer_glm/primer_glm.brief.md, glm-brief-v11 for targeted trace-cell and r03 reader-path reviews; glm-brief-v12 for scoped semantic locator corrections only; glm-brief-v14 for the prior scoped binding; glm-brief-v15 for the #736 historical locator clarification. Historical whole-content review predates both.
- Review boundary: historical independent content and execution evidence; full structural reading at `2427632`, scoped opening delta at `46bcfa4`, independent semantic evidence review, and bounded technical and source checks. CI checks, PR-body and examples passed at `c024979`; the subsequent readiness record changes only the audit and brief.
- Teaching-case contract: primer_glm/primer_glm.case.md, glm-case-v7.
- Core-concept depth matrix: primer_glm/primer_glm.brief.md, glm-brief-v15.
- Readiness decision: ready

On 26 November 2026 an independent reviewer reported a complete read of the
then-current source at `5f8bec3` (SHA-256 `71d96a540ae66592ac2e84bfd3ca4316356f166aa200f77f523d9bbae46e974d`)
in contiguous batches 1–150, 151–300, 301–450, 451–600, 601–750, 751–900, 901–1050, 1051–1200, 1201–1350 and 1351–1487. The
reviewer inspected the HTML contents and compared section boundaries. They
found a blocking `r01/c22` teaching gap: the brief promises conditions for
complete-case interpretation, but source line 566 does not explain such a
condition or counterexample. The integrator checked the source and brief;
see issue #488. The previous content pass is withdrawn. This was a scoped
editorial review, not example execution, source verification, or visual and
accessibility QA. The source ranges are reviewer-reported; no separately retained raw tool-event
log is available, so they do not establish delivery or comprehension.

At source `ea93f6d` (SHA-256 `df737b7e02b6d00b94c58edff15cd67c21e357bbb01af1067c59f71e85a1682e`), a fresh reviewer reported reading all 1,495 source lines in the batches recorded below, with matching SHA-256 before and after the read. No separately retained raw tool-event log is available; these ranges are reviewer-reported and do not prove delivery or comprehension. An independent scoped review of the revised complete-case discussion at primer_glm/primer_glm.md:566–574 assessed the conditional independence condition, population-average counterexample and MAR caveats. This addresses the specific r01/c22 teaching gap recorded at `5f8bec3`; it is not an independent execution or a full technical and source audit. The source diff also changes residual-number markup at line 552 and the wording of the Gamma mean sentence at line 594. Unchanged evidence is carried forward within its original review and execution limits. The content and structural decisions pass within the recorded scope; the release assessment and exact-head CI are recorded below.

The committed source at `5f8bec3` has SHA-256
`71d96a540ae66592ac2e84bfd3ca4316356f166aa200f77f523d9bbae46e974d`.
Its only source change after `8f7f012` shortens a sentence at
primer_glm/primer_glm.md:1375 for PDF layout; the scoped comparison retains
the instruction to compare residual patterns, dependence, zeros and tails.
The revision binding records this delta review, not a new full audit or
execution; historical reviews retain their original revisions and scope.

On 25 November 2026 the closing synthesis, specialist boundaries and exercises
were revised to address the gaps below. The then-current source was committed at
`5f8bec3`; content and structure decisions were pending, and release remained not-ready
pending integration of the changed-source evidence and remaining checks.

The independent review covered source SHA-256 `f144108a0d69f86ee7afc7020d19022828d0843bb1d6d7f7d71a6dedc9c0a8df`. The later source SHA-256 `262f89baa3941689e43f9b8d943935cfb1dfe8647fecd120856e66c9358490a9` shortens two sentences for page layout; the author checked that their meaning is unchanged. A focused independent review of the closing delta found ambiguity in the site scoring unit and detection question, imprecise navigation and unlabelled recall practice; the author corrected these and the reviewer rechecked them. This review was not a whole-document audit or independent execution of every example. The synthesis and practice now develop competing explanations, held-site decisions, prediction intervals and boundary recognition; the earlier route and concept bindings remain historical until a complete delta and structural review is recorded.

A separate independent whole-source editorial review on 25 November received and inspected lines 1–150, 151–300, 301–450, 451–600, 601–750, 751–900, 901–1050, 1051–1200, 1201–1350 and 1351–1487 at SHA-256 `f144108a0d69f86ee7afc7020d19022828d0843bb1d6d7f7d71a6dedc9c0a8df`, against glm-brief-v12. It found no major blocking structural or reader-reasoning gap in that scope. It compared keeping the count extensions separate with merging them: the separate sections address conditional dispersion, shared-site dependence, nonlinear means and zero processes, and the combined case reconnects the decisions. It compared categorical-before-Bayesian with earlier placement among response families and retained the optional branch after the core modelling route. For the closing sequence it considered practice before further study; the existing order prepares the boundary-recognition exercise and links directly to transfer practice. The reviewer identified a non-blocking limitation at primer_glm/primer_glm.md:235: readers must run the offset simulation to see its realised coefficient; the earlier worked offset and later real-data interpretation support the underlying operation. Reference-only boundaries remain concise and do not teach specialist fitting. The review did not repeat independent fits, verify all citations or reconcile every route and concept locator, and did not itself inspect the rendered contents or accessibility.

On 24 November 2026 the previous content and structural passes were withdrawn
after the closing sections were challenged. The earlier review established
that they have distinct stated jobs, but its assertions that they are bounded
do not demonstrate sufficient teaching depth or a considered hierarchy. In
particular, the exercises do not ask the reader to carry diagnostic evidence
through a model revision and a new-site prediction decision, or practise the
mean-versus-future-observation interval distinction highlighted in the
synthesis. The synthesis and specialist referrals also need a substantive
reader-journey and hierarchy reassessment. The historical retain rows and
review claims below record what was decided then; they are not current passes.
The content gate is fail pending assessment and correction of these learning
gaps; the structural gate is not-checked pending an evidence-backed review of
the closing sequence. This finding does not invalidate the separately scoped
technical, execution, source or rendering evidence.

The independent complete content reading covered source SHA-256 `84eba056acb9ed85f3f0586b36555887bb4729de0178c62e1d27d91c92bb7e95` at commit `858f4ef29e6e85ef50acbc3231ccc639a27a1b99`. The only subsequent source changes, verified in the Git diff to `8417dba1d9183041213115f6361d84107ae40109`, add inline style attributes to two existing compatibility spans; prose and line positions are unchanged. The independent reviewer did not reread the full source at the new hash. That historical judgement remains distinct from the subsequent structural review described below.


Original R01–R11 and C01–C26 retain their exact identities and meanings. Schema aliases are one-to-one r01–r11 and c01–c26, with original IDs included in each row; no reassignment or scope reduction is implied.

Locator correction on 23 November 2026: the source passages were mapped against `0245c03` following an independent trace-cell review; locator corrections do not constitute a new independent full technical audit or example execution. Historical reviewer and execution claims retain their original scope. At that point the content gate remained fail and release not-ready; later scoped checks are recorded below. Route r09 is reference-only: its boundary recognition is not an executed fitting route.

Targeted trace-cell review on 23 November 2026 checked the cited passages and separated distinct illustrations, simulations and calculations. It did not repeat the full independent content review or execute examples; historical review and execution provenance remains as recorded. The later scoped assessment of r03 is recorded in the transition section. At that point the content gate remained fail and release not-ready; r09 remains reference-only.

On 24 November 2026, a scoped semantic review checked the r06 setup and fit, r10 smooth and separate concurvity cases, r08/c20–c21 and combined-case diagnostic locators against source `2427632`. These corrections do not repeat the full content review or execute examples. The later source delta and carried-forward bindings are recorded separately below. At that point the content gate remained fail and release readiness not-ready; subsequent reviews are recorded below.

On 24 November 2026, integration compared source `2427632` with `46bcfa4`. Only opening lines 7, 9, 14 and 16 changed; the 1,440 line count and every other line are unchanged. The revised opening still identifies the response distinctions, prerequisites, route, optional branches and separate real and simulated cases, while consolidating repeated orientation. The real studies remain explicitly observational and non-causal; the analysis ledger at line 18 retains the case boundaries. The historical whole-content and structural reviews remain at their recorded revisions; unchanged evidence is carried forward because the cited non-opening passages and line positions did not change. This is a scoped delta review, not a new whole-document or semantic-locator audit.

An independent review of the 24 November locator corrections identified two further inaccuracies: the r06 fit is at primer_glm/primer_glm.md:824 while its integration-tolerance comparison is at primer_glm/primer_glm.md:829–832; the combined-case prediction mean, interval and joint score are at primer_glm/primer_glm.md:1147, primer_glm/primer_glm.md:1149 and primer_glm/primer_glm.md:1151 respectively. The implementer checked these passages against `2427632` and corrected the records; those source lines are unchanged at `46bcfa4`. This recheck did not independently execute examples or review every locator.

A separate bounded technical review at `2427632` checked the inverse-link calculation, zero-inflated and hurdle formulas, shared-site covariance, and selected primary documentation for glmmTMB, mgcv, Stan, Salamanders and penguins. The corresponding non-opening source is unchanged at `46bcfa4`, so the checked evidence carries forward within that scope. This does not constitute exhaustive technical or source verification, an independent fit, or a verification of the illustrative glmmTMB runtime.

A further targeted semantic locator review on 24 November 2026 checked the affected r03, r04/c13, r05, r06, r10/c18, r08/c21 and r11/c25 cells against source `46bcfa4`; the records now distinguish inputs, fits, interpretation, uncertainty and separate cases. This is not a complete re-audit or independent execution.

A targeted source inventory counted 36 external occurrences, 31 distinct URLs and 12 distinct DOIs. Additional primary checks covered Nelder–Wedderburn and Cox abstracts, lme4, nnet, MASS, Vehtari and NUTS, statmod and the pinned penguins README. No concrete blocker was identified within that scope; full texts and source freshness were not exhaustively checked, and unavailable sources are not treated as verified. The earlier publisher-record follow-up retains its recorded scope. An advisory online link run reported 57 successes, seven errors (six 403 and one 302), seven unsupported URLs and five redirects; it is not a clean link check.

At source `46bcfa4`, `just -f primer_glm/Justfile full`, `just examples glm` (23 passes), offline `just lint-links` for the three HTML variants, and `just render-qa primer_glm` passed. The PDF was subsequently updated for code spacing in output commit `2a82379`; final render QA passed. An independent visual inspection sampled prior generated PDF pages 1–3, 5–6, 10–11, 25, 46, 65, 70 and 95; after the PDF change pages 1–3 and 94–96 were reinspected, including the corrected third-level contents spacing. These are sampled checks. The PDF remains untagged; interactive browser and assistive-technology checks were not performed.

At `2427632`, an independent structural reviewer read source lines 1–1440 and the rendered contents; a separate bounded adversarial challenge considered the opening, top-level outline, short sections and representative cases. The opening delta at `46bcfa4` was separately inspected as described below. An independent semantic pass assessed all 26 concept rows and every primary and alternative route transition and brief trace; identified locator corrections were rechecked. These reviews do not constitute a new full technical audit or independent execution of every example.

## Whole-document review

| Area | Scope and method | Exact evidence or location | Status | Finding or gap | Disposition |
|---|---|---|---|---|---|
| Brief coverage and scope | Independent preceding prose reading and span-only delta inspection; narrower execution as stated | primer_glm/primer_glm.md:69 | verified | All 11 routes and 26 concepts retained | retain stated boundary |
| Technical claims, derivations, and calculations | Independent preceding prose reading and span-only delta inspection; narrower execution as stated | primer_glm/primer_glm.md:349 | verified | Selected algebra and fixed-input integration checked, not all calculations independently executed | retain stated boundary |
| Source quality, attribution, and freshness | Independent preceding prose reading and span-only delta inspection; narrower execution as stated | primer_glm/primer_glm.md:20 | not-checked | Earlier bounded primary-source verification retained; current full source freshness not independently rechecked | retain stated boundary |
| Explanatory depth and prerequisites | Independent preceding prose reading and span-only delta inspection; narrower execution as stated | primer_glm/primer_glm.md:149 | verified | Full preceding source read and transition gaps re-reviewed | retain stated boundary |
| Structure, dependency order, and section fragmentation | Independent preceding prose reading and span-only delta inspection; narrower execution as stated | primer_glm/primer_glm.md:313 | verified | Concrete responses motivate fitting and later extensions | retain stated boundary |
| Worked examples and interpretations | Independent preceding prose reading and span-only delta inspection; narrower execution as stated | primer_glm/primer_glm.md:1076 | verified | Combined diagnostic and repair now explicitly followed | retain stated boundary |
| Applications, limitations, and failure modes | Independent preceding prose reading and span-only delta inspection; narrower execution as stated | primer_glm/primer_glm.md:580 | verified | Gamma undercoverage and NB tail mismatch retained | retain stated boundary |
| Figures, tables, equations, and accessibility | Independent preceding prose reading and span-only delta inspection; narrower execution as stated | primer_glm/primer_glm.md:951 | not-checked | Nine figures inventoried; sampled visual checks passed; assistive-technology accessibility remains unverified | retain stated boundary |
| HTML, PDF, metadata, and committed outputs | Automated render QA at `a0af898`; independent browser and PDF sample at source/output `2a7a50c`; #1058 date correction render QA and sampled comparison | primer_glm/primer_glm.md:3 | verified | Issue #663 records the historical automated checks and sampled review. Issue #1058 records the date-only output changes and new sampled checks below. Full visual and assistive-technology review remain unperformed | retain sampled boundary |
| Residual uncertainty and follow-up questions | Independent preceding prose reading and span-only delta inspection; narrower execution as stated | primer_glm/primer_glm.md:1389 | verified | Parameter uncertainty, detection and observational limits remain | retain stated boundary |

## Teaching-case trace

| Case stage | Source or section | Evidence and result | Execution status | Gap or limitation |
|---|---|---|---|---|
| Input or assumptions | primer_glm/primer_glm.md:1105 | 72 sites, known effort and NB2 truth | illustrative | synthetic design; author execution separate |
| Construction or extraction decision | primer_glm/primer_glm.md:1111 | 54 training and 18 held-out sites | illustrative | one fixed split; author execution separate |
| Intermediate representation | primer_glm/primer_glm.md:1113 | five fixed candidate models | illustrative | shared distribution and prediction target; author execution separate |
| Stored or computed result | primer_glm/primer_glm.md:1123–1127 | training discrepancy table values | illustrative | simulation summaries include Monte Carlo error; author execution separate |
| Reader-facing query or operation | primer_glm/primer_glm.md:1137 | compare joint site log scores | illustrative | outcomes held out from fitting; author execution separate |
| Interpretation | primer_glm/primer_glm.md:1155, primer_glm/primer_glm.md:1157 and primer_glm/primer_glm.md:1159 | integrated mean, count interval and joint score | illustrative | fixed model parameters; author execution separate |
| Failure mode or scope limit | primer_glm/primer_glm.md:1161 | reconsider observations and unresolved checks | illustrative | does not establish adequacy or causation; author execution separate |
| Correction and re-evaluation | primer_glm/primer_glm.md:1129–1131 | smooth reduces a gradient pattern; inspect sensitivity | illustrative | site total is not an identification test; author execution separate |

## Brief and example traceability

Route and concept judgements retain the earlier independent content reading and scoped structural and semantic reviews at their recorded revisions; the then-current locators were reconciled to `ea93f6d`. Earlier execution remains separate; no example execution at `ea93f6d` is recorded here.

## Reader-scale section depth

The structural reviewer read the original source and every top-level boundary, then independently reviewed the changes at `49d2cdd` and `9f0396f`; the integrator reviewed the final wording delta at `0245c03`. The rows assess teaching structure, not fresh numerical execution. Their current-source locator corrections identify the named passages; they are not a blanket semantic re-verification of every cell.

| Section and route/concept IDs | Teaching job | Reasoning spine or worked thread | Application or interpretation locator | Material limitation or failure-case locator | Disposition and rationale |
|---|---|---|---|---|---|
| Introduction (r01/c01) | route and notation | case ledger, computation and notation | primer_glm/primer_glm.md:18 | primer_glm/primer_glm.md:35–37 | retain: bounded orientation before modelling |
| Regression (r01/c02,c03,c22) | sampling and design | penguin design to estimated means and intervals | primer_glm/primer_glm.md:136 | primer_glm/primer_glm.md:143 | retain: grounds later families in an observed design |
| GLM components (r02/c04) | family, predictor and link | same coefficients transformed through inverse links | primer_glm/primer_glm.md:164 | primer_glm/primer_glm.md:174 | retain: prepares the response-specific cases |
| Probabilities and counts (r03/c08,c09) | binomial and Poisson responses | odds, likelihood and exposure offset | primer_glm/primer_glm.md:225 | primer_glm/primer_glm.md:256 | retain: two discrete responses share a support and likelihood comparison |
| Positive measurements (r04/c11) | positive continuous responses | Gamma and transformed Gaussian targets | primer_glm/primer_glm.md:272 | primer_glm/primer_glm.md:309 | retain: distinct continuous response and back-transformation |
| Likelihood and fitting (r02/c05,c06,c07; r03/c23) | derive fitting | likelihood through score to hand IRLS and separation | primer_glm/primer_glm.md:360 | primer_glm/primer_glm.md:401 | retain: reusable fitting mechanism after concrete cases |
| Uncertainty and prediction (r04/c12,c13) | quantify estimates and targets | covariance and intervals through response prediction | primer_glm/primer_glm.md:467–469 | primer_glm/primer_glm.md:492 | retain: inference follows fitting |
| Diagnostics (r04/c14) | check and repair | residuals and Gamma held-out repair | primer_glm/primer_glm.md:584 | primer_glm/primer_glm.md:596 | retain: closes the core modelling cycle |
| Dispersion (r05/c15,c16) | address extra count variation | quasi inference versus NB predictive distribution | primer_glm/primer_glm.md:726 | primer_glm/primer_glm.md:734 | retain: one discrepancy and two distinct responses |
| Repeated sites (r06/c17) | model dependence | random intercept and integrated new-site prediction | primer_glm/primer_glm.md:844–846 | primer_glm/primer_glm.md:846 | retain: repeated design introduces a separate estimand |
| Smooth effects (r10/c18) | model nonlinear mean | basis, penalty and simulated fit repair | primer_glm/primer_glm.md:929 | primer_glm/primer_glm.md:937 | retain: separate mean-shape problem |
| Zero processes (r07/c19) | compare zero-generating models | hurdle and mixture probabilities with detection boundary | primer_glm/primer_glm.md:992–1002 | primer_glm/primer_glm.md:1068 | retain: separate distributional and observation questions |
| Combined count case (r05/c16; r06/c17; r10/c18) | combine model components | training discrepancy through candidate revision and held-site score | primer_glm/primer_glm.md:1129–1131 | primer_glm/primer_glm.md:1161 | retain: end-to-end synthesis of extensions |
| Categorical responses (r11/c25,c26) | generalise discrete responses | multinomial probabilities and ordinal thresholds | primer_glm/primer_glm.md:1196 and primer_glm/primer_glm.md:1219 | primer_glm/primer_glm.md:1237 | retain: optional response-specific branch |
| Bayesian models (r08/c20,c21) | update and check uncertainty | conjugate updating through regression and posterior checks | primer_glm/primer_glm.md:1259–1269 | primer_glm/primer_glm.md:1363 | retain: optional inferential branch |
| Model-building synthesis (r01/c01; r05/c16; r06/c17; r10/c18) | return to model decisions | revisit question, diagnostics and prediction | primer_glm/primer_glm.md:1365 | primer_glm/primer_glm.md:1377 | retain: deliberately bounded synthesis |
| Further study and boundaries (r09/c24) | identify specialist needs | map departures to specialist approaches | primer_glm/primer_glm.md:1385 | primer_glm/primer_glm.md:1389 | retain: brief reference boundary, not a fitting route |
| Exercises and outline solutions (r01–r11) | practise and check | core and extension exercises with outline solutions | primer_glm/primer_glm.md:1397 | primer_glm/primer_glm.md:1420 | retain: bounded practice follows synthesis |

Current-source closing delta: synthesis spans primer_glm/primer_glm.md:1373–1405 and develops evidence, competing explanations, revision and reporting; further study at primer_glm/primer_glm.md:1407–1426 distinguishes response and observation boundaries; practice at primer_glm/primer_glm.md:1428–1501 includes staged transfer and boundary recognition. These current dispositions supersede the three historical closing rows above, which describe the earlier source and are retained as history. The r03 design-to-revision synthesis is now at primer_glm/primer_glm.md:1391–1397; reference-only r09/c24 is illustrated at primer_glm/primer_glm.md:1413–1424 and practised at primer_glm/primer_glm.md:1495–1501. The closing locators are reconciled and bound to the current source; historical rows retain their original provenance.

At `8f7f012`, the current synthesis applies diagnostics and competing explanations at primer_glm/primer_glm.md:1371–1377 and sets reporting limits at primer_glm/primer_glm.md:1381–1391. The reference section identifies measurement and detection questions at primer_glm/primer_glm.md:1399–1410; the exercise uses those distinctions at primer_glm/primer_glm.md:1483–1487. Staged practice at primer_glm/primer_glm.md:1465–1479 asks for a revision, prediction target and limitation. The earlier evidence through line 1360 remains applicable to unchanged passages, with its original revision, reviewer and execution scope; the table alignment change at line 1132 does not alter its contents. This locator reconciliation is not a new independent execution or a content or release pass.

At source and output commit `5f8bec3`, an independent visual reviewer inspected PDF pages 89–103 and contents pages 2–3. The previous split word and figure interruption were corrected; no clipping, overlap or new material layout defect was found in those pages, and contents references matched. The figure-only page and surrounding whitespace result from keeping the figure before the synthesis. This is sampled visual evidence, not an accessibility or complete PDF audit.

At source/output commit `5f8bec3`, `just -f primer_glm/Justfile all` and `just render-qa primer_glm` passed, as did offline `just lint-links` for all three HTML variants. The full plot build and reproducibility check passed before the subsequent prose-only and table-layout changes. The updated evidence checker passed; these checks do not establish content readiness. Interactive accessibility was not retested and the PDF remains untagged.

Historical structure decision at `5f8bec3`, 25 November: the full-source editorial reviewer compared the count-extension grouping, placement of categorical and Bayesian material, and the closing sequence, with reasons recorded above. The integrator inspected current HTML contents entries 16–18 and their nested links against the source hierarchy; offline checks passed for all three variants. An independent reviewer inspected the PDF contents on pages 2–3 and final pages 89–103 at source/output `5f8bec3`. These support the structural pass; no interactive browser or assistive-technology navigation test was performed.

## Outline and hierarchy review

- Source read coverage: 1-150, 151-300, 301-450, 451-600, 601-750, 751-900, 901-1050, 1051-1200, 1201-1350, 1351-1501
An independent reader reviewer reported receiving and inspecting these contiguous ranges at `2a7a50c`, without truncated batches. This is a structural and reader-depth review, not an independent refit or exhaustive technical audit. Historical reviewer-reported read at `ea93f6d`: 1–150, 151–300, 301–450, 451–600, 601–750, 751–900, 901–1050, 1051–1200, 1201–1350, 1351–1495. That earlier read is distinct from the current independent structural read and the scoped technical review recorded below.

- Rendered contents: **checked** at source/output `2a7a50c`. The current independent reader reviewer inspected the complete primary HTML contents against the source hierarchy; `python3 -I maintenance/scripts/check/primer_outline_compare.py primer_glm/primer_glm.md primer_glm/primer_glm.html` reported no ATX H2/H3 differences. At `ea93f6d`, an independent reviewer also inspected PDF contents pages 1–3 and 23 sampled advertised destinations. The introduction contains notation as section 1.2. Interactive browser, keyboard and assistive-technology navigation was not tested. Earlier checks at `5f8bec3` and `0245c03` remain historical.

The heading locations below are reconciled to `2a7a50c`; the independent current reader reviewed every top-level boundary and retained the decisions, with the specific reasoning below. Earlier hierarchy decisions retain their original review provenance. The structural reviewer read the source and boundaries through `9f0396f`; the integrator inspected the final wording change at `0245c03`. Considered alternatives include placing notation in a standalone chapter, merging model components into the response cases, combining count extensions, splitting the combined case, and merging synthesis, reference boundaries and exercises. The chosen grouping preserves a clear route from foundations to distinct model problems and a continuous combined case.

| Actual section and hierarchy at reviewed revision | Purpose and parent/child relationship | Adjacent sibling boundary and rationale | Finding and disposition |
|---|---|---|---|
| primer_glm/primer_glm.md:3 Introduction | Orient the route and notation; children: Computation and Data Files; Notation. | retain; orientation gives way to the sampled design | Retain: brief orientation and notation support navigation. |
| primer_glm/primer_glm.md:69 From an Ecological Question to Regression | Establish sampled design and ordinary regression; children: Observations, Means, and Predictions; Ordinary Regression and Its Design Matrix; Three Levels and an Interaction in Rows; A Real Design: Penguin Mass. | retain; generalise the concrete design | Retain: children develop a coherent teaching task. |
| primer_glm/primer_glm.md:149 How a Generalised Linear Model Fits Together | Introduce distribution, predictor and link; children: From Design Row to Response Mean; What the Distribution Adds. | retain; apply family and link to discrete data | Retain: children develop a coherent teaching task. |
| primer_glm/primer_glm.md:184 Probabilities, Counts, and Exposure | Develop binomial and poisson observations; children: Binomial Observations and the Meaning of Odds; A Binomial Likelihood You Can Calculate; Poisson Counts and a Worked Offset; A Poisson Likelihood and Its Assumptions. | retain; continuous support changes interpretation | Retain: children develop a coherent teaching task. |
| primer_glm/primer_glm.md:262 Positive Measurements and the Meaning of a Transformation | Explain positive measurements and transformations; children: Gamma and Log-Transformed Measurements; The Gamma Density and Its Consequences. | retain; concrete models motivate general estimation | Retain: children develop a coherent teaching task. |
| primer_glm/primer_glm.md:313 Likelihood, Fitting, and the Working Least-Squares Step | Derive fitting and its failure modes; children: Why the Exponential Family Is Useful; From Likelihood to Score and Information; One Logistic IRLS Iteration by Hand; Separation and Penalisation. | retain; estimation precedes inference | Retain: children develop a coherent teaching task. |
| primer_glm/primer_glm.md:418 Uncertainty, Prediction, and Model Comparison | Derive uncertainty and prediction; children: Coefficients, Contrasts, and Intervals; Tests and Model Comparisons; A Worked Covariance, Interval, and Prediction. | retain; assessment follows reported targets | Retain: children develop a coherent teaching task. |
| primer_glm/primer_glm.md:508 Diagnosing, Validating, and Revising Models | Diagnose and revise models; children: Residuals, Calibration, and Influence; Numerical Residuals and Calibration; A Diagnostic, Repair, and Re-Evaluation; Validation and Selection; Missing Data and Model Revision; A Gamma Mean Repair and Its Remaining Uncertainty. | retain; begin targeted model revisions | Retain: children develop a coherent teaching task. |
| primer_glm/primer_glm.md:617 When Counts Vary More Than the Poisson Model Allows | Address overdispersed counts; children: Real Repeated Counts and a First Diagnostic; Detecting a Discrepancy and Choosing Its Target; Quasi-Likelihood: A Variance Relationship, Not a Count Distribution; Negative Binomial: A Complete Alternative; Simulated Comparison and a Real-Data Boundary. | retain; dependence differs from marginal variance | Retain: children develop a coherent teaching task. |
| primer_glm/primer_glm.md:746 Repeated Sites and Generalised Linear Mixed Models | Model repeated-site dependence; children: A Model for Visits Within Sites; Partial Pooling and Prediction Targets; Fitting Integrates Over What Was Not Observed; A Reproducible Simulation and the Salamander Case. | retain; mean shape differs from group dependence | Retain: children develop a coherent teaching task. |
| primer_glm/primer_glm.md:858 Flexible Effects With Generalised Additive Models | Model flexible mean shape; children: Building a Curve From Basis Functions; Penalising Roughness and Choosing Smoothness; Fit, Inspect and Repair a Simulated Smooth. | retain; zero processes change distributional assumptions | Retain: children develop a coherent teaching task. |
| primer_glm/primer_glm.md:951 Zeros, Hurdles and the Observation Process | Compare zero processes and detection; children: Two Complete Probability Models; A Numerical Comparison and an Identification Surprise; Fitting and Checking Models Without Overclaiming; Detection Is a Separate Question. | retain; bring separate components into a complete case | Retain: children develop a coherent teaching task. |
| primer_glm/primer_glm.md:1076 Combining Mean Shape, Site Dependence, and Count Variation | Combine count model components; children: Model Components and Prediction Targets; Simulated Survey and Candidate Models; Training Diagnostics; Held-Out Comparison and Sensitivity; Prediction for a New Site. | retain; optional different response type | Retain: children develop a coherent teaching task. |
| primer_glm/primer_glm.md:1165 Categorical Responses | Teach unordered and ordered categories; children: Unordered Categories and the Multinomial Model; Ordered Categories and Thresholds. | retain; optional inferential framework rather than another category | Retain: children develop a coherent teaching task. |
| primer_glm/primer_glm.md:1245 Bayesian Models | Develop bayesian updating and checks; children: Updating a Probability: Likelihood, Prior and Posterior; Count-Model Updating and Predictive Checks; Priors and a Logistic Regression; From a Grid to Markov Chain Monte Carlo; Checking Posterior Predictions; Hierarchical Sharing Across Sites. | retain; return from branch to shared workflow | Retain: children develop a coherent teaching task. |
| primer_glm/primer_glm.md:1373 Model-Building Synthesis | Connect diagnostic evidence, competing explanations, model choice and reporting; children: Evidence, Competing Explanations, and Revision; From the Question to a Defensible Report. | Retain separately from specialist referrals: the synthesis evaluates the taught route, while referrals identify different observation or response structures. | Retain the developed workflow and examples; merging with referrals would bury the decision sequence. |
| primer_glm/primer_glm.md:1407 Further Study and Boundaries | Recognise when the observed response, missing detection or dependence calls for additional information or specialist methods; children: Measurement and Zeros; Observation and Dependence. | Retain before practice: the boundary exercise uses these distinctions; a forward link provides direct access to transfer practice. | Retain as reference-only specialist scope, with boundary recognition rather than specialist fitting. |
| primer_glm/primer_glm.md:1428 Exercises and Outline Solutions | Practise core, categorical, Bayesian and count-extension routes, unfamiliar diagnosis-to-prediction transfer and boundary recognition. | Retain as the final practice section; moving it before the references would separate the boundary exercise from its preparation. | Retain the new staged decision and feedback, with fresh categorical and Bayesian inputs and remaining recall labelled in the introduction. |

At `2a7a50c`, the independent reader reviewed each boundary in sequence. The opening route and notation reference (primer_glm/primer_glm.md:14–18 and primer_glm/primer_glm.md:41–67) prepare the observed units and sampled design at primer_glm/primer_glm.md:71–79; moving extension-specific notation to relevant chapters or a back reference is optional, but retaining it here keeps a lookup close to orientation while core notation remains in the opening. Regression and the penguin design (primer_glm/primer_glm.md:101–143) ground the distribution, link and predictor generalisation at primer_glm/primer_glm.md:149–182. The latter leads to binomial and Poisson cases at primer_glm/primer_glm.md:184–260; positive support and transformations at primer_glm/primer_glm.md:262–311 need a separate treatment. Those response examples motivate the general likelihood and fitting mechanism at primer_glm/primer_glm.md:313–416, which in turn supports inference and prediction at primer_glm/primer_glm.md:418–506. The distinction between estimating a target and checking or revising the model justifies the diagnostics boundary at primer_glm/primer_glm.md:508–615.

The diagnostic and Gamma repair lead to overdispersed counts at primer_glm/primer_glm.md:617–744; quasi and NB variation differ from shared-site dependence at primer_glm/primer_glm.md:746–856. Flexible gradient shape at primer_glm/primer_glm.md:858–949 and zero mechanisms at primer_glm/primer_glm.md:951–1074 address different failures. Combining these chapters would obscure which component answers which discrepancy; the integrated case at primer_glm/primer_glm.md:1076–1163 reconnects them through a common prediction task. The separate categorical branch at primer_glm/primer_glm.md:1165–1243 changes response support, while Bayesian updating and checking at primer_glm/primer_glm.md:1245–1371 changes inferential framework; placing either earlier would interrupt the count-case thread.

The synthesis (primer_glm/primer_glm.md:1379–1405) connects competing explanations to a concrete report; the boundary section (primer_glm/primer_glm.md:1409–1424) instead identifies when more design information or specialist methods are needed. Practice (primer_glm/primer_glm.md:1430 and primer_glm/primer_glm.md:1479–1501) follows those referrals so the reader can exercise both prediction decisions and boundary recognition with feedback. Merging these closing sections would make those distinct tasks harder to find. The reviewer found no substantive structural or reader-depth blocker and retained the hierarchy.

At `8f7f012`, synthesis begins at primer_glm/primer_glm.md:1365 and
has children at primer_glm/primer_glm.md:1369 and primer_glm/primer_glm.md:1379;
boundaries begin at primer_glm/primer_glm.md:1393 with children at
primer_glm/primer_glm.md:1397 and primer_glm/primer_glm.md:1404; exercises begin
at primer_glm/primer_glm.md:1414 with children at primer_glm/primer_glm.md:1418,
primer_glm/primer_glm.md:1441, primer_glm/primer_glm.md:1463 and
primer_glm/primer_glm.md:1481. The independent editorial comparison above
explains the current grouping; rendered contents at this revision still require
integration review.

Integration separately reported 23 example passes and render QA at `46bcfa4`, and PDF pages 1, 2, 11, 44, 52 and 70 legible after the contents spacing correction in `7a0fcb2`; the PDF is untagged and interactive assistive technology was not checked.

The additions at `49d2cdd` and `9f0396f` strengthen orientation, inverse-link interpretation and transitions; the final change at `0245c03` (primer_glm/primer_glm.md:1121) replaces “distinct observation model” with “distinct model for the zero process”. It does not change the diagnostic result or the distinction from detection at primer_glm/primer_glm.md:1058. The structural reviewer reviewed the dependent zero-process and combined-case transitions through `9f0396f`; the integrator inspected the final wording change. No blocking structural or reader-depth gap was found. Historical content, numerical, example, visual and release evidence retains its original reviewer and execution limits; none was rerun in this structural review.

## Route transition evidence

The historical independent reading and the later targeted trace-cell review have different scopes, as recorded above. Examples are illustrative to the reviewer; additional fixed-input numerical execution is reported separately.

Route r03 continuity status: **verified within this scoped prose review**. The brief does not require one dataset to combine different response types. The choice of observation and likelihood (primer_glm/primer_glm.md:186), binomial fit and interpretation (primer_glm/primer_glm.md:202), offset calculation and model (primer_glm/primer_glm.md:233), interaction contrast (primer_glm/primer_glm.md:488), and separation repair (primer_glm/primer_glm.md:399) provide distinct applications, brought together as design decisions at primer_glm/primer_glm.md:1371. The reader must transfer the binomial interaction method to a count-rate model: no numerical Poisson offset-plus-interaction calculation is provided. This targeted review did not execute examples or complete the then-outstanding technical review; later checks are recorded separately.

The preceding synthesis locator belongs to the historical revision; its
current design-to-revision counterpart is primer_glm/primer_glm.md:1391–1397.

| route_id | concept_id(s) | transition (from to) | linked input and reader operation | intermediate reasoning or decision | result | interpretation | material limitation | execution status | gap and reader consequence | original IDs |
|---|---|---|---|---|---|---|---|---|---|---|
| r01 | c01,c02,c03,c22 | input to interpreted result | primer_glm/primer_glm.md:113 and primer_glm/primer_glm.md:115: penguin dataset and species–island design | primer_glm/primer_glm.md:134 and primer_glm/primer_glm.md:136: fitted means and observation intervals | primer_glm/primer_glm.md:136: worked result | primer_glm/primer_glm.md:136: interpret target | primer_glm/primer_glm.md:143: selection and missingness | illustrative | c22 historical gap at `5f8bec3`; the revised condition, counterexample and limitations were independently reviewed at primer_glm/primer_glm.md:566–574 (issue #488) | R01, C01,C02,C03,C22 |
| r02 | c04,c05,c06,c07 | input to interpreted result | primer_glm/primer_glm.md:158: family/link and predictor | primer_glm/primer_glm.md:327, primer_glm/primer_glm.md:339 and primer_glm/primer_glm.md:351: score, information and hand IRLS | primer_glm/primer_glm.md:360: worked result | primer_glm/primer_glm.md:360: interpret target | primer_glm/primer_glm.md:383: singular fitting | illustrative | none found in independent content read | R02, C04,C05,C06,C07 |
| r03 | c08 | grouped binomial example | primer_glm/primer_glm.md:205–210: grouped successes and failures | primer_glm/primer_glm.md:211–212: fit group probabilities | primer_glm/primer_glm.md:215: fitted group probabilities | primer_glm/primer_glm.md:215: odds ratio and probability difference | primer_glm/primer_glm.md:194: dependence and detection | illustrative | primer_glm/primer_glm.md:217 relates the earlier three-of-eight illustration to the reference group; the grouped example adds a restored group | R03, C08 |
| r03 | c23 | separated binomial example | primer_glm/primer_glm.md:399: separated observations | primer_glm/primer_glm.md:399: unpenalised likelihood approaches its supremum; primer_glm/primer_glm.md:401 and primer_glm/primer_glm.md:403–414: penalised objective and fit | primer_glm/primer_glm.md:401: penalised probabilities | primer_glm/primer_glm.md:401: penalty choice changes probabilities | primer_glm/primer_glm.md:397: tuning and uncertainty | illustrative | separate case from grouped binomial example | R03, C23 |
| r03 | c09 | exposure example | primer_glm/primer_glm.md:225 and primer_glm/primer_glm.md:227: counts and exposure | primer_glm/primer_glm.md:233: offset and unequal effort; primer_glm/primer_glm.md:243–244: generate counts; primer_glm/primer_glm.md:245–246: fit offset model | primer_glm/primer_glm.md:250: rate-ratio interpretation; numerical fit result not reported | primer_glm/primer_glm.md:250: account for effort | primer_glm/primer_glm.md:233: proportionality may fail | illustrative | separate example; transfer to interaction case remains for reader | R03, C09 |
| r03 | c10 | interaction example | primer_glm/primer_glm.md:488: four simulated groups | primer_glm/primer_glm.md:490: link-scale contrasts | primer_glm/primer_glm.md:490: probability contrasts | primer_glm/primer_glm.md:490: scale and baseline change interpretation | primer_glm/primer_glm.md:488: saturated simulation is not ecological evidence | illustrative | separate example; transfer to a count-rate interaction is left to the reader | R03, C10 |
| r04 | c11,c12,c13,c14 | input to interpreted result | primer_glm/primer_glm.md:582: simulated positive Gamma measurements | primer_glm/primer_glm.md:584 and primer_glm/primer_glm.md:586: diagnosis and refit; primer_glm/primer_glm.md:590: predictive coverage | primer_glm/primer_glm.md:592: worked result | primer_glm/primer_glm.md:592: interpret target | primer_glm/primer_glm.md:590: remaining interval undercoverage | illustrative | none found in independent content read | R04, C11,C12,C13,C14 |
| r05 | c15,c16 | input to interpreted result | primer_glm/primer_glm.md:619: count dispersion | primer_glm/primer_glm.md:664, primer_glm/primer_glm.md:678 and primer_glm/primer_glm.md:726: quasi versus NB and fitted checks | primer_glm/primer_glm.md:726: worked result | primer_glm/primer_glm.md:726: interpret target | primer_glm/primer_glm.md:732 and primer_glm/primer_glm.md:734: NB tail remains discrepant | illustrative | none found in independent content read | R05, C15,C16 |
| r06 | c17 | input to interpreted result | primer_glm/primer_glm.md:752: repeated sites | primer_glm/primer_glm.md:788: integrated likelihood; primer_glm/primer_glm.md:784: group prediction | primer_glm/primer_glm.md:844: worked result | primer_glm/primer_glm.md:844: interpret target | primer_glm/primer_glm.md:846: few groups and parameter uncertainty | illustrative | none found in independent content read | R06, C17 |
| r10 | c18 | input to interpreted result | primer_glm/primer_glm.md:864: nonlinear gradient | primer_glm/primer_glm.md:872 and primer_glm/primer_glm.md:889: basis and penalty; primer_glm/primer_glm.md:903–915: simulation and fit | primer_glm/primer_glm.md:929: worked result | primer_glm/primer_glm.md:929: interpret target | primer_glm/primer_glm.md:933: pointwise uncertainty and assumptions; primer_glm/primer_glm.md:937: separate concurvity case | illustrative | separate cases; no execution repeated in locator review | R10, C18 |
| r07 | c19 | input to interpreted result | primer_glm/primer_glm.md:1012: simulated zero-inflated counts | primer_glm/primer_glm.md:1019: fit mixture and hurdle models | primer_glm/primer_glm.md:1031: fitted probabilities | primer_glm/primer_glm.md:1031: interpret target | primer_glm/primer_glm.md:1006 and primer_glm/primer_glm.md:1068: fitting instability, detection and non-identifiability | illustrative | theoretical matched distributions at :984–986 at `b10fa283830840c7e6199431c04aa89a628761cb` are a separate illustration; current source :992–1000 | R07, C19 |
| r11 | c25 | unordered illustration and separate simulated fit | primer_glm/primer_glm.md:1196: fixed category ratios | primer_glm/primer_glm.md:1196: normalised weights | primer_glm/primer_glm.md:1196: changed category probabilities | primer_glm/primer_glm.md:1196: relative and absolute changes differ | primer_glm/primer_glm.md:1200: sparse categories and separation | illustrative | fit at primer_glm/primer_glm.md:1200 uses a separate simulated sample | R11, C25 |
| r11 | c26 | ordered model to held-out comparison | primer_glm/primer_glm.md:1239: simulated proportional-odds violation | primer_glm/primer_glm.md:1239: fit ordinal and threshold-specific models | primer_glm/primer_glm.md:1241: held-out scores | primer_glm/primer_glm.md:1241: compare multinomial alternative | primer_glm/primer_glm.md:1237: proportional odds can fail | illustrative | distinct from unordered illustration and separate ordinal fit at :1221 | R11, C26 |
| r08 | c20 | count posterior to predictive repair | primer_glm/primer_glm.md:1273: counts and Gamma prior | primer_glm/primer_glm.md:1277: predictive distribution | primer_glm/primer_glm.md:1283: replicated zero discrepancy | primer_glm/primer_glm.md:1285: fixed-shape NB2 repair | primer_glm/primer_glm.md:1285: fixed shape and same-data checks | illustrative | distinct from logistic case; no execution repeated | R08, C20 |
| r08 | c21 | logistic posterior to predictive check | primer_glm/primer_glm.md:1293: logistic model and priors | primer_glm/primer_glm.md:1295: prior predictive checks; primer_glm/primer_glm.md:1301, primer_glm/primer_glm.md:1309 and primer_glm/primer_glm.md:1317: grid and Metropolis chains; primer_glm/primer_glm.md:1335: posterior predictive checks | primer_glm/primer_glm.md:1339: replicated binary outcomes drawn from the grid posterior | primer_glm/primer_glm.md:1339: compare observed and simulated discrepancies | primer_glm/primer_glm.md:1329 and primer_glm/primer_glm.md:1339: finite chains and model-dependent checks | illustrative | distinct from count case; no execution repeated | R08, C21 |
| r05 | c15,c16 | combined diagnostic to revised model | primer_glm/primer_glm.md:1113: fit prespecified candidates | primer_glm/primer_glm.md:1117–1119: define and simulate discrepancies; primer_glm/primer_glm.md:1123–1127: inspect results | primer_glm/primer_glm.md:1129: interpret candidate changes | primer_glm/primer_glm.md:1137: compare joint held-site scores | primer_glm/primer_glm.md:1131, primer_glm/primer_glm.md:1147 and primer_glm/primer_glm.md:1159: site effect not identified, one split and parameter uncertainty | illustrative | no unresolved content gap; numerical and release gates remain separate | R05, C15,C16 |
| r06 | c17 | combined diagnostic to revised model | primer_glm/primer_glm.md:1113: fit prespecified candidates | primer_glm/primer_glm.md:1117–1119: define and simulate discrepancies; primer_glm/primer_glm.md:1123–1127: inspect results | primer_glm/primer_glm.md:1129: interpret candidate changes | primer_glm/primer_glm.md:1137: compare joint held-site scores | primer_glm/primer_glm.md:1131, primer_glm/primer_glm.md:1147 and primer_glm/primer_glm.md:1159: site effect not identified, one split and parameter uncertainty | illustrative | no unresolved content gap; numerical and release gates remain separate | R06, C17 |
| r10 | c18 | combined diagnostic to revised model | primer_glm/primer_glm.md:1113: fit prespecified candidates | primer_glm/primer_glm.md:1117–1119: define and simulate discrepancies; primer_glm/primer_glm.md:1123–1127: inspect results | primer_glm/primer_glm.md:1129: interpret candidate changes | primer_glm/primer_glm.md:1137: compare joint held-site scores | primer_glm/primer_glm.md:1131, primer_glm/primer_glm.md:1147 and primer_glm/primer_glm.md:1159: site effect not identified, one split and parameter uncertainty | illustrative | no unresolved content gap; numerical and release gates remain separate | R10, C18 |

## Adversarial depth gate

An independent semantic locator review at `ea93f6d` inspected all 26 concept
rows against the brief and the cited explanation, action, interpretation
and limitation passages. It found two role mismatches, corrected below: c12
now cites the realised comparison interpretation, and c18 cites the smooth
fit rather than only the linear comparator. The remaining 24 rows had
relevant passages for each cited role. Some cells cite part of a multi-line
example or different examples. This is not an independent execution, a
complete technical audit, or proof that separately cited cases form one
continuous trace; prior reviewer and execution provenance remains distinct.

| route_id | route tier | concept_id | explanation locator | example/action locator | interpretation locator | limitation locator | evidence revision | reviewer | status | finding | scope decision | original IDs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| r01 | primary | c01 | primer_glm/primer_glm.md:71 | primer_glm/primer_glm.md:115 | primer_glm/primer_glm.md:134 | primer_glm/primer_glm.md:143 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | mechanism, action, interpretation and boundary independently read | retain; no scope reduction | R01, C01 |
| r01 | primary | c02 | primer_glm/primer_glm.md:83 | primer_glm/primer_glm.md:103 | primer_glm/primer_glm.md:109 | primer_glm/primer_glm.md:115 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | mechanism, action, interpretation and boundary independently read | retain; no scope reduction | R01, C02 |
| r01 | primary | c03 | primer_glm/primer_glm.md:97 | primer_glm/primer_glm.md:136 | primer_glm/primer_glm.md:136 | primer_glm/primer_glm.md:143 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | mechanism, action, interpretation and boundary independently read | retain; no scope reduction | R01, C03 |
| r02 | primary | c04 | primer_glm/primer_glm.md:158 | primer_glm/primer_glm.md:164 | primer_glm/primer_glm.md:168 | primer_glm/primer_glm.md:182 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | mechanism, action, interpretation and boundary independently read | retain; no scope reduction | R02, C04 |
| r02 | primary | c05 | primer_glm/primer_glm.md:327 | primer_glm/primer_glm.md:331 | primer_glm/primer_glm.md:331 | primer_glm/primer_glm.md:333 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | mechanism, action, interpretation and boundary independently read | retain; no scope reduction | R02, C05 |
| r02 | primary | c06 | primer_glm/primer_glm.md:337 | primer_glm/primer_glm.md:339 | primer_glm/primer_glm.md:347 | primer_glm/primer_glm.md:337 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | mechanism, action, interpretation and boundary independently read | retain; no scope reduction | R02, C06 |
| r02 | primary | c07 | primer_glm/primer_glm.md:351 | primer_glm/primer_glm.md:360 | primer_glm/primer_glm.md:362 | primer_glm/primer_glm.md:383 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | mechanism, action, interpretation and boundary independently read | retain; no scope reduction | R02, C07 |
| r03 | primary | c08 | primer_glm/primer_glm.md:190 | primer_glm/primer_glm.md:211 | primer_glm/primer_glm.md:215 | primer_glm/primer_glm.md:194 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | mechanism, action, interpretation and boundary independently read | retain; no scope reduction | R03, C08 |
| r03 | primary | c09 | primer_glm/primer_glm.md:225 | primer_glm/primer_glm.md:245 | primer_glm/primer_glm.md:250 | primer_glm/primer_glm.md:233 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | mechanism, action, interpretation and boundary independently read | retain; no scope reduction | R03, C09 |
| r03 | primary | c10 | primer_glm/primer_glm.md:488 | primer_glm/primer_glm.md:490 | primer_glm/primer_glm.md:490 | primer_glm/primer_glm.md:488 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | interpretation at primer_glm/primer_glm.md:490; covariance and uncertainty at primer_glm/primer_glm.md:492 | retain; no scope reduction | R03, C10 |
| r04 | primary | c11 | primer_glm/primer_glm.md:268 | primer_glm/primer_glm.md:272 | primer_glm/primer_glm.md:283 | primer_glm/primer_glm.md:285 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | mechanism, action, interpretation and boundary independently read | retain; no scope reduction | R04, C11 |
| r04 | primary | c12 | primer_glm/primer_glm.md:424 | primer_glm/primer_glm.md:438 | primer_glm/primer_glm.md:438 | primer_glm/primer_glm.md:457 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | mechanism, action, interpretation and boundary independently read | retain; no scope reduction | R04, C12 |
| r04 | primary | c13 | primer_glm/primer_glm.md:426 | primer_glm/primer_glm.md:607 | primer_glm/primer_glm.md:592 | primer_glm/primer_glm.md:590 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | prediction mechanism at primer_glm/primer_glm.md:426–428 and primer_glm/primer_glm.md:558; Gamma simulation setup at primer_glm/primer_glm.md:582; prediction and interval calculation at primer_glm/primer_glm.md:607–611 | retain; no scope reduction | R04, C13 |
| r04 | primary | c14 | primer_glm/primer_glm.md:514 | primer_glm/primer_glm.md:536 | primer_glm/primer_glm.md:552 | primer_glm/primer_glm.md:554 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | mechanism, action, interpretation and boundary independently read | retain; no scope reduction | R04, C14 |
| r05 | alternative | c15 | primer_glm/primer_glm.md:664 | primer_glm/primer_glm.md:712 | primer_glm/primer_glm.md:726 | primer_glm/primer_glm.md:674 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | quasi fit at primer_glm/primer_glm.md:711–713 and comparison at primer_glm/primer_glm.md:726; mechanism and boundary independently read | retain; no scope reduction | R05, C15 |
| r05 | alternative | c16 | primer_glm/primer_glm.md:678 | primer_glm/primer_glm.md:713 | primer_glm/primer_glm.md:726 | primer_glm/primer_glm.md:734 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | simulation begins at primer_glm/primer_glm.md:701 and fitting at primer_glm/primer_glm.md:711–713; interpretation and boundary independently read | retain; no scope reduction | R05, C16 |
| r06 | alternative | c17 | primer_glm/primer_glm.md:752 | primer_glm/primer_glm.md:832 | primer_glm/primer_glm.md:844 | primer_glm/primer_glm.md:848 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | prediction distinction at primer_glm/primer_glm.md:784 and primer_glm/primer_glm.md:844–848; setup at primer_glm/primer_glm.md:802 and fit at primer_glm/primer_glm.md:832; boundary independently read | retain; no scope reduction | R06, C17 |
| r10 | alternative | c18 | primer_glm/primer_glm.md:872 | primer_glm/primer_glm.md:914 | primer_glm/primer_glm.md:929 | primer_glm/primer_glm.md:933 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | basis at primer_glm/primer_glm.md:872; simulation starts at primer_glm/primer_glm.md:903, fit at primer_glm/primer_glm.md:914–915 and result at primer_glm/primer_glm.md:929; separate concurvity case at primer_glm/primer_glm.md:935–939 | retain; no scope reduction | R10, C18 |
| r07 | alternative | c19 | primer_glm/primer_glm.md:957 | primer_glm/primer_glm.md:1012 | primer_glm/primer_glm.md:1031 | primer_glm/primer_glm.md:1068 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | simulation at primer_glm/primer_glm.md:1012; fit at primer_glm/primer_glm.md:1019; interpretation and boundary independently read | retain; no scope reduction | R07, C19 |
| r08 | alternative | c20 | primer_glm/primer_glm.md:1251 | primer_glm/primer_glm.md:1257 | primer_glm/primer_glm.md:1259 | primer_glm/primer_glm.md:1267 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | mechanism, action, interpretation and boundary independently read | retain; no scope reduction | R08, C20 |
| r08 | alternative | c21 | primer_glm/primer_glm.md:1335 | primer_glm/primer_glm.md:1339 | primer_glm/primer_glm.md:1339 | primer_glm/primer_glm.md:1329 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | logistic model context at primer_glm/primer_glm.md:1293; prior predictive checks at primer_glm/primer_glm.md:1295; posterior predictive mechanism at primer_glm/primer_glm.md:1335 and grid-based example at primer_glm/primer_glm.md:1339 | retain; no scope reduction | R08, C21 |
| r01 | primary | c22 | primer_glm/primer_glm.md:568 | primer_glm/primer_glm.md:566 | primer_glm/primer_glm.md:570 | primer_glm/primer_glm.md:572 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent scoped reviewer, 26 November | verified | conditional completeness, population average and MAR limitations independently assessed at primer_glm/primer_glm.md:566–574; historical gap at `5f8bec3` recorded above | retain expanded explanation; no scope reduction | R01, C22 |
| r03 | primary | c23 | primer_glm/primer_glm.md:395 | primer_glm/primer_glm.md:401 | primer_glm/primer_glm.md:401 | primer_glm/primer_glm.md:397 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | mechanism, action, interpretation and boundary independently read | retain; no scope reduction | R03, C23 |
| r09 | reference-only | c24 | primer_glm/primer_glm.md:1413 | primer_glm/primer_glm.md:1497 | primer_glm/primer_glm.md:1415 | primer_glm/primer_glm.md:1424 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | reference-only recognition and boundaries independently read; no executed tutorial | retain; no scope reduction | R09, C24 |
| r11 | alternative | c25 | primer_glm/primer_glm.md:1179 | primer_glm/primer_glm.md:1200 | primer_glm/primer_glm.md:1196 | primer_glm/primer_glm.md:1200 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | baseline-category logits and softmax at primer_glm/primer_glm.md:1179–1194; fitted probabilities at primer_glm/primer_glm.md:1200; interpretation of relative and absolute changes at primer_glm/primer_glm.md:1196 is a separate fixed-probability illustration | retain; no scope reduction | R11, C25 |
| r11 | alternative | c26 | primer_glm/primer_glm.md:1208 | primer_glm/primer_glm.md:1239 | primer_glm/primer_glm.md:1241 | primer_glm/primer_glm.md:1237 | 2a7a50cbe9423d1a8ffd87a23f526d920c126d56 | independent content reviewer; structural delta reviewer | verified | mechanism, action, interpretation and boundary independently read | retain; no scope reduction | R11, C26 |

The earlier source and matrix binding used squash-merge commit `0ff4b25`, containing the source blob reviewed at `190d12d`. The current matrix binding is `2a7a50c`; the scoped delta and locator reconciliation are recorded below. The matrix rows bind the current source revision for schema consistency. The c22 row records the earlier scoped independent review; other rows carry forward evidence for unchanged passages, with shifted locators.
Their independent content and structural evidence remains at `46bcfa4` and
earlier revisions as described above; unchanged passages carry that evidence
forward without a new execution. The r09/c24 locator update uses the earlier
editorial review. At `8f7f012`, the corresponding recognition input is
primer_glm/primer_glm.md:1399, specialist referrals are at
primer_glm/primer_glm.md:1401–1408, the missing-design boundary is at
primer_glm/primer_glm.md:1410, and practice and feedback are at
primer_glm/primer_glm.md:1483–1487. The independent editorial
review at the preceding recorded source assessed this reference-only treatment; it did not execute a specialist
fitting tutorial.

## Issue #663 scoped revision review, 29 November 2026

Compared `0ff4b2599d01cfd6ddff260f98fbb5bfba954d32` with `2a7a50cbe9423d1a8ffd87a23f526d920c126d56`: source lines 1401–1405 add a model report, and lines 1458–1460 and 1469–1471 replace three exercises and feedback. The three HTML variants and PDF were regenerated. An independent technical reviewer checked the arithmetic and report against the combined-case results at lines 1155–1159; an independent reader reviewer checked the changed and adjacent synthesis, categorical, Bayesian, practice and boundary routes. Neither performed a new independent whole-document audit or refit. The fresh weights normalise to (0.4, 0.5, 0.1) then (0.25, 0.625, 0.125); ordinal probabilities are approximately (0.269, 0.462, 0.269); the posterior is Beta(8,9), mean 8/17. The report distinguishes new-site marginal and hypothetical conditional means, future-count and mean intervals, and selection and parameter uncertainty. No scoped content gap was found.

The integrator compared the source diff and reconciled shifted current locators: r09/c24 recognition, action, interpretation and limitation now cite lines 1413, 1497, 1415 and 1424. The unchanged transition and concept passages retain historical review and execution provenance; the schema's current revision cells bind those passages, not a fresh independent review. Historical locator statements explicitly bound to earlier revisions remain historical. The current synthesis, boundary and practice headings are at 1373, 1407 and 1428; new reporting and practice do not alter their hierarchy. The existing case trace precedes the insertion and remains unchanged.

`just all` in the pinned Pandoc image passed with maths-option deprecation warnings; `just render-qa primer_glm` passed deterministic HTML and asset checks. The implementer inspected changed PDF pages 96–97 and 101–103 and representative opening 1, table 74, code 55 and figure 11: pass. `just lint-links primer_glm/primer_glm.html` found zero offline issues and `git diff --check` passed. These are scoped checks on `2a7a50c`, not a new execution of all examples. Interactive accessibility was not retested; the PDF is untagged. The subsequent current release check is recorded below.

## Execution and independent verification

The independent reviewer read the complete source at the preceding SHA stated above after the prior combined-case finding. Earlier whole review at SHA `167c5d654cd62e7dd463bb45dd141e3636300fdeb84c84ad1d794432bd6cd011` failed the expanded combined route, then the reviewer scoped the diagnostic repair and read the whole frozen source again. The prior source was not saved for an exact textual diff; the final full read establishes the historical prose judgement without assuming no other changes; later source revisions received only the scoped reviews described above. The initial independent reviewer also checked selected algebra and independently evaluated the fixed combined fixture using Simpson quadrature: joint log density −5.200793738832468 and F(0), F(5), F(6) 0.4090556883, 0.9692510412, 0.9825167897. This is not independent model fitting or validation.

The example author reports pinned offline `just examples glm combined-r combined-python combined-julia` passed on the isolated implementation commits, including the diagnostic addendum; the reviewer did not rerun those fits. The final 23-entry manifest passed in pinned runtimes; the independent content reviewer did not rerun it. The earlier 20-entry manifest and build checks belong to the fa462de9 predecessor. A code pass does not approve prose, identify ecological mechanisms, or establish production-grade numerical robustness. glmmTMB snippet remains illustrative and is not verified in its runtime.

### Historical targeted technical and source-delta review

At source `0245c03` (SHA-256 `7a450cfc3c9a1eabd5631eb9ed66fcffacd08cf58d2fc183c52e6bcb30211f83`), an independent reviewer inspected lines 149–283, 290–410, 420–471, 488–501, 560–589 and 1090–1155, and compared the source against `858f4ef`. They re-derived selected binomial odds, logistic score, information and first IRLS update, offset and grouped-binomial calculations, covariance interval algebra and residual-bin squares. The review identified the opening claim that prediction for a new site requires holding sites out: that describes evaluation, not prediction. Source commit `2427632` corrects that sentence at primer_glm/primer_glm.md:18; the source delta contains no other prose changes and leaves line positions unchanged. The independent review of the dependent integrated prediction at primer_glm/primer_glm.md:1093 remains applicable. Existing route and concept mappings are carried forward on that basis, not claimed as a fresh whole-source audit.

A second independent reviewer inspected source lines 610–1370 at `0245c03`, checking selected NB2 moments, random-intercept marginal mean, zero-inflated moments, Gamma posterior and predictive quantiles, and beta-binomial hierarchy by independent calculations. For NB2 mean 4 and size 2, the variance is 12 and zero probability 1/9; a Gamma(shape 30, rate 13) posterior has 95% interval approximately 1.557–3.204 and predictive interval 0–6. Reproduction command: `python .scratch/outline-audit-471/glm-independent-calculations.py` (ignored scratch script records the remaining inputs). They also ran `python examples/combined.py` from `primer_glm` against the fixed fixture, reproducing joint log density −5.200793738832468 and predictive interval 0–6. This fixture does not independently refit the R model. No additional substantive error was found in the claims examined; R fits, all numerical claims, full source freshness and exhaustive citations were not independently checked.

At `2427632`, the pinned `just -f primer_glm/Justfile full`, `just render-qa primer_glm` and `just lint-links primer_glm/primer_glm.html primer_glm/primer_glm.mathjax.html primer_glm/primer_glm.mathml.html` passed. The reviewer inspected PDF pages 1, 4, 5, 11 and 52 (opening, changed sentence, notation table, figure and code). The render report still marks visual inspection pending; this statement records the actual scoped inspection. Interactive accessibility checks remain unperformed and the PDF is untagged.

A subsequent identity inventory checked all 31 distinct external URLs in the source, including 12 DOI links, against primary records or documentation; see `primer_glm/primer_glm.sources.md`. Ferrari and Cribari-Neto was identified through a publisher-indexed record after the direct article page returned 403. Wedderburn was identified in the publisher issue index; the direct article page was inaccessible. The MCMC publisher page exposed only an iframe, so its author preprint identifies the published DOI. These are identity checks, not exhaustive full-text or claim verification. The Dryad version citation year differs from the pinned package documentation and is attributed in `primer_glm/data/README.txt`.

## Reconcile earlier evidence

The earlier original content-depth gaps, hurdle q-notation defect, duplicate concurvity, and separated-example wording were repaired in the historical fa462de9 audit. The 167c5d65 review found a new combined diagnostic-to-repair gap and an invalid site-total correlation phrase; the independent re-review of the preceding source found both repaired. The prior primary-source checks cover documented dataset licences/provenance, methods and software at their recorded scope; original Dryad bytes, some publisher landing pages and exhaustive external claims were not verified. Current combined mgcv references use documented `nb`, random-effect smooths, REML and new-level prediction semantics; the author checked implementation against the installed package, not all possible versions. See the source-verification, combined-case and independent reports in the editorial scratch evidence.

A bounded follow-up on 23 November 2026 checked the eight DOI references that had produced access errors. Publisher records or publisher-indexed excerpts identified all eight. Opened publisher content supported the cited general claims for Wood's smoothing-parameter estimation, MacKenzie's imperfect detection and Rue's latent Gaussian framework. Publisher search excerpts supported the specific quasi-likelihood and beta-regression claims for Wedderburn and Ferrari; Price and McCullagh were checked for identity and topic, and Cox for identity only. Some full-text pages remained inaccessible; this is not exhaustive source or freshness verification, and no fresh Lychee run was performed. The detailed URL-by-URL record is `.scratch/outline-audit-471/glm-source-followup.md`.

On 25 November at commit `3986eb8`, `just primer-audit primer_glm` passed: revision-bound evidence, configured executable examples, pinned full build and figure reproducibility, render QA, freshness, Markdown lint and offline primary HTML links. Markdown lint reported one pre-existing advisory bare URL in this audit. The rebuild changed the PDF bytes; the previously committed, visually inspected PDF was restored after the check. This execution does not replace the content review.

## Issue #663 release check, 29 November 2026

In a fresh local clone at `a0af898`, `just primer-audit primer_glm` passed: the revision-bound evidence and Git locator checks, all 23 configured examples, figure generation and reproducibility, pinned full render and automated render QA, freshness for 32 source/output pairs, Markdown lint and offline primary HTML link check. The lint result was zero enforced findings and one existing advisory MD034 in this audit; the offline link check reported zero findings. Pandoc emitted maths-option deprecation warnings. The clone's rebuilt PDF had identical extracted text and PDF metadata apart from creation date and file size; the committed PDF was retained. Full log: `/tmp/primer-663-release-check/.scratch/issue-663-release-check/primer-audit.log` (local scratch, not durable repository evidence).

The only subsequent change before `cb28b13` corrected the attribution of the notation placement suggestion in this audit; it did not change the source, published outputs or executable examples. At `cb28b13`, `just check-primer-evidence primer_glm/primer_glm.brief.md primer_glm/primer_glm.audit.md`, `python3 -I maintenance/scripts/check/primer_audit.py --project primer_glm`, and `git diff --check` passed. The full audit is therefore reported at `a0af898`, not as an exact-head execution. At source/output `2a7a50c`, an independent visual and browser reviewer ran `just browser-qa primer_glm/primer_glm.html primer_glm/primer_glm.mathjax.html primer_glm/primer_glm.mathml.html`: zero failures using Playwright 1.61.1 and Chromium 149. The sample covered skip-link focus, landmarks, the first contents toggle and link, renderer switches and the no-JavaScript fallback; the fallback was skipped for MathML. The reviewer inspected PDF contents pages 1–3 and changed pages 96–97 and 101–103, finding no clipping or overlap and sound cross-page continuations. These are sampled checks, not a full HTML visual or PDF page review. The PDF is untagged; interactive assistive-technology checks remain unperformed. PR CI and review remain required before merge.

## Issue #928 output evidence reconciliation, 7 December 2026

The source, all three committed HTML variants and PDF at `544b013` are
unchanged from `2a7a50c`; the #663 output checks and independent sample above
therefore applied to the committed artefacts at that checkpoint within their stated scope.
The full audit ran at `a0af898`, not at this revision. The rebuilt PDF was
not byte-identical and the inspected committed PDF was retained. This
reconciliation does not repeat example execution, source freshness, full visual
inspection or assistive-technology testing. The PDF remains untagged.

## Publication Date Reconciliation, 20 December 2026

Issue #1058 corrects the publication date from 22 November 2026 to 29 November 2026,
reflecting the substantive review recorded in #664. The bound source and
brief, including all route, concept and locator evidence, retain their recorded
revisions and review scope. The previous published outputs at `2a7a50c`
provide the comparison baseline.

The pinned `just full` and `just render-qa primer_glm` passed. Each HTML
output matches its previously committed counterpart byte for byte after
substituting the publication date in the navbar. The 106-page PDF has the
same page count and extracted text per page after substituting its title-page
date and normalising whitespace. Raster samples of pages 1, 11, 55 and 74
were visually inspected. A separate 120 dpi raster comparison found identical
samples for the non-opening pages and a change confined to the date line on
page 1. The PDF remains untagged. Example execution, renewed technical and
source review, browser interactions and assistive-technology testing were
outside this date correction; earlier checks retain their original scope.

The regenerated files have these SHA-256 values.

- `primer_glm.html`: `4b6e8318defa9b7f4f185cab7db156094bb716a4f57e055488f3112c09d43316`
- `primer_glm.mathjax.html`: `bd77af9fb444fd150ea2f4c2ca7f56e49909d100f09520cc4ffef256684bc6a8`
- `primer_glm.mathml.html`: `7f3502af0262567769f45121907b13688ecb6ca6f166f5388606790e446014fe`
- `primer_glm.pdf`: `b69a2e8f3688193afc27434a285d689c8bebd4558b3e79e239c674ee2ee0e0ae`

## Release readiness checklist

- Content gate: **pass** within the recorded historical whole-source and current scoped delta reviews; no new whole-document technical review is claimed.
- Structural gate: **pass**: the independent reader reviewed the whole current source, every top-level boundary and the primary HTML contents as recorded above.
- Release readiness: **ready** subject to PR CI and review; the #663 checks and their advisory limitations are recorded above; review and CI for this evidence change remain outstanding.

## Historical release readiness checklist

This checklist and its decisions describe the previous release, not the current issue #663 readiness decision above.

| Gate | Decision | Evidence or limitation |
|---|---|---|
| Content integration | reviewed | The 26 November review found a primary r01/c22 gap at `5f8bec3` (#488). An independently reviewed explanation and counterexample at `ea93f6d` address it; the then-current source was reread. Historical technical and execution evidence retains its recorded scope. |
| Source and locator binding | reviewed within scope | The earlier source was bound to `ea93f6d`. An independent semantic review inspected all 26 concept rows against their cited explanation, action, interpretation and limitation passages; two role locators were corrected and rechecked. This is not a new exhaustive connected-trace, technical or execution audit; prior evidence retains its recorded scope. |
| Examples | passed locally | `just primer-audit primer_glm` at source `ea93f6d` passed all 23 configured examples. The audit and brief were being revised during the run; example execution is separate from editorial judgement. CI examples also passed at `c024979`. |
| Build, render and visual | sampled | At `ea93f6d`, pinned builds and `just render-qa primer_glm` passed; the full audit rebuilt a byte-different PDF, which was restored. At output commit `117083d`, the pinned PDF build and render QA passed; independent inspection found earlier split words and stranded lines corrected. A later wider sample found Figure 7 interrupting a code listing across pages. At output commit `72b5b19`, the pinned PDF build and render QA passed; an independent reviewer checked pages 1–3, 5–6, 11, 17–18, 25, 33, 36–42, 53–54, 66–68, 72–74, 90–93 and 103–105. Figure 7 no longer interrupts the listing, the continued table repeats its headers, and no clipping or overlap was observed in this sample. A separate probe of the earlier PDF found figures interrupting prose and an introduced equation. At output commit `1de93ca`, the pinned PDF build and render QA passed. An independent reviewer inspected all nine figures and adjacent pages, specifically pages 1–3, 5–6, 10–14, 16–18, 21–23, 46–48, 59–61, 67–69, 83–85 and 92–94. Figures 3, 6, 7 and 8 no longer interrupt prose or code; captions stayed with figures, and no clipping or overlap was observed in that sample. Figure 9 occupies page 93 alone with substantial whitespace; pages 21 and 59 have significant whitespace before figures. This is sampled visual evidence, not an inspection of every page. Earlier contents and figure/table samples were inspected at `ea93f6d`. Interactive browser and assistive-technology checks were not performed. |
| Links and sources | bounded; online advisory issues | Offline HTML links passed. The latest online advisory reported 57 successes, seven errors (six 403 and one 302), seven unsupported and five redirects; it is not a clean pass. Risk-selected primary-source and technical checks are described above, with full-text and freshness limits. Direct publisher access to Ferrari and Wedderburn was unavailable; identity was verified through publisher-indexed records. An author-hosted Ferrari full manuscript (https://users.ime.usp.br/~sferrari/beta.pdf) and the Wedderburn publisher issue index were opened. Direct DOI access was not a pass. For source identity, the opened author manuscript and publisher issue index are accepted as bounded substitutes; the direct-access limitation remains disclosed and should be revisited if reader access is reported as impaired. Earlier online run: wrapper exited 0 while Lychee exited 2, with 68 total, 56 successes, four redirects, eight unsupported and eight errors (seven DOI 403 and one DOI redirect limit). The earlier publisher follow-up and this run remain historical. |
| Accessibility | advisory | Static HTML checks found `en-GB`, labelled contents and main landmarks, a skip link, nine images with nonempty alternative text, 78 valid contents targets and no duplicate IDs. Interactive browser, assistive-technology, keyboard and navigation checks remain unperformed and advisory under the publication-accessibility policy. The PDF is untagged; no conformance claim. |
| Repository, PR and CI | conditional | PR #507 checks and PR-body passed at `82bed7d`, after the source and output correction. This readiness update changes only the audit and brief; its final PR checks must pass before merge. |

- Content gate: **pass** (the former r01/c22 gap was independently reviewed after correction; the then-current source was reread and 26 concept-cell roles were inspected within the stated scope; the later correction received scoped review)
- Structural gate: **pass** (the earlier source hierarchy, complete primary HTML contents and sampled PDF contents destinations were independently reviewed; the correction did not change the hierarchy)
- Release readiness: **ready** subject to passing PR checks for this audit and brief update before merge. PR #507 checks and PR-body passed at `82bed7d`; the scoped independent correction review is recorded below. Advisory link and accessibility limitations above remain disclosed.

## Pilot learning

The original whole-current review caught an important catalogue-like diagnostic gap despite scores and executable predictions. Repair now carries the observed training pattern through candidate revision and retains the non-diagnostic site-total finding. Independent fixed-fixture checks do not replace fitting verification; runtime, output and release review remain separate.

## Scoped correction, 27 November 2026

Source `190d12d538f9ac9700a72c36522fbf4fae31f112` (SHA-256 `a9ee8afb265930574bdaa1025396f5023f21fe5dbff0ecc5607a0418e33340a1`) changes the unequal-exposure illustration at primer_glm/primer_glm.md:258 and the hurdle code notation at primer_glm/primer_glm.md:1010–1018. The first uses counts 1 and 6, exposures 1 and 3, pooled rate 7/4 and unweighted mean (1+2)/2; the pooled rate weights visit rates by exposure under the stated common-rate Poisson model. The second names the code probability `p_zero` and identifies it as $1-q$; this is a variable rename and does not change the likelihood. This is a scoped author review, not a new independent whole-document technical review. Earlier review and execution claims retain their original revisions and scope.

At `344efdd` (source SHA-256 `df737b7e02b6d00b94c58edff15cd67c21e357bbb01af1067c59f71e85a1682e`), an independent editorial reviewer reported reading all source lines 1–1495 and inspecting the HTML contents; a second reviewer examined lines 1373–1495 against the brief and noted that practice transfer uses supplied fitted results, not independent fitting. Neither found a material structural or depth defect within that scope. The exposure and hurdle notation findings were raised separately. This was not a full technical or release audit, and precedes the scoped corrections above.

The pinned `just full` build, `just render-qa primer_glm`, `just examples glm`, `just lint-changed` (including offline links), and `just check-primer-evidence primer_glm/primer_glm.brief.md primer_glm/primer_glm.audit.md` passed for this correction. Pandoc 3.11 used image `localhost/primers-pandoc@sha256:239428f1d61de725be479c72ada0bbe146a313791ee2d68333114b6c623ad771`. The build emitted Pandoc maths-option deprecation warnings; lint retained existing advisory findings. Render QA checked all three HTML variants and the 106-page PDF. The author visually inspected PDF pages 1, 11, 18–19, 55, 65–67 and 74, including both sides of the affected page breaks; text, equations, code, table and figure were legible and continuous. This is a sample, not a full visual review. The PDF is untagged; interactive keyboard, no-JavaScript, accessibility-tree and screen-reader checks were not performed. Configured example scripts passed; the changed inline hurdle listing was not independently executed by that runner, and the local rename was checked against its unchanged likelihood expression.

An independent delta reviewer inspected the correction and its evidence and identified stale readiness and CI claims in the audit and brief. That follow-up corrected those claims; CI was then unperformed. This was a scoped delta review, not a fresh whole-document technical or release audit.


## HTML maths fallback check, 27 November 2026

Issue #509 changes shared navigation and regenerates the three GLM HTML files
from source revision `0ff4b2599d01cfd6ddff260f98fbb5bfba954d32` with the
modified shared template and recipes in this change. `just html html-variants`
used `localhost/primers-pandoc:latest` (image ID `61d7d31cd74f`, Pandoc 3.11).
`just render-qa primer_glm` passed automated HTML and asset checks; its PDF
candidates on pages 1, 74, 55 and 11 were visually inspected, with no defect
seen. The PDF was unchanged and remains untagged. The focused fallback test,
`just check-variants`, and `just lint-links primer_glm/primer_glm.html` passed.

An independent reviewer tested commit `e185ac1` on the local GLM HTML file
using headless Google Chrome 158.0.8127.88 and CDP
`Emulation.setScriptExecutionDisabled`. With script
execution disabled before loading, the MathML link was visible, targeted the
corresponding file and appeared in the accessibility tree with the name
“Read the MathML version”; the renderer button was hidden. Tab focused the skip
link and then the MathML link; Enter opened the MathML output, which contained
781 native maths elements. With scripts enabled, the fallback was absent, the
visible switch was labelled “Switch to MathML”, and 781 MathJax containers
were present. This is a targeted check, not a review of broader navigation.
A screen-reader check was not performed and remains required as applicable
before release. This is an output check, not a renewed content audit. Existing
outputs for other primers do not gain the fallback until rebuilt.

A subsequent recipe correction for primers that use the implicit MathJax
default did not change GLM's primary HTML: `just html` reproduced the
browser-reviewed file byte for byte. A container render of fluid mechanics
confirmed the link and was discarded after inspection; existing published
fluid mechanics outputs were not changed. `just check-mathml-fallback` now
runs from `just check` and covers both explicit and implicit defaults.

## Scoped semantic locator correction, 5 December 2026

For #736, the reviewer inspected the affected passages at repository revision
`0f9ad4adf982fbae184bd048ffd59ffd3c599dff`; the source is unchanged from the
bound revision `2a7a50cbe9423d1a8ffd87a23f526d920c126d56`. The r04/c13
example/action now points to line 607: lines 607–611 predict held-out means,
construct plug-in observation intervals and calculate coverage. Lines 582–586
are setup, diagnosis and refit; lines 590–596 describe intervals, results and
the separate bootstrap. The explanation at 426, interpretation at 592 and
limitation at 590 were also inspected; the latter records undercoverage, with
its calibration and uncertainty limits explained at 592. The verified status
is retained for this corrected role, not renewed as a whole-document judgement.

The r07 transition describes the separate simulated fit at 1012–1031; its
limitation at 1006 and 1068 remains distinct. The matched theoretical comparison
was at 984–986 when the transition was recorded in `b10fa283830840c7e6199431c04aa89a628761cb`;
the current source puts its calculation and interpretation at 992–1000. The
historical brief checkpoint carries the same old line numbers and now names its
revision and current locations. No historical review or execution is reattributed
to this scoped mapping check. This check did not execute examples or repeat the
whole audit; all other historical evidence retains its stated revision and scope.

A separate reviewer inspected the changed mappings and the current r07 passage
and found no issue in that scope. `just check-primer-evidence` and the Git-backed
`primer_audit.py` check passed. The permission-enabled `just primer-audit primer_glm` run passed the configured examples, figure reproducibility, build
and automated render QA, then stopped at freshness because the checker sought
`packed-refs` in the linked-worktree metadata. In a disposable normal clone at
the same base with these evidence edits, `python3 -I maintenance/scripts/check/check.py fresh` passed 32 source/output pairs. The
remaining Markdown and offline primary-HTML link checks passed separately, with
one existing advisory bare URL in this audit. The rebuilt PDF had the same 106
pages and extracted text as the committed PDF, with a different creation date;
the committed PDF was restored. This is not a new visual or accessibility review.
