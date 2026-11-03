# Greedy Algorithms — Complete Solutions (`solutions.md`)

**Module**: `01.02` — Greedy Algorithms  
**Reference Document**: [`exercises/problems.md`](problems.md)

---

## Level 0 — Foundational Mechanics & Traces

### Solution 1: Manual Trace of Interval Scheduling and Partitioning

#### Part 1: Earliest Finish Time (EFT) Trace
The intervals sorted by finish time $f_i$:
1. $I_1 = [1, 4]$ — Finish: $4$. **Accepted**. Next allowable start $\ge 4$.
2. $I_2 = [3, 5]$ — Start $3 < 4$. **Rejected** (conflicts with $I_1$).
3. $I_3 = [0, 6]$ — Start $0 < 4$. **Rejected** (conflicts with $I_1$).
4. $I_4 = [5, 7]$ — Start $5 \ge 4$. **Accepted**. Next allowable start $\ge 7$.
5. $I_5 = [3, 8]$ — Start $3 < 7$. **Rejected** (conflicts with $I_4$).
6. $I_6 = [5, 9]$ — Start $5 < 7$. **Rejected** (conflicts with $I_4$).
7. $I_7 = [6, 10]$ — Start $6 < 7$. **Rejected** (conflicts with $I_4$).
8. $I_8 = [8, 11]$ — Start $8 \ge 7$. **Accepted**. Next allowable start $\ge 11$.

**Final Chosen Subset**: $\{I_1, I_4, I_8\}$ of size $3$.

#### Part 2: Interval Partitioning Trace
Intervals sorted by start time $s_i$:
- $I_3 = [0, 6]$
- $I_1 = [1, 4]$
- $I_2 = [3, 5]$
- $I_5 = [3, 8]$
- $I_4 = [5, 7]$
- $I_6 = [5, 9]$
- $I_7 = [6, 10]$
- $I_8 = [8, 11]$

We maintain a min-heap of `(finish_time, track_id)`:
1. $I_3 [0, 6]$: Heap empty $\implies$ Allocate **Track 1** (busy until 6). Heap: `[(6, 1)]`.
2. $I_1 [1, 4]$: Earliest free is $6 > 1 \implies$ Allocate **Track 2** (busy until 4). Heap: `[(4, 2), (6, 1)]`.
3. $I_2 [3, 5]$: Earliest free is $4 > 3 \implies$ Allocate **Track 3** (busy until 5). Heap: `[(4, 2), (5, 3), (6, 1)]`.
4. $I_5 [3, 8]$: Earliest free is $4 > 3 \implies$ Allocate **Track 4** (busy until 8). Heap: `[(4, 2), (5, 3), (6, 1), (8, 4)]`.
5. $I_4 [5, 7]$: Earliest free is $4 \le 5 \implies$ Re-use **Track 2** (now busy until 7). Heap: `[(5, 3), (6, 1), (7, 2), (8, 4)]`.
6. $I_6 [5, 9]$: Earliest free is $5 \le 5 \implies$ Re-use **Track 3** (now busy until 9). Heap: `[(6, 1), (7, 2), (8, 4), (9, 3)]`.
7. $I_7 [6, 10]$: Earliest free is $6 \le 6 \implies$ Re-use **Track 1** (now busy until 10). Heap: `[(7, 2), (8, 4), (9, 3), (10, 1)]`.
8. $I_8 [8, 11]$: Earliest free is $7 \le 8 \implies$ Re-use **Track 2** (now busy until 11). Heap: `[(8, 4), (9, 3), (10, 1), (11, 2)]`.

**Total Tracks Allocated**: $4$.  
**Depth Verification**: At time $t = 3.5$, intervals $I_3 [0,6], I_1 [1,4], I_2 [3,5], I_5 [3,8]$ are all simultaneously active. Hence the depth $d = 4$. By the depth lower-bound theorem, exactly 4 tracks are necessary and sufficient.

---

### Solution 2: Huffman Tree Construction and Average Codeword Length

#### Priority Queue Merges:
1. Initial queue: `[(0.05, F), (0.08, E), (0.12, D), (0.18, C), (0.25, B), (0.32, A)]`.
2. Pop $F (0.05), E (0.08) \implies N_1 = (EF, 0.13)$.  
   Queue: `[(0.12, D), (0.13, N_1), (0.18, C), (0.25, B), (0.32, A)]`.
3. Pop $D (0.12), N_1 (0.13) \implies N_2 = (D(EF), 0.25)$.  
   Queue: `[(0.18, C), (0.25, B), (0.25, N_2), (0.32, A)]`.
4. Pop $C (0.18), B (0.25) \implies N_3 = (CB, 0.43)$.  
   Queue: `[(0.25, N_2), (0.32, A), (0.43, N_3)]`.
5. Pop $N_2 (0.25), A (0.32) \implies N_4 = (N_2 A, 0.57)$.  
   Queue: `[(0.43, N_3), (0.57, N_4)]`.
6. Pop $N_3 (0.43), N_4 (0.57) \implies Root (1.00)$.

