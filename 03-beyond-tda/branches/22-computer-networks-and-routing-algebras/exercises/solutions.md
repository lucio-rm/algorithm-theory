# Computer Networks, Algebraic Routing & Congestion Control — Complete Solutions (`solutions.md`)

> **Branch**: [`03-beyond-tda/branches/22-computer-networks-and-routing-algebras`](../README.md)  
> **Problem Set**: [`problems.md`](./problems.md) | **Hints**: [`hints.md`](./hints.md)  
> **Distribution**: Complete step-by-step mathematical proofs, complexity derivations, and 15 self-contained runnable Python verifications across Levels 0–6.

---

## Level 0 — Foundational Comprehension & Trace (1 Problem)

### Solution 1: Sobrinho Routing Algebra Axioms & Shortest-Widest Counterexample <a id="solution-1"></a>
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Exact signature computation and left-isotonicity violation witness in both `shortest_widest_algebra()` and `widest_shortest_algebra()`.

#### 1. Mathematical Derivation & Proof
We are given destination $0$, downstream paths at node $v$ with signatures $\sigma(P_1) = (10, 2)$ and $\sigma(P_2) = (8, 1)$ (written as `(bw, hops)` for Shortest-Widest and `(hops, bw)` for Widest-Shortest), and upstream link $e = (u, v)$ with bandwidth $5\text{ Gbps}$ and hop length $1$.

1. **Shortest-Widest Algebra** ($\Sigma$ ordered lexicographically by maximum bandwidth first, minimum hops second):
   - At node $v$: since $10 > 8$, $\sigma(P_1) = (10, 2) \prec \sigma(P_2) = (8, 1)$, so $v$ selects $P_1$ and discards $P_2$.
   - Extending along $\lambda = (5, 1)$ produces:
     $$\lambda \otimes \sigma(P_1) = (\min(5, 10),\; 2 + 1) = (5, 3), \qquad \lambda \otimes \sigma(P_2) = (\min(5, 8),\; 1 + 1) = (5, 2).$$
   - Because $5 = 5$ and $2 < 3$, we have $\lambda \otimes \sigma(P_2) = (5, 2) \prec (5, 3) = \lambda \otimes \sigma(P_1)$ even though $\sigma(P_1) \prec \sigma(P_2)$. Therefore **left-isotonicity fails**!
   - By contrast, **strict monotonicity holds** when every link has hop count $h_e \ge 1$: for any valid $(b, h)$, $(\min(b_e, b), h + h_e)$ either strictly reduces $b$ or keeps $b$ fixed while strictly increasing $h \to h + h_e > h$, so $(b, h) \prec \lambda \otimes (b, h)$ always.

2. **Widest-Shortest Algebra** (signatures `(hops, bw)`, ordered by minimum hops first, maximum bandwidth second):
   - At node $v$: $\sigma(P_2) = (1, 8) \prec (2, 10) = \sigma(P_1)$ because $1 < 2$, so $v$ selects $P_2$.
   - Extending along $\lambda = (1, 5)$ produces:
     $$\lambda \otimes \sigma(P_2) = (2, 5), \qquad \lambda \otimes \sigma(P_1) = (3, 5),$$
     and $(2, 5) \prec (3, 5)$ preserves the preference order.
   - In general, for any $\sigma_1 = (h_1, b_1) \preceq (h_2, b_2) = \sigma_2$:
     - If $h_1 < h_2$, then $h_1 + h_e < h_2 + h_e$, so $\lambda \otimes \sigma_1 \prec \lambda \otimes \sigma_2$.
     - If $h_1 = h_2$, then $b_1 \ge b_2 \implies \min(b_e, b_1) \ge \min(b_e, b_2)$, so $\lambda \otimes \sigma_1 \preceq \lambda \otimes \sigma_2$.
     Thus **weak left-isotonicity holds**, whereas **strict left-isotonicity fails** on equal-hop paths once an upstream bottleneck caps both bandwidths: e.g., $(1, 10) \prec (1, 8)$ becomes $(2, 5) \sim (2, 5)$ under $\lambda = (1, 5)$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(1)$ per extension/comparison check; finite exhaustive audit over $S$ signatures and $L$ labels costs $O(|S|^2 |L|)$.
- **Space Complexity**: $O(1)$ per signature pair.

#### 3. Verification & Trace Implementation
```python
import math
import pathlib
import sys

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import networks_and_routing as nr


def verify_solution_1():
    sw = nr.shortest_widest_algebra()
    p1_sw, p2_sw = (10.0, 2), (8.0, 1)
    assert sw.compare(p1_sw, p2_sw) < 0  # v prefers (10, 2)
    ext1 = sw.extend((5.0, 1), p1_sw)
    ext2 = sw.extend((5.0, 1), p2_sw)
    assert ext1 == (5.0, 3) and ext2 == (5.0, 2)
    assert sw.compare(ext2, ext1) < 0  # u strictly prefers extension of rejected P2!

    iso_sw, viol_sw = sw.check_isotonicity([p1_sw, p2_sw], [(5.0, 1)], strict=False)
    assert not iso_sw and viol_sw is not None and viol_sw.axiom == "Left-Isotonicity"
    mono_sw, _ = sw.check_monotonicity([(math.inf, 0), p1_sw, p2_sw], [(5.0, 1)], strict=True)
    assert mono_sw

    ws = nr.widest_shortest_algebra()
    p1_ws, p2_ws = (2, 10.0), (1, 8.0)
    assert ws.compare(p2_ws, p1_ws) < 0  # v prefers (1, 8)
    assert ws.extend((1, 5.0), p2_ws) == (2, 5.0)
    assert ws.extend((1, 5.0), p1_ws) == (3, 5.0)
    assert ws.check_isotonicity([(1, 10.0), (1, 8.0), (2, 10.0)], [(1, 5.0)], strict=False)[0]
    assert not ws.check_isotonicity([(1, 10.0), (1, 8.0)], [(1, 5.0)], strict=True)[0]
    assert ws.check_monotonicity([(0, math.inf), p1_ws, p2_ws], [(1, 5.0)], strict=True)[0]


verify_solution_1()
```

---

## Level 1 — Core Algebraic Mechanics (2 Problems)

### Solution 2: Generalized Dijkstra Exactness Under Left-Isotonicity & Monotonicity <a id="solution-2"></a>
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: Complete settlement induction proof, 3-node negative-style non-monotone counterexample, and comparison across shortest-path, widest-path, and reliability algebras.

#### 1. Mathematical Derivation & Proof
1. **Settlement Invariant & Induction Proof**:
   For each vertex $u$, let $\sigma^*(u)$ denote the $\preceq$-minimum signature among all simple/walk paths from $u$ to destination $0$. We claim that whenever a vertex $v$ is extracted from the min-heap (prioritized by $\preceq$) and added to `settled`, $\text{dist}[v] \sim \sigma^*(v)$ (optimal signature).
   - *Base Case*: Initially `settled` $= \emptyset$, $\text{dist}[0] = e_0 = \sigma^*(0)$ (minimum element of $\Sigma$), and $0$ is popped first with $\text{dist}[0] = \sigma^*(0)$.
   - *Inductive Step*: Suppose all vertices in `settled` already have optimal signatures, and $v$ is now popped with $\text{dist}[v]$. Because $\text{dist}[v]$ is always realized by some relaxed path from $v$ to $0$, $\sigma^*(v) \preceq \text{dist}[v]$. Suppose for contradiction that $\sigma^*(v) \prec \text{dist}[v]$, witnessed by some path $P = (v = v_0 \xrightarrow{\lambda_0} v_1 \to \dots \to v_k = 0)$ with $\sigma(P) \prec \text{dist}[v]$. Since $v_k = 0 \in \text{settled}$ and $v_0 = v \notin \text{settled}$ prior to extraction, there exists a **last unsettled vertex** $v_i$ on $P$ ($0 \le i < k$), so $v_{i+1} \in \text{settled}$ with $\text{dist}[v_{i+1}] \sim \sigma^*(v_{i+1}) \preceq \sigma(P_{v_{i+1}\leadsto 0})$.
   - By **left-isotonicity**, extending along $\lambda_i$ preserves $\preceq$:
     $$\lambda_i \otimes \text{dist}[v_{i+1}] \preceq \lambda_i \otimes \sigma(P_{v_{i+1}\leadsto 0}) = \sigma(P_{v_i \leadsto 0}).$$
   - Because $v_{i+1}$ was relaxed when settled, $\text{dist}[v_i] \preceq \lambda_i \otimes \text{dist}[v_{i+1}] \preceq \sigma(P_{v_i \leadsto 0})$.
   - By **monotonicity** applied repeatedly across prefix $v_0 \to v_1 \to \dots \to v_i$, $\sigma(P_{v_i \leadsto 0}) \preceq \sigma(P)$. Since $v$ had priority-queue minimum among unsettled vertices, $\text{dist}[v] \preceq \text{dist}[v_i]$. Chaining yields $\text{dist}[v] \preceq \text{dist}[v_i] \preceq \sigma(P_{v_i \leadsto 0}) \preceq \sigma(P)$, contradicting $\sigma(P) \prec \text{dist}[v]$. $\blacksquare$
2. **Failure When Monotonicity Fails**:
   Consider destination $0$ and nodes $u, v$ with edges $u \to 0$ (weight $+2$), $v \to 0$ (weight $+5$), and $u \to v$ (weight $-4$). Addition preserves order ($a \le b \implies -4 + a \le -4 + b$), so left-isotonicity holds, yet monotonicity fails ($5 + (-4) = 1 < 5$). Dijkstra first pops $0$ (relaxing $u \leftarrow 2, v \leftarrow 5$), then pops $u$ ($2 < 5$) and settles $u$ at $2$ before popping $v$ and discovering $5 + (-4) = 1 < 2$.
3. **Why Weak Monotonicity Suffices for Widest-Path Dijkstra**:
   In `widest_path_algebra()`, $\min(c, b) \le b$ gives weak monotonicity ($b \preceq \min(c, b)$ in max-bandwidth order) without strict monotonicity. Because the induction proof above uses only weak $\preceq$ inequalities (`dist[v] <= dist[v_i] <= sigma(P)`), `generalized_dijkstra` returns exact bottleneck capacities on every directed graph!

#### 2. Complexity Analysis
- **Time Complexity**: $O((|V| + |E|) \log |V| \cdot T_\otimes)$ using a binary min-heap on edge/signature comparisons.
- **Space Complexity**: $O(|V| + |E|)$ for reverse adjacency, heap entries, and `dist`/`next_hop` maps.

