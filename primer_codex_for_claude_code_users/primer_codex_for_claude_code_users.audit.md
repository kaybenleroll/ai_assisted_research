# Primer audit: Codex for Claude Code Users

- Issue and milestone: #441; current-documentation refresh, Codex before Pi #442.
- Audit revision: codex-743-review-v2.
- Audit schema: 2
- Source revision: 3015a5979e88f836e1045a22d4db763542de0070
- Reviewed revision: 3015a5979e88f836e1045a22d4db763542de0070
- Source SHA256: 2ad39aec2709447623ac4bc4d0e7c826158edd0384d1cea55be3ebc601a745e6.
- Tracked path: primer_codex_for_claude_code_users/primer_codex_for_claude_code_users.audit.md
- Starting branch: docs/441-codex-current-refresh.
- Reviewer(s): Codex, 7 December 2026; historical review by Codex independent content reviewer, gpt-6.1-sol/high, with separate documentation researcher and publication coordinator.
- Date: 2026-12-07; historical review dated 2026-11-19.
- Brief reviewed: primer_codex_for_claude_code_users/primer_codex_for_claude_code_users.brief.md, codex-current-docs-v5.
- Core-concept depth matrix: brief codex-current-docs-v5; all twelve stable concept IDs and unchanged route tiers.
- Teaching-case contract: primer_codex_for_claude_code_users/primer_codex_for_claude_code_users.case.md.
- Review boundary: complete current source read in nontruncated chunks, current changed passages and all matrix locators reviewed; scoped current primary-documentation checks and sampled PDF inspection. Earlier documentation and execution evidence remains historical. No teaching scenario executed.
- Readiness decision: ready

## Current scoped review: issue #743, 7 December 2026


The review inspected the complete source diff from `7df2e25` to `3015a597`, the changed instruction-discovery and fallback passages and nearby smoke-test guidance, and the published PDF pages 21–26. Anthropic's memory documentation supports the conflict warning and version/context-dependent on-demand limits; OpenAI's AGENTS guide says empty files are skipped. The prior agent's isolated `codex-cli 0.174.0` prompt-assembly fixture observed project empty-file masking and global empty-override fallback; it did not test model compliance. No independent rerun of that fixture is claimed. The change preserves the intended shared-contract route and its practical caveats in the inspected passages. The current source was subsequently read in full, and the twelve rows were checked against their passages as described below. The outline and reader-scale judgement below is current; historical whole-document findings remain distinguished by date and revision. Current source and locator review is complete below. The original review and CI gates were subsequently satisfied as recorded in the issue #927 reconciliation below. Interactive accessibility checks and the illustrative teaching case were not executed; the PDF is untagged.

## Issue #927 readiness reconciliation, 7 December 2026

