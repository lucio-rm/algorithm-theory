# Dynamic Programming — Exercise Set (`problems.md`)

**Module**: `01.04` — Dynamic Programming  
**Scale**: Internal 6-tier pedagogical scale (`Level 0` through `Level 5`).  
**Distribution**: Exactly 15 exercises (1 Level 0, 1 Level 1, 5 Level 2, 5 Level 4, 3 Level 5).  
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

## Level 1 — Standard Baseline Implementation

### Exercise 2: Baseline Implementation: Levenshtein Edit Distance with 2-Row Memory Compression
- **Difficulty**: `Level 1`
- **Learning Objectives**: Implement the canonical 2D sequence alignment DP, trace operations, and optimize auxiliary memory from $O(m \cdot n)$ to $O(\min(m, n))$ using a 2-row rolling buffer.
- **Prerequisites**: [`theory/fundamentals.md` §7.2, §8.2](../theory/fundamentals.md)
- **Statement**:
  Let string $X$ have length $m$ and string $Y$ have length $n$. The elementary operations are Insertion (cost 1), Deletion (cost 1), and Replacement (cost 1 if characters differ, cost 0 if identical).
  1. Write the 2D dynamic programming recurrence for $D[i][j] = \text{dist}(X[1 \dots i], Y[1 \dots j])$.
  2. Compute the complete edit distance table for $X = \text{"SATURDAY"}$ and $Y = \text{"SUNDAY"}$, stating the resulting minimum edit cost.
  3. Formulate the state invariant proving that computing row $i$ depends strictly on row $i-1$, and provide an implementation using only two rolling rows of size $O(\min(m, n))$.

<details>
<summary><strong>Hint 1</strong></summary>
When $X[i] == Y[j]$, $D[i][j] = D[i-1][j-1]$. Otherwise, $D[i][j] = 1 + \min(D[i-1][j], D[i][j-1], D[i-1][j-1])$.
For space optimization, `prev` stores row $i-1$ and `curr` stores row $i$.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving

### Exercise 3: Matrix Chain Multiplication ($O(n^3)$ Interval DP)
- **Difficulty**: `Level 2`
- **Learning Objectives**: Execute the $O(n^3)$ interval DP table evaluation ordered by subchain length $l$, and reconstruct the optimal parenthesization tree.
- **Prerequisites**: [`theory/fundamentals.md` §8.3, §10.2](../theory/fundamentals.md)
- **Statement**:
  We are given 4 matrices with dimension sequence $P = \langle 10, 20, 5, 15, 30 \rangle$:
  - $A_1: 10 \times 20$
  - $A_2: 20 \times 5$
  - $A_3: 5 \times 15$
  - $A_4: 15 \times 30$
  1. Fill the $4 \times 4$ cost matrix $M[i][j]$ and the split pointer matrix $S[i][j]$ iterating over chain lengths $l = 2, 3, 4$.
  2. What is the minimum number of scalar multiplications?
  3. Reconstruct the optimal parenthesization using split matrix $S$.

<details>
<summary><strong>Hint 1</strong></summary>
Iterate subchain length $l = 2, 3, 4$. For $l=2$: $M[1][2] = 10 \times 20 \times 5 = 1000$; $M[2][3] = 20 \times 5 \times 15 = 1500$; $M[3][4] = 5 \times 15 \times 30 = 2250$.
</details>

---

### Exercise 4: The Coin Change Family: Minimum Coins vs. Total Ways
- **Difficulty**: `Level 2`
- **Learning Objectives**: Formulate two distinct DP problems on the same input domain, distinguishing minimization from order-independent counting.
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

### Exercise 5: Kadane's Algorithm as 1D Dynamic Programming
- **Difficulty**: `Level 2`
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

### Exercise 6: Weighted Interval Scheduling in $O(n \log n)$ via Binary Search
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

### Exercise 7: House Robber on Linear and Circular Topologies
- **Difficulty**: `Level 2`
- **Learning Objectives**: Solve independent sets on paths and cycle graphs via linear DP and problem decomposition.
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

## Level 4 — Rigorous Mathematical Proofs, Hardness, & Structural Invariants

### Exercise 8: Formal Proof of the Knapsack 1D Reverse Loop Invariant (0/1 vs. Unbounded)
- **Difficulty**: `Level 4`
- **Learning Objectives**: Prove mathematically why the backwards iteration loop preserves the 0/1 constraint, and why forward iteration solves unbounded knapsack.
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

