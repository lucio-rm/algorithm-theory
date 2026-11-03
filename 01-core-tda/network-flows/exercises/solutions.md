# Network Flows — Complete Solutions (`exercises/solutions.md`)

**Subject**: `01.06 — Network Flows`  
**Difficulty Scale**: Internal 6-tier pedagogical scale (`Level 0` through `Level 5`).  
**Companion Problems**: [`problems.md`](problems.md)

---

## Level 0 — Foundational Mechanics & Traces

### Solution 1: Canonical Flow Network Normalization

1. **Antiparallel Arcs**:  
   If $(u, v) \in E$ and $(v, u) \in E$ with capacities $c(u, v) = c_1$ and $c(v, u) = c_2$:
   - Introduce an auxiliary node $w$.
   - Replace $(u, v)$ with two directed arcs $(u, w)$ and $(w, v)$, each with capacity $c_1$.
   - Retain the reverse arc $(v, u)$ with capacity $c_2$.
   - *Proof of Equivalence*: Any valid flow $f(u, v)$ on $(u, v)$ can be routed via $u \to w \to v$ since $w$ has in-degree 1 and out-degree 1 with matching capacity $c_1$, satisfying flow conservation at $w$. Because $w \neq v$, the residual arcs $(u, w), (w, u)$ and $(v, u), (u, v)$ operate on disjoint vertex pairs, preventing cancellation ambiguities in $G_f$.

2. **Self-Loops $(u, u)$**:  
   - Remove $(u, u)$ entirely.
   - *Proof*: By flow conservation, any flow $f(u, u)$ on a self-loop contributes $+f(u, u)$ to both incoming and outgoing flow at vertex $u$, canceling out algebraically: $\sum_{v} f(v, u) - \sum_{w} f(u, w) = 0$. Removing the loop does not alter net flow across any cut $(S, T)$ separating $s$ and $t$.

3. **Multiple Sources $S = \{s_1, \dots, s_k\}$ and Sinks $T = \{t_1, \dots, t_p\}$**:  
   - Introduce a supersource $s^*$ and supersink $t^*$.
   - Add directed arcs $(s^*, s_i)$ with capacity $c(s^*, s_i) = \text{supply}(s_i)$ (or $\infty$ if unconstrained).
   - Add directed arcs $(t_j, t^*)$ with capacity $c(t_j, t^*) = \text{demand}(t_j)$ (or $\infty$).
   - *Proof*: By the Max-Flow Min-Cut Theorem, any feasible multi-source flow decomposes into a path decomposition from some $s_i$ to some $t_j$. Extending each path with $s^* \to s_i$ and $t_j \to t^*$ produces a valid single-source flow in the augmented network with identical net value.

---

### Solution 2: Residual Network Trace & Min-Cut Extraction

Given network with edges:
- $(s, a): 10, (s, b): 10$
- $(a, b): 2, (a, t): 8$
- $(b, t): 10$

1. **BFS Augmentation Path 1**:
   - Path $s \to a \to t$. Bottleneck capacity $= \min(10, 8) = 8$.
   - Flow on $(s, a) = 8, (a, t) = 8$. Residual capacities:
     - $c_f(s, a) = 2, c_f(a, s) = 8$.
     - $c_f(a, t) = 0, c_f(t, a) = 8$ (saturated!).

2. **BFS Augmentation Path 2**:
   - Path $s \to b \to t$. Bottleneck capacity $= \min(10, 10) = 10$.
   - Flow on $(s, b) = 10, (b, t) = 10$. Residual capacities:
     - $c_f(s, b) = 0, c_f(b, s) = 10$.
     - $c_f(b, t) = 0, c_f(t, b) = 10$.

3. **BFS Augmentation Path 3**:
   - Path $s \to a \to b \to t$? But $(b, t)$ is saturated!
   - Wait: can flow cancel backwards? No backward path needed here.
   - Remaining headroom from $s$: $c_f(s, a) = 2$. Edge $(a, b)$ has $c_f(a, b) = 2$.
   - Can we augment $s \to a \to b \to \dots$? But all outgoing residual edges from $b$ have $c_f = 0$!
   - Thus no $s \rightsquigarrow t$ path exists in $G_f$.

