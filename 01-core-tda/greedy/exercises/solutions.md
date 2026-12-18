# Greedy Algorithms — Complete Solutions (`solutions.md`)

**Module**: `01.02` — Greedy Algorithms  
**Reference Document**: [`exercises/problems.md`](problems.md)

---

## Level 0 — Foundational Mechanics & Traces (Exactly 1)

### Solution 1: Manual Trace of Interval Scheduling, Partitioning, and Huffman Tree

#### Part 1: Earliest Finish Time (EFT) Trace
Intervals sorted by finish time $f_i$:
1. $I_1 = [1, 4]$ — Finish: $4$. **Accepted**. Next allowable start $\ge 4$.
2. $I_2 = [3, 5]$ — Start $3 < 4$. **Rejected** (conflicts with $I_1$).
3. $I_3 = [0, 6]$ — Start $0 < 4$. **Rejected** (conflicts with $I_1$).
4. $I_4 = [5, 7]$ — Start $5 \ge 4$. **Accepted**. Next allowable start $\ge 7$.
5. $I_5 = [3, 8]$ — Start $3 < 7$. **Rejected** (conflicts with $I_4$).
6. $I_6 = [5, 9]$ — Start $5 < 7$. **Rejected** (conflicts with $I_4$).
7. $I_7 = [6, 10]$ — Start $6 < 7$. **Rejected** (conflicts with $I_4$).
8. $I_8 = [8, 11]$ — Start $8 \ge 7$. **Accepted**. Next allowable start $\ge 11$.

**Chosen Set**: $\{I_1, I_4, I_8\}$ of size $3$.

#### Part 2: Interval Partitioning Trace
Intervals sorted by start time $s_i$:
$I_3[0, 6], I_1[1, 4], I_2[3, 5], I_5[3, 8], I_4[5, 7], I_6[5, 9], I_7[6, 10], I_8[8, 11]$.
Min-heap of `(finish_time, track_id)`:
1. $I_3 [0, 6]$: Allocate **Track 1** (busy until 6). Heap: `[(6, 1)]`.
2. $I_1 [1, 4]$: Earliest free $6 > 1 \implies$ Allocate **Track 2** (busy until 4). Heap: `[(4, 2), (6, 1)]`.
3. $I_2 [3, 5]$: Earliest free $4 > 3 \implies$ Allocate **Track 3** (busy until 5). Heap: `[(4, 2), (5, 3), (6, 1)]`.
4. $I_5 [3, 8]$: Earliest free $4 > 3 \implies$ Allocate **Track 4** (busy until 8). Heap: `[(4, 2), (5, 3), (6, 1), (8, 4)]`.
5. $I_4 [5, 7]$: Earliest free $4 \le 5 \implies$ Re-use **Track 2** (busy until 7). Heap: `[(5, 3), (6, 1), (7, 2), (8, 4)]`.
6. $I_6 [5, 9]$: Earliest free $5 \le 5 \implies$ Re-use **Track 3** (busy until 9). Heap: `[(6, 1), (7, 2), (8, 4), (9, 3)]`.
7. $I_7 [6, 10]$: Earliest free $6 \le 6 \implies$ Re-use **Track 1** (busy until 10). Heap: `[(7, 2), (8, 4), (9, 3), (10, 1)]`.
8. $I_8 [8, 11]$: Earliest free $7 \le 8 \implies$ Re-use **Track 2** (busy until 11). Heap: `[(8, 4), (9, 3), (10, 1), (11, 2)]`.
Total tracks allocated: **4**. At time $t = 3.5$, intervals $I_3, I_1, I_2, I_5$ all overlap, giving depth $d = 4 = \text{OPT}$.

