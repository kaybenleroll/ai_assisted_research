# Primer audit: <title>

- Issue and milestone: <primary issue; related issues>
- Audit revision: <stable revision identifier>
- Audit schema: 2
- Source revision: <exact commit or source artefact revision>
- Tracked path: <repository path to this audit>
- Starting branch: <branch>
- Reviewer(s): <current formal reviewer names separated by commas>
- Formal review assignment: <one-line JSON from reviewer verification>
- Date: <YYYY-MM-DD>
- Reviewed revision: <commit, not only a branch>
- Brief reviewed: <tracked path and brief revision>
- Review boundary: <whole-document, sampled, executed, or not checked for each method>
- Teaching-case contract: <path, or documented reason it is not applicable>
- Core-concept depth matrix: <path and revision reviewed>

Repeat the assignment line once per current formal reviewer. Use their exact
names in the depth matrix. Place the records above the first H2, outside code
fences. Preserve requested and observed settings separately. Record unknown
observations as unknown.

For retained rows add `- Retained review: <full prior audit commit> | <current reviewer>`.
The named reviewer must have whole-primer scope and check the changes against
the earlier review. Keep the original reviewer and evidence revision on each
unchanged row. Describe the original review and the new assessment separately
in the review boundary. Review changed or affected rows afresh.

For universal numerical coverage add `- Numerical reviewer: <current reviewer>`
with a whole-primer formal assignment. Keep preliminary work and self-review
labelled separately. See the [production procedure](../primer-production-procedure.md)
for the verification command and limits.

## Whole-document review

| Area | Scope and method | Exact evidence or location | Status | Finding or gap | Disposition |
|---|---|---|---|---|---|
| Brief coverage and scope | | | | | |
| Technical claims, derivations, and calculations | | | | | |
| Source quality, attribution, and freshness | | | | | |
| Explanatory depth and prerequisites | | | | | |
| Structure, dependency order, and section fragmentation | | | | | |
| Worked examples and interpretations | | | | | |
| Applications, limitations, and failure modes | | | | | |
| Figures, tables, equations, and accessibility | | | | | |
| HTML, PDF, metadata, and committed outputs | | | | | |
| Residual uncertainty and follow-up questions | | | | | |

For review status, use only `verified`, `gap`, `scope-reduced`, or
`not-checked`. Record whether evidence is whole-document or sampled; an
inventory or green build is not a correctness claim. Preserve the brief's
stable `route_id` and `concept_id`. Transition execution status is a separate
field defined below.

For a process, system, or applied-method primer, complete this additional
trace. A curated fixture, schema validation, or successful smoke test is not
evidence of an end-to-end teaching case.
For consequential practical instructions, check the stated input and state before
each command and whether its output exposes the claimed result. Where feasible,
reproduce the relevant steps using a minimal disposable fixture; otherwise
record the check as unperformed. A successful command alone does not establish
that it verifies the intended change.
For the central practical route, record each consequential state transition:
input and pre-existing state, operation, resulting state, and exactly what the
next verification reveals. Inspect tracking, generated-output and persistence
assumptions where relevant. Record an unsupported result as a finding and an
unassessed transition as not-checked.

| Case stage | Source or section | Evidence and result | Execution status | Gap or limitation |
|---|---|---|---|---|
| Input or assumptions | | | | |
| Construction or extraction decision | | | | |
| Intermediate representation | | | | |
| Stored or computed result | | | | |
| Reader-facing query or operation | | | | |
| Interpretation | | | | |
| Failure mode or scope limit | | | | |

## Brief and example traceability

| Brief promise or core concept | Section(s) and explanation | Example, case, or limitation | Evidence status and gap |
|---|---|---|---|
| | | | |

For each core concept, check mechanism or reasoning, significance, conditions or
limits, and the teaching device used. Do not treat word count or subsection
count as evidence of depth.

## Outline and hierarchy review

