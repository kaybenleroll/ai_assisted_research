# Primer audit: Building Knowledge Graphs: From Sources to Verifiable Queries

- Issue and milestone: #922; review #920; original #398; related #397, #781, #421 and #456
- Audit revision: `kg-398-depth-audit-r24`
- Audit schema: 2
- Source revision: `debadbcb3246e77a1212fe3dfc6bb9bda43baa7a`
- Reviewed revision: `debadbcb3246e77a1212fe3dfc6bb9bda43baa7a`
- Brief reviewed: `primer_knowledge_graph/primer_knowledge_graph.brief.md`, `kg-398-brief-r15`
- Tracked path: `primer_knowledge_graph/primer_knowledge_graph.audit.md`
- Starting branch: `docs/920-knowledge-graph-review`
- Reviewer(s): Codex, applying `primer-audit`
- Review boundary: whole-source reader, route, depth, semantic-locator and source-outline review at `debadbcb`; current HTML contents and sampled rendered pages inspected; companion examples executed; the #924 isolated accessibility sample is recorded below
- Core-concept depth matrix: brief r15, all 14 stable IDs and three route tiers
- Date: 2026-12-07
- Teaching-case contract: `primer_knowledge_graph/primer_knowledge_graph.case.md`, historical reconciliation `2d47558`
- Readiness decision: ready

## Scoped evidence update for #781

The retained R1 and M1 excerpts, extraction spans and approved citation now use the same ISO date strings as `examples/source_records.json`; offsets are relative to each record's text. The Python companion checks the published excerpts and three extracted spans before the Q4 repair trace. The previous whole-document review and its readiness verdict below remain evidence only for `5924434`, not a new whole-document pass. The retained matrix locators were checked against the new source for their stated passages. The four affected boundary, extraction, correction and disclosure rows received the independent scoped review recorded below. Their historical findings are retained for context. This scoped review did not itself establish current readiness; the #920 review below supersedes its whole-document limitation.

### Independent scoped depth and semantic review

At source `debadbcb3246e77a1212fe3dfc6bb9bda43baa7a` and brief `kg-398-brief-r14`, an independent Codex reviewer inspected the four affected rows against the actual passages and their reader promises. This is a scoped review, not a new whole-source read or an interactive accessibility test. The complete source and outline review at `5924434` remains historical evidence for the unchanged material: that revision is an ancestor, and the source diff consists of the targeted retained-text, extraction, correction and disclosure changes reviewed here. The other rows retain their historical depth judgements and separately recorded current locator checks.

- `kg-boundary`: lines 123–137 set source roles, exact retained text and scope; Q4 at 148 asks for both comparison and policy; 151 distinguishes those results, and the Orion counterexample at 153 requires a completeness rule before treating absence as denial. These passages let the reader formulate a bounded answer and recognise missing evidence.
- `kg-extraction`: lines 219–227 trace the minutes denial and three exact spans to participants, polarity, time and accepted rows; 229 tests conditional and imprecise language, while 233 distinguishes refusal from malformed data. The curated-row and general-extraction limits at 231–235 prevent the fixture from standing in for general NLP.
- `kg-correction`: lines 360–391 discriminate the first information loss from classification and presentation failures; 408–424 work the omitted-denial, repair and R2 correction and interpret the changed Q4 result. Lines 426–430 and 534–552 preserve prior evidence and test unchanged values with changed provenance. The source teaches a hand replay; companion `de978d28ae0a5d4048cbc735760485e264345fb7` checks a bounded synthetic rebuild, not durable publication.
- `kg-privacy`: lines 438–451 define purpose-specific views and approved citations; 455–462 compare Q4, Q5 and counts across paired releases; 464–466 explain filtering before aggregation and the residual inference risk. This is a synthetic disclosure exercise, not evidence that a deployed access-control system enforces the rule.

These four rows meet the bounded brief's explanation, action, interpretation and limitation requirements. The scoped judgement does not replace a current whole-document reader or accessibility review, and it does not certify external-source freshness or live access controls.

### Scoped correction replay follow-up

At companion revision `de978d28ae0a5d4048cbc735760485e264345fb7`, the Python example constructs a distinct `northbridge-synthetic-r2` input with source `s-register-r2` and locator `R2:P1-P2`. It rebuilds `c1`, verifies and carries the unchanged `c2` and `c6` sentences and directory identity, reopens the corrected database and checks their R2 evidence spans, and replays the original R1 answer. The pinned Python example passed. The R1 and R2 inputs here are synthetic and the corrected input is temporary; the example does not implement durable release publication. The source remains bound to `debadbcb3246e77a1212fe3dfc6bb9bda43baa7a`. This follow-up did not itself supply the independent review recorded above or establish whole-document readiness.

On 7 December, `just primer-audit primer_knowledge_graph` passed against audit commit `d0b2e18cce1d2bcec78a0c62ee24b21baeed8e11`: both pinned examples, the container build, render QA, freshness, scoped Markdown and offline link checks passed. The rebuilt PDF had the same extracted text and page count as the committed PDF; its creation timestamp differed, so the committed PDF was retained. That mechanical run did not renew the historical whole-document or interactive accessibility reviews; the #920 review below supplies a new whole-document review.

## Publication Date Reconciliation, 20 December 2026

Issue #1058 corrects the publication date from 10 November 2026 to 7 December 2026,
reflecting the substantive review recorded in #921. The bound source and
brief, including all route, concept and locator evidence, retain their recorded
revisions and review scope. The previous published outputs at `debadbc`
provide the comparison baseline.

The pinned `just all` and `just render-qa primer_knowledge_graph` passed. Each HTML
output matches its previously committed counterpart byte for byte after
substituting the publication date in the navbar. The 82-page PDF has the
same page count and extracted text per page after substituting its title-page
date and normalising whitespace. Raster samples of pages 1, 9, 41 and 54
were visually inspected. A separate 120 dpi raster comparison found identical
samples for the non-opening pages and a change confined to the date line on
page 1. The PDF remains untagged. Example execution, renewed technical and
source review, browser interactions and assistive-technology testing were
outside this date correction; earlier checks retain their original scope.

The regenerated files have these SHA-256 values.

- `primer_knowledge_graph.html`: `93645943e815fa7cc2abca74a8afa9211ab0dd5462e7137b4bfeae5ac97b070e`
- `primer_knowledge_graph.pdf`: `28a86d494ca258bbea3d015ab12ff955c2ea49b237a55774803fbddda58758df`

## Current accessibility sample for #924, 7 December 2026

At the 7 December checkpoint, the HTML and PDF last changed in source/output commit `debadbcb3246e77a1212fe3dfc6bb9bda43baa7a`; the tested checkout had the same HTML SHA-256 `418357138db2bdc7dfbfd1dc6f83e91115c4a882a6d6129948c096699fa1c77d` as the #922 sample. The hash was checked in the workspace after the Orca session, not logged inside that session; the operator reports mounting that workspace read-only. The launch command was not retained with the session log. This is the identity evidence available, not an in-session hash measurement.

