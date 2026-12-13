# Dynamic Programming — Complete Solutions (`solutions.md`)

**Module**: `01.04` — Dynamic Programming  
**Reference Document**: [`exercises/problems.md`](problems.md)  
**Distribution**: Exactly 15 solutions matching the 15-exercise pedagogical scale (1 L0, 1 L1, 5 L2, 5 L4, 3 L5).

---

## Level 0 — Foundational Mechanics & Traces

### Solution 1: Manual Trace of 0/1 Knapsack Table and Item Reconstruction

Given knapsack capacity $W = 7$ and items:
- Item 1: $(v_1=5, w_1=2)$
- Item 2: $(v_2=8, w_2=3)$
- Item 3: $(v_3=9, w_3=4)$
- Item 4: $(v_4=11, w_4=5)$

#### 1. Full Dynamic Programming Table $DP[i][w]$:

The recurrence is:
$$DP[i][w] = \begin{cases} DP[i-1][w] & \text{if } w < w_i \\ \max(DP[i-1][w], DP[i-1][w - w_i] + v_i) & \text{if } w \ge w_i \end{cases}$$

| $i \backslash w$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **0** (no items) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **1** ($v=5, w=2$) | 0 | 0 | 5 | 5 | 5 | 5 | 5 | 5 |
| **2** ($v=8, w=3$) | 0 | 0 | 5 | 8 | 8 | 13 | 13 | 13 |
| **3** ($v=9, w=4$) | 0 | 0 | 5 | 8 | 9 | 13 | 14 | **17** |
| **4** ($v=11, w=5$)| 0 | 0 | 5 | 8 | 9 | 13 | 14 | **17** |

Key Step Derivations:
- $DP[2][5] = \max(DP[1][5], DP[1][5 - 3] + 8) = \max(5, 5 + 8) = 13$.
- $DP[3][7] = \max(DP[2][7], DP[2][7 - 4] + 9) = \max(13, 8 + 9) = 17$.
- $DP[4][7] = \max(DP[3][7], DP[3][7 - 5] + 11) = \max(17, 5 + 11) = 17$.

#### 2. Path Reconstruction:
- Start at $(i=4, w=7)$: $DP[4][7] = 17 == DP[3][7] \implies$ **Item 4 is NOT taken**. Move to $(3, 7)$.
- At $(i=3, w=7)$: $DP[3][7] = 17 \ne DP[2][7] = 13 \implies$ **Item 3 IS taken**!  
  Remaining capacity $w \gets 7 - 4 = 3$. Move to $(2, 3)$.
- At $(i=2, w=3)$: $DP[2][3] = 8 \ne DP[1][3] = 5 \implies$ **Item 2 IS taken**!  
  Remaining capacity $w \gets 3 - 3 = 0$. Move to $(1, 0)$.
- At $(i=1, w=0)$: Capacity is $0 \implies$ **Item 1 is NOT taken**.

#### 3. Verification:
Selected items: $\{\text{Item 2}, \text{Item 3}\}$.
Total weight: $w_2 + w_3 = 3 + 4 = 7 \le 7$.  
Total value: $v_2 + v_3 = 8 + 9 = 17 = DP[4][7]$.

---

## Level 1 — Standard Baseline Implementation

### Solution 2: Baseline Implementation: Levenshtein Edit Distance with 2-Row Memory Compression

#### 1. Dynamic Programming Recurrence:
Let $X$ have length $m$ and $Y$ have length $n$. Let $D[i][j]$ be the minimum edit operations to convert prefix $X[1 \dots i]$ into prefix $Y[1 \dots j]$:
$$D[i][j] = \begin{cases}
j & \text{if } i = 0 \\
i & \text{if } j = 0 \\
D[i-1][j-1] & \text{if } X[i] = Y[j] \\
1 + \min \begin{pmatrix} D[i-1][j] & \text{(Deletion)} \\ D[i][j-1] & \text{(Insertion)} \\ D[i-1][j-1] & \text{(Substitution)} \end{pmatrix} & \text{if } X[i] \ne Y[j]
\end{cases}$$

#### 2. Manual Table Trace ($X = \text{"SATURDAY"}$, $Y = \text{"SUNDAY"}$):

