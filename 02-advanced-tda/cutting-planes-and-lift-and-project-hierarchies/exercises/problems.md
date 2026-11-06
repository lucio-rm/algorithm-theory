# Cutting Planes & Lift-and-Project Hierarchies — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies`](../README.md)  
**Companion Implementation**: [`algorithm.py`](../algorithm.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Chvatal-Gomory Cut Manual Derivation
- **Difficulty**: `Level 0`
- **Problem Focus**: Derive a Gomory fractional cut from a 2-variable LP tableau row with non-integer basic variable.
- **Audit Criteria**: Verify fractional part floor subtraction and cut validity.
- **Statement**:
  Suppose an optimal simplex tableau contains the row:
$$x_1 + \frac{7}{4} x_3 - \frac{2}{3} x_4 = \frac{11}{3}$$
Derive the corresponding Gomory fractional cutting plane.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
Focus on the required invariant: Verify fractional part floor subtraction and cut validity.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Pure Gomory Cutting Plane Solver on Small IP
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement cutting plane loop: solve LP relaxation, find violating cut, re-optimize via Dual Simplex.
- **Audit Criteria**: Lexicographical dual simplex and finite termination verified.
- **Statement**:
  For the cycle $C_5$ with edges $(0,1), (1,2), (2,3), (3,4), (4,0)$ and vertex cover constraints $x_u + x_v \ge 1$, show that summing all 5 edge constraints with weight $u_e = 1/2$ yields the odd-cycle cut $\sum_{v=0}^4 x_v \ge 3$.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
Focus on the required invariant: Lexicographical dual simplex and finite termination verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Chvatal Rank & Chvatal Closure Polytope
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that the Chvatal closure P' of a rational polyhedron P is a rational polyhedron.
- **Audit Criteria**: Finite generation via Hilbert basis verified.
- **Statement**:
  Prove that on the complete graph $K_n$, the minimum vertex cover has size $n - 1$ for all $n \ge 2$, and disprove the legacy claim that it equals $\lceil n/2 \rceil$.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
Focus on the required invariant: Finite generation via Hilbert basis verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 4: Balas Disjunctive Programming & Lift-and-Project
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate the convex hull of the union of two polyhedra and project back to original space.
- **Audit Criteria**: Homogenized cone formulation and projection lemma verified.
- **Statement**:
  Prove that the Chvátal rank of the fractional vertex cover polytope of $K_n$ is $\lceil \log_2(n - 1) \rceil$.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
Focus on the required invariant: Homogenized cone formulation and projection lemma verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 5: Lovasz-Schrijver N and N_+ Operator Geometric Action
- **Difficulty**: `Level 2`
- **Problem Focus**: Trace the action of the N operator on the hypercube [0, 1]^n and show N(P) subseteq P'.
- **Audit Criteria**: Quadratic lifting variables y_{ij} = x_i x_j verified.
- **Statement**:
  Prove that the pure Lovász–Schrijver operator $N$ without PSD constraints requires $n - 2$ rounds to reach the integral vertex cover polytope on $K_n$.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
Focus on the required invariant: Quadratic lifting variables y_{ij} = x_i x_j verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 6: Sherali-Adams Reformulation-Linearization Technique (RLT)
- **Difficulty**: `Level 2`
- **Problem Focus**: Construct the level-r Sherali-Adams relaxation by multiplying constraints by prod x_i * prod (1 - x_j).
- **Audit Criteria**: Linearization substitution w_{I, J} verified.
- **Statement**:
  Prove that the semidefinite operator $N_+$ reaches the integral hull of $K_n$ in exactly 1 round.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
Focus on the required invariant: Linearization substitution w_{I, J} verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 7: Branch-and-Cut Integration & Separation Oracles
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate the separation problem for subtour elimination constraints in TSP and show it reduces to Min-Cut.
- **Audit Criteria**: Dijkstra / Stoer-Wagner min-cut separation polynomiality verified.
- **Statement**:
  Outline the Charikar–Makarychev–Makarychev (2009) / de la Vega–Kenyon-Mathieu (2007) construction showing that $n^\epsilon$ rounds of Sherali–Adams fail to close the integrality gap of Max-Cut on sparse random graphs.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
Focus on the required invariant: Dijkstra / Stoer-Wagner min-cut separation polynomiality verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Chvatal Rank Lower Bound for the Pigeonhole Principle
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that any Chvatal-Gomory cutting planes proof of the Pigeonhole Principle PHP_n^{n+1} requires Omega(n^2) rank.
- **Audit Criteria**: Differential game adversary or hypercube dilation analyzed.
- **Statement**:
  State Yannakakis' Theorem on the relation between extended formulations and non-negative rank, and explain how Fiorini et al. (2015) established that the Traveling Salesperson Polytope requires $2^{\Omega(n)}$ facets.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
Focus on the required invariant: Differential game adversary or hypercube dilation analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 9: Sherali-Adams Integrality Gap for Vertex Cover
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that Omega(n) rounds of Sherali-Adams fail to improve the 2 - epsilon approximation for Vertex Cover.
- **Audit Criteria**: Local distributions and consistent patch construction analyzed.
- **Statement**:
  Consider the formal framework of Cutting Planes & Lift-and-Project Hierarchies.
  1. Formulate the rigorous mathematical statement addressing: Prove that Omega(n) rounds of Sherali-Adams fail to improve the 2 - epsilon approximation for Vertex Cover.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Local distributions and consistent patch construction analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
Focus on the required invariant: Local distributions and consistent patch construction analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 10: Split Cuts, MIR Inequalities & Generalized Chvatal-Gomory
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that Mixed-Integer Rounding (MIR) inequalities are equivalent to split cuts.
- **Audit Criteria**: Geometry of split disjunctions pi^T x <= pi_0 vee pi^T x >= pi_0 + 1 verified.
- **Statement**:
  Consider the formal framework of Cutting Planes & Lift-and-Project Hierarchies.
  1. Formulate the rigorous mathematical statement addressing: Prove that Mixed-Integer Rounding (MIR) inequalities are equivalent to split cuts.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Geometry of split disjunctions pi^T x <= pi_0 vee pi^T x >= pi_0 + 1 verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
Focus on the required invariant: Geometry of split disjunctions pi^T x <= pi_0 vee pi^T x >= pi_0 + 1 verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 11: Total Dual Integrality (TDI) & Edmonds Polytopes
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that a linear system A x <= b is TDI if and only if the dual LP has an integral optimum whenever integral.
- **Audit Criteria**: Hilbert basis of active constraint cones analyzed.
- **Statement**:
  Consider the formal framework of Cutting Planes & Lift-and-Project Hierarchies.
  1. Formulate the rigorous mathematical statement addressing: Prove that a linear system A x <= b is TDI if and only if the dual LP has an integral optimum whenever integral.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Hilbert basis of active constraint cones analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
Focus on the required invariant: Hilbert basis of active constraint cones analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 12: Extended Formulations: Yannakakis Factorization Theorem
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that the extension complexity of a polytope P equals the non-negative rank of its slack matrix S(P).
- **Audit Criteria**: Bipartite communication complexity reduction verified.
- **Statement**:
  Consider the formal framework of Cutting Planes & Lift-and-Project Hierarchies.
  1. Formulate the rigorous mathematical statement addressing: Prove that the extension complexity of a polytope P equals the non-negative rank of its slack matrix S(P).
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Bipartite communication complexity reduction verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
Focus on the required invariant: Bipartite communication complexity reduction verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: Exponential Extension Complexity of the TSP Polytope
- **Difficulty**: `Level 5`
- **Problem Focus**: Audit Fiorini et al. (STOC 2012 / JACM 2015) proof that the TSP polytope requires 2^{Omega(n^c)} facets in ANY linear extension.
- **Audit Criteria**: Slack matrix factorization and Razborov rectangle bounds analyzed.
- **Statement**:
  Consider the formal framework of Cutting Planes & Lift-and-Project Hierarchies.
  1. Formulate the rigorous mathematical statement addressing: Audit Fiorini et al. (STOC 2012 / JACM 2015) proof that the TSP polytope requires 2^{Omega(n^c)} facets in ANY linear extension.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Slack matrix factorization and Razborov rectangle bounds analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
Focus on the required invariant: Slack matrix factorization and Razborov rectangle bounds analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 14: Rothvoss's Exponential Lower Bound for the Matching Polytope
- **Difficulty**: `Level 5`
- **Problem Focus**: Audit Rothvoss (STOC 2014) proof that Edmonds' perfect matching polytope has extension complexity 2^{Omega(n)}.
- **Audit Criteria**: Hyperplane arrangements and volume estimation bounds analyzed.
- **Statement**:
  Consider the formal framework of Cutting Planes & Lift-and-Project Hierarchies.
  1. Formulate the rigorous mathematical statement addressing: Audit Rothvoss (STOC 2014) proof that Edmonds' perfect matching polytope has extension complexity 2^{Omega(n)}.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Hyperplane arrangements and volume estimation bounds analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
Focus on the required invariant: Hyperplane arrangements and volume estimation bounds analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 15: Automated Cut Generation via Neural Divergence Oracles
- **Difficulty**: `Level 5`
- **Problem Focus**: Investigate machine-learning guided Gomory and MIR cut selection and proof of non-divergence.
- **Audit Criteria**: Reinforcement learning RL agent cut rank convergence analyzed.
- **Statement**:
  Consider the formal framework of Cutting Planes & Lift-and-Project Hierarchies.
  1. Formulate the rigorous mathematical statement addressing: Investigate machine-learning guided Gomory and MIR cut selection and proof of non-divergence.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Reinforcement learning RL agent cut rank convergence analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
Focus on the required invariant: Reinforcement learning RL agent cut rank convergence analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---