Record the actual source outline and inspect the rendered contents at the
reviewed source revision, including every top-level section boundary and its
heading hierarchy. Record unavailable current rendered contents as `not-checked`. The source-read
coverage record lists successfully received and inspected inclusive line ranges
at the reviewed revision; it is not proof of understanding. A structural pass
requires all lines, with no gaps, overlaps or duplicate ranges. Partial
coverage permits a fail for an observed defect or `not-checked`, but never a
pass. The checker requires schema 2 for new and changed audits. Only exact unversioned
historical records listed by path and SHA-256 in [the legacy registry](../primer-audit-legacy.json)
are exempt. Migrate a changed or renamed historical audit to schema 2; do not
refresh its registry hash to avoid a review. The checker fixes the permitted
historical pairs independently of that registry. Code or policy changes remain
reviewable and this is not an adversarial security boundary.

- Source read coverage: <inclusive ranges such as 1-120, 121-240, or none>
- Rendered contents: <**checked** or **not-checked**; output revision and method>

For each top-level section, explain its purpose, how its children support it,
and the distinction or relationship between adjacent siblings. Examine boundaries and hierarchy
throughout the document, including reference and orientation sections; an
inventory of headings alone is not a review. Record evidence and a disposition
for each boundary, including justified retention. Judge structure separately
from the depth and dependency-order gates.

In the boundary and disposition cells, cite passages on both sides, identify
the reader task each serves, and explain their connection or distinction. Where
a plausible alternative matters, describe its placement or grouping and compare
its effect on navigation and reasoning with the existing structure. A label
such as “bounded” or “distinct purpose” is not a comparison or rationale.

Consider isolated orientation or notation, short sections with a single child,
long combined cases without subsections, and balance between related branches
of the hierarchy. For each relevant candidate, compare plausible placements or
landmarks and explain their effect on the reader. These patterns prompt
judgement; none is automatically a defect or subject to a quota.

| Actual section and hierarchy at reviewed revision | Purpose and parent/child relationship | Adjacent sibling boundary and rationale | Finding and disposition |
|---|---|---|---|
| | | | |

When a structural change is proposed, map the current sections to the proposed
structure and account for substantive coverage, examples, figures, and
published heading targets to be preserved. Identify and justify any deliberate scope change. Do not assume that
short sections need consolidation or that a heading or length quota applies.

| Current section(s) | Proposed location or structure | Coverage, examples, and figures preserved; any scope change |
|---|---|---|
| | | |

An unresolved structural defect, unmet user-specified structural requirement,
or incomplete required examination blocks release readiness. Mark unexamined
material `not-checked`. If a confirmed structural defect has been found, record
the structural gate as `fail` even if the examination is incomplete; otherwise
use `not-checked` for an incomplete examination. In both cases release readiness
is `not-ready`. Do not give a provisional pass to a truncated review. Record the
structural gate decision below and revisit affected boundaries and hierarchy
after revisions.

## Reader-scale section depth

Review every major section and every section that carries a primary or
alternative route. Read sections in sequence as well as individually. Record
what each section teaches, how its reasoning develops, where the reader can
apply or interpret it, and a material limitation or failure case. Assign an
explicit disposition of `expand`, `consolidate`, or `retain`. Use exact source
locators and the reviewed revision. A `retain` decision for an intentionally
brief section needs an editorial reason, such as orientation, transition, or a
deliberately bounded reference branch. Explain what the cited development
enables the intended reader to do. If it is insufficient, identify the missing
reasoning and the resulting reader consequence; a brief or reference label
alone does not establish that the section fulfils its promised job.

For each major synthesis, practice, or reference section, identify the distinct
material reader outcomes promised by the brief and the decisions or actions
needed after the preceding route. Locate opportunities to perform them with
the necessary information and feedback, or explain why those opportunities or
feedback are not promised. One easy task does not establish a different
promised outcome. Where unfamiliar-input transfer is promised, assess whether
practice provides new inputs and enough evidence for the requested decision,
rather than only repeating worked values. For representative multi-step
exercises, trace the solution's intermediate reasoning and whether feedback
helps a reader locate and correct a consequential mistake. Record unsupported
transfer and its reader consequence. Judge the actual development independently
of the title, section label, or existence of earlier examples; this does not
require an exercise in every section or a fixed number of tasks.

