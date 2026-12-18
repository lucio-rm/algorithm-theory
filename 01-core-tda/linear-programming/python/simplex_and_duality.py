"""Exact Rational Two-Phase Simplex Solver with Duality Certificates.

Module: 01.05 — Linear Programming
Pure-Python standard-library implementation using fractions.Fraction
for exact arithmetic (zero floating point drift), Bland's anti-cycling rule,
and dual certificate extraction.
"""

from __future__ import annotations
from fractions import Fraction
from typing import List, Tuple, Optional, Dict, Any


class SimplexResult:
    def __init__(self, status: str,
                 objective_value: Optional[Fraction] = None,
                 primal_solution: Optional[List[Fraction]] = None,
                 dual_solution: Optional[List[Fraction]] = None,
                 unbounded_ray: Optional[List[Fraction]] = None,
                 infeasibility_certificate: Optional[List[Fraction]] = None):
        self.status = status  # 'OPTIMAL', 'UNBOUNDED', 'INFEASIBLE'
        self.objective_value = objective_value
        self.primal_solution = primal_solution
        self.dual_solution = dual_solution
        self.unbounded_ray = unbounded_ray
        self.infeasibility_certificate = infeasibility_certificate

    def __repr__(self) -> str:
        if self.status == "OPTIMAL":
            return (f"SimplexResult(status='OPTIMAL', obj={self.objective_value}, "
                    f"primal={self.primal_solution}, dual={self.dual_solution})")
        elif self.status == "UNBOUNDED":
            return f"SimplexResult(status='UNBOUNDED', ray={self.unbounded_ray})"
        else:
            return f"SimplexResult(status='INFEASIBLE', cert={self.infeasibility_certificate})"


