# Primer brief: Building Knowledge Graphs: From Sources to Verifiable Queries

- Issue and milestone: #1091 named knowledge graph evidence. Original primer #398 and related planning #397.
- Brief revision: kg-398-brief-r17
- Source revision: d987a2980749f1c24735dcacf7e4b08f7c41939c
- Source SHA-256: bdbbdecaa70c66d37351e7d362b2dd31b8d518610d2824abb9ddc26f639be174
- Revision state: The author review covers the named source and SQL evidence, ordered path rules, replay and projection. The earlier #781 excerpt reconciliation and #920 knowledge graph review cover the former source at `debadbcb`. They remain historical.
- Output baseline: The 1 January 2027 build includes the revised companion notes, HTML and PDF. The first independent review of brief r16 at `d18e617` found three defects and two scope questions. The complete earlier author checkpoint remains in Git at `50e136a`. The current review covers the repairs. Independent re-review and audit reconciliation remain outstanding.
- Tracked path: `primer_knowledge_graph/primer_knowledge_graph.brief.md`
- Reader: Software or data practitioners new to graph modelling, evidence
  qualification, or graph-database trade-offs.
- Prerequisites: Familiarity with tables and identifiers for the standalone
  route. Python, SQL, and R apply to the optional implementation material.
- Problem and motivation: A graph-shaped answer is not automatically a true or
  complete answer. The reader needs a practical method for turning bounded
  source material into qualified claims, preserving evidence and uncertainty,
  querying the result, and knowing when to abstain, correct, or re-evaluate it.
- Intended outcome: The reader can explain what a knowledge graph adds beyond
  an ordinary table or graph drawing; design a bounded case; work from source
  mention to qualified claim to interpreted query result; recognise positive,
  negative, conflicting, and indeterminate evidence; diagnose a failed answer;
  make a documented correction; and choose whether a tabular, RDF, property-
  graph, or other serving representation is appropriate.
- Scope: Source boundaries and competency questions; mentions, entities and
  identifiers; qualified claims; temporal scope, polarity, provenance and
  uncertainty; conservative extraction and identity resolution; privacy;
  hand-worked construction, queries, diagnosis, and correction; validation
  and evaluation; the distinction between vocabulary, instance assertions,
  schema, ontology semantics, validation, and inference; an R
  `igraph`/`tidygraph` projection; RDF, SPARQL, SHACL and PROV-O; property
  graphs, Cypher, and graph-database storage trade-offs; release and
  governance. Python/DuckDB provides optional companion verification of
  bounded construction, queries, and correction.
- Exclusions: General-purpose NLP, production entity-resolution calibration or
  reconciliation, ontology engineering in depth, legal advice, vendor
  benchmarking, production deployment or access enforcement, a complete Neo4j
  integration, ranked semantic retrieval or GraphRAG, and claims that a
  synthetic fixture represents a real organisation.
- Proposed dependency-led route: Open with the problem, reader promise,
  essential vocabulary, and one compact preview of the Northbridge question;
  consolidate the early orientation so the reader reaches the worked problem
  before absorbing the full glossary. Develop the Northbridge case as one
  continuous source-to-answer-and-repair narrative, with source boundary,
  mentions and identity, qualified claims, temporal policy, queries,
  correction, disclosure, evaluation, and release regression as linked stages.
  Follow that case with the detailed evidence ledger and query mechanics, then
  transfer the reasoning to literature and dependency graphs. Add a focused
  bridge from local relations to vocabulary, schema, ontology semantics,
  validation, and inference using the existing Northbridge claims. Use the
  alternative R projection to show deliberate information loss, and keep RDF,
  property-graph, and storage material as bounded reference guidance. End
  with practice, limitations, and further reading.
- Approximate depth: Substantial, explanatory treatment. The document should
  grow where the dependency, worked case, or limitation requires it; word count
  is an outcome rather than a cap.
