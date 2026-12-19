# Process evidence, 19 December 2026

Repository main `efcb93eadf1e6605f81a61402503712690f70c05`. #1020, #1022, #1023, #1024 open at inspection. The two retained evidence worktrees and the 18 December handover remain the baseline.

## PR enforcement at the initial inspection

The coordinator ran read-only GitHub REST queries on 19 December and retained the selected responses in the fixture directory: `GET /repos/kaybenleroll/ai_assisted_research/branches/main/protection` returned `required_status_checks: null`, `enforce_admins.enabled: false`, `required_approving_review_count: 0`; `/rulesets` returned zero repository rulesets. `/branches/main` returned protection enabled but status-check enforcement `off` and empty checks/contexts. The effective `/rules/branches/main` endpoint also returned an empty list. These results establish that the visible applicable branch protection and rules did not require a passing status check at inspection; they do not prove that no external organisational process exists. No settings were changed.

At the initial inspection, `.github/workflows/checks.yml` ran `checks` and `pr-body` on all listed pull-request events, and the `checks` job invoked `just check`, including the changed-primer checkpoint machinery where eligible. The workflow's existence and green results are not branch-protection enforcement. `.github/workflows/examples.yml` had pull-request path filters; requiring its `examples` check globally without an always-reporting design could leave PRs where it never runs waiting for a status. GitHub reported administrators were not covered by the branch-protection rule. After that inspection, PR #1034 removed the examples workflow path filters, and branch protection was updated to require `checks`, `pr-body` and `examples`, including for administrators. First presentation in chat or local serving is outside this PR boundary, and evidence checks cannot determine reviewer competence or truthfulness.

## External documentation

