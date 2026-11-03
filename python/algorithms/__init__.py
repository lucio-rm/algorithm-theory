"""
Algorithms and Data Structures Package.

Module: python/algorithms/__init__.py
Re-exports canonical Stage 00 implementations for use across Stage 01–04.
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
]
