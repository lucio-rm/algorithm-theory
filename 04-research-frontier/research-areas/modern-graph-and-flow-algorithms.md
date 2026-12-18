# Research Frontier 1: Modern Graph and Flow Algorithms (`modern-graph-and-flow-algorithms.md`)

**Stage**: `04 — Research Frontier & PhD Preparation`  
**Area**: Continuous & Combinatorial Graph Optimization, Network Flows, Shortest Paths, and Dynamic Graph Maintenance  
**Verification Cutoff Date**: November 3, 2026

---

## 1. What Problem Is Being Studied?

Modern graph algorithm research investigates whether fundamental optimization problems on directed and undirected weighted graphs $G = (V, E)$ with $n = |V|$ vertices and $m = |E|$ edges can be solved in **near-linear time** $\tilde{O}(m) = O(m \text{ polylog } n)$ or **almost-linear time** $O(m^{1+o(1)})$, and even **sub-logarithmic overhead per edge** in comparison-based settings. Five core canonical problems anchor this frontier:

1. **Exact Minimum-Cost Flow (and Maximum Flow / Transshipment)**: Given a directed graph $G = (V, E)$, a vertex demand vector $d \in \mathbb{Z}^V$ with $\sum_{v \in V} d_v = 0$, lower and upper edge capacity bounds $\ell, u \in \mathbb{Z}^E$ ($\|\ell\|_\infty, \|u\|_\infty \le U$), and edge costs $c \in \mathbb{Z}^E$ ($\|c\|_\infty \le C$), find a feasible flow $f \in \mathbb{R}^E$ satisfying:
   $$\min_{f \in \mathbb{R}^E} c^\top f \quad \text{subject to} \quad B^\top f = d, \quad \ell_e \le f_e \le u_e \quad \forall e \in E,$$
   where $B \in \{-1, 0, +1\}^{E \times V}$ is the signed edge-vertex incidence matrix. This single linear program generalizes $s$-$t$ Maximum Flow, Bipartite Maximum-Weight Matching, Negative-Weight Single-Source Shortest Paths (with integer weights), and Minimum-Cost Circulation.
2. **Negative-Weight Single-Source Shortest Paths (SSSP)**: Given a directed graph $G = (V, E, w)$ with potentially negative edge weights $w: E \to \mathbb{R}$ (or $w: E \to \mathbb{Z}_{\ge -W}$) and a source $s \in V$, either detect a negative-weight cycle reachable from $s$ or compute shortest-path distances $\text{dist}_G(s, v)$ for all $v \in V$.
   - **Integer-Weight Regime**: $w(e) \in \{-W, \dots, \infty\}$, where logarithmic dependence $\log W$ is permitted (weakly polynomial time).
   - **Real-Weight Regime**: $w(e) \in \mathbb{R}$, where only additions and comparisons of edge weights are permitted (**strongly polynomial time** in the comparison-addition model, independent of $W$).
3. **Directed Non-Negative Real-Weight SSSP Beyond the Sorting Barrier**: Given a directed graph $G = (V, E, w)$ with $w: E \to \mathbb{R}_{\ge 0}$ in the comparison-addition model, compute $\text{dist}_G(s, v)$ for all $v \in V$ without sorting all $n$ vertices by distance from $s$, beating the classical $\Omega(m + n \log n)$ priority-queue lower bound when $m = o(n \log n)$.
4. **Universal Optimality of Shortest-Path Ordering**: Design a comparison-addition algorithm for non-negative SSSP and distance-ordering whose runtime on *every* fixed graph topology $G$ matches the minimum worst-case complexity achievable by *any* algorithm tailored specifically to $G$.
5. **Deterministic Minimum Cut and Decremental Graph Optimization**: Compute global weighted minimum cuts deterministically in near-linear time $\tilde{O}(m)$, and maintain approximate shortest paths and min-cost flows under adversarial or oblivious edge deletions in $m^{1+o(1)}$ total update time.

---

