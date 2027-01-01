# Executable Primer Examples

This document defines the policy and build contract for running selected code
examples from the technical primers. The shared Python, R, and Julia runtimes
are available, together with the opt-in executable-example runner. This policy
does not make existing examples executable.

## Purpose and Boundary

Primer code has two legitimate roles. Some snippets are intended to be copied
and adapted as explanations. Others are complete, deterministic examples that
should be executed to catch syntax errors, stale APIs, incorrect imports, and
claims about numerical results. The repository must distinguish those roles
explicitly rather than treating every fenced code block as a test.

The executable-example system covers selected Python, R, and Julia examples in
Pandoc primers. It is separate from document rendering: the Pandoc image
continues to render primers, the executable-example R runtime uses
`localhost/primers-r-runtime:4.5.3`, the existing Rocker image continues to
generate R figures, the executable-example Julia runtime uses
`localhost/primers-julia-runtime:1.12.7`, and the workbook retains its
independent Quarto image and render workflow. This system does not replace or
broaden those images.

## What Is Executable

An example is executable only when all of the following are true:

- it is complete enough to run without hidden notebook state or private data;
- its dependencies are declared by the selected language runtime or by the
  primer's explicit example configuration;
- it has a deterministic or bounded result suitable for an assertion, an
  exit-status check, or a documented output check;
- it does not require credentials, network access, a GPU, an interactive
  terminal, or an external service; and
- it is listed in that primer's execution manifest.

The manifest is the allowlist. A fenced block is not executable merely because
it has a recognised language label, appears in a published primer, or happens
to be syntactically valid.

The following remain illustrative unless a later audit converts them into
complete manifest entries:

- pseudocode and abbreviated fragments;
- snippets containing placeholders such as `...`, `<your-value>`, or
  `YOUR_API_KEY`;
- API sketches whose imports or surrounding application are omitted;
- examples that depend on private data, credentials, network services, a GPU,
  a long-running job, or interactive state; and
- intentionally language-neutral or comparative snippets that explain an idea
  without claiming to be a runnable program.

When an example is executable, the source should make its contract visible:
use a self-contained script or a delimited block, state important
assumptions, and assert the meaningful result rather than merely printing a
value.

## Repository Layout

The shared implementation will use these conventions:

```text
maintenance/build/
  runtime/
    python/          # Python Containerfile and dependency lock
    r/               # R Containerfile and package lock
    julia/           # Julia Containerfile, Project.toml, Manifest.toml
  examples.just     # language dispatch and common execution recipes

primer_<name>/
  examples/
    manifest.toml    # explicit executable-example allowlist
    ...              # scripts or extracted runnable examples
```

Each manifest is `examples/manifest.toml`, with a top-level integer
`schema_version` (currently `1`) and one `[[examples]]` table per executable
entry. Entries use this schema:

```toml
schema_version = 1

[[examples]]
id = "gradient-check"
language = "python"
script = "examples/gradient_check.py"
profile = "python-base"
working_dir = "."
timeout_seconds = 30
```

`id` is unique within the primer and is the selector accepted by `just
examples`. `language` is one of `python`, `r`, or `julia`. Each entry uses
exactly one of `script` or `markdown` plus `fence`; these are paths contained
by the primer directory. The profile must match the language.

- Python profiles include `python-base`, `python-data`, `python-torch`,
  `python-duckdb`, `python-chain`, `python-tensorflow`, `python-flax` and
  `python-transformers`.
- R profiles include `r`, `r-graph`, `r-chain` and `r-solvers`.
- Julia profiles include `julia` and `julia-solvers`.

`timeout_seconds` is an optional
integer from 1 to 600. Unknown keys, duplicate IDs, unsupported
language/profile pairs, invalid timeouts, and paths that escape the primer
directory fail closed. `working_dir` is an optional directory within the primer
and controls the container working directory. Example scripts must assert
meaningful results themselves; a zero exit status is the success condition, and
stdout/stderr are retained in the runner report. The runner processes entries
in manifest order and stops on the first failure.

Keep an example in its script when possible. A script may read its own
read-only primer tree and may write only below the runner-provided temporary
output directory. Do not place generated files in the primer checkout.

The runner must use repository-relative paths and reject manifest entries that
escape the primer directory. It must report the primer, example identifier,
language, command, and captured failure so that a contributor can
repair the example without reproducing the whole build locally.

## Runtime Responsibilities

