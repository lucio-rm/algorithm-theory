# Dynamic & Nearly-Linear Flows — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/dynamic-and-nearly-linear-flows`](../README.md)  
**Companion Implementation**: [`algorithm.py`](../algorithm.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Time-Expanded Network Formulation for Quickest Flow
- **Difficulty**: `Level 0`
- **Problem Focus**: Construct a T-step time-expanded network for a 4-node directed graph and identify flow over time paths.
- **Audit Criteria**: Time-horizon expansion and vertex capacity constraints verified.
- **Statement**:
  Let $G = (V, E)$ be a directed graph with vertices $V = \{s, a, b, t\}$, capacities $u$, and integral transit times $\tau$:
  $$e_1 = (s, a): u_1 = 4, \tau_1 = 1; \quad e_2 = (a, t): u_2 = 3, \tau_2 = 2;$$
  $$e_3 = (s, b): u_3 = 2, \tau_3 = 1; \quad e_4 = (b, t): u_4 = 2, \tau_4 = 1.$$
  Vertices have no holdover storage ($h_v = 0$ for all $v \in V$). Consider a time horizon $T = 5$.
  1. **(a)** Formally define the static time-expanded network $G_T = (V_T, E_T)$ over time steps $\{0, 1, \dots, T\}$. Specify all copied vertices $v(\theta)$ and directed transit arcs $(u(\theta), v(\theta + \tau_e))$ with their capacities.
  2. **(b)** State Ford and Fulkerson's (1958) Temporally Repeated Flow theorem. Identify the two edge-disjoint paths $P_1 = (s, a, t)$ and $P_2 = (s, b, t)$, compute their bottleneck capacities $\gamma(P_i)$ and path transit delays $\tau(P_i)$, and calculate the total dynamic volume delivered to $t$ within horizon $T = 5$.
  3. **(c)** Verify that this temporally repeated flow equals the maximum static $(s(0), t(T))$-flow in $G_T$, and explain why intermediate vertex storage cannot increase the maximum dynamic flow in this single-source single-sink network.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
For part (b), path $P_1$ has bottleneck $\gamma(P_1) = \min(4, 3) = 3$ and delay $\tau(P_1) = 1 + 2 = 3$. Each unit sent at departure time $\theta$ arrives at $\theta + 3 \le 5$, giving departure window $\theta \in \{0, 1, 2\}$, which contributes $(5 - 3 + 1) \times 3$ or $(T - \tau(P)) \gamma(P)$ depending on continuous vs. discrete convention. In the continuous-interval model over $[0, T]$, flow injected during $\theta \in [0, T - \tau(P)]$ yields volume $(T - \tau(P)) \gamma(P) = (5 - 3) \times 3 = 6$. For $P_2$, delay is $1 + 1 = 2$, yielding $(5 - 2) \times 2 = 6$.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Push-Relabel Algorithm with FIFO Queue
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement Push-Relabel with height function h(u) and excess e(u), verifying O(n^3) bound.
- **Audit Criteria**: Steepest descent pushes and height upper bound h(u) <= 2n - 1 verified.
- **Statement**:
  Let $G = (V, E)$ be a static flow network with source $s$, sink $t$, capacities $u_e \ge 0$, and $n = |V|$. In the Goldberg-Tarjan push-relabel method, a preflow $f$ maintains excesses $e(v) = \sum_{w} f(w, v) - \sum_{w} f(v, w) \ge 0$ for all $v \in V \setminus \{s, t\}$, accompanied by a height function $h: V \to \mathbb{Z}_{\ge 0}$ satisfying $h(s) = n$, $h(t) = 0$, and $h(u) \le h(v) + 1$ for all residual edges $(u, v) \in E_f$.
  1. **(a)** Prove that if $h$ is a valid height function, there is no directed path from $s$ to $t$ in the residual graph $G_f$. Furthermore, prove that for any active vertex $u$ (where $e(u) > 0$), there exists a directed path from $u$ to $s$ in $G_f$, and deduce that $h(u) \le 2n - 1$.
  2. **(b)** Prove that the total number of relabel operations across the execution is at most $2n^2$, and the number of saturating pushes is at most $2nm$.
  3. **(c)** Trace the FIFO push-relabel algorithm on a 4-node network with vertices $\{s, a, b, t\}$ and capacities $u(s, a) = 10$, $u(s, b) = 10$, $u(a, b) = 2$, $u(a, t) = 8$, $u(b, t) = 10$. Show the sequence of pushes, relabels, and excess discharges until no active nodes remain.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
For part (a), any residual path $s = v_0, v_1, \dots, v_k = t$ must satisfy $h(v_{i}) \le h(v_{i+1}) + 1$, implying $h(s) - h(t) \le k < n$. But $h(s) - h(t) = n - 0 = n$, yielding a contradiction. For active nodes, since flow was pushed from $s$ to $u$, flow conservation implies some flow can be sent back to $s$ along residual arcs of positive reversed flow.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Electrical Flows & Laplacian Linear Systems
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that electrical flow minimizes total energy sum r_e f_e^2 subject to flow conservation.
- **Audit Criteria**: Dirichlet principle, Thomson principle, and Ohm's law duality verified.
- **Statement**:
  Let $G = (V, E)$ be a connected undirected graph with positive resistances $r_e > 0$ and conductances $c_e = 1 / r_e$. Let $B \in \mathbb{R}^{V \times E}$ be the signed incidence matrix, and let $b \in \mathbb{R}^V$ be an external demand vector satisfying $\sum_{v \in V} b_v = 0$.
  1. **(a)** Formulate **Thomson's Principle**: the electrical current $f^* \in \mathbb{R}^E$ solves $\min_{f: B f = b} \mathcal{E}(f) = \sum_{e \in E} r_e f_e^2 = f^T R f$, where $R = \text{diag}(r)$. Using Lagrange multipliers $\phi \in \mathbb{R}^V$ for the flow conservation constraints $B f = b$, derive Ohm's law $f^* = R^{-1} B^T \phi = C B^T \phi$ and show that the potentials $\phi$ satisfy the graph Laplacian system $L \phi = b$, with $L = B C B^T$.
  2. **(b)** Formulate **Dirichlet's Principle**: $\mathcal{E}^* = \max_{\phi} \left( 2 b^T \phi - \phi^T L \phi \right)$, and prove the duality between Thomson's energy minimization and Dirichlet's potential maximization. Show that the effective resistance between nodes $s$ and $t$ satisfies $R_{\text{eff}}(s, t) = (e_s - e_t)^T L^\dagger (e_s - e_t)$.
  3. **(c)** Consider a Wheatstone bridge graph on $V = \{1, 2, 3, 4\}$ with source $s = 1$, sink $t = 4$, and 5 resistors: $r(1, 2) = 1$, $r(1, 3) = 2$, $r(2, 3) = 1$, $r(2, 4) = 2$, $r(3, 4) = 1$. Compute the exact rational potentials $\phi_v$ and branch currents $f_e$ when 1 unit of current is routed from $1$ to $4$, and determine the effective resistance $R_{\text{eff}}(1, 4)$.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
Set $\phi_4 = 0$ as reference ground. Write the 3 nodal equations for vertices $1, 2, 3$: $(1/1 + 1/2)\phi_1 - \phi_2 - \phi_3/2 = 1$; for vertex 2: $-\phi_1 + (1 + 1 + 1/2)\phi_2 - \phi_3 = 0$; for vertex 3: $-\phi_1/2 - \phi_2 + (1/2 + 1 + 1)\phi_3 = 0$. Solve this linear system over the rationals.
</details>

---

### Exercise 4: Spielman-Teng SDD Solvers & Spectral Sparsification
- **Difficulty**: `Level 2`
- **Problem Focus**: Trace the O(m log^c n) symmetric diagonally dominant (SDD) solver via low-stretch spanning trees.
- **Audit Criteria**: Effective resistance sampling and Chebyshev acceleration verified.
- **Statement**:
  Let $G = (V, E)$ be a connected graph with $n$ vertices and $m$ edges, each having conductance $c_e > 0$. A subgraph $H = (V, E_H, \tilde{c})$ is an $\epsilon$-spectral sparsifier of $G$ if for all $x \in \mathbb{R}^V$:
  $$(1 - \epsilon) x^T L_G x \le x^T L_H x \le (1 + \epsilon) x^T L_G x$$
  1. **(a)** State and prove **Foster's Theorem**: the sum of effective resistances weighted by conductance across all edges equals $n - 1$:
     $$\sum_{e \in E} c_e R_{\text{eff}}(e) = n - 1$$
     using the orthogonal projection matrix $\Pi = C^{1/2} B^T L_G^\dagger B C^{1/2}$.
  2. **(b)** In the Spielman-Srivastava (2011) sparsification algorithm, each edge $e$ is sampled independently with probability $p_e \propto c_e R_{\text{eff}}(e)$. Show that the expected number of sampled edges is $O(n \log n / \epsilon^2)$ and explain why effective resistance serves as the optimal importance sampling distribution.
  3. **(c)** For the cycle graph $C_n$ with unit conductances $c_e = 1$, compute $R_{\text{eff}}(e)$ for every edge, verify Foster's theorem explicitly, and explain why no edge can be removed if $H$ must remain an $\epsilon$-spectral sparsifier for $\epsilon < 1$.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
For part (a), note that $\Pi^2 = \Pi$, so $\Pi$ is an orthogonal projection onto the range of $C^{1/2} B^T$, which has dimension $\text{rank}(L) = n - 1$. The trace $\text{Tr}(\Pi) = \sum_{e} \Pi_{ee} = \sum_e c_e (e_u - e_v)^T L^\dagger (e_u - e_v) = \sum_e c_e R_{\text{eff}}(e) = n - 1$. For $C_n$, each edge is in parallel with a path of length $n - 1$, so $R_{\text{eff}} = \frac{1 \times (n-1)}{1 + (n-1)} = \frac{n-1}{n}$.
</details>

---

### Exercise 5: Multiplicative Weights Update (MWU) for (1+epsilon)-Min-Cost Flow
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate Christiano et al. (2011) m^{4/3} flow algorithm using electrical flow routing and MWU weight updates.
- **Audit Criteria**: Resistance update r_e <- r_e (1 + epsilon |f_e| / c_e) analyzed.
- **Statement**:
  Let $G = (V, E)$ be an undirected flow network with capacities $u_e > 0$, source $s$, sink $t$, and target flow value $F^*$. Christiano et al. (STOC 2011) approximate maximum flow by iteratively routing electrical currents of value $F^*$ and updating resistances via Multiplicative Weights.
  1. **(a)** Let $f^{(t)}$ be the electrical flow routing $F^*$ units from $s$ to $t$ under resistances $r_e^{(t)}$. Define edge congestion $\text{cong}_e(f^{(t)}) = \frac{|f_e^{(t)}|}{u_e}$ and width $\rho = \max_{e, t} \text{cong}_e(f^{(t)})$. State the resistance update rule:
     $$r_e^{(t+1)} = r_e^{(t)} \left( 1 + \frac{\epsilon}{\rho} \frac{|f_e^{(t)}|}{u_e} \right)$$
     and write down the potential function $\Phi(t) = \sum_{e \in E} u_e r_e^{(t)}$.
  2. **(b)** Prove that after $T = \lceil 2 \rho \ln m / \epsilon^2 \rceil$ iterations, the average flow $\bar{f} = \frac{1}{T} \sum_{t=1}^T f^{(t)}$ routes $F^*$ units and satisfies $\bar{f}_e \le (1 + \epsilon) u_e$ for all $e \in E$, yielding a $(1 - O(\epsilon))$-approximate max flow upon scaling.
  3. **(c)** Trace 3 iterations of this scheme on a 2-node graph with 3 parallel edges from $s$ to $t$ having capacities $u = (1, 2, 4)$ and target flow $F^* = 6$, starting with uniform resistances $r^{(0)} = (1, 1, 1)$. Show how the congested edges receive increased resistances, diverting subsequent current to underutilized paths.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
Under uniform resistances $r = (1, 1, 1)$, parallel conductors share current equally: $f_1 = f_2 = f_3 = 6/3 = 2$. Congestions are $2/1 = 2$, $2/2 = 1$, $2/4 = 0.5$. Edge 1 has congestion 2, violating its capacity. In iteration 1, $r_1$ increases by the largest factor, increasing its electrical impedance and forcing more current into edges 2 and 3 in iteration 2.
</details>

---

### Exercise 6: Dynamic Trees (Link-Cut Trees) for Sleator-Tarjan O(m log n) Flow
- **Difficulty**: `Level 2`
- **Problem Focus**: Trace link, cut, path-min, and add-path operations on splay trees representing heavy paths.
- **Audit Criteria**: Amortized O(log n) cost per flow operation verified.
- **Statement**:
  Sleator and Tarjan (1983) introduced Link-Cut Trees to accelerate Dinic's blocking flow algorithm from $O(m n^2)$ to $O(m n \log n)$ by maintaining augmenting paths dynamically.
  1. **(a)** Describe the Link-Cut Tree decomposition: preferred edges, preferred paths, and the representation of each preferred path as an auxiliary Splay Tree keyed by vertex depth in the represented tree.
  2. **(b)** Formally define the structural primitives `access(v)`, `link(v, w)`, `cut(v)`, and the path query/update primitives `find_min_cap(v)` and `add_residual_cap(v, \Delta)`. Explain how lazy propagation tags maintain edge capacities under path updates.
  3. **(c)** Prove using the potential function $\Phi = \sum_{v \in V} \log(\text{size}(v))$ that each operation takes amortized $O(\log n)$ time. Explain how a blocking flow phase in Dinic's algorithm is executed: how many `link`, `cut`, and `access` operations occur per flow augmentation, and why the total phase time is $O(m \log n)$.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
In each augmentation, we find the bottleneck residual capacity on the path from $s$ to $t$ via `find_min_cap(s)`, push this flow along the path via `add_residual_cap(s, -\Delta)`, and `cut` each edge that becomes saturated (at least one edge is saturated per augmentation). An edge is linked at most once per blocking flow phase, so at most $m$ `link` operations and $m$ saturating `cut` operations occur.
</details>

---

### Exercise 7: Gale-Shapley Stable Flow & Flow with Demands
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove the circulation theorem of Hoffman: a circulation exists iff d_{in}(S) - c(delta^-(S)) <= c(delta^+(S)).
- **Audit Criteria**: Max-Flow Min-Cut reduction for lower and upper capacities verified.
- **Statement**:
  Let $G = (V, E)$ be a directed network with lower capacity bounds $\ell_e \ge 0$ and upper capacities $u_e \ge \ell_e$ on each edge $e \in E$. A **circulation** is a flow $f: E \to \mathbb{R}$ satisfying flow conservation $\sum_{e \in \delta^{\text{in}}(v)} f_e = \sum_{e \in \delta^{\text{out}}(v)} f_e$ at every vertex $v \in V$ and capacity bounds $\ell_e \le f_e \le u_e$ for all $e \in E$.
  1. **(a)** State and prove **Hoffman's Circulation Theorem**: a feasible circulation exists if and only if for every subset of vertices $S \subseteq V$:
     $$\sum_{e \in \delta^-(S)} \ell_e \le \sum_{e \in \delta^+(S)} u_e$$
     where $\delta^+(S)$ is the set of directed edges exiting $S$ and $\delta^-(S)$ is the set of directed edges entering $S$.
  2. **(b)** Provide the constructive reduction: define the shifted flow $f'_e = f_e - \ell_e \in [0, u_e - \ell_e]$ and show how adding an auxiliary source $s^*$ and sink $t^*$ with appropriate demands transforms the problem into a standard maximum $(s^*, t^*)$-flow instance.
  3. **(c)** Consider a directed 4-cycle $1 \to 2 \to 3 \to 4 \to 1$ with lower bounds $\ell = (1, 2, 1, 1)$ and upper bounds $u = (3, 4, 2, 3)$. Verify Hoffman's condition for all non-trivial subsets $S \subset \{1, 2, 3, 4\}$, construct the auxiliary network, and find a feasible circulation.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
For part (a), necessity follows by summing flow conservation over $v \in S$: $\sum_{e \in \delta^+(S)} f_e - \sum_{e \in \delta^-(S)} f_e = 0 \implies \sum_{e \in \delta^-(S)} \ell_e \le \sum_{e \in \delta^-(S)} f_e = \sum_{e \in \delta^+(S)} f_e \le \sum_{e \in \delta^+(S)} u_e$. For sufficiency, apply the Max-Flow Min-Cut theorem on the auxiliary network with source $s^*$ and sink $t^*$ where node imbalance $d(v) = \sum_{e \in \delta^{\text{in}}(v)} \ell_e - \sum_{e \in \delta^{\text{out}}(v)} \ell_e$ defines edge capacities to/from $s^*$ and $t^*$.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Chen et al. (FOCS 2022) m^{1+o(1)} Min-Cost Flow Architecture
- **Difficulty**: `Level 4`
- **Problem Focus**: Dissect the dynamic l_1-IPM interior point method using dynamic low-diameter graph decompositions.
- **Audit Criteria**: Recursive expander decomposition and maintenance under edge deletions analyzed.
- **Statement**:
  Chen, Kyng, Liu, Peng, Probst Gutenberg, and Sachdeva (FOCS 2022) achieved the breakthrough $m^{1+o(1)}$ runtime for Minimum Cost Flow by unifying interior point methods with dynamic graph algorithms.
  1. **(a)** In an $\ell_1$-barrier interior point method, each step computes a circulation $\Delta f \in \ker(B)$ that minimizes a linearized cost plus quadratic resistance regularization subject to bounded $\ell_1$-step norm:
     $$\min_{\Delta f: B \Delta f = 0} \langle g, \Delta f \rangle + \sum_{e \in E} \frac{r_e}{2} \Delta f_e^2$$
     Explain how this step reduces to finding a directed cycle $C$ maximizing the ratio $\rho(C) = \frac{\sum_{e \in C} g_e}{\sum_{e \in C} r_e}$ (the **Minimum Ratio Cycle** problem).
  2. **(b)** Let $T$ be a low-stretch spanning tree with average stretch $\tilde{O}(m \log n)$. Show that fundamental cycles $C_e = e \cup T[v, u]$ for off-tree chords $e = (u, v)$ approximate the cycle space, and express the gradient evaluation along $C_e$ as a tree-path potential difference $g_e - (\phi_u - \phi_v)$.
  3. **(c)** Explain why a static tree is insufficient over multiple IPM steps: why edge resistances change dynamically, and how recursive expander decompositions isolate resistance changes so that dynamic cycle maintenance achieves $m^{o(1)}$ amortized update time.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
When edge resistances $r_e$ change, the stretch of tree $T$ deteriorates. The authors decompose the graph into a hierarchy of expanders with boundary vertices (terminals). Within each expander, flows can be routed with low congestion; across expanders, a dynamic data structure maintains vertex potentials using link-cut trees and deterministic expander pruning.
</details>

---

### Exercise 9: Dynamic Decremental Shortest Paths & Flow via ES-Trees
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze Even-Shiloach trees maintaining single-source shortest paths under edge deletions in O(m n) total time.
- **Audit Criteria**: Level decrease invariants and amortized O(n) per edge deletion verified.
- **Statement**:
  Let $G = (V, E)$ be an unweighted, undirected graph undergoing edge deletions. An **Even-Shiloach (ES) Tree** rooted at source $s$ maintains single-source shortest path distances $d(s, v)$ for all $v \in V$ up to a maximum depth $D \le n$.
  1. **(a)** Define the data structures maintained at each vertex $v$: its current level $L[v] = d(s, v)$, a parent pointer, and an incoming edge set $N_{\text{in}}[v] = \{u \in N(v) : L[u] = L[v] - 1\}$. State the structural invariant that guarantees correctness of $L[v]$.
  2. **(b)** Formally specify the update algorithm when an edge $e = (u, v)$ is deleted. When $v$ loses its last parent in $N_{\text{in}}[v]$, how is $L[v]$ updated? Prove that levels are monotonically non-decreasing: $L^{(t)}[v] \le L^{(t+1)}[v]$ for all $t$.
  3. **(c)** Prove that the total time required to maintain the ES-tree across an arbitrary sequence of edge deletions until all edges are deleted is $O(m \cdot D)$, which is $O(m n)$ when $D = n$. Conclude that the amortized time per edge deletion is $O(n)$.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
Each vertex $v$ increases its level at most $D$ times. When $L[v]$ increments, the algorithm scans all incident edges $(v, w) \in E$ to find alternative parents or update neighbors. The cost incurred by $v$ during its lifetime is at most $\sum_{\ell=1}^D \text{deg}(v) = D \cdot \text{deg}(v)$. Summing over all $v \in V$: $\sum_{v \in V} D \cdot \text{deg}(v) = 2 m D = O(m D)$.
</details>

---

### Exercise 10: Directed Expander Decompositions & High-Congestion Routings
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that any directed graph can be partitioned into expanders with few crossing edges.
- **Audit Criteria**: Cheeger inequality on directed Eulerian graphs analyzed.
- **Statement**:
  Expander decompositions are the central combinatorial tool in modern almost-linear flow algorithms. Let $G = (V, E)$ be a directed Eulerian graph (every node satisfies $\text{deg}^{\text{in}}(v) = \text{deg}^{\text{out}}(v) = d(v)$).
  1. **(a)** For $S \subset V$ with $0 < \text{vol}(S) \le \frac{1}{2} \text{vol}(V)$, define the directed conductance $\Phi(S) = \frac{|\delta^+(S)|}{\text{vol}(S)}$, where $\text{vol}(S) = \sum_{v \in S} d(v)$. State the directed Cheeger inequality (Chung 2005) relating $\Phi(G) = \min_S \Phi(S)$ to the spectral gap $\lambda_2$ of the normalized directed Laplacian $\mathcal{L} = I - \frac{P + P^*}{2}$.
  2. **(b)** Formulate the $(\phi, \epsilon)$-expander decomposition problem: partition $V$ into disjoint subsets $V_1, \dots, V_k$ such that each induced subgraph $G[V_i]$ has conductance $\Phi(G[V_i]) \ge \phi$, and the number of inter-cluster edges $\sum_{i \ne j} |E(V_i, V_j)| \le \epsilon m$.
  3. **(c)** Describe the recursive cutting algorithm: repeatedly find a cut $S$ with $\Phi(S) < \phi$ using directed sweep cuts and remove $\delta^+(S) \cup \delta^-(S)$. Prove that setting $\phi = O(\epsilon / \log n)$ ensures that the total number of removed edges does not exceed $\epsilon m$.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
Charge the removed cut edges $\delta^+(S)$ to the volume of the smaller side $\min(\text{vol}(S), \text{vol}(V \setminus S))$. Each edge in the smaller side has its cluster volume halved in subsequent recursive calls. Since the volume can be halved at most $\log_2(2m) = O(\log n)$ times, each edge is charged at most $O(\phi \log n)$ times. Setting $\phi = \epsilon / (c \log n)$ bounds total edge removals by $\epsilon m$.
</details>

---

### Exercise 11: Unit-Capacity Maximum Flow in m^{4/3+o(1)} via Madry's IPM
- **Difficulty**: `Level 4`
- **Problem Focus**: Trace Madry's (FOCS 2013 / STOC 2016) non-Euclidean interior point method using l_p-norm barriers.
- **Audit Criteria**: Dual Dikin ellipsoid containment and Hessian geometry analyzed.
- **Statement**:
  Classical interior point methods using logarithmic barriers require $\Omega(\sqrt{m})$ iterations because their local Euclidean metric ($\ell_2$-Hessian) poorly captures the $\ell_\infty$ capacity constraints $f_e \le 1$.
  1. **(a)** Madry (2013, 2016) replaces the $\ell_2$ barrier metric with an $\ell_p$-norm electrical flow objective:
     $$\min_{f: B f = b} \sum_{e \in E} r_e |f_e|^p$$
     for $p \approx \log m$. Derive the Karush-Kuhn-Tucker (KKT) optimality conditions for this $\ell_p$-flow problem and show that the branch currents satisfy $f_e = \text{sgn}((B^T \phi)_e) \left( \frac{|(B^T \phi)_e|}{p r_e} \right)^{\frac{1}{p-1}}$.
  2. **(b)** Define the Dikin ellipsoid $\mathcal{E}_x = \{y \in \mathbb{R}^m : (y - x)^T \nabla^2 \Phi(x) (y - x) \le 1\}$. Explain why the $\ell_p$-norm barrier allows step sizes $\delta$ that scale as $m^{1/p}$ rather than $\sqrt{m}$, reducing the required number of IPM iterations from $O(\sqrt{m})$ to $\tilde{O}(m^{1/3})$ or $\tilde{O}(m^{3/7})$ on unit-capacity networks.
  3. **(c)** Describe the Iteratively Reweighted Least Squares (IRLS) procedure: how an $\ell_p$ electrical flow is computed by repeatedly solving standard $\ell_2$ Laplacian systems with dynamically updated edge weights $\tilde{r}_e = r_e |f_e|^{p-2}$.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
For part (a), the Lagrangian is $\mathcal{L}(f, \phi) = \sum_e r_e |f_e|^p - \phi^T (B f - b)$. Stationarity $\nabla_f \mathcal{L} = 0$ gives $p r_e |f_e|^{p-1} \text{sgn}(f_e) = (B^T \phi)_e$. Solving for $f_e$ yields the non-linear Ohm's law. In IRLS, setting $\tilde{r}_e = r_e |f_e|^{p-2}$ makes the equation linear: $p \tilde{r}_e f_e = (B^T \phi)_e$, which is a standard resistor network equation solvable by Laplacian linear solvers.
</details>

---

### Exercise 12: Conjugate Gradient & Preconditioned Lanczos for Flow Systems
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that preconditioning with a (1+epsilon)-spectral sparsifier reduces CG iterations to O(log(1/epsilon)).
- **Audit Criteria**: Condition number kappa(B^{-1} A) <= 1 + 2 epsilon bound verified.
- **Statement**:
  The Preconditioned Conjugate Gradient (PCG) method solves symmetric positive definite (or Laplacian) systems $L \phi = b$ using a symmetric preconditioner $M \approx L$.
  1. **(a)** Let $\kappa = \kappa(M^{-1} L) = \frac{\lambda_{\max}(M^{-1} L)}{\lambda_{\min}(M^{-1} L)}$ be the generalized condition number. Prove that the energy-norm error at iteration $k$ satisfies:
     $$\|\phi^{(k)} - \phi^*\|_L \le 2 \left( \frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1} \right)^k \|\phi^{(0)} - \phi^*\|_L$$
     using Chebyshev polynomials $T_k(x)$ on the spectrum of $M^{-1} L$.
  2. **(b)** Suppose $M$ is a $(1+\epsilon)$-spectral sparsifier of $L$, satisfying $(1 - \epsilon) M \preceq L \preceq (1 + \epsilon) M$ for $\epsilon \in (0, 1/2)$. Prove that:
     $$\kappa(M^{-1} L) \le \frac{1 + \epsilon}{1 - \epsilon} \le 1 + 4\epsilon$$
     and deduce that the number of PCG iterations to reduce error by factor $\delta$ is $O(\sqrt{\epsilon} \ln(1/\delta)) = O(\ln(1/\delta))$ when $\epsilon$ is constant.
  3. **(c)** For the complete graph $K_4$ with unit conductances ($L = 4 I - J$), let $M$ be the Laplacian of a spanning tree $T$ plus one edge. Compute the generalized eigenvalues of $M^{-1} L$ and evaluate the convergence factor $\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}$.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
