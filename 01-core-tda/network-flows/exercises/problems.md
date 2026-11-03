# Network Flows — Graded Problem Set (`exercises/problems.md`)

**Subject**: `01.06 — Network Flows`  
**Difficulty Scale**: Internal 6-tier pedagogical scale (`Level 0` through `Level 5`; see [`../../../docs/study-methodology.md`](../../../docs/study-methodology.md)).  
**Total Exercises**: 18 (Levels 0–5)  
**Companion Solutions**: [`solutions.md`](solutions.md)

---

## Summary Table

| # | Title | Difficulty | Primary Concept Tested | Source / Inspiration |
| :-: | :--- | :---: | :--- | :--- |
| 1 | Canonical Flow Network Normalization | `Level 0` | Self-loops, antiparallel arcs, super-source/sink | FIUBA `6_networkFlow` Ej. 1 |
| 2 | Residual Network Trace & Min-Cut Extraction | `Level 0` | BFS augmenting paths, residual graph $G_f$, min-cut $(A, B)$ | FIUBA `6_networkFlow` Ej. 3, 6, 7 |
| 3 | Incremental & Decremental Edge Capacity Updates | `Level 1` | $O(V+E)$ sensitivity analysis of maximum flow | FIUBA `6_networkFlow` Ej. 5 |
| 4 | Bounded-Degree Bipartite Allocation (Libraries, Hospitals & Lighting) | `Level 1` | Bipartite matching & multi-unit capacity modeling | FIUBA Ej. 9, 11, 15 & Parcial 2 |
| 5 | Multi-Source Supply & Demand Feasibility | `Level 1` | Super-source/sink saturation criterion | FIUBA Ej. 17 & Parcial 2 (2025/2026) |
| 6 | Edge-Disjoint Paths in Directed & Undirected Street Networks | `Level 2` | Menger's edge theorem & antiparallel flow cancellation | FIUBA `6_networkFlow` Ej. 10, 13 |
| 7 | Vertex-Disjoint Paths, Satellite Robustness & Tactical Pressing | `Level 2` | Vertex splitting $(v_{\text{in}} \to v_{\text{out}})$ & grid escape | FIUBA Ej. 16 & Parcial 2 (2025) |
| 8 | Pathological Ford-Fulkerson: Exponential & Irrational Counterexamples | `Level 2` | Pseudo-polynomial blowup & Zwick's golden-ratio network | Ford-Fulkerson (1962); Zwick (1995) |
| 9 | Municipal Commission with Political Quotas | `Level 2` | Multi-layer flow networks with group upper bounds | FIUBA `6_networkFlow` Ej. 14 |
| 10 | Airline Fleet Scheduling via Circulations with Lower Bounds | `Level 3` | Reachability DAGs & $[L_e, C_e]$ circulation reduction | FIUBA `6_networkFlow` Ej. 12; K&T 7.8 |
| 11 | Bounded-Frequency Survey Design | `Level 3` | Circulation with two-sided degree bounds $[C_i, C'_i]$ | FIUBA Lecture 16; K&T 7.7 |
| 12 | Constructive König's Theorem & Exact Weighted Bipartite Vertex Cover | `Level 3` | Min-cut extraction of vertex cover in bipartite graphs | König (1931); FIUBA Parcial 2 |
| 13 | Project Selection (Maximum Weight Closure) | `Level 3` | Prerequisite closure via $s$-$t$ minimum cut | FIUBA Lecture 16; K&T 7.11 |
| 14 | Mathematical Baseball Elimination & Certificate of Elimination | `Level 4` | Saturation min-cut & averaging certificate proof | Schwartz (1966); K&T 7.12 |
| 15 | Minimum-Cost Flow via Successive Shortest Path & Johnson Potentials | `Level 4` | Reduced costs $a_\pi(u,v) \ge 0$ & negative-cycle optimality | Edmonds-Karp (1972); Klein (1967) |
| 16 | Minimum Path Cover in a DAG & Dilworth's Theorem | `Level 4` | Reduction of DAG path cover & antichains to bipartite matching | Dilworth (1950); Fulkerson (1956) |
| 17 | Dynamic Flows Over Time: Time-Expanded vs. Temporally Repeated Flows | `Level 5` | Ford-Fulkerson (1958) zero-storage dynamic flow optimality | Ford & Fulkerson (1958) |
| 18 | Hoffman's Circulation Theorem & Maximum Density Subgraph | `Level 5` | Cut condition for lower bounds & parametric min-cut | Hoffman (1960); Goldberg (1984) |

---

## Level 0 — Foundational Mechanics & Trace

### Exercise 1: Canonical Flow Network Normalization
- **Difficulty**: `Level 0`
- **Learning Objectives**: Master the four structural transformations that convert an arbitrary directed transport graph into a canonical single-source, single-sink flow network without self-loops or antiparallel arcs, and prove that each transformation preserves the maximum flow value.
- **Prerequisites**: [`theory/fundamentals.md` (Section 2.2)](../theory/fundamentals.md#22-canonical-network-normalization)

**Statement**:  
Suppose a directed network $G = (V, E, c)$ violates one or more standard assumptions of the Ford-Fulkerson formulation:
1. $G$ contains a **self-loop** $e = (v, v) \in E$ with capacity $c(v, v) > 0$.
2. $G$ contains a **2-cycle (antiparallel arcs)** $(u, v) \in E$ and $(v, u) \in E$ with capacities $c(u, v) = 10$ and $c(v, u) = 8$.
3. $G$ contains **multiple sources** $S = \{s_1, \dots, s_k\}$ with production capacities $P_1, \dots, P_k$ (or $\infty$).
4. $G$ contains **multiple sinks** $T = \{t_1, \dots, t_r\}$ with consumption limits $Q_1, \dots, Q_r$ (or $\infty$).

For each case (1)–(4), specify the exact graph transformation producing a canonical network $\mathcal{N}'$, state the change in $|V|$ and $|E|$, and prove mathematically that a feasible flow of value $F$ exists in $G$ if and only if a feasible flow of value $F$ exists in $\mathcal{N}'$.

<details>
<summary><strong>Hint 1</strong></summary>

Write out the flow conservation equation $f^{\text{in}}(v) - f^{\text{out}}(v) = 0$ at vertex $v$ when a self-loop $(v, v)$ carries flow $f(v, v)$. How does $f(v, v)$ affect the net flow leaving $s$?
</details>

<details>
<summary><strong>Hint 2</strong></summary>

To eliminate an antiparallel arc $(v, u)$ without losing capacity, subdivide $(v, u)$ by inserting a new vertex $w$ and two arcs $(v, w)$ and $(w, u)$. What capacity must each of the two new arcs receive?
</details>

---

### Exercise 2: Residual Network Trace & Min-Cut Extraction
- **Difficulty**: `Level 0`
- **Learning Objectives**: Execute the Edmonds-Karp (`BFS`) algorithm step-by-step on concrete transport networks, maintain forward and backward residual capacities in $G_f$, and extract the minimum $s$-$t$ cut $(A, B)$ from the terminal residual graph.
- **Prerequisites**: [`theory/fundamentals.md` (Sections 7–10)](../theory/fundamentals.md#7-algorithmic-model-residual-graphs-and-augmenting-paths)

**Statement**:  
Consider the transport network $G = (V, E, c)$ with $V = \{S, U, V, W, Z, X, T\}$ and directed capacities (FIUBA `6_networkFlow` Exercise 7):
$$S \to V: 6, \quad S \to W: 3, \quad S \to U: 5, \quad V \to T: 3, \quad V \to W: 1, \quad W \to T: 7,$$
$$U \to W: 1, \quad U \to Z: 2, \quad Z \to W: 3, \quad W \to Z: 9, \quad Z \to X: 3.$$
1. Identify and resolve any structural anomalies (antiparallel arcs or dead-end vertices) before running Ford-Fulkerson.
2. Trace the **Edmonds-Karp** algorithm iteration by iteration. For each step, list the shortest augmenting path $P$ found by BFS (breaking ties alphabetically), its bottleneck capacity $\Delta(P)$, and the updated residual capacities $c_f$ on all affected forward and backward arcs.
3. Determine the maximum flow value $|f^*|$ and explicitly give the partition $(A, B)$ of the minimum $s$-$t$ cut. Verify that $c(A, B) = |f^*|$ by listing all forward and backward original arcs crossing between $A$ and $B$.

<details>
<summary><strong>Hint 1</strong></summary>

Notice that $Z \to W$ (capacity 3) and $W \to Z$ (capacity 9) form an antiparallel pair, and $Z \to X$ (capacity 3) leads to a vertex $X \ne T$ with out-degree $0$. Can any valid flow ever use $Z \to X$?
</details>

<details>
<summary><strong>Hint 2</strong></summary>

The shortest paths of length 2 from $S$ to $T$ are $S \to V \to T$ (bottleneck $\min(6,3)=3$) and $S \to W \to T$ (bottleneck $\min(3,7)=3$). After augmenting along both, find the remaining paths of length 3 and 4 from $S$ to $T$ via $V \to W \to T$, $U \to W \to T$, and $U \to Z \to W \to T$.
</details>

---

## Level 1 — Mathematical Modeling

### Exercise 3: Incremental & Decremental Edge Capacity Updates
- **Difficulty**: `Level 1`
- **Learning Objectives**: Perform sensitivity analysis on an already-computed integral maximum flow $f^*$ in linear time $O(V + E)$ when a single arc's capacity increases or decreases by $1$ unit, without recomputing max-flow from scratch.
- **Prerequisites**: [`theory/fundamentals.md` (Sections 7, 10)](../theory/fundamentals.md#10-correctness-proofs)

**Statement**:  
Let $\mathcal{N} = (G=(V,E), c, s, t)$ be a flow network with integer capacities, and suppose you are given an integral maximum flow $f^*$ together with its final residual graph $G_{f^*}$.
1. **Incremental Update ($+1$)**: Suppose the capacity of a single directed arc $e_0 = (u_0, v_0) \in E$ is increased by $1$ unit ($c'(e_0) = c(e_0) + 1$). Design an $O(V + E)$ algorithm to compute the new maximum flow $f^{\text{new}}$ and prove its correctness.
2. **Decremental Update ($-1$)**: Suppose instead that the capacity of $e_0 = (u_0, v_0) \in E$ is *decreased* by $1$ unit ($c'(e_0) = c(e_0) - 1 \ge 0$). Design an $O(V + E)$ algorithm to repair $f^*$ into a valid flow and compute the new maximum flow in $\mathcal{N}'$.

<details>
<summary><strong>Hint 1</strong></summary>

For part (1), increasing $c(u_0, v_0)$ by $1$ increases $c_{f^*}(u_0, v_0)$ by $1$. By how much can the maximum flow increase when one edge's capacity goes up by $1$? How many BFS searches in $G_{f^*}$ are needed?
</details>

<details>
<summary><strong>Hint 2</strong></summary>

For part (2), if $f^*(u_0, v_0) \le c(u_0, v_0) - 1$, $f^*$ is already feasible and optimal! If $f^*(u_0, v_0) = c(u_0, v_0)$, you must first reduce $f^*(u_0, v_0)$ by $1$. If $e_0$ lies on a directed cycle of positive flow, you can reroute around the cycle; otherwise, you can pull back $1$ unit of flow from $u_0$ to $s$ and from $t$ to $v_0$ via BFS in $G_{f^*}$, and then try one augmenting BFS from $s$ to $t$.
</details>

---

### Exercise 4: Bounded-Degree Bipartite Allocation (Libraries, Hospitals & Ergonomic Lighting)
- **Difficulty**: `Level 1`
- **Learning Objectives**: Model constrained matching and multi-unit resource allocation problems as integer flow networks, extract explicit assignments from arc flows, and analyze the exact complexity in terms of problem parameters.
- **Prerequisites**: [`theory/fundamentals.md` (Section 13.1)](../theory/fundamentals.md#131-maximum-bipartite-matching-k%C3%B6nigs-theorem-and-halls-theorem)

**Statement**:  
Formulate and analyze flow-network algorithms for the following three allocation problems:
1. **Ergonomic Floor-Plan Lighting** (FIUBA Parcial 2 `5_08-06-26_PC1.pdf`): A floor plan has $n$ switches $S = \{s_1, \dots, s_n\}$ and $n$ lamps $L = \{l_1, \dots, l_n\}$. An oracle `visible(s_i, l_j)` returns in $O(1)$ time whether lamp $l_j$ is visible from switch $s_i$. A lighting design is *ergonomic* if every switch controls a unique lamp ($1$-to-$1$ bijection) that is visible from it. Design an algorithm to decide if the floor plan is ergonomic and return the assignment.
2. **University Library Loans** (FIUBA `6_networkFlow` Ej. 11) & **Flatmates Dinner Schedule** (Parcial 2 `2_14-07-25_RC1.pdf`):
   - *(a)* A library has $B$ distinct book titles, with $3$ copies of each title. Each of the $A$ students submits a wishlist of distinct titles and may borrow at most $10$ books in total. Maximize the total number of loaned books.
   - *(b)* $n$ flatmates must assign exactly $1$ cook to each of the next $n$ nights. Each flatmate $i$ is available on a subset $N_i \subseteq \{1, \dots, n\}$ of nights and refuses to cook on more than $2$ nights in total. Decide whether a valid schedule exists.
3. **Hospital Specialty & Time-Slot Scheduling** (FIUBA `6_networkFlow` Ej. 15): A hospital has $D$ doctors and $P$ patients. Each doctor $d$ has a medical specialty $\text{spec}(d)$ and a set of available time slots $T_d$. Each patient $p$ requires a single appointment in specialty $\text{req}(p)$ and has available time slots $T_p$. Maximize the total number of scheduled appointments.

<details>
<summary><strong>Hint 1</strong></summary>

In all three problems, why does the Integrality Theorem guarantee that fractional assignments (e.g., $0.5$ of a lamp or $0.5$ of a book) never occur when we run Edmonds-Karp or Dinic?
</details>

<details>
<summary><strong>Hint 2</strong></summary>

For Hospital Scheduling (part 3), a patient $p$ can be matched with a doctor $d$ at time slot $\tau \in T_p \cap T_d$ only if $\text{req}(p) = \text{spec}(d)$, and each patient needs at most $1$ appointment total while each doctor can treat at most $1$ patient per time slot $\tau$. How should you represent `(doctor, slot)` pairs vs. `patient` nodes?
</details>

---

### Exercise 5: Multi-Source Supply & Demand Feasibility (Armored Trucks & Playoff Logistics)
- **Difficulty**: `Level 1`
- **Learning Objectives**: Model multi-source, multi-sink transshipment networks with arbitrary internal routing and edge capacities via a single $s^*$-$t^*$ maximum flow problem.
- **Prerequisites**: [`theory/fundamentals.md` (Sections 2.2, 13.5)](../theory/fundamentals.md#135-circulations-with-node-demands-and-edge-lower-bounds)

**Statement**:  
You are given a directed road network $G = (V, E)$ where each arc $e = (u, v) \in E$ represents a road segment with maximum truck capacity $c(e) > 0$ (FIUBA `6_networkFlow` Ej. 17 *"Tito"* and Parcial 2 `6_08-06-26_RC1.pdf` *"Hollander & Rozanov"*). Each vertex $v \in V$ has an integer weight $w(v) \in \mathbb{Z}$:
- If $w(v) > 0$, vertex $v$ is a **supply depot** (or hideout) from which up to $w(v)$ units of cargo can be picked up.
- If $w(v) < 0$, vertex $v$ is a **demand station** (or playoff arena) that must receive at least $|w(v)| = -w(v)$ units of cargo.
- If $w(v) = 0$, vertex $v$ is a pure **transshipment hub** where cargo can be transferred between trucks.

Design a polynomial-time algorithm using Network Flows to determine whether all demand stations can simultaneously receive their required cargo without exceeding any road's truck capacity or any depot's available supply. Prove correctness and analyze the time complexity in terms of $|V|$ and $|E|$.

<details>
<summary><strong>Hint 1</strong></summary>

Notice the phrasing: a depot with $w(v) > 0$ provides *up to* $w(v)$ units (it does not force all $w(v)$ units to be used if total supply exceeds total demand), whereas every demand station with $w(v) < 0$ *must* receive $-w(v)$ units.
</details>

<details>
<summary><strong>Hint 2</strong></summary>

Connect a super-source $s^*$ to every depot $v$ ($w(v) > 0$) with capacity $w(v)$, and connect every demand station $u$ ($w(u) < 0$) to a super-sink $t^*$ with capacity $-w(u)$. What exact target value must the maximum $s^*$-$t^*$ flow achieve for all demands to be satisfied?
</details>

---

## Level 2 — Algorithm Construction & Elementary Proofs

### Exercise 6: Edge-Disjoint Paths in Directed & Undirected Street Networks
- **Difficulty**: `Level 2`
- **Learning Objectives**: Formulate Menger's Edge-Disjoint Paths theorem on directed and undirected graphs, and rigorously prove why bidirectional unit arcs $(u, v)$ and $(v, u)$ in an undirected graph never cause two paths to traverse the same undirected street in opposite directions.
- **Prerequisites**: [`theory/fundamentals.md` (Section 13.2)](../theory/fundamentals.md#132-edge-disjoint-and-vertex-disjoint-paths-mengers-theorems-1927)

**Statement**:  
Carlos has $k = 5$ children who refuse to walk along any city block (street segment) traversed by any of their siblings on the way from their home $s$ to their school $t$, although they are willing to cross the same street corners (intersections/vertices) (FIUBA `6_networkFlow` Ej. 10 & Ej. 13). The city street map is given as an **undirected** graph $G = (V, E)$ with $s, t \in V$.
1. Show how to transform the undirected graph $G$ into a directed flow network $\mathcal{N}$ to decide if $k$ edge-disjoint $s$-$t$ paths exist.
2. **Crucial Theoretical Subproblem** (Slide 23 of FIUBA Lecture 19a): Suppose we replace each undirected street $\{u, v\} \in E$ with two antiparallel directed arcs $(u, v)$ and $(v, u)$, each of capacity $1$. A student objects: *"What if the maximum flow sends $1$ child from $u$ to $v$ along $(u, v)$ and another child from $v$ to $u$ along $(v, u)$? Then two children used the same street $\{u, v\}$!"* Prove mathematically that any integral flow $f$ can be transformed in $O(E)$ time into an integral flow $f'$ of the **same value** $|f'| = |f|$ such that $\min(f'(u, v), f'(v, u)) = 0$ for every $\{u, v\} \in E$, and explain how to decompose $f'$ into $k$ explicit edge-disjoint walks.

<details>
<summary><strong>Hint 1</strong></summary>

Suppose for some undirected edge $\{u, v\}$, a flow $f$ has $f(u, v) = 1$ and $f(v, u) = 1$. What is the net contribution of these two arcs to $f^{\text{in}}(u) - f^{\text{out}}(u)$ and $f^{\text{in}}(v) - f^{\text{out}}(v)$?
</details>

<details>
<summary><strong>Hint 2</strong></summary>

Set $f'(u, v) = f(u, v) - \min(f(u,v), f(v,u))$ and $f'(v, u) = f(v, u) - \min(f(u,v), f(v,u))$. Verify that $f'$ satisfies capacity constraints, flow conservation at every vertex, and $|f'| = |f|$.
</details>

---

### Exercise 7: Vertex-Disjoint Paths, Satellite Robustness & Tactical Pressing
- **Difficulty**: `Level 2`
- **Learning Objectives**: Apply the vertex-splitting transformation $(v_{\text{in}} \to v_{\text{out}})$ to solve vertex-disjoint path and minimum vertex-cut problems across three distinct topologies.
- **Prerequisites**: [`theory/fundamentals.md` (Section 13.2)](../theory/fundamentals.md#132-edge-disjoint-and-vertex-disjoint-paths-mengers-theorems-1927)

**Statement**:  
Solve the following three vertex-capacity and vertex-cut problems using network flows:
1. **Satellite Network Robustness** (FIUBA `6_networkFlow` Ej. 16): A communication network between a spacecraft $s$ and Earth $t$ consists of $n$ relay satellites. Pairs of satellites can communicate bidirectionally; a subset $S_0$ communicates with $s$, and a subset $T_0$ communicates with $t$. Find the **minimum number of satellites** whose failure completely disconnects $s$ from $t$, and output the exact list of those critical satellites.
2. **Scaloni's Tactical Pressing** (FIUBA Parcial 2 `3_10-11-25_PC2.pdf`): An opposing football team starts play at their goalkeeper $g$ (who cannot be man-marked). A directed graph $G = (V, E)$ specifies which player $u$ can pass the ball to which player $v$, and a subset $M \subseteq V \setminus \{g\}$ of players are in position to score a goal. Find the **minimum subset of field players** $C \subseteq V \setminus \{g\}$ that Argentina must man-mark (block from receiving/passing the ball) so that no pass sequence from $g$ can reach any player in $M$.
3. **Grid Escape Paths** (FIUBA Parcial 2 `1_09-06-25_PC1.pdf`): Given an $n \times n$ undirected grid graph and $m$ distinct starting cells $(i_1, j_1), \dots, (i_m, j_m)$, determine whether there exist $m$ **vertex-disjoint** paths (sharing no grid cells at all, not even starting or boundary cells) from the $m$ starting cells to $m$ distinct cells on the outer border of the grid.

<details>
<summary><strong>Hint 1</strong></summary>

In all three problems, each vertex $v$ can be used at most once (or destroyed at unit cost). Split every vulnerable vertex $v$ into $v_{\text{in}} \to v_{\text{out}}$ with an internal arc of capacity $1$, and give all external pass/communication arcs capacity $\infty$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>

In parts (1) and (2), once the maximum flow $f^*$ and residual reachable set $A$ from the source are computed, which arcs cross the minimum cut $(A, B)$? Because external arcs have capacity $\infty$, every cut arc must be an internal vertex arc $(v_{\text{in}}, v_{\text{out}})$ with $v_{\text{in}} \in A$ and $v_{\text{out}} \in B$!
</details>

---

### Exercise 8: Pathological Ford-Fulkerson: Exponential & Irrational Counterexamples
- **Difficulty**: `Level 2`
- **Learning Objectives**: Prove why unguided Ford-Fulkerson is not a polynomial-time algorithm on integer networks and does not even terminate on irrational networks.
- **Prerequisites**: [`theory/fundamentals.md` (Section 12)](../theory/fundamentals.md#12-limitations-and-counterexamples)

**Statement**:  
1. Consider the 4-vertex diamond network with $V = \{s, u, v, t\}$ and capacities $c(s, u) = c(s, v) = c(u, t) = c(v, t) = 2^k$ and $c(u, v) = 1$. Show that the binary encoding of this instance has size $\Theta(k)$ bits, yet an adversarial DFS augmenting-path oracle forces Ford-Fulkerson to execute $2^{k+1}$ augmentations. How many augmentations does Edmonds-Karp (`BFS`) take on the exact same instance?
2. Let $\phi = \frac{\sqrt{5}-1}{2}$ be the positive root of $\phi^2 + \phi - 1 = 0$. Prove by induction on $m \ge 1$ that $\phi^{m+2} = \phi^m - \phi^{m+1}$. Using this identity, trace the first $4$ augmentations of Zwick's 3-bridge network with bridge capacities $(e_1, e_2, e_3) = (1, \phi, \phi^2)$ and outer capacities $M = 10$, showing that after $2m+1$ augmentations the residual capacities of the three bridges are a permutation of $(\phi^{m+1}, \phi^{m+2}, 0)$, and compute the exact irrational limit $\lim_{m \to \infty} |f_m| = 2 + \sqrt{5} < 30 = |f^*|$.

<details>
<summary><strong>Hint 1</strong></summary>

For part (1), in Edmonds-Karp, the initial shortest paths in $G$ are $s \to u \to t$ (length 2, bottleneck $2^k$) and $s \to v \to t$ (length 2, bottleneck $2^k$), bypassing the length-3 path $s \to u \to v \to t$ completely!
</details>

<details>
<summary><strong>Hint 2</strong></summary>

For part (2), multiply both sides of $\phi^2 = 1 - \phi$ by $\phi^m$ to immediately obtain $\phi^{m+2} = \phi^m - \phi^{m+1}$, which shows that pushing $\phi^{m+1}$ units of flow through an arc of residual capacity $\phi^m$ leaves residual capacity $\phi^{m+2}$.
</details>

---

### Exercise 9: Municipal Commission with Political Quotas
- **Difficulty**: `Level 2`
- **Learning Objectives**: Construct a multi-layered flow network combining uniqueness constraints (1 club per person, 1 representative per club) with global group upper bounds ($\le \lfloor n/2 \rfloor$ per political party).
- **Prerequisites**: [`theory/fundamentals.md` (Section 13.1)](../theory/fundamentals.md#131-maximum-bipartite-matching-k%C3%B6nigs-theorem-and-halls-theorem)

**Statement**:  
A town is forming a cultural commission consisting of one representative from each of its $n$ clubs $C_1, \dots, C_n$ (FIUBA `6_networkFlow` Ej. 14 & RPL `6_redes/ej14.py`). There are $H$ residents. Each resident $h \in \{1, \dots, H\}$ belongs to a single political party $p(h) \in \{P_1, \dots, P_k\}$ and is a member of zero or more clubs $\mathcal{C}(h) \subseteq \{C_1, \dots, C_n\}$.
A valid commission must satisfy three rules:
1. Every club $C_j$ is represented by **exactly one** of its members.
2. Each resident $h$ can represent **at most one** club.
3. Each political party $P_r$ can have **at most $\lfloor n/2 \rfloor$** members on the commission.

Design a polynomial-time algorithm using Network Flows to find a valid list of $n$ club representatives (or report that none exists). Specify every vertex layer, every arc direction and capacity, prove correctness, and state the time complexity using Dinic's algorithm and Edmonds-Karp.

<details>
<summary><strong>Hint 1</strong></summary>

Instead of a 2-layer bipartite graph (`Residents` $\to$ `Clubs`), you must restrict the total flow passing through all residents of party $P_r$ to at most $\lfloor n/2 \rfloor$. Where should the `Party` vertices be placed?
</details>

<details>
<summary><strong>Hint 2</strong></summary>

Route flow through four layers: $s \to \text{Clubs } C_j \text{ (cap } 1) \to \text{Residents } h \in C_j \text{ (cap } 1) \to \text{Party } p(h) \text{ (cap } 1) \to t \text{ (cap } \lfloor n/2 \rfloor)$!
</details>

---

## Level 3 — Non-Trivial Design & Tight Analysis

### Exercise 10: Airline Fleet Scheduling via Circulations with Lower Bounds
- **Difficulty**: `Level 3`
- **Learning Objectives**: Model minimum-resource DAG path-covering problems using circulations with edge lower bounds $[1, 1]$ and node demands.
- **Prerequisites**: [`theory/fundamentals.md` (Section 13.5)](../theory/fundamentals.md#135-circulations-with-node-demands-and-edge-lower-bounds)

**Statement**:  
An airline must operate $m$ scheduled flight segments $F_1, \dots, F_m$ in a single day (FIUBA `6_networkFlow` Ej. 12 & Lecture 16; Kleinberg-Tardos 7.8). Each flight $i$ departs from origin airport $o_i$ at time $s_i$ and arrives at destination airport $d_i$ at time $f_i$ ($s_i < f_i$). We are also given the repositioning transit time $\tau(a, b)$ required to fly an empty plane from airport $a$ to airport $b$ (with $\tau(a, a) = 0$) plus minimum turnaround maintenance time $\delta \ge 0$.
A single physical aircraft can serve flight $j$ after serving flight $i$ ($i$ can reach $j$) if and only if:
$$f_i + \tau(d_i, o_j) + \delta \le s_j.$$
Given an integer fleet size $k$, design a polynomial-time algorithm using **Circulations with Demands and Lower Bounds** to decide whether all $m$ flights can be operated using at most $k$ aircraft, and show how to find the minimum possible fleet size $k^*$.

<details>
<summary><strong>Hint 1</strong></summary>

Split each flight $i$ into two nodes $u_i$ (departure of flight $i$) and $v_i$ (arrival of flight $i$), connected by a mandatory flight arc $(u_i, v_i)$ with lower bound $L = 1$ and upper bound $C = 1$ (since every flight must be flown by exactly 1 plane).
</details>

<details>
<summary><strong>Hint 2</strong></summary>

If flight $j$ is reachable after flight $i$, add a transition arc $(v_i, u_j)$ with bounds $[0, 1]$. Add a source $s$ with demand $-k$, a sink $t$ with demand $+k$, arcs $(s, u_i)$ and $(v_i, t)$ with bounds $[0, 1]$, and a bypass arc $(s, t)$ with bounds $[0, k]$ to absorb unused planes!
</details>

---

### Exercise 11: Bounded-Frequency Survey Design
- **Difficulty**: `Level 3`
- **Learning Objectives**: Formulate two-sided degree-constrained subgraph problems as circulations with lower and upper capacity bounds $[L_e, C_e]$.
- **Prerequisites**: [`theory/fundamentals.md` (Section 13.5)](../theory/fundamentals.md#135-circulations-with-node-demands-and-edge-lower-bounds)

**Statement**:  
A company sells $k$ products $P_1, \dots, P_k$ to $n$ customers $U_1, \dots, U_n$ (FIUBA Lecture 16 *"Diseño de encuestas"*; Kleinberg-Tardos 7.7). For each customer $i$, we know the subset $B_i \subseteq \{1, \dots, k\}$ of products they have purchased in the past. We want to design a personalized survey for each customer subject to four rules:
1. Customer $i$ can only be asked about products they actually purchased ($j \in B_i$), and at most once per product.
2. Customer $i$ must be asked between $c_i$ and $c'_i$ questions in total ($0 \le c_i \le c'_i \le |B_i|$).
3. Product $j$ must be surveyed across between $p_j$ and $p'_j$ distinct customers in total ($0 \le p_j \le p'_j \le n$).

Show how to model this problem as a **Circulation with Lower Bounds** in a directed graph with $n + k + 2$ vertices and zero node demands ($d(v) = 0$ for all $v$). Then apply the two-step reduction of Section 13.5 to convert it into a standard $s^*$-$t^*$ Max-Flow instance.

<details>
<summary><strong>Hint 1</strong></summary>

Create a source node $s$, customer nodes $u_1, \dots, u_n$, product nodes $v_1, \dots, v_k$, and a sink node $t$. What capacity intervals $[L_e, C_e]$ should be placed on $(s, u_i)$, $(u_i, v_j)$, and $(v_j, t)$?
</details>

<details>
<summary><strong>Hint 2</strong></summary>

To turn the $s$-$t$ flow into a closed **circulation** where $f^{\text{in}}(v) = f^{\text{out}}(v)$ at *every* vertex including $s$ and $t$, add a single return arc $(t, s)$ with lower bound $0$ and upper bound $\infty$ (or $\sum_{i=1}^n c'_i$).
</details>

---

### Exercise 12: Constructive König's Theorem & Exact Minimum-Weight Vertex Cover on Bipartite Graphs
- **Difficulty**: `Level 3`
- **Learning Objectives**: Generalize König's Theorem from unweighted bipartite graphs to **arbitrary positive vertex weights** $w(v) > 0$, proving that Minimum-Weight Vertex Cover on bipartite graphs is solvable **exactly** in polynomial time via Minimum Cut.
- **Prerequisites**: [`theory/fundamentals.md` (Section 13.1)](../theory/fundamentals.md#131-maximum-bipartite-matching-k%C3%B6nigs-theorem-and-halls-theorem)

**Statement**:  
In FIUBA Parcial 2 (`3_10-11-25_PC2.pdf`, Exercise 4), students were given a bipartite graph $G = (L \cup R, E)$ with positive vertex weights $w : L \cup R \to \mathbb{R}_{>0}$ and told: *"We want to find a Vertex Cover of minimum total weight. This problem is NP-hard, so we will apply an approximation algorithm..."*
1. **Refute the NP-hardness claim on bipartite graphs**: Prove that while Minimum-Weight Vertex Cover is NP-hard on *general* graphs, on **bipartite** graphs $G = (L \cup R, E)$ it can be solved **optimally in polynomial time** using a single Minimum $s$-$t$ Cut computation!
2. Explicitly construct the flow network $\mathcal{N} = (G', c, s, t)$, prove that every finite-capacity $s$-$t$ cut $(A, B)$ corresponds bijectively to a valid vertex cover $C = (L \setminus A) \cup (R \cap A)$ of weight $w(C) = c(A, B)$, and deduce how to solve **Maximum-Weight Independent Set** on bipartite graphs in polynomial time as a corollary.

<details>
<summary><strong>Hint 1</strong></summary>

Look closely at our proof of König's Theorem (Theorem 13.1 in `theory/fundamentals.md`): in the unweighted case, we set $c(s, u) = 1$ for $u \in L$, $c(v, t) = 1$ for $v \in R$, and $c(u, v) = \infty$ for $(u, v) \in E$. What happens if we replace $1$ with $w(u)$ and $w(v)$?
</details>

<details>
<summary><strong>Hint 2</strong></summary>

Recall that $I \subseteq V$ is an independent set if and only if $C = V \setminus I$ is a vertex cover, and $w(I) = \sum_{v \in V} w(v) - w(C)$.
</details>

---

### Exercise 13: Project Selection (Maximum Weight Closure) & Open-Pit Mining
- **Difficulty**: `Level 3`
- **Learning Objectives**: Apply the Maximum Weight Closure reduction to solve prerequisite-constrained portfolio and spatial excavation problems, and handle conditional synergy bonuses.
- **Prerequisites**: [`theory/fundamentals.md` (Section 13.3)](../theory/fundamentals.md#133-project-selection-maximum-weight-closure)

**Statement**:  
1. An open-pit mine is divided into underground blocks $B = \{1, \dots, n\}$. Block $i$ contains ore worth $v_i \ge 0$ dollars and costs $c_i \ge 0$ dollars to excavate (net value $p_i = v_i - c_i \in \mathbb{Z}$). To excavate block $i$, all blocks directly above it in the geological dependency set $D_i \subseteq B$ must first be excavated. Formulate the problem of selecting which blocks to excavate to maximize net profit as a Minimum Cut problem.
2. **Synergy Extension**: Suppose additionally that for certain pairs of projects $\{i, j\}$, if **both** $i$ and $j$ are selected, the company receives an extra synergy bonus $b_{ij} > 0$. Show how to extend the closure network with one auxiliary vertex per synergy pair to still solve the problem optimally via Minimum Cut.

<details>
<summary><strong>Hint 1</strong></summary>

For part (2), earning the bonus $b_{ij} > 0$ is like a "virtual project" $z_{ij}$ with positive profit $+b_{ij}$ that can only be selected if *both* project $i$ and project $j$ are selected!
</details>

<details>
<summary><strong>Hint 2</strong></summary>

Add a node $z_{ij}$ with profit $+b_{ij}$ (so an arc $(s, z_{ij})$ of capacity $b_{ij}$) and two dependency arcs $(z_{ij}, i)$ and $(z_{ij}, j)$ of capacity $\infty$. Verify that $z_{ij}$ can belong to the $s$-side of a finite cut if and only if both $i$ and $j$ belong to the $s$-side.
</details>

---

## Level 4 — Advanced Techniques, Reductions & Synthesis

### Exercise 14: Mathematical Baseball Elimination & Certificate of Elimination
- **Difficulty**: `Level 4`
- **Learning Objectives**: Construct the Schwartz (1966) Baseball Elimination flow network and prove that whenever a team is eliminated, the minimum $s$-$t$ cut yields a subset of teams $R$ whose average final win count strictly exceeds $w_z + r_z$.
- **Prerequisites**: [`theory/fundamentals.md` (Section 13.4)](../theory/fundamentals.md#134-baseball-elimination-schwartz-1966)

**Statement**:  
Consider a 4-team division with current standings and remaining head-to-head games:

| Team $i$ | Wins $w_i$ | Remaining $r_i$ | vs. NY | vs. BAL | vs. BOS | vs. TOR |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **New York (NY)** | 75 | 28 | — | 3 | 8 | 7 |
| **Baltimore (BAL)** | 71 | 28 | 3 | — | 2 | 7 |
| **Boston (BOS)** | 69 | 27 | 8 | 2 | — | 0 |
| **Toronto (TOR)** | 63 | 27 | 7 | 7 | 0 | — |

*(Note: Remaining games outside this 4-team group are already accounted for in $r_z$; assume for testing Toronto that $r_{\text{TOR}} = 27$ so Toronto can finish with at most $W = 63 + 27 = 90$ wins, while the remaining games among $\{\text{NY, BAL, BOS}\}$ are as shown in the table.)*
1. Construct the Baseball Elimination flow network for **Toronto ($z = \text{TOR}$)**, find the maximum flow and minimum cut, and determine whether Toronto is mathematically eliminated from finishing in first place (or tied for first).
2. **General Proof**: Prove that for any League instance, if team $z$ is eliminated ($|f^*| < \sum_{i < j} g_{ij}$), the set of team vertices $R = \{i \ne z : v_i \in A^*\}$ on the $s$-side of the minimum cut $(A^*, B^*)$ satisfies
   $$\frac{\sum_{i \in R} w_i + \sum_{\{i, j\} \subseteq R} g_{ij}}{|R|} > w_z + r_z.$$

<details>
<summary><strong>Hint 1</strong></summary>

For part (1), Toronto can reach at most $W = 63 + 27 = 90$ wins. Notice that NY has $75$ wins, BOS has $69$ wins, and they play $g_{\text{NY, BOS}} = 8$ games against each other! Wait: $75 + 69 + 8 = 152$ across 2 teams (average 76), what if we include BAL? Check the capacities $W - w_i$: for NY it is $90 - 75 = 15$, for BAL it is $90 - 71 = 19$, for BOS it is $90 - 69 = 21$. Compare against a tighter test where TOR has $r_{\text{TOR}} = 14$ (so $W = 77$). Solve both $W = 90$ and $W = 77$!
</details>

<details>
<summary><strong>Hint 2</strong></summary>

For part (2), since $c(A^*, B^*) = |f^*| < G = \sum_{i<j} g_{ij}$, observe that for any pair $\{i, j\} \subseteq R$, the game node $u_{ij}$ must belong to $A^*$ (otherwise cutting $(s, u_{ij})$ of capacity $g_{ij}$ is strictly worse than keeping $u_{ij} \in A^*$, which adds $0$ to the cut since $v_i, v_j \in A^*$). Write out $c(A^*, B^*)$ and rearrange the inequality $c(A^*, B^*) < G$.
</details>

---

### Exercise 15: Minimum-Cost Flow via Successive Shortest Path & Johnson Potentials
- **Difficulty**: `Level 4`
- **Learning Objectives**: Prove the correctness of the Successive Shortest Path algorithm and Johnson potential updates for Minimum-Cost Maximum Flow, and trace it on a concrete network.
- **Prerequisites**: [`theory/fundamentals.md` (Section 13.6)](../theory/fundamentals.md#136-minimum-cost-flow-cycle-canceling--successive-shortest-path)

**Statement**:  
Let $\mathcal{N} = (G=(V,E), c, a, s, t)$ be a flow network with capacities $c(e) \in \mathbb{Z}_{>0}$ and unit shipping costs $a(e) \in \mathbb{Z}_{\ge 0}$.
1. Prove by induction on the augmentation steps that if $f$ has no negative-cost directed cycle in $G_f$ (so valid node potentials $\pi : V \to \mathbb{R}$ exist with $a_\pi(u, v) = a(u, v) + \pi(u) - \pi(v) \ge 0$ for all $(u, v) \in E_f$), and $P$ is a shortest $s$-$t$ path in $G_f$ with respect to edge weights $a_\pi$, then updating $\pi'(v) \leftarrow \pi(v) + d_\pi(s, v)$ and augmenting flow along $P$ yields a residual graph $G_{f'}$ in which **every residual arc (including newly created reverse arcs) satisfies $a_{\pi'}(u, v) \ge 0$**.
2. Trace the Successive Shortest Path algorithm with Johnson potentials on the 4-vertex network $V = \{0, 1, 2, 3\}$ ($s=0, t=3$) with arcs $(u, v, \text{cap}, \text{cost})$:
   $$(0, 1, 2, 1), \quad (0, 2, 2, 5), \quad (1, 2, 1, 1), \quad (1, 3, 1, 4), \quad (2, 3, 2, 1).$$
   Record the potential vector $\pi$, shortest path $P$, bottleneck $\Delta$, and cumulative cost at each step.

<details>
<summary><strong>Hint 1</strong></summary>

By Bellman's shortest-path triangle inequality, for every existing residual arc $(u, v) \in E_f$ with $u, v$ reachable from $s$, $d_\pi(s, v) \le d_\pi(s, u) + a_\pi(u, v)$. Rearrange this to show $a_{\pi'}(u, v) \ge 0$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>

What if a new reverse residual arc $(v, u) \in E_{f'} \setminus E_f$ is created by the augmentation? Then $(u, v)$ belonged to the shortest path $P$, where equality $d_\pi(s, v) = d_\pi(s, u) + a_\pi(u, v)$ holds! What is $a_{\pi'}(u, v)$, and therefore what is $a_{\pi'}(v, u) = -a_{\pi'}(u, v)$?
</details>

---

### Exercise 16: Minimum Path Cover in a DAG & Dilworth's Theorem
- **Difficulty**: `Level 4`
- **Learning Objectives**: Reduce the Minimum Disjoint Path Cover problem on a Directed Acyclic Graph (DAG) to Maximum Bipartite Matching in $O(E\sqrt{V})$ time, and connect it to Dilworth's Theorem on partially ordered sets.
- **Prerequisites**: [`theory/fundamentals.md` (Sections 13.1, 13.5)](../theory/fundamentals.md#131-maximum-bipartite-matching-k%C3%B6nigs-theorem-and-halls-theorem)

**Statement**:  
Given a Directed Acyclic Graph (DAG) $G = (V, E)$ with $n = |V|$ vertices, a **vertex-disjoint path cover** is a collection of directed paths $\mathcal{P} = \{P_1, \dots, P_k\}$ in $G$ such that every vertex $v \in V$ belongs to **exactly one** path $P_i$ (paths of length 0 consisting of a single isolated vertex are allowed).
1. Construct a bipartite graph $B_G = (V_{\text{out}} \cup V_{\text{in}}, E_B)$ where $V_{\text{out}} = \{u_{\text{out}} : u \in V\}$, $V_{\text{in}} = \{v_{\text{in}} : v \in V\}$, and $(u_{\text{out}}, v_{\text{in}}) \in E_B \iff (u, v) \in E$. Prove that $G$ can be covered by $k$ vertex-disjoint directed paths if and only if $B_G$ contains a matching $M$ of size $|M| = n - k$.
2. Deduce that the minimum number of vertex-disjoint paths needed to cover $G$ is $k^* = n - |M^*|$, computable in $O(E\sqrt{V})$ time.
3. Explain how to modify the reduction if paths are allowed to **share vertices** (general path cover / **Dilworth's Theorem** for transitive DAGs) by first taking the transitive closure of $G$.

<details>
<summary><strong>Hint 1</strong></summary>

Initially, imagine $n$ trivial paths of $1$ vertex each ($k = n$, matching $M = \emptyset$). Each matched edge $(u_{\text{out}}, v_{\text{in}}) \in M$ joins the end of the path ending at $u$ to the start of the path beginning at $v$. Why can this never create a cycle?
</details>

<details>
<summary><strong>Hint 2</strong></summary>

Because $G$ is a DAG, merging paths along edges of $G$ can never form a directed cycle! Furthermore, because $M$ is a matching, each vertex $u$ has at most one successor in $M$ ($\deg_M(u_{\text{out}}) \le 1$) and at most one predecessor in $M$ ($\deg_M(v_{\text{in}}) \le 1$), so the connected components of $M$ are exactly $n - |M|$ vertex-disjoint paths.
</details>

---

## Level 5 — Research-Style Reasoning & Lower Bounds

### Exercise 17: Dynamic Flows Over Time — Time-Expanded Networks vs. Ford-Fulkerson Temporally Repeated Flows
- **Difficulty**: `Level 5`
- **Learning Objectives**: Construct the discrete Time-Expanded Network $G_T$, prove Ford and Fulkerson's (1958) theorem that temporally repeated flows maximize flow over time in strongly polynomial time with **zero intermediate storage**, and refute the flawed legacy `unidad_01` P-completeness claim.
- **Prerequisites**: [`theory/fundamentals.md` (Section 13.7)](../theory/fundamentals.md#137-time-expanded-networks--ford-fulkerson-temporally-repeated-dynamic-flows)

**Statement**:  
Let $\mathcal{N} = (G=(V,E), c, \tau, s, t)$ be a dynamic flow network with integer capacities $c(e) > 0$, integer transit times $\tau(e) \ge 0$, and integer time horizon $T \ge 0$.
1. Write down the exact vertex count $|V_T|$ and arc count $|E_T|$ of the time-expanded graph $G_T$ (both with and without intermediate holdover arcs $((v, \theta), (v, \theta+1))$), and explain why running Dinic's algorithm on $G_T$ is only pseudo-polynomial in the input bit-length when $T$ is given in binary.
2. Given a static feasible flow $f$ on $G$ decomposed into simple $s$-$t$ paths $P_1, \dots, P_k$ with flow values $f(P_i)$ and transit times $\tau(P_i) = \sum_{e \in P_i} \tau(e) \le T$, prove that the **temporally repeated flow** dispatching $f(P_i)$ units along $P_i$ at every time step $\theta \in \{0, 1, \dots, T - \tau(P_i)\}$:
   - Never exceeds capacity $c(e)$ on any arc $e$ at any time step $\theta$,
   - Requires **zero storage at every intermediate vertex** ($S_v = 0$ for all $v \notin \{s, t\}$), and
   - Delivers total volume $(T + 1)|f| - \sum_{e \in E} \tau(e) f(e)$ to $t$ by time $T$.
3. Using the shortest-path optimality conditions of the static Minimum-Cost Flow algorithm (node potentials $\pi(v)$ representing arrival times), construct a cut in $G_T$ whose capacity equals $(T + 1)|f^*| - \sum_{e \in E} \tau(e) f^*(e)$, thereby proving **Ford and Fulkerson's (1958) Theorem**: the temporally repeated flow is globally optimal even when compared against arbitrary dynamic flows that are allowed unlimited intermediate node storage!

<details>
<summary><strong>Hint 1</strong></summary>

For part (2), at any time $\theta$ on arc $e = (u, v)$, which paths $P_i \ni e$ are currently traversing $e$? At most one copy of each path $P_i$ (namely the one that departed $s$ at time $\theta - \tau_{P_i}(s, u)$). Thus the total flow on $e$ at time $\theta$ is at most $\sum_{i : e \in P_i} f(P_i) = f(e) \le c(e)$!
</details>

<details>
<summary><strong>Hint 2</strong></summary>

For part (3), let $\pi(v)$ be the shortest-path distances from $s$ in the final residual network $G_{f^*}$ when we stop augmenting at $\pi(t) = T + 1$ (with $\pi(s) = 0$). Define the time-expanded cut $A_T = \{(v, \theta) \in V_T : \theta \ge \pi(v)\}$. Count how many copies of each original arc $e = (u, v)$ cross from $A_T$ to $B_T = V_T \setminus A_T$: an arc $((u, \theta), (v, \theta + \tau(e)))$ crosses from $A_T$ to $B_T$ if and only if $\pi(u) \le \theta < \pi(v) - \tau(e)$, which means $\pi(v) - \pi(u) > \tau(e)$, so $a_\pi(u, v) = \tau(e) + \pi(u) - \pi(v) < 0$—implying $(u, v)$ must be **saturated** ($f^*(e) = c(e)$) in $f^*$, and the number of such time steps $\theta$ is exactly $\pi(v) - \pi(u) - \tau(e)$!
</details>

---

### Exercise 18: Hoffman's Circulation Theorem & Maximum Density Subgraph via Parametric Min-Cut
- **Difficulty**: `Level 5`
- **Learning Objectives**: Prove Hoffman's (1960) cut characterization of feasible circulations with lower bounds, and design Goldberg's (1984) polynomial-time exact algorithm for the Maximum Density Subgraph problem using binary search and $s$-$t$ Minimum Cut.
- **Prerequisites**: [`theory/fundamentals.md` (Sections 10.1, 13.3, 13.5)](../theory/fundamentals.md#135-circulations-with-node-demands-and-edge-lower-bounds)

**Statement**:  
1. **Hoffman's Circulation Theorem (1960)**: Let $G = (V, E)$ be a directed graph with lower bounds $L : E \to \mathbb{R}_{\ge 0}$ and upper bounds $C : E \to \mathbb{R}_{\ge 0}$ ($L(e) \le C(e)$), and zero node demands ($d(v) = 0$). Prove using the Max-Flow Min-Cut Theorem on the transformed $s^*$-$t^*$ network of Section 13.5 that a feasible circulation $L(e) \le f(e) \le C(e)$ exists if and only if for **every vertex subset $A \subseteq V$**:
   $$\sum_{e \in \delta^-(A)} L(e) \le \sum_{e \in \delta^+(A)} C(e).$$
   *(In words: the minimum flow forced to enter $A$ cannot exceed the maximum capacity available to leave $A$.)*
2. **Goldberg's Maximum Density Subgraph (1984)**: Given an undirected graph $G = (V, E)$ with $n = |V|$ and $m = |E|$, the **density** of a non-empty induced subgraph $G[S]$ ($\emptyset \ne S \subseteq V$) is
   $$\rho(S) \triangleq \frac{|E(S)|}{|S|},$$
   where $E(S) = \{\{u, v\} \in E : u \in S \text{ and } v \in S\}$.
   - Show that for a fixed guess $g > 0$, deciding whether there exists a non-empty $S \subseteq V$ with $\rho(S) > g$ is equivalent to checking whether $\max_{\emptyset \ne S \subseteq V} \bigl(|E(S)| - g|S|\bigr) > 0$.
   - Using the identity $2|E(S)| = \sum_{v \in S} \deg(v) - |\delta_G(S, V \setminus S)|$, construct a flow network $\mathcal{N}_g$ on $V \cup \{s, t\}$ where the minimum $s$-$t$ cut determines $\min_{S \subseteq V} \bigl(m + \sum_{v \in S}(2g - \deg(v)) + |\delta_G(S, V \setminus S)|\bigr)$.
   - Prove that for any two distinct subgraphs $S_1, S_2$ with $\rho(S_1) \ne \rho(S_2)$, $|\rho(S_1) - \rho(S_2)| \ge \frac{1}{n(n-1)}$, and conclude that binary search over $g \in [0, m]$ finds the **exact** Maximum Density Subgraph in $O(\log n)$ Max-Flow calls!

<details>
<summary><strong>Hint 1</strong></summary>

For part (1), in the transformed network $G'$ of Section 13.5, any $s^*$-$t^*$ cut has the form $(\{s^*\} \cup A, \{t^*\} \cup B)$ where $B = V \setminus A$. Write out the capacity of this cut in $G'$ and set it $\ge D = \sum_{v : d'(v) > 0} d'(v)$, noting that $\sum_{v \in A} d'(v) = \sum_{e \in \delta^+(A)} L(e) - \sum_{e \in \delta^-(A)} L(e)$.
</details>

<details>
<summary><strong>Hint 2</strong></summary>

For part (2), in $\mathcal{N}_g$, connect $s$ to every $v \in V$ with capacity $m$, connect every $v \in V$ to $t$ with capacity $m + 2g - \deg(v)$, and replace each undirected edge $\{u, v\} \in E$ with two directed arcs $(u, v)$ and $(v, u)$ of capacity $1$. Compute the capacity of the cut $(\{s\} \cup S, \{t\} \cup (V \setminus S))$!
</details>
