# Network Flows — Complete Solutions (`solutions.md`)

**Module**: `01.06` — Network Flows  
**Companion Problem Set**: [`problems.md`](problems.md)  
**Distribution**: Level 0 (1), Level 1 (1), Level 2 (5), Level 4 (5), Level 5 (3). Total = 15 exercises.

---

## Level 0 — Foundational Mechanics & Traces

### Solution 1: Residual Network Construction & Min-Cut Extraction

#### 1. Residual Capacities for Initial Flow
Initial flow:
- $f(s, a) = 4, f(a, c) = 4, f(c, t) = 4$
- $f(s, b) = 6, f(b, d) = 6, f(d, t) = 6$
All other arc flows are 0. Net initial flow value: $|f| = 4 + 6 = 10$.

Residual capacities $c_f(u, v) = c(u, v) - f(u, v)$ (forward) and $c_f(v, u) = f(u, v)$ (backward):
- Arc $(s, a)$: $c_f(s, a) = 10 - 4 = 6$, $c_f(a, s) = 4$.
- Arc $(s, b)$: $c_f(s, b) = 10 - 6 = 4$, $c_f(b, s) = 6$.
- Arc $(a, b)$: $c_f(a, b) = 2 - 0 = 2$, $c_f(b, a) = 0$.
- Arc $(a, c)$: $c_f(a, c) = 4 - 4 = 0$ (saturated), $c_f(c, a) = 4$.
- Arc $(a, d)$: $c_f(a, d) = 8 - 0 = 8$, $c_f(d, a) = 0$.
- Arc $(b, d)$: $c_f(b, d) = 9 - 6 = 3$, $c_f(d, b) = 6$.
- Arc $(c, t)$: $c_f(c, t) = 10 - 4 = 6$, $c_f(t, c) = 4$.
- Arc $(d, c)$: $c_f(d, c) = 6 - 0 = 6$, $c_f(c, d) = 0$.
- Arc $(d, t)$: $c_f(d, t) = 10 - 6 = 4$, $c_f(t, d) = 6$.

#### 2. Shortest Augmenting Path (BFS)
Starting BFS from $s$:
- Distance 1: $a$ (via $(s, a)$, cap 6), $b$ (via $(s, b)$, cap 4).
- Distance 2 from $a$: $d$ (via $(a, d)$, cap 8), $b$ (via $(a, b)$, cap 2).
- Distance 2 from $b$: $d$ (via $(b, d)$, cap 3).
- Distance 3 from $d$: $t$ (via $(d, t)$, cap 4), $c$ (via $(d, c)$, cap 6).
Shortest $s$-$t$ path in $G_f$:
$$P_1 = s \to a \to d \to t$$
Bottleneck capacity:
$$\Delta_1 = \min(c_f(s, a), c_f(a, d), c_f(d, t)) = \min(6, 8, 4) = 4$$
Augmenting along $P_1$ pushes 4 units:
- $f(s, a) = 4 + 4 = 8$
- $f(a, d) = 0 + 4 = 4$
- $f(d, t) = 6 + 4 = 10$ (saturated)
Current flow: $|f| = 10 + 4 = 14$.

#### 3. Subsequent Augmentations & Max-Flow Termination
Update residual network after $P_1$:
- $c_f(d, t) = 0$, $c_f(s, a) = 2$, $c_f(a, d) = 4$.
Run BFS again:
- Path $P_2 = s \to b \to d \to c \to t$:
  - $c_f(s, b) = 4$
  - $c_f(b, d) = 3$
  - $c_f(d, c) = 6$
  - $c_f(c, t) = 6$
  - Bottleneck $\Delta_2 = \min(4, 3, 6, 6) = 3$.
  Augmenting 3 units along $P_2$:
  - $f(s, b) = 6 + 3 = 9$
  - $f(b, d) = 6 + 3 = 9$ (saturated)
  - $f(d, c) = 0 + 3 = 3$
  - $f(c, t) = 4 + 3 = 7$
  Current flow: $|f| = 14 + 3 = 17$.
Run BFS again:
- Path $P_3 = s \to a \to d \to c \to t$:
  - $c_f(s, a) = 2$
  - $c_f(a, d) = 4$
  - $c_f(d, c) = 3$
  - $c_f(c, t) = 3$
  - Bottleneck $\Delta_3 = \min(2, 4, 3, 3) = 2$.
  Augmenting 2 units along $P_3$:
  - $f(s, a) = 8 + 2 = 10$ (saturated)
  - $f(a, d) = 4 + 2 = 6$
  - $f(d, c) = 3 + 2 = 5$
  - $f(c, t) = 7 + 2 = 9$
  Current flow: $|f| = 17 + 2 = 19$.
Run BFS again:
- From $s$, the only outgoing residual arc is $(s, b)$ with capacity $10 - 9 = 1$.
- From $b$, the only available residual arc is $(b, d)$, but $(b, d)$ is saturated ($c_f(b, d) = 0$).
- Backward arc $(b, a)$: $f(a, b) = 0$, so $c_f(b, a) = 0$.
- Path $P_4 = s \to b \to d$? No, $(b, d)$ is saturated.
Wait, what about $(s, b)$ cap 1, and $f(a, b) = 0$. Can we reach any other vertex?
Residual arcs from $b$: only $(b, s)$ cap 9. No other arcs have positive residual capacity.
Thus, no augmenting path from $s$ to $t$ exists!
Maximum flow value: $|f^*| = \mathbf{19}$.

#### 4. Min-Cut Extraction
Find reachable vertices from $s$ in $G_{f^*}$:
- $s$ is reachable.
- From $s$, via $(s, b)$ (residual capacity 1), vertex $b$ is reachable.
- From $b$, no outgoing residual arcs lead to unvisited vertices.
Thus:
$$S = \{s, b\}, \quad T = V \setminus S = \{a, c, d, t\}$$
Cut arcs crossing from $S$ to $T$:
- $(s, a)$: capacity 10.
- $(b, d)$: capacity 9.
Total cut capacity:
$$c(S, T) = c(s, a) + c(b, d) = 10 + 9 = \mathbf{19}$$
$|f^*| = c(S, T) = 19$. The Max-Flow Min-Cut Theorem is verified. $\blacksquare$

```python
from collections import deque, defaultdict

def verify_edmonds_karp_trace() -> None:
    caps = {
        ("s", "a"): 10, ("s", "b"): 10, ("a", "b"): 2,
        ("a", "c"): 4, ("a", "d"): 8, ("b", "d"): 9,
        ("c", "t"): 10, ("d", "c"): 6, ("d", "t"): 10,
    }
    adj: dict[str, list[str]] = defaultdict(list)
    res: dict[tuple[str, str], int] = defaultdict(int)
    for (u, v), c in caps.items():
        adj[u].append(v)
        adj[v].append(u)
        res[(u, v)] = c

    flow_val = 0
    while True:
        parent: dict[str, str | None] = {"s": None}
        q = deque(["s"])
        while q and "t" not in parent:
            u = q.popleft()
            for v in sorted(adj[u]):
                if v not in parent and res[(u, v)] > 0:
                    parent[v] = u
                    q.append(v)
        if "t" not in parent:
            break
        bottleneck = 10 ** 9
        cur = "t"
        while cur != "s":
            p = parent[cur]
            assert p is not None
            bottleneck = min(bottleneck, res[(p, cur)])
            cur = p
        cur = "t"
        while cur != "s":
            p = parent[cur]
            assert p is not None
            res[(p, cur)] -= bottleneck
            res[(cur, p)] += bottleneck
            cur = p
        flow_val += bottleneck

    assert flow_val == 19
    # Min-cut S via BFS in final residual network
    S = {"s"}
    q = deque(["s"])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in S and res[(u, v)] > 0:
                S.add(v)
                q.append(v)
    assert S == {"s", "b"}
    cut_cap = sum(c for (u, v), c in caps.items() if u in S and v not in S)
    assert cut_cap == flow_val == 19

if __name__ == "__main__":
    verify_edmonds_karp_trace()
```

