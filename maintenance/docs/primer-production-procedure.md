# Primer production procedure

This procedure is the portable, harness-agnostic route for creating or
substantially revising a technical primer. It describes the order of work and
the evidence to retain; it does not replace the [style guide](../../STYLE_GUIDE.md),
[contributor guide](../../CONTRIBUTING.md), or [review checklist](review-checklist.md).
Those documents remain authoritative for prose, repository mechanics, and
content and render QA respectively.

The procedure is deliberately a route, not a quality scorecard. A primer may
be short or long, use few or many headings, and contain no figures when that is
the right decision for its audience. The brief and audit should make those
decisions visible and explain exceptions.

## Lifecycle at a glance

1. **Brief:** create a tracked, revision-bound brief defining the reader,
   problem, boundaries, route tiers, concept rows, evidence plan, and unresolved
   decisions.
2. **Research:** establish the dependency-led route, authoritative sources,
   terminology, calculations, examples, and known uncertainty.
3. **Scaffold and register:** create the primer through the repository recipe,
   settle the outline, register the document, and record the build route.
4. **Draft:** write from the dependency structure, integrating examples,
   figures, equations, limitations, and practical use cases.
   Complete the reader checkpoint before presenting a first draft, and the
   teaching-depth checkpoint before audit handoff.
5. **Independent review:** review the whole document for coverage, claims,
   depth, and structure; sample representative passages and outputs for local
   explanation and layout risks.
6. **Render and verify:** build the committed HTML/PDF outputs in containers and
   run the repository checks and visual checks required by the guides.
7. **Evidence and handoff:** record what was checked, what was sampled, what
   remains uncertain, and the exact next action for the next harness or writer.

For a revision, begin by comparing the existing source, outputs, issue scope,
and companion documents. Do not treat a previous audit or a clean CI result as
evidence that the current content is correct.

When delegating, give each writer the relevant reader promise, brief routes,
applicable style and presentation requirements, issue scope, and evidence to
return; do not assume that a root session's skill read reaches a delegate.
At integration, compare their work and returned evidence with those requirements
and identify unresolved findings. Record the review outcome and checked revision;
a delegate's completion report or a passing build is not that review.

### Model routing for substantial primer work

Select the capability and reasoning effort when starting a new primer or
substantial revision. Use the following defaults within the user's choices and
the active harness's permissions and model-selection capabilities. Apply them
to standalone planning and review sessions as well as delegated work.

| Responsibility | Recommended capability and reasoning effort |
|---|---|
| Main primer session (scope, integration, technical decisions and quality judgement) | Strong reasoning capability, high effort |
| Substantial teaching plan (reader promise, dependency structure, worked-case design and depth) | Highest available reasoning capability permitted for the work, high effort |
| Bounded substantive drafting, research and development of worked examples | Strong reasoning capability, with effort matched to the task |
| Independent substantive content review (coverage, depth, reasoning, structure and reader outcomes) | Highest available reasoning capability permitted for the work, high effort |
| Mechanical checks, evidence collection, routine edits and release mechanics | Efficient capability, usually medium effort |

Choose these capabilities at the outset without requiring a failed weaker
attempt. Reassess the route for unusually difficult research or writing and
for smaller, routine changes. Visual or technical QA that requires substantive
judgement merits the capability appropriate to that judgement.

Resolve model IDs using the active harness's available models and current
capability mapping, both at session setup and at delegation. For Codex, consult
the current mapping documented in the [project settings](../../.codex/config.toml).
Explicitly select the delegated model and effort where the harness supports
that choice. Record the recommended capability, effort, reason and escalation
trigger in the brief or task handoff, including requested model settings where
selection is possible. Record observed model and effort separately when
available, or mark them unknown. If the intended route is unavailable, record
the limitation when identified and describe any alternative before substantial
delegated work starts. Reconsider the route when the task or available models
change.
Model recommendations provide routing guidance only. The audit and other
evidence gates determine readiness. An independent reviewer must evaluate the
brief, source and applicable evidence directly and form their own judgement.

## 1. Write the brief

Create the tracked brief artefact from [the brief template](templates/primer-brief.md).
An issue comment or ignored `.scratch/` handoff note may help during drafting,
but is not the durable brief. Record its source revision and stable brief
revision. Assign stable `route_id` values to routes and
stable `concept_id` values to core concepts; use the same IDs in the audit.
Classify each route as `primary`, `alternative`, or `reference-only`. Every
brief row must cover the schema fields in the template: reader action,
mechanism or reasoning, significance, teaching device, worked evidence,
interpretation, limitations, downstream use, and source plan. The brief should
answer:

