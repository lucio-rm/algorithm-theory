# Dynamic Graph Algorithms & Cell-Probe Lower Bounds — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/dynamic-graph-algorithms-and-cell-probe`](../README.md)  
**Companion Implementation**: [`algorithm.py`](../algorithm.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Euler Tour Tree (ETT) Rerooting & Splitting Trace
- **Difficulty**: `Level 0`
- **Problem Focus**: Trace sequence of `insert_edge` and `delete_edge` operations on an Euler Tour Tree.
- **Audit Criteria**: Parent pointers, splay tree split/merge, and tour concatenation verified.
- **Statement**:
  An Euler Tour Tree (Henzinger & King 1999; Tarjan 1997) represents a rooted tree $T = (V, E)$ of $n$ vertices by storing its directed Euler tour—a sequence of $2n - 1$ vertex visits (or $2(n-1)$ directed half-edges $(u, v)$ and $(v, u)$)—in a balanced binary search tree (such as a splay tree or treap). Consider the tree $T$ on $V = \{1, 2, 3, 4, 5\}$ rooted at $1$ with edges $\{(1, 2), (2, 3), (2, 4), (1, 5)\}$.
  - **(a)** Write out the explicit sequence of $2n - 1 = 9$ vertex occurrences $E(T) = (v_1, \dots, v_9)$ for a depth-first traversal of $T$ visiting children in increasing numerical order, and identify the first and last occurrence indices $(f(u), \ell(u))$ for each vertex $u \in \{1, 2, 3, 4, 5\}$.
  - **(b)** Trace the `reroot(T, 2)` operation: show how splitting $E(T)$ immediately before the first occurrence $f(2)$ into $E(T) = A \circ B$, stripping the trailing duplicate root from $B$, and concatenating $B \circ A \circ (2)$ produces the valid Euler tour of $T$ rooted at $2$.
  - **(c)** Trace `delete_edge(1, 2)` on the original tour $E(T)$ by excising the contiguous subsegment $E(T_2)$ from $f(2)$ to $\ell(2)$ (along with the redundant return copy of $1$), and then trace `insert_edge(4, 5)` by rerooting $T_2$ at $4$ and splicing its tour into $T_1$ at $f(5)$. State the exact number of BST split and join operations required for each update.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
In any Euler tour $E(T)$, the subtree $T_u$ rooted at $u$ corresponds to the contiguous interval $E(T)[f(u) \dots \ell(u)]$. Deleting edge $(p(u), u)$ splits $E(T)$ into three pieces: prefix $L = E(T)[1 \dots f(u)-1]$, subtree $M = E(T)[f(u) \dots \ell(u)]$, and suffix $R = E(T)[\ell(u)+2 \dots 2n-1]$ (dropping the extra copy of $p(u)$ at $\ell(u)+1$), returning $M$ and $L \circ R$.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Holm-de Lichtenberg-Thorup (HDT) Level Maintenance
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement edge insertion and deletion logic across levels $0$ to $\lfloor \log_2 n \rfloor$.
- **Audit Criteria**: Tree edges vs. non-tree edges upgrade and amortized $O(\log^2 n)$ verified.
- **Statement**:
  The Holm–de Lichtenberg–Thorup (HDT, *STOC* 1998 / *J. ACM* 2001) deterministic dynamic connectivity data structure maintains a spanning forest $F$ of an $n$-vertex graph $G = (V, E)$ by assigning every edge $e \in E$ a level $\ell(e) \in \{0, 1, \dots, L_{\max}\}$ where $L_{\max} = \lfloor \log_2 n \rfloor$. Define $F_i = \{e \in F : \ell(e) \ge i\}$ and $G_i = \{e \in E : \ell(e) \ge i\}$.
  - **(a)** State the two fundamental HDT structural invariants:
    1. **Spanning Forest Invariant**: For every $i \in \{0, \dots, L_{\max}\}$, $F_i$ is a maximal spanning forest of $G_i$ (i.e., no non-tree edge $e \in E \setminus F$ at level $\ell(e) = i$ has endpoints in different connected components of $F_i$).
    2. **Component Size Invariant**: Every connected component of $F_i$ contains at most $\lfloor n / 2^i \rfloor$ vertices.
    Prove that Invariant 2 implies $\ell(e) \le \lfloor \log_2 n \rfloor$ for every tree edge $e \in F$.
  - **(b)** When a tree edge $e = (u, v) \in F$ at level $\ell(e) = k$ is deleted, trace the HDT replacement search across levels $i = k, k-1, \dots, 0$: let $T_u, T_v$ be the two resulting subtrees in $F_i$ with $|V(T_u)| \le |V(T_v)|$. Explain why the algorithm **first** promotes all tree edges of $T_u$ at level $i$ to level $i + 1$ before scanning level-$i$ non-tree edges incident to $T_u$, and prove that this preserves Invariant 2 because $|V(T_u)| \le \frac{1}{2}(|V(T_u)| + |V(T_v)|) \le \lfloor n / 2^{i+1} \rfloor$.
  - **(c)** Use a potential function over edge levels $\Phi = \sum_{e \in E} (L_{\max} - \ell(e))$ to prove that each edge $e$ can be promoted at most $L_{\max} = \lfloor \log_2 n \rfloor$ times over its lifetime, and derive the resulting amortized $O(\log^2 n)$ update time when each level forest $F_i$ is maintained as an Euler Tour Tree.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
Every non-tree edge $e' \in E \setminus F$ at level $i$ incident to $T_u$ either reconnects $T_u$ and $T_v$ (stopping the search at level $i$) or has both endpoints in $T_u$, in which case $e'$ is promoted to level $i + 1$ so that we never scan $e'$ again at level $i$! Each promotion costs $O(\log n)$ ETT time and happens at most $\log_2 n$ times per edge, totaling $O(\log^2 n)$ amortized per insertion/deletion.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Dynamic Connectivity: Frederickson 2-Pass Topology Trees
- **Difficulty**: `Level 2`
- **Problem Focus**: Construct topology trees using cluster contractions of degree $\le 3$ vertices.
- **Audit Criteria**: $O(\sqrt{m})$ update time per edge insertion/deletion verified.
- **Statement**:
  Before the polylogarithmic breakthrough of Henzinger–King (1999) and HDT (2001), Frederickson (*SIAM J. Comput.* 1985) achieved deterministic $O(\sqrt{m})$ worst-case update time for dynamic connectivity and minimum spanning trees using 2-dimensional topology trees / cluster partitions of a spanning tree $T$.
  - **(a)** Given an $n$-vertex graph $G = (V, E)$ with maximum vertex degree $3$ (obtainable from any $m$-edge graph by replacing each vertex $v$ of degree $d_v$ with a cycle/path of $d_v$ degree-$3$ vertices, giving $N = \Theta(m)$ vertices) and a spanning tree $T$ of $G$, prove that for any cluster size parameter $z \in [1, N]$, $V(T)$ can be partitioned into $K = \Theta(N / z)$ connected tree clusters $C_1, \dots, C_K$ such that every cluster $C_i$ has size $1 \le |C_i| \le z$ and tree-boundary degree $\deg_T(C_i) \le 3$.
  - **(b)** Suppose we maintain: (1) the spanning forest edges inside each cluster $C_i$ of size $O(z)$, and (2) an inter-cluster adjacency summary recording the number of non-tree edges between every pair of clusters $(C_i, C_j)$ for $1 \le i, j \le K$. Derive the worst-case time required to insert/delete a non-tree edge, split/merge a cluster when a tree edge is deleted, and scan the $K \times K$ inter-cluster table to find a replacement edge connecting the two halves of $T$.
  - **(c)** Optimize the cluster size parameter $z$ as a function of $m$ to balance the intra-cluster rebuild cost $O(z)$ against the inter-cluster scan cost $O((m/z)^2)$ (or $O(m/z)$ using 2-level hierarchy), deriving Frederickson's $O(\sqrt{m})$ update bound (and explain how Eppstein–Galil–Italiano–Nissenzweig 1997 sparsification reduces $O(\sqrt{m})$ to $O(\sqrt{n})$).

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
In a 1-level cluster decomposition with $K = \Theta(m/z)$ clusters, scanning all pairs of clusters across the tree cut takes $O(K^2) = O((m/z)^2)$ time, or if each cluster maintains a balanced tree over its incident non-tree edges grouped by target cluster, finding a replacement edge leaving a cut of $O(K)$ clusters takes $O(K + z) = O(m/z + z)$ time. Balancing $m/z = z$ gives $z = \Theta(\sqrt{m})$ and update time $O(\sqrt{m})$!
</details>

---

### Exercise 4: Cell-Probe Model & Fredman-Saks Chronogram Method
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove an $\Omega(\log n / \log(w))$ cell-probe lower bound for dynamic prefix sums using geometric epoch time stamps.
- **Audit Criteria**: Epoch information transfer and memory write cell tracking verified.
- **Statement**:
  In Yao's (1981) **Cell-Probe Model** with word size $w = \Omega(\log n)$ bits, all computation is free and complexity is measured solely by the number of $w$-bit memory cells read or written. Consider the **Dynamic Prefix Sums** problem over $\mathbb{F}_2$: maintain an array $A[1 \dots n] \in \{0, 1\}^n$ under `update(i, delta)` ($A[i] \leftarrow A[i] \oplus \delta$, taking at most $t_u$ cell probes) and `query(k)` (returning $\sum_{i=1}^k A[i] \bmod 2$, taking at most $t_q$ cell probes).
  Fredman and Saks (*STOC* 1989) introduced the **Chronogram Method** to prove $t_q = \Omega\left(\frac{\log n}{\log(w t_u)}\right)$:
  - **(a)** Partition a sequence of $n$ updates into $L$ geometrically decreasing **epochs** $E_L, E_{L-1}, \dots, E_1$, where epoch $E_r$ performs $n_r = \beta^r$ random updates positioned uniformly separated by stride $n / n_r$, with $\beta = (w t_u)^2$ and $L = \lfloor \log_\beta n \rfloor = \Theta\left(\frac{\log n}{\log(w t_u)}\right)$. Compute the maximum number of memory cells $C_{< r}$ that can be *written* by all updates in later epochs $E_{r-1}, \dots, E_1$ combined.
  - **(b)** At the end of epoch $1$, consider a uniformly random query index $k \in [n]$. Let $I_r$ be the conditional Shannon entropy (information) of the prefix sums in epoch $E_r$ conditioned on all updates in $E_{\ne r}$ and on the contents of all memory cells $C_{< r}$ written *after* epoch $E_r$. Using $|C_{< r}| \le t_u \sum_{j=1}^{r-1} \beta^j \le 2 t_u \beta^{r-1}$ cells of $w$ bits each, prove that after conditioning on $C_{< r}$, the remaining unresolved entropy of epoch $E_r$ is at least $n_r - w |C_{< r}| \ge \beta^r \left(1 - \frac{2 w t_u}{\beta}\right) \ge \frac{1}{2} \beta^r$ bits.
  - **(c)** Prove that to answer a random query $k \in [n]$ correctly, the query algorithm must probe at least one cell last written during epoch $E_r$ with constant probability $\Omega(1)$ for *each* $r \in \{1, \dots, L\}$, and sum over the $L$ disjoint epoch cell sets to establish $\mathbb{E}[\text{probes}] = \Omega(L) = \Omega\left(\frac{\log n}{\log(w t_u)}\right)$.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
Every memory cell has a unique timestamp $r \in \{1, \dots, L\}$ indicating the most recent epoch in which it was overwritten. Because sets of cells last written in different epochs $E_r$ are mutually disjoint, if a query must read $\Omega(1)$ cells from epoch $E_r$ in expectation for each $r \in \{1, \dots, L\}$, linearity of expectation immediately yields $t_q \ge \sum_{r=1}^L \Omega(1) = \Omega(L)$!
</details>

---

### Exercise 5: Patrascu's Lopsided Set Disjointness (LSD) Reduction
- **Difficulty**: `Level 2`
- **Problem Focus**: Reduce two-party communication complexity of LSD to dynamic data structure query/update operations.
- **Audit Criteria**: Space-time trade-off $t_u \cdot t_q$ / epoch communication lower bound established.
- **Statement**:
  In the **Lopsided Set Disjointness ($\text{LSD}(N, B)$)** two-party communication problem (Miltersen, Nisan, Safra, Wigderson 1998; Pătrașcu 2008), Alice holds a small subset $S \subseteq U$ of size $|S| = N$ from a universe of size $|U| = N \cdot B$, and Bob holds a larger subset $T \subseteq U$ of size $|T| \le N \cdot B$. They must decide whether $S \cap T = \emptyset$.
  - **(a)** Suppose a dynamic data structure $\mathcal{D}$ on $w$-bit words processes each update in $t_u$ cell probes and each query in $t_q$ cell probes. Consider an execution where Bob first initializes $\mathcal{D}$ with a batch of updates encoding $T$, and then Alice wishes to simulate $N$ queries encoding $S$ without having direct access to Bob's memory state. Show how Alice and Bob can simulate all $N$ queries together in $t_q$ communication rounds: in each round, Alice sends the $N$ memory addresses her $N$ queries wish to read next ($N w$ bits), and Bob replies with their $N$ cell contents ($N w$ bits), totaling $2 t_q N w$ bits.
  - **(b)** Now reverse the roles using the Chronogram epoch setup: suppose Bob has already executed all prior epochs, and Alice holds an epoch of $N_r$ updates (touching at most $N_r t_u$ memory cells), while Bob holds $N_q$ queries (each making $t_q$ probes). If $N_r t_u \ll N_q t_q$, why is it cheaper for Alice to simply send her $N_r t_u$ updated cells to Bob ($2 N_r t_u w$ bits), and how does Bob instead simulate his $N_q$ queries by only asking Alice for the cells in the intersection of his query probe paths and Alice's $N_r t_u$ written cells?
  - **(c)** Using Pătrașcu's communication lower bound that solving $\text{LSD}(N, B)$ requires either Alice to send $\Omega(N \log B)$ bits or Bob to send $\Omega(N B^{1 - o(1)})$ bits, derive the trade-off $t_q \log\left(\frac{w t_u}{t_q}\right) = \Omega(\log n)$ for dynamic range/reachability problems.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
In part (b), when Bob simulates $N_q$ queries against Alice's $N_r t_u$ dirty cells, in each of the $t_q$ probe steps of all $N_q$ queries, Bob checks which of his $N_q$ current probe addresses fall in Alice's dirty set. If on average each query reads $\delta$ cells from Alice's epoch, only $\delta N_q$ addresses intersect, which can be communicated using $\log \binom{N_q t_q}{\delta N_q}$ bits via a hash/bloom filter!
</details>

---

### Exercise 6: Dynamic Minimum Spanning Forest via HDT Levels
- **Difficulty**: `Level 2`
- **Problem Focus**: Maintain MSF under edge insertions and deletions with amortized $O(\log^4 n)$ update time.
- **Audit Criteria**: Replacement edge search restricted to level $\le \ell$ verified.
- **Statement**:
  Holm, de Lichtenberg, and Thorup (*J. ACM* 2001) extended their level-based dynamic connectivity algorithm to maintain the **Minimum Spanning Forest (MSF)** $F$ of a weighted graph $G = (V, E, w)$ in $O(\log^4 n)$ amortized time per edge insertion or deletion.
  - **(a)** **Cut & Cycle Optimality Characterization**: State the fundamental cut and cycle properties of an MSF $F$: (1) an edge $e \in E \setminus F$ belongs to the MSF after inserting $e$ iff $w(e) < \max_{f \in P_F(e)} w(f)$ along the tree path $P_F(e)$, and (2) when a tree edge $e \in F$ is deleted, splitting its tree into $T_u$ and $T_v$, the replacement MSF edge is $e^* = \arg\min \{w(e') : e' \in E \setminus F \text{ connects } T_u \text{ and } T_v\}$.
  - **(b)** **Modified HDT MSF Level Invariant**: Replace the unweighted spanning forest invariant with the **MSF Level Invariant**: for every non-tree edge $e \in E \setminus F$, its level $\ell(e)$ satisfies $\ell(e) \le \min_{f \in P_F(e)} \ell(f)$ (i.e., every cycle $C$ formed by $e$ and $P_F(e)$ has its maximum-weight edge $e$ at a level $\le$ all tree edges on $P_F(e)$). Prove that when a tree edge $e \in F$ at level $k$ is deleted, the lightest replacement edge $e^*$ crossing $(T_u, T_v)$ is guaranteed to reside at some level $i \le k$!
  - **(c)** **Decremental-to-Fully-Dynamic Reduction**: Explain why inserting a new edge $e$ with a small weight $w(e)$ can force the eviction of an existing tree edge $f \in F$ (turning an insertion into a tree-edge replacement!), and show how Henzinger–King / HDT batching of insertions via $O(\log n)$ binary-counter decremental MSF structures plus Top-Trees / Link-Cut Trees achieves $O(\log^4 n)$ amortized update time.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
In part (b), suppose for contradiction that the minimum-weight replacement edge $e^*$ crossing $(T_u, T_v)$ had level $\ell(e^*) = j > k = \ell(e)$. Before $e$ was deleted, the unique tree path $P_F(e^*)$ between the endpoints of $e^*$ had to pass through $e$ (since $e^*$ crosses the cut $(T_u, T_v)$ created by deleting $e$). By the MSF Level Invariant, $\ell(e^*) \le \min_{f \in P_F(e^*)} \ell(f) \le \ell(e) = k$, a contradiction!
</details>

---

### Exercise 7: Dynamic Transitive Closure & Matrix Multiplication Updates
- **Difficulty**: `Level 2`
- **Problem Focus**: Maintain directed reachability using Sankowski's randomized dynamic matrix inverse in $O(n^{1.407})$ time.
- **Audit Criteria**: Sherman-Morrison rank-1 update formula verified.
- **Statement**:
  Sankowski (*FOCS* 2004) reduced dynamic directed transitive closure (reachability) on an $n$-vertex directed graph $G = (V, E)$ to dynamically maintaining the matrix inverse $(I - X_G)^{-1}$ over a finite prime field $\mathbb{F}_p$.
  - **(a)** **Symbolic Adjacency Matrix & Reachability Characterization**: Define the $n \times n$ symbolic matrix $X_G$ where $(X_G)_{u, v} = x_{u, v}$ is an independent formal indeterminate if $(u, v) \in E$, and $0$ otherwise. Prove that in the formal power series ring, $(I - X_G)^{-1}$ exists as a rational/polynomial matrix (or nilpotent for DAGs, and via adjoint $\text{adj}(I - X_G) = \det(I - X_G)(I - X_G)^{-1}$ for general directed graphs) and that for any $u \ne v$:
    $$v \text{ is reachable from } u \text{ in } G \iff \big((I - X_G)^{-1}\big)_{u, v} \not\equiv 0$$
  - **(b)** **Schwartz–Zippel Randomized Instantiation**: Suppose we substitute each formal variable $x_{u, v}$ with an independent uniformly random element $r_{u, v} \in \mathbb{F}_p$ where $p = \Theta(n^{c+3})$ is prime. Since every cofactor of $I - X_G$ is a polynomial of total degree at most $n$, use the Schwartz–Zippel Lemma to prove that with probability at least $1 - n^{-c}$, $((I - R_G)^{-1})_{u, v} \ne 0 \pmod p$ for all reachable pairs $(u, v)$ simultaneously.
  - **(c)** **Sherman–Morrison Rank-1 Update Formula**: When a single directed edge $(u, v)$ is inserted or deleted, the matrix $M = I - R_G$ changes by a rank-1 perturbation $\Delta M = \alpha e_u e_v^T$. Derive the exact Sherman–Morrison formula expressing $(M + \alpha e_u e_v^T)^{-1}$ in terms of $M^{-1}$, verify that it requires $O(n^2)$ field operations per update and $O(1)$ per reachability query, and explain how lazy block-matrix multiplication updates reduce the update time to $O(n^{1.575})$ and $O(n^{1.407})$.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
For part (c), the Sherman–Morrison formula states that if $1 + \alpha e_v^T M^{-1} e_u = 1 + \alpha (M^{-1})_{v, u} \ne 0$, then:
$$(M + \alpha e_u e_v^T)^{-1} = M^{-1} - \frac{\alpha}{1 + \alpha (M^{-1})_{v, u}} (M^{-1} e_u) (e_v^T M^{-1})$$
Notice that $c = M^{-1} e_u$ is simply the $u$-th column of $M^{-1}$ and $r^T = e_v^T M^{-1}$ is the $v$-th row of $M^{-1}$, so their outer product $c r^T$ updates all $n^2$ entries in $O(n^2)$ time!
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Patrascu's Omega(log n) Unconditional Lower Bound for Dynamic Connectivity
- **Difficulty**: `Level 4`
- **Problem Focus**: Dissect Pătrașcu-Demaine (STOC 2004 / SODA 2006) proof that $\max(t_u, t_q) = \Omega(\log n)$.
- **Audit Criteria**: Geometric epoch argument and communication matrix information depth analyzed.
- **Statement**:
  Pătrașcu and Demaine (*STOC* 2004 / *SIAM J. Comput.* 2006) proved an unconditional $\Omega(\log n)$ cell-probe lower bound for dynamic connectivity in $n$-vertex graphs (even restricted to paths/forests), establishing that $t_q \log(t_u / t_q) = \Omega(\log n)$ and $t_u \log(t_q / t_u) = \Omega(\log n)$ in the Word RAM model with $w = \Theta(\log n)$-bit words.
  - **(a)** **Grid Permutation Graph Construction**: Construct the Pătrașcu–Demaine hard graph instance consisting of a $\sqrt{n} \times \sqrt{n}$ grid of vertices arranged in $B = \sqrt{n}$ columns $C_0, C_1, \dots, C_{B-1}$ of $k = \sqrt{n}$ vertices each. Between each adjacent pair of columns $(C_{i-1}, C_i)$, place a bipartite matching corresponding to a permutation $\pi_i \in S_k$. Prove that the graph is a disjoint union of $k = \sqrt{n}$ vertex-disjoint paths of length $B = \sqrt{n}$, and that replacing permutation $\pi_i$ with $\pi'_i$ requires $O(k) = O(\sqrt{n})$ edge updates.
  - **(b)** **Bit-Reversal Permutation Tree & Information Transfer**: Consider a complete binary tree $\mathcal{T}$ of $B = \sqrt{n}$ leaves where leaf $i \in \{1, \dots, B\}$ represents the permutation $\pi_i$ between column $C_{i-1}$ and $C_i$. Define the **Information Transfer $\text{IT}(v)$** across an internal node $v \in \mathcal{T}$ as the set of memory cells that are *written* during the leaf operations in the left subtree $\mathcal{T}_L(v)$ and subsequently *read* during the leaf operations in the right subtree $\mathcal{T}_R(v)$ (without being overwritten in between). Prove that every memory probe performed during the entire execution is counted in $\text{IT}(v)$ for at most **one** node $v \in \mathcal{T}$ (specifically, $v = \text{LCA}(\text{write\_leaf}, \text{read\_leaf})$)!
  - **(c)** **Entropy Lower Bound per Internal Node**: Ordering the updates and queries at the leaves of $\mathcal{T}$ according to the bit-reversal permutation (so that the updates in $\mathcal{T}_L(v)$ and queries in $\mathcal{T}_R(v)$ interleave across all blocks of $B$ columns), prove that for every node $v$ at depth $d$, the mutual information between the random permutations updated in $\mathcal{T}_L(v)$ and the connectivity queries executed in $\mathcal{T}_R(v)$ is $\Omega\left(\frac{B}{2^d} k \log k\right)$ bits. Summing $|\text{IT}(v)| \cdot w \ge \Omega\left(\frac{B}{2^d} k \log k\right)$ over all $2^d$ nodes at depth $d$ and across all $\frac{1}{2}\log_2 n$ depths of $\mathcal{T}$, deduce that total cell probes per operation is $\Omega(\log n)$!

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
In part (b), for any single read probe at leaf $\ell_R$ that reads a cell most recently written at leaf $\ell_W < \ell_R$, there is a *unique* lowest common ancestor $v = \text{LCA}(\ell_W, \ell_R)$ in $\mathcal{T}$ for which $\ell_W \in \mathcal{T}_L(v)$ and $\ell_R \in \mathcal{T}_R(v)$. Therefore, $\sum_{v \in \mathcal{T}} |\text{IT}(v)|$ is at most the total number of read probes in the entire execution!
</details>

---

### Exercise 9: Chuzhoy-Khanna Decremental Reachability Barrier
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze the decremental reachability barrier: why maintaining directed reachability under deletions is hard.
- **Audit Criteria**: DAG reachability vs. cycle contraction lower bounds verified.
- **Statement**:
  In **Decremental Single-Source Reachability (SSR)** and **Strongly Connected Components (SCC)**, edges are only deleted from an initial $n$-vertex, $m$-edge directed graph $G = (V, E)$.
  - **(a)** **Italiano's $O(m n)$ Total Time Algorithm on DAGs**: Suppose $G$ is a Directed Acyclic Graph (DAG) with source $s$. Maintain for each vertex $v \in V$ the count $\text{in\_reach}(v)$ of incoming edges $(u, v) \in E$ such that $u$ is currently reachable from $s$. When an edge $(u, v)$ is deleted from $G$ (and $u$ was reachable), decrement $\text{in\_reach}(v)$; if $\text{in\_reach}(v)$ drops to $0$, mark $v$ as unreachable and recursively delete/decrement all outgoing edges $(v, w)$. Prove using topological order that no cycle of false support can exist in a DAG, and prove that every edge $(u, v) \in E$ is inspected at most once when $u$ loses reachability, giving $O(m)$ total time for single-source reachability in a DAG (and $O(mn)$ for all-pairs reachability)!
  - **(b)** **Why Directed Cycles Break Italiano's Algorithm**: Construct a concrete directed graph containing a directed cycle $C = (v_1 \to v_2 \to v_3 \to v_1)$ reachable from $s$ exclusively via edge $(s, v_1)$ such that when $(s, v_1)$ is deleted, every vertex $v_i \in C$ still has $\text{in\_reach}(v_i) = 1 > 0$ from its predecessor on $C$, creating a "phantom self-supporting cycle." Explain how Roditty–Zwick (2008), Henzinger–Krinninger–Nanongkai (*FOCS* 2014), and Chechik et al. (*STOC* 2016) overcome this via randomized separator trees and $\tilde{O}(m \sqrt{n})$ total update time.
  - **(c)** **Conditional Combinatorial Barrier (Abboud & Vassilevska Williams, FOCS 2014)**: Prove via reduction from Boolean Matrix Multiplication (BMM) / Online Matrix-Vector Multiplication (OMv) that any combinatorial algorithm maintaining decremental All-Pairs Reachability in a general DAG requires $\Omega(n^{3 - o(1)})$ total time (or $\Omega(m n^{1 - o(1)})$ on sparse graphs) under the BMM / OMv hypothesis.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
In part (a), if a nonempty set $U$ of vertices in a DAG became unreachable from $s$ but every $v \in U$ still had $\text{in\_reach}(v) \ge 1$ from some predecessor $u \in U$, then picking the topologically first vertex $v^* \in U$ yields a contradiction because $v^*$ has no predecessors inside $U$!
</details>

---

### Exercise 10: Larsen's Information Transfer Tree for Dynamic Predecessor Search
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove the $\Omega(\log n / \log(w))$ lower bound using Larsen's cell-sampling technique.
- **Audit Criteria**: Entropy encoding of cell probes across query distributions verified.
- **Statement**:
  Pătrașcu and Thorup (*STOC* 2006) and Larsen (*FOCS* 2012) developed **Cell Sampling** and **Round Elimination** to prove tight cell-probe lower bounds for Static/Dynamic Predecessor Search and 2D Range Counting.
  - **(a)** **Cell Sampling Method (Panigrahy, Talwar, Wieder 2010; Larsen 2012)**: Suppose a data structure stores an $N$-bit database $X \in \{0, 1\}^N$ using $S$ memory cells of $w$ bits each, and answers every query $q \in \mathcal{Q}$ using at most $t_q$ cell probes. If we sample each memory cell independently with probability $p \in (0, 1)$ to form a random subset $C_{\text{samp}}$ of size $\approx p S$, what is the probability that a fixed query $q \in \mathcal{Q}$ is *completely resolved* by $C_{\text{samp}}$ (i.e., all $\le t_q$ cells probed by $q$ fall inside $C_{\text{samp}}$)?
  - **(b)** **Entropy / Encoding Argument**: By linearity of expectation, the expected number of queries in $\mathcal{Q}$ completely resolved by $C_{\text{samp}}$ is at least $|\mathcal{Q}| p^{t_q}$. Hence there exists a deterministic subset $C^* \subseteq [S]$ of size $|C^*| \le 2 p S$ that resolves a subset $\mathcal{Q}^* \subseteq \mathcal{Q}$ of at least $\frac{1}{2} |\mathcal{Q}| p^{t_q}$ queries. Explain how specifying the indices and contents of $C^*$ takes $\le 2 p S (w + \log_2 S)$ bits, and therefore why the joint conditional entropy $H(\{q(X)\}_{q \in \mathcal{Q}^*}) \le 2 p S (w + \log_2 S)$ bounds $t_q$ from below!
  - **(c)** **Application to Dynamic Range Counting (Larsen FOCS 2012)**: Combine Cell Sampling with the Chronogram epoch hierarchy (sampling cells written in epoch $r$ with probability $p_r = \frac{1}{(w t_u)^2}$) to prove that any dynamic 2D orthogonal range counting structure in $\mathbb{F}_2$ requires $t_q = \Omega\left(\left(\frac{\log n}{\log(w t_u)}\right)^2\right)$ cell probes per query!

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
In part (a), a query $q$ adaptive decision tree probes at most $t_q$ cells on input $X$: $c_1(X), c_2(X), \dots, c_{t_q}(X)$. Each of those $\le t_q$ distinct cells is included in $C_{\text{samp}}$ independently with probability $p$, so all of them are present in $C_{\text{samp}}$ with probability at least $p^{t_q}$!
</details>

---

### Exercise 11: Dynamic Subgraph Connectivity & Distance Oracles
- **Difficulty**: `Level 4`
- **Problem Focus**: Design a dynamic data structure answering distance queries under vertex failures in $O(d^2)$ time.
- **Audit Criteria**: Randomized hitting sets and distance preservers analyzed.
- **Statement**:
  In the **$f$-Fault-Tolerant / Emergency Vertex-Failure Distance Oracle** problem (Demetrescu, Thorup, Chowdhury, Ramachandran 2008; Duan & Pettie, *STOC* 2009 / *SODA* 2017; Chechik et al. 2012), we preprocess a graph $G = (V, E)$ so that given a set $F \subseteq V$ of $|F| \le f$ failed vertices and a query pair $(u, v)$, we can quickly report the shortest-path distance $d_{G \setminus F}(u, v)$.
  - **(a)** **Single Vertex-Failure ($f = 1$) Replacement Paths on Trees / DAGs**: For $f = 1$, suppose we want to know whether $v$ remains reachable from $s$ in $G \setminus \{x\}$. Using the **Lengauer–Tarjan Dominator Tree** $D_s$ rooted at $s$ (where $x$ is an ancestor of $v$ in $D_s$ iff *every* path from $s$ to $v$ in $G$ passes through $x$), prove that answering single-fault reachability queries `(s, v, failed=x)` reduces to a single constant-time $O(1)$ ancestor test in $D_s$ after $O(m \alpha(m, n))$ preprocessing!
  - **(b)** **Randomized Hitting Sets for Long Replacement Paths**: Suppose the shortest path between $u$ and $v$ in $G \setminus F$ has hop-length $\ge L$. If we sample a subset $S_L \subseteq V$ by picking each vertex independently with probability $p = \frac{c \ln n}{L}$ (so $|S_L| = \tilde{O}(n / L)$), prove that with probability $1 - n^{-c}$, $S_L$ hits at least one vertex on the shortest path in $G \setminus F$ without hitting any of the $f$ failed vertices $F$ (provided $L \gg f \ln n$ or by sampling a family of subsets avoiding $F$ via color-coding / $(n, f, L)$-universal sets).
  - **(c)** **Subgraph Connectivity under Vertex Updates (Chan, Pătrașcu, Roditty, FOCS 2008)**: In Dynamic Subgraph Connectivity, vertices are switched *active* or *inactive* online. By partitioning vertices into high-degree ($\deg(v) \ge m^{\alpha}$) and low-degree ($\deg(v) < m^{\alpha}$), derive the trade-off yielding $O(m^{2/3})$ (and improved $O(m^{4/5})$) update time per vertex state flip.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
In part (a), by definition of a dominator in a flow graph $(G, s)$, vertex $x$ dominates $v$ ($x \text{ dom } v$) iff every path from $s$ to $v$ contains $x$. The dominance relation forms a tree $D_s$ rooted at $s$. Recording DFS entry and exit timestamps `[in[u], out[u]]` on $D_s$ checks whether $x$ is an ancestor of $v$ via `in[x] <= in[v] <= out[x]` in $O(1)$ time!
</details>

---

### Exercise 12: Online Matrix-Vector Multiplication (OMv) Hardness
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that dynamic bipartite matching requires amortized $\Omega(n^{1 - \epsilon})$ update time under OMv.
- **Audit Criteria**: Fine-grained reduction from OMv to dynamic triangle counting verified.
- **Statement**:
  Henzinger, Krinninger, Nanongkai, and Saranurak (*STOC* 2015) introduced the **Online Boolean Matrix-Vector Multiplication (OMv) Conjecture**: given an $n \times n$ boolean matrix $M \in \{0, 1\}^{n \times n}$ (preprocessed in polynomial time) and a stream of $n$ boolean column vectors $v^{(1)}, \dots, v^{(n)} \in \{0, 1\}^n$ arriving one by one, computing the boolean product $M v^{(t)}$ before $v^{(t+1)}$ arrives requires $n^{3 - o(1)}$ total time.
  - **(a)** **Equivalence of OMv and $\text{OuMv}$ (Online Vector-Matrix-Vector)**: In the $\text{OuMv}$ problem, after preprocessing $M \in \{0, 1\}^{n \times n}$, a stream of $n$ vector pairs $(u^{(t)}, v^{(t)}) \in \{0, 1\}^n \times \{0, 1\}^n$ arrives online, and the algorithm must output the single bit $(u^{(t)})^T M v^{(t)} = \bigvee_{i, j} (u_i^{(t)} \wedge M_{i,j} \wedge v_j^{(t)})$. Prove that the OMv conjecture is equivalent to the conjecture that $\text{OuMv}$ requires $n^{3 - o(1)}$ total time (Hint: split an $n \times n$ OMv matrix into $n$ blocks of dimension $\sqrt{n} \times \sqrt{n}$).
  - **(b)** **Reduction from $\text{OuMv}$ to Partially Dynamic $s$-$t$ Reachability & Subgraph Connectivity**: Given $M \in \{0, 1\}^{n \times n}$, construct a 4-layer graph on $V = \{s\} \cup L \cup R \cup \{t\}$ where $|L| = |R| = n$, with static bipartite edges $\{(i, j) \in L \times R : M_{i,j} = 1\}$. Show how each online query $(u^{(t)}, v^{(t)})$ can be simulated using $2n$ edge insertions/deletions incident to $s$ and $t$ plus $1$ connectivity/reachability query between $s$ and $t$. Deduce that under OMv, no dynamic reachability or subgraph connectivity structure can achieve $O(n^{1-\epsilon})$ update time and $O(n^{2-\epsilon})$ query time simultaneously!
  - **(c)** **Reduction from $\text{OuMv}$ to Dynamic Maximum Bipartite Matching**: Modify the 4-layer gadget from part (b) by adding a perfect matching of size $n$ between $L$ and an auxiliary layer $L'$, and between $R$ and an auxiliary layer $R'$, such that the maximum matching size increases from $2n$ to $2n + 1$ (via an augmenting path of length $5$ from $s \to L \to R \to t$) if and only if $(u^{(t)})^T M v^{(t)} = 1$. Conclude that maintaining exact Maximum Bipartite Matching requires $\Omega(n^{1 - o(1)})$ amortized update time under OMv!

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
In part (c), start with $L$ matched to $L'$ via edges $(i, i')$ and $R$ matched to $R'$ via edges $(j, j')$ (a base matching $M_0$ of size $2n$). For query $(u, v)$, connect $s$ to $\{i' \in L' : u_i = 1\}$ and $t$ to $\{j' \in R' : v_j = 1\}$. Any augmenting path between the two free vertices $s$ and $t$ must have the form $s \to i' \to i \to j \to j' \to t$, which exists iff $u_i = 1, M_{i,j} = 1$, and $v_j = 1$!
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: Closing the Dynamic Connectivity Gap: O(log n) vs O(log^2 n)
- **Difficulty**: `Level 5`
- **Problem Focus**: Investigate whether dynamic connectivity can be solved in WORST-CASE $O(\log n)$ or amortized $O(\log n)$.
- **Audit Criteria**: Nanongkai et al. randomized polylog vs. deterministic bounds analyzed.
- **Statement**:
  A central research frontier in dynamic graph algorithms is closing the gap between Pătrașcu–Demaine's $\Omega(\log n)$ cell-probe lower bound and the best known upper bounds across four regimes: (1) Amortized Deterministic, (2) Amortized Randomized, (3) Worst-Case Randomized, and (4) Worst-Case Deterministic.
  - **(a)** **Amortized Randomized $O(\log n (\log \log n)^2)$ via Thorup (STOC 2000) and Huang–Qian–Saranurak–Wulff-Nilsen (2017–2023)**: Explain why HDT's $O(\log^2 n)$ amortized bound pays one $\log n$ factor for the number of levels and a second $\log n$ factor for ETT/splay tree operations at each level, and how Thorup (2000) and Wulff-Nilsen (*SODA* 2013) compressed the secondary factor to $O(\log^2 n / \log \log n)$ (deterministic) and $O(\log n (\log \log n)^2)$ (randomized amortized) using shortcut trees and approximate level capacities.
  - **(b)** **Worst-Case Randomized Polylogarithmic Breakthrough (Kapron, King, Mountjoy, SODA 2013)**: Why does HDT have $\Omega(m)$ **worst-case** update time (when a single tree-edge deletion triggers a cascade of $\Omega(m)$ non-tree edge promotions), and how did Kapron, King, and Mountjoy (*SODA* 2013) achieve the first $O(\log^5 n)$ **worst-case** randomized update time using **XOR-Trick $\ell_0$-Samplers** over vertex cut-set incidence vectors?
  - **(c)** **Deterministic Worst-Case Subpolynomial Barrier ($n^{o(1)}$)**: Summarize the Chuzhoy–Gao–Li–Nanongkai–Peng–Saranurak (*FOCS* 2020) deterministicexpander decomposition framework achieving $n^{o(1)}$ deterministic worst-case update time, and identify the exact mathematical obstacle preventing derandomization of Kapron–King–Mountjoy's $\ell_0$-cut-samplers into $O(\text{polylog } n)$ deterministic worst-case time.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
