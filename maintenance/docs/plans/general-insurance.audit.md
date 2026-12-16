# Primer audit: General Insurance Actuarial Practice

- Issue and milestone: #1006; milestone 2
- Audit revision: general-insurance-audit-initial
- Audit schema: 2
- Source revision: dd338525901abb22a0a735d09fbf3bc09a68a5bc
- Tracked path: maintenance/docs/plans/general-insurance.audit.md
- Starting branch: docs/1015-general-insurance-cat-risk
- Reviewer(s): Codex independent reviewer
- Date: 2026-12-16
- Reviewed revision: dd338525901abb22a0a735d09fbf3bc09a68a5bc
- Brief reviewed: maintenance/docs/plans/general-insurance.brief.md, general-insurance-plan-v1, checkpoint 78cf09e
- Teaching-case contract: maintenance/docs/plans/general-insurance.case.md
- Review boundary: whole source read; detailed route/concept, rendered contents, accessibility, sources and execution review incomplete. This is an initial audit in progress, not an audit pass.

## Findings and reader journey

The primary cases connect exposure and dated claims to pricing (source 13–55 and 153–171), triangles and unpaid claims (304–350), event losses to treaty and exceedance (689–800), and dated cash decisions (933–1006). These are synthetic illustrations, not validated actuarial selections. The transfer exercise at 1395–1409 uses different inputs for pricing and unpaid claims.

**Practice gap — GI-C14 and GI-C15:** the brief's Exercises and feedback section (brief 141–143) promises a worked new event year involving occurrence and aggregate exceedance and treaty recovery. The source teaches the existing event catalogue and its sensitivities at 689–800, while the exercises at 1008–1013 reuse case quantities and the unfamiliar portfolio at 1395–1409 tests price and unpaid claims only. A reader has no promised new-event-year practice with feedback to diagnose confusing event maxima, annual sums and occurrence-layer recoveries. Add that worked transfer, or obtain and record an explicit scope decision before content pass.

The earlier issue of unexplained variance and mean squared error is addressed at source 171–183; the transfer valuation and trend interval now appear at 1403–1405. These observations do not replace a full row-by-row or numerical review.

## Outline and hierarchy review

- Source read coverage: 1-180, 181-360, 361-540, 541-720, 721-900, 901-1080, 1081-1260, 1261-1454
- Rendered contents: **not-checked**; current output not inspected in this review.

The source moves from orientation and exposure (3–33) to frequency and price (35–55), reserving (304–352), catastrophe (689–800), financial decisions (933–1006), transfer (1395–1409), and reading (1448–1454). Complete inline Python and R are interspersed, including 57–151 between the price bridge and dated ledger at 153; review rendered navigation and whether this interrupts the teaching sequence before making a structural disposition. Every boundary and rendered heading has not yet been assessed, so structure is not checked.

## Route transition evidence

| route_id | concept_id(s) | transition | linked input and operation | intermediate reasoning | result | interpretation | limitation | execution status | gap and reader consequence |
|---|---|---|---|---|---|---|---|---|---|
| GI-CAT | GI-C14, GI-C15 | Case event set to treaty and exceedance | Source 689–715: stipulated event years and occurrence layer | Source 705–715: apply layer event by event; annual maximum versus sum | Source 717–753: finite step counts | Source 713–715: strict and inclusive thresholds | Source 689–715: finite uncalibrated set and treaty assumptions | illustrative | New-event-year practice and feedback promised in brief is missing; reader cannot test transfer. |

Remaining primary transitions are not yet assessed in the required stage-by-stage table; they block content readiness until completed. No execution is asserted by this reviewer.

## Adversarial depth gate

| route_id | route tier | concept_id | explanation locator | example/action locator | interpretation locator | limitation locator | evidence revision | reviewer | status | finding | scope decision |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GI-PRICING | primary | GI-C01 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-PRICING | primary | GI-C02 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-PRICING | primary | GI-C03 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-PRICING | primary | GI-C04 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-PRICING | primary | GI-C05 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-PRICING | primary | GI-C06 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-PRICING | primary | GI-C07 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-PRICING | primary | GI-C08 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-RESERVING | primary | GI-C09 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-RESERVING | primary | GI-C10 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-RESERVING | primary | GI-C11 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-RESERVING | primary | GI-C12 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-CAT | primary | GI-C13 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-CAT | primary | GI-C14 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | gap | Unfamiliar event-year exercise and worked feedback promised in brief missing; reader cannot check transfer. | No scope reduction authorised. |
| GI-CAT | primary | GI-C15 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | gap | Unfamiliar event-year exercise and worked feedback promised in brief missing; reader cannot check transfer. | No scope reduction authorised. |
| GI-RISK | primary | GI-C16 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-RISK | primary | GI-C17 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-RISK | primary | GI-C18 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-REF | reference-only | GI-C19 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-PRICING | primary | GI-C20 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-RESERVING | primary | GI-C21 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-RISK | primary | GI-C22 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-RISK | primary | GI-C23 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |
| GI-CAT | primary | GI-C24 | not yet recorded | not yet recorded | not yet recorded | not yet recorded | dd338525901abb22a0a735d09fbf3bc09a68a5bc | Codex | not-checked | Detailed independent row assessment remains outstanding. | No scope reduction authorised. |

## Validation and decisions

This audit is incomplete: the full concept matrix, individual section depth and boundaries, rendered contents, independent source attribution, examples and risk-selected execution have not been completed. The full source was read, but reading is not itself a depth or structural pass. The independent audit owner must complete each primary row and transition and review all section boundaries before deciding readiness. The direct-source FEMA PDF was inaccessible to this reviewer in an earlier bounded review; accessibility is not established by that failure alone.

- Content gate: **fail** — GI-C14 and GI-C15 have a promised practice gap; other primary rows remain not-checked.
- Structural gate: **not-checked** — rendered contents and complete boundary dispositions remain outstanding.
- Release readiness: **not-ready** — content and structure are incomplete, with output freshness, accessibility, final-head CI, source support and release checks outstanding.
- Examples executed: none by this reviewer for this audit. Historical checks and other reviewers' reports must be verified and bound separately.
- Stopping rule: initial audit checkpoint only; no approval to publish or merge.
