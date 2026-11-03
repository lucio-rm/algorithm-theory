# Dynamic Programming — Exercise Set (`problems.md`)

**Module**: `01.04` — Dynamic Programming  
**Scale**: Internal 6-tier pedagogical scale (`Level 0` through `Level 5`).  
**Instructions**: Attempt each problem in your physical notebook before expanding any `<details>` hint or consulting [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces

### Exercise 1: Manual Trace of 0/1 Knapsack Table and Item Reconstruction
- **Difficulty**: `Level 0`
- **Learning Objectives**: Manually fill the 2D tabulation matrix for 0/1 Knapsack and trace back-pointers to reconstruct the optimal item subset.
- **Prerequisites**: [`theory/fundamentals.md` §6.1, §8.1](../theory/fundamentals.md)
- **Statement**:
  Given knapsack capacity $W = 7$ and 4 items:
  - Item 1: $v_1 = 5, w_1 = 2$
  - Item 2: $v_2 = 8, w_2 = 3$
  - Item 3: $v_3 = 9, w_3 = 4$
  - Item 4: $v_4 = 11, w_4 = 5$
  1. Draw and completely fill the $(4 + 1) \times (7 + 1)$ dynamic programming table $DP[i][w]$.
  2. Trace the path from $DP[4][7]$ back to $DP[0][0]$ to reconstruct the exact set of selected items.
  3. Verify that the sum of weights does not exceed 7 and the sum of values equals $DP[4][7]$.

<details>
<summary><strong>Hint 1</strong></summary>
Recurrence: $DP[i][w] = \max(DP[i-1][w], DP[i-1][w - w_i] + v_i)$ if $w \ge w_i$, else $DP[i-1][w]$.
</details>

---

### Exercise 2: LCS and Levenshtein Edit Distance Matrix Trace
- **Difficulty**: `Level 0`
- **Learning Objectives**: Compute the full 2D edit distance table, identify diagonal matches, and output the sequence of edit operations.
- **Prerequisites**: [`theory/fundamentals.md` §8.2](../theory/fundamentals.md)
- **Statement**:
  Let string $X = \text{"EXPONENTIAL"}$ and string $Y = \text{"POLYNOMIAL"}$.
  1. Compute the Longest Common Subsequence (LCS) matrix for prefixes of $X = \text{"ALGO"}$ and $Y = \text{"LOG"}$.
  2. Fill the complete Levenshtein Edit Distance table for $S_1 = \text{"SATURDAY"}$ and $S_2 = \text{"SUNDAY"}$ (cost of insert = delete = replace = 1).
  3. Output the exact sequence of edit operations transforming "SATURDAY" into "SUNDAY".

<details>
<summary><strong>Hint 1</strong></summary>
Base row $i=0$ has values $0, 1, 2, \dots, |Y|$. Base column $j=0$ has values $0, 1, 2, \dots, |X|$.
When characters match, $DP[i][j] = DP[i-1][j-1]$.
</details>

---

### Exercise 3: Matrix Chain Multiplication Table and Parenthesization Trace
- **Difficulty**: `Level 0`
- **Learning Objectives**: Execute the $O(n^3)$ interval DP table evaluation ordered by subchain length $l$, and reconstruct the parenthesized formula.
- **Prerequisites**: [`theory/fundamentals.md` §8.3, §10.2](../theory/fundamentals.md)
- **Statement**:
  We are given 4 matrices with dimension sequence $P = \langle 10, 20, 5, 15, 30 \rangle$:
  - $A_1: 10 \times 20$
  - $A_2: 20 \times 5$
  - $A_3: 5 \times 15$
  - $A_4: 15 \times 30$
  1. Fill the $4 \times 4$ cost matrix $M[i][j]$ and the split pointer matrix $S[i][j]$.
  2. What is the minimum number of scalar multiplications?
  3. Reconstruct the optimal parenthesization using matrix $S$.

<details>
<summary><strong>Hint 1</strong></summary>
Iterate subchain length $l = 2, 3, 4$. For $l=2$: $M[1][2] = 10 \times 20 \times 5 = 1000$; $M[2][3] = 20 \times 5 \times 15 = 1500$; $M[3][4] = 5 \times 15 \times 30 = 2250$.
</details>

---

## Level 1 — 1D Recurrences & Space Optimization Invariants

### Exercise 4: The Coin Change Family (Minimum Coins vs. Total Ways)
- **Difficulty**: `Level 1`
- **Learning Objectives**: Formulate two distinct DP problems on the same input domain, distinguishing minimization from counting.
- **Prerequisites**: [`theory/fundamentals.md` §6.1, §7.2](../theory/fundamentals.md)
- **Statement**:
  Given coin denominations $C = \{1, 2, 5\}$ and target amount $V = 11$:
  1. Formulate the recurrence for $M[v]$, the **minimum number of coins** to make change for $v$. Trace $v = 0 \dots 11$.
  2. Formulate the recurrence for $W[v]$, the **number of distinct combinations** (order-independent) that sum to $v$.
  3. Explain why the outer loop must iterate over coins $c \in C$ and the inner loop over amounts $v \ge c$ to avoid counting permutations like $(1, 2)$ and $(2, 1)$ as distinct.

<details>
<summary><strong>Hint 1</strong></summary>
For total combinations, iterating over amounts in the outer loop counts permutations (ordered sequences), whereas iterating over coins in the outer loop guarantees each coin type is introduced only once.
</details>

---

### Exercise 5: Formal Proof of the Knapsack 1D Reverse Loop Invariant
- **Difficulty**: `Level 1`
- **Learning Objectives**: Prove mathematically why the backwards iteration loop preserves the 0/1 constraint.
- **Prerequisites**: [`theory/fundamentals.md` §7.2, §8.1](../theory/fundamentals.md)
- **Statement**:
  Consider the compressed 1D array `dp[0...W]` updated for item $i$ with weight $w_i$ and value $v_i$.
  1. Prove by induction that if `cap` iterates backwards from $W$ down to $w_i$, the value of `dp[cap - w_i]` read during the update corresponds strictly to state $i - 1$ (the previous item).
  2. Prove that if `cap` iterates forwards from $w_i$ up to $W$, the updated array computes the **Unbounded Knapsack** optimum where items may be reused indefinitely.

<details>
<summary><strong>Hint 1</strong></summary>
If `cap` moves backwards, no cell $w' < \text{cap}$ has been modified yet during iteration $i$.
</details>

---

### Exercise 6: Kadane's Algorithm as 1D Dynamic Programming
- **Difficulty**: `Level 1`
- **Learning Objectives**: Derive Kadane's algorithm as a space-optimized 1D dynamic programming recurrence.
- **Prerequisites**: [`theory/fundamentals.md` §3, §7.2](../theory/fundamentals.md)
- **Statement**:
  Given an array $A[0 \dots n-1]$ containing both positive and negative integers, find the contiguous subarray with maximum sum.
  1. Define the state $M[i]$ as the maximum sum of a contiguous subarray that **ends strictly at index $i$**.
  2. Write the recurrence relation for $M[i]$ and prove its optimal substructure.
  3. Show how to compute the global maximum in $O(n)$ time and $O(1)$ auxiliary space.

<details>
<summary><strong>Hint 1</strong></summary>
At index $i$, either extend the best subarray ending at $i-1$ ($M[i-1] + A[i]$) or start a new subarray at $i$ ($A[i]$).
</details>

---

## Level 2 — FIUBA TDA Canonical Exam Problems

### Exercise 7: Weighted Interval Scheduling in $O(n \log n)$
- **Difficulty**: `Level 2`
- **Learning Objectives**: Combine dynamic programming with binary search to solve weighted intervals.
- **Prerequisites**: [`theory/fundamentals.md` §1, §6.1](../theory/fundamentals.md)
- **Statement**:
  We are given $n$ requests where request $i$ has start time $s_i$, finish time $f_i$, and weight/value $v_i > 0$. We wish to find a mutually compatible subset of requests maximizing total weight.
  1. Sort intervals by finish time: $f_1 \le f_2 \le \dots \le f_n$. Define $p(i)$ as the largest index $j < i$ such that request $j$ is compatible with request $i$ ($f_j \le s_i$), or $0$ if none exists.
  2. Formulate the Bellman equation for $OPT[i]$.
  3. Explain how to compute all $p(i)$ values in $O(n \log n)$ time using binary search, achieving overall $O(n \log n)$ runtime.

<details>
<summary><strong>Hint 1</strong></summary>
To evaluate $OPT[i]$, we either exclude interval $i$ ($OPT[i-1]$) or include interval $i$ ($v_i + OPT[p(i)]$).
</details>

---

### Exercise 8: Optimal String / Rod Cutting with Cut Costs
- **Difficulty**: `Level 2`
- **Learning Objectives**: Formulate an interval DP on cutting locations.
- **Prerequisites**: [`theory/fundamentals.md` §8.3](../theory/fundamentals.md)
- **Statement**:
  A string of length $L$ must be cut at $m$ given positions $0 < c_1 < c_2 < \dots < c_m < L$. The cost of making a cut on a string fragment of length $len$ is $len$. We want to find the order of cuts that minimizes total cost.
  1. Define boundary sentinels $c_0 = 0$ and $c_{m+1} = L$.
  2. Formulate the interval DP state $Cost[i][j]$ for cutting the fragment between cut points $c_i$ and $c_j$.
  3. What is the time complexity and how does it relate to Matrix Chain Multiplication?

<details>
<summary><strong>Hint 1</strong></summary>
Making the first cut inside fragment $(c_i, c_j)$ at cut $c_k$ ($i < k < j$) incurs cost $(c_j - c_i) + Cost[i][k] + Cost[k][j]$.
</details>

---

### Exercise 9: House Robber / Maximum Weight Independent Set on a Path
- **Difficulty**: `Level 2`
- **Learning Objectives**: Solve independent sets on paths and cycle graphs via linear DP.
- **Prerequisites**: [`theory/fundamentals.md` §3, §7.2](../theory/fundamentals.md)
- **Statement**:
  A robber plans to rob houses along a street. Each house has value $v_i > 0$. Adjacent houses cannot be robbed because their security systems are connected.
  1. Write the recurrence for maximum value along a linear path of $n$ houses in $O(n)$ time and $O(1)$ space.
  2. Now assume the street is circular (house 0 is adjacent to house $n-1$). Show how to solve this circular variant in $O(n)$ time using two calls to the linear DP solver.

<details>
<summary><strong>Hint 1</strong></summary>
In the circular graph, either house 0 is not robbed (leaving houses $1 \dots n-1$ as a path) or house 0 is robbed (forbidding house 1 and house $n-1$, leaving $2 \dots n-2$).
</details>

---

## Level 3 — 2D Grids, Intervals & Games

### Exercise 10: Stratified Triangular Pyramid DP Trace with Horizontal Transitions
- **Difficulty**: `Level 3`
- **Learning Objectives**: Trace the flagship research paper's two-phase bidirectional DP on a concrete triangular graph.
- **Prerequisites**: [`theory/dag-and-stratified-dp.md`](../theory/dag-and-stratified-dp.md)
- **Statement**:
  Consider the 3-layer triangular pyramid:
  - Layer 0: $[3]$
  - Layer 1: $[9, 2]$
  - Layer 2: $[1, 8, 1]$
  1. Trace Phase 1 (Right-to-Left sweep computing $\mathcal{OPT}^*[2][\cdot]$). Apply the boundary pruning theorem at corner $u = 2$.
  2. Trace Phase 2 (Left-to-Right sweep computing final $\mathcal{OPT}[2][\cdot]$). Apply the boundary pruning theorem at corner $p = 0$.
  3. Reconstruct the global minimum cost path from apex to base.

<details>
<summary><strong>Hint 1</strong></summary>
At Layer 1: $\mathcal{OPT}[1][0] = 3 + 9 = 12$, $\mathcal{OPT}[1][1] = 3 + 2 = 5$.
At Layer 2: Penultimate $a = 1$. $\mathcal{OPT}^*[2][1] = 8 + \min(12, 5) = 13$.
</details>

---

### Exercise 11: Optimal Binary Search Trees (OBST)
- **Difficulty**: `Level 3`
- **Learning Objectives**: Derive the $O(n^3)$ interval dynamic programming formulation for Optimal BSTs.
- **Prerequisites**: [`theory/fundamentals.md` §8.3](../theory/fundamentals.md)
- **Statement**:
  Given sorted keys $k_1 < k_2 < \dots < k_n$ with search probabilities $p_1, \dots, p_n$ and dummy keys $d_0, \dots, d_n$ with unsuccessful probabilities $q_0, \dots, q_n$:
  1. Formulate the expected search cost of a binary search tree.
  2. Define the subproblem $e[i, j]$ for keys $k_i \dots k_j$ and derive the Bellman recurrence.
  3. State Knuth's Monotonicity Optimization: how can the split positions $r[i, j]$ be used to reduce the time complexity from $O(n^3)$ to $O(n^2)$?

<details>
<summary><strong>Hint 1</strong></summary>
When key $k_r$ is chosen as the root of subproblem $(i, j)$, every node in the left and right subtrees increases its depth by 1, adding $\sum_{m=i}^j p_m + \sum_{m=i-1}^j q_m$ to the total cost.
</details>

---

### Exercise 12: Optimal Coin Game from Both Ends
- **Difficulty**: `Level 3`
- **Learning Objectives**: Model zero-sum two-player sequential games via minimax interval dynamic programming.
- **Prerequisites**: [`theory/fundamentals.md` §8.3](../theory/fundamentals.md)
- **Statement**:
  An array of coins $A = [c_1, \dots, c_n]$ of even length $n$ lies in a line. Two players take turns. In each turn, a player may pick either the leftmost coin or the rightmost coin from the remaining line. Both players play optimally to maximize their own total coin value.
  1. Formulate the DP recurrence $V[i][j]$ representing the maximum value the *first player* can secure from the remaining segment $A[i \dots j]$.
  2. Why does the recurrence take a $\min$ over the opponent's responses?
  3. Prove that the first player can always collect at least as much as the second player.

<details>
<summary><strong>Hint 1</strong></summary>
If you pick $A[i]$, the opponent will leave you with $\min(V[i+2][j], V[i+1][j-1])$. If you pick $A[j]$, opponent leaves $\min(V[i+1][j-1], V[i][j-2])$.
</details>

---

## Level 4 — Trees, Bitmasks & Counting

### Exercise 13: Maximum Weight Independent Set on Trees (Tree DP)
- **Difficulty**: `Level 4`
- **Learning Objectives**: Design a post-order tree DP with two states per node.
- **Prerequisites**: [`theory/fundamentals.md` §8](../theory/fundamentals.md)
- **Statement**:
  Given a rooted tree $T = (V, E)$ where each vertex $u$ has weight $w(u) \ge 0$.
  1. Define two DP values for each vertex $u$:
     - $IN[u]$: Maximum weight of an independent set in the subtree rooted at $u$, such that $u$ is included.
     - $OUT[u]$: Maximum weight of an independent set in the subtree rooted at $u$, such that $u$ is excluded.
  2. Write the recurrence relations expressing $IN[u]$ and $OUT[u]$ in terms of $u$'s children.
  3. Prove that evaluating vertices in post-order (bottom-up from leaves to root) solves the problem in $O(|V|)$ time.

<details>
<summary><strong>Hint 1</strong></summary>
If $u \in I$, none of $u$'s children can be in $I$. If $u \notin I$, each child $v$ can independently choose $\max(IN[v], OUT[v])$.
</details>

---

### Exercise 14: Bitmask DP: The Assignment Problem and Held-Karp TSP
- **Difficulty**: `Level 4`
- **Learning Objectives**: Master bitmask state manipulation to reduce $n!$ combinatorial problems to $O(n^2 2^n)$.
- **Prerequisites**: [`theory/fundamentals.md` §8.4](../theory/fundamentals.md)
- **Statement**:
  1. In the Minimum Weight Perfect Matching in bipartite graph $K_{n, n}$ (Assignment Problem), let cost matrix be $C \in \mathbb{R}^{n \times n}$. Define state $DP[mask]$ as the minimum cost to assign the first $k = \text{popcount}(mask)$ workers to the subset of jobs indicated by $mask$. Write the transition and prove the $O(n 2^n)$ complexity.
  2. Contrast this with Held-Karp TSP: why does TSP require tracking the *terminal vertex* $v$ as an explicit second state dimension ($DP[mask][v]$), while the Assignment Problem does not?

<details>
<summary><strong>Hint 1</strong></summary>
In the Assignment problem, which job is assigned to worker $k$ does not affect the cost of assigning worker $k+1$. In TSP, the cost to step to the next city depends critically on which city you are currently standing in!
</details>

---

### Exercise 15: Subset Sum: Dynamic Programming vs. Meet-in-the-Middle Trade-Off
- **Difficulty**: `Level 4`
- **Learning Objectives**: Compare pseudo-polynomial DP with Horowitz-Sahni exponential Meet-in-the-Middle search.
- **Prerequisites**: [`theory/fundamentals.md` §12.1](../theory/fundamentals.md)
- **Statement**:
  Given $n$ integers and target $T$:
  - Approach A (Dynamic Programming): Tabulation in $O(n \cdot T)$ time and $O(T)$ space.
  - Approach B (Meet-in-the-Middle): Split array into two halves of size $n/2$, generate all $2^{n/2}$ subset sums for each half, sort one list, and binary search for target matches in $O(n 2^{n/2})$ time and $O(2^{n/2})$ space.
  1. For $n = 40$ and $T = 1,000,000$, which algorithm is faster? Calculate operations.
  2. For $n = 30$ and $T = 10^{15}$, which algorithm is faster? Calculate operations.
  3. Formulate the general crossover threshold rule.

<details>
<summary><strong>Hint 1</strong></summary>
$2^{20} \approx 10^6$. For (1): $n \cdot T = 4 \times 10^7$, while $n 2^{n/2} \approx 40 \times 10^6 = 4 \times 10^7$. For (2): $T = 10^{15}$ makes DP completely impossible.
</details>

---

## Level 5 — Research-Grade Combinatorial Optimization & Complex Substructures

### Exercise 16: Research Paper Analysis: Adversarial Lower Bound and Boundary Pruning
- **Difficulty**: `Level 5`
- **Learning Objectives**: Deeply analyze the mathematical proofs of the flagship research paper on stratified triangular digraphs.
- **Prerequisites**: [`theory/dag-and-stratified-dp.md`](../theory/dag-and-stratified-dp.md)
- **Statement**:
  1. Reconstruct the adversarial proof demonstrating that any exact algorithm computing the minimum-cost path from apex to base on an $n$-stratum triangular pyramid must take $\Omega(n^2)$ time.
  2. Prove mathematically that if vertex weights are allowed to be negative ($v_{i,j} < 0$), both the Horizontal Monotonicity Lemma and the Boundary Dominance Pruning Theorem collapse. Provide explicit counterexample pyramids for each.
  3. Prove that the two-phase sweep eliminates all cycles without performing a single relaxation step on any vertex more than twice per stratum.

<details>
<summary><strong>Hint 1</strong></summary>
If weights can be negative, a cycle $(i, j) \leftrightarrow (i, j+1)$ could have negative total weight, making looping infinitely profitable.
</details>

---

### Exercise 17: RNA Secondary Structure Prediction (Nussinov's Algorithm)
- **Difficulty**: `Level 5`
- **Learning Objectives**: Formulate and prove Nussinov's interval DP for maximum base-pair matching in molecular biology.
- **Prerequisites**: [`theory/fundamentals.md` §8.3](../theory/fundamentals.md)
- **Statement**:
  An RNA molecule is a string $S = s_1 s_2 \dots s_n$ over $\{A, U, C, G\}$. A valid secondary structure is a set of base pairs $(i, j)$ such that:
  - Watson-Crick pairing: $\{s_i, s_j\} \in \{\{A, U\}, \{C, G\}\}$.
  - No kinks: $j - i > 4$ (at least 4 intervening bases).
  - Non-crossing (pseudoknot-free): If $(i, j)$ and $(k, l)$ are pairs with $i < k$, then either $i < j < k < l$ or $i < k < l < j$.
  1. Formulate the Nussinov recurrence for $OPT[i, j]$, the maximum number of base pairs in the substring $s_i \dots s_j$.
  2. Prove its optimal substructure using an interval decomposition theorem.
  3. What is the time and space complexity?

<details>
<summary><strong>Hint 1</strong></summary>
Either base $j$ is unpaired ($OPT[i, j-1]$) or $j$ pairs with some base $k$ ($i \le k < j - 4$), giving $1 + OPT[i, k-1] + OPT[k+1, j-1]$.
</details>

---

### Exercise 18: Fine-Grained Complexity: Why $O(n^{2-\epsilon})$ Edit Distance Refutes SETH
- **Difficulty**: `Level 5`
- **Learning Objectives**: Understand why Dynamic Programming algorithms for Edit Distance and LCS are conditionally optimal.
- **Prerequisites**: [`theory/fundamentals.md` §14](../theory/fundamentals.md)
- **Statement**:
  For decades, researchers attempted to find an $O(n^{1.99})$ algorithm for Levenshtein Edit Distance. In 2015, Backurs and Indyk published a landmark theorem:
  *If Edit Distance can be solved in $O(n^{2 - \epsilon})$ for any $\epsilon > 0$, then the Strong Exponential Time Hypothesis (SETH) is false (meaning $k$-SAT can be solved in $(2 - \delta)^n$ time).*
  1. State the Strong Exponential Time Hypothesis (SETH).
  2. Explain the high-level construction of the Backurs–Indyk reduction: how a $k$-SAT instance with $N$ variables is partitioned into two sets of $N/2$ variables to form strings of length $n = 2^{N/2}$.
  3. What does this theorem imply about the optimality of the classical $O(m n)$ DP algorithm?

<details>
<summary><strong>Hint 1</strong></summary>
If Edit Distance ran in $O(n^{2-\epsilon})$, the reduction would solve $k$-SAT in $(2^{N/2})^{2-\epsilon} = 2^{N(1 - \epsilon/2)} = (2 - \delta)^N$, shattering the SETH conjecture.
</details>
