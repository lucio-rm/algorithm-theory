# Dynamic Programming — Complete Solutions (`solutions.md`)

**Module**: `01.04` — Dynamic Programming  
**Reference Document**: [`exercises/problems.md`](problems.md)

---

## Level 0 — Foundational Mechanics & Traces

### Solution 1: Manual Trace of 0/1 Knapsack Table and Item Reconstruction

Given $W = 7$, items:
- Item 1: $(v_1=5, w_1=2)$
- Item 2: $(v_2=8, w_2=3)$
- Item 3: $(v_3=9, w_3=4)$
- Item 4: $(v_4=11, w_4=5)$

#### 1. Full Dynamic Programming Table $DP[i][w]$:

| $i \backslash w$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **0** (no items) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **1** ($v=5, w=2$) | 0 | 0 | 5 | 5 | 5 | 5 | 5 | 5 |
| **2** ($v=8, w=3$) | 0 | 0 | 5 | 8 | 8 | 13 | 13 | 13 |
| **3** ($v=9, w=4$) | 0 | 0 | 5 | 8 | 9 | 13 | 14 | **17** |
| **4** ($v=11, w=5$)| 0 | 0 | 5 | 8 | 9 | 13 | 14 | **17** |

Calculations for Notable Cells:
- $DP[2][5] = \max(DP[1][5], DP[1][5 - 3] + 8) = \max(5, 5 + 8) = 13$.
- $DP[3][7] = \max(DP[2][7], DP[2][7 - 4] + 9) = \max(13, 8 + 9) = 17$.
- $DP[4][7] = \max(DP[3][7], DP[3][7 - 5] + 11) = \max(17, 5 + 11) = 17$.

#### 2. Path Reconstruction:
- Start at $DP[4][7] = 17$.
  Compare with $DP[3][7] = 17$. Values match $\implies$ **Item 4 is NOT included**. State stays at $(i=3, w=7)$.
- At $DP[3][7] = 17$:
  Compare with $DP[2][7] = 13$. Values differ $\implies$ **Item 3 IS included**!
  Remaining capacity: $7 - w_3 = 7 - 4 = 3$. Next state: $(i=2, w=3)$.
- At $DP[2][3] = 8$:
  Compare with $DP[1][3] = 5$. Values differ $\implies$ **Item 2 IS included**!
  Remaining capacity: $3 - w_2 = 3 - 3 = 0$. Next state: $(i=1, w=0)$.
- At $DP[1][0] = 0$: Remaining capacity is 0 $\implies$ **Item 1 is NOT included**.

#### 3. Verification:
Selected items: $\{\text{Item 2}, \text{Item 3}\}$.
Total weight: $w_2 + w_3 = 3 + 4 = 7 \le 7$.
Total value: $v_2 + v_3 = 8 + 9 = 17 == DP[4][7]$. Correct!

---

### Solution 2: LCS and Levenshtein Edit Distance Matrix Trace

#### Part 1: LCS of $X = \text{"ALGO"}$ and $Y = \text{"LOG"}$

| $i \backslash j$ | $\emptyset$ | L | O | G |
| :---: | :---: | :---: | :---: | :---: |
| $\emptyset$ | 0 | 0 | 0 | 0 |
| **A** | 0 | 0 | 0 | 0 |
| **L** | 0 | **1** | 1 | 1 |
| **G** | 0 | 1 | 1 | **2** |
| **O** | 0 | 1 | **2** | 2 |

LCS length is 2. Tracing back gives subsequence **"LO"** or **"LG"**.

#### Part 2: Levenshtein Distance for $S_1 = \text{"SATURDAY"}$ and $S_2 = \text{"SUNDAY"}$

