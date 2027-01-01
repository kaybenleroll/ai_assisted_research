#!/usr/bin/env python3
"""Generate README tables and the interactive primer catalogue from the registry."""

from __future__ import annotations

import argparse
import calendar
from dataclasses import dataclass
from datetime import date
import difflib
from html import escape
from pathlib import Path
import re
from string import Template
import sys
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
CATALOGUE = ROOT / "catalogue.html"
CATALOGUE_TEMPLATE = ROOT / "maintenance/build/catalogue_template.html"
AGENTS = "AI Agents and Coding Tools"
ML = "Machine Learning and AI Systems"
MATHS = "Mathematics, Statistics and Engineering"
ACTUARIAL = "Accounting and Actuarial Science"
PROGRAMMING = "Programming and Developer Tools"
SOCIETY = "Society and Institutions"
SILO = "Silo RPG Materials"
CATEGORIES = (AGENTS, ML, MATHS, ACTUARIAL, PROGRAMMING, SOCIETY, SILO)



@dataclass(frozen=True)
class Document:
    title: str
    category: str
    description: str
    html: str
    pdf: str | None
    justfile: str
    date_variable: str = "DATE"
    catalogue_title: str | None = None
    # Higher values break ties when several documents share a review date.
    recent_priority: int = 0
    # Additional subject and its task-specific description.
    secondary: tuple[tuple[str, str], ...] = ()

    def memberships(self) -> tuple[str, ...]:
        return (self.category, *(category for category, _ in self.secondary))