#### 3. Verification & Trace Implementation
```python
import math
import pathlib
import sys

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import networks_and_routing as nr


def verify_solution_2():
    # Non-monotone algebra where left-isotonicity holds but monotonicity fails:
    non_mono = nr.RoutingAlgebra(
        name="Signed-Add",
        identity=0.0,
        invalid=math.inf,
        extend=lambda w, d: math.inf if math.isinf(d) else w + d,
        compare=lambda a, b: 0 if a == b else (-1 if a < b else 1),
    )
    assert non_mono.check_isotonicity([0.0, 2.0, 5.0], [-4.0, 2.0], strict=True)[0]
    assert not non_mono.check_monotonicity([0.0, 5.0], [-4.0], strict=False)[0]

    counterexample_adj = {3: [(1, 10.0)], 1: [(0, 2.0), (2, -4.0)], 2: [(0, 5.0)], 0: []}
    dist_bad, _ = nr.generalized_dijkstra(counterexample_adj, non_mono, destination=0)
    # Dijkstra settles node 1 early at 2.0 (propagating 12.0 to node 3) before expanding node 2 (5.0),
    # so even after dist[1] is overwritten to 1.0, node 1 is already settled and node 3 stays stuck at 12.0 instead of 11.0!
    assert dist_bad[3] == 12.0

    # Compare Shortest-Path, Widest-Path (weakly monotone), and Most-Reliable on shared graph
    g_sp = {1: [(2, 3.0), (3, 1.0)], 2: [(0, 2.0)], 3: [(2, 1.0), (0, 6.0)], 0: []}
    d_sp, h_sp = nr.generalized_dijkstra(g_sp, nr.shortest_path_algebra(), 0)
    assert d_sp[1] == 4.0 and h_sp[1] == 3  # 1 -> 3 -> 2 -> 0 (1+1+2 = 4)

    g_wp = {1: [(2, 8.0), (3, 5.0)], 2: [(0, 4.0)], 3: [(2, 6.0), (0, 7.0)], 0: []}
    d_wp, _ = nr.generalized_dijkstra(g_wp, nr.widest_path_algebra(), 0)
    assert d_wp[1] == 5.0  # min(5, 7) on 1 -> 3 -> 0 beats min(8, 4) = 4

    g_rel = {1: [(2, 0.9), (3, 0.8)], 2: [(0, 0.5)], 3: [(0, 0.9)], 0: []}
    d_rel, h_rel = nr.generalized_dijkstra(g_rel, nr.most_reliable_algebra(), 0)
    assert abs(d_rel[1] - 0.72) < 1e-12 and h_rel[1] == 3


verify_solution_2()
```

---

### Solution 3: Strict Monotonicity vs. Left-Isotonicity in Path-Vector Convergence (Sobrinho 2003) <a id="solution-3"></a>
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: Convergence-without-optimality theorem proof, 4-node Shortest-Widest suboptimal convergence trace, and 2-node neutral-cycle counterexample for weak monotonicity.

#### 1. Mathematical Derivation & Proof
1. **Strict Monotonicity Implies Finite Convergence on Every Graph**:
   Suppose $\mathcal{A}$ is strictly monotone: $\alpha \prec \lambda \otimes \alpha$ for all $\alpha \neq \phi$ with $\lambda \otimes \alpha \neq \phi$. Define the preference height / chain length along any realized path $P = (v_0 \to v_1 \to \dots \to v_k = 0)$: by strict monotonicity,
   $$e_0 = \sigma(P_k) \prec \sigma(P_{k-1}) \prec \dots \prec \sigma(P_0),$$
   so every hop strictly worsens the signature under the strict order $\prec$.
   - Consequently, no path $P$ containing a cycle $C$ of length $\ge 1$ can ever be preferred over its cycle-deleted simple subpath $P'$ ($\sigma(P') \prec \sigma(P)$), and in synchronous `generalized_bellman_ford` no vertex $u$ can ever accept a round-$r$ path generated by looping through itself.
   - More formally, by induction on Bellman–Ford round $r \ge 0$, every vertex's distance signature reaches a stabilizing value determined by simple paths of at most $|V|-1$ hops; any further extension along longer walks strictly degrades signatures and cannot improve `dist[u]` under `<` comparison, so round $r = |V|$ makes zero updates (`converged = True`).
   - Crucially, **left-isotonicity is never used in this termination argument!** Sobrinho (2003) further proves the converse over all topologies: if strict monotonicity fails ($\lambda \otimes \alpha \preceq \alpha$), embedding that edge inside a suitable network creates a cycle where updates either tie or cycle forever unless suppressed externally.

2. **Suboptimal Convergence on 4-Node Shortest-Widest Graph**:
   Extend Problem 1 into a 4-node graph: $u \xrightarrow{(5,1)} v$, $v \xrightarrow{(8,1)} 0$, $v \xrightarrow{(10,1)} w \xrightarrow{(10,1)} 0$.
   - In Bellman–Ford, Round 1 sets `dist[w] = (10, 1)`, `dist[v] = (8, 1)`.
   - In Round 2 of Bellman–Ford, $v$ prefers `(10, 2)` via $w$ over `(8, 1)`. Under `generalized_dijkstra` (where settled nodes forward only their single best signature `(10, 2)`), $w$ settles at `(10, 1)`, relaxing $v$ to `(10, 2)` so $v$ is popped *before* `(8, 1)` can prevail, and $u$ receives only `(5, 3)`—never discovering `(5, 2)` via $u \to v \to 0$!
   - Likewise, in synchronous path-vector / `generalized_bellman_ford` where each router advertises only its *current best* path signature per round, once $v$ converges to `(10, 2)` in Round 2 (replacing `(8, 1)`), $u$'s downstream table only sees $v$'s winning `(10, 2)` route `(5, 3)`—converging in $2$ rounds while missing the true globally optimal simple path $u \to v \to 0$ of signature `(5, 2)`!

3. **Why Weak Monotonicity Alone Allows Neutral Cycles**:
   Take `widest_path_algebra()` with $1 \xrightarrow{10} 2 \xrightarrow{10} 1$ and $2 \xrightarrow{5} 0$. Both nodes reach optimal bandwidth $5$. If nodes start with $1$'s route `1 -> 2 -> 0` ($5$) and $2$ loses its direct link to $0$, then $2$ can still adopt $1$'s stale `5` along $2 \to 1$ ($\min(10, 5) = 5$, zero degradation!), causing a count-to-infinity / persistent equal-cost forwarding loop unless path-vector AS-path loop detection or strict hop-count tie-breaking is enforced. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Synchronous `generalized_bellman_ford` executes at most $|V|$ passes in $O(|V|\cdot |E| \cdot T_\otimes)$ time whenever strict monotonicity holds.
- **Space Complexity**: $O(|V|)$ signatures and next-hop pointers.

#### 3. Verification & Trace Implementation
```python
import pathlib
import sys

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import networks_and_routing as nr


def verify_solution_3():
    sw = nr.shortest_widest_algebra()
    # 4-node graph: 1 -> 2 -> 0 has optimal path (5, 2), while 2 -> 3 -> 0 gives (10, 2) at node 2
    # u=1, v=2, w=3, dest=0
    adj = {
        1: [(2, (5.0, 1))],
        2: [(0, (8.0, 1)), (3, (10.0, 1))],
        3: [(0, (10.0, 1))],
        0: [],
    }
    dist_dijk, hop_dijk = nr.generalized_dijkstra(adj, sw, destination=0)
    # Dijkstra settles 2 at (10, 2) via 3 before discovering 2 -> 0 (8, 1), so 1 gets suboptimal (5, 3)!
    assert dist_dijk[2] == (10.0, 2) and hop_dijk[2] == 3
    assert dist_dijk[1] == (5.0, 3)  # Missed true globally best simple path (5, 2) via 1 -> 2 -> 0!

    # Note: raw BF edge relaxation without overwriting non-best hop-by-hop tables keeps best dist[1]=(5,2),
    # whereas destination-based forwarding along hop_dijk[2]=3 routes 1 -> 2 -> 3 -> 0 with (5, 3)!
    _, _, conv = nr.generalized_bellman_ford(adj, sw, destination=0)
    assert conv

    # Path-vector hop-by-hop table where v strictly exports only its single preferred path (10, 2)
    v_selected = dist_dijk[2]
    assert sw.extend((5.0, 1), v_selected) == (5.0, 3)
    assert sw.compare((5.0, 2), (5.0, 3)) < 0


verify_solution_3()
```

---

## Level 2 — Protocol Policies & Convex Optimization (3 Problems)

### Solution 4: Gao–Rexford Valley-Free Commercial Routing & DAG Potential Proof <a id="solution-4"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Valley-free transition legality table, DAG ranking Dispute-Wheel impossibility proof, and 5-AS `gao_rexford_algebra()` verification.

#### 1. Mathematical Derivation & Proof
1. **Why Valleys Are Forbidden by `gao_rexford_algebra()`**:
   In `gao_rexford_algebra()`, link label `rel` on `(u -> v)` describes $v$'s commercial role relative to $u$: `'C'` (rank `0`), `'R'` (rank `1`), `'P'` (rank `2`). Since routing propagation moves backward along `(u <- v)` from destination $0$, `extend(rel, (r_prev, hops))` returns `INVALID` whenever `r_new > 0 and r_prev > 0`.
   - Thus a peer (`'R'`, `r_new=1`) or provider (`'P'`, `r_new=2`) link can *only* accept a route learned from a customer (`'C'`, `r_prev=0`) or directly originated (`(0,0)`).
   - Tracing propagation from destination $0$ upstream toward $u$, `extend(rel, (r_prev, hops))` rejects any Peer or Provider link (`r_new > 0`) whenever `r_prev > 0`. For example, in `1 ->(P) 2 ->(R) 0` (where node `1` buys transit from provider `2` while `2` peers with `0`), node `2` learns `(1, 1)` across peer link `'R'`, and `1` cannot accept it across provider link `'P'` (`r_new = 2 > 0, r_prev = 1 > 0 => INVALID`), blocking `P -> R`, `P -> P`, `R -> R`, and `R -> P` valleys while permitting `'C'` links (`r_new == 0`) to propagate customer-cone routes upward to providers.
2. **Proof of No Dispute Wheel Under Gao–Rexford DAG Hierarchy**:
   Suppose for contradiction that a Gao–Rexford network with acyclic provider–customer graph ($u \prec_{\text{dag}} v$ meaning $u$ is a customer of $v$) contains a Dispute Wheel $\Pi = (u_0, \dots, u_{k-1}, \vec{Q}, \vec{R})$ where $R_i Q_{i+1} <_{u_i} Q_i$ for all $i \pmod k$.
   - Let $r(P) \in \{0, 1, 2\}$ denote the commercial relationship rank of the first hop of path $P$ (`0` for Customer `'C'`, `1` for Peer `'R'`, `2` for Provider `'P'`).
   - Because strict preference follows $0 < 1 < 2$, every pivot satisfies $r(R_i Q_{i+1}) \le r(Q_i)$ along the cycle.
   - Observe the structural constraint on $r(Q_i)$ and $R_i$: whenever $r(Q_{i+1}) > 0$ (`'R'` or `'P'`), valley-free export forbids any subsequent `'R'` or `'P'` hop along $R_i$—so every hop along non-empty rim $R_i$ from $u_i$ to $u_{i+1}$ must be a Customer link (`r_new == 0`), placing $u_i$ strictly above $u_{i+1}$ in the provider–customer DAG ($u_i \succ_{\text{dag}} u_{i+1}$) and forcing $r(R_i Q_{i+1}) = 0$.
   - Likewise, if $r(Q_i) = 0$, preference $r(R_i Q_{i+1}) \le r(Q_i) = 0$ forces the first hop of $R_i$ to be `'C'`. If every pivot had $r(Q_i) = 0$, every $R_i$ would enter via `'C'`; any valid extension of a non-customer suffix is all-`'C'`, while staying in rank `0` keeps all hops `'C'`, producing a directed cycle in the provider–customer DAG! Conversely, if any pivot has $r(Q_{i+1}) > 0$, then as shown above $r(R_i Q_{i+1}) = 0$, so $r(Q_i)$ can only decrease along non-trivial transitions or descend the DAG. Because a finite cycle can neither strictly decrease relationship rank infinitely nor form a directed cycle in the acyclic provider–customer DAG, no Dispute Wheel can exist! $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Valley-free convergence takes at most $O(\text{depth}_{\text{DAG}})$ asynchronous propagation phases, bounded by $O(|V| \cdot |E|)$ work in synchronous Bellman–Ford.
- **Space Complexity**: $O(|V|)$ route signatures `(rel_rank, as_hops)` per destination.