Assess a promised action to recognise a boundary and decide what information or
approach is needed next against the tier and scope of the route that promises
it. A specialist fitting route offered only for reference does not require a
full teaching spine or become blocking solely because it is reference-only.
For a promised recognition action, try a concrete unfamiliar observation or
design and check whether the reader can distinguish a relevant boundary from a
plausible neighbour and identify the information needed next. Cite the passage
that enables the decision, or record the missing link and its consequence. A
method name alone is not evidence of the action.

| Section and route/concept IDs | Teaching job | Reasoning spine or worked thread | Application or interpretation locator | Material limitation or failure-case locator | Disposition and rationale |
|---|---|---|---|---|---|
| | | | | | |

Expand when readers cannot explain the mechanism, reproduce the promised
operation, interpret its result, or recognise a material failure without
silently supplying missing reasoning. Consolidate adjacent sections when their
reasoning is continuous and separate headings fragment the route. Retain when
the teaching is coherent for its purpose; explain why an intentionally brief
section is sufficient. Section-level failure affecting a primary or
alternative route blocks the content gate even when individual concept rows
are locally complete. There are no word-count quotas: length and density are
signals for review, not pass/fail criteria. Preserve the brief's stable
`route_id` and `concept_id` values.

## Route transition evidence

For each `primary` and `alternative` route, trace at least one complete reader
path from a stated input or assumption through the promised reader operation
to its result, interpretation, and material limit. Use one row per meaningful
transition, in reader order; repeat stable `route_id` and relevant `concept_id`
values from the brief rather than assigning new IDs or using row numbers. Link
each result to the next row's input. Give exact locators at the reviewed source
revision for the input and operation, intermediate reasoning or choice, result,
interpretation, and limitation. Record the actual content of the link, not just
a list of locations. For a conceptual route, the operation may be a derivation,
worked calculation, proof, or explained comparison rather than running code.

| route_id | concept_id(s) | transition (from to) | linked input and reader operation | intermediate reasoning or decision | result | interpretation | material limitation | execution status | gap and reader consequence |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

Use exactly one execution status per transition and case stage:
`executed` means the stated operation was performed on its stated input and
the result checked; `parsed-only` means syntax or static form was checked but
the operation was not run; `illustrative` means the walkthrough was presented
without an independent run; `proposed` means promised but not yet present in
the source; `not-checked` means the reviewer did not assess it. For `executed`
or `parsed-only`, identify the command or method, input, observed result, and
evidence revision under execution evidence below. A passing test of different
code does not make a transition `executed`. Passing code or a populated fixture
does not establish that the reader is taught the reasoning, interpretation, or
limit.

For any missing or weak transition, name what the intended reader cannot infer,
perform, or interpret and which next step depends on it. Carry substantive
gaps into the corresponding depth-gate finding; a `proposed` or `not-checked`
transition cannot support a `verified` depth-gate row. `Reference-only` routes
may receive findings but do not require this full trace and do not block the
teaching gate. Do not use word, heading, or transition counts as quotas.

## Adversarial depth gate

Before judging the source, independently inventory distinct material reader
actions and mechanisms from the whole available request and brief, including its
reader-facing outline, scope, case and matrix. Bind revisions, map existing IDs
and record read and unassessed scope. For each primary or alternative action,
pose an unfamiliar challenge and record actual enabling teaching, reader
operation, answer and material limit, or gap and reader consequence, with a disposition. Seek
disconfirming evidence; one example clears only what it teaches. Reconcile
section and route judgements to every item: unchecked material prevents a
complete-coverage claim and unresolved required actions block the content gate.
Assess reference-only detail within its stated boundary. Use existing rows or
narrative; code, schema checks and literal word matches do not replace this
human judgement.

For every route and core-concept row in the brief, record whether a reader can
learn the mechanism, perform or inspect the stated operation, interpret the
result, and recognise a material limit. A row is not verified by a definition,
heading, list, citation, fixture, or passing smoke test. Unresolved substantive
gaps block PR readiness for primary or alternative routes or require an explicit
scope reduction.