Each language image is a reproducible execution environment, not a general
development image. It is responsible for:

- a digest-pinned base image and explicitly recorded language version;
- the smallest justified shared package set for examples migrated into the
  common runtime;
- a lockfile or equivalent package-resolution record;
- a non-interactive probe that verifies the interpreter and shared packages;
- a documented update process for base images and dependencies; and
- a stable working-directory and input/output contract for the runner.

Primer-specific packages should not be added to a shared image merely because
one primer uses them. If a dependency is needed by only one primer,
the manifest and follow-up implementation should make that exception explicit
or provide a separately justified image layer. Image size and cold-build time
must be measured before adding a package set to CI.

The Python, R, and Julia images are independent. A failure in one language
must identify that language and must not silently fall back to the Pandoc,
R-figure, lint, or workbook images.

### Python Runtime Profiles

Issue #310 provides two deliberately separate Python profiles. The base image
uses Python 3.12.15 on the digest-pinned `python:3.12.15-slim-bookworm` image
and installs the exact versions in
`maintenance/build/runtime/python/requirements.lock`: NumPy, SciPy, and Matplotlib.
The CPU PyTorch profile is built on that image and adds the exact versions in
`requirements-pytorch.lock` plus PyTorch 2.14.1 from the official CPU wheel
index recorded in `torch-cpu.lock`. PyTorch is not part of
the base image because it is large and only a subset of numerical examples
needs automatic differentiation.

The image entrypoints run `probe.py`. The probe asserts the Python minor
version, imports every shared package, performs a small NumPy/SciPy operation,
and, for the PyTorch profile, differentiates a scalar square. Run
`just build-python-runtimes` followed by `just probe-python-runtime` and
`just probe-python-torch` after changing a pin. Both probes must pass with
network access disabled. The profile is intended for the host
architectures for which the selected upstream wheels are published; adding
another architecture requires a separate build and probe review.

The lock inputs are updated as a reviewed set. A runtime update must record
the new base digest or package pins, rebuild both images from a clean local
cache, rerun the probes, and measure image size and cold-build time before CI
adoption. The repository-check `PYTHON_IMAGE` remains independent and must
not be used as an executable-example runtime.

### Knowledge-Graph DuckDB Runtime

The knowledge-graph primer owns the narrowly scoped image in `primer_knowledge_graph/runtime/`. Its Containerfile pins Python 3.12.15 using `python:3.12.15-slim-bookworm@sha256:34386ef0cb081344d7ec1c103ba398e6e9f64e9ab3a1509accc92a4e24a07258`; `requirements.lock` pins DuckDB 1.4.3. The example creates and reopens a file-backed DuckDB database under the runner's temporary output directory; the image does not provide a Neo4j server.

The runner profile is `python-duckdb`, with image `localhost/knowledge-graph-python:1.4.3` and override `PYTHON_DUCKDB_RUNTIME_IMAGE`. Build and probe the image from the repository root:

```sh
just build-python-duckdb-runtime
just probe-python-duckdb-runtime
just examples knowledge_graph knowledge-graph-python
```

Run `just examples-all` after building all required images to execute every opted-in example. The runner disables networking and supplies temporary writable output; the DuckDB file is discarded with that temporary directory after the run. The image build needs network access or a populated cache; the probe and example run offline. A Neo4j service check remains a future specialised smoke test and is not covered by this profile.

For updates, the primer maintainer reviews the base digest, Python and DuckDB pins, wheel availability, and example behaviour together, updates the primer-owned runtime and any image tag and CI references as one change, and rebuilds from a clean cache. Run the offline version probe, runner unit tests, and the knowledge-graph example; record architecture, cold-build time, and image size before CI adoption. The initial image has been built and its offline probe and Python example have passed in this checkout; clean-cache timing, image size, and multi-architecture support still require the normal release review.

### R Runtime

Issue #311 provides a separate executable-example R runtime tagged
`localhost/primers-r-runtime:4.5.3` by default. Build and run its offline probe
from the repository root with `just build-r-runtime probe-r-runtime`. Set
`R_RUNTIME_IMAGE` to override the tag. The existing `ROCKER` image and its
figure recipes remain unchanged; they continue to serve plot generation. The
digest-pinned `rocker/r-ver` base supplies the dated P3M CRAN snapshot for
direct and transitive CRAN packages. The MLverse CPU `torch` package and its
LibTorch/Lantern payload are explicit exceptions recorded under
`maintenance/build/runtime/r/`. The probe checks the installed R, direct package, and
native torch versions with networking disabled. The last clean local build took
66 seconds and produced 2,099,951,961 bytes on x86_64.

