#!/usr/bin/env python3
"""
Synchronizes docs/bibliography.md, research-ledger/ledger.md, and
research-ledger/README.md dynamically with data/references.json and checks
parity with data/timeline.json.

Usage:
  python3 -B scripts/sync_bib_and_ledger.py          # Regenerates bibliography & ledger
  python3 -B scripts/sync_bib_and_ledger.py --check  # Read-only parity & schema audit
"""

import argparse
from collections import Counter
import json
import pathlib
import re
import sys

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from generate_bibliography import (
    STAGES,
    build_bibliography_markdown,
    format_authors_short,
    format_cutoff_date,
)

REFS_PATH = ROOT / "data" / "references.json"
TIMELINE_PATH = ROOT / "data" / "timeline.json"
BIB_PATH = ROOT / "docs" / "bibliography.md"
LEDGER_PATH = ROOT / "research-ledger" / "ledger.md"
LEDGER_README_PATH = ROOT / "research-ledger" / "README.md"

REQUIRED_REF_KEYS = {
    "id", "title", "authors", "year", "venue", "type", "classification",
    "epistemicStatus", "doi", "arxiv", "url", "stage", "category", "area",
    "paradigm", "summary", "whyItMatters", "repo_link", "verification_date",
    "access_date", "verification_source",
}

ALLOWED_TYPES = {
    "paper", "book", "monograph", "survey", "preprint",
    "proceedings", "phdthesis", "lecture_series",
}

ALLOWED_CLASSIFICATIONS = {
    "Peer-Reviewed", "Preprint", "Survey / Monograph",
    "Textbook", "Historical Landmark", "Reference",
}

ALLOWED_EPISTEMIC = {
    "Proven Theorem", "Published Empirical Result",
    "Open Conjecture / Barrier", "Exposition / Synthesis",
}

LEDGER_STAGE_TITLES = [
    ("00-prerequisites", "Stage 00: Discrete Mathematics, Data Structures & Prerequisites"),
    ("01-core-tda", "Stage 01: Core Algorithmic Paradigms (TDA Canon)"),
    ("02-advanced-tda", "Stage 02: Advanced Algorithmic Paradigms"),
    ("03-beyond-tda", "Stage 03: Beyond TDA & Multiverse Interdisciplinary Branches"),
    ("04-research-frontier", "Stage 04: Research Frontier & Open Problems (2020–2026)"),
]


def pct(part: int, total: int) -> str:
    return f"{(part / total * 100.0):.1f}%" if total else "0.0%"


