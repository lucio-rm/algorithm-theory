# Solutions: Graph Foundations (`solutions.md`)

**Module**: `00.3` — Stage 00: Prerequisites and Foundations  
**Problem Statements**: [`problems.md`](problems.md)

---

<a id="solution-1"></a>
### Solution 1: Handshaking Parity & Representation Space

1. **Proof of Even Number of Odd-Degree Vertices**:
   Let $G = (V, E)$ be an undirected graph. By the Handshaking Lemma:
   $$
   \sum_{v \in V} \deg(v) = 2|E|.
   $$
   Partition $V$ into two disjoint sets: $V_{\text{even}} = \{v \in V : \deg(v) \text{ is even}\}$ and $V_{\text{odd}} = \{v \in V : \deg(v) \text{ is odd}\}$.
   $$
   \sum_{v \in V_{\text{even}}} \deg(v) + \sum_{v \in V_{\text{odd}}} \deg(v) = 2|E|.
   $$
   The total sum $2|E|$ is an even integer. The first sum $\sum_{v \in V_{\text{even}}} \deg(v)$ is a sum of even integers, which is also even. Subtracting it from both sides:
   $$
   \sum_{v \in V_{\text{odd}}} \deg(v) = 2|E| - \sum_{v \in V_{\text{even}}} \deg(v) = \text{even}.
   $$
   A sum of odd integers is even if and only if the number of terms $|V_{\text{odd}}|$ is **even**. $\blacksquare$

2. **Memory Analysis for Social Network**:
   Here $|V| = 2 \times 10^6$ and average degree $\bar{d} = 150 \implies |E| = \frac{|V| \times \bar{d}}{2} = 1.5 \times 10^8$.
   - **Adjacency Matrix**:
     $$
     |V|^2 = (2 \times 10^6)^2 = 4 \times 10^{12} \text{ cells}.
     $$
     At 1 byte per entry, this requires $4 \times 10^{12} \text{ bytes} \approx 4{,}000 \text{ GB} = 4 \text{ TB}$ of RAM.
   - **Adjacency List**:
     Each undirected edge $(u, v)$ is stored twice (once in $u$'s list and once in $v$'s list).
     Total directed entries $= 2|E| = 3 \times 10^8$.
     At 8 bytes per pointer/neighbor entry:
     $$
     (3 \times 10^8) \times 8 \text{ bytes} = 2.4 \times 10^9 \text{ bytes} \approx 2.4 \text{ GB} \text{ of RAM}.
     $$
   - **Conclusion**: The Adjacency List is over $1{,}600\times$ more memory-efficient and easily fits into standard computer memory, whereas 4 TB requires a specialized multi-server cluster.

---

<a id="solution-2"></a>
### Solution 2: BFS Level Traversal & Exact Distance Filtering

```python
from collections import deque
from typing import Any, List


def vertices_at_distance_n(graph, v: Any, n: int) -> List[Any]:
    if not graph.has_vertex(v) or n < 0:
        return []
    if n == 0:
        return [v]

    visited = {v}
    queue = deque([(v, 0)])
    result = []

    while queue:
        curr, dist = queue.popleft()
        if dist == n:
            result.append(curr)
            # Since BFS is monotonic, further nodes popped at dist == n cannot have dist < n.
            # Nodes pushed will have dist = n + 1, so we do not expand beyond dist == n.
            continue
        if dist > n:
            break

        for neighbor in graph.neighbors(curr):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, dist + 1))

    return result
```

- **Complexity**:
  - **Time**: $O(V + E)$ in the worst case (or strictly bounded by the size of the ball $B(v, n)$ if terminated early).
  - **Space**: $O(V)$ for the `visited` set and FIFO queue.

---

<a id="solution-3"></a>
### Solution 3: Two-Bus Student Assignment (Bipartite 2-Coloring)