The two-sided Loewner order $(1-\epsilon) M \preceq L \preceq (1+\epsilon) M$ implies $(1-\epsilon) x^T M x \le x^T L x \le (1+\epsilon) x^T M x$ for all $x \in \mathbf{1}^\perp$. Substituting $x = M^{-1/2} y$ shows that all eigenvalues of $M^{-1/2} L M^{-1/2}$ lie in $[1 - \epsilon, 1 + \epsilon]$, so $\kappa \le \frac{1+\epsilon}{1-\epsilon}$. For $\epsilon \le 1/2$, $\frac{1+\epsilon}{1-\epsilon} = 1 + \frac{2\epsilon}{1-\epsilon} \le 1 + 4\epsilon$.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: Deterministic Almost-Linear Time Maximum Flow
- **Difficulty**: `Level 5`
- **Problem Focus**: Evaluate the open problem: does there exist a DETERMINISTIC m^{1+o(1)} max-flow algorithm?
- **Audit Criteria**: Randomized expander maintenance vs. deterministic derandomization analyzed.
- **Statement**:
  The landmark $m^{1+o(1)}$ min-cost flow result of Chen et al. (FOCS 2022) is fundamentally randomized: it assumes an **oblivious adversary** that cannot observe the algorithm's coin tosses or internal routing decisions.
  1. **(a)** Explain precisely how the oblivious adversary assumption is used in dynamic expander pruning and low-stretch tree embeddings. What goes wrong when an adaptive adversary chooses edge deletions based on previous algorithmic responses?
  2. **(b)** Review the deterministic expander maintenance algorithms of Chuzhoy-Gao (STOC 2020) and Saranurak-Wang (FOCS 2019). Contrast their amortized update time bounds and approximation guarantees with randomized cut-matching games.
  3. **(c)** State the current scientific status of achieving a fully **deterministic** $m^{1+o(1)}$ maximum flow algorithm. Formulate the technical bottlenecks: derandomizing tree embeddings vs. deterministic dynamic directed Laplacian solvers.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
