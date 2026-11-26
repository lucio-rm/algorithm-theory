#!/usr/bin/env python3
"""
Mission 16 Automated Tests: Multi-Level Integrative Projects Catalog, R8 Metadata,
and Verified Academic Contacts Directory.

Pure Python 3.10+ standard library only.
"""

from __future__ import annotations

import json
import pathlib
import re
import unittest
from typing import Any, Dict, List

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROJECTS_DIR = ROOT / "workspace" / "projects"
CATALOG_PATH = ROOT / "docs" / "projects-catalog.md"
PROJECTS_OVERVIEW_PATH = PROJECTS_DIR / "README.md"
STUDY_PATH_JSON = ROOT / "data" / "study-path.json"

CONTACTS_JSON = ROOT / "contacts" / "academic_contacts.json"
CONTACTS_MD = ROOT / "contacts" / "academic_contacts.md"
CONTACTS_REPORT_MD = ROOT / "docs" / "audit" / "mission-16-contact-verification-report.md"

VALID_TIERS = {"Foundational", "Intermediate", "Advanced", "Research-oriented"}

REQUIRED_R8_HEADINGS = [
    r"^##\s+1\.\s+Problem Statement & Motivation\b",
    r"^##\s+2\.\s+Mathematical Foundations & Algorithms\b",
    r"^##\s+3\.\s+Evidence-Backed Real-World Relevance\b",
    r"^##\s+4\.\s+Testing Strategy\b",
    r"^##\s+5\.\s+Benchmark Protocol\b",
    r"^##\s+6\.\s+Evaluation Criteria & Rubric\b",
    r"^##\s+7\.\s+Deliverables\b",
    r"^##\s+8\.\s+Skills Demonstrated\b",
    r"^##\s+9\.\s+Two-Month Roadmap Fit & File Organization\b",
]

FORBIDDEN_CLAIMS_REGEXES = [
    (re.compile(r"\$\s*\d+(?:,\d{3})+\b"), "dollar compensation figure"),
    (re.compile(r"\$\s*\d+(?:\.\d+)?\s*(?:k|K|M|B)\b"), "dollar compensation shorthand"),
    (
        re.compile(
            r"\$\s*\d+(?:\.\d+)?\s*(?:USD|EUR|per\s+(?:year|hour|month)|/(?:yr|year|hr|hour))\b",
            re.IGNORECASE,
        ),
        "hourly/annual currency figure",
    ),
    (re.compile(r"\bsalar(?:y|ies)\b", re.IGNORECASE), "salary claim"),
    (re.compile(r"\bcompensation\b", re.IGNORECASE), "compensation claim"),
    (re.compile(r"\bhiring\s+demand\b", re.IGNORECASE), "hiring demand claim"),
    (re.compile(r"\bjob\s+growth\b", re.IGNORECASE), "job growth statistic"),
    (re.compile(r"%\s*of\s*jobs\b", re.IGNORECASE), "job percentage statistic"),
    (
        re.compile(r"\bonly\s+\d+\s+(?:engineers|researchers)\b", re.IGNORECASE),
        "researcher/engineer rarity estimate",
    ),
    (re.compile(r"\bpeople\s+worldwide\b", re.IGNORECASE), "worldwide headcount estimate"),
    (re.compile(r"\brarity\b", re.IGNORECASE), "rarity claim"),
]


def _extract_catalog_json(markdown_text: str) -> Dict[str, Any]:
    match = re.search(r"```json\s*(\{.*?\})\s*```", markdown_text, flags=re.DOTALL)
    if not match:
        raise AssertionError("docs/projects-catalog.md must contain a fenced ```json``` block")
    return json.loads(match.group(1))


def _parse_metadata_field(readme_text: str, field_name: str) -> str:
    pattern = re.compile(
        rf"^\*\*{re.escape(field_name)}\*\*:\s*(.+?)\s*$",
        flags=re.MULTILINE,
    )
    match = pattern.search(readme_text)
    if not match:
        raise AssertionError(f"Missing metadata field '**{field_name}**:'")
    return match.group(1).strip().strip("`")


