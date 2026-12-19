# Primer audit: General Insurance Actuarial Practice

- Issue and milestone: #1049, milestone 2
- Audit revision: general-insurance-independent-review-1049-v2
- Audit schema: 2
- Source revision: 4f14c9b439bdd352fde8b9fac399d79bfa5265ba
- Readiness decision: not-ready
- Tracked path: primer_actuarial_general_insurance/primer_actuarial_general_insurance.audit.md
- Starting branch: fix/1049-general-review
- Reviewer(s): Codex independent reviewer, audit_general_1049
- Date: 2026-12-19
- Reviewed revision: 4f14c9b439bdd352fde8b9fac399d79bfa5265ba
- Brief reviewed: primer_actuarial_general_insurance/primer_actuarial_general_insurance.brief.md, general-insurance-review-1049-v2, SHA-256 0354a84919ba7ba6f5b486b3d3da475128bec0a6d1767043878d6a76ece77bea
- Core-concept depth matrix: primer_actuarial_general_insurance/primer_actuarial_general_insurance.brief.md, general-insurance-review-1049-v2
- Teaching-case contract: maintenance/docs/plans/general-insurance.case.md
- Review boundary: whole source and reader journey, all mapped language pairs, independent selected recalculations, source checks and sampled rendering. The historical record below preserves older decisions only at their stated revisions.

## Independent review of #1049

I used the issue at the `739f4f4` baseline, the brief's reader promise,
planned outline, matrix, worked trace and expansion decisions, and the case
contract to identify the tasks before reading. The challenge for each
concept appears in the matrix below. The ten primary routes include the
choice of denominator, valuation cut-off, joint event definition, estimation
method, validation and action under changed evidence. The two reference routes
test recognition of specialist and jurisdictional limits. No alternative
route is specified. The historical checkpoint narratives document prior
decisions. I did not repeat every historical planning review.

The owner is a technically literate reader seeking practical decisions.
Elementary algebra and tables are reasonable working assumptions. Nothing
in the request justifies requiring actuarial training, calculus or access to
a proprietary claims system. Lines 5–13 set out the questions, fresh sessions,
staged execution and dependency boundary. Probability and expectation are
introduced at 882–890, spread at 1865–1867, the second moment at 4396–4401
and precision at 4536–4549. Local definitions work better here than the
early plan for a notation catalogue. The principal cost for a new reader is
finding a continuation after long listings. Stage links and local tables
allow a prose-first reading while retaining runnable examples.

### Revisions and checkpoint

I read the complete source at `128791ca2197e664d772c014d65a15f0b2a905e8`
in 23 individually received contiguous numbered batches. I checked sequence
and completeness, then blocked that review on mixed currency scales,
a missing reduced-receipt comparison, a draw exceeding the available facility,
misdescribed output and misleading stage directions. The new review compared
that version with `4f14c9b` using the complete Markdown diff, a byte comparison
of unchanged lines and renewed inspection of dependent passages, scripts
and outputs. Of 6,696 final lines, 6,552 are identical to lines already read.
I inspected all 144 added or replaced lines, including the surrounding
steps. Coverage below maps the original batch ends to the current source
and includes those changes. It does not claim two independent full readings.

Since `739f4f4`, the changed artefacts are the Markdown, HTML, PDF, Justfile,
code-spacing.latex, both languages for capital_liquidity, catastrophe,
model_risk, operating_depth, policy_records, practical_expansion,
pricing_reserving_depth, reserving, risk, stochastic_reserving and
syllabus_foundations, plus Python for credibility_recovery, event_transfer,
experience, pricing and reinsurance_accounts. This review replaces all
32 concept mappings and the earlier transition table. The first-draft
checkpoint and this audit are the two additional evidence files.

Between `128791c` and `4f14c9b` the source, both outputs and five script
pairs changed. I verified the following corrections against the first
checkpoint and the final author handoff, including the actual outputs.

- GI-C01–08, C10–12 and C20–21. Stage directions at 448, 622, 1114 and
  1304 now agree with the session order. The operating_depth pair at
  1129–1299 distinguishes pounds per policy-year from thousands of pounds.
  The workshop introduction at 1512 and 1549 now belongs to the mapped
  practical_expansion stage. The curve at 4922–4923 selects limits by value.
- GI-C25, C28 and C29. At 4390–4409 and 4427–4486 the syllabus_foundations
  pair separates count and severity variance. Lines 4662–4663 and 4743–4744
  select sample size and frequency explicitly. The practical_expansion
  comments at 5023 and 5061 give full sterling amounts for annual cover.
- GI-C13–18, C22–24 and C31. The model_risk pair at 5603–5745 and decision
  at 5333–5341 distinguish full and reduced collection at one valuation,
  label the prior payment and show both rates. The dependency links at
  5603 and 5749 lead back to the inputs. The event-year exercise at 6253
  distinguishes individual records from the grouped display.
- GI-C30–31. The capital_liquidity pair at 5963–5969 and 6057–6069 caps
  actual draw. Lines 6019–6030, 6111–6120 and 6144 expose the cash before
  repayment as well as closing cash and debt. At 6398 and 6486 the
  continuation refers back to the script that establishes its inputs.
  The remaining routes retain their boundaries. I checked their final
  locators separately against the source rather than inheriting an old pass.

## Outline and hierarchy review

- Source read coverage: 1-195, 196-634, 635-863, 864-1032, 1033-1442, 1443-1823, 1824-1924, 1925-2310, 2311-2447, 2448-2881, 2882-3176, 3177-3510, 3511-3799, 3800-4080, 4081-4414, 4415-4759, 4760-5091, 5092-5314, 5315-5484, 5485-5868, 5869-6141, 6142-6393, 6394-6696
- Rendered contents: **checked** at `4f14c9b` against the HTML navigation tree and PDF contents on pages 1–3, including nested headings 3.13.1–4 and 4.4.1.

The following combines the boundary review with reader-scale dispositions.
The line numbers refer to the current Markdown. Each row gives the task,
application, failure case and effect of keeping the boundary.

| Actual section and hierarchy at reviewed revision | Purpose and parent/child relationship | Adjacent sibling boundary and rationale | Finding and disposition |
|---|---|---|---|
| 1 Orientation and Status, 3–15 | Separate pricing, historical obligations and capital at 9. Try the December/January trigger at 13. | Moving 13 to 19–27 would defer the contract condition until after the first denominator. | Retain a short opening. The wording qualification and reading directions explain what a reader can decide. |
| 2 Policies, Exposure and the Claims Record, 17–869, six children | Contract, extract and location terms precede the meeting and matched reconciliation. Compare 58 and 64–84 with 723–744 before using a common policy ID as permission to combine scenarios. | The operational path at 856–868 ends with a dated cohort. At 872–876 that cohort becomes a rate base. Folding these together would hide the point where observation gives way to projection. | Retain. A separate added event and separate cash need are identified before the shift to 1,000 policies at 836–842. |
| 3 From Experience to a Future Indication, 870–2275, thirteen children | Move from aggregate distributions at 892–904 to loads at 999–1009, re-rating and mix, workshop terms and selection. The four children under 1826 separate price reconciliation, segmentation, failure and pooling. | 1861 revises a prospective price while 2278–2282 uses past payments to measure unpaid. Moving all code to an appendix would separate the checks from the selections. | Retain. The two finite count laws can now be distinguished by their mass at zero. The same rate level does not correct a shifted mix at 1110–1114. |
| 4 Estimating Unpaid Claims, 2276–3655, nine children | Follow the delayed claim to triangles and roll-forward, diagnose change, check expenses and proceed to error and bootstrap. The single nested tail selection at 2414–2428 isolates a judgement further developed at 2434–2444. | Merging 3295–3303 into 3063–3093 risks carrying a failed dispersion to the replacement triangle. At 3658–3664 the input changes from development history to event exposure. | Retain. At 2324 a fall in unpaid still gives 30 emergence, 20 adverse to plan. At 2438 a lower paid estimate implies a release and requires investigation. |
| 5 Catastrophe Events and Risk Transfer, 3656–4387, ten children | Apply the layer, test capacity, reinstatement and spatial terms, then count annual outcomes. Climate and omitted perils distinguish changed assumptions from arithmetic error at 3851–3861. | 4091–4095 carries a changed catalogue to price and stress. 4390–4394 starts an independent annual loss law. Combining them would invite a false common data basis. | Retain. The short reinstatement and spatial cases test different failure modes, exhaustion and concentration. The finite catalogue does not establish a return period. |
| 6 Compound Risk, Credibility and Layer Pricing, 4388–5191, eight children | Move from a random total through weighting and sampling to exposure, history, alternative contracts and the accounting bridge. At 4710–4714 different denominators invalidate a tempting layer calculation. | Splitting the curve at 4896 away from the direct layer would lose a cross-check. The cash versus underwriting result at 5076 prepares the purpose comparison at 5194–5200. | Retain. The separate sampling script at 4555 and ordered stages at 4390 and 4724 make it possible to continue without conflating models. |
| 7 From Estimates to Financial Decisions, 5192–6147, nine children | Compare measures and buffers, then recovery, stress, timing and control. The exercises at 5585–5587 check the cash bridge before longer sensitivities and validation. | Moving all exercises to section 8 would delay feedback on double counting. The facility at 6144 closes a worked schedule, while 6150–6156 asks for an independent decision. | Retain. The distinction between contingent recovery and spendable cash survives the C2 correction. One successful holdout at 5944 cannot validate the model. |
| 8 Putting the Analysis Together, 6148–6681, six children | The price and event tasks precede a combined book and diagnostic exercises. The two closing stages supply checks using their named earlier imports. | 6388–6394 demands a correction and a reason. 6684–6696 directs further investigation. Combining them would mix worked feedback with referral. | Retain. New exposures, terms and dates provide genuine transfer, including a failed factor and a funding delay. |
| 9 Further Reading, 6682–6696 | Choose a method, reporting or supervisory source for the question. Contrast the stress at 6687 with the historical handling change at 6688. | This brief final destination lets a reader return after the decision at 6376–6380 without requiring outside reading to solve it. | Retain. Its annotations establish why a source may help and where specialist judgement starts. |

## Route transition evidence

All transitions below refer to `4f14c9b`. Monetary case amounts are in £000
unless the row uses an explicit pound amount or calls out another unit.
Execution refers to arithmetic, with the interpretation examined in prose.
The sessions are independent between scripts. Later stages depend on
in-memory tables and imports from the same script. There is no persisted
claims database or external feed.

| route_id | concept_id(s) | transition (from to) | linked input and reader operation | intermediate reasoning or decision | result | interpretation | material limitation | execution status | gap and reader consequence |
|---|---|---|---|---|---|---|---|---|---|
| GI-PRICING | GI-C02, GI-C03 | Terms to earned book | 19–21, 60–64 clip at year end | Earn the term premium on its own duration | 66 written 101,790 and earned 101,074.04 in pounds | Reconcile 26 crossings before grouping at 68 | Uniform risk, fixed terms | executed | End dates excluded |
| GI-PRICING | GI-C04, GI-C05 | Records to cost | 58–62 keep no-claim policies | 876, 890 divide count and cost on compatible bases | 62 about £1,411 loss cost per unit for first group | 68 similarity is constructed | Immature case amounts | executed | Separate book from 838 |
| GI-PRICING | GI-C06, GI-C07, GI-C20 | Cohort to indication | 838–842 and 1828–1843 develop 500 to 600 | 999–1005 remove 300, trend and add 210 | 1847 gross £750, 1005 net £764.29 | 1013–1015 compare 770 on level | Stated exposure and treaty price | executed | Net uses expected ceded and treaty cost |
| GI-PRICING | GI-C01, GI-C07, GI-C08 | Terms to renewal | 1486–1500 apply each deductible then cap | 1498 load expected payment and fixed expense | 1498 £1,857.14 initial indication | 1601–1605 test selection before attributing change | No fitted behavioural response | executed | Segment comparison at 1853–1857 |
| GI-PRICING | GI-C03, GI-C06 | Late report to revision | 1830–1843 add 40 to incurred | 1861 test factors at new age | £822 fixed or £741 reselected | 5333–5339 use updated net price in cash decision | Trend interval stipulated | executed | Later development falls 46 |
| GI-RESERVING | GI-C09, GI-C10 | Ledger to maturity | 2292–2306 match observations at both ages | 2668–2866 check paid, case and links | 2304 first link 1.10, cumulative 1.20 | 2280–2282 unpaid 200 includes case 100 | 2314 selected final tail | executed | Missing cells excluded |
| GI-RESERVING | GI-C11, GI-C12 | Method to challenge | 2318–2320 use independent prior | 2410–2412 compare slow reporting to old pattern | 160 versus 280 chain unpaid | 2442 investigate delays before release | Slow pattern stipulated | executed | Separate from 2324 movement |
| GI-RESERVING | GI-C10, GI-C12 | Observed payments to validation | 72–80 project Q2 at September | 448–616 inspect final histories after projection | 82 £62,290 settled, no later cash | 84 question the £19,237 estimate | Reopening excluded by construction | executed | No hidden future rows |
| GI-RESERVING | GI-C11, GI-C21 | Settlement to competing estimates | 2434–2436 settle case 20 after age 24 | 2438 compare paid and incurred tails | 45 versus 82.5 unpaid | 2440–2444 isolate timing and basis | 2448–2450 add expenses only if excluded | executed | Alternative to the main triangle |
| GI-CAT | GI-C13, GI-C15 | Event to retained loss | 3660–3664 inspect loss and membership | 3676–3682 apply retention per event | Two recoveries of 100 in year four | 3690 test annual capacity | 3790–3794 reinstatement terms separate | executed | Spatial assumptions at 3798–3800 |
| GI-CAT | GI-C14, GI-C15 | Retained view to stress | 3804–3812 count years retaining zero | 3859–3861 add missing peril | Aggregate above 200 goes from three to four | 4091–4095 separately carry changed values to price | 3891 finite catalogue | executed | No fitted return periods |
| GI-CAT | GI-C24 | Historical loss to recovery | 1832–1843 assign 50 event claims | 5227–5233 hold total fixed, change attribution | Recovery 150 falls to 140 | 5235 cash depends on collection date | 5231 treaty and counterparty evidence | executed | Separate historical valuation |
| GI-RISK | GI-C16, GI-C18 | Price to frozen surplus | 5323–5325 freeze December | 5327 stress only excess 90 over mean | 5329 surplus 598.21 or 568.21 | Compare with 580 trigger | 5194–5198 purpose-specific measures | executed | Ignores intermediate timing |
| GI-RISK | GI-C17, GI-C18 | New report to decision | 5333 subtract payment from opening cash | 5335 recompute future price and expense | 5337 surplus 573.764 under reduced receipts | 5339 and 5573–5581 pause and investigate | Full collection is a separate comparison | executed | Action remains hypothetical |
| GI-RISK | GI-C22, GI-C23 | Time to liquidity | 5461–5469 separate present value from remaining cover | 5471–5475 compare maturity to claim date | 30 gap before July maturity | 5483–5485 test facility in separate dated case | Funding access and sale prices assumed | illustrative | No regulatory valuation |
| GI-AGGREGATE | GI-C25 | Distribution to tail | 4394–4399 combine count and severity variance | 4401–4409 compare exact total probabilities to mean | Mean £400, 95th percentile £1,000 | 6142 use excess only on matching basis | 4403 simulation error and model risk | executed | Seeded draws differ by language |
| GI-STOCHASTIC | GI-C26 | Links to prediction error | 3065–3078 fit observed pairs | 3080–3087 separate two variances | One-step SE 7.357, portfolio 20.956 | Shared factors introduce covariance | 3089 last variance extrapolated | executed | Use original diagonal |
| GI-STOCHASTIC | GI-C27 | Failed dispersion to simulation | 3091–3093 reject invalid model | 3295–3303 change triangle, resample, refit, simulate | 3427–3560 predictive draws and summaries | 3562–3654 change one cell and reassess | 3299 different adjustments | executed | No distribution calibration |
| GI-CREDIBILITY | GI-C28 | Prior to indication | 4536–4545 combine precisions | 4547–4551 compare four observations with one | £500 versus £440 | 4661–4667 load selected cost at 70% | 4551 incompatible populations | executed | Normal support includes negative costs |
| GI-REINS-PRICE | GI-C29 | Loss to premium | 4706–4714 separate frequency and history | 4896 difference of limited expectations | 4898 annual recovery 100, premium about 142.857 | Compare with 75 historical burning cost | 4714 scale and coverage | executed | Conditional excess has another denominator |
| GI-REINS-PRICE | GI-C29 | Contract to alternative charge | 4974–4985 distinguish shares and delayed reports | 4989–4991 subtract commission or cap annual excess | 200 after commission versus 93.75 stop-loss premium | Compare pricing bases before quoting | Separate contracts and loads | executed | No direct market comparison |
| GI-CAPITAL-MODEL | GI-C30 | Dependence to funding | 5867–5875 compare spread and joint tails | 5942 stress payment by change in spread | 5963–5969 required 151.159, draw 140 | 6144 identify residual funding need | Stress is conditional | executed | No quantile claim |
| GI-CAPITAL-MODEL | GI-C30 | Period errors to holdout | 5944 compare actual and predicted totals | 5972–5983 freeze two forecasts | Absolute errors 15 and 5 | 5944 revised forecast closer once | One later observation | executed | No fitting to fourth outcome |
| GI-RECOVERABLE-ALM | GI-C31 | Unpaid to repayment | 5940–5946 split gross, ceded and available cash | 6013–6030 compare order of collection and payment | 6140 borrow 120 until receipt | 6144 inspect debt and cash separately | 6140 later asset unavailable at claim date | executed | Frozen example, distinct from February update |

## Adversarial depth gate

I checked the four roles of each cited passage against its final wording,
including the conditional assumptions and the direction of each comparison.
The challenges use the brief's stable IDs. The reader can resolve each from
the stated operation or identify what further evidence is needed. The Git
check tests reachability separately.

| route_id | route tier | concept_id | explanation locator | example/action locator | interpretation locator | limitation locator | evidence revision | reviewer | status | finding | scope decision |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GI-PRICING | primary | GI-C01 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:27 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:13 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:25 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | A December injury reported after expiry prompts a trigger, notice and retroactive-date check before accepting liability. | Retain the worked decision |
| GI-PRICING | primary | GI-C02 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:19 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:64 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:66 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:66 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | For a cancelled P154 recompute both the effective term and premium. The calendar-year fraction alone would leave unearned premium at expiry. | Retain the worked decision |
| GI-PRICING | primary | GI-C03 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:58 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1830 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:858 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1830 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | A January report leaves the December accident cohort intact. Preserve the earlier snapshot and include C2 only in the later reported extract. | Retain the worked decision |
| GI-PRICING | primary | GI-C04 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:876 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:62 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:68 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:876 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | A zero-claim policy adds exposure. Removing it inflates frequency while leaving conditional severity unchanged. | Retain the worked decision |
| GI-PRICING | primary | GI-C05 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:890 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:892 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:902 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:898 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | Changing zero mass gives £200 versus £150 despite the same 3/16 upper probability. Common losses require a joint model. | Retain the worked decision |
| GI-PRICING | primary | GI-C06 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:999 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1861 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1843 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1861 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | If the later-age factor stays at 1.20 the rate is £822. The £741 alternative needs evidence of maturity before trending. | Retain the worked decision |
| GI-PRICING | primary | GI-C07 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1003 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1847 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1009 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1849 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | A higher deductible changes workshop loss cost at 1498–1500. A premium comparison requires the same mix and loading. | Retain the worked decision |
| GI-PRICING | primary | GI-C08 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1855 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1877 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1879 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1603 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | A safer-looking mix need not imply better underwriting. A mismatched complement may lower variance while adding bias. | Retain the worked decision |
| GI-RESERVING | primary | GI-C09 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2280 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2282 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2408 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2288 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | A zero pure-IBNR assumption fails for C2. Known-claim development cannot be identified separately from the aggregate alone. | Retain the worked decision |
| GI-RESERVING | primary | GI-C10 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2292 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2304 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2306 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2314 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | Excluding unmatched ages protects the first link. A fabricated zero for an unobserved payment would misstate maturity. | Retain the worked decision |
| GI-RESERVING | primary | GI-C11 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2318 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2326 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2320 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2444 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | The separate £216,000 frequency estimate exceeds the £200,000 development estimate. Reconcile severity and case adequacy before selecting. | Retain the worked decision |
| GI-RESERVING | primary | GI-C12 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2416 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2410 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2412 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2442 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | Delay twenty reports and old-pattern unpaid falls to 160. Investigate before releasing the 120 difference from slower emergence. | Retain the worked decision |
| GI-CAT | primary | GI-C13 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3658 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3798 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3800 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3851 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | Concentrating both risks in the same footprint changes damage and limit response without changing total insured value. | Retain the worked decision |
| GI-CAT | primary | GI-C14 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3804 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3859 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3861 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3891 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | An extra 150 in year two changes the strict aggregate count to four. A stipulated catalogue cannot support a sampling interval. | Retain the worked decision |
| GI-CAT | primary | GI-C15 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3676 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3792 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3682 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3794 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | One full reinstatement pays two exhausted layers, then zero. Mistaking an annual total for one event changes recoveries. | Retain the worked decision |
| GI-RISK | primary | GI-C16 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5194 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5465 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5463 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5198 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | The 1.2 management ratio supplies neither regulatory eligible resources nor an accounting measure. Request the applicable framework. | Retain the worked decision |
| GI-RISK | primary | GI-C17 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5571 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5337 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5339 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5573 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | A new claim calls for renewed checks even if surplus clears the trigger. Reduced collection also changes the numerical decision. | Retain the worked decision |
| GI-RISK | primary | GI-C18 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5211 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5215 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5219 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5223 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | Even a buffer of 40 beyond the mean leaves 50 exposed to the worst stipulated retained year. | Retain the worked decision |
| GI-REF | reference-only | GI-C19 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3658 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4083 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4087 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:6686 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | For a new flood territory seek hazard, vulnerability and validation evidence before extending a worked portfolio comparison. | Retain recognition and referral |
| GI-PRICING | primary | GI-C20 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1013 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1015 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1110 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1849 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | Rerating the original exposure cannot repair changed mix. Replace the exceptional historical event before pricing at 999–1001. | Retain the worked decision |
| GI-RESERVING | primary | GI-C21 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2450 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2448 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2448 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2450 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | An adjuster invoice already in case amounts must be excluded from a second loading. Salvage also needs a collectability check. | Retain the worked decision |
| GI-RISK | primary | GI-C22 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5461 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5469 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5467 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5465 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | If expected costs fall to 80 there is no simple excess. Check deductions and service period before recognising any provision. | Retain the worked decision |
| GI-RISK | primary | GI-C23 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5473 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5475 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5483 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5485 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | A July maturity cannot support the June floor. An earlier facility helps only if authorised and available when needed. | Retain the worked decision |
| GI-CAT | primary | GI-C24 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5231 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5233 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5229 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5235 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | An estimated recovery can exceed unpaid event claims where earlier gross payments remain unreimbursed. Delay changes available cash. | Retain the worked decision |
| GI-AGGREGATE | primary | GI-C25 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4396 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4399 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4405 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4403 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | Fixing count at two removes 80,000 of variance. The same £400 mean does not justify retaining the Poisson tail. | Retain the worked decision |
| GI-STOCHASTIC | primary | GI-C26 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3078 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3085 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3087 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3089 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | Doubling comparable history at fixed scale halves estimation variance. Future process variation survives, and later shared factors matter. | Retain the worked decision |
| GI-STOCHASTIC | primary | GI-C27 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3091 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3297 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3299 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3301 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | Underdispersion invalidates this simulation choice. The second triangle demonstrates residual refitting without curing that problem. | Retain the worked decision |
| GI-CREDIBILITY | primary | GI-C28 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4538 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4547 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4549 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4551 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | At two independent observations Z is one third. Common shocks invalidate the assumed variance reduction. | Retain the worked decision |
| GI-REINS-PRICE | primary | GI-C29 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4710 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4712 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4714 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4898 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | Excluding the empty past year creates false agreement at 100. Conditional excesses cannot be subtracted as if their denominators matched. | Retain the worked decision |
| GI-CAPITAL-MODEL | primary | GI-C30 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5867 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5942 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5944 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5875 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | Matching total predictions conceals period errors. Test the changed forecast once on fresh experience and monitor subsequent periods. | Retain the worked decision |
| GI-RECOVERABLE-ALM | primary | GI-C31 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5940 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5946 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:6144 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:6140 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | A late receipt of 90 leaves debt of 30. A later asset maturity cannot erase an earlier funding need. | Retain the worked decision |
| GI-ENVIRONMENT | reference-only | GI-C32 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:6136 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:6138 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5198 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:6685 | 4f14c9b439bdd352fde8b9fac399d79bfa5265ba | audit_general_1049 | verified | Moving an example between jurisdictions requires entity, date, standard and local filing checks before interpreting any ratio. | Retain recognition and referral |

## Release readiness checklist

- Content gate: **pass** for the scoped teaching and calculations at `4f14c9b`.
- Structural gate: **pass** for the source and rendered contents at that revision.
- Release readiness: **not-ready** until the obsolete checkpoint exception is removed and the release owner verifies the final integration head.

### Technical verification, execution and limitations

I reconstructed the 100 individual C1 records, split them by the stipulated
identifier, then added C2 by report date. At 1828–1843 both groups start at
200 paid and 50 case. The February ordinary column is 210 paid, 80 case
and 4 more development, giving 294 ultimate and 84 unpaid. Holding the
event at 300 leaves another 100 unpaid. Its 150 recovery includes earlier
settlements (5229). Subtracting the February payment from both historical
unpaid and opening cash preserves a common date. I calculated 603.764
stressed surplus from 990 opening less 184 unpaid, plus 150 receipts and
75% of 755.286 premium, less 528.7 future cost, 90 incremental stress
and 300 other liabilities. A 120 receipt leaves 573.764. An illustrative
240 event allocation instead of 300 at December leaves only 40 event
unpaid and permits a 10 release against event case. Repricing at that
allocation gives £840 gross and £854.29 net per unit if other inputs hold.

I separately rebuilt the 300 term schedules with exact fractions, generated
claim dates and payments, and filtered by occurrence quarter. P154 earns
£233.59. The 26 crossings leave £715.96 deferred. The Q1 link uses
233,790/178,626. For the 50 Q2 occurrences the final report is 31 May and
last payment 29 August. Paid is already £62,290 in September. The selected
£81,526.65 ultimate therefore overstates unpaid by £19,236.65. This endpoint
challenge differs from the later unseen fourth observation at 5944.

For Mack I calculated the process and estimated-factor variance contributions
at each age from the observed volumes and projected starts. Carrying each
earlier variance through the square of the next link and using the combined
projected volume for shared factor error gave 20.955667 aggregate standard
error. The first step alone gives √(39.6 + 14.52) = 7.35663. The final
variance extrapolation remains a model choice. I did not independently
implement the bootstrap or certify simulated tail coverage.

I ran the following separate from the author's hand checks. The disposable
checks and logs are under `.scratch/audit1049-*`. They document this review
and are not published dependencies.

- `python3 .scratch/audit1049-hand.py` implements the independent ledger,
  premium, settlement and prediction-error checks above. The review of
  reserve emergence at 2324–2326 and treaty pricing at 4974–4991 checked
  their distinct cohorts and loads. Deducting a commission does not turn a
  premium into profit.
- `python3 .scratch/audit1049-extract.py` reassembled the 90 reader listings
  in source order. All 42 programmes matched after removing blank lines and
  sync markers. The repository's stricter region comparison
  `python3 primer_actuarial_general_insurance/examples/sync_check.py`
  and eight `test_sync_check.py` unit tests passed separately. The sequence
  at 902–904, 1019 and 2946 keeps imports available. I inspected the pandas
  selections, sorted dates and labels alongside R filters, grouped summaries,
  named columns and checks. The script runs are short synthetic experiments,
  with package-specific randomness and tolerances.
- `python3 .scratch/audit1049-probes.py` then `bash .scratch/audit1049-run.sh`
  ran altered listing inputs in network-isolated primers-python-data:2.3.3
  and primers-r-graph-runtime:4.5.3. Both agreed. Delaying Q2 settlements
  by 60 days gave £42,274 paid by September, £20,016 later cash and
  £6,960.77 underestimation. A 1.15 February factor gave 111 ordinary
  unpaid, £781.50 gross, £795.79 net and 578.789 full-collection surplus.
  A 0.93 factor failed the negative unpaid guard. Older incurred of 96
  gave a paid projection of 72. Changing the historical 200 loss to 240
  raised burning cost to 85. A 115 facility would leave 36.159 unfunded.
  Collection of 90 after borrowing 120 left 30 debt.
- Independent transfer check at 6154–6156 gives 375 ultimate, 175 unpaid
  and £954.29 per unit. At 6247–6253 the fourth year's two recoveries
  total 100, versus an incorrect 60 on the annual sum. At 6370–6380
  the new book yields £666.67 gross per unit, one strict occurrence
  exceedance versus two aggregate years and a June deficit of 10 before the floor. Restoring the floor takes 30.
  Repaying all 30 on receipt would breach it again. At
  6384–6394 the case balance explains omitted unpaid, slower reporting
  changes both methods and removing the historical event repairs double
  counting. These exercises give distinct diagnostics before the answer,
  with enough working to locate a missed case or duplicated allowance.

### Sources and presentation

R6 applies. Source line 15 has the required undated verification note for
sections 1–9 after the orientation. I reconciled its scope with the direct
checks recorded at lines 279–293 of
`maintenance/docs/plans/general-insurance.sources.md`, the earlier dated
source review and current claims. The current note covers the stated
time-sensitive and jurisdictional claims within the recorded scope.
The CAS article access qualification at 1015 and FEMA indexed-text
qualification at 3893 remain inline. The historical examples do not assert
that those procedures are current.

