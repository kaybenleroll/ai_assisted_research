# Primer audit: Building Knowledge Graphs: From Sources to Verifiable Queries

- Issue and milestone: #1091 named knowledge graph evidence, originally #398 knowledge graph primer
- Audit revision: kg-398-depth-audit-r25
- Audit schema: 2
- Source revision: d987a2980749f1c24735dcacf7e4b08f7c41939c
- Reviewed revision: d987a2980749f1c24735dcacf7e4b08f7c41939c
- Tracked path: `primer_knowledge_graph/primer_knowledge_graph.audit.md`
- Starting branch: `fix/1091-graph-evidence`
- Reviewer(s): life_review_1084
- Formal review assignment: {"brief": "primer_knowledge_graph.brief.md", "brief_sha256": "37ad58c151558a0ae0d05162f76025427f64e75cf25658c92a34f57af8781f2c", "declaration": {"authors": {"migration": ["*"]}, "observed": {"effort": "unknown", "model": "unknown"}, "purpose": "formal", "requested": {"effort": "high", "model": "gpt-6.3-astra"}, "reviewer": "life_review_1084", "scope": ["*"]}, "source": "primer_knowledge_graph.md", "source_revision": "d987a2980749f1c24735dcacf7e4b08f7c41939c"}
- Date: 2027-01-01
- Brief reviewed: `primer_knowledge_graph/primer_knowledge_graph.brief.md`, kg-398-brief-r17 at `e1e3a6ce6d88dd4bd338bc2682a461521c24ed9f`
- Review boundary: whole source, scripts and rendered contents, independent case and companion challenges, sampled citations and visual inspection
- Teaching-case contract: `primer_knowledge_graph/primer_knowledge_graph.case.md`, historical case checked against the current question and execution boundaries
- Core-concept depth matrix: `primer_knowledge_graph/primer_knowledge_graph.brief.md` r17, all fourteen rows
- Readiness decision: not-ready

## Whole-document review

The complete reader route works with tables and identifiers. The first
Northbridge answer offers a way to challenge the rest of the text. Can
a reader recover both sides of the dispute, say why the answer changes,
and find the first mistake when a result looks plausible? I followed the
source excerpts through the ledger before relying on the software. A
programmer can then check what survives a database reopen or a change of
row order. A reader without that background can test the same answer
against the dates and passages on the page.

I inventoried the actions in the live issue, brief, case and reader outline
before testing the first candidate. The inventory covered incomplete
populations, ambiguous names, independent assertions, refusal, adjacent
dates, optional evidence, direct and joined questions, repair, audience
leakage and rescoring. It included both transfer cases, graph projection
and the representation choices. Revision 17 retains those actions. I
tested the new display and register selection explicitly. All line
references below are to `primer_knowledge_graph/primer_knowledge_graph.md`
at the reviewed revision unless labelled otherwise.

## Revision-triggered second audit

The full earlier audit r24 is preserved in Git at
`ff683cf11657105be143a13173d7d3dd3dd419b8`. The #781 excerpt and replay
checks, #920 reader review and #922 accessibility reconciliation concern
the earlier work around source `debadbcb3246e77a1212fe3dfc6bb9bda43baa7a`.
The #924 browser and Orca sample on 7 December 2026 covered the skip link,
heading navigation, the Introduction toggle and the evidence image on
that HTML. The #1058 date comparison on 20 December covered the output
date change. Those results and release decisions stay attached to their
original artefacts. I made fresh judgements for all current matrix rows.

The first review on 1 January covered source and scripts at
`d18e61739dea7e826ebd697a9d727459502d8c48`, brief r16 at
`50e136a8f202be932c592366ee862c5f5a52efdb`, including the named source,
claim and query fields, the R projection and both outputs. Structure
passed. Three defects blocked content. I also questioned the family
split and the register assumed by the path helper.

I verified the new whole-primer assignment before reviewing the repair.
A line comparison of the two sources found precisely four replacements
and 889 identical lines. I read the replacements with their dependencies
and compared the complete Python change, new brief and refreshed outputs.
The fixture files, manifest, construction module and R script are
unchanged. This preserves the first reading and applicable execution
evidence. The revised decisions follow.

| Passage and dependency | Challenge and result | Disposition |
|---|---|---|
| 377, 389–398, 828, kg-queries and kg-correction | Remove only the minutes citation after both rows reached policy. Disagreement survives. A supported display now directs the reader to check the policy trace separately from presentation. An absent admitted row requires a selection check. | Resolved. The three failures need different repairs. |
| 526, kg-evaluation | Move one related version from development into evaluation. Family overlap would leak information. The revised split keeps the whole family together. | Clarified. The five questions remain an illustrative test. |
| 566, 627, 641, 830, transfer of kg-claims and kg-evaluation | C@1 and C@2 supply two texts of one publication. Grouping by work prevents a second publication count. Distinct studies can still share participants. | Resolved. Counting the unit and selecting the version are separate decisions. |
| 883 and Python 546–550, kg-duckdb, kg-temporal and kg-queries | Read the actual paired lines on 15 March, 16 March and 15 April. The missing middle comparison now shows an applicable positive with an indeterminate negative. In April the positive is already outside. | Resolved. The two temporal abstentions have different supporting rows. |
| 428, 827, 883 and Python 224–238, 458–462, kg-correction | Select `s-register-r2` explicitly. An outside first hop on 1 March defeats the uncertain second hop. Asking for an absent register now raises a descriptive error. | Clarified. R1 remains the default on the original graph. |