| $i \backslash j$ | $\emptyset$ | S | U | N | D | A | Y |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $\emptyset$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| **S** | 1 | **0** | 1 | 2 | 3 | 4 | 5 |
| **A** | 2 | 1 | 1 | 2 | 3 | 3 | 4 |
| **T** | 3 | 2 | 2 | 2 | 3 | 4 | 4 |
| **U** | 4 | 3 | **2** | 3 | 3 | 4 | 5 |
| **R** | 5 | 4 | 3 | 3 | 4 | 4 | 5 |
| **D** | 6 | 5 | 4 | 4 | **3** | 4 | 5 |
| **A** | 7 | 6 | 5 | 5 | 4 | **3** | 4 |
| **Y** | 8 | 7 | 6 | 6 | 5 | 4 | **3** |

Minimum Edit Distance: $D[8][6] = 3$.  
Optimal operations: Keep 'S', Delete 'A', Delete 'T', Keep 'U', Substitute 'R' $\to$ 'N', Keep 'D', Keep 'A', Keep 'Y'. Total edits: 2 deletions + 1 substitution = 3.

#### 3. State Invariant & 2-Row Implementation:
*Invariant*: Calculating entry $D[i][j]$ requires only $D[i-1][j]$, $D[i-1][j-1]$, and $D[i][j-1]$. Thus, only the immediately preceding row $i-1$ and current row $i$ are needed in memory.

```python
def min_distance(s1: str, s2: str) -> int:
    # Ensure s2 is the shorter string for O(min(m, n)) space
    if len(s1) < len(s2):
        s1, s2 = s2, s1
    m, n = len(s1), len(s2)
    prev = list(range(n + 1))
    curr = [0] * (n + 1)
    
    for i in range(1, m + 1):
        curr[0] = i
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                curr[j] = prev[j - 1]
            else:
                curr[j] = 1 + min(prev[j], curr[j - 1], prev[j - 1])
        prev[:] = curr
        
    return prev[n]
```
Space Complexity: $O(\min(m, n))$. Time Complexity: $O(m \cdot n)$.

---

## Level 2 — Structural Variants & Core Problem Solving

### Solution 3: Matrix Chain Multiplication ($O(n^3)$ Interval DP)

Given dimensions $P = \langle 10, 20, 5, 15, 30 \rangle$ for matrices $A_1(10 \times 20)$, $A_2(20 \times 5)$, $A_3(5 \times 15)$, $A_4(15 \times 30)$.

#### 1. Evaluation by Chain Length $l$:
- **Base Cases ($l=1$)**: $M[i][i] = 0$ for all $i \in \{1, 2, 3, 4\}$.
- **Chain Length $l=2$**:
  - $M[1][2] = M[1][1] + M[2][2] + 10 \times 20 \times 5 = 0 + 0 + 1000 = 1000$ (split $k=1$).
  - $M[2][3] = M[2][2] + M[3][3] + 20 \times 5 \times 15 = 0 + 0 + 1500 = 1500$ (split $k=2$).
  - $M[3][4] = M[3][3] + M[4][4] + 5 \times 15 \times 30 = 0 + 0 + 2250 = 2250$ (split $k=3$).
- **Chain Length $l=3$**:
  - $M[1][3] = \min \begin{cases} k=1: M[1][1] + M[2][3] + 10 \cdot 20 \cdot 15 = 0 + 1500 + 3000 = 4500 \\ k=2: M[1][2] + M[3][3] + 10 \cdot 5 \cdot 15 = 1000 + 0 + 750 = \mathbf{1750} \end{cases} \implies S[1][3] = 2$.
  - $M[2][4] = \min \begin{cases} k=2: M[2][2] + M[3][4] + 20 \cdot 5 \cdot 30 = 0 + 2250 + 3000 = 5250 \\ k=3: M[2][3] + M[4][4] + 20 \cdot 15 \cdot 30 = 1500 + 0 + 9000 = 10500 \end{cases} \implies M[2][4] = 5250, S[2][4] = 2$.
- **Chain Length $l=4$**:
  $$M[1][4] = \min \begin{cases}
    k=1: & M[1][1] + M[2][4] + 10 \cdot 20 \cdot 30 = 0 + 5250 + 6000 = 11250 \\
    k=2: & M[1][2] + M[3][4] + 10 \cdot 5 \cdot 30 = 1000 + 2250 + 1500 = \mathbf{4750} \\
    k=3: & M[1][3] + M[4][4] + 10 \cdot 15 \cdot 30 = 1750 + 0 + 4500 = 6250
  \end{cases}$$
  - Thus, $M[1][4] = \mathbf{4750}$ and $S[1][4] = 2$.

