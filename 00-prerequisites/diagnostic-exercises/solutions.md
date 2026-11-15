# Diagnostic Assessment: Cumulative Solutions (`solutions.md`)

**Stage**: `00-prerequisites`  
**Problem Statements**: [`problems.md`](problems.md)

---

<a id="solution-1"></a>
### Solution 1: Master Theorem and Asymptotic Growth Hierarchy

1. **Asymptotic Growth Ordering**:
   Let us simplify each function:
   - $g_7(n) = \sqrt{n} \log n = n^{0.5} \log n$.
   - $g_5(n) = n \log^3 n$.
   - $g_2(n) = 2^{2^{\log_2 \log_2 n}} = 2^{\log_2 n} = n$.
   - $g_4(n) = 4^{\log_2 n} = (2^2)^{\log_2 n} = (2^{\log_2 n})^2 = n^2$.
   - $g_1(n) = n^{\log_2 7} \approx n^{2.8074}$.
   - $g_6(n) = 2^n$.
   - $g_3(n) = n! \approx \sqrt{2\pi n}(n/e)^n$.

   Ranking by strictly non-decreasing growth ($f \prec g$ if $f = o(g)$):
   $$
   g_7(n) \prec g_2(n) \prec g_5(n) \prec g_4(n) \prec g_1(n) \prec g_6(n) \prec g_3(n).
   $$
   Explicitly:
   $$
   \sqrt{n} \log n \prec n \prec n \log^3 n \prec n^2 \prec n^{\log_2 7} \prec 2^n \prec n!.
   $$
   There are no pairs with $f_i = \Theta(f_j)$ (all growth classes are strictly separated).

2. **Master Theorem Solution**:
   $$
   T(n) = 8 T(n/4) + n \sqrt{n}.
   $$
   Here $a = 8, b = 4$, and $f(n) = n^{1.5} = n^{3/2}$.
   The critical exponent is:
   $$
   c_{\text{crit}} = \log_b a = \log_4 8 = \frac{\log_2 8}{\log_2 4} = \frac{3}{2} = 1.5.
   $$
   Since $f(n) = n^{3/2} = \Theta(n^{c_{\text{crit}}})$, **Case 2** of the Master Theorem applies with $k = 0$:
   $$
   T(n) = \Theta(n^{c_{\text{crit}}} \log n) = \Theta(n^{1.5} \log n) = \Theta(n \sqrt{n} \log n). \quad \blacksquare
   $$

---

<a id="solution-2"></a>
### Solution 2: BFS Shortest Paths vs. DFS Traversal Invariants

1. **BFS Distance Invariant Proof**:
   **Claim**: In an unweighted undirected graph, $|d_{\text{BFS}}[u] - d_{\text{BFS}}[v]| \le 1$ for all $(u, v) \in E$.
   *Proof*:
   Without loss of generality, assume $u$ is discovered before or at the same time as $v$, so $d_{\text{BFS}}[u] \le d_{\text{BFS}}[v]$.
   When $u$ is dequeued by BFS, all its incident edges are scanned.
   - If $v$ has already been discovered, then by queue monotonicity $d_{\text{BFS}}[v] \le d_{\text{BFS}}[u] + 1$.
   - If $v$ has not yet been discovered, $v$ is immediately enqueued with $d_{\text{BFS}}[v] = d_{\text{BFS}}[u] + 1$.
   In either case, $d_{\text{BFS}}[v] - d_{\text{BFS}}[u] \le 1$.
   Since $d_{\text{BFS}}[u] \le d_{\text{BFS}}[v]$, $|d_{\text{BFS}}[u] - d_{\text{BFS}}[v]| \in \{0, 1\}$.
   Therefore, $|d_{\text{BFS}}[u] - d_{\text{BFS}}[v]| \ge 2$ is **impossible**. $\blacksquare$