In part (b), assign each undirected edge $e = \{u, v\}$ a random/unique bit-identifier $\text{id}(e)$ (or $\ell_0$-sketch vector $\phi(e)$) and include $\phi(e)$ in the sketch of *both* endpoints $u$ and $v$. Then for any subtree $T_u$, the XOR sum over all vertices $x \in V(T_u)$ cancels every internal edge $e \subseteq V(T_u)$ ($\phi(e) \oplus \phi(e) = 0$) and leaves **only** the edges crossing the cut $(V(T_u), V \setminus V(T_u))$!
</details>

---

### Exercise 14: The Patrascu Omega(log^2 n) Cell-Probe Barrier
- **Difficulty**: `Level 5`
- **Problem Focus**: Examine why current cell-probe techniques cannot prove $\Omega(\log^2 n)$ lower bounds for ANY data structure.
- **Audit Criteria**: Higher-order communication complexity and tensor barriers evaluated.
- **Statement**:
  Prior to 2020, the highest unconditional cell-probe lower bound proved for *any* dynamic data structure problem was Larsen's (*FOCS* 2012) $\Omega((\log n / \log \log n)^2)$ bound for dynamic range counting, and for **decision** (1-bit output) dynamic problems, the barrier stood at $\Omega(\log n)$. Larsen, Weinstein, and Yu (*STOC* 2018) and Larsen (*FOCS* 2012) analyzed the structural barriers of Cell Sampling, Chronograms, and Communication Complexity.
  - **(a)** **Why Two-Party Communication Complexity Caps Out at $O(\log n)$**: In any reduction from a single two-party communication game (between one epoch of $N_r$ updates and a batch of $N_q$ queries), Alice's entire epoch state can be trivially communicated by sending the memory addresses and contents of the $N_r t_u$ cells she wrote, which takes $O(N_r t_u w)$ bits, or Bob can send the $N_q$ query inputs in $O(N_q \log n)$ bits. Prove that a single communication game can *never* yield a lower bound better than $\max(t_u, t_q) = \Omega(\log n)$ when $w = \Theta(\log n)$.
  - **(b)** **Why Chronogram + Cell Sampling Reaches $\Omega((\log n / \log \log n)^2)$ for $w$-bit Outputs but Stalls on $1$-bit Decision Problems**: In Larsen's (*FOCS* 2012) proof for Dynamic 2D Range Counting, each query outputs a $w = \Theta(\log n)$-bit count (or $\log n$ independent bits), contributing $\Omega(\log n)$ bits of entropy per query in the cell-sampling encoding inequality $N_q p^{t_q} \cdot H(\text{output}) \le p S w$. Show algebraically why replacing a $\Theta(\log n)$-bit output with a $1$-bit decision output ($H(\text{output}) \le 1$) loses a $\frac{\log n}{\log \log n}$ factor in the cell-sampling inequality!
  - **(c)** **Peak-to-Average & Simulation Barriers (Larsen–Weinstein–Yu STOC 2018)**: Explain how Larsen, Weinstein, and Yu (*STOC* 2018) bypassed the 1-bit barrier to prove the first $\tilde{\Omega}(\log^{1.5} n)$ cell-probe lower bound for a boolean decision problem (DynamicReachability / XOR-Pointer-Chasing) using **Cell-Probe Mercurial / Non-Adaptive Simulation**, and why proving $\Omega(\log^2 n)$ for Dynamic Connectivity remains beyond known information-transfer techniques.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