The retained reviewer report `.scratch/accessibility-followup-2026-12-07/no-js-evidence.md` records that, with JavaScript disabled, Playwright 1.61.1 / Chromium 149.0.7827.55 in browser image `7f80e61e4489adc2e4d4ba6088ee175d5c05dca8617d97e706b0a47e9d67834f` found all 58 contents links visible with targets. Tab/Enter activated Introduction, What an Edge Lets You Ask, and A Complete Northbridge Question; after a three-second wait each destination was in the viewport. The report records three activations, not every link. The retained script logs viewport failures rather than asserting them; independent raw run output is not retained with that report, so these results are reviewer-reported. The test did not use a screen reader.

The operator reports launching a separate private, networkless container (`localhost/orca-investigation:temporary`, image ID `cbfeaaba3bbd41655a5b1fb6da8514d9f410b2f3820f44a28646b896dc5d4dd3`) that used Xvfb, a private D-Bus session, Orca 48.1 / AT-SPI 2.56.2, Firefox ESR 153.7.0 and Speech Dispatcher 0.12.0 with ALSA's null output. Firefox's content sandbox was disabled inside the container. Generated speech was captured in the Orca debug log; the null sink means audible delivery was not tested. No host desktop or real account was used. The run script and log are local scratch evidence, not durable dependencies: `.scratch/session-tmp/kg-isolated/run5.sh` (SHA-256 `676b479376ca8987b88aa8845d9093b93da898df1fef2c5827334f8bbaee06d8`) and `orca5.log`.

| Navigation | Generated Orca announcement or observation |
|---|---|
| `Ctrl+Home`, Tab, Enter on skip link | Announced “Skip to main content”, then the document title as heading 1. |
| `1`, `2`, `3` | Announced the title as heading 1, “1 Introduction” as heading 2, and “1.1 Graph Foundations and Terminology” as heading 3. |
| `Ctrl+Home`, Tab twice | Announced complementary content, navigation “Table of contents”, and the Introduction subsection toggle as collapsed. |
| Space twice, Tab, Enter | Announced expanded then collapsed, “1 Introduction link”, then named main content and “1 Introduction heading 2” at its destination. This was the Introduction branch, not the Northbridge branch. |
| `Escape`, `Ctrl+Home`, `g` | Announced the evidence image description: R1's affirmation, M1's denial, their disagreement on 15 March and the withheld Q4 conclusion. |

This is a sampled generated-speech and navigation result, not an audible-output test, comprehensive accessibility review or conformance claim. Other contents branches, screen readers and browser combinations were not tested. The earlier off-screen title observation remains historical and was not rechecked. The unchanged PDF remains untagged; no PDF tag-tree or assistive-technology test was performed. No reproduced defect requiring a separate issue arose in these samples. This advisory evidence does not itself change the existing content, structural or release-readiness decisions.

## Accessibility and brief reconciliation for #922, 7 December 2026

Brief r14's release plan listed keyboard, browser accessibility-tree, screen-reader and PDF tag-tree checks without distinguishing changes that require them from advisory checks. The wording originated in `bddf2cf` on 12 November, before the policy distinction in `58f2194` on 16 November; brief r14 later retained that wording when rebound on 6 December and also described #421 as outstanding. The #421 heading/ARIA change required interactive checks; the 20 November reconciliation below records them against HTML SHA-256 `a95275f8eee047356e9003e386c1cd972de064c444404141d0da6cd1621c56b6`. That evidence is retained for that revision only. The later #781 source and output changes do not change navigation mechanisms, controls, heading/ARIA rendering rules, PDF tagging or reading-order support. The brief r15 now names the policy's triggers, preserves the earlier evidence and requires the ordinary build, render, freshness, link and visual checks. This is an explicit revision of the earlier release plan, not a claim that advisory tests passed or that the old interactive sample covered the current HTML. Stable reader promises, route tiers and concept IDs did not change; the #920 content, route, outline and semantic-locator review remains applicable to the unchanged source and those unchanged promises.

As an additional current sample, `TMPDIR=/home/mcooney/workspace/ai_assisted_research/.scratch/session-tmp just browser-qa primer_knowledge_graph/primer_knowledge_graph.html` passed at checkout `64fb35c9fd364c08431df8105489def133d9896e`, clean before this documentation change. Playwright 1.61.1 / Chromium 149.0.7827.55 in image `7f80e61e4489adc2e4d4ba6088ee175d5c05dca8617d97e706b0a47e9d67834f` checked JavaScript-on skip-link focus, landmarks, the first contents toggle and link. The HTML SHA-256 was `418357138db2bdc7dfbfd1dc6f83e91115c4a882a6d6129948c096699fa1c77d`. The script skipped the JavaScript-off MathML fallback and renderer control because this primer has no MathML sibling; it did not test the current contents with JavaScript disabled or use a screen reader. No new PDF tag-tree check was made; the unchanged print companion reports `Tagged: no`, and no tagging or accessible reading-order claim is made. The previously observed off-screen title behaviour is retained in the historical Firefox/Orca evidence below, not characterised as a new regression or a current pass.

At the #922 checkpoint, the 7 December #920 review and its successful pinned examples, build, scoped links, freshness, metadata and sampled visual inspection applied to unchanged source and outputs. Together with the current browser sample and the historical #421 checks at their stated scopes, these satisfy the revised brief and applicable policy for the bounded publication decision. At this #922 checkpoint the current screen-reader and no-JavaScript contents checks remained advisory and unperformed; the later #924 samples are recorded above. This decision does not establish accessibility conformance or production accuracy.

## Whole-document review for #920, 7 December 2026

**Content gate: pass** for the bounded illustrative primary and alternative routes. **Structural gate: pass. Release readiness: ready** for the bounded publication scope, after the #922 reconciliation below. The complete reader and structure review found no blocking depth or structural defect. The historical #421 interactive checks cover the earlier heading and ARIA change; the current content-only revision does not require repeating them under the publication accessibility policy. The unperformed checks are not claimed as passed, and the PDF remains untagged.

Reviewed `primer_knowledge_graph.md` at `debadbcb3246e77a1212fe3dfc6bb9bda43baa7a`, brief r14, case contract `2d47558`, and current checkout `c70758a4f0fdbb4f6d8442fa945155f1997cf6ba`. Source read coverage: 1-100, 101-200, 201-300, 301-400, 401-500, 501-600, 601-700, 701-800, 801-893. The reader starts with graph vocabulary and a complete Q4 preview, then constructs and queries the ledger, diagnoses and corrects it, applies audience rules and evaluates releases; the literature and dependency cases transfer the method before the deliberately lossy topology and storage branches. The printed spans, ledger and classified results support hand work without requiring software. Correction retains the R1 answer while R2 changes the date and provenance. The source supplies enough intermediate reasoning to explain the result and recognise the limits within this bounded promise.