# Edit document entries here, then run `just readme` and `just readme-check`.
# Registry order is catalogue order. The recent block is sorted by review date.
DOCUMENTS = (
    Document("Building Autonomous AI Agents", AGENTS, "Comprehensive guide to designing and implementing agentic AI systems. Companion: [Agent Architecture Quick Reference](primer_building_ai_agents/primer_agent_quick_reference.html)", "primer_building_ai_agents/primer_ai_agents_comprehensive.html", "primer_building_ai_agents/primer_ai_agents_comprehensive.pdf", "primer_building_ai_agents/Justfile"),
    Document("Claude Code Alternatives", AGENTS, "Survey of AI coding agents, October 2026 refresh", "primer_claude_code_alternative/primer-claude-code-alternatives.html", "primer_claude_code_alternative/primer-claude-code-alternatives.pdf", "primer_claude_code_alternative/Justfile"),
    Document("Codex for Claude Code Users", AGENTS, "Practical guide to running Codex alongside Claude Code in one repository", "primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.html", "primer_codex_for_claude_code_users/primer-codex-for-claude-code-users.pdf", "primer_codex_for_claude_code_users/Justfile"),
    Document("The Evaluation Loop", ML, "Turning subjective AI task quality into numeric evals: verifiable rewards, RLHF/DSPy, and Goodhart failure modes", "primer_evaluation_loop/primer_evaluation_loop.html", "primer_evaluation_loop/primer_evaluation_loop.pdf", "primer_evaluation_loop/Justfile", secondary=((AGENTS, "Design and assess evaluations for agent tasks, rewards, and failure modes."),)),
    Document("Information Retrieval, Embeddings, and Retrieval-Augmented Generation", ML, "Retrieval pipelines, lexical and dense search, embeddings, RAG evaluation, provenance, freshness, and production boundaries. Related: [Knowledge Graphs](primer_knowledge_graph/primer_knowledge_graph.html)", "primer_retrieval_rag/primer_retrieval_rag.html", "primer_retrieval_rag/primer_retrieval_rag.pdf", "primer_retrieval_rag/Justfile", secondary=((PROGRAMMING, "Implement retrieval and RAG pipelines, including evaluation, provenance, and freshness. Related: [Knowledge Graphs](primer_knowledge_graph/primer_knowledge_graph.html)"),)),
    Document("Hermes Agent Server", AGENTS, "Guide to the Hermes Server framework", "primer_hermes_server/primer_hermes_server.html", "primer_hermes_server/primer_hermes_server.pdf", "primer_hermes_server/Justfile"),
    Document("OpenClaw", AGENTS, "Podman-first guide to the OpenClaw framework", "primer_openclaw/primer_openclaw.html", "primer_openclaw/primer_openclaw.pdf", "primer_openclaw/Justfile"),
    Document("Pi Coding Agent", AGENTS, "Practical primer on Pi’s architecture, local and hosted models, web research, extensions, and coding-agent comparisons", "primer_pi_coding_agent/primer_pi_coding_agent.html", "primer_pi_coding_agent/primer_pi_coding_agent.pdf", "primer_pi_coding_agent/Justfile"),
    Document("Running LLMs Locally", ML, "Landscape of options for running language models on local hardware", "primer_research_local_llms/primer-running-llms-locally.html", "primer_research_local_llms/primer-running-llms-locally.pdf", "primer_research_local_llms/Justfile", secondary=((PROGRAMMING, "Choose and deploy language models on local hardware."),)),
    Document("Containerisation", PROGRAMMING, "Container fundamentals and the OCI spec, Docker's daemon architecture versus Podman's daemonless model, and how Kubernetes orchestrates it all", "primer_containerization/primer_containerization.html", "primer_containerization/primer_containerization.pdf", "primer_containerization/Justfile", catalogue_title="Containerisation: Docker, Podman, and How Kubernetes Fits In"),
    Document("Linux, Git, and Reproducible Developer Workflows", PROGRAMMING, "Processes, shell execution, Git history and recovery, reproducible environments, CI, and artefact validation", "primer_linux_git_workflows/primer_linux_git_workflows.html", "primer_linux_git_workflows/primer_linux_git_workflows.pdf", "primer_linux_git_workflows/Justfile"),
    Document("Oh My Zsh", PROGRAMMING, "ZSH fundamentals, Oh My Zsh architecture, deep plugin coverage, themes, advanced features, and a personalised setup audit", "primer_ohmyzsh/primer_ohmyzsh.html", "primer_ohmyzsh/primer_ohmyzsh.pdf", "primer_ohmyzsh/Justfile", catalogue_title="Oh My Zsh: A Practical Guide"),
    Document("Python for Expert R Users", PROGRAMMING, "Comprehensive migration guide for experienced tidyverse, purrr, and furrr users, with deep ggplot2 replacement strategy", "primer_python_for_r_users/primer_python_for_r_users.html", "primer_python_for_r_users/primer_python_for_r_users.pdf", "primer_python_for_r_users/Justfile"),
    Document("Catastrophe ELT Workbook", ACTUARIAL, "*Quarto workbook, executable.* Catastrophe event-loss-table modelling — building and validating an ELT pipeline in R and Python. Companions: [Quickstart](workbook_catmodel_elt_documents/outputs/workbook_quickstart.html) · [Executable Index](workbook_catmodel_elt_documents/outputs/workbook_executable_index.html)", "workbook_catmodel_elt_documents/outputs/workbook_elt.html", None, "workbook_catmodel_elt_documents/Justfile"),
    Document("Deep Learning and Generative AI", ML, "Neural networks, transformers, LLMs, and generative AI — architecture, training, and practical use", "primer_deep_learning/primer_deep_learning.html", "primer_deep_learning/primer_deep_learning.pdf", "primer_deep_learning/Justfile"),
    Document("Digital Signal Processing", MATHS, "Sampling, Fourier analysis, filtering, spectral estimation, multirate systems, and practical DSP workflows", "primer_digital_signal_processing/primer_digital_signal_processing.html", "primer_digital_signal_processing/primer_digital_signal_processing.pdf", "primer_digital_signal_processing/Justfile"),
    Document("Complex Analysis", MATHS, "Holomorphic functions, contour integration, residues, conformal maps, harmonic functions, applications, and computation", "primer_complex_analysis/primer_complex_analysis.html", "primer_complex_analysis/primer_complex_analysis.pdf", "primer_complex_analysis/Justfile"),
    Document("Numerical Analysis", MATHS, "Floating-point arithmetic, linear algebra, root finding, ODEs, optimisation, eigenvalues, AD, and regularisation", "primer_numerical_analysis/primer_numerical_analysis.html", "primer_numerical_analysis/primer_numerical_analysis.pdf", "primer_numerical_analysis/Justfile"),
    Document("Fluid Mechanics", MATHS, "Continuum models, conservation laws, viscous and compressible flow, introductory CFD, and verified computational examples", "primer_fluid_mechanics/primer_fluid_mechanics.html", "primer_fluid_mechanics/primer_fluid_mechanics.pdf", "primer_fluid_mechanics/Justfile"),
    Document("Spectral Graph Theory: Connectivity, Diffusion, and Computation", MATHS, "Spectral graph theory, connectivity, diffusion, and computation", "primer_spectral_graph_theory/primer_spectral_graph_theory.html", "primer_spectral_graph_theory/primer_spectral_graph_theory.pdf", "primer_spectral_graph_theory/Justfile"),
    Document("Information Theory", MATHS, "Surprise, entropy, compression, mutual information, noisy channels, capacity, error correction, and rate–distortion", "primer_information_theory/primer_information_theory.html", "primer_information_theory/primer_information_theory.pdf", "primer_information_theory/Justfile", recent_priority=100),
    Document("Accounting", ACTUARIAL, "Financial statements, double entry, management decisions, reporting frameworks and company accounts through worked cases", "primer_accounting/primer_accounting.html", "primer_accounting/primer_accounting.pdf", "primer_accounting/Justfile"),
    Document("General Insurance Actuarial Practice", ACTUARIAL, "Insurance pricing, unpaid claims, catastrophe risk, reinsurance and portfolio decisions through a synthetic case", "primer_actuarial_general_insurance/primer_actuarial_general_insurance.html", "primer_actuarial_general_insurance/primer_actuarial_general_insurance.pdf", "primer_actuarial_general_insurance/Justfile"),
    Document("Actuarial Health Insurance: A Practical Primer", ACTUARIAL, "Medical insurance pricing, claims liabilities and monitoring, with income protection, critical illness and long-term care", "primer_actuarial_health_insurance/primer_actuarial_health_insurance.html", "primer_actuarial_health_insurance/primer_actuarial_health_insurance.pdf", "primer_actuarial_health_insurance/Justfile"),
    Document("An Actuarial Primer on Life Insurance", ACTUARIAL, "Life insurance products, pricing, valuation, experience and risk through practical actuarial cases", "primer_actuarial_life_insurance/primer_actuarial_life_insurance.html", "primer_actuarial_life_insurance/primer_actuarial_life_insurance.pdf", "primer_actuarial_life_insurance/Justfile"),
    Document("Generalised Linear Models: How the Pieces Fit Together", MATHS, "GLM logic, inference, ecological models, and model extensions", "primer_glm/primer_glm.html", "primer_glm/primer_glm.pdf", "primer_glm/Justfile"),
    Document("Building Knowledge Graphs: From Sources to Verifiable Queries", PROGRAMMING, "Knowledge-graph construction from source records through modelling, evidence-backed queries, validation, and repeatable releases", "primer_knowledge_graph/primer_knowledge_graph.html", "primer_knowledge_graph/primer_knowledge_graph.pdf", "primer_knowledge_graph/Justfile", secondary=((ML, "Build knowledge graphs and evidence-backed queries from source records."),)),
    Document("Comparative Religion", SOCIETY, "Scripture, doctrine, community structure, liturgy, and internal diversity across Judaism, Christianity, Islam, Hinduism, Sikhism, Buddhism, and Shinto", "primer_comparative_religion/primer-comparative-religion.html", "primer_comparative_religion/primer-comparative-religion.pdf", "primer_comparative_religion/Justfile"),
    Document("European Electoral Systems", SOCIETY, "Practical primer on electoral systems across European democracies", "primer_political_systems/primer-european-electoral-systems.html", "primer_political_systems/primer-european-electoral-systems.pdf", "primer_political_systems/Justfile"),
    Document("Military Organisation, Ranks, and Doctrine", SOCIETY, "How armies are structured from fire team to army group, how ranks map to command levels, and naval/air force equivalents", "primer_military_structure/primer_military_structure.html", "primer_military_structure/primer_military_structure.pdf", "primer_military_structure/Justfile"),
    Document("Optimisation for Machine Learning", ML, "Objective formulation, gradients, convexity, numerical methods, neural-network training, and optimisation diagnostics", "primer_ml_optimisation/primer_ml_optimisation.html", "primer_ml_optimisation/primer_ml_optimisation.pdf", "primer_ml_optimisation/Justfile", secondary=((MATHS, "Apply gradients, convexity, and numerical methods to optimisation problems."),)),
    Document("Document Index", SILO, "Navigation map for all Silo RPG source documents", "gaming_silo_rpg/gaming_silo_index.html", "gaming_silo_rpg/gaming_silo_index.pdf", "gaming_silo_rpg/Justfile"),
    Document("Reference-Sheet Index", SILO, "GM routing map for the four compact Silo reference sheets", "gaming_silo_rpg/gaming_reference_silo_index.html", "gaming_silo_rpg/gaming_reference_silo_index.pdf", "gaming_silo_rpg/Justfile", "REF_INDEX_DATE"),
    Document("Player Reference Sheet", SILO, "Player-safe reminders for sectors, roles, everyday life, and party bonds", "gaming_silo_rpg/gaming_reference_silo_player.html", "gaming_silo_rpg/gaming_reference_silo_player.pdf", "gaming_silo_rpg/Justfile", "REF_PLAYER_DATE"),
    Document("GM Reference Sheet", SILO, "GM travel, security, pressure, faction, and daily-life tools", "gaming_silo_rpg/gaming_reference_silo_gm.html", "gaming_silo_rpg/gaming_reference_silo_gm.pdf", "gaming_silo_rpg/Justfile", "REF_GM_DATE"),
    Document("Campaign Reference Sheet", SILO, "Party bonds and quick kits for all ten starter campaigns", "gaming_silo_rpg/gaming_reference_silo_campaign.html", "gaming_silo_rpg/gaming_reference_silo_campaign.pdf", "gaming_silo_rpg/Justfile", "REF_CAMPAIGN_DATE"),
    Document("Comprehensive World Bible", SILO, "Full world reference — history, factions, technology, and geography", "gaming_silo_rpg/gaming_silo_comprehensive_bible.html", "gaming_silo_rpg/gaming_silo_comprehensive_bible.pdf", "gaming_silo_rpg/Justfile", "BIBLE_DATE"),
    Document("Game Master's Secrets", SILO, "GM-only lore, hidden mechanics, and macro-level world state", "gaming_silo_rpg/gaming_silo_gm_secrets.html", "gaming_silo_rpg/gaming_silo_gm_secrets.pdf", "gaming_silo_rpg/Justfile", "GM_DATE"),
    Document("Player's Survival Guide", SILO, "Player-facing rules, setting knowledge, and character options", "gaming_silo_rpg/gaming_silo_player_guide.html", "gaming_silo_rpg/gaming_silo_player_guide.pdf", "gaming_silo_rpg/Justfile", "PLAYER_DATE"),
    Document("Starter Campaigns", SILO, "Introductory campaign scenarios and player archetypes", "gaming_silo_rpg/gaming_silo_starter_campaign.html", "gaming_silo_rpg/gaming_silo_starter_campaign.pdf", "gaming_silo_rpg/Justfile", "CAMPAIGN_DATE"),
)