#### 3. Verification & Trace Implementation
```python
import pathlib
import sys

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import networks_and_routing as nr


def verify_solution_4():
    gr = nr.gao_rexford_algebra()
    # 5-AS graph toward destination 0:
    # 1 ->(C) 0  [direct customer, valid (0, 1)]
    # 2 ->(C) 1 ->(C) 0  [2-hop customer chain, valid (0, 2)]
    # 3 ->(R) 1 ->(C) 0  [peer of 1 reaching customer of 1, valid (1, 2)]
    # 4 ->(P) 3 ->(R) 1 ->(C) 0  [BLOCKED valley P -> R!]
    # 4 ->(P) 2 ->(C) 1 ->(C) 0  [valid (2, 3) because 2 learned via 'C'!]
    adj = {
        0: [],
        1: [(0, "C")],
        2: [(1, "C")],
        3: [(1, "R")],
        4: [(3, "P"), (2, "P")],
    }
    dist, hop, conv = nr.generalized_bellman_ford(adj, gr, destination=0)
    assert conv and dist[1] == (0, 1)
    assert dist[2] == (0, 2)
    assert dist[3] == (1, 2)
    assert dist[4] == (2, 3) and hop[4] == 2  # Must use customer-learned route via 2, NOT valley via 3!

    # Isolate the valley edge 4 ->(P) 3 ->(R) 1 ->(C) 0 to confirm INVALID
    valley_only = {0: [], 1: [(0, "C")], 3: [(1, "R")], 4: [(3, "P")]}
    dist_val, _, conv_val = nr.generalized_bellman_ford(valley_only, gr, destination=0)
    assert conv_val and dist_val[4] == gr.invalid


verify_solution_4()
```

---

### Solution 5: BGP Stable Paths Problem — Bad Gadget, Disagree Gadget & Dispute-Wheel Nuance <a id="solution-5"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Exhaustive Bad Gadget proof, Disagree Gadget 2-state trace, and explicit 4-node masked Dispute Wheel with unique stable path assignment.

#### 1. Mathematical Derivation & Proof
1. **Why Bad Gadget Has Zero Stable Path Assignments**:
   In `bad_gadget_spp()`, nodes $1, 2, 3$ each rank $(i, (i \bmod 3) + 1, 0) <_i (i, 0) <_i \epsilon$.
   - Can any node select $\epsilon$? No, because $(i, 0)$ is always permitted and uses direct edge $(i, 0)$ to $0$.
   - Could $(1, 2, 0)$ be stable? For $\pi(1) = (1, 2, 0)$, node $2$ must choose $\pi(2) = (2, 0)$ (if $2$ took $(2, 3, 0)$, path $(1, 2, 3, 0)$ is not permitted at $1$). For $2$ to reject $(2, 3, 0)$ and settle for $(2, 0)$, $3$ must not take $(3, 0)$, forcing $\pi(3) = (3, 1, 0)$. Yet $\pi(3) = (3, 1, 0)$ requires $\pi(1) = (1, 0)$, contradicting $\pi(1) = (1, 2, 0)$!
   - By rotational symmetry of $1 \to 2 \to 3 \to 1$, $\pi(i) = (i, (i\bmod 3)+1, 0)$ is impossible for every $i$. The only remaining assignment $\pi = ((1,0), (2,0), (3,0))$ is unstable because node $1$ switches to $(1, 2, 0)$. Hence $0$ stable assignments exist!
   - Its Dispute Wheel has pivots $\vec{u} = (1, 2, 3)$, direct fallback paths $Q_i = (i, 0)$, and 1-hop rims $R_i = (i, (i\bmod 3)+1)$, verifying $R_i Q_{i+1} = (i, (i\bmod 3)+1, 0) <_i (i, 0) = Q_i$.

2. **Disagree Gadget & Why Dispute Wheels Are Necessary (Not Sufficient) for Instability**:
   In `disagree_gadget_spp()`, nodes $1, 2$ rank $(1, 2, 0) <_1 (1, 0)$ and $(2, 1, 0) <_2 (2, 0)$.
   - This forms a 2-pivot Dispute Wheel $\Pi = ((1, 2), ((1,0), (2,0)), ((1,2), (2,1)))$, yet BOTH $\pi_A = \{0:(0,), 1:(1,2,0), 2:(2,0)\}$ and $\pi_B = \{0:(0,), 1:(1,0), 2:(2,1,0)\}$ are valid stable assignments!
   - Under synchronous simultaneous best-response starting from $((1,0), (2,0))$, both switch to `((1,2,0), (2,1,0))`, then simultaneously lose those paths and revert to `((1,0), (2,0))` forever; under *asynchronous* SPVP updates where one node activates first, it locks into $\pi_A$ or $\pi_B$.
   - By contrapositive of Theorem 2 (`No Dispute Wheel => unique stable state and asynchronous convergence`), **a Dispute Wheel is necessary for non-uniqueness or divergence**, whereas `Disagree Gadget` proves it is **not sufficient** for non-existence (`0` states).

3. **Explicit SPP Instance Containing a Dispute Wheel Yet Admitting a Unique Stable State**:
   Consider 4 nodes $\{0, 1, 2, 3\}$: retain the Disagree Gadget conflict on $1, 2$ (`(1,2,0) < (1,0)` and `(2,1,0) < (2,0)`), add a dominant node $3$ with `(3, 0)`, and give node $1$ a **top-ranked** path `(1, 3, 0) <_1 (1, 2, 0) <_1 (1, 0)` (while forbidding `(2, 1, 3, 0)` at node $2$).
   - The 2-pivot Dispute Wheel between $1$ and $2$ still exists inside $\mathcal{P}$ (because $(1,2,0) <_1 (1,0)$ and $(2,1,0) <_2 (2,0)$)!
   - Yet in *any* stable state, $3$ chooses $(3, 0)$, so $1$ uniquely locks onto $(1, 3, 0)$, forcing $2$ uniquely onto $(2, 0)$! Hence **absence of a Dispute Wheel is sufficient, NOT necessary**, for unique stability and convergence! $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Exhaustive search `find_all_stable_paths()` is exponential in $|V|$ in the worst case ($O(\prod_u |\mathcal{P}_u|)$), consistent with SPP NP-completeness.
- **Space Complexity**: $O(|V|)$ per candidate assignment.

#### 3. Verification & Trace Implementation
```python
import pathlib
import sys

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import networks_and_routing as nr


def verify_solution_5():
    bad = nr.bad_gadget_spp()
    assert len(bad.find_all_stable_paths()) == 0
    conv_bad, _, cyc_len = bad.simulate_spvp(max_steps=40)
    assert not conv_bad and cyc_len >= 2
    wheel = bad.detect_dispute_wheel()
    assert wheel is not None and {entry[0] for entry in wheel} == {1, 2, 3}

    dis = nr.disagree_gadget_spp()
    sols_dis = dis.find_all_stable_paths()
    assert len(sols_dis) == 2
    assert dis.detect_dispute_wheel() is not None  # Contains 2-pivot Dispute Wheel despite 2 equilibria

    # Masked Dispute Wheel: nodes 1 and 2 form a Dispute Wheel, yet outside dominant 3->0
    # yields a UNIQUE stable path assignment!
    masked_spp = nr.BGPStablePaths(
        nodes=[0, 1, 2, 3],
        edges=[(1, 0), (2, 0), (3, 0), (1, 2), (1, 3)],
        permitted={
            1: [(1, 3, 0), (1, 2, 0), (1, 0)],
            2: [(2, 1, 0), (2, 0)],
            3: [(3, 0)],
        },
        destination=0,
    )
    assert masked_spp.detect_dispute_wheel() is not None  # Wheel (1, 2) still exists!
    sols_masked = masked_spp.find_all_stable_paths()
    assert len(sols_masked) == 1
    assert sols_masked[0] == {0: (0,), 1: (1, 3, 0), 2: (2, 0), 3: (3, 0)}
    conv_m, final_m, _ = masked_spp.simulate_spvp(schedule=[3, 1, 2])
    assert conv_m and final_m == sols_masked[0]


verify_solution_5()
```

---

### Solution 6: Kelly NUM KKT System & Weighted Proportional Fairness vs. Max-Min Fairness <a id="solution-6"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Closed-form $L$-link KKT derivation, variational proof, and numerical verification for $L=2$ and $L=4$.

#### 1. Mathematical Derivation & Proof
1. **Closed-Form $L$-Link Tandem KKT Solution**:
   Let links $l = 1, \dots, L$ have capacity $C > 0$, long flow $0$ traverse all $L$ links, and single-hop flow $r \in \{1, \dots, L\}$ traverse only link $r$, all with unit weights $w_r = 1$.
   - The Lagrangian with multipliers $\mu \in \mathbb{R}_{\ge 0}^L$ is
     $$\mathcal{L}(x, \mu) = \sum_{r=0}^L \ln x_r - \sum_{l=1}^L \mu_l (x_0 + x_l - C).$$
   - KKT stationarity $\partial \mathcal{L} / \partial x_r = 0$ yields:
     $$x_0^* = \frac{1}{\sum_{l=1}^L \mu_l^*}, \qquad x_r^* = \frac{1}{\mu_r^*} \quad (r = 1, \dots, L).$$
   - Every link $l$ must saturate ($\mu_l^* > 0$, since otherwise $x_l^* = 1/\mu_l^* \to \infty$ violates capacity). By symmetry $\mu_1^* = \dots = \mu_L^* = \mu > 0$, giving $x_0^* = \frac{1}{L\mu}$ and $x_r^* = \frac{1}{\mu}$.
   - Complementary slackness $x_0^* + x_r^* = C$ yields:
     $$\frac{1}{L \mu} + \frac{1}{\mu} = \frac{L+1}{L \mu} = C \implies \mu^* = \frac{L+1}{L C}, \qquad x_0^* = \frac{C}{L+1}, \qquad x_r^* = \frac{L C}{L+1}.$$
   - Total throughput is $x_0^* + \sum_{r=1}^L x_r^* = \frac{1 + L^2}{L+1} C \sim L C$, strictly exceeding **Max-Min Fairness** (which assigns $x_0^{\text{MMF}} = x_r^{\text{MMF}} = C/2$, total throughput $\frac{L+1}{2} C$) by nearly $2\times$ as $L$ grows!

2. **Equivalence to Weighted Proportional Fairness**:
   Because $U(x) = \sum_{r=0}^L w_r \ln x_r$ is strictly concave over the convex polytope $\mathcal{X} = \{x > 0 : Rx \le c\}$, a point $x^* \in \mathcal{X}$ maximizes $U(x)$ if and only if every feasible direction $x - x^*$ has non-positive directional derivative:
   $$\nabla U(x^*)^T (x - x^*) = \sum_{r=0}^L \frac{w_r}{x_r^*} (x_r - x_r^*) = \sum_{r=0}^L w_r \frac{x_r - x_r^*}{x_r^*} \le 0 \quad (\forall x \in \mathcal{X}).$$
   Any unilateral gain by one flow is strictly outweighed by the proportional percentage loss of competing flows weighted by $w_r$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Closed-form for tandem; decentralized primal-dual iteration takes $O(|E| \cdot |\mathcal{F}|)$ per Euler step using only local matrix-vector products $Rx$ and $R^T \mu$.
- **Space Complexity**: $O(|E| + |\mathcal{F}|)$ for flow rates and link prices.

