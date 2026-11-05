#!/usr/bin/env python3
"""
Interactive Algorithmic Sandbox (workspace/sandbox/sandbox.py)
--------------------------------------------------------------
Pre-configured playground importing all canonical data structures and algorithms
from the theory-of-algorithms repository.

Run:
    python3 workspace/sandbox/sandbox.py
"""

from __future__ import annotations
import pathlib
import sys

# Ensure root theory-of-algorithms repository is in python path
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import python as top


def demo_sandbox() -> None:
    print("=" * 70)
    print("Welcome to the theory-of-algorithms Personal Python Sandbox!")
    print("=" * 70)

    # 1. Master Theorem Recurrence Solver
    print("\n[1] Evaluating Recurrence T(n) = 3 T(n/2) + Theta(n^1):")
    res = top.solve_master_theorem(a=3, b=2, d=1.0, k=0.0)
    print(f"    Case: {res.case}")
    print(f"    Asymptotic Bound: {res.asymptotic_complexity}")

    # 2. AVL Balanced Search Tree
    print("\n[2] Testing AVL Tree Invariants:")
    tree = top.AVLTree()
    for val in [45, 12, 89, 34, 67, 23, 90, 11, 78]:
        tree.put(val, f"record_{val}")
    print(f"    AVL Tree Size: {len(tree)}")
    print(f"    AVL Balance Invariant Valid: {tree.check_avl_invariant()}")
    print(f"    Retrieve key 67: {tree.get(67)}")

    # 3. Maximum Flow via Dinic's Algorithm
    print("\n[3] Computing Dinic's Maximum Flow on 6-vertex Network:")
    # Network: s=0, v1=1, v2=2, v3=3, v4=4, t=5
    dinic = top.Dinic(num_vertices=6)
    dinic.add_edge(0, 1, 16)
    dinic.add_edge(0, 2, 13)
    dinic.add_edge(1, 2, 10)
    dinic.add_edge(2, 1, 4)
    dinic.add_edge(1, 3, 12)
    dinic.add_edge(3, 2, 9)
    dinic.add_edge(2, 4, 14)
    dinic.add_edge(4, 3, 7)
    dinic.add_edge(3, 5, 20)
    dinic.add_edge(4, 5, 4)
    max_flow_val = dinic.max_flow(source=0, sink=5)
    print(f"    Computed Max Flow: {max_flow_val} (Expected: 23)")

    # 4. Knuth's O(n^2) Optimal Binary Search Tree (DP Speedup)
    print("\n[4] Knuth O(n^2) Monge DP Speedup (Optimal Binary Search Tree):")
    freqs = [0.15, 0.10, 0.05, 0.10, 0.20]
    expected_cost = top.optimal_bst_knuth(freqs)
    print(f"    Key Frequencies: {freqs}")
    print(f"    Expected Search Cost: {expected_cost:.4f}")

    # 5. Evolutionary Optimization via Differential Evolution
    print("\n[5] Continuous Metaheuristic Optimization (Differential Evolution):")
    # Sphere benchmark function: minimize f(x) = sum(x_i^2)
    de = top.DifferentialEvolution(
        objective_func=lambda x: sum(xi**2 for xi in x),
        bounds=[(-5.0, 5.0)] * 4,
        pop_size=20,
        seed=42,
    )
    best_vector, best_fitness = de.solve(max_generations=50)
    print(f"    Target: Sphere Global Minimum (0.0000)")
    print(f"    Found Global Minimum: {best_fitness:.6f} at x={['{:.4f}'.format(v) for v in best_vector]}")

    print("\n" + "=" * 70)
    print("Sandbox ready! Write your custom experiments below or in this file.")
    print("=" * 70)


# -----------------------------------------------------------------------------
# Write your custom functions and experiments here!
# -----------------------------------------------------------------------------

def my_custom_experiment() -> None:
    pass


if __name__ == "__main__":
    demo_sandbox()
    my_custom_experiment()