4. **Maximum Flow Value**:
   $$|f^*| = 8 + 10 = 18$$

5. **Minimum Cut $(S, T)$ Extraction**:
   - Run BFS from $s$ in $G_f$:
     - Reachable from $s$: $s$, and via $c_f(s, a) = 2 > 0$, node $a$.
     - From $a$, edge $(a, b)$ has $c_f(a, b) = 2 > 0$, so $b$ is reachable.
     - From $b$, all residual edges to $t$ have $c_f(b, t) = 0$. Node $t$ is unreachable.
   - Therefore:
     $$S = \{s, a, b\}, \quad T = \{t\}$$
   - **Cut Capacity**:
     $$c(S, T) = c(a, t) + c(b, t) = 8 + 10 = 18 = |f^*| \quad \blacksquare$$

---

## Level 1 — Direct Reductions & Sensitivity

### Solution 3: Incremental & Decremental Edge Capacity Updates

1. **Increasing capacity of edge $e = (u, v)$ by 1 unit**:
   - Let $f^*$ be the current maximum flow. In the updated network $G'$, $f^*$ is still feasible because all capacity constraints are satisfied ($f^*(e) \le c(e) \le c(e) + 1$).
   - The residual graph $G'_{f^*}$ differs from $G_{f^*}$ by exactly one additional unit of residual capacity on $(u, v)$: $c'_{f^*}(u, v) = c_{f^*}(u, v) + 1$.
   - Run a single BFS or DFS from $s$ to $t$ in $G'_{f^*}$. If an augmenting path $P$ is found, augment by 1 unit. Since edge capacities are integral, the new maximum flow is either $|f^*|$ or $|f^*| + 1$.
   - **Time Complexity**: $O(|V| + |E|)$ (one search).

2. **Decreasing capacity of edge $e = (u, v)$ by 1 unit**:
   - If $f^*(u, v) \le c(u, v) - 1$, the flow remains feasible and optimal: $|f_{\text{new}}| = |f^*|$.
   - If $f^*(u, v) = c(u, v)$, the flow violates the new capacity by 1 unit.
   - **Rebalancing**:
     1. Reduce $f(u, v)$ by 1. Now $u$ has a deficit of 1 unit and $v$ has an excess of 1 unit.
     2. Route 1 unit of flow from $v$ back to $s$ in $G_f$, and from $t$ back to $u$ in $G_f$ (or cancel along cycle).
     3. Alternatively, find an augmenting path from $v$ to $u$ in $G_f \setminus \{(u, v)\}$. If found, augment by 1 unit, maintaining $|f^*|$. If no path exists, the maximum flow strictly decreases by 1: $|f_{\text{new}}| = |f^*| - 1$.
   - **Time Complexity**: $O(|V| + |E|)$.

---

### Solution 4: Bounded-Degree Bipartite Allocation

- Let $L = \{l_1, \dots, l_n\}$ be locations and $R = \{r_1, \dots, r_m\}$ be resources.
- Construct directed network:
  1. Add source $s$ and sink $t$.
  2. For each location $l_i$, add arc $(s, l_i)$ with capacity $C(l_i)$ (max resources $l_i$ can host).
  3. For each resource $r_j$, add arc $(r_j, t)$ with capacity $D(r_j)$ (resource capacity).
  4. For every allowable assignment pair $(l_i, r_j)$, add directed arc $(l_i, r_j)$ with capacity 1.
- **Integrality**: Capacities are integral. By the Integrality Theorem of Ford-Fulkerson, the maximum flow $f^*$ is integer-valued: $f^*(l_i, r_j) \in \{0, 1\}$.
- Arcs with $f^*(l_i, r_j) = 1$ define the exact non-conflicting allocation.

---

### Solution 5: Multi-Source Supply & Demand Feasibility

