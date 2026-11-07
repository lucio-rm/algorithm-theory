# 01.03 — Backtracking & State-Space Search (`01-core-tda/backtracking/`)

**Module ID**: `01.03`  
**Stage**: [`01-core-tda`](../README.md)  
**Prerequisites**: [`00.1 Mathematical Foundations`](../../00-prerequisites/mathematical-foundations/README.md), [`00.2 Core Data Structures`](../../00-prerequisites/data-structures/README.md), [`00.3 Graph Foundations`](../../00-prerequisites/graph-foundations/README.md)  
**Unlocks**: [`01.07 Reductions & Complexity`](../reductions-and-complexity/README.md), [`01.08 Approximation Algorithms`](../approximation-algorithms/README.md), [`02.04 Parameterized Complexity`](../../02-advanced-tda/parameterized-algorithms-and-treewidth/README.md)

---

## 1. Module Overview

When a problem is NP-hard, polynomial-time algorithms are conjectured not to exist. Yet applications demand exact answers. **Backtracking** systematically explores the solution space by structuring candidates into an **implicit State-Space Tree** explored via Depth-First Search (DFS). Through aggressive **feasibility pruning** and **optimality bounding (Branch-and-Bound)**, Backtracking eliminates astronomical regions of the combinatorial tree without ever generating them.

- **Foundational State-Space Search**: The canonical **Choose-Explore-Unchoose** paradigm, recursive state restoration invariants, and avoiding mutable state leakage.
- **Constraint Satisfaction Problems (CSPs)**: Variable and value ordering heuristics (**Minimum Remaining Values / MRV**, Degree heuristic, Least Constrained Value / LCV), forward checking, and arc consistency.
- **Branch-and-Bound (B&B)**: Dual-bound pruning using continuous relaxations (Fractional Knapsack bounding for 0/1 Knapsack, 1-Tree / MST relaxations for TSP).
- **Advanced State Representation**: Bitmask $N$-Queens ($O(1)$ collision checks via bitwise shifts) and Knuth's **Algorithm X & Dancing Links (DLX)** for exact cover and generalized Sudoku.

```mermaid
flowchart TD
    Node["Partial Assignment Pₖ"] --> CheckFeas{"Feasibility Test\nViolates(Pₖ)?"}
    CheckFeas -- "Yes" --> PruneFeas["[PRUNE] Subtree\n(Backtrack to parent)"]
    CheckFeas -- "No" --> CheckOpt{"Branch & Bound\nBound(Pₖ) ≥ Incumbent?"}
    CheckOpt -- "Yes" --> PruneOpt["[PRUNE] Subtree\n(Suboptimal branch)"]
    CheckOpt -- "No" --> LeafCheck{"Complete Assignment\nk == n?"}
    LeafCheck -- "Yes" --> UpdateSol["Update Best Solution / Record Solution"]
    LeafCheck -- "No" --> Heuristic["Select Next Variable (MRV)\nIterate Values (LCV)"]
    Heuristic --> Recurse["Choose → Recurse → Unchoose"]
```

---

## 2. File Guide

| File | Description |
| :--- | :--- |
| [`theory/fundamentals.md`](theory/fundamentals.md) | Complete 15-part theoretical treatise covering State-Space Trees, Feasibility and Optimality pruning, MRV/LCV heuristics, Bitmask $N$-Queens, Knapsack Branch-and-Bound, Held-Karp 1-Tree bounds for TSP, Algorithm X / Dancing Links, and proofs of termination and admissibility. |
| [`exercises/problems.md`](exercises/problems.md) | 18 graded exercises spanning **Levels 0–5**, integrating FIUBA TDA guide/exam problems (Knight's Tour, Subset Sum, Graph Coloring, Hamiltonian Cycle, Sudoku) with advanced research problems, equipped with progressive `<details>` hints. |
| [`exercises/solutions.md`](exercises/solutions.md) | Complete mathematical proofs, state-space tree traces, bounding function admissibility proofs, and runnable Python 3 implementations for all 18 exercises. |
| [`python/backtracking.py`](python/backtracking.py) | Pure-Python standard-library implementations of Bitmask $N$-Queens, Branch-and-Bound 0/1 Knapsack, Sudoku Solver with MRV, Graph Coloring, and TSP Branch-and-Bound with built-in self-tests. |
| [`references.md`](references.md) | Annotated bibliography of primary research papers (Golomb & Baumert 1965, Knuth 2000 Dancing Links, Land & Doig 1960 Branch-and-Bound, Held & Karp 1970) and canonical textbooks. |
| [`gaps.md`](gaps.md) | Analysis of theoretical and practical gaps in the undergraduate FIUBA coverage of Backtracking and how this module bridges them. |

---

## 3. Mastery Checklist

Before advancing to [`01.07 Reductions & Complexity`](../reductions-and-complexity/README.md) or [`02.04 Parameterized Complexity`](../../02-advanced-tda/parameterized-algorithms-and-treewidth/README.md), verify that you can perform every item below from memory in your physical notebook:

- [ ] **Choose-Explore-Unchoose Invariant**: Write the canonical recursive backtracking template, explaining why state restoration must occur immediately following the recursive call and how mutable state leakage causes sister-branch corruption.
- [ ] **State-Space Tree Geometry**: Given a problem with $n$ variables each with domain size $d$, calculate the maximum number of nodes in the implicit tree $\frac{d^{n+1}-1}{d-1}$ and explain why DFS requires only $O(n)$ stack space compared to $O(d^n)$ for BFS.
- [ ] **Bitmask $N$-Queens**: Derive the three bitmasks (`cols`, `diag1`, `diag2`), explain the left shift `(diag1 | bit) << 1` and right shift `(diag2 | bit) >> 1`, and write the single-line bitwise formula for extracting legal positions.
- [ ] **Branch-and-Bound Admissibility**: Define an admissible bounding function, and prove mathematically that pruning when $U(P) \le V_{\text{best}}$ (in maximization) cannot eliminate any optimal integer solution.
- [ ] **Relaxation Bounding for 0/1 Knapsack**: Formulate the Continuous (Fractional) Knapsack relaxation at an arbitrary node in the search tree and prove why its objective value is an upper bound on the integer completion.
- [ ] **MRV Heuristic (Fail-First)**: Explain why choosing the variable with the smallest remaining domain minimizes the branching factor at the top of the search tree, drastically reducing total explored nodes.
- [ ] **Exact Cover & Algorithm X**: Explain how Knuth's Algorithm X models Sudoku as an exact matrix cover problem, and explain how Dancing Links (DLX) uses 2D circular doubly linked lists to perform $O(1)$ column covering and uncovering.
- [ ] **Symmetry Breaking**: Identify at least two combinatorial problems ($N$-Queens, Graph Coloring, Set Partitioning) where rotational, reflective, or permutation symmetries multiply search space size, and write the algebraic constraints to eliminate symmetric branches.