- Worked examples: Northbridge competency questions; a small labelled graph
  linked to its qualified evidence table; source sentence to mention, entity
  decision, claim, query, result and limitation; two Alex Kim identity
  abstention; direct, path, provenance, temporal and conflict questions; a
  deliberately broken extraction followed by correction and re-evaluation; a
  small schema/validation/inference contrast; research-literature and
  software-dependency transfer graphs; R shortest-path and component analysis;
  and storage-neutral comparisons of RDF and property graphs. Executable
  implementations remain companion evidence rather than the reader's primary
  route.
- Real-world cases: Northbridge is a synthetic organisational-policy case used
  because it exposes source authority, temporal conflict, identity ambiguity,
  privacy, and correction without implying access to real personal data. Brief
  contrast cases should be used only to explain why workload, provenance,
  update, and access requirements affect storage choice.
- Teaching-case contract: `primer_knowledge_graph/primer_knowledge_graph.case.md`
- Core-concept depth matrix: the matrix below; retain all IDs in the later audit.
- Route classification and teaching spines: The route classifications and teaching spines are specified below.
  - `route-python-duckdb` — `primary`: Northbridge questions motivate the
    organising model of evidence-backed claims. The opening walkthrough makes
    Q4's complete source-to-release spine prominent. Work the standalone case by
    hand from source excerpts through ledger construction, query, diagnosis,
    correction, authorised disclosure, evaluation, and release regression.
    Python/DuckDB is optional companion verification.
  - `route-r-projection` — `alternative`: the same bounded positive projection
    is used to demonstrate `igraph` paths/components and `tidygraph` node
    transformations; the result is interpreted as topology analysis, with the
    discarded claim semantics made explicit as its material limit.
  - `route-graph-storage` — `reference-only`: RDF/property graphs and graph
    databases are compared as representation and serving options, with one
    worked mapping and a workload-based choice guide, not a product survey or
    executed Neo4j route.
- Teaching devices: The four-part introduction develops graph foundations, ledgers, modelling
  choices and reading routes before the Northbridge orientation. A compact labelled graph and its
  evidence table establish the relationship between topology, qualifiers,
  provenance, and an answer. The consolidated walkthrough follows the source
  → mention/entity → qualified claim → query → interpretation → correction →
  release chain; an ordered list shows the baseline → diagnosis → revised
  ledger → release regression cycle. A focused relation/schema/validation/
  inference comparison uses the same claims rather than introducing a second
  miniature system. Labels and alt text convey the stages without depending on
  colour. The author inspected the figure, relevant tables and affected page breaks in the current HTML and PDF.
  Retained-excerpt, mention-decision, span-to-assertion, and ledger tables
  supply the detailed hand replay beneath the opening flow. Three worked
  failures develop symptom, diagnosis, test, and change; a compact table
  retains the other diagnostic cases. The three-pass experiment distinguishes
  extraction repair from source correction. Evaluation follows the disclosure
  contract, with Pass A's inputs, arithmetic, and interpretation grouped in a
  worked note. One final release regression table gathers changed values,
  classifications, paths, and citations. H3 landmarks divide each long
  transfer case at source/model, query, correction, and audit transitions;
  labelled candidate records keep the literature bindings and evidence paths
  readable. A cross-case comparison covers entity grain, qualifiers, admissible joins,
  completeness, and correction dependencies. The optional storage reference
  uses mapping tables and an acceptance handoff to the worked answer records.
- Languages and executable examples: Python 3.12.15 with pinned DuckDB 1.4.3
  remains companion verification for the primary route; R 4.5.3 with directly
  checked `igraph` 2.3.0, `tidygraph` 1.3.1, and `dplyr` 1.2.1 remains
  companion verification for the alternative projection. Transitive
  dependencies, including `tibble`, are resolved from the dated package
  snapshot. Optional Python verification builds, closes,
  reopens, and queries a temporary database and exercises the bounded
  correction, rebuild, and re-evaluation. The published explanation supplies
  the worked reasoning and states each interchange boundary and the semantics
  discarded.
- Evidence plan: The historical source review verified the DuckDB 1.4.3 interface,
  RDF 1.1, SPARQL 1.1, SHACL, PROV-O, Neo4j 5 MATCH, and the pinned R API
  claims against authoritative documentation on 11 November 2026 at source
  `1ee9f80`, as recorded in the tracked audit. This historical review does not
  cover the new RDFS bridge. Retain the exact sources and access boundary in
  the subsequent audit; do not generalise this to a service integration or a
  latest-version claim.