### Exercise 9: Optimal String / Rod Cutting with Variable Fragment Costs
- **Difficulty**: `Level 4`
- **Learning Objectives**: Formulate an interval DP on cutting locations and analyze optimal parenthesization complexity.
- **Prerequisites**: [`theory/fundamentals.md` §8.3](../theory/fundamentals.md)
- **Statement**:
  A string of length $L$ must be cut at $m$ given positions $0 < c_1 < c_2 < \dots < c_m < L$. The cost of making a cut on a string fragment of length $len$ is $len$. We want to find the order of cuts that minimizes total cost.
  1. Define boundary sentinels $c_0 = 0$ and $c_{m+1} = L$.
  2. Formulate the interval DP state $Cost[i][j]$ for cutting the fragment between cut points $c_i$ and $c_j$.
  3. Prove the optimal substructure and determine the exact runtime and space complexity.

<details>
<summary><strong>Hint 1</strong></summary>
Making the first cut inside fragment $(c_i, c_j)$ at cut $c_k$ ($i < k < j$) incurs cost $(c_j - c_i) + Cost[i][k] + Cost[k][j]$.
</details>

---

### Exercise 10: Optimal Binary Search Trees (OBST) & Knuth's Monotonicity Optimization
- **Difficulty**: `Level 4`
- **Learning Objectives**: Derive the $O(n^3)$ interval dynamic programming formulation for Optimal BSTs and prove Knuth's $O(n^2)$ speedup via quadrangle inequality.
- **Prerequisites**: [`theory/fundamentals.md` §8.3, §10.2](../theory/fundamentals.md)
- **Statement**:
  Given sorted keys $k_1 < k_2 < \dots < k_n$ with search probabilities $p_1, \dots, p_n$ and dummy keys $d_0, \dots, d_n$ with unsuccessful probabilities $q_0, \dots, q_n$:
  1. Formulate the expected search cost of a binary search tree.
  2. Define the subproblem $e[i, j]$ for keys $k_i \dots k_j$ and derive the Bellman recurrence.
  3. State Knuth's Monotonicity Optimization: prove how the property $r[i, j-1] \le r[i, j] \le r[i+1, j]$ bounds the split search, reducing total time from $O(n^3)$ to $O(n^2)$.

<details>
<summary><strong>Hint 1</strong></summary>
When key $k_r$ is chosen as the root of subproblem $(i, j)$, every node in the left and right subtrees increases its depth by 1, adding $\sum_{m=i}^j p_m + \sum_{m=i-1}^j q_m$ to the total cost.
</details>

---

### Exercise 11: Minimax Coin Game from Both Ends
- **Difficulty**: `Level 4`
- **Learning Objectives**: Model zero-sum two-player sequential games via minimax interval dynamic programming and prove parity invariants.
- **Prerequisites**: [`theory/fundamentals.md` §8.3](../theory/fundamentals.md)
- **Statement**:
  An array of coins $A = [c_1, \dots, c_n]$ of even length $n$ lies in a line. Two players take turns. In each turn, a player may pick either the leftmost coin or the rightmost coin from the remaining line. Both players play optimally to maximize their own total coin value.
  1. Formulate the DP recurrence $V[i][j]$ representing the maximum value the *first player* can secure from the remaining segment $A[i \dots j]$.
  2. Why does the recurrence take a $\min$ over the opponent's responses?
  3. Prove that the first player can always collect at least as much as the second player on any even-length array.

<details>
<summary><strong>Hint 1</strong></summary>
If you pick $A[i]$, the opponent will leave you with $\min(V[i+2][j], V[i+1][j-1])$. If you pick $A[j]$, opponent leaves $\min(V[i+1][j-1], V[i][j-2])$.
For part (3), consider the sum of coins at odd indices versus even indices.
</details>

---

### Exercise 12: Maximum Weight Independent Set on Trees (Tree DP in $\Theta(n)$)
- **Difficulty**: `Level 4`
- **Learning Objectives**: Design a post-order tree DP with two states per node and prove linear time complexity on arbitrary trees.
- **Prerequisites**: [`theory/fundamentals.md` §8](../theory/fundamentals.md)
- **Statement**:
  Given a rooted tree $T = (V, E)$ where each vertex $u$ has weight $w(u) \ge 0$.
  1. Define two DP values for each vertex $u$:
     - $IN[u]$: Maximum weight of an independent set in the subtree rooted at $u$, such that $u$ is included.
     - $OUT[u]$: Maximum weight of an independent set in the subtree rooted at $u$, such that $u$ is excluded.
  2. Write the recurrence relations expressing $IN[u]$ and $OUT[u]$ in terms of $u$'s children.
  3. Prove that evaluating vertices in post-order (bottom-up from leaves to root) solves the problem in $\Theta(|V|)$ time.

<details>
<summary><strong>Hint 1</strong></summary>
If $u \in I$, none of $u$'s children can be in $I$. If $u \notin I$, each child $v$ can independently choose $\max(IN[v], OUT[v])$.
</details>

---

## Level 5 — Research Frontier Challenge / State-of-the-Art / Open Barriers

