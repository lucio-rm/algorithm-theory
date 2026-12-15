#!/usr/bin/env python3
"""
generate_contacts_markdown.py
Deterministically regenerates `contacts/academic_contacts.md` from `contacts/academic_contacts.json`
and normalizes `summary_metrics`, `world_region` tags, and `branches_covered` in JSON.

Features:
- Global Macro-Region & Country Breakdown (Europe, Asia-Pacific, Middle East, Oceania, Africa,
  North America, and Latin America).
- Quick Spotlight Index A: Worldwide International Researchers (sorted by Macro-Region & Country).
- Quick Spotlight Index B: Argentine & Latin American Researchers.
- Branch-organized full profiles across Stages 00-04 listing all 18 required academic metadata fields.
- Zero-hallucination email and mailbox deliverability disclaimers + Historical/Excluded register.
"""

from __future__ import annotations

from collections import Counter
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTACTS_JSON = ROOT / "contacts" / "academic_contacts.json"
CONTACTS_MD = ROOT / "contacts" / "academic_contacts.md"
STUDY_PATH_JSON = ROOT / "data" / "study-path.json"

WORLD_REGION_ORDER = [
    "Europe",
    "Asia-Pacific",
    "Middle East",
    "Oceania",
    "Africa",
    "North America",
    "Latin America",
]


def infer_world_region(c: dict) -> str:
    if c.get("world_region") in WORLD_REGION_ORDER:
        return c["world_region"]
    country = (c.get("country") or "").lower()
    if c.get("region") == "latam" or any(
        k in country for k in ("argentina", "brazil", "chile", "mexico", "uruguay", "colombia", "peru")
    ):
        return "Latin America"
    if any(k in country for k in ("usa", "united states", "canada")):
        return "North America"
    if any(
        k in country
        for k in (
            "uk", "united kingdom", "england", "scotland", "switzerland", "germany", "france",
            "netherlands", "austria", "italy", "spain", "poland", "denmark", "sweden",
            "finland", "norway", "hungary", "czech", "belgium", "portugal", "greece",
        )
    ):
        return "Europe"
    if any(
        k in country
        for k in ("japan", "china", "singapore", "south korea", "korea", "hong kong", "taiwan", "india")
    ):
        return "Asia-Pacific"
    if any(k in country for k in ("israel", "uae", "saudi", "qatar", "turkey")):
        return "Middle East"
    if any(k in country for k in ("australia", "new zealand")):
        return "Oceania"
    if any(k in country for k in ("south africa", "egypt", "nigeria", "kenya", "morocco", "ethiopia")):
        return "Africa"
    return "North America"


def normalize_country_tokens(raw: str) -> list[str]:
    """Split compound country affiliations (e.g. 'Canada / UK') into canonical country/territory names."""
    out: list[str] = []
    for part in str(raw or "").split("/"):
        p = part.strip()
        if not p:
            continue
        if p == "UK":
            p = "United Kingdom"
        elif p == "USA":
            p = "United States"
        out.append(p)
    return out


def sanitize_md(text: str) -> str:
    """Prevent accidental unbalanced inline math `$` or unescaped pipe characters inside table cells."""
    s = str(text or "").strip()
    # Keep balanced inline math untouched; escape stray single $ if odd count
    if s.count("$") % 2 == 1:
        s = s.replace("$", r"\$")
    return s


def table_cell(text: str) -> str:
    return sanitize_md(text).replace("|", "\\|").replace("\n", " ")


def format_email_md(c: dict) -> str:
    if c.get("email_status") == "verified_public":
        src = c.get("email_source_url", "")
        note = c.get("email_note", "")
        tail = f" (Source: {src}" + (f"; *{sanitize_md(note)}*" if note else "") + ")" if src else ""
        return f"`{c['email']}`{tail}"
    note = c.get("email_note", "")
    return f"Not publicly verified" + (f" ({sanitize_md(note)})" if note else "")


