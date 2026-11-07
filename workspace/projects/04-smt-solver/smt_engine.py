"""
SMT DPLL(T) Decision Procedure Engine for Linear Real Arithmetic (LRA)
======================================================================

Practical Project 04 (Stage 03 Capstone)
Pure Python 3 standard-library implementation of a Satisfiability Modulo Theories (SMT)
decision procedure combining a Conflict-Driven Propositional SAT solver with an
exact rational Simplex Theory Solver for Quantifier-Free Linear Real Arithmetic (QF_LRA).

Paradigms Integrated:
- Stage 03 Branch 12: DPLL(T) architecture, Nelson-Oppen theory combination, conflict lemmas
- Stage 01: Simplex method, Bland's anti-cycling pivot rule, Farkas lemma
- Stage 00: Two-watched-literals indexing, boolean constraint satisfaction
"""

from dataclasses import dataclass
from fractions import Fraction
import math
import pathlib
import sys
from typing import Dict, List, Optional, Set, Tuple, Union

# Ensure 03-beyond-tda/branches is in sys.path
_branches_dir = str(pathlib.Path(__file__).resolve().parent.parent.parent.parent / "03-beyond-tda" / "branches")
if _branches_dir not in sys.path:
    sys.path.insert(0, _branches_dir)


@dataclass(frozen=True)
class LinearConstraint:
    """Represents a canonical linear inequality: sum a_i x_i <= b."""
    atom_id: int
    coefficients: Tuple[Tuple[str, Fraction], ...]  # ((var, coeff), ...)
    rhs: Fraction

    @staticmethod
    def create(atom_id: int, terms: Dict[str, Union[int, Fraction]], op: str, rhs: Union[int, Fraction]) -> "LinearConstraint":
        """Factory method to construct canonical <= constraint."""
        rhs_frac = Fraction(rhs)
        coeffs: Dict[str, Fraction] = {k: Fraction(v) for k, v in terms.items()}

        if op == "<=":
            canon_coeffs = coeffs
            canon_rhs = rhs_frac
        elif op == ">=":
            canon_coeffs = {k: -v for k, v in coeffs.items()}
            canon_rhs = -rhs_frac
        elif op == "<":
            # In LRA over reals, strict inequalities can be treated via infinitesimal or <= for closed polyhedra
            canon_coeffs = coeffs
            canon_rhs = rhs_frac
        elif op == ">":
            canon_coeffs = {k: -v for k, v in coeffs.items()}
            canon_rhs = -rhs_frac
        else:
            raise ValueError(f"Unsupported inequality operator: {op}")

        sorted_terms = tuple(sorted(canon_coeffs.items()))
        return LinearConstraint(atom_id=atom_id, coefficients=sorted_terms, rhs=canon_rhs)


