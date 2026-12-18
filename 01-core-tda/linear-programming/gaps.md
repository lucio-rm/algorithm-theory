# Linear Programming — Curriculum Gap Analysis (`gaps.md`)

**Module**: `01.05` — Linear Programming

---

## 1. What the Standard FIUBA TDA Course Covers vs. Omissions

In the undergraduate *Teoría de Algoritmos* curriculum at FIUBA (`tda/clases/postPRIMERparcial/14_PL.pptx` and `15_PL_ejercicios.pptx`), Linear Programming is taught primarily as a modeling tool for algebraic formulation exercises:
- Setting up decision variables for production and transport problems,
- Writing linear inequality constraints, and
- Feeding models into commercial solvers (such as GLPK, PuLP, or Gurobi) via black-box APIs.

While essential for industrial problem formulation, **the standard undergraduate syllabus omits almost all of the underlying mathematical, geometric, and computational theory**:

| Omitted Topic in FIUBA TDA | Why the Omission Matters | How `01.05` and `02-advanced-tda/` Bridge the Gap |
| :--- | :--- | :--- |
| **1. Polyhedral Geometry & Basic Feasible Solutions (BFS)** | Students treat LPs as algebraic text without understanding why optimal solutions occur at extreme points (vertices), the role of basis inversion ($B^{-1}$), or why enumerating all $\binom{n}{m}$ bases fails exponentially. | Derived and proven in [`theory/fundamentals.md` §2](theory/fundamentals.md), establishing the geometric foundation of extreme points. |
| **2. Simplex Tableau Mechanics & Bland's Anti-Cycling Rule** | The internal workings of Simplex (reduced costs, minimum ratio test, basis updates) are treated as an opaque black box. Degenerate cycling (e.g., Beale's example) is completely unaddressed. | Fully formalized in [`theory/fundamentals.md` §7](theory/fundamentals.md), implemented in pure Python with exact rationals in [`python/simplex_and_duality.py`](python/simplex_and_duality.py), and proved in [`exercises/solutions.md` Ex. 3 & 11](exercises/solutions.md). |
| **3. Duality Theory & Optimality Certificates** | Duality is introduced superficially without proving Weak Duality, Strong Duality, or Complementary Slackness. Students are unaware that the dual problem provides a mathematically certified bound. | Completely derived with formal proofs in [`theory/fundamentals.md` §8](theory/fundamentals.md) and applied in [`exercises/problems.md` Ex. 4, 5, 6](exercises/problems.md). |
| **4. Total Unimodularity (TUM) & Integrality** | When solving bipartite matching or flow problems, students do not know why an LP solver produces integer solutions without integer constraints. | Hoffman–Kruskal Theorem proved in [`theory/fundamentals.md` §10.3](theory/fundamentals.md) and applied to bipartite matching in [`exercises/solutions.md` Ex. 9 & 15](exercises/solutions.md). |
| **5. Two-Phase Simplex & Farkas Infeasibility Certificates** | Students often do not understand how a solver starts when $b \not\ge 0$ (Phase 1) or how an LP can certify that no solution exists. | Fully implemented in [`python/simplex_and_duality.py`](python/simplex_and_duality.py) and proved in [`exercises/solutions.md` Ex. 10 & 16](exercises/solutions.md). |
| **6. Worst-Case Exponential Simplex (Klee-Minty Cube)** | Students often conflate Simplex with polynomial-time algorithms, unaware of the Klee-Minty cube or the historical breakthrough of Khachiyan (1979) and Karmarkar (1984). | Detailed in [`theory/fundamentals.md` §11 & §12.1](theory/fundamentals.md) and proved in [`exercises/solutions.md` Ex. 17](exercises/solutions.md). |