## 2. Why Is It Difficult?

Each of these problems confronts a formidable structural barrier that stood for 40 to 70 years:

- **Global Coupling vs. Local Updates in Network Flows**: In directed graphs, pushing flow along a path reverses residual orientations. Classical augmenting-path algorithms can send only limited flow per iteration before residual distances change, while continuous $\ell_2$-Interior Point Methods (IPMs) require $\tilde{O}(\sqrt{m})$ Newton steps because the $\ell_2$ Hessian barrier changes rapidly across $m$ coordinates. Reducing the number of iterations to $m^{o(1)}$ eats into per-step work unless each step can be solved in $m^{o(1)}$ amortized time via a dynamic data structure; Conversely, taking $\tilde{O}(m)$ steps requires each step to be sparse (updating only $m^{o(1)}$ edges) and dynamically maintainable against adaptive changes.
- **Asymmetry of Directed Graphs and Non-Spectrality**: For undirected graphs, the graph Laplacian $L = B^\top W B$ is symmetric positive semidefinite, enabling Spielman-Teng (2004) spectral sparsification and preconditioned conjugate gradient in $\tilde{O}(m)$ time. Directed graphs lack a symmetric Laplacian that captures directed reachability and negative edge costs without blowing up condition numbers or losing combinatorial path structure.
- **The Bellman-Ford $O(mn)$ Real-Weight Wall (1958–2024)**: When edge weights are arbitrary real numbers $w(e) \in \mathbb{R}$, bit-scaling and $\ell_1$-IPMs fail because $\log W$ can be unbounded or undefined in the comparison-addition model. A single negative edge can cascade distance updates across an $\Omega(n)$-hop path, and until Fineman (STOC 2024), no algorithm improved upon Bellman-Ford's $O(mn)$ bound for general sparse graphs.
- **The Dijkstra $\Omega(m + n \log n)$ Sorting Barrier (1959–2025)**: Because Dijkstra's algorithm extracts vertices in monotonically non-decreasing order of $\text{dist}(s, v)$, it implicitly sorts the $n$ distances. Any algorithm that visits vertices in exact increasing order of distance must perform $\Omega(n \log n)$ comparisons even when $m = O(n)$. Breaking $O(m + n \log n)$ on sparse directed graphs requires relaxing vertices *out of order* without suffering exponential Bellman-Ford re-relaxation cascades.

---

## 3. Which Classical Paradigms Are Insufficient?

| Classical Paradigm (Stages 00–02) | Best Classical Complexity | Why It Hits a Structural Wall |
| :--- | :--- | :--- |
| **Augmenting Paths & Blocking Flows** (Ford-Fulkerson 1956, Dinic 1970, Goldberg-Rao 1998) | $O(m \min(m^{1/2}, n^{2/3}) \log(n^2/m) \log U)$ | Each blocking flow phase takes $O(m)$ time, and residual distance increases by only $1$ per phase up to $O(\sqrt{m})$ or $O(n^{2/3})$ phases before switching to unit-capacity bounds. |
| **Classical $\ell_2$-Interior Point Methods & Electrical Flows** (Karmarkar 1984, Daitch-Spielman 2008, Lee-Sidford 2014) | $\tilde{O}(m\sqrt{n} \log^{O(1)} U)$ or $\tilde{O}(m + n^{1.5})$ | Each Newton step minimizes a quadratic approximation $\Delta f^\top H \Delta f + g^\top \Delta f$ subject to $B^\top \Delta f = 0$. The $\ell_2$ barrier requires $\tilde{\Omega}(\sqrt{m})$ or $\tilde{\Omega}(\sqrt{n})$ iterations, and solving each electrical flow from scratch costs $\tilde{O}(m)$, giving $\tilde{O}(m^{1.5})$ unless inverse maintenance is used. |
| **Dynamic Programming / Bellman-Ford & Johnson Potentials** (Bellman 1958, Ford 1956, Gabow-Tarjan 1989) | $O(mn)$ strongly polynomial; $\tilde{O}(m\sqrt{n}\log W)$ bit-scaling | Bellman-Ford relaxes all $m$ edges across $n-1$ hops. Bit-scaling halves the negativity per scale in $\log W$ rounds, but each scale still requires $O(\sqrt{n})$ phases of Dijkstra/blocking flows unless graphs are decomposed into low-diameter pieces. |
| **Greedy Priority-Queue Extraction** (Dijkstra 1959, Fredman-Tarjan 1987 Fibonacci Heaps) | $O(m + n \log n)$ comparison-addition | Maintaining a total order on the frontier of discovered vertices forces $\Omega(n \log n)$ comparisons by the decision-tree lower bound for sorting. |

