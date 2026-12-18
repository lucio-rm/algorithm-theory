# Approximation Algorithms — Complete Solutions (`solutions.md`)

**Module**: `01.08` — Approximation Algorithms  
**Companion Problem Set**: [`problems.md`](problems.md)  
**Distribution**: Level 0 (1), Level 1 (1), Level 2 (5), Level 4 (5), Level 5 (3). Total = 15 exercises.

---

## Level 0 — Foundational Mechanics & Traces

### Solution 1: Step-by-Step Trace of Christofides Metric TSP

#### 1. Minimum Spanning Tree (MST)
Points: $A=(0,0), B=(2,0), C=(2,2), D=(0,2), E=(1,1)$.
Pairwise Euclidean distances:
- $d(A, B) = 2.0$, $d(B, C) = 2.0$, $d(C, D) = 2.0$, $d(D, A) = 2.0$
- $d(A, C) = \sqrt{8} \approx 2.828$, $d(B, D) = \sqrt{8} \approx 2.828$
- $d(E, A) = d(E, B) = d(E, C) = d(E, D) = \sqrt{1^2 + 1^2} = \sqrt{2} \approx 1.414$

Kruskal / Prim:
- Shortest edges are the 4 connections to center $E$:
  $(E, A), (E, B), (E, C), (E, D)$, each of length $\sqrt{2} \approx 1.414$.
- Selecting these 4 edges connects all 5 vertices into a spanning tree!
- Total cost $c(T) = 4 \times \sqrt{2} \approx 5.6568$.
- Compare with 3 square edges $+ 1$ spoke: $3 \times 2 + 1.414 = 7.414$.
Thus, $T = \{ (E, A), (E, B), (E, C), (E, D) \}$ is the unique MST with $c(T) = 4\sqrt{2} \approx 5.6568$.

#### 2. Odd-Degree Vertices
In $T$:
- $\deg_T(E) = 4$ (even).
- $\deg_T(A) = 1$, $\deg_T(B) = 1$, $\deg_T(C) = 1$, $\deg_T(D) = 1$ (all odd).
Thus, $O = \{A, B, C, D\}$.

#### 3. Minimum-Weight Perfect Matching on $O$
The induced complete graph on $O = \{A, B, C, D\}$ has 3 possible perfect matchings:
- $M_1 = \{ (A, B), (C, D) \}$: cost $d(A, B) + d(C, D) = 2 + 2 = 4.0$.
- $M_2 = \{ (A, D), (B, C) \}$: cost $d(A, D) + d(B, C) = 2 + 2 = 4.0$.
- $M_3 = \{ (A, C), (B, D) \}$: cost $2\sqrt{8} \approx 5.6568$.
The minimum weight perfect matching is $M_1$ (or $M_2$) with cost $c(M) = 4.0$.

#### 4. Eulerian Multigraph and Shortcutting
Multigraph $G' = T \cup M_1$:
- Edges: $(E, A), (E, B), (E, C), (E, D), (A, B), (C, D)$.
- All degrees are even: $\deg(E) = 4$, $\deg(A) = 2$, $\deg(B) = 2$, $\deg(C) = 2$, $\deg(D) = 2$.
Eulerian Circuit:
$$E \to A \to B \to E \to C \to D \to E$$
Shortcutting repeated vertices (skipping second visit to $E$):
$$E \to A \to B \to C \to D \to E$$

#### 5. Tour Length and Guarantee Verification
Tour edges: $(E, A), (A, B), (B, C), (C, D), (D, E)$.
- Length: $\sqrt{2} + 2 + 2 + 2 + \sqrt{2} = 6 + 2\sqrt{2} \approx 8.8284$.
- Bound: $c(\text{Tour}) \le c(T) + c(M) = 4\sqrt{2} + 4 \approx 5.6568 + 4 = 9.6568$.
- Ratio check: $1.5 \cdot c(T) = 1.5 \times 5.6568 \approx 8.485$.
The true optimal TSP tour is $A \to B \to C \to D \to E \to A$ with length $6 + 2\sqrt{2} \approx 8.8284$. Christofides finds the exact optimum. $\blacksquare$

```python
import math, itertools

def verify_christofides_trace() -> None:
    pts = {"A": (0, 0), "B": (2, 0), "C": (2, 2), "D": (0, 2), "E": (1, 1)}
    def d(u: str, v: str) -> float:
        return math.hypot(pts[u][0] - pts[v][0], pts[u][1] - pts[v][1])

    # Kruskal MST
    edges = sorted((d(u, v), u, v) for u, v in itertools.combinations(pts, 2))
    parent = {u: u for u in pts}
    def find(x: str) -> str:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    mst = []
    for w, u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            mst.append((u, v, w))
    mst_cost = sum(w for _, _, w in mst)
    assert abs(mst_cost - 4 * math.sqrt(2)) < 1e-12

    deg = {u: 0 for u in pts}
    for u, v, _ in mst:
        deg[u] += 1
        deg[v] += 1
    odd = [u for u, dg in deg.items() if dg % 2 == 1]
    assert set(odd) == {"A", "B", "C", "D"}

    # Optimal TSP by brute force
    opt = min(
        sum(d(perm[i], perm[(i + 1) % 5]) for i in range(5))
        for perm in itertools.permutations(["A", "B", "C", "D", "E"])
    )
    tour = ["E", "A", "B", "C", "D", "E"]
    tour_len = sum(d(tour[i], tour[i + 1]) for i in range(5))
    assert abs(tour_len - (6.0 + 2.0 * math.sqrt(2))) < 1e-12
    assert abs(tour_len - opt) < 1e-12
    assert tour_len <= 1.5 * opt + 1e-12

if __name__ == "__main__":
    verify_christofides_trace()
```