#### 2. Cost and Split Matrices:
$$M = \begin{pmatrix} 0 & 1000 & 1750 & 4750 \\ \cdot & 0 & 1500 & 5250 \\ \cdot & \cdot & 0 & 2250 \\ \cdot & \cdot & \cdot & 0 \end{pmatrix}, \quad S = \begin{pmatrix} \cdot & 1 & 2 & 2 \\ \cdot & \cdot & 2 & 2 \\ \cdot & \cdot & \cdot & 3 \\ \cdot & \cdot & \cdot & \cdot \end{pmatrix}$$

#### 3. Optimal Reconstruction:
$S[1][4] = 2 \implies (A_1 \dots A_2) \times (A_3 \dots A_4)$.  
$S[1][2] = 1 \implies (A_1 A_2)$.  
$S[3][4] = 3 \implies (A_3 A_4)$.  
Final Optimal Parenthesization: **$((A_1 A_2) (A_3 A_4))$** with **4,750** scalar multiplications.

---

### Solution 4: The Coin Change Family: Minimum Coins vs. Total Ways

Given coins $C = \{1, 2, 5\}$, target $V = 11$.

#### 1. Minimum Coins Recurrence:
$$M[v] = \begin{cases} 0 & \text{if } v = 0 \\ \min_{c \in C, c \le v} \{M[v - c] + 1\} & \text{if } v > 0 \end{cases}$$
Trace for $v = 0 \dots 11$:
- $M[0] = 0$
- $M[1] = 1$ (1)
- $M[2] = 1$ (2)
- $M[3] = 2$ (1+2)
- $M[4] = 2$ (2+2)
- $M[5] = 1$ (5)
- $M[6] = 2$ (1+5)
- $M[7] = 2$ (2+5)
- $M[8] = 3$ (1+2+5)
- $M[9] = 3$ (2+2+5)
- $M[10] = 2$ (5+5)
- $M[11] = 3$ (1+5+5)

Minimum coins for 11 is **3**.

#### 2. Total Ways (Order-Independent Combinations):
$$W[v] = W[v] + W[v - c] \quad (\text{for each coin } c \in C, \text{ for } v = c \dots V)$$
Base case: $W[0] = 1$, all other $W[v] = 0$.

#### 3. Outer Loop Invariant:
- If the **outer loop iterates over coins** and inner loop over amounts:
  Each coin $c_i$ is introduced sequentially. When updating with $c_i$, combinations only contain coins from $\{c_1, \dots, c_i\}$ in canonical sorted order. Permutations like $(1, 2)$ and $(2, 1)$ cannot be distinguished, correctly counting **combinations**.
- If the **outer loop iterates over amounts** and inner loop over coins:
  At amount $v$, we sum over every coin that could be placed *last*, distinguishing order of selection: $(1, 2)$ and $(2, 1)$ are treated as distinct paths in the decision tree, counting **permutations**.

---

### Solution 5: Kadane's Algorithm as 1D Dynamic Programming

#### 1. State Definition:
Let $M[i]$ denote the maximum contiguous subarray sum ending **strictly at index $i$**:
$$M[i] = \max_{0 \le j \le i} \sum_{k=j}^i A[k]$$

#### 2. Recurrence & Optimal Substructure:
Any non-empty contiguous subarray ending at $i$ either consists solely of element $A[i]$ (starting fresh at $j=i$), or extends a contiguous subarray that ended at index $i-1$. Therefore:
$$M[i] = \max(A[i], M[i-1] + A[i])$$
*Proof*: If the optimal subarray ending at $i$ has length $> 1$, its prefix ending at $i-1$ must be the optimal contiguous subarray ending at $i-1$. If there existed a higher sum ending at $i-1$, substituting it would yield a strictly higher sum ending at $i$, contradicting optimality.

#### 3. Space-Optimized Implementation ($O(n)$ time, $O(1)$ space):
```python
def max_subarray(arr: list[int]) -> int:
    if not arr:
        return 0
    curr_max = global_max = arr[0]
    for x in arr[1:]:
        curr_max = max(x, curr_max + x)
        global_max = max(global_max, curr_max)
    return global_max
```

---

### Solution 6: Weighted Interval Scheduling in $O(n \log n)$ via Binary Search

#### 1. Preprocessing & $p(i)$ Definition:
Sort intervals by non-decreasing finish time: $f_1 \le f_2 \le \dots \le f_n$.  
Define $p(i) = \max(\{j < i \mid f_j \le s_i\} \cup \{0\})$.

#### 2. Bellman Equation:
For the prefix of sorted intervals $\{1, \dots, i\}$:
$$OPT[i] = \max(OPT[i-1], v_i + OPT[p(i)])$$
with base case $OPT[0] = 0$.

