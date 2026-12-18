#!/usr/bin/env python3
"""
Cross-stage quickstart demonstration for the Theory of Algorithms repository.

Exercises canonical Stage 00, Stage 01, and Stage 03 pure Python standard-library
implementations exported via `python/__init__.py` and `03-beyond-tda/branches/`.

Run from the repository root:
    python3 -B python/examples/quickstart_algorithms.py
"""

from __future__ import annotations

import importlib.util
import pathlib
import sys
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import python as top


def _load_branch_module(alias: str, rel_path: str):
    path = ROOT / rel_path
    spec = importlib.util.spec_from_file_location(alias, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load module spec at {path}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[alias] = mod
    spec.loader.exec_module(mod)
    return mod


def main() -> None:
    print("=== Theory of Algorithms: Quickstart Walkthrough ===")

    # 1. Stage 00 — Recurrence Analysis & Self-Balancing Trees
    res = top.solve_master_theorem(a=2, b=2, d=1)
    assert res.asymptotic_complexity == "Theta(n^1 * log(n))", res
    print(f"[Stage 00] Master Theorem T(n) = 2T(n/2) + n -> {res.asymptotic_complexity}")

    avl = top.AVLTree()
    for key in [42, 17, 63, 9, 25, 51, 88, 12]:
        avl.put(key, key * 10)
    assert avl.check_avl_invariant()
    assert avl.get(25) == 250
    print("[Stage 00] AVLTree (8 insertions): balance invariant satisfied.")

    # 2. Stage 01 — Divide & Conquer, Network Flows & DP Speedup
    prod = top.karatsuba_multiply(123456789, 987654321)
    assert prod == 123456789 * 987654321
    print(f"[Stage 01] Karatsuba multiplication verified: {prod}")

    dinic = top.Dinic(num_vertices=4)
    dinic.add_edge(0, 1, 10)
    dinic.add_edge(0, 2, 10)
    dinic.add_edge(1, 2, 1)
    dinic.add_edge(1, 3, 10)
    dinic.add_edge(2, 3, 10)
    flow = dinic.max_flow(source=0, sink=3)
    assert flow == 20, flow
    print(f"[Stage 01] Dinic max flow on 4-node diamond network: {flow}")

    cht = top.ConvexHullTrickDeque()
    # Add lines with monotonically decreasing slopes m: y = m*x + c (lower envelope)
    cht.add_line(5.0, 0.0)
    cht.add_line(2.0, 4.0)
    cht.add_line(-1.0, 16.0)
    q1 = cht.query(1.0)  # min(5, 6, 15) = 5.0
    q2 = cht.query(3.0)  # min(15, 10, 13) = 10.0
    q3 = cht.query(5.0)  # min(25, 14, 11) = 11.0
    assert abs(q1 - 5.0) < 1e-9 and abs(q2 - 10.0) < 1e-9 and abs(q3 - 11.0) < 1e-9
    print(f"[Stage 01] ConvexHullTrickDeque min-envelope queries at x=[1,3,5]: [{q1}, {q2}, {q3}]")

    # 3. Stage 01 — Exact Rational Simplex & Christofides 1.5-Approx Metric TSP
    # Maximize 3x + 2y subject to: x + y <= 4, 2x + y <= 6, x >= 0, y >= 0
    # Optimum at (x=2, y=2) with objective 10
    lp = top.ExactTwoPhaseSimplex(A=[[1, 1], [2, 1]], b=[4, 6], c=[3, 2])
    lp_res = lp.solve()
    assert lp_res.objective_value == Fraction(10)
    assert lp_res.primal_solution == [Fraction(2), Fraction(2)]
    print(f"[Stage 01] Exact Two-Phase Simplex optimum: z = {lp_res.objective_value} at x = {lp_res.primal_solution}")

    dist = [
        [0.0, 1.0, 2.0, 2.0],
        [1.0, 0.0, 1.0, 2.0],
        [2.0, 1.0, 0.0, 1.0],
        [2.0, 2.0, 1.0, 0.0],
    ]
    tour, tour_cost = top.metric_tsp_christofides(4, dist)
    assert set(tour) == {0, 1, 2, 3} and len(tour) == 4, tour
    assert tour_cost <= 1.5 * 5.0 + 1e-9  # OPT on this 4-vertex metric = 5.0
    print(f"[Stage 01] Christofides Metric TSP tour={tour}, cost={tour_cost:.2f}")

    # 4. Stage 03 — Randomized Numerical Linear Algebra Sketching
    rnla = _load_branch_module(
        "quickstart_rnla",
        "03-beyond-tda/branches/15-randomized-numerical-linear-algebra/randomized_linear_algebra.py",
    )
    jl = rnla.JohnsonLindenstrauss(input_dim=64, target_dim=32, seed=7)
    u = [1.0 if i < 16 else 0.0 for i in range(64)]
    v = [0.0 if i < 16 else 1.0 for i in range(64)]
    preserved, orig_sq, proj_sq = jl.verify_distance_preservation(u, v, epsilon=0.6)
    assert preserved
    print(
        f"[Stage 03] Johnson-Lindenstrauss R^64 -> R^32: "
        f"||u-v||^2={orig_sq:.1f}, sketched={proj_sq:.2f} (within eps=0.6)"
    )
    print("=== All Quickstart Assertions Passed ===")


if __name__ == "__main__":
    main()
