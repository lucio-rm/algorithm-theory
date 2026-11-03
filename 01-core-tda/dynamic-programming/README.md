# 01.04 — Dynamic Programming (`01-core-tda/dynamic-programming/`)

**Module ID**: `01.04`  
**Stage**: [`01-core-tda`](../README.md)  
**Prerequisites**: [`00.1 Mathematical Foundations`](../../00-prerequisites/mathematical-foundations/README.md), [`00.2 Core Data Structures`](../../00-prerequisites/data-structures/README.md), [`00.3 Graph Foundations`](../../00-prerequisites/graph-foundations/README.md), [`01.01 Divide and Conquer`](../divide-and-conquer/README.md)  
**Unlocks**: [`01.05 Linear Programming`](../linear-programming/README.md), [`01.06 Network Flows`](../network-flows/README.md), [`02.11 Fine-Grained Complexity`](../../02-advanced-tda/fine-grained-complexity/README.md)

---

## 1. Module Overview

When a problem breaks down into *overlapping* subproblems, naive recursion leads to exponential redundant computation. **Dynamic Programming (DP)**, formulated by Richard Bellman, computes every distinct subproblem **exactly once**, storing results in a structured memory table or DAG. By exploiting **Optimal Substructure** and an acyclic topological ordering over state space, Dynamic Programming bridges combinatorial search and polynomial-time optimization:

- **Mathematical Foundations of Bellman's Principle**: Formulating DP as shortest/longest path on a Directed Acyclic Graph (DAG), state invariants, and topological tabulation.
- **Space Optimization & Rolling Arrays**: Compressing 2D tables to 1D in-place arrays, ring buffers, and reverse loop invariants (distinguishing 0/1 Knapsack from Unbounded Knapsack).
- **Canonical Algorithmic Pillars**:
  1. *Prefix / Suffix DP*: 0/1 Knapsack, Subset Sum, Coin Change, and Longest Increasing Subsequence ($O(n^2)$ and $O(n \log n)$ patience sorting).
  2. *2D Grid & String Alignment*: Longest Common Subsequence (LCS) and Levenshtein Edit Distance with path reconstruction.
  3. *Interval / Substring DP*: Matrix Chain Multiplication and Optimal Binary Search Trees (OBST).
  4. *Bitmask DP*: Held-Karp Traveling Salesperson Problem ($O(n^2 2^n)$) and tree DP.
- **Flagship Research Contribution**: Exact minimum-cost path optimization on stratified planar triangular digraphs with horizontal bidirectional 2-cycles, achieving $\Theta(n^2) = \Theta(N)$ optimal runtime and eliminating Dijkstra's $\mathcal{O}(n^2 \log n)$ priority queue overhead via directional state decomposition and boundary dominance pruning.

```mermaid
flowchart LR
    DAG["State Space DAG G = (V, E)"] --> Topo["Topological Sort of States"]
    Topo --> Phase1["Evaluate Transitions in Topological Order\nOPT[s] = min (OPT[u] + cost(u, s))"]
    Phase1 --> SpaceOpt{"Space Optimization\nNeeded?"}
    SpaceOpt -- "Scalar Only" --> Rolling["Rolling Array Buffer\n(O(W) or O(n) space)"]
    SpaceOpt -- "Path Required" --> Staggered["Staggered Predecessor Table\n+ Backtracking Walk"]
    Rolling --> Out["Global Optimum Certified"]
    Staggered --> Out
```

---

## 2. File Guide