## Outline and hierarchy review

- Source read coverage: 1-142, 143-274, 275-418, 419-557, 558-625, 626-686, 687-754, 755-830, 831-893
- Rendered contents: **checked** at `d987a2980749f1c24735dcacf7e4b08f7c41939c`. I compared the complete numbered HTML contents with the source order. Each of the 58 links resolves to a unique destination. The advisory ATX comparison found no differences at the inferred raw level offset of −1. I examined the parent and sibling relationships independently.

| Actual section and hierarchy at reviewed revision | Purpose and parent/child relationship | Adjacent sibling boundary and rationale | Finding and disposition |
|---|---|---|---|
| Introduction 3–43, four children | Vocabulary leads to the choice of graph and reading route. | 35–43 equips a table reader for the first dispute at 45–49. | Retain. A separate notation chapter would postpone the first question. |
| A Complete Northbridge Question 45–115, four children | Source, answer, repair and release give one pass through the problem. | The acceptance record at 113–115 gives a reason to formulate exact questions at 117–123. | Retain the preview. Mixing in every design choice would hide the initial outcome. |
| Design 117–155, two children | Select the population before writing answer contracts. | 151–155 explains when to withhold an answer. At 157–163 a reader starts identifying the records needed. | Retain. The question constrains the ledger. |
| Evidence Ledger 157–257, four children | Link occurrences, qualify claims, inspect extraction and trace provenance. | 251–257 locates evidence. At 259–269 the decision changes to when it applies. | Retain provenance here so the evidence trail is complete before classification. |
| Interpretation and Questions 259–357, seven children | Two time distinctions and disagreement support four kinds of lookup. | The established answers at 346–356 provide the diagnostic baseline at 358–369. | Retain the landmarks. Detaching temporal policy from the queries would interrupt its first use. |
| Diagnosis 358–431, two children | Discriminating tests precede controlled changes. | Rebuilt evidence at 424–430 still needs the audience decision at 432–438. | Retain. A correct internal result may expose restricted evidence. |
| Governance 432–555, four children | Views, releases, scoring and regression build the approval record. | 550–554 closes the synthetic release. At 558–566 the unit changes to literature evidence. | Retain. Evaluating before choosing the permitted view would score the wrong output. |
| Literature 558–646, four children | Source model and query lead to revision and interpretation. | 637–645 asks how to count studies. The inventory at 647–655 needs build-specific identities. | Retain a separate worked case so readers can see why publication keys fail for installed instances. |
| Installed Dependencies 647–754, five children | Inventory, traversal, replay and missing evidence lead to comparison. | 739–753 compares the two case designs. At 755–761 the reader deliberately drops evidence fields. | Retain synthesis here. Placing it earlier would precede the second case. |
| Positive Projection 755–807, three children | Selection feeds graph calculations and a return to the disputed claim. | The lost information at 802–806 motivates the practice decisions at 808–821. | Retain a taught branch. Filing it under storage would separate the computation from its interpretation. |
| Practice 808–833, two children | Eight questions precede their worked feedback. | 825–832 lets the reader correct decisions before choosing representations at 834–840. | Retain separate questions and answers for self-testing. |
| Storage and Implementation 834–886, four children | Validation, RDF, property graphs and implementation notes compare what survives exchange. | 881–885 bounds the local run before 887–893 offers external specifications. | Retain after practice. Implementation details would interrupt the standalone calculation. |
| Further Reading 887–893, no children | Short annotations direct readers to standards, linkage and disclosure material. | The checks at 885 lead to targeted follow-up at 889–893. This is the final destination. | Retain one lookup list. Separate headings would add navigation without another operation. |

## Reader-scale section depth

These dispositions apply at the reviewed revision. The first nine sections
teach the primary `route-python-duckdb`, including the two transfers.
Section 10 teaches `route-r-projection`. Practice joins both routes. The
storage comparison is `route-graph-storage` with companion notes for the
taught routes.