#### Code Assignments:
Assign $0$ for left child, $1$ for right child:
- Root left $\to N_3 (0.43)$:
  - $N_3$ left $\to C (0.18)$: Code **`00`** (length 2)
  - $N_3$ right $\to B (0.25)$: Code **`01`** (length 2)
- Root right $\to N_4 (0.57)$:
  - $N_4$ right $\to A (0.32)$: Code **`11`** (length 2)
  - $N_4$ left $\to N_2 (0.25)$:
    - $N_2$ left $\to D (0.12)$: Code **`100`** (length 3)
    - $N_2$ right $\to N_1 (0.13)$:
      - $N_1$ left $\to F (0.05)$: Code **`1010`** (length 4)
      - $N_1$ right $\to E (0.08)$: Code **`1011`** (length 4)

#### Expected Length:
$$L(T) = 0.32 \times 2 + 0.25 \times 2 + 0.18 \times 2 + 0.12 \times 3 + 0.08 \times 4 + 0.05 \times 4$$
$$L(T) = 0.64 + 0.50 + 0.36 + 0.36 + 0.32 + 0.20 = 2.38 \text{ bits/char}$$
Fixed 3-bit encoding uses $3.0$ bits/char. Huffman saves $(3.0 - 2.38)/3.0 \approx 20.7\%$.  
Entropy lower bound: $H = -\sum f_i \log_2 f_i \approx 2.336$ bits. $L(T) = 2.38$ is strictly optimal and within $[H, H+1)$.

---

### Solution 3: Minimizing Maximum Lateness Step-by-Step Trace

Jobs sorted by deadline $d_i$:
1. Job 3: $p_3 = 1, d_3 = 4$
2. Job 1: $p_1 = 2, d_1 = 5$
3. Job 2: $p_2 = 4, d_2 = 7$
4. Job 5: $p_5 = 5, d_5 = 9$
5. Job 4: $p_4 = 3, d_4 = 11$

Schedule execution table:
| Job | $p_i$ | Start $s_i$ | Completion $C_i$ | Deadline $d_i$ | Lateness $L_i = \max(0, C_i - d_i)$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 3 | 1 | 0 | 1 | 4 | $\max(0, 1 - 4) = 0$ |
| 1 | 2 | 1 | 3 | 5 | $\max(0, 3 - 5) = 0$ |
| 2 | 4 | 3 | 7 | 7 | $\max(0, 7 - 7) = 0$ |
| 5 | 5 | 7 | 12 | 9 | $\max(0, 12 - 9) = 3$ |
| 4 | 3 | 12 | 15 | 11 | $\max(0, 15 - 11) = 4$ |

**Maximum Lateness**: $L_{\max} = \max(0, 0, 0, 3, 4) = 4$ (incurred by Job 4).

---

## Level 1 — Classical Exchange Arguments & Structural Lower Bounds

### Solution 4: Highway Cellular Tower Placement (Greedy Stays Ahead)

**Algorithm**:
Sort house positions $x_1 < x_2 < \dots < x_n$.
1. Place first tower at $z_1 = x_1 + R$. It covers all houses in $[x_1, x_1 + 2R]$.
2. Let $x_{i_2}$ be the first house strictly to the right of $z_1 + R$ (i.e. $x_{i_2} > x_1 + 2R$).
3. Place tower $z_2 = x_{i_2} + R$.
4. Repeat until all houses are covered. Time complexity $O(n)$ after sorting.

**Proof of Optimality (Greedy Stays Ahead)**:
Let the greedy algorithm place $k$ towers at $z_1 < z_2 < \dots < z_k$. Let $\mathcal{O}$ be any valid placement of $m$ towers at $y_1 < y_2 < \dots < y_m$.
**Claim**: For all $r \in \{1, \dots, \min(k, m)\}$, $z_r \ge y_r$.
*Base Case ($r=1$)*: To cover house $x_1$, any tower must be placed at $y_1 \ge x_1 - R$ and $y_1 \le x_1 + R$. Since greedy chooses $z_1 = x_1 + R$, $z_1 \ge y_1$.
*Inductive Step*: Assume $z_r \ge y_r$. In greedy, $z_{r+1} = x_{i_{r+1}} + R$, where $x_{i_{r+1}}$ is the leftmost house not covered by $z_r$.
Because $z_r \ge y_r$, the coverage window $[z_r - R, z_r + R]$ extends at least as far right as $[y_r - R, y_r + R]$.
Thus, $x_{i_{r+1}}$ is also not covered by $y_r$ (or any earlier tower $y_1, \dots, y_r$).
Therefore, the optimal solution must cover $x_{i_{r+1}}$ using a tower $y_j$ with $j \ge r+1$. In particular, $y_{r+1} \le x_{i_{r+1}} + R$.
Since $z_{r+1} = x_{i_{r+1}} + R$, we have $z_{r+1} \ge y_{r+1}$.
*Conclusion*: If $m < k$, then $y_m$ covers all houses, so $y_m + R \ge x_n$. But by the claim, $z_m \ge y_m \implies z_m + R \ge x_n$, so greedy would have stopped at step $m$ or earlier, contradicting that greedy needed $k > m$ towers. Hence $k \le m$, and greedy is optimal. $\blacksquare$

