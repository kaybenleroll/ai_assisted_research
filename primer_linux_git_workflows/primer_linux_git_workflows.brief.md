# Current baseline brief: Linux, Git, and Reproducible Developer Workflows

- Issue and milestone: #827 process validation; prior review #718; corrections #740 and #741.
- Brief revision: linux-git-current-baseline-2026-12-05-v3
- Source revision: ad3fbbd864b6add17be72fa822f4c3fe8b8860ce
- Layout-only revision #823 moves a PDF page break; teaching content and locators are unchanged.
- Reader: Terminal users who want to diagnose and recover development workflows, as described in source lines 5–19.
- Prerequisites: Basic terminal and developer workflow familiarity; Bash for shell examples.
- Problem and motivation: Failures cross process, shell, Git and build boundaries; readers need to identify the relevant state before repair.
- Intended outcome: Explain the main boundaries, inspect evidence, select a recovery action and assess reproducibility and release evidence.
- Scope: Linux process and shell boundaries; pipeline failure; Git state, collaboration and recovery; build freshness and release identity; glossary and sources.
- Exclusions: Exhaustive administration, production release execution and full permissions incident walkthrough are not promised by the source.
- Proposed dependency-led route: Processes and shell lead to pipeline diagnosis; Git state leads to collaboration and recovery; build inputs lead to freshness and release identity.
- Teaching-case contract: Existing three distributed cases carry the practical route; no single continuous case spans these distinct boundaries. Their state transitions require independent checking.
- Core-concept depth matrix: This document, below.
- Route classification and teaching spines: shell, git, build and release are primary: each supports the stated end-to-end reader outcome. Source lines 5–27 motivate these current classifications; none is a historical agreement.
- Decision owner: The implementing agent adopted this provisional pilot baseline under delegated authority on 5 December 2026. The user authorised the work but did not personally adopt its detailed scope. This adopts the current pilot criteria; it does not assert personal user approval or agreement at the time the source was written.
- Scope decision: Provisionally adopt the source's broad reader promise for this pilot; retain all major branches as primary and all known gaps. No content is demoted or removed to pass the audit. The independent qualitative review and applicable readiness gates are recorded in the audit; later substantive revisions require renewed review.
- Evidence plan: Reuse the revision-bound #718 review only for its stated scope; trace primary passages and gaps, and repeat Git-backed locator checks. Use risk-selected verification and record remaining limits before readiness.

## Evidence revision reconciliation (#981)

The original reviewed revision was `00775407866d0ee50a7f3b2ddac959cdaba104a8`; it is not reachable from the destination history after squash. The source, HTML, PDF, Justfile and PDF header blobs at that revision are identical to reachable destination revision `ad3fbbd864b6add17be72fa822f4c3fe8b8860ce`. The source and published outputs also match the current main tree. The binding and matrix revisions use that reachable revision; the reviewers, observations, execution and limitations below remain those of the original review. This byte comparison is not a new content or accessibility review.

## Worked-case trace

The existing source has separate failure cases, not a unified continuous case. Pipeline: missing file → masked failure → pipefail → input check → reported result (121–197), with separate handling for no-match and errors. Git recovery: committed change → moved ref → reflog → rescue ref (283–347). Build freshness: source change → stale outputs → rebuild → check (444–485). The audit evaluates each final state and its limits.

## Core-concept depth matrix

| route_id | route tier | concept_id | reader action | mechanism or reasoning | significance | teaching device | worked evidence | interpretation | limitations | downstream use | Evidence/source plan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| shell | primary | pipeline | Diagnose failed shell pipelines | Process status and redirection can mask failure | A stale report may be mistaken for a new one | Failure and recovery case | Missing input and sort at lines 121–197 | Distinguish no-match from error | Input and processing can fail | Inspect other pipelines | Bash manual and fixture |
| git | primary | recovery | Preserve and recover Git work | Objects, refs, index and worktree have different lifetimes | Recovery must not destroy unsaved work | Reflog walkthrough and destructive-boundary comparison | Reset and reflog at lines 263–363 | Inspect before moving refs | Reflogs expire and bundles omit worktree edits | Choose appropriate backup and recovery action | Git reset and bundle documentation |
| git | primary | collaboration | Reason about collaboration and history | Fetch, integration and leases depend on observed refs | A lease can protect the wrong observed tip | Comparison of merge and rebase | Collaboration at lines 235–261 | Review divergence before integration | Background fetch changes default lease expectation | Choose a safe collaboration action | Git push manual |
| build | primary | freshness | Assess reproducible builds and output freshness | Inputs, isolation and output verification determine repeatability | A successful build alone does not establish output identity | Freshness failure and rebuild walkthrough | Source and output changes at lines 444–485 | Interpret freshness as a limited gate | Freshness cannot prove content correctness | Assess release evidence | Reproducible Builds definition and fixture |
| release | primary | release_identity | Explain review and release identity | A reviewed revision and built artefacts need explicit provenance | Promotion and rollback depend on identity | Lifecycle discussion | Review and release at lines 489–515 | Relate source revision and release artefact | Rollback and provenance depend on retained records | Plan release decisions | Review source and cited references |
| shell | primary | process_boundaries | Inspect process and file boundaries | Processes hold descriptors and inherit environment and credentials | The observed failure may originate outside shell parsing | Contrasting process, descriptor and permission explanations | Linux sections at lines 31–79 | Choose the correct layer to inspect | Environment and permission context are distinct | Diagnose commands and pipelines | Bash and Linux manuals |
| git | primary | repository_state | Distinguish Git object, index and working-tree state | Commits and trees are stored objects while refs and the index move | Different state layers require different inspection and recovery | Object and state comparison | Git model at lines 199–233 | Compare HEAD, index and worktree | Unreachable objects may eventually be pruned | Diagnose collaboration and recovery | Git documentation |
| build | primary | environment | Explain reproducible build inputs and isolation | Dependency resolution, versions, containers and CI define build inputs | Hidden inputs make results difficult to reproduce | Comparison of pinned and isolated environments | Environment and CI sections at lines 365–442 | Distinguish input identity and output validation | Pinned inputs do not establish output correctness | Interpret freshness and release evidence | Reproducible Builds and container documentation |
