#!/usr/bin/env python3
"""
Empirical Performance & Memory Scaling Benchmark: Project 08 (WCOJ Leapfrog Triejoin Engine)
============================================================================================

Demonstrates:
1. Part 1 — Adversarial Lollipop Graph Scaling:
   WCOJ O(m^{1.5} log m) time and O(1) extra query execution memory (0 intermediate tuples)
   vs Binary Hash Join Omega(m^2) intermediate tuple blowout and peak memory via tracemalloc.
2. Part 2 — Symmetric 3-Hub Adversarial Query (Ngo-Porat-Re-Rudra):
   All 3 pairwise Binary Hash Join orders materialize k^2 = Omega(m^2) intermediate tuples
   while Q_Delta is empty, whereas WCOJ executes in O(k log k) time with 0 intermediates.
3. Part 3 — Cyclic 4-Cycle (C_4) Query Scaling vs Atserias-Grohe-Marx (AGM) m^2 Bound.
"""

from __future__ import annotations

import math
import pathlib
import sys
import time
import tracemalloc
from typing import List, Tuple

_PROJECT_DIR = pathlib.Path(__file__).resolve().parent
if str(_PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(_PROJECT_DIR))

import project as p08


def _measure_wcoj_query_execution(
    global_order: List[str],
    tries: List[p08.SortedRelationTrie],
) -> Tuple[List[Tuple[int, ...]], p08.QueryMetrics, float]:
    """Measures WCOJ join execution time and extra execution peak memory (KB) on pre-built tries."""
    engine = p08.LeapfrogTrieJoin(global_order, tries)
    tracemalloc.start()
    res, metrics = engine.execute()
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return res, metrics, peak_bytes / 1024.0


def _measure_bhj_query_execution(
    tables: List[p08.RelationTable],
    output_order: List[str],
) -> Tuple[List[Tuple[int, ...]], p08.QueryMetrics, float]:
    """Measures Binary Hash Join execution time and peak intermediate memory (KB)."""
    tracemalloc.start()
    res, metrics = p08.execute_binary_hash_join_plan(tables, output_order)
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return res, metrics, peak_bytes / 1024.0


def _build_skewed_c4_relations(
    k: int,
) -> Tuple[
    List[Tuple[int, int]],
    List[Tuple[int, int]],
    List[Tuple[int, int]],
    List[Tuple[int, int]],
]:
    """Constructs skewed 4-cycle relations R(A,B), S(B,C), T(C,D), U(A,D) of size O(k).

    In Binary Hash Join ((R |><| S) |><| T) |><| U:
    - R has hub B=0 connected from A in 1..k, plus valid cycle A=0 -> B in 1..6.
    - S has hub B=0 connected to C in 1..k, so R |><| S materializes k^2 = Omega(m^2) tuples!
    - U(A,D) only contains A=0 (the valid 4-cycles), which WCOJ intersects with R(A,B) on A
      at the root trie level before ever expanding B=0!
    """
    r_ab = [(a, 0) for a in range(1, k + 1)] + [(0, b) for b in range(1, 7)]
    s_bc = [(0, c) for c in range(1, k + 1)] + [(b, b * 10) for b in range(1, 7)]
    t_cd = [(c, 999) for c in range(1, k + 1)] + [(b * 10, 1000 + b) for b in range(1, 7)]
    u_ad = [(0, 1000 + b) for b in range(1, 7)] + [(a + k + 10, 888) for a in range(1, k + 1)]
    return r_ab, s_bc, t_cd, u_ad