| | $\emptyset$ | S | U | N | D | A | Y |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $\emptyset$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| **S** | 1 | 0 | 1 | 2 | 3 | 4 | 5 |
| **A** | 2 | 1 | 1 | 2 | 3 | 3 | 4 |
| **T** | 3 | 2 | 2 | 2 | 3 | 4 | 4 |
| **U** | 4 | 3 | 2 | 3 | 3 | 4 | 5 |
| **R** | 5 | 4 | 3 | 3 | 4 | 4 | 5 |
| **D** | 6 | 5 | 4 | 4 | 3 | 4 | 5 |
| **A** | 7 | 6 | 5 | 5 | 4 | 3 | 4 |
| **Y** | 8 | 7 | 6 | 6 | 5 | 4 | **3** |

Edit Distance: **3**.

#### Part 3: Edit Operation Script:
1. 'S' matches 'S' (cost 0).
2. Delete 'A' (cost 1).
3. Delete 'T' (cost 1).
4. 'U' matches 'U' (cost 0).
5. Substitute 'R' $\to$ 'N' (cost 1).
6. 'D' matches 'D', 'A' matches 'A', 'Y' matches 'Y' (cost 0).
Total operations: $1 + 1 + 1 = 3$.

---

### Solution 3: Matrix Chain Multiplication Table and Parenthesization Trace

Dimensions: $P = \langle 10, 20, 5, 15, 30 \rangle$. Matrices: $A_1(10 \times 20), A_2(20 \times 5), A_3(5 \times 15), A_4(15 \times 30)$.

#### 1. Chain Lengths Computation:
- **Base Case $l = 1$**: $M[i][i] = 0$ for all $i \in \{1, 2, 3, 4\}$.
- **Length $l = 2$**:
  - $M[1][2] = M[1][1] + M[2][2] + 10 \times 20 \times 5 = 1,000$. Split $S[1][2] = 1$.
  - $M[2][3] = M[2][2] + M[3][3] + 20 \times 5 \times 15 = 1,500$. Split $S[2][3] = 2$.
  - $M[3][4] = M[3][3] + M[4][4] + 5 \times 15 \times 30 = 2,250$. Split $S[3][4] = 3$.
- **Length $l = 3$**:
  - $M[1][3]$:
    - $k=1$: $M[1][1] + M[2][3] + 10 \times 20 \times 15 = 0 + 1500 + 3000 = 4,500$.
    - $k=2$: $M[1][2] + M[3][3] + 10 \times 5 \times 15 = 1000 + 0 + 750 = \mathbf{1,750}$.
    $\implies M[1][3] = 1,750$, Split $S[1][3] = 2$.
  - $M[2][4]$:
    - $k=2$: $M[2][2] + M[3][4] + 20 \times 5 \times 30 = 0 + 2250 + 3000 = 5,250$.
    - $k=3$: $M[2][3] + M[4][4] + 20 \times 15 \times 30 = 1500 + 0 + 9000 = 10,500$.
    $\implies M[2][4] = 5,250$, Split $S[2][4] = 2$.
- **Length $l = 4$**:
  - $M[1][4]$:
    - $k=1$: $M[1][1] + M[2][4] + 10 \times 20 \times 30 = 0 + 5250 + 6000 = 11,250$.
    - $k=2$: $M[1][2] + M[3][4] + 10 \times 5 \times 30 = 1000 + 2250 + 1500 = \mathbf{4,750}$.
    - $k=3$: $M[1][3] + M[4][4] + 10 \times 15 \times 30 = 1750 + 0 + 4500 = 6,250$.
    $\implies M[1][4] = 4,750$, Split $S[1][4] = 2$.

#### 2 & 3. Minimum Multiplications and Optimal Parenthesization:
Minimum cost: **$4,750$ multiplications**.
Top split $S[1][4] = 2 \implies (A_1 A_2) \times (A_3 A_4)$.
Split $S[1][2] = 1 \implies (A_1 \times A_2)$.
Split $S[3][4] = 3 \implies (A_3 \times A_4)$.
**Formula**: $((A_1 \times A_2) \times (A_3 \times A_4))$.

---

## Level 1 — 1D Recurrences & Space Optimization Invariants

### Solution 4: The Coin Change Family (Minimum Coins vs. Total Ways)

Given coins $C = \{1, 2, 5\}$, Target $V = 11$.