---

## Level 1 — Standard Baseline Implementation & Sensitivity

### Solution 2: Bounded-Degree Bipartite Allocation & Sensitivity Updates

#### 1. Flow Network Construction
Construct directed graph $\mathcal{N} = (V', E', s, t)$:
- Vertices: $\{s, t\} \cup \{ D_1, \dots, D_n \} \cup \{ C_1, \dots, C_m \}$.
- Arcs & Capacities:
  1. $s \to D_i$ with capacity $d_i$ for all $i \in \{1, \dots, n\}$ (doctor shift budget).
  2. $D_i \to C_j$ with capacity 1 for all $(i, j) \in E_{\text{qual}}$ (qualification).
  3. $C_j \to t$ with capacity $U_j$ for all $j \in \{1, \dots, m\}$ (clinic max demand).

To enforce lower bounds $L_j$: clinic demands can be verified by checking if the net flow into $C_j$ satisfies $f(C_j, t) \ge L_j$, or modeled as a circulation with lower bounds.

#### 2. Equivalence to Feasible Schedule
By the Integrality Theorem, if capacities are integers, an optimal integral flow $f^*$ exists.
- Because $c(D_i, C_j) = 1$, each doctor works at most 1 shift at clinic $j$.
- Because $c(s, D_i) = d_i$, doctor $i$ is assigned at most $d_i$ total shifts.
- Because $c(C_j, t) = U_j$, clinic $j$ receives at most $U_j$ total shifts.
Assigning doctor $i$ to clinic $j$ whenever $f^*(D_i, C_j) = 1$ gives a valid schedule.

#### 3. Sensitivity: Capacity Increase ($c'(e) = c(e) + 1$)
Let $e = (u, v)$. In the residual network $G_{f^*}$, increase the residual capacity of $(u, v)$ by 1: $c_f(u, v) \leftarrow c_f(u, v) + 1$.
Run a single BFS from $s$ in $G_{f^*}$ to find if an augmenting path exists from $s$ to $t$.
- If no path exists: the flow $f^*$ remains maximum; $|f_{\text{new}}| = |f^*|$.
- If an augmenting path $P$ is found: augment 1 unit along $P$. Because integer capacities increased by 1, the maximum flow can increase by at most 1 unit.
Running time: $O(V + E)$ for one BFS.

#### 4. Sensitivity: Capacity Decrease ($c'(e) = c(e) - 1$)
If $f^*(e) < c(e)$, decreasing capacity by 1 does not violate flow feasibility: $f^*$ remains feasible and maximum.
If $f^*(e) = c(e)$:
1. Set $f(e) \leftarrow f(e) - 1$.
2. This creates a flow deficit of 1 at $u$ (excess flow entering $u$) and 1 at $v$ (deficit entering $v$).
3. To restore conservation, route 1 unit of flow from $u$ back to $s$ in $G_f$, and from $t$ back to $v$ in $G_f$ (or find an augmenting path from $u$ to $v$ in $G_f \setminus \{(u, v)\}$ to bypass $e$).
4. A single BFS/DFS from $u$ to $v$ can find an alternate path in $O(V + E)$ time. If found, reroute the 1 unit; the max flow value is unchanged. If no alternate path exists, push 1 unit from $u$ back to $s$ and from $t$ back to $v$, decreasing max flow by 1.
Total time: $O(V + E)$. $\blacksquare$

---

## Level 2 — Structural Variants & Core Problem Solving

### Solution 3: Edge-Disjoint Paths in Directed Graphs & Menger's Theorem

#### 1. Maximum Flow Formulation
Given directed graph $G = (V, E)$ and vertices $s, t$:
Construct flow network $\mathcal{N} = (V, E, s, t)$ where every directed arc $e \in E$ has unit capacity $c(e) = 1$.

#### 2. Efficiency and Algorithm
Because all capacities are 1, **Dinic's Algorithm** runs in $O(\min(V^{2/3}, E^{1/2}) E)$ time (or Edmonds-Karp in $O(V E^2)$).

#### 3. Proof of Menger's Theorem (Edge Version)
- **Integrality**: The maximum flow $f^*$ in $\mathcal{N}$ is integral. Since $c(e) = 1$, $f^*(e) \in \{0, 1\}$ for all $e \in E$.
- **Flow Decomposition**: Any $0/1$ flow can be decomposed into $k = |f^*|$ edge-disjoint simple $s$-$t$ paths and a set of cycles. Since each edge has $f^*(e) \le 1$, no edge is used by more than one path: the paths are pairwise edge-disjoint.
- **Max-Flow Min-Cut**: By the Max-Flow Min-Cut Theorem, $|f^*| = \min_{(S, T)} c(S, T)$.
  Since all edge capacities are 1, the capacity of cut $(S, T)$ is exactly the number of edges crossing from $S$ to $T$. Removing these edges disconnects $s$ from $t$.
  Thus:
  $$\max (\text{edge-disjoint paths}) = |f^*| = \min (\text{edges disconnecting } s \text{ from } t)$$
This proves Menger's Theorem.

#### 4. Path Extraction Algorithm
1. Initialize an empty path list $\mathcal{P} = []$.
2. While there is an edge $(s, v)$ with $f(s, v) = 1$:
   - Trace a simple path $P$ from $s$ to $t$ using edges with $f(e) = 1$ (guaranteed to exist by conservation).
   - Set $f(e) = 0$ for all $e \in P$.
   - Append $P$ to $\mathcal{P}$.
Total extraction time: $O(V + E)$. $\blacksquare$

```python
from collections import deque, defaultdict

def verify_menger_edge_disjoint_paths() -> None:
    edges = [
        ("s", "a"), ("s", "b"), ("a", "c"), ("b", "c"),
        ("a", "d"), ("b", "d"), ("c", "t"), ("d", "t"),
    ]
    adj: dict[str, list[str]] = defaultdict(list)
    res: dict[tuple[str, str], int] = defaultdict(int)
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
        res[(u, v)] += 1
    max_flow = 0
    while True:
        parent = {"s": None}
        q = deque(["s"])
        while q and "t" not in parent:
            u = q.popleft()
            for v in adj[u]:
                if v not in parent and res[(u, v)] > 0:
                    parent[v] = u
                    q.append(v)
        if "t" not in parent:
            break
        cur = "t"
        while cur != "s":
            p = parent[cur]
            res[(p, cur)] -= 1
            res[(cur, p)] += 1
            cur = p
        max_flow += 1

    # Decompose unit flow into edge-disjoint paths
    used_flow = {(u, v): 1 - res[(u, v)] for (u, v) in edges if res[(u, v)] < 1}
    paths: list[list[str]] = []
    for _ in range(max_flow):
        path = ["s"]
        while path[-1] != "t":
            u = path[-1]
            nxt = next(v for (x, v), f in used_flow.items() if x == u and f > 0)
            used_flow[(u, nxt)] -= 1
            path.append(nxt)
        paths.append(path)
    edge_sets = [{(p[i], p[i + 1]) for i in range(len(p) - 1)} for p in paths]
    assert len(paths) == 2
    assert edge_sets[0].isdisjoint(edge_sets[1])

if __name__ == "__main__":
    verify_menger_edge_disjoint_paths()
```

