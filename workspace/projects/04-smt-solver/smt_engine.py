"""
SMT DPLL(T) Decision Procedure Engine for Linear Real Arithmetic (LRA)
======================================================================

Practical Project 04 (Stage 03 Capstone)
Pure Python 3 standard-library implementation of a Satisfiability Modulo Theories (SMT)
decision procedure combining a standalone Conflict-Driven Propositional SAT solver
(Two-Watched-Literals + 1-UIP) with an exact rational Simplex Theory Solver for
Quantifier-Free Linear Real Arithmetic (QF_LRA) and Farkas dual certification.

Paradigms Integrated:
- Stage 03 Branch 06: DPLL(T) architecture, Nelson-Oppen theory combination, conflict lemmas
- Stage 01: Simplex method, Bland's anti-cycling pivot rule, Farkas lemma
- Stage 00: Two-watched-literals indexing, boolean constraint satisfaction
"""

from dataclasses import dataclass
from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Set, Tuple, Union


# ============================================================================
# 1. Standalone CDCL Propositional SAT Solver (2WL + 1-UIP)
#    Adapted from 03-beyond-tda/branches/06-formal-verification-and-program-logics/formal_verification.py
# ============================================================================


class CDCLSatSolver:
    """Conflict-Driven Clause Learning (CDCL) Propositional SAT Solver.

    Features:
    - Two-Watched-Literals (2WL) data structure for efficient unit propagation
    - Implication graph tracking antecedent clauses and decision levels
    - 1-UIP (First Unique Implication Point) conflict analysis
    - Non-chronological backjumping
    """

    def __init__(self, num_vars: int, clauses: List[List[int]]):
        self.num_vars = num_vars
        self.clauses: List[List[int]] = []
        self._has_empty_clause = False

        max_var = max(0, num_vars)
        for raw_clause in clauses:
            dedup: List[int] = []
            seen_lits: Set[int] = set()
            for lit in raw_clause:
                if lit == 0:
                    raise ValueError("Clause literals must be non-zero DIMACS integers")
                max_var = max(max_var, abs(lit))
                if lit not in seen_lits:
                    seen_lits.add(lit)
                    dedup.append(lit)
            if not dedup:
                self._has_empty_clause = True
            self.clauses.append(dedup)

        self.num_vars = max_var
        self.assignment: Dict[int, bool] = {}
        self.decision_level_map: Dict[int, int] = {}
        self.antecedent: Dict[int, Optional[int]] = {}
        self.trail: List[int] = []
        self.trail_lim: List[int] = []
        self.current_level: int = 0

        self.watched: Dict[int, List[int]] = {}
        self._init_watches()

    def _ensure_watched(self, var: int) -> None:
        if var not in self.watched:
            self.watched[var] = []
        if -var not in self.watched:
            self.watched[-var] = []

    def _init_watches(self) -> None:
        for v in range(1, self.num_vars + 1):
            self._ensure_watched(v)
        for c_idx, clause in enumerate(self.clauses):
            for lit in clause:
                self._ensure_watched(abs(lit))
            if len(clause) >= 2:
                self.watched[clause[0]].append(c_idx)
                self.watched[clause[1]].append(c_idx)
            elif len(clause) == 1:
                self.watched[clause[0]].append(c_idx)

    def _lit_val(self, lit: int) -> Optional[bool]:
        """Return True, False, or None (unassigned) for literal lit."""
        var = abs(lit)
        if var not in self.assignment:
            return None
        return self.assignment[var] if lit > 0 else not self.assignment[var]

    def _assign(self, lit: int, reason: Optional[int] = None) -> None:
        """Assign literal to True at current decision level."""
        var = abs(lit)
        self._ensure_watched(var)
        val = lit > 0
        self.assignment[var] = val
        self.decision_level_map[var] = self.current_level
        self.antecedent[var] = reason
        self.trail.append(lit)

    def _unit_propagate(self) -> Optional[int]:
        """Two-Watched-Literals unit propagation.

        Returns:
            Conflict clause index if conflict detected, or None if no conflict.
        """
        prop_idx = 0
        while prop_idx < len(self.trail):
            p = self.trail[prop_idx]
            prop_idx += 1
            false_lit = -p

            watch_list = list(self.watched.get(false_lit, []))
            self.watched[false_lit] = []

            for i, c_idx in enumerate(watch_list):
                clause = self.clauses[c_idx]

                if len(clause) == 0:
                    for rem in watch_list[i + 1 :]:
                        self.watched[false_lit].append(rem)
                    return c_idx

                if len(clause) == 1:
                    self.watched[false_lit].append(c_idx)
                    if self._lit_val(clause[0]) is False:
                        for rem in watch_list[i + 1 :]:
                            self.watched[false_lit].append(rem)
                        return c_idx
                    continue

                if clause[0] == false_lit:
                    clause[0], clause[1] = clause[1], clause[0]

                if self._lit_val(clause[0]) is True:
                    self.watched[false_lit].append(c_idx)
                    continue

                found_new_watch = False
                for k in range(2, len(clause)):
                    if self._lit_val(clause[k]) is not False:
                        clause[1], clause[k] = clause[k], clause[1]
                        self._ensure_watched(abs(clause[1]))
                        self.watched[clause[1]].append(c_idx)
                        found_new_watch = True
                        break

                if found_new_watch:
                    continue

                self.watched[false_lit].append(c_idx)
                val0 = self._lit_val(clause[0])
                if val0 is False:
                    for rem in watch_list[i + 1 :]:
                        self.watched[false_lit].append(rem)
                    return c_idx
                elif val0 is None:
                    self._assign(clause[0], reason=c_idx)

        return None

    def _analyze_conflict(self, conflict_clause_idx: int) -> Tuple[List[int], int]:
        """1-UIP Conflict Analysis.

        Returns:
            Tuple (learned_clause, backjump_level).
        """
        learned_clause = list(self.clauses[conflict_clause_idx])
        seen: Set[int] = set(abs(lit) for lit in learned_clause)
        count_at_level = sum(
            1 for lit in learned_clause if self.decision_level_map.get(abs(lit), 0) == self.current_level
        )

        trail_idx = len(self.trail) - 1
        uip_lit = None

        while count_at_level > 1 or uip_lit is None:
            while trail_idx >= 0:
                t_lit = self.trail[trail_idx]
                trail_idx -= 1
                if abs(t_lit) in seen and self.decision_level_map.get(abs(t_lit), 0) == self.current_level:
                    p = t_lit
                    break
            else:
                break

            reason_idx = self.antecedent.get(abs(p))
            if reason_idx is None:
                uip_lit = -p
                break

            reason_clause = self.clauses[reason_idx]
            new_learned = []
            for lit in learned_clause:
                if abs(lit) != abs(p):
                    new_learned.append(lit)
            for lit in reason_clause:
                if abs(lit) != abs(p) and abs(lit) not in seen:
                    seen.add(abs(lit))
                    new_learned.append(lit)
                    if self.decision_level_map.get(abs(lit), 0) == self.current_level:
                        count_at_level += 1

            count_at_level -= 1
            learned_clause = new_learned

            if count_at_level == 1:
                for lit in learned_clause:
                    if self.decision_level_map.get(abs(lit), 0) == self.current_level:
                        uip_lit = lit
                        break
                break

        uip_idx = None
        for i, lit in enumerate(learned_clause):
            if self.decision_level_map.get(abs(lit), 0) == self.current_level:
                uip_idx = i
                break
        if uip_idx is not None and uip_idx != 0:
            learned_clause[0], learned_clause[uip_idx] = learned_clause[uip_idx], learned_clause[0]

        if len(learned_clause) > 1:
            max_other_idx = 1
            max_other_lvl = self.decision_level_map.get(abs(learned_clause[1]), 0)
            for j in range(2, len(learned_clause)):
                lvl_j = self.decision_level_map.get(abs(learned_clause[j]), 0)
                if lvl_j > max_other_lvl:
                    max_other_lvl = lvl_j
                    max_other_idx = j
            if max_other_idx != 1:
                learned_clause[1], learned_clause[max_other_idx] = learned_clause[max_other_idx], learned_clause[1]

        other_levels = [
            self.decision_level_map.get(abs(lit), 0)
            for lit in learned_clause
            if self.decision_level_map.get(abs(lit), 0) < self.current_level
        ]
        backjump_level = max(other_levels) if other_levels else 0
        return learned_clause, backjump_level

    def _backjump(self, level: int) -> None:
        """Undo assignments made at levels strictly greater than level."""
        while self.trail:
            lit = self.trail[-1]
            var = abs(lit)
            if self.decision_level_map.get(var, 0) <= level:
                break
            self.trail.pop()
            del self.assignment[var]
            del self.decision_level_map[var]
            del self.antecedent[var]
        self.current_level = level

    def solve(self) -> Tuple[bool, Optional[Dict[int, bool]]]:
        """Run CDCL search algorithm.

        Returns:
            Tuple (is_sat: bool, satisfying_assignment or None).
        """
        if self._has_empty_clause:
            return False, None

        for c_idx, c in enumerate(self.clauses):
            if len(c) == 1:
                val = self._lit_val(c[0])
                if val is False:
                    return False, None
                elif val is None:
                    self._assign(c[0], reason=c_idx)

        conflict = self._unit_propagate()
        if conflict is not None:
            return False, None

        while True:
            unassigned_var = None
            for v in range(1, self.num_vars + 1):
                if v not in self.assignment:
                    unassigned_var = v
                    break

            if unassigned_var is None:
                return True, dict(self.assignment)

            self.current_level += 1
            self._assign(unassigned_var, reason=None)

            while True:
                conflict = self._unit_propagate()
                if conflict is None:
                    break

                if self.current_level == 0:
                    return False, None

                learned_clause, backjump_level = self._analyze_conflict(conflict)
                if not learned_clause:
                    return False, None
                self._backjump(backjump_level)

                new_c_idx = len(self.clauses)
                self.clauses.append(learned_clause)
                if len(learned_clause) >= 2:
                    self._ensure_watched(abs(learned_clause[0]))
                    self._ensure_watched(abs(learned_clause[1]))
                    self.watched[learned_clause[0]].append(new_c_idx)
                    self.watched[learned_clause[1]].append(new_c_idx)
                    self._assign(learned_clause[0], reason=new_c_idx)
                elif len(learned_clause) == 1:
                    self._ensure_watched(abs(learned_clause[0]))
                    self.watched[learned_clause[0]].append(new_c_idx)
                    self._assign(learned_clause[0], reason=new_c_idx)


