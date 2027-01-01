# Primer audit: Pi Coding Agent

- Issue and milestone: #1098 (Pi RPC completion and timeout)
- Audit revision: pi-rpc-1098-review-v1
- Audit schema: 2
- Source revision: 552eeb6fafcdfa0ca6120c4f693058b8085fe7e6
- Reviewed revision: 552eeb6fafcdfa0ca6120c4f693058b8085fe7e6
- Source SHA256: 30c2a917c71f4b31849c7b744fbe4e3907b9601cbd588ca87fd0f2015cad17aa
- Tracked path: primer_pi_coding_agent/primer_pi_coding_agent.audit.md
- Starting branch: fix/1098-pi-rpc
- Reviewer(s): life_review_1084
- Formal review assignment: {"brief": "primer_pi_coding_agent.brief.md", "brief_sha256": "10523e56cc0afcdba878660d0dfc31aa79d5c50f8905816f28a8338d410c3d0c", "declaration": {"authors": {"migration": ["*"]}, "observed": {"effort": "unknown", "model": "unknown"}, "purpose": "formal", "requested": {"effort": "high", "model": "gpt-6.3-astra"}, "reviewer": "life_review_1084", "scope": ["*"]}, "source": "primer_pi_coding_agent.md", "source_revision": "552eeb6fafcdfa0ca6120c4f693058b8085fe7e6"}
- Date: 2027-01-01
- Brief reviewed: primer_pi_coding_agent/primer_pi_coding_agent.brief.md, pi-rpc-1098-v1 at 328691f3a325b4d9b6ab497898e01d75da54cd5c
- Teaching-case contract: primer_pi_coding_agent/primer_pi_coding_agent.case.md at the same brief commit
- Core-concept depth matrix: brief pi-rpc-1098-v1, eight primary routes and one comparative reference
- Review boundary: independent whole-primer reading, fresh decisions on every route, case, listing and section, targeted documentation and execution checks, current HTML and print layout. Historical observations retain their original scope. No live agent, provider or full analysis project.

## Whole-document review

Before reading the draft I used the issue, reader promise, trace and case to list the decisions to test. A Claude Code user should be able to limit the first task, inspect the actual change, choose and diagnose a provider, tell a finished prompt from an accepted one, add the least powerful suitable integration, gather evidence, transfer decisions safely, choose where to isolate the process and challenge the analysis output. The comparison promises help selecting a product to investigate. I looked for false success when the inputs change, including an early settlement, silently missing context and plausible but inconsistent means. Each route below met its stated purpose.

| Area | Scope and method | Exact evidence or location | Status | Finding or gap | Disposition |
|---|---|---|---|---|---|
| Scope | Entire brief, case and source | 1–21, 778, 928, 1126 | verified | The reader supplies the missing implementations and locks. | Retain the illustration. |
| Technical claims | Reconstruct the client and the fixture | 269–387, 782–842 | verified | Synthetic runs separated normal stops from failures. Independent arithmetic reproduced two rows. | Keep the verification limits. |
| Sources | Check volatile decisions against primary documentation | 145, 265–275, 670–689, 728–732 | verified | Current references support the decisions sampled below. | Keep the dated release context at 1–11. |
| Prerequisites and depth | Follow the journey and try unfamiliar inputs | 21, 29–101, 127–157, 410–563 | verified | Terminal and Git literacy suffice to start. Reading the extension assumes some TypeScript. | Retain the staged choice. |
| Structure | Read in order and follow contents destinations | 5–1126, PDF 1–2 | verified | Safety leads directly to the host and container case. | Preserve the comparison after it. |
| Examples | Trace inputs, operations, outputs and failures | 148, 237, 301–310, 354–364, 842, 987–991 | verified | Each acceptance decision has an observable test. | Distinguish tests run below from illustrative tasks. |
| Applications | Challenge access, sharing and enforcement | 513, 627–629, 693, 720–774, 989 | verified | Agent authority can exceed the apparent tool set and the analysis mounts. | Retain the explicit boundaries. |
| Tables and code | Inspect all listings, table continuations and links | PDF 6–7, 13–17, 22, 25–26, 31, 35–39, 42–43 | verified | No diagrams or equations. Sequential build steps stay visible. | Print remains untagged. |
| Publication | Match hashes, contents, page images and browser records | Source commit, PDF 1–44, HTML headings and code | verified | The date and numbered destinations agree with the publication. | Interactive limits below. |
| Uncertainty | Compare evidence with stated exclusions | 3, 184, 387, 618–629, 778, 928 | verified | Live services, package safety and a full project run remain untested. | No claims about those outcomes. |

### Teaching-case trace

| Case stage | Source or section | Evidence and result | Execution status | Gap or limitation |
|---|---|---|---|---|
| Initial state | 778–821, 846 | Host Pi can edit the project. Require a clean tracked protected set and record the commit out of reach before use. | illustrative | Instructions alone cannot enforce this. |
| Transformation | 784–789, 825–832 | Validate dates and flags, require numeric readings for valid rows, drop missing values, group by date and station, sort byte-wise. | illustrative | The reader must add invalid inputs. |
| Intermediate values | 825–834 | A totals 11.4 over two readings, B has one at 3.4. The next day's only reading is missing. | executed | Independent decimal calculation only. |
| Expected result | 834–842 | A gives 2, 5.70, 5.10, 6.30 and B gives 1, 3.40, 3.40, 3.40. | executed | Compared these rows to the supplied expectation. No candidate cleaners ran. |
| Operation | 844–965 | Transfer the research note, build against the agreed digest and locks, then test and generate both outputs under separate commands. | illustrative | The bootstrap can move and locks and programs are absent. |
| Interpretation | 842, 967–989 | Require format, ordering, exact fields and three pairwise mean checks. Inspect the saved baseline, HEAD, index, working tree and additions. | illustrative | The same error in both outputs can defeat agreement alone. |
| Failure and correction | 820, 842, 871, 987–991 | Reject a changed minimum or edited comparator. Review the discrepancy against the original contract before changing a baseline and repeating checks. | illustrative | Git cannot expose every transient change. No assurance beyond this fixture. |

