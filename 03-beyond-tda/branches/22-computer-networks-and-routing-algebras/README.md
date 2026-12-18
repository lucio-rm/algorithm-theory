# Branch 22 — Computer Networks, Algebraic Routing & Congestion Control

> **Position in Curriculum**: Stage 03 (Beyond Core TDA) — Branch 22  
> **Primary Companion Module**: [`networks_and_routing.py`](./networks_and_routing.py)  
> **Lecture Deck**: `../../../slides/beyond-tda/22-computer-networks-and-routing-algebras.html`  
> **Exercise Suite**: [`problems.md`](./exercises/problems.md) | [`hints.md`](./exercises/hints.md) | [`solutions.md`](./exercises/solutions.md)  
> **Sub-Branches**: [01 Routing Algebras & BGP Stability](./01-routing-algebras-and-bgp-stability/README.md) | [02 Kelly NUM & BBR Congestion Control](./02-kelly-num-and-bbr-congestion-control/README.md) | [03 Oblivious Routing & Datacenter Fabrics](./03-oblivious-routing-and-datacenter-fabrics/README.md)

---

## Stage A — Plain-Language Intuition: How Decentralized Routers and End-Hosts Optimize a Global Graph Without a Central Brain

The global Internet and modern hyperscale AI datacenters operate under a profound distributed constraint: **no single machine knows the entire network's instantaneous state, commercial policies, or future traffic matrix**, yet billions of packets must be routed and rate-controlled at terabits per second without persistent routing loops, bufferbloat collapse, or link hotspots.

Branch 22 reveals the three mathematical theories that make decentralized packet networks work:

1. **Why Do Hop-by-Hop Routers Converge (or Oscillate Forever)? — Sobrinho Routing Algebras & BGP Stable Paths**: Classical shortest-path routing minimizes a simple sum of positive edge lengths. In reality, Autonomous Systems (ASes) route via **BGP (Border Gateway Protocol)** using commercial customer/peer/provider valley-free policies, bottleneck capacities, or composite QoS metrics. **Sobrinho's Algebraic Routing Theory** proves across arbitrary network topologies that path-vector routing is guaranteed to converge **if and only if** the algebra is **strictly monotone**, whereas guaranteeing **globally optimal** hop-by-hop routes also requires **left-isotonicity** (with monotonicity for greedy Dijkstra)—explaining why *Widest-Shortest* computes optimal paths hop-by-hop while *Shortest-Widest* (strictly monotone with positive hop tie-breaking, hence convergent, yet non-isotonic) fails optimality! When autonomous systems apply general non-monotone commercial rankings (the **BGP Stable Paths Problem**), Griffin, Shepherd, and Wilfong proved that deciding whether a stable routing state even exists is **NP-complete**, and absence of cyclic preference conflicts (**Dispute Wheels**) is sufficient (though not necessary) for unique stability, while instances like the *Bad Gadget* oscillate forever.
2. **How Do Millions of Flows Share Bandwidth Fairly? — Kelly Network Utility Maximization (NUM) & BBR**: When millions of TCP/QUIC connections share bottleneck links, how do they divide capacity without a central LP solver? **Frank Kelly's Primal-Dual NUM Theory** proves that if each link $l$ maintains a congestion shadow price $\mu_l$ (signaled via packet loss, ECN marks, or queueing delay) and each end-host adjusts its sending rate $x_r$ along the gradient of $w_r \ln x_r - x_r \sum_{l \in r} \mu_l$, the entire network converges globally (certified by a Bregman-quadratic **Lyapunov function**) to the unique **weighted proportionally fair** allocation! Furthermore, while classic loss-based **AIMD** (TCP Reno/CUBIC) must fill deep switch buffers to trigger packet drops (**bufferbloat**), **BBR** (Cardwell et al. 2016) explicitly estimates bottleneck bandwidth ($\mathrm{BtlBw}$) and minimum propagation delay ($\mathrm{RTprop}$) to pace packets directly at **Kleinrock's optimal operating point** ($\text{inflight} = \mathrm{BtlBw} \times \mathrm{RTprop}$), achieving full throughput with near-zero queueing delay.
3. **How Do We Route Without Knowing the Traffic Matrix? — Valiant Load Balancing & Räcke Oblivious Routing**: In a Clos **Fat-Tree** datacenter fabric, single-path **ECMP** hashing can collide multiple elephant flows onto the same core link. **Valiant Load Balancing (VLB)**—tracing to Valiant and Brebner (1981) and Valiant (1982) and developed for two-phase load-balanced fabrics and hose-model networks by Chang, Lee, and Jou (2002) and Keslassy et al. (2005)—bounces every packet through a uniformly chosen intermediate node, guaranteeing that *any* hose-model traffic matrix is routed within a factor of **$2\times$** of link capacity! For arbitrary irregular WAN topologies, **Räcke's Oblivious Routing Theorem** uses **FRT probabilistic tree embeddings** and Multiplicative Weights Updates to construct a static traffic-oblivious routing table within **$O(\log n)$** of the omniscient offline multicommodity-flow optimum for *every* possible demand matrix simultaneously!

### Curriculum Map of Branch 22 Sub-Branches

| Sub-Branch | Core Mathematical Object | Flagship Guarantee | Companion Code Target |
| :--- | :--- | :--- | :--- |
| [01 Routing Algebras & BGP Stability](./01-routing-algebras-and-bgp-stability/README.md) | Sobrinho algebra $(\Sigma, L, \preceq, \otimes, \phi)$, BGP Stable Paths $(\mathcal{P}, \Lambda)$, Dispute Wheel $\Pi$ | Over all graphs: strict monotonicity $\iff$ vector convergence; + left-isotonicity $\implies$ optimality; No Dispute Wheel $\implies$ (sufficient) unique BGP stability | `RoutingAlgebra`, `generalized_dijkstra`, `generalized_bellman_ford`, `BGPStablePaths`, `bad_gadget_spp`, `gao_rexford_algebra` |
| [02 Kelly NUM & BBR Congestion Control](./02-kelly-num-and-bbr-congestion-control/README.md) | Concave NUM $\max \sum w_r \ln x_r \text{ s.t. } Rx \le c$, Bregman Lyapunov $V(x, \mu)$, $\mathrm{BDP} = \mathrm{BtlBw}\cdot\mathrm{RTprop}$ | Global Lyapunov stability $\dot{V} \le 0$ to proportional fairness; BBR maximizes Kleinrock power $\text{Throughput}/\text{RTT}$ | `KellyNUMSimulator`, `NUMResult`, `simulate_aimd`, `simulate_bbr`, `CongestionTrace` |
| [03 Oblivious Routing & Datacenter Fabrics](./03-oblivious-routing-and-datacenter-fabrics/README.md) | $k$-ary Clos Fat-Tree, Valiant two-phase relay, FRT tree distribution $\mathcal{T}$, Räcke oblivious flow $f_{uv}(e)$ | Valiant $2$-competitive load balancing on hose demands; Räcke $O(\log n)$-competitive oblivious congestion routing | `FatTreeTopology`, `build_fat_tree`, `evaluate_ecmp_vs_valiant`, `sample_frt_tree`, `RackeObliviousRouter` |

---

## Stage B — Historical Genesis & Intellectual Lineage

