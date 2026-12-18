# Diagnostic Assessment: Cumulative Problems (`problems.md`)

**Stage**: `00-prerequisites`  
**Companion Solutions**: [`solutions.md`](solutions.md)  
**Difficulty Scale**: Internal 6-tier progression (`Level 0` through `Level 5`). Solve each problem in a physical notebook before expanding hints.

---

<a id="problem-1"></a>
### Problem 1: Master Theorem and Asymptotic Growth Hierarchy
- **Difficulty**: `Level 0`
- **Domain**: Mathematical Foundations (Module 00.1) & Elementary Algorithms (Module 00.4)
- **Learning Objectives**: Solve divide-and-conquer recurrences and rank asymptotic complexities.

**Statement**:
1. Arrange the following seven functions in strictly non-decreasing order of asymptotic growth ($f_1 \preceq f_2 \preceq \dots \preceq f_7$ such that $f_i(n) = O(f_{i+1}(n))$), and identify any pairs for which $f_i(n) = \Theta(f_{i+1}(n))$:
   $$
   g_1(n) = n^{\log_2 7}, \quad g_2(n) = 2^{2^{\log_2 \log_2 n}}, \quad g_3(n) = n!, \quad g_4(n) = 4^{\log_2 n}, \quad g_5(n) = n \log^3 n, \quad g_6(n) = 2^n, \quad g_7(n) = \sqrt{n} \log n.
   $$
2. Using the Master Theorem, solve the following recurrence with base case $T(1) = 1$:
   $$
   T(n) = 8 T(n/4) + n \sqrt{n}.
   $$

<details>
<summary><strong>Hint 1</strong></summary>
Simplify exponents: $4^{\log_2 n} = (2^2)^{\log_2 n} = (2^{\log_2 n})^2 = n^2$. For $g_2(n)$, note that $2^{\log_2 x} = x$.
</details>

---

<a id="problem-2"></a>
### Problem 2: BFS Shortest Paths vs. DFS Traversal Invariants
- **Difficulty**: `Level 0`
- **Domain**: Graph Foundations (Module 00.3)
- **Learning Objectives**: Differentiate BFS queue invariants and DFS stack properties.

**Statement**:
Let $G = (V, E)$ be an unweighted, connected undirected graph with a designated source vertex $s \in V$.
1. Can an edge $(u, v) \in E$ satisfy $|d_{\text{BFS}}[u] - d_{\text{BFS}}[v]| \ge 2$? Prove your answer.
2. In a DFS tree rooted at $s$, can there exist a cross edge connecting two vertices in different subtrees? Prove your answer.

<details>
<summary><strong>Hint 1</strong></summary>
For BFS, consider the moment the first of the two endpoints is enqueued. For DFS, consider what happens when the first endpoint is discovered and all its neighbors are explored.
</details>

---

<a id="problem-3"></a>
### Problem 3: Monotone Predicate Binary Search on Continuous Domain
- **Difficulty**: `Level 1`
- **Domain**: Elementary Algorithms (Module 00.4)
- **Learning Objectives**: Formulate binary bisection on real functions and guarantee numerical convergence.

**Statement**:
Given a real number $C > 0$, design an algorithm `cube_root(C, epsilon)` that computes $\sqrt[3]{C}$ to within an absolute error of at most $\varepsilon > 0$ without using any library root functions.
1. State the initial search interval $[L, R]$.
2. Define the monotone predicate.
3. Determine the exact number of bisection iterations required as a function of $C$ and $\varepsilon$ to guarantee $|x^* - \sqrt[3]{C}| \le \varepsilon$.

<details>
<summary><strong>Hint 1</strong></summary>
The search interval must handle both $C \ge 1$ (where $\sqrt[3]{C} \le C$) and $0 < C < 1$ (where $\sqrt[3]{C} \le 1$). Let $R = \max(1.0, C)$.
</details>

---

<a id="problem-4"></a>
### Problem 4: Amortized Analysis of Dynamic Array with Asymmetric Thresholds
- **Difficulty**: `Level 1`
- **Domain**: Core Data Structures (Module 00.2) & Mathematical Foundations (Module 00.1)
- **Learning Objectives**: Construct a valid potential function for geometric resizing with hysteresis.

