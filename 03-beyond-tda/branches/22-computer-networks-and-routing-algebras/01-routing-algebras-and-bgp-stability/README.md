# Sub-Branch 22.1 — Routing Algebras, Path-Vector Protocols & BGP Stability

> **Parent Treatise**: [Branch 22 Monograph](../README.md)  
> **Companion Module**: [`networks_and_routing.py`](../networks_and_routing.py) (`RoutingAlgebra`, `shortest_path_algebra`, `widest_path_algebra`, `widest_shortest_algebra`, `shortest_widest_algebra`, `gao_rexford_algebra`, `generalized_dijkstra`, `generalized_bellman_ford`, `BGPStablePaths`, `bad_gadget_spp`, `disagree_gadget_spp`, `good_gadget_spp`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) (Exercises 1–5, 13) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

When an IP router forwards a packet toward a destination, it relies on a local routing table computed by a distributed protocol: either an intra-domain link-state/distance-vector protocol (OSPF, IS-IS, RIP) or the inter-domain **Border Gateway Protocol (BGP)**. If path costs are non-negative numbers added together, classical Dijkstra and Bellman–Ford work seamlessly.

However, real networks route on **rich composite policies**:
- *QoS Traffic Engineering*: Maximize bottleneck bandwidth first, then minimize delay (*Shortest-Widest*), or minimize hop count first, then maximize bottleneck bandwidth (*Widest-Shortest*).
- *Commercial Inter-Domain BGP (Gao–Rexford)*: Prefer revenue-generating **Customer** routes over settlement-free **Peer** routes, and prefer Peer routes over paid **Provider** routes, while enforcing the **valley-free rule** (never transit traffic between two providers or peers).

**Sobrinho's Routing Algebra** answers with surgical precision: *When does a distributed protocol converge, and when does it find globally optimal paths across every topology?* Path-vector convergence on arbitrary graphs holds **if and only if** extending a path always makes it strictly less preferred (**strict monotonicity**), whereas guaranteeing **globally optimal** hop-by-hop routes also requires that path extension preserve relative preference order (**left-isotonicity**). And when commercial BGP policies violate monotonicity across competing Autonomous Systems, **Griffin, Shepherd, and Wilfong's Stable Paths Theory** proves that cyclic preference conflicts (**Dispute Wheels**) are necessary for divergence or multiplicity—and their absence is sufficient (though not necessary) for unique convergence!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\mathcal{A} = (\Sigma, L, \preceq, \otimes, e_0, \phi)$ | **Routing Algebra**: signatures $\Sigma$, edge labels $L$, total preference preorder $\preceq$ ($\alpha \prec \beta$ means $\alpha$ is strictly preferred to $\beta$), extension operator $\otimes: L \times \Sigma \to \Sigma$, origin identity $e_0$, and prohibited/invalid signature $\phi$. |
| $\alpha \oplus \beta = \min_{\preceq}(\alpha, \beta)$ | Choice operator selecting the preferred signature between $\alpha$ and $\beta$. |
| $(G, 0, \mathcal{P}, \Lambda)$ | **BGP Stable Paths Problem (SPP)**: graph $G=(V, E)$, destination $0 \in V$, permitted simple paths $\mathcal{P}_u$ from $u$ to $0$, and ranking $\le_u$ on $\mathcal{P}_u$. |
| $\pi = (\pi(u))_{u \in V}$ | Path assignment where $\pi(0) = (0)$ and $\pi(u) \in \mathcal{P}_u \cup \{\epsilon\}$. |
| $\operatorname{choices}(u, \pi)$ | Available valid one-hop extensions $\{(u)\pi(v) \in \mathcal{P}_u : (u, v) \in E \land u \notin \pi(v)\}$. |
| $\Pi = (\vec{u}, \vec{Q}, \vec{R})$ | **Dispute Wheel**: pivot cycle $u_0, \dots, u_{k-1}$ ($k \ge 2$) with direct paths $Q_i \in \mathcal{P}_{u_i}$ and rim segments $R_i$ from $u_i$ to $u_{i+1}$ such that $R_i Q_{i+1} \in \mathcal{P}_{u_i}$ and $R_i Q_{i+1} <_{u_i} Q_i$ for all $i \pmod k$. |

