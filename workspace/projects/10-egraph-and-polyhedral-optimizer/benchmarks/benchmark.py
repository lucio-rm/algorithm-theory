#!/usr/bin/env python3
"""
Empirical Performance & Memory Scaling Benchmark: Project 10
============================================================
Equality Saturation (`egg`-style E-Graph) & Polyhedral Affine Loop Optimizer.

Evaluates:
1. Part 1 — E-Graph Equality Saturation & Congruence Closure Scaling across initial
   expression sizes N in {15, 31, 63, 127, 255}, measuring saturation + rebuild
   wall-clock time (ms), e-classes, e-nodes, cost reduction factor, Time/(N log2 N),
   and tracemalloc Peak KB.
2. Part 2 — Polyhedral Exact Rational Simplex Schedule Synthesis & Tiled Execution
   Scaling across dependence constraint counts |D| in {8, 16, 32, 64, 128} in 3D
   loop nests, measuring wall-clock time (ms), schedule L1 norm, Time/|D|^2, and
   tracemalloc Peak KB.
"""

from __future__ import annotations

import math
import pathlib
import random
import sys
import time
import tracemalloc
from typing import Any, List, Tuple

_SRC_DIR = pathlib.Path(__file__).resolve().parent.parent / "src"
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))

from polyhedral_egraph_engine import (
    EGraph,
    PolyhedralDependenceSystem,
    build_standard_algebraic_rules,
    expr_cost,
)


def _build_nested_algebraic_tree(target_Pair_blocks: int) -> Tuple[Any, ...]:
    """
    Builds a balanced binary expression tree of redundant algebraic sub-blocks:
        ((a_i * x_i) + (a_i * y_i)) + (((z_i * 2) / 2) + (w_i * 1))
    Each block has 15 AST nodes and simplifies via equality saturation to
        (a_i * (x_i + y_i)) + (z_i + w_i)  (7 AST nodes, removing 2 multiplications and 1 division).
    """
    blocks: List[Tuple[Any, ...]] = []
    for i in range(target_Pair_blocks):
        blk = (
            "+",
            ("+", ("*", f"a_{i}", f"x_{i}"), ("*", f"a_{i}", f"y_{i}")),
            ("+", ("/", ("*", f"z_{i}", 2), 2), ("*", f"w_{i}", 1)),
        )
        blocks.append(blk)

    while len(blocks) > 1:
        next_level: List[Tuple[Any, ...]] = []
        for i in range(0, len(blocks), 2):
            if i + 1 < len(blocks):
                next_level.append(("+", blocks[i], blocks[i + 1]))
            else:
                next_level.append(blocks[i])
        blocks = next_level
    return blocks[0]


def _generate_3d_stencil_dependences(
    num_deps: int, seed: int = 42
) -> List[Tuple[int, int, int]]:
    """Generates `num_deps` causally consistent 3D stencil dependence vectors."""
    rng = random.Random(seed)
    deps: List[Tuple[int, int, int]] = [(1, -1, 0), (0, 1, -1), (0, 0, 1)]
    while len(deps) < num_deps:
        # Ensure positive dot product with c = (4, 2, 1)
        d0 = rng.randint(0, 3)
        d1 = rng.randint(-1, 2)
        d2 = rng.randint(-1, 3)
        if 4 * d0 + 2 * d1 + d2 >= 1:
            deps.append((d0, d1, d2))
    return deps[:num_deps]


def main() -> None:
    print("=" * 108)
    print("  PROJECT 10 BENCHMARK: E-GRAPH EQUALITY SATURATION & POLYHEDRAL AFFINE LOOP SCHEDULER")
    print("=" * 108)

    # ------------------------------------------------------------------
    # Part 1: E-Graph Equality Saturation Scaling
    # ------------------------------------------------------------------
    # Use core algebraic rules without unbounded associative-commutative permutations
    # to measure deterministic scaling across large AST sizes N.
    rules = [
        r
        for r in build_standard_algebraic_rules(include_associativity=False)
        if r.name not in {"comm-add", "comm-mul"}
    ]

    print("\n[Part 1] E-Graph Equality Saturation, Batched Rebuild & Cost Extraction Scaling")
    print("-" * 108)
    print(
        f"{'AST Nodes':<11}{'E-Classes':<11}{'E-Nodes':<10}{'Init Cost':<12}{'Opt Cost':<11}"
        f"{'Reduction':<11}{'Time (ms)':<12}{'Time/(N log2 N)':<17}{'Peak KB':<9}"
    )
    print("-" * 108)

    for num_blocks in (1, 2, 4, 8, 16):
        ast_tuple = _build_nested_algebraic_tree(num_blocks)
        init_cost = expr_cost(ast_tuple)

        tracemalloc.start()
        t0 = time.perf_counter()
        eg = EGraph()
        root_id = eg.add_expr(ast_tuple)
        init_nodes = eg.num_enodes()
        stats = eg.saturate(rules, max_iters=6, max_nodes=8000)
        opt_cost, _ = eg.extract_min_cost(root_id)
        elapsed = time.perf_counter() - t0
        _, peak_bytes = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        assert eg.verify_congruence_invariant()
        reduction = init_cost / max(1e-9, opt_cost)
        ratio_nlogn = elapsed / (init_nodes * max(1.0, math.log2(init_nodes)))
        red_str = f"{reduction:.2f}x"

        print(
            f"{init_nodes:<11}{stats.num_eclasses:<11}{stats.num_enodes:<10}"
            f"{init_cost:<12.1f}{opt_cost:<11.1f}{red_str:<11}"
            f"{elapsed * 1000.0:<12.2f}{ratio_nlogn:<17.3e}{peak_bytes / 1024.0:<9.1f}"
        )

    # ------------------------------------------------------------------
    # Part 2: Polyhedral Exact Rational Simplex Scheduling Scaling
    # ------------------------------------------------------------------
    print("\n[Part 2] Polyhedral 3D Affine Loop Schedule Synthesis (Exact Rational Simplex + Skewed Tiling)")
    print("-" * 112)
    print(
        f"{'Deps |D|':<10}{'Dim k':<7}{'Schedule c*':<14}{'L1 Norm':<9}{'Tilable Band':<32}"
        f"{'Simplex (ms)':<14}{'Time/|D|^3 (s)':<16}{'Peak KB':<8}"
    )
    print("-" * 112)

    for n_deps in (5, 15, 30, 45, 60):
        deps = _generate_3d_stencil_dependences(n_deps, seed=200 + n_deps)

        tracemalloc.start()
        t0 = time.perf_counter()
        pds = PolyhedralDependenceSystem(dimension=3, dependence_vectors=deps)
        sched = pds.find_valid_affine_schedule_simplex()
        band = pds.synthesize_skewed_tilable_band()
        elapsed = time.perf_counter() - t0
        _, peak_bytes = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        assert sched.is_feasible and sched.schedule_coeffs is not None
        assert pds.verify_schedule_causality(sched.schedule_coeffs)
        assert band is not None and pds.check_tilable_band(band)

        c_str = str(sched.schedule_coeffs)
        l1_norm = sum(abs(v) for v in sched.schedule_coeffs)
        band_str = f"{band[0]},{band[1]},{band[2]}"
        ratio_d3 = elapsed / (n_deps ** 3)

        print(
            f"{n_deps:<10}{3:<7}{c_str:<14}{l1_norm:<9}{band_str:<32}"
            f"{elapsed * 1000.0:<14.2f}{ratio_d3:<16.3e}{peak_bytes / 1024.0:<8.1f}"
        )

    print("=" * 108)


if __name__ == "__main__":
    main()