In randomized expander pruning, random walks or random cuts guarantee with high probability that small cuts are found without traversing the entire cluster. An adaptive adversary can repeatedly query edges along the random routing paths, forcing the data structure into worst-case configurations. Deterministic expander maintenance currently requires $m^{o(1)}$ overhead per operation only for unweighted undirected graphs; extending this deterministically to directed graphs with continuously changing resistances remains an open research frontier.
</details>

---

### Exercise 14: Dynamic All-Pairs Shortest Paths in Subquadratic Time
- **Difficulty**: `Level 5`
- **Problem Focus**: Analyze the fine-grained hardness barrier: can decremental APSP achieve O(n^{2 - epsilon}) total update time?
- **Audit Criteria**: SETH and Boolean Matrix Multiplication hardness connections verified.
- **Statement**:
  In dynamic network flows and routing, maintaining shortest paths under decremental updates (edge deletions) is a crucial subroutine.
  1. **(a)** Formulate the fine-grained hardness reduction from Boolean Matrix Multiplication (BMM) to dynamic reachability: show that an algorithm maintaining dynamic transitive closure with $O(n^{2 - \epsilon})$ total update time would yield a truly subcubic $O(n^{3 - \epsilon/2})$ algorithm for combinatorial BMM.
  2. **(b)** Formulate the Online Matrix-Vector Multiplication ($\text{OMv}$) conjecture (Henzinger et al., STOC 2015). Prove that under $\text{OMv}$, maintaining single-pair reachability or shortest paths in a directed graph requires $\Omega(n^{1 - o(1)})$ amortized time per operation.
  3. **(c)** Audit the known upper bounds: contrast the $O(n^2)$ decremental APSP algorithm for unweighted directed graphs (Demetrescu-Italiano 2004) with the fine-grained barrier, and characterize why breaking the $n^2$ barrier for directed decremental APSP requires refuting major fine-grained conjectures.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
