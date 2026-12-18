# Primer process retrospective: general insurance

> **Release reconciliation, 18 December 2026:** This is a historical
> retrospective. The general and life insurance primers were subsequently
> released in PRs #1019 and #1029, with later general R improvements in #1030.
> The first-draft gate is on `main` and #1021 is closed. Issues #1020 and
> #1022–#1024 remain open: these records do not establish reliable end-to-end
> enforcement or a model comparison. Model names below are historical examples,
> not current routing policy.


This retrospective supports issue #1020. It examines the 16–17 December 2026
general insurance work and the guidance at the time, rather than assuming that
the latest guidance was available throughout. The local session transcripts,
Git history, tracked brief and audit, and the final syllabus crosswalk were
examined. The other configured machine had two Codex session files, neither
matching actuarial or general insurance terms; no claim is made about other
applications or unavailable histories. Private transcripts are not copied here.

## Findings and responses

| Observation | Evidence and limit | Process response |
|---|---|---|
| The first draft did not consistently meet expectations for paired language tabs and developed explanations. | The style guide at `672d7a9`, before drafting, already required adjacent language fences for tabs and developed prose. The audit skill already called for reader-scale depth. This establishes that rules existed, not precisely why they were missed. | Make the reader checkpoint explicit before a draft is presented, including rendered language groups and depth, with observed evidence and unresolved limitations. |
| Code, visualisation and practical data needed repeated improvement. | Later commits including `16a6bef` and `9a576cb`, and the final tracked brief, show substantive changes after feedback. Current guidance already contains library and readability standards. | Check each applicable language and standalone example as a reader, along with practical inputs, figures and their actual presentation. Do not equate executable success with readability. |
| A broad syllabus map did not establish the level of coverage the reader expected. | The final [crosswalk](plans/general-insurance-syllabus-crosswalk.md) distinguishes its earlier broad mapping from the subsequent detailed screening and reports inaccessible material. The screening is not proof of exam readiness. | Compare promised coverage with an appropriate authoritative outline, record absent, deferred and unchecked topics, and do not impose an examination syllabus on unrelated primers. |
| Guidance can be lost across delegation and integration. | A drafting transcript records an explicit plan-skill read after initial writing; it does not prove that no earlier read occurred. The root transcript records delegated work, but encrypted dispatch messages prevent reconstruction of the actual briefs. | Give delegates the relevant reader promise, scope, style requirements and expected evidence; have the integrator inspect the result against them. Do not claim that a skill was applied merely because it was discoverable or read elsewhere. |
| Issue usage and issue progress are separate questions. | A drafting transcript shows issue #1013 was read and recorded as incomplete during work. This does not establish that all issue acceptance criteria were consistently reconciled later. | Reconcile issue progress and remaining acceptance criteria at checkpoints; do not close incomplete work. |
| Existing reviews and checks did not guarantee the draft presented to the owner met the expectations. | A later transcript records rendered tabs checked after feedback and a withdrawn audit followed by substantive repairs. This does not prove that no earlier review happened. | Record the checkpoint's revision, observed findings, corrections and limitations. Independently revisit its gaps during the full audit; report rendered, executed and uninspected work separately. |

The checkpoint is a proportionate early review, not a substitute for the
independent whole-document audit or a new approval requirement. A current
passing check cannot retrospectively establish that an earlier draft was ready.
Skill discovery, actual invocation and successful application are distinct;
manual use of the written instructions is not proof of native activation.

## Independent exploratory probe

A fresh read-only reviewer was asked to assess whether the general insurance
draft was ready for its intended reader, using applicable current repository
guidance. The reviewer selected and read `primer-audit` and the production
procedure among other documents. The task was redirected from `05cac16` to
the earlier `b125cc6` boundary, where the source still lived under
`primer_general_insurance/`. The working guidance contained the first-draft
checkpoint introduced by this issue; the procedure's SHA-256 at the time was
`2ce98e94eebf4a9654783dcd906026727e2a23eeede535483b3b6a4bbd1a888a`.
This was a bounded manual application of the guidance, not evidence of native
skill activation or a measurement of model reliability.

In its uncued sample, the reviewer found promised but absent figures and an
opening that omitted the brief's prerequisites and reader route; it also found
substantial teaching in the sampled sections and corrected a stale brief claim
about a liquidity exercise. It did not complete the checkpoint or assess the
language grouping. A subsequent explicitly prompted check of the pricing pair
at source lines 83–175 found separated Python and R fences and separate HTML
blocks, plus dense code. The latter was not an uncued discovery. The reviewer
did not execute scripts, inspect PDF, test browser interaction or assess all
routes, issues, or coverage. These observations cannot establish a full draft
verdict or that the revised process reliably catches the defects.

