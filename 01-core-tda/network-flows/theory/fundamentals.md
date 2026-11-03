# Network Flows, Cut Duality, Circulations, and Dynamic Flows (`theory/fundamentals.md`)

**Subject**: `01.06 — Network Flows`  
**Stage**: `01-core-tda`  
**Reference Implementation**: [`../python/network_flows.py`](../python/network_flows.py)

---

## 1. Motivation & Historical Genesis

### 1.1 Historical Genesis and Practical Necessity
The mathematical foundations of network flow theory arose from intense logistical and military pressures during the early Cold War:

1. **The Soviet Railway Problem (Harris & Ross, 1954–1955)**:
   In 1954, Ted E. Harris and General Frank S. Ross authored a declassified RAND Corporation research memorandum (RM-1522, *Fundamentals of a Method for Evaluating Rail Capacity*) examining the Soviet railway network connecting the Soviet interior to Eastern Europe. Their objective was dual: to evaluate how much freight could be pushed through the railway grid (maximum flow) and to identify the minimal set of railway track disruptions that would completely paralyze transport (minimum cut).
2. **The Max-Flow Min-Cut Theorem (Ford & Fulkerson; Elias, Feinstein, Shannon, 1956)**:
   Lester R. Ford Jr. and Delbert R. Fulkerson at RAND, and independently Peter Elias, Amiel Feinstein, and Claude E. Shannon at MIT, proved the fundamental duality theorem: the maximum flow between source and sink equals the minimum capacity of an $s$-$t$ cut. Ford and Fulkerson introduced the augmenting path method, formalizing the concept of the **residual network** with backward edges.
3. **Soviet Independence & Layered Networks (Yefim Dinitz, 1970)**:
   Unaware of Western work due to the Iron Curtain, Soviet mathematician Yefim Dinitz was tasked in 1969 with optimizing rail freight transport. He conceived the concept of **layered networks** and **blocking flows**, publishing his groundbreaking $O(V^2 E)$ algorithm in *Doklady Akademii Nauk SSSR* (1970), years before Western researchers developed comparable asymptotic bounds.
4. **Shortest Augmenting Paths (Jack Edmonds & Richard Karp, 1972)**:
   In 1972, Jack Edmonds and Richard Karp resolved the pathological non-termination and exponential runtimes of generic Ford-Fulkerson by proving that selecting augmenting paths via Breadth-First Search (shortest in terms of edge count) guarantees termination in $O(V E^2)$ steps.
5. **Modern Push-Relabel and Almost-Linear Flow (Goldberg-Tarjan 1988, Chen et al. 2022)**:
   Andrew Goldberg and Robert Tarjan introduced preflow-push algorithms with distance labels in 1988 ($O(V^3)$ and $O(V E \log(V^2/E))$). Finally, in 2022, Li Chen, Rasmus Kyng, Yang P. Liu, Richard Peng, Maximilian Probst Gutenberg, and Sushant Sachdeva achieved the long-sought holy grail: solving maximum flow and minimum-cost flow in almost-linear time $O(m^{1 + o(1)})$.

### 1.2 The Algorithmic Paradigm Shift
From an algorithmic perspective, Network Flows represent a profound conceptual leap beyond **Greedy Algorithms** ([`01.02`](../../greedy/README.md)) and **Dynamic Programming** ([`01.04`](../../dynamic-programming/README.md)):
- A naive greedy algorithm that repeatedly routes flow along available $s$-$t$ paths can make a locally valid choice that blocks globally optimal routes.
- Rather than resorting to exponential backtracking ([`01.03`](../../backtracking/README.md)), the **Ford-Fulkerson method** introduces the **residual graph** $G_f$, whose backward arcs allow subsequent iterations to *undo* and *reroute* earlier greedy commitments in polynomial time.
- Through **Total Unimodularity** ([`01.05 Linear Programming`](../../linear-programming/README.md)), continuous linear programs over flow networks automatically admit **integral optimal solutions** whenever capacities are integers, turning a continuous optimization engine into a universal solver for discrete matching, path-packing, scheduling, and partitioning problems.

---

## 2. Mathematical Foundations

### 2.1 Flow Networks, Capacities, and Conservation

> **Definition 2.1 (Flow Network).**  
> A *flow network* is a tuple $\mathcal{N} = (G, c, s, t)$ where:
> 1. $G = (V, E)$ is a finite directed graph with $n = |V|$ vertices and $m = |E|$ directed edges (arcs).
> 2. $c : E \to \mathbb{R}_{\ge 0}$ is a non-negative *capacity function*. (If $(u, v) \notin E$, we set $c(u, v) = 0$.)
> 3. $s \in V$ is the designated *source* vertex, and $t \in V$ ($t \ne s$) is the designated *sink* vertex.

For any vertex $v \in V$, let $\delta^+(v) = \{(v, w) \in E\}$ denote the set of outgoing arcs from $v$, and $\delta^-(v) = \{(u, v) \in E\}$ denote the set of incoming arcs into $v$.

> **Definition 2.2 ($s$-$t$ Flow and Flow Value).**  
> An *$s$-$t$ flow* in $\mathcal{N} = (G, c, s, t)$ is a function $f : E \to \mathbb{R}_{\ge 0}$ satisfying two families of linear constraints:
> 1. **Capacity Constraint**: For every arc $e \in E$,
>    $$0 \le f(e) \le c(e).$$
> 2. **Flow Conservation**: For every internal vertex $v \in V \setminus \{s, t\}$, the total flow entering $v$ equals the total flow leaving $v$:
>    $$f^{\text{in}}(v) \triangleq \sum_{e \in \delta^-(v)} f(e) = \sum_{e \in \delta^+(v)} f(e) \triangleq f^{\text{out}}(v).$$
>
> The **value** of the flow $f$, denoted $|f|$, is the net flow leaving the source $s$:
> $$|f| \triangleq f^{\text{out}}(s) - f^{\text{in}}(s) = \sum_{e \in \delta^+(s)} f(e) - \sum_{e \in \delta^-(s)} f(e).$$

### 2.2 Canonical Network Normalization

In introductory treatments (such as the FIUBA `15 - Redes de Flujo` slides and Exercise 1 of `6_networkFlow`), flow networks are often assumed to satisfy four structural simplifications:
1. **No self-loops** $(v, v) \in E$: A self-loop adds identical amounts to $f^{\text{in}}(v)$ and $f^{\text{out}}(v)$, contributing $0$ to $|f|$. Deleting all self-loops leaves the set of achievable flow values unchanged.
2. **No antiparallel arcs** $(u, v), (v, u) \in E$: If both $(u, v)$ and $(v, u)$ exist in $G$, they can be eliminated without loss of generality by subdivided routing: replace $(v, u)$ with a new intermediate vertex $w$ and two directed arcs $(v, w)$ and $(w, u)$ each of capacity $c(v, u)$. (Alternatively, in adjacency-list implementations such as [`network_flows.py`](../python/network_flows.py), each original arc is stored as an independent edge object paired with its own dedicated reverse residual entry `rev`, handling parallel and antiparallel arcs natively without graph subdivision.)
3. **Single source $s$ with $\delta^-(s) = \emptyset$**: If a problem has multiple sources $S = \{s_1, \dots, s_k\}$ with supply bounds $C(s_i)$ (or $\infty$), introduce a **super-source** $s^*$ and directed arcs $(s^*, s_i)$ with capacity $C(s_i)$.
4. **Single sink $t$ with $\delta^+(t) = \emptyset$**: If a problem has multiple sinks $T = \{t_1, \dots, t_r\}$ with demand bounds $D(t_j)$ (or $\infty$), introduce a **super-sink** $t^*$ and directed arcs $(t_j, t^*)$ with capacity $D(t_j)$.

### 2.3 $s$-$t$ Cuts and Net Flow Across a Cut

> **Definition 2.3 ($s$-$t$ Cut and Cut Capacity).**  
> An *$s$-$t$ cut* of $G = (V, E)$ is a partition $(A, B)$ of the vertex set $V$ (so $A \cup B = V$ and $A \cap B = \emptyset$) such that $s \in A$ and $t \in B$.  
> The **capacity** of the cut $(A, B)$, denoted $c(A, B)$, is the sum of capacities of all forward arcs crossing from $A$ to $B$:
> $$c(A, B) \triangleq \sum_{u \in A,\, v \in B,\, (u,v) \in E} c(u, v) = \sum_{e \in \delta^+(A)} c(e).$$

Notice the fundamental asymmetry: **only arcs directed from $A$ to $B$ count toward $c(A, B)$**; arcs directed from $B$ to $A$ do not increase the capacity of the cut $(A, B)$.

> **Lemma 2.4 (Flow Value Across Any Cut).**  
> Let $f$ be any feasible $s$-$t$ flow and let $(A, B)$ be any $s$-$t$ cut. Then the net flow across $(A, B)$ equals $|f|$:
> $$|f| = f^{\text{out}}(A) - f^{\text{in}}(A) \triangleq \sum_{e \in \delta^+(A)} f(e) - \sum_{e \in \delta^-(A)} f(e).$$

