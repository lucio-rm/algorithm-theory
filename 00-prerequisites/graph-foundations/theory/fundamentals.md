# Graph Foundations (`theory/fundamentals.md`)

**Module**: `00.3` — Stage 00: Prerequisites and Foundations  
**Reference Code**: [`python/graph_algorithms.py`](../python/graph_algorithms.py)  
**Exercise Set**: [`exercises/problems.md`](../exercises/problems.md) | [`exercises/solutions.md`](../exercises/solutions.md)

---

## 1. Mathematical Formalism of Graphs

A **graph** is an ordered pair $G = (V, E)$, where:
- $V$ is a finite, non-empty set of **vertices** (or nodes), with cardinality $|V| = n$.
- $E$ is a set of **edges** (or arcs), with cardinality $|E| = m$.
  - In an **undirected graph**, each edge $e \in E$ is an unordered 2-element subset of vertices: $e = \{u, v\}$, denoted $(u, v)$ where $(u, v) \equiv (v, u)$.
  - In a **directed graph** (or digraph), each edge is an ordered pair: $e = (u, v)$, directed from source $u$ to target $v$.
- A **weighted graph** is equipped with a weight function $w: E \to \mathbb{R}$, assigning a scalar cost, distance, or capacity $w(u, v)$ to each edge.

### 1.1 Structural Terminology & Handshaking Lemmas

- **Degree**: In an undirected graph, the degree $\deg(u) = |\{v \in V : (u, v) \in E\}|$ is the number of incident edges.
  - **Handshaking Lemma**: $\sum_{v \in V} \deg(v) = 2|E| = 2m$. Every edge contributes exactly 2 to the sum of degrees. Consequently, the number of odd-degree vertices is always even.
- **In-degree and Out-degree**: In a directed graph, $\deg^-(u) = |\{v \in V : (v, u) \in E\}|$ (in-degree) and $\deg^+(u) = |\{v \in V : (u, v) \in E\}|$ (out-degree).
  - **Directed Handshaking Lemma**: $\sum_{v \in V} \deg^-(v) = \sum_{v \in V} \deg^+(v) = |E| = m$.
- **Density**: A simple graph has $m \le \binom{n}{2} = \frac{n(n-1)}{2}$ undirected edges (or $m \le n(n-1)$ directed edges).
  - **Sparse Graph**: $m \ll n^2$, typically $m = O(n)$ or $m = O(n \log n)$ (e.g., planar graphs, road networks).
  - **Dense Graph**: $m = \Theta(n^2)$ (e.g., complete bipartite graphs, full similarity matrices).

---

## 2. Graph Representations and Operational Trade-Offs

Choosing an in-memory graph representation dictates the asymptotic complexity of basic operations.

```mermaid
flowchart LR
    subgraph Reps["Graph Representations"]
        AM["Adjacency Matrix\nDense O(V^2) memory\nO(1) edge lookup\nO(V) neighbor scan"]
        AL["Adjacency List / Map\nSparse O(V + E) memory\nO(deg(v)) neighbor scan\nO(1) expected edge lookup"]
        EL["Edge List\nCompact O(E) memory\nO(E) edge lookup\nIdeal for Kruskal MST"]
    end
```

### 2.1 Adjacency Matrix
An $n \times n$ 2D array $A$ where:
$$
A[u][v] = \begin{cases}
w(u, v) & \text{if } (u, v) \in E, \\
0 \text{ (or } \infty \text{)} & \text{if } (u, v) \notin E.
\end{cases}
$$
- **Space**: $\Theta(V^2)$ bits or words.
- **Query $(u, v) \in E$**: $\Theta(1)$ direct array index.
- **Iterate over neighbors of $u$**: $\Theta(V)$ scanning row $u$, even if $u$ has only 1 neighbor!
- **Best suited for**: Dense graphs ($E \approx V^2$), constant-time edge existence tests, or algebraic graph algorithms (matrix multiplication for all-pairs triangle counting).