- **1953–1979 (Clos Switching Fabrics & Kleinrock's Operating Point)**: Charles Clos (1953) designed non-blocking multi-stage telephone switching networks. Leonard Kleinrock (1979) proved that a packet queue's *power* ($\text{Throughput} / \text{RTT}$) is maximized precisely when total packets in flight equal the Bandwidth-Delay Product $\mathrm{BDP} = \mathrm{BtlBw} \times \mathrm{RTprop}$, just before a persistent standing queue forms.
- **1981–1982 & 2002–2005 (Valiant Two-Phase Load Balancing & Hose Bounds)**: Leslie G. Valiant and G. J. Brebner (*STOC* 1981) and Leslie G. Valiant (*SIAM J. Comput.* 1982) introduced two-phase randomized oblivious routing through uniform intermediate nodes to avoid worst-case adversarial hotspots on parallel interconnection networks. Later, Cheng-Shang Chang, Duan-Shin Lee, and Yi-Shean Jou (*Computer Communications* 2002) and Isaac Keslassy, Cheng-Shang Chang, Nick McKeown, and Duan-Shin Lee (2005) established two-stage load-balanced switch architectures and the tight **$2\times$** capacity bound for arbitrary hose-model traffic matrices.
- **1988–1998 (Van Jacobson AIMD & Kelly Network Utility Maximization)**: Van Jacobson (SIGCOMM 1988) rescued the early Internet from congestion collapse with TCP AIMD congestion avoidance. Frank P. Kelly, Aman K. Maulloo, and David K. H. Tan (*J. Oper. Res. Soc.* 1998) discovered that decentralized end-to-end congestion control is the primal-dual gradient flow of a global strictly concave Network Utility Maximization problem.
- **2001–2005 (Gao–Rexford BGP Policy Convergence, Stable Paths NP-Completeness, and Sobrinho Algebras)**: Lixin Gao and Jennifer Rexford (*IEEE/ACM Trans. Netw.* 2001) proved that commercial customer-peer-provider hierarchy guarantees valley-free BGP convergence. Timothy G. Griffin, F. Bruce Shepherd, and Gordon Wilfong (*IEEE/ACM Trans. Netw.* 2002) formalized the **Stable Paths Problem (SPP)**, proving NP-completeness and introducing **Dispute Wheels**. João Luís Sobrinho (*IEEE/ACM Trans. Netw.* 2002; *SIGCOMM* 2003; *IEEE/ACM Trans. Netw.* 2005) unified hop-by-hop and path-vector routing under algebraic monotonicity and isotonicity axioms.
- **2002–2008 (Räcke Oblivious Routing & Clos Fat-Tree Datacenters)**: Harald Räcke (*FOCS* 2002) shocked theoretical computer science by proving that any undirected network admits a polylogarithmic-competitive traffic-oblivious routing table; in *STOC* 2008, Räcke reduced the bound to the optimal **$O(\log n)$** via Multiplicative Weights and FRT tree embeddings (Fakcharoenphol, Rao, Talwar, *JCSS* 2004). That same year, Mohammad Al-Fares, Alexander Loukissas, and Amin Vahdat (*SIGCOMM* 2008) popularized $k$-ary Clos Fat-Tree datacenters.
- **2016–2026 (BBR Model-Based Congestion Control & AI Fabric Load Balancing)**: Neal Cardwell, Yuchung Cheng, C. Stephen Gunn, Soheil Hassas Yeganeh, and Van Jacobson (*ACM Queue / CACM* 2016) introduced **BBR**, shifting Internet transport from loss-based reactive AIMD to explicit $\mathrm{BtlBw} \times \mathrm{RTprop}$ model-based pacing; contemporary BBRv3 and AI RDMA RoCEv2 / Ultra Ethernet packet-spraying fabrics define the 2026 frontier.

---

## Stage C — Concrete Motivating Problem & Worked Numerical Traces

### Worked Trace 1 — Sobrinho Isotonicity: Why Widest-Shortest Works but Shortest-Widest Fails
Suppose router $u$ has link $e = (u, v)$ of bandwidth $\text{bw}(e) = 5\text{ Gbps}$ and hop length $1$, and neighbor $v$ knows two paths to destination $0$:
- Path $P_1$: bandwidth $10\text{ Gbps}$, length $2$ hops.
- Path $P_2$: bandwidth $8\text{ Gbps}$, length $1$ hop.

1. **Under Shortest-Widest (Maximize Bandwidth First, Break Ties by Min Hops)**:
   - At node $v$: $P_1 = (10, 2) \prec_{\text{SW}} P_2 = (8, 1)$ because $10 > 8$. Hence $v$ selects and advertises **only** $P_1 = (10, 2)$ to $u$.
   - When $u$ extends both paths across edge $e = (5, 1)$:
     $$e \otimes P_1 = (\min(5, 10), 2 + 1) = (5, 3), \qquad e \otimes P_2 = (\min(5, 8), 1 + 1) = (5, 2).$$
   - Notice $(5, 2) \prec_{\text{SW}} (5, 3)$ (same bottleneck $5$, fewer hops $2 < 3$), so **$u$ strictly prefers $e \otimes P_2$ over $e \otimes P_1$**! Because $P_1 \prec_{\text{SW}} P_2$ yet $e \otimes P_2 \prec_{\text{SW}} e \otimes P_1$, Shortest-Widest **violates left-isotonicity**, and hop-by-hop routing fails to find $u$'s optimal path!
2. **Under Widest-Shortest (Minimize Hops First, Break Ties by Max Bandwidth)**:
   - If $(h_1, b_1) \preceq_{\text{WS}} (h_2, b_2)$, then either $h_1 < h_2$ (which implies $h_1 + 1 < h_2 + 1$, preserving strict preference under any edge extension) or $h_1 = h_2 \land b_1 \ge b_2$ (which implies $h_1 + 1 = h_2 + 1$ and $\min(b_e, b_1) \ge \min(b_e, b_2)$, preserving weak preference). Thus Widest-Shortest is **left-isotonic and strictly monotonic**!

### Worked Trace 2 — BGP Bad Gadget Oscillation vs. Good Gadget Stability
Consider the 3-AS Griffin–Shepherd–Wilfong **Bad Gadget** with destination $0$ and permitted rankings:
- AS $1$: $(1, 3, 0) \prec_1 (1, 0)$
- AS $2$: $(2, 1, 0) \prec_2 (2, 0)$
- AS $3$: $(3, 2, 0) \prec_3 (3, 0)$
1. **Why No Stable Assignment Exists**:
   - Suppose some AS $i \in \{1, 2, 3\}$ chooses its preferred indirect path $(i, i-1, 0)$ (indices mod 3). Then AS $i-1$ must be announcing $(i-1, 0)$.
   - Because AS $i$ announces $(i, i-1, 0)$ (not $(i, 0)$), AS $i+1$ cannot use $(i+1, i, 0)$ and is forced to pick its direct path $(i+1, 0)$.
   - But once AS $i+1$ announces $(i+1, 0)$, AS $i-1$ (which is $(i+1)+1 \bmod 3$) sees its top choice $(i-1, i+1, 0)$ available and switches away from $(i-1, 0)$—invalidating AS $i$'s choice!
   - Nor can all three pick direct paths $((1,0), (2,0), (3,0))$, because then every AS sees its preferred indirect path available! Thus **zero stable states exist**.
2. **Good Gadget Fix**: Reversing AS $3$'s preference to $(3, 0) \prec_3 (3, 2, 0)$ breaks the Dispute Wheel: AS $3$ locks onto $(3, 0)$, allowing AS $1$ to lock onto $(1, 3, 0)$, which forces AS $2$ onto $(2, 0)$—a **unique global stable equilibrium**.

### Worked Trace 3 — Exact KKT Equilibrium of Kelly NUM on a 2-Link Linear Network
Consider a 2-link linear network with capacities $c_0 = 10, c_1 = 10$ shared by 3 unit-weight log-utility flows ($w_0 = w_1 = w_2 = 1$):
- Flow $0$ traverses both Link $0$ and Link $1$ ($R_{00} = R_{10} = 1$).
- Flow $1$ traverses only Link $0$ ($R_{01} = 1, R_{11} = 0$).
- Flow $2$ traverses only Link $1$ ($R_{02} = 0, R_{12} = 1$).
1. **KKT Stationarity & Capacity Saturation**:
   - Lagrangian $\mathcal{L}(x, \mu) = \ln x_0 + \ln x_1 + \ln x_2 - \mu_0(x_0 + x_1 - 10) - \mu_1(x_0 + x_2 - 10)$.
   - Setting $\frac{\partial \mathcal{L}}{\partial x_r} = 0$ yields:
     $$x_0^* = \frac{1}{\mu_0^* + \mu_1^*}, \qquad x_1^* = \frac{1}{\mu_0^*}, \qquad x_2^* = \frac{1}{\mu_1^*}.$$
   - By symmetry $\mu_0^* = \mu_1^* = \mu^* > 0$, so both links saturate:
     $$x_0^* + x_1^* = \frac{1}{2\mu^*} + \frac{1}{\mu^*} = \frac{3}{2\mu^*} = 10 \implies \mu^* = \frac{3}{20} = 0.15.$$
   - Therefore the exact proportionally fair rates are:
     $$x_0^* = \frac{10}{3} \approx 3.3333, \qquad x_1^* = x_2^* = \frac{20}{3} \approx 6.6667,$$
     which `KellyNUMSimulator` converges to with KKT residual $< 7 \times 10^{-3}$!

---

## Stage D — Algorithmic Walkthrough: Control Plane, Transport Plane & Data Plane

```
  ┌────────────────────────────────────────────────────────────────────────────┐
  │ 1. CONTROL PLANE: Algebraic & Policy Routing (Sub-Branch 22.1)             │
  │    • Verify Sobrinho axioms: Monotonicity (σ ≼ λ ⊗ σ) & Isotonicity        │
  │    • Intra-domain (Strict Monotone + Isotonic) -> Generalized Dijkstra     │
  │    • Inter-domain BGP (Gao-Rexford Valley-Free / No Dispute Wheel) -> SPVP │
  └─────────────────────────────────────┬──────────────────────────────────────┘
                                        │ Next-Hop Forwarding Tables
                                        ▼
  ┌────────────────────────────────────────────────────────────────────────────┐
  │ 2. DATA PLANE: Multi-Path & Oblivious Load Balancing (Sub-Branch 22.3)     │
  │    • Datacenter Clos Fat-Tree (k pods, k^3/4 servers):                     │
  │        - Replace collision-prone single-path ECMP with Valiant 2-Phase LB  │
  │    • Wide-Area Irregular Topology G = (V, E, c):                           │
  │        - Sample FRT Hierarchical Trees T_i via Multiplicative Weights      │
  │        - Combine into Räcke O(log n)-competitive oblivious routing table   │
  └─────────────────────────────────────┬──────────────────────────────────────┘
                                        │ Fixed/Multipath Routes R
                                        ▼
  ┌────────────────────────────────────────────────────────────────────────────┐
  │ 3. TRANSPORT PLANE: Decentralized Rate & Pacing Control (Sub-Branch 22.2)  │
  │    • Link shadow prices: μ_l(t+1) = [μ_l(t) + dt·η·((Rx)_l - c_l)]_+       │
  │    • Kelly primal flow:  x_r(t+1) = x_r(t) + dt·κ·(w_r - x_r Σ_{l∈r} μ_l)  │
  │    • BBR Pacing Engine:  Pace at gain · BtlBw_hat, cap cwnd at 2 · BDP_hat │
  └────────────────────────────────────────────────────────────────────────────┘
```

---

## Stage E — Mathematical Foundations & Formal Definitions

| Symbol | Domain & Definition |
| :--- | :--- |
| $\mathcal{A} = (\Sigma, L, \preceq, \otimes, e_0, \phi)$ | Sobrinho routing algebra: signatures $\Sigma$, edge labels $L$, total preorder $\preceq$, extension $\otimes: L \times \Sigma \to \Sigma$, identity $e_0$, invalid signature $\phi$. |
| $(G, 0, \mathcal{P}, \Lambda)$ | Griffin–Shepherd–Wilfong BGP Stable Paths Problem instance with destination $0$, permitted simple paths $\mathcal{P}_u$, and strict nodal rankings $\le_u$. |
| $\Pi = (\vec{u}, \vec{Q}, \vec{R})$ | Dispute Wheel of size $k \ge 2$: pivot nodes $u_0, \dots, u_{k-1}$ where each $u_i$ prefers indirect path $R_i Q_{i+1}$ over direct path $Q_i$. |
| $R \in \{0, 1\}^{\lvert E \rvert \times \lvert \mathcal{F} \rvert},\, c \in \mathbb{R}_{>0}^{\lvert E \rvert}$ | Routing incidence matrix ($R_{lr} = 1 \iff l \in r$) and link capacity vector. |
| $U_r(x_r) = w_r \ln x_r,\, \mu_l \ge 0$ | Weighted log utility function for proportional fairness and dual link shadow price (Lagrange multiplier). |
| $\mathrm{BtlBw},\, \mathrm{RTprop},\, \mathrm{BDP}$ | Bottleneck link bandwidth, minimum two-way propagation RTT, and Bandwidth-Delay Product $\mathrm{BtlBw} \times \mathrm{RTprop}$. |
| $T_{\text{FRT}},\, d_T(u, v) \ge d_G(u, v)$ | Dominating hierarchical tree metric with $\mathbb{E}[d_T(u, v)] \le O(\log n) d_G(u, v)$. |

---

## Stage F — Algorithm Construction & Correctness Invariants

### 1. Generalized Algebraic Dijkstra & Bellman–Ford (Sobrinho 2002)
- **Dijkstra Settlement Invariant**: Under **left-isotonicity** ($\sigma_1 \preceq \sigma_2 \implies \lambda \otimes \sigma_1 \preceq \lambda \otimes \sigma_2$) and **strict monotonicity** ($\sigma \prec \lambda \otimes \sigma$ for all $\sigma \neq \phi$), whenever node $v$ is popped from the priority queue with signature $\text{dist}[v]$, no unsettled node $w$ (which has $\text{dist}[v] \preceq \text{dist}[w]$) can ever be extended by any sequence of edges to produce a signature strictly preferred to $\text{dist}[v]$.
- **Bellman–Ford / Path-Vector Invariant**: Under **strict left-isotonicity** and **monotonicity** (or finite acyclic Dispute-Wheel-free policy graphs), synchronous relaxation after $t$ rounds holds the optimal signature among all paths of $\le t$ hops, converging in $\le |V| - 1$ rounds.

### 2. Kelly Primal-Dual NUM & Lyapunov Descent (Kelly, Maulloo, Tan 1998)
- **Update Law**:
  $$\dot{x}_r = \kappa_r \left(w_r - x_r \sum_{l=1}^{|E|} R_{lr} \mu_l\right), \qquad \dot{\mu}_l = \eta_l \left[\sum_{r=1}^{|\mathcal{F}|} R_{lr} x_r - c_l\right]_{\mu_l}^+.$$
- **Lyapunov Invariant**: Along any trajectory $(x(t), \mu(t))$, the Bregman-quadratic potential
  $$V(x, \mu) = \sum_{r=1}^{|\mathcal{F}|} \frac{1}{\kappa_r}\left(x_r - x_r^* - x_r^* \ln\frac{x_r}{x_r^*}\right) + \sum_{l=1}^{|E|} \frac{1}{2\eta_l}(\mu_l - \mu_l^*)^2$$
  satisfies $V(x, \mu) \ge 0$ with $V = 0 \iff x = x^*$ and time derivative $\dot{V}(x, \mu) \le -\sum_r \frac{w_r}{x_r x_r^*}(x_r - x_r^*)^2 \le 0$.

### 3. Räcke Multiplicative-Weights Oblivious Tree Router (Räcke 2008)
- **Construction**: Maintain edge usage weights $w_e^{(t)} > 0$. At iteration $t = 1 \dots T$:
  1. Compute link lengths $\ell_e^{(t)} = w_e^{(t)} / c_e$ and all-pairs shortest-path metric $d_G^{(t)}(u, v)$.
  2. Sample an FRT dominating tree $T^{(t)}$ on $d_G^{(t)}$ and embed each tree edge $(x, y) \in T^{(t)}$ along its shortest path in $G$.
  3. Update $w_e^{(t+1)} = w_e^{(t)} \exp\big(\eta \cdot \text{rel\_load}_e(T^{(t)}) / L_{\max}\big)$ and average the tree routing tables $\mathcal{R} = \frac{1}{T}\sum_{t=1}^T \mathcal{R}_{T^{(t)}}$.

---

## Stage G — Theorems, Explicit Assumptions & Step-by-Step Proofs

### Theorem 1 (Sobrinho's Algebraic Optimality & Convergence Theorem, 2002 / 2003)
**Statement**: *Let $\mathcal{A} = (\Sigma, L, \preceq, \otimes, e_0, \phi)$ be a routing algebra where $\preceq$ is a total preorder with minimum $e_0$ and maximum $\phi$ ($\lambda \otimes \phi = \phi$).*
1. *Generalized Dijkstra (Sobrinho 2002) is guaranteed to compute globally optimal path signatures on **every** directed graph $G = (V, E)$ if $\mathcal{A}$ is **left-isotonic** and **monotone**; conversely, over the universal class of all directed graphs with arbitrary edge labels, both left-isotonicity and monotonicity are **necessary** for single-path greedy hop-by-hop optimality.*
2. *Path-vector routing (Sobrinho 2003) is guaranteed to converge to a loop-free routing tree on **every** directed graph $G$ **if and only if** $\mathcal{A}$ is **strictly monotone** (over arbitrary topologies and unconstrained edge-label assignments); adding **left-isotonicity** guarantees that the converged tree consists of globally optimal paths (and under synchronous Generalized Bellman–Ford, convergence holds in $\le |V|-1$ rounds).*
*(Note: The "only if" directions quantify over **all** topologies $G$; on a single fixed topology, a non-isotonic or non-strictly-monotone algebra can still happen to converge.)*

**Step-by-Step Proof**:
1. *Necessity of Left-Isotonicity & Monotonicity Across All Graphs*: Suppose $\mathcal{A}$ fails left-isotonicity: there exist signatures $\sigma_1 \preceq \sigma_2$ and an edge label $\lambda \in L$ such that $\lambda \otimes \sigma_2 \prec \lambda \otimes \sigma_1$. Construct a 3-node graph $u \xrightarrow{\lambda} v \rightrightarrows 0$ where $v$ has two parallel paths to $0$ of signatures $\sigma_1$ and $\sigma_2$. Any hop-by-hop router at $v$ retains only its best path $\sigma_1$ (breaking ties in favor of $\sigma_1$), so $u$ only learns $\lambda \otimes \sigma_1$ and fails to discover the strictly better path $\lambda \otimes \sigma_2$. Likewise, if monotonicity fails ($\lambda \otimes \alpha \prec \alpha$ for some $\alpha \neq \phi$), greedy Dijkstra can settle a node before discovering a strictly improving path through a higher-distance neighbor, and repeated improvement along a cycle causes unbounded vector updates.
2. *Sufficiency for Dijkstra*: Assume $\mathcal{A}$ is left-isotonic and monotone. We prove by induction on settlement steps that when vertex $v$ is extracted from the priority queue with signature $dist[v]$, $dist[v]$ equals the optimal signature $\sigma^*(v)$ over all paths from $v$ to destination $0$. Suppose for contradiction that some path $P = (v = v_0 \xrightarrow{\lambda_0} v_1 \to \dots \to v_k = 0)$ has signature $\sigma(P) \prec dist[v]$. Let $v_i$ be the last unsettled vertex on $P$ (so $v_{i+1}$ is already settled with $dist[v_{i+1}] = \sigma^*(v_{i+1})$). By left-isotonicity, the suffix $P_{v_i \leadsto 0}$ has signature $\lambda_i \otimes \sigma(P_{v_{i+1}\leadsto 0}) \succeq \lambda_i \otimes dist[v_{i+1}] \succeq dist[v_i]$ (since $v_i$ was relaxed when $v_{i+1}$ settled). Because $v$ was popped before $v_i$, $dist[v] \preceq dist[v_i]$. Repeatedly applying monotonicity $\alpha \preceq \lambda \otimes \alpha$ along $v_0 \to \dots \to v_i$ yields $dist[v] \preceq dist[v_i] \preceq \sigma(P_{v_i \leadsto 0}) \preceq \sigma(P)$, contradicting $\sigma(P) \prec dist[v]$! $\blacksquare$

### Theorem 2 (Griffin–Shepherd–Wilfong No-Dispute-Wheel Sufficiency Theorem, 2002)
**Statement**: *If a BGP Stable Paths Problem instance $(G, 0, \mathcal{P}, \Lambda)$ contains **no Dispute Wheel**, then $(G, 0, \mathcal{P}, \Lambda)$ admits a **unique** stable path assignment $\pi^*$, and asynchronous SPVP converges to $\pi^*$ in finite time from any initial state. However, absence of a Dispute Wheel is **sufficient, not necessary**: an SPP instance containing a Dispute Wheel can still admit one (or more) stable assignments and even converge under asynchronous schedules.*

**Step-by-Step Proof**:
1. Suppose for contradiction that an instance without a Dispute Wheel either has two distinct stable states $\pi \neq \pi'$ or fails to converge (which creates a set of nodes $U \subseteq V \setminus \{0\}$ whose path choices oscillate between at least two distinct permitted paths).
2. In either case, there is a non-empty subset $U \subseteq V \setminus \{0\}$ where every $u \in U$ has a most-preferred active path $P_u$ and a strictly less-preferred active fallback path $Q_u$ ($P_u <_u Q_u$) such that $P_u$ cannot be sustained permanently unless some ancestor on $P_u$ switches away from its fallback path.
3. For each $u \in U$, walk along $P_u = (u = w_0, w_1, \dots, 0)$ until reaching the first vertex $v = w_r \in U$ ($r \ge 1$) where the suffix of $P_u$ from $v$ to $0$ equals $Q_v$ (such a $v \in U$ must exist because destination $0 \notin U$ has a fixed unique path $(0,)$, and $u$ would permanently lock onto $P_u$ if all vertices on $P_u$ after $u$ were already locked).
4. This defines a mapping $u \mapsto \text{next}(u) = v \in U$ with subpath $R_u = (u = w_0, \dots, v)$ satisfying $P_u = R_u Q_v$ and $R_u Q_v <_u Q_u$.
5. Because $U$ is finite and every $u \in U$ has out-degree $\ge 1$ under $\text{next}(\cdot)$, following $u_0 \mapsto u_1 \mapsto \dots$ must repeat a vertex, forming a directed cycle $(u_0, \dots, u_{k-1})$ of length $k \ge 2$ (since simple paths prohibit $k=1$ self-loops) where $R_{u_i} Q_{u_{i+1}} <_{u_i} Q_{u_i}$—which is by definition a **Dispute Wheel**! Contradiction. $\blacksquare$

### Theorem 3 (Kelly–Maulloo–Tan Global Lyapunov Stability & Proportional Fairness, 1998)
**Statement**: *For strictly positive weights $w \in \mathbb{R}_{>0}^{|\mathcal{F}|}$, capacities $c \in \mathbb{R}_{>0}^{|E|}$, and full-row-rank routing matrix $R$ (or strictly positive feasible interior), the Kelly NUM problem $\max_{x > 0} \sum_r w_r \ln x_r \text{ s.t. } Rx \le c$ has a unique global optimum $x^*$ characterized by weighted proportional fairness:*
$$\forall x \text{ feasible } (x \neq x^*):\qquad \sum_{r=1}^{|\mathcal{F}|} w_r \frac{x_r - x_r^*}{x_r^*} \le 0.$$
*Furthermore, under the continuous primal-dual flow, the Bregman-quadratic Lyapunov function $V(x, \mu)$ satisfies $\dot{V}(x, \mu) \le 0$ everywhere and $\dot{V} < 0$ for all $x \neq x^*$.*

**Step-by-Step Proof**:
1. *Strict Concavity & Proportional Fairness*: Since $\frac{d^2}{dx_r^2}(w_r \ln x_r) = -w_r / x_r^2 < 0$, the objective $U(x) = \sum_r w_r \ln x_r$ is strictly concave over the compact convex polytope $\{x \ge 0 : Rx \le c\}$, guaranteeing a unique optimum $x^* > 0$. By first-order optimality of concave maximization over a convex set, $\nabla U(x^*)^T (x - x^*) = \sum_r \frac{w_r}{x_r^*}(x_r - x_r^*) \le 0$ for all feasible $x$.
2. *KKT Conditions*: At optimum $(x^*, \mu^*)$, stationarity gives $\frac{w_r}{x_r^*} = \sum_l R_{lr} \mu_l^* = p_r^*$, and complementary slackness gives $\mu_l^* \ge 0,\; y_l^* = \sum_r R_{lr} x_r^* \le c_l,\; \mu_l^*(c_l - y_l^*) = 0$.
3. *Lyapunov Non-Negativity*: In $V(x, \mu)$, for each $r$, define $g(z) = z - 1 - \ln z$ for $z = x_r / x_r^* > 0$. Since $g(1) = 0, g'(1) = 0$, and $g''(z) = 1/z^2 > 0$, we have $x_r - x_r^* - x_r^* \ln(x_r/x_r^*) = x_r^* g(x_r/x_r^*) \ge 0$ with equality iff $x_r = x_r^*$. The dual quadratic term $\frac{1}{2\eta_l}(\mu_l - \mu_l^*)^2 \ge 0$ is also non-negative.
4. *Time Derivative $\dot{V} \le 0$*: Differentiating $V(x(t), \mu(t))$ along trajectories ($\dot{x}_r = \kappa_r(w_r - x_r p_r)$, $\dot{\mu}_l = \eta_l [y_l - c_l]_{\mu_l}^+$ where $y_l = (Rx)_l$ and $p_r = (R^T\mu)_r$):
   $$\dot{V} = \sum_r \left(1 - \frac{x_r^*}{x_r}\right)(w_r - x_r p_r) + \sum_l (\mu_l - \mu_l^*)[y_l - c_l]_{\mu_l}^+.$$
   Note that $[y_l - c_l]_{\mu_l}^+$ satisfies $(\mu_l - \mu_l^*)[y_l - c_l]_{\mu_l}^+ \le (\mu_l - \mu_l^*)(y_l - c_l)$ because when $\mu_l = 0$ and $y_l < c_l$, the projection drops a term $(-\mu_l^*)(y_l - c_l) \ge 0$. Expanding and substituting $w_r = x_r^* p_r^*$ and $\sum_r (x_r - x_r^*)(p_r - p_r^*) = \sum_l (\mu_l - \mu_l^*)(y_l - y_l^*)$:
   $$\dot{V} \le \sum_r \left(\frac{x_r - x_r^*}{x_r}\right)\big(x_r^* p_r^* - x_r p_r^* + x_r(p_r^* - p_r)\big) + \sum_l (\mu_l - \mu_l^*)(y_l - y_l^* + y_l^* - c_l)$$
   $$= -\sum_{r=1}^{|\mathcal{F}|} \frac{w_r}{x_r x_r^*}(x_r - x_r^*)^2 + \sum_{l=1}^{|E|} (\mu_l - \mu_l^*)(y_l^* - c_l).$$
   By complementary slackness, $\mu_l^*(y_l^* - c_l) = 0$ and $\mu_l(y_l^* - c_l) \le 0$ (since $\mu_l \ge 0$ and $y_l^* \le c_l$). Thus both sums are $\le 0$, proving $\dot{V} \le -\sum_r \frac{w_r}{x_r x_r^*}(x_r - x_r^*)^2 \le 0$! $\blacksquare$

### Theorem 4 (Two-Phase Valiant Load Balancing $2$-Competitiveness — Valiant–Brebner 1981; Valiant 1982; Chang–Lee–Jou 2002; Keslassy et al. 2005)
**Statement**: *On any symmetric non-blocking datacenter topology (such as a $k$-ary Clos Fat-Tree with full-duplex link capacities $c_e = 1$ where the uniform all-to-all demand matrix $U_{s,d} = \frac{1}{N}$ induces link load $\le 1$ on every directed link), routing any hose-model traffic matrix $D$ ($\sum_d D_{s,d} \le 1$ and $\sum_s D_{s,d} \le 1$) via two-phase uniform intermediate relay routing induces load $\le 2$ on every directed link—independently of traffic matrix skew.*

**Step-by-Step Proof**:
1. Let $N = |V_{\text{srv}}|$ be the number of servers. In Phase 1, each server $s$ splits its total outgoing traffic $O_s = \sum_{d} D_{s,d} \le 1$ equally across all $N$ intermediate relay servers $m \in V_{\text{srv}}$, sending flow $f^{(1)}_{s \to m} = \frac{O_s}{N} \le \frac{1}{N} = U_{s,m}$.
2. In Phase 2, each relay server $m$ forwards the fraction $\frac{1}{N} D_{s,d}$ to final destination $d$. Summing over all sources $s$, the total Phase-2 flow from $m$ to $d$ is $f^{(2)}_{m \to d} = \sum_{s} \frac{1}{N} D_{s,d} = \frac{I_d}{N} \le \frac{1}{N} = U_{m,d}$ where $I_d = \sum_s D_{s,d} \le 1$ is $d$'s total ingress demand.
3. Because both $f^{(1)} \le U$ and $f^{(2)} \le U$ are dominated componentwise by the uniform all-to-all matrix $U$, and routing $U$ over equal-cost shortest paths loads every directed link by at most $1$, the combined two-phase load on every directed link $e$ is $\text{load}_e(f^{(1)}) + \text{load}_e(f^{(2)}) \le 1 + 1 = 2$. $\blacksquare$

### Theorem 5 (Räcke's $O(\log n)$-Competitive Oblivious Routing Theorem via FRT & MWU, 2008)
**Statement**: *For any undirected capacitated graph $G = (V, E, c)$ on $n = |V|$ vertices, there exists a convex combination of $O(m \log n)$ hierarchical FRT tree routings producing a single static oblivious routing table $\mathcal{R}$ whose congestion on **every** multicommodity demand matrix $D$ is at most $O(\log n) \cdot \operatorname{OPT}_{\text{cong}}(D)$.*

**Step-by-Step Proof**:
1. *Reduction to Single-Edge Demands via Linear Duality*: Let $\mathcal{R}$ be any unit-flow routing table mapping each pair $(u, v)$ to a unit $u$-$v$ flow $\mathcal{R}_{uv}$. For any demand matrix $D$ with optimal offline congestion $\operatorname{OPT}(D) = 1$, there exists a feasible multicommodity flow decomposing $D$ into paths consuming $\le c_{e'}$ on each edge $e' \in E$. Viewing each edge $e' = (u, v)$ carrying flow $\le c_{e'}$ as an atomic demand of size $c_{e'}$ between $u$ and $v$, linearity of oblivious routing implies that the maximum congestion ratio $\max_{D} \frac{\text{cong}(\mathcal{R}, D)}{\operatorname{OPT}(D)}$ equals the maximum relative load induced when routing all single-edge capacity demands $(u, v, c_{e'})$ across $G$:
   $$\rho(\mathcal{R}) \le \max_{e \in E} \frac{1}{c_e} \sum_{e'=(u,v) \in E} c_{e'} \cdot \mathcal{R}_{uv}(e).$$