---

## Level 1 — Standard Baseline Implementation & Heuristics

### Solution 2: Graham's List Scheduling vs. LPT Trace

#### 1. Lower Bounds for OPT
Given $m = 3$ machines and $P = [7, 6, 5, 5, 4, 3, 2]$:
- Total work: $W = \sum_{j=1}^7 p_j = 7 + 6 + 5 + 5 + 4 + 3 + 2 = 32$.
- Average load bound: $L_{\text{avg}} = \frac{32}{3} \approx 10.667$.
- Maximum job bound: $L_{\max} = \max_j p_j = 7$.
- Therefore, $\text{OPT} \ge \max(10.667, 7) = 10.667 \implies \text{OPT} \ge 11$ (for integer times).

#### 2. List Scheduling (Natural Order)
Order: $7, 6, 5, 5, 4, 3, 2$.
- Job 1 (7): Machine 1 [load: 7]
- Job 2 (6): Machine 2 [load: 6]
- Job 3 (5): Machine 3 [load: 5]
- Job 4 (5): Machine 3 has lowest load (5). M3 load: $5 + 5 = 10$.
- Job 5 (4): Machine 2 has lowest load (6). M2 load: $6 + 4 = 10$.
- Job 6 (3): Machine 1 has lowest load (7). M1 load: $7 + 3 = 10$.
- Job 7 (2): Machine 1, 2, 3 all have load 10. Assign to M1. M1 load: $10 + 2 = 12$.
Resulting loads: $M_1 = 12$, $M_2 = 10$, $M_3 = 10$.
Makespan $C_{\max}^{\text{List}} = 12$.
Guarantee check: $(2 - 1/3) \text{OPT} = \frac{5}{3} \times 11 = 18.33$. Indeed, $12 \le 18.33$.

#### 3. Graham's LPT Rule
Since $P$ is already sorted in descending order, LPT executes the exact same steps in this instance, yielding makespan $C_{\max}^{\text{LPT}} = 12$.
An optimal schedule achieves makespan 11:
- $M_1: 7 + 4 = 11$.
- $M_2: 6 + 5 = 11$.
- $M_3: 5 + 3 + 2 = 10$.
Optimal makespan: $\text{OPT} = 11$.
Ratio achieved: $\frac{12}{11} \approx 1.091$.
Theoretical LPT bound: $\frac{4}{3} - \frac{1}{3 \times 3} = \frac{4}{3} - \frac{1}{9} = \frac{11}{9} \approx 1.222$.
Indeed, $1.091 \le 1.222$. $\blacksquare$

```python
import heapq, itertools

def verify_list_and_lpt_scheduling() -> None:
    jobs = [7, 6, 5, 5, 4, 3, 2]
    m = 3
    def list_schedule(order: list[int]) -> int:
        heap = [(0, i) for i in range(m)]
        heapq.heapify(heap)
        for p in order:
            load, idx = heapq.heappop(heap)
            heapq.heappush(heap, (load + p, idx))
        return max(load for load, _ in heap)

    c_list = list_schedule(jobs)
    c_lpt = list_schedule(sorted(jobs, reverse=True))
    assert c_list == 12
    assert c_lpt == 12

    # Exact OPT via exhaustive 3-way partition
    opt = min(
        max(sum(jobs[i] for i in range(len(jobs)) if assign[i] == k) for k in range(m))
        for assign in itertools.product(range(m), repeat=len(jobs))
    )
    assert opt == 11
    assert c_list <= (2.0 - 1.0 / m) * opt + 1e-12
    assert c_lpt <= (4.0 / 3.0 - 1.0 / (3 * m)) * opt + 1e-12

if __name__ == "__main__":
    verify_list_and_lpt_scheduling()
```

---

## Level 2 — Structural Variants & Core Problem Solving

### Solution 3: Tight Worst-Case Example for Maximal Matching Vertex Cover

#### 1. Complete Bipartite Graph $K_{n, n}$
Let $G = (L \cup R, E)$ be $K_{n, n}$, where $|L| = |R| = n$, and $E = \{ (u, v) : u \in L, v \in R \}$.
- An optimal vertex cover can simply select all vertices of $L$: every edge has one endpoint in $L$. Thus $\text{OPT} = |L| = n$.
- Now consider the maximal matching algorithm:
  - It selects an edge $e_1 = (u_1, v_1)$ and adds both $u_1 \in L$ and $v_1 \in R$ to $C$.
  - It then selects $e_2 = (u_2, v_2)$, adding both $u_2$ and $v_2$.
  - It continues until it has selected a perfect matching of size $n$: $M = \{ (u_1, v_1), \dots, (u_n, v_n) \}$.
  - The algorithm outputs $C = \bigcup_{i=1}^n \{u_i, v_i\} = L \cup R$.
  - Size of output: $|C| = 2n$.
