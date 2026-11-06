# Fine-Grained Complexity (SETH, 3SUM, APSP) — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/fine-grained-complexity`](../README.md)  
**Companion Implementation**: [`algorithm.py`](../algorithm.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: 3SUM Brute-Force vs. Hash-Table vs. 2-Pointer Trace
- **Difficulty**: `Level 0`
- **Problem Focus**: Trace O(n^3) naive, O(n^2) hash-table, and O(n^2) sorted 2-pointer algorithm on an array of 8 integers.
- **Audit Criteria**: Verify duplicate avoidance and zero-sum triplets.
- **Statement**:
  Trace the two-pointer 3SUM algorithm on sorted array $S = [-15, -10, -5, 0, 5, 10, 15]$. List all unique zero-sum triples found.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
Focus on the required invariant: Verify duplicate avoidance and zero-sum triplets.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Williams' O(2^n) to O(2^{n(1 - delta)}) Circuit SAT Framework
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement baseline algorithmic speedup bypassing 2^n on small instances.
- **Audit Criteria**: Bisection and partial truth assignment caching verified.
- **Statement**:
  In the Williams split-and-list reduction from 3-SAT on $n = 30$ variables to Orthogonal Vectors, determine the size $N$ of vector sets $A$ and $B$, and the dimension $d$ if the formula has $m = 120$ clauses.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
Focus on the required invariant: Bisection and partial truth assignment caching verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Strong Exponential Time Hypothesis (SETH) Formal Statement
- **Difficulty**: `Level 2`
- **Problem Focus**: State SETH and prove that SETH implies no algorithm solves k-SAT in O(2^{n(1 - epsilon)}) time for all k.
- **Audit Criteria**: Sparsification Lemma of Impagliazzo-Paturi-Zane (2001) verified.
- **Statement**:
  Define the Convolution-3SUM problem and explain why deciding $A[i] + B[j] = C[i+j]$ on three arrays of length $n$ is subquadratically equivalent to 3SUM.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
Focus on the required invariant: Sparsification Lemma of Impagliazzo-Paturi-Zane (2001) verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 4: Orthogonal Vectors (OV) Reduction from SETH
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that SETH implies Orthogonal Vectors on n vectors of dimension d = O(log n) requires n^{2 - o(1)} time.
- **Audit Criteria**: Split n variables into two sets of n/2, construct 2^{n/2} vectors verified.
- **Statement**:
  Given an algorithm that detects a negative-weight triangle in an $N$-vertex directed graph in $T_{\text{tri}}(N)$ time, describe how to compute the distance matrix in APSP in $O(T_{\text{tri}}(N) \log W)$ time using binary search.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
Focus on the required invariant: Split n variables into two sets of n/2, construct 2^{n/2} vectors verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 5: APSP vs. Min-Plus Matrix Multiplication Equivalence
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that All-Pairs Shortest Paths is subcubic-equivalent to (min, +) matrix multiplication in O(n^3) time.
- **Audit Criteria**: Block matrix multiplication and transitive closure reductions verified.
- **Statement**:
  In legacy Unit 11, the reduction from 3SUM to Convolution-3SUM set $A[h(x)] = x$ for $h(x) = x \bmod N$. Show how two colliding elements cause the reduction to fail, and explain how Pătrașcu's sub-bucketing repairs the proof.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
Focus on the required invariant: Block matrix multiplication and transitive closure reductions verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 6: 3SUM-Hardness: 3-Points on a Line & Convolution 3SUM
- **Difficulty**: `Level 2`
- **Problem Focus**: Reduce 3SUM to testing whether 3 points from a set of n points in the plane lie on a common line.
- **Audit Criteria**: Parabolic lifting (x, x^2) and slope equality verified.
- **Statement**:
  State Oppenheim's (2018) Trickle-Down Theorem for simplicial complexes and prove why the denominator is $1 - \lambda$ rather than the legacy erroneous $1 + \lambda$.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
Focus on the required invariant: Parabolic lifting (x, x^2) and slope equality verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 7: Freivalds' Technique for Min-Plus Verification
- **Difficulty**: `Level 2`
- **Problem Focus**: Analyze randomized verification of matrix multiplication C = A * B in O(n^2) time vs. Min-Plus verification hardness.
- **Audit Criteria**: Random vector test r in {0, 1}^n and error probability <= 1/2 analyzed.
- **Statement**:
  Outline the Abboud–Backurs–Vassilevska Williams (FOCS 2015) reduction proving that Longest Common Subsequence (LCS) requires $\Omega(n^{2 - o(1)})$ time under SETH.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
Focus on the required invariant: Random vector test r in {0, 1}^n and error probability <= 1/2 analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Backurs-Indyk (STOC 2015) Edit Distance SETH Hardness
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that Edit Distance (Levenshtein) cannot be solved in O(n^{2 - epsilon}) time unless SETH fails.
- **Audit Criteria**: Gadget design: coordinate vectors, pattern matching, and alignment penalties analyzed.
- **Statement**:
  Explain how Baran, Demaine & Pătrașcu (2008) breached the $O(n^2)$ barrier for 3SUM to achieve $O\left(n^2 \frac{(\log \log n)^2}{\log^2 n}\right)$ time in the Word RAM model.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
Focus on the required invariant: Gadget design: coordinate vectors, pattern matching, and alignment penalties analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 9: Longest Common Subsequence (LCS) Subquadratic Hardness
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that LCS on two strings of length n requires n^{2 - o(1)} time under SETH (Abboud et al. 2015).
- **Audit Criteria**: Orthogonal vectors gadget encoding into binary alphabets verified.
- **Statement**:
  Consider the formal framework of Fine-Grained Complexity (SETH, 3SUM, APSP).
  1. Formulate the rigorous mathematical statement addressing: Prove that LCS on two strings of length n requires n^{2 - o(1)} time under SETH (Abboud et al. 2015).
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Orthogonal vectors gadget encoding into binary alphabets verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
Focus on the required invariant: Orthogonal vectors gadget encoding into binary alphabets verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 10: Dynamic Graph Connectivity Fine-Grained Lower Bounds
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that decremental reachability or dynamic shortest paths requires Omega(n^{1 - o(1)}) amortized update time under OV.
- **Audit Criteria**: Bipartite graph reduction from online vector-matrix multiplication analyzed.
- **Statement**:
  Consider the formal framework of Fine-Grained Complexity (SETH, 3SUM, APSP).
  1. Formulate the rigorous mathematical statement addressing: Prove that decremental reachability or dynamic shortest paths requires Omega(n^{1 - o(1)}) amortized update time under OV.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Bipartite graph reduction from online vector-matrix multiplication analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
Focus on the required invariant: Bipartite graph reduction from online vector-matrix multiplication analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 11: 3SUM Subquadratic Algorithms in Bounded Word RAM (Gronlund-Pettie)
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze Gronlund & Pettie (FOCS 2014) O(n^2 (log log n / log n)^{1/2}) algorithm for 3SUM.
- **Audit Criteria**: Sorting small blocks and 4-point decision trees analyzed.
- **Statement**:
  Consider the formal framework of Fine-Grained Complexity (SETH, 3SUM, APSP).
  1. Formulate the rigorous mathematical statement addressing: Analyze Gronlund & Pettie (FOCS 2014) O(n^2 (log log n / log n)^{1/2}) algorithm for 3SUM.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Sorting small blocks and 4-point decision trees analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
Focus on the required invariant: Sorting small blocks and 4-point decision trees analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 12: SETH to Fréchet Distance Hardness (Bringmann 2014)
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that computing the continuous Fréchet distance between two polygonal curves in 2D requires n^{2 - o(1)} time under SETH.
- **Audit Criteria**: Traversing labyrinth gadgets and leash constraints audited.
- **Statement**:
  Consider the formal framework of Fine-Grained Complexity (SETH, 3SUM, APSP).
  1. Formulate the rigorous mathematical statement addressing: Prove that computing the continuous Fréchet distance between two polygonal curves in 2D requires n^{2 - o(1)} time under SETH.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Traversing labyrinth gadgets and leash constraints audited.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
Focus on the required invariant: Traversing labyrinth gadgets and leash constraints audited.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: The Non-Equivalence of SETH, 3SUM, and APSP
- **Difficulty**: `Level 5`
- **Problem Focus**: Investigate whether any of the three core hypotheses (SETH, 3SUM, APSP) implies another or if they are structurally orthogonal.
- **Audit Criteria**: Barrier theorems and conditional lower bound landscapes analyzed.
- **Statement**:
  Consider the formal framework of Fine-Grained Complexity (SETH, 3SUM, APSP).
  1. Formulate the rigorous mathematical statement addressing: Investigate whether any of the three core hypotheses (SETH, 3SUM, APSP) implies another or if they are structurally orthogonal.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Barrier theorems and conditional lower bound landscapes analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
Focus on the required invariant: Barrier theorems and conditional lower bound landscapes analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 14: Subcubic APSP via Williams' Circuit Complexity Speedup
- **Difficulty**: `Level 5`
- **Problem Focus**: Analyze Ryan Williams' (STOC 2014) deterministic O(n^3 / 2^{Omega(sqrt{log n})}) algorithm for APSP.
- **Audit Criteria**: Reduction to polynomial evaluation on low-depth circuit gates audited.
- **Statement**:
  Consider the formal framework of Fine-Grained Complexity (SETH, 3SUM, APSP).
  1. Formulate the rigorous mathematical statement addressing: Analyze Ryan Williams' (STOC 2014) deterministic O(n^3 / 2^{Omega(sqrt{log n})}) algorithm for APSP.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Reduction to polynomial evaluation on low-depth circuit gates audited.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
Focus on the required invariant: Reduction to polynomial evaluation on low-depth circuit gates audited.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 15: Quantum Fine-Grained Complexity: Quantum OV & Quantum 3SUM
- **Difficulty**: `Level 5`
- **Problem Focus**: Examine quantum lower bounds: can Grover search solve OV in O(n) or 3SUM in O(n^{1.5})?
- **Audit Criteria**: Ambainis polynomial method and quantum query adversary bounds analyzed.
- **Statement**:
  Consider the formal framework of Fine-Grained Complexity (SETH, 3SUM, APSP).
  1. Formulate the rigorous mathematical statement addressing: Examine quantum lower bounds: can Grover search solve OV in O(n) or 3SUM in O(n^{1.5})?
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Ambainis polynomial method and quantum query adversary bounds analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
Focus on the required invariant: Ambainis polynomial method and quantum query adversary bounds analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---