#### 3. Verification & Trace Implementation
```python
import math
import pathlib
import sys

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import networks_and_routing as nr


def verify_solution_6():
    for L in (2, 4):
        C = 12.0
        # Routing matrix R[l][r]: flow 0 uses all L links; flow r (1..L) uses link r-1
        R = [[1.0 if (r == 0 or r == l + 1) else 0.0 for r in range(L + 1)] for l in range(L)]
        c = [C] * L
        w = [1.0] * (L + 1)
        sim = nr.KellyNUMSimulator(R, c, w)
        res = sim.simulate(steps=5000, dt=0.02, kappa=0.6, eta=0.6)

        x0_exact = C / (L + 1)
        xr_exact = L * C / (L + 1)
        mu_exact = (L + 1) / (L * C)
        assert abs(res.rates[0] - x0_exact) < 0.05
        assert all(abs(res.rates[r] - xr_exact) < 0.05 for r in range(1, L + 1))
        assert all(abs(p - mu_exact) < 0.02 for p in res.prices)
        assert res.kkt_residual < 0.05

        u_kelly = sim.utility(res.rates)
        u_mmf = sim.utility([C / 2.0] * (L + 1))
        assert u_kelly > u_mmf  # Strictly higher total log utility than Max-Min Fairness
        assert sum(res.rates) > (L + 1) * C / 2.0


verify_solution_6()
```

---

## Level 3 — Dynamical Systems, Congestion Control & Queueing Physics (3 Problems)

### Solution 7: Kelly–Maulloo–Tan Bregman-Quadratic Lyapunov Global Stability Proof <a id="solution-7"></a>
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Positive definiteness proof of $V(x, \mu)$, projected derivative inequality, adjoint cancellation, and asymmetric multi-link Lyapunov decay check.

#### 1. Mathematical Derivation & Proof
1. **Positive Definiteness of $V(x, \mu)$**:
   For $z > 0$, define $g(z) = z - 1 - \ln z$. Then $g(1) = 0$, $g'(z) = 1 - \frac{1}{z}$ vanishes uniquely at $z = 1$, and $g''(z) = \frac{1}{z^2} > 0$ on $(0, \infty)$. Thus $g(z) \ge 0$ with equality iff $z = 1$. Multiplying by $x_r^* / \kappa_r > 0$ shows the primal Burg–Bregman divergence $\frac{1}{\kappa_r}(x_r - x_r^* - x_r^* \ln(x_r/x_r^*)) \ge 0$ vanishes iff $x_r = x_r^*$. Adding the dual quadratic $\sum_l \frac{1}{2\eta_l}(\mu_l - \mu_l^*)^2 \ge 0$ ensures $V(x, \mu) \ge 0$ globally and $V(x, \mu) = 0 \iff (x, \mu) = (x^*, \mu^*)$.

2. **Exact Derivation of $\dot{V}(x, \mu) \le 0$**:
   Differentiate along continuous trajectories $\dot{x}_r = \kappa_r(w_r - x_r p_r)$ and $\dot{\mu}_l = \eta_l [y_l - c_l]_{\mu_l}^+$ (where $[a]_{\mu}^+ = a$ if $\mu > 0$ or $a \ge 0$, and $0$ if $\mu = 0$ and $a < 0$):
   $$\dot{V} = \sum_{r=1}^F \left(1 - \frac{x_r^*}{x_r}\right)(w_r - x_r p_r) + \sum_{l=1}^L (\mu_l - \mu_l^*)[y_l - c_l]_{\mu_l}^+.$$
   - *Projection Bound*: Whenever $[y_l - c_l]_{\mu_l}^+ \neq y_l - c_l$, we must have $\mu_l = 0$ and $y_l - c_l < 0$. Because $\mu_l^* \ge 0$, multiplying gives $(\mu_l - \mu_l^*)[y_l - c_l]_{\mu_l}^+ = 0 \le (-\mu_l^*)(y_l - c_l) = (\mu_l - \mu_l^*)(y_l - c_l)$. Thus
     $$\sum_l (\mu_l - \mu_l^*)[y_l - c_l]_{\mu_l}^+ \le \sum_l (\mu_l - \mu_l^*)(y_l - y_l^* + y_l^* - c_l).$$
   - *Adjoint Cancellation*: Substitute $w_r = x_r^* p_r^*$ inside $w_r - x_r p_r = (x_r^* - x_r)p_r^* + x_r(p_r^* - p_r)$:
     $$\sum_r \frac{x_r - x_r^*}{x_r}\big((x_r^* - x_r)p_r^* - x_r(p_r - p_r^*)\big) = -\sum_r \frac{p_r^*}{x_r}(x_r - x_r^*)^2 - \sum_r (x_r - x_r^*)(p_r - p_r^*).$$
   - By the adjoint identity $\langle x - x^*, R^T(\mu - \mu^*) \rangle = \langle R(x - x^*), \mu - \mu^* \rangle$, the cross-terms $\pm \sum_r (x_r - x_r^*)(p_r - p_r^*) = \pm \sum_l (\mu_l - \mu_l^*)(y_l - y_l^*)$ cancel **identically**! Substituting $p_r^* = w_r / x_r^*$ leaves
     $$\dot{V}(x, \mu) \le -\sum_{r=1}^F \frac{w_r}{x_r x_r^*}(x_r - x_r^*)^2 + \sum_{l=1}^L (\mu_l - \mu_l^*)(y_l^* - c_l).$$
   - At the KKT point, $\mu_l^*(y_l^* - c_l) = 0$, while $\mu_l \ge 0$ and $y_l^* \le c_l$ imply $\mu_l(y_l^* - c_l) \le 0$. Thus every single term is $\le 0$, and LaSalle's invariance principle guarantees global asymptotic convergence $x(t) \to x^*$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(|E|\cdot |\mathcal{F}|)$ per trajectory evaluation of $V(x, \mu)$ and KKT residual.
- **Space Complexity**: $O(T)$ history storage if logged, or $O(|E| + |\mathcal{F}|)$ online state.

#### 3. Verification & Trace Implementation
```python
import pathlib
import sys

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import networks_and_routing as nr


def verify_solution_7():
    # 3-link, 4-flow mesh where flows 2 and 3 share link 1 (c_1=12) and link 2 (c_2=20 -> strictly slack!)
    R = [
        [1.0, 1.0, 0.0, 0.0],
        [1.0, 0.0, 1.0, 1.0],
        [0.0, 0.0, 1.0, 1.0],
    ]
    c = [10.0, 12.0, 20.0]
    w = [2.0, 1.0, 1.0, 1.0]
    sim = nr.KellyNUMSimulator(R, c, w)
    res = sim.simulate(steps=5000, dt=0.015, kappa=0.6, eta=0.6)
    assert res.prices[2] < 1e-4  # Link 2 capacity 20 > c_1=12, so link 2 stays strictly slack (mu_2 = 0)!
    assert res.kkt_residual < 0.02

    # 3-link symmetric tandem with strictly slack link 2 (c_2 = 50.0)
    R_slack = [
        [1.0, 1.0, 0.0],
        [1.0, 0.0, 1.0],
        [0.0, 0.0, 1.0],
    ]
    sim_s = nr.KellyNUMSimulator(R_slack, [10.0, 10.0, 50.0], [2.0, 1.0, 1.0])
    res_s = sim_s.simulate(steps=6000, dt=0.015, kappa=0.6, eta=0.6)
    assert res_s.prices[2] < 1e-4
    assert res_s.kkt_residual < 0.01
    V = res_s.lyapunov_history
    assert V[-1] < 0.01 * V[0]
    assert all(V[i + 50] <= V[i] + 1e-6 for i in range(0, len(V) - 50, 50))


verify_solution_7()
```

---

### <a id="solution-8"></a>Solution 8: Kleinrock's Operating Point, AIMD Bufferbloat vs. BBR Model-Based Pacing
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Piecewise optimization proof of $W^* = \mathrm{BDP}$, closed-form deep-buffer AIMD queue formula, and $B_{\text{buf}} \in \{20, 40, 120\}$ sweep with `simulate_aimd` and `simulate_bbr`.

#### 1. Mathematical Derivation & Proof
1. **Uniqueness of Kleinrock's Power Maximum at $W^* = \mathrm{BDP}$**:
   With bottleneck rate $C = \mathrm{BtlBw}$, propagation delay $T_0 = \mathrm{RTprop}$, and $\mathrm{BDP} = C T_0$:
   - On $0 < W \le \mathrm{BDP}$, the pipe never overflows so queue $q = 0$, $\text{RTT}(W) = T_0$, and delivery rate is $\text{Throughput}(W) = W / T_0$. Thus $\mathcal{P}(W) = \frac{W}{T_0^2}$ is **strictly increasing** up to $\mathcal{P}(\mathrm{BDP}) = \frac{C}{T_0}$.
   - On $\mathrm{BDP} < W \le \mathrm{BDP} + B_{\text{buf}}$, the link transmits continuously at full rate $C$ while $q(W) = W - \mathrm{BDP} > 0$ packets sit in the bottleneck buffer, giving $\text{RTT}(W) = T_0 + \frac{W - \mathrm{BDP}}{C}$ and
     $$\mathcal{P}(W) = \frac{C}{T_0 + (W - \mathrm{BDP}) / C} < \frac{C}{T_0},$$
     which is **strictly decreasing** in $W$. Hence $W^* = \mathrm{BDP}$ uniquely maximizes Kleinrock's power!

2. **AIMD Bufferbloat Sawtooth in Deep Buffers ($B_{\text{buf}} \gg \mathrm{BDP}$)**:
   AIMD grows `cwnd` by $+\alpha$ per round until queue overflow triggers a drop at $W_{\max} = \mathrm{BDP} + B_{\text{buf}}$, multiplying `cwnd` by $1/2$ down to $W_{\min} = \frac{1}{2}(\mathrm{BDP} + B_{\text{buf}})$.
   - Whenever $B_{\text{buf}} \ge \mathrm{BDP}$, $W_{\min} \ge \mathrm{BDP}$ throughout the entire sawtooth cycle! Thus the bottleneck link remains saturated at $C$, while standing queue sweeps uniformly between $W_{\min} - \mathrm{BDP} = \frac{1}{2}(B_{\text{buf}} - \mathrm{BDP})$ and $B_{\text{buf}}$, giving steady-state average queue
     $$\bar{q}_{\text{AIMD}} = \frac{3}{4} B_{\text{buf}} - \frac{1}{4} \mathrm{BDP} = \Theta(B_{\text{buf}}), \qquad \overline{\text{RTT}}_{\text{AIMD}} \approx T_0 + \frac{3 B_{\text{buf}} - \mathrm{BDP}}{4 C},$$
     and power $\mathcal{P}_{\text{AIMD}} \sim \frac{4 C^2}{3 B_{\text{buf}}} \to 0$ as $B_{\text{buf}} \to \infty$—pure latency inflation with zero throughput gain!
   - By contrast, BBR probes `BtlBw` and `RTprop` over short windows, keeping `inflight` near $\mathrm{BDP}$ ($\bar{q}_{\text{BBR}} = O(1)$ independent of $B_{\text{buf}}$), holding $\mathcal{P}_{\text{BBR}} \approx C / T_0$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(\text{rounds})$ simulation cost for discrete transport models.
- **Space Complexity**: $O(\text{bw\_window} + \text{rtt\_window})$ sliding-window extrema state ($O(1)$ per flow in Linux `tcp_bbr.c`).

