# Matroid & Submodular Optimization — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/matroid-and-submodular-optimization`](../README.md)  
**Companion Implementation**: [`submodular_and_matroids.py`](../submodular_and_matroids.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Matroid Axioms & Rank Function Verification
- **Difficulty**: `Level 0`
- **Problem Focus**: Verify the submodular rank function r(X) and augmentation axiom on a 4-element graphic matroid.
- **Audit Criteria**: Base cases verified and rank inequalities r(A cup B) + r(A cap B) <= r(A) + r(B) checked.
- **Statement**:
  Consider the formal framework of Matroid & Submodular Optimization.
  1. Formulate the rigorous mathematical statement addressing: Verify the submodular rank function r(X) and augmentation axiom on a 4-element graphic matroid.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Base cases verified and rank inequalities r(A cup B) + r(A cap B) <= r(A) + r(B) checked.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
Focus on the required invariant: Base cases verified and rank inequalities r(A cup B) + r(A cap B) <= r(A) + r(B) checked.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Baseline Greedy Base Selection on Graphic Matroids
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement greedy maximum-weight independent set using cycle detection or disjoint-set union.
- **Audit Criteria**: O(m log m) sort + O(m alpha(n)) union-find operations verified.
- **Statement**:
  Consider the formal framework of Matroid & Submodular Optimization.
  1. Formulate the rigorous mathematical statement addressing: Implement greedy maximum-weight independent set using cycle detection or disjoint-set union.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: O(m log m) sort + O(m alpha(n)) union-find operations verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
Focus on the required invariant: O(m log m) sort + O(m alpha(n)) union-find operations verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Matroid Intersection: Exchange Graph & Augmenting Path
- **Difficulty**: `Level 2`
- **Problem Focus**: Construct the bipartite exchange graph D_M(I) and trace an augmenting path for graphic cap transversal matroids.
- **Audit Criteria**: Strong exchange property and path alternating cycle cancellations verified.
- **Statement**:
  Consider the formal framework of Matroid & Submodular Optimization.
  1. Formulate the rigorous mathematical statement addressing: Construct the bipartite exchange graph D_M(I) and trace an augmenting path for graphic cap transversal matroids.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Strong exchange property and path alternating cycle cancellations verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
Focus on the required invariant: Strong exchange property and path alternating cycle cancellations verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 4: Lovasz Extension Convexity & Submodular Minimization
- **Difficulty**: `Level 2`
- **Problem Focus**: Formally prove that a set function f is submodular if and only if its Lovasz extension f^hat is convex.
- **Audit Criteria**: Convexity proof via subgradient inequality or Jensen's inequality verified.
- **Statement**:
  Consider the formal framework of Matroid & Submodular Optimization.
  1. Formulate the rigorous mathematical statement addressing: Formally prove that a set function f is submodular if and only if its Lovasz extension f^hat is convex.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Convexity proof via subgradient inequality or Jensen's inequality verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
Focus on the required invariant: Convexity proof via subgradient inequality or Jensen's inequality verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 5: Continuous Greedy Algorithm on the Multilinear Relaxation
- **Difficulty**: `Level 2`
- **Problem Focus**: Integrate dx_e/dt = E[f(R(x) cup {e}) - f(R(x))] along the matroid base polytope and prove (1 - 1/e) approximation.
- **Audit Criteria**: Derivation of dF/dt >= f(OPT) - F(x) and Euler discretization error bounded.
- **Statement**:
  Consider the formal framework of Matroid & Submodular Optimization.
  1. Formulate the rigorous mathematical statement addressing: Integrate dx_e/dt = E[f(R(x) cup {e}) - f(R(x))] along the matroid base polytope and prove (1 - 1/e) approximation.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Derivation of dF/dt >= f(OPT) - F(x) and Euler discretization error bounded.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
Focus on the required invariant: Derivation of dF/dt >= f(OPT) - F(x) and Euler discretization error bounded.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 6: Matroid Union & Edmonds Packing Theorem
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate the rank function of the union of k graphic matroids and derive the Nash-Williams arboricity condition.
- **Audit Criteria**: Graph decomposed into k forests iff |E(U)| <= k(|U| - 1) for all subgraphs U.
- **Statement**:
  Consider the formal framework of Matroid & Submodular Optimization.
  1. Formulate the rigorous mathematical statement addressing: Formulate the rank function of the union of k graphic matroids and derive the Nash-Williams arboricity condition.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Graph decomposed into k forests iff |E(U)| <= k(|U| - 1) for all subgraphs U.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
Focus on the required invariant: Graph decomposed into k forests iff |E(U)| <= k(|U| - 1) for all subgraphs U.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 7: Dual Matroid Rank Function & Cycle-Cocycle Duality
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that r*(X) = |X| - r(E) + r(E \ X) satisfies the matroid rank axioms.
- **Audit Criteria**: Verify non-negativity, monotonicity, and submodularity of r*.
- **Statement**:
  Consider the formal framework of Matroid & Submodular Optimization.
  1. Formulate the rigorous mathematical statement addressing: Prove that r*(X) = |X| - r(E) + r(E \ X) satisfies the matroid rank axioms.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Verify non-negativity, monotonicity, and submodularity of r*.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
Focus on the required invariant: Verify non-negativity, monotonicity, and submodularity of r*.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Feige Inapproximability of Max k-Coverage
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that approximating Max k-Coverage within (1 - 1/e + epsilon) is NP-hard under P != NP via gap-preserving reduction.
- **Audit Criteria**: Reduction from 3-SAT to Label Cover to Max k-Coverage verified.
- **Statement**:
  Consider the formal framework of Matroid & Submodular Optimization.
  1. Formulate the rigorous mathematical statement addressing: Prove that approximating Max k-Coverage within (1 - 1/e + epsilon) is NP-hard under P != NP via gap-preserving reduction.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Reduction from 3-SAT to Label Cover to Max k-Coverage verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
Focus on the required invariant: Reduction from 3-SAT to Label Cover to Max k-Coverage verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 9: Non-Monotone Submodular Maximization: Double Greedy
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze the deterministic 1/3 and randomized 1/2 approximation double greedy algorithm (Buchbinder et al. 2012).
- **Audit Criteria**: Potential change Delta_i bounded against OPT additions and deletions.
- **Statement**:
  Consider the formal framework of Matroid & Submodular Optimization.
  1. Formulate the rigorous mathematical statement addressing: Analyze the deterministic 1/3 and randomized 1/2 approximation double greedy algorithm (Buchbinder et al. 2012).
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Potential change Delta_i bounded against OPT additions and deletions.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
Focus on the required invariant: Potential change Delta_i bounded against OPT additions and deletions.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 10: Linear Matroid Parity via Lovasz Algebraic Pfaffians
- **Difficulty**: `Level 4`
- **Problem Focus**: Formulate the linear matroid parity problem as rank determination of a skew-symmetric matrix symbolic determinant.
- **Audit Criteria**: Schwartz-Zippel lemma probability of false singularity analyzed.
- **Statement**:
  Consider the formal framework of Matroid & Submodular Optimization.
  1. Formulate the rigorous mathematical statement addressing: Formulate the linear matroid parity problem as rank determination of a skew-symmetric matrix symbolic determinant.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Schwartz-Zippel lemma probability of false singularity analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
Focus on the required invariant: Schwartz-Zippel lemma probability of false singularity analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 11: Schrijver's Strongly Polynomial SFM Convergence
- **Difficulty**: `Level 4`
- **Problem Focus**: Trace Schrijver's algorithm using shortest augmenting paths in the exchange graph and establish O(n^8) bound.
- **Audit Criteria**: Strict distance progress in the exchange graph proved.
- **Statement**:
  Consider the formal framework of Matroid & Submodular Optimization.
  1. Formulate the rigorous mathematical statement addressing: Trace Schrijver's algorithm using shortest augmenting paths in the exchange graph and establish O(n^8) bound.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Strict distance progress in the exchange graph proved.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
Focus on the required invariant: Strict distance progress in the exchange graph proved.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 12: Submodular Secretary Problem with Matroid Constraints
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze the 1/e or constant-factor competitive ratio for online matroid secretary with random order arrivals.
- **Audit Criteria**: Dynkin's threshold stopping rule and matroid contraction analyzed.
- **Statement**:
  Consider the formal framework of Matroid & Submodular Optimization.
  1. Formulate the rigorous mathematical statement addressing: Analyze the 1/e or constant-factor competitive ratio for online matroid secretary with random order arrivals.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Dynkin's threshold stopping rule and matroid contraction analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
Focus on the required invariant: Dynkin's threshold stopping rule and matroid contraction analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: Rado's Selection Principle & Compactness in Infinite Matroids
- **Difficulty**: `Level 5`
- **Problem Focus**: Investigate the formal axiomatic extension of matroids to infinite ground sets (Bruhn et al. 2013).
- **Audit Criteria**: Topological closure of cycle matroids and thin sums verified.
- **Statement**:
  Consider the formal framework of Matroid & Submodular Optimization.
  1. Formulate the rigorous mathematical statement addressing: Investigate the formal axiomatic extension of matroids to infinite ground sets (Bruhn et al. 2013).
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Topological closure of cycle matroids and thin sums verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
Focus on the required invariant: Topological closure of cycle matroids and thin sums verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 14: Heron-Rota-Welsh Log-Concavity via Hodge Theory
- **Difficulty**: `Level 5`
- **Problem Focus**: Analyze the Adiprasito-Huh-Katz (2018) proof of log-concavity for matroid characteristic polynomials.
- **Audit Criteria**: Hard Lefschetz and Hodge-Riemann bilinear relations on the Chow ring of matroids audited.
- **Statement**:
  Consider the formal framework of Matroid & Submodular Optimization.
  1. Formulate the rigorous mathematical statement addressing: Analyze the Adiprasito-Huh-Katz (2018) proof of log-concavity for matroid characteristic polynomials.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Hard Lefschetz and Hodge-Riemann bilinear relations on the Chow ring of matroids audited.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
Focus on the required invariant: Hard Lefschetz and Hodge-Riemann bilinear relations on the Chow ring of matroids audited.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 15: Submodular Curvature & Distribution-Free Learning Limits
- **Difficulty**: `Level 5`
- **Problem Focus**: Derive tight approximation and learning barriers as a function of total curvature c = 1 - min_e (f_S(e)/f_empty(e)).
- **Audit Criteria**: Information-theoretic lower bound under value query oracle verified.
- **Statement**:
  Consider the formal framework of Matroid & Submodular Optimization.
  1. Formulate the rigorous mathematical statement addressing: Derive tight approximation and learning barriers as a function of total curvature c = 1 - min_e (f_S(e)/f_empty(e)).
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Information-theoretic lower bound under value query oracle verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
Focus on the required invariant: Information-theoretic lower bound under value query oracle verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---