The full source and rendered HTML contents were inspected in sequence. The boundary and section-depth decisions in the tables below were re-examined against the current passages: retain all 13 top-level sections. The brief introduction establishes graph and evidence terms before the Northbridge preview (3–49); combining them would delay the motivating question. Design specifies sources and answer contracts (117–155), whereas the ledger constructs records (157–257); merging them would hide the boundary decision. Temporal interpretation and selection share a chapter (259–357), followed by diagnosis (358–431), then audience and release decisions (432–555): these transitions preserve their different inputs. Literature's work/version/study/cohort joins (558–646) and dependencies' build-scoped paths (647–754) require separate examples before the comparison (739–753); combining them would obscure the different join grains. The alternative projection (755–807) develops a different, deliberately lossy operation before practice (808–833). Storage (834–886) is a reference comparison after the taught routes; further reading (887–893) is a brief source destination. Its placement avoids interrupting the case. Each H3 marks a step or decision within its parent; no structural change is needed for the promised reader journey.

The current HTML contents were read through all 13 sections and their children. `python3 -I maintenance/scripts/check/primer_outline_compare.py primer_knowledge_graph/primer_knowledge_graph.md primer_knowledge_graph/primer_knowledge_graph.html` reported no ATX H2/H3 candidate differences or ambiguities; this is advisory. HTML SHA-256 is `418357138db2bdc7dfbfd1dc6f83e91115c4a882a6d6129948c096699fa1c77d`. The source's graph figure has an explanatory alternative and surrounding interpretation (71–75); its meaning was reviewed in the source and sampled render; the later #924 sample above records a current screen-reader announcement.

The transition table below was retraced against all current source passages, including the complete primary case and alternative projection; its `illustrative` statuses describe the hand-worked prose. The primary route moves from source and identity decisions (123–197), three extracted spans and seven-row ledger (219–257), date classification and Q4 (265–342), diagnosis and R2 replay (360–430), disclosure (438–466), evaluation and regression (494–552). The alternative derives five edges from six positive assertions (761–775), works the two-hop path, components and degree (779–798), then returns to the dated ledger (802–806). The unchanged matrix retains all 14 IDs. All four locators in each row were read for their described explanation, action, interpretation and limitation at the current source, separately from the mechanical reachability check; no wrong mapping or unresolved primary/alternative row was found. The four #781 rows also retain their prior independent scoped review above; this new reader review is not an independent replication of that review.

Practice asks distinct decisions, not only recall: Q6 uses the corrected literature version and removes the window condition, producing two studies but one cohort (819, 830); Q7 tests both cross-build false paths and distinguishes an absent inventory from a known fixed release (820, 831); Q8 works 2/3 precision and 2/2 recall and explains why positive topology cannot establish disagreement (821, 832). The answer steps expose where an incorrect join or denominator arises. A new Orion request at 153 requires a completeness guarantee and active-population evidence before absence can imply denial; 727–735 applies the same distinction to a missing inventory. These checks support the promised bounded transfer, without implying an independent performance evaluation.

Current sampling checked Q4's opposing rows and exclusive boundary (328–342), C's corrected interval and carried-forward evidence (414–428), retrieval arithmetic (498–512), and positive projection counts and path (761–804) against the printed inputs. The literature and dependency cases are synthetic, not independently measured. Earlier standards checks remain historical except the following 7 December primary-source samples: RDF 1.1 triple/set and dataset definitions, RDFS domain/range, SHACL validation, DuckDB 1.4 Python connection, igraph data-frame/vertex construction, tidygraph table activation, and Neo4j 5 MATCH documentation were consulted at the linked references in source 806, 844–846, 852, 869 and 881. This is a risk-selected sample, not verification of every linked standard or an executed reasoner, graph service or live access control.

`TMPDIR=/home/mcooney/workspace/ai_assisted_research/.scratch/session-tmp just primer-audit primer_knowledge_graph` passed on 7 December at checkout `c70758a`; both offline pinned Python/DuckDB and R examples, evidence and locator checks, container build, render QA, freshness, scoped Markdown and offline link checks passed. Python tests its bounded temporary-database rebuild; R reads the precomputed positive fixture, not the ledger-to-projection derivation. Pandoc image `61d7d31cd74fba20b6ac708c108fa8879f3a7106b9f0226f30debe2be130771a` used Pandoc 3.11. The rebuilt HTML matched the committed HTML; rebuilt and committed PDF extracted text and page count matched, while PDF metadata differed, so the committed PDF was retained. `pdfinfo` reports 82 pages and `Tagged: no`. Raster samples of the rebuilt PDF pages 1 (opening and contents), 9 (evidence figure), 41 (disclosure prose/table) and 54 (literature table) were visually inspected: legible, with no clipping observed. Page 41 is the fallback rather than a code listing; the source has no fenced code sample. This sample is not exhaustive.

The 20 November browser, keyboard, no-JavaScript and screen-reader observations below remain historical. #781 changed content and regenerated output, not navigation mechanisms, interactive controls, or heading/ARIA rendering rules. Under `maintenance/docs/publication-accessibility.md`, interactive checks for that content change are advisory, while known regressions still require resolution. See the #922 reconciliation for the browser sample at that checkpoint and #924 above for later samples.

## Schema-2 reconciliation, 27 November 2026

The source, brief and case remain at the revisions recorded below. A new full-source reading and outline review informed this migration; prior companion execution, source checks and interactive accessibility work remain historical rather than being represented as new runs. Issue #481 identifies a misleading source-role description: R1 and M1 supply Q4 applicability assertions, whereas D1 supplies identity and affiliation context and supports the separate `c3` path. The five former example locators at table headers now identify worked rows. The semantic locator check inspected all four locators for each of the 14 concept rows at source `5924434`; a header identified a table but did not pinpoint its worked evidence. This check does not itself repeat companion execution or prove all claims.

## Historical content review at 5924434

Compared source `9ceb2d2` to `5924434`, brief r12 to r13 and audit r15 to
r17. Reviewed the structural changes, adjacent reasoning, primary and
alternative paths, the 14 concept passages, and the new property-graph
example against the current source. Locators below refer to Markdown at
`5924434`, not rendered pages. Source SHA-256 is
`74e0d4fb5a7add90685da8fc7f94461eeb67ce4c4d976658c0da8383144332f7`.

**Content gate: pass** for the bounded illustrative primary and alternative
routes and reference-only storage. The four-part introduction grounds terms,
ledger and graph choices before the case. Northbridge remains an orientation,
and the shortened design retains the source boundary, answer contracts and
Orion completeness counterexample. The merged evidence and question chapter
connects temporal classification to selections. Literature and dependency
chapters each retain a complete source, query, correction and limit. The
property-graph addition shows both dated outcomes and why collapsing edges
loses evidence. No blocking primary or alternative depth gap was found.
This is a content judgement, not a release or accessibility approval.

## Outline and hierarchy review

