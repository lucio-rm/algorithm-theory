# Streaming Algorithms & Linear Sketches — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/streaming-algorithms-and-linear-sketches`](../README.md)  
**Companion Implementation**: [`streaming_sketches.py`](../streaming_sketches.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Morris Counter & Flajolet-Martin Distinct Elements Trace
- **Difficulty**: `Level 0`
- **Problem Focus**: Trace Morris's probabilistic counter (increment with probability 2^{-X}) on stream of 16 events.
- **Audit Criteria**: Unbiased expectation E[2^X - 1] = n and variance bound verified.
- **Statement**:
  Consider the formal framework of Streaming Algorithms & Linear Sketches.
  1. Formulate the rigorous mathematical statement addressing: Trace Morris's probabilistic counter (increment with probability 2^{-X}) on stream of 16 events.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Unbiased expectation E[2^X - 1] = n and variance bound verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
Focus on the required invariant: Unbiased expectation E[2^X - 1] = n and variance bound verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Alon-Matias-Szegedy (AMS) F_2 Sketch Implementation
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement AMS sketch with 4-wise independent Rademacher variables and median-of-means array.
- **Audit Criteria**: Expectation E[Z] = F_2 and variance Var(Z) <= 2 F_2^2 verified.
- **Statement**:
  Consider the formal framework of Streaming Algorithms & Linear Sketches.
  1. Formulate the rigorous mathematical statement addressing: Implement AMS sketch with 4-wise independent Rademacher variables and median-of-means array.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Expectation E[Z] = F_2 and variance Var(Z) <= 2 F_2^2 verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
Focus on the required invariant: Expectation E[Z] = F_2 and variance Var(Z) <= 2 F_2^2 verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Cormode-Muthukrishnan Count-Min Sketch Analysis
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove the point query bound: hat{x}_i <= x_i + epsilon ||x||_1 with probability 1 - delta.
- **Audit Criteria**: Markov inequality application on collision indicator variables verified.
- **Statement**:
  Consider the formal framework of Streaming Algorithms & Linear Sketches.
  1. Formulate the rigorous mathematical statement addressing: Prove the point query bound: hat{x}_i <= x_i + epsilon ||x||_1 with probability 1 - delta.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Markov inequality application on collision indicator variables verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
Focus on the required invariant: Markov inequality application on collision indicator variables verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 4: Misra-Gries Heavy Hitters Deterministic Bound
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that Misra-Gries with k counters returns all elements with frequency > m/(k+1).
- **Audit Criteria**: Invariant: sum of all counters <= m - (k+1) * total_decrements verified.
- **Statement**:
  Consider the formal framework of Streaming Algorithms & Linear Sketches.
  1. Formulate the rigorous mathematical statement addressing: Prove that Misra-Gries with k counters returns all elements with frequency > m/(k+1).
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Invariant: sum of all counters <= m - (k+1) * total_decrements verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
Focus on the required invariant: Invariant: sum of all counters <= m - (k+1) * total_decrements verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 5: HyperLogLog Cardinality Estimation via Harmonic Mean
- **Difficulty**: `Level 2`
- **Problem Focus**: Analyze Flajolet et al. (2007) HyperLogLog estimator and bias correction factor alpha_m.
- **Audit Criteria**: Leading zeros distribution P(R(x) = k) = 2^{-k} and variance 1.04/sqrt{m} verified.
- **Statement**:
  Consider the formal framework of Streaming Algorithms & Linear Sketches.
  1. Formulate the rigorous mathematical statement addressing: Analyze Flajolet et al. (2007) HyperLogLog estimator and bias correction factor alpha_m.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Leading zeros distribution P(R(x) = k) = 2^{-k} and variance 1.04/sqrt{m} verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
Focus on the required invariant: Leading zeros distribution P(R(x) = k) = 2^{-k} and variance 1.04/sqrt{m} verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 6: Linear Sketching Equivalence in the Turnstile Model
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove the Li-Nguyen-Woodruff (STOC 2014) theorem: any turnstile streaming algorithm is equivalent to a linear sketch y = Ax.
- **Audit Criteria**: Homomorphic merge A(x1 + x2) = Ax1 + Ax2 analyzed.
- **Statement**:
  Consider the formal framework of Streaming Algorithms & Linear Sketches.
  1. Formulate the rigorous mathematical statement addressing: Prove the Li-Nguyen-Woodruff (STOC 2014) theorem: any turnstile streaming algorithm is equivalent to a linear sketch y = Ax.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Homomorphic merge A(x1 + x2) = Ax1 + Ax2 analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
Focus on the required invariant: Homomorphic merge A(x1 + x2) = Ax1 + Ax2 analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 7: Count-Sketch: F_2-Error Point Queries (Charikar et al.)
- **Difficulty**: `Level 2`
- **Problem Focus**: Analyze the Count-Sketch algorithm and prove the tighter error bound hat{x}_i = x_i +/- epsilon ||x||_2.
- **Audit Criteria**: 2-wise independent hash h(x) and Rademacher s(x) variance cancellation verified.
- **Statement**:
  Consider the formal framework of Streaming Algorithms & Linear Sketches.
  1. Formulate the rigorous mathematical statement addressing: Analyze the Count-Sketch algorithm and prove the tighter error bound hat{x}_i = x_i +/- epsilon ||x||_2.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: 2-wise independent hash h(x) and Rademacher s(x) variance cancellation verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
Focus on the required invariant: 2-wise independent hash h(x) and Rademacher s(x) variance cancellation verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Communication Complexity Lower Bound: Set Disjointness to F_0
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove an Omega(n) space lower bound for exact distinct elements via one-way reduction from DISJ_n.
- **Audit Criteria**: Alice sends sketch state, Bob evaluates F_0(A cup B) = |A| + |B| - |A cap B| verified.
- **Statement**:
  Consider the formal framework of Streaming Algorithms & Linear Sketches.
  1. Formulate the rigorous mathematical statement addressing: Prove an Omega(n) space lower bound for exact distinct elements via one-way reduction from DISJ_n.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Alice sends sketch state, Bob evaluates F_0(A cup B) = |A| + |B| - |A cap B| verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
Focus on the required invariant: Alice sends sketch state, Bob evaluates F_0(A cup B) = |A| + |B| - |A cap B| verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 9: The F_k Moment Phase Transition: Omega(n^{1 - 2/k}) Space
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove the Bar-Yossef et al. (BJKS 2004) lower bound for F_k (k >= 3) via multiparty set disjointness.
- **Audit Criteria**: Information statistics and Hellinger distance divergence bounds analyzed.
- **Statement**:
  Consider the formal framework of Streaming Algorithms & Linear Sketches.
  1. Formulate the rigorous mathematical statement addressing: Prove the Bar-Yossef et al. (BJKS 2004) lower bound for F_k (k >= 3) via multiparty set disjointness.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Information statistics and Hellinger distance divergence bounds analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
Focus on the required invariant: Information statistics and Hellinger distance divergence bounds analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 10: Hardt-Woodruff Nullspace Attack on Adaptive Linear Sketches
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that an adaptive adversary learns the row space of sketch matrix A in O(m) queries and produces attack vector z in ker(A).
- **Audit Criteria**: Gram matrix reconstruction via polarization identity verified.
- **Statement**:
  Consider the formal framework of Streaming Algorithms & Linear Sketches.
  1. Formulate the rigorous mathematical statement addressing: Prove that an adaptive adversary learns the row space of sketch matrix A in O(m) queries and produces attack vector z in ker(A).
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Gram matrix reconstruction via polarization identity verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
Focus on the required invariant: Gram matrix reconstruction via polarization identity verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 11: Differentially Private Defense for Robust Streaming (Hassidim et al. 2020)
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze how DP Exponential Mechanism over K internal sketches resists adaptive query attacks.
- **Audit Criteria**: Advanced adaptive composition theorem and flip-number scaling K = O(sqrt{lambda}) verified.
- **Statement**:
  Consider the formal framework of Streaming Algorithms & Linear Sketches.
  1. Formulate the rigorous mathematical statement addressing: Analyze how DP Exponential Mechanism over K internal sketches resists adaptive query attacks.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Advanced adaptive composition theorem and flip-number scaling K = O(sqrt{lambda}) verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
Focus on the required invariant: Advanced adaptive composition theorem and flip-number scaling K = O(sqrt{lambda}) verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 12: Semi-Streaming Graph Algorithms: Spanners & Maximum Matching
- **Difficulty**: `Level 4`
- **Problem Focus**: Design a single-pass semi-streaming algorithm (O(n log n) space) computing a (2k-1)-spanner with O(n^{1 + 1/k}) edges.
- **Audit Criteria**: Baswana-Sen randomized spanner construction adapted to streams.
- **Statement**:
  Consider the formal framework of Streaming Algorithms & Linear Sketches.
  1. Formulate the rigorous mathematical statement addressing: Design a single-pass semi-streaming algorithm (O(n log n) space) computing a (2k-1)-spanner with O(n^{1 + 1/k}) edges.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Baswana-Sen randomized spanner construction adapted to streams.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
Focus on the required invariant: Baswana-Sen randomized spanner construction adapted to streams.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: Optimal Distinct Elements Space Complexity: Kane-Nelson-Woodruff
- **Difficulty**: `Level 5`
- **Problem Focus**: Audit the KNW (PODS 2010) proof achieving optimal O(epsilon^{-2} + log n) bits for distinct elements.
- **Audit Criteria**: Variable-length bucket hashing and derandomization with expanders analyzed.
- **Statement**:
  Consider the formal framework of Streaming Algorithms & Linear Sketches.
  1. Formulate the rigorous mathematical statement addressing: Audit the KNW (PODS 2010) proof achieving optimal O(epsilon^{-2} + log n) bits for distinct elements.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Variable-length bucket hashing and derandomization with expanders analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
Focus on the required invariant: Variable-length bucket hashing and derandomization with expanders analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 14: L_p Testing and Moment Estimation for p in (0, 2)
- **Difficulty**: `Level 5`
- **Problem Focus**: Analyze p-stable random projections (Cauchy distributions) and non-constructive sketching barriers.
- **Audit Criteria**: Indyk's p-stable sketches and median estimation bounds audited.
- **Statement**:
  Consider the formal framework of Streaming Algorithms & Linear Sketches.
  1. Formulate the rigorous mathematical statement addressing: Analyze p-stable random projections (Cauchy distributions) and non-constructive sketching barriers.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Indyk's p-stable sketches and median estimation bounds audited.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
Focus on the required invariant: Indyk's p-stable sketches and median estimation bounds audited.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 15: Streaming Sliding Window Model & Continual Observation Lower Bounds
- **Difficulty**: `Level 5`
- **Problem Focus**: Investigate space complexity barriers under sliding windows of size W with exponential histograms.
- **Audit Criteria**: Datar-Gionis-Indyk-Motwani (SICOMP 2002) framework analyzed.
- **Statement**:
  Consider the formal framework of Streaming Algorithms & Linear Sketches.
  1. Formulate the rigorous mathematical statement addressing: Investigate space complexity barriers under sliding windows of size W with exponential histograms.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Datar-Gionis-Indyk-Motwani (SICOMP 2002) framework analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
Focus on the required invariant: Datar-Gionis-Indyk-Motwani (SICOMP 2002) framework analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---
