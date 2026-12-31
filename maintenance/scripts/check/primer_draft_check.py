#!/usr/bin/env python3
"""Check the completeness of a recorded first-draft reader checkpoint."""

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from primer_markdown import outside_fences
import primer_code_review as code
import primer_numerical as numerical

LEGACY_BASELINE = {'primer_actuarial_general_insurance/primer_actuarial_general_insurance.brief.md': {'brief_sha256': '7b3b618a3644e7cf3e7ea16a7c4cde1b7aeea49f4e9e2ca175ddf5c954e929e9',
                                                                                    'source_sha256': '1947f1400ce26ff88a03e770f0674883eeb5b0a19693e075ae71d3362978f150'},
 'primer_codex_for_claude_code_users/primer_codex_for_claude_code_users.brief.md': {'brief_sha256': '0fbcb572743bb41029d19bef9503b671419234f666eb4bb06da0a6843a4abb72',
                                                                                    'source_sha256': '2ad39aec2709447623ac4bc4d0e7c826158edd0384d1cea55be3ebc601a745e6'},
 'primer_deep_learning/primer_deep_learning.brief.md': {'brief_sha256': '9aa0f2e853002f898c3b27edf1a0fef97385709313c74cfb7552f10d13898b09',
                                                        'source_sha256': 'cf78b7f472fb2a336f462f4e449b5e66c583b08740e1150c25403e565b383a45'},
 'primer_glm/primer_glm.brief.md': {'brief_sha256': 'a0a2fda6f8c76fa1b6b601e5e603d3de617dbbc2b666e1816ec3c4d6333d821f',
                                    'source_sha256': 'aeba704cd8640192ffeadcf1c47513f2bbf9025d2044aa9ab2885cc69e27df0c'},
 'primer_knowledge_graph/primer_knowledge_graph.brief.md': {'brief_sha256': '56e1584d0023bcfcec23976a3ba33db6e63be0acffab8d2cb4414b2a99ec86c4',
                                                            'source_sha256': 'cfe4a82daba02b3a9e169788b6afebe4f50868305e1c47aa137d9811203a4587'},
 'primer_linux_git_workflows/primer_linux_git_workflows.brief.md': {'brief_sha256': 'a2adbf625bfd484255db4a599dfa0c7c289f304865669adf65c6f91124ae3bc9',
                                                                    'source_sha256': 'dfd35e2c9392b735a878db21b946671434aed2c1cec31fa91a4c896fd8f8fc9d'},
 'primer_pi_coding_agent/primer_pi_coding_agent.brief.md': {'brief_sha256': 'b4405dd232603babccc3b72da222965f53bd614e80bbb57dbd38acbf34eb6958',
                                                            'source_sha256': '15cc80adc4515869b6bec5f2d2700919f7adac28dca0ce76285c2a85d9e49688'}}

# Exact previously reviewed v1 pairs; unlike LEGACY_BASELINE these still run v1 validation.
V1_BASELINE = {}
SUBCHECKS = {
    "coverage-depth": ("coverage", "reader-depth"),
    "practical-data": ("data", "calculations"),
    "languages": ("code", "standalone", "language-presentation"),
    "figures": ("figure-coverage", "figure-presentation"),
    "issues": ("issue-progress", "acceptance-criteria"),
}

CATEGORIES = {"coverage-depth", "practical-data", "languages", "figures", "issues"}
PLACEHOLDER = re.compile(r"^(?:[-–—]|n/?a|none|tbd|todo|pending|<.*>)$", re.I)


def approved_legacy(path: str, brief_bytes: bytes, source_bytes: bytes) -> bool:
    """Only a fixed path and both exact byte digests qualify for the legacy exemption."""
    recorded = LEGACY_BASELINE.get(path, {})
    return (recorded.get("brief_sha256") == hashlib.sha256(brief_bytes).hexdigest()
            and recorded.get("source_sha256") == hashlib.sha256(source_bytes).hexdigest())


def approved_v1(path: str, brief_bytes: bytes, source_bytes: bytes) -> bool:
    return V1_BASELINE.get(path) == (hashlib.sha256(brief_bytes).hexdigest(),
                                     hashlib.sha256(source_bytes).hexdigest())


def meaningful(value: str) -> bool:
    return bool(value) and not PLACEHOLDER.fullmatch(value)