| Section and concept | Reasoning and application | Limit and disposition |
|---|---|---|
| Introduction, kg-boundary | 7–33 explains how a drawing, representation and reviewable evidence differ. A single lookup may need only a table. | 35–43 sets the prerequisites. Retain the short orientation because it makes programming optional. |
| Northbridge, kg-claims and kg-correction | 53–95 lets a reader anticipate the dispute from two passages. 99–115 shows how a missing denial changes both the answer and release test. | 47–49 limits the case. Retain the preview because it supplies a result to challenge. |
| Design, kg-boundary | At 123–149 specify who can answer which question. An unsupported expense request at 137 needs the transaction, applicable terms and decision rule. | 153–155 denies a completeness assumption. Retain the counterexample. |
| Ledger, kg-mentions, kg-claims, kg-extraction and kg-duckdb | 163–215 separates multiple occurrences from identities and assertions. At 219–257 reconstruct the evidence for the denial, then follow it back. | 229–235 separates a refusal from bad transcription and curated rows. Retain both checks because repair depends on the distinction. |
| Interpretation, kg-temporal and kg-queries | 265–291 fixes temporal rules before 297–352 asks for versions, owners, assertions, comparison and a path. Test v2 across both sources on 1 April. The uncertain duration of `c4` blocks relying on `c6` alone under that policy. | 267–279 and 352 constrain duration and propagation. Retain the sequence from rules to exclusion decisions. |
| Diagnosis, kg-correction | At 371–404 isolate the first lost record or wrong decision. At 408–428 restore evidence and separately revise a source. | 430 preserves the earlier release. Retain because repairing construction and correcting a source yield different answers. |
| Governance, kg-privacy and kg-evaluation | 438–490 chooses the audience and release. 494–552 scores permitted answers and checks classifications even where a result survives. | 466, 530 and 554 limit the inference. Retain the paired test because redaction alone leaks counts. |
| Literature, transfer of kg-claims and kg-correction | 564–610 selects versions before results. In S1 two studies share X. At 612–645 only SA qualifies at seven days after correction. Keeping the old C result exposes a join on study alone. | 641–645 separates publications, studies and participants. Retain for the change of measurement window. |
| Dependencies, transfer of kg-queries and kg-correction | 651–697 fixes build and runtime at each hop. 699–753 contrasts a recorded fixed release with absent inventory and compares the case keys. | 697 and 727–735 limit what inventory can show. Retain because a declared range cannot replace the selected instance. |
| Projection, kg-r-projection | 761–798 derives edges, a directed path and components. The two degree sums each equal five. At 802–806 recover the policy question by returning to the ledger. | 773 and 804 explain lost qualifiers and isolates. Retain because a plausible unchanged path can hide a correction. |
| Practice, kg-queries, kg-correction, kg-privacy, kg-evaluation and kg-r-projection | 812–821 changes dates, failure stage, disclosure, joins and retrieval inputs. 825–832 identifies the decisive row or intermediate check for each. | 810 fixes the case unless changed. Retain as transfer of reasoning within stated fixtures. |
| Storage, kg-rdf, kg-property, kg-storage and kg-duckdb | 840–877 compares validation, inference, assertion resources and relationship properties. 881–885 provides a practical test of persisted evidence. | 873–883 bounds the small example. Retain as a reference because readers can reject a lossy exchange without installing a server. |
| Further Reading, kg-rdf and kg-privacy | 889–893 directs a reader to n-ary modelling, production history, matching and residual disclosure risk. | Retain as a lookup endpoint. No exercise or independent implementation is promised here. |

**Transfer and feedback.** I tried joining each occurrence of a released
Parser by package version. This permits build 41 to reach the Codec
instance from build 42. The reverse mistake fabricates a development
match. Lines 686–695 and 831 identify the necessary build and runtime
bindings. With evidence of version 1.9.0 the range excludes the item.
Without inventory there is no version to test. The analogue at 819 and
830 is to drop the measurement window after selecting C@2. This reinstates
SC alongside SA, both from X, with different endpoints. It does not
restore the historical seven-day result. These exercises expose different
mistakes even when the displayed counts agree.

The other questions similarly demand decisions. Reversing the owner
roles loses the person (814, 825). An end on 15 March excludes that
day, leaving a denial, then uncertainty (815, 826). In the corrected
path a failed first premise determines the result (816, 827). Feedback
at 828–829 separates retrieval from missing citations and asks for a
count comparison even after masking names. At 821 and 832 the spurious
v2 row raises the denominator to three. Precision falls to 2/3 despite
recall of 2/2. Neither that score nor a positive path supplies the two
citations and policy judgement.

## Route transition evidence

These rows describe the standalone printed walkthrough. I checked the
reasoning by hand. Separate execution evidence below identifies which
companion operations ran on actual fixtures.