**Proof.** By flow conservation, for every $v \in A \setminus \{s\}$, we have $f^{\text{out}}(v) - f^{\text{in}}(v) = 0$. Summing over all $v \in A$ yields:
$$|f| = f^{\text{out}}(s) - f^{\text{in}}(s) = \sum_{v \in A} \bigl(f^{\text{out}}(v) - f^{\text{in}}(v)\bigr).$$
Consider how each arc $e = (u, w) \in E$ contributes to the right-hand sum:
- If $u \in A$ and $w \in A$, then $f(e)$ appears positively in $f^{\text{out}}(u)$ and negatively in $f^{\text{in}}(w)$, canceling out completely ($+f(e) - f(e) = 0$).
- If $u \in A$ and $w \in B$ (i.e., $e \in \delta^+(A)$), then $f(e)$ appears only in $f^{\text{out}}(u)$, contributing $+f(e)$.
- If $u \in B$ and $w \in A$ (i.e., $e \in \delta^-(A)$), then $f(e)$ appears only in $f^{\text{in}}(w)$, contributing $-f(e)$.
- If $u \in B$ and $w \in B$, then $f(e)$ does not appear at all.
Therefore, $\sum_{v \in A} (f^{\text{out}}(v) - f^{\text{in}}(v)) = \sum_{e \in \delta^+(A)} f(e) - \sum_{e \in \delta^-(A)} f(e) = f^{\text{out}}(A) - f^{\text{in}}(A)$. $\blacksquare$

> **Corollary 2.5 (Weak Duality of Flows and Cuts).**  
> For every feasible $s$-$t$ flow $f$ and every $s$-$t$ cut $(A, B)$,
> $$|f| \le c(A, B).$$
> Furthermore, equality $|f| = c(A, B)$ holds if and only if every forward arc $e \in \delta^+(A)$ is **saturated** ($f(e) = c(e)$) and every backward arc $e \in \delta^-(A)$ is **empty** ($f(e) = 0$).

**Proof.** By Lemma 2.4 and the capacity constraints $0 \le f(e) \le c(e)$,
$$|f| = \sum_{e \in \delta^+(A)} \underbrace{f(e)}_{\le c(e)} - \sum_{e \in \delta^-(A)} \underbrace{f(e)}_{\ge 0} \le \sum_{e \in \delta^+(A)} c(e) - 0 = c(A, B),$$
with equality if and only if $f(e) = c(e)$ for all $e \in \delta^+(A)$ and $f(e) = 0$ for all $e \in \delta^-(A)$. $\blacksquare$

---

## 3. Intuition Through a Small Example

Consider the 4-vertex "zig-zag" diamond network $G = (V, E)$ with $V = \{s, u, v, t\}$ and five arcs:
- $(s, u)$ with capacity $c(s, u) = 1$,
- $(s, v)$ with capacity $c(s, v) = 1$,
- $(u, v)$ with capacity $c(u, v) = 1$ (the central bridge),
- $(u, t)$ with capacity $c(u, t) = 1$,
- $(v, t)$ with capacity $c(v, t) = 1$.

```mermaid
flowchart LR
    s((s)) -->|"cap = 1"| u((u))
    s -->|"cap = 1"| v((v))
    u -->|"cap = 1"| v
    u -->|"cap = 1"| t((t))
    v -->|"cap = 1"| t
```

By visual inspection, we can send $1$ unit of flow along the top path $P_1 = (s \to u \to t)$ and $1$ unit of flow along the bottom path $P_2 = (s \to v \to t)$, achieving a total flow of $|f^*| = 2$. Since the cut $(\{s\}, \{u, v, t\})$ has capacity $c(s, u) + c(s, v) = 1 + 1 = 2$, Corollary 2.5 immediately certifies that $|f^*| = 2$ is optimal.

---

## 4. Naive Approaches

Suppose we attempt to solve Maximum Flow using a straightforward **Greedy Path-Packing** strategy on the original graph:
1. Initialize $f(e) \leftarrow 0$ for all $e \in E$.
2. While there exists a directed $s$-$t$ path $P$ in $G$ on which every arc $e \in P$ has remaining capacity $c(e) - f(e) > 0$:
   - Let $\Delta = \min_{e \in P} (c(e) - f(e))$.
   - Increase $f(e) \leftarrow f(e) + \Delta$ for every $e \in P$, and reduce the available capacity of $e$ by $\Delta$.
3. Return $f$.

---

## 5. Why Naive Approaches Fail

Execute the naive Greedy Path-Packing algorithm on the 4-vertex zig-zag diamond network from Section 3:
1. Suppose the first path discovered by DFS (or even a maximum-bottleneck search) is the zig-zag path:
   $$P = (s \to u \to v \to t).$$
   Every arc on $P$ has capacity $1$, so we push $\Delta = 1$ unit of flow along $P$.
2. After this single step, the arcs $(s, u)$, $(u, v)$, and $(v, t)$ are completely saturated ($c(e) - f(e) = 0$).
3. The only remaining unsaturated arcs in $G$ are $(s, v)$ (leaving $s$) and $(u, t)$ (entering $t$). Because the bridge $(u, v)$ is oriented from $u$ to $v$, there is **no directed path** from $v$ to $u$ in the remaining forward graph!
4. The naive greedy algorithm halts with $|f| = 1$, achieving only **$50\%$ of the optimum** $|f^*| = 2$. Worse still, if the outer arcs $(s,u), (s,v), (u,t), (v,t)$ had capacity $M = 10^9$ while $(u,v)$ had capacity $1$, and a greedy step routed $1$ unit across $(u,v)$, that by itself only wastes $1$ unit—Wait: if $(s,u), (u,v), (v,t)$ all had capacity $M$ and $(s,v), (u,t)$ had capacity $M$, routing $M$ units along $s \to u \to v \to t$ blocks both $s \to u \to t$ and $s \to v \to t$, stopping at flow $M$ instead of $2M$!

**Why did greedy fail?** By routing $1$ unit of flow on $(u, v)$, we prematurely committed $u$'s incoming flow from $(s, u)$ to travel down to $v$ instead of directly to $t$, and occupied $(v, t)$ so $v$ cannot accept flow from $(s, v)$. To reach the global optimum $|f^*| = 2$, the algorithm *must* possess a mechanism to **push flow backward from $v$ to $u$** along $(u, v)$, effectively saying: *"Divert the unit of flow entering $u$ from $(s,u)$ so it goes to $t$ via $(u,t)$, and let the unit of flow from $(s,v)$ take over the arc $(v,t)$."*

---

## 6. Formal Problem Definition

### Problem 6.1: Maximum $s$-$t$ Flow (`MAX-FLOW`)
- **Input**: A flow network $\mathcal{N} = (G=(V,E), c, s, t)$ with capacities $c : E \to \mathbb{R}_{\ge 0}$.
- **Feasible Space**: The convex polytope of valid $s$-$t$ flows:
  $$\mathcal{F}(\mathcal{N}) = \left\{ f \in \mathbb{R}^E \,\middle|\, 0 \le f(e) \le c(e)\ \forall e \in E,\ \text{and}\ \sum_{e \in \delta^-(v)} f(e) = \sum_{e \in \delta^+(v)} f(e)\ \forall v \in V \setminus \{s,t\} \right\}.$$
- **Objective**: Maximize $|f| = f^{\text{out}}(s) - f^{\text{in}}(s)$ over $f \in \mathcal{F}(\mathcal{N})$.

### Problem 6.2: Minimum $s$-$t$ Cut (`MIN-CUT`)
- **Input**: A flow network $\mathcal{N} = (G=(V,E), c, s, t)$.
- **Feasible Space**: All vertex partitions $(A, B)$ with $s \in A$ and $t \in B = V \setminus A$.
- **Objective**: Minimize $c(A, B) = \sum_{e \in \delta^+(A)} c(e)$.

---

## 7. Algorithmic Model: Residual Graphs and Augmenting Paths

To equip our algorithm with the ability to undo suboptimal routing decisions, we define the **residual network**.

> **Definition 7.1 (Residual Network $G_f$).**  
> Given a flow network $\mathcal{N} = (G=(V,E), c, s, t)$ and a feasible flow $f$, the **residual network** $G_f = (V, E_f, c_f)$ has the same vertex set $V$, and for each original arc $e = (u, v) \in E$:
> 1. **Forward Residual Arc**: If $f(u, v) < c(u, v)$, we include the forward arc $(u, v) \in E_f$ with **residual capacity**
>    $$c_f(u, v) = c(u, v) - f(u, v) > 0,$$
>    representing how much *additional* flow can be sent from $u$ to $v$.
> 2. **Backward Residual Arc**: If $f(u, v) > 0$, we include the reverse arc $(v, u) \in E_f$ with **residual capacity**
>    $$c_f(v, u) = f(u, v) > 0,$$
>    representing how much *existing* flow on $(u, v)$ can be **canceled** (pushed back from $v$ to $u$).
>
> Clearly, $|E_f| \le 2|E|$.

> **Definition 7.2 (Augmenting Path and Augmentation Operation).**  
> An **augmenting path** $P$ is a simple directed path from $s$ to $t$ in the residual network $G_f$. Its **residual capacity** (or **bottleneck capacity**) is
> $$\Delta(P) = c_f(P) \triangleq \min_{(u, v) \in P} c_f(u, v) > 0.$$
> **Augmenting** $f$ along $P$ produces a new function $f' : E \to \mathbb{R}_{\ge 0}$ defined for each $e = (u, v) \in E$ by:
> $$f'(u, v) = \begin{cases} f(u, v) + \Delta(P) & \text{if } (u, v) \in P \text{ is a forward residual arc,} \\ f(u, v) - \Delta(P) & \text{if } (v, u) \in P \text{ is a backward residual arc,} \\ f(u, v) & \text{otherwise.} \end{cases}$$