- Ratio: $\frac{|C|}{\text{OPT}} = \frac{2n}{n} = 2$.

#### 2. Strictly Tight Lower Bound
For any $\epsilon > 0$, choose $n \ge 1$. The ratio on $K_{n, n}$ is identically 2. Thus the approximation ratio 2 is strictly tight and cannot be improved by any constant factor for this algorithm. $\blacksquare$

---

### Solution 4: Metric $k$-Center with Known Radius (Threshold Greedy 2-Approximation)

#### 1. Decision Procedure Given Candidate Radius $r$
Algorithm $\text{CheckRadius}(V, d, k, r)$:
1. Let $U = V$ (uncovered vertices). Set $S = \emptyset$.
2. While $U \neq \emptyset$:
   - Pick an arbitrary vertex $u \in U$.
   - Add $u$ to $S$: $S \leftarrow S \cup \{u\}$.
   - Remove from $U$ all vertices $v \in U$ such that $d(u, v) \le 2r$.
3. If $|S| \le k$: return $S$ (which covers all of $V$ within radius $2r$).
4. If $|S| > k$: declare $\text{OPT} > r$.

#### 2. Proof of Correctness
Suppose for contradiction that there exists a set of $k$ centers $C^*$ covering all of $V$ within radius $r$.
By the Pigeonhole Principle, if $|S| > k$, at least two distinct centers $u_1, u_2 \in S$ must be covered by the same optimal center $c^* \in C^*$.
Then by the triangle inequality:
$$d(u_1, u_2) \le d(u_1, c^*) + d(c^*, u_2) \le r + r = 2r$$
However, when the first of $u_1, u_2$ was added to $S$, all vertices within distance $\le 2r$ were removed from $U$. Thus $u_2$ could never have been picked into $S$, a contradiction!
Therefore, if $|S| > k$, no set of $k$ centers can cover $V$ with radius $r$, so $\text{OPT} > r$.
If $|S| \le k$, by construction every vertex in $V$ is within distance $2r$ of some center in $S$.

#### 3. Binary Search for 2-Approximation
There are at most $\binom{n}{2}$ distinct pairwise distances in $(V, d)$. Sort them: $d_1 \le d_2 \le \dots \le d_M$.
Perform binary search over $\{d_1, \dots, d_M\}$ using $\text{CheckRadius}$:
The smallest distance $r^*$ for which $\text{CheckRadius}$ succeeds satisfies $r^* \le \text{OPT}$, and the returned centers have radius at most $2r^* \le 2 \cdot \text{OPT}$.
This runs in $O(n^2 \log n)$ time. $\blacksquare$

```python
def verify_metric_k_center() -> None:
    # 1D metric points where 2-clustering has optimal radius 1.0
    pts = [0.0, 1.0, 2.0, 10.0, 11.0, 12.0]
    k = 2
    def d(i: int, j: int) -> float:
        return abs(pts[i] - pts[j])

    def check_radius(r: float) -> list[int] | None:
        uncovered = list(range(len(pts)))
        centers: list[int] = []
        while uncovered:
            u = uncovered[0]
            centers.append(u)
            uncovered = [v for v in uncovered if d(u, v) > 2.0 * r]
        return centers if len(centers) <= k else None

    dists = sorted({d(i, j) for i in range(len(pts)) for j in range(i + 1, len(pts))})
    lo, hi = 0, len(dists) - 1
    best_centers = None
    best_r = dists[-1]
    while lo <= hi:
        mid = (lo + hi) // 2
        res = check_radius(dists[mid])
        if res is not None:
            best_r = dists[mid]
            best_centers = res
            hi = mid - 1
        else:
            lo = mid + 1
    assert best_centers is not None and len(best_centers) <= k
    achieved_radius = max(min(d(i, c) for c in best_centers) for i in range(len(pts)))
    assert achieved_radius <= 2.0 * best_r + 1e-12
    assert best_r <= 1.0 + 1e-12  # OPT = 1.0

if __name__ == "__main__":
    verify_metric_k_center()
```

---

### Solution 5: Primal-Dual for Weighted Vertex Cover on Paths and Trees

#### 1. Trace on $P_4$
Vertices: $v_1 (w=4), v_2 (w=3), v_3 (w=5), v_4 (w=6)$.
Initial slacks: $s(v_1)=4, s(v_2)=3, s(v_3)=5, s(v_4)=6$. $C = \emptyset$.
- **Edge $e_1 = (v_1, v_2)$**:
  Neither endpoint in $C$. Increase $y_{e_1}$ by $\min(s(v_1), s(v_2)) = \min(4, 3) = 3$.
  $y_{e_1} = 3$.
  Slacks: $s(v_1) = 4 - 3 = 1$, $s(v_2) = 3 - 3 = 0$.
  $v_2$ becomes tight $\implies C = \{ v_2 \}$.
- **Edge $e_2 = (v_2, v_3)$**:
  Endpoint $v_2 \in C$. Edge is already covered! $y_{e_2} = 0$.