#### 1. Minimum Coins Recurrence:
$$M[0] = 0, \quad M[v] = 1 + \min_{c \in C, c \le v} M[v - c]$$
Values:
$M[0]=0, M[1]=1, M[2]=1, M[3]=2, M[4]=2, M[5]=1, M[6]=2, M[7]=2, M[8]=3, M[9]=3, M[10]=2, M[11]=3$.
Minimum coins for 11: **3 coins** ($5 + 5 + 1$).

#### 2. Distinct Combinations (Order-Independent):
Let $W[v]$ be initialized to $W[0] = 1$, and $0$ elsewhere.
For each coin $c \in \{1, 2, 5\}$:
  For $v = c \dots 11$:
    $W[v] += W[v - c]$

- After coin 1: $W[v] = 1$ for all $v$.
- After coin 2: $W[0]=1, W[1]=1, W[2]=2, W[3]=2, W[4]=3, W[5]=3, W[6]=4, W[7]=4, W[8]=5, W[9]=5, W[10]=6, W[11]=6$.
- After coin 5:
  $W[5] += W[0] \implies 4$.
  $W[6] += W[1] \implies 5$.
  $W[7] += W[2] \implies 6$.
  $W[8] += W[3] \implies 7$.
  $W[9] += W[4] \implies 8$.
  $W[10] += W[5] \implies 10$.
  $W[11] += W[6] \implies 11$.
Total distinct combinations for 11: **11 ways**.

#### 3. Loop Order Invariant:
When iterating over coins on the outer loop, any combination produced using coins $\{c_1, \dots, c_k\}$ can only be extended by coin $c_k$ or later coins. This enforces an sorted canonical ordering ($1 \le 2 \le 5$) on the coins used, preventing symmetric permutations like $(1, 2)$ and $(2, 1)$ from being counted twice.

---

### Solution 5: Formal Proof of the Knapsack 1D Reverse Loop Invariant

1. **Proof of Reverse Loop Invariant for 0/1 Knapsack**:
   Let $DP^{(i-1)}[w]$ denote the exact state array after processing item $i - 1$.
   When processing item $i$ with weight $w_i$, the update rule is:
   $$\text{for } \text{cap} = W \text{ down to } w_i: \quad DP[\text{cap}] = \max(DP[\text{cap}], DP[\text{cap} - w_i] + v_i)$$
   Because $\text{cap} - w_i < \text{cap}$ (since $w_i > 0$), when the loop evaluates `cap`, the index `cap - w_i` has **not yet been visited** in this iteration.
   Therefore:
   $$\text{value read from } DP[\text{cap} - w_i] = DP^{(i-1)}[\text{cap} - w_i]$$
   Consequently:
   $$DP^{(i)}[\text{cap}] = \max(DP^{(i-1)}[\text{cap}], DP^{(i-1)}[\text{cap} - w_i] + v_i)$$
   which is mathematically identical to the full 2D table recurrence. Each item is included at most once. $\blacksquare$

2. **Proof of Forward Loop for Unbounded Knapsack**:
   If `cap` iterates forwards from $w_i$ up to $W$:
   When computing $DP[\text{cap}]$, the cell $DP[\text{cap} - w_i]$ was **already updated** during the current loop of item $i$, meaning it already contains $DP^{(i)}[\text{cap} - w_i]$ (which may already include one or more copies of item $i$).
   Adding $v_i$ to it permits adding a second, third, or $k$-th copy of item $i$.
   This solves the recurrence:
   $$DP[w] = \max(DP[w], DP[w - w_i] + v_i)$$
   which is the exact definition of the Unbounded Knapsack Problem. $\blacksquare$

---

### Solution 6: Kadane's Algorithm as 1D Dynamic Programming

1. **State Definition**:
   Let $M[i]$ be the maximum subarray sum among all contiguous subarrays ending strictly at index $i$:
   $$M[i] = \max_{0 \le j \le i} \sum_{k=j}^i A[k]$$