#### 3. Complexity Derivation:
- Sorting $n$ intervals: $O(n \log n)$.
- Computing $p(i)$ for all $i \in \{1, \dots, n\}$: For each $i$, the finish times $f_1, \dots, f_{i-1}$ are sorted. We find $p(i)$ using `bisect_right` on finish times for value $s_i$ in $O(\log n)$ time. Total for all $n$ intervals: $n \cdot O(\log n) = O(n \log n)$.
- Tabulation loop: $n$ steps of $O(1)$ each: $O(n)$.
- Total Time: $O(n \log n)$. Auxiliary Space: $O(n)$.

---

### Solution 7: House Robber on Linear and Circular Topologies

#### 1. Linear Topology:
State: $DP[i]$ = maximum value obtainable from houses $0 \dots i$.
$$DP[i] = \max(DP[i-1], DP[i-2] + v_i)$$
Space optimization: Since $DP[i]$ depends only on $DP[i-1]$ and $DP[i-2]$, maintain two scalars:
```python
def rob_linear(houses: list[int]) -> int:
    prev2, prev1 = 0, 0
    for val in houses:
        prev2, prev1 = prev1, max(prev1, prev2 + val)
    return prev1
```
Time: $O(n)$, Space: $O(1)$.

#### 2. Circular Topology:
In a circular street, house 0 and house $n-1$ are adjacent. They cannot both be robbed. This partitions the universe of all feasible solutions into two mutually exhaustive cases:
1. **Case A (House 0 is NOT robbed)**: The robber can choose freely among houses $\{1, 2, \dots, n-1\}$. This is a linear instance on `houses[1:]`.
2. **Case B (House $n-1$ is NOT robbed)**: The robber can choose freely among houses $\{0, 1, \dots, n-2\}$. This is a linear instance on `houses[:-1]`.

The global optimum (handling the base cases $n = 0$ and $n = 1$ explicitly, since `houses[1:]` and `houses[:-1]` are empty when $n = 1$) is:
$$\text{OPT}_{\text{circular}} = \begin{cases} 0 & \text{if } n = 0, \\ \text{houses}[0] & \text{if } n = 1, \\ \max\bigl(\text{rob\_linear}(\text{houses}[1:]),\, \text{rob\_linear}(\text{houses}[:-1])\bigr) & \text{if } n \ge 2. \end{cases}$$
This requires exactly two passes of the linear solver: $O(n) + O(n) = O(n)$ time and $O(1)$ auxiliary space.

---

## Level 4 — Rigorous Mathematical Proofs, Hardness, & Structural Invariants

### Solution 8: Formal Proof of the Knapsack 1D Reverse Loop Invariant (0/1 vs. Unbounded)

#### 1. Backward Iteration (0/1 Knapsack):
Let $dp^{(i)}[w]$ denote the array state after processing item $i$. The update rule is:
$$\text{for } w = W \text{ down to } w_i: \quad dp[w] \gets \max(dp[w], dp[w - w_i] + v_i)$$

*Theorem*: When updating cell $w$, $dp[w - w_i]$ holds $dp^{(i-1)}[w - w_i]$.  
*Proof by Induction*:
- Base step: For $w = W$, no cell has been written yet in pass $i$. Thus $dp[W - w_i] = dp^{(i-1)}[W - w_i]$.
- Inductive step: Assume the property holds for all capacities $w' > w$. When the loop arrives at $w$, only indices in $\{w+1, \dots, W\}$ have been modified during pass $i$. Since $w_i \ge 1$, we have $w - w_i < w$. Thus cell $w - w_i$ has not been overwritten yet, so its value is strictly $dp^{(i-1)}[w - w_i]$.  
Hence item $i$ is used at most once for capacity $w$, preserving the 0/1 constraint. $\blacksquare$

#### 2. Forward Iteration (Unbounded Knapsack):
$$\text{for } w = w_i \text{ up to } W: \quad dp[w] \gets \max(dp[w], dp[w - w_i] + v_i)$$
When cell $w$ is updated, cell $w - w_i$ has *already* been updated in the current pass $i$, holding $dp^{(i)}[w - w_i]$.
Substituting reveals:
$$dp^{(i)}[w] = \max(dp^{(i-1)}[w], dp^{(i)}[w - w_i] + v_i)$$
By expanding recursively, $dp^{(i)}[w]$ can incorporate item $i$ repeatedly ($\lfloor w / w_i \rfloor$ times). This exactly computes the Unbounded Knapsack problem. $\blacksquare$

---

