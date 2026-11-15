"""
Master Test Suite for Practical Projects
========================================

Discovers and runs all test suites across practical projects:
- Project 01: Sublinear Streaming Telemetry
- Project 02: Dual Budget Pacing & Bipartite Matching
- Project 03: Fault-Tolerant Distributed Consensus Engine
- Project 04: SMT DPLL(T) Decision Procedure Engine
- Project 05: Spectral Graph Partitioning & Semidefinite Max-Cut Relaxation Engine
- Project 06: Quantum Stabilizer Code & Topological Surface Code Fault-Tolerance Engine
- Project 07: Randomized Numerical Linear Algebra (RandNLA) Sketching Engine
- Project 08: Worst-Case Optimal Join (WCOJ) Triangle & Cyclic Query Engine
"""

import importlib.util
import math
import pathlib
import sys
import unittest


_PROJECTS_ROOT = pathlib.Path(__file__).resolve().parent


def _load_project_module(subdir: str, alias: str):
    module_path = _PROJECTS_ROOT / subdir / "project.py"
    spec = importlib.util.spec_from_file_location(alias, module_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load spec for {module_path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[alias] = module
    spec.loader.exec_module(module)
    return module


p07 = _load_project_module("07-randnla-sketch-engine", "project_07_randnla")
p08 = _load_project_module("08-wcoj-triangle-query-engine", "project_08_wcoj")


class TestProject07RandNLA(unittest.TestCase):
    """Verification tests for Capstone Project 07 (RandNLA Sketching Engine)."""

    def test_countsketch_unbiased_inner_product_and_sparse_coo(self) -> None:
        u = [float((i % 7) - 3) * 0.5 for i in range(120)]
        v = [float(((i * 3) % 5) - 2) * 0.4 for i in range(120)]
        exact = p07.dot(u, v)

        estimates = [
            p07.CountSketchEmbedder(120, 48, seed=s).estimate_inner_product(u, v)
            for s in range(1, 121)
        ]
        mean_est = sum(estimates) / len(estimates)
        self.assertLess(abs(mean_est - exact), 1.5)

        dense = [[0.0] * 5 for _ in range(60)]
        entries = [(0, 1, 2.5), (12, 4, -1.25), (37, 0, 3.0), (59, 3, -0.75)]
        for r, c, val in entries:
            dense[r][c] = val

        cs = p07.CountSketchEmbedder(60, 16, seed=99)
        from_dense = cs.sketch_matrix(dense)
        from_coo = cs.sketch_sparse_coo(5, entries)
        for i in range(16):
            for j in range(5):
                self.assertAlmostEqual(from_dense[i][j], from_coo[i][j], places=12)

    def test_srht_fwht_parseval_and_padding(self) -> None:
        x = [math.sin(0.3 * i + 0.1) for i in range(64)]
        norm_sq_x = p07.dot(x, x)
        y = p07.SRHTEmbedder.fwht_inplace(x[:])
        norm_sq_y = p07.dot(y, y)
        self.assertAlmostEqual(norm_sq_y, 64.0 * norm_sq_x, places=9)

        # Non-power-of-two length (m=300 -> padded_m=512)
        srht = p07.SRHTEmbedder(num_rows=300, sketch_dim=140, seed=17)
        self.assertEqual(srht.padded_m, 512)
        vec = [math.cos(0.11 * i) for i in range(300)]
        exact_norm = p07.vec_norm(vec)
        sketched_norm = p07.vec_norm(srht.sketch_vector(vec))
        self.assertGreater(sketched_norm, 0.70 * exact_norm)
        self.assertLess(sketched_norm, 1.30 * exact_norm)

    def test_sketched_ols_and_preconditioned_cg_accuracy(self) -> None:
        A, b, _ = p07._generate_overdetermined_ols_instance(m=600, d=8, noise_std=0.05, seed=11)
        exact = p07.solve_exact_ols_qr(A, b)
        cs_ols = p07.solve_sketched_ols(A, b, sketch_dim=140, method="countsketch", seed=42)
        srht_ols = p07.solve_sketched_ols(A, b, sketch_dim=140, method="srht", seed=42)

        self.assertGreaterEqual(cs_ols.residual_norm, exact.residual_norm - 1e-10)
        self.assertLessEqual(cs_ols.residual_norm, 1.15 * exact.residual_norm)
        self.assertGreaterEqual(srht_ols.residual_norm, exact.residual_norm - 1e-10)
        self.assertLessEqual(srht_ols.residual_norm, 1.15 * exact.residual_norm)

        for method in ("srht", "countsketch"):
            prec = p07.solve_sketch_and_precondition_ols(
                A, b, sketch_dim=140, method=method, tol=1e-10, max_iter=60, seed=42
            )
            self.assertAlmostEqual(prec.residual_norm, exact.residual_norm, places=8)
            max_coeff_diff = max(
                abs(a - c) for a, c in zip(prec.coefficients, exact.coefficients)
            )
            self.assertLess(max_coeff_diff, 1e-7)

    def test_randomized_svd_eckart_young_and_orthonormality(self) -> None:
        A = p07._generate_spiked_matrix(m=48, n=32, rank=4, tail_decay=0.35, seed=23)
        exact_spec, exact_frob = p07.eckart_young_errors(A, 4)

        rsvd_q0 = p07.randomized_svd(A, target_rank=4, oversampling=6, power_iterations=0, seed=7)
        rsvd_q2 = p07.randomized_svd(A, target_rank=4, oversampling=6, power_iterations=2, seed=7)

        # Verify orthonormal factors U^T U = I_4 and V_T V_T^T = I_4
        utu = p07.matmul(p07.transpose(rsvd_q2.U), rsvd_q2.U)
        vvt = p07.matmul(rsvd_q2.V_T, p07.transpose(rsvd_q2.V_T))
        for i in range(4):
            for j in range(4):
                target = 1.0 if i == j else 0.0
                self.assertAlmostEqual(utu[i][j], target, places=8)
                self.assertAlmostEqual(vvt[i][j], target, places=8)

        spec_q2 = rsvd_q2.spectral_error(A)
        frob_q2 = rsvd_q2.frobenius_error(A)
        self.assertLessEqual(spec_q2, 1.02 * exact_spec + 1e-9)
        self.assertLessEqual(frob_q2, 1.02 * exact_frob + 1e-9)
        self.assertLessEqual(spec_q2, rsvd_q0.spectral_error(A) + 1e-9)


class TestProject08WCOJ(unittest.TestCase):
    """Verification tests for Capstone Project 08 (WCOJ Leapfrog Triejoin Engine)."""

    def test_trie_iterator_seek_and_leapfrog_primitives(self) -> None:
        rel1 = p08.SortedRelationTrie("R1", ["A"], [(x,) for x in (1, 3, 5, 7, 11, 15, 30)])
        rel2 = p08.SortedRelationTrie("R2", ["A"], [(x,) for x in (2, 3, 6, 7, 11, 20, 30)])
        rel3 = p08.SortedRelationTrie("R3", ["A"], [(x,) for x in (0, 3, 7, 9, 11, 12, 30)])

        it_single = p08.TrieIterator(rel1)
        it_single.seek(4)
        self.assertEqual(it_single.key(), 5)
        it_single.seek(15)
        self.assertEqual(it_single.key(), 15)
        it_single.seek(99)
        self.assertTrue(it_single.at_end())

        its = [p08.TrieIterator(r) for r in (rel1, rel2, rel3)]
        state = p08.leapfrog_init(its)
        self.assertFalse(state.at_end)
        self.assertEqual(state.iterators[state.p].key(), 3)

        p08.leapfrog_seek(state, 8)
        self.assertFalse(state.at_end)
        self.assertEqual(state.iterators[state.p].key(), 11)

        p08.leapfrog_next(state)
        self.assertFalse(state.at_end)
        self.assertEqual(state.iterators[state.p].key(), 30)

        p08.leapfrog_next(state)
        self.assertTrue(state.at_end)

    def test_wcoj_matches_hash_join_on_triangles_and_4cycles(self) -> None:
        # Directed K_4 gives 4*3*2 = 24 triangles
        k4_edges = [(u, v) for u in range(4) for v in range(4) if u != v]
        w_res, w_m = p08.triangle_query_wcoj(k4_edges, k4_edges, k4_edges)
        b_res, _ = p08.triangle_query_binary_hash(k4_edges, k4_edges, k4_edges)
        self.assertEqual(len(w_res), 24)
        self.assertEqual(set(w_res), set(b_res))
        self.assertEqual(w_m.intermediate_tuples_materialized, 0)

        # Asymmetric directed cyclic 4-cycle Q_C4(A,B,C,D)
        r_ab = [(1, 10), (1, 11), (2, 10), (3, 12)]
        s_bc = [(10, 100), (10, 101), (11, 101), (12, 102)]
        t_cd = [(100, 1000), (101, 1000), (101, 1001)]
        u_ad = [(1, 1000), (2, 1000), (2, 1001), (3, 1002)]

        trie_engine = p08.LeapfrogTrieJoin(
            ["A", "B", "C", "D"],
            [
                p08.SortedRelationTrie("R", ["A", "B"], r_ab),
                p08.SortedRelationTrie("S", ["B", "C"], s_bc),
                p08.SortedRelationTrie("T", ["C", "D"], t_cd),
                p08.SortedRelationTrie("U", ["A", "D"], u_ad),
            ],
        )
        c4_wcoj, c4_wm = trie_engine.execute()
        c4_bhj, _ = p08.execute_binary_hash_join_plan(
            [
                p08.RelationTable("R", ("A", "B"), tuple(r_ab)),
                p08.RelationTable("S", ("B", "C"), tuple(s_bc)),
                p08.RelationTable("T", ("C", "D"), tuple(t_cd)),
                p08.RelationTable("U", ("A", "D"), tuple(u_ad)),
            ],
            ["A", "B", "C", "D"],
        )
        self.assertEqual(set(c4_wcoj), set(c4_bhj))
        self.assertEqual(len(c4_wcoj), 6)
        self.assertEqual(c4_wm.intermediate_tuples_materialized, 0)

    def test_adversarial_star_and_lollipop_zero_blowup(self) -> None:
        star_edges = p08.build_adversarial_star_graph(num_leaves=80)
        w_star, wm_star = p08.triangle_query_wcoj(star_edges, star_edges, star_edges)
        b_star, bm_star = p08.triangle_query_binary_hash(star_edges, star_edges, star_edges)
        self.assertEqual(w_star, [])
        self.assertEqual(b_star, [])
        self.assertEqual(wm_star.intermediate_tuples_materialized, 0)
        self.assertGreaterEqual(bm_star.intermediate_tuples_materialized, 80 * 80)

        lolli = p08.build_adversarial_lollipop_graph(star_leaves=120, clique_size=11)
        m = len(lolli)
        agm, _ = p08.compute_agm_bound(
            ["A", "B", "C"],
            [("R", ["A", "B"], m), ("S", ["B", "C"], m), ("T", ["A", "C"], m)],
        )
        w_lol, wm_lol = p08.triangle_query_wcoj(lolli, lolli, lolli)
        b_lol, bm_lol = p08.triangle_query_binary_hash(lolli, lolli, lolli)
        self.assertEqual(set(w_lol), set(b_lol))
        self.assertEqual(len(w_lol), 6 * math.comb(11, 3))
        self.assertLessEqual(len(w_lol), agm + 1e-6)
        self.assertEqual(wm_lol.intermediate_tuples_materialized, 0)
        self.assertGreaterEqual(bm_lol.intermediate_tuples_materialized, 120 * 120)

    def test_symmetric_three_hub_and_agm_bound(self) -> None:
        R, S, T = p08.build_three_hub_adversarial_relations(k=100)
        w_res, w_m = p08.triangle_query_wcoj(R, S, T)
        self.assertEqual(w_res, [])
        self.assertEqual(w_m.intermediate_tuples_materialized, 0)

        tab_r = p08.RelationTable("R", ("A", "B"), tuple(R))
        tab_s = p08.RelationTable("S", ("B", "C"), tuple(S))
        tab_t = p08.RelationTable("T", ("A", "C"), tuple(T))
        for order in (
            [tab_r, tab_s, tab_t],
            [tab_s, tab_t, tab_r],
            [tab_r, tab_t, tab_s],
        ):
            res, m_bhj = p08.execute_binary_hash_join_plan(order, ["A", "B", "C"])
            self.assertEqual(res, [])
            self.assertGreaterEqual(m_bhj.intermediate_tuples_materialized, 100 * 100)

        agm_asym, cover = p08.compute_agm_bound(
            ["A", "B", "C"],
            [("R", ["A", "B"], 100), ("S", ["B", "C"], 400), ("T", ["A", "C"], 900)],
        )
        self.assertAlmostEqual(agm_asym, 6000.0, places=4)
        self.assertAlmostEqual(cover["R"], 0.5, places=4)
        self.assertAlmostEqual(cover["S"], 0.5, places=4)
        self.assertAlmostEqual(cover["T"], 0.5, places=4)


def load_tests(loader, standard_tests, pattern):
    suite = unittest.TestSuite()
    suite.addTests(standard_tests)
    root_dir = pathlib.Path(__file__).resolve().parent

    for test_file in sorted(root_dir.glob("*/test_*.py")):
        dir_str = str(test_file.parent)
        if dir_str not in sys.path:
            sys.path.insert(0, dir_str)
        mod_name = test_file.stem
        # Import module and load its test cases
        try:
            mod = __import__(mod_name)
            suite.addTests(loader.loadTestsFromModule(mod))
        except Exception as e:
            print(f"Error loading {test_file}: {e}", file=sys.stderr)
            raise

    return suite


if __name__ == "__main__":
    unittest.main()
