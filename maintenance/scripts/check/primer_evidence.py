#!/usr/bin/env python3
"""Validate a primer brief alone or paired with its evidence audit.

This checker deliberately validates form and completeness only.  It does not
decide whether a cited passage teaches the claimed mechanism.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


ROUTE_TIERS = {"primary", "alternative", "reference-only"}
STATUSES = {"verified", "gap", "scope-reduced", "not-checked"}
EXECUTION_STATUSES = {"executed", "parsed-only", "illustrative", "proposed", "not-checked"}
READINESS = {"ready", "not-ready"}
ID_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_-]*$")
REVISION_RE = re.compile(r"^[0-9a-f]{7,64}$|^[A-Za-z0-9._/-]+@[0-9a-f]{7,64}$")
LOCATOR_RE = re.compile(r"^(?:[A-Za-z0-9_.-]+/)*[A-Za-z0-9_.-]+:[1-9][0-9]*$")
MISSING_RE = re.compile(r"^MISSING(?:\s+[—-].+|\s*:.+)?$", re.I)
PLACEHOLDER_RE = re.compile(r"<[^>]+>|\b(?:TODO|TBD|FIXME)\b|^\.\.\.$", re.I)

BRIEF_FIELDS = (
    "Issue and milestone", "Brief revision", "Source revision", "Reader", "Prerequisites", "Problem and motivation",
    "Intended outcome", "Scope", "Exclusions", "Proposed dependency-led route",
    "Teaching-case contract", "Core-concept depth matrix",
    "Route classification and teaching spines",
)
BRIEF_MATRIX = ("Route tier", "Route ID", "Concept ID", "Reader action", "Mechanism or reasoning",
                "Significance", "Teaching device", "Worked evidence", "Interpretation", "Limitations",
                "Downstream use", "Evidence/source plan")
MATRIX_SECTION = "Core-concept depth matrix"
AUDIT_FIELDS = (
    "Starting branch", "Audit revision", "Source revision", "Reviewer(s)", "Date", "Reviewed revision",
    "Brief reviewed", "Review boundary", "Core-concept depth matrix",
)


class Row:
    def __init__(self, values: dict[str, str], line: int, malformed: bool = False):
        self.values = values
        self.line = line
        self.malformed = malformed


def _clean(value: str) -> str:
    return re.sub(r"\s+", " ", value.strip().strip("`"))


def _is_placeholder(value: str) -> bool:
    return not value or bool(PLACEHOLDER_RE.search(value))


def _outside_fences(text: str) -> str:
    """Keep line numbers while excluding literal examples from the evidence."""
    lines = text.splitlines()
    fence = ""
    for index, line in enumerate(lines):
        if fence:
            if re.fullmatch(rf" {{0,3}}{fence[0]}{{{len(fence)},}}[ \t]*", line):
                fence = ""
        else:
            opening = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
            if not opening or (opening[1].startswith("`") and "`" in opening[2]):
                continue
            fence = opening[1]
        lines[index] = ""
    return "\n".join(lines)


def _metadata(text: str, required: tuple[str, ...], errors: list[str], kind: str) -> dict[str, str]:
    found: dict[str, str] = {}
    locations: dict[str, int] = {}
    for number, line in enumerate(text.splitlines(), 1):
        # A brief's later checkpoints have their own revision metadata.
        if kind == "brief" and re.match(r"^ {0,3}#{2,6}\s", line):
            break
        match = re.match(r"^\s*-\s*([^:]+):\s*(.*?)\s*$", line)
        if match:
            key = _clean(match.group(1))
            if key in found and (key in required or key == "Readiness decision"):
                errors.append(f"{kind}:{number}: duplicate metadata '{key}'")
            found[key] = _clean(match.group(2))
            locations[key] = number
    metadata_start = min((locations[key] for key in required if key in locations), default=1)
    for field in required:
        value = found.get(field, "")
        if _is_placeholder(value):
            line = locations.get(field, metadata_start)
            errors.append(f"{kind}:{line}: missing or placeholder metadata '{field}'")
    return found


def _headings(text: str) -> set[str]:
    return {match.group(1).strip() for line in text.splitlines()
            if (match := re.match(r"^##\s+(.+?)\s*$", line))}


def _cells(line: str) -> list[str]:
    # Remove only the outer delimiters, preserving empty first and last cells.
    content = line.strip().removeprefix("|").removesuffix("|")
    return [_clean(cell) for cell in content.split("|")]


def _tables(text: str) -> list[tuple[int, list[str], list[Row]]]:
    lines = text.splitlines()
    result = []
    index = 0
    while index < len(lines) - 1:
        if "|" not in lines[index] or not re.match(r"^\s*\|?\s*:?-{3,}", lines[index + 1]):
            index += 1
            continue
        headers = _cells(lines[index])
        rows: list[Row] = []
        index += 2
        while index < len(lines) and "|" in lines[index] and lines[index].strip():
            values = _cells(lines[index])
            rows.append(Row(dict(zip(headers, values)), index + 1, len(values) != len(headers)))
            index += 1
        result.append((index - len(rows) - 2, headers, rows))
    return result


def _normal(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower())


def _pick(headers: list[str], *names: str) -> str | None:
    normal = {_normal(h): h for h in headers}
    for name in names:
        key = _normal(name)
        if key in normal:
            return normal[key]
    return None


def _require_table(tables, required: tuple[str, ...], kind: str, errors: list[str]):
    for _, headers, rows in tables:
        if all(_pick(headers, field) for field in required):
            return headers, rows
    errors.append(f"{kind}: required matrix table is missing or has wrong columns")
    return [], []


def _check_ids(rows: list[Row], route_col: str, concept_col: str, errors: list[str], kind: str):
    seen: set[tuple[str, str]] = set()
    for row in rows:
        route = row.values.get(route_col, "")
        concept = row.values.get(concept_col, "")
        if not ID_RE.fullmatch(route):
            errors.append(f"{kind}:{row.line}: invalid route_id '{route}'")
        if not ID_RE.fullmatch(concept):
            errors.append(f"{kind}:{row.line}: invalid concept_id '{concept}'")
        key = (route, concept)
        if key in seen:
            errors.append(f"{kind}:{row.line}: duplicate route_id/concept_id '{route}/{concept}'")
        seen.add(key)


def _brief_matrix(text: str, tables: list[tuple[int, list[str], list[Row]]],
                  errors: list[str]) -> tuple[list[str], list[Row]]:
    lines = text.splitlines()
    matrix_lines: set[int] = set()
    in_matrix = False
    for number, line in enumerate(lines, 1):
        if re.match(r"^#{1,2}\s", line):
            in_matrix = line.strip() == f"## {MATRIX_SECTION}"
        if in_matrix:
            matrix_lines.add(number)
    if not matrix_lines:
        errors.append(f"brief: required section '{MATRIX_SECTION}' is missing")

    table_lines: set[int] = set()
    matrix = None
    for start, headers, rows in tables:
        number = start + 1
        # A stray data row can look like a header or land inside a different
        # table. Only exempt unrelated body rows that fit their own header.
        table_lines.add(number + 1)
        if all(_pick(headers, field) for field in BRIEF_MATRIX):
            table_lines.add(number)
            table_lines.update(row.line for row in rows)
            if number not in matrix_lines:
                errors.append(f"brief:{number}: move the matrix under '{MATRIX_SECTION}'")
            elif matrix is not None:
                errors.append(f"brief:{number}: duplicate matrix table, combine its rows with the first")
            else:
                matrix = (start, headers, rows)
        else:
            table_lines.update(row.line for row in rows if not row.malformed)
            if number in matrix_lines:
                errors.append(f"brief:{number}: unexpected table or wrong matrix columns")

    # A blank or prose line terminates a Markdown table. Do not lose rows
    # after that boundary, even if a later heading precedes the stray rows.
    route_index = concept_index = None
    if matrix is not None:
        headers = matrix[1]
        route_index = headers.index(_pick(headers, "Route ID"))
        concept_index = headers.index(_pick(headers, "Concept ID"))
    for number, line in enumerate(lines, 1):
        if number in table_lines or "|" not in line:
            continue
        cells = _cells(line)
        looks_like_data = (route_index is not None and len(cells) == len(matrix[1])
                           and ID_RE.fullmatch(cells[route_index]) and ID_RE.fullmatch(cells[concept_index]))
        if number in matrix_lines or ROUTE_TIERS.intersection(cells) or looks_like_data:
            errors.append(f"brief:{number}: detached matrix row, keep rows contiguous under the header")

    if matrix is None:
        errors.append("brief: required matrix table is missing or has wrong columns")
        return [], []
    start, headers, rows = matrix
    if len({_normal(header) for header in headers}) != len(headers):
        errors.append(f"brief:{start + 1}: duplicate matrix column")
    # Historical separators differ in width. The header defines the row width.
    if not all(re.fullmatch(r":?-{3,}:?", cell) for cell in _cells(lines[start + 1])):
        errors.append(f"brief:{start + 2}: malformed matrix separator")
    if not rows:
        errors.append(f"brief:{start + 1}: core-concept depth matrix must contain at least one row")
    return headers, rows


def _validate_brief(text: str, errors: list[str]) -> tuple[str, dict[tuple[str, str], str]]:
    text = _outside_fences(text)
    meta = _metadata(text, BRIEF_FIELDS, errors, "brief")
    revision = meta.get("Source revision", "")
    if revision and not REVISION_RE.fullmatch(revision):
        errors.append("brief: Source revision is not a commit-like revision")
    tables = _tables(text)
    headers, rows = _brief_matrix(text, tables, errors)
    expected: dict[tuple[str, str], str] = {}
    if not headers:
        return revision, expected
    columns = {field: _pick(headers, field) for field in BRIEF_MATRIX}
    # Older matrices identify concepts by ID alone.
    if concept := _pick(headers, "Concept"):
        columns["Concept"] = concept
    route_col = columns["Route ID"]
    concept_col = columns["Concept ID"]
    _check_ids(rows, route_col, concept_col, errors, "brief")
    tiers: dict[str, str] = {}
    for row in rows:
        if row.malformed:
            errors.append(f"brief:{row.line}: malformed matrix row has the wrong number of columns")
            continue
        route = row.values[route_col]
        tier = row.values[columns["Route tier"]]
        if tier not in ROUTE_TIERS:
            errors.append(f"brief:{row.line}: invalid route tier '{tier}'")
        if tiers.setdefault(route, tier) != tier:
            errors.append(f"brief:{row.line}: conflicting tiers for route '{route}'")
        for field, column in columns.items():
            if field not in BRIEF_MATRIX[:3] and _is_placeholder(row.values[column]):
                errors.append(f"brief:{row.line}: missing or placeholder '{field}'")
        expected[(route, row.values[concept_col])] = tier

    # Some briefs describe routes in prose. Compare explicit tier records
    # where present, including repeated stages in a worked-case trace.
    for _, route_headers, route_rows in tables:
        route_col = _pick(route_headers, "Route ID")
        tier_col = _pick(route_headers, "Route tier", "Tier")
        if not route_col or not tier_col or _pick(route_headers, "Concept ID"):
            continue
        for row in route_rows:
            if row.malformed:
                errors.append(f"brief:{row.line}: malformed route row has the wrong number of columns")
                continue
            route, tier = row.values[route_col], row.values[tier_col]
            if not ID_RE.fullmatch(route):
                errors.append(f"brief:{row.line}: invalid route_id '{route}'")
            elif route not in tiers:
                errors.append(f"brief:{row.line}: route '{route}' missing from matrix")
            if tier not in ROUTE_TIERS:
                errors.append(f"brief:{row.line}: invalid route tier '{tier}'")
            elif route in tiers and tier != tiers[route]:
                errors.append(f"brief:{row.line}: route tier disagrees with matrix for '{route}'")
    return revision, expected


def _read(path: Path, errors: list[str]) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        errors.append(str(exc))
    except UnicodeDecodeError:
        errors.append(f"non-UTF-8 evidence file: {path}")
    return None


def validate_brief(brief_path: Path) -> list[str]:
    errors: list[str] = []
    brief = _read(brief_path, errors)
    if brief is not None:
        _validate_brief(brief, errors)
    return errors


def validate(brief_path: Path, audit_path: Path) -> list[str]:
    errors: list[str] = []
    brief = _read(brief_path, errors)
    audit = _read(audit_path, errors)
    if brief is None or audit is None:
        return errors
    brief_revision, expected = _validate_brief(brief, errors)
    audit = _outside_fences(audit)
    audit_meta = _metadata(audit, AUDIT_FIELDS, errors, "audit")
    if "Adversarial depth gate" not in _headings(audit):
        errors.append("audit: required section 'Adversarial depth gate' is missing")
    if "Route transition evidence" not in _headings(audit):
        errors.append("audit: required section 'Route transition evidence' is missing")
    transition_section = re.search(
        r"^## Route transition evidence\s*$([\s\S]*?)(?=^##\s|\Z)", audit, re.M
    )
    transition_required = ("route_id", "concept_id(s)", "transition (from to)",
                           "linked input and reader operation", "intermediate reasoning or decision",
                           "result", "interpretation", "material limitation", "execution status",
                           "gap and reader consequence")
    transition_headers, transition_rows = _require_table(
        _tables(transition_section.group(1) if transition_section else ""),
        transition_required, "audit transition", errors,
    )
    if transition_section:
        for row in transition_rows:
            row.line += audit[:transition_section.start(1)].count("\n")
    if "Readiness decision" not in audit_meta:
        errors.append("audit: missing metadata 'Readiness decision'")
    audit_revision = audit_meta.get("Reviewed revision", "")
    if audit_revision and not REVISION_RE.fullmatch(audit_revision):
        errors.append("audit: Reviewed revision is not a commit-like revision")
    if brief_revision and audit_revision and brief_revision != audit_revision:
        errors.append("brief and audit: Source/Reviewed revision does not match")
    if brief_revision and audit_meta.get("Source revision") and brief_revision != audit_meta["Source revision"]:
        errors.append("brief and audit: Source revision does not match")

    audit_required = ("Route tier", "Route ID", "Concept ID", "Explanation locator", "Example/action locator",
                      "Interpretation locator", "Limitation locator", "Evidence revision", "Reviewer", "Status",
                      "Finding", "Scope decision")
    audit_headers, audit_rows = _require_table(_tables(audit), audit_required, "audit", errors)
    if not audit_rows:
        errors.append("audit: adversarial depth gate must contain at least one row")
    if not expected or not audit_rows:
        return errors

    acols = {field: _pick(audit_headers, field) for field in audit_required}
    def a(name): return acols[name]
    _check_ids(audit_rows, a("Route ID"), a("Concept ID"), errors, "audit")
    audited: set[tuple[str, str]] = set()
    for row in audit_rows:
        if row.malformed:
            errors.append(f"audit:{row.line}: malformed matrix row has the wrong number of columns")
            continue
        key = (row.values[a("Route ID")], row.values[a("Concept ID")])
        if key not in expected:
            errors.append(f"audit:{row.line}: row has no matching brief route/concept ID")
        else:
            if row.values[a("Route tier")] != expected[key]:
                errors.append(f"audit:{row.line}: route tier disagrees with brief for '{key[0]}/{key[1]}'")
        audited.add(key)
        status = row.values[a("Status")]
        if status not in STATUSES:
            errors.append(f"audit:{row.line}: invalid status '{status}'")
        if row.values[a("Route tier")] not in ROUTE_TIERS:
            errors.append(f"audit:{row.line}: invalid route tier '{row.values[a('Route tier')]}'")
        for field in ("Explanation locator", "Example/action locator", "Interpretation locator", "Limitation locator"):
            locator = row.values[a(field)]
            if status == "verified":
                valid_locator = bool(LOCATOR_RE.fullmatch(locator))
            else:
                valid_locator = bool(LOCATOR_RE.fullmatch(locator) or MISSING_RE.fullmatch(locator))
            if not valid_locator:
                errors.append(f"audit:{row.line}: invalid exact locator in '{field}'")
        if not REVISION_RE.fullmatch(row.values[a("Evidence revision")]):
            errors.append(f"audit:{row.line}: invalid evidence revision")
        if row.values[a("Evidence revision")] != audit_revision:
            errors.append(f"audit:{row.line}: evidence revision does not match audit revision")
        for field in ("Reviewer", "Finding", "Scope decision"):
            if _is_placeholder(row.values[a(field)]):
                errors.append(f"audit:{row.line}: missing or placeholder '{field}'")
        if status == "scope-reduced" and not row.values[a("Scope decision")].strip():
            errors.append(f"audit:{row.line}: scope-reduced status requires a scope rationale")
    for key in expected:
        if key not in audited:
            errors.append(f"audit: missing coverage for '{key[0]}/{key[1]}'")

    if transition_headers:
        tcols = {field: _pick(transition_headers, field) for field in transition_required}
        statuses = {(row.values.get(a("Route ID")), row.values.get(a("Concept ID"))):
                    row.values.get(a("Status")) for row in audit_rows if not row.malformed}
        covered_routes: set[str] = set()
        for row in transition_rows:
            if row.malformed:
                errors.append(f"audit transition:{row.line}: malformed row has the wrong number of columns")
                continue
            def t(field): return row.values[tcols[field]]
            route = t("route_id")
            concepts = [concept.strip().strip("`") for concept in t("concept_id(s)").split(",")]
            if not ID_RE.fullmatch(route):
                errors.append(f"audit transition:{row.line}: invalid route_id '{route}'")
            covered_routes.add(route)
            for concept in concepts:
                if not ID_RE.fullmatch(concept):
                    errors.append(f"audit transition:{row.line}: invalid concept_id '{concept}'")
                elif (route, concept) not in expected:
                    errors.append(f"audit transition:{row.line}: no matching brief route/concept ID '{route}/{concept}'")
            execution = t("execution status")
            if execution not in EXECUTION_STATUSES:
                errors.append(f"audit transition:{row.line}: invalid execution status '{execution}'")
            verified = any(statuses.get((route, concept)) == "verified" for concept in concepts)
            if verified and execution in {"proposed", "not-checked"}:
                errors.append(f"audit transition:{row.line}: {execution} cannot support a verified concept")
            for field in transition_required[2:8] + ("gap and reader consequence",):
                value = t(field)
                if _is_placeholder(value) or (verified and MISSING_RE.fullmatch(value)):
                    errors.append(f"audit transition:{row.line}: missing or placeholder '{field}'")
        for route, tier in expected.items():
            if tier in {"primary", "alternative"} and route[0] not in covered_routes:
                errors.append(f"audit transition: missing coverage for route '{route[0]}'")
                covered_routes.add(route[0])

    readiness = audit_meta.get("Readiness decision", "")
    if _is_placeholder(readiness) or readiness not in READINESS:
        errors.append("audit: Readiness decision must be 'ready' or 'not-ready'")
    if readiness == "ready":
        for row in audit_rows:
            if row.malformed:
                continue
            key = (row.values[a("Route ID")], row.values[a("Concept ID")])
            if expected.get(key) in {"primary", "alternative"} and row.values[a("Status")] in {"gap", "not-checked"}:
                errors.append(f"audit:{row.line}: blocking {row.values[a('Status')]} prevents ready status")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--brief-only", action="store_true", help="check the brief without an audit")
    parser.add_argument("brief", type=Path)
    parser.add_argument("audit", type=Path, nargs="?")
    args = parser.parse_args(argv)
    if args.brief_only and args.audit is not None:
        parser.error("--brief-only does not accept an audit")
    if not args.brief_only and args.audit is None:
        parser.error("an audit is required unless --brief-only is specified")
    errors = validate_brief(args.brief) if args.brief_only else validate(args.brief, args.audit)
    if errors:
        print("primer evidence check failed:")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    if args.brief_only:
        print(f"primer brief structural check passed: {args.brief}")
    else:
        print(f"primer evidence check passed: {args.brief} + {args.audit}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