## Brief and example traceability

The independent challenges below map the nine promises to their teaching devices. The case trace covers all six current locator groups in the case file, from 782–832 to 967–991. The data design remains the reader's exercise. The RPC subprocess test is separate from the case.

## Outline and hierarchy review

- Source read coverage: 1-164, 165-407, 408-564, 565-715, 716-775, 776-875, 876-992, 993-1126
- Rendered contents: **checked** at 552eeb6. Compared PDF contents on physical pages 1–2 with the source in order and matched all 56 numbered HTML contents entries to their destinations, including numbers and titles. The separate document title precedes the sections. The advisory H2/H3 comparison found no differences at the inferred HTML shift of minus one. The published ARIA levels preserve the hierarchy.

| Actual section and hierarchy at reviewed revision | Purpose and parent/child relationship | Adjacent sibling boundary and rationale | Finding and disposition |
|---|---|---|---|
| The Short Version 5–21 | The route map at 13 gives choices. Its single child at 15–21 sets exclusions and prior knowledge. | The limits at 17–21 precede the causal model at 25–50. | Retain. Folding the child into the lead would bury the prerequisite check in the feature summary. |
| How Pi Works 23–101 | Roles 27–50 lead to supplied tools 52–64. The design rationale 66–76 explains older claims before the migration map 78–101. | The mapping ends with an order of migration at 101. Installation 103–125 supplies the executable for that test. | Retain. Mixing the design history with current tools would confuse the change in MCP support. |
| Installation and First Run 103–163 | Setup precedes the supervised task 127–157 and the steering controls 159–163. | Starting with one known model at 144 gives the credential and model choices at 167–192 a concrete purpose. | Retain the cross-reference. Front-loading provider variants would delay the first baseline. |
| Models and Authentication 165–237 | Hosted access 169–186 precedes endpoint choice 188–192. The two children separate a configured compatible server 194–213 from a model router 217–237. | The tool round trip at 237 qualifies the provider used by the interface choices at 239–265. | Retain the local children. A common configuration block would obscure when a router is required. |
| Running Pi Non-Interactively 239–406 | A mode table, short commands, one continuous RPC example and an SDK contrast explain where the caller takes responsibility. | In-process resource loading at 406 motivates the capability choices at 410–412. | Retain. Separate subsections could aid SDK lookup, but the glossary at 1080–1081 already points here and splitting dispatch from validation would impede tracing one prompt. |
| Customisation 408–563 | Context and templates 414–428, skills 430–447, executable hooks 449–513, packages 515–529 and server or worker access 531–545 feed a choice table and escalation path 547–563. | A reviewed search capability at 556–563 becomes a concrete data-path choice at 565–580. | Retain. Distribution and execution deserve different landmarks because installing a package changes what code must be trusted. |
| Web Research 565–662 | Known sources 569–580 precede discovery 582–620, browser access 622–639 and repository evidence 641–662. | Dated evidence at 652–662 must survive the session decisions at 664–689. | Retain the browser child. A search-only treatment could hide the persistent profile and credential risk. |
| Sessions, Hand-Off and Workflow 664–714 | State and compaction 668–689, disclosure 691–704 and the operating sequence 706–714 answer what persists, what to disclose and how to continue. | Verifying another worker's result at 712 raises the authority question at 718–724. | Retain. Organisation and enforcement have different checks. |
| Safety and Containment 716–774 | Trust 726–732, isolation choices 734–768 and outbound risks 770–774 separate resource loading from process and network access. | The network caveat at 774 becomes the two-process boundary at 778. | Retain the direct transition to the case. |
| Worked Example 776–991 | Define expectations 782–842, delegate phases 844–871, pin the build 873–924, restrict runs 926–965, verify results 967–991. | Finish acceptance at 987–991 before changing to product selection at 993–1003. | Retain. Merging build and run would obscure the difference between downloading packages and an offline run. |
| Pi Compared With Other Coding Agents 993–1017 | Two product pairs 1005–1011 answer different migration questions. Derivatives 1013–1017 require a separate version check. | The fork warning at 1017 leads to version and configuration checks at 1023–1037. | Retain. Placing it before the case interrupts the safety application. Nesting it in Reference hides a migration destination. |
| Reference 1019–1118 | Troubleshooting 1023–1037, paths 1039–1062, terms 1064–1085 and further reading 1087–1118 serve different lookups. The four source groups separate official guidance, ecosystem, runtime and alternative products. | The links at 1117–1118 support the final fit decision at 1122–1126. | Retain short entries because the glossary returns to full explanations and the diagnosis specifies a check order. |
| Closing Perspective 1120–1126 | Brief synthesis and first-week plan, with no new mechanism. | Returns from lookup to the first trial at 127–157 and the missing assets at 778. | Retain a visible endpoint so the reader leaves with a limited next action. |