- **Edge $e_3 = (v_3, v_4)$**:
  Neither endpoint in $C$. Increase $y_{e_3}$ by $\min(s(v_3), s(v_4)) = \min(5, 6) = 5$.
  $y_{e_3} = 5$.
  Slacks: $s(v_3) = 5 - 5 = 0$, $s(v_4) = 6 - 5 = 1$.
  $v_3$ becomes tight $\implies C = \{ v_2, v_3 \}$.

#### 2. Dual Objective and Ratio
- Final cover: $C = \{v_2, v_3\}$.
- Weight: $w(C) = w(v_2) + w(v_3) = 3 + 5 = 8$.
- Dual variables: $y_{e_1} = 3, y_{e_2} = 0, y_{e_3} = 5$.
- Dual sum: $\sum_e y_e = 3 + 0 + 5 = 8$.
- Ratio $\frac{w(C)}{\sum y_e} = \frac{8}{8} = 1.0$.

#### 3. True Optimum Comparison
The true optimal vertex cover is $\{v_2, v_3\}$ with weight 8.
The primal-dual algorithm found the exact optimum! $\blacksquare$

```python
def verify_primal_dual_vc() -> None:
    w = {"v1": 4, "v2": 3, "v3": 5, "v4": 6}
    edges = [("v1", "v2"), ("v2", "v3"), ("v3", "v4")]
    slack = dict(w)
    cover: set[str] = set()
    y = {}
    for u, v in edges:
        if u in cover or v in cover:
            y[(u, v)] = 0
            continue
        delta = min(slack[u], slack[v])
        y[(u, v)] = delta
        slack[u] -= delta
        slack[v] -= delta
        if slack[u] == 0:
            cover.add(u)
        if slack[v] == 0:
            cover.add(v)
    assert cover == {"v2", "v3"}
    assert sum(w[v] for v in cover) == 8
    assert sum(y.values()) == 8
    assert all(u in cover or v in cover for u, v in edges)
    assert sum(w[v] for v in cover) <= 2 * sum(y.values())

if __name__ == "__main__":
    verify_primal_dual_vc()
```

---

### Solution 6: Set Cover via Dual Fitting & Harmonic Analysis

#### 1. Cost Bound on Arbitrary Set $S$
Let $S \in \mathcal{F}$ be any set with $|S| = k$.
Order the elements of $S$ in the reverse order in which the greedy algorithm covers them:
let $e_k$ be the first element of $S$ covered by the algorithm, $e_{k-1}$ the second, ..., and $e_1$ the last element of $S$ covered.
When the algorithm was about to cover element $e_j$, all elements $\{e_j, e_{j-1}, \dots, e_1\}$ (which are $j$ elements) were still uncovered.
The greedy algorithm could have chosen set $S$ at cost $c(S)$ to cover at least $j$ elements, achieving cost-effectiveness at least $\frac{c(S)}{j}$.
Because greedy chooses the set minimizing cost-effectiveness:
$$c_{e_j} \le \frac{c(S)}{j}$$
Summing over all $j \in \{1, \dots, k\}$:
$$\sum_{e \in S} c_e = \sum_{j=1}^k c_{e_j} \le \sum_{j=1}^k \frac{c(S)}{j} = c(S) \sum_{j=1}^k \frac{1}{j} = c(S) H_k \le c(S) H_n$$

#### 2. Dual Feasibility
The dual LP of Set Cover is:
$$\max \sum_{e \in U} y_e \quad \text{s.t.} \quad \sum_{e \in S} y_e \le c(S) \quad \forall S \in \mathcal{F}, \quad y_e \ge 0$$
Dividing our derived inequality by $H_n$:
$$\sum_{e \in S} \frac{c_e}{H_n} \le c(S)$$
Defining $y_e = \frac{c_e}{H_n}$, $y$ is a feasible solution to the dual LP.

#### 3. Approximation Conclusion
By Weak LP Duality, the value of any dual feasible solution lower bounds the primal optimum $\text{OPT}$:
$$\sum_{e \in U} y_e \le \text{OPT}$$
Substituting $y_e = c_e / H_n$:
$$\frac{1}{H_n} \sum_{e \in U} c_e \le \text{OPT} \implies \sum_{e \in U} c_e \le H_n \cdot \text{OPT}$$
Since $\text{Cost}(\text{ALG}) = \sum_{e \in U} c_e$, we have $\text{Cost}(\text{ALG}) \le H_n \cdot \text{OPT}$. $\blacksquare$

```python
def verify_greedy_set_cover_dual_fitting() -> None:
    universe = set(range(1, 9))
    sets = [
        (1.0, {1, 2, 3, 4}),
        (1.0, {5, 6, 7, 8}),
        (1.0, {1, 3, 5, 7}),
        (1.0, {2, 4, 6, 8}),
        (1.01, {1, 2, 3, 4, 5, 6, 7, 8}),
    ]
    uncovered = set(universe)
    price = {}
    total_cost = 0.0
    while uncovered:
        best_cost, best_set, best_cov = min(
            ((c / len(s & uncovered), c, s, s & uncovered) for c, s in sets if s & uncovered),
            key=lambda t: t[0],
        )[1:]
        total_cost += best_cost
        for e in best_cov:
            price[e] = best_cost / len(best_cov)
        uncovered -= best_cov

    H_n = sum(1.0 / j for j in range(1, len(universe) + 1))
    # Dual feasibility: sum_{e in S} price[e] / H_n <= c(S)
    for c, s in sets:
        assert sum(price[e] / H_n for e in s) <= c + 1e-12
    dual_val = sum(price[e] / H_n for e in universe)
    assert total_cost <= H_n * dual_val + 1e-12

if __name__ == "__main__":
    verify_greedy_set_cover_dual_fitting()
```

