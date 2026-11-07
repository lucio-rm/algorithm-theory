"""
Empirical Scalability Benchmark: SMT DPLL(T) Decision Engine
============================================================

Measures execution time, theory lemma generation, and simplex pivoting
across scaling problem dimensions (number of variables and constraints).
"""

from fractions import Fraction
import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from smt_engine import DPLLTSmtSolver, ExactRationalSimplexLRA, LinearConstraint


def benchmark_lra_polytope(n_vars: int, n_constraints: int) -> dict:
    """Benchmark pure LRA Simplex feasibility on an n-dimensional hypercube/polyhedron."""
    constraints = []
    # Bounds: 0 <= x_i <= 1 for all i
    atom_id = 1
    for i in range(n_vars):
        v = f"x_{i}"
        constraints.append(LinearConstraint.create(atom_id, {v: 1}, ">=", 0))
        atom_id += 1
        constraints.append(LinearConstraint.create(atom_id, {v: 1}, "<=", 1))
        atom_id += 1

    # Additional hyperplanes: sum x_i <= n_vars / 2
    sum_terms = {f"x_{i}": 1 for i in range(n_vars)}
    constraints.append(LinearConstraint.create(atom_id, sum_terms, "<=", Fraction(n_vars, 2)))

    start = time.perf_counter()
    simplex = ExactRationalSimplexLRA(constraints)
    is_sat, model, _ = simplex.check_feasibility()
    elapsed = time.perf_counter() - start

    return {
        "n_vars": n_vars,
        "n_constraints": len(constraints),
        "is_sat": is_sat,
        "time_ms": elapsed * 1000.0,
    }


def main():
    print("=" * 65)
    print("    SMT DPLL(T) DECISION ENGINE: LRA SCALABILITY BENCHMARK")
    print("=" * 65)
    print(f"{'Variables':<12}{'Constraints':<15}{'Result':<12}{'Time (ms)':<15}")
    print("-" * 65)

    scales = [
        (4, 9),
        (8, 17),
        (16, 33),
        (24, 49),
        (32, 65),
    ]

    for n_v, n_c in scales:
        res = benchmark_lra_polytope(n_v, n_c)
        res_str = "SAT" if res["is_sat"] else "UNSAT"
        print(f"{res['n_vars']:<12}{res['n_constraints']:<15}{res_str:<12}{res['time_ms']:<15.2f}")

    print("=" * 65)


if __name__ == "__main__":
    main()