- Open decisions:
  - Opening and Northbridge consolidation is implemented at `e60c339`.
    The historical checkpoint below follows the retained source, identity, temporal,
    policy, disclosure, evaluation, and correction records through the new
    headings.
  - The bounded schema/semantics bridge and labelled central evidence graph
    are implemented at `3f3d384`; the RDF Schema acronym is expanded at
    `22aec31`. The bridge distinguishes validation from
    inference using Northbridge assertions; ontology engineering remains
    excluded. The visual has descriptive alt text and a prose explanation;
    rendered presentation was sampled in audit r21; the #421 accessibility
    sample remains bound to its earlier HTML revision.
  - Retain the R script's self-contained positive projection for this milestone.
    It is explicitly an alternative topology teaching route, not a synchronised
    view of a changed Python source. A generated projection would be a separate
    content change because it would alter the interchange boundary.
  - No Neo4j service integration is in scope. The reference comparison uses the
    Neo4j 5 MATCH manual, checked on 11 November 2026; a service test would be
    a separate issue.
  - The case contract was reconciled at `2d47558`: the reader-facing primary
    route is illustrative and standalone, while optional companion checks
    cover bounded operations. Execution evidence remains separate from the
    source-located teaching checkpoint.
  - The primary lab works source-version replay by hand. The optional Python
    companion rebuilds a changed retained excerpt in a fresh temporary
    database. Durable release publication is a production extension.

## Route-keyed worked-case trace

The trace binds the case to its stable route and concept IDs. Reader-facing
primary stages are illustrative hand-worked prose; optional companion checks
are listed separately as evidence. The alternative route has an executable
companion that constructs a graph from a precomputed positive fixture; the
ledger-to-projection derivation and interpretation are illustrative prose.
Executable denotes the companion's supported mode, not a new run at `5924434`.
Reference-only material does not carry a continuous teaching spine.

| route_id | route tier | stage | concept_id(s) | Input and decision | Output handed to the next stage | Evidence mode and scope decision |
|---|---|---|---|---|---|---|
| route-python-duckdb | primary | Boundary and questions | kg-boundary | Declare Northbridge sources, authority, dates, and Q1–Q5 contracts | Bounded questions and refusal rules | `illustrative`; verify contracts against retained excerpts |
| route-python-duckdb | primary | Mentions and qualified claims | kg-mentions, kg-claims | Preserve source spans, distinguish mentions from entities, and retain source, interval and polarity | Candidate claims and evidence-bearing rows | `illustrative`; optional companion check `construction.py` covers declared patterns |
| route-python-duckdb | primary | Temporal and conservative construction | kg-temporal, kg-extraction | Classify bounded, unbounded and unknown horizons, refuse unsupported dates, and abstain on Alex identity | Source-derived `c1`, `c4`, `c5` plus refusal decisions | `illustrative`; optional companion extraction check covers fixture patterns |
| route-python-duckdb | primary | Ledger and evidence queries | kg-duckdb, kg-queries | Bind identifiers, select rows, join path hops, and classify dates in the printed ledger | Evidence rows and supported, refuted, or abstention results | `illustrative`; optional DuckDB reopen/query check is companion evidence |
| route-python-duckdb | primary | Diagnosis and correction | kg-correction | Diagnose the first evidence loss, compare omitted-negative, repaired, and changed-source runs, and replay R2 derivations | Revised evidence links, source comparison, and policy result | `illustrative`; optional companion verifies a bounded rebuild |
| route-python-duckdb | primary | Privacy and release boundary | kg-privacy | Compare ordinary citations, answers, and counts across paired releases | Approved evidence and the same ordinary outputs in both states | `illustrative`; synthetic disclosure test, not deployment evidence |
| route-python-duckdb | primary | Evaluate permitted outputs and release regression | kg-evaluation, kg-correction, kg-privacy | Score the synthetic items against the audience contract, then compare original and revised answers, paths, and citations | Interpreted measures and release acceptance expectations | `illustrative`; worked arithmetic and regression table, no deployment accuracy claim |
| route-r-projection | alternative | Positive projection construction | kg-r-projection | Read the declared positive interchange fixture and construct the projected vertices and relations | Five positive relations and eight vertices for path/component analysis | `executable` companion; earlier audit records a pass at `1ee9f80`, not a run at `3f3d384`; the prose derivation does not execute ledger filtering |
| route-r-projection | alternative | Interpret topology and return to evidence | kg-r-projection | Explain unit path cost, components, and discarded dates, polarity, provenance and claim IDs | A topology interpretation and a return path to the evidence ledger | `illustrative`; interpretation is checked against the fixture and ledger |
| route-graph-storage | reference-only | RDF, property graphs and storage choice | kg-rdf, kg-property, kg-storage | Compare qualified mappings and workload boundaries | A future storage decision and prospective test | `reference-only`; no continuous teaching spine or executed service migration |