| route_id | concept_id(s) | transition (from to) | linked input and reader operation | intermediate reasoning or decision | result | interpretation | material limitation | execution status | gap and reader consequence |
|---|---|---|---|---|---|---|---|---|---|
| route-python-duckdb | kg-boundary | excerpts to Q4 | 123–137 choose R1 and M1 on 15 March | 148–151 require a comparison and a policy decision for v1 and Atlas | 148 two sources and one proposition | 151 one source may decide applicability without agreement | 153–155 coverage incomplete | illustrative | No gap. The source set determines the occurrences to link. |
| route-python-duckdb | kg-mentions | occurrences to IDs | 57–59, 180–193 inspect topic and issuer | 193–195 check discriminators before accepting candidates | 180–193 shared project and policy IDs, Morgan linked, Alex unresolved | 195–197 preserve the occurrence for review | 59, 195 absent context or a missed candidate can defeat matching | illustrative | No gap. The accepted endpoints suffice without an attendance edge. |
| route-python-duckdb | kg-claims, kg-extraction | linked spans to assertions | 207–227 read relation, sign and date at the accepted endpoints | 215–233 reject unsupported discussion and distinguish malformed data | 235–245 admit `c1`, `c4` and `c5` alongside four curated rows | 247 compare on stable IDs | 229–235 narrow wording and mixed construction | illustrative | No gap. The ledger preserves competing evidence. |
| route-python-duckdb | kg-duckdb | assertions to inspectable rows | 239–257 follow `c5` to M1 sentence 2 | 253–257, 322 require the source but allow a missing mention | 322 keep `c7` and the minutes assertions | 251–257 provenance enables later replay | 881–883 persistence checks only part of the contract | illustrative | No gap. The classifications can be checked against the text. |
| route-python-duckdb | kg-temporal | records to dated signs | 265–271 test each interval and horizon | 283–291 compare signs only at the same grain | 328–340 both applicable on 15 March, denial indeterminate next day | 340 the reason for abstaining changes | 267–279 no presumed continuation or recorded-time inference | illustrative | No gap. The classifier preserves both polarity and uncertainty. |
| route-python-duckdb | kg-queries, kg-temporal | dated rows to direct answers | 297–324 bind version, owner, minutes and identity-review roles | 303–316 separate register dates from the ownership snapshot | 310–324 dated v1 or v2, Morgan at snapshot, both minutes rows and unresolved Alex | 314–324 use an answer shape appropriate to each question | 314–316 no later owner guarantee | illustrative | No gap. Q4 now needs its own cross-source selection. |
| route-python-duckdb | kg-queries, kg-temporal | same proposition to Q4 | 328 fix v1, Atlas and applies_to | 289, 328–338 exclude v2 and owner and inspect both signs | 342 disagreement and abstention with both locators | 340–342 distinguish comparison from applicability | 342 conclusion depends on the case policy | illustrative | No gap. The signed pair is the failure baseline. |
| route-python-duckdb | kg-queries, kg-temporal | register row to related path | 346 join `c1` to `c3` on Atlas | 348–350 require both hops on the day | 350 supported on 1 January, indeterminate on 1 March, outside on 1 April | 352 shared organisation confers no rule on Orion | 348–352 no transitive applicability | illustrative | No gap. Track the path as a second dependency at 356. |
| route-python-duckdb | kg-correction | wrong answer to restored baseline | 373–391 trace the first missing denial | 408–412 restore only `c5` under fixed R1 | 410–412 A supported, B conflict and abstention | 369 restored disagreement means construction recovered | 377, 389 citation-only loss needs a presentation fix | illustrative | No gap. B controls the later source change. |
| route-python-duckdb | kg-correction, kg-temporal | B to revised evidence | 414–422 change the register end and rebuild all register assertions | 424–428 reclassify the day and both hops | 424–428 C refuted, revised `c2` and `c6` citations, 1 March path outside | 424 a lone denial cannot establish agreement | 430 retain the previous source and record the reason | illustrative | No gap. Releases can be compared on evidence as well as result. |
| route-python-duckdb | kg-privacy | internal evidence to audience views | 438–451 hold approved excerpts fixed and toggle restricted links | 453–460 select the view before counting | 457–462 ordinary Q4, sentence, Q5 and zero count unchanged | 462 authorised review distinguishes the two states | 464–466 repeated aggregates can still disclose facts | illustrative | No gap. Score only the permitted output. |
| route-python-duckdb | kg-evaluation, kg-privacy | permitted outputs to scores | 494–504 define assertion and answer units before scoring | 506–512 compare A with both gold items and C against R2 | 506–524 A precision 1/1 and recall 1/2, coverage 2/5, policy agreement 5/5 | 508, 524 a relevant return can omit decisive evidence | 526–530 split families, deduplicate and leave empty denominators undefined | illustrative | No gap. The definitions determine the regression test. |
| route-python-duckdb | kg-correction, kg-evaluation, kg-privacy | scored record to approval checks | 474–490, 534–540 identify affected products | 540–548 compare boundary dates, revised spans and paths | 545–552 same 16 March abstention, changed row states, unchanged undated edge | 550 require intermediate evidence alongside values | 490, 554 approval and production controls require separate owners | illustrative | No teaching gap. Real publication is outside the case. |
| route-r-projection | kg-r-projection | ledger to edge set | 761–771 retain eight vertices and positive triples | 773–775 collapse `c4` and `c6` by ordered triple | 773 five edges and two isolates | 775 edge count measures distinct connections | 761, 773 time and negative evidence lost | illustrative | No gap. The R input is already projected. |
| route-r-projection | kg-r-projection | edge set to topology | 779–783 expand outgoing edges and test weak and strong reachability | 779–798 sum costs and count degrees | 779–798 two hops, three weak and eight strong components, Atlas degree three | 781, 798 path cost and degree describe the chosen view | 781 weighted costs can change path choice | illustrative | No gap. The result requires a separate evidential interpretation. |
| route-r-projection | kg-r-projection | topology to dated question | 802–804 compare v1 edges before and after revision | 804 filter scoped evidence before building a dated view | 802–804 unchanged undated edge, corrected 15 March register edge absent | 804 return to the ledger to distinguish causes | 806, 883 no automatic R rebuild | illustrative | No gap. Readers can identify the extra input needed. |

