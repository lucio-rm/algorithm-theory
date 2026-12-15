#!/usr/bin/env python3
"""
test_final_release_readiness.py
End-to-end release-readiness unit test suite verifying:
1. Canonical validators (structure, math syntax, HTML, 153-node DAG & 56-day roadmap,
   Yggdrasil AABB collision freedom, bibliography/ledger parity).
2. Two-Month Roadmap structural invariants (153/153 nodes, 56 days, 4 scenarios, zero placeholders).
3. Python algorithm edge-case & determinism hardening (composite modulus rejection in
   schwartz_zippel_witness, deterministic luby_mis_local under fixed seed, non-mutation checks).
4. Pedagogy hint hygiene (hints.md files do not leak multi-line `def ` reference implementations).
"""

import importlib.util
import json
import pathlib
import re
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load_module(rel_path: str, mod_name: str):
    path = ROOT / rel_path
    spec = importlib.util.spec_from_file_location(mod_name, str(path))
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    sys.modules[mod_name] = mod
    spec.loader.exec_module(mod)
    return mod


class TestFinalReleaseReadiness(unittest.TestCase):
    def _run_script(self, rel_script: str, extra_args=None) -> subprocess.CompletedProcess:
        cmd = [sys.executable, "-B", str(ROOT / rel_script)] + (extra_args or [])
        return subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True, check=False)

    def test_validate_structure_passes(self):
        proc = self._run_script("scripts/validate_structure.py")
        self.assertEqual(proc.returncode, 0, f"validate_structure failed:\n{proc.stdout}\n{proc.stderr}")

    def test_validate_math_syntax_passes(self):
        proc = self._run_script("scripts/validate_math_syntax.py")
        self.assertEqual(proc.returncode, 0, f"validate_math_syntax failed:\n{proc.stdout}\n{proc.stderr}")

    def test_validate_html_passes(self):
        proc = self._run_script("scripts/validate_html.py")
        self.assertEqual(proc.returncode, 0, f"validate_html failed:\n{proc.stdout}\n{proc.stderr}")

    def test_validate_master_journey_and_roadmap_passes(self):
        proc = self._run_script("scripts/validate_master_journey.py")
        self.assertEqual(proc.returncode, 0, f"validate_master_journey failed:\n{proc.stdout}\n{proc.stderr}")
        self.assertIn("153/153 nodes", proc.stdout)
        self.assertIn("56/56 roadmap days", proc.stdout)

    def test_verify_yggdrasil_collisions_passes(self):
        proc = self._run_script("scripts/verify_yggdrasil_collisions.py")
        self.assertEqual(proc.returncode, 0, f"verify_yggdrasil_collisions failed:\n{proc.stdout}\n{proc.stderr}")
        self.assertIn("154 tree nodes", proc.stdout)

    def test_sync_bib_and_ledger_passes(self):
        proc = self._run_script("scripts/sync_bib_and_ledger.py", ["--check"])
        self.assertEqual(proc.returncode, 0, f"sync_bib_and_ledger failed:\n{proc.stdout}\n{proc.stderr}")

    def test_two_month_roadmap_json_invariants(self):
        rm = json.loads((ROOT / "data" / "two-month-roadmap.json").read_text(encoding="utf-8"))
        sp = json.loads((ROOT / "data" / "study-path.json").read_text(encoding="utf-8"))
        self.assertEqual(len(sp["nodes"]), 153)
        self.assertEqual(len(rm["days"]), 56)
        self.assertEqual(len(rm["weeks"]), 8)
        self.assertEqual(len(rm["scenarios"]), 4)
        self.assertEqual(len(rm["finalAssessment"]["dimensions"]), 9)

        covered = [nid for d in rm["days"] for nid in d["nodeIds"]]
        self.assertEqual(len(covered), 153)
        self.assertEqual(set(covered), {n["id"] for n in sp["nodes"]})

        # Confirm zero deprecated rarity / rarityScore fields in study-path.json
        for n in sp["nodes"]:
            self.assertNotIn("rarity", n)
            self.assertNotIn("rarityScore", n)
            self.assertIn("learningLevel", n)
            self.assertIn("levelNumeric", n)

    def test_contacts_and_student_notebooks_synced(self):
        cdata = json.loads((ROOT / "contacts" / "academic_contacts.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(cdata["contacts"]), 115)
        world_regions = {c.get("world_region") for c in cdata["contacts"] if c.get("world_region")}
        countries = {c.get("country") for c in cdata["contacts"] if c.get("country")}
        self.assertGreaterEqual(len(world_regions), 7, f"Expected all 7 world macro-regions, got {world_regions}")
        self.assertGreaterEqual(len(countries), 25, f"Expected >= 25 distinct countries, got {len(countries)}")
        algcomp_contacts = [c["id"] for c in cdata["contacts"] if "03-algcomp" in c.get("branch_ids", [])]
        distgraph_contacts = [c["id"] for c in cdata["contacts"] if "03-distgraph" in c.get("branch_ids", [])]
        self.assertGreaterEqual(len(algcomp_contacts), 5)
        self.assertGreaterEqual(len(distgraph_contacts), 8)

        notebooks = list((ROOT / "workspace" / "my-solutions").rglob("*.md"))
        # 52 topic notebooks + 1 README.md = 53 markdown files
        topic_notebooks = [p for p in notebooks if p.name != "README.md"]
        self.assertEqual(len(topic_notebooks), 52)
        self.assertTrue((ROOT / "workspace/my-solutions/03-beyond-tda/03.26-algebraic-complexity-and-tensor-rank.md").is_file())
        self.assertTrue((ROOT / "workspace/my-solutions/03-beyond-tda/03.27-distributed-and-parallel-graph-algorithms.md").is_file())

    def test_branch_26_and_27_hardening(self):
        alg = load_module(
            "03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/algebraic_complexity.py",
            "branch26_algcomp_release",
        )
        # Composite modulus must raise ValueError (Schwartz-Zippel requires an integral domain / prime field)
        with self.assertRaises(ValueError):
            alg.schwartz_zippel_witness(lambda x: (x[0] * x[1]) % 6, degree=2, num_vars=2, modulus=6)
        # Prime modulus <= degree must also raise ValueError
        with self.assertRaises(ValueError):
            alg.schwartz_zippel_witness(lambda x: x[0] % 3, degree=3, num_vars=1, modulus=3)
        # Valid prime modulus > degree finds witness cleanly
        witness = alg.schwartz_zippel_witness(lambda x: (x[0] - x[1]) % 101, degree=1, num_vars=2, modulus=101, seed=7)
        self.assertIsNotNone(witness)

        dg = load_module(
            "03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms/distributed_graph_algorithms.py",
            "branch27_distgraph_release",
        )
        edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (0, 3), (1, 4)]
        edges_copy = list(edges)
        mis1, r1 = dg.luby_mis_local(6, edges, seed=123)
        mis2, r2 = dg.luby_mis_local(6, edges, seed=123)
        self.assertEqual(mis1, mis2)
        self.assertEqual(r1, r2)
        self.assertEqual(edges, edges_copy)  # Non-mutation check

    def test_hints_files_do_not_dump_full_python_solutions(self):
        hint_files = sorted(ROOT.rglob("hints.md"))
        self.assertGreaterEqual(len(hint_files), 27)
        for hf in hint_files:
            text = hf.read_text(encoding="utf-8")
            # Ensure no full multi-line python function solution dumps appear in hints.md
            py_blocks = re.findall(r"```python\s*\n(.*?)```", text, flags=re.DOTALL)
            for blk in py_blocks:
                self.assertNotIn("def ", blk, f"Hint file leaks Python function definition: {hf.relative_to(ROOT)}")


if __name__ == "__main__":
    unittest.main()
