# Distributed & Massively Parallel Graph Algorithms — Standardized Exercise Set (`problems.md`)

**Branch**: [`03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms`](../README.md)  
**Companion Implementation**: [`../distributed_graph_algorithms.py`](../distributed_graph_algorithms.py)  
**Distribution**: 15 graded exercises across Levels 0–6 (`Level 0`: 1, `Level 1`: 1, `Level 2`: 4, `Level 3`: 2, `Level 4`: 3, `Level 5`: 2, `Level 6`: 2).  
**Instructions**: Attempt each problem independently before consulting [`hints.md`](./hints.md) and [`solutions.md`](./solutions.md).

---

## Level 0 — Foundational Comprehension & Trace (1 Problem)

### Problem 1: Cole–Vishkin Bit Compression Trace on an Oriented Cycle <a id="problem-1"></a>
- **Difficulty**: `Level 0`
- **Sub-Branch**: [27.1 LOCAL Model & Symmetry Breaking](../01-local-model-symmetry-breaking/README.md)
- **Problem Focus**: Trace one deterministic round of Cole–Vishkin bit-index reduction on concrete binary vertex IDs and verify properness.
- **Statement**:
  Suppose five nodes on an oriented cycle $v_0 \to v_1 \to v_2 \to v_3 \to v_4 \to v_0$ start with initial colors $(c_0, c_1, c_2, c_3, c_4) = (211, 92, 179, 45, 128)$.
  1. Write each initial color in 8-bit binary, compute for each $v_i$ the least-significant bit index $k_i \in \{0, \dots, 7\}$ where $c_i$ differs from its predecessor $c_{i-1}$, and compute the compressed color $c'_i = 2 k_i + (c_i)_{k_i}$.
  2. Verify by hand that $c'_i \neq c'_{i+1}$ for all $5$ cycle edges and verify in Python (matching `cole_vishkin_3color_ring` bit-reduction semantics).