## Reader-scale section depth

All locations below refer to 552eeb6. The section judgement considers what the reader can do after following the whole explanation.

| Section and route | Teaching job and development | Application and feedback | Limit | Disposition and rationale |
|---|---|---|---|---|
| Short Version, first-run | 5–13 gives a migration map. | 13 routes the automation reader directly to modes. | 15–21 excludes a full API reference. | Retain the brief signpost before the causal explanation. |
| Harness, first-run | 29–76 separates proposed action, execution and access. | 78–101 tests which habit carries over, including skill discovery. | 101 warns about permission rules. | Retain the migration table as a test of the model. |
| Installation, first-run | 105–142 creates a disposable baseline by either installation path. | 144–157 uses real files and diagnostic checks to judge one requested edit. | 163 limits steering. | Retain the independent feedback loop. |
| Providers, models | 169–211 orders authentication and protocol choice. | 235–237 isolates server health, streaming and tool execution. | 184, 213 constrain cost and privacy conclusions. | Retain the staged test for partial compatibility. |
| Integration, automation | 241–275 distinguishes process lifetimes, then 285–379 separates receipt, decision and cleanup. | 301–310 and 354–364 classify the final answer. 389–406 explains embedding. | 273–275, 387 bound timing and reliability. | Retain the full client because prose alone hides ordering failures. |
| Customisation, customisation | 412–492 moves from instructions to executable behaviour. | 494–513 and 541–561 show refusal, server inspection and a review workflow. | 513, 543 limit protection. | Retain the progression from a repeated prompt to a gate. |
| Web research, research | 571–620 contrasts known documents with finding candidates. | 633–662 selects by page type, checks a dated MCP claim and sets a stopping rule. | 618–629 identifies data and profile risks. | Retain the worked source conflict as feedback on search quality. |
| Continuity, sessions | 670–689 explains storage, branch and working context. | 693–712 provides note fields, task ownership and reproduction of one decisive check. | 685, 693 warn of file and disclosure risks. | Retain the workflow because it shows how an independent worker can use the note. |
| Safety, containment | 718–743 separates loading, callable tools, OS access and credential location. | 745–768 traces the workspace and persistent volume. | 774 distinguishes outbound channels. | Retain the concrete mapping from protective intent to mounts. |
| Project, rocker | 778–871 establishes the independent contract and delegates only after recording it. | 873–989 connects identity, locks, mounts, two tests and a comparator to conditional acceptance. | 922–928, 989–991 limit reproducibility and protection. | Retain the negative minimum and opposite mean examples. They let the reader diagnose false agreement. |
| Product lookup, comparison | 995–1007 relates bundled defaults to workflows. | 1011–1017 requires a fresh version and trust check. | 1017 excludes inherited assumptions about a fork. | Retain as a short route to targeted documentation. |
| Reference, all routes | 1025–1062 orders diagnostics and locates resources. | 1066–1118 returns readers to explanations and primary sources. | 1029, 1041 caution against exposing credentials. | Retain lookup depth. The practical tasks already supply the tests. |
| Closing, first-run and rocker | 1122–1124 weighs configurability against required controls. | 1126 sequences a trial and adaptation of the fixture. | 1124–1126 require isolation and missing files. | Retain a short synthesis. There is no separate benchmark or scored exercise promise. |

## Route transition evidence

All live tasks are illustrative. I separately exercised the single-prompt code and calculated the fixture with synthetic inputs. Those checks do not change the execution status of a Pi or Rocker operation.