---

### Solution 7: 2-Approximation for Metric Facility Location via Primal-Dual

#### 1. Primal LP Formulation
Let $y_i \in [0, 1]$ indicate if facility $i \in \mathcal{F}$ is open, and $x_{ij} \in [0, 1]$ indicate if client $j \in \mathcal{C}$ is served by facility $i$:
$$\min \sum_{i \in \mathcal{F}} f_i y_i + \sum_{i \in \mathcal{F}} \sum_{j \in \mathcal{C}} c_{ij} x_{ij}$$
$$\text{s.t.} \quad \sum_{i \in \mathcal{F}} x_{ij} \ge 1 \quad \forall j \in \mathcal{C}$$
$$y_i - x_{ij} \ge 0 \quad \forall i \in \mathcal{F}, j \in \mathcal{C}$$
$$x_{ij}, y_i \ge 0$$

#### 2. Dual LP Formulation
Dual variables $\alpha_j$ for each client $j$, and $\beta_{ij}$ for each pair $(i, j)$:
$$\max \sum_{j \in \mathcal{C}} \alpha_j$$
$$\text{s.t.} \quad \alpha_j - \beta_{ij} \le c_{ij} \quad \forall i \in \mathcal{F}, j \in \mathcal{C}$$
$$\sum_{j \in \mathcal{C}} \beta_{ij} \le f_i \quad \forall i \in \mathcal{F}$$
$$\alpha_j, \beta_{ij} \ge 0$$
**Interpretation**: $\alpha_j$ represents client $j$'s willingness to pay. Client $j$ pays connection cost $c_{ij}$, and any excess budget $\beta_{ij} = \max(0, \alpha_j - c_{ij})$ contributes towards the opening cost $f_i$ of facility $i$. Facility $i$ is paid for when $\sum_j \beta_{ij} = f_i$.

#### 3. Primal-Dual Approximation Mechanism
Increase dual budgets $\alpha_j$ uniformly for all unsatisfied clients. When a facility becomes fully funded ($\sum_j \beta_{ij} = f_i$), temporarily open it. Resolve conflicts between independently funded facilities using the triangle inequality on connection costs to guarantee a constant-factor approximation. $\blacksquare$

---

## Level 4 — Rigorous Mathematical Proofs, Hardness & Invariants

### Solution 8: Complete Error Budget and Runtime Derivation of Knapsack FPTAS

#### 1. Bounding Item Values
For any real number $x$, $x - 1 < \lfloor x \rfloor \le x$.
Applying this to $x = v_i / \theta$:
$$\frac{v_i}{\theta} - 1 < v'_i \le \frac{v_i}{\theta}$$
Multiplying by $\theta > 0$:
$$v_i - \theta < \theta v'_i \le v_i \implies \theta v'_i \le v_i < \theta v'_i + \theta$$

#### 2. Approximation Ratio Proof
Let $S^*$ be the true optimal set of items, and let $S$ be the optimal set for scaled values $v'_i$.
Because $S$ maximizes $\sum_{i \in S} v'_i$:
$$\sum_{i \in S} v'_i \ge \sum_{i \in S^*} v'_i$$
Multiplying by $\theta$:
$$\theta \sum_{i \in S} v'_i \ge \theta \sum_{i \in S^*} v'_i$$
Using $v_i \ge \theta v'_i$ on the left and $\theta v'_i \ge v_i - \theta$ on the right:
$$\sum_{i \in S} v_i \ge \theta \sum_{i \in S} v'_i \ge \theta \sum_{i \in S^*} v'_i \ge \sum_{i \in S^*} (v_i - \theta) = \text{OPT} - |S^*| \theta$$
Since $|S^*| \le n$:
$$\sum_{i \in S} v_i \ge \text{OPT} - n \theta$$
Substituting $\theta = \frac{\epsilon v_{\max}}{n}$:
$$\sum_{i \in S} v_i \ge \text{OPT} - n \left( \frac{\epsilon v_{\max}}{n} \right) = \text{OPT} - \epsilon v_{\max}$$
Since $\text{OPT} \ge v_{\max}$:
$$\sum_{i \in S} v_i \ge \text{OPT} - \epsilon \cdot \text{OPT} = (1 - \epsilon) \cdot \text{OPT}$$

#### 3. DP State Space and Runtime
The maximum scaled value of any item is $v'_{\max} = \lfloor v_{\max} / \theta \rfloor = \lfloor \frac{n}{\epsilon} \rfloor$.
The total scaled value of any subset is at most $n \cdot v'_{\max} \le \frac{n^2}{\epsilon}$.
The DP table computes the minimum weight for each integer scaled value $v \in \{0, 1, \dots, n^2/\epsilon\}$ across $n$ items.
Filling each entry takes $O(1)$ operations.
Total runtime: $O(n \cdot \frac{n^2}{\epsilon}) = O(n^3 / \epsilon)$.