## Review plan

- Whole-document checks: Inventory the complete source against every route and
  concept ID; inspect dependency order, compressed transitions, claims,
  examples, limitations, citations, accessibility, and committed HTML/PDF.
- Representative samples: Opening orientation; the source-to-claim tables;
  the ledger and temporal query; the three-pass correction lab; the R
  projection; the RDF/property-graph storage boundary; evaluation; privacy;
  and representative rendered pages containing code, tables, figures, and
  equations.
- Planned independent reviewers: One reviewer for pedagogical depth and route
  classification; one for the executable case and data semantics; one for
  current primary-source claims and storage contrasts. Reviewers report
  findings, not generic approval, and do not edit overlapping files.
- Content gate: Trace Northbridge by hand from the source excerpts through
  mention decisions, the assertion ledger, row selection, interpretation,
  diagnosis, correction, and re-evaluation. Check the optional DuckDB
  persistence and execution claims against the companion.
- Depth gate: For every route and concept below, require exact explanation,
  reader action or worked example, interpretation, and material limitation.
  A definition, list, citation, heading, or code output alone is not teaching
  evidence. Any primary or alternative row without those locators blocks
  readiness; reference-only rows need an explicit scope rationale.
- Release-readiness gate: Keep this separate from the content gate. Rebuild
  HTML/PDF after source changes; rebind the audit to the new source, brief, and
  output revisions; run current render QA, required build, link and freshness
  checks, and inspect representative output pages. Apply the publication
  accessibility policy to the actual change: interactive keyboard,
  no-JavaScript, browser accessibility-tree and screen-reader checks are
  required for navigation, control or heading/ARIA rendering changes, and
  advisory for ordinary content changes. A PDF tag-tree check is required for
  changes to tagging or reading order or claims of that support. Record
  unperformed checks and the pinned PDF's `Tagged: no` limitation. Resolve
  known regressions; do not call a content pass release-ready by itself.
- Case reconciliation: The contract at `2d47558` identifies the standalone
  illustrative route, optional companion commands, and their bounded checks.
  Audit r16 compares that promise with source `5924434`.

## Optional branches and unresolved concepts

| route_id | optional branch | reader need | worked evidence added | material displaced or shortened | scope decision and reason |
|---|---|---|---|---|---|
| route-python-duckdb | Optional Python/DuckDB companion | Reproduce bounded construction, persistence, and correction checks | Temporary database build, reopen, parameterised queries, and bounded rebuild | No reader-facing prose; companion remains outside the main narrative | Retain as optional executable evidence; reconcile the case contract so it does not become a hidden prerequisite |
| route-r-projection | R topology projection | See how a lossy positive view supports path and component analysis | Pinned `igraph`/`tidygraph` projection and expected results | No synchronised projection of later corrected Python data | Retain as an alternative route because its information-loss boundary is a teaching result |
| route-graph-storage | RDF/property-graph reference | Compare representation and serving choices | One Northbridge mapping and workload comparison | No full service implementation or vendor survey | Retain as reference-only; it cannot carry a continuous teaching spine |
| route-graph-storage | Schema/validation/inference bridge | Transfer local relation reasoning into standards-aware semantics | One worked contrast using an existing Northbridge relation | Shorten the storage catalogue and remove repeated format definitions | Expand selectively; keep ontology engineering out of scope |

