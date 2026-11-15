# Exercises: Graph Foundations (`problems.md`)

**Module**: `00.3` — Stage 00: Prerequisites and Foundations  
**Companion Solutions**: [`solutions.md`](solutions.md)  
**Difficulty Scale**: Internal 6-tier progression (`Level 0` through `Level 5`). Work out each problem in a physical notebook before expanding any `<details>` hint.

---

<a id="problem-1"></a>
### Problem 1: Handshaking Parity & Representation Space
- **Difficulty**: `Level 0`
- **Learning Objectives**: Apply the Handshaking Lemma, count degrees, and analyze space-time trade-offs between adjacency matrices and adjacency lists.
- **Prerequisites**: Sections 1 & 2 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
1. Prove using the Handshaking Lemma that in every simple undirected graph $G = (V, E)$, the number of vertices with odd degree is even.
2. Suppose a social network has $|V| = 2 \times 10^6$ users, and each user has an average of 150 friends.
   - Calculate the exact memory required to store this graph using an Adjacency Matrix (using 1 byte per boolean entry).
   - Calculate the memory required using an Adjacency List (assuming each directed pointer/edge takes 8 bytes).
   - Which representation should be used, and why?

<details>
<summary><strong>Hint 1</strong></summary>
Partition the summation $\sum_{v \in V} \deg(v)$ into vertices of even degree and vertices of odd degree. The total sum is $2|E|$, which is even.
</details>
<details>
<summary><strong>Hint 2</strong></summary>
In the Adjacency Matrix, $|V|^2 = (2 \times 10^6)^2 = 4 \times 10^{12}$ bytes. Convert this to terabytes.
</details>

---

<a id="problem-2"></a>
### Problem 2: BFS Level Traversal & Exact Distance Filtering
- **Difficulty**: `Level 1`
- **Learning Objectives**: Execute BFS step-by-step and implement distance filtering.
- **Prerequisites**: Section 3 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Given a directed graph $G = (V, E)$, a start vertex $v \in V$, and an integer $N \ge 0$, design an algorithm that returns a list of all vertices that are at distance **exactly** $N$ edges from $v$ (where distance is defined as the length of the shortest path from $v$).
- State the algorithm clearly.
- State and prove its time and space complexity.

<details>
<summary><strong>Hint 1</strong></summary>
BFS explores vertices in order of increasing distance. Can you stop early once the current queue distance exceeds $N$?
</details>

---

<a id="problem-3"></a>
### Problem 3: Two-Bus Student Assignment (Bipartite 2-Coloring)
- **Difficulty**: `Level 2`
- **Learning Objectives**: Model mutual animosity as an undirected graph and apply 2-coloring to detect bipartiteness or certify odd cycles.
- **Prerequisites**: Section 3.2 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
A high school graduating class is organizing a trip and must divide all students into **exactly two buses**. The student council constructed an undirected graph where each vertex is a student, and an edge $\{u, v\}$ indicates that students $u$ and $v$ have an intense mutual conflict and cannot be placed in the same bus.
- Implement an algorithm `assign_buses(graph)` that returns two disjoint lists $(B_1, B_2)$ assigning each student to a bus such that no two conflicting students share a bus.
- If no valid 2-bus assignment is mathematically possible, the algorithm must detect this and return `(None, None)` along with an odd-cycle conflict certificate.
- Analyze the time and space complexity in terms of $|V|$ and $|E|$.

<details>
<summary><strong>Hint 1</strong></summary>
This is the graph 2-coloring problem. The graph may be disconnected; ensure you iterate over all connected components.
</details>

---

<a id="problem-4"></a>
### Problem 4: Deadlock Cycle Extraction in Microservices
- **Difficulty**: `Level 2`
- **Learning Objectives**: Detect and reconstruct a simple directed cycle using DFS edge classification.
- **Prerequisites**: Section 4 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
A distributed microservices architecture has entered a deadlock state due to a circular dependency. The dependency graph $G = (V, E)$ is directed, where an edge $(u, v)$ means service $u$ is blocked waiting for a response from service $v$.
- Implement an algorithm `find_deadlock_cycle(graph)` that returns a list of vertices forming **one directed cycle** (e.g. $[A, B, C, A]$).
- If the graph is acyclic, return an empty list.
- The algorithm must run in strictly $O(V + E)$ time and $O(V)$ space.