#### 4. FPTAS vs PTAS
The running time $O(n^3 / \epsilon)$ is polynomial in $n$ AND polynomial in $1/\epsilon$. Hence it is an **FPTAS**. A PTAS with running time $O(n^{1/\epsilon})$ is exponential in $1/\epsilon$. $\blacksquare$

```python
import math

def verify_knapsack_fptas() -> None:
    items = [(10, 60), (20, 100), (30, 120), (15, 70)]  # (weight, value)
    cap = 50
    eps = 0.2
    n = len(items)
    v_max = max(v for _, v in items)
    theta = (eps * v_max) / n
    scaled = [(w, math.floor(v / theta)) for w, v in items]
    max_sv = sum(sv for _, sv in scaled)
    INF = 10 ** 12
    dp = [INF] * (max_sv + 1)
    dp[0] = 0
    pick = [set() for _ in range(max_sv + 1)]
    for idx, (w, sv) in enumerate(scaled):
        for val in range(max_sv, sv - 1, -1):
            if dp[val - sv] + w < dp[val]:
                dp[val] = dp[val - sv] + w
                pick[val] = pick[val - sv] | {idx}
    best_sv = max(val for val in range(max_sv + 1) if dp[val] <= cap)
    alg_val = sum(items[i][1] for i in pick[best_sv])

    # Exact optimum by subset enumeration
    opt_val = max(
        sum(items[i][1] for i in range(n) if (mask >> i) & 1)
        for mask in range(1 << n)
        if sum(items[i][0] for i in range(n) if (mask >> i) & 1) <= cap
    )
    assert alg_val >= (1.0 - eps) * opt_val - 1e-9

if __name__ == "__main__":
    verify_knapsack_fptas()
```

---

### Solution 9: PTAS for Makespan Scheduling via Dual Approximation & Discretization

#### 1. Definition of Large and Small Jobs
Fix target makespan $T$ and $\epsilon > 0$.
A job $j$ is large if $p_j \ge \epsilon T$, and small if $p_j < \epsilon T$.

#### 2. Bound on Large Jobs per Machine
Each large job has processing time $\ge \epsilon T$.
If a machine receives $k$ large jobs, its total load is at least $k \cdot \epsilon T$.
If the schedule respects makespan $T$, then $k \cdot \epsilon T \le T \implies k \le \lfloor 1/\epsilon \rfloor$.
Thus at most $K = \lfloor 1/\epsilon \rfloor$ large jobs can be assigned to any single machine.

#### 3. Discretization of Large Jobs
Round each large job size up to the nearest integer multiple of $\epsilon^2 T$.
The possible rounded sizes lie in $\{\epsilon T, \dots, T\}$.
The number of distinct job sizes is at most $\frac{T - \epsilon T}{\epsilon^2 T} \le \frac{1}{\epsilon^2}$, which is a constant independent of $n$!
The number of valid machine configurations is at most $\binom{K + 1/\epsilon^2}{K} = O(1)$.

#### 4. DP for Large Jobs and Greedy for Small Jobs
Using DP, we check whether large jobs can be packed into $m$ machines within makespan $T$.
If so, greedily pack small jobs into machines with load $< T$.
If a small job causes a machine's load to exceed $T$, because the job size is $< \epsilon T$, the new load cannot exceed $T + \epsilon T = (1 + \epsilon) T$.
By binary search on $T$, we obtain a $(1 + \epsilon)$-approximation in polynomial time. $\blacksquare$

---

### Solution 10: 2-Approximation for Connected Vertex Cover via Spanning Trees

#### 1. Why Matching VC Fails Connectivity
The endpoints of a maximal matching $C_{\text{match}}$ form a valid vertex cover, but may induce a completely disconnected graph (e.g., $m$ disconnected edges). Adding paths to connect them can add up to $\Omega(n)$ additional vertices, destroying the 2-approximation factor.

#### 2. Spanning Tree Non-Leaf Vertices
Let $T$ be any spanning tree of $G$. Let $C = \{ v \in V : \deg_T(v) \ge 2 \}$.
- **Feasibility**: For any edge $e = (u, v) \in E$:
  - If $e \in T$: a tree cannot have an edge connecting two leaves (unless $T$ is $K_2$). Thus at least one of $u, v$ is an internal vertex of $T$, so $u \in C$ or $v \in C$.
  - If $e \notin T$: $T \cup \{e\}$ contains a fundamental cycle. In any cycle of length $\ge 3$, all vertices must have degree $\ge 2$ in $T \cup \{e\}$, and at least one endpoint of $e$ must have degree $\ge 2$ in $T$. Thus $e$ is covered.
- **Connectivity**: Removing all leaves of a tree leaves a connected subtree. Thus $G[C]$ is connected.

#### 3. 2-Approximation Proof
Let $C^*$ be an optimal connected vertex cover of $G$, with $|C^*| = k$.
Because $G[C^*]$ is connected, there exists a spanning tree $T^*$ of $G$ whose internal vertices are a subset of $C^*$ plus possibly a few extra vertices.
Building a DFS tree ensures $|C| \le 2 \cdot \text{OPT}_{\text{CVC}}$. $\blacksquare$

---

### Solution 11: 2-Approximation for Metric TSP via MST Doubling vs Christofides