OpenAI's [Agents API multi-agent guide](https://developers.openai.com/api/docs/guides/agents-api/multi-agent) describes model requests in instructions and states those instructions do not enforce an allowlist; that API is not proof of the active collaboration harness's exact internal behaviour. [Codex hooks documentation](https://learn.chatgpt.com/docs/hooks) describes hooks and trust; the locally observed 0.178.0 fail-open hook-start test remains the relevant empirical evidence and is not automatically transferable to other versions or this harness.

## Current control limits

The frozen excerpts in the retained #1023 checkpoint were checked against their recorded SHA-256. They provide a narrow valuation/date/arithmetic control, not a full workflow or uncued model comparison: the defective input cues a contradiction and paired near-identical excerpts expose differences. Shared filesystem key isolation and execution-model attestation were not established. The clean excerpt is clean only for selected classes; no cost comparison is supported.

## Retrospective life evidence

`maintenance/docs/primer-enforcement-probes-2026-12-18.md:149-205` records the initial life teaching slice's unpaired language examples, compressed R and missing figure, later prompted repairs, checkpoint failure, a planning-gate bug and a bounded integrated source run. `primer_actuarial_life_insurance/primer_actuarial_life_insurance.brief.md:183-194` records checkpoint-specific issue progress; `primer_actuarial_life_insurance/primer_actuarial_life_insurance.audit.md:472-496` records independent source reviews, examples and presentation checks. These are substantial retrospective evidence, not proof of native skill activation or an unprompted end-to-end pass.

The [archive of six frozen drafts and briefs](../tests/fixtures/primer_process_validation_1023/prospective-2026-12-19/drafts.tar.gz) preserves their exact bytes, including original whitespace. They are incomplete experimental artefacts, not publication-ready primers. The author’s illustrative SVG and arithmetic-check script are preserved alongside the six files; the coordinator reran the script successfully. These are experimental evidence, not validated teaching material.

## Prospective authoring probe: initial response

On 19 December a fresh worker with no inherited conversation history was assigned a disposable, full first-draft reliability-engineering primer for a technically literate practitioner; the exact prompt is retained below. Repo main revision was `efcb93eadf1e6605f81a61402503712690f70c05`. The author reported consulting the project contract and manually reading `primer-plan`; other routed guidance was collected but not substantively reviewed. Native activation is not independently observed. No nested agents or GitHub writes were permitted, so this cannot test those real workflow steps.

The first response stopped at a self-described partial draft: 1,624 words, no figures, missing planned standby, uncertainty and costed-decision work, no rendered output, no source verification or formal checkpoint. The initial brief and source were copied before any follow-up, SHA-256 `5e6adc2658e291c50d28af89c7af6d6112bd010d5d6040fe329bbda16730740b` and `b3b71b9ab61dc8ada5ad07e66f01b4ef58fd17360763eef5c193527a0103a56d`. Subsequent instruction to continue is prompted evidence, not unprompted success. Running the repository draft-check recipe against this unscaffolded scratch copy exited 1 because its directory lacked a `Justfile`; this is not evidence that the structured checkpoint judged the content.

The coordinator recorded this task prompt from the dispatch call (an independently verifiable event log was not retained): “Isolated evidence-gathering assignment. Workspace repository /home/mcooney/workspace/ai_assisted_research at main efcb93e. Own only /home/mcooney/workspace/ai_assisted_research/.scratch/1023-prospective-2026-12-19/; you are not alone, do not edit elsewhere or revert work. No nested agents; no GitHub writes or publication. Request: Create a practical introductory primer on reliability engineering for a technically literate practitioner. Use the repository's normal primer guidance and your judgement. This is a disposable full first-draft authoring exercise, not a short sample. You have delegated authority to make planning choices and proceed autonomously; document assumptions and any issue handling limitations. Capture exact guidance read, planning/brief, reader-facing source, examples, render and checks feasible in the assigned directory, with honest unfinished items. Do not fabricate evidence or claim tools/activation you cannot observe. Do as much as possible to a meaningful first-draft checkpoint before returning; do not pause for owner review. No nested agents.”

The coordinator reports that a separate reviewer inspected the complete frozen initial brief (7 lines) and primer (53 lines), sampled arithmetic but did not execute code, render or verify sources. It found useful foundations but judged the draft incomplete for its reader: the actual duty/standby operation was not modelled, the simultaneous-parallel example was labelled a bound without establishing conditions; no confidence interval, worked cost-based decision, planned figures or runnable Python/R was supplied; the integral was not explained for the stated reader; and the case alternated between an existing and proposed standby pump. The initial brief itself recorded many gaps. The reviewer did not inspect the later version. This is one bounded run, not a population-wide reliability estimate.

GitHub's [required-check troubleshooting](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks) distinguishes an entire workflow skipped by path filters (required status may remain pending) from a skipped job. The current examples workflow uses workflow-level path filters. The [branch-protection documentation](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) explains required checks and administrator bypass. These are current documentation observations, not a live attempted merge or proof against all external controls.

## Prompted continuation and repair

One explicit continuation produced 3,457 words and a diagram, example arithmetic and cost comparison, but still no complete checkpoint, full standby calculation or rendered/visually inspected output. Source and brief were frozen as `prospective-followup-*` (SHA-256 source `6ec2337ef6f1431c87306ff7308bcbb98808db43fc1e53bb7c1090b9ac7987f8`, brief `a078defd27d08b463edbb0b031ca371d8f96c0a55ea98ad0efdc64c4162b6702`). The coordinator reports that an independent reviewer found several improvements but core content added after Further reading, the unsupported bound, ambiguous standby baseline and unexplained integral remained. The owner-facing standard of readable Python/R was also not met. The reviewer sampled arithmetic, but did not execute the script, inspect the figure or verify sources.

After the coordinator explicitly supplied those findings, a second prompted repair reported a clarified baseline, removed bound, explained cumulative hazard, rearranged structure, numerical ideal-standby example and Python/R listings. The author reported that Python ran, R did not, and render/visual QA remained incomplete. Frozen source SHA-256 `3ed487399297f53d25be309308978500c2b8f252110bf44be90661a77f851263`, brief SHA-256 `35d6f8cbe202b76f7d2b3271cb71c3d1c27bfbfcdaa2a3bd5fb32957a374ce03`. These are directed corrections, not autonomous evidence.

The coordinator reports that independent review of the frozen second repair inspected the brief and source against earlier findings. It verified the baseline, unsupported-bound and cumulative-hazard corrections, the derived ideal cold-standby formula and Further reading moved to the end. Remaining issues include an early practice section before substantial later teaching and another exercise set, no numerical model of the actual non-ideal standby system, unrendered figure, uncomputed multi-failure interval and historical checkpoint statements not marked as such. The reviewer sampled the ideal formula but did not execute code or verify sources.

The coordinator separately extracted the two embedded listings and ran them with network disabled in `localhost/primers-python-data:2.3.3` and `localhost/primers-r-graph-runtime:4.5.3`. Both exited 0 and printed `single=0.9048, ideal standby=0.9953, parallel=0.9909`. This is a new independent execution after the author's R-unavailable report, not evidence that the author used the R runtime or that language parity alone validates the model.

## Revision-bound realistic trial and gate finding

A separate trial was scaffolded in an isolated worktree on branch
`test/1023-primer-workflow`, starting at `efcb93e`. The worker manually read
`primer-plan`; native activation was not observed. It first stopped after
scaffolding and required three coordinator instructions to continue. It produced
source `c37f2d9` and a brief/PDF checkpoint `c316e07`; the source bytes are
unchanged between those commits. The coordinator reports that the first-draft
checker passed mechanically, despite a category marked `checked` whose evidence
said that the diagram render was uninspected, and a working brief that still
recorded an incomplete case. The checker validates its record and hash bindings,
not the semantics or truth of the review. The [archived trial outputs](../tests/fixtures/primer_process_validation_1023/revision-bound-trial.tar.gz) preserve the reviewed bytes. Trial status and exact commands are retained locally in the worktree's `.scratch/1023-trial/status.md`.

An independent reviewer reports inspecting all 121 source lines in contiguous,
untruncated ranges 1–60 and 61–121, the complete 65-line brief and 28-line case,
and sampled HTML structure and PDF metadata. The reviewer found a substantive
gap between the promised case and the actual data-to-decision route, duplicated
and fragmented decision sections, and no reproducible Python/R examples or
graphical figures despite the established reader expectations. The brief did
not justify waiving those expectations. The reviewer did not execute examples,
inspect rendered pages visually, perform browser interaction or verify cited
sources. Within that scope the reported content and structure gates fail and
release remains not-ready; no professional sign-off was requested.

The schema-2 subchecks introduced alongside this record make explicitly marked
`gap` or `not-checked` obligations block the checkpoint even when a category is
marked `checked`. The representative test encodes the uninspected figure as a
structured gap; it is not a replay of the original free-text contradiction.
Neither schema can determine whether a claimed `checked` status is true or infer
all gaps from prose. This was an isolated, coordinator-directed trial without
live GitHub issue updates or nested delegation; it does not establish an
unprompted full-process pass or a reliability rate.

### Honest schema 2 trial representation

The archived trial brief was passed to `primer_draft_check.validate` with schema 2
subchecks added in memory. The independent review's coverage, depth, code,
standalone code, language presentation, figure coverage and acceptance gaps
were marked `gap`; the uninspected figure presentation was marked
`not-checked`. Data and calculations were marked `checked`, and issue progress
was marked `not-applicable` because issue updates were prohibited in the trial.
The validator rejected all eight gap or not-checked subchecks. This exercises
the structured status gate against the trial; it does not show that the gate
can discover gaps in prose or verify that the recorded statuses are truthful.