> **Lemma 7.3 (Feasibility and Value Increase Under Augmentation).**  
> If $f$ is a feasible flow and $P$ is an augmenting path in $G_f$, then the augmented flow $f'$ is a feasible flow in $\mathcal{N}$ and its value satisfies $|f'| = |f| + \Delta(P) > |f|$.

**Proof.**
1. *Capacity constraints*: For a forward arc $(u, v) \in P$, $0 \le f(u, v) \le f(u, v) + \Delta(P) \le f(u, v) + c_f(u, v) = c(u, v)$. For a backward arc $(v, u) \in P$ corresponding to $(u, v) \in E$, $c(u, v) \ge f(u, v) \ge f(u, v) - \Delta(P) \ge f(u, v) - c_f(v, u) = 0$.
2. *Flow conservation*: Let $v \in V \setminus \{s, t\}$ be an internal vertex on the simple path $P$, with predecessor $u$ and successor $w$ along $P$. Regardless of whether $(u, v)$ and $(v, w)$ are forward or backward residual arcs:
   - The step $u \to v$ along $P$ either increases $f^{\text{in}}(v)$ by $\Delta(P)$ (if $(u,v) \in E$ is forward) or decreases $f^{\text{out}}(v)$ by $\Delta(P)$ (if $(v,u) \in E$ is backward). In both cases, $(f^{\text{in}}(v) - f^{\text{out}}(v))$ changes by $+\Delta(P)$.
   - The step $v \to w$ along $P$ either increases $f^{\text{out}}(v)$ by $\Delta(P)$ (if $(v,w) \in E$ is forward) or decreases $f^{\text{in}}(v)$ by $\Delta(P)$ (if $(w,v) \in E$ is backward). In both cases, $(f^{\text{in}}(v) - f^{\text{out}}(v))$ changes by $-\Delta(P)$.
   Thus the net change to $f^{\text{in}}(v) - f^{\text{out}}(v)$ is $+\Delta(P) - \Delta(P) = 0$.
3. *Flow value*: Since $P$ is simple, $s$ appears only as the first vertex of $P$. The first arc $(s, v)$ of $P$ either increases $f^{\text{out}}(s)$ by $\Delta(P)$ or decreases $f^{\text{in}}(s)$ by $\Delta(P)$, so $|f'| = |f| + \Delta(P)$. $\blacksquare$

Returning to the 4-vertex zig-zag network of Section 5: after routing $1$ unit along $s \to u \to v \to t$, the arc $(u, v)$ has $f(u, v) = 1$, which creates the **backward residual arc $(v, u) \in E_f$ with $c_f(v, u) = 1$**. The residual graph $G_f$ now contains the augmenting path
$$P_2 = (s \to v \to u \to t)$$
of bottleneck $\Delta(P_2) = 1$. Augmenting along $P_2$ sends $1$ unit on $(s, v)$, **cancels** the $1$ unit on $(u, v)$ (reducing $f(u, v)$ to $0$), and sends $1$ unit on $(u, t)$, yielding $|f'| = 2$!

---

## 8. Algorithm Construction

We present four foundational algorithms for Maximum Flow in increasing order of structural sophistication:
1. **The Generic Ford-Fulkerson Method** (1956)
2. **Edmonds-Karp Shortest Augmenting Path Algorithm** (1972)
3. **Dinic's Blocking-Flow Algorithm** (1970)
4. **Goldberg-Tarjan Push-Relabel (Preflow-Push) Algorithm** (1988)

### 8.1 The Ford-Fulkerson Method and Edmonds-Karp (`BFS`)

The Ford-Fulkerson method repeatedly finds any augmenting path $P$ in $G_f$ and augments along $P$ until no $s$-$t$ path exists in $G_f$. **Edmonds and Karp (1972)** (and independently Dinic, 1970) proved that if we always choose $P$ to be a **shortest augmenting path** (minimizing the number of edges via **Breadth-First Search** in $G_f$), the algorithm is guaranteed to terminate in at most $O(VE)$ augmentations, running in strongly polynomial time $O(VE^2)$ regardless of whether capacities are large integers or irrational reals.

```
ALGORITHM Edmonds-Karp(G = (V, E), c, s, t)
────────────────────────────────────────────────────────────────────
1. Initialize f(e) ← 0 for all e ∈ E
2. Construct initial residual network G_f
3. WHILE Breadth-First Search from s in G_f reaches t:
4.     Let P be the shortest s-t path in G_f recovered from BFS parent pointers
5.     Δ ← min_{(u, v) ∈ P} c_f(u, v)
6.     FOR EACH (u, v) ∈ P:
7.         Decrease c_f(u, v) by Δ; increase c_f(v, u) by Δ
8.         Update f on the underlying original edge by ±Δ
9. RETURN f (and reachable set S = {v ∈ V : s ↝ v in G_f} as min-cut certificate)
```

### 8.2 Step-by-Step Trace on a Concrete Network

Let us trace `Edmonds-Karp` on the 7-vertex network from the FIUBA `6_networkFlow` Guide (Exercise 6), where $V = \{S, U, V, W, Z, X, T\}$ and capacities are:
- $S \to V: 6$, $S \to U: 3$
- $V \to T: 3$, $V \to W: 1$
- $U \to W: 6$, $U \to Z: 2$
- $Z \to W: 1$, $Z \to U: 4$, $X \to Z: 3$
- $W \to T: 6$

| Iteration | Shortest Path $P$ in $G_f$ (BFS) | Length (edges) | Bottleneck $\Delta$ | Cumulative Flow $\|f\|$ | Saturated Arc(s) |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **1** | $S \to V \to T$ | 2 | $\min(6, 3) = 3$ | $3$ | $(V, T)$ |
| **2** | $S \to V \to W \to T$ | 3 | $\min(3, 1, 6) = 1$ | $4$ | $(V, W)$ |
| **3** | $S \to U \to W \to T$ | 3 | $\min(3, 6, 5) = 3$ | $7$ | $(S, U)$ |
| **4** | None ($T$ unreachable from $S$ in $G_f$) | — | — | **$7$ (Optimal)** | — |

At termination, what vertices are reachable from $S$ in $G_f$?
- From $S$, $(S, V)$ has remaining capacity $6 - 4 = 2 > 0$, so $V$ is reachable.
- From $S$, $(S, U)$ has remaining capacity $3 - 3 = 0$, so $U$ is not directly reachable.
- From $V$, both $(V, T)$ and $(V, W)$ have remaining capacity $0$, so no further vertices are reachable!
Thus the minimum $s$-$t$ cut is:
$$A = \{S, V\}, \qquad B = \{U, W, Z, X, T\}.$$
The forward arcs of $G$ crossing from $A$ to $B$ are $(S, U)$ (capacity $3$), $(V, T)$ (capacity $3$), and $(V, W)$ (capacity $1$). Their capacities sum to:
$$c(A, B) = c(S, U) + c(V, T) + c(V, W) = 3 + 3 + 1 = 7 = |f^*|.$$
Notice that vertex $X$ had in-degree $0$ (a dead-end source not connected to $S$), and the cycle $U \leftrightarrow Z$ was automatically bypassed by BFS.

### 8.3 Dinic's Blocking-Flow Algorithm ($O(V^2 E)$ and $O(E\sqrt{V})$ on Unit Networks)

Edmonds-Karp performs a full $O(E)$ Breadth-First Search for *every single augmenting path*. **Yefim Dinitz (Dinic, 1970)** observed that a single BFS from $s$ in $G_f$ computes the shortest-path distance (level) $\text{level}[v] = \delta_f(s, v)$ for all vertices simultaneously, defining the **Level Graph**
$$L_f = (V, E_L), \qquad E_L = \{(u, v) \in E_f : \text{level}[v] = \text{level}[u] + 1\}.$$
Instead of stopping after one shortest path of length $k = \text{level}[t]$, Dinic's algorithm finds a **blocking flow** in $L_f$—a flow that saturates at least one edge on *every* $s$-$t$ path in $L_f$—using a Depth-First Search equipped with a **current-arc pointer** `ptr[u]` for each vertex $u$.

Whenever the DFS from $u$ fails to reach $t$ through the arc `adj[u][ptr[u]]` (or saturates that arc), `ptr[u]` is incremented and **never reset during the current phase**, because no future DFS within the same level graph $L_f$ can ever route additional flow through that dead-end arc. Once $t$ is no longer reachable in $L_f$, the phase ends, $\delta_f(s, t)$ strictly increases by at least $1$, and a new BFS level graph is built.

### 8.4 Goldberg-Tarjan Push-Relabel Algorithm ($O(V^2 E)$ / $O(V^3)$)

Both Edmonds-Karp and Dinic are *global* augmenting-path algorithms: they look at the entire network to find an $s$-$t$ path before pushing a single drop of flow. **Andrew Goldberg and Robert Tarjan (1988)** inverted this paradigm by relaxing **flow conservation** during execution while maintaining a **valid dual height (distance) label** that guarantees no $s$-$t$ path exists in $G_f$:
- **Preflow**: A function $f : E \to \mathbb{R}_{\ge 0}$ satisfying $0 \le f(e) \le c(e)$ and the *relaxed* conservation condition
  $$e_f(v) \triangleq f^{\text{in}}(v) - f^{\text{out}}(v) \ge 0 \qquad \forall v \in V \setminus \{s\}.$$
  Here $e_f(v)$ is the **excess** at vertex $v$. A vertex $v \in V \setminus \{s, t\}$ with $e_f(v) > 0$ is called **active** (or *overflowing*).
