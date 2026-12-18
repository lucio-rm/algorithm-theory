# Module 00.3: Graph Foundations

**Stage**: `00-prerequisites`  
**Directory**: `00-prerequisites/graph-foundations/`

---

## 1. Overview

Graphs model discrete relationships, network topologies, state transition spaces, and dependency constraints. A command of foundational graph representations, traversal invariants, component decompositions, and optimization algorithms is essential before addressing network flows, matching, NP-completeness reductions, or approximation algorithms in Stage 01.

This module provides exhaustive theoretical treatments, mathematical proofs, and standard-library Python 3 reference implementations for all core graph algorithms.

## 2. Contents of This Module

- **[`theory/fundamentals.md`](theory/fundamentals.md)**:
  1. Formal Graph Definitions: Directed/Undirected graphs, Handshaking Lemmas, Density.
  2. Graph Representations: Adjacency Matrix, Adjacency Map, Edge List trade-offs.
  3. Breadth-First Search (BFS): Queue distance monotonicity invariant, unweighted shortest paths, 2-coloring bipartiteness proof ($G$ is bipartite $\iff$ no odd cycles).
  4. Depth-First Search (DFS): Discovery and finishing timestamps, Parenthesis Theorem, edge classification (tree, back, forward, cross), cycle detection in directed and undirected graphs.
  5. Topological Sorting: Kahn's in-degree queue algorithm, DFS post-order reversal, Hamiltonian path uniqueness theorem.
  6. Strongly Connected Components: Tarjan's low-link algorithm, stack invariant, Condensation DAG.
  7. Articulation Points & Bridges: Hopcroft-Tarjan DFS biconnectivity theorems.
  8. Single-Source Shortest Paths: Dijkstra's greedy cut relaxation ($w \ge 0$), negative weight failure mechanism, Bellman-Ford dynamic programming and negative cycle detection.
  9. Minimum Spanning Trees: Cut and Cycle properties (exchange argument proofs), Prim's algorithm vs. Kruskal's algorithm (with Union-Find).
  10. Interactive `<details>` checkpoints testing conceptual edge cases.
- **[`exercises/problems.md`](exercises/problems.md)**: 15 graded exercises across **Levels 0–5** with collapsible hints, incorporating the classic FIUBA AyED graph problem set.
- **[`exercises/solutions.md`](exercises/solutions.md)**: Complete mathematical proofs, step-by-step traces, complexity derivations, and complete Python implementations for all 15 problems.
- **[`python/graph_algorithms.py`](python/graph_algorithms.py)**: Tested Python 3 reference implementations using only the standard library (`Graph`, `bfs`, `is_bipartite`, `dfs_cycle_detection`, `topological_sort_kahn`, `tarjan_scc`, `articulation_points_and_bridges`, `dijkstra`, `bellman_ford`, `prim_mst`, and `kruskal_mst`).

## 3. Connections to Later Modules

- **BFS / Bipartiteness / 2-Coloring** $\longrightarrow$ Max-Flow / Min-Cut (`01.06`) and Bipartite Matching (`01.06`).
- **DFS / Articulation Points / Bridges** $\longrightarrow$ Planar graph testing and 2-Connected components in advanced network survivability (`02.08`).
- **Topological Sorting** $\longrightarrow$ Dynamic Programming on DAGs (`01.04`).
- **Tarjan SCCs** $\longrightarrow$ 2-SAT linear time solver via implication graphs (`01.07`).
- **Dijkstra & Bellman-Ford** $\longrightarrow$ Johnson's All-Pairs Shortest Path algorithm, Min-Cost Maximum Flow (`01.06`).
- **Prim & Kruskal MST** $\longrightarrow$ Metric TSP 2-approximation (`01.08`), Steiner Trees, and Gomory-Hu cut trees (`02.08`).

## 4. Mastery Verification Checklist

Before advancing past Module `00.3`, verify every competency below without external notes:

- [ ] **BFS Distance Monotonicity & 2-Coloring**: Prove that BFS visits vertices in non-decreasing shortest-hop distance and decides bipartiteness iff $G$ contains no odd cycle.
- [ ] **DFS Timestamps & Edge Classification**: Prove the Parenthesis Theorem and White-Path Theorem, classify tree/back/forward/cross edges, and characterize DAGs via absence of back edges.
- [ ] **Topological Sort & Tarjan SCCs**: Implement both Kahn's algorithm and DFS post-order reversal, and prove Tarjan's low-link stack invariant produces the reverse topological order of the condensation DAG in $O(V + E)$.
- [ ] **Articulation Points & Bridges**: Derive Hopcroft–Tarjan's `low[v] >= disc[u]` and `low[v] > disc[u]` conditions (plus the root multi-child edge case) for undirected biconnectivity.
- [ ] **Shortest Paths (Dijkstra vs. Bellman–Ford)**: Prove Dijkstra's settled-vertex cut invariant under $w(e) \ge 0$, construct a negative-edge counterexample where Dijkstra fails, and prove Bellman–Ford's $V$-th pass negative-cycle detection.
- [ ] **MST Cut & Cycle Properties + Verification**: Prove both MST exchange properties, compare Prim vs. Kruskal complexity, solve all 15 problems in [`exercises/problems.md`](exercises/problems.md) against [`exercises/solutions.md`](exercises/solutions.md), and verify [`python/graph_algorithms.py`](python/graph_algorithms.py).
