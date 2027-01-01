#!/bin/sh
# Build a tiny real document, capture only version-pinned dependencies, then
# replay them without network. Outputs remain in ignored scratch space.
# Run: maintenance/scripts/browser-qa/mathjax-speech.sh
set -eu
SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(git -C "$SCRIPT_DIR" rev-parse --show-toplevel)
OCI=${OCI:-podman}
BROWSER_QA_IMAGE=${BROWSER_QA_IMAGE:-localhost/primers-browser-qa:1.61.1}
IMAGE=${IMAGE:-localhost/primers-pandoc:latest}
mkdir -p "$ROOT/.scratch"
OUT=$(mktemp -d "$ROOT/.scratch/mathjax-speech.XXXXXXXX")
mkdir "$OUT/assets"
printf '%s\n' '# Test' '' 'Equation $x^2+1$ and $\boldsymbol{\alpha}$.' > "$OUT/sample.md"
REL=${OUT#"$ROOT"/}
MOUNT="$ROOT:/repo"
if [ "$OCI" = podman ]; then MOUNT="$MOUNT:z"; fi
for mode in mathjax mathml; do
  case "$mode" in
    mathjax) output=sample.html; set -- --metadata mathmlfallback=true ;;
    mathml) output=sample.mathml.html; set -- ;;
  esac
  "$OCI" run --rm -v "$MOUNT" -w /repo "$IMAGE" "$REL/sample.md" -o "$REL/$output" --standalone --embed-resources "--$mode" --metadata "mathrenderer=$mode" --metadata mathvariants=true "$@" --metadata mathmlhref=sample.mathml.html --template=/repo/maintenance/build/doc_template.html --metadata title=Test
done
printf 'Fixture and captured assets: %s\n' "$OUT"
"$OCI" run --rm -v "$MOUNT" -e "MATHJAX_ASSET_DIR=/repo/$REL/assets" -e MATHJAX_CAPTURE=1 --entrypoint node "$BROWSER_QA_IMAGE" /repo/maintenance/scripts/browser-qa/mathjax-speech.cjs "/repo/$REL/sample"
"$OCI" run --rm --network none -v "$MOUNT" -e "MATHJAX_ASSET_DIR=/repo/$REL/assets" --entrypoint node "$BROWSER_QA_IMAGE" /repo/maintenance/scripts/browser-qa/mathjax-speech.cjs "/repo/$REL/sample"
