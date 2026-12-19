# Primer process integration outcome for #1020

The owner directed completion of this issue after review of the observed
limits below. The implemented controls and recorded experiments improve the
supported repository workflow. They do not establish that an agent reliably
completes a first draft or review without intervention.

## Implemented boundaries

The retrospective and process improvements were integrated through
[PR #1032](https://github.com/kaybenleroll/ai_assisted_research/pull/1032).
Issue #1021 delivered the revision-bound draft gate: the checker binds the current source to its recorded hash and declared Git
revision, and verifies the recorded hash of the current substantive brief.
Audit schema 2 checks recorded source-read ranges and blocks a structural pass
when they are incomplete. These are checks on records, not proof that a person
or agent performed or understood the review.

[PR #1034](https://github.com/kaybenleroll/ai_assisted_research/pull/1034)
made the examples workflow report for every pull request. Branch protection
was then configured to require `checks`, `pr-body` and `examples`, including
for administrators. The required checks protect the supported pull-request
boundary; changed-file checks cannot discover an ignored untracked draft and
cannot intercept a first presentation in chat or local serving. They also
cannot determine whether a self-reported checked status is truthful.

[PR #1035](https://github.com/kaybenleroll/ai_assisted_research/pull/1035)
closed #1022 with an opt-in CLI routing hook. It checks requested dispatch
settings when invoked, but direct dispatch can bypass it and the tested CLI
allowed dispatch when a configured hook failed to start. Actual per-turn
model and effort remain unobserved, and the active collaboration harness is
not established to use that hook. No global default was changed.
[PR #1036](https://github.com/kaybenleroll/ai_assisted_research/pull/1036)
added more explicit checkpoint subchecks; gaps recorded in them block the
gate, but false checked statuses remain possible.

## Experiments and remaining limits

[PR #1038](https://github.com/kaybenleroll/ai_assisted_research/pull/1038)
preserved the first independent trial and controlled-review evidence.
The issue-tracked inventory exercise #1037 exposed incomplete first reviews,
content and code defects, and required directed continuations and corrections.
Its bounded content and structure review later passed after corrections;
its checkpoint remains incomplete. HTML tab, keyboard and no-JavaScript
interaction were not verified because the browser runtime was unavailable.
Native skill activation and independent execution identity were not observed.
Coordinator delegation was observed; autonomous delegation was not.

Full-size paired controls detected a seeded missing figure after continuation.
The baseline was clean for that asset defect, not certified free of every
other defect; the shared filesystem did not enforce reviewer blindness.
Issue #1023 records the end-to-end validation evidence and its remaining
limits. Issue #1024 records the separate matched model-comparison work; it
must not be treated as a prerequisite for the controls above or as proof of
model superiority. Neither a single trial nor a checker pass is a reliability
rate or a substitute for an independent substantive review.

Closing #1020 records the owner's acceptance of this implemented scope and
these explicit limits. It does not assert reliable unassisted normal use,
mandatory routing across harnesses, verified actual model selection, or a
mechanism that prevents every premature handoff.