def checked_path(path: str) -> Path:
    if not isinstance(path, str) or not path or Path(path).is_absolute():
        raise ValueError(f"Registry path must be repository-relative: {path!r}")
    resolved = ROOT / path
    if not resolved.resolve().is_relative_to(ROOT.resolve()):
        raise ValueError(f"Registry path escapes repository: {path!r}")
    if not resolved.is_file() or resolved.is_symlink():
        raise ValueError(f"Registry path does not exist: {path}")
    return resolved


def review_date(document: Document) -> tuple[date, str]:
    justfile = checked_path(document.justfile)
    match = re.search(
        rf'^\s*{re.escape(document.date_variable)}\s*:=\s*"([^"]+)"\s*$',
        justfile.read_text(encoding="utf-8"), re.MULTILINE,
    )
    if not match:
        raise ValueError(f"Missing {document.date_variable} in {document.justfile}")
    value = match.group(1)
    parts = value.split()
    months = {name: index for index, name in enumerate(calendar.month_name) if name}
    try:
        if (len(parts) == 3 and parts[0].isdigit() and parts[1] in months
                and re.fullmatch(r"\d{4}", parts[2])):
            parsed = date(int(parts[2]), months[parts[1]], int(parts[0]))
            return parsed, parsed.isoformat()
        if len(parts) == 2 and parts[0] in months and re.fullmatch(r"\d{4}", parts[1]):
            parsed = date(int(parts[1]), months[parts[0]], 1)
            return parsed, parsed.strftime("%Y-%m")
    except ValueError:
        pass
    raise ValueError(f"Unparsable {document.date_variable} in {document.justfile}: {value!r}")