- Construct supersource $s^*$ with arcs $(s^*, s_i)$ of capacity $S_i$, and supersink $t^*$ with arcs $(t_j, t^*)$ of capacity $D_j$.
- Let $D_{\text{total}} = \sum_j D_j$.
- Run maximum flow from $s^*$ to $t^*$.
- **Theorem**: A feasible circulation routing all supplies to demands exists if and only if the maximum flow value satisfies $|f^*| = D_{\text{total}}$.
- If $|f^*| < D_{\text{total}}$, the min-cut $(A, B)$ provides a bottleneck certificate identifying which subset of demands cannot be satisfied.

---

## Level 2 — Edge-Disjoint Paths & Pathological Networks

### Solution 6: Edge-Disjoint Paths & Menger's Theorem

- **Directed Version**: Set capacity $c(e) = 1$ for all $e \in E$. By the Integrality Theorem, maximum flow $|f^*|$ routes integer flows $f(e) \in \{0, 1\}$. By flow decomposition, this corresponds to exactly $|f^*|$ edge-disjoint directed paths from $s$ to $t$.
- **Undirected Version**: Replace each undirected edge $\{u, v\}$ by two directed arcs $(u, v)$ and $(v, u)$, each of capacity 1. If an augmenting path attempts to use both $(u, v)$ and $(v, u)$, the residual cancellation automatically subtracts the opposite flows, yielding a valid simple edge-disjoint path set.

---

### Solution 7: Vertex-Disjoint Paths via Vertex Splitting

- To enforce that no internal vertex $v \in V \setminus \{s, t\}$ is traversed by more than 1 path:
  1. Split each vertex $v$ into two vertices: $v_{\text{in}}$ and $v_{\text{out}}$.
  2. Add an internal directed arc $(v_{\text{in}}, v_{\text{out}})$ with capacity $c(v) = 1$.
  3. Every incoming edge $(u, v) \in E$ becomes directed arc $(u_{\text{out}}, v_{\text{in}})$ with capacity $\infty$.
  4. Every outgoing edge $(v, w) \in E$ becomes directed arc $(v_{\text{out}}, w_{\text{in}})$ with capacity $\infty$.
- The maximum flow in this network equals the maximum number of mutually vertex-disjoint paths from $s$ to $t$.

---

### Solution 8: Zwick's Pathological Flow Network

- Consider the network with 6 vertices where capacities are chosen using the golden ratio $\phi = \frac{\sqrt{5}-1}{2} \approx 0.618$.
- When Ford-Fulkerson chooses augmenting paths along sub-optimal cycles, residual capacities decrease geometrically as $\phi^k$.
- The sequence of flow values forms a convergent geometric series $\sum_{k=1}^\infty \phi^k < \infty$ that converges to a value strictly strictly less than the true maximum flow ($1/4$ of OPT), while never terminating.
- *Remediation*: Edmonds-Karp (BFS shortest path) or Dinic (layered blocking flow) guarantees termination in polynomial time regardless of capacity irrationality.

---

## Level 3 — Circulations, Project Selection & König's Theorem

### Solution 10: Airline Fleet Scheduling via Circulations with Demands

- Construct flight transit network:
  1. For each flight leg $i$, create node $i$ with demand: departure requires 1 plane, arrival supplies 1 plane.
  2. If flight $i$ arrives at airport $A$ at time $t_1$, and flight $j$ departs airport $A$ at time $t_2 \ge t_1 + \text{turnaround}$, add arc $(i, j)$ with capacity $\infty$ and cost $c_{ij}$.
  3. Each flight leg must be covered at least once: lower bound $\ell(i) = 1$.
  4. Add circulation source/sink and solve via circulation with lower bounds $[1, 1]$.

---

### Solution 12: Constructive Proof of König's Theorem

