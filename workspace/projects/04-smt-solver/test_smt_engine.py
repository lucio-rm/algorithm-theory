"""
Unit Tests for SMT DPLL(T) Decision Procedure Engine
===================================================

Validates:
1. Pure Linear Real Arithmetic (LRA) polyhedral feasibility
2. Infeasible linear systems (detecting UNSAT certificates via Simplex)
3. Mixed Boolean-LRA combinations (DPLL(T) theory lemma learning)
4. Unsatisfiable SMT formulas where theory conflicts refute all propositional models
"""

from fractions import Fraction
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from smt_engine import DPLLTSmtSolver, ExactRationalSimplexLRA, LinearConstraint


class TestSMTEngine(unittest.TestCase):

    def test_pure_lra_feasible(self):
        """Verify feasible linear system: 2x + y <= 4, x - y <= 1, x >= 0, y >= 0."""
        c1 = LinearConstraint.create(1, {"x": 2, "y": 1}, "<=", 4)
        c2 = LinearConstraint.create(2, {"x": 1, "y": -1}, "<=", 1)
        c3 = LinearConstraint.create(3, {"x": 1}, ">=", 0)
        c4 = LinearConstraint.create(4, {"y": 1}, ">=", 0)

        simplex = ExactRationalSimplexLRA([c1, c2, c3, c4])
        is_sat, model, _ = simplex.check_feasibility()
        self.assertTrue(is_sat, "Feasible polyhedron falsely reported UNSAT.")
        self.assertIsNotNone(model)
        # Verify model satisfies constraints
        x, y = model["x"], model["y"]
        self.assertLessEqual(2 * x + y, Fraction(4))
        self.assertLessEqual(x - y, Fraction(1))
        self.assertGreaterEqual(x, Fraction(0))
        self.assertGreaterEqual(y, Fraction(0))

    def test_pure_lra_infeasible(self):
        """Verify infeasible linear system: x <= 1 and x >= 2."""
        c1 = LinearConstraint.create(1, {"x": 1}, "<=", 1)
        c2 = LinearConstraint.create(2, {"x": 1}, ">=", 2)

        simplex = ExactRationalSimplexLRA([c1, c2])
        is_sat, model, conflict = simplex.check_feasibility()
        self.assertFalse(is_sat, "Infeasible system falsely reported SAT.")
        self.assertIn(1, conflict)
        self.assertIn(2, conflict)

    def test_smt_dpll_t_satisfiable(self):
        """Verify SMT formula: (x <= 1 or y >= 3) and (x + y <= 2) and (x >= 0) and (y >= 0).

        Theory: if y >= 3, then x + y >= 3 > 2 (conflict).
        So propositional solver must pick x <= 1, satisfying with e.g. x=0, y=0.
        """
        smt = DPLLTSmtSolver()
        # Atom 1: x <= 1
        smt.add_linear_constraint(1, {"x": 1}, "<=", 1)
        # Atom 2: y >= 3
        smt.add_linear_constraint(2, {"y": 1}, ">=", 3)
        # Atom 3: x + y <= 2
        smt.add_linear_constraint(3, {"x": 1, "y": 1}, "<=", 2)
        # Atom 4: x >= 0
        smt.add_linear_constraint(4, {"x": 1}, ">=", 0)
        # Atom 5: y >= 0
        smt.add_linear_constraint(5, {"y": 1}, ">=", 0)

        # Clauses: (1 or 2) and (3) and (4) and (5)
        smt.add_clause([1, 2])
        smt.add_clause([3])
        smt.add_clause([4])
        smt.add_clause([5])

        is_sat, model, _ = smt.solve()
        self.assertTrue(is_sat, "Satisfiable SMT formula falsely reported UNSAT.")
        self.assertIsNotNone(model)
        x, y = model["x"], model["y"]
        self.assertLessEqual(x + y, Fraction(2))
        self.assertGreaterEqual(x, Fraction(0))
        self.assertGreaterEqual(y, Fraction(0))
        # At least one of x <= 1 or y >= 3 must hold
        self.assertTrue(x <= Fraction(1) or y >= Fraction(3))

    def test_smt_dpll_t_unsatisfiable(self):
        """Verify UNSAT SMT formula: (x >= 2 or y >= 3) and (x + y <= 1) and (x >= 0) and (y >= 0).

        Both disjuncts x >= 2 and y >= 3 contradict x + y <= 1 when x, y >= 0.
        DPLL(T) should refute both branches via theory lemmas and report UNSAT.
        """
        smt = DPLLTSmtSolver()
        smt.add_linear_constraint(1, {"x": 1}, ">=", 2)
        smt.add_linear_constraint(2, {"y": 1}, ">=", 3)
        smt.add_linear_constraint(3, {"x": 1, "y": 1}, "<=", 1)
        smt.add_linear_constraint(4, {"x": 1}, ">=", 0)
        smt.add_linear_constraint(5, {"y": 1}, ">=", 0)

        smt.add_clause([1, 2])
        smt.add_clause([3])
        smt.add_clause([4])
        smt.add_clause([5])

        is_sat, _, _ = smt.solve()
        self.assertFalse(is_sat, "Unsatisfiable SMT formula falsely reported SAT.")


if __name__ == "__main__":
    unittest.main()