For #1049 I checked the CAS IBNR abstract against 2408, Mack's assumptions
against 3078, the CAS limits-drift discussion, the conditional excess
definition in *Non-Life Mathematics* and Clark's pricing note against
4710–4714 and 4898. I revisited the IAIS climate sources at 3851–3853,
IFRS key terms and the Bank, APRA and NAIC capital descriptions at
5196–5198, HMRC GIM2130 at 5469, PRA DyGIST timing and executability at
5487, IFoA SP7 objective 5.6 at 5940 and the PRA supervisory statement at
6138. The EIOPA news link at 5875 did not open directly in this check.
The [official January 2024 study](https://www.eiopa.europa.eu/publications/comparative-study-diversification-internal-models_en)
supports the limited comparison of aggregation choices. For unchanged
source claims outside this sample I relied on the earlier documented checks,
including the indexed FEMA notice. I did not re-open every linked document,
verify statutory adoption, or test real underwriting, treaty or market data.

`python3 -I maintenance/scripts/check/primer_outline_compare.py` with the
current Markdown and HTML reported offset −1 and no H2/H3 candidate
differences or ambiguous conversions. I also inspected the nested contents,
the opening, all 14 figure pages in overview and selected paired listings.
The 196-page PDF is untagged. Figure pages are listed in the checkpoint.
The final sampled pages included 1, 6, 8, 40–41, 52, 129–130, 146–147, 157–158,
169–173, 176–182 and 185. I saw no clipping or collisions in those
samples. The timeline, retained-loss comparison and control diagram have
textual counterparts. The source and output digests at this commit are
Markdown `957b2c013e06ee57c7d0e9bfac307aa3d2945c5e672837a29e0382c225dc9ffc`,
HTML `9b4d5bf084474e879fb45b5a8a8e4b296f6ee34253bf17fde828dc1da2fbfc39`
and PDF `05bd3acf0f9efa220eaff16cbd0954b5d7a5af5caa19a3910d51e6190acc916e`.

In `localhost/primers-browser-qa:1.61.1` I ran the scoped Playwright
`audit1049-tabs.cjs` check with Chromium 149.0.7827.55. All 45 consecutive
Python/R pairs mapped to the intended panels with matching labels,
ARIA references and preserved fragment IDs. All 90 clicks exposed the
intended code. With scripting off the labels and listing text remained
visible. I tested ArrowRight, switching back and following an inactive R
fragment on the first pair. I did not run a screen reader, compare other
engines or inspect all pages visually. These samples do not certify
accessibility conformance.

### Repeatable checks

I ran `just primer-draft-check` with the brief, exact source revision and
Markdown, `just check-primer-evidence` with the same brief and audit and
`python3 -I maintenance/scripts/check/primer_audit.py --repo-root . --project primer_actuarial_general_insurance`.
All three passed. I rechecked the evidence after recording the results.

I ran `just primer-audit primer_actuarial_general_insurance` against
an isolated checkout of `4f14c9b` with the working brief and audit copied
in, to leave the committed HTML and PDF untouched. The initial attempt
passed the evidence checks, examples, build and render QA before the
freshness reader failed to resolve the clone's shared Git objects. I
populated its local object store. Freshness then passed for 35 source/output
pairs, and both scoped lint steps passed. The standalone Markdown check
reported 27 advisory MD051 warnings. All 46 source fragment references
resolved to unique targets in the HTML. Offline HTML link checking
reported no issues. The full combined recipe then passed on retry,
including all 46 manifest entries, the pinned build and render QA. The
final evidence edits only corrected punctuation in the brief, clarified
the June floor and recorded the results.

The first rebuild reproduced the HTML byte for byte. The PDF bytes
differed. Its full layout-preserving text extraction and all 196 pages
rasterised in greyscale at 45 dpi matched the committed PDF. Visual checks
included the render candidates on pages 1, 6, 8 and 52. This comparison
does not establish byte-for-byte PDF reproducibility.

The separate `just check-primer-draft-check-tests` run at `4f14c9b` passed
eight of nine tests. `test_v1_baselines_are_exact_and_still_validated`
failed at line 239 because the migrated general insurance pair no longer
matches its schema-1 exception. The maintenance owner must retire that
obsolete entry and rerun the tests before release. This is separate from
the passing schema-2 checkpoint validation. No infrastructure changes,
PR-head checks or publication actions are included in this content review.

## Historical record through 8f3d5b6

The following sections predate #1049. Their references to current review,
prior gaps and release decisions apply only at the revisions recorded there.
The earlier evidence header and tables are available at `739f4f4`.

## Historical independent review: `f432e89`

Independent `/root/content_audit` read current source lines 1–4299 in contiguous,
non-truncated batches, current brief lines 1–874 and the full case contract
lines 1–179. The reviewer reconciled all 32 concept slots and tested unfamiliar
reader actions; the bounded primary content gate passes. The source outline,
rendered HTML contents and nine section boundaries support a scoped structural
pass. Reference-only C19/C32 boundaries are recognised; full specialist fitting
and legal coverage were not checked. Release remains **not-ready** pending the
owner’s draft review and final release checks; no PR is authorised by this audit.

The 34 pinned language examples and two figure checks passed at `0fb5875`;
subsequent source-only changes concerned navigation and credibility prose/maths,
and the affected foundation pair passed again. Independent methods review
checked ODP warning/guard limitations and distinct residual adjustments; the R
package pseudo-history guard is post-call and cannot guarantee interception of
all silent internal failures. Final browser review tested 17 paired groups;
PDF pages 59–60, 63–64, 67–68, 86–88 and 119–120 were sampled. The PDF is
untagged, assistive-technology testing was not performed, and neither the PDF
sample nor the source review establishes exhaustive source currency. R resolves
transitives via a dated snapshot; Python locks lack artifact hashes and local
base tags are mutable. These limit reproducibility.

## Historical expansion boundary: `0fb5875`

The expanded source at `0fb5875` has SHA-256 `5c94db52fb36d1b4efb9ebc657b65fb5d9377e5d5469d9c67c4168418a2486e3`. All current
concept slots are **not-checked** pending the independent final reader and
semantic-locator audit. Previously reported C10/C14 and other code repairs
require final re-review; prior results are historical, not current approvals.
The baseline review below covers the earlier source, not this expansion.
Content gate **fail** because required primary actions are unreviewed;
structural gate **not-checked** and release **not-ready**, pending the owner’s
review and current evidence.

Implementation reports all 34 standalone R/Python examples and two figure checks
passed in pinned containers. Browser review reported 17 paired groups; a sampled
PDF review was performed at the same rendered source, before a later change to
only the figure-check script. Baseline content audit, selected mathematical
review and ODP diagnostics remain separately attributed evidence, not a complete
current audit or source-assurance pass. The PDF is untagged; assistive-technology
and exhaustive PDF review were not performed. Runtime versions are pinned with
mutable local base tags, Python locks without artifact hashes, and R transitive
dependencies resolved from a dated snapshot; those limit reproducibility.

## Historical independent audit at `5f76f76`

Independent reviewers read source lines 1–3346 contiguously in non-truncated batches, brief lines 1–598 and the case contract, bound to source `c4e6ba6` SHA-256 `0c9feaa1679fa2d58fb7443928fa3df03664fb93471a93374fac7d05d43f0b91`. All nine H2 sections and actual HTML contents were assessed; structural gate **pass** for this scoped review. All 26 standalone scripts were inspected. Primary reader-facing findings block the content gate:

- **GI-C10 gap:** `examples/reserving.py:95` constructs the development table without displaying it, preventing the Python reader from observing the intermediate promised in the prose.
- **GI-C14 gap:** `examples/catastrophe.R:42` does not display inclusive exceedance counts or gross/net rates shown in the Python example.
- **GI-C03/GI-C06 gap:** `examples/experience.py:52` interleaves guard tests with the snapshot-to-repricing route and unrelated decisions.
- **GI-C11 gap:** `examples/reserving.R:129` places guard tests between factors and the unpaid-reserve calculation.
- **GI-C14 reader-flow finding:** `examples/model_risk.py:48` and its R counterpart print threshold arrays by position after lengthy assertions rather than a named comparison table.

The eight section boundaries at 3→17, 17→55, 55→81, 81→683, 683→1504, 1504→1870, 1870→2622 and 2622→3336 were retained: orientation precedes contract and exposure; the ledger precedes probability; distribution precedes pricing; prospective price is distinct from historical unpaid claims; triangles differ from event aggregation; event and treaty results feed distinct financial decisions; controls precede independent practice; and exercises precede references. HTML contents lines 650–776 cover the nine sections; the advisory outline comparison found no ATX H2/H3 candidate differences.

Independent unfamiliar-action probes included: exposure 1 + 0.5 = 1.5 under uniform earning; loss 700 with expense 20% and margin 10% gives premium 1,000; paid 40 plus case 30 with ultimate 100 gives unpaid 60; BF prior 100, incurred 60 and factor 1.25 gives ultimate 80; two 200 events under 100 retention and 150 limit recover 200 per occurrence versus 150 applied annually; and 100 due in one year at 5% has present value about 95.24. These are stipulated examples with the source's stated limits, not calibrated or regulatory conclusions.

Content gate **fail**; release **not-ready**, pending these repairs and the owner's draft review. C19 specialist fitting remains reference-only and not checked. Prose-level independent unfamiliar-action probes supported the other bounded primary actions, but do not discharge the code gaps or certify every source claim.

All 26 examples and the figure-data check passed in pinned containers. Evidence and audit structural checks passed. Browser checks passed 13 paired groups, keyboard, inactive fragment and no-JavaScript fallback. PDF pages 1, 18, 19, 50, 70, 100 and 110 were sampled; page 100 has a minor label/page-break issue. The PDF is untagged; screen-reader testing, exhaustive PDF inspection and independent reproduction of every calculation were not performed.

## Historical readability revision boundary (`c4e6ba6`)

- Reviewed source commit: `c4e6ba6e0d1d48c2336e29629e405af6be21a636`; SHA-256 `0c9feaa1679fa2d58fb7443928fa3df03664fb93471a93374fac7d05d43f0b91`.
- Prior full source, content, structure and locator reviews remain historical at their recorded revisions. This earlier boundary predates the independent audit above.
- An independent reviewer read all 26 standalone scripts at `9a576cb` for readability; the final changes were rechecked within a limited scope. Findings and repairs concern code layout, stages and explanations; they do not establish that the current reader journey or every concept locator has been audited.
- All 26 standalone examples and the figure-data check passed in pinned containers before the last changes; the six affected scripts and figure-data check passed after them. Final HTML browser checks passed for all 13 paired groups. An independent reviewer sampled PDF pages 17–20, 27–28, 30–31, 47–49, 69–72, 87–89, 91–92, 96–97, 100–102 and 110–111 and reported them clear. This is not a full-PDF review; screen-reader testing was not performed.
- A scoped comparison to the IFoA 2027 SP7 and SP8 syllabuses was reported for topic calibration. It was not an objective-by-objective comparison or percentage coverage assessment.

## Historical readability revision boundary (`9a576cb`)

- Reviewed source commit: `9a576cb2728e209c34da08b5379ac255ee5ebf87`; SHA-256 `93a5da48aa261ef23235ce23029af2e42c8ad0789fceed8c1965260138db2cdd`.
- Content gate: **fail** (current semantic locators and reader journey not fully re-reviewed). Structural gate: **not-checked**. Release readiness: **not-ready**, pending the owner's draft review and completion of the current review.
- Prior full source, content, structure and locator reviews are historical evidence tied to their stated revisions. Current matrix locators are navigation candidates, not current semantic verification. No whole-source re-audit or assistive-technology test is claimed for this revision.
- Scoped independent code review examined named stages, whitespace and explanatory comments in core examples. It identified mechanical whitespace and weak explanations, which the implementation subsequently revised. This scoped review does not establish that every listing meets the owner's preference.
- Implementation reports 26 standalone Python and R examples and the figure-data check passed in pinned containers, code correspondence passed, and the checker tests passed (8 tests). Browser testing reported 13 paired groups, 26 tab selections, keyboard, inactive fragment and no-JavaScript fallback. A separate reviewer sampled PDF pages 17–20, 27–28, 30–31, 50–51, 53–56, 68–70, 86–87, 90–92, 100–101 and 108–111. These are scoped observations, not exhaustive PDF or accessibility review.
- A scoped comparison to the IFoA 2027 SP7 and SP8 syllabuses was reported for topic calibration. It was not an objective-by-objective comparison or a percentage coverage assessment; scope and reader purpose remain those of this primer.

## Historical working-tree revision boundary (2026-12-17)

This boundary predates `c79f943`; see the independent revision review at the end of this audit for the current boundary and decisions.

- Source under review: `primer_actuarial_general_insurance/primer_actuarial_general_insurance.md`, renamed and modified in the working tree based on commit `38d27c55e876c145cea402fc4ce8a89f1a7ca023`; no committed revision yet identifies its current contents.
- Content gate: **not-checked**. Structural gate: **not-checked**. Release readiness: **not-ready**.
- Historical working-tree reading: **none** by this audit editor. The coverage listed below belongs solely to the historical revision identified there.
- The user identified insufficient breadth and depth after the earlier audit. The current revision adds teaching and changes paths. Its coverage, whole-document reader journey, sections, affected examples and semantic locator mappings require independent re-review. Earlier `verified` rows and passage locators below are historical evidence, not current approvals; old paths identify files as they existed at the recorded Git revisions. Do not mechanically migrate them or transfer their verdicts to the renamed and revised source.
- Independent sampled calculation review: `/root/depth_review` checked the current count/severity probabilities, £150 expectation and 3/16 exceedance; segment rates and changes; 1.00/1.10/1.20 tail ultimates and unpaid differences; and 80% gross and retained quantile means and excesses. The reviewer found these arithmetically correct on the stated assumptions. Tail selection is stipulated sensitivity rather than evidence-based, and the credibility weight is stipulated. This sample is not a full-document review; bind the reviewed source to a fixed revision before retaining it as revision-specific evidence.
- Build, examples, render freshness, link and visual checks for the current working tree: **pending**. Prior results below are historical. Reconcile this record and bind new evidence to a fixed source revision before claiming readiness.

## Findings and reader journey

Historical evidence in this section and the following outline and transition tables applies to a5b1557; see the current re-audit below for current locators and decisions.

The primary cases connect exposure and dated claims to pricing (source 13–55 and 153–171), triangles and unpaid claims (304–350), event losses to treaty and exceedance (689–800), and dated cash decisions (933–1006). These are synthetic illustrations, not validated actuarial selections. The transfer exercise at 1395–1409 uses different inputs for pricing and unpaid claims.

**Resolved prior practice gap:** the initial `dd33852` audit identified missing unfamiliar event-year practice. Source 1448–1500 now supplies a four-year catalogue, strict and inclusive occurrence and aggregate counts, per-event treaty recoveries and worked feedback for the annual-layer error. Independent hand calculation agrees with the displayed counts and annual recoveries. Earlier variance and transfer timing observations were addressed at 171–183 and 1401–1403. This review does not certify external source claims or code execution.

## Historical record of outline and hierarchy review

- Historical source read coverage: 1-3100, 3101-6201

Coverage was read in separately received non-truncated batches at `01a373f5db924aca9bee260296d0bc9b06ae3134`; `b69fa2a` changes only line 15, which was independently re-read. Previous complete reads at `c10baa3` and `b125cc6` remain historical evidence.
- Rendered contents: **checked**; parsed `primer_general_insurance/primer_general_insurance.html` TOC at 411d6d8. The advisory source-to-HTML comparator found no H2/H3 candidate differences; this is not visual or accessibility QA.

The source moves from orientation and exposure (3–33) to frequency and price (35–55), reserving (304–352), catastrophe (689–800), financial decisions (933–1006), transfer (1395–1500), and reading (1501–1507). Complete inline Python and R are interspersed, including 57–151 between the price bridge and dated ledger at 153; the section comparison evaluates whether this interrupts the teaching sequence. The source/TOC ordering and rendered opening were inspected. The section comparison below records the current disposition; visual sampling is limited as stated and does not establish accessibility.


| Actual section and hierarchy at reviewed revision | Purpose and parent/child relationship | Adjacent sibling boundary and rationale | Finding and disposition |
|---|---|---|---|
| Orientation and Status, source 3–11; PDF 2–3 | Establish the contract, three decisions and occurrence versus claims-made boundary. | The following exposure section 13–33 turns the promise into a dated denominator and ledger. A combined opening would mix motivation and data construction. | Retain: the short orientation gives a usable route and states the synthetic limits. |
| Policies, Exposure and the Claims Record, 13–33; PDF 3–4 | Explain earning and place the C2 occurrence, report and payment on a timeline. | Frequency 35–39 then uses the denominator; grouping the timeline there would obscure the necessary preceding data basis. | Retain: coverage, dates and period distinctions are one connected prerequisite. |
| Frequency, Severity and the Cost of Claims, 35–39; PDF 5 | Reconcile count, loss and exposure, qualifying reported frequency. | Pricing 41–55 applies that cost to a prospective period. Merging this short section with pricing is plausible, but a separate landmark lets readers find the denominator before later adjustments. | Retain as a short conceptual bridge; its separate boundary is useful rather than a quota. |
| From Experience to a Future Indication, 41–302; PDF 6–16 | Build the price, compare on-level premium, reproduce code, then revisit the dated ledger, price views, failure and uncertainty. H3 and H4 children follow these tasks. | Unpaid claims 304–352 asks what remains for historical events rather than future coverage. Moving complete code to an appendix would shorten the interruption between price and ledger, but would weaken the explicit inline Python/R requirement; current TOC landmarks make the separate steps findable. | Retain; code placement is an editorial trade-off, not a blocking missing transition. |
| Estimating Unpaid Claims, 304–687; PDF 17–27 | Trace claims into triangles, development and prior-based alternatives, changed assumptions and expense boundary, followed by executable checks. | Catastrophe 689–715 moves from historical claim cohorts to prospective event aggregation and treaty layers. Combining them would blur the time basis. | Retain; triangle tables split across PDF 18–19 with the header repeated. |
| Catastrophe Events and Risk Transfer, 689–931; PDF 28–36 | Inputs, treaty operation, annual exceedance, omitted peril and scenario change form a single event-risk argument. | Financial decisions 933–976 uses those outputs with liabilities and cash; keeping a boundary prevents a treaty result being mistaken for capital. | Retain; step tables continue onto PDF 31 with repeated headers. |
| From Estimates to Financial Decisions, 933–1393; PDF 37–52 | Distinguish measures, recovery, cash stress, C2 update, timing and control; exercises and code support the decisions. | Synthesis 1395–1500 gives unfamiliar inputs and feedback after the methods, while merging it into the examples would make independent transfer harder to find. | Retain; the long case has meaningful child landmarks and stated assumptions. |
| Putting the Analysis Together, 1395–1500; PDF 53–56 | Two child exercises ask for a new price/unpaid decision and new event-year treaty/exceedance calculation with worked corrections. | Further Reading 1501–1507 changes from applying a model to locating external material; combining them would hide the stopping boundary. | Retain: the second exercise addresses the prior practice gap. |
| Further Reading, 1501–1507; PDF 56 | Brief reference destination names authoritative starting points and limits. | This final destination follows practice rather than interrupting the route. Expanding it into specialist fitting would exceed the reference-only branch. | Retain as a bounded reference section; GI-C19 remains reference-only not-checked. |

The reader-scale dispositions below provide the route-specific depth rationale. The review retains all coverage and existing heading targets; no structural relocation or scope reduction is proposed. The PDF samples show selected layout, not complete accessibility or every page.

## Historical record of route transition evidence

Reader-transition locators below refer to `218a9e0`. Reviews and unfamiliar challenges are attributed in later sections. The status `illustrative` records a reader walkthrough; execution and source assurance remain separate.

| route_id | concept_id(s) | transition (from to) | linked input and reader operation | intermediate reasoning or decision | result | interpretation | material limitation | execution status | gap and reader consequence |
|---|---|---|---|---|---|---|---|---|---|
| GI-PRICING | GI-C02, GI-C03 | policies to cohort | 19–21, 39–58: coverage and reported claims | 58: exclude late report at valuation | 2 + 182/366 policy-years, 350 incurred | 58: later report changes snapshot | uniform earning and immature observed claims | illustrative | Bounded reader trace reviewed; execution and source assurance separate. |
| GI-PRICING | GI-C06, GI-C07 | historic loss to price | 823: selected 600,000 ultimate | 823–827: remove event, trend ordinary, add future mean | 750 gross and 764.29 net per unit | 827–831: load and distinguish gross/net | factor, trend and event catalogue stipulated | illustrative | Bounded reader trace reviewed; execution and source assurance separate. |
| GI-PRICING | GI-C06 | late report to revised indication | 1464: updated incurred | compare unchanged and later-age factors | 822 versus 741 per unit | reselect rather than reuse factor blindly | later-age factor hypothetical | illustrative | Bounded reader trace reviewed; execution and source assurance separate. |
| GI-RESERVING | GI-C09, GI-C10 | claim histories to triangles | 1834–1846: paid, case and dated records | 1858: aggregate cohorts and select links | 1.10 first link | 1846: missing cells are unknown | compressed records and sparse cohorts | illustrative | Bounded reader trace reviewed; execution and source assurance separate. |
| GI-RESERVING | GI-C11, GI-C12 | factors and changed process | 1858–1874: development and BF prior | 1884–1886: compare slowdown patterns | 160 versus 280 unpaid | 1886: investigate before release | factors and prior hypothetical | illustrative | Bounded reader trace reviewed; execution and source assurance separate. |
| GI-CAT | GI-C13, GI-C14, GI-C15 | events to treaty and exceedance | 2911–2929: exposure proxy and event years | 2929–2935: apply layer per event | 3051: occurrence 2/5, aggregate 3/5 | 3053: retain zero year | toy catalogue, no calibration | illustrative | Bounded reader trace reviewed; execution and source assurance separate. |
| GI-CAT | GI-C24 | historic claim to recoverable | 4086: treaty and collectability | 4090: schedule separate receipt | cash and receivable differ by date | receivable is not cash | collectability and recognition assumed | illustrative | Bounded reader trace reviewed; execution and source assurance separate. |
| GI-RISK | GI-C17, GI-C18 | stress and report to decision | 4173–4179: stress and updated report | 4181–4183: revise selection and action | 598.21 frozen and 603.764 updated surplus | 4183: pause distribution | no closing reserves or intra-period detail | illustrative | Bounded reader trace reviewed; execution and source assurance separate. |
| GI-AGGREGATE | GI-C25 | count/severity to annual total | 3560: count and severity | compound distribution and moments | mean 400 and conditional 95% quantile 1000 | compare mean and tail | independence and simulation error | illustrative | Bounded reader trace reviewed; execution and source assurance separate. |
| GI-STOCHASTIC | GI-C26, GI-C27 | triangle to uncertainty | 2428–2430: Mack assumptions | 2581–2583: resample, refit, simulate | standard error and modelled distribution | interpret prediction uncertainty | tiny triangle and ODP model assumptions | illustrative | Bounded reader trace reviewed; execution and source assurance separate. |
| GI-CREDIBILITY | GI-C28 | prior and observations to indication | 3667–3671: normal prior and precision | 3678–3682: posterior and comparison | mean 500 and variance 5000 | compare one and four observations | normal support and prior sensitivity | illustrative | Bounded reader trace reviewed; execution and source assurance separate. |
| GI-REINS-PRICE | GI-C29 | event frequency to layer premium | 3815: event frequency and layer | apply per occurrence and load | burning and exposure indications | compare separate bases | terms, calibration and limited data | illustrative | Bounded reader trace reviewed; execution and source assurance separate. |
| GI-CAPITAL-MODEL | GI-C30 | risk components to sensitivity | 4611–4619: risks and dependence | aggregate variance and validation | spread and conditional funding stress | standard deviation is not a quantile | dependence and model assumptions | illustrative | Bounded reader trace reviewed; execution and source assurance separate. |
| GI-RECOVERABLE-ALM | GI-C31 | unpaid to cash decision | 4681–4687: unpaid and recoverable | reconcile and schedule cash | borrowing and repayment | distinguish value from cash | timing and collection assumed | illustrative | Bounded reader trace reviewed; execution and source assurance separate. |

## Historical record of adversarial depth gate

The concept locators below are remapped by exact unchanged-line matches to source passages at `8f3d5b6` from the semantic review at `218a9e0` using the bounded reader reviews recorded later in this audit; this is a mechanical remapping, not a new independent semantic check. Reference-only rows are assessed only to their stated boundaries. The prior matrix remains historical evidence at the end of this audit. Code, rendering and overall readiness are separate.

| route_id | route tier | concept_id | explanation locator | example/action locator | interpretation locator | limitation locator | evidence revision | reviewer | status | finding | scope decision |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GI-PRICING | primary | GI-C01 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:27 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:27 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:27 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewer | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching; execution and whole-document gate separate. |
| GI-PRICING | primary | GI-C02 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:19 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:21 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:21 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:19 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewer | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching; execution and whole-document gate separate. |
| GI-PRICING | primary | GI-C03 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:58 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:58 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:58 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:58 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewer | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching; execution and whole-document gate separate. |
| GI-PRICING | primary | GI-C04 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:779 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:779 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:779 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:779 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewer | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching; execution and whole-document gate separate. |
| GI-PRICING | primary | GI-C05 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:795 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:795 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:795 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:795 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewer | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching; execution and whole-document gate separate. |
| GI-PRICING | primary | GI-C06 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:896 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:896 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:896 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:896 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewer | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching; execution and whole-document gate separate. |
| GI-PRICING | primary | GI-C07 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:900 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:900 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:900 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:900 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewer | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching; execution and whole-document gate separate. |
| GI-PRICING | primary | GI-C08 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1740 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1740 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1740 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1740 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewer | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching; execution and whole-document gate separate. |
| GI-RESERVING | primary | GI-C09 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2142 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2144 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2144 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2142 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-RESERVING | primary | GI-C10 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2154 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2166 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2166 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2176 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-RESERVING | primary | GI-C11 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2166 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2180 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2182 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2182 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-RESERVING | primary | GI-C12 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2272 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2274 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2274 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2274 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-CAT | primary | GI-C13 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3390 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3394 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3394 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3394 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-CAT | primary | GI-C14 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3536 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3536 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3536 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3538 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-CAT | primary | GI-C15 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3408 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3408 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3408 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3414 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-RISK | primary | GI-C16 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4823 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4823 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4823 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4823 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-RISK | primary | GI-C17 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4956 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4958 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4960 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4960 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-RISK | primary | GI-C18 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4840 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4844 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4848 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4848 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-REF | reference-only | GI-C19 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3390 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3390 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3390 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3390 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain reference boundary. |
| GI-PRICING | primary | GI-C20 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:910 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:910 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:910 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:910 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewer | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching; execution and whole-document gate separate. |
| GI-RESERVING | primary | GI-C21 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2310 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2310 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2310 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2310 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-RISK | primary | GI-C22 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5079 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5079 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5085 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5085 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-RISK | primary | GI-C23 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5091 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5093 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5093 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5093 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-CAT | primary | GI-C24 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4858 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4862 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4862 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4858 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-AGGREGATE | primary | GI-C25 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4103 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4103 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4103 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4103 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-STOCHASTIC | primary | GI-C26 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2862 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2862 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2862 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:2864 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-STOCHASTIC | primary | GI-C27 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3033 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3035 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3035 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:3035 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-CREDIBILITY | primary | GI-C28 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4224 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4231 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4231 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4235 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-REINS-PRICE | primary | GI-C29 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4389 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4389 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4389 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:4389 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-CAPITAL-MODEL | primary | GI-C30 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5435 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5435 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5443 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5435 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-RECOVERABLE-ALM | primary | GI-C31 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5508 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5514 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5514 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5508 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain bounded teaching. |
| GI-ENVIRONMENT | reference-only | GI-C32 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5640 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5640 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5640 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5640 | 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 | independent reader reviewers | verified | Unchanged previously reviewed source line carried forward; changed-scope evidence below, execution and render separate. | Retain reference boundary. |
## Validation and decisions (historical)

The content review is complete for the primary teaching routes, with risk-selected rather than exhaustive source assurance. Accessibility examination remains incomplete. Evidence schema and Git-backed checks pass, and the 20 examples were executed as described below. Source boundary judgements, rendered contents and risk-selected PDF sampling are recorded below; these do not constitute an exhaustive visual or accessibility review. The separately assigned source review is reconciled below; remaining release checks remain outstanding. The direct-source FEMA PDF was inaccessible to this reviewer in an earlier bounded review; accessibility is not established by that failure alone.

- Examples executed: 20 manifest examples passed through `just examples general_insurance` outside the restricted sandbox; see current checks below. Historical reports remain separately scoped.
- Stopping rule: initial audit checkpoint only; no approval to publish or merge.

## Revision-triggered second audit

The initial `dd33852` audit identified the missing catastrophe transfer. At `411d6d8` the source, paired examples, mapping, manifest and outputs changed to add the new exercise; the current reviewer re-read the full source and hand-checked the new scenario and its relationship to the original event route. The changed examples were executed with the full manifest as described below; the repaired output was subsequently sampled as recorded under the current structure review. The primary concept readings above are current source judgements, not claims that examples were executed or sources fully verified. The reference-only concept remains not-checked.

## Commands and evidence

From repository root: `python3 -I maintenance/scripts/check/primer_outline_compare.py primer_general_insurance/primer_general_insurance.md primer_general_insurance/primer_general_insurance.html` reported no H2/H3 candidate differences; this is advisory. Python standard-library HTML parsing found the rendered TOC and its headings including both transfer exercises. The 20 manifest examples were run as described below; no render was run by this reviewer. `just primer-audit primer_general_insurance` failed before later checks: restricted sandbox could not create the just temporary directory; the outside-sandbox retry reached the evidence checker, which failed because `primer_general_insurance/primer_general_insurance.brief.md` does not exist. At that historical revision the tracked brief was under maintenance/docs/plans. No later recipe stages ran during that attempt; the later isolated successful run is recorded below. Earlier reported checks are historical and require separate revision-bound evidence.

## Reader-scale section and boundary dispositions

| Section and reader task | Reasoning and application | Boundary and disposition |
|---|---|---|
| Orientation, 3–11 | Coverage triggers distinguish the promise and introduce the three decisions. | Retain before exposure at 13–33: the latter supplies denominators and dates, a different prerequisite. |
| Policies and records, 13–33 | Partial exposure and C2 timeline connect cover to cohort membership and reporting. | Retain before frequency at 35–39: a common denominator is needed for the latter. |
| Frequency and severity, 35–39 | The cohort identity and cautions distinguish reported from ultimate frequency. | Retain as a short transition before pricing at 41–55: its arithmetic gives the case's loss per exposure; merging is plausible but would make that denominator harder to locate. |
| Future indication, 41–302 | Historical catastrophe replacement, loads, on-levelling, revisions and credibility carry the calculation to a conditional price. | Retain before the distinct past-claims question at 304–352. Inline complete language examples are explicitly required; their placement separates the early bridge from later ledger discussion, so visual navigation merits review. |
| Unpaid claims, 304–687 | Claims histories produce paid/incurred triangles, factor and BF comparison, and reporting-process sensitivity. | Retain before catastrophe at 689–715: the former concerns historical cohorts, the latter prospective event aggregation. |
| Catastrophe, 689–931 | Stipulated inputs produce annual losses, occurrence layers, exceedance steps, and omitted-peril correction. | Retain before financial decisions at 933–976: annual event losses are inputs, not management cash or statutory capital. |
| Financial decisions, 933–1393 | Recoverability, dates, stress, control cycle and liquidity explain decisions and limitations. | Retain before synthesis at 1395–1454: the latter tests applying the prior operations to new inputs. |
| Synthesis, 1395–1500 | Separate portfolios exercise price/unpaid and occurrence/aggregate/treaty transfer, with explicit corrections and limits. | Retain before reading references at 1501–1507: practice requires an answer while the reference section supplies next sources. |
| Further reading, 1501–1507 | Sources point beyond the simplified case and distinguish the jurisdictional boundary. | Retain as a short reference destination. Specialist-boundary unfamiliar-case transfer remains not-checked under GI-C19. |

These source-based dispositions are supplemented by the rendered contents and sampled PDF inspection in the current structure review. Interactive navigation checks remain advisory for this change; the PDF is untagged and no tagged-PDF or PDF/UA claim is made. See the policy assessment below.

## Additional current checks

`just examples general_insurance` from the repository root initially failed in the restricted sandbox because Podman could not chmod its runtime directory. The same command succeeded outside the sandbox (exit 0) against the current working tree, using pinned offline Python 3.12.15 and R 4.5.3 containers. The manifest contains 20 example IDs. The captured tool response was truncated, so individual middle PASS lines were not all retained in this audit; the runner's overall success is recorded, not a separately reviewed log for each output. `just --justfile primer_general_insurance/Justfile sync-check` passed and maps reader fences to scripts. Passing scripts confirms the stated assertions and mapping, not the actuarial assumptions or teaching quality.

Historical at the earlier paths and checker revision: the evidence checker rejected uppercase stable IDs, brief metadata and incomplete audit fields. Checker commit `892c4cf` accepts the stable IDs and `43924ff` moved the evidence files and reconciled metadata. At `43924ff`, `just check-primer-evidence primer_general_insurance/primer_general_insurance.brief.md primer_general_insurance/primer_general_insurance.audit.md` passed. This mechanical check does not approve the reader-facing explanations.

## Risk-selected source and locator sampling

The following checks are samples, not a complete citation audit. A separate independent source reviewer is assessing the outstanding claims; its findings must be incorporated with their exact provenance before changing source assurance status. On 16 December 2026, an independent web read of [NIST's Wilson interval page](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm) confirmed the score-interval construction used at source 790 and the formula implemented in the model-risk examples. An independent web read of [HMRC GIM2130](https://www.gov.uk/hmrc-internal-manuals/general-insurance-manual/gim2130) confirmed the unexpired-risk comparison described at source 986 on the stated simplified basis. The [Bank of England insurance data report](https://www.bankofengland.co.uk/statistics/insurance-aggregate-data-report) identifies SCR coverage using eligible own funds and provides separate balance-sheet statistics, supporting the narrow comparison at source 939. These checks do not establish the currency or application of all jurisdictional rules.

The FEMA PDF linked at source 792 could not be opened by this reviewer's web tool. Earlier source work reported indexed primary text, but that is not an independent full-text re-open. Verify an accessible copy and relevant claim before release. Other source claims and current professional standards were incompletely checked in this reviewer’s sample. The later independently assigned source review is recorded below; neither sample establishes every current legal application.

For semantic locator sampling, the reviewer inspected source 13–21 for the exposure and ultimate bridge, 322–338 for triangle factors and BF interpretation, 705–715 and 1448–1454 for treaty and unfamiliar event-year feedback, and 960–976 for the management scenario. These passages contain the operations and boundaries claimed above. All 24 concept-row locator targets were inspected against their current source lines; several initially blank or mismatched targets were corrected in this working audit. GI-C19 remains reference-only and not-checked. Locator inspection does not establish source accuracy or replace route review.

The earlier evidence-checker attempts above used historical planning paths and checker versions. The brief and audit were subsequently moved to their conventional primer paths; those failures remain historical evidence.

## Historical record of release readiness checklist

- Content gate: **pass** — bounded primary teaching independently reviewed.
- Structural gate: **pass** — current source and rendered contents independently reviewed within stated scope.
- Release readiness: **ready** — the owner approved the existing draft and authorised its PR, merge and closure; the final checkpoint and limitations are recorded below.

- Historical content gate: **pass** — independently reviewed primary concepts and bounded foundational reader journey at `7117329`; scope limits apply.
- Historical structural gate: **pass** — independent review of current source boundaries, rendered contents and sampled opening, within the scope recorded below.
- Historical release readiness: **not-ready** — user review and eventual PR-head checks remain outstanding.

| Gate | Decision | Evidence or limitation |
|---|---|---|
| Brief and audit binding | checked | Evidence schema and Git-backed audit checks pass; source bound to 411d6d8. |
| Route and concept teaching | reviewed | Primary concept locators and reader paths above; GI-C19 remains reference-only not-checked. |
| Structure | pass | Source boundaries and child hierarchy compared; HTML TOC and representative PDF opening, tables and code inspected. Accessibility remains a separate gate. |
| Examples | checked | 20 manifest examples and fence correspondence passed at the current source, subject to the captured-output limitation above. |
| Rendered outputs and accessibility | assessed with limitations | The overlap is resolved in sampled pages. PDF is untagged with no PDF/UA claim; advisory interactive checks were not performed. Required baseline and sampled visual evidence are recorded below. |
| Sources | sampled with limitations | Selected claims were independently checked; direct access limitations and the checked alternative are recorded below. No complete legal or professional application is claimed. |
| Links and final CI | not-checked | Current scoped link checks and final-head CI not established here. |
| Revision review | not-ready | Any subsequent change requires affected evidence and output re-review. |

- Historical content gate at a5b1557: **pass** — all primary teaching rows, transitions and reader paths are reviewed at a5b1557; retained source and numerical evidence is recorded below. This is not a professional actuarial opinion or complete legal verification.
- Historical structural gate at a5b1557: **pass** — all source top-level boundaries and child purposes were compared, and HTML contents and representative PDF pages were inspected. This is not an accessibility or exhaustive visual pass.
- Historical release readiness at a5b1557: **not-ready** — the user requires review of the final draft before PR creation and merge, and required CI on the eventual final PR head is not yet established. Source-access and accessibility limitations are recorded below; they are not automatically treated as failed required checks.

## Historical rendered-output finding at 411d6d8

At committed source/output revision `411d6d8037d142d74e562230e16ca1e7f299ef42`, the reviewer rasterised the committed PDF with `pdftoppm -f N -l N -scale-to 1200 -png -singlefile primer_general_insurance/primer_general_insurance.pdf /tmp/gi-pN` for pages 1, 17, 18, 53, 54 and 55 and visually inspected each. Pages 1 and 17–18 were legible in this sample, including the triangle continuation. Pages 53–55 show repeated collisions at prose-to-code or code-to-code transitions: page 53 overlaps the introductory prose and first Python comment, and the R introduction and first R comment; page 54 overlaps the exercise's introductory sentence and first Python comment; page 55 overlaps the last Python output statement and first R comment. This impaired reading both the explanation and code and was a blocking defect at that revision. Subsequent repair and widened sampling are recorded below. This is a sample, not a full visual audit.

`pdfinfo primer_general_insurance/primer_general_insurance.pdf` reported 55 pages and `Tagged: no`. PDF tagging is absent; interactive HTML accessibility has not been tested. Source/TOC and comparator checks do not substitute for either. The release owner must repair the overlap through the proper pinned render workflow, inspect the affected sections and representative output at the new revision, assess tagging and interactive accessibility, and repeat affected source/output audit evidence. The content owner must also complete outstanding source verification; the release owner must run required checks and CI on the exact final PR head. No merge or publication is authorised by this audit.

After the move and checker fix, `just check-primer-evidence primer_general_insurance/primer_general_insurance.brief.md primer_general_insurance/primer_general_insurance.audit.md` and `python3 -I maintenance/scripts/check/primer_audit.py --repo-root . --project primer_general_insurance` passed on the working audit. These checks do not establish visual quality, accessibility or source correctness. The earlier failed commands recorded above are historical. At that historical checkpoint the full `just primer-audit primer_general_insurance` was not rerun immediately after discovering the blocking PDF defect: it would rebuild outputs outside this reviewer's write ownership, and a clean mechanical result could not resolve the observed overlap. The subsequent isolated full run and its exact result are recorded below.

## Revision review: PDF spacing repair at `a2637a5`

The source remains `411d6d8037d142d74e562230e16ca1e7f299ef42`; commit `a2637a517b4a8861b000a8f470e65d9ca9ff3d29` changes the primer Justfile, adds `code-spacing.latex` and rebuilds the PDF. The reader-facing text and concept locators above are unchanged, so their source judgements are retained at the original source revision. The PDF and layout are newly reviewed: the project header adds spacing before and after the shared `Shaded` environment. No claim is made about unrelated primers.

The reviewer rasterised the committed 56-page PDF at 1,100 pixels with `pdftoppm -f N -l N -scale-to 1100 -png -singlefile primer_general_insurance/primer_general_insurance.pdf /tmp/gi-repair-N` for N = 8, 9, 23, 24, 48, 49, 53, 54, 55 and 56, then visually inspected those images. The previously affected transfer and event-year material now spans pages 53–56: the prose/code and adjacent-language collisions are no longer visible in this sample, and the neighbouring page breaks are readable. The earlier overlap finding is resolved for sampled locations. The other sampled code boundaries and continuations showed no overlap. This is risk-selected sampling, not an exhaustive 56-page assessment. `pdfinfo` still reports `Tagged: no`; interactive HTML accessibility has not been tested.

A full audit was run from an isolated checkout at `/tmp/gi-audit-a2637a5`, with HEAD `a2637a517b4a8861b000a8f470e65d9ca9ff3d29`, preserving shared working-tree outputs. The initial `just primer-audit primer_general_insurance` exited 1 at freshness: the shared clone used Git alternates, which the direct-object freshness reader did not follow. Its evidence checks, 20 examples, build and generated render-QA report had completed; later lint and link steps had not run. After correcting that checkout-specific limitation, `FRESH_GIT_COMMON_DIR=/home/mcooney/workspace/ai_assisted_research/.git just primer-audit primer_general_insurance` exited 0 in the isolated checkout. The log `/tmp/gi-audit-a2637a5-retry.log` records evidence and Git-backed checks, examples, pinned build, render QA, 33-pair freshness, Markdown lint and offline HTML link checks. These mechanical and generated checks do not replace source attribution, visual or accessibility review.

The isolated rebuild PDF is not byte-identical to the committed PDF: SHA-256 `8de30f0976b015e7a7d65612580f6641ac7d943576c31e57ae0e15f7d8332fb4` versus committed `b7ad99b2fc8f1ec9f11bdb9b60479ea0258bf240ec9c5ae43f3d2f443a803f94`. The build completed but byte-level reproducibility is not established; visual evidence above refers to the committed PDF, while the audit recipe's generated report refers to the isolated rebuild. Determine the source of drift or establish an appropriate content-level reconciliation before claiming byte identity. No shared source or published output was modified by the isolated run.

At this historical repair checkpoint the content gate was **fail**, structure was **not-checked**, and release was **not-ready**. The later structure and source reviews supersede those historical decisions; the untagged PDF, unperformed advisory interactive checks and source-access limits remain recorded; final-head CI remains outstanding. This revision review is limited to the changed build configuration and risk-selected rendered pages; it is not actuarial sign-off.

## Current structure review at `978a6a2`

The current source remains `411d6d8037d142d74e562230e16ca1e7f299ef42`; the current PDF is the `a2637a5` repair, with no later source or output changes through `978a6a2`. The complete source was read in the non-overlapping ranges recorded above. The reviewer compared every H2 boundary and child purpose in the outline table, read the HTML TOC, and ran `python3 -I maintenance/scripts/check/primer_outline_compare.py primer_general_insurance/primer_general_insurance.md primer_general_insurance/primer_general_insurance.html` from the repository root: no H2/H3 candidate differences or ambiguities. This comparator is advisory and does not decide the structure.

For this review the committed PDF was rasterised using `pdftoppm -f N -l N -scale-to 1000 -png -singlefile primer_general_insurance/primer_general_insurance.pdf /tmp/gi-structure-N` for N = 1, 2, 3, 6, 8, 9, 17, 18, 19, 29, 30, 31, 53, 54, 55 and 56 and visually inspected. Pages 1–2 show both halves of the contents and the opening; 2–3 show the orientation continuing into policies. The paid triangle continues from 18 to 19 with its column headings repeated; the exceedance table continues 30–31 with headings repeated. Sampled code boundaries 8–9 and transfer pages 53–56 have no previously observed overlap. No page-by-page visual pass or interactive accessibility test was performed. PDF tagging remains absent. These are recorded limitations, not automatic failures of the ordinary-content accessibility route; they do not affect the source hierarchy judgement.

The structural gate is **pass** for the reviewed source and sampled output: all top-level boundaries were compared with plausible grouping alternatives where material, no required structural defect is identified, and the repaired rendered contents agree with the source. This does not certify external sources, PDF tagging, interactive navigation, full-page visual quality or final-head CI. The independently assigned source review was subsequently reconciled below; the content gate is **pass** and release remains **not-ready**.

## Independent source-review reconciliation

A separate independent reviewer (`sync_design`) examined selected primary-source claims on 16 December 2026 against source revision `411d6d8037d142d74e562230e16ca1e7f299ef42`. This is a risk-selected check, not an exhaustive audit of every uncited statement, current legal application or actuarial suitability. The reviewer reported no material mismatch in the selected claims:

- NAIC [medical malpractice overview](https://content.naic.org/insurance-topics/medical-malpractice-insurance), two policy types, for source line 11; CAS [McClenahan chapter 3](https://www.casact.org/sites/default/files/2021-10/syllabus_ch3.pdf), printed pages 94–98, for on-levelling at line 53.
- US [ASOP 25](https://www.actuarialstandardsboard.org/wp-content/uploads/2014/02/asop025_174.pdf), 2013 sections 3.2–3.5, for credibility at lines 175 and 183; [ASOP 43](https://www.actuarialstandardsboard.org/asops/propertycasualty-unpaid-claim-estimates/), sections 1.1–1.2, for unpaid-estimate purpose at line 310; CAS [Friedland](https://www.casact.org/sites/default/files/database/studynotes_friedland_estimating.pdf), 2010 version 3 chapter 9, PDF page 159, for BF at line 336.
- NAIC [catastrophe models overview](https://content.naic.org/cipr_topics/topic_catastrophe_models.htm), model basics, for line 691; CAS [2021 clarification](https://www.casact.org/sites/default/files/2021-05/8_Grossi_Kunreuther_Errata_2021.pdf), section 1 page 1, for occurrence and aggregate measures at line 713.
- IFRS Foundation [key terms](https://www.ifrs.org/supporting-implementation/supporting-materials-by-ifrs-standards/ifrs-17/key-terms/) and [2018 model overview](https://www.ifrs.org/content/dam/ifrs/project/insurance-contracts/ifrs-standard/ifrs-17-accounting-model-a3-jan-2018.pdf) for line 937; [APRA GPS 110](https://www.apra.gov.au/standards/gps-110), in-force 2023 summary and aggregation, for line 939; NAIC [reinsurance overview](https://content.naic.org/insurance-topics/reinsurance) for line 954; PRA [2026 stress exercise](https://www.bankofengland.co.uk/prudential-regulation/publication/2026/november/dygist-2026), executive summary, for line 1506.
- FEMA's [6 September 2017 Louisiana notice](https://www.fema.gov/print/pdf/node/314605#page=2), indexed original PDF pages 1–2, supports the advances, initial proof-of-loss and final-settlement deductions described at lines 792 and 1507. Direct unfragmented opening failed intermittently. The reviewer inspected retrieved indexed PDF text, not an uninterrupted direct download.

The CAS [earned-premium adjustment abstract](https://www.casact.org/abstract/generalized-earned-premium-rate-adjustment-factors) at line 55 remained inaccessible directly. Only an indexed excerpt was available; the reviewer did **not** inspect the full article. The separately inspected McClenahan chapter supports the general on-level mechanism, but is not evidence that the inaccessible paper itself was read. Verify the direct source or replace the attribution when preparing release. A separate local reviewer independently checked NIST, HMRC and Bank of England examples as recorded above.

The integrated reader judgement at this checkpoint is that the four primary routes teach their stated operations, interpret conditional outputs and identify material boundaries, including the revised unfamiliar event-year exercise. The content gate is **pass** at source `411d6d8`; source-check limitations and specialist or legal advice remain explicit. This is not release approval: the structure pass concerns source hierarchy and sampled output. Release remains **not-ready** because release has not been separately authorised and final-head required checks and CI are not established. Source-access and accessibility limitations remain recorded without treating unperformed advisory checks as passed or as automatic blockers.

## Accessibility and reproducibility policy reassessment at `de66f8c`

The applicable policy is `maintenance/docs/publication-accessibility.md`, reviewed on 16 December 2026. The changes here add and reorganise ordinary content using existing HTML navigation, controls and heading/ARIA rendering; the primer-local PDF header changes code-block spacing, not tagging or reading-order behaviour. No changed navigation mechanism, interactive control or heading/ARIA assignment was identified. Accordingly keyboard, no-JavaScript, accessibility-tree and screen-reader interaction checks are **advisory** for this change. They were not performed and are not represented as passed. No known interaction regression is accepted by that classification. Required baseline build, offline links, metadata/freshness and selected raster inspection are recorded above; final-head CI remains unestablished.

`pdfinfo` reports both committed and isolated rebuilt PDFs are 56 pages and `Tagged: no`. This print-oriented PDF is untagged; no tagged reading-order or PDF/UA claim is made. Since neither tagging/reading order nor such a claim was changed, the policy does not require a specialist tag-tree test for this change. This limitation must accompany release evidence.

Independent comparison from the repository root used `pdftotext -layout` on the committed and isolated rebuilt PDFs followed by `cmp -s` on the two extracted text files; the comparison returned 0. `pdfinfo` reported creation times 23:18:00 and 23:21:01 UTC respectively, on 16 December 2026, and the same page count. The distinct SHA-256 digests are retained above. Equal extracted layout text and page count support a limited content-level comparison; different metadata timestamps are observed, but this does not prove they are the only byte differences or establish byte-identical reproducibility. The committed PDF, rather than only the isolated rebuild, received the recorded visual inspection.

The independently inspected source sample supports the stated core methods. The FEMA notice was available to the independent source reviewer as indexed primary PDF text despite intermittent direct opening; the CAS earned-premium article was not directly accessible, and only its indexed excerpt was inspected. The separately inspected McClenahan chapter supports the general on-level mechanism. This remains a clearly disclosed attribution/access limitation, not evidence that the full inaccessible article was read or an automatic content failure. No exhaustive current legal or professional applicability is claimed.

Commit `de66f8c` marks the generated README entry as incomplete. This does not itself authorise publication. User authorisation for release and the required checks on the final PR head remain separate and unestablished, so release readiness remains **not-ready**.

## Scoped revision review: opening status at `0251257`

Compared source revisions `411d6d8037d142d74e562230e16ca1e7f299ef42` and `0251257290c8679082858377a024c5e3bdfd4041`: the only source text change is line 7. It replaces the stale first-instalment description with an explicitly incomplete-draft status, names the implemented teaching areas, notes independent review, and keeps release and final approval outstanding. This does not claim release readiness or professional qualification. The surrounding orientation, policy trigger and exposure transition at lines 3–33 were re-read; the revised status accurately separates the completed bounded review from publication approval.

The brief, case and source checkpoint were updated in `b14c5db`; the reviewed source remains `0251257`. A script compared the exact text at all 96 concept-row locator references (58 distinct source lines) between the two revisions: none changed. The previous row-by-row semantic inspection, case transitions and risk-selected source/numerical review therefore remain applicable to those unchanged passages; the 24 rows above are rebound to the new source revision on that basis, not by metadata alone. Prior source-check dates and limitations remain unchanged. The new status paragraph and its adjacent transitions are newly reviewed; no source claim about a new actuarial calculation was introduced.

The current HTML/PDF were regenerated with the status change. `python3 -I maintenance/scripts/check/primer_outline_compare.py primer_general_insurance/primer_general_insurance.md primer_general_insurance/primer_general_insurance.html` reported no H2/H3 candidate differences or ambiguities. The reviewer rasterised the committed PDF at 1,100 pixels using `pdftoppm -f N -l N -scale-to 1100 -png -singlefile primer_general_insurance/primer_general_insurance.pdf /tmp/gi-final-N` for N = 1, 2 and 3. The two-page contents, updated status paragraph and continuation into the exposure section were readable without visible overlap. `pdfinfo` reports 56 pages and `Tagged: no`. The earlier code and table samples remain evidence for the prior output revision, not an exhaustive visual pass over the regenerated PDF; pagination-sensitive pages outside this opening sample need separately recorded verification if release policy or subsequent changes require it.

Content and structural gates remain **pass** for the re-reviewed scope. Release remains **not-ready**: release is not separately authorised and final-head required checks/CI have not been established. The untagged PDF, unperformed advisory interactive checks, source-access limits and previously observed isolated PDF byte drift retain the qualifications recorded above. This scoped re-audit does not assert professional actuarial approval or complete accessibility conformance.

Scoped checks after the rebind, from the repository root: `just --justfile primer_general_insurance/Justfile sync-check` passed; `just check-primer-evidence primer_general_insurance/primer_general_insurance.brief.md primer_general_insurance/primer_general_insurance.audit.md` passed; `python3 -I maintenance/scripts/check/primer_audit.py --repo-root . --project primer_general_insurance` passed with source SHA-256 `494c589232e85c73e6f001ff1749f7dab8d6cd1adb6f25ee440cecbf9519e430`; and `git diff --check` passed. A direct HTML text check found the new incomplete-draft wording and no old first-instalment phrase. These are scoped checks, not a new final-head CI or complete render/accessibility run.

## Scoped revision review: publication source `a5b1557`

The user requires review of the final draft before PR creation and merge. The source change from `0251257290c8679082858377a024c5e3bdfd4041` to `a5b1557178e63f1d38bf54b6cd4a3c456428b10c` is confined to line 7: it removes the incomplete-draft and pending-approval status while retaining the synthetic-case, uncalibrated catastrophe, professional-advice and qualification boundaries. The opening and adjacent route at 3–33 were independently reviewed. The publication README registry and generated rows were updated at `133b927`, and the brief, case and source checkpoint were updated at `5959ca2`; final release checks and CI are still separate from this content judgement.

A source comparison checked all 96 concept-row locator references (58 distinct lines): none of those target lines changed. The previous semantic locator inspection, reader-route judgement and risk-selected source/numerical review remain applicable to unchanged passages. The 24 rows above are rebound to `a5b1557` on that reviewed basis; historical review provenance remains in the preceding entries. The source remains 1,507 lines. The publication paragraph and its adjacent transitions are newly reviewed.

The advisory source/HTML comparator found no H2/H3 candidate differences or ambiguities. The reviewer rasterised the committed PDF at 1,100 pixels using `pdftoppm -f N -l N -scale-to 1100 -png -singlefile primer_general_insurance/primer_general_insurance.pdf /tmp/gi-publication-N` for N = 1, 2 and 3. Both contents pages, the publication paragraph and its continuation into policy/exposure were readable without visible overlap. `pdfinfo` reports 56 pages and `Tagged: no`. This opening sample is not a full visual or accessibility review; the earlier repaired code-boundary samples belong to the preceding output revision.

Content and structural gates remain **pass** on the scoped re-review. Release readiness remains **not-ready** pending user review of the final draft and required checks and CI on the eventual final PR head. Final-draft user review is pending; this audit does not authorise PR creation or merge. The untagged PDF, unperformed advisory interactive checks, source-access limits and previously observed isolated PDF byte differences retain the qualifications above.


### Publication-revision validation

From the repository root at working revision `5959ca211db7bf221e6450d2e8714ef5997d5ab4`, `python3 -I maintenance/scripts/check/primer_audit.py --repo-root . --project primer_general_insurance`, `just check-primer-evidence primer_general_insurance/primer_general_insurance.brief.md primer_general_insurance/primer_general_insurance.audit.md`, and `git diff --check` passed. The source SHA-256 reported by the Git-backed checker was `aae61bb26d18b2f6bfd2faa16c36f1281c140148f88010505abb52db96f2823a`. The HTML text extracted by a standard-library parser includes the new publication paragraph and excludes the old incomplete-draft sentence.

The full `just primer-audit primer_general_insurance` was executed in the non-shared isolated checkout `/tmp/gi-release-audit-5959ca2`, at HEAD `5959ca211db7bf221e6450d2e8714ef5997d5ab4`, with the current working audit copied into that checkout before execution. It exited 0; `/tmp/gi-release-audit-5959ca2.log` records 20 passing examples, evidence and Git-backed checks, pinned render, render QA, freshness, Markdown lint and offline HTML link checks. Its rebuilt PDF SHA-256 was `e826c56ff4c1e960ffbbcf68927b1c64359d69f0c437b8176007ff8fe433df7c`, versus committed PDF `cfaa12213355f7381565282c1bd951aa3104c31dba9bccf34b383d91b913e8ee`; `pdftotext -layout` outputs compared equal using `cmp -s` (exit 0). This is a limited text comparison, not a byte-identity claim. The shared checkout's source and outputs were not changed by the isolated run.

`just readme-check` initially failed in the restricted sandbox because Podman could not modify its runtime directory; the same command outside the sandbox passed and reported `README is up to date`. This validates the generated registration, not its final CI. User review of the final draft is pending before PR creation and merge; required CI on the eventual final PR head is still unestablished, so release readiness remains **not-ready** at this checkpoint.

## Independent reader-depth re-audit, 17 December 2026 (historical; content pass superseded)

- Source: `b125cc644278b6fe0556fe37b4bb25e001c8ad75`; brief and checkpoint: `401e45fe40423308b5e19f80121c1343763739e3`. Reviewer: Codex independent reviewer. The source is the version committed at the first revision; the checkpoint changes the brief. Full source read coverage is recorded under Outline above. Existing a5b1557 findings and gates elsewhere are historical.
- Reader contract: a technically literate non-actuary, with no actuarial or calculus prerequisite, should be able to follow a substantial standalone account of the principal decisions and their limits. The brief's expanded dependency-led outline at 302–311 is consistent with that promise; the synthetic examples do not provide a filing manual, physical hazard model or professional qualification. The user explicitly challenged the earlier pass as inadequate evidence of breadth, so this judgement is not inferred from a complete matrix or a word count.
- Whole-reader judgement: the revised document now develops a connected teaching account, with a policy and dated cohort feeding conditional prices and unpaid claims, event and treaty operations, and a distinct cash decision. It supplies explicit reasoning, counterexamples and feedback using unfamiliar inputs. The later additions address material weaknesses identified after the earlier audit. On the bounded intended scope, I am willing for the user to review it as a substantial standalone primer; the presentation remains dense, and realistic professional selections, fitting and local legal application still require further evidence. This is a reader-depth judgement, not actuarial sign-off.

### Expanded route and transfer evidence

All transitions below are **illustrative**: the reviewer traced the printed operations and checked selected arithmetic; that label does not claim independent execution of every embedded programme. Inputs, intermediate results, interpretations and limits are at the cited source lines.

| Route | Current teaching path, application and limits | Disposition |
|---|---|---|
| GI-PRICING | Policies and exposure 13–45; frequency/severity 47–51; ordinary/cat replacement and rate 53–67; mix 69–81; dated C2 and revised factor 179–193; uncertainty, distribution and credibility 195–211. The apparent-improvement counterexample 73 makes a fall from 260 to 140 a mix shift and directs investigation before action. The case uses stipulated cost trend, catalogue and credibility weight. | Retain. A reader can reconcile compatible time and exposure bases and challenge a premature rate conclusion. |
| GI-RESERVING | Paid/case/IBNR 330–336; matched triangles and links 338–358; BF prior 360–364; changed process and selected sensitivity 366–376; paid/incurred disagreement and practical diagnosis 378–390; expenses and recoveries 392–394. Estimates and selected patterns are not calibrated bounds. | Retain. The reader can reproduce an ultimate and unpaid estimate, compare methods and understand why selection needs independent evidence. |
| GI-CAT | Exposure proxy and annual event years 807–821; event layer 823–827; location/policy terms and capped recovery 829–835; OEP/AEP steps 837–878; missing peril 880–918; model checks 920–926; price/stress handoff 928–934. Financial terms and exposure assumptions precede treaty aggregation; the catalogue is not a calibrated model. | Retain. Annual-total treaty application and omission of a peril are explicit failures and corrections. |
| GI-RISK | Purpose and basis 1067–1082; allocation and timing 1084–1092; stress and updated C2 decision 1094–1110; valuation and liquidity 1112–1126; combined maturity, delayed recovery, threshold, funding authority and contingency 1128–1138; control cycle 1140–1152. Values and management limits are synthetic and are not IFRS or capital results. | Retain. The previously missing combined timing example now traces the actual funding decision. |
| GI-REF | Annotated reading 1809–1815 names further specialist sources and their limits. Specialist fitting remains reference-only. | Retain reference-only. |

The unfamiliar integrated book at 1647–1659 supplies different exposure, claims, rate, event and cash inputs. It obtains 120 ultimate, 60 unpaid, 84 trended ordinary, 100 future gross loss and rate 666.67; contrasts annual treaty application with the correct 10 recovery; and derives a 30 facility which cannot all be repaid at the 20 floor. The claim that the historical 20 receivable differs from future catalogue recoveries prevents the previously missing historical/future handoff. The prospective mean is deliberately independent of the tiny catalogue. These questions require selection of the operation and supply intermediate feedback; the answers do not establish model suitability or facility availability.

### Current outline and boundaries

The opening 3–11 motivates contract, pricing, reserving and capital; exposure 13–45 constructs the basis. Frequency 47–51 is a brief bridge rather than an independent model; combining it with pricing is plausible, but its explicit denominator landmark helps a novice return to the prerequisite. Pricing 53–328 applies the basis to future cover; reserving 330–805 instead addresses obligations from past cover, so merging them would blur the time distinction. Catastrophe 807–1065 changes from claim cohorts to shared events and treaty aggregation; financial decisions 1067–1540 then uses those results for reporting, stress and cash, a distinct decision. Synthesis 1541–1807 supplies different inputs and worked errors after the methods; Further Reading 1809–1815 marks the boundary to specialist sources. Each boundary is retained for its reader task, not because of a heading quota. The major sections each have a worked spine and a limitation, as traced above.

Inline paired programmes remain lengthy and can interrupt non-programmers. Source 85 and 396 now provide explicit narrative-forward links across the pricing and reserving blocks; rendered contents names the main subsequent sections. A consolidated appendix could improve linear reading but would change the proximity of the required inline examples. Retain the current structure as a non-blocking compromise; recommend a reader test of navigation rather than claiming the links prove usability. The opening and contents were visually inspected in committed PDF pages 1–2 and code pages 59 and 68; no clipping or overlap was observed in those samples. This is not a complete PDF-page or accessibility inspection. `pdfinfo` reports 70 pages and `Tagged: no`; no PDF/UA claim is made. Interactive keyboard, no-JavaScript and assistive-technology checks are advisory under the publication accessibility policy for this change and were not performed here.

`python3 -I maintenance/scripts/check/primer_outline_compare.py primer_general_insurance/primer_general_insurance.md primer_general_insurance/primer_general_insurance.html` reported no H2/H3 candidate differences. The comparator is advisory and does not establish semantic structure or accessibility. Visual inspection used `pdftoppm -f N -l N -scale-to 1000 -png -singlefile primer_general_insurance/primer_general_insurance.pdf /tmp/gi-audit-N` for N=2, 59 and 68, plus the same command with N=1 and output `/tmp/gi-audit-opening`.

### Changed evidence, gates and remaining work

The initial expansion and subsequent correction changed prose, examples, manifest-selected scripts, rendered HTML and PDF relative to a5b1557. The earlier 96 depth-matrix locator references were mapped by unchanged-line comparison and checked against the current contiguous source read; the current route and section evidence above is new review, not merely metadata rebinding. Earlier primary-source sampling is bounded to the claims and revisions recorded under Independent source-review reconciliation above; it is not exhaustive legal review. Newly added sources and independent numerical review remain subject to the current review evidence below. Pinned examples and full audit recipe must be separately recorded at this revision; historical successful runs do not establish current success.

- Historical content gate: **pass** for the independently read primary teaching routes and current reader-scale outcome, subject to risk-selected external-source and numerical qualifications recorded here; no actuarial suitability or jurisdiction-wide legal review is claimed.
- Historical structural gate: **pass** for the source boundaries, current contents comparison and sampled render, with non-blocking navigation limitation above.
- Historical release readiness: **not-ready** pending the user's review of the final draft and required checks on any eventual PR head. No push, PR or merge is authorised by this audit.

Current recipe run: from isolated checkout `/tmp/gi-audit-b125-20261217`, `XDG_RUNTIME_DIR=/tmp TMPDIR=/tmp FRESH_GIT_COMMON_DIR=/home/mcooney/workspace/ai_assisted_research/.git just primer-audit primer_general_insurance` passed on 17 December 2026 outside the sandbox: evidence schema and Git-backed source check, 24 pinned Python/R examples, code correspondence, container HTML/PDF build, render QA, freshness (33 pairs), Markdown lint and scoped offline HTML link check. The initial sandbox run reached and passed both evidence checks but could not access Podman's `/run/user/1000/libpod/tmp/alive.lck`; the isolated retry used the existing permitted runtime. This is not online link verification or actuarial validation. The rebuilt HTML SHA-256 matched the committed HTML (`8f3bfe86c84be16f93b199ba331bb30c69d5d59b79617140afec0f78b07e9558`); committed and rebuilt PDFs differed in bytes (`835ee3b5…` versus `299f9dea…`), while `pdftotext -layout` output compared equal. The committed PDF, rather than only the isolated rebuild, was visually sampled above; byte identity is not claimed.

Independent numerical sample reported by `sync_design`: at `788d91d`, hand re-derived the two-location insured losses 100/100, treaty recovery 100 and annual cap 150; residuals −2, 0, 2 and absolute sum 4; cash/receivable sequence; and integrated event transfer. At `b125cc6`, checked the reversed mix 260 to 140 (73), combined stress unfunded `[100,20,45,85,105]` and funded `[100,30,45,85,105]`, with 10 repaid and receivable 60→20→0 (1134–1136), and independent transfer liquidity 50−60, 30 borrowing, 40 after receipt and 10 after full repayment against the 20 floor (1653–1659). The reviewer reported `python3 primer_general_insurance/examples/risk_depth.py`, `python3 primer_general_insurance/examples/operating_depth.py` and `python3 primer_general_insurance/examples/sync_check.py` passing at b125cc6; R was statically compared in that independent sample. The separate pinned recipe above executed both languages. This bounded numerical review did not independently verify sources or the whole document. Earlier source sampling is recorded separately under Independent source-review reconciliation; it is selected claim support, not exhaustive current professional, actuarial or legal validation.

After recording the run and independent sample, the updated audit was copied to the isolated checkout and `python3 -I maintenance/scripts/check/primer_evidence.py primer_general_insurance/primer_general_insurance.brief.md primer_general_insurance/primer_general_insurance.audit.md` and `python3 -I maintenance/scripts/check/primer_audit.py --repo-root /tmp/gi-audit-b125-20261217 --project primer_general_insurance` both passed. `git diff --check` passed in the shared checkout. The full recipe preceded these evidence-only additions; no source, example or output changed afterwards.

## Scoped re-audit: language tabs at `c10baa3` (historical content pass superseded)

On 17 December 2026 the independent reviewer manually applied the updated `primer-audit` and `primer-render-qa` skills from `e999cdb`; this records manual application, not evidence of native skill activation. Source is `c10baa399be2caad110ddc28cfaca41448e3e4d4`, with brief/case/source checkpoint `58ca8ea9efe9e865afb1e8e3455da6ef2a268f4f`. The complete contiguous source read above covers the current 1,867-line revision; the prior complete read covers `b125cc6`. All changed source passages were reviewed against that revision. They add explicit labels, move the R introduction above each affected pair and add a LaTeX page break at 1793–1795, without changing programme bodies or teaching calculations. The prior 96 concept-row references were mapped to identical current source lines and rebound; the corresponding earlier semantic and reader-depth review is retained, not represented as a new independent full-document review.

The earlier audit's non-blocking code-placement conclusion was wrong: it failed to apply Style Guide M9 to the actual HTML. At `b125cc6` nine of twelve intended pairs were split by ordinary explanatory prose and became separate collapsible blocks; three were adjacent but lacked the prescribed authored language labels. Existing passing execution, code correspondence, outline and render checks did not verify that those intended examples became tabs. This was an omitted style and presentation review, not an observed failure of those checks. The present revision groups and labels all twelve pairs; the previous M9 finding is resolved for the scoped evidence below. The earlier broad reader-depth judgement remains distinct from this correction.

The twelve independently inventoried group stems are `pricing`, `experience`, `reserving`, `pricing-reserving-depth`, `operating-depth`, `catastrophe`, `risk`, `model-risk`, `credibility-recovery`, `transfer`, `event-transfer`, and `risk-depth`. Each retains the `-python` and `-r` source IDs. At the committed HTML, a separate local Playwright script `/tmp/gi-tabs-review.cjs` checked all twelve groups in JavaScript-enabled Chromium: both IDs occur once within the same tab group, the two tabs are labelled Python and R, and clicking each reveals its own code. It tested keyboard ArrowRight selection and focus on the pricing group and navigation to its inactive R fragment; both worked. With JavaScript disabled it checked all 24 blocks were visible and preceded by the correct authored label. Command from the repository root: `podman run --rm --network none -v "$PWD:/repo:ro,z" -v /tmp/gi-tabs-review.cjs:/tmp/gi-tabs-review.cjs:ro --entrypoint node localhost/primers-browser-qa:1.61.1 /tmp/gi-tabs-review.cjs`. Playwright 1.61.1 / Chromium 149.0.7827.55 reported `PASS 12 groups, 24 tab selections, keyboard, inactive fragment, 24 labelled no-JS blocks`. The first sandbox attempt failed on Podman's read-only runtime directory; the same offline command passed outside the sandbox. Keyboard and fragment interaction were sampled, not exhaustively tested for each group; no screen-reader traversal was performed.

The committed PDF reports 71 pages and `Tagged: no`. The reviewer used `pdftotext -layout` to locate labels and rasterised PDF pages 11, 12 and 64 with `pdftoppm -f N -l N -scale-to 1200 -png -singlefile`; visual inspection found labelled Python and R code readable, including the page 11–12 transition and a same-page pair at 64. This is a representative sample, not a complete page or accessibility review; no tagged reading-order or PDF/UA claim is made. The changed source uses existing tab controls and semantics; policy-mandated checks for changes to the control implementation are distinct from the task-specific browser checks above. No assistive-technology conformance is claimed.

From the repository root `python3 primer_general_insurance/examples/sync_check.py` passed; `python3 -m unittest discover -s primer_general_insurance/examples -p test_sync_check.py` passed eight tests. These check the scoped source/script and grouping guard, not browser behaviour or actuarial assumptions. `python3 -I maintenance/scripts/check/primer_outline_compare.py primer_general_insurance/primer_general_insurance.md primer_general_insurance/primer_general_insurance.html` reported no H2/H3 candidate differences; this advisory comparison is not an accessibility or content audit. Independent numerical sampling and earlier primary-source sampling are separated in the prior evidence, with the bounded numerical reviewer explicitly not credited with source review.

The content gate remains **pass** on unchanged teaching passages and the scoped re-review; structural gate is **pass** after the complete source read, full boundary comparison and M9 correction with sampled rendered checks. Release readiness remains **not-ready** pending user review and checks on the eventual PR head. No merge or publication is authorised by this audit.

The complete current read and boundary comparison retain the earlier rationale: orientation 3–11 motivates the decisions; policies and exposure 13–45 construct the inputs; frequency 47–51 is a useful short prerequisite before prospective pricing 53–336. Reserving 338–825 concerns past obligations, distinct from future indications; catastrophe 827–1089 changes from cohorts to shared events and treaty aggregation; financial decisions 1091–1575 applies those outputs to reporting and cash. Synthesis 1577–1859 tests unfamiliar inputs before Further Reading 1861–1867. Combining frequency and pricing remains plausible but hides the denominator landmark; merging pricing and reserving would blur their time bases. All boundaries are retained for these reader tasks. PDF pages 1–2 show the current contents and opening; pages 69–70 show both sides of the deliberately inserted page break before the final R implementation, without observed overlap. These are selected pages, not an exhaustive visual or assistive-technology inspection.

The full `just primer-audit primer_general_insurance` recipe exited 0 in isolated checkout `/tmp/gi-tab-review-58ca8ea`, using `XDG_RUNTIME_DIR=/tmp TMPDIR=/tmp FRESH_GIT_COMMON_DIR=/home/mcooney/workspace/ai_assisted_research/.git`; the log is `/tmp/gi-tab-review-58ca8ea.log`. It ran all 24 pinned Python/R examples, sync, container build, render QA, freshness, Markdown lint and scoped offline HTML links. The recipe ran before the final audit-only evidence and gate update, with unchanged source, examples and outputs. The rebuilt HTML SHA-256 matches committed (`8c1e0f57df2edc4ea9ef7645eef13c5af6145b9896d2b3f73f8eb94351032ec3`); PDF bytes differ (`d75da081…` committed and `1d46d034…` rebuilt), while `pdftotext -layout` output matches. This does not claim PDF byte reproducibility or online link checking.

## Superseding content assessment

The prior content pass at `c10baa3` is withdrawn. The reviewer independently checked the brief and source locators below; the earlier route and numerical evidence remains historical evidence, not proof that each promised action is taught. Content gate is **fail**; release remains **not-ready**. Structural and tab evidence above remains scoped to its stated checks.

- **GI-C08/GI-C17:** brief 60 and 308 promise adverse selection and the insurance cycle. Source 1166 names adverse selection but does not explain it; the insurance cycle is absent. A reader cannot distinguish selection from mix or follow price and renewal feedback. Expand the mechanism and an actionable example.
- **GI-C15:** brief 56 promises an explanation of reinstatements. Source 847 and 855 names or excludes them and distinguishes an aggregate cap but does not teach restoration of cover and relevant conditions. A reader cannot apply the concept to a subsequent event.
- **GI-C21:** brief 104 requires identifying allocated and unallocated claims expenses. Source 402 names the categories but does not distinguish them with examples or a usable classification. The net expense and salvage calculation does not establish that distinct action.
- **Opening and source assurance:** Style Guide S3 requires background and reading guidance; source 3–11 states scope and limits but omits both. R6 requires a verification note for time-sensitive claims; source 1097 contains dated prudential claims and the opening has no such note. Any replacement must accurately delimit sampled and unverified claims.
- **Practice:** the integrated exercise at 1691–1703 stipulates 200 earned policy-years and asks ultimate and unpaid, but does not require the reader to construct unfamiliar exposure or calculate IBNR. It tests a treaty-aggregation error, not correction of catastrophe double counting in pricing. Earlier source 382–384 does work a reporting slowdown and alternative estimates, but synthesis 1577–1703 does not require the reader to compare a changed reporting pattern and revise a reserving decision. These are missing independent practice opportunities, not a claim that the preceding worked explanations are absent. Their effect on the broader promised transfer is a substantive reader-depth finding; the exact scope of the earlier plan for each separate practice action should be reconciled before changing it.

### Workflow forward-test limits

Three realistic manual applications on `c156108` do not establish reliable detection or native skill activation. The first found selection/cycle only. The second found practice gaps but missed other known findings. The full-scope third initially stopped after truncated input; after prompting it found a practice gap but missed known findings. Initial partial/truncated reads and prompted follow-ups are part of these results. The tests show inconsistent detection, not a passing skill evaluation; a complete independent test and explicit evidence of native activation remain unperformed.

## Current independent re-audit preparation: `01a373f`

Source `01a373f5db924aca9bee260296d0bc9b06ae3134`; brief checkpoint `d1e843f`. Before judging current prose, the reviewer independently inventoried the available request and the brief's original outline, route classification, concept matrix and case/transfer promises. The earlier content pass remains withdrawn. This inventory is not a teaching verification: each material action still needs an unfamiliar challenge, enabling passage, reviewer answer, material limit and disposition.

- GI-PRICING: identify cover and triggers (C01); earn partial exposure (C02); assign claim and premium time bases and reconcile records (C03); compute and interpret frequency and severity (C04); construct and distinguish mean, variation, tails and model uncertainty (C05); separate development, trend and catastrophe normalisation (C06/C20); construct and compare gross/net pure-premium and loss-ratio indications and expense bases (C07/C20); distinguish mix, adverse selection and underwriting cycle, credibility, fairness and implementation constraints (C08/C17).
- GI-RESERVING: reconcile paid, case, incurred, IBNR/IBNER and unpaid (C09); construct and read paid/incurred triangles with unknown cells (C10); select development/tail and compare a separate BF prior (C11); diagnose reporting/case changes and communicate conditional re-selection (C12); classify allocated/unallocated expenses and identify recovery boundaries (C21).
- GI-CAT: trace hazard, exposure and vulnerability to policy-adjusted event losses (C13); distinguish annual maxima, sums and strict/inclusive exceedance with zero years (C14); apply per-occurrence treaty, reinstatement, cap and gross/ceded/net reconciliation (C15); estimate historical recovery separately from cash and investigate collectability (C24); diagnose an omitted peril and explain input, implementation and output validation boundaries.
- GI-RISK: distinguish future price, incurred claims, coverage liability, accounting and prudential measures (C16); combine historical obligations and prospective stress without double counting; update management decisions and explain monitoring, selection and cycle (C17/C18); explain discounting and potential remaining-cover shortfall (C22); follow dated assets, gross claims, receivables, funding and contingency (C23/C24).
- Synthesis: independently reconstruct exposure, IBNR and unpaid; compare methods after changed reporting; correct catastrophe double counting; calculate event exceedance and treaty recovery for unfamiliar years; and justify a dated liquidity or stress response with missing-information limits. GI-REF remains reference-only for specialist fitting and jurisdictional advice; recognise when expertise and additional evidence are needed.

The full current source has 2,059 lines. **Not checked:** complete contiguous current-source reading, every challenge and answer, semantic rebinding of the existing concept rows, full reader/outline/comparator judgement, independent R6/source assurance, current browser and visual sampling, and current pinned recipe. The case-contract output initially received by this reviewer was truncated; no complete current case-contract read is claimed. This entry is preparation only, not a completed formal re-audit, native skill activation or evidence that prior gaps are resolved. Existing content gate **fail** and release **not-ready** remain; current structural review is **not-checked** pending the required complete current read and boundary review. Owner: independent reviewer; evidence needed is the missing source and case reads, obligation-by-obligation challenges and affected output checks.

### Continued current-source reading

The reviewer subsequently recovered the case contract in two complete calls, lines 1–90 and 91–174, and read the complete current source in separate non-truncated calls: 1–100, 101–300, 301–500, 501–700, 701–900, 901–1100, 1101–1200, 1201–1400, 1401–1600, 1601–1800 and 1801–2059. This supersedes only the incomplete-read statement in the preceding preparation entry. Reading is not a completed obligation-by-obligation challenge or a structural pass. The revised source now teaches the previously absent selection and cycle at 95–101, expense categories at 424, reinstatement at 879–885, and the three unfamiliar practice tasks at 1743–1755. The latter's stated arithmetic and the separate historical/future catastrophe distinction are coherent under stipulated inputs; this is a bounded reading, not an independent execution or complete source assurance. The source note at 15 refers to selected claims and says unverified claims are flagged inline; whether the underlying source evidence supports that broad statement remains not-checked. The earlier workflow-test failures remain historical evidence.

Still not checked: a recorded unfamiliar challenge, reviewer answer, material limit and disposition for every material promise; current concept-row semantic rebind; complete boundary and rendered-content judgement; current browser, visual, source assurance and pinned recipe. Therefore the current review is incomplete, content remains **fail** pending review of the prior gaps and every promised action, structural gate remains **not-checked**, and release remains **not-ready**. Owner: independent reviewer. No native skill activation or whole-document pass is asserted.

### Additional current-revision checks

The reviewer challenged selected repaired actions against `01a373f`: for the renewal example, 80 low/20 high has expected cost 140 while the reverse has 260; the change alone does not establish adverse selection, and a hypothesised relation between risk and renewal is needed (95–101). For three fully exhausting events, one reinstatement produces 150,150,0, subject to treaty wording and any charge (879–885). A named-claim adjuster invoice versus shared claims operation illustrates allocated versus unallocated expense, with organisation-specific definitions (420–424). In unfamiliar practice 360/360 + 180/360 gives 1.5 policy-years; 100 ultimate less 70 incurred gives 30 broad IBNR, while 100 less 40 paid gives 60 unpaid (1743–1747). For the slower pattern, chain-ladder unpaid changes 47.5 to 65 and BF 50 to 63.333; neither hypothesised factor is validated (1749–1751). The independent catastrophe correction is 600−300+200=500, conditional on the stated matching cost basis (1753–1755). These checks resolve those specific earlier omissions in the new source, but not the complete inventory.

`python3 primer_general_insurance/examples/sync_check.py` passed and `python3 -m unittest discover -s primer_general_insurance/examples -p test_sync_check.py` passed eight tests. The advisory source-to-HTML outline comparator reported no H2/H3 candidate differences. Offline Playwright 1.61.1 / Chromium 149 used `/tmp/gi-tabs-current.cjs` with the 13 explicit group stems including `teaching-repairs`: it checked both tabs of each group, 26 labelled no-JavaScript blocks, and representative keyboard and inactive-fragment behaviour. Its final print string still says 12 groups and 24 blocks because it was copied from an older test; the actual list and loops contain 13 and 26. The committed PDF reports 80 pages and `Tagged: no`; pages 74–75 were rasterised and visually inspected for the new practice/code boundary and language labels. This limited sample is not a complete render or screen-reader assessment.

The source plan's `01a373f` reconciliation reports scoped primary-source inspection and explicitly records inaccessible CAS full text and indexed FEMA access. The current reviewer has not independently checked those primary pages or established that every remaining unverified claim is flagged as the source note at line 15 asserts. The note's assurance is therefore **not-checked**, not a pass or a finding that its claims are false. Full pinned recipe, complete promised-action challenges and current semantic concept-row rebinding remain unperformed. The content gate remains **fail**, the structural gate **not-checked** and release **not-ready** pending those checks. Earlier `c10baa3` rows and locators remain historical and must not be read as current verification.

### Independent challenge pass at `01a373f`

The following are reviewer-created challenges and answers, not executed programmes. Each uses stipulated consistent bases and identifies a limit; the new repair examples are separately checked above. Grouping IDs does not assert that one example establishes all other actions.

| IDs | Unfamiliar challenge → answer, enabling source and limit | Disposition |
|---|---|---|
| C01–C03 | An event before expiry reported afterwards belongs to the occurrence cohort, not necessarily a claims-made policy; a half-year earns half a unit only under the stated time convention. The valuation excludes late reports (13, 19–37). Actual wording and seasonality can change this. | verified |
| C04–C05 | Two independent policies each claim 100 with probability one quarter: expected aggregate 50, chance of two claims 1/16 (53–63). A mean does not fix a tail and shared events break independence. | verified |
| C06–C07/C20 | Develop the historical incurred first, replace its historical catastrophe component, trend the ordinary basis and compare against re-rated premium; expense percentages of premium divide the remainder rather than add to loss (67–79, 209–213). Trend and prospective catastrophe inputs are selections, not observations. | verified |
| C08/C17 | A shift from low- to high-cost renewals increases mix cost; it is adverse selection only under an additional relationship between risk and take-up. Pooling can reduce variance but introduce bias (95–101, 225–233). Neither causation nor a fair classification follows from the toy figures. | verified |
| C09–C10 | With paid 40, case 30 and ultimate 100, incurred 70, broad IBNR 30 and unpaid 60; future triangle cells are unknown, not zero (362–386, 1743–1747). Definitions and development tail vary. | verified |
| C11–C12 | A 1.25 factor and 70 incurred yield 87.5 ultimate; a 100 prior BF yields 90. A slower 1.5 pattern changes the answers; investigate before release (388–418, 1749–1751). Prior and new factor are stipulated, not validated bounds. | verified |
| C21 | A named-claim adjuster invoice is allocated and shared claims-function cost unallocated; 8+12 belongs within, not on top of, the existing 20 expense allowance (420–424). Allocation conventions and recoverability vary. | verified |
| C13–C14 | Two correlated locations can suffer one event; apply local policy terms before summing, then compare annual maximum with annual aggregate including a zero year (849–875, 887–897, 1672–1678). The toy is not a calibrated hazard or a probability forecast. | verified |
| C15 | An occurrence excess layer must be applied per event; one stipulated reinstatement permits a second exhaustion but not a third (865–869, 879–885). Actual capacity, timing, premium and event wording govern. | verified |
| C16/C22 | A nominal unpaid estimate is not an IFRS balance, SCR or remaining-cover provision; a 100 due in one year at 5% has present value about 95.24 (1127–1142, 1172–1182). Reporting basis and rules require separate inputs. | verified |
| C18/C23/C24 | A collectible receivable is not cash; with cash 100, claim 80 and floor 30, the 10 shortfall precedes the 25 maturity and recovery. A stipulated 10 facility bridges it (1144–1152, 1190–1200). Facility and accounting recognition are assumptions, not solvency proof. | verified |
| C19 | An omitted peril or jurisdiction-specific filing needs specialist investigation, not extrapolation from the toy (936–982, 2049–2059). Full fitting and compliance remain reference-only. | reference-only, boundary checked |
| Practice | New inputs require exposure/IBNR, changed-pattern methods, catastrophe normalisation and a dated funding decision (1729–1755). Feedback identifies omitted case, stale factor, double-count and inability to repay the facility at the floor. The answers are conditional, not calibrated evidence. | verified |

Semantic locator migration compared `c10baa3` with `01a373f`: 95 of 96 concept-row references map to identical text; the changed source-assurance paragraph maps from 67 to 79 and was read in context. The prior row-level generic wording is historical; this challenge table and the earlier targeted repair checks give the current substantive rationale. The full current read is recorded above. The reviewer independently opened ASOP 12, the cited CAS 2016 examination and the NAIC 1991 PDF on 17 December 2026; the CAS earned-premium article remained inaccessible. This access sample alone does not establish every claim in the broad source note or replace the source-map provenance, and local current applicability is not certified. Full claim-by-claim verification was not performed.

Source-assurance sample details: ASOP 12 §2.2 describes disadvantage caused by actions based on information known or suspected by one party, supporting the distinction at 97–99 within US professional scope; the CAS 2016 report question 20 explicitly assumes no cover after one reinstatement and two layer exhaustions, supporting 885 as an example; the NAIC 1991 report printed p84 distinguishes claim-file expenses and shared claims-department costs, supporting 424 in its historical workers-compensation context. The earned-premium article was inaccessible in this review, as flagged at 79. These are selected independent checks; no complete claim-by-claim R6 or current local-law review is claimed.

Current boundary review: orientation 3–15 provides scope, prerequisites and reading route before policy/exposure 17–49 establishes the records; frequency 51–63 develops the shared probability prerequisite before pricing 65–356 builds a prospective indication and tests mix/selection. Reserving 358–847 concerns historical obligations and is retained separately to protect the time basis. Catastrophe 849–1125 shifts to correlated events, terms and annual losses; financial decisions 1127–1613 uses those outputs for distinct reporting and cash purposes. Synthesis 1615–2047 supplies unfamiliar decisions before Further Reading 2049–2059 gives specialist starting points. Combining the short frequency section with pricing is plausible, but its shared denominator/probability role also serves risk and merits a landmark. The new selection, reinstatement and practice children answer distinct questions; their presence does not justify a heading quota. The current PDF contents and opening on pages 1–2 and the practice/code boundary on 74–75 were visually sampled; no overlap was observed there. This is not exhaustive visual or assistive-technology review.

The full `just primer-audit primer_general_insurance` recipe exited 0 in isolated checkout `/tmp/gi-audit-d1e843f` on 17 December 2026 using `XDG_RUNTIME_DIR=/tmp TMPDIR=/tmp FRESH_GIT_COMMON_DIR=/home/mcooney/workspace/ai_assisted_research/.git`; log `/tmp/gi-audit-d1e843f.log`. It executed 26 pinned Python/R examples, sync, build, render QA, freshness, Markdown lint and scoped offline HTML links. The isolated HTML matched committed SHA-256 `2f995380409dae9c2735daa9ce18643a7490496df90015e10876ec433594e42f`; PDF bytes differed (`747a9442…` versus `cb87f671…`), while `pdftotext -layout` output matched. No byte identity, online link result or assistive-technology conformance is claimed. The recipe used the then-current working audit; subsequent changes were evidence text only. Source, example and rendered inputs did not change.

The source note's claim that all unverified claims are flagged inline remains not independently established by this risk-selected source sample; it requires source-owner reconciliation or a more precisely bounded note before content clearance. Thus the current content gate remains **fail**, structural gate remains **not-checked** pending final review of all rendered boundaries, and release remains **not-ready** pending those matters and user review. The previous negative workflow forward tests remain evidence; manual application here is not evidence of native activation or a reliability pass.

## Scoped source-assurance re-audit at `b69fa2a`

Source `b69fa2a73b61fcdf14d9340109d2c1a26976c885`, brief checkpoint `dee3b356691caa31744e21c6ff09361d7075eb33`. Compared to the full 2,059-line `01a373f` read recorded above, only the note at line 15 changed: it now uses the Style Guide R6 wording for sections 1–9 and retains the qualification that unverified claims are flagged inline and local currency must be checked. The reviewer re-read the surrounding orientation and compared all 96 concept-row references: none of their source text changed. The previous current-revision challenges and their conditional limits therefore remain applicable, with the note and its source-assurance judgement newly reviewed. This is a scoped second audit, not a second complete source read or renewed actuarial opinion.

Independent `sync_design` reviewed time-sensitive and jurisdiction-specific claims throughout `01a373f` in inclusive ranges 1–205, 206–420, 421–850, 851–1025, 1026–1205, 1206–1500, 1501–1800 and 1801–2059; the initially truncated middle interval was reread. The reviewer reported no unflagged claims in that defined sweep. This supplements the source-map inspections and independently sampled ASOP 12, CAS reinstatement example and NAIC expense text recorded above. It is not verification of every general technical claim, a complete source-PDF review, an actuarial sign-off or legal applicability in each jurisdiction. The inaccessible CAS full article and indexed FEMA access remain specifically disclosed inline. The source note's R6 scope is accepted for the reviewed time/jurisdictional claims with those limitations; it does not certify future versions or all uncited claims.

The preceding current-revision challenge table remains the substantive reader test: repaired selection/cycle, reinstatement, expense and unfamiliar practice each has a mechanism, reader answer and condition. The wider route and boundary comparison remains valid because the teaching source is unchanged. Earlier comparison with the repository's fluid-mechanics, information-theory and complex-analysis primers showed this draft is shorter outside fences and more bounded in specialist depth; it is a substantial foundational treatment, not a comprehensive practice reference. No word-count or diagram quota decides the gate. The source remains synthetic, with no calibrated model or professional sign-off. The earlier failed and incomplete manual forward tests remain recorded and are not converted into a workflow reliability or native activation pass.

The advisory outline comparator and `python3 primer_general_insurance/examples/sync_check.py` passed. The committed PDF is 80 pages and untagged; pages 2–3 were rasterised and visually inspected at this revision, including the opening and revised note, with no observed overlap. The previously checked 13 HTML groups, labelled no-JavaScript fallback and representative keyboard/fragment behaviour concern `01a373f`; the source delta does not alter any code fence or template, but this is retained evidence rather than a new interaction run. Screen-reader traversal remains unperformed, and no PDF/UA claim is made. Content and structural gates pass for the independently reviewed bounded scope; release remains not-ready pending the user's review and eventual PR-head CI.

The full `just primer-audit primer_general_insurance` recipe exited 0 from isolated full-history checkout `/tmp/gi-audit-dee3b35` with `XDG_RUNTIME_DIR=/tmp TMPDIR=/tmp`; output is `/tmp/gi-audit-dee3b35.log`. It ran 26 pinned Python/R examples, sync, build, render QA, freshness, Markdown lint and scoped offline HTML link checks. Rebuilt and committed HTML have SHA-256 `fced5942f22798a5544e0b5cce8425d49f347c18775ea08987bf483823677ad0`; PDF hashes differ (`e0252190…` and `2383ba8f…`), while `pdftotext -layout` outputs compare equal. This does not establish PDF byte identity, online link verification or accessibility conformance. The recipe used the current audit before this evidence-only paragraph; source, examples and output inputs did not change.

## Independent reader review after renaming and expansion

- Independent review revision: `c79f9435fb1bf863971fe4be1fafca5478e57e3a`; source SHA-256 `3b30205e4d78d44379f5adb024d338f8e080ef114afb6087af0bb158a2b586c6`.
- Reviewer: independent `/root/depth_review`, manually applying `primer-audit`; this does not demonstrate native skill activation or process reliability.
- Content gate: **not-checked**. Structural gate: **not-checked**. Release readiness: **not-ready**.
- Historical mixed-revision source ranges: 1–100, 101–250, 251–400, 401–550, 551–700, 701–850, 851–1000, 1001–1150, 1151–1300, 1301–1450, 1451–1600, 1601–1750, 1751–1900, 1901–2050, 2051–2160, 2151–2172. These calls were non-truncated, but are **not a single-revision read**: figures and associated text were inserted while reading. The reviewer re-read the three reported insertion sites and subsequent joint-sensitivity, duplicate-removal and figure-placement changes. The final source has 2,202 lines; the last read and targeted comparisons do not constitute a fresh contiguous read of all 2,202 lines at `c79f943`.

The reviewer observed a coherent bounded reader journey: coverage, exposure and dated records precede pricing; the historical reserving question is distinct from future pricing; catastrophe event and treaty calculations feed a separate financial-decision section; and new-book exercises provide transfer. At the final revision, representative current locators are source 19–41 and 77–85 for exposure and pricing; 455–506 for incurred triangles, alternatives and tail sensitivity; 951–1008 for events, treaty and exceedance; 1251–1305 for measures, risk and the C2 update; and 1758–1900 for transfer and practice. These are sampled semantic locators, not a row-by-row rebind of all concept and route evidence. Older route rows, verdicts and file paths above remain historical.

The new count-and-severity distribution, segment indication, tail scenarios and 80% catastrophe quantile were independently checked arithmetically against their stated assumptions. The reviewer subsequently checked the joint tail and inflation example: £93,750 × 1.05 = £98,437.50 unpaid, £128,437.50 ultimate after adding £30,000 paid, £86,625 inflation-only unpaid, and a £4,687.50 increment over tail alone. The examples stipulate, rather than validate, the weight, tail, inflation and dependence assumptions. This resolves the reviewer's previously identified absence of a joint sensitivity within that bounded scope. Duplicate GLM and discounted-payment explanations were consolidated, and the control-cycle figure was moved next to the cycle discussion. The reviewer inspected the exceedance image itself and found its plotted baseline steps consistent with the stated catalogue; this is not a full figure or accessibility audit. Complete specialist source verification and independent execution were not performed by this reviewer.

The reviewer ran `python3 primer_actuarial_general_insurance/examples/sync_check.py` (passed) and `python3 -I maintenance/scripts/check/primer_outline_compare.py primer_actuarial_general_insurance/primer_actuarial_general_insurance.md primer_actuarial_general_insurance/primer_actuarial_general_insurance.html` (no H2/H3 candidate differences). These do not establish teaching depth, complete structural judgement or tab behaviour. Earlier static HTML/PDF sampling confirmed labelled language blocks and extracted new prose, but did not exercise browser interactions or visually inspect final output.

The integrating reviewer separately reports that the pinned build and sync passed; all 26 Python/R examples passed before a final whitespace-only change to `risk.py`, which passed on the host afterwards, and the changed experience pair passed in the pinned environment. The integrator also reports 13 HTML groups, 26 tab selections, keyboard, inactive-fragment and no-JavaScript checks on the preceding revision; final changes affected layout, so that is retained evidence rather than a new final-revision interaction run. A separate visual reviewer reports sampling final PDF pages 69–71, plus earlier pages 2, 7, 44, 48 and 67–71; `just render-qa primer_actuarial_general_insurance` passed with report `.scratch/render-qa/primer_actuarial_general_insurance/report.md`. These are reported results, not checks independently repeated here. Screen-reader use remains untested and the PDF is untagged.

Outstanding before any content or structural gate can pass: finish a revision-bound inventory and unfamiliar challenge for every promised primary or alternative action; semantically rebind every current concept and route locator; reconcile all major section boundaries and the rendered contents; review the final source and figures against the complete revised brief and case contract; and reconcile current source assurance and final interactive/visual evidence. A successful build, sync or sampled calculation does not clear these gates. The user must review the draft before any PR is created.

### Additional current concept and route assessment

At `c79f943`, the reviewer read the current reader promise, original outline, all route and concept definitions, revised expansion scope and the complete 179-line case contract. Historical brief checkpoints were sampled, not all read in full; therefore this is not a complete whole-brief inventory. The reader is the project owner with general technical literacy and elementary algebra, without assumed actuarial training or calculus; the opening at source 3–13 matches this stated boundary. The owner has asked for more depth and retains the decision on whether the draft meets that expectation.

The following challenges test representative material actions, not every separate promise. Source numbers refer to the current renamed Markdown at `c79f943`; all examples are illustrative, not independently executed. The stated explanations, operations and limits were inspected in the source; these rows supplement rather than mechanically rebind the historical machine-shaped concept rows above.

| Route / concept | Challenge, reader operation and answer; source evidence and material limit | Disposition |
|---|---|---|
| GI-PRICING / C01 | An event before expiry reported afterwards may fall under an occurrence trigger but not a claims-made trigger: compare trigger and notice terms, not event date alone (5, 13). Actual wording governs. | checked, illustrative |
| GI-PRICING / C02 | One full leap year and 182 days of a second policy earn 1 + 182/366 = 1.4973 policy-years, not two (19–21). Uniform time exposure may fail for seasonal risk. | checked, illustrative |
| GI-PRICING / C03 | C2 occurs in 2024 but is reported in 2025: it is excluded at the December valuation and belongs to the later observed snapshot (23–41, 47). Reporting and valuation dates differ. | checked, illustrative |
| GI-PRICING / C04 | 100 reported claims / 1,000 policy-years × £6,000 selected severity gives £600 per policy-year (57). An immature count is not ultimate. | checked, illustrative |
| GI-PRICING / C05 | Count probabilities 1/2, 1/4, 1/4 and independent £100/£300 severities yield mean £150 and P(loss > £300) = 3/16 (63–75). These are stipulated distributions, not fitted data. | checked, arithmetic independently sampled |
| GI-PRICING / C06 | Develop £500,000 incurred to £600,000, remove £300,000 historic catastrophe and trend the remaining £300,000 by 5% to £315,000 (25, 79). The trend must not duplicate inflation already embedded. | checked, illustrative |
| GI-PRICING / C07 | Expected £525,000 loss / 1,000 / 0.70 = £750 per policy-year; compare with on-level premium using the same basis (81–91, 223). Expense and margin shares are assumptions. | checked, illustrative |
| GI-PRICING / C08 | A £600 group blended 25% with a £400 complement yields £450, and the resulting segment rate is £642.86 under the assumed load (231, 245–253). The weight and comparability are not established by the calculation. | checked, illustrative |
| GI-PRICING / C20 | Re-rate 500 units at £630 and 500 at £770 to the £770 current rate: on-level premium £770,000 versus historical £700,000 (89–91). This removes rate-level changes, not mix changes. | checked, illustrative |
| GI-RESERVING / C09 | Paid 40, case 30 and ultimate 100 imply incurred 70, broad IBNR 30 and unpaid 60 (452, 1888–1890). IBNR terminology and case scope must be stated. | checked, illustrative |
| GI-RESERVING / C10 | For 12–24 development use observed cells 550 + 440 over 500 + 400 = 1.10; a missing triangle cell is not zero (458–474). Sparse, changing cohorts may not be comparable. | checked, illustrative |
| GI-RESERVING / C11 | A 1.20 factor turns incurred 500 into 600 ultimate; with a 650 prior, BF gives approximately 608.33 (466–480). Tail and prior selection are conditional. | checked, illustrative |
| GI-RESERVING / C12 | Under the stipulated reporting slowdown compare old 1.20 with hypothetical 1.50: unpaid changes from 160 to 280 (492–506). Neither is a calibrated bound. | checked, illustrative |
| GI-RESERVING / C21 | £8 allocated plus £12 unallocated belongs within the existing £20 expense allowance; £200 loss plus allowance less £10 salvage gives £210 (524–526). Allocation and presentation vary. | checked, illustrative |
| GI-CAT / C13 | Two locations with equal values but differing event intensity lead to different covered and retained losses after deductibles and treaty (953–955, 993–997). The stipulated intensity is not an engineering model. | checked, illustrative |
| GI-CAT / C14 | At £200,000 strict annual occurrence exceedance is 2/5 and aggregate exceedance 3/5; retain the zero-event year (1001–1007). Five stipulated years cannot estimate a real tail. | checked, illustrative |
| GI-CAT / C15 | Two £200,000 events each recover £100,000 under the occurrence layer; applying the layer once to £400,000 incorrectly gives £150,000 (969–975). Reinstatement and cap terms can change the result. | checked, illustrative |
| GI-CAT / C24 | Gross unpaid £200,000 less assumed collectible recovery £150,000 gives a £50,000 net economic comparison; a receivable is not cash (1280–1286). Recognition and collectability are stipulated. | checked, illustrative |
| GI-RISK / C16 | A nominal £200,000 unpaid estimate does not itself determine IFRS liability or eligible prudential resources (1253–1266). The accounting and regulatory calculations are outside the example. | checked, illustrative |
| GI-RISK / C17 | A later C2 report changes the snapshot; after hypothetical re-selection management pauses a distribution and investigates rather than treating the model output as authority (1300–1304, 1336–1352). Neither factor nor decision is validated. | checked, illustrative |
| GI-RISK / C18 | Sort five retained annual losses; the 80% nearest-rank loss is 150 and the excess above mean 110 is 40 (1268–1276). This is not a regulatory capital requirement. | checked, arithmetic independently sampled |
| GI-RISK / C22 | £100,000 due in one year at 5% has present value £95,238; expected unexpired costs £100,000 against a stipulated £90,000 relevant provision give a £10,000 simple excess (1308–1316). Neither is a complete IFRS calculation. | checked, illustrative |
| GI-RISK / C23 | £20 cash and £50 due before a £100 asset matures leave a £30 gap despite eventual assets (1320–1322). Sale proceeds and funding availability require separate evidence. | checked, illustrative |
| GI-REF / C19 | Missing peril, sparse claims or jurisdictional filing require additional specialist evidence rather than extrapolation from the toy (1046–1092, 2192–2202). The primer does not teach a full model or compliance route. | reference-only, boundary sampled |

Route and section judgement remains bounded: the four primary spines contain inputs, operations, conditional results and explicit limitations, and the independent-book practice crosses price, reserve, occurrence layer and funding (1872–1898). A more detailed recorded transition inventory, semantic verification of every retained concept-row locator, full brief-history reconciliation and independent final-revision visual/source review remain open; the individual challenges above do not establish those checks. In particular, do not interpret a checked concept as a full route or content-gate pass. The final committed HTML's 13-pair browser check was subsequently reported as passing by the integrator, including the final layout edits; the reviewer did not repeat it or perform a screen-reader test. Content and structural gates remain **not-checked**, release **not-ready**, and the user review remains required before creating a PR.

### Continued brief and structural review

The reviewer subsequently completed the 552-line brief, including its historical checkpoints, and the 179-line case contract. The historical checkpoints document previously missed adverse selection, reinstatement, expense classification, independent practice and presentation requirements; their earlier gaps were re-scoped against the current source, not carried forward merely because they once existed. The current source teaches those examples at 107–113, 985–991, 522–526 and 1872–1898. The revised brief adds the current segment, aggregate distribution, joint reserving sensitivity and quantile scope. It retains the original routes and excludes specialist fitting, full hazard construction and detailed accounting/filing implementation. These readings supersede only the preceding statement that the brief history was incomplete.

Current H2 boundary judgement, against the source and advisory HTML heading comparison, is recorded below. This is a reader-structure assessment, not an independent final browser or visual review. The comparator found no H2/H3 candidate differences; it cannot judge the reasoning or all heading levels.

| Boundary at `c79f943` | Reader purpose, alternative and disposition |
|---|---|
| Orientation 3 → Policies 17 | Orientation names the three decisions and entry requirements; policy records then establish the denominator. Combining them would obscure the route before its data. Retain. |
| Policies 17 → Frequency 55 | Dated policy/claim lineage supplies common units; frequency and aggregate use those units. Retain the distinct bridge, although merging the short bridge with pricing is plausible. |
| Frequency 55 → Pricing 77 | Probability and count/size aggregation introduce shared reasoning; pricing applies developed losses and expenses to prospective cover. Retain; the frequency explanation is useful to risk as well. |
| Pricing 77 → Unpaid claims 448 | The former projects future cover; the latter estimates past obligations. A combined section would invite period confusion. Retain. Long inline listings interrupt narrative, mitigated by skip links, but remain a reader-navigation concern rather than proof of a missing transition. |
| Unpaid claims 448 → Catastrophe 951 | Triangles, alternatives and process change diagnose past claims; catastrophe turns to correlated events, terms and annual losses. Retain. |
| Catastrophe 951 → Financial decisions 1251 | Event recovery and annual distributions are inputs to a distinct purpose/date/measurement and cash decision. Retain to avoid equating treaty output with capital. |
| Financial decisions 1251 → Synthesis 1758 | The former works cases and limits; the latter asks independent-book transfer and correction with feedback. Retain; combining them would hide the reader's separate application task. |
| Synthesis 1758 → Further Reading 2192 | Exercises demand calculations and decisions; annotated sources and specialist boundaries are reference navigation. Retain as separate destinations. |
| Further Reading 2192 → end | Sources provide focused next steps after the teaching route; full stochastic fitting and jurisdictional compliance remain reference-only. Retain. |

Section teaching dispositions are likewise bounded: retain orientation as an intentionally brief route map; retain the records, probability, pricing, reserving, catastrophe and financial sections for their worked spines and explicit limitations; retain synthesis for changed inputs and feedback; retain reading as reference. Joint tail/inflation sensitivity 502–506, count/severity 63–75, segment rate 229–253 and quantile 1268–1276 are deeper than the earlier snippets. A reader can compute these conditional quantities, but the toy data do not establish an empirical factor, pricing weight or tail. This judgement does not claim that the owner will find the depth sufficient, nor does it discharge all granular route transitions or a content gate.

The current concept challenge table immediately above maps each stable concept to current source passages, answer and limit. It is an independent semantic check of those **new** locators, not a row-by-row migration of every one of the historical 96 explanation/example/interpretation/limitation cells. Those historical cells remain bound to their original source paths and revisions; do not overwrite or silently reclassify them. A complete current machine-shaped row-by-row reconciliation and full transition inventory remain **not-checked**. The integrating reviewer is responsible for closing those evidence gaps if a formal content decision is sought; source-owner reconciliation remains needed for final source-assurance claims. Content gate **not-checked**, structural gate **not-checked** for final rendered/interactive review, release **not-ready** pending those checks and the owner's draft review.

### Current concept locator reconciliation

The reviewer mapped the four semantic functions for each stable concept to current source passages below. Numbers are source lines at `c79f943`; a single paragraph can perform multiple functions. Each row has the corresponding unfamiliar challenge and answer in the preceding table. This is a new human-readable mapping, not a modification of the historical schema-shaped rows; the old cells remain historical. `Reviewed` means the cited explanation, example, interpretation and limit were inspected for this concept, not that every distinct action under the route was tested or that a content gate passed. No primary scope is reduced. The route tier is primary except GI-REF, which is reference-only. All examples are illustrative except where prior independent arithmetic sampling is separately recorded.

| Route / concept | Explanation | Example or action | Interpretation | Limit | Disposition |
|---|---:|---:|---:|---:|---|
| GI-PRICING / GI-C01 | 5 | 13 | 13 | 13 | reviewed |
| GI-PRICING / GI-C02 | 19 | 21 | 21 | 21 | reviewed |
| GI-PRICING / GI-C03 | 23 | 33 | 41 | 41 | reviewed |
| GI-PRICING / GI-C04 | 57 | 57 | 57 | 57 | reviewed |
| GI-PRICING / GI-C05 | 69 | 73 | 73 | 75 | reviewed |
| GI-PRICING / GI-C06 | 25 | 79 | 79 | 79 | reviewed |
| GI-PRICING / GI-C07 | 83 | 83 | 223 | 83 | reviewed |
| GI-PRICING / GI-C08 | 231 | 249 | 253 | 251 | reviewed |
| GI-RESERVING / GI-C09 | 452 | 454 | 1890 | 452 | reviewed |
| GI-RESERVING / GI-C10 | 458 | 460 | 466 | 476 | reviewed |
| GI-RESERVING / GI-C11 | 466 | 480 | 482 | 476 | reviewed |
| GI-RESERVING / GI-C12 | 486 | 492 | 494 | 506 | reviewed |
| GI-CAT / GI-C13 | 953 | 995 | 997 | 997 | reviewed |
| GI-CAT / GI-C14 | 1001 | 1001 | 1007 | 1003 | reviewed |
| GI-CAT / GI-C15 | 969 | 975 | 975 | 975 | reviewed |
| GI-RISK / GI-C16 | 1253 | 1261 | 1263 | 1266 | reviewed |
| GI-RISK / GI-C17 | 1342 | 1300 | 1304 | 1304 | reviewed |
| GI-RISK / GI-C18 | 1270 | 1274 | 1274 | 1276 | reviewed |
| GI-REF / GI-C19 | 1050 | 1088 | 1092 | 1092 | reference-only, boundary sampled |
| GI-PRICING / GI-C20 | 89 | 89 | 91 | 91 | reviewed |
| GI-RESERVING / GI-C21 | 526 | 526 | 526 | 526 | reviewed |
| GI-RISK / GI-C22 | 1308 | 1316 | 1316 | 1316 | reviewed |
| GI-RISK / GI-C23 | 1320 | 1322 | 1330 | 1332 | reviewed |
| GI-CAT / GI-C24 | 1282 | 1280 | 1284 | 1282 | reviewed |

The reviewer considers those 96 new semantic slots reconciled to the current source, subject to the representative challenge scope stated above. This supersedes the immediately preceding statement that the slots had not been mapped; it does not claim that every historically recorded sentence is unchanged or that the brief's many separate actions have all been independently challenged. The full route transition inventory, final claim/source assurance and rendered/interactive review remain open; the content and structural gates therefore remain **not-checked**, and release remains **not-ready**.

## Historical adversarial matrix at b69fa2a

### Historical depth matrix

Historical b125cc6 semantic locator migration: all 96 locator references map to identical lines in b125cc6, using an unchanged-line comparison against a5b1557; the complete current source was independently read. Current expanded route and reader-scale evidence is recorded below. This row migration preserves the earlier independent content judgements and does not by itself establish the broader reader-scale verdict.

| route_id | route tier | concept_id | explanation locator | example/action locator | interpretation locator | limitation locator | evidence revision | reviewer | status | finding | scope decision |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GI-PRICING | primary | GI-C01 | primer_general_insurance/primer_general_insurance.md:5 | primer_general_insurance/primer_general_insurance.md:13 | primer_general_insurance/primer_general_insurance.md:13 | primer_general_insurance/primer_general_insurance.md:13 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |
| GI-PRICING | primary | GI-C02 | primer_general_insurance/primer_general_insurance.md:19 | primer_general_insurance/primer_general_insurance.md:21 | primer_general_insurance/primer_general_insurance.md:21 | primer_general_insurance/primer_general_insurance.md:21 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |
| GI-PRICING | primary | GI-C03 | primer_general_insurance/primer_general_insurance.md:23 | primer_general_insurance/primer_general_insurance.md:29 | primer_general_insurance/primer_general_insurance.md:35 | primer_general_insurance/primer_general_insurance.md:37 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |
| GI-PRICING | primary | GI-C04 | primer_general_insurance/primer_general_insurance.md:53 | primer_general_insurance/primer_general_insurance.md:53 | primer_general_insurance/primer_general_insurance.md:53 | primer_general_insurance/primer_general_insurance.md:53 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |
| GI-PRICING | primary | GI-C05 | primer_general_insurance/primer_general_insurance.md:221 | primer_general_insurance/primer_general_insurance.md:227 | primer_general_insurance/primer_general_insurance.md:227 | primer_general_insurance/primer_general_insurance.md:227 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |
| GI-PRICING | primary | GI-C06 | primer_general_insurance/primer_general_insurance.md:25 | primer_general_insurance/primer_general_insurance.md:67 | primer_general_insurance/primer_general_insurance.md:67 | primer_general_insurance/primer_general_insurance.md:67 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |
| GI-PRICING | primary | GI-C07 | primer_general_insurance/primer_general_insurance.md:71 | primer_general_insurance/primer_general_insurance.md:211 | primer_general_insurance/primer_general_insurance.md:211 | primer_general_insurance/primer_general_insurance.md:73 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |
| GI-PRICING | primary | GI-C08 | primer_general_insurance/primer_general_insurance.md:225 | primer_general_insurance/primer_general_insurance.md:231 | primer_general_insurance/primer_general_insurance.md:231 | primer_general_insurance/primer_general_insurance.md:233 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Previously missing actions re-reviewed at 95–101, 424 and 879–885; see current challenge evidence below. | Retain primary scope. |
| GI-RESERVING | primary | GI-C09 | primer_general_insurance/primer_general_insurance.md:362 | primer_general_insurance/primer_general_insurance.md:364 | primer_general_insurance/primer_general_insurance.md:364 | primer_general_insurance/primer_general_insurance.md:362 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |
| GI-RESERVING | primary | GI-C10 | primer_general_insurance/primer_general_insurance.md:368 | primer_general_insurance/primer_general_insurance.md:372 | primer_general_insurance/primer_general_insurance.md:376 | primer_general_insurance/primer_general_insurance.md:386 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |
| GI-RESERVING | primary | GI-C11 | primer_general_insurance/primer_general_insurance.md:390 | primer_general_insurance/primer_general_insurance.md:390 | primer_general_insurance/primer_general_insurance.md:392 | primer_general_insurance/primer_general_insurance.md:392 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |
| GI-RESERVING | primary | GI-C12 | primer_general_insurance/primer_general_insurance.md:396 | primer_general_insurance/primer_general_insurance.md:402 | primer_general_insurance/primer_general_insurance.md:404 | primer_general_insurance/primer_general_insurance.md:404 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |
| GI-CAT | primary | GI-C13 | primer_general_insurance/primer_general_insurance.md:851 | primer_general_insurance/primer_general_insurance.md:853 | primer_general_insurance/primer_general_insurance.md:857 | primer_general_insurance/primer_general_insurance.md:853 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |
| GI-CAT | primary | GI-C14 | primer_general_insurance/primer_general_insurance.md:895 | primer_general_insurance/primer_general_insurance.md:1674 | primer_general_insurance/primer_general_insurance.md:1676 | primer_general_insurance/primer_general_insurance.md:1676 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |
| GI-CAT | primary | GI-C15 | primer_general_insurance/primer_general_insurance.md:867 | primer_general_insurance/primer_general_insurance.md:1674 | primer_general_insurance/primer_general_insurance.md:1678 | primer_general_insurance/primer_general_insurance.md:1678 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Previously missing actions re-reviewed at 95–101, 424 and 879–885; see current challenge evidence below. | Retain primary scope. |
| GI-RISK | primary | GI-C16 | primer_general_insurance/primer_general_insurance.md:1129 | primer_general_insurance/primer_general_insurance.md:1139 | primer_general_insurance/primer_general_insurance.md:1141 | primer_general_insurance/primer_general_insurance.md:1176 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |
| GI-RISK | primary | GI-C17 | primer_general_insurance/primer_general_insurance.md:1204 | primer_general_insurance/primer_general_insurance.md:1166 | primer_general_insurance/primer_general_insurance.md:1170 | primer_general_insurance/primer_general_insurance.md:1170 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Previously missing actions re-reviewed at 95–101, 424 and 879–885; see current challenge evidence below. | Retain primary scope. |
| GI-RISK | primary | GI-C18 | primer_general_insurance/primer_general_insurance.md:1160 | primer_general_insurance/primer_general_insurance.md:1162 | primer_general_insurance/primer_general_insurance.md:1162 | primer_general_insurance/primer_general_insurance.md:1162 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |
| GI-REF | reference-only | GI-C19 | primer_general_insurance/primer_general_insurance.md:2049 | primer_general_insurance/primer_general_insurance.md:2051 | primer_general_insurance/primer_general_insurance.md:2051 | primer_general_insurance/primer_general_insurance.md:2051 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | not-checked | Reference-only specialist-boundary transfer not fully reviewed. | Retain reference-only scope. |
| GI-PRICING | primary | GI-C20 | primer_general_insurance/primer_general_insurance.md:77 | primer_general_insurance/primer_general_insurance.md:77 | primer_general_insurance/primer_general_insurance.md:79 | primer_general_insurance/primer_general_insurance.md:79 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |
| GI-RESERVING | primary | GI-C21 | primer_general_insurance/primer_general_insurance.md:422 | primer_general_insurance/primer_general_insurance.md:422 | primer_general_insurance/primer_general_insurance.md:422 | primer_general_insurance/primer_general_insurance.md:422 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Previously missing actions re-reviewed at 95–101, 424 and 879–885; see current challenge evidence below. | Retain primary scope. |
| GI-RISK | primary | GI-C22 | primer_general_insurance/primer_general_insurance.md:1174 | primer_general_insurance/primer_general_insurance.md:1182 | primer_general_insurance/primer_general_insurance.md:1182 | primer_general_insurance/primer_general_insurance.md:1182 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |
| GI-RISK | primary | GI-C23 | primer_general_insurance/primer_general_insurance.md:1186 | primer_general_insurance/primer_general_insurance.md:1188 | primer_general_insurance/primer_general_insurance.md:1188 | primer_general_insurance/primer_general_insurance.md:1188 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |
| GI-CAT | primary | GI-C24 | primer_general_insurance/primer_general_insurance.md:1146 | primer_general_insurance/primer_general_insurance.md:1152 | primer_general_insurance/primer_general_insurance.md:1152 | primer_general_insurance/primer_general_insurance.md:1152 | b69fa2a73b61fcdf14d9340109d2c1a26976c885 | Codex | verified | Reader-facing mechanism, worked application, interpretation and limitations inspected; source and executable verification tracked separately. | Retain primary scope. |


## Historical route transitions at b69fa2a

### Historical route transitions

The following stage trace records the intermediate handoffs and their limitations. `Illustrative` means the walkthrough was reviewed without independently checking its exact printed result; the separate pinned example execution supports the assertions but is not a substitute for this teaching judgement.

| route_id | concept_id(s) | transition (from to) | linked input and reader operation | intermediate reasoning or decision | result | interpretation | material limitation | execution status | gap and reader consequence |
|---|---|---|---|---|---|---|---|---|---|
| GI-PRICING | GI-C02, GI-C03 | policies to cohort | 13–31: earn exposure and date C2 | 153–157: reported snapshot excludes late report | 1,000 policy-years and 500,000 incurred | 157: subsequent report changes snapshot | compressed identical histories | illustrative | No missing link found. |
| GI-PRICING | GI-C06, GI-C07 | historical ultimate to indication | 21, 41–47: 600,000 ultimate | remove 300,000 event, trend ordinary and add prospective mean | gross 750 and net 764.29 per policy-year | 47–55: loads and on-level comparison | stipulated trend, catalogue and treaty | illustrative | No missing link found. |
| GI-PRICING | GI-C06 | late report to re-selection | 153–157: updated incurred 540,000 | 167: old factor held fixed then alternative 1.1 | 822 sensitivity and 741 alternative | revise price under specified future dates | factor not estimated from ledger | illustrative | No missing link found. |
| GI-RESERVING | GI-C09, GI-C10 | histories to triangle | 314–322 and 362–417: dated report, payments and case estimates | latest case replaces previous; missing cells excluded | 316–324: paid/incurred triangles | 324: case outstanding is not total unpaid | compressed records and sparse cohorts | illustrative | No missing link found. |
| GI-RESERVING | GI-C11 | triangle to alternatives | 322–338: observed cells and independent prior | volume-weighted links and emerged proportion | 600,000 chain and 608,333 BF ultimate | 338: pattern and prior respond differently | zero tail and prior stipulated | illustrative | No missing link found. |
| GI-RESERVING | GI-C12 | changed process to decision | 342–350: reduced reported snapshot | stale 1.2 versus hypothetical 1.5 pattern | 160,000 versus 280,000 unpaid chain | investigate before releasing apparent surplus | alternatives are not calibrated bounds | illustrative | No missing link found. |
| GI-CAT | GI-C13 | exposures to events | 691–703: proxy and susceptibilities | multiply stipulated dimensionless factors | five annual event sets | 697–703: annual event and loss table | no physical hazard calibration or policy terms | illustrative | No missing link found. |
| GI-CAT | GI-C14, GI-C15 | events to treaty and exceedance | 705–715: event layers and yearly maximum and sum | per-occurrence recovery and strict/inclusive thresholds | 717–753: annual steps and counts | 1448–1454: unfamiliar event-year feedback | toy catalogue and treaty assumptions | illustrative | No missing link found. |
| GI-CAT | GI-C14 | omitted peril to correction | 754–760: add 150,000 event in year 2 | recalculate treaty and annual exceedance | 762–790: revised steps and 792.86 rate | aggregate and occurrence counts change differently | assumed event and frequency | illustrative | No missing link found. |
| GI-CAT | GI-C24 | historical liability to recoverable | 935–958: gross unpaid and event attribution | event layer, collection and nominal receivable | 150,000 recovery, 50,000 net unpaid | cash versus receivable reconciliation | recognition and collectability assumed | illustrative | No missing link found. |
| GI-RISK | GI-C17, GI-C18 | cash stress to decision | 960–968: dated nominal cash and funded mean | add only incremental 90,000 stress | 598,214 stressed surplus and trigger comparison | 968: monitor then pause distribution on recovery shortfall | no closing reserves or intra-period cash detail | illustrative | No missing link found. |
| GI-RISK | GI-C17 | C2 update to decision | 970–976: new paid/incurred and assumed later factor | update ultimate, ordinary loss, net rate and cash | 603,764 stressed surplus | pause distribution pending investigation | revised factor and allocation hypothetical | illustrative | No missing link found. |

This path review follows the linked synthetic case; no real portfolio, fitted catastrophe model, actual IFRS 17 balance or regulatory capital result is claimed.


## Current schema and revision binding

The current machine-shaped concept matrix and representative route traces are bound to `c79f9435fb1bf863971fe4be1fafca5478e57e3a`; historical rows remain separately preserved. All current concept statuses are **not-checked**, reflecting unfinished complete route and source review, despite the sampled passage and arithmetic checks documented above. The evidence checker requires a binary content-gate decision, so the checklist records **fail** while the review is incomplete; this is a readiness block, not a finding that every concept is defective. Structural gate remains **not-checked** and release **not-ready**. Source coverage is `none` in the current schema because the earlier complete reader pass spanned changed revisions; the mixed-revision ranges and targeted later reviews remain documented and are not represented as one complete revision-bound read.

`python3 -I maintenance/scripts/check/primer_evidence.py primer_actuarial_general_insurance/primer_actuarial_general_insurance.brief.md primer_actuarial_general_insurance/primer_actuarial_general_insurance.audit.md` and `python3 -I maintenance/scripts/check/primer_audit.py --repo-root . --project primer_actuarial_general_insurance` passed their mechanical schema, revision and locator checks on this working audit. Neither check decides semantic teaching quality, and neither replaces the outstanding complete review or authorises release. The owner must review the draft before a PR is created.

## Final independent reader review of `c79f943`

The reviewer subsequently read the entire 2,202-line source at SHA-256 `3b30205e4d78d44379f5adb024d338f8e080ef114afb6087af0bb158a2b586c6` in the exact contiguous batches recorded in the outline coverage field; none was truncated. The source hash remained the same when checked after the read. The full 552-line brief and 179-line case contract were read separately. The earlier mixed-revision read, unfinished-check statements and withdrawn historical passes above remain the record of their respective stages; this review supersedes their current-source reading and primary-content decisions only. The reader promise, original and expanded outlines, route matrix, proposed fixture handoffs and current scope were compared with the source. User acceptance of the draft remains a separate decision.

The current 24-concept challenge table and four-locator matrix above record the primary concept mechanisms, actions, answers and limits. The following separately assesses distinct actions that would otherwise be hidden by a concept-level row. Each is a reader-created challenge to the actual teaching, not a claim that the programmes were independently executed by this reviewer.

| Material action | Evidence and challenge → answer or decision; limit |
|---|---|
| Operational reconciliation and late report | 23–49 and 217–219: keep the December extract at 500 incurred; the later £10 paid plus £30 case raises the February snapshot to 540. A missing cash entry is assigned for investigation. The roles and deadline are hypothetical. |
| Mix versus underwriting improvement | 95–105: reversing the segment proportions changes the average from 260 to 140 while segment costs remain 100 and 300; investigate the mix before claiming better underwriting. Prospective mix is assumed. |
| Selection and market cycle | 109–113: 80/20 versus 20/80 renewal gives costs 140 and 260; the mix itself does not prove adverse selection. Investigate risk-related take-up and market evidence; the cycle is not deterministic. |
| On-level, loss-ratio and unusual loss | 79–91, 223–225 and 1896–1898: re-rate comparable exposures to current rates and compare the permissible loss ratio; repair 600 + 200 by replacing the 300 historical event, giving 500. The trend and prospective allowance are stipulated. |
| Sampling stability and biased complement | 245–255: blending hypothetical 0/1,200 group outcomes with a fixed 400 complement at weight 0.25 gives 300/600, mean 450 and variance 22,500; the lower variance coexists with bias against assumed truth 600. This does not determine an optimal or fair weight. |
| Reporting slowdown and independent reserve practice | 486–506 and 1892–1894: old versus hypothetical slower patterns produce different chain-ladder/BF estimates; do not release funds solely from the old pattern. Alternative factors are sensitivities, not a validated range. |
| Expense categories and salvage | 524–526: the £8 claim-specific and £12 shared expense components are the £20 allowance, not a second allowance; separately collectible £10 salvage leads to £210 including expenses. Accounting allocation and collectability vary. |
| Policy terms, occurrence cap and reinstatement | 969–991: apply deductible and limit to each location, then the treaty to each occurrence; distinguish a stipulated annual cap from one restoration of an exhausted layer. Wording and timing can change the outcome. |
| Missing peril, uncertainty and model validation | 1046–1092: adding a stipulated £150 event changes year-two gross and recovery and the annual aggregate count; matched total predictions can hide period residuals. The scenario and three invented periods cannot validate a rare-event model. |
| Recovery allocation and cash timing | 1280–1286: reducing event allocation lowers hypothetical recovery from 150 to 140 without changing gross unpaid; a delayed 140 receivable leaves less horizon cash even when fully collectible. Nominal recognition is assumed. |
| Stress, accounting boundary and monitoring | 1253–1276 and 1290–1352: compare quantile with funded mean, add only the incremental catastrophe stress, distinguish nominal unpaid from reporting and prudential measures, and update the C2 management decision. These are not IFRS or SCR calculations. |
| Combined liquidity and unfamiliar transfer | 1320–1332 and 1872–1884: asset maturity and recoveries occur after a claim-date floor breach; in the new book a 30 facility restores the floor but repaying it fully on receipt would breach it. Facility availability and dates are stipulated. |
| Independent exposure and reporting practice | 1888–1894: 1.5 policy-years, incurred 70, broad IBNR 30 and unpaid 60; compare old and slower patterns using both methods before a release. Earning convention and factors are assumptions. |

The four primary route paths are shown in the current transition table, with execution status `illustrative` and explicit period, basis and assumption limits. The source follows records → triangles → selected historical ultimate → catastrophe-normalised prospective price → treaty and annual retained loss → labelled stress and updated decision. Separate transfer cases use new records or event years and explain the corrective operation; the independently stipulated future catastrophe mean is not inferred from the three-year transfer catalogue. The source-level section-boundary decisions above retain nine useful landmarks; complete inline listings remain a navigation cost mitigated by skip links and actual HTML tabs. The reviewer judges the bounded foundational reader journey and current primary concept/action evidence sufficient for a content pass, not a claim of comprehensive actuarial practice, calibrated model performance or professional sign-off. The reader's requested decision on whether the depth is right is still outstanding.

Source assurance is risk-selected. The earlier `01a373f` time-sensitive/jurisdictional sweep and direct ASOP 12, CAS and NAIC samples are historical evidence recorded above; the `b69fa2a` source-note change was separately assessed, and the current additions are explicitly stipulated synthetic calculations and figures, not a new local-law assertion. This reviewer did not repeat every external source visit, certify legal applicability, or claim complete source PDFs. The inaccessible CAS full article and indexed FEMA access remain qualified in the source. Those limits qualify the content decision rather than establish an error in a cited claim.

For `c79f943`, the integrator reported the final HTML's 13-pair browser checks, keyboard and inactive-fragment interactions and no-JavaScript fallback; a separate visual reviewer reported final PDF sampling, and pinned build, correspondence, scoped render QA and examples were reported as recorded above. The reviewer independently checked the exceedance figure and source/HTML heading comparator, but did not repeat the browser test or screen-reader traversal. The PDF is untagged. These are scoped observations, not an accessibility certification. The current source was unchanged during the full read; a later PDF worktree change is outside this review and needs its own revision-bound QA before reliance.

**Decisions:** content gate **pass** for the stated foundational primary routes and conditional teaching; structural gate **pass** for the reviewed source boundaries and reported scoped final rendered evidence; release **not-ready** pending the owner's draft review and any final checks required on a future PR head. No PR may be created until the owner has reviewed the proposed draft. The content/structural decisions do not certify every external claim, assistive-technology behaviour, calibrated model or regulatory applicability, and they do not supersede prior negative workflow-test evidence.

## Scoped revision review: 16a6bef

The independent reviewer /root/examples inspected changed plots and workflows for GI-PRICING C02–08 and C20, GI-RESERVING C09–12 and C21, GI-CAT C13–15 and C24, and GI-RISK C16–18 and C22–23. No numerical error was found in that scope. This was not a whole-document review. Reference-only C19 was unchanged and not re-audited. The earlier full c79f943 review is retained as historical evidence only where passages remain unchanged; individual current locator mappings and unaffected claims need reconciliation. Content and structural gates are not checked for the revised whole document; release remains not-ready pending the user's review.

The implementation reports all 26 Python/R examples and the additional figure-data check passed; the latter compares only catastrophe event values and incurred development, not all figures or image freshness. Browser checks covered 13 paired language groups; sampled PDF pages were 10–13, 30–31, 36–37, 65–67 and 77–78. Page 10 retains whitespace. The runner suite passed nine tests. The PDF is untagged and screen-reader testing was not performed. The process probe used manual, non-blind application to af459cb; it is not evidence of native skill activation. No full external-source reconfirmation is claimed.

## Independent revision review: ebea799

Reviewer /root/examples read the 16a6bef source in complete contiguous batches 1–2505, then reread the exact pricing and reserving corrections and final lines 2506–2511 at ebea799. This mixed-revision review concluded the bounded content and structure were sound and reviewed C01–18 and C20–24; specialist reference-only C19 was not checked. This is not a single-revision contiguous full read, independent external-source reconfirmation, execution, or assistive-technology review. The reviewer independently checked the current machine-row semantic locators above.

All 26 Python/R examples and the chart data check ran at 16a6bef; changed pricing-r and reserving-r were rerun after the fixes. HTML tabs and sampled PDF pages were checked at 16a6bef before those fixes. The final render was rebuilt after the fixes, but final browser and PDF visual QA remain outstanding. The chart check covers catastrophe events and incurred development only. PDF is untagged and screen-reader testing remains unperformed. Release remains not-ready pending the user's review; no PR has been authorised.

Current illustrative route transitions reviewed: pricing 19–25 → 83–89 → 97–99 → 252–254 and 272; reserving 512–514 → 518–530 → 544–546 → 556–558 and 566–574; catastrophe 1112–1128 → 1134 → 1160–1166 and 1202–1206 → 1250–1254; risk 1450–1456 → 1460–1466 → 1472–1478 → 1480–1484 and 1522. Each has the synthetic-case limits described in the source.

At ebea799 the final render-qa passed, and the final HTML browser check passed all 13 paired groups, 26 tab selections, sampled keyboard and inactive-fragment navigation, and no-JavaScript visibility. The targeted corrected R examples passed in their pinned runtime. The PDF visual sample remains bound to 16a6bef; a final-revision visual sample is outstanding.

Final PDF visual sampling at ebea799: independent reviewer inspected pages 17–19 (pricing), 27–29 (experience), 41–43 (reserving), and plots on 10–11, 31 and 36. Labels, code and sampled breaks were clean without clipping; page 10 whitespace remains advisory. This is not a full PDF or accessibility review. Reviewer /root/examples assessed the bounded structure as sound using the mixed-revision full reader pass described above. The structural gate remains not-checked under the audit's requirement for a contiguous complete read of the final source revision; the mixed-revision review is recorded rather than presented as that read. Release remains not-ready pending the user's review.


## Historical concept matrix at ebea799

The following rows retain their historical revision and verdicts; they are not current approvals.

| route_id | route tier | concept_id | explanation locator | example/action locator | interpretation locator | limitation locator | evidence revision | reviewer | status | finding | scope decision |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GI-PRICING | primary | GI-C01 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:13 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:13 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:13 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-PRICING | primary | GI-C02 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:19 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:21 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:21 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:21 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-PRICING | primary | GI-C03 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:23 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:27 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:37 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:23 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-PRICING | primary | GI-C04 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:57 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:57 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:57 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:57 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-PRICING | primary | GI-C05 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:69 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:73 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:77 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:73 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-PRICING | primary | GI-C06 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:25 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:83 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:83 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:83 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-PRICING | primary | GI-C07 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:87 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:87 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:93 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:87 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-PRICING | primary | GI-C08 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:266 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:284 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:286 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:286 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-RESERVING | primary | GI-C09 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:512 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:514 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:514 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:512 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-RESERVING | primary | GI-C10 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:518 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:522 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:530 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:540 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-RESERVING | primary | GI-C11 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:530 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:544 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:546 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:546 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-RESERVING | primary | GI-C12 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:550 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:556 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:558 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:558 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-CAT | primary | GI-C13 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1112 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1114 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1116 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1114 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-CAT | primary | GI-C14 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1160 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1160 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1162 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1162 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-CAT | primary | GI-C15 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1128 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1134 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1134 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1134 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-RISK | primary | GI-C16 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1429 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1435 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1435 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1435 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-RISK | primary | GI-C17 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1522 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1480 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1484 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1484 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-RISK | primary | GI-C18 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1446 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1450 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1454 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1456 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-REF | reference-only | GI-C19 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1112 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1138 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1140 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1140 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | not-checked | Specialist reference route not fully audited. | Retain existing scope. |
| GI-PRICING | primary | GI-C20 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:97 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:99 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:99 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:99 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-RESERVING | primary | GI-C21 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:592 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:594 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:594 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:594 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-RISK | primary | GI-C22 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1488 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1494 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1494 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1494 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-RISK | primary | GI-C23 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1500 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1502 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1502 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1502 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |
| GI-CAT | primary | GI-C24 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1462 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1460 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1464 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1462 | ebea799c0ebfa7a045a83ff3424ee0471d729605 | examples | verified | Independently reviewed at current source with mixed-revision full read; see revision review. | Retain existing scope. |

## Revision boundary: b3c6332

The owner identified superficial tidyverse and pandas use after the earlier M2
review. That review failed to recognise material reader-facing weaknesses in
the data flow; its earlier approval is withdrawn for the revised code. The
shared guidance was strengthened to review each language's journey from input
through transformations to named results and interpretation, while allowing
reasoned scalar or stateful exceptions. No claim is made that this change has
been proven to prevent future misses or that native skill activation was tested.

Independent reviewers `/root/r_review` and `/root/python_review` inspected the
revised named-table flows and reported that their earlier material findings were
addressed. This is a bounded style review, not certification of every example
or a complete current-source audit. `/root/content_review` checked the arithmetic
of the new two-location bridge and capital/tail example and the HTML heading
link destinations; sampled PDF pages 17–18, 49–50 and 67–68 were inspected. No
full-source re-audit or screen-reader review is claimed; the PDF remains untagged.

The integrator reports all 26 standalone examples and the scoped figure-data
check passed, as did source-to-script correspondence. The final browser check
covered 13 paired groups, tab selection, sampled keyboard and inactive-fragment
navigation, and no-JavaScript visibility. These checks do not establish that
prose teaches, that all sources are current, or that assistive technology works.
Earlier review and execution evidence remains bound to its stated revisions.

Current primary concept rows are **not-checked**, with historical locators only
as navigation candidates. The binary content gate is **fail** because required
review is incomplete, not because every concept is defective. The structural
gate is **not-checked**; release is **not-ready** pending the complete re-audit
and the owner's review. No PR is authorised before that review.


## Revision boundary: 688433b

Independent reviewer `/root/r_review` read source `b3c6332` lines 1–2530 in
contiguous non-truncated batches, then inspected the exact subsequent year-label
corrections. The reviewer found no further issue in the bounded reader journey
and assessed the changed R and Python code against M2. This mixed-revision read
is not a contiguous full read of `688433b`; current concept locators have not
been individually reconciled. The current matrix therefore remains
**not-checked**, with its locators serving only as navigation candidates.

The full audit found that Python catastrophe, pricing and model-risk examples
labelled event years 0–4 while the prose and R use 1–5, and Python event-transfer
used 0–3 while its paired example uses 1–4. At `688433b` those examples and the
figure-data check use matching year labels; year 1 is explicitly zero-event and
year 4 contains the two-event case. The integrator reports all 26 standalone
examples ran before the correction, followed by reruns of the four affected
Python examples and the figure-data check; source-to-script correspondence
passed. The final HTML browser check passed the 13 paired tabs, sampled keyboard
and fragment navigation, and no-JavaScript visibility. These checks do not
establish complete teaching or accessibility. Final PDF visual review remains
pending.

The binary content gate is **fail** while individual current concept locators
and full final-revision review remain incomplete; this is a review boundary, not
a claim that every concept is defective. Structural gate **not-checked**;
release **not-ready** pending those reviews and the owner's draft review.
Historical evidence retains its original revision and does not become current
merely by rebinding this record. No PR is authorised before owner review.


## Revision boundary: 85dd5dc

The changes since `688433b` wrap long published code lines; numerical
behaviour and explanatory scope are unchanged. The earlier mixed-revision full
reader pass and scoped data and code reviews remain historical evidence. No
contiguous whole-source read at `85dd5dc` or current concept-locator
reconciliation is claimed; current rows remain **not-checked**, with old
locators used only as navigation candidates.

The integrator reports all affected Python and R scripts passed in pinned
runtimes after wrapping, and source-to-script correspondence passed. The final
HTML browser test passed all 13 paired groups, sampled keyboard and inactive
fragment navigation, and no-JavaScript visibility. An independent final PDF
sample inspected catastrophe pages 62–65, model-risk 82–84, event-transfer
90–91, and pricing 17–19 without finding clipping. This is a sample, not a
whole-PDF or assistive-technology review. Screen-reader testing remains
unperformed, and the PDF is untagged.

The content gate remains **fail** because required current-revision review is
incomplete; this does not assert every concept is defective. The structural
gate remains **not-checked**, and release is **not-ready** pending the remaining
review and the owner's draft review. No PR is authorised before owner review.


## Independent reader review: 7117329

Independent reviewer `/root/r_review` read source lines 1–2583 contiguously in
non-truncated batches at `7117329`. The reviewer found no further substantive
source, content or idiomatic-code M2 issue within the bounded foundational
reader journey. The reviewer did not independently execute examples or assess
assistive-technology behaviour. The reference-only specialist route GI-C19 was
not assessed as a complete specialist-transfer route.

The reader identified these current concept ranges: C01 5–13, C02 19–21,
C03 23–37, C04 57, C05 69–79, C06 25 and 83, C07 87–99, C08 264–298,
C09 523–525, C10 529–551, C11 543–557, C12 561–585, C13 1143–1157,
C14 1191–1236, C15 1159–1183, C16 1463–1478, C17 1516–1522 and
1554–1570, C18 1480–1494, C19 recognition boundary 1143–1147 and 1169–1175,
C20 95–99, C21 601–605, C22 1524–1536, C23 1538–1552 and C24 1496–1504.
These are reviewed ranges, not independently reconciled explanation, action,
interpretation and limitation slots. The machine-shaped matrix remains
**not-checked**, with its earlier locators as navigation candidates; a complete
slot-by-slot reconciliation remains outstanding.

Earlier user feedback identified superficial tidyverse and pandas flows;
subsequent revision and independent code review are recorded above. The
full audit also found Python's zero-based event-year labels diverged from the
prose and R; these were corrected at `688433b`. A later review found the same
issue in pricing R, corrected at `7117329`. The integrator reports the corrected
pricing R example passed in its pinned runtime, the other examples passed
before that last correction, and code correspondence passed after it.

Final PDF visual sampling covered pricing pages 13–14 and 17–20. Earlier-revision
samples covered catastrophe 62–65, model-risk 82–84 and event-transfer 90–91;
they are not final-revision visual evidence. The integrator reports final `7117329` browser checks passed all 13 paired
groups, 26 tab selections, sampled keyboard and inactive-fragment navigation,
and 26 labelled no-JavaScript blocks. Neither sample is a whole-PDF or
screen-reader review.

The binary content gate is **fail** while individual concept slots and other
required evidence remain unreconciled; this is a review boundary, not a finding
that every concept is defective. The structural gate remains **not-checked**
for the incomplete final rendered/structural assessment. Release remains
**not-ready** pending those checks and the owner's draft review; no PR is
authorised before the owner has reviewed the proposed draft.


### Current concept-slot reconciliation at 7117329

Reviewer `/root/r_review` independently checked the explanation, action,
interpretation and limitation locators for every primary concept in the matrix
above against `7117329`. The reviewer found the bounded foundational teaching
supported; GI-C19 remains reference-only not-checked for full specialist
transfer, although its recognition boundary was inspected. This content
judgement does not claim independent external-source, execution or rendered
verification. The complete contiguous source read and scoped output evidence
are recorded in the preceding revision boundary.

The binary content gate is **pass** for the independently reviewed bounded
primary teaching. The structural gate remains **not-checked** pending a
complete current structural boundary and rendered-contents assessment. Release
remains **not-ready** pending that assessment and the owner's draft review; no
PR is authorised before that review. The previous incomplete-review decisions
above remain historical evidence of their respective review stages.


### Current structural boundary review at 7117329

Independent reviewer `/root/r_review` inspected the current nine H2 headings,
all eight adjacent boundaries, the actual HTML contents (lines 656–776), its
opening and PDF extracted text on pages 1–3. All nine headings were present in
the inspected contents. The reviewer retained each boundary for the following
reader task, while recognising that complete code listings add navigation cost:

| Boundary and current source | Independent decision and reason |
|---|---|
| Orientation 3–13 → policy 17–23 | Retain: a reader map precedes the insurance contract and records. |
| Policy 17–53 → frequency 55–79 | Retain: earned exposure feeds probability, but the records and distribution serve distinct tasks. |
| Frequency 55–79 → pricing 81–99 | Retain: distribution and tail interpretation precede a prospective premium decision. |
| Pricing 81–518 → reserving 519–606 | Retain: future cover and unpaid historical claims have different time bases. |
| Reserving 519–1140 → catastrophe 1141–1157 | Retain: claim development and event aggregation answer different questions. |
| Catastrophe → financial decisions 1463–1479 | Retain: event and treaty modelling feeds decisions with distinct financial horizons. |
| Financial decisions 1463–2059 → synthesis 2060–2236 | Retain: worked decisions precede unfamiliar practice and feedback. |
| Synthesis 2060–2572 → reading 2573–2583 | Retain: practice and curated sources are distinct destinations. |

The structural gate is **pass** for this scoped boundary and contents review.
The review does not certify screen-reader behaviour, complete visual quality or
all sources; final PDF sampling is recorded separately above. The preceding
not-checked decisions are historical stages, not current gate conclusions.
The independently reviewed bounded content gate remains **pass**. Release is
**not-ready** pending the owner's draft review; no PR is authorised before that
review.


## Historical depth matrix at c4e6ba6

This matrix is historical; its locators and verdicts are not current approvals.

| route_id | route tier | concept_id | explanation locator | example/action locator | interpretation locator | limitation locator | evidence revision | reviewer | status | finding | scope decision |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GI-PRICING | primary | GI-C01 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:5 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:13 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:13 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:13 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | verified | Prose and unfamiliar reader action reviewed within foundational scope. | Retain bounded teaching. |
| GI-PRICING | primary | GI-C02 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:19 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:21 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:21 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:21 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | verified | Prose and unfamiliar reader action reviewed within foundational scope. | Retain bounded teaching. |
| GI-PRICING | primary | GI-C03 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:23 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:43 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:43 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:23 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | gap | Primary code journey has a reader-facing output or flow gap; see current findings. | Repair and re-review. |
| GI-PRICING | primary | GI-C04 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:57 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:57 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:57 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:57 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | verified | Prose and unfamiliar reader action reviewed within foundational scope. | Retain bounded teaching. |
| GI-PRICING | primary | GI-C05 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:69 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:73 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:77 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:73 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | verified | Prose and unfamiliar reader action reviewed within foundational scope. | Retain bounded teaching. |
| GI-PRICING | primary | GI-C06 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:25 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:83 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:83 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:83 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | gap | Primary code journey has a reader-facing output or flow gap; see current findings. | Repair and re-review. |
| GI-PRICING | primary | GI-C07 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:87 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:87 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:89 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:87 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | verified | Prose and unfamiliar reader action reviewed within foundational scope. | Retain bounded teaching. |
| GI-PRICING | primary | GI-C08 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:343 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:361 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:363 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:365 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | verified | Prose and unfamiliar reader action reviewed within foundational scope. | Retain bounded teaching. |
| GI-RESERVING | primary | GI-C09 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:687 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:689 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:689 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:687 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | verified | Prose and unfamiliar reader action reviewed within foundational scope. | Retain bounded teaching. |
| GI-RESERVING | primary | GI-C10 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:693 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:697 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:703 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:705 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | gap | Primary code journey has a reader-facing output or flow gap; see current findings. | Repair and re-review. |
| GI-RESERVING | primary | GI-C11 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:705 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:719 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:721 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:721 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | gap | Primary code journey has a reader-facing output or flow gap; see current findings. | Repair and re-review. |
| GI-RESERVING | primary | GI-C12 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:725 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:731 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:733 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:733 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | verified | Prose and unfamiliar reader action reviewed within foundational scope. | Retain bounded teaching. |
| GI-CAT | primary | GI-C13 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1506 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1510 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1510 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1508 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | verified | Prose and unfamiliar reader action reviewed within foundational scope. | Retain bounded teaching. |
| GI-CAT | primary | GI-C14 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1556 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1556 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1558 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1558 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | gap | Primary code journey has a reader-facing output or flow gap; see current findings. | Repair and re-review. |
| GI-CAT | primary | GI-C15 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1524 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1528 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1528 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1530 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | verified | Prose and unfamiliar reader action reviewed within foundational scope. | Retain bounded teaching. |
| GI-RISK | primary | GI-C16 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1872 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1880 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1884 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1872 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | verified | Prose and unfamiliar reader action reviewed within foundational scope. | Retain bounded teaching. |
| GI-RISK | primary | GI-C17 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1967 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1925 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1929 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1929 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | verified | Prose and unfamiliar reader action reviewed within foundational scope. | Retain bounded teaching. |
| GI-RISK | primary | GI-C18 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1889 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1893 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1897 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1901 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | verified | Prose and unfamiliar reader action reviewed within foundational scope. | Retain bounded teaching. |
| GI-REF | reference-only | GI-C19 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1506 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1537 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1537 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1506 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | not-checked | Specialist fitting not assessed. | Reference-only. |
| GI-PRICING | primary | GI-C20 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:97 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:99 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:99 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:99 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | verified | Prose and unfamiliar reader action reviewed within foundational scope. | Retain bounded teaching. |
| GI-RESERVING | primary | GI-C21 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:769 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:769 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:769 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:769 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | verified | Prose and unfamiliar reader action reviewed within foundational scope. | Retain bounded teaching. |
| GI-RISK | primary | GI-C22 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1933 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1941 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1941 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1941 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | verified | Prose and unfamiliar reader action reviewed within foundational scope. | Retain bounded teaching. |
| GI-RISK | primary | GI-C23 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1945 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1947 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1947 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1947 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | verified | Prose and unfamiliar reader action reviewed within foundational scope. | Retain bounded teaching. |
| GI-CAT | primary | GI-C24 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1905 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1905 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1905 | primer_actuarial_general_insurance/primer_actuarial_general_insurance.md:1905 | c4e6ba6e0d1d48c2336e29629e405af6be21a636 | independent content reviewer | verified | Prose and unfamiliar reader action reviewed within foundational scope. | Retain bounded teaching. |


## Current structural boundary assessment at f432e89

Independent review retained the ten top-level sections: orientation precedes
policy records; policy exposure precedes frequency; frequency precedes pricing;
pricing concerns future cover while reserving concerns incurred obligations;
reserving precedes catastrophe events and treaties; catastrophe precedes the
compound/credibility/layer case; that case precedes financial purposes and
funding; financial decisions precede unfamiliar practice; and practice precedes
references. The rendered HTML contents contains the ten numbered sections and
nested headings; the advisory outline comparison found no differences. The
section-seven narrative link follows its three calculations. This is a scoped
source and navigation pass, not an assistive-technology or exhaustive PDF claim.

## Final automated audit at `07be3ca`

At HEAD `07be3ca`, with source revision `f432e89`,
`just primer-audit primer_actuarial_general_insurance` completed with exit
status 0. The evidence check, all 34 standalone examples and two figure checks,
pinned rebuild, render QA, freshness and scoped offline link checks passed.
Markdown lint reported five existing advisory MD051 code-fragment warnings;
the actual rendered fragments were checked in the browser. The rebuild changed
the PDF binary, and the original committed PDF that had already been visually
reviewed was restored afterwards. This is not a claim of byte-identical PDF
reproduction. The bounded content and structural passes remain as recorded;
release remains **not-ready** pending the owner's draft review. The automation
does not substitute for the independent content, visual or accessibility
judgements recorded above.

## Independent reader review in progress — 17 December 2026

**Status: content gate not established; release not-ready.** This review is
against an uncommitted working tree, not a clean revision. At the time of this
inspection the source SHA-256 was
`d973565b1ffdc7aa1a178fa932435e851d9ed58a39b4f5d8ca1583ac525c38e0` and
brief SHA-256 was
`62e4ea454b5abb885c07a861492e5064ee9245a5318608fef142667ae817dfd8`;
HEAD remained `06c564e`. These hashes identify inspected files only, not a
commit or all supporting scripts and figures. Concurrent work may make this
assessment stale. Reconcile all evidence to the final committed revision.

The review inspected the source diff and sampled the full-document prose and
reader journey, with focused scrutiny of the new policy, pricing, reserving,
catastrophe and financial passages and scripts. The whole-source prose extract
was truncated by the review tool; the complete source, all code fences, the
full brief's route/concept inventory, unfamiliar challenges and every row of
prior audit evidence were not independently reviewed here. This is not the
whole-document or route-by-route pass required for readiness. Prior checks
above describe older revisions and do not establish this working tree's
rendering, execution or content correctness.

### Reader findings and dispositions

- **Expand and integrate — policy case and decisions.** The individual tables,
  dated snapshots, 300-policy generator and pricing/reserving demonstration
  at source lines 29–74 and the dated shared-event calculation around line 453
  make records and transformations visible. The decision discussion at lines
  520–524 explicitly treats the event as a separate stress; the following
  1,000-policy case is a different fixture. Those qualifications avoid false
  reconciliation, but the new book does not yet carry one numerical decision
  from individual records through pricing, reserving, reinsurance and funding.
  The reader can inspect individual operations but cannot reproduce a fully
  connected management decision from that one book. Complete the linked case or
  record a specific scope decision against the updated user request.
- **Consolidate and develop — overall structure.** The new short snippets are
  staged with language labels and explicit dependencies, and compound risk has
  clearer subheadings. However, the source still contains large late sections
  of mixed executable checks (around lines 1623, 1862, 4465 and 4688); their
  relationship to the main teaching route remains difficult to follow. Review
  each major section's teaching job, application and limits in a complete
  reader-scale pass; move or group checks without deleting substantive material.
- **Expand or explicitly scope — syllabus coverage.** The new products,
  long-tail, reinsurance/account and climate material improves breadth, but the
  current comparison is targeted, not a complete IFoA objective/sub-objective
  mapping; wider actuarial core and other professional bodies are unchecked.
  A mapped topic is not necessarily a taught reader action. Complete the
  promised source-bound comparison and make explicit scope decisions rather
  than claiming comprehensive syllabus coverage.
- **Recheck practical code and artefacts.** Sampled calculations gave the
  stated three-policy incurred values, deductible indication, Q2 triangle
  projection and event/layer recoveries; the occurrence example now states its
  availability and reinstatement assumptions. This is a reading and arithmetic
  sample, not execution or a complete independent numerical verification.
  Re-run the paired scripts, their source correspondence and figure checks on
  the final revision; inspect actual HTML tabs and PDF, plus whitespace and
  explanatory comments across all examples. The earlier released-output QA
  does not carry forward to changed inputs.

No new passing route/concept statuses are asserted. Preserve existing stable IDs
and assess all primary and alternative rows, including transitions, evidence
locators, unfamiliar challenges and material limitations, against the final
source and brief before claiming a content pass. User review of the final
proposed draft is required before creating a PR; merge also requires approval.

### Follow-up on decision and presentation

At lines 520–524 the management meeting correctly warns that the 300-policy
book's indication, the earlier Q2 reserve and the separate catastrophe stress
cannot simply be combined. It then asks for further evidence instead of making
and updating a reproducible decision from matched inputs. In particular, the
£2,015 indication at line 60, £19,237 Q2 unpaid at line 74 and £700 event
retention at line 455 are different measures and dates; a reader cannot treat
them as a single balance. A worked decision needs deliberately aligned data,
dates and assumptions, an explicit action, a changed observation and a
re-evaluation, or a documented narrowing of the reader promise. At line 526,
“The case begins” introduces the separate 1,000-policy example directly after
the new decision: label the change of fixture before presenting its numbers.

The representative remaining mixed-code headings in this source revision are
“Model and Decision Sensitivity Checks” (3626), “Credibility and Recovery
Timing Checks” (3882), “Checks for the Additional Teaching Cases” (4465), and
“Testing Policy Terms, Treaty Limits and Liquidity” (4688); the earlier line
numbers were approximate and should not be used as evidence locators. The
extract of lines 550–2500 was also truncated, so the complete continuous
reader-scale pass remains outstanding. This further inspection found material
explanation and worked comparisons in the pricing, paid/incurred and reserve
uncertainty passages; it does not support treating those sections as shallow
solely because code is lengthy.

### Follow-up on matched event-funding decision

The revised, still uncommitted source inspected for this follow-up has SHA-256
`c94506750ca542df823e82181732354e6e1911e484fabbcf6b416f5e381ed38e`;
the brief remains
`62e4ea454b5abb885c07a861492e5064ee9245a5318608fef142667ae817dfd8`.
At lines 556–560, the new decision carries the same hypothetical event's
£1,200 gross loss and £500 treaty recovery to an explicitly stipulated cash
schedule: £1,000 starting cash, £200 funding, and £300 after recovery and debt
repayment. With only £250 recovery the closing cash is £50. The arithmetic and
sequence are consistent under the stated zero-cost, no-other-flows assumption;
the reader is told this is not the earlier pricing or reserve balance. This
addresses the specific missing event-to-funding choice, but does not make the
pricing, reserving and event scenarios one reconciled set of cash flows or
complete the overall reader audit. Inspect the associated scripts and outputs
on the final revision; this follow-up did not execute them.

The structural diff moves mix and development checks near their concepts and
splits earlier example listings into stages with explicit dependencies. It
retains explicit anchors for moved headings. This is a material improvement,
not a complete independent assessment of every section, language tab or anchor
in the rendered artefacts. Full reader-scale review and the other gates above
remain outstanding; no content or release pass is asserted.

### Later source update

The source SHA-256 at this check was
`29a39d880ee8bcb630f12a0828889f016c6400f97e3baa2455d37940a1155513`.
The transition at line 562 now explicitly identifies the 1,000-policy portfolio
as separate, resolving the ambiguity noted above. The event-funding passage at
line 560 also clarifies which recovery date is stipulated later. A further
attempt to inspect bounded source chunks was truncated at the aggregate tool
output limit. Full source and all route/concept rows remain unreviewed; no
whole-document or content pass is asserted. Recheck this hash before carrying
forward even these focused findings.

The inspected source hash `29a39d…5513` has since been verified against
commit `df90838`. This binds the focused source observations above to that
commit, but does not expand their scope or complete the unfinished route and
concept evidence review. The audit file itself is uncommitted at this point.

### Additional bounded prose review at `df90838`

The pricing passages on mix and trend (lines 807–819) provide a worked reversal,
a matched-basis rate indication and interpretation; retain that reasoning while
improving its place in the complete reader journey. The selection passage
(962–968) explains a behavioural hypothesis and distinguishes it from proof of
adverse selection. The compound and credibility route (2938–2977) works a
count–severity distribution, a precision-weighted posterior, a Bühlmann
comparison and a treaty indication, with modelling limits: retain the teaching
spine rather than treating brevity of its headings as a defect. The financial
passage (3324–3365) distinguishes purpose, a stipulated risk measure and
recoverable from cash with a date-based comparison. The subsequent sampled
management scenario explains a conditional trigger and update (3371–3383).
These are reader observations, not independent technical verification of every
claim, a full section disposition inventory or renewed row-level evidence.

Some further individually requested extracts still exceeded the tool's output
limit; only visible passages are included above. Full continuous reading,
whole-route unfamiliar challenges, stable-ID evidence and affected locators
remain open. Content and release gates remain not established and not-ready.

A further bounded read of catastrophe prose at 2591–2615 and 2654–2666 found
worked comparisons of aggregate cap and reinstatement, spatial concentration,
occurrence versus aggregate exceedance and an omitted-peril correction. Retain
these reasoning chains. The new climate subsection is a brief qualitative
branch; if promoted to a primary reader action, test whether its evidence
supports the promised application and add a worked comparison if needed. This
is not an exhaustive disposition of the catastrophe section.

### Whole-prose reader pass at `df90838`

A fenced-code-aware extraction retaining source line numbers was read in full
in eleven sequential, untruncated chunks (542 nonblank prose, heading, table and
formula lines). This covers the whole non-code narrative, not every code fence,
rendered page, technical claim, or route/concept evidence row. It does not
replace the required independent unfamiliar challenges and exact-locator
checks for all primary and alternative routes.

| Major section | Reader job and evidence | Disposition |
|---|---|---|
| Orientation | Distinguishes pricing, reserves and capital and states reader assumptions (3–15). | Retain as orientation; its connected-case claim should be read with the explicitly separate fixtures. |
| Policies and records | Policy and movement tables, dated snapshots, 300-policy case and event-to-funding choice (29–74, 466–562). | Expand integration: it supplies useful individual operations but the data-driven price and reserve are not reconciled to the hypothetical event/funding stress; keep distinctions explicit. |
| Pricing | Exposure, aggregate risk, experience adjustment, rate comparison, mix, renewal, late-report revision and credibility (596–1214). | Retain substantial reasoning and worked examples; consolidate navigation and reduce long uninterrupted listings where possible. |
| Unpaid claims | Triangle construction, paid/incurred comparison, prior, reporting slowdown, tail, Mack and guarded bootstrap (1534–2263). | Retain developed mechanisms and practical limitations; improve navigation through long paired listings without losing methods or failure cases. |
| Catastrophe and risk transfer | Event and policy terms, occurrence versus annual application, reinstatement, exceedance, omitted peril and validation (2557–2716). | Retain numerical teaching spine; expand climate branch if the brief promotes a worked climate action. |
| Compound risk, credibility and layer pricing | Compound moments, posterior and classical comparison, treaty pricing and inward reports (2938–3224). | Retain worked applications and assumptions; the inward report is an introductory toy, not a full methods comparison. |
| Financial decisions | Different measurement purposes, distribution and management buffer, recoverable timing, dated scenarios, control cycle and validation (3324–4112). | Consolidate related scenarios and long later check listings where doing so improves navigation; preserve the different dates and bases. |
| Integrated exercises | New-input pricing, reserve, treaty and cash decisions with worked answers and limits (4270–4501). | Retain exercises; consolidate long mixed verification listings at 4503 and 4726 where safe. |
| Further reading | Primary methods and contextual references (4984–4994). | Retain as reference; current source support remains subject to claim-level review. |

The narrative is substantial and contains real reasoning, applications and
limitations across all major sections; it is not uniformly shallow. The user's
concerns about policy-level practicality and structural density nevertheless
remain relevant: the 300-policy examples are not yet a fully reconciled
end-to-end pricing, reserving, reinsurance and finance case, and the long mixed
listing sections can interrupt the journey. Treat these as specific remaining
editorial and scope decisions rather than a word or heading quota.

This whole-prose pass adds no new execution, rendered-tab, accessibility,
claim-by-claim verification or stable-ID evidence. The tracked route/concept
matrix, unfamiliar challenges and source-to-evidence semantic remapping remain
unchecked in this pass. Therefore a full content gate cannot be asserted and
release remains not-ready pending those checks and owner draft review.

### Matched three-policy case and staged listings: pending correction

The uncommitted source inspected for this focused follow-up had SHA-256
`c1c29367527ff6a4bc1e80b335ce271ac199c7514d67d536c310bc80fb10340f`.
The matched bridge at lines 573–579 adds a distinct event to the three-policy
case and correctly reconciles £1,850 gross ultimate, £1,350 net ultimate,
£550 gross/net unpaid and an approximately £772.27 conditional net rate,
provided that £350 is selected as the original reported claims' ultimate. The
text identifies £350 as reported incurred, while both new scripts silently
use £350 as ultimate. State that selected no-further-development assumption
explicitly before the reconciliation; incurred is not automatically ultimate.
The £300 late claim should likewise be clearly an estimate at the year-end
valuation, not information already reported at that date. These are assumptions
for the synthetic case, not estimates inferred from its data. The event date
is within the three coverage periods; the event's £500 July recovery and
£200 facility reconcile with the year-end paid/collected basis.

The structural diff relocates and splits listings and retains prior removed
heading anchors as explicit IDs. Python and R matched-case arithmetic reads
consistently, but this review did not execute either language or inspect the
rendered anchors or all moved code. Recheck the correction, the script mappings,
outputs and final revision. No content pass is asserted; release remains
not-ready.

### Focused semantic review at `23b79d1`

Source SHA-256 `0638282cddae8ae7a6cbcc1c0339a64b1bd3b195302cedc1afaccbebef7053df`;
brief SHA-256 `dbe034f9d0df41512a6f26746a9739090c1221b11d500a5d575c6d389a21f439`.
Fresh review: the matched example at 573–579 now explicitly selects reported
incurred of £350 as ultimate without further development and treats the £300
late-report amount as an estimate rather than known observed information at
the valuation. This resolves the specific assumption defect above. The
specified £1,850 gross ultimate, £1,350 net ultimate, £550 gross/net unpaid and
£772.27 conditional rate follow from those assumptions, with the event paid
and recovery collected; the cash dates and no-other-flows assumption are
separately stated. This is a deliberately simplified connected example, not a
calibrated forecast or a replacement for the separate 300-policy triangle.

Fresh semantic locator spot checks on the changed source, not a renewal of all
rows: GI-PRICING/GI-C02–03, individual coverage and snapshot 29–74, later
aggregate case and report 668–688; GI-PRICING/GI-C06–07, historical event
removal and ordinary trend at 812, new matched conditional rate at 573–579;
GI-RESERVING/GI-C11–12, slower-pattern comparison at 1847;
GI-RISK/GI-C17–18, revised recovery-trigger scenario at 3970 and updated case
at 3976. These are spot checks of described passages, not a full row-by-row
inspection of explanation, action, interpretation and limitations. Older
numeric locators in earlier historical matrices refer to their original
revisions and must not be treated as current `23b79d1` semantic evidence.
The broader whole-prose journey reading at `df90838` is inherited evidence
only for material unchanged by the later revision; moved listings and revised
narrative require current inspection. Complete route/concept remapping and
unfamiliar challenges, code correspondence, execution and rendered checks
remain outstanding; content gate is not established and release not-ready.

### Unfamiliar reader challenges at `23b79d1`: partial

These fresh spot challenges do not complete the required route/concept gate.
They assess a narrow operation using the cited prose, not every action or
semantic locator in the corresponding IDs.

| ID | Unfamiliar challenge and reviewer answer | Current teaching and material limit | Status for full ID |
|---|---|---|---|
| GI-C02 | A 2024 policy runs 1 January to exclusive 1 April: 91/366 policy-years under the stated convention. | Line 21 explains exclusive end and actual-day leap-year denominator; seasonal risk makes uniform earning a simplification. | not-checked: other actions and full evidence row remain. |
| GI-C06 | Historical ultimate includes 80 of catastrophe and 120 ordinary; replace the historic event with 50 future catastrophe, trend ordinary 10%: 120 × 1.10 + 50 = 182, not 250. | Line 812 distinguishes replacing historic catastrophe and prospective trend; assumes trend not already included and matched basis. | not-checked: remaining transitions and full evidence row remain. |
| GI-C11 | Observed incurred 90, paid 30, prior 100, factor 1.25: BF ultimate 110 and unpaid 80. | Lines 1612–1616 in the earlier revision describe this comparison; current locators must still be independently confirmed before carrying it forward. | not-checked: semantic current locator and full evidence row remain. |

**Still not fully remapped/challenged:** primary routes GI-PRICING,
GI-RESERVING, GI-CAT, GI-RISK, GI-AGGREGATE, GI-STOCHASTIC,
GI-CREDIBILITY, GI-REINS-PRICE, GI-CAPITAL-MODEL and GI-RECOVERABLE-ALM;
primary concepts GI-C01–GI-C18 and GI-C20–GI-C31. The three spot challenges
above do not clear their complete IDs. Reference-only GI-REF/GI-C19 and
GI-ENVIRONMENT/GI-C32 also have not received a fresh row-level check. Existing
historical matrices and statuses remain bound to their original evidence
revisions and must not be silently treated as fresh review. Unchecked primary
rows block a full content-gate claim; release remains not-ready.

### Pricing route semantic and transfer review at `23b79d1`

Fresh reviewer: independent subagent. Scope: the GI-PRICING route and its nine
concepts, prose and representative examples at the stated source revision.
`verified` below means the cited reader teaching and this challenge were
inspected; it is not an independent code execution, rendered-tab review, or
validation of model assumptions. The per-concept challenges are new to this
review. All amounts in the challenges are hypothetical.

| ID | Explanation, example and interpretation; material limitation | Unfamiliar challenge, reviewer operation and answer | Status |
|---|---|---|---|
| GI-C01 | Contract terms and event/claim triggers 5, 25–27; the professional-liability example compares occurrence and claims-made responses, with wording and jurisdiction limits. | An occurrence takes place in December and a first claim arrives after a claims-made policy expires. Inspect trigger and extended reporting terms: the occurrence policy may respond, while the expired claims-made policy may not. Dates alone cannot determine cover. | verified |
| GI-C02 | Exposure mechanism and end-exclusive leap-year calculation 19–21; no-claim policy retained in denominator 39–58; uniform risk can fail seasonally. | One 2024 policy runs 1 January to exclusive 1 April: 91/366 policy-years, not one policy-year. The convention matters. | verified |
| GI-C03 | Occurrence/report/payment and valuation dates and different year bases 45–58, 668–688; C2 belongs to an occurrence cohort but is unavailable in the earlier report snapshot. | A December occurrence reported in January and paid in February belongs to the December accident cohort, but January reporting and February payment periods; it is absent from the December reported snapshot. This does not establish trigger coverage without wording. | verified |
| GI-C04 | Frequency and severity on the same definition 704; count/size condition and dependence limitations 716–720. | Three claims totalling 600 on 10 earned policy-years give frequency 0.3, severity 200 and loss cost 60 per policy-year. These are observed values, not necessarily developed ultimate rates. | verified |
| GI-C05 | Outcome distribution, expected value and comparison of independence/dependence 706–722; finite outcomes and parameter changes are stipulated. | Two independent 50% claims of 100 have mean 100 and chance of total exceeding 100 of 25%; perfect co-occurrence preserves mean 100 but changes that chance to 50%. The dependence scenario is assumed, not estimated. | verified |
| GI-C06 | Distinguishes development and trend 670, historical event replacement and future-cost adjustment 812–814; revised late-report selection 1451–1453. | Historical ultimate 200 includes event 80; trend remaining 120 by 10% and add future event allowance 50: 182, assuming no duplicated inflation. A different event selection changes the result. | verified |
| GI-C07 | Expense/margin proportion and gross indication 814–818; current-rate comparison 826–828 and two views 1439–1443; assumptions and non-filing boundary are explicit. | Loss cost 280 with 20% expense and 10% margin of premium gives 280/0.70 = 400; versus current compatible 500 the change is −20%. Fixed expenses or unmatched bases change the result. | verified |
| GI-C08 | Segment pooling and its bias/variance and fairness limitations 1445–1449 and 1463–1471; exact sampling comparison 1469. | A group estimate 800 blended 25% with 400 gives 500; if the true group cost is 800, the blend has a 300 downward error. One sample cannot tell whether the complement is appropriate or establish fairness. | verified |
| GI-C20 | Re-rating historical premium 826–828 and catastrophic-loss replacement 812–814; mix and trend are distinct, and the adjustment does not establish future rates. | Two equal exposure blocks at 100 and 120 produce historical 220; rerating both at 120 yields 240 and an on-level factor 240/220. Replacing a separately modelled exceptional event avoids double counting; do not delete every large loss automatically. | verified |
| GI-PRICING | Route follows records to indication and changed reporting: 29–60, 704–720, 812–828, 1433–1453. The late report requires a reselected maturity assumption, not blind reuse; small and aggregate books remain explicitly separate. | With 500 exposures, selected ultimate 200,000 containing event 50,000, trend ordinary 10%, add future event 40,000 and divide by 70% loss share: (150,000 × 1.10 + 40,000)/500/0.70 ≈ 585.71 per exposure. This is conditional on the basis, trend, maturity and load assumptions and does not establish a filing or actual price. | verified for the stated pricing teaching route; execution and whole-document gate separate |

These fresh pricing statuses supersede only the earlier statement that these
IDs were not yet remapped. Other route and concept IDs still require their own
review. This work does not independently execute examples or certify every
external source and does not by itself establish the whole-primer content gate
or release readiness.

### Additional bounded concept reviews at `23b79d1`

Independent reviewers `/root/planning` and `/root/policy_case` assessed the
following specific teaching actions. The integrating reviewer spot-checked
representative passages and arithmetic; these are not independent executions or
exhaustive source verification. Verified means within the cited concept scope,
not full route readiness.

| ID | Explanation, application and limitation | Challenge and reviewer answer | Status |
|---|---|---|---|
| GI-C09 | Paid, case, incurred and IBNR 1795–1797; selection and terminology limits 1795, 1843. | Paid 80, case 30, ultimate 150: incurred 110, broad IBNR 40, unpaid 70 (£000). | verified |
| GI-C10 | Dated history and triangles 1805–1831; missing cells, case adequacy and selected tail limits. | A missing future age is unobserved, not zero; aggregate only records available at valuation before calculating links. | verified |
| GI-C11 | Factors and BF prior 1819, 1833–1835; prior relevance and tail risk. | Incurred 110, paid 80, prior 180, factor 1.25: BF ultimate 146 and unpaid 66 (£000). | verified |
| GI-C12 | Case/reporting changes 1837–1847; competing paid/incurred evidence 1865–1875; scenario limits 1847. | Same 110 incurred, 80 paid and 180 prior with factor 1.5: chain-ladder ultimate 165/unpaid 85 and BF ultimate 170/unpaid 90; not calibrated bounds. | verified |
| GI-C13 | Hazard, exposure and susceptibility 2816–2820; policy/treaty application and physical-model limits 2843 onwards. | Values 400 and 600, intensity 0.5 and susceptibilities 0.2 and 0.1 imply 40 + 30 = 70 damage before policy terms; responses are stipulated. | verified |
| GI-C14 | Event-year catalogue 2822–2830 and subsequent exceedance comparison, including zero year and finite-catalogue limits. | At strict threshold 200, two of five maxima and three of five annual sums exceed it; catalogue proportions are stipulated. | verified |
| GI-C15 | Per-occurrence attachment, limit and gross/net interpretation 2832–2845; subsequent reinstatement and aggregate-cap qualifications. | Event 275, attachment 100, limit 150: ceded 150, retained 125 (£000); annual capacity and collectability matter. | verified |
| GI-C16 | Pricing, reporting and capital purposes and boundaries 3919–3933. | A price for future cover is not the booked liability for past claims; identify valuation basis and date before comparing. | verified |
| GI-C17 | Changed C2 assumptions and provisional management action 3972–3978; control cycle 4010 onwards. | A late report triggers review of lags and selections; its arrival alone does not validate the proposed later-age factor. | verified |
| GI-C18 | Gross and retained empirical quantiles 3936–3950; dependence and model limitations 4449–4461. | A five-year empirical threshold is a stipulated portfolio statistic, not a calibrated regulatory capital requirement. | verified |
| GI-C21 | Allocated and unallocated claims costs, salvage and basis limits 1879–1883. | Gross unpaid 200 plus new non-overlapping unallocated expense 10 less collectible salvage 10 gives 200 (£000). | verified |
| GI-C22 | Discounting and separate conditional remaining-coverage provision 3980 onwards. | A certain 100 one-year payment at 5% has present value 100/1.05; this alone is not an IFRS 17 balance. | verified |
| GI-C23 | Dated payment and asset-maturity gap, sale or funding 3980 onwards. | Claim 60 due before asset maturity with cash 20 creates gap 40; eventual asset value is not available claim-date cash. | verified |
| GI-C24 | Gross less ceded comparison, treaty-year and collectability limits 4463; funding boundary 4475. | Gross unpaid 200 and recovery 50 imply net economic unpaid 150, conditional on contract and collection. | verified |
| GI-C26 | Mack assumptions, components and SE 2344–2363; final-age variance and model limitations 2363. | A standard error of 10 alone does not specify a distribution-free 95% quantile. | verified |
| GI-C27 | Pseudo-history, refit, ODP process and guards 2512–2518; R post-hoc check limits 2518. | For mean 100 and dispersion 2, negative-binomial size 100 and probability 0.5 give variance 200; dispersion 0.8 is invalid for that construction, not necessarily every model. | verified |
| GI-C28 | Prior, likelihood, precision and Bayesian/classical interpretation 3473–3488; modelling limits 3488. | Prior mean 40 variance 100, sample mean 70 with observation variance 400 and n=2: sample weight 1/3, posterior mean 50, variance 66.67. | verified |

These statuses supersede earlier not-checked summary only for these bounded
concept actions. Full route-level traces and remaining concepts still require
review. Execution, rendered checks and whole-primer readiness remain separate.

### Remaining bounded concept and route reviews at `23b79d1`

Independent reviewers `/root/policy_case` (concepts) and `/root/planning`
(routes) report the following, bounded to reader teaching rather than
independent execution or exhaustive source validation.

| ID | Explanation, operation, interpretation and limitations | Challenge and reviewer answer | Status |
|---|---|---|---|
| GI-C25 | Compound Poisson mean, variance, simulation and model/Monte Carlo limitations 3463–3467. | Count mean 3 and severity 50/150 equiprobable: mean 300, variance 37,500. | verified |
| GI-C29 | Exposure versus burning-cost layer calculation and limitations 3564–3572. | Frequency 1.5 and mean per-event recovery 83⅓ imply expected annual recovery 125 and premium 178.571 on a 70% loss basis (£000). | verified |
| GI-C30 | Standard deviation aggregation, dependence counterexample and validation limits 4449–4461. | Standard deviations 100 and 60, zero correlation: aggregate SD √13,600 ≈ 116.62, not a tail quantile. | verified |
| GI-C31 | Gross/ceded unpaid 4463, recovery versus cash 3960, payment and asset mismatch 3996 and 4475. | Gross unpaid 200 less collectible recovery 50 gives net 150; cash 20 against payment 50 before asset maturity leaves a funding gap of 30 (£000). | verified |
| GI-STOCHASTIC | Triangle and factors 2344–2359; Mack operation and limitations 2361–2363; bootstrap mechanism and invalid-model failure 2365–2367; resampling, refitting, process simulation and limits 2510–2518. | Standard error alone does not determine a distribution-free 95% quantile; under mean 100 and dispersion 2 the stated negative-binomial construction has variance 200. | verified bounded route |
| GI-CREDIBILITY | Prior and likelihood 3473–3475, precision 3477–3484, sensitivity and indication 3486, Bühlmann comparison and normal-model limits 3488. | Prior mean 40 variance 100, sample mean 70, observation variance 400, n=2: weight 1/3 and posterior mean 50, variance 66.67. | verified bounded route |

These statuses do not establish whole-document or release readiness. Other
route-level traces and the reference-only concepts must be reconciled separately.

### Additional primary-route transition traces at `23b79d1`

Independent `/root/planning` reviewed GI-RESERVING: purpose and dated input
1791–1797, claims-to-triangles 1805–1831, selected factors and unpaid 1819,
1831, alternative BF prior and unpaid 1833–1835, reporting slowdown and
reselection 1837–1847, competing paid/incurred diagnoses 1865–1875, expense
and recovery boundary 1879 onwards, and downstream recoverable and decision
3956, 3978. The unfamiliar 110 incurred/80 paid/180 prior example above
reproduces both methods under alternative factors. Status: verified for this
bounded reader trace; no independent execution or exhaustive claim validation.

Independent `/root/policy_case` reviewed the remaining routes below. Status for
each is verified for the stated reader-facing trace, not for unexecuted code,
rendered artefacts or professional model suitability.

| route_id | Trace and limit | Unfamiliar operation and answer |
|---|---|---|
| GI-AGGREGATE | Compound count/severity inputs, analytic mean and variance, simulation, sensitivity and interpretation 3461–3467; downstream decision procedure 4477. Independence and synthetic distributions are assumptions. | Poisson count mean 3 and equiprobable severities 50/150 give mean 300 and variance 37,500. |
| GI-REINS-PRICE | Per-event layer recovery, burning/exposure comparison, premium and treaty limitations 3564–3572; distinguish receivable from collected cash 4463. | At frequency 1.5, expected recovery 125 and premium 178.571 on a 70% loss basis (£000). |
| GI-CAPITAL-MODEL | Risk aggregation, dependence, validation, sensitivity and conditional decision 4449–4469; not regulatory capital or tail calibration. | SDs 100 and 60 at zero correlation give √13,600 ≈ 116.62, without determining a tail quantile. |
| GI-RECOVERABLE-ALM | Historical gross/ceded reconciliation and collection timing 3960, 4463–4475; cash mismatch remains distinct from reporting valuation. | Gross unpaid 200 less recovery 50 gives net 150; cash 20 against payment 50 before maturity leaves gap 30 (£000). |

Remaining route-level reviews: GI-CAT and GI-RISK. Reference-only GI-REF,
GI-ENVIRONMENT, GI-C19 and GI-C32 need boundary handling, not a full teaching
spine. Review conclusions do not imply that example execution, rendered QA,
syllabus mapping or owner draft approval are complete.

Independent `/root/policy_case` reviewed the remaining two primary routes at
`23b79d1`, bounded to reader-facing teaching. GI-CAT: event inputs, policy and
treaty application 2814–2851, occurrence and aggregate measures 2948–2962,
omitted-peril correction 3007–3017, and downstream price/stress handoff
3229–3238. A pair of event losses 180 and 260 under a 150 excess of 100 layer
has recoveries 80 and 150, total 230, and retained total 210; event definitions
and available capacity remain assumptions. GI-RISK: measurement purposes and
risk measures 3919–3950, dated financial stress and re-evaluation 3962–3978,
and control cycle 4010–4022. Reducing the stipulated historical recovery from
150 to 100 lowers the 598.21 stressed surplus to 548.21 against the 580 trigger,
so the proposed distribution pauses; this is not IFRS or regulatory capital.
Both are verified as bounded reader transitions, not as code execution, output
validation or professional actuarial sign-off.

All ten primary routes now have bounded reader-trace reviews at `23b79d1` in
these later sections, and primary concepts GI-C01–18 and GI-C20–31 have bounded
concept reviews. Those conclusions do not repair the historical machine-shaped
matrix's stale line locators or establish the separate code-readability gate.
Reference-only GI-REF/GI-C19 and GI-ENVIRONMENT/GI-C32 still need their stated
boundary checked. The source and outputs must also be rechecked after any code
readability changes. Content and release gates are not established.

Reference-only boundary check at `23b79d1`: GI-REF/GI-C19 is bounded by the
explicit non-calibrated catastrophe-model and professional-advice scope at 7
and 2816, with deeper reserving-model assumptions and referral information in
2344–2367 and 2510–2518. GI-ENVIRONMENT/GI-C32 identifies product and local
professional limits at 4471 and names UK PRA and US state/NAIC investigation
starting points at 4473. These references identify boundaries and next sources;
they do not establish local filing competence or comprehensive specialist
coverage. Both reference-only rows have been checked to that limited boundary;
no full specialist teaching spine is asserted. Historical machine-shaped
locators still need semantic remapping before any claim that the current gate
is mechanically and substantively reconciled.

### Readability revision: preliminary affected-scope review

Compared with `23b79d1`, the uncommitted source inspected here has SHA-256
`a8e3e49ad1e73b3aac4f741900fbcfc18ad2aeff0ed7a9e64c606d3c8211e037`.
The changed experience, reserving and ODP examples add stage markers and
split inline listings; `policy_records.R` replaces indexed row replication
with `tidyr::uncount`. The previously reviewed substantive mechanisms remain
relevant, but code ordering, stage dependencies, source-to-script mapping,
R/Python outputs and HTML tab/anchor behaviour need fresh independent checks
on the final revision. This comparison is not execution or rendered QA.

The earlier machine-shaped gate remains a historical `f432e89` matrix. Its
four semantic locators per row have not yet been comprehensively remapped to
this uncommitted source; the later bounded narrative/challenge reviews must not
be mistaken for a completed current machine-readable evidence table. Source
line offsets can still change with the active readability work. Once the source
is stable, verify all four fields against actual content and record their exact
revision, then rerun the evidence checker. Until then the content and release
gates are not established.

### Semantic matrix reconciliation at `24bb740`

The first adversarial concept matrix has been remapped to source revision
`24bb7403595569cf65430d00a684380b28fbf004` (source SHA-256
`0f7f50b90cce81e8abc86241875e46f58c486ff3c0c2d1ba348a7f9ddd258f41`).
Each explanation, application, interpretation and limitation locator was
selected against the actual current passage; some point to the same paragraph
because it contains all four. Earlier `23b79d1` reader challenges and reviewer
attribution above are retained as evidence for the unchanged substantive
teaching, not relabelled as fresh execution. Reference-only rows are verified
only to their referral boundary, not specialist competence.

The readability changes split code and change an R row expansion; this matrix
reconciliation does not verify code execution, source correspondence, visual
rendering, interactive tabs, or every changed reader transition. Re-review
those affected elements on the final revision. No release-ready claim follows
from a mechanically complete matrix or bounded content review.

After the tracked brief's source metadata was updated to `24bb740`,
`just check-primer-evidence primer_actuarial_general_insurance/primer_actuarial_general_insurance.brief.md primer_actuarial_general_insurance/primer_actuarial_general_insurance.audit.md`
passed. This checks structural evidence consistency, not technical correctness,
code readability, rendered behaviour or owner approval. The previous run failed
because the brief still named the earlier source; it passed only after that
revision mismatch was corrected. Readiness remains **not-ready** pending the
separate final checks and owner review before PR creation.

### Contiguous source review in progress at `f7c4a08`

The independent reviewer read source lines 1–2200 including inline code in
bounded, non-truncated calls against commit
`f7c4a087ae93fd30685b8199064ba7b491005251`. The initial larger extraction of
1401–1500 was truncated and was replaced by complete smaller reads. Lines
2201–5233 have not yet been read contiguously at this revision; the earlier
whole-prose pass and prior source reads are distinct historical evidence. No
full-source coverage or structural-gate pass is claimed by this checkpoint.
The inspected paired policy, pricing and staged example code was compared by
reading; this is not an independent execution or exhaustive parity check. The
full primer-audit coverage gate remains outstanding.

Independent `/root/planning` read lines 2051–3650 inclusive, including code,
in four consecutive untruncated `sed` chunks (2051–2450, 2451–2850,
2851–3250, 3251–3650). The reviewed source was checked unchanged against
`24bb740`; `git diff --quiet 24bb740 f7c4a08 --` the source also returned
zero, so those lines are identical at `f7c4a08`. The reviewer found no new
blocking defect in the bounded read, but noted lengthy code listings and the
explicit bootstrap model/guard limitations. This was not execution or a fresh
source-claim verification. The contiguous combined reading now covers 1–3650;
3651–5233 remains outstanding pending the separate reviewer.

Independent `/root/policy_case` read source lines 3651–5233 inclusive,
including code, in four consecutive untruncated chunks (3651–4050,
4051–4440, 4441–4830, 4831–5233) at `24bb740`. As documented above, the
source at `f7c4a08` is byte-identical to `24bb740`. Together with the two
other independently attributed ranges, **all source lines 1–5233** were read
contiguously, including code. These are multiple reviewers, not one reviewer
claiming the entire read. The earlier partial progress notes are superseded
only as to read coverage, not execution or source verification.

The 3651–5233 reviewer identified remaining reader-facing issues: the
compound/credibility/reinsurance, financial and capital/liquidity listings
combine multiple decisions; some continuation stages depend on listings in
other sections despite documented ordering; and the inward-reinsurance prose
around line 3900 points to a table below that is not visibly presented outside
script output. No new arithmetic defect was identified in that read. These
findings require correction and affected-scope re-review; a complete read is
not a structural pass. The reviewer did not rerun examples or inspect rendered
outputs or assistive technology. Source changes after this revision require a
new, revision-bound review of all affected passages and transitions.

### Affected-source review at `218a9e0`

Source SHA-256
`e75d3e118243b1a21e6beb0147a4827d5f9cb5a05162959e24b7b6f65d6697ee`.
The earlier three-reviewer contiguous read covered all 1–5233 source lines at
`f7c4a08`, whose source is byte-identical to `24bb740`. The current reviewer
compared the `24bb740` to `d39649d` source diff, read the added and repositioned
stages and surrounding transitions at 3560–3950, 4090–4440 and 4610–4810,
and inspected the two subsequent `d39649d` to `218a9e0` navigation changes.
The rest of the source is retained from the earlier read where unchanged;
this is assembled coverage of the current 1–5312 lines, not a claim that one
reviewer performed a new contiguous read of all 5312 lines at this revision.
The 32 concept-row paragraph locators were checked as unique exact matches to
the previously semantically reviewed passages and remapped to this revision;
the current route transition locators were also updated.

The compound, credibility and layer calculations are now placed as staged
paired snippets near their teaching, as are the recoverable, cash, liquidity
and risk aggregation stages. Their inputs and continuation dependencies are
explicit. The inward-report inputs now have a visible table, and the text
correctly refers to it above. The separate sampling example no longer obscures
which prior compound stage supplies the credibility imports. No new arithmetic
defect was identified in the changed material by reading. This review does not
execute the scripts or independently establish full language equivalence,
rendered tabs, visual quality, accessibility or current source support.
Retain the earlier checks and their original revisions as historical evidence.
The staged examples still require readers to run prerequisite stages; complete
standalone scripts remain the corresponding full workflow.

Reader-facing content and structure are substantially improved within the
bounded review. Release remains **not-ready** pending the separate final checks
and the owner's review of the proposed draft before PR creation. A passing
mechanical coverage or evidence check cannot establish visual quality, code
execution or the owner's acceptance.

### Full automated audit at `20ddb5e`

At audit HEAD `20ddb5e`, against source revision `218a9e0`, the command
`XDG_RUNTIME_DIR=/tmp/gi-final-runtime TMPDIR=/tmp just primer-audit primer_actuarial_general_insurance`
completed with exit 0. The log is `/tmp/gi-20ddb-audit.log`. It reports the
structural and evidence checks, 43 manifest examples/checks, pinned-container
renders, render QA, freshness for 33 source/output pairs and offline link
checks passing. Markdown lint reported six advisory MD051 fragment warnings;
the affected actual rendered anchors remain to be verified separately. A clean
mechanical or numerical run does not establish content depth or user approval.

The pinned rebuild produced a PDF one byte larger than the committed PDF; the
previously reviewed committed PDF was restored, and HTML was unchanged. This
is not byte-identical PDF reproduction. Prior sampled browser interaction and
PDF visual checks are bounded to their recorded revisions and samples; they do
not establish exhaustive current interaction or assistive-technology testing.
No current screen-reader result is claimed. Release remains **not-ready**
pending the owner's review of the final proposed draft before PR creation and
any outstanding final checks; a merge also requires explicit approval.

### Advisory fragment verification at `20ddb5e`

Independent `/root/planning` verified the six MD051 advisory links in the
rendered HTML with pinned Playwright Chromium, using:

```sh
podman run --rm --network=none --entrypoint node -e NODE_PATH=/opt/primer-browser-qa/node_modules -v /home/mcooney/workspace/ai_assisted_research:/repo:ro,z -v /tmp/gi-fragment-qa.cjs:/tmp/gi-fragment-qa.cjs:ro,z localhost/primers-browser-qa:1.61.1 /tmp/gi-fragment-qa.cjs
```

All six pointer clicks navigated to matching hashes and visible, uniquely
identified targets: four `experience-python`, one `syllabus-foundations-python`
and one `catastrophe-python`. This resolves the pending fragment verification
noted above, while the six Markdown lint advisories remain in that tool's
output. The check used JavaScript and pointer interaction; it did not test a
screen reader or establish comprehensive accessibility.

### Affected-source review at `218a9e0`

Source SHA-256
`e75d3e118243b1a21e6beb0147a4827d5f9cb5a05162959e24b7b6f65d6697ee`.
The prior full multi-reviewer source/code read was against `f7c4a08`, whose
source is byte-identical to `24bb740`. For this revision the integrating
reviewer inspected the added and repositioned source stages and surrounding
transitions at 3560–3950, 4090–4440 and 4610–4810, compared them with the
previously reviewed material, and read the two later navigation corrections.
Unchanged material retains the earlier read. Thus the current source coverage
of 1–5312 is assembled from retained and newly inspected evidence; it is not a
new one-reviewer contiguous read at `218a9e0`.

The compound, credibility, layer, recoverable, cash, liquidity and dependence
listings are now staged next to the relevant teaching; the text declares
continuation dependencies and the complete standalone scripts remain
available. The inward-report input table is visible and the reference now says
it is above. The separate sampling example is distinguished from the earlier
compound stage supplying imports. No new arithmetic defect was identified in
these changed passages by reading. This review does not itself execute code,
validate paired outputs, inspect rendered interaction or establish assistive
technology accessibility.

All 32 machine-readable concept-row locators were remapped by unique exact
paragraph matches to their previously semantically inspected source; route
transition locators were updated for moved material. Earlier challenges and
review attribution retain their original evidence revisions. The command
`just check-primer-evidence primer_actuarial_general_insurance/primer_actuarial_general_insurance.brief.md primer_actuarial_general_insurance/primer_actuarial_general_insurance.audit.md`
passed. This mechanical consistency result is not a content, render or release
approval. Release remains **not-ready** pending separate current checks and
owner review before PR creation.

### Independent changed-scope reader review at `9483e4d`

Source `9483e4d44ccec534d0415ad181e995e887454d81`, SHA-256
`1947f1400ce26ff88a03e770f0674883eeb5b0a19693e075ae71d3362978f150`;
brief is the uncommitted working version with the SHA-256 recorded in the
metadata above; only its practical-expansion additions and affected existing
route/concept specifications were reviewed in this changed-scope pass, not a
new full-brief read. The reviewer independently
read all four inserted source hunks, including both language listings and
immediate transitions: 1230–1321, 1968–2039, 4096–4162 and 4178–4256.
The paired standalone scripts and the limited-loss plot generator were
reviewed by inspection; the plot image was visually inspected separately.
The new code compares the computed base premium, not a duplicated constant.
No material arithmetic or transition defect was identified in this scope.

The full 1–5622 source read coverage combines these fresh inserted lines with
the prior assembled 1–5312 read at `218a9e0`, carried forward only where the
source is unchanged. The four insertions are the complete Markdown diff
between these source revisions. This is not a new contiguous reading by one
reviewer. Existing concept locators above were remapped through unchanged
source lines; the earlier semantic review and its original reviewer attribution
remain the evidence for those lines. The route transition table above remains
explicitly historical at `218a9e0`; current changed actions are traced below.

| Route / concept | Current reader action and evidence | Independent unfamiliar challenge and answer | Limit |
|---|---|---|---|
| GI-PRICING / GI-C01, GI-C04, GI-C07 | 1232–1252: policy terms and deductible lead to severity, annual loss, loaded premium and a like-for-like renewal comparison; paired code 1256–1321. | With the same equal-severity distribution, a £3,000 deductible gives payments 0 and 9,000, so annual expected loss is 0.2 × 4,500 = £900. The £1,428.57 indication is not comparable cover to the expiring £1,000-deductible policy. | Frequency and severities are stipulated, payment limit and exclusions govern, and no separate capital charge is included. |
| GI-RESERVING / GI-C09, GI-C11, GI-C12 | 1970–1972: dated roll-forward and separately matched frequency–severity versus chain-ladder cohort; paired code 1976–2039. | For opening unpaid 200, paid 80 and closing unpaid 145 (£000), movement is 25; against expected 10 the adverse difference is 15. For 100 claims at 2 each versus incurred 160 × 1.25, both ultimates are 200; with 100 paid each unpaid is 100. | Closing estimate and both cohort methods are selected, not observed truth; the two demonstrations are separate cohorts. |
| GI-REINS-PRICE / GI-C29 | 4098–4111: normalized limited expectation, chart and occurrence-layer recovery; paired code 4115–4162. | With equal 100/200/300 severities (£000), L(150) = 2/3 and L(250) = 11/12; their difference times mean 200 gives 50 for a 100 excess of 150 layer. | This is a fixed-scale synthetic severity distribution, not a fitted market original-loss curve. |
| GI-REINS-PRICE / GI-C29 | 4180–4190: quota-share premium and expense basis, separate annual aggregate stop-loss outcomes and premium; paired code 4194–4256. | For annual losses 0, 200, 500, 700 and a 200 excess of 300 aggregate layer (£000), recoveries are 0, 0, 200, 200: mean 100 and premium 125 at a 20% load. With quota gross premium 300, 20% commission, loss 160 and fixed expense 20, expected profit is 60 against target 30 at 10% of gross. | Quota and stop-loss are separate stipulated bases; equal outcome weights and selected costs are not empirical calibration. |

This review is not an independent run of either language, current rendered HTML
or PDF, a current professional opinion or an assistive-technology test. The
prior pinned audit and browser checks remain revision-bound historical results.
Readiness remains **not-ready** pending current required checks and the owner's
review of the complete proposed draft before PR creation; merge requires approval.


### Brief link and bounded validation update at `9483e4d`

The reviewed working brief now has SHA-256
`427eff464f1ce8d47155a5e15b2e2d8c5fec49a3109a4ed4b7179171cf1a5075`.
The change since the preceding brief review adds a link to the professional
syllabus crosswalk and describes its current IFoA leaf screen and international
limitations. The link is a pointer to a separate, evolving assessment; it does
not itself establish that the crosswalk is complete or independently verified.
Earlier review of the affected practical route and concept specifications is
retained; no new full-brief review is claimed.

At source `14a3122`, the author reports `just examples actuarial_general_insurance`
passed all 46 manifest examples and figure checks; the complete run log
`/tmp/gi-all-examples.log` contains 46 `PASS` lines. The author also reports
that sync, HTML offline links and `just render-qa primer_actuarial_general_insurance`
passed at that revision. Those outcomes are not a full current `primer-audit`.
At `9483e4d`, following the change to use the computed base premium, the author
reports that the practical-expansion Python and R examples and sync check passed,
and the pinned build `just --justfile primer_actuarial_general_insurance/Justfile all`
completed. Independent changed-scope code inspection of that exact alteration
is recorded above; the earlier 46-example run remains bound to `14a3122`.

The author reports a bounded pinned-browser check at `9483e4d`, using
`/tmp/gi-browser-qa.cjs`: pointer switching in all four new language groups,
keyboard switching in the workshop group, activation of an initially inactive
reserve R fragment, and visibility of both languages with JavaScript disabled.
The author also sampled PDF pages 43, 44 and 128. These are author-performed
samples, not an independent exhaustive interaction or PDF review. No screen
reader was tested. Do not infer a final full audit pass from these observations;
current full audit, unresolved checks and owner review remain separate. The
owner must review the final proposed draft before PR creation and must approve
a merge. Readiness remains **not-ready**.

### Final audit and independent interaction samples at `ada474b`

Against source `9483e4d` at audit checkpoint `ada474b`,
`XDG_RUNTIME_DIR=/tmp/gi-final-runtime TMPDIR=/tmp just primer-audit primer_actuarial_general_insurance`
completed successfully; the full log is `/tmp/gi-ada474b-audit.log`. It reports
46 manifest examples and figure checks, source/code correspondence, pinned
renders, render QA, freshness for 33 source/output pairs and offline links.
Markdown lint retained six advisory MD051 fragment warnings. Independent pinned
Playwright checks using `/tmp/gi-fragment-qa.cjs` found each of the three target
IDs unique and navigated all six links to a visible matching hash target: four
`experience-python`, one `syllabus-foundations-python` and one
`catastrophe-python`. These browser observations do not remove the linter's
advisory entries or establish screen-reader behaviour.

An independent pinned-browser sample using `/tmp/gi-browser-qa.cjs` switched all
four new practical language groups by pointer; tested workshop keyboard selection
and focus; opened an inactive reserve R fragment; and confirmed both languages
visible with JavaScript disabled in all four groups. Independently rasterised
PDF pages 43, 44 and 128 showed no clipping in the sampled workshop code and
limited-loss figure. Full PDF inspection and screen-reader testing were not
performed. The pinned rebuild changed PDF size from 1,187,954 to 1,187,960
bytes; the reviewed committed PDF was restored, and HTML was unchanged. No
byte-identical PDF reproduction is claimed.

The revision-bound professional crosswalk contains 394 individually screened
leaf IDs; these are bounded topic judgements, not examination readiness or a
coverage percentage. The Australian GIHV syllabus was inaccessible and is not
assessed. A successful mechanical audit does not replace the owner's review of
the complete proposed draft before PR creation. Release remains **not-ready**;
merge also requires approval.


### Owner approval and release checkpoint, 17 December 2026

The owner reviewed the existing proposed draft and judged it “good enough to
call it done for now”, expressly authorising PR creation, merge and closure.
This decision covers the reviewed source `9483e4d` and its committed outputs;
it does not approve unreviewed changes to that source. Earlier not-ready
decisions above are historical records of their respective review stages. The
brief status was updated solely to record this decision; its current working
SHA-256 is `7b3b618a3644e7cf3e7ea16a7c4cde1b7aeea49f4e9e2ca175ddf5c954e929e9`.

At checkpoint `e340f06`, the integrator reports `just primer-audit
primer_actuarial_general_insurance` passed with all 46 example and figure
checks, as did `just check`, `just readme-check`, offline link checks and
`just check-agent-contract`. The six MD051 advisories remain lint advisories;
the independent browser check recorded above verified their rendered targets.
The pinned PDF rebuild differed in metadata bytes, but extracted text matched
and the previously reviewed committed PDF was restored. Byte-identical PDF
reproduction is not claimed. The PDF is untagged; assistive-technology testing
and exhaustive PDF inspection were not performed. The professional crosswalk
is a bounded topic screen, with the unavailable Australian GIHV syllabus
unassessed, and does not establish examination readiness.

Release readiness is **ready** for the owner-authorised existing draft, subject
to required PR checks and the repository's revision-preserving merge process.

## Scoped R-style review at 8f3d5b6

The coordinator reports two independent, non-overlapping source reviews at this revision: /root/blind_depth_full read lines 1–3100 and /root/blind_audit_review read 3101–6201, in contiguous untruncated batches of at most 100. Together they cover the source; neither alone reviewed it all. They found no material defect, noting as editorial limitations two aggregate examples sharing a tail probability and an R introduction preceding Python near a transfer. These are separately reported source reviews, not independent execution or professional sign-off by this reviewer.

The coordinator reports 21 R scripts reviewed and styled with styler 1.11.0, and lintr 3.4.0 with zero findings when `object_usage_linter` was disabled for tidy-evaluation false positives. This is not a default-lintr clean claim. A 45-block embedded R sync check passed; all 46 examples passed on code-identical pre-pagination source. A separate render reviewer reports inspection of all 185 PDF pages using contact sheets and subsequent changed-page inspection, 45 paired groups with click, keyboard and fragment tests, JavaScript-off and print checks; short fragments on pages 123 and 137 are advisory, with no clipping observed.

This reviewer sampled the policy-record R path (149–216), including dated joins, snapshot selection and hand targets. The full changed-R path review and current source outline and rendered-contents boundary judgement remain incomplete. Earlier source bindings and gate decisions above are historical at 9483e4d and do not establish readiness at 8f3d5b6. Full combined recipe and CI remain pending; no professional approval is imposed by this note.

- Content gate: **fail** — changed-path and whole-reader review incomplete.
- Structural gate: **not-checked** — current outline and HTML contents have not been independently reconciled here.
- Release readiness: **not-ready** — current review and combined checks remain incomplete.

The current matrix locators were mapped using exact unchanged lines from the prior semantic review; all 128 role cells mapped. This preserves prior interpretation, and this editor inspected all 32 rows and their unique current role passages in three bounded batches. The passages support the indicated mechanism, action, interpretation and stated limitations at the bounded scope, including the two reference-only rows; previous unfamiliar challenges retain their original revision and reviewer. This role check does not itself retrace all routes or re-execute examples. Team source reading is attributed above; it did not independently verify every matrix role. The advisory command `python3 -I maintenance/scripts/check/primer_outline_compare.py primer_actuarial_general_insurance/primer_actuarial_general_insurance.md primer_actuarial_general_insurance/primer_actuarial_general_insurance.html` reported no H2/H3 candidate differences or ambiguities, with inferred HTML offset -1. This comparison alone is not a full rendered-contents or boundary judgement.

The source H2 sequence is orientation (3), policy and claims records (17), prospective pricing (775), unpaid claims (2138), catastrophe and risk transfer (3388), compound risk and reinsurance pricing (4097), financial decisions (4821), integrated exercises (5650), then references (6187). The sequence is consistent with the brief’s dependency order, but comparison of every boundary and the actual rendered contents remains uncompleted. The independent reviewers’ full source coverage does not substitute for that structural judgement.

The current HTML table of contents was parsed and contains 75 entries, from orientation through further reading, with the expected nine top-level entries and nested topics. This confirms the visible contents inventory, not the quality of every boundary. The source’s top-level sequence and the no-difference advisory comparison above support the broad order; a complete boundary-by-boundary grouping judgement remains not-checked.

The current brief has an explicit first-draft checkpoint bound to this source. `just primer-draft-check primer_actuarial_general_insurance/primer_actuarial_general_insurance.brief.md 8f3d5b618a2fa57e31f5adb9df5bd873c3a34743 primer_actuarial_general_insurance/primer_actuarial_general_insurance.md` initially reported incomplete `coverage-depth` and `issues` statuses. The coordinator subsequently supplied the live issue criteria and checks below; the checkpoint records the bounded coverage inspection and outstanding route and combined checks explicitly. `just check-primer-evidence` passed after the binding and matrix remap. These structural checks do not replace the human review or the pending combined recipe and CI.

The visible top-level contents and source boundaries were compared. Retain the orientation before the policy data (3–19): the former states purpose and boundaries, the latter defines the exposure denominator. Retain the move from the dated record to pricing (759–779): a reader first establishes which events belong in a snapshot, then uses a matching exposure to form a forward indication. Retain pricing before unpaid claims (2136–2142): the latter uses past events at a valuation date, a different purpose and basis. Retain the catastrophe boundary (3388–3394): shared-event correlation and policy terms require a different aggregation from claim development. Retain the compound/credibility/layer-pricing case (4097–4103) after catastrophe: it combines earlier probability, credibility and transfer results into a conditional pricing task; merging it into the catastrophe chapter would make the cross-route synthesis harder to find. Retain the financial decisions boundary (4818–4823): an underwriting result is not the price, unpaid estimate or capital decision discussed next. Retain the transfer exercises (5640–5652): the reader applies earlier calculations to a different book and distinguishes the jurisdictional boundary; embedding these checks in financial decisions would obscure their cross-section role. Retain further reading (6187–6201): it is a reference destination after the exercises, not another step in the calculation. The contents make these destinations visible. This is a top-level boundary assessment; nested section purposes, source opening and notation placement have not been comprehensively re-evaluated, so structural gate remains not-checked.

The attempt to inspect issue #1028 via `gh issue view 1028 --json title,body,state` failed because the sandbox could not connect to api.github.com. The coordinator subsequently supplied the live criteria, as recorded below; this failed direct lookup does not assert an issue defect.

The coordinator subsequently inspected live issue #1028: its criteria cover idiomatic and readable R, preserved numerical meaning and embedded identity, R lint and examples, pinned renders, reader/render QA and relevant checks, with source/output commit and bound brief/audit. The reported script, correspondence, example and render work addresses those items within the stated provenance; the combined recipe and CI remain pending. The issue inspection is coordinator evidence, not this editor’s direct network access.

After the coordinator supplied current issue criteria, the draft-check command above passed with “record complete (content not verified)”; `just check-primer-evidence` and `git diff --check` also passed. These checks do not establish the outstanding reader-journey or structural verdict.

### Changed R reader-path inspection at `8f3d5b6`

This review inspected the revised standalone R implementations and their adjoining
teaching, using the previously reported source-to-script correspondence and
46-example execution rather than claiming a new run. At this checkpoint it is a
partial path review; the remaining routes and nested outline remain unassessed.

- **GI-RESERVING (GI-C09–C12):** `examples/reserving.R:9–95` constructs dated
  reports, incremental payments and replacement case estimates; the as-at join
  excludes unreported claims and selects the latest estimate. Lines 98–175
  produce the paid/incurred triangle, use year/age keyed lookups and select
  1.10 and 12/11 links, yielding 600 ultimate and 200 unpaid (£000). Lines
  178–204 compare the prior-based result and changed assumptions. Source
  2154–2182 explains unknown cells, factor selection and limits including a
  stipulated 1.00 tail and unreliable prior. The arithmetic supports the stated
  transition; the miniature triangle is not a validated reserve.
- **GI-CAT (GI-C13–C15):** `examples/catastrophe.R:9–31` applies each event's
  occurrence recovery before annual aggregation, retains the zero year and
  calculates net; lines 41–60 and 85–125 compare strict/inclusive thresholds
  and hand targets. Source 3392–3414 explains the event-to-policy-to-treaty
  operation, and 3534–3579 interprets maximum versus sum and the five-year
  denominator. Year 4 produces 200 ceded from two 200 events, rather than 150
  from treating the 400 annual sum as one event. The tiny stipulated catalogue
  cannot support a real return period.
- **GI-AGGREGATE, GI-CREDIBILITY and GI-REINS-PRICE (GI-C25, C28, C29):**
  `examples/syllabus_foundations.R:6–54` simulates Poisson count and two-point
  severity, retaining zero years; 57–80 calculates the normal-prior posterior
  and resulting premium; 83–148 applies the occurrence layer by event and
  checks expected recoveries and the quantile. Source 4099–4107, 4218–4224 and
  4387–4395 tie the operations to the earlier examples. The asserted outcomes
  include annual mean 400, variance 100,000, posterior mean 500 and £100,000
  expected layer recovery. Stipulated independence, normal prior, contract terms
  and model parameters limit transfer to actual pricing; the three examples are
  connected teaching cases, not a single fitted model.
- **GI-CAPITAL-MODEL and GI-RECOVERABLE-ALM (GI-C30–C31):**
  `examples/capital_liquidity.R:6–24` compares dependence and spread, while
  27–82 follows recovery, payment, funding and repayment. A 200 payment against
  80 cash requires 120 funding when the 140 recovery arrives later; a 20
  shortfall leaves no cash after repayment. `examples/credibility_recovery.R:38–94`
  independently tracks a receivable distinct from cash at each date. Source
  4821–4854 and 5431–5435 distinguish the financial purposes and 5320–5430
  develop the dated example. These are stipulated nominal cash scenarios, not
  statutory capital or accounting valuations.

These reviewed paths are consistent with the previously reported 46-example
run; no new execution or complete changed-R review is claimed here. The other
changed routes and structural judgement remain open, so this partial inspection
does not change the gates recorded above.
- **GI-PRICING (GI-C02, C03, C06–C08):** `examples/experience.R:10–91`
  constructs a dated 1,000-policy ledger, filters known claims at each of two
  valuations, converts exposure to policy-years and recalculates the gross
  indication; `examples/pricing.R:12–107` develops historical incurred,
  replaces historical catastrophe with a prospective event allowance, then
  applies expense and margin and on-levelling. The 500,000 and 540,000 incurred
  snapshots lead to 750 and 822 per policy-year with factor fixed, or 741 with
  hypothetical later-age factor 1.1. Source 1702–1715 describes the dates,
  exclusions and consistent pricing views; 1699 warns catalogue and trend are
  stipulated. The code restricts snapshots to two dates, as the text says.
- **GI-STOCHASTIC (GI-C26–C27):** `examples/stochastic_reserving.R:8–31`
  specifies the four-origin triangle with missing future cells as NA and fits
  Mack with extrapolated final-age sigma; lines 35–79 add a keyed diagonal,
  recompute factors and check 151.56 original and 70.51 updated unpaid (£000),
  plus 20.96 original prediction standard error. The adjacent uncertainty and
  bootstrap discussions beginning at source 2845 and 3029 distinguish
  sampling uncertainty from assumption risk. This verifies the inspected
  transition's inputs and stated checks, not the general validity of Mack's
  assumptions or a new independent execution.
- **GI-RISK (GI-C17–C18, C24):** `examples/risk.R:9–35` moves from 600 ultimate
  and 400 paid to 200 gross unpaid, then deducts a 150 recoverable for 50 net;
  lines 39–103 compare conditional cash and stressed surplus with the 580
  management trigger, including delayed collection and shortfall. Its separate
  liquidity vignette at 107–133 sells sufficient assets at 98% of principal to
  meet a 30 gap. Source 4821–4854 and 4944–4963 explain these as distinct
  decision purposes under stated assumptions; they are not regulatory capital
  measurements. The two cash examples are separate, not additive.
- **GI-STOCHASTIC additional ODP path:** `examples/odp_bootstrap.R:8–63`
  fits a separate positive-increment triangle and explicitly rejects invalid
  dispersion, including the 0.689 under-dispersed example; 68–134 treats package
  warnings as errors, checks pseudo-histories and process draws, reports a
  predictive mean and quantile and varies one observed input. Source 2860–2868
  explains parameter and process stages, invalid-zero failure and model limits;
  source 3029 introduces the separate guarded fixture. The sample quantile and
  Monte Carlo rank band are model-dependent, not a validated reserve interval.
- **GI-REINS-PRICE additional covers:** `examples/practical_expansion.R:129–173`
  follows 250 ceded quota premium to 50 commission and 200 net, then compares
  the expected 140 loss and 20 expense with required premium 1600/7; its
  distinct four-year aggregate distribution gives stop-loss recoveries
  0, 0, 100, 200 and premium 93.75 (£000). Source 4618 onwards explains the
  separate pricing bases and contract assumptions. `reinsurance_accounts.R`
  separately contrasts quota, occurrence and stop-loss allocation and a delayed
  inward report; one historical year is stipulated as an expectation, not a
  reliable market rate.

### Reconciliation of source journey and structure at `8f3d5b6`

A fence-aware Git comparison of `9483e4d` and `8f3d5b6`, removing blank lines
and raw LaTeX pagination directives, found identical ordered non-code prose and
headings. It does not prove that the changed listings have the same behaviour;
the R path inspections above and separately reported example runs address that
risk. The earlier journey and section judgements are retained only for unchanged
prose. Current full-source coverage is the two independently attributed reads
above, not a claim that this reviewer individually re-read all 6,201 lines.
This reviewer inspected the first and last non-code paragraph of each current
H2/H3 section, the current top-level boundaries and the 75-entry contents
inventory; the outline comparator found no H2/H3 differences. The full team
reads and existing semantic row inspection supplement this boundary sample.

The reader journey starts with policy terms, dated exposure and claims (17–759),
uses those records to construct prospective indications (775–2137), then
separates unpaid past claims (2138–3387) from future event aggregation
(3388–4096). Compound loss, credibility and treaty pricing (4097–4820) build
on those foundations; the financial chapter (4821–5649) makes the distinction
between cash, reporting and capital actionable, and new-book exercises
(5650–6186) test transfer. The major sections contain a worked operation,
interpretation and limits rather than only naming adjacent topics. The source
read team reported no blocking defect; this conclusion is bounded by the
revision and scope stated above.

Nested navigation was reviewed by purpose and adjoining task: retain the
policy/claim extract, shared event, separate stress and matched decision as
successive changes of basis (23–774); the explicit headings warn the reader when
cases are not additive. Retain the pricing probability and credibility checks,
preparation, on-levelling, mix, workshop and dated-ledger stages (777–2137):
they move from the loss model through rate selection and allow code to be found
without hiding the assumptions. Retain the long-tail narrative, observed
triangle, movement, diagnosis, expenses and uncertainty stages (2146–3387):
each adds a distinct issue to the same reserve task. Retain the event terms,
reinstatement, spatial sensitivity, exceedance, omitted peril and validation
stages (3406–4096): these change the modelling question and expose where error
can enter. Retain the compound, credibility, layer and contract comparisons
(4101–4820), and the cash, recovery, funding and validation checks
(4838–5649), because their headings separate operations with different bases.
The interim exercises at 5200 precede later financial sensitivities and can
surprise a reader expecting a chapter-ending exercise set; the subsequent
headings and transfer link make the continuation visible. Moving them to the
end would improve that expectation but separate immediate feedback from the
worked case; this is editorial, not a missing teaching route. Retain the
separate transfer and practice destinations (5654–6186) because they pose
new-book and new-event questions, rather than adding them to the preceding
cash example. This judgement does not claim physical print or screen-reader
accessibility testing.

The independent reviewer sampled current boundaries at 759–775, 1699–1704,
2138–2142, 2264–2308, 4097–4099, 4218–4222, 4387–4389, 4821–4825,
5182–5204, 5431–5435, 5650–5655 and 5873–5877 and identified the same
interim-exercise navigation point; that is a sample, not another full journey
read. Reference-only routes retain their stated specialist boundaries. The two
aggregate examples with equal tail probability and R-first introduction remain
nonblocking editorial observations, not claimed fixes.

- Content gate: **pass** for the bounded primary/alternative reader routes,
  subject to the stated source, model and technical-verification limits.
- Structural gate: **pass** for the recorded source and contents assessment.
- Release readiness: **not-ready** pending the combined current audit recipe,
  final revision checks and required PR checks. These are release checks, not
  unperformed professional sign-off or a request for further owner approval.