def link(document: Document, catalogue: bool = False) -> str:
    title = document.catalogue_title if catalogue and document.catalogue_title else document.title
    links = f"[{title}]({document.html})"
    if document.pdf:
        links += f" · [PDF]({document.pdf})"
    return links


def markers(name: str) -> tuple[str, str]:
    key = name.upper()
    return f"<!-- BEGIN {key} -->", f"<!-- END {key} -->"


def subject_names(document: Document) -> str:
    return " · ".join(document.memberships())


def subject_description(document: Document, category: str) -> str:
    return next((description for subject, description in document.secondary if subject == category), document.description)


def generate_recent(dates: dict[Document, tuple[date, str]]) -> str:
    begin, end = markers("RECENTLY UPDATED")
    ranked = sorted(
        DOCUMENTS,
        key=lambda doc: (-dates[doc][0].toordinal(), -doc.recent_priority, doc.title.casefold()),
    )[:5]
    lines = [
        begin, "## Recently Updated", "",
        "These are the five most recently reviewed primary documents across the catalogue. Dates are each document's last-reviewed `DATE` from its Justfile.",
        "", "| Document | Categories | Last reviewed |", "|----------|----------|---------------|",
    ]
    lines.extend(f"| {link(doc)} | {subject_names(doc)} | {dates[doc][1]} |" for doc in ranked)
    return "\n".join([*lines, "", end])