### Solution 9: Optimal String / Rod Cutting with Variable Fragment Costs

#### 1. Sentinels & Problem Setup:
Augment the $m$ cut positions with boundary sentinels: $c_0 = 0$ and $c_{m+1} = L$.  
The cutting points are now sorted: $0 = c_0 < c_1 < \dots < c_m < c_{m+1} = L$.

#### 2. Recurrence:
Let $Cost[i][j]$ be the minimum cost to perform all required cuts strictly between sentinel $c_i$ and sentinel $c_j$.
$$Cost[i][j] = \begin{cases} 
0 & \text{if } j \le i + 1 \\
(c_j - c_i) + \min_{i < k < j} \{Cost[i][k] + Cost[k][j]\} & \text{if } j > i + 1 
\end{cases}$$

#### 3. Proof of Optimal Substructure & Complexity:
- *Optimal Substructure*: The first cut made in fragment $(c_i, c_j)$ must be at some intermediate cut point $c_k$ with $i < k < j$. Making this cut costs $(c_j - c_i)$ and divides the fragment into two completely independent sub-fragments $(c_i, c_k)$ and $(c_k, c_j)$. Any cuts made in $(c_i, c_k)$ cannot affect the length or costs of cuts in $(c_k, c_j)$. If either sub-fragment were not solved optimally, replacing it with a lower-cost sequence of cuts would strictly decrease the total cost, contradicting optimality.
- *Complexity*: There are $(m+2)$ sentinels. The number of intervals $(i, j)$ is $\Theta(m^2)$. For each interval of length $l = j - i$, the minimization searches over $l - 1$ possible split points $k$. Total operations:
$$\sum_{l=2}^{m+1} (m + 2 - l)(l - 1) = \Theta(m^3)$$
Auxiliary Space: $\Theta(m^2)$ for table $Cost[0 \dots m+1][0 \dots m+1]$.

---

### Solution 10: Optimal Binary Search Trees (OBST) & Knuth's Monotonicity Optimization

#### 1. Expected Search Cost:
For sorted keys $k_1 < \dots < k_n$ with search probabilities $p_1, \dots, p_n$ and dummy keys $d_0, \dots, d_n$ with unsuccessful search probabilities $q_0, \dots, q_n$, the expected search cost is:
$$\mathbb{E}[\text{Cost}] = \sum_{i=1}^n (\text{depth}(k_i) + 1) p_i + \sum_{i=0}^n (\text{depth}(d_i) + 1) q_i$$

#### 2. Interval Bellman Recurrence:
Let $w(i, j) = \sum_{l=i}^j p_l + \sum_{l=i-1}^j q_l$ be the total probability weight of subtree $(i, j)$.
When key $k_r$ ($i \le r \le j$) is chosen as the subtree root, every key in its left and right subtrees increases depth by 1, contributing exactly $w(i, j)$ additional cost:
$$e[i, j] = \begin{cases}
q_{i-1} & \text{if } j = i - 1 \\
w(i, j) + \min_{i \le r \le j} \{e[i, r-1] + e[r+1, j]\} & \text{if } i \le j
\end{cases}$$

#### 3. Knuth's Monotonicity Optimization:
*Theorem (Knuth 1971 / Yao 1980)*: Because the interval weight function $w(i, j)$ satisfies **monotonicity** on the lattice of intervals ($w(b, c) \le w(a, d)$ for $a \le b \le c \le d$) and the **Quadrangle Inequality** (with equality for cumulative probability sums):
$$w(a, c) + w(b, d) \le w(a, d) + w(b, c) \qquad (a \le b \le c \le d),$$
it follows inductively that the DP cost table $e[i, j]$ also satisfies the Quadrangle Inequality $e[i, j-1] + e[i+1, j] \le e[i, j] + e[i+1, j-1]$, and hence the optimal root indices $r[i, j]$ are monotonic:
$$r[i, j-1] \le r[i, j] \le r[i+1, j].$$
*Complexity Reduction*: Instead of testing all $r \in [i, j]$ ($j - i + 1$ candidates), we test only $r \in [r[i, j-1], r[i+1, j]]$. Summing over all intervals of fixed length $l$:
$$\sum_{i=1}^{n - l + 1} (r[i+1, i+l-1] - r[i, i+l-2] + 1) = r[n-l+2, n] - r[1, l-1] + n - l + 1 \le n + n = O(n)$$
Summing over all $n$ chain lengths $l = 1 \dots n$ yields total runtime:
$$\sum_{l=1}^n O(n) = \Theta(n^2)$$
reducing runtime from $\Theta(n^3)$ to $\Theta(n^2)$. $\blacksquare$