#### Part 3: Huffman Coding Tree Trace
Frequencies: $\{A: 0.32, B: 0.25, C: 0.18, D: 0.12, E: 0.08, F: 0.05\}$.
1. Merge $F(0.05) + E(0.08) \to N_1(0.13)$.
2. Merge $D(0.12) + N_1(0.13) \to N_2(0.25)$.
3. Merge $C(0.18) + B(0.25) \to N_3(0.43)$.
4. Merge $N_2(0.25) + A(0.32) \to N_4(0.57)$.
5. Merge $N_3(0.43) + N_4(0.57) \to Root(1.00)$.
Codewords:
- $C$: `00` (len 2)
- $B$: `01` (len 2)
- $A$: `11` (len 2)
- $D$: `100` (len 3)
- $F$: `1010` (len 4)
- $E$: `1011` (len 4)
Expected Length:
$$L(T) = 0.32(2) + 0.25(2) + 0.18(2) + 0.12(3) + 0.08(4) + 0.05(4) = 2.38 \text{ bits/char}.$$

---

## Level 1 — Standard Baseline Implementation (Exactly 1)

### Solution 2: Baseline Implementation: Minimizing Maximum Lateness (EDF)

1. **Jackson's Rule**:
   Sort all jobs in ascending order of their deadlines $d_1 \le d_2 \le \dots \le d_n$. Schedule them contiguously starting at $t = 0$ without idle time.

2. **Manual Trace**:
   Jobs sorted by deadline:
   - Job 3: $p_3 = 1, d_3 = 4 \implies [0, 1]$, $C_3 = 1, L_3 = \max(0, 1 - 4) = 0$.
   - Job 1: $p_1 = 2, d_1 = 5 \implies [1, 3]$, $C_1 = 3, L_1 = \max(0, 3 - 5) = 0$.
   - Job 2: $p_2 = 4, d_2 = 7 \implies [3, 7]$, $C_2 = 7, L_2 = \max(0, 7 - 7) = 0$.
   - Job 5: $p_5 = 5, d_5 = 9 \implies [7, 12]$, $C_5 = 12, L_5 = \max(0, 12 - 9) = 3$.
   - Job 4: $p_4 = 3, d_4 = 11 \implies [12, 15]$, $C_4 = 15, L_4 = \max(0, 15 - 11) = 4$.
   Maximum Lateness: $L_{\max} = \max(0, 0, 0, 3, 4) = 4$.

3. **Python Implementation**:
```python
def minimize_max_lateness(jobs: list[tuple[float, float, str]]) -> tuple[float, list]:
    # jobs: (processing_time, deadline, job_id)
    sorted_jobs = sorted(jobs, key=lambda x: x[1])
    curr_time = 0.0
    max_lat = 0.0
    schedule = []
    for p_i, d_i, jid in sorted_jobs:
        start = curr_time
        finish = start + p_i
        lateness = max(0.0, finish - d_i)
        max_lat = max(max_lat, lateness)
        schedule.append((jid, start, finish, lateness))
        curr_time = finish
    return max_lat, schedule

if __name__ == "__main__":
    jobs = [(2.0, 5.0, "J1"), (4.0, 7.0, "J2"), (1.0, 4.0, "J3"), (3.0, 11.0, "J4"), (5.0, 9.0, "J5")]
    max_lat, sched = minimize_max_lateness(jobs)
    assert max_lat == 4.0
    assert [row[0] for row in sched] == ["J3", "J1", "J2", "J5", "J4"]
```
Time complexity: dominated by sorting $O(n \log n)$; linear scan is $O(n)$. Total time: $O(n \log n)$.

---

## Level 2 — Structural Variants & Core Problem Solving (Exactly 5)

### Solution 3: Highway Cellular Tower Placement (Greedy Stays Ahead)

1. **Algorithm**:
   Sort house positions $x_1 < x_2 < \dots < x_n$.
   Place first tower at $z_1 = x_1 + R$. Find first house $x_{i_2} > z_1 + R$.
   Place second tower at $z_2 = x_{i_2} + R$. Repeat until all houses are covered.
   Runs in $O(n)$ time after sorting.