---

## 4. What New Techniques Are Being Developed?

### 4.1 $\ell_1$-Interior Point Methods and Dynamic Min-Ratio Cycle Maintenance (Chen et al., FOCS 2022)
Instead of taking $\tilde{O}(\sqrt{m})$ dense $\ell_2$ Newton steps, **Chen, Kyng, Liu, Peng, Probst Gutenberg, and Sachdeva (FOCS 2022)** switch to a **potential-reduction $\ell_1$-Interior Point Method** that takes $\tilde{O}(m)$ steps, where *each step* solves a **Minimum-Ratio Cycle** problem:
$$\min_{\Delta f : B^\top \Delta f = 0} \frac{g^\top \Delta f}{\|W \Delta f\|_1}$$
for a gradient vector $g \in \mathbb{R}^E$ and diagonal weight matrix $W \in \mathbb{R}_{\ge 0}^{E \times E}$.
- **Why $\ell_1$ Changes Everything**: Unlike an $\ell_2$ electrical flow (which spreads circulation across all cycles in the graph), the $\ell_1$ min-ratio cycle is optimized by a single simple cycle or a sparse circulation, and an $m^{-o(1)}$-approximate min-ratio cycle suffices to decrease the potential function by $\Omega(m^{-o(1)})$ per step!
- **Dynamic Tree-Chain Hierarchy**: Because $g$ and $W$ change in only $\tilde{O}(1)$ coordinates on average per step (via stability bounds of the $\ell_1$-IPM), the authors maintain an approximate min-ratio cycle dynamically in $m^{o(1)}$ amortized time per step using a $d = O(\sqrt{\log m / \log \log m})$-level hierarchy of **low-stretch spanning trees (LSSTs)** combined with $j$-trees and core graphs, routing tree-chain cycles with low congestion.
- **Handling Adaptive Adversaries via Routing Rebuild Games**: Since the next IPM step depends on the cycle returned by the randomized dynamic data structure, the IPM acts as an **adaptive adversary**. Chen et al. overcome this by proving that whenever a hidden tree edge accumulates too much congestion (causes a failure), the witness circulation reveals a dense cut structure, forcing a localized rebuild in a potential-bounded game.

### 4.2 Low-Diameter Decompositions (LDD) and Expander Routing for Negative Weights (Bernstein, Nanongkai & Wulff-Nilsen, FOCS 2022)
To compute negative-weight SSSP in $\tilde{O}(m \log^8 n \log W)$ time without IPM machinery, **Bernstein, Nanongkai, and Wulff-Nilsen (FOCS 2022)** combine weight scaling with a **Directed Low-Diameter Decomposition** on the non-negative part of the graph:
1. By scaling weights and adding a small uniform shift, every negative edge has weight at least $-1$ while cycles have non-negative weight.
2. Using randomized ball-growing in both out-trees and in-trees, they cut a set of edges $E_{\text{rem}}$ such that each Strongly Connected Component (SCC) of $G \setminus E_{\text{rem}}$ has small weak diameter, and every path uses few negative edges in $E_{\text{rem}}$ in expectation.
3. Alternating between **Dijkstra inside SCCs** (where negative edges are eliminated recursively) and a single **Bellman-Ford step across DAG edges and $E_{\text{rem}}$** computes Johnson potentials in $O(\text{polylog } n)$ phases per bit-scale.

