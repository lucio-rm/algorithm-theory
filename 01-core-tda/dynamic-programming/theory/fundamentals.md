# Dynamic Programming: Mathematical Foundations, State Invariants, and Canonical Pillars

**Module**: `01.04` — Dynamic Programming  
**Stage**: [`01-core-tda`](../README.md)  
**Prerequisites**: [`00.1 Mathematical Foundations`](../../../00-prerequisites/mathematical-foundations/README.md), [`00.2 Core Data Structures`](../../../00-prerequisites/data-structures/README.md), [`00.3 Graph Foundations`](../../../00-prerequisites/graph-foundations/README.md), [`01.01 Divide and Conquer`](../../divide-and-conquer/README.md)

---

## 1. Motivation

In Divide and Conquer, a problem is partitioned into *independent* subproblems, each solved recursively, and combined in polynomial time. However, in a vast class of combinatorial problems, recursive subproblems are **not** independent: naive recursion solves identical subproblems an exponential number of times.

**Dynamic Programming (DP)**, pioneered by Richard Bellman in the 1950s, solves every distinct subproblem **exactly once**, caching its result in a structured memory table (or DAG) for instant retrieval. Where brute force requires astronomical runtimes ($2^n$, $n!$), Dynamic Programming achieves polynomial bounds ($O(n^2)$, $O(n^3)$, $O(n W)$) by exploiting two fundamental structural properties:
1. **Optimal Substructure**: An optimal solution to an instance contains within it optimal solutions to its sub-instances.
2. **Overlapping Subproblems**: The recursive space of subproblems is small (polynomial in the input size), and identical subproblems are queried repeatedly.

```mermaid
flowchart TD
    Problem["Optimization Problem"] --> Sub{"Does it possess\nOptimal Substructure?"}
    Sub -- "No" --> Heuristic["Backtracking / Branch-and-Bound (01.03)"]
    Sub -- "Yes" --> Overlap{"Are subproblems\noverlapping?"}
    Overlap -- "No (Independent)" --> DC["Divide and Conquer (01.01)\n(e.g., MergeSort, FFT)"]
    Overlap -- "Yes (Re-used)" --> GreedyCheck{"Does a locally optimal\nchoice always suffice?"}
    GreedyCheck -- "Yes" --> Greedy["Greedy Paradigm (01.02)\n(e.g., Interval Scheduling, MST)"]
    GreedyCheck -- "No" --> DP["Dynamic Programming (01.04)\n(Tabulation or Memoization)"]
```

### 1.1 Historical Genesis and Foundational Breakthroughs

The mathematical paradigm of Dynamic Programming was forged across decades of breakthroughs addressing multi-stage decision processes, sequence alignment, and combinatorial hardness:

