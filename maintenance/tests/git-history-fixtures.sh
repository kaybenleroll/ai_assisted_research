#!/usr/bin/env bash
# Build real Git histories on the host; the test container only reads them.
set -euo pipefail
root="$1"
for mode in loose packed; do
  repo="$root/$mode/repo"
  mkdir -p "$repo"
  git -C "$repo" init -q
  git -C "$repo" config user.name Test
  git -C "$repo" config user.email test@example.invalid
  printf 'source\n' > "$repo/source.md"
  printf 'output\n' > "$repo/source.html"
  printf 'output\n' > "$repo/source.pdf"
  git -C "$repo" add -f source.md source.html source.pdf
  git -C "$repo" commit -qm initial
  git -C "$repo" worktree add -qb linked "$root/$mode/linked"
  git -C "$repo" worktree add -qb stale "$root/$mode/stale"
  printf 'changed\n' > "$root/$mode/stale/source.md"
  git -C "$root/$mode/stale" add source.md
  git -C "$root/$mode/stale" commit -qm 'stale source'
  if [[ "$mode" == packed ]]; then
    git -C "$repo" pack-refs --all --prune
    git -C "$repo" gc --prune=now
  fi
done
