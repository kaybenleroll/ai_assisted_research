# Primer brief: <title>

- Issue and milestone: <primary issue; related issues>
- Brief revision: <stable revision identifier>
- Source revision: <exact commit or source artefact revision>
- Tracked path: <repository path to this brief>
- Reader: <who this is for; basis in request or established context, including any explicit override>
- Prerequisites: <knowledge, tools, or data; evidence and rationale for material assumptions, and uncertainties>
- Problem and motivation: <what problem the subject solves and why it exists>
- Intended outcome: <what the reader can explain or do afterwards>
- Scope: <included topics>
- Exclusions: <explicitly out of scope>
- Proposed dependency-led route: <ordered concepts and rationale>
- Approximate depth: <qualitative target; do not turn this into a quota>
- Worked examples: <small examples and what each demonstrates>
- Real-world cases: <applications and selection rationale>
- Teaching-case contract: <path to the completed case contract, or the reason
  an alternative teaching device is appropriate>
- Worked-case trace: <route-keyed trace below, or why no continuous case applies>
- Core-concept depth matrix: <path to the matrix; preserve stable concept_id values>
- Route classification and teaching spines: <stable route_id and exactly one
  tier — primary, alternative, or reference-only — for each route; motivating
  problem, organising model, worked application, interpretation, and limit for
  each primary or alternative route>
- Figures, tables, and equations: <planned items and purpose>
- Languages and executable examples: <language/runtime and test intention>
- Code readability plan: <map each listing and script by language, identify the named input,
  key decisions, a changed input, expected result and invariant, and justify illustrative material>
- Evidence plan: <claims, primary sources, calculations, and freshness checks>
- Open decisions: <question, options, and evidence needed>

## Review plan

- Whole-document checks: <coverage, claims, structure, examples, sources, outputs>
- Representative samples: <passages/pages and why they represent risk>
- Planned independent reviewers: <bounded questions, not generic approval>
- Delegation plan, when used: <for each task: outcome and ownership, recommended
  capability class and reasoning effort, reason and escalation trigger; resolve
  available model IDs at dispatch and record actual model/effort if observable>
- Content gate: <how the central case and concept-depth matrix will be checked>
- Promise trace: <independently inventory material actions/mechanisms across the
  whole request and brief, including outline, scope, case and matrix; bind
  revisions, map IDs and record read/unassessed scope. For each required action,
  trace an unfamiliar challenge to teaching, operation, answer/limit or gap and
  consequence; seek disconfirming evidence and reconcile route/section findings>
- Depth calibration: <for substantial scope, comparator passages and same-method
  counts are context; ask whether a teaching slice matches desired depth without
  creating a mandatory approval gate>
- Depth gate: <how each route and core-concept row can be rejected for labels,
  catalogues, or unsupported jumps before drafting or publication>
- Post-draft checkpoint: <compare each drafted primary and alternative route
  with this brief and its trace before audit handoff; record results below>
- Case acceptance: <check each applicable primary or alternative route's input
  through interpretation and failure/boundary; check stage handoffs, modes,
  evidence, and correction/re-evaluation where relevant>
- Scope acceptance: <check the displacement and reader benefit of each optional
  branch, and a recorded expand, narrow/demote, or remove decision for every
  unresolved concept; block drafting while an outcome-critical gap remains>

## Worked-Case Trace

For each primary or alternative route that teaches a process, system, or
applied method, use its stable `route_id` from the matrix and follow one case
through the stages below. Show the artefact or result passed from each stage to
the next; alternative routes may share an input but must identify where they
branch and how their results are compared. Mark each stage `executable`,
`illustrative`, or `reference-only`. Record commands or test IDs for executable
stages, a concrete example for illustrative stages, and the cited material for
reference-only stages. Record measurements separately with their provenance.
If a required stage remains reference-only, expand it or narrow or demote the
route before drafting. If no continuous case applies, explain which teaching
device carries the route instead.

| route_id | stage | case input or prior result | decision, operation, or observed result | output handed onwards | stage mode | planned evidence or check |
|---|---|---|---|---|---|---|
| | Input or assumptions | | | | | |
| | Transformation | | | | | |
| | Intermediate representation | | | | | |
| | Reader-facing operation | | | | | |
| | Interpretation | | | | | |
| | Failure or boundary | | | | | |
| | Correction and re-evaluation, if relevant | | | | | |

## Optional Branches and Unresolved Concepts

For every optional branch, state the reader need, the worked evidence it adds,
and which other optional material it displaces or shortens. Keep the primary
route's teaching spine intact; narrow, demote, or remove a branch whose cost
cannot be justified.

| route_id | optional branch | reader need | worked evidence added | material displaced or shortened | scope decision and reason |
|---|---|---|---|---|---|
| | | | | | |

For every unresolved concept, decide to `expand`, `narrow/demote`, or `remove`
it before drafting. Record the reason and effect on the reader outcome. Keep
retired IDs in this record and do not reuse them.