def render_contact_entry(c: dict) -> list[str]:
    profiles = c.get("profiles", {})
    orcid = profiles.get("orcid", "Not verified")
    dblp = profiles.get("dblp", "Not verified")
    scholar = profiles.get("google_scholar", "Not verified")
    github = profiles.get("github", "Not verified")
    homepage = profiles.get("official_homepage", "Not verified")

    orcid_md = f"[`{orcid}`](https://orcid.org/{orcid})" if orcid != "Not verified" else "`Not verified`"
    dblp_md = f"[{dblp}]({dblp})" if dblp != "Not verified" else "`Not verified`"
    scholar_md = f"[{scholar}]({scholar})" if scholar != "Not verified" else "`Not verified`"
    github_md = f"[{github}]({github})" if github != "Not verified" else "`Not verified`"
    home_md = f"[{homepage}]({homepage})" if homepage != "Not verified" else "`Not verified`"

    branches_str = ", ".join(f"`{b}`" for b in c.get("branches", []))
    areas_str = "; ".join(sanitize_md(a) for a in c.get("research_areas", []))
    works_str = " | ".join(sanitize_md(w) for w in c.get("relevant_works", []))
    og = c.get("outreach_guidance", {})
    sources_str = ", ".join(c.get("verification_sources", []))
    wr = c.get("world_region", infer_world_region(c))
    reg_label = "Latin America" if c.get("region") == "latam" else f"International · {wr}"

    return [
        f"##### <a id=\"{c['id']}\"></a>{c['name']} ({c['country']} — {reg_label})",
        f"- **ID**: `{c['id']}`",
        f"- **Full Name**: {c['name']}",
        f"- **Country & Region**: {c['country']} (`{wr}` / `{c['region']}`)",
        f"- **Affiliation & Department**: {sanitize_md(c['affiliation'])}",
        f"- **Position**: {sanitize_md(c['position'])}",
        f"- **Research Group**: {sanitize_md(c['research_group'])}",
        f"- **Branches**: {branches_str} (Primary: `{c['primary_branch_id']}`)",
        f"- **Research Areas**: {areas_str}",
        f"- **Relevant Works (2024–2026 & Landmark)**: {works_str}",
        f"- **Living Status**: `{c['living_status']}` — {sanitize_md(c['living_status_evidence'])}",
        f"- **Email**: {format_email_md(c)}",
        f"- **ORCID**: {orcid_md}",
        f"- **DBLP**: {dblp_md}",
        f"- **Google Scholar**: {scholar_md}",
        f"- **GitHub**: {github_md}",
        f"- **Official Homepage**: {home_md}",
        "- **Outreach Notes**:",
        f"  - *Why Contact*: {sanitize_md(og.get('why_contact', ''))}",
        f"  - *What to Read First*: {sanitize_md(og.get('what_to_read_first', ''))}",
        f"  - *Specific Question*: {sanitize_md(og.get('specific_question', ''))}",
        f"  - *Best Channel*: {sanitize_md(og.get('best_channel', ''))}",
        f"- **Verification Date & Sources**: `{c['verification_date']}` — {sources_str}",
        "",
    ]


