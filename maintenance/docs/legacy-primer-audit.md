# Formal audit evidence for legacy primers

This procedure applies when a formal audit is needed for an existing primer
without a tracked brief. It does not require a new audit simply because the
primer is old or has been retrospectively reviewed. The revision-bound contract
and all content, structural and release gates remain in force.

## Decide when to use it

A new or substantially revised primer needs a tracked brief and audit under the
[project contract](project-contract.md). A proposed publication or release
that claims formal readiness also needs the applicable complete audit and release
checks. Identify the affected primer and issue at the time of that work; do not
turn a retrospective inventory into a blanket queue of publication audits. A
small correction does not automatically make the whole primer a substantial
revision, but its issue and release requirements still determine the necessary
review and output checks. A retrospective review remains valid evidence for
its recorded revision and scope, even when it did not produce formal evidence.

## Establish a current baseline

1. Record the source, outputs, example and existing evidence paths, their exact
   revisions, the work or release trigger, and the decision owner. Inspect the
   relevant issue and reconcile prior review findings and unperformed checks
   against the current artefacts. Preserve existing route and concept IDs.
2. If no brief exists, create a tracked brief using the
   [brief template](templates/primer-brief.md). Label it a **current baseline**,
   with its author, date, source revision, evidence and decision owner; never
   present it as a recovered or historically agreed brief. Distinguish source
   statements, issue requirements, inferred reader outcomes and new scope
   decisions. Cite the source or issue for each inferred outcome and proposed
   tier. Do not assign a weaker tier solely to make a review pass.
3. The responsible decision owner adopts the current reader promise, route tiers,
   concepts and scope before they become audit criteria. The owner may be an
   implementing agent acting within delegated authority. Record the decision,
   date, authority and rationale in the tracked brief, including unresolved
   conflicts and their effect on the reader. Distinguish an adopted current
   decision from an inferred historical requirement or a decision personally
   approved by the user. If authority or scope is
   unresolved, stop the formal readiness decision as `not-ready`; retain the
   incomplete evidence and identify the owner and next decision. For a
   substantive revision, establish the planned scope before drafting.
4. Populate the usual brief fields and trace, preserving existing IDs and
   assigning stable IDs only where absent. If source evidence is missing, record
   the missing evidence and intended decision; do not fabricate a teaching
   device or treat an unexamined passage as a fulfilled promise. Explicitly
   narrow or demote scope only with a rationale, its effect on the reader and
   an updated reader-facing promise where applicable.

## Audit and carry evidence forward