---

### Solution 11: Minimax Coin Game from Both Ends

#### 1. DP Recurrence:
Let $V[i][j]$ denote the maximum coin value the first player can collect from subarray $A[i \dots j]$:
$$V[i][j] = \max \begin{cases}
A[i] + \min(V[i+2][j], V[i+1][j-1]) & \text{(Player 1 picks } A[i]\text{)} \\
A[j] + \min(V[i+1][j-1], V[i][j-2]) & \text{(Player 1 picks } A[j]\text{)}
\end{cases}$$
Base cases:
- $V[i][i] = A[i]$
- $V[i][i+1] = \max(A[i], A[i+1])$

#### 2. Minimax Reasoning:
Player 1 seeks to maximize their own total gain. Player 2 also plays optimally to maximize their gain, which in a zero-sum setting is equivalent to minimizing Player 1's remaining payoff. Thus, whichever coin Player 1 leaves, Player 2 will pick the coin that forces Player 1 into the subproblem with the minimal value.

#### 3. Parity Invariant Proof:
*Theorem*: On any array of even length $n$, Player 1 can always guarantee at least as much total value as Player 2: $\sum_{\text{Player 1}} \ge \sum_{\text{Player 2}}$.  
*Proof*:
Partition the coins into two disjoint sets by index parity:
- $S_{\text{odd}} = \{A[1], A[3], \dots, A[n-1]\}$
- $S_{\text{even}} = \{A[2], A[4], \dots, A[n]\}$

Without loss of generality, let $\sum S_{\text{odd}} \ge \sum S_{\text{even}}$.  
Player 1 can force picking *only* odd-indexed coins:
1. On turn 1, Player 1 picks $A[1]$ (an odd coin).
2. The remaining ends are $A[2]$ (even) and $A[n]$ (even). Player 2 is forced to pick an even-indexed coin.
3. Whichever even coin Player 2 picks, Player 2 leaves two new endpoints, at least one of which is odd-indexed! Player 1 picks that odd coin.
4. By induction, Player 1 collects all of $S_{\text{odd}}$.  
Since $\sum S_{\text{odd}} \ge \frac{1}{2} \sum_{i=1}^n A[i]$, Player 1 is guaranteed at least half of the total sum. Thus Player 1 never loses. $\blacksquare$

---

### Solution 12: Maximum Weight Independent Set on Trees (Tree DP in $\Theta(n)$)

#### 1. State Formulation:
For each node $u$ in rooted tree $T$:
- $IN[u]$: Maximum independent set weight in the subtree rooted at $u$, with $u \in I$.
- $OUT[u]$: Maximum independent set weight in the subtree rooted at $u$, with $u \notin I$.

#### 2. Recurrence Relations:
- **Case $u \in I$**: None of $u$'s children can belong to $I$ (otherwise the independent set property is violated). Thus, each child $v$ must contribute $OUT[v]$:
  $$IN[u] = w(u) + \sum_{v \in \text{children}(u)} OUT[v]$$
- **Case $u \notin I$**: For each child $v$, the decision to include or exclude $v$ is completely unconstrained by $u$. Each child independently chooses its maximum possible independent set:
  $$OUT[u] = \sum_{v \in \text{children}(u)} \max(IN[v], OUT[v])$$
Base cases (leaves $u$): $IN[u] = w(u)$, $OUT[u] = 0$.

#### 3. Proof of $\Theta(|V|)$ Post-Order Evaluation:
A node's state values depend solely on the state values of its direct children. By evaluating vertices in **post-order** (e.g., via bottom-up post-order DFS traversal), all children of $u$ are completely evaluated before $u$ is processed.  
At each vertex $u$, computing $IN[u]$ and $OUT[u]$ requires summing over all children $v \in \text{children}(u)$, which takes $O(\text{deg}(u))$ work. Summing over all vertices $u \in V$:
$$\sum_{u \in V} O(\text{deg}(u)) = O(|E|) = O(|V| - 1) = \Theta(|V|)$$
Thus the algorithm runs in strictly linear $\Theta(|V|)$ time. $\blacksquare$

---

## Level 5 — Research Frontier Challenge / State-of-the-Art / Open Barriers

### Solution 13: Bitmask DP: Minimum Weight Bipartite Matching vs. Held-Karp TSP ($O(n^2 2^n)$)