### 4.3 Betweenness Reduction and Hop Reducers for Real Negative Weights (Fineman, STOC 2024)
When $w: E \to \mathbb{R}$, bit-scaling is impossible. **Fineman (STOC 2024)** breaks the $O(mn)$ barrier in $\tilde{O}(m n^{8/9})$ time by defining a new structural progress measure on the set of $k$ negative vertices/edges:
- **Betweenness**: Two vertices $u, v$ have $(h, b)$-betweenness $b$ if there are $b$ negative vertices $x$ such that $\text{dist}^h(u, x) + \text{dist}^h(x, v) < 0$ (where $\text{dist}^h$ denotes $h$-hop shortest path distance).
- **Iterative Potential Reweighting**: Fineman constructs two complementary randomized tools:
  1. When negative edges are "spread out" (low betweenness), a **Hop Reducer** contracts paths of negative edges so that an $r$-hop Bellman-Ford-Dijkstra hybrid eliminates $\Omega(r)$ negative edges in $\tilde{O}(mr)$ time.
  2. When negative edges are "clustered" (high betweenness), sampling a small subset of vertices and computing $h$-hop distances yields a price function $\phi: V \to \mathbb{R}$ that reduces the betweenness of all pairs by a polynomial factor without creating new negative edges. Balancing these phases yields $\tilde{O}(m k^{8/9}) = \tilde{O}(m n^{8/9})$.

### 4.4 Frontier Reduction and Partial-Order Bucketing (Duan, Mao, Mao, Shu & Yin, STOC 2025)
To beat $\Omega(m + n \log n)$ on directed graphs with non-negative real weights, **Duan, Mao, Mao, Shu, and Yin (STOC 2025)** observe that Dijkstra's algorithm maintains a "frontier" $S$ of candidate vertices and repeatedly extracts the global minimum $\arg\min_{v \in S} d[v]$. If $|S| \approx n$, each extraction costs $\Theta(\log n)$.
- **Frontier Reduction via Local Bellman-Ford Steps**: Instead of finding the single closest vertex in $S$, if we want to identify the $k$ closest vertices among a frontier $S$, any shortest path containing more than $t$ vertices from $S$ must pass through a "heavy" pivot vertex $u \in S$ whose shortest-path subtree contains $\ge t$ vertices.
- Running $t$ rounds of unweighted Bellman-Ford relaxations from $S$ resolves all vertices whose shortest paths contain $< t$ frontier vertices, while shrinking the active frontier that requires priority-queue sorting to at most $|S|/t$ pivots! Recursively layering this divide-and-conquer frontier reduction across $O(\log^{1/3} n)$ levels achieves deterministic $O(m \log^{2/3} n)$ time in the comparison-addition model.

---

## 5. What Has Actually Been Proven?

### Theorem 1.1 (Almost-Linear-Time Minimum-Cost Flow — Chen, Kyng, Liu, Peng, Probst Gutenberg & Sachdeva, FOCS 2022)
*Given a directed graph $G = (V, E)$ with $n$ vertices, $m$ edges, integer demands $d \in \mathbb{Z}^V$, integer capacities $\ell, u \in \mathbb{Z}^E$ bounded by $U$, and integer costs $c \in \mathbb{Z}^E$ bounded by $C$, there is a randomized Las Vegas algorithm that computes an exact minimum-cost flow (or certifies infeasibility) in time:*
$$O\left(m^{1+o(1)} \log U \log C\right) = m \cdot \exp\left(O\left(\log^{7/8} m \cdot \log \log m\right)\right) \log U \log C$$
*with high probability $1 - n^{-c}$.*
- **Follow-up Refinements (2023–2026)**: Brand, Chen, Kyng, Liu, Peng, Probst Gutenberg, Sachdeva & Sidford (FOCS 2023) obtained a deterministic $m^{1+o(1)}$ min-cost flow algorithm; Jan van den Brand, Li Chen, Rasmus Kyng, Yang P. Liu, Simon Meierhans, Maximilian Probst Gutenberg, and Sushant Sachdeva (FOCS 2024, `arXiv:2407.10830`) extended the framework to **decremental graphs**, maintaining $(1+\epsilon)$-approximate shortest paths, max-flow, and min-cost flows under edge deletions in $m^{1+o(1)}$ total time.