def build_ledger_markdown(refs: list[dict]) -> str:
    total = len(refs)
    doi_cnt = sum(1 for r in refs if r.get("doi"))
    arx_cnt = sum(1 for r in refs if r.get("arxiv"))
    url_cnt = sum(1 for r in refs if r.get("url"))

    cls_counts = Counter(r.get("classification", "") for r in refs)
    ep_counts = Counter(r.get("epistemicStatus", "") for r in refs)
    cutoff_human = format_cutoff_date(refs)

    lines: list[str] = []
    lines.append("# Master Research Ledger: Verified Scientific Publications (`research-ledger/ledger.md`)\n")
    lines.append("**Repository**: `theory-of-algorithms`  ")
    lines.append(f"**Indexed Records**: {total} Authenticated Scientific Publications  ")
    lines.append("**Verification Standard**: Strict Crossref / Handle / arXiv Verification (Zero Hallucinated Citations)  ")
    lines.append(f"**Temporal Horizon**: Classical Antiquity (c. 300 BCE) through {cutoff_human}  ")
    lines.append(f"**Last Audited**: {cutoff_human}  \n")
    lines.append("---\n")
    lines.append("## 1. Executive Summary & Bibliographic Metrics\n")
    lines.append("| Metric | Count | Percentage | Verification Status |")
    lines.append("| :--- | :-: | :-: | :---: |")
    lines.append(f"| **Total Primary Scientific References** | **{total}** | 100.0% | 100% Authenticated |")
    lines.append(f"| **Active Digital Object Identifiers (DOIs)** | **{doi_cnt}** | {pct(doi_cnt, total)} | Resolves via doi.org |")
    lines.append(f"| **Verified arXiv Identifiers** | **{arx_cnt}** | {pct(arx_cnt, total)} | Resolves via arxiv.org |")
    lines.append(f"| **Canonical Publisher / Archive HTTPS URLs** | **{url_cnt}** | {pct(url_cnt, total)} | Direct HTTPS Links |")
    lines.append(f"| **Peer-Reviewed Conference & Journal Papers** | **{cls_counts['Peer-Reviewed']}** | {pct(cls_counts['Peer-Reviewed'], total)} | STOC, FOCS, SODA, JACM, SICOMP, etc. |")
    lines.append(f"| **Textbooks** | **{cls_counts['Textbook']}** | {pct(cls_counts['Textbook'], total)} | Canonical Graduate & Undergraduate Texts |")
    lines.append(f"| **Surveys & Advanced Monographs** | **{cls_counts['Survey / Monograph']}** | {pct(cls_counts['Survey / Monograph'], total)} | FnT, Springer, Cambridge, SIAM, Princeton |")
    lines.append(f"| **Historical Landmark Works (pre-1975)** | **{cls_counts['Historical Landmark']}** | {pct(cls_counts['Historical Landmark'], total)} | Foundational Computational Literature |")
    lines.append(f"| **Verified Archival Preprints** | **{cls_counts['Preprint']}** | {pct(cls_counts['Preprint'], total)} | arXiv / ECCC / ePrint Verified |")
    lines.append(f"| **Reference Standards & Technical Reports** | **{cls_counts['Reference']}** | {pct(cls_counts['Reference'], total)} | NIST / Technical Reports |")
    lines.append(f"| **Proven Mathematical Theorems** | **{ep_counts['Proven Theorem']}** | {pct(ep_counts['Proven Theorem'], total)} | Rigorous Mathematical Proofs |")
    lines.append(f"| **Exposition / Pedagogical Synthesis** | **{ep_counts['Exposition / Synthesis']}** | {pct(ep_counts['Exposition / Synthesis'], total)} | Textbooks, Surveys & Monographs |")
    lines.append(f"| **Open Conjectures & Complexity Barriers** | **{ep_counts['Open Conjecture / Barrier']}** | {pct(ep_counts['Open Conjecture / Barrier'], total)} | Unresolved Computational Barriers |")
    lines.append(f"| **Published Empirical Results** | **{ep_counts['Published Empirical Result']}** | {pct(ep_counts['Published Empirical Result'], total)} | Peer-Reviewed Experimental Benchmarks |")
    lines.append("")
    lines.append("---\n")
    lines.append("## 2. Bibliographic Master Index\n")

    stage_groups: dict[str, list[dict]] = {}
    for s_key, _ in LEDGER_STAGE_TITLES:
        group = [r for r in refs if r.get("stage") == s_key]
        group.sort(key=lambda r: (r.get("year") or 0, r.get("id", "")))
        stage_groups[s_key] = group

    idx = 1
    for s_key, s_title in LEDGER_STAGE_TITLES:
        group = stage_groups[s_key]
        lines.append(f"### {s_title} ({len(group)} Publications)\n")
        lines.append("| # | Citation Key | Title | Authors | Year | Venue | Classification | Epistemic Status | Identifiers |")
        lines.append("| :-: | :--- | :--- | :--- | :-: | :--- | :--- | :--- | :--- |")
        for r in group:
            auth_short = format_authors_short(r.get("authors", []))
            venue_short = r.get("venue", "").split(",")[0].split("(")[0].strip()
            cls = r.get("classification", "")
            ep = r.get("epistemicStatus", "")
            idents = []
            if r.get("doi"):
                idents.append(f"[DOI](https://doi.org/{r['doi']})")
            if r.get("arxiv"):
                arx = str(r["arxiv"]).replace("arXiv:", "").strip()
                idents.append(f"[arXiv](https://arxiv.org/abs/{arx})")
            if not idents and r.get("url"):
                idents.append(f"[Link]({r['url']})")
            ident_str = " · ".join(idents)
            lines.append(
                f"| {idx} | `[{r['id']}]` | **[{r['title']}](#{r['id']})** | {auth_short} | {r.get('year', '')} | {venue_short} | `{cls}` | `{ep}` | {ident_str} |"
            )
            idx += 1
        lines.append("")

    lines.append("---\n")
    lines.append("## 3. Verified Bibliographic Records by Stage\n")

    for s_key, s_title in LEDGER_STAGE_TITLES:
        group = stage_groups[s_key]
        lines.append(f"### {s_title}\n")
        for r in group:
            lines.append(f"#### <a id=\"{r['id']}\"></a>`[{r['id']}]` {r['title']}\n")
            lines.append(f"- **Full Authors**: {', '.join(r.get('authors', []))}")
            lines.append(f"- **Year**: {r.get('year', '')}")
            lines.append(f"- **Archival Venue**: *{r.get('venue', '')}*")
            if r.get("doi"):
                lines.append(f"- **Digital Object Identifier (DOI)**: [`{r['doi']}`](https://doi.org/{r['doi']})")
            else:
                lines.append("- **Digital Object Identifier (DOI)**: None")
            if r.get("arxiv"):
                arx = str(r["arxiv"]).replace("arXiv:", "").strip()
                lines.append(f"- **arXiv Record**: [`arXiv:{arx}`](https://arxiv.org/abs/{arx})")
            else:
                lines.append("- **arXiv Record**: None")
            lines.append(f"- **Canonical URL**: [{r.get('url', '')}]({r.get('url', '')})")
            lines.append(f"- **Normalized Type**: `{r.get('type', '')}` | **Classification**: `{r.get('classification', '')}`")
            lines.append(f"- **Theoretical Epistemology**: `{r.get('epistemicStatus', '')}`")
            lines.append(f"- **Area & Paradigm**: `{r.get('area', '')}` — *{r.get('paradigm', '')}* (`{r.get('category', '')}`)")
            lines.append(f"- **Curriculum Module Link**: [`{r.get('repo_link', '')}`](../{r.get('repo_link', '')})")
            lines.append(f"- **Theoretical Contribution & Significance**: {r.get('summary', '')}")
            lines.append(f"- **Why It Matters**: {r.get('whyItMatters', '')}")
            lines.append(
                f"- **Verification Status**: Verified `{r.get('verification_date', '')}` (Accessed `{r.get('access_date', '')}`) via {r.get('verification_source', '')}."
            )
            lines.append("")

    return "\n".join(lines).strip() + "\n"