- Who is the reader, what do they already know, and what should they be able
  to do or explain afterwards?
- What problem does the subject solve, why did the approach arise, and what is
  explicitly outside scope?
- What dependency-led route will make the explanation cumulative rather than a
  catalogue of terms?
- What depth is appropriate, and which examples, languages, figures, tables,
  equations, and real-world cases will carry the explanation?
- For a process, system, or applied method, what central teaching case traces
  source inputs through construction to useful outputs, interpretation, and
  limitations? Which stages are executable, illustrative, or measured? Complete
  the [teaching-case contract](templates/primer-case-contract.md).
- Which core concepts need a mechanism or reasoning explanation, why they
  matter, conditions or limits, and a worked case, comparison, counterexample,
  proof, or failure case? Record stable `route_id` and `concept_id` values in
  the brief schema.
- Which claims require primary or current sources, and which calculations or
  executable examples need independent checking?
- Which decisions remain unresolved, and what evidence would settle them?

The brief is a planning instrument, not a promise to preserve every proposed
section. During review, record deliberate omissions and changes in scope.

Default to the project owner as primary reader unless the request specifies
another audience. Use the request, available established preferences and the
style guide to determine the reader and justify topic-specific prerequisites;
do not invent the owner's knowledge or ask again about settled choices. Unless
the request specifies otherwise, assume general technical literacy rather than
domain expertise. Record uncertainty and
ask a focused question where a consequential choice remains unresolved.

For substantial requested scope, use representative comparator passages and,
where useful, same-method counts as context for the desired depth. Ask whether a
representative teaching slice matches that depth before broad drafting, using the
request and established decisions. Discuss a consequential unresolved mismatch
with the user without creating a mandatory approval gate. Do not require a fixed
number of comparators, diagrams or words.

Challenge coverage independently of the brief against representative practitioner
tasks or authoritative outlines suited to the reader and scope. Record the
comparison, material omissions, and reasons to include, defer, or exclude each.
An external outline is evidence, not a mandatory syllabus. Compare similar cases
across sections for distinct reader actions and feedback; consolidate redundant
cases or explain their separate teaching purpose. Repeat these challenges during
independent review. They inform judgement, but do not prove that the process
finds every omission or duplication.

For quantitative topics, inspect each major dataset, comparison, distribution,
time trend and sensitivity for opportunities where a visualisation would help
the reader see a pattern or make a decision. Record the intended question and
the decision to plot or use another teaching device; do not use a figure quota.
Check that plots use the worked data, explain their message and limits, and have
an accessible textual or tabular alternative. Review the actual rendered plots.
For each material example, plan a reader task under Style Guide M2. Identify
an input the reader could change, the decision it tests, the result to
interpret and what should stay fixed. For tabular examples, plan tidyverse R
and pandas or polars Python by default, record reasoned exceptions, and plan
pinned runnable dependencies and equivalent
standalone examples in both languages when promised. Independently review each
material data example in each language as a reader: trace the source table
through each transformation to a named output and its interpretation, in both
the published listing and complete standalone script. Challenge the example
with a relevant change, such as a different year or segment, and check that
its named result remains clear.
Flag duplicated source data, named tables reduced to positional unlabelled
values, token library imports, and fixture-heavy code that obscures the teaching
operation. Check each language independently for meaningful visual separation of
stages, keeping related statements and their comments together. Inspect input
records, assumptions and units, the technical reason for each stage, labelled
outputs and whether verification obscures the teaching sequence. Prefer comments
that explain decisions or limitations to narration of syntax. Correct weaknesses
or record why a scalar calculation or stateful loop is clearer; do not impose a
quota of tables, pipelines, blank lines or comments. Plan the correspondence
between each listing and its complete script before drafting, including
illustrative listings and several stages that use one shared script.

Do not approve a broad brief because it names all relevant technologies. Before
drafting, classify each route as primary, alternative, or reference-only and
show the teaching spine for every primary or alternative route. If the route
cannot carry a motivating problem, organising model, worked application,
interpretation, and limit, narrow it or demote it before prose is written. The
schema defines no quotas.

## 2. Research and design the route