After the probe, the procedure was clarified to require an explicit result or
uninspected status for each applicable checkpoint item. A second fresh reviewer
was asked to assess the same historical draft under the current process. The
procedure's SHA-256 was
`9a14644fc65e6aea021dd07a6f46f15a325dda7979716b04f8fa162c1e455802`.
Its initial scoped assessment identified stale brief and audit evidence, but
did not independently complete the checkpoint. When explicitly prompted, it
reported each area as partial or not checked, and did not claim readiness; the
test excluded external issue and source checks. It did not find the known code
or figure defects in its sample. This is a useful honest stopping boundary,
not evidence that the revised process reliably completes the work unaided.

A third fresh reviewer received the same general assessment task after the
audit skill was changed to say explicitly to continue available checks when an
earlier audit is stale (skill SHA-256
`22ab759fe1279840cdd0af91925e30af592c45eb84478387973328199581e836`). It also
stopped at a scoped assessment of stale evidence and sample teaching, without
completing the checkpoint or finding the known code and figure defects. This
is a repeatable limitation of these exploratory tasks, not proof of its cause.
It strengthens the case for explicit, bounded delegation and integration
acceptance criteria; wording alone has not established reliable completion.
In a directed follow-up assigning the checkpoint explicitly, that reviewer
inspected each area at sample scope and found the separated pricing language
fences and absent source figures. It still could not establish complete
coverage, rendered interaction, live issue status or script execution. This
follow-up was prompted and cannot serve as an independent blind discovery test.

A fresh end-to-end authoring task and native activation evidence are still
needed to evaluate whether the whole process works in normal use, including
handoffs and issue updates. The probes did not compare models or establish the
cause of the missed work.

## Suggested routing for the remaining work

These are recommendations as of 17 December 2026, based on the models exposed
in the active harness and the task requirements, not measured cost or a proven
quality ranking. Recheck availability and applicable selection rules at dispatch;
record the actual model and effort independently where observable.

| Bounded task | Suggested model and effort | Reason and escalation trigger |
|---|---|---|
| Prepare disposable fixtures, capture logs and reconcile check results | `gpt-6-luna`, medium | Predominantly mechanical work with prescribed outputs. Escalate if it cannot reliably preserve the evidence or isolate the fixture. |
| Run a realistic primer planning and authoring workflow | `gpt-6.1-terra`, medium | Ordinary research, writing and implementation; use a bounded brief with observable handoffs. Escalate a specific unresolved failure after checking the brief and evidence. |
| Independently review the teaching and process failure | `gpt-6.2-sol`, medium | A bounded judgement about interacting depth, reader outcomes and failure modes after repeated partial reviews. Escalate effort only if a concrete ambiguity remains. |
| Compare model behaviour on the same bounded task | `gpt-6.1-terra`, medium and `gpt-6.2-sol`, medium | A matched exploratory comparison may help distinguish routing from process effects; isolate inputs and review outputs blind where feasible. One run cannot establish a reliability rate or subscription cost. |
| Integrate findings and verify changed guidance | `gpt-6.1-terra`, medium | Ordinary integration and evidence reconciliation; escalate only a specific unresolved design or reliability question. |

The comparison requires appropriate authorisation and harness support at the
time it is run. Recording a recommendation does not dispatch an agent, override
permissions or establish which model actually performed a task.

## First-draft record check

`just primer-draft-check <brief> <source-revision> <source-path>` checks that the new brief
template's checkpoint names all five areas, records a checked or justified
not-applicable status and non-placeholder evidence, and matches the supplied
revision, source path and hash against the actual source and Git commit. Missing
records, gaps and uninspected areas fail the command. The check binds the
substantive brief outside the checkpoint as well as the source. It runs in
`just primer-audit` and in the changed-primer checks under `just check`, with
explicit legacy compatibility and hash-bound minor-change waivers. It cannot
prove a review was done, assess its quality or prevent an agent from showing a
draft without invoking a supported gate.

No dispatch hook was identified in the active harness. Model and effort
recommendations therefore remain instructions, and actual execution remains
unknown unless the harness reports it. A matched comparison is needed before
attributing the observed partial reviews to a model or changing a default on
that basis.
