# 01.02 — Greedy Algorithms (`01-core-tda/greedy/`)

**Module ID**: `01.02`  
**Stage**: [`01-core-tda`](../README.md)  
**Prerequisites**: [`00.1 Mathematical Foundations`](../../00-prerequisites/mathematical-foundations/README.md), [`00.2 Core Data Structures`](../../00-prerequisites/data-structures/README.md), [`00.3 Graph Foundations`](../../00-prerequisites/graph-foundations/README.md)  
**Unlocks**: [`01.04 Dynamic Programming`](../dynamic-programming/README.md), [`01.06 Network Flows`](../network-flows/README.md), [`01.08 Approximation Algorithms`](../approximation-algorithms/README.md), [`02.01 Matroid & Submodular Optimization`](../../02-advanced-tda/matroid-and-submodular-optimization/README.md), [`02.06 Online Algorithms`](../../02-advanced-tda/online-and-learning-augmented-algorithms/README.md)

---

## 1. Module Overview

A **Greedy Algorithm** constructs a global solution iteratively by making a sequence of locally optimal, irrevocable decisions without backtracking or looking ahead at future subproblem combinations. Because simple myopic rules fail on the vast majority of combinatorial optimization problems, **the heart of the Greedy paradigm is mathematical proof theory**—specifically, distinguishing when a problem possesses the **Greedy Choice Property** and **Optimal Substructure**, and mastering the three canonical proof templates:

