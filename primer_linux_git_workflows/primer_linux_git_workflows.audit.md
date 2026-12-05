# Initial formal audit: Linux, Git, and Reproducible Developer Workflows

- Issue and milestone: #827; existing review #718 and outstanding corrections #740 and #741.
- Audit revision: linux-git-locator-review-2026-12-05
- Audit schema: 2
- Source revision: 0f9ad4adf982fbae184bd048ffd59ffd3c599dff
- Starting branch: docs/827-legacy-audit
- Reviewer(s): Codex; earlier independent reviewer recorded in #718.
- Date: 2026-12-05
- Reviewed revision: 0f9ad4adf982fbae184bd048ffd59ffd3c599dff
- Brief reviewed: primer_linux_git_workflows/primer_linux_git_workflows.brief.md, linux-git-current-baseline-2026-12-05.
- Review boundary: The initial audit reconciled the historical source read and scoped checks in #718. A subsequent pilot reviewer read the complete source and assessed primary concepts and top-level boundaries as recorded below; claims, examples and accessibility were not comprehensively reverified. No fresh publication readiness is claimed.
- Core-concept depth matrix: primer_linux_git_workflows/primer_linux_git_workflows.brief.md, linux-git-current-baseline-2026-12-05.
- Readiness decision: not-ready

## Whole-document review and reconciliation