| route_id | route tier | concept_id | explanation locator | example/action locator | interpretation locator | limitation locator | evidence revision | reviewer | status | finding | scope decision |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | |

Allowed `status` values: `verified`, `gap`, `scope-reduced`, and
`not-checked`.

A `scope-reduced` status must include the rationale in the scope decision. For
each `gap`, state the concrete consequence for the reader and the dependent
step, not just that more depth is needed. A `gap` or `not-checked` row blocks
readiness when its route tier is `primary` or
`alternative`; a `reference-only` row does not block the teaching gate.
Mechanical checks may validate these columns, IDs, tiers, statuses, and
non-empty required cells. Human review must decide whether the cited prose
genuinely teaches the mechanism, action, interpretation, and limitation. Do not
add quotas.

For calibration, a catalogue entry that names a technique, lists features, and
cites a source remains a `gap` even if the row passes validation. A suitable
worked calculation, explained comparison or counterexample, or traceable case
shows the reasoning and reader action, supports an interpretation, and makes a
material limit clear. Cite the actual passages: for example,
`primer_example/primer_example.md`, section “Choosing a model”, paragraph
beginning “For this sample”, or a source line and named example, at the recorded
revision. Use distinct locators when the evidence is in different places.

The primary route teaches the main path; an alternative route promises another
taught path and must meet the same gate. Reference-only material is for lookup
and its gaps do not block that gate. For `scope-reduced`, identify the removed
or demoted promise, rationale, and corresponding changes to the brief and
reader-facing scope. An unaddressed omission is a `gap`, not a scope decision;
use `not-checked` when the evidence has not been reviewed.

For published code, map the reader-facing snippet to its executable example or
state that it is illustrative only. Check fixture schema, dependencies,
ordering conventions, and expected results; a smoke test that exercises a
different path does not verify the snippet.

| Published snippet or calculation | Test/manifest ID or illustrative status | Fixture and expected result checked | Gap |
|---|---|---|---|
| | | | |

Where the issue requires generation and independent validation of every
published calculation, reconcile the brief's declared inventory here using
the [numerical evidence records](../primer-numerical-evidence-1074.md).
Record the numerical commit, each family of named outputs, source lines,
manifest IDs in each promised language, independent check, units, tolerance,
rounding, changed input and outcome, and remaining gaps. Account for each
published member of a family. A checked sample cannot close a universal
requirement. Keep both readiness decisions `not-ready` while required work
remains, and judge the content gate separately.

## Code readability

