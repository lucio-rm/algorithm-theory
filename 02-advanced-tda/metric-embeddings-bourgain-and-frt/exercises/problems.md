# Metric Embeddings, Bourgain & FRT Tree Metrics — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/metric-embeddings-bourgain-and-frt`](../README.md)  
**Companion Implementation**: [`algorithm.py`](../algorithm.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Metric Space Verification & Bi-Lipschitz Distortion Trace
- **Difficulty**: `Level 0`
- **Problem Focus**: Verify metric axioms (non-negativity, identity, symmetry, triangle inequality) and compute expansion/contraction.
- **Audit Criteria**: Distortion D = alpha / beta evaluated on a 4-point cycle graph metric.
- **Statement**:
  Consider the cycle $C_4 = (v_1, v_2, v_3, v_4)$ with unit edge weights. Compute the distortion of embedding $C_4$ into its spanning tree $T = C_4 \setminus \{(v_1, v_4)\}$.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
Focus on the required invariant: Distortion D = alpha / beta evaluated on a 4-point cycle graph metric.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Gaussian Random Projection Engine (Johnson-Lindenstrauss)
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement random projection matrix G / sqrt{k} in pure Python and verify distance preservation within 1 +/- epsilon.
- **Audit Criteria**: Empirical scaling epsilon * sqrt{k} constant verified across dimensions.
- **Statement**:
  Prove that for any subset $S \subseteq X$, the function $f_S(x) = d(x, S)$ is 1-Lipschitz on $(X, d)$.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
Focus on the required invariant: Empirical scaling epsilon * sqrt{k} constant verified across dimensions.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Bourgain's Embedding: Multiscale Dyadic Subsets
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that Fréchet distance coordinate mapping d(x, S) is unconditionally 1-Lipschitz non-expanding.
- **Audit Criteria**: Triangle inequality |d(x, S) - d(y, S)| <= d(x, y) proved.
- **Statement**:
  In legacy Unit 01 (Ex. 17), it was claimed that the hypercube $Q_d$ ($n = 2^d$) has single-tree distortion $\Omega(n / \log n)$. Prove that any BFS spanning tree of $Q_d$ achieves distortion at most $2 \log_2 n - 1 = O(\log n)$, refuting the legacy claim.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
Focus on the required invariant: Triangle inequality |d(x, S) - d(y, S)| <= d(x, y) proved.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 4: Linial-London-Rabinovich (LLR) Tightness on Expanders
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that constant-degree expanders require Omega(log n) distortion to embed into l_2 or l_1.
- **Audit Criteria**: Poincaré inequality and spectral gap lambda_2 bound on edge stretch verified.
- **Statement**:
  For $n = 10^6$ points and distortion parameter $\epsilon = 0.1$, compute the target dimension $k$ guaranteed by the Johnson–Lindenstrauss lemma using constant $C = 8$.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
Focus on the required invariant: Poincaré inequality and spectral gap lambda_2 bound on edge stretch verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 5: Deterministic Cycle Obstruction for Tree Embeddings
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that an unweighted n-cycle C_n requires Omega(n) distortion to embed into ANY single tree metric.
- **Audit Criteria**: Rabinovich-Raz (1998) topological edge-cut obstruction analyzed.
- **Statement**:
  Let $A$ be a random subset formed by picking each $v \in V$ independently with probability $p = 2^{-j}$. Prove that for disjoint sets $B_1, B_2$ with $|B_1| \le 2^j$ and $|B_2| \ge 2^j$:
$$\Pr[A \cap B_1 = \emptyset \text{ and } A \cap B_2 \ne \emptyset] \ge \frac{1 - e^{-1}}{4}$$

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
Focus on the required invariant: Rabinovich-Raz (1998) topological edge-cut obstruction analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 6: Fakcharoenphol-Rao-Talwar (FRT 2004) Probabilistic Tree Embedding
- **Difficulty**: `Level 2`
- **Problem Focus**: Trace the FRT algorithm: random permutation pi + uniformly shifted ball radius beta in [1, 2].
- **Audit Criteria**: Expected stretch E[d_T(u, v)] <= O(log n) d(u, v) proved via harmonic series.
- **Statement**:
  Prove that embedding the unweighted cycle $C_n$ into any single spanning tree incurs distortion at least $\frac{n - 1}{2} = \Omega(n)$.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
Focus on the required invariant: Expected stretch E[d_T(u, v)] <= O(log n) d(u, v) proved via harmonic series.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 7: Ailon-Chazelle Fast JL Transform (FJLT): A = P * H * D
- **Difficulty**: `Level 2`
- **Problem Focus**: Trace the 3-matrix decomposition: sign flip D, normalized Hadamard H, and sparse projection P.
- **Audit Criteria**: Discrete uncertainty principle and coordinate flattening analyzed.
- **Statement**:
  Provide the complete proof of the Linial–London–Rabinovich (1995) $\Omega(\log n)$ lower bound for embedding a 3-regular Ramanujan graph into $\ell_2$.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
Focus on the required invariant: Discrete uncertainty principle and coordinate flattening analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Larsen-Nelson Optimality Breakthrough (FOCS 2017)
- **Difficulty**: `Level 4`
- **Problem Focus**: Dissect the proof that ANY embedding preserving distances within 1 +/- epsilon requires k = Omega(epsilon^{-2} log n).
- **Audit Criteria**: Equilateral simplex codewords and spherical cap packing bounds audited.
- **Statement**:
  State Matoušek's (1997) generalization of Bourgain's theorem for $\ell_p$ spaces ($p \ge 1$) and explain why the distortion scales as $O(\frac{\log n}{p})$.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
Focus on the required invariant: Equilateral simplex codewords and spherical cap packing bounds audited.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 9: Metrical Lifting: Buy-at-Bulk Network Design via FRT Trees
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that embedding G into a distribution over 2-HSTs yields an O(log n) approximation for Buy-at-Bulk.
- **Audit Criteria**: Unique tree paths, exact tree DP, and linearity of expectation analyzed.
- **Statement**:
  Consider the formal framework of Metric Embeddings, Bourgain & FRT Tree Metrics.
  1. Formulate the rigorous mathematical statement addressing: Prove that embedding G into a distribution over 2-HSTs yields an O(log n) approximation for Buy-at-Bulk.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Unique tree paths, exact tree DP, and linearity of expectation analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
Focus on the required invariant: Unique tree paths, exact tree DP, and linearity of expectation analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 10: Leighton-Rao Sparsest Cut Dual via Bourgain's l_1 Embedding
- **Difficulty**: `Level 4`
- **Problem Focus**: Formulate Sparsest Cut as metric labeling LP relaxation and prove the O(log n) integrality gap.
- **Audit Criteria**: C-metric decomposition into l_1 cuts and Linial-London-Rabinovich duality verified.
- **Statement**:
  Consider the formal framework of Metric Embeddings, Bourgain & FRT Tree Metrics.
  1. Formulate the rigorous mathematical statement addressing: Formulate Sparsest Cut as metric labeling LP relaxation and prove the O(log n) integrality gap.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: C-metric decomposition into l_1 cuts and Linial-London-Rabinovich duality verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
Focus on the required invariant: C-metric decomposition into l_1 cuts and Linial-London-Rabinovich duality verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 11: Terminal Dimension Reduction (Mahabadi et al. STOC 2018)
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze preserving distances from ANY point in R^d to a designated set of n terminals in dimension O(epsilon^{-2} log n).
- **Audit Criteria**: Outer net construction and chaining argument analyzed.
- **Statement**:
  Consider the formal framework of Metric Embeddings, Bourgain & FRT Tree Metrics.
  1. Formulate the rigorous mathematical statement addressing: Analyze preserving distances from ANY point in R^d to a designated set of n terminals in dimension O(epsilon^{-2} log n).
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Outer net construction and chaining argument analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
Focus on the required invariant: Outer net construction and chaining argument analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 12: Brinkman-Charikar l_1 Dimension Reduction Impossibility
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that l_1 does not admit dimension reduction: embedding n points from l_1 into l_1^k with O(1) distortion requires k = n^{Omega(1)}.
- **Audit Criteria**: Hypercube edge-disjoint path cuts analyzed.
- **Statement**:
  Consider the formal framework of Metric Embeddings, Bourgain & FRT Tree Metrics.
  1. Formulate the rigorous mathematical statement addressing: Prove that l_1 does not admit dimension reduction: embedding n points from l_1 into l_1^k with O(1) distortion requires k = n^{Omega(1)}.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Hypercube edge-disjoint path cuts analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
Focus on the required invariant: Hypercube edge-disjoint path cuts analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: The GNRS Conjecture (Gupta-Newman-Rabinovich-Sinclair 2004)
- **Difficulty**: `Level 5`
- **Problem Focus**: Examine the conjecture: do planar graphs (and minor-free families) embed into l_1 with O(1) distortion?
- **Audit Criteria**: Progress via 0-extensions and l_2-spectral embeddings evaluated.
- **Statement**:
  Consider the formal framework of Metric Embeddings, Bourgain & FRT Tree Metrics.
  1. Formulate the rigorous mathematical statement addressing: Examine the conjecture: do planar graphs (and minor-free families) embed into l_1 with O(1) distortion?
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Progress via 0-extensions and l_2-spectral embeddings evaluated.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
Focus on the required invariant: Progress via 0-extensions and l_2-spectral embeddings evaluated.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 14: Deterministic Johnson-Lindenstrauss in Polynomial Time
- **Difficulty**: `Level 5`
- **Problem Focus**: Evaluate the open problem: can one deterministically construct a JL mapping in time poly(n, d)?
- **Audit Criteria**: Derandomization with small-bias spaces and algebraic geometry codes analyzed.
- **Statement**:
  Consider the formal framework of Metric Embeddings, Bourgain & FRT Tree Metrics.
  1. Formulate the rigorous mathematical statement addressing: Evaluate the open problem: can one deterministically construct a JL mapping in time poly(n, d)?
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Derandomization with small-bias spaces and algebraic geometry codes analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
Focus on the required invariant: Derandomization with small-bias spaces and algebraic geometry codes analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 15: Metric Dimension Reduction on Riemannian Manifolds
- **Difficulty**: `Level 5`
- **Problem Focus**: Investigate bi-Lipschitz embeddings of Riemannian manifolds with bounded Ricci curvature into low-dimensional Euclidean space.
- **Audit Criteria**: Nash embedding theorem vs. bi-Lipschitz finite-dimensional bounds analyzed.
- **Statement**:
  Consider the formal framework of Metric Embeddings, Bourgain & FRT Tree Metrics.
  1. Formulate the rigorous mathematical statement addressing: Investigate bi-Lipschitz embeddings of Riemannian manifolds with bounded Ricci curvature into low-dimensional Euclidean space.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Nash embedding theorem vs. bi-Lipschitz finite-dimensional bounds analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
Focus on the required invariant: Nash embedding theorem vs. bi-Lipschitz finite-dimensional bounds analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---