2. **Absence of Cross Edges in Undirected DFS**:
   **Claim**: In a DFS forest of an undirected graph, every edge is either a Tree Edge or a Back Edge. No Cross Edges exist.
   *Proof*:
   Suppose $(u, v) \in E$ is an edge, and suppose without loss of generality that $u$ is discovered before $v$ ($d[u] < d[v]$).
   When the DFS invocation for $u$ is active, edge $(u, v)$ is considered before $u$ finishes.
   Because $v$ is adjacent to $u$, $v$ must be visited during the recursive exploration of $u$'s descendants.
   Hence $v$ becomes a descendant of $u$ in the DFS tree ($[d[v], f[v]] \subset [d[u], f[u]]$).
   By definition, a cross edge connects two vertices where neither is an ancestor of the other. Since one must be an ancestor of the other, no cross edge can exist. $\blacksquare$

---

<a id="solution-3"></a>
### Solution 3: Monotone Predicate Binary Search on Continuous Domain

1. **Initial Search Interval**:
   Let $[L, R] = [0, \max(1.0, C)]$.
   - If $C \ge 1$, then $1 \le \sqrt[3]{C} \le C$, so $\sqrt[3]{C} \in [0, C]$.
   - If $0 < C < 1$, then $C < \sqrt[3]{C} < 1$, so $\sqrt[3]{C} \in [0, 1.0]$.
   Thus $[0, \max(1.0, C)]$ is guaranteed to contain $\sqrt[3]{C}$.

2. **Monotone Predicate**:
   The predicate $P(x) = (x^3 \ge C)$ is strictly monotonically increasing on $x \in [0, \infty)$.

3. **Required Iterations**:
   Each bisection halves the interval length: $|R_k - L_k| = \frac{R_0 - L_0}{2^k}$.
   To guarantee absolute error $|x^* - \sqrt[3]{C}| \le \varepsilon$:
   $$
   \frac{\max(1.0, C)}{2^k} \le \varepsilon \implies 2^k \ge \frac{\max(1.0, C)}{\varepsilon} \implies k \ge \left\lceil \log_2\left(\frac{\max(1.0, C)}{\varepsilon}\right) \right\rceil.
   $$

```python
def cube_root(C: float, epsilon: float = 1e-9) -> float:
    if C < 0:
        return -cube_root(-C, epsilon)
    if C == 0:
        return 0.0

    low = 0.0
    high = max(1.0, C)

    while high - low > epsilon:
        mid = low + (high - low) / 2.0
        if mid * mid * mid >= C:
            high = mid
        else:
            low = mid

    return low + (high - low) / 2.0
```

---

<a id="solution-4"></a>
### Solution 4: Amortized Analysis of Dynamic Array with Asymmetric Thresholds

1. **Potential Function**:
   Define the potential function relative to the stable baseline $n = C/2$:
   $$
   \Phi(D_i) = \begin{cases}
   2n - C & \text{if } n \ge C/2, \\
   C - 2n & \text{if } n < C/2.
   \end{cases}
   $$
   Notice that:
   - When array is empty ($n = 0, C = 4$): $\Phi(D_0) = 4 - 0 = 4$ (or normalize by starting at $C_0=0 \implies \Phi \ge 0$).
   - For all states, $\Phi(D_i) \ge 0$ since $2n \ge C$ when $n \ge C/2$, and $C \ge 2n$ when $n < C/2$.
   - Immediately after doubling ($n = C_{\text{old}} = C_{\text{new}} / 2$), $\Phi = 2(C_{\text{new}} / 2) - C_{\text{new}} = 0$.
   - Immediately after halving ($n = C_{\text{old}} / 3$, $C_{\text{new}} = C_{\text{old}} / 2 \implies n = \frac{2}{3} C_{\text{new}} \ge C_{\text{new}} / 2$), $\Phi = 2(\frac{2}{3}C) - C = \frac{1}{3}C \ge 0$.

2. **Amortized Cost Proof**:
   - **`append` without resize** ($n < C$):
     - Actual cost $c = 1$.
     - $\Delta \Phi = (2(n+1) - C) - (2n - C) = 2$.
     - $\hat{c} = c + \Delta \Phi = 1 + 2 = 3 = O(1)$.
   - **`append` with resize** ($n = C \to C_{\text{new}} = 2C$):
     - Actual cost $c = n + 1$.
     - $\Phi_{\text{before}} = 2n - C = 2C - C = C = n$.
     - $\Phi_{\text{after}} = 2(n + 1) - 2C = 2$.
     - $\Delta \Phi = 2 - n$.
     - $\hat{c} = (n + 1) + (2 - n) = 3 = O(1)$.
   - **`pop` without resize**:
     - $\hat{c} \le 1 + 2 = 3 = O(1)$.
   - **`pop` with resize**:
     - Halving drops capacity by $C/2$ with $c = n$. The accumulated potential pays for copying. $\hat{c} = O(1)$.

