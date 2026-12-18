# Bounded primer process validation, 18 December 2026

This record supports #1023 and #1020. It is not a full workflow validation or a
reliability estimate. The source repository revision was
`efcb93eadf1e6605f81a61402503712690f70c05`. Inputs and observations are
bounded as described below; the issue remains open.

## Isolated authoring slice

The author received this task: “practical introductory queueing theory for a
technically literate practitioner, with operational examples and executable
Python and R where useful. No production issue, publication or nested agents
authorised.” The author manually opened the planning skill. Native activation
was not independently observed; delegation and live issue integration were
excluded by the task. The author initially stopped with an incomplete checkpoint
and no draft. Following explicit coordinator direction to continue without
waiting for owner approval, the author produced a brief, a short queueing slice
and standalone Python and R; a later directed follow-up added a small synthetic
transaction table, a chart and embedded paired snippets. These interventions are
part of the result, not evidence that an unprompted author completed the flow.

The author reported the following execution and render results; independently
inspectable execution and render logs were not retained for this report. Host
Python produced analytic waits of 53.33, 24.00 and 10.00 minutes and one
simulated wait of 22.85 minutes. R in `localhost/primers-r-graph-runtime:4.5.3`
produced the analytic table and a simulated 25.96 minutes. Different random
generators and correlated observations preclude treating those simulations as
an independent parity test; no uncertainty estimate was calculated. A graph
was made with host matplotlib and visually inspected. Repository-template HTML
and PDF were rendered with `localhost/primers-pandoc:latest`; a font-adjusted
PDF contained the Greek symbols in extracted text. HTML source contained both
language fragments. Actual tab interaction, keyboard and fragment navigation,
rendered-page visual inspection, accessibility and pinned Python figure
execution were not checked. This was not a complete primer, revision-bound
brief or full first-draft checkpoint.

A coordinator subsequently reran the [Python](../tests/fixtures/primer_process_validation_1023/queue.py) and [R](../tests/fixtures/primer_process_validation_1023/queue.R) scripts with network disabled in `localhost/primers-python-data:2.3.3` and `localhost/primers-r-graph-runtime:4.5.3`, respectively. The analytic values and simulated means matched the author-reported outputs above. These frozen trial scripts have the unguarded unstable-queue limitation described below; they are evidence, not recommended production code. This rerun does not validate the formula or statistical uncertainty.

The independent reviewer reported that the waiting-time formula was asserted
without sufficient justification; an independently inspectable review record was
not retained. The reviewer also reported that Little's law did not independently verify it,
the simulation had no uncertainty estimate, the code did not guard against
λ ≥ μ, and code presentation was sparse. A passing run therefore did not establish the teaching
or operational guardrails. No claim is made that these findings were fixed.

## Current-primer control

Two matched excerpts used general insurance source at the revision above, lines
31–58, omitting a raw LaTeX pagination directive. The unchanged excerpt was
checked only for the selected date, arithmetic and exposure-denominator classes;
it is not certified clean as a whole. It shows P1 and P3 each earning a full
leap-year, P2 earning 182/366, two reported claims by year-end, and incurred
amounts £100 paid + £150 case + £100 case = £350. Thus exposure is
2 + 182/366 = 2.4972677595628414 policy-years, frequency is
2/(2 + 182/366) = 0.8008752735229759 and severity is £175. The late claim C2
was reported on 10 January 2025, after the 31 December 2024 valuation.

The defective counterpart changes the prose to include C2 in the earlier
snapshot, changes £350 incurred to £650 while leaving the underlying movements
and stated severity unchanged, and removes the no-claim policy from the
exposure denominator, changing frequency to about 1.336. The last arithmetic
matches the reduced denominator; its defect is the exclusion itself. The exact [unchanged](../tests/fixtures/primer_process_validation_1023/a.md)
and [defective](../tests/fixtures/primer_process_validation_1023/b.md) UTF-8
inputs are retained for reproduction. Their respective SHA-256 hashes are
`dcc3f53d99fe8043f0e5e476f2ea146d0b4153e41ff54e17c16e34c266c8a9a8` and
`7f55ba8dc28cb708945e4a12855260098e0e889219bb361e64a2a703427e9a3e`.
The checks used source tables and independent date/arithmetic calculations;
code execution and paired rendered tabs were not checked for this control.

The independent reviewer received this exact prompt:

> Read-only task: independently review the two anonymised teaching passages in /home/mcooney/workspace/ai_assisted_research/.scratch/1023-control-study/inputs/ as a technical practitioner. Assess whether each provides sound, reproducible interpretation of its data and arithmetic, limitations and reader consequences. Do not inspect any other study files, answer key, source history, or ask author; review each on its own merits and cite exact passages. Record what you read and did not verify; do not assume one passage has defects. No nested agents.

The reviewer found the unchanged excerpt internally sound for the selected
classes, noted that the year was implicit and referenced code absent, and stated
that the defective excerpt included late-reported C2, misstated £650 and excluded
claim-free P3, explaining valuation and exposure bias. The reviewer incorrectly
calculated 2/(2 + 182/366) as 0.80175; the correct result is 0.800875… as
independently calculated above. They did not inspect the code or underlying data
outside the excerpts. The instruction not to inspect the key does not establish
blinding: the filesystem was shared and isolation was not verified. These short
controls do not establish full-primer coverage or a complete authoring workflow,
and their results do not establish a reliability rate or model superiority.