- Source read coverage: 1-100, 101-200, 201-300, 301-400, 401-500, 501-600, 601-700, 701-800, 801-893
- Rendered contents: **checked** against committed HTML at `debfbc3`, inspecting the numbered heading sequence and comparing it with the source. `python3 -I maintenance/scripts/check/primer_outline_compare.py primer_knowledge_graph/primer_knowledge_graph.md primer_knowledge_graph/primer_knowledge_graph.html` found no ATX H2/H3 differences or ambiguous conversions; it is advisory and does not judge hierarchy.

| Actual section and hierarchy at reviewed revision | Purpose and parent/child relationship | Adjacent sibling boundary and rationale | Finding and disposition |
|---|---|---|---|
| Introduction 3–43; four H3s | Terms and reader route lead from graph foundations to evidence and when modelling helps. | 35–43 routes the reader; 45–49 starts the specific Q4 journey. Splitting prerequisites into an isolated chapter would delay the motivating case. | Retain; the orientation and exclusions precede the worked route. |
| Northbridge 45–115; four H3s | Source, interpretation, repair and release form a compact complete preview. | 113–119 turns the preview into a design exercise. Merging design into the preview would blur summary and detailed replay. | Retain; the children mark stages of one question. |
| Design 117–155; boundary and contracts | Source roles (123–137) constrain Q1–Q5 (141–153). | 151–155 specifies answer expectations and missing evidence; 157–163 begins representation. Keeping these apart makes input selection precede modelling. | Retain; the two children mark the source and question decisions. |
| Ledger 157–257; mentions, claims, extraction and provenance | Identification (163–197), qualified assertions (201–215), admission (219–247) and provenance (251–257) build the records. | 247–257 supplies inspectable records; 259–269 applies dates and policy to them. | Retain; grouping provenance with construction preserves the source-to-row chain. |
| Interpretation and questions 259–357; time, disagreement and queries | Temporal and conflict rules (265–291) support progressively bound direct and path queries (297–352). | 354–360 makes those answers the baseline for diagnosis. Splitting time from queries would make the classification handoff less visible. | Retain; seven children distinguish reusable rules and answer operations. |
| Diagnosis 358–431; failure tracing and passes | Stage discriminators (371–404) lead to controlled repair and correction (408–430). | 424–430 compares revised evidence; 432–438 constrains who may receive results. | Retain; repair decisions and audience decisions have different inputs. |
| Governance 432–555; access, releases, evaluation and regression | Audience views (438–466) precede release identity (472–490), scoring (494–530) and regression (534–554). | 550–558 completes the case before applying the method to literature. The sequence avoids scoring unauthorised outputs. | Retain; the child order follows the output dependencies. |
| Literature 558–646; model, query, correction and audit | The evidence set and cohort identity (564–596) support a query (598–610), corrected version (612–635) and interpretation (637–645). | 643–651 closes the research boundary before introducing build-scoped dependency evidence. Combining cases would obscure different join grains. | Retain; each child is a reproducible stage of the transfer case. |
| Dependencies 647–754; inventory, traversal, correction, scope and comparison | Build-specific instances (651–682) lead to range tests (684–697), replay (699–717), limitations and cross-domain synthesis (719–753). | 739–757 compares case decisions before the optional topology route. Moving the comparison into literature would precede the second example. | Retain; synthesis benefits from following both inputs. |
| Positive projection 755–807; view, calculations and return | Selection (761–775) feeds paths and components (779–798), then evidence interpretation (802–806). | 802–810 exposes information loss before practice. Merging it into storage would hide its status as an alternative taught route. | Retain; the distinct lossy view requires its own derivation. |
| Practice 808–833; questions and worked answers | Eight decisions (812–821) have feedback (825–832), including changed conditions and transfer joins. | 830–838 completes exercises before representation reference. Combining answers with each question would reduce self-testing; separate headings support it. | Retain; feedback follows each corresponding task. |
| Storage 834–886; schema, RDF, property graphs and companion | Schema and validation (840–846) precede RDF (852–865), property representation (869–877), and bounded companion notes (881–885). | 881–889 distinguishes implementation limits before external reading. Moving reference details earlier would interrupt the hand-worked primary route. | Retain; children compare representations rather than introduce a new required service. |
| Further Reading 887–893 | Annotated sources offer standards and disclosure follow-up after the reference. | 883–893 moves from companion limits to external material; no following sibling. Integrating each link into the case would weaken a concise lookup destination. | Retain as a deliberately brief reference. |

## Reader-scale section depth

| Section and IDs | Teaching job and reasoning | Application or interpretation | Limit | Disposition |
|---|---|---|---|---|
| Introduction 3–43; kg-boundary, kg-claims | Four H3s establish graph terms, evidence ledgers, modelling choices and routes. | 7–33 compares graph and ledger and motivates a modelling decision. | 35–43 defines background and scope. | retain; expanded orientation gives the first case a usable vocabulary. |
| Northbridge 45–115; primary | Orient the complete source-to-release chain. | 87–115 covers answer, failure, disclosure and release. | 47–49 and 113–115 bound the synthetic case. | retain as orientation; detailed replay follows. |
| Design 117–155; kg-boundary | Consolidated boundary and answer contracts lead to the Orion counterexample. | 121–155 | 151–155 distinguishes absence from completeness. | retain; shortened reasoning still supports the design decision. |
| Evidence Ledger 157–257; kg-mentions, kg-claims, kg-extraction, kg-duckdb | Mention decisions, qualified assertions, extraction and source trace. | 180–257 | 229–235, 253–257 | retain; construction leads to inspectable evidence. |
| Interpret Evidence and Answer Questions 259–357; kg-temporal, kg-queries | One H2 links temporal classification and conflict policy to the query operations. | 263–291, 293–355 | 269–273, 350–355 | retain; continuous reasoning avoids an artificial chapter break. |
| Diagnose and Correct 358–431; kg-correction | Locate the first failure and compare three controlled passes. | 371–429 | 429–431 | retain; correction and changed sources have distinct consequences. |
| Govern Disclosure and Release 432–555; kg-privacy, kg-evaluation | Audience selection precedes scoring and regression. | 451–466, 498–552 | 530, 554 | retain; interpretation remains bounded to synthetic outputs. |
| Literature 558–646; primary transfer | Source/version/study joins, filtered results and correction. | 598–645 | 645 | retain as an independent H2; the case exposes overlapping evidence. |
| Installed Dependencies 647–754; primary transfer | Build-scoped traversal, advisory applicability, correction and comparison. | 684–753 | 696, 727–735 | retain as a separate H2; the case needs its own build and version assumptions. |
| Positive Projection 755–807; kg-r-projection | Derive a lossy view and analyse paths and components. | 761–806 | 803–806 | retain; topology does not settle the source evidence. |
| Practice 808–833; primary and alternative | Apply earlier decisions with worked answers. | 812–833 | 810, 833 | retain; exercises deliberately reuse bounded assumptions. |
| Storage 834–886; kg-rdf, kg-property, kg-storage, kg-duckdb | Four H3s cover schema, RDF, property graphs and companion implementation. | 838–877, 879–885 | 846, 863, 873, 883 | retain; the expanded property-graph example distinguishes evidence, interpretation and access. |
| Further Reading 887–893 | Signpost sources for further study. | 889–893 | References do not independently validate an implementation. | retain as a deliberately brief reference. |