#### 1. Minimum Weight Perfect Matching (Assignment Problem):
Let $C \in \mathbb{R}^{n \times n}$. We assign workers $0 \dots n-1$ to jobs $0 \dots n-1$.  
Let $mask \subseteq \{0, \dots, n-1\}$ represent the subset of assigned jobs. The number of assigned jobs is $k = \text{popcount}(mask)$. Therefore, the worker being assigned at this step is uniquely determined as worker $k - 1$.
$$DP[mask] = \min_{j \in mask} \{DP[mask \setminus \{2^j\}] + C[k - 1][j]\}$$
Base case: $DP[0] = 0$.  
Complexity: There are $2^n$ subsets. For each subset, there are $k \le n$ transitions.
$$\sum_{k=1}^n \binom{n}{k} k = n 2^{n-1} = \Theta(n 2^n) \text{ time}, \quad \Theta(2^n) \text{ space}.$$

#### 2. Dimensionality Contrast with Held-Karp TSP:
- **Assignment Problem**: The cost of assigning worker $k$ to job $j$ depends *only* on the pair $(k, j)$. It does **not** depend on which job worker $k-1$ took. Hence, the history collapses entirely into the set of assigned jobs $mask$.
- **Held-Karp TSP**: The cost of traveling from the current city to the next city depends critically on the **current endpoint** $v \in S$. Leaving out the endpoint makes the recurrence impossible, because distance matrix entry $dist(v, u)$ requires knowing $v$. Therefore, state must be **2D**: $DP[mask][v]$ (minimum cost path visiting exact subset $mask$ and ending at city $v$).

#### 3. Held-Karp Recurrence & Complexity:
$$DP[mask][u] = \min_{v \in mask \setminus \{u\}} \{DP[mask \setminus \{u\}][v] + \text{dist}(v, u)\}$$
Iterating over mask sizes $s = 2 \dots n$:
- Number of states: $\sum_{s=1}^n \binom{n}{s} \cdot s = n 2^{n-1}$.
- Work per state: testing each predecessor $v$ takes $O(n)$ time.
- Total Time: $\sum_{mask} n \cdot |mask| \le O(n^2 2^n)$. Auxiliary Space: $O(n 2^n)$.

---

### Solution 14: Flagship Research Analysis: Adversarial $\Omega(n^2)$ Lower Bound, Boundary Dominance Pruning, and Data-Invariance Asymmetry in Stratified Triangular Digraphs

#### 1. Adversarial $\Omega(n^2)$ Lower Bound Proof:
Let an algorithm $\mathcal{A}$ claim to find the minimum-cost apex-to-base path on an $n$-stratum triangular pyramid $\mathcal{T}_n$ with $\frac{n(n+1)}{2}$ vertices in $o(n^2)$ queries.
- **The Adversary Strategy**: Set all vertex weights to a uniform baseline cost $C > 0$. The adversary monitors the vertices queried by $\mathcal{A}$.
- If $\mathcal{A}$ terminates after examining fewer than $\frac{n(n+1)}{2}$ vertices, there exists at least one unexamined vertex $v^* = (i^*, j^*)$ in the interior of the pyramid.
- The adversary sets $w(v^*) = -\infty$ (or $0$, with all other paths costing $> C \cdot n$). Any path traversing $v^*$ now has cost strictly lower than any path avoiding $v^*$.
- Since $\mathcal{A}$ never inspected $v^*$, $\mathcal{A}$'s output path cannot be guaranteed to contain $v^*$. The adversary presents this instance, proving $\mathcal{A}$'s output is non-optimal.
- Therefore, every vertex in the $n$-stratum pyramid must be inspected at least once in the comparison-query model: runtime is $\Omega(n^2)$. $\blacksquare$

#### 2. Collapse Under Negative Weights ($v_{i, j} < 0$):
1. **Horizontal Monotonicity Collapse**: In non-negative weights, a horizontal step $(i, j) \to (i, j+1)$ incurs $w(i, j+1) \ge 0$. If negative weights are allowed, an edge $(i, j) \to (i, j+1)$ with weight $-100$ and reverse edge $(i, j+1) \to (i, j)$ with weight $-100$ forms a negative cycle of weight $-200$. The shortest path problem becomes unbounded ($-\infty$), destroying the topological DAG property.
2. **Boundary Dominance Pruning Collapse**: The Boundary Dominance theorem states that corner $u = i$ (rightmost) cannot receive a horizontal transition from the left that improves upon direct descent from $(i-1, i-1)$ if weights are non-negative. But if $w(i, i) = -1000$, a path traversing all horizontal edges across layer $i$ may collect massive negative weight, invalidating the corner dominance boundary pruning.