- **Height Labels**: A function $h : V \to \mathbb{Z}_{\ge 0}$ is *valid* with respect to $G_f$ if $h(s) = |V|$, $h(t) = 0$, and for every residual arc $(u, v) \in E_f$:
  $$h(u) \le h(v) + 1.$$
  Notice the steepness invariant: along any path of $k$ edges in $G_f$, the height can drop by at most $k$. Because $h(s) - h(t) = |V|$ and any simple path in $G_f$ has at most $|V|-1$ edges, **a valid height function immediately implies that no $s$-$t$ path exists in $G_f$**!
- **Local Operations**:
  1. `Initialization`: Saturate all arcs leaving $s$ ($f(s, v) = c(s, v)$), set $h(s) = |V|$, and set $h(v) = 0$ for all $v \ne s$. (Since all $(s, v)$ are now saturated, $(s, v) \notin E_f$, so $h(s) = |V|$ does not violate $h(u) \le h(v) + 1$!)
  2. `Push(u, v)`: If $u$ is active ($e_f(u) > 0$), $(u, v) \in E_f$, and $h(u) = h(v) + 1$ (flow moves strictly "downhill" by 1 level), push $\Delta = \min(e_f(u), c_f(u, v))$ units of flow from $u$ to $v$.
  3. `Relabel(u)`: If $u$ is active ($e_f(u) > 0$) and has no downhill residual neighbor ($h(u) \le h(v)$ for all $(u, v) \in E_f$), increase $h(u) \leftarrow 1 + \min_{(u, v) \in E_f} h(v)$.

When no active vertices remain ($e_f(v) = 0$ for all $v \in V \setminus \{s, t\}$), the preflow is a genuine feasible flow, and because the height labels are valid, $G_f$ has no augmenting path—so $f$ is a **maximum flow**!

---

## 9. Python Implementation Reference