def validate(text: str, expected_revision: str | None = None, source_bytes: bytes | None = None,
             allow_v1: bool = False, *, project: Path | None = None, check_code: bool = True,
             audit: str | None = None, reviewers: dict | None = None,
             source_path: Path | None = None, historical: bool = False) -> list[str]:
    errors = []
    visible = outside_fences(text)
    headings = re.findall(r"^## First-draft reader checkpoint[ \t]*$", visible, re.M)
    if len(headings) != 1:
        return ["expected exactly one First-draft reader checkpoint section"]
    match = re.search(r"^## First-draft reader checkpoint\s*$\n(.*?)(?=^##\s|\Z)", visible, re.M | re.S)
    if not match:
        return ["missing First-draft reader checkpoint section"]
    section = match.group(1)
    if not historical:
        try:
            numerical.declaration(text, project.name if project else "")
        except ValueError as exc:
            errors.append(str(exc))
    brief_hashes = re.findall(r"^- Brief SHA-256:[ \t]*(.*?)[ \t]*$", section, re.M)
    canonical = text[:match.start()] + text[match.end():]
    if len(brief_hashes) != 1 or not re.fullmatch(r"[0-9a-f]{64}", brief_hashes[0]):
        errors.append("expected one Brief SHA-256")
    elif hashlib.sha256(canonical.encode("utf-8")).hexdigest() != brief_hashes[0]:
        errors.append("Brief SHA-256 does not match substantive brief")
    revisions = re.findall(r"^- Source revision:\s*(.*?)\s*$", section, re.M)
    if len(revisions) != 1 or not re.fullmatch(r"[0-9a-f]{7,64}", revisions[0]):
        errors.append("expected one commit-like Source revision")
    elif expected_revision and revisions[0] != expected_revision:
        errors.append("Source revision does not match expected revision")
    hashes = re.findall(r"^- Source SHA-256:[ \t]*(.*?)[ \t]*$", section, re.M)
    if len(hashes) != 1 or not re.fullmatch(r"[0-9a-f]{64}", hashes[0]):
        errors.append("expected one Source SHA-256")
    elif source_bytes is not None and hashlib.sha256(source_bytes).hexdigest() != hashes[0]:
        errors.append("Source SHA-256 does not match actual source bytes")
    versions = re.findall(r"^- Checkpoint schema:[ \t]*(.*?)[ \t]*$", section, re.M)
    if versions != ["2"]:
        if not (allow_v1 and not versions):
            errors.append("checkpoint schema 2 required")
    else:
        subchecks = {}
        subcheck_lines = re.findall(r"^[ \t]*(?:[-*+]|\d+[.)])[ \t]+Subcheck\b[^\n]*$", section, re.M | re.I)
        parsed = re.findall(r"^- Subcheck ([a-z-]+):[ \t]*([^|\n]*)\|([^\n]*)$", section, re.M)
        if len(parsed) != len(subcheck_lines):
            errors.append("malformed subcheck record")
        for name, status, evidence in parsed:
            if name in subchecks:
                errors.append(f"duplicate subcheck: {name}")
            subchecks[name] = (status.strip(), evidence.strip())
        expected = {name for names in SUBCHECKS.values() for name in names}
        for name in sorted(expected | subchecks.keys()):
            if name not in expected:
                errors.append(f"unknown subcheck: {name}")
            elif name not in subchecks:
                errors.append(f"missing subcheck: {name}")
            else:
                status, evidence = subchecks[name]
                if status not in {"checked", "not-applicable"}:
                    errors.append(f"{name}: status must be checked or not-applicable")
                if not meaningful(evidence):
                    errors.append(f"{name}: evidence or rationale required")
        if source_bytes is not None and check_code:
            try:
                incomplete = code.check(section, subchecks, source_bytes, project, audit=audit,
                                        reviewers=reviewers, brief=text, source_path=source_path)
                if incomplete:
                    from primer_audit import checklist_findings
                    errors.extend(checklist_findings(audit, code_open=True))
            except (ValueError, OSError, subprocess.CalledProcessError) as exc:
                errors.append(f"M2: {exc}")
    lines = [line.strip() for line in section.splitlines() if line.strip().startswith("|")]
    if len(lines) < 2 or [x.strip().lower() for x in lines[0].strip('|').split('|')] != ['category', 'status', 'evidence or rationale']:
        return errors + ["expected checkpoint table: category | status | evidence or rationale"]
    if not re.fullmatch(r"\|\s*:?-+:?\s*\|\s*:?-+:?\s*\|\s*:?-+:?\s*\|", lines[1]):
        return errors + ["malformed table separator"]
    seen = set()
    for line in lines[2:]:
        cells = [x.strip() for x in line.strip('|').split('|')]
        if len(cells) != 3:
            errors.append("malformed checkpoint row")
            continue
        category, status, evidence = cells
        if category not in CATEGORIES:
            errors.append(f"unknown category: {category}")
        elif category in seen:
            errors.append(f"duplicate category: {category}")
        seen.add(category)
        if status not in {"checked", "not-applicable"}:
            errors.append(f"{category}: status must be checked or not-applicable")
        if versions == ["2"] and status == "not-applicable" and category in SUBCHECKS:
            if any(subchecks.get(name, (None,))[0] == "checked" for name in SUBCHECKS[category]):
                errors.append(f"{category}: not-applicable conflicts with checked subcheck")
        if not meaningful(evidence):
            errors.append(f"{category}: evidence or rationale required")
    for category in sorted(CATEGORIES - seen):
        errors.append(f"missing category: {category}")
    return errors


