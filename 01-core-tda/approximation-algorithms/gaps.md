# Approximation Algorithms — Curriculum Gap Analysis (`gaps.md`)

**Module**: `01.08` — Approximation Algorithms

---

## 1. What the Standard FIUBA TDA Course Covers vs. Omissions

In the undergraduate *Teoría de Algoritmos* curriculum at FIUBA (`tda/clases/postPRIMERparcial/5_Aproximacion.pptx`), Approximation Algorithms are typically taught in a single lecture covering:
- The definition of the approximation ratio $\alpha$.
- The 2-approximation for Vertex Cover via maximal matching.
- The $H_n$-approximation for Set Cover via greedy selection.
- Sometimes the 2-approximation for Metric TSP via MST tree-doubling.

While pedagogically helpful as an introduction, the standard undergraduate syllabus **omits six core pillars** of modern approximation theory:

| Omitted Topic in FIUBA TDA | Why the Omission Matters | How `01.08` and Stage 04 Bridge the Gap |
| :--- | :--- | :--- |
| **1. Christofides' 3/2-Approximation for Metric TSP** | Students are taught the 2-approx tree-doubling heuristic, missing the landmark 1976 algorithm that couples MST with minimum-weight perfect matching on odd-degree vertices. | Covered in [`theory/fundamentals.md` §8.6 & §10.2](theory/fundamentals.md), implemented in [`python/approximation_algorithms.py`](python/approximation_algorithms.py), and solved in Exercise 1. |
| **2. The Primal-Dual Schema & Dual Fitting** | Primal-dual is the single most powerful unifying framework for approximation, connecting LP duality to combinatorial algorithms for weighted problems. | Derived in [`theory/fundamentals.md` §8.2 & §10.1](theory/fundamentals.md), implemented in Python, and practiced in Exercises 5–7. |
| **3. Approximation Schemes: PTAS & FPTAS** | Undergraduate courses treat approximation as finding a single fixed factor $\alpha$, omitting the systematic trade-off between error $\epsilon$ and polynomial runtime $O(n^3/\epsilon)$. | Formalized in [`theory/fundamentals.md` §2.2 & §8.7](theory/fundamentals.md) with Knapsack FPTAS implementation and Exercises 8–9. |
| **4. Inapproximability, PCP Theorem & Håstad's Bounds** | Students often assume any problem can be approximated within $1 + \epsilon$ if one is clever enough, completely unaware of mathematical inapproximability barriers. | Detailed in [`theory/fundamentals.md` §11](theory/fundamentals.md) with Håstad's 7/8 MAX-3SAT theorem and Exercises 14–15. |
| **5. The Unique Games Conjecture (UGC)** | The central guiding conjecture of modern approximation theory that dictates why 2 is optimal for Vertex Cover and 0.878 for Max-Cut is absent. | Explored in [`theory/fundamentals.md` §13](theory/fundamentals.md) and Exercise 16. |
| **6. Semidefinite Programming (SDP) & Goemans–Williamson** | Linear programming relaxations have integrality gaps that SDP overcomes via random hyperplane rounding. | Outlined in [`theory/fundamentals.md` §13](theory/fundamentals.md) and connected to [`04-research-frontier/`](../../04-research-frontier/). |