**Statement**:
A dynamic array starts with capacity $C_0 = 4$ and initial size $n = 0$.
- When $n = C$ upon an `append`, the capacity is doubled: $C_{\text{new}} = 2C$.
- When $n \le C / 3$ upon a `pop`, the capacity is halved: $C_{\text{new}} = \max(4, \lfloor C / 2 \rfloor)$.
Using the **Potential Method** ($\Phi$):
1. Define a potential function $\Phi(D_i)$ such that $\Phi(D_0) = 0$ and $\Phi(D_i) \ge 0$ for all configurations $D_i$.
2. Prove that the amortized cost $\hat{c} = c + \Delta \Phi$ of both `append` and `pop` is $O(1)$.
3. Why would halving capacity at $n \le C/2$ immediately cause amortized thrashing?

<details>
<summary><strong>Hint 1</strong></summary>
The ideal potential is zero when the array is balanced (e.g. at $n = C/2$). Define $\Phi$ piecewise: $\Phi = 2n - C$ when $n \ge C/2$, and $\Phi = C/2 - n$ (scaled by an appropriate constant) when $n \le C/2$.
</details>

---

<a id="problem-5"></a>
### Problem 5: Internal vs. External Iterator Semantics for Linked Lists
- **Difficulty**: `Level 2`
- **Domain**: Core Data Structures (Module 00.2)
- **Learning Objectives**: Compare visitor-based callbacks with stateful external cursors.

**Statement**:
1. Implement in Python a `SinglyLinkedList` supporting both:
   - An **Internal Iterator** method `iterar(visitor: Callable[[T], bool]) -> None` that passes each element to `visitor` and aborts early if `visitor` returns `False`.
   - An **External Iterator** class `ListIterator` with methods `has_next()`, `current()`, `next()`, `insert(data)`, and `remove()`, operating in $O(1)$ time at the cursor.
2. Given a linked list of integers, show how to use the internal iterator to compute the sum of all even numbers until the first negative number is encountered.

<details>
<summary><strong>Hint 1</strong></summary>
The external iterator must maintain pointers to both the current node and its predecessor to allow $O(1)$ removal in a singly linked list.
</details>

---

<a id="problem-6"></a>
### Problem 6: Topological Sort & Critical Path Task Scheduling
- **Difficulty**: `Level 2`
- **Domain**: Graph Foundations (Module 00.3) & Mathematical Foundations (Module 00.1)
- **Learning Objectives**: Formulate dynamic programming on DAGs via topological ordering.

**Statement**:
A manufacturing pipeline consists of $n$ tasks modeled as a Directed Acyclic Graph (DAG) $G = (V, E)$, where each task $v$ requires a positive integer duration $d(v) > 0$. An edge $(u, v) \in E$ means task $u$ must finish before task $v$ can begin.
- Design an algorithm `earliest_completion_time(graph, durations)` that computes:
  1. The earliest completion time for every task $v \in V$.
  2. The total minimum time required to complete all tasks (the length of the Critical Path).
- Prove that computing this in topological order runs in $O(V + E)$ time.

<details>
<summary><strong>Hint 1</strong></summary>
Let $ECT[v] = d(v) + \max_{(u, v) \in E} ECT[u]$ with $\max \emptyset = 0$. Since $G$ is a DAG, evaluate $ECT$ in topological order.
</details>

---

<a id="problem-7"></a>
### Problem 7: Multi-Key Stable Sorting via Radix Sort
- **Difficulty**: `Level 2`
- **Domain**: Elementary Algorithms (Module 00.4)
- **Learning Objectives**: Implement composite key sorting using multiple stable Counting Sort passes.

**Statement**:
A university registrar must sort an array of student records. Each record has:
- `gpa`: integer rounded to range $[0, 10]$ (primary key, descending).
- `exam1`: integer in $[0, 100]$ (secondary key, descending).
- `student_id`: 6-digit unique integer in $[100000, 999999]$ (tertiary tie-breaker, ascending).
Design an algorithm that sorts $n$ students in strictly $O(n)$ linear time. Specify the sequence of stable passes and justify correctness.

<details>
<summary><strong>Hint 1</strong></summary>
To sort descending using an ascending Counting Sort, invert the key ($10 - \text{gpa}$ or $100 - \text{exam1}$) or place elements from highest bucket to lowest. Apply passes from least significant key (`student_id`) to most significant (`gpa`).
</details>

---

<a id="problem-8"></a>
### Problem 8: AVL Tree Height-Balance Invariant & Rotation Trace
- **Difficulty**: `Level 3`
- **Domain**: Core Data Structures (Module 00.2)
- **Learning Objectives**: Calculate balance factors and execute tree rotations.

