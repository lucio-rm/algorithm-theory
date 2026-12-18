"""
Unit test suite covering Stage 03 Branches 20..25 and the 145-node Canonical Study DAG.
Pure Python standard library only.
"""

import importlib.util
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _load_module(mod_name: str, file_path: pathlib.Path):
    spec = importlib.util.spec_from_file_location(mod_name, file_path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[mod_name] = mod
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


class TestBranches20To25(unittest.TestCase):
    def test_branch_20_compilers_and_polyhedral(self):
        mod_path = ROOT / "03-beyond-tda" / "branches" / "20-compilers-and-polyhedral-optimization" / "compilers_and_polyhedral.py"
        mod = _load_module("branch_20_compilers", mod_path)
        mod.run_self_tests()

        # Verify EGraph congruence closure merges equivalent expressions cleanly
        eg = mod.EGraph()
        a = eg.add_enode("sym_a")
        two = eg.add_enode("const_2")
        mul = eg.add_enode("mul", (a, two))
        shl = eg.add_enode("shl1", (a,))
        eg.merge(mul, shl)
        eg.rebuild()
        self.assertEqual(eg.find(mul), eg.find(shl))

    def test_branch_21_ir_and_vector_search(self):
        mod_path = ROOT / "03-beyond-tda" / "branches" / "21-information-retrieval-and-vector-search" / "ir_and_vector_search.py"
        mod = _load_module("branch_21_ir", mod_path)
        mod.run_self_tests()

        # Verify BM25 dynamic pruning matches exhaustive top-k exactly
        idx = mod.InvertedBM25Index()
        docs = [
            "suffix array induced sorting linear construction".split(),
            "inverted index block max wand dynamic pruning".split(),
            "approximate nearest neighbor proximity graph hnsw".split(),
            "block max wand dynamic top k retrieval ranking".split(),
        ]
        idx.build(docs)
        exact, _ = idx.search_exhaustive("block max wand pruning".split(), k=2)
        bmw, _ = idx.search_bmw("block max wand pruning".split(), k=2)
        self.assertEqual([d for _, d in exact], [d for _, d in bmw])

    def test_branch_22_networks_and_routing(self):
        mod_path = ROOT / "03-beyond-tda" / "branches" / "22-computer-networks-and-routing-algebras" / "networks_and_routing.py"
        mod = _load_module("branch_22_networks", mod_path)
        mod.run_self_tests()

        # Verify Bad Gadget has no stable BGP paths whereas Good Gadget converges
        bad = mod.bad_gadget_spp()
        good = mod.good_gadget_spp()
        self.assertEqual(len(bad.find_all_stable_paths()), 0)
        self.assertGreaterEqual(len(good.find_all_stable_paths()), 1)

    def test_branch_23_scicomp_and_pde_solvers(self):
        mod_path = ROOT / "03-beyond-tda" / "branches" / "23-scientific-computing-and-pde-solvers" / "scicomp_and_pde_solvers.py"
        mod = _load_module("branch_23_scicomp", mod_path)
        mod.run_self_tests()

        # Verify Xu-Zikatanov two-grid identity holds to machine precision on 1D Poisson
        A = mod.poisson_1d_matrix(15)
        n = A.n_rows
        nc = n // 2
        P_rows = [{} for _ in range(n)]
        for j in range(nc):
            c_idx = 2 * j + 1
            P_rows[c_idx][j] = 1.0
            P_rows[c_idx - 1][j] = P_rows[c_idx - 1].get(j, 0.0) + 0.5
            P_rows[c_idx + 1][j] = P_rows[c_idx + 1].get(j, 0.0) + 0.5
        P = mod.SparseMatrix(n, nc, P_rows)
        lhs, rhs, c0_xz = mod.verify_xz_two_grid_identity(A, P)
        self.assertLess(abs(lhs - rhs), 1e-4)
        self.assertGreaterEqual(c0_xz, 1.0)
        self.assertLess(lhs, 1.0)

    def test_branch_24_parallel_and_cache_oblivious(self):
        mod_path = ROOT / "03-beyond-tda" / "branches" / "24-parallel-and-cache-oblivious-algorithms" / "parallel_and_cache_oblivious.py"
        mod = _load_module("branch_24_parallel", mod_path)
        mod.run_self_tests()

        # Verify Blelloch exclusive scan matches reference prefix sums
        arr = [3, 1, 7, 0, 4, 1, 6, 3]
        scanned, stats = mod.blelloch_exclusive_scan(arr)
        self.assertEqual(scanned, [0.0, 3.0, 4.0, 11.0, 11.0, 15.0, 16.0, 22.0])
        self.assertLessEqual(stats["span_steps"], 2 * 3 + 2)

    def test_branch_25_strings_and_suffix_structures(self):
        mod_path = ROOT / "03-beyond-tda" / "branches" / "25-string-algorithms-and-suffix-structures" / "string_algorithms.py"
        mod = _load_module("branch_25_strings", mod_path)
        mod._run_self_tests()

        text = "mississippi"
        sa = mod.sais_suffix_array(text)
        self.assertEqual(sa, sorted(range(len(text)), key=lambda i: text[i:]))
        lce = mod.LCEIndex(text)
        self.assertEqual(lce.lce(1, 4), 4)
        self.assertEqual(lce.lce(2, 5), 3)
        bwt, p_idx = mod.bwt_transform("banana", sentinel="$")
        self.assertEqual(mod.bwt_inverse(bwt, primary_index=p_idx, sentinel="$"), "banana")

    def test_master_study_journey_dag_and_anchors(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import validate_master_journey
        ok, errors, summary = validate_master_journey.validate(verbose=False)
        self.assertTrue(ok, f"Master study journey validation errors: {errors}")
        self.assertGreaterEqual(summary["totalNodes"], 145)
        self.assertEqual(summary["level5Assignments"], 18)
        self.assertEqual(summary["level6Dossiers"], 18)


if __name__ == "__main__":
    unittest.main()