Research in dependency order. Establish the smallest set of concepts needed to
understand the motivating problem, then add formal machinery, worked examples,
applications, limitations, and adjacent methods. For volatile software or
product claims, verify against current primary documentation before publication.

Create a source map that distinguishes definitions and theorems, historical or
motivational claims, current implementation facts, worked-example inputs, and
illustrative interpretation. Check that examples are mathematically or
operationally reproducible and that a citation supports the claim it follows.

Use bounded independent review during research for difficult or disputed
points. Record the question and result; do not treat agreement between agents
as a source.

## 3. Scaffold, register, and establish the build route

Run `just new-primer <short> "<Full Title>"` from the repository root and
complete every registration step it prints. An existing target may contain only the regular planning files `primer_<short>.brief.md`, `case-contract.md` and `primer_<short>.case.md`; all are preserved. Other entries or symlinks cause refusal. Before adding substantial prose:

- replace the scaffold metadata and settle the source H1 and `TITLE`;
- add the directory to the document-class list in
  [the project contract](project-contract.md);
- add the source and required outputs to the root registration and generated
  README table through the documented recipe;
- define the top-level build targets and any executable-example manifest;
- decide whether maths variants, figures, or a dedicated runtime are needed;
- record the exact container and recipe used for rendering.

The scaffold should be buildable before drafting begins. Keep source, Justfile,
HTML, and PDF ownership together when the document is later committed.

## 4. Draft for explanation

Draft around the reader's decisions and dependencies. A useful local pattern is
motivation, idea, formal statement, worked example, interpretation, limitations,
and practical use. Combine short sections when they do not establish a real
change of subject; retain a heading when it gives the reader a useful landmark
or separates a materially different argument.

For a process, system, or applied method, keep at least one coherent case moving
through the draft. Show its input or assumptions, the decisions that transform
them, the resulting representation, a useful operation or query, and what the
result does and does not establish. Do not let a pre-curated fixture stand in
for construction unless the brief explicitly makes that a deliberate teaching
choice.

Examples should do explanatory work. For each substantial example, state the
input or assumptions, show the method, interpret the result, and note the
failure mode or limitation. Prefer a small hand-worked example before a larger
real-world case. Keep code examples aligned with the repository's executable
example policy: illustrative snippets are not silently presented as tested
programs.

### Code readability review

