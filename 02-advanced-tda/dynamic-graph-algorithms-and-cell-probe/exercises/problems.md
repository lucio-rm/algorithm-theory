# Dynamic Graph Algorithms & Cell-Probe Lower Bounds — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/dynamic-graph-algorithms-and-cell-probe`](../README.md)  
**Companion Implementation**: [`algorithm.py`](../algorithm.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Euler Tour Tree (ETT) Rerooting & Splitting Trace
- **Difficulty**: `Level 0`
- **Problem Focus**: Trace sequence of insert_edge and delete_edge operations on an Euler Tour Tree.
- **Audit Criteria**: Parent pointers, splay tree split/merge, and tour concatenation verified.
- **Statement**:
  Consider the formal framework of Dynamic Graph Algorithms & Cell-Probe Lower Bounds.
  1. Formulate the rigorous mathematical statement addressing: Trace sequence of insert_edge and delete_edge operations on an Euler Tour Tree.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Parent pointers, splay tree split/merge, and tour concatenation verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
Focus on the required invariant: Parent pointers, splay tree split/merge, and tour concatenation verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Holm-de Lichtenberg-Thorup (HDT) Level Maintenance
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement edge insertion and deletion logic across levels 0 to log n.
- **Audit Criteria**: Tree edges vs. non-tree edges upgrade and amortized O(log^2 n) verified.
- **Statement**:
  Consider the formal framework of Dynamic Graph Algorithms & Cell-Probe Lower Bounds.
  1. Formulate the rigorous mathematical statement addressing: Implement edge insertion and deletion logic across levels 0 to log n.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Tree edges vs. non-tree edges upgrade and amortized O(log^2 n) verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
Focus on the required invariant: Tree edges vs. non-tree edges upgrade and amortized O(log^2 n) verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Dynamic Connectivity: Frederickson 2-Pass Topology Trees
- **Difficulty**: `Level 2`
- **Problem Focus**: Construct topology trees using cluster contractions of degree <= 3 vertices.
- **Audit Criteria**: O(sqrt{m}) update time per edge insertion/deletion verified.
- **Statement**:
  Consider the formal framework of Dynamic Graph Algorithms & Cell-Probe Lower Bounds.
  1. Formulate the rigorous mathematical statement addressing: Construct topology trees using cluster contractions of degree <= 3 vertices.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: O(sqrt{m}) update time per edge insertion/deletion verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
Focus on the required invariant: O(sqrt{m}) update time per edge insertion/deletion verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 4: Cell-Probe Model & Fredman-Saks Chronogram Method
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove an Omega(log n / log(w)) cell-probe lower bound for dynamic prefix sums using geometric epoch time stamps.
- **Audit Criteria**: Epoch information transfer and memory write cell tracking verified.
- **Statement**:
  Consider the formal framework of Dynamic Graph Algorithms & Cell-Probe Lower Bounds.
  1. Formulate the rigorous mathematical statement addressing: Prove an Omega(log n / log(w)) cell-probe lower bound for dynamic prefix sums using geometric epoch time stamps.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Epoch information transfer and memory write cell tracking verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
Focus on the required invariant: Epoch information transfer and memory write cell tracking verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 5: Patrascu's Lopsided Set Disjointness (LSD) Reduction
- **Difficulty**: `Level 2`
- **Problem Focus**: Reduce two-party communication complexity of LSD to dynamic data structure query/update operations.
- **Audit Criteria**: Space-time trade-off t_u * t_q >= Omega(log n) established.
- **Statement**:
  Consider the formal framework of Dynamic Graph Algorithms & Cell-Probe Lower Bounds.
  1. Formulate the rigorous mathematical statement addressing: Reduce two-party communication complexity of LSD to dynamic data structure query/update operations.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Space-time trade-off t_u * t_q >= Omega(log n) established.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
Focus on the required invariant: Space-time trade-off t_u * t_q >= Omega(log n) established.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 6: Dynamic Minimum Spanning Forest via HDT Levels
- **Difficulty**: `Level 2`
- **Problem Focus**: Maintain MSF under edge insertions and deletions with amortized O(log^4 n) update time.
- **Audit Criteria**: Replacement edge search restricted to level <= l verified.
- **Statement**:
  Consider the formal framework of Dynamic Graph Algorithms & Cell-Probe Lower Bounds.
  1. Formulate the rigorous mathematical statement addressing: Maintain MSF under edge insertions and deletions with amortized O(log^4 n) update time.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Replacement edge search restricted to level <= l verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
Focus on the required invariant: Replacement edge search restricted to level <= l verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 7: Dynamic Transitive Closure & Matrix Multiplication Updates
- **Difficulty**: `Level 2`
- **Problem Focus**: Maintain directed reachability using Sankowski's randomized dynamic matrix inverse in O(n^{1.407}) time.
- **Audit Criteria**: Sherman-Morrison rank-1 update formula verified.
- **Statement**:
  Consider the formal framework of Dynamic Graph Algorithms & Cell-Probe Lower Bounds.
  1. Formulate the rigorous mathematical statement addressing: Maintain directed reachability using Sankowski's randomized dynamic matrix inverse in O(n^{1.407}) time.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Sherman-Morrison rank-1 update formula verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
Focus on the required invariant: Sherman-Morrison rank-1 update formula verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Patrascu's Omega(log n) Unconditional Lower Bound for Dynamic Connectivity
- **Difficulty**: `Level 4`
- **Problem Focus**: Dissect Patrascu-Demaine (STOC 2004 / SODA 2006) proof that max(t_u, t_q) = Omega(log n).
- **Audit Criteria**: Geometric epoch argument and communication matrix information depth analyzed.
- **Statement**:
  Consider the formal framework of Dynamic Graph Algorithms & Cell-Probe Lower Bounds.
  1. Formulate the rigorous mathematical statement addressing: Dissect Patrascu-Demaine (STOC 2004 / SODA 2006) proof that max(t_u, t_q) = Omega(log n).
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Geometric epoch argument and communication matrix information depth analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
Focus on the required invariant: Geometric epoch argument and communication matrix information depth analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 9: Chuzhoy-Khanna Decremental Reachability Barrier
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze the decremental reachability barrier: why maintaining directed reachability under deletions is hard.
- **Audit Criteria**: DAG reachability vs. cycle contraction lower bounds verified.
- **Statement**:
  Consider the formal framework of Dynamic Graph Algorithms & Cell-Probe Lower Bounds.
  1. Formulate the rigorous mathematical statement addressing: Analyze the decremental reachability barrier: why maintaining directed reachability under deletions is hard.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: DAG reachability vs. cycle contraction lower bounds verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
Focus on the required invariant: DAG reachability vs. cycle contraction lower bounds verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 10: Larsen's Information Transfer Tree for Dynamic Predecessor Search
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove the Omega(log n / log(w)) lower bound using Larsen's cell-sampling technique.
- **Audit Criteria**: Entropy encoding of cell probes across query distributions verified.
- **Statement**:
  Consider the formal framework of Dynamic Graph Algorithms & Cell-Probe Lower Bounds.
  1. Formulate the rigorous mathematical statement addressing: Prove the Omega(log n / log(w)) lower bound using Larsen's cell-sampling technique.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Entropy encoding of cell probes across query distributions verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
Focus on the required invariant: Entropy encoding of cell probes across query distributions verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 11: Dynamic Subgraph Connectivity & Distance Oracles
- **Difficulty**: `Level 4`
- **Problem Focus**: Design a dynamic data structure answering distance queries under vertex failures in O(d^2) time.
- **Audit Criteria**: Randomized hitting sets and distance preservers analyzed.
- **Statement**:
  Consider the formal framework of Dynamic Graph Algorithms & Cell-Probe Lower Bounds.
  1. Formulate the rigorous mathematical statement addressing: Design a dynamic data structure answering distance queries under vertex failures in O(d^2) time.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Randomized hitting sets and distance preservers analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
Focus on the required invariant: Randomized hitting sets and distance preservers analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 12: Online Matrix-Vector Multiplication (OMv) Hardness
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that dynamic bipartite matching requires amortized Omega(n^{1 - epsilon}) update time under OMv.
- **Audit Criteria**: Fine-grained reduction from OMv to dynamic triangle counting verified.
- **Statement**:
  Consider the formal framework of Dynamic Graph Algorithms & Cell-Probe Lower Bounds.
  1. Formulate the rigorous mathematical statement addressing: Prove that dynamic bipartite matching requires amortized Omega(n^{1 - epsilon}) update time under OMv.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Fine-grained reduction from OMv to dynamic triangle counting verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
Focus on the required invariant: Fine-grained reduction from OMv to dynamic triangle counting verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: Closing the Dynamic Connectivity Gap: O(log n) vs O(log^2 n)
- **Difficulty**: `Level 5`
- **Problem Focus**: Investigate whether dynamic connectivity can be solved in WORST-CASE O(log n) or amortized O(log n).
- **Audit Criteria**: Nanongkai et al. randomized polylog vs. deterministic bounds analyzed.
- **Statement**:
  Consider the formal framework of Dynamic Graph Algorithms & Cell-Probe Lower Bounds.
  1. Formulate the rigorous mathematical statement addressing: Investigate whether dynamic connectivity can be solved in WORST-CASE O(log n) or amortized O(log n).
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Nanongkai et al. randomized polylog vs. deterministic bounds analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
Focus on the required invariant: Nanongkai et al. randomized polylog vs. deterministic bounds analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 14: The Patrascu Omega(log^2 n) Cell-Probe Barrier
- **Difficulty**: `Level 5`
- **Problem Focus**: Examine why current cell-probe techniques cannot prove Omega(log^2 n) lower bounds for ANY data structure.
- **Audit Criteria**: Higher-order communication complexity and tensor barriers evaluated.
- **Statement**:
  Consider the formal framework of Dynamic Graph Algorithms & Cell-Probe Lower Bounds.
  1. Formulate the rigorous mathematical statement addressing: Examine why current cell-probe techniques cannot prove Omega(log^2 n) lower bounds for ANY data structure.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Higher-order communication complexity and tensor barriers evaluated.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
Focus on the required invariant: Higher-order communication complexity and tensor barriers evaluated.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 15: Adversarially Robust Dynamic Graph Algorithms
- **Difficulty**: `Level 5`
- **Problem Focus**: Audit the Chuzhoy et al. (STOC 2020) framework defending against adaptive adversaries who choose graph updates based on past query answers.
- **Audit Criteria**: Differential privacy and deterministic derandomization analyzed.
- **Statement**:
  Consider the formal framework of Dynamic Graph Algorithms & Cell-Probe Lower Bounds.
  1. Formulate the rigorous mathematical statement addressing: Audit the Chuzhoy et al. (STOC 2020) framework defending against adaptive adversaries who choose graph updates based on past query answers.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Differential privacy and deterministic derandomization analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
Focus on the required invariant: Differential privacy and deterministic derandomization analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---