<details>
<summary><strong>Hint 1</strong></summary>
Use 3-color DFS (`UNVISITED`, `VISITING`, `VISITED`). When a neighbor in state `VISITING` is encountered, follow parent pointers from the current node back to that neighbor.
</details>

---

<a id="problem-5"></a>
### Problem 5: Curriculum Semester Planning via Topological Generations
- **Difficulty**: `Level 2`
- **Learning Objectives**: Compute parallel topological generations (longest path in DAG) using Kahn's algorithm.
- **Prerequisites**: Section 5 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
An engineering curriculum is modeled as a directed acyclic graph $G = (V, E)$, where vertices are courses and a directed edge $(u, v)$ indicates that course $u$ is a prerequisite for course $v$.
Assuming a student can enroll in an unlimited number of courses per semester and all courses are offered every term:
- Implement an algorithm `curriculum_plan(graph)` that returns a list of lists `semesters`, where `semesters[i]` contains the courses that can be taken in semester $i$ (0-indexed). The student must graduate in the minimum possible number of semesters.
- If the curriculum has a circular dependency (making graduation impossible), detect it and raise an error.
- Analyze the time and space complexity.

<details>
<summary><strong>Hint 1</strong></summary>
Modify Kahn's algorithm: process vertices level-by-level (like a BFS batch) rather than one-by-one. Each batch of vertices with in-degree 0 represents a complete semester.
</details>

---

<a id="problem-6"></a>
### Problem 6: Alien Dictionary Alphabet Ordering
- **Difficulty**: `Level 2`
- **Learning Objectives**: Deduce lexicographical precedence constraints and perform topological sorting.
- **Prerequisites**: Section 5 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
You are given a list of words from an alien language, sorted lexicographically according to the alien alphabet. However, the order of the characters in the alphabet is unknown to you.
For example, given `words = ["caa", "acbd", "acba", "bac", "bad"]`, a valid alphabet ordering is `['c', 'd', 'a', 'b']`.
- Design an algorithm `alien_order(words)` that returns a valid character order as a list, or an empty list if no valid ordering exists (or if words are in invalid lexicographical order).
- State and justify the complexity in terms of the total number of characters $N$ and the alphabet size $A$.

<details>
<summary><strong>Hint 1</strong></summary>
Compare adjacent words $w_i$ and $w_{i+1}$. Find the first character where they differ: $c_1 = w_i[k]$ and $c_2 = w_{i+1}[k]$. This implies a directed edge $c_1 \to c_2$. Watch out for the prefix invalid case (e.g. `"abc"` after `"abcd"`).
</details>

---

<a id="problem-7"></a>
### Problem 7: Network Diameter & Six Degrees of Separation
- **Difficulty**: `Level 2`
- **Learning Objectives**: Compute all-pairs unweighted shortest paths and evaluate network diameter.
- **Prerequisites**: Section 3 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
The **diameter** of an unweighted, connected undirected graph $G = (V, E)$ is the maximum shortest-path distance between any pair of vertices:
$$
\text{diam}(G) = \max_{u, v \in V} \delta(u, v).
$$
1. Design an algorithm `graph_diameter(graph)` that computes $\text{diam}(G)$.
2. Analyze its time and space complexity.
3. If $G$ is disconnected, what should the diameter be?

<details>
<summary><strong>Hint 1</strong></summary>
Run BFS from every vertex $u \in V$. Each BFS takes $O(V + E)$ time.
</details>

---

<a id="problem-8"></a>
### Problem 8: Shortest Path with $K=2$ Quantum Leaps (Multi-Layer Graph)
- **Difficulty**: `Level 4`
- **Learning Objectives**: Construct a layered state-space graph to solve constrained shortest path problems.
- **Prerequisites**: Section 8 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Doc Brown is driving the DeLorean from origin city $s$ to destination city $t$ across a directed graph $G = (V, E)$ with non-negative edge weights $w(e)$ representing plutonium fuel consumption.
The DeLorean's flux capacitor allows up to $K = 2$ "Quantum Leaps". Activating a leap allows the vehicle to traverse **one** edge with exactly 0 plutonium cost.
- Design an algorithm to find the minimum fuel consumption from $s$ to $t$.
- Model this as a shortest path problem on an expanded graph $G'$. What are the vertices and edges of $G'$?
- What is the running time of Dijkstra on $G'$?