- **Links**: [Hint 1](./hints.md#hint-1) | [Solution 1](./solutions.md#solution-1)

---

## Level 1 — Direct Algorithmic Tracing & Baseline Implementation (1 Problem)

### Problem 2: Anonymous Ring Impossibility & $t$-Hop Ball Locality Indistinguishability <a id="problem-2"></a>
- **Difficulty**: `Level 1`
- **Sub-Branch**: [27.1 LOCAL Model & Symmetry Breaking](../01-local-model-symmetry-breaking/README.md)
- **Problem Focus**: Prove why deterministic symmetry breaking fails completely without unique IDs (`anonymous LOCAL`) and verify $t$-hop neighborhood indistinguishability.
- **Statement**:
  1. Prove that no deterministic `LOCAL` algorithm running on an **anonymous** cycle $C_n$ (all nodes start with identical states and no IDs, even with consistent clockwise orientation) can compute a proper $c$-coloring or non-empty MIS for any $c \ge 1$.
  2. Suppose instead every vertex has a unique ID, and construct two cycles of lengths $n = 6$ and $n = 12$ sharing an identical $2$-hop ball $B_2(v)$ around a designated node $v$: explain why any $2$-round deterministic `LOCAL` algorithm must output the **exact same color** at $v$ in both graphs!
  3. Verify the isomorphism of $B_2(v)$ between $C_6$ and $C_{12}$ programmatically in Python.
- **Links**: [Hint 2](./hints.md#hint-2) | [Solution 2](./solutions.md#solution-2)

---

## Level 2 — Core Algorithmic Design & Intermediate Proofs (4 Problems)

### Problem 3: Cole–Vishkin Properness Invariant & $O(\log^* n)$ Termination Proof <a id="problem-3"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [27.1 LOCAL Model & Symmetry Breaking](../01-local-model-symmetry-breaking/README.md)
- **Problem Focus**: Prove that Cole–Vishkin preserves proper coloring across every bit-reduction step, compresses palette size as $C_{r+1} = 2\lceil \log_2 C_r \rceil$, and finishes in $\log^* n + O(1)$ rounds.
- **Statement**:
  1. Prove that if $c(u) \neq c(v)$ before a Cole–Vishkin round, then $c'(u) \neq c'(v)$ after the round.
  2. Prove that once colors lie in $\{0, \dots, 5\}$, $3$ greedy elimination rounds produce a valid 3-coloring $\{0, 1, 2\}$, and derive the $\log^* C_0 + O(1)$ total round bound.
  3. Implement `cole_vishkin_3color_ring` in Python and test it on adversarial shuffled $30$-bit IDs for $n = 100$ nodes, confirming $\le 8$ rounds and zero monochromatic edges.
- **Links**: [Hint 3](./hints.md#hint-3) | [Solution 3](./solutions.md#solution-3)

---

### Problem 4: Linial's 1-Round $O(\Delta^2)$ Finite-Field Polynomial Coloring <a id="problem-4"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [27.1 LOCAL Model & Symmetry Breaking](../01-local-model-symmetry-breaking/README.md)
- **Problem Focus**: Prove existence of a collision-free evaluation point $x^* \in \mathbb{F}_p$ using polynomial root bounds and test iterated `linial_o_delta2_coloring`.
- **Statement**:
  1. Let $G$ have maximum degree $\Delta$ and an initial proper $M$-coloring. Choose prime $p > \Delta \cdot d$ with $p^{d+1} \ge M$, encoding each color as a polynomial $f_v \in \mathbb{F}_p[x]$ of degree $\le d$. Prove that for every vertex $u$, there exists $x^* \in \mathbb{F}_p$ such that $f_u(x^*) \neq f_v(x^*)$ for all neighbors $v \in N(u)$, yielding a proper $p^2$-coloring in $1$ round.
  2. Explain how choosing $d = \lceil \log_\Delta M \rceil$ compresses $M \to O(\Delta^2 \log^2 M)$ in 1 round and iterates to $O(\Delta^2)$ colors in $O(\log^* n)$ rounds.
  3. Implement Linial's polynomial color-reduction round in Python on a $4$-regular $30$-node graph with $20$-bit IDs and verify convergence to $\le 49$ colors in $\le 2$ rounds.
- **Links**: [Hint 4](./hints.md#hint-4) | [Solution 4](./solutions.md#solution-4)

---

### Problem 5: Synchronous `CONGEST` GHS / Borůvka MST Fragment Merging <a id="problem-5"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [27.2 CONGEST Model & Bandwidth Lower Bounds](../02-congest-model-and-bandwidth-lower-bounds/README.md)
- **Problem Focus**: Prove that simultaneous fragment MWOE merges form no cycles when edge weights are distinct and verify `congest_ghs_mst` against Kruskal's MST.
- **Statement**:
  1. Prove the **Cycle-Free MWOE Lemma**: if edge weights are distinct and every connected fragment $F_1, \dots, F_k$ chooses its unique minimum-weight outgoing edge $e(F_i) = \arg\min_{e \in \delta(F_i)} w(e)$, then $\{e(F_1), \dots, e(F_k)\}$ is acyclic and a subset of the unique MST.
  2. Bound the number of Borůvka phases by $\lfloor \log_2 n \rfloor$ and explain why $O(\log n)$-bit messages suffice to identify MWOEs across fragment trees.
  3. Implement synchronous `congest_ghs_mst` in Python and verify exact MST weight and phase count $\le \lfloor \log_2 n \rfloor$ on weighted random graphs with $n = 32$.
- **Links**: [Hint 5](./hints.md#hint-5) | [Solution 5](./solutions.md#solution-5)

---

### Problem 6: Sublinear `MPC` Graph Exponentiation on Paths & Cycles <a id="problem-6"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [27.3 Massively Parallel Computation (MPC)](../03-massively-parallel-computation-mpc/README.md)
- **Problem Focus**: Analyze 2-hop neighborhood doubling on bounded-degree components and benchmark `mpc_graph_exponentiation_cc` round count vs. diameter $D$.
- **Statement**:
  1. On a path $P_n$ or cycle $C_n$ where each machine holds $S = \Omega(n^\delta)$ memory, prove that replacing each vertex's active neighbor list with $N^{(t+1)}(v) = N^{(t)}(v) \cup \bigcup_{u \in N^{(t)}(v)} N^{(t)}(u)$ (capped at degree $2^{\dots}$ or contracted onto a representative once ball size hits $\Theta(n^{\delta/2})$) connects every component of diameter $D$ in $O(\log D)$ rounds when degrees stay bounded!
  2. Trace `mpc_graph_exponentiation_cc` on $P_{33}$ ($D = 32$) and verify exact connected components and $\lceil \log_2 D \rceil$ doubling steps in Python.
- **Links**: [Hint 6](./hints.md#hint-6) | [Solution 6](./solutions.md#solution-6)

---

## Level 3 — Intermediate Synthesis & Structural Analysis (2 Problems)

### Problem 7: Luby's Randomized MIS Analysis & Star-Graph Constant-Probability Trap <a id="problem-7"></a>
- **Difficulty**: `Level 3`
- **Sub-Branch**: [27.1 LOCAL Model & Symmetry Breaking](../01-local-model-symmetry-breaking/README.md)
- **Problem Focus**: Prove Luby's good-vertex edge-elimination bound and demonstrate empirically why uniform constant marking probability $p = 1/2$ stalls on stars $K_{1, n-1}$.
- **Statement**:
  1. Show that on the star $K_{1, n-1}$, marking every vertex independently with fixed probability $p = 1/2$ (and rejecting adjacent marked pairs) stalls with expected $\Omega(n)$ remaining edges whenever the hub is marked (w.p. $1/2$).
  2. Prove Luby's Theorem (`luby_mis_local` with degree-weighted marking $p_v = \frac{1}{2 d(v)}$): show that at least $m/2$ active edges touch a "good" vertex ($\ge d(v)/3$ neighbors of degree $\le d(v)$), prove $\Pr[v \text{ removed}] \ge \frac{1}{36}$ for every good vertex, and deduce $O(\log n)$ round termination w.h.p.
  3. Simulate both naive $p = 1/2$ and degree-weighted `luby_mis_local` on $K_{1, 100}$ and random $d$-regular graphs in Python, verifying valid maximal independent sets in $O(\log n)$ phases.
- **Links**: [Hint 7](./hints.md#hint-7) | [Solution 7](./solutions.md#solution-7)

---

### Problem 8: Pipelined Multi-Source BFS in `CONGEST` ($O(D + k)$ Rounds) <a id="problem-8"></a>
- **Difficulty**: `Level 3`
- **Sub-Branch**: [27.2 CONGEST Model & Bandwidth Lower Bounds](../02-congest-model-and-bandwidth-lower-bounds/README.md)
- **Problem Focus**: Prove why $k$ concurrent BFS waves in `CONGEST` avoid edge contention blowup and finish in $O(D + k)$ rounds rather than $O(k D)$.
- **Statement**:
  Suppose $k$ source vertices $s_1, \dots, s_k$ in an $n$-node graph $G$ of diameter $D$ each initiate a synchronous BFS tree construction in `CONGEST` ($B = O(\log n)$ bits/edge/round).
  1. Define a priority-queue scheduling rule at each directed edge $e = (u, v)$ (always forwarding the **minimum source ID** among unexplored waves queued at $u$) and prove by induction on $(r, j)$ that wave $j$ arrives at every node at distance $d$ from $s_j$ by round $d + (j - 1)$!
  2. Conclude that all $k$ BFS trees complete in at most $D + k$ `CONGEST` rounds.
  3. Implement a cycle-exact `CONGEST` simulator in Python with explicit 1-message-per-edge capacity and assert completion within $D + k$ rounds on a $4\times 6$ grid with $k = 5$ sources.
- **Links**: [Hint 8](./hints.md#hint-8) | [Solution 8](./solutions.md#solution-8)

---

## Level 4 — Advanced Reductions, Approximation & Operator Analysis (3 Problems)

### Problem 9: Linial's $\Omega(\log^* n)$ `LOCAL` Lower Bound via Neighborhood Graph Chromatic Recurrence <a id="problem-9"></a>
- **Difficulty**: `Level 4`
- **Sub-Branch**: [27.1 LOCAL Model & Symmetry Breaking](../01-local-model-symmetry-breaking/README.md)
- **Problem Focus**: Prove $\chi(B_{t-1, n}) \le 2^{\chi(B_{t, n})}$ (and the Sperner refinement $\binom{c}{\lfloor c/2 \rfloor}$) on Linial's directed neighborhood graphs $B_{t, n}$ and verify $\chi(B_{1, n}) \ge \log_2 n$ computationally for small $n$.
- **Statement**:
  1. Prove that any deterministic $t$-round `LOCAL` $c$-coloring of directed $n$-cycles with distinct IDs induces a proper $c$-coloring of $B_{t, n}$ (vertices: $1 \le x_0 < \dots < x_t \le n$; directed edges $(x_0, \dots, x_t) \to (x_1, \dots, x_t, x_{t+1})$).
  2. Prove the exponential drop $\chi(B_{t-1, n}) \le 2^{\chi(B_{t, n})}$ (and sharpen via Sperner's antichain theorem to $\binom{c}{\lfloor c/2 \rfloor}$) and deduce $t \ge \log^* n - O(1)$ when $c = 3$.
  3. Construct $B_{1, n}$ ($n = 6$) explicitly in Python, verify its chromatic number $\chi(B_{1, 6})$ satisfies $\chi(B_{0, 6}) = 6 \le \binom{\chi(B_{1,6})}{\lfloor \chi(B_{1,6})/2 \rfloor}$, and verify the explicit Sperner 3-coloring map from $4$-coloring $B_{1,6}$ to $6$-coloring $K_6$.
- **Links**: [Hint 9](./hints.md#hint-9) | [Solution 9](./solutions.md#solution-9)

---

### Problem 10: Kutten–Peleg Two-Phase `CONGEST` MST ($\tilde{O}(D + \sqrt{n})$) Analysis <a id="problem-10"></a>
- **Difficulty**: `Level 4`
- **Sub-Branch**: [27.2 CONGEST Model & Bandwidth Lower Bounds](../02-congest-model-and-bandwidth-lower-bounds/README.md)
- **Problem Focus**: Analyze why naive GHS suffers $\Theta(n)$ fragment diameters and how splitting at fragment size $\sqrt{n}$ + pipelined BFS achieves $\tilde{O}(D + \sqrt{n})$ rounds.
- **Statement**:
  1. Construct a weighted graph family on $n$ vertices of diameter $D = O(\log n)$ where unrestricted Borůvka/GHS Phase-1 fragments reach diameter $\Omega(\sqrt{n})$ (or $\Omega(n)$), showing why Phase 1 must stop merging once fragment sizes exceed $\sqrt{n}$ (leaving $k \le \sqrt{n}$ fragments).
  2. Prove how pipelining $k \le \sqrt{n}$ fragment MWOE updates along a global BFS tree of depth $D$ completes the remaining $\le \log_2 \sqrt{n}$ Borůvka phases in $\tilde{O}(D + \sqrt{n})$ rounds total.
  3. Simulate the two-phase size-thresholded GHS + BFS aggregation in Python on $n = 36$ nodes and verify exact MST agreement with Kruskal's algorithm.
- **Links**: [Hint 10](./hints.md#hint-10) | [Solution 10](./solutions.md#solution-10)

---

### Problem 11: Budgeted `MPC` Graph Exponentiation vs. High-Degree Star Memory Explosion <a id="problem-11"></a>
- **Difficulty**: `Level 4`
- **Sub-Branch**: [27.3 Massively Parallel Computation (MPC)](../03-massively-parallel-computation-mpc/README.md)
- **Problem Focus**: Diagnose the $\Theta(n^2)$ memory blowup of unbudgeted graph exponentiation on stars/dense clusters and verify budgeted contraction (`Andoni et al. 2018`).
- **Statement**:
  1. Show that running 1 round of naive 2-hop graph exponentiation on the star $K_{1, n-1}$ overflows any sublinear machine memory cap $S = n^\delta$ ($\delta < 1$) and requires $\Theta(n^2)$ total communication.
  2. Analyze the **Andoni–Song–Stein–Wang–Zhong (FOCS 2018)** memory-budgeting invariant: capping each vertex $v$'s expansion at $\sqrt{b_v}$ and contracting neighborhoods exceeding $\sqrt{b_v}$ onto sampled leaders guarantees total space stays $O(\sum_v b_v) = \tilde{O}(m)$ across all rounds.
  3. Implement both naive vs. budgeted `MPC` graph exponentiation in Python on a $K_{1, 50} \cup P_{25}$ graph with per-machine memory cap $S = 16$, asserting that the budgeted protocol respects $S = 16$ per vertex while finding exact connected components.
- **Links**: [Hint 11](./hints.md#hint-11) | [Solution 11](./solutions.md#solution-11)

---

## Level 5 — Doctoral-Level Research Preparation (2 Problems)

### Problem 12: Rozhoň–Ghaffari Deterministic Network Decomposition & `LOCAL` Derandomization (`STOC 2020`) <a id="problem-12"></a>
- **Difficulty**: `Level 5`
- **Sub-Branch**: [27.1 LOCAL Model & Symmetry Breaking](../01-local-model-symmetry-breaking/README.md)
- **Problem Focus**: Derive the cluster-growing / token-swapping mechanism of Rozhoň–Ghaffari (2020) producing an $(O(\log n), O(\log^3 n))$-weak-diameter decomposition and apply it to deterministic MIS.
- **Statement**:
  1. Define an $(\lambda, \beta)$-weak-diameter network decomposition and prove why given such a decomposition, greedy/sequential-per-color-class simulation solves MIS and $(\Delta+1)$-coloring deterministically in $O(\lambda \beta)$ `LOCAL` rounds.
  2. Explain the core potential argument of **Rozhoň & Ghaffari (*STOC 2020*, DOI `10.1145/3357713.3384298`)** inside one color phase: why starting from $n$ singleton clusters with $1$ token each, repeatedly proposing to adjacent clusters and letting clusters grow only when their boundary is $< \frac{1}{2\log n}$ fraction of their internal tokens eliminates $\ge 1/2$ of remaining tokens in $O(\log^2 n)$ radius steps, yielding $\lambda = O(\log n)$ colors and $\beta = O(\log^3 n)$ weak diameter.
  3. Implement a deterministic cluster-decomposition + color-by-color MIS solver in Python on random graphs of $n = 40$ nodes and verify that all clusters within the same color class are non-adjacent and the resulting MIS is valid and maximal.
- **Links**: [Hint 12](./hints.md#hint-12) | [Solution 12](./solutions.md#solution-12)

---

### Problem 13: Das Sarma et al. $\tilde{\Omega}(\sqrt{n} + D)$ `CONGEST` Lower Bound via Shrinking-Cut $\mathrm{DISJ}_{\sqrt{n}}$ Simulation (`SICOMP 2012`) <a id="problem-13"></a>
- **Difficulty**: `Level 5`
- **Sub-Branch**: [27.2 CONGEST Model & Bandwidth Lower Bounds](../02-congest-model-and-bandwidth-lower-bounds/README.md)
- **Problem Focus**: Reconstruct the full shrinking-cut simulation theorem on $G(\Gamma, \ell)$ reducing 2-party Set Disjointness $\mathrm{DISJ}_{\Gamma}$ to `CONGEST` spanning verification / MST.
- **Statement**:
  Consider the graph $G(\Gamma, \ell)$ consisting of $\Gamma$ disjoint paths $P_1, \dots, P_\Gamma$ of length $\ell$ ($v_{i,0}, \dots, v_{i,\ell-1}$) plus a binary tree $\mathcal{T}$ with $\ell$ leaves $h_0, \dots, h_{\ell-1}$ where each $h_j$ connects to all vertices $\{v_{1, j}, \dots, v_{\Gamma, j}\}$.
  1. Choose $\Gamma = \ell = \Theta(\sqrt{n})$ and prove that $G(\Gamma, \ell)$ has $\Theta(n)$ vertices and diameter $D = O(\log n)$.
  2. Prove the **Shrinking-Cut Simulation Lemma**: for any $T < \ell / 2$, Alice (controlling $v_{i,0}$ inputs $x_i$) and Bob (controlling $v_{i,\ell-1}$ inputs $y_i$) can simulate $T$ rounds of any `CONGEST` algorithm ($B$-bit messages) on $G(\Gamma, \ell)$ by exchanging at most $O(T \cdot B \cdot \log \ell)$ bits in the 2-party model, because dropping $(v_{1..\Gamma, \ell-1-t}, h_{\ell-1-t})$ together at round $t$ cuts **zero** path-to-tree cross edges and only $O(\log \ell)$ internal edges of $\mathcal{T}$!
  3. Deduce $T = \Omega(\sqrt{n} / \log^2 n)$ for `CONGEST` verification / MST via the $\Omega(\Gamma)$ randomized communication lower bound for $\mathrm{DISJ}_\Gamma$, and verify in Python that every prefix-suffix partition $[0, \ell-1-t] \sqcup [\ell-t, \ell-1]$ of a binary tree of $\ell = 64$ leaves cuts at most $\lceil \log_2 \ell \rceil$ tree edges!
- **Links**: [Hint 13](./hints.md#hint-13) | [Solution 13](./solutions.md#solution-13)

---

## Level 6 — Frontier Research Challenges (2 Problems)

### Problem 14: The `1-vs-2-Cycle` Conjecture & Ghaffari–Kuhn–Uitto `LOCAL`-to-`MPC` Lifting (`FOCS 2019`) <a id="problem-14"></a>
- **Difficulty**: `Level 6`
- **Sub-Branch**: [27.3 Massively Parallel Computation (MPC)](../03-massively-parallel-computation-mpc/README.md)
- **Problem Focus**: Analyze why component-stable sublinear-`MPC` algorithms cannot compress `LOCAL` radius below $\Omega(\log T)$ without violating the `1-vs-2-Cycle` conjecture (`Ghaffari–Kuhn–Uitto 2019`).
- **Statement**:
  1. State the **`1-vs-2-Cycle` conjecture** in sublinear $O(n^\delta)$-memory `MPC` ($\delta < 1$) and prove why standard graph exponentiation takes $\Theta(\log n)$ rounds to distinguish $C_n$ from $C_{n/2} \sqcup C_{n/2}$ (since ball diameter doubles per round and $D = \Theta(n)$).
  2. Explain the **Ghaffari–Kuhn–Uitto (*FOCS 2019*, DOI `10.1109/FOCS.2019.00097`)** lifting reduction: how an $o(\log T)$-round component-stable `MPC` algorithm for a problem $\Pi$ (such as MIS or matching) would simulate `1-vs-2-Cycle` sub-paths via random edge-embedding / lifting if $\Pi$ has an $\Omega(T)$ `LOCAL` lower bound, yielding $\Omega(\log \log n)$ conditional `MPC` lower bounds!
  3. Implement a graph-exponentiation round counter on $C_{128}$ vs. $C_{64} \sqcup C_{64}$ in Python confirming $\Theta(\log n)$ scaling alongside an $O(\log\log n)$ vs. $O(\log n)$ barrier verifier.
- **Links**: [Hint 14](./hints.md#hint-14) | [Solution 14](./solutions.md#solution-14)

---

### Problem 15: Deterministic $(\Delta+1)$-Coloring Gap & Sublogarithmic `MPC` Connectivity Frontiers <a id="problem-15"></a>
- **Difficulty**: `Level 6`
- **Sub-Branch**: [27.1 LOCAL Model & Symmetry Breaking](../01-local-model-symmetry-breaking/README.md) & [27.3 MPC](../03-massively-parallel-computation-mpc/README.md)
- **Problem Focus**: Synthesize the open gaps separating randomized $O(\log \Delta + \operatorname{polylog}\log n)$ vs. deterministic $\operatorname{polylog}(n)$ `LOCAL` symmetry breaking and sublinear `MPC` connectivity barriers.
- **Statement**:
  1. Contrast the current state-of-the-art for $(\Delta+1)$-coloring in `LOCAL`: why does **Chang–Li–Pettie (STOC 2018)** shatter graphs into small $O(\log n)$-size unsolved components solvable in $\operatorname{polylog}\log n$ randomized rounds, whereas deterministic `LOCAL` algorithms (`Rozhoň–Ghaffari 2020`, `Ghaffari–Grunau 2024`) face a $\operatorname{polylog}(n)$ barrier in `n` (with only $\Omega(\log^* n)$ known as a lower bound!)?
  2. Analyze **Andoni et al. (2018)** $O(\log D \cdot \log\log_{m/n} n)$ sublinear-`MPC` connectivity: show why dense/low-diameter graphs ($D = O(\log n)$, $m = n^{1+\varepsilon}$) finish in $O(\log \log n)$ rounds, while sparse long-diameter graphs ($D = \Theta(n)$) still hit $\Theta(\log n)$.
  3. Implement a shattering-style $(\Delta+1)$-coloring simulator in Python (combining 1-round random color trial + deterministic greedy cleanup on residual unsolved edges) and measure residual component sizes across $n = 200$ random $6$-regular graphs.
- **Links**: [Hint 15](./hints.md#hint-15) | [Solution 15](./solutions.md#solution-15)
