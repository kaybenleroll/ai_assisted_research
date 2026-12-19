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

## Historical first-draft reader checkpoint

- Source revision: 53b15bb
- Source path: primer_inventory_replenishment/primer_inventory_replenishment.md
- Source SHA-256: 04dc0ac061e378a6a78181c759fd248f665d3f38b3cd8884cf1f7df909944d4c
- Brief SHA-256: 6fe8c2356a302e3a6d3b329291b1e20c535aa64f81c220b021dfe2b3a10e9401
- Checkpoint schema: 2
- Subcheck coverage: not-checked | Trial evidence and outstanding independent checks recorded below.
- Subcheck reader-depth: not-checked | Trial evidence and outstanding independent checks recorded below.
- Subcheck data: checked | Trial evidence and outstanding independent checks recorded below.
- Subcheck calculations: checked | Trial evidence and outstanding independent checks recorded below.
- Subcheck code: checked | Trial evidence and outstanding independent checks recorded below.
- Subcheck standalone: checked | Trial evidence and outstanding independent checks recorded below.
- Subcheck language-presentation: not-checked | Trial evidence and outstanding independent checks recorded below.
- Subcheck figure-coverage: checked | Trial evidence and outstanding independent checks recorded below.
- Subcheck figure-presentation: not-checked | Trial evidence and outstanding independent checks recorded below.
- Subcheck issue-progress: checked | Trial evidence and outstanding independent checks recorded below.
- Subcheck acceptance-criteria: gap | Trial evidence and outstanding independent checks recorded below.

| Category | Status | Evidence or rationale |
|---|---|---|
| coverage-depth | not-checked | Independent full content review remains outstanding. |
| practical-data | checked | Both scripts ran on the same synthetic fixture; results matched. |
| languages | not-checked | HTML tab interaction and visual layout not yet inspected. |
| figures | not-checked | Plots generated; render presentation not yet visually inspected. |
| issues | gap | Issue progress recorded; full validation remains outstanding. |

## Revision after independent review

Source `fa60cef` incorporates expanded demand-censoring discussion, a stock
ledger, order-quantity rationale, fill-rate and stress examples, and wrapped
code. The checkpoint above remains historical evidence for `53b15bb`, not a
current readiness assertion. Independent reassessment, visual PDF inspection and HTML tab interaction
remain outstanding. Python and R examples were run in available containers;
the R container was not the pinned graph runtime.

## First-draft reader checkpoint

- Source revision: 296abbd
- Source path: primer_inventory_replenishment/primer_inventory_replenishment.md
- Source SHA-256: 2841396ee70de20b6332787de00920c6532a3ab5a74fb7ef9de7bddc33b4f549
- Brief SHA-256: 63be852f127c894076edbe7417d975a53b7f603566cb200aea09f0e864a2f6c0
- Checkpoint schema: 2
- Subcheck coverage: checked | Independent trial audit reviews C1–C4 at de5ecdc.
- Subcheck reader-depth: checked | Independent trial audit records challenges and limits for C1–C4.
- Subcheck data: checked | Trial issue records evidence and outstanding review.
- Subcheck calculations: checked | Trial issue records evidence and outstanding review.
- Subcheck code: checked | Trial issue records evidence and outstanding review.
- Subcheck standalone: checked | Trial issue records evidence and outstanding review.
- Subcheck language-presentation: not-checked | Trial issue records evidence and outstanding review.
- Subcheck figure-coverage: checked | Trial issue records evidence and outstanding review.
- Subcheck figure-presentation: not-checked | Trial issue records evidence and outstanding review.
- Subcheck issue-progress: checked | Trial issue records evidence and outstanding review.
- Subcheck acceptance-criteria: gap | Trial issue records evidence and outstanding review.

| Category | Status | Evidence or rationale |
|---|---|---|
| coverage-depth | checked | Independent trial audit records bounded content and structure pass at de5ecdc. |
| practical-data | checked | Both scripts ran on the synthetic fixture with matching scenario results. |
| languages | not-checked | Rendered tab interaction has not been inspected. |
| figures | not-checked | Visual PDF inspection remains outstanding. |
| issues | gap | Issue progress recorded; acceptance remains incomplete. |