## Route transition evidence

The primary and alternative paths were revisited at `5924434`. Operations
are illustrative; historical companion execution does not change their status.
Numbers in the table are current source Markdown lines.

| route_id | concept_id(s) | transition (from to) | linked input and reader operation | intermediate reasoning or decision | result | interpretation | material limitation | execution status | gap and reader consequence |
|---|---|---|---|---|---|---|---|---|---|
| route-python-duckdb | kg-boundary | source boundary to question contract | 53–55, 125, 129–149: admit R1/M1 for Q4 applicability; D1 supplies identity and affiliation context; fix endpoints and day | 123–137, 151: separate designated source role from comparison policy | Q4 contract selects the two-source proposition; passed to mention matching | 151–155: one-source applicability differs from two-source agreement | 55, 137, 153: no completeness or operational authorisation | illustrative | No gap; reader can justify admissible evidence before construction. |
| route-python-duckdb | kg-mentions | question and excerpts to shared identities | 57–59, 180–193: match version/project occurrences under M1 topic, inspect directory IDs | 180–195: issuer/context support links; Alex has no discriminator | Policy/Atlas IDs link the Q4 participants; unresolved `m-alex` feeds authorised Q5 | 195–197: identifier consistency does not prove identity; abstention preserves reviewability | 59, 182, 195: absent topic or missed candidate can defeat a link | illustrative | No gap; no forced Alex merge is required by the next assertion step. |
| route-python-duckdb | kg-claims, kg-extraction | identities and spans to qualified assertions | 61–69, 207–227: read R1 affirmation and M1 denial using accepted endpoint IDs | 215, 219–233: check meaning, negation, dates and conditions; refuse unsupported candidates | Separate `c1`/`c5`, plus `c4`, enter seven-row ledger 235–245 | 247: same proposition permits comparison without fusing source assertions | 77, 203, 229–235: completeness, independence and four curated rows | illustrative | No gap; reader can explain what was extracted, curated or refused. |
| route-python-duckdb | kg-duckdb, kg-claims | admitted rows to evidence-preserving ledger lookup | 237–257: select `c5`, follow source and locator to M1 sentence 2 and its mention | 251–257, 322: source is required; mention is optional, so `c7` survives lookup | Rows with inspectable evidence feed classification and queries | 255–257: origin, authority and evidence integrity differ; persistence is optional (881) | 253, 881–883: offsets can drift; database schema does not enforce the whole contract | illustrative | No gap within hand route; companion persistence is verified separately, not a prerequisite. |
| route-python-duckdb | kg-temporal | qualified ledger to dated evidence | 265–271: classify each row at requested day; retain polarity | 269, 283–291: same proposition/scope first, conflict before indeterminacy | `c1`/`c5` applicable on 15 March; `c5` indeterminate on 16 March (328–338) | 269, 340: applicable evidence may deny applicability; changed abstention has a changed reason | 267, 273, 279: unknown is not continuation or knowledge history | illustrative | No gap; temporal state is handed explicitly to policy, not erased by aggregation. |
| route-python-duckdb | kg-queries, kg-temporal, kg-duckdb | selection and dates to Q1/Q2/Q3/Q5 answers | 299–324: bind roles/sources; Q1 retains register rows; Q2 binds owner object; Q3 keeps both polarities; Q5 inspects `r2` | 303–314, 320–324: classify dates, preserve identity and evidence joins | Q1 date table; Morgan at snapshot with later continuity unknown; both minutes rows; unresolved Alex | 310–316, 320–324: name, time support, assertion set and review decision have different answer shapes | 308, 314–316, 322–324: no inferred continuity, cardinality or attendance edge | illustrative | No gap; the owner result does not smuggle a later valid date into evaluation. |
| route-python-duckdb | kg-queries, kg-temporal | classified Q4 rows to comparison and applicability answer | 89–95, 328–338: bind version 1/Atlas, select both sources, classify `c1`/`c5` | 91, 289, 328: opposing applicable polarities trigger disagreement then withholding | 93, 342: two-sentence citations and justified abstention; 340 explains next-day change | Comparison and applicability are separate determinations, including where one source alone is applicable | 93–95, 340–342: no true governing-policy conclusion; a different rule needs authority | illustrative | No gap; these answer records become the correction baseline at 354–356. |
| route-python-duckdb | kg-queries, kg-temporal, kg-correction | ledger joins to bounded path and impact dependency | 346: match `c1` object to `c3` subject on Atlas; reject `c7` | 348–350: keep types, source, polarity and each hop's time support | 350: path supported on 1 January, indeterminate on 1 March, outside on 1 April; dependency recorded at 356 | 348–352: node path differs from evidence-pair count and applicability propagation | 352: shared organisation does not extend version 1 to Orion | illustrative | No gap; correction can revisit the dated path as well as Q4. |
| route-python-duckdb | kg-correction | bad answer and retained span to repaired construction | 99–101, 373–391: inspect first divergence in source/candidate/admission/selection/policy/presentation | 381–387, 410–412: hold sources/date/policy fixed and restore only `c5`; boundary-test classifier separately | A supported becomes B disagreement/abstention with both rows and citations | 369, 383, 412: repair restores evidence rather than settles the dispute | 375, 387, 391: validation alone, indefinite extension or re-extraction cannot cure every later-stage defect | illustrative | No gap; repaired G-B supplies the controlled baseline for source revision. |
| route-python-duckdb | kg-correction, kg-temporal, kg-queries | repaired baseline to R2 derivations and changed answers | 408–422: replace register sentence 1, retain sentences 2/3 and snapshot context, rebuild register derivations | 414–428: preserve R1; reverify unchanged spans and classify all dependent hops | 420–428: `c1` exclusive end 1 March; `c2`/`c6` values retained with R2 provenance; Q4 refuted; 1 March path outside | 424–426: no applicable disagreement is not agreement; unchanged values still need revised evidence | 103, 430: hypothetical correction; do not overwrite old history or claim authority | illustrative | No gap; revised derivations feed release impact set at 474–478. |
| route-python-duckdb | kg-privacy | answer records and restricted identity to permitted evidence views | 107–109, 438–460: fix paired releases, approved sentences and ordinary/authorised purpose | 451–466: filter before traversal/count/citation; compare identical ordinary inputs | 457–462: same Q4, sentence lookup, fixed Q5 and zero visible links; authorised views differ | 449, 462–466: two candidate paths are not two attendees; masking labels leaks counts | 466, 488: combinations, caches and provenance still require a threat model | illustrative | No gap; audience-authorised outputs, not internal answers, become evaluation inputs. |
| route-python-duckdb | kg-evaluation, kg-privacy | permitted outputs to defined items and interpreted measures | 494–508: define assertion/answer units and audience; Pass A returns only `c1` | 498–512: distinguish retrieval from full answer and score C against its own R2 reference | 506–524: A precision 1/1, recall 1/2; B 2/2 each; coverage 2/5, policy agreement 5/5 | 508, 524: relevant returns can omit decisive evidence; definitions explain different success measures | 528–530: zero denominators, deduplication and tiny synthetic items; no empirical accuracy | illustrative | No gap; evaluation definitions specify the release regression expectations. |
| route-python-duckdb | kg-correction, kg-evaluation, kg-privacy | evaluated G-B/G-C to release acceptance record | 474–490, 534–548: compute impact from three register derivations and compare answer records | 540–552: compare boundary dates, same-value citations, changed abstention causes, dated path and paired disclosure | 540–548: Q1 gap at 1 March, Q2/c6 new evidence, Q4 refutation, changed path, unchanged undated edge | 550–552: values alone cannot establish a correct release | 490, 554, 883: named approval and live enforcement/publication need separate implementation | illustrative | No gap within agreed teaching route; no deployed release is claimed. |
| route-r-projection | kg-r-projection | ledger and entity set to positive edge view | 757–771: select six positive rows, group ordered triples, retain all eight entity IDs | 761–775: `c4`/`c6` collapse; declared vertices preserve two isolates | Five edges/eight vertices become topology input; companion independently reads fixture (806, 883) | 773–775: edge count differs from assertion count and selection does not describe activity | 761, 773, 883: polarity/time/provenance/claim IDs lost; no Python correction synchronisation | illustrative | No gap; executed R construction does not execute this ledger-to-view derivation. |
| route-r-projection | kg-r-projection | edge view to paths, components and node measures | 779–798: expand outgoing neighbours, ignore direction for weak connectivity, count in/out edges | 779–783: unit costs, no reverse route, six connected nodes and two isolates | Two-hop path, three weak components, eight strong singletons; directional degree sums five, Atlas total three | 781, 798: measures describe chosen costs and edges, not confidence or influence | 781, 798: weighted search or parallel edges can change measures | illustrative | No gap; prose supplies derivation and interpretation independently of passing R assertions. |
| route-r-projection | kg-r-projection | topology result to dated evidence interpretation | 802–804: compare same positive triple under R1/R2, then select/date-filter a new view | Unchanged undated edge versus revised `c1` outside; cross-source policy precedes decision-view projection | Original dated register edge present; corrected absent; return to Q4 ledger for cause | 802–804: unchanged topology is expected, absence can encode several causes | 804, 883: a dated label alone does not qualify each hop; companion is not synchronised | illustrative | No gap under retained alternative scope; dated analysis needs a newly constructed scoped input. |

