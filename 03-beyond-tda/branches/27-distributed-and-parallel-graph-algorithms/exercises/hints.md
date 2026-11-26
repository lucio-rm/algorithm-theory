# Distributed & Massively Parallel Graph Algorithms — Pedagogical Hints (`hints.md`)

**Branch**: [`03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms`](../README.md)  
**Problem Set**: [`problems.md`](./problems.md) | **Solutions**: [`solutions.md`](./solutions.md)

---

## Hint 1: Cole–Vishkin Bit Compression Trace on an Oriented Cycle <a id="hint-1"></a>
- **Tier 1 (Conceptual)**: Compare each node $v_i$'s binary ID bit-by-bit starting from bit $0$ (LSB) against its predecessor $v_{i-1}$ until the first mismatch $k_i$.
- **Tier 2 (Structural)**: Record $c'_i = 2 k_i + (c_i)_{k_i}$, which packs both the differing bit position $k_i$ and node $v_i$'s bit value at position $k_i$.
- **Tier 3 (Analytical)**: Check $(211)_{10} = 11010011_2$ vs. $(128)_{10} = 10000000_2$ (differ at bit $0 \implies k_0=0$, bit $=1 \implies c'_0=1$), and note $(45)_{10} = 00101101_2$ vs. $(179)_{10} = 10110011_2$ match at bit $0$ (`1=1`) and differ at bit $1$ (`0 != 1`, so $c'_3 = 2(1)+0 = 2$).
- **Links**: [Problem 1](./problems.md#problem-1) | [Solution 1](./solutions.md#solution-1)

---

## Hint 2: Anonymous Ring Impossibility & $t$-Hop Ball Locality Indistinguishability <a id="hint-2"></a>
- **Tier 1 (Conceptual)**: On an anonymous oriented cycle $C_n$, every vertex has identical local topology and identical initial memory—and symmetry is preserved inductively at every synchronous round!
- **Tier 2 (Structural)**: If all vertices output the same color $c$, adjacent vertices collide; if all output $1 \in I$, MIS fails independence; if all output $0 \notin I$, MIS fails maximality.
- **Tier 3 (Analytical)**: For ID-bearing $C_6$ and $C_{12}$, plant the identical $5$-ID sequence $(10, 20, 30, 40, 50)$ centered at $v$ (`ID=30`). Since $B_2(v)$ depends only on those $5$ IDs, a $2$-round deterministic `LOCAL` algorithm cannot distinguish the two cycles at $v$.
- **Links**: [Problem 2](./problems.md#problem-2) | [Solution 2](./solutions.md#solution-2)

---

## Hint 3: Cole–Vishkin Properness Invariant & $O(\log^* n)$ Termination Proof <a id="hint-3"></a>
- **Tier 1 (Conceptual)**: Suppose for contradiction that two adjacent vertices $u \to v$ obtain identical new colors $c'(u) = c'(v) = 2k + b$.
- **Tier 2 (Structural)**: Unpacking $2k + b$ forces both $u$ and $v$ to have chosen the exact same bit index $k$ AND the exact same bit value $b$ at position $k$.
- **Tier 3 (Analytical)**: That means $c(u)_k = b = c(v)_k$, contradicting the definition that $v$ picked $k$ because $c(u)_k \neq c(v)_k$! Then trace $C_{r+1} = 2\lceil \log_2 C_r \rceil$ down to $\le 6$ and peel $\{5, 4, 3\}$.
- **Links**: [Problem 3](./problems.md#problem-3) | [Solution 3](./solutions.md#solution-3)

---

## Hint 4: Linial's 1-Round $O(\Delta^2)$ Finite-Field Polynomial Coloring <a id="hint-4"></a>
- **Tier 1 (Conceptual)**: Interpret each color $c_v \in \{0, \dots, M-1\}$ in base $p$ as coefficients of a degree-$\le d$ polynomial $f_v \in \mathbb{F}_p[x]$.
- **Tier 2 (Structural)**: Any two distinct degree-$d$ polynomials over a field agree on at most $d$ evaluation points $x \in \mathbb{F}_p$.
- **Tier 3 (Analytical)**: Vertex $u$ has $\le \Delta$ neighbors, eliminating at most $\Delta \cdot d < p$ points $x \in \mathbb{F}_p$; the remaining $x^*$ gives a collision-free color $(x^*, f_u(x^*)) \in \mathbb{F}_p^2$.
- **Links**: [Problem 4](./problems.md#problem-4) | [Solution 4](./solutions.md#solution-4)

---

## Hint 5: Synchronous `CONGEST` GHS / Borůvka MST Fragment Merging <a id="hint-5"></a>
- **Tier 1 (Conceptual)**: Every edge selected by a fragment $F$ is the lightest edge crossing $(F, V \setminus F)$, so by the Cut Property it belongs to the unique MST.
- **Tier 2 (Structural)**: Because the MST is unique and every selected edge belongs to it, the selected MWOE set cannot contain any cycle!
- **Tier 3 (Analytical)**: Every fragment merges with at least one other fragment per phase, halving the number of fragments ($\le n / 2^t$) so at most $\lfloor \log_2 n \rfloor$ phases occur.
- **Links**: [Problem 5](./problems.md#problem-5) | [Solution 5](./solutions.md#solution-5)

---

## Hint 6: Sublinear `MPC` Graph Exponentiation on Paths & Cycles <a id="hint-6"></a>
- **Tier 1 (Conceptual)**: A 2-hop expansion connects every vertex $v$ directly to all nodes within distance $2$ of $v$'s current virtual neighbors.
- **Tier 2 (Structural)**: On a path or cycle, $N^{(t)}(v)$ contains all vertices within hop distance $2^t$ of $v$ (bounded by $\le 2^{t+1} + 1$ neighbors until contraction).
- **Tier 3 (Analytical)**: Once $2^t \ge D$, every node's connected component has been discovered, requiring $O(\log D)$ rounds when bounded degree prevents machine-memory overflow.
- **Links**: [Problem 6](./problems.md#problem-6) | [Solution 6](./solutions.md#solution-6)

---

## Hint 7: Luby's Randomized MIS Analysis & Star-Graph Constant-Probability Trap <a id="hint-7"></a>
- **Tier 1 (Conceptual)**: On $K_{1, n-1}$ with uniform $p = 1/2$, whenever the center marks itself (50% probability), it blocks all marked leaves simultaneously!
- **Tier 2 (Structural)**: With degree-weighted $p_v = \frac{1}{2d(v)}$, prove first that any marked vertex $w$ loses to a neighbor $u$ ($d(u) \ge d(w)$) with probability $\le \sum_{u \in N(w): d(u) \ge d(w)} \frac{1}{2 d(u)} \le \frac{1}{2}$.
- **Tier 3 (Analytical)**: For a good vertex $v$ ($\ge d(v)/3$ neighbors of degree $\le d(v)$), construct a subset $M_v$ with $\sum_{w \in M_v} p_w \in [\frac{1}{6}, \frac{1}{3}]$ (or a single heavy neighbor $p_w \ge 1/6$) to get $\Pr[v \text{ deleted}] \ge \frac{1}{36}$, and show $\ge m/2$ edges touch good vertices!
- **Links**: [Problem 7](./problems.md#problem-7) | [Solution 7](./solutions.md#solution-7)

---

## Hint 8: Pipelined Multi-Source BFS in `CONGEST` ($O(D + k)$ Rounds) <a id="hint-8"></a>
- **Tier 1 (Conceptual)**: Even though $k$ BFS searches share the same graph, each node only needs to inform neighbors *once* per BFS source ID $s_j$.
- **Tier 2 (Structural)**: Sort queued BFS tokens at each node by source ID $j \in \{1, \dots, k\}$ (smallest ID first) and forward at most $1$ token per edge per round.
- **Tier 3 (Analytical)**: Prove by induction on $d + j$: wave $1$ experiences zero congestion and finishes distance $d$ at round $d$; wave $j$ can be delayed at most $1$ round per earlier wave $1, \dots, j-1$, reaching distance $d$ by round $d + j - 1 \le D + k$!
- **Links**: [Problem 8](./hints.md#hint-8) | [Solution 8](./solutions.md#solution-8)

---

## Hint 9: Linial's $\Omega(\log^* n)$ `LOCAL` Lower Bound via Neighborhood Graph Chromatic Recurrence <a id="hint-9"></a>
- **Tier 1 (Conceptual)**: Map each vertex $(x_0, \dots, x_{t-1})$ of $B_{t-1, n}$ to the set of colors $\chi(x_0, \dots, x_{t-1}, y)$ assigned to its extensions $y > x_{t-1}$ in $B_{t, n}$.
- **Tier 2 (Structural)**: If $(x_0, \dots, x_{t-1})$ and $(x_1, \dots, x_t)$ received the same set $S$, then $\chi(x_0, \dots, x_t) \in S(x_0, \dots, x_{t-1}) = S(x_1, \dots, x_t)$ would force an extension $z > x_t$ with $\chi(x_0, \dots, x_t) = \chi(x_1, \dots, x_t, z)$ — a monochromatic edge in $B_{t, n}$!
- **Tier 3 (Analytical)**: Because properness holds whenever $S(u) \not\subseteq S(v)$ (not even subsets!), Sperner's theorem sharpens $2^c$ to $\binom{c}{\lfloor c/2 \rfloor}$!
- **Links**: [Problem 9](./problems.md#problem-9) | [Solution 9](./solutions.md#solution-9)

---

## Hint 10: Kutten–Peleg Two-Phase `CONGEST` MST ($\tilde{O}(D + \sqrt{n})$) Analysis <a id="hint-10"></a>
- **Tier 1 (Conceptual)**: In Borůvka/GHS, a fragment of size $s$ can have diameter $s$, making convergentcast cost $\Theta(s)$ rounds per phase!
- **Tier 2 (Structural)**: Stopping Phase 1 once fragment size reaches $\sqrt{n}$ guarantees both Phase-1 fragment diameters $\le \sqrt{n}$ AND at most $k \le \sqrt{n}$ remaining fragments!
- **Tier 3 (Analytical)**: Pipelining the remaining $\le \sqrt{n}$ fragments up a single global BFS tree of depth $D$ takes $O(D + \sqrt{n})$ per phase (and $\tilde{O}(D + \sqrt{n})$ overall).
- **Links**: [Problem 10](./problems.md#problem-10) | [Solution 10](./solutions.md#solution-10)

---

## Hint 11: Budgeted `MPC` Graph Exponentiation vs. High-Degree Star Memory Explosion <a id="hint-11"></a>
- **Tier 1 (Conceptual)**: In $K_{1, n-1}$, every leaf shares the center hub, so 2-hop expansion makes every leaf store all $n-1$ other leaves ($O(n^2)$ total edges).
- **Tier 2 (Structural)**: Before expanding $v$, check whether $\deg(v) \le \sqrt{b_v}$ (or total expanded edges fit within $S = n^\delta$).
- **Tier 3 (Analytical)**: High-degree vertices contract their entire neighborhood onto a sampled leader in $O(1)$ rounds, collapsing $K_{1, n-1}$ to $1$ node while respecting local memory cap $S$.
- **Links**: [Problem 11](./problems.md#problem-11) | [Solution 11](./solutions.md#solution-11)

---

## Hint 12: Rozhoň–Ghaffari Deterministic Network Decomposition & `LOCAL` Derandomization <a id="hint-12"></a>
- **Tier 1 (Conceptual)**: Given an $(\lambda, \beta)$-decomposition, iterate through colors $c = 1, \dots, \lambda$; all clusters of color $c$ are non-adjacent, so each cluster solves its local MIS in parallel in $O(\beta)$ rounds!
- **Tier 2 (Structural)**: Inside one color phase, clusters grow step-by-step by absorbing adjacent nodes proposing to join them, unless absorbing the boundary costs too few tokens relative to internal tokens.
- **Tier 3 (Analytical)**: If a cluster's external boundary tokens are $\ge \frac{1}{2\log n}$ of its internal tokens, growing increases tokens by $(1 + \frac{1}{2\log n})$, which can happen at most $O(\log^2 n)$ times before hitting $n$; otherwise, stopping growth drops $< \frac{1}{2\log n}$ boundary tokens, keeping $\ge 1/2$ of all tokens alive across all $\log n$ phases!
- **Links**: [Problem 12](./problems.md#problem-12) | [Solution 12](./solutions.md#solution-12)

---

## Hint 13: Das Sarma et al. $\tilde{\Omega}(\sqrt{n} + D)$ `CONGEST` Lower Bound via Shrinking-Cut $\mathrm{DISJ}_{\sqrt{n}}$ Simulation <a id="hint-13"></a>
- **Tier 1 (Conceptual)**: Every vertex $v_{i,j}$ has path neighbors $v_{i, j\pm 1}$ plus binary-tree leaf $h_j$.
- **Tier 2 (Structural)**: When Alice shrinks her simulated region from $[0, \ell-1-t]$ to $[0, \ell-2-t]$ at round $t$, she drops BOTH $v_{1..\Gamma, \ell-1-t}$ AND tree leaf $h_{\ell-1-t}$ together!
- **Tier 3 (Analytical)**: Since $v_{i, \ell-2-t}$ only talks to $v_{i, \ell-1-t}$ (already simulated by Alice at round $t-1$!) and $h_{\ell-2-t}$, zero path-to-tree messages cross the boundary; only the $O(\log \ell)$ ancestor edges inside $\mathcal{T}$ separating leaves $[0, \ell-1-t]$ from $[\ell-t, \ell-1]$ must be communicated!
- **Links**: [Problem 13](./problems.md#problem-13) | [Solution 13](./solutions.md#solution-13)

---

## Hint 14: The `1-vs-2-Cycle` Conjecture & Ghaffari–Kuhn–Uitto `LOCAL`-to-`MPC` Lifting <a id="hint-14"></a>
- **Tier 1 (Conceptual)**: Distinguishing $C_n$ ($D = \lfloor n/2 \rfloor$) from $C_{n/2} \sqcup C_{n/2}$ requires $\Theta(\log n)$ doubling steps under graph exponentiation when $S = O(n^\delta)$ ($\delta < 1$).
- **Tier 2 (Structural)**: Ghaffari–Kuhn–Uitto (2019) prove that any component-stable `MPC` algorithm solving a problem faster than $\Omega(\log T)$ could be used to compress local views exponentially fast.
- **Tier 3 (Analytical)**: Specifically, an $o(\log T)$-round component-stable `MPC` algorithm induces a $o(T)$-round `LOCAL`-like output distribution on random lifts, contradicting $\Omega(T)$ `LOCAL` lower bounds unless `1-vs-2-Cycle` can be broken in $o(\log n)$ rounds!
- **Links**: [Problem 14](./problems.md#problem-14) | [Solution 14](./solutions.md#solution-14)

---

## Hint 15: Deterministic $(\Delta+1)$-Coloring Gap & Sublogarithmic `MPC` Connectivity Frontiers <a id="hint-15"></a>
- **Tier 1 (Conceptual)**: Graph shattering runs a fast randomized $O(1)$-round coloring trial that leaves every vertex uncolored with probability $\ll 1/\operatorname{poly}(\Delta)$, breaking the remaining graph into tiny $O(\log n)$-size connected components!
- **Tier 2 (Structural)**: Deterministic `LOCAL` algorithms cannot easily isolate local randomness, falling back on $\operatorname{polylog}(n)$ network decompositions (`Rozhoň–Ghaffari 2020`).
- **Tier 3 (Analytical)**: In `Andoni et al. (2018)`, total memory $\tilde{O}(m)$ yields spare space $m/n$ per vertex; each leader contraction stage raises spare space to $(m/n)^{(3/2)^k}$, terminating in $O(\log D \cdot \log\log_{m/n} n)$ rounds!
- **Links**: [Problem 15](./problems.md#problem-15) | [Solution 15](./solutions.md#solution-15)