| File | Description |
| :--- | :--- |
| [`theory/fundamentals.md`](theory/fundamentals.md) | Complete 15-part theoretical treatise covering Bellman's Principle, DAG formulation, 0/1 and Unbounded Knapsack, Levenshtein Edit Distance, Matrix Chain Multiplication, Held-Karp Bitmask DP, and the pseudo-polynomial complexity trap. |
| [`theory/dag-and-stratified-dp.md`](theory/dag-and-stratified-dp.md) | Full English translation and comprehensive mathematical analysis of the flagship research paper on stratified triangular planar digraphs with horizontal bidirectional cycles ($\Omega(n^2)$ lower bound, $\Theta(n^2)$ DP, $\Theta(n)$ rolling array, boundary dominance pruning theorem, outperforming Dijkstra). |
| [`theory/dp-speedups-and-frontiers.md`](theory/dp-speedups-and-frontiers.md) | Advanced Dynamic Programming Optimizations: Monge properties, Quadrangle Inequality (Yao 1980), Knuth's $O(n^2)$ optimization, Convex Hull Trick (CHT), Li Chao Segment Trees, Aliens Trick (Lagrangian relaxation / WQS binary search), and Broken-Profile tilings. |
| [`exercises/problems.md`](exercises/problems.md) | 18 graded exercises spanning **Levels 0–5**, integrating FIUBA TDA guide/exam problems with advanced interval, tree, and bitmask DP challenges, equipped with progressive `<details>` hints. |
| [`exercises/solutions.md`](exercises/solutions.md) | Complete mathematical derivations, state definitions, recurrence proofs, space-optimization invariants, and runnable Python 3 implementations for all 18 exercises. |
| [`python/dynamic_programming.py`](python/dynamic_programming.py) | Pure-Python standard-library implementations of 0/1 Knapsack, LCS, Edit Distance, Matrix Chain Multiplication, LIS ($O(n \log n)$), Held-Karp TSP, and the Flagship Triangular Stratified DP solver with Dijkstra comparative benchmark. |
| [`python/dp_speedup_algorithms.py`](python/dp_speedup_algorithms.py) | Working implementations and benchmark tests of all 6 DP speedup techniques: Divide & Conquer DP, Knuth's OBST, Convex Hull Trick (CHT), Li Chao Segment Tree, Aliens Trick / WQS Binary Search, and Broken-Profile domino tilings. |
| [`references.md`](references.md) | Annotated bibliography of primary research papers (Bellman 1957, Levenshtein 1966, Held & Karp 1962, Avidan & Shamir 2007) and canonical textbooks. |
| [`gaps.md`](gaps.md) | Analysis of theoretical and practical gaps in the undergraduate FIUBA coverage of Dynamic Programming and how this module bridges them. |

---

## 3. Mastery Checklist

Before advancing to [`01.05 Linear Programming`](../linear-programming/README.md) or [`02.11 Fine-Grained Complexity`](../../02-advanced-tda/fine-grained-complexity/README.md), verify that you can perform every item below from memory in your physical notebook:

- [ ] **Bellman's Principle & DAG Equivalence**: State Bellman's Principle of Optimality, formulate an arbitrary DP problem as a shortest path on a Directed Acyclic Graph (DAG), and explain why state graphs with positive-weight directed cycles cannot be directly solved by 1-pass Bellman tabulation.
- [ ] **Knapsack Space Compression & Direction Invariant**: Write the 1D array implementation of 0/1 Knapsack and explain mathematically why iterating capacity backwards ($W \to w_i$) enforces the 0/1 constraint, whereas iterating forwards ($w_i \to W$) solves the Unbounded Knapsack problem.
- [ ] **Pseudo-Polynomial Complexity Rigor**: Explain why an $O(n W)$ algorithm is pseudo-polynomial rather than polynomial by expressing the input size in bits ($\beta = \lceil \log_2 W \rceil \implies W = 2^\beta$).
- [ ] **String Alignment & Edit Distance**: Write the 2D recurrence for Levenshtein distance, trace the back-pointer reconstruction to output the alignment script, and explain how to compress memory to $O(\min(m, n))$ using two rows.
- [ ] **Interval DP & Matrix Chain Parenthesization**: Formulate the $O(n^3)$ recurrence for Matrix Chain Multiplication $M[i][j] = \min_{i \le k < j} (M[i][k] + M[k+1][j] + p_{i-1} p_k p_j)$ and explain why the outer loop must iterate over chain length $l$ rather than starting index $i$.
- [ ] **Bitmask DP State Representation**: Formulate the Held-Karp algorithm for TSP ($O(n^2 2^n)$), define the state $C(S, v)$ using integer bitwise masks, and contrast its complexity with naive $O(n!)$ permutation search.
- [ ] **Stratified Triangular Digraph Flagship Results**:
  - State the Horizontal Monotonicity Lemma and explain why optimal paths on positive weights never reverse horizontal direction.
  - State and algebraically prove the Boundary Dominance Pruning Theorem for both left corner $(i, 0)$ and right corner $(i, i)$.
  - Prove the information-theoretic lower bound $\Omega(n^2)$ and explain why the two-phase bidirectional DP matches this lower bound, eliminating Dijkstra's $\log n$ factor.
  - Explain the computational asymmetry between data-invariant table generation ($\Theta(n^2)$) and topography-sensitive path reconstruction ($\Omega(n)$ best case vs $\Theta(n^2)$ worst-case "snake").