2. **Recurrence Relation**:
   A subarray ending at $i$ either consists solely of element $A[i]$ ($j = i$) or extends a subarray ending at $i - 1$ ($j < i$):
   $$M[i] = \max(A[i], M[i-1] + A[i])$$
   *Optimal Substructure*: If it extends the previous subarray, by linearity of summation, the prefix must be the maximum subarray ending at $i - 1$.

3. **$O(1)$ Space Kadane**:
   Notice $M[i]$ depends only on $M[i-1]$. We can track it with a single scalar:
   ```python
   def max_subarray(A):
       current_max = global_max = A[0]
       for x in A[1:]:
           current_max = max(x, current_max + x)
           global_max = max(global_max, current_max)
       return global_max
   ```
   Time: $\Theta(n)$, Space: $\Theta(1)$.

---

## Level 2 — FIUBA TDA Canonical Exam Problems

### Solution 7: Weighted Interval Scheduling in $O(n \log n)$

1. **Predecessor Function $p(i)$**:
   Sort intervals by finish time $f_1 \le f_2 \le \dots \le f_n$.
   For each $i$, $p(i)$ is the largest index $j < i$ such that $f_j \le s_i$.
   Since finish times are sorted, $p(i)$ can be found via binary search (`bisect_right` on finish times) in $O(\log n)$ time. Total pre-processing for all $n$ intervals: $O(n \log n)$.

2. **Bellman Recurrence**:
   For each interval $i \in \{1, \dots, n\}$:
   - Case 1: Exclude interval $i \implies OPT[i-1]$
   - Case 2: Include interval $i \implies v_i + OPT[p(i)]$
   $$OPT[i] = \max(OPT[i-1], v_i + OPT[p(i)]), \quad OPT[0] = 0$$

3. **Total Runtime**:
   Sorting takes $O(n \log n)$. Binary searching all $p(i)$ takes $O(n \log n)$. Evaluating the 1D DP table takes $n$ constant-time steps: $O(n)$.
   Overall time complexity: $\Theta(n \log n)$.

---

### Solution 8: Optimal String / Rod Cutting with Cut Costs

1. **Sentinels**: Let $c_0 = 0$ and $c_{m+1} = L$.
2. **Interval DP Recurrence**:
   Let $Cost[i][j]$ be the minimum cost to make all cuts between cut points $c_i$ and $c_j$ ($j > i$):
   - Base case: If $j = i + 1$, there are no intermediate cuts $\implies Cost[i][i+1] = 0$.
   - For $j > i + 1$:
     $$Cost[i][j] = (c_j - c_i) + \min_{i < k < j} \big( Cost[i][k] + Cost[k][j] \big)$$
3. **Complexity & Isomorphism**:
   There are $O(m^2)$ states $(i, j)$ and each state evaluates $O(m)$ split choices $k$.
   Time complexity is $\Theta(m^3)$ and space is $\Theta(m^2)$.
   This problem is isomorphic to Matrix Chain Multiplication, where the cost of combining subproblems is the length of the string segment $(c_j - c_i)$ rather than the product of matrix dimensions $p_{i-1} p_k p_j$.

---

### Solution 9: House Robber / Maximum Weight Independent Set on a Path

1. **Linear Path**:
   $$DP[i] = \max(DP[i-1], v_i + DP[i-2])$$
   Space optimization: keep two variables `prev1 = DP[i-1]`, `prev2 = DP[i-2]`. Update in $O(n)$ time, $O(1)$ space.
2. **Circular Street**:
   In a circle of $n$ houses ($0 \dots n-1$), house 0 and house $n-1$ are adjacent. They cannot both be robbed.
   - **Case A**: Robbery does not include house 0. The candidate houses are $1, 2, \dots, n-1$, which form an ordinary linear street. Let its optimal value be $V_A = \text{linear\_rob}(houses[1 \dots n-1])$.
   - **Case B**: Robbery does not include house $n-1$. The candidate houses are $0, 1, \dots, n-2$, which form a linear street. Let its optimal value be $V_B = \text{linear\_rob}(houses[0 \dots n-2])$.
   Because any valid subset on the circle cannot include both house 0 and house $n-1$, it must be a feasible subset in either Case A, Case B, or both.
   Optimal solution is $\max(V_A, V_B)$, computed via two linear calls in $O(n)$ time and $O(1)$ space.