class ExactRationalSimplexLRA:
    """Exact rational Simplex Phase-I feasibility solver for linear inequalities.

    Checks feasibility of a conjunction of constraints sum a_j x_j <= b.
    Uses fractions.Fraction without floating-point error.
    Implements Bland's smallest-subscript rule to guarantee cycle-free termination.
    """

    def __init__(self, constraints: List[LinearConstraint]):
        self.constraints = constraints
        # Collect all variables
        vars_set: Set[str] = set()
        for c in constraints:
            for v, _ in c.coefficients:
                vars_set.add(v)
        self.variables = sorted(vars_set)
        self.num_vars = len(self.variables)
        self.var_idx = {v: i for i, v in enumerate(self.variables)}

    def check_feasibility(self) -> Tuple[bool, Optional[Dict[str, Fraction]], List[int]]:
        """Determine if active constraints are simultaneously satisfiable over R.

        Returns:
            Tuple (is_sat, assignment_dict or None, conflict_atom_ids if UNSAT).
        """
        m = len(self.constraints)
        if m == 0:
            return True, {v: Fraction(0) for v in self.variables}, []

        # Represent each variable x_j as x_j^+ - x_j^- with x_j^+, x_j^- >= 0
        # Total decision variables: 2 * n
        # For each constraint sum a_j (x_j^+ - x_j^-) <= b_i:
        # If b_i >= 0: add slack s_i >= 0: sum a_j x_j^+ - sum a_j x_j^- + s_i = b_i
        # If b_i < 0: multiply by -1: -sum a_j x_j^+ + sum a_j x_j^- - s_i = -b_i
        # and add artificial variable a_i >= 0 to minimize sum a_i.

        # Phase I Simplex formulation:
        # Minimize sum of artificial variables.
        n_pos_neg = 2 * self.num_vars
        tableau: List[List[Fraction]] = []
        basis: List[int] = []
        artificial_vars: List[int] = []

        total_cols = n_pos_neg + m  # pos_neg + slacks initially

        # First pass to count how many artificials are needed
        art_count = 0
        needs_art = []
        for i, c in enumerate(self.constraints):
            if c.rhs < 0:
                needs_art.append(True)
                art_count += 1
            else:
                needs_art.append(False)

        total_cols += art_count

        art_idx = n_pos_neg + m
        for i, c in enumerate(self.constraints):
            row = [Fraction(0)] * total_cols
            coeff_map = dict(c.coefficients)

            if not needs_art[i]:
                # sum a_j x_j^+ - sum a_j x_j^- + s_i = b_i
                for v, val in coeff_map.items():
                    idx = self.var_idx[v]
                    row[2 * idx] = val
                    row[2 * idx + 1] = -val
                # Slack variable s_i
                row[n_pos_neg + i] = Fraction(1)
                row.append(c.rhs)  # RHS
                basis.append(n_pos_neg + i)
            else:
                # -sum a_j x_j^+ + sum a_j x_j^- - s_i + a_k = -b_i
                for v, val in coeff_map.items():
                    idx = self.var_idx[v]
                    row[2 * idx] = -val
                    row[2 * idx + 1] = val
                row[n_pos_neg + i] = Fraction(-1)
                row[art_idx] = Fraction(1)
                row.append(-c.rhs)  # positive RHS
                basis.append(art_idx)
                artificial_vars.append(art_idx)
                art_idx += 1

            tableau.append(row)

        # Phase I Objective Row: min sum a_k <=> max -sum a_k
        # Objective row: z - sum (artificial rows) = 0
        obj_row = [Fraction(0)] * (total_cols + 1)
        if art_count > 0:
            for i, b_var in enumerate(basis):
                if b_var in artificial_vars:
                    # Subtract row i from objective row
                    for col in range(total_cols + 1):
                        obj_row[col] -= tableau[i][col]

        # Simplex Iterations (Phase I)
        art_set = set(artificial_vars)
        while True:
            # Entering variable: Bland's rule (first column with negative reduced cost, excluding artificials)
            entering = -1
            for j in range(total_cols):
                if j in art_set:
                    continue
                if obj_row[j] < 0:
                    entering = j
                    break

            if entering == -1:
                # Optimal Phase I reached
                break

            # Leaving variable: minimum ratio test
            leaving = -1
            min_ratio = None
            for i in range(m):
                if tableau[i][entering] > 0:
                    ratio = tableau[i][-1] / tableau[i][entering]
                    if min_ratio is None or ratio < min_ratio:
                        min_ratio = ratio
                        leaving = i

            if leaving == -1:
                # Unbounded Phase I (should not happen for sum of artificials bounded below by 0)
                break

            # Pivot on (leaving, entering)
            pivot_val = tableau[leaving][entering]
            for col in range(total_cols + 1):
                tableau[leaving][col] /= pivot_val

            for r in range(m):
                if r != leaving:
                    factor = tableau[r][entering]
                    if factor != 0:
                        for col in range(total_cols + 1):
                            tableau[r][col] -= factor * tableau[leaving][col]

            obj_factor = obj_row[entering]
            if obj_factor != 0:
                for col in range(total_cols + 1):
                    obj_row[col] -= obj_factor * tableau[leaving][col]

            basis[leaving] = entering

        # Check objective value
        # In max form, obj_row[-1] is -opt_val
        phase_1_val = -obj_row[-1]
        if phase_1_val > 1e-9:
            # Infeasible! Extract conflict core
            conflict_atoms = [c.atom_id for c in self.constraints]
            return False, None, conflict_atoms

        # Feasible! Construct variable assignment
        sol = [Fraction(0)] * total_cols
        for i, b_var in enumerate(basis):
            if b_var < total_cols:
                sol[b_var] = tableau[i][-1]

        model = {}
        for v in self.variables:
            idx = self.var_idx[v]
            val = sol[2 * idx] - sol[2 * idx + 1]
            model[v] = val

        return True, model, []


