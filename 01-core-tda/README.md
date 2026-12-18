# Stage 01: Core Theory of Algorithms (`01-core-tda/`)

**Stage**: `01` — Core Theory of Algorithms (Undergraduate Honors to First-Year Graduate Level)  
**Prerequisites**: [`00-prerequisites/`](../00-prerequisites/) (Mathematical Foundations, Core Data Structures, Graph Foundations, Elementary Sorting & Search)  
**Unlocks**: [`02-advanced-tda/`](../02-advanced-tda/), [`03-beyond-tda/`](../03-beyond-tda/), and [`04-research-frontier/`](../04-research-frontier/)

---

## 1. Purpose and Pedagogical Architecture

**Stage 01 (`01-core-tda/`)** forms the algorithmic backbone of the repository. It covers all **nine foundational families** of classical algorithm design and complexity theory taught in the flagship *Teoría de Algoritmos* course at the University of Buenos Aires (FIUBA, Buchwald–Genender curriculum), systematically elevated to international honors/graduate standards (*Kleinberg–Tardos*, *CLRS*, *Erickson*, *Vazirani*, *Sipser*, *Motwani–Raghavan*).

```mermaid
flowchart TD
    DC["01.01 Divide and Conquer\n(Master Theorem, Akra-Bazzi, Closest Pair, Karatsuba, Strassen, BFPRT, FFT)"]
    GR["01.02 Greedy Algorithms\n(Stays Ahead, Exchange Arguments, Scheduling, Huffman, MST, Counterexamples)"]
    BT["01.03 Backtracking & Branch and Bound\n(State-Space Trees, Feasibility/Optimality Pruning, SAT/DPLL, Exact Cover)"]
    DP["01.04 Dynamic Programming\n(Bellman Principle, Implicit DAGs, Pseudo-Polynomial Time, Stratified Pyramid Digraph)"]
    LP["01.05 Linear Programming\n(Polytopes, Simplex, Weak/Strong Duality, Farkas, Total Unimodularity, Integrality Gaps)"]
    NF["01.06 Network Flows\n(Ford-Fulkerson, Max-Flow Min-Cut, Edmonds-Karp, Dinic, Circulations, Min-Cost Flow)"]
    RC["01.07 Reductions & Complexity\n(P, NP, co-NP, Cook-Levin, 21 Karp Reductions, 2-SAT, PSPACE, Exponential Hierarchy)"]
    AP["01.08 Approximation Algorithms\n(Greedy/LP Rounding, Primal-Dual, Christofides, Knapsack FPTAS, PTAS/APX/PCP)"]
    RA["01.09 Randomized Algorithms\n(Las Vegas vs Monte Carlo, Karger-Stein, Chernoff Bounds, Schwartz-Zippel, LLL)"]

    DC --> DP
    GR --> DP
    BT --> DP
    DP --> LP
    GR --> NF
    LP --> NF
    BT --> RC
    DP --> RC
    NF --> RC
    GR --> AP
    DP --> AP
    LP --> AP
    RC --> AP
    DC --> RA
    RC --> RA
    AP --> RA
```

---

## 2. Directory Guide for Stage 01

