# Computer Networks, Algebraic Routing & Congestion Control — Problem Set (`problems.md`)

> **Branch**: [`03-beyond-tda/branches/22-computer-networks-and-routing-algebras`](../README.md)  
> **Companion Module**: [`networks_and_routing.py`](../networks_and_routing.py)  
> **Hints**: [`hints.md`](./hints.md) | **Solutions**: [`solutions.md`](./solutions.md)  
> **Distribution**: 15 graded exercises spanning `Level 0` (1) $\to$ `Level 1` (2) $\to$ `Level 2` (3) $\to$ `Level 3` (3) $\to$ `Level 4` (3) $\to$ `Level 5` (2) $\to$ `Level 6` (1).

---

## Level 0 — Foundational Comprehension & Trace (1 Problem)

### Problem 1: Sobrinho Routing Algebra Axioms & Shortest-Widest Counterexample <a id="problem-1"></a>
- **Difficulty Tier**: `Level 0` | **Sub-Branch**: [22.1 Routing Algebras & BGP Stability](../01-routing-algebras-and-bgp-stability/README.md)
- **Expected Artifacts**: Explicit algebraic trace on both Widest-Shortest and Shortest-Widest signatures; Python verification with `RoutingAlgebra`.

Consider a 4-node directed graph toward destination $0$ where node $v$ learns two paths to $0$:
$$P_1 \text{ with signature } \sigma(P_1) = (10\text{ Gbps},\; 2\text{ hops}), \qquad P_2 \text{ with signature } \sigma(P_2) = (8\text{ Gbps},\; 1\text{ hop}),$$
and upstream node $u$ connects to $v$ via a single directed link $e = (u, v)$ of bandwidth $5\text{ Gbps}$ and hop length $1$.