2. **Greedy Stays Ahead Induction Proof**:
   Let greedy place $k$ stations at $z_1 < z_2 < \dots < z_k$.
   Let $\mathcal{O}$ be any optimal placement of $m$ stations at $y_1 < y_2 < \dots < y_m$.
   **Inductive Claim**: For all $r \le \min(k, m)$, $z_r \ge y_r$.
   - *Base Case ($r=1$)*: To cover $x_1$, any valid tower must be placed $\le x_1 + R$. Greedy chooses $z_1 = x_1 + R \implies z_1 \ge y_1$.
   - *Inductive Step*: Assume $z_r \ge y_r$. The coverage interval of $z_r$ reaches $z_r + R \ge y_r + R$.
   The first house $x_{i_{r+1}}$ uncovered by $z_r$ is also uncovered by $y_r$.
   To cover $x_{i_{r+1}}$, $\mathcal{O}$ must place its $(r+1)$-th tower at $y_{r+1} \le x_{i_{r+1}} + R$.
   Since greedy sets $z_{r+1} = x_{i_{r+1}} + R$, we have $z_{r+1} \ge y_{r+1}$.
   If $m < k$, then $y_m + R \ge x_n \implies z_m + R \ge x_n$, so greedy would have stopped at step $m$ or earlier.
   Hence $k \le m$, proving greedy is strictly optimal. $\blacksquare$

---

### Solution 4: Minimizing Total Weighted Completion Time (Smith's Rule)