| ID | Subject | Directory | Theory Chapters | Exercise Bank (Levels 0–5) | Pure-Python Reference Modules |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **01.01** | **Divide and Conquer** | [`divide-and-conquer/`](divide-and-conquer/README.md) | [`fundamentals.md`](divide-and-conquer/theory/fundamentals.md) | [`problems.md`](divide-and-conquer/exercises/problems.md) · [`solutions.md`](divide-and-conquer/exercises/solutions.md) | [`divide_and_conquer.py`](divide-and-conquer/python/divide_and_conquer.py) |
| **01.02** | **Greedy Algorithms** | [`greedy/`](greedy/README.md) | [`fundamentals.md`](greedy/theory/fundamentals.md) | [`problems.md`](greedy/exercises/problems.md) · [`solutions.md`](greedy/exercises/solutions.md) | [`greedy_algorithms.py`](greedy/python/greedy_algorithms.py) |
| **01.03** | **Backtracking & Branch and Bound** | [`backtracking/`](backtracking/README.md) | [`fundamentals.md`](backtracking/theory/fundamentals.md) | [`problems.md`](backtracking/exercises/problems.md) · [`solutions.md`](backtracking/exercises/solutions.md) | [`backtracking.py`](backtracking/python/backtracking.py) |
| **01.04** | **Dynamic Programming** | [`dynamic-programming/`](dynamic-programming/README.md) | [`fundamentals.md`](dynamic-programming/theory/fundamentals.md) · [`dag-and-stratified-dp.md`](dynamic-programming/theory/dag-and-stratified-dp.md) · [`dp-speedups-and-frontiers.md`](dynamic-programming/theory/dp-speedups-and-frontiers.md) | [`problems.md`](dynamic-programming/exercises/problems.md) · [`solutions.md`](dynamic-programming/exercises/solutions.md) | [`dynamic_programming.py`](dynamic-programming/python/dynamic_programming.py) · [`dp_speedup_algorithms.py`](dynamic-programming/python/dp_speedup_algorithms.py) · [`triangular_pyramid_dp.py`](../python/benchmarks/triangular_pyramid_dp.py) |
| **01.05** | **Linear Programming** | [`linear-programming/`](linear-programming/README.md) | [`fundamentals.md`](linear-programming/theory/fundamentals.md) | [`problems.md`](linear-programming/exercises/problems.md) · [`solutions.md`](linear-programming/exercises/solutions.md) | [`simplex_and_duality.py`](linear-programming/python/simplex_and_duality.py) |
| **01.06** | **Network Flows** | [`network-flows/`](network-flows/README.md) | [`fundamentals.md`](network-flows/theory/fundamentals.md) | [`problems.md`](network-flows/exercises/problems.md) · [`solutions.md`](network-flows/exercises/solutions.md) | [`network_flows.py`](network-flows/python/network_flows.py) |
| **01.07** | **Reductions & Complexity** | [`reductions-and-complexity/`](reductions-and-complexity/README.md) | [`fundamentals.md`](reductions-and-complexity/theory/fundamentals.md) | [`problems.md`](reductions-and-complexity/exercises/problems.md) · [`solutions.md`](reductions-and-complexity/exercises/solutions.md) | [`reductions_and_2sat.py`](reductions-and-complexity/python/reductions_and_2sat.py) |
| **01.08** | **Approximation Algorithms** | [`approximation-algorithms/`](approximation-algorithms/README.md) | [`fundamentals.md`](approximation-algorithms/theory/fundamentals.md) | [`problems.md`](approximation-algorithms/exercises/problems.md) · [`solutions.md`](approximation-algorithms/exercises/solutions.md) | [`approximation_algorithms.py`](approximation-algorithms/python/approximation_algorithms.py) |
| **01.09** | **Randomized Algorithms** | [`randomized-algorithms/`](randomized-algorithms/README.md) | [`fundamentals.md`](randomized-algorithms/theory/fundamentals.md) | [`problems.md`](randomized-algorithms/exercises/problems.md) · [`solutions.md`](randomized-algorithms/exercises/solutions.md) | [`randomized_algorithms.py`](randomized-algorithms/python/randomized_algorithms.py) |

---

## 3. Structural Guarantees Across All Nine Subjects

Every subject directory inside `01-core-tda/` enforces a strict, uniform scholarly contract:

1. **15-Part Theoretical Exposition (`theory/fundamentals.md`)**:
   - Progresses from concrete motivation, mathematical definitions, small worked examples, and the failure of naive approaches to formal problem specifications, algorithm construction, rigorous correctness proofs, tight time/space complexity analyses, counterexample galleries, cross-paradigm comparisons, and interactive `<details>` self-assessment checkpoints.
2. **15 to 20 Graded Exercises (`exercises/problems.md` and `exercises/solutions.md`)**:
   - Graded strictly on the internal 6-tier difficulty scale (**Levels 0 through 5**, with no `Level 6`), progressing from manual traces (`Level 0`) and mathematical modeling (`Level 1`) to paradigm adaptation (`Level 2`), non-trivial design (`Level 3`), cross-paradigm reductions (`Level 4`), and lower-bound or research-style proofs (`Level 5`).
   - All hints in `problems.md` are collapsible `<details>` blocks to support retrieval practice and productive struggle in a physical notebook before consulting `solutions.md`.
3. **Zero-Dependency, Self-Testing Python 3 Reference Modules (`python/*.py`)**:
   - Written exclusively using the Python 3 standard library (`fractions`, `heapq`, `collections`, `math`, `cmath`, `random`, `typing`), including exact rational Two-Phase Simplex in `01.05` instead of black-box external solvers.
4. **Curriculum Gap Analysis (`gaps.md`) & Verified Bibliography (`references.md`)**:
   - Explicitly documents what undergraduate courses omit in each paradigm and links directly to the corresponding advanced modules in [`02-advanced-tda/`](../02-advanced-tda/), [`03-beyond-tda/`](../03-beyond-tda/), and [`04-research-frontier/`](../04-research-frontier/).