---

### Solution 5: Proof of the Interval Partitioning Depth Certificate

1. **Lower Bound**: Let $t^* \in \mathbb{R}$ be a point where depth $d$ is attained. There exist $d$ intervals $I_{(1)}, \dots, I_{(d)}$ such that $t^* \in I_{(j)}$ for all $j \in \{1, \dots, d\}$. If any two of these intervals were assigned to the same track, that track would contain two intervals simultaneously active at $t^*$, violating track compatibility. Hence, at least $d$ tracks are required by any valid schedule.
2. **Greedy Upper Bound**: Consider the greedy algorithm sorting by start times. Suppose it attempts to allocate a new track $d' = d + 1$ to interval $I$.
   This happens if and only if all $d$ previously existing tracks are currently occupied at start time $s(I)$.
   That means there are $d$ distinct intervals, each currently running on tracks $1, \dots, d$, that started at or before $s(I)$ and finish after $s(I)$.
   Together with interval $I$ itself (which also runs at time $s(I)$), there are $d + 1$ mutually overlapping intervals at time $s(I)$.
   This contradicts the definition of $d$ as the *maximum* depth.
   Therefore, greedy never allocates track $d + 1$.
3. **Optimality**: Since $\text{Tracks}(\text{Greedy}) \le d$ and $\text{Tracks}(\mathcal{O}) \ge d$ for all valid $\mathcal{O}$, $\text{Tracks}(\text{Greedy}) = d = \text{OPT}$. $\blacksquare$

---

### Solution 6: Minimizing Total Completion Time (Smith's Rule)

1. **Greedy Rule**: Sort jobs in ascending order of processing time $p_1 \le p_2 \le \dots \le p_n$ (Shortest Processing Time First — SPT).
2. **Exchange Proof**: Let $\mathcal{O}$ be an optimal schedule. If $\mathcal{O}$ does not follow SPT, there must exist two adjacent jobs $i$ and $j$ in $\mathcal{O}$ such that job $i$ is executed immediately before job $j$, but $p_i > p_j$ (an adjacent inversion).
   Let $T$ be the start time of job $i$.
   In $\mathcal{O}$:
   - Completion of $i$: $C_i = T + p_i$
   - Completion of $j$: $C_j = T + p_i + p_j$
   - Combined completion sum: $C_i + C_j = 2T + 2p_i + p_j$.
   Jobs scheduled after $j$ start at $T + p_i + p_j$, which is invariant to the relative ordering of $i$ and $j$.
   Now swap $i$ and $j$ to form schedule $\mathcal{O}'$:
   - In $\mathcal{O}'$, $C'_j = T + p_j$ and $C'_i = T + p_j + p_i$.
   - Combined completion sum: $C'_j + C'_i = 2T + 2p_j + p_i$.
   Difference:
   $$(C'_j + C'_i) - (C_i + C_j) = p_j - p_i < 0 \quad (\text{since } p_i > p_j).$$
   Thus, swapping reduces the total completion time, contradicting the optimality of $\mathcal{O}$. Hence the optimal schedule cannot have any inversions and must equal the SPT schedule.