## Adversarial depth gate

I checked the meaning of all four passages per row against the r17
promise separately from the line and revision checks. The action
locators point to the operative example, including the hand lookup
at 322 and the alternative selection at 761. The revised 883 supplies
the limits on both correction replay and reuse of the R fixture. The
property-graph example at 873 includes its own loss counterexample.
No action required a scope reduction.

| route_id | route tier | concept_id | explanation locator | example/action locator | interpretation locator | limitation locator | evidence revision | reviewer | status | finding | scope decision |
|---|---|---|---|---|---|---|---|---|---|---|---|
| route-python-duckdb | primary | kg-boundary | `primer_knowledge_graph/primer_knowledge_graph.md:123` | `primer_knowledge_graph/primer_knowledge_graph.md:148` | `primer_knowledge_graph/primer_knowledge_graph.md:151` | `primer_knowledge_graph/primer_knowledge_graph.md:153` | d987a2980749f1c24735dcacf7e4b08f7c41939c | life_review_1084 | verified | Ask whether a third project lacks a policy. The contract requires an active-project list and coverage evidence before treating absence as denial. | Retain the limited source population. |
| route-python-duckdb | primary | kg-mentions | `primer_knowledge_graph/primer_knowledge_graph.md:163` | `primer_knowledge_graph/primer_knowledge_graph.md:193` | `primer_knowledge_graph/primer_knowledge_graph.md:195` | `primer_knowledge_graph/primer_knowledge_graph.md:197` | d987a2980749f1c24735dcacf7e4b08f7c41939c | life_review_1084 | verified | Reverse the two Alex candidates. No distinguishing ID appears, so keep the mention unresolved. NB-104 supports Morgan only within its issuer. | Retain the local identity rule. |
| route-python-duckdb | primary | kg-claims | `primer_knowledge_graph/primer_knowledge_graph.md:201` | `primer_knowledge_graph/primer_knowledge_graph.md:239` | `primer_knowledge_graph/primer_knowledge_graph.md:247` | `primer_knowledge_graph/primer_knowledge_graph.md:215` | d987a2980749f1c24735dcacf7e4b08f7c41939c | life_review_1084 | verified | Add a second witness to the same proposition. Give it its own source assertion. Matching endpoint types alone could also turn a review into ownership. | Retain qualified evidence, including curated rows. |
| route-python-duckdb | primary | kg-temporal | `primer_knowledge_graph/primer_knowledge_graph.md:265` | `primer_knowledge_graph/primer_knowledge_graph.md:271` | `primer_knowledge_graph/primer_knowledge_graph.md:340` | `primer_knowledge_graph/primer_knowledge_graph.md:267` | d987a2980749f1c24735dcacf7e4b08f7c41939c | life_review_1084 | verified | Change an exclusive end to 15 March. The positive is outside that day and the next. The denial moves from applicable to indeterminate. | Retain the case convention. Inclusive wording would change the end. |
| route-python-duckdb | primary | kg-extraction | `primer_knowledge_graph/primer_knowledge_graph.md:219` | `primer_knowledge_graph/primer_knowledge_graph.md:225` | `primer_knowledge_graph/primer_knowledge_graph.md:233` | `primer_knowledge_graph/primer_knowledge_graph.md:229` | d987a2980749f1c24735dcacf7e4b08f7c41939c | life_review_1084 | verified | Remove the minutes topic or put the negation inside a discussion. Neither supplies the complete denial. A reversed date instead warrants a transcription check. | Retain narrow extraction patterns. |
| route-python-duckdb | primary | kg-duckdb | `primer_knowledge_graph/primer_knowledge_graph.md:251` | `primer_knowledge_graph/primer_knowledge_graph.md:322` | `primer_knowledge_graph/primer_knowledge_graph.md:881` | `primer_knowledge_graph/primer_knowledge_graph.md:883` | d987a2980749f1c24735dcacf7e4b08f7c41939c | life_review_1084 | verified | An inner join on mentions would hide the Orion assertion. Keeping the source mandatory and mention optional preserves it when reopened. | Retain optional persistence with temporary files. |
| route-python-duckdb | primary | kg-queries | `primer_knowledge_graph/primer_knowledge_graph.md:297` | `primer_knowledge_graph/primer_knowledge_graph.md:328` | `primer_knowledge_graph/primer_knowledge_graph.md:342` | `primer_knowledge_graph/primer_knowledge_graph.md:352` | d987a2980749f1c24735dcacf7e4b08f7c41939c | life_review_1084 | verified | Introduce another project under Northbridge. Only a shared Atlas ID joins the two required hops. Q4 must still return both signs for Atlas. | Retain typed, scoped paths and direct questions. |
| route-python-duckdb | primary | kg-correction | `primer_knowledge_graph/primer_knowledge_graph.md:360` | `primer_knowledge_graph/primer_knowledge_graph.md:408` | `primer_knowledge_graph/primer_knowledge_graph.md:424` | `primer_knowledge_graph/primer_knowledge_graph.md:430` | d987a2980749f1c24735dcacf7e4b08f7c41939c | life_review_1084 | verified | Drop a citation, then remove the same row before selection. Only the latter changes the input to policy. Replay R2 separately to expose new spans even for unchanged values. | Retain the three-pass experiment with history. |
| route-python-duckdb | primary | kg-evaluation | `primer_knowledge_graph/primer_knowledge_graph.md:494` | `primer_knowledge_graph/primer_knowledge_graph.md:504` | `primer_knowledge_graph/primer_knowledge_graph.md:508` | `primer_knowledge_graph/primer_knowledge_graph.md:530` | d987a2980749f1c24735dcacf7e4b08f7c41939c | life_review_1084 | verified | Duplicate a correct return and add c4. Deduplicate before scoring to obtain 2/3 precision and full recall. A zero denominator remains undefined. | Retain synthetic gold items and family separation. |
| route-python-duckdb | primary | kg-privacy | `primer_knowledge_graph/primer_knowledge_graph.md:438` | `primer_knowledge_graph/primer_knowledge_graph.md:451` | `primer_knowledge_graph/primer_knowledge_graph.md:462` | `primer_knowledge_graph/primer_knowledge_graph.md:466` | d987a2980749f1c24735dcacf7e4b08f7c41939c | life_review_1084 | verified | Mask labels but permit counting. Two paths versus zero would disclose a decision. Filtering first preserves both zero counts and the approved sentence. | Retain the paired test within its stated threat model. |
| route-r-projection | alternative | kg-r-projection | `primer_knowledge_graph/primer_knowledge_graph.md:757` | `primer_knowledge_graph/primer_knowledge_graph.md:761` | `primer_knowledge_graph/primer_knowledge_graph.md:798` | `primer_knowledge_graph/primer_knowledge_graph.md:804` | d987a2980749f1c24735dcacf7e4b08f7c41939c | life_review_1084 | verified | Reorder vertices and raise the first weight to four. Cost rises to five with the same partition. A missing edge in a dated view could still reflect conflict. | Retain the lossy alternative and require new scoped inputs for dates. |
| route-graph-storage | reference-only | kg-rdf | `primer_knowledge_graph/primer_knowledge_graph.md:852` | `primer_knowledge_graph/primer_knowledge_graph.md:858` | `primer_knowledge_graph/primer_knowledge_graph.md:861` | `primer_knowledge_graph/primer_knowledge_graph.md:863` | d987a2980749f1c24735dcacf7e4b08f7c41939c | life_review_1084 | verified | Repeating a bare triple loses multiplicity. Identify both assertion resources and check for a missing source separately from an optional horizon. | Retain illustrative mapping and constraints. |
| route-graph-storage | reference-only | kg-property | `primer_knowledge_graph/primer_knowledge_graph.md:869` | `primer_knowledge_graph/primer_knowledge_graph.md:871` | `primer_knowledge_graph/primer_knowledge_graph.md:873` | `primer_knowledge_graph/primer_knowledge_graph.md:873` | d987a2980749f1c24735dcacf7e4b08f7c41939c | life_review_1084 | verified | A neighbour-only result hides both signs. Two qualified relationships allow the dated comparison but leave authorisation to the service. | Retain comparison without a database service. |
| route-graph-storage | reference-only | kg-storage | `primer_knowledge_graph/primer_knowledge_graph.md:875` | `primer_knowledge_graph/primer_knowledge_graph.md:877` | `primer_knowledge_graph/primer_knowledge_graph.md:885` | `primer_knowledge_graph/primer_knowledge_graph.md:883` | d987a2980749f1c24735dcacf7e4b08f7c41939c | life_review_1084 | verified | An import preserving counts but dropping horizons fails the two-day test. Replay both releases and the restricted view before considering workload costs. | Retain prospective exchange, with no speed ranking. |