def check_source_path(text: str, relative: str) -> None:
    section = re.search(r"^## First-draft reader checkpoint[ \t]*$\n(.*?)(?=^##\s|\Z)", outside_fences(text), re.M | re.S)
    paths = re.findall(r"^- Source path:[ \t]*(.*?)[ \t]*$", section.group(1), re.M) if section else []
    if paths != [relative]:
        raise ValueError("recorded source path does not match repository source")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    parser.add_argument("--source-revision", required=True)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--audit-legacy-registry", type=Path)
    args = parser.parse_args()
    try:
        text = args.brief.read_text(encoding="utf-8")
        source = args.source.resolve()
        brief = args.brief.resolve()
        root = Path(subprocess.check_output(["git", "-C", str(brief.parent), "rev-parse", "--show-toplevel"], text=True).strip()).resolve()
        relative = source.relative_to(root).as_posix()
        historical = False
        audit = brief.with_name(brief.name.removesuffix(".brief.md") + ".audit.md")
        if brief.parent.parent == root and audit.is_file():
            historical = code.historical_pair(brief, audit)
        if args.audit_legacy_registry:
            registry = json.loads(args.audit_legacy_registry.read_text(encoding="utf-8"))
            if registry != LEGACY_BASELINE:
                raise ValueError("legacy registry differs from fixed historical baseline")
            key = brief.relative_to(root).as_posix()
            if approved_legacy(key, brief.read_bytes(), source.read_bytes()):
                if brief.parent.name in numerical.REQUIRED_LANGUAGES and not historical:
                    numerical.declaration(text, brief.parent.name)
                code.scripts(brief.parent, code.BASELINE)
                print("primer draft checkpoint: exact legacy baseline (checkpoint not assessed)")
                return 0
        if historical:
            code.scripts(brief.parent, code.BASELINE)
            print("primer draft checkpoint: exact historical pair (M2 not assessed)")
        justfile = brief.parent / "Justfile"
        configured = re.findall(r'^SOURCE_MD[ \t]*:=[ \t]*"([^"\n]+)"', justfile.read_text(encoding="utf-8"), re.M)
        if not brief.name.endswith(".brief.md") or len(configured) != 1 or source != (brief.parent / configured[0]).resolve():
            raise ValueError("source must be the brief's corresponding primer source")
        check_source_path(text, relative)
        data = source.read_bytes()
        subprocess.run(["git", "-C", str(root), "ls-files", "--error-unmatch", "--", relative], check=True, capture_output=True)
        if not re.fullmatch(r"[0-9a-f]{7,64}", args.source_revision):
            raise ValueError("source revision must be a commit ID")
        kind = subprocess.check_output(["git", "-C", str(root), "cat-file", "-t", args.source_revision], text=True, stderr=subprocess.PIPE).strip()
        if kind != "commit":
            raise ValueError("source revision must identify a commit")
        committed = subprocess.check_output(["git", "-C", str(root), "show", f"{args.source_revision}:{relative}"], stderr=subprocess.PIPE)
        allow_v1 = approved_v1(brief.relative_to(root).as_posix(), brief.read_bytes(), data)
        errors = validate(text, args.source_revision, data, allow_v1=allow_v1,
                          project=brief.parent, source_path=source, check_code=not historical,
                          historical=historical)
        if data != committed:
            errors.append("source bytes differ from declared commit")
    except (ValueError, subprocess.CalledProcessError) as exc:
        errors = [str(exc)]
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        errors = [str(exc)]
    for error in errors:
        print(f"primer draft checkpoint: {error}")
    if not errors:
        print("primer draft checkpoint: record complete (content not verified)")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