No missing reader-facing transition was identified in this scoped checkpoint.
The schema, validation, and inference bridge expands the existing
`kg-rdf`/`kg-claims` boundary; it adds no route or replacement concept ID.
Audit r21 recorded an earlier content judgement. Earlier standards and
interactive checks retain their historical provenance; release readiness
remains a separate decision.

## Post-draft teaching-depth checkpoint

- Draft source revision: d987a2980749f1c24735dcacf7e4b08f7c41939c
- Brief revision reviewed: kg-398-brief-r17

The author checked each route against the current source and the case contract. The original route tiers and all fourteen concept IDs remain in place.

| route_id | brief trace or teaching device | draft locators and transition findings | decision and rationale | scope reduction and effect on reader promise |
|---|---|---|---|---|
| route-python-duckdb | Source-to-answer chain and correction | Lines 45–115 introduce the complete question. Lines 121–155 bind source roles and answer contracts. Lines 161–257 connect names, retained spans and assertions. Lines 263–356 classify evidence and test the path. Lines 358–431 distinguish admission repair, policy and presentation failures, and a changed source. Lines 432–555 govern disclosure and evaluation, including source-family partitions. Lines 558–754 apply the method to literature and dependencies. At line 641 the two versions of C count as one work. Lines 881–885 map the companion to the hand calculation. | Retain. A reader can compare both March assertions, find a missing denial, restore it, and explain why the revised register leaves one applicable denial. The audience boundary governs disclosure. | None. The primary route remains standalone. Companion checks cover the synthetic case and leave access enforcement to a separate design. |
| route-r-projection | Positive relation projection | Lines 755–776 reduce positive assertions to five edges. Lines 777–798 work the directed path, degrees and weak components. Lines 800–806 show why the date-specific answer changes even when topology stays fixed. | Retain. Raising the first edge cost changes the sum from two to three. Vertex IDs still determine the same groups and degrees. | None. The alternative route keeps the precomputed undated fixture and the explicit return to evidence. |
| route-graph-storage | Representation and serving choice | Lines 834–877 contrast schema, inference, validation and qualified mappings. Lines 879–885 describe the persistence and exchange boundary. | Retain the reference-only route. The reader can compare what a representation preserves and test a workload before selecting a store. | None. No service migration or benchmark is promised. |

## First-draft reader checkpoint

- Checkpoint schema: 2
- Subcheck coverage: checked | Compared all three route tiers and fourteen concept IDs with the case contract and current source.
- Subcheck reader-depth: checked | Traced the rule from original Q4 through the lost denial, restored conflict and revised register. The R path supplies a separate topology question. A lost citation leaves the conflict intact. Counting distinct works keeps the corrected publication count separate from the number of texts.
- Subcheck data: checked | Compared three retained source rows, three extracted spans and seven ledger rows with the synthetic inputs. The directory, register and minutes supply distinct evidence.
- Subcheck calculations: checked | Counted six positive claims and five distinct edges. Checked total degree three for Atlas, the two-edge route and three weak components. The single changed weight raises cost to three.
- Subcheck code: checked | Read the imported teaching module and both registered scripts, including extraction, verification and the independent projection. The M2 records below capture the reader traces.
- Subcheck standalone: checked | The updated Python example passed. The Python probe exercised the imported module and checked the printed evidence under reordered sources and claims. The R pass at d18e617 applies to the identical R script and fixture.
- Subcheck language-presentation: checked | The primer publishes companion prose and tables. All code lives in separate files. There are no language fences or tabs to inspect.
- Subcheck figure-coverage: checked | The Q4 diagram connects the two dated assertions to a shared proposition and the cross-source answer. The caption and prose carry the same evidence.
- Subcheck figure-presentation: checked | Inspected the diagram and caption on PDF page 9, the source tables and the affected diagnostic, evaluation, literature and companion page breaks.
- Subcheck issue-progress: checked | Rechecked the named decisions and displayed dates. The review findings on citation loss, publication counts, source-family separation and explicit register selection are addressed.
- Subcheck acceptance-criteria: checked | Compared the author changes with #1091. Independent review, the revised audit and release validation remain separate.
- Source revision: d987a2980749f1c24735dcacf7e4b08f7c41939c
- Source path: primer_knowledge_graph/primer_knowledge_graph.md
- Source SHA-256: bdbbdecaa70c66d37351e7d362b2dd31b8d518610d2824abb9ddc26f639be174
- Brief SHA-256: c7f33abd64c26d0e39f76774fd955c04858eceec18a2599eaf002cdbcb6aa9c7
- Script revision: d987a2980749f1c24735dcacf7e4b08f7c41939c