### Tabular Python Runtime

The opt-in `python-data` profile provides pandas 2.3.3 on the scientific Python
base. Its default image is `localhost/primers-python-data:2.3.3`, overridable by
`PYTHON_DATA_RUNTIME_IMAGE`. Build and run its offline probe with
`just probe-python-data-runtime`; installation at build time requires access to
the pinned package versions in `maintenance/build/runtime/python/data-requirements.lock`.
The recipe builds first, which may need network access; the subsequent probe and
example execution run without network access.

### Graph-analysis and Tabular R Runtime

The opt-in `r-graph` profile is tagged
`localhost/primers-r-graph-runtime:4.5.3` by default. It is derived from the
minimal R runtime and adds `igraph`, `tidygraph`, `ggraph`, `dplyr` and
`lubridate` 1.9.5. The [direct package lock](../build/runtime/r-graph/packages.lock)
records the expected versions. The inherited P3M snapshot of 23 April 2026
supplies these packages and their transitive dependencies.

Build and probe the profile with `just probe-r-graph-runtime`. Set
`R_GRAPH_RUNTIME_IMAGE` to use a separate image tag. The build may need network
access or a populated cache. The offline probe checks package versions,
constructs a Laplacian and mutates a tidy graph. It also checks that
`lubridate::floor_date` and `dplyr` group transactions on 1 and 28 February
2025 together and count the 1 March transaction separately.

Tabular R examples may reuse this profile for dplyr, lubridate, tidyr and
ggplot2. After changing a pin, rebuild and probe the dependent `r-chain` image
with `just build-r-chain-runtime probe-r-chain-runtime` and run
`just examples-all` with the required profiles available.

### Numerical Solver R Runtime

The opt-in `r-solvers` profile adds `glmnet` 4.1-10, `nleqslv` 3.3.7 and
`deSolve` 1.42 to the shared R runtime. The [direct package lock](../build/runtime/r-solvers/packages.lock)
records the expected versions. The base image supplies the dated P3M snapshot
for direct and transitive dependencies. Set `R_SOLVERS_RUNTIME_IMAGE` to
override `localhost/primers-r-solvers:4.5.3`.

Run `just build-r-runtime` if the base image is missing, then run
`just build-r-solvers-runtime probe-r-solvers-runtime`. The build may need
network access. The offline probe checks versions, a ridge fit against the
normal equations for a response with non-unit root mean square, a root solve
that reaches its iteration limit and the LSODA endpoint for exponential decay.
These checks cover the stated fixtures. A primer must still declare and check
its own executable examples in the manifest.

### Julia Runtime

Issue #312 provides a separate executable-example Julia runtime tagged
`localhost/primers-julia-runtime:1.12.7` by default. Build and run its offline
probe from the repository root with `just build-julia-runtime probe-julia-runtime`.
Set `JULIA_RUNTIME_IMAGE` to override the tag. The image
uses the amd64 digest-pinned official `julia:1.12.7-bookworm` base. Its
committed `Project.toml` and generated `Manifest.toml` provide the shared
ForwardDiff and Zygote environment used by the automatic-differentiation
examples. The Containerfile instantiates and precompiles that environment
during the network-enabled build; the probe checks Julia, package versions, and
deterministic derivative values with networking disabled.

The manifest pins Julia package source trees and versions, but it does not make
binary artifacts identical across architectures. The initial runtime therefore
records amd64 as its supported build target. Update the Julia base and the
project/manifest together, rebuild from a clean cache, rerun the offline probe,
and record cold-build time and image size before adopting a new version. The
initial clean local build took 75 seconds and produced an image of
1,315,152,893 bytes on x86_64; this is a planning measurement, not a CI
guarantee.

### Deep learning CPU comparisons

The four CPU probes run the published CNN, LSTM, self-attention and
two-layer classifier in PyTorch, TensorFlow/Keras and JAX/Flax. Each checks
output shape and finiteness, then changes the batch size and, for sequence
models, the sequence length. Separate images keep TensorFlow and JAX
independent. Transformers uses the existing CPU PyTorch base.