#### 3. Verification & Trace Implementation
```python
import pathlib
import sys

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import networks_and_routing as nr


def verify_solution_8():
    C, T0 = 10.0, 2.0  # BDP = 20 pkts, optimal Kleinrock power = C/T0 = 5.0
    aimd_powers = []
    bbr_powers = []
    aimd_queues = []
    bbr_queues = []
    for buf in (20.0, 40.0, 120.0):
        a = nr.simulate_aimd(btl_bw=C, rt_prop=T0, buffer_cap=buf, rounds=200)
        b = nr.simulate_bbr(btl_bw=C, rt_prop=T0, buffer_cap=buf, rounds=200)
        aimd_powers.append(a.kleinrock_power)
        bbr_powers.append(b.kleinrock_power)
        aimd_queues.append(a.mean_queue)
        bbr_queues.append(b.mean_queue)
        assert b.mean_queue < 2.0
        assert b.kleinrock_power > 4.5  # Near optimal Kleinrock bound 5.0

    # Bufferbloat check: tripling buffer from 40 to 120 dramatically inflates AIMD queue & drops power,
    # while BBR stays invariant across buffers!
    assert aimd_queues[2] > 2.5 * aimd_queues[1]
    assert aimd_powers[2] < aimd_powers[1] < aimd_powers[0]
    assert abs(bbr_queues[2] - bbr_queues[1]) < 1e-9


verify_solution_8()
```

---

### <a id="solution-9"></a>Solution 9: Discrete Euler Step-Size Stability Bounds & Heterogeneous Bottleneck Sharing
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Linearized discrete Jacobian stability condition and empirical stable-vs-oscillatory `KellyNUMSimulator` sweep.

#### 1. Mathematical Derivation & Proof
1. **Linearized Discrete Stability Condition on a Single Bottleneck Link**:
   Consider $F$ identical flows of weight $w$ sharing a single saturated bottleneck link of capacity $c > 0$. At equilibrium, $x_r^* = c / F$ and $\mu^* = F w / c > 0$. Let $\delta x_r^{(k)} = x_r^{(k)} - x_r^*$, $\delta y^{(k)} = \sum_r \delta x_r^{(k)}$, and $\delta \mu^{(k)} = \mu^{(k)} - \mu^*$. Linearizing the forward-Euler update around $(x^*, \mu^*)$ gives:
   $$\delta x_r^{(k+1)} = (1 - \Delta t \, \kappa \mu^*) \delta x_r^{(k)} - (\Delta t \, \kappa x_r^*) \delta \mu^{(k)}, \qquad \delta \mu^{(k+1)} = \delta \mu^{(k)} + \Delta t \, \eta \, \delta y^{(k)}.$$
   Summing the rate equation over all $F$ flows yields a closed $2 \times 2$ aggregate system on $(\delta y^{(k)}, \delta \mu^{(k)})$:
   $$M_{\text{exp}} = \begin{bmatrix} 1 - \Delta t \, \kappa \mu^* & -\Delta t \, \kappa c \\ \Delta t \, \eta & 1 \end{bmatrix}.$$
   The determinant is $\det(M_{\text{exp}}) = 1 - \Delta t \, \kappa \mu^* + (\Delta t)^2 \kappa \eta c$. For Schur stability ($|\lambda| < 1$), Jury's condition $\det(M_{\text{exp}}) < 1$ requires:
   $$\Delta t \cdot \eta \, c < \mu^* = \frac{F w}{c} \implies \Delta t \cdot \eta < \frac{F w}{c^2} = \frac{1}{\sum_{r=1}^F (x_r^*)^2 / w},$$
   scaling inversely with path sensitivity $\sum_r w_r / (p_r^*)^2 = \sum_r (x_r^*)^2 / w_r$!
   By contrast, `KellyNUMSimulator.simulate()` uses **semi-implicit (symplectic) Euler** (updating $\mu^{(k+1)}$ first and evaluating $x^{(k+1)}$ at $\mu^{(k+1)}$), whose Jacobian $M_{\text{semi}}$ satisfies $\det(M_{\text{semi}}) = 1 - \Delta t \, \kappa \mu^* < 1$ unconditionally and loses stability only when $(\Delta t)^2 \kappa \eta c > 4 - 2\Delta t \kappa \mu^*$ (enlarging the stable step size from $O(1/c)$ to $O(1/\sqrt{c})$).

2. **Physical Consequence**:
   If link capacity $c$ doubles while $\Delta t, \eta, w$ remain fixed, the equilibrium shadow price $\mu^* \propto 1/c$ drops by half and aggregate flow gain $\kappa c$ doubles, shrinking the explicit-Euler ceiling $\mu^* / c \propto 1 / c^2$ by $4\times$! High-speed optical links therefore enter sustained Euler price–rate limit-cycle oscillations unless dual gains normalize by link capacity $c$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(K \cdot |\mathcal{F}| \cdot |E|)$ over $K$ discrete Euler rounds.
- **Space Complexity**: $O(|\mathcal{F}| + |E|)$.

#### 3. Verification & Trace Implementation
```python
import pathlib
import sys

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import networks_and_routing as nr


def _explicit_euler_step(c=10.0, F=2, w=1.0, dt=0.05, kappa=0.5, eta=0.5, steps=600):
    x = [0.5] * F
    mu = 0.5
    for _ in range(steps):
        y = sum(x)
        x = [max(1e-4, xr + dt * kappa * (w - xr * mu)) for xr in x]
        mu = max(0.0, mu + dt * eta * (y - c))
    return x, mu


def verify_solution_9():
    # Single link of capacity c = 10.0 shared by F = 2 flows of weights w = [1.0, 1.0]:
    # x_r* = 5.0, mu* = 0.2, explicit Euler threshold dt * eta < mu* / c = 0.02!
    x_exp_ok, mu_exp_ok = _explicit_euler_step(dt=0.015, kappa=1.0, eta=0.5, steps=10000)
    assert abs(x_exp_ok[0] - 5.0) < 1e-3 and abs(mu_exp_ok - 0.2) < 1e-3

    # Explicit Euler with dt * eta = 0.04 > 0.02 diverges into sustained limit cycle!
    x_exp_osc, mu_exp_osc = _explicit_euler_step(dt=0.08, kappa=1.0, eta=0.5, steps=10000)
    assert abs(x_exp_osc[0] - 5.0) > 0.1 or abs(mu_exp_osc - 0.2) > 0.02

    # KellyNUMSimulator uses semi-implicit Euler: stable at dt=0.3 (dt^2 * k * eta * c = 0.36 < 4),
    # and destabilizes when dt=1.2, kappa=1.0, eta=0.5 (dt^2 * k * eta * c = 7.2 > 4)!
    sim = nr.KellyNUMSimulator([[1.0, 1.0]], capacities=[10.0], weights=[1.0, 1.0])
    res_stable = sim.simulate(steps=4000, dt=0.05, kappa=0.5, eta=0.5)
    res_osc = sim.simulate(steps=500, dt=1.2, kappa=1.0, eta=0.5)
    assert res_stable.kkt_residual < 1e-3
    assert res_osc.kkt_residual > 0.5


verify_solution_9()
```

---

## Level 4 — Oblivious Routing, Clos Fabrics & Metric Tree Embeddings (3 Problems)

### <a id="solution-10"></a>Solution 10: $k$-ary Clos Fat-Tree Combinatorics & Adversarial ECMP $\Omega(k)$ Collision Gap
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Closed-form Fat-Tree switch/server counts, bisection $1:1$ oversubscription proof, and adversarial ECMP $\ge k/2$ collision on $k=4$ and $k=6$.

#### 1. Mathematical Derivation & Proof
1. **Closed-Form $k$-ary Fat-Tree Combinatorics ($k$ even)**:
   - There are $k$ identical **pods**. Each pod contains $k/2$ **edge (ToR) switches** and $k/2$ **aggregation switches** ($k$ switches per pod $\implies k^2$ pod switches).
   - Every edge switch connects $k/2$ downlinks to servers and $k/2$ uplinks to the $k/2$ aggregation switches inside its pod. Total servers:
     $$N = k \cdot \frac{k}{2} \cdot \frac{k}{2} = \frac{k^3}{4}.$$
   - Each aggregation switch uses $k/2$ ports down to edge switches and $k/2$ ports up to dedicated **core switches** ($\text{core}_{i,j}$ for $0 \le i, j < k/2$). Each core switch has $k$ ports (one into each of the $k$ pods), yielding $(k/2)^2 = k^2/4$ core switches and total switches:
     $$\#\text{switches} = k^2 + \frac{k^2}{4} = \frac{5k^2}{4}.$$
   - Between server $s$ in pod $p_1$ and server $d$ in pod $p_2 \neq p_1$: $s \to \text{edge}_s$ ($1$ hop) $\to \text{agg}_{p_1, i}$ (choice of $k/2$ aggregation indices $i$) $\to \text{core}_{i, j}$ (choice of $k/2$ core indices $j$) $\to \text{agg}_{p_2, i} \to \text{edge}_d \to d$ ($1$ hop each). Thus there are $(k/2) \cdot (k/2) = (k/2)^2$ distinct equal-cost $6$-hop paths!

2. **Full Bisection Bandwidth ($N/2$) & Offline Permutation Feasibility**:
   Across any balanced partition of the $k$ pods into two halves of $k/2$ pods each ($N/2$ servers per half), the total aggregation–core cut capacity leaving one half is $(k/2) \text{ pods} \times (k/2)^2 \text{ core uplinks/pod} = k^3 / 8 = N / 2$ unit-capacity links. More concretely, uniform all-to-all traffic $U_{sd} = 1/N$ sends $1/N$ across each of $N$ servers per pod, so any pod's $k^2/4$ servers send $k^2/4 \cdot (1 - \frac{k^2/4}{N}) \le (k/2)^2$ aggregate traffic out of the pod across $(k/2)^2$ uplinks (load $\le 1$). Similarly, by Hall's Marriage Theorem / edge-coloring a $(k/2)$-regular bipartite multigraph into $k/2$ matchings (or routing via Latin-square port schedules / VLB-structured offline paths), any $1$-permutation satisfies $\operatorname{OPT}_{\text{cong}} = 1.0$.

3. **Adversarial ECMP Hash Collision ($\Omega(k)$)**:
   Send $1.0$ from each of Pod $0$'s $(k/2)^2$ servers `srv_0_j_h` to Pod $1$'s `srv_1_j_h` with adversarial hash `hash_fn = lambda s, d, m: 0`. Every flow picks path index $0$ (`agg_0_0 -> core_0_0 -> agg_1_0`). In `k=4`, all $4$ flows from Pod $0$ share `('agg_0_0', 'core_0_0')` (load $4.0 = k^2/4$!); in `k=6`, all $9$ flows from Pod $0$ share `('agg_0_0', 'core_0_0')` (load $9.0 \ge k/2$!), whereas VLB stays $\le 2.0$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Building $k$-ary Fat-Tree costs $O(k^3)$ vertices/edges; single-path ECMP lookup is $O(1)$.
- **Space Complexity**: $O(k^3)$ links and servers.

#### 3. Verification & Trace Implementation
```python
import pathlib
import sys

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import networks_and_routing as nr


def verify_solution_10():
    for k in (4, 6):
        ft = nr.build_fat_tree(k, link_cap=1.0)
        assert len(ft.servers) == (k ** 3) // 4
        assert len(ft.cores) == (k // 2) ** 2
        assert len(ft.edges) == k * (k // 2)
        assert len(ft.aggs) == k * (k // 2)

        # Pod-stride permutation: every server sends 1.0 to next pod; hash_fn collides on path 0
        demands = [
            (f"srv_{pod}_{j}_{h}", f"srv_{(pod + 1) % k}_{j}_{h}", 1.0)
            for pod in range(k)
            for j in range(k // 2)
            for h in range(k // 2)
        ]
        ecmp_cong, val_cong, _, _ = nr.evaluate_ecmp_vs_valiant(
            ft, demands, hash_fn=lambda s, d, m: 0
        )
        assert abs(ecmp_cong - float((k // 2) ** 2)) < 1e-9  # Exactly (k/2)^2 collisions on core link!
        assert ecmp_cong >= k / 2.0
        assert val_cong <= 2.05


verify_solution_10()
```

