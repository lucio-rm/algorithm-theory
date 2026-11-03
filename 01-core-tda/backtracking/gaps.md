# Backtracking & State-Space Search — Curriculum Gap Analysis (`gaps.md`)

**Module**: `01.03` — Backtracking

---

## 1. What the Standard FIUBA TDA Course Covers vs. Omissions

In the undergraduate *Teoría de Algoritmos* curriculum at FIUBA (`tda/clases/prePRIMERparcial/10_Backtracking.pptx`), Backtracking is typically presented as an intuitive "trial and error with recursive unchoose" mechanism. The lecture examples focus almost exclusively on:
- 4-Queens and 8-Queens (using boolean 2D matrices or 1D arrays with $O(n)$ check functions),
- Knight's Tour,
- Simple Subset Sum, and
- Hamiltonian Path / Cycle.

While useful for building basic recursive intuition, **the standard undergraduate treatment omits several fundamental algorithmic principles**:

| Omitted Topic in FIUBA TDA | Why the Omission Matters | How `01.03` and `02-advanced-tda/` Bridge the Gap |
| :--- | :--- | :--- |
| **1. Branch-and-Bound & Continuous Relaxation Bounds** | The undergraduate course treats Backtracking almost solely as feasibility search, largely ignoring optimization. When optimization is mentioned, students prune only with trivial bounds (e.g., prefix sum), never using continuous relaxations (Fractional Knapsack, LP bounds, 1-Tree bounds for TSP). | [`theory/fundamentals.md` §2.2 & §8.3](theory/fundamentals.md) and [`python/backtracking.py`](python/backtracking.py) demonstrate how LP/fractional relaxations provide sharp, admissible upper bounds that cut search trees by multiple orders of magnitude. |
| **2. Variable & Value Ordering Heuristics (MRV, Degree, LCV)** | Standard code iterates variables in arbitrary static order ($1 \dots n$), which causes worst-case exponential explosions on real CSPs like Sudoku or Graph Coloring. The fail-first principle is left unformalized. | Formulated in [`theory/fundamentals.md` §7.2](theory/fundamentals.md), applied in the Sudoku solver in [`python/backtracking.py`](python/backtracking.py), and proved in [`exercises/solutions.md` Ex. 6 & 9](exercises/solutions.md). |
| **3. Bitmask State Representation ($O(1)$ Operations)** | Checking queen attacks via $O(n)$ diagonal scans adds significant overhead. Bitmask tracking reduces constraint checks to single CPU bitwise operations (`&`, `|`, `<<`, `>>`). | Completely derived in [`theory/fundamentals.md` §8.1](theory/fundamentals.md) and implemented in [`python/backtracking.py`](python/backtracking.py), achieving sub-second 14-Queens counts. |
| **4. Exact Cover & Knuth's Algorithm X (Dancing Links)** | Complex tiling, exact cover, and generalized constraint problems are rarely connected to Backtracking. Students are left without general matrix reduction algorithms. | Covered in [`theory/fundamentals.md` §8.5](theory/fundamentals.md), with a full step-by-step trace in [`exercises/solutions.md` Ex. 14](exercises/solutions.md) and Sudoku matrix mapping in Ex. 15. |
| **5. Symmetry Breaking Constraints** | Solving $N$-Queens, Graph Coloring, or Partitioning without breaking symmetries forces the search to explore up to 8 isomorphic branches for every unique solution. | Detailed in [`theory/fundamentals.md` §12.3](theory/fundamentals.md) and analyzed in [`exercises/problems.md` Ex. 13 & 16](exercises/problems.md). |
| **6. Parameterized Complexity (Bounded Search Trees)** | Students leave with the false impression that NP-hard problems always take $2^n$ steps. Bounded search trees prove that problems like Vertex Cover run in $O(2^k \cdot n)$, which is polynomial when $k = O(\log n)$. | Formalized and proved in [`exercises/solutions.md` Ex. 17](exercises/solutions.md), unlocking [`02.04 Parameterized Complexity`](../../02-advanced-tda/parameterized-algorithms-and-treewidth/README.md). |