```python
from collections import deque
from typing import Any, List, Optional, Set, Tuple


def assign_buses(
    graph,
) -> Tuple[Optional[List[Any]], Optional[List[Any]], Optional[List[Any]]]:
    color = {}
    parent = {}

    for start in graph.vertices():
        if start in color:
            continue

        color[start] = 0
        parent[start] = None
        queue = deque([start])

        while queue:
            u = queue.popleft()
            for v in graph.neighbors(u):
                if v not in color:
                    color[v] = 1 - color[u]
                    parent[v] = u
                    queue.append(v)
                elif color[v] == color[u]:
                    # Conflict found! Construct odd cycle certificate
                    path_u, curr = [], u
                    while curr is not None:
                        path_u.append(curr)
                        curr = parent[curr]

                    path_v, curr = [], v
                    while curr is not None:
                        path_v.append(curr)
                        curr = parent[curr]

                    set_v = set(path_v)
                    lca = next(node for node in path_u if node in set_v)

                    u_to_lca = []
                    for node in path_u:
                        u_to_lca.append(node)
                        if node == lca:
                            break

                    v_to_lca = []
                    for node in path_v:
                        if node == lca:
                            break
                        v_to_lca.append(node)

                    odd_cycle = u_to_lca + list(reversed(v_to_lca)) + [u]
                    return None, None, odd_cycle

    bus_1 = [v for v, c in color.items() if c == 0]
    bus_2 = [v for v, c in color.items() if c == 1]
    return bus_1, bus_2, None
```

- **Complexity**: $O(V + E)$ time, $O(V)$ space. Every vertex is enqueued at most once, and every edge is checked at most twice.

---

<a id="solution-4"></a>
### Solution 4: Deadlock Cycle Extraction in Microservices

```python
from typing import Any, List, Optional


def find_deadlock_cycle(graph) -> List[Any]:
    # 0 = UNVISITED, 1 = VISITING (in recursion stack), 2 = VISITED
    state = {v: 0 for v in graph.vertices()}
    parent = {v: None for v in graph.vertices()}
    cycle = []

    def dfs(u: Any) -> bool:
        state[u] = 1
        for v in graph.neighbors(u):
            if state[v] == 1:
                # Back edge (u, v) detected!
                curr = u
                cycle.append(v)
                while curr != v:
                    cycle.append(curr)
                    curr = parent[curr]
                cycle.append(v)
                cycle.reverse()
                return True
            elif state[v] == 0:
                parent[v] = u
                if dfs(v):
                    return True
        state[u] = 2
        return False

    for node in graph.vertices():
        if state[node] == 0:
            if dfs(node):
                return cycle
    return []
```

- **Complexity**: $O(V + E)$ time, $O(V)$ space. Follows the classical DFS back-edge theorem.

---

<a id="solution-5"></a>
### Solution 5: Curriculum Semester Planning via Topological Generations

```python
from collections import deque
from typing import Any, List


def curriculum_plan(graph) -> List[List[Any]]:
    in_deg = {v: graph.in_degree(v) for v in graph.vertices()}
    queue = deque([v for v, deg in in_deg.items() if deg == 0])

    semesters = []
    total_processed = 0

    while queue:
        current_semester = []
        # Process the entire batch of current zero-in-degree nodes
        for _ in range(len(queue)):
            u = queue.popleft()
            current_semester.append(u)
            total_processed += 1
            for v in graph.neighbors(u):
                in_deg[v] -= 1
                if in_deg[v] == 0:
                    queue.append(v)
        semesters.append(current_semester)

    if total_processed != len(graph):
        raise ValueError("Curriculum contains circular dependencies; graduation impossible.")

    return semesters
```

- **Complexity**: $O(V + E)$ time and $O(V)$ space. This computes the length of the longest path in a DAG in linear time.

---

<a id="solution-6"></a>
### Solution 6: Alien Dictionary Alphabet Ordering