| route_id | concept_id(s) | transition (from to) | linked input and reader operation | intermediate reasoning or decision | result | interpretation | material limitation | execution status | gap and reader consequence |
|---|---|---|---|---|---|---|---|---|---|
| first-run | harness-control | Installation to orientation | Check the executable and commit a disposable README 107–142 | Select a tool-capable model and restrict built-ins and MCP 144–145 | Inspect loaded files and ask for the next checks 146–153 | Diagnose an absent skill separately from an absent model 157 | Loaded extensions keep host rights 145 | illustrative | Retain. Proceed only after identifying the project. |
| first-run | harness-control | Orientation to reviewed edit | Restart for a named change without committing 147 | Compare log, status and both README diffs 148 | Isolate the sentence and any extra edits 155 | Keep or revert from observed changes 148–155 | Untracked contents require separate inspection 148 | illustrative | Retain. A clean combined diff can hide work. |
| models | provider-auth | One model to readiness | Choose login or key 171–182 | Resolve precedence and choose protocol 182–196 | Select the served ID and test tool use 211 | Chat success alone is weak evidence 190–211 | Measure actual billing separately 184 | illustrative | Retain. Investigate credential source before switching provider. |
| models | provider-auth | Local endpoint to qualified router | Select the GGUF directory route 192, 219–230 | Keep the server in router mode and select one model 233–235 | Probe health, streaming and a tool round trip 235–237 | Localise failure before relying on the endpoint 237 | Remote integrations can still receive data 213 | illustrative | Retain a tested fallback. |
| automation | rpc-completion | Task to interface | Select text, event log or command stream 241–257 | Inspect JSON messages even on clean exit 267 | A persistent caller can send one prompt 269, 313–339 | Acceptance permits further processing 269 | Limit the session to one origin of work 275 | illustrative | Retain. Process exit alone cannot judge JSON success. |
| automation | rpc-completion | Sent prompt to decision | Drain lines 320–330 and read with remaining seconds 285–298, 335–343 | Match the response ID, retain the assistant and settlement independently 348–359 | Return handled without an answer or validate the last stop 361–364, 301–310 | Reject failed, missing or aborted results and check the actual answer 301–310, 387 | Synchronous I/O and cleanup can exceed the deadline 273, 365–378 | illustrative | Retain. Early settlement survives delayed acceptance. |
| automation | rpc-completion | Integration to embedding | Select an explicit directory and in-memory manager 389–397 | Await the prompt and dispose in all paths 398–403 | Obtain the last assistant text 400 | Check its stop separately before claiming success 389 | The host supplies authority and extension loading 406 | illustrative | Retain the minimal lifecycle example. |
| customisation | extension-boundary | Recurring need to executable choice | Choose guidance, template or skill 412–447 | Require code for a callable count or refusal 464–510 | Register a tool or inspect an external server 488, 535–541 | Match capability to the smallest sufficient layer 547–561 | Process rights remain and server output needs review 513, 543 | illustrative | Retain. A skill alone cannot intercept a call. |
| research | source-discovery | Current question to dated evidence | Retrieve a pinned source or select a reviewed helper 571–592 | Separate discovery, retrieval and browser access 606–639 | Inspect dates and primary material 645–662 | A release-specific answer can supersede an older design statement 662 | Hosted access and browser profiles expose data 618–629 | illustrative | Retain. Record the evidence for the next worker 710. |
| sessions | session-continuity | Evidence to continuation | Choose a named branch or new session 670–685 | Check lost context against the original and durable files 689 | Prepare a reviewed note 693–704 | Carry the note into bounded implementation and repeat a decisive check 710–712, 863 | Branching leaves files intact and sharing can disclose data 685, 693 | illustrative | Retain. Use separate files for divergent implementations. |
| containment | trust-isolation | Host process to chosen boundary | Identify loaded resources and callable tools 720–732 | Compare where Pi and credentials reside 736–743 | Build the image, mount the project and run 745–766 | Inspect the actual exposed key and persistent state 768 | Context files can influence an untrusted run and offline mode cannot enforce a firewall 730, 774 | illustrative | Retain. Locate the agent itself before claiming isolation. |
| rocker | reproducible-case | Fixture to oracle | Validate and group the five rows 786–789, 825–832 | Drop both missing readings and calculate two groups 834 | Write the expected CSV 836–840 | Protect this expectation and define rejection before delegation 842–846 | Missing invalid cases need separate tests 842 | illustrative | Retain. No row survives for day two. |
| rocker | reproducible-case | Oracle to candidates | Record the trusted commit and give bounded tasks 846–869 | Match the index pin and generate locks from that image 875–924 | Run independent tests then two cleaners and the comparator 945–960 | Read-only inputs and separate outputs constrain the analysis 963 | Files are missing and bootstrap versions can move 778, 922–928 | illustrative | Retain. Supply dependencies before running. |
| rocker | reproducible-case | Candidates to acceptance | Re-run tests and compare both outputs 969–974 | Require all three mean comparisons and exact other fields 842 | Compare protected paths to the independent commit and inspect additions 976–987 | Accept only if the actual tests and protected set pass 989 | Host access persists 989–991 | illustrative | Retain. Reject a changed gate separately from a data error. |

## Adversarial depth gate

Each challenge tests what the reader can infer from the passages. I inspected each explanation, action, interpretation and limitation directly at its current line, including the moved example and both changes to the build sequences. The transition evidence supplies the intermediate choices. Mechanical validation only establishes that locators resolve.

