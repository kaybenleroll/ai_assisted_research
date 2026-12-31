"""Check current formal review assignments and retained concept evidence."""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path

import primer_evidence as evidence
import primer_review_preflight as preflight
from primer_markdown import outside_fences

# Exact pairs on main at e84d21e predate assignment records. Changing either
# artefact requires current evidence. These are separate from schema exemptions.
HISTORICAL = {
    "primer_accounting": (
        "39f74434635514fefe99ddd0322726ee4fe900ed432e099aa686f8789260646a",
        "a6738bd96f16e18d20e4e4f6f7e12e5dcf299abb905e306b115fc925ab30771b",
    ),
    "primer_actuarial_general_insurance": (
        "0354a84919ba7ba6f5b486b3d3da475128bec0a6d1767043878d6a76ece77bea",
        "c1d83c064f301f88fe6dfa95d6ad5d26818ea7164c3c683cfde273e44dbe0f87",
    ),
    "primer_actuarial_life_insurance": (
        "c7e16be563c8ef0f7694d21cd34af8738ba5d5b1848a98ec1def3e90ecde6aaa",
        "58763d1fc5edf133a9dd591d0bffa0014a5d1310584988308fe9388ffce0fc63",
    ),
    "primer_codex_for_claude_code_users": (
        "0fbcb572743bb41029d19bef9503b671419234f666eb4bb06da0a6843a4abb72",
        "72fa5d20695bc410b66701fc1df9ad2b54bfe35644711a5642433d3d45b08d7f",
    ),
    "primer_deep_learning": (
        "9aa0f2e853002f898c3b27edf1a0fef97385709313c74cfb7552f10d13898b09",
        "c13675c4fcd5568856159037a44fbf7f67beffbd749d6393ec9307fc99309719",
    ),
    "primer_glm": (
        "a0a2fda6f8c76fa1b6b601e5e603d3de617dbbc2b666e1816ec3c4d6333d821f",
        "613ac05df5acb7a92245f8ef2ddd959ff9de95bcf85cfe6faf0943fb1776d861",
    ),
    "primer_knowledge_graph": (
        "56e1584d0023bcfcec23976a3ba33db6e63be0acffab8d2cb4414b2a99ec86c4",
        "b01a4ec3866c9f782dd0b9c72d6686416d3a56fc6e784e5a28957da4e97ef062",
    ),
    "primer_linux_git_workflows": (
        "a2adbf625bfd484255db4a599dfa0c7c289f304865669adf65c6f91124ae3bc9",
        "b56c5abcb1b2f5d92a2f2720020d456d90a420d7f06597c765f2439775c11727",
    ),
    "primer_pi_coding_agent": (
        "b4405dd232603babccc3b72da222965f53bd614e80bbb57dbd38acbf34eb6958",
        "a845ab1a58394bf4e3e5073e37907588f5685734708e11472394621adf88de26",
    ),
}

ASSIGNMENT = "Formal review assignment"
RETAINED = "Retained review"
NUMERICAL = "Numerical reviewer"


def _records(text: str) -> dict[str, list[str]]:
    records = {key: [] for key in (ASSIGNMENT, RETAINED, NUMERICAL, "Reviewer(s)")}
    for line in outside_fences(text).splitlines():
        if re.match(r"^ {0,3}#{2,6}\s", line):
            break
        match = re.fullmatch(r"- ([^:]+): (.*)", line)
        if match and match[1] in records:
            records[match[1]].append(match[2].strip())
    return records


def _rows(text: str, *, brief: bool) -> dict[str, tuple[str, str]]:
    """Extract the original matrix line and its reviewer, keyed by concept."""
    visible = outside_fences(text)
    lines = visible.splitlines()
    errors = []
    if brief:
        headers, rows = evidence._brief_matrix(visible, evidence._tables(visible), errors)
    else:
        section = list(re.finditer(
            r"^## Adversarial depth gate[ \t]*$\n(.*?)(?=^#{1,2}\s|\Z)", visible, re.M | re.S))
        if len(section) != 1:
            raise ValueError("expected one current adversarial depth gate")
        body = section[0].group(1)
        lines = body.splitlines()
        required = ("Route ID", "Concept ID", "Reviewer", "Evidence revision", "Status")
        tables = [table for table in evidence._tables(body)
                  if all(evidence._pick(table[1], field) for field in required)]
        if len(tables) != 1:
            raise ValueError("expected one current reviewer matrix")
        _, headers, rows = tables[0]
        if len({evidence._normal(name) for name in headers}) != len(headers):
            raise ValueError("duplicate review matrix column")
    if errors or not rows:
        raise ValueError("; ".join(errors) or "missing review matrix rows")
    result = {}
    for row in rows:
        if row.malformed:
            raise ValueError(f"malformed review matrix row {row.line}")
        route = row.values[evidence._pick(headers, "Route ID")]
        concept = row.values[evidence._pick(headers, "Concept ID")]
        key = f"{route}/{concept}"
        if key in result:
            raise ValueError(f"duplicate review row for {key}")
        reviewer = "" if brief else row.values[evidence._pick(headers, "Reviewer")]
        result[key] = (lines[row.line - 1], reviewer)
    return result


