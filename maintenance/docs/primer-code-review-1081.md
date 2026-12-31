# Code readability calibration

On 31 December 2026, [issue 1081](https://github.com/kaybenleroll/ai_assisted_research/issues/1081)
tested the revised [M2 guidance](../../STYLE_GUIDE.md#markup-mechanics).
The trial used `1ab31fbc41a9c85ac9ef3b02346f18cac0f1383e` for the
instructions, primer sources, scripts, manifests and published outputs.
The subsequent edit to the procedure illustrates the changed input and
invariant in both sample records, following the reviewer's feedback.

## Basis for the guidance

The preference for native R pipes comes from the reader. The
[tidyverse guide](https://style.tidyverse.org/pipes.html) supports a sequence
on one object, with named intermediates where meaningful. [PEP 8](https://peps.python.org/pep-0008/)
recommends consistent names, logical spacing and sparing inline comments.
The [Julia style guide](https://docs.julialang.org/en/v1/manual/style-guide/)
emphasises functions and visible argument mutation. The pandas chain and
array-shape examples apply those conventions to the reader's task.
[Best Practices for Scientific Computing](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.1001745)
recommends meaningful names, manageable operations and documentation of decisions.

The [formatting review](https://arxiv.org/abs/2208.12141) found mixed results
across 15 papers with human-centred studies. In a [Java experiment](https://brains-on-code.github.io/descriptive-compound-identifier-names.pdf)
with 88 developers, descriptive compound names helped experienced developers
locate semantic defects faster. The benefit depended on the task and experience.
In [Java code reviews](https://arxiv.org/abs/2410.21990), four linters together
could potentially flag 89 of 323 understandability issues addressed by accepted
patches. These studies motivate examining specific reader tasks. They provide
no universal formatting threshold or estimate of comprehension in these primers.

## Reader tasks and judgements

An independent preliminary reviewer manually applied the planning and audit
skill passages and the procedure to the following samples. Requested model
and effort were Astra/high, observed settings unknown. The coordinator checked
the examples and dispositions against the sources. The skills were listed in
the catalogue. Native activation was untested. These are editorial judgements
from paper traces, without a human participant study or formal primer verdict.

- **Accounting.** The `insurance/incurred` alternative route in brief
  `e26ffef` (lines 36, 131–136) and audit `5a7b8c1` (line 205) concerns
  source `70f6553`. The historical challenge changes an estimate. Here the
  reviewer moved `PAY-P2` in `examples/claims.csv` from 10 February to
  1 March. In `primer_accounting.md` lines 2250–2294 and both complete
  `examples/listing_contracts.R` and `.py` scripts, January stays at £800
  and February expense stays at £700. February `incurred_claims` rises
  from £1,200 to £1,500 and March closes at £1,200. The fixed February
  assertions would fail after printing. Keep the R pipe with `arrange(month)`
  and the Python pivot with direct subtraction. Both comments explain the
  distinction between estimates and payments. Separate the fixture checks
  from output and explain the use of record month. Line 2252 should name
  the separate `contracts.R` and `contracts.py` scripts that read
  `claims_runoff` for the post-cover case.
- **Python for R Users.** In `primer_python_for_r_users.md` lines 164–200,
  change the third customer ID in group `a` from missing to 3. Both
  illustrative listings now count three customers because one missing
  ID still counts. Revenue 10, mean margin 0.2 and the missing-region
  group stay fixed. Preserve the `%>%` translation and the parenthesised
  pandas chain. The prose explains the policy. A named helper or nearby
  comment would make the Python lambda's extra count easier to interpret.
- **ML Optimisation.** In `primer_ml_optimisation.md` lines 1140–1171 and
  the full `examples/logistic_ad.jl`, double `v` to `[0.8, -0.4]`.
  The four logit sensitivities become `[0.8, 0.4, 0, 1.2]` and the
  two-component Hessian product doubles. Both gradients at fixed `θ`
  stay unchanged. Keep `X * v` and the direct matrix products. The
  listing explains the dense reference's size limit. Carry that reason
  into the script and explain that `weights .* (X * v)` scales four
  observations before the transpose maps them back to two parameters.

The last two primers have no tracked brief or audit at the trial revision.
The samples leave other listings, scripts and routes for the
[published-primer audit](https://github.com/kaybenleroll/ai_assisted_research/issues/1082).

## Separate checks

- `just examples accounting listing-contracts-r listing-contracts-python`
  and `just examples ml_optimisation logistic-ad` passed on the original
  inputs in the pinned R, Python data and Julia profiles. The changed inputs
  were paper exercises. The grouped summary had no registered execution.
- The coordinator inspected the corresponding HTML code blocks and rasterised
  PDF pages with `pdftoppm`. Accounting pages 117–118 split the R output
  from the calculation, with the Python listing and interpretation following.
  The grouped comparison is together on page 10. The Julia listing and its
  dense-reference comment appear on page 37. These samples cover the committed
  layout only. No rebuild or interactive tab test was performed.
- The draft and audit validators check inventory, anchors, revision and
  declared scope. The trial changed neither their schema nor historical
  exemptions. The [earlier replay](primer-code-review-1079.md) documents
  their limits.