---

## Level 3 — 2D Grids, Intervals & Games

### Solution 10: Stratified Triangular Pyramid DP Trace with Horizontal Transitions

Given:
- Layer 0: $[3]$
- Layer 1: $[9, 2]$
- Layer 2: $[1, 8, 1]$

#### Layer 0:
$\mathcal{OPT}[0][0] = 3$.

#### Layer 1:
$\mathcal{OPT}[1][0] = 3 + 9 = 12$.  
$\mathcal{OPT}[1][1] = 3 + 2 = 5$.

#### Layer 2:
$n = 3 \implies i = 2$.
Pointers: $p = 0, d = 1, u = 2, a = 1$.
- **Phase 1 (Right-to-Left $\mathcal{OPT}^*$):**
  - By Theorem 3.1(a), corner $u = 2$ is strictly dominated. Base case at $a = 1$:
    $$\mathcal{OPT}^*[2][1] = v_{2,1} + \min(\mathcal{OPT}[1][0], \mathcal{OPT}[1][1]) = 8 + \min(12, 5) = 8 + 5 = 13$$
  - No further internal elements ($j = a - 1 = 0 \notin [a-1 \dots 1]$).
- **Phase 2 (Left-to-Right $\mathcal{OPT}$):**
  - Left corner $p = 0$:
    $$\mathcal{OPT}[2][0] = v_{2,0} + \min(\mathcal{OPT}[1][0], \mathcal{OPT}^*[2][1]) = 1 + \min(12, 13) = 1 + 12 = 13$$
  - Element $d = 1$: By Theorem 3.1(b), corner $p = 0$ is strictly dominated $\implies \mathcal{OPT}[2][1] = \mathcal{OPT}^*[2][1] = 13$.
  - Right corner $u = 2$:
    $$\mathcal{OPT}[2][2] = v_{2,2} + \min(\mathcal{OPT}[1][1], \mathcal{OPT}[2][1]) = 1 + \min(5, 13) = 1 + 5 = 6$$

#### Global Minimum:
Base layer values: $\mathcal{OPT}[2] = [13, 13, 6]$.
Minimum cost: **$6$**.
Optimal path: $(0, 0) \to (1, 1) \to (2, 2)$, total cost $3 + 2 + 1 = 6$.

---

### Solution 11: Optimal Binary Search Trees (OBST)

1. **Expected Search Cost**:
   $$\mathbb{E}[\text{Cost}] = \sum_{i=1}^n p_i \cdot (\text{depth}(k_i) + 1) + \sum_{i=0}^n q_i \cdot (\text{depth}(d_i) + 1)$$
2. **Bellman Recurrence**:
   Let $w(i, j) = \sum_{m=i}^j p_m + \sum_{m=i-1}^j q_m$ be the total probability weight of subproblem $(i, j)$.
   Choosing key $k_r$ ($i \le r \le j$) as the root:
   $$e[i, j] = \begin{cases}
       q_{i-1} & \text{if } j = i - 1 \\
       \min_{i \le r \le j} \big( e[i, r-1] + e[r+1, j] + w(i, j) \big) & \text{if } i \le j
   \end{cases}$$
3. **Knuth's Monotonicity Optimization**:
   Knuth (1971) proved that the optimal roots satisfy the monotonicity property:
   $$r[i, j-1] \le r[i, j] \le r[i+1, j]$$
   By restricting the split search $r$ to the interval $[r[i, j-1], r[i+1, j]]$, the inner loop sum telescopes:
   $$\sum_{i=1}^{n-l+1} (r[i+1, j] - r[i, j-1] + 1) = O(n)$$
   This reduces the overall complexity from $O(n^3)$ to $O(n^2)$.

---

