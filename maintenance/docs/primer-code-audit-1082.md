# Published primer code readability review

The [retrospective audit](https://github.com/kaybenleroll/ai_assisted_research/issues/1082)
on 31 December 2026 covered R, Python and Julia in the 29 registered primer
directories. The snapshot was `3b339f0b3c11692579834cd0f9726449722c688b`.
All published material matched `e637a24`. The reviewers applied
[Style Guide M2](../../STYLE_GUIDE.md#markup-mechanics) and the
[review procedure](primer-production-procedure.md#code-readability-review)
after [calibration](primer-code-review-1081.md). Health insurance was a draft
outside this snapshot and has its own integration and review record. It was
subsequently published in [#1099](https://github.com/kaybenleroll/ai_assisted_research/pull/1099);
the 29-directory inventory and findings below remain bound to the snapshot.

## Coverage

The catalogue and tracked Justfiles agreed on the 29 directories. The
inventory used `git -C . ls-files`, the catalogue registry in
`maintenance/scripts/update_readme_recent.py`, the fence reader in
`maintenance/scripts/check/primer_markdown.py` and the example manifests.
It covered 39 top-level Markdown documents excluding brief and audit records,
including the agent quick reference, companion cases and reference material.
The reviewers also consulted the applicable briefs, audits, linked case material
and example instructions. The nine directories without target listings or
standalone scripts were Claude Code Alternatives, Comparative Religion,
Containerisation, Hermes Server, Linux and Git Workflows, Military Structure,
Oh My Zsh, OpenClaw and Political Systems.

Reviewers read the 484 listings with their surrounding explanations and
153 complete teaching scripts, including setup and verification. The
`examples/` inventory contains 164 scripts in total. The 11 production
helpers are eight life insurance figure generators, two general insurance
synchronisation tools and the accounting figure generator. Other figure sources,
runtime probes and build helpers were classified outside the reader task.
The Python call embedded in the RAG container command supplies a password to
the shell example. It is not a separate Python lesson.

The 157 manifest entries include four general insurance figure checks and
one R fence in Spectral Graph Theory. The three numerical root exercises are
extracted by registered scripts. The two actuarial primers use executable
bodies or stages of shared scripts. The accounting listings match ten
registered scripts, with eight longer companions. GLM's 18 R listings
include dependent examples and an explicitly illustrative package comparison.
Its 23 scripts include separate Python and Julia checks. The unregistered
agent approval example and imported graph construction module are teaching
files. Registration, a matching body and historical execution each have
different evidential scope.

## Reader findings and dispositions

The coordinator reviewed Accounting and GLM. Independent reviewers covered
the actuarial pair, seven mathematical and scientific primers and nine
programming and agent primers. Requested settings were Astra/high for
actuarial and mathematical review and Sol/high for programming. Observed
settings are unknown. Reviewers applied the revised skill instructions
manually. Each traced changed inputs, expected results and invariants,
checked the names, stages and reasons given, and identified where a reader
could change one quantity but leave another copy behind. The evidence below
reports the most consequential cases. Locations are opening lines in the
principal Markdown unless otherwise indicated.

Counts are in R, Python, Julia order. Script counts include the 11 helpers
under `examples/`. PDF positions are one-based samples. A linked issue
owns the coordinated correction and its verification. Retain means the
review found no material change warranted for the inspected reader tasks.

| Primer | Listings | Scripts | PDF | Reader consequence and decision | Follow-up |
|---|---|---|---|---|---|
| Actuarial General Insurance | 45/45/0 | 21/23/0 | 14–15 | Changing 165 to 166 at 3099/3188 changes a factor but leaves both projected totals fixed. Derive latest values and projections from the updated triangle. | [#1083](https://github.com/kaybenleroll/ai_assisted_research/issues/1083) |
| Actuarial Life Insurance | 21/21/0 | 21/29/0 | 13–14 | At 1128/1209 changing mortality leaves survival fixed. At 2434/2508 the sleeve repeats treaty assumptions. Use one cohort and separate the benchmark branches. | [#1084](https://github.com/kaybenleroll/ai_assisted_research/issues/1084) |
| Digital Signal Processing | 15/15/0 | 0/1/0 | 31–32 | The R endpoint at 705 halves the last bin for an odd FFT length. At 1611/1624 the output rate does not govern the grid. Key the band checks by name. At 1116 and 1154, distinguish the fixed startup deadline from the filter length. | [#1085](https://github.com/kaybenleroll/ai_assisted_research/issues/1085), [#1125](https://github.com/kaybenleroll/ai_assisted_research/issues/1125) |
| Numerical Analysis | 18/28/22 | 2/2/2 | 96 | A changed step at 1972/2008/2046 changes the final time without changing the reference. The R interior slice repeats endpoints at one panel. Rename the Julia fit at 2558. | [#1086](https://github.com/kaybenleroll/ai_assisted_research/issues/1086) |
| Fluid Mechanics | 2/2/2 | 1/3/1 | 98 | The R channel script repeats 0.001 for two physical inputs. Julia binds length at 1372 and calls it at 1444. Preserve fractional periodic updates. | [#1087](https://github.com/kaybenleroll/ai_assisted_research/issues/1087) |
| Python for R Users | 14/116/0 | 0/0/0 | 10, 50 | The February features at 1795–1886 reach beyond the scoring date. Zero scores disappear at 2626. Key the data, name exposure and show undefined monthly metrics. | [#1088](https://github.com/kaybenleroll/ai_assisted_research/issues/1088) |
| GLM | 18/0/0 | 11/6/6 | 49, 66 | At 473–485 the analytic and simulated intervals can use different design rows. Name the shared row, contrasts, probability conventions and model stages. | [#1089](https://github.com/kaybenleroll/ai_assisted_research/issues/1089) |
| Retrieval RAG | 0/11/0 | 0/0/0 | 21 | Reordering the rows at 96 changes passage labels. Key the access fields, query and required evidence through scoring and reporting. | [#1090](https://github.com/kaybenleroll/ai_assisted_research/issues/1090) |
| Knowledge Graph | 0/0/0 | 1/2/0 | 72, 81 | The construction and query scripts select sources and SQL fields by position. Expose the named evidence and preserve the separate undated R exercise. | [#1091](https://github.com/kaybenleroll/ai_assisted_research/issues/1091) |
| ML Optimisation | 3/3/1 | 0/1/1 | 17, 37 | At 322 the final trace field is positional. The companion checks a penalised objective. Separate validation metrics and derive the condition reported at 788/894. | [#1092](https://github.com/kaybenleroll/ai_assisted_research/issues/1092) |
| Spectral Graph Theory | 14/1/0 | 1/5/0 | 103–104 | The R join at 1783 adds a second residual. Keep the diagnostics keyed by node and identify which graph scores each partition. | [#1093](https://github.com/kaybenleroll/ai_assisted_research/issues/1093) |
| Accounting | 5/5/0 | 9/10/0 | 72, 117–118 | At 2252 the post-cover calculation needs the separate contracts scripts. Expose the source-to-close transition and separate fixture checks. | [#1094](https://github.com/kaybenleroll/ai_assisted_research/issues/1094) |
| Building AI Agents | 0/14/0 | 0/1/0 | 22 | Quick reference 162/176 needs distinct callable contracts. The approval script hides the six actual outcomes behind a fixed message. | [#1095](https://github.com/kaybenleroll/ai_assisted_research/issues/1095) |
| Deep Learning | 0/15/0 | 0/0/0 | 49 | The Keras lead-in at 850 names the wrong method. Clarify gradient steps, shapes and the shared checkpoint. | [#1096](https://github.com/kaybenleroll/ai_assisted_research/issues/1096) |
| Evaluation Loop | 0/3/0 | 0/2/0 | 14 | The decision anchor prints a predetermined sequence. Show the observed decisions and name the weights at 277. | [#1097](https://github.com/kaybenleroll/ai_assisted_research/issues/1097) |
| Pi Coding Agent | 0/1/0 | 0/0/0 | 15–16 | The page break interrupts the completion branch at 273. Group the lifecycle and distinguish queue waits from cleanup. | [#1098](https://github.com/kaybenleroll/ai_assisted_research/issues/1098) |
| Complex Analysis | 2/4/0 | 0/1/0 | 83–84 | Retain the principal-value mask and adjacent branch comment. The contour companion names the quadrature task separately. | Retain |
| Information Theory | 9/7/0 | 0/1/0 | 37–38 | Retain the prefix checks and their prose rationale. The joint-law example makes the normalisation visible. | Retain |
| Codex for Claude Code Users | 0/1/0 | 0/0/0 | 52 | Retain the illustrative runner at 1434. A missing executable and a failed command have distinct paths. | Retain |
| Research Local LLMs | 0/1/0 | 0/0/0 | 36 | Retain the illustrative client at 1156. Configuration, prompt, output and the placeholder warning are adjacent. | Retain |

## Evidence limits

The mechanical comparison of language counts in the default HTML and
Markdown found no differences. The mathematical review also compared all
148 bodies in the default HTML and available maths variants. The actuarial
review checked the general insurance code map and compared the life insurance
bodies with the scripts. The agent quick reference has HTML only. The graph
primer teaches through scripts and the prose that links them.

Reviewers inspected representative HTML blocks and used `pdftotext -layout`
and `pdftoppm` to locate and inspect PDF samples. The actuarial review also
opened the profit and policy examples in Chromium at 980 × 590. Both
languages were selectable. The longer policy expressions required horizontal
scrolling. Other groups, unsampled pages, variant layouts, mobile views,
keyboard navigation and assistive technology remain outside this assessment.

The reader traces are predictions based on the published code. The only
new pinned executions on the published sources were the three calibration
examples on their original inputs. The follow-up issues specify the changed
inputs to reproduce, the original results to preserve and the required
publication checks. No published primer was edited in this review. Formal
readiness and the wider technical claims remain separate decisions.

## Release verification

On 1 January 2027, 17 corrections across 16 primers had reached `main` at `55fd6d8`. Each final PR head passed `checks`, `examples`, and `pr-body`. Fresh checkouts of `main` matched the tested trees. Formal reviews retained the source and audit history. Scoped reviews verified the exact files covered by each minor-change waiver. The links give the destination checks for each release.

| Primer and release evidence | Merge | Review | Verified result |
|---|---|---|---|
| [Python for R Users](https://github.com/kaybenleroll/ai_assisted_research/pull/1110#issuecomment-8268331786) | `ceebd5e` | Formal | Scoring follows feature closure. One-class months report undefined AUC. |
| [Actuarial Life Insurance](https://github.com/kaybenleroll/ai_assisted_research/pull/1111#issuecomment-8268525238) | `8f1e649` | Formal | Both languages cover 57 calculation families. At 60% cession the shortfall is £120,000. |
| [Actuarial General Insurance](https://github.com/kaybenleroll/ai_assisted_research/pull/1112#issuecomment-8268937206) | `e507327` | Formal | Both languages cover 61 calculation families. Revising 165 to 166 changes projected and unpaid claims. |
| [Digital Signal Processing](https://github.com/kaybenleroll/ai_assisted_research/pull/1115#issuecomment-8269126970) | `0a63c45` | Scoped | FFT endpoints, the 32 kHz grid, and reversed band order passed. |
| [Numerical Analysis](https://github.com/kaybenleroll/ai_assisted_research/pull/1118#issuecomment-8269698041) | `c1b3c8b` | Scoped | Four equal steps reach one under a 0.26 limit. Both R rules handle one panel. |
| [Fluid Mechanics](https://github.com/kaybenleroll/ai_assisted_research/pull/1119#issuecomment-8269938492) | `6c66a05` | Scoped | Doubling viscosity preserves flow. All three periodic updates preserve mass. |
| [GLM](https://github.com/kaybenleroll/ai_assisted_research/pull/1120#issuecomment-8270169438) | `7c926d6` | Formal | Both intervals use the changed prediction row. All 24 cell permutations preserve the contrasts. |
| [Knowledge Graph](https://github.com/kaybenleroll/ai_assisted_research/pull/1121#issuecomment-8270402313) | `94b272f` | Formal | Named evidence preserved the decisions across 120 source permutations. |
| [ML Optimisation](https://github.com/kaybenleroll/ai_assisted_research/pull/1122#issuecomment-8270594667) | `defc335` | Scoped | Doubling the direction doubles the Hessian-vector product and preserves the gradient. |
| [Retrieval RAG](https://github.com/kaybenleroll/ai_assisted_research/pull/1123#issuecomment-8270797782) | `e1da0a1` | Scoped | All 984 reordering checks passed. The Q3 change raises hybrid macro recall to one. |
| [Spectral Graph Theory](https://github.com/kaybenleroll/ai_assisted_research/pull/1124#issuecomment-8271044374) | `4248f49` | Scoped | Node diagnostics survive reordering. Reweighting changes conductance for a fixed partition. |
| [Accounting](https://github.com/kaybenleroll/ai_assisted_research/pull/1126#issuecomment-8271241441) | `5e5a519` | Formal | Moving PAY-P2 to March raises February unpaid claims to £1,500 and leaves February expense at £700. |
| [Building AI Agents](https://github.com/kaybenleroll/ai_assisted_research/pull/1127#issuecomment-8271399844) | `243cf1d` | Scoped | For all 50 whole-dollar proposals, changing the amount required fresh approval. |
| [Evaluation Loop](https://github.com/kaybenleroll/ai_assisted_research/pull/1128#issuecomment-8271559555) | `99eaceb` | Scoped | Insufficient evidence leaves the named-open case unscored. The other three decisions stand. |
| [Pi Coding Agent](https://github.com/kaybenleroll/ai_assisted_research/pull/1131#issuecomment-8271958990) | `73d1757` | Formal | All 22 independent offline RPC cases passed, including completion, timeout and cleanup. |
| [Deep Learning](https://github.com/kaybenleroll/ai_assisted_research/pull/1132#issuecomment-8272155757) | `f861edb` | Formal | Six PyTorch examples ran with varied inputs. All 15 published listings matched the reviewed code. |
| [Digital Signal Processing, FIR settling](https://github.com/kaybenleroll/ai_assisted_research/pull/1133#issuecomment-8272356520) | `55fd6d8` | Scoped | Both languages pass at 181 taps. At 193 taps the response settles at index 191 and misses the deadline at 180. Full support starts at 192. |

The final comparison matched each corrected project to its verified release. The second DSP correction changed only the FIR pair and its explanation in the source. The other 28 listings were identical. The four retained projects and the nine with no applicable code matched the original snapshot.

Numerical Analysis used a stand-in for unavailable optional Julia libraries. The GLM package comparison, retrieval pseudocode and Pi RPC client remain illustrative. The approval and RPC checks used synthetic data. Some offline MathJax checks required the MathML fallback. Visual checks were sampled, and the PDFs remain untagged.

The Deep Learning review traced Keras and Flax shapes against their documentation and used stubs for model and tokeniser selection. Only the PyTorch examples ran in their framework. The rebuilt recurrent-network diagram differed slightly in the HTML editions and on PDF page 33. Visual comparison confirmed the same labels, paths and geometry.
