# Current baseline brief for Python for Expert R Users

- Issue and milestone: [#1088, feature dates, model inputs and evaluation populations](https://github.com/kaybenleroll/ai_assisted_research/issues/1088), following [#1082, published primer code review](https://github.com/kaybenleroll/ai_assisted_research/issues/1082).
- Brief revision: python-r-current-baseline-2026-12-31-v4
- Source revision: ba5a3793876eb91a12f9dd5fe7d978c76935ad2f
- Tracked path: `primer_python_for_r_users/primer_python_for_r_users.brief.md`.
- Author and decision owner: Codex implementing agent, 31 December 2026. Under delegated authority I adopt the current reader promise, scope, tiers and concept IDs below as the criteria for this revision. The source supplies the audience and chapter choices. The team has authorised this adoption for the correction. The choices record my present judgement and carry no claim of historical agreement or personal user approval.
- Reader: Experienced R practitioners who work with tidyverse, purrr and furrr and may enter by chapter, as stated in source lines 3–15 and 37.
- Prerequisites: R syntax, grouped data, mapping and parallel plans from lines 5–13 and 37. The modelling chapters assume familiarity with fitted values, residuals and prediction. The reader needs those distinctions to interpret the examples at lines 1012–1408. Explain Python interfaces and defaults at first use.
- Problem and motivation: A translation can preserve a table's shape and still change the eligible population, fit a different model or conceal a failed task. The source at lines 16–39 motivates checking the analytical contract at each step.
- Intended outcome: Translate a familiar workflow, identify the assumptions behind the result, challenge it with a changed input and decide whether to report, qualify or withhold the output. This outcome follows from lines 13–39, 1763–1888 and 2734–2831.
- Scope: Preserve the chapter choices at lines 3–37. Repair the dates, keys, failure reporting, modelling comparisons and evaluation denominators specified by #1088. Keep the deliberate R and Python contrasts, including formula and pipeline designs with different predictors.
- Exclusions: Lines 37 and 1793–1795 exclude introductory Python, exhaustive package coverage, a statistical textbook and useful churn estimation from eight synthetic rows. The benchmark concerns the fixture's behaviour. Production deployment, new runtime profiles and general migration of unrelated examples are outside this correction.
- Proposed dependency-led route: Establish identity, missingness and grain before grouping. Map explicit records to functions, then to tasks which can fail. Fit on available labels, distinguish predictions from later outcomes and qualify the report. Use the same keys to compare the Python result with the R baseline before replacing a workflow.
- Approximate depth: Give the reader enough intermediate results to identify why a changed input changes the answer and where its interpretation ends. Keep the chapter entry points at lines 7–13.
- Worked examples: Preserve the missing-ID summary at lines 166–201, the zero-order convention at 573–643, the retention fixture at 1791–1888 and the diagnostic split at 2624–2678.
- Real-world cases: The monthly retention and financial reconciliation scenarios at lines 2738–2831 supply the reporting and sign-off decisions. Use synthetic records to expose assumptions without customer data.
- Teaching-case contract: The retention case and the separate held-out evaluation example below fix the population, dates, inputs, outputs, failure policy and tests.
- Worked-case trace: Follow the route-keyed stages below. The other chapters use the distinct examples in the matrix because their decisions concern different objects, workloads or models.
- Core-concept depth matrix: This brief, below. The original source had no tracked route or concept IDs.
- Route classification and teaching spines: `migration` is primary because the source at lines 13–39 and 1791–1888 connects transformations, execution and reporting in one case. `functional`, `parallel`, `modelling`, `visualisation`, `performance` and `delivery` are alternative entry points because the source invites chapter-specific decisions at lines 7–13 and supplies distinct worked examples at lines 334–1790 and 1971–2935. `reference` covers the reading list at lines 3139 onwards.
- Figures, tables and equations: Keep the chart alongside the eligible and scored counts, the failed segment and the textual mean. Use tables for exact keys, score bands and monthly class counts because a chart could hide omitted rows. The plot comparisons at lines 1422–1569 teach a separate choice of visual encoding.
- Languages and executable examples: Plan `retention-python` and `temporal-python` in `python-chain` and `retention-r` in `r-graph`. Run `just examples python_for_r_users`. The R baseline covers the shared feature stage. The Python process pool and the temporal diagnostics have distinct tasks. Keep dependent fragments illustrative and label their preconditions.
- Code readability plan: Map the original R aggregation at line 1799 to `examples/retention_features.R`, the complete file at 1809 to `examples/retention_case.py` and the diagnostic stages at 2624, 2660 and 2672 to `examples/temporal_evaluation.py`. Give the shared aggregation a labelled R and Python pair. Keep the full Python script available. Read the other dependent listings with their surrounding examples, including the deliberate contrasts in the matrix. Record each listing's actual role, named input, changed result and invariant in the later M2 checkpoint.
- Evidence plan: Verify APIs against the specific Python, pandas, dplyr, lubridate and scikit-learn references below and the pinned containers. Compare dates and eligibility by hand, vary the inputs and independently reconcile totals and class counts. Recheck the existing verification note at line 39 during the source pass.
- Open decisions: Determine which remaining illustrative fragments need explicit dependencies and how to explain their assumptions after testing. Complete the independent review and output checks before a release verdict.

## Source and decision record

The planning references, original locators, proposed modes and gaps below describe the adopted baseline at `71fa5584e300ec96120cf1d12afa6b0ce85a813b`. The current locators, evidence and decisions follow the matrix. The author checkpoint supersedes the earlier open implementation decisions.

The original repository snapshot contains `primer_python_for_r_users/primer_python_for_r_users.md` with SHA-256 `0de293fb221d8af59248f6a656f8de482fe942b0bc56f31f39494bf60906bb87`, its sibling HTML and PDF, `Justfile` and `code-spacing.latex`. All five files match `3b339f0`, `e637a24` and `5f76e88` by Git comparison. The source last changed at `ed83126c`, HTML at `a52e88d` and PDF at `eec5a1e`. There was no tracked brief, audit or example manifest.

The [retrospective code review](../maintenance/docs/primer-code-audit-1082.md) at `e46d40f` records 14 R and 116 Python listings and sampled output pages. Its snapshot predates this baseline. The preliminary probes at `5f76e88` reproduced the time leak, missing groups, ambiguous score assignment and one-class AUC warning. They checked selected fragments and the original Python file. Their R control substituted a base date operation because the original environment lacked lubridate. Those probes left the actual R method, revised source, formal reader review and rendered output unassessed. A subsequent pinned R environment supplies lubridate.

The case crosses several chapters and changes what readers can infer from the results. I therefore adopt the current baseline before drafting and retain the original chapter choices. A primary or alternative gap blocks the content gate. The correction starts with the retention and temporal examples. The modelling, retry, zero-order, key and precision explanations remain required before integration.

## Teaching-case contract

The retention case teaches the reader to construct a customer-month table, identify the earliest legitimate scoring date, and report a partial result. Use eight customer-months and one transaction per key. Dates are UTC calendar dates, amounts are in currency units, segments are known at feature closure and the fixture assumes immediate finalisation at month end. The December 2024 features use January 2025 outcomes. The February 2025 features close on 1 March, when the next month's outcome is still unknown. A delayed or incomplete feed requires an availability check before scoring. The fixture excludes zero-transaction customers. The separate zero-order transformation teaches a denominator convention.

The evaluation case tests a different population with one row per customer and UTC scoring instant. Use a single held-out split with scores keyed to the exact test rows. A frozen score fixture permits boundary values, missing segments and one-class months. It supplies neither a fitted retention model nor evidence of predictive quality.

## Worked-case trace

These are planned stages. The named manifest entries will supply execution evidence after implementation.

| route_id | stage | case input or prior result | decision, operation, or observed result | output handed onwards | stage mode | planned evidence or check |
|---|---|---|---|---|---|---|
| migration | Input | Eight dated transaction rows and eight customer-month records | Key each input independently and reject missing fields | Eligible keys | executable | retention-python and retention-r |
| migration | Transformation | Transaction dates and amounts | Floor dates to the month and group by customer and month | Orders, revenue and average basket | executable | Compare both aggregations and change customer 5's amount |
| migration | Intermediate | Monthly aggregates and dated customer records | Require a bijection and separate known training outcomes from scoring inputs | Four A and one B training rows, scoring IDs 5, 6 and 8 | executable | Reverse the two inputs separately and reject unmatched keys |
| migration | Operation | Scoring rows on 1 March | Fit by segment and select the churn class explicitly | Two A predictions and one labelled B failure | executable | retention-python and a worker failure probe |
| migration | Interpretation | Completed tasks and eligible population | Report the mean for scored customers and disclose coverage | Chart and text with 2 of 3 and B failed | executable | Inspect the artefact and its printed alternative |
| migration | Failure | Single-class B training or all segments failing | Keep failure identities and withhold the all-fail publication | Partial result or stopped run | executable | Verify both paths and absence of an all-fail chart |
| migration | Correction | Change an amount or move a date across month end | Rebuild features and check keys before scoring | Changed A risk or rejected input | executable | Compare customer 6, B and the denominator |
| modelling | Input | UTC cut, dated outcomes and keyed scores | Hold out observations on or after the cut and require exact keys | One evaluation population | executable | temporal-python with a cut-equality row |
| modelling | Transformation | Held-out scores | Include zero, retain missing segment and count occupied bands | Segment rates and counts | executable | Reconcile all six boundary scores |
| modelling | Operation | Same held-out rows | Count both classes by month before calculating area under the ROC curve | Monthly counts, AUC and reason | executable | Compare the two-class ordering by hand |
| modelling | Interpretation | Monthly and segment reports | Distinguish observed rates from ranking and inspect the denominator | Evidence for a diagnostic decision | illustrative | Explain why six rows cannot establish calibration |
| modelling | Failure | Only one observed class or mismatched score keys | Mark AUC undefined or reject misalignment | Explicit reason or rejected input | executable | Probe both one-class directions and an equal-length key mismatch |
| modelling | Correction | Move a score from 0.20 to 0.21 | Recalculate the occupied bands | Changed allocation with fixed population | executable | Check the affected bands and unchanged counts |

The remaining chapter routes use independent comparison cases. In `functional`, a shortened input raises during strict mapping and a zero-order record tests the denominator rule. In `parallel`, tasks hand their identifiers to the retry and failure report. In `visualisation`, the supplied measure controls the geometry and uncertainty display. In `performance`, a profile identifies the step worth changing before remeasurement. In `delivery`, a key-level comparison determines whether to accept the replacement or investigate a discrepancy. The matrix locates these illustrative exercises and states their boundaries.

## Optional branches and unresolved concepts

The source offers distinct entry points for different migration problems. Retain the comparisons where they change the reader's decision.

| route_id | optional branch | reader need | worked evidence added | material displaced or shortened | scope decision and reason |
|---|---|---|---|---|---|
| parallel | Alternative engines | Choose a suitable execution boundary | Compare process, thread and distributed workloads at lines 679–864 | Keep infrastructure setup brief | Retain workload comparisons and leave deployment to the respective manuals |
| modelling | Formula and predictive workflows | Know which design and population each result represents | OLS, logistic and exposure examples at lines 1892–1970 | Avoid adding a separate statistical survey | Retain differences and state their consequences |
| visualisation | Grammar and native libraries | Preserve the intended comparison | Side-by-side chart examples at lines 1439–1524 | Keep package catalogues short | Retain examples where output semantics can differ |

The following planned expansions resolve the known conflicts. Each remains open until the revised evidence is checked.

| route_id | concept_id | unresolved gap | decision and reason | effect on reader outcome |
|---|---|---|---|---|
| migration | dated_inputs | Full February features reach beyond 1 February | Expand the observation and label timeline and key both inputs | The reader can identify which evidence exists on 1 March |
| migration | partial_report | A missing row or failed task can vanish | Expand two-sided matching and visible task accounting | The reader can identify every omitted score |
| functional | zero_orders | The existing check can pass without a zero-order row | Expand the explicit changed-input fixture | The reader can distinguish the convention from a true per-order ratio |
| parallel | retries | Permanent errors and successful tasks need distinct retry states | Expand bounded attempts and task identity through reporting | The reader can tell what was retried and why |
| modelling | design | Different predictors and populations are presented as comparable | Expand the model descriptions and distinguish fitting from held-out assessment | The reader can interpret what a comparison measures |
| modelling | exposure | Prediction exposure is implicit | Expand prediction units and state which exposure is supplied | The reader can distinguish a rate from an expected count |
| modelling | thresholds | A denominator floor can disguise undefined precision | Expand confusion counts and undefined states | The reader can separate missing evidence from measured zero |
| modelling | temporal | Zero scores, missing segments and one-class months can disappear | Expand key matching, band boundaries and class counts | The reader can reconcile the entire held-out population |
| delivery | reconciliation | Missing keys and positional matching can hide disagreement | Expand key-level diagnostics and missing-input policy | The reader can locate the first disputed record |

## Review plan

- Whole-document checks: Read every source section against the adopted promise. Examine every listing and complete script under M2. Check the actual HTML language groups, keyboard and fragment behaviour, no-JavaScript and print access, PDF continuity and chart disclosure.
- Representative samples: Revisit the missing-value pair, process-pool failure, model design, retention chart and time split. Inspect both sides of changed page breaks, including the earlier risk areas on pages 10, 49–50, 68–69 and 73.
- Planned independent reviewers: Assign the whole primer to a reviewer independent of the writers. Ask for direct challenges to the dates, keys, class counts, predictors, failure paths and page layout. Record actual assignments and evidence separately.
- Delegation plan: The implementing agent owns the baseline and initial case corrections with Sol/high requested. Independent substantive review needs strong reasoning and high effort. Record the observed settings and any limits at dispatch.
- Content gate: Reconcile every promised action against its source explanation, worked evidence, interpretation and limitation. An unresolved primary or alternative gap blocks readiness.
- Promise trace: Bind the independent inventory to the revised source and brief. Challenge the key matching with equal-length but nonmatching inputs, the date rule with an observation at the boundary, and the denominator with missing groups.
- Depth calibration: Compare the original missing-ID worked example with the revised retention and diagnostic cases. Check whether a reader can explain the change without guessing at implicit input order.
- Depth gate: Reject a label or API name where a reader needs intermediate evidence to choose an operation or interpret a result.
- Post-draft checkpoint: Record the revised source and brief hashes, current M2 records and route-specific findings after all corrections. The current baseline precedes drafting.
- Case acceptance: Check every stage hand-off against the published listing and complete script. Independently compare the named results, failure states and changed inputs.
- Scope acceptance: Retain the original branches and all specified fixes. Record any later scope decision and its reader consequence before formal handoff.

The specific references for the changed examples are [pandas merge](https://pandas.pydata.org/docs/reference/api/pandas.merge.html), [grouping](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html), [score intervals](https://pandas.pydata.org/docs/reference/api/pandas.cut.html), [dplyr summaries](https://dplyr.tidyverse.org/reference/summarise.html), [lubridate date rounding](https://lubridate.tidyverse.org/reference/round_date.html), [process pools](https://docs.python.org/3/library/concurrent.futures.html), [logistic regression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html) and [ROC AUC](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.roc_auc_score.html). Compare the documented interfaces with the pinned versions before crediting execution.

## Core-concept depth matrix

The source ranges below identify the starting evidence and gaps. Each row sets a reader action and an independent challenge for the later audit.

| route_id | route tier | concept_id | reader action | mechanism or reasoning | significance | teaching device | worked evidence | interpretation | limitations | downstream use | Evidence/source plan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| migration | primary | defaults | Predict the effect of mutation and missing values | Copies, nullable types and index alignment govern the result | A translation can silently alter a source or a denominator | Contrast two selections | Lines 64–159 | Identify which rows and values survive | Defaults depend on type and index | Define explicit inputs | Change a missing ID and inspect both tables |
| migration | primary | grain | Preserve the intended unit of analysis | Grouping, ordering, reshaping and validated joins determine grain | Equal row counts can hide different customers | Paired summaries and join diagnostics | Lines 160–333 | Identify the key for each result | Ties and duplicate keys need rules | Construct monthly features | Vary a key and compare counts and totals |
| migration | primary | dated_inputs | Establish the earliest scoring time | The feature window closes before the next label window begins | An early cut can leak future activity | Keyed retention fixture | Lines 1791–1848 need the date correction | Distinguish training outcomes from future labels | Availability may lag the calendar | Select the scoring population | Change a transaction date and inspect eligibility |
| migration | primary | partial_report | Account for every eligible record | Segment tasks return labelled outcomes and successes determine the mean | A partial mean can mislead readers | Failed B and successful A | Lines 1849–1888 | Report two of three scored and name B | The mean cannot measure observed churn | Decide whether to share a report | Test changed revenue and all-fail withholding |
| functional | alternative | composition | Translate a map or closure while preserving inputs | Strict pairing, captured state and explicit outputs control data flow | Silent recycling or state changes affect results | Mapping and closure examples | Lines 334–474 | Trace one changed item through the result | Stateful calls require explicit ownership | Build small reusable functions | Shorten an input and compare the affected outputs |
| functional | alternative | zero_orders | Test a transformation on an order count of zero | The denominator floor preserves the original count | A convention can appear to be a measured ratio | Input and output fixture | Lines 573–643 need a discriminating check | Explain why revenue 10 produces 10 under the rule | No actual per-order mean exists | Test a pipeline boundary | Assert the result and unchanged input |
| parallel | alternative | execution | Choose a worker and dispatch method | Workload, serialisation and process start rules constrain execution | A faster-looking loop can lose task context | Pool and thread comparison | Lines 647–981 | Explain the cost of crossing a boundary | Workload and platform affect timing | Partition work | Trace a worker exception to its original key |
| parallel | alternative | retries | Distinguish transient failures from permanent defects | Stable identities and bounded attempts carry through final counts | A missing success changes the denominator | Failure classification and reporting | Lines 475–520, 982–1011 and 2283–2339 | Decide whether a retry is justified | Only repeat safe operations | Reconcile batch outcomes | Test success, retry, exhaustion and permanent failure |
| modelling | alternative | design | Compare formula and pipeline predictions | Predictors, preprocessing and evaluation populations define the comparison | A difference may reflect the design | Formula and predictive variants | Lines 1012–1159, 1175–1210, 1892–1942 and 2213–2282 | Separate training error from held-out performance | The small case cannot support five-fold calibration | Select a validation plan | Trace recency and region through the actual predictors |
| modelling | alternative | exposure | Interpret expected events per period | Exposure scales the count at a given rate | Units determine the meaning of predictions | Poisson example | Lines 1160–1174 and 1943–1959 | Distinguish rate from count | Positive exposure and a fixed rate are assumed | Assess a prediction table | Compare one and two active months |
| modelling | alternative | thresholds | Explain classification and calibration decisions | The confusion counts set the denominators | Undefined precision is a distinct state | Threshold and calibration examples | Lines 1273–1408 and 2237–2279 | Interpret a changed threshold | Small samples constrain uncertainty | Select a reporting policy | Test no predicted and no observed positives |
| modelling | alternative | temporal | Reconcile held-out scores and monthly AUC | Time cuts, keyed joins, interval closure and class counts determine eligibility | Dropped rows distort the diagnostic | Boundary and one-class fixtures | Lines 2624–2678 need the corrected population | Distinguish a ranking result from an undefined month | AUC requires both classes | Compare periods | Check the cut, missing segment, endpoints and reversed scores |
| visualisation | alternative | encoding | Preserve the measure and geometry of a comparison | Grouping, scales and uncertainty determine what a chart shows | Similar plots can communicate different populations | Side-by-side chart examples | Lines 1422–1569 and 2340–2367 | Read the plot against its data | Appearance cannot establish equivalence | Communicate the result | Compare the underlying series and visible labels |
| performance | alternative | profiling | Choose a bottleneck to address | Profiling separates time, allocation and data movement | An optimisation can change behaviour | Profile and alternative implementations | Lines 1570–1709 | Compare the same task before and after the change | Timings depend on the environment | Decide whether to escalate | Check invariants and repeat measurements |
| delivery | alternative | reconciliation | Decide whether a replacement is safe to use | Matching keys and tolerances expose differences beyond totals | A swapped value can survive a grand-total check | Reconciliation and incident cases | Lines 1710–1790, 2141–2212, 2480–2552 and 2734–2831 | Locate the failing record and decide whether to stop | A tolerance must fit the measure | Record the release decision | Swap values while preserving totals |
| delivery | alternative | operations | Explain how a team can reproduce and recover a run | Explicit inputs, logging and rollback preserve evidence | A notebook result can hide its dependencies | Delivery playbooks and scenarios | Lines 1971–2140, 2368–2479 and 2682–3138 | Identify what a colleague can rerun | A local run does not establish operational readiness | Plan a controlled replacement | Trace an incident to recorded inputs and ownership |
| reference | reference-only | manuals | Find a package's current contract | The relevant manual identifies version-specific behaviour | Defaults can change | Reading list | Lines 3139 onwards | Locate the appropriate API | A reference is not a worked example | Check a migration decision | Verify the linked primary documentation |

## Current implementation evidence

The corrected source, HTML, PDF, manifest, three scripts and discovery set share the initial commit `a28c127`. The author corrected the retention chart label at `9c2be9f`. The current revision addresses the first review findings and rebuilds the outputs. The three scripts and manifest retain the tested bytes. The current source and script binding is `ba5a3793876eb91a12f9dd5fe7d978c76935ad2f`. The source has SHA-256 `21f601baf3f777d117a6f44a9f9d5590d0eb73a1bb26f502c57feb44a61f4dcb`. The HTML has SHA-256 `d0d66b51277a73b72bba145c0da9251e309806bb64f149d9f105d25ba3d553d2` and the PDF has SHA-256 `922d0c91a702c55d4e3f163686f1d1f0a529c0f102c2c6db3936d47cabff94ed`.

The author retained the existing routes, concepts and teaching contrasts. The examples below address the issue's changed inputs. Other dependent listings remain illustrative because they need domain objects, services or packages beyond the fixture. The review must still evaluate the complete primer independently. No formal content or release verdict follows from this checkpoint.

### Execution

- `just examples python_for_r_users` passed `retention-python`, `retention-r` and `temporal-python` in the pinned Python chain and R graph containers. The R and Python feature functions match the script stages. The complete Python retention listing and the two temporal listings match their teaching bodies. The checks that follow them remain in the scripts.
- The retention fixture produced two of three scored customers, mean risk 0.5 and failure `2025-03-01/B`. Changing customer 5's revenue from 15 to 30 raised its score from 0.003495 to 0.944091 and the mean to 0.970298. Customer 6 stayed fixed. Both input reorderings and changed scoring labels left the eligible data unchanged. The 28 February move preserved the feature month. The 1 March move failed the Python key match. The R baseline moved that record to March. Null or duplicate keys, unmatched input, missing segment or amount and absent training labels were rejected. The all-fail run wrote no new chart.
- The temporal fixture retained the cut-equality row, all six scores, the missing segment and both one-class directions. January had two positives and one negative, yielding AUC 1. A tied pair gave 0.75. February had three positives and no negatives, yielding undefined AUC. The 0.20 to 0.21 move changed the bands without changing the total. Equal-length mismatched keys, duplicate keys, missing scores and invalid ranges failed.
- Separate network-free probes exercised the actual zero-order assertion and rejected a deliberately wrong all-zero result. The bounded retry checks distinguished a success on attempt two, a permanent error on attempt one and exhaustion after three attempts. The worker retained the failed segment. A threshold of 0.4 gave undefined precision and zero recall. A sample with no actual positives gave undefined recall. The keyed comparison identified the first mismatched record.
- On a separate 36-row R fit and six held-out rows, changing the first training response raised training MAE from 2.539804 to 21.796345 and test MAE from 1.645654 to 29.111906 with fixed design. The scikit-learn checks used 100 training and 20 distinct held-out rows. Changing recency and region preserved raw and sigmoid-calibrated predictions from the narrower pipeline. Patsy confirmed the two formula designs. A fixed rate of 0.25 per active month gave expected counts 0.25, 0.5 and 1 for one, two and four months. These controls do not establish execution of the illustrative statsmodels calls.
- `python3 -I -m unittest discover -s maintenance/build/examples -p test_run.py` passed all nine tests, including the amended discovery set. The author checked the relevant API documentation for the changed examples, including [calibration](https://scikit-learn.org/stable/modules/generated/sklearn.calibration.CalibratedClassifierCV.html), [classification reports](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.classification_report.html) and [prediction exposure](https://www.statsmodels.org/stable/generated/statsmodels.genmod.generalized_linear_model.GLM.predict.html).

### Corrections after the first review

The author distinguished the two intermediate revenue values from the capped result and ran the profile and sentinel calls with the same ordered stages. On the two-row input the transformation gave 10 and 5, followed by 9.95 and 5.05. The sentinel check used in-memory tables in place of Parquet reads. The memory checkpoint labelled its result in MiB.

In the Python chain container the exposure guard rejected missing values in both training and prediction rows for nullable integer, nullable floating and ordinary floating columns. Zero, negative and representable infinite durations also failed. A fixed-rate test double confirmed that the two calls received their respective durations. The example explains why a missing Boolean can escape a reduction. The interpretation of the log-odds slope distinguishes a fitted value from its change. The author checked the odds multipliers for −0.20, −0.07 and +0.13 as approximately 0.819, 0.932 and 1.139.

The binomial pair now names the common design assumptions. The visual comparisons specify categorical encodings. A plotting test double received the same sorted keys for the line and ribbon and the helper rejected duplicate or missing keys. The retention prose distinguishes a failed run from a fresh chart. The verification note limits the primary-source claim to the examples checked in this revision.

### Regularisation correction after the second review

The author checked the [scikit-learn 1.10 API](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html) and the [glmnet conventions](https://glmnet.stanford.edu/articles/glmnet.html). The scikit-learn example uses `l1_ratio=1.0` and tunes `model__alpha`. The prose distinguishes the strength of the penalty from the mix and states the shuffled-fold assumptions.

The published grid ran without warnings on 80 synthetic rows in the pinned Python chain container with scikit-learn 1.10.0. All 20 candidates returned finite scores across five folds. The selected `alpha` was about 2.976 with mean validation AUC 0.5. The final scaler saw all 80 training rows. With the same rows and preprocessing, the sum of absolute coefficients fell from about 0.07776 at `alpha=0.001` to zero at `alpha=1000`. These checks exercise the search and shrinkage on this fixture.

### Presentation and reader judgement

The author ran `just python-r-all`, `just render-qa primer_python_for_r_users` and the offline HTML link check. The HTML passed structural checks. Chromium exercised all 14 R and Python groups by keyboard, mouse and fragment. The author checked the exact paired block IDs, including `cb49` and `cb50` for the binomial fits. All 130 code blocks and the language labels for each pair were visible in print and without JavaScript. The browser check covers those behaviours only. The PDF has 97 pages and reports `Tagged: no`.

The author inspected the opening, code, table and fallback candidates on pages 1, 16, 33 and 48. Page 48 contains telemetry and delivery prose. The primer has no static figure or displayed equation there. The earlier inspection covered pages 1–10, 16, 18–37 and 41–97. The author inspected all three pages with changed text in this revision, pages 38–40. The grid fits on page 39 and its explanation continues on page 40. The four raster candidates matched the earlier images byte for byte. The retention script continues across pages 53–56, the OLS pair across 56–57 and the temporal functions across 80–81. The replay continues across pages 82–83. The code and surrounding explanations remain continuous. The paired feature functions fit together on page 52. The time windows and named task IDs make the reporting denominator traceable. The author inspection covers selected pages and examples. A complete visual inspection, screen-reader test, exhaustive API execution and independent review remain outside this evidence.

## Post-draft teaching-depth checkpoint

- Draft source revision: ba5a3793876eb91a12f9dd5fe7d978c76935ad2f
- Brief revision reviewed: python-r-current-baseline-2026-12-31-v1

The following findings use the current source. Each route keeps the adopted scope.

| route_id | brief trace or teaching device | draft locators and transition findings | decision and rationale | scope reduction and effect on reader promise |
|---|---|---|---|---|
| migration | Keyed retention case | Lines 64–333 distinguish defaults and grouping. Lines 1860–2102 carry the monthly keys through scoring to a partial result. The reader can move an observation across the cut and identify why the report stops. | Retain the complete case and visible denominator. | None |
| functional | Mapping and explicit denominator | Lines 334–474 contrast strict pairing with stateful functions. Lines 579–655 preserve the zero-order input and distinguish its convention from an observed mean. | Retain the explicit two-row check and input invariant. | None |
| parallel | Task identity and retries | Lines 475–526, 692–831, 1010–1041 and 2548–2609 show how a task ID survives errors and a bounded retry. The report counts final tasks separately from attempts. | Retain the parent mapping and retry policy. | None |
| modelling | Formula, calibration and evaluation | Lines 1053–1471, 2103–2205, 2463–2547 and 2895–3062 distinguish fit error, held-out rows, prediction exposure and undefined outcomes. The frozen replay tests diagnostic arithmetic independently of fit quality. | Retain separate models and the keyed replay. | None |
| visualisation | Paired chart encodings | Lines 1472–1636 and 2610–2641 connect the selected measures to plotted data, uncertainty and style. The chart in lines 1860–2102 reports the failed task alongside the eligible count. | Retain the paired comparisons and textual report. | None |
| performance | Profile and remeasure | Lines 1637–1778 distinguish timing, memory and vectorised transformations. The reader can identify which change requires a new measurement and which output should remain invariant. | Retain the profiling sequence and its illustrative workload. | None |
| delivery | Reconciliation and incident response | Lines 1779–1859, 2376–2462, 2693–2858 and 3119–3212 use the schema and keyed comparison before release. A disputed value or missing key identifies an affected record. | Retain the distinct delivery and reconciliation decisions. | None |

## First-draft reader checkpoint

- Checkpoint schema: 2
- Subcheck coverage: checked | Compared the current source and all 17 concept rows with the adopted scope and issue.
- Subcheck reader-depth: checked | Traced the changed dates, keyed joins, prediction populations and missing classes through their reader decisions.
- Subcheck data: checked | Inspected the two eight-row inputs, the independent six-score replay and the illustrative modelling populations.
- Subcheck calculations: checked | Reconciled the monthly class counts, AUC tie, exposure identity, forecast coverage and changed risk.
- Subcheck code: checked | Read the listings in order and the three complete scripts, including setup and verification. The M2 observations below record author judgement.
- Subcheck standalone: checked | Matched five teaching regions to the three scripts and ran the pinned manifest.
- Subcheck language-presentation: checked | Inspected the paired HTML groups and selected PDF page transitions. All code blocks were available without JavaScript and in print.
- Subcheck figure-coverage: checked | The report chart discloses the scored population and failed task. Tables and printed outputs carry the exact counts.
- Subcheck figure-presentation: checked | The generated PNG shows the sole feature month 2025-02 and mean 0.5. The chart and printed text both disclose 2 of 3 eligible rows and the failed task.
- Subcheck issue-progress: checked | The author addressed the correction scope. Independent review, catalogue integration and release checks remain.
- Subcheck acceptance-criteria: checked | Matched the changed inputs to the issue and distinguished executed probes from illustrative model calls.
- Source revision: ba5a3793876eb91a12f9dd5fe7d978c76935ad2f
- Source path: primer_python_for_r_users/primer_python_for_r_users.md
- Source SHA-256: 21f601baf3f777d117a6f44a9f9d5590d0eb73a1bb26f502c57feb44a61f4dcb
- Brief SHA-256: 22a478a516e85c2d75266b3ca0f13161d7ebf8796bd838a7b898cd19f5542d13
- Script revision: ba5a3793876eb91a12f9dd5fe7d978c76935ad2f

The following observations cover each of the 129 language listings and the three complete scripts. Only the registered scripts are executable examples. The remaining records describe reader traces of illustrative material. The separate `text` directory layout at line 3077 is a schematic.

- M2 python | L74 | - | retain | The copy and assignment occupy adjacent lines. | Removing the largest `active` value changes the normalisation. The original frame stays intact.
- M2 python | L91 | - | retain | The dtype mapping and mask are separate. | `missing`. A null segment sets the mask without changing the customer ID.
- M2 python | L108 | - | retain | The grouped keys and named aggregates stay together. | `summary`. Repeating an ID increases revenue while distinct customers stay fixed.
- M2 python | L121 | - | retain | The selection precedes the assignment. | `mask`. A nonpositive score drops out of centring and scaling. The eligible scores need nonzero variation.
- M2 python | L135 | - | retain | The join contract is visible beside the key. | `enriched`. Duplicating a customer on the right fails before the rows can multiply.
- M2 python | L150 | - | retain | The path is named once before both file calls. | `raw`. Changing the base directory moves both files and preserves the date field.
- M2 r | L170 | - | retain | The pipe normalises missing keys before grouping. | `summary_tbl`. Replacing the sole known ID in group a with a missing one leaves a single distinct missing ID and revenue 10.
- M2 python | L184 | - | retain | The lambda sits beside the other aggregates. | `summary_tbl`. The missing-ID indicator counts one category even when two null representations coexist.
- M2 r | L206 | - | retain | The ordered conditions show priority. | `scored`. Lowering 0.80 to 0.79 changes critical to high while the missing fallback stays low.
- M2 python | L220 | - | retain | The masks precede the choices and assignment. | `conditions`. The changed score crosses just the first boundary and preserves lower classifications.
- M2 r | L239 | - | retain | The pipe sorts within groups and explicitly ungroups. | `features`. Changing the middle amount from 2 to 5 makes the third lag 5 while the first two rolling windows stay incomplete.
- M2 python | L253 | - | retain | The stable sort precedes the named groups. | `features`. Changing the middle amount to 5 gives the third rolling mean 3 for amounts 1, 5 and 3.
- M2 r | L270 | - | retain | The pivot and reverse operation use separate names. | A metric without the KPI prefix stays `wide` and disappears from the long selection.
- M2 python | L280 | - | retain | The melt names the retained ID and selected metrics. | `wide`. Renaming a KPI outside the prefix removes it from the long table without losing the ID.
- M2 python | L299 | - | retain | The indicator follows a validated join. | `coverage`. A missing right-hand key creates a left-only row without changing left length.
- M2 python | L319 | - | retain | The named helper groups the three statistics. | `summarize_frame`. Adding a value to one nested table changes its size and mean while the other tables remain fixed.
- M2 python | L350 | - | retain | The input precedes the comprehension. | `squared`. Replacing 4 with 5 changes the final square to 25 and leaves earlier results fixed.
- M2 python | L357 | - | retain | The two inputs are adjacent. | `strict`. Shortening the second ends pairing with an error after the valid prefix.
- M2 python | L367 | - | retain | The record fields stay together. | Changing the first x affects only the first `prod`uct.
- M2 python | L377 | - | retain | The final reduction and cumulative path are distinct. | `running_total`. Changing the last value to 5 gives a final total of 11 while earlier prefixes stay fixed.
- M2 python | L390 | - | retain | The exception branch keeps the original arguments. | `safely_with_context`. A raised exception produces a labelled failure instead of the usual payload.
- M2 python | L420 | - | retain | The inner function and configured call are separate. | `winsorize_2pct`. Changing the quantiles changes the bounds and preserves the number of observations.
- M2 python | L434 | - | retain | The state and copied snapshot are adjacent. | `tracker`. A second success produces two calls and zero errors without altering an earlier snapshot.
- M2 python | L460 | - | retain | The column selection sits outside the function body. | `standardize_num`. Omitting x3 keeps that column unchanged in the copy.
- M2 python | L481 | - | retain | The two clock readings enclose the call. | `timed`. A slower success changes elapsed time while preserving the returned result.
- M2 python | L499 | - | revised | The attempt bound is checked before constructing the wrapper. | `retry`. A timeout then success keeps the ID and waits once. A permanent failure propagates immediately.
- M2 python | L531 | - | retain | The three generator definitions show the order of filtering and projection. | `stream`. An inactive record disappears while active records keep their IDs.
- M2 python | L559 | - | retain | The commit, rollback and close branches are explicit. | `db_session`. A body exception triggers rollback and still closes the connection.
- M2 python | L585 | - | revised | The named stages separate filtering, division and clipping. | `add_revenue_per_order` gives 10 and 5 before `cap_extremes` yields 9.95 and 5.05. The order counts stay zero and two.
- M2 python | L621 | - | retain | Two configured calls follow the common function. | `winsorize_strict`. Widening the excluded tails changes clipping while preserving length.
- M2 python | L641 | - | revised | The two input records precede the assertions. | `sample`. An all-zero implementation fails on the expected values 10 and 5. The original frame remains intact.
- M2 python | L694 | - | retain | The worker and guarded dispatch are separated. | `heavy_transform`. Changing one product changes its calculated score and keeps other partitions untouched.
- M2 python | L723 | - | retain | The worker and thread pool have separate roles. | `payloads`. Adding a URL adds a payload in input order if all requests succeed.
- M2 python | L743 | - | revised | The parent records each future beside its segment ID. | `pending`. A failed B worker retains its identity when A completes first.
- M2 python | L813 | - | revised | The worker returns the segment beside its coefficients. | `coefs`. Reordering the inputs cannot change which segment owns a vector.
- M2 python | L834 | - | retain | The named grouping precedes materialisation. | `summary`. Adding one order affects its segment total and leaves other groups fixed.
- M2 python | L854 | - | retain | The remote function and result collection are separate. | `score_partition`. A changed partition alters its scores while other partition records remain fixed.
- M2 python | L877 | - | retain | The client lifetime encloses request collection. | `fetch_all`. Adding a URL adds one awaited operation without changing the other request arguments.
- M2 python | L904 | - | retain | The timeout branch is labelled as a policy placeholder. | `future`. A slow call can outlive the wait even when no result is returned.
- M2 python | L920 | - | retain | The small arithmetic helper exposes the ID input. | `task_seed`. Incrementing the task index changes the seed by one while the base stays fixed.
- M2 python | L951 | - | retain | The path validation precedes reading and the exclusive-write comment explains refusal. | `score_partition_file`. A repeated destination raises without overwriting the input.
- M2 python | L995 | - | retain | The I/O and compute pools are separated by a materialisation step. | `payloads`. Adding a fetched item changes the input to chunking while keeping the execution roles distinct.
- M2 python | L1014 | - | revised | The retry branch separates remaining attempts from final reporting. | `run_task_with_policy`. A transient failure then success gives two attempts, the original task ID and a false retry flag.
- M2 r | L1100 | - | retain | The formula and summary sit together. | A changed outcome can change the coefficients in `fit` while the design columns stay fixed.
- M2 python | L1107 | - | retain | The import precedes the model and summary. | `fit`. Changing the outcome preserves the categorical design if complete rows are fixed.
- M2 python | L1122 | - | retain | The joined columns name estimates and uncertainty. | `coef_tbl`. A changed interval endpoint updates its coefficient row without changing the term identity.
- M2 r | L1145 | - | retain | The formula exposes the orthogonal basis. | `poly`. Changing the basis can alter coefficients while leaving the full-rank fitted space fixed.
- M2 python | L1151 | - | retain | The raw square is explicit in the formula. | `fit2`. Its coefficient is basis-dependent while predictions can agree with the R fit.
- M2 r | L1171 | - | revised | The R label and factor assumption identify the first fit. | `fit_glm`. A different reference segment can change coefficients without changing the modelled response.
- M2 python | L1178 | - | revised | The Python label identifies the second fit on the same design. | `fit_glm`. A changed response affects the fit while orders, revenue and segment remain the predictors.
- M2 python | L1193 | - | retain | The count family is separated from the formula. | `fit_pois`. Changing vehicle power changes its contribution while the response stays claims.
- M2 python | L1207 | - | retain | Exposure sits alongside the Poisson family. | `fit_rate`. Doubling policy years doubles the expected count at a fixed rate.
- M2 python | L1222 | - | retain | The direct expression exposes the new input and summary. | More `pred`iction rows add outputs without refitting the model.
- M2 python | L1228 | - | revised | The column lists precede preprocessing, fitting and class selection. | `clf`. Changing recency alone leaves predictions fixed because it is absent from the predictors.
- M2 r | L1260 | - | retain | The comment names the R implementation. | `fit_mixed`. Changing group membership affects the random intercept allocation while fixed predictors remain the same.
- M2 python | L1267 | - | retain | The grouping column is separate from the formula. | `fit_mixed`. Changing its membership affects the grouping model while the fixed terms remain visible.
- M2 python | L1278 | - | retain | Fitted values and residuals precede plotting. | A changed `resid`ual moves a point while the zero guide remains fixed.
- M2 python | L1289 | - | retain | The short call names the covariance choice. | `fit_robust`. A changed estimator can affect standard errors without changing the original fitted values.
- M2 python | L1297 | - | retain | The formula constructs the design before fitting. | `dmatrices`. Changing a category changes indicator columns while the response stays separate.
- M2 python | L1323 | - | retain | The folds and prediction call precede the metric. | `proba_oof` uses column 1 for numeric churn labels 0 and 1. Changing the split can change out-of-fold scores while the final test rows remain outside the calculation.
- M2 python | L1357 | - | revised | The mapping choice and positive class are explicit. | `calibrated`. Changing a score can cross a fitted step while the held-out population stays fixed.
- M2 python | L1369 | - | retain | The separate `threshold` names the policy. | Raising it can remove predicted positives without changing the scores.
- M2 python | L1380 | - | revised | The fold-local preprocessing and L1 search stages are separate. | `reg` tunes `model__alpha`. Increasing the strength from 0.001 to 1000 removed all nonzero coefficients on the fixture while the training rows stayed fixed.
- M2 python | L1412 | - | retain | The covariance and grouping arguments are adjacent. | `fit_cluster`. Changing cluster membership affects uncertainty while the fitted design stays fixed.
- M2 python | L1425 | - | revised | The report precedes the grouped summaries. | `segment_report`. A missing segment remains counted and an undefined class metric is visible.
- M2 python | L1449 | - | retain | The constructor states the number of forward splits. | `tscv`. Changing the count alters validation windows while preserving temporal order.
- M2 r | L1495 | - | retain | The grouping and geometry are adjacent. | `geom_point`. Changing a cylinder category changes the colour assignment without moving the point.
- M2 python | L1502 | - | revised | The category conversion precedes the plot. | `cars` treats cylinder counts as categories. A palette change leaves the two plotted measurements fixed.
- M2 r | L1511 | - | retain | The pipe filters before aggregation and plotting. | `line_data`. A repeated date changes its group mean while other groups stay fixed.
- M2 python | L1523 | - | retain | The aggregation precedes the facet call. | `line_data`. A repeated date contributes once to the grouped line and no automatic interval appears.
- M2 r | L1541 | - | retain | The two geometries show distribution and individual values. | `geom_jitter`. Varying jitter moves the marks without changing the box statistics.
- M2 python | L1549 | - | retain | The second layer reuses the named axis. | `stripplot`. Changing jitter preserves the underlying group values.
- M2 r | L1558 | - | retain | The pipe counts observed keys before plotting. | `geom_tile`. A repeated pair increases the cell count while an absent pair stays blank.
- M2 python | L1568 | - | retain | The counting and reshape stages are distinct. | `pivot`. A repeated key raises its count without filling unobserved combinations.
- M2 python | L1581 | - | retain | The encoding names the tooltip fields. | `chart`. Adding an identifier changes the hover information while coordinates remain fixed.
- M2 python | L1596 | - | retain | The style settings are grouped by purpose. | `apply_house_style`. Changing figure size alters the canvas while leaving the plotted data unchanged.
- M2 python | L1617 | - | retain | The setup precedes the assertions. | `test_house_style_has_expected_defaults`. Enabling a top spine violates the expected style without modifying the data.
- M2 python | L1627 | - | retain | Required fields precede the bounds checks. | `validate_monthly_churn_contract`. Moving the rate outside its interval fails while the input keys stay fixed.
- M2 python | L1658 | - | revised | The profiled execution precedes the cumulative-time summary. | `cProfile` runs the explicit `steps`. A changed workload affects the measured profile while the stage order stays fixed.
- M2 python | L1676 | - | retain | The vector operation exposes the denominator rule. | `aov`. Changing orders from two to zero doubles the reported value for revenue 10 under the floor convention.
- M2 python | L1688 | - | retain | The direct inspection requests deep accounting. | `memory_usage`. Adding text can raise memory usage while the row count stays fixed.
- M2 python | L1696 | - | revised | The checkpoint labels the stage and unit. | `memory_checkpoint`. Adding a column changes the reported footprint. The divisor converts bytes to MiB.
- M2 python | L1707 | - | retain | The loop places processing immediately after each read. | `chunksize`. A smaller chunk increases the number of calls without changing the records read.
- M2 python | L1716 | - | retain | The local accumulator exposes prefix state. | `running_mean`. Changing the final value changes the final mean and leaves earlier means unchanged.
- M2 python | L1735 | - | retain | The group and named aggregates stay adjacent in `agg`. | A new order changes its segment total while the other groups stay fixed.
- M2 python | L1765 | - | retain | The named fields precede serialisation. | `run_summary`. A new run ID changes the output name without altering the input measurements.
- M2 python | L1812 | - | retain | The preliminary checks follow the two inputs. | `baseline`. A swap can preserve shape and columns despite a change at the customer level.
- M2 python | L1823 | - | retain | The arguments expose grain and tolerance. | `assert_feature_close`. Swapping two revenues changes the key-level result without affecting the total.
- M2 r | L1879 | examples/retention_features.R | revised | The R pipe names the dated stage before grouped summaries. | `aggregate_transactions`. Moving the 28 February transaction to 1 March changes its month and preserves the amount. The separate verification checks totals, changes to customer 5 and the date boundary in the complete dplyr script.
- M2 python | L1904,L1925 | examples/retention_case.py | revised | The named monthly keys precede the duplicate check. Inputs, fit, dispatch and reporting have distinct blocks. | `aggregate_transactions`. Moving customer 5 across the cut breaks the join while customer 6 stays fixed. `SCORE_DATE`. Doubling customer 5's revenue changes its risk and leaves the 2 of 3 denominator and failed task B fixed. The verification section separately reverses the inputs, tests unmatched keys and exercises the all-fail branch.
- M2 r | L2109 | - | revised | The fit and two prediction calls are distinct. | `train_mae`. Raising one training response changes both errors while the design stays fixed.
- M2 python | L2121 | - | revised | The named formula and errors expose the two populations. | `test_mae`. Changing a held-out outcome changes test MAE without changing the fitted coefficients.
- M2 python | L2141 | - | revised | The fitted formula names recency before scoring. | `formula_risk`. A changed recency can alter this prediction while the narrower pipeline input remains fixed.
- M2 python | L2155 | - | revised | The raw and calibrated predictions use the same test table. | `p_cal`. Changing region alone leaves both predictions fixed because the pipeline excludes it.
- M2 python | L2179 | - | revised | The shared exposure check precedes fitting and prediction. | `checked_exposure` rejects missing or invalid durations on either side. With the same predictors, doubling valid active months doubles `expected_events` and preserves the rate.
- M2 python | L2232 | - | retain | The call specifies both keys and a tolerance. | `assert_feature_close`. A changed customer value can fail despite unchanged column names.
- M2 python | L2394 | - | revised | The input, aggregation and dimension stages are separate. | `normalize_types`. Moving a transaction past midnight UTC changes the monthly key while preserving the customer.
- M2 python | L2455 | - | retain | The named stage precedes the dtype output. | `schema_report`. A type change appears in the report while the row count remains fixed.
- M2 python | L2487 | - | retain | The formula exposes both recency and region. | `fit_formula`. Adding region changes the design without changing the response.
- M2 python | L2497 | - | retain | The pipeline names its two stages. | Changing recency alone does not affect the features selected by `pre`.
- M2 python | L2506 | - | revised | Input validation precedes counts and ratios. | `evaluate_threshold`. Raising the threshold to 0.4 leaves two missed positives and undefined precision.
- M2 python | L2532 | - | retain | The independent assertions expose three assumptions. | `recency_days`. A negative recency fails without changing the segment check.
- M2 python | L2540 | - | revised | The separate intercept calculation preserves the distinction between odds and ratios. | `baseline_odds`. A zero slope gives a ratio of one.
- M2 python | L2571 | - | revised | The explicit fields keep attempts separate from task identity. | `task_result`. A successful retry changes the attempt count while preserving its ID.
- M2 python | L2585 | - | revised | Key checks precede aggregation. | `tasks`. Changing one success to a transient failure moves one count while the total stays two.
- M2 python | L2627 | - | revised | The key check and sort precede the line and interval layers. | `line_with_band`. Reversing the input order leaves the plotted sequence fixed. A duplicate x value fails before plotting.
- M2 python | L2707 | - | revised | The module separates loading, grouping and presentation. | `build_monthly_features`. A boundary date changes the grouped month while the amount stays fixed.
- M2 python | L2745 | - | revised | The placeholder is labelled and logging surrounds the transformation. | `trace`. Enabling tracing adds messages while preserving the result once the aggregation is supplied.
- M2 python | L2774 | - | revised | The docstring names the preselected event and units. | `feature_recency_days`. Advancing a scoring instant by a day advances elapsed days while the event stays fixed.
- M2 python | L2792 | - | revised | Key validation precedes the outer join and value checks. | `matched`. Swapping two amounts reveals the first disputed key despite unchanged totals.
- M2 python | L2903 | - | retain | The diagnostic object precedes its extracted measures. | Changing a high-leverage observation can change its `influence` while the row identity remains fixed.
- M2 python | L2917,L3028 | examples/temporal_evaluation.py | revised | The split, key match, grouping and AUC are separate functions. The frozen records precede the evaluation and printed reports. | `align_scores`. Replacing a score key with a different one fails even when both tables have six rows. `months`. Raising 0.20 to 0.21 changes the occupied bands while both reports still count six. The separate checks reject malformed populations, test a tie and distinguish no negatives from no positives.
- M2 python | L3003 | - | retain | The calculated difference precedes ranking. | `cmp`. A larger discrepancy can change the top rows while all unrelated scores remain fixed.
- M2 python | L3091 | - | retain | The aggregation names the partition and row count. | `partition_id`. Moving a task changes two partition sizes without changing the total.
- M2 python | L3127 | - | retain | The baseline and `candidate` precede the shape checks. | Exchanging two values can preserve shape while changing individual results.
- M2 python | L3137 | - | retain | The loop repeats the key comparison for each measure. | `metrics`. A high-risk share shift of 0.000002 exceeds the stated tolerance while the other measures can remain fixed.
- M2 python | L3154 | - | retain | The figure and labelled axis surround the chart call. | A changed rate moves the corresponding line while the month `ax`is stays fixed.
- M2 python | L3178 | - | retain | The keyed check comes before the discrepancy report. | `recon`. A change of 0.006 exceeds tolerance and stops the report before ranking.
- M2 python | L3195 | - | retain | The short expression exposes the rounding stage. | `tax_amount`. A changed tax rate changes the rounded amount while net revenue stays fixed.
- M2 python | L3201 | - | retain | The validated join states the expected grain. | `dim_accounts`. A duplicate dimension key fails before the transaction count can increase.
- M2 python | L3223 | - | retain | Success and failure return different fields. | `fetch_payload`. A failed request carries an error while the caller retains the URL.
- M2 python | L3237 | - | retain | The key check precedes extraction. | `require_field`. Removing a field raises with context and leaves other inputs untouched.
- M2 python | L3268 | - | retain | The sort precedes the selection. | `examples`. A changed risk can alter membership in the top twenty without changing the wider population.
- M2 python | L3294 | - | revised | The frozen input and expected output surround the pipeline call. | `sentinel_out` uses the ordered `steps`. A changed value fails equality even when the shape agrees.
- M2 python | L3353 | - | retain | Explicit column names precede aggregation. | `summarize_by`. A different grouping changes the rows while the input values remain fixed.
- M2 python | L3369 | - | retain | The named types precede the conversion. | `schema`. An incompatible ID can fail conversion before any downstream calculation.
- M2 python | L3426 | - | retain | The returned dictionary names each diagnostic. | `quick_quality_report`. Adding a duplicate can raise its rate while the number of columns stays fixed.

The checkpoint decisions cover the following areas.

| Category | Status | Evidence or rationale |
|---|---|---|
| coverage-depth | checked | Checked the reader actions and limits against the current source and route trace. |
| practical-data | checked | Tested record keys, monthly boundaries, outcomes and changed scores. |
| languages | checked | Inspected R and Python listings, script correspondence and rendered language groups. |
| figures | checked | Checked the reporting chart and the textual denominator. |
| issues | checked | Reconciled #1088 with the author evidence and identified the independent checks still required. |