2. *Existential Dual Metric Bound via FRT Trees*: For any probability distribution $p_e \ge 0$ ($\sum_{e \in E} p_e = 1$) over edges, define edge lengths $\ell_e = p_e / c_e$, so $\sum_{e \in E} c_e \ell_e = 1$. By the Fakcharoenphol–Rao–Talwar (FRT 2004) theorem, we can sample a dominating tree metric $T$ ($d_T(u, v) \ge d_\ell(u, v)$) such that $\mathbb{E}_T[d_T(u, v)] \le O(\log n) d_\ell(u, v)$ for all $(u, v)$.
3. Routing each demand $c_{e'}$ for $e' = (u, v)$ along $T$ (and projecting $T$'s edges onto shortest paths in $(G, \ell)$) causes total $\ell$-weighted load at most:
   $$\mathbb{E}_T\left[\sum_{e \in E} \ell_e \cdot \text{load}_e(T)\right] = \sum_{e'=(u,v) \in E} c_{e'} \mathbb{E}_T[d_T(u, v)] \le O(\log n) \sum_{e'=(u,v) \in E} c_{e'} d_\ell(u, v) \le O(\log n) \sum_{e' \in E} c_{e'} \ell_{e'} = O(\log n).$$
   Since $\ell_e = p_e / c_e$, this means $\mathbb{E}_T\big[\sum_{e \in E} p_e \frac{\text{load}_e(T)}{c_e}\big] \le O(\log n)$ for *every* distribution $p$!
4. *Minimax / Multiplicative Weights Equivalence*: By von Neumann's Minimax Theorem (constructive via Multiplicative Weights Updates $p_e^{(t+1)} \propto p_e^{(t)} \exp(\eta \cdot \text{load}_e(T^{(t)})/c_e)$), the average $\mathcal{R} = \frac{1}{T}\sum_{t=1}^T \mathcal{R}_{T^{(t)}}$ over $O(m \log n)$ iterations satisfies $\frac{\text{load}_e(\mathcal{R})}{c_e} \le O(\log n)$ for **all** $e \in E$ simultaneously. $\blacksquare$

---

## Stage H — Complexity Derivations (Asymptotic & Non-Asymptotic)

| Algorithm / Protocol | Time / Convergence Complexity | Space / State Complexity | Optimality & Competitive Ratio |
| :--- | :--- | :--- | :--- |
| **Generalized Algebraic Dijkstra** | $O((\lvert E \rvert + \lvert V \rvert)\log \lvert V \rvert \cdot T_\otimes)$ | $O(\lvert V \rvert + \lvert E \rvert)$ | Optimal on all graphs $\iff$ left-isotonic + monotone |
| **Path-Vector / Generalized Bellman–Ford / SPVP** | $O(\lvert V \rvert\cdot \lvert E \rvert \cdot T_\otimes)$ | $O(\lvert V \rvert)$ per destination | Converges on all graphs $\iff$ strictly monotone; optimal if also left-isotonic; SPVP safe if Dispute-Wheel-free (sufficient, not necessary) |
| **BGP Stable Paths Decision (SPP)** | **NP-complete** (3SAT $\le_p$ SPP) | $O(\lvert V \rvert)$ path state | Polynomial under Gao–Rexford valley-free hierarchy |
| **Kelly Primal-Dual NUM** | $O(1/\varepsilon)$ gradient steps (exponential local Lyapunov decay) | $O(1)$ per link ($\mu_l$) & per flow ($x_r$) | Exact global optimum of $\sum w_r \ln x_r$ ($0$ central coordination) |
| **Valiant Two-Phase Load Balancing** | $O(1)$ per-packet random relay choice | $O(1)$ stateless or $O(N)$ flow table | **$2$-competitive** on all hose-model permutation demands |
| **Räcke Oblivious Routing (FRT + MWU)** | $\tilde{O}(m^2 n)$ preprocessing; $O(1)$ table lookup | $O(n^2 m)$ routing table | **$O(\log n)$-competitive** on all multicommodity demands |

---

## Stage I — Counterexamples, Tightness & Structural Failure Cases

1. **Shortest-Widest Non-Isotonicity Counterexample**: Maximizing bottleneck bandwidth first and breaking ties by minimum hop count violates left-isotonicity when a narrow upstream edge $e$ equalizes the bottleneck of two candidate paths ($(10, 2) \prec (8, 1)$ yet $(5, 1) \otimes (8, 1) = (5, 2) \prec (5, 1) \otimes (10, 2) = (5, 3)$).
2. **Widest-Path Zero-Cost Cycle Failure without Strict Monotonicity**: In the widest-path algebra $(\mathbb{R}_{\ge 0}, \max, \min)$, extending a signature $b = 5$ along an edge of capacity $\lambda = 10$ yields $\min(10, 5) = 5 = b$ (weak monotonicity, NOT strict monotonicity!). On a cycle of links of capacity $10$ reachable via a link of capacity $5$, synchronous path-vector without loop detection can circulate around the cycle without worsening the signature.
3. **BGP Bad Gadget vs. Disagree Gadget (Sufficiency vs. Necessity of Dispute Wheels)**: By the contrapositive of Theorem 2, a Dispute Wheel is *necessary* for non-uniqueness ($0$ or $\ge 2$ stable states) or SPVP divergence, but absence of a Dispute Wheel is **only sufficient—not necessary**—for stability or convergence. Indeed, the **Disagree Gadget** (nodes $1, 2$ preferring $(1, 2, 0)$ and $(2, 1, 0)$ over direct paths) contains a 2-node Dispute Wheel and yet admits **two** stable solutions (only oscillating under synchronous simultaneous best-response updates, whereas Bad Gadget has **zero** stable solutions under *any* schedule). More generally, Griffin–Shepherd–Wilfong show instances with masked Dispute Wheels that still admit a unique stable assignment.
4. **AIMD Bufferbloat Sawtooth in Deep Buffers**: Because loss-based AIMD increases `cwnd` until the bottleneck buffer overflows ($q_{\max} = B_{\text{buf}}$), installing a deep $10\times \mathrm{BDP}$ buffer inflates average RTT by $5\times$–$10\times$ without adding a single bit per second of throughput!
5. **Shortest-Path Oblivious Routing $\Omega(n)$ Lower Bound**: On a parallel-bypass network where $k = \Theta(n)$ pairs $(s_i, t_i)$ share a 3-hop central highway edge $e_{\text{hw}} = (a, b)$ of capacity $1$ alongside disjoint 4-hop private bypass paths of capacity $1$, any shortest-path oblivious router routes all $k$ pairs across $e_{\text{hw}}$ (congestion $k$), whereas routing each pair on its private bypass achieves congestion $1$ ($\Omega(n)$ competitive ratio gap).

---

## Stage J — Companion Pure Python Implementation Walkthrough

The companion module [`networks_and_routing.py`](./networks_and_routing.py) implements all three sub-branches in pure Python 3 standard library:

- **Sub-Branch 22.1 — Routing Algebras & BGP Stability**:
  - `RoutingAlgebra(name, identity, invalid, extend, compare)` and `AlgebraViolation`: Automated finite-domain verifier of `.check_monotonicity(strict=...)` and `.check_isotonicity(strict=...)`.
  - Built-in algebras: `shortest_path_algebra()`, `widest_path_algebra()`, `most_reliable_algebra()`, `widest_shortest_algebra()`, `shortest_widest_algebra()`, and `gao_rexford_algebra()`.
  - `generalized_dijkstra(adj, algebra, destination)` and `generalized_bellman_ford(adj, algebra, destination)`.
  - `BGPStablePaths(nodes, edges, permitted, destination)`: Implements `.find_all_stable_paths()`, `.simulate_spvp()`, and `.detect_dispute_wheel()`, plus factory gadgets `bad_gadget_spp()`, `disagree_gadget_spp()`, and `good_gadget_spp()`.
- **Sub-Branch 22.2 — Kelly NUM & BBR Congestion Control**:
  - `KellyNUMSimulator(routing_matrix, capacities, weights)` and `NUMResult`: Decentralized primal-dual shadow-price flow solver computing exact `.bregman_quadratic_lyapunov(...)` and `.kkt_residual(...)`.
  - `simulate_aimd(...)` and `simulate_bbr(...)`: Discrete-time bottleneck queue simulators tracking throughput, queueing delay, and Kleinrock's power metric $\text{Throughput}/\text{RTT}$.
- **Sub-Branch 22.3 — Oblivious Routing & Datacenter Fabrics**:
  - `FatTreeTopology`, `build_fat_tree(k, link_cap)`, and `evaluate_ecmp_vs_valiant(ft, demands, hash_fn)`: Full-duplex 3-tier Clos Fat-Tree builder and ECMP vs. Valiant two-phase load-balancing evaluator.
  - `HierarchicalTree`, `all_pairs_shortest_paths(nodes, edges)`, `sample_frt_tree(nodes, dists, rng)`, and `RackeObliviousRouter(nodes, edges)`: FRT probabilistic tree embedding and Multiplicative-Weights oblivious routing table synthesizer.

Run all self-tests directly:
```bash
python3 -B 03-beyond-tda/branches/22-computer-networks-and-routing-algebras/networks_and_routing.py
```

---

## Stage K — Industrial & Scientific Grounding

### Documented Engineering Systems
- **Global Internet BGP & Tier-1 Transit Backbones**: Every ISP router (Cisco IOS-XR, Juniper JunOS, FRRouting, BIRD) executes path-vector BGP governed by Gao–Rexford customer/peer/provider `LOCAL_PREF` policies. Control-plane analysis and verification tools occupy complementary layers: **Batfish** (Fogel et al., NSDI 2015) parses multi-vendor router configurations to compute simulated data-plane forwarding tables, and **Minesweeper** (Beckett et al., SIGCOMM 2017) encodes BGP route-selection rules and policy attributes directly into SMT constraints, whereas **Bagpipe** (Weitz et al., OOPSLA 2016) and **Daggitt & Griffin** directly formalize Sobrinho routing algebras and algebraic convergence invariants.
- **Google BBR (TCP & QUIC across YouTube, Google.com, GCP, and Linux Kernel `tcp_bbr.c`)**: Deployed across Google's global edge and internal WAN as well as Linux kernels worldwide, replacing cubic loss-driven queue filling with windowed `BtlBw` and `RTprop` pacing.
- **Google B4 / Jupiter Clos Fabrics & AI Training Clusters (NVIDIA Spectrum-X, Ultra Ethernet, Meta RoCEv2)**: Hyperscale datacenters build multi-tier Clos Fat-Tree fabrics and use Valiant Load Balancing (WCMP / packet spraying / adaptive routing) and traffic-engineering oblivious/semi-oblivious split ratios to prevent ECMP hash collisions during collective `AllReduce` LLM training.

### Relevant Engineering Roles & Required Skills
- **Network Algorithm & Transport Protocol Engineer**: Requires command of BBR/CUBIC state machines, ECN/AQM (RED, CoDel, PIE), and Kelly NUM fairness analysis.
- **Cloud & AI Fabric Architect**: Requires mastery of Clos Fat-Tree / Dragonfly topologies, ECMP vs. Valiant packet spraying, and LP/oblivious WAN traffic engineering.

---

## Stage L — Cross-Multiverse Connections & Interdisciplinary Boundaries (R3(F))

1. **Why It Belongs**: Diverges from Shortest Paths (`00.3`), Network Flows (`01.06`), and Metric Tree Embeddings (`02.10`) when routing policies break nonnegative additive triangle inequalities (requiring abstract path-vector algebras), congestion control couples decentralized rate updates to global convex duality, and oblivious traffic matrices must achieve $O(\log n)$-competitive throughput without knowing demands in advance.
2. **What Is Genuinely Algorithmic**: Sobrinho's routing-algebra strict monotonicity and left-isotonicity necessity/sufficiency theorems, Griffin–Shepherd–Wilfong BGP Stable Paths Problem (Dispute Wheels and NP-completeness), Kelly Network Utility Maximization (NUM) KKT optimality and Bregman-quadratic Lyapunov stability, Kleinrock BDP optimality and BBR pacing, Valiant 2-phase Clos Fat-Tree load balancing, and Räcke's $O(\log n)$ oblivious routing via FRT trees + Multiplicative Weights Updates.
3. **Required Mathematical Foundations**: Dijkstra and Bellman–Ford shortest-path invariants (`00.3`), Max-Flow Min-Cut and multicommodity flows (`01.06`), LP Duality, KKT conditions, and Minimax (`01.05`), and FRT probabilistic tree embeddings (`02.10`).
4. **Topics Belonging to a Separate Discipline**: Switch/NIC ASIC silicon design, SerDes modulation and optical/RF physical-layer engineering, Linux kernel socket ring-buffers, and vendor CLI BGP/OSPF operational configuration belong to Hardware Networking and Infrastructure Operations rather than TDA.
5. **Cross-Branch Knowledge Transfer**:
   - *Upstream Prerequisites*: [`00-prerequisites/graph-foundations`](../../../00-prerequisites/graph-foundations/README.md) (shortest-path relaxations); [`01-core-tda/network-flows`](../../../01-core-tda/network-flows/README.md) (multicommodity congestion flows); [`01-core-tda/linear-programming`](../../../01-core-tda/linear-programming/README.md) (LP Duality, KKT, Minimax); [`02-advanced-tda/metric-embeddings-bourgain-and-frt`](../../../02-advanced-tda/metric-embeddings-bourgain-and-frt/README.md) (FRT $O(\log n)$ tree embeddings powering Räcke's router).
   - *Sibling Stage 03 Bridges*: [`03-beyond-tda/branches/02-algorithmic-game-theory`](../02-algorithmic-game-theory/README.md) (selfish routing PoA and BGP incentives); [`03-beyond-tda/branches/03-distributed-systems-and-consensus`](../03-distributed-systems-and-consensus/README.md) (asynchronous message passing and self-stabilization); [`03-beyond-tda/branches/05-continuous-optimization-and-manifolds`](../05-continuous-optimization-and-manifolds/README.md) (Bregman divergences and primal-dual dynamics); [`03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms`](../27-distributed-and-parallel-graph-algorithms/README.md) (`CONGEST` bandwidth-constrained routing).
6. **What a Student Should Learn**: Prove Sobrinho's algebraic routing criteria and Dispute-Wheel BGP oscillation constructions, derive Kelly NUM KKT stability and Valiant's factor-of-2 Fat-Tree bound, synthesize Räcke oblivious trees via MWU + FRT, and verify protocols in [`networks_and_routing.py`](./networks_and_routing.py).

---

## Stages M & N — Level 5 Doctoral Preparation & Level 6 Frontier Challenges

- **Level 5 Doctoral Research Pathway** (see [`04-research-frontier/phd-pathways/README.md`](../../../04-research-frontier/phd-pathways/README.md)):
  - *Fast Nearly-Linear Oblivious Routing via $\ell_\infty$-Multiplicative Weights & Laplacian Solvers*: Study how Sherman (STOC 2017) and Räcke–Shah–Täubig (SODA 2014) combine Räcke's tree decomposition with electrical flows (`03-rnla-03`) to compute $O(\log^2 n)$-competitive oblivious routings in nearly linear time $\tilde{O}(m)$.
  - *BGP Verification via Algebraic Abstract Interpretation*: Formalize modular compositional verification of BGP configurations using Sobrinho algebras.
- **Level 6 Frontier Open Problems** (see [`04-research-frontier/open-problems/README.md`](../../../04-research-frontier/open-problems/README.md)):
  1. **Game-Theoretic Coexistence & Equilibrium Stability of Heterogeneous Model-Based (BBR) and Loss/Delay-Based (CUBIC / Swift) Congestion Control**: Characterizing the exact Lyapunov stability, buffer-size bifurcation thresholds, and Nash equilibria when heterogeneous BBRv1/v2/v3 flows compete with ECN/loss-based flows across multi-bottleneck networks with heterogeneous RTTs remains an active theoretical and systems open problem.
  2. **Instance-Optimal Dynamic & Learning-Augmented Oblivious Routing for AI Collectives**: Can learning-augmented routing combine worst-case $O(\log n)$ Räcke oblivious guarantees with $(1 + \varepsilon)$-competitive congestion when predicted AI collective traffic matrices are accurate?

---

## Stage O — Authoritative Verified Bibliography

1. **Valiant, L. G. (1982)**. *A Scheme for Fast Parallel Communication*. SIAM Journal on Computing, 11(2):350–361. DOI: `10.1137/0211027` (`[valiant1982scheme]`).
2. **Kelly, F. P., Maulloo, A. K., & Tan, D. K. H. (1998)**. *Rate Control for Communication Networks: Shadow Prices, Proportional Fairness and Stability*. Journal of the Operational Research Society, 49(3):237–252. DOI: `10.1057/palgrave.jors.2600523` (`[kelly1998rate]`).
3. **Griffin, T. G., Shepherd, F. B., & Wilfong, G. (2002)**. *The Stable Paths Problem and Interdomain Routing*. IEEE/ACM Transactions on Networking, 10(2):232–243. DOI: `10.1109/90.993304` (`[griffin2002stable]`).
4. **Sobrinho, J. L. (2002)**. *Algebra and Algorithms for QoS Path Computation and Hop-by-Hop Routing in the Internet*. IEEE/ACM Transactions on Networking, 10(4):541–550. DOI: `10.1109/TNET.2002.801397` (`[sobrinho2002algebra]`).
5. **Sobrinho, J. L. (2003)**. *Network Routing with Path Vector Protocols: Theory and Applications*. In Proceedings of ACM SIGCOMM 2003, pp. 49–60. DOI: `10.1145/863955.863963` (`[sobrinho2003network]`).
6. **Fakcharoenphol, J., Rao, S., & Talwar, K. (2004)**. *A Tight Bound on Approximating Arbitrary Metrics by Tree Metrics*. Journal of Computer and System Sciences, 69(3):485–497. DOI: `10.1016/j.jcss.2004.04.011` (`[frt-2004-trees]`).
7. **Räcke, H. (2008)**. *Optimal Hierarchical Decompositions for Congestion Minimization in Networks*. In Proceedings of the 40th Annual ACM Symposium on Theory of Computing (STOC 2008), pp. 255–264. DOI: `10.1145/1374376.1374415` (`[racke2008optimal]`).
8. **Cardwell, N., Cheng, Y., Gunn, C. S., Yeganeh, S. H., & Jacobson, V. (2016)**. *BBR: Congestion-Based Congestion Control*. ACM Queue, 14(5):20–53 / Communications of the ACM, 60(2):58–66. DOI: `10.1145/3012426.3022184` (`[cardwell2016bbr]`).

---

## Stage P — Mastery Verification Checklist

- [ ] Define Sobrinho's left-isotonicity and strict monotonicity axioms and prove why Widest-Shortest is isotonic while Shortest-Widest fails left-isotonicity.
- [ ] Formalize the BGP Stable Paths Problem, trace Bad Gadget vs. Disagree Gadget vs. Good Gadget, and prove that absence of a Dispute Wheel guarantees a unique stable routing state.
- [ ] Derive the KKT conditions for Kelly's Network Utility Maximization ($\sum w_r \ln x_r$) and prove global stability $\dot{V}(x, \mu) \le 0$ of the Bregman-quadratic Lyapunov function.
- [ ] Explain Kleinrock's optimal operating point ($\mathrm{BDP} = \mathrm{BtlBw} \times \mathrm{RTprop}$) and contrast AIMD's bufferbloat sawtooth against BBR's model-based pacing loop.
- [ ] Prove Valiant's factor-of-$2$ congestion bound on Clos Fat-Tree fabrics for any hose-model demand matrix.
- [ ] Prove Räcke's $O(\log n)$ oblivious routing theorem via FRT tree embeddings and Multiplicative Weights Updates, and execute all 15 verification exercises in [`exercises/solutions.md`](./exercises/solutions.md).
