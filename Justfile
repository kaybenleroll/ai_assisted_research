set shell := ["bash", "-c"]

import 'maintenance/build/images.just'
import 'maintenance/build/examples.just'

OCI := env_var_or_default("OCI", `command -v podman >/dev/null 2>&1 && echo podman || echo docker`)
PYTHON_OCI_FLAGS := if OCI == "podman" { "--userns=keep-id" } else { "--user=" + `id -u` + ":" + `id -g` }
MOUNT_SUFFIX := if OCI == "podman" { ":z" } else { "" }

# Run all opted-in examples, or selected IDs, in one primer.
examples primer *IDS:
  just --justfile "{{justfile_directory()}}/Justfile" run-examples "{{justfile_directory()}}" "primer_{{primer}}" {{IDS}}

# Run every primer that has an executable-example manifest.
examples-all:
  python3 -I maintenance/build/examples/run.py --repo-root "{{justfile_directory()}}" --all

default:
  @just --list

# Create a Pandoc primer skeleton; finish the printed registration steps before publishing
new-primer $short $title:
  python3 -I maintenance/scripts/new_primer.py "$short" "$title"

# Generate the README tables and primer catalogue from Justfile review dates
readme:
  {{OCI}} run --rm {{PYTHON_OCI_FLAGS}} -v "{{justfile_directory()}}:/repo{{MOUNT_SUFFIX}}" -w /repo {{PYTHON_IMAGE}} python maintenance/scripts/update_readme_recent.py

# Check README and primer catalogue generation without changing files
readme-check:
  {{OCI}} run --rm {{PYTHON_OCI_FLAGS}} -v "{{justfile_directory()}}:/repo{{MOUNT_SUFFIX}}" -w /repo {{PYTHON_IMAGE}} python3 -I maintenance/scripts/update_readme_recent.py --check

# Check committed metadata, renderer variants, Mermaid, freshness, and README generation
check: check-codex-routing-hook-tests check-new-primer-tests check-git-history-tests check-agent-contract check-agent-loop-example check-render-qa check-mathml-fallback check-primer-draft-check-tests check-primer-evidence-tests check-primer-audit-tests check-primer-evidence-changed check-meta check-variants check-mermaid check-fresh check-readme

# Test the optional Codex CLI routing hook.
check-codex-routing-hook-tests:
  python3 -I -m unittest discover -s maintenance/tests -p test_codex_routing_hook.py

# Exercise fresh and planning-first scaffolding and failure recovery.
check-new-primer-tests:
  python3 -m unittest discover -s maintenance/tests -p test_new_primer.py

# Check brief metadata and the concept matrix before audit handoff.
check-primer-brief brief:
  python3 -I maintenance/scripts/check/primer_evidence.py --brief-only "{{brief}}"

# Validate a tracked brief and its revision-bound audit.  This is structural only.
check-primer-evidence brief audit:
  python3 -I maintenance/scripts/check/primer_evidence.py "{{brief}}" "{{audit}}"

# Check a first-draft checkpoint record against the reviewed source revision.
primer-draft-check brief revision source:
  python3 -I maintenance/scripts/check/primer_draft_check.py "{{brief}}" --source-revision "{{revision}}" --source "{{source}}"

# Check a proposed review assignment before dispatch.
primer-review-preflight $brief $revision $source $record:
  python3 -I maintenance/scripts/check/primer_review_preflight.py "$brief" "$revision" "$source" "$record"

# Verify the actual formal assignment against the coordinator's bound declaration.
primer-review-verify $brief $revision $source $binding $reviewer $scopes:
  python3 -I maintenance/scripts/check/primer_review_preflight.py "$brief" "$revision" "$source" "$binding" --reviewer "$reviewer" --scope "$scopes"

check-primer-draft-check-tests:
  python3 -I -m unittest discover -s maintenance/tests -p 'test_primer_draft_check.py'
  python3 -I -m unittest discover -s maintenance/tests -p 'test_primer_review_preflight.py'