## Adversarial depth gate

All 14 concept rows were reviewed at `5924434` and reread at `debadbcb` for #920 as described above. The four affected rows additionally received the independent scoped review above.

| route_id | route tier | concept_id | explanation locator | example/action locator | interpretation locator | limitation locator | evidence revision | reviewer | status | finding | scope decision |
|---|---|---|---|---|---|---|---|---|---|---|---|
| route-python-duckdb | primary | kg-boundary | `primer_knowledge_graph/primer_knowledge_graph.md:123` | `primer_knowledge_graph/primer_knowledge_graph.md:148` | `primer_knowledge_graph/primer_knowledge_graph.md:151` | `primer_knowledge_graph/primer_knowledge_graph.md:153` | debadbcb3246e77a1212fe3dfc6bb9bda43baa7a | Codex (independent scoped review) | verified | Source roles and Q1–Q5 make evidence selection and refusal reproducible. | Retain synthetic bounded primary promise; no world-completeness claim. |
| route-python-duckdb | primary | kg-mentions | `primer_knowledge_graph/primer_knowledge_graph.md:163` | `primer_knowledge_graph/primer_knowledge_graph.md:193` | `primer_knowledge_graph/primer_knowledge_graph.md:195` | `primer_knowledge_graph/primer_knowledge_graph.md:197` | debadbcb3246e77a1212fe3dfc6bb9bda43baa7a | Codex | verified | Context/issuer support links; Alex abstention preserves the unresolved occurrence and repair evidence. | Retain; production resolution calibration is excluded in brief and source 39–43. |
| route-python-duckdb | primary | kg-claims | `primer_knowledge_graph/primer_knowledge_graph.md:201` | `primer_knowledge_graph/primer_knowledge_graph.md:239` | `primer_knowledge_graph/primer_knowledge_graph.md:247` | `primer_knowledge_graph/primer_knowledge_graph.md:215` | debadbcb3246e77a1212fe3dfc6bb9bda43baa7a | Codex | verified | Qualified source assertions preserve polarity, time, roles and comparison grain; 71–73 and 838–844 explain visual/formal distinctions. | Retain; curated rows and assumed context remain explicit (182, 235). |
| route-python-duckdb | primary | kg-temporal | `primer_knowledge_graph/primer_knowledge_graph.md:265` | `primer_knowledge_graph/primer_knowledge_graph.md:271` | `primer_knowledge_graph/primer_knowledge_graph.md:340` | `primer_knowledge_graph/primer_knowledge_graph.md:267` | debadbcb3246e77a1212fe3dfc6bb9bda43baa7a | Codex | verified | Classification, polarity, comparison and conflict-first policy remain distinct; 291 works a policy alternative. | Retain case day/exclusive-end convention; no invented continuity. |
| route-python-duckdb | primary | kg-extraction | `primer_knowledge_graph/primer_knowledge_graph.md:219` | `primer_knowledge_graph/primer_knowledge_graph.md:225` | `primer_knowledge_graph/primer_knowledge_graph.md:233` | `primer_knowledge_graph/primer_knowledge_graph.md:229` | debadbcb3246e77a1212fe3dfc6bb9bda43baa7a | Codex (independent scoped review) | verified | Worked spans lead to accepted rows; refusals distinguish uncertainty from malformed records. | Retain declared patterns and four curated rows; general NLP excluded. |
| route-python-duckdb | primary | kg-duckdb | `primer_knowledge_graph/primer_knowledge_graph.md:251` | `primer_knowledge_graph/primer_knowledge_graph.md:322` | `primer_knowledge_graph/primer_knowledge_graph.md:881` | `primer_knowledge_graph/primer_knowledge_graph.md:883` | debadbcb3246e77a1212fe3dfc6bb9bda43baa7a | Codex | verified | Required source and optional mention support hand replay including c7; optional reopen/query companion passed separately. | Retain narrowed standalone ledger promise agreed in brief r10 and contract; persistence is optional and does not enforce full semantics. |
| route-python-duckdb | primary | kg-queries | `primer_knowledge_graph/primer_knowledge_graph.md:297` | `primer_knowledge_graph/primer_knowledge_graph.md:328` | `primer_knowledge_graph/primer_knowledge_graph.md:342` | `primer_knowledge_graph/primer_knowledge_graph.md:352` | debadbcb3246e77a1212fe3dfc6bb9bda43baa7a | Codex | verified | Q1–Q5 selections and typed c1/c3 join preserve classifications, evidence and scope. | Retain illustrative operation; later ownership and Orion applicability are not inferred. |
| route-python-duckdb | primary | kg-correction | `primer_knowledge_graph/primer_knowledge_graph.md:360` | `primer_knowledge_graph/primer_knowledge_graph.md:408` | `primer_knowledge_graph/primer_knowledge_graph.md:424` | `primer_knowledge_graph/primer_knowledge_graph.md:430` | debadbcb3246e77a1212fe3dfc6bb9bda43baa7a | Codex (independent scoped review) | verified | First-loss diagnosis, A/B/C, R2 carry-forwards and 538–552 regression teach changed results and changed evidence. | Retain hand replay plus bounded optional rebuild; durable publication excluded (883). |
| route-python-duckdb | primary | kg-evaluation | `primer_knowledge_graph/primer_knowledge_graph.md:494` | `primer_knowledge_graph/primer_knowledge_graph.md:504` | `primer_knowledge_graph/primer_knowledge_graph.md:508` | `primer_knowledge_graph/primer_knowledge_graph.md:530` | debadbcb3246e77a1212fe3dfc6bb9bda43baa7a | Codex | verified | Fixed evidence/answer units explain arithmetic, missing-denial consequences and 2/5 versus 5/5 denominators. | Retain illustrative tiny gold set; no independent accuracy study promised. |
| route-python-duckdb | primary | kg-privacy | `primer_knowledge_graph/primer_knowledge_graph.md:438` | `primer_knowledge_graph/primer_knowledge_graph.md:451` | `primer_knowledge_graph/primer_knowledge_graph.md:462` | `primer_knowledge_graph/primer_knowledge_graph.md:466` | debadbcb3246e77a1212fe3dfc6bb9bda43baa7a | Codex (independent scoped review) | verified | Paired releases resolve approved citations and derive identical ordinary responses and visible counts. | Retain synthetic view reasoning; live enforcement/threat-model validation excluded (554, 883). |
| route-r-projection | alternative | kg-r-projection | `primer_knowledge_graph/primer_knowledge_graph.md:757` | `primer_knowledge_graph/primer_knowledge_graph.md:761` | `primer_knowledge_graph/primer_knowledge_graph.md:798` | `primer_knowledge_graph/primer_knowledge_graph.md:804` | debadbcb3246e77a1212fe3dfc6bb9bda43baa7a | Codex | verified | Deduplication, neighbour expansion, weak/strong components and degree are derived, then returned to evidence. | Retain lossy independent fixture and no correction synchronisation (883); alternative tier unchanged. |
| route-graph-storage | reference-only | kg-rdf | `primer_knowledge_graph/primer_knowledge_graph.md:852` | `primer_knowledge_graph/primer_knowledge_graph.md:858` | `primer_knowledge_graph/primer_knowledge_graph.md:861` | `primer_knowledge_graph/primer_knowledge_graph.md:863` | debadbcb3246e77a1212fe3dfc6bb9bda43baa7a | Codex | verified | Qualified resources retain evidence; 840–846 distinguish classification, validation and source assertion. | Retain bounded worked mapping and bridge; no executed reasoner/SHACL/SPARQL integration. |
| route-graph-storage | reference-only | kg-property | `primer_knowledge_graph/primer_knowledge_graph.md:869` | `primer_knowledge_graph/primer_knowledge_graph.md:871` | `primer_knowledge_graph/primer_knowledge_graph.md:873` | `primer_knowledge_graph/primer_knowledge_graph.md:873` | debadbcb3246e77a1212fe3dfc6bb9bda43baa7a | Codex | verified | Parallel assertions preserve source and time; the worked dates expose conflict and indeterminacy. | Retain short reference comparison, not a taught service route or executed Cypher. |
| route-graph-storage | reference-only | kg-storage | `primer_knowledge_graph/primer_knowledge_graph.md:875` | `primer_knowledge_graph/primer_knowledge_graph.md:877` | `primer_knowledge_graph/primer_knowledge_graph.md:885` | `primer_knowledge_graph/primer_knowledge_graph.md:883` | debadbcb3246e77a1212fe3dfc6bb9bda43baa7a | Codex | verified | Workload choice and prospective exchange test use the worked evidence and answer records as acceptance criteria. | Retain reference-only serving guidance; no benchmark, migration or Neo4j service promise. |