def regenerate() -> dict:
    data = json.loads(CONTACTS_JSON.read_text(encoding="utf-8"))
    study = json.loads(STUDY_PATH_JSON.read_text(encoding="utf-8"))
    node_map = {n["id"]: n for n in study["nodes"]}

    contacts = data.get("contacts", [])
    excluded = data.get("excluded_candidates", [])

    # Normalize world_region on every contact
    for c in contacts:
        c["world_region"] = infer_world_region(c)

    # Recompute summary_metrics deterministically
    latam = [c for c in contacts if c.get("region") == "latam"]
    intl = [c for c in contacts if c.get("region") != "latam"]
    wr_counts = Counter(c["world_region"] for c in contacts)
    distinct_country_set = {
        tok
        for c in contacts
        for tok in normalize_country_tokens(c.get("country", ""))
    }
    latam_by_country = dict(sorted(Counter(c["country"] for c in latam).items(), key=lambda x: (-x[1], x[0])))

    verified_emails = sum(1 for c in contacts if c["email_status"] == "verified_public")
    unverified_emails = len(contacts) - verified_emails
    orcid_cnt = sum(1 for c in contacts if c["profiles"].get("orcid") != "Not verified")
    dblp_cnt = sum(1 for c in contacts if c["profiles"].get("dblp") != "Not verified")
    scholar_cnt = sum(1 for c in contacts if c["profiles"].get("google_scholar") != "Not verified")
    github_cnt = sum(1 for c in contacts if c["profiles"].get("github") != "Not verified")
    deceased_cnt = sum(1 for e in excluded if e.get("exclusion_reason") == "deceased")

    metrics = {
        "total_active_contacts": len(contacts),
        "latam_contacts": len(latam),
        "latam_by_country": latam_by_country,
        "international_contacts": len(intl),
        "by_world_region": {wr: wr_counts.get(wr, 0) for wr in WORLD_REGION_ORDER if wr_counts.get(wr, 0) > 0},
        "distinct_countries": len(distinct_country_set),
        "verified_public_emails": verified_emails,
        "not_publicly_verified_emails": unverified_emails,
        "orcid_verified": orcid_cnt,
        "dblp_verified": dblp_cnt,
        "google_scholar_verified": scholar_cnt,
        "github_verified": github_cnt,
        "excluded_candidates_total": len(excluded),
        "excluded_deceased_total": deceased_cnt,
    }
    data["summary_metrics"] = metrics

    # Recompute branches_covered
    branch_contacts: dict[str, list[str]] = {}
    for c in contacts:
        for bid in c.get("branch_ids", []):
            branch_contacts.setdefault(bid, []).append(c["id"])
    bc_list = []
    for bid, cids in sorted(branch_contacts.items(), key=lambda kv: node_map.get(kv[0], {}).get("recommendedOrder", 999)):
        node = node_map.get(bid, {})
        bc_list.append(
            {
                "branch_code": node.get("code", bid),
                "branch_id": bid,
                "branch_title": f"{node.get('code', bid)} {node.get('title', bid)}",
                "stage": node.get("stage", "other"),
                "contact_count": len(cids),
                "contact_ids": cids,
            }
        )
    data["branches_covered"] = bc_list
    data["generated_date"] = "2026-12-14"

    CONTACTS_JSON.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Build Markdown
    lines = [
        "# Verified Global Academic Contacts Directory (`contacts/academic_contacts.md`)",
        "",
        "**Latest Verification Date**: `2026-12-14` (Baseline `2026-11-26` + Worldwide Global Expansion `2026-12-14`)  ",
        "**Policy**: Mission 16 R8 & Final Release Zero-Hallucination & Living-Status Verification Standard (`AGENTS.md` Rule 4)  ",
        "**Machine-Readable Store**: [`academic_contacts.json`](academic_contacts.json)  ",
        "**Verification Audit Report**: [`../docs/audit/mission-16-contact-verification-report.md`](../docs/audit/mission-16-contact-verification-report.md)",
        "",
        "> **Strict Integrity Notice**: Every researcher in the active directory is **independently verified living (`2024–2026` publications, faculty appointments, or active ORCID/OpenAlex records + obituary screening)**. Emails are **never guessed or pattern-constructed**: any address not explicitly observed on an official faculty page, ORCID record, or authoritative directory is strictly marked `Not publicly verified`. Deceased or inactive/unverified candidates are strictly separated into the **Historical / Memorial Excluded** section at the end.",
        "",
        "> **Email Verification vs. Mailbox Deliverability Notice**: Listing an address as `verified_public` certifies that the exact address is syntactically valid and was explicitly published on the cited official public academic source on the recorded verification date. Actual live mailbox deliverability is **not** guaranteed and was not intrusively probed (no SMTP/MX verification or unsolicited messages were sent).",
        "",
        "---",
        "",
        "## 1. Global Directory Coverage & Verification Summary",
        "",
        "| Metric | Verified Value | Details |",
        "| :--- | :-: | :--- |",
        f"| **Total Active Verified Living Researchers** | **{len(contacts)}** | **100% `verified_living`** across **{len(distinct_country_set)} distinct countries/territories** & **{len(metrics['by_world_region'])} world macro-regions** |",
        f"| **Worldwide International Researchers** | **{len(intl)}** | Europe ({wr_counts['Europe']}), North America ({wr_counts['North America']}), Asia-Pacific ({wr_counts['Asia-Pacific']}), Middle East ({wr_counts['Middle East']}), Oceania ({wr_counts['Oceania']}), Africa ({wr_counts['Africa']}) |",
        f"| **Argentine & Latin American Researchers** | **{len(latam)}** | " + ", ".join(f"{k}: {v}" for k, v in latam_by_country.items()) + " |",
        f"| **Verified Public Emails** | **{verified_emails}** | Explicitly published on cited official sources (zero guessed addresses) |",
        f"| **Emails Marked `Not publicly verified`** | **{unverified_emails}** | Zero pattern-constructed or guessed addresses |",
        f"| **ORCID / DBLP / Scholar / GitHub Coverage** | **{orcid_cnt} / {dblp_cnt} / {scholar_cnt} / {github_cnt}** | Unconfirmed or truncated IDs strictly marked `Not verified` |",
        f"| **Excluded / Historical Memorial Log** | **{len(excluded)}** | {deceased_cnt} verified deceased + {len(excluded) - deceased_cnt} emigrated/retired/inactive |",
        "",
        "### Global Macro-Region & Country Distribution",
        "",
        "| World Macro-Region | Researchers | Countries / Territories Represented |",
        "| :--- | :-: | :--- |",
    ]
    for wr in WORLD_REGION_ORDER:
        grp = [c for c in contacts if c["world_region"] == wr]
        if not grp:
            continue
        c_breakdown = ", ".join(f"{ct} ({n})" for ct, n in sorted(Counter(c["country"] for c in grp).items(), key=lambda x: (-x[1], x[0])))
        lines.append(f"| **{wr}** | **{len(grp)}** | {c_breakdown} |")

    # Section 2A: Worldwide International Spotlight Index
    intl_sorted = sorted(
        intl,
        key=lambda c: (WORLD_REGION_ORDER.index(c["world_region"]), c["country"], c["name"]),
    )
    lines.extend(
        [
            "",
            "---",
            "",
            f"## 2A. Quick Spotlight Index: Worldwide International Researchers ({len(intl_sorted)})",
            "",
            "| # | Researcher | Macro-Region | Country | Affiliation | Primary Branch | Email |",
            "| :-: | :--- | :--- | :--- | :--- | :--- | :--- |",
        ]
    )
    for i, c in enumerate(intl_sorted, 1):
        em = f"`{c['email']}`" if c["email_status"] == "verified_public" else "Not publicly verified"
        pb = c["branches"][0] if c.get("branches") else c["primary_branch_id"]
        lines.append(
            f"| {i} | **[{c['name']}](#{c['id']})** | {c['world_region']} | {table_cell(c['country'])} | {table_cell(c['affiliation'])} | `{pb}` | {em} |"
        )

    # Section 2B: Latin American Spotlight Index
    lines.extend(
        [
            "",
            "---",
            "",
            f"## 2B. Quick Spotlight Index: Argentine & Latin American Researchers ({len(latam)})",
            "",
            "| # | Researcher | Country | Affiliation | Primary Branch | Email |",
            "| :-: | :--- | :--- | :--- | :--- | :--- |",
        ]
    )
    for i, c in enumerate(latam, 1):
        em = f"`{c['email']}`" if c["email_status"] == "verified_public" else "Not publicly verified"
        pb = c["branches"][0] if c.get("branches") else c["primary_branch_id"]
        lines.append(
            f"| {i} | **[{c['name']}](#{c['id']})** | {table_cell(c['country'])} | {table_cell(c['affiliation'])} | `{pb}` | {em} |"
        )

    # Group all contacts by primary_branch_id organized into Stages 00-04
    by_primary: dict[str, list[dict]] = {}
    for c in contacts:
        by_primary.setdefault(c["primary_branch_id"], []).append(c)

    stage_sections = [
        ("3", "Stage 00 & Stage 01 — Prerequisites & Core TDA Paradigms", {"00-prerequisites", "01-core-tda"}),
        ("4", "Stage 02 — Advanced TDA & Bridges", {"02-advanced-tda"}),
        ("5", "Stage 03 — Algorithmic Multiverse Branches & Connected Monographs", {"03-beyond-tda"}),
        ("6", "Stage 04 — Doctoral Research Frontier", {"04-research-frontier"}),
    ]

    for sec_num, sec_title, stage_set in stage_sections:
        sec_branches = [
            bid
            for bid in sorted(
                by_primary.keys(),
                key=lambda b: (node_map.get(b, {}).get("recommendedOrder", 999), b),
            )
            if node_map.get(bid, {}).get("stage") in stage_set
        ]
        if not sec_branches:
            continue
        lines.extend(["", "---", "", f"## {sec_num}. {sec_title}", ""])
        for bid in sec_branches:
            node = node_map.get(bid, {})
            btitle = f"{node.get('code', bid)} {node.get('title', bid)}"
            lines.append(f"### {btitle} (`{bid}`)")
            lines.append("")
            grp = by_primary[bid]
            grp_intl = sorted([c for c in grp if c["region"] != "latam"], key=lambda c: (WORLD_REGION_ORDER.index(c["world_region"]), c["country"], c["name"]))
            grp_latam = sorted([c for c in grp if c["region"] == "latam"], key=lambda c: (c["country"], c["name"]))
            if grp_intl:
                lines.append("#### Worldwide International Researchers")
                lines.append("")
                for c in grp_intl:
                    lines.extend(render_contact_entry(c))
            if grp_latam:
                lines.append("#### Argentine & Latin American Researchers")
                lines.append("")
                for c in grp_latam:
                    lines.extend(render_contact_entry(c))

    # Responsible Outreach & Excluded Register
    lines.extend(
        [
            "---",
            "",
            "## 7. Responsible Academic Outreach Guidelines",
            "",
            "1. **Do the intellectual preparation first**: Read the researcher's recommended paper listed under *What to Read First* and complete the relevant `theory-of-algorithms` branch exercises before sending any inquiry.",
            "2. **Keep emails concise and technical**: Lead with your exact mathematical setting, model assumptions (`LOCAL`/`CONGEST`/`MPC`, query model, LP/SDP relaxation), and a specific technical question in 4–6 sentences.",
            "3. **Respect open-source & department channels**: For tooling bugs or formalization PRs (`Lean 4`, `Z3`, `egg`, `OMPL`, `polymake`, `ann-benchmarks`), open reproducible issues on official GitHub trackers before emailing researchers personally.",
            "4. **Never scrape or automate bulk outreach**: All contact records are strictly for bona fide scholarly inquiry, graduate/doctoral advising, and academic collaboration.",
            "",
            "---",
            "",
            "## 8. Historical / Memorial Excluded Candidates (Not Active Contacts)",
            "",
            "Per strict living-status verification rules, deceased pioneers and researchers whose primary affiliations moved outside the target region or lacked verified 2024–2026 output are **excluded from the active directory** and logged here strictly for historical accuracy:",
            "",
            "| Name | Former Affiliation | Exclusion Reason | Verified Evidence | Verification Date | Sources |",
            "| :--- | :--- | :--- | :--- | :-: | :--- |",
        ]
    )
    for ex in excluded:
        srcs = ", ".join(ex.get("sources", []))
        lines.append(
            f"| **{table_cell(ex['name'])}** | {table_cell(ex.get('former_affiliation', ''))} | `{ex['exclusion_reason']}` | {table_cell(ex['evidence'])} | `{ex.get('verification_date', '2026-11-26')}` | {srcs} |"
        )

    CONTACTS_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return metrics


if __name__ == "__main__":
    m = regenerate()
    print("Regenerated contacts/academic_contacts.md & normalized JSON:")
    print(json.dumps(m, indent=2))
