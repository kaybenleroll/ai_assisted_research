#!/usr/bin/env python3
"""Check a declared primer review assignment before dispatch.

Formal handoffs require both checkpoints. Preliminary work and self-review
can start earlier. The receipt describes declarations, not observed authorship.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

# The repository runs this script with Python's isolated mode.
CHECKS = Path(__file__).resolve().parent
sys.path.insert(0, str(CHECKS))
import primer_evidence as evidence
import primer_numerical as numerical
from primer_markdown import clean_field, outside_fences


POST_DRAFT = "Post-draft teaching-depth checkpoint"
LIFE_COLUMNS = ("Route", "Case and source evidence", "Decision")
TEMPLATE_COLUMNS = ("route_id", "brief trace or teaching device", "draft locators and transition findings",
                    "decision and rationale", "scope reduction and effect on reader promise")
INCOMPLETE = re.compile(r"^(?:gap|pending|unresolved|not[- ]checked|not[- ]reviewed|missing|"
                        r"unknown|none|n/?a|[-–—])(?:\b|$)", re.I)
BLOCKED = re.compile(r"\b(?:(?<!not )blocked|blocks?\s+(?:the\s+)?(?:audit|handoff|review|dispatch)|"
                     r"unverified|not[- ](?:verified|ready)|review outstanding|unsupported transition remains)\b", re.I)
LOCATOR = re.compile(r"\b(?:(?P<trace>trace(?:\s+(?:at|on|in|from|see))?\s*[:,]?\s+)?lines?\s+|"
                     r"(?P<file>[\w.-]+\.md):)"
                     r"(?P<start>\d+)(?:\s*[-–—]\s*(?P<end>\d+))?", re.I)
LIFE_RANGE = re.compile(r"^(?P<start>\d+)\s*[-–—]\s*(?P<end>\d+)")


def _recorded(value: str) -> bool:
    return not evidence._is_placeholder(value) and not INCOMPLETE.match(value)


def _has_locator(value: str, source: Path, line_count: int, life_format: bool) -> bool:
    # The compact life table begins with bare source ranges. A range in
    # prose could instead be a trace reference, date or numerical result.
    matches = [match for match in LOCATOR.finditer(value) if not match["trace"]]
    if life_format and (leading := LIFE_RANGE.match(value)):
        # A bare pair of plausible years is ambiguous. Require an explicit
        # source label for such ranges, even in the compact table.
        if not (1900 <= int(leading["start"]) <= int(leading["end"]) <= 2099):
            matches.append(leading)
    for match in matches:
        filename = match.groupdict().get("file")
        if filename and filename != source.name:
            continue
        start = int(match["start"])
        end = int(match["end"] or start)
        if 1 <= start <= end <= line_count:
            return True
    return False


def _checkpoint(text: str, revision: str, routes: dict[str, str], source: Path, errors: list[str]) -> None:
    text = outside_fences(text)
    sections = list(re.finditer(
        rf"^## {POST_DRAFT}[ \t]*$\n(.*?)(?=^#{{1,2}}\s|\Z)", text, re.M | re.S))
    if len(sections) != 1:
        errors.append(f"expected exactly one '{POST_DRAFT}' section")
        return
    section = sections[0].group(1)
    offset = text[:sections[0].start(1)].count("\n")
    for label in ("Draft source revision", "Brief revision reviewed"):
        values = re.findall(rf"^- {label}:[ \t]*(.*)$", section, re.M)
        if len(values) != 1 or not _recorded(values[0].strip().strip("`")):
            errors.append(f"post-draft: record one {label}")
        elif label == "Draft source revision" and values[0].strip().strip("`") != revision:
            errors.append("post-draft: Draft source revision does not match the proposed source")
        # A reviewed planning revision may legitimately precede the current brief.

    tables = evidence._tables(section)
    if len(tables) != 1:
        errors.append("post-draft: expected one route table")
        return
    start, headers, rows = tables[0]
    columns = tuple(evidence._normal(header) for header in headers)
    life_format = columns == tuple(map(evidence._normal, LIFE_COLUMNS))
    if not life_format and columns != tuple(map(evidence._normal, TEMPLATE_COLUMNS)):
        errors.append(f"brief:{offset + start + 1}: expected the three- or five-column post-draft table")
        return
    lines = section.splitlines()
    separator = evidence._cells(lines[start + 1])
    if len(separator) != len(headers) or not all(re.fullmatch(r":?-{3,}:?", cell) for cell in separator):
        errors.append(f"brief:{offset + start + 2}: malformed post-draft table separator")
    for index, line in enumerate(lines):
        if line.strip().startswith("- Numerical coverage: "):
            continue  # Validated separately as a list item, not a detached table row.
        if "|" in line and not start <= index < start + 2 + len(rows):
            errors.append(f"brief:{offset + index + 1}: detached post-draft row")

    line_count = len(source.read_text(encoding="utf-8").splitlines())
    seen = set()
    for row in rows:
        location = f"brief:{offset + row.line}"
        if row.malformed:
            errors.append(f"{location}: malformed post-draft row")
            continue
        route = row.values[headers[0]]
        if route not in routes:
            errors.append(f"{location}: unknown route '{route}'")
        if route in seen:
            errors.append(f"{location}: duplicate post-draft route '{route}'")
        seen.add(route)
        for header in headers[1:]:
            value = row.values[header]
            no_reduction = (header == headers[-1] and len(headers) == 5
                            and re.match(r"^none(?:[. ]|$)", value, re.I))
            if BLOCKED.search(value) or (not no_reduction and not _recorded(value)):
                errors.append(f"{location}: {route} requires completed '{header}'")
        locator_column = headers[1] if life_format else headers[2]
        if not _has_locator(row.values[locator_column], source, line_count, life_format):
            errors.append(f"{location}: {route} needs a draft source locator")
    for route, tier in routes.items():
        if tier in {"primary", "alternative"} and route not in seen:
            errors.append(f"post-draft: missing {tier} route '{route}'")


def _unique_keys(pairs: list[tuple[str, object]]) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate declaration key '{key}'")
        result[key] = value
    return result


def _required(value: object, field: str) -> str:
    if not isinstance(value, str) or evidence._is_placeholder(clean_field(value)):
        raise ValueError(f"declare {field}")
    return clean_field(value)


def _scopes(value: object, field: str, known: set[str] | None) -> set[str]:
    if not isinstance(value, list) or not value:
        raise ValueError(f"{field} must list at least one scope")
    scopes = set()
    for item in value:
        scope = _required(item, field)
        parts = scope.split("/")
        if scope != "*" and (len(parts) > 2 or not all(evidence.ID_RE.fullmatch(part) for part in parts)):
            raise ValueError(f"{field}: invalid scope '{scope}'")
        if known is not None and scope not in known:
            raise ValueError(f"{field}: unknown route or concept '{scope}'")
        scopes.add(scope)
    return scopes


def _overlap(left: str, right: str) -> bool:
    return (left == "*" or right == "*" or left == right or
            left.startswith(right + "/") or right.startswith(left + "/"))


def _assignment(record: dict, known: set[str] | None) -> str:
    purpose = record.get("purpose")
    if purpose not in ("formal", "preliminary", "self-review"):
        raise ValueError("purpose must be formal, preliminary or self-review")
    reviewer = _required(record.get("reviewer"), "reviewer")
    review = _scopes(record.get("scope"), "review scope", known)
    authors = record.get("authors")
    if not isinstance(authors, dict) or not authors:
        raise ValueError("declare authors and their scopes")
    for setting in ("requested", "observed"):
        values = record.get(setting)
        if not isinstance(values, dict):
            raise ValueError(f"declare {setting} model and effort, using unknown where unavailable")
        for field in ("model", "effort"):
            _required(values.get(field), f"{setting} {field}")
    overlaps = []
    seen_authors = set()
    for name, authored in authors.items():
        author = _required(name, "author")
        if author.casefold() in seen_authors:
            raise ValueError(f"duplicate author '{author}'")
        seen_authors.add(author.casefold())
        if purpose == "formal" and any(not _recorded(name) or not any(c.isalnum() for c in name)
                                       for name in (reviewer, author)):
            raise ValueError("formal review requires named reviewer and authors")
        scopes = _scopes(authored, f"author {author}", known)
        if author.casefold() == reviewer.casefold():
            overlaps.extend(f"{own} / {target}" for own in sorted(scopes) for target in sorted(review)
                            if _overlap(own, target))
    if overlaps:
        detail = ", ".join(overlaps)
        if purpose == "formal":
            raise ValueError(f"{reviewer} has declared authorship overlap ({detail}). Reassign it or label self-review")
        return f"{purpose}, self-review overlap ({detail})"
    return "formal, no declared overlap" if purpose == "formal" else purpose


def check_assignment(brief: Path, revision: str, source: Path, record: dict, *,
                     brief_bytes: bytes | None = None) -> tuple[str, dict]:
    """Check the proposed assignment and bind it to the exact reviewed inputs."""
    if not isinstance(record, dict):
        raise ValueError("review declaration must be a JSON object")
    data = brief.read_bytes() if brief_bytes is None else brief_bytes
    text = data.decode("utf-8")
    known = None
    errors = []
    if record.get("purpose") == "formal":
        numerical.declaration(text, numerical.project_name(brief, source))
        brief_revision, expected = evidence._validate_brief(text, errors)
        if brief_revision != revision:
            errors.append("brief source revision does not match the proposed source")
        if not re.search(r"^## First-draft reader checkpoint[ \t]*$", outside_fences(text), re.M):
            errors.append("missing First-draft reader checkpoint")
        routes = {route: tier for (route, _), tier in expected.items()}
        _checkpoint(text, revision, routes, source, errors)
        known = {"*", *routes, *(f"{route}/{concept}" for route, concept in expected)}
    label = _assignment(record, known)
    if errors:
        raise ValueError("\n".join(errors))
    binding = {"brief": brief.name, "brief_sha256": hashlib.sha256(data).hexdigest(),
               "source": source.name, "source_revision": revision, "declaration": record}
    return label, binding


def verify_assignment(brief: Path, revision: str, source: Path, binding: dict, *,
                      brief_bytes: bytes | None = None) -> dict:
    """Revalidate a bound declaration. A saved success message is insufficient."""
    if not isinstance(binding, dict) or not isinstance(binding.get("declaration"), dict):
        raise ValueError("expected a bound formal review declaration")
    record = binding["declaration"]
    if record.get("purpose") != "formal":
        raise ValueError("formal review requires a formal assignment")
    _, current = check_assignment(brief, revision, source, record, brief_bytes=brief_bytes)
    if binding != current:
        raise ValueError("stale or mismatched assignment: check the brief hash and source revision")
    return record


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    parser.add_argument("revision")
    parser.add_argument("source", type=Path)
    parser.add_argument("record", type=Path)
    parser.add_argument("--reviewer", help="verify a bound assignment for this reviewer")
    parser.add_argument("--scope", help="comma-separated actual scopes, including '*' for the whole primer")
    args = parser.parse_args()
    if (args.reviewer is None) != (args.scope is None):
        parser.error("provide both --reviewer and --scope to verify a formal assignment")
    try:
        record = json.loads(args.record.read_text(encoding="utf-8"), object_pairs_hook=_unique_keys)
        if args.reviewer is not None:
            binding = record
            record = verify_assignment(args.brief, args.revision, args.source, binding)
            if _required(record["reviewer"], "reviewer") != _required(args.reviewer, "reviewer"):
                raise ValueError("assigned reviewer differs from actual reviewer")
            if _scopes(record["scope"], "scope", None) != _scopes(args.scope.split(","), "scope", None):
                raise ValueError("assigned scope differs from actual scope")
            label = "formal assignment verified"
        else:
            label, binding = check_assignment(args.brief, args.revision, args.source, record)
        if record["purpose"] == "formal":
            result = subprocess.run([sys.executable, "-I", str(CHECKS / "primer_draft_check.py"),
                                     str(args.brief), "--source-revision", args.revision, "--source", str(args.source)])
            if result.returncode:
                return 1
        print(f"primer review preflight passed ({label})")
        print(json.dumps(binding, sort_keys=True))
    except (OSError, ValueError) as exc:
        print(f"primer review preflight failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
