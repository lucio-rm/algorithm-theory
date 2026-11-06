# Parameterized Algorithms & Treewidth — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/parameterized-algorithms-and-treewidth`](../README.md)  
**Companion Implementation**: [`algorithm.py`](../algorithm.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Nice Tree Decomposition Conversion & Bag Trace
- **Difficulty**: `Level 0`
- **Problem Focus**: Transform a general tree decomposition into a nice tree decomposition (leaf, introduce, forget, join).
- **Audit Criteria**: Verify maximum bag size tw + 1 and correct node expansion.
- **Statement**:
  Consider the formal framework of Parameterized Algorithms & Treewidth.
  1. Formulate the rigorous mathematical statement addressing: Transform a general tree decomposition into a nice tree decomposition (leaf, introduce, forget, join).
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Verify maximum bag size tw + 1 and correct node expansion.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
Focus on the required invariant: Verify maximum bag size tw + 1 and correct node expansion.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Bounded Search Tree for k-Vertex Cover
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement pure recursive search tree achieving O(2^k * n) time for Vertex Cover.
- **Audit Criteria**: Base cases and edge branching correctness verified.
- **Statement**:
  Consider the formal framework of Parameterized Algorithms & Treewidth.
  1. Formulate the rigorous mathematical statement addressing: Implement pure recursive search tree achieving O(2^k * n) time for Vertex Cover.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Base cases and edge branching correctness verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
Focus on the required invariant: Base cases and edge branching correctness verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Tree Decomposition DP: Maximum Independent Set
- **Difficulty**: `Level 2`
- **Problem Focus**: Write out the 4 DP transition recurrences across nice tree decomposition nodes.
- **Audit Criteria**: Forget and join table merging complexities verified.
- **Statement**:
  Consider the formal framework of Parameterized Algorithms & Treewidth.
  1. Formulate the rigorous mathematical statement addressing: Write out the 4 DP transition recurrences across nice tree decomposition nodes.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Forget and join table merging complexities verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
Focus on the required invariant: Forget and join table merging complexities verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 4: Crown Decomposition for Vertex Cover Kernelization
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that finding a crown (C, H, R) yields a reduction to (G', k') with |V(G')| <= 3k.
- **Audit Criteria**: Matching expansion via Hall's Marriage Theorem verified.
- **Statement**:
  Consider the formal framework of Parameterized Algorithms & Treewidth.
  1. Formulate the rigorous mathematical statement addressing: Prove that finding a crown (C, H, R) yields a reduction to (G', k') with |V(G')| <= 3k.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Matching expansion via Hall's Marriage Theorem verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
Focus on the required invariant: Matching expansion via Hall's Marriage Theorem verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 5: Color-Coding for Length-k Simple Path
- **Difficulty**: `Level 2`
- **Problem Focus**: Design a randomized color-coding algorithm finding a k-path in O((2e)^k * poly(n)) time.
- **Audit Criteria**: Probability of colorful path (k!/k^k >= e^{-k}) and derandomization via splitters.
- **Statement**:
  Consider the formal framework of Parameterized Algorithms & Treewidth.
  1. Formulate the rigorous mathematical statement addressing: Design a randomized color-coding algorithm finding a k-path in O((2e)^k * poly(n)) time.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Probability of colorful path (k!/k^k >= e^{-k}) and derandomization via splitters.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
Focus on the required invariant: Probability of colorful path (k!/k^k >= e^{-k}) and derandomization via splitters.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 6: Iterative Compression for Feedback Vertex Set
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate the compression subproblem: given a solution of size k+1, find one of size k in O(c^k n) time.
- **Audit Criteria**: Disjoint cycles branching and 2-way cuts verified.
- **Statement**:
  Consider the formal framework of Parameterized Algorithms & Treewidth.
  1. Formulate the rigorous mathematical statement addressing: Formulate the compression subproblem: given a solution of size k+1, find one of size k in O(c^k n) time.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Disjoint cycles branching and 2-way cuts verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
Focus on the required invariant: Disjoint cycles branching and 2-way cuts verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 7: Fast Subset Convolution on Treewidth DP Tables
- **Difficulty**: `Level 2`
- **Problem Focus**: Apply Yates' algorithm and Mobius inversion to optimize join bags from O(3^{tw}) to O(2^{tw} * poly(tw)).
- **Audit Criteria**: Fourier transform over boolean hypercube verified.
- **Statement**:
  Consider the formal framework of Parameterized Algorithms & Treewidth.
  1. Formulate the rigorous mathematical statement addressing: Apply Yates' algorithm and Mobius inversion to optimize join bags from O(3^{tw}) to O(2^{tw} * poly(tw)).
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Fourier transform over boolean hypercube verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
Focus on the required invariant: Fourier transform over boolean hypercube verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Courcelle's Theorem: MSO_2 Formula Construction
- **Difficulty**: `Level 4`
- **Problem Focus**: Formulate Hamiltonian Path and 3-Coloring in Monadic Second-Order Logic with edge quantification.
- **Audit Criteria**: Tree-automaton translation and running time f(phi, tw) * n established.
- **Statement**:
  Consider the formal framework of Parameterized Algorithms & Treewidth.
  1. Formulate the rigorous mathematical statement addressing: Formulate Hamiltonian Path and 3-Coloring in Monadic Second-Order Logic with edge quantification.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Tree-automaton translation and running time f(phi, tw) * n established.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
Focus on the required invariant: Tree-automaton translation and running time f(phi, tw) * n established.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 9: W[1]-Hardness Reduction: Independent Set to Clique
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that k-Independent Set is W[1]-complete via parameterized reduction from k-Multicolor Clique.
- **Audit Criteria**: Parameter-preserving reduction and gadget gadgetry verified.
- **Statement**:
  Consider the formal framework of Parameterized Algorithms & Treewidth.
  1. Formulate the rigorous mathematical statement addressing: Prove that k-Independent Set is W[1]-complete via parameterized reduction from k-Multicolor Clique.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Parameter-preserving reduction and gadget gadgetry verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
Focus on the required invariant: Parameter-preserving reduction and gadget gadgetry verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 10: Cross-Composition & Polynomial Kernel Impossibility
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that OR-cross-composition from an NP-complete problem to (Q, k) rules out polynomial kernels unless NP subseteq coNP/poly.
- **Audit Criteria**: Polynomial equivalence relation and OR-composition gadget verified.
- **Statement**:
  Consider the formal framework of Parameterized Algorithms & Treewidth.
  1. Formulate the rigorous mathematical statement addressing: Prove that OR-cross-composition from an NP-complete problem to (Q, k) rules out polynomial kernels unless NP subseteq coNP/poly.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Polynomial equivalence relation and OR-composition gadget verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
Focus on the required invariant: Polynomial equivalence relation and OR-composition gadget verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 11: Cut & Count Method for Connected Vertex Cover
- **Difficulty**: `Level 4`
- **Problem Focus**: Solve Connected Vertex Cover in O(4^{tw} * poly(n)) time using the Cut & Count algebraic framework.
- **Audit Criteria**: Modulo 2 counting and cancellation of disconnected states via isolated vertices.
- **Statement**:
  Consider the formal framework of Parameterized Algorithms & Treewidth.
  1. Formulate the rigorous mathematical statement addressing: Solve Connected Vertex Cover in O(4^{tw} * poly(n)) time using the Cut & Count algebraic framework.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Modulo 2 counting and cancellation of disconnected states via isolated vertices.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
Focus on the required invariant: Modulo 2 counting and cancellation of disconnected states via isolated vertices.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 12: Bidimensionality Theory on Planar Graphs
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that minor-bidimensional problems admit subexponential parameterized algorithms in 2^{O(sqrt{k})} * n time.
- **Audit Criteria**: Grid minor size Omega(sqrt{k}) and branchwidth bounds audited.
- **Statement**:
  Consider the formal framework of Parameterized Algorithms & Treewidth.
  1. Formulate the rigorous mathematical statement addressing: Prove that minor-bidimensional problems admit subexponential parameterized algorithms in 2^{O(sqrt{k})} * n time.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Grid minor size Omega(sqrt{k}) and branchwidth bounds audited.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
Focus on the required invariant: Grid minor size Omega(sqrt{k}) and branchwidth bounds audited.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: Robertson-Seymour Graph Minors Algorithmic Engine
- **Difficulty**: `Level 5`
- **Problem Focus**: Audit the cubic-time algorithm O(f(H) * n^3) for testing if H is a minor of G.
- **Audit Criteria**: Kuratowski-Wagner topological barriers and Robertson-Seymour 20-paper structure.
- **Statement**:
  Consider the formal framework of Parameterized Algorithms & Treewidth.
  1. Formulate the rigorous mathematical statement addressing: Audit the cubic-time algorithm O(f(H) * n^3) for testing if H is a minor of G.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Kuratowski-Wagner topological barriers and Robertson-Seymour 20-paper structure.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
Focus on the required invariant: Kuratowski-Wagner topological barriers and Robertson-Seymour 20-paper structure.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 14: Parameterized Inapproximability Hypothesis (PIH)
- **Difficulty**: `Level 5`
- **Problem Focus**: Examine the status of PIH: is parameterized Max E3-SAT hard to approximate within constant factor?
- **Audit Criteria**: PCP theorems in parameterized complexity analyzed.
- **Statement**:
  Consider the formal framework of Parameterized Algorithms & Treewidth.
  1. Formulate the rigorous mathematical statement addressing: Examine the status of PIH: is parameterized Max E3-SAT hard to approximate within constant factor?
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: PCP theorems in parameterized complexity analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
Focus on the required invariant: PCP theorems in parameterized complexity analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 15: Constant-Factor Approximation for Treewidth in Polynomial Time
- **Difficulty**: `Level 5`
- **Problem Focus**: Evaluate the open problem: does there exist an O(1)-approximation for treewidth running in poly(n) time?
- **Audit Criteria**: Robertson-Seymour 4x approximation vs. Feige et al. O(sqrt{log(tw)}) analyzed.
- **Statement**:
  Consider the formal framework of Parameterized Algorithms & Treewidth.
  1. Formulate the rigorous mathematical statement addressing: Evaluate the open problem: does there exist an O(1)-approximation for treewidth running in poly(n) time?
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Robertson-Seymour 4x approximation vs. Feige et al. O(sqrt{log(tw)}) analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
Focus on the required invariant: Robertson-Seymour 4x approximation vs. Feige et al. O(sqrt{log(tw)}) analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---