In part (b), in the Chronogram + Cell Sampling equation for epoch $r$ with $N_r$ updates ($S_r = N_r t_u$ written cells) and $N_q = N_r$ queries, the resolved query information is $\approx N_r p^{t_q(r)} \cdot b$, where $b$ is the output bit-length per query, and the sample description cost is $p N_r t_u w$. Requiring $N_r p^{t_q(r)} b \le p N_r t_u w \implies p^{t_q(r)-1} \le \frac{t_u w}{b}$. If $b = \Theta(w)$, choosing $p = 1/\text{poly}(t_u)$ forces $t_q(r) = \Omega\left(\frac{\log n}{\log \log n}\right)$ *per epoch*; if $b = 1$, $t_u w / b \ge w$, so $p = 1/w^2$ only gives $t_q(r) = \Omega(1)$ per epoch!
</details>

---

### Exercise 15: Adversarially Robust Dynamic Graph Algorithms
- **Difficulty**: `Level 5`
- **Problem Focus**: Audit the Chuzhoy et al. (STOC 2020) framework defending against adaptive adversaries who choose graph updates based on past query answers.
- **Audit Criteria**: Differential privacy and deterministic derandomization analyzed.
- **Statement**:
  Classical randomized dynamic algorithms (such as Kapron–King–Mountjoy $\ell_0$-sketch connectivity or Baswana–Gupta–Sen dynamic spanners) assume an **oblivious adversary** whose graph update sequence $(u_1, u_2, \dots, u_T)$ is fixed independent of the algorithm's internal random coins. Against an **adaptive adversary** who sees the output of queries (e.g., witnessing which spanning forest edges $F$ are maintained) and chooses the next edge deletion based on those outputs, oblivious guarantees collapse!
  - **(a)** **Explicit Adaptive Attack on Kapron–King–Mountjoy / Oblivious Spanning Forest Samplers**: Suppose a randomized dynamic connectivity algorithm maintains a spanning forest $F$ sampled using internal randomness $R$, and outputs the tree path or spanning forest edges to the user. Show how an adaptive adversary can query the spanning forest, identify the exact $n - 1$ tree edges in $F$ (or reconstruct the secret random hash seed of the $\ell_0$-sketch in $O(w \log n)$ queries via Gaussian elimination over $\mathbb{F}_2$), and then force the algorithm to fail or spend $\Omega(m)$ time on every subsequent step!
  - **(b)** **Differential Privacy & Bounded Leakage Defense (Hassidim, Kaplan, Mansour, Matias, Stemmer, NeurIPS 2020)**: Suppose a randomized dynamic/streaming algorithm accesses its internal random state only through a $(\epsilon, \delta)$-Differentially Private mechanism with respect to the query sequence. Using the **Adaptive Composition Theorem of Differential Privacy** ($k$ adaptive interactions degrade privacy by $O(\sqrt{k} \epsilon)$) and Bassily et al.'s Generalization Theorem, derive how running $\lambda = \tilde{O}(\sqrt{T})$ independent copies of an oblivious algorithm defends against $T$ adaptive queries.
  - **(c)** **Deterministic / Expander-Hierarchy Defense (Nanongkai, Saranurak, Wulff-Nilsen FOCS 2017; Chuzhoy et al. STOC/FOCS 2020)**: Explain why any **deterministic** dynamic algorithm (or an algorithm whose output is canonical/unique, such as boolean connectivity answers `connected(u, v)`) leaks zero internal randomness on boolean connectivity queries unless the adversary observes non-unique witness structures, and how dynamic **Expander Decomposition** maintains a hierarchy of $\phi$-expanders under adaptive edge deletions in $m^{o(1)}$ worst-case time per deletion.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
In part (a), if a linear sketch $S = A \cdot x \pmod 2$ of dimension $k = O(\log^2 n)$ is used to sample cut edges, each revealed cut edge $e$ that was uniquely recovered from $S$ gives the adversary linear constraints on the secret random matrix $A$; after $O(k \log n)$ adaptive queries, the adversary knows $\ker(A)$ and can insert/delete a set of edges $E'$ whose indicator vector lies in $\ker(A)$, making $A \cdot \mathbf{1}_{E'} = 0$ so the sketch falsely reports an empty cut!
</details>

---