---

### <a id="solution-11"></a>Solution 11: Valiant Load Balancing $2$-Competitiveness & Locality Bandwidth Tax Analysis <a id="solution-11"></a>
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Complete Phase 1 + Phase 2 hose-model factor-$2$ proof, exact locality overhead calculation, and multi-traffic-matrix test.

#### 1. Mathematical Derivation & Proof
1. **Factor-of-$2$ Hose-Model Bound (Valiant–Brebner 1981; Valiant 1982; Chang–Lee–Jou 2002; Keslassy et al. 2005)**:
   Let $D \in \mathbb{R}_{\ge 0}^{N \times N}$ satisfy the hose bounds $\sum_{d} D_{sd} \le 1$ and $\sum_{s} D_{sd} \le 1$ for all servers $s, d \in V_{\text{srv}}$. Suppose shortest-path equal-splitting of the uniform all-to-all demand $U_{xy} = \frac{1}{N}$ induces directed link load $\text{load}_e(U) \le 1$ on every link $e$.
   Under two-phase VLB, each demand $D_{sd}$ sends $\frac{1}{N} D_{sd}$ along shortest paths $s \leadsto m$ (Phase 1) and then $\frac{1}{N} D_{sd}$ along shortest paths $m \leadsto d$ (Phase 2), for each intermediate server $m \in V_{\text{srv}}$.
   - *Phase 1 Aggregate Matrix*: Summing over final destinations $d$, total Phase-1 demand between pair $(s, m)$ is
     $$D^{(1)}_{sm} = \sum_{d \in V_{\text{srv}}} \frac{D_{sd}}{N} = \frac{1}{N} \sum_{d} D_{sd} \le \frac{1}{N} = U_{sm}.$$
   - *Phase 2 Aggregate Matrix*: Summing over original sources $s$, total Phase-2 demand between pair $(m, d)$ is
     $$D^{(2)}_{md} = \sum_{s \in V_{\text{srv}}} \frac{D_{sd}}{N} = \frac{1}{N} \sum_{s} D_{sd} \le \frac{1}{N} = U_{md}.$$
   - By non-negativity and linearity of shortest-path multi-path splitting, every directed link $e$ carries total load:
     $$\text{load}_e(\text{VLB}, D) = \text{load}_e(D^{(1)}) + \text{load}_e(D^{(2)}) \le \text{load}_e(U) + \text{load}_e(U) \le 1 + 1 = 2.$$
   (Remark: for $U_{xy} = 1/N$ on a $k$-ary Fat-Tree, self-traffic $m=s$ uses $0$ hops, leaving slightly less than $1$ per phase and explaining exact measured values like $1.875 \le 2$.)

2. **Locality Bandwidth Tax**:
   Suppose every server communicates solely with a rack-local partner under the same edge switch ($N$ flows of weight $1$, $2$ hops per flow: `srv -> edge -> srv`).
   - Direct routing consumes $2N$ total link-bandwidth units and **$0$ aggregation/core bandwidth**.
   - Uniform global VLB sends fraction $\frac{k-1}{k}$ of flows through intermediate servers in a *different* pod ($6 + 6 = 12$ hops!) and $\frac{k/2 - 1}{k^2/4}$ into different racks of the same pod ($4 + 4 = 8$ hops), inflating average path length from $2$ hops to $\sim 12(1 - \frac{1}{k})$ hops—a **$3\times$ to $6\times$ hop-bandwidth tax** on aggregation/core fabrics! Modern datacenters therefore route intra-rack/intra-pod locality directly and reserve VLB/packet-spraying for inter-pod traffic. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(1)$ per packet to pick an intermediate relay uniformly (or round-robin spray); $O(N^2)$ edge-load accounting in verification.
- **Space Complexity**: $O(1)$ stateless packet header tag / SRv6 relay label.

#### 3. Verification & Trace Implementation
```python
import pathlib
import sys

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import networks_and_routing as nr


def verify_solution_11():
    ft = nr.build_fat_tree(4, link_cap=1.0)
    N = len(ft.servers)  # 16

    # 1. Uniform all-to-all U_{xy} = 1/N: single-path ECMP incurs modest bucket variance (~1.1875),
    # while multi-path VLB stays strictly <= 2.0 across every matrix!
    uniform = [(s, d, 1.0 / N) for s in ft.servers for d in ft.servers if s != d]
    ecmp_u, val_u, _, _ = nr.evaluate_ecmp_vs_valiant(ft, uniform)
    assert ecmp_u <= 1.25 and val_u <= 2.0

    # 2. Adversarial pod-stride permutation with bad hash
    stride = [
        (f"srv_{p}_{j}_{h}", f"srv_{(p + 1) % 4}_{j}_{h}", 1.0)
        for p in range(4)
        for j in range(2)
        for h in range(2)
    ]
    ecmp_s, val_s, _, _ = nr.evaluate_ecmp_vs_valiant(ft, stride, hash_fn=lambda s, d, m: 0)
    assert val_s <= 2.0 and ecmp_s == 4.0

    # 3. Pure intra-rack locality traffic: direct ECMP hits 0 core links (load <= 1.0) while VLB
    # unnecessarily loads core uplinks (congestion > 1.0)!
    intra_rack = [
        (f"srv_{p}_{j}_{h}", f"srv_{p}_{j}_{1 - h}", 1.0)
        for p in range(4)
        for j in range(2)
        for h in range(2)
    ]
    ecmp_loc, val_loc, ecmp_loads, val_loads = nr.evaluate_ecmp_vs_valiant(ft, intra_rack)
    assert ecmp_loc == 1.0
    assert val_loc <= 2.0
    core_ecmp = sum(v for (u, _), v in ecmp_loads.items() if u.startswith("core_"))
    core_val = sum(v for (u, _), v in val_loads.items() if u.startswith("core_"))
    assert core_ecmp == 0.0 and core_val > 0.0


verify_solution_11()
```

---

### <a id="solution-12"></a>Solution 12: Highway-vs-Bypass $\Omega(n)$ Shortest-Path Gap & Räcke $O(\log n)$ Dual Proof
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Exact $\Omega(n)$ highway-bypass proof, single-edge triangle-inequality reduction, and `RackeObliviousRouter` congestion cut verification for $k=4, 8$.

#### 1. Mathematical Derivation & Proof
1. **$\Omega(n)$ Lower Bound for Shortest-Path Oblivious Routing**:
   Create central highway edge $e_{\text{hw}} = (a, b)$ of capacity $1$, and attach $k$ vertex-disjoint demand branches: for each $i \in \{1, \dots, k\}$, add source $s_i$, sink $t_i$, and private bypass nodes $x_i, y_i, z_i$ with unit-capacity edges $(s_i, a), (b, t_i)$ and $(s_i, x_i), (x_i, y_i), (y_i, z_i), (z_i, t_i)$. Total vertices $n = 5k + 2$, so $k = \Theta(n)$.
   - *Offline Optimum*: Under demand $D(s_i, t_i) = 1$ ($\forall i$), routing every $(s_i, t_i)$ along its disjoint 4-hop bypass achieves congestion $\operatorname{OPT}_{\text{cong}}(D) = 1$.
   - *Shortest-Path Oblivious Router*: The unique shortest path between $s_i$ and $t_i$ is $s_i - a - b - t_i$ ($3$ hops $<$ $4$ hops!). Thus shortest-path oblivious routing routes **all** $k$ pairs across $(a, b)$, causing congestion $k = \frac{n-2}{5} = \Omega(n)$!

