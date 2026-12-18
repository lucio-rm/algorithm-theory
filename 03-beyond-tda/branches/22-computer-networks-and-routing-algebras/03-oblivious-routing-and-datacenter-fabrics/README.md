# Sub-Branch 22.3 — Oblivious Routing, FRT Tree Decompositions & Datacenter Fabrics

> **Parent Treatise**: [Branch 22 Monograph](../README.md)  
> **Companion Module**: [`networks_and_routing.py`](../networks_and_routing.py) (`FatTreeTopology`, `build_fat_tree`, `evaluate_ecmp_vs_valiant`, `HierarchicalTree`, `sample_frt_tree`, `RackeObliviousRouter`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) (Exercises 10–12, 14) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

If an omniscient network controller knew tomorrow's exact traffic demand matrix $D = (D_{uv})_{u,v \in V}$ in advance, it could solve a giant multicommodity flow Linear Program to route every flow with minimum link congestion $\operatorname{OPT}_{\text{cong}}(D)$. In practice, traffic matrices in cloud datacenters and wide-area networks burst on microsecond timescales—far faster than any centralized LP can be solved and pushed to switch TCAMs.

**Oblivious Routing** solves a seemingly impossible problem: *Design a single, static routing table $\mathcal{R}$ that depends only on the network topology $G = (V, E, c)$—completely oblivious to the demand matrix $D$—yet guarantees near-optimal congestion for every possible demand matrix $D$ simultaneously!*

