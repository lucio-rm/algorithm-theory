# Convex Hierarchies: SDP & Sum-of-Squares (SoS) — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/convex-hierarchies-sdp-and-sos`](../README.md)  
**Companion Implementation**: [`algorithm.py`](../algorithm.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Positive Semidefinite Matrix Verification & Gram Factorization
- **Difficulty**: `Level 0`
- **Problem Focus**: Verify PSD property for a 3x3 matrix via eigenvalues, Cholesky factorization, and principal minors.
- **Audit Criteria**: Trace, determinant, and Cholesky matrix L verified.
- **Statement**:
  Consider the triangle $C_3$ with unit edge weights. Formulate the Goemans–Williamson vector program and compute the optimal vector configuration and SDP objective value.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
Focus on the required invariant: Trace, determinant, and Cholesky matrix L verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Goemans-Williamson 0.87856 Hyperplane Rounding
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement the randomized hyperplane rounding algorithm for Max-Cut on small graphs.
- **Audit Criteria**: Sign vector extraction and expected edge cut probability (arccos(u.v)/pi) verified.
- **Statement**:
  Show that the function $g(\theta) = \frac{2\theta}{\pi(1 - \cos \theta)}$ achieves its minimum on $(0, \pi)$ at the root of $1 - \cos \theta = \theta \sin \theta$.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
Focus on the required invariant: Sign vector extraction and expected edge cut probability (arccos(u.v)/pi) verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Max-Cut SDP Relaxation & Dual Formulation
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate the Max-Cut primal SDP and derive its dual SDP via Lagrangian multipliers.
- **Audit Criteria**: Slater's condition and strong duality gap zero verified.
- **Statement**:
  Prove analytically that $\vartheta(C_5) = \sqrt{5}$.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
Focus on the required invariant: Slater's condition and strong duality gap zero verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 4: Grothendieck's Inequality & Matrix Bipartitioning
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove Grothendieck's constant K_G bound connecting bilinear forms over {-1, 1} and unit sphere vectors.
- **Audit Criteria**: Krivine's rounding function and K_G <= pi/(2 ln(1 + sqrt(2))) analyzed.
- **Statement**:
  State Slater's condition for the Max-Cut SDP relaxation and prove that strong duality holds with zero duality gap.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
Focus on the required invariant: Krivine's rounding function and K_G <= pi/(2 ln(1 + sqrt(2))) analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 5: Lovasz Theta Function on Pentagram C_5
- **Difficulty**: `Level 2`
- **Problem Focus**: Compute vartheta(C_5) analytically using the orthonormal representation and show vartheta(C_5) = sqrt(5).
- **Audit Criteria**: Sandwich theorem alpha(G) <= vartheta(G) <= chi(G_bar) verified.
- **Statement**:
  Show that the degree-2 Sum-of-Squares relaxation of Max-Cut over variables $x_i \in \{-1, +1\}$ is exactly equivalent to the Goemans–Williamson SDP relaxation.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
Focus on the required invariant: Sandwich theorem alpha(G) <= vartheta(G) <= chi(G_bar) verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 6: Level-2 Lasserre / SoS Moment Matrix Construction
- **Difficulty**: `Level 2`
- **Problem Focus**: Construct the pseudodistribution moment matrix M_d(y) for d=2 on 3 boolean variables.
- **Audit Criteria**: Moment matrix positive semidefiniteness M_d >= 0 verified.
- **Statement**:
  Compute the exact SDP objective value of Goemans–Williamson on the cycle $C_5$ and determine the exact integrality gap.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
Focus on the required invariant: Moment matrix positive semidefiniteness M_d >= 0 verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 7: Karger-Motwani-Sudan Coloring via SDP Rounding
- **Difficulty**: `Level 2`
- **Problem Focus**: Analyze the KMS vector coloring algorithm achieving O(n^{1 - 3/(k+1)}) colors for 3-colorable graphs.
- **Audit Criteria**: Random vector slicing and spherical distance bounds verified.
- **Statement**:
  In pseudo-calibration for Planted Clique, why does the raw Fourier expansion produce a random variable for $\tilde{\mathbb{E}}[1]$ instead of the constant 1, and how does the normalization repair step restore exact feasibility?

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
Focus on the required invariant: Random vector slicing and spherical distance bounds verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Unique Games Conjecture & Khot's SDP Integrality Gap
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that Khot-Vishnoi (2005) construction produces an integrality gap of 0.87856 for Max-Cut.
- **Audit Criteria**: Gaussian noise operator and hypercontractivity verified.
- **Statement**:
  Describe the construction of the Khot–Kindler–Mossel–O'Donnell (2007) integrality gap instance for Goemans–Williamson Max-Cut and explain how the Majority is Stablest Theorem establishes the optimality of $\alpha_{\text{GW}}$.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
Focus on the required invariant: Gaussian noise operator and hypercontractivity verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 9: Sum-of-Squares Degree Lower Bound for 3-XOR
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that degree-Omega(n) SoS cannot distinguish satisfiable 3-XOR from random instances (Schoenebeck 2008).
- **Audit Criteria**: Pseudocalibration framework and Kikuchi matrices analyzed.
- **Statement**:
  Consider the formal framework of Convex Hierarchies: SDP & Sum-of-Squares (SoS).
  1. Formulate the rigorous mathematical statement addressing: Prove that degree-Omega(n) SoS cannot distinguish satisfiable 3-XOR from random instances (Schoenebeck 2008).
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Pseudocalibration framework and Kikuchi matrices analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
Focus on the required invariant: Pseudocalibration framework and Kikuchi matrices analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 10: Sherali-Adams vs. Lasserre Hierarchy Separation
- **Difficulty**: `Level 4`
- **Problem Focus**: Construct a problem where Sherali-Adams requires n rounds but Lasserre level 2 solves exactly.
- **Audit Criteria**: Max-Cut on odd cycles or Knapsack relaxations analyzed.
- **Statement**:
  Consider the formal framework of Convex Hierarchies: SDP & Sum-of-Squares (SoS).
  1. Formulate the rigorous mathematical statement addressing: Construct a problem where Sherali-Adams requires n rounds but Lasserre level 2 solves exactly.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Max-Cut on odd cycles or Knapsack relaxations analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
Focus on the required invariant: Max-Cut on odd cycles or Knapsack relaxations analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 11: SoS Proofs for Tensor PCA & High-Dimensional Robust Statistics
- **Difficulty**: `Level 4`
- **Problem Focus**: Design an SoS algorithm for certified robust mean estimation under epsilon adversarial corruptions.
- **Audit Criteria**: Fourth-moment tensor certifiability and spectral norm bounds verified.
- **Statement**:
  Consider the formal framework of Convex Hierarchies: SDP & Sum-of-Squares (SoS).
  1. Formulate the rigorous mathematical statement addressing: Design an SoS algorithm for certified robust mean estimation under epsilon adversarial corruptions.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Fourth-moment tensor certifiability and spectral norm bounds verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
Focus on the required invariant: Fourth-moment tensor certifiability and spectral norm bounds verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 12: Positivstellensatz & Putinar's Strict Positivity Nullstellensatz
- **Difficulty**: `Level 4`
- **Problem Focus**: Formally state Putinar's Positivstellensatz and explain why compactness implies exact SoS representations.
- **Audit Criteria**: Archimedean quadratic module condition verified.
- **Statement**:
  Consider the formal framework of Convex Hierarchies: SDP & Sum-of-Squares (SoS).
  1. Formulate the rigorous mathematical statement addressing: Formally state Putinar's Positivstellensatz and explain why compactness implies exact SoS representations.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Archimedean quadratic module condition verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
Focus on the required invariant: Archimedean quadratic module condition verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: Khot's Unique Games Conjecture: Status & Modern Progress
- **Difficulty**: `Level 5`
- **Problem Focus**: Audit the 2-to-2 Games Theorem (Khot, Minzer, Safra 2018) and its implications for UGC.
- **Audit Criteria**: Grassmann graph testing and invariance principles analyzed.
- **Statement**:
  Consider the formal framework of Convex Hierarchies: SDP & Sum-of-Squares (SoS).
  1. Formulate the rigorous mathematical statement addressing: Audit the 2-to-2 Games Theorem (Khot, Minzer, Safra 2018) and its implications for UGC.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Grassmann graph testing and invariance principles analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
Focus on the required invariant: Grassmann graph testing and invariance principles analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 14: Pseudocalibration Barrier for Average-Case Complexity
- **Difficulty**: `Level 5`
- **Problem Focus**: Analyze Barak et al. (2016) pseudocalibration recipe for establishing unconditional SoS lower bounds.
- **Audit Criteria**: Truncated Gram-Schmidt and low-degree Fourier expansion evaluated.
- **Statement**:
  Consider the formal framework of Convex Hierarchies: SDP & Sum-of-Squares (SoS).
  1. Formulate the rigorous mathematical statement addressing: Analyze Barak et al. (2016) pseudocalibration recipe for establishing unconditional SoS lower bounds.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Truncated Gram-Schmidt and low-degree Fourier expansion evaluated.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
Focus on the required invariant: Truncated Gram-Schmidt and low-degree Fourier expansion evaluated.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 15: Constant-Degree SoS for Planted Clique & Statistical Physics
- **Difficulty**: `Level 5`
- **Problem Focus**: Investigate whether degree-4 SoS beats the O(sqrt{n}) clique barrier or if statistical-query hardness holds.
- **Audit Criteria**: Low-Degree Polynomial Conjecture connections established.
- **Statement**:
  Consider the formal framework of Convex Hierarchies: SDP & Sum-of-Squares (SoS).
  1. Formulate the rigorous mathematical statement addressing: Investigate whether degree-4 SoS beats the O(sqrt{n}) clique barrier or if statistical-query hardness holds.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Low-Degree Polynomial Conjecture connections established.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
Focus on the required invariant: Low-Degree Polynomial Conjecture connections established.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---