- **1953–1957 — Richard Bellman (RAND Corporation & Princeton)**: While working on multi-stage decision processes at the RAND Corporation under an Air Force contract, Bellman sought an umbrella term for sequential decision problems that would survive political scrutiny. As Bellman recounted in his autobiography (*Eye of the Hurricane*, 1984), the Secretary of Defense Charles Wilson had an intense distaste for mathematical research. Bellman selected "dynamic" because it conveyed time-varying multistage processes, and "programming" because in 1950s mathematical jargon it denoted planning/scheduling (as in linear programming). Bellman formalized the paradigm in his seminal 1957 treatise *Dynamic Programming*, establishing the **Principle of Optimality** and the recursive Bellman optimality equations.
- **1962 — Michael Held & Richard Karp (Bitmask DP for TSP)**: In their landmark paper *"A Dynamic Programming Approach to Sequencing Problems"*, Held and Karp demonstrated that NP-hard permutation problems such as the Traveling Salesperson Problem (TSP) and machine scheduling, requiring $\Omega(n!)$ naive enumeration, could be solved in $O(n^2 2^n)$ time and $O(n 2^n)$ space. By indexing states by a subset bitmask $S \subseteq V$ and current endpoint $v \in S$, they founded the field of exponential-space bitmask dynamic programming.
- **1966 — Vladimir Levenshtein (Binary Codes & Edit Distance)**: Investigating binary codes capable of correcting deletions and insertions in *"Binary codes capable of correcting deletions, insertions, and reversals"* (Soviet Physics Doklady), Levenshtein formulated the metric distance between strings under elementary mutations. This was soon generalized into dynamic programming sequence alignment by Needleman–Wunsch (1970) for global alignment and Smith–Waterman (1981) for local alignment in bioinformatics.
- **1980 — Ruth Nussinov et al. (RNA Secondary Structure Prediction)**: In *"Fast algorithm for predicting the secondary structure of single-stranded RNA"*, Nussinov introduced interval DP over nucleic acid sequences. By decomposing loop folding over intervals $[i, j]$ based on Watson-Crick and wobble base pairs ($A-U$, $C-G$, $G-U$), Nussinov created the foundational dynamic programming architecture for computational structural biology.
- **2007 — Shai Avidan & Ariel Shamir (Content-Aware Image Resizing / Seam Carving)**: In *"Seam Carving for Content-Aware Image Resizing"* (ACM SIGGRAPH 2007), Avidan and Shamir demonstrated the geometric power of 2D dynamic programming. By defining image energy via gradient magnitude and computing cumulative minimum-energy 8-connected vertical and horizontal paths via DAG DP, they revolutionized computer vision with aspect-ratio modification that preserves salient image features.
- **2015 — Arturs Backurs & Piotr Indyk (SETH Hardness of Edit Distance)**: In *"Edit Distance Cannot Be Computed in Strongly Subquadratic Time (unless SETH is false)"* (STOC 2015), Backurs and Indyk established that the $O(n^2)$ dynamic programming bound for edit distance is essentially optimal: any algorithm running in $O(n^{2-\epsilon})$ time for $\epsilon > 0$ would refute the Strong Exponential Time Hypothesis (SETH), cementing the conditional optimality of classic DP sequence algorithms.

---

## 2. Mathematical Foundations: The DAG Formulation of Bellman's Principle

### 2.1 The Principle of Optimality

> **Bellman's Principle of Optimality (1957)**:  
> *An optimal policy has the property that whatever the initial state and initial decision are, the remaining decisions must constitute an optimal policy with regard to the state resulting from the first decision.*