**Statement**:
1. State the formal balance invariant of an AVL tree.
2. Starting with an empty AVL tree, insert the following keys in sequence:
   $$
   [40, 20, 10, 25, 30, 22]
   $$
   For each insertion that violates the AVL invariant:
   - Identify the first unbalanced ancestor (the node with balance factor $\pm 2$).
   - Identify the rotation type (LL, RR, LR, or RL).
   - Draw the resulting tree after rotation.
3. State the maximum height of an AVL tree with $n$ keys in terms of Fibonacci numbers.

<details>
<summary><strong>Hint 1</strong></summary>
Inserting 10 causes an LL imbalance at 40 (balance factor $+2$). A single right rotation around 40 restores balance. Inserting 30 causes an LR imbalance at 20.
</details>

---

<a id="problem-9"></a>
### Problem 9: Condensation DAG & Reachability in Tarjan's SCC
- **Difficulty**: `Level 3`
- **Domain**: Graph Foundations (Module 00.3)
- **Learning Objectives**: Analyze structural properties of the condensation DAG.

**Statement**:
Let $G = (V, E)$ be a directed graph, and let $G^{\text{SCC}} = (V', E')$ be its Condensation Graph, where each vertex in $V'$ is an SCC of $G$.
1. Prove that $G^{\text{SCC}}$ is always a Directed Acyclic Graph (DAG).
2. Prove that if $G^{\text{SCC}}$ contains a unique source component $S$ (in-degree 0 in $G^{\text{SCC}}$), then every vertex in $S$ is a **mother vertex** of $G$.
3. What happens if $G^{\text{SCC}}$ contains two or more source components? Can a mother vertex exist?

<details>
<summary><strong>Hint 1</strong></summary>
If $G^{\text{SCC}}$ contained a cycle, all SCCs along the cycle could reach each other, violating the maximality of Strongly Connected Components.
</details>

---

<a id="problem-10"></a>
### Problem 10: Floyd's Linear-Time Heapify Proof
- **Difficulty**: `Level 3`
- **Domain**: Core Data Structures (Module 00.2) & Mathematical Foundations (Module 00.1)
- **Learning Objectives**: Bound geometric-arithmetic series in data structure construction.

**Statement**:
Floyd's bottom-up `heapify` constructs a binary heap of size $n$ by sifting down nodes from index $\lfloor n/2 \rfloor - 1$ down to $0$.
1. Prove mathematically that the total number of element comparisons/swaps is at most $O(n)$, evaluating the exact summation:
   $$
   S = \sum_{h=0}^{\lfloor \log_2 n \rfloor} \frac{h}{2^h}.
   $$
2. Why does building a heap by $n$ successive `insert` operations (sifting up) take $\Theta(n \log n)$ time in the worst case instead of $O(n)$?

<details>
<summary><strong>Hint 1</strong></summary>
There are at most $\lceil n / 2^{h+1} \rceil$ nodes at height $h$. The cost to sift down a node at height $h$ is $O(h)$. The sum is bounded by $n \sum_{h=0}^\infty \frac{h}{2^h}$. Compute $S - \frac{1}{2}S$.
</details>

---

<a id="problem-11"></a>
### Problem 11: Exchange Argument for Minimum Spanning Trees
- **Difficulty**: `Level 4`
- **Domain**: Graph Foundations (Module 00.3) & Mathematical Foundations (Module 00.1)
- **Learning Objectives**: Execute a rigorous exchange argument proof on matroids/trees.

**Statement**:
Let $G = (V, E, w)$ be a connected, undirected weighted graph with distinct edge weights.
Suppose $e = (u, v)$ is an edge in $E$ such that for **some** cycle $C$ containing $e$, $e$ is **not** the heaviest edge in $C$.
Does it necessarily follow that $e$ belongs to the Minimum Spanning Tree of $G$?
- If true, prove it using the Cut/Cycle property.
- If false, construct a minimal counterexample graph, show the MST, and identify why the condition is insufficient.

<details>
<summary><strong>Hint 1</strong></summary>
The Cycle Property states that the *heaviest* edge in a cycle is excluded from every MST. Does being *not* the heaviest in one cycle guarantee inclusion? What if $e$ belongs to another cycle where it is the heaviest?
</details>

---

<a id="problem-12"></a>
### Problem 12: Bellman-Ford Negative Cycle Extraction
- **Difficulty**: `Level 4`
- **Domain**: Graph Foundations (Module 00.3)
- **Learning Objectives**: Detect and reconstruct negative-weight cycles in directed graphs.

