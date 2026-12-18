# Stage 00: Prerequisites and Foundations (`00-prerequisites/`)

Welcome to **Stage 00** of the `theory-of-algorithms` curriculum. Before tackling the classical algorithm design paradigms of **Stage 01: Core Theory of Algorithms (`01-core-tda/`)**—Divide and Conquer, Greedy Algorithms, Backtracking, Dynamic Programming, Linear Programming, Network Flows, NP-Completeness Reductions, Approximation Algorithms, and Randomized Algorithms—a student or researcher must command four foundational pillars:

1. **Mathematical Foundations & Proof Techniques (`00.1`)**: How to state formal specifications, construct airtight proofs (induction, loop invariants, exchange arguments, potential functions), solve recurrence relations, and apply discrete probability and linear algebra.
2. **Core Data Structures (`00.2`)**: How Abstract Data Types (ADTs) are realized by concrete memory layouts with provable worst-case or amortized complexity guarantees.
3. **Graph Foundations (`00.3`)**: How discrete relational structures are represented, traversed (BFS/DFS), topologically ordered, decomposed into strongly connected or biconnected components, and optimized for shortest paths and minimum spanning trees.
4. **Elementary Algorithms & Sorting (`00.4`)**: How binary search operates on monotone predicates, how comparative sorting achieves $\Theta(n \log n)$ and why $\Omega(n \log n)$ is an information-theoretic barrier, and how non-comparative sorting and heap selection exploit structural assumptions.

---

## 1. Prerequisite Dependency Architecture

```mermaid
flowchart TD
    M1["00.1 Mathematical Foundations\nLogic, Induction, Invariants, Amortized Analysis,\nAsymptotics, Recurrences, Probability, Linear Algebra"]
    M2["00.2 Core Data Structures\nStacks, Queues, Linked Lists, Hash Tables (FNV-1a),\nBSTs, AVL Trees, B-Trees, Binary Heaps, Union-Find"]
    M3["00.3 Graph Foundations\nRepresentations, BFS/DFS, Bipartiteness, Topological Sort,\nTarjan SCCs, Bridges/Articulation Points, Dijkstra, Bellman-Ford, MST"]
    M4["00.4 Elementary Algorithms & Sorting\nMonotone Binary Search, Merge/Quick/Heapsort,\nDecision-Tree Lower Bound, Counting/Radix/Bucket Sort, Top-K"]
    M5["00.5 Diagnostic Assessment\n15 Cumulative Readiness Problems (Levels 0–5)\nBridging Stage 00 to Stage 01"]
    S1["Stage 01: Core Theory of Algorithms (01-core-tda/)"]

    M1 --> M2
    M1 --> M3
    M1 --> M4
    M2 --> M3
    M2 --> M4
    M3 --> M5
    M4 --> M5
    M5 --> S1
```

---

## 2. Module Navigation Table

| ID | Module | Directory | Theory Guide | Graded Exercises (Levels 0–5) | Reference Python Implementation |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **00.1** | **Mathematical Foundations & Proof Techniques** | [`mathematical-foundations/`](mathematical-foundations/) | [`theory/fundamentals.md`](mathematical-foundations/theory/fundamentals.md) | [`problems.md`](mathematical-foundations/exercises/problems.md) / [`solutions.md`](mathematical-foundations/exercises/solutions.md) | [`math_and_recurrences.py`](mathematical-foundations/python/math_and_recurrences.py) |
| **00.2** | **Core Data Structures** | [`data-structures/`](data-structures/) | [`theory/fundamentals.md`](data-structures/theory/fundamentals.md) | [`problems.md`](data-structures/exercises/problems.md) / [`solutions.md`](data-structures/exercises/solutions.md) | [`data_structures.py`](data-structures/python/data_structures.py) |
| **00.3** | **Graph Foundations** | [`graph-foundations/`](graph-foundations/) | [`theory/fundamentals.md`](graph-foundations/theory/fundamentals.md) | [`problems.md`](graph-foundations/exercises/problems.md) / [`solutions.md`](graph-foundations/exercises/solutions.md) | [`graph_algorithms.py`](graph-foundations/python/graph_algorithms.py) |
| **00.4** | **Elementary Algorithms & Sorting** | [`elementary-algorithms/`](elementary-algorithms/) | [`theory/fundamentals.md`](elementary-algorithms/theory/fundamentals.md) | [`problems.md`](elementary-algorithms/exercises/problems.md) / [`solutions.md`](elementary-algorithms/exercises/solutions.md) | [`sorting_and_searching.py`](elementary-algorithms/python/sorting_and_searching.py) |
| **00.5** | **Diagnostic Assessment** | [`diagnostic-exercises/`](diagnostic-exercises/) | [`README.md`](diagnostic-exercises/README.md) | [`problems.md`](diagnostic-exercises/problems.md) / [`solutions.md`](diagnostic-exercises/solutions.md) | Uses [`python/algorithms/`](../python/algorithms/) |

