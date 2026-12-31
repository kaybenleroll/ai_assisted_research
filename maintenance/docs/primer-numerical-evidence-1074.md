# Checking Numerical Acceptance

Use the [review checklist](review-checklist.md#pass-1-facts-and-sources) to decide what the issue requires. Ordinary reviews retain risk-selected technical checks. The extra records below support an explicit promise to generate and independently validate **every** published calculation in the promised manifest languages. They also apply to an existing issue with that promise. Missing records cannot weaken its terms.

The [numerical checker](../scripts/check/primer_numerical.py) records the required languages by project directory. Life insurance (#1003), general insurance (#1006) and health insurance (#1009) each require Python and R. Add a project to this mapping when adopting such a promise. Review the mapping against the issue when the scope or project path changes.

## Declaring and Checking the Results

Before closing the first-draft checkpoint, read the issue and the publication independently of the scripts. Identify the issue, reader-visible results and their locations, including subtotals, counterexamples, figure labels and values in prose. Distinguish inputs from derived values. Give each result family a stable ID. Group results only when the evidence covers every member and identifies them individually. Record any unexamined scope. Reconcile this inventory with the brief and revisit it when the source changes.

Add one ordinary list item to the tracked brief outside the first-draft checkpoint. After the word `all`, list the promised manifest languages and the declared IDs. Use commas within lists. IDs start with a letter and contain only ASCII letters, digits, hyphens and underscores. Recompute the checkpoint hash after updating the brief.

```text
- Numerical coverage: all | python,r | mix,change,continuance,care
```

In the tracked audit, give one commit containing the reviewed source, manifest and cited example files. This can be a later commit than the source revision if the published source bytes still match. Preserve both commits in the destination history. Use one single-line record per ID, outside code fences. The fields after the ID are separated by vertical bars.

```text
- Numerical revision: <commit ID>
- Numerical result <ID>: <status> | <inclusive source lines> | <manifest IDs> | <named outputs and locations> | <independent derivation or benchmark> | <units, tolerance and rounding> | <changed input and observed result> | <finding or work remaining>
```

Use `verified` only with evidence for every promised language. Use `gap` or `not-checked` for unresolved results. Supply the source lines and remaining work even then, using `-` for missing evidence. Separate line ranges and manifest IDs with commas. Keep derivations, reviewer, commands, limitations and the actual observations beside the records where more space is needed. A literal assertion, a translation agreeing with its original or a shared calculation used twice cannot by itself establish independence.

The draft checkpoint and formal review preflight require the declaration for each registered project before the audit exists. They check its form, languages and IDs. Run `just primer-audit <primer-directory>` after human review. Its Git-backed check and `just check-primer-evidence-changed` compare the declaration with the records, verify source line bounds, check manifest IDs and languages and bind the cited files to the numerical commit. Missing or malformed records fail. An open result blocks either ready declaration. A structurally valid `not-ready` record can still describe a failed check. Assess teaching separately and fail the content gate where a gap prevents a promised reader action.

The exact historical life and general insurance brief and audit pairs at `e84d21e` and `3da972e` predate these declarations. The checkpoint and Git-backed audit accept those pairs with the reviewed source and the scripts and manifest at `3da972e`. Editing either record or dispatching a new formal review requires the current declaration. Retained concept rows still need current numerical evidence.

**Limits.** The checker cannot infer a promise from issue text, prose or example counts. For an unregistered project it can detect missing counterparts only when a declaration or record exists. It cannot discover an omitted result outside the declared list, verify uncited dependencies or judge the meaning of a locator, derivation or changed-input test. A reviewer must compare the issue, source and figures against the inventory, inspect each implementation and verify the evidence. Keep release `not-ready` while required coverage is unassessed.

## Health Primer Calibration

On 31 December 2026, #1074 (numerical evidence) used #1008 (health primer integration) as a bounded test. The health checkout was at `0e68dccf0c07e94deccc94d3ce21ea87a13243d1`, with source at `c0c09ec`, brief at `7c95193` and audit `health-review-4`. The audit records 22 passing manifest examples at `07f0ef9` and still reports incomplete numerical coverage. Those execution results are historical. The following four-family declaration and records were applied in memory to the real source, manifest and example files. They illustrate only this sample and do not replace the health brief or audit.

The records below use the brief declaration shown above. Script lines are Python then R in each manifest pair. The reviewer checked the source and both scripts, reconstructed the arithmetic separately and inspected the recorded changed-input evidence.

```text
- Numerical revision: 8bd031f8de837f19af1f7f211a6eb527713d2b44
- Numerical result mix: verified | 639,647-649,653 | medical-renewal-python,medical-renewal-r | mix_by_group 155-167 and 169-181; bridge Python 182-190 and R 201-213 | 60 times 28.80 and 40 times 89.60 | currency/month, absolute tolerance 1e-9, exact displayed integers | move 15 members from A to B, cost rises by 912 | A 1728 and B 3584 sum to 5312
- Numerical result change: verified | 1776-1778 | medical-risk-python,medical-risk-r | change_from_expected 21-28 and 18-27 | 17397.60 less 18384, then deduct 300 times 0.30 | currency/quarter, absolute tolerance 1e-8, display cents | move Expected away from first row, retain labelled differences | closed claims -986.40 and higher expense -1076.40
- Numerical result continuance: verified | 2157,2176 | income-duration-python,income-duration-r | estimate 75-97 and 84-120 | seven of ten continuing, then four of six | probability, absolute tolerance 1e-9, display 46.7% | carry one open spell to a month-three recovery, latest estimate falls to zero | month two retains 7/15
- Numerical result care: verified | 2909-2915 | care-states-python,care-states-r | total_cents and overstatement 144-160 and 159-174 | discount 1800, 2871 and 3225 by successive powers of 20/21 | currency/entrant, exact cents after aggregating | round each annual amount first, obtain 7104.25 | 7104.24 when rounded once
```

The brief maps these to R2/H06, R4/H25, R5/H16 and R7/H18 respectively. The original missing operations and positional selections have been corrected in the inspected scripts. The structural check accepted this sample. Omitting `mix` while retaining the declaration failed despite the unchanged passing execution record. Removing its R generator or citing an unknown example also failed.

Separate arithmetic challenges distinguished incorrect alternatives. Selecting the first row after moving the forecast assigned zero change to closed claims in the R alphabetical ordering. In the reversed Python ordering it gave closed claims +90 and higher expense zero. Taking the latest observation after extending follow-up replaced 7/15 with zero. Adding rounded rows overstated the care value by one cent. These are semantic failures even if a record claims verification. The checker cannot detect them from plausible text alone.

The calibration used manually read planning and audit guidance. Synthetic Git fixtures exercise the mechanical decisions in `maintenance/tests/test_primer_evidence_numerical.py`. No native activation, new execution of the health example suite or whole-primer audit is claimed. The health audit's content pass and separate `not-ready` release decision remain unchanged.