### Solution 12: Optimal Coin Game from Both Ends

1. **Minimax Recurrence**:
   Let $V[i][j]$ be the maximum value player 1 can obtain from coin array $A[i \dots j]$.
   - If player 1 chooses $A[i]$: the remaining segment is $A[i+1 \dots j]$. Player 2 will make the choice that leaves player 1 with the minimum remaining value:
     Player 2 chooses $A[i+1] \implies V[i+2][j]$.
     Player 2 chooses $A[j] \implies V[i+1][j-1]$.
     Net value to player 1: $A[i] + \min(V[i+2][j], V[i+1][j-1])$.
   - If player 1 chooses $A[j]$:
     Net value to player 1: $A[j] + \min(V[i+1][j-1], V[i][j-2])$.
   $$V[i][j] = \max \Big( A[i] + \min(V[i+2][j], V[i+1][j-1]), \; A[j] + \min(V[i+1][j-1], V[i][j-2]) \Big)$$
   Base cases: $V[i][i] = A[i]$, $V[i][i+1] = \max(A[i], A[i+1])$.
2. **Minimization over Opponent Choices**:
   Because player 2 also plays optimally, they choose to maximize their own score, which in a constant-sum game strictly minimizes player 1's future payoff.
3. **First-Player Advantage Proof**:
   Color the coins alternately Black and White. Player 1 can either choose to take *all* Black coins (by always taking an even/odd index, forcing player 2 to expose the other color) or *all* White coins.
   Player 1 can sum the values of Black coins and White coins, and choose the color with the larger sum, guaranteeing at least $50\%$ of the total value.

---

## Level 4 — Trees, Bitmasks & Counting

### Solution 13: Maximum Weight Independent Set on Trees (Tree DP)

1. **State Definitions**:
   For any vertex $u$:
   - $IN[u]$: Maximum independent set weight in subtree $T_u$ with $u \in I$.
   - $OUT[u]$: Maximum independent set weight in subtree $T_u$ with $u \notin I$.
2. **Recurrence Relations**:
   Let $C(u)$ be the set of children of $u$:
   - If $u \in I$, no child $v \in C(u)$ can be in $I$:
     $$IN[u] = w(u) + \sum_{v \in C(u)} OUT[v]$$
   - If $u \notin I$, each child $v \in C(u)$ is free to be included or excluded:
     $$OUT[u] = \sum_{v \in C(u)} \max(IN[v], OUT[v])$$
   Base cases at leaves $l$: $IN[l] = w(l)$, $OUT[l] = 0$.
3. **Linear Time Proof**:
   Post-order traversal computes values for all children before evaluating the parent.
   Each edge $(u, v)$ is traversed exactly once during child summation. Total operations across the entire tree:
   $$\sum_{u \in V} O(|C(u)| + 1) = O(|V| + |E|) = O(n)$$
   Overall time: $\Theta(n)$. Space: $\Theta(n)$ for tree recursion.

---

### Solution 14: Bitmask DP: The Assignment Problem and Held-Karp TSP

1. **Bipartite Assignment Problem ($O(n 2^n)$)**:
   State $DP[mask]$: minimum cost to assign the first $k = \text{popcount}(mask)$ workers to the set of jobs in $mask$.
   $$DP[mask] = \min_{j \in mask} \big( DP[mask \setminus \{j\}] + C[k-1][j] \big)$$
   There are $2^n$ bitmasks. From each mask, there are $\text{popcount}(mask) \le n$ transitions.
   Total time: $\sum_{k=1}^n \binom{n}{k} k = n 2^{n-1} = O(n 2^n)$.
2. **Why TSP Requires a 2D State ($DP[mask][v]$)**:
   In the Assignment problem, who worker $k$ is assigned to does not restrict worker $k+1$. The cost depends only on worker $k$ and job $j$.
   In TSP, to compute the distance to the next unvisited city $w$, the algorithm must know the **exact current physical location** of the salesperson. The cost $dist(v, w)$ depends explicitly on the terminal city $v$.
   Hence, the state must preserve both the set of visited cities $S$ and the last visited city $v \in S$, giving $n \times 2^n$ states and $O(n^2 2^n)$ runtime.