### Theorem 1.2 (Near-Linear-Time Integer Negative-Weight SSSP — Bernstein, Nanongkai & Wulff-Nilsen, FOCS 2022)
*Given a directed graph $G = (V, E)$ with integer edge weights $w: E \to \{-W, \dots, \infty\}$ ($W \ge 2$) and source $s \in V$, there is a randomized Las Vegas algorithm that computes shortest-path distances from $s$ (or outputs a negative cycle) in time $O(m \log^8 n \log W)$ with high probability (subsequently refined to $O(m \log^2 n \log(nW) \log \log n)$ by Bringmann, Cassis & Fischer, FOCS 2023).*

### Theorem 1.3 (Sub-Cubic / Sub-Bellman-Ford Real Negative-Weight SSSP — Fineman, STOC 2024)
*Given a directed graph $G = (V, E)$ with arbitrary real edge weights $w: E \to \mathbb{R}$ and $k \le n$ negative-weight edges, there is a randomized Las Vegas algorithm in the comparison-addition model that computes valid Johnson potentials (or finds a negative cycle) in $\tilde{O}(m k^{8/9}) \subseteq \tilde{O}(m n^{8/9})$ expected time.*

### Theorem 1.4 (Deterministic Near-Linear-Time Weighted Minimum Cut — Henzinger, Li, Rao & Wang, SODA 2024)
*Given an undirected weighted graph $G = (V, E, w)$, there is a deterministic algorithm that computes the exact global minimum cut in $\tilde{O}(m)$ time, fully derandomizing Karger's (STOC 1996 / J. ACM 2000) near-linear-time randomized tree-packing algorithm via deterministic expander decompositions and local cluster tree packings.*

### Theorem 1.5 (Universal Optimality of Dijkstra — Haeupler, Hladík, Rozhoň, Tarjan & Tetěk, FOCS 2024)
*When equipped with a priority queue satisfying the working-set property (insertions in $O(1)$ amortized time and extract-min of element $x$ in $O(1 + \log w(x))$ time, where $w(x)$ is the number of elements inserted after $x$ and still present), Dijkstra's algorithm is **universally optimal** for both computing shortest-path distances and ordering vertices by distance across every fixed graph topology $G$ in the comparison-addition model.*

### Theorem 1.6 (Breaking the Sorting Barrier for Directed SSSP — Duan, Mao, Mao, Shu & Yin, STOC 2025)
*In the comparison-addition model, given any directed graph $G = (V, E)$ with non-negative real edge weights $w: E \to \mathbb{R}_{\ge 0}$ and source $s \in V$, there is a deterministic algorithm that computes exact shortest-path distances $\text{dist}_G(s, v)$ for all $v \in V$ in time:*
$$O\left(m \log^{2/3} n\right).$$
*In particular, for sparse directed graphs with $m = O(n)$, this runs in $O(n \log^{2/3} n) = o(n \log n)$ time, strictly beating the $\Omega(m + n \log n)$ sorting barrier of full-ordering Dijkstra.*

---

## 6. What Remains Unresolved?

