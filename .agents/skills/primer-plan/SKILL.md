---
name: primer-plan
description: Plan a new or substantially revised technical primer. Use when defining its audience, scope, dependency-led outline, examples, evidence plan, or unresolved decisions before drafting.
---

# Plan a primer

Resolve repository documents and recipes from the owning repository root;
resolve references bundled with this skill from the skill directory.

Use `maintenance/docs/primer-workflow-skills.md` for routing and the shared decision
checklist. Planning precedes drafting; stop at the agreed plan unless drafting
is authorised.

Read `maintenance/docs/primer-production-procedure.md`, `maintenance/docs/templates/primer-brief.md`,
`STYLE_GUIDE.md`, and the relevant task routes in `maintenance/docs/project-contract.md`.
Read the repository state before proposing edits: issue, branch, dirty paths,
existing source or companion documents, and build recipe.

Apply the production procedure's model routing when planning substantial
primer work. Recommend a strong reasoning capability at high effort for the
main primer session, and the highest available reasoning capability permitted
for the work, at high effort, for substantive teaching design. Use strong
reasoning for bounded substantive research and drafting, and efficient
capability for mechanical work. Resolve current model IDs under the user's
choices and active harness's model-selection rules. These recommendations
also apply when planning is the sole responsibility of the session.

Treat the project owner as the primary reader by default, unless the request
specifies another audience. Consult the current request, available established
preferences and repository guidance before defining the reader; do not ask
again about settled choices. Unless the request specifies otherwise, assume
general technical literacy, not domain expertise, in line with the style guide.
Derive and justify topic-specific
prerequisites from available evidence rather than inventing the owner's
knowledge. Record uncertain assumptions and ask focused questions when a
consequential decision cannot be resolved from that evidence. Honour an
explicitly different audience and record its basis.

When planning a forward test of revised guidance, calibrate against the current
revised primer and its tracked brief and audit at identified revisions. Before
testing, re-scope historical findings against those artefacts: distinguish gaps
that remain, findings already addressed, explicit scope reductions, and items
not checked. Retain stable route and concept IDs when relating the findings to
the current reader promise; do not treat an old finding as a current gap without
checking it.

Plan synthetic fixtures and realistic current-primer evidence separately.
Fixtures can exercise known cases and failure modes, but cannot by themselves
establish that the guidance works on the current primer. Record each test's
input, revision, intended observation, result, and limits. Primary and
alternative teaching gaps remain content blockers; plan the content gate and
release-readiness decision as separate judgements.

Create a tracked, revision-bound brief; an issue comment or ignored
`.scratch/` note is supporting material, not the release brief. Record the
brief revision and stable `route_id` and `concept_id` values; each concept row
must reference its `route_id`. Each route row
must use exactly one tier: `primary`, `alternative`, or `reference-only`.
Each concept row must cover reader action, mechanism/reasoning, significance,
teaching device, worked evidence, interpretation, limitations, downstream use,
and source plan. Define the reader, prerequisites, motivating problem,
exclusions, dependency-led route, qualitative depth, examples, cases, figures,
languages, evidence plan, and open decisions. Explain why the proposed
structure solves the reader's problem.

Plan Style Guide M2 review even for a single language. Map every intended
listing to its standalone script or explain its illustrative role. Choose a
change the reader can trace to a named result and an invariant. Plan an R
native pipe for a clear sequence on one object, Python names or a readable
method chain for decisions, and Julia expressions that expose relevant
dimensions and mutation. Preserve direct calls and teaching contrasts where
they serve the task. Before handoff, read each complete implementation
independently, including shared
scripts with several published stages. Check stage boundaries and whitespace,
comments explaining assumptions and units, named inputs and results, and
idiomatic data operations. Record concrete observations, revisions, decisions
and reasoned exceptions in the brief using the production procedure's M2
records. Keep execution and rendered presentation evidence separate.

For equivalent implementations in multiple languages, plan their HTML pairing
under Style Guide M9, with explicit language labels and all complete examples
available without JavaScript and in print/PDF. Include primer-specific rendered
and interaction checks in the evidence plan. Record other user-facing promises
and applicable repository style obligations so later review can verify the
actual artefacts, not just the intended source or build plan.

Set out the proposed reader-facing heading hierarchy in the tracked brief,
following the shared outline review in
`maintenance/docs/primer-production-procedure.md`. Explain the teaching purpose
of each parent and its children, the relationship between siblings, and the
reader need served by each top-level boundary. Record explicit decisions and
their reasons where material could instead be grouped or separated; distinguish
unresolved decisions that block planning readiness from optional refinements.

Treat coverage and explanatory quality as the primary planning criteria. Build a
coverage matrix for the topics a competent reader must understand and be able to
apply, then use the dependency-led route to determine the necessary depth. Word
count is an outcome of that coverage and depth: use a range only as a rough
planning estimate after the structure is established, never as an upper bound
that forces omissions or shallow treatment.

For substantial requested scope, use representative comparator passages and,
where useful, counts obtained by the same method as context for the desired depth.
Ask whether a representative teaching slice matches that depth before broad
drafting, using the request and established decisions. Discuss a consequential
unresolved mismatch with the user without creating a mandatory approval gate.
Do not require a fixed number of comparators, diagrams or words.

Classify every proposed route as primary, alternative, or reference-only before
drafting. A primary or alternative route needs a teaching spine: a motivating
problem, the organising model, at least one worked or executable application,
interpretation of its result, and a material failure mode or limit. A route that
cannot support that spine is too broad for the brief and must be narrowed,
demoted to reference material, or removed. Do not retain a route merely because
it is popular, technically interesting, or easy to list.