---

### Solution 15: Subset Sum: Dynamic Programming vs. Meet-in-the-Middle Trade-Off

1. **Instance 1 ($n = 40, T = 1,000,000$)**:
   - DP: Time is $O(n \cdot T) = 40 \times 1,000,000 = 4 \times 10^7$ operations. Array size $10^6$ ints $\approx 4$ MB RAM. Runs in $\approx 0.05$ seconds.
   - Meet-in-the-Middle: $n/2 = 20$. Generates $2^{20} = 1,048,576$ subset sums. Sorting takes $20 \times 2^{20} \approx 2.1 \times 10^7$ operations. Binary search takes $20 \times 2^{20} \approx 2.1 \times 10^7$ operations. Total operations $\approx 4.2 \times 10^7$.
   - *Verdict*: Both are comparable, but DP is simpler and uses less auxiliary sorting overhead.
2. **Instance 2 ($n = 30, T = 10^{15}$)**:
   - DP: Requires $O(30 \times 10^{15}) = 3 \times 10^{16}$ operations and $10^{15}$ memory cells ($8$ Petabytes of RAM). Completely impossible.
   - Meet-in-the-Middle: $n/2 = 15$. Generates $2^{15} = 32,768$ sums. Sorting 32,768 numbers takes $< 1$ millisecond.
   - *Verdict*: Meet-in-the-Middle solves Instance 2 in under 5 ms; DP fails catastrophically.
3. **Threshold Rule**:
   Use Dynamic Programming when $T \ll 2^{n/2}$. Use Meet-in-the-Middle when $T \gg 2^{n/2}$.

---

## Level 5 — Research-Grade Combinatorial Optimization & Complex Substructures

### Solution 16: Research Paper Analysis: Adversarial Lower Bound and Boundary Pruning

1. **Adversarial $\Omega(n^2)$ Lower Bound**:
   Let $\mathcal{A}$ be an arbitrary exact algorithm that claims to find the minimum-cost apex-to-base path on an $n$-stratum pyramid ($N = n(n+1)/2$ vertices).
   Suppose $\mathcal{A}$ terminates after reading fewer than $N$ vertex weights, leaving vertex $(i^*, j^*)$ unread.
   Adversary strategy:
   Set all vertices to cost $M = 10^6$, except vertices along a single downward path passing through $(i^*, j^*)$, which have cost $1$.
   The adversary now reveals $v_{i^*, j^*}$:
   - If the adversary sets $v_{i^*, j^*} = 1$, the path through $(i^*, j^*)$ has cost $n$ and is the unique global optimum.
   - If the adversary sets $v_{i^*, j^*} = 10^{12}$, the path through $(i^*, j^*)$ has cost $> 10^{12}$, making an alternative path optimal.
   Because $\mathcal{A}$ did not inspect $v_{i^*, j^*}$, it cannot distinguish between these two states and must output an incorrect path for at least one of them.
   Hence, every exact algorithm must inspect all $N = \Theta(n^2)$ vertices:
   $$T(n) = \Omega(N) = \Omega(n^2).$$

2. **Negative Weights Counterexample**:
   Suppose $v_{1,0} = -10, v_{1,1} = 2$.
   - Cycle cost: $v_{1,0} + v_{1,1} = -8 < 0$.
   A path can loop $(1, 0) \leftrightarrow (1, 1)$ indefinitely, driving total cost to $-\infty$. The Monotonicity Lemma assumes cycles have positive cost $\sum v > 0$.
   - For Boundary Pruning: Let $v_{2,2} = -10, v_{2,1} = 10$. Dropping to $(2, 2)$ and stepping left to $(2, 1)$ costs $\mathcal{OPT}[1][1] - 10 + 10 = \mathcal{OPT}[1][1]$, whereas dropping directly costs $\mathcal{OPT}[1][1] + 10$. The detour is cheaper because $v_{2,2} < 0$. Thus the corner cannot be pruned. Strict positivity is essential.