| Profile | Direct packages | Image override | Default image |
|---|---|---|---|
| `python-tensorflow` | TensorFlow CPU 2.20.0, Keras 3.12.0 | `PYTHON_TENSORFLOW_RUNTIME_IMAGE` | `localhost/primers-python-tensorflow:2.20.0` |
| `python-flax` | JAX and jaxlib 0.8.1, Flax 0.12.2 | `PYTHON_FLAX_RUNTIME_IMAGE` | `localhost/primers-python-flax:0.12.2` |
| `python-transformers` | Transformers 4.57.3, PyTorch 2.14.1+cpu | `PYTHON_TRANSFORMERS_RUNTIME_IMAGE` | `localhost/primers-python-transformers:4.57.3` |

Build the images with network access. The Transformers build also builds
the CPU PyTorch image. The probes run offline.

```sh
just build-python-tensorflow-runtime build-python-flax-runtime build-python-transformers-runtime
just probe-python-tensorflow-runtime probe-python-flax-runtime probe-python-torch-listings probe-python-transformers-runtime
```

The loader probe creates a small seeded BERT classifier and matching
vocabulary in temporary storage, then runs the published loader. It
compares token IDs, attention masks and logits with the local reference.
It needs no pretrained download. The VAE and diffusion fragments require
surrounding model and training state and remain illustrative.

The three additional locks in [the Python runtime directory](../build/runtime/python/)
pin the extra Linux x86-64 wheels by version and SHA-256. For updates,
resolve against the corresponding pinned base, check wheel availability
for Python 3.12.15, regenerate the affected lock as a set and verify the
hashes. Rebuild without cache, check `pip check` and the offline probes,
then record size and elapsed time. The base locks retain their own
version-pinning policy.

### Julia numerical comparisons

The opt-in `julia-solvers` profile uses a separate Julia 1.12.7 environment
on the same pinned amd64 base. It supplies NLsolve, Arpack, Interpolations,
QuadGK, DifferentialEquations, LsqFit, Lasso, GLM, Roots and Optim. The
[project](../build/runtime/julia-solvers/Project.toml) and
[manifest](../build/runtime/julia-solvers/Manifest.toml) pin the dependencies.
Set `JULIA_SOLVERS_RUNTIME_IMAGE` to override
`localhost/primers-julia-solvers:1.12.7`.

Run `just build-julia-solvers-runtime` with registry access, then
`just probe-julia-solvers-runtime` offline. The specialised probe reads
the current Numerical Analysis Markdown, matches each selected Julia fence
by a unique code fragment and runs the full body with its published inputs.
It supplies the earlier bisection definition for the Roots comparison,
a quadratic objective for Optim and explicit data for the Lasso path.
The probe checks the reported solutions
against independent results and tests changes to the inputs. The separate
plot and Flux sketches require their own dependencies and are outside this
profile.

The [runtime probes workflow](../../.github/workflows/runtime-probes.yml)
runs on relevant changes and by manual dispatch. The probes use the example
runner's read-only checkout, temporary output directory and offline container
controls. They leave the primers' execution manifests and published files
untouched. When updating dependencies, review both lock files together,
rebuild from a clean cache, repeat the probe and record the architecture,
build time and image size.

## Runner Contract

The runner is exposed through repository-root and shared per-primer `just`
recipes:

```sh
# From the repository root: run every entry in one primer
just examples numerical_analysis

# From the repository root: run selected IDs in manifest order
just examples numerical_analysis gradient-check matrix-solve

# From a primer directory: run every entry or selected IDs for this primer
just examples
just examples gradient-check

# From the repository root: run every primer with a manifest
just examples-all
```

The root recipe takes a primer directory name without `primer_` (for example,
`numerical_analysis`); the per-primer recipe needs no primer argument. The
`examples-all` recipe discovers every `primer_*/examples/manifest.toml` in
deterministic path order, validates each manifest before execution, and
rejects absolute, traversal, missing, or symlinked inputs. Adding a manifest
does not require a second CI allowlist edit. The runner is invoked with host
`python3 -I` and uses the repository's existing
Podman-first/Docker-fallback selection, Podman keep-ID user namespace, and
SELinux mount suffix conventions for runtime containers. It exposes no host
credentials and disables networking. Its container invocation must:

- use the repository's existing Podman/Docker detection and user/mount flags;
- mount source material read-only wherever the example does not need to edit
  it;
- provide a fresh temporary writable output directory for generated files;
- disable network access by default, with no credential passthrough;
- run from a stable container path with a predictable locale and environment;
- clean up the container and temporary output on success or failure; and
- leave the Git working tree unchanged.