def main() -> None:
    print("=" * 116)
    print("  PROJECT 08 BENCHMARK: WORST-CASE OPTIMAL JOIN (LEAPFROG TRIEJOIN) VS BINARY HASH JOIN")
    print("=" * 116)

    # ------------------------------------------------------------------
    # Part 1: Adversarial Lollipop Graph Scaling
    # ------------------------------------------------------------------
    print("\n[Part 1] Adversarial Lollipop Graph Scaling (star_leaves=k, clique=ceil(sqrt(k)))")
    print("-" * 116)
    print(
        f"{'k':<6}{'Edges m':<9}{'Tris':<7}{'AGM m^1.5':<11}{'BHJ Interm':<12}{'WCOJ Int':<10}"
        f"{'BHJ(ms)':<9}{'WCOJ(ms)':<10}{'WCOJ/(m^1.5lgm)':<17}{'BHJ KB':<10}{'WCOJ KB':<9}"
    )
    print("-" * 116)

    for k in (50, 100, 200, 300, 400):
        c = max(3, int(math.ceil(math.sqrt(k))))
        edges = p08.build_adversarial_lollipop_graph(star_leaves=k, clique_size=c)
        m = len(edges)
        agm_bound, _ = p08.compute_agm_bound(
            ["A", "B", "C"],
            [("R", ["A", "B"], m), ("S", ["B", "C"], m), ("T", ["A", "C"], m)],
        )

        tries = [
            p08.SortedRelationTrie("R", ["A", "B"], edges),
            p08.SortedRelationTrie("S", ["B", "C"], edges),
            p08.SortedRelationTrie("T", ["A", "C"], edges),
        ]
        tables = [
            p08.RelationTable("R", ("A", "B"), tuple(edges)),
            p08.RelationTable("S", ("B", "C"), tuple(edges)),
            p08.RelationTable("T", ("A", "C"), tuple(edges)),
        ]

        w_res, w_m, w_kb = _measure_wcoj_query_execution(["A", "B", "C"], tries)
        b_res, b_m, b_kb = _measure_bhj_query_execution(tables, ["A", "B", "C"])

        assert set(w_res) == set(b_res)
        assert len(w_res) <= agm_bound + 1e-6
        denom = (m ** 1.5) * max(1.0, math.log2(m))
        w_ratio = w_m.elapsed_seconds / denom

        print(
            f"{k:<6}{m:<9}{len(w_res):<7}{agm_bound:<11.1f}"
            f"{b_m.intermediate_tuples_materialized:<12}{w_m.intermediate_tuples_materialized:<10}"
            f"{b_m.elapsed_seconds * 1000.0:<9.2f}{w_m.elapsed_seconds * 1000.0:<10.2f}"
            f"{w_ratio:<17.3e}{b_kb:<10.1f}{w_kb:<9.2f}"
        )

    # ------------------------------------------------------------------
    # Part 2: Symmetric 3-Hub Adversarial Query Across All 3 Join Orders
    # ------------------------------------------------------------------
    print("\n[Part 2] Symmetric 3-Hub Adversarial Query (All 3 Pairwise Binary Join Orders Blow Up; Output = 0)")
    print("-" * 116)
    print(
        f"{'k':<6}{'|R|=|S|=|T|':<13}{'BHJ (R*S)*T':<13}{'BHJ (S*T)*R':<13}{'BHJ (R*T)*S':<13}"
        f"{'WCOJ Int':<10}{'BHJ(ms)':<10}{'WCOJ(ms)':<10}{'BHJ KB':<10}{'WCOJ KB':<9}{'Edges/sec':<11}"
    )
    print("-" * 116)

    for k in (100, 200, 300, 400):
        R, S, T = p08.build_three_hub_adversarial_relations(k)
        tries = [
            p08.SortedRelationTrie("R", ["A", "B"], R),
            p08.SortedRelationTrie("S", ["B", "C"], S),
            p08.SortedRelationTrie("T", ["A", "C"], T),
        ]
        tab_r = p08.RelationTable("R", ("A", "B"), tuple(R))
        tab_s = p08.RelationTable("S", ("B", "C"), tuple(S))
        tab_t = p08.RelationTable("T", ("A", "C"), tuple(T))

        w_res, w_m, w_kb = _measure_wcoj_query_execution(["A", "B", "C"], tries)
        b1_res, b1_m, b1_kb = _measure_bhj_query_execution([tab_r, tab_s, tab_t], ["A", "B", "C"])
        _, b2_m, _ = _measure_bhj_query_execution([tab_s, tab_t, tab_r], ["A", "B", "C"])
        _, b3_m, _ = _measure_bhj_query_execution([tab_r, tab_t, tab_s], ["A", "B", "C"])

        assert w_res == [] and b1_res == []
        total_edges = len(R) + len(S) + len(T)
        edges_per_sec = total_edges / max(1e-12, w_m.elapsed_seconds)

        print(
            f"{k:<6}{len(R):<13}{b1_m.intermediate_tuples_materialized:<13}"
            f"{b2_m.intermediate_tuples_materialized:<13}{b3_m.intermediate_tuples_materialized:<13}"
            f"{w_m.intermediate_tuples_materialized:<10}{b1_m.elapsed_seconds * 1000.0:<10.2f}"
            f"{w_m.elapsed_seconds * 1000.0:<10.2f}{b1_kb:<10.1f}{w_kb:<9.2f}{edges_per_sec:<11.0f}"
        )

    # ------------------------------------------------------------------
    # Part 3: 4-Cycle (C_4) Cyclic Query Scaling
    # ------------------------------------------------------------------
    print("\n[Part 3] 4-Cycle Q_C4(A,B,C,D) Skewed Scaling vs AGM Fractional Edge Cover Bound (m^2)")
    print("-" * 116)
    print(
        f"{'Hub k':<8}{'Edges m':<10}{'C4 Out':<9}{'AGM m^2':<13}{'BHJ Interm':<13}"
        f"{'WCOJ Int':<10}{'BHJ (ms)':<11}{'WCOJ (ms)':<11}{'BHJ KB':<10}{'WCOJ KB':<9}"
    )
    print("-" * 116)

    for k in (50, 100, 200, 300):
        r_ab, s_bc, t_cd, u_ad = _build_skewed_c4_relations(k)
        m = len(r_ab)
        agm_c4, _ = p08.compute_agm_bound(
            ["A", "B", "C", "D"],
            [
                ("R", ["A", "B"], len(r_ab)),
                ("S", ["B", "C"], len(s_bc)),
                ("T", ["C", "D"], len(t_cd)),
                ("U", ["A", "D"], len(u_ad)),
            ],
        )

        tries_c4 = [
            p08.SortedRelationTrie("R", ["A", "B"], r_ab),
            p08.SortedRelationTrie("S", ["B", "C"], s_bc),
            p08.SortedRelationTrie("T", ["C", "D"], t_cd),
            p08.SortedRelationTrie("U", ["A", "D"], u_ad),
        ]
        tables_c4 = [
            p08.RelationTable("R", ("A", "B"), tuple(r_ab)),
            p08.RelationTable("S", ("B", "C"), tuple(s_bc)),
            p08.RelationTable("T", ("C", "D"), tuple(t_cd)),
            p08.RelationTable("U", ("A", "D"), tuple(u_ad)),
        ]

        w_c4, wm_c4, w_c4_kb = _measure_wcoj_query_execution(["A", "B", "C", "D"], tries_c4)
        b_c4, bm_c4, b_c4_kb = _measure_bhj_query_execution(tables_c4, ["A", "B", "C", "D"])

        assert set(w_c4) == set(b_c4)
        print(
            f"{k:<8}{m:<10}{len(w_c4):<9}{agm_c4:<13.1f}"
            f"{bm_c4.intermediate_tuples_materialized:<13}{wm_c4.intermediate_tuples_materialized:<10}"
            f"{bm_c4.elapsed_seconds * 1000.0:<11.2f}{wm_c4.elapsed_seconds * 1000.0:<11.2f}"
            f"{b_c4_kb:<10.1f}{w_c4_kb:<9.2f}"
        )

    print("=" * 116)


if __name__ == "__main__":
    main()