---

### Solution 4: Vertex-Disjoint Paths via Vertex Splitting

#### 1. Vertex-Splitting Construction
Given directed graph $G = (V, E)$:
Construct $G' = (V', E')$:
1. Vertices:
   - $s$ and $t$ remain intact.
   - For every $v \in V \setminus \{s, t\}$, create two vertices $v_{\text{in}}$ and $v_{\text{out}}$.
2. Directed Arcs and Capacities:
   - For each $v \in V \setminus \{s, t\}$, add internal arc $(v_{\text{in}}, v_{\text{out}})$ with capacity $c(v_{\text{in}}, v_{\text{out}}) = 1$.
   - For each original arc $(s, v) \in E$, add arc $(s, v_{\text{in}})$ with capacity 1 (or $\infty$).
   - For each original arc $(u, t) \in E$, add arc $(u_{\text{out}}, t)$ with capacity 1 (or $\infty$).
   - For each original arc $(u, v) \in E$ ($u, v \notin \{s, t\}$), add arc $(u_{\text{out}}, v_{\text{in}})$ with capacity $\infty$.
   - If $(s, t) \in E$, add arc $(s, t)$ with capacity 1.

#### 2. Capacity Invariants
Any flow of 1 unit passing through vertex $v$ must traverse $(v_{\text{in}}, v_{\text{out}})$.
Since $c(v_{\text{in}}, v_{\text{out}}) = 1$, at most 1 unit of flow can pass through $v$.
By the Integrality Theorem, the maximum flow $f^*$ takes values in $\{0, 1\}$.

#### 3. Equivalence to Internally Vertex-Disjoint Paths
- Any set of $k$ internally vertex-disjoint paths in $G$ translates directly to a valid 0/1 flow of value $k$ in $G'$, because each path visits distinct internal vertices, satisfying all vertex capacities.
- Conversely, decomposing the integral flow $f^*$ in $G'$ into $s$-$t$ paths yields paths that share no internal edges $(v_{\text{in}}, v_{\text{out}})$, meaning they visit distinct intermediate vertices in $G$.

#### 4. Menger's Theorem (Vertex Version)
In $G'$, a minimum cut $(S', T')$ cannot include edges of capacity $\infty$. Therefore, all cut edges must be internal arcs $(v_{\text{in}}, v_{\text{out}})$ (corresponding to vertices in $G$) or $(s, t)$.
The capacity of the min-cut equals the minimum number of vertices whose removal disconnects $s$ from $t$.
Hence:
$$\max (\text{internally vertex-disjoint } s\text{-}t \text{ paths}) = \min (\text{vertex cut separating } s \text{ from } t)$$
$\blacksquare$

---

### Solution 5: Multi-Source Multi-Sink Supply-Demand Feasibility

#### 1. Equivalent Single-Source Single-Sink Network
Given $G = (V, E)$, source supplies $s(u)$ for $u \in S$, and sink demands $d(v)$ for $v \in T$:
Construct $G^* = (V \cup \{s^*, t^*\}, E^*)$ with:
- Arcs $(s^*, u)$ with capacity $s(u)$ for each $u \in S$.
- Arcs $(v, t^*)$ with capacity $d(v)$ for each $v \in T$.
- All original arcs $e \in E$ with capacity $c(e)$.
Total demand: $D = \sum_{v \in T} d(v) = \sum_{u \in S} s(u)$.

#### 2. Feasibility Condition
All demands can be satisfied if and only if the maximum flow in $G^*$ has value $|f^*| = D$:
- If $|f^*| = D$, all edges $(v, t^*)$ must be fully saturated, meaning exactly $d(v)$ net flow reaches each $v \in T$. Symmetrically, all edges $(s^*, u)$ are saturated, supplying exactly $s(u)$.
- Intermediate vertices in $V \setminus (S \cup T)$ have conservation enforced by the flow definition.

#### 3. Generalized Cut Condition
By the Max-Flow Min-Cut Theorem, $|f^*| = D \iff$ every $s^*$-$t^*$ cut in $G^*$ has capacity at least $D$.
Let $(S^*, T^*)$ be an arbitrary cut in $G^*$, where $s^* \in S^*$ and $t^* \in T^*$.
Let $A = S^* \cap V$. Then $V \setminus A = T^* \cap V$.
Arcs crossing the cut $(S^*, T^*)$ are:
1. Arcs $(s^*, u)$ where $u \in (V \setminus A) \cap S$: capacity $\sum_{u \in (V \setminus A) \cap S} s(u)$.
2. Arcs $(v, t^*)$ where $v \in A \cap T$: capacity $\sum_{v \in A \cap T} d(v)$.
3. Arcs $(u, v) \in E$ crossing from $A$ to $V \setminus A$: capacity $c(A, V \setminus A)$.
Total cut capacity:
$$c(S^*, T^*) = c(A, V \setminus A) + \sum_{u \in S \setminus A} s(u) + \sum_{v \in A \cap T} d(v)$$
The condition $c(S^*, T^*) \ge D = \sum_{u \in S} s(u)$ simplifies to:
$$c(A, V \setminus A) + \sum_{v \in A \cap T} d(v) \ge \sum_{u \in S} s(u) - \sum_{u \in S \setminus A} s(u) = \sum_{u \in S \cap A} s(u)$$
$$\iff c(A, V \setminus A) \ge \sum_{v \in A \cap T} d(v) - \sum_{u \in A \cap S} s(u)$$
Every subset $A \subseteq V$ must have sufficient outgoing capacity to export its net demand. $\blacksquare$

---

### Solution 6: Pathological Ford-Fulkerson: Exponential Augmentations & Irrational Divergence

#### 1. Exponential Augmentation Trace
Let $V = \{s, u, v, t\}$ with capacities:
$$c(s, u) = M, \quad c(s, v) = M, \quad c(u, t) = M, \quad c(v, t) = M, \quad c(u, v) = 1$$
where $M = 10^6$.
1. Augment 1 unit along $P_1 = s \to u \to v \to t$ (bottleneck 1 on $(u, v)$).
   Flow on $(u, v)$ becomes 1. Residual arc $(v, u)$ now has capacity 1.
2. Augment 1 unit along $P_2 = s \to v \to u \to t$ (bottleneck 1 on residual arc $(v, u)$).
   Flow on $(u, v)$ is canceled back to 0. Residual arc $(u, v)$ has capacity 1 again.
3. This process repeats: each pair of augmentations pushes exactly 2 units of flow while alternating the direction of the single residual unit on edge $(u, v)$.
Total augmentations required: $2M = 2 \times 10^6$.
Since the input size is $O(\log M)$ bits, the running time is $\Theta(M) = \Theta(2^{\text{input size}})$, which is exponential.

#### 2. Zwick's Irrational Divergence
Let $r = \frac{\sqrt{5} - 1}{2}$. The critical property of $r$ is:
$$r^2 = 1 - r, \quad r^{n+2} = r^n - r^{n+1}$$
Zwick constructed a network with 6 vertices where selecting augmenting paths in a cycling order causes each augmentation to push $r^k$ units of flow.
The total flow pushed after infinite iterations is:
$$|f| = 1 + \sum_{k=1}^\infty r^k = 1 + \frac{r}{1 - r} = 1 + \frac{1}{r} = 1 + \frac{\sqrt{5} + 1}{2} \approx 2.618$$
Yet the capacities of direct paths can support a flow of $M > 100$.
The algorithm runs forever, converging to an arbitrary non-optimal limit!