3. **Thrashing Prevention**:
   If we halved at $n \le C/2$, an alternating sequence of `append` and `pop` at $n = C/2$ would trigger full array reallocations on every step, resulting in $\Theta(n)$ worst-case per operation and $\Theta(n)$ amortized cost (thrashing). A gap between doubling ($n = C$) and halving ($n \le C/3$ or $C/4$) creates a buffer of $\Theta(C)$ cheap operations before another resize is triggered.

---

<a id="solution-5"></a>
### Solution 5: Internal vs. External Iterator Semantics for Linked Lists

```python
from __future__ import annotations
from typing import Any, Callable, Generic, Optional, TypeVar

T = TypeVar("T")


class _Node(Generic[T]):

    def __init__(self, data: T, next_node: Optional[_Node[T]] = None):
        self.data = data
        self.next = next_node


class ListIterator(Generic[T]):

    def __init__(self, linked_list: SinglyLinkedList[T]):
        self._list = linked_list
        self._curr = linked_list._head
        self._prev: Optional[_Node[T]] = None

    def has_next(self) -> bool:
        return self._curr is not None

    def current(self) -> T:
        if self._curr is None:
            raise StopIteration("Iterator at end of list.")
        return self._curr.data

    def next(self) -> T:
        val = self.current()
        self._prev = self._curr
        self._curr = self._curr.next
        return val

    def insert(self, data: T) -> None:
        new_node = _Node(data, self._curr)
        if self._prev is None:
            self._list._head = new_node
        else:
            self._prev.next = new_node
        self._curr = new_node
        self._list._length += 1

    def remove(self) -> T:
        if self._curr is None:
            raise IndexError("Cannot remove at end of list.")
        removed_data = self._curr.data
        if self._prev is None:
            self._list._head = self._curr.next
            self._curr = self._list._head
        else:
            self._prev.next = self._curr.next
            self._curr = self._prev.next
        self._list._length -= 1
        return removed_data


class SinglyLinkedList(Generic[T]):

    def __init__(self):
        self._head: Optional[_Node[T]] = None
        self._length: int = 0

    def append(self, data: T) -> None:
        new_node = _Node(data)
        if self._head is None:
            self._head = new_node
        else:
            curr = self._head
            while curr.next is not None:
                curr = curr.next
            curr.next = new_node
        self._length += 1

    def iterar(self, visitor: Callable[[T], bool]) -> None:
        """Internal iterator: calls visitor(x). Stops if visitor returns False."""
        curr = self._head
        while curr is not None:
            if not visitor(curr.data):
                break
            curr = curr.next

    def iterator(self) -> ListIterator[T]:
        return ListIterator(self)
```

**Usage to Sum Even Numbers until Negative**:
```python
from data_structures import SinglyLinkedList as _SLL

linked_list = _SLL()
for val in [2, 4, 6, -1, 8, 10]:
    linked_list.insert_last(val)

total_even_sum = 0


def visitor(val: int) -> bool:
    global total_even_sum
    if val < 0:
        return False  # Abort internal iteration early!
    if val % 2 == 0:
        total_even_sum += val
    return True


linked_list.iterate(visitor)
assert total_even_sum == 12
```

---

<a id="solution-6"></a>
### Solution 6: Topological Sort & Critical Path Task Scheduling

