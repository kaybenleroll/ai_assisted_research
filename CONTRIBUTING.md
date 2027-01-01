# Contributing

## Setup

The host needs Git, `just`, and a container runtime (Podman preferred; Docker also works). Run `just setup` from the repository root to configure Git hooks, build the shared Pandoc image, and pull the R figure image. The command is safe to repeat. Set `IMAGE`, `ROCKER`, or the relevant runtime image variable in the environment to override an image. Install rendering libraries inside containers, never on the host.

| Role | Image and Pin | Override | Update |
|---|---|---|---|
| Pandoc renders | `localhost/primers-pandoc:latest`, built from `docker.io/pandoc/latex@sha256:bd7641edf35bb8fad1316bacdac15fcc15f4d8d4f89051da2edcace15a6366d8` | `IMAGE` | Verify the new base digest and Pandoc version, update `maintenance/build/Dockerfile`, run `just setup`, and check sample renders. |
| R figures | `docker.io/rocker/tidyverse:4.5.1@sha256:e58774bc0b3e15dd67d4eef5b3f7b77b1fd01b9a85e1ff5ecdd376bb06f74acc` | `ROCKER` | Verify the new digest and R version, update `maintenance/build/images.just`, run `just setup`, and check plot recipes. |
| README generation | `docker.io/library/python:3-slim@sha256:cfe2e24a75302a15934d37c2d86412893c0aa934dc3a97cbb439d04c01890ca9` | `PYTHON_IMAGE` | Verify the new digest, update `maintenance/build/images.just`, then run `just readme-check`. |
| Executable-example Python | `localhost/primers-python-runtime:3.12.15`, built from `python:3.12.15-slim-bookworm@sha256:34386ef0cb081344d7ec1c103ba398e6e9f64e9ab3a1509accc92a4e24a07258` | `PYTHON_RUNTIME_IMAGE` | Review `maintenance/build/runtime/python/requirements.lock`, verify the base digest and package releases, then run `just build-python-runtime probe-python-runtime`. |
| Executable-example CPU PyTorch | `localhost/primers-python-torch:2.14.1`, built on the executable-example Python image | `PYTHON_TORCH_IMAGE` | Review `maintenance/build/runtime/python/requirements-pytorch.lock`, verify the PyTorch CPU wheel support, then run `just build-python-torch probe-python-torch`. |
| Deep learning CPU comparisons | Separate TensorFlow, Flax and Transformers layers on the pinned Python and CPU PyTorch images | `PYTHON_TENSORFLOW_RUNTIME_IMAGE`, `PYTHON_FLAX_RUNTIME_IMAGE`, `PYTHON_TRANSFORMERS_RUNTIME_IMAGE` | Review the [deep learning CPU locks and probes](maintenance/docs/executable-examples.md#deep-learning-cpu-comparisons) and run the four offline checks. |
| Knowledge-graph DuckDB example | `localhost/knowledge-graph-python:1.4.3`, Python 3.12.15 and DuckDB 1.4.3 | `PYTHON_DUCKDB_RUNTIME_IMAGE` | Review `primer_knowledge_graph/runtime/`, rebuild and probe offline, then run the primer example as described in [the example policy](maintenance/docs/executable-examples.md#knowledge-graph-duckdb-runtime). |
| Executable-example R | `localhost/primers-r-runtime:4.5.3`, built from `rocker/r-ver:4.5.3@sha256:35394dcbf419ac29056848522006de3cd33c33191377abed182acaecd48eba37` and its P3M CRAN snapshot | `R_RUNTIME_IMAGE` | Review `maintenance/build/runtime/r/`, the snapshot date, and the native torch lock, then run `just build-r-runtime probe-r-runtime`. |
| Executable-example Julia | `localhost/primers-julia-runtime:1.12.7`, built from the amd64 `julia:1.12.7-bookworm@sha256:83c49705e6702c8a6e674be67d3c57e489a50df3e50997c84da49b5594808563` image | `JULIA_RUNTIME_IMAGE` | Review `maintenance/build/runtime/julia/Project.toml` and `Manifest.toml`, verify the base digest and package artifacts, then run `just build-julia-runtime probe-julia-runtime`. |
| Julia numerical comparisons | `localhost/primers-julia-solvers:1.12.7` on the same pinned Julia base | `JULIA_SOLVERS_RUNTIME_IMAGE` | Review `maintenance/build/runtime/julia-solvers/` and the [solver probe](maintenance/docs/executable-examples.md#julia-numerical-comparisons), then run `just build-julia-solvers-runtime probe-julia-solvers-runtime`. |
| Spelling lint | `localhost/primers-lint:1.51.1`, built from the same digest-pinned `PYTHON_IMAGE` and checksum-verified `typos` 1.51.1 | `LINT_IMAGE` | Verify the release asset digest in `maintenance/build/Dockerfile.lint`, run `just build-lint-image`, then probe and run `just lint`. |
| Markdown structure lint | `docker.io/davidanson/markdownlint-cli2:v0.23.3` | `MDLINT_IMAGE` | Verify the new image tag, probe Pandoc syntax and Silo configuration, then run `just lint-md`. |
| Prose lint | `docker.io/jdkato/vale:v3.24.0` (observed digest `sha256:f51196961ed91e514047cd95d45ec8bc2ff8d54a285af29e56166b975a37e3bf`) | `VALE_IMAGE` | Verify the tag and digest, run `just lint-prose-test`, then run `just lint-prose` and review the advisory baseline. |
| Link checks | `docker.io/lycheeverse/lychee:0.23.0` (observed digest `sha256:3e6ba0031fdcb3e6b7a9c1a5947fd79d243194c05b7e814dd78548029540259c`) | `LYCHEE_IMAGE` | Verify the tag and digest, probe README and a built primer offline, then run `just lint-links`. |
| Workbook | `docker.io/rocker/tidyverse@sha256:c38f0fea583e3aa82d89d0038e5bb559a04fa813881031f61f6191e683954cf2` | `WORKBOOK_IMAGE_ID` | Follow the separate image process in `workbook_catmodel_elt_documents/render.env` and its Dockerfile. |

## Layout and Naming

Repository support files live under [`maintenance/`](maintenance/README.md): production guidance in `maintenance/docs/`, shared rendering and runtime assets in `maintenance/build/`, and repository scripts, tests and lint fixtures in their named subdirectories. Publication directories and conventional root entry points retain their existing paths. Hidden harness and CI directories remain at the root for discovery.

Most documents live in `primer_<short>/` with a thin `Justfile`, one source Markdown file, and committed HTML and PDF. New sources use `<dir>.md`, retaining underscores; existing hyphenated filenames are frozen rather than renamed. The source H1 is the canonical title and must match the Justfile `TITLE`. Do not add refresh stamps to the H1 or title. The Silo project uses `gaming_` filenames; the catastrophe workbook uses `workbook_` filenames and a separate Quarto build.

Issue titles start with `[infra]` or the primer's short name (directory name without `primer_`, with hyphens). Use `<type>/<issue#>-<slug>` for branches, using the primary issue number. Keep generated intermediates out of commits. Before a content migration, compare old and proposed material to establish the actual scope; inspect companion documents and configuration or ignore-file outliers as well as the primary source.

## Building

The policy, manifest schema, and execution contract for selected runnable primer examples are documented in [maintenance/docs/executable-examples.md](maintenance/docs/executable-examples.md). Example execution is opt-in through per-primer manifests; ordinary fenced snippets remain illustrative unless explicitly listed. Build the required runtime image from the repository root, then run `just examples <primer> [ids...]` there or `just examples [ids...]` from a primer directory. Omitting IDs runs every manifest entry; listing IDs runs only those entries in manifest order. The runner uses host `python3 -I` and dispatches to the selected OCI runtime image; it does not build images implicitly.

Build and probe the shared Python example runtimes with `just build-python-runtimes`, `just probe-python-runtime`, and `just probe-python-torch`. These images are separate from the repository-check `PYTHON_IMAGE`, the Rocker figure image, and the catastrophe workbook image. Run every opted-in primer example with `just examples-all`; it discovers `primer_*/examples/manifest.toml` rather than relying on a manually maintained list.

The knowledge-graph primer owns a separate DuckDB image. Build, probe, and update instructions are in [the example policy](maintenance/docs/executable-examples.md#knowledge-graph-duckdb-runtime).

Build and probe the separate executable-example R runtime with `just build-r-runtime probe-r-runtime`. Its image tag defaults to `localhost/primers-r-runtime:4.5.3` and can be overridden with `R_RUNTIME_IMAGE`. The digest-pinned Rocker base supplies the explicit P3M CRAN snapshot; the MLverse CPU `torch` package and native payload are the documented exception. The existing `ROCKER` image and figure recipes remain unchanged.

The R runtime's last clean local build took 66 seconds on x86_64 and produced an image of 2,099,951,961 bytes. This is a measurement for planning, not a CI guarantee. Its direct package expectations are recorded in `maintenance/build/runtime/r/packages.lock`, the CRAN snapshot date is in the Containerfile, and the CPU `torch` native payload is recorded in `maintenance/build/runtime/r/native.lock`; the offline probe checks the R, package, and LibTorch versions.

Build and probe the separate executable-example Julia runtime with `just build-julia-runtime probe-julia-runtime`. Its image tag defaults to `localhost/primers-julia-runtime:1.12.7` and can be overridden with `JULIA_RUNTIME_IMAGE`. The amd64 digest-pinned official Julia image supplies Julia 1.12.7. The committed `Project.toml` and generated `Manifest.toml` pin the shared ForwardDiff and Zygote environment; package source and compiled artifacts are instantiated during the image build, so the probe itself runs without network access. The image is initially scoped to the automatic-differentiation examples; add numerical-analysis packages only when a selected example justifies them.

The Julia runtime's clean local build took 75 seconds and produced an image of 1,315,152,893 bytes on x86_64. This is a measurement for planning, not a CI guarantee. A runtime update must change the Julia base digest or committed project/manifest as one reviewed set, rebuild from a clean cache, rerun the offline probe, and check the package manifest against the selected Julia minor version. Julia package manifests pin package trees and versions, but platform-specific binary artifacts still require a probe on each supported architecture.

Run the command from the named directory (`cd <directory> && just <recipe>`). This table was checked against the current Justfiles and `maintenance/build/common.just` on 10 October 2026. `html` and `pdf` are imported shared recipes; project-specific wrappers are shown where they perform additional work. Use `just --list` in the directory to inspect other recipes.

| Directory | Main HTML | Main PDF | Full or Additional Output |
|---|---|---|---|
| `primer_accounting` | `html` | `pdf` | `all` |
| `primer_building_ai_agents` | `html` | `pdf` | `all-retained` adds `quick-html` for the companion reference; `docs` runs only `quick-html` |
| `primer_claude_code_alternative` | `html` | `pdf` | `all` |
| `primer_codex_for_claude_code_users` | `html` | `pdf` | `all` |
| `primer_comparative_religion` | `html` | `pdf` | `all` |
| `primer_complex_analysis` | `html` | `pdf` | `full` runs plots, both maths variants, and main HTML/PDF |
| `primer_containerization` | `html` | `pdf` | `all` |
| `primer_deep_learning` | `html` | `pdf` | `all` includes both maths variants |
| `primer_digital_signal_processing` | `html` | `pdf` | `full` runs plot generation/checks and `all`, including both maths variants |
| `primer_evaluation_loop` | `html` | `pdf` | `all` includes both maths variants |
| `primer_fluid_mechanics` | `html` | `pdf` | `full` runs plots, both maths variants, and main HTML/PDF |
| `primer_hermes_server` | `html` | `pdf` | `all` |
| `primer_information_theory` | `html` | `pdf` | `all` includes both maths variants |
| `primer_knowledge_graph` | `html` | `pdf` | `all` |
| `primer_linux_git_workflows` | `html` | `pdf` | `all` |
| `primer_military_structure` | `html` | `pdf` | `all` |
| `primer_ml_optimisation` | `html` | `pdf` | `all` includes both maths variants |
| `primer_numerical_analysis` | `html` | `pdf` | `full` runs plots, both maths variants, and main HTML/PDF |
| `primer_ohmyzsh` | `html` | `pdf` | `all` |
| `primer_openclaw` | `html` | `pdf` | `all` |
| `primer_pi_coding_agent` | `html` | `pdf` | `all` |
| `primer_political_systems` | `html` | `pdf` | `all` includes both maths variants |
| `primer_python_for_r_users` | `html` | `pdf` | `all` |
| `primer_research_local_llms` | `html` | `pdf` | `all` |
| `primer_retrieval_rag` | `html` | `pdf` | `all` includes both maths variants |
| `primer_spectral_graph_theory` | `html` | `pdf` | `full` runs figures and main HTML/PDF |
| `gaming_silo_rpg` | `silo-html` | `silo-pdf` | `silo-all` builds the index, four source documents, and four reference sheets |
| `workbook_catmodel_elt_documents` | `render-dev-container` | — | `render-full-container` renders the full Quarto package |

The root `Justfile` has selected project targets; use the directory recipes for complete project control. Root `html-dev` and `html-full` also run the workbook and may build PDFs through dependencies, so they are unsuitable for HTML-only sweeps. `html-full` routes projects with specialist `full` or complete recipes through those recipes; inspect its dependency list before relying on it for a release. For an HTML-only sweep, run `html` per primer, `quick-html` for the Building AI companion, `html-variants` for each opted-in maths primer, and `silo-html` for Silo.

Run `just readme` to generate the README tables and standalone `catalogue.html`, then `just readme-check` to verify both files. The HTML catalogue provides search, category filters and sorting on GitHub Pages and from a local checkout. Its table, styling and JavaScript are generated from `maintenance/build/catalogue_template.html`. Edit document titles, descriptions, links, and row order in the registry in `maintenance/scripts/update_readme_recent.py`; update the relevant Justfile `DATE` after a substantive review. The generator rejects duplicate titles or published paths, unsafe registry paths, and table-breaking pipe characters, and checks that every `primer_*/Justfile` is registered. Commit the generated README and HTML catalogue together when they change. Do not edit their generated content directly.

Use wrapper recipes such as `full` to chain shared targets; `just` does not override an imported recipe. Render plots through the Rocker container and commit the generation script with figure outputs. The Mermaid Lua filter and Puppeteer configuration live in `maintenance/build/filters/`; generated PNGs remain project-local in `.build/mermaid`. Prefer Mermaid to ASCII diagrams where PDF font coverage is unreliable. Set DejaVu Sans Mono for code containing Greek, because the default monospaced font lacks those glyphs. With a leading body H1 and numbered `##` sections, pair `--number-sections` with `--shift-heading-level-by=-1` so sections number from 1.

Maths variants use shared `html-mathml`, `html-mathjax`, and `html-variants` recipes. Opt in through `--metadata mathvariants=true` in `HTML_EXTRA`; `all` then builds both variants using the main page's structural flags. The opted-in primers are complex analysis, deep learning, digital signal processing, evaluation loop, fluid mechanics, information theory, ML optimisation, numerical analysis, political systems, and retrieval/RAG. All ten explicitly default to MathJax. A project without the opt-in cannot run `html-variants`. `maintenance/build/doc_template.html` runs the MathJax `boldsymbol` extension, vendored in its marked inline block, because an embedded bundle cannot load it. When Pandoc embeds a new MathJax version, replace that inline block with `input/tex/extensions/boldsymbol.js` from `https://cdn.jsdelivr.net/npm/mathjax@<version>/` and re-render the maths primers; no check enforces the match, and MathJax's runtime `checkVersion` warns in the browser console on drift.

## Render QA

Render affected outputs in containers. Confirm that each PDF exists, has a non-trivial size, and opens with extractable text; inspect representative pages when layout changes. Capture the XeLaTeX log and search for actual failures with `grep -E 'Error|Missing \$|Undefined control' <build-log>`. A generic warning search can miss these failures.

For a repeatable evidence bundle after rendering, run `just render-qa <primer-directory>`. It discovers every tracked HTML/PDF output for the project, including maths variants, checks titles, headings, duplicate IDs, local source assets, and source-image/output-count parity, and uses the configured Pandoc container to inspect each PDF's metadata and extractable text. The page-edge scan flags the nearest extracted word within 12 points of a physical edge on each page. The language-label scan separately flags standalone Python, R and Julia labels whose word boxes touch or overlap text below. Inspect flagged pages and pages without extractable words. Confirm label spacing in the raster because word boxes approximate the visible ink. Poppler can omit entirely clipped text, and graphics fall outside this check. The report records the Git revision, working-tree state, invocation, OCI image identity where available, tool versions, and container commands. It rasterises candidate opening, table, code, and figure/equation pages under `.scratch/render-qa/<primer-directory>/`. The page selection is heuristic and the generated report marks visual inspection as pending: open every PNG and record pass/fail in the PR. Table matches and fallback pages are explicitly uncertain; find and inspect a suitable page if a candidate does not contain the intended material. This route produces structural and provenance evidence, not an automated substitute for semantic, accessibility, editorial, or visual review.

For a repeatable sample of interactive HTML behaviour, build the pinned Playwright image with `just build-browser-qa-image`, then select individual published HTML files with `just browser-qa primer_deep_learning/primer_deep_learning.html primer_deep_learning/primer_deep_learning.mathjax.html`. Use `OCI=docker` to select Docker; `BROWSER_QA_IMAGE` overrides the local image. The network-free run reports the Git revision, dirty working-tree status, image ID, test script and selected output SHA-256 hashes, browser versions, per-page passes, skips and failures. Save the output as review evidence, and bind conclusions to the recorded output hashes when the tree is dirty. The image build requires registry access; browser dependencies stay in the container.

The checks sample the skip link, named landmarks in Chromium's accessibility snapshot, the first contents toggle and fragment link, and the renderer switch. Where a sibling MathML output exists, they also Tab to the no-JavaScript fallback and follow it to maths. Pages without a sibling explicitly skip that fallback. A missing sibling with a renderer control is a failure. Select each variant that needs review, including the MathML variant to check the return switch. Run `just check-browser-qa` to exercise positive and negative container fixtures and the published retrieval/RAG editions’ offline MathJax recovery link to native MathML, and the primer catalogue’s search, filters, sorting, keyboard controls, offline links and mobile table. These checks are not exhaustive, do not test a screen reader or PDF accessibility, and do not replace the human checks in [publication accessibility](maintenance/docs/publication-accessibility.md).

For changes to embedded MathJax, run `just check-mathjax-speech` with the pinned Pandoc and browser images. The first run allows requests for the versioned fonts and speech assets on jsDelivr and saves them under `.scratch/`. The second replays them offline. The fixture checks startup, speech, Braille and bold Greek, then delays the worker and blocks the worker or a speech map to test MathML recovery. Keep the worker, map and boldsymbol versions aligned with the embedded bundle. Check representative published equations separately. Generated speech and Braille attributes alone cannot establish screen-reader behaviour.

For language tabs, first identify the intended groups in the source. Select one HTML output and pass one `--group=` argument per group, with the code block fragment IDs in source order. For example, run `just browser-qa primer_actuarial_general_insurance/primer_actuarial_general_insurance.html --group=stochastic-reserving-python,stochastic-reserving-r`. The browser checks the specified membership, tab targets, click behaviour and visible language labels without JavaScript. Repeat for other editions as needed. A count of existing tabs can miss an absent group. The reviewer still judges equivalence and checks keyboard, fragment and print behaviour.

To review a passage, select one edition and run, for example, `just browser-qa primer_digital_signal_processing/primer_digital_signal_processing.mathml.html --capture=signals-systems-and-convolution`. Normal browser checks still run. The additional offline capture creates a fresh `.scratch/browser-section-*` directory with a manifest and overlapping viewport-sized images from the heading to the next heading at the same or higher level, at 390 and 1440 px. The manifest records input hash, browser versions, section bounds, display equations and local horizontal overflow, including code blocks and tables. Inspect the tiles and scroll regions; the capture does not establish readability, keyboard or touch access, and does not switch editions when maths startup fails. Review other renderers and widths separately.

For responsive template changes, compare a freshly rendered document with its previous HTML using `python3 -I maintenance/scripts/browser-qa/responsive.py --before /path/to/old.html --after path/to/new.html --output .scratch/responsive-evidence`. The output directory must be empty. The pinned browser captures screenshots and records viewport, overflow and navigation observations; inspect the images and review the reported results as well as running the other applicable checks.


The render QA checks include document-title and main-landmark semantics, a labelled contents navigation landmark, skip-to-main navigation, section heading levels, unique section-specific TOC toggle names, and `aria-controls` targets. Follow [Publication accessibility](maintenance/docs/publication-accessibility.md) to decide and record which interactive checks apply to the changed behaviour. Ordinary content revisions record unperformed interactive checks as such. PDF visual and metadata checks remain required; changes to tagging or reading-order behaviour, or claims of support, require specialist testing. The pinned XeLaTeX PDF route currently reports `Tagged: no`; record that limitation and do not describe the PDF as tagged or PDF/UA-conformant.

For Mermaid changes, first render a small subset that exercises every new syntax feature, then run the full build. Pandoc can exit successfully even when the Mermaid CLI leaves raw fences in HTML. Search the rendered document for `graph LR`, `graph TB`, `subgraph`, `stroke-dasharray`, and `{.mermaid}`; inspect matches in context because embedded scripts may contain similar text. Confirm that every expected diagram has a rendered `figure` or `img` and that figure counts match the source. Check links, heading IDs, and `git diff --check` before committing.

Before renumbering or removing headings, search prose for embedded section references. When planning diagram replacements, inspect `text` code blocks. Agree a notation contract before parallel writers change mathematical content. When checking Markdown H1s, exclude fenced code blocks: `#` inside a fence may be a shell comment.

| Review Task | Procedure |
|---|---|
| Content passes and visual QA | Follow the [review checklist](maintenance/docs/review-checklist.md); use this guide's Render QA section as the single source for build checks. |
| Mathematical notation and writing | Follow the [maths and notation guide](maintenance/docs/math-notation.md) for symbols, theorem format, and renderer policy. |
| New or substantially revised primer | Follow the [primer production procedure](maintenance/docs/primer-production-procedure.md) alongside this guide and the review checklist. |

## Adding a Document

Run `just new-primer <short> "<Full Title>"` from the repository root to create `primer_<short>/Justfile` and `primer_<short>/primer_<short>.md`. The target may already contain only regular planning files named `primer_<short>.brief.md`, `case-contract.md` and `primer_<short>.case.md`; the recipe preserves them. It refuses symlinks, existing scaffold files and all other entries. Do not run another writer in the target directory during scaffolding: rollback checks file identity before removal, but that check and removal are not atomic. The recipe prints the remaining registration and publication steps. Before drafting, complete the [primer brief template](maintenance/docs/templates/primer-brief.md), outline a dependency-led route, and follow S4–S6 in [STYLE_GUIDE.md](STYLE_GUIDE.md) and Pass 2 of the [review checklist](maintenance/docs/review-checklist.md) for section structure. Run `just check-structure` during review; it reports H2 sections whose first H3 appears before any prose, while leaving the editorial question of section compression to the reviewer. Replace the scaffold's AUTHOR placeholder and update DATE after a substantive review, write the primer under [STYLE_GUIDE.md](STYLE_GUIDE.md), add top-level build targets and full-route entries, register its source and outputs in `maintenance/scripts/update_readme_recent.py`, and run `just readme`. Add and synchronise an `area:` label in `.github/labels.json` if this introduces a new class, and add the directory to the document-class list in [maintenance/docs/project-contract.md](maintenance/docs/project-contract.md). Render in containers and commit the source, Justfile, and required HTML/PDF outputs together. Complete the [primer audit template](maintenance/docs/templates/primer-audit.md) before release.

## Dates

`AUTHOR` names the person. `DATE` in a Justfile is the date of the last substantive content review: the document owner updates it when facts or explanations are verified or revised. A spelling, heading-case, formatting, or other mechanical sweep does not bump it. Preserve month-only precision when the source supports only a month. Use prose dates such as `7 October 2026`; use ISO dates in README tables and machine-read fields. Do not add separate refresh stamps to document titles or H1s.

## Linting and CI

`just lint-changed` compares the current branch with `${BASE_REF:-origin/main}`. A clean, synchronised `main` is expected to report zero changed Markdown files; to inspect the latest local commit, use `BASE_REF=HEAD^ just lint-changed`. File selection uses committed changes in the three-dot diff: uncommitted-only or untracked paths are not selected. For those paths, pass the source explicitly to `just lint-spell`, `just lint-md`, and `just lint-prose`; inspect the reported file count before relying on the result.

`just build-lint-image` builds the spelling checker from the digest-pinned Python image and the checksum-verified `typos` 1.51.1 release. `just lint` runs spelling, markdownlint-cli2, and Vale House prose rules on tracked primer Markdown, the root README, and Silo Markdown; it also runs offline link checks on tracked built HTML and README. `just lint-spell <path.md>`, `just lint-md <path.md>`, `just lint-prose <path.md>`, and `just lint-links <path.html>` run one checker, with no path selecting the full scope. `just lint-prose-test` checks every House rule's pass and fail fixtures in a container. `just lint-changed` checks Markdown added, modified, or renamed since `${BASE_REF:-origin/main}` using a three-dot diff and checks the full offline link baseline for CI. Markdown structure and prose lint exclude the reference-only `primer_political_systems/complete_prompt.md`; spelling still checks it. All three exclude the former `primer_building_ai_agents/README.md`. Set `OCI=podman` or `OCI=docker` to choose a container command; the default prefers Podman. Set `LINT_IMAGE`, `MDLINT_IMAGE`, `VALE_IMAGE`, or `LYCHEE_IMAGE` to use a different lint image.

`just lint-links` uses the tagged lychee container and `lychee.toml` with `--offline` and fragment checks. It reads each committed HTML file in place, so fragment IDs come from Pandoc's published output. The scope includes built primer, Silo, and workbook HTML, `catalogue.html` and the root README; `maintenance/build/doc_template.html` is a template. Each finding is `ENFORCED` for a path in `maintenance/lint/enforced-links.txt` and `ADVISORY` otherwise. The manifest contains paths that were clean when the gate was added; stale or duplicate entries fail the command. Add newly clean published HTML after review. Data URIs and external URLs are excluded in offline mode by lychee, while `.scratch/` and the retired article HTML tree are excluded by configuration. `just lint-links-online` checks the published Markdown sources and README with network access and always reports rather than gating. The independent `links.yml` workflow runs that report weekly or on manual dispatch and uploads it as an artefact; it never files issues. Review the report before scheduling content fixes.

Every finding is printed with `ENFORCED` or `ADVISORY` and a source line. `maintenance/lint/enforced-spelling.txt` lists zero-finding documents whose future findings fail the command. A manifest entry must be a current repository-relative in-scope path; stale entries are errors. Silo files remain advisory until #166, including the two zero-finding Silo files recorded in the initial manifest. Each sweep PR adds its cleared document to the manifest. The summary reports checked files, both finding counts, and the number of `<!-- typos: ignore-line -->` markers. Review those markers manually: they suppress the entire source line. For an exact copied title or quotation, put it on a separate line with no unrelated prose before adding the marker; check the rest of the paragraph normally. Do not add a word to the global allowlist merely to preserve one title, as that also exempts ordinary prose. Run `just lint-spell-test` to exercise the title exception and ordinary spelling detection.

markdownlint-cli2 uses `.markdownlint-cli2.yaml` with the selected structure, markup and accessibility rules; `gaming_silo_rpg/.markdownlint-cli2.yaml` permits that class's asterisk bullets. MD040 (untagged code fences) and MD045 (images without alt text) fail for every markdownlint-scanned file. MD001 (heading increments), MD025 (one H1) and MD034 (bare URLs) fail only for primer paths in `maintenance/lint/enforced-structure.txt`; other findings remain advisory. Add a primer to that manifest only after its #136 structure row is merged and all three rules are clear. Entries must be current repository-relative primer Markdown paths; stale or duplicate entries fail the command. The report gives source lines and per-file and per-rule baseline counts. Rules MD013, MD033, MD041, MD012, MD022, MD031, MD032, MD060 and MD007 remain disabled to avoid whitespace churn or changes that do not affect rendered output. An MD036 advisory on a multi-language code label usually means the bold label lacks its trailing colon (see M9 in the style guide).

Vale reads `.vale.ini` and the repository's House rules in `.vale/styles/House/`; no external style packages are loaded. `House.Hedging` is enforced everywhere prose lint runs, while `House.USDate` is enforced for `maintenance/lint/enforced-spelling.txt` entries and `House.HeadingCase` plus `House.HeadingMinor` for primers listed in `maintenance/lint/enforced-headings.txt`. The second heading rule explicitly checks S1's 20 minor words; both heading checks require human review for proper names and code identifiers. Add a primer to the heading manifest only after its heading sweep has cleared both rules. All other House findings remain advisory. `maintenance/lint/vale-usdate-existing.txt` records one pre-existing US-date finding in an otherwise spelling-enforced primer; it is advisory until #141 removes it. New date findings still fail, and a stale or duplicated exception fails the reporter. The two-primer `House.FillerCluster` pilot covers evaluation loop and numerical analysis; `House.WeaselWords` runs only on the three contested-subject primers. The separate density check uses the single filler list in `House/Filler.yml` and reports rates above 1.0 per 1,000 prose words as advisory. Vale skips Markdown code; explicit token and block ignores cover inline and display maths. `House.LogicalPunctuation` requires human review for complete quoted sentences.

`_typos.toml` uses `en-gb` and ignores fenced code, inline code, maths, Markdown link targets, and explicitly marked lines because their spelling may be fixed by syntax or source material. The patterns cover ordinary Markdown forms; reviewers must still judge copied quotations, proper names, and unusual markup. An empty `[default.extend-words]` is intentional at the initial baseline: add an exception only for a verified proper name, standard, API, or paper title, with a reason comment. Do not exempt a technical concept merely because a source uses US spelling. The spelling scan does not change files, and advisory findings remain visible until the relevant sweep. Run the render and manual QA steps above where the PR changes published output.

### Checks

Run `just check` from the repository root. It uses the digest-pinned Python image from `maintenance/build/images.just`, Python's standard library in isolated mode, and the `OCI` runtime setting. The default runtime is Podman when installed, otherwise Docker. The freshness check reads full Git history, so a shallow checkout is insufficient. For linked worktrees, `check-fresh` resolves the per-worktree and common Git directories on the host and mounts both read-only in the container. The container runtime must be able to access those host paths; remote runtimes or restrictive SELinux policies may require corresponding read access. Git metadata stored through object alternates outside the common directory is not supported. Each check also has its own recipe:

| Recipe | What it verifies | Negative test on a disposable copy |
|---|---|---|
| `check-meta` | Every built Markdown source has a fence-aware H1 matching its Justfile or per-recipe title; author is a name or team, and review date has day or month precision. Known title differences must have a reason in `maintenance/lint/check-meta-known.txt`. | Change one `TITLE` word in a primer Justfile, then run `just check-meta`. |
| `check-variants` | Each maths toggle has both variants and the Justfile opt-in; variants require maths outside code fences and inline code. | Remove one `.mathml.html` file, then run `just check-variants`. |
| `check-mermaid` | Published HTML has no raw Mermaid and has one filter-produced image for each source Mermaid fence. The filter's image caption, carried into the HTML accessibility label, identifies its images without counting plots. | Add `graph LR` to an HTML text node, then run `just check-mermaid`. |
| `check-fresh` | Each committed HTML and PDF output was last changed at or after its source in Git ancestry. The Building AI quick reference has HTML only. | Commit a one-word source edit without rendering, then run `just check-fresh`. |
| `check-readme` | Generated README tables and the HTML catalogue match the registry and review dates, and registry tests pass. | Change one catalogue row by hand, then run `just check-readme`. |

For negative tests, create a throwaway branch or copy under `.scratch/`, make only the named change, record the failed recipe and its message, and discard the disposable checkout. Do not run those mutations against the working branch. An empty known-mismatch file means there are no current exemptions; each future entry must use `source/path.md | reason`.

## Third-Party Content

Do not republish third-party material without a licence record; see `NOTICE` for the current attributions and reuse boundaries. A prompt file retained as a reference must carry a reference-only header identifying its source and status. Link to the upstream work when reuse rights are unclear.

## Silo Reference Sheets

A PR that changes a Silo bible's content updates its companion reference sheet in the same PR; purely mechanical sweeps are exempt. See the [Silo RPG README](gaming_silo_rpg/README.md) for the document-class conventions.

## Pull Request Workflow

Work issue-first and keep one coherent milestone per PR: a bounded,
independently reviewable outcome with explicit acceptance criteria. A milestone
may complete several related issues or a defined part of a larger issue. Split
unrelated outcomes into separate PRs. Select a primary issue for the branch name
and reference every issue addressed in the PR body. Start the first non-blank
line with a reference to the primary issue. Use `Closes #N`, `Fixes #N`, or
`Resolves #N` only when the PR completes that issue; otherwise use `Refs #N`.
Put each additional issue reference on its own line, repeating the keyword. Do
not put multiple closing keywords on the first line: GitHub's comma-separated
form closes only the first issue. For partially addressed issues, state what
this milestone completes and record the remaining work in the issue. Typos and
single-line fixes may use a PR without a separate issue. For a typo or
single-line fix without an issue, start the body with
`No-issue: <non-empty reason>`, for example `No-issue: typo in README`.
Cross-repository references
such as `Closes owner/repo#N` are accepted. The first non-blank line is checked
on PR opening, editing, synchronisation, and reopening. Serialise work on a
primer through #136, heading case, #141, and #138; avoid two open PRs on the
same primer. A cross-primer sweep has one tracking issue with a per-primer
checklist.

For substantial work, prefer small atomic commits with one coherent purpose.
Separate planning or policy changes, shared infrastructure, document content,
and registration where that keeps review and rollback clear. Keep a primer's
source and required HTML/PDF outputs in the same commit; do not split a
published document from the outputs needed to render it.

The PR workflow reports separate `checks` and `pr-body` statuses. `checks` builds the lint image, runs `just lint-changed` against the base branch, and runs `just check` with Docker. `pr-body` checks the opening reference or no-issue reason. The workflow does not render documents or check online links. Repository owners must require both statuses on `main` in Settings, Rules; the workflow cannot set that protection itself.

Use `<type>/<issue#>-<slug>` branches and never commit directly to `main`. `.github/labels.json` is the source of truth for one priority, one type, at least one area, and one effort label. Squash merge by default; explain a merge commit when preserving individual commits or a stacked chain matters. Check changed paths and generated outputs before opening the PR. Published pages link to Pages-excluded project instructions through GitHub blob URLs, because `_config.yml` excludes `CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING.md`, and `maintenance/` from Pages.