The complete, production-grade implementations of all algorithms in this chapter are located in [`../python/network_flows.py`](../python/network_flows.py):
- [`EdmondsKarp`](../python/network_flows.py#L31-L109): Shortest augmenting path max-flow and min-cut extraction in $O(VE^2)$.
- [`Dinic`](../python/network_flows.py#L112-L194): Level-graph + current-arc blocking-flow max-flow in $O(V^2 E)$ ($O(E\sqrt{V})$ on unit networks).
- [`PushRelabel`](../python/network_flows.py#L197-L315): Goldberg-Tarjan FIFO preflow-push with the gap relabeling heuristic.
- [`MinCostMaxFlow`](../python/network_flows.py#L318-L420): Successive Shortest Path with Bellman-Ford initialization and Dijkstra Johnson-potential updates.
- [`bipartite_matching_and_vertex_cover`](../python/network_flows.py#L434-L476): Maximum Bipartite Matching and König Minimum Vertex Cover construction.
- [`max_weight_closure`](../python/network_flows.py#L479-L511): Project Selection via $s$-$t$ Min-Cut.
- [`circulation_with_demands_and_lower_bounds`](../python/network_flows.py#L514-L575): Feasibility and explicit circulation recovery under node demands and edge lower bounds.
- [`time_expanded_max_flow`](../python/network_flows.py#L578-L629) & [`temporally_repeated_max_flow_value`](../python/network_flows.py#L632-L709): Dynamic flows over time $G_T$ and Ford-Fulkerson (1958) temporally repeated flows.

---

## 10. Correctness Proofs

### 10.1 The Max-Flow Min-Cut Theorem

> **Theorem 10.1 (Max-Flow Min-Cut Theorem — Ford & Fulkerson, 1956; Elias, Feinstein & Shannon, 1956).**  
> Let $\mathcal{N} = (G=(V,E), c, s, t)$ be a flow network and let $f$ be a feasible $s$-$t$ flow in $\mathcal{N}$. Then the following three statements are equivalent:
> - **(i)** $f$ is a maximum flow in $\mathcal{N}$ (i.e., $|f| \ge |f'|$ for every feasible flow $f'$).
> - **(ii)** The residual network $G_f$ contains no augmenting path (no directed $s$-$t$ path).
> - **(iii)** There exists an $s$-$t$ cut $(A, B)$ such that $|f| = c(A, B)$ (and hence $(A, B)$ is a minimum cut).

**Proof.** We establish the cyclic implications $\text{(i)} \implies \text{(ii)} \implies \text{(iii)} \implies \text{(i)}$:

1. **$\text{(i)} \implies \text{(ii)}$ (by contrapositive)**:  
   Suppose (ii) fails, so $G_f$ contains an augmenting path $P$ with bottleneck capacity $\Delta(P) > 0$. By Lemma 7.3, augmenting $f$ along $P$ yields a feasible flow $f'$ with value $|f'| = |f| + \Delta(P) > |f|$, so $f$ is not a maximum flow.

2. **$\text{(ii)} \implies \text{(iii)}$ (constructive cut extraction)**:  
   Suppose $G_f$ contains no directed path from $s$ to $t$. Define
   $$A = \{v \in V : \text{there exists a directed path from } s \text{ to } v \text{ in } G_f\}, \qquad B = V \setminus A.$$
   Clearly $s \in A$ (via the trivial 0-edge path), and by assumption (ii), $t \notin A$, so $t \in B$. Thus $(A, B)$ is a valid $s$-$t$ cut.
   Now consider any original arc $e = (u, v) \in E$ crossing the cut:
   - **Forward cut arc** ($u \in A, v \in B$, i.e., $e \in \delta^+(A)$): If $f(u, v) < c(u, v)$, then the forward residual arc $(u, v)$ would belong to $E_f$ with $c_f(u, v) = c(u, v) - f(u, v) > 0$. Since $u \in A$ is reachable from $s$ in $G_f$, extending that path along $(u, v)$ would make $v$ reachable from $s$ in $G_f$, contradicting $v \in B$. Therefore,
     $$f(u, v) = c(u, v) \qquad \forall (u, v) \in \delta^+(A).$$
   - **Backward cut arc** ($u \in B, v \in A$, i.e., $e = (u, v) \in \delta^-(A)$): If $f(u, v) > 0$, then the backward residual arc $(v, u)$ would belong to $E_f$ with $c_f(v, u) = f(u, v) > 0$. Since $v \in A$ is reachable from $s$ in $G_f$, extending that path along the residual arc $(v, u)$ would make $u$ reachable from $s$ in $G_f$, contradicting $u \in B$. Therefore,
     $$f(u, v) = 0 \qquad \forall (u, v) \in \delta^-(A).$$
   Substituting these two identities into the net-flow formula of Lemma 2.4 gives:
   $$|f| = \sum_{e \in \delta^+(A)} f(e) - \sum_{e \in \delta^-(A)} f(e) = \sum_{e \in \delta^+(A)} c(e) - \sum_{e \in \delta^-(A)} 0 = c(A, B).$$

3. **$\text{(iii)} \implies \text{(i)}$ (via Weak Duality)**:  
   Suppose $|f| = c(A, B)$ for some $s$-$t$ cut $(A, B)$. By Corollary 2.5, every feasible flow $f'$ and every $s$-$t$ cut $(A', B')$ satisfy $|f'| \le c(A', B')$. In particular, for any feasible flow $f'$,
   $$|f'| \le c(A, B) = |f|,$$
   proving that $f$ is a maximum flow (and simultaneously that $(A, B)$ is a minimum cut). $\blacksquare$

### 10.2 The Integrality Theorem

> **Theorem 10.2 (Integrality Theorem).**  
> If all edge capacities $c(e)$ are integers, then the Ford-Fulkerson method terminates in at most $|f^*|$ augmentations and produces an **integral maximum flow** $f^* : E \to \mathbb{Z}_{\ge 0}$. Consequently, every integer-capacity flow network admits a maximum flow in which $f^*(e) \in \mathbb{Z}_{\ge 0}$ for every arc $e \in E$.

**Proof.** By induction on the iteration $k$: initially $f_0(e) = 0 \in \mathbb{Z}$. If $f_k$ is integer-valued and $c$ is integer-valued, then every residual capacity $c_f(u, v) \in \{c(u, v) - f_k(u, v), f_k(v, u)\}$ is a positive integer $\ge 1$. Hence the bottleneck capacity of any augmenting path $P$ is an integer $\Delta(P) \ge 1$, so $f_{k+1} = f_k \pm \Delta(P)$ remains integer-valued and $|f_{k+1}| \ge |f_k| + 1$. Since $|f_k| \le c(\{s\}, V \setminus \{s\}) < \infty$, the process terminates in at most $|f^*|$ iterations at an integral maximum flow. $\blacksquare$

---

## 11. Complexity Analysis

### 11.1 Proof of $O(VE^2)$ Time for Edmonds-Karp

Why does choosing the **shortest** augmenting path via BFS eliminate the dependence on the numeric capacity $|f^*|$?

> **Lemma 11.1 (Monotonicity of Shortest Residual Distances).**  
> During the execution of the Edmonds-Karp algorithm, let $f$ be the flow before a BFS augmentation along a shortest path $P$, and let $f'$ be the flow immediately after augmenting along $P$. Let $\delta_f(s, v)$ and $\delta_{f'}(s, v)$ denote the unweighted shortest-path distances (number of arcs) from $s$ to $v$ in $G_f$ and $G_{f'}$, respectively. Then for every $v \in V$:
> $$\delta_{f'}(s, v) \ge \delta_f(s, v).$$

**Proof.** Suppose for contradiction that there exists at least one vertex whose distance from $s$ strictly decreased after the augmentation $f \to f'$. Among all such vertices, choose $v \in V$ minimizing $\delta_{f'}(s, v)$:
$$\delta_{f'}(s, v) < \delta_f(s, v), \quad \text{and for all } u \text{ with } \delta_{f'}(s, u) < \delta_{f'}(s, v), \text{ we have } \delta_{f'}(s, u) \ge \delta_f(s, u).$$
Clearly $v \ne s$ since $\delta_{f'}(s, s) = 0 = \delta_f(s, s)$. Let $u$ be the predecessor of $v$ on a shortest $s$-$v$ path in $G_{f'}$, so $(u, v) \in E_{f'}$ and
$$\delta_{f'}(s, v) = \delta_{f'}(s, u) + 1.$$
Since $\delta_{f'}(s, u) < \delta_{f'}(s, v)$, our minimal choice of $v$ guarantees that $u$'s distance did not decrease:
$$\delta_{f'}(s, u) \ge \delta_f(s, u). \tag{1}$$
Now we ask: **could the arc $(u, v)$ have already been present in $E_f$ before the augmentation?**
- If $(u, v) \in E_f$, then by the triangle inequality in $G_f$ and inequality (1):
  $$\delta_f(s, v) \le \delta_f(s, u) + 1 \le \delta_{f'}(s, u) + 1 = \delta_{f'}(s, v),$$
  contradicting $\delta_{f'}(s, v) < \delta_f(s, v)$!
- Therefore, $(u, v) \notin E_f$ and $(u, v) \in E_{f'}$. The only way an augmentation along $P$ creates a brand-new residual arc $(u, v)$ is if the augmentation pushed positive flow along the **reverse arc $(v, u) \in P$**!
- Because $P$ was chosen by BFS as a **shortest path** in $G_f$ and $(v, u) \in P$, the distances in $G_f$ along $P$ satisfy
  $$\delta_f(s, u) = \delta_f(s, v) + 1 \implies \delta_f(s, v) = \delta_f(s, u) - 1.$$
- Combining this with (1) and $\delta_{f'}(s, u) = \delta_{f'}(s, v) - 1$ gives:
  $$\delta_f(s, v) = \delta_f(s, u) - 1 \le \delta_{f'}(s, u) - 1 = \delta_{f'}(s, v) - 2 < \delta_{f'}(s, v),$$
  which again contradicts $\delta_{f'}(s, v) < \delta_f(s, v)$!
Thus no such vertex $v$ exists, and $\delta_{f'}(s, v) \ge \delta_f(s, v)$ for all $v \in V$. $\blacksquare$

> **Theorem 11.2 (Edmonds-Karp Complexity Bound — 1972).**  
> The Edmonds-Karp algorithm performs at most $O(VE)$ flow augmentations and runs in $O(VE^2)$ total time.

**Proof.** In each augmentation along a shortest path $P$, at least one residual arc $(u, v) \in P$ is **critical** (its residual capacity equals the bottleneck $\Delta(P)$, so $(u, v)$ disappears from $G_f$). When $(u, v)$ is critical in $G_f$, it lies on a shortest path, so:
$$\delta_f(s, v) = \delta_f(s, u) + 1. \tag{2}$$
For $(u, v)$ to become critical a *second* time later in the algorithm, it must first reappear in the residual network, which requires a subsequent flow augmentation $f'$ to traverse the reverse arc $(v, u)$ on a shortest path in $G_{f'}$:
$$\delta_{f'}(s, u) = \delta_{f'}(s, v) + 1. \tag{3}$$
By Lemma 11.1 (monotonicity of distances from $f$ to $f'$) and equations (2)–(3):
$$\delta_{f'}(s, u) = \delta_{f'}(s, v) + 1 \ge \delta_f(s, v) + 1 = \delta_f(s, u) + 2.$$
That is, **every time $(u, v)$ becomes critical and reappears, the distance $\delta(s, u)$ increases by at least $2$**. Since $u \notin \{s, t\}$ on a simple path can have distance at most $|V| - 2$ before becoming unreachable, each of the $2|E|$ possible residual arcs can become critical at most $|V|/2$ times. Thus the total number of augmentations is at most $2|E| \cdot (|V|/2) = |V||E| = O(VE)$. Since each BFS takes $O(V + E) = O(E)$ time, the total running time is $O(VE^2)$. $\blacksquare$

### 11.2 Dinic's Algorithm: $O(V^2 E)$ and $O(E\sqrt{V})$ on Unit Networks

- **General Networks ($O(V^2 E)$)**: In each phase of Dinic's algorithm, the blocking flow saturates every $s$-$t$ path in the level graph $L_f$, which strictly increases $\delta_f(s, t)$ by at least $1$. Thus there are at most $|V| - 1$ phases. Within a single phase, each DFS either advances the current-arc pointer `ptr[u]` (which happens at most $2|E|$ times across the entire phase, costing $O(E)$ total wasted work) or reaches $t$ and saturates at least one edge in $L_f$ (which happens at most $|E|$ times per phase, each costing $O(V)$ path length). Hence each phase takes $O(VE)$ time, giving $O(V^2 E)$ total time.
- **Unit Networks ($O(\min(V^{2/3}, E^{1/2}) E)$ and $O(E\sqrt{V})$ for Bipartite Matching)**: Suppose every arc has capacity $1$ (or every vertex $v \notin \{s, t\}$ has either in-degree $1$ or out-degree $1$, as in Bipartite Matching). Then each augmenting path in a phase takes $O(1)$ amortized work per edge, so **a single Dinic phase runs in $O(E)$ time**!
  Furthermore, after $k = \lfloor\sqrt{V}\rfloor$ phases, the shortest augmenting path in $G_f$ has length at least $\sqrt{V}$. In a unit network where every internal vertex has unit throughput (like bipartite matching), the remaining flow $|f^*| - |f|$ can be decomposed into vertex-disjoint augmenting paths in $G_f$, each of length at least $\sqrt{V}$. Since the graph has $|V|$ vertices, there can be at most $|V| / \sqrt{V} = \sqrt{V}$ such paths remaining! Thus at most $\sqrt{V}$ additional phases can occur, giving $O(\sqrt{V})$ phases in total and **$O(E\sqrt{V})$ total running time**—matching the Hopcroft-Karp (1973) bound!

### 11.3 Master Complexity Summary

| Algorithm | Time Complexity (General) | Unit / Bipartite Network | Auxiliary Space | Strongly Polynomial? |
| :--- | :---: | :---: | :---: | :---: |
| **Ford-Fulkerson (DFS)** | $O(E \cdot |f^*|)$ | $O(VE)$ | $O(V + E)$ | No (pseudo-polynomial) |
| **Capacity Scaling** | $O(E^2 \log U)$ | $O(E^2)$ | $O(V + E)$ | No (weakly polynomial) |
| **Edmonds-Karp (BFS)** | $O(V E^2)$ | $O(VE)$ | $O(V + E)$ | **Yes** |
| **Dinic's Algorithm** | $O(V^2 E)$ | $O(E\sqrt{V})$ | $O(V + E)$ | **Yes** |
| **Dinic + Dynamic Trees** (Sleator-Tarjan 1983) | $O(V E \log V)$ | $O(E\sqrt{V})$ | $O(V + E)$ | **Yes** |
| **Push-Relabel (FIFO / Highest Label)** | $O(V^3)$ / $O(V^2\sqrt{E})$ | $O(E\sqrt{V})$ | $O(V + E)$ | **Yes** |
| **Orlin's Max-Flow** (STOC 2013) | $O(VE)$ | $O(E\sqrt{V})$ | $O(V + E)$ | **Yes** |
| **Chen et al. $\ell_1$-IPM** (FOCS 2022) | $O(E^{1+o(1)} \log U)$ | $O(E^{1+o(1)})$ | $O(E^{1+o(1)})$ | Weakly (almost-linear!) |

---

## 12. Limitations and Counterexamples

### 12.1 Pseudo-Polynomial Blowup on Large Integer Capacities
In the 4-vertex zig-zag network of Section 3, set $c(s, u) = c(s, v) = c(u, t) = c(v, t) = U = 10^9$ and keep $c(u, v) = 1$. If DFS alternates between $P_1 = (s \to u \to v \to t)$ (pushing $+1$ on $(u, v)$) and $P_2 = (s \to v \to u \to t)$ (pushing $+1$ on $(v, u)$, canceling $(u, v)$), each pair of augmentations increases $|f|$ by $2$ while restoring the bridge $(u, v)$ to capacity $1$. Ford-Fulkerson performs $2U = 2 \times 10^9$ iterations! Because the input size in binary is $O(\log U)$ bits, $O(E \cdot U) = O(E \cdot 2^{\text{bits}})$ is **exponential (pseudo-polynomial)**.

### 12.2 Non-Termination and Suboptimal Convergence on Irrational Capacities (Ford-Fulkerson / Zwick 1995)
If edge capacities are allowed to be **irrational real numbers**, unguided Ford-Fulkerson can fail to terminate altogether—and worse, the limiting flow value $\lim_{k \to \infty} |f_k|$ can converge to a value **strictly smaller than the maximum flow $|f^*|$**!

Consider Zwick's (1995) 6-vertex simplification of Ford and Fulkerson's irrational counterexample. Let $\phi = \frac{\sqrt{5}-1}{2} \approx 0.618034$ be the reciprocal golden ratio, which satisfies the identity:
$$\phi^2 = 1 - \phi, \qquad \text{and generally} \qquad \phi^{k+2} = \phi^k - \phi^{k+1}.$$
Take a network with source $s$, sink $t$, four internal vertices $u_1, v_1, u_2, v_2$, three horizontal bridge arcs $e_1 = (u_1, v_1)$ of capacity $1$, $e_2 = (u_2, v_2)$ of capacity $\phi$, and $e_3 = (u_3, v_3)$ of capacity $\phi^2$ (or a single directed cycle of capacity $\ge 2$ connecting the endpoints), with outer arcs of capacity $M = 10$ from $s$ to $\{u_1, u_2, u_3\}$ and from $\{v_1, v_2, v_3\}$ to $t$.
1. Initially, the residual capacities of the three special arcs are $(1, \phi, \phi^2)$.
2. First augment by $1$ along $e_1$, leaving residual capacities $(0, \phi, \phi^2)$.
3. Next augment by $\phi$ along a path that traverses $e_2$ forward (residual $\phi - \phi = 0$) and $e_1$ backward (residual $0 + \phi = \phi$). Now the residual capacities of $(e_1, e_2, e_3)$ are $(\phi, 0, \phi^2)$.
4. Next augment by $\phi^2$ along a path that traverses $e_1$ forward ($\phi - \phi^2 = \phi^3$), $e_2$ backward ($0 + \phi^2 = \phi^2$), and $e_3$ forward ($\phi^2 - \phi^2 = 0$). Now the residual capacities are $(\phi^3, \phi^2, 0)$—which is a permutation of $\phi \cdot (1, \phi, \phi^2)$!
By induction, after $2k+1$ augmentations, the residual capacities are $(\phi^{k+1}, \phi^{k+2}, 0)$, so the algorithm runs forever, and the total flow converges to the geometric series
$$1 + 2\sum_{k=1}^\infty \phi^k = 1 + \frac{2\phi}{1 - \phi} = 1 + \frac{2\phi}{\phi^2} = 1 + \frac{2}{\phi} = 2 + \sqrt{5} \approx 4.236,$$
even when the outer arcs have capacity $M = 100$ and the true maximum flow is $|f^*| = 300$!
This demonstrates why **Edmonds-Karp (BFS)** or **Dinic** is essential for theoretical correctness on general real capacities.

---

## 13. Combinatorial Applications and Extensions

### 13.1 Maximum Bipartite Matching, König's Theorem, and Hall's Theorem

Let $G = (L \cup R, E)$ be an undirected bipartite graph with all edges connecting $L$ to $R$. A **matching** $M \subseteq E$ is a set of edges such that no two edges share a vertex. A **vertex cover** $C \subseteq L \cup R$ is a set of vertices such that every edge $(u, v) \in E$ has $u \in C$ or $v \in C$.

**Flow Reduction**: Construct $\mathcal{N} = (G', c, s, t)$ by orienting every edge $(u, v) \in E$ from $u \in L$ to $v \in R$ with capacity $1$ (or $\infty$), adding source $s$ with arcs $(s, u)$ of capacity $1$ for all $u \in L$, and adding sink $t$ with arcs $(v, t)$ of capacity $1$ for all $v \in R$.
By the Integrality Theorem (10.2), the maximum integral flow value $|f^*|$ equals the maximum matching size $|M^*|$, computed in $O(E\sqrt{V})$ time via Dinic's algorithm.

> **Theorem 13.1 (König's Theorem, 1931).**  
> In any bipartite graph $G = (L \cup R, E)$, the size of a maximum matching equals the size of a minimum vertex cover:
> $$\max_{M} |M| = \min_{C} |C|.$$

**Proof via Max-Flow Min-Cut.** In the flow network $\mathcal{N}$ above, give the middle edges $(u, v) \in L \times R$ capacity $\infty$, while keeping $c(s, u) = 1$ for $u \in L$ and $c(v, t) = 1$ for $v \in R$. Let $(A, B)$ be a minimum $s$-$t$ cut of finite capacity $c(A, B) = |f^*| = |M^*|$.
Write $A_L = A \cap L$, $B_L = B \cap L$, $A_R = A \cap R$, and $B_R = B \cap R$.
Because $c(A, B) < \infty$, no middle edge $(u, v) \in E$ of capacity $\infty$ can cross from $A_L$ to $B_R$. That is, every edge $(u, v) \in E$ must have either $u \in B_L$ or $v \in A_R$!
Consequently, the vertex set $C^* = B_L \cup A_R$ is a valid **vertex cover** of $G$. What is the capacity of the cut $(A, B)$?
- Forward arcs from $s \in A$ to $B_L$ contribute $1 \cdot |B_L|$.
- Forward arcs from $A_R$ to $t \in B$ contribute $1 \cdot |A_R|$.
- No middle arcs cross from $A_L$ to $B_R$.
Thus $c(A, B) = |B_L| + |A_R| = |C^*|$, so $|M^*| = |f^*| = c(A, B) = |C^*|$. Since every vertex cover must have size at least $|M^*|$ (no vertex can cover two matching edges), $C^* = (L \setminus A) \cup (R \cap A)$ is a minimum vertex cover. $\blacksquare$

> **Corollary 13.2 (Hall's Marriage Theorem, 1935).**  
> A bipartite graph $G = (L \cup R, E)$ admits a matching saturating all vertices of $L$ (size $|L|$) if and only if $|N(S)| \ge |S|$ for every subset $S \subseteq L$, where $N(S) = \{v \in R : \exists u \in S, (u, v) \in E\}$.

**Proof.** $(\implies)$ Immediate since each $u \in S$ must be matched to a distinct neighbor in $N(S)$. $(\impliedby)$ By König's Theorem, let $C = B_L \cup A_R$ be a minimum vertex cover. Setting $S = A_L = L \setminus B_L$, no edge connects $A_L$ to $B_R$, so $N(A_L) \subseteq A_R$. By Hall's condition, $|A_R| \ge |N(A_L)| \ge |A_L|$, so $|M^*| = |C| = |B_L| + |A_R| \ge |B_L| + |A_L| = |L|$. $\blacksquare$

### 13.2 Edge-Disjoint and Vertex-Disjoint Paths (Menger's Theorems, 1927)

1. **Directed Edge-Disjoint Paths**: Given a directed graph $G = (V, E)$ and vertices $s, t$, assign every arc $e \in E$ capacity $c(e) = 1$. Any integral flow $f$ of value $k$ decomposes into $k$ edge-disjoint directed $s$-$t$ paths (plus optional cycles, which can be stripped). By Max-Flow Min-Cut, the maximum number of edge-disjoint $s$-$t$ paths equals the minimum number of edges whose removal disconnects $s$ from $t$.
2. **Undirected Edge-Disjoint Paths** (e.g., FIUBA `6_networkFlow` Exercise 10 & Exercise 13 *"Los hijos de Carlos"*): Replace each undirected edge $\{u, v\}$ with two directed arcs $(u, v)$ and $(v, u)$ each of capacity $1$. Why can a maximum flow not use both $(u, v)$ and $(v, u)$ simultaneously? Even if an intermediate flow pushed $1$ unit on $(u, v)$ and $1$ unit on $(v, u)$, they cancel out to $0$ net flow between $u$ and $v$, so replacing $f(u, v) \leftarrow f(u, v) - \min(f(u,v), f(v,u))$ and $f(v, u) \leftarrow f(v, u) - \min(f(u,v), f(v,u))$ preserves flow conservation at every vertex and leaves $|f|$ unchanged!
3. **Vertex-Disjoint Paths & Vertex Capacities (Vertex Splitting)** (e.g., FIUBA `6_networkFlow` Exercise 16 *"Satellites"* and Parcial 2 *"Scaloni's Pressing"* / *"Grid Escape"*):  
   Suppose each internal vertex $v \in V \setminus \{s, t\}$ has a vertex capacity $c(v)$ (equal to $1$ for vertex-disjoint paths). Construct a split network $G_{\text{split}}$ by replacing every $v \in V \setminus \{s, t\}$ with two vertices $v_{\text{in}}$ and $v_{\text{out}}$ joined by a directed **internal arc** $(v_{\text{in}}, v_{\text{out}})$ of capacity $c(v)$:
   - Every original incoming arc $(u, v) \in E$ becomes $(u_{\text{out}}, v_{\text{in}})$ of capacity $\infty$ (or $c(u,v)$).
   - Every original outgoing arc $(v, w) \in E$ becomes $(v_{\text{out}}, w_{\text{in}})$ of capacity $\infty$ (or $c(v,w)$).
   By Max-Flow Min-Cut on $G_{\text{split}}$, the maximum number of internally vertex-disjoint $s$-$t$ paths equals the minimum number of internal vertices whose removal disconnects $s$ from $t$ (**Menger's Vertex Theorem**).

### 13.3 Project Selection (Maximum Weight Closure)

Suppose we have $n$ candidate projects $V = \{1, \dots, n\}$. Each project $i$ has a net profit $p_i \in \mathbb{Z}$ (where $p_i > 0$ for lucrative projects and $p_i < 0$ for costly infrastructure/prerequisites). A directed dependency $(i, j) \in D$ means: **if project $i$ is selected, project $j$ must also be selected**.
A subset $S \subseteq V$ is a **feasible closure** if $(i \in S \text{ and } (i, j) \in D) \implies j \in S$. We seek a closure $S$ maximizing $\sum_{i \in S} p_i$.

**Min-Cut Reduction**:
Let $P^+ = \sum_{i : p_i > 0} p_i$ be the sum of all positive profits. Construct $\mathcal{N}$ with source $s$, sink $t$, and project vertices $1, \dots, n$:
1. For each project $i$ with $p_i > 0$, add arc $(s, i)$ with capacity $p_i$.
2. For each project $j$ with $p_j < 0$, add arc $(j, t)$ with capacity $-p_j = |p_j|$.
3. For each dependency $(i, j) \in D$, add arc $(i, j)$ with capacity $\infty$ (or $P^+ + 1$).

> **Theorem 13.3 (Correctness of Project Selection via Min-Cut).**  
> An $s$-$t$ cut $(A, B) = (\{s\} \cup S, \{t\} \cup (V \setminus S))$ has finite capacity $c(A, B) \le P^+$ if and only if $S$ is a feasible closure. Moreover, its capacity is
> $$c(A, B) = P^+ - \sum_{i \in S} p_i.$$
> Therefore, minimizing $c(A, B)$ is equivalent to maximizing the net profit $\sum_{i \in S} p_i = P^+ - c(A^*, B^*)$.

**Proof.** A cut $(\{s\} \cup S, \{t\} \cup (V \setminus S))$ has finite capacity if and only if no dependency arc $(i, j) \in D$ of capacity $\infty$ crosses from $i \in S$ to $j \notin S$—which is the exact definition of $S$ being a feasible closure! For any feasible closure $S$, the forward arcs crossing the cut are:
- $(s, i)$ for positive-profit projects *not* chosen ($i \notin S, p_i > 0$), contributing $\sum_{i \notin S, p_i > 0} p_i$, and
- $(j, t)$ for negative-profit projects *chosen* ($j \in S, p_j < 0$), contributing $\sum_{j \in S, p_j < 0} (-p_j)$.
Summing these two terms gives:
$$c(A, B) = \sum_{i \notin S,\, p_i > 0} p_i + \sum_{j \in S,\, p_j < 0} (-p_j) = \left(P^+ - \sum_{i \in S,\, p_i > 0} p_i\right) - \sum_{j \in S,\, p_j < 0} p_j = P^+ - \sum_{i \in S} p_i. \quad \blacksquare$$

### 13.4 Baseball Elimination (Schwartz, 1966)

Suppose team $z$ currently has $w_z$ wins and $r_z$ games remaining. Even if team $z$ wins all $r_z$ remaining games, its final win total is at most $W = w_z + r_z$. For every other team $i \ne z$ (with current wins $w_i$) and every pair $\{i, j\}$ of other teams (with $g_{ij}$ games remaining between $i$ and $j$), can the remaining season play out so that no team $i$ finishes with strictly more than $W$ wins?
- If $w_i > W$ for some $i$, team $z$ is trivially eliminated.
- Otherwise, construct a flow network with source $s$, sink $t$, a **game node** $u_{ij}$ for each pair $\{i, j\}$ ($i, j \ne z$), and a **team node** $v_i$ for each team $i \ne z$:
  1. Arc $(s, u_{ij})$ with capacity $g_{ij}$ (every remaining game between $i$ and $j$ must produce 1 win).
  2. Arcs $(u_{ij}, v_i)$ and $(u_{ij}, v_j)$ with capacity $\infty$ (the win goes to either $i$ or $j$).
  3. Arc $(v_i, t)$ with capacity $W - w_i$ (team $i$ can win at most $W - w_i$ more games without surpassing $W$).
Team $z$ is **not eliminated** if and only if the maximum flow saturates all arcs leaving $s$ ($|f^*| = \sum_{i < j} g_{ij}$). If $|f^*| < \sum_{i < j} g_{ij}$, the reachable team subset $R = \{i : v_i \in A^*\}$ in the minimum cut $(A^*, B^*)$ forms an **elimination certificate** whose average final wins $\frac{\sum_{i \in R} w_i + \sum_{i,j \in R} g_{ij}}{|R|} > W$ mathematically guarantees that at least one team in $R$ will exceed $W$ wins!

### 13.5 Circulations with Node Demands and Edge Lower Bounds

In many logistics and scheduling problems (e.g., FIUBA `16 - Aplicaciones de Redes de Flujo` Airline Scheduling and Survey Design), every node $v \in V$ has a prescribed demand $d(v) \in \mathbb{Z}$ ($d(v) > 0$ for a consumer/sink, $d(v) < 0$ for a producer/source, $d(v) = 0$ for transshipment) and every arc $e \in E$ has both a **lower bound** $L(e)$ and an **upper bound** $C(e)$:
$$L(e) \le f(e) \le C(e) \quad \forall e \in E, \qquad f^{\text{in}}(v) - f^{\text{out}}(v) = d(v) \quad \forall v \in V.$$
Clearly, summing the conservation equation over all $v \in V$ yields $\sum_{v \in V} d(v) = 0$ as a necessary condition.

**Two-Step Reduction to Standard Max-Flow**:
1. **Eliminate Lower Bounds ($L(e) \to 0$)**: Write $f(e) = L(e) + f'(e)$, where $0 \le f'(e) \le C'(e) \triangleq C(e) - L(e)$. Substituting into the demand constraint gives:
   $$f'^{\text{in}}(v) - f'^{\text{out}}(v) = d(v) - \sum_{e \in \delta^-(v)} L(e) + \sum_{e \in \delta^+(v)} L(e) \triangleq d'(v).$$
2. **Eliminate Node Demands ($d'(v) \to s^*, t^*$)**: Introduce a super-source $s^*$ and super-sink $t^*$.
   - For every node $v$ with $d'(v) < 0$ (net supply $-d'(v)$), add arc $(s^*, v)$ with capacity $-d'(v)$.
   - For every node $v$ with $d'(v) > 0$ (net demand $d'(v)$), add arc $(v, t^*)$ with capacity $d'(v)$.
   Let $D = \sum_{v : d'(v) > 0} d'(v) = \sum_{v : d'(v) < 0} (-d'(v))$. A feasible circulation exists if and only if the maximum $s^*$-$t^*$ flow in this transformed network has value $|f'^*| = D$.

### 13.6 Minimum-Cost Flow (Cycle-Canceling & Successive Shortest Path)

Suppose each arc $e \in E$ also has a unit shipping cost $a(e) \in \mathbb{Z}$. Among all feasible $s$-$t$ flows of value $F$, we seek one minimizing total cost:
$$\text{Cost}(f) = \sum_{e \in E} a(e) f(e).$$
In the residual graph $G_f$, a forward residual arc $(u, v)$ has cost $+a(u, v)$, whereas a backward residual arc $(v, u)$ has cost **$-a(u, v)$** (since canceling 1 unit of flow on $(u, v)$ saves $a(u, v)$ in cost!).

> **Theorem 13.4 (Negative-Cycle Optimality Criterion — Klein, 1967).**  
> A feasible flow $f$ of value $F$ has minimum cost among all flows of value $F$ if and only if the residual network $G_f$ contains **no directed cycle of negative total cost**.

1. **Klein's Cycle-Canceling Algorithm**: Find any feasible flow $f$ of value $F$ using Max-Flow; while $G_f$ contains a negative-cost cycle $W$ (detected via Bellman-Ford), push $\Delta(W) = \min_{e \in W} c_f(e)$ units of flow around $W$, preserving $|f| = F$ while strictly reducing $\text{Cost}(f)$.
2. **Successive Shortest Path with Johnson Potentials (Edmonds & Karp, 1972; Tomizawa, 1971)**:  
   If $G$ initially has no negative-cost cycles, the empty flow $f_0 = 0$ satisfies Theorem 13.4. If we repeatedly augment flow from $s$ to $t$ along a **minimum-cost (shortest) augmenting path** in $G_f$, induction shows that $G_f$ *never* develops a negative-cost cycle!
   To use **Dijkstra's algorithm** ($O(E \log V)$) instead of Bellman-Ford ($O(VE)$) despite negative backward arc costs $-a(u, v)$, we maintain **Johnson node potentials** $\pi : V \to \mathbb{R}$ and define the **reduced cost** of any residual arc $(u, v) \in E_f$:
   $$a_\pi(u, v) \triangleq a(u, v) + \pi(u) - \pi(v).$$
   Along any $s$-$t$ path $P$, the potentials telescope: $\sum_{(u,v) \in P} a_\pi(u, v) = \sum_{(u,v) \in P} a(u, v) + \pi(s) - \pi(t)$, so shortest paths under $a_\pi$ are identical to shortest paths under $a$. After computing shortest distances $d(v)$ from $s$ in $G_f$ using $a_\pi \ge 0$, updating $\pi'(v) \leftarrow \pi(v) + d(v)$ ensures that every arc on the shortest path has $a_{\pi'}(u, v) = 0$—so its newly created reverse residual arc $(v, u)$ also has $a_{\pi'}(v, u) = -a_{\pi'}(u, v) = 0 \ge 0$!

### 13.7 Time-Expanded Networks & Ford-Fulkerson Temporally Repeated Dynamic Flows

In a **Dynamic Flow Network** $\mathcal{N} = (G=(V,E), c, \tau, s, t)$, each arc $e = (u, v) \in E$ has both a capacity $c(e)$ (maximum units of flow that can enter $e$ per unit time step) and a non-negative integer **transit time** $\tau(e) \in \mathbb{Z}_{\ge 0}$ (flow entering $u$ at time $\theta$ arrives at $v$ at time $\theta + \tau(e)$). Given a discrete time horizon $T \in \mathbb{Z}_{\ge 0}$, the **Maximum Flow Over Time** problem asks for the maximum total flow that can depart $s$ at times $\theta \ge 0$ and arrive at $t$ by time $\le T$.

1. **The Time-Expanded Network $G_T$ (Pseudo-Polynomial)**:  
   Create $T+1$ copies of each vertex: $V_T = \{(v, \theta) : v \in V,\ \theta \in \{0, 1, \dots, T\}\}$.
   - For each arc $e = (u, v) \in E$ and each time $\theta \in \{0, \dots, T - \tau(e)\}$, add a transit arc $((u, \theta), (v, \theta + \tau(e)))$ with capacity $c(e)$.
   - If intermediate node storage (holdover) is allowed, add holdover arcs $((v, \theta), (v, \theta+1))$ of capacity $\infty$ (or $S_v$).
   Solving static Max-Flow on $G_T$ from $s^* \to \{(s, \theta)\}$ to $\{(t, \theta)\} \to t^*$ gives the exact maximum dynamic flow, but $G_T$ has $\Theta(V \cdot T)$ vertices and $\Theta(E \cdot T)$ edges—which is **exponential in the binary encoding of $T$**!

2. **Ford and Fulkerson's Temporally Repeated Flows (1958 — Strongly Polynomial!)**:  
   How can we solve Maximum Flow Over Time when $T = 10^{12}$ without constructing $G_T$?
   Suppose we find a static flow $f$ in $G$ decomposed into simple $s$-$t$ paths $\mathcal{P} = \{P_1, \dots, P_k\}$ with flow rates $f(P_i)$ and transit times $\tau(P_i) = \sum_{e \in P_i} \tau(e) \le T$. If we dispatch $f(P_i)$ units of flow along path $P_i$ at every time step $\theta = 0, 1, \dots, T - \tau(P_i)$, every dispatched packet arrives at $t$ at time $\theta + \tau(P_i) \le T$, never waiting at any intermediate vertex! The total dynamic flow delivered to $t$ by this **temporally repeated flow** is:
   $$\sum_{i=1}^k (T + 1 - \tau(P_i)) f(P_i) = (T + 1)|f| - \sum_{e \in E} \tau(e) f(e).$$
   Notice that maximizing $(T + 1)|f| - \sum_{e \in E} \tau(e) f(e)$ is equivalent to minimizing $\sum_{e \in E} \tau(e) f(e) - (T + 1)|f|$, which is a **single static Minimum-Cost Circulation problem on the original small graph $G$** (with arc costs $\tau(e)$ and a return arc $(t, s)$ of cost $-(T+1)$ and capacity $\infty$)!

> **Theorem 13.5 (Ford & Fulkerson, 1958).**  
> For any single-commodity dynamic flow network $\mathcal{N} = (G, c, \tau, s, t)$ and time horizon $T$, a temporally repeated flow derived from an optimal static minimum-cost circulation on $G$ achieves the **exact maximum flow over time** across $G_T$—and does so in strongly polynomial time with **zero intermediate node storage** ($S_v = 0$ for all $v \notin \{s, t\}$).

> [!WARNING]
> **Scientific Correction to Legacy `teoria/unidad_01`**:  
> Exercise 13 of the legacy `unidad_01_redes_flujo_tiempo_expandidas` falsely claimed that deciding dynamic flow feasibility with zero intermediate storage ($S_v = 0$) requires non-linear "conditional pressure gates" and is uniquely P-complete via a broken gadget. In reality, network flows are strictly linear, and Theorem 13.5 (verified empirically in [`network_flows.py`](../python/network_flows.py#L774-L788)) proves that single-commodity $s$-$t$ maximum flow over time achieves the exact optimum with $S_v = 0$ at all intermediate nodes!

---

## 14. Connections with Other Paradigms and the Research Frontier

1. **Connection to Linear Programming ([`01.05`](../../linear-programming/README.md))**:  
   The Max-Flow Min-Cut Theorem is a special case of **LP Strong Duality**. Because the node-arc incidence matrix $A$ of any directed graph is **totally unimodular** ($\det(B) \in \{0, \pm 1\}$ for every square submatrix $B$), every basic feasible solution of both the primal Max-Flow LP and the dual Min-Cut LP is automatically integral.
2. **Connection to Reductions & Complexity ([`01.07`](../../reductions-and-complexity/README.md))**:  
   While Maximum Flow, Minimum Cut, Bipartite Matching, and Minimum-Cost Circulation all lie in $\text{P}$, tiny variations cross the boundary into $\text{NP}$-completeness:
   - Adding a second commodity with integer demands (**2-Commodity Integral Flow**) or edge-disjoint paths for $k$ terminal pairs is $\text{NP}$-complete.
   - Finding a **Maximum Cut** (`MAX-CUT`) instead of a Minimum Cut is $\text{NP}$-hard.
   - Finding a Minimum-Cost Flow where each used arc incurs a fixed setup cost (**Fixed-Charge Network Flow**) is $\text{NP}$-hard.
3. **Bridge to Stage 02 (`02.05`) and Stage 04 (Almost-Linear Time $O(m^{1+o(1)})$ Flows)**:  
   For five decades after Dinic (1970) and Goldberg-Tarjan (1988), breaking the $O(m \sqrt{n})$ barrier for general sparse graphs required continuous optimization: **Spielman and Teng (2004)** introduced Laplacian solvers for electrical flows, **Madry (2013)** broke $O(m^{3/2})$ for unit-capacity max-flow ($O(m^{10/7})$), and finally **Chen, Kyng, Liu, Peng, Probst Gutenberg, and Sachdeva (FOCS 2022)** combined an $\ell_1$-Interior Point Method with dynamic min-ratio cycle data structures to solve exact Minimum-Cost Flow (and hence Max-Flow, Bipartite Matching, and Negative-Weight SSSP) in **$O(m^{1+o(1)} \log U \log C)$ almost-linear time**.

---

## 15. Self-Assessment Checkpoints & Research Extensions

Test your conceptual understanding before opening the answers below or starting [`../exercises/problems.md`](../exercises/problems.md).

<details>
<summary><strong>Checkpoint 1: If we add a constant K > 0 to the capacity of every arc in a flow network, does the minimum s-t cut stay the same?</strong></summary>

**No!** The capacity of a cut $(A, B)$ is $\sum_{e \in \delta^+(A)} c(e)$. Adding $K$ to every arc increases $c(A, B)$ by $K \cdot |\delta^+(A)|$, which penalizes cuts with many crossing arcs. For example, compare a cut $(A_1, B_1)$ consisting of two arcs of capacity $1$ ($c = 2$) against a cut $(A_2, B_2)$ consisting of one arc of capacity $3$ ($c = 3$). Originally $(A_1, B_1)$ is the unique minimum cut ($2 < 3$). After adding $K = 2$ to every arc, $c'(A_1, B_1) = 2 \times (1+2) = 6$, while $c'(A_2, B_2) = 1 \times (3+2) = 5$, so $(A_2, B_2)$ becomes the minimum cut! (By contrast, *multiplying* every capacity by $K > 0$ preserves all minimum cuts.)
</details>

<details>
<summary><strong>Checkpoint 2: Why must backward edges in the residual network of Min-Cost Flow be assigned cost -a(u, v) instead of +a(u, v) or 0?</strong></summary>

When $f(u, v) > 0$, we have already paid $a(u, v) \cdot f(u, v)$ in the objective function $\sum_{e \in E} a(e) f(e)$. Pushing $\Delta$ units of flow along the backward residual arc $(v, u) \in E_f$ *decreases* $f(u, v)$ to $f(u, v) - \Delta$, which changes the total cost by $a(u, v)(f(u, v) - \Delta) - a(u, v)f(u, v) = -\Delta \cdot a(u, v)$. Assigning $c_{\text{cost}}(v, u) = -a(u, v)$ ensures that the cost of any augmenting path or cycle in $G_f$ equals the exact net change in the global objective function $\text{Cost}(f') - \text{Cost}(f)$.
</details>

<details>
<summary><strong>Checkpoint 3: In Dinic's algorithm, why is it safe to advance the current-arc pointer ptr[u] and never reset it until the next BFS phase?</strong></summary>

The level graph $L_f$ is a DAG containing only edges $(u, v)$ with $\text{level}[v] = \text{level}[u] + 1$. During a single phase, DFS only saturates edges in $L_f$; any newly created reverse residual edge $(v, u)$ goes from level $k+1$ to level $k$, so it does **not** belong to $L_f$ (it points backward in levels). Therefore, $L_f$ only loses edges during a phase and never gains new edges. Once DFS determines that no $s$-$t$ path in $L_f$ can use `adj[u][ptr[u]]`, that arc can never become part of a valid $s$-$t$ path in $L_f$ later in the same phase.
</details>
