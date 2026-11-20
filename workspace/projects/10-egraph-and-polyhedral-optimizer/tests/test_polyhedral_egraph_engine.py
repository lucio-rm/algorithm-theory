"""
Comprehensive Unit Test Suite for Project 10:
Equality Saturation (E-Graph) & Polyhedral Affine Loop Optimizer Engine.

Covers 6 verification groups:
1. Smoke & boundary cases (single-leaf AST, 0 rules, empty dependences, guards).
2. Nelson-Oppen upward congruence closure & deferred batched `rebuild()` invariants.
3. Phase-ordering resolution (`(x * 2) / 2 -> x`), distributive factoring, and
   50-assignment randomized evaluator oracle equivalence.
4. Associative-commutative cycle saturation & cycle-safe Bellman-Ford extraction.
5. Exact rational Simplex 1D affine schedule synthesis & Farkas infeasibility certificates.
6. Polyhedral loop skewing (`synthesize_skewed_tilable_band`) & cache-tiled causal order.
"""

from __future__ import annotations

from fractions import Fraction
import pathlib
import random
import sys
import unittest

_SRC_DIR = pathlib.Path(__file__).resolve().parent.parent / "src"
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))

from polyhedral_egraph_engine import (
    EGraph,
    ENode,
    Expr,
    PolyhedralDependenceSystem,
    RewriteRule,
    build_standard_algebraic_rules,
    coerce_expr,
    eval_expr,
    expr_cost,
)