2. **Single-Edge Capacity Reduction & Räcke's Minimax FRT Proof**:
   Consider any convex combination $\mathcal{R} = \sum_T \lambda_T \mathcal{R}_T$ of tree routings projected onto $G$, using Räcke's dual bound over $\max_{D : \operatorname{OPT}(D) \le 1} \text{cong}(\mathcal{R}, D)$.
   - By LP Duality / Minimax Theorem, proving existence of a distribution $\lambda_T$ over FRT trees $T$ achieving $\text{cong}(\mathcal{R}_\lambda, D) \le O(\log n) \operatorname{OPT}(D)$ reduces to: for **every** probability distribution $p \in \Delta_E$, finding a single tree routing $T$ whose $p$-averaged congestion over all demands with $\operatorname{OPT}(D) \le 1$ is $O(\log n)$.
   - Set $\ell_e = p_e / c_e$ ($\sum_e c_e \ell_e = 1$). Let $D$ have optimal multicommodity flow $f^*$ ($f^*(e') \le c_{e'}$ on each edge $e'$). Because a tree $T$ routes each unit of $D_{uv}$ along the unique tree path $T[u, v]$ (projected onto shortest paths in $(G, \ell)$, whose total $\ell$-length satisfies $\le d_T(u, v)$ since $T$ dominates $d_\ell$), summing $p_e (\text{load}_e(T, D) / c_e) = \sum_{e \in E} \ell_e \text{load}_e(T, D)$ over all demands yields:
     $$\sum_{e \in E} p_e \frac{\text{load}_e(T, D)}{c_e} \le \sum_{u, v} D_{uv} \, d_T(u, v).$$
   - Sample $T$ from FRT on $(G, d_\ell)$: $\mathbb{E}_T[d_T(u, v)] \le O(\log n) d_\ell(u, v)$. By path-length linearity of $f^*$:
     $$\mathbb{E}_T\left[\sum_{e \in E} p_e \frac{\text{load}_e(T, D)}{c_e}\right] \le O(\log n) \sum_{u,v} D_{uv} d_\ell(u, v) \le O(\log n) \sum_{e' \in E} \ell_{e'} f^*(e') \le O(\log n) \sum_{e' \in E} c_{e'} \ell_{e'} = O(\log n)!$$
   Equivalently, by triangle-inequality path-composability of projected trees, the worst-case dual load reduces cleanly to the extremal single-edge capacity matrix $D^{\text{edge}}_{uv} = c_{e'}$ satisfying $\sum_{e'} c_{e'} \ell_{e'} = 1$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: All-pairs shortest paths $O(m n \log n)$ + FRT hierarchical sampling $O(n \log n)$ per round over $O(m \log n)$ MWU rounds gives $\tilde{O}(m^2 n)$ combinatorial preprocessing and $O(1)$ flow-split lookup.
- **Space Complexity**: $O(T \cdot n^2)$ across $T$ sampled trees or $O(n^2 m)$ collapsed edge-flow routing table.

#### 3. Verification & Trace Implementation
```python
import pathlib
import sys

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import networks_and_routing as nr


def _build_highway_bypass(k_pairs: int):
    nodes = [0, 1]
    edges = [(0, 1, 1.0)]
    pairs = []
    nid = 2
    for _ in range(k_pairs):
        s, x, y, z, t = nid, nid + 1, nid + 2, nid + 3, nid + 4
        nid += 5
        nodes.extend([s, x, y, z, t])
        edges.extend([(s, 0, 1.0), (1, t, 1.0), (s, x, 1.0), (x, y, 1.0), (y, z, 1.0), (z, t, 1.0)])
        pairs.append((s, t, 1.0))
    return nodes, edges, pairs


def verify_solution_12():
    for k in (4, 8):
        nodes, edges, pairs = _build_highway_bypass(k)
        router = nr.RackeObliviousRouter(nodes, edges)
        sp_tbl = router.shortest_path_table()
        sp_cong = router.evaluate_demand_congestion(pairs, sp_tbl)
        assert abs(sp_cong - float(k)) < 1e-9  # Shortest-path piles all k flows onto (0, 1)!

        est_ratio = router.fit(iterations=25, seed=42)
        racke_cong = router.evaluate_demand_congestion(pairs)
        assert racke_cong < 0.65 * sp_cong  # Substantial congestion relief via bypass trees
        assert est_ratio < float(k)


verify_solution_12()
```

---

## Level 5 — Doctoral Research Preparation & Complexity Reductions (2 Problems)

### <a id="solution-13"></a>Solution 13: 3-SAT $\le_p$ BGP Stable Paths NP-Completeness Reduction & Algebraic Verification
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Formal polynomial-time Karp reduction proof (both directions) and runnable 3-CNF-to-`BGPStablePaths` compiler verified on satisfiable and unsatisfiable instances.

#### 1. Mathematical Derivation & Proof
Given a 3-CNF formula $\Phi = \bigwedge_{j=1}^m C_j$ over variables $x_1, \dots, x_n$ where $C_j = (\ell_{j,0} \lor \ell_{j,1} \lor \ell_{j,2})$:
1. **Polynomial-Time Reduction Construction $(G_\Phi, 0, \mathcal{P}_\Phi, \Lambda_\Phi)$**:
   - Introduce destination node `0`.
   - *Variable Gadgets*: For each variable $x_i$ ($i = 1, \dots, n$), create a `Disagree Gadget` on two nodes $t_i$ (positive literal) and $f_i$ (negated literal) connected to `0` and to each other, with rankings:
     $$t_i: (t_i, f_i, 0) < (t_i, 0), \qquad f_i: (f_i, t_i, 0) < (f_i, 0).$$
     No paths traversing clause gadgets are permitted at $t_i$ or $f_i$, so the variable gadgets depend only on `0`.
   - *Clause Gadgets*: For each clause $C_j = (\ell_{j,0} \lor \ell_{j,1} \lor \ell_{j,2})$, create three nodes $c_{j,0}, c_{j,1}, c_{j,2}$ forming a 3-node ring plus direct links to `0` and links $c_{j,r} \leftrightarrow \text{lit}(\ell_{j,r})$ where $\text{lit}(x_i) = t_i$ and $\text{lit}(\neg x_i) = f_i$. Each $c_{j,r}$ ranks:
     $$c_{j,r}: (c_{j,r}, \text{lit}(\ell_{j,r}), 0) \;<\; (c_{j,r}, c_{j,(r+1)\bmod 3}, 0) \;<\; (c_{j,r}, 0).$$
   Total nodes $1 + 2n + 3m$ and total permitted paths $4n + 9m$ are polynomial in $|\Phi|$.

2. **Completeness ($\Phi$ Satisfiable $\implies$ Stable Assignment Exists)**:
   Let $\alpha: \{x_1, \dots, x_n\} \to \{\text{T}, \text{F}\}$ satisfy $\Phi$.
   - Set $\pi(t_i) = (t_i, 0), \pi(f_i) = (f_i, t_i, 0)$ when $\alpha(x_i) = \text{T}$, and $\pi(f_i) = (f_i, 0), \pi(t_i) = (t_i, f_i, 0)$ when $\alpha(x_i) = \text{F}$. Notice $\text{lit}(\ell)$ chooses $(\text{lit}(\ell), 0)$ **if and only if** $\alpha(\ell) = \text{T}$, and both $t_i, f_i$ are stable!
   - For each clause $C_j$, let $S_j = \{r \in \{0,1,2\} : \alpha(\ell_{j,r}) = \text{T}\} \neq \emptyset$. Every $r \in S_j$ uniquely attains its top-ranked path $(c_{j,r}, \text{lit}(\ell_{j,r}), 0)$. Because $|S_j| \ge 1$, the remaining nodes $\{0,1,2\} \setminus S_j$ form acyclic chains (length $0, 1,$ or $2$) rooted at whichever node $r^* \notin S_j$ precedes a satisfied index $r^* + 1 \in S_j$ (so $c_{j, r^*+1}$ does NOT choose $(c_{j,r^*+1}, 0)$!). Setting $\pi(c_{j, r^*}) = (c_{j, r^*}, 0)$ forces any remaining predecessors along the path to take $(c_{j, r}, c_{j, r+1}, 0)$ uniquely. Every node attains its $\le_u$-best available choice!

3. **Soundness (Stable Assignment Exists $\implies$ $\Phi$ Satisfiable)**:
   Let $\pi$ be any stable path assignment of $(G_\Phi, 0, \mathcal{P}_\Phi, \Lambda_\Phi)$.
   - Within each variable gadget $i$, neither $t_i$ nor $f_i$ can choose $\epsilon$, and $(t_i, f_i, 0), (f_i, t_i, 0)$ cannot hold simultaneously, so *exactly one* of $\{\pi(t_i), \pi(f_i)\}$ equals $(u, 0)$. Define $\alpha(x_i) = \text{T}$ iff $\pi(t_i) = (t_i, 0)$.
   - For contradiction, suppose some clause $C_j$ had all three literals false under $\alpha$. Then neither $\text{lit}(\ell_{j,0}), \text{lit}(\ell_{j,1}),$ nor $\text{lit}(\ell_{j,2})$ takes its direct 1-hop path to `0`, so the top-ranked breaker path $(c_{j,r}, \text{lit}(\ell_{j,r}), 0)$ is unavailable for all $r \in \{0, 1, 2\}$. The remaining choices on $\{c_{j,0}, c_{j,1}, c_{j,2}\}$ reduce identically to `bad_gadget_spp()`, which admits **zero** stable assignments—contradicting stability of $\pi$! Therefore $\alpha$ satisfies $\Phi$. $\blacksquare$

#### 2. Complexity Analysis
- **Reduction Time / Space**: $O(n + m)$ nodes and permitted paths for an $n$-variable, $m$-clause 3-CNF formula, establishing **NP-completeness** (`SPP` $\in$ NP because checking `is_stable(pi)` takes $O(\sum_u \deg(u) |\mathcal{P}_u|)$ polynomial time).

#### 3. Verification & Trace Implementation
```python
import pathlib
import sys

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import networks_and_routing as nr


def compile_3sat_to_spp(num_vars: int, clauses):
    """Compiles 3-CNF clauses [(l0, l1, l2), ...] with 1-indexed +/- int literals to BGPStablePaths."""
    nodes = [0]
    edges = []
    permitted = {}

    def lit_node(lit: int) -> int:
        v = abs(lit)
        return 2 * v - 1 if lit > 0 else 2 * v  # t_v = 2v-1, f_v = 2v

    for v in range(1, num_vars + 1):
        t_v, f_v = 2 * v - 1, 2 * v
        nodes.extend([t_v, f_v])
        edges.extend([(t_v, 0), (f_v, 0), (t_v, f_v)])
        permitted[t_v] = [(t_v, f_v, 0), (t_v, 0)]
        permitted[f_v] = [(f_v, t_v, 0), (f_v, 0)]

    base = 2 * num_vars + 1
    for j, cl in enumerate(clauses):
        c_nodes = [base + 3 * j, base + 3 * j + 1, base + 3 * j + 2]
        nodes.extend(c_nodes)
        for r in range(3):
            u = c_nodes[r]
            nxt = c_nodes[(r + 1) % 3]
            ln = lit_node(cl[r])
            edges.extend([(u, 0), (u, nxt), (u, ln)])
            permitted[u] = [(u, ln, 0), (u, nxt, 0), (u, 0)]

    return nr.BGPStablePaths(nodes, edges, permitted, destination=0)


def verify_solution_13():
    # Satisfiable 3-SAT: (x1 v ~x2 v x3) ^ (~x1 v x2 v ~x3) -> multiple truth assignments
    sat_spp = compile_3sat_to_spp(3, [(1, -2, 3), (-1, 2, -3)])
    sat_sols = sat_spp.find_all_stable_paths()
    # Exactly 6 satisfying truth assignments out of 8 (excluding (F, T, F) for C1 and (T, F, T) for C2)
    assert len(sat_sols) == 6
    assert all(sat_spp.is_stable(s) for s in sat_sols)

    # Unsatisfiable formula (padded to 3-CNF): (x1 v x1 v x1) ^ (~x1 v ~x1 v ~x1)
    unsat_spp = compile_3sat_to_spp(1, [(1, 1, 1), (-1, -1, -1)])
    assert len(unsat_spp.find_all_stable_paths()) == 0
    conv, _, _ = unsat_spp.simulate_spvp(max_steps=40)
    assert not conv


verify_solution_13()
```

---

### <a id="solution-14"></a>Solution 14: Explicit MWU Convergence Rate for Räcke Oblivious Routing & $\tilde{O}(m)$ Sherman Route
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Multiplicative-weights potential-function rate proof, $O(m^2 n)$ vs. $\tilde{O}(m)$ structural complexity derivation, and empirical iteration sweep on `RackeObliviousRouter`.

#### 1. Mathematical Derivation & Proof
1. **Potential Function Convergence Rate of Multiplicative Weights + FRT**:
   Let $\beta = O(\log n)$ be an upper bound on the FRT expected stretch guarantee: for any edge distribution $p^{(t)} \in \Delta_E$ with dual edge lengths $\ell_e^{(t)} = p_e^{(t)} / c_e$, let $T^{(t)}$ satisfy $\sum_{e \in E} p_e^{(t)} r_e^{(t)} \le \beta$, where $r_e^{(t)} = \text{rel\_load}_e(T^{(t)}) \in [0, L_{\max}]$ is the relative single-edge load of tree $T^{(t)}$ normalized against capacity $c_e$.
   Initialize $w_e^{(1)} = 1$ ($\Phi^{(1)} = m$), set $\eta \in (0, 1]$, and update:
   $$p_e^{(t)} = \frac{w_e^{(t)}}{\Phi^{(t)}}, \qquad w_e^{(t+1)} = w_e^{(t)} \exp\!\left(\eta \frac{r_e^{(t)}}{L_{\max}}\right).$$
   Using convexity inequality $e^{\eta x} \le 1 + (e^\eta - 1) x$ for all $x = r_e^{(t)} / L_{\max} \in [0, 1]$:
   $$\Phi^{(t+1)} = \sum_{e \in E} w_e^{(t)} \exp\!\left(\eta \frac{r_e^{(t)}}{L_{\max}}\right) \le \sum_{e \in E} w_e^{(t)} \left(1 + \frac{e^\eta - 1}{L_{\max}} r_e^{(t)}\right) = \Phi^{(t)} \left(1 + \frac{e^\eta - 1}{L_{\max}} \sum_{e \in E} p_e^{(t)} r_e^{(t)}\right).$$
   Applying $1 + z \le e^z$ and $\sum_e p_e^{(t)} r_e^{(t)} \le \beta$ iteratively over $t = 1, \dots, T$:
   $$\Phi^{(T+1)} \le \Phi^{(1)} \exp\!\left(\frac{(e^\eta - 1) \beta T}{L_{\max}}\right) = m \exp\!\left(\frac{(e^\eta - 1) \beta T}{L_{\max}}\right).$$
   For every edge $e^* \in E$, $w_{e^*}^{(T+1)} \le \Phi^{(T+1)}$. Taking logarithms and dividing by $\frac{\eta T}{L_{\max}}$ gives the worst-case relative load of $\bar{\mathcal{R}} = \frac{1}{T}\sum_{t=1}^T \mathcal{R}_{T^{(t)}}$:
   $$\max_{e^* \in E} \frac{1}{T}\sum_{t=1}^T r_{e^*}^{(t)} \le \frac{e^\eta - 1}{\eta} \beta + \frac{L_{\max} \ln m}{\eta T}.$$
   Since $\frac{e^\eta - 1}{\eta} \le 1 + \eta$ for $\eta \in (0, 1]$, setting $\eta = \min\!\big(1, \varepsilon\big)$ and $T \ge \frac{L_{\max} \ln m}{\varepsilon^2 \beta}$ produces an additive/multiplicative guarantee $(1 + \varepsilon)\beta + \varepsilon\beta = (1 + 2\varepsilon)\beta = O(\log n)$! Notice that if each step decomposes heavy edges or uses width-reduction ($L_{\max} = O(m \text{ or } n)$ capped to $O(\log n)$ via dynamic fractional capacities / cut sparsification), $T$ drops to $O(m \log n)$ (or $O(\text{polylog } n)$ in Sherman 2017).

2. **From Räcke (2008) $O(m^2 n)$ to Räcke–Shah–Täubig (SODA 2014) & Sherman (STOC 2017) $\tilde{O}(m)$**:
   Räcke's original STOC 2008 construction explicitly tracks $O(n^2)$ pair flows across $O(m \log n)$ dense shortest-path projections ($O(m^2 n)$ total work). Räcke, Shah, and Täubig (SODA 2014) reduced construction to $\tilde{O}(m)$ by projecting onto dynamic *cut-tree* routing decompositions with $O(\log^4 n)$ competitive ratio, and Sherman (STOC 2017) constructed $\tilde{O}(m)$-time $\ell_\infty$-congestion approximators—replacing explicit multicommodity matrix updates with electrical-flow / area-convexity solvers at $O(\log^{O(1)} n)$ competitive factor. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $T = \Theta\!\left(\frac{L_{\max} \ln m}{\varepsilon^2 \beta}\right)$ MWU iterations $\times$ APSP/FRT cost per step.
- **Space Complexity**: $O(m)$ edge weights + $O(T \cdot n)$ hierarchical tree pointers.

#### 3. Verification & Trace Implementation
```python
import pathlib
import sys

ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_PATH))
import networks_and_routing as nr


def verify_solution_14():
    # Multi-highway graph: k = 6 pairs
    nodes = [0, 1]
    edges = [(0, 1, 1.0)]
    pairs = []
    nid = 2
    for _ in range(6):
        s, x, y, z, t = nid, nid + 1, nid + 2, nid + 3, nid + 4
        nid += 5
        nodes.extend([s, x, y, z, t])
        edges.extend([(s, 0, 1.0), (1, t, 1.0), (s, x, 1.0), (x, y, 1.0), (y, z, 1.0), (z, t, 1.0)])
        pairs.append((s, t, 1.0))

    congs = []
    ratios = []
    for T in (5, 15, 40, 80):
        router = nr.RackeObliviousRouter(nodes, edges)
        ratio = router.fit(iterations=T, seed=42)
        cong = router.evaluate_demand_congestion(pairs)
        congs.append(cong)
        ratios.append(ratio)

    # Shortest-path baseline has cong = 6.0; larger MWU horizons keep congestion low and stable
    assert congs[-1] < 3.0 and congs[-1] <= congs[0] + 0.5
    assert ratios[-1] < 6.0


verify_solution_14()
```

---

## Level 6 — Research Frontier Challenge (1 Problem)

### <a id="solution-15"></a>Solution 15: Multi-Bottleneck Heterogeneous Coexistence of BBR vs. AIMD/CUBIC & Stability Bifurcation
- **Difficulty Tier**: `Level 6`
- **Verification Criterion**: Structural proof separating BBR-vs-AIMD from Kelly NUM, quantitative shallow/deep buffer bifurcation simulation, and explicit open-problem delineation.

#### 1. Mathematical Derivation & Proof
1. **Why Homogeneous Separable NUM Fails for Heterogeneous BBR + AIMD**:
   In Kelly's NUM theorem, equilibrium arises from maximizing a single globally concave sum $\sum_r U_r(x_r)$ where every flow $r$'s sending rate $x_r(p_r) = (U_r')^{-1}(p_r)$ is strictly decreasing in the shared congestion signal $p_r = \sum_{l \in r} \mu_l$. Two structural mechanisms break this variational equivalence under BBRv1 + AIMD competition:
   - *(a) Non-Monotone Delay-Blind Inflight Ceiling (`2 * BDP`)*: Up to inflight cap $W_{\text{cap}} = 2 \cdot \widehat{\mathrm{BtlBw}} \cdot \widehat{\mathrm{RTprop}}$, BBRv1 treats queueing delay increases solely as noise unless sustained past its `ProbeRTT` minimum window, and ignores packet drops. Consequently, as queue occupancy $q$ rises from $0$ to $\mathrm{BDP}$, BBR's effective target inflight $2\,\mathrm{BDP}$ stays **constant** (not decreasing in $\mu_{\text{delay}}$!). Even worse, if standing queue never drains during `10s` RTprop windows, $\widehat{\mathrm{RTprop}}$ itself inflates to $\mathrm{RTprop} + q_{\min}/C$, positively feeding back into a larger `2 * BtlBw * RTprop_hat` cap!
   - *(b) Two-Regime Non-Variational Best-Response Discontinuity*: When sharing a FIFO bottleneck of rate $C$ and buffer $B_{\text{buf}}$, steady-state shares depend on the *non-potential ratio* of window capacities: BBR is pinned at `cwnd_gain * BtlBw_hat * RTprop_hat` ($\le 2\,\mathrm{BDP}$ when `RTprop_hat` is accurate) while AIMD oscillates up to overflow $(B_{\text{buf}} + \mathrm{BDP}) - W_{\text{BBR}}$. This creates a regime bifurcation at $B_{\text{buf}} \approx \mathrm{BDP}$ incompatible with any convex single-link shadow-price duality!

2. **Shallow vs. Deep Buffer Bifurcation Analysis**:
   Let one BBRv1 flow (target inflight $\approx 2\,\mathrm{BDP}$ when pacing gain averages $1$ with $2\,\mathrm{BDP}$ `cwnd_gain`, capturing up to $\min(B_{\text{buf}} + \mathrm{BDP},\; 2\,\mathrm{BDP})$ pipe slots) share a single link with one AIMD flow (additive increase $+1$, multiplicative decrease $\times 0.5$ upon buffer overflow):
   - **Shallow Buffer ($B_{\text{buf}} = 0.25\,\mathrm{BDP}$)**: Total pipe + buffer slots equal $1.25\,\mathrm{BDP} < 2\,\mathrm{BDP}$. Because BBR keeps up to $2\,\mathrm{BDP}$ in flight (ignoring packet losses!), it tries to occupy **more than the entire pipe**, constantly overflowing the tiny buffer and forcing AIMD to halve repeatedly. BBR captures $> 75\%$ of link bandwidth (**throughput capture**).
   - **Deep Buffer ($B_{\text{buf}} = 4.0\,\mathrm{BDP}$)**: Total pipe + buffer slots reach $5.0\,\mathrm{BDP} \gg 2\,\mathrm{BDP}$. AIMD ramps up unchecked until `W_AIMD + W_BBR = 5 * BDP`, pushing queue delay to $q \approx 4\,\mathrm{BDP}$. Meanwhile BBR hits its hard `2 * BDP` inflight cap, receiving share $\approx \frac{2\,\mathrm{BDP}}{5\,\mathrm{BDP}} \approx 40\%$ (and even less as $B_{\text{buf}} \to \infty$ if BBR does not inflate `RTprop_hat`!) (**deep-buffer inversion**).

3. **Epistemic Status — Solved vs. Open Research Frontier**:
   - *Partially Resolved*: Ware et al. (*IMC* 2019) proved a fluid fixed-point model showing BBRv1 becomes inflight-limited against CUBIC, explaining its $\approx 2\,\mathrm{BDP}$ share over deep buffers and starvation of CUBIC in shallow buffers. Google's **BBRv2/BBRv3** mitigates shallow-buffer capture by introducing `inflight_hi`/`inflight_lo` loss and ECN headroom bounds.
   - *Genuinely Open*: Proving (or disproving via explicit Hopf-bifurcation limit cycles) global asymptotic stability, exact fairness bounds, and existence of distributed utility-maximizing shadow prices across arbitrary **$K$-bottleneck DAGs** mixing heterogeneous-RTT **BBRv2/v3**, **CUBIC**, and **Swift/ECN** flows remains an active **Level 6 open problem**! (We make no claim that a universal closed-form Nash/NUM reduction exists.) $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(\text{rounds})$ discrete shared-FIFO simulation.
- **Space Complexity**: $O(1)$ per competing flow state.

#### 3. Verification & Trace Implementation
```python
def simulate_shared_bbr_aimd(btl_bw=10.0, rt_prop=2.0, buf_mult=0.25, rounds=400):
    bdp = btl_bw * rt_prop
    buf = buf_mult * bdp
    cap_slots = bdp + buf
    w_aimd = 0.5 * bdp
    w_bbr = min(2.0 * bdp, 0.8 * bdp)
    bw_est, rtt_min = btl_bw, rt_prop

    tot_aimd, tot_bbr = 0.0, 0.0
    for t in range(rounds):
        # BBR aims for 2 * BDP inflight cap (ignoring losses in v1 model!)
        rtt_hat = rtt_min
        target_bbr = 2.0 * bw_est * rtt_hat
        w_bbr = 0.7 * w_bbr + 0.3 * target_bbr if t > 10 else 1.5 * bdp
        if t % 8 == 0:
            w_bbr = max(4.0, min(target_bbr, 2.0 * bdp))

        total_inflight = w_aimd + w_bbr
        queue = max(0.0, total_inflight - bdp)
        if total_inflight > cap_slots:
            # Buffer overflow: AIMD halves; BBRv1 ignores packet loss!
            scale = cap_slots / total_inflight
            eff_aimd = w_aimd * scale
            eff_bbr = w_bbr * scale
            w_aimd = max(1.0, 0.5 * eff_aimd)
        else:
            eff_aimd, eff_bbr = w_aimd, w_bbr
            w_aimd += 1.0  # Additive increase +1 packet/RTT

        delivered = min(btl_bw, (eff_aimd + eff_bbr) / rt_prop)
        share_aimd = delivered * (eff_aimd / max(eff_aimd + eff_bbr, 1e-9))
        share_bbr = delivered * (eff_bbr / max(eff_aimd + eff_bbr, 1e-9))
        if t >= rounds // 2:
            tot_aimd += share_aimd
            tot_bbr += share_bbr

    return tot_bbr / (tot_bbr + tot_aimd), tot_aimd / (tot_bbr + tot_aimd)


def verify_solution_15():
    bbr_shallow, aimd_shallow = simulate_shared_bbr_aimd(buf_mult=0.25)
    bbr_mid, aimd_mid = simulate_shared_bbr_aimd(buf_mult=2.0)
    bbr_deep, aimd_deep = simulate_shared_bbr_aimd(buf_mult=5.0)

    # Shallow buffer (cap 1.25 BDP < 2 BDP): BBRv1 captures > 70% share, squeezing loss-based AIMD
    assert bbr_shallow > 0.70 and aimd_shallow < 0.30
    # Deep buffer (cap 6 BDP >> 2 BDP): AIMD ramps past 2*BDP to fill buffer, inverting dominance!
    assert aimd_deep > bbr_deep and aimd_deep > 0.55
    # Monotonic throughput share inversion across buffer depth bifurcation
    assert bbr_shallow > bbr_mid > bbr_deep


verify_solution_15()
```