def _historical_rows(root: Path, brief: Path, audit: Path, revision: str,
                     previous: str) -> set[str]:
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
        old.append(result.stdout.decode("utf-8"))
    old_brief, old_audit = old
    # Older briefs may have the source revision only inside the checkpoint.
    # Validate that binding and the original matrix without rewriting history.
    import primer_draft_check as draft
    errors = draft.validate(old_brief, revision)
    metadata = evidence._metadata(outside_fences(old_audit), evidence.AUDIT_FIELDS, errors, "audit")
    if errors or any(metadata.get(key) != revision for key in ("Source revision", "Reviewed revision")):
        raise ValueError("retained review must use the same source revision and valid historical evidence")
    if re.search(r"\b(?:preliminary|self-review)\b", metadata["Reviewer(s)"], re.I):
        raise ValueError("preliminary or self-review evidence cannot supply retained formal rows")
    for record in _records(old_audit)[ASSIGNMENT]:
        binding = json.loads(record, object_pairs_hook=preflight._unique_keys)
        if not isinstance(binding, dict) or not isinstance(binding.get("declaration"), dict):
            raise ValueError("invalid historical assignment")
        if binding["declaration"].get("purpose") != "formal":
            raise ValueError("retained assignments must have formal purpose")
    old_rows = _rows(old_audit, brief=False)
    old_concepts = _rows(old_brief, brief=True)
    concepts = _rows(brief.read_text(encoding="utf-8"), brief=True)
    rows = _rows(audit.read_text(encoding="utf-8"), brief=False)
    return {key for key, row in rows.items()
            if old_rows.get(key) == row and key in concepts and old_concepts.get(key) == concepts[key]}


def assignment_findings(root: Path, source: Path, brief: Path, audit: Path, revision: str,
                        numerical: bool) -> list[str]:
    """Require current declarations for formal evidence, including carry-forward decisions."""
    if (audit.parent == brief.parent and audit.parent.parent == root and
            audit.name == f"{audit.parent.name}.audit.md" and brief.name == f"{audit.parent.name}.brief.md"):
        pair = (hashlib.sha256(brief.read_bytes()).hexdigest(), hashlib.sha256(audit.read_bytes()).hexdigest())
        if HISTORICAL.get(audit.parent.name) == pair:
            return []
    text = audit.read_text(encoding="utf-8")
    records = _records(text)
    if not records[ASSIGNMENT]:
        return ["audit: missing Formal review assignment"]
    try:
        scopes = {}
        authors = None
        for value in records[ASSIGNMENT]:
            binding = json.loads(value, object_pairs_hook=preflight._unique_keys)
            declaration = preflight.verify_assignment(brief, revision, source, binding)
            if authors is not None and authors != declaration["authors"]:
                raise ValueError("formal assignments must agree on disclosed authors and their scopes")
            authors = declaration["authors"]
            reviewer = preflight._required(declaration["reviewer"], "reviewer")
            if reviewer.casefold() in {name.casefold() for name in scopes}:
                raise ValueError(f"duplicate formal assignment for {reviewer}")
            scopes[reviewer] = preflight._scopes(declaration["scope"], "scope", None)
        if len(records["Reviewer(s)"]) != 1 or {
                name.strip() for name in records["Reviewer(s)"][0].split(",")} != scopes.keys():
            raise ValueError("Reviewer(s) must list the current formal reviewers by name")
        import primer_draft_check as draft
        errors = draft.validate(brief.read_text(encoding="utf-8"), revision, source.read_bytes())
        retained = set()
        if records[RETAINED]:
            if len(records[RETAINED]) != 1:
                raise ValueError("expected one Retained review record")
            previous, separator, reviewer = records[RETAINED][0].partition(" | ")
            if not separator or "*" not in scopes.get(reviewer, set()):
                raise ValueError("retained review requires a current whole-primer formal reviewer")
            retained = _historical_rows(root, brief, audit, revision, previous)
            if not retained:
                raise ValueError("no unchanged rows in retained review")
        if numerical or records[NUMERICAL]:
            names = records[NUMERICAL]
            if len(names) != 1 or "*" not in scopes.get(names[0], set()):
                raise ValueError("numerical evidence requires a current whole-primer formal Numerical reviewer")
        for key, (_, reviewer) in _rows(text, brief=False).items():
            assigned = scopes.get(reviewer, set())
            if not assigned.intersection({"*", key.partition("/")[0], key}) and key not in retained:
                errors.append(f"{key}: no matching formal assignment for reviewer {reviewer}")
        return [f"audit: {error}" for error in errors]
    except (ValueError, OSError) as exc:
        return [f"audit: {exc}"]