1. **True Near-Linear Time $\tilde{O}(m \text{ polylog } n)$ for Exact Maximum Flow and Minimum-Cost Flow**: Can the subpolynomial factor $m^{o(1)} = \exp(O(\log^{7/8} m \log \log m))$ in Chen et al. (FOCS 2022) be replaced by $\text{polylog}(n)$? Achieving $\tilde{O}(m)$ requires eliminating the multi-level low-stretch tree / $j$-tree recursion where each level incurs a constant-factor congestion blowup, or returning to an $\ell_2$-IPM with $\tilde{O}(m)$-time dynamic inverse maintenance.
2. **Strongly Polynomial Maximum-Cost / Minimum-Cost Flow in Almost-Linear Time**: Can Minimum-Cost Flow with arbitrary real costs and capacities be solved in $O(m^{1+o(1)})$ strongly polynomial time (eliminating $\log U \log C$), improving Tardos's (1985) $\text{poly}(n, m)$ and Orlin's (1993) $O(m \log n (m + n \log n))$ bounds?
3. **Near-Linear Time $\tilde{O}(m)$ for Real-Weight Negative SSSP**: Fineman's STOC 2024 bound is $\tilde{O}(mn^{8/9})$ (subsequently improved to $\tilde{O}(mn^{4/5})$ by Huang, Jin & Quanrud, FOCS 2025 / SODA 2026). Can strongly polynomial negative-weight SSSP be solved in $\tilde{O}(m)$ time, matching the integer-weight bound of Bernstein, Nanongkai & Wulff-Nilsen (FOCS 2022)?
4. **Deterministic $O(m)$-Time Directed Non-Negative SSSP**: Does there exist a deterministic $O(m)$-time comparison-addition algorithm for directed non-negative real-weight SSSP (eliminating the $\log^{2/3} n$ factor of Duan et al. STOC 2025), matching Thorup's (1999) $O(m)$ Word-RAM undirected integer-weight bound and Pettie-Ramachandran's optimal undirected hierarchy?
5. **Fully Dynamic Exact Maximum Flow and All-Pairs Shortest Paths**: While decremental min-cost flow is now solvable in $m^{1+o(1)}$ total time (Chen et al. STOC 2026), fully dynamic exact $s$-$t$ max-flow with $m^{o(1)}$ worst-case update time is conditionally ruled out by the Online Matrix-Vector (OMv) conjecture unless amortized or restricted.

---

## 7. Which Lower Bounds or Barriers Are Known?

- **The Sorting Lower Bound for Distance Ordering ($\Omega(m + n \log n)$)**: Any comparison-addition algorithm that outputs vertices in sorted order of $\text{dist}(s, v)$ requires $\Omega(m + n \log n)$ operations, because connecting $s$ to $n$ isolated vertices with edge weights $x_1, \dots, x_n$ sorts the array. Notice how **Duan et al. (STOC 2025)** circumvent this: their algorithm computes the *numerical distance labels* $d[v] = \text{dist}(s, v)$ for all $v \in V$ in $O(m \log^{2/3} n)$ time *without* outputting the sorted permutation of vertices!
- **Fine-Grained Barriers for All-Pairs Problems (APSP and OMv Conjectures)**:
  - Under the **APSP Conjecture** (Stage 02.11), computing All-Pairs Shortest Paths or detecting a Negative Triangle in a weighted graph with weights in $[-W, W]$ requires $n^{3-o(1)}$ time on dense graphs. Notice that Negative-Weight SSSP in $\tilde{O}(m \log W)$ does *not* violate APSP: Negative Triangle reduces to a constant number of negative edges only if one can avoid creating negative cycles, whereas Negative-Weight SSSP simply stops as soon as *any* negative cycle is found!
  - Under the **OMv Conjecture** (Henzinger, Krinninger, Nanongkai & Saranurak, STOC 2015), maintaining exact $s$-$t$ reachability or shortest paths in a fully dynamic directed graph requires $m^{1/2-o(1)}$ or $n^{1-o(1)}$ amortized update time per operation.

---

## 8. What Assumptions Are Required?

When reading modern graph papers, carefully distinguish four orthogonal model assumptions:

1. **Word RAM vs. Comparison-Addition (Real RAM) Model**:
   - Chen et al. (FOCS 2022) and Bernstein et al. (FOCS 2022) require **integer capacities/weights** bounded by $U, C, W = 2^{\text{poly}(n)}$ and use bit-level scaling / word operations.
   - Fineman (STOC 2024), Haeupler et al. (FOCS 2024), and Duan et al. (STOC 2025) operate in the **comparison-addition model** on arbitrary real numbers $w(e) \in \mathbb{R}$, performing only $w(e_1) + w(e_2)$ and $w(e_1) < w(e_2)$.
2. **Directed vs. Undirected Graphs**:
   - Undirected SSSP admits linear-time $O(m)$ integer Word-RAM algorithms (Thorup 1999) and randomized $O(m \sqrt{\log n \log \log n})$ comparison-addition algorithms (Duan, Mao, Shu & Yin, FOCS 2023) because undirected edge weights are symmetric ($w(u,v) = w(v,u)$), enabling hierarchy bucketing without back-edge traps.
   - Directed SSSP cannot use symmetric component hierarchies, which is why Fineman (2024) and Duan et al. (2025) required entirely new asymmetric hop/frontier reductions.
3. **Oblivious vs. Adaptive Adversaries in Dynamic Subroutines**:
   - An internal data structure used inside an iterative optimization loop (like an IPM or multiplicative weights update) faces an **adaptive adversary** because the next query depends on the previous output. It must either be deterministic (Brand et al. FOCS 2023; Henzinger et al. SODA 2024) or use adaptive-safe randomized rebuilding (Chen et al. FOCS 2022).

---

## 9. Most Important Recent Papers (2022–2026)

| Paper & Authors | Venue & Year | Identifier (DOI / arXiv) | Status | Core Result |
| :--- | :--- | :--- | :--- | :--- |
| **L. Chen, R. Kyng, Y. P. Liu, R. Peng, M. Probst Gutenberg & S. Sachdeva**, *Maximum Flow and Minimum-Cost Flow in Almost-Linear Time* | FOCS 2022 (Best Paper) / *J. ACM* | `DOI:10.1109/FOCS54457.2022.00064` / `arXiv:2203.00671` | Peer-Reviewed Conference & Journal | Exact min-cost flow and max flow in $O(m^{1+o(1)} \log U \log C)$ time via $\ell_1$-IPM and dynamic min-ratio cycles on tree-chain hierarchies. |
| **A. Bernstein, D. Nanongkai & C. Wulff-Nilsen**, *Negative-Weight Single-Source Shortest Paths in Near-Linear Time* | FOCS 2022 (Best Paper) / *CACJM* | `DOI:10.1109/FOCS54457.2022.00063` / `arXiv:2203.03456` | Peer-Reviewed Conference | Combinatorial $\tilde{O}(m \log^8 n \log W)$ integer negative-weight SSSP via directed low-diameter decompositions and scaling. |
| **J. T. Fineman**, *Single-Source Shortest Paths with Negative Real Weights in $\tilde{O}(mn^{8/9})$ Time* | STOC 2024 (Best Paper) | `DOI:10.1145/3618260.3649614` / `arXiv:2311.02520` | Peer-Reviewed Conference | Breaks the 1958 Bellman-Ford $O(mn)$ barrier for real-weight negative SSSP via betweenness reduction and hop reducers. |
| **M. Henzinger, J. Li, S. Rao & D. Wang**, *Deterministic Near-Linear Time Minimum Cut in Weighted Graphs* | SODA 2024 | `DOI:10.1137/1.9781611977912.185` / `arXiv:2307.04262` | Peer-Reviewed Conference | Deterministic $\tilde{O}(m)$ global weighted minimum cut, derandomizing Karger (2000) via deterministic expander decompositions. |
| **B. Haeupler, R. Hladík, V. Rozhoň, R. E. Tarjan & J. Tetěk**, *Universal Optimality of Dijkstra via Beyond-Worst-Case Heaps* | FOCS 2024 (Best Paper) | `DOI:10.1109/FOCS61266.2024.00124` / `arXiv:2311.11793` | Peer-Reviewed Conference | Proves Dijkstra with a working-set priority queue is universally optimal for SSSP and distance-ordering across every fixed graph topology. |
| **R. Duan, J. Mao, X. Mao, X. Shu & L. Yin**, *Breaking the Sorting Barrier for Directed Single-Source Shortest Paths* | STOC 2025 (Best Paper) | `arXiv:2504.17033` | Peer-Reviewed Conference | Deterministic $O(m \log^{2/3} n)$ comparison-addition algorithm for directed non-negative real-weight SSSP, breaking $\Omega(m + n \log n)$. |
| **J. van den Brand, L. Chen, R. Kyng, Y. P. Liu, S. Meierhans, M. Probst Gutenberg & S. Sachdeva**, *Almost-Linear Time Algorithms for Decremental Graphs: Min-Cost Flow and More via Duality* | FOCS 2024 / STOC 2025 | `arXiv:2407.10830` | Peer-Reviewed Conference | Extends the $\ell_1$-IPM and dynamic min-ratio cycle machinery to decremental graphs, maintaining min-cost flow, max-flow, and $(1+\epsilon)$-shortest paths in $m^{1+o(1)}$ total time. |