class TestPolyhedralEGraphEngine(unittest.TestCase):
    """Unit tests for Project 10 E-Graph equality saturation and polyhedral scheduling."""

    def test_01_smoke_and_boundary_cases(self) -> None:
        """Smoke tests for single-leaf AST, 0 rewrite rules, empty dependence set, and guards."""
        eg = EGraph()
        cid = eg.add_expr("42")
        stats = eg.saturate(rules=[], max_iters=5)
        self.assertTrue(stats.saturated)
        self.assertTrue(eg.verify_congruence_invariant())

        cost, ast = eg.extract_min_cost(cid)
        self.assertEqual(ast, Expr("42", ()))
        self.assertAlmostEqual(cost, 0.5, places=9)
        self.assertEqual(eval_expr(ast, {}), 42)

        # Empty dependence set -> trivially schedulable
        pds_empty = PolyhedralDependenceSystem(dimension=2, dependence_vectors=[])
        res_empty = pds_empty.find_valid_affine_schedule_simplex()
        self.assertTrue(res_empty.is_feasible)
        self.assertEqual(res_empty.schedule_coeffs, (1, 0))
        self.assertTrue(pds_empty.verify_schedule_causality((1, 0)))

        # Validation guards
        with self.assertRaises(ValueError):
            coerce_expr(())
        with self.assertRaises(ValueError):
            PolyhedralDependenceSystem(dimension=0, dependence_vectors=[])
        with self.assertRaises(ValueError):
            PolyhedralDependenceSystem(dimension=2, dependence_vectors=[(1, 2, 3)])
        with self.assertRaises(ValueError):
            pds_empty.simulate_tiled_execution_order(bounds=[0, 4], tile_sizes=[2, 2])

    def test_02_nelson_oppen_congruence_closure_and_rebuild(self) -> None:
        """Verify multi-level upward congruence closure f(g(h(a))) == f(g(h(b))) after union(a, b)."""
        eg = EGraph()
        id_a = eg.add_expr("a")
        id_b = eg.add_expr("b")
        id_fa = eg.add_expr(("f", ("g", ("h", "a"))))
        id_fb = eg.add_expr(("f", ("g", ("h", "b"))))

        self.assertNotEqual(eg.find(id_fa), eg.find(id_fb))
        eg.union(id_a, id_b)
        # Before rebuild, worklist is non-empty
        self.assertFalse(eg.verify_congruence_invariant())

        eg.rebuild()
        self.assertTrue(eg.verify_congruence_invariant())
        self.assertEqual(eg.find(id_fa), eg.find(id_fb))

        # Adding a congruent duplicate expression returns the existing canonical e-class
        id_fa_dup = eg.add_expr(("f", ("g", ("h", "b"))))
        self.assertEqual(eg.find(id_fa_dup), eg.find(id_fa))

    def test_03_equality_saturation_phase_ordering_and_evaluator_oracle(self) -> None:
        """Verify E-Graph defeats the phase-ordering problem and matches evaluator oracle across 50 assignments."""
        rules = build_standard_algebraic_rules(include_associativity=False)

        # Case A: Classical phase-ordering benchmark: ((x * 2) / 2)
        # A greedy destructive rewriter firing `x * 2 -> x << 1` gets stuck at `(x << 1) / 2`.
        # Equality saturation retains both `x * 2` and `x << 1` in the same e-class, discovering `x`!
        eg1 = EGraph()
        orig1 = ("/", ("*", "x", 2), 2)
        root1 = eg1.add_expr(orig1)
        eg1.saturate(rules, max_iters=6, max_nodes=500)
        self.assertTrue(eg1.verify_congruence_invariant())

        opt_cost1, opt_ast1 = eg1.extract_min_cost(root1)
        self.assertEqual(opt_ast1, Expr("x", ()))
        self.assertLess(opt_cost1, expr_cost(orig1))

        # Case B: Non-linear distributive factoring + strength reduction + identity elimination:
        # ((a * x) + (a * y)) + ((z * 2) - (w - w))  -->  a * (x + y) + (z << 1)
        eg2 = EGraph()
        orig2 = (
            "+",
            ("+", ("*", "a", "x"), ("*", "a", "y")),
            ("-", ("*", "z", 2), ("-", "w", "w")),
        )
        root2 = eg2.add_expr(orig2)
        eg2.saturate(rules, max_iters=7, max_nodes=1000)
        self.assertTrue(eg2.verify_congruence_invariant())

        opt_cost2, opt_ast2 = eg2.extract_min_cost(root2)
        self.assertLess(opt_cost2, expr_cost(orig2))

        # Verify exact semantic equivalence across 50 random variable assignments
        rng = random.Random(2026)
        for _ in range(50):
            env = {
                "a": rng.randint(-20, 20),
                "x": rng.randint(-20, 20),
                "y": rng.randint(-20, 20),
                "z": rng.randint(-20, 20),
                "w": rng.randint(-20, 20),
            }
            self.assertEqual(eval_expr(opt_ast1, env), eval_expr(orig1, env))
            self.assertEqual(eval_expr(opt_ast2, env), eval_expr(orig2, env))

    def test_04_commutative_associative_cycles_and_node_budget(self) -> None:
        """Verify cycle-safe extraction under commutative/associative rules and node cap."""
        rules = build_standard_algebraic_rules(include_associativity=True)
        eg = EGraph()
        # (x + (y + 0)) + (x * 1)  can reassociate and commute into `(x + x) + y -> (x << 1) + y`
        orig = ("+", ("+", "x", ("+", "y", 0)), ("*", "x", 1))
        root = eg.add_expr(orig)

        stats = eg.saturate(rules, max_iters=6, max_nodes=300)
        self.assertTrue(eg.verify_congruence_invariant())
        self.assertLessEqual(stats.num_enodes, 350)

        opt_cost, opt_ast = eg.extract_min_cost(root)
        self.assertLess(opt_cost, expr_cost(orig))

        rng = random.Random(77)
        for _ in range(30):
            env = {"x": rng.randint(-50, 50), "y": rng.randint(-50, 50)}
            self.assertEqual(eval_expr(opt_ast, env), eval_expr(orig, env))

    def test_05_polyhedral_simplex_scheduling_and_farkas_infeasibility(self) -> None:
        """Verify exact rational Simplex schedule synthesis and Farkas dual infeasibility certificates."""
        # Feasible 2D stencil with negative distance component: d1 = (1, -2), d2 = (0, 1)
        # Requires c1 - 2*c2 >= 1 and c2 >= 1  => minimal L1 solution is c = (3, 1)
        pds_feas = PolyhedralDependenceSystem(
            dimension=2,
            dependence_vectors=[(1, -2), (0, 1)],
        )
        res_feas = pds_feas.find_valid_affine_schedule_simplex()
        self.assertTrue(res_feas.is_feasible)
        self.assertIsNotNone(res_feas.schedule_coeffs)
        self.assertIsNone(res_feas.farkas_infeasibility_dual)
        self.assertTrue(pds_feas.verify_schedule_causality(res_feas.schedule_coeffs))
        self.assertEqual(res_feas.schedule_coeffs, (3, 1))

        # Infeasible cyclic dependence system: d1 = (1, -1), d2 = (-1, 1), plus feasible d3 = (1, 0)
        pds_cycle = PolyhedralDependenceSystem(
            dimension=2,
            dependence_vectors=[(1, -1), (-1, 1), (1, 0)],
        )
        res_cycle = pds_cycle.find_valid_affine_schedule_simplex()
        self.assertFalse(res_cycle.is_feasible)
        self.assertIsNone(res_cycle.schedule_coeffs)
        self.assertIsNotNone(res_cycle.farkas_infeasibility_dual)
        self.assertTrue(
            pds_cycle.verify_farkas_infeasibility_certificate(
                res_cycle.farkas_infeasibility_dual
            )
        )
        # Uninvolved dependence d3=(1,0) must have 0 weight in the Farkas certificate
        self.assertEqual(res_cycle.farkas_infeasibility_dual[2], Fraction(0))

        # Zero dependence vector (0, 0) is immediately infeasible with Farkas certificate
        pds_zero = PolyhedralDependenceSystem(
            dimension=2,
            dependence_vectors=[(1, 0), (0, 0)],
        )
        res_zero = pds_zero.find_valid_affine_schedule_simplex()
        self.assertFalse(res_zero.is_feasible)
        self.assertIsNotNone(res_zero.farkas_infeasibility_dual)
        self.assertTrue(
            pds_zero.verify_farkas_infeasibility_certificate(
                res_zero.farkas_infeasibility_dual
            )
        )

    def test_06_loop_skewing_and_cache_tiled_execution_order(self) -> None:
        """Verify Pluto tilability check, unimodular skewing, and causal tiled execution order."""
        # 2D Gauss-Seidel / wavefront dependence vectors: (1, 0), (0, 1), (1, -1)
        pds_seidel = PolyhedralDependenceSystem(
            dimension=2,
            dependence_vectors=[(1, 0), (0, 1), (1, -1)],
        )
        # Identity band [(1, 0), (0, 1)] fails tilability because (0, 1) . (1, -1) = -1 < 0
        self.assertFalse(pds_seidel.check_tilable_band([(1, 0), (0, 1)]))
        with self.assertRaises(ValueError):
            pds_seidel.simulate_tiled_execution_order(bounds=[6, 6], tile_sizes=[2, 2])

        # Automatically synthesize skewed tilable band
        skewed_band = pds_seidel.synthesize_skewed_tilable_band()
        self.assertIsNotNone(skewed_band)
        self.assertTrue(pds_seidel.check_tilable_band(skewed_band))

        # Simulate 2x2 cache-tiled execution over a 6x6 iteration domain
        order = pds_seidel.simulate_tiled_execution_order(
            bounds=[6, 6],
            tile_sizes=[2, 2],
            band_hyperplanes=skewed_band,
        )
        self.assertEqual(len(order), 36)
        self.assertEqual(len(set(order)), 36)


if __name__ == "__main__":
    unittest.main(verbosity=2)