## Code readability

I reconstructed the two manifest registrations and the imported Python
module at the source revision. There are no published code blocks or
paired language listings. The runtime probe is environment support.
I checked the three complete implementations against their inputs,
layout, outputs, failure checks and the companion notes. The Python
and R scripts serve different questions.

- M2 python | - | examples/python/construction.py | verified | life_review_1084 | The separate `extract`, `named_sources` and `resolve` functions expose which text produced each candidate and which identifier permits acceptance. `verify_construction` follows the decisions. `build_claims` rejects duplicate IDs before comparison with the fixture. The reader can change the register end and inspect the new span of `c1` while its start and the M1 denial stay fixed. All 120 source orders preserved acceptance, refusal and abstention. Pattern coverage ends at the declared forms.
- M2 python | - | examples/python/knowledge_graph.py | verified | life_review_1084 | `claim_by_id` keeps the fault tests attached to the intended row. `query` rejects duplicate field names. The SQL and Python boundaries in `evidence_on` and `answer_rows` let the reader follow date, sign and policy through read-only reopening. The loop prints both records immediately before each answer. With the end moved to 16 March the positive changes to outside that day while temporal abstention persists. `path_status` explains hop priority and `register_id` selects R2. `replay` keeps the three control stores separate. The changed-input branch explicitly skips original-fixture assertions, so I checked the altered output directly.
- M2 r | - | examples/r/knowledge_graph.R | verified | life_review_1084 | The input comment bounds the projection. Separate vertex and relation selections preserve isolates. The comment beside `component_membership` explains why node order matters to `activate(nodes)`. Named endpoints and weights make `path_cost` inspectable before the checks beneath `node_summary`. Permuting both tables and setting the first weight to two then four produced costs three then five with the same degrees and weak partition by ID. Numerical component labels need not survive a reorder.