---

## 10. Mathematical Prerequisites Needed

To read these papers at the proof level, you need mastery of:
1. **Convex Optimization & Barrier Functions**: Self-concordant barriers, Newton's method, multiplicative weights update (MWU), and $\ell_p$-norm smooth approximations (specifically log-sum-exp / hyperbolic cosine barriers for $\ell_1$).
2. **Spectral & Metric Graph Theory**: Graph incidence matrices $B$, cycle space vs. cut space orthogonal projections, Low-Stretch Spanning Trees (Abraham & Neiman 2012), $j$-trees (Madry 2010), and expander decompositions ($\phi$-expanders, Cheeger's inequality).
3. **Amortized Data Structures & Dynamic Trees**: Link-Cut Trees (Sleator-Tarjan), Top Trees, Euler Tour Trees, and multi-level hierarchy rebuilding arguments.
4. **High-Probability Martingale & Concentration Analysis**: Freedman's inequality and oblivious vs. adaptive adversarial games.

---

## 11. What Should I Study in Stages 00–03 First?

Follow this exact dependency sequence inside the repository before opening the STOC/FOCS papers above:

1. **[`00-prerequisites/graph-foundations/`](../../00-prerequisites/graph-foundations/)**: Master classical Dijkstra, Bellman-Ford, Johnson's potential reweighting $\hat{w}(u,v) = w(u,v) + \phi(u) - \phi(v)$, and Tarjan's Strongly Connected Components.
2. **[`01-core-tda/linear-programming/`](../../01-core-tda/linear-programming/)** & **[`01-core-tda/network-flows/`](../../01-core-tda/network-flows/)**: Study LP duality, complementary slackness, residual graphs, Dinic's blocking flows, and classical Minimum-Cost Flow cycle-canceling.
3. **[`02-advanced-tda/dynamic-and-nearly-linear-flows/`](../../02-advanced-tda/dynamic-and-nearly-linear-flows/)**: Read our graduate module covering Spielman-Teng electrical flows, Laplacian solvers, and the pedagogical bridge to $\ell_1$-Interior Point Methods.
4. **[`02-advanced-tda/metric-embeddings-bourgain-and-frt/`](../../02-advanced-tda/metric-embeddings-bourgain-and-frt/)**: Understand probabilistic low-diameter decompositions and tree embeddings (FRT 2004), which directly inspire the low-stretch tree hierarchies in Chen et al. (2022) and the directed LDD in Bernstein et al. (2022).
5. **[`04-research-frontier/research-papers/paper-reading-notes.md`](../research-papers/paper-reading-notes.md)**: Work through Walkthroughs #1 (Chen et al. 2022), #2 (Fineman 2024), #3 (Duan et al. 2025), and #8 (Spielman-Teng 2004).