### Exercise 13: Bitmask DP: Minimum Weight Bipartite Matching vs. Held-Karp TSP ($O(n^2 2^n)$)
- **Difficulty**: `Level 5`
- **Learning Objectives**: Master bitmask state manipulation to reduce $n!$ combinatorial search to $O(n^2 2^n)$ and understand when state space collapses.
- **Prerequisites**: [`theory/fundamentals.md` §8.4](../theory/fundamentals.md)
- **Statement**:
  1. In the Minimum Weight Perfect Matching in bipartite graph $K_{n, n}$ (Assignment Problem), let cost matrix be $C \in \mathbb{R}^{n \times n}$. Define state $DP[mask]$ as the minimum cost to assign the first $k = \text{popcount}(mask)$ workers to the subset of jobs indicated by $mask$. Write the transition and prove the $O(n 2^n)$ complexity.
  2. Contrast this with Held-Karp TSP: why does TSP require tracking the *terminal vertex* $v$ as an explicit second state dimension ($DP[mask][v]$), while the Assignment Problem does not?
  3. Show how the Held-Karp recurrence evaluates in topological order of mask cardinality, achieving $O(n^2 2^n)$ time and $O(n 2^n)$ auxiliary space.

<details>
<summary><strong>Hint 1</strong></summary>
In the Assignment problem, which job is assigned to worker $k$ does not affect the cost of assigning worker $k+1$. In TSP, the cost to step to the next city depends critically on which city you are currently standing in!
</details>

---

### Exercise 14: Flagship Research Analysis: Adversarial $\Omega(n^2)$ Lower Bound, Boundary Dominance Pruning, and Data-Invariance Asymmetry in Stratified Triangular Digraphs
- **Difficulty**: `Level 5`
- **Learning Objectives**: Deeply analyze the mathematical proofs of the flagship research paper on stratified triangular digraphs, including lower bounds, pruning, and negative-weight collapse.
- **Prerequisites**: [`theory/dag-and-stratified-dp.md`](../theory/dag-and-stratified-dp.md)
- **Statement**:
  1. Reconstruct the adversarial proof demonstrating that any exact algorithm computing the minimum-cost path from apex to base on an $n$-stratum triangular pyramid must take $\Omega(n^2)$ time in the comparison-query model.
  2. Prove mathematically that if vertex weights are allowed to be negative ($v_{i,j} < 0$), both the Horizontal Monotonicity Lemma and the Boundary Dominance Pruning Theorem collapse. Provide explicit counterexample pyramids for each.
  3. Prove that the two-phase sweep (Right-to-Left followed by Left-to-Right) computes the exact shortest path in $\Theta(n^2)$ time while eliminating cycles without performing more than two relaxations per stratum.

<details>
<summary><strong>Hint 1</strong></summary>
If weights can be negative, a cycle $(i, j) \leftrightarrow (i, j+1)$ could have negative total weight, making looping infinitely profitable. Furthermore, the adversary can hide an infinitesimally small weight in any of the $n(n+1)/2$ cells that an algorithm skips.
</details>

---

### Exercise 15: Fine-Grained Complexity: Why $O(n^{2-\epsilon})$ Edit Distance Refutes SETH (Backurs-Indyk 2015)
- **Difficulty**: `Level 5`
- **Learning Objectives**: Master fine-grained complexity and understand why Dynamic Programming algorithms for Edit Distance and LCS are conditionally optimal.
- **Prerequisites**: [`theory/fundamentals.md` §1.1, §14](../theory/fundamentals.md)
- **Statement**:
  For decades, researchers attempted to find an $O(n^{1.99})$ algorithm for Levenshtein Edit Distance. In 2015, Backurs and Indyk published a landmark theorem:
  *If Edit Distance can be solved in $O(n^{2 - \epsilon})$ for any $\epsilon > 0$, then the Strong Exponential Time Hypothesis (SETH) is false (meaning $k$-SAT can be solved in $(2 - \delta)^n$ time).*
  1. State the Strong Exponential Time Hypothesis (SETH) and its parameterization over clause size $k$.
  2. Explain the high-level construction of the Backurs–Indyk reduction: how a $k$-SAT instance with $N$ variables is partitioned into two sets of $N/2$ variables to form strings of length $n = 2^{N/2}$.
  3. What does this theorem imply about the optimality of the classical $O(m n)$ DP algorithm, and how does it prevent algorithmic breakthroughs in the worst case?

<details>
<summary><strong>Hint 1</strong></summary>
If Edit Distance ran in $O(n^{2-\epsilon})$, the reduction would solve $k$-SAT in $(2^{N/2})^{2-\epsilon} = 2^{N(1 - \epsilon/2)} = (2 - \delta)^N$, shattering the SETH conjecture.
</details>
