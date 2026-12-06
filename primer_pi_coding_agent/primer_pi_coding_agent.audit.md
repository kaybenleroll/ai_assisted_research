# Primer audit: Pi Coding Agent

- Issue and milestone: #442; current-documentation refresh after Codex #441.
- Audit revision: pi-protected-baseline-791-v1.
- Audit schema: 2
- Source revision: 677c062ccb8e50b790d52cc09c8d976c459265c3
- Reviewed revision: 677c062ccb8e50b790d52cc09c8d976c459265c3
- Source SHA256: 15cc80adc4515869b6bec5f2d2700919f7adac28dca0ce76285c2a85d9e49688.
- Tracked path: primer_pi_coding_agent/primer_pi_coding_agent.audit.md
- Starting branch: docs/442-pi-current-refresh.
- Reviewer(s): Codex independent content reviewer, gpt-6.1-sol/high; separate documentation researcher and publication coordinator.
- Date: 2026-11-19.
- Brief reviewed: primer_pi_coding_agent/primer_pi_coding_agent.brief.md, pi-comparison-placement-v2.
- Core-concept depth matrix: brief pi-comparison-placement-v2; all nine stable IDs and unchanged tiers (eight primary, one reference-only).
- Teaching-case contract: primer_pi_coding_agent/primer_pi_coding_agent.case.md.
- Review boundary: complete 1022-line baseline source and complete brief/case/research evidence read; complete refreshed diff, changed passages and dependent routes reviewed at 340fc52, then final three source corrections reread at c193c88. Current primary-documentation and synthetic RPC evidence supplied by separate researcher/main. No live Pi/provider, package-security or complete Rocker execution.
- Readiness decision: not-ready

**Historical #442 decision: content gate passed and release readiness was ready**, following the coordinator’s verification recorded below. The current #473/#474 source review is recorded below; release readiness follows the final integration checks recorded below. Earlier pending statements describe the independent reviewer’s draft checkpoint and are superseded by that verification. All eight primary routes supply actual reasoning, action, interpreted result and material limit. Historical review line ranges below refer to their stated original revisions; the depth matrix and #475 reconciliation record current locators. Current output checks and synthetic protocol tests do not certify live provider behaviour or execute the illustrative Rocker case.

## Post-merge provenance repair (#882)

The #881 squash merge made pre-merge commit `e1662aa9fb32bfdf57b793eb0b1f38bdf64507a5` unreachable in a fresh single-branch checkout, so its revision-bound audit failed. `git diff --exit-code e1662aa9fb32bfdf57b793eb0b1f38bdf64507a5 677c062ccb8e50b790d52cc09c8d976c459265c3 -- primer_pi_coding_agent/primer_pi_coding_agent.md primer_pi_coding_agent/primer_pi_coding_agent.html primer_pi_coding_agent/primer_pi_coding_agent.pdf` returned zero in the preserved branch checkout. The brief, audit and row metadata now bind to reachable merge commit `677c062ccb8e50b790d52cc09c8d976c459265c3`; the original review was performed at `e1662aa`, as recorded below. This metadata correction does not change content or renew the historical review. Formal readiness remains not-ready.

## Bounded #791 revision (6 December 2026)

Source `e1662aa9fb32bfdf57b793eb0b1f38bdf64507a5` compared with `d611ac5eb8c6174d167c5ce2fd89c6e24d8e1da3`: the protected set and external pre-session baseline are specified at 822; committed, staged, unstaged, untracked and ignored states are inspected separately at 948–963. This corrects the #707 finding for the `containment` and `rocker` transitions. The first-run baseline check at 142–150 and safety boundary at 694–750 remain applicable; Pi runs on the host and a Git check does not enforce containment or detect temporary changes later reversed. The full Rocker implementation and Pi were not run. Earlier whole-document review and its source-read coverage below are historical at `d611ac5`, not a new whole-document audit. Independent scoped source and visual review is recorded below; whole-document formal review and integration checks remain outstanding, so release readiness is not-ready.

In a disposable Git repository, changing and staging `Containerfile` was exposed by `git diff --cached HEAD`; committing it left ordinary `git status --short` and `git diff` empty, while `git diff "$baseline" HEAD` named the file. An ignored addition under `data/raw/` appeared in `git status --short --untracked-files=all --ignored -- data/raw/`. This exercises Git state detection, not a live Pi session. Git's [diff](https://git-scm.com/docs/git-diff) and [status](https://git-scm.com/docs/git-status) documentation describes the compared states and ignored-file reporting. The two #707 semantic locator corrections map `trust-isolation` action to the container invocation at 737 and `reproducible-case` interpretation to 961. Unchanged rows retain earlier review provenance. Comparison locators shifted by 13 lines; no route or tier changed.

### Independent review and scoped validation

At source/output commit `e1662aa9fb32bfdf57b793eb0b1f38bdf64507a5`, the independent coordinator reviewed the changed procedure and PDF physical pages 34 and 37–38, including the affected page break. The procedure addresses the baseline, committed, staged, unstaged and ignored-file failure modes; the sampled pages passed visual inspection. This is not a full-document or interactive accessibility review. The PDF has 44 pages and is not tagged.

The implementer separately inspected all nine retained matrix rows and their explanation, action, interpretation and limitation locators at `e1662aa`; the two #707 semantic corrections and shifted comparison locators above correspond to their described roles. This checks the mappings, not the whole-document depth judgement. Unchanged content and historical execution evidence retain their earlier provenance; the `677c062` row revision identifies the identical merged source, not a new whole-document audit.

In the isolated full checkout, `TMPDIR="$PWD/.scratch" just primer-audit primer_pi_coding_agent` passed the evidence and Git-backed revision checks, pinned build, automated render QA, freshness, Markdown and offline links. The image ID was `61d7d31cd74fba20b6ac708c108fa8879f3a7106b9f0226f30debe2be130771a`, digest `sha256:239428f1d61de725be479c72ada0bbe146a313791ee2d68333114b6c623ad771`. The rebuild PDF differed in binary but its extracted text matched the committed PDF; the committed output was retained. Offline links are not a live link check. The scoped correction does not itself constitute a substantial revision or a formal readiness claim; the current-source full audit and outline review remain unperformed and formal readiness remains not-ready.

## Bounded #645 revision review (29 November 2026)