| route_id | route tier | concept_id | explanation locator | example/action locator | interpretation locator | limitation locator | evidence revision | reviewer | status | finding | scope decision |
|---|---|---|---|---|---|---|---|---|---|---|---|
| first-run | primary | harness-control | primer_pi_coding_agent/primer_pi_coding_agent.md:32 | primer_pi_coding_agent/primer_pi_coding_agent.md:132 | primer_pi_coding_agent/primer_pi_coding_agent.md:148 | primer_pi_coding_agent/primer_pi_coding_agent.md:145 | 552eeb6fafcdfa0ca6120c4f693058b8085fe7e6 | life_review_1084 | verified | Stage an edit and undo it only in the working tree. Inspect the cached and ordinary diffs separately and read any new files. Opposite changes can hide each other. | Retain with the stated limits. |
| models | primary | provider-auth | primer_pi_coding_agent/primer_pi_coding_agent.md:182 | primer_pi_coding_agent/primer_pi_coding_agent.md:203 | primer_pi_coding_agent/primer_pi_coding_agent.md:237 | primer_pi_coding_agent/primer_pi_coding_agent.md:184 | 552eeb6fafcdfa0ca6120c4f693058b8085fe7e6 | life_review_1084 | verified | A new key has no effect and the router chats but cannot invoke a tool. Check higher-priority credentials, then streaming and one tool return before considering deployment. | Retain with the stated limits. |
| automation | primary | rpc-completion | primer_pi_coding_agent/primer_pi_coding_agent.md:269 | primer_pi_coding_agent/primer_pi_coding_agent.md:359 | primer_pi_coding_agent/primer_pi_coding_agent.md:387 | primer_pi_coding_agent/primer_pi_coding_agent.md:273 | 552eeb6fafcdfa0ca6120c4f693058b8085fe7e6 | life_review_1084 | verified | Delay the queued reply until after settlement and an error following an earlier normal answer. The final assistant wins and the client raises. A handled reply yields no answer. | Retain with the stated limits. |
| customisation | primary | extension-boundary | primer_pi_coding_agent/primer_pi_coding_agent.md:412 | primer_pi_coding_agent/primer_pi_coding_agent.md:504 | primer_pi_coding_agent/primer_pi_coding_agent.md:561 | primer_pi_coding_agent/primer_pi_coding_agent.md:513 | 552eeb6fafcdfa0ca6120c4f693058b8085fe7e6 | life_review_1084 | verified | A repeatable review becomes a mandatory check on a matching shell request. Move from template to handler, refuse without UI, and still isolate the process. | Retain with the stated limits. |
| research | primary | source-discovery | primer_pi_coding_agent/primer_pi_coding_agent.md:571 | primer_pi_coding_agent/primer_pi_coding_agent.md:575 | primer_pi_coding_agent/primer_pi_coding_agent.md:662 | primer_pi_coding_agent/primer_pi_coding_agent.md:627 | 552eeb6fafcdfa0ca6120c4f693058b8085fe7e6 | life_review_1084 | verified | A successful fetch returns a page shell and an old essay contradicts a release. Choose a raw source or a disposable browser and verify the dated documentation before reporting. | Retain with the stated limits. |
| sessions | primary | session-continuity | primer_pi_coding_agent/primer_pi_coding_agent.md:670 | primer_pi_coding_agent/primer_pi_coding_agent.md:682 | primer_pi_coding_agent/primer_pi_coding_agent.md:685 | primer_pi_coding_agent/primer_pi_coding_agent.md:693 | 552eeb6fafcdfa0ca6120c4f693058b8085fe7e6 | life_review_1084 | verified | A fork retains a conflicting edit and a summary drops a requirement. Inspect Git, use a worktree, recover the original decision and hand off only checked evidence. | Retain with the stated limits. |
| containment | primary | trust-isolation | primer_pi_coding_agent/primer_pi_coding_agent.md:722 | primer_pi_coding_agent/primer_pi_coding_agent.md:763 | primer_pi_coding_agent/primer_pi_coding_agent.md:768 | primer_pi_coding_agent/primer_pi_coding_agent.md:730 | 552eeb6fafcdfa0ca6120c4f693058b8085fe7e6 | life_review_1084 | verified | Decline trust but observe an instruction. Review context loading and inspect mounted files and keys. Move Pi itself inside a suitable boundary when its reach must shrink. | Retain with the stated limits. |
| rocker | primary | reproducible-case | primer_pi_coding_agent/primer_pi_coding_agent.md:784 | primer_pi_coding_agent/primer_pi_coding_agent.md:838 | primer_pi_coding_agent/primer_pi_coding_agent.md:989 | primer_pi_coding_agent/primer_pi_coding_agent.md:778 | 552eeb6fafcdfa0ca6120c4f693058b8085fe7e6 | life_review_1084 | verified | Two clean-looking results disagree by 0.02 and an agent commits a weaker build. Reject both the means and the protected-file change even with a clean working tree. | Retain with the stated limits. |
| comparison | reference-only | agent-comparison | primer_pi_coding_agent/primer_pi_coding_agent.md:995 | primer_pi_coding_agent/primer_pi_coding_agent.md:1007 | primer_pi_coding_agent/primer_pi_coding_agent.md:1011 | primer_pi_coding_agent/primer_pi_coding_agent.md:1017 | 552eeb6fafcdfa0ca6120c4f693058b8085fe7e6 | life_review_1084 | verified | A team needs built-in approvals and is considering a fork. Compare defaults, then verify the exact fork release and security model. | Retain as lookup. |

### Further reader challenges

- A supervised edit is already running when requirements change. Lines 161–163 let the reader choose steering for the next response or queue a separate task, then inspect what ran before relying on either.
- A one-shot JSON consumer sees exit zero despite a provider error. Lines 267–269 require reading the last message and settlement. For an embedded caller, lines 389–406 require an explicit working directory, a stop check and disposal. Printing the text alone demonstrates retrieval.
- An MCP connection works but the expected declaration is absent. Lines 541–545 separate connection, exposure, direct tools and discovery. Check the listing and reload after configuration changes before adding a second client. Credentials and server authority still need separate review.
- A hosted search service is unavailable for an organisation. Lines 618–620 and 633–639 direct the reader to check enablement or use the known primary URL first. Lines 626–629 prevent silently reusing personal browser state.
- A summary preserves paths but drops an unresolved result. Lines 689–704 and 710–712 require returning to the original, copying the question into the note and independently checking a decisive claim. Session naming alone offers no access control.
- An analysis container runs offline, yet the host can edit the comparator. Lines 846 and 974–989 force comparison to an independent baseline. A committed change appears in the first diff even if index and working tree are clean. A separate status check exposes ignored additions. Reject the result before relying on any green run.
- A second-day station has only missing readings. Lines 786–789 require no row. A new invalid flag instead demands an error. The fixture at 825–840 teaches the former and the proposed additional tests at 842 specify the latter.

## Code readability

I reconstructed all 44 fenced blocks from the Markdown, including the indented final shell example, before comparing the code inventory with the brief. The 25 code listings comprise 18 shell, three TypeScript, two Dockerfile, one Python and one Just listing. No standalone example script or manifest exists in the tracked project. The project Justfile and print header are publication infrastructure. A dash in each record denotes an illustrative listing without a counterpart. I found no exception requiring a different layout. The following are reading judgements, with execution evidence reported separately.

