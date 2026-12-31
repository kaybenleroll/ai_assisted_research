"""Check current formal review assignments and retained concept evidence."""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

import primer_evidence as evidence
import primer_review_preflight as preflight
from primer_markdown import clean_field, outside_fences

ASSIGNMENT = "Formal review assignment"
RETAINED = "Retained review"
NUMERICAL = "Numerical reviewer"


def _records(text: str) -> dict[str, list[str]]:
    records = {key: [] for key in (ASSIGNMENT, RETAINED, NUMERICAL, "Reviewer(s)")}
    for line in outside_fences(text).splitlines():
        if re.match(r"^ {0,3}#{2,6}\s", line):
            break
        match = re.fullmatch(r"\s*(?:[-*+]|\d+[.)])\s*([^:]+):\s*(.*)", line)
        if match:
            name = clean_field(match[1])
            if name in records:
                records[name].append(match[2].strip())
    return records


def _rows(brief: str, audit: str, *, historical: bool = False) -> tuple[dict, dict]:
    """Bind each row to its original bytes and the meanings of its columns."""
    brief = outside_fences(brief)
    audit = outside_fences(audit)
    errors = []
    _, expected = evidence._validate_brief(brief, errors)
    _, concepts = evidence._brief_matrix(brief, evidence._tables(brief), errors)
    _, reviews = evidence._audit_matrix(audit, expected, errors, historical=historical)
    if errors:
        raise ValueError("; ".join(errors))

    def keyed(text, rows):
        lines = text.splitlines()
        result = {}
        for row in rows:
            values = {evidence._normal(name): value for name, value in row.values.items()}
            key = f"{values['routeid']}/{values['conceptid']}"
            result[key] = (lines[row.line - 1], values)
        return result

    return keyed(brief, concepts), keyed(audit, reviews)


def _assignments(brief: Path, revision: str, source: Path, records: dict[str, list[str]],
                 *, brief_bytes: bytes | None = None) -> tuple[dict[str, set[str]], dict[str, set[str]]]:
    if not records[ASSIGNMENT]:
        raise ValueError("missing Formal review assignment")
    scopes = {}
    authors = None
    for value in records[ASSIGNMENT]:
        binding = json.loads(value, object_pairs_hook=preflight._unique_keys)
        declaration = preflight.verify_assignment(brief, revision, source, binding, brief_bytes=brief_bytes)
        disclosed = {clean_field(name).casefold(): preflight._scopes(scopes, "author scope", None)
                     for name, scopes in declaration["authors"].items()}
        if authors is not None and authors != disclosed:
            raise ValueError("formal assignments must agree on disclosed authors and their scopes")
        authors = disclosed
        reviewer = preflight._required(declaration["reviewer"], "reviewer")
        if reviewer.casefold() in {name.casefold() for name in scopes}:
            raise ValueError(f"duplicate formal assignment for {reviewer}")
        scopes[reviewer] = preflight._scopes(declaration["scope"], "scope", None)
    names = [clean_field(name) for value in records["Reviewer(s)"] for name in value.split(",")]
    if len(records["Reviewer(s)"]) != 1 or len(names) != len(scopes) or set(names) != scopes.keys():
        raise ValueError("Reviewer(s) must list the current formal reviewers by name")
    return scopes, authors


def _covers(scopes: dict[str, set[str]], reviewer: str, key: str) -> bool:
    return bool(scopes.get(reviewer, set()).intersection({"*", key.partition("/")[0], key}))