## Execution and render evidence

### Independent challenges and retained runs

The original author failure trace concerns scripts before the named
record repairs. The author's `d18e617` checkpoint includes that comparison
and the corrected runs. A success on a fixed fixture could miss a
positional error, so I tested other orders and independently predicted
the changed outcomes. The commands and full outputs are in the local
review logs. The following records specify what each run established.

| Revision, method and scope | Input and observed result | Execution status |
|---|---|---|
| `d18e617`, author `R_GRAPH_RUNTIME_IMAGE=localhost/primers-r-graph-1101:4.5.3 just examples knowledge_graph` | Both `knowledge-graph-python` and `knowledge-graph-r` passed. R's original path cost was two. Its script and input match the current revision. | executed |
| `d18e617`, independent `challenge.py` in `localhost/knowledge-graph-python:1.4.3`, route-python-duckdb construction and lookup | Every source permutation preserved Morgan, unresolved Alex, rejection of NB-999 and refusal. Duplicate source, claim and SQL field names failed. Fixture rotation with source order 3, 0, 4, 2, 1 preserved the three published spans. | executed |
| Same independent run, persistence and correction | Five fresh databases for A, B, C, the 15 March end and original control. Read-only queries over eight dates checked polarity, dates and answers with reversed result order. On 15 March the results were supported, conflict, refuted, refuted and conflict. R2 carried all three register spans. Its earlier path helper failed with a missing key, superseded below. | executed |
| `d18e617`, independent `challenge.R` in `localhost/primers-r-graph-1101:4.5.3`, route-r-projection | R 4.5.3, igraph 2.3.0, tidygraph 1.3.1 and dplyr 1.2.1. Changed edge and vertex order and weights. Confirmed costs three and five, named degrees, weak partition 6+1+1, eight strong singletons and no reverse route. The R input remains precomputed. | executed |
| `d987a29`, author `just examples knowledge_graph knowledge-graph-python` and display probe | Registration passed. Original, reversed sources, reversed claims and combined changes preserved the dated pairs. The exclusive-end change gave refutation on 15 March. | executed |
| `d987a29`, independent `delta.py` in the Python image above, route-python-duckdb named evidence and control replay | Python 3.12.15 and DuckDB 1.4.3. Rotate each fixture table once, reverse the directory and use source order 3, 0, 4, 2, 1. For ends 1 April, 16 March and 15 March check each printed pair on 15 March, 16 March and 15 April against the interval and horizon. All nine pairs and all three fixed replays matched. | executed |
| Same new run, corrected path | Reopen R2 read-only and classify all 96 days from 31 December 2023 through 4 April 2024. The path is applicable only on 1 January, indeterminate through 29 February after that day and outside otherwise. Selecting absent R1 or unrelated M1 raises the required-hop error. | executed |
| Both revisions, hand-worked cases | The full ownership judgement, audience controls, scoring, transfers, standards mapping and projection from the ledger are explained in print. Companion runs cover only the bounded behaviours above. | illustrative |

In the first independent run I checked the exact source-relative slices
`[0,67)`, `[0,42)` and `[43,92)` for `c1`, `c4` and `c5` respectively.
The other rows `c2`, `c3`, `c6` and `c7` were curated in the original
fixture. The input bytes and slicing code persist. In the revised run
I checked both polarity fields, both status fields and the R1 and M1
locators in each evidence line before checking the following answer.
The March 15 end removes the register affirmation on both March dates.
Only the first still has an applicable denial. The March 16 end leaves
the first conflict intact. In every variant the fixed A/B/C sequence
remains supported, conflict, refuted.