#### 3. Immunity of Edmonds-Karp and Dinic
- **Edmonds-Karp**: Always chooses the augmenting path with the minimum number of edges (via BFS).
  Each augmentation either increases the distance $d(s, v)$ in $G_f$ or saturates a critical edge. A critical edge cannot become critical again until $d(s, v)$ increases by at least 2.
  Total augmentations are strictly bounded by $O(V E)$, completely independent of capacity values (even irrational).
- **Dinic's Algorithm**: Constructs layered networks and pushes blocking flows, advancing the sink distance in each phase. It halts in at most $V - 1$ phases, taking $O(V^2 E)$ time. $\blacksquare$

---

### Solution 7: Municipal Committee Selection with Quotas

#### 1. Multi-Layer Flow Network Formulation
Construct a 6-layer directed network $\mathcal{N}$:
1. **Layer 0**: Source $s$.
2. **Layer 1 (Political Parties)**: Vertices $P_1, \dots, P_p$.
   Arcs $(s, P_a)$ with capacity $u_a$ (maximum quota for party $a$).
3. **Layer 2 (Applicants)**: For each applicant $i$, create an applicant vertex $A_i$.
   If applicant $i$ belongs to party $P_a$, add arc $(P_a, A_i)$ with capacity 1.
   To ensure each applicant is selected at most once, add arc $(A_i, A'_i)$ with capacity 1.
4. **Layer 3 (Municipal Districts)**: Vertices $D_1, \dots, D_d$.
   If applicant $i$ lives in district $D_b$, add arc $(A'_i, D_b)$ with capacity 1.
5. **Layer 4 (Expertise and District Constraints)**:
   Because each applicant $i$ simultaneously belongs to party $P(i)$, resides in district $D(i)$, and holds expertise $E(i)$, we structure the network as:
   **Refinement**: Construct directed unit-capacity paths for each applicant $i$:
   $$s \to P(i) \to A_i \to A'_i$$
   From $A'_i$, add arc to a joint node $(D(i), E(i))$ or use circulation demands.
   Standard representation:
   - $s \to P_a$ with capacity $u_a$.
   - $P_a \to A_i$ with capacity 1.
   - $A_i \to D_b$ with capacity 1.
   - $D_b \to t$ with lower bound $l_b$ and upper bound $r_b$.
   To enforce simultaneous expertise constraints, make it a circulation with demands or add a parallel flow network.

#### 2. Circulation with Lower and Upper Bounds
To enforce both district bounds $[l_b, r_b]$ and expertise bounds $[m_c, \infty)$:
Model as a circulation where total committee size is fixed to $k$ by an arc $(t, s)$ with lower bound $k$ and upper bound $k$.
All applicant arcs $(A_i, A'_i)$ have capacity $[0, 1]$.

#### 3. Committee Extraction
Compute an integral circulation using the standard reduction from Exercise 8.
The selected committee is:
$$\mathcal{C} = \{ i : f(A_i, A'_i) = 1 \}$$
By integrality and conservation, $|\mathcal{C}| = k$, and all quota bounds are satisfied. $\blacksquare$

---

## Level 4 — Rigorous Mathematical Proofs, Hardness & Invariants

### Solution 8: Circulations with Demands and Lower Bounds (Hoffman's Condition)

#### 1. Offset Transformation
Define offset flow $f'(e) = f(e) - \ell(e)$.
Then:
$$0 \le f'(e) \le c(e) - \ell(e) \triangleq c'(e)$$
Flow conservation requires:
$$\sum_{e \in \delta^+(v)} (\ell(e) + f'(e)) - \sum_{e \in \delta^-(v)} (\ell(e) + f'(e)) = -d(v)$$
$$\sum_{e \in \delta^+(v)} f'(e) - \sum_{e \in \delta^-(v)} f'(e) = -d(v) - \ell^{\text{out}}(v) + \ell^{\text{in}}(v) \triangleq -d'(v)$$
where $d'(v) = d(v) + \ell^{\text{in}}(v) - \ell^{\text{out}}(v)$ is the updated demand.
Notice $\sum_{v \in V} d'(v) = \sum d(v) + \sum \ell^{\text{in}}(v) - \sum \ell^{\text{out}}(v) = 0 + 0 = 0$.

#### 2. Reduction to Standard Max-Flow
Construct $G^* = (V \cup \{s^*, t^*\}, E^*)$:
- For every vertex $v$ with $d'(v) < 0$ (source supply $-d'(v) > 0$): add arc $(s^*, v)$ with capacity $-d'(v)$.
- For every vertex $v$ with $d'(v) > 0$ (sink demand $d'(v)$): add arc $(v, t^*)$ with capacity $d'(v)$.
- For every arc $e \in E$: add arc $e$ with capacity $c'(e) = c(e) - \ell(e)$.
Target flow value: $D^* = \sum_{v: d'(v) > 0} d'(v)$.
A feasible circulation exists if and only if the maximum flow in $G^*$ has value $D^*$.

#### 3. Proof of Hoffman's Circulation Theorem
A maximum flow of value $D^*$ exists iff every $s^*$-$t^*$ cut in $G^*$ has capacity at least $D^*$.
Consider an arbitrary cut $(S^*, T^*)$ where $S^* = \{s^*\} \cup S$ for $S \subseteq V$.
The cut capacity is:
$$c(S^*, T^*) = \sum_{e \in E, u \in S, v \in V \setminus S} c'(e) + \sum_{v \in S: d'(v) > 0} d'(v) + \sum_{u \in V \setminus S: d'(u) < 0} (-d'(u))$$
The condition $c(S^*, T^*) \ge D^* = \sum_{v \in V: d'(v) > 0} d'(v)$ simplifies to:
$$\sum_{e \in \delta^+(S)} (c(e) - \ell(e)) \ge \sum_{v \in S} d'(v) = \sum_{v \in S} (d(v) + \ell^{\text{in}}(v) - \ell^{\text{out}}(v))$$
Using $\sum_{v \in S} (\ell^{\text{in}}(v) - \ell^{\text{out}}(v)) = \sum_{e \in \delta^-(S)} \ell(e) - \sum_{e \in \delta^+(S)} \ell(e)$:
$$\sum_{e \in \delta^+(S)} c(e) - \sum_{e \in \delta^+(S)} \ell(e) \ge \sum_{v \in S} d(v) + \sum_{e \in \delta^-(S)} \ell(e) - \sum_{e \in \delta^+(S)} \ell(e)$$
$$\iff \sum_{e \in \delta^-(S)} c(e) \ge \sum_{e \in \delta^+(S)} \ell(e) + \sum_{v \in S} d(v)$$
This completes the proof of Hoffman's Circulation Theorem. $\blacksquare$

```python
from collections import deque, defaultdict

def verify_circulation_with_lower_bounds() -> None:
    # 3-cycle A->B->C->A with lower bounds [2, 1, 3], capacities [5, 4, 6], demands [0, 0, 0]
    arcs = [("A", "B", 2, 5), ("B", "C", 1, 4), ("C", "A", 3, 6)]
    demands = {"A": 0, "B": 0, "C": 0}
    d_prime = dict(demands)
    adj: dict[str, list[str]] = defaultdict(list)
    res: dict[tuple[str, str], int] = defaultdict(int)
    for u, v, lo, hi in arcs:
        d_prime[u] += lo
        d_prime[v] -= lo
        adj[u].append(v)
        adj[v].append(u)
        res[(u, v)] += hi - lo

    total_req = 0
    for node, dv in d_prime.items():
        if dv < 0:
            adj["s*"].append(node)
            adj[node].append("s*")
            res[("s*", node)] = -dv
            total_req += -dv
        elif dv > 0:
            adj[node].append("t*")
            adj["t*"].append(node)
            res[(node, "t*")] = dv

    flow = 0
    while True:
        parent = {"s*": None}
        q = deque(["s*"])
        while q and "t*" not in parent:
            u = q.popleft()
            for v in adj[u]:
                if v not in parent and res[(u, v)] > 0:
                    parent[v] = u
                    q.append(v)
        if "t*" not in parent:
            break
        b = 10 ** 9
        cur = "t*"
        while cur != "s*":
            p = parent[cur]
            b = min(b, res[(p, cur)])
            cur = p
        cur = "t*"
        while cur != "s*":
            p = parent[cur]
            res[(p, cur)] -= b
            res[(cur, p)] += b
            cur = p
        flow += b
    assert flow == total_req
    # Recover circulation f(e) = lo + f'(e) and verify conservation & bounds
    actual_f = {(u, v): lo + (hi - lo - res[(u, v)]) for u, v, lo, hi in arcs}
    for u, v, lo, hi in arcs:
        assert lo <= actual_f[(u, v)] <= hi
    for node in ["A", "B", "C"]:
        in_f = sum(val for (u, v), val in actual_f.items() if v == node)
        out_f = sum(val for (u, v), val in actual_f.items() if u == node)
        assert in_f - out_f == demands[node]

if __name__ == "__main__":
    verify_circulation_with_lower_bounds()
```

---

### Solution 9: Constructive Proof of König's Theorem & Exact Bipartite Vertex Cover

#### 1. Cut Partition Definitions
Network $\mathcal{N}$: $s \to L$ (cap 1), $L \to R$ (cap $\infty$ for edges in $E$), $R \to t$ (cap 1).
Let $(S, T)$ be a minimum $s$-$t$ cut.
Let $L_S = L \cap S, L_T = L \cap T, R_S = R \cap S, R_T = R \cap T$.

#### 2. Cut Capacity Formula
The arcs crossing from $S$ to $T$ are:
1. Arcs $(s, u)$ for $u \in L_T$: each has capacity 1. Sum = $|L_T|$.
2. Arcs $(v, t)$ for $v \in R_S$: each has capacity 1. Sum = $|R_S|$.
3. Arcs $(u, v)$ for $u \in L_S, v \in R_T$: each has capacity $\infty$.
Because $(S, T)$ is a minimum cut and the finite cut $(\{s\}, V' \setminus \{s\})$ has capacity $|L| < \infty$, the capacity $c(S, T)$ must be finite.
Therefore, there can be **no arcs** from $L_S$ to $R_T$:
$$c(S, T) = |L_T| + |R_S|$$

#### 3. Validity of Vertex Cover $C^* = L_T \cup R_S$
Suppose for contradiction that $C^* = L_T \cup R_S$ does not cover an edge $(u, v) \in E$ (where $u \in L, v \in R$).
Then $u \notin L_T \implies u \in L_S$.
And $v \notin R_S \implies v \in R_T$.
Thus edge $(u, v)$ connects $u \in L_S$ to $v \in R_T$.
But we proved in step 2 that no edge exists between $L_S$ and $R_T$ (since that would give $c(S, T) = \infty$).
Contradiction! Therefore, $C^* = L_T \cup R_S$ is a valid vertex cover of $G$.

#### 4. König's Theorem
The size of vertex cover $C^*$ is $|C^*| = |L_T| + |R_S| = c(S, T)$.
By the Max-Flow Min-Cut Theorem:
$$c(S, T) = |f^*|$$
By the Integrality Theorem and Flow Decomposition, $|f^*|$ equals the size of the maximum matching $|M^*|$.
Since any vertex cover must have size at least the size of any matching ($|\text{VC}| \ge |M|$):
$$|M^*| \le |\text{VC}^*| \le |C^*| = c(S, T) = |f^*| = |M^*|$$
Thus $|M^*| = |\text{VC}^*|$. $\blacksquare$

#### 5. Weighted Extension
Set $c(s, u) = w(u)$ for $u \in L$ and $c(v, t) = w(v)$ for $v \in R$.
The min-cut capacity is $\sum_{u \in L_T} w(u) + \sum_{v \in R_S} w(v) = w(C^*)$, which computes the exact minimum-weight vertex cover in polynomial time.

```python
from collections import deque, defaultdict

def verify_konig_bipartite_vc() -> None:
    L = ["u1", "u2", "u3", "u4"]
    R = ["v1", "v2", "v3", "v4"]
    edges = [("u1", "v1"), ("u1", "v2"), ("u2", "v2"), ("u3", "v2"), ("u4", "v3"), ("u4", "v4")]
    INF = 10 ** 6
    adj: dict[str, list[str]] = defaultdict(list)
    res: dict[tuple[str, str], int] = defaultdict(int)
    for u in L:
        adj["s"].append(u); adj[u].append("s"); res[("s", u)] = 1
    for v in R:
        adj[v].append("t"); adj["t"].append(v); res[(v, "t")] = 1
    for u, v in edges:
        adj[u].append(v); adj[v].append(u); res[(u, v)] = INF

    matching_size = 0
    while True:
        parent = {"s": None}
        q = deque(["s"])
        while q and "t" not in parent:
            x = q.popleft()
            for y in adj[x]:
                if y not in parent and res[(x, y)] > 0:
                    parent[y] = x
                    q.append(y)
        if "t" not in parent:
            break
        cur = "t"
        while cur != "s":
            p = parent[cur]
            res[(p, cur)] -= 1
            res[(cur, p)] += 1
            cur = p
        matching_size += 1

    S = {"s"}
    q = deque(["s"])
    while q:
        x = q.popleft()
        for y in adj[x]:
            if y not in S and res[(x, y)] > 0:
                S.add(y)
                q.append(y)
    vc = [u for u in L if u not in S] + [v for v in R if v in S]
    assert len(vc) == matching_size == 3
    assert all(u in vc or v in vc for u, v in edges)

if __name__ == "__main__":
    verify_konig_bipartite_vc()
```

---

### Solution 10: Project Selection (Maximum Weight Closure) via Min-Cut Duality

#### 1. Valid Closure Property
Let $(S, T)$ be any $s$-$t$ cut with finite capacity.
Suppose $A = S \setminus \{s\}$ is not a closure.
Then there exists $i \in A$ and $j \notin A$ such that $(i, j) \in E_{\text{dep}}$.
In the flow network, $(i, j)$ has capacity $\infty$.
Since $i \in S$ and $j \in T$, the arc $(i, j)$ crosses the cut from $S$ to $T$, so $c(S, T) \ge \infty$, contradicting that $(S, T)$ has finite capacity.
Therefore, $A$ must be a valid closure.

#### 2. Cut Capacity Derivation
Let $P^+ = \{ i \in P : p_i > 0 \}$ and $P^- = \{ j \in P : p_j < 0 \}$.
The arcs crossing cut $(S, T)$ with finite capacity are:
1. Arcs $(s, i)$ where $i \in P^+ \cap T$: capacity $p_i$.
2. Arcs $(j, t)$ where $j \in P^- \cap S$: capacity $-p_j$.
Therefore:
$$c(S, T) = \sum_{i \in P^+ \cap T} p_i + \sum_{j \in P^- \cap S} (-p_j)$$
Add and subtract $\sum_{i \in P^+ \cap S} p_i$:
$$c(S, T) = \left( \sum_{i \in P^+ \cap T} p_i + \sum_{i \in P^+ \cap S} p_i \right) - \sum_{i \in P^+ \cap S} p_i - \sum_{j \in P^- \cap S} p_j$$
Notice that the first term is the total positive profit available:
$$C = \sum_{i \in P^+} p_i$$
The remaining terms represent the net profit of the selected closure $A = S \setminus \{s\}$:
$$\sum_{i \in A} p_i = \sum_{i \in P^+ \cap S} p_i + \sum_{j \in P^- \cap S} p_j$$
Therefore:
$$c(S, T) = C - \sum_{i \in A} p_i \iff \sum_{i \in A} p_i = C - c(S, T)$$

#### 3. Conclusion
Because $C = \sum_{i \in P^+} p_i$ is a fixed constant, maximizing the net profit $\sum_{i \in A} p_i$ is mathematically identical to minimizing the cut capacity $c(S, T)$.
The minimum cut in $\mathcal{N}$ yields the exact maximum-weight closure in polynomial time. $\blacksquare$

```python
from collections import deque, defaultdict

def verify_project_selection_closure() -> None:
    profits = {"p1": 10, "p2": -6, "p3": 8, "p4": -9, "p5": 4}
    deps = [("p1", "p2"), ("p3", "p2"), ("p3", "p4"), ("p5", "p4")]
    INF = 10 ** 6
    adj: dict[str, list[str]] = defaultdict(list)
    res: dict[tuple[str, str], int] = defaultdict(int)
    C = 0
    for p, val in profits.items():
        if val > 0:
            C += val
            adj["s"].append(p); adj[p].append("s"); res[("s", p)] = val
        elif val < 0:
            adj[p].append("t"); adj["t"].append(p); res[(p, "t")] = -val
    for u, v in deps:
        adj[u].append(v); adj[v].append(u); res[(u, v)] = INF

    min_cut = 0
    while True:
        parent = {"s": None}
        q = deque(["s"])
        while q and "t" not in parent:
            x = q.popleft()
            for y in adj[x]:
                if y not in parent and res[(x, y)] > 0:
                    parent[y] = x
                    q.append(y)
        if "t" not in parent:
            break
        b = INF
        cur = "t"
        while cur != "s":
            p = parent[cur]
            b = min(b, res[(p, cur)])
            cur = p
        cur = "t"
        while cur != "s":
            p = parent[cur]
            res[(p, cur)] -= b
            res[(cur, p)] += b
            cur = p
        min_cut += b

    S = {"s"}
    q = deque(["s"])
    while q:
        x = q.popleft()
        for y in adj[x]:
            if y not in S and res[(x, y)] > 0:
                S.add(y)
                q.append(y)
    selected = S - {"s"}
    assert all((u not in selected) or (v in selected) for u, v in deps)
    net_profit = sum(profits[p] for p in selected)
    assert selected == {"p1", "p2", "p3", "p4", "p5"}
    assert net_profit == C - min_cut == 7

if __name__ == "__main__":
    verify_project_selection_closure()
```

---

### Solution 11: Baseball Elimination and Certificate of Elimination

#### 1. Saturation Condition
Total potential games remaining among teams other than $z$ is $G_{\text{total}} = \sum_{i < j, i,j \neq z} g_{ij}$.
If the maximum flow saturates all source arcs ($|f^*| = G_{\text{total}}$):
- Each game node $\{i, j\}$ has $g_{ij}$ units routed through it to teams $i$ and $j$.
- If $x_{ij}$ flow goes to team $i$ and $g_{ij} - x_{ij}$ to team $j$, this corresponds to team $i$ winning $x_{ij}$ games and team $j$ winning $g_{ij} - x_{ij}$ games.
- Flow conservation at team node $i$ ensures that team $i$'s additional wins do not exceed $c(i, t) = w_z + g_z - w_i$.
- Therefore, team $i$'s final wins satisfy $w_i + \text{added wins} \le w_z + g_z$.
Thus there exists a scenario where team $z$ finishes with at least as many wins as all other teams: team $z$ is NOT eliminated.

#### 2. Certificate of Elimination
If $|f^*| < G_{\text{total}}$, let $(S, T)$ be a minimum cut.
Let $R = S \cap \text{Teams}$.
Because all edges from game nodes $\{i, j\}$ to teams have capacity $\infty$:
if $i, j \in R$, the game node $\{i, j\}$ must also belong to $S$ (otherwise the infinite capacity arc would cross the cut).
The cut capacity is:
$$c(S, T) = \sum_{i \in R} c(i, t) + \sum_{\{i, j\} \cap (V \setminus R) \neq \emptyset} g_{ij} = \sum_{i \in R} (w_z + g_z - w_i) + \left( G_{\text{total}} - \sum_{i, j \in R, i < j} g_{ij} \right)$$
Because $(S, T)$ is a minimum cut, $c(S, T) \le c(\{s\}, V' \setminus \{s\}) = G_{\text{total}}$.
Therefore:
$$\sum_{i \in R} (w_z + g_z - w_i) - \sum_{i, j \in R, i < j} g_{ij} < 0$$
$$\sum_{i \in R} (w_z + g_z) < \sum_{i \in R} w_i + \sum_{i, j \in R, i < j} g_{ij}$$
Dividing both sides by $|R|$:
$$w_z + g_z < \frac{\sum_{i \in R} w_i + \sum_{i, j \in R, i < j} g_{ij}}{|R|}$$
The average number of wins that teams in $R$ *must* accumulate among themselves strictly exceeds $w_z + g_z$.
By the Pigeonhole Principle, at least one team in $R$ will achieve strictly more wins than $w_z + g_z$, proving that team $z$ cannot win first place under any circumstances. $R$ is an indisputable certificate of elimination. $\blacksquare$

```python
from collections import deque, defaultdict

def verify_baseball_elimination() -> None:
    # Classic Detroit-style elimination instance: team D (w=49, g=27 -> max 76) vs A, B, C
    teams = ["A", "B", "C"]
    wins = {"A": 75, "B": 71, "C": 69}
    rem = {("A", "B"): 3, ("A", "C"): 8, ("B", "C"): 7}
    max_z = 49 + 27  # 76
    INF = 10 ** 6
    adj: dict[str, list[str]] = defaultdict(list)
    res: dict[tuple[str, str], int] = defaultdict(int)
    g_total = sum(rem.values())
    for (u, v), g in rem.items():
        gn = f"{u}-{v}"
        adj["s"].append(gn); adj[gn].append("s"); res[("s", gn)] = g
        adj[gn].append(u); adj[u].append(gn); res[(gn, u)] = INF
        adj[gn].append(v); adj[v].append(gn); res[(gn, v)] = INF
    for t in teams:
        adj[t].append("t"); adj["t"].append(t); res[(t, "t")] = max(0, max_z - wins[t])

    flow = 0
    while True:
        parent = {"s": None}
        q = deque(["s"])
        while q and "t" not in parent:
            x = q.popleft()
            for y in adj[x]:
                if y not in parent and res[(x, y)] > 0:
                    parent[y] = x; q.append(y)
        if "t" not in parent:
            break
        b = INF
        cur = "t"
        while cur != "s":
            p = parent[cur]; b = min(b, res[(p, cur)]); cur = p
        cur = "t"
        while cur != "s":
            p = parent[cur]; res[(p, cur)] -= b; res[(cur, p)] += b; cur = p
        flow += b

    assert flow < g_total
    S = {"s"}
    q = deque(["s"])
    while q:
        x = q.popleft()
        for y in adj[x]:
            if y not in S and res[(x, y)] > 0:
                S.add(y); q.append(y)
    R = [t for t in teams if t in S]
    avg_wins = (sum(wins[t] for t in R) + sum(g for (u, v), g in rem.items() if u in R and v in R)) / len(R)
    assert avg_wins > max_z

if __name__ == "__main__":
    verify_baseball_elimination()
```

---

### Solution 12: Minimum Path Cover in a DAG & Dilworth's Theorem

#### 1. Matching to Path Cover Bijection
In DAG $G = (V, E)$, construct bipartite graph $H = (V_{\text{out}} \cup V_{\text{in}}, E_H)$.
Start with $|V|$ trivial paths of length 0 (one path per vertex).
For each matched edge $(u_{\text{out}}, v_{\text{in}}) \in M$:
- Concatenate the path ending at $u$ with the path starting at $v$.
- Because each $u_{\text{out}}$ is matched at most once, each path has at most one successor.
- Because each $v_{\text{in}}$ is matched at most once, each path has at most one predecessor.
- Because $G$ is a DAG, no cycles can be formed.
Each matched edge decreases the total number of paths by exactly 1.
Therefore, a matching of size $k$ yields a disjoint path cover of size:
$$|\mathcal{P}| = |V| - k$$

#### 2. Minimum Disjoint Path Cover
To minimize $|\mathcal{P}| = |V| - k$, we must maximize $k = |M|$.
Thus the minimum number of paths in a disjoint path cover is:
$$|\mathcal{P}^*| = |V| - |M^*|$$
where $M^*$ is the maximum matching in $H$, computed via maximum flow in $O(V^{1/2} E)$ time.

#### 3. Proof of Dilworth's Theorem
Let $(P, \le)$ be a finite poset. Its comparability graph is a transitive DAG $G = (V, E)$ where $(u, v) \in E \iff u < v$.
A chain in $P$ is a directed path in $G$. An antichain is a subset $A \subseteq V$ where no two elements are comparable.
1. By the construction above, the minimum chain cover has size $|V| - |M^*|$.
2. By König's Theorem, $|M^*| = |\text{VC}^*|$ in the bipartite graph $H$.
   Let $C^* \subseteq V_{\text{out}} \cup V_{\text{in}}$ be the minimum vertex cover in $H$, with $|C^*| = |M^*|$.
3. Let $A = \{ v \in V : v_{\text{out}} \notin C^* \text{ and } v_{\text{in}} \notin C^* \}$.
   - Size: $|A| \ge |V| - |C^*| = |V| - |M^*|$.
   - Antichain: If there were $u, v \in A$ with $u < v$, then $(u_{\text{out}}, v_{\text{in}}) \in E_H$.
     Since $C^*$ is a vertex cover, either $u_{\text{out}} \in C^*$ or $v_{\text{in}} \in C^*$, contradicting $u, v \in A$.
   Thus $A$ is an antichain of size at least $|V| - |M^*|$.
4. Since no chain can contain more than one element of any antichain, $|\text{Chain Cover}| \ge |\text{Antichain}|$.
Therefore:
$$\min |\text{Chain Cover}| = |V| - |M^*| \le |A| \le \max |\text{Antichain}| \le \min |\text{Chain Cover}|$$
Equality holds: the minimum chain cover equals the maximum antichain. $\blacksquare$

---

## Level 5 — Research Frontier Challenge / State-of-the-Art / Open Barriers

### Solution 13: Minimum-Cost Flow Duality, Johnson Potentials & Negative-Cycle Canceling

#### 1. Klein's Cycle-Canceling Theorem
**$(\implies)$**: Suppose $G_f$ contains a directed cycle $W$ with cost $c(W) = \sum_{e \in W} c(e) < 0$.
Let $\delta = \min_{e \in W} c_f(e) > 0$. Augmenting $\delta$ units of flow along $W$ preserves flow conservation at all vertices (since $W$ is a cycle), and changes total cost by $\delta \cdot c(W) < 0$. Thus $f$ was not optimal.

**$(\impliedby)$**: Suppose $f$ is not optimal. Let $f^*$ be an optimal flow with value $|f^*| = |f|$ and cost $c(f^*) < c(f)$.
The difference $f^* - f$ is a circulation in $G_f$.
By flow decomposition, $f^* - f$ can be decomposed into at most $m$ directed cycles $W_1, \dots, W_k$ with non-negative weights:
$$c(f^*) - c(f) = \sum_{i=1}^k \lambda_i c(W_i) < 0$$
Since all $\lambda_i > 0$, at least one cycle $W_i$ in $G_f$ must have $c(W_i) < 0$.

#### 2. Invariance of Reduced Costs Around Cycles
For potential function $p: V \to \mathbb{R}$, reduced cost is $c_p(u, v) = c(u, v) + p(u) - p(v)$.
For any directed cycle $W = (v_1, v_2, \dots, v_k, v_1)$:
$$\sum_{i=1}^k c_p(v_i, v_{i+1}) = \sum_{i=1}^k (c(v_i, v_{i+1}) + p(v_i) - p(v_{i+1})) = \sum_{i=1}^k c(v_i, v_{i+1}) + \sum_{i=1}^k (p(v_i) - p(v_{i+1}))$$
The potential terms telescope to zero: $\sum_{i=1}^k (p(v_i) - p(v_{i+1})) = 0$.
Thus $\sum_{e \in W} c_p(e) = \sum_{e \in W} c(e)$.

#### 3. Complementary Slackness
A directed graph contains no negative cycles iff shortest paths are well-defined.
Let $d(v)$ be the shortest path distance from an arbitrary reference vertex in $G_f$.
By the triangle inequality:
$$d(v) \le d(u) + c(u, v) \iff c(u, v) + d(u) - d(v) \ge 0$$
Setting $p(v) = d(v)$ yields $c_p(u, v) \ge 0$ for all $(u, v) \in E(G_f)$.

#### 4. Successive Shortest Path with Dijkstra
1. Maintain valid potentials $p(v)$ such that $c_p(e) \ge 0$ for all $e \in G_f$.
2. Because all reduced costs are non-negative, use Dijkstra's algorithm to find the shortest augmenting path in $O(m + n \log n)$ time.
3. Update potentials $p(v) \leftarrow p(v) + d(v)$ where $d(v)$ are the Dijkstra distances.
4. Augment flow and repeat. Total time for $v$ units: $O(v (m + n \log n))$. $\blacksquare$

---

### Solution 14: Dynamic Flows Over Time: Time-Expanded Networks vs. Temporally Repeated Flows

#### 1. Time-Expanded Network Construction
For time horizon $T$:
- Vertices: $V_T = \{ v(t) : v \in V, t \in \{0, 1, \dots, T\} \}$. Total vertices: $(T + 1) n$.
- Movement Arcs: For each $(u, v) \in E$ and $t \in \{0, \dots, T - \tau(u, v)\}$, add arc $(u(t), v(t + \tau(u, v)))$ with capacity $c(u, v)$.
- Holdover Arcs: For each $v \in V$ and $t \in \{0, \dots, T - 1\}$, add arc $(v(t), v(t + 1))$ with capacity $\infty$ (storage).
- Total arcs: $O(m T)$.

#### 2. Equivalence to Dynamic Max-Flow
Every path in $G_T$ from $s(0)$ to $t(T)$ represents an admissible physical trajectory through space and time.
Conservation at node $v(t)$ enforces that flow entering at time $t$ either departs along an outgoing arc or is stored until time $t+1$.
Thus a static max-flow in $G_T$ solves the dynamic max-flow problem exactly.

#### 3. Pseudo-Polynomial Bottleneck
The input size of $T$ is $\lceil \log_2 T \rceil$ bits.
Since $|V_T| = O(n T)$ and $|E_T| = O(m T)$, the algorithm takes time polynomial in $T$, which is exponential in $\log T$. If $T = 10^9$, $G_T$ is impossibly large.

#### 4. Ford & Fulkerson's Temporally Repeated Flow Theorem
Instead of expanding time, solve a single **static minimum-cost flow** on $G$:
- Assign cost $\tau(e)$ to each arc $e \in E$, and capacities $c(e)$.
- Decompose the static optimal flow into paths $P_1, \dots, P_k$ with transit times $\tau(P_i) \le T$ and flow rates $x_i$.
- For each path $P_i$, launch flow at rate $x_i$ from $s$ continuously starting at time 0 until time $T - \tau(P_i)$.
- Each path delivers $(T - \tau(P_i)) \cdot x_i$ units of flow.
Ford and Fulkerson proved that the sum of these temporally repeated path flows achieves the exact global maximum dynamic flow over horizon $T$, computable in strongly polynomial time $O(m^2 \log n + m n \log^2 n)$. $\blacksquare$

---

### Solution 15: Maximum Density Subgraph via Parametric Min-Cut

#### 1. Density Equivalence
Let $S \subseteq V$. The density is $d(S) = \frac{|E(S)|}{|S|}$.
$$d(S) \ge \alpha \iff \frac{|E(S)|}{|S|} \ge \alpha \iff |E(S)| \ge \alpha |S| \iff 2 |E(S)| - 2 \alpha |S| \ge 0$$

#### 2. Handshaking Identity Transformation
By the Handshaking Lemma on the induced subgraph $G[S]$:
$$\sum_{v \in S} \deg(v) = 2 |E(S)| + |E(S, V \setminus S)| \implies 2 |E(S)| = \sum_{v \in S} \deg(v) - |E(S, V \setminus S)|$$
Substitute into $2 |E(S)| - 2 \alpha |S| \ge 0$:
$$\sum_{v \in S} \deg(v) - |E(S, V \setminus S)| - 2 \alpha |S| \ge 0 \iff 2 \alpha |S| + |E(S, V \setminus S)| - \sum_{v \in S} \deg(v) \le 0$$
Add $m |S|$ and normalize against total capacity to construct cut bounds.

#### 3. Network Construction $\mathcal{N}(\alpha)$
Vertices: $V \cup \{s, t\}$.
Capacities:
- $c(s, v) = m$ for all $v \in V$.
- $c(v, t) = m + 2\alpha - \deg(v)$ for all $v \in V$.
- For each original edge $\{u, v\} \in E$: add bidirectional arcs $(u, v)$ and $(v, u)$ each with capacity 1.

#### 4. Cut Capacity and Density Condition
Let $(S^*, T^*)$ be an $s$-$t$ cut with $S = S^* \setminus \{s\}$.
If $S = \emptyset$, cut capacity is $c(\{s\}, V \cup \{t\}) = \sum_{v \in V} c(s, v) = m n$.
For a non-empty subset $S \subset V$:
$$c(S^*, T^*) = \sum_{v \in V \setminus S} c(s, v) + \sum_{v \in S} c(v, t) + |E(S, V \setminus S)|$$
$$= m(n - |S|) + \sum_{v \in S} (m + 2\alpha - \deg(v)) + |E(S, V \setminus S)|$$
$$= m n - m |S| + m |S| + 2 \alpha |S| - \sum_{v \in S} \deg(v) + |E(S, V \setminus S)|$$
$$= m n - \left( \sum_{v \in S} \deg(v) - |E(S, V \setminus S)| - 2 \alpha |S| \right) = m n - (2 |E(S)| - 2 \alpha |S|)$$
Therefore:
$$c(S^*, T^*) < m n \iff 2 |E(S)| - 2 \alpha |S| > 0 \iff \frac{|E(S)|}{|S|} > \alpha$$
Thus a min-cut of capacity strictly less than $m n$ exists if and only if there exists a subgraph with density strictly greater than $\alpha$!

#### 5. Binary Search Precision and Complexity
The density of any subgraph is a rational number $\frac{p}{q}$ where $1 \le q \le n$ and $0 \le p \le m$.
The minimum non-zero difference between two distinct densities is:
$$\left| \frac{p_1}{q_1} - \frac{p_2}{q_2} \right| = \frac{|p_1 q_2 - p_2 q_1|}{q_1 q_2} \ge \frac{1}{n(n - 1)}$$
Binary search range: $\alpha \in [0, m/2]$.
Stopping condition: when high - low $< \frac{1}{n(n-1)}$.
Number of binary search iterations:
$$\log_2\left( \frac{m/2}{1/(n(n-1))} \right) = O(\log(m n^2)) = O(\log n)$$
At each iteration, we run a single max-flow on a graph with $n + 2$ vertices and $m + 2n$ edges ($O(V E \log(V^2/E))$ via push-relabel).
Total exact running time: $O(\text{MaxFlow}(n, m) \cdot \log n)$. $\blacksquare$

```python
from collections import deque, defaultdict

def verify_maximum_density_subgraph() -> None:
    # Graph: K_4 on {0,1,2,3} (density 6/4 = 1.5) + pendant 4 attached to 0
    n = 5
    edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 4)]
    m = len(edges)
    deg = [0] * n
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1

    def test_alpha(alpha: float) -> set[int] | None:
        adj: dict[str, list[str]] = defaultdict(list)
        res: dict[tuple[str, str], float] = defaultdict(float)
        for v in range(n):
            vs = str(v)
            adj["s"].append(vs); adj[vs].append("s"); res[("s", vs)] = float(m)
            adj[vs].append("t"); adj["t"].append(vs); res[(vs, "t")] = float(m) + 2.0 * alpha - deg[v]
        for u, v in edges:
            us, vs = str(u), str(v)
            adj[us].append(vs); adj[vs].append(us)
            res[(us, vs)] += 1.0; res[(vs, us)] += 1.0
        cut_val = 0.0
        while True:
            parent = {"s": None}
            q = deque(["s"])
            while q and "t" not in parent:
                x = q.popleft()
                for y in adj[x]:
                    if y not in parent and res[(x, y)] > 1e-9:
                        parent[y] = x
                        q.append(y)
            if "t" not in parent:
                break
            b = 1e18
            cur = "t"
            while cur != "s":
                p = parent[cur]
                b = min(b, res[(p, cur)])
                cur = p
            cur = "t"
            while cur != "s":
                p = parent[cur]
                res[(p, cur)] -= b
                res[(cur, p)] += b
                cur = p
            cut_val += b
        S = {"s"}
        q = deque(["s"])
        while q:
            x = q.popleft()
            for y in adj[x]:
                if y not in S and res[(x, y)] > 1e-9:
                    S.add(y); q.append(y)
        sub = {int(x) for x in S if x != "s"}
        return sub if (cut_val < m * n - 1e-7 and sub) else None

    lo, hi = 0.0, m / 2.0
    best_sub = set(range(n))
    eps = 1.0 / (n * (n - 1))
    while hi - lo >= eps:
        mid = 0.5 * (lo + hi)
        sub = test_alpha(mid)
        if sub is not None:
            best_sub = sub
            lo = mid
        else:
            hi = mid
    assert best_sub == {0, 1, 2, 3}
    induced_e = sum(1 for u, v in edges if u in best_sub and v in best_sub)
    assert abs(induced_e / len(best_sub) - 1.5) < 1e-9

if __name__ == "__main__":
    verify_maximum_density_subgraph()
```