Build the needed language image before running examples: `just
build-python-runtimes`, `just build-python-duckdb-runtime`, `just build-r-runtime`, or `just build-julia-runtime`
from the repository root. The runner does not build images implicitly. Use
`just --list` in a primer directory or at the repository root to inspect the
available recipes.

Examples that intentionally write files must write only below the temporary
output directory and must assert or enumerate the expected artefacts. The
runner must not infer executable examples from Markdown fences and must fail
closed when a manifest entry is malformed or names an unsupported language.

## Reproducibility and Updates

Base image references are pinned by digest. Language package versions are
recorded in the image build context: Python uses a locked requirements input,
R uses a dated Rocker/P3M CRAN snapshot plus a direct-package expectation file,
and Julia uses both `Project.toml` and `Manifest.toml`. The selected mechanism
may vary by ecosystem, but an unbounded install such as `pip install package`
or `install.packages("package")` is not an acceptable runtime contract.

Each image issue must record the versions and digests it adopts, provide a
clean-build probe, and state how updates are reviewed. Updating a runtime must
be allowed to surface example failures; it must not silently change the
meaning of an example or overwrite generated primer outputs.

## CI Adoption

Example execution is initially opt-in and limited to migrated manifest
entries. The first CI integration should measure cold-build duration and image
size, use a bounded timeout, and run only examples that meet the contract
above. It must not make every existing code fence a mandatory test. A failed
example should identify the manifest entry and preserve enough logs to
diagnose it.

Issue #314 records the first migration in
[the executable-example inventory](executable-example-migration.md). It begins
with representative examples from the ML optimisation, numerical analysis,
and digital signal processing primers, then expands only when the manifest and
runtime contracts have proved stable.

The corresponding GitHub Actions job is path-scoped and opt-in. It builds only
the runtime profiles used by the migrated entries, probes them with networking
disabled, and runs discovered manifests. It is deliberately separate
from the general repository checks so image-build time and example failures do
not obscure rendering, lint, or workbook failures.

## Work Decomposition

The issues below are deliberately separated so that architecture, images,
execution policy, and content migration can be reviewed independently:

| Issue | Responsibility | Prerequisites | Not included |
| --- | --- | --- | --- |
| #309 | This policy, directory contract, and dependency boundaries | None | Runtime images or migrated examples |
| #310 | Pinned Python runtime, lock input, probe, and documentation | #309 | Generic runner and broad example migration |
| #311 | Pinned R runtime, lock input, probe, and documentation | #309 | Replacing the Rocker figure workflow |
| #312 | Pinned Julia runtime, project/manifest, probe, and documentation | #309 | Generic runner and broad example migration |
| #313 | Shared runner, manifest schema, language dispatch, temporary I/O, and per-primer wrappers | #309, #310, #311, #312 | Auditing or migrating every existing code fence |
| #314 | Example audit, selected migrations, assertions, and affordable opt-in CI | #309, #310, #311, #312, #313 | Making all snippets mandatory on the first pass |

Changes to the catastrophe workbook remain outside this sequence. Its Quarto
and combined R/Python image are a separate build system with its own recipes
and dependency policy.


### Reserving runtime probes

The optional `python-chain` profile uses Python chainladder 0.10.1 atop the
`python-data` image, with version-pinned additional Python dependencies in
`maintenance/build/runtime/python/chain-requirements.lock`. The `r-chain`
profile uses R ChainLadder 0.2.21 atop `r-graph` and resolves transitive R
dependencies from its inherited dated P3M snapshot. Build with
`just build-python-chain-runtime` and `just build-r-chain-runtime`; run the
separate `just probe-python-chain-runtime` and `just probe-r-chain-runtime`
offline after building. Local base image tags can be retargeted, Python pins do
not include artifact hashes, and the R snapshot resolves transitive versions:
these constraints limit reproducibility beyond the named package versions.

The probes check the stated four-row triangle's Mack ultimate values and total
standard error (about 20.955667); the Python probe also checks residual
resampling returns the expected shape. Neither probe checks process simulation
or validates a bootstrap interval. In the exploratory R 0.2.21 test, the
stipulated triangle's estimated dispersion was below one; using the package's
`od.pois` process produced invalid negative-binomial parameters, NA warnings
and all-zero simulated totals. Do not treat those totals as an interval. A
gamma-process experiment is a different distribution, not an ODP fix.