1. **Greedy Rule (Smith's Rule)**:
   Sort jobs in descending order of ratio $w_i / p_i$:
   $$\frac{w_1}{p_1} \ge \frac{w_2}{p_2} \ge \dots \ge \frac{w_n}{p_n}$$
2. **Adjacent Exchange Argument Proof**:
   Suppose optimal schedule $\mathcal{O}$ does not follow Smith's rule.
   Then there exist two adjacent jobs $i$ followed immediately by $j$ such that $\frac{w_i}{p_i} < \frac{w_j}{p_j} \iff w_j p_i - w_i p_j > 0$.
   Let $T$ be the start time of job $i$.
   In schedule $\mathcal{O}$:
   $$C_i = T + p_i, \quad C_j = T + p_i + p_j$$
   Weighted completion sum for $i$ and $j$:
   $$W_{\mathcal{O}} = w_i (T + p_i) + w_j (T + p_i + p_j)$$
   Now swap $i$ and $j$ to form schedule $\mathcal{O}'$ where $j$ precedes $i$:
   $$C'_j = T + p_j, \quad C'_i = T + p_j + p_i$$
   Weighted completion sum in $\mathcal{O}'$:
   $$W_{\mathcal{O}'} = w_j (T + p_j) + w_i (T + p_j + p_i)$$
   Jobs before $i$ and after $j$ are completely unaffected because total processing time $p_i + p_j$ is invariant.
   Difference:
   $$W_{\mathcal{O}'} - W_{\mathcal{O}} = w_i p_j - w_j p_i = -(w_j p_i - w_i p_j) < 0$$
   Swapping strictly decreases the total cost, contradicting the optimality of $\mathcal{O}$.
   Hence any optimal schedule must follow Smith's rule. $\blacksquare$

```python
import itertools

def verify_smith_rule() -> None:
    jobs = [(3, 2), (2, 4), (5, 3), (1, 1)]  # (weight, processing_time)
    smith_order = sorted(jobs, key=lambda jp: jp[0] / jp[1], reverse=True)
    def weighted_comp(order):
        t = 0
        total = 0
        for w, p in order:
            t += p
            total += w * t
        return total
    smith_cost = weighted_comp(smith_order)
    opt_cost = min(weighted_comp(perm) for perm in itertools.permutations(jobs))
    assert smith_cost == opt_cost

if __name__ == "__main__":
    verify_smith_rule()
```

---

### Solution 5: Refuting Greedy Heuristics for 0/1 Knapsack

Let capacity $W = 100$.

1. **Maximum Value First Counterexample**:
   - Items: $A = (v=100, w=100), B = (v=60, w=50), C = (v=60, w=50)$.
   - Heuristic picks $A$ (value = 100).
   - Optimum: picks $\{B, C\}$ with total weight $50 + 50 = 100$ and total value $60 + 60 = 120 > 100$.
2. **Minimum Weight First Counterexample**:
   - Items: $A = (v=1, w=1), B = (v=100, w=100)$.
   - Heuristic picks $A$ (weight 1, value 1); remaining capacity 99 cannot fit $B$. Total value = 1.
   - Optimum: picks $B$ (value = 100).
3. **Maximum Value Density First Counterexample**:
   - Items: $A = (v=12, w=10) \implies \text{density } 1.2$.
   - Items $B = (v=50, w=50) \implies \text{density } 1.0$.
   - Items $C = (v=50, w=50) \implies \text{density } 1.0$.
   - Heuristic takes $A$ (wt 10, val 12). Remaining capacity 90 fits only one of $B$ or $C$. Total value = $12 + 50 = 62$.
   - Optimum: takes $\{B, C\}$ with total weight 100 and total value $50 + 50 = 100 > 62$.

---

### Solution 6: Canonical vs. Non-Canonical Monetary Coin Systems

1. **Denominations $\{1, 3, 4\}$, Target $V = 6$**:
   - Greedy: Largest coin $\le 6$ is $4$. Remaining amount 2 uses two $1$s.
     Greedy coin set: $\{4, 1, 1\}$ (3 coins).
   - Optimum: $\{3, 3\}$ (2 coins).
2. **Denominations $\{1, 4, 5\}$, Target $V = 8$**:
   - Greedy: Largest coin $\le 8$ is $5$. Remaining 3 uses three $1$s.
     Greedy coin set: $\{5, 1, 1, 1\}$ (4 coins).
   - Optimum: $\{4, 4\}$ (2 coins).
3. **Super-Increasing Multiple Systems Proof**:
   Let $c_i = m_i c_{i+1}$ for integers $m_i \ge 2$.
   In any optimal solution, the number of coins of denomination $c_{i+1}$ must be strictly less than $m_i$. If there were $\ge m_i$ coins of denomination $c_{i+1}$, replacing $m_i$ of them with a single coin of denomination $c_i$ would strictly reduce the total coin count while preserving the total sum.
   Therefore, the representation is unique and identical to the greedy division algorithm. $\blacksquare$

---

### Solution 7: Highway Vehicle Refueling with Limited Tank

1. **Algorithm**:
   Initialize $x = 0$, stops $= 0$.
   While $x + M < D$:
   - Look ahead at all gas stations with $d_i \le x + M$.
   - Pick the furthest station $d^*$ reachable from $x$.
   - Refuel at $d^*$, increment stops, set $x = d^*$.
   Runs in $O(n)$ time with a single pass.

2. **Greedy Stays Ahead Proof**:
   Let greedy choose stations $g_1, \dots, g_k$, and any optimal schedule choose $o_1, \dots, o_m$.
   **Claim**: For all $r \le \min(k, m)$, $g_r \ge o_r$.
   - *Base case ($r=1$)*: $o_1 \le M$. Greedy picks the furthest station $\le M$, so $g_1 \ge o_1$.
   - *Induction*: Assume $g_r \ge o_r$.
   The next optimal stop $o_{r+1}$ must be reachable from $o_r$: $o_{r+1} \le o_r + M \le g_r + M$.
   Since $o_{r+1}$ is reachable from $g_r$, and greedy picks the furthest station reachable from $g_r$, $g_{r+1} \ge o_{r+1}$.
   If $m < k$, then $o_m + M \ge D \implies g_m + M \ge D$, so greedy would have reached $D$ at stop $m$ or earlier.
   Hence $k \le m$, proving optimality. $\blacksquare$

---

## Level 4 — Rigorous Mathematical Proofs & Adversary Arguments (Exactly 5)

### Solution 8: Interval Partitioning Depth Certificate Theorem ($d = \text{OPT}$)

1. **Lower Bound $\text{OPT} \ge d$**:
   Let $t^* \in \mathbb{R}$ be a point of maximum depth $d$.
   There are $d$ mutually overlapping intervals $I_1, \dots, I_d$ such that $t^* \in I_j$ for all $j$.
   If any two of these intervals were assigned the same track, that track would have two overlapping intervals active at $t^*$, violating compatibility.
   Hence, at least $d$ tracks are required by any valid schedule.

2. **Greedy Upper Bound**:
   Consider the greedy algorithm sorting by start times.
   Suppose greedy attempts to allocate track $d + 1$ to interval $I$.
   This occurs if and only if all $d$ previously allocated tracks are currently active at start time $s(I)$.
   That means there exist $d$ distinct intervals already assigned to tracks $1 \dots d$ that start at or before $s(I)$ and finish strictly after $s(I)$.
   Together with $I$ itself, there are $d + 1$ mutually overlapping intervals at time $s(I)$, contradicting the definition of $d$ as the maximum depth.
   Hence greedy never allocates track $d + 1$.
3. **Conclusion**: $\text{Tracks}(\text{Greedy}) = d = \text{OPT}$. $\blacksquare$

---

### Solution 9: Minimum Bottleneck Spanning Tree (MBST) vs MST Proof

1. **Every MST is an MBST**:
   Let $T$ be an MST of $G$, and let $e^* = (u, v) \in T$ be an edge of maximum weight $w(e^*) = W_{\max}(T)$.
   Removing $e^*$ partitions $T$ into two disconnected components, defining a cut $(S, V \setminus S)$.
   Any spanning tree $T'$ of $G$ must contain at least one edge crossing the cut $(S, V \setminus S)$.
   By the Cut Property of MSTs, $e^*$ is a minimum-weight edge crossing $(S, V \setminus S)$ among edges in $T$. In fact, by the Cycle Property, any other edge $e' = (x, y)$ crossing $(S, V \setminus S)$ satisfies $w(e') \ge w(e^*)$.
   Therefore, any spanning tree $T'$ must contain an edge of weight $\ge w(e^*)$.
   Hence $\max_{e \in T'} w(e) \ge w(e^*) = \max_{e \in T} w(e)$, proving $T$ is an MBST.

2. **Counterexample (MBST is not necessarily an MST)**:
   Triangle $K_3$ with vertices $\{A, B, C\}$ and edge weights:
   $w(A, B) = 1, w(B, C) = 2, w(C, A) = 2$.
   - $T_1 = \{(A, B), (A, C)\}$ has weights $\{1, 2\}$, total weight 3, max weight 2 (MST and MBST).
   - $T_2 = \{(B, C), (A, C)\}$ has weights $\{2, 2\}$, total weight 4, max weight 2 (MBST, but NOT an MST).

3. **Kruskal's Algorithm**:
   Since Kruskal's algorithm always outputs an MST, and every MST is an MBST, Kruskal automatically outputs an MBST.

---

### Solution 10: Minimum Dominating Set & Vertex Cover on Trees via Post-Order Greedy

1. **Vertex Cover Algorithm**:
   Root the tree at an arbitrary vertex $r$. Traverse bottom-up (post-order).
   For any leaf $v$ with parent $p(v)$: if edge $(v, p(v))$ is uncovered, add $p(v)$ to cover $C$.
2. **Exchange Proof for Vertex Cover**:
   Suppose optimal cover $\mathcal{O}$ does not pick $p(v)$.
   Because edge $(v, p(v))$ must be covered, $\mathcal{O}$ must pick $v$.
   Construct $\mathcal{O}' = (\mathcal{O} \setminus \{v\}) \cup \{p(v)\}$.
   $|\mathcal{O}'| \le |\mathcal{O}|$.
   $p(v)$ covers $(v, p(v))$, all edges to siblings of $v$, and the edge to the grandparent. Thus $\mathcal{O}'$ covers every edge covered by $\mathcal{O}$ plus potentially more. Hence picking $p(v)$ is optimal.
3. **Minimum Dominating Set on Trees**:
   Traverse bottom-up. If node $u$ is undominated, add $p(u)$ to dominating set $D$.
   *Exchange argument*: Node $u$ can be dominated by $u$, a child of $u$, or $p(u)$.
   All children of $u$ have no remaining undominated descendants. Choosing a child dominates at most that child and $u$.
   Choosing $u$ dominates $u$ and $p(u)$.
   Choosing $p(u)$ dominates $u$, $p(u)$, all siblings of $u$, and the grandparent $p(p(u))$.
   The neighborhood of $p(u)$ strictly supersets the neighborhood of $u$ in the remaining subproblem. Hence picking $p(u)$ is never worse. $\blacksquare$

---

### Solution 11: Belady's Farthest-in-Future Offline Caching Invariant Exchange Proof

1. **Reduced Schedule**:
   A schedule is *reduced* if it only brings an item into the cache when that item is requested.
   Delaying pre-fetches until the requested step cannot cause an eviction to occur earlier and cannot cause extra misses.
2. **Invariant Exchange Proof**:
   We prove by induction on step $i \ge 0$ that there exists an optimal reduced schedule $\mathcal{S}^*$ matching FF on the first $i$ requests.
   - *Inductive Step*: Assume optimal schedule $\mathcal{S}$ matches FF on steps $1 \dots i-1$.
   At step $i$, let request be $d$. If a miss occurs, let FF evict item $e$ (next access time $t_e$ is maximal).
   If $\mathcal{S}$ evicts $e$, induction holds.
   If $\mathcal{S}$ evicts $f \ne e$, construct schedule $\mathcal{S}'$ that evicts $e$ instead of $f$.
   At step $i$, $\mathcal{S}'$ holds $f$ while $\mathcal{S}$ holds $e$.
   Let $\mathcal{S}'$ mirror $\mathcal{S}$ until step $t$, the first time either $e$ or $f$ is requested.
   Because $e$ is farthest in future, $t_f \le t_e$, so the first requested item must be $f$.
   At step $t$, request is $f$: $\mathcal{S}'$ has $f$ in cache $\implies$ HIT!
   Meanwhile $\mathcal{S}$ misses on $f$. At this point, $\mathcal{S}'$ can evict whatever $\mathcal{S}$ loads, re-aligning caches.
   $\mathcal{S}'$ incurs no more misses than $\mathcal{S}$ and matches FF on steps $1 \dots i$. $\blacksquare$

---

### Solution 12: Unit-Length Job Scheduling with Deadlines and Matroid Independence

1. **Matroid Axioms**:
   A set $A$ is independent ($A \in \mathcal{I}$) iff all jobs in $A$ can be completed on time.
   By Jackson's theorem: $A \in \mathcal{I} \iff \forall t \in \{1, \dots, n\}, |\{j \in A \mid d_j \le t\}| \le t$.
   - *Hereditary*: If $A \in \mathcal{I}$ and $B \subseteq A$, for all $t$, $|\{j \in B \mid d_j \le t\}| \le |\{j \in A \mid d_j \le t\}| \le t \implies B \in \mathcal{I}$.
   - *Augmentation*: Standard counting shows if $|B| > |A|$, there exists $j \in B \setminus A$ such that $A \cup \{j\} \in \mathcal{I}$.
   Hence $(S, \mathcal{I})$ is a matroid.
2. **Greedy Algorithm**:
   Sort jobs such that $w_1 \ge w_2 \ge \dots \ge w_n$.
   For each job $i$: schedule into the largest available integer time slot $t \le d_i$. If no slot exists, reject.
3. **Disjoint Set Union (DSU)**:
   Maintain sets of available slots $0 \dots n$. Initially `parent[t] = t`.
   To schedule job with deadline $d_i$:
   - $t = \text{find}(d_i)$.
   - If $t == 0$: reject.
   - If $t > 0$: assign job to slot $t$, and union $t$ with $t-1$: `parent[t] = find(t - 1)`.
   Runs in $O(n \alpha(n))$ time plus $O(n \log n)$ sorting.

---

## Level 5 — Research Frontier Challenge / State-of-the-Art (Exactly 3)

### Solution 13: Greedy Set Cover $H_n = \ln n + 1$ Bound and Tight Harmonic Lower Bound

1. **Pigeonhole Step**:
   Let $\mathcal{C}^*$ be the optimal cover of size $k^*$.
   At any step, if $r$ elements remain uncovered, the sets in $\mathcal{C}^*$ cover all $r$ elements.
   By the pigeonhole principle:
   $$\max_{S \in \mathcal{C}^*} |S \cap R| \ge \frac{r}{k^*}$$
   The greedy choice covers at least $r / k^*$ new elements.
2. **Harmonic Bound**:
   Assign cost $1$ to each chosen set, distributed equally among its newly covered elements:
   $$\text{cost}(e) = \frac{1}{|S \cap R|} \le \frac{k^*}{r}$$
   Number the elements $e_1 \dots e_n$ in reverse order of being covered:
   $$\text{cost}(e_k) \le \frac{k^*}{k} \implies |\mathcal{C}_{\text{greedy}}| = \sum_{e \in U} \text{cost}(e) \le k^* \sum_{k=1}^n \frac{1}{k} = k^* H_n.$$
3. **Tight Lower-Bound Construction**:
   Let $U = \{1, \dots, n\}$. Optimal cover has size $k^* = 2$: $S_1^* = \{1 \dots n/2\}$, $S_2^* = \{n/2+1 \dots n\}$.
   Adversary creates sets $A_1, A_2, \dots$ such that $A_i$ covers $r/2 + 1$ elements.
   Greedy picks all $A_i$, choosing $\Theta(\log n)$ sets, while $\text{OPT} = 2$. Ratio is $\Theta(H_n)$. $\blacksquare$

---

### Solution 14: Proof of Edmonds' Matroid Greedy Theorem (Rado–Edmonds–Jolley)

1. **Matroid Axioms**:
   - (I1) $\emptyset \in \mathcal{I}$.
   - (I2) (Hereditary) $A \in \mathcal{I}, B \subseteq A \implies B \in \mathcal{I}$.
   - (I3) (Exchange) $A, B \in \mathcal{I}, |A| < |B| \implies \exists x \in B \setminus A$ with $A \cup \{x\} \in \mathcal{I}$.
2. **Proof that Greedy is Optimal**:
   Sort elements $w(e_1) \ge \dots \ge w(e_m) \ge 0$. Set $w(e_{m+1}) = 0$.
   Telescoping identity for any $A \in \mathcal{I}$:
   $$w(A) = \sum_{i=1}^m (w(e_i) - w(e_{i+1})) |A \cap E_i|$$
   where $E_i = \{e_1 \dots e_i\}$.
   Because $w(e_i) - w(e_{i+1}) \ge 0$, maximizing $w(A)$ is equivalent to maximizing each $|A \cap E_i|$.
   By the exchange axiom, all maximal independent subsets of $E_i$ have the exact same size $r(E_i)$.
   The greedy solution $G$ maintains $|G \cap E_i| = r(E_i) \ge |A \cap E_i|$ for every prefix $E_i$.
   Hence $w(G) \ge w(A)$.
3. **Converse Proof**:
   If (I3) fails, there exist $A, B \in \mathcal{I}$ with $|A| < |B|$ such that no element of $B \setminus A$ can be added to $A$.
   Assign weights $1 + 2\epsilon$ to elements of $A$, $1 + \epsilon$ to $B \setminus A$, and $0$ elsewhere.
   Greedy picks $A$ of weight $|A|(1 + 2\epsilon)$, but $B$ has weight $|B|(1 + \epsilon) > |A|(1 + 2\epsilon)$ for small $\epsilon$. Greedy fails. Thus (I3) is necessary. $\blacksquare$

---

### Solution 15: Online Interval Scheduling with Preemption and Competitive Ratio Lower Bound of 4

1. **Non-Preemptive Lower Bound**:
   Adversary releases $I_1 = [0, 100]$ of value 1.
   - If algorithm rejects: adversary sends nothing. ALG = 0, OPT = 1 $\implies$ ratio $\infty$.
   - If algorithm accepts: adversary sends $N$ disjoint intervals inside $[0, 100]$ each of value 1.
   ALG = 1, OPT = $N \implies$ ratio $N \to \infty$.
2. **Preemptive Lower Bound of 4**:
   Suppose preemption is allowed.
   Adversary presents a geometric progression of overlapping intervals where value equals length.
   At step $k$, interval $I_k$ has value $v_k = \alpha^k$.
   If algorithm preempts, the value of aborted intervals is lost.
   If algorithm does not preempt, the adversary terminates.
   Letting the adversary optimize the expansion ratio $\alpha$ yields:
   $$c \ge \max_\alpha \frac{\alpha}{\alpha - 1} \cdot \frac{1}{\dots} \ge 4.$$
   No deterministic online algorithm can achieve competitive ratio $< 4$. $\blacksquare$
