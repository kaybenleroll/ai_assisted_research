# AI-Methods Primer Freshness Survey

Survey date: 7 December 2026; issue #931. Repository baseline: `47cbd9a` (the merge of #925). This is a risk-selected comparison of selected product interfaces, not a whole-primer audit. Line numbers refer to that baseline. Moving upstream pages were read on the survey date; an access date is not a publication date. No hosted model, database, framework example or generated output was run for this survey. A documentation match is not a runtime or performance result.

## Inventory and Sample

| Primer and last source change at baseline | Version-sensitive inventory | Selected comparison and version boundary |
| --- | --- | --- |
| `primer_building_ai_agents/primer_ai_agents_comprehensive.md`, `01f1bfd` (#863) | Native tool APIs 147–174; schemas and validation 400–426; framework and SDK comparison 744–795; MCP and A2A 1156–1189. Companion quick reference has framework guidance at 348–355. | Non-OpenAI integrations in the OpenAI Agents SDK, lines 771–778 and companion 355. Current SDK model documentation; page gives no release pin. |
| `primer_evaluation_loop/primer_evaluation_loop.md`, `befdaaf` (#901) | DSPy sketch 735–765; agent evaluation and traces 831–878; vendor safety policies 884 onwards; dated benchmarks. | DSPy `MIPROv2` constructor and compile call, lines 741–765, compared with upstream `main` on the survey date; no released version inferred. |
| `primer_retrieval_rag/primer_retrieval_rag.md`, `57c6a59` (#844) | PostgreSQL, pgvector and index settings 673–803; lexical/vector engine behaviour and filtering 628; model/embedding boundaries; explicitly synthetic example outputs. | pgvector 0.8.7 HNSW approximate filtering and iterative scans at 795, against the tagged 0.8.7 README. Primer records PostgreSQL 18 and 0.8.7 as its 14 October baseline. |
| `primer_deep_learning/primer_deep_learning.md`, `cc8898f` (#768) | Framework APIs and runtime choices 1244–1270; model and architecture examples; illustrative training blocks; deployment names. | Keras 3 backend claim at 1262–1266 against the Keras 3 primary page. The distinct score-route audit #925 and stability follow-up #934 are outside this sample. |
| `primer_ml_optimisation/primer_ml_optimisation.md`, `2c8726f` (#910) | Python, R and Julia autodiff APIs and numerical conditions 1040–1188; checkpoint and runtime semantics; examples tied to installed environments. | Python `torch.func` JVP/VJP signatures and use at 1053–1098 against PyTorch 2.15 reference. R and Julia examples and their runtime versions were not checked. |

## Findings

### Building AI Agents

The [OpenAI Agents SDK model guide](https://openai.github.io/openai-agents-python/models/) documents non-OpenAI model integration through an OpenAI-compatible client, a model provider, or a per-agent model, as well as adapter options. This supports the bounded non-exclusivity claim at 777–778 and the companion's instruction to check integration and semantics. **No discrepancy in this sample.** The page itself warns that provider support for Responses, tools and structured outputs differs. No provider, API, MCP server or SDK installation was exercised; native-tool envelope names and the broader framework catalogue remain unverified here.

### Evaluation Loop

The upstream [MIPROv2 implementation](https://github.com/stanfordnlp/dspy/blob/main/dspy/teleprompt/mipro_optimizer_v2.py) accepts a `metric`, an `auto` value including `medium`, and `compile` with a student and keyword `trainset`. This matches those specific calls in the labelled illustrative sketch. **No discrepancy in these sampled call shapes.** The sketch's judge and examples are placeholders, and no configured language model or optimisation was run. The implementation is a moving `main` reference, not a promise for an installed release; signatures, output quality, safety policies and benchmarks elsewhere remain unverified.

### Retrieval and RAG

The [pgvector 0.8.7 README](https://github.com/pgvector/pgvector/blob/v0.8.7/README.md) states that filtering with approximate indexes can return too few rows and describes optional iterative scans with search limits. That supports the release-specific caveat at line 795; the primer already requires measurement against exact neighbours and does not infer authorisation from filtering. **No discrepancy in this sampled claim.** The [upstream changelog](https://github.com/pgvector/pgvector/blob/master/CHANGELOG.md) lists iterative HNSW scans enabled by default in **unreleased** 1.0.0; this is a future watch point, not evidence that the dated 0.8.7 description is wrong or that 1.0 has shipped. No image, index, planner, filter or retrieval fixture was run; other database and model claims remain unknown.

### Deep Learning

The [Keras 3 primary overview](https://keras.io/keras_3/) supports TensorFlow, JAX and PyTorch backends and says built-in layers can transfer while backend-specific custom code needs adaptation. This agrees with line 1264. **No discrepancy in this sampled claim.** No model was trained, converted or deployed. Framework performance comparisons, LiteRT conversion, all other code and the separately tracked diffusion score and stability issues were not re-reviewed.

### ML Optimisation

The PyTorch 2.15 references for [`torch.func.jvp`](https://docs.pytorch.org/docs/2.15/generated/torch.func.jvp.html) and [`torch.func.vjp`](https://docs.pytorch.org/docs/2.15/generated/torch.func.vjp.html) document the primal/tangent call and output-plus-pullback pattern used in the Python example. This supports the selected interface shape, not its complete numerical output or second-derivative stability. **No discrepancy in this sample.** The JVP documentation notes that some operators lack forward-mode support. No Python, R or Julia example was run and no hardware or numerical result was revalidated.

## Disposition

No sampled comparison demonstrated a discrepancy requiring a new issue. The no-change findings do not certify unsampled claims, current package installations, sample execution, provider data handling, or end-to-end examples. Recheck a specific release and run an appropriately isolated test before adopting a command. A search of open issues for pgvector, DSPy, PyTorch or agents on the survey date returned #931; #925 is separately merged and #934 remains the focused stability-claim follow-up. Prior fixes #863, #901, #844, #768 and #910 remain their original bounded evidence, not proof of current freshness throughout the five primers.
