#!/usr/bin/env python3
"""
Bibliography Generator for theory-of-algorithms.
Deterministically renders docs/bibliography.md from data/references.json.
"""

from datetime import datetime
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
REFS_PATH = ROOT / "data" / "references.json"
BIB_PATH = ROOT / "docs" / "bibliography.md"

STAGES = [
    ("00-prerequisites", "Stage 00: Discrete Mathematics, Data Structures & Prerequisites"),
    ("01-core-tda", "Stage 01: Core Algorithmic Paradigms (TDA Canon)"),
    ("02-advanced-tda", "Stage 02: Advanced Algorithmic Paradigms"),
    ("03-beyond-tda", "Stage 03: Beyond TDA (Interdisciplinary TCS)"),
    ("04-research-frontier", "Stage 04: Research Frontier & PhD Breakthroughs (2020–2026)"),
]


def format_authors_short(authors: list[str]) -> str:
    if not authors:
        return ""
    if len(authors) <= 2:
        return ", ".join(authors)
    return f"{authors[0]} et al."


def format_cutoff_date(refs: list[dict]) -> str:
    dates = [str(r.get("verification_date", "")).strip() for r in refs if r.get("verification_date")]
    if not dates:
        return "November 26, 2026"
    latest = max(dates)
    try:
        dt = datetime.strptime(latest, "%Y-%m-%d")
        return dt.strftime("%B %d, %Y").replace(" 0", " ")
    except ValueError:
        return latest