PR [#893](https://github.com/kaybenleroll/ai_assisted_research/pull/893) reports an independent integration review of the source diff, fixture summary and recorded gates in its body. GitHub records no formal review approval; the outstanding gate required an independent integration review, not a formal approval. The reported review therefore satisfies that stated gate within its recorded scope. It does not independently rerun the fixture or execute the teaching case.

The `checks` and `pr-body` jobs in [PR checks run 47723718119](https://github.com/kaybenleroll/ai_assisted_research/actions/runs/47723718119) both succeeded on PR head `b3014784841d03cdb87fa544a069ba2d902c96a0`. The source and brief identify source revision `3015a5979e88f836e1045a22d4db763542de0070`, an ancestor of that head; merge commit `b6311243a587382e348ebbdf40fe0920dfb6d46f` retains the PR head as its second parent. The primer directory has no changes between that head and the base of this reconciliation. Those checks satisfy the original current-head CI gate for #893; they do not certify this later audit change.

The source content and structural gates remain passed on the existing review evidence. At that point release readiness remained **not-ready** pending independent review and CI on the head containing this reconciliation; the subsequent evidence is recorded below. Interactive accessibility and the illustrative teaching case remain unperformed; the PDF is untagged. Neither the prior review nor this reconciliation claims those checks were performed.

## Issue #950 post-merge reconciliation, 8 December 2026

PR [#933](https://github.com/kaybenleroll/ai_assisted_research/pull/933) reports an independent scoped review of its audit diff, issue criteria, earlier review and checks, source and merge ancestry, and unchanged primer files. GitHub records no formal review approval; the reported review did not rerun the fixture or audit the full content. The `checks` and `pr-body` jobs in [PR checks run 47823330168](https://github.com/kaybenleroll/ai_assisted_research/actions/runs/47823330168) succeeded on exact PR head `444b88663f2c29b28ffdd4705029739226594800`. An earlier run had a cancelled `checks` job; the later run succeeded. The primer directory has no content changes between that head and the base `78e179c81c607ce8f8d95dce10846eaf6ac889ad` of this reconciliation. This satisfies the review and CI gate recorded for #927, within the reported scope.

The existing content and structural decisions therefore support **ready** for the reviewed source and stated release scope. The teaching case remains illustrative and unexecuted; interactive accessibility checks remain unperformed and the PDF is untagged. This decision does not claim otherwise. Independent review and exact-head CI for the #950 audit-only change are separate integration checks, to be recorded in its pull request; they are not evidence already completed here or a new perpetual source-readiness gate.

## Release readiness checklist

- Structural gate: **pass**
- Content gate: **pass**
- Release readiness: **ready**

## Outline and hierarchy review

- Source read coverage: 1-240, 241-480, 481-720, 721-960, 961-1200, 1201-1440, 1441-1680, 1681-1920, 1921-2160, 2161-2400, 2401-2644

The complete source was read in the contiguous batches above. `python3 -I maintenance/scripts/check/primer_outline_compare.py primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.html` reported no H2/H3 candidate differences or ambiguities; this is advisory. Rendered contents on PDF pages 1–4 and changed passages on pages 21–26 were inspected; the contents and opening are legible. The boundary-by-boundary judgement and complete rendered contents inspection follow.


- Rendered contents: **checked**; committed PDF at `3015a597`, pages 1–4, visually inspected; HTML comparator reports no H2/H3 candidate differences.

| Actual section and hierarchy at reviewed revision | Purpose and parent/child relationship | Adjacent sibling boundary and rationale | Finding and disposition |
|---|---|---|---|
| Introduction 7–49; covers, exclusions, prerequisites | Sets audience, synthetic case and route before technical details. | 43–49 identifies the case; 53–60 then explains layers needed to diagnose it. | Retain: moving the case into the next chapter would hide the route from the opening. |
| Two Harnesses 51–303; model, harness, interface, environment, coexistence, diagnostic | The layer children distinguish causes and co-use scenarios give observable evidence. | Diagnosis at 289–303 precedes first-session inspection at 305–316; categories inform setup. | Retain. Combining layers with setup would mix conceptual cause and first-session actions. |
| First-Session Setup 305–510; installation, inspection, small task, review, handoff | Orders a controlled first task from setup to a reproducible stop. | Handoff 488–509 closes that loop; 511–518 opens the deeper instruction mechanism needed to generalise it. | Retain. Setup prompts are navigational steps, not repetitive definitions. |
| Instruction Systems 511–900; ownership, adapters, discovery, bridge, design alternatives, generation and audit | Discovery children contrast native rules; bridge children test import, fallback and their limits before alternatives and audit. | Audit 880–899 closes contract selection; 901–909 turns to personal configuration ownership. | Retain. Folding the bridge into the comparison would obscure the asymmetry and practical decision; generation remains a signposted optional branch. |
| Configuration Ownership 901–957; one child on durable and effective settings | The single child follows the stale-source comparison through project and authorised session override. | Actual-versus-configured caveat 952–956 leads to model responsibility and selection at 958–985. | Retain despite one child: merging into instructions would conflate repository policy with personal/session configuration; merging into models would bury ownership. |
| Models and Reasoning 958–1038; controls, snapshot, selection, example, cost and rule | Dated lookup supports but does not replace the role-based decision and repair example. | Stopping rule 1023–1037 precedes the workflow stages 1039–1067. | Retain. Cost and compact rule are short synthesis/lookup units; moving the example to workflow would separate it from the selection decision. |
| Workflow Differences 1039–1314; exploration through review, sessions, remote, Git, parallel loop | Children follow execution stages; sessions/remote and parallel branches address persistence, location and coordination. | Cross-harness loop 1302–1314 closes operating sequence; 1316–1328 opens the separate behaviour-translation problem. | Retain: remote may be grouped with sessions but distinct authority/location questions at 1234–1258 justify its landmark. |
| Feature Translation 1316–1997; job mapping, hook/skill case, import, skills, hooks, MCP, subagents, security | Worked case establishes trigger, authority and acceptance before individual reference branches and migration rule. | Migration rule 1987–1997 closes mechanism selection; 1999–2015 turns it into prompt contracts. | Retain: the long worked case has named stages at 1347, 1388, 1430 and 1481; moving it after the catalogue would delay the concrete translation. |
| Prompting Patterns 1999–2272; exploration, implementation, review, evidence, delegation, recovery and checklist | Examples adapt the same task contract to distinct operations and failure recovery. | Checklist 2256–2272 ends prompt design; 2274–2290 begins repository rollout and canonical-file migration. | Retain. Merging with workflow would interleave example prompts with the execution model and make recovery harder to locate. |
| Migration Cookbook 2274–2347; shared text, strategy, rollout, integrations, rollback | Sequences the previously explained mechanisms into an adoption path. | Rollback 2341–2347 closes migration; safety 2349–2365 generalises execution and credential boundaries. | Retain: moving cookbook before feature translation would make its behaviour-first references premature. |
| Safety, Cost, and Operational Discipline 2349–2379; boundaries, secrets, generated output, rhythm | A short synthesis directs readers to detailed controls without duplicating them. | Operating record 2367–2379 leads to measured comparison 2381–2389. | Retain as synthesis; merging with security would lose cost/output handoff connections, while repeating the security matrix would add duplication. |
| What to Measure 2381–2490; question, matrix, scoring, burden, distribution and record | Develops comparison from controlled inputs through safety gate and interpreted result. | Pilot limits 2467–2490 precede case acceptance and lookup in 2491–2510. | Retain. The checklist is a compact review aid following the worked record, not another promised exercise. |
| Conclusion and Quick Reference 2491–2591; case ledger, migration/task prompts, preflight/postflight, selection and verification snapshot | Ledger returns to the central case; children provide distinct lookups and dated verification limits. | Snapshot 2562–2591 states evidence limits before source list 2593–2605. | Retain: placing the ledger only in the build example would leave no integrated acceptance/handoff at journey end; lookups link back to full explanations. |
| References 2593–2644; source list | Enables readers to revisit dated primary evidence and background. | Follows scope and freshness explanation at 2562–2591 rather than presenting links as proof of execution. | Retain as a terminal reference, separate from narrative outcomes. |

## Current reader-scale judgement

The opening frames a bounded, reviewable build repair (13, 43–49). The layer model and first-session sequence (53–60, 360–407, 441–481) enable a reader to classify failure and evaluate an initial task; an illustrative outcome is not execution evidence. Instructions develop discovery into bridge choice and test (648–793), with conflict, trust, size and provenance limits. Configuration and model selection (911–956, 999–1023) link an authorised preference to delegation and acceptance while leaving actual model selection unknown. Workflow and feature translation (1290–1300, 1343–1498) develop coordination and the fixed-runner migration through expected observations, with missing runtime and unmatched events explicitly bounded. Prompting and cookbook (2017–2047, 2274–2347) give actionable examples and rollback; safety synthesis (2353–2379) points to the underlying enforcement distinction. Evaluation and conclusion (2385–2415, 2467–2474, 2495–2510) teach interpretation and return to missing visual evidence, not a measured model ranking. Retain the deliberately short safety and reference sections as synthesis and lookup; no observed section requires expansion or consolidation to fulfil the stated route. The synthetic scenarios and expected probes remain illustrative; a real client setup still requires its own observations. No benchmark or parity result is claimed.


The following sections preserve the **historical** 19 November review at `7df2e25`; its verdicts, locators, check results and row assessments are not current. The depth rows are rebound to the current source and reviewed by Codex on 7 December. Historical findings describe the earlier review at `7df2e25`; current locator checks and limitations are recorded separately below.

**Historical checkpoint (19 November 2026): content gate pass and ready for review handoff**, subject to the coordinator's final evidence binding and check suite and current-head CI. All primary and alternative routes retain actual explanation, action, interpreted result and material limit. D1–D4 were repaired and independently reread. This audit does not claim account, native feature, model, permission, remote or migration execution. Source line ranges below refer to `primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md` at the reviewed commit; exact matrix locators use the full path.

## Whole-document review

| Area | Scope and method | Exact evidence or location | Status | Finding or gap | Disposition |
|---|---|---|---|---|---|
| Brief coverage and scope | Complete baseline 2652-line reading, final diff and twelve-ID comparison | 7–49; 901–1037; 1343–1498; 1819–1864; 2495–2510 | verified | Five taught routes and reference branch retained; current source has 2644 lines/31,848 words versus 31,874 baseline words. | Preserve scope and stable IDs/tiers. |
| Technical claims and calculations | Full claim inventory plus separate current primary-document comparison | Freshness table; 941–956,1657–1663,1847,1934–1936 | verified | Changed controls/identifiers corrected within documented scope; no calculations or performance claim. | Retain runtime/account caveats. |
| Sources and freshness | Research report and changed-claim reconciliation | 2562–2589; source map below | verified | Models, instructions, generation, history, remote/data, import, skills, hooks, MCP and security mapped to current primary documentation. | No universal compatibility or exhaustive historical/community claim. |
| Explanatory depth/prerequisites | Continuous reader pass and complete concept/route gate | Section and transition tables below | verified | D1 configuration→dispatch and D2 generated-output authority now explicit. | Retain full migration, stale-source, lifecycle and acceptance teaching. |
| Structure/dependency order | Complete outline and section-boundary review | 511–1037; 1039–1314; 1316–1997 | verified | Organising model precedes controls; reference branches are signposted; no consolidation needed. | Retain distinct landmarks and brief synthesis/lookup units. |
| Worked examples/interpretation | Central case and alternative traced | 999–1023; 1343–1498; 1843–1845; 2497–2510 | verified | Conditional repair leads to evidence ledger, rejection, correction and renewed inspection; migration closes expected-probe loop. | All illustrative, no executable fixture promised. |
| Applications/failure modes | Full reading plus current dependent-passage review | 952–956; 1011–1023; 1843–1864; 2357; 2506–2510 | verified | Override failure, runtime blocker, capacity refusal, authority mismatch and missing QA have distinct consequences. | D1–D4 resolved, not scope-reduced. |
| Tables/code/accessibility meaning | Source inspection plus coordinator output report | 915–950; 1015–1021; 1483–1498; 1944–1962 | verified | Tables support decisions, code labelled; no figures/equations. | Interactive checks unperformed; PDF untagged. |
| HTML/PDF/metadata/outputs | Current pinned build/render logs and coordinator samples | Publication evidence below | verified | Current all/render-qa, scoped source Markdown/HTML links,412 preserved HTML IDs and sampled visual pages pass. | Final complete suite remains outstanding. |
| Residual uncertainty | Explicit verification-boundary review | 47–49; 2564–2589 | verified | No empirical ranking or live feature/account probe claimed; historical checks remain historical. | Preserve precise limits. |

## Teaching-case trace

| Case stage | Source or section | Evidence and result | Execution status | Gap or limitation |
|---|---|---|---|---|
| Input/assumptions | 43–49,999 | Known start, broken target route, pinned container, allowed target paths and required HTML/PDF define task. | illustrative | Synthetic; no model/build run. |
| Construction decision | 911–956,1001–1011 | Repair durable owner; retain project policy with authorised session override; reconcile investigations and redirect target conditionally. | illustrative | Actual coordinator/worker/reviewer selection remains unknown. |
| Intermediate representation | 915–937,945–950,1005–1009,1853–1859 | Ownership table, configured/runtime-unknown ledger, dependency trace and bounded contract hand decisions onwards. | illustrative | Not observed loading or execution. |
| Stored/computed result | 2499–2504 | Candidate diff, outputs and claimed build enter acceptance ledger. | illustrative | A real run needs exact commands/logs. |
| Reader operation | 1015–1023,2506 | Compare returned evidence against cases and request missing inspection. | illustrative | Approval summary cannot replace missing evidence. |
| Interpretation | 2506–2510 | Reject missing QA; repair clipped table; regenerate/reinspect before candidate acceptance. | illustrative | Candidate acceptance grants no commit/release authority. |
| Failure/scope limit | 1013,1843–1845,2357,2506–2508 | Runtime blocker, open-slot refusal, required output scope and missing QA diagnosed separately. | illustrative | Actual lifecycle/enforcement depends on active interface. |

## Reader-scale section depth

The full-source reader pass used the actual passages at the baseline revision, followed by changed-passage and dependent-transition review at the current source commit. Short orientation, synthesis and lookup units are retained for stated editorial purposes; neither word count nor filled evidence cells substitute for that judgement.

| Major section / hosting subunit | Teaching job and reasoning spine | Application/interpretation | Material limit | Disposition |
|---|---|---|---|---|
| Introduction 7–49 | Defines expert reader, mismatch, bounded task and primary/alternative/reference navigation | 43–45 | 29–49 | retain; orientation needs no expansion. |
| Two Harnesses 51–304 | Layer distinction → co-use modes → serial/concurrent/review examples → diagnosis | 207–301 | 113–125, 254–267 | retain; concrete examples establish why working tree and authority are different. |
| First-Session Setup 305–510 | Client check → status/context inspection → reversible source-only experiment → publication continuation → factual handoff | 402–509 | 417–441 | retain; source-only stop is expressly an intermediate experiment, preventing a contradictory publication promise. |
| Instruction Systems 511–900 | Distinguishes policy/adapters, compares native discovery, proves asymmetric include bridge, tests provenance/behaviour | 736–793, 880–899 | 773–781 | retain; D4 cell now labels Codex-specific scope; generators remain reference, not a prerequisite. |
| Configuration 901–957 | Stale durable source and file ownership → scoped correction → project override → runtime unknown | 922–956 | 950–956 | retain; D1 explicitly chooses an authorised session override at 952; runtime remains unknown. |
| Models 958–1038 | Role responsibility → bounded investigation/writer/reviewer → conditional build repair and acceptance → synthesis | 993–1023 | 1011–1027 | retain; 1001 links dispatch to the authorised override at 952. Catalogue is deliberately brief reference. |
| Workflow 1039–1315 | Same contract through discovery, implementation, verification, review, resume, remote execution and dispatch | 1137–1232, 1258, 1292–1314 | 1133, 1203–1206, 1294–1298 | retain; remote/data is a clearly distinct operational risk branch. |
| Feature Translation 1316–1998 | Purpose/trigger/authority/scope → worked migration → feature lookup → authority comparison → hierarchy | 1330–1498, 1987–1997 | 1502–1521, 1934–1936 | retain; D3 now distinguishes matched pre-execution prevention, approval decisions and post-result flow control. Broad reference detail does not replace the complete alternative case. |
| Worked hook/skill migration 1343–1498 | Complete source setup → shared body/native adapters → deterministic runner → destination hook → probes and interpretation | 1473–1498 | 1386, 1428, 1469–1471, 1483–1496 | retain; all technical steps do explanatory work and should not be reduced to a feature table. |
| Subagents 1819–1865 | Built-in/custom distinction → capacity failure/recovery → bounded task → integrated evidence | 1843–1864 | 1829, 1845, 1862 | retain; strong teaching continuity, including no-closure fallback. |
| Permissions 1866–1986 | Deletion counterexample → approval versus OS reach → native configurations → tool/external scope → probes | 1870–1877, 1938–1983 | 1934–1936, 1966–1972 | retain; identifies actual resource boundary rather than equating worktree and sandbox. |
| Prompting 1999–2273 | Contract template → paired prompts → delegated evidence → classified recovery patterns | 2017–2255 | 2082, 2169–2182, 2254 | retain; reference prompts apply organising model to different failures. |
| Cookbook 2274–2348 | Ownership-sensitive move → selected strategy → bounded rollout → acceptance and rollback | 2282–2339 | 2288–2290, 2341–2347 | retain; links avoid repeating full mechanism while retaining actionable choices. |
| Safety 2349–2380 | Apply authority to actual container mounts/credentials → budgets/generated outputs → checkpoint | 2355–2379 | 2361–2377 | retain; D2 scope now includes required HTML/PDF; intentionally brief synthesis relies on explicit links rather than missing reasoning. |
| Measurement 2381–2490 | Controlled starts → varied tasks → correctness/safety gates → review burden → record → bounded conclusion | 2438–2474 | 2415, 2425–2436 | retain; supports future evaluation, no benchmark claim. |
| Conclusion/Quick Reference 2491–2592 | Closes central case with rejected completion, repair and refreshed evidence; lookup tools preserve prior explanations | 2497–2510 | 2506–2510, 2562–2589 | retain; concise lookup material is intentional and supported by preceding chapters. |
| References 2593–2644 | Further verification and dated claim provenance | 2595–2644 | 2562–2589 | retain as reference; freshness survey belongs to main/research worker. |

## Route transition evidence

All transitions are illustrative. Each row states the decision/result handed to the next step; none claims independent operation execution.

| route_id | concept_id(s) | transition (from to) | linked input and reader operation | intermediate reasoning or decision | result | interpretation | material limitation | execution status | gap and reader consequence |
|---|---|---|---|---|---|---|---|---|---|---|
| shared-contract | layers | Request→diagnosed layer | Inspect failed-test alternatives 103–125 | Distinguish model, discovery, cwd, runtime and authority 109–125 | Layer-specific diagnosis leads to inspection 360–407 | Repair relevant layer 289–303 | Approval does not grant reach 121–125 | illustrative | No depth gap. |
| shared-contract | instruction-discovery | Inspection→shared contract | Select canonical policy and import/fallback 684–775 | Competing AGENTS defeats fallback; prose pointer is not include 746–779 | Selected contract feeds smoke prompt 785–791 | Compare behaviour and loading evidence 793 | Cwd/trust/byte limit/provenance uncertain 775–781 | illustrative | D4 resolved at 567; no missing link. |
| configuration | config-ownership | Intended preference→durable repair | Compare source/reference/live 911–922 | Agreeing live/reference can conceal stale source 913–920 | Correct owned source keys and recheck both pairs 922 | File agreement feeds effective-setting diagnosis | Preserve unrelated desktop keys 922–926 | illustrative | No local gap. |
| configuration | effective-settings | Repaired files→project conflict | Compute project Terra overriding user Sol 941–950 | Developer retains project policy and authorises session override 952 | Authorised override supplies intended strong coordinator; runtime unknown 952/956 | Chosen override feeds dispatch at 1001 | Requirements/session/agent controls separate 954–956 | illustrative | D1 resolved: 952 and 1001 choose and reuse authorised branch; unavailable override stops work. |
| coordinated-delivery | role-routing | Task→roles | Define scope/outputs/acceptance 999–1001 | Coordinator resolves read-only investigations before sole writer 1292 | Role contract feeds dependency investigation 1853–1859 | Allocation follows responsibility 985–995 | Tightly coupled work may remain local 1001 | illustrative | D1 resolved by explicit incoming override at 952/1001. |
| coordinated-delivery | delegation-lifecycle | Capacity refusal→recovery | Three open threads, two Done, fourth refused 1843 | Preserve findings, close only if supported | Freed slot or supported reuse/existing-session fallback 1843–1845 | Refusal is lifecycle evidence | Waiting does not prove release 1845 | illustrative | No depth gap. |
| coordinated-delivery | isolation-authority | No-edit contract→enforced reach | Inspect role prompt 1853–1859 and parent authority 1862 | Prompt/worktree do not enforce resource boundary | Choose restricted session/process and inspect external tools 1862 | Worktree prevents collisions 1298 | External tools need separate controls 1934–1936 | illustrative | D2 resolved: 2357 includes required generated HTML/PDF. |
| coordinated-delivery | role-routing,review-acceptance | Investigation→candidate | Compare host-PDF and shared-container routes 1003–1009 | Redirect target only if shared route already supplies both 1011 | Candidate enters ledger 2499–2504 | Trace supports proposal, not success 1011 | False premise/shared-file/runtime stop 1011–1013 | illustrative | No further depth gap; pseudocode fits coordination promise. |
| coordinated-delivery | review-acceptance | Candidate→revised evidence | Check missing output inspection 2499–2506 | Reject completion and request actual inspection 2506 | Clipped table repaired, both outputs regenerated/reinspected 2508 | Integrated records support reviewable candidate 2508 | No actual run or automatic commit authority 2508–2510 | illustrative | Complete rejection→repair loop retained; D2 scope resolved at 2357. |
| migration | integration-translation | Existing setup→shared procedure | Inspect explicit-only skill and post-edit hook 1345–1386 | Move body; preserve native selection controls 1390–1428 | Shared runner/destination adapter 1432–1471 | Separate procedure, trigger and authority 1473–1479 | Matchers miss shell/external writes 1386/1469 | illustrative | No gap after rereading worked alternative and updated hook/skill guidance. |
| migration | integration-translation | Adapters→acceptance evidence | Inspect expected probes 1483–1496 | Native discovery, runner, event and no-edit evidence differ | Interpreted migration outcome 1498 | Direct pass/catalogue listing prove limited facts 1498 | Expected conditions are not observed passes 1483 | illustrative | No runtime migration claimed. |
| evidence-handoff | durable-handoff | Candidate/blocker→continuation | Inspect current tree and note 1203–1232/2510 | Record revision, paths, exact results and next authority | Next harness can inspect/rerun/finish 2510 | Durable facts replace inaccessible conversation 1222–1232 | Resume not guaranteed repository state 1203–1206 | illustrative | No depth gap. |
| evidence-handoff | workflow-evaluation | Run record→routing judgement | Equal starts/contracts 2387–2401; per-run record 2442–2462 | Correctness/safety before time; separate review burden 2403–2436 | Interpret fictional comparison narrowly 2465–2474 | Evidence can change routing, not prove universal winner | Small samples and infrastructure limits 2436 | illustrative | No measurement or model superiority inferred. |

## Adversarial depth gate

Every row was assessed for actual teaching, not table population or passing code. All twelve IDs and tiers match the brief; no scope demotion was used to clear findings.

| route_id | route tier | concept_id | explanation locator | example/action locator | interpretation locator | limitation locator | evidence revision | reviewer | status | finding | scope decision |
|---|---|---|---|---|---|---|---|---|---|---|---|
| shared-contract | primary | layers | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:53 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:103 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:301 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:121 | 3015a5979e88f836e1045a22d4db763542de0070 | Codex, 7 December 2026 | verified | Layer-specific diagnosis separates reasoning, discovery, runtime and authority. | Retain declared route/tier and illustrative boundary. |
| shared-contract | primary | instruction-discovery | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:686 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:741 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:793 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:775 | 3015a5979e88f836e1045a22d4db763542de0070 | Codex, 7 December 2026 | verified | Imports, competing-file fallback and provenance/behaviour smoke check teach actual discovery; D4 qualified. | Retain declared route/tier and illustrative boundary. |
| configuration | primary | config-ownership | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:911 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:915 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:922 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:922 | 3015a5979e88f836e1045a22d4db763542de0070 | Codex, 7 December 2026 | verified | Both adjacent comparisons expose stale upstream source; owned-key correction preserves unrelated live settings. | Retain declared route/tier and illustrative boundary. |
| configuration | primary | effective-settings | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:941 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:943 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:952 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:954 | 3015a5979e88f836e1045a22d4db763542de0070 | Codex, 7 December 2026 | verified | Project override is computed, then authorised session override supplies explicit next decision; runtime remains unknown. | Retain declared route/tier and illustrative boundary. |
| coordinated-delivery | primary | role-routing | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:985 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1001 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1011 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1013 | 3015a5979e88f836e1045a22d4db763542de0070 | Codex, 7 December 2026 | verified | Role contracts follow the authorised selection and conditional dependency decision; recommendation is not a benchmark. | Retain declared route/tier and illustrative boundary. |
| coordinated-delivery | primary | delegation-lifecycle | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1841 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1843 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1845 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1829 | 3015a5979e88f836e1045a22d4db763542de0070 | Codex, 7 December 2026 | verified | Concrete open-thread refusal, evidence preservation and supported close/reuse/existing-session recovery form complete loop. | Retain declared route/tier and illustrative boundary. |
| coordinated-delivery | primary | isolation-authority | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1868 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1854 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1862 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1936 | 3015a5979e88f836e1045a22d4db763542de0070 | Codex, 7 December 2026 | verified | Prompt/worktree are advisory scope and collision controls; enforced reach/external authority separate; output scope corrected. | Retain declared route/tier and illustrative boundary. |
| coordinated-delivery | primary | review-acceptance | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:995 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:2506 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:2508 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1021 | 3015a5979e88f836e1045a22d4db763542de0070 | Codex, 7 December 2026 | verified | Missing inspection rejects completion; repair requires regeneration/reinspection; commit authority remains separate. | Retain declared route/tier and illustrative boundary. |
| migration | alternative | integration-translation | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1332 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1390 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1498 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1495 | 3015a5979e88f836e1045a22d4db763542de0070 | Codex, 7 December 2026 | verified | Shared body, native explicit-only adapters, fixed runner, event feedback and CI gate lead to interpreted expected probes. | Retain declared route/tier and illustrative boundary. |
| evidence-handoff | primary | durable-handoff | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1208 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1215 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:2510 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1203 | 3015a5979e88f836e1045a22d4db763542de0070 | Codex, 7 December 2026 | verified | Files and factual checkpoint support accepted or blocked continuation without shared transcripts. | Retain declared route/tier and illustrative boundary. |
| evidence-handoff | primary | workflow-evaluation | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:2387 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:2443 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:2467 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:2436 | 3015a5979e88f836e1045a22d4db763542de0070 | Codex, 7 December 2026 | verified | Equal starts, correctness/safety and review burden support narrow interpretation of fictional outcomes. | Retain declared route/tier and illustrative boundary. |
| reference | reference-only | catalogue-and-surfaces | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:970 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:972 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:1027 | primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md:2587 | 3015a5979e88f836e1045a22d4db763542de0070 | Codex, 7 December 2026 | verified | Updated dated lookup and corrected feature details remain documentation guidance, not access or parity proof. | Retain declared route/tier and illustrative boundary. |

## Current semantic locator and route review

The reviewer read the current source in full, compared the #743 source diff with surrounding discovery and bridge guidance, and inspected every depth-row explanation, example/action, interpretation and limitation at the current revision. The prior layer example now points to 103, configuration ownership limitation to 922, and the worktree, handoff and evaluation examples to the first content lines inside their fences (1854, 1215 and 2443). Other mappings still identify the relevant passage. The shared-contract path connects native discovery (648–725), choice of import or fallback (736–775), a provenance and behaviour check (777–793), and its limit; the changed empty-file fixture is a prompt-assembly observation, not a behaviour test. Configuration moves from stale durable source (911–922) through the authorised session override (941–956); delegated build evidence and rejection of missing visual inspection connect 999–1023 to 2495–2510. The migration alternative carries its fixed input and procedure through runner, event adapters, expected probes and interpretation at 1343–1498. All case operations remain illustrative, including its inputs and acceptance outcomes. No snippets, live account, deployment, remote access or permission probe were executed by this review. These row checks are complemented by the current outline and reader-scale judgement above. `just primer-audit primer_codex_for_claude_code_users` passed its structural validators, pinned build/render, freshness, scoped Markdown and offline link checks; `just check` passed before this audit-only update. The regenerated PDF had identical extracted layout text and matching 95-page, letter-size, untagged metadata to the committed PDF, with a different creation date; the committed PDF was restored. `just lint-links-online primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md` reported 79 URLs, 70 successes, nine redirects and no errors. Automated success does not substitute for the structural judgement above.

## Freshness scope and residual limits

The documentation researcher read the entire source and companions, then mapped volatile topics to primary documentation on 19 November. This reviewer has inspected that evidence map, not independently reopened all its links. The detailed research record is `.scratch/2026-11-19-codex-current-audit.md`; preserve essential topic/source/result boundaries here in this tracked audit.

| Topic and current location | Primary evidence and current finding | Method and limit |
|---|---|---|
| Installation/surfaces1–510 | Local CLI 0.169.0 version/help; [CLI reference](https://learn.chatgpt.com/docs/cli/reference), [worktrees](https://learn.chatgpt.com/docs/environments/git-worktrees) | Help inspection; no login/session/client behaviour. |
| Discovery511–826 | [Claude memory](https://code.claude.com/docs/en/memory), [Codex discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md): managed-file exclusion and4MiB skip corrections; version/first-session qualifications | Documentation; no two-client loading/provenance test. |
| Generation827–900 | [Ruler README](https://github.com/intellectronica/ruler): skills default enabled, agents disabled, MCP merge/backup defaults; unsupported rankings removed | Documentation; no generator/dry-run. Counts self-reported; no retrospective historical-count proof. |
| Configuration901–957/subagents1819–1865 | [Config basics](https://learn.chatgpt.com/docs/config-file/config-basic), [reference](https://learn.chatgpt.com/docs/config-file/config-reference), [subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents): trust, precedence, review scope, open-thread limit/inheritance supported | Documentation; no fresh parse, deployment, runtime selection or lifecycle/enforcement test. |
| Models958–1038 | [Models](https://learn.chatgpt.com/docs/models), [changelog](https://learn.chatgpt.com/docs/changelog): add6.2 generation; keep illustrative dated selections separate | Vendor guidance, no entitlement/benchmark/billing test. |
| History1039–1233 | CLI reference; [API conversation state](https://developers.openai.com/api/docs/guides/conversation-state), [compaction](https://developers.openai.com/api/docs/guides/compaction), [Codex chat deletion](https://help.openai.com/en/articles/20001333-how-to-archive-and-delete-chats-in-codex) | Distinct storage/retention/import layers; no account/deletion/compaction operation. |
| Remote/data1234–1289 | [Claude remote](https://code.claude.com/docs/en/remote-control), [data](https://code.claude.com/docs/en/data-usage), [Codex connections](https://learn.chatgpt.com/docs/remote-connections), [environments](https://learn.chatgpt.com/docs/environments/modes), [auth](https://learn.chatgpt.com/docs/auth) | Current topical documentation; no connection/credential transfer/retention test. |
| Migration/hooks/skills1290–1715 | [Claude hooks](https://code.claude.com/docs/en/hooks), [skills](https://code.claude.com/docs/en/skills), [Codex hooks](https://learn.chatgpt.com/docs/hooks), [skills](https://learn.chatgpt.com/docs/build-skills), [import](https://learn.chatgpt.com/docs/import), [prompts](https://learn.chatgpt.com/docs/custom-prompts): hook authority/inventory, skill budget/preload and prompt syntax corrections | No native import, activation, hook event/trust test; fixture remains illustrative. |
| MCP1716–1818 | [Codex MCP](https://learn.chatgpt.com/docs/extend/mcp), [Claude MCP](https://code.claude.com/docs/en/mcp), CLI reference: removed mcp-server; malformed remote entry emits diagnostic | Documentation/fresh manual comparison; no server/auth/endpoint test; app server not certified as drop-in. |
| Security1866–1998 | [Codex security](https://learn.chatgpt.com/docs/agent-approvals-security), [sandbox](https://learn.chatgpt.com/docs/sandboxing), config reference, [Claude sandbox](https://code.claude.com/docs/en/sandboxing) | Listed controls and tool scope checked; no actual allowed/blocked probe. Example not exhaustive policy manual. |
| Prompts/evaluation1999–2644 | Recommendations and fictional records, dependent mechanics checked above | No measured model ranking or workflow saving. Refresh verification snapshot only for checked topics. |

## Published snippets and execution provenance

| Published snippet | Status | What source review establishes | Limit |
|---|---|---|---|
| Bridges/configuration/agent TOML | illustrative | Intended discovery/configuration decision and stated assumptions | No new parse or deployed schema/effective selection test. Historical eight-fence parse is not fresh evidence. |
| Build dependency trace1005–1009 | illustrative | Conditional coordination decision, explicitly pseudocode | No runnable recipe fixture or actual repair. |
| Hook/skill migration1343–1498 | illustrative | Fixed runner, native adapters, expected probes and interpretation | No activation/event delivery/CI/enforcement execution. |
| Shell/worktree/MCP commands | illustrative | Operating sequence and authority caveats | No cleanup, connection, external write or service probe. |
| Evaluation YAML2442–2462 | illustrative | Per-run fields and narrow fictional interpretation | No measured run. |

## Revision-triggered second audit

| Previous and current revisions | Changed artefacts and exact passages | Affected route/concept evidence | Reviewer/method/result | Remaining consequence |
|---|---|---|---|---|
| Baseline48562529→content 7df2e25 | Source, Justfile date, case, HTML/PDF. Source changed at5/47,567–717,835–863,952/970–1001,1236,1525–1663,1753/1794–1815,1913/1934,2357,2564–2595 | instruction-discovery, effective-settings, role-routing, isolation-authority, review-acceptance, integration-translation, catalogue-and-surfaces; dependent case/handoff preserved | Reviewer read complete 388-line diff, changed prose with surrounding passages, full migration alternative and dependent configuration/dispatch/lifecycle/acceptance paths. D1–D4 close; source/case meaning and remaining limits coherent. | Content pass; final check suite/binding remains coordinator-owned. |
| Baseline source evidence→current unchanged passages | Layer diagnosis, first-session experiment, deterministic runner, lifecycle recovery, handoff and evaluation | All stable concepts and five taught routes | Complete baseline reading plus exact unchanged-text/diff comparison; current locators relocated and checked nonblank. Retained teaching remains applicable, not silently promoted runtime evidence. | No scenario execution inferred. |

## Retained and newly reviewed evidence

| Evidence | Provenance and reason | Current limit |
|---|---|---|
| Prior full audit/release history | Previous tracked audit at baseline 48562529; subsequent historical policy/release record at planning parent 89bde990. Git retains original revisions and commands rather than bulk duplication here. | Prior syntax/render/release passes are historical, not refreshed tests. |
| Whole-source teaching judgement | Complete baseline read plus independent committed differential/dependent-route review at 7df2e25 | Current source content pass; not exhaustive live compatibility certification. |
| Fresh documentation map | Separate researcher's complete source/topic review, primary pages/manual and local CLI 0.169.0 help on 19 November | Reviewer reconciled supplied map with actual source edits; did not independently reopen every reference. |
| Publication evidence | Main's current build/render/scoped-lint logs and sampled visual report, against content committed at 7df2e25 | Coordinator's final complete suite and binding checks still pending. |

## Reconcile earlier findings

| Earlier finding | Current status | Exact evidence |
|---|---|---|
| D1 unresolved project selection before dispatch | resolved | 952 authorises session override while retaining project policy;1001 explicitly consumes decision and leaves runtime unknown when not observable. |
| D2 scope prompt excluded required output changes | resolved | 2357 now permits source, Justfile and required HTML/PDF, matching 999/1018/2371. |
| D3 universal hook prevention claim | resolved | 1657–1663 limits initial prevention to supported matched calls, separates PermissionRequest and post-result flow control, preserves no-rollback limit;1471 still explains CI enforcement. |
| D4 generic override-file guidance | resolved | 567 labels Codex-specific native option, consistent with698. |
| Older first-draft precedence/lifecycle/staging gaps | resolved before this refresh and retained | 941–956,1292,1843–1845 retain worked explanations rather than generic advice. |
| Current freshness defects | resolved within documented scope | 604/678–717,835–863,970–981,1525,1574/1599–1620,1639–1663,1753,1794–1815. No tested deployment implied. |

## Publication and representative sampling

Main reports current pinned-container `just --justfile primer_codex_for_claude_code_users/Justfile all` and `just render-qa primer_codex_for_claude_code_users` passed. Logs are `.scratch/refresh-2026-11-19/codex-build.log` and `codex-render-qa.log`; generated report is `.scratch/render-qa/primer_codex_for_claude_code_users/report.md`. The report provenance names pre-content HEAD 89bde990 and the working source/output files subsequently committed at 7df2e25. Pandoc 3.11 uses image identity 61d7d31cd74fba20b6ac708c108fa8879f3a7106b9f0226f30debe2be130771a; Poppler 25.12.0 supplies PDF metadata/text/raster tools. Main reports all 412 baseline HTML IDs preserved, no duplicates and deterministic publication semantics passing. This reviewer read the logs/report and source evidence; page images were inspected by main.

| Sample | Risk/method | Result and limit |
|---|---|---|
| Opening1–49 | Reader promise and verification scope reread | Pass; no runtime/empirical claim. |
| Difficult configuration941–956 and model allocation999–1023 | Follow project conflict→authorised override→dispatch→conditional repair | Pass; D1 resolved, runtime remains unknown. |
| Worked migration1343–1498 plus revised guidance1574–1663 | Reconcile native discovery, fixed runner, feedback, enforcement and expected probes | Pass within illustrative scope, no native execution. |
| Practical case2497–2510 | Check missing-QA rejection, clipped-table repair and renewed inspection | Pass; concrete interpretation, no unconditional release. |
| PDFp 1 opening; p23 instruction table; p33 model table | Main opened actual raster pages | Pass, no observed clipping reported. |
| PDFp 51 migration code; p61 changed hook prose/TOML; fallbackp 46 | Main inspected actual code/table/prose pages | Pass, legible/no clipping reported; p46 is supplementary rather than figure evidence. |
| Figure/equation | Source has none | Not applicable, not a simulated pass. |

Current scoped `just lint-md primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.md` and `just lint-links primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.html README.md` pass with zero enforced/advisory findings; reviewer inspected their logs. Links are offline checks, not exhaustive online reference verification. Main's spelling passes; prose has one false-positive advisory for “agents currently working” at 939; the final complete checks are reported separately when complete.

The shared rendering/navigation components are unchanged, so interactive checks are advisory under `maintenance/docs/publication-accessibility.md` for this ordinary content correction. Keyboard, no-JavaScript, browser accessibility-tree and screen-reader traversal were **not performed**. 412 preserved IDs do not prove focus, scrolling or assistive behaviour. PDF remains an **untagged print companion**; no PDF/UA or tagged reading-order claim.

## Historical release readiness checklist

| Gate | Decision | Evidence/limitation |
|---|---|---|
| Brief/audit binding | pass | Tracked brief and audit bind 7df2e25; structural and Git-backed validators pass. |
| Route/concept gate | pass | All 12 stable concepts and five taught routes substantively reviewed; D1–D4 resolved without demotion. |
| Locator validity | pass | Exact source passages at reviewed commit; structural and Git-backed primer audit checks pass. |
| Examples | illustrative only | No fresh parse/runtime test claimed; no executable manifest promised. |
| Rendered outputs | pass current scoped evidence | Pinned all/render-qa and page samples reported above; final complete suite passed as recorded in Coordinator Final Verification. |
| Accessibility | pass applicable scoped evidence | Deterministic structure and reported visual sample pass; interactive checks unperformed/advisory; PDF untagged. |
| Sources | pass scoped documentation review | Topic/source/result map plus actual edited-claim reconciliation; runtime/account/historical limits explicit. |
| Links | pass scoped offline | Current source Markdown and HTML/README link logs zero findings. |
| Revision review | pass | Actual changed passages/case/dependent transitions and retained evidence distinguished above. |
| Handoff | ready | Main completed binding, complete checks and output evidence; reviewable PR follows. CI and merge remain separate. |

- Content gate: **pass**
- Release readiness: **ready**

## Execution and render evidence

- Reviewer performed full baseline source/companion reading, committed diff and dependent-route reading, Git/status/SHA256 and locator inspection; a structural check against a temporary brief copy bound to 7df2e25 passed; the real tracked brief/Git-backed checks are recorded by coordinator after binding.
- Teaching transitions and all snippets remain illustrative. Examples executed: none. Examples freshly parsed: none. Historical eight-TOML syntax result is not fresh evidence.
- Researcher inspected CLI 0.169.0 version/help and primary docs/manual. Main built this publication and inspected pages listed above; that does not execute the teaching case.
- No model/account, native hook/skill/import, permission boundary, remote connection, retention/deletion or comparative workflow test was performed. No empirical ranking/savings claim.
- Stop boundary: current content judgement and audit handed back to main; final complete checks and release readiness were completed in Coordinator Final Verification. No tests, policy or validator changed to bypass evidence requirements.

## Pilot learning

Two cross-section inconsistencies escaped earlier content passes despite substantial local teaching: an unresolved configuration choice and a scope prompt omitting required generated outputs. Both are repaired with explicit decisions, not token depth additions. No fixed word/heading quota or structural rewrite was needed. Historical records remain available in Git; no unperformed check became a pass.

## Coordinator Final Verification

The coordinator bound the tracked brief/checkpoint to 7df2e25 and ran `python3 -I maintenance/scripts/check/primer_evidence.py <brief> <audit>` and `python3 -I maintenance/scripts/check/primer_audit.py --repo-root . --project primer_codex_for_claude_code_users`: both passed. `just primer-audit primer_codex_for_claude_code_users`, `just lint-changed`, `just check`, and `git diff --check` passed. The complete primer pipeline repeated the pinned build/render QA, freshness, source/audit Markdown and offline HTML links. The final rebuild preserved source and HTML bytes and produced identical extracted PDF text; the same reviewed source/template and sampled layout apply. A full binary diff was not used as verification. `just check` included README consistency and source/output freshness; `just lint-changed` included 59 HTML/README offline link targets with zero link findings. The sole source prose advisory, agents currently working, describes agent activity and is retained.

Reviewed brief changes replace historical-current readiness prose with the fresh five-route checkpoint, preserve all twelve concepts/tiers and change no reader-facing scope. Audit-only binding and verification updates do not add execution claims. Prior pending-check statements in the review narrative describe the state at independent review; this final verification resolves those named publication and binding checks. No interactive or account test was added.

Pre-merge editorial review, 19 November 2026: source unchanged from 7df2e25; independent reviewer confirmed no substantive blocker or execution overclaim. Reconciled stale pending-check wording with the completed coordinator verification; no concept, route, tier, source claim or output changed.

## Publication Date Reconciliation (#1058), 20 December 2026

The published review date is now 7 December 2026, supported by the #743 complete source and locator review recorded above. The date was corrected in the Justfile; the reviewed Markdown source, brief and source revision remain unchanged. The earlier review, source and output evidence above retains its original scope and revision.

The pinned Pandoc 3.11 image (`sha256:239428f1d61de725be479c72ada0bbe146a313791ee2d68333114b6c623ad771`) rebuilt the publication via `just all` and `just render-qa primer_codex_for_claude_code_users` passed. Relative to the pre-update tree (`1b4bd032`), the HTML differs only in the date and the PDF's `pdftotext -layout` differs only in the opening date. Visual inspection of PDF physical pages 1, 11, 13 and 47 found legible content. At 80 dpi, raster comparison with the prior PDF found identical sampled non-opening pages and a difference confined to the date on page 1. Scoped offline links passed. The published output hashes are

- HTML SHA-256 `42134372d2c4ec22f73c792ea77dd5e5fcbcfc9e1170a121698ab68444bba016`
- PDF SHA-256 `3f12eab66f4be0b19e6d320ddf64166e0c19a1d98a1e607d6c74e9da4376340a`

This scoped publication check leaves the substantive review judgements at their earlier recorded revisions. Interactive accessibility and example execution were not repeated; the PDF remains untagged.
