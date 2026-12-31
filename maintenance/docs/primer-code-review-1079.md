# Code readability replay on the health insurance primer

On 31 December 2026 the [M2 review procedure](primer-production-procedure.md#code-readability-review)
was applied manually to a disposable checkout of the health insurance draft.
The starting branch snapshot was `7ac6a8c428f1da477902d9742d54b0a85bac1f92`.
The tracked checkpoint named Markdown commit `44d330144d64db94fb37c78d02c2500fa485a7ca`.
This exercise tested the workflow before the subsequent health edits.

## What the reviewer saw

The earlier brief's code subcheck at line 91 described 22 scripts and two
selection fixes. It did not show how the reviewer judged each published stage.
The Markdown contained 13 Python and 13 R listings. In each language the
ledger, runoff and closure stages belonged to one complete runoff script.
A script total could therefore conceal a missed stage.

A focused manual reading covered both pooling listings at lines 97–129 and
the complete `examples/pooling.py` and `examples/pooling.R`. Both versions
name the marginal probability and benefit and explain why those assumptions
stay fixed. The compact table then runs straight into output. In each script
the later `joint` lookup names the two scenarios, but verification reintroduces
row order through `iloc` in Python and numeric subscripts in R. Separating
inputs, table construction and output would make the comparison easier to
follow. Named checks would preserve its meaning under row reordering. These
observations concern this snapshot only.

## Mechanical replay

In a disposable copy, the draft checker was run with the recorded source
revision and the matching brief and Markdown. Each published body was located
in its corresponding standalone script using the scripts' marked regions. A
synthetic record was then built for each script using the corresponding IDs
and quoted fragments from each region. Synthetic audit rows used a fixture
reviewer. The audit rows were passed to the shared validator directly,
without claiming a formal review assignment.

The observed outcomes were as follows.

| Input | Result |
|---|---|
| Original checkpoint | Rejected for missing script revision. |
| Script revision alone | Rejected for missing listing and script evidence. |
| All 26 IDs and 22 paths at the recorded snapshots | Synthetic draft and audit coverage accepted. |
| Omit the R ledger from the shared script, or omit all R rows | Rejected for missing coverage. |
| Declare code inapplicable while retaining the examples | Rejected for a conflicting code subcheck. |
| Omit the R closure stage from the audit alone | Rejected for missing audit coverage. |
| Append a comment outside the published regions of `examples/medical_runoff.R` | Rejected for changed script bytes with unchanged Markdown. |

Synthetic observations passed because their references resolved. They provide
no judgement of readability. The replay did not review every implementation
qualitatively, run the examples, inspect rendered layouts, test native skill
activation or establish an independent audit or release decision. The health
primer's own tracked evidence must record its actual reviews at the revised
commits. The regression fixtures in `test_primer_review_preflight.py` exercise
the same failure modes through formal preflight and audit acceptance.