```python
from collections import deque
from typing import Any, Dict, List, Tuple


def earliest_completion_time(
    graph, durations: Dict[Any, int]
) -> Tuple[Dict[Any, int], int]:
    in_deg = {v: graph.in_degree(v) for v in graph.vertices()}
    ect = {v: durations[v] for v in graph.vertices()}

    queue = deque([v for v, deg in in_deg.items() if deg == 0])
    processed = 0

    while queue:
        u = queue.popleft()
        processed += 1
        for v in graph.neighbors(u):
            # Dynamic programming relaxation on DAG
            if ect[u] + durations[v] > ect[v]:
                ect[v] = ect[u] + durations[v]
            in_deg[v] -= 1
            if in_deg[v] == 0:
                queue.append(v)

    if processed != len(graph):
        raise ValueError("Task graph contains a cycle; deadlock.")

    total_time = max(ect.values()) if ect else 0
    return ect, total_time
```

- **Complexity**: $O(V + E)$ time, $O(V)$ space.

---

<a id="solution-7"></a>
### Solution 7: Multi-Key Stable Sorting via Radix Sort

```python
from typing import Any, List


def sort_students(students: List[dict]) -> List[dict]:
    # Pass 1: Sort by student_id ascending [100000, 999999]
    # (Since range is 900,000, we can use 2 passes of base-1000 radix sort or standard counting sort)
    s1 = counting_sort(
        students,
        key=lambda s: s["student_id"],
        min_val=100000,
        max_val=999999,
    )

    # Pass 2: Sort by exam1 descending [0, 100] -> invert key: (100 - exam1) ascending
    s2 = counting_sort(
        s1, key=lambda s: 100 - s["exam1"], min_val=0, max_val=100
    )

    # Pass 3: Sort by gpa descending [0, 10] -> invert key: (10 - gpa) ascending
    s3 = counting_sort(s2, key=lambda s: 10 - s["gpa"], min_val=0, max_val=10)

    return s3
```

- **Correctness**: Stability of Counting Sort guarantees that when Pass 3 sorts by `gpa`, students with the same GPA retain their `exam1` ranking from Pass 2, and students with identical GPA and `exam1` retain their `student_id` ordering from Pass 1.
- **Complexity**: $O(n + 900{,}000 + 100 + 10) = O(n)$ time.

---

<a id="solution-8"></a>
### Solution 8: AVL Tree Height-Balance Invariant & Rotation Trace

1. **AVL Invariant**: For every node $x$, the height difference between its left and right subtrees (the balance factor $\text{BF}(x) = h(\text{left}) - h(\text{right})$) satisfies $\text{BF}(x) \in \{-1, 0, 1\}$.
2. **Step-by-step Trace**:
   - Insert 40, 20: Tree is `40 -> L: 20` (height 2, balanced).
   - Insert 10:
     - 40 has left height 2, right height 0 $\implies \text{BF}(40) = +2$. Left child 20 has $\text{BF}(20) = +1$.
     - **Rotation**: Single Right Rotation (**LL Rotation**) at 40.
     - Result: 20 becomes root, left child 10, right child 40.
   - Insert 25: Added as left child of 40. Tree is balanced.
   - Insert 30: Added as right child of 25.
     - Path from 30 up: $\text{BF}(25) = -1$, $\text{BF}(40) = +2$. Child 25 has $\text{BF} = -1$.
     - **Rotation**: Left-Right Rotation (**LR Rotation**) at 40 (left rotate at 25, then right rotate at 40).
     - Result: 30 becomes right child of 20; 30 has left child 25 and right child 40.
   - Insert 22: Added as left child of 25.
     - Root 20 has left height 2 (node 10), right height 3 (nodes 30, 25, 22) $\implies \text{BF}(20) = 2 - 3 = -1$ (balanced!).
3. **Maximum Height**:
   Let $N(h)$ be the minimum number of nodes in an AVL tree of height $h$. $N(0) = 0, N(1) = 1, N(h) = 1 + N(h-1) + N(h-2) = F_{h+2} - 1$.
   Solving the Fibonacci recurrence gives:
   $$
   h \le \frac{1}{\log_2 \phi} \log_2(n + 2) \approx 1.4404 \log_2(n + 2).
   $$

---

<a id="solution-9"></a>
### Solution 9: Condensation DAG & Reachability in Tarjan's SCC