Mathematically, let $\mathcal{S}$ be the finite set of subproblem states, and let $V: \mathcal{S} \to \mathbb{R}$ denote the optimal value function. The **Bellman Optimality Equation** takes the recursive form:
$$V(s) = \min_{a \in \mathcal{A}(s)} \big\{ c(s, a) + \sum_{s' \in \mathcal{S}} P(s' \mid s, a) \, V(s') \big\}$$
In deterministic combinatorial settings, this simplifies to taking the extremum over a finite set of transitions:
$$V(s) = \min_{s' \in \text{Pred}(s)} \big\{ V(s') + \text{cost}(s', s) \big\}$$

### 2.2 Dynamic Programming as Shortest Path on a DAG

Every dynamic programming formulation can be rigorously interpreted as computing the **shortest (or longest) path on a Directed Acyclic Graph (DAG)** $\mathcal{G} = (\mathcal{V}, \mathcal{E})$:
1. **Vertices $\mathcal{V}$**: Represent subproblem states.
2. **Directed Edges $\mathcal{E}$**: Represent valid transitions from smaller subproblems to larger subproblems.
3. **Edge Weights $w(u, v)$**: Represent the incremental cost or benefit incurred by the decision transition.
4. **Aciclicity**: Because state transitions respect a well-defined topological order (e.g., increasing prefix length $i$, increasing interval length $l$, or increasing bitmask size), $\mathcal{G}$ contains **no directed cycles**.

By computing a **topological sort** of the state graph, DP evaluates each state $s \in \mathcal{V}$ in linear time:
$$T = \sum_{s \in \mathcal{V}} \text{deg}^-(s) = \Theta(|\mathcal{V}| + |\mathcal{E}|)$$

---

## 3. Intuition Through a Small Example: Longest Increasing Subsequence (LIS)

Given array $A = [10, 9, 2, 5, 3, 7, 101, 18]$:
We wish to find the length of the longest strictly increasing subsequence.

1. **State Definition**: Let $L[i]$ be the length of the longest increasing subsequence that ends strictly at index $i$.
2. **Base Case**: Every single element is an increasing subsequence of length 1: $L[i] = 1$.
3. **Recurrence Relation**:
   $$L[i] = 1 + \max \big( \{ L[j] \mid 0 \le j < i \text{ and } A[j] < A[i] \} \cup \{0\} \big)$$
4. **Trace**:
   - $A[0] = 10 \implies L[0] = 1$
   - $A[1] = 9 \implies L[1] = 1$
   - $A[2] = 2 \implies L[2] = 1$
   - $A[3] = 5 \implies \max(L[2]) + 1 = 2$ (subsequence $[2, 5]$)
   - $A[4] = 3 \implies \max(L[2]) + 1 = 2$ (subsequence $[2, 3]$)
   - $A[5] = 7 \implies \max(L[2], L[3], L[4]) + 1 = 3$ (subsequence $[2, 5, 7]$)
   - $A[6] = 101 \implies \max(L[0 \dots 5]) + 1 = 4$ (subsequence $[2, 5, 7, 101]$)
   - $A[7] = 18 \implies \max(L[0 \dots 5]) + 1 = 4$ (subsequence $[2, 5, 7, 18]$)
5. **Global Optimum**: $\max_{i} L[i] = 4$.

Total transitions evaluated: $\sum_{i=0}^{n-1} i = \frac{n(n-1)}{2} = \Theta(n^2)$.
*(Note: Patience sorting with binary search improves this to $O(n \log n)$, as shown in §8).*

---

## 4. Naive Approaches across Canonical DP Domains

| Problem | Naive Recursive Search | Complexity | Repeated Subproblem Pathology |
| :--- | :--- | :--- | :--- |
| **Fibonacci Numbers** | $F(n) = F(n-1) + F(n-2)$ | $\Theta(\phi^n) \approx \Theta(1.618^n)$ | $F(n-2)$ is computed independently inside both branches |
| **0/1 Knapsack** | Include/Exclude each item | $\Theta(2^n)$ | States with identical remaining capacity $W$ explored thousands of times |
| **Edit Distance** | Branch on Insert/Delete/Replace | $\Theta(3^{\max(m, n)})$ | Matching prefixes $(i, j)$ evaluated over and over |
| **Matrix Chain Mult.** | Try all binary parenthesizations | $\Theta(\text{Catalan}(n)) \approx \Theta(4^n / n^{1.5})$ | Subchains $A_i \dots A_j$ re-parenthesized exponentially |
| **Travelling Salesperson** | Permutations of vertices | $\Theta(n!)$ | Paths visiting same subset $S$ with same ending vertex $u$ repeated |

---

## 5. Why Naive Approaches Fail: Subproblem Explosion

Consider the recursion tree for the 0/1 Knapsack Problem with $n = 50$ items and capacity $W = 1000$.
A recursive function `knapsack(i, rem_w)` generates a binary tree of depth 50.
The total number of leaves is $2^{50} \approx 1.125 \times 10^{15}$.
At 1 billion operations per second, naive recursion runs for **13 days**.

However, observe the distinct argument pairs $(i, \text{rem\_w})$:
- $i \in \{0, 1, \dots, 50\}$ (51 values)
- $\text{rem\_w} \in \{0, 1, \dots, 1000\}$ (1001 values)
The total number of **distinct states** is at most $51 \times 1001 = 51,051$.
Naive recursion visits $1.125 \times 10^{15}$ nodes to solve only $51,051$ unique subproblems—computing the exact same state an average of **22 billion times**!

Dynamic Programming tabulates these $51,051$ states in an array, solving the entire problem in under **5 milliseconds**.

---

## 6. Formal Problem Definitions

### 6.1 0/1 Knapsack Problem
Given $n$ items with values $v_i > 0$ and integer weights $w_i > 0$, and knapsack capacity $W \in \mathbb{Z}^+$:
$$\max \sum_{i=1}^n v_i x_i \quad \text{subject to} \quad \sum_{i=1}^n w_i x_i \le W, \quad x_i \in \{0, 1\}$$

### 6.2 Sequence Alignment / Edit Distance (Levenshtein)
Given two strings $X = x_1 \dots x_m$ and $Y = y_1 \dots y_n$ over alphabet $\Sigma$, find the minimum cost sequence of insertions, deletions, and substitutions to transform $X$ into $Y$.

### 6.3 Matrix Chain Multiplication
Given a sequence of matrices $\langle A_1, A_2, \dots, A_n \rangle$ where matrix $A_i$ has dimension $p_{i-1} \times p_i$, parenthesize the product $A_1 A_2 \dots A_n$ to minimize the total number of scalar multiplications.

### 6.4 Stratified Planar Digraph Optimization with Horizontal Cycles
Given an $n$-layer triangular pyramid with $N = n(n+1)/2$ vertices with downward directed edges and intra-layer bidirectional horizontal edges ($(i, j) \leftrightarrow (i, j+1)$), find the minimum cost path from apex $(0, 0)$ to the base. *(Full flagship research analysis detailed in [`theory/dag-and-stratified-dp.md`](dag-and-stratified-dp.md))*.

---

## 7. Algorithmic Models and Invariants

### 7.1 Top-Down Memoization vs. Bottom-Up Tabulation

```
┌─────────────────────────────────┬─────────────────────────────────┐
│     Top-Down (Memoization)      │      Bottom-Up (Tabulation)     │
├─────────────────────────────────┼─────────────────────────────────┤
│ • Natural recursive formulation │ • Iterative loops, no recursion │
│ • Evaluates only REACHABLE      │ • Evaluates entire table        │
│   states (sparse subproblem DAG)│   (dense subproblem DAG)        │
│ • Stack overhead / recursion    │ • Optimal cache locality &      │
│   depth limits in Python        │   vectorization friendly        │
│ • Harder to optimize space      │ • Space optimizable to O(n) or  │
│                                 │   O(W) via rolling arrays       │
└─────────────────────────────────┴─────────────────────────────────┘
```

### 7.2 Space Optimization: Rolling Arrays and In-Place Updates
When evaluating a DP recurrence where row $i$ depends strictly on row $i-1$:
$$DP[i][j] = f(DP[i-1][j], DP[i-1][j - w_i])$$
we do not need to preserve all $n$ rows in memory.
1. **Two-Row Rolling Buffer**: Keep only `prev_row` and `curr_row`. Space drops from $O(n W)$ to $O(W)$.
2. **Single-Row In-Place Overwrite**:
   In 0/1 Knapsack, if we iterate capacity $w$ **backwards** from $W$ down to $w_i$:
   $$DP[w] = \max(DP[w], DP[w - w_i] + v_i)$$
   the cell $DP[w - w_i]$ still holds the value from iteration $i-1$ because it has not yet been overwritten! Space drops to a single array of size $W + 1$.

> [!CAUTION]
> **The Knapsack Direction Trap**: If you iterate $w$ *forwards* from $w_i$ up to $W$, $DP[w - w_i]$ has already been updated with item $i$. This solves the **Unbounded Knapsack Problem** (items can be picked an infinite number of times) rather than 0/1 Knapsack!

---

## 8. Algorithm Construction across Canonical Pillars

### 8.1 Pillar 1: 0/1 Knapsack with $O(W)$ Space
```python
def knapsack_01_optimized(values, weights, W):
    dp = [0] * (W + 1)
    for v, w in zip(values, weights):
        for cap in range(W, w - 1, -1):  # REVERSE ITERATION IS CRUCIAL
            dp[cap] = max(dp[cap], dp[cap - w] + v)
    return dp[W]
```

### 8.2 Pillar 2: Edit Distance (Levenshtein Distance)
State $E[i][j]$: minimum edit distance between prefix $X[1 \dots i]$ and $Y[1 \dots j]$.
$$E[i][j] = \begin{cases}
    i & \text{if } j = 0 \\
    j & \text{if } i = 0 \\
    E[i-1][j-1] & \text{if } X[i] = Y[j] \\
    1 + \min(E[i-1][j], \; E[i][j-1], \; E[i-1][j-1]) & \text{if } X[i] \ne Y[j]
\end{cases}$$
Time Complexity: $\Theta(m n)$. Space Complexity: $\Theta(\min(m, n))$ with rolling row.

### 8.3 Pillar 3: Matrix Chain Multiplication (Interval DP)
State $M[i][j]$: minimum scalar multiplications to compute $A_i \dots A_j$ ($1 \le i \le j \le n$).
$$M[i][j] = \begin{cases}
    0 & \text{if } i = j \\
    \min_{i \le k < j} \big( M[i][k] + M[k+1][j] + p_{i-1} p_k p_j \big) & \text{if } i < j
\end{cases}$$
Loop order: outer loop by chain length $l = 2 \dots n$, inner loop by start index $i = 1 \dots n - l + 1$.
Time Complexity: $\Theta(n^3)$. Space Complexity: $\Theta(n^2)$.

### 8.4 Pillar 4: Bitmask DP (Held-Karp Traveling Salesperson Problem)
State $C(S, v)$: minimum cost of a path starting at vertex $0$, visiting all vertices in subset $S \subseteq V$, and terminating at vertex $v \in S$.
$$C(S, v) = \min_{u \in S \setminus \{v\}} \big( C(S \setminus \{v\}, u) + \text{dist}(u, v) \big)$$
Time Complexity: $O(n^2 2^n)$. (Drastic improvement over naive $O(n!)$ search).

### 8.5 Pillar 5: Stratified Triangular DP with Horizontal Cycles
State decomposition into two monotonic sweeps:
1. Phase 1 (Right-to-Left $\mathcal{OPT}^*$): captures downward and leftward horizontal steps.
2. Phase 2 (Left-to-Right $\mathcal{OPT}$): consolidates global minimum using left neighbor.
Boundary dominance theorem prunes corner states $(i, 0)$ and $(i, i)$.
Time Complexity: $\Theta(N) = \Theta(n^2)$ (eliminating Dijkstra's $O(n^2 \log n)$).
Space Complexity: $\Theta(n)$ scalar with rolling array, $\Theta(n^2)$ staggered matrix for reconstruction.
*(See [`dag-and-stratified-dp.md`](dag-and-stratified-dp.md) for full mathematical treatise).*

---

## 9. Reference Python Implementation

See [`python/dynamic_programming.py`](../python/dynamic_programming.py) for the complete runnable suite featuring:
- 0/1 Knapsack with table tabulation and in-place rolling array.
- Longest Common Subsequence (LCS) and Levenshtein Edit Distance with path reconstruction.
- Matrix Chain Multiplication with parenthesization tree reconstruction.
- Longest Increasing Subsequence (LIS) in both $O(n^2)$ and $O(n \log n)$ patience sorting.
- Triangular Pyramid DP with bidirectional horizontal relaxation, corner dominance pruning, and Dijkstra benchmark.

---

## 10. Rigorous Correctness Proofs

### 10.1 Cut-and-Paste Proof of Optimal Substructure

**Theorem 10.1**: Let $P^* = \langle v_0, v_1, \dots, v_k \rangle$ be a shortest path from $v_0$ to $v_k$ in graph $G$. Then for any intermediate vertices $i, j$ with $0 \le i < j \le k$, the subpath $P_{ij}^* = \langle v_i, v_{i+1}, \dots, v_j \rangle$ is a shortest path from $v_i$ to $v_j$.

**Proof**:
Suppose for contradiction that $P_{ij}^*$ is not a shortest path from $v_i$ to $v_j$.
Then there exists an alternative path $P'_{ij}$ from $v_i$ to $v_j$ such that:
$$\text{cost}(P'_{ij}) < \text{cost}(P_{ij}^*)$$
Construct a new candidate path $P_{\text{new}}$ from $v_0$ to $v_k$ by cutting out $P_{ij}^*$ and pasting $P'_{ij}$ in its place:
$$P_{\text{new}} = \langle v_0, \dots, v_i \rangle \circ P'_{ij} \circ \langle v_j, \dots, v_k \rangle$$
The cost of $P_{\text{new}}$ is:
$$\text{cost}(P_{\text{new}}) = \text{cost}(v_0 \to v_i) + \text{cost}(P'_{ij}) + \text{cost}(v_j \to v_k) < \text{cost}(v_0 \to v_i) + \text{cost}(P_{ij}^*) + \text{cost}(v_j \to v_k) = \text{cost}(P^*)$$
This implies $\text{cost}(P_{\text{new}}) < \text{cost}(P^*)$, contradicting the assumption that $P^*$ was a shortest path.
Therefore, $P_{ij}^*$ must be a shortest path. $\blacksquare$

### 10.2 Proof of Correctness for Matrix Chain Multiplication

**Theorem 10.2**: The recurrence $M[i][j] = \min_{i \le k < j} (M[i][k] + M[k+1][j] + p_{i-1} p_k p_j)$ correctly computes the minimum number of scalar multiplications for the product $A_i \dots A_j$.

**Proof by Strong Induction on chain length $l = j - i + 1$**:
- *Base Case ($l = 1$, $i = j$)*: A single matrix requires 0 multiplications. $M[i][i] = 0$, which is exact.
- *Inductive Step*: Assume that for all subchains of length $l' < l$, $M[a][b]$ is exact.
  In any valid parenthesization of $A_i \dots A_j$, the final matrix multiplication must split the chain at some index $k \in \{i, \dots, j-1\}$:
  $$(A_i \dots A_k) \times (A_{k+1} \dots A_j)$$
  The left product has dimension $p_{i-1} \times p_k$, and the right product has dimension $p_k \times p_j$.
  Performing the final multiplication costs exactly $p_{i-1} p_k p_j$ scalar operations.
  By the induction hypothesis, the optimal costs to produce the left and right factors are $M[i][k]$ and $M[k+1][j]$ respectively (since both have length strictly $< l$).
  The minimum cost across all possible final split positions $k$ is therefore $\min_{i \le k < j} (M[i][k] + M[k+1][j] + p_{i-1} p_k p_j)$.
  Because this takes the infimum over all exhaustive split choices, $M[i][j]$ is globally optimal. $\blacksquare$

---

## 11. Complexity Analysis Summary

| Algorithm | State Space $\lvert \mathcal{V} \rvert$ | Transitions per State | Time Complexity | Auxiliary Space (Naive) | Auxiliary Space (Optimized) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **0/1 Knapsack** | $n \times W$ | 2 | $\Theta(n W)$ | $\Theta(n W)$ | $\Theta(W)$ (In-place reverse) |
| **Unbounded Knapsack** | $W$ | $n$ | $\Theta(n W)$ | $\Theta(W)$ | $\Theta(W)$ (Forward iteration) |
| **Longest Common Subseq.** | $m \times n$ | 3 | $\Theta(m n)$ | $\Theta(m n)$ | $\Theta(\min(m, n))$ (Rolling) |
| **Edit Distance (Levenshtein)**| $m \times n$ | 3 | $\Theta(m n)$ | $\Theta(m n)$ | $\Theta(\min(m, n))$ (Rolling) |
| **Matrix Chain Multiplication**| $n^2 / 2$ | $\Theta(n)$ | $\Theta(n^3)$ | $\Theta(n^2)$ | $\Theta(n^2)$ |
| **Longest Increasing Subseq.**| $n$ | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n)$ | $\Theta(n \log n)$ (Patience) |
| **Held-Karp TSP** | $n 2^n$ | $\Theta(n)$ | $\Theta(n^2 2^n)$ | $\Theta(n 2^n)$ | $\Theta(n 2^n)$ |
| **Stratified Triangular DP** | $n^2 / 2 = N$ | 2 sweeps of $O(1)$ | $\Theta(n^2) = \Theta(N)$| $\Theta(n^2)$ | $\Theta(n)$ (Rolling row) |

---

## 12. Limitations, Counterexamples, and Classic Traps

### 12.1 The Pseudo-Polynomial Complexity Trap
Students often mistakenly classify 0/1 Knapsack's $O(n W)$ bound as "polynomial time."
In computational complexity, input size is measured in **number of bits**.
The integer $W$ requires $\beta = \lceil \log_2(W + 1) \rceil$ bits to encode.
Thus, $W = 2^\beta$ is **exponential in the input length**.
Hence $O(n W) = O(n \cdot 2^\beta)$ is **pseudo-polynomial**. When $W \approx 2^n$, dynamic programming runs in $O(n 2^n)$, identical to brute force.

### 12.2 Missing State Dimensions
If subproblem future choices depend on an additional constraint not included in the state tuple, optimal substructure is violated.
*Example*: Longest Simple Path on a general graph cannot be solved via $DP[u]$ because visiting vertex $u$ constrains which vertices remain available later. The set of visited vertices must be tracked, exploding state size to $2^n$.

### 12.3 Off-by-One in Rolling Array Dependencies
When compressing a 2D table $DP[i][j]$ into a 1D array $DP[j]$:
If $DP[i][j]$ depends on $DP[i-1][j-1]$ (as in Edit Distance), updating $DP[j]$ in-place overwrites $DP[i-1][j]$, destroying the value needed by $DP[j+1]$ in the same row.
*Correction*: Store `dp[j-1]` in a temporary scalar variable `prev_diag` before overwriting.

---

## 13. Advanced Dynamic Programming Speedups: Monge, SMAWK, Knuth–Yao & Convex Hull Trick

When transition functions exhibit geometric convexity or algebraic submodularity, standard dynamic programming complexities collapse asymptotically without sacrificing global optimality.

### 13.1 The Monge Property and the SMAWK Algorithm
A 2D cost matrix $M \in \mathbb{R}^{n \times m}$ satisfies the **Monge Property** (also known as the discrete Quadrangle Inequality) if for all row indices $i_1 < i_2$ and column indices $j_1 < j_2$:
$$M[i_1, j_1] + M[i_2, j_2] \le M[i_1, j_2] + M[i_2, j_1].$$
A matrix is **totally monotone** if for all $i_1 < i_2$ and $j_1 < j_2$:
$$M[i_1, j_1] \ge M[i_1, j_2] \implies M[i_2, j_1] \ge M[i_2, j_2].$$
Every Monge matrix is totally monotone. While computing the row minimum of an arbitrary $n \times m$ matrix requires $\Theta(n m)$ comparisons, the **SMAWK Algorithm (Aggarwal et al., 1987)** finds the column index of the minimum element in every row of an $n \times m$ totally monotone matrix in strictly **$\mathcal{O}(n + m)$** time using recursive column deletion (`REDUCE`) and row decimation (`INTERPOLATE`).

### 13.2 Knuth–Yao Quadrangle Inequality and Interval DP Acceleration
For interval recurrences of the form:
$$DP[i, j] = w(i, j) + \min_{i \le k < j} \big( DP[i, k] + DP[k+1, j] \big),$$
standard evaluation requires $\Theta(n^3)$ operations.
If the weight function $w(i, j)$ satisfies:
1. **Quadrangle Inequality**: $w(a, c) + w(b, d) \le w(a, d) + w(b, c)$ for all $a \le b \le c \le d$.
2. **Monotonicity on Subintervals**: $w(b, c) \le w(a, d)$ for all $[b, c] \subseteq [a, d]$.

Then $DP[i, j]$ also satisfies the quadrangle inequality, and the optimal split index $K[i, j] = \arg\min_{i \le k < j} (DP[i, k] + DP[k+1, j])$ satisfies the **Knuth–Yao Monotonicity Condition**:
$$K[i, j-1] \le K[i, j] \le K[i+1, j].$$

> [!CAUTION]
> **The Type Mismatch Trap**:  
> A frequent mathematical error in student notes is writing $C[i, j-1] \le \text{opt}[i, j] \le C[i+1, j]$.
> Notice that $C[i, j]$ is the scalar **cost** (in $\mathbb{R}$), whereas $\text{opt}[i, j]$ (or $K[i, j]$) is the optimal **split index** (in $\mathbb{Z} \cap [i, j-1]$). Comparing a cost with an index is a severe mathematical type error! The correct bounding condition is strictly between integer split indices:
> $$K[i, j-1] \le K[i, j] \le K[i+1, j].$$

#### Proof of $\mathcal{O}(n^2)$ Complexity via Telescoping Sum
Restrict the search range for split $k$ in state $(i, j)$ to $[K[i, j-1], K[i+1, j]]$.
For a fixed chain length $L = j - i$, the total number of candidate split evaluations across all starting indices $i \in \{1, \dots, n - L\}$ is:
$$\sum_{i=1}^{n-L} \Big( K[i+1, i+L] - K[i, i+L-1] + 1 \Big) = (n - L) + \sum_{i=1}^{n-L} \Big( K[i+1, i+L] - K[i, i+L-1] \Big).$$
The summation telescopes cleanly:
$$\sum_{i=1}^{n-L} \Big( K[i+1, i+L] - K[i, i+L-1] \Big) = K[n-L+1, n] - K[1, L] \le n - 1.$$
Thus, total work for all subchains of length $L$ is bounded by $(n - L) + n \le 2n$.
Summing across all chain lengths $L = 1, \dots, n$:
$$\text{Total Time} \le \sum_{L=1}^n 2n = \mathcal{O}(n^2).$$
Knuth–Yao reduces the asymptotic complexity of optimal binary search trees and monotone interval DP from $\Theta(n^3)$ to $\Theta(n^2)$ with zero loss of precision.

### 13.3 Convex Hull Trick (CHT) and Li Chao Tree
For 1D dynamic programming with linear transitions:
$$DP[i] = \min_{j < i} \big( m_j x_i + c_j \big),$$
where candidate choices $j$ correspond to lines $y = m_j x + c_j$ evaluated at $x = x_i$:
- **Convex Hull Trick (Deque Formulation)**: When slopes $m_j$ are sorted ($m_1 > m_2 > \dots$), lines are maintained in a double-ended queue. A newly inserted line $L_3$ makes line $L_2$ redundant on the lower envelope if and only if the intersection $x(L_1, L_2) \ge x(L_2, L_3)$ where $x(L_a, L_b) = \frac{c_b - c_a}{m_a - m_b}$. Each line is inserted and removed at most once, reducing evaluation from $\mathcal{O}(n^2)$ to $\mathcal{O}(n \log n)$ (or $\mathcal{O}(n)$ if $x_i$ is also monotonic).
- **Li Chao Segment Tree**: When slopes $m_j$ or query coordinates $x_i$ arrive in arbitrary offline or online order, lines are inserted into a segment tree over coordinate domain $[X_{\min}, X_{\max}]$. Each node storing interval $[l, r]$ maintains the line dominating at midpoint $\text{mid} = \lfloor (l + r) / 2 \rfloor$. An incoming line replaces the current line if it achieves lower value at $\text{mid}$, and the discarded line is recursively pushed into the child interval where it could potentially intersect the winner. Insertion and query take $\mathcal{O}(\log(\text{Range}))$.

---

## 14. Alternative Approaches and Trade-Offs

- **Dynamic Programming vs. Memoization**:
  Memoization avoids calculating unreachable states in sparse DAGs. However, when the state DAG is dense, bottom-up tabulation achieves better performance by eliminating recursion stack frames and maximizing CPU cache prefetching.
- **Dynamic Programming vs. Greedy**:
  Greedy makes an irrevocable locally optimal decision at each step. Dynamic Programming evaluates all feasible decisions and commits only after substructure values are fully computed. When greedy choices satisfy the exchange property (e.g. Fractional Knapsack), greedy should always be preferred ($O(n \log n)$ vs $O(n W)$).

---

## 15. Connections with Other Paradigms and Stages

- **Stage `01.05` (Linear Programming & Duality)**: Shortest path dynamic programming is the dual of a linear program maximizing potential differences: $\max d_t - d_s \text{ s.t. } d_v - d_u \le w(u, v)$.
- **Stage `01.07` (Reductions & Complexity)**: Knapsack and Subset Sum are weakly NP-complete because they admit pseudo-polynomial DP algorithms. Problems that remain NP-complete even when numerical inputs are bounded in unary are strongly NP-complete.
- **Stage `02.11` (Fine-Grained Complexity)**: The Strong Exponential Time Hypothesis (SETH) implies that Edit Distance cannot be computed in $O(n^{2 - \epsilon})$ for any $\epsilon > 0$, proving that standard $O(n^2)$ DP is essentially optimal!

---

## 16. Self-Assessment Checkpoints

1. Why does 0/1 Knapsack require reverse loop iteration in its 1D rolling array implementation, whereas Unbounded Knapsack requires forward loop iteration?
2. How does the DAG interpretation of DP prove that problems with cyclic state dependencies cannot be solved by standard Bellman tabulation?
3. In Matrix Chain Multiplication, why must the outer loop iterate over chain length $l$ rather than matrix index $i$?
4. What is the difference between a polynomial-time algorithm and a pseudo-polynomial-time algorithm?
5. How does the two-phase bidirectional sweep in [`dag-and-stratified-dp.md`](dag-and-stratified-dp.md) solve directed 2-cycles in $O(N)$ time without Dijkstra's priority queue?