<details>
<summary><strong>Hint 1</strong></summary>
Define state $(u, k)$ where $u \in V$ is the current city and $k \in \{0, 1, 2\}$ is the number of leaps used so far. For each edge $(u, v)$ with weight $w$, add edge $(u, k) \to (v, k)$ with weight $w$, and if $k < 2$, add edge $(u, k) \to (v, k+1)$ with weight 0.
</details>

---

<a id="problem-9"></a>
### Problem 9: Minimum Spanning Tree with Mandatory Edges
- **Difficulty**: `Level 4`
- **Learning Objectives**: Modify Kruskal's algorithm and apply the Cut and Cycle properties to satisfy hard constraints.
- **Prerequisites**: Section 9 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
The Ministry of Transport must pave dirt roads to connect all towns in a province while minimizing the total cost. The network is modeled as a connected, weighted undirected graph $G = (V, E, w)$.
However, due to local regulations, a specific set of $k = 3$ edges $F \subset E$ **must** be included in the final spanning tree. It is guaranteed that the edges in $F$ do not contain any cycle.
- Design an algorithm `constrained_mst(graph, mandatory_edges)` that computes a minimum-cost spanning tree containing all edges in $F$.
- Prove that your algorithm finds the optimal constrained spanning tree using the Cut Property.
- Analyze the time and space complexity.

<details>
<summary><strong>Hint 1</strong></summary>
Initialize Kruskal's Union-Find structure by pre-unifying the endpoints of all edges in $F$. Then run standard Kruskal on the remaining edges.
</details>

---

<a id="problem-10"></a>
### Problem 10: Archipelago Shortest Waypoint Path
- **Difficulty**: `Level 4`
- **Learning Objectives**: Compose shortest path queries and handle intermediate waypoints.
- **Prerequisites**: Section 8.1 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
A tourist in an archipelago of islands (modeled as a connected, undirected weighted graph $G = (V, E, w)$ with $w(e) \ge 0$) wishes to travel from starting island $I$ to destination island $F$, but **must** visit an intermediate island $K$ to take photos.
- Implement an algorithm `waypoint_shortest_path(graph, start, waypoint, end)` that returns the sequence of vertices in the shortest valid route from $I$ to $F$ passing through $K$, along with its total weight.
- Note: The path is permitted to revisit vertices or edges if necessary.
- What is the time complexity of your approach?

<details>
<summary><strong>Hint 1</strong></summary>
The optimal route from $I$ to $F$ via $K$ is the concatenation of the shortest path from $I$ to $K$ and the shortest path from $K$ to $F$. Run Dijkstra from $I$ (or from $K$).
</details>

---

<a id="problem-11"></a>
### Problem 11: Mother Vertex in Linear Time $O(V + E)$
- **Difficulty**: `Level 4`
- **Learning Objectives**: Exploit DFS finishing times and the Condensation DAG to locate a global source vertex.
- **Prerequisites**: Sections 4, 5, and 6 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
In a directed graph $G = (V, E)$, a **mother vertex** (or source vertex) is a vertex $v \in V$ from which every other vertex $u \in V$ is reachable via a directed path.
A naive approach would run BFS/DFS from every vertex, taking $O(V(V + E))$ time.
- Design an algorithm `find_mother_vertex(graph)` that finds a mother vertex (or determines that none exists) in strictly $O(V + E)$ time.
- Prove its correctness rigorously.

<details>
<summary><strong>Hint 1</strong></summary>
Consider the vertex $v^*$ that finishes **last** in a full DFS traversal of $G$. In the condensation DAG of SCCs, which component must contain $v^*$?
</details>

---