#### 3. Two-Phase Bidirectional Sweep Cycle-Free Correctness:
Within stratum $i$, horizontal edges only go left-to-right $(i, j) \to (i, j+1)$ and right-to-left $(i, j) \to (i, j-1)$.
- In Phase 1, we sweep strictly Right-to-Left ($j = i-1$ down to $0$), relaxing only right-to-left horizontal edges:
  $$\mathcal{OPT}^*[i][j] = \min(\text{direct}[i][j], \mathcal{OPT}^*[i][j+1] + h_{\leftarrow}(j+1, j))$$
  This sub-digraph is strictly acyclic (directed leftwards).
- In Phase 2, we sweep strictly Left-to-Right ($j = 1$ up to $i$), relaxing left-to-right horizontal edges using the values from Phase 1:
  $$\mathcal{OPT}[i][j] = \min(\mathcal{OPT}^*[i][j], \mathcal{OPT}[i][j-1] + h_{\rightarrow}(j-1, j))$$
  This sub-digraph is strictly acyclic (directed rightwards).
Since non-negative weights forbid paths from alternating indefinitely between left and right within the same layer (any cycle $j \to j+1 \to j$ has weight $\ge 0$ and cannot strictly decrease cost), every shortest path traverses horizontal edges in at most **one** direction within stratum $i$. Thus exactly two linear passes per stratum compute the exact optimum in $\Theta(i)$ steps, yielding total runtime $\sum_{i=0}^{n-1} \Theta(i) = \Theta(n^2)$. $\blacksquare$

---

### Solution 15: Fine-Grained Complexity: Why $O(n^{2-\epsilon})$ Edit Distance Refutes SETH (Backurs-Indyk 2015)

#### 1. The Strong Exponential Time Hypothesis (SETH):
*Definition (Impagliazzo & Paturi 1999)*: For each $k \ge 3$, let $s_k = \inf \{ \delta \mid k\text{-SAT can be solved in } O(2^{\delta N}) \text{ time} \}$. SETH asserts that:
$$\lim_{k \to \infty} s_k = 1$$
Equivalently, no algorithm can solve $k$-SAT in time $O(2^{(1 - \epsilon)N})$ for a constant $\epsilon > 0$ independent of $k$.

#### 2. The Backurs–Indyk Reduction Architecture:
In STOC 2015, Backurs and Indyk established a deterministic reduction from $k$-SAT to Levenshtein Edit Distance:
1. Let $\Phi$ be a $k$-SAT formula with $N$ variables and $M$ clauses.
2. Split the $N$ variables into two sets $V_1$ and $V_2$ of size $N/2$.
3. Enumerate all $2^{N/2}$ partial truth assignments for $V_1$ to create a set of vector gadgets $\mathcal{A}$, and all $2^{N/2}$ assignments for $V_2$ to create vector gadgets $\mathcal{B}$.
4. Construct two strings $X$ and $Y$ by concatenating structured gadget substrings representing $\mathcal{A}$ and $\mathcal{B}$. The lengths of $X$ and $Y$ are:
   $$n = |X| = |Y| = \widetilde{\Theta}(2^{N/2})$$
5. The gadget alignments are engineered such that the optimal edit alignment between $X$ and $Y$ has edit cost strictly below a threshold $\tau$ if and only if there exists a pair of partial assignments $(a \in \mathcal{A}, b \in \mathcal{B})$ that together satisfy all clauses in $\Phi$.

#### 3. Implications for Dynamic Programming Optimality:
Suppose there existed an algorithm computing the Edit Distance of two length-$n$ strings in strongly subquadratic time $O(n^{2 - \epsilon})$ for some $\epsilon > 0$.
Running this algorithm on strings $X$ and $Y$ would solve the $k$-SAT instance $\Phi$ in time:
$$O(n^{2 - \epsilon}) = O\left( (2^{N/2})^{2 - \epsilon} \right) = O\left( 2^{\frac{N}{2}(2 - \epsilon)} \right) = O\left( 2^{N(1 - \epsilon/2)} \right)$$
Setting $\delta = \epsilon / 2 > 0$, this would solve $k$-SAT in $O(2^{(1 - \delta)N})$ time for **every** $k$, which directly refutes SETH!

*Conclusion*: Unless the Strong Exponential Time Hypothesis is false, the textbook $\Theta(n^2)$ Dynamic Programming algorithm for Edit Distance cannot be substantially improved. The classical dynamic programming table is **conditionally optimal**. $\blacksquare$
