# Branch 24 — Parallel, External-Memory & Cache-Oblivious Algorithms (`03-parallel`)

> **Position in Curriculum**: Stage 03 (Beyond Core TDA) — Branch 24 (`03.24`)  
> **Primary Companion Module**: [`parallel_and_cache_oblivious.py`](./parallel_and_cache_oblivious.py)  
> **Interactive Lecture Deck**: [`24-parallel-and-cache-oblivious-algorithms.html`](../../../slides/beyond-tda/24-parallel-and-cache-oblivious-algorithms.html)  
> **Exercise Suite**: [`problems.md`](./exercises/problems.md) | [`hints.md`](./exercises/hints.md) | [`solutions.md`](./exercises/solutions.md)  
> **Sub-Branches**: [01 PRAM, Work-Span & Brent's Theorem](./01-pram-work-span-and-brent-theorem/README.md) | [02 External-Memory I/O Model & B-Trees](./02-external-memory-io-model-and-btrees/README.md) | [03 Cache-Oblivious Algorithms & vEB Layouts](./03-cache-oblivious-algorithms-and-veb-layouts/README.md)

---

## Stage A — Plain-Language Intuition: Conquering Parallelism and the Memory Wall

The classical Random Access Machine (RAM) model assumes a single sequential processor and a flat, infinitely fast memory where every address lookup costs $1$ unit of time. On modern computing hardware—from multi-core CPUs and 10,000-core GPUs to multi-terabyte NVMe databases—that assumption fails along two orthogonal axes:

1. **The Parallelism Bottleneck (Amdahl & Span Limits)**: Adding $P$ processor cores does not speed up a sequential dependency chain. If an algorithm computes $y_i = y_{i-1} + x_i$ one step at a time, $P = 10{,}000$ processors sit idle waiting for the single active core. To unlock parallel hardware without wasting energy, an algorithm must simultaneously achieve **work efficiency** (total operations $W(n)$ matching the best sequential algorithm $\Theta(T_{\text{seq}}(n))$) and **polylogarithmic span** (critical dependency depth $D(n) = O(\log^k n)$).
2. **The Memory-Hierarchy Wall (Latency vs. Bandwidth)**: Fetching a 64-byte cache line from L1 cache takes $\sim 1\,\text{ns}$, from main DRAM takes $\sim 80\,\text{ns}$, and fetching a 4 KB page from disk/SSD takes $\sim 10^4\text{--}10^7\,\text{ns}$. An algorithm's real-world wall-clock time is frequently dominated not by arithmetic instructions, but by **block transfers (I/Os)** between fast memory of capacity $M$ and slow memory transferred in blocks of size $B$.

This branch develops the three rigorous mathematical models that govern modern parallel and memory-hierarchy algorithm design:

- **PRAM & the Work-Span DAG Model (`03.24.1`)**: Formalizes parallel computation via EREW/CREW/CRCW shared-memory hierarchies and directed acyclic task graphs characterized by total **Work** $W = T_1$ and critical-path **Span** $D = T_\infty$. **Brent's Scheduling Theorem** ($T_P \le \lfloor(W - D)/P\rfloor + D$) proves that any work-efficient low-span algorithm automatically scales across $P$ processors, exemplified by **Blelloch's $O(n)$-work, $O(\log n)$-span parallel prefix scan** and **Wyllie's pointer-jumping list ranking**.
- **The Aggarwal–Vitter External-Memory (DAM) Model (`03.24.2`)**: Measures complexity strictly by the number of $B$-element block transfers between an internal memory of size $M$ and external storage. Proves the information-theoretic **External Sorting Lower Bound** $\Omega\!\big(\frac{N}{B} \log_{M/B} \frac{N}{B}\big)$ matched by $\Theta(M/B)$-way external merge sort, and constructs **$B$-trees** ($\Theta(\log_B N)$ search/update I/Os) and **Arge's Buffer Trees** ($\Theta(\frac{1}{B}\log_{M/B}\frac{N}{B})$ amortized insert I/Os).
- **The Frigo–Leiserson–Prokop Cache-Oblivious Model (`03.24.3`)**: Designs algorithms that **never reference the hardware parameters $M$ or $B$ in their code**, yet provably achieve optimal I/O complexity across *every* level of a multi-level cache hierarchy simultaneously (L1, L2, L3, DRAM, SSD)! Under the ideal-cache model and tall-cache assumption $M = \Omega(B^2)$, recursive divide-and-conquer matrix transposition/multiplication, **van Emde Boas (vEB) recursive tree layouts** ($\Theta(\log_B N)$ cache misses), and **$k$-Funnelsort** ($\Theta(\frac{N}{B}\log_{M/B}\frac{N}{B})$ cache misses) match tuned external-memory algorithms without knowing $M$ or $B$.

### Curriculum Map of Branch 24 Sub-Branches

| Sub-Branch | Core Mathematical Object | Flagship Guarantee | Companion Code Target |
| :--- | :--- | :--- | :--- |
| [01 PRAM, Work-Span & Brent's Theorem](./01-pram-work-span-and-brent-theorem/README.md) | Computation DAG $G=(V,E)$, Work $W$, Span $D$, Blelloch scan tree | $\max(W/P, D) \le T_P \le \lfloor(W-D)/P\rfloor + D$; scan in $W=2n-2, D=2\log_2 n$ | `WorkSpanDAG`, `simulate_brent_schedule`, `blelloch_exclusive_scan`, `parallel_list_ranking` |
| [02 External-Memory I/O Model & B-Trees](./02-external-memory-io-model-and-btrees/README.md) | $(N, M, B)$ DAM model, $\Theta(M/B)$-way merge, $B$-tree page fanout $\Theta(B)$ | Sorting in $\Theta(\frac{N}{B}\log_{M/B}\frac{N}{B})$ I/Os; $B$-tree search in $\Theta(\log_B N)$ I/Os | `ExternalMemoryBlockManager`, `external_merge_sort`, `ExternalBTree` |
| [03 Cache-Oblivious Algorithms & vEB Layouts](./03-cache-oblivious-algorithms-and-veb-layouts/README.md) | Ideal-cache $(M, B)$ model, vEB recursive tree split, $k$-merger buffer tree | Optimal $\Theta(\log_B N)$ search & $\Theta(\frac{N}{B}\log_{M/B}\frac{N}{B})$ Funnelsort without knowing $M, B$ | `IdealCacheSimulator`, `cache_oblivious_transpose`, `build_veb_layout`, `cache_oblivious_funnelsort` |

---

## Stage B — Historical Genesis & Intellectual Lineage

- **1972–1979 (B-Trees & Pointer Jumping)**: **Rudolf Bayer and Edward McCreight (1972)** invented the **$B$-tree**, replacing binary branching ($2$) with disk-page branching ($\Theta(B)$) to cut database index height from $\log_2 N$ to $\log_B N$. In 1979, **James Wyllie** introduced pointer jumping on the PRAM model, solving linked-list ranking in $O(\log n)$ parallel time.
- **1974 (Brent's Scheduling Principle)**: **Richard P. Brent (1974)** (*JACM*) proved that evaluating arithmetic expressions or DAGs with $W$ total operations and depth $D$ on $P$ processors requires at most $\lfloor(W - D)/P\rfloor + D$ steps, decoupling algorithm design (Work & Span) from machine processor count $P$.
- **1988 (The External-Memory I/O Model)**: **Alok Aggarwal and Jeffrey S. Vitter (1988)** (*CACM*) formalized the two-level $(N, M, B)$ Disk Access Machine (DAM) model and proved the fundamental permutation and sorting I/O lower bounds: $\text{Sort}(N) = \Theta\!\big(\frac{N}{B}\log_{M/B}\frac{N}{B}\big)$.
- **1990–1992 (Work-Efficient Parallel Primitives & PRAM Synthesis)**: **Guy E. Blelloch (1990)** demonstrated that the up-sweep/down-sweep all-prefix-sums (scan) primitive executes in $O(n)$ work and $O(\log n)$ span, serving as the workhorse for parallel radix sort, stream compaction, quicksort partitioning, and graph traversal; **Joseph JáJá (1992)** codified the EREW/CREW/CRCW PRAM complexity hierarchy and Cole's $O(\log n)$ pipelined merge sort.
- **1999–2012 (The Cache-Oblivious Breakthrough)**: **Matteo Frigo, Charles E. Leiserson, Harald Prokop, and Sridhar Ramachandran (FOCS 1999 / *ACM TALG* 2012)** introduced the **Cache-Oblivious Model**, proving via the Sleator–Tarjan competitive LRU theorem that an algorithm designed for an ideal offline cache of unknown parameters $(M, B)$ automatically achieves optimal I/O complexity across any multi-level physical LRU/FIFO cache hierarchy.
- **2023–2024 (Work-Efficient Parallel Derandomization)**: **Mohsen Ghaffari, Christoph Grunau, and Václav Rozhoň (FOCS 2023; STOC 2024)** resolved a 35-year open question in parallel complexity by achieving work-efficient deterministic $\text{NC}$ parallel derandomization via pairwise-independent random walks and bootstrapping.

---

## Stage C — Concrete Motivating Problem & Worked Numerical Traces

### Motivating Problem
1. **Parallel Stream Compaction**: Given an array $A = [a_0, \dots, a_{n-1}]$ and a predicate $p(a_i) \in \{0, 1\}$, pack all elements with $p(a_i) = 1$ into a contiguous output array in $O(\log n)$ parallel depth and $O(n)$ total operations (no atomic lock contention!). The exact destination offset of each surviving element $a_i$ is the **exclusive prefix sum** of the predicate array $[p(a_0), \dots, p(a_{n-1})]$.
2. **Out-of-Core Sorting & Indexing**: Sort $N$ records when RAM holds only $M \ll N$ records and disk transfers blocks of size $B$, and support static/dynamic dictionary lookups in $O(\log_B N)$ block transfers.

### Worked Trace 1 — Blelloch Up-Sweep & Down-Sweep Exclusive Scan ($n = 8$)
Compute the exclusive prefix sum of $A = [3, 1, 7, 0, 4, 1, 6, 3]$ ($n = 8 = 2^3$):
1. **Phase 1 — Up-Sweep (Parallel Balanced Binary Tree Reduction, $d = 0, 1, 2$)**:
   - Start (`stride = 1`): $[3, 1, 7, 0, 4, 1, 6, 3]$
   - Level $d=0$ (`step=1, stride=2`, add index $2k$ into $2k+1$, $4$ parallel adds):
     $$[3, \mathbf{4}, 7, \mathbf{7}, 4, \mathbf{5}, 6, \mathbf{9}] \qquad (3+1=4,\; 7+0=7,\; 4+1=5,\; 6+3=9).$$
   - Level $d=1$ (`step=2, stride=4`, add index $4k+1$ into $4k+3$, $2$ parallel adds):
     $$[3, 4, 7, \mathbf{11}, 4, 5, 6, \mathbf{14}] \qquad (4+7=11,\; 5+9=14).$$
   - Level $d=2$ (`step=4, stride=8`, add index $3$ into $7$, $1$ parallel add):
     $$[3, 4, 7, 11, 4, 5, 6, \mathbf{25}] \qquad (11+14=25 = \text{total sum}).$$
   *Up-sweep work*: $4 + 2 + 1 = 7 = n - 1$ additions across $3 = \log_2 n$ parallel steps.
2. **Phase 2 — Clear Root & Down-Sweep ($d = 2, 1, 0$)**:
   At each active pair $(L, R)$, update $(A[L], A[R]) \leftarrow (A[R],\; A[R] + A[L_{\text{old}}])$:
   - Clear root `A[7] = 0`: $[3, 4, 7, 11, 4, 5, 6, \mathbf{0}]$
   - Level $d=2$ (`step=4`, pair $(3, 7)$ with old values $(11, 0)$): `A[3] = 0`, `A[7] = 0 + 11 = 11`:
     $$[3, 4, 7, \mathbf{0}, 4, 5, 6, \mathbf{11}].$$
   - Level $d=1$ (`step=2`, pairs $(1, 3)$ and $(5, 7)$ with old values $(4, 0)$ and $(5, 11)$):
     $$[3, \mathbf{0}, 7, \mathbf{4}, 4, \mathbf{11}, 6, \mathbf{16}] \qquad (0+4=4;\; 11+5=16).$$
   - Level $d=0$ (`step=1`, pairs $(0,1), (2,3), (4,5), (6,7)$ with old values $(3,0), (7,4), (4,11), (6,16)$):
     $$[\mathbf{0}, \mathbf{3}, \mathbf{4}, \mathbf{11}, \mathbf{11}, \mathbf{15}, \mathbf{16}, \mathbf{22}].$$
   *Result*: $[0, 3, 4, 11, 11, 15, 16, 22]$—the exact exclusive prefix sums in $2(n-1) = 14$ total additions and $2\log_2 n = 6$ parallel steps!

### Worked Trace 2 — Brent's Scheduling Theorem on an Irregular 5-Task DAG ($P = 3$)
Consider the computation DAG in `parallel_and_cache_oblivious.py`:
- Tasks: $A$ (cost $3$, no deps), $B$ (cost $2$, no deps), $C$ (cost $2$, dep $A$), $D$ (cost $4$, deps $A, B$), $E$ (cost $1$, deps $C, D$).
- Total **Work**: $W = 3 + 2 + 2 + 4 + 1 = 12$.
- Critical-path **Span**: Path $A(3) \to D(4) \to E(1)$ has length $D = 3 + 4 + 1 = 8$.
- Expanding into unit-time tasks across levels $\ell = 1, \dots, 8$:
  - Level $1$: $\{A_0, B_0\}$ ($w_1 = 2$)
  - Level $2$: $\{A_1, B_1\}$ ($w_2 = 2$)
  - Level $3$: $\{A_2\}$ ($w_3 = 1$)
  - Level $4$: $\{C_0, D_0\}$ ($w_4 = 2$)
  - Level $5$: $\{C_1, D_1\}$ ($w_5 = 2$)
  - Level $6$: $\{D_2\}$ ($w_6 = 1$)
  - Level $7$: $\{D_3\}$ ($w_7 = 1$)
  - Level $8$: $\{E_0\}$ ($w_8 = 1$)
- For $P = 3$ processors, every level satisfies $w_\ell \le 2 < 3$, so $\lceil w_\ell / 3 \rceil = 1$ step per level, giving $T_3 = 8$ steps, which satisfies Brent's tight inequality:
  $$\max(\lceil W/P \rceil, D) = \max(4, 8) = 8 \le T_3 = 8 \le \left\lfloor \frac{W - D}{P} \right\rfloor + D = \left\lfloor \frac{4}{3} \right\rfloor + 8 = 9.$$

### Worked Trace 3 — van Emde Boas (vEB) vs. BFS Static BST Layout ($h = 4, N = 15, B = 3$)
Consider a complete binary search tree of height $h = 4$ ($15$ nodes labeled in BFS level-order $1 \dots 15$: root $1$, children $2, 3$, grandchildren $4..7$, leaves $8..15$) stored in blocks of size $B = 3$ nodes:
- **BFS Layout**: $[1, 2, 3 \mid 4, 5, 6 \mid 7, 8, 9 \mid 10, 11, 12 \mid 13, 14, 15]$.
  Root-to-leaf path $1 \to 3 \to 7 \to 15$ touches blocks $\{1,2,3\}$, $\{7,8,9\}$, and $\{13,14,15\}$ ($3$ block transfers). On a tree of height $H$, once depth exceeds $\log_2 B$, **every single step** in BFS jumps to a new memory block, incurring $H - \log_2 B = \Theta(\log_2 N)$ cache misses!
- **vEB Recursive Layout**: Split height $h = 4$ at depth $h/2 = 2$ into one top subtree $T_0 = \{1, 2, 3\}$ of height $2$ and four bottom subtrees $B_1 = \{4, 8, 9\}$, $B_2 = \{5, 10, 11\}$, $B_3 = \{6, 12, 13\}$, $B_4 = \{7, 14, 15\}$ of height $2$:
  $$\text{vEB Array} = \big[\underbrace{1, 2, 3}_{T_0} \;\big|\; \underbrace{4, 8, 9}_{B_1} \;\big|\; \underbrace{5, 10, 11}_{B_2} \;\big|\; \underbrace{6, 12, 13}_{B_3} \;\big|\; \underbrace{7, 14, 15}_{B_4}\big].$$
  Now **every single subtree of height $2$ fits inside one block of size $B = 3$**! Any root-to-leaf query (e.g., $1 \to 3 \to 7 \to 15$) touches only **two** blocks ($T_0$ and $B_4$), generalizing to $\Theta(\log_B N)$ cache misses for arbitrary unknown $B$!

---

## Stage D — Algorithmic Walkthrough: Blelloch Scan, External Merge & vEB Layout

```
 [A] BLELLOCH WORK-EFFICIENT PARALLEL SCAN (W = 2(n-1), D = 2 log2 n)
 ────────────────────────────────────────────────────────────────────
   Up-Sweep (Reduce):                  Down-Sweep (Distribute):
   [a0, a1, a2, a3, a4, a5, a6, a7]    Root set to 0 -> push (L, R) = (R, L+R)
     └───┼───┘   └───┼───┘               ┌───┴───┐       ┌───┴───┐
        sum01       sum23 ...            0     sum0..3  ...    sum0..6

 [B] VAN EMDE BOAS (vEB) CACHE-OBLIVIOUS TREE LAYOUT (NO M OR B PARAMETER!)
 ──────────────────────────────────────────────────────────────────────────
           /\             Memory Layout Order:
          /T0\  h/2       [ vEB(T0) | vEB(B1) | vEB(B2) | ... | vEB(Bk) ]
         /____\           At the recursive level where subtree height <= log2(B),
        /\ /\ /\          each subtree size <= B sits contiguously in <= 2 cache lines!
       /B1/B2/Bk\ h/2     Total cache misses along height log2(N):
      /__/__/____\        (log2 N) / (log2 B) = O(log_B N) for EVERY block size B!
```

---

## Stage E — Mathematical Foundations & Formal Definitions

| Symbol | Domain & Definition |
| :--- | :--- |
| $W = T_1(n)$, $D = T_\infty(n)$ | **Work** (total unit operations on $1$ processor) and **Span / Critical-Path Depth** (steps on $\infty$ processors). |
| $T_P(n)$ | Minimum execution time on $P$ identical parallel processors. |
| $W / D$ | **Parallelism** of a computation (average number of operations executable concurrently along the critical path). |
| $\text{EREW} \subsetneq \text{CREW} \subsetneq \text{CRCW}$ | PRAM shared-memory access models: Exclusive/Concurrent Read, Exclusive/Concurrent Write (Common, Arbitrary, Priority). |
| $N, M, B \in \mathbb{Z}_{>0}$ | Problem input size $N$, internal fast-memory capacity $M$, and block/cache-line transfer size $B$ ($1 \le B \le M/2$). |
| $n = N / B$, $m = M / B$ | Input size measured in blocks ($n$) and internal memory capacity measured in blocks ($m$). |
| $\operatorname{Scan}(N) = \Theta(\lceil N / B \rceil)$ | Linear scanning I/O complexity in the External-Memory and Cache-Oblivious models. |
| $\operatorname{Sort}(N) = \Theta\!\left(\frac{N}{B}\log_{M/B}\frac{N}{B}\right)$ | Optimal external-memory / cache-oblivious sorting I/O complexity. |
| $M = \Omega(B^2)$ | **Tall-Cache Assumption**: cache holds at least as many lines ($M/B$) as words per line ($B$), enabling square $B \times B$ block caching. |

### Core Structural Definitions

1. **Computation DAG & Parallel Speedup**: A parallel execution trace is a directed acyclic graph $G = (V, E)$ where $|V| = W$ unit-time instruction vertices and edges $(u, v) \in E$ represent data or control dependencies. The span $D$ is the number of vertices on the longest directed path in $G$. The **speedup** on $P$ processors is $S_P = T_1 / T_P = W / T_P \le P$, and parallel efficiency is $E_P = S_P / P = W / (P T_P) \in (0, 1]$.
2. **Aggarwal–Vitter Disk Access Machine (DAM) Model**: The CPU operates only on data residing in internal memory of capacity $M$ words. Moving $B$ contiguous words between external disk and internal memory costs $1$ I/O operation; internal computation is free when measuring I/O complexity.
3. **Frigo–Leiserson–Prokop Ideal-Cache (Cache-Oblivious) Model**: The algorithm is written for a standard RAM without knowing $M$ or $B$. Memory is automatically managed by an ideal cache of capacity $M$ and block size $B$ using **optimal offline replacement (Belady's MIN)**. By the **Sleator–Tarjan (1985) $2$-Competitiveness Lemma**, any algorithm incurring $Q(N; M, B)$ misses on an ideal cache of size $M$ incurs at most $2 Q(N; M/2, B)$ misses on a hardware **LRU or FIFO** cache of size $M$ (and because regular complexity functions like $\frac{N}{B}\log_{M/B}\frac{N}{B}$ change by only $O(1)$ when $M \to M/2$, asymptotic bounds transfer unmodified to real LRU hardware!).

---

## Stage F — Algorithm Construction & Correctness Invariants

### 1. Blelloch Exclusive Prefix Scan (Blelloch 1990)
Given associative binary operator $\oplus$ with identity $I_\oplus$ and array $A[0 \dots m-1]$ padded to $m = 2^L$:
- **Up-Sweep Invariant**: After phase $d \in \{0, \dots, L-1\}$ (`step` $= 2^d$, `stride` $= 2^{d+1}$), for every $k \in \{0, \dots, m/2^{d+1} - 1\}$, entry $A[k \cdot 2^{d+1} + 2^{d+1} - 1]$ holds the subtree reduction $\bigoplus_{j = k \cdot 2^{d+1}}^{k \cdot 2^{d+1} + 2^{d+1} - 1} a_j$.
- **Down-Sweep Invariant**: After setting root $A[m-1] \leftarrow I_\oplus$ and completing down-sweep levels $L-1$ down to $d$, every block $k$ of size $2^d$ has its rightmost entry $A[k \cdot 2^d + 2^d - 1]$ equal to the exact exclusive prefix sum $\bigoplus_{j=0}^{k \cdot 2^d - 1} a_j$ of all elements strictly preceding that block! At termination ($d = 0$, blocks of size $1$), $A[i] = \bigoplus_{j=0}^{i-1} a_j$ for all $i \in [0, m)$.

### 2. Wyllie's Pointer Jumping for Parallel List Ranking (Wyllie 1979)
Given a singly linked list stored in an arbitrary array of $n$ nodes with successor pointers `succ[i]` ($\text{succ}[\text{tail}] = -1$), initialize `dist[i] = 0` if `succ[i] == -1` else `1`:
- **Synchronous Round Invariant**: After $t \ge 0$ synchronous parallel rounds where every active node updates `(dist[i], succ[i]) <- (dist[i] + dist[succ[i]], succ[succ[i]])`:
  1. If node $i$ is at true distance $k \le 2^t$ from the tail, then `succ[i] == -1` and `dist[i] == k`.
  2. If node $i$ is at true distance $k > 2^t$ from the tail, then `succ[i]` is the unique ancestor $2^t$ hops ahead of $i$ and `dist[i] == 2^t`.
  Termination occurs in exactly $\lceil \log_2 n \rceil$ rounds ($D = O(\log n)$ span, $W = O(n \log n)$ work).

### 3. Cache-Oblivious $k$-Funnelsort & $k$-Merger (Frigo et al. 1999)
To sort $n$ elements without knowing $M$ or $B$:
1. Partition the array into $k = \lfloor n^{1/3} \rfloor$ contiguous subarrays of size $n / k \approx n^{2/3}$.
2. Recursively Funnelsort each of the $k$ subarrays.
3. Merge the $k$ sorted runs using a **$k$-funnel (recursive binary merger tree)**: a $k$-merger is built recursively from one top $\sqrt{k}$-merger fed by $\sqrt{k}$ bottom $\sqrt{k}$-mergers via intermediate circular FIFO buffers of capacity $2 k^{3/2}$ laid out contiguously in van Emde Boas order, producing $k^3 = n$ sorted outputs.

---

## Stage G — Theorems, Explicit Assumptions & Step-by-Step Proofs

### Theorem 1 (Brent's Scheduling Theorem & Greedy List-Scheduling Optimality)
**Statement** (Brent 1974): Let $G = (V, E)$ be a computation DAG with total work $W = |V|$ unit-time operations and critical-path span $D$. Then on $P \ge 1$ processors:
1. *(Universal Lower Bounds)*: $T_P \ge \lceil W / P \rceil$ (Work Law) and $T_P \ge D$ (Span Law).
2. *(Brent's Constructive & Greedy Upper Bound)*: Any work-conserving greedy schedule (which never leaves a processor idle while a ready task exists) and Brent's level-synchronous schedule finish in at most:
   $$T_P \le \left\lfloor \frac{W - D}{P} \right\rfloor + D \le \frac{W}{P} + D.$$

**Step-by-Step Proof**:
1. *Lower bounds*: At most $P$ unit operations execute per time step, so executing $W$ operations takes at least $\lceil W / P \rceil$ steps. Meanwhile, any directed path of $D$ vertices must execute strictly sequentially, requiring at least $D$ steps.
2. *Level-by-level constructive proof*: Partition $V$ by earliest finish level $\ell \in \{1, \dots, D\}$, where $V_\ell$ contains all vertices whose longest incoming path has $\ell$ vertices. Let $w_\ell = |V_\ell|$, so $\sum_{\ell=1}^D w_\ell = W$ and $w_\ell \ge 1$ for every $\ell \in \{1, \dots, D\}$. Since all vertices in $V_\ell$ are mutually independent once levels $1 \dots \ell-1$ complete, $P$ processors execute level $V_\ell$ in $\lceil w_\ell / P \rceil$ steps. Using the integer identity $\lceil w_\ell / P \rceil = \lfloor (w_\ell - 1) / P \rfloor + 1$:
   $$T_P \le \sum_{\ell=1}^D \left\lceil \frac{w_\ell}{P} \right\rceil = \sum_{\ell=1}^D \left( \left\lfloor \frac{w_\ell - 1}{P} \right\rfloor + 1 \right) \le \left\lfloor \frac{\sum_{\ell=1}^D (w_\ell - 1)}{P} \right\rfloor + D = \left\lfloor \frac{W - D}{P} \right\rfloor + D.$$
3. *Greedy list-scheduling proof*: In any greedy schedule of length $T$, partition the $T$ time steps into **complete steps** (all $P$ processors busy) and **incomplete steps** (at least $1$ processor idle, so at most $P-1$ tasks execute, and because the schedule is greedy, **every** currently ready task is executing!). On every incomplete step, the maximum remaining critical-path length among unexecuted vertices strictly decreases by $1$ (since every maximal-height unexecuted vertex has zero unexecuted predecessors and is therefore ready and executed!). Because initial critical-path height is $D$, there are at most $D$ incomplete steps (each executing $\ge 1$ task). The remaining $T - n_{\text{inc}}$ complete steps execute $P$ tasks each, so $W \ge P(T - n_{\text{inc}}) + n_{\text{inc}} = P T - (P - 1)n_{\text{inc}} \ge P T - (P - 1)D$, which rearranges to $T \le \lfloor (W - D)/P \rfloor + D$. $\blacksquare$

---

### Theorem 2 (Aggarwal–Vitter External-Memory Sorting Lower & Upper Bound)
**Statement** (Aggarwal & Vitter 1988): In the comparison-based $(N, M, B)$ External-Memory DAM model where input items initially reside in $N / B$ disk blocks (with at most one block initially in internal memory), sorting $N$ items requires:
$$\operatorname{Sort}(N) = \Theta\!\left(\frac{N}{B} \log_{M/B} \frac{N}{B}\right) \text{ block I/Os}.$$

**Step-by-Step Proof**:
1. *Upper bound via $\Theta(M/B)$-way External Merge Sort*:
   - **Pass 0 (Run Formation)**: Read $N/M$ chunks of size $M$ ($M/B$ blocks each), sort each chunk in internal memory ($0$ extra I/Os), and write $N/M$ sorted runs back to disk. Cost: $2 \frac{N}{B}$ I/Os.
   - **Merge Passes**: Allocate $k = \lfloor M/B \rfloor - 1 \ge 2$ input block buffers (one block per active run) and $1$ output block buffer in internal memory of size $M$. Each merge pass merges groups of $k$ runs into $1$ sorted run of $k\times$ larger length while reading and writing every block once ($2\frac{N}{B}$ I/Os per pass). Reaching a single sorted run of size $N$ from $N/M$ initial runs takes $\lceil \log_k(N/M) \rceil = \Theta\big(\log_{M/B}(N/M)\big)$ passes, giving total I/Os:
     $$2\frac{N}{B}\Big(1 + \big\lceil \log_{\lfloor M/B \rfloor - 1}(N/M) \big\rceil\Big) = O\!\left(\frac{N}{B}\log_{M/B}\frac{N}{B}\right).$$
2. *Information-theoretic lower bound*:
   Initially, all $N!$ input permutations are possible. In Pass 0 (or via the initial $N/B$ input reads), sorting within each read block of $B$ items can resolve at most $(B!)^{N/B}$ relative orderings across the $N/B$ blocks. Thereafter, each time a new block of $B$ elements is read into internal memory holding at most $M - B$ previously resident elements, the $B$ elements of the block are already internally sorted (or even if unsorted, at most $B! \binom{M}{B}$ new outcomes can be distinguished by comparing the $B$ elements against the $M-B$ elements in RAM; once blocks are internally sorted after the first $\frac{N}{B}$ reads, merging $B$ sorted items into $M-B$ sorted items yields at most $\binom{M}{B}$ outcomes per I/O). Consequently, after $\frac{N}{B} + t$ block reads, the total number of distinguishable permutations is at most $(B!)^{N/B} \binom{M}{B}^t$. To distinguish all $N!$ permutations:
   $$(B!)^{N/B} \binom{M}{B}^t \ge N! \implies t \log_2 \binom{M}{B} \ge \log_2(N!) - \frac{N}{B}\log_2(B!).$$
   Using Stirling's approximation $\log_2(N!) = N \log_2 N - O(N)$, $\frac{N}{B}\log_2(B!) = N\log_2 B - O(N)$, and $\log_2 \binom{M}{B} \le \log_2\big(\frac{eM}{B}\big)^B = B \log_2(eM/B)$:
   $$t \cdot B \log_2\!\left(\frac{eM}{B}\right) \ge N \log_2\!\left(\frac{N}{B}\right) - O(N) \implies t = \Omega\!\left(\frac{N}{B} \frac{\log_2(N/B)}{\log_2(M/B)}\right) = \Omega\!\left(\frac{N}{B}\log_{M/B}\frac{N}{B}\right). \quad \blacksquare$$

---

### Theorem 3 (Cache-Oblivious van Emde Boas Search & $k$-Funnelsort Optimality)
**Statement** (Frigo, Leiserson, Prokop, Ramachandran 1999 / 2012):
1. *(vEB Static BST Search)*: A root-to-leaf search in an $N$-node complete binary search tree laid out in recursive van Emde Boas order incurs $O(\log_B N)$ cache misses for **any** unknown block size $B \ge 2$.
2. *(Cache-Oblivious $k$-Funnelsort)*: Under the tall-cache assumption $M = \Omega(B^2)$, cache-oblivious Funnelsort sorts $N$ elements in $O(N \log_2 N)$ work and $O\!\big(\frac{N}{B}\log_{M/B}\frac{N}{B}\big)$ cache misses.

**Step-by-Step Proof**:
1. *vEB Tree Layout Proof*: The recursive vEB layout splits a tree of height $h = \log_2(N+1)$ at depth $\lceil h/2 \rceil$, recursion continuing through levels of heights $h, h/2, h/4, \dots, 1$. For any unknown block size $B$, let $h_B$ be the first recursive refinement height satisfying $\frac{1}{2}\log_2(B+1) < h_B \le \log_2(B+1)$. Every recursive subtree at this refinement level has $2^{h_B} - 1 \le B$ nodes, which sit in a **contiguous slice of memory of size $\le B$** and therefore span at most **2 cache blocks** of size $B$! A root-to-leaf path of length $\log_2 N$ passes through $\lceil (\log_2 N) / h_B \rceil$ such subtrees, incurring at most $2$ cache misses per subtree:
   $$Q_{\text{vEB}}(N) \le 2 \left\lceil \frac{\log_2 N}{\frac{1}{2}\log_2(B+1)} \right\rceil \le 4 \log_B N + 2 = O(\log_B N).$$
2. *Funnelsort & $k$-Merger Sketch*: A $k$-merger merges $k$ sorted streams of total length $k^3$ using recursive $\sqrt{k}$-mergers and internal buffers of total space $S(k) \le c k^2$. Let $k_M$ be the critical recursion scale where a $k_M$-merger and its active buffers fit completely inside $M/4$ cache words ($c k_M^2 \le M/4 \implies k_M = \Theta(\sqrt{M}) \ge \Omega(B)$ by tall-cache $M = \Omega(B^2)$). Once a $k_M$-merger is loaded into cache ($O(k_M^2 / B + k_M)$ initial misses), it streams $k_M^3$ elements with only $O(k_M^3 / B)$ sequential read/write misses ($O(1/B)$ amortized misses per element). Since a top-level $k$-merger tree of height $\log_2 k$ consists of $(\log_2 k) / (\log_2 k_M) = O(\log_M k)$ layers of $k_M$-mergers, merging $k^3 = n$ elements costs $O\big(\frac{n}{B}\log_M k + k\big) = O\big(\frac{n}{B}\log_M n\big)$ misses (using $k = n^{1/3} \le n/B$ when $n \ge M$). Plugging this into the Funnelsort recurrence $Q(n) = n^{1/3} Q(n^{2/3}) + O\big(\frac{n}{B}\log_M n\big)$ down to base case $n \le M$ ($Q(M) = O(M/B)$) Telescopes the geometric series $\sum_{j \ge 0} (2/3)^j = 3$ to $Q(N) = O\big(\frac{N}{B}\log_M \frac{N}{M} + \frac{N}{B}\big) = O\big(\frac{N}{B}\log_{M/B}\frac{N}{B}\big)$ (since $\log M = \Theta(\log(M/B))$ under $M = \Omega(B^2)$). $\blacksquare$

---

## Stage H — Complexity Derivations (Asymptotic & Non-Asymptotic)

| Problem / Data Structure | PRAM / Work-Span $(W, D)$ | External-Memory DAM (Knows $M, B$) | Cache-Oblivious Ideal Cache (Unknown $M, B$) |
| :--- | :--- | :--- | :--- |
| **Array Reduction / Prefix Scan** | $W = \Theta(N),\; D = \Theta(\log N)$ | $\Theta(N / B)$ I/Os | $\Theta(N / B)$ cache misses |
| **List Ranking ($N$-node linked list)** | $W = \Theta(N \log N)$ (Wyllie) or $\Theta(N)$ (Cole–Vishkin), $D = \Theta(\log N)$ | $\Theta\!\big(\frac{N}{B}\log_{M/B}\frac{N}{B}\big)$ I/Os | $\Theta\!\big(\frac{N}{B}\log_{M/B}\frac{N}{B}\big)$ misses |
| **Matrix Transpose ($m \times n$)** | $W = \Theta(mn),\; D = O(1)$ | $\Theta(mn / B)$ I/Os (tiled) | $\Theta(mn / B)$ misses (recursive bisection) |
| **Matrix Multiply ($n \times n$ standard)** | $W = \Theta(n^3),\; D = \Theta(\log n)$ | $\Theta\!\big(\frac{n^3}{B\sqrt{M}}\big)$ I/Os (blocked) | $\Theta\!\big(\frac{n^3}{B\sqrt{M}}\big)$ misses (8-way recursive) |
| **Comparison Sorting ($N$ items)** | $W = \Theta(N \log N),\; D = \Theta(\log N)$ | $\Theta\!\big(\frac{N}{B}\log_{M/B}\frac{N}{B}\big)$ ($k$-way merge) | $\Theta\!\big(\frac{N}{B}\log_{M/B}\frac{N}{B}\big)$ (Funnelsort, $M=\Omega(B^2)$) |
| **Static Dictionary Search** | $W = \Theta(\log N),\; D = \Theta(\log N)$ | $\Theta(\log_B N)$ ($B$-tree) | $\Theta(\log_B N)$ (vEB static BST) |

### Concrete Non-Asymptotic Memory-Hierarchy Comparison
Suppose we sort $N = 10^9$ 64-bit records ($8\,\text{GB}$) using internal memory $M = 2^{27}$ records ($1\,\text{GB}$) and SSD block size $B = 2^{12}$ records ($32\,\text{KB}$):
- **Standard In-Memory Quicksort / Binary Merge Sort on Virtual Memory**: Treated as random/binary-pass accesses across $\log_2(10^9) \approx 30$ passes, incurring up to $\sim 30 \times 2 \frac{N}{B} \approx 1.5 \times 10^7$ block I/Os.
- **Aggarwal–Vitter $k$-Way External Merge Sort**: With fan-in $k = M/B - 1 = 32{,}767$, $\lceil \log_{32767}(N/M) \rceil = \lceil \log_{32767}(8) \rceil = 1$ merge pass! Total I/Os = $4 \frac{N}{B} \approx 9.76 \times 10^5$ block transfers (**$15\times$ fewer disk transfers**).

---

## Stage I — Counterexamples, Tightness & Structural Failure Cases

1. **Hillis–Steele Naive Parallel Scan Work Blowup ($W = \Theta(n \log n)$)**: Adding `A[i] += A[i - 2^d]` across all $i \ge 2^d$ for $d = 0 \dots \log_2 n - 1$ achieves span $D = \log_2 n$ (half of Blelloch's $2\log_2 n$), but performs $W = n \log_2 n$ additions! On $P \ll n$ cores, Brent's Theorem gives $T_P = \Theta(\frac{n \log n}{P} + \log n)$, making Hillis–Steele slower than a **single sequential processor** whenever $P < \log_2 n$!
2. **Naive Row-Major / Column-Major Matrix Transpose Thrashing ($\Theta(n^2)$ Cache Misses)**: Transposing an $n \times n$ matrix via `dst[c * n + r] = src[r * n + c]` when $n > M / B$ (so cache cannot hold one cache line per row of `dst`) evicts `dst[c * n + r]`'s cache line before row $r + 1$ accesses `dst[c * n + (r + 1)]`! Every single write to `dst` misses cache, inflating cache misses from optimal $\Theta(n^2 / B)$ to $\Theta(n^2)$ (a factor-$B$ slowdown verified directly in `parallel_and_cache_oblivious.py`).
3. **Failure of Cache-Oblivious Sorting Without the Tall-Cache Assumption ($M = O(B)$)**: Brodal and Fagerberg (2003) proved that if $M = O(B)$ (a "flat cache" holding only $O(1)$ cache lines), **no cache-oblivious comparison sort** can achieve $O(\frac{N}{B}\log_{M/B}\frac{N}{B})$ across all $(M, B)$ simultaneously—establishing that the tall-cache assumption $M = \Omega(B^2)$ (or $M = \Omega(B^{1+\varepsilon})$) is mathematically necessary for Funnelsort!
4. **CRCW Write Conflicts & Contention Serialization**: On realistic multi-core memory controllers, simultaneous writes to the same cache line (`Common/Priority CRCW`) serialize in the coherence protocol ($\Theta(P)$ latency stall), explaining why practical algorithms favor EREW/CREW tree reductions and Blelloch scans.

---

## Stage J — Companion Pure Python Implementation Walkthrough

The verified pure-Python standard-library module [`parallel_and_cache_oblivious.py`](./parallel_and_cache_oblivious.py) implements every model and algorithm with exact operation and I/O counters:

- **Section 1 — Work-Span DAG & Brent Simulator (`TaskNode`, `WorkSpanDAG`, `simulate_brent_schedule`, `build_parallel_reduction_dag`)**:
  - `.compute_work_and_span()` computes $W$, $D$, and critical-path finish times via topological DP.
  - `simulate_brent_schedule(dag, P)` expands variable-cost tasks into a unit-cost DAG, simulates both Brent's level-synchronous schedule and work-conserving greedy list scheduling, and asserts $\max(\lceil W/P \rceil, D) \le T_P \le \lfloor(W-D)/P\rfloor + D$.
- **Section 2 — Blelloch Scan & Wyllie List Ranking (`blelloch_exclusive_scan`, `blelloch_inclusive_scan`, `parallel_list_ranking`)**:
  - Executes up-sweep and down-sweep in-place on power-of-two padded buffers, tracking exact `work_ops` and `span_steps`, and ranks arbitrary pointer-linked lists via synchronous pointer doubling.
- **Section 3 — External-Memory DAM (`ExternalMemoryBlockManager`, `external_merge_sort`, `ExternalBTree`)**:
  - `external_merge_sort(data, M, B)` forms $N/M$ runs in Pass 0 and merges up to $k = \lfloor M/B \rfloor - 1$ runs per pass using $k$ single-block input buffers and $1$ single-block output buffer.
  - `ExternalBTree(min_degree=t, cache_pages=C)` implements proactive top-down node splitting on a disk-page LRU cache, verifying that point searches incur at most `btree.height()` page reads.
- **Section 4 — Cache-Oblivious Ideal-Cache Simulator (`IdealCacheSimulator`, `naive_transpose`, `cache_oblivious_transpose`, `build_bfs_layout`, `build_veb_layout`, `search_static_bst`, `cache_oblivious_funnelsort`)**:
  - `IdealCacheSimulator(M, B)` tracks exact cache-line hits and misses (`addr // B`) under LRU eviction.
  - `cache_oblivious_transpose`, `build_veb_layout`, and `cache_oblivious_funnelsort` **never receive $M$ or $B$ as arguments**, yet empirically beat `naive_transpose` and `build_bfs_layout` by huge cache-miss margins inside `IdealCacheSimulator`.

---

## Stage K — Industrial & Scientific Grounding

- **Documented Production Systems**:
  - *GPU Parallel Primitives (`NVIDIA CUB`, `Thrust`, `OneAPI DPL`)*: `cub::DeviceScan::ExclusiveSum` implements decoupled look-back / Blelloch prefix scans at $>90\%$ of peak HBM memory bandwidth, serving as the core building block for GPU radix sort, ray-tracing BVH construction, and sparse matrix compaction.
  - *Work-Stealing Task Runtimes (`OpenMP`, `Intel oneTBB`, `OpenCilk`, `Rayon` in Rust)*: Blumofe–Leiserson randomized work-stealing schedulers execute fork-join DAGs in expected time $T_P = W/P + O(D)$, realizing Brent's Theorem dynamically with $O(P D)$ stack space.
  - *Database Storage Engines (`PostgreSQL`, `InnoDB/MySQL`, `RocksDB`, `SQLite`, `DuckDB`)*: $B^+$-trees (`24.2`) index petabytes of relational tables with $O(\log_B N) \approx 3\text{--}4$ page reads per lookup, while vectorized out-of-core execution engines (`DuckDB`, `ClickHouse`) use external $k$-way merge sort and cache-oblivious radix/hash partitioning.
  - *FFTW & BLAS Libraries (`FFTW3`, `BLIS`, `GotoBLAS`)*: Frigo and Johnson created the cache-oblivious paradigm while engineering **FFTW** (Fastest Fourier Transform in the West), using recursive Cooley–Tukey radix splits to fit unknown CPU cache hierarchies automatically.
- **Relevant Engineering Roles & Required Skills**: GPU Kernel / CUDA Architect, Database Storage Engine Engineer, High-Performance Runtime Developer; core skills include work-span bottleneck analysis, cache-line alignment, SIMD/warp prefix primitives, and external-memory buffer management.
- **Reproducible Portfolio Project**: Implement a cache-oblivious vEB static index and a Blelloch-compacted parallel radix sort in Python/C++, measuring L1/L2/LLC hardware cache misses (`perf stat -e cache-misses`) against standard `std::map` and BFS array layouts.

---

## Stage L — Cross-Multiverse Connections & Interdisciplinary Boundaries (R3(F))

1. **Why It Belongs**: Diverges from the sequential Word RAM model (`00.4`, `01.01`) when computation spans $P$ parallel processors or traverses an $(M, B)$ two-level memory hierarchy—making Work-Span $(W, D)$ scheduling, I/O block transfer complexity, and parameter-free cache-oblivious data layouts the primary algorithmic bottlenecks.
2. **What Is Genuinely Algorithmic**: Brent's Work-Span scheduling theorem ($T_P \le \lfloor(W-D)/P\rfloor + D$), Blelloch work-efficient $O(n)$-work / $O(\log n)$-span up-sweep/down-sweep prefix scans vs. Hillis–Steele's $O(n \log n)$ work blowup, PRAM symmetry-breaking / parallel derandomization (`Ghaffari–Grunau–Rozhoň`), Aggarwal–Vitter external-memory sorting lower bound $\Omega(\frac{N}{B}\log_{M/B}\frac{N}{B})$, $B$-trees, van Emde Boas recursive tree layouts ($O(\log_B N)$ without knowing $B$), and tall-cache Funnelsort / cache-oblivious matrix transpose.
3. **Required Mathematical Foundations**: Recurrence relations and Master Theorem (`00.1`, `01.01`), comparison sorting permutation trees (`00.4`), balanced search trees (`00.2`), and randomized concentration bounds (`01.09`).
4. **Topics Belonging to a Separate Discipline**: CPU RTL cache-coherency protocols (MESI/MOESI), DRAM/NVMe hardware controllers, SIMD vector intrinsics, OS kernel thread schedulers, and CUDA warp-occupancy micro-tuning belong to Computer Architecture and Systems Engineering rather than TDA.
5. **Cross-Branch Knowledge Transfer**:
   - *Prerequisites & Core TDA (`00-elementary`, `01-dyc`, `01-rand`)*: Generalizes comparison sorting lower bounds ([`00-prerequisites/elementary-algorithms`](../../../00-prerequisites/elementary-algorithms/README.md)) and divide-and-conquer recurrences ([`01-core-tda/divide-and-conquer`](../../../01-core-tda/divide-and-conquer/README.md)) to $(M, B)$ and $(W, D)$ models.
   - *Stage 03 Sister Branches*: Branch 16 ([`16-database-theory-and-worst-case-optimal-joins`](../16-database-theory-and-worst-case-optimal-joins/README.md)) relies on external $B$-trees and external joins (`24.2`); Branch 21 ([`21-information-retrieval-and-vector-search`](../21-information-retrieval-and-vector-search/README.md)) co-locates SSD pages in `DiskANN/Vamana` (`24.2`); Branch 23 ([`23-scientific-computing-and-pde-solvers`](../23-scientific-computing-and-pde-solvers/README.md)) uses parallel prefix scans for Morton Z-order FMM octrees (`24.1`); Branch 27 ([`27-distributed-and-parallel-graph-algorithms`](../27-distributed-and-parallel-graph-algorithms/README.md)) contrasts shared-memory PRAM Work-Span (`24.1`) with sublinear-memory distributed `MPC` and `LOCAL`/`CONGEST` models.
   - *Stage 04 Research Frontier*: Connects directly to [`04-research-frontier/modern-data-structures-and-online-optimization`](../../../04-research-frontier/research-areas/modern-data-structures-and-online-optimization.md) and **Dossier 11** (Dynamic Optimality Conjecture).
6. **What a Student Should Learn**: Prove Brent's Theorem and Aggarwal–Vitter's I/O lower bound, trace Blelloch's scan and van Emde Boas recursive height splitting, explain why Funnelsort requires the tall-cache assumption $M = \Omega(B^2)$, and verify algorithms in [`parallel_and_cache_oblivious.py`](./parallel_and_cache_oblivious.py).

---

## Stages M & N — Level 5 Doctoral Preparation & Level 6 Frontier Challenges

- **Level 5 Doctoral Seminar Track** (see [`phd-pathways/README.md`](../../../04-research-frontier/phd-pathways/README.md)):
  1. Prove the **Blumofe–Leiserson (1999) Randomized Work-Stealing Theorem**: any multithreaded fork-join computation with work $W$ and span $D$ executes on $P$ processors in expected time $W/P + O(D)$ and high-probability time $W/P + O(D + \log(1/\delta))$ using at most $P \cdot S_1$ stack space.
  2. Derive the **Brodal–Fagerberg (2003) $B^\varepsilon$-Tree / Buffered Repository Tree** trade-off curve: in the $(N, M, B)$ model, any dictionary achieving $O\big(\frac{1}{\varepsilon B^{1-\varepsilon}}\log_B N\big)$ amortized insertion I/Os must incur $\Omega\big(\frac{1}{\varepsilon}\log_B N\big)$ point-query I/Os.
  3. Replicate **Ghaffari, Grunau, and Rozhoň (FOCS 2023 / STOC 2024)** work-efficient parallel derandomization of pairwise-independent hitting sets and maximal independent sets.
- **Level 6 Frontier Open Questions**:
  - *Work-Efficient Polylogarithmic-Span Deterministic Exact Shortest Paths & Maximum Flow*: While Fineman (STOC 2024) and Rozhoň et al. advanced parallel shortest paths, closing the gap to a work-efficient $\tilde{O}(m)$-work, $\operatorname{polylog}(n)$-span deterministic parallel algorithm for directed single-source shortest paths (SSSP) and maximum flow remains a flagship open problem in parallel algorithms.
  - *Cache-Oblivious Dynamic Graph & High-Dimensional Vector Indices*: Designing cache-oblivious dynamic data structures with worst-case (non-amortized) $O(\log_B N)$ updates and sublinear query bounds under asymmetric read/write NVM wear constraints.

---

## Stage O — Authoritative Verified Bibliography

1. **Bayer, R., & McCreight, E. M. (1972)**. *Organization and Maintenance of Large Ordered Indexes*. Acta Informatica, 1(3):173–189. DOI: `10.1007/BF00288683`.
2. **Brent, R. P. (1974)**. *The Parallel Evaluation of General Arithmetic Expressions*. Journal of the ACM, 21(2):201–206. DOI: `10.1145/321812.321815`.
3. **Aggarwal, A., & Vitter, J. S. (1988)**. *The Input/Output Complexity of Sorting and Related Problems*. Communications of the ACM, 31(9):1116–1127. DOI: `10.1145/48529.48535`.
4. **Blelloch, G. E. (1990)**. *Prefix Sums and Their Applications*. Technical Report CMU-CS-90-190, School of Computer Science, Carnegie Mellon University (reprinted in J. H. Reif, *Synthesis of Parallel Algorithms*, Morgan Kaufmann, 1993).
5. **JáJá, J. (1992)**. *An Introduction to Parallel Algorithms*. Addison-Wesley. ISBN: `978-0201548563`.
6. **Frigo, M., Leiserson, C. E., Prokop, H., & Ramachandran, S. (2012 / FOCS 1999)**. *Cache-Oblivious Algorithms*. ACM Transactions on Algorithms, 8(1):Article 4 (1–22); prelim. FOCS 1999, pp. 285–297. DOI: `10.1145/2071379.2071383` (`10.1109/SFFCS.1999.814600`).
7. **Ghaffari, M., Grunau, C., & Rozhoň, V. (2023 / 2024)**. *Work-Efficient Parallel Derandomization I & II: Optimal Concentrations via Bootstrapping*. FOCS 2023 (pp. 1889–1917) & STOC 2024 (pp. 1651–1662). DOI: `10.1109/FOCS57990.2023.00115` | DOI: `10.1145/3618260.3649723`.

---

## Stage P — Mastery Verification Checklist

- [ ] Can prove Brent's Scheduling Theorem $T_P \le \lfloor(W - D)/P\rfloor + D$ for both level-synchronous and work-conserving greedy list schedules (Theorem 1).
- [ ] Can trace Blelloch's up-sweep and down-sweep exclusive prefix scan by hand, proving $W = 2(n-1)$ and $D = 2\log_2 n$, and contrast it against Hillis–Steele's $O(n \log n)$ work blowup.
- [ ] Can prove the Aggarwal–Vitter external sorting lower bound $\Omega(\frac{N}{B}\log_{M/B}\frac{N}{B})$ via permutation decision-tree fanout $(B!)^{N/B}\binom{M}{B}^t \ge N!$ (Theorem 2).
- [ ] Can explain how van Emde Boas tree layouts achieve $O(\log_B N)$ cache misses without knowing $B$ by choosing the recursive splitting level $h_B \in (\frac{1}{2}\log_2 B, \log_2 B]$ (Theorem 3).
- [ ] Can derive the cache-oblivious matrix transpose and Funnelsort recurrences and explain why the tall-cache assumption $M = \Omega(B^2)$ is required for Funnelsort.
- [ ] Completed all 15 graded exercises in [`problems.md`](./exercises/problems.md) and verified [`parallel_and_cache_oblivious.py`](./parallel_and_cache_oblivious.py).