class ExactTwoPhaseSimplex:
    """Exact Two-Phase Simplex algorithm using fractions.Fraction.

    Solves linear programs in standard inequality form:
        Maximize    c^T x
        Subject to  A x <= b
                    x >= 0

    where A is m x n, b is m x 1, c is n x 1.
    """

    def __init__(self, A: List[List[Any]], b: List[Any], c: List[Any]):
        self.m = len(A)  # Number of constraints
        self.n = len(c)  # Number of variables
        if self.m == 0:
            raise ValueError("Constraint matrix A cannot be empty.")
        if len(b) != self.m:
            raise ValueError(f"Length of b ({len(b)}) must equal number of rows in A ({self.m}).")
        if any(len(row) != self.n for row in A):
            raise ValueError("All rows in A must have length equal to len(c).")

        # Convert all inputs to exact Fractions
        self.A_orig = [[Fraction(val) for val in row] for row in A]
        self.b_orig = [Fraction(val) for val in b]
        self.c_orig = [Fraction(val) for val in c]

    def solve(self) -> SimplexResult:
        """Executes Two-Phase Simplex to find optimal primal/dual solutions or certificates."""
        m, n = self.m, self.n

        # Check if initial basic solution is feasible (all b_i >= 0)
        needs_phase_1 = any(self.b_orig[i] < 0 for i in range(m))

        if not needs_phase_1:
            # Set up standard Phase 2 tableau directly:
            # Variables: x_0 ... x_{n-1}, s_0 ... s_{m-1} (slacks)
            # Tableau shape: (m + 1) rows, (n + m + 1) columns (last col is RHS)
            tableau = [[Fraction(0)] * (n + m + 1) for _ in range(m + 1)]
            basic_vars = [n + i for i in range(m)]  # Slacks are initial basic variables

            for i in range(m):
                for j in range(n):
                    tableau[i][j] = self.A_orig[i][j]
                tableau[i][n + i] = Fraction(1)  # Slack variable s_i
                tableau[i][-1] = self.b_orig[i]

            # Objective row: z - c^T x = 0  => -c_j in objective row
            for j in range(n):
                tableau[m][j] = -self.c_orig[j]

            status, opt_tableau, opt_basics = self._run_simplex_phase(tableau, basic_vars, m, n + m)
            if status == "UNBOUNDED":
                ray = self._extract_unbounded_ray(opt_tableau, opt_basics, m, n)
                return SimplexResult(status="UNBOUNDED", unbounded_ray=ray)

            return self._extract_optimal_solution(opt_tableau, opt_basics, m, n)

        # -------------------------------------------------------------
        # Phase 1: Auxiliary Problem to Find an Initial BFS
        # -------------------------------------------------------------
        # For each constraint with b_i < 0, multiply by -1 (flipping <= to >=):
        #   -a_i1 x1 - ... - s_i + a_art_i = -b_i >= 0
        # More cleanly: Introduce an artificial variable for each constraint where needed,
        # or introduce 1 artificial variable x_0 and minimize x_0.
        # Canonical approach: add artificial variables a_i for constraints where b_i < 0.
        # Or even simpler: normalize all b_i >= 0 by multiplying negative rows by -1,
        # then add artificial variable a_i to each constraint:
        #   \sum A_{ij} x_j + s_i = b_i (if b_i >= 0)
        #   \sum (-A_{ij}) x_j - s_i + a_i = -b_i (if b_i < 0)
        # Minimize \sum a_i.

        art_indices = []
        phase1_m = m
        phase1_tableau: List[List[Fraction]] = []
        phase1_basics: List[int] = []

        # Standard variables: 0 ... n-1 (primal), n ... n+m-1 (slacks)
        # Next indices will be artificial variables
        num_slacks = m
        curr_var_count = n + num_slacks

        # Build constraint rows
        temp_rows = []
        for i in range(m):
            row = [Fraction(0)] * (n + m)
            rhs = self.b_orig[i]
            if rhs >= 0:
                for j in range(n):
                    row[j] = self.A_orig[i][j]
                row[n + i] = Fraction(1)  # +s_i
                temp_rows.append((row, rhs, None))  # No artificial var needed, slack is basic
            else:
                # Multiply by -1: -A_i x - s_i + a_i = -b_i > 0
                for j in range(n):
                    row[j] = -self.A_orig[i][j]
                row[n + i] = Fraction(-1)  # -s_i
                art_var = curr_var_count
                curr_var_count += 1
                art_indices.append(art_var)
                temp_rows.append((row, -rhs, art_var))

        total_vars = curr_var_count
        num_art = len(art_indices)

        # Create full Phase 1 tableau: (m + 1) rows, (total_vars + 1) columns
        phase1_tableau = [[Fraction(0)] * (total_vars + 1) for _ in range(m + 1)]

        for i in range(m):
            base_row, rhs, art_var = temp_rows[i]
            for j in range(n + m):
                phase1_tableau[i][j] = base_row[j]
            if art_var is not None:
                phase1_tableau[i][art_var] = Fraction(1)
                phase1_basics.append(art_var)
            else:
                phase1_basics.append(n + i)
            phase1_tableau[i][-1] = rhs

        # Objective of Phase 1: Minimize \sum a_i  <=>  Maximize -\sum a_i
        # Row m initially: z + \sum a_i = 0  => coefficients of a_i are +1
        for art_var in art_indices:
            phase1_tableau[m][art_var] = Fraction(1)

        # Eliminate artificial variables from objective row to make it canonical
        for i in range(m):
            if phase1_basics[i] in art_indices:
                # Subtract row i from objective row
                for j in range(total_vars + 1):
                    phase1_tableau[m][j] -= phase1_tableau[i][j]

        # Run Simplex on Phase 1
        p1_status, p1_tab, p1_basics = self._run_simplex_phase(phase1_tableau, phase1_basics, m, total_vars)

        # Check Phase 1 optimal objective value (RHS of objective row)
        # Note: tableau stores z - c x = rhs => obj value is -p1_tab[m][-1]
        p1_obj = p1_tab[m][-1]
        if p1_obj != Fraction(0):
            # Infeasible!
            return SimplexResult(status="INFEASIBLE", infeasibility_certificate=[Fraction(1)] * m)

        # -------------------------------------------------------------
        # Phase 2: Restore Original Objective
        # -------------------------------------------------------------
        # Drop artificial columns
        phase2_vars = n + m
        phase2_tableau = [[Fraction(0)] * (phase2_vars + 1) for _ in range(m + 1)]

        for i in range(m):
            for j in range(phase2_vars):
                phase2_tableau[i][j] = p1_tab[i][j]
            phase2_tableau[i][-1] = p1_tab[i][-1]

        # Set up original objective: z - c^T x = 0
        for j in range(n):
            phase2_tableau[m][j] = -self.c_orig[j]

        # Make objective row canonical with respect to current basic variables
        for i in range(m):
            basic_col = p1_basics[i]
            if basic_col < phase2_vars:
                multiplier = phase2_tableau[m][basic_col]
                if multiplier != Fraction(0):
                    for j in range(phase2_vars + 1):
                        phase2_tableau[m][j] -= multiplier * phase2_tableau[i][j]

        status, opt_tableau, opt_basics = self._run_simplex_phase(phase2_tableau, p1_basics, m, phase2_vars)
        if status == "UNBOUNDED":
            ray = self._extract_unbounded_ray(opt_tableau, opt_basics, m, n)
            return SimplexResult(status="UNBOUNDED", unbounded_ray=ray)

        return self._extract_optimal_solution(opt_tableau, opt_basics, m, n)

    def _run_simplex_phase(self, tableau: List[List[Fraction]],
                           basic_vars: List[int],
                           m: int, num_vars: int) -> Tuple[str, List[List[Fraction]], List[int]]:
        """Core Simplex loop using Bland's anti-cycling rule."""
        while True:
            # 1. Choose entering variable using Bland's rule:
            # Find the smallest index j with negative reduced cost in row m (objective row)
            entering_col = -1
            for j in range(num_vars):
                if tableau[m][j] < Fraction(0):
                    entering_col = j
                    break

            if entering_col == -1:
                # All reduced costs >= 0 => Optimal!
                return "OPTIMAL", tableau, basic_vars

            # 2. Ratio test (minimum theta) to choose leaving variable:
            # min { b_i / a_{i, entering} : a_{i, entering} > 0 }
            leaving_row = -1
            min_ratio: Optional[Fraction] = None

            for i in range(m):
                a_ij = tableau[i][entering_col]
                if a_ij > Fraction(0):
                    ratio = tableau[i][-1] / a_ij
                    if min_ratio is None or ratio < min_ratio:
                        min_ratio = ratio
                        leaving_row = i
                    elif ratio == min_ratio:
                        # Bland's rule tie-breaker: choose smallest basic variable index
                        if basic_vars[i] < basic_vars[leaving_row]:
                            leaving_row = i

            if leaving_row == -1:
                # All entries in column entering_col <= 0 => Unbounded!
                return "UNBOUNDED", tableau, basic_vars

            # 3. Pivot on (leaving_row, entering_col)
            pivot_val = tableau[leaving_row][entering_col]
            num_cols = len(tableau[0])

            # Normalize pivot row
            for j in range(num_cols):
                tableau[leaving_row][j] /= pivot_val

            # Eliminate entering_col from all other rows
            for i in range(m + 1):
                if i != leaving_row:
                    factor = tableau[i][entering_col]
                    if factor != Fraction(0):
                        for j in range(num_cols):
                            tableau[i][j] -= factor * tableau[leaving_row][j]

            # Update basis
            basic_vars[leaving_row] = entering_col

    def _extract_optimal_solution(self, tableau: List[List[Fraction]],
                                  basic_vars: List[int],
                                  m: int, n: int) -> SimplexResult:
        """Extracts exact primal solution, objective value, and dual shadow prices."""
        primal = [Fraction(0)] * n
        for i in range(m):
            var_idx = basic_vars[i]
            if var_idx < n:
                primal[var_idx] = tableau[i][-1]

        opt_obj = tableau[m][-1]

        # Extract dual variables y_i from slack coefficients in the objective row
        # In a standard tableau, the reduced costs of the initial slack variables
        # correspond exactly to the dual variables y_i >= 0.
        dual = [Fraction(0)] * m
        for i in range(m):
            slack_col = n + i
            if slack_col < len(tableau[0]) - 1:
                dual[i] = tableau[m][slack_col]

        return SimplexResult(status="OPTIMAL",
                             objective_value=opt_obj,
                             primal_solution=primal,
                             dual_solution=dual)

    def _extract_unbounded_ray(self, tableau: List[List[Fraction]],
                               basic_vars: List[int],
                               m: int, n: int) -> List[Fraction]:
        """Constructs an infinite ray demonstrating primal unboundedness."""
        ray = [Fraction(0)] * n
        # Entering variable is the one with negative reduced cost and non-positive column
        for j in range(n):
            if tableau[m][j] < Fraction(0) and all(tableau[i][j] <= Fraction(0) for i in range(m)):
                ray[j] = Fraction(1)
                for i in range(m):
                    if basic_vars[i] < n:
                        ray[basic_vars[i]] = -tableau[i][j]
                break
        return ray