### 2.2 Adjacency List / Adjacency Map
An array or dictionary mapping each vertex $u \in V$ to a collection of its outgoing neighbors $\{v \in V : (u, v) \in E\}$ (and edge weights).
- In Python, an **Adjacency Map** (`dict[u, dict[v, weight]]`) achieves:
  - **Space**: $\Theta(V + E)$ words.
  - **Query $(u, v) \in E$**: $O(1)$ expected time via hash table lookup.
  - **Iterate over neighbors of $u$**: $O(\deg(u))$ optimal output-sensitive time.
- **Best suited for**: The overwhelming majority of combinatorial algorithms (BFS, DFS, Dijkstra, Tarjan).

### 2.3 Edge List
An array of triples $(u, v, w)$ for each edge in $E$.
- **Space**: $\Theta(E)$.
- **Best suited for**: Kruskal's MST algorithm, Bellman-Ford passes, and compact serialization.

### 2.4 Complexity Summary Table

| Operation | Adjacency Matrix | Adjacency List (Linked List) | Adjacency Map (Hash Table) | Edge List |
| :--- | :---: | :---: | :---: | :---: |
| **Space** | $\Theta(V^2)$ | $\Theta(V + E)$ | $\Theta(V + E)$ | $\Theta(E)$ |
| **Query $(u, v) \in E$** | $O(1)$ | $O(\deg(u))$ | $O(1)$ expected | $O(E)$ |
| **Iterate neighbors of $u$** | $\Theta(V)$ | $\Theta(\deg(u))$ | $\Theta(\deg(u))$ | $\Theta(E)$ |
| **Insert edge $(u, v)$** | $O(1)$ | $O(1)$ | $O(1)$ amortized | $O(1)$ amortized |
| **Delete edge $(u, v)$** | $O(1)$ | $O(\deg(u))$ | $O(1)$ amortized | $O(E)$ |

<details>
<summary><strong>Self-Assessment Checkpoint 2.1: Representation Selection</strong></summary>

**Question**: Suppose an algorithm runs BFS on a sparse road network with $|V| = 100{,}000$ and $|E| = 250{,}000$. What is the asymptotic and practical difference between using an Adjacency Matrix versus an Adjacency List?

**Answer**:
- Adjacency Matrix requires $|V|^2 = 10^{10}$ entries (approx. 10 GB memory just for table pointers), and BFS examining all vertex rows costs $\sum_{v} \Theta(V) = \Theta(V^2) = 10^{10}$ operations (several seconds to minutes).
- Adjacency List requires only $V + E = 350{,}000$ elements (a few megabytes), and BFS examines only actual edges $\sum_{v} \Theta(1 + \deg(v)) = \Theta(V + E) = 350{,}000$ operations (completing in under 50 milliseconds).
</details>

---

## 3. Breadth-First Search (BFS) and Bipartiteness

Breadth-First Search was independently pioneered by **Konrad Zuse (1945)** in the context of the *Plankalkül* programming language and later formalized for maze routing and graph exploration by **Edward F. Moore (1959)** and **C. Y. Lee (1961)**.

BFS systematically explores a graph in concentric waves of increasing distance from a given source $s \in V$ using a First-In, First-Out (FIFO) queue.

### 3.1 Algorithm Invariant and Shortest-Path Property

Let $d[v]$ denote the distance assigned to vertex $v$ upon enqueueing, with $d[s] = 0$.

> [!NOTE]
> **Queue Monotonicity Invariant**: At every point during BFS, the queue contains vertices whose assigned distances are monotonically non-decreasing and differ by at most 1. Specifically, if the queue contains vertices $\langle v_1, v_2, \dots, v_k \rangle$, then:
> $$
> d[v_1] \le d[v_2] \le \dots \le d[v_k] \le d[v_1] + 1.
> $$

**Theorem (BFS Shortest Path Correctness)**: For any unweighted graph, upon termination of BFS from source $s$, $d[v] = \delta(s, v)$ for all $v \in V$, where $\delta(s, v)$ is the shortest path hop distance from $s$ to $v$ (or $\infty$ if unreachable).

