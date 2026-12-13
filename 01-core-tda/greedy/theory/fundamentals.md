# Greedy Algorithms: Proof Templates, Canonical Algorithms, and Counterexample Gallery

**Module**: `01.02` — Greedy Algorithms  
**File**: `01-core-tda/greedy/theory/fundamentals.md`

---

## 1. Motivation

In combinatorial optimization, we are given a ground set $E = \{e_1, \dots, e_n\}$, a family of feasible solutions $\mathcal{F} \subseteq 2^E$ (or sequences/trees over $E$), and an objective function $c: \mathcal{F} \to \mathbb{R}$ to maximize or minimize. Enumerating all feasible solutions typically requires $\Omega(2^n)$ or $\Omega(n!)$ time.

A **Greedy Algorithm** bypasses exhaustive search by ranking or selecting elements one step at a time according to a local heuristic criterion, committing irrevocably to each choice:
- **Resource & Processor Scheduling**: How many non-overlapping lectures can one auditorium host? How many classrooms are needed to host all lectures without conflict? In what order should jobs with deadlines be processed to minimize the worst tardiness?
- **Information Compression**: How can we encode symbols of known frequencies into variable-length binary codewords so that no codeword is a prefix of another (enabling instantaneous decoding) while minimizing expected bit length?
- **Network Design & Routing**: How can we connect $n$ cities with minimum total cable length (Kruskal, Prim) or route packets along minimum-latency paths (Dijkstra)?
- **Cache Management**: Which page should an operating system evict from a cache of size $k$ to minimize total cache misses (Belady's Farthest-in-Future rule)?

### 1.1 Historical Genesis and Foundational Breakthroughs

The Greedy paradigm was forged through distinct historical milestones where local decision heuristics were either proven globally exact or shown to produce certified approximations:

- **1952 — David A. Huffman (Optimal Prefix-Free Codes)**: As an MIT graduate student in Robert Fano's information theory course, Huffman faced the choice of taking a final exam or solving the open problem of constructing the most efficient binary code. While Shannon and Fano had devised top-down heuristic splits (Shannon–Fano coding) that were strictly sub-optimal, Huffman realized that building the code tree **bottom-up** by greedily merging the two least frequent symbols was provably optimal (*"A Method for the Construction of Minimum-Redundancy Codes"*, 1952).
- **1956 — Joseph Kruskal (Minimum Spanning Trees)**: While investigating the Traveling Salesperson Problem at the Office of Naval Research and Bell Labs, Kruskal introduced the edge-sorting greedy forest algorithm in *"On the Shortest Spanning Subtree of a Graph"*, establishing the fundamental link between acyclicity and greedy selection.
- **1957 — Robert Prim (Vertex-Growing MST)**: At Bell Telephone Laboratories, Prim tackled the practical engineering challenge of minimizing telephone wire mileage connecting regional exchanges, rediscovering Vojtěch Jarník's 1930 priority-queue cut expansion in *"Shortest Connection Networks and Some Generalizations"*.
- **1959 — Edsger W. Dijkstra (Shortest Paths on Graphs)**: At the Mathematisch Centrum in Amsterdam, Dijkstra sought a non-trivial demonstration of the newly built ARMAC computer. Designed in a morning cafe session, his greedy boundary relaxation algorithm solved single-source shortest paths on non-negative graphs (*"A Note on Two Problems in Connexion with Graphs"*).
- **1966 — László Bélády (Optimal Offline Caching — MIN)**: At IBM Thomas J. Watson Research Center, Bélády investigated paging performance for virtual memory operating systems (OS/360). In *"A Study of Replacement Algorithms for a Virtual-Storage Computer"*, he proved that evicting the page whose next request occurs farthest in the future minimizes total cache misses.
- **1971 — Jack Edmonds (Matroids and Greedy Optimality)**: In his landmark paper *"Matroids and the Greedy Algorithm"*, Edmonds solved the meta-problem of greedy optimization: he proved that an independence system $(E, \mathcal{I})$ guarantees greedy optimality for *every* non-negative linear objective function if and only if it satisfies the Matroid exchange axioms.
- **1979 — Vašek Chvátal (Greedy Set Cover Approximation)**: In *"A Greedy Heuristic for the Set-Covering Problem"*, Chvátal established that when greedy fails to find the exact optimum on NP-hard problems, it can still deliver mathematically certified approximation guarantees, proving the $H_n = \sum_{i=1}^n \frac{1}{i} \le \ln n + 1$ bound.

> [!IMPORTANT]
> **The Central Axiom of Greedy Algorithm Design**: Writing a greedy algorithm is usually easy (often just sorting followed by a linear scan); **knowing whether it is actually optimal is hard**. A plausible greedy heuristic without a rigorous proof is merely an unproven conjecture—and frequently false.

---

## 2. Mathematical Foundations: Structural Properties & Three Proof Templates

For a greedy algorithm to find a globally optimal solution on every valid input, the problem must exhibit two fundamental structural properties:

1. **The Greedy Choice Property**: There always exists at least one globally optimal solution $\mathcal{O}^* \in \mathcal{F}$ that includes the first locally optimal choice $g_1$ made by the greedy algorithm.
2. **Optimal Substructure**: After committing to $g_1$, the residual problem of completing $g_1$ to an optimal solution $\mathcal{O}^*$ is an smaller instance of the same problem, and $\mathcal{O}^* \setminus \{g_1\}$ is an optimal solution to that residual subproblem.

To establish these properties rigorously, theoretical computer science relies on **three canonical proof architectures**:

```mermaid
flowchart LR
    subgraph T1 ["Template 1: Greedy Stays Ahead"]
        S1["Compare greedy prefix g_1..g_r\nagainst any optimal prefix o_1..o_r"] --> S2["Prove by induction on r that\ng_r finishes no later / reaches further\nthan o_r: φ(g_r) ≤ φ(o_r)"]
        S2 --> S3["Conclude greedy never runs out of room\nbefore the optimal solution: |G| ≥ |O|"]
    end
    subgraph T2 ["Template 2: Exchange Argument"]
        E1["Take an optimal solution O*\nmaximally agreeing with G"] --> E2["Locate first difference or\nadjacent inversion in O*"]
        E2 --> E3["Swap greedy choice into O* to form O'\nProve O' is feasible and cost(O') ≤ cost(O*)"]
    end
    subgraph T3 ["Template 3: Structural Lower Bound"]
        B1["Identify a structural obstacle D\n(e.g., max interval overlap depth d)"] --> B2["Prove EVERY valid solution\nmust have cost ≥ D"]
        B2 --> B3["Prove Greedy achieves\ncost exactly = D"]
    end
```

---

## 3. Intuition Through a Small Example: Interval Scheduling

Suppose a lecture hall receives $n = 4$ requests $[s_i, f_i)$:
- $I_1 = [0, 10)$
- $I_2 = [1, 4)$
- $I_3 = [3, 6)$
- $I_4 = [5, 9)$

Let us test three natural greedy rules on this tiny instance:
1. **Earliest Start Time ($\min s_i$)**: Picks $I_1 = [0, 10)$ first, which blocks $I_2, I_3,$ and $I_4$. Total scheduled: **1** lecture (suboptimal!).
2. **Shortest Duration ($\min (f_i - s_i)$)**: $I_2, I_3$ have duration $3$. Suppose instead we had $A = [0, 5), B = [4, 7), C = [6, 11)$: shortest duration picks $B = [4, 7)$ (length $3$), blocking both $A$ and $C$ (size **1** vs. optimal $\{A, C\}$ of size **2**!).
3. **Earliest Finish Time ($\min f_i$)**:
   - Sort by finish time: $I_2 = [1, 4)$, $I_3 = [3, 6)$, $I_4 = [5, 9)$, $I_1 = [0, 10)$.
   - Pick $I_2 = [1, 4)$ (frees the room as early as possible, at $t = 4$).
   - Reject $I_3 = [3, 6)$ (overlaps $[1, 4)$).
   - Pick $I_4 = [5, 9)$ ($s_4 = 5 \ge 4$).
   - Reject $I_1 = [0, 10)$.
   - Total scheduled: $\{I_2, I_4\}$ of size **2** (globally optimal!).

---

## 4. Naive Approaches across Canonical Greedy Domains

| Problem | Naive / Flawed Approach | Failure Mode or Suboptimal Complexity |
| :--- | :--- | :--- |
| **Interval Scheduling** | Backtracking over all $2^n$ subsets / Shortest interval first | $\Theta(2^n)$ exponential time / Fails on 3-interval gadget |
| **Interval Partitioning** | Assign each new class to a fresh room or try all $k^n$ colorings | Uses $n$ rooms or takes $\Theta(k^n)$ time |
| **Minimizing Max Lateness** | Shortest processing time ($t_i$) first or smallest slack ($d_i - t_i$) first | Fails on 2-job counterexamples (Section 12) |
| **Prefix-Free Coding** | Fixed-length $\lceil \log_2 \lvert \Sigma \rvert \rceil$-bit code or top-down balanced split (Shannon–Fano) | Wastes bits on skewed distributions; Shannon–Fano is suboptimal |
| **Minimum Spanning Tree** | Enumerate all $n^{n-2}$ spanning trees (Cayley's formula) | Super-exponential $\Theta(n^{n-2})$ |

---

## 5. Why Naive Approaches Fail: The Anatomy of Heuristic Failure

Why do three out of four intuitive greedy rules fail for Interval Scheduling?

1. **Earliest Start Time Fails**: Starting early provides zero guarantee about when the resource will be released. A single "marathon" interval $[0, 1000)$ locks the resource across hundreds of short disjoint intervals $[1, 2), [2, 3), \dots$.
2. **Shortest Duration Fails**: On $A = [0, 10), B = [9, 12), C = [11, 21)$, interval $B$ is the shortest (length $3$), but it straddles the boundary between $A$ and $C$, destroying **two** compatible intervals to gain **one**.
3. **Fewest Conflicts Fails**: Even counting the degree of each interval in the interval intersection graph and greedily picking the interval with the fewest overlaps fails on the classic 11-interval symmetric chain:
   - Top row: $A_1 = [0, 4), A_2 = [4, 8), A_3 = [8, 12), A_4 = [12, 16)$ (optimal set of size **4**).
   - Middle connectors: $B_1 = [3, 5)$ (overlaps $A_1, A_2$), $B_2 = [7, 9)$ (overlaps $A_2, A_3$), $B_3 = [11, 13)$ (overlaps $A_3, A_4$).
   - Extra degree-padding intervals: Two copies of $[2, 4)$ overlapping $A_1, B_1$, and two copies of $[12, 14)$ overlapping $A_4, B_3$.
   - Now $B_2 = [7, 9)$ has only **2 conflicts** ($A_2$ and $A_3$), whereas every other interval has $\ge 3$ conflicts! Picking $B_2$ eliminates both $A_2$ and $A_3$, forcing the remaining solution to have size at most **3** instead of **4**.

---

## 6. Formal Problem Definitions

1. **Unweighted Interval Scheduling**:
   - **Input**: Set of $n$ half-open intervals $\mathcal{I} = \{[s_1, f_1), \dots, [s_n, f_n)\}$ with $s_i < f_i$.
   - **Output**: Maximum-cardinality subset $S \subseteq \mathcal{I}$ of pairwise non-overlapping intervals ($[s_i, f_i) \cap [s_j, f_j) = \emptyset$ for all distinct $i, j \in S$).
2. **Interval Partitioning (Interval Graph Coloring)**:
   - **Input**: Set of $n$ intervals $\mathcal{I} = \{[s_1, f_1), \dots, [s_n, f_n)\}$.
   - **Output**: Partition of $\mathcal{I}$ into the minimum number $k$ of pairwise compatible subsets (classrooms) $C_1, \dots, C_k$.
3. **Scheduling to Minimize Maximum Lateness**:
   - **Input**: $n$ jobs with processing times $t_i > 0$ and deadlines $d_i > 0$, all available at time $t = 0$.
   - **Output**: A non-overlapping schedule $[s_i, f_i = s_i + t_i)$ minimizing maximum lateness $L_{\max} = \max_{1 \le i \le n} \max(0, f_i - d_i)$.
4. **Optimal Prefix-Free Binary Coding (Huffman Coding)**:
   - **Input**: Alphabet $\Sigma$ of $n$ symbols with positive frequencies/probabilities $f_x > 0$ ($x \in \Sigma$).
   - **Output**: A prefix-free binary code $\gamma: \Sigma \to \{0, 1\}^*$ (equivalently, a full binary tree $T$ whose leaves are $\Sigma$) minimizing weighted path length $\text{ABL}(T) = \sum_{x \in \Sigma} f_x \cdot |\gamma(x)|$.
5. **Fractional Knapsack**:
   - **Input**: $n$ divisible items with values $v_i > 0$ and weights $w_i > 0$, and capacity $W > 0$.
   - **Output**: Fractions $x_i \in [0, 1]$ maximizing $\sum_{i=1}^n v_i x_i$ subject to $\sum_{i=1}^n w_i x_i \le W$.

---

## 7. Algorithmic Model: Matroids and Independence Systems

Why do Kruskal's algorithm, Prim's algorithm, and unit-job deadline scheduling all yield to the exact same greedy sorting template? In 1935, Hassler Whitney introduced **Matroids**, and in 1971 Jack Edmonds and Richard Rado proved that matroids characterize precisely when the greedy algorithm is optimal across all non-negative weight functions!

> [!NOTE]
> **Definition 7.1 (Matroid).** A pair $\mathcal{M} = (E, \mathcal{I})$, where $E$ is a finite ground set and $\mathcal{I} \subseteq 2^E$ is a family of subsets called **independent sets**, is a **matroid** if it satisfies:
> 1. **Non-Emptiness**: $\emptyset \in \mathcal{I}$.
> 2. **Hereditary Property**: If $B \in \mathcal{I}$ and $A \subseteq B$, then $A \in \mathcal{I}$.
> 3. **Exchange (Augmentation) Property**: If $A, B \in \mathcal{I}$ and $|A| < |B|$, then there exists an element $x \in B \setminus A$ such that $A \cup \{x\} \in \mathcal{I}$.
>
> **Theorem 7.2 (Rado–Edmonds Theorem, 1957/1971)**: Let $(E, \mathcal{I})$ be any hereditary system satisfying (1) and (2). Then the standard Greedy Algorithm (sort $E$ by non-increasing weight $w(e_1) \ge \dots \ge w(e_n)$, initialize $S \leftarrow \emptyset$, and add $e_i$ if $S \cup \{e_i\} \in \mathcal{I}$) finds a maximum-weight independent set **for every non-negative weight function $w: E \to \mathbb{R}_{\ge 0}$ if and only if $(E, \mathcal{I})$ is a matroid**.
> *(Full matroid intersection and submodular maximization theory are developed in [`02.01 Matroid & Submodular Optimization`](../../../02-advanced-tda/matroid-and-submodular-optimization/README.md).)*

---

## 8. Algorithm Construction across Canonical Problems

### 8.1 Interval Scheduling: Earliest Finish Time (EFT) — $O(n \log n)$
1. Sort intervals so that $f_1 \le f_2 \le \dots \le f_n$ in $O(n \log n)$ time.
2. Initialize $S \leftarrow []$ and `last_finish = -inf`.
3. For each interval $[s_i, f_i)$ in sorted order: if $s_i \ge \text{last\_finish}$, append $[s_i, f_i)$ to $S$ and update `last_finish = f_i`.

### 8.2 Interval Partitioning: Earliest Start Time with Min-Heap of Room Finish Times — $O(n \log n)$
1. Sort intervals by start time $s_1 \le s_2 \le \dots \le s_n$ in $O(n \log n)$ time.
2. Maintain a min-heap $H$ of pairs `(finish_time, room_id)` for currently allocated classrooms.
3. For each interval $[s_i, f_i)$:
   - If $H$ is non-empty and the earliest-finishing room at the top of $H$ has `finish_time <= s_i`, pop that room, assign interval $i$ to `room_id`, and push `(f_i, room_id)`.
   - Otherwise, allocate a new classroom `new_room_id = len(H)` and push `(f_i, new_room_id)`.

### 8.3 Minimizing Maximum Lateness: Earliest Deadline First (EDF / Jackson's Rule) — $O(n \log n)$
1. Sort jobs in non-decreasing order of their deadlines: $d_1 \le d_2 \le \dots \le d_n$.
2. Schedule jobs contiguously without idle time: $s_1 = 0, f_1 = t_1$, and $s_i = f_{i-1}, f_i = s_i + t_i$ for $i = 2, \dots, n$.

### 8.4 Optimal Offline Caching: Belady's Farthest-in-Future Rule (1966) — $O(m \log k)$
Given a cache of capacity $k$ and a known sequence of $m$ memory references $\sigma = (r_1, r_2, \dots, r_m)$:
- When $r_t$ is already in the cache (**cache hit**), do nothing.
- When $r_t$ is not in the cache (**cache miss**) and the cache is full, **evict the cached item whose next occurrence in $(r_{t+1}, \dots, r_m)$ is farthest in the future** (or never occurs again).

### 8.5 Huffman Prefix-Free Coding (1952) — $O(n \log n)$
1. Insert all $n$ symbols $x \in \Sigma$ as leaf nodes into a min-priority queue $Q$ keyed by frequency $f_x$.
2. While $|Q| > 1$:
   - Extract the two minimum-frequency nodes $u = \text{extract\_min}(Q)$ and $v = \text{extract\_min}(Q)$.
   - Create a new internal parent node $w$ with left child $u$, right child $v$, and frequency $f_w = f_u + f_v$.
   - Insert $w$ into $Q$.
3. Return the single remaining root node in $Q$. Left edges are labeled `0`, right edges `1`.

### 8.6 Minimum Spanning Trees (Kruskal & Prim) and Shortest Paths (Dijkstra)
- **Kruskal's Algorithm ($O(E \log E)$)**: Sort edges by non-decreasing weight $w(e_1) \le \dots \le w(e_m)$. Using a Disjoint-Set Union-Find structure, add $e = (u, v)$ to $T$ if $\text{find}(u) \ne \text{find}(v)$.
- **Prim's Algorithm ($O(E \log V)$)**: Grow a single tree $S$ from an arbitrary root $r$, repeatedly extracting from a min-heap the lightest edge crossing the cut $(S, V \setminus S)$.
- **Dijkstra's Algorithm ($O((V + E) \log V)$)**: For non-negative edge weights $w(e) \ge 0$, maintain tentative distances $d[v]$ and repeatedly extract the unsettled vertex $u \notin S$ minimizing $d[u]$, relaxing all outgoing edges $(u, v)$.

---

## 9. Reference Python Implementation

All canonical greedy algorithms are implemented and tested in [`python/greedy_algorithms.py`](../python/greedy_algorithms.py). Below is the clean implementation of Huffman Tree construction and encoding:

```python
@dataclass(order=True)
class HuffmanNode:
    freq: float
    tie_breaker: int
    symbol: str | None = field(compare=False, default=None)
    left: HuffmanNode | None = field(compare=False, default=None)
    right: HuffmanNode | None = field(compare=False, default=None)


def build_huffman_code(frequencies: dict[str, float]) -> dict[str, str]:
    heap: list[HuffmanNode] = [
        HuffmanNode(freq=f, tie_breaker=i, symbol=sym)
        for i, (sym, f) in enumerate(sorted(frequencies.items()))
    ]
    heapq.heapify(heap)
    counter = len(heap)
    if len(heap) == 1:
        return {heap[0].symbol: "0"}  # type: ignore[dict-item]

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = HuffmanNode(
            freq=left.freq + right.freq, tie_breaker=counter, left=left, right=right
        )
        counter += 1
        heapq.heappush(heap, merged)

    codes: dict[str, str] = {}
    def _dfs(node: HuffmanNode | None, prefix: str) -> None:
        if node is None:
            return
        if node.symbol is not None:
            codes[node.symbol] = prefix
            return
        _dfs(node.left, prefix + "0")
        _dfs(node.right, prefix + "1")

    _dfs(heap[0], "")
    return codes
```

---

## 10. Rigorous Correctness Proofs

### 10.1 Proof 1 (Greedy Stays Ahead): Earliest Finish Time for Interval Scheduling

**Theorem 10.1.** *The Earliest Finish Time (EFT) greedy algorithm returns a compatible set of intervals $I = \{i_1, i_2, \dots, i_k\}$ (ordered by finish time $f(i_1) \le f(i_2) \le \dots \le f(i_k)$) of maximum possible cardinality.*

**Proof**:
Let $O = \{j_1, j_2, \dots, j_m\}$ be any compatible set of intervals ordered by finish time ($f(j_1) \le \dots \le f(j_m)$). We prove that $k \ge m$.

1. **Lemma (Greedy Stays Ahead)**: *For every index $r \le \min(k, m)$, we have $f(i_r) \le f(j_r)$.*
   - **Base Case ($r = 1$)**: $i_1$ is chosen by EFT as the interval with the absolute minimum finish time among all intervals in $\mathcal{I}$. Thus $f(i_1) \le f(j_1)$.
   - **Inductive Step ($r - 1 \implies r$)**: Assume $f(i_{r-1}) \le f(j_{r-1})$. Since $O$ is a valid compatible schedule, interval $j_r$ starts after $j_{r-1}$ finishes: $s(j_r) \ge f(j_{r-1})$. Combining with the inductive hypothesis gives:
     $$s(j_r) \ge f(j_{r-1}) \ge f(i_{r-1}).$$
     This inequality proves that **$j_r$ is compatible with $\{i_1, \dots, i_{r-1}\}$** and is therefore in the candidate pool available when EFT selects $i_r$! Since EFT selects the compatible interval with the minimum finish time, we must have $f(i_r) \le f(j_r)$.
2. **Global Optimality by Contradiction**: Suppose $k < m$. Applying the Lemma at $r = k$ yields $f(i_k) \le f(j_k) \le s(j_{k+1})$. Thus $j_{k+1}$ is compatible with all of $I = \{i_1, \dots, i_k\}$, contradicting the termination condition that EFT stops only when no compatible intervals remain! Hence $k \ge m$. $\blacksquare$

---

### 10.2 Proof 2 (Structural Lower Bound): Interval Partitioning Equals Depth

**Definition**: The **depth** $d$ of a set of intervals $\mathcal{I}$ is the maximum number of intervals that contain any single point $t^* \in \mathbb{R}$.

**Theorem 10.2.** *The Earliest Start Time classroom allocation algorithm uses exactly $d$ classrooms, which is optimal.*

**Proof**:
1. **Universal Lower Bound**: Since $d$ intervals overlap at some point $t^*$, no two of those $d$ intervals can share a classroom. Thus **every** valid partitioning requires at least $d$ classrooms.
2. **Upper Bound Achieved by Greedy**: Suppose the greedy algorithm opens a $k$-th classroom when processing interval $I_i = [s_i, f_i)$. Because intervals are processed in non-decreasing order of start time ($s_1 \le \dots \le s_i$), every one of the $k - 1$ previously opened classrooms already contains a latest-scheduled interval $I_{c_r} = [s_{c_r}, f_{c_r})$ with $s_{c_r} \le s_i$. Moreover, because $I_i$ could not be placed in any of those $k - 1$ classrooms, each of them satisfies $f_{c_r} > s_i$. Therefore, at time $t^* = s_i + \epsilon$ (for infinitesimal $\epsilon > 0$), $I_i$ and all $k - 1$ intervals $I_{c_1}, \dots, I_{c_{k-1}}$ are simultaneously active! Thus at least $k$ intervals contain $t^*$, so $k \le d$. Combining $d \le k \le d$ gives $k = d$. $\blacksquare$

---

### 10.3 Proof 3 (Exchange Argument): Earliest Deadline First Minimizes Maximum Lateness

**Definition**: A schedule $\mathcal{S}$ has an **inversion** if a job $i$ is scheduled before a job $j$ despite having a later deadline ($d_i > d_j$).

**Theorem 10.3.** *The idle-free Earliest Deadline First (EDF) schedule minimizes maximum lateness $L_{\max}$.*

**Proof**:
1. **Observation 1**: All schedules with $0$ inversions have the exact same maximum lateness (if two jobs have equal deadlines $d_i = d_j$, swapping them preserves the maximum lateness of the pair).
2. **Observation 2**: Any schedule with at least one inversion has a pair of **adjacent** inverted jobs $(i, j)$ (where $i$ immediately precedes $j$ and $d_i > d_j$).
3. **Key Exchange Lemma**: *Swapping two adjacent inverted jobs $(i, j)$ (with $d_i > d_j$) removes one inversion and cannot increase the maximum lateness of the schedule.*
   - Let $s$ be the start time of $i$ before the swap, so $f_i = s + t_i$ and $f_j = s + t_i + t_j$.
   - After swapping $(i, j)$ to $(j, i)$, the new completion times are $f'_j = s + t_j$ and $f'_i = s + t_i + t_j = f_j$.
   - All other jobs $k \notin \{i, j\}$ keep their exact same completion times ($f'_k = f_k$).
   - For job $j$, since $f'_j < f_j$, its lateness decreases: $L'_j = \max(0, f'_j - d_j) \le L_j$.
   - For job $i$, its new completion time is $f'_i = f_j$. Using the inversion hypothesis $d_i > d_j$ (so $-d_i < -d_j$):
     $$f'_i - d_i = f_j - d_i < f_j - d_j \implies L'_i = \max(0, f'_i - d_i) \le \max(0, f_j - d_j) = L_j.$$
   - Therefore, $\max(L'_i, L'_j) \le L_j \le \max(L_i, L_j)$, which proves $L'_{\max} \le L_{\max}$!
4. Starting from any optimal schedule $\mathcal{O}$, at most $\binom{n}{2}$ adjacent inversion swaps transform $\mathcal{O}$ into the inversion-free EDF schedule without ever increasing $L_{\max}$. Hence EDF is optimal. $\blacksquare$

---

### 10.4 Proof 4 (Exchange + Induction): Huffman Prefix-Free Coding Optimality

**Lemma 10.4 (Sibling Exchange Lemma).** *Let $x, y \in \Sigma$ be two symbols with the smallest frequencies ($f_x \le f_y \le f_a$ for all $a \in \Sigma \setminus \{x, y\}$). Then there exists an optimal full prefix-free binary tree $T^*$ in which $x$ and $y$ are sibling leaves at the maximum depth of $T^*$.*

**Proof**: Let $T$ be an arbitrary optimal full binary tree, and let $u, v$ be two sibling leaves at the maximum depth $d_{\max}$ of $T$ (such a sibling pair exists because $T$ is full and any deepest leaf has a sibling, which cannot have children since that would violate maximum depth). Assume without loss of generality $f_u \le f_v$. Since $x, y$ have the two smallest frequencies in $\Sigma$, we have $f_x \le f_u$ and $f_y \le f_v$. Furthermore, since $u, v$ are at maximum depth, $d_T(x) \le d_T(u)$ and $d_T(y) \le d_T(v)$.
Swap the leaf labels of $x$ and $u$, and of $y$ and $v$, to obtain tree $T'$. The change in weighted path length is:
$$\begin{aligned}
\text{ABL}(T) - \text{ABL}(T') &= \big(f_x d_T(x) + f_u d_T(u) - f_x d_T(u) - f_u d_T(x)\big) \\
&\quad + \big(f_y d_T(y) + f_v d_T(v) - f_y d_T(v) - f_v d_T(y)\big) \\
&= \underbrace{(f_u - f_x)}_{\ge 0}\underbrace{\big(d_T(u) - d_T(x)\big)}_{\ge 0} + \underbrace{(f_v - f_y)}_{\ge 0}\underbrace{\big(d_T(v) - d_T(y)\big)}_{\ge 0} \ge 0.
\end{aligned}$$
Thus $\text{ABL}(T') \le \text{ABL}(T)$, so $T'$ is also optimal and places $x, y$ as deepest siblings!

**Theorem 10.5 (Huffman Optimality by Induction on $|\Sigma| = n$).**
- *Base Case ($n = 2$)*: Assigning `0` and `1` (depth 1 each) is the unique full tree on 2 leaves.
- *Inductive Step ($n - 1 \implies n$)*: Let $z$ be the merged meta-symbol with frequency $f_z = f_x + f_y$ on alphabet $\Sigma' = (\Sigma \setminus \{x, y\}) \cup \{z\}$ of size $n - 1$. By the inductive hypothesis, Huffman constructs an optimal tree $T'_{H}$ for $\Sigma'$. Expanding leaf $z$ in $T'_H$ into an internal node with children $x, y$ gives the Huffman tree $T_H$ for $\Sigma$ with cost:
  $$\text{ABL}(T_H) = \text{ABL}(T'_H) + f_x + f_y.$$
  Conversely, by Lemma 10.4, there exists an optimal tree $T^*$ for $\Sigma$ where $x, y$ are siblings. Contracting $x, y$ in $T^*$ into leaf $z$ gives a valid tree $T^{*\prime}$ for $\Sigma'$ with $\text{ABL}(T^{*\prime}) = \text{ABL}(T^*) - (f_x + f_y)$. Since $T'_H$ is optimal for $\Sigma'$, $\text{ABL}(T'_H) \le \text{ABL}(T^{*\prime})$, so $\text{ABL}(T_H) \le \text{ABL}(T^*)$. $\blacksquare$

---

### 10.5 Proof 5 (Cut Property): Kruskal and Prim MST Optimality

**Theorem 10.6 (The Cut Property).** *Let $G=(V,E,w)$ be a connected undirected graph with edge weights, and let $(S, V \setminus S)$ be any cut ($\emptyset \subsetneq S \subsetneq V$). If $e = (u, v)$ is an edge of minimum weight crossing $(S, V \setminus S)$ (and assuming no edge already chosen in our partial forest crosses $(S, V \setminus S)$), then $e$ belongs to some Minimum Spanning Tree of $G$ (and to every MST if edge weights are distinct).*

**Proof (Cycle-Cut Exchange)**: Let $T^*$ be an MST of $G$. If $e \in T^*$, we are done. Suppose $e = (u, v) \notin T^*$ with $u \in S$ and $v \in V \setminus S$. Adding $e$ to $T^*$ creates a unique fundamental cycle $C$ consisting of $e$ and the unique path $P_{uv}$ in $T^*$ between $u \in S$ and $v \in V \setminus S$. Since $P_{uv}$ starts inside $S$ and ends outside $S$, $P_{uv}$ must contain at least one edge $e' \ne e$ that also crosses the cut $(S, V \setminus S)$!
By hypothesis, $e$ is a lightest edge crossing $(S, V \setminus S)$, so $w(e) \le w(e')$. Removing $e'$ from $T^* \cup \{e\}$ breaks the cycle $C$ and reconnects the two components into a valid spanning tree $T' = (T^* \setminus \{e'\}) \cup \{e\}$ of weight:
$$w(T') = w(T^*) - w(e') + w(e) \le w(T^*).$$
Thus $T'$ is also an MST containing $e$. Since both Prim's algorithm (using $S = V(T_{\text{current}})$) and Kruskal's algorithm (using $S = \text{connected component of } u \text{ in } F_{\text{current}}$) always select the minimum-weight edge crossing a cut with no previously chosen crossing edges, both algorithms are globally optimal! $\blacksquare$

---

## 11. Complexity Analysis Summary

| Algorithm | Sorting / Preprocessing | Main Loop / Heap Work | Total Time | Auxiliary Space |
| :--- | :--- | :--- | :--- | :--- |
| **Interval Scheduling (EFT)** | $\Theta(n \log n)$ | $\Theta(n)$ scan | $\Theta(n \log n)$ | $\Theta(n)$ |
| **Interval Partitioning** | $\Theta(n \log n)$ | $n$ heap ops of $O(\log d)$ | $\Theta(n \log n)$ | $\Theta(n)$ |
| **Minimize Max Lateness (EDF)** | $\Theta(n \log n)$ | $\Theta(n)$ scan | $\Theta(n \log n)$ | $\Theta(n)$ |
| **Fractional Knapsack** | $\Theta(n \log n)$ (or $\Theta(n)$ via BFPRT!) | $\Theta(n)$ scan | $\Theta(n \log n)$ or $\Theta(n)$ | $\Theta(n)$ |
| **Huffman Coding** | $\Theta(n)$ `heapify` | $(n-1) \times 3$ heap ops of $O(\log n)$ | $\Theta(n \log n)$ | $\Theta(n)$ |
| **Kruskal's MST** | $\Theta(E \log E) = \Theta(E \log V)$ | $\Theta(E\,\alpha(V))$ Union-Find | $\Theta(E \log V)$ | $\Theta(V + E)$ |
| **Prim's MST** | $\Theta(V)$ init | $\Theta((V+E)\log V)$ binary heap | $\Theta(E \log V)$ | $\Theta(V)$ |
| **Dijkstra's Shortest Path** | $\Theta(V)$ init | $\Theta((V+E)\log V)$ binary heap | $\Theta((V+E) \log V)$ | $\Theta(V)$ |

---

## 12. Counterexample Gallery: When Greedy Fails

Every student of Theory of Algorithms must master constructing **minimal counterexamples** to refute flawed greedy heuristics:

### 12.1 0/1 Knapsack (Density Heuristic $v_i / w_i$ Fails)
- **Heuristic**: Sort indivisible items by decreasing value-to-weight ratio $v_i / w_i$.
- **Minimal Counterexample**: Capacity $W = 10$.
  - Item 1: $w_1 = 2, v_1 = 3$ (density $1.5$).
  - Item 2: $w_2 = 10, v_2 = 14$ (density $1.4$).
  - Greedy picks Item 1 (value $3$, remaining capacity $8 < 10$), total value **$3$**.
  - Optimal 0/1 solution picks Item 2, total value **$14$**! (By setting $w_1 = 1, v_1 = 2$ and $w_2 = W, v_2 = W$, the ratio $\text{OPT}/\text{Greedy} = W/2$ is unbounded!)
- **Why**: In 0/1 Knapsack, indivisible items leave unusable residual capacity ("waste"). Requires **Dynamic Programming** (`01.04`) or the modified $\max(\text{Greedy}, v_{\max})$ 2-approximation (`01.08`).

### 12.2 Coin Change on Non-Canonical Monetary Systems
- **Heuristic**: Repeatedly select the largest coin denomination $c_i \le R$ remaining.
- **Minimal Counterexample**: Coin system $C = \{1, 3, 4\}$, target amount $R = 6$.
  - Greedy picks $4 + 1 + 1 = 6$ (**3 coins**).
  - Optimal solution picks $3 + 3 = 6$ (**2 coins**)!
  - Another classic: $C = \{1, 10, 25\}$, target $R = 30$: Greedy picks $25 + 1 + 1 + 1 + 1 + 1$ (**6 coins**), whereas $10 + 10 + 10$ uses **3 coins**.
- **Why**: While standard decimal/US/Euro coin systems $\{1, 5, 10, 25, \dots\}$ are *canonical* (Pearson's 1994 $O(n^3)$ polynomial-time test checks whether a coin system is canonical), arbitrary systems require **Dynamic Programming** (`01.04`).

### 12.3 Weighted Interval Scheduling
- **Heuristic**: Earliest Finish Time (or highest value $v_i$, or highest density $v_i / (f_i - s_i)$) when intervals have arbitrary weights $v_i > 0$.
- **Minimal Counterexample**:
  - $I_1 = [0, 3)$ with weight $v_1 = 1$,
  - $I_2 = [2, 5)$ with weight $v_2 = 100$.
  - EFT picks $I_1$ (value $1$), blocking $I_2$ (value $100$). Requires **Dynamic Programming** (`01.04`).

### 12.4 Minimizing Maximum Lateness: Shortest Job First & Smallest Slack First Fail
- **Shortest Processing Time ($t_i$) Counterexample**:
  - Job 1: $t_1 = 1, d_1 = 100$.
  - Job 2: $t_2 = 10, d_2 = 10$.
  - Shortest-first schedules $(1, 2)$: $f_1 = 1, f_2 = 11 \implies L_{\max} = 11 - 10 = 1$.
  - EDF schedules $(2, 1)$: $f_2 = 10, f_1 = 11 \implies L_{\max} = 0$!
- **Smallest Slack ($d_i - t_i$) Counterexample**:
  - Job 1: $t_1 = 1, d_1 = 2$ (slack $d_1 - t_1 = 1$).
  - Job 2: $t_2 = 10, d_2 = 10$ (slack $d_2 - t_2 = 0$).
  - Smallest-slack schedules $(2, 1)$: $f_2 = 10, f_1 = 11 \implies L_1 = 11 - 2 = 9$.
  - EDF schedules $(1, 2)$: $f_1 = 1, f_2 = 11 \implies L_2 = 11 - 10 = 1 < 9$!

### 12.5 Dijkstra's Algorithm with Negative Edge Weights (and the $+C$ Shift Fallacy)
- **Minimal Counterexample**: Directed triangle on $\{s, u, v\}$ with edges $(s, v) = 2$, $(s, u) = 5$, and $(u, v) = -10$.
  - Dijkstra pops $s$, then pops $v$ with $d[v] = 2$ and permanently locks $v$! When $u$ is popped later with $d[u] = 5$, the path $s \to u \to v$ has length $5 - 10 = -5 < 2$, violating the settled-set invariant!
- **Why "Adding $+C$ to All Edges" Fails**: Suppose we have two paths from $s$ to $t$: Path $P_1$ has **1 edge** of weight $3$, and Path $P_2$ has **3 edges** of weights $2, 2, -2$ (total weight $2 < 3$, so $P_2$ is shorter). If we add $C = +2$ to every edge so weights become non-negative, Path $P_1$ increases by $1 \cdot C = 2$ (new weight $5$), whereas Path $P_2$ increases by **$3 \cdot C = 6$** (new weight $8$)! Adding $+C$ penalizes paths with more edges by $|P| \cdot C$, changing which path is shortest!

---

## 13. Alternative Approaches

- **$O(n)$ Fractional Knapsack via BFPRT Median-of-Medians**: Although sorting items by $v_i / w_i$ takes $\Theta(n \log n)$ time, Fractional Knapsack can actually be solved in **deterministic $\Theta(n)$ time** using Divide and Conquer (`01.01`): find the median density $\rho^*$ in $O(n)$ time using BFPRT, partition items into $G_{>}, G_{=}, G_{<}$ around $\rho^*$, and sum the weights $W_{>}$ of $G_{>}$. If $W_{>} > W$, discard $G_{=}$ and $G_{<}$ and recurse on $G_{>}$; otherwise take all of $G_{>}$, reduce $W \leftarrow W - W_{>}$, and recurse on $G_{<}$ ($T(n) = T(n/2) + \Theta(n) = \Theta(n)$)!
- **$O(n)$ Huffman Coding on Pre-Sorted Frequencies (Van Leeuwen, 1976)**: If symbol frequencies are already sorted, Huffman's algorithm can be executed in **$\Theta(n)$ time without a heap** by maintaining two FIFO queues: $Q_1$ (original leaves in sorted order) and $Q_2$ (newly merged internal nodes, which are naturally produced in monotonically non-decreasing order of weight!).

---

## 14. Connections with Other Paradigms and Stages

- **Forward to [`01.04 Dynamic Programming`](../../dynamic-programming/README.md)**: When the Greedy Choice Property fails (Weighted Interval Scheduling, 0/1 Knapsack, Non-Canonical Coin Change, Optimal Binary Search Trees where leaf order is fixed), Optimal Substructure still holds, and Dynamic Programming solves the problem by evaluating all local choices via a recurrence.
- **Forward to [`01.08 Approximation Algorithms`](../../approximation-algorithms/README.md)**: When a problem is NP-hard (Set Cover, Load Balancing, Metric $k$-Center, Knapsack), simple greedy algorithms often become **provable approximation algorithms** (e.g., Greedy Set Cover achieves an $H_n \approx \ln n$ approximation ratio!).
- **Forward to [`02.01 Matroid & Submodular Optimization`](../../../02-advanced-tda/matroid-and-submodular-optimization/README.md)**: Generalizes greedy optimization to Matroid Intersection ($O(nr^2)$) and Monotone Submodular Maximization ($1 - 1/e \approx 0.632$ Nemhauser–Wolsey guarantee).
- **Forward to [`02.06 Online Algorithms`](../../../02-advanced-tda/online-and-learning-augmented-algorithms/README.md)**: Contrasts Belady's offline optimal caching rule with online LRU/FIFO/Marking competitive ratios ($k$-competitive deterministically, $H_k$-competitive randomized).

---

## 15. Self-Assessment Checkpoints

<details>
<summary><strong>Checkpoint 1: Why does Huffman coding NOT work for Optimal Binary Search Trees (OBST)?</strong></summary>

In Huffman coding, leaves can be permuted arbitrarily—any two symbols $x, y$ can be placed as siblings anywhere in the tree. In an **Optimal Binary Search Tree** (`01.04 Dynamic Programming`), the keys $k_1 < k_2 < \dots < k_n$ must appear in **strictly increasing in-order traversal**! Merging two non-adjacent low-frequency keys would violate the BST search property, so OBST requires $O(n^3)$ (or $O(n^2)$ Knuth-optimized) Dynamic Programming (or $O(n \log n)$ Hu–Tucker for alphabetic trees).
</details>

<details>
<summary><strong>Checkpoint 2: If all edge weights in a connected graph are distinct, is the Minimum Spanning Tree unique?</strong></summary>

**Yes!** Suppose for contradiction that there exist two distinct MSTs $T_1 \ne T_2$. Let $e = (u, v)$ be the minimum-weight edge in the symmetric difference $T_1 \triangle T_2$, and assume without loss of generality $e \in T_1 \setminus T_2$. Adding $e$ to $T_2$ creates a unique cycle $C \subseteq T_2 \cup \{e\}$. Not every edge of $C$ can belong to $T_1$ (since $T_1$ is acyclic), so there is some edge $e' \in C \setminus T_1$. Because $e' \in T_2 \setminus T_1 \subseteq T_1 \triangle T_2$ and all weights are distinct, our choice of $e$ as the minimum-weight edge in $T_1 \triangle T_2$ forces $w(e) < w(e')$. Then $T'_2 = (T_2 \setminus \{e'\}) \cup \{e\}$ is a spanning tree with $w(T'_2) = w(T_2) - w(e') + w(e) < w(T_2)$, contradicting that $T_2$ is an MST!
</details>

<details>
<summary><strong>Checkpoint 3: In Minimizing Maximum Lateness, what if jobs have release times $r_i > 0$ (cannot start before $r_i$) and preemption is NOT allowed?</strong></summary>

When jobs have arbitrary release times $r_i \ge 0$ and cannot be preempted, Earliest Deadline First is **no longer optimal**, and in fact deciding whether $L_{\max} \le 0$ is **strongly NP-complete** (by reduction from 3-Partition)! For a 2-job counterexample to non-preemptive EDF: Job 1 has $r_1 = 0, t_1 = 10, d_1 = 20$; Job 2 has $r_2 = 1, t_2 = 2, d_2 = 3$. At $t = 0$, only Job 1 is available; starting Job 1 non-preemptively delays Job 2 until $t = 10$ ($L_2 = 10 + 2 - 3 = 9$), whereas idling for 1 unit of time to run Job 2 at $[1, 3]$ and Job 1 at $[3, 13]$ achieves $L_{\max} = 0$!
</details>