1. **Proof that $G^{\text{SCC}}$ is Acyclic**:
   Suppose for contradiction that $G^{\text{SCC}}$ contains a directed cycle $C = \langle C_1, C_2, \dots, C_k, C_1 \rangle$.
   For any pair of SCCs $C_i$ and $C_{i+1}$, there exists an edge $u \to v$ with $u \in C_i$ and $v \in C_{i+1}$.
   Since each $C_j$ is strongly connected, any vertex in $C_i$ can reach any vertex in $C_{i+1}$.
   Traversing the cycle $C$, any vertex in $C_1$ can reach any vertex in $C_k$, and from $C_k$ return to $C_1$.
   Thus, all vertices in $\bigcup_{i=1}^k C_i$ are mutually reachable!
   This contradicts the maximality of Strongly Connected Components. Hence $G^{\text{SCC}}$ is a DAG. $\blacksquare$

2. **Source Component & Mother Vertex**:
   - In a DAG, a topological sort exists. Any vertex in the unique source component $S$ has a directed path in $G^{\text{SCC}}$ to every other component, and within each SCC all vertices are mutually reachable. Thus every $u \in S$ is a mother vertex.
   - If $G^{\text{SCC}}$ has $\ge 2$ source components $S_1$ and $S_2$, neither has incoming edges. Thus no vertex in $S_1$ can reach $S_2$, and no vertex in $S_2$ can reach $S_1$. Consequently, **no mother vertex can exist**. $\blacksquare$

---

<a id="solution-10"></a>
### Solution 10: Floyd's Linear-Time Heapify Proof

1. **Evaluation of Summation**:
   A binary tree with $n$ nodes has height $H = \lfloor \log_2 n \rfloor$. The number of nodes at height $h$ is at most $\lceil n / 2^{h+1} \rceil$.
   A node at height $h$ can sift down at most $h$ levels. The total work is:
   $$
   W \le \sum_{h=0}^H \left\lceil \frac{n}{2^{h+1}} \right\rceil O(h) \le O(n) \sum_{h=0}^\infty \frac{h}{2^h}.
   $$
   Let $S = \sum_{h=0}^\infty \frac{h}{2^h} = 0 + \frac{1}{2} + \frac{2}{4} + \frac{3}{8} + \dots$
   Multiplying by $\frac{1}{2}$:
   $$
   \frac{1}{2} S = \sum_{h=0}^\infty \frac{h}{2^{h+1}} = \frac{0}{2} + \frac{1}{4} + \frac{2}{8} + \dots
   $$
   Subtracting $\frac{1}{2} S$ from $S$:
   $$
   S - \frac{1}{2} S = \frac{1}{2} S = \sum_{h=1}^\infty \frac{1}{2^h} = 1 \implies S = 2.
   $$
   Therefore:
   $$
   W \le O(n) \cdot 2 = \Theta(n). \quad \blacksquare
   $$

2. **Why Successive Inserts Take $\Theta(n \log n)$**:
   Successive insertion sifts up from the leaves. In a binary tree, $\lceil n/2 \rceil$ of the nodes are leaves at depth $\Theta(\log n)$. Sifting up each leaf costs $\Theta(\log n)$ comparisons, giving $\sum_{i=1}^n \log_2 i = \Theta(n \log n)$.

---

<a id="solution-11"></a>
### Solution 11: Exchange Argument for Minimum Spanning Trees

