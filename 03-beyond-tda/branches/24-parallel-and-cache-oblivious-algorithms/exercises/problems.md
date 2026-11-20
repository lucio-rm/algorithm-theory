# Parallel, External-Memory & Cache-Oblivious Algorithms — Standardized Exercise Set (`problems.md`)

**Branch**: [`03-beyond-tda/branches/24-parallel-and-cache-oblivious-algorithms`](../README.md)  
**Companion Implementation**: [`../parallel_and_cache_oblivious.py`](../parallel_and_cache_oblivious.py)  
**Distribution**: 15 graded exercises across Levels 0–6 (`Level 0`: 1, `Level 1`: 1, `Level 2`: 4, `Level 3`: 2, `Level 4`: 3, `Level 5`: 2, `Level 6`: 2).  
**Instructions**: Attempt each problem independently before consulting [`hints.md`](./hints.md) and [`solutions.md`](./solutions.md).

---

## Level 0 — Foundational Comprehension & Trace (1 Problem)

### Problem 1: Work-Span DAG Metrics & Brent's Scheduling Theorem Trace <a id="problem-1"></a>
- **Difficulty**: `Level 0`
- **Sub-Branch**: [24.1 PRAM, Work-Span & Brent's Theorem](../01-pram-work-span-and-brent-theorem/README.md)
- **Problem Focus**: Compute total Work $W$, critical-path Span $D$, parallelism $W/D$, and Brent's tight schedule bounds on an explicit multi-task computation DAG.
- **Statement**:
  Consider a 6-task computation DAG with task costs:
  - $T_1$ (cost $2$, deps $\emptyset$), $T_2$ (cost $4$, deps $\emptyset$)
  - $T_3$ (cost $3$, dep $T_1$), $T_4$ (cost $2$, deps $T_1, T_2$), $T_5$ (cost $5$, dep $T_2$)
  - $T_6$ (cost $2$, deps $T_3, T_4, T_5$).
  1. Compute the earliest completion time $\text{finish}(T_i)$ of every task $T_1, \dots, T_6$, total Work $W = T_1$, critical-path Span $D = T_\infty$, and parallelism $\bar{P} = W / D$.
  2. For $P = 2$ and $P = 3$ processors, evaluate the lower bound $\max(\lceil W/P \rceil, D)$ and Brent's tight upper bound $\lfloor (W - D)/P \rfloor + D$.
  3. Build this DAG in Python using `WorkSpanDAG` and `simulate_brent_schedule` and verify that both level-synchronous and greedy list schedules satisfy Brent's inequalities.
- **Links**: [Hint 1](./hints.md#hint-1) | [Solution 1](./solutions.md#solution-1)

---

## Level 1 — Direct Algorithmic Tracing & Baseline Implementation (1 Problem)

### Problem 2: Blelloch Up-Sweep & Down-Sweep Exclusive Prefix Scan Trace <a id="problem-2"></a>
- **Difficulty**: `Level 1`
- **Sub-Branch**: [24.1 PRAM, Work-Span & Brent's Theorem](../01-pram-work-span-and-brent-theorem/README.md)
- **Problem Focus**: Trace every tree level of Blelloch's work-efficient exclusive prefix scan by hand on an 8-element array and prove $W = 2(n-1)$ and $D = 2\log_2 n$.
- **Statement**:
  Given the input array $A = [2, 5, 1, 4, 3, 6, 0, 7]$ of length $n = 8 = 2^3$:
  1. Write down the exact array state after each of the $3$ up-sweep levels ($d = 0, 1, 2$), after clearing the root $A[7] \leftarrow 0$, and after each of the $3$ down-sweep levels ($d = 2, 1, 0$).
  2. Prove that for $n = 2^L$, Blelloch's exclusive scan executes exactly $2(n - 1)$ binary operations across $2 L = 2\log_2 n$ parallel steps.
  3. Explain how to obtain the **inclusive** prefix scan from the exclusive scan in $+1$ parallel step and $+n$ work operations, and verify both scans using `blelloch_exclusive_scan` and `blelloch_inclusive_scan`.
- **Links**: [Hint 2](./hints.md#hint-2) | [Solution 2](./solutions.md#solution-2)

---

## Level 2 — Core Algorithmic Design & Intermediate Proofs (4 Problems)

### Problem 3: Work-Inefficiency of Hillis–Steele Scan vs. Blelloch Scan under Brent's Theorem <a id="problem-3"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [24.1 PRAM, Work-Span & Brent's Theorem](../01-pram-work-span-and-brent-theorem/README.md)
- **Problem Focus**: Prove why the naive Hillis–Steele $O(\log n)$-depth parallel scan performs $\Theta(n \log n)$ work and becomes strictly slower than a $1$-processor sequential loop when $P < \log_2 n$.
- **Statement**:
  The Hillis–Steele inclusive scan executes $L = \lceil \log_2 n \rceil$ rounds; in round $d \in \{0, \dots, L-1\}$, every index $i \in [2^d, n-1]$ sets $A^{(d+1)}[i] = A^{(d)}[i - 2^d] + A^{(d)}[i]$.
  1. Derive the exact work $W_{\text{HS}}(n) = \sum_{d=0}^{L-1} (n - 2^d) = n \log_2 n - (n - 1) = \Theta(n \log n)$ for $n = 2^L$.
  2. Compare the $P$-processor runtime $T_P$ of Hillis–Steele vs. Blelloch scan under Brent's Theorem when $n = 2^{20}$ and $P = 8$ cores. Show that Hillis–Steele performs more per-processor work than a single sequential CPU ($W_{\text{HS}} / P > n$).
  3. Implement Hillis–Steele in Python with an explicit operation counter and compare its operation count against `blelloch_inclusive_scan` for $n = 256$.
- **Links**: [Hint 3](./hints.md#hint-3) | [Solution 3](./solutions.md#solution-3)

---

### Problem 4: Parallel Stream Compaction & Quicksort Partitioning via Exclusive Prefix Scan <a id="problem-4"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [24.1 PRAM, Work-Span & Brent's Theorem](../01-pram-work-span-and-brent-theorem/README.md)
- **Problem Focus**: Design a lock-free $O(n)$-work, $O(\log n)$-span parallel filter (`stream_compact`) using Blelloch exclusive scan.
- **Statement**:
  Given an array $A[0 \dots n-1]$ and a boolean predicate $f: X \to \{0, 1\}$, we want to produce a dense output array $B$ containing only the elements $A[i]$ with $f(A[i]) = 1$ in their original relative order, without any atomic lock contention.
  1. Design a 3-step parallel algorithm using `blelloch_exclusive_scan` on the flag array $F[i] = f(A[i])$.
  2. Prove that for every $i$ with $F[i] = 1$, the exclusive prefix sum $S[i] = \sum_{j=0}^{i-1} F[j]$ is a distinct target index in $[0, K-1]$ (where $K = \sum_{j=0}^{n-1} F[j]$), so the scatter write `B[S[i]] = A[i]` is completely conflict-free on an EREW PRAM!
  3. Derive the work $W(n) = O(n)$ and span $D(n) = O(\log n)$, and implement parallel stream compaction in Python using `blelloch_exclusive_scan`.
- **Links**: [Hint 4](./hints.md#hint-4) | [Solution 4](./solutions.md#solution-4)

---

### Problem 5: Wyllie's Pointer Jumping List Ranking Invariant & Work-Span Analysis <a id="problem-5"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [24.1 PRAM, Work-Span & Brent's Theorem](../01-pram-work-span-and-brent-theorem/README.md)
- **Problem Focus**: Prove the inductive pointer-doubling invariant of Wyllie's list-ranking algorithm and verify why synchronous double-buffering is mandatory.
- **Statement**:
  Let a singly linked list of $n$ nodes be represented by a successor array $\text{succ}[0 \dots n-1]$ where the unique tail $v_{\text{tail}}$ has $\text{succ}[v_{\text{tail}}] = -1$. Initialize $\text{dist}^{(0)}[i] = 0$ if $\text{succ}[i] = -1$ else $1$.
  1. Prove by induction on round $t \ge 0$ that after $t$ synchronous pointer-jumping steps, any node at true hop distance $k$ from $v_{\text{tail}}$ satisfies:
     - $\text{succ}^{(t)}[i] = -1$ and $\text{dist}^{(t)}[i] = k$ if $k \le 2^t$;
     - $\text{succ}^{(t)}[i]$ is the ancestor $2^t$ hops ahead of $i$ and $\text{dist}^{(t)}[i] = 2^t$ if $k > 2^t$.
  2. Deduce that Wyllie's algorithm terminates in exactly $\lceil \log_2 n \rceil$ rounds with span $D = \Theta(\log n)$ and work $W = \Theta(n \log n)$ on a CREW PRAM.
  3. Verify `parallel_list_ranking` in Python on a 17-node scrambled linked list and confirm $\text{rounds} == \lceil \log_2 17 \rceil = 5$.
- **Links**: [Hint 5](./hints.md#hint-5) | [Solution 5](./solutions.md#solution-5)

---

### Problem 6: Aggarwal–Vitter External Merge Sort Pass & I/O Calculation <a id="problem-6"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [24.2 External-Memory I/O Model & B-Trees](../02-external-memory-io-model-and-btrees/README.md)
- **Problem Focus**: Compute exact run counts, merge fan-in $k = \lfloor M/B \rfloor - 1$, merge pass counts, and block read/write totals in the $(N, M, B)$ DAM model.
- **Statement**:
  Suppose we sort $N = 1024$ items in the External-Memory DAM model with internal memory capacity $M = 64$ items and block size $B = 16$ items.
  1. Compute the number of blocks $n = N/B$, the internal memory capacity in blocks $m = M/B$, the number of sorted runs of size $M$ formed in Pass 0, and the merge fan-in $k = m - 1$.
  2. Calculate the exact number of merge passes $\lceil \log_k(N/M) \rceil$ and the total block I/Os (reads + writes) required by `external_merge_sort`.
  3. Contrast this against a naive 2-way external merge sort that ignores the remaining $m - 3$ RAM blocks, and verify the exact I/O count in Python using `external_merge_sort(data, M=64, B=16)`.
- **Links**: [Hint 6](./hints.md#hint-6) | [Solution 6](./solutions.md#solution-6)

---

## Level 3 — Intermediate Synthesis & Structural Analysis (2 Problems)

### Problem 7: Proactive Top-Down $B$-Tree Node Splitting & $\Theta(\log_B N)$ Height Bound <a id="problem-7"></a>
- **Difficulty**: `Level 3`
- **Sub-Branch**: [24.2 External-Memory I/O Model & B-Trees](../02-external-memory-io-model-and-btrees/README.md)
- **Problem Focus**: Prove the worst-case height bound $h \le 1 + \log_t\big(\frac{N+1}{2}\big)$ of a $B$-tree of minimum degree $t$ and prove the single-pass downward invariant of proactive splitting.
- **Statement**:
  In a $B$-tree of minimum degree $t \ge 2$, every node holds at most $2t - 1$ keys ($2t$ children) and every non-root node holds at least $t - 1$ keys ($t$ children).
  1. Prove that an $N$-key $B$-tree of height $h$ (root at level $1$, leaves at level $h$) contains at least $2 t^{h-1} - 1$ keys, establishing $h \le 1 + \log_t\!\big(\frac{N+1}{2}\big) = O(\log_B N)$.
  2. Prove that proactive top-down splitting (splitting every encountered full node with $2t - 1$ keys on the way down) guarantees that whenever a child is split, its parent has at most $2t - 2$ keys and can absorb the promoted median key without cascading upward.
  3. Insert $N = 500$ keys into `ExternalBTree(min_degree=5, cache_pages=1)` in Python, verify the theoretical height bound $h \le 1 + \log_5(250.5) \le 4$, and check that every point search and range query obeys the $O(\log_B N + K/B)$ I/O bound.
- **Links**: [Hint 7](./hints.md#hint-7) | [Solution 7](./solutions.md#solution-7)

---

### Problem 8: Greedy List-Scheduling Proof of Brent's Theorem ($\lfloor(W-D)/P\rfloor + D$) <a id="problem-8"></a>
- **Difficulty**: `Level 3`
- **Sub-Branch**: [24.1 PRAM, Work-Span & Brent's Theorem](../01-pram-work-span-and-brent-theorem/README.md)
- **Problem Focus**: Prove that **any** work-conserving greedy schedule on a unit-task DAG achieves $T_P \le \lfloor(W - D)/P\rfloor + D$ by classifying time steps into complete and incomplete steps.
- **Statement**:
  Let $G = (V, E)$ be a unit-task DAG with $|V| = W$ and critical-path height $D$. A schedule on $P$ processors is **greedy (work-conserving)** if at every time step $t$, whenever $r_t$ tasks are ready (all predecessors completed), $\min(P, r_t)$ tasks are executed.
  1. Partition the $T$ steps of a greedy execution into $n_{\text{comp}}$ **complete steps** ($P$ tasks executed) and $n_{\text{inc}}$ **incomplete steps** ($1 \le r_t \le P - 1$ tasks executed). Prove that on every incomplete step, the maximum remaining critical-path length among unexecuted tasks strictly decreases by $1$.
  2. Deduce that $n_{\text{inc}} \le D$ and $W \ge P \cdot n_{\text{comp}} + n_{\text{inc}}$ (more tightly, summing across levels where the critical path shrinks shows $W - D \ge P \cdot n_{\text{comp}}$), proving $T = n_{\text{comp}} + n_{\text{inc}} \le \lfloor(W - D)/P\rfloor + D$.
  3. Test 20 random precedence DAGs in Python across $P \in \{2, 4, 8\}$ using `simulate_brent_schedule` and verify that `greedy_steps <= brent_bound_tight` holds on 100% of instances.
- **Links**: [Hint 8](./hints.md#hint-8) | [Solution 8](./solutions.md#solution-8)

---

## Level 4 — Advanced Reductions, Approximation & Amortized Analysis (3 Problems)

### Problem 9: Information-Theoretic Proof of the Aggarwal–Vitter External Sorting Lower Bound <a id="problem-9"></a>
- **Difficulty**: `Level 4`
- **Sub-Branch**: [24.2 External-Memory I/O Model & B-Trees](../02-external-memory-io-model-and-btrees/README.md)
- **Problem Focus**: Prove from first principles that comparison sorting $N$ items in the $(N, M, B)$ DAM model requires $\Omega\!\big(\frac{N}{B}\log_{M/B}\frac{N}{B}\big)$ I/Os.
- **Statement**:
  1. In the $(N, M, B)$ DAM decision tree, explain why reading a block of $B$ items that has already been internally sorted into a memory holding $M - B$ sorted items can branch at most $\binom{M}{B}$ ways, while the first read of each of the $N/B$ initially unsorted input blocks can branch at most $B! \binom{M}{B}$ ways.
  2. Starting from $(B!)^{N/B} \binom{M}{B}^t \ge N!$, apply Stirling's bounds $\ln(N!) \ge N\ln N - N$ and $\binom{M}{B} \le \big(\frac{eM}{B}\big)^B$ to derive $t = \Omega\!\big(\frac{N}{B}\log_{M/B}\frac{N}{B}\big)$.
  3. Write a Python verification routine that evaluates both the information-theoretic lower bound $\frac{\log_2(N!) - (N/B)\log_2(B!)}{\log_2\binom{M}{B}}$ and the actual I/Os of `external_merge_sort` across several $(N, M, B)$ configurations, confirming that `external_merge_sort` always lies within a small constant factor of the information-theoretic floor.
- **Links**: [Hint 9](./hints.md#hint-9) | [Solution 9](./solutions.md#solution-9)

---

### Problem 10: Cache-Oblivious Recursive Matrix Transpose vs. Naive Stride Thrashing <a id="problem-10"></a>
- **Difficulty**: `Level 4`
- **Sub-Branch**: [24.3 Cache-Oblivious Algorithms & vEB Layouts](../03-cache-oblivious-algorithms-and-veb-layouts/README.md)
- **Problem Focus**: Prove the $\Theta(mn / B)$ cache-miss bound of recursive cache-oblivious matrix transposition and quantify the $\Theta(B)$ thrashing gap against naive transposition when $\min(m, n) > M / B$.
- **Statement**:
  1. Prove that when transposing an $n \times n$ matrix in row-major order into an $n \times n$ destination matrix on an LRU cache of size $M$ and line size $B$ with $n > M / B$, every single write `dst[c * n + r]` incurs a cache miss, yielding $\ge n^2 + n^2 / B$ total misses.
  2. Prove that `cache_oblivious_transpose` (which recursively bisects the longer side until $\le 2$) automatically stops incurring internal evictions once recursion reaches a sub-tile of side $s \in (\frac{1}{4}\min(B, M/(4B)), \frac{1}{2}\min(B, M/(4B))]$ (or $s = \Theta(B)$ under $M \ge 4B^2$), achieving $O(mn / B)$ total cache misses without knowing $M$ or $B$.
  3. Run both `naive_transpose` and `cache_oblivious_transpose` inside `IdealCacheSimulator(M=128, B=8)` ($M/B = 16$) on both $n = 48$ (unaligned across $B = 8$ boundaries: verify `naive == 2592` vs. `co == 1108`, breaking down the $576$ cold misses and $532$ unaligned boundary reloads) and $n = 64$ (aligned: verify `naive == 4608` vs. `co == 1024 = 2 n^2 / B`, achieving the exact cold-miss lower bound with a $4.5\times$ reduction), and confirm the asymptotic $O(n^2/B)$ vs. $\Omega(n^2)$ separation at $n = 128$.
- **Links**: [Hint 10](./hints.md#hint-10) | [Solution 10](./solutions.md#solution-10)

---

### Problem 11: van Emde Boas (vEB) Recursive Static BST Layout & $\Theta(\log_B N)$ Search Misses <a id="problem-11"></a>
- **Difficulty**: `Level 4`
- **Sub-Branch**: [24.3 Cache-Oblivious Algorithms & vEB Layouts](../03-cache-oblivious-algorithms-and-veb-layouts/README.md)
- **Problem Focus**: Prove the $O(\log_B N)$ cache-miss bound of van Emde Boas static BST layouts for unknown block size $B$ and contrast against the $\Theta(\log_2 N - \log_2 B)$ failure of BFS layouts.
- **Statement**:
  Let $T$ be a complete binary search tree of height $h = \log_2(N + 1)$.
  1. Prove that in a BFS level-order array layout, the children of node $u$ at array index $i$ sit at $2i + 1$ and $2i + 2$, so once $i \ge B$, every single step down the tree jumps by $\ge B$ memory locations and incurs $1$ cache miss, giving $\Theta(\log_2 N - \log_2 B)$ misses per search.
  2. In the vEB layout, the tree of height $h$ is recursively split at depth $\lceil h/2 \rceil$ into a top tree of height $\lceil h/2 \rceil$ and bottom trees of height $\lfloor h/2 \rfloor$, stored contiguously. Prove that at the unique recursion scale where subtree height $h_B \in (\frac{1}{2}\log_2(B+1), \log_2(B+1)]$, every subtree contains $\le B$ nodes, occupies at most $2$ cache blocks, and is traversed in $h_B$ steps—bounding total root-to-leaf cache misses by $\le 4 \log_B N + 2$.
  3. Benchmark `build_veb_layout` vs. `build_bfs_layout` on an $N = 511$ ($h = 9$) complete BST inside `IdealCacheSimulator(M=72, B=12)` over all $511$ keys and verify that vEB reduces average cache misses per query.
- **Links**: [Hint 11](./hints.md#hint-11) | [Solution 11](./solutions.md#solution-11)

---

## Level 5 — Doctoral-Level Research Preparation (2 Problems)

### Problem 12: Cole–Vishkin Symmetry Breaking & Deterministic $O(n)$-Work Parallel List Ranking <a id="problem-12"></a>
- **Difficulty**: `Level 5`
- **Sub-Branch**: [24.1 PRAM, Work-Span & Brent's Theorem](../01-pram-work-span-and-brent-theorem/README.md)
- **Problem Focus**: Overcome Wyllie's $\Theta(n \log n)$ work barrier by using deterministic coin tossing / independent-set ruling sets to contract a linked list by a constant fraction in $O(n)$ work before running Wyllie on $O(n / \log n)$ survivors.
- **Statement**:
  Wyllie's pointer jumping performs $\Theta(n \log n)$ work because all $n$ nodes jump in every round. To achieve optimal $W = O(n)$ work:
  1. Suppose we find an **independent set** $I \subseteq V$ of non-adjacent list nodes ($u \in I \implies \text{succ}[u] \notin I$) of size $|I| \ge c n$ ($c > 0$). Show that splicing out every node $v \in I$ simultaneously (its predecessor $u$ sets $\text{dist}[u] \leftarrow \text{dist}[u] + \text{dist}[v]$ and $\text{succ}[u] \leftarrow \text{succ}[v]$) is completely conflict-free, preserves exact distances to the tail, and shrinks the list to $\le (1 - c)n$ nodes in $O(n)$ work!
  2. Explain how $O(\log \log n)$ rounds of independent-set removal + stream compaction reduce the number of active nodes to $n' \le n / \log_2 n$, after which running Wyllie's $O(n' \log n')$ pointer jumping finishes in $O(n)$ work, and how the spliced-out nodes reconstruct their ranks in reverse order.
  3. Implement the independent-set list-contraction + Wyllie hybrid in Python and verify that it computes exact list ranks on a 64-node linked list while doing fewer pointer-jump operations than pure Wyllie.
- **Links**: [Hint 12](./hints.md#hint-12) | [Solution 12](./solutions.md#solution-12)

---

### Problem 13: Cache-Oblivious $k$-Funnelsort & the Tall-Cache Requirement $M = \Omega(B^2)$ <a id="problem-13"></a>
- **Difficulty**: `Level 5`
- **Sub-Branch**: [24.3 Cache-Oblivious Algorithms & vEB Layouts](../03-cache-oblivious-algorithms-and-veb-layouts/README.md)
- **Problem Focus**: Derive the space recurrence $S(k) = O(k^2)$ and I/O recurrence of a $k$-merger in Funnelsort, prove $O\!\big(\frac{N}{B}\log_{M/B}\frac{N}{B}\big)$ cache misses under $M = \Omega(B^2)$, and verify `cache_oblivious_funnelsort` empirically.
- **Statement**:
  In Frigo–Leiserson–Prokop Funnelsort, a $k$-merger merges $k$ sorted streams of total length $k^3$ by connecting $\sqrt{k}$ bottom $\sqrt{k}$-mergers to one top $\sqrt{k}$-merger via $\sqrt{k}$ intermediate FIFO buffers of size $2 k^{3/2}$.
  1. Prove by induction via $S(k) \le (\sqrt{k} + 1) S(\sqrt{k}) + 2 k^2$ that the total buffer space of a $k$-merger (excluding its final output buffer of size $k^3$) satisfies $S(k) = O(k^2)$.
  2. Show that at the largest recursive merger size $k_M$ satisfying $S(k_M) \le M/4$, we have $k_M = \Theta(\sqrt{M})$. Explain why the tall-cache assumption $M = \Omega(B^2)$ is essential so that $k_M \ge \Omega(B)$ (ensuring the $k_M$ input buffer heads of a base merger do not exceed the $M/B$ available cache lines!), yielding $O\!\big(\frac{N}{B}\log_{M/B}\frac{N}{B}\big)$ total cache misses.
  3. Run `cache_oblivious_funnelsort` on $N = 512$ random integers inside `IdealCacheSimulator(M=128, B=8)` ($N = 4M$, avoiding the small-array regime $N < 2M$ where cache residency aids insertion sort) and verify exact sorted output and $> 8\times$ fewer cache misses than naive in-place insertion sort.
- **Links**: [Hint 13](./hints.md#hint-13) | [Solution 13](./solutions.md#solution-13)

---

## Level 6 — Frontier Research Challenges (2 Problems)

### Problem 14: The Brodal–Fagerberg Static-to-Dynamic External Dictionary Trade-Off & $B^\varepsilon$-Trees <a id="problem-14"></a>
- **Difficulty**: `Level 6`
- **Sub-Branch**: [24.2 External-Memory I/O Model & B-Trees](../02-external-memory-io-model-and-btrees/README.md) & [Stage 04 Modern Data Structures](../../../../04-research-frontier/research-areas/modern-data-structures-and-online-optimization.md)
- **Problem Focus**: Analyze the Brodal–Fagerberg (SODA 2003) lower bound curve between insertion I/Os and query I/Os in external memory, and construct the parameterized $B^\varepsilon$-tree that bridges $B$-trees ($\varepsilon = 1$) and Buffer/LSM-trees ($\varepsilon \to 0$).
- **Statement**:
  Standard $B$-trees achieve $O(\log_B N)$ point queries and $O(\log_B N)$ worst-case insertions, while Arge's Buffer Tree achieves $O(\frac{1}{B}\log_{M/B}\frac{N}{B})$ amortized insertions but cannot support $O(\log_B N)$ immediate point queries without flushing buffers.
  1. In a **$B^\varepsilon$-tree** ($\varepsilon \in (0, 1]$), each internal node of disk block size $B$ has branching factor $B^\varepsilon$, reserving $B - B^\varepsilon = \Theta(B)$ words inside the node page as a **write buffer** partitioned across its $B^\varepsilon$ children. Prove that a batch only flushes to a child when at least $\Theta(B^{1-\varepsilon})$ items accumulate for that child, yielding:
     - Tree height & point-query cost: $Q(N) = \Theta\!\big(\log_{B^\varepsilon} N\big) = \Theta\!\left(\frac{1}{\varepsilon} \log_B N\right)$ I/Os;
     - Amortized insertion cost: $U(N) = \Theta\!\left(\frac{\text{height}}{B^{1-\varepsilon}}\right) = \Theta\!\left(\frac{1}{\varepsilon B^{1-\varepsilon}} \log_B N\right)$ I/Os!
  2. State the **Brodal–Fagerberg (2003) Optimality Theorem**: any comparison-based external-memory dictionary with amortized update cost $U(N) = \frac{1}{\varepsilon B^{1-\varepsilon}}\log_B N$ must incur $Q(N) = \Omega(\frac{1}{\varepsilon}\log_B N)$ point-query I/Os.
  3. Implement a parameterized $B^\varepsilon$-tree simulator in Python checking the flush-batching invariant across $\varepsilon \in \{0.5, 1.0\}$ and verifying that $\varepsilon = 0.5$ strictly reduces write page I/Os on 400 random insertions while at most doubling query height.
- **Links**: [Hint 14](./hints.md#hint-14) | [Solution 14](./solutions.md#solution-14)

---

### Problem 15: Work-Efficient Parallel Derandomization via Pairwise-Independent Hitting Sets (Ghaffari–Grunau–Rozhoň) <a id="problem-15"></a>
- **Difficulty**: `Level 6`
- **Sub-Branch**: [24.1 PRAM, Work-Span & Brent's Theorem](../01-pram-work-span-and-brent-theorem/README.md) & [Dossier 13 Derandomization](../../../../04-research-frontier/open-problems/level-6-frontier-dossiers.md)
- **Problem Focus**: Formulate the Luby / Ghaffari–Grunau–Rozhoň (FOCS 2023 / STOC 2024) method of conditional expectations over a polynomial-size pairwise-independent sample space to derandomize parallel algorithms in $\text{NC}$.
- **Statement**:
  Many parallel algorithms (such as Luby's Maximal Independent Set or parallel max-cut / set-balancing) rely on pairwise-independent random bits $X_1, \dots, X_n \in \{0, 1\}$. While $n$ fully independent bits have sample space $2^n$, a pairwise-independent hash family $\mathcal{H} = \{h_{a,b}(i) = \langle a, \operatorname{bin}(i) \rangle \oplus b : a \in \{0,1\}^k, b \in \{0,1\}\}$ ($k = \lceil \log_2(n+1) \rceil$) has sample space size only $|\mathcal{H}| = 2^{k+1} = \Theta(n)$!
  1. Prove that for uniform $a \in \{0,1\}^k, b \in \{0,1\}$ over $\mathbb{F}_2$ and any distinct nonzero indices $1 \le i < j \le n$, the random bits $X_i = \langle a, \operatorname{bin}(i) \rangle \oplus b$ and $X_j = \langle a, \operatorname{bin}(j) \rangle \oplus b$ are uniform in $\{0, 1\}$ and **pairwise independent** ($\mathbb{P}[X_i = u \land X_j = v] = 1/4$).
  2. Applied to parallel Max-Cut on a graph $G = (V, E)$, prove that $\mathbb{E}_{h \in \mathcal{H}}[\operatorname{cut}(h)] = \sum_{(u,v) \in E} \mathbb{P}[X_u \neq X_v] = |E| / 2$, and explain how bitwise conditional expectations (fixing $a_1, a_2, \dots, a_k, b$ one bit at a time using parallel prefix reductions — or in block chunks via Ghaffari–Grunau–Rozhoň bootstrapping) deterministically find a cut of size $\ge |E|/2$ in $O(\log^2 n)$ parallel span!
  3. Implement this bitwise conditional-expectation parallel derandomizer in Python using `blelloch_exclusive_scan` for the parallel edge-expectation reductions, and verify that it deterministically finds a cut of size $\ge |E|/2$ on every test graph.
- **Links**: [Hint 15](./hints.md#hint-15) | [Solution 15](./solutions.md#solution-15)