At source `ac3f75b7eaeb24a13f6fa73aebf496cfb012ccae`, reviewed the changed model-selection statement (line 213) and telemetry/containment passage (line 750), including their surrounding provider and tool/network boundaries. The [Pi 1.7.0 release notes](https://pi.dev/changelog/releases/1.7.0) confirm removal of install/update reporting, the setting and environment variable. The older 1.5.2 statement is explicitly dated; removal is not treated as proof of no other network traffic. The affected `models`/`provider-auth` and `containment`/`trust-isolation` routes retain their existing teaching and stable IDs. Line numbers are unchanged; matrix revision bindings below identify the current source, while the unchanged rows retain their original `2459537` review provenance rather than claiming a fresh whole-document review. This was a release-note and changed-passage check, not a live Pi 1.7.0 network capture, provider execution, or a comprehensive product refresh. Existing readiness and other route findings are historical; current release readiness requires integration checks.

## Revision review: mount quoting and PDF spacing (#686 and #688)

Source and outputs reviewed at `d611ac5eb8c6174d167c5ce2fd89c6e24d8e1da3`, compared with `ac3f75b7eaeb24a13f6fa73aebf496cfb012ccae`. The bounded change affects `rocker` / `reproducible-case`: the image reference at lines 888–892 is split by a shell continuation, and the Justfile at 905–936 exports `ROOT` and expands it inside double quotes. The following paragraph explains the colon limitation. The prewritten fixture, comparator and host/container limitations remain at 754–818 and 940–953. The line insertion shifts later locators by one; the reference-only comparison row has been corrected. No route, concept, tier or reader promise changed.

The reviewer read all 1,087 lines in contiguous batches and followed the case contract from input and hand-calculated output through protected comparator, commands and conditional acceptance. All nine matrix rows and all four named locators in each row were inspected for their described meaning, separately from mechanical reachability. The first-run, authentication, RPC, customisation, research, sessions, containment and comparison passages remain substantively unchanged. Prior content findings and historical execution evidence are retained as historical evidence, not described as rerun. The section boundaries and hierarchy in the outline review remain applicable: the source change is within the Rocker child section and does not move a heading; comparison and reference lines after the inserted line are one line later. The journey remains orientation and harness → supervised first run → provider and automation choices → capabilities and research → sessions and containment → case → comparison and lookup. Keeping comparison after the case preserves the safety-to-case dependency; moving it into reference would hide the migration landmark. No new structural defect was found.

For #686, the extracted current Justfile was run with a stub `podman` from a temporary directory whose name contained spaces, quotes, a glob and literal `$(touch PWNED)`. `just test-python` returned zero, each input mount was one argument containing the literal path, and no marker appeared. This tests shell argument construction, not Podman mounts. The full project remains illustrative and was not run. For #688, `just --justfile primer_pi_coding_agent/Justfile all` rendered HTML and PDF in the repository Podman image. PDF rasters at pages 33–39 of the spacing build were inspected, including the formerly overlapping blocks on 35, the Justfile on 36, and comparison table on 38. The digest was then wrapped to avoid the right margin; page 35 was inspected again after the final build. Opening page 1 and code page 19 were inspected in the preceding layout build. This is a visual sample, not an exhaustive page review; the PDF is untagged. No interactive accessibility, live Pi/provider, full Rocker or external package-security check was performed.

The advisory `python3 -I maintenance/scripts/check/primer_outline_compare.py primer_pi_coding_agent/primer_pi_coding_agent.md primer_pi_coding_agent/primer_pi_coding_agent.html` found no H2/H3 candidate differences; rendered contents were checked against the source. `just primer-audit primer_pi_coding_agent` passed in `/tmp/pi-686-audit-check`, a standalone Git-backed clone with the current brief and audit draft: structural and revision checks, pinned HTML/PDF rebuild, render QA, freshness, scoped Markdown and offline links. The first run in the linked worktree passed the evidence checks and render, then failed because freshness looked for a missing worktree `packed-refs`; the standalone result supersedes that environment-specific failure. The rebuild produced PDF timestamp drift; the committed PDF was retained. Content and structure gates pass for the stated reader promise; the subsequent CI and readiness status is recorded below.

### Final committed-evidence verification

At evidence commit `9e6a056de1b4eb0de88a867e792e5306e652359b`, a fresh standalone Git-backed clone passed `just primer-audit primer_pi_coding_agent`, including the brief/audit evidence and revision checks, pinned build, render QA, freshness, scoped Markdown and offline links. The rebuilt HTML and tracked evidence matched the commit. The PDF binary differed in the clone; both versions had 43 pages, creation times differed, and `pdftotext` output compared equal with `cmp`. This establishes text equivalence, not pixel identity. `git diff --check` passed. The publication coordinator reports that independent review of the evidence and affected PDF passed; that report is separate from the checks above. The publication coordinator reports CI passed at `224407b4ec2bb6ba3e84217d023af1ba2449e4ba`. The evidence is ready for merge subject to CI on this subsequent evidence-only update and final main integration; neither has yet been completed.

## Whole-document review

| Area | Scope and method | Exact evidence or location | Status | Finding or gap | Disposition |
|---|---|---|---|---|---|
| Brief coverage/scope | Complete baseline reading, current diff and nine-ID comparison | 5–21;127–233;235–380;382–746;774–973 | verified | Existing explanation, examples, recipes and reference routes retained; no route demoted to clear a finding. | Retain nine IDs/tiers and declared illustrative scope. |
| Technical claims | Full inventory plus separate primary-documentation comparison | 178–180;263–380;466;517;661–663;784–840 | verified | Credential/schema/error/lifecycle/compaction claims corrected within supported scope; fixture arithmetic checked by inspection. | No exhaustive implementation/billing/runtime guarantee. |
| Sources/freshness | Researcher's source map and actual edited-claim reconciliation | 3/11; documentation map below | verified | Pi 1.5.2 documentation baseline and latest-doc redirects explicit; exact historical version examples remain dated. | Preserve package, registry and provider limits separately. |
| Explanatory depth/prerequisites | Continuous reading, all primary paths and concept gate | Section and transition tables below | verified | Baseline RPC and case construction/acceptance gaps resolved in actual prose/code. | Retain complete worked paths and boundary explanations. |
| Structure/dependency order | Full outline and section-boundary review | 23–101;161–233;382–688;690–973 | verified | Harness model precedes tools/provider choices; minimal customisation synthesis follows examples; safety prepares concrete case. | No broad consolidation needed; reference branches intentionally concise. |
| Examples/interpretation | Automation state machine and fixture-to-acceptance trace | 265–380;820–840;844–869;923–973 | verified | Reader sees early/handled/error decisions, group arithmetic, independent expected result and conditional acceptance. | Fake-stream results are not actual Pi wire/provider tests; case missing assets explicit. |
| Applications/limits | Whole-source and dependent-path review | 141/153;207–233;267/361/380;702–746;776/917–973 | verified | Tool selection, process access, provider readiness, transcript sharing and host/analysis boundaries are distinct. | No claimed containment/security equivalence. |
| Tables/code/accessibility meaning | Source structure and current reported render evidence | 239–245;527–533;712–717;784–840;925–956 | verified | Tables support decisions; code fenced; no source figures/equations. | Output/visual evidence recorded separately; no interactive accessibility claim. |
| HTML/PDF/metadata | Main's current pinned build/render reports | Publication evidence below | verified | Required outputs regenerated; IDs retained and deterministic semantics pass as reported. | Final suite and final page observations remain coordinator-owned. |
| Residual uncertainty | Explicit scope reconciliation | 3/11,267/361/380,592/600–603,776/873/923/971–973 | verified | No live accounts, credentials, endpoint, extensions, sandbox, third-party source audit or full case run claimed. | Preserve limitations in release note. |

## Teaching-case trace

| Case stage | Source or section | Evidence and result | Execution status | Gap or limitation |
|---|---|---|---|---|
| Input/assumptions | 776,782–787,823–829 | Fictional five-row CSV, validation/grouping/sort/tolerance contract; host Pi versus analysis container. | illustrative | Missing cleaners/tests/comparator/locks listed before use. |
| Construction decision | 784–787,832,840 | Reject malformed/unknown/empty/nonnumeric required input; discard missing, group date/station; prewrite expected result and comparator. | illustrative | Not a supplied runnable implementation. |
| Intermediate representation | 832 | A's two valid readings total11.4, mean5.70, min5.10/max6.30; B one value gives3.40. | illustrative | Arithmetic hand-checked; no container calculation implied. |
| Stored/computed result | 833–837,840 | Independent expected CSV; hypothetical R/Python output paths consumed by comparator. | illustrative | Expected values are not observed generated files. |
| Reader operation | 844–869,873–918,925–969 | Assign bounded implementation, pin runtime/locks, run tests/pipeline under declared mounts, compare each output to independent expected file, inspect actual host diff. | illustrative | Reader supplies implementations/locks; image retrieval is not image execution. |
| Interpretation | 964–971 | Accept only after actual independent tests/comparison and protected-file review pass; disagreement or weakened gate cannot establish acceptance. | illustrative | One fixture and agent-authored tests do not prove universal correctness. |
| Failure/scope limit | 917–918,958–973 | Moving renv bootstrap, mounts/network/user and host agent authority constrain reproducibility/containment. | illustrative | No full current run; historical toy QA explicitly separate at923. |

## Brief and example traceability

| Promise | Actual teaching device | Interpretation and scope |
|---|---|---|
| first-run/models | Disposable controlled loop127–159; hosted/local/readiness path165–233 | Actual diff/tool evidence required, readiness not model/tool quality or billing proof. |
| automation | Mode comparison239–265; explicit single-prompt state machine267–359; SDK363–380 | Handled/started/queued, settlement and final stop separate; SDK prints text without claiming application success. |
| customisation/research | Minimal mechanism382–537; pinned source/search/browser choices539–636 | Guidance versus process code and data paths explained; package identity not source security review. |
| sessions/containment | Branch/summary/handoff642–688; trust/tool/OS and container choices690–746 | Disk history not model context, conversation branch not filesystem rollback, trust not sandbox. |
| rocker | Independent contract/input/expectation782–840 → bounded implementation844–869 → environment873–956 → actual acceptance964–973 | Supplies teaching design, not complete copy-and-run project or fresh execution. |
| comparison | Lookup748–772 | Bounded descriptions, no empirical ranking or uniform feature parity. |

## Reader-scale section depth

The complete baseline was read continuously, then changed passages and their dependent teaching paths were reread at the current revisions. Each section advances a distinct task or is retained for a deliberate orientation/reference/synthesis purpose. No word/heading quota was used.

| Major section / route hosts | Teaching job and reasoning spine | Application/interpretation | Material limit | Disposition |
|---|---|---|---|---|
| Short Version5–21 | Expert-reader orientation, scope and navigation | 13 | 15–21 | retain; retain clear illustrative/missing-assets scope and current verification boundary without adding headings. |
| How Pi Works23–101 | Model/harness/tools/environment → loop → minimalism rationale → migration mapping | 38–50,80–101 | 68–76,93–101 | retain; organising model precedes feature choices and historical design remains separate from current capability. |
| Installation103–159 | Install alternatives/platforms → controlled first loop → terminal steering | 129–153 | 123–125,141,159 | retain; action, expected evidence and layer-specific failure recovery are already substantial. |
| Models161–233 | Authentication precedence → hosted/local decision → protocol config/router → staged readiness | 178–188,207–233 | 180,207–209 | retain; local troubleshooting is dependency-led, not endpoint catalogue. |
| Non-interactive235–380 | Choose interface → command acceptance versus settlement → separate SDK embedding | 263–380 | 261,361,380 | retain; actual RPC state machine now teaches disposition, early settlement, final stop and failure/deadline; SDK remains explicitly minimal lifecycle illustration. |
| Customisation382–537 | Guidance→template→skill→code→package/MCP → minimal-mechanism decision | 386,466–537 | 487,503,517–523 | retain; error-result/schema correction preserves the concrete tool; examples and final synthesis prevent catalogue-only treatment. |
| Research539–636 | Known source before discovery → reviewed skill → hosted/browser alternatives → primary-source interpretation | 545–590,626–636 | 592–603 | retain; corrected source-review/browser claims, keep clear data paths and narrow-account limitations. |
| Sessions638–688 | Persistent tree → branch actions → compacted model context → private handoff → workflow | 659–688 | 661–667 | retain; concise commands and note complement actual explanation. |
| Safety690–746 | Trust versus tool exposure versus OS reach → choose boundary → credential/network/telemetry limits | 702–740 | 704–706,717,746 | retain; explains meaningful asymmetries, including host extensions outside Gondolin. |
| Comparison748–772 | Bounded migration lookup and implementation relationships | 762–772 | 766,772 | retain reference-only; no feature-rank expansion. |
| Rocker774–973 | Contract/input→independent expected result→bounded agent phases→pinned runtime→mounts→acceptance | 821–869,925–973 | 917–919,971–973 | retain; numeric contract, worked arithmetic, protected comparator/diff and historical/missing-assets scope now explicit. Recipe and environment depth preserved. |
| Reference975–1074 | Troubleshooting order, configuration map, glossary and annotated sources | 981–1018 | 984–997 | retain; intentionally bounded lookup route supported by preceding teaching. |
| Closing1076–1082 | Synthesis and sensible trial sequence | 1080–1082 | 1080 | retain; closing 1082 now explicitly requires supplying missing files before applying checks. |

## Route transition evidence

All reader-facing transitions remain illustrative: no Pi/provider or full case operation ran. Exact published RPC code was exercised only against synthetic subprocess streams, separately recorded under execution evidence.

| route_id | concept_id(s) | transition (from to) | linked input and reader operation | intermediate reasoning or decision | result | interpretation | material limitation | execution status | gap and reader consequence |
|---|---|---|---|---|---|---|---|---|---|---|
| first-run | harness-control | New installation→supervised change | Disposable Git repo129–136, chosen model140, restricted orientation141 | Inspect loaded context/trust142 before restarting for named edit143 | Independent status/diff/check144 supplies accept/reject evidence151 | Tool support, loaded instructions and file contract are separate151 | Extensions retain host authority141; steering cannot undo started command159 | illustrative | Complete; setup failures diagnosed by layer153. |
| models | provider-auth | Model need→qualified connection | Hosted login/key165–180 or compatible endpoint194–205/router218–231 | Stored credential can beat exported key178; choose supported protocol188 | Check auth/health/chat/stream/tool roundtrip207/233 | Endpoint availability and chat response do not establish tool quality207 | Actual billing180, context/protocol207, external data paths209 | illustrative | Complete bounded choice; no account/provider result asserted. |
| automation | rpc-completion | Mode choice→prompt disposition | Select mode239–265; subscribe/drain before write285–300 | Correlate responseID, distinguish started/queued/handled311–318 | Handled returns no model answer325–326; other dispositions feed settlement test327 | Acceptance/handling is not model completion265/267 | Fresh single-prompt/no independent runs assumption267; events lack promptID | illustrative | Baseline handled hang/early-event race repaired in actual state machine. |
| automation | rpc-completion | Started run→classified result | Remember assistant message/early settlement319–324, then check327–339 | Reject abort/missing message/non-stop reason328–338 | Completed result or explicit exception; deadline/EOF/stream/UI errors300–310 | Final stop means protocol completion, not factual/task correctness361 | No arbitrary shared-run correlation267; production backpressure/UI/lifecycle limits361 | illustrative | Complete within declared example scope; fake stream tests separate. |
| automation | rpc-completion | Integration choice→SDK lifecycle | Choose RPC separate process or SDK in-process363/380; explicit cwd/in-memory session369–377 | Await prompt then print text; dispose in finally372–377 | Text/lifecycle illustration, not success assertion | Prose363 requires final-message stopReason before using as success test | Host trust/credentials and opt-in extensions/MCP binding380 | illustrative | Sufficient minimal SDK comparison; RPC supplies detailed outcome teaching. |
| customisation | extension-boundary | Repeated need→narrow capability | Compare guidance/template/skill/code386–423, concrete count tool438–463 | Use executable tool/gate only when required466–487; source-review package503 | Registered tool/controlled call or selectively exposed MCP507–519 | Minimal mechanism decision523–537; process authority remains | Error/schema correction466; regex gate not sandbox487; MCP not containment517 | illustrative | Complete, no package/extension execution claimed. |
| research | source-discovery | Current question→evidence handoff | Retrieve known versioned raw source545–554 or search skill558–590 | Review selected source/helper/dependencies, choose Brave/Radius/browser data path567–613 | Source table/request572–578 and repository/source check626–636 | Search results are leads626; read primary current source636 | Exact third-party audit592, browser trust600–603, hosted terms594 | illustrative | Complete; immutable placeholder is a planning instruction, not an audited pin. |
| sessions | session-continuity | Research output→continuation | Name/branch session644–661; compact preserve instructions663 | Distinguish current branch/model summary from original on-disk history659/663 | Reviewed note670–678 feeds implementation685/861 | Summary is not original evidence678; branch does not undo files659 | Sensitive sharing destination667; summaries may omit detail663 | illustrative | Complete, no transcript upload or lossless-memory promise. |
| containment | trust-isolation | Host access→chosen boundary | Classify trust/tools/OS694–706, choose process boundary710–740 | Tools/MCP exposure and resource loading do not enforce filesystem/network | Restricted analysis runtime930–959 has RO inputs and writable outputs | Host Pi remains outside this boundary776/971 | Credentials740, instruction trust exception704, offline not firewall746 | illustrative | Complete; comparator and boundary-file review969 protect acceptance from host edits. |
| rocker | reproducible-case | Input→independent expected output | Contract784–787 and fixture823–829 | Discard missing/group; work A/B statistics832 | Expected rows834–837 feed independent comparator840 | Expected file precedes candidate implementation844 | Nonnumeric/date/flag failures784/840; missing-only group785 | illustrative | P1/P2 resolved; arithmetic hand-checked, not runtime output. |
| rocker | reproducible-case | Expected contract→candidate analysis | Committed gate844, bounded read/research/implement845–869 | Independent R/Python code from contract; digest873 and locks907–918 | Restricted QA/pipeline942–955 would create R/Python outputs | Mounts and independent expectations make returned result reviewable958 | Missing files776/923, renv bootstrap917, host Pi971 | illustrative | Complete design; no copy-and-run/full-project execution promise. |
| rocker | reproducible-case | Candidate→conditional acceptance | Actual tests/comparison964–968 and actual Git status/diff969 | Verify protected comparator/config/fixtures unchanged; reject unsupported completion971 | Accept fixture only if checks actually pass971 | Agreement means declared fixture checks, not universal correctness869/973 | Host can weaken container/gate971; private data not made safe by analysis container973 | illustrative | P3/P4 resolved; input/gate preservation and historical-run boundary explicit816–817/923/1082. |

## Adversarial depth gate

The historical #442 review remains in Git history. Current-source locators below were re-read against their stated explanation, action, interpretation and limit; the findings are a source review, not evidence of a live provider or full case run. IDs and tiers remain unchanged.

| route_id | route tier | concept_id | explanation locator | example/action locator | interpretation locator | limitation locator | evidence revision | reviewer | status | finding | scope decision |
|---|---|---|---|---|---|---|---|---|---|---|---|
| first-run | primary | harness-control | primer_pi_coding_agent/primer_pi_coding_agent.md:29 | primer_pi_coding_agent/primer_pi_coding_agent.md:132 | primer_pi_coding_agent/primer_pi_coding_agent.md:148 | primer_pi_coding_agent/primer_pi_coding_agent.md:145 | 677c062ccb8e50b790d52cc09c8d976c459265c3 | Codex #686/#688 semantic locator reviewer | verified | Baseline, restricted orientation and independent inspection make the supervised loop observable; execution is Git-only. | Retain route and explicit limits. |
| models | primary | provider-auth | primer_pi_coding_agent/primer_pi_coding_agent.md:182 | primer_pi_coding_agent/primer_pi_coding_agent.md:196 | primer_pi_coding_agent/primer_pi_coding_agent.md:190 | primer_pi_coding_agent/primer_pi_coding_agent.md:184 | 677c062ccb8e50b790d52cc09c8d976c459265c3 | Codex #686/#688 semantic locator reviewer | verified | Credential precedence and compatible endpoint configuration support diagnosis; account metering remains measured, not inferred. | Retain route and explicit limits. |
| automation | primary | rpc-completion | primer_pi_coding_agent/primer_pi_coding_agent.md:269 | primer_pi_coding_agent/primer_pi_coding_agent.md:271 | primer_pi_coding_agent/primer_pi_coding_agent.md:365 | primer_pi_coding_agent/primer_pi_coding_agent.md:384 | 677c062ccb8e50b790d52cc09c8d976c459265c3 | Codex #686/#688 semantic locator reviewer | verified | Acceptance, settlement and stop reasons distinguish response state from correctness; synthetic streams are not live Pi. | Retain route and explicit limits. |
| customisation | primary | extension-boundary | primer_pi_coding_agent/primer_pi_coding_agent.md:390 | primer_pi_coding_agent/primer_pi_coding_agent.md:442 | primer_pi_coding_agent/primer_pi_coding_agent.md:521 | primer_pi_coding_agent/primer_pi_coding_agent.md:491 | 677c062ccb8e50b790d52cc09c8d976c459265c3 | Codex #686/#688 semantic locator reviewer | verified | Guidance, tool registration and exposure lead to a minimum capability choice; in-process gates do not isolate. | Retain route and explicit limits. |
| research | primary | source-discovery | primer_pi_coding_agent/primer_pi_coding_agent.md:545 | primer_pi_coding_agent/primer_pi_coding_agent.md:549 | primer_pi_coding_agent/primer_pi_coding_agent.md:630 | primer_pi_coding_agent/primer_pi_coding_agent.md:604 | 677c062ccb8e50b790d52cc09c8d976c459265c3 | Codex #686/#688 semantic locator reviewer | verified | Known-source retrieval and discovery brief distinguish evidence from search leads; browser and package access have trust limits. | Retain route and explicit limits. |
| sessions | primary | session-continuity | primer_pi_coding_agent/primer_pi_coding_agent.md:648 | primer_pi_coding_agent/primer_pi_coding_agent.md:663 | primer_pi_coding_agent/primer_pi_coding_agent.md:667 | primer_pi_coding_agent/primer_pi_coding_agent.md:671 | 677c062ccb8e50b790d52cc09c8d976c459265c3 | Codex #686/#688 semantic locator reviewer | verified | Branching and compaction guide hand-off; a conversation branch does not reset files and transcripts may contain secrets. | Retain route and explicit limits. |
| containment | primary | trust-isolation | primer_pi_coding_agent/primer_pi_coding_agent.md:696 | primer_pi_coding_agent/primer_pi_coding_agent.md:737 | primer_pi_coding_agent/primer_pi_coding_agent.md:710 | primer_pi_coding_agent/primer_pi_coding_agent.md:708 | 677c062ccb8e50b790d52cc09c8d976c459265c3 | Codex #686/#688 semantic locator reviewer | verified | Trust, selected tools and operating-system boundaries answer different questions; context files remain ungated. | Retain route and explicit limits. |
| rocker | primary | reproducible-case | primer_pi_coding_agent/primer_pi_coding_agent.md:760 | primer_pi_coding_agent/primer_pi_coding_agent.md:810 | primer_pi_coding_agent/primer_pi_coding_agent.md:961 | primer_pi_coding_agent/primer_pi_coding_agent.md:754 | 677c062ccb8e50b790d52cc09c8d976c459265c3 | Codex #686/#688 semantic locator reviewer | verified | Fixture and hand-derived expectation feed an independently specified comparator; full implementations and run are absent. | Retain route and explicit limits. |
| comparison | reference-only | agent-comparison | primer_pi_coding_agent/primer_pi_coding_agent.md:969 | primer_pi_coding_agent/primer_pi_coding_agent.md:981 | primer_pi_coding_agent/primer_pi_coding_agent.md:985 | primer_pi_coding_agent/primer_pi_coding_agent.md:991 | 677c062ccb8e50b790d52cc09c8d976c459265c3 | Codex #686/#688 semantic locator reviewer | verified | Reference comparison distinguishes product choices and dates dependencies; it is not a benchmark. | Retain route and explicit limits. |

## Sources, freshness and residual limits

The researcher read the complete baseline source/companions and checked named volatile topics against primary documentation. This reviewer reconciled that source map with actual edits, rather than independently reopening every URL. Detailed notes are `.scratch/2026-11-19-pi-current-audit.md` and `.scratch/refresh-2026-11-19/pi-rpc-prototype-evidence.md`; essential durable scope is recorded here.

| Topic | Primary sources and supported result | Verification boundary |
|---|---|---|
| Release/install/platforms | [Pi 1.5.2](https://pi.dev/changelog/releases/1.5.2), [quickstart](https://docs.pi.dev/latest/quickstart), [CLI](https://docs.pi.dev/latest/cli): baseline, installer/npm trade-off and terminal auth | Documentation only; no Pi install/login/platform execution. |
| Provider/models | [Providers](https://docs.pi.dev/latest/providers), [models](https://docs.pi.dev/latest/models), [llama.cpp](https://docs.pi.dev/latest/llama-cpp), [Anthropic plan statement](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan): hosted/local and subscription uncertainty | No billing/provider/model/endpoint/tool-quality test. |
| Automation | [CLI integration](https://docs.pi.dev/latest/cli-integration), [RPC](https://docs.pi.dev/latest/rpc), [commands](https://docs.pi.dev/latest/rpc-commands), [JSON](https://docs.pi.dev/latest/json), [SDK](https://docs.pi.dev/latest/sdk): dispositions/settlement/final status, print limit error, SDK retry/completion and extension binding | Exact prototype fake tests/AST separate; no actual wire/provider or TypeScript compilation/execution. |
| Extensions/resources | [Extensions](https://docs.pi.dev/latest/extensions), [1.5.0](https://pi.dev/changelog/releases/1.5.0), [skills](https://docs.pi.dev/latest/skills), [packages](https://docs.pi.dev/latest/packages), [MCP](https://docs.pi.dev/latest/mcp): structured error flag, schema coercion, resource/exposure controls | No extension/tool/gate/server run or third-party security audit. |
| Research/browser | pi-skills [Brave source](https://github.com/badlogic/pi-skills/tree/main/brave-search), [browser source](https://github.com/badlogic/pi-skills/tree/main/browser-tools), [Radius](https://radius.earendil.com/docs/extensions): source helper options, macOS launcher, default-off hosted search, dependency≠activation | Main-branch source inspected, no immutable audited commit claimed. No live search/browser/cookie/Radius-account operation; terms/retention unverified. |
| Sessions/compaction/security | [Sessions](https://docs.pi.dev/latest/sessions), [compaction](https://docs.pi.dev/latest/compaction), [security](https://docs.pi.dev/latest/security), [settings](https://docs.pi.dev/latest/settings), [environment](https://docs.pi.dev/latest/environment-variables), [containers](https://docs.pi.dev/latest/containerization): branch/sharing, summary trigger/output and trust/telemetry/offline scope | No uploaded session, network capture, enforced allowed/blocked probe or guarantee for every deployment. |
| Rocker/registries | [Rocker reproducibility](https://rocker-project.org/use/reproducibility.html), [Podman](https://docs.podman.io/en/stable/markdown/podman-run.1.html), [renv/Docker](https://rstudio.github.io/renv/articles/docker.html), [pip hashes](https://pip.pypa.io/en/stable/topics/secure-installs/); main read GHCR/npm registries | Pinned index body hash and Linux amd64/arm64 entries confirmed; npm 0.40.0 identity exists. No image pull/build/run, complete project or exact-package security audit. |
| Comparisons/history | Current source-linked product descriptions and earlier dated anecdotes | Bounded reference inventory, not live cross-agent comparison, adoption audit or performance ranking. Historical pinned v1.3.0 sources and October toy QA stay historical. |

The npm existence check does not establish reviewed code. The registry digest verifies the referenced index, not the moving tag's present identity or successful runtime. The renv bootstrap remains a moving dependency despite the lockfile. Local models do not make tool/extension traffic local. These limits are substantive conditions for using the methods.

## Snippet and execution provenance

| Snippet/calculation | Current evidence | What it establishes | Unperformed |
|---|---|---|---|
| Published RPC Python269–359 | Main compared exact code to `pi_rpc_example.py`, parsed AST and reran `python3 -W error::ResourceWarning -m unittest discover -s .scratch/refresh-2026-11-19 -p 'test_pi_rpc_example.py' -v` | Four test methods/12 synthetic scenarios pass without ResourceWarning: normal,early,queued,handled,rejected,provider-error,abort,missing-message,malformed-JSON,EOF,UI,timeout | No Pi/provider wire behaviour; production/shared-run correlation, stream-size/backpressure/UI remain out of scope. |
| Other shell/JSON/TypeScript/Dockerfile/Just snippets | Illustrative source review | Intended choices, sequence and caveats | No compilation/native activation/server/credential/container workflow execution. |
| Temperature fixture832–837 | Hand inspection of2 valid A values and1 B value | Sum11.4/count2→mean5.70; B3.40; declared missing-only exclusion | No actual R/Python generated results. |
| Rocker toy QA923 | Historical October edition report | Earlier report retained explicitly as historical | Not rerun or substituted for current case execution. |

Reader-facing route transitions stay `illustrative` because their input is an actual Pi/provider/project operation. The fake-stream test is separately `executed` on a prototype with synthetic subprocess inputs; it cannot change a live route's execution status.

## Revision-triggered second audit

This is the first tracked audit for Pi. The baseline scratch review preceded source revision and found concrete automation/case gaps; the current tracked judgement includes a genuine second pass after those repairs.

| Previous and current revisions | Changed artefacts/passages | Affected concepts/transitions | Review and result | Remaining consequence |
|---|---|---|---|---|
| Baseline f18f0dd→340fc52 | Source/Justfile/output refresh; verification3/11, auth178/180, RPC263–380, error/schema466, MCP517, search592–603, sessions661–663, case776/784/832/840/873/968–970, current links | All nine IDs inventoried; automation/customisation/research/sessions/containment/Rocker changes and dependent first-run/model paths | Complete baseline1022-line read, complete 458-line diff read in nontruncated follow-ups, changed passages and dependent routes reread. Event-state and P1/P2 repairs support content pass; P3/P4 final wording follow-up below. | No actual Pi/provider or full case run inferred. |
| 340fc52→c193c88 | Source816–817 protects comparator in agent instructions;923 labels toy QA historical/no current run/missing files;1082 requires supplying missing files. Outputs regenerated. | containment/trust-isolation, rocker/reproducible-case and opening/closing promise | Actual three-hunk diff plus existing gate840/844, actual diff969, host-authority971 and source776 scope re-reviewed. Independent gate, historical evidence and runnable-scope claims now agree. | No unresolved primary content gap; final checks/visual evidence pending coordinator. |

## Retained evidence and reconciled findings

| Evidence/finding | Current disposition | Reason/current locator |
|---|---|---|
| Baseline organising model, credential ordering, tool/OS boundaries and session reasoning | Retained and reread through dependencies | Unchanged teaching remains applicable at current locators; not promoted to execution. |
| RPC early/handled/provider/deadline gaps | Resolved | 267–361 subscribes/drains first, remembers settlement, separates handled, rejects final failures and applies deadline; constraints explicit. |
| P1 numeric validation | Resolved within promised scope | 784 explicitly rejects nonnumeric required values. A finite/NaN/Inf specification was a stronger recommendation, not a prior promise; no guarantee beyond the stated contract is inferred. |
| P2 unworked expected fixture | Resolved | 832 supplies A/B intermediate arithmetic before independently written expected rows. |
| P3 host edits/diff/protected comparator | Resolved | 816–817 and969 protect comparator; actual status/diff separates intended host source edits from unexpected changes;971 explains unenforced host authority. |
| P4 missing assets/historical run/closing implication | Resolved | 776 lists missing implementation assets and no refresh run;923 historical report;1082 instructs supplying missing files. |
| Old TypeScript tool-error/browser/package-review claims | Corrected with primary evidence | 466 structured errors/schema;592 historical pin/registry versus security;600/603 launcher/dependency scope. |
| Synthetic RPC and registry checks | Newly supplied evidence | Exact code/AST/fake streams and registry retrieval are distinct, precisely bounded evidence. |
| Prior publication/historical toy execution | Historical only | No older render/test/report used as current content/runtime proof. |

## Publication and representative sampling

Main reports the pinned target `all` build and `just render-qa primer_pi_coding_agent` pass and regenerated required HTML/PDF. The current known report uses Pandoc 3.11 and image 61d7d31cd74fba20b6ac708c108fa8879f3a7106b9f0226f30debe2be130771a; Poppler 25.12.0 supplies PDF extraction/rasterisation. Main reports 413 current HTML IDs, all baseline IDs retained, and no duplicates by exact JSON comparison. This reviewer inspected available build/render evidence; final c193c88 page observations are recorded below; the complete check suite remains pending main. Build/rendering this publication does not run Pi or Rocker examples.

| Sample | Risk and method | Current result/limit |
|---|---|---|
| Opening5–21 | Scope, old/current versions and illustrative boundaries | Source pass; missing-assets statement776 qualifies later case. |
| Difficult automation263–380 | Follow disposition/event/outcome and SDK comparison | Source pass; fake tests support prototype branches only. |
| Extension466/487 and browser592–613 | Error handling, executable authority and review provenance | Source pass; no activation/security audit. |
| Case782–840/964–973 | Follow actual input→arithmetic→expected output→independent gate→conditional acceptance | Source pass; missing implementations and fresh runtime explicit. |
| Final PDF p1,p39,p14,p34,p36,p37 | Main inspected opening, actual glossary table, RPC start, protected comparator/fixture arithmetic, historical QA/recipe and acceptance diff | Pass; no observed clipping or overflow. Unchanged RPC continuation p15/16 and contract p33 were also inspected. Figures/equations absent; fallback p21 is a starter table. |

The shared template/navigation/rendering components are unchanged ordinary content corrections. Interactive checks are advisory under `maintenance/docs/publication-accessibility.md`; keyboard, no-JavaScript, browser accessibility-tree and screen-reader traversal were **not performed**. Preserved IDs and extractable text do not prove interaction or assistive behaviour. PDF remains an **untagged print companion**, with no PDF/UA or tagged reading-order claim.

## Issue #475: comparison placement and semantic reconciliation

At source `2459537`, the comparison moves from immediately after safety to immediately after the Rocker case and before Reference. The section text, dates, table and every other source passage are byte-identical to the parent `6793909`; an explicit block comparison established this. The earlier Claude Code mapping at 78–101 remains available for readers deciding whether to proceed. Compared with the old placement, this order lets the reader apply trust and isolation decisions at 694–750 to the host-agent boundary at 752–756, then finish the case's conditional acceptance at 940–951 before switching to optional agent comparison at 953–977. Keeping it as a top-level lookup rather than moving it inside Reference retains a visible destination. The brief's stated safety → Rocker → comparison route is now reflected in the source. No live product comparison or Rocker run is implied.

The source was read in contiguous ranges 1–100, 101–200, 201–300, 301–400, 401–500, 501–600, 601–700, 701–800, 801–900, 901–1000 and 1001–1086. All 36 explanation, action, interpretation and limitation locators in the nine concept rows were inspected against their passages; the moved Rocker and comparison locators were remapped, and two pre-existing header-only action locators plus a first-run limitation locator were corrected to their substantive passages. The earlier teaching judgement is retained for unchanged prose; this mapping review and the new outline assessment do not establish new live execution or revalidate volatile product claims. No primary-route gap was identified in the affected transition.

## Release readiness checklist

| Gate | Decision | Evidence/limit |
|---|---|---|
| Brief/audit binding | pass | Brief and audit bind source 2459537; the case contract records its historical source and unchanged scope. |
| Route/concept gate | pass | Nine stable concept rows, eight primary routes and reference scope substantively reviewed; no unresolved primary gap. |
| Locator validity | pass | All current matrix passages were semantically inspected; the Git-backed check passed. |
| Examples | pass stated scope | Exact RPC fake tests/AST separate; all reader-facing scenarios illustrative; no full executable manifest promise. |
| Rendered outputs | pass reported scoped build | Required output build/render pass reported; listed final visual samples pass; final complete suite passed as recorded in Coordinator final verification. |
| Accessibility | pass applicable scoped evidence | Deterministic semantics and listed final visual samples pass; interactive unperformed/advisory; PDF untagged. |
| Sources | pass scoped documentation evidence | Research map reconciled with current edits; live/third-party/historical limits explicit. |
| Links/lint/freshness | pass final suite | Main reports lint-changed pass in permitted container context; final pipeline/check passed; exact results are recorded in Coordinator final verification. |
| Revision review | pass | Baseline full reading, substantive committed diff and final three repairs genuinely reread. |
| Handoff | ready for review | Main owns final mechanical/visual evidence and release decision. |

- Content gate: **pass**; current route locators and teaching limits were reviewed; whole-outline review remains separate.
- Structural gate: **not-checked**; the earlier whole-document hierarchy review is historical, and #791 was a scoped revision review.
- Release readiness: **not-ready**; a complete current-source formal audit and integration checks remain outstanding.

## Execution and render evidence

- Content reviewer: complete baseline source/brief/case/evidence reading, changed diff/current passage and dependent-transition review, Git/status/SHA256 and exact nonblank locator inspection. No teaching operation independently executed.
- Main/researcher: current primary-documentation checks, read-only registry identity checks, exact RPC prototype comparison/AST and four fake test methods covering 12 scenarios. No live Pi/provider/model test.
- Publication coordinator: pinned all/render QA reported pass; final listed visual samples and lint-changed pass reported; pipeline/freshness/binding/check suite passed as recorded in Coordinator final verification. Older toy QA and old source checks retain their original date.
- Deliberately unperformed: Pi install/login/provider/billing/endpoint, extension/MCP/browser activation, package security audit, OS-boundary probes, complete Rocker build/run and interactive accessibility.
- Stop: tracked audit draft and content judgement returned to main. A new source, example or output change triggers affected-scope review; metadata rebinding alone is insufficient.

## Pilot learning

Most baseline sections already teach real decisions. The weaknesses were operational links: an RPC sample could hang or misclassify success, expected rows lacked intermediate arithmetic, and host/gate verification needed clearer protection. Repair the actual decision path and state the test/scope boundary; do not replace it with catalogue detail or a false runtime pass. No word/heading quota or new validator policy was needed.

## Coordinator final verification

19 November 2026; source and all nine concept evidence rows remain bound to c193c88ce7f16a2145c4be27dd53f7feb6668422, SHA256 1a8edd490e0f3fb58f864a89da5a3d15b5fb3320aa2e20c7dd471a90e0ee0fd0. The brief and teaching-case contract were rebound to that exact commit; no route, concept, tier or reader promise changed. Corrected the intermediate-arithmetic textual locators from the preceding blank line to line 832 after inspecting the actual passage; judgement unchanged.

- `just --justfile primer_pi_coding_agent/Justfile all`: pass, pinned Pandoc/XeLaTeX container.
- `just render-qa primer_pi_coding_agent`: pass; HTML semantics, assets, PDF metadata/text and raster generation. Main inspected opening p1, glossary table p39, RPC p14–16, contract p33, final protected comparator/fixture p34, historical-runtime paragraph/recipe p36 and acceptance p37. No clipping or overflow observed. No figures/equations; fallback p21 is a starter table.
- `just primer-audit primer_pi_coding_agent`: pass after the tracked audit was present; structural evidence, Git-backed source/locator bindings, full pinned rebuild, render QA, freshness, scoped Markdown and offline links. No executable-example manifest: no opt-in full project operation ran.
- `just check`: pass with the tracked audit present; agent contract, renderer/evidence/audit tests, changed evidence bindings, metadata (31 documents), variants (31), Mermaid (51 HTML files), freshness (31 source/output pairs), generated README consistency.
- `just lint-changed`: pass; changed Markdown/prose and full offline link baseline (59 files, zero link findings). `just lint-spell` on Pi source/brief/case: pass. Final evidence prose is separately checked before commit.
- Exact published Python block: AST parse and byte equality to synthetic-tested prototype pass. Four unittest methods covering 12 synthetic scenarios pass with ResourceWarning treated as error; this does not invoke Pi or a provider.
- All baseline HTML IDs retained; 413 current IDs unique. Publication filenames and all 57 fence-aware headings retained. Required HTML/PDF outputs accompany the source commits.

Logs and raster files are in ignored `.scratch/refresh-2026-11-19/` and `.scratch/render-qa/primer_pi_coding_agent/`; this tracked record retains the results and limitations. An initial restricted-context lint attempt could not access Podman state; the identical recipe passed in the permitted container context. An early `just check` correctly stopped because the in-progress audit did not yet exist; the completed-audit rerun passed. Neither initial failure was treated as a pass.

Content gate **pass** and release readiness **ready for PR review**, without a live-provider, package-security, complete Rocker execution or interactive-accessibility claim. The independent content review remains distinct from the coordinator’s checks. Source changes require affected-route review again. Preserve source history when merging because Git-backed evidence pins depend on it.

The pipeline rebuild changed PDF binary bytes; pinned Poppler extraction compared byte-for-byte identical to the visually reviewed final PDF text (`cmp pi-final-pdf.txt pi-pipeline-pdf.txt`: pass). Source and HTML were unchanged. This is text-equivalence evidence, not a claim of binary or pixel identity. Final brief/audit schema, Git-backed binding/locator validation and `git diff --check` passed again after the audit results were recorded.

Pre-merge editorial review, 19 November 2026: source unchanged from c193c88; independent reviewer confirmed no substantive blocker or execution overclaim. Reconciled stale pending-check wording with completed coordinator verification; no concept, route, tier, source claim or output changed.

## Outline and hierarchy review

- Source read coverage: 1-100, 101-200, 201-300, 301-400, 401-500, 501-600, 601-700, 701-800, 801-900, 901-1000, 1001-1087
- Rendered contents: **checked**; HTML contents and headings at source `d611ac5` were read in order; complete current-source reading used the ranges above (lines 1–800 were read before the final commit and verified byte-identical afterwards). `python3 -I maintenance/scripts/check/primer_outline_compare.py primer_pi_coding_agent/primer_pi_coding_agent.md primer_pi_coding_agent/primer_pi_coding_agent.html` reported no H2/H3 candidate differences; this is advisory.

| Actual section and hierarchy at reviewed revision | Purpose and parent/child relationship | Adjacent sibling boundary and rationale | Finding and disposition |
|---|---|---|---|
| Short Version and exclusions 5–21 | Orientation and prerequisite boundary. | Overview 7–13 precedes harness mechanism 23–76; keeping them separate gives a route map before detail. | Retain: short orientation is a map, not an unsupported teaching substitute. |
| How Pi Works 23–101 | Model, harness, tool and environment roles, followed by capabilities, rationale and migration map. | Migration map 78–101 identifies what to carry over; first run 103–157 tests it in practice. | Retain: explanation precedes supervised use. |
| Installation and First Run 103–163 | Installation alternatives, controlled session and terminal steering support first action. | The first run 127–157 needs one model; models 165–237 then explains provider choices and diagnostics in depth. | Retain: a small first run motivates the provider chapter. |
| Models and Authentication 165–237 | Hosted credentials and local endpoints share selection but distinguish protocols and limits. | Layered tool-call check 237 leads to non-interactive execution modes 239–271; running modes are a distinct integration decision. | Retain: placing automation here lets a reader establish provider readiness first. |
| Running Pi Non-Interactively 239–384 | Print, events, RPC and SDK form alternatives, with a worked state machine. | SDK trust boundary 384 leads to customisation mechanisms 386–390; modes and executable capabilities answer different questions. | Retain: the long unheaded RPC block is one continuous example; splitting it would interrupt the state machine. |
| Customisation 386–541 | Context, templates, skills, code and distribution progress from guidance to authority. | Starter suite 525–541 selects capabilities; research 543–558 applies that choice to external evidence. | Retain: the next chapter supplies concrete data-path decisions. |
| Web Research 543–640 | Known sources, discovery, browser and forum routes build from narrow retrieval to richer access. | Source-validation brief 630–640 precedes sessions and hand-off 642–684, which preserves evidence across work. | Retain: a source table is useful input to a hand-off. |
| Sessions, Hand-Off and Workflow 642–692 | Conversation tree, sensitive sharing and practical workflow connect research to implementation. | Independent verification 690 precedes safety 694–710, which explains the actual authority boundary. | Retain: workflow organisation and isolation are separate decisions. |
| Safety and Containment 694–750 | Trust, process isolation and network/data risks distinguish the three controls. | The telemetry and injection boundary at 746–750 leads directly to the host-agent and analysis-container distinction at 752–756. | Retain: the case now applies the immediately preceding safety decision. |
| Worked Example 752–953 | Contract and fixture lead through tasks, pinned image, runtime and independent acceptance. | Acceptance and host authority at 941–952 finish the primary route before the comparison lookup at 954–956. | Retain named stages; the full project remains illustrative. |
| Pi Compared With Other Coding Agents 954–979 | Comparison children distinguish product pairs and derivative trust. | The case ends at 952; the lookup and fork caveat at 956–978 precede reference troubleshooting at 980–998. The migration map at 78–101 already supports early tool choice. | Move after the case: this keeps the safety-to-case path continuous while preserving a visible lookup landmark and dated caveats. Nesting it within Reference would make that landmark less prominent. |
| Reference 980–1079 | Troubleshooting, configuration, glossary and sources serve distinct lookup needs. | Source map 1048–1079 precedes closing perspective 1081–1087; one is a reference index, the other synthesises choice. | Retain: glossary and closing have different reader jobs. |
| Closing Perspective 1081–1087 | Synthesis and a bounded first week. | Ends the journey after reference and points back to first run and case. | Retain: brief synthesis is justified by preceding routes. |

## Issue #473: first-run revision review

At historical source revision `629d566`, the affected source was bound by SHA-256 `2da79108a2f215417efac09acdb315d2f0460efb96885aa8b218d44984c448c2`; the earlier commit-bound whole-document audit and its locators remain historical. The changed `first-run` / `harness-control` route at source lines 127–154 now creates a unique disposable repository, commits the README with a command-local identity, asks Pi not to commit, checks that the baseline remains HEAD, compares the tracked file with HEAD, and calls out separate inspection of untracked files. This repairs the claimed independent evidence without changing the route's illustrative status or asserting a Pi/provider run.

A disposable Git fixture executed the documented initialisation and commit, appended the example sentence, and added an untracked file. `git status --short` showed both; `git diff HEAD -- README.md` showed the added sentence both before and after staging it. No Pi or provider was run. The review is limited to this changed route and its dependent interpretation; the previous audit is not a fresh whole-document audit.

## Issues #473 and #474: comparator clarification

Source `629d566` specifies the expected header, row count, uniqueness, byte-wise order, encoding and numeric formatting, exact keys, counts and extrema, and the numerical mean tolerance. A small independent Python `Decimal` check accepted the expected A row and rejected a row with only its minimum changed from `5.10` to `5.20`. This checks that negative example, not a complete comparator or the illustrative Rocker project. Earlier row-level audit decisions are historical; current rows record the separate source-level locator and route review.

## Current reader-route observations

At source `629d566`, the first-run path (127–157) gives a baseline, supervised action and independently inspectable result; the fixture exercised the Git portion only. The case (780–975) names missing assets, supplies input and independently prepared values, specifies a comparator and returns to host/container boundaries; the negative minimum check exercised one field decision only. The intermediate routes distinguish authentication (169–237), RPC outcome versus correctness (239–384), executable customisation authority (386–541), research evidence (543–640), session state versus filesystem state (642–692), and containment (694–750). The comparison (752–776) and reference (979–1078) offer lookup rather than a replacement for the practical route. These are reader observations from the complete source read, not independent verification of every claim, a row-by-row semantic locator review, or a full structural boundary verdict. The comparison placement question is separately tracked as #475.

## Current semantic locator review

At source `629d566`, the nine matrix rows were checked against the passages named in each explanation, action, interpretation and limitation cell. This rechecks what the source teaches, not whether volatile provider claims are still current or whether illustrative commands ran. The first-run fixture and comparator negative check are the only new executions. The Pi/Rocker case contract was read end to end: its inputs, expected aggregates, comparator and conditional acceptance are present at 786–844 and 966–977, while missing implementations and host authority remain explicit at 780 and 975.

## Final #473/#474 integration verification

`just primer-audit primer_pi_coding_agent` passed in a normal disposable clone at audit commit `f94b9b8`: evidence and revision checks, pinned HTML/PDF rebuild, render QA, freshness, Markdown and offline links passed. The rebuild changed the clone PDF timestamp; the committed PDF was visually sampled separately on pages 1, 8–9, 14, 21, 33–35 and 39. The container uses Pandoc 3.11 image digest `sha256:239428f1d61de725be479c72ada0bbe146a313791ee2d68333114b6c623ad771`. `just check` passed at `72aad24`; the subsequent changes update only this audit review. The complete case and Pi/provider operations remain illustrative and unexecuted; interactive accessibility checks were not performed and the PDF is untagged. #475 remains an open editorial follow-up, not an identified structural failure.

## Review follow-up: cancelling edits and mean tolerance

The first-run instructions now inspect the index and working tree separately. `maintenance/tests/test_primer_audit.py` creates a staged edit reversed in the working tree and verifies that the combined `HEAD` diff is empty while both separate diffs reveal their changes. The comparator specification also requires the two means to be within 0.01 of each other: 9.99 and 10.01 each pass against 10.00 but fail pairwise. A `Decimal` check confirmed this counterexample. These checks do not execute Pi or implement the illustrative comparator.

The audit regression test uses tracked copies of the fixed historical Pi source, brief and audit, so its legacy baseline remains available in shallow clones without weakening the registered digest check.

Follow-up render: `just all` and `just render-qa primer_pi_coding_agent` passed using the repository container. Inspected PDF pages 1, 9, 14, 21, 34 and 39; no clipping or overflow observed. Page 21 supplies the table check; the document has no figures or equations. Interactive accessibility checks were not performed.

## Issue #475: final verification

`just primer-audit primer_pi_coding_agent` passed in a standalone clone of source `2459537` with the reconciled brief, case and audit draft: structural and Git-backed checks, pinned build, render QA, freshness, Markdown and offline links passed. There is no registered executable example manifest; the workflow did not run Pi or the Rocker project. The clone rebuild was kept separate from the committed outputs.

The committed PDF was visually sampled at pages 1, 14, 29–31 and 36–39: contents, RPC code, safety-to-case boundary, case acceptance, comparison table and Reference. The comparison table continues onto its own page after its introductory sentence; no clipping or interruption was observed in those samples. The PDF is untagged. All HTML IDs from the parent are retained with no duplicates; the advisory outline comparison found no H2/H3 candidate differences. These observations are sampled, not a full visual review.

The move uses unchanged navigation components. Interactive browser, keyboard, no-JavaScript and screen-reader tests were not rerun; the publication policy treats them as advisory for this outline change. Pi/provider operation, the complete Rocker project, third-party package security and current volatile product documentation were not rechecked. Their historical evidence and limitations above remain unchanged.