```python
from collections import deque
from typing import Dict, List, Set


def alien_order(words: List[str]) -> List[str]:
    adj: Dict[str, Set[str]] = {}
    in_deg: Dict[str, int] = {}

    for word in words:
        for char in word:
            if char not in adj:
                adj[char] = set()
                in_deg[char] = 0

    # Build dependency edges by comparing adjacent words
    for i in range(len(words) - 1):
        w1, w2 = words[i], words[i + 1]
        min_len = min(len(w1), len(w2))
        # Check invalid prefix case: e.g. "abc" comes after "abcd"
        if len(w1) > len(w2) and w1.startswith(w2):
            return []

        for j in range(min_len):
            if w1[j] != w2[j]:
                if w2[j] not in adj[w1[j]]:
                    adj[w1[j]].add(w2[j])
                    in_deg[w2[j]] += 1
                break

    # Kahn's Algorithm
    queue = deque([c for c, deg in in_deg.items() if deg == 0])
    order = []

    while queue:
        u = queue.popleft()
        order.append(u)
        for v in adj[u]:
            in_deg[v] -= 1
            if in_deg[v] == 0:
                queue.append(v)

    if len(order) < len(in_deg):
        return []  # Cyclic dependency detected
    return order
```

- **Complexity**:
  - **Time**: $O(N + A)$ where $N$ is total length of all words and $A$ is alphabet size ($\le 26$).
  - **Space**: $O(A + A^2) = O(1)$ since $A \le 26$.

---

<a id="solution-7"></a>
### Solution 7: Network Diameter & Six Degrees of Separation

```python
from collections import deque
import math
from typing import Any


def graph_diameter(graph) -> float:
    if len(graph) <= 1:
        return 0.0

    max_dist = 0

    for start in graph.vertices():
        dists = {v: math.inf for v in graph.vertices()}
        dists[start] = 0
        queue = deque([start])

        while queue:
            u = queue.popleft()
            for v in graph.neighbors(u):
                if dists[v] == math.inf:
                    dists[v] = dists[u] + 1
                    queue.append(v)

        for d in dists.values():
            if d == math.inf:
                return math.inf  # Graph is disconnected
            if d > max_dist:
                max_dist = d

    return float(max_dist)
```

- **Complexity**: $V$ iterations of BFS $\implies O(V(V + E))$ time. Space is $O(V)$. If $G$ is disconnected, diameter is $\infty$.

---

<a id="solution-8"></a>
### Solution 8: Shortest Path with $K=2$ Quantum Leaps (Multi-Layer Graph)

1. **Graph Layering Construction**:
   Let the state be $(u, k)$, where $u \in V$ is the vertex and $k \in \{0, 1, 2\}$ is the number of leaps used.
   - Vertices in $G'$: $V' = V \times \{0, 1, 2\}$, so $|V'| = 3|V|$.
   - Edges in $G'$: For each original edge $(u, v) \in E$ with weight $w$:
     - Normal traversal: $(u, k) \to (v, k)$ with weight $w$ for $k \in \{0, 1, 2\}$.
     - Quantum leap: $(u, k) \to (v, k + 1)$ with weight $0$ for $k \in \{0, 1\}$.
   - Total edges: $|E'| = 3|E| + 2|E| = 5|E|$.
2. **Dijkstra on Expanded Graph**:
   Run Dijkstra from source $(s, 0)$ to find the minimum distance to $\min_{k \in \{0, 1, 2\}} d[(t, k)]$.

```python
import heapq
import math
from typing import Any


def delorean_shortest_path(graph, s: Any, t: Any, max_leaps: int = 2) -> float:
    # State: (distance, vertex, leaps_used)
    pq = [(0.0, s, 0)]
    dist = {}
    dist[(s, 0)] = 0.0

    while pq:
        d, u, k = heapq.heappop(pq)
        if d > dist.get((u, k), math.inf):
            continue
        if u == t:
            # First time t is popped across any leap count is not necessarily min unless all d's checked,
            # but pq pops globally smallest d! So this is optimal.
            return d

        for v, weight in graph.neighbors(u).items():
            # Option 1: Normal traversal
            if d + weight < dist.get((v, k), math.inf):
                dist[(v, k)] = d + weight
                heapq.heappush(pq, (d + weight, v, k))

            # Option 2: Quantum leap (if leaps remaining)
            if k < max_leaps:
                if d + 0.0 < dist.get((v, k + 1), math.inf):
                    dist[(v, k + 1)] = d + 0.0
                    heapq.heappush(pq, (d + 0.0, v, k + 1))

    return min(dist.get((t, k), math.inf) for k in range(max_leaps + 1))
```