class TestM16ProjectsCatalogAndMetadata(unittest.TestCase):
    """Validates docs/projects-catalog.md, workspace/projects/README.md, and all 11 project READMEs."""

    @classmethod
    def setUpClass(cls) -> None:
        assert CATALOG_PATH.is_file(), f"Missing {CATALOG_PATH}"
        cls.catalog_text = CATALOG_PATH.read_text(encoding="utf-8")
        cls.catalog = _extract_catalog_json(cls.catalog_text)
        assert PROJECTS_OVERVIEW_PATH.is_file(), f"Missing {PROJECTS_OVERVIEW_PATH}"
        cls.overview_text = PROJECTS_OVERVIEW_PATH.read_text(encoding="utf-8")

    def test_01_catalog_structure_totals_and_two_month_subset(self) -> None:
        self.assertEqual(self.catalog.get("total_projects"), 11)
        self.assertEqual(self.catalog.get("total_hours"), 117)
        self.assertEqual(self.catalog.get("core_two_month_hours"), 20)
        self.assertEqual(
            self.catalog.get("core_two_month_ids"),
            [
                "01-stream-telemetry",
                "02-dispatch-pacing",
                "03-distributed-consensus",
            ],
        )
        self.assertEqual(
            self.catalog.get("week7_elective_ids"),
            [
                "08-wcoj-triangle-query-engine",
                "11-vector-ann-and-lsh-router",
            ],
        )

        projects: List[Dict[str, Any]] = self.catalog.get("projects", [])
        self.assertEqual(len(projects), 11)
        self.assertEqual(sum(int(p["hours"]) for p in projects), 117)

        by_id = {p["id"]: p for p in projects}
        core_ids = self.catalog["core_two_month_ids"]
        core_hours = sum(by_id[pid]["hours"] for pid in core_ids)
        self.assertEqual(core_hours, 20)
        self.assertLessEqual(core_hours, 30)

        core_tiers = {by_id[pid]["tier"] for pid in core_ids}
        self.assertIn("Foundational", core_tiers)
        self.assertIn("Intermediate", core_tiers)

        scenarios = self.catalog.get("workload_scenarios", {})
        self.assertIn("03-distributed-consensus", scenarios["3h"]["recommended_depth"])
        self.assertEqual(
            scenarios["4h"]["mandatory_core"],
            ["01-stream-telemetry", "02-dispatch-pacing", "03-distributed-consensus"],
        )
        for heavy in ("5h", "6h"):
            self.assertIn("08-wcoj-triangle-query-engine", scenarios[heavy]["recommended_depth"])
            self.assertIn("11-vector-ann-and-lsh-router", scenarios[heavy]["recommended_depth"])

        self.assertIn("docs/projects-catalog.md", self.overview_text)
        for p in projects:
            self.assertIn(p["id"], self.overview_text)

    def test_02_all_eleven_readmes_have_r8_metadata_headings_and_files(self) -> None:
        projects: List[Dict[str, Any]] = self.catalog["projects"]
        for p in projects:
            proj_dir = ROOT / p["dir"]
            readme_path = proj_dir / "README.md"
            self.assertTrue(readme_path.is_file(), f"Missing {readme_path}")
            text = readme_path.read_text(encoding="utf-8")

            with self.subTest(project=p["id"]):
                identifier = _parse_metadata_field(text, "Identifier")
                self.assertEqual(identifier, p["identifier"])

                tier = _parse_metadata_field(text, "Project Tier")
                self.assertIn(tier, VALID_TIERS)
                self.assertEqual(tier, p["tier"])

                diff = _parse_metadata_field(text, "Difficulty")
                self.assertRegex(diff, r"^Level [1-5]$")
                self.assertEqual(diff, p["level"])

                hours_str = _parse_metadata_field(text, "Estimated Hours")
                m_hrs = re.match(r"^(\d+)\s+hours?$", hours_str)
                self.assertIsNotNone(m_hrs, f"Invalid Estimated Hours format: {hours_str}")
                assert m_hrs is not None
                hrs = int(m_hrs.group(1))
                self.assertGreaterEqual(hrs, 4)
                self.assertLessEqual(hrs, 24)
                self.assertEqual(hrs, p["hours"])

                _parse_metadata_field(text, "Stage / Branch Alignment")
                _parse_metadata_field(text, "Two-Month Roadmap Subset")
                lang = _parse_metadata_field(text, "Language")
                self.assertIn("Python", lang)

                for heading_re in REQUIRED_R8_HEADINGS:
                    self.assertIsNotNone(
                        re.search(heading_re, text, flags=re.MULTILINE),
                        f"{p['id']} README missing heading matching {heading_re}",
                    )

                self.assertIn("100", text)
                self.assertNotRegex(text, re.compile(r"\b(?:Level|Nivel)\s*6\b", re.IGNORECASE))

                for rel_file_list in (p["sourceFiles"], p["testFiles"], p["benchmarkFiles"]):
                    for rel_file in rel_file_list:
                        full_path = ROOT / rel_file
                        self.assertTrue(full_path.is_file(), f"Missing referenced file: {full_path}")
                        rel_from_proj = full_path.relative_to(proj_dir).as_posix()
                        self.assertIn(
                            rel_from_proj,
                            text,
                            f"{p['id']} README must reference {rel_from_proj}",
                        )

    def test_03_zero_branch_drift_accurate_semantics_and_no_fabricated_claims(self) -> None:
        # 1. Zero stale branch labels or Level 6 anywhere across catalog & project files
        docs_to_scan = [CATALOG_PATH, PROJECTS_OVERVIEW_PATH] + sorted(
            PROJECTS_DIR.glob("*/README.md")
        )
        for doc in docs_to_scan:
            text = doc.read_text(encoding="utf-8")
            with self.subTest(doc=doc.relative_to(ROOT).as_posix()):
                self.assertNotRegex(
                    text,
                    re.compile(r"\b(?:Level|Nivel)\s*6\b", re.IGNORECASE),
                )
                for regex, label in FORBIDDEN_CLAIMS_REGEXES:
                    self.assertIsNone(
                        regex.search(text),
                        f"Forbidden {label} found in {doc.relative_to(ROOT)}",
                    )

        # Specific branch-drift and code-alignment fixes
        r01 = (PROJECTS_DIR / "01-stream-telemetry" / "README.md").read_text(encoding="utf-8")
        self.assertIn("0.001", r01)
        self.assertNotIn("Twitter/X", r01)

        r02 = (PROJECTS_DIR / "02-dispatch-pacing" / "README.md").read_text(encoding="utf-8")
        self.assertIn("DoorDash", r02)
        self.assertIn("Mixed-Integer Programming", r02)
        self.assertIn("Gurobi", r02)

        r03 = (PROJECTS_DIR / "03-distributed-consensus" / "README.md").read_text(encoding="utf-8")
        c03 = (PROJECTS_DIR / "03-distributed-consensus" / "consensus_engine.py").read_text(
            encoding="utf-8"
        )
        self.assertNotIn("Branch 07", r03)
        self.assertNotIn("Branch 07", c03)
        self.assertIn("03-distributed-systems-and-consensus", r03)

        r04 = (PROJECTS_DIR / "04-smt-solver" / "README.md").read_text(encoding="utf-8")
        c04 = (PROJECTS_DIR / "04-smt-solver" / "smt_engine.py").read_text(encoding="utf-8")
        self.assertNotIn("Branch 12", r04)
        self.assertNotIn("Branch 12", c04)
        self.assertIn("06-formal-verification-and-program-logics", r04)

        r06 = (PROJECTS_DIR / "06-quantum-error-correction" / "README.md").read_text(
            encoding="utf-8"
        )
        self.assertNotIn("Branch 06", r06)
        self.assertIn("04-quantum-computation-and-information", r06)

        for proj_slug in (
            "09-suffix-and-dp-sequence-engine",
            "10-egraph-and-polyhedral-optimizer",
            "11-vector-ann-and-lsh-router",
        ):
            r_text = (PROJECTS_DIR / proj_slug / "README.md").read_text(encoding="utf-8")
            self.assertNotIn("Candidate Branch", r_text)

        r09 = (PROJECTS_DIR / "09-suffix-and-dp-sequence-engine" / "README.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("O(n \\log n)", r09)
        self.assertIn("Kasai", r09)

        r11 = (PROJECTS_DIR / "11-vector-ann-and-lsh-router" / "README.md").read_text(
            encoding="utf-8"
        )
        for token in ("Block-Max WAND", "Johnson–Lindenstrauss", "HNSW", "robust_prune", "RRF"):
            self.assertIn(token, r11)


class TestM16AcademicContacts(unittest.TestCase):
    """Validates contacts/academic_contacts.{json,md} and the contact verification report."""

    @classmethod
    def setUpClass(cls) -> None:
        if not CONTACTS_JSON.is_file():
            raise unittest.SkipTest(
                "contacts/academic_contacts.json not yet created during concurrent Wave 1 execution"
            )
        cls.data = json.loads(CONTACTS_JSON.read_text(encoding="utf-8"))
        assert CONTACTS_MD.is_file(), f"Missing {CONTACTS_MD}"
        cls.contacts_md = CONTACTS_MD.read_text(encoding="utf-8")
        assert CONTACTS_REPORT_MD.is_file(), f"Missing {CONTACTS_REPORT_MD}"
        cls.report_md = CONTACTS_REPORT_MD.read_text(encoding="utf-8")

        study_data = json.loads(STUDY_PATH_JSON.read_text(encoding="utf-8"))
        cls.valid_study_ids = {n["id"] for n in study_data.get("nodes", [])}

    def test_01_active_contacts_living_status_and_required_fields(self) -> None:
        contacts = self.data.get("contacts", [])
        self.assertGreater(len(contacts), 0)
        seen_ids = set()

        required_keys = {
            "id",
            "name",
            "region",
            "country",
            "living_status",
            "living_status_evidence",
            "affiliation",
            "position",
            "research_group",
            "primary_branch_id",
            "branch_ids",
            "research_areas",
            "relevant_works",
            "email",
            "email_status",
            "email_source_url",
            "profiles",
            "outreach_guidance",
            "verification_date",
            "verification_sources",
        }

        for c in contacts:
            with self.subTest(contact=c.get("id")):
                self.assertTrue(required_keys.issubset(c.keys()), f"Missing keys in {c.get('id')}")
                self.assertNotIn(c["id"], seen_ids)
                seen_ids.add(c["id"])

                self.assertEqual(c["living_status"], "verified_living")
                self.assertTrue(str(c["living_status_evidence"]).strip())
                self.assertRegex(str(c["verification_date"]), r"^\d{4}-\d{2}-\d{2}$")

                sources = c["verification_sources"]
                self.assertIsInstance(sources, list)
                self.assertGreater(len(sources), 0)
                for src in sources:
                    self.assertTrue(
                        src.startswith(("http://", "https://")),
                        f"Invalid verification source URL: {src}",
                    )

                if self.valid_study_ids:
                    self.assertIn(c["primary_branch_id"], self.valid_study_ids)
                    self.assertGreater(len(c["branch_ids"]), 0)
                    for bid in c["branch_ids"]:
                        self.assertIn(bid, self.valid_study_ids)

    def test_02_zero_guessed_emails_and_valid_profile_identifiers(self) -> None:
        email_re = re.compile(r"^[^@\s\[\]]+@[^@\s\[\]]+\.[^@\s\[\]]+$")
        orcid_re = re.compile(r"^\d{4}-\d{4}-\d{4}-\d{3}[\dX]$")
        bad_tokens = ("...", "your_scholar_id", "TBD", "placeholder")

        for c in self.data.get("contacts", []):
            with self.subTest(contact=c["id"]):
                status = c["email_status"]
                self.assertIn(status, {"verified_public", "not_publicly_verified"})
                if status == "not_publicly_verified":
                    self.assertEqual(c["email"], "Email: Not publicly verified")
                    self.assertFalse(c["email_source_url"])
                else:
                    self.assertRegex(c["email"], email_re)
                    for obf in ("[at]", "[dot]", "(at)", "(dot)", "...", " "):
                        self.assertNotIn(obf, c["email"].lower())
                    src_url = c["email_source_url"]
                    self.assertIsInstance(src_url, str)
                    self.assertTrue(src_url.startswith(("http://", "https://")))

                profiles = c["profiles"]
                for k, v in profiles.items():
                    self.assertIsInstance(v, str)
                    for bad in bad_tokens:
                        self.assertNotIn(bad, v, f"Truncated/placeholder {k} in {c['id']}: {v}")
                if profiles.get("orcid") != "Not verified":
                    self.assertRegex(profiles["orcid"], orcid_re)
                if profiles.get("dblp") != "Not verified":
                    self.assertTrue(
                        profiles["dblp"].startswith(
                            ("https://dblp.org/", "https://dblp.uni-trier.de/")
                        )
                    )
                if profiles.get("google_scholar") != "Not verified":
                    self.assertTrue(
                        profiles["google_scholar"].startswith("https://scholar.google.")
                    )

    def test_03_excluded_candidates_disjoint_and_report_count_parity(self) -> None:
        contacts = self.data.get("contacts", [])
        excluded = self.data.get("excluded_candidates", [])
        self.assertGreater(len(excluded), 0)

        active_names = {c["name"].strip().lower() for c in contacts}
        for ex in excluded:
            self.assertNotIn(ex["name"].strip().lower(), active_names)
            self.assertIn(
                ex.get("exclusion_reason"),
                {"deceased", "unverified_living_status", "inactive", "emigrated"},
            )
            self.assertTrue(str(ex.get("evidence", "")).strip())

        for c in contacts:
            self.assertIn(c["name"], self.contacts_md)

        total_active = len(contacts)
        latam_count = sum(1 for c in contacts if "latam" in str(c["region"]).lower())
        intl_count = total_active - latam_count
        verified_emails = sum(1 for c in contacts if c["email_status"] == "verified_public")
        unverified_emails = total_active - verified_emails
        excluded_count = len(excluded)

        for label, count in (
            ("total_active", total_active),
            ("latam_count", latam_count),
            ("intl_count", intl_count),
            ("verified_emails", verified_emails),
            ("unverified_emails", unverified_emails),
            ("excluded_count", excluded_count),
        ):
            self.assertRegex(
                self.report_md,
                re.compile(rf"\b{count}\b"),
                f"Contact verification report missing count parity for {label}={count}",
            )


if __name__ == "__main__":
    unittest.main()