Apply [Style Guide M2](../../STYLE_GUIDE.md#markup-mechanics) to each
implementation in its own language. At the draft checkpoint, read every
published listing in order and each complete standalone
script, including setup and verification outside the published regions. Read
the rendered code too when available. State which outputs were inspected and
return to any missing ones during render QA. Check where whitespace divides
stages and keeps comments beside the decisions they explain. Trace named
inputs through idiomatic operations to named results and their interpretation.
Explain the technical purpose, assumptions and units. Resolve material gaps
before handoff. A passing run, matching bodies or M9 tabs cannot answer these
questions.

Read the surrounding explanation first. Choose a change that tests the
example's purpose, such as moving one payment past a cut-off. Predict the
named result and an invariant, then trace the code to check both. In this
case the eligible total falls by the payment amount while the original ledger
stays intact. Check that the reader can find the cut-off, its units and the
reason for excluding later payments. For a syntax comparison, trace the same
input through both forms and identify where their behaviour diverges.

Follow the flow of one object through an R pipe, the decisions exposed by
Python names or a method chain, or the dimensions and state of a Julia
calculation. Check where splitting an expression would clarify a choice and
where it would obscure a familiar formula. Record the concrete observation
and its consequence in the existing M2 finding or adjacent prose. Keep
execution, correspondence and rendered observations distinct from that
judgement. For retrospective reviews, record the same trace at the inspected
revision and identify unreviewed items and the disposition of each finding.

In the first-draft checkpoint, use one line per script and name every listing
it covers. Use the lower-case language tag, comma-separated Pandoc IDs or
`L` plus the opening line for an unlabelled fence, and the primer-relative
script path. Use `-` for an absent counterpart and explain why it is absent.
Use spaces around each ` | ` separator. Record the layout and comment finding,
then the reasoning about names and operations. Use `retain` or `revised` for
a completed decision. Use `exception` with a final reason field for a justified
departure, including a helper outside the teaching path. Exceptions still
identify the affected code. Mark genuinely absent code or scripts
`not-applicable` with a reason in the corresponding subcheck.

For example, a shared R script might produce the following draft record.
Moving a £30 payment beyond the cut-off reduces the eligible total from £100
to £70. The ledger still contains both original lines.

```text
- Script revision: <commit containing the scripts and manifest>
- M2 r | #ledger, #paid | examples/runoff.R | revised | A blank line separates the ledger from settlement. The cut-off comment explains why later cash is excluded. | The join preserves both `line_id` values. Moving the later payment past the cut-off reduces `paid_cents` from 10000 to 7000.
```

Record a script revision whenever there is a script or an example manifest,
even if the manifest runs only Markdown fences. For a registered fence in a
companion document use its primer-relative path and fragment, such as
`notes.md#settlement`, in the listing field. The script revision binds that
companion file and the manifest. For a fence in the main Markdown continue
to use its ID, with its body bound by the source revision.

An item without a scope mapping requires a formal reviewer assigned the whole
primer. For a narrower assignment, map every listing and script to its routes
or concepts in the first-draft checkpoint before dispatch. For example, use
`- Code scope: R3, R4/H09 | #ledger, #paid, examples/runoff.R` when all three
items serve both scopes. Use separate records for different scopes and name
each item only once. The assigned reviewer must cover every declared scope
for every item in their finding. Preflight excludes overlapping disclosed
authorship. Reviewers must check that the declarations describe the actual
work, including shared stages and dependencies. A check can compare declared
IDs but cannot establish whether a mapping is true or complete.

The formal reviewer independently reconstructs the inventory, checks each
listing, full script, exception and relevant rendered layout, then records
their own findings in the audit. Include the assigned reviewer and the effect
on the reader. For example, the reviewer could find a remaining problem.

```text
- M2 r | #ledger, #paid | examples/runoff.R | gap | Alex | Both `line_id` values survive the join. Moving the payment leaves 7000 in `paid_cents`, but the script only asserts the original 10000. Show the labelled result before the fixture check so the reader can see the change.
```

Use `verified`, `gap` or `not-checked`. Keep both readiness decisions
`not-ready` for a gap or incomplete inspection. In both sets of records quote
a distinctive identifier or exact fragment in backticks from each listing
and script inspected. Different stages can have different anchors. For
`not-checked` explain the missing inspection and what remains. Recheck changes
to either form, including script-only changes. The formal assignment binds
the entire brief, including its script commit, which can differ from the
Markdown commit. Retaining unchanged concept rows does not carry forward
M2 findings. Record current code review even when the prose is unchanged.

The draft and Git-backed audit checks reconcile coverage, language, quotations
and current bytes. They recognise top-level backtick and tilde fences with
plain tags or Pandoc attributes. Raw blocks, output, diagrams, configuration
and data formats such as `text`, `mermaid`, `yaml` and `json` are outside the
automatic inventory. Scripts include manifest entries and Python, R, Julia,
SQL, shell, JavaScript and TypeScript files below `examples/`. Inspect other
forms and locations manually and document them in the prose findings. Check
actual correspondence, authorship, reviewer scope, adequacy of the comments
and whether the recorded decision is justified. The checks cannot establish
any of those judgements. See the [health insurance replay](primer-code-review-1079.md)
for coverage and limits.

### Post-draft teaching-depth checkpoint

Before presenting a first draft to the reader, apply this checkpoint as well as
the planning challenges above. Record the source revision, inspected locations,
findings, corrections and remaining limitations in the tracked brief. Check:

- The promised coverage against the agreed outline and any relevant authoritative
  comparison, distinguishing absent, deferred and unchecked topics; inspect the
  depth and continuity of short sections, not their word counts alone.
- Practical inputs and outputs: show representative records and provenance or
  synthetic generation where they help the reader follow the case.
- Each applicable language independently for readable stages, whitespace,
  explanatory comments and idiomatic data operations; verify promised standalone
  scripts correspond to the listings and inspect rendered equivalent-language
  tabs. State what was actually executed and inspected.
- Whether planned figures answer a reader question, use the case data and have
  an accessible alternative; inspect the rendered result where available.
- Progress and remaining work against the related issues; update issue records
  as work proceeds and do not mark incomplete acceptance criteria complete.

For each applicable item, record what was checked, what remains uninspected and
the result; explain items that do not apply. A sample does not establish an
uninspected item. Fix material shortcomings in scope before presentation, or
state the gap and its consequence. This checkpoint is not a complete audit, nor
does it require a new user approval when the work is already authorised.
Record the results in the brief's first-draft checkpoint table and run
`just primer-draft-check <brief> <source-revision> <source-path>` before calling
it complete. The command checks required records and the recorded source path
and hash against the current bytes and declared Git commit. Run it for the draft
being handed off, not to invalidate a historical checkpoint merely because the
source subsequently changed. The brief hash covers its UTF-8 bytes after removing
the entire first-draft checkpoint section, including its heading, up to the next
level-two heading or end of file. It cannot verify the underlying inspection or
prevent an agent from bypassing the command.
Before audit handoff, run `just check-primer-brief <brief>` on the completed
brief. This checks required metadata, revision syntax, route IDs and tiers,
and the contiguous concept matrix without needing an audit. It cannot verify
the teaching, the source revision or the review. The paired
`just check-primer-evidence <brief> <audit>` still requires the audit.
`just primer-audit` repeats the checkpoint check against the audited revision.
After substantive source or brief changes, renew the checkpoint for that
revision and retain earlier checkpoint evidence separately as history. Exact
unchanged legacy brief and source pairs listed in
`primer-draft-check-legacy.json` are exempt from the new table; changing either
requires the current checkpoint. This is a compatibility policy, not evidence
that legacy reviews were performed.
For an existing primer without a brief and audit, a substantial source change
requires adopting the current baseline under `legacy-primer-audit.md`. For a
bounded minor edit, a reviewed entry in `primer-minor-change-waivers.json` can
instead name the repository-relative `path`, exact `before_sha256` and
`after_sha256` source hashes, and a substantive `rationale` explaining why the
change is minor. The hashes bind the exception to the merge-base source and the
actual proposed bytes. The entry is reviewed with the change; the check cannot
judge the rationale or guarantee human review. Changes to unrelated files do
not require adoption when the source is unchanged.

Before judging the draft, independently inventory distinct material reader
actions and mechanisms from the whole available request and brief, including its
reader-facing outline, scope, case and matrix. Bind the inventory to their
revisions, map existing route and concept IDs and record what was read or left
unassessed. For each primary or alternative action, pose an unfamiliar challenge
and record actual enabling teaching, reader operation, answer and material limit,
or the gap and reader consequence, with a disposition. Seek disconfirming evidence; one example
clears only what it teaches. Reconcile section and route conclusions to every
item: unchecked material prevents a complete-coverage claim. Assess
reference-only detail within its stated boundary. Use existing narrative or
tables; this human judgement requires neither a new machine schema nor literal
word matching.

Before handing the draft to audit, compare every drafted `primary` and
`alternative` route with its brief and route-keyed worked-case trace. Follow the
reader-facing transitions from input to operation, intermediate reasoning,
result, interpretation, and limit. For a route without a continuous case,
compare the draft with its justified alternative teaching device and the
understanding promised in the brief. Record the source revision, draft
locators, findings, and decisions by `route_id` in the tracked brief.

An unsupported transition blocks audit handoff until the prose is expanded or
the route is explicitly narrowed or demoted. Record each scope reduction, its
reason, and its effect on the reader promise; update the brief and reader-facing
scope to match, preserving stable IDs. This qualitative checkpoint precedes and
does not replace the independent whole-document audit.

Calibration based on #398: a case's executable examples and checks pass, but
the draft jumps from input and operation to a result without explaining the
intermediate reasoning or how the reader should interpret it. The checkpoint
fails for that route: passing examples do not supply those transitions. Expand
the explanation or explicitly narrow or demote the route and record the effect
on the reader promise before audit handoff.

## 5. Run the post-draft audit

Repeat the [code readability review](#code-readability-review) independently
before the verdict. Investigate omitted stages and challenge claimed exceptions.

Before dispatching a formal review, prepare the [review declaration](agent-collaboration.md#primer-review-preflight)
and run `just primer-review-preflight <brief> <source-revision> <source-path> <record>`.
Include the result in the handoff. The formal check validates the brief and
first-draft record against the source commit. It also checks the post-draft
source revision, evidence and decisions for every primary and alternative
route. The reviewed planning revision may predate the current brief. Resolve
failures before dispatch and rerun after changes to the assignment or evidence.
Keep preliminary work and self-review explicitly labelled.

For a new agent, follow-up or reassignment, pass the final JSON line from
preflight as a file. Before starting formal work, the reviewer compares it
with the actual assignment and runs the following command using their own
name and actual scope. Supply a comma-separated list of route or concept IDs,
or quote `'*'` for the whole primer.

```text
just primer-review-verify <brief> <source-revision> <source-path> <binding.json> <reviewer> '<scope>'
```

Resolve a missing, stale or mismatched assignment before formal work. Repeat
the check when scope, reviewer, source, brief or disclosed authorship changes.
Keep earlier preliminary findings separate and test them independently before
relying on them. Copy the verified JSON into the tracked audit as specified
in the [audit template](templates/primer-audit.md). Include the current formal
reviewers by name and assign each reviewed concept to its actual reviewer.

The Git-backed audit checker revalidates the declaration, source revision,
full brief hash, checkpoints and author overlap. It matches each current
depth row to the named reviewer's whole-primer, route or concept scope.
For a universal numerical promise, follow the [numerical evidence procedure](primer-numerical-evidence-1074.md).
Register the promised languages by project, declare the inventory before the
first-draft checkpoint and name the formal reviewer responsible for the
entire inventory. The assignment check applies independently of the
content and release decisions. Exact brief and audit pairs on main at
`e84d21e` retain their historical status without a new declaration.

For retained evidence, cite the full commit containing the earlier brief
and audit in the current Git history. The earlier assignment must pass
against that commit's brief and cover its original reviewer and scope.
Only the exact historical pairs on main at `e84d21e` are exempt from the
assignment requirement. The checker compares the source revision, original
concept and audit rows, and the meaning of each column. It checks retained
reviewers against current authorship and current reviewers against the earlier
disclosures for the same source. Omitting a previously disclosed contribution
cannot establish independence. The current whole-primer
reviewer must also check changed dependencies, cases, examples, routes and
other evidence. Record the impact assessment and review affected work again.
Preserve the cited history through publication. A changed source revision
requires fresh assignments for the current rows. Use one complete depth
matrix under the Adversarial depth gate, with exactly the brief's route
and concept pairs. Keep any earlier findings in the review narrative.

These are declarations. The checks cannot establish identity, discover
undisclosed authorship, prove when a dispatch occurred or intercept a
command that was never invoked. The collaboration tools inspected for
#1077 (formal audit assignments) expose no mandatory dispatch gate.
The [historical CLI probe](codex-routing-hook.md) found that a missing
hook executable could allow a dispatch.

Compare the brief's reader promise and prerequisites with the request,
available established preferences and style guidance. Record contradictions,
unsupported assumptions and their reader consequences; respect explicit
audience overrides. Where relevant history is unavailable, record that limit
instead of claiming the promise matches it.

Create the tracked audit artefact from [the audit template](templates/primer-audit.md),
bind it to the exact source and brief revisions, use `- Audit schema: 2` and record source-read coverage, and review the complete source,
not just a sample. The [legacy registry](primer-audit-legacy.json) exempts only listed historical audit paths at their exact SHA-256; migrate an edited or renamed record instead of refreshing its hash. The checker fixes the allowed historical path and hash pairs independently of registry edits; a change to that code or policy still requires review and is not an adversarial security boundary. Recorded ranges are self-reported and do not prove comprehension. The whole-document pass checks the brief, coverage,
technical claims and calculations, source support, explanatory depth,
structure, examples, figures/tables/equations, limitations, outputs, and
residual uncertainty.

Review the actual source outline and rendered contents at the recorded source
revision, including every top-level section boundary and the heading hierarchy
within each section. If current rendered contents are unavailable, record that
inspection as not checked.
Record the purpose of each section, how its children serve that purpose, and
whether adjacent siblings belong together or mark a useful distinction. Judge
the structure as its own release gate, separately from teaching depth and
dependency order. Consider whether orientation or notation stands apart from
its useful context, a short section with a single child needs both levels, a
long unbroken case needs landmarks, or the hierarchy gives related material
appropriate balance. Compare plausible placements and their effects on the
reader; none of these patterns is automatically a defect. An unresolved
structural defect, unmet user-specified structural requirement, or incomplete
required examination blocks readiness; record unexamined material as not checked. When proposing a change, map current
sections to the proposed structure and account for the substantive coverage,
examples, figures, and published heading targets to be preserved or for any
deliberate scope change. A
decision to retain the structure is valid when the evidence supports it; do
not restructure to meet a heading or length quota.

For a process, system, or applied-method primer, the audit must complete the
teaching-case trace from input through construction, representation, useful
operation, interpretation, and limits. If that trace cannot be completed, the
content gate has a substantive finding regardless of build or smoke-test
results.
For consequential practical instructions, check the stated state before each
command and whether its result exposes the change being verified. Reproduce a
minimal safe fixture when feasible, or record the check as unperformed; command
success alone is not evidence that it checks the intended result.
For the central practical route, document each consequential input state,
operation, resulting state and what the next verification actually reveals.
Examine tracking, generated-output and persistence assumptions where relevant;
mark an unassessed transition not-checked.

Before the readiness decision, assess the document as a continuous reader
journey: whether major sections have sufficient development for their teaching
jobs, how their boundaries aid the promised reader, and whether the rendered
contents and opening satisfy explicit user requirements. Explain justified
short reference or orientation sections. A completed matrix does not substitute
for this integrated judgement.

For major synthesis, practice, or reference sections, assess the distinct
material reader outcomes promised by the brief rather than treating one easy
task as evidence for all of them. Locate the information and feedback needed
for each relevant decision or action, or explain why they are not promised.
Where the promise includes transfer to unfamiliar inputs, check for new inputs
and enough evidence to justify the decision, not only repetitions of worked
values. Trace representative multi-step solutions to judge whether intermediate
reasoning and feedback help a reader find and correct a consequential mistake.
Record unsupported transfer and its reader consequence; do not impose an
exercise quota.

A promised action to recognise a boundary and decide what information or
approach is needed next is assessed against the tier and scope of the route
that promises it. A specialist fitting route offered only for reference remains
non-blocking and does not require a full teaching spine solely for that role.
For a promised recognition action, try a concrete unfamiliar observation or
design: can the reader distinguish the relevant boundary from a plausible
neighbour and identify the information needed next? Cite the enabling passage
or record the missing link and reader consequence; naming a method is not
enough.

For each unresolved item, record its concrete risk or reader consequence,
what evidence would resolve it, who will decide it, and whether it blocks a
content, structural or release gate or is advisory. Reconcile existing
evidence first; select additional technical checks by risk and scope rather
than demanding exhaustive reproduction by default. Required unchecked work
blocks readiness; an optional unperformed check is a stated limitation, not
automatic failure. State the reasoned verdict, outstanding blockers and
stopping boundary instead of leaving an unexplained pending status.

Before reading a long source, inventory its line count and read in bounded,
contiguous, non-overlapping batches; verify that the recorded ranges have no
gaps. If a batch is truncated, split and reread it before moving on.
If a source read is truncated, continue in bounded, contiguous batches and
record inspected and unreviewed ranges. Do not mark the whole-document review
complete while gaps remain; if reading cannot continue, state the cause and
readiness consequence.

Sampling is complementary, not a substitute for reading. Choose representative
passages and output pages: an opening motivation, a formal or difficult
derivation, a worked example, a practical application, and pages containing
tables, code, figures, or equations. Record why each sample was chosen. A
sampling pass may reveal layout or local explanation failures that a global
grep cannot; it cannot establish whole-document coverage.

Do not convert the audit into a quality score, a fixed word count, or a heading
quota. Record findings, severity, evidence, disposition, and reviewer effort.
False positives and missed issues discovered during a pilot belong in the
audit notes so the procedure can improve without weakening the review standard.

The audit has a qualitative readiness gate: every primary and alternative route
and every core-concept matrix row must have exact locators for the explanation,
example or reader action, interpretation, and material limit or failure case.
Record the evidence revision, reviewer, status, finding, and scope decision in
each audit row. Use only `verified`, `gap`, `scope-reduced`, or `not-checked`;
`scope-reduced` requires a rationale. A `gap` or `not-checked` row on a primary
or alternative route blocks readiness. Missing evidence is a content finding,
not a suggestion to add a token paragraph. The remedy is to narrow or demote
the route, or to develop it properly; a passing build or smoke test cannot
override the gate. Mechanical validation may check row shape and completeness,
but human review must decide whether the prose genuinely teaches. After a
revision, individually inspect every retained or moved explanation, example
or action, interpretation, and limitation locator against its described
passage in the current source. Correct wrong mappings and mark evidence not
actually checked as `not-checked`, applying the route gate. Record this human
semantic check separately from mechanical locator reachability and historical
content review: a valid line or anchor does not establish meaning, and a
checked mapping does not itself repeat the content review. Do not add quotas.

## 6. Render and verify

Follow the exact build, lint, link, freshness, variant, Mermaid, and visual QA
routes in [CONTRIBUTING.md](../../CONTRIBUTING.md) and
[the review checklist](review-checklist.md). At minimum, record:

- the commands and container/runtime versions actually used;
- whether examples were executed, merely parsed, or left illustrative;
- HTML/PDF freshness and metadata results;
- representative visual pages and their pass/fail result;
- link and source checks, including known limitations or offline checks.

Use `just render-qa <primer-directory>` to collect the mechanical HTML/PDF
evidence and raster candidates in one ignored bundle. Treat its page choices as
sampling suggestions, open each generated PNG, and record the human result in
the report and PR; the command does not replace visual inspection.

Generated outputs are part of the deliverable. Never claim a render or example
was checked from the existence of a file alone.

## 7. Handoff and release

Use the [portable handoff template](agent-collaboration.md#portable-handoff-template)
when another harness or writer will continue. Include the issue and milestone,
branch and revision, dirty paths, owned files, decisions and evidence, exact
checks, remaining work, and blockers. Recheck live Git state at handoff; a
conversation is not durable project state.

The PR description should identify one primary issue, list related issues on
separate lines, state what this milestone completes, and name any remaining
work. Record required CI against the exact PR head observed: pending, failed,
unavailable, or passed. Do not predict a pass or carry a result across a new
head without a fresh check. If required CI is pending, release readiness is
`not-ready`; update the release evidence after it passes, without making a
tracked audit commit that would itself change the tested PR head. The tracked
audit records the `not-ready` decision at its dated checkpoint and identifies
pending CI. Once the final-head results are known, record the subsequent
`ready` or `not-ready` release decision, exact head and check results in the PR
or merge evidence. This later decision supersedes the earlier checkpoint for
release; it does not retroactively change what the tracked audit knew. Merge
only after the required checks and review evidence are available for the final
head.

### Preserve evidence-bound revisions at merge

The brief and audit name a source commit that the Git-backed audit must resolve.
Before merging, identify each source or companion revision that tracked evidence
requires and the destination's history. A squash creates a new commit and does
not retain the feature commits as ancestors. Check the planned squash against
the destination with `python3 -I maintenance/scripts/check/primer_audit.py
--repo-root . --project <primer-directory> --squash-base <destination-ref>`;
this guard checks the ancestry of source, script, numerical and retained
review commits against the destination. A normal audit pass without this option does not establish that
the commit will survive a squash. A shallow or incomplete history cannot prove
reachability; obtain the needed history or report the result unverified.

Choose a release path that preserves usable evidence:

- Use an ancestry-preserving merge when the reviewed commits must stay in the
  destination's history, then verify the required revisions are ancestors.
- If a squash is appropriate, reconcile the binding after merge to the
  reachable squash commit in a follow-up evidence change. Before carrying the
  judgement forward, compare the complete set of relevant reviewed artefacts,
  including source, required outputs and any evidence-bound companion files,
  byte for byte with that commit. Record the original revision, reviewer,
  checks, scope and comparison; update the required binding and matrix rows
  only for identical artefacts. A comparison is not a new review. If any
  relevant artefact differs, review the differences and affected evidence
  before deciding readiness. Do not refer to an audit commit's own future hash.

Before declaring the release complete, validate the resulting binding in a
fresh destination-only checkout with complete history and no object alternates
or lazy fetching of missing objects, then run the Git-backed audit checks. A
local orphan, a hosting service's ability to serve an unreferenced hash, or a
partial clone that lazily fetches it does not establish durable reachability.
Record the destination commit and actual verification result. A post-merge
reconciliation is outstanding work until its independent review and required
CI pass; do not describe the first merge as a fully reconciled release.

### Versioned first-draft subchecks

Exact brief and audit pairs at `3da972e` predate the M2 records. Their scripts
and manifest must still match that snapshot. Unchanged legacy checkpoint
exemptions continue under the existing registry. Neither exception credits a
readability review. Changed evidence must supply current records.

New and changed checkpoints use schema 2 and record every subcheck in the brief
template as checked or not-applicable, with evidence or a reason. Missing, gap
and not-checked subchecks block the checkpoint even if a category says checked.
The fixed previously reviewed v1 brief and source pairs still receive v1
validation; changes require schema 2. This checks recorded states and evidence,
not the truth or adequacy of the review, and cannot intercept a chat handoff.
For example, `checked | Diagram render remains uninspected` is not detected:
the human reviewer must classify uninspected work as `not-checked`.