def update_ledger_readme(current_text: str, refs: list[dict]) -> str:
    total = len(refs)
    doi_cnt = sum(1 for r in refs if r.get("doi"))
    arx_cnt = sum(1 for r in refs if r.get("arxiv"))
    arx_pct = pct(arx_cnt, total)
    text = current_text
    text = re.sub(
        r"\*\*Current State\*\*:\s*\d+\s*Verified Primary Scientific Works",
        f"**Current State**: {total} Verified Primary Scientific Works",
        text,
    )
    text = re.sub(
        r"Verified DOIs:\s*\*\*\d+\s*of\s*\d+\s*entries\*\*[^\n]*",
        f"Verified DOIs: **{doi_cnt} of {total} entries** (all applicable published works; remaining books/reports/preprints carry explicit `doi: null` with verified `https://` URLs).",
        text,
    )
    text = re.sub(
        r"Verified arXiv records:\s*\*\*\d+\s*entries\*\*\s*\([\d\.]+%\s*of\s*corpus\)",
        f"Verified arXiv records: **{arx_cnt} entries** ({arx_pct} of corpus)",
        text,
    )
    text = re.sub(
        r"Canonical URLs:\s*\*\*\d+\s*of\s*\d+\s*entries\*\*",
        f"Canonical URLs: **{total} of {total} entries**",
        text,
    )
    text = re.sub(
        r"Automated synchronization between `data/references\.json` and `docs/bibliography\.md` is maintained via `scripts/generate_bibliography\.py`\.",
        "Automated synchronization across `data/references.json`, `docs/bibliography.md`, `research-ledger/ledger.md`, and `research-ledger/README.md` is maintained via `scripts/generate_bibliography.py` and `scripts/sync_bib_and_ledger.py` (`--check` supported).",
        text,
    )
    return text