The source was last changed at db58ebbd71d3a04800c29d1f0f6ad2a2e7887e31 and is unchanged at the reviewed repository revision. The prior review in [#718](https://github.com/kaybenleroll/ai_assisted_research/issues/718) records a complete source read, reader-scale section review and later boundary dispositions at that revision. Those are retained evidence; the separate subsequent full source read is described below. Selected claim checks and disposable fixtures were performed as described there; their exact original limits remain. Pipeline stale output and backup scope are open findings (#740, #741); the separate lease finding also remains unverified here. The prior PDF sample identified an untagged PDF; HTML interaction, screen-reader use, full citation verification and independent full-route depth review remain unperformed. The reader cannot safely rely on all recovery advice until the blocking findings are corrected.

## Outline and hierarchy review

- Source read coverage: 1-150, 151-300, 301-450, 451-521
- Rendered contents: not-checked; earlier #718 review reports source-outline and contents inspection at the reviewed revision.

The coverage entry records the subsequent pilot reviewer's source read on 5 December; the earlier #718 review separately reported the same ranges. The earlier review's boundary rationale is retained by reference; the later pilot reviewer separately assessed top-level boundaries below, but did not complete every child-boundary or rendered-contents assessment against this provisional brief. Consequently the structural gate remains not-checked. Its recorded 11 sections run from orientation through Linux, shell, pipeline, Git, collaboration, recovery, reproducibility, review/release, glossary and further reading. The prior reader-scale review is evidence, not a substitute for the complete formal assessment against this baseline.

## Route transition evidence

The source passages below were semantically inspected for the stated roles. Missing or unassessed links are explicit; execution remains `not-checked` in this audit. Git-backed checks validate bounds only.

| route_id | concept_id(s) | transition (from to) | linked input and reader operation | intermediate reasoning or decision | result | interpretation | material limitation | execution status | gap and reader consequence |
|---|---|---|---|---|---|---|---|---|---|
| shell | pipeline | Input to result | primer_linux_git_workflows/primer_linux_git_workflows.md:121 expected report; operation primer_linux_git_workflows/primer_linux_git_workflows.md:159 | primer_linux_git_workflows/primer_linux_git_workflows.md:139 masked status; primer_linux_git_workflows/primer_linux_git_workflows.md:141 pipefail | primer_linux_git_workflows/primer_linux_git_workflows.md:169 expected happy-path output | MISSING — primer_linux_git_workflows/primer_linux_git_workflows.md:156 claims distinction that fails | primer_linux_git_workflows/primer_linux_git_workflows.md:175 discusses deliberate handling; actual distinction is missing | not-checked | #740: missing input and no-match both return 1, and stale output is displayed; full transition has not been independently checked in this audit. |
| git | recovery | Input to result | primer_linux_git_workflows/primer_linux_git_workflows.md:261 disposable committed draft; primer_linux_git_workflows/primer_linux_git_workflows.md:282 moves references | primer_linux_git_workflows/primer_linux_git_workflows.md:305 inspect a candidate | primer_linux_git_workflows/primer_linux_git_workflows.md:316 create rescue branch; primer_linux_git_workflows/primer_linux_git_workflows.md:321 reports result | primer_linux_git_workflows/primer_linux_git_workflows.md:321 explains reachability | MISSING — primer_linux_git_workflows/primer_linux_git_workflows.md:255 does not distinguish bundle from worktree backup | not-checked | #741: bundle is presented as an alternative to filesystem copy for unsaved work; full transition has not been independently checked in this audit. |
| git | collaboration | Input to result | primer_linux_git_workflows/primer_linux_git_workflows.md:215 remote-tracking state; primer_linux_git_workflows/primer_linux_git_workflows.md:229 inspect before integrating | primer_linux_git_workflows/primer_linux_git_workflows.md:227 rebase changes commit identities | MISSING — no complete collaboration run assessed | primer_linux_git_workflows/primer_linux_git_workflows.md:235 review the full difference | MISSING — primer_linux_git_workflows/primer_linux_git_workflows.md:237 omits background-fetch hazard | not-checked | #742: lease caveat omits background-fetch hazard; full transition has not been independently checked in this audit. |
| build | freshness | Input to result | primer_linux_git_workflows/primer_linux_git_workflows.md:424 disposable clone; primer_linux_git_workflows/primer_linux_git_workflows.md:432 change source | primer_linux_git_workflows/primer_linux_git_workflows.md:440 stale source/output history | primer_linux_git_workflows/primer_linux_git_workflows.md:437 negative check; primer_linux_git_workflows/primer_linux_git_workflows.md:456 final check; primer_linux_git_workflows/primer_linux_git_workflows.md:459 reported result | primer_linux_git_workflows/primer_linux_git_workflows.md:459 identifies scope of main-output check | primer_linux_git_workflows/primer_linux_git_workflows.md:461 freshness does not establish correctness | not-checked | Prior review sampled this route; complete route and current execution have not been independently reviewed here; full transition has not been independently checked in this audit. |
| release | release_identity | Input to result | primer_linux_git_workflows/primer_linux_git_workflows.md:481 identify work and intended checks; primer_linux_git_workflows/primer_linux_git_workflows.md:483 build intended revision | primer_linux_git_workflows/primer_linux_git_workflows.md:487 bind candidate to inputs and outputs | MISSING — no completed release case assessed | primer_linux_git_workflows/primer_linux_git_workflows.md:485 associate review evidence with the same commit | primer_linux_git_workflows/primer_linux_git_workflows.md:489 rollback requires compatible retained inputs and artefacts | not-checked | Prior review did not execute a release or establish full teaching depth; full transition has not been independently checked in this audit. |
| shell | process_boundaries | Input to result | primer_linux_git_workflows/primer_linux_git_workflows.md:33 identify owner of failure; primer_linux_git_workflows/primer_linux_git_workflows.md:67 inspect path and identity | primer_linux_git_workflows/primer_linux_git_workflows.md:53 descriptors; primer_linux_git_workflows/primer_linux_git_workflows.md:65 path permissions | MISSING — no complete diagnostic incident assessed | primer_linux_git_workflows/primer_linux_git_workflows.md:65 a parent directory can prevent access | primer_linux_git_workflows/primer_linux_git_workflows.md:67 ACLs and other controls add constraints | not-checked | Prior review suggests a permissions fixture could help; teaching depth against the new baseline remains unassessed; full transition has not been independently checked in this audit. |
| git | repository_state | Input to result | primer_linux_git_workflows/primer_linux_git_workflows.md:193 working tree, index and HEAD; primer_linux_git_workflows/primer_linux_git_workflows.md:197 compare diffs | primer_linux_git_workflows/primer_linux_git_workflows.md:193 three layers can contain different versions | MISSING — no completed three-state example assessed | primer_linux_git_workflows/primer_linux_git_workflows.md:195 interpret status categories | primer_linux_git_workflows/primer_linux_git_workflows.md:195 clean status does not establish correct branch or safe ignored files | not-checked | Prior review identified no full three-state fixture; depth against this baseline remains unassessed; full transition has not been independently checked in this audit. |
| build | environment | Input to result | primer_linux_git_workflows/primer_linux_git_workflows.md:348 identify inputs; primer_linux_git_workflows/primer_linux_git_workflows.md:368 reconstruct a clean environment | primer_linux_git_workflows/primer_linux_git_workflows.md:354 lock captures selected dependencies | MISSING — no completed clean-environment case assessed | primer_linux_git_workflows/primer_linux_git_workflows.md:346 distinguish working, functional and byte-identical results | primer_linux_git_workflows/primer_linux_git_workflows.md:380 host and external inputs can still affect builds | not-checked | Prior review sampled claims; full independent coverage against this baseline remains unassessed; full transition has not been independently checked in this audit. |

## Adversarial depth gate

| route_id | route tier | concept_id | explanation locator | example/action locator | interpretation locator | limitation locator | evidence revision | reviewer | status | finding | scope decision |
|---|---|---|---|---|---|---|---|---|---|---|
| shell | primary | pipeline | primer_linux_git_workflows/primer_linux_git_workflows.md:121 | primer_linux_git_workflows/primer_linux_git_workflows.md:156 | primer_linux_git_workflows/primer_linux_git_workflows.md:169 | primer_linux_git_workflows/primer_linux_git_workflows.md:174 | 0f9ad4adf982fbae184bd048ffd59ffd3c599dff | Codex, carrying #718 | gap | #740: missing input and no-match both return 1, and stale output is displayed | Retain primary scope; repair or review before readiness. |
| git | primary | recovery | primer_linux_git_workflows/primer_linux_git_workflows.md:241 | primer_linux_git_workflows/primer_linux_git_workflows.md:265 | primer_linux_git_workflows/primer_linux_git_workflows.md:305 | primer_linux_git_workflows/primer_linux_git_workflows.md:255 | 0f9ad4adf982fbae184bd048ffd59ffd3c599dff | Codex, carrying #718 | gap | #741: bundle is presented as an alternative to filesystem copy for unsaved work | Retain primary scope; repair or review before readiness. |
| git | primary | collaboration | primer_linux_git_workflows/primer_linux_git_workflows.md:213 | primer_linux_git_workflows/primer_linux_git_workflows.md:223 | primer_linux_git_workflows/primer_linux_git_workflows.md:233 | primer_linux_git_workflows/primer_linux_git_workflows.md:237 | 0f9ad4adf982fbae184bd048ffd59ffd3c599dff | Codex, carrying #718 | gap | #742: lease caveat omits background-fetch hazard | Retain primary scope; repair or review before readiness. |
| build | primary | freshness | primer_linux_git_workflows/primer_linux_git_workflows.md:341 | primer_linux_git_workflows/primer_linux_git_workflows.md:420 | primer_linux_git_workflows/primer_linux_git_workflows.md:453 | primer_linux_git_workflows/primer_linux_git_workflows.md:408 | 0f9ad4adf982fbae184bd048ffd59ffd3c599dff | Codex, carrying #718 | not-checked | Prior review sampled this route; complete route and current execution have not been independently reviewed here | Retain primary scope; repair or review before readiness. |
| release | primary | release_identity | primer_linux_git_workflows/primer_linux_git_workflows.md:465 | primer_linux_git_workflows/primer_linux_git_workflows.md:469 | primer_linux_git_workflows/primer_linux_git_workflows.md:487 | primer_linux_git_workflows/primer_linux_git_workflows.md:489 | 0f9ad4adf982fbae184bd048ffd59ffd3c599dff | Codex, carrying #718 | not-checked | Prior review did not execute a release or establish full teaching depth | Retain primary scope; repair or review before readiness. |
| shell | primary | process_boundaries | primer_linux_git_workflows/primer_linux_git_workflows.md:31 | primer_linux_git_workflows/primer_linux_git_workflows.md:51 | primer_linux_git_workflows/primer_linux_git_workflows.md:59 | primer_linux_git_workflows/primer_linux_git_workflows.md:69 | 0f9ad4adf982fbae184bd048ffd59ffd3c599dff | Codex, carrying #718 | not-checked | Prior review suggests a permissions fixture could help; teaching depth against the new baseline remains unassessed | Retain primary scope; repair or review before readiness. |
| git | primary | repository_state | primer_linux_git_workflows/primer_linux_git_workflows.md:177 | primer_linux_git_workflows/primer_linux_git_workflows.md:191 | primer_linux_git_workflows/primer_linux_git_workflows.md:203 | primer_linux_git_workflows/primer_linux_git_workflows.md:209 | 0f9ad4adf982fbae184bd048ffd59ffd3c599dff | Codex, carrying #718 | not-checked | Prior review identified no full three-state fixture; depth against this baseline remains unassessed | Retain primary scope; repair or review before readiness. |
| build | primary | environment | primer_linux_git_workflows/primer_linux_git_workflows.md:341 | primer_linux_git_workflows/primer_linux_git_workflows.md:352 | primer_linux_git_workflows/primer_linux_git_workflows.md:384 | primer_linux_git_workflows/primer_linux_git_workflows.md:408 | 0f9ad4adf982fbae184bd048ffd59ffd3c599dff | Codex, carrying #718 | not-checked | Prior review sampled claims; full independent coverage against this baseline remains unassessed | Retain primary scope; repair or review before readiness. |

## Integrated judgement and remaining decisions

This is the initial formal audit. The historical review supports useful diagnosis and a coherent overall route but does not establish that each proposed primary concept meets the depth gate. Pipeline and backup findings directly affect safe recovery; the lease finding affects collaboration. Build and release routes are not independently assessed against the new baseline. A maintainer should review the concept decomposition, resolve #740 and #741 and the lease finding, then independently trace every route, review the entire source and outline against a maintainer-adopted promise, and reassess outputs and accessibility. No second audit applies until source or evidence changes; after changes, re-review dependent transitions and the generated outputs.

## Release readiness checklist

- Content gate: **fail**
- Structural gate: **not-checked**
- Release readiness: **not-ready**

Git-backed structural validation checks revisions and locator bounds, not whether locators substantiate their labels or whether the document teaches the route. Existing #718 execution and render evidence is historical and scoped; current full execution, citation review, interactive accessibility and screen-reader testing are not performed. The PDF was reported untagged. No claim of release readiness follows from this process validation.

## Subsequent pilot content and outline review, 5 December 2026

A second reviewer, who authored the process guidance but did not author this
pilot brief or audit, read the complete source at repository revision
`0f9ad4adf982fbae184bd048ffd59ffd3c599dff` in the four contiguous ranges
recorded above. The source SHA-256 was
`41dd65edbb008ecada08658e6df7948a7e205875c78ea740aa1d011c83051959`. This is a
new source read and bounded content assessment, not a new independent execution
of all commands, full technical verification, output review or maintainer
approval. It is separate from the historical #718 review.

The pilot's diagnosis, recovery, reproducibility and release groupings are
defensible proposals: lines 5–27 identify the layers and inspection loop, and
lines 17–19 offer Git and build routes. The separate cases justify distinct
threads rather than requiring one artificial common case. The decomposition
is not uniquely determined by the source: the pilot combines several source
chapters into broad primary routes and assigns outcomes and tiers that were not
historically agreed. The responsible maintainer must assess the complete promise
and concept coverage before accepting it for a formal release; this reviewer
does not adopt it on the maintainer's behalf. In particular, treating every
major branch as primary is a conservative proposal, not proof that each is an
agreed primary route.

| Pilot concept | Source path and reader consequence | Assessment |
|---|---|---|
| shell/pipeline | Input and missing-file example 121–139, `pipefail` 141–154, claimed recovery 156–175. The final status and old output cannot distinguish missing input from no-match. | Retain `gap` (#740). The action locator 156 is the disputed claim; the command is 158–163, and 169 is expected output rather than interpretation. |
| git/recovery | Preserve state 243–257; create commits and move refs 259–300; inspect a candidate and create a rescue ref 304–323. Line 255 risks treating a bundle as preservation of unsaved files. | Retain `gap` (#741). The reflog case concerns committed objects, so it cannot establish recovery of uncommitted edits. The proposed 241 and 265 locators are a heading and setup, not explanation and completed action. |
| git/collaboration | Remote-tracking context 215–221, integration and conflicts 223–231, review and lease advice 233–239. A background fetch can change the value used by a default lease after the user reviewed it. | Retain `gap` (#742); the passage lacks that condition. Source 223 is the merge/rebase heading, not a completed collaboration action. |
| build/freshness | Source-only commit and negative check 420–441 lead to rebuilding, staging outputs and a later check 443–459; 461–463 limit the inference. #718 reports an executed disposable-clone transition. | The reader can follow the documented path in principle; preserve `not-checked` until the complete transition and historical execution are reconciled against the adopted promise. Source 341 is the chapter heading, 420 a subsection heading and 453 a staging command, not the roles claimed. |
| release/release_identity | Review evidence 469–477, exact candidate and artefact identity 479–487, rollback and upkeep 489–491. The source explains decisions and limits but gives no worked release or rollback case. | Preserve `not-checked`: assess whether the adopted outcome requires a worked decision and feedback. Execution of a production release is not automatically required. The proposed 465 and 469 locators are headings. |
| shell/process_boundaries | Process identity and observation 35–41; descriptors and redirection 51–57; path resolution and permissions 59–67; process credentials and environment 69–79. Examples explain distinctions and recommend inspection, without a complete permissions incident. | Preserve `not-checked` until the reviewer tests the promised diagnostic action and transition. Locators 31, 51, 59 and 69 are headings and do not substantiate their assigned roles. |
| git/repository_state | Objects and references 181–189, worktree/index/HEAD and comparisons 191–201, moving references 203–211. The paired diff commands explain what each comparison reveals, while no complete three-state fixture is shown. | Preserve `not-checked` pending assessment of transfer against the adopted reader promise; locators 177, 191 and 203 are headings, and 209 is not a self-contained limit. |
| build/environment | Inputs and reproducibility 344–350, locks 352–362, isolation and pinning 364–382, container and CI boundaries 384–406, artefact validation 408–418. | Preserve `not-checked` pending a complete applied route review; 341, 352, 384 and 408 are headings rather than evidence for the assigned semantic roles. |

The former proposed locators described above have since been corrected in the
matrices; the scoped semantic mapping and its unresolved roles are recorded
below. Reachability does not establish content depth or independently execute a
route. The known gaps, existing `not-checked` rows, content failure
and `not-ready` decision remain unchanged.

### Source outline and section decisions

The source's main sequence supports the reader journey. Each top-level boundary
was assessed below; these decisions are source-side and do not certify rendered
contents or full structural readiness.

| Boundary | Decision and reason |
|---|---|
| Orientation 3–29 → Linux 31–79 | Retain: prerequisites and inspection loop precede process ownership; merging would bury the route selection in mechanics. |
| Linux 31–79 → shell 81–117 | Retain: operating-system state precedes shell parsing and command lookup, while the separation makes the failure owner visible. |
| Shell 81–117 → pipeline case 119–175 | Retain provisionally: the separate case turns status and redirection into an observable failure; nesting it under shell could shorten the contents but make diagnosis less findable. Repair #740 independently of placement. |
| Pipeline 119–175 → Git model 177–211 | Retain: the observed process failure gives way to a different state model of objects and references. |
| Git model 177–211 → collaboration 213–239 | Retain: object and ref concepts are used to explain remote tracking and history integration. |
| Collaboration 213–239 → recovery 241–339 | Retain: shared integration and preserving potentially lost state are different reader tasks; a combined chapter would hide the stop-before-repair boundary. |
| Recovery 241–339 → reproducibility 341–463 | Retain: preserving repository state precedes reconstructing build inputs and outputs; one chapter would conflate those tasks. |
| Reproducibility 341–463 → release 465–491 | Retain: source/build evidence feeds a review and promotion decision; nesting release under builds would obscure identity and rollback. |
| Release 465–491 → glossary 493–510 | Retain: lifecycle reasoning gives way to lookup. |
| Glossary 493–510 → further reading 512–521 | Retain: in-document definitions and external primary references serve different lookup purposes. |

The advisory `primer_outline_compare.py` comparison of the source and
`primer_linux_git_workflows/primer_linux_git_workflows.html` reported no H2/H3
candidate differences or ambiguities, with inferred heading offset -1. This
heuristic comparison is not a manual rendered-contents or every-child-boundary
review. The structural gate remains `not-checked`; source-side decisions do not
change it. The prior #718 output samples remain historical, and no new
interactive, screen-reader, complete citation or visual inspection is claimed.

## Scoped semantic locator correction, 5 December 2026

The reviewer of the subsequent pilot read inspected the matrix roles and route
transitions against the same source revision, replacing heading and setup leads
with passages that actually perform the stated role. Missing distinctions in
the pipeline and bundle and default-lease safety are marked `MISSING`, rather
than mapped to misleading passages. Results for unassessed collaboration, release,
process, repository-state and environment cases are also marked missing in the
transition table; source recommendations are not presented as completed runs.

For the pipeline, line 175 offers a general warning but does not correct the
disputed distinction at 156. The bundle and lease limitations are absent from
their respective passages. The recovery case at 316–321 concerns committed
objects, not unsaved work. The freshness path reports a result at 459, and the
historical #718 execution remains separate; no example was rerun for this
locator correction. These role checks do not constitute a fresh complete route
audit or make a `not-checked` row verified. Gaps, unassessed depth, the structural
gate and `not-ready` decision remain unchanged.