*Proof (by induction on $\delta(s, v)$)*:
- *Base case*: $\delta(s, s) = 0 = d[s]$.
- *Inductive step*: Assume $d[u] = \delta(s, u)$ for all $u$ with $\delta(s, u) \le k$. Consider a vertex $v$ with $\delta(s, v) = k + 1$. There exists some vertex $u$ on the shortest path such that $(u, v) \in E$ and $\delta(s, u) = k$. By the induction hypothesis, $u$ is dequeued with $d[u] = k$. Since $v$ has not been visited before (as all earlier dequeued nodes have distance $\le k$), $v$ is discovered when scanning the neighbors of $u$, assigning $d[v] = d[u] + 1 = k + 1 = \delta(s, v)$. Queue monotonicity ensures no earlier node could assign a smaller value. $\blacksquare$

### 3.2 2-Coloring & Bipartiteness Testing

A graph $G = (V, E)$ is **bipartite** if its vertex set can be partitioned into two disjoint subsets $V = V_1 \cup V_2$ ($V_1 \cap V_2 = \emptyset$) such that every edge connects a vertex in $V_1$ to a vertex in $V_2$.

**Fundamental Theorem of Bipartite Graphs (Dénes Kőnig, 1916 / 1936)**: A graph $G$ is bipartite if and only if it contains no odd-length cycles.

*Proof*:
1. $(\implies)$ Suppose $G$ is bipartite with partition $(V_1, V_2)$. Any cycle $C = \langle v_0, v_1, \dots, v_k = v_0 \rangle$ must alternate between $V_1$ and $V_2$. Since $v_k = v_0 \in V_1$, the path must make an even number of steps to return to $V_1$. Thus $k$ is even.
2. $(\impliedby)$ Run BFS from an arbitrary vertex $s$ in each component. Assign color $c(v) = d[v] \bmod 2$.
   - Suppose there exists an edge $(u, v) \in E$ with $c(u) = c(v)$.
   - Since $(u, v) \in E$, $|d[u] - d[v]| \le 1$. But $c(u) = c(v) \implies d[u] \equiv d[v] \pmod 2$.
   - Therefore, $d[u] = d[v] = k$.
   - Let $a = \text{LCA}(u, v)$ be the lowest common ancestor of $u$ and $v$ in the BFS tree, at depth $d[a]$.
   - The path from $a$ down to $u$ in the tree has length $k - d[a]$; the path from $a$ down to $v$ has length $k - d[a]$.
   - Together with the cross edge $(u, v)$, this forms a simple cycle of length $(k - d[a]) + (k - d[a]) + 1 = 2(k - d[a]) + 1$, which is strictly **odd**! Contradiction. $\blacksquare$

<details>
<summary><strong>Self-Assessment Checkpoint 3.1: BFS Edge Classification</strong></summary>

**Question**: In an undirected graph, can a BFS encounter an edge $(u, v)$ where $|d[u] - d[v]| \ge 2$?

**Answer**: **No!** If edge $(u, v)$ exists, when the earlier of the two (say $u$ with distance $d[u]$) is explored, $v$ is either already visited (meaning $d[v] \le d[u] + 1$) or unvisited (meaning $v$ is immediately enqueued with $d[v] = d[u] + 1$). Hence $|d[u] - d[v]| \in \{0, 1\}$ for all edges in an undirected graph.
</details>

---

## 4. Depth-First Search (DFS) & Structural Edge Classification