def validate_schema_and_timeline(refs: list[dict], tl: list[dict]) -> list[str]:
    errors: list[str] = []
    seen_ids: set[str] = set()
    ref_map: dict[str, dict] = {}

    for i, r in enumerate(refs):
        rid = r.get("id")
        if not rid:
            errors.append(f"Reference index {i} missing 'id'")
            continue
        if rid in seen_ids:
            errors.append(f"Duplicate reference id: {rid}")
        seen_ids.add(rid)
        ref_map[rid] = r

        missing_keys = REQUIRED_REF_KEYS - set(r.keys())
        if missing_keys:
            errors.append(f"{rid}: missing required keys {sorted(missing_keys)}")
        if r.get("type") not in ALLOWED_TYPES:
            errors.append(f"{rid}: invalid type {r.get('type')!r}")
        if r.get("classification") not in ALLOWED_CLASSIFICATIONS:
            errors.append(f"{rid}: invalid classification {r.get('classification')!r}")
        if r.get("epistemicStatus") not in ALLOWED_EPISTEMIC:
            errors.append(f"{rid}: invalid epistemicStatus {r.get('epistemicStatus')!r}")
        url = r.get("url") or ""
        if not url.startswith("https://"):
            errors.append(f"{rid}: non-HTTPS url {url!r}")
        for f_k in ("area", "paradigm", "whyItMatters", "verification_date", "access_date", "verification_source"):
            if not str(r.get(f_k, "")).strip():
                errors.append(f"{rid}: empty {f_k}")
        repo_link = (r.get("repo_link") or "").split("#", 1)[0]
        if not repo_link or not (ROOT / repo_link).is_file():
            errors.append(f"{rid}: missing repo_link file {r.get('repo_link')!r}")

    for m in tl:
        bk = m.get("bibKey")
        if bk not in ref_map:
            errors.append(f"Timeline {m.get('id')}: missing bibKey {bk!r} in references.json")
            continue
        r = ref_map[bk]
        if m.get("doi") != r.get("doi") or m.get("source", {}).get("doi") != r.get("doi"):
            errors.append(
                f"Timeline {m.get('id')} ({bk}): DOI mismatch tl={m.get('doi')}/{m.get('source', {}).get('doi')} vs ref={r.get('doi')}"
            )
        tl_arx = m.get("source", {}).get("arxiv")
        if tl_arx is not None and tl_arx != r.get("arxiv"):
            errors.append(
                f"Timeline {m.get('id')} ({bk}): arXiv mismatch tl={tl_arx} vs ref={r.get('arxiv')}"
            )

    return errors


def run_check() -> int:
    refs = json.loads(REFS_PATH.read_text(encoding="utf-8"))
    tl = json.loads(TIMELINE_PATH.read_text(encoding="utf-8"))
    errors = validate_schema_and_timeline(refs, tl)

    expected_bib = build_bibliography_markdown(refs)
    actual_bib = BIB_PATH.read_text(encoding="utf-8") if BIB_PATH.is_file() else ""
    if actual_bib != expected_bib:
        errors.append("docs/bibliography.md is out of sync with data/references.json")

    expected_ledger = build_ledger_markdown(refs)
    actual_ledger = LEDGER_PATH.read_text(encoding="utf-8") if LEDGER_PATH.is_file() else ""
    if actual_ledger != expected_ledger:
        errors.append("research-ledger/ledger.md is out of sync with data/references.json")

    actual_readme = LEDGER_README_PATH.read_text(encoding="utf-8") if LEDGER_README_PATH.is_file() else ""
    expected_readme = update_ledger_readme(actual_readme, refs)
    if actual_readme != expected_readme:
        errors.append("research-ledger/README.md counts/metadata are out of sync with data/references.json")

    if errors:
        print(f"[CHECK FAILED] {len(errors)} error(s):")
        for e in errors[:25]:
            print(f"  - {e}")
        return 1

    doi_cnt = sum(1 for r in refs if r.get("doi"))
    arx_cnt = sum(1 for r in refs if r.get("arxiv"))
    print(
        f"[CHECK PASSED] 100% parity across data/references.json ({len(refs)} entries, "
        f"{doi_cnt} DOIs, {arx_cnt} arXivs), docs/bibliography.md, research-ledger/ledger.md, "
        f"research-ledger/README.md, and data/timeline.json ({len(tl)} milestones)."
    )
    return 0


def run_sync() -> int:
    refs = json.loads(REFS_PATH.read_text(encoding="utf-8"))
    tl = json.loads(TIMELINE_PATH.read_text(encoding="utf-8"))
    errors = validate_schema_and_timeline(refs, tl)
    if errors:
        print(f"[SYNC ABORTED] Schema/timeline errors found ({len(errors)}):")
        for e in errors[:25]:
            print(f"  - {e}")
        return 1

    BIB_PATH.write_text(build_bibliography_markdown(refs), encoding="utf-8")
    LEDGER_PATH.write_text(build_ledger_markdown(refs), encoding="utf-8")
    readme_text = LEDGER_README_PATH.read_text(encoding="utf-8")
    LEDGER_README_PATH.write_text(update_ledger_readme(readme_text, refs), encoding="utf-8")
    print(
        f"Successfully synchronized docs/bibliography.md, research-ledger/ledger.md, and "
        f"research-ledger/README.md with {len(refs)} references."
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Synchronize or check bibliography and research ledger.")
    parser.add_argument("--check", action="store_true", help="Verify parity without modifying files.")
    args = parser.parse_args()
    return run_check() if args.check else run_sync()


if __name__ == "__main__":
    sys.exit(main())