- **Complexity**: $O((V' + E') \log V') = O((K \cdot V + K \cdot E) \log (K \cdot V)) = O((V + E) \log V)$ for constant $K = 2$.

---

<a id="solution-9"></a>
### Solution 9: Minimum Spanning Tree with Mandatory Edges

```python
from typing import Any, List, Set, Tuple


class _UF:

    def __init__(self, elements: List[Any]):
        self.parent = {x: x for x in elements}
        self.rank = {x: 0 for x in elements}

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            self.parent[rx] = ry
        elif self.rank[rx] > self.rank[ry]:
            self.parent[ry] = rx
        else:
            self.parent[ry] = rx
            self.rank[rx] += 1
        return True


def constrained_mst(
    graph, mandatory_edges: List[Tuple[Any, Any]]
) -> Tuple[List[Tuple[Any, Any, float]], float]:
    uf = _UF(graph.vertices())
    mst_edges = []
    total_weight = 0.0

    # 1. Force mandatory edges first
    for u, v in mandatory_edges:
        if not graph.has_edge(u, v):
            raise ValueError(f"Mandatory edge ({u}, {v}) not in graph.")
        w = graph.get_weight(u, v)
        if not uf.union(u, v):
            raise ValueError("Mandatory edges contain a cycle!")
        mst_edges.append((u, v, w))
        total_weight += w

    # 2. Sort all remaining edges
    mandatory_set = {tuple(sorted((u, v))) for u, v in mandatory_edges}
    remaining_edges = [
        (u, v, w)
        for u, v, w in graph.edges()
        if tuple(sorted((u, v))) not in mandatory_set
    ]
    remaining_edges.sort(key=lambda e: e[2])

    # 3. Kruskal on remaining edges
    for u, v, w in remaining_edges:
        if uf.union(u, v):
            mst_edges.append((u, v, w))
            total_weight += w
            if len(mst_edges) == len(graph) - 1:
                break

    if len(mst_edges) != len(graph) - 1:
        raise ValueError("Graph is not connected.")

    return mst_edges, total_weight
```

- **Proof of Optimality**: By contracting each component formed by the mandatory edges into a single super-vertex, the problem reduces to finding an unconstrained MST on the contracted graph. By the Cut Property, Kruskal's algorithm on the contracted graph produces the strictly optimal completion. $\blacksquare$
- **Complexity**: $O(E \log E) = O(E \log V)$ time and $O(V + E)$ space.

---

<a id="solution-10"></a>
### Solution 10: Archipelago Shortest Waypoint Path

```python
import heapq
import math
from typing import Any, List, Optional, Tuple


def _dijkstra_paths(graph, src: Any):
    dist = {v: math.inf for v in graph.vertices()}
    parent = {v: None for v in graph.vertices()}
    dist[src] = 0.0
    pq = [(0.0, src)]

    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in graph.neighbors(u).items():
            if d + w < dist[v]:
                dist[v] = d + w
                parent[v] = u
                heapq.heappush(pq, (dist[v], v))
    return dist, parent


def _reconstruct_path(parent, target):
    path = []
    curr = target
    while curr is not None:
        path.append(curr)
        curr = parent[curr]
    path.reverse()
    return path


def waypoint_shortest_path(
    graph, start: Any, waypoint: Any, end: Any
) -> Tuple[List[Any], float]:
    d1, p1 = _dijkstra_paths(graph, start)
    d2, p2 = _dijkstra_paths(graph, waypoint)

    if d1[waypoint] == math.inf or d2[end] == math.inf:
        raise ValueError("Path through waypoint is unreachable.")

    path1 = _reconstruct_path(p1, waypoint)
    path2 = _reconstruct_path(p2, end)

    # Avoid duplicating the waypoint node
    full_path = path1 + path2[1:]
    total_cost = d1[waypoint] + d2[end]
    return full_path, total_cost
```

- **Complexity**: Running Dijkstra twice takes $2 \times O((V + E) \log V) = O((V + E) \log V)$ time.

---

<a id="solution-11"></a>
### Solution 11: Mother Vertex in Linear Time $O(V + E)$

1. **Algorithm**:
   - Perform standard DFS on graph $G$.
   - Keep track of the last vertex $v^*$ finished during the DFS traversal.
   - Run a single BFS or DFS starting at $v^*$.
   - If this search visits all $|V|$ vertices, $v^*$ is a mother vertex. Otherwise, no mother vertex exists.
2. **Proof of Correctness**:
   - In any DAG, the vertex with the latest finishing time in a DFS must belong to a **source component** (in-degree 0 in the condensation DAG).
   - If a mother vertex exists in $G$, it must be capable of reaching all vertices, meaning it must belong to a source component.
   - If there were two distinct source components $C_1$ and $C_2$, neither could reach the other, implying no mother vertex could exist at all.
   - Thus, if a mother vertex exists, it must belong to the unique source component, which is guaranteed to contain the last-finishing vertex $v^*$.
   - Verification via BFS confirms whether $v^*$ actually reaches all vertices in $O(V + E)$ time. $\blacksquare$

```python
from collections import deque
from typing import Any, Optional


def find_mother_vertex(graph) -> Optional[Any]:
    visited = set()
    last_finished = None

    def dfs(u: Any):
        visited.add(u)
        for v in graph.neighbors(u):
            if v not in visited:
                dfs(v)
        nonlocal last_finished
        last_finished = u

    for node in graph.vertices():
        if node not in visited:
            dfs(node)

    if last_finished is None:
        return None

    # Verification pass
    check_visited = set()
    queue = deque([last_finished])
    check_visited.add(last_finished)

    while queue:
        curr = queue.popleft()
        for v in graph.neighbors(curr):
            if v not in check_visited:
                check_visited.add(v)
                queue.append(v)

    return last_finished if len(check_visited) == len(graph) else None
```

- **Complexity**: $O(V + E)$ time, $O(V)$ space.

---

<a id="solution-12"></a>
### Solution 12: Arbitrage Detection in Foreign Exchange

1. **Mathematical Transformation**:
   We seek a directed cycle $C = \langle v_1, v_2, \dots, v_k, v_1 \rangle$ such that:
   $$
   \prod_{i=1}^k R[v_i][v_{i+1}] > 1 \iff \ln\left(\prod_{i=1}^k R[v_i][v_{i+1}]\right) > 0 \iff \sum_{i=1}^k \ln(R[v_i][v_{i+1}]) > 0.
   $$
   Negating both sides:
   $$
   \sum_{i=1}^k \bigl(-\ln R[v_i][v_{i+1}]\bigr) < 0.
   $$
   Setting edge weight $w(u, v) = -\ln(R[u][v])$ transforms the arbitrage condition into finding a **negative-weight cycle**!

2. **Detection Algorithm**:
   Run Bellman-Ford from a super-source connecting to all currencies with 0-weight edges. Relax all edges $|V| - 1$ times. On the $|V|$-th pass, if any edge relaxes, follow parent pointers to extract the negative cycle.

- **Complexity**: $O(V \cdot E) = O(V^3)$ in a fully connected currency market ($E = V(V-1)$).

---

<a id="solution-13"></a>
### Solution 13: Keystone Species in Ecosystem Food Webs

```python
from typing import Any, List, Set, Tuple


def find_keystone_species(graph) -> Tuple[Set[Any], List[Tuple[Any, Any]]]:
    discovery = {}
    lowlink = {}
    parent = {}
    keystone_species = set()
    critical_links = []
    timer = 0

    def dfs(u: Any):
        nonlocal timer
        timer += 1
        discovery[u] = lowlink[u] = timer
        children = 0

        for v in graph.neighbors(u):
            if v == parent[u]:
                continue
            if v in discovery:
                lowlink[u] = min(lowlink[u], discovery[v])
            else:
                parent[v] = u
                children += 1
                dfs(v)
                lowlink[u] = min(lowlink[u], lowlink[v])

                if parent[u] is not None and lowlink[v] >= discovery[u]:
                    keystone_species.add(u)
                if lowlink[v] > discovery[u]:
                    critical_links.append((u, v))

        if parent[u] is None and children >= 2:
            keystone_species.add(u)

    for node in graph.vertices():
        if node not in discovery:
            parent[node] = None
            dfs(node)

    return keystone_species, critical_links
```

- **Counterexample for Bridge Leaf**: Consider graph $G = (V, E)$ with edges $(A, B), (B, C), (C, D), (D, B), (D, E)$.
  - Edge $(A, B)$ is a bridge, and edge $(D, E)$ is a bridge.
  - Vertex $A$ has $\deg(A) = 1$. Deleting $A$ leaves $\{B, C, D, E\}$ fully connected. Thus $A$ is incident to a bridge $(A, B)$, but $A$ is **not** an articulation point.

---

<a id="solution-14"></a>
### Solution 14: Minimum Edge Reversals to Reach Destination

1. **Auxiliary Graph Modeling**:
   For each directed edge $(u, v) \in E$, construct:
   - Forward edge $u \to v$ with weight $0$ (already oriented correctly).
   - Backward edge $v \to u$ with weight $1$ (requires reversing the edge).
2. **0-1 BFS Algorithm**:
   Use a `deque`. When relaxing edge $(u, v, w)$:
   - If $w = 0$, push $v$ to the **front** of the deque.
   - If $w = 1$, push $v$ to the **back** of the deque.
   This preserves monotonic ordering without any priority queue overhead!

```python
from collections import deque
import math
from typing import Any


def min_edge_reversals(graph, s: Any, t: Any) -> float:
    # Build 0-1 graph
    adj = {v: [] for v in graph.vertices()}
    for u in graph.vertices():
        for v in graph.neighbors(u):
            adj[u].append((v, 0))  # Forward
            adj[v].append((u, 1))  # Reverse

    dist = {v: math.inf for v in graph.vertices()}
    dist[s] = 0
    dq = deque([s])

    while dq:
        u = dq.popleft()
        if u == t:
            return dist[t]

        for v, cost in adj[u]:
            if dist[u] + cost < dist[v]:
                dist[v] = dist[u] + cost
                if cost == 0:
                    dq.appendleft(v)
                else:
                    dq.append(v)

    return dist[t]
```

- **Complexity**: $O(V + E)$ time, $O(V + E)$ space.

---

<a id="solution-15"></a>
### Solution 15: Shortest Paths with Weights $\{1, 2\}$ in $O(V + E)$ Time

#### Method 1: Intermediate Dummy Vertices
Replace every edge $e = (u, v)$ of weight 2 with two edges: $u \to x_e$ and $x_e \to v$, each with weight 1.
- Total vertices added: at most $|E|$.
- All edge weights are now 1.
- Standard BFS runs on the expanded graph in $O(V' + E') = O((V + E) + (2E)) = O(V + E)$ time.

#### Method 2: Dial's Algorithm (2-Queue / Circular Bucket)
Maintain two queues: `Q[0]` for current distance $d$, and `Q[1]` for distance $d + 1$.
- When popping from `Q[0]`:
  - Weight 1 edges are pushed into `Q[1]`.
  - Weight 2 edges are pushed into `Q[2]` (or swap buckets modulo 3).
- Every vertex is dequeued at its exact shortest distance.
- Time: $O(V + E)$, space: $O(V)$. $\blacksquare$