- M2 bash | L107 | - | verified | life_review_1084 | The comments and blank lines let a reader switch to `npm install -g`, skip the installer and still reach both version and help checks.
- M2 bash | L131 | - | verified | life_review_1084 | The quoted `project_dir` carries a different temporary root through to the repository. The local identity still belongs to the single baseline commit.
- M2 bash | L173 | - | verified | life_review_1084 | The comment places `ANTHROPIC_API_KEY` in the launching environment. A new value leaves an existing stored login ahead of it at 182, explaining a surprising provider choice.
- M2 bash | L222 | - | verified | life_review_1084 | One option per line exposes the context allocation `-c 32768`. Halving it changes tokens available per loaded model while the router port stays fixed.
- M2 bash | L251 | - | verified | life_review_1084 | Changing from `--mode json` to the RPC example keeps structured records but changes file capture to a caller-driven process. The final comment identifies who supplies input.
- M2 bash | L261 | - | verified | life_review_1084 | The adjacent flags make it clear that removing `find` from the list narrows the search options while `--no-mcp` still disables the built-in client.
- M2 python | L277 | - | verified | life_review_1084 | Separate functions expose remaining seconds and `completed(settled, last_assistant)`. Named state and blank lines distinguish dispatch from the decision. Delaying the queued reply leaves the final message intact. Switching it to handled yields no answer. The cleanup path stays shared.
- M2 typescript | L391 | - | verified | life_review_1084 | A different `cwd` changes discovery while `SessionManager.inMemory()` still avoids disk persistence. The visible finally block disposes even on failure.
- M2 bash | L453 | - | verified | life_review_1084 | The repeatable option comment lets the reader add a second `--extension` without dropping the first path. Both share the running process.
- M2 typescript | L466 | - | verified | life_review_1084 | The schema, body and registration are separated. For two words with extra leading whitespace, `filter(Boolean)` discards empty pieces. The single count still drives both text and details. A separate helper would hide that link.
- M2 typescript | L496 | - | verified | life_review_1084 | Early returns put the tool test ahead of `ctx.hasUI`. Without a UI a matching shell request is refused, while a different tool still passes through. The reader can see why the rule covers only selected requests.
- M2 bash | L519 | - | verified | life_review_1084 | Comments distinguish persistent installation and a trial. Choosing `pi -e` leaves the configured package list unchanged but still loads executable code. Replace the illustrative package and commit first.
- M2 bash | L535 | - | verified | life_review_1084 | Changing the example URL changes the endpoint under the same name. `pi mcp list` sits between registration and launch so the reader can inspect connection errors first.
- M2 bash | L573 | - | verified | life_review_1084 | Change both `v1.3.0` references to inspect another release consistently. The separate latest-release query stays independent and needs its own date.
- M2 bash | L586 | - | verified | life_review_1084 | A different reviewed `checkout` can change the helper code. The subshell keeps dependency installation local to that directory, and `--ignore-scripts` still applies during installation.
- M2 bash | L608 | - | verified | life_review_1084 | Reducing `-n 10` lowers the result limit without changing the freshness filter. The blank line keeps independent `content.js` retrieval visible.
- M2 bash | L645 | - | verified | life_review_1084 | Changing `registerTool` affects only the code query. Separate commands retain the issue query and the discussion projection for further checking.
- M2 bash | L672 | - | verified | life_review_1084 | Changing `--name research` changes a label. The neighbouring commented alternatives show that selecting a saved session and avoiding persistence are independent choices.
- M2 dockerfile | L747 | - | verified | life_review_1084 | The build instructions lead to `WORKDIR /workspace` and the entry point. Moving only the working directory keeps Pi as the entry point but disconnects initial discovery from the intended project mount.
- M2 bash | L759 | - | verified | life_review_1084 | The first line reads `Dockerfile.pi`. Changing the bind source changes files visible at launch, while `pi-agent-home` still persists session state separately.
- M2 bash | L877 | - | verified | life_review_1084 | A different version tag selects another index for `skopeo inspect`. This single lookup leaves the build pin untouched until the reader compares the digest.
- M2 dockerfile | L883 | - | verified | life_review_1084 | Blank lines separate the base, virtual environment, hashed dependencies, R restore and user. A different `ROCKER_DIGEST` changes the base while `--require-hashes` still constrains Python packages. Recheck the R lock against that base.
- M2 bash | L914 | - | verified | life_review_1084 | The continuation joins the same image digest without a space. Changing `lockfile` moves the snapshot destination, leaving the image fixed and requiring the subsequent COPY to use the new file.
- M2 just | L930 | - | verified | life_review_1084 | The comments and named mount groups let a reader change `OUTPUTS` for the pipeline without changing either test command. Keep the destination consistent with the comparator.
- M2 bash | L976 | - | verified | life_review_1084 | A different `baseline` changes only the committed comparison. The following index, working-tree and status commands show why a wrong baseline cannot be repaired by a clean status.

The provider JSON at 198 parsed with a loopback URL and a placeholder ID. Replace that ID before a tool test. The two CSV blocks provide the input and expectation. The three Markdown blocks supply a template, skill and project rules. The 13 text blocks are flow diagrams in text, prompts, examples of terminal input, notes or paths. None is an additional implementation or a promised second-language equivalent. The R and Python commands in Just describe independent programs the reader supplies.

## Representative sampling