- **Left-Isotonicity**: $\forall \lambda \in L,\; \forall \alpha, \beta \in \Sigma:\quad \alpha \preceq \beta \implies \lambda \otimes \alpha \preceq \lambda \otimes \beta$.
- **Strict Left-Isotonicity**: $\forall \lambda \in L,\; \forall \alpha, \beta \in \Sigma:\quad (\alpha \prec \beta \land \lambda \otimes \alpha \neq \phi) \implies \lambda \otimes \alpha \prec \lambda \otimes \beta$.
- **Monotonicity / Strict Monotonicity**: $\forall \lambda \in L,\; \forall \alpha \in \Sigma \setminus \{\phi\}:\quad \alpha \preceq \lambda \otimes \alpha$ (strict: $\alpha \prec \lambda \otimes \alpha$ whenever $\lambda \otimes \alpha \neq \phi$).
- **SPP Stability Condition**: Assignment $\pi$ is *stable* iff $\pi(u) = \min_{\le_u} \operatorname{choices}(u, \pi)$ for every $u \in V \setminus \{0\}$.

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Sobrinho's Algebraic Characterization of Dijkstra & Bellman–Ford (2002 / 2003)
1. **Why Isotonicity is Necessary for Hop-by-Hop Routing**: In any destination-based routing table, a downstream node $v$ forwards traffic along a *single* selected best path $P_1$ ($\sigma(P_1) \preceq \sigma(P_2)$) and hides suboptimal path $P_2$ from upstream neighbor $u$. If $\lambda \otimes \sigma(P_2) \prec \lambda \otimes \sigma(P_1)$ (non-isotonicity), node $u$'s globally optimal route requires $v$ to forward $u$'s packets along $P_2$ while $v$ forwards its own packets along $P_1$—impossible in destination-based hop-by-hop forwarding!
2. **Why Monotonicity Enables Greedy Dijkstra Settlement**: When Dijkstra settles the unsettled node $v$ minimizing $\text{dist}[v]$ under $\preceq$, any alternative path to $v$ through an unsettled node $w$ ($\text{dist}[v] \preceq \text{dist}[w]$) has signature $\lambda_1 \otimes \dots \otimes \lambda_r \otimes \text{dist}[w] \succeq \text{dist}[w] \succeq \text{dist}[v]$ by monotonicity and isotonicity, so $\text{dist}[v]$ can never be improved.
3. **Why Strict Monotonicity Drives Vector Convergence Across All Topologies (Sobrinho 2003)**: If $\alpha \prec \lambda \otimes \alpha$ along every edge, traversing any cycle $C$ of length $\ge 1$ yields $\sigma(C \cdot P) \succ \sigma(P)$ strictly worse than simple path $P$, guaranteeing that path-vector routing converges in finite time (and Bellman–Ford in $\le |V|-1$ rounds) on **every** graph—even *without* left-isotonicity, though converged paths are guaranteed optimal on every graph only when left-isotonicity also holds! $\blacksquare$

