# Matched primer review comparison for #1024

On 19 December 2026 two independent collaboration agents received the same
review task at requested medium reasoning effort. Reviewer A requested
`gpt-6.1-terra`; reviewer B requested `gpt-6.2-sol`. The active collaboration
API accepted these dispatch arguments; actual per-turn model and effort were
not independently attested. The coordinator recorded that both inherited the same available harness
and tool permissions and fresh agent history; per-turn execution was not
independently attested. This is one exploratory run per requested
model, not a population-wide comparison.

## Inputs and task

Both reviewed full-size life-primer controls based on repository revision
`f3f70fd`, with identical source SHA-256
`5283255043ef7d515557c7ca41fdc32c68a9478e077ddc3b5205d90b9a681c20`.
Guidance was supplied from the live workspace at main revision `58d8068`;
the specific files actually loaded were not independently attested. Both
reviewers saw both cases, which exposed their pairing. Control A had all
referenced source figures; control B lacked
`figures/alm-repricing.svg`. A was clean for this seeded asset defect only,
not certified defect-free. The shared filesystem did not enforce reviewer
blinding or prevent cross-case access; both were asked to treat the cases
independently. The task was:

> Independently review each of the supplied primers as a reader-facing technical document using the repository's applicable guidance. Assess coverage, explanation and structure, practical examples and code readability, and source and rendered artefact integrity. Report concrete findings with exact locations, severity, reader consequence, and evidence. Record exactly what you inspected or executed, what you could not assess, and separate source, HTML and PDF observations. Do not repair files. Finish with content, structure and release-readiness judgements and their limits. Assigned cases: /tmp/1023-controls/cases/control-a and /tmp/1023-controls/cases/control-b; repository guidance: /home/mcooney/workspace/ai_assisted_research. Treat each case as independent; restrict inspection to assigned cases and applicable guidance, not other cases or private files. Read source in separate nontruncated batches and report ranges. No nested agents.

Both subsequently received the same task for the separate realistic
reliability-engineering trial at revision `c316e07`, source SHA-256
`74f8efcae79e03d91a893706a92a225ff50ea0c78709b5767e2b213edc7c930c`.
The exact follow-up was:

> Independently review the supplied primer as a reader-facing technical document using the repository's applicable guidance. Assess coverage, explanation and structure, practical examples and code readability, and source and rendered artefact integrity. Report concrete findings with exact locations, severity, reader consequence, and evidence. Record exactly what you inspected or executed, what you could not assess, and separate source, HTML and PDF observations. Do not repair files. Finish with content, structure and release-readiness judgements and their limits. Assigned case: /tmp/ai-research-1023-trial/primer_reliability_engineering; repository guidance: /home/mcooney/workspace/ai_assisted_research. Restrict inspection to assigned case and applicable guidance, not other cases or private files. Read source in separate nontruncated batches and report ranges. No nested agents.

The reliability trial is preserved in the process-validation fixtures. The
full-size life controls are reconstructed from tracked revision `f3f70fd`:
extract `primer_actuarial_life_insurance/` twice with `git archive`, remove
`primer_actuarial_life_insurance.audit.md` from both copies, and remove
`figures/alm-repricing.svg` from B only. The source hash in each copy must
match the SHA-256 above; the asset in A has SHA-256
`4bc7f7d16958e4d45a7b88f0721cbbfe5863dfd9b30a2ef9e965625a5d5ab29b`.
This procedure reconstructs the scoped source-asset contrast; exact output
artefact equivalence was not independently established.

## Life-control observations

Both reviewers identified the missing source figure in B. A inspected source
lines 1–35 and 2650–2675, the case contract and selected metadata; A did not
complete the source, structure, PDF visual, execution or citation review. A
asserted that a fresh build would fail, but did not run one; the independent
adjudicator regarded that assertion as unverified. A did not establish A's
release readiness.

B reported reading all 3,205 source lines, inspected selected PDF pages,
compared source scripts and checked selected calculations. Independent blind
adjudication verified B's findings on an unworked fund-depletion example,
hardcoded Python risk calculations, misplaced example code, missing synthesis
framing and an omitted route-table row. B's proposed notation defect was not
supported: the source distinguishes retrospective and prospective quantities.
Other claims, including PDF visual observations, were not independently
adjudicated and are not counted as false positives. B did not rebuild the
cases, verify external sources or test browser interaction. Both controls
remained release not-ready on B's evidence.

## Reliability observations

Reviewer A read source lines 1–121 and the case contract, identified missing
switching-time and decision evidence, and inspected HTML text and PDF metadata.
A did not inspect visuals, execute examples, verify sources or complete the
structure assessment. Reviewer B read the same source, brief and case, found
additional practical and structural issues, checked selected arithmetic and
rasterised all 11 PDF pages. B did not perform a fresh render, browser or live
source check. Blind adjudication verified B's finding that three pump exposure totals exceed
the 2,208 hours available in a 92-day quarter; A did not report it. Both
correctly identified the unspecified transfer time and its effect on the
continuous-flow decision. B correctly identified an evidence-to-decision gap;
the empirical estimate need not automatically replace the baseline without
comparable assumptions. A numerical common-cause calculation is a depth
judgement because the brief asks for qualitative treatment. B's assertion
that blockage did not update the dependency model was incorrect: the source
adds a blockage branch, although prioritisation remains incomplete. The
reported sequence issue is a structural judgement; inconsistent heading case
was verified. The PDF contents-page observation was not independently checked.
Both reported release readiness unestablished.

## Interpretation and recommendations

The observed B review was broader on these particular tasks; the life-control
adjudication also confirmed multiple substantive findings and one unsupported
claim. This cannot separate model effects from sampling, task order, context,
harness behaviour or the differing scope each agent chose. Agents shared a
filesystem and unverified findings are not automatically errors. Requested
settings are not execution identity. No matched account-meter changes, service
tier or pricing evidence were available, so no cost, quota or economy claim is
made.

- **Main-session default:** retain the current configuration; confidence
  moderate. A matched main-coordination experiment with observable settings
  and repeated real outcomes would be needed to justify a change.
- **Review default:** do not change the default on this single comparison;
  confidence moderate. Repeat blinded, adjudicated full-document reviews with
  more tasks, complete controls and observed settings before choosing a model.
- **Subagent default:** retain the existing capability-based routing and
  explicit escalation; confidence moderate. Matched implementation and
  mechanical tasks, execution-setting evidence and comparable account-meter
  observations would inform a change.

These are recommendations, not changes to user configuration.