**Statement**:
Given a directed graph $G = (V, E, w)$ with arbitrary real edge weights:
1. Prove that if an edge $(u, v)$ can be relaxed on the $|V|$-th iteration of Bellman-Ford ($d[u] + w(u, v) < d[v]$), then $v$ can reach or is part of a negative-weight cycle.
2. Design an algorithm `extract_negative_cycle(graph)` that, starting from such an edge, follows parent pointers to extract and return the exact vertex sequence of the negative cycle $\langle c_1, c_2, \dots, c_k, c_1 \rangle$ in $O(V)$ time.

<details>
<summary><strong>Hint 1</strong></summary>
Trace back parent pointers from $v$ for $|V|$ steps. By the Pigeonhole Principle, at least one vertex must be visited twice, identifying a cycle!
</details>

---

<a id="problem-13"></a>
### Problem 13: Hopcroft-Tarjan Articulation Point Criterion Proof
- **Difficulty**: `Level 4`
- **Domain**: Graph Foundations (Module 00.3) & Mathematical Foundations (Module 00.1)
- **Learning Objectives**: Formulate inductive proofs on DFS trees.

**Statement**:
In the Hopcroft-Tarjan DFS algorithm on a connected undirected graph $G$:
1. Prove that a non-root vertex $u$ is an articulation point if and only if it has a child $v$ in the DFS tree such that $\text{lowlink}[v] \ge \text{discovery}[u]$.
2. Explain precisely what structural property would fail if the root vertex were evaluated using this same criterion.

<details>
<summary><strong>Hint 1</strong></summary>
If $\text{lowlink}[v] \ge \text{discovery}[u]$, no back edge from any descendant of $v$ reaches a proper ancestor of $u$. Deleting $u$ destroys all paths from $v$ to the rest of the graph.
</details>

---

<a id="problem-14"></a>
### Problem 14: Information-Theoretic Lower Bound for Ternary Search
- **Difficulty**: `Level 5`
- **Domain**: Elementary Algorithms (Module 00.4) & Mathematical Foundations (Module 00.1)
- **Learning Objectives**: Apply decision tree lower bounds to generalized comparison queries.

**Statement**:
Suppose a computer architecture allows a single atomic ternary comparison operation $\text{compare}(A[i], x)$ returning $-1, 0,$ or $+1$.
1. Construct the ternary decision tree model for searching an element $x$ in a sorted array $A[0 \dots n-1]$.
2. Prove the information-theoretic lower bound on the number of comparisons in the worst case.
3. Compare the constant factors in the number of comparisons between Binary Search and Ternary Search. Why is Binary Search practically faster despite Ternary Search dividing the space by 3?

<details>
<summary><strong>Hint 1</strong></summary>
A ternary search divides the range into 3 parts, requiring 2 comparisons per step! Calculate $(2 / \log_2 3) \log_2 n \approx 1.26 \log_2 n$ versus $1 \log_2 n$.
</details>

---

<a id="problem-15"></a>
### Problem 15: Cumulative Synthesis: Dual-Heap Running Median & Graph Bottleneck Paths
- **Difficulty**: `Level 5`
- **Domain**: Core Data Structures (Module 00.2), Graph Foundations (Module 00.3), & Elementary Algorithms (Module 00.4)
- **Learning Objectives**: Integrate multiple foundational paradigms into a composite system.

**Statement**:
A high-frequency network monitoring system receives a real-time stream of edge latency measurements over an undirected graph $G = (V, E)$.
1. Design a data structure `StreamingMedian` using two heaps (`MaxHeap` for lower half, `MinHeap` for upper half) that supports `insert(latency)` in $O(\log n)$ and `get_median()` in $O(1)$ time, maintaining size balance $|n_{\text{low}} - n_{\text{high}}| \le 1$.
2. Given a connected network where each edge has a capacity $c(e)$, the **bottleneck capacity** of a path $P$ is $\min_{e \in P} c(e)$.
   - Design an algorithm `max_bottleneck_path(graph, s, t)` that finds a path from $s$ to $t$ maximizing the bottleneck capacity.
   - Prove that this problem can be solved either by modifying Dijkstra with a max-heap in $O((V + E) \log V)$ or by adapting Kruskal's Maximum Spanning Tree in $O(E \log V)$ time.

<details>
<summary><strong>Hint 1</strong></summary>
For the dual heap: the top of max-heap $\le$ top of min-heap. For the bottleneck path: this is the Maximum Bottleneck Tree problem, dual to MST.
</details>