1. **In Symmetric Datacenter Clos Fat-Trees (Valiant Load Balancing — Valiant–Brebner 1981; Valiant 1982; Chang–Lee–Jou 2002; Keslassy et al. 2005)**: Standard **ECMP (Equal-Cost Multi-Path)** hashes each flow's 5-tuple onto a single shortest path. When multiple high-bandwidth elephant flows collide on the same hash bucket, a core link overflows ($4\times$–$k\times$ overload) while adjacent core links sit idle! **Valiant Load Balancing (VLB)**—tracing to two-phase randomized oblivious routing (Valiant & Brebner 1981; Valiant 1982) and developed for two-stage load-balanced fabrics and hose-model networks by Chang, Lee, and Jou (2002) and Keslassy et al. (2005)—routes every demand in two phases through a uniformly chosen intermediate server/switch: Phase 1 turns arbitrary skewed egress traffic into uniform all-to-all traffic, and Phase 2 turns uniform all-to-all traffic into the target ingress traffic, guaranteeing congestion **at most $2\times$** optimal on every hose-model traffic matrix!
2. **In General Irregular Networks (Räcke's $O(\log n)$ Oblivious Routing Theorem, 2008)**: On a tree network, oblivious routing is trivial ($1$-competitive) because there is only one simple path between any two nodes $u$ and $v$. Harald Räcke proved that any general graph $G$ can be decomposed via Multiplicative Weights Updates into a convex combination of **FRT dominating hierarchical trees** (Fakcharoenphol, Rao, Talwar 2004), achieving an **$O(\log n)$ competitive ratio** against the omniscient offline multicommodity flow optimum on *every* demand matrix $D$!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $G = (V, E, c)$ | Undirected or full-duplex directed network with $n = \lvert V \rvert$ nodes, $m = \lvert E \rvert$ edges, and capacities $c_e > 0$. |
| $k\text{-ary Fat-Tree}$ | 3-tier Clos topology with $k$ pods, $k/2$ edge & $k/2$ aggregation switches per pod, $(k/2)^2$ core switches, and $N = k^3/4$ servers. |
| $D = (D_{uv})_{u,v \in V}$ | Non-negative multicommodity demand matrix specifying required flow $D_{uv} \ge 0$ from $u$ to $v$. |
| $\mathcal{R} = \{f_{uv}\}_{u \neq v}$ | **Oblivious Routing Table**: for each pair $(u, v)$, a static unit $u$-$v$ flow $f_{uv}: E \to \mathbb{R}_{\ge 0}$ independent of $D$. |
| $\operatorname{load}_e(\mathcal{R}, D)$ | Total flow on edge $e$ under linear scaling: $\sum_{u \neq v} D_{uv} f_{uv}(e)$. |
| $\operatorname{cong}(\mathcal{R}, D)$ | Maximum relative edge congestion $\max_{e \in E} \frac{\operatorname{load}_e(\mathcal{R}, D)}{c_e}$. |
| $\operatorname{OPT}_{\text{cong}}(D)$ | Minimum congestion achievable by an offline multicommodity flow tailored specifically to $D$. |
| $\rho(\mathcal{R}) = \sup_{D \neq 0} \frac{\operatorname{cong}(\mathcal{R}, D)}{\operatorname{OPT}_{\text{cong}}(D)}$ | **Competitive Ratio** of oblivious routing scheme $\mathcal{R}$. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Non-Blocking Bisection Bandwidth of $k$-ary Clos Fat-Trees (Al-Fares et al. 2008)
**Statement**: *A $k$-ary 3-tier Fat-Tree built purely from identical $k$-port switches supports $N = \frac{k^3}{4}$ servers with $1:1$ oversubscription (full bisection bandwidth $N/2$ across the core tier) and provides exactly $(k/2)^2$ equal-cost $6$-hop shortest paths between any two servers in distinct pods.*

**Proof Mechanism**:
1. Each of the $k$ pods contains $k/2$ edge switches and $k/2$ aggregation switches. Each edge switch uses $k/2$ downlinks to attach $k/2$ servers ($k \cdot \frac{k}{2} \cdot \frac{k}{2} = \frac{k^3}{4}$ total servers) and $k/2$ uplinks to connect to all $k/2$ aggregation switches in its pod.
2. Each aggregation switch $i \in \{0, \dots, k/2 - 1\}$ uses its $k/2$ uplinks to connect to $k/2$ dedicated core switches $\text{core}_{i, 0}, \dots, \text{core}_{i, k/2-1}$. Total core switches $= \frac{k}{2} \cdot \frac{k}{2} = \frac{k^2}{4}$, each with $k$ ports (one to each pod).
3. Between server $s$ in Pod $p_1$ and server $d$ in Pod $p_2 \neq p_1$, $s$'s edge switch connects to all $k/2$ aggregation switches in Pod $p_1$, each of which connects to $k/2$ core switches, each of which has a unique downlink into Pod $p_2$'s $i$-th aggregation switch and down to $d$'s edge switch—yielding $(k/2)^2$ distinct equal-cost paths! $\blacksquare$

### B. Valiant's Factor-of-$2$ Oblivious Theorem vs. ECMP $\Omega(k)$ Collision Gap (Valiant–Brebner 1981; Valiant 1982; Chang–Lee–Jou 2002; Keslassy et al. 2005)
1. **Worst-Case ECMP Collision**: Suppose $k/2$ servers under different edge switches in Pod $p$ send $1.0$ unit each to Pod $(p+1)\bmod k$, and their 5-tuple hashes collide on path index $0$ (`agg_{p,0} -> core_{0,0}`). All $k/2$ (or up to $k^2/4$ across the pod) unit flows pile onto the single link `agg_{p,0} -> core_{0,0}`, causing congestion $\ge k/2$ (and up to $k$) even though the demand matrix is a valid $1$-permutation ($\operatorname{OPT}_{\text{cong}}(D) = 1$).
2. **Valiant Factor-2 Guarantee**: Splitting each demand $D_{sd}$ equally across all $N$ intermediate servers $m$ decomposes $D$ into two sub-demands $D^{(1)}_{sm} = \frac{\sum_d D_{sd}}{N} \le \frac{1}{N}$ and $D^{(2)}_{md} = \frac{\sum_s D_{sd}}{N} \le \frac{1}{N}$. Because the uniform all-to-all demand $U_{xy} = \frac{1}{N}$ loads every directed Fat-Tree link by at most $1.0$ when split evenly across shortest paths, the two-phase Valiant load on every directed link is at most $1.0 + 1.0 = 2.0$. $\blacksquare$

### C. Räcke's $O(\log n)$ Oblivious Routing Proof via FRT Trees & Minimax Duality (2008)
1. **Tree Networks are $1$-Competitive**: If the network is a tree $T = (V, E_T, c)$, removing any edge $e \in E_T$ partitions $V$ into $(S_e, V \setminus S_e)$, and *every* flow for any demand pair crossing $(S_e, V \setminus S_e)$ must traverse $e$. Hence the unique tree-path routing achieves $\operatorname{load}_e(T, D) / c_e \le \operatorname{OPT}_{\text{cong}}(D)$ for all $e \in E_T$ ($1$-competitive!).
2. **Reduction to Single-Edge Capacity Demands**: For any convex combination of path routings $\mathcal{R}$, the worst-case competitive ratio over all demand matrices $D$ with $\operatorname{OPT}(D) \le 1$ is achieved when every edge $e' = (u, v) \in E$ demands its own capacity $c_{e'}$ simultaneously, because any feasible multicommodity flow $f^*$ decomposes into paths whose edge usage on $e'$ is bounded by $c_{e'}$, and by the triangle inequality along paths, routing $(u, v)$ via $\mathcal{R}_{uv}$ is bounded by the sum of $\mathcal{R}_{xy}$ over the edges $(x, y)$ of $f^*$.
3. **FRT Embedding & Multiplicative Weights**: For any edge probability distribution $p_e$, setting lengths $\ell_e = p_e / c_e$ and sampling an FRT tree $T$ guarantees $\mathbb{E}_T[\sum_{e \in E} p_e (\text{load}_e(T)/c_e)] = \sum_{e'=(u,v)} c_{e'} \mathbb{E}_T[d_T(u, v)] \le O(\log n) \sum_{e'} c_{e'} \ell_{e'} = O(\log n)$. Running Hedge / Multiplicative Weights Updates over $p_e^{(t)}$ produces an explicit distribution over $O(m \log n)$ FRT trees whose maximum edge congestion is $O(\log n)$. $\blacksquare$

---

## 4. Worked Numerical Trace

1. **$k = 4$ Clos Fat-Tree (`build_fat_tree(4)` in `networks_and_routing.py`)**:
   - $k = 4$ pods, $4^3 / 4 = 16$ servers, $8$ edge switches, $8$ aggregation switches, $4$ core switches, and $(4/2)^2 = 4$ shortest paths between inter-pod servers.
   - On a 16-flow pod-stride permutation ($D_{s, \pi(s)} = 1.0$) with adversarial ECMP hash collision (`hash_fn = lambda s, d, m: 0`), ECMP piles all 4 flows of Pod 0 onto `('agg_0_0', 'core_0_0')`, yielding **`ecmp_cong = 4.00`**.
   - Valiant two-phase load balancing spreads traffic uniformly across all relays and paths, yielding **`valiant_cong = 1.875 <= 2.00`**!
2. **Highway-vs-Bypass Graph (`RackeObliviousRouter` in `networks_and_routing.py`)**:
   - $k = 6$ pairs $(s_i, t_i)$ each have a 3-hop path through shared central edge $(0, 1)$ of capacity $1.0$ and a private 4-hop bypass path $(s_i, x_i, y_i, z_i, t_i)$ of capacity $1.0$.
   - Offline $\operatorname{OPT}_{\text{cong}}(D) = 1.0$ (route each pair on its private bypass).
   - **Shortest-Path Oblivious Routing**: Routes all $6$ pairs through the 3-hop central edge $(0, 1)$, suffering congestion **$6.00$** ($\Omega(k)$).
   - **Räcke Multiplicative-Weights FRT Router**: Automatically penalizes the overloaded highway edge $(0, 1)$ via exponential weight updates and shifts flow onto the bypass trees, cutting demand congestion from $6.00$ down to **$2.80$** (and achieving single-edge competitive ratio $1.13$).

---

## 5. Complexity Comparison Table

| Routing Scheme | Topology Scope | Traffic Knowledge Required | Competitive Ratio vs. $\operatorname{OPT}(D)$ | Compute / Lookup Overhead |
| :--- | :--- | :--- | :--- | :--- |
| **Single-Path ECMP** | Equal-cost DAGs / Clos | Zero (Oblivious 5-tuple hash) | $\Omega(k)$ (up to $\Omega(\sqrt{N})$ collisions) | $O(1)$ CRC/SipHash per packet |
| **Shortest-Path Oblivious** | Arbitrary Graph $G$ | Zero (Oblivious) | $\Omega(n)$ worst-case | $O(m + n \log n)$ Dijkstra |
| **Valiant Load Balancing (VLB)** | Symmetric Clos / Mesh | Zero (Oblivious 2-phase relay) | **$2.0$** on all hose-model demands | $2\times$ hop latency / bandwidth tax on local traffic |
| **Räcke FRT + MWU Oblivious** | Arbitrary Undirected $G$ | Zero (Oblivious) | **$O(\log n)$** (tight!) | $\tilde{O}(m^2 n)$ LP/MWU; $\tilde{O}(m)$ via electrical flows |
| **Omniscient Multicommodity LP** | Arbitrary Graph $G$ | **Exact $D$ required!** | $1.0$ (Offline Optimum) | Re-solves LP on every traffic shift |

---

## 6. Structural Failure Modes & Python Correspondence

1. **ECMP Polarization & Elephant-Flow Hash Collisions**: When two switches use identical hash seeds across stages (polarization) or when a few high-rate RDMA elephant flows collide on the same uplink, ECMP under-utilizes $(k/2)^2 - 1$ alternative paths while dropping packets on 1 link.
2. **Valiant Tax on Locality-Heavy Traffic**: If $90\%$ of traffic is intra-rack ($s$ and $d$ under the same edge switch, $2$ hops), pure VLB forces packets up to the core and back ($10$–$12$ hops), wasting core bandwidth; hybrid VLB/adaptive routing routes intra-rack traffic directly and uses VLB only for inter-pod bursts.
3. **Packet Reordering Under Per-Packet Spraying**: Splitting a single TCP connection packet-by-packet across unequal-delay paths triggers spurious 3-dupACK fast retransmits unless the transport tolerates reordering (e.g., BBR RACK-TLP or RoCEv2 out-of-order RDMA NIC placement).
4. **Python Correspondence ([`networks_and_routing.py`](../networks_and_routing.py))**:
   - `build_fat_tree(k)` and `evaluate_ecmp_vs_valiant(ft, demands, hash_fn)`.
   - `sample_frt_tree(nodes, dists, rng)` and `RackeObliviousRouter(nodes, edges)` (`.fit()`, `.shortest_path_table()`, `.evaluate_demand_congestion()`, `.estimate_competitive_ratio()`).

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Cross-Branch Links**: [`01-core-tda/network-flows`](../../../../01-core-tda/network-flows/README.md) | [`02-advanced-tda/metric-embeddings-bourgain-and-frt`](../../../../02-advanced-tda/metric-embeddings-bourgain-and-frt/README.md) | [`02-advanced-tda/online-and-learning-augmented-algorithms`](../../../../02-advanced-tda/online-and-learning-augmented-algorithms/README.md) (Multiplicative Weights Updates).
- **Verified Literature**: Valiant (1982, `valiant1982scheme`, DOI `10.1137/0211027`); Fakcharoenphol, Rao & Talwar (2004, `frt-2004-trees`, DOI `10.1016/j.jcss.2004.04.011`); Räcke (2008, `racke2008optimal`, DOI `10.1145/1374376.1374415`).
- **Mastery Check**:
  - [ ] Derive the server count $k^3/4$, switch count $5k^2/4$, and inter-pod shortest-path count $(k/2)^2$ of a $k$-ary Fat-Tree.
  - [ ] Prove Valiant's factor-of-$2$ congestion bound for any hose-model demand matrix.
  - [ ] Construct the $k$-pair highway-vs-bypass counterexample proving shortest-path oblivious routing is $\Omega(n)$-competitive.
  - [ ] Prove how FRT tree metric distortion $O(\log n)$ + Multiplicative Weights yields Räcke's $O(\log n)$-competitive oblivious routing table.