The independent runs used `podman run --rm --network none --pull=never`
with the repository mounted read-only at `/repo`, working directory
`/repo/primer_knowledge_graph` and disposable data. Python ran the
review scripts by absolute path with bytecode disabled. R used
`Rscript --vanilla`. The original probes and logs are under
`.scratch/1091-review/` and the revision-specific probes under
`.scratch/1091-review-v2/`. The original controls remain evidence for
unchanged operations only.

### Sources and presentation

On 1 January I sampled the references for the mechanisms most likely
to affect these decisions. The [DuckDB Python interface](https://duckdb.org/docs/1.4/clients/python/dbapi)
supports the connection checks. The [igraph vertex table](https://r.igraph.org/reference/graph_from_data_frame.html),
[components](https://r.igraph.org/reference/components.html),
[distances](https://r.igraph.org/reference/distances.html) and
[tidygraph activation](https://tidygraph.data-imaginist.com/reference/activate.html)
support the projection interpretation. I checked the distinction between
[inference](https://www.w3.org/TR/2014/REC-rdf-schema-20140225/),
[cardinality validation](https://www.w3.org/TR/shacl/),
[optional matches](https://www.w3.org/TR/sparql11-query/),
[provenance](https://www.w3.org/TR/prov-o/) and
[Cypher matching](https://neo4j.com/docs/cypher-manual/5/clauses/match/).
The dated RDFS specification was accessible when the short address failed.
The [blocking study](https://www150.statcan.gc.ca/n1/pub/12-001-x/2021002/article/00002-eng.htm)
and [NIST disclosure guidance](https://csrc.nist.gov/pubs/sp/800/188/final)
support the warnings about lost candidates and residual linkage risk.
This sample does not certify every external link.

The author ran `just --justfile primer_knowledge_graph/Justfile all`,
render QA, freshness, metadata, offline links and the template browser
checks. The browser probe found all three sources, three spans and
the implementation notes with scripting on and off in screen and print
media. The full source digest is
`bdbbdecaa70c66d37351e7d362b2dd31b8d518610d2824abb9ddc26f639be174`.
I checked the current HTML digest
`47fdbf9549239dbb25a59f8fcad1cd03aa7948f2d1444f06f746e3c4f31eeac9`
and PDF digest
`42a4b87072157741e78b9cb1ed942e2d79def916e68724f149cf7e2bd52bdb10`.
An independent Poppler comparison found 82 pages with changed layout
text on 36–51, 58–60 and 81–82. Extracted word boxes across all pages
were at least 53.89 points from the physical edges. This check cannot
detect every collision, graphic defect or reading-order problem.

| Current visual sample | Object and risk | Result |
|---|---|---|
| 1 and 9 | Opening, contents and evidence figure | The date and hierarchy are legible. The polarity labels and direction distinguish the two claims. The caption and text explain the withheld result without relying on colour. |
| 14–15 and 22–24 | Source and accepted-span tables | Headers and locators remain legible across the breaks. The minutes denial remains identifiable. |
| 35–41 | Diagnosis, corrected register and disclosure table | The policy and citation tests remain distinct and the new evidence table continues cleanly. The page 41 code candidate is a disclosure table. |
| 48–59 | Scoring, release checks, literature results and publication count | The tables can be followed across pages. The corrected counting rule remains with its participant warning. |
| 68, 72–73 and 75 | Case comparison, projection limits and practice | The comparison columns remain distinct and readers can return from the graph result to the evidence question. |
| 80–82 | Implementation notes and reading list | The three dates and register selection remain legible across the break. No clipping seen in these samples. |

I inspected the revised proofs and contact sheets. The first review also
sampled pages 32–33 and 70–71 at the prior candidate. Fresh screen-reader,
full keyboard, comprehensive visual and PDF tag-tree checks were outside
this sample. The PDF remains untagged. No accessibility conformance or
deployed enforcement claim follows.

## Integrated reader judgement and open decisions

A reader can derive the central answer, reject the nearest wrong
explanation and trace the effect of a revision beyond the displayed
answer. The alternative route gives enough information to calculate
the graph measures and to recognise when a dated ledger is needed.
The exercises ask what changed at a join, a boundary or an access
decision. The storage reference supplies a way to challenge a proposed
representation against those same requirements. No reader action
remains unassessed within the declared routes.

The work took a whole-source pass and a targeted repair pass. The
first interrupted literature batch was replaced by two complete reads.
The missed display date was consequential despite passing assertions.
The page 41 code classification was a false positive. No procedure
change is proposed. Further production integrations or benchmarks would
test promises outside this primer. The coordinator still needs to run
the integrated audit and release checks on the assembled commit.

## Release readiness checklist

- Content gate: **pass** for the standalone case, alternative route and bounded optional companions.
- Structural gate: **pass** for the full reading and rendered contents at the current revision.
- Release readiness: **not-ready** pending the coordinator's integrated `just primer-audit primer_knowledge_graph` and release checks.
