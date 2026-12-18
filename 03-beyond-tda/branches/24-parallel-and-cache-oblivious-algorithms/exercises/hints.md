# Parallel, External-Memory & Cache-Oblivious Algorithms — Pedagogical Hints (`hints.md`)

**Branch**: [`03-beyond-tda/branches/24-parallel-and-cache-oblivious-algorithms`](../README.md)  
**Problem Set**: [`problems.md`](./problems.md) | **Solutions**: [`solutions.md`](./solutions.md)

---

## Hint 1: Work-Span DAG Metrics & Brent's Scheduling Theorem Trace <a id="hint-1"></a>
- **Tier 1 (Conceptual)**: Total work $W$ is the sum of all task costs; critical-path span $D$ is the maximum sum of task costs along any directed path from a source to a sink.
- **Tier 2 (Structural)**: Process tasks in topological order: $\text{finish}(T_i) = \text{cost}(T_i) + \max_{T_j \in \text{deps}(T_i)} \text{finish}(T_j)$ (with $\max(\emptyset) = 0$).
- **Tier 3 (Analytical)**: Here $W = 2 + 4 + 3 + 2 + 5 + 2 = 18$, and path $T_2(4) \to T_5(5) \to T_6(2)$ gives $D = 11$. Evaluate $\lfloor(18 - 11)/P\rfloor + 11$ for $P \in \{2, 3\}$.
- **Links**: [Problem 1](./problems.md#problem-1) | [Solution 1](./solutions.md#solution-1)

---

## Hint 2: Blelloch Up-Sweep & Down-Sweep Exclusive Prefix Scan Trace <a id="hint-2"></a>
- **Tier 1 (Conceptual)**: Up-sweep builds a binary reduction tree in place (storing subtree sums at right-child indices $2^{d+1}k + 2^{d+1} - 1$); down-sweep replaces the root with $0$ and pushes exclusive prefixes down.
- **Tier 2 (Structural)**: In down-sweep at pair $(L, R)$, save $t = A[L]$, set $A[L] \leftarrow A[R]$ (parent's exclusive prefix), and set $A[R] \leftarrow A[R] + t$ (parent's prefix plus left sibling's sum).
- **Tier 3 (Analytical)**: Up-sweep does $\sum_{d=0}^{L-1} 2^{L-1-d} = n - 1$ adds in $L$ steps; down-sweep also does $n - 1$ adds in $L$ steps, totaling $2(n-1)$ work and $2\log_2 n$ span.
- **Links**: [Problem 2](./problems.md#problem-2) | [Solution 2](./solutions.md#solution-2)

---

## Hint 3: Work-Inefficiency of Hillis–Steele Scan vs. Blelloch Scan under Brent's Theorem <a id="hint-3"></a>
- **Tier 1 (Conceptual)**: Hillis–Steele updates *every* element $i \ge 2^d$ at every level $d$, instead of halving the number of active elements at each tree level.
- **Tier 2 (Structural)**: Sum $(n - 2^d)$ for $d = 0 \dots \log_2 n - 1$: $\sum_{d=0}^{L-1} n - \sum_{d=0}^{L-1} 2^d = n \log_2 n - (n - 1)$.
- **Tier 3 (Analytical)**: When $P < \log_2 n$, even ideal parallel division $W_{\text{HS}} / P \approx n \frac{\log_2 n}{P}$ exceeds sequential time $n$.
- **Links**: [Problem 3](./problems.md#problem-3) | [Solution 3](./solutions.md#solution-3)

---

## Hint 4: Parallel Stream Compaction & Quicksort Partitioning via Exclusive Prefix Scan <a id="hint-4"></a>
- **Tier 1 (Conceptual)**: How many surviving elements appear strictly before index $i$? Exactly the sum of the $0/1$ predicate flags $F[0] + F[1] + \dots + F[i-1]$!
- **Tier 2 (Structural)**: Step 1: Compute $F[i] = f(A[i]) \in \{0, 1\}$ in parallel ($W = n, D = 1$). Step 2: Compute $S = \text{BlellochExclusiveScan}(F)$. Step 3: For all $i$ with $F[i] = 1$, write $B[S[i]] = A[i]$ in parallel.
- **Tier 3 (Analytical)**: If $i < j$ and $F[i] = F[j] = 1$, then $S[j] - S[i] = \sum_{k=i}^{j-1} F[k] \ge F[i] = 1$, so $S[i] < S[j]$ strictly—zero write collisions!
- **Links**: [Problem 4](./problems.md#problem-4) | [Solution 4](./solutions.md#solution-4)

---

## Hint 5: Wyllie's Pointer Jumping List Ranking Invariant & Work-Span Analysis <a id="hint-5"></a>
- **Tier 1 (Conceptual)**: Each round of pointer jumping composes the successor map with itself: $\text{succ}^{(t+1)} = \text{succ}^{(t)} \circ \text{succ}^{(t)}$, doubling the hop stride $2^t \to 2^{t+1}$.
- **Tier 2 (Structural)**: If $k > 2^{t+1}$, node $i$ jumps $2^t$ steps to $j = \text{succ}^{(t)}[i]$ (which is at distance $k - 2^t > 2^t$ from the tail), so $\text{dist}^{(t+1)}[i] = 2^t + 2^t = 2^{t+1}$.
- **Tier 3 (Analytical)**: If $2^t < k \le 2^{t+1}$, then $j = \text{succ}^{(t)}[i]$ is at distance $k - 2^t \le 2^t$ from the tail, so by the induction hypothesis $\text{succ}^{(t)}[j] = -1$ and $\text{dist}^{(t)}[j] = k - 2^t$, giving $\text{dist}^{(t+1)}[i] = 2^t + (k - 2^t) = k$.
- **Links**: [Problem 5](./problems.md#problem-5) | [Solution 5](./solutions.md#solution-5)

---

## Hint 6: Aggarwal–Vitter External Merge Sort Pass & I/O Calculation <a id="hint-6"></a>
- **Tier 1 (Conceptual)**: Divide $N$ by $B$ to get total blocks $n = 1024 / 16 = 64$, and divide $M$ by $B$ to get RAM blocks $m = 64 / 16 = 4$.
- **Tier 2 (Structural)**: Pass 0 forms $N / M = 1024 / 64 = 16$ sorted runs. During merge passes, $1$ block in RAM is reserved for output, leaving $k = m - 1 = 3$ input buffers for a $3$-way merge.
- **Tier 3 (Analytical)**: Merging $16$ runs $3$ at a time takes $\lceil \log_3 16 \rceil = 3$ merge passes ($16 \to 6 \to 2 \to 1$), whereas 2-way merge takes $\log_2 16 = 4$ merge passes.
- **Links**: [Problem 6](./problems.md#problem-6) | [Solution 6](./solutions.md#solution-6)

---

## Hint 7: Proactive Top-Down $B$-Tree Node Splitting & $\Theta(\log_B N)$ Height Bound <a id="hint-7"></a>
- **Tier 1 (Conceptual)**: The worst-case (tallest) $B$-tree of height $h$ occurs when the root has $1$ key ($2$ children) and every other internal node has the minimum allowed $t - 1$ keys ($t$ children).
- **Tier 2 (Structural)**: Level $1$ has $1$ node ($1$ key); level $d \in \{2, \dots, h\}$ has $2 t^{d-2}$ nodes, each holding at least $t - 1$ keys. Sum the geometric series!
- **Tier 3 (Analytical)**: Because proactive insertion splits any node with $2t - 1$ keys *before* descending into its child, the current parent node always has $\le 2t - 2$ keys when a child splits.
- **Links**: [Problem 7](./problems.md#problem-7) | [Solution 7](./solutions.md#solution-7)

---

## Hint 8: Greedy List-Scheduling Proof of Brent's Theorem ($\lfloor(W-D)/P\rfloor + D$) <a id="hint-8"></a>
- **Tier 1 (Conceptual)**: Why can't a greedy schedule have more than $D$ incomplete steps? Because an incomplete step only happens when fewer than $P$ tasks are ready—meaning *every* currently ready task is executed on that step!
- **Tier 2 (Structural)**: Every longest remaining path in the unexecuted sub-DAG starts at a source of the remaining sub-DAG (a ready task). Since all ready tasks execute during an incomplete step, the maximum remaining path length drops by at least $1$.
- **Tier 3 (Analytical)**: At least $1$ task from the critical path (or decreasing the critical-path height) is consumed on each of the $n_{\text{inc}} \le D$ incomplete steps, leaving at most $W - D$ non-critical tasks across the $n_{\text{comp}}$ complete steps of $P$ tasks each: $n_{\text{comp}} \le \lfloor(W - D)/P\rfloor$.
- **Links**: [Problem 8](./problems.md#problem-8) | [Solution 8](./solutions.md#solution-8)

---

## Hint 9: Information-Theoretic Proof of the Aggarwal–Vitter External Sorting Lower Bound <a id="hint-9"></a>
- **Tier 1 (Conceptual)**: Count how many relative orderings one block read of $B$ items can resolve when internal memory already holds at most $M - B$ sorted items.
- **Tier 2 (Structural)**: Interleaving a sorted block of $B$ elements with $M - B$ sorted elements in RAM has at most $\binom{M}{B}$ possible merge outcomes. The first time each of the $N/B$ input blocks is brought into RAM, its internal permutation of $B!$ orderings can also be resolved.
- **Tier 3 (Analytical)**: Take base-2 logarithms of $(B!)^{N/B} \binom{M}{B}^t \ge N!$ and use $\log_2(N!) - \frac{N}{B}\log_2(B!) = N\log_2(N/B) - O(N)$ and $\log_2\binom{M}{B} \le B\log_2(eM/B)$.
- **Links**: [Problem 9](./problems.md#problem-9) | [Solution 9](./solutions.md#solution-9)

---

## Hint 10: Cache-Oblivious Recursive Matrix Transpose vs. Naive Stride Thrashing <a id="hint-10"></a>
- **Tier 1 (Conceptual)**: In `dst[c * n + r]`, incrementing $c \to c + 1$ jumps by $n$ words in memory. If $n \ge B$, each write hits a different cache line; if $n > M / B$, the cache cannot keep $n$ active lines, so every line is evicted before row $r + 1$ reuses it.
- **Tier 2 (Structural)**: Recursive bisection halves the larger dimension until reaching sub-tiles of dimension $s \times s$ where $s \le \min(B, M/(4B))$ (so $s$ is $\Theta(\min(B, M/B))$ when $M = \Omega(B)$).
- **Tier 3 (Analytical)**: An unaligned $s \times s$ sub-tile with $s \le B$ spans $s$ rows of length $\le B$, touching at most $2s$ cache lines in `src` and $2s$ cache lines in `dst` ($4s \le M/B$ combined!), so the entire $s \times s$ transpose runs with zero internal cache evictions. When $n$ is not a multiple of $B$ (e.g., $n = 48, B = 8$), unaligned boundary lines cause a small $O(1)$ constant reload factor ($\approx 1.92\times$ cold misses), whereas aligned $n = 64$ hits the exact $2n^2/B$ cold-miss floor.
- **Links**: [Problem 10](./problems.md#problem-10) | [Solution 10](./solutions.md#solution-10)

---

## Hint 11: van Emde Boas (vEB) Recursive Static BST Layout & $\Theta(\log_B N)$ Search Misses <a id="hint-11"></a>
- **Tier 1 (Conceptual)**: A vEB layout recursively packs subtrees of heights $h/2, h/4, h/8, \dots$ into contiguous memory slices.
- **Tier 2 (Structural)**: Find the recursion level where subtree height $h_B$ satisfies $\frac{1}{2}\log_2(B+1) < h_B \le \log_2(B+1)$. A subtree of height $h_B$ has $2^{h_B} - 1 \le B$ nodes.
- **Tier 3 (Analytical)**: Any contiguous slice of $\le B$ nodes straddles at most $2$ cache lines of size $B$. Walking from root to leaf of height $\log_2(N+1)$ visits $\lceil \log_2(N+1) / h_B \rceil \le 2\log_B N + 1$ such subtrees.
- **Links**: [Problem 11](./problems.md#problem-11) | [Solution 11](./solutions.md#solution-11)

---

## Hint 12: Cole–Vishkin Symmetry Breaking & Deterministic $O(n)$-Work Parallel List Ranking <a id="hint-12"></a>
- **Tier 1 (Conceptual)**: If we never splice out two adjacent nodes at the same time ($v \in I \implies \text{succ}[v] \notin I$), then every node $v \in I$ has a surviving predecessor $u \notin I$ and a surviving successor $w = \text{succ}[v] \notin I$.
- **Tier 2 (Structural)**: To select an independent set in $O(1)$ local steps (or via parity/index comparison), pick all non-tail, non-head nodes $v$ that are local minima of a coloring or index assignment ($v < \text{pred}[v]$ and $v < \text{succ}[v]$, or greedy 2-hop ruling set).
- **Tier 3 (Analytical)**: After splicing $v \in I$ via $\text{dist}[u] \leftarrow \text{dist}[u] + \text{dist}[v]$ and $\text{succ}[u] \leftarrow \text{succ}[v]$, once the contracted list ranks $\text{rank}[w]$ are computed, restoring $v$'s rank is simply $\text{rank}[v] = \text{rank}[\text{orig\_succ}[v]] + \text{orig\_dist}[v]$!
- **Links**: [Problem 12](./problems.md#problem-12) | [Solution 12](./solutions.md#solution-12)

---

## Hint 13: Cache-Oblivious $k$-Funnelsort & the Tall-Cache Requirement $M = \Omega(B^2)$ <a id="hint-13"></a>
- **Tier 1 (Conceptual)**: A $k$-merger is built from $\sqrt{k} + 1$ sub-mergers of size $\sqrt{k}$ plus $\sqrt{k}$ intermediate buffers of capacity $2 k^{3/2}$ ($2 \sqrt{k} \cdot k^{3/2} = 2 k^2$ words).
- **Tier 2 (Structural)**: By induction, $S(k) \le (\sqrt{k}+1) S(\sqrt{k}) + 2 k^2 \implies S(k) \le c k^2$. Setting $c k_M^2 \le M/4$ gives the cache-resident base merger fan-in $k_M = \Theta(\sqrt{M})$.
- **Tier 3 (Analytical)**: For a $k_M$-merger to read from $k_M$ input buffers without thrashing its $M/B$ cache lines, the cache must hold at least $k_M$ lines: $M/B \ge k_M = \Theta(\sqrt{M}) \iff M = \Omega(B^2)$.
- **Links**: [Problem 13](./problems.md#problem-13) | [Solution 13](./solutions.md#solution-13)

---

## Hint 14: The Brodal–Fagerberg Static-to-Dynamic External Dictionary Trade-Off & $B^\varepsilon$-Trees <a id="hint-14"></a>
- **Tier 1 (Conceptual)**: A $B$-tree uses all $B$ entries of a page for routing keys (fast queries, slow unbuffered inserts). A $B^\varepsilon$-tree uses only $B^\varepsilon$ entries for routing keys and uses the remaining $B - B^\varepsilon$ entries as a write buffer!
- **Tier 2 (Structural)**: Because the node page of size $B$ is divided among $B^\varepsilon$ children, an overflowing buffer flushes at least $\Theta(B / B^\varepsilon) = \Theta(B^{1-\varepsilon})$ updates to the fullest child in $O(1)$ page I/Os.
- **Tier 3 (Analytical)**: Each item moves down $\log_{B^\varepsilon} N = \frac{1}{\varepsilon}\log_B N$ levels, paying $O(1 / B^{1-\varepsilon})$ amortized I/Os per level.
- **Links**: [Problem 14](./problems.md#problem-14) | [Solution 14](./solutions.md#solution-14)

---

## Hint 15: Work-Efficient Parallel Derandomization via Pairwise-Independent Hitting Sets (Ghaffari–Grunau–Rozhoň) <a id="hint-15"></a>
- **Tier 1 (Conceptual)**: For distinct $i \neq j$, the binary vectors $\operatorname{bin}(i)$ and $\operatorname{bin}(j)$ differ in at least one bit position $r$, so the linear forms $\langle a, \operatorname{bin}(i) \rangle \oplus b$ and $\langle a, \operatorname{bin}(j) \rangle \oplus b$ over $\mathbb{F}_2$ are linearly independent.
- **Tier 2 (Structural)**: Linear independence over $\mathbb{F}_2^{k+1}$ implies that the map $(a, b) \mapsto (X_i, X_j) \in \mathbb{F}_2^2$ is surjective with kernel of size $2^{k-1}$, hitting each of $(0,0), (0,1), (1,0), (1,1)$ with probability $1/4$.
- **Tier 3 (Analytical)**: At step $r \in \{1, \dots, k+1\}$, compute the exact conditional expected cut $\mathbb{E}[\operatorname{cut} \mid \text{bits } 1..r-1, \text{bit } r = 0]$ vs. $\text{bit } r = 1$ in parallel across all $|E|$ edges using a parallel prefix reduction, and greedily pick the bit value with larger conditional expectation!
- **Links**: [Problem 15](./problems.md#problem-15) | [Solution 15](./solutions.md#solution-15)