Rebuild the listing and script inventory independently at the source and script
revisions in the bound brief. Use the [M2 record format](../primer-production-procedure.md#code-readability-review)
for each complete implementation. Address every stage of a shared script,
trace a changed input to its result and an invariant, separate execution and
presentation evidence and explain any remaining gaps.
Check that the brief maps each listed item to the work actually reviewed
and that the reviewer covers every mapped scope. Require a whole-primer
reviewer for unmapped items. Omit the record when there is no code.

- M2 <language> | <#listing IDs or opening line> | <script path> | <verified, gap or not-checked> | <formal reviewer> | <independent finding with quoted code, exceptions and reader consequence>

## Representative sampling

Sampling supplements the whole-document pass. Record why each sample was
chosen; do not infer full-document coverage from these rows.

| Sample/page/object | Risk represented | Evidence and result | Status | Follow-up |
|---|---|---|---|---|
| Opening motivation | | | | |
| Formal or difficult passage | | | | |
| Worked example | | | | |
| Practical or real-world case | | | | |
| Table, code, figure, or equation page | | | | |

Choose samples by risk. Record the page, object, and defect separately for
visual checks; inspect figure meaning and accessibility in addition to file
existence.

## Revision-triggered second audit

After any primer, brief, example, or published output changes following an
audit, complete a second audit before readiness carries forward. Compare the
previous and current revisions, identify the changed artefacts and affected
route/concept evidence rows, and re-review changed passages, dependent
transitions, claims, examples, and outputs. Include adjacent material affected
by the changes. A revision metadata update or mechanical check alone does not
establish a fresh judgement.

| Previous and current revisions | Changed artefacts and exact passages | Affected route/concept rows, transitions, claims, examples and outputs | Review scope, reviewer, method and result | Remaining gaps and readiness consequence |
|---|---|---|---|---|
| | | | | |

Record retained evidence separately from newly reviewed or executed evidence;
include the original revision and reason for retaining it, or the new revision,
method and result. Identify checks not repeated and outstanding work. Include
this distinction in any handoff. If no earlier audit exists, state that this is
the initial audit.

| Evidence and affected rows | Retained or newly reviewed/executed | Revision, method, result and reason for retention | Limits or outstanding checks |
|---|---|---|---|
| | | | |

## Reconcile earlier evidence

| Earlier finding or audit | Location and revision reported | Current status: confirmed, resolved, stale, or unverified | Evidence |
|---|---|---|---|
| | | | |

## Integrated reader judgement and open decisions

Explain whether the complete reader journey and each major section meet the
promised teaching job, including the opening, rendered contents and any
explicit user requirements. Reference the section and outline evidence above;
a populated matrix alone is not this judgement.

| Open item and concrete risk or reader consequence | Existing evidence and remaining decision | Evidence needed and decision owner | Blocking gate or advisory limitation |
|---|---|---|---|
| | | | |

Choose further technical checks by risk. Explain why an unperformed check is
required or optional; do not treat exhaustive independent reproduction as the
default. Record a reasoned verdict and stopping boundary, not an unexplained
`pending` label. Required unchecked work blocks readiness.

## Release readiness checklist

Record the content gate and release-readiness decision separately. Use
`pass`/`fail` for the content gate and `ready`/`not-ready` for release
readiness. Mechanical checks supply evidence; human review remains responsible
for semantic depth, citation support, accessibility meaning, and visual quality.

| Gate | Decision | Required evidence or limitation |
|---|---|---|
| Brief and audit binding | | Source, brief, audit, and reviewed revisions agree. |
| Route/concept gate | | Stable IDs, exact locators, and no blocking primary/alternative rows. |
| Structure | | Actual outline, every top-level boundary and hierarchy reviewed at the source revision; no unresolved structural defects or unreviewed boundaries. |
| Locator validity | | Git-backed source and line validation result. |
| Examples | | Manifest IDs, runtime, command, result, and execution status. |
| Rendered outputs | | HTML/PDF existence, metadata, freshness, and render-QA result. |
| Accessibility | | Heading order, table/code structure, alt text, and visual inspection status. |
| Sources | | Citation verification and freshness status. |
| Links | | Offline result and any online-check limitation. |
| Revision review | | Changed artefacts and affected evidence rows reviewed. |
| Handoff | | Remaining gaps, reviewer, branch, commands, and release decision. |

- Content gate: **<pass or fail>**
- Structural gate: **<pass, fail, or not-checked>**
- Release readiness: **<ready or not-ready>**

## Execution and render evidence

- Transition checks: <route_id, concept_id, transition, command or method,
  stated input, observed result, evidence revision, and execution status>
- Reader-scale section review: <section locators, reviewed revision, and
  expand/consolidate/retain dispositions>
- Commands actually run: <commands and results>
- Examples executed: <IDs and runtime, or “none; illustrative only”>
- Examples parsed but not executed: <IDs and reason>
- Visual QA pages: <page/type/pass or fail>
- Offline or unavailable checks: <what could not be verified>
- Reviewer effort: <rough time and friction, without a quality score>
- Stopping rule: <what was deliberately not checked and why>

## Pilot learning

- False positives: <findings that did not represent a real defect>
- Missed issues: <issues found later or by another reviewer>
- Procedure changes proposed: <specific change or “none”>
- Remaining work: <issue-linked next actions>
- Readiness decision: <ready only if the structural gate and all primary and
  alternative routes pass; otherwise name the blocking gaps and scope decision>