def build_bibliography_markdown(refs: list[dict]) -> str:
    total_refs = len(refs)
    doi_count = sum(1 for r in refs if r.get("doi"))
    arxiv_count = sum(1 for r in refs if r.get("arxiv"))
    cutoff_human = format_cutoff_date(refs)

    lines: list[str] = []
    lines.append("# Master Bibliography: Theoretical Computer Science (`docs/bibliography.md`)\n")
    lines.append("**Repository**: `theory-of-algorithms`  ")
    lines.append(f"**Scope**: {total_refs} Primary Research Papers and Canonical Textbooks Across Stages 00–04 ({doi_count} DOIs, {arxiv_count} arXiv)  ")
    lines.append("**Synchronized With**: [`data/references.json`](../data/references.json), [`data/timeline.json`](../data/timeline.json), [`research-ledger/ledger.md`](../research-ledger/ledger.md), [`04-research-frontier/research-papers/`](../04-research-frontier/research-papers/), and [`04-research-frontier/research-areas/`](../04-research-frontier/research-areas/)  ")
    lines.append(f"**Verification Cutoff Date**: {cutoff_human}  \n")
    lines.append("---\n")
    lines.append("## 1. Overview and Bibliographic Standards\n")
    lines.append(
        f"This master bibliography catalogues **{total_refs} authoritative works** in theoretical computer science, "
        f"spanning classical mathematical foundations from antiquity (c. 300 BCE) and 1936 through {cutoff_human}. "
        "Every entry is cross-referenced in [`data/references.json`](../data/references.json), [`research-ledger/ledger.md`](../research-ledger/ledger.md), "
        "and [`data/timeline.json`](../data/timeline.json), adhering to four strict scientific verification standards:\n"
    )
    lines.append("1. **Verifiable Venues & Identifiers**: Every record carries verified publication venues, active DOIs (or explicit `null` when unregistered), verified arXiv identifiers, and canonical `https://` URLs.")
    lines.append(f"2. **Strict Cutoff & Epistemic Compliance**: All works reflect verified peer-reviewed proceedings, archival journals, textbooks, monographs, or preprints as of {cutoff_human}, with explicit `classification` and `epistemicStatus`.")
    lines.append("3. **Stage-Wise Organization**: References are structured chronologically and conceptually by repository stage, linking foundational textbooks directly to modern breakthroughs.")
    lines.append("4. **Bidirectional Repository Links**: Every record links to an existing module, monograph, or research dossier on disk.\n")
    lines.append("---\n")
    lines.append("## 2. Bibliographic Index by Stage\n")

    stage_groups: dict[str, list[dict]] = {}
    for s_key, _ in STAGES:
        group = [r for r in refs if r.get("stage") == s_key]
        group.sort(key=lambda r: (r.get("year") or 0, r.get("id", "")))
        stage_groups[s_key] = group

    idx = 1
    for s_key, s_title in STAGES:
        group = stage_groups[s_key]
        lines.append(f"### {s_title} ({len(group)} Works)\n")
        lines.append("| # | Citation Key | Title | Authors | Year | Venue / Publisher | Type | Classification | Epistemic Status | Area |")
        lines.append("| :-: | :--- | :--- | :--- | :-: | :--- | :-: | :--- | :--- | :--- |")
        for r in group:
            authors_display = format_authors_short(r.get("authors", []))
            t_short = r.get("type", "paper")
            cls = r.get("classification", "")
            ep = r.get("epistemicStatus", "")
            area = r.get("area", r.get("category", ""))
            title_link = f"**[{r['title']}](#{r['id']})**"
            cite_key = f"`[{r['id']}]`"
            venue_short = r.get("venue", "").split(",")[0].split("(")[0].strip()
            lines.append(
                f"| {idx} | {cite_key} | {title_link} | {authors_display} | {r.get('year', '')} | {venue_short} | `{t_short}` | `{cls}` | `{ep}` | {area} |"
            )
            idx += 1
        lines.append("")

    lines.append("---\n")
    lines.append("## 3. Detailed Bibliographic Entries\n")

    for s_key, s_title in STAGES:
        group = stage_groups[s_key]
        lines.append(f"### {s_title}\n")
        for r in group:
            lines.append(f"#### <a id=\"{r['id']}\"></a>[{r['id']}] {r['title']}")
            lines.append(f"- **Authors**: {', '.join(r.get('authors', []))}")
            lines.append(f"- **Year**: {r.get('year', '')}")
            lines.append(f"- **Venue / Publisher**: *{r.get('venue', '')}*")
            if r.get("doi"):
                lines.append(f"- **DOI**: [`{r['doi']}`](https://doi.org/{r['doi']})")
            if r.get("arxiv"):
                arx = str(r["arxiv"]).replace("arXiv:", "").strip()
                lines.append(f"- **arXiv**: [`arXiv:{arx}`](https://arxiv.org/abs/{arx})")
            if r.get("url"):
                lines.append(f"- **Official Link**: [{r['url']}]({r['url']})")
            lines.append(
                f"- **Type & Epistemology**: `{r.get('type', '')}` | **Classification**: `{r.get('classification', '')}` | **Epistemic Status**: `{r.get('epistemicStatus', '')}`"
            )
            lines.append(
                f"- **Area & Paradigm**: {r.get('area', '')} — *{r.get('paradigm', '')}* (`{r.get('category', '')}`)"
            )
            lines.append(f"- **Repository Module**: [`{r.get('repo_link', '')}`](../{r.get('repo_link', '')})")
            lines.append(f"- **Summary & Theoretical Significance**: {r.get('summary', '')}")
            lines.append(f"- **Why It Matters**: {r.get('whyItMatters', '')}")
            lines.append(
                f"- **Verification Metadata**: Verified `{r.get('verification_date', '')}` (Accessed `{r.get('access_date', '')}`) via {r.get('verification_source', '')}"
            )
            lines.append("")

    return "\n".join(lines).strip() + "\n"


def main() -> None:
    with open(REFS_PATH, "r", encoding="utf-8") as f:
        refs = json.load(f)
    md = build_bibliography_markdown(refs)
    BIB_PATH.write_text(md, encoding="utf-8")
    print(f"Successfully generated {BIB_PATH} with {len(refs)} entries.")


if __name__ == "__main__":
    main()