On 1 January 2027 I compared the decisions at 269–275 and 345–364 with Pi's [RPC lifecycle](https://docs.pi.dev/latest/rpc), [prompt dispositions](https://docs.pi.dev/latest/rpc-commands) and [JSON events](https://docs.pi.dev/latest/json). Those distinguish a response from the end of automatic work, including retries. Early settlement is a defensive ordering challenge. A synthetic queued trace tests the branch even though an otherwise idle fresh process would normally start the prompt directly.

I checked the qualification about MCP alongside the [CLI reference](https://docs.pi.dev/latest/cli) for 145 and 265, branch and persistence behaviour against [sessions](https://docs.pi.dev/latest/sessions) for 670–689, and the context-file and early session-directory exceptions against the [security guide](https://docs.pi.dev/latest/security) for 728–732. A project trust choice controls resource discovery. The separate process boundary remains necessary. The current links follow the documentation redirects. These targeted checks leave the 19 November 2026 Pi 1.5.2 baseline at 3 and 11 intact. I did not repeat the full provider, platform, billing, package, telemetry or product survey.

## Revision-triggered second audit

I compared the prior branch base `7c926d6cea7eead16e594d2c7328d897dd974c12` with `552eeb6`, then reviewed the source, publication and changed trace at `328691f`. I rechecked the reader path through 265–406 and each build sequence after the complete source read.

- The original print split separated the settlement decision from its validation. At 285–310 the client now defines receipt and completion independently. At 335–364 the caller stores state before deciding whether to return. The reader can see why handling avoids a wait and why a normal stop is still insufficient evidence of task correctness. The deadline precedes sending and the waits during cleanup remain separate.
- The two previously adjacent pairs teach sequential operations. The instruction at 757 names the file and mount. The comparison at 881 relates the lookup to the expected digest. I checked the actual HTML destinations and print sequences below. These transitions do not create a new programming-language alternative.
- The case trace now names the six current source spans. The two pins at 885 and 916–917 match after joining the shell continuation. The protected-path command at 976–985 remains inside item four. These are source checks only.

## Reconcile earlier evidence

The complete previous audit is available at `eec5a1e52747474f44990a1d8216bcdfbc3547ae:primer_pi_coding_agent/primer_pi_coding_agent.audit.md`. Its historical review dates, scope and release decisions belong to those revisions. All nine current concept judgements and all code findings above are fresh.

| Earlier work | Prior evidence and original limit | Current treatment |
|---|---|---|
| 19 November refresh, `c193c88` | Documentation and registry checks, twelve synthetic RPC scenarios, corrected fixture and protected comparator. Registry identity did not verify package safety or build the image. | Preserve original dates. Replace RPC evidence for the changed code. The 16 October toy run at 928 remains historical. |
| First run and comparator, `629d566`, then comparison placement at `2459537` | Git-only baseline and untracked example, decimal minimum check, pairwise tolerance follow-up and comparison after the case. | Same diagnostic logic at 148 and 842. Reviewed the placement anew and checked current numerical inputs below. |
| Telemetry at `ac3f75b` and quoting at `d611ac5` | Release-note review distinguished 1.5.2 from 1.7.0. A stub checked quoted mount paths with special characters. | The dated distinction at 774 and quoted root at 934–965 remain. No network capture or live mount probe. |
| Protected files at `e1662aa`, identical merged source `677c062ccb8e50b790d52cc09c8d976c459265c3` | Disposable Git fixture exposed committed, staged and ignored changes. On 7 December the independent whole-source reviewer also verified cancellation of staged and unstaged README edits and untracked status. | The same commands and preconditions appear at 148, 846 and 976–989. Retain the Git-only observations without claiming a new run. |
| Integration at `1062ac556550d85c61fddc99d8782745f6304cc5` and the 20 December publication-date correction | The earlier integrated primer was ready. The later scoped presentation check preserved source content and its original date of review. | Prior release approval does not cover this branch. Current hashes and print observations follow. |

## Integrated reader judgement and open decisions

A reader can move from a small controlled change to a caller that checks the final state, then explain why a successful protocol exchange, model assurance and passing self-written tests each leave work for the reviewer. The task sequence in 706–714 becomes concrete at 846–989 through the independent expectation and the protected-file checks. The final recommendation at 1126 still requires supplying missing assets. I found no unexamined primary action or blocking teaching or layout defect.

## Execution and render evidence

### Independent checks

The clean preflight `just primer-review-verify primer_pi_coding_agent/primer_pi_coding_agent.brief.md 552eeb6fafcdfa0ca6120c4f693058b8085fe7e6 primer_pi_coding_agent/primer_pi_coding_agent.md .scratch/1098-review-binding.json life_review_1084 "*"` passed before this review. The verified assignment above separates requested settings from unknown observations.

I ran the following in the worktree using only synthetic offline child processes. The ignored `.scratch/1098-review/check.py` extracts the published Python fence, checks the invocation by syntax tree, executes the function without starting its main program, and replaces the child command with an isolated Python fixture. The input command had to match the ID, prompt, type and line feed. Each child also checked end of input.

```bash
podman run --rm --network none --pull=never -v "$PWD:/repo:ro,z" -w /repo \
  --entrypoint python localhost/primers-python-runtime:3.12.15 \
  -IB /repo/.scratch/1098-review/check.py
```

All 22 paths passed on Python 3.12.15, including child exit, closed pipes and no remaining reader thread in each case.

- Put each of started, queued and handled before the assistant, between the assistant and settlement, and after settlement. The first two dispositions returned the final message in all six cases. All three handled cases returned no message.
- Ignore a stale response ID. Test recovery from an earlier error and failure after an earlier ordinary stop, with a low-level end between attempts. The last assistant decided the outcome.
- Reject length, abort before late queued acceptance, a stream with only user and tool results, no answer, late rejection and an extension UI request. A handled response alone succeeded without settlement.
- Omit settlement, omit acceptance, or send updates every 0.04 seconds for 0.40 seconds against a 0.22-second budget. Each raised a timeout. Frequent events cannot restart the budget. The main invocation retains RPC, no session, no MCP and the four named tools.

The same harness grouped the supplied CSV using exact decimals and independently obtained the two formatted rows above. Absolute mean differences of 0.01 °C are allowed. With expected 5.70, the pair 5.69 and 5.70 passed. The pair 5.69 and 5.71 failed the cross-output comparison even though both individually met the tolerance. The minimum must still match exactly. These checks cover arithmetic and the decision rule. No complete cleaner, comparator or project run was attempted.

The author's separate 18-case log at `.scratch/1098/probe.log` also covers malformed JSON, unknown disposition, EOF, delayed flush and forced child termination. The two escalation paths took about two and four seconds. The guards in the listing limit queue waits. No wall-clock guarantee covers a blocked write, cleanup or unrelated subprocesses. No production transport, parallel prompt correlation or real model output was tested.

### Publication and M9

I matched the reviewed publication to HTML SHA-256 `9b75dba71378cfcfbfeeb16828d2921e17066e86e091b79f55695dba873748a0` and PDF SHA-256 `e05930e21622d1ebd5ba03292b3ed46e78e284a827861276fdc956ff94253ed1`. The author's build and QA records show the pre-commit working tree at `7c926d6`. The final file hashes tie those observations to the reviewed outputs. The pinned Pandoc 3.11 image used digest `sha256:239428f1d61de725be479c72ada0bbe146a313791ee2d68333114b6c623ad771`. Render QA used Poppler 25.12.0. I inspected the committed output evidence without rebuilding.

- `python3 -I maintenance/scripts/check/primer_outline_compare.py primer_pi_coding_agent/primer_pi_coding_agent.md primer_pi_coding_agent/primer_pi_coding_agent.html` and `python3 -I .scratch/1098-review/inspect.py` passed. I checked the HTML contents, main title, `cb12` client, `cb30` then `cb31` for file and launch, and `cb39` then `cb40` for inspection and image definition. The 429 prior IDs and 341 distinct local fragment destinations survive in the author's comparison. Generated line numbers inside a rewritten listing can refer to different statements.
- I inspected the author's Playwright 1.61.1 and Chromium 149.0.7827.55 checks and results. The final probe compared all 44 blocks with the source in screen and print media with JavaScript on and off. Both ordered pairs and the client were visible. No tab controls remained. There are no intended equivalent-language groups, so inactive-panel and tab switching checks do not apply. The generic browser check covered skip focus, landmarks and the first contents toggle and link. Full keyboard traversal, screen reader and a PDF tag-tree check were unperformed. The content changes use existing controls.
- I inspected all 44 screen-sized page rasters in `.scratch/1098/finalqa` for layout and followed the affected breaks. The opening date and contents on 1–2 are clear. Tables on 6–7, 25–26 and 42–43 repeat their headers. The p. 41 candidate is a path map. Page 22 is a starter table, with no figure or equation in the source.
- On 12–13 the continued router command remains ordered. The mode table on 13 leads to the examples and timing caveat on 14. Page 15 holds receipt, the entire final-stop validator and initial state. Page 16 begins the send block and holds dispatch, decision, cleanup and invocation. The production limitations continue into 17 before the SDK. The skill heading and last instruction continue across 18–19.
- On 30–32 the isolation table leads to both sequential steps on 31, then the host-agent distinction. Pages 33–34 connect expected data to the comparator. Both digest steps fit on 35, the snapshot and mount definitions on 36, and the recipes on 37. The final acceptance item continues on 38 before comparison, whose table fits on 39. The PDF listing search normalised whitespace and some typography for 43 unindented blocks. I separately matched the indented shell block at 976 against p. 38 ignoring whitespace. No observed clipping, collision or missing decision across these breaks. These layout checks do not certify every glyph, copy fidelity or accessible reading order. The 44-page PDF is untagged.

## Release readiness checklist

| Gate | Decision | Scope |
|---|---|---|
| Assignment and binding | Pass | Whole-primer preflight at the declared source and brief. |
| Reader, locator and structure | Pass | Current nine rows, all sections and 25 code findings assessed. Mechanical evidence and Git checks accompany the handoff. |
| Examples | Pass for stated scope | The named synthetic checks ran. Other listings remain illustrative apart from JSON parsing and the identified historical evidence. |
| Sources | Pass for scoped claims | Current protocol and related primary sources sampled. No full online link sweep, account, extension or package verification. |
| Publication and accessibility | Pass for stated scope | Checked outputs, browser records and independent visual observations above. The author reported passing freshness and offline publication links. |
| Integrated release | Pending | The coordinator owns the complete primer audit recipe, final branch checks, integration and release decision. Reassess affected evidence if the source, brief or output changes. |

- Content gate: **pass**
- Structural gate: **pass**
- Release readiness: **not-ready**

## Pilot learning

The draft browser and PDF probes differed on indented code. The independent fence inventory and direct page check resolved that discrepancy. Explicit transitions prevent the renderer treating required sequential steps as alternatives. No policy change proposed.

- Readiness decision: not-ready