---

## 3. Shared Python Library (`python/algorithms/`)

All canonical data structures, graph algorithms, and sorting/searching routines developed in Stage 00 are also exported through [`python/algorithms/`](../python/algorithms/) so that Stage 01–04 implementations and test suites can import them directly using the Python 3 standard library alone.

To run the built-in self-tests across all Stage 00 Python modules:

```bash
python3 00-prerequisites/mathematical-foundations/python/math_and_recurrences.py
python3 00-prerequisites/data-structures/python/data_structures.py
python3 00-prerequisites/graph-foundations/python/graph_algorithms.py
python3 00-prerequisites/elementary-algorithms/python/sorting_and_searching.py
```

---

## 4. Stage 01 Readiness Checklist

Before advancing to [`01-core-tda/`](../01-core-tda/), verify that you can complete every item below from memory in a physical notebook:

- [ ] **Proof Techniques**: State and prove correctness of an iterative algorithm using a 3-part Loop Invariant (Initialization, Maintenance, Termination), and prove an amortized $O(1)$ bound using the Potential Method $\hat{c}_i = c_i + \Phi(D_i) - \Phi(D_{i-1})$.
- [ ] **Asymptotics & Recurrences**: Distinguish $O, \Omega, \Theta, o, \omega$ via formal quantifier definitions, solve $T(n) = aT(n/b) + f(n)$ across all three cases of the Master Theorem (including the logarithmic factor $\Theta(n^{\log_b a} \log^{k+1} n)$ extension), and handle unbalanced recurrences via recursion trees or substitution.
- [ ] **Discrete Probability**: Compute expected values via Indicator Random Variables and Linearity of Expectation without independence assumptions, and apply Markov's, Chebyshev's, and Chernoff's inequalities.
- [ ] **Data Structure Invariants**: Explain why Separate Chaining and Open Addressing (with `EMPTY`/`OCCUPIED`/`DELETED` tombstones) achieve $O(1)$ expected time under simple uniform hashing when $\alpha < 1$, derive the $O(\log n)$ height bound of AVL trees via Fibonacci numbers, and prove why Floyd's bottom-up `heapify` runs in $\Theta(n)$ time rather than $\Theta(n \log n)$.
- [ ] **Graph Theory & Algorithms**: Classify edges in a directed DFS forest (tree, back, forward, cross), prove that a directed graph is a DAG if and only if DFS yields no back edges, compute Strongly Connected Components (Tarjan) and Articulation Points/Bridges in $O(V+E)$ time, explain why Dijkstra fails on negative edge weights, and prove MST correctness via the Cut and Cycle properties.
- [ ] **Sorting & Lower Bounds**: Prove the $\Omega(n \log n)$ comparison-based sorting lower bound using binary decision trees and $\log_2(n!) = n \log_2 n - \Theta(n)$, and design $O(n+k)$ Counting Sort, $O(d(n+b))$ LSD Radix Sort, and $O(n \log k)$ streaming Top-$K$ selection algorithms.