1. Under the **Shortest-Widest** preference order (maximize bottleneck bandwidth first, break ties by minimum hop count), determine which path $v$ prefers, compute both extended signatures at $u$ ($\lambda \otimes \sigma(P_1)$ and $\lambda \otimes \sigma(P_2)$), and prove that left-isotonicity fails.
2. Under the **Widest-Shortest** preference order (minimize hop count first, break ties by maximum bottleneck bandwidth), repeat the computation and check whether weak left-isotonicity and strict left-isotonicity hold.
3. Verify both algebras on finite signature/label test sets using `shortest_widest_algebra()` and `widest_shortest_algebra()` in `networks_and_routing.py`, confirming both `AlgebraViolation` witnesses and strict monotonicity.
- **Navigation**: [Hint 1](./hints.md#hint-1) | [Solution 1](./solutions.md#solution-1)

---

## Level 1 — Core Algebraic Mechanics (2 Problems)

### Problem 2: Generalized Dijkstra Exactness Under Left-Isotonicity & Monotonicity <a id="problem-2"></a>
- **Difficulty Tier**: `Level 1` | **Sub-Branch**: [22.1 Routing Algebras & BGP Stability](../01-routing-algebras-and-bgp-stability/README.md)
- **Expected Artifacts**: Step-by-step settlement induction proof, failure construction when monotonicity fails, and multi-algebra Dijkstra test.

Let $\mathcal{A} = (\Sigma, L, \preceq, \otimes, e_0, \phi)$ be a routing algebra where $\preceq$ is a total preorder with minimum $e_0$ and maximum $\phi$ ($\lambda \otimes \phi = \phi$).

1. State precisely the settlement invariant of destination-rooted **Generalized Dijkstra** and prove by induction that if $\mathcal{A}$ is **left-isotonic** and **monotone**, every popped vertex $v$ satisfies $\text{dist}[v] = \sigma^*(v)$ (where $\sigma^*(v)$ is optimal over all paths from $v$ to destination $0$).
2. Construct an explicit 3-node counterexample demonstrating that when **monotonicity fails** (even if left-isotonicity holds), Generalized Dijkstra can permanently settle a suboptimal distance.
3. Contrast `shortest_path_algebra()`, `widest_path_algebra()`, and `most_reliable_algebra()` on a shared multi-path directed network using `generalized_dijkstra`, proving why weak monotonicity suffices for Dijkstra's signature optimality on `widest_path_algebra()` even though strict monotonicity fails.
- **Navigation**: [Hint 2](./hints.md#hint-2) | [Solution 2](./solutions.md#solution-2)

### Problem 3: Strict Monotonicity vs. Left-Isotonicity in Path-Vector Convergence (Sobrinho 2003) <a id="problem-3"></a>
- **Difficulty Tier**: `Level 1` | **Sub-Branch**: [22.1 Routing Algebras & BGP Stability](../01-routing-algebras-and-bgp-stability/README.md)
- **Expected Artifacts**: Proof separating convergence from optimality across arbitrary topologies, and explicit Bellman–Ford vs. true-optimum discrepancy trace.

A common misconception conflates Sobrinho's convergence condition with his optimality condition.

1. Prove that **strict monotonicity** ($\alpha \prec \lambda \otimes \alpha$ whenever $\alpha \neq \phi$ and $\lambda \otimes \alpha \neq \phi$) is sufficient for synchronous `generalized_bellman_ford` (and loop-free path-vector routing) to converge on **every** finite directed graph $G = (V, E)$, even when **left-isotonicity fails**.
2. Construct a concrete 4-node graph on `shortest_widest_algebra()` where `generalized_bellman_ford` and `generalized_dijkstra` both terminate cleanly in $\le |V| - 1$ rounds yet **fail** to find the globally best simple path from source $u$ to destination $0$.
3. Conversely, give a 2-node directed cycle on `widest_path_algebra()` illustrating why dropping strict monotonicity (keeping only weak monotonicity) requires explicit loop-suppression or finite-hop tie-breaking to rule out cyclic oscillation without edge-cost degradation.
- **Navigation**: [Hint 3](./hints.md#hint-3) | [Solution 3](./solutions.md#solution-3)

---

## Level 2 — Protocol Policies & Convex Optimization (3 Problems)

### Problem 4: Gao–Rexford Valley-Free Commercial Routing & DAG Potential Proof <a id="problem-4"></a>
- **Difficulty Tier**: `Level 2` | **Sub-Branch**: [22.1 Routing Algebras & BGP Stability](../01-routing-algebras-and-bgp-stability/README.md)
- **Expected Artifacts**: Explicit valley-free state machine check, DAG acyclicity Dispute-Wheel impossibility proof, and `gao_rexford_algebra` simulation.

In inter-domain BGP, links are classified from receiver $u$'s perspective toward neighbor $v$ as `'C'` (Customer, rank $0$), `'R'` (Peer, rank $1$), or `'P'` (Provider, rank $2$), subject to the **valley-free export invariant**: an AS may export any route to its customers, but may only export customer-learned routes (`rank == 0`) to its peers and providers.

1. Explain why any path containing a `P -> R`, `P -> P`, `R -> P`, or `R -> R` transition (a "valley") is strictly forbidden by `gao_rexford_algebra()`.
2. Prove the **Gao–Rexford Convergence Theorem (2001)**: assuming the customer-provider subgraph has no directed provider-to-customer cycles (it forms a DAG), prove that no **Dispute Wheel** can exist under valley-free export and strict `C < R < P` local preference.
3. Build a 5-AS commercial graph in Python combining valid customer cones (`C -> C`), peered transit (`C -> R`), and an illegal valley (`P -> R` / `P -> P`), verifying with `generalized_bellman_ford` which nodes reach destination $0$ and which paths become `invalid`.
- **Navigation**: [Hint 4](./hints.md#hint-4) | [Solution 4](./solutions.md#solution-4)

### Problem 5: BGP Stable Paths Problem — Bad Gadget, Disagree Gadget & Dispute-Wheel Nuance <a id="problem-5"></a>
- **Difficulty Tier**: `Level 2` | **Sub-Branch**: [22.1 Routing Algebras & BGP Stability](../01-routing-algebras-and-bgp-stability/README.md)
- **Expected Artifacts**: Exhaustive state-transition table on Bad Gadget & Disagree Gadget, counterexample proving Dispute-Wheel absence is sufficient but not necessary, and `BGPStablePaths` simulation.

Let $(G, 0, \mathcal{P}, \Lambda)$ be an instance of the Griffin–Shepherd–Wilfong Stable Paths Problem (SPP).

1. Analyze **Bad Gadget** ($3$ nodes $1, 2, 3$ around destination $0$ where each $i$ prefers $(i, (i\bmod 3)+1, 0) <_i (i, 0)$): prove by exhaustive case analysis on all $3^3$ assignments why **zero** stable path assignments exist, and extract its 3-pivot **Dispute Wheel** $\Pi = (\vec{u}, \vec{Q}, \vec{R})$.
2. Analyze **Disagree Gadget** (nodes $1, 2$ preferring $(1, 2, 0)$ and $(2, 1, 0)$ over direct paths $(1, 0)$ and $(2, 0)$): identify both stable assignments, trace synchronous simultaneous oscillation vs. asynchronous convergence, and prove why a Dispute Wheel is **necessary** for instability/non-uniqueness but **not sufficient** for zero stable states.
3. Construct an explicit 4-node SPP instance that **contains a Dispute Wheel** yet still admits a **unique** stable path assignment and converges under asynchronous SPVP, confirming with `BGPStablePaths.find_all_stable_paths()`, `.detect_dispute_wheel()`, and `.simulate_spvp()`.
- **Navigation**: [Hint 5](./hints.md#hint-5) | [Solution 5](./solutions.md#solution-5)

### Problem 6: Kelly NUM KKT System & Weighted Proportional Fairness vs. Max-Min Fairness <a id="problem-6"></a>
- **Difficulty Tier**: `Level 2` | **Sub-Branch**: [22.2 Kelly NUM & BBR Congestion Control](../02-kelly-num-and-bbr-congestion-control/README.md)
- **Expected Artifacts**: Closed-form $L$-link KKT derivation, first-order variational proof of weighted proportional fairness, and numerical KKT comparison via `KellyNUMSimulator`.

Consider an $L$-link linear tandem network with identical link capacities $c_1 = \dots = c_L = C > 0$. Flow $0$ traverses all $L$ links, while flows $r = 1, \dots, L$ each traverse single link $r$ exclusively; all weights equal $w_r = w > 0$ (later generalized to $w_0, w_1, \dots, w_L$).

1. Derive the closed-form KKT optimal rates $x_r^*$ and link shadow prices $\mu_l^*$ for equal weights $w_r = 1$, proving $x_0^* = \frac{C}{L+1}$ and $x_r^* = \frac{L C}{L+1}$ ($r \ge 1$), and show how total network throughput scales as $\frac{L^2 + 1}{L + 1} C \sim L C$ rather than the Max-Min Fair throughput $\frac{L+1}{2} C$.
2. Prove directly from strict concavity of $U(x) = \sum_r w_r \ln x_r$ over $\{x > 0 : Rx \le c\}$ that KKT optimality is equivalent to the **weighted proportional fairness** variational inequality $\sum_r w_r \frac{x_r - x_r^*}{x_r^*} \le 0$.
3. Verify the analytical solution for $L = 2$ and $L = 4$ using `KellyNUMSimulator`, asserting exact rate accuracy, vanishing KKT residual, and strictly higher $\sum \ln x_r$ than Max-Min Fairness.
- **Navigation**: [Hint 6](./hints.md#hint-6) | [Solution 6](./solutions.md#solution-6)

---

## Level 3 — Dynamical Systems, Congestion Control & Queueing Physics (3 Problems)

### Problem 7: Kelly–Maulloo–Tan Bregman-Quadratic Lyapunov Global Stability Proof <a id="problem-7"></a>
- **Difficulty Tier**: `Level 3` | **Sub-Branch**: [22.2 Kelly NUM & BBR Congestion Control](../02-kelly-num-and-bbr-congestion-control/README.md)
- **Expected Artifacts**: Full calculus proof of $V \ge 0$ and $\dot{V} \le 0$, transpose cancellation identity, and trajectory monotonicity verification.

Consider Kelly's continuous-time primal-dual dynamics $\dot{x}_r = \kappa_r(w_r - x_r p_r)$ and $\dot{\mu}_l = \eta_l [y_l - c_l]_{\mu_l}^+$ with $y = Rx$, $p = R^T \mu$, and equilibrium $(x^*, \mu^*)$.

1. Prove that the scaled Itakura–Saito / Burg Bregman term $g(z) = z - 1 - \ln z$ ($z = x_r / x_r^*$) is non-negative and strictly convex on $(0, \infty)$ with unique minimum $0$ at $z = 1$, establishing positive definiteness of $V(x, \mu)$ around $(x^*, \mu^*)$.
2. Differentiate $V(x(t), \mu(t))$ term-by-term, prove the exact projection inequality $(\mu_l - \mu_l^*)[y_l - c_l]_{\mu_l}^+ \le (\mu_l - \mu_l^*)(y_l - c_l)$, and use the adjoint identity $\langle x - x^*, R^T(\mu - \mu^*) \rangle = \langle R(x - x^*), \mu - \mu^* \rangle$ to deduce
   $$\dot{V}(x, \mu) \le -\sum_{r=1}^F \frac{w_r}{x_r x_r^*}(x_r - x_r^*)^2 + \sum_{l=1}^L (\mu_l - \mu_l^*)(y_l^* - c_l) \le 0.$$
3. Run `KellyNUMSimulator` on an asymmetric 3-link, 4-flow mesh where only a subset of links bottleneck, and verify monotone decay of `lyapunov_history` toward zero and complementary slackness ($\mu_l^* \approx 0$ on slack links).
- **Navigation**: [Hint 7](./hints.md#hint-7) | [Solution 7](./solutions.md#solution-7)

### Problem 8: Kleinrock's Operating Point, AIMD Bufferbloat vs. BBR Model-Based Pacing <a id="problem-8"></a>
- **Difficulty Tier**: `Level 3` | **Sub-Branch**: [22.2 Kelly NUM & BBR Congestion Control](../02-kelly-num-and-bbr-congestion-control/README.md)
- **Expected Artifacts**: Piecewise optimization proof of Kleinrock's optimum, closed-form AIMD sawtooth average queue & power formulas, and simulator comparison.

Let a bottleneck pipe have bandwidth $C = \mathrm{BtlBw} > 0$, base round-trip delay $T_0 = \mathrm{RTprop} > 0$, bandwidth-delay product $\mathrm{BDP} = C T_0$, and tail-drop FIFO buffer $B_{\text{buf}} > 0$.

1. Express steady-state $\text{Throughput}(W)$ and $\text{RTT}(W)$ as piecewise functions of inflight data $W \in (0, \mathrm{BDP} + B_{\text{buf}}]$, and prove that **Kleinrock's Power** $\mathcal{P}(W) = \text{Throughput}(W) / \text{RTT}(W)$ attains its unique global maximum $C / T_0$ precisely at $W^* = \mathrm{BDP}$.
2. Derive the steady-state average standing queue, mean RTT, and Kleinrock power of loss-based AIMD (additive increase $+\alpha$ per round, multiplicative decrease $\beta = 1/2$ upon overflow at $W_{\max} = \mathrm{BDP} + B_{\text{buf}}$), proving that when $B_{\text{buf}} \gg \mathrm{BDP}$ the mean queueing delay scales as $\Theta(B_{\text{buf}} / C)$ without increasing throughput (**bufferbloat**).
3. Using `simulate_aimd` and `simulate_bbr`, sweep $B_{\text{buf}} \in \{20, 40, 120\}$ packets for $C = 10, T_0 = 2$ and quantitatively verify BBR's near-constant RTT and growing power advantage over AIMD.
- **Navigation**: [Hint 8](./hints.md#hint-8) | [Solution 8](./solutions.md#solution-8)

### Problem 9: Discrete Euler Step-Size Stability Bounds & Heterogeneous Bottleneck Sharing <a id="problem-9"></a>
- **Difficulty Tier**: `Level 3` | **Sub-Branch**: [22.2 Kelly NUM & BBR Congestion Control](../02-kelly-num-and-bbr-congestion-control/README.md)
- **Expected Artifacts**: Linearized discrete Jacobian stability condition, empirical divergence vs. convergence experiment via `KellyNUMSimulator`.

In continuous time, Kelly's primal-dual flow converges for arbitrary gains $\kappa_r, \eta_l > 0$. When discretized into packet-RTT rounds with finite step size $\Delta t > 0$:
$$x_r^{(k+1)} = x_r^{(k)} + \Delta t \, \kappa_r (w_r - x_r^{(k)} p_r^{(k)}), \qquad \mu_l^{(k+1)} = \max\!\big(0,\; \mu_l^{(k)} + \Delta t \, \eta_l (y_l^{(k)} - c_l)\big).$$

1. Compute the linearized discrete-time Jacobian around an interior equilibrium $(x^*, \mu^*)$ for a single link $c$ shared by $F$ flows of equal weight $w$, and show how the maximum permissible step size $\Delta t \cdot \eta$ scales inversely with path price sensitivity $\sum_r w_r / (p_r^*)^2 = \sum_r (x_r^*)^2 / w_r$ (Kelly–Maulloo–Tan / Paganini stability condition).
2. Explain physically why under identical $\Delta t \eta$, increasing the link capacity $c$ or number of low-RTT flows can destabilize an aggressive step size into sustained limit-cycle oscillations unless gains scale inversely with capacity/RTT.
3. Demonstrate in Python with `KellyNUMSimulator` both stable convergence (small `dt`) and numerical instability/oscillation (oversized `dt` or `eta`), contrasting KKT residuals and final Lyapunov values.
- **Navigation**: [Hint 9](./hints.md#hint-9) | [Solution 9](./solutions.md#solution-9)

---

## Level 4 — Oblivious Routing,Clos Fabrics & Metric Tree Embeddings (3 Problems)

### Problem 10: $k$-ary Clos Fat-Tree Combinatorics & Adversarial ECMP $\Omega(k)$ Collision Gap <a id="problem-10"></a>
- **Difficulty Tier**: `Level 4` | **Sub-Branch**: [22.3 Oblivious Routing & Datacenter Fabrics](../03-oblivious-routing-and-datacenter-fabrics/README.md)
- **Expected Artifacts**: Closed-form switch/port/bisection counts, path-multiplicity proof, and explicit worst-case ECMP collision construction on `build_fat_tree`.

Consider a 3-tier $k$-ary Clos Fat-Tree ($k$ even) constructed exclusively from identical $k$-port switches with full-duplex unit-capacity links ($c_e = 1$).

1. Derive exact closed-form expressions for the number of pods, edge switches, aggregation switches, core switches, total servers $N = k^3 / 4$, total switches $5k^2 / 4$, and total number of equal-cost $6$-hop shortest paths between two servers in distinct pods ($(k/2)^2$).
2. Prove that the bisection bandwidth across the aggregation–core boundary equals $N / 2$ (non-blocking $1:1$ oversubscription), meaning every $1$-permutation of the $N$ servers admits an offline multicommodity routing with congestion $\operatorname{OPT}_{\text{cong}} = 1.0$.
3. Construct an explicit inter-pod permutation and adversarial hash function `hash_fn` for $k = 4$ and $k = 6$ in `evaluate_ecmp_vs_valiant`, verifying that single-path ECMP suffers congestion $\ge k/2$ (and up to $k$ across pod uplinks) while Valiant load balancing stays $\le 2.0$.
- **Navigation**: [Hint 10](./hints.md#hint-10) | [Solution 10](./solutions.md#solution-10)

### Problem 11: Valiant Load Balancing $2$-Competitiveness & Locality Bandwidth Tax Analysis <a id="problem-11"></a>
- **Difficulty Tier**: `Level 4` | **Sub-Branch**: [22.3 Oblivious Routing & Datacenter Fabrics](../03-oblivious-routing-and-datacenter-fabrics/README.md)
- **Expected Artifacts**: Exact hose-model factor-$2$ proof, intra-pod/intra-rack locality overhead derivation, and multi-traffic-matrix benchmark.

In the **hose traffic model**, a demand matrix $D \in \mathbb{R}_{\ge 0}^{N \times N}$ satisfies $\sum_{d} D_{sd} \le 1$ (egress bound) and $\sum_{s} D_{sd} \le 1$ (ingress bound) for all $N$ servers.

1. Prove Theorem 4 (Valiant–Brebner 1981; Valiant 1982; Chang–Lee–Jou 2002; Keslassy et al. 2005): if the uniform all-to-all matrix $U_{xy} = 1/N$ loads every directed link by at most $1$ under shortest-path equal splitting, then two-phase uniform intermediate server relay routing induces directed link load **at most $2$** for **every** hose-model matrix $D$.
2. Analyze the **locality bandwidth tax**: if a workload is $100\%$ intra-rack (each server $s$ sends $1.0$ only to an intra-edge neighbor under the same edge switch, never touching aggregation or core links), compare the total switch-link hop-bandwidth consumed by direct shortest-path routing ($2$ hops) versus naive global VLB ($\approx 6$ expected hops across the core).
3. Test `evaluate_ecmp_vs_valiant` across balanced uniform traffic, adversarial stride traffic, and hotspot rack traffic on a $k=4$ Fat-Tree, proving VLB maintains $\le 2.0$ congestion across every matrix while beating adversarial ECMP cleanly.
- **Navigation**: [Hint 11](./hints.md#hint-11) | [Solution 11](./solutions.md#solution-11)

### Problem 12: Highway-vs-Bypass $\Omega(n)$ Shortest-Path Gap & Räcke $O(\log n)$ Dual Proof <a id="problem-12"></a>
- **Difficulty Tier**: `Level 4` | **Sub-Branch**: [22.3 Oblivious Routing & Datacenter Fabrics](../03-oblivious-routing-and-datacenter-fabrics/README.md)
- **Expected Artifacts**: $\Omega(n)$ oblivious shortest-path lower bound, single-edge demand duality reduction, FRT expectation bound, and `RackeObliviousRouter` experiment.

For an undirected capacitated graph $G = (V, E, c)$ ($n = |V|$), an oblivious routing $\mathcal{R} = \{f_{uv}\}_{u \neq v}$ must fix unit flows independent of the demand matrix $D$.

1. Construct the $k$-pair **highway-vs-bypass** network ($n = 5k + 2$, unit capacities $c_e = 1$) where every pair $(s_i, t_i)$ has a shared 3-hop path through central highway $(a, b)$ and a disjoint 4-hop bypass. Prove that offline $\operatorname{OPT}_{\text{cong}}(D) = 1$, while shortest-path oblivious routing suffers competitive ratio $k = \Omega(n)$.
2. Prove the **Single-Edge Demand Reduction**: show that $\sup_{D \neq 0} \frac{\text{cong}(\mathcal{R}, D)}{\operatorname{OPT}_{\text{cong}}(D)} \le \max_{e \in E} \frac{1}{c_e} \sum_{e'=(u,v) \in E} c_{e'} \mathcal{R}_{uv}(e)$, and explain why combining FRT expected stretch $O(\log n)$ on $\ell_e = p_e / c_e$ with von Neumann's Minimax Theorem yields Räcke's $O(\log n)$ bound.
3. Build $k \in \{4, 8\}$ highway-vs-bypass graphs in Python and verify with `RackeObliviousRouter` that MWU over FRT tree embeddings slashes congestion on $(a, b)$ far below shortest-path routing while estimating the single-edge competitive ratio.
- **Navigation**: [Hint 12](./hints.md#hint-12) | [Solution 12](./solutions.md#solution-12)

---

## Level 5 — Doctoral Research Preparation & Complexity Reductions (2 Problems)

### Problem 13: 3-SAT $\le_p$ BGP Stable Paths NP-Completeness Reduction & Algebraic Verification <a id="problem-13"></a>
- **Difficulty Tier**: `Level 5` | **Sub-Branch**: [22.1 Routing Algebras & BGP Stability](../01-routing-algebras-and-bgp-stability/README.md) | **Pathway**: [Level 5 Doctoral Assignments](../../../../04-research-frontier/phd-pathways/level-5-doctoral-thesis-assignments.md)
- **Expected Artifacts**: Explicit variable-clause gadget reduction (Griffin–Shepherd–Wilfong 2002), completeness & soundness proof, and working Python 3-SAT-to-SPP compiler checked on satisfiable and unsatisfiable 3-CNF formulas.

1. Formalize the polynomial-time Karp reduction from `3-SAT` to the decision problem `SPP-SOLVABLE` (*Does a given BGP Stable Paths instance $(G, 0, \mathcal{P}, \Lambda)$ admit at least one stable path assignment?*), specifying each **variable gadget** (Disagree Gadget) and **clause gadget** (modified 3-pivot Bad Gadget triggered when all 3 literals evaluate `False`).
2. Prove **both directions** of correctness:
   - ($\Rightarrow$) Any satisfying truth assignment induces a stable path assignment in which every clause gadget's Dispute Wheel is broken by at least one satisfied literal link;
   - ($\Leftarrow$) Any stable path assignment forces each variable gadget into a consistent Boolean state and leaves no unbroken clause Bad Gadget, reconstructing a satisfying truth assignment.
3. Implement a clean Python compiler mapping arbitrary 3-CNF formulas into `BGPStablePaths` instances, and test it on both a satisfiable formula $(x_1 \lor \neg x_2 \lor x_3) \land (\neg x_1 \lor x_2 \lor \neg x_3)$ and an unsatisfiable pair $(x_1) \land (\neg x_1)$ (padded to 3-CNF) to verify exact correspondence via `.find_all_stable_paths()`.
- **Navigation**: [Hint 13](./hints.md#hint-13) | [Solution 13](./solutions.md#solution-13)

### Problem 14: Explicit MWU Convergence Rate for Räcke Oblivious Routing & $\tilde{O}(m)$ Sherman Route <a id="problem-14"></a>
- **Difficulty Tier**: `Level 5` | **Sub-Branch**: [22.3 Oblivious Routing & Datacenter Fabrics](../03-oblivious-routing-and-datacenter-fabrics/README.md) | **Pathway**: [Level 5 Doctoral Assignments](../../../../04-research-frontier/phd-pathways/level-5-doctoral-thesis-assignments.md)
- **Expected Artifacts**: Quantitative potential-function proof of the Hedge / MWU iteration bound, width-reduction analysis, and empirical convergence-vs-iterations trace using `RackeObliviousRouter`.

Recall from Theorem 5 that each round $t$ samples an FRT tree $T^{(t)}$ under dual lengths $\ell_e^{(t)} = p_e^{(t)} / c_e$, suffering expected dual-weighted congestion $\le \beta = O(\log n)$, while a single sampled tree can have worst-case maximum relative edge load $L_{\max}$ (width $\rho$).

1. Using the standard Multiplicative Weights Update potential $\Phi^{(t)} = \sum_{e \in E} w_e^{(t)}$ with step $\eta \in (0, 1/(2 L_{\max})]$ (or explicit normalized losses $m_e^{(t)} = \text{load}_e(T^{(t)}) / (c_e L_{\max}) \in [0, 1]$), prove rigorously how the average routing table $\bar{\mathcal{R}} = \frac{1}{T}\sum_{t=1}^T \mathcal{R}_{T^{(t)}}$ achieves relative load at most $(1 + \varepsilon) \beta + \frac{L_{\max} \ln m}{\varepsilon T}$ on every edge $e \in E$, yielding $T = O(m^2 \ln m / \varepsilon^2)$ or (with deterministic / width-bounded splitting via $O(\log n)$-stretch trees) $O(m \log n)$ support size after Carathéodory / LP sparsification.
2. Explain the algorithmic bottleneck in Räcke (2008)'s $O(m^2 n)$ combinatorial construction and describe at a formal research level how Räcke–Shah–Täubig (SODA 2014) and Sherman (STOC 2017) eliminate the $\Omega(m n)$ tree-projection bottleneck using $\ell_\infty$ oblivious electrical-flow / congestion-approximator trees in $\tilde{O}(m)$ time.
3. Run an iteration sweep $T \in \{5, 15, 40, 80\}$ on `RackeObliviousRouter` for a multi-cycle network, verifying monotonic improvement of worst-case demand congestion and stability of the estimated competitive ratio.
- **Navigation**: [Hint 14](./hints.md#hint-14) | [Solution 14](./solutions.md#solution-14)

---

## Level 6 — Research Frontier Challenge (1 Problem)

### Problem 15: Multi-Bottleneck Heterogeneous Coexistence of BBR vs. AIMD/CUBIC & Stability Bifurcation <a id="problem-15"></a>
- **Difficulty Tier**: `Level 6` | **Sub-Branch**: [22.2 Kelly NUM & BBR Congestion Control](../02-kelly-num-and-bbr-congestion-control/README.md) | **Dossier**: [Level 6 Frontier Dossiers](../../../../04-research-frontier/open-problems/level-6-frontier-dossiers.md)
- **Expected Artifacts**: Rigorous structural separation between homogeneous Kelly NUM and heterogeneous BBR-vs-AIMD competition, quantitative buffer-depth bifurcation experiment, and honest open-problem scoping.

While homogeneous Kelly NUM admits a global Lyapunov certificate ($\dot{V} \le 0$) and single-flow BBR locks cleanly onto Kleinrock's optimum $\mathrm{BtlBw} \times \mathrm{RTprop}$, real Internet bottlenecks host competing populations of **model-based BBR** (`cwnd_gain = 2.0`, windowed max delivery rate & min RTT) and **loss-based AIMD/CUBIC** flows sharing heterogeneous RTTs and finite switch buffers $B_{\text{buf}}$.

1. **Known Mathematical Failure of Homogeneous NUM Reduction**: Prove why a competing system of BBRv1-like pacing flows and loss-based AIMD flows **cannot** be expressed as maximizing a common strictly concave separable sum utility $\sum_r U_r(x_r)$ under fixed prices, identifying two non-variational mechanisms: (a) BBR's non-monotonic response when queue inflation masks $\mathrm{RTprop}$ while inflated inflight (`2 * BDP`) sustains delivery rate shares proportional to `2 * BDP` over shallow buffers, and (b) delayed stale-sample feedback across asymmetric RTTs.
2. **Shallow vs. Deep Buffer Bifurcation Simulation**: Implement a clean multi-flow shared-FIFO bottleneck simulator pairing an AIMD flow and a BBRv1-style `2 * BDP` flow over $B_{\text{buf}} \in \{0.25\,\mathrm{BDP},\; 2.0\,\mathrm{BDP},\; 5.0\,\mathrm{BDP}\}$. Measure each flow's achieved throughput share, drop rate, and standing queue occupancy, demonstrating the **shallow-buffer throughput capture** ($\le 1.0\,\mathrm{BDP}$) vs. **deep-buffer share inversion** ($\ge 4.0\,\mathrm{BDP}$).
3. **Genuine Open Research Boundary**: State clearly what is solved experimentally/partially (e.g., BBRv2/v3 loss/ECN headroom reduces starvation in shallow buffers, Ware et al. IMC 2019 modeling of BBRv1's inflight-cap fixed points) and what remains **genuinely open** regarding general $K$-bottleneck, heterogeneous-RTT global Lyapunov stability and incentive-compatible Nash coexistence.
- **Navigation**: [Hint 15](./hints.md#hint-15) | [Solution 15](./solutions.md#solution-15)