Given Boolean matrices $A, B \in \{0, 1\}^{n \times n}$, construct a 3-layer graph with vertices $U, V, W$ where edges $(u_i, v_k)$ exist iff $A_{ik} = 1$ and $(v_k, w_j)$ exist iff $B_{kj} = 1$. Querying reachability between $u_i$ and $w_j$ determines the $(i, j)$ entry of $A B$. In the online vector version ($\text{OMv}$), vectors arrive one by one; each vector query corresponds to inserting and deleting star edges from an auxiliary source.
</details>

---

### Exercise 15: Quantum Speedups for Maximum Flow & Interior Point Methods
- **Difficulty**: `Level 5`
- **Problem Focus**: Examine quantum algorithms for LP solving (Brandao et al.) and their limits on sparse graph flows.
- **Audit Criteria**: Grover search lower bounds for st-connectivity analyzed.
- **Statement**:
  Quantum algorithms have shown polynomial and exponential speedups for certain linear-algebraic and optimization problems, notably via quantum interior point methods (van Apeldoorn et al., FOCS 2020) and quantum Gibbs sampling (Brandão et al. 2017).
  1. **(a)** State the quantum LP solving runtime bounds of van Apeldoorn et al. in terms of constraint matrix dimensions $n, m$ and condition number $\kappa$. Explain why the output is a quantum state $|\phi\rangle$ representing the potentials/flows rather than a classical vector in memory.
  2. **(b)** Prove using the polynomial method or adversary method that deciding $s$-$t$ connectivity in an undirected graph requires $\Omega(n)$ quantum queries in the adjacency matrix model and $\Omega(\sqrt{n m})$ queries in the adjacency list model via reduction from Grover search.
  3. **(c)** Analyze the implications of this query lower bound for maximum flow: explain why quantum computing cannot achieve more than a constant or polylogarithmic speedup over Chen et al.'s classical $m^{1+o(1)}$ flow algorithm on sparse graphs ($m = O(n)$), and assess where quantum algorithmic advantages actually lie in continuous optimization.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
In sparse graphs where $m = \Theta(n)$, Chen et al.'s classical algorithm solves max flow in $O(n^{1 + o(1)})$ time. Since deciding basic $s$-$t$ reachability already requires $\Omega(\sqrt{n \cdot n}) = \Omega(n)$ quantum queries, quantum algorithms cannot achieve a super-linear speedup (e.g. $O(\sqrt{n})$) for classical graph flow problems. Quantum speedups are significant primarily for dense graphs ($m = \Theta(n^2)$) or high-dimensional SDPs with special oracle access.
</details>

---