**Claim**: The statement is **FALSE**.
- Minimal Counterexample:
  Consider a 4-cycle $C_4$ with vertices $\{A, B, C, D\}$ and edge weights:
  - $w(A, B) = 1$
  - $w(B, C) = 2$
  - $w(C, D) = 3$
  - $w(D, A) = 4$
  - Add chord edge $(B, D)$ with weight $w(B, D) = 2.5$.
  - In cycle $C_1 = \langle B, C, D, B \rangle$, edge $(B, D)$ has weight $2.5$, while $(C, D)$ has weight $3$. Here, $(B, D)$ is **not** the heaviest edge in $C_1$ (since $2.5 < 3$).
  - However, in cycle $C_2 = \langle A, B, D, A \rangle$, edge weights are $w(A, B)=1, w(B, D)=2.5, w(D, A)=4$.
  - Run Kruskal's algorithm on the whole graph:
    - Pick $(A, B)$ (weight 1).
    - Pick $(B, C)$ (weight 2).
    - Pick $(B, D)$? If picked (2.5), then to connect $D$ to $C$ costs 3.
    - True MST picks edges: $(A, B)$ [1], $(B, C)$ [2], and $(B, D)$ [2.5] total 5.5, or $(A, B)$ [1], $(B, C)$ [2], $(C, D)$ [3] total 6.
  - To make an exact counterexample where $e$ is strictly excluded:
    Let vertices be $\{1, 2, 3, 4, 5\}$:
    - Path $1-2-3$ with edges weight 1, 1.
    - Edge $(1, 3)$ with weight 5.
    - Add vertex 4 with edges $(1, 4)$ weight 10, $(3, 4)$ weight 2.
    - Cycle $C = \langle 1, 3, 4, 1 \rangle$ has weights $(5, 2, 10)$. Edge $(1, 3)$ (weight 5) is NOT the heaviest in $C$ (10 is).
    - Yet in cycle $\langle 1, 2, 3, 1 \rangle$, edge $(1, 3)$ has weight 5 while the alternate path has weights $1 + 1 = 2$. By the Cycle Property, $(1, 3)$ is the unique heaviest edge in $\langle 1, 2, 3, 1 \rangle$, so $(1, 3)$ **CANNOT belong to any MST**! $\blacksquare$

---

<a id="solution-12"></a>
### Solution 12: Bellman-Ford Negative Cycle Extraction

```python
from typing import Any, List, Optional


def extract_negative_cycle(graph) -> Optional[List[Any]]:
    vertices = graph.vertices()
    dist = {v: 0.0 for v in vertices}  # Start from super-source
    parent = {v: None for v in vertices}
    edges = graph.edges()

    # Relax |V| - 1 times
    for _ in range(len(vertices) - 1):
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u

    # |V|-th pass: detect relaxation
    relax_v = None
    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            parent[v] = u
            relax_v = v
            break

    if relax_v is None:
        return None  # No negative cycle

    # Follow parent pointers |V| times to guarantee entering cycle
    curr = relax_v
    for _ in range(len(vertices)):
        curr = parent[curr]

    # Trace out the cycle
    cycle = []
    cycle_start = curr
    while True:
        cycle.append(curr)
        curr = parent[curr]
        if curr == cycle_start and len(cycle) > 0:
            break
    cycle.append(cycle_start)
    cycle.reverse()
    return cycle
```

- **Complexity**: $O(V \cdot E)$ for Bellman-Ford passes, $O(V)$ for cycle extraction.

---

<a id="solution-13"></a>
### Solution 13: Hopcroft-Tarjan Articulation Point Criterion Proof

1. **Proof of Non-Root Criterion**:
   - $(\impliedby)$ Suppose $u$ is not the root, and there exists a child $v$ of $u$ in the DFS tree with $\text{lowlink}[v] \ge \text{discovery}[u]$.
     By definition of low-link, no vertex in the subtree $T_v$ rooted at $v$ has a back edge to any ancestor of $u$.
     Every path from any node in $T_v$ to the root of the DFS tree (and thus to any node outside $T_v$) must pass through $u$.
     Therefore, removing $u$ disconnects $T_v$ from the rest of the graph, increasing the number of connected components. Thus $u$ is an articulation point.
   - $(\implies)$ Contrapositive: Suppose for all children $v_i$ of $u$, $\text{lowlink}[v_i] < \text{discovery}[u]$.
     Then each subtree $T_{v_i}$ contains a back edge to some ancestor of $u$.
     Removing $u$ leaves every child subtree $T_{v_i}$ connected to the ancestors of $u$. The ancestors remain connected via tree edges to the root. Thus $G \setminus \{u\}$ remains connected, meaning $u$ is not an articulation point. $\blacksquare$

2. **Root Failure**:
   For the root $r$, $\text{discovery}[r] = 1$. Since no vertex has a discovery timestamp $< 1$, every child $v$ trivially satisfies $\text{lowlink}[v] \ge 1 = \text{discovery}[r]$. If the root criterion were applied, the root would always be falsely classified as an articulation point, even if it had only a single child (e.g. a simple line graph $1-2-3$ where root 1 is a leaf!).