def generate_category(category: str, dates: dict[Document, tuple[date, str]]) -> str:
    lines = ["| Document | Last reviewed | Description |", "|----------|---------------|-------------|"]
    lines.extend(
        f"| {link(doc, catalogue=True)} | {dates[doc][1]} | {subject_description(doc, category)} |"
        for doc in DOCUMENTS if category in doc.memberships()
    )
    return "\n".join(lines)


def primers() -> list[Document]:
    """Return the primary primer entries, alphabetised by their catalogue title."""
    return sorted(
        (doc for doc in DOCUMENTS if Path(doc.justfile).parent.name.startswith("primer_")),
        key=lambda doc: (doc.catalogue_title or doc.title).casefold(),
    )


def generate_primer_table(dates: dict[Document, tuple[date, str]]) -> str:
    begin, end = markers("PRIMER CATALOGUE")
    lines = [
        begin, "## All Primers", "",
        "[Search, filter and sort all primers](https://kaybenleroll.github.io/ai_assisted_research/catalogue.html) on GitHub Pages. "
        "For offline use, open `catalogue.html` from a local checkout.",
        "", "| Primer | Categories | Last reviewed |", "|--------|----------|---------------|",
    ]
    lines.extend(f"| {link(doc, catalogue=True)} | {subject_names(doc)} | {dates[doc][1]} |" for doc in primers())
    return "\n".join([*lines, "", end])


def html_href(path: str) -> str:
    # The explicit relative prefix also prevents a colon in a file name becoming a URL scheme.
    return escape("./" + quote(path))


def html_description(description: str) -> str:
    """Render validated local links and escape all other text."""
    pieces = []
    position = 0
    for match in re.finditer(r"\[([^\]\n]+)\]\(([^)\n]+)\)", description):
        pieces.append(escape(description[position:match.start()]))
        checked_path(match.group(2))
        pieces.append(f'<a href="{html_href(match.group(2))}">{escape(match.group(1))}</a>')
        position = match.end()
    pieces.append(escape(description[position:]))
    return "".join(pieces)


def generate_catalogue(dates: dict[Document, tuple[date, str]]) -> str:
    documents = primers()
    categories = [category for category in CATEGORIES if any(category in doc.memberships() for doc in documents)]
    options = "\n".join(f'          <option value="{escape(category)}">{escape(category)}</option>' for category in categories)
    rows = []
    for doc in documents:
        title = escape(doc.catalogue_title or doc.title)
        link_html = f'<a href="{html_href(doc.html)}">{title}</a>'
        if doc.pdf:
            link_html += f' <a class="pdf" href="{html_href(doc.pdf)}" aria-label="PDF of {title}">PDF</a>'
        reviewed = dates[doc][1]
        membership_data = escape(" | ".join(doc.memberships()))
        rows.append(
            f'        <tr><th scope="row" data-sort="{title}">{link_html}</th>'
            f'<td data-categories="{membership_data}">{escape(subject_names(doc))}</td>'
            f'<td class="date" data-sort="{dates[doc][0].isoformat()}"><time datetime="{reviewed}">{reviewed}</time></td>'
            f'<td>{html_description(doc.description)}</td></tr>'
        )
    return Template(CATALOGUE_TEMPLATE.read_text(encoding="utf-8")).substitute(
        options=options, rows="\n".join(rows), count=len(documents),
    )


def replace_marked(text: str, name: str, replacement: str) -> str:
    begin, end = markers(name)
    if text.count(begin) != 1 or text.count(end) != 1 or text.index(begin) > text.index(end):
        raise ValueError(f"Expected one pair of README markers for {name}")
    pattern = re.compile(re.escape(begin) + r".*?" + re.escape(end), re.DOTALL)
    return pattern.sub(lambda _match: replacement, text, count=1)


