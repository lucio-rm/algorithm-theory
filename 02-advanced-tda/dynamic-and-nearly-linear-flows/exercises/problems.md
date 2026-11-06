# Dynamic & Nearly-Linear Flows — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/dynamic-and-nearly-linear-flows`](../README.md)  
**Companion Implementation**: [`algorithm.py`](../algorithm.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Time-Expanded Network Formulation for Quickest Flow
- **Difficulty**: `Level 0`
- **Problem Focus**: Construct a T-step time-expanded network for a 4-node directed graph and identify flow over time paths.
- **Audit Criteria**: Time-horizon expansion and vertex capacity constraints verified.
- **Statement**:
  Consider a single path $P = (s, v_1, v_2, t)$ with capacities $u = (5, 4, 6)$ and transit delays $\tau = (1, 2, 1)$. Compute the maximum dynamic flow volume that can reach $t$ within time horizon $T = 10$.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
Focus on the required invariant: Time-horizon expansion and vertex capacity constraints verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Push-Relabel Algorithm with FIFO Queue
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement Push-Relabel with height function h(u) and excess e(u), verifying O(n^3) bound.
- **Audit Criteria**: Steepest descent pushes and height upper bound h(u) <= 2n - 1 verified.
- **Statement**:
  In a graph with two disjoint paths $P_1$ (capacity 3, transit time 2) and $P_2$ (capacity 5, transit time 6) from $s$ to $t$, compute the total dynamic flow volume delivered in horizon $T = 12$.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
Focus on the required invariant: Steepest descent pushes and height upper bound h(u) <= 2n - 1 verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Electrical Flows & Laplacian Linear Systems
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that electrical flow minimizes total energy sum r_e f_e^2 subject to flow conservation.
- **Audit Criteria**: Dirichlet principle, Thomson principle, and Ohm's law duality verified.
- **Statement**:
  Two resistors $r_1$ and $r_2$ are connected in parallel between nodes $s$ and $t$. A total current $I$ is sent from $s$ to $t$. Using Thomson's Principle, find the currents $f_1, f_2$ that minimize Dirichlet energy $\mathcal{E} = r_1 f_1^2 + r_2 f_2^2$ subject to $f_1 + f_2 = I$.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
Focus on the required invariant: Dirichlet principle, Thomson principle, and Ohm's law duality verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 4: Spielman-Teng SDD Solvers & Spectral Sparsification
- **Difficulty**: `Level 2`
- **Problem Focus**: Trace the O(m log^c n) symmetric diagonally dominant (SDD) solver via low-stretch spanning trees.
- **Audit Criteria**: Effective resistance sampling and Chebyshev acceleration verified.
- **Statement**:
  Prove that for any connected graph $G$, the null space of the Graph Laplacian $L = \sum_{e=(u,v)} c_e (e_u - e_v)(e_u - e_v)^T$ is exactly $\text{span}(\mathbf{1})$, so $\text{rank}(L) = n - 1$.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
Focus on the required invariant: Effective resistance sampling and Chebyshev acceleration verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 5: Multiplicative Weights Update (MWU) for (1+epsilon)-Min-Cost Flow
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate Christiano et al. (2011) m^{4/3} flow algorithm using electrical flow routing and MWU weight updates.
- **Audit Criteria**: Resistance update r_e <- r_e (1 + epsilon |f_e| / c_e) analyzed.
- **Statement**:
  Prove that the electrical effective resistance $R_{\text{eff}}(u, v) = (e_u - e_v)^T L^\dagger (e_u - e_v)$ satisfies the triangle inequality and defines a valid metric on $V$.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
Focus on the required invariant: Resistance update r_e <- r_e (1 + epsilon |f_e| / c_e) analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 6: Dynamic Trees (Link-Cut Trees) for Sleator-Tarjan O(m log n) Flow
- **Difficulty**: `Level 2`
- **Problem Focus**: Trace link, cut, path-min, and add-path operations on splay trees representing heavy paths.
- **Audit Criteria**: Amortized O(log n) cost per flow operation verified.
- **Statement**:
  In legacy Unit 01 (Ex. 13), it was claimed that maximum dynamic flow is $\text{P}$-complete via a reduction from Monotone Circuit Value using a "pressure gate" where flow crosses an edge only if total incoming flow equals 2. Prove mathematically that linear capacity constraints cannot implement an exact Boolean AND gate.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
Focus on the required invariant: Amortized O(log n) cost per flow operation verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 7: Gale-Shapley Stable Flow & Flow with Demands
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove the circulation theorem of Hoffman: a circulation exists iff d_{in}(S) - c(delta^-(S)) <= c(delta^+(S)).
- **Audit Criteria**: Max-Flow Min-Cut reduction for lower and upper capacities verified.
- **Statement**:
  State the Online Matrix-Vector Multiplication ($\text{OMv}$) conjecture and describe the reduction of Henzinger et al. (STOC 2015) showing that maintaining $s$-$t$ reachability in a dynamic directed graph requires $\Omega(n^{1 - o(1)})$ amortized time per update.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
Focus on the required invariant: Max-Flow Min-Cut reduction for lower and upper capacities verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Chen et al. (FOCS 2022) m^{1+o(1)} Min-Cost Flow Architecture
- **Difficulty**: `Level 4`
- **Problem Focus**: Dissect the dynamic l_1-IPM interior point method using dynamic low-diameter graph decompositions.
- **Audit Criteria**: Recursive expander decomposition and maintenance under edge deletions analyzed.
- **Statement**:
  In the almost-linear time min-cost flow solver of Chen et al. (FOCS 2022), explain how the Minimum Ratio Cycle problem is formulated and how low-stretch trees allow finding an augmenting cycle in amortized $m^{o(1)}$ time.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
Focus on the required invariant: Recursive expander decomposition and maintenance under edge deletions analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 9: Dynamic Decremental Shortest Paths & Flow via ES-Trees
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze Even-Shiloach trees maintaining single-source shortest paths under edge deletions in O(m n) total time.
- **Audit Criteria**: Level decrease invariants and amortized O(n) per edge deletion verified.
- **Statement**:
  Consider the formal framework of Dynamic & Nearly-Linear Flows.
  1. Formulate the rigorous mathematical statement addressing: Analyze Even-Shiloach trees maintaining single-source shortest paths under edge deletions in O(m n) total time.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Level decrease invariants and amortized O(n) per edge deletion verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
Focus on the required invariant: Level decrease invariants and amortized O(n) per edge deletion verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 10: Directed Expander Decompositions & High-Congestion Routings
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that any directed graph can be partitioned into expanders with few crossing edges.
- **Audit Criteria**: Cheeger inequality on directed Eulerian graphs analyzed.
- **Statement**:
  Consider the formal framework of Dynamic & Nearly-Linear Flows.
  1. Formulate the rigorous mathematical statement addressing: Prove that any directed graph can be partitioned into expanders with few crossing edges.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Cheeger inequality on directed Eulerian graphs analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
Focus on the required invariant: Cheeger inequality on directed Eulerian graphs analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 11: Unit-Capacity Maximum Flow in m^{4/3+o(1)} via Madry's IPM
- **Difficulty**: `Level 4`
- **Problem Focus**: Trace Madry's (FOCS 2013 / STOC 2016) non-Euclidean interior point method using l_p-norm barriers.
- **Audit Criteria**: Dual Dikin ellipsoid containment and Hessian geometry analyzed.
- **Statement**:
  Consider the formal framework of Dynamic & Nearly-Linear Flows.
  1. Formulate the rigorous mathematical statement addressing: Trace Madry's (FOCS 2013 / STOC 2016) non-Euclidean interior point method using l_p-norm barriers.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Dual Dikin ellipsoid containment and Hessian geometry analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
Focus on the required invariant: Dual Dikin ellipsoid containment and Hessian geometry analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 12: Conjugate Gradient & Preconditioned Lanczos for Flow Systems
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that preconditioning with a (1+epsilon)-spectral sparsifier reduces CG iterations to O(log(1/epsilon)).
- **Audit Criteria**: Condition number kappa(B^{-1} A) <= 1 + 2 epsilon bound verified.
- **Statement**:
  Consider the formal framework of Dynamic & Nearly-Linear Flows.
  1. Formulate the rigorous mathematical statement addressing: Prove that preconditioning with a (1+epsilon)-spectral sparsifier reduces CG iterations to O(log(1/epsilon)).
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Condition number kappa(B^{-1} A) <= 1 + 2 epsilon bound verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
Focus on the required invariant: Condition number kappa(B^{-1} A) <= 1 + 2 epsilon bound verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: Deterministic Almost-Linear Time Maximum Flow
- **Difficulty**: `Level 5`
- **Problem Focus**: Evaluate the open problem: does there exist a DETERMINISTIC m^{1+o(1)} max-flow algorithm?
- **Audit Criteria**: Randomized expander maintenance vs. deterministic derandomization analyzed.
- **Statement**:
  Consider the formal framework of Dynamic & Nearly-Linear Flows.
  1. Formulate the rigorous mathematical statement addressing: Evaluate the open problem: does there exist a DETERMINISTIC m^{1+o(1)} max-flow algorithm?
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Randomized expander maintenance vs. deterministic derandomization analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
Focus on the required invariant: Randomized expander maintenance vs. deterministic derandomization analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 14: Dynamic All-Pairs Shortest Paths in Subquadratic Time
- **Difficulty**: `Level 5`
- **Problem Focus**: Analyze the fine-grained hardness barrier: can decremental APSP achieve O(n^{2 - epsilon}) total update time?
- **Audit Criteria**: SETH and Boolean Matrix Multiplication hardness connections verified.
- **Statement**:
  Consider the formal framework of Dynamic & Nearly-Linear Flows.
  1. Formulate the rigorous mathematical statement addressing: Analyze the fine-grained hardness barrier: can decremental APSP achieve O(n^{2 - epsilon}) total update time?
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: SETH and Boolean Matrix Multiplication hardness connections verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
Focus on the required invariant: SETH and Boolean Matrix Multiplication hardness connections verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 15: Quantum Speedups for Maximum Flow & Interior Point Methods
- **Difficulty**: `Level 5`
- **Problem Focus**: Examine quantum algorithms for LP solving (Brandao et al.) and their limits on sparse graph flows.
- **Audit Criteria**: Grover search lower bounds for st-connectivity analyzed.
- **Statement**:
  Consider the formal framework of Dynamic & Nearly-Linear Flows.
  1. Formulate the rigorous mathematical statement addressing: Examine quantum algorithms for LP solving (Brandao et al.) and their limits on sparse graph flows.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Grover search lower bounds for st-connectivity analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
Focus on the required invariant: Grover search lower bounds for st-connectivity analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---