While 19th-century maze-traversal strategies (such as Trémaux's algorithm) explored search paths systematically, Depth-First Search was elevated into a cornerstone of theoretical computer science and linear-time graph analysis by **Robert E. Tarjan (1972)**.

DFS explores deeply along each branch before backtracking. It maintains a logical recursion stack, producing two essential timestamps for each vertex $u$:
- **Discovery time** $d[u]$: The step at which $u$ is first pushed onto the stack.
- **Finishing time** $f[u]$: The step at which all descendants of $u$ have been fully explored and $u$ is popped.

### 4.1 The Parenthesis Theorem

For any two vertices $u$ and $v$, exactly one of three conditions holds for the intervals $[d[u], f[u]]$ and $[d[v], f[v]]$:
1. The intervals are entirely disjoint: $[d[u], f[u]] \cap [d[v], f[v]] = \emptyset \implies$ neither is an ancestor of the other in the DFS forest.
2. $[d[u], f[u]] \subset [d[v], f[v]] \implies u$ is a proper descendant of $v$.
3. $[d[v], f[v]] \subset [d[u], f[u]] \implies v$ is a proper descendant of $u$.

### 4.2 Edge Classification

When exploring an edge $(u, v)$:
- **Tree Edge**: $v$ is encountered for the first time ($v$ was unvisited). Edge $(u, v)$ belongs to the DFS forest.
- **Back Edge**: $v$ is an ancestor of $u$ currently on the recursion stack ($d[v] < d[u] < f[u] < f[v]$).
- **Forward Edge** (Directed only): $v$ is a descendant of $u$ already finished ($d[u] < d[v] < f[v] < f[u]$).
- **Cross Edge** (Directed only): $v$ is neither ancestor nor descendant ($d[v] < f[v] < d[u] < f[u]$).

```mermaid
flowchart TD
    subgraph DirectedDFS["DFS Directed Edge Types"]
        U["u (Ancestor)"] -->|"Tree Edge"| V["v (Child)"]
        V -->|"Back Edge"| U
        U -->|"Forward Edge"| W["w (Descendant)"]
        X["x (Sibling Branch)"] -->|"Cross Edge"| Y["y (Earlier Branch)"]
    end
```

> [!IMPORTANT]
> **Undirected DFS Simplification**: In an undirected graph, every edge is either a **Tree Edge** or a **Back Edge**. Forward edges and cross edges cannot exist because if an edge connects $u$ to a previously visited vertex $v$ that is not on the active stack, $(u, v)$ would have already been explored when $v$ was active!

### 4.3 Cycle Detection Theorems

- **Directed Graph**: A directed graph $G$ has a directed cycle if and only if a DFS of $G$ yields at least one **back edge**.
  - Tracked via 3 states: `UNVISITED` (white), `VISITING` (gray, on current recursion stack), `VISITED` (black, finished). An edge $(u, v)$ to a `VISITING` node certifies a directed cycle.
- **Undirected Graph**: An undirected graph has a cycle if and only if a DFS yields a back edge to an ancestor $v \ne \text{parent}[u]$.

---

## 5. Topological Sorting: Kahn's Algorithm & DFS Post-Order

A **topological sort** of a directed graph $G = (V, E)$ is a linear ordering of vertices $v_1, v_2, \dots, v_n$ such that for every directed edge $(u, v) \in E$, $u$ appears before $v$ in the ordering. Linear-time algorithms were developed by **Arthur B. Kahn (1962)** using in-degree queues and by **Robert E. Tarjan (1972)** using reverse DFS finishing times.

**Theorem**: A directed graph admits a topological sort if and only if it is a **Directed Acyclic Graph (DAG)**.

### 5.1 Kahn's Algorithm (In-Degree Queue)
1. Compute the in-degree $\deg^-(v)$ for every $v \in V$ in $O(V + E)$ time.
2. Initialize a FIFO queue with all vertices having in-degree 0 (sources).
3. While queue is non-empty:
   - Dequeue $u$, append $u$ to output order.
   - For each neighbor $v$ of $u$: decrement $\deg^-(v)$. If $\deg^-(v) == 0$, enqueue $v$.
4. **Cycle Detection**: If the output order contains fewer than $|V|$ vertices, the graph contains at least one directed cycle!
- **Complexity**: $O(V + E)$ time, $O(V)$ auxiliary space.

### 5.2 DFS Post-Order Reversal
Execute DFS across all components. When a vertex finishes all explorations (enters `VISITED` state), prepend it to a linked list (or append to a list and reverse it at the end).
- **Proof of Correctness**: For every edge $(u, v) \in E$, since the graph is a DAG, $(u, v)$ cannot be a back edge. Hence $f[u] > f[v]$. Sorting by decreasing finishing time ensures $u$ precedes $v$.
- **Complexity**: $O(V + E)$ time, $O(V)$ space.

<details>
<summary><strong>Self-Assessment Checkpoint 5.1: Topological Ordering Uniqueness</strong></summary>

**Question**: When is a topological ordering of a DAG unique?

**Answer**: A topological ordering is unique if and only if the DAG contains a **Hamiltonian path** (a directed path visiting every vertex). In Kahn's algorithm, this manifests as the queue containing **strictly at most one vertex** at every step. If at any step the queue contains $\ge 2$ vertices, their relative ordering can be permuted, yielding multiple valid topological sorts.
</details>

---

## 6. Tarjan's Strongly Connected Components (SCC)

Introduced by **Robert E. Tarjan (1972)**, this algorithm decomposes an arbitrary directed graph into its maximal strongly connected components in a single linear-time DFS pass.

A **Strongly Connected Component (SCC)** of a directed graph $G = (V, E)$ is a maximal subset of vertices $C \subseteq V$ such that for every pair $u, v \in C$, there exists a directed path from $u$ to $v$ and from $v$ to $u$.

Contracting each SCC into a single super-vertex produces the **Condensation DAG** $G^{\text{SCC}}$.

```mermaid
flowchart LR
    subgraph SCC1["SCC 1"]
        A((A)) --> B((B))
        B --> C((C))
        C --> A
    end
    subgraph SCC2["SCC 2"]
        D((D)) --> E((E))
        E --> D
    end
    SCC1 -->|"Cross Edge"| SCC2
```

### 6.1 Low-Link Invariant and Algorithm Mechanics

Tarjan's algorithm finds all SCCs in a single DFS pass ($O(V + E)$ time) by maintaining:
1. `discovery[u]`: Integer timestamp when $u$ was discovered.
2. `lowlink[u]`: The smallest `discovery` timestamp reachable from $u$ via a path of tree edges followed by at most one back/cross edge to a vertex **still on the active DFS stack**.
3. `stack`: Maintains vertices in the current DFS branch or pending SCC.
4. `on_stack`: Fast $O(1)$ set membership query.

The recurrence for `lowlink[u]` is:
$$
\text{lowlink}[u] = \min \begin{cases}
\text{discovery}[u], \\
\text{lowlink}[v] & \text{for each tree edge } (u, v), \\
\text{discovery}[w] & \text{for each back/cross edge } (u, w) \text{ where } w \in \text{stack}.
\end{cases}
$$

> [!CAUTION]
> **The `on_stack` Condition is Critical**: If $(u, w)$ is a cross edge to a vertex $w$ that has already been popped and assigned to a completed SCC, $w \notin \text{stack}$, and its timestamp **must be ignored**! Including it would erroneously merge two separate SCCs across a cross edge.

### 6.2 Root Identification & Component Extraction

A vertex $u$ is the **root** of an SCC if and only if:
$$
\text{lowlink}[u] == \text{discovery}[u].
$$
When DFS finishes exploring $u$ and this equality holds, all vertices above $u$ on the stack (up to and including $u$) form a complete SCC. They are popped together, and their `on_stack` flags are cleared.

---

## 7. Articulation Points (Cut Vertices) & Bridges

Pioneered by **John Hopcroft and Robert E. Tarjan (1973)**, linear-time biconnectivity analysis finds all cut vertices and separation bridges in an undirected graph using a single DFS tree traversal.

In a connected undirected graph $G = (V, E)$:
- An **articulation point** (or cut vertex) is a vertex $u$ whose deletion increases the number of connected components of $G$.
- A **bridge** (or cut edge) is an edge $e = (u, v)$ whose deletion increases the number of connected components of $G$.

### 7.1 Hopcroft-Tarjan Structural Theorem

During an undirected DFS tree exploration:
- `discovery[u]`: Timestamp when $u$ is first visited.
- `lowlink[u]`: $\min(\text{discovery}[u], \min_{(u, v) \in \text{Tree}} \text{lowlink}[v], \min_{(u, w) \in \text{Back}, w \ne \text{parent}[u]} \text{discovery}[w])$.

**Theorem (Articulation Point Criteria)**:
1. **Root Criterion**: The root of the DFS tree is an articulation point if and only if it has **two or more child subtrees** in the DFS tree.
2. **Non-Root Criterion**: A non-root vertex $u$ is an articulation point if and only if it has at least one child $v$ in the DFS tree such that:
   $$
   \text{lowlink}[v] \ge \text{discovery}[u].
   $$
   *(Intuition: No vertex in the subtree rooted at $v$ has a back edge jumping strictly higher than $u$. Thus, deleting $u$ completely traps $v$ and its subtree).*

**Theorem (Bridge Criterion)**:
An undirected edge $(u, v)$ (where $u$ is the parent of $v$ in the DFS tree) is a bridge if and only if:
$$
\text{lowlink}[v] > \text{discovery}[u].
$$
*(Intuition: No vertex in $v$'s subtree has a back edge reaching $u$ or any ancestor of $u$. Deleting $(u, v)$ isolates $v$'s subtree).*

<details>
<summary><strong>Self-Assessment Checkpoint 7.1: Bridge Endpoints as Articulation Points</strong></summary>

**Question**: If $(u, v)$ is a bridge, is $u$ necessarily an articulation point?

**Answer**: **Not necessarily!** If $\deg(u) = 1$ (i.e., $u$ is a leaf connected only to $v$), deleting $(u, v)$ disconnects $u$ from $v$, making $(u, v)$ a bridge. However, deleting vertex $u$ merely removes an isolated leaf, leaving $G \setminus \{u\}$ connected. Hence $u$ is not an articulation point if $\deg(u) = 1$. It is an articulation point if and only if $\deg(u) \ge 2$.
</details>

---

## 8. Single-Source Shortest Paths (SSSP)

Given a directed weighted graph $G = (V, E, w)$ and source $s \in V$, find the minimum path weight $\delta(s, v)$ from $s$ to all $v \in V$.

### 8.1 Dijkstra's Algorithm (Non-Negative Edge Weights)

Published by **Edsger W. Dijkstra (1959)** in a landmark three-page paper (*"A note on two problems in connexion with graphs"*), Dijkstra's algorithm solves the single-source shortest path problem on graphs with non-negative edge weights ($w \ge 0$).

Dijkstra maintains a set of finalized vertices $S \subseteq V$ and tentative upper bounds $d[v]$. At each step, it extracts the unvisited vertex $u \notin S$ with minimum $d[u]$ and relaxes all its outgoing edges.

> [!NOTE]
> **Edge Relaxation**:
> ```python
> if d[u] + w(u, v) < d[v]:
>     d[v] = d[u] + w(u, v)
>     parent[v] = u
> ```

**Theorem (Dijkstra's Invariant)**: When edge weights are non-negative ($w(e) \ge 0$), whenever a vertex $u$ is extracted from the priority queue, $d[u] = \delta(s, u)$.

*Proof (by contradiction)*:
- Suppose $u$ is the first vertex extracted with $d[u] > \delta(s, u)$.
- Let $P$ be a true shortest path from $s$ to $u$. Since $s \in S$ and $u \notin S$, path $P$ must leave $S$ at some point. Let $(x, y)$ be the first edge on $P$ where $x \in S$ and $y \notin S$.
- Since $x \in S$, by our assumption that $u$ is the *first* failure, $d[x] = \delta(s, x)$.
- When $x$ was finalized, edge $(x, y)$ was relaxed, so:
  $$
  d[y] \le d[x] + w(x, y) = \delta(s, x) + w(x, y) = \delta(s, y).
  $$
- Since subpaths of shortest paths are shortest paths and edge weights are non-negative ($w \ge 0$):
  $$
  \delta(s, y) \le \delta(s, u) < d[u].
  $$
  Therefore, $d[y] < d[u]$.
- But the min-heap chose to extract $u$ instead of $y$, meaning $d[u] \le d[y]$! Contradiction. $\blacksquare$

> [!WARNING]
> **Why Dijkstra Fails on Negative Edges**: If an edge has negative weight ($w(x, y) < 0$), the subpath inequality $\delta(s, y) \le \delta(s, u)$ no longer holds; a longer path through a deeply negative edge could later overtake an already "finalized" vertex, violating the greedy invariant.

- **Complexity**:
  - Array / Linear Scan: $O(V^2 + E) = O(V^2)$ (optimal for dense graphs).
  - Binary Min-Heap: $O((V + E) \log V)$ (standard in practice).
  - Fibonacci Heap: $O(E + V \log V)$ (theoretically optimal for sparse graphs).

### 8.2 Bellman-Ford Algorithm (General & Negative Weights)

Developed iteratively through contributions by **Alfonso Shimbel (1955)**, **Lester R. Ford Jr. (1956)**, **Richard E. Bellman (1958)**, and **Edward F. Moore (1959)**, the Bellman-Ford algorithm solves SSSP on arbitrary real edge weights and detects **negative-weight cycles**.

**Algorithm**:
1. Set $d[s] = 0$ and $d[v] = \infty$ for all $v \ne s$.
2. For $i = 1$ to $|V| - 1$:
   - Relax **every** edge $(u, v) \in E$.
3. Check for negative cycles: Relax all edges one more time. If any $d[u] + w(u, v) < d[v]$, a negative cycle is reachable from $s$!

**Theorem**: If $G$ contains no negative cycles reachable from $s$, then after $|V| - 1$ passes, $d[v] = \delta(s, v)$ for all $v$.

*Proof*: Any simple shortest path in a graph with $|V|$ vertices contains at most $|V| - 1$ edges. Pass $k$ guarantees that all shortest paths consisting of $k$ edges or fewer have been discovered. Hence $|V| - 1$ passes suffice.

- **Complexity**: $O(V \cdot E)$ time, $O(V)$ space.

---

## 9. Minimum Spanning Trees (MST)

The Minimum Spanning Tree problem is one of the oldest and most deeply studied problems in combinatorial optimization. Its algorithmic history spans **Otakar Borůvka (1926)** (designing an efficient rural electrification network in Moravia), **Vojtěch Jarník (1930)**, **Joseph B. Kruskal (1956)**, and **Robert C. Prim (1957)**.

For a connected, undirected, weighted graph $G = (V, E, w)$, a **Spanning Tree** $T \subseteq E$ is an acyclic subset of edges connecting all vertices ($|T| = |V| - 1$). The **Minimum Spanning Tree (MST)** minimizes the total weight $w(T) = \sum_{e \in T} w(e)$.

### 9.1 The Cut and Cycle Properties

A **cut** $(S, V \setminus S)$ partitions $V$ into two disjoint non-empty sets. An edge $e = (u, v)$ **crosses** the cut if $u \in S$ and $v \in V \setminus S$.

**Theorem (The Cut Property)**:
For any cut $(S, V \setminus S)$ of $G$, if edge $e^*$ is the strictly minimum-weight edge crossing the cut, then $e^*$ must belong to **every** MST of $G$. (If weights are non-distinct, the lightest edge belongs to *at least one* MST).

*Proof (by Exchange Argument)*:
- Let $T$ be an MST that does not contain $e^* = (u, v)$.
- Adding $e^*$ to $T$ creates a unique cycle $C$.
- Since $u \in S$ and $v \in V \setminus S$, traversing cycle $C$ from $u$ to $v$ must cross back from $V \setminus S$ to $S$ via some other edge $e' = (x, y) \ne e^*$.
- Consider the new spanning tree $T' = (T \setminus \{e'\}) \cup \{e^*\}$.
- The weight difference is $w(T') - w(T) = w(e^*) - w(e')$.
- Since $e^*$ is the strictly lightest edge crossing the cut, $w(e^*) < w(e')$, implying $w(T') < w(T)$, contradicting the optimality of $T$! Hence $e^* \in T$. $\blacksquare$

