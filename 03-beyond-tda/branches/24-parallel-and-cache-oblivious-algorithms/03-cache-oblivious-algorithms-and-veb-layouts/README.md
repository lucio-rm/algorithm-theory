# Sub-Branch 24.3 — Cache-Oblivious Algorithms, van Emde Boas Tree Layouts & $k$-Funnelsort

> **Parent Treatise**: [Branch 24 Hub (`24-parallel-and-cache-oblivious-algorithms`)](../README.md)  
> **Companion Module**: [`parallel_and_cache_oblivious.py`](../parallel_and_cache_oblivious.py) (`IdealCacheSimulator`, `naive_transpose`, `cache_oblivious_transpose`, `StaticBSTLayout`, `build_bfs_layout`, `build_veb_layout`, `search_static_bst`, `cache_oblivious_funnelsort`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) ([Problems 10, 11, 13, 14, 15](../exercises/problems.md#problem-10)) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition (Stages A–B)

External-memory algorithms (`24.2`) require hardcoding the memory capacity $M$ and block size $B$ into the program (e.g., choosing $B$-tree page size $B = 4096$ bytes and merge fan-in $k = M/B - 1$). On a real computer, however, there is no single $(M, B)$ pair! A modern server has an L1 cache ($M_1 = 32\,\text{KB}, B_1 = 64\,\text{B}$), an L2 cache ($M_2 = 1\,\text{MB}, B_2 = 64\,\text{B}$), a shared L3 cache ($M_3 = 64\,\text{MB}, B_3 = 64\,\text{B}$), a TLB page table ($B_{\text{TLB}} = 4\,\text{KB}$), main DRAM ($M_4 = 128\,\text{GB}$), and NVMe SSDs—and furthermore, your program shares those caches dynamically with other processes!

**Matteo Frigo, Charles E. Leiserson, Harald Prokop, and Sridhar Ramachandran (FOCS 1999 / ACM TALG 2012)** asked a radical question: *Can an algorithm achieve optimal I/O complexity $\Theta(\log_B N)$ or $\Theta(\frac{N}{B}\log_{M/B}\frac{N}{B})$ WITHOUT ever knowing $M$ or $B$?*

The answer is **yes**, via **Recursive Self-Similarity (Divide-and-Conquer all the way down to $O(1)$)**:
1. **Recursive Problem Bisection (Matrix Transpose & Multiplication)**: Instead of looping over rows and columns or blocking for a hardcoded tile size $T$, recursively split the longer matrix dimension in half until reaching a $2 \times 2$ base case. At some point during recursion, the submatrix fits completely inside the L3 cache; a few levels deeper, it fits inside the L2 cache; deeper still, it fits inside L1 and registers! The recursion adapts to **every cache level simultaneously**.
2. **van Emde Boas (vEB) Fractal Tree Layout**: Instead of storing a binary search tree in BFS order (which scatters parent and child pointers far apart once depth exceeds $\log_2 B$), split a tree of height $h$ at middle depth $h/2$, store the top subtree contiguously followed by each bottom subtree contiguously, and recurse on both! Then for *any* unknown block size $B$, at the recursion scale where subtrees have size $\approx B$, each subtree sits contiguously inside $O(1)$ cache lines.
3. **$k$-Funnelsort**: Replaces the flat $2$-way merge of standard mergesort with a recursive $k = n^{1/3}$-way merger tree (**$k$-funnel**) whose internal circular FIFO buffers are sized as $k^{3/2}$ and laid out in vEB order.

---

## 2. Formal Problem Definition, Symbol Table & Worked Trace (Stages C–E)

| Symbol | Formal Definition |
| :--- | :--- |
| $(M, B)$ Ideal Cache | Hardware-managed cache of capacity $M$ words and line size $B$ words ($M/B$ cache lines) with optimal offline replacement (or LRU within factor $2$ by Sleator–Tarjan). |
| $M \ge c B^2$ ($M = \Omega(B^2)$) | **Tall-Cache Assumption**: the number of cache lines $M/B$ is at least proportional to the line size $B$, allowing a $B \times B$ tile (or $B$-stream merger) to reside in cache simultaneously. |
| $Q(N; M, B)$ | Number of cache misses (block transfers) incurred on an input of size $N$ with unknown cache parameters $(M, B)$. |
| $T_0, B_1, \dots, B_{2^{\lceil h/2 \rceil}}$ | In a vEB tree split of height $h$: top subtree $T_0$ of height $\lfloor h/2 \rfloor$ and $\le 2^{\lfloor h/2 \rfloor}$ bottom subtrees $B_i$ of height $\lceil h/2 \rceil$. |

### Worked Numerical Trace — Cache-Oblivious vs. Naive Matrix Transpose ($64 \times 64$, $M = 256, B = 16$)
Consider transposing a $64 \times 64$ matrix ($N = 4{,}096$ words) inside `IdealCacheSimulator(M=256, B=16)` (which holds $M/B = 16$ cache lines of $16$ words each):
1. **Naive Row-Major Read / Column-Major Write (`naive_transpose`)**:
   - The inner loop over $c = 0 \dots 63$ reads `src[r * 64 + c]` sequentially ($1$ cache miss every $16$ reads $\implies 4096 / 16 = 256$ read misses).
   - However, it writes to `dst[c * 64 + r]` with stride $64$ words ($4$ cache lines apart)! Because the loop touches $64$ distinct cache lines of `dst` before advancing from row $r$ to row $r + 1$, and the cache holds only $M/B = 16 < 64$ lines total, **LRU evicts every single line of `dst` before row $r + 1$ can reuse it**!
   - Result: $4{,}096$ write misses + $256$ read misses = **$4{,}352$ cache misses** (thrashing on every single write!).
2. **Cache-Oblivious Recursive Transpose (`cache_oblivious_transpose`)**:
   - Recursively halves the larger dimension (`rows` or `cols`) down to `leaf_threshold = 2` without knowing $M = 256$ or $B = 16$.
   - As soon as recursion reaches an $8 \times 8$ submatrix ($64$ words in `src` and $64$ words in `dst`), all $8$ rows of `src` ($8$ cache lines) and all $8$ columns of `dst` ($8$ cache lines) fit simultaneously inside the $16$-line cache ($8 + 8 = 16 \le M/B$)!
   - Every word loaded inside that $8 \times 8$ tile is reused completely before eviction, cutting total cache misses in `IdealCacheSimulator` by more than **$4.5\times$** (verified in `parallel_and_cache_oblivious.py`)!

---

## 3. Algorithm Construction, Theorems & Proofs (Stages F–J)

### Cache-Oblivious Recursive Transpose & vEB Tree Layout Pseudocode
```
Algorithm CacheOblivious_Transpose(src, dst, r0, r_len, c0, c_len, total_rows, total_cols):
  // Notice: Zero reference to M or B anywhere in the algorithm!
  If r_len <= 2 and c_len <= 2:
    For r = r0 to r0 + r_len - 1:
      For c = c0 to c0 + c_len - 1:
        dst[c * total_rows + r] = src[r * total_cols + c]
    Return
  If r_len >= c_len:
    mid = r_len // 2
    CacheOblivious_Transpose(src, dst, r0, mid, c0, c_len, total_rows, total_cols)
    CacheOblivious_Transpose(src, dst, r0 + mid, r_len - mid, c0, c_len, total_rows, total_cols)
  Else:
    mid = c_len // 2
    CacheOblivious_Transpose(src, dst, r0, r_len, c0, mid, total_rows, total_cols)
    CacheOblivious_Transpose(src, dst, r0, r_len, c0 + mid, c_len - mid, total_rows, total_cols)
```

### Theorem 24.3.1 (Cache-Oblivious Transpose, Matrix Multiplication & vEB Search Bounds)
1. **Optimal $\Theta(mn / B)$ Cache-Oblivious Matrix Transpose**:
   Under the tall-cache assumption $M \ge c B^2$ ($M = \Omega(B^2)$), stop unfolding the recursion of `CacheOblivious_Transpose` in the analysis at the first subproblem $(r_{\text{sub}}, c_{\text{sub}})$ where $\max(r_{\text{sub}}, c_{\text{sub}}) \le \alpha B$ ($\alpha \le 1$ chosen so both source and destination tiles of size $\alpha B \times \alpha B$ occupy at most $4(\alpha B) \le M/B$ cache lines even when unaligned across block boundaries). There are $\Theta\big(\frac{mn}{(\alpha B)^2}\big) = \Theta\big(\frac{mn}{B^2}\big)$ such base tiles, and each base tile touches at most $4 \alpha B = \Theta(B)$ cache lines with zero internal evictions. Multiplying gives total cache misses:
   $$Q_{\text{trans}}(m, n) \le \Theta\!\left(\frac{mn}{B^2}\right) \cdot \Theta(B) = \Theta\!\left(\frac{mn}{B}\right) + O(1),$$
   matching the sequential scan lower bound $\Omega(mn / B)$ up to a constant factor!
2. **Cache-Oblivious $O\big(\frac{n^3}{B\sqrt{M}}\big)$ Matrix Multiplication**:
   Recursively dividing $n \times n$ matrices $A, B, C$ into four $\frac{n}{2} \times \frac{n}{2}$ quadrants ($8$ recursive sub-multiplications of size $n/2$) satisfies the cache-miss recurrence:
   $$Q_{\text{MM}}(n) = \begin{cases} O(n^2 / B + 1) & \text{if } 3 n^2 \le \gamma M \;\; (\text{all } 3 \text{ tiles fit in cache}), \\ 8\, Q_{\text{MM}}(n / 2) & \text{if } 3 n^2 > \gamma M. \end{cases}$$
   At the cache-fitting threshold $n_0 = \Theta(\sqrt{M})$, there are $(n / n_0)^3 = \Theta(n^3 / M^{3/2})$ recursive leaves, each incurring $O(n_0^2 / B) = O(M / B)$ cache misses (under the tall-cache condition $M = \Omega(B^2)$ so $n_0 \ge B$ and rows span $O(n_0/B)$ blocks). Multiplying leaves by misses per leaf gives:
   $$Q_{\text{MM}}(n) = \Theta\!\left(\frac{n^3}{M^{3/2}}\right) \cdot O\!\left(\frac{M}{B}\right) = O\!\left(\frac{n^3}{B\sqrt{M}}\right),$$
   which matches Hong and Kung's (1981) pebbling lower bound $\Omega\big(\frac{n^3}{B\sqrt{M}}\big)$ without knowing $M$ or $B$!
3. **Sleator–Tarjan (1985) Resource-Augmentation Bridge from Ideal Cache to LRU**:
   On any memory access trace, LRU with cache size $M$ incurs at most $2 \cdot Q_{\text{OPT}}(M/2, B)$ misses compared to Belady's omniscient offline policy `OPT` with cache size $M/2$. Because $\frac{mn}{B}$, $\frac{n^3}{B\sqrt{M}}$, $\log_B N$, and $\frac{N}{B}\log_{M/B}\frac{N}{B}$ are **regular** functions (halving $M \to M/2$ changes their value by at most a constant factor under $M = \Omega(B^2)$), every ideal-cache bound holds automatically on real hardware LRU caches! $\blacksquare$

---

## 4. Complexity Derivations, Failure Modes & Python Correspondence (Stages K–M)

| Algorithm | CPU Work $W(N)$ | Cache Misses $Q(N; M, B)$ | Requires $M = \Omega(B^2)$? | Companion Function |
| :--- | :--- | :--- | :---: | :--- |
| **Naive Matrix Transpose ($n \times n$)** | $\Theta(n^2)$ | $\Theta(n^2)$ when $n > M/B$ | — | `naive_transpose(sim, ...)` |
| **Cache-Oblivious Transpose ($m \times n$)** | $\Theta(mn)$ | $\Theta(mn / B)$ | **Yes** (for row-major $O(mn/B)$) | `cache_oblivious_transpose(sim, ...)` |
| **BFS Static BST Search ($N$ keys)** | $\Theta(\log_2 N)$ | $\Theta(\log_2 N - \log_2 B)$ | — | `build_bfs_layout(sorted_keys)` |
| **van Emde Boas Static BST Search** | $\Theta(\log_2 N)$ | $\Theta(\log_B N)$ | **No** (holds for all $B \ge 2$) | `build_veb_layout(sorted_keys)` |
| **Cache-Oblivious $k$-Funnelsort** | $\Theta(N \log_2 N)$ | $\Theta\!\big(\frac{N}{B}\log_{M/B}\frac{N}{B}\big)$ | **Yes** (Brodal–Fagerberg 2003) | `cache_oblivious_funnelsort(sim, ...)` |

### Structural Failure Modes & Edge Cases
1. **Flat-Cache Impossibility for Cache-Oblivious Sorting**: Note from the table above that `build_veb_layout` achieves $O(\log_B N)$ search misses **without** any tall-cache assumption (because a search only needs $O(1)$ cache blocks active at a time), whereas `cache_oblivious_funnelsort` strictly requires $M = \Omega(B^2)$ (or $M = \Omega(B^{1+\varepsilon})$) so that $k_M = \Theta(\sqrt{M})$ streams can keep at least one block per stream in cache simultaneously.
2. **Power-of-Two Alignment & Associativity Conflict Misses**: The ideal-cache model assumes a fully associative cache. On a hardware $w$-way set-associative cache, transposing a matrix whose row stride is an exact power of two ($n = 2^{12}$) maps elements from the same column `dst[c * n + r]` to the exact same cache set! Practical cache-oblivious implementations pad matrix row strides by $+O(B)$ words or copy active tiles into contiguous buffers (just as `cache_oblivious_funnelsort` allocates contiguous circular buffers in `scratch_base`).

---

## 5. Connections, Frontier Status & Sub-Branch Mastery Check (Stages N–P)

- **Cross-Branch Bridges**: Directly generalizes divide-and-conquer from [`01-core-tda/divide-and-conquer`](../../../../01-core-tda/divide-and-conquer/README.md) and connects to cache-oblivious stencil time-stepping (`Frigo–Strumpen trapezoidal space-time cuts`) for PDE solvers in Branch 23 (`03-scicomp`) and cache-oblivious string B-trees in Branch 25 (`03-strings`).
- **Research Frontier**: Cache-oblivious dynamic dictionaries (**Bender, Demaine, Farach-Colton FOCS 2000** packed-memory arrays achieving $O(\log_B N)$ amortized updates) and parallel cache-oblivious algorithms (minimizing misses under private L1/L2 caches and shared L3 caches via Low-Depth Cache-Oblivious DAGs, Blelloch et al.) remain active algorithmic frontiers.
- **Verified References**: Sleator & Tarjan (1985, DOI `10.1145/2786.2793`); Frigo, Leiserson, Prokop & Ramachandran (1999/2012, DOI `10.1145/2071379.2071383`).
- **Sub-Branch Mastery Checklist**:
  - [ ] Explain why a cache-oblivious algorithm never takes $M$ or $B$ as arguments and how Sleator–Tarjan $2$-competitiveness transfers ideal-cache bounds to hardware LRU caches.
  - [ ] Trace the vEB tree layout on a 15-node tree of height $4$ and prove the $O(\log_B N)$ cache-miss bound for any unknown $B$.
  - [ ] Derive the $Q(n) = 8 Q(n/2)$ base-case threshold $n_0 = \Theta(\sqrt{M})$ yielding $O(n^3 / (B\sqrt{M}))$ matrix multiplication misses.
  - [ ] Run `cache_oblivious_transpose`, `build_veb_layout`, and `cache_oblivious_funnelsort` inside `IdealCacheSimulator` in [`parallel_and_cache_oblivious.py`](../parallel_and_cache_oblivious.py).