The complete implementations have no published listing counterparts. The Python construction module is imported by the registered DuckDB example. The separate runtime probe checks environment versions and a join. It has no reader-facing teaching role.

- M2 python | - | examples/python/construction.py | revised | The sentence forms carry their temporal kinds. A separate identity step selects the register and minutes by source ID and the checks follow the decisions. | Reordering records leaves `m-morgan` accepted and `m-alex` unresolved. Changing the register end to 1 March changes the span and end of `c1` while preserving its start, polarity and the minutes.
- M2 python | - | examples/python/knowledge_graph.py | revised | Loading, queries, repair and correction have distinct functions. The persistence check follows reopening. The loop prints evidence immediately before each answer on 15 March, 16 March and 15 April. | On 15 March `polarity` conflicts across two applicable records. On 16 March the minutes have indeterminate `temporal_status`. The policy still abstains for a different reason. With the R2 `register_id` the path is outside on 1 March because the first hop ends that day. The undated path remains available.
- M2 r | - | examples/r/knowledge_graph.R | revised | The membership comment explains vertex order before the node mutation. A separate path call precedes the named cost and the checks follow the printed summary. | Raising the first edge weight to two raises `path_cost` from two to three. The vertices, degrees and three weak components stay fixed. The positive projection has no date or denial.

### Author Execution and Inspection

The initial pinned Python 3.12.15 and DuckDB 1.4.3 run at d18e617 reproduced the original source-order failure and the broken interval check on reversed claims. The corrected run preserved the identity decisions and the same dated evidence under reversed sources, reversed fixture tables and both changes together. The original answer abstains on conflict. Omitting the denial gives supported. Restoring it gives conflict again. Revising the register leaves the positive row outside and the denial applicable, giving refuted. The original remains replayable. The main-graph date edit is separate from the checked-in replay.

The current Python run checked the adjacent evidence and answer lines for all three dates under four record orders. A 15 March exclusive end makes the main answer refuted that day and leaves temporal abstention on 16 March. The correction lab remains fixed. Suppressing the minutes citation leaves disagreement in the policy trace. The R2 path is applicable on 1 January, indeterminate on 29 February and outside on 1 March. The literature comparison counts two texts of C as one publication. All records of a source family stay in one evaluation partition.

The earlier R 4.5.3 run at d18e617 with igraph 2.3.0, tidygraph 1.3.1 and dplyr 1.2.1 returned the version 1 → Atlas → Northbridge path at cost two. Reversing the vertex and edge rows and raising the first weight to two preserved the component partition by vertex ID and raised cost to three. The numerical labels of components can change with vertex order.

The 82-page PDF retains the diagram on page 9 and the source and span tables across pages 14–15 and 22–23. The revised diagnostic, partition, grouping and companion notes remain legible across pages 35–41, 48–51, 58–59 and 81–82. Chromium showed all three retained sources and worked spans in screen and print media with scripting on and off. The PDF remains untagged. Screen-reader checks, live external links and production integrations were outside this sample.

| Category | Status | Evidence or rationale |
|---|---|---|
| coverage-depth | checked | The current trace retains all stages from evidence to interpretation, repair and re-evaluation. |
| practical-data | checked | The synthetic fixture and published excerpts agree. The scope excludes real identity and policy decisions. |
| languages | checked | The updated Python script and imported module were exercised. The earlier R run covers the same projection bytes. The source has no language listings. |
| figures | checked | The Q4 diagram, caption and surrounding explanation remain together. |
| issues | checked | The author verified the named inputs, SQL results and R projection evidence in #1091 and addressed the independent review findings. |