**Theorem (The Cycle Property)**:
For any simple cycle $C$ in $G$, if edge $e_{\max}$ is the strictly maximum-weight edge in $C$, then $e_{\max}$ cannot belong to any MST of $G$.

*Proof*:
- Suppose $e_{\max} \in T$. Removing $e_{\max}$ partitions $T$ into two disconnected components $S$ and $V \setminus S$.
- The remainder of cycle $C$ contains another edge $e'$ crossing between $S$ and $V \setminus S$.
- Replacing $e_{\max}$ with $e'$ gives $T' = (T \setminus \{e_{\max}\}) \cup \{e'\}$.
- Since $w(e') < w(e_{\max})$, $w(T') < w(T)$, contradicting optimality. $\blacksquare$

### 9.2 Prim's Algorithm vs. Kruskal's Algorithm

```mermaid
flowchart TD
    subgraph MSTAlg["MST Algorithmic Paradigms"]
        Prim["Prim's Algorithm\nLocally grows a single tree component\nPriority Queue maintains lightest cut edge\nO(E log V) time"]
        Kruskal["Kruskal's Algorithm\nGlobally sorts all edges ascending\nGreedily adds edges if no cycle (Union-Find)\nO(E log E) = O(E log V) time"]
    end
```

- **Prim's Algorithm**:
  - Starts with an arbitrary vertex $s$ and greedily adds the minimum-weight edge crossing the cut $(S, V \setminus S)$ using a priority queue.
  - Time: $O(E \log V)$ with binary heap; $O(E + V \log V)$ with Fibonacci heap.
- **Kruskal's Algorithm**:
  - Sorts all edges in $O(E \log E) = O(E \log V)$ time.
  - Iterates over sorted edges, using Disjoint-Set Union-Find (`find` and `union` in $O(\alpha(V))$) to accept edges that bridge two different trees.
  - Halts once $|V| - 1$ edges are chosen.
  - Time: $O(E \log V)$, space: $O(V + E)$.

---

## 10. Summary of Foundational Graph Algorithms

| Algorithm | Problem Domain | Graph Type | Time Complexity | Auxiliary Space | Key Invariant / Mechanism |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **BFS** | Shortest paths, 2-coloring | Directed / Undirected, Unweighted | $O(V + E)$ | $O(V)$ | Queue distance monotonicity |
| **DFS** | Cycle detection, edge types | Directed / Undirected | $O(V + E)$ | $O(V)$ | Parenthesis theorem, 3-coloring |
| **Kahn's Topo** | Topological sort | Directed Acyclic Graph (DAG) | $O(V + E)$ | $O(V)$ | In-degree 0 queue exhaustion |
| **Tarjan SCC** | Strongly Connected Components | Directed | $O(V + E)$ | $O(V)$ | Low-link root condition on stack |
| **Hopcroft-Tarjan** | Cut Vertices & Bridges | Undirected | $O(V + E)$ | $O(V)$ | Subtree low-link condition |
| **Dijkstra** | Single-Source Shortest Paths | Directed / Undirected, $w \ge 0$ | $O((V + E) \log V)$ | $O(V)$ | Greedy cut relaxation |
| **Bellman-Ford** | SSSP & Negative Cycles | Directed / Undirected, General $w$ | $O(V \cdot E)$ | $O(V)$ | $\lvert V \rvert-1$ edge relaxation passes |
| **Prim's MST** | Minimum Spanning Tree | Undirected Connected, Weighted | $O(E \log V)$ | $O(V + E)$ | Growing single cut priority queue |
| **Kruskal's MST** | Minimum Spanning Tree | Undirected Connected, Weighted | $O(E \log V)$ | $O(V + E)$ | Global edge sort + Union-Find |