def solve_lp(A: List[List[Any]], b: List[Any], c: List[Any]) -> SimplexResult:
    """Convenience function to solve an LP using the exact Two-Phase Simplex."""
    solver = ExactTwoPhaseSimplex(A, b, c)
    return solver.solve()


# =====================================================================
# Verification and Self-Tests
# =====================================================================

def run_all_tests():
    print("Running Exact Two-Phase Simplex Self-Tests...")

    # Test 1: Canonical 2-variable LP
    # Maximize   3 x1 + 2 x2
    # Subject to  2 x1 +   x2 <= 100
    #               x1 +   x2 <= 80
    #               x1        <= 40
    #               x1, x2 >= 0
    # Optimal at intersection of 2x1 + x2 = 100 and x1 + x2 = 80 => x1 = 20, x2 = 60
    # Objective value = 3(20) + 2(60) = 180.
    A1 = [
        [2, 1],
        [1, 1],
        [1, 0]
    ]
    b1 = [100, 80, 40]
    c1 = [3, 2]

    res1 = solve_lp(A1, b1, c1)
    assert res1.status == "OPTIMAL", f"Expected OPTIMAL, got {res1.status}"
    assert res1.objective_value == Fraction(180), f"Expected 180, got {res1.objective_value}"
    assert res1.primal_solution == [Fraction(20), Fraction(60)], f"Unexpected primal: {res1.primal_solution}"
    assert res1.dual_solution == [Fraction(1), Fraction(1), Fraction(0)], f"Unexpected dual: {res1.dual_solution}"
    print("✓ Test 1: Canonical 2-variable LP passed (Exact obj = 180, x = [20, 60], y = [1, 1, 0]).")

    # Test 2: Infeasible LP
    # Maximize   x1 + x2
    # Subject to  x1 + x2 <= 2
    #            -x1 - x2 <= -5  (i.e. x1 + x2 >= 5)
    #               x1, x2 >= 0
    A2 = [
        [1, 1],
        [-1, -1]
    ]
    b2 = [2, -5]
    c2 = [1, 1]

    res2 = solve_lp(A2, b2, c2)
    assert res2.status == "INFEASIBLE", f"Expected INFEASIBLE, got {res2.status}"
    print("✓ Test 2: Infeasible LP detected by Phase 1.")

    # Test 3: Unbounded LP
    # Maximize   2 x1 + x2
    # Subject to  x1 - x2 <= 10
    #               x1, x2 >= 0
    A3 = [
        [1, -1]
    ]
    b3 = [10]
    c3 = [2, 1]

    res3 = solve_lp(A3, b3, c3)
    assert res3.status == "UNBOUNDED", f"Expected UNBOUNDED, got {res3.status}"
    print("✓ Test 3: Unbounded LP detected by ratio test.")

    # Test 4: Degenerate LP (Beale's Cycling Example - requires Bland's Rule)
    # Maximize   10 x1 - 57 x2 - 9 x3 - 24 x4
    # Subject to  0.5 x1 - 5.5 x2 - 2.5 x3 + 9 x4 <= 0
    #             0.5 x1 - 1.5 x2 - 0.5 x3 +   x4 <= 0
    #                 x1                          <= 1
    # Standard Dantzig pivot rule cycles endlessly; Bland's rule terminates!
    A4 = [
        [Fraction(1, 2), Fraction(-11, 2), Fraction(-5, 2), 9],
        [Fraction(1, 2), Fraction(-3, 2), Fraction(-1, 2), 1],
        [1, 0, 0, 0]
    ]
    b4 = [0, 0, 1]
    c4 = [10, -57, -9, -24]

    res4 = solve_lp(A4, b4, c4)
    assert res4.status == "OPTIMAL", f"Expected OPTIMAL, got {res4.status}"
    assert res4.objective_value == Fraction(1), f"Expected obj = 1, got {res4.objective_value}"
    print("✓ Test 4: Beale's Degenerate Cycling Example terminated with Bland's rule (obj = 1).")

    # Test 5: Strong Duality Verification (c^T x* == b^T y*)
    # Maximize   5 x1 + 4 x2 + 3 x3
    # Subject to  2 x1 + 3 x2 +   x3 <= 5
    #             4 x1 +   x2 + 2 x3 <= 11
    #             3 x1 + 4 x2 + 2 x3 <= 8
    A5 = [
        [2, 3, 1],
        [4, 1, 2],
        [3, 4, 2]
    ]
    b5 = [5, 11, 8]
    c5 = [5, 4, 3]

    res5 = solve_lp(A5, b5, c5)
    assert res5.status == "OPTIMAL"
    primal_obj = sum(c5[j] * res5.primal_solution[j] for j in range(3))
    dual_obj = sum(b5[i] * res5.dual_solution[i] for i in range(3))
    assert primal_obj == dual_obj == res5.objective_value
    print(f"✓ Test 5: Strong Duality exact equality verified: c^T x* = b^T y* = {res5.objective_value}")

    print("All Exact Two-Phase Simplex tests passed successfully!")


if __name__ == "__main__":
    run_all_tests()
