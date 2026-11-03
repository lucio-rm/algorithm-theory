# 01.05 — Linear Programming (`01-core-tda/linear-programming/`)

**Module ID**: `01.05`  
**Stage**: [`01-core-tda`](../README.md)  
**Prerequisites**: [`00.1 Mathematical Foundations`](../../00-prerequisites/mathematical-foundations/README.md), [`01.04 Dynamic Programming`](../dynamic-programming/README.md)  
**Unlocks**: [`01.06 Network Flows`](../network-flows/README.md), [`01.08 Approximation Algorithms`](../approximation-algorithms/README.md), [`02.01 Matroid & Submodular Optimization`](../../02-advanced-tda/matroid-and-submodular-optimization/README.md)

---

## 1. Module Overview

**Linear Programming (LP)** is the foundational continuous optimization framework of computer science and operations research. It models problems with linear objective functions and linear constraints over real-valued decision variables. Far from being merely a numerical tool, Linear Programming provides the **theoretical linchpin** for polynomial-time combinatorial algorithms, exact certificates of optimality, and approximation algorithms for NP-hard problems:

- **Polyhedral Geometry & Extreme Points**: Half-spaces, convex polyhedra, vertices, and the **Fundamental Theorem of Linear Programming** proving that optimal solutions exist at Basic Feasible Solutions (BFS).
- **The Simplex Algorithm & Tableau Geometry**: Basis exchanges, reduced costs, minimum ratio test, degeneracy, and **Bland's Smallest-Index Rule** to prevent cycling.
- **Two-Phase Simplex**: Automating Phase 1 auxiliary problem solving to discover initial BFS when $b \not\ge 0$ or detect infeasibility via Farkas certificates.
- **Duality Theory & Optimality Certificates**:
  1. *Weak Duality*: $c^T x \le b^T y$ providing universal upper/lower bounds.
  2. *Strong Duality*: $c^T x^* = b^T y^*$ guaranteeing zero duality gap at optimality.
  3. *Complementary Slackness*: Mathematical verification of optimality via zero slack products ($x_j (A^T y - c)_j = 0$ and $y_i (b - Ax)_i = 0$).
  4. *Farkas' Lemma*: Exact separating hyperplane certificates of infeasibility.
- **Combinatorial Modeling & Integrality**:
  Reductions from Maximum Flow (proving Max-Flow Min-Cut via Strong Duality), Minimum-Cost Flow, Shortest Paths (Bellman potentials), and **Total Unimodularity (TUM)** guaranteeing integer extreme points for bipartite matchings.

```mermaid
flowchart TD
    Primal["Primal LP\nmax cᵀ x  s.t.  Ax ≤ b, x ≥ 0"] <-->|Strong Duality\ncᵀ x* = bᵀ y*| Dual["Dual LP\nmin bᵀ y  s.t.  Aᵀ y ≥ c, y ≥ 0"]
    Primal --> Phase1["Phase 1: Auxiliary Feasibility\n(Find initial BFS or Farkas certificate)"]
    Phase1 --> Phase2["Phase 2: Primal Simplex with Bland's Rule\n(Edge-walking on Polyhedron)"]
    Phase2 --> Sol["Optimal BFS x* + Dual Shadow Prices y*"]
    Sol --> CS["Complementary Slackness Verification\nxⱼ (Aᵀ y - c)ⱼ = 0  &  yᵢ (b - Ax)ᵢ = 0"]
```

---

## 2. File Guide

| File | Description |
| :--- | :--- |
| [`theory/fundamentals.md`](theory/fundamentals.md) | Complete 15-part theoretical treatise covering Standard and Slack forms, Polyhedral geometry, Basic Feasible Solutions, Two-Phase Simplex, Bland's rule, Weak/Strong Duality proofs, Complementary Slackness, Farkas' Lemma, and Total Unimodularity (TUM). |
| [`exercises/problems.md`](exercises/problems.md) | 18 graded exercises spanning **Levels 0–5**, integrating FIUBA TDA guide/exam problems (diet problem, production planning, network flow duals) with advanced duality and polyhedral proofs, equipped with progressive `<details>` hints. |
| [`exercises/solutions.md`](exercises/solutions.md) | Complete mathematical proofs, tableau pivots, dual derivations, complementary slackness verifications, and runnable Python 3 implementations for all 18 exercises. |
| [`python/simplex_and_duality.py`](python/simplex_and_duality.py) | Pure-Python standard-library implementation of the exact rational Two-Phase Simplex algorithm using `fractions.Fraction`, Bland's anti-cycling rule, and dual shadow price extraction with built-in self-tests. |
| [`references.md`](references.md) | Annotated bibliography of primary research papers (Dantzig 1947, von Neumann 1947, Hoffman & Kruskal 1956, Bland 1977, Khachiyan 1979, Karmarkar 1984) and canonical textbooks. |
| [`gaps.md`](gaps.md) | Analysis of theoretical and practical gaps in the undergraduate FIUBA coverage of Linear Programming and how this module bridges them. |

---

## 3. Mastery Checklist

Before advancing to [`01.06 Network Flows`](../network-flows/README.md) or [`01.08 Approximation Algorithms`](../approximation-algorithms/README.md), verify that you can perform every item below from memory in your physical notebook:

- [ ] **Standard Inequality & Slack Forms**: Convert any general LP (with $\ge$, $=$, and unrestricted variables $x \in \mathbb{R}$) into standard form ($\max c^T x, Ax \le b, x \ge 0$) and slack equational form ($Ax + Is = b$).
- [ ] **Geometry of Extreme Points & BFS**: Define an extreme point of a polyhedron, express a Basic Feasible Solution algebraically ($x_B = B^{-1}b \ge 0, x_N = 0$), and state the Fundamental Theorem of Linear Programming.
- [ ] **Tableau Pivot & Bland's Rule**: Given a simplex tableau, calculate the reduced costs $\bar{c}_j$, apply the minimum ratio test $\theta^* = \min \{b_i / a_{ie} \mid a_{ie} > 0\}$, perform row elimination, and state Bland's rule for tie-breaking.
- [ ] **Weak & Strong Duality Theorems**: State the Primal-Dual pair, write the proof of Weak Duality ($c^T x \le b^T y$) using matrix transposition, and prove Strong Duality ($c^T x^* = b^T y^*$) directly from the final optimal tableau row.
- [ ] **Complementary Slackness**: State the conditions $x_j (A^T y - c)_j = 0$ and $y_i (b - Ax)_i = 0$, and use them to solve for the dual variables given a candidate primal optimal solution.
- [ ] **Infeasibility & Farkas' Lemma**: State Farkas' Lemma and explain how the Phase 1 auxiliary problem produces a separating hyperplane certificate when an LP is infeasible.
- [ ] **Total Unimodularity (TUM)**: State the Hoffman–Kruskal Theorem, explain why bipartite incidence matrices are totally unimodular, and conclude why continuous LP relaxations solve integer bipartite matchings.
- [ ] **Klee-Minty Cube Worst-Case**: Describe the geometric construction of the Klee-Minty deformed hypercube that forces Dantzig's Simplex rule to visit all $2^n$ vertices.