Create a tracked [audit](templates/primer-audit.md), bound to the exact source
and adopted brief revisions, and perform the full
[post-draft procedure](primer-production-procedure.md#5-run-the-post-draft-audit).
Map all stable IDs and retain `gap` or `not-checked` where evidence or review
is incomplete. Primary and alternative gaps or unreviewed rows block readiness;
reference-only handling remains as specified by the contract. Do not fill
locators or mark a row verified merely to satisfy the checker. A schema check
cannot establish content quality.

Reconcile each relevant retrospective finding by source location and revision:
record its original method and scope, what changed, current judgement and
whether the evidence remains applicable. Record new review and execution
separately. A complete source read, sample, clean build, or issue closure does
not itself establish the route matrix or publication readiness. Carry forward
unresolved defects and unperformed checks with their owner, consequence and
gate. Follow the normal revision-triggered second audit before carrying a
readiness decision across subsequent changes.

## Real-evidence process probe: Linux and Git

On 5 December 2026, repository revision
`0f9ad4adf982fbae184bd048ffd59ffd3c599dff`, the
[retrospective review](https://github.com/kaybenleroll/ai_assisted_research/issues/718)
records a complete source read at that revision, source last-touch
`db58ebbd71d3a04800c29d1f0f6ad2a2e7887e31`, selected checks and output
samples. It explicitly does not claim formal readiness. No tracked brief or
audit was found in the primer directory at this revision. The source orientation
at lines 5–19 describes diagnosis and recovery and names the intended audience;
it is evidence for a *proposed* reader outcome, not a historically approved
brief or route tier.

[Issue #740](https://github.com/kaybenleroll/ai_assisted_research/issues/740)
requires a corrected failure-path example, independent review and regenerated
outputs. Its scope is a targeted correction; whether a broader substantive
revision or formal release is proposed is a separate decision. If so, the
responsible decision owner must adopt a current baseline before the full formal audit. The
review's pipeline finding is a known gap at source lines 156–175; the reported
fixture is historical evidence, not proof of a corrected route. Other linked
findings and unperformed checks remain in #718. No route tier, concept ID,
maintainer approval, complete formal audit or readiness decision is invented by
this probe. It exercises identification, evidence classification and the stop
boundary on an actual primer; it does not demonstrate completion of the full
workflow or establish that a future audit will pass.

### Bounded route and checker probe

The following is a provisional single-route exercise, not an adopted brief or a
whole-document audit. A proposed primary diagnosis route follows from the
orientation at lines 9 and 21–27 and the pipeline case at 119–175. Its proposed
reader action is to diagnose a failed pipeline, distinguish failure from a
valid no-match and verify a usable report. The tier is a reviewer proposal;
no decision owner had adopted it at this probe stage. No previously agreed route or concept ID is
known. The example labels `proposed-pipeline` and `proposed-input-failure`
below are disposable probe identifiers, not newly assigned durable IDs.

| Transition | Current evidence at the reviewed revision | Provisional judgement |
|---|---|---|
| Missing input to observed failure | Lines 122–150 show a masked failure and `pipefail`; #718 reports an isolated Bash reproduction. | Historical execution is scoped to the recorded fixture; no new execution is claimed here. |
| Readability check to interpreted report | Lines 156–175 say the check distinguishes missing input from no-match and then unconditionally displays the report. #718 reports both return status 1 and a stale report can be displayed. | `gap`: a reader cannot distinguish those states from the status and may consume old output. #740 owns the correction. |
| Corrected report to safe publication | Lines 174–175 describe validating a temporary output; the shown command does not implement that sequence. | `not-checked` as an executed correction; #740 requires the four paths to be tested. |

A disposable structural-check fixture combined the test matrices in
`maintenance/tests/test_primer_evidence.py` with the reviewed source revision,
these provisional IDs and the locators above. Calling `validate` from
`maintenance/scripts/check/primer_evidence.py` rejected `ready` with a primary
`gap`, accepted the same row with `not-ready`, and rejected `ready` with a
primary `not-checked` row. This is a hybrid fixture informed by real evidence,
not a tracked brief, Git-backed locator check, semantic locator review, full
`just primer-audit` run, or evidence that the whole workflow succeeds. Its
acceptance of `not-ready` checks schema shape only.

The exercise reaches an explicit stop: choose whether #740 remains a targeted
correction or belongs to a substantive revision or formal release. For the
latter, the responsible decision owner must adopt the complete current baseline
and the reviewer must complete the remaining routes, human review and release checks. The known
pipeline gap remains blocking if the proposed primary route is adopted; no
readiness verdict for the primer follows from this partial probe. A future
end-to-end application is still needed to test the complete process.

### Tracked not-ready application

The process was subsequently applied to the same actual source revision using
[the current baseline](../../primer_linux_git_workflows/primer_linux_git_workflows.brief.md)
and [initial audit](../../primer_linux_git_workflows/primer_linux_git_workflows.audit.md).
The implementing agent adopted a provisional pilot baseline under delegated
authority. The user authorised the work but did not personally adopt its detailed
scope. This is the adopted current baseline for the pilot, not a historical
agreement. The audit carries the known gaps and marks unreviewed
primary routes and structural work as blocking. Both the structural evidence
checker and Git-backed revision and locator checker passed on these artefacts;
their checks establish neither locator meaning nor teaching quality. This is
an end-to-end application to an honest **not-ready** decision, including the
stop and follow-up work. It does not validate a complete human audit or a
ready-state decision. A future complete application must review the source and
all reader paths against the adopted current baseline and revisit the result after
corrections.

A further check used the tracked pilot brief and audit at repository base
`0f9ad4adf982fbae184bd048ffd59ffd3c599dff`. The structural evidence and
Git-backed revision and locator checks passed with the audit's `not-ready`
decision. In a disposable copy of that audit, changing only the readiness
metadata to `ready` caused the structural checker to reject all three primary
`gap` rows and all five primary `not-checked` rows. The tracked decision was not
changed. This exercises the blocking rule on the actual pilot rows, not their
semantic validity or a successful ready-state audit.

A separate disposable Bash fixture repeated the source's readability-check and
pipeline control flow with `pipefail`. With no `events.log` and `report.txt`
containing `OLD REPORT`, it returned status 1 and displayed that old report.
With a readable file containing only `WAIT: two`, it also returned status 1 and
left an empty report. This confirms the reported failure in that fixture at the
reviewed source revision; it does not test a correction or the other routes.
Neither check substitutes for the remaining human audit.

### Complete qualitative application after #829

A separate Codex AI reviewer reapplied the procedure to Linux/Git source and
published outputs at `de28562dd6c3f33814ce3e23f1bcbb71bbd921b2`, using the
adopted current baseline and all eight stable concepts. The tracked
[brief](../../primer_linux_git_workflows/primer_linux_git_workflows.brief.md)
and [audit](../../primer_linux_git_workflows/primer_linux_git_workflows.audit.md)
record the complete source read, reader paths, individual semantic locator
checks, section depth and contents review, plus the execution and output limits.
The baseline remains a current delegated decision, not a recovered historical
agreement. The reviewer is identified as AI; the qualitative judgements are
not attributed to a human.

The #829 correction resolves the previously identified missing-input and
worktree-versus-bundle gaps in the reviewed passages. A disposable four-case
pipeline test covered matching and non-matching input, a missing input with an
existing report, and sorting failure. The default force-with-lease warning still
omits the background-fetch condition (#742). The content gate fails and the
primer remains **not-ready**; the structural assessment passes. This tests the
complete qualitative process and its blocking outcome on current evidence, not
a ready-state release or exhaustive execution of every command. Correction
of #742 and the revision-triggered re-audit belong to the primer's subsequent
work, not this process issue.
