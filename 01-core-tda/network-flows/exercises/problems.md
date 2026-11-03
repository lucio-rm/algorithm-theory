# Network Flows — Exercise Set (`problems.md`)

**Module**: `01.06` — Network Flows  
**Scale**: Internal 6-tier pedagogical scale (`Level 0`, `Level 1`, `Level 2`, `Level 4`, `Level 5`). Exactly 15 exercises.  
**Distribution**: Level 0 (1), Level 1 (1), Level 2 (5), Level 4 (5), Level 5 (3). Total = 15 exercises.  
**Instructions**: Attempt each problem in your physical notebook before revealing the progressive `<details>` hints or consulting [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces

### Exercise 1: Residual Network Construction & Min-Cut Extraction
- **Difficulty**: `Level 0`
- **Learning Objectives**: Construct residual networks $G_f$, identify augmenting paths, compute bottleneck capacities, update forward and backward residual arcs, and extract the minimum $s$-$t$ cut $(S, T)$ via reachability in $G_f$.
- **Statement**:
  Consider the flow network $\mathcal{N} = (G, c, s, t)$ with vertices $V = \{s, a, b, c, d, t\}$ and directed capacities:
  $$c(s, a) = 10, \quad c(s, b) = 10, \quad c(a, b) = 2, \quad c(a, c) = 4, \quad c(a, d) = 8$$
  $$c(b, d) = 9, \quad c(c, t) = 10, \quad c(d, c) = 6, \quad c(d, t) = 10$$
  1. Suppose an initial flow routes 4 units along $s \to a \to c \to t$ and 6 units along $s \to b \to d \to t$. Draw the residual network $G_f$, listing the exact residual capacities of all forward and backward arcs.
  2. Find an augmenting path in $G_f$ using the shortest-path rule (BFS, Edmonds-Karp). State the path, its bottleneck residual capacity $\Delta$, and augment the flow.
  3. Continue augmenting until no $s$-$t$ path exists in $G_f$. State the final maximum flow value $|f^*|$.
  4. Find the set of vertices $S \subseteq V$ reachable from $s$ in $G_{f^*}$. Verify that the cut capacity $c(S, V \setminus S)$ equals $|f^*|$, confirming the Max-Flow Min-Cut Theorem.

<details>
<summary><strong>Hint 1</strong></summary>
In $G_f$, for every arc $e = (u, v)$ with flow $f(e)$ and capacity $c(e)$, the forward arc has residual capacity $c_f(u, v) = c(e) - f(e)$, and the backward arc has residual capacity $c_f(v, u) = f(e)$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
The min-cut source set $S$ consists of all vertices reachable from $s$ via arcs with strictly positive residual capacity in $G_{f^*}$.
</details>

---

## Level 1 — Standard Baseline Implementation & Sensitivity

### Exercise 2: Bounded-Degree Bipartite Allocation & Sensitivity Updates
- **Difficulty**: `Level 1`
- **Learning Objectives**: Formulate degree-constrained bipartite matching as a maximum flow problem and implement $O(V + E)$ sensitivity updates when edge capacities change.
- **Statement**:
  A municipal health authority must assign $n$ doctors to $m$ clinics. Each doctor $i$ can work at most $d_i \in \mathbb{Z}^+$ shifts per week. Each clinic $j$ requires at least $L_j$ and at most $U_j$ shifts per week. Doctor $i$ is qualified to serve at clinic $j$ if $(i, j) \in E_{\text{qual}}$.
  1. Formulate this assignment problem as a maximum flow network $\mathcal{N} = (G', c, s, t)$. Specify all vertices, directed edges, and capacities.
  2. Prove that an integer maximum flow in $\mathcal{N}$ corresponds to an optimal feasible schedule.
  3. **Sensitivity Analysis**: Suppose an optimal flow $f^*$ has been computed. A single edge capacity $c(e)$ is increased by 1 unit ($c'(e) = c(e) + 1$). Show how to compute the new maximum flow in $O(V + E)$ time without recomputing from scratch.
  4. Now suppose $c(e)$ is decreased by 1 unit ($c'(e) = c(e) - 1$) on an edge where $f^*(e) = c(e)$. Describe how to restore feasibility and compute the new maximum flow in $O(V + E)$ time.

<details>
<summary><strong>Hint 1</strong></summary>
Create edges $s \to i$ with capacity $d_i$, edges $i \to j$ with capacity 1 for qualified pairs, and edges $j \to t$ with capacity $U_j$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
If capacity increases on $e = (u, v)$, check if there is an augmenting path in $G_f \cup \{(u, v)\}$ using BFS. If capacity decreases on a saturated edge, push 1 unit back along a $v$-$u$ path or reduce flow along paths to $s$ and $t$.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving

### Exercise 3: Edge-Disjoint Paths in Directed Graphs & Menger's Theorem
- **Difficulty**: `Level 2`
- **Learning Objectives**: Apply flow networks to compute maximum collections of edge-disjoint paths and deduce Menger's Theorem.
- **Statement**:
  Given a directed graph $G = (V, E)$ and two vertices $s, t \in V$:
  1. Show how to compute the maximum number of edge-disjoint directed paths from $s$ to $t$ using maximum flow.
  2. What edge capacities are assigned, and which flow algorithm yields the most efficient running time?
  3. Prove **Menger's Theorem (Edge Version)**: the maximum number of pairwise edge-disjoint $s$-$t$ paths equals the minimum number of edges whose removal disconnects all directed paths from $s$ to $t$.
  4. Give an algorithm to output the explicit edge-disjoint paths from the final flow.

<details>
<summary><strong>Hint 1</strong></summary>
Assign capacity $c(e) = 1$ to every edge in $E$. By the Integrality Theorem, the maximum flow value is an integer $k$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Decompose the unit flow into paths using flow decomposition: repeatedly trace an $s$-$t$ path using edges with $f(e) = 1$ and subtract 1 unit.
</details>

---

### Exercise 4: Vertex-Disjoint Paths via Vertex Splitting
- **Difficulty**: `Level 2`
- **Learning Objectives**: Master the vertex-splitting transformation to enforce vertex capacities and find internally vertex-disjoint paths.
- **Statement**:
  Let $G = (V, E)$ be a directed graph. Two directed $s$-$t$ paths are **internally vertex-disjoint** if they share no vertices other than $s$ and $t$.
  1. Describe the **vertex-splitting transformation**: for each vertex $v \in V \setminus \{s, t\}$, replace $v$ with two vertices $v_{\text{in}}$ and $v_{\text{out}}$ connected by an arc $(v_{\text{in}}, v_{\text{out}})$.
  2. What capacities are placed on internal arcs $(v_{\text{in}}, v_{\text{out}})$ and on original edges $(u_{\text{out}}, v_{\text{in}})$?
  3. Prove that the maximum flow in the transformed network equals the maximum number of internally vertex-disjoint $s$-$t$ paths in $G$.
  4. Prove **Menger's Theorem (Vertex Version)** as a direct corollary of the Max-Flow Min-Cut Theorem on the transformed graph.

<details>
<summary><strong>Hint 1</strong></summary>
Setting capacity $c(v_{\text{in}}, v_{\text{out}}) = 1$ guarantees that at most 1 unit of flow can pass through vertex $v$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Original edges $(u, v)$ become directed arcs from $u_{\text{out}}$ to $v_{\text{in}}$ with capacity $\infty$ (or 1).
</details>

---

### Exercise 5: Multi-Source Multi-Sink Supply-Demand Feasibility
- **Difficulty**: `Level 2`
- **Learning Objectives**: Handle multiple sources and sinks with designated supply and demand quantities using super-source and super-sink gadgets.
- **Statement**:
  Let $G = (V, E)$ have capacities $c: E \to \mathbb{R}^+$. A subset of vertices $S \subset V$ are sources with supplies $s(u) > 0$ for $u \in S$. A disjoint subset $T \subset V$ are sinks with demands $d(v) > 0$ for $v \in T$. Conservation must hold at all intermediate nodes $V \setminus (S \cup T)$. Total supply equals total demand: $\sum_{u \in S} s(u) = \sum_{v \in T} d(v) = D$.
  1. Construct a single-source single-sink network $\mathcal{N}^* = (G^*, c^*, s^*, t^*)$ equivalent to the multi-source multi-sink problem.
  2. Prove that all demands can be satisfied if and only if the maximum flow in $\mathcal{N}^*$ has value exactly $D$.
  3. State the generalized cut condition: prove that a feasible routing exists if and only if for every subset $A \subseteq V$, the capacity of edges exiting $A$ is at least the net demand of $A$:
     $$c(A, V \setminus A) \ge \sum_{v \in A \cap T} d(v) - \sum_{u \in A \cap S} s(u)$$

<details>
<summary><strong>Hint 1</strong></summary>
Add a super-source $s^*$ with edges $(s^*, u)$ of capacity $s(u)$, and a super-sink $t^*$ with edges $(v, t^*)$ of capacity $d(v)$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Apply the Max-Flow Min-Cut Theorem to $(S^*, T^*)$ where $S^* = \{s^*\} \cup A$.
</details>

---

### Exercise 6: Pathological Ford-Fulkerson: Exponential Augmentations & Irrational Divergence
- **Difficulty**: `Level 2`
- **Learning Objectives**: Understand the failure modes of generic Ford-Fulkerson when augmenting paths are chosen poorly or capacities are irrational.
- **Statement**:
  1. **Exponential Augmentations**: Construct an unscaled network with 4 vertices $\{s, u, v, t\}$ and integer capacity $M = 10^6$ on $(s, u), (s, v), (u, t), (v, t)$ and capacity $1$ on $(u, v)$. Show that generic Ford-Fulkerson can alternate augmentations through $(u, v)$, taking $2M$ augmentations.
  2. **Zwick's Irrational Divergence**: Let $r = \frac{\sqrt{5} - 1}{2} \approx 0.618$ (the golden ratio conjugate, satisfying $r^2 = 1 - r$). Consider a 6-vertex network with irrational capacities $1, r, r^2$.
     Describe why choosing a specific infinite sequence of augmenting paths causes the flow value to converge to $1 + \sum_{k=1}^\infty r^k < 4$, while the true maximum flow is $M > 100$.
  3. Explain why Edmonds-Karp (BFS) and Dinic's algorithm are completely immune to both pathological behaviors.

<details>
<summary><strong>Hint 1</strong></summary>
In the 4-vertex network, the alternating augmenting paths are $s \to u \to v \to t$ (bottleneck 1) and $s \to v \to u \to t$ (bottleneck 1, using residual backward edge $(v, u)$).
</details>

<details>
<summary><strong>Hint 2</strong></summary>
In Zwick's network, the residual capacities of critical edges form geometric sequences $r^k$ that shrink rapidly, causing the algorithm to loop infinitely without terminating or reaching the maximum flow.
</details>

---

### Exercise 7: Municipal Committee Selection with Political and Demographic Quotas
- **Difficulty**: `Level 2`
- **Learning Objectives**: Model multiple simultaneous overlapping constraints (demographic, political, and institutional) via multi-layer flow networks.
- **Statement**:
  A city council must form a charter reform committee of $k$ citizens chosen from a pool of $n$ applicants. Each applicant $i$ has:
  - An affiliation with one political party $P_a \in \{P_1, \dots, P_p\}$.
  - A residence in one municipal district $D_b \in \{D_1, \dots, D_d\}$.
  - An area of expertise $E_c \in \{E_1, \dots, E_e\}$.
  The committee must satisfy simultaneously:
  - At most $u_a$ members from political party $P_a$.
  - At least $l_b$ and at most $r_b$ members from district $D_b$.
  - At least $m_c$ members with expertise $E_c$.
  1. Formulate this selection problem as a flow network with lower and upper bounds or as a circulation with demands.
  2. Detail all vertex layers, directed arcs, and capacity bounds.
  3. Explain how to extract the chosen committee from the resulting integral flow.

<details>
<summary><strong>Hint 1</strong></summary>
Construct a layered network: Source $\to$ Parties $\to$ Applicants $\to$ Districts $\to$ Expertise $\to$ Sink.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Each applicant is represented by an internal vertex with capacity 1 to ensure an applicant is chosen at most once.
</details>

---

## Level 4 — Rigorous Mathematical Proofs, Hardness & Invariants

### Exercise 8: Circulations with Demands and Lower Bounds (Hoffman's Condition)
- **Difficulty**: `Level 4`
- **Learning Objectives**: Formulate and prove the circulation feasibility conditions with lower bounds $\ell(e) \le f(e) \le c(e)$ and demands $d(v)$, establishing Hoffman's Circulation Theorem.
- **Statement**:
  Let $G = (V, E)$ be a directed graph where each arc $e$ has lower bound $\ell(e) \ge 0$ and capacity $c(e) \ge \ell(e)$. Each vertex $v$ has demand $d(v) \in \mathbb{R}$ such that $\sum_{v \in V} d(v) = 0$.
  A valid circulation satisfies:
  $$\ell(e) \le f(e) \le c(e) \quad \forall e \in E$$
  $$\sum_{e \in \delta^+(v)} f(e) - \sum_{e \in \delta^-(v)} f(e) = -d(v) \quad \forall v \in V$$
  1. Transform this problem into a standard maximum flow problem without lower bounds by defining an offset flow $f_0(e) = \ell(e)$ and modified demands $d'(v) = d(v) + \ell^{\text{in}}(v) - \ell^{\text{out}}(v)$.
  2. Construct the single-source single-sink network $\mathcal{N}^* = (G^*, c^*, s^*, t^*)$.
  3. Prove **Hoffman's Circulation Theorem**: a feasible circulation exists if and only if for every subset of vertices $S \subseteq V$:
     $$\sum_{e \in \delta^-(S)} c(e) \ge \sum_{e \in \delta^+(S)} \ell(e) + \sum_{v \in S} d(v)$$
  4. Apply this theorem to an airline fleet scheduling problem where flights have minimum pilot requirements and time-window connection bounds.

<details>
<summary><strong>Hint 1</strong></summary>
Let $f'(e) = f(e) - \ell(e)$. Then $0 \le f'(e) \le c(e) - \ell(e)$. The divergence constraint on $f'$ incorporates the net lower-bound imbalance at each vertex.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
A circulation is feasible iff the maximum flow in $\mathcal{N}^*$ saturates all edges leaving $s^*$. Apply the Max-Flow Min-Cut Theorem to $\mathcal{N}^*$.
</details>

---

### Exercise 9: Constructive Proof of König's Theorem & Exact Bipartite Vertex Cover
- **Difficulty**: `Level 4`
- **Learning Objectives**: Derive König's Duality Theorem ($|M^*| = |\text{VC}^*|$) constructively via the minimum cut in the flow network, and extend to weighted bipartite vertex cover.
- **Statement**:
  Let $G = (L \cup R, E)$ be an undirected bipartite graph.
  1. Let $\mathcal{N} = (V', E', s, t)$ be the standard unit flow network: $s \to L$ (cap 1), $L \to R$ (cap $\infty$), $R \to t$ (cap 1). Let $(S, T)$ be a minimum $s$-$t$ cut in $\mathcal{N}$.
     Define $L_S = L \cap S$, $L_T = L \cap T$, $R_S = R \cap S$, $R_T = R \cap T$.
  2. Prove that the cut capacity is $c(S, T) = |L_T| + |R_S|$.
  3. Prove that $C^* = L_T \cup R_S$ is a valid vertex cover of $G$.
  4. Use the Max-Flow Min-Cut and Integrality Theorems to prove **König's Theorem**: the maximum cardinality of a matching in $G$ equals the minimum cardinality of a vertex cover in $G$.
  5. Extend the construction to find the minimum-weight vertex cover on a bipartite graph with arbitrary positive vertex weights $w: V \to \mathbb{R}^+$.

<details>
<summary><strong>Hint 1</strong></summary>
Because $(S, T)$ is a minimum cut, no edge can go from $L_S$ to $R_T$ with capacity $\infty$. What does this imply about edges between $L$ and $R$?
</details>

<details>
<summary><strong>Hint 2</strong></summary>
For weighted vertex cover, assign capacities $c(s, u) = w(u)$ for $u \in L$ and $c(v, t) = w(v)$ for $v \in R$.
</details>

---

### Exercise 10: Project Selection (Maximum Weight Closure) via Min-Cut Duality
- **Difficulty**: `Level 4`
- **Learning Objectives**: Formulate the Maximum Weight Closure problem on DAGs as a minimum $s$-$t$ cut problem and prove exactness.
- **Statement**:
  In the Project Selection problem, we are given a set of projects $P$. Each project $i \in P$ has a profit $p_i \in \mathbb{R}$ (positive if lucrative, negative if costly). Dependencies are given by directed arcs: $(i, j) \in E_{\text{dep}}$ means project $i$ cannot be undertaken unless project $j$ is also undertaken. A feasible set of projects is a **closure**: if $i \in A$ and $(i, j) \in E_{\text{dep}}$, then $j \in A$. We seek a closure $A \subseteq P$ maximizing total profit $\sum_{i \in A} p_i$.
  1. Construct flow network $\mathcal{N}$:
     - For each project $i$ with $p_i > 0$, add arc $(s, i)$ with capacity $p_i$.
     - For each project $j$ with $p_j < 0$, add arc $(j, t)$ with capacity $-p_j$.
     - For each dependency $(i, j) \in E_{\text{dep}}$, add arc $(i, j)$ with capacity $\infty$.
  2. Let $(S, T)$ be any $s$-$t$ cut with finite capacity. Prove that $A = S \setminus \{s\}$ is a valid closure of $P$.
  3. Prove that $c(S, T) = \sum_{i: p_i > 0} p_i - \sum_{i \in A} p_i$.
  4. Conclude that minimizing cut capacity $c(S, T)$ is mathematically equivalent to maximizing net profit $\sum_{i \in A} p_i$.

<details>
<summary><strong>Hint 1</strong></summary>
If $A$ were not a closure, there would exist $i \in A$ and $j \notin A$ with $(i, j) \in E_{\text{dep}}$. What would be the capacity of the cut $(S, T)$?
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Partition the cut arcs into those from $s$ to $T \cap P^+$ and those from $S \cap P^-$ to $t$.
</details>

---

### Exercise 11: Baseball Elimination and Certificate of Elimination
- **Difficulty**: `Level 4`
- **Learning Objectives**: Model multi-team elimination via max-flow and extract a mathematical certificate of elimination $R \subseteq \text{Teams}$ proving impossibility.
- **Statement**:
  At a late point in a sports season, $n$ teams compete for first place. Team $i$ currently has $w_i$ wins and $g_i$ games remaining. Teams $i$ and $j$ still have $g_{ij}$ games to play against each other.
  We want to determine whether team $z$ is mathematically eliminated from finishing in first place (even with ties).
  1. Clearly, if $w_z + g_z < w_i$ for some team $i$, team $z$ is trivially eliminated. Assume $w_z + g_z \ge w_i$ for all $i$.
  2. Construct a flow network $\mathcal{N}_z$:
     - Source $s$, game nodes $\{i, j\}$ for all $i, j \neq z$, team nodes $i$ for all $i \neq z$, sink $t$.
     - Capacities: $c(s, $\{i, j\}) = g_{ij}$, $c(\{i, j\}, i) = \infty$, $c(\{i, j\}, j) = \infty$, $c(i, t) = w_z + g_z - w_i$.
  3. Prove that team $z$ is NOT mathematically eliminated if and only if the maximum flow in $\mathcal{N}_z$ saturates all edges exiting $s$: $|f^*| = \sum_{i < j, i,j \neq z} g_{ij}$.
  4. If $|f^*| < \sum g_{ij}$, let $(S, T)$ be a minimum cut. Let $R = S \cap \text{Teams}$.
     Prove that $R$ is a **Certificate of Elimination**: show that the average number of wins that teams in $R$ must achieve exceeds $w_z + g_z$.

<details>
<summary><strong>Hint 1</strong></summary>
In any scenario, the total games played among teams in $R$ must produce at least $\sum_{i \in R} w_i + \sum_{i, j \in R, i < j} g_{ij}$ wins.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
If $|R|$ teams share these wins, by the Pigeonhole Principle at least one team in $R$ must achieve at least the average number of wins.
</details>

---

### Exercise 12: Minimum Path Cover in a DAG & Dilworth's Theorem
- **Difficulty**: `Level 4`
- **Learning Objectives**: Convert minimum path cover problems on directed acyclic graphs into bipartite matching and prove Dilworth's Theorem.
- **Statement**:
  Let $G = (V, E)$ be a directed acyclic graph (DAG). A **path cover** is a set of directed paths in $G$ such that every vertex $v \in V$ belongs to at least one path. If the paths are pairwise vertex-disjoint, it is a **disjoint path cover**.
  1. Construct a bipartite graph $H = (V_{\text{out}} \cup V_{\text{in}}, E_H)$ where for each $v \in V$ we have $v_{\text{out}} \in V_{\text{out}}$ and $v_{\text{in}} \in V_{\text{in}}$, and for each $(u, v) \in E$ we add edge $(u_{\text{out}}, v_{\text{in}})$.
  2. Prove that if $H$ has a matching of size $k$, then $G$ has a disjoint path cover consisting of exactly $|V| - k$ paths.
  3. Deduce that the minimum size of a disjoint path cover equals $|V| - |M^*|$, where $M^*$ is the maximum matching in $H$.
  4. Use this reduction to prove **Dilworth's Theorem**: in any finite partially ordered set (poset), the length of the smallest chain cover equals the size of the largest antichain.

<details>
<summary><strong>Hint 1</strong></summary>
Each matched edge $(u_{\text{out}}, v_{\text{in}})$ corresponds to concatenating vertex $u$ and vertex $v$ along a path, reducing the number of paths by 1.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
An antichain in a poset is a set of elements with no directed path between any pair. Apply König's theorem to the transitive closure of $G$.
</details>

---

## Level 5 — Research Frontier Challenge / State-of-the-Art / Open Barriers

### Exercise 13: Minimum-Cost Flow Duality, Johnson Potentials & Negative-Cycle Canceling
- **Difficulty**: `Level 5`
- **Learning Objectives**: Master min-cost flow duality, node potentials $p(v)$, reduced costs $c_p(e) = c(e) + p(u) - p(v)$, Klein's cycle-canceling algorithm, and the successive shortest path algorithm.
- **Statement**:
  In the Minimum-Cost Flow problem, each arc $e$ has capacity $u(e) \ge 0$ and cost $c(e) \in \mathbb{R}$. We seek a flow $f$ of value $v$ minimizing $\sum_{e \in E} c(e) f(e)$.
  1. Prove **Klein's Cycle Canceling Theorem (1967)**: a feasible flow $f$ is of minimum cost if and only if the residual graph $G_f$ contains no directed cycle with strictly negative total cost.
  2. Define **reduced cost** $c_p(u, v) = c(u, v) + p(u) - p(v)$ for a node potential function $p: V \to \mathbb{R}$.
     Prove that for any cycle $C$, $\sum_{e \in C} c_p(e) = \sum_{e \in C} c(e)$.
  3. Prove the **Complementary Slackness Condition for Min-Cost Flow**: flow $f$ is optimal if and only if there exist potentials $p$ such that $c_p(u, v) \ge 0$ for all $(u, v) \in E(G_f)$.
  4. Detail the **Successive Shortest Path Algorithm**: show how Dijkstra's algorithm with Johnson reduced costs computes min-cost flow in $O(v \cdot (m + n \log n))$ time.

<details>
<summary><strong>Hint 1</strong></summary>
If $G_f$ has a negative cycle $\Gamma$, augmenting $\epsilon$ flow along $\Gamma$ preserves flow conservation at all vertices while strictly reducing total cost by $\epsilon \cdot c(\Gamma)$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Potentials $p(v)$ are updated using shortest-path distances $d(s, v)$ in the residual network with reduced costs.
</details>

---

### Exercise 14: Dynamic Flows Over Time: Time-Expanded Networks vs. Temporally Repeated Flows
- **Difficulty**: `Level 5`
- **Learning Objectives**: Master Ford and Fulkerson's 1958 theory of dynamic flows over time, contrasting time-expanded networks with stationary temporally repeated flows.
- **Statement**:
  In a dynamic network, each arc $e = (u, v)$ has capacity $c(e)$ and transit time $\tau(e) \in \mathbb{Z}^+$. Flow departed from $u$ at time $\theta$ arrives at $v$ at time $\theta + \tau(e)$. We are given a time horizon $T \in \mathbb{Z}^+$.
  1. Construct the **Time-Expanded Network** $G_T = (V_T, E_T)$ where $V_T = \{ v(t) : v \in V, t \in \{0, 1, \dots, T\} \}$. Show that $|V_T| = O(n T)$ and $|E_T| = O(m T)$.
  2. Prove that an exact dynamic maximum flow over horizon $T$ can be solved as a static maximum flow in $G_T$.
  3. Explain why the time-expanded approach is pseudo-polynomial when $T$ is encoded in binary.
  4. Prove **Ford & Fulkerson's Temporally Repeated Flow Theorem (1958)**: a maximum dynamic flow over horizon $T$ can be computed in strongly polynomial time by solving a single *static minimum-cost flow* problem on $G$ with arc costs equal to transit times $\tau(e)$ and cost bound $T$.

<details>
<summary><strong>Hint 1</strong></summary>
In $G_T$, include holdover arcs $(v(t), v(t+1))$ of capacity $\infty$ to represent storage at vertices.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Each static path $P$ from $s$ to $t$ with transit time $\tau(P) \le T$ can be used to send flow continuously starting at time 0 until time $T - \tau(P)$, producing $(T - \tau(P)) \cdot f(P)$ total delivered flow.
</details>

---

### Exercise 15: Maximum Density Subgraph via Parametric Min-Cut
- **Difficulty**: `Level 5`
- **Learning Objectives**: Solve the Maximum Density Subgraph problem in exact polynomial time using Goldberg's parametric minimum cut binary search.
- **Statement**:
  Let $G = (V, E)$ be an undirected graph with $n$ vertices and $m$ edges. The **density** of a subset $S \subseteq V$ is $d(S) = \frac{|E(S)|}{|S|}$, where $E(S)$ is the set of edges with both endpoints in $S$. We seek $S \subseteq V$ maximizing $d(S)$.
  1. Show that $d(S) \ge \alpha \iff 2 |E(S)| - 2 \alpha |S| \ge 0$.
  2. Using $\sum_{v \in S} \deg(v) = 2 |E(S)| + |E(S, V \setminus S)|$, show that:
     $$2 |E(S)| - 2 \alpha |S| \ge 0 \iff \sum_{v \in S} (2\alpha + \deg(v)) - |E(S, V \setminus S)| \le 2m$$
  3. Construct a directed flow network $\mathcal{N}(\alpha) = (V \cup \{s, t\}, E', c)$ with parameter $\alpha > 0$:
     - $c(s, v) = m$ for all $v \in V$.
     - $c(v, t) = m + 2\alpha - \deg(v)$ for all $v \in V$.
     - $c(u, v) = c(v, u) = 1$ for all $\{u, v\} \in E$.
  4. Prove that a minimum $s$-$t$ cut in $\mathcal{N}(\alpha)$ has capacity $< m n$ if and only if there exists a subgraph with density strictly greater than $\alpha$.
  5. Formulate Goldberg's exact binary search: determine the precision $\epsilon$ required to distinguish distinct subgraph densities, and state the total running time in terms of max-flow calls.

<details>
<summary><strong>Hint 1</strong></summary>
The difference between two distinct densities $|E(S)|/|S|$ and $|E(S')|/|S'|$ is at least $\frac{1}{n(n-1)}$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>
Binary search terminates in $O(\log(m \cdot n^2)) = O(\log n)$ max-flow computations.
</details>