## Historical Teaching-Depth Evidence

The 12 November review compares `9ceb2d2` with `5924434`, brief r12 with
r13, and audit r15 with r16. The source references below are Markdown lines
at `5924434`. The case contract at `2d47558` remains the historical scope
baseline; it was not edited. All reader-facing routes are illustrative.

| route_id | Current teaching evidence | Decision and limit |
|---|---|---|
| route-python-duckdb | Introduction 3–43, Northbridge orientation 45–115, design 117–155, ledger 157–257, interpretation and questions 259–357, correction 358–431, disclosure and release 432–555, literature 558–646 and dependencies 647–754 | Retain primary; the standalone source-to-answer and repair chain is taught by hand. Execution and access enforcement are separate. |
| route-r-projection | Projection 755–807 derives a positive view, works path and component analysis, and returns to evidence. | Retain alternative; dates, polarity and provenance are discarded and the companion uses a precomputed fixture. |
| route-graph-storage | Storage 834–886 includes four H3s; property relationships and their dated interpretation are at 867–877. | Retain reference-only; no service migration, executed Cypher or benchmark is promised. |

The introduction has four subsections. Northbridge remains an orientation to
the complete case. Design is shortened and consolidated; time interpretation
and answering questions share one H2. Literature and installed dependencies
are separate H2 chapters. Projection and practice remain. Explicit source
anchors are preserved, including the former query and transfer anchors.
Audit r16 recorded the depth judgement and concept locators for that revision;
audit r21 revisited the earlier source and retained separate release decisions.

## Core-concept depth matrix

