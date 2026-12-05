# PDF pagination candidate probes

These standalone probes support investigation of #824. They do not change the
shared PDF build, run automatically in CI, or establish that a candidate is
safe to release. The current shared layout is not expected to pass every probe.
Use a separate temporary directory; generated Markdown and PDFs are not
published artefacts.

The generator produces two boundary sweeps and one content fixture. The
`forced` sweep puts non-breakable vertical space before each introduction;
this deliberately stresses cases with no earlier legal breakpoint. The `prose`
sweep uses ordinary paragraphs instead. Each checks highlighted and untagged
listings at 39 positions, alternating short and wrapped introductions; the
start and final word of each introduction are checked for page and vertical
reading order. An introduction may span pages; its final word must share a page
with the first code line. The content
fixture includes long and oversized
introductions, a 100-line breakable listing, adjacent highlighted and untagged
listings, heading and paragraph spacing, a footnote and a link.

A candidate must be supplied by the investigator. For example, copy a proposed
header to `candidate-header.tex` and a proposed PDF-only Lua filter to
`candidate-filter.lua` in the temporary directory, then run from the repository
root (omit the filter argument only when the candidate needs no filter):

```sh
python3 maintenance/tests/fixtures/pdf-pagination/harness.py generate /tmp/pdf-pagination-probe
# Copy the candidate header and filter into /tmp/pdf-pagination-probe first.
podman run --rm --userns=keep-id --network=none --entrypoint sh \
  -v /tmp/pdf-pagination-probe:/work:Z -w /work localhost/primers-pandoc:latest \
  -c 'for f in forced prose content; do
    pandoc "$f.md" -o "$f.pdf" --pdf-engine=xelatex \
      -V geometry:margin=1.2in -V fontsize=11pt -V linestretch=1.25 \
      --include-in-header=candidate-header.tex \
      --lua-filter=candidate-filter.lua || exit 1
  done'
python3 maintenance/tests/fixtures/pdf-pagination/harness.py check /tmp/pdf-pagination-probe
```

The command requires the repository's existing Pandoc image and host Poppler
`pdftotext` and `pdfinfo`. The exit status is 0 for a fixture pass, 1 for a
failed expectation, and 2 for missing or invalid inputs and tool errors. A pass
checks one occurrence, reading order and non-overlap of numbered code lines;
ordering of adjacent listings; sample spacing; introduction/code page
association; and a link annotation. It bounds code and introduction markers
against the body on US Letter paper with 1.2-inch margins, allowing 2 pt for
glyph descenders. It checks that the footnote remains on its reference page
and above the page-number footer, allowing it to extend beyond the body area.
These extracted-marker checks are not a full-page overflow, overlap or
text-equivalence audit. The forced sweep is a stress
test: a candidate may satisfy it only by leaving excessive whitespace, so a
pass does not establish acceptable pagination.

Inspect both sides of changed page breaks and compare real documents, page
counts, content, annotations and local overrides before proposing a shared
change. In particular, check continuations other than code and the Pi, GLM,
deep-learning and Hermes offsets. Preserve the candidate and render commands
with any reported results. Do not treat these fixtures as a replacement for the
repository's render QA or visual review.