---

<a id="solution-14"></a>
### Solution 14: Information-Theoretic Lower Bound for Ternary Search

1. **Decision Tree Model**:
   There are $n + 1$ possible search outcomes ($x = A[0], x = A[1], \dots, x = A[n-1]$, or $x \notin A$).
   Each atomic ternary comparison produces 3 branches ($-1, 0, +1$).
   A ternary tree of height $h$ has at most $3^h$ leaves:
   $$
   3^h \ge n + 1 \implies h \ge \log_3(n + 1) = \frac{\ln(n + 1)}{\ln 3} = \Omega(\log n).
   $$

2. **Comparison Count Analysis**:
   - **Binary Search**: Evaluates 1 comparison per step, halving the range ($L \to L/2$).
     Number of comparisons: $\log_2 n \approx 1.00 \log_2 n$.
   - **Ternary Search**: Evaluates 2 comparisons per step to divide the range into 3 parts ($L \to L/3$).
     Number of steps: $\log_3 n$.
     Total comparisons:
     $$
     2 \times \log_3 n = 2 \times \frac{\log_2 n}{\log_2 3} \approx \frac{2}{1.585} \log_2 n \approx 1.26 \log_2 n.
     $$
   - **Conclusion**: Ternary Search performs $\approx 26\%$ more comparisons than Binary Search! Binary Search is mathematically optimal for comparison efficiency.

---

<a id="solution-15"></a>
### Solution 15: Cumulative Synthesis: Dual-Heap Running Median & Graph Bottleneck Paths

```python
import heapq
import math
from typing import Any, List, Optional, Tuple


class StreamingMedian:
    """
    Maintains running median over an incoming stream in O(log n) per insert and O(1) query.
    Uses max-heap for lower half and min-heap for upper half.
    """

    def __init__(self):
        self.low = []  # Max-heap (store negated values)
        self.high = []  # Min-heap

    def insert(self, val: float) -> None:
        if not self.low or val <= -self.low[0]:
            heapq.heappush(self.low, -val)
        else:
            heapq.heappush(self.high, val)

        # Rebalance: ensure len(low) == len(high) or len(low) == len(high) + 1
        if len(self.low) > len(self.high) + 1:
            heapq.heappush(self.high, -heapq.heappop(self.low))
        elif len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))

    def get_median(self) -> float:
        if not self.low and not self.high:
            raise ValueError("Empty stream.")
        if len(self.low) > len(self.high):
            return -self.low[0]
        return (-self.low[0] + self.high[0]) / 2.0


def max_bottleneck_path(
    graph, s: Any, t: Any
) -> Tuple[float, Optional[List[Any]]]:
    """
    Find maximum bottleneck path from s to t using modified Dijkstra with max-heap.
    Time: O((V + E) log V).
    """
    bottleneck = {v: -math.inf for v in graph.vertices()}
    parent = {v: None for v in graph.vertices()}
    bottleneck[s] = math.inf

    # Priority queue stores (-bottleneck_capacity, vertex)
    pq = [(-math.inf, s)]
    visited = set()

    while pq:
        neg_cap, u = heapq.heappop(pq)
        cap = -neg_cap
        if u in visited:
            continue
        visited.add(u)

        if u == t:
            break

        for v, edge_cap in graph.neighbors(u).items():
            candidate = min(cap, edge_cap)
            if candidate > bottleneck[v]:
                bottleneck[v] = candidate
                parent[v] = u
                heapq.heappush(pq, (-candidate, v))

    if bottleneck[t] == -math.inf:
        return 0.0, None

    # Reconstruct path
    path = []
    curr = t
    while curr is not None:
        path.append(curr)
        curr = parent[curr]
    path.reverse()
    return bottleneck[t], path
```

- **Proof of Optimality**: Analogous to Dijkstra's invariant. Because capacity along a path is monotone non-increasing with each edge, extracting the vertex with maximum available bottleneck capacity ensures that no future path can improve its capacity. $\blacksquare$