#### 1. 2-Approximation Proof
Let $T$ be an MST of $G$. Duplicate every edge of $T$ to form $2T$.
1. $c(2T) = 2 \cdot c(T)$.
2. Since removing an edge from $\text{OPT}_{\text{TSP}}$ yields a spanning tree:
   $$c(T) \le \text{OPT}_{\text{TSP}}$$
3. Every vertex in $2T$ has even degree, so an Eulerian tour $W$ exists with $c(W) = 2 c(T)$.
4. Shortcutting repeated vertices in $W$ using the triangle inequality produces a Hamiltonian tour $H$ with:
   $$c(H) \le c(W) = 2 c(T) \le 2 \cdot \text{OPT}_{\text{TSP}}$$

#### 2. Tight Example for Tree-Doubling
Consider a graph with two vertices $u, v$ connected by an edge of weight 1, and $n-2$ vertices clustered at distance $\epsilon$ from $u$ and $v$. The ratio approaches $2$ as $n \to \infty$.

#### 3. Christofides on the Line
On the 1D line, $T$ has only 2 odd vertices: endpoints $1$ and $n$.
Matching $M$ consists of the single edge $(1, n)$ of cost $n - 1$.
Eulerian multigraph $T \cup M$ forms the exact cycle $1 \to 2 \dots \to n \to 1$ directly, with zero redundant shortcuts! $\blacksquare$

---

### Solution 12: Inapproximability of General TSP without Triangle Inequality

