# Inventory replenishment: trial brief

Issue #1037; experimental, not for publication. Reader: technically literate, no operations research assumed. Prerequisites: arithmetic, basic probability, and reading tables. Outcome: turn demand records and lead-time assumptions into a provisional single-item stock policy, then question its service and cost consequences. Excludes multi-echelon, perishability, capacity constraints, and supplier contracts. These boundaries prevent a single-item illustration masquerading as a deployment recipe.

## Route and coverage decisions

| route_id | tier | reader need |
|---|---|---|
| R1 | primary | Select and evaluate a reorder point and order quantity from synthetic demand. |

| concept_id | route_id | reader action and mechanism | significance and teaching device | evidence, interpretation, limits, downstream use and source plan |
|---|---|---|---|---|
| C1 | R1 | Distinguish demand from sales, lead time and inventory position | Inputs define the decision; synthetic records | Explain censoring and timing; use inputs for policy; standard inventory texts and case scripts. |
| C2 | R1 | Estimate lead-time demand and choose reorder point with a buffer | Uncertainty and service risk; numerical example | Interpret cycle service and independence limits; test by simulation; standard inventory texts. |
| C3 | R1 | Compare order quantities and costs | Ordering frequency trades off holding; formula and counterexample | Explain cost assumptions and constraints; use in simulation; standard inventory texts. |
| C4 | R1 | Simulate stock flows and compare policies | Event timing changes outcomes; runnable Python and R | Interpret held-out service and cost with sampling limits; sensitivity and monitoring; scripts. |

## Outline and case trace

Start with the operational decision and records, then explain inventory position and policy mechanics. Derive a provisional policy before introducing simulation, so the reader knows what is being tested. End with limits and implementation checks. The case follows daily demand into summary statistics, then policy parameters, then daily inventory movements, service and cost, a comparison and a sensitivity discussion. The same fixture and assumptions must feed both language implementations. A demand spike and changing supplier lead time illustrate how the estimated policy can fail.

## Evidence plan

Use standalone pandas Python and tidyverse R scripts and decision-useful plots. Pair equivalent language snippets in HTML tabs; retain both in PDF. Run both scripts and compare outputs where runtimes are available; record actual checks and exceptions. Check generated HTML and PDF, figures, source claims, code readability, and the reader checkpoint. A separate independent reviewer assesses depth and completeness. Planning is authorised for this bounded trial; native skill activation cannot be observed, though the skill was read explicitly.
