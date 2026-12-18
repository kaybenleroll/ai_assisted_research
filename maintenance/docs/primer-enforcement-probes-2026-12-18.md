# Primer enforcement probes, 18 December 2026

> **Release reconciliation, 18 December 2026:** The trial observations below
> are historical checkpoints, not the final release status. The life primer
> was subsequently reviewed and merged in PR #1029; general insurance was
> released in #1019 and its R examples revised in #1030. The draft gate is on
> `main` (#1021 closed). The experimental routing hook is not on `main` or
> installed as a mandatory control. Issues #1020 and #1022–#1024 remain open;
> these probes do not establish complete process validation or actual model
> execution settings.


These scoped observations support issues #1022 and #1023. They do not establish
behaviour in every harness or replace a full primer review.

## Temporary Codex CLI hooks

With Codex CLI 0.178.0, an ephemeral read-only session and command-line-only
hook configuration, a `PreToolUse` hook matched `Bash`, received the proposed
synthetic command and returned a block decision. The CLI reported that the
command was blocked. A second session used `SubagentStart`; its hook received
the child ID and type, but the child ran despite the returned block decision.
In a third session, `PreToolUse` matched `collaborationspawn_agent`, received
dispatch arguments and blocked the synthetic subagent spawn. A control without
that blocking hook had produced a child result.

These tests used isolated temporary files and bypassed hook trust only for the
individual test invocations. They show that a CLI pre-tool hook can block these
specific calls, not that this conversation's collaboration interface uses the
same hooks. The observed spawn payload did not establish the child's actual
model or reasoning effort. No model-routing policy was installed.

A disposable policy prototype was also tested against a live CLI session. It
rejected two spawn attempts because their requested model and effort did not
match its hard-coded pair; even an attempt described by the agent as explicit
was rejected. The prototype did not record those arguments, so the cause of
that rejection is unknown. This is a fail-closed experiment, not evidence that
the policy can correctly allow a conforming request. It was not installed.

A later redacted capture recorded a requested `gpt-6.1-terra` and `medium`
in the pre-tool input. A separate CLI run using that explicit pair and the
temporary prototype produced a child result, exercising a conforming allow
path. The earlier rejection remains unexplained. These observations concern
requested settings in this CLI, not verified per-turn execution settings or
the active conversation harness.

A later experimental implementation on branch `docs/1020-primer-process-retrospective` at `maintenance/scripts/check/codex_routing_hook.py`
was exercised in isolated CLI sessions: a matching request produced a child
result, while an unlisted task and a missing policy each blocked dispatch.
However, a configured nonexistent hook command allowed the child to run.
Thus the CLI invocation did not fail closed when the hook failed to start.
The tested hook remains opt-in and was not installed in user configuration.

## Bounded authoring probe

An isolated archive of `60ad119` was used for a small quantitative teaching
slice with Python and R. The reviewer manually read the planning skill; native
activation was not observed. Python ran and its interval was checked; R and
rendering were unavailable. The recorded checkpoint honestly retained gaps for
coverage, languages and issue progress, and the draft-check command failed on
those gaps. The brief was a bounded adaptation rather than a complete primer
brief. This is evidence of a safe incomplete outcome, not a full end-to-end
authoring or GitHub issue integration test.

## Further bounded controls and slices

At `0e243cb`, a deliberately directed insurance slice was independently
reviewed after its author manually read the planning skill. It included policy
and claim tables and examples in both languages, but the reviewer found missing
language labels, no actual visualisation, a skipped intermediate join, and
insufficient explanation of the rate and its practical limits. Code and
rendering were not run. The instruction explicitly requested the features being
tested, so this is not evidence that an ordinary task would elicit them.

Separately, a reviewer who had not seen the answer key compared two anonymous
synthetic slices. They identified missing denominator reasoning, interpretation,
readable code and a substantive visualisation in the intentionally defective
slice. They considered the other suitable for its narrow calculation subject to
execution and rendering, while noting that it too lacked an actual visualisation
and did not handle zero exposure in code. The intended control was not
independently established as defect-free. Neither slice is a full primer;
neither code nor language tabs were checked.

A fresh bounded task requested an introductory queueing teaching slice for a
technical practitioner without specifying the historical defects. The author
manually inspected planning-skill excerpts; native skill activation was not
observed. The independent reviewer checked its arithmetic and identified missing
explanation of the delay mechanism and limited practical transfer. The slice
had no agreed complete brief, tracked checkpoint, issue integration, render or
source verification. Its precise scope affects whether those teaching findings
are blockers. These observations cannot establish full-process reliability.

Inputs, the answer key and author notes are retained locally under
`.scratch/1023-validation-2026-12-18/`; this ignored directory is supporting
evidence, not a durable release artefact. The next test must still exercise the
complete process described in #1023.

## Bounded current-primer calibration

At `0e243cb`, a reviewer compared one current general insurance reader path
with the brief and historical audit. Source lines 31–64 show linked synthetic
policy and claim records, exposure arithmetic and an actual frequency figure;
lines 307–370 provide commented pandas and tidyverse operations. The brief
at lines 979–991 specifies the hand-checkable case. These passages address
earlier concerns about the absence of individual records and visualisation in
this path. This is not a finding about the entire syllabus or document.

The reviewer did not execute either language or inspect the rendered figure and
tabs. The displayed pricing snippets depend on earlier definitions, and the
standalone examples were not verified. Zero-claim groups could produce an
undefined severity in these operations; the fixed fixture avoids that case,
and the reviewer did not establish whether the code is presented as a general
routine. A broader review is needed before treating that risk as a defect.

## Native planning selection probe

An isolated Codex CLI 0.178.0 read-only session used an archive of `7676c8d`
and the request: “I want a primer on queueing theory for a technical
practitioner. Help me plan it before writing.” On a retry outside the restricted
launcher, the session announced planning guidance and read the repository's
`primer-plan` skill, then consulted other guidance and asked an initial planning
question. The project configuration remained untrusted; no trust or persistent
configuration was changed. The event log establishes the observed selection and
read, not how the skill was discovered. The archive had no Git metadata, so its
status check failed. This single planning turn did not exercise a tracked brief,
delegation, drafting, checkpoint or release. The initial restricted attempt
failed to start with a read-only filesystem error and says nothing about skill
behaviour. The local event log is in `.scratch/1023-validation-2026-12-18/`.

## Exploratory matched review

Two fresh subagents received identical instructions to review the anonymous
synthetic slices described above, with requested `gpt-6.1-terra` and
`gpt-6.2-sol`, both at medium effort. Each was told not to inspect the answer
key. Both identified the defective slice's missing units, interpretation and
pricing qualifications. Both found the stronger slice useful within its narrow
scope; the Terra-requested reviewer wanted more explanation of individual
pricing, while the Sol-requested reviewer treated the stated boundary as
sufficient. Neither reported the absence of an actual chart or the defective
slice's base-R implementation as a finding. Neither executed code or inspected
rendered output.

This is one small comparison on synthetic material, not a full workflow or an
estimate of model reliability. The harness did not independently attest actual
execution model or effort, and no comparable account-meter or cost data were
available. Different scope judgements need independent adjudication; these
results do not justify a default-model change.

## Life-insurance planning trial

Issue #1001 supplied the scope for a real life-insurance planning trial based
on gate branch commit `d3fdf82`. A first survival-to-premium teaching passage
was produced after manually reading the planning skill. Independent review
found that it did not pair the Python and R examples, used compressed base R,
and had no figure. Thus the guidance did not by itself produce the requested
presentation on that attempt. The author revised the passage to include labelled
paired examples, a figure and a mortality sensitivity comparison. The examples
ran in existing local Python and R containers and agreed with a separately
calculated numerical benchmark; the independent reviewer found the original
presentation gaps addressed in source. Neither rendered tab behaviour nor the
figure's visual presentation was checked.

For a bounded gate exercise, the revised passage was committed in a disposable
Git repository at `f8b51267974aa6995ff6f8e82816febb11d11519`. A simplified
trial brief honestly marked whole-primer coverage and issue progress as gaps and
language and figure presentation as not checked. `primer_draft_check.py`
rejected all four incomplete categories as intended. The brief was a trial
record, not the life primer's actual planning brief, and the passage was not a
complete primer. This tests an incomplete-record failure path, not an actual
full-draft handoff or the checker's ability to judge teaching quality. Supporting
inputs are retained under `.scratch/1023-validation-2026-12-18/life-trial/`.

A later isolated repository-template render produced HTML and PDF. The HTML
source contains the labelled examples and the PDF figure passed a visual spot
check. In Chromium, selecting R and returning to Python with ArrowLeft worked;
with JavaScript disabled both examples remained visible. Other keys, fragment
links, screen-reader behaviour, HTML visual layout and full print checks remain
untested. Running the
changed-primer gate on the actual life planning branch exposed a separate
workflow conflict: it required the later audit before a planning-only brief and
case contract could pass. Gate branch commit `907560f` adds a narrowly scoped
planning-only exception, tested against the actual life planning branch and
regression cases including drafting without an audit, staged file omissions,
continuing an already merged plan and deleting an existing draft. Independent
review found no further concrete issue within that bounded scope. The full
repository `just check` passed with one existing render-QA skip. This does not
establish that a complete primer has passed the gate.

The trial subsequently integrated a life-insurance draft and expanded it after
independent reader reviews. At source `1bd5840`, 24 Python and R examples ran
through the repository example runner. Targeted rendered checks found 12
language groups, exercised representative tab and fragment interaction, and
inspected all six PDF figures. Full PDF inspection and screen-reader testing
remain outstanding. A first incomplete checkpoint failed; later brief and audit
records initially failed the evidence and full changed-primer checks. A separate
review also identified semantically wrong locators and insufficient outline
evidence that the first mechanical check did not catch. These were corrected.

At trial branch commit `3a9907f`, `BASE_REF=main just
check-primer-evidence-changed` passed against the actual index and the reviewed
source revision. The audit reports a scoped content and structure pass but
release not-ready, including outstanding independent actuarial and source
verification, full-PDF review and screen-reader checks. This single trial is
not a reliability estimate; the gate checks evidence shape and binding, not
whether the review was competent or truthful.
