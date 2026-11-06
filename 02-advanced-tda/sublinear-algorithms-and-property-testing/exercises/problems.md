# Sublinear Algorithms & Property Testing — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/sublinear-algorithms-and-property-testing`](../README.md)  
**Companion Implementation**: [`algorithm.py`](../algorithm.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Property Testing Definition & Epsilon-Far Distance
- **Difficulty**: `Level 0`
- **Problem Focus**: Verify Hamming distance d_H(f, g) and epsilon-distance to monotonicity on a boolean sequence of length 8.
- **Audit Criteria**: Identify violation pairs and compute minimum flips to satisfy property.
- **Statement**:
  Let $G$ consist of 3 isolated vertices and 1 triangle $C_3$. Verify by direct calculation that $c(G) = \sum_{u \in V} \frac{1}{|C_u|}$.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
Focus on the required invariant: Identify violation pairs and compute minimum flips to satisfy property.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Sublinear Monotonicity Tester on Arrays
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement the randomized O(epsilon^{-1} log n) query monotonicity tester for sorted arrays.
- **Audit Criteria**: Binary search consistency checks and error probability <= 1/3 verified.
- **Statement**:
  Let $X_1, \dots, X_m$ be drawn independently and uniformly from $[n]$. Compute $\mathbb{E}[C]$ where $C = \sum_{1 \le i < j \le m} \mathbf{1}[X_i = X_j]$.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
Focus on the required invariant: Binary search consistency checks and error probability <= 1/3 verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Testing Bipartiteness in Dense Graphs (Goldreich-Goldwasser-Ron)
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that sampling O(epsilon^{-2} log(1/delta)) vertices tests bipartiteness in dense adjacency matrix model.
- **Audit Criteria**: Witness odd cycle detection in sample induced subgraph analyzed.
- **Statement**:
  In the CRT connected components algorithm, prove that $s = \frac{4}{\epsilon^2}$ samples suffice for the empirical mean $\frac{n}{s} \sum_{i=1}^s X_i$ to estimate $\sum \beta(u)$ within $\pm \frac{\epsilon n}{2}$ with failure probability at most $1/4$.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
Focus on the required invariant: Witness odd cycle detection in sample induced subgraph analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 4: Testing Connectedness in Bounded-Degree Graphs
- **Difficulty**: `Level 2`
- **Problem Focus**: Design an O(epsilon^{-1} d) query algorithm testing whether a graph with maximum degree d is connected.
- **Audit Criteria**: BFS exploration up to radius 2/(epsilon d) detecting small components verified.
- **Statement**:
  Prove that if an array $A[0..n-1]$ has a pair of indices $(i, j)$ with $i < j$ and $A[i] > A[j]$ such that binary searching for $A[i]$ inspects index $j$, the tester detects a violation.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
Focus on the required invariant: BFS exploration up to radius 2/(epsilon d) detecting small components verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 5: Sublinear Time Approximation for Minimum Spanning Tree Weight
- **Difficulty**: `Level 2`
- **Problem Focus**: Trace the Chazelle-Rubinfeld-Trevisan (2005) O(d epsilon^{-2} log(W/epsilon)) MST weight estimator.
- **Audit Criteria**: Decomposition into connected components of threshold subgraphs G_w verified.
- **Statement**:
  Use the Triangle Removal Lemma to prove that testing Triangle-Freeness in the dense graph model requires only $O(1)$ queries for any fixed $\epsilon > 0$.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
Focus on the required invariant: Decomposition into connected components of threshold subgraphs G_w verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 6: Testing Uniformity of Discrete Distributions (Paninski 2008)
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that testing whether distribution P on [n] is uniform requires Theta(sqrt{n} / epsilon^2) samples.
- **Audit Criteria**: Collision counting statistic and Poissonization trick verified.
- **Statement**:
  Rebut the legacy claim that NP-complete properties cannot be tested in $O(1)$ queries in dense graphs, using 3-Colorability as a concrete counterexample.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
Focus on the required invariant: Collision counting statistic and Poissonization trick verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 7: Testing Identity Between Two Unknown Distributions (Valiant 2011)
- **Difficulty**: `Level 2`
- **Problem Focus**: Analyze the two-sample tester testing P = Q vs ||P - Q||_1 >= epsilon using Theta(n^{2/3} / epsilon^{4/3}) samples.
- **Audit Criteria**: Heavy-light element separation and sublinear sample complexity analyzed.
- **Statement**:
  Explain why testing bipartiteness in the bounded-degree model requires $\Omega(\sqrt{n})$ queries, contrasting with the $O(1/\epsilon^4)$ bound in the dense model.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
Focus on the required invariant: Heavy-light element separation and sublinear sample complexity analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Szemeredi Regularity Lemma & Graph Property Testing
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that every first-order hereditary graph property is testable with query complexity depending only on epsilon.
- **Audit Criteria**: Regularity partitions, triangle removal lemma, and tower-type bounds analyzed.
- **Statement**:
  Outline Paninski's (2008) Le Cam two-point lower bound proof showing that testing uniformity requires $\Omega(\sqrt{n}/\epsilon^2)$ samples.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
Focus on the required invariant: Regularity partitions, triangle removal lemma, and tower-type bounds analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 9: Tolerant Property Testing & Distance Approximation
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that distinguishing d(G, P) <= epsilon_1 from d(G, P) >= epsilon_2 requires more queries than standard testing.
- **Audit Criteria**: Parnas-Ron-Rubinfeld lower bounds via communication complexity analyzed.
- **Statement**:
  Consider the formal framework of Sublinear Algorithms & Property Testing.
  1. Formulate the rigorous mathematical statement addressing: Prove that distinguishing d(G, P) <= epsilon_1 from d(G, P) >= epsilon_2 requires more queries than standard testing.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Parnas-Ron-Rubinfeld lower bounds via communication complexity analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
Focus on the required invariant: Parnas-Ron-Rubinfeld lower bounds via communication complexity analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 10: Batu et al. Monotonicity Lower Bound via Communication
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove the Omega(log n) query lower bound for array monotonicity testing using Yao's minimax principle.
- **Audit Criteria**: Distribution on alternating sequences and adversary query strategy analyzed.
- **Statement**:
  Consider the formal framework of Sublinear Algorithms & Property Testing.
  1. Formulate the rigorous mathematical statement addressing: Prove the Omega(log n) query lower bound for array monotonicity testing using Yao's minimax principle.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Distribution on alternating sequences and adversary query strategy analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
Focus on the required invariant: Distribution on alternating sequences and adversary query strategy analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 11: Local Computation Algorithms (LCA) for Maximal Independent Set
- **Difficulty**: `Level 4`
- **Problem Focus**: Trace the Rubinfeld et al. (2011) LCA computing whether v in MIS using local queries of depth O(log n).
- **Audit Criteria**: Parallel PRAM simulation and local query tree bounds verified.
- **Statement**:
  Consider the formal framework of Sublinear Algorithms & Property Testing.
  1. Formulate the rigorous mathematical statement addressing: Trace the Rubinfeld et al. (2011) LCA computing whether v in MIS using local queries of depth O(log n).
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Parallel PRAM simulation and local query tree bounds verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
Focus on the required invariant: Parallel PRAM simulation and local query tree bounds verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 12: Linearity Testing: The Blum-Luby-Rubinfeld (BLR) Theorem
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that BLR test accepts f: {0, 1}^n -> {0, 1} with probability 1 - delta implies f is (1 - delta)-close to a character.
- **Audit Criteria**: Fourier analysis on the boolean hypercube hat{f}(S) and Parseval's identity analyzed.
- **Statement**:
  Consider the formal framework of Sublinear Algorithms & Property Testing.
  1. Formulate the rigorous mathematical statement addressing: Prove that BLR test accepts f: {0, 1}^n -> {0, 1} with probability 1 - delta implies f is (1 - delta)-close to a character.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Fourier analysis on the boolean hypercube hat{f}(S) and Parseval's identity analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
Focus on the required invariant: Fourier analysis on the boolean hypercube hat{f}(S) and Parseval's identity analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: The Testability Hierarchy & Characterization of Graph Properties
- **Difficulty**: `Level 5`
- **Problem Focus**: Audit Alon et al. (FOCS 2006) full characterization: which graph properties are testable in constant time?
- **Audit Criteria**: Semi-regularity lemmas and model-theoretic limits analyzed.
- **Statement**:
  Consider the formal framework of Sublinear Algorithms & Property Testing.
  1. Formulate the rigorous mathematical statement addressing: Audit Alon et al. (FOCS 2006) full characterization: which graph properties are testable in constant time?
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Semi-regularity lemmas and model-theoretic limits analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
Focus on the required invariant: Semi-regularity lemmas and model-theoretic limits analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 14: Sublinear-Time Graph Algorithms in Sparse High-Diameter Regimes
- **Difficulty**: `Level 5`
- **Problem Focus**: Examine sublinear MST and matching estimation when maximum degree is unbounded.
- **Audit Criteria**: Random walk and pagerank query models evaluated.
- **Statement**:
  Consider the formal framework of Sublinear Algorithms & Property Testing.
  1. Formulate the rigorous mathematical statement addressing: Examine sublinear MST and matching estimation when maximum degree is unbounded.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Random walk and pagerank query models evaluated.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
Focus on the required invariant: Random walk and pagerank query models evaluated.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 15: Quantum Property Testing Speedups (Buhrman et al.)
- **Difficulty**: `Level 5`
- **Problem Focus**: Investigate quantum property testing: can quantum queries test bipartiteness or cycle-freeness faster?
- **Audit Criteria**: Quantum walk search on Johnson graphs and collision bounds analyzed.
- **Statement**:
  Consider the formal framework of Sublinear Algorithms & Property Testing.
  1. Formulate the rigorous mathematical statement addressing: Investigate quantum property testing: can quantum queries test bipartiteness or cycle-freeness faster?
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Quantum walk search on Johnson graphs and collision bounds analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
Focus on the required invariant: Quantum walk search on Johnson graphs and collision bounds analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---