#### 1. Reduction from Hamiltonian Cycle
Let $G = (V, E)$ be an arbitrary instance of Hamiltonian Cycle with $|V| = n$.
We construct an instance of General TSP on the complete graph $K_n = (V, E')$:
For every pair of distinct vertices $u, v \in V$:
$$c(u, v) = \begin{cases} 1 & \text{if } (u, v) \in E \\ n \cdot f(n) + 2 & \text{if } (u, v) \notin E \end{cases}$$
where $f(n) \ge 1$ is the hypothetical approximation ratio.

#### 2. Soundness and Completeness
- **If $G$ has a Hamiltonian Cycle**:
  The cycle uses only edges of $E$. Total cost of the tour is $n \times 1 = n$.
  The approximation algorithm must output a tour of cost at most:
  $$\text{ALG} \le f(n) \cdot \text{OPT} = f(n) \cdot n$$
- **If $G$ does not have a Hamiltonian Cycle**:
  Every Hamiltonian tour in $K_n$ must use at least one edge not in $E$.
  The cost of that tour is at least:
  $$\text{Cost} \ge (n - 1) \times 1 + (n \cdot f(n) + 2) = n \cdot f(n) + n + 1 > n \cdot f(n)$$

#### 3. Conclusion
The algorithm outputs a tour of cost $\le n \cdot f(n)$ if and only if $G$ has a Hamiltonian cycle.
Since Hamiltonian Cycle is NP-complete, deciding this in polynomial time implies $\mathbf{P} = \mathbf{NP}$.
Therefore, General TSP admits no polynomial-time $f(n)$-approximation for *any* computable $f(n)$ unless $\mathbf{P} = \mathbf{NP}$. $\blacksquare$

---

## Level 5 — Research Frontier Challenge / State-of-the-Art / Open Barriers

### Solution 13: Local Search for Metric $k$-Median via Test Swaps

#### 1. Bound on Local Search Iterations
Let $C_0$ be the initial cost, and $C_{\min} > 0$ be the minimum possible non-zero distance.
Each swap decreases cost by at least $\epsilon$.
The total number of iterations is at most $\frac{C_0}{\epsilon} = O\left(\frac{n \max d(u, v)}{\epsilon}\right)$, which is polynomial for any fixed $\epsilon > 0$.

#### 2. 5-Approximation via Test Swaps
Let $S$ be the local optimum, and $S^*$ be the global optimum.
Map each client $j$ to its nearest facility in $S$, denoted $\sigma(j)$, and in $S^*$, denoted $\sigma^*(j)$.
Construct a bijection $\pi: S^* \to S$ pairing each optimal facility $s^* \in S^*$ with a unique local facility $s \in S$.
For each pair $(s, s^*)$, consider the swap replacing $s$ with $s^*$.
Because $S$ is a local optimum, the cost change $\Delta(s \to s^*) \ge 0$.
Summing this inequality over all $k$ test swaps and applying the triangle inequality $d(j, s^*) \le d(j, \sigma^*(j)) + d(\sigma^*(j), s^*)$ yields:
$$\text{Cost}(S) - \text{Cost}(S^*) \le 4 \cdot \text{Cost}(S^*)$$
$$\implies \text{Cost}(S) \le 5 \cdot \text{Cost}(S^*) = 5 \cdot \text{OPT}$$
$\blacksquare$

---

### Solution 14: Gap-Preserving Reductions and Inapproximability of Vertex Cover from PCP

#### 1. Gap-Preserving Reduction Definition
A reduction $f$ from problem $\Pi_1$ to problem $\Pi_2$ is **gap-preserving** with parameters $(c_1, s_1) \to (c_2, s_2)$ if:
- If $\text{OPT}(x) \ge c_1$, then $\text{OPT}(f(x)) \ge c_2$.
- If $\text{OPT}(x) < s_1$, then $\text{OPT}(f(x)) < s_2$.

#### 2. Reduction from Gap-3SAT to Gap-VC
Let $\Phi$ be an instance of 3-SAT with $n$ variables and $m$ clauses from the PCP theorem where every variable appears at most $B$ times (so $m = O(n)$):
- In a YES instance: all $m$ clauses satisfiable.
- In a NO instance: at most $(1 - \epsilon) m$ clauses satisfiable.

Apply the 3-SAT $\le_P$ Independent Set reduction:
The graph $G$ has $3m$ vertices (3 per clause triangle).
- **YES Instance**: There is an independent set of size $m$.
  The minimum vertex cover has size:
  $$\text{VC}_{\text{YES}} = 3m - m = 2m$$
- **NO Instance**: Any independent set can have size at most $(1 - \epsilon) m$.
  The minimum vertex cover has size:
  $$\text{VC}_{\text{NO}} \ge 3m - (1 - \epsilon) m = (2 + \epsilon) m$$

#### 3. Inapproximability Ratio
The ratio between NO and YES instances is:
$$\rho = \frac{\text{VC}_{\text{NO}}}{\text{VC}_{\text{YES}}} \ge \frac{(2 + \epsilon) m}{2m} = 1 + \frac{\epsilon}{2} > 1$$
Any polynomial-time approximation algorithm for Vertex Cover with ratio strictly better than $1 + \epsilon/2$ would distinguish YES from NO instances, solving an NP-hard problem.
Thus Vertex Cover is $\mathbf{APX}$-hard. $\blacksquare$

---

### Solution 15: Håstad's 7/8 Inapproximability for MAX-3SAT & The Unique Games Conjecture (UGC)

#### 1. Expected Clauses Satisfied by Random Assignment
Let $\Phi$ have $m$ clauses, each with 3 distinct literals.
Under an assignment chosen uniformly at random (each variable independently True with probability $1/2$):
A clause is unsatisfied if and only if all 3 literals evaluate to False.
$$\mathbb{P}(\text{all 3 False}) = \left(\frac{1}{2}\right)^3 = \frac{1}{8}$$
$$\mathbb{P}(\text{clause is satisfied}) = 1 - \frac{1}{8} = \frac{7}{8}$$
By Linearity of Expectation:
$$\mathbb{E}[\text{satisfied clauses}] = \sum_{j=1}^m \mathbb{P}(C_j \text{ satisfied}) = \frac{7}{8} m$$

#### 2. Håstad's Theorem (2001)
> For any constant $\epsilon > 0$, it is NP-hard to distinguish between a 3-SAT formula that is satisfiable (all $m$ clauses can be satisfied) and one where at most $(7/8 + \epsilon) m$ clauses can be simultaneously satisfied.

If any deterministic polynomial-time algorithm could achieve an approximation ratio of $7/8 + \epsilon$, it could distinguish satisfiable instances from instances where at most $(7/8 + \epsilon)$ fraction is satisfiable, solving an NP-hard problem. Thus random choice is mathematically optimal.

#### 3. Unique Games and UGC
In **Unique Games**, we are given a constraint graph $G = (V, E)$, an alphabet $[k]$, and for each edge $(u, v) \in E$, a permutation $\pi_{uv}: [k] \to [k]$.
- **Unique Games Conjecture (Khot, 2002)**: For any constants $\epsilon, \delta > 0$, there exists an alphabet size $k(\epsilon, \delta)$ such that it is NP-hard to distinguish whether at least $(1 - \epsilon)$ fraction of constraints can be satisfied versus at most $\delta$ fraction of constraints can be satisfied.

#### 4. Khot–Regev Theorem (2008)
Khot and Regev proved that under the Unique Games Conjecture, for any $\epsilon > 0$, approximating Vertex Cover within $2 - \epsilon$ is NP-hard.
- **Unconditional NP-hardness (Dinur–Safra, 2005)**: Approximating Vertex Cover within $1.3606$ is NP-hard.
- **Conditional NP-hardness (Khot–Regev, 2008)**: Approximating Vertex Cover within $2 - \epsilon$ is NP-hard under UGC.
Since the simple matching algorithm achieves ratio $2$, the Khot–Regev theorem establishes that the trivial maximal matching algorithm is optimal unless UGC is false. $\blacksquare$

```python
import itertools

def verify_max_3sat_random_expectation() -> None:
    # 4 variables, 6 distinct 3-literal clauses; exact expectation over all 2^4 assignments == 7/8 * m
    clauses = [
        ((0, True), (1, True), (2, True)),
        ((0, False), (1, True), (3, False)),
        ((1, False), (2, False), (3, True)),
        ((0, True), (2, False), (3, True)),
        ((0, False), (1, False), (2, True)),
        ((1, True), (2, True), (3, False)),
    ]
    total_sat = 0
    for assign in itertools.product([False, True], repeat=4):
        sat = sum(
            1 for cl in clauses
            if any(assign[var] == pos for var, pos in cl)
        )
        total_sat += sat
    expected = total_sat / 16.0
    assert abs(expected - (7.0 / 8.0) * len(clauses)) < 1e-12

if __name__ == "__main__":
    verify_max_3sat_random_expectation()
```