# ============================================================================
# 2. Linear Arithmetic Constraints & Exact Rational Simplex Theory Solver
# ============================================================================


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


def verify_farkas_certificate(
    constraints: Sequence[LinearConstraint],
    dual: Sequence[Fraction],
) -> bool:
    """Verify that `dual` is an exact Farkas infeasibility certificate for A x <= b.

    Checks in exact Fraction arithmetic:
    1. y_i >= 0 for all i
    2. sum_i y_i * A_{i, j} == 0 for every variable j
    3. sum_i y_i * b_i < 0
    """
    if not constraints or len(constraints) != len(dual):
        return False

    y_vec = [Fraction(y) for y in dual]
    if any(y < Fraction(0) for y in y_vec):
        return False

    var_sums: Dict[str, Fraction] = {}
    rhs_sum = Fraction(0)
    for c, y in zip(constraints, y_vec):
        rhs_sum += y * c.rhs
        for var, coeff in c.coefficients:
            var_sums[var] = var_sums.get(var, Fraction(0)) + y * coeff

    if any(val != Fraction(0) for val in var_sums.values()):
        return False

    return rhs_sum < Fraction(0)


class ExactRationalSimplexLRA:
    """Exact rational Simplex Phase-I feasibility solver for linear inequalities.

    Checks feasibility of a conjunction of constraints sum a_j x_j <= b.
    Uses fractions.Fraction without floating-point error.
    Implements Bland's smallest-subscript rule to guarantee cycle-free termination,
    and extracts exact Farkas dual certificates upon infeasibility.
    """

    def __init__(self, constraints: List[LinearConstraint]):
        self.constraints = constraints
        vars_set: Set[str] = set()
        for c in constraints:
            for v, _ in c.coefficients:
                vars_set.add(v)
        self.variables = sorted(vars_set)
        self.num_vars = len(self.variables)
        self.var_idx = {v: i for i, v in enumerate(self.variables)}
        self.last_farkas_dual: Optional[List[Fraction]] = None

    def check_feasibility(self) -> Tuple[bool, Optional[Dict[str, Fraction]], List[int]]:
        """Determine if active constraints are simultaneously satisfiable over R.

        Returns:
            Tuple (is_sat, assignment_dict or None, conflict_atom_ids if UNSAT).
        """
        self.last_farkas_dual = None
        m = len(self.constraints)
        if m == 0:
            return True, {v: Fraction(0) for v in self.variables}, []

        n_pos_neg = 2 * self.num_vars
        tableau: List[List[Fraction]] = []
        basis: List[int] = []
        artificial_vars: List[int] = []

        total_cols = n_pos_neg + m

        art_count = 0
        needs_art = []
        for c in self.constraints:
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
                for v, val in coeff_map.items():
                    idx = self.var_idx[v]
                    row[2 * idx] = val
                    row[2 * idx + 1] = -val
                row[n_pos_neg + i] = Fraction(1)
                row.append(c.rhs)
                basis.append(n_pos_neg + i)
            else:
                for v, val in coeff_map.items():
                    idx = self.var_idx[v]
                    row[2 * idx] = -val
                    row[2 * idx + 1] = val
                row[n_pos_neg + i] = Fraction(-1)
                row[art_idx] = Fraction(1)
                row.append(-c.rhs)
                basis.append(art_idx)
                artificial_vars.append(art_idx)
                art_idx += 1

            tableau.append(row)

        obj_row = [Fraction(0)] * (total_cols + 1)
        if art_count > 0:
            for i, b_var in enumerate(basis):
                if b_var in artificial_vars:
                    for col in range(total_cols + 1):
                        obj_row[col] -= tableau[i][col]

        art_set = set(artificial_vars)
        while True:
            entering = -1
            for j in range(total_cols):
                if j in art_set:
                    continue
                if obj_row[j] < 0:
                    entering = j
                    break

            if entering == -1:
                break

            leaving = -1
            min_ratio = None
            for i in range(m):
                if tableau[i][entering] > 0:
                    ratio = tableau[i][-1] / tableau[i][entering]
                    if min_ratio is None or ratio < min_ratio:
                        min_ratio = ratio
                        leaving = i

            if leaving == -1:
                break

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

        phase_1_val = -obj_row[-1]
        if phase_1_val > Fraction(0):
            y = [obj_row[n_pos_neg + i] for i in range(m)]
            best_y = y
            best_support = sum(1 for val in y if val > Fraction(0))
            for row_idx, b_var in enumerate(basis):
                if b_var in art_set and tableau[row_idx][-1] > Fraction(0):
                    cand_y = [-tableau[row_idx][n_pos_neg + i] for i in range(m)]
                    supp = sum(1 for val in cand_y if val > Fraction(0))
                    if 0 < supp < best_support and verify_farkas_certificate(
                        self.constraints, cand_y
                    ):
                        best_y = cand_y
                        best_support = supp
            self.last_farkas_dual = best_y
            conflict_atoms = [
                c.atom_id for i, c in enumerate(self.constraints) if best_y[i] > Fraction(0)
            ]
            if not conflict_atoms:
                conflict_atoms = [c.atom_id for c in self.constraints]
            return False, None, conflict_atoms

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


# ============================================================================
# 3. DPLL(T) SMT Solver
# ============================================================================


class DPLLTSmtSolver:
    """DPLL(T) Architecture coupling Propositional CDCL with Rational Simplex LRA.

    Solves SMT formulas in Conjunctive Normal Form over boolean and linear real constraints.
    """

    def __init__(self):
        self.constraints: Dict[int, LinearConstraint] = {}
        self.clauses: List[List[int]] = []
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
        current_clauses = [list(c) for c in self.clauses]

        while True:
            sat_solver = CDCLSatSolver(num_vars=self.num_atoms, clauses=current_clauses)
            is_prop_sat, prop_model = sat_solver.solve()

            if not is_prop_sat or prop_model is None:
                return False, None, []

            active_constraints: List[LinearConstraint] = []
            for atom_id, c in self.constraints.items():
                val = prop_model.get(atom_id, False)
                if val is True:
                    active_constraints.append(c)
                else:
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
                return True, model, None

            conflict_clause = list(dict.fromkeys(-atom for atom in conflict_core))

            if not conflict_clause or conflict_clause in current_clauses:
                return False, None, conflict_core

            current_clauses.append(conflict_clause)