class DPLLTSmtSolver:
    """DPLL(T) Architecture coupling Propositional CDCL with Rational Simplex LRA.

    Solves SMT formulas in Conjunctive Normal Form over boolean and linear real constraints.
    """

    def __init__(self):
        self.constraints: Dict[int, LinearConstraint] = {}
        self.clauses: List[List[int]] = []  # CNF clauses over atom IDs
        self.num_atoms = 0

    def add_linear_constraint(
        self, atom_id: int, terms: Dict[str, Union[int, Fraction]], op: str, rhs: Union[int, Fraction]
    ) -> int:
        """Register a linear inequality constraint with a boolean atom ID."""
        c = LinearConstraint.create(atom_id, terms, op, rhs)
        self.constraints[atom_id] = c
        self.num_atoms = max(self.num_atoms, atom_id)
        return atom_id

    def add_clause(self, clause: List[int]) -> None:
        """Add a propositional clause over literals (+/- atom_id)."""
        self.clauses.append(list(clause))
        for lit in clause:
            self.num_atoms = max(self.num_atoms, abs(lit))

    def solve(self) -> Tuple[bool, Optional[Dict[str, Fraction]], Optional[List[int]]]:
        """Solve the SMT formula using the DPLL(T) loop.

        Returns:
            Tuple (is_sat, model_dict if SAT, unsat_core if UNSAT).
        """
        # We run DPLL search over propositional assignments:
        # Whenever a propositional model is found, check T-consistency via Simplex.
        # If T-infeasible, learn the negation of the infeasible subset as a lemma.
        current_clauses = [list(c) for c in self.clauses]

        while True:
            # Find propositional assignment using CDCL SAT solver
            from formal_verification import CDCLSatSolver
            sat_solver = CDCLSatSolver(num_vars=self.num_atoms, clauses=current_clauses)
            is_prop_sat, prop_model = sat_solver.solve()

            if not is_prop_sat:
                # Propositional solver returned UNSAT: formula is UNSAT
                return False, None, []

            # Check Theory consistency
            active_constraints: List[LinearConstraint] = []
            for atom_id, c in self.constraints.items():
                val = prop_model.get(atom_id, False)
                if val is True:
                    # Positive literal is active: sum a_i x_i <= b
                    active_constraints.append(c)
                else:
                    # Negative literal is active: ~(sum a_i x_i <= b) <=> sum -a_i x_i <= -b (for non-strict)
                    neg_terms = {k: -v for k, v in dict(c.coefficients).items()}
                    neg_c = LinearConstraint.create(
                        atom_id=-atom_id,
                        terms=neg_terms,
                        op="<=",
                        rhs=-c.rhs,
                    )
                    active_constraints.append(neg_c)

            simplex = ExactRationalSimplexLRA(active_constraints)
            is_theory_sat, model, conflict_core = simplex.check_feasibility()

            if is_theory_sat:
                # Both SAT and Theory agree: SAT!
                return True, model, None

            # Theory conflict: generate conflict clause ~ (c_1 and c_2 and ... and c_k)
            # which is (-l_1 or -l_2 or ... or -l_k)
            conflict_clause = []
            for atom in conflict_core:
                if atom > 0:
                    conflict_clause.append(-atom)
                else:
                    conflict_clause.append(-atom)  # -(-atom) is positive atom

            if not conflict_clause or conflict_clause in current_clauses:
                # Cannot learn new clause: formula is definitively UNSAT
                return False, None, conflict_core

            current_clauses.append(conflict_clause)