3. **Generalization (Smith's Rule)**: With weights $w_i > 0$, the change in objective when swapping adjacent jobs $i, j$ is $w_j p_i - w_i p_j$. Thus the schedule is optimal if and only if jobs are sorted in descending order of ratio $w_i / p_i$. $\blacksquare$

---

## Level 2 — FIUBA TDA Canonical Problems & Counterexample Refutations

### Solution 7: Refuting Greedy Heuristics for 0/1 Knapsack

Capacity $W = 100$.

1. **Maximum Value First Refutation**:
   - Items: $A = (v=100, w=100)$, $B = (v=60, w=50)$, $C = (v=60, w=50)$.
   - Heuristic chooses item $A$ (value 100, weight 100). Total value = 100.
   - Optimal choice: items $B$ and $C$ (weight $50+50=100$, total value $60+60=120 > 100$).
2. **Minimum Weight First Refutation**:
   - Items: $A = (v=1, w=1)$, $B = (v=100, w=100)$.
   - Heuristic chooses item $A$ (weight 1), knapsack has 99 remaining, cannot fit $B$. Total value = 1.
   - Optimal choice: item $B$ (value 100).
3. **Maximum Value Density First Refutation**:
   - Items: $A = (v=12, w=10) \implies \text{density } 1.2$.
   - Items $B = (v=50, w=50) \implies \text{density } 1.0$.
   - Items $C = (v=50, w=50) \implies \text{density } 1.0$.
   - Capacity $W = 100$.
   - Heuristic takes $A$ (weight 10, value 12). Remaining capacity 90. Can take at most one of $B$ or $C$. Total value = $12 + 50 = 62$.
   - Optimal choice: take $\{B, C\}$ of total weight 100, total value $50 + 50 = 100 > 62$.

---

### Solution 8: Canonical vs. Non-Canonical Monetary Coin Systems

1. **Denominations $\{1, 3, 4\}$, Target $V = 6$**:
   - Greedy choice: Largest coin $\le 6$ is $4$. Remaining amount: $6 - 4 = 2$.
   - Largest coin $\le 2$ is $1$. Remaining: $1$.
   - Next coin: $1$.
   - Greedy coin set: $\{4, 1, 1\}$ (3 coins).
   - Optimal coin set: $\{3, 3\}$ (2 coins). Greedy is suboptimal.
2. **Denominations $\{1, 4, 5\}$, Target $V = 8$**:
   - Greedy choice: Largest coin $\le 8$ is $5$. Remaining: $8 - 5 = 3$.
   - Next coins: three $1$s.
   - Greedy coin set: $\{5, 1, 1, 1\}$ (4 coins).
   - Optimal coin set: $\{4, 4\}$ (2 coins).
3. **Proof for Super-Increasing / Multiple Systems ($c_i$ is a multiple of $c_{i+1}$)**:
   Let $c_1 > c_2 > \dots > c_k = 1$ such that $c_i = m_i c_{i+1}$ for integers $m_i \ge 2$.
   In any valid optimal representation, the number of coins of denomination $c_{i+1}$ must be strictly less than $m_i$; otherwise, replacing $m_i$ coins of denomination $c_{i+1}$ by a single coin of denomination $c_i$ would strictly reduce the total number of coins without changing the sum.
   Therefore, the representation is unique and identical to the base-radix representation produced by the division algorithm (greedy). Hence greedy is always optimal. $\blacksquare$

---

### Solution 9: Gas Station / Vehicle Refueling on a Highway

1. **Algorithm**:
   Initialize current position $x = 0$, station count $= 0$.
   While $x + M < D$:
   - Look ahead at all gas stations with $d_i \le x + M$.
   - Select the station $d^*$ that maximizes distance from $x$ (i.e. the furthest reachable station).
   - Stop at $d^*$, increment count, and set $x = d^*$.
   Time complexity: $O(n)$ with a single two-pointer scan.

2. **Greedy Stays Ahead Proof**:
   Let greedy choose stations $g_1, g_2, \dots, g_k$ and any optimal solution choose $o_1, o_2, \dots, o_m$.
   **Claim**: For all $r \le \min(k, m)$, $g_r \ge o_r$.
   - *Base case ($r=1$)*: Greedy chooses the furthest station reachable from $0$ within distance $M$. Any valid first stop $o_1$ must satisfy $o_1 \le M$, so $g_1 \ge o_1$.
   - *Induction*: Assume $g_r \ge o_r$. The optimal solution's next stop $o_{r+1}$ must satisfy $o_{r+1} \le o_r + M \le g_r + M$.
   Since $o_{r+1}$ is reachable from $g_r$, and greedy picks the furthest station reachable from $g_r$, we have $g_{r+1} \ge o_{r+1}$.
   - If $m < k$, then $o_m + M \ge D$, which implies $g_m + M \ge D$. Greedy would have reached the destination $D$ at stop $m$, contradicting $k > m$. Thus $k \le m$. $\blacksquare$

---

## Level 3 — Graph and Tree Greedy Algorithms

### Solution 10: Minimum Bottleneck Spanning Tree (MBST) vs MST

1. **Proof that every MST is an MBST**:
   Let $T$ be an MST of $G$, and let $e^* = (u, v)$ be an edge in $T$ of maximum weight $w(e^*) = W$.
   Removing $e^*$ partitions $V$ into two disjoint cuts $S$ and $V \setminus S$.
   Every spanning tree $T'$ of $G$ must contain at least one edge crossing the cut $(S, V \setminus S)$.
   By the Cut Property of MSTs, $e^*$ is a minimum-weight edge crossing $(S, V \setminus S)$ among edges in $T$. In fact, by the Cycle Property, for any other crossing edge $e' = (x, y)$, $w(e') \ge w(e^*)$ (otherwise adding $e'$ to $T$ would create a cycle containing $e^*$, and replacing $e^*$ with $e'$ would decrease $T$'s weight).
   Therefore, any spanning tree $T'$ must contain an edge crossing $(S, V \setminus S)$ with weight $\ge w(e^*)$.
   Hence $\max_{e \in T'} w(e) \ge w(e^*) = \max_{e \in T} w(e)$.
   Thus $T$ minimizes the maximum edge weight and is an MBST.
2. **Counterexample (MBST is not necessarily an MST)**:
   Consider triangle $K_3$ with vertices $\{A, B, C\}$ and edge weights:
   $w(A, B) = 1, \quad w(B, C) = 2, \quad w(C, A) = 2$.
   - Tree $T_1 = \{(A, B), (A, C)\}$ has weights $\{1, 2\}$, total weight $3$, max weight $2$.
   - Tree $T_2 = \{(B, C), (A, C)\}$ has weights $\{2, 2\}$, total weight $4$, max weight $2$.
   Both trees have maximum edge weight $2$, so both are MBSTs.
   However, $T_2$ has total weight $4 > 3$, so $T_2$ is an MBST but **not** an MST.
3. **Kruskal's Algorithm**: Since Kruskal's algorithm always outputs an MST, and every MST is an MBST, Kruskal's algorithm automatically outputs an MBST.

---

### Solution 11: Maximum Weight Acyclic Subgraph (Feedback Edge Set Duality)

1. **Algorithm**: Sort all edges of $G$ in descending order of weight: $w(e_1) \ge w(e_2) \ge \dots \ge w(e_m)$.
   Initialize $F = \emptyset$.
   For each edge $e_i$: if $F \cup \{e_i\}$ does not contain a cycle (checked via Disjoint Set), add $e_i$ to $F$.
2. **Matroid Optimality**:
   The graphic matroid $M = (E, \mathcal{I})$ has independent sets consisting of all acyclic edge subsets (forests).
   By Edmonds' Theorem, the greedy algorithm that iteratively includes the heaviest available independent element is guaranteed to produce a maximum-weight independent set (maximum weight spanning forest).
3. **Feedback Edge Set Duality**:
   A Feedback Edge Set $K \subseteq E$ is a set of edges whose removal leaves an acyclic graph $G' = (V, E \setminus K)$.
   The weight of $K$ is $w(K) = \sum_{e \in E} w(e) - \sum_{e \in E \setminus K} w(e)$.
   Since $\sum_{e \in E} w(e)$ is constant, minimizing $w(K)$ is mathematically equivalent to maximizing the weight of the forest $F = E \setminus K$.
   Therefore, if $F^*$ is the maximum-weight spanning forest produced by the greedy algorithm, $K^* = E \setminus F^*$ is guaranteed to be a Minimum Weight Feedback Edge Set.

---

### Solution 12: Minimum Dominating Set and Vertex Cover on Trees

1. **Vertex Cover Algorithm**:
   Root the tree at an arbitrary node $r$. Traverse vertices bottom-up (post-order).
   For any leaf $v$ with parent $p(v)$: if the edge $(v, p(v))$ is not yet covered, add $p(v)$ to the vertex cover $C$.
2. **Exchange Proof for Vertex Cover**:
   Suppose an optimal vertex cover $\mathcal{O}$ does not pick $p(v)$.
   Since the edge $(v, p(v))$ must be covered by $\mathcal{O}$, $\mathcal{O}$ must pick $v$.
   Construct $\mathcal{O}' = (\mathcal{O} \setminus \{v\}) \cup \{p(v)\}$.
   $|\mathcal{O}'| \le |\mathcal{O}|$.
   The only edges incident to $v$ is $(v, p(v))$, which is covered by $p(v)$ in $\mathcal{O}'$.
   Furthermore, $p(v)$ covers edges to all other children and to its parent. Thus $\mathcal{O}'$ covers every edge that $\mathcal{O}$ covered, plus potentially more.
   Hence $\mathcal{O}'$ is a valid vertex cover with $|\mathcal{O}'| \le |\mathcal{O}|$, proving choosing $p(v)$ is optimal.
3. **Minimum Dominating Set on Trees**:
   Traverse bottom-up. If node $u$ is not dominated, pick $p(u)$ into the dominating set.
   *Exchange argument*: Node $u$ can only be dominated by itself, one of its children, or its parent $p(u)$.
   Since all children of $u$ were already processed and have no remaining undominated descendants, choosing a child of $u$ dominates at most that child and $u$.
   Choosing $u$ dominates $u$ and $p(u)$.
   Choosing $p(u)$ dominates $u$, $p(u)$, all siblings of $u$, and the grandparent $p(p(u))$.
   Thus, the neighborhood dominated by $p(u)$ strictly supersets the neighborhood of $u$ in the remaining undominated subproblem. Hence picking $p(u)$ is never worse than picking $u$. $\blacksquare$

---

## Level 4 — Advanced Caching, Matroids & Scheduling Variants

### Solution 13: Optimality of Belady's Farthest-in-Future Offline Caching

1. **Reduced Schedule**:
   A schedule is *reduced* if it only brings an item into the cache at step $i$ if that item is requested at step $i$.
   *Lemma*: Any schedule $\mathcal{S}$ can be converted into a reduced schedule $\bar{\mathcal{S}}$ with no more misses than $\mathcal{S}$.
   *Proof*: If $\mathcal{S}$ prefetches item $d$ at step $i$ when $d$ is not requested, delay loading $d$ until the moment $d$ is actually requested. This cannot cause an eviction to occur earlier and cannot cause any additional cache misses.

2. **Invariant Exchange Proof**:
   We prove by induction on $i \ge 0$ that there exists an optimal reduced schedule $\mathcal{S}^*$ that matches the decisions of FF on the first $i$ steps.
   *Base Case ($i=0$)*: Trivial.
   *Inductive Step*: Assume there exists an optimal schedule $\mathcal{S}$ agreeing with FF on the first $i-1$ steps.
   At step $i$, let requested item be $d$.
   - If $d$ is in both caches, no miss occurs; both do nothing.
   - If a miss occurs, let FF evict item $e$ (whose next access time $t_e$ is maximal).
   If $\mathcal{S}$ also evicts $e$, the induction hypothesis holds for $i$.
   If $\mathcal{S}$ evicts $f \ne e$, we construct a schedule $\mathcal{S}'$ that evicts $e$ instead of $f$ at step $i$.
   At step $i$, cache of $\mathcal{S}'$ is $C' = (C \setminus \{e\}) \cup \{d\}$, whereas cache of $\mathcal{S}$ is $C = (C \setminus \{f\}) \cup \{d\}$.
   Notice $C'$ and $C$ differ only in that $\mathcal{S}'$ holds $f$ while $\mathcal{S}$ holds $e$.
   We let $\mathcal{S}'$ mirror $\mathcal{S}$ until step $t$, the first time that either $e$ or $f$ is requested.
   Because $e$ is farthest in future, $f$ must be requested before or at the same time as $e$ ($t_f \le t_e$).
   Therefore, at step $t$, the requested item must be $f$ (not $e$):
   - At step $t$, request is $f$. $\mathcal{S}'$ already has $f$ in cache $\implies$ HIT for $\mathcal{S}'$!
   Meanwhile $\mathcal{S}$ does not have $f$, so $\mathcal{S}$ incurs a MISS.
   At this point, $\mathcal{S}'$ can evict whatever $\mathcal{S}$ evicts (or re-align caches completely).
   Throughout, $\mathcal{S}'$ incurred no more misses than $\mathcal{S}$.
   Hence $\mathcal{S}'$ is optimal and agrees with FF on steps $1, \dots, i$. $\blacksquare$

---

### Solution 14: Unit-Length Job Scheduling with Deadlines and Penalties

1. **Matroid Axioms**:
   Let $S$ be the set of jobs. A subset $A \subseteq S$ is independent ($A \in \mathcal{I}$) if all jobs in $A$ can be scheduled on-time.
   By Jackson's theorem, $A \in \mathcal{I} \iff \forall t \in \{1, \dots, n\}, |\{j \in A \mid d_j \le t\}| \le t$.
   - *Hereditary*: If $A \in \mathcal{I}$ and $B \subseteq A$, for any $t$, $|\{j \in B \mid d_j \le t\}| \le |\{j \in A \mid d_j \le t\}| \le t$. Thus $B \in \mathcal{I}$.
   - *Augmentation*: Let $A, B \in \mathcal{I}$ with $|B| > |A|$. Suppose for contradiction that no $j \in B \setminus A$ can be added to $A$. Then for all $j \in B \setminus A$, $A \cup \{j\}$ violates the condition for some $t$. Standard counting shows $|B| \le |A|$, a contradiction.
   Hence $(S, \mathcal{I})$ is a matroid.

2. **Greedy Algorithm**:
   Sort jobs such that $w_1 \ge w_2 \ge \dots \ge w_n$.
   For each job $i$: find the largest available integer time slot $t \le d_i$. If such slot $t \ge 1$ exists, assign job $i$ to slot $t$. If no such slot exists, job $i$ cannot be scheduled on-time (incurring its penalty).

3. **Disjoint Set Union Slot Reservation**:
   Maintain a DSU with elements $0, 1, \dots, n$.
   Each slot $t$ belongs to a set whose representative `find(t)` is the largest available slot $\le t$.
   Initially `parent[t] = t` for all $t$.
   To schedule job with deadline $d_i$:
   - $t = \text{find}(d_i)$.
   - If $t == 0$, no slot available; reject job.
   - If $t > 0$, assign job to slot $t$, and union $t$ with $t-1$: `parent[t] = find(t-1)`.
   Each union and find operation takes $O(\alpha(n))$ time, yielding $O(n \log n)$ total time (dominated by sorting).

---

### Solution 15: Huffman Coding Structural Bounds & Fibonacci Trees

1. **Fibonacci Frequencies**:
   Frequencies are $F_1 = 1, F_2 = 1, F_3 = 2, F_4 = 3, \dots, F_n$.
   - Step 1: Merges $F_1(1)$ and $F_2(1) \implies$ internal node of weight $2$.
   The queue now has: weight $2$, $F_3(2), F_4(3), \dots$.
   - Step 2: The two smallest nodes are the merged node ($2$) and $F_3(2)$. Merged weight: $2 + 2 = 4$.
   By induction, at step $k$, the merged subtree has weight $\sum_{j=1}^{k+1} F_j = F_{k+3} - 1$.
   The next smallest original node is $F_{k+2}$.
   Since $F_{k+2} \le F_{k+3} - 1 < F_{k+3}$, the two smallest elements in the priority queue are always the newly formed internal node and the next Fibonacci symbol $F_{k+2}$.
   Thus, every merge combines the existing tree with exactly one new leaf.
   The resulting tree is a single path (vine) of maximum depth $n - 1$.

2. **Dyadic Frequencies ($f_i = 2^{-k_i}$)**:
   The Shannon entropy is $H(\Sigma) = -\sum_{i=1}^n f_i \log_2 f_i = \sum_{i=1}^n f_i k_i$.
   Kraft's inequality states that a prefix-free binary tree with depths $l_i$ exists if and only if $\sum 2^{-l_i} \le 1$.
   Setting $l_i = k_i$, we have $\sum 2^{-l_i} = \sum f_i = 1$.
   Since $l_i = -\log_2 f_i$ is an integer for every $i$, Kraft's inequality is satisfied with exact equality.
   Huffman's algorithm achieves optimal prefix codes, so its depths must satisfy $\text{depth}(i) = k_i$.
   Consequently:
   $$L(T) = \sum_{i=1}^n f_i \cdot \text{depth}(i) = \sum_{i=1}^n f_i k_i = H(\Sigma).$$
   The average code length matches Shannon entropy identically. $\blacksquare$

---

## Level 5 — Research-Grade Combinatorial Optimization & Submodular Bounds

### Solution 16: Greedy Set Cover and the Harmonic Number Approximation Ratio

1. **Pigeonhole Step**:
   Let $\mathcal{C}^* = \{S_1^*, \dots, S_{k^*}^*\}$ be the optimal set cover of size $k^*$.
   At any intermediate iteration of greedy, let $R$ be the set of currently uncovered elements, with $|R| = r$.
   Since $\mathcal{C}^*$ covers all elements of $U$, it also covers $R$:
   $$\bigcup_{j=1}^{k^*} (S_j^* \cap R) = R.$$
   By the union bound / pigeonhole principle:
   $$\sum_{j=1}^{k^*} |S_j^* \cap R| \ge |R| = r \implies \max_{j} |S_j^* \cap R| \ge \frac{r}{k^*}.$$
   Since the greedy algorithm picks the set maximizing $|S \cap R|$, the set $S_{\text{greedy}}$ chosen must cover at least $\frac{r}{k^*}$ newly uncovered elements.

2. **Harmonic Bound**:
   Assign a cost of $1$ to each set chosen by greedy. When greedy chooses set $S$ covering $|S \cap R|$ new elements, distribute the cost of $1$ equally among these newly covered elements:
   $$\text{cost}(e) = \frac{1}{|S \cap R|} \le \frac{k^*}{r},$$
   where $r$ is the number of uncovered elements remaining when $e$ was covered.
   Let the elements of $U$ be labeled $e_1, e_2, \dots, e_n$ in the reverse order in which they were covered by greedy (so $e_k$ was covered when at least $k$ elements remained uncovered).
   Then:
   $$\text{cost}(e_k) \le \frac{k^*}{k}.$$
   The total number of sets chosen by greedy is the sum of costs of all elements:
   $$|\mathcal{C}_{\text{greedy}}| = \sum_{e \in U} \text{cost}(e) \le \sum_{k=1}^n \frac{k^*}{k} = k^* \sum_{k=1}^n \frac{1}{k} = k^* \cdot H_n.$$
   Since $H_n = \ln n + \gamma + O(1/n) \le \ln n + 1$, greedy achieves an $H_n$-approximation.

3. **Tight Lower-Bound Construction**:
   Let universe $U = \{1, 2, \dots, n\}$.
   Optimal cover has $k^* = 2$: $S_1^* = \{1, \dots, n/2\}$, $S_2^* = \{n/2+1, \dots, n\}$.
   Define adversary sets:
   $A_1$ covers $n/2$ elements (say half of $S_1^*$ and half of $S_2^*$).
   $A_2$ covers half of the remaining elements.
   At step $i$, $A_i$ covers $|R|/2 + \epsilon$ elements, while $S_1^*$ and $S_2^*$ each cover only $|R|/2$.
   Greedy picks $A_1, A_2, \dots, A_{\log_2 n}$, requiring $\Theta(\log n)$ sets, whereas $\mathcal{C}^* = \{S_1^*, S_2^*\}$ has size $2$.
   Ratio is $\frac{1}{2}\log_2 n = \Theta(H_n)$. $\blacksquare$

---

### Solution 17: Proof of Edmonds' Matroid Greedy Theorem

1. **Matroid Axioms**:
   A pair $M = (E, \mathcal{I})$ is a matroid if:
   - (I1) $\emptyset \in \mathcal{I}$.
   - (I2) (Hereditary) If $A \in \mathcal{I}$ and $B \subseteq A$, then $B \in \mathcal{I}$.
   - (I3) (Exchange) If $A, B \in \mathcal{I}$ with $|A| < |B|$, there exists $x \in B \setminus A$ such that $A \cup \{x\} \in \mathcal{I}$.

2. **Proof that Greedy is Optimal on Matroids**:
   Let elements be sorted $w(e_1) \ge w(e_2) \ge \dots \ge w(e_m) \ge 0$.
   Define $w(e_{m+1}) = 0$, and subsets $E_k = \{e_1, \dots, e_k\}$ for $k = 1, \dots, m$.
   For any subset $A \subseteq E$, we express $w(A)$ via telescoping summation:
   $$w(A) = \sum_{e_i \in A} w(e_i) = \sum_{i=1}^m w(e_i) (|A \cap E_i| - |A \cap E_{i-1}|) = \sum_{i=1}^m (w(e_i) - w(e_{i+1})) |A \cap E_i|.$$
   Because $w(e_i) - w(e_{i+1}) \ge 0$, maximizing $w(A)$ is equivalent to simultaneously maximizing each rank term $|A \cap E_i|$.
   By the definition of the greedy algorithm, at each prefix $E_i$, greedy maintains a maximal independent subset $G \cap E_i$.
   By the Matroid Exchange Axiom (I3), all maximal independent subsets of $E_i$ have the exact same cardinality, called the rank $r(E_i)$.
   Thus, for the greedy solution $G$:
   $$|G \cap E_i| = r(E_i) \ge |A \cap E_i| \quad \text{for any independent set } A \in \mathcal{I}.$$
   Since each term $|G \cap E_i| \ge |A \cap E_i|$ and $(w(e_i) - w(e_{i+1})) \ge 0$, we have:
   $$w(G) = \sum_{i=1}^m (w(e_i) - w(e_{i+1})) |G \cap E_i| \ge \sum_{i=1}^m (w(e_i) - w(e_{i+1})) |A \cap E_i| = w(A).$$
   Therefore, greedy finds the maximum weight independent set for any non-negative weight function.

3. **Converse Proof**:
   Suppose $M = (E, \mathcal{I})$ satisfies (I1) and (I2), but violates (I3).
   Then there exist $A, B \in \mathcal{I}$ with $|A| < |B|$ such that for all $x \in B \setminus A$, $A \cup \{x\} \notin \mathcal{I}$.
   Let $k = |A|$. Choose weight function:
   $$w(e) = \begin{cases} 1 + 2\epsilon & \text{if } e \in A \\ 1 + \epsilon & \text{if } e \in B \setminus A \\ 0 & \text{otherwise} \end{cases}$$
   for sufficiently small $\epsilon > 0$.
   The greedy algorithm will first consider all elements of $A$ and pick all of them, obtaining $A$ of weight $k(1 + 2\epsilon)$.
   Greedy then considers elements of $B \setminus A$, but by assumption, no element can be added without violating independence.
   Thus greedy terminates with weight $k(1 + 2\epsilon)$.
   However, the independent set $B$ has weight $|B \cap A|(1 + 2\epsilon) + |B \setminus A|(1 + \epsilon) \ge |B|(1 + \epsilon) \ge (k+1)(1 + \epsilon)$.
   For small $\epsilon$, $(k+1)(1 + \epsilon) > k(1 + 2\epsilon)$, so greedy fails.
   Hence (I3) is necessary. $\blacksquare$

---

### Solution 18: Competitive Ratio Lower Bound for Online Interval Scheduling

1. **Non-Preemptive Lower Bound**:
   Adversary starts by releasing interval $I_1 = [0, 100]$ of value $1$.
   - **Case A**: If the algorithm rejects $I_1$, the adversary terminates the sequence. The algorithm has value $0$, while offline optimum could accept $I_1$ with value $1$. Competitive ratio is $\infty$.
   - **Case B**: If the algorithm accepts $I_1$, the adversary immediately releases $N$ pairwise disjoint short intervals $J_1, \dots, J_N \subset (0, 100)$ each of value $1$.
   Since the algorithm committed to $I_1$ and cannot preempt, it cannot accept any $J_k$. Its total value remains $1$.
   The offline optimum rejects $I_1$ and accepts all $J_1, \dots, J_N$, obtaining value $N$.
   The competitive ratio is $\frac{\text{OPT}}{\text{ALG}} = N$, which can be made arbitrarily large.

2. **Preemptive Lower Bound of 4**:
   Suppose preemption is allowed.
   Let an interval have value proportional to its length.
   Adversary releases $I_1 = [0, 1]$ of length $1$.
   If algorithm rejects, sequence ends $\implies$ ratio $\infty$.
   If algorithm accepts, adversary releases $I_2 = [\epsilon, 1 + x]$ of length $1 + x - \epsilon$ that overlaps $I_1$.
   To force preemption, choose $x$ such that algorithm is forced to choose between keeping $I_1$ (value 1) or aborting $I_1$ to take $I_2$ (wasting the effort on $I_1$).
   By constructing a geometric cascade of intervals where each interval has value $v_{k+1} = \alpha v_k$, if the algorithm preempts at each step, it discards $\sum_{j=1}^k v_j$, whereas if it stops preempting, the adversary terminates.
   Setting the adversary's choice parameters to balance the worst-case ratio yields:
   $$c \ge \frac{1 + x}{x - 1} \implies \text{minimizing over thresholds gives } c \ge 4.$$
   Thus no deterministic online algorithm can achieve a competitive ratio better than $4$. $\blacksquare$
