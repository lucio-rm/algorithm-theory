"""
Algorithms and Data Structures Package.

Module: python/algorithms/__init__.py
Re-exports canonical Stage 00 and Stage 01 implementations for use across Stage 01–04.
"""

from __future__ import annotations

from pathlib import Path
import sys

# Ensure stage packages can be discovered
_STAGE00_ROOT = Path(__file__).resolve().parent.parent.parent / "00-prerequisites"
for _sub in [
    "data-structures",
    "graph-foundations",
    "elementary-algorithms",
    "mathematical-foundations",
]:
    _p = _STAGE00_ROOT / _sub / "python"
    if _p.exists() and str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

_STAGE01_ROOT = Path(__file__).resolve().parent.parent.parent / "01-core-tda"
for _sub in [
    "divide-and-conquer",
    "greedy",
    "backtracking",
    "dynamic-programming",
    "linear-programming",
    "network-flows",
    "reductions-and-complexity",
    "approximation-algorithms",
    "randomized-algorithms",
]:
    _p = _STAGE01_ROOT / _sub / "python"
    if _p.exists() and str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

from python.algorithms.data_structures import (
    BST,
    AVLTree,
    BinaryHeap,
    ChainedHashTable,
    DisjointSet,
    DynamicStack,
    LinkedQueue,
    ListIterator,
    OpenAddressingHashTable,
    SinglyLinkedList,
    fnv1a_64,
)
from python.algorithms.graph_algorithms import (
    Graph,
    articulation_points_and_bridges,
    bellman_ford,
    bfs,
    dfs_cycle_detection,
    dijkstra,
    is_bipartite,
    kruskal_mst,
    prim_mst,
    tarjan_scc,
    topological_sort_kahn,
)
from python.algorithms.math_and_recurrences import (
    compare_tail_bounds_bernoulli_sum,
    evaluate_recurrence_exact,
    simulate_dynamic_array_potential,
    solve_akra_bazzi_exponent,
    solve_master_theorem,
)
from python.algorithms.sorting_and_searching import (
    binary_search,
    binary_search_predicate,
    bucket_sort,
    counting_sort,
    find_peak,
    heapsort,
    merge_sort,
    quicksort,
    radix_sort_lsd,
    streaming_top_k,
)

# Stage 01 Re-exports
from python.algorithms.network_flows import (
    Dinic,
    EdmondsKarp,
    bipartite_matching,
)
from python.algorithms.divide_and_conquer import (
    karatsuba_multiply,
    count_inversions,
    bfprt_select,
)
from python.algorithms.greedy_algorithms import (
    interval_scheduling,
    fractional_knapsack,
    huffman_encode,
    huffman_decode,
    build_huffman_tree,
)
from python.algorithms.backtracking import (
    n_queens_solve,
    tsp_branch_and_bound,
    solve_sudoku,
)
from python.algorithms.dynamic_programming import (
    knapsack_01,
    longest_common_subsequence,
    edit_distance,
    triangular_pyramid_dp,
)
from python.algorithms.simplex_and_duality import (
    ExactTwoPhaseSimplex,
    solve_lp,
)
from python.algorithms.reductions_and_2sat import (
    TwoSATSolver,
    Reductions,
    Verifiers,
)
from python.algorithms.approximation_algorithms import (
    metric_tsp_christofides,
    knapsack_fptas,
    vertex_cover_matching_2approx,
)
from python.algorithms.randomized_algorithms import (
    karger_min_cut,
    karger_stein_fast_min_cut,
    randomized_quicksort,
    freivalds_verify,
    miller_rabin_test,
)
from python.algorithms.dp_speedups import (
    optimal_bst_knuth,
    ConvexHullTrickDeque,
    LiChaoTree,
    solve_partition_divide_and_conquer,
    aliens_trick_max_weight_k_intervals,
    count_domino_tilings_broken_profile,
)
from python.algorithms.evolutionary_algorithms import (
    GeneticAlgorithmMaxSAT,
    PermutationGATSP,
    SimulatedAnnealingTSP,
    DifferentialEvolution,
    ParticleSwarmOptimization,
    AntColonyOptimizationTSP,
)

__all__ = [
    # Data Structures
    "DynamicStack",
    "LinkedQueue",
    "SinglyLinkedList",
    "ListIterator",
    "fnv1a_64",
    "ChainedHashTable",
    "OpenAddressingHashTable",
    "BST",
    "AVLTree",
    "BinaryHeap",
    "DisjointSet",
    # Graph Algorithms
    "Graph",
    "bfs",
    "is_bipartite",
    "dfs_cycle_detection",
    "topological_sort_kahn",
    "tarjan_scc",
    "articulation_points_and_bridges",
    "dijkstra",
    "bellman_ford",
    "prim_mst",
    "kruskal_mst",
    # Sorting and Searching
    "binary_search",
    "binary_search_predicate",
    "find_peak",
    "merge_sort",
    "quicksort",
    "heapsort",
    "counting_sort",
    "radix_sort_lsd",
    "bucket_sort",
    "streaming_top_k",
    # Math & Recurrences
    "solve_master_theorem",
    "solve_akra_bazzi_exponent",
    "evaluate_recurrence_exact",
    "simulate_dynamic_array_potential",
    "compare_tail_bounds_bernoulli_sum",
    # Core TDA Algorithms
    "Dinic",
    "EdmondsKarp",
    "bipartite_matching",
    "karatsuba_multiply",
    "count_inversions",
    "bfprt_select",
    "interval_scheduling",
    "fractional_knapsack",
    "huffman_encode",
    "huffman_decode",
    "build_huffman_tree",
    "n_queens_solve",
    "tsp_branch_and_bound",
    "solve_sudoku",
    "knapsack_01",
    "longest_common_subsequence",
    "edit_distance",
    "triangular_pyramid_dp",
    "ExactTwoPhaseSimplex",
    "solve_lp",
    "TwoSATSolver",
    "Reductions",
    "Verifiers",
    "metric_tsp_christofides",
    "knapsack_fptas",
    "vertex_cover_matching_2approx",
    "karger_min_cut",
    "karger_stein_fast_min_cut",
    "randomized_quicksort",
    "freivalds_verify",
    "miller_rabin_test",
    # DP Speedups & Advanced Frontiers
    "optimal_bst_knuth",
    "ConvexHullTrickDeque",
    "LiChaoTree",
    "solve_partition_divide_and_conquer",
    "aliens_trick_max_weight_k_intervals",
    "count_domino_tilings_broken_profile",
    # Evolutionary & Nature-Inspired Metaheuristics
    "GeneticAlgorithmMaxSAT",
    "PermutationGATSP",
    "SimulatedAnnealingTSP",
    "DifferentialEvolution",
    "ParticleSwarmOptimization",
    "AntColonyOptimizationTSP",
]