1. **Greedy Stays Ahead (Structural Induction)**: Proving that at every step $r$, the greedy prefix $g_1, \dots, g_r$ is at least as well-positioned as any feasible prefix $o_1, \dots, o_r$ (*Interval Scheduling*, *Highway Base Station Coverage*).
2. **Exchange Arguments (Local Perturbation of an Optimal Solution)**: Assuming an arbitrary optimal solution $\mathcal{O}$ that differs from the greedy solution $\mathcal{G}$, identifying the first disagreement or an inversion in $\mathcal{O}$, and swapping elements in $\mathcal{O}$ to bring it closer to $\mathcal{G}$ without worsening the objective (*Minimizing Maximum Lateness*, *Huffman Prefix-Free Coding*, *Fractional Knapsack*, *Belady's Farthest-in-Future Optimal Caching*, *Kruskal/Prim Cut Property*).
3. **Structural Lower-Bound Certificates (Duality Preview)**: Proving that the greedy algorithm produces a feasible solution of cost $k$ while simultaneously exhibiting a structural obstruction (such as the maximum overlap **depth** $d$) that forces *every* valid solution to have cost $\ge k$ (*Interval Partitioning / Classroom Allocation*).

```mermaid
flowchart TD
    G["Candidate Greedy Rule"] --> Check{"Does it always produce\nthe global optimum?"}
    Check -- "Yes: Prove Optimality" --> P1["Method 1: Greedy Stays Ahead\n(Interval Scheduling, Highway Antennas)"]
    Check -- "Yes: Prove Optimality" --> P2["Method 2: Exchange Argument\n(Max Lateness, Huffman, Caching, MST)"]
    Check -- "Yes: Prove Optimality" --> P3["Method 3: Structural Lower Bound\n(Interval Partitioning: colors = depth)"]
    Check -- "No: Refute Heuristic" --> CE["Construct Minimal Counterexample\n(0/1 Knapsack, Non-Canonical Coins, Bin Packing)"]
    CE --> Next["Transition to Dynamic Programming (01.04)\nor Approximation Algorithms (01.08)"]
```

---

## 2. File Guide

| File | Description |
| :--- | :--- |
| [`theory/fundamentals.md`](theory/fundamentals.md) | Complete 15-part theoretical treatise covering Greedy Stays Ahead, Exchange Arguments, Interval Scheduling, Interval Partitioning, Minimizing Maximum Lateness, Optimal Offline Caching (Belady), Huffman Coding, Fractional Knapsack, Dijkstra/Prim/Kruskal optimality, Matroid preview, and the **Counterexample Gallery**. |
| [`exercises/problems.md`](exercises/problems.md) | 18 graded exercises spanning **Levels 0–5**, integrating FIUBA TDA guide/RPL/exam/TP1 problems with Kleinberg–Tardos and matroid challenges, equipped with progressive `<details>` hints. |
| [`exercises/solutions.md`](exercises/solutions.md) | Complete proofs (Stays Ahead, Exchange, Cut Property), explicit counterexamples for flawed heuristics, complexity analyses, and runnable Python 3 implementations for all 18 exercises. |
| [`python/greedy_algorithms.py`](python/greedy_algorithms.py) | Pure-Python standard-library implementations of Interval Scheduling, Interval Partitioning, Minimize Max Lateness, Huffman Tree & Codec, Fractional Knapsack, Kruskal & Prim MST, Farthest-in-Future Caching, and Tree Minimum Dominating Set with built-in self-tests. |
| [`references.md`](references.md) | Annotated bibliography of primary papers (Huffman 1952, Kruskal 1956, Prim 1957, Dijkstra 1959, Belady 1966, Edmonds 1971) and textbooks. |
| [`gaps.md`](gaps.md) | Analysis of theoretical gaps in the undergraduate FIUBA coverage of Greedy Algorithms and how this module and [`02.01 Matroid & Submodular Optimization`](../../02-advanced-tda/matroid-and-submodular-optimization/README.md) bridge them. |

---

## 3. Mastery Checklist

Before advancing to [`01.04 Dynamic Programming`](../dynamic-programming/README.md) or [`02.01 Matroid & Submodular Optimization`](../../02-advanced-tda/matroid-and-submodular-optimization/README.md), verify that you can complete every item below from memory in your physical notebook:

- [ ] **Interval Scheduling Counterexamples**: Construct 3-interval counterexamples refuting *Earliest Start Time*, *Shortest Duration*, and *Fewest Conflicts* (requires 11 intervals), and prove *Earliest Finish Time* via **Greedy Stays Ahead** ($f(i_r) \le f(j_r)$).
- [ ] **Interval Partitioning Depth Certificate**: Define the **depth** $d$ of a set of intervals, prove that every valid coloring requires $\ge d$ classrooms, and prove that sorting by start time and assigning the first available color uses $\le d$ classrooms.
- [ ] **Exchange Argument for Maximum Lateness**: Define an **inversion** in a schedule, prove that every schedule with inversions has two **adjacent** inverted jobs $(i, j)$ with $d_i > d_j$, and prove that swapping $(i, j)$ preserves feasibility and satisfies $L'_{\max} \le L_{\max}$.
- [ ] **Huffman Prefix-Free Optimality**: Prove the sibling property (the two lowest-frequency symbols $x, y$ can be placed as sibling leaves at maximum depth) via an exchange argument, and prove why reducing $\Sigma \to \Sigma' = (\Sigma \setminus \{x, y\}) \cup \{z\}$ with $f_z = f_x + f_y$ satisfies $\text{ABL}(T) = \text{ABL}(T') + f_x + f_y$.
- [ ] **Fractional vs. 0/1 Knapsack**: Prove that sorting by value-to-weight density $v_i / w_i$ is optimal for Fractional Knapsack via a continuous mass-exchange argument, and construct a 2-item counterexample where $v_i/w_i$ is arbitrarily bad for 0/1 Knapsack.
- [ ] **Graph Cut & Cycle Properties**: State the **Cut Property** ($e$ is the lightest edge crossing cut $(S, V \setminus S)$) and prove via edge exchange in the fundamental cycle why both Kruskal's and Prim's algorithms compute a Minimum Spanning Tree.
- [ ] **Dijkstra's Non-Negative Weight Requirement**: Prove why the greedy invariant $d[u] = \delta(s, u)$ upon extraction fails when a negative-weight edge $(v, u)$ appears later on the frontier, and why adding a uniform constant $+C$ to all edges alters shortest paths by favoring paths with fewer edges!
- [ ] **Matroid Recognition**: State the three axioms of a Matroid $\mathcal{M} = (E, \mathcal{I})$ (non-emptiness, hereditary property, exchange property) and explain how the Rado–Edmonds Theorem unifies Kruskal's algorithm and unit-time scheduling with deadlines.