def validate_primer_registry() -> None:
    """Reject new primer projects that are absent from the README registry."""
    registered = {Path(document.justfile).parent for document in DOCUMENTS}
    discovered = {
        path.parent.relative_to(ROOT)
        for path in ROOT.glob("primer_*/Justfile")
    }
    missing = sorted(discovered - registered)
    if missing:
        paths = ", ".join(str(path) for path in missing)
        raise ValueError(
            "Unregistered primer project(s): "
            f"{paths}. Add each project to DOCUMENTS in "
            "maintenance/scripts/update_readme_recent.py."
        )


def validate_document_registry() -> None:
    """Reject ambiguous or unrenderable catalogue entries."""
    if not DOCUMENTS:
        raise ValueError("Document registry must not be empty")

    fields = {
        "title": [document.title.casefold() for document in DOCUMENTS],
        "catalogue title": [(document.catalogue_title or document.title).casefold() for document in DOCUMENTS],
        "justfile/date variable": [
            (document.justfile, document.date_variable) for document in DOCUMENTS
        ],
        "html": [document.html for document in DOCUMENTS],
        "pdf": [document.pdf for document in DOCUMENTS if document.pdf],
    }
    for field, values in fields.items():
        duplicates = sorted({value for value in values if values.count(value) > 1})
        if duplicates:
            formatted = ", ".join(str(value) for value in duplicates)
            raise ValueError(f"Duplicate registry {field}: {formatted}")

    for document in DOCUMENTS:
        memberships = document.memberships()
        if len(set(memberships)) != len(memberships):
            raise ValueError(f"Duplicate category for {document.title}")
        if any(category not in CATEGORIES for category in memberships):
            raise ValueError(f"Unknown category for {document.title}")
        if any(not description.strip() for _, description in document.secondary):
            raise ValueError(f"Empty secondary description for {document.title}")
        if any("|" in value for value in (document.title, document.catalogue_title or "", document.description, *(description for _, description in document.secondary))):
            raise ValueError(
                f"README table fields must not contain an unescaped pipe: {document.title}"
            )
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", document.date_variable):
            raise ValueError(f"Invalid date variable for {document.title}: {document.date_variable}")
        for description in (document.description, *(description for _, description in document.secondary)):
            for path in re.findall(r"\[[^\]\n]+\]\(([^)\n]+)\)", description):
                checked_path(path)
        checked_path(document.justfile)
        checked_path(document.html)
        if document.pdf:
            checked_path(document.pdf)


def registry_dates() -> dict[Document, tuple[date, str]]:
    validate_document_registry()
    validate_primer_registry()
    dates = {}
    for document in DOCUMENTS:
        if document.category not in CATEGORIES:
            raise ValueError(f"Unknown category for {document.title}: {document.category}")
        dates[document] = review_date(document)
    return dates


def generate(current: str, dates: dict[Document, tuple[date, str]]) -> str:
    updated = replace_marked(current, "RECENTLY UPDATED", generate_recent(dates))
    for category in CATEGORIES:
        replacement = generate_category(category, dates)
        heading = rf"(?m)^(## {re.escape(category)}\n\n)(\| Document \|[^\n]*\n\|[-| ]+\n(?:\|[^\n]*\n?)+)"
        matches = list(re.finditer(heading, updated))
        if len(matches) != 1:
            raise ValueError(f"Expected one README table for {category}")
        match = matches[0]
        updated = updated[:match.start(2)] + replacement + "\n" + updated[match.end(2):]
    return replace_marked(updated, "PRIMER CATALOGUE", generate_primer_table(dates))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="exit 1 and show a diff if generated files are out of date")
    args = parser.parse_args()
    try:
        dates = registry_dates()
        current_readme = README.read_text(encoding="utf-8")
        outputs = {
            README: (current_readme, generate(current_readme, dates)),
            CATALOGUE: (CATALOGUE.read_text(encoding="utf-8") if CATALOGUE.exists() else None,
                        generate_catalogue(dates)),
        }
        stale = False
        for path, (current, updated) in outputs.items():
            if current == updated:
                print(f"{path.name} is up to date")
                continue
            stale = True
            if args.check:
                sys.stdout.writelines(difflib.unified_diff(
                    (current or "").splitlines(keepends=True), updated.splitlines(keepends=True),
                    fromfile=path.name if current is not None else "/dev/null",
                    tofile=f"generated {path.name}",
                ))
            else:
                path.write_text(updated, encoding="utf-8")
                print(f"Updated {path.name}")
        return int(args.check and stale)
    except (OSError, ValueError, KeyError) as exc:
        print(f"Catalogue generation failed: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