<a id="problem-12"></a>
### Problem 12: Arbitrage Detection in Foreign Exchange
- **Difficulty**: `Level 4`
- **Learning Objectives**: Transform a multiplicative optimization problem into an additive shortest path problem with negative cycles.
- **Prerequisites**: Section 8.2 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
In a currency exchange market, we have $n$ currencies. The exchange rate from currency $i$ to currency $j$ is $R[i][j] > 0$, meaning 1 unit of currency $i$ converts to $R[i][j]$ units of currency $j$.
An **arbitrage opportunity** is a sequence of trades $c_1 \to c_2 \to \dots \to c_k \to c_1$ such that:
$$
R[c_1][c_2] \times R[c_2][c_3] \times \dots \times R[c_k][c_1] > 1.
$$
1. Transform this problem into finding a negative-weight cycle in a directed graph. State the exact transformation mathematically.
2. Formulate the algorithm to detect if an arbitrage cycle exists and reconstruct the sequence of trades.
3. State the time complexity of your algorithm.

<details>
<summary><strong>Hint 1</strong></summary>
Taking the logarithm: $\prod R > 1 \iff \sum \log R > 0 \iff \sum (-\log R) < 0$. Define edge weights $w(i, j) = -\ln(R[i][j])$.
</details>

---

<a id="problem-13"></a>
### Problem 13: Keystone Species in Ecosystem Food Webs
- **Difficulty**: `Level 5`
- **Learning Objectives**: Detect articulation points and bridges in ecological interaction networks.
- **Prerequisites**: Section 7 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
An ecological network is represented as an undirected graph $G = (V, E)$ where vertices are species and edges represent critical symbiotic or trophic interactions. A species is defined as a **keystone species** if its extinction disconnects the interaction network into two or more independent components.
- Implement an algorithm `find_keystone_species(graph)` that returns all keystone species and all critical dependency links (bridges) in $O(V + E)$ time.
- Provide a concrete example of a 5-vertex graph where a vertex incident to a bridge is NOT an articulation point.

<details>
<summary><strong>Hint 1</strong></summary>
Use the Hopcroft-Tarjan low-link criteria for articulation points and bridges. Check the leaf condition $\deg(u) = 1$.
</details>

---

<a id="problem-14"></a>
### Problem 14: Minimum Edge Reversals to Reach Destination
- **Difficulty**: `Level 5`
- **Learning Objectives**: Apply 0-1 BFS / Dijkstra on dual-weight auxiliary graphs.
- **Prerequisites**: Sections 3 and 8 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Given a directed graph $G = (V, E)$ and two vertices $s, t \in V$, we wish to find the minimum number of edge directions that need to be reversed so that there exists a directed path from $s$ to $t$.
- Model this as a shortest path problem on an auxiliary graph $G'$.
- Design an algorithm that runs in $O(V + E)$ time using a double-ended queue (0-1 BFS).
- Prove why 0-1 BFS finds the optimal solution in linear time without a priority queue.

<details>
<summary><strong>Hint 1</strong></summary>
For every original edge $(u, v) \in E$, create edge $u \to v$ with weight 0 and edge $v \to u$ with weight 1 (reversal cost).
</details>

---

<a id="problem-15"></a>
### Problem 15: Shortest Paths with Weights $\{1, 2\}$ in $O(V + E)$ Time
- **Difficulty**: `Level 5`
- **Learning Objectives**: Specialize Dijkstra / BFS for small integer edge weights (Dial's algorithm).
- **Prerequisites**: Sections 3 and 8 of [`theory/fundamentals.md`](../theory/fundamentals.md).

**Statement**:
Suppose a directed graph $G = (V, E, w)$ has edge weights restricted exclusively to $w(e) \in \{1, 2\}$ for all $e \in E$. Standard Dijkstra runs in $O((V + E) \log V)$ time.
- Design an algorithm `shortest_path_weights_1_2(graph, source)` that computes single-source shortest paths from $s$ in strictly $O(V + E)$ worst-case time.
- Explain two distinct techniques to achieve this:
  1. Splitting weight-2 edges into two weight-1 edges by introducing dummy intermediate nodes.
  2. Maintaining a circular bucket array / multi-queue (Dial's algorithm).
- Analyze the time and space complexity of both approaches.

<details>
<summary><strong>Hint 1</strong></summary>
Replacing each edge $(u, v)$ with weight 2 by $u \to x_{(u, v)} \to v$ with weight 1 adds at most $|E|$ dummy vertices, leaving all edge weights equal to 1. What does standard BFS do on this graph?
</details>