| route_id | route tier | concept_id | concept | reader action | mechanism or reasoning | significance | teaching device | worked evidence | interpretation | limitations | downstream use | Evidence/source plan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| route-python-duckdb | primary | kg-boundary | Boundary and competency questions | Define what a graph may answer and what it must refuse | Scope, source authority, population and completeness govern query meaning | Prevents bounded absence becoming a universal negative | Northbridge question table and boundary decision | Q1–Q5 with source, date, or audience constraints | State the evidence and scope for each answer | Synthetic sources are incomplete | Drives ledger selection and query tests | Check the contracts against the retained excerpts |
| route-python-duckdb | primary | kg-mentions | Mentions, entities and identifiers | Preserve a mention before linking it to an entity | A string occurrence, real-world entity and stable identifier are different objects | Prevents premature identity collapse | Two Alex Kim records and mention ledger | Unresolved meeting mention | Abstain when candidates remain indistinguishable | IDs are local to the case | Enables review and later reconciliation | Cite identifier and entity-modelling sources |
| route-python-duckdb | primary | kg-claims | Qualified claims | Represent who/what/where/when/source/polarity for a claim | A graph edge needs qualifiers and evidence to support interpretation | Makes answers auditable and conflicting | Claim ledger mapped from source sentences | `c1`, `c4`, `c5` with locators | Explain support, refutation and conflict | Curated rows are not extraction proof | Supports DuckDB, RDF and property mappings | Verify vocabulary and provenance claims |
| route-python-duckdb | primary | kg-temporal | Temporal scope and polarity | Query a claim for a date without inventing continuity | bounded, unbounded and unknown intervals behave differently; negative claims are evidence | Avoids false current answers | Date classifier and conflict cases | 1 March, 15 March, 16 March and 1 April | Interpret applicable, outside and indeterminate | Encoded dates are case assumptions | Powers release and re-evaluation | Verify date semantics in source and code |
| route-python-duckdb | primary | kg-extraction | Conservative extraction and abstention | Extract only declared patterns and record refusals | Narrow patterns, offsets and methods make construction inspectable | Makes failure diagnosable instead of silently broad | Source sentence table and refusal cases | Rejected unsupported sentence and accepted candidates | Identify extraction uncertainty | Not a general NLP extractor | Supports tests and human review | Verify implementation claims against code |
| route-python-duckdb | primary | kg-duckdb | Tabular ledger and optional DuckDB representation | Follow a ledger row to its source and mention evidence by hand. Optionally build, reopen, and query the temporary database | Assertion keys connect the ledger to source and optional mention records. The companion uses parameters for query values | Makes persistence and evidence links inspectable | Worked ledger and optional companion notes | Source lookup for `c5` and `c7`. Reopened queries in the companion | Distinguish persistence from the full ledger contract | Companion validation is bounded to the fixture | Supports local verification and storage comparison | Verify pinned DuckDB 1.4.3 behaviour |
| route-python-duckdb | primary | kg-queries | Direct, two-hop and provenance queries | Answer a competency question from the printed ledger | Bind IDs and predicates, match the shared Atlas ID, and retain the scope and evidence for each row | Makes path and answer dependencies inspectable | Hand-worked lookups, Q4 classifications, and bounded path | Owner, version, provenance, and dated two-hop results | Explain which rows support the answer and which are excluded | Query scope follows fixture boundary | Feeds R projection and storage comparison | Check the results against the ledger and excerpts |
| route-python-duckdb | primary | kg-correction | Diagnosis, correction and re-evaluation | Locate a bad answer and replay the corrected ledger by hand | Source-version links and temporal classifications determine which answers and citations need updating | Makes changed conclusions and unchanged values with revised evidence auditable | Worked failures, correction flow, three-pass lab, R2 derivations, and final release regression | Omitted denial, restored denial, revised interval, and R2 carry-forwards | Explain the source comparison and applicability outcome separately | Optional companion verifies a bounded rebuild. Durable release publication needs further work | Establishes release regression behaviour | Check R1/R2 replay and the companion's stated limits |
| route-python-duckdb | primary | kg-evaluation | Gold sets and useful measures | Adjudicate an answer against supporting/opposing evidence | Precision/recall depend on item definitions and adjudication, not arithmetic alone | Northbridge evidence-backed gold items | Q1–Q5 mapped to actual claims and audience contracts | Score Pass A with explicit inputs, arithmetic, and interpretation | Interpret false positives and abstentions | Small gold set is illustrative | Guides monitoring and review | Source evaluation definitions and case labels |
| route-python-duckdb | primary | kg-privacy | Proportionate identity and access | Resolve the approved sentence locator and compare outputs across paired releases | Select the audience view before evaluating citations, paths, and counts | Prevents citation and candidate-count disclosure | Paired Alex Kim release test | Same Q4 answer and citation, Q5 response, and visible count in both ordinary views | Explain why the ordinary result stays fixed while the authorised view differs | The worked test models disclosure behaviour in a synthetic fixture | Informs governance and release regression checks | Check the paired outputs against the view rules |
| route-r-projection | alternative | kg-r-projection | Positive topology projection | Analyse selected relations in R | Projection drops polarity, dates, provenance and claim identity | Demonstrates graph analysis without pretending it preserves evidence | `igraph` path/components plus `tidygraph` node table | Same five positive relations and expected path | Interpret topology only | Lossy projection cannot answer evidence questions | Useful for exploratory structural analysis | Verify pinned R APIs and output |
| route-graph-storage | reference-only | kg-rdf | RDF and qualified claims | Map a claim ledger to triples and provenance | URI identity and reification/qualified patterns preserve semantics differently | Offers interoperability vocabulary | Northbridge assertion-resource mapping and explained SPARQL patterns | Hand-worked representation and query reasoning | State what the mapping retains | Mapping is illustrative; no code snippets | Supports standards-aware exchange | Verify W3C RDF/SPARQL/PROV-O claims |
| route-graph-storage | reference-only | kg-property | Property graphs and Cypher | Compare a qualified claim mapping with a property graph | Node/relationship properties and query patterns make different trade-offs | Clarifies representation versus truth | Qualified relationship mapping beside RDF | Explained pattern matching | Interpret convenience and loss | Product/version semantics vary | Informs serving choice | Verify named Cypher manual |
| route-graph-storage | reference-only | kg-storage | Graph-database storage choice | Choose DuckDB, a graph database, or another store for a workload | Workload, updates, traversal, provenance and operations determine the boundary | Avoids “graph database” as automatic solution | Workload comparison and prospective exchange test | Same questions mapped to storage needs | Explain why no universal winner follows | No benchmark or Neo4j run in scope | Provides a future integration brief | Verify only current official claims |