3. **Two Relaxations per Vertex**:
   Every internal vertex $(i, j)$ is visited exactly once in Phase 1 (evaluating rightward predecessor) and once in Phase 2 (evaluating leftward predecessor).
   Total relaxations per vertex: exactly 2.
   Overall operations: $2 \times N = \Theta(N) = \Theta(n^2)$, with zero priority queue operations.

---

### Solution 17: RNA Secondary Structure Prediction (Nussinov's Algorithm)

1. **Nussinov Recurrence**:
   Let $OPT[i, j]$ be the maximum number of base pairs on subsequence $s_i \dots s_j$.
   Base cases: $OPT[i, j] = 0$ for all $j - i \le 4$ (no kinks constraint).
   For $j - i > 4$:
   $$OPT[i, j] = \max \begin{cases}
       OPT[i, j-1] & \text{(base } j \text{ is unpaired)} \\
       \max_{\substack{i \le k < j - 4 \\ \{s_k, s_j\} \in \text{Pairs}}} \big( 1 + OPT[i, k-1] + OPT[k+1, j-1] \big) & \text{(base } j \text{ pairs with } k\text{)}
   \end{cases}$$
2. **Proof of Optimal Substructure**:
   Suppose in the optimal structure for $s_i \dots s_j$, base $j$ pairs with base $k$ ($i \le k < j - 4$).
   Because pairs are non-crossing (no pseudoknots), no pair can have one endpoint in $[i, k-1]$ and the other in $[k+1, j-1]$.
   The problem strictly decomposes into two disjoint, independent sub-intervals: $s_i \dots s_{k-1}$ and $s_{k+1} \dots s_{j-1}$.
   By the cut-and-paste argument, the number of pairs in each sub-interval must be maximal.
3. **Complexity**:
   Table size: $n \times n / 2$ states. Each state evaluates $O(n)$ choices of $k$.
   Time complexity: $\Theta(n^3)$. Space complexity: $\Theta(n^2)$.

---

### Solution 18: Fine-Grained Complexity: Why $O(n^{2-\epsilon})$ Edit Distance Refutes SETH

1. **Strong Exponential Time Hypothesis (SETH)**:
   Formulated by Impagliazzo and Paturi (2001): for every $\epsilon > 0$, there exists an integer $k \ge 3$ such that $k$-SAT cannot be solved in $O((2 - \epsilon)^N)$ time, where $N$ is the number of boolean variables.
2. **Backurs–Indyk Reduction (2015)**:
   Given a CNF formula $\Phi$ on $N$ variables with $M$ clauses:
   - Split variables into two sets $V_1, V_2$ of size $N/2$.
   - Form $2^{N/2}$ partial assignments for $V_1$, and $2^{N/2}$ partial assignments for $V_2$.
   - Construct gadget strings $X$ and $Y$ where each partial assignment is converted into a structured string block.
   - The total length of the generated strings is $n = \Theta(2^{N/2} \cdot \text{poly}(M))$.
   - The gadgets are engineered such that $\Phi$ is satisfiable if and only if the edit distance between $X$ and $Y$ is strictly below a designated threshold $\tau$.
3. **Consequences for Dynamic Programming**:
   If Edit Distance could be computed in $O(n^{2 - \epsilon})$ for some $\epsilon > 0$:
   $$T = O\big((2^{N/2})^{2 - \epsilon}\big) = O\big(2^{N(1 - \epsilon/2)}\big) = O\big((2 - \delta)^N\big)$$
   where $\delta = 2 - 2^{1 - \epsilon/2} > 0$.
   This would solve $k$-SAT in $(2 - \delta)^N$ time for all $k$, directly refuting SETH!
   Therefore, unless SETH is false, the classical $\Theta(m n) = \Theta(n^2)$ Dynamic Programming algorithm for Edit Distance **cannot be improved to strongly sub-quadratic time**. The textbook DP algorithm is conditionally optimal. $\blacksquare$