## Historical reader-scale and practice judgement

The walkthrough gives a beginner the question and necessary graph vocabulary before the detailed ledger; it then returns to the same assertions for selection, correction, audience policy and release. The literature and dependency cases provide different inputs, independently defined joins and corrections, while the projection explicitly loses evidence. Practice 812–832 asks for both altered dates and cross-domain joins. For question 7, merging the two Parser instances creates two cross-build paths; the worked answer identifies each and distinguishes a missing inventory from a known fixed version. Question 8 computes 2/3 precision and 2/2 recall before explaining why positive topology cannot answer Q4. These worked answers expose intermediate mistakes rather than only reporting labels. The cases remain synthetic and the reference section does not promise a deployed graph service.

## Evidence provenance and revision review

| Evidence | Revision and method | Current consequence |
|---|---|---|
| Structural and teaching review | New manual review of the `9ceb2d2` to `5924434` source diff, moved chapter boundaries, adjacent route transitions, 14 concept locators and the new property-graph example; brief r12 to r13 and audit r15 to r16. | Content pass above; no new execution or external source check is implied. |
| Earlier full review and standards | Audit r15 and its predecessors record complete reading at `3f3d384`, targeted review at `9ceb2d2`, and scoped W3C checks on 12 November; other source/API checks date to 11 November at `1ee9f80`. | Retained as historical evidence for unchanged claims; not every citation or dependency was independently rechecked. |
| Python and R | `just examples` rerun against source `5924434`; both pinned companion manifests pass. | Execution remains bounded to the companions; the primary prose, projection derivation, disclosure and release are illustrative. |
| Rendering and visual checks | `just all` and `just render-qa primer_knowledge_graph` rerun from source `5924434`; representative pages 1, 54, 9 and 41 inspected. | HTML/PDF freshness and sampled visual quality pass; PDF remains untagged. |
| Accessibility | #421 corrected the shared HTML heading filter and added the render-QA regression check. Audit r18 adds the scoped interactive verification below. | The PDF remains an untagged print companion under the publication accessibility policy. |