# Run the repeatable checks for one primer; optionally override its complete build recipe.
primer-audit project $build_recipe="":
  #!/usr/bin/env bash
  set -euo pipefail
  root="{{justfile_directory()}}"
  brief_rel="{{project}}/{{project}}.brief.md"
  audit_rel="{{project}}/{{project}}.audit.md"
  brief="$root/$brief_rel"
  audit="$root/$audit_rel"
  source_name="$(sed -n 's/^SOURCE_MD[[:space:]]*:=[[:space:]]*"\([^"]*\)"/\1/p' "$root/{{project}}/Justfile")"
  source_rel="{{project}}/$source_name"
  source="$root/$source_rel"
  audit_revision="$(python3 -I "$root/maintenance/scripts/check/primer_audit.py" --print-source-revision "$audit")"
  python3 -I maintenance/scripts/check/primer_draft_check.py "$brief" --source "$source" --source-revision "$audit_revision" --audit-legacy-registry "$root/maintenance/docs/primer-draft-check-legacy.json"
  python3 -I maintenance/scripts/check/primer_evidence.py "$brief" "$audit"
  python3 -I maintenance/scripts/check/primer_audit.py --repo-root "$root" --project "{{project}}"
  if [[ -f "$root/{{project}}/examples/manifest.toml" ]]; then
    python3 -I maintenance/build/examples/run.py --repo-root "$root" "{{project}}"
  fi
  if [[ -z "$build_recipe" ]]; then
    recipes="$(just --justfile "$root/{{project}}/Justfile" --summary)"
    for candidate in full all-retained all; do
      if [[ " $recipes " == *" $candidate "* ]]; then
        build_recipe="$candidate"
        break
      fi
    done
  fi
  if [[ -z "$build_recipe" ]]; then
    printf 'No complete build recipe found for %s\n' '{{project}}' >&2
    exit 1
  fi
  just --justfile "$root/{{project}}/Justfile" "$build_recipe"
  python3 -I maintenance/scripts/render_qa.py "{{project}}"
  python3 -I maintenance/scripts/check/check.py fresh
  bash maintenance/scripts/lint.sh --md "$source_rel" "$audit_rel"
  bash maintenance/scripts/lint.sh --links "${source_rel%.md}.html"

check-primer-evidence-tests:
  python3 -I -m unittest discover -s maintenance/tests -p 'test_primer_evidence*.py'

check-primer-audit-tests:
  python3 -I -m unittest discover -s maintenance/tests -p 'test_primer_audit.py'
  python3 -I -m unittest discover -s maintenance/tests -p 'test_primer_outline_compare.py'
  python3 -I -m unittest discover -s maintenance/tests -p 'test_primer_state_fixtures.py'

# Validate changed projects that have opted into tracked brief and audit evidence.
# BASE_REF matches lint-changed; include committed, staged, and local changes.
check-primer-evidence-changed:
  #!/usr/bin/env bash
  set -euo pipefail
  root="{{justfile_directory()}}"
  base="${BASE_REF:-origin/main}"
  merge_base="$(git -C "$root" merge-base "$base" HEAD)"
  paths="$(mktemp)"
  trap 'rm -f "$paths"' EXIT
  git -C "$root" diff --no-renames --name-only -z --diff-filter=ACDMRT "$base...HEAD" -- 'primer_*/*' > "$paths"
  git -C "$root" diff --cached --no-renames --name-only -z --diff-filter=ACDMRT HEAD -- 'primer_*/*' >> "$paths"
  git -C "$root" diff --no-renames --name-only -z --diff-filter=ACDMRT -- 'primer_*/*' >> "$paths"
  while IFS= read -r -d '' staged_path; do
    if ! git -C "$root" diff --quiet -- "$staged_path"; then
      printf 'Staged primer path differs from working tree: %s\n' "$staged_path" >&2
      exit 1
    fi
  done < <(git -C "$root" diff --cached --no-renames --name-only -z --diff-filter=ACDMRT HEAD -- 'primer_*/*')
  git -C "$root" ls-files --others --exclude-standard -z -- 'primer_*/*' >> "$paths"
  evidence_in_index() {
    local path="$1"
    [[ -f "$root/$path" ]] && git -C "$root" cat-file -e ":$path" 2>/dev/null && \
      git -C "$root" diff --quiet -- "$path" && \
      { git -C "$root" cat-file -e "HEAD:$path" 2>/dev/null || \
        git -C "$root" diff --cached --name-only --diff-filter=A HEAD -- "$path" | grep -Fxq -- "$path"; }
  }
  declare -A projects=()
  while IFS= read -r -d '' path; do
    project="${path%%/*}"
    [[ "$project" == primer_* ]] && projects["$project"]=1
  done < "$paths"
  for project in "${!projects[@]}"; do
    brief="$project/$project.brief.md"
    audit="$project/$project.audit.md"
    case_contract="$project/$project.case.md"
    [[ -e "$root/$project/case-contract.md" ]] && case_contract="$project/case-contract.md"
    # A new project may contain only its planning documents before
    # drafting starts. Inspect the filesystem and index, including ignored files.
    planning_only=1
    while IFS= read -r -d '' item; do
      [[ "$item" == "$brief" || "$item" == "$case_contract" ]] || planning_only=0
    done < <(git -C "$root" ls-files -z -- "$project/"; find "$root/$project" -mindepth 1 -print0 2>/dev/null | while IFS= read -r -d '' item; do printf '%s\0' "${item#"$root/"}"; done)
    while IFS= read -r -d '' item; do
      [[ "$item" != "$project/"* || "$item" == "$brief" || "$item" == "$case_contract" ]] || planning_only=0
    done < "$paths"
    while IFS= read -r -d '' item; do
      [[ "$item" == "$brief" || "$item" == "$case_contract" ]] || planning_only=0
    done < <(git -C "$root" ls-tree -r --name-only -z "$merge_base" -- "$project/")
    if [[ "$planning_only" == 1 && -f "$root/$brief" && ! -L "$root/$brief" && -f "$root/$case_contract" && ! -L "$root/$case_contract" ]]; then
      if ! git -C "$root" ls-files --error-unmatch -- "$brief" >/dev/null 2>&1 && \
         ! git -C "$root" ls-files --error-unmatch -- "$case_contract" >/dev/null 2>&1 && \
         ! git -C "$root" cat-file -e "HEAD:$brief" 2>/dev/null && \
         ! git -C "$root" cat-file -e "HEAD:$case_contract" 2>/dev/null; then
        continue
      fi
      if evidence_in_index "$brief" && evidence_in_index "$case_contract"; then
        continue
      fi
    fi
    if ! git -C "$root" cat-file -e "$merge_base:$project" 2>/dev/null && \
       { ! evidence_in_index "$brief" || ! evidence_in_index "$audit"; }; then
      printf 'New primer %s requires both tracked brief and audit\n' "$project" >&2
      exit 1
    fi
    if git -C "$root" cat-file -e "$merge_base:$project" 2>/dev/null && \
       [[ ! -e "$root/$brief" && ! -e "$root/$audit" ]] && \
       ! git -C "$root" cat-file -e "$merge_base:$brief" 2>/dev/null && \
       ! git -C "$root" cat-file -e "$merge_base:$audit" 2>/dev/null; then
      old_source="$(git -C "$root" show "$merge_base:$project/Justfile" | sed -n 's/^SOURCE_MD[[:space:]]*:=[[:space:]]*"\([^"]*\)"/\1/p')"
      new_source="$(sed -n 's/^SOURCE_MD[[:space:]]*:=[[:space:]]*"\([^"]*\)"/\1/p' "$root/$project/Justfile")"
      changed_asset=0
      while IFS= read -r -d '' changed_path; do
        [[ "$changed_path" == "$project/"* ]] || continue
        if python3 -I "$root/maintenance/scripts/check/primer_minor_waiver.py" --classify "$changed_path" "$project/$new_source"; then
          changed_asset=1
        fi
      done < "$paths"
      if [[ "$changed_asset" == 1 || -z "$old_source" || "$old_source" != "$new_source" || ! -f "$root/$project/$new_source" ]] || \
         ! git -C "$root" show "$merge_base:$project/$old_source" | cmp -s - "$root/$project/$new_source"; then
        if [[ "$old_source" != "$new_source" ]] || ! python3 -I "$root/maintenance/scripts/check/primer_minor_waiver.py" "$root" "$merge_base" "$project/$new_source" "$paths"; then
          printf 'Changed legacy primer source %s requires brief and audit or an exact minor-change waiver\n' "$project" >&2
          exit 1
        fi
      fi
    fi
    if [[ -e "$root/$brief" || -e "$root/$audit" ]] || \
       git -C "$root" cat-file -e "$merge_base:$brief" 2>/dev/null || \
       git -C "$root" cat-file -e "$merge_base:$audit" 2>/dev/null; then
      if ! evidence_in_index "$brief" || ! evidence_in_index "$audit"; then
        printf 'Primer %s requires brief and audit matching the index\n' "$project" >&2
        exit 1
      fi
      source_name="$(sed -n 's/^SOURCE_MD[[:space:]]*:=[[:space:]]*"\([^"]*\)"/\1/p' "$root/$project/Justfile")"
      audit_revision="$(python3 -I "$root/maintenance/scripts/check/primer_audit.py" --print-source-revision "$root/$audit")"
      python3 -I "$root/maintenance/scripts/check/primer_draft_check.py" "$root/$brief" --source "$root/$project/$source_name" --source-revision "$audit_revision" --audit-legacy-registry "$root/maintenance/docs/primer-draft-check-legacy.json"
      python3 -I "$root/maintenance/scripts/check/primer_evidence.py" "$root/$brief" "$root/$audit"
      python3 -I "$root/maintenance/scripts/check/primer_audit.py" --repo-root "$root" --project "$project"
    fi
  done

check-agent-loop-example:
  {{OCI}} run --rm {{PYTHON_OCI_FLAGS}} -v "{{justfile_directory()}}:/repo{{MOUNT_SUFFIX}}" -w /repo {{PYTHON_IMAGE}} python3 -I -m unittest discover -s maintenance/tests -p 'test_agent_loop_example.py'

check-mathml-fallback:
  python3 -I -m unittest discover -s maintenance/tests -p 'test_mathml_fallback.py'

check-render-qa:
  {{OCI}} run --rm {{PYTHON_OCI_FLAGS}} -v "{{justfile_directory()}}:/repo{{MOUNT_SUFFIX}}" -w /repo {{PYTHON_IMAGE}} python3 -I -m unittest discover -s maintenance/tests -p 'test_render_qa.py'

check-agent-contract:
  {{OCI}} run --rm {{PYTHON_OCI_FLAGS}} -v "{{justfile_directory()}}:/repo{{MOUNT_SUFFIX}}" -w /repo {{PYTHON_IMAGE}} python3 -I maintenance/scripts/check_agent_contract.py
  {{OCI}} run --rm {{PYTHON_OCI_FLAGS}} -v "{{justfile_directory()}}:/repo{{MOUNT_SUFFIX}}" -w /repo {{PYTHON_IMAGE}} python3 -I -m unittest discover -s maintenance/tests -p 'test_agent_contract.py'

check-meta:
  {{OCI}} run --rm {{PYTHON_OCI_FLAGS}} -v "{{justfile_directory()}}:/repo{{MOUNT_SUFFIX}}" -w /repo {{PYTHON_IMAGE}} python3 -I maintenance/scripts/check/check.py meta

check-variants:
  {{OCI}} run --rm {{PYTHON_OCI_FLAGS}} -v "{{justfile_directory()}}:/repo{{MOUNT_SUFFIX}}" -w /repo {{PYTHON_IMAGE}} python3 -I maintenance/scripts/check/check.py variants

# Report H2 sections whose first H3 appears before any prose; editorial, advisory check.
check-structure:
  {{OCI}} run --rm {{PYTHON_OCI_FLAGS}} -v "{{justfile_directory()}}:/repo{{MOUNT_SUFFIX}}" -w /repo {{PYTHON_IMAGE}} python3 -I maintenance/scripts/check/check.py structure

check-mermaid:
  {{OCI}} run --rm {{PYTHON_OCI_FLAGS}} -v "{{justfile_directory()}}:/repo{{MOUNT_SUFFIX}}" -w /repo {{PYTHON_IMAGE}} python3 -I maintenance/scripts/check/check.py mermaid

check-git-history-tests:
  #!/usr/bin/env bash
  set -euo pipefail
  fixtures="$(mktemp -d)"
  trap 'rm -rf "$fixtures"' EXIT
  bash maintenance/tests/git-history-fixtures.sh "$fixtures"
  {{OCI}} run --rm {{PYTHON_OCI_FLAGS}} -v "{{justfile_directory()}}:/repo:ro" \
    --mount "type=bind,src=$fixtures,dst=$fixtures,readonly" -e FRESH_FIXTURE_ROOT="$fixtures" \
    -w /repo {{PYTHON_IMAGE}} python3 -I -m unittest discover -s maintenance/tests -p 'test_git_history.py'

check-fresh:
  #!/usr/bin/env bash
  set -euo pipefail
  root="{{justfile_directory()}}"
  git_dir="$(git -C "$root" rev-parse --path-format=absolute --git-dir)"
  common_dir="$(git -C "$root" rev-parse --path-format=absolute --git-common-dir)"
  {{OCI}} run --rm {{PYTHON_OCI_FLAGS}} -v "$root:/repo:ro" \
    --mount "type=bind,src=$git_dir,dst=/git-worktree,readonly" \
    --mount "type=bind,src=$common_dir,dst=/git-common,readonly" \
    -e FRESH_GIT_DIR=/git-worktree -e FRESH_GIT_COMMON_DIR=/git-common \
    -w /repo {{PYTHON_IMAGE}} python3 -I maintenance/scripts/check/check.py fresh

check-readme: readme-check
  python3 -I -m unittest discover -s maintenance/tests -p 'test_readme_registry.py'

# Build the pinned spelling checker image
build-lint-image:
  {{OCI}} build --build-arg PYTHON_IMAGE={{PYTHON_IMAGE}} -t {{LINT_IMAGE}} -f maintenance/build/Dockerfile.lint maintenance/build/

# Check Markdown sources and offline links in the README and committed HTML
lint:
  bash maintenance/scripts/lint.sh

# Check relative links and fragments in the README and committed HTML
lint-links *FILES:
  bash maintenance/scripts/lint.sh --links {{FILES}}

# Report external links in Markdown sources without gating
lint-links-online *FILES:
  bash maintenance/scripts/lint.sh --links-online {{FILES}}

# Check Markdown structure and accessibility without the spelling checker
lint-md *FILES:
  bash maintenance/scripts/lint.sh --md {{FILES}}

# Check House prose rules, or only the named Markdown files
lint-prose *FILES:
  bash maintenance/scripts/lint.sh --prose {{FILES}}

# Assert each House rule's passing and failing fixture
lint-prose-test:
  bash maintenance/scripts/lint.sh --prose-test
  python3 -I -m unittest discover -s maintenance/tests -p test_lint_prose_report.py

# Check changed Markdown and the full offline link baseline
lint-changed:
  bash maintenance/scripts/lint.sh --changed

# Test real typos configuration in the pinned spelling image
lint-spell-test:
  {{OCI}} run --rm -v "{{justfile_directory()}}:/repo:ro,z" -w /repo "${LINT_IMAGE:-localhost/primers-lint:1.51.1}" python3 -I -m unittest discover -s maintenance/tests -p 'test_typos_config.py'

# Check all in-scope files, or only the named Markdown files
lint-spell *FILES:
  bash maintenance/scripts/lint.sh --spell {{FILES}}

# Collect HTML/PDF checks and raster candidates for human visual inspection
render-qa project:
  python3 -I maintenance/scripts/render_qa.py "{{project}}"

# Build and run the pinned interactive browser QA container
build-browser-qa-image:
  {{OCI}} build -t localhost/primers-browser-qa:1.61.1 -f maintenance/build/browser-qa/Containerfile maintenance/build/browser-qa

browser-qa +FILES:
  OCI={{OCI}} python3 -I maintenance/scripts/browser-qa/run.py {{FILES}}

# Capture the pinned speech dependencies, then test startup and recovery offline
check-mathjax-speech:
  OCI={{OCI}} IMAGE={{IMAGE}} maintenance/scripts/browser-qa/mathjax-speech.sh

# Exercise browser QA fixtures, the published RAG recovery path and the primer catalogue
check-browser-qa:
  OCI={{OCI}} python3 -I -m unittest discover -s maintenance/tests -p 'test_browser_qa.py'
  {{OCI}} run --rm --network none -v "{{justfile_directory()}}:/repo:ro{{if OCI == "podman" { ",z" } else { "" } }}" --entrypoint node "${BROWSER_QA_IMAGE:-localhost/primers-browser-qa:1.61.1}" /repo/maintenance/scripts/browser-qa/mathjax-recovery.cjs
  {{OCI}} run --rm --network none -v "{{justfile_directory()}}:/repo:ro{{if OCI == "podman" { ",z" } else { "" } }}" --entrypoint node "${BROWSER_QA_IMAGE:-localhost/primers-browser-qa:1.61.1}" /repo/maintenance/scripts/browser-qa/catalogue.cjs

# Build the shared pandoc image used by all primer projects
build-image:
  {{OCI}} build -t {{IMAGE}} -f maintenance/build/Dockerfile maintenance/build/

# Build the shared scientific Python runtime used by executable examples
build-python-runtime:
  {{OCI}} build -t {{PYTHON_RUNTIME_IMAGE}} -f maintenance/build/runtime/python/Containerfile maintenance/build/runtime/python/

# Build and probe the opt-in pandas runtime for tabular examples.
build-python-data-runtime: build-python-runtime
  {{OCI}} build --build-arg BASE_IMAGE={{PYTHON_RUNTIME_IMAGE}} -t {{PYTHON_DATA_RUNTIME_IMAGE}} -f maintenance/build/runtime/python/Containerfile.data maintenance/build/runtime/python/

probe-python-data-runtime: build-python-data-runtime
  {{OCI}} run --rm --network=none --entrypoint python {{PYTHON_DATA_RUNTIME_IMAGE}} /usr/local/bin/primer-python-data-probe

# Build the opt-in CPU PyTorch profile on top of the shared Python runtime
build-python-torch: build-python-runtime
  {{OCI}} build --build-arg BASE_IMAGE={{PYTHON_RUNTIME_IMAGE}} -t {{PYTHON_TORCH_IMAGE}} -f maintenance/build/runtime/python/Containerfile.torch maintenance/build/runtime/python/

# Optional CPU frameworks for the published deep learning examples.
build-python-tensorflow-runtime: build-python-runtime
  {{OCI}} build --build-arg BASE_IMAGE={{PYTHON_RUNTIME_IMAGE}} -t {{PYTHON_TENSORFLOW_RUNTIME_IMAGE}} -f maintenance/build/runtime/python/Containerfile.tensorflow maintenance/build/runtime/python/

probe-python-tensorflow-runtime:
  python3 -I maintenance/build/examples/probe.py python-tensorflow

build-python-flax-runtime: build-python-runtime
  {{OCI}} build --build-arg BASE_IMAGE={{PYTHON_RUNTIME_IMAGE}} -t {{PYTHON_FLAX_RUNTIME_IMAGE}} -f maintenance/build/runtime/python/Containerfile.flax maintenance/build/runtime/python/

probe-python-flax-runtime:
  python3 -I maintenance/build/examples/probe.py python-flax

build-python-transformers-runtime: build-python-torch
  {{OCI}} build --build-arg BASE_IMAGE={{PYTHON_TORCH_IMAGE}} -t {{PYTHON_TRANSFORMERS_RUNTIME_IMAGE}} -f maintenance/build/runtime/python/Containerfile.transformers maintenance/build/runtime/python/

probe-python-transformers-runtime:
  python3 -I maintenance/build/examples/probe.py python-transformers

probe-python-torch-listings:
  python3 -I maintenance/build/examples/probe.py python-torch

# Build the DuckDB runtime used by knowledge-graph examples
build-python-duckdb-runtime:
  {{OCI}} build -t {{PYTHON_DUCKDB_RUNTIME_IMAGE}} -f primer_knowledge_graph/runtime/Containerfile primer_knowledge_graph/runtime/

# Run the offline probe for the DuckDB runtime
probe-python-duckdb-runtime: build-python-duckdb-runtime
  {{OCI}} run --rm --network=none {{PYTHON_DUCKDB_RUNTIME_IMAGE}}

# Build both Python example runtimes
build-python-runtimes: build-python-runtime build-python-torch

# Run the offline probe for the scientific Python runtime
probe-python-runtime: build-python-runtime
  {{OCI}} run --rm --network=none {{PYTHON_RUNTIME_IMAGE}} --profile base

# Run the offline probe for the CPU PyTorch profile
probe-python-torch: build-python-torch
  {{OCI}} run --rm --network=none {{PYTHON_TORCH_IMAGE}} --profile torch

# Build the R runtime used by executable examples
build-r-runtime:
  {{OCI}} build -t {{R_RUNTIME_IMAGE}} -f maintenance/build/runtime/r/Containerfile maintenance/build/runtime/r/

# Run the offline probe for the R example runtime
probe-r-runtime: build-r-runtime
  {{OCI}} run --rm --network=none {{R_RUNTIME_IMAGE}}

# Build the opt-in graph-analysis R profile used by spectral graph examples
build-r-graph-runtime: build-r-runtime
  {{OCI}} build --build-arg BASE_IMAGE={{R_RUNTIME_IMAGE}} -t {{R_GRAPH_RUNTIME_IMAGE}} -f maintenance/build/runtime/r-graph/Containerfile maintenance/build/runtime/r-graph/

# Run the offline probe for the graph-analysis R profile
probe-r-graph-runtime: build-r-graph-runtime
  {{OCI}} run --rm --network=none {{R_GRAPH_RUNTIME_IMAGE}}

# Build the opt-in numerical solver profile on the shared R runtime.
build-r-solvers-runtime:
  {{OCI}} build --build-arg BASE_IMAGE={{R_RUNTIME_IMAGE}} -t {{R_SOLVERS_RUNTIME_IMAGE}} -f maintenance/build/runtime/r-solvers/Containerfile maintenance/build/runtime/

probe-r-solvers-runtime:
  {{OCI}} run --rm --network=none {{R_SOLVERS_RUNTIME_IMAGE}}

# Build the Julia runtime used by executable examples
build-julia-runtime:
  {{OCI}} build -t {{JULIA_RUNTIME_IMAGE}} -f maintenance/build/runtime/julia/Containerfile maintenance/build/runtime/julia/

# Run the offline probe for the Julia example runtime
probe-julia-runtime: build-julia-runtime
  {{OCI}} run --rm --network=none {{JULIA_RUNTIME_IMAGE}}

# Build the separate numerical solver environment and check the published Julia examples.
build-julia-solvers-runtime:
  {{OCI}} build -t {{JULIA_SOLVERS_RUNTIME_IMAGE}} -f maintenance/build/runtime/julia-solvers/Containerfile maintenance/build/runtime/julia-solvers/

probe-julia-solvers-runtime:
  python3 -I maintenance/build/examples/probe.py julia-solvers

# Configure hooks and fetch the two images used by primer builds
setup:
  git config core.hooksPath .githooks
  just build-image
  {{OCI}} pull {{ROCKER}}

# Per-project render targets
building-ai-html:
  cd primer_building_ai_agents && just html

building-ai-docs:
  cd primer_building_ai_agents && just docs

building-ai-all:
  cd primer_building_ai_agents && just all-retained

political-html:
  cd primer_political_systems && just html

political-all:
  cd primer_political_systems && just all

numerical-html:
  cd primer_numerical_analysis && just html

numerical-all:
  cd primer_numerical_analysis && just full

fluid-mechanics-html:
  cd primer_fluid_mechanics && just html

fluid-mechanics-pdf:
  cd primer_fluid_mechanics && just pdf

fluid-mechanics-all:
  cd primer_fluid_mechanics && just full

spectral-graph-theory-html:
  cd primer_spectral_graph_theory && just html

spectral-graph-theory-pdf:
  cd primer_spectral_graph_theory && just pdf

spectral-graph-theory-all:
  cd primer_spectral_graph_theory && just full

ml-optimisation-html:
  cd primer_ml_optimisation && just html

ml-optimisation-pdf:
  cd primer_ml_optimisation && just pdf

ml-optimisation-all:
  cd primer_ml_optimisation && just all

openclaw-html:
  cd primer_openclaw && just html

hermes-server-html:
  cd primer_hermes_server && just html

hermes-server-pdf:
  cd primer_hermes_server && just pdf

hermes-server-all:
  cd primer_hermes_server && just all

claude-alt-html:
  cd primer_claude_code_alternative && just html

claude-alt-pdf:
  cd primer_claude_code_alternative && just pdf

claude-alt-docs:
  cd primer_claude_code_alternative && just all

codex-claude-html:
  cd primer_codex_for_claude_code_users && just html

codex-claude-pdf:
  cd primer_codex_for_claude_code_users && just pdf

codex-claude-docs:
  cd primer_codex_for_claude_code_users && just all

research-html:
  cd primer_research_local_llms && just html

linux-git-html:
  cd primer_linux_git_workflows && just html

linux-git-pdf:
  cd primer_linux_git_workflows && just pdf

linux-git-all:
  cd primer_linux_git_workflows && just all

catmodel-html-dev:
  cd workbook_catmodel_elt_documents && just render-dev-container

catmodel-html-full:
  cd workbook_catmodel_elt_documents && just render-full-container

silo-html:
  cd gaming_silo_rpg && just silo-html

silo-all:
  cd gaming_silo_rpg && just silo-all

deep-learning-html:
  cd primer_deep_learning && just html

deep-learning-pdf:
  cd primer_deep_learning && just pdf

deep-learning-all:
  cd primer_deep_learning && just all

digital-signal-processing-html:
  cd primer_digital_signal_processing && just html

digital-signal-processing-pdf:
  cd primer_digital_signal_processing && just pdf

digital-signal-processing-all:
  cd primer_digital_signal_processing && just full

eval-loop-html:
  cd primer_evaluation_loop && just html

eval-loop-pdf:
  cd primer_evaluation_loop && just pdf

eval-loop-all:
  cd primer_evaluation_loop && just all

python-r-html:
  cd primer_python_for_r_users && just html

python-r-pdf:
  cd primer_python_for_r_users && just pdf

python-r-all:
  cd primer_python_for_r_users && just all

military-html:
  cd primer_military_structure && just html

military-pdf:
  cd primer_military_structure && just pdf

military-all:
  cd primer_military_structure && just all

ohmyzsh-html:
  cd primer_ohmyzsh && just html

ohmyzsh-pdf:
  cd primer_ohmyzsh && just pdf

ohmyzsh-all:
  cd primer_ohmyzsh && just all

comparative-religion-html:
  cd primer_comparative_religion && just html

comparative-religion-pdf:
  cd primer_comparative_religion && just pdf

comparative-religion-all:
  cd primer_comparative_religion && just all

containerization-html:
  cd primer_containerization && just html

containerization-pdf:
  cd primer_containerization && just pdf

containerization-all:
  cd primer_containerization && just all

pi-agent-html:
  cd primer_pi_coding_agent && just html

pi-agent-pdf:
  cd primer_pi_coding_agent && just pdf

pi-agent-all:
  cd primer_pi_coding_agent && just all

complex-analysis-html:
  cd primer_complex_analysis && just html

complex-analysis-pdf:
  cd primer_complex_analysis && just pdf

complex-analysis-all:
  cd primer_complex_analysis && just full

information-theory-html:
  cd primer_information_theory && just html

information-theory-pdf:
  cd primer_information_theory && just pdf

information-theory-all:
  cd primer_information_theory && just all

accounting-html:
  cd primer_accounting && just html

accounting-pdf:
  cd primer_accounting && just pdf

accounting-all:
  cd primer_accounting && just all

general-insurance-html:
  cd primer_actuarial_general_insurance && just html

general-insurance-pdf:
  cd primer_actuarial_general_insurance && just pdf

general-insurance-all:
  cd primer_actuarial_general_insurance && just all

health-insurance-html:
  cd primer_actuarial_health_insurance && just html

health-insurance-pdf:
  cd primer_actuarial_health_insurance && just pdf

health-insurance-all:
  cd primer_actuarial_health_insurance && just all

life-insurance-html:
  cd primer_actuarial_life_insurance && just html

life-insurance-pdf:
  cd primer_actuarial_life_insurance && just pdf

life-insurance-all:
  cd primer_actuarial_life_insurance && just all

glm-html:
  cd primer_glm && just html

glm-pdf:
  cd primer_glm && just pdf

glm-all:
  cd primer_glm && just full

retrieval-rag-html:
  cd primer_retrieval_rag && just html

retrieval-rag-pdf:
  cd primer_retrieval_rag && just pdf

retrieval-rag-all:
  cd primer_retrieval_rag && just all

knowledge-graph-html:
  cd primer_knowledge_graph && just html

knowledge-graph-pdf:
  cd primer_knowledge_graph && just pdf

knowledge-graph-all:
  cd primer_knowledge_graph && just all

# Common daily build across active document projects
html-dev: accounting-html life-insurance-html general-insurance-html health-insurance-html pi-agent-html building-ai-html building-ai-docs political-html numerical-html fluid-mechanics-html spectral-graph-theory-html ml-optimisation-html openclaw-html hermes-server-html research-html linux-git-html catmodel-html-dev claude-alt-html codex-claude-html silo-html deep-learning-html digital-signal-processing-html eval-loop-html python-r-html military-html ohmyzsh-html comparative-religion-html containerization-html complex-analysis-html information-theory-html retrieval-rag-html knowledge-graph-html glm-html
  @echo "✓ Dev HTML render complete across projects"

# Full render where supported
html-full: accounting-all life-insurance-all general-insurance-all health-insurance-all pi-agent-all building-ai-all political-all numerical-all fluid-mechanics-all spectral-graph-theory-all ml-optimisation-all openclaw-html hermes-server-all research-html linux-git-all catmodel-html-full claude-alt-docs codex-claude-docs silo-all deep-learning-all digital-signal-processing-all eval-loop-all python-r-all military-all ohmyzsh-all comparative-religion-all containerization-all complex-analysis-all information-theory-all retrieval-rag-all knowledge-graph-all glm-all
  @echo "✓ Full HTML render complete across projects"

clean-generated:
  cd primer_accounting && just clobber
  cd primer_building_ai_agents && just clobber
  cd primer_political_systems && just clobber
  cd primer_numerical_analysis && just clobber
  cd primer_fluid_mechanics && just clobber
  cd primer_spectral_graph_theory && just clobber
  cd primer_ml_optimisation && just clobber
  cd primer_openclaw && just clobber
  cd primer_hermes_server && just clobber
  cd primer_research_local_llms && just clobber
  cd primer_linux_git_workflows && just clobber
  cd primer_claude_code_alternative && just clobber
  cd primer_codex_for_claude_code_users && just clobber
  cd gaming_silo_rpg && just silo-clobber
  cd primer_deep_learning && just clobber
  cd primer_digital_signal_processing && just clobber
  cd primer_evaluation_loop && just clobber
  cd primer_military_structure && just clobber
  cd primer_ohmyzsh && just clobber
  cd primer_containerization && just clobber
  cd primer_pi_coding_agent && just clobber
  cd primer_complex_analysis && just clobber
  cd primer_information_theory && just clobber
  cd primer_glm && just clobber
  cd primer_retrieval_rag && just clobber
  @echo "✓ Generated artifacts cleaned"

# Build specialist reserving examples from the pinned data runtimes.
build-python-chain-runtime:
  {{OCI}} build --build-arg BASE_IMAGE={{PYTHON_DATA_RUNTIME_IMAGE}} -t {{PYTHON_CHAIN_RUNTIME_IMAGE}} -f maintenance/build/runtime/python/Containerfile.chain maintenance/build/runtime/python/

probe-python-chain-runtime:
  {{OCI}} run --rm --network=none --entrypoint python {{PYTHON_CHAIN_RUNTIME_IMAGE}} /usr/local/bin/primer-python-chain-probe

build-r-chain-runtime:
  {{OCI}} build --build-arg BASE_IMAGE={{R_GRAPH_RUNTIME_IMAGE}} -t {{R_CHAIN_RUNTIME_IMAGE}} -f maintenance/build/runtime/r-chain/Containerfile maintenance/build/runtime/r-chain/

probe-r-chain-runtime:
  {{OCI}} run --rm --network=none --entrypoint Rscript {{R_CHAIN_RUNTIME_IMAGE}} /usr/local/bin/primer-r-chain-probe.R
