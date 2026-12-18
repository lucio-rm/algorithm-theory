"""
Empirical Scalability Benchmark: SMT DPLL(T) Decision Engine
============================================================

Measures:
1. Pure LRA Exact Rational Simplex feasibility scaling across hypercube dimensions
   (wall-clock time, Time/N^3 asymptotic ratio, and tracemalloc peak memory).
2. DPLL(T) mixed Boolean-LRA conflict-learning scaling where CDCL discovers
   Farkas theory conflict lemmas to steer out of infeasible propositional branches.
"""

from fractions import Fraction
import pathlib
import sys
import time
import tracemalloc

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from smt_engine import DPLLTSmtSolver, ExactRationalSimplexLRA, LinearConstraint


def benchmark_lra_polytope(n_vars: int) -> dict:
    """Benchmark pure LRA Simplex feasibility on an n-dimensional hypercube/polyhedron."""
    constraints = []
    atom_id = 1
    for i in range(n_vars):
        v = f"x_{i}"
        constraints.append(LinearConstraint.create(atom_id, {v: 1}, ">=", 0))
        atom_id += 1
        constraints.append(LinearConstraint.create(atom_id, {v: 1}, "<=", 1))
        atom_id += 1

    sum_terms = {f"x_{i}": 1 for i in range(n_vars)}
    constraints.append(LinearConstraint.create(atom_id, sum_terms, "<=", Fraction(n_vars, 2)))

    tracemalloc.start()
    start = time.perf_counter()
    simplex = ExactRationalSimplexLRA(constraints)
    is_sat, _, _ = simplex.check_feasibility()
    elapsed = time.perf_counter() - start
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "n_vars": n_vars,
        "n_constraints": len(constraints),
        "is_sat": is_sat,
        "elapsed": elapsed,
        "time_ms": elapsed * 1000.0,
        "ratio_n3": elapsed / (n_vars ** 3),
        "peak_kb": peak_bytes / 1024.0,
    }


def benchmark_dpll_t_conflict_learning(k_pairs: int) -> dict:
    """Benchmark DPLL(T) CDCL + Farkas theory lemma learning across k disjunctive pairs."""
    smt = DPLLTSmtSolver()
    # For each i in 0..k_pairs-1:
    #   atom (4i + 1): x_i >= 2   (CDCL tries True first, causing a 3-atom Farkas T-conflict!)
    #   atom (4i + 2): x_i <= 0
    #   atom (4i + 3): x_i - y_i <= 1
    #   atom (4i + 4): y_i <= 0
    #   clause [4i + 1, 4i + 2], unit clauses [4i + 3], [4i + 4]
    next_atom = 1
    for i in range(k_pairs):
        vx = f"x_{i}"
        vy = f"y_{i}"
        a_high = next_atom
        a_low = next_atom + 1
        a_diff = next_atom + 2
        a_yub = next_atom + 3
        next_atom += 4
        smt.add_linear_constraint(a_high, {vx: 1}, ">=", 2)
        smt.add_linear_constraint(a_low, {vx: 1}, "<=", 0)
        smt.add_linear_constraint(a_diff, {vx: 1, vy: -1}, "<=", 1)
        smt.add_linear_constraint(a_yub, {vy: 1}, "<=", 0)
        smt.add_clause([a_high, a_low])
        smt.add_clause([a_diff])
        smt.add_clause([a_yub])

    tracemalloc.start()
    start = time.perf_counter()
    is_sat, model, _ = smt.solve()
    elapsed = time.perf_counter() - start
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    assert is_sat and model is not None
    return {
        "k_pairs": k_pairs,
        "atoms": smt.num_atoms,
        "clauses": len(smt.clauses),
        "is_sat": is_sat,
        "elapsed": elapsed,
        "time_ms": elapsed * 1000.0,
        "ratio_k2": elapsed / (k_pairs ** 2),
        "peak_kb": peak_bytes / 1024.0,
    }


def main() -> None:
    print("=" * 88)
    print("    PROJECT 04 BENCHMARK: SMT DPLL(T) DECISION ENGINE & EXACT RATIONAL SIMPLEX")
    print("=" * 88)

    print("\n[Part 1] Pure LRA Hypercube Polytope Feasibility Scaling (Exact Rational Simplex)")
    print("-" * 88)
    print(
        f"{'Variables':<11}{'Constraints':<13}{'Result':<8}"
        f"{'Time (ms)':<12}{'Time/N^3 (s)':<15}{'Peak Mem (KB)':<14}"
    )
    print("-" * 88)

    for n_v in (4, 8, 16, 24, 32, 48):
        res = benchmark_lra_polytope(n_v)
        res_str = "SAT" if res["is_sat"] else "UNSAT"
        print(
            f"{res['n_vars']:<11}{res['n_constraints']:<13}{res_str:<8}"
            f"{res['time_ms']:<12.2f}{res['ratio_n3']:<15.3e}{res['peak_kb']:<14.2f}"
        )

    print("\n[Part 2] DPLL(T) Mixed Boolean-LRA Conflict-Learning Scaling (Farkas Lemmas)")
    print("-" * 88)
    print(
        f"{'Pairs (k)':<11}{'Atoms':<10}{'Clauses':<10}{'Result':<8}"
        f"{'Time (ms)':<12}{'Time/k^2 (s)':<15}{'Peak Mem (KB)':<14}"
    )
    print("-" * 88)

    for k in (4, 8, 12, 16, 20):
        res = benchmark_dpll_t_conflict_learning(k)
        res_str = "SAT" if res["is_sat"] else "UNSAT"
        print(
            f"{res['k_pairs']:<11}{res['atoms']:<10}{res['clauses']:<10}{res_str:<8}"
            f"{res['time_ms']:<12.2f}{res['ratio_k2']:<15.3e}{res['peak_kb']:<14.2f}"
        )

    print("=" * 88)


if __name__ == "__main__":
    main()