For a primer that teaches a process, system, or applied method, complete the
teaching-case contract in `maintenance/docs/templates/primer-case-contract.md` before
drafting. In the brief, key a continuous worked-case trace to each applicable
primary or alternative `route_id`. Follow the same case from input or
assumptions through transformation, intermediate representation, reader-facing
operation, interpretation, and failure or boundary; include correction and
re-evaluation when the failure can be addressed. Show what each stage hands to
the next, the planned evidence, and whether that stage is `executable`,
`illustrative`, or `reference-only`. Record measured evidence separately when
relevant; a measurement is not a stage mode. A fixture that begins as curated
final claims is not, by itself, an end-to-end case. A required stage marked
`reference-only` does not establish a worked teaching spine: expand that stage
or narrow or demote the route. If no coherent case is appropriate, record the
reason and identify the alternative teaching device that will carry the
explanation.

Balance optional branches against the main route before adding them. Name the
reader need each branch serves, the worked evidence it adds, and the material
it displaces or shortens; retain the primary route's complete teaching spine.
If the trade-off cannot be justified, narrow, demote, or remove the branch.
For every unresolved concept, record an explicit decision to expand it, narrow
or demote its route, or remove it, with the reason and effect on reader outcomes.
Preserve retired `route_id` and `concept_id` values in the decision record;
never reuse them for a different subject.

Map each core concept in the brief to the schema fields above and to an
appropriate teaching device such as a worked case, comparison, counterexample,
proof, or failure case. Include downstream use and the source plan even when
the concept is concise. Do not impose word or heading quotas, or use an example
quota as a proxy for this mapping.

Before drafting, review the matrix adversarially: ask what a reader would do to
demonstrate understanding of each concept, what evidence in the primer would
let them do it, and where the explanation could still be mistaken for a label or
catalogue entry. Check that every applicable taught route has a trace whose
stage outputs feed the next stage, whose modes and evidence are explicit, and
whose interpretation and failure or boundary are supported. Check the optional
branch trade-offs and resolve each concept decision against the intended reader
outcome. Record unresolved rows as blocking planning gaps. A green build plan,
fixture, or example manifest does not discharge a missing explanation.
The later audit must retain the same identifiers and bind its evidence to the
reviewed source revision; do not silently rename, merge, or omit rows.
Before judging a draft, independently inventory distinct material reader actions
and mechanisms from the whole available request and brief, including its
reader-facing outline, scope, case and matrix. Bind the inventory to their
revisions, map existing route and concept IDs and record what was read or left
unassessed. For each primary or alternative action, plan an unfamiliar challenge
and record the actual enabling teaching, reader operation, answer and material
limit, or the gap and reader consequence, with a disposition. Seek disconfirming evidence; one
example clears only the actions it teaches. Reconcile section and route
conclusions to every item; unchecked material cannot support a complete-coverage
claim. Assess reference-only detail within its stated boundary. Use existing
records, not a mandatory new schema or literal word matching.

After drafting and before handing the source to audit, compare each drafted
primary and alternative route with its brief and worked-case trace, keyed by
`route_id`. Follow the reader-facing transitions from input through operation,
intermediate reasoning, result, interpretation, and limit; use the planned
alternative teaching device where a continuous case does not apply. Record draft
locators, gaps, and decisions in the brief's post-draft checkpoint. A passing
example or fixture does not establish that the prose explains those transitions.
An unsupported transition blocks audit handoff until the explanation is expanded
or the route is explicitly narrowed or demoted. Record any scope reduction,
its rationale, and its effect on the reader promise; revise the brief and reader
facing scope accordingly, retaining stable IDs. This is a qualitative check,
not a substitute for the independent audit.
Before presenting a first draft, also apply the first-draft reader checkpoint in
the production procedure. Record observed evidence and unresolved limitations
in the brief; resolve material gaps within the agreed scope and keep issue
progress accurate. Run `just primer-draft-check <brief> <source-revision> <source-path>`
before calling the checkpoint complete; a passing record is not proof of review
quality. This checkpoint is not an independent audit or an approval gate.
Before formal review dispatch, follow the primer review preflight in
`maintenance/docs/agent-collaboration.md`. Record disclosed authorship, reviewer
scope and settings, then run `just primer-review-preflight <brief> <source-revision> <source-path> <record>`.
Before handoff, check the brief against the trace and scope acceptance fields
in `maintenance/docs/templates/primer-brief.md`, including the decision record for any
retired IDs. Once the audit exists, run
`just check-primer-evidence <brief> <audit>` for matrix structure and matching
IDs; this mechanical check does not judge the case's explanatory quality.

If delegation is useful, split bounded, disjoint questions by ownership. Give
each worker a concrete question, scope, stop condition, and requested evidence;
apply the production procedure's model routing from the outset, including the
highest available reasoning capability permitted for the work, at high effort,
for independent substantive content review. Record the recommended capability
and reasoning effort, why they fit, any escalation trigger, and requested
model settings where possible.
Record observed model and effort separately where observable, or mark them
unknown. State any routing limitation when the intended route is unavailable.
Do not ask workers to duplicate the same survey. Record decisions at a
checkpoint before drafting and close completed workers.

Do not create a document, publish, merge, or broaden scope merely because this
skill was invoked. The user or issue controls those decisions.