### B. Griffin–Shepherd–Wilfong Dispute Wheel Sufficiency & NP-Completeness of SPP (2002)
1. **No Dispute Wheel $\implies$ Unique Stable Solution (Sufficient, Not Necessary)**: If an SPP instance has no Dispute Wheel, iteratively freezing the node with the globally minimal/direct path inductively eliminates every node without cyclic dependencies, yielding a unique stable state $\pi^*$ to which any fair asynchronous SPVP execution converges. Conversely, absence of a Dispute Wheel is **not necessary**: instances containing Dispute Wheels can still possess stable path assignments (e.g., *Disagree Gadget* has 2 stable states, and masked Dispute Wheels can yield a unique stable state).
2. **NP-Completeness of SPP Stability Existence**: Griffin, Shepherd, and Wilfong reduce 3-SAT to SPP stability by building one 2-stable-state **Disagree Gadget** per Boolean variable $x_i$ (encoding $x_i = \text{True}$ vs. $x_i = \text{False}$) and one 3-node **Bad Gadget** (Dispute Wheel) per 3-CNF clause $C_j = (\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$. If any literal $\ell_{j,r}$ in clause $C_j$ is satisfied by the variable gadgets, it offers an external preferred path to node $r$ of $C_j$'s Bad Gadget that breaks the clause's Dispute Wheel! If all three literals of $C_j$ are false, $C_j$'s Bad Gadget remains unbroken and has no stable state. Thus the overall SPP network admits a stable path assignment if and only if the 3-CNF formula is satisfiable! $\blacksquare$

### C. Gao–Rexford Commercial Valley-Free Convergence Theorem (2001)
When AS relationships form an acyclic provider-customer DAG ($u \text{ provider of } v$) plus peer links, and every AS (1) strictly prefers Customer routes (rank $0$) over Peer/Provider routes (ranks $1, 2$) and (2) obeys the **valley-free export rule** (only Customer-learned routes are exported to Peers and Providers), no Dispute Wheel can ever form: any indirect path preference within Customer routes must follow the acyclic customer-provider DAG downward, while Peer/Provider transitions cannot chain more than one non-customer hop! $\blacksquare$

---

## 4. Worked Numerical Trace

1. **Axiom Audit on 6 Algebras (`networks_and_routing.py`)**:
   - **Shortest-Path** $(\mathbb{R}_{\ge 0}, \min, +)$ with $w > 0$: Strictly monotone ($\checkmark$), strictly left-isotonic ($\checkmark$).
   - **Widest-Path** $(\mathbb{R}_{\ge 0}, \max, \min)$: Weakly monotone ($\checkmark$), **fails strict monotonicity** ($\min(10, 5) = 5$), weakly left-isotonic ($\checkmark$).
   - **Widest-Shortest** (min hops, max bw): Strictly monotone ($\checkmark$), weakly left-isotonic ($\checkmark$) $\implies$ Generalized Dijkstra is exact!
   - **Shortest-Widest** (max bw, min hops): **Fails left-isotonicity** on $\sigma_a = (10, 2) \prec \sigma_b = (8, 1)$ with edge $\lambda = (5, 1)$ since $\lambda \otimes \sigma_a = (5, 3) \succ \lambda \otimes \sigma_b = (5, 2)$!
2. **BGP Gadget Traces**:
   - `bad_gadget_spp()`: `find_all_stable_paths()` returns `[]` ($0$ solutions); `simulate_spvp()` detects a persistent oscillation cycle; `detect_dispute_wheel()` extracts the 3-pivot Dispute Wheel.
   - `disagree_gadget_spp()`: `find_all_stable_paths()` returns $2$ distinct stable states: `{0:(0,), 1:(1,2,0), 2:(2,0)}` and `{0:(0,), 1:(1,0), 2:(2,1,0)}`.
   - `good_gadget_spp()`: `find_all_stable_paths()` returns the unique stable state `{0:(0,), 1:(1,3,0), 2:(2,0), 3:(3,0)}` and `detect_dispute_wheel()` returns `None`.

---

## 5. Complexity Comparison Table

| Algebra / Protocol Problem | Monotone? | Left-Isotonic? | Algorithmic Complexity |
| :--- | :--- | :--- | :--- |
| **Shortest-Path ($w > 0$)** | Strict | Strict | Dijkstra $O((m+n)\log n)$ |
| **Widest-Path (Bottleneck)** | Weak only | Weak only | Modified Dijkstra $O((m+n)\log n)$ |
| **Widest-Shortest** | Strict | Weak | Generalized Dijkstra $O((m+n)\log n)$ |
| **Shortest-Widest** | Strict (with hop $h_e \ge 1$) | **No (Fails!)** | Path-vector converges, but hop-by-hop suboptimal; requires Pareto frontier |
| **Gao–Rexford BGP Policy** | Strict (hop tie-break) | Conditional on hierarchy | Converges in $O(\text{diam}_{\text{DAG}})$ phases |
| **General BGP SPP Stability** | Arbitrary rankings | **No** | **NP-complete** to decide existence |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Deploying Non-Isotonic Metrics in Hop-by-Hop IGP/BGP**: Configuring routers to pick highest-bandwidth then lowest-delay paths locally causes upstream nodes to lose optimal routes or oscillate when equal-bottleneck paths differ in hop count.
2. **BGP Multi-Exit Discriminator (`MED`) & Local-Pref Dispute Wheels**: Overriding Gao–Rexford customer preferences (e.g., preferring a backup peer route over a direct customer route) creates real-world BGP route flapping and persistent Dispute Wheels.
3. **Python Correspondence ([`networks_and_routing.py`](../networks_and_routing.py))**:
   - `RoutingAlgebra.check_monotonicity` and `.check_isotonicity` automatically discover `AlgebraViolation` witnesses.
   - `generalized_dijkstra` and `generalized_bellman_ford` execute over any `RoutingAlgebra[S, L]`.
   - `BGPStablePaths` implements `.find_all_stable_paths()`, `.simulate_spvp()`, and `.detect_dispute_wheel()`.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Cross-Branch Links**: [`00-prerequisites/graph-foundations`](../../../../00-prerequisites/graph-foundations/README.md) | [`01-core-tda/reductions-and-complexity`](../../../../01-core-tda/reductions-and-complexity/README.md) | [`03-beyond-tda/branches/06-formal-verification-and-program-logics`](../../06-formal-verification-and-program-logics/README.md).
- **Verified Literature**: Griffin, Shepherd & Wilfong (2002, `griffin2002stable`, DOI `10.1109/90.993304`); Sobrinho (2002, `sobrinho2002algebra`, DOI `10.1109/TNET.2002.801397`; 2003, `sobrinho2003network`, DOI `10.1145/863955.863963`).
- **Mastery Check**:
  - [ ] Exhibit an explicit 3-node counterexample showing why Shortest-Widest routing violates left-isotonicity.
  - [ ] Prove that Widest-Shortest routing is both left-isotonic and strictly monotone.
  - [ ] Trace SPVP on Bad Gadget and prove why no stable path assignment exists.
  - [ ] Prove the 3-SAT $\le_p$ BGP Stable Paths Problem reduction using Disagree Gadgets and Bad Gadgets.