def _historical_rows(root: Path, source: Path, brief: Path, audit: Path, revision: str,
                     previous: str, concepts: dict, rows: dict) -> tuple[set[str], dict[str, set[str]]]:
    """Carry forward only same-source, unchanged concept and audit rows."""
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", previous):
        raise ValueError("retained review requires a full commit ID")
    if subprocess.run(["git", "merge-base", "--is-ancestor", previous, "HEAD"],
                      cwd=root, capture_output=True).returncode:
        raise ValueError("retained review must be in the current Git history")
    old = []
    for path in (brief, audit):
        relative = path.relative_to(root).as_posix()
        result = subprocess.run(["git", "show", f"{previous}:{relative}"], cwd=root, capture_output=True)
        if result.returncode:
            raise ValueError(f"retained review lacks {relative} at {previous}")
        old.append(result.stdout)
    old_brief, old_audit = (item.decode("utf-8") for item in old)
    import primer_draft_check as draft
    historical = audit.parent.parent == root and evidence.historical_pair(brief, audit, pair=tuple(old))
    data = source.read_bytes()
    legacy = historical and draft.approved_legacy(brief.relative_to(root).as_posix(), old[0], data)
    # Only concept rows can be retained. The current draft and audit must
    # cover code afresh, including changed scripts at a new script revision.
    errors = [] if legacy else draft.validate(old_brief, revision, data, check_code=False)
    metadata = evidence._metadata(outside_fences(old_audit), evidence.AUDIT_FIELDS, errors, "audit")
    if errors or any(metadata.get(key) != revision for key in ("Source revision", "Reviewed revision")):
        raise ValueError("retained review must use the same source revision and valid historical evidence")
    if re.search(r"\b(?:preliminary|self-review)\b", metadata["Reviewer(s)"], re.I):
        raise ValueError("preliminary or self-review evidence cannot supply retained formal rows")
    old_concepts, old_rows = _rows(old_brief, old_audit, historical=historical)
    old_authors = {}
    if not historical:
        scopes, old_authors = _assignments(brief, revision, source, _records(old_audit), brief_bytes=old[0])
        for key, (_, values) in old_rows.items():
            if not _covers(scopes, values["reviewer"], key):
                raise ValueError(f"{key}: no matching historical formal assignment for {values['reviewer']}")
    retained = {key for key, row in rows.items()
                if old_rows.get(key) == row and key in concepts and old_concepts.get(key) == concepts[key]}
    return retained, old_authors


def assignment_findings(root: Path, source: Path, brief: Path, audit: Path, revision: str,
                        numerical: bool) -> list[str]:
    """Require current declarations for formal evidence, including carry-forward decisions."""
    if audit.parent.parent == root and evidence.historical_pair(brief, audit):
        import primer_code_review as code
        try:
            code.scripts(source.parent, code.BASELINE)
        except (ValueError, OSError, subprocess.CalledProcessError) as exc:
            return [f"audit: historical example mismatch: {exc}"]
        return []
    text = audit.read_text(encoding="utf-8")
    records = _records(text)
    try:
        scopes, authors = _assignments(brief, revision, source, records)
        brief_text = brief.read_text(encoding="utf-8")
        concepts, rows = _rows(brief_text, text)
        import primer_draft_check as draft
        draft.check_source_path(brief_text, source.relative_to(root).as_posix())
        errors = draft.validate(brief_text, revision, source.read_bytes(), project=brief.parent,
                                source_path=source, audit=text, reviewers=scopes)
        retained = set()
        if records[RETAINED]:
            if len(records[RETAINED]) != 1:
                raise ValueError("expected one Retained review record")
            previous, separator, reviewer = records[RETAINED][0].partition(" | ")
            if not separator or "*" not in scopes.get(reviewer, set()):
                raise ValueError("retained review requires a current whole-primer formal reviewer")
            retained, old_authors = _historical_rows(root, source, brief, audit, revision, previous, concepts, rows)
            if not retained:
                raise ValueError("no unchanged rows in retained review")
            # The same source cannot lose an earlier disclosure just because
            # the new declaration omits it. Check the whole assignment, including
            # the reviewer accepting retained work and any freshly reviewed rows.
            for name, assigned in scopes.items():
                for authored in sorted(old_authors.get(name.casefold(), set())):
                    if any(preflight._overlap(authored, target) for target in assigned):
                        errors.append(f"{name} has historical declared authorship overlap at {authored}")
        if numerical or records[NUMERICAL]:
            names = records[NUMERICAL]
            if len(names) != 1 or "*" not in scopes.get(names[0], set()):
                raise ValueError("numerical evidence requires a current whole-primer formal Numerical reviewer")
        for key, (_, values) in rows.items():
            reviewer = values["reviewer"]
            if key in retained and _covers(authors, reviewer.casefold(), key):
                errors.append(f"{key}: retained reviewer {reviewer} has current declared authorship overlap")
            elif not _covers(scopes, reviewer, key) and key not in retained:
                errors.append(f"{key}: no matching formal assignment for reviewer {reviewer}")
        return [f"audit: {error}" for error in errors]
    except (ValueError, OSError) as exc:
        return [f"audit: {exc}"]
