---
name: primer-handoff
description: Prepare an evidence-backed handoff or release note for primer work. Use when another harness, agent, or session will continue, review, or release the work.
---

# Handoff or release

Resolve repository documents and recipes from the owning repository root;
resolve references bundled with this skill from the skill directory.

Use `maintenance/docs/primer-workflow-skills.md` for routing and the shared decision
checklist. A handoff can occur at any bounded stage; it does not itself
authorise repair or release.

Read `maintenance/docs/agent-collaboration.md`, `maintenance/docs/primer-production-procedure.md`, and
the project contract. Recheck live Git state immediately before writing the
handoff. Use the portable template and include objective/issue, branch and
revision, dirty paths, scope and exclusions, decisions and evidence, changed
paths, exact validation results, remaining work, and blockers. Consume the
tracked brief and tracked audit, preserving their stable `route_id` and
`concept_id` values and recording the evidence revision and reviewer. Confirm
that the audit covers every brief row, uses only `verified`, `gap`,
`scope-reduced`, or `not-checked`, and gives a rationale for every
`scope-reduced` row.

Treat `gap` or `not-checked` on a primary or alternative route as a blocker.
Do not pass the content gate while such a row remains unresolved. A
reference-only route may remain outside the teaching spine when the brief says
so explicitly. Mechanical validation may establish shape and completeness, but
the handoff must report the human judgement that the evidence genuinely
teaches; render QA cannot supply that judgement or approve content depth.

Report separate content-gate and release-readiness decisions, each with its
status, evidence and revision, blockers, next action, and owner. A content pass
does not establish release readiness: assess output freshness, metadata,
required checks, review and render evidence separately. Mark missing or stale
evidence as unverified or blocking, as appropriate. Distinguish executed checks
from parsed examples, sampled visual checks, reported historical evidence, and
unavailable checks. Keep secrets, private transcripts, and hidden reasoning out.
Use `pass` or `fail` for the content gate and `ready` or `not-ready` for release
readiness. Required CI that has not passed on the final PR head makes readiness
`not-ready`; report the exact head and observed status without predicting the
result. Earlier successful checks remain evidence only for their own revisions.

For example, a handoff might report the following fictional case. Evidence and
blockers are separate: an unavailable check is not a successful check.

| Decision | Status | Evidence and revision | Blockers | Next action | Owner |
|---|---|---|---|---|---|
| Content gate | pass | Human content review at revision `abc1234` | None identified | Preserve the reviewed revision | Content owner |
| Release readiness | not-ready | Output metadata inspected at revision `abc1234` | Required render QA unavailable | Run render QA and review the outputs | Release owner |

In this example, the metadata inspection is an actual check at the stated
revision. A prior render is historical evidence, not a current check; the
required render QA is unavailable, not passed. Assign the action to the person
or role responsible for resolving the blocker, and retain both decisions in
the handoff even when content has passed.

For substantial or non-obvious primer work, include the verified commit map
described in the portable template in the handoff or PR. It explains change
history, not content quality; it sets no commit-count or merge-method quota.
Before release, check that each tracked evidence-bound revision will remain
reachable from the destination after the selected merge. Follow the reachability
and identical-artefact reconciliation procedure in
`maintenance/docs/primer-production-procedure.md`; do not rely on an orphan
commit remaining in a local object store or available by a hosting API.

For a PR, identify one primary issue on the first line, list related issues on
separate lines, state the milestone's completed and remaining work, and include
the review and render evidence. Merge or release only when the user-authorised
scope and repository definition of done are satisfied.