- Let $G = (A \cup B, E)$ be a bipartite graph. Construct flow network $\mathcal{N}$ with $s \to A$ (cap 1), $B \to t$ (cap 1), and $A \to B$ (cap $\infty$).
- Let $|f^*|$ be the maximum flow value, which equals the size of the maximum matching $M^*$.
- Let $(S, T)$ be the minimum cut extracted by BFS in $G_{f^*}$ from $s$.
- Define $C = (A \cap T) \cup (B \cap S)$.
- **Claim**: $C$ is a vertex cover of size $|C| = |M^*|$.
  - Every edge $(u, v) \in E$ with $u \in A, v \in B$ must have either $u \in T$ or $v \in S$; otherwise $u \in S$ and $v \in T$, which means the arc $(u, v)$ crosses the cut. Since $c(u, v) = \infty$, $(S, T)$ would have capacity $\infty$, contradicting minimality.
  - The capacity $c(S, T) = |A \cap T| + |B \cap S| = |C|$.
  - By Max-Flow Min-Cut: $|C| = c(S, T) = |f^*| = |M^*| \quad \blacksquare$

---

### Solution 13: Project Selection (Maximum Weight Closure)

- Given set of projects $P$ with profits $p_v$ (positive for revenue, negative for costs) and dependencies $(u, v)$ ($u$ requires $v$).
- Construct network:
  - If $p_v > 0$: add arc $(s, v)$ with capacity $p_v$.
  - If $p_v < 0$: add arc $(v, t)$ with capacity $-p_v$.
  - For each dependency $(u, v)$: add arc $(u, v)$ with capacity $\infty$.
- Let $(S, T)$ be the minimum cut.
- **Theorem**: The set $A = S \setminus \{s\}$ is a valid closed set of projects that maximizes total net profit:
  $$\text{Profit}(A) = \sum_{v \in P: p_v > 0} p_v - c(S, T) \quad \blacksquare$$

---

## Level 4 & Level 5 — Advanced Flow Theorems

### Solution 14: Baseball Elimination & Certificate of Elimination

- Team $x$ is eliminated if it cannot finish with at least as many wins as every other team, even if it wins all its remaining $g_x$ games (finishing with $w_x + g_x$ wins).
- Construct flow network:
  1. For every pair of competing teams $\{i, j\}$ ($i, j \neq x$), create a match node $(i, j)$ with capacity $g_{ij}$ from $s$.
  2. Add arcs from $(i, j)$ to team nodes $i$ and $j$ with capacity $\infty$.
  3. From each team node $i$, add arc to $t$ with capacity $w_x + g_x - w_i$.
  4. If $w_x + g_x - w_i < 0$, team $x$ is trivially eliminated.
- **Theorem**: Team $x$ can avoid elimination if and only if all match nodes are saturated by the maximum flow: $|f^*| = \sum_{i < j} g_{ij}$.
- If $|f^*| < \sum g_{ij}$, the min-cut $(S, T)$ identifies a subset of teams $R \subset T \setminus \{x\}$ such that their internal matches force an average win total strictly exceeding $w_x + g_x$.

---

### Solution 17: Ford-Fulkerson Dynamic Flows Over Time

- **Theorem (Ford & Fulkerson 1958)**: In a dynamic network with edge transit times $\tau_e$ and time horizon $T$, without intermediate vertex storage, the maximum dynamic flow is computed by decomposing a static minimum-cost circulation where edge cost is $\tau_e$.
- Each static augmenting path $P$ with transit time $\tau(P) \le T$ can be repeated continuously for $T - \tau(P)$ time units, injecting flow rate $f(P)$.
- The total dynamic flow value is:
  $$\text{Value}(f) = \sum_{P} (T - \tau(P)) \cdot f(P)$$
- This matches the exact linear programming dual bound over time without creating an exponential time-expanded graph. $\blacksquare$

---

## References

1. **Ford, L. R., & Fulkerson, D. R. (1962)**. *Flows in Networks*. Princeton University Press.
2. **Edmonds, J., & Karp, R. M. (1972)**. Theoretical improvements in algorithmic efficiency for network flow problems. *Journal of the ACM*, 19(2), 248–264.
3. **Dinic, E. A. (1970)**. Algorithm for solution of a problem of maximum flow in a network with power estimation. *Soviet Mathematics Doklady*, 11, 1277–1280.
4. **Zwick, U. (1995)**. The smallest networks on which the Ford-Fulkerson maximum flow procedure may fail to terminate. *Theoretical Computer Science*, 148(1), 165–170.