The earlier scoped standards review checked [RDF 1.1](https://www.w3.org/TR/rdf11-concepts/), [SPARQL 1.1](https://www.w3.org/TR/sparql11-query/), [PROV-O](https://www.w3.org/TR/prov-o/), [Neo4j 5 MATCH](https://neo4j.com/docs/cypher-manual/5/clauses/match/) and the declared companion APIs at `1ee9f80` on 11 November. The subsequent bridge review checked [RDF Schema domain](https://www.w3.org/TR/rdf-schema/#ch_domain), [range](https://www.w3.org/TR/rdf-schema/#ch_range) and [SHACL cardinality](https://www.w3.org/TR/shacl/#MinCountConstraintComponent) on 12 November. These are retained source checks, not renewed checks or executed reasoner and validator results.

The r17 companion run used `just examples`, with the Python/DuckDB and R manifests both passing in pinned containers. Its Python assertions cover bounded construction, persistence and queries; R checks a precomputed fixture's path and weak components. The hand-worked release and disclosure case, ledger-to-projection transformation and service migration were not executed by those passes. The shared HTML heading filter and render-QA semantic check were corrected after a browser accessibility review; the regenerated HTML now exposes one level-1 document title, 13 level-2 sections and 45 level-3 subsections, while preserving the 59 heading tags, IDs, numbering and 58 contents targets. Sampled keyboard, no-JavaScript, landmark, image and fragment checks pass. The representative opening, figure, table and prose-page visual checks pass, and the PDF reports `Tagged: no`; the PDF remains a documented print-oriented limitation under the current publication accessibility policy.

The earlier audit contains further commands, hashes, samples and standards
links in Git history. They remain associated with their original revisions.
The source, case contract, figure and examples were unchanged by the
accessibility follow-up; the shared HTML filter, render-QA checks and
regenerated publication outputs changed as recorded above.

## Accessibility reconciliation, 20 November 2026

The [publication accessibility policy](../maintenance/docs/publication-accessibility.md)
requires interactive verification for the #421 heading and ARIA rendering
change. The published HTML matches `debfbc3` byte for byte, with SHA-256
`a95275f8eee047356e9003e386c1cd972de064c444404141d0da6cd1621c56b6`.
The source, brief, examples and published outputs are unchanged in r18.
The content review and execution evidence above retain their 12 November scope.

- Chromium 149.0.7827.55 exposed a named main landmark, a named contents
  navigation landmark, one level-1 heading, 13 level-2 headings, 45 level-3
  headings and the named evidence image. Keyboard activation of the skip
  link focused main. Space and Enter opened and closed the Introduction
  toggle. Enter on the nested contents link reached
  `#what-an-edge-lets-you-ask` with and without JavaScript.
- Firefox ESR 153.7.0 with Orca 48.1 and AT-SPI 2.56.2 used an isolated
  virtual display, D-Bus session and audio sink. Orca announced the skip
  link, banner, complementary content, named contents navigation and named
  main landmark. From the opening view, the level-1 shortcut announced the
  title, followed by Introduction at level 2 and Graph Foundations and
  Terminology at level 3 using heading navigation.
- Orca announced the contents toggle for A Complete Northbridge Question
  as collapsed and then expanded. Enter on the corresponding link moved to
  the level-2 destination at `#a-complete-northbridge-question`.
  Heading navigation reached its level-3 subsections. Image navigation
  announced the evidence graph's two conflicting assertions and the
  policy's withheld conclusion. Speech was sampled from Orca's utterance
  log with eSpeak NG through a virtual audio sink.
- After following the contents fragment and scrolling deep into the
  document, Orca's level-1 shortcut omitted the off-screen title, which
  also labels the main landmark. The same key sequence against the
  pre-fix HTML at `debfbc3^` reproduced that omission and exposed the
  incorrectly shifted destination and subsection at levels 3 and 4.
  The corrected page announced those headings at levels 2 and 3. The
  off-screen Orca behaviour predates #421 and is a limitation of this
  tested Firefox and Orca combination.
- `just render-qa primer_knowledge_graph` passed against the committed
  outputs. Visual sampling covered the contents opening (page 1), evidence
  figure (page 9), prose and access comparison (page 41), and the literature
  evidence table (page 54). The PDF contains no fenced code sample and
  `pdfinfo` reports `Tagged: no`.

## Release readiness checklist

The following checklist records the historical decision for `5924434`; see the #922 reconciliation above for the current decision.

- Content gate: **pass** for the agreed teaching scope.
- Structural gate: **pass** for the source and committed HTML outline examined above.
- Release readiness: **ready** for the bounded publication scope. The
  representative screen-reader and browser checks cover the #421
  rendering change. The pre-existing off-screen title limitation is
  recorded above. The PDF remains an untagged print companion, and the
  sampled checks establish the reported behaviour only.
- The structural evidence checker tests IDs, revisions and required fields; it
  cannot establish pedagogy, rendered quality or accessibility.

## Historical execution and visual evidence

On 27 November, `just primer-audit primer_knowledge_graph` passed in a standalone clone at `d3f7664` with this audit draft, using `localhost/primers-pandoc:latest` (image ID `61d7d31cd74fba20b6ac708c108fa8879f3a7106b9f0226f30debe2be130771a`, Pandoc 3.11). Its Python/DuckDB `knowledge-graph-python` and R `knowledge-graph-r` examples passed in their configured runtimes; these checks do not execute the full hand-worked release, access control or ledger-to-projection derivation. The workflow built and checked HTML/PDF, checked freshness and scoped Markdown and offline links. The build outputs changed in the disposable clone; the committed publication was not replaced by that independent build.

The committed PDF and the clone build were rasterised and visually sampled at pages 1 (contents), 9 (evidence figure), 41 (disclosure prose and table) and 54 (literature table); the sample is legible and no clipping was observed. Page 41 is a prose/table fallback, not code: this primer has no fenced code listing. Inspection is sampled rather than exhaustive. The PDF is untagged; accessibility interactions were not rerun in r19 and the earlier #421 checks retain their original scope. `just check-structure` passed with 46 repository-wide advisory findings; no finding concerned this primer. Standards and product documentation were not rechecked in this reconciliation; the dated historical checks above remain the evidence for them.

## Mechanical checks

Audit r18 passed the structural evidence and Git-backed locator checks,
scoped Markdown and offline HTML link lint, publication freshness and
`git diff --check`. The following r17 evidence retains its original
commands and scope.

- `python3 -I scripts/check/primer_evidence.py primer_knowledge_graph/primer_knowledge_graph.brief.md primer_knowledge_graph/primer_knowledge_graph.audit.md`: passed.
- `python3 -I scripts/check/primer_audit.py --repo-root . --project primer_knowledge_graph`: passed; verifies source revision and explicit concept locators, not their teaching quality.
- Explicit anchor comparison of `9ceb2d2` and `5924434`: all 32 earlier explicit anchors remain; 36 are present now.
- `git diff --check`: passed.

`just all`, `just examples`, and `just render-qa primer_knowledge_graph`
passed. The mechanical checks do not validate every free-text line reference
or the semantics of a cited passage; locators are revision-specific.

- `env PANDOC=/tmp/421-pandoc python3 -I -m unittest discover -s tests -p
  'test_render_qa.py'`: 14 tests passed, including the shared heading-filter
  integration check and skipped-level semantic-audit regression.