| route_id | concept_id | unresolved gap | decision and reason | effect on reader outcome |
|---|---|---|---|---|
| | | | | |

## First-draft reader checkpoint

Record the inspected source revision and evidence for each area. Use `checked`
when inspected, or `not-applicable` with a reason; retain `gap` or
`not-checked` while work remains. Run `just primer-draft-check <brief>
<source-revision> <source-path>` before calling the checkpoint complete. This checks the
record, not the quality or truth of the review.

- Checkpoint schema: 2
- Subcheck coverage: not-checked | <coverage evidence>
- Subcheck reader-depth: not-checked | <teaching depth evidence>
- Subcheck data: not-checked | <practical data evidence>
- Subcheck calculations: not-checked | <calculation evidence>
- Subcheck code: not-checked | <summarise M2 findings or explain absence of implementations>
- Subcheck standalone: not-checked | <standalone correspondence and execution>
- Subcheck language-presentation: not-checked | <rendered language groups>
- Subcheck figure-coverage: not-checked | <visualisation coverage>
- Subcheck figure-presentation: not-checked | <rendered figure inspection>
- Subcheck issue-progress: not-checked | <issue progress>
- Subcheck acceptance-criteria: not-checked | <acceptance reconciliation>
- Source revision: <exact source commit>
- Source path: <repository-relative primer source path>
- Source SHA-256: <SHA-256 of inspected source bytes>
- Brief SHA-256: <SHA-256 of UTF-8 brief with this entire checkpoint section removed>

Add one [M2 record](../primer-production-procedure.md#code-readability-review)
per script and its listing IDs, or per standalone listing. Remove these
placeholders if there is no code. Keep the script revision for a manifest
even without standalone scripts. For scoped assignments bind every affected
item here before dispatch, for example
`- Code scope: R2 | #claim, examples/claim.R`. Use a whole-primer reviewer
for every unmapped item.

- Script revision: <commit containing the scripts, manifest and registered companion Markdown>
- M2 <language> | <#listing IDs or opening line> | <script path> | <retain, revised or exception> | <layout, whitespace and reasoning comments> | <named inputs, operations and results with quoted code>

Summarise the checkpoint below.

| Category | Status | Evidence or rationale |
|---|---|---|
| coverage-depth | not-checked | <what was inspected and found, or why not applicable> |
| practical-data | not-checked | <what was inspected and found, or why not applicable> |
| languages | not-checked | <each language, standalone examples and rendered grouping, or why not applicable> |
| figures | not-checked | <visual opportunities and rendered figures, or why not applicable> |
| issues | not-checked | <issue progress and remaining criteria, or why not applicable> |

## Post-draft teaching-depth checkpoint

Before audit handoff, compare every drafted primary and alternative route with
its brief and worked-case trace, or its justified alternative teaching device.
Follow the reader-facing transitions from input through operation, intermediate
reasoning, result, interpretation, and limit. Record source locators and gaps
for each route. Passing examples or fixtures do not establish that the prose
explains the transitions. An unsupported transition blocks audit handoff until
expanded or the route is explicitly narrowed or demoted. Record the rationale
and effect on the reader promise for every scope reduction, and update the
brief and reader-facing scope. Preserve stable IDs.

- Draft source revision: <exact commit or source artefact revision>
- Brief revision reviewed: <stable identifier of the planning brief actually reviewed>

| route_id | brief trace or teaching device | draft locators and transition findings | decision and rationale | scope reduction and effect on reader promise |
|---|---|---|---|---|
| | | | | |

Give a draft source locator such as `Lines 12–16` or `primer.md:12` and the
findings for each taught route. Record `None` if there was no scope reduction.
Before formal dispatch, run the
[review preflight](../agent-collaboration.md#primer-review-preflight).

## Core-concept depth matrix

Use stable IDs. Every row must be complete; these are required planning fields,
not quotas. A teaching device may be a worked example, proof, comparison,
counterexample, failure case, figure, or another justified device.

| route_id | route tier | concept_id | concept | reader action | mechanism or reasoning | significance | teaching device | worked evidence | interpretation | limitations | downstream use | Evidence/source plan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | |

Keep `route_id` and `concept_id` stable when this brief is revised. Use only
the route tiers `primary`, `alternative`, and `reference-only`; do not use row
position as an identifier. Do not impose word or heading quotas; the rows and
trace describe required understanding, not target counts.

Before handoff, follow each route's case from input to interpreted result and
boundary; verify stage hand-offs, classifications, planned evidence, and any
correction and re-evaluation. Confirm every optional branch has a scope balance
and every unresolved concept has a decision reflected in the reader promise.
Once the audit exists, run `just check-primer-evidence <brief> <audit>` to check
the matrix shape and matching IDs. Review the explanations and case manually;
the structural check cannot establish their teaching value.
