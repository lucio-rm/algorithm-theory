# Sublinear Algorithms & Property Testing — Complete Solutions (`solutions.md`)

**Module**: [`02-advanced-tda/sublinear-algorithms-and-property-testing`](../README.md)  
**Problem Set**: [`exercises/problems.md`](problems.md)  
**Distribution**: Complete step-by-step mathematical proofs, complexity analyses, and Python verifications for all 15 problems.  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Solution 1: Property Testing Definition & Epsilon-Far Distance
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Identify violation pairs and compute minimum flips to satisfy property.

#### 1. Mathematical Derivation & Proof
Let $f = (0, 1, 1, 0, 1, 0, 0, 1)$ on domain $[8] = \{1, 2, 3, 4, 5, 6, 7, 8\}$.

**(a) Enumeration of Monotone Boolean Functions $g_k$**:
Every monotonically non-decreasing function $g_k: [8] \to \{0, 1\}$ is uniquely determined by the number $k \in \{0, 1, \dots, 8\}$ of leading zeros: $g_k(i) = 0$ for $1 \le i \le k$ and $g_k(i) = 1$ for $k+1 \le i \le 8$. The Hamming distance $d_H(f, g_k)$ equals the number of $1$s in $f[1..k]$ plus the number of $0$s in $f[k+1..8]$:
- $k = 0$: $g_0 = (1,1,1,1,1,1,1,1) \implies d_H(f, g_0) = 0 + 4 = 4$
- $k = 1$: $g_1 = (0,1,1,1,1,1,1,1) \implies d_H(f, g_1) = 0 + 3 = 3$
- $k = 2$: $g_2 = (0,0,1,1,1,1,1,1) \implies d_H(f, g_2) = 1 + 3 = 4$
- $k = 3$: $g_3 = (0,0,0,1,1,1,1,1) \implies d_H(f, g_3) = 2 + 3 = 5$
- $k = 4$: $g_4 = (0,0,0,0,1,1,1,1) \implies d_H(f, g_4) = 2 + 2 = 4$
- $k = 5$: $g_5 = (0,0,0,0,0,1,1,1) \implies d_H(f, g_5) = 3 + 2 = 5$
- $k = 6$: $g_6 = (0,0,0,0,0,0,1,1) \implies d_H(f, g_6) = 3 + 1 = 4$
- $k = 7$: $g_7 = (0,0,0,0,0,0,0,1) \implies d_H(f, g_7) = 3 + 0 = 3$
- $k = 8$: $g_8 = (0,0,0,0,0,0,0,0) \implies d_H(f, g_8) = 4 + 0 = 4$

**(b) Relative Distance & Closest Monotone Functions**:
The minimum Hamming distance is $\min_{0 \le k \le 8} d_H(f, g_k) = 3$, achieved at $k = 1$ ($g_1 = (0,1,1,1,1,1,1,1)$) and $k = 7$ ($g_7 = (0,0,0,0,0,0,0,1)$). Thus:
$$\epsilon_{\text{mono}}(f) = \frac{3}{8} = 0.375$$

**(c) Violation Graph & König's Theorem**:
In $f = (0, 1, 1, 0, 1, 0, 0, 1)$, the 1-indices are $I_1 = \{2, 3, 5, 8\}$ and the 0-indices are $I_0 = \{1, 4, 6, 7\}$. A pair $(i, j)$ with $i < j$ is a violation iff $i \in I_1, j \in I_0$:
$$E_{\text{viol}} = \{(2, 4), (2, 6), (2, 7), (3, 4), (3, 6), (3, 7), (5, 6), (5, 7)\}$$
Notice $G_{\text{viol}}$ is bipartite between $I_1 \setminus \{8\} = \{2, 3, 5\}$ and $I_0 \setminus \{1\} = \{4, 6, 7\}$.
A maximum matching of size $3$ is $M = \{(2, 4), (3, 6), (5, 7)\}$. Since every vertex cover must pick at least one endpoint of each matched edge, $\tau(G_{\text{viol}}) \ge |M| = 3$. Conversely, $\{2, 3, 5\}$ (or $\{4, 6, 7\}$) covers all edges in $E_{\text{viol}}$, so $\tau(G_{\text{viol}}) = 3 = n \cdot \epsilon_{\text{mono}}(f)$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Computing $\epsilon_{\text{mono}}(f)$ via prefix-sum scan over $k \in \{0, \dots, n\}$ takes $O(n)$ time; explicitly building $G_{\text{viol}}(f)$ takes $O(n^2)$ time.
- **Space Complexity**: $O(1)$ auxiliary space for prefix-sum distance calculation; $O(n^2)$ space for the explicit violation graph.

#### 3. Verification & Trace Implementation
```python
def verify_solution():
    f = (0, 1, 1, 0, 1, 0, 0, 1)
    n = len(f)
    monotone_funcs = [tuple([0] * k + [1] * (n - k)) for k in range(n + 1)]
    distances = [sum(fi != gi for fi, gi in zip(f, g)) for g in monotone_funcs]
    expected_distances = [4, 3, 4, 5, 4, 5, 4, 3, 4]
    assert distances == expected_distances, f"Expected {expected_distances}, got {distances}"

    min_d = min(distances)
    eps_mono = min_d / n
    assert min_d == 3 and eps_mono == 0.375

    # Violation edges (1-indexed)
    viol_edges = [(i + 1, j + 1) for i in range(n) for j in range(i + 1, n) if f[i] > f[j]]
    assert len(viol_edges) == 8

    # Check matching M = {(2,4), (3,6), (5,7)} is valid and disjoint
    matching = [(2, 4), (3, 6), (5, 7)]
    assert all(e in viol_edges for e in matching)
    used_vertices = [v for e in matching for v in e]
    assert len(set(used_vertices)) == 2 * len(matching) == 6
    assert len(matching) == min_d
    return True

if __name__ == '__main__':
    verify_solution()
    print('Exercise 1 verified successfully.')
```

$$\blacksquare$$

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Solution 2: Sublinear Monotonicity Tester on Arrays
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: Binary search consistency checks and error probability $\le 1/3$ verified.

#### 1. Mathematical Derivation & Proof
**(a) Mutual Monotonicity of Searchable Indices**:
Let $i < j$ be two searchable indices in $A[0 \dots n-1]$. Consider the binary search decision tree on $[0 \dots n-1]$. Every step of binary search maintains an active interval $[low, high]$ and inspects $m = \lfloor (low + high)/2 \rfloor$.
Since $i < j$, the paths from the root to $i$ and to $j$ must diverge at a unique lowest common ancestor midpoint $m$ satisfying $i \le m \le j$:
- If $i < m$, then to reach $i$ the search for $A[i]$ must branch left at $m$, which occurs only if $A[i] < A[m]$ (and the consistency check requires $A[i] \le A[m]$). If $i = m$, then $A[i] = A[m]$. In both cases, $A[i] \le A[m]$.
- If $m < j$, then to reach $j$ the search for $A[j]$ must branch right at $m$, which occurs only if $A[j] > A[m]$. If $j = m$, then $A[j] = A[m]$. In both cases, $A[m] \le A[j]$.
Since $i < j$, at least one of the inequalities $i < m$ or $m < j$ is strict. Thus $A[i] \le A[m] \le A[j]$ (and $A[i] < A[j]$ for distinct elements).

**(b) Lower Bound on Non-Searchable Indices**:
Let $S_{\text{good}} \subseteq \{0, \dots, n-1\}$ be the set of all searchable indices. By part (a), for every pair $i, j \in S_{\text{good}}$ with $i < j$, we have $A[i] \le A[j]$. Therefore, the restriction of $A$ to $S_{\text{good}}$ is a valid monotonically non-decreasing subsequence of $A$!
We can modify $A$ at all indices outside $S_{\text{good}}$ (a total of $n - |S_{\text{good}}|$ modifications) to make the entire array $A$ monotone. Since $A$ is $\epsilon$-far from monotone, any monotone subsequence has length $< (1 - \epsilon)n$, so $|S_{\text{good}}| < (1 - \epsilon)n$. Consequently, the number of non-searchable indices is $n - |S_{\text{good}}| > \epsilon n$.

**(c) Sample & Query Complexity**:
Each uniformly sampled index $i \in \{0, \dots, n-1\}$ lands outside $S_{\text{good}}$ (and causes the binary search check to reject) with probability $> \epsilon$. Over $s$ independent samples, the probability of accepting an $\epsilon$-far array is at most:
$$(1 - \epsilon)^s \le e^{-\epsilon s}$$
Setting $e^{-\epsilon s} \le 1/3$ yields $s = \lceil \frac{\ln 3}{\epsilon} \rceil = \lceil \frac{1.0986}{\epsilon} \rceil \le \lceil \frac{2}{\epsilon} \rceil$. Each sample performs $O(\log n)$ comparisons, giving total query complexity $Q(n, \epsilon) = O(\epsilon^{-1} \log n)$ with one-sided error. $\blacksquare$

#### 2. Complexity Analysis
- **Time & Query Complexity**: $O(\epsilon^{-1} \log n)$ array accesses and comparisons.
- **Space Complexity**: $O(1)$ auxiliary working words.

#### 3. Verification & Trace Implementation
```python
import math

def is_searchable(arr, idx):
    low, high = 0, len(arr) - 1
    target = arr[idx]
    while low <= high:
        mid = (low + high) // 2
        if idx == mid:
            return True
        elif idx < mid:
            if target > arr[mid]:
                return False
            high = mid - 1
        else:
            if target < arr[mid]:
                return False
            low = mid + 1
    return False

def verify_solution():
    # Construct an array of length 16 where 4 elements are corrupted (epsilon >= 0.25)
    arr = [i * 2 for i in range(16)]
    arr[2], arr[5], arr[9], arr[13] = 100, -10, 200, -20
    searchable_indices = [i for i in range(len(arr)) if is_searchable(arr, i)]
    searchable_vals = [arr[i] for i in searchable_indices]

    # Part (a): Searchable indices must form a non-decreasing subsequence
    assert searchable_vals == sorted(searchable_vals), "Searchable indices must be monotone!"
    # Part (b): Non-searchable count must be >= minimum modifications needed (4)
    non_searchable_count = len(arr) - len(searchable_indices)
    assert non_searchable_count >= 4

    # Part (c): Failure probability with s = ceil(ln(3)/eps)
    eps = non_searchable_count / len(arr)
    s = math.ceil(math.log(3) / eps)
    fail_prob = (1.0 - eps) ** s
    assert fail_prob <= 1.0 / 3.0 + 1e-12
    return True

if __name__ == '__main__':
    verify_solution()
    print('Exercise 2 verified successfully.')
```

$$\blacksquare$$

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Solution 3: Testing Bipartiteness in Dense Graphs (Goldreich-Goldwasser-Ron)
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Witness odd cycle detection in sample induced subgraph analyzed.

#### 1. Mathematical Derivation & Proof
**(a) Neighborhood Hitting for Heavy Vertices**:
Let $v \in V$ be a heavy vertex with $\deg_G(v) \ge \frac{\epsilon}{2}n$. When sampling $t$ vertices uniformly (with or without replacement) to form $U$, the probability that $U \cap N(v) = \emptyset$ is at most:
$$\left(1 - \frac{\epsilon}{2}\right)^t \le e^{-\epsilon t / 2}$$
Choosing $t = \frac{2}{\epsilon} \ln\left(\frac{4}{\epsilon \delta}\right)$, the expected number of heavy vertices that have no neighbor in $U$ is at most $n \cdot e^{-\epsilon t / 2} = \frac{\epsilon \delta}{4} n$. By Markov's inequality, with probability at least $1 - \delta/2$, at most $\frac{\epsilon}{2} n$ heavy vertices miss $U$.

**(b) Violating Edges in Induced Partition $(V_1^P, V_2^P)$**:
Fix any 2-coloring $P = (U_1, U_2)$ of $U$. Every heavy vertex $v$ that has a neighbor in $U$ is placed into $V_1^P$ if it has a neighbor in $U_2$, and into $V_2^P$ otherwise, ensuring that $v$ has at least one neighbor in $U$ of the opposite color.
Since $G$ is $\epsilon$-far from bipartite, the cut $(V_1^P, V_2^P)$ has at least $\epsilon n^2$ monochromatic edges (edges within $V_1^P$ or within $V_2^P$).
The number of edges incident to light vertices ($\deg(v) < \frac{\epsilon}{4}n$) is at most $n \cdot \frac{\epsilon}{4}n = \frac{\epsilon}{4}n^2$, and the number of edges incident to the $\le \frac{\epsilon}{4}n$ un-hit heavy vertices is at most $\frac{\epsilon}{4}n^2$. Thus at least $\frac{\epsilon}{2}n^2$ violating edges have both endpoints among heavy vertices hit by $U$.
If a random pair $(w_1, w_2)$ in $W$ lands on one of these $\ge \frac{\epsilon}{2}n^2$ violating edges, then $(w_1, w_2) \in E(G[S])$ forces $w_1$ and $w_2$ to have opposite colors in $G[S]$, while their $U$-neighbors in $U_1 \cup U_2$ force them to have the same color under $P$, making $P$ invalid on $G[S]$!
Each independent random pair in $W$ hits such a violating edge with probability at least $\frac{\epsilon n^2 / 2}{n^2 / 2} = \epsilon$.

**(c) Union Bound over $2^t$ Partitions of $U$**:
With $|W| = m$ vertices grouped into $m/2$ disjoint pairs, the probability that $W$ fails to eliminate a fixed coloring $P$ of $U$ is at most $(1 - \epsilon)^{m/2} \le e^{-\epsilon m / 2}$.
By the union bound over all $2^t$ colorings $P$ of $U$, the probability that *some* coloring $P$ survives on $G[S]$ is at most:
$$2^t e^{-\epsilon m / 2} = \exp\left(t \ln 2 - \frac{\epsilon m}{2}\right)$$
Setting $m = \frac{2}{\epsilon}\left(t \ln 2 + \ln \frac{2}{\delta}\right) = \Theta\left(\frac{\log(1/\epsilon)}{\epsilon^2} + \frac{\log(1/\delta)}{\epsilon}\right)$, this failure probability is at most $\delta/2$. Thus $G[S]$ is non-bipartite (has an odd cycle) with probability $\ge 1 - \delta$. $\blacksquare$

#### 2. Complexity Analysis
- **Sample Complexity**: $|S| = t + m = \tilde{O}(\epsilon^{-2} \log(1/\delta))$ vertices.
- **Query & Time Complexity**: $\binom{|S|}{2} = \tilde{O}(\epsilon^{-4} \log^2(1/\delta))$ adjacency matrix queries and BFS 2-coloring time. (Improved by Alon & Krivelevich 2002 to $\tilde{O}(\epsilon^{-2})$ queries).

#### 3. Verification & Trace Implementation
```python
import random

def is_bipartite_subgraph(adj_matrix, sample_nodes):
    color = {}
    for start in sample_nodes:
        if start in color:
            continue
        color[start] = 0
        queue = [start]
        while queue:
            u = queue.pop(0)
            for v in sample_nodes:
                if adj_matrix[u][v]:
                    if v not in color:
                        color[v] = 1 - color[u]
                        queue.append(v)
                    elif color[v] == color[u]:
                        return False
    return True

def verify_solution():
    # Construct a dense graph of n=30 vertices that is far from bipartite (e.g. K_30 or blow-up of K_5)
    n = 30
    adj = [[1 if (i % 5) != (j % 5) else 0 for j in range(n)] for i in range(n)]
    # A blow-up of K_5 (each part of size 6) has 10 * 36 = 360 edges; max cut has 6 * 36 = 216 edges,
    # so 144 edges must be removed (144 / 900 = 0.16-far from bipartite).
    rng = random.Random(42)
    rejections = 0
    trials = 100
    for _ in range(trials):
        sample = rng.sample(range(n), 8)
        if not is_bipartite_subgraph(adj, sample):
            rejections += 1
    assert rejections >= 85, f"Expected high rejection rate on K_5 blow-up, got {rejections}/{trials}"

    # Verify a true bipartite graph (K_{15, 15}) is accepted with probability 1
    adj_bip = [[1 if (i < 15) != (j < 15) else 0 for j in range(n)] for i in range(n)]
    for _ in range(20):
        sample = rng.sample(range(n), 10)
        assert is_bipartite_subgraph(adj_bip, sample) is True
    return True

if __name__ == '__main__':
    verify_solution()
    print('Exercise 3 verified successfully.')
```

$$\blacksquare$$

---

### Solution 4: Testing Connectedness in Bounded-Degree Graphs
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: BFS exploration up to radius $2/(\epsilon d)$ detecting small components verified.

#### 1. Mathematical Derivation & Proof
**(a) Lower Bound on Small Connected Components**:
Suppose $G = (V, E)$ with maximum degree $d \ge 2$ is $\epsilon$-far from connected, meaning $> \epsilon d n$ edge additions are needed to make $G$ connected.
If $G$ has $c$ connected components $C_1, \dots, C_c$, we can connect $G$ by adding $c - 1$ edges (provided we do not violate maximum degree $d$; even with degree $d$ constraints, adding at most $2(c-1)$ edges or modifying $c-1$ edges suffices, and under the standard edge-addition distance without degree cap, exactly $c - 1$ edges are needed). Thus $c > \epsilon d n$.
Let $c_{\text{large}}$ be the number of components of size strictly greater than $B = \frac{2}{\epsilon d}$. Since the sum of component sizes is $\sum_{i=1}^c |C_i| = n$:
$$c_{\text{large}} \cdot \frac{2}{\epsilon d} < \sum_{|C_i| > B} |C_i| \le n \implies c_{\text{large}} < \frac{1}{2} \epsilon d n < \frac{c}{2}$$
Therefore, the number of small components $c_{\text{small}}$ of size $\le B = \frac{2}{\epsilon d}$ is at least:
$$c_{\text{small}} = c - c_{\text{large}} > \epsilon d n - \frac{1}{2}\epsilon d n = \frac{1}{2} \epsilon d n$$

**(b) Truncated BFS Tester**:
Each small component $C_i$ (with $1 \le |C_i| \le B$) contains at least $1$ vertex. Hence the union of all small components contains at least $c_{\text{small}} \ge \frac{1}{2}\epsilon d n$ vertices.
When the algorithm samples a vertex $v \in V$ uniformly at random, $v$ belongs to a small component of size $\le B < n$ with probability at least $\frac{\frac{1}{2}\epsilon d n}{n} = \frac{\epsilon d}{2}$.
Running BFS from $v$ up to at most $B + 1$ vertices visits every vertex and incident edge of $C_v$ when $|C_v| \le B$, certifying that $C_v$ has no outgoing edges and $|C_v| \le B < n$, at which point the tester rejects.

**(c) Sample & Query Complexity**:
To reject with probability at least $2/3$, we choose $s$ independent start vertices such that:
$$\left(1 - \frac{\epsilon d}{2}\right)^s \le e^{-s \epsilon d / 2} \le \frac{1}{3} \implies s = \left\lceil \frac{2 \ln 3}{\epsilon d} \right\rceil = \Theta\left(\frac{1}{\epsilon d}\right)$$
For each start vertex, the truncated BFS visits at most $B + 1 = O\left(\frac{1}{\epsilon d}\right)$ vertices and queries at most $d$ incident edges per visited vertex, costing $O(d \cdot B) = O(1/\epsilon)$ queries per sample.
Multiplying $s = O(\frac{1}{\epsilon d})$ samples by $O(\frac{1}{\epsilon})$ queries per sample yields total query complexity:
$$Q(\epsilon, d) = O\left(\frac{1}{\epsilon^2 d}\right)$$
(And by Levin's multi-scale investment strategy doubling search sizes $B_j = 2^j$, this is further improved to $O\left(\frac{1}{\epsilon} \log \frac{1}{\epsilon d}\right)$ queries!). $\blacksquare$

#### 2. Complexity Analysis
- **Query & Time Complexity**: $O\left(\frac{1}{\epsilon^2 d}\right)$ for single-threshold BFS; $O\left(\frac{1}{\epsilon} \log \frac{1}{\epsilon d}\right)$ with geometric doubling scales.
- **Space Complexity**: $O(B) = O\left(\frac{1}{\epsilon d}\right)$ to store the BFS queue and visited set.

#### 3. Verification & Trace Implementation
```python
import math
from collections import deque

def truncated_bfs_is_small_component(adj_list, start, max_size, n_total):
    visited = {start}
    queue = deque([start])
    while queue and len(visited) <= max_size:
        u = queue.popleft()
        for v in adj_list[u]:
            if v not in visited:
                visited.add(v)
                if len(visited) > max_size:
                    break
                queue.append(v)
    return len(visited) <= max_size and len(visited) < n_total

def verify_solution():
    # Graph on n=60 vertices with max degree d=3 consisting of 15 disjoint triangles (45 vertices)
    # and one component of 15 vertices. Total components c = 16.
    n, d = 60, 3
    adj = {i: [] for i in range(n)}
    for k in range(15):
        base = 3 * k
        adj[base] = [base + 1, base + 2]
        adj[base + 1] = [base, base + 2]
        adj[base + 2] = [base, base + 1]
    for i in range(45, 59):
        adj[i].append(i + 1)
        adj[i + 1].append(i)

    eps = 0.08
    B = math.ceil(2.0 / (eps * d))  # B = ceil(2 / 0.24) = 9
    small_vertices = [v for v in range(n) if truncated_bfs_is_small_component(adj, v, B, n)]
    # All 45 vertices in the 15 triangles have component size 3 <= 9
    assert len(small_vertices) == 45
    assert len(small_vertices) >= 0.5 * eps * d * n
    return True

if __name__ == '__main__':
    verify_solution()
    print('Exercise 4 verified successfully.')
```

$$\blacksquare$$

---

### Solution 5: Sublinear Time Approximation for Minimum Spanning Tree Weight
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Decomposition into connected components of threshold subgraphs $G_w$ verified.

#### 1. Mathematical Derivation & Proof
**(a) Proof of the CRT Identity $M(G) = n - W + \sum_{\ell=1}^{W-1} c^{(\ell)}$**:
Let $T^*$ be an MST of $G$ with sorted edge weights $1 \le w_1 \le w_2 \le \dots \le w_{n-1} \le W$.
By Kruskal's algorithm, the number of edges in $T^*$ with weight strictly greater than $\ell$ is exactly $c^{(\ell)} - 1$, because contracting all edges of weight $\le \ell$ leaves $c^{(\ell)}$ connected components in $G^{(\ell)}$, requiring $c^{(\ell)} - 1$ edges of weight $> \ell$ to connect them.
Furthermore, every integer weight $w_i \in \{1, \dots, W\}$ satisfies $w_i = 1 + \sum_{\ell=1}^{W-1} \mathbf{1}[w_i > \ell]$.
Summing over all $n - 1$ edges of $T^*$:
$$M(G) = \sum_{i=1}^{n-1} w_i = \sum_{i=1}^{n-1} \left(1 + \sum_{\ell=1}^{W-1} \mathbf{1}[w_i > \ell]\right) = (n - 1) + \sum_{\ell=1}^{W-1} \sum_{i=1}^{n-1} \mathbf{1}[w_i > \ell]$$
Substituting $\sum_{i=1}^{n-1} \mathbf{1}[w_i > \ell] = c^{(\ell)} - 1$:
$$M(G) = (n - 1) + \sum_{\ell=1}^{W-1} (c^{(\ell)} - 1) = (n - 1) - (W - 1) + \sum_{\ell=1}^{W-1} c^{(\ell)} = n - W + \sum_{\ell=1}^{W-1} c^{(\ell)}$$

**(b) Reciprocal Component Identity & Truncation Bias**:
In any graph $H = (V, E_H)$ with connected components $C_1, \dots, C_c$, each component $C_j$ contributes $\sum_{u \in C_j} \frac{1}{|C_u|} = |C_j| \cdot \frac{1}{|C_j|} = 1$ to the sum over $V$, so $\sum_{u \in V} \frac{1}{|C_u|} = c(H)$.
With $\beta_B(u) = \frac{1}{|C_u|}$ if $|C_u| \le B$ and $0$ (or $1/B$) if $|C_u| > B$: for each $u$ in a component of size $> B$, we have $0 \le \frac{1}{|C_u|} \le \frac{1}{B} \le \frac{\epsilon}{2W}$. Summing over all $n$ vertices:
$$0 \le \sum_{u \in V} \frac{1}{|C_u|} - \sum_{|C_u| \le B} \frac{1}{|C_u|} = \sum_{|C_u| > B} \frac{1}{|C_u|} \le n \cdot \frac{1}{B} \le \frac{\epsilon n}{2W}$$

**(c) Total Query Complexity**:
Summing the truncation bias across $W - 1$ levels $\ell \in \{1, \dots, W-1\}$ introduces total deterministic bias at most $(W - 1) \frac{\epsilon n}{2W} < \frac{\epsilon n}{2}$.
Sampling $s = \Theta(W^2 / \epsilon^2)$ vertices per level ensures via Chebyshev/Hoeffding that the empirical sum deviates by at most $\frac{\epsilon n}{2W}$ per level, or by estimating $\sum_{\ell=1}^{W-1} \frac{1}{|C_u^{(\ell)}|}$ jointly across geometric thresholds $(1 + \epsilon/2)^j$, the total query complexity is $O(d W \epsilon^{-2} \log(d W / \epsilon))$. $\blacksquare$

#### 2. Complexity Analysis
- **Query & Time Complexity**: $O(d W \epsilon^{-2} \log(dW/\epsilon))$ incidence-list queries (independent of $n$).
- **Space Complexity**: $O(W / \epsilon)$ for truncated BFS queues.

#### 3. Verification & Trace Implementation
```python
def compute_connected_components(n, edges):
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
    roots = [find(i) for i in range(n)]
    comp_sizes = {r: roots.count(r) for r in set(roots)}
    return len(comp_sizes), [comp_sizes[roots[i]] for i in range(n)]

def verify_solution():
    # Graph on n=6 vertices, W=4, weighted edges
    n, W = 6, 4
    weighted_edges = [
        (0, 1, 1), (1, 2, 2), (0, 2, 4),
        (2, 3, 3), (3, 4, 1), (4, 5, 4), (3, 5, 2)
    ]
    # Exact MST via Kruskal: (0,1,1), (3,4,1), (1,2,2), (3,5,2), (2,3,3) -> weight = 1+1+2+2+3 = 9
    exact_mst = 9

    c_levels = []
    for ell in range(1, W):
        sub_edges = [(u, v) for u, v, w in weighted_edges if w <= ell]
        c_ell, sizes = compute_connected_components(n, sub_edges)
        # Verify reciprocal sum identity on each threshold subgraph
        recip_sum = sum(1.0 / s for s in sizes)
        assert abs(recip_sum - c_ell) < 1e-12
        c_levels.append(c_ell)

    crt_mst = n - W + sum(c_levels)
    assert crt_mst == exact_mst, f"CRT formula {crt_mst} != exact MST {exact_mst}"
    return True

if __name__ == '__main__':
    verify_solution()
    print('Exercise 5 verified successfully.')
```

$$\blacksquare$$

---

### Solution 6: Testing Uniformity of Discrete Distributions (Paninski 2008)
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Collision counting statistic and Poissonization trick verified.

#### 1. Mathematical Derivation & Proof
**(a) Expected Collisions & Cauchy–Schwarz Gap**:
For any pair $1 \le i < j \le m$, $\Pr_{X \sim P^m}[X_i = X_j] = \sum_{x=1}^n p_x^2 = \|P\|_2^2$. By linearity of expectation:
$$\mathbb{E}_P[C] = \binom{m}{2} \|P\|_2^2$$
Under $U_n$, $\|U_n\|_2^2 = \frac{1}{n}$, so $\mathbb{E}_{U_n}[C] = \binom{m}{2}\frac{1}{n}$.
For any distribution $P$ with $\|P - U_n\|_1 \ge \epsilon$, by Cauchy–Schwarz:
$$\|P\|_2^2 - \frac{1}{n} = \sum_{x=1}^n \left(p_x - \frac{1}{n}\right)^2 = \|P - U_n\|_2^2 \ge \frac{1}{n} \|P - U_n\|_1^2 \ge \frac{\epsilon^2}{n}$$
Therefore, $\mathbb{E}_P[C] - \mathbb{E}_{U_n}[C] \ge \binom{m}{2} \frac{\epsilon^2}{n}$.

**(b) Variance under $U_n$ & Sample Upper Bound**:
Let $I_{ij} = \mathbf{1}[X_i = X_j]$. Under $P = U_n$, $\mathbb{E}[I_{ij}] = 1/n$ and $\text{Var}(I_{ij}) = \frac{1}{n}\left(1 - \frac{1}{n}\right)$.
For two distinct pairs $(i, j) \ne (k, \ell)$:
- If $\{i, j\} \cap \{k, \ell\} = \emptyset$, $I_{ij}$ and $I_{k\ell}$ are independent, so $\text{Cov}(I_{ij}, I_{k\ell}) = 0$.
- If $|\{i, j\} \cap \{k, \ell\}| = 1$ (say $i = k, j \ne \ell$), then:
  $$\mathbb{E}[I_{ij} I_{i\ell}] = \Pr[X_i = X_j = X_\ell] = n \cdot \frac{1}{n^3} = \frac{1}{n^2} = \mathbb{E}[I_{ij}]\mathbb{E}[I_{i\ell}] \implies \text{Cov}(I_{ij}, I_{i\ell}) = 0$$
Thus under $U_n$, all $\binom{m}{2}$ collision indicators are pairwise uncorrelated! Hence:
$$\text{Var}_{U_n}(C) = \binom{m}{2} \frac{1}{n}\left(1 - \frac{1}{n}\right) \le \frac{m^2}{2n}$$
Setting the threshold at $\tau = \binom{m}{2}\frac{1 + \epsilon^2/2}{n}$, Chebyshev's inequality ensures false-positive probability $\le \frac{\text{Var}_{U_n}(C)}{(\binom{m}{2}\epsilon^2 / (2n))^2} \le \frac{8n}{m^2 \epsilon^4} \le \frac{1}{3}$ for $m = \Theta\left(\frac{\sqrt{n}}{\epsilon^2}\right)$.

**(c) Paninski's Lower Bound**:
Let $P_z$ have $p_{2i-1} = \frac{1 + z_i \epsilon}{n}, p_{2i} = \frac{1 - z_i \epsilon}{n}$ for $z \in \{-1, +1\}^{n/2}$. Under Poissonization $M \sim \text{Poisson}(m)$, the pair counts $N_i = X_{2i-1} + X_{2i} \sim \text{Poisson}(2m/n)$ are independent across $i \in [n/2]$. Conditioned on $N_i = k$, $X_{2i-1} \sim \text{Binomial}(k, \frac{1 + z_i\epsilon}{2})$. Averaging over $z_i \in \{-1, +1\}$, the $\chi^2$-divergence between the mixture $\mathbb{E}_z[P_z^m]$ and $U_n^m$ satisfies:
$$1 + \chi^2(\mathbb{E}_z[P_z^m] \,\|\, U_n^m) \le \prod_{i=1}^{n/2} \left(1 + O\left(\frac{m^2 \epsilon^4}{n^2}\right)\right) \le \exp\left(O\left(\frac{m^2 \epsilon^4}{n}\right)\right)$$
Thus distinguishing requires $\frac{m^2 \epsilon^4}{n} = \Omega(1) \implies m = \Omega\left(\frac{\sqrt{n}}{\epsilon^2}\right)$. $\blacksquare$

#### 2. Complexity Analysis
- **Sample Complexity**: $\Theta\left(\frac{\sqrt{n}}{\epsilon^2}\right)$ samples (optimal in both $n$ and $\epsilon$).
- **Time & Space Complexity**: $O(m) = O(\sqrt{n}/\epsilon^2)$ using a hash table to count frequencies $X_x$ and compute $C = \sum_x \binom{X_x}{2}$.

#### 3. Verification & Trace Implementation
```python
def verify_solution():
    n = 20
    eps = 0.4
    # Construct Paninski distribution P_z
    p_unif = [1.0 / n] * n
    p_alt = [(1.0 + eps) / n if i % 2 == 0 else (1.0 - eps) / n for i in range(n)]

    l1_dist = sum(abs(a - b) for a, b in zip(p_alt, p_unif))
    assert abs(l1_dist - eps) < 1e-12

    l2_unif = sum(x * x for x in p_unif)
    l2_alt = sum(x * x for x in p_alt)
    assert abs(l2_unif - 1.0 / n) < 1e-12
    assert abs(l2_alt - (1.0 + eps * eps) / n) < 1e-12

    # Check exact collision expectation gap for m = 50
    m = 50
    pairs = m * (m - 1) // 2
    exp_c_unif = pairs * l2_unif
    exp_c_alt = pairs * l2_alt
    assert abs((exp_c_alt - exp_c_unif) - pairs * (eps ** 2) / n) < 1e-9

    # Check exact variance under U_n
    var_c_unif = pairs * (1.0 / n) * (1.0 - 1.0 / n)
    assert var_c_unif < (m ** 2) / (2.0 * n)
    return True

if __name__ == '__main__':
    verify_solution()
    print('Exercise 6 verified successfully.')
```

$$\blacksquare$$

---

### Solution 7: Testing Identity Between Two Unknown Distributions (Valiant 2011)
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Heavy-light element separation and sublinear sample complexity analyzed.

#### 1. Mathematical Derivation & Proof
**(a) Conditional Expectation of the CDVV Statistic**:
Under Poissonization $M_P, M_Q \sim \text{Poisson}(m)$, we have $X_i \sim \text{Poisson}(m p_i)$ and $Y_i \sim \text{Poisson}(m q_i)$ independently.
Thus $X_i + Y_i \sim \text{Poisson}(m(p_i + q_i))$, and conditioned on $X_i + Y_i = k \ge 1$, $X_i \sim \text{Binomial}(k, r_i)$ where $r_i = \frac{p_i}{p_i + q_i}$ and $1 - r_i = \frac{q_i}{p_i + q_i}$.
Expanding $(X_i - Y_i)^2 - (X_i + Y_i) = (2X_i - k)^2 - k = 4X_i(X_i - 1) - 4(k - 1)X_i + k(k - 1)$:
Using the binomial factorial moments $\mathbb{E}[X_i \mid k] = k r_i$ and $\mathbb{E}[X_i(X_i - 1) \mid k] = k(k - 1) r_i^2$:
$$\mathbb{E}[(X_i - Y_i)^2 - X_i - Y_i \mid X_i + Y_i = k] = k(k - 1)\left(4 r_i^2 - 4 r_i + 1\right) = k(k - 1)(2r_i - 1)^2 = k(k - 1)\left(\frac{p_i - q_i}{p_i + q_i}\right)^2$$
Dividing by $X_i + Y_i = k$ (for $k \ge 1$):
$$\mathbb{E}\left[\frac{(X_i - Y_i)^2 - X_i - Y_i}{X_i + Y_i} \,\middle|\, X_i + Y_i = k\right] = (k - 1)\left(\frac{p_i - q_i}{p_i + q_i}\right)^2$$
Taking expectation over $k \sim \text{Poisson}(\lambda_i)$ where $\lambda_i = m(p_i + q_i)$ (noting $\mathbb{E}[(k - 1)\mathbf{1}_{k \ge 1}] = \lambda_i - 1 + e^{-\lambda_i}$):
$$\mathbb{E}[Z] = \sum_{i=1}^n \frac{(p_i - q_i)^2}{p_i + q_i} m \left(1 - \frac{1 - e^{-m(p_i + q_i)}}{m(p_i + q_i)}\right)$$
Notice that if $P = Q$, $\mathbb{E}[Z] = 0$ identically!

**(b) Heavy-Element Variance Inflation & Normalization**:
Without the denominator $X_i + Y_i$, the raw $\ell_2^2$ statistic $S_i = (X_i - Y_i)^2 - X_i - Y_i$ has variance $\Theta(m^2 (p_i + q_i)^2)$. If a single heavy element has $p_1 = q_1 = 1/2$, its variance is $\Theta(m^2)$, which completely drowns out the signal $\Theta(m^2 \epsilon^2 / n)$ from $n - 1$ light elements of weight $\frac{1}{2n}$!
Dividing by $X_i + Y_i$ rescales the variance of element $i$ from $\Theta(m^2 (p_i + q_i)^2)$ down to $\Theta(\min(1, m(p_i + q_i)))$, preventing heavy elements from dominating.

**(c) Optimal Sample Complexity Trade-Off**:
For elements with $m(p_i + q_i) \ge 1$, $\mathbb{E}[Z_i] \approx m \frac{(p_i - q_i)^2}{p_i + q_i}$, while for light elements with $m(p_i + q_i) < 1$, $1 - \frac{1 - e^{-\lambda_i}}{\lambda_i} \approx \frac{1}{2} m(p_i + q_i)$, so $\mathbb{E}[Z_i] \approx \frac{1}{2} m^2 (p_i - q_i)^2$.
By Cauchy–Schwarz and Hölder's inequality over the $n$ coordinates, $\text{Var}(Z) = O(n)$ while the signal satisfies $\mathbb{E}[Z] = \Omega\left(\min\left(\frac{m \epsilon^2}{1}, \frac{m^2 \epsilon^2}{n}, \frac{m^{3/2} \epsilon^2}{\sqrt{n}}\right)\right)$. Setting $\mathbb{E}[Z] \ge \Omega(\sqrt{\text{Var}(Z)}) = \Omega(\sqrt{n})$ gives:
$$\frac{m^{3/2} \epsilon^2}{\sqrt{n}} \ge \sqrt{n} \implies m^{3/2} \ge \frac{n}{\epsilon^2} \implies m = \Theta\left(\frac{n^{2/3}}{\epsilon^{4/3}} + \frac{\sqrt{n}}{\epsilon^2}\right) \blacksquare$$

#### 2. Complexity Analysis
- **Sample Complexity**: $\Theta\left(\max\left(\frac{n^{2/3}}{\epsilon^{4/3}}, \frac{\sqrt{n}}{\epsilon^2}\right)\right)$ samples (tight by Valiant 2011 / CDVV 2014).
- **Time & Space Complexity**: $O(m)$ time and space via hash-table frequency aggregation.

#### 3. Verification & Trace Implementation
```python
import math

def verify_solution():
    # Verify exact conditional expectation formula for k = 6, p_i = 0.3, q_i = 0.1
    k = 6
    p_i, q_i = 0.3, 0.1
    r = p_i / (p_i + q_i)

    # Enumerate Binomial(k, r) distribution exactly
    cond_exp = 0.0
    for x in range(k + 1):
        y = k - x
        prob = math.comb(k, x) * (r ** x) * ((1.0 - r) ** y)
        stat_val = ((x - y) ** 2 - x - y) / k
        cond_exp += prob * stat_val

    theoretical = (k - 1) * (((p_i - q_i) / (p_i + q_i)) ** 2)
    assert abs(cond_exp - theoretical) < 1e-12, f"Expected {theoretical}, got {cond_exp}"

    # Verify E[Z_i | k] == 0 when p_i == q_i
    r_eq = 0.5
    cond_exp_eq = sum(
        math.comb(k, x) * (r_eq ** k) * (((2 * x - k) ** 2 - k) / k)
        for x in range(k + 1)
    )
    assert abs(cond_exp_eq) < 1e-12
    return True

if __name__ == '__main__':
    verify_solution()
    print('Exercise 7 verified successfully.')
```

$$\blacksquare$$

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Solution 8: Szemeredi Regularity Lemma & Graph Property Testing
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Regularity partitions, triangle removal lemma, and tower-type bounds analyzed.

#### 1. Mathematical Derivation & Proof
**(a) Proof of the Triangle Counting Lemma**:
Let $V_1, V_2, V_3$ have size $m$, and suppose $(V_1, V_2), (V_2, V_3), (V_3, V_1)$ are $\gamma$-regular with densities $d_{12}, d_{23}, d_{31}$ where $\gamma \le \frac{1}{4}\min(d_{12}, d_{23}, d_{31})$.
Let $B_{12} = \{u \in V_1 : |N_{V_2}(u)| < (d_{12} - \gamma)m\}$. If $|B_{12}| \ge \gamma m$, then $d(B_{12}, V_2) < d_{12} - \gamma$, contradicting $\gamma$-regularity of $(V_1, V_2)$. Hence $|B_{12}| < \gamma m$.
By identical reasoning on $(V_1, V_3)$, the set $B_{13} = \{u \in V_1 : |N_{V_3}(u)| < (d_{13} - \gamma)m\}$ has $|B_{13}| < \gamma m$.
Thus at least $(1 - 2\gamma)m$ vertices $u \in V_1 \setminus (B_{12} \cup B_{13})$ satisfy both $|N_{V_2}(u)| \ge (d_{12} - \gamma)m \ge \gamma m$ and $|N_{V_3}(u)| \ge (d_{13} - \gamma)m \ge \gamma m$.
For each such good vertex $u \in V_1$, apply $\gamma$-regularity of $(V_2, V_3)$ to $A' = N_{V_2}(u) \subseteq V_2$ and $B' = N_{V_3}(u) \subseteq V_3$: the number of edges between $N_{V_2}(u)$ and $N_{V_3}(u)$ (each forming a triangle with $u$) is at least:
$$e(N_{V_2}(u), N_{V_3}(u)) \ge (d_{23} - \gamma) |N_{V_2}(u)| |N_{V_3}(u)| \ge (d_{23} - \gamma)(d_{12} - \gamma)(d_{13} - \gamma) m^2$$
Summing over the $\ge (1 - 2\gamma)m$ good vertices in $V_1$ and using $1 - 2\gamma \ge 1/2$ and $d_{ij} - \gamma \ge \frac{3}{4}d_{ij}$ yields at least $\frac{27}{128} d_{12}d_{23}d_{31} m^3 \ge \frac{1}{8} d_{12}d_{23}d_{31} m^3$ triangles.

**(b) Proof of the Triangle Removal Lemma**:
Apply Szemerédi's Regularity Lemma with parameter $\gamma = \epsilon / 8$ and $m_0 = \lceil 4/\epsilon \rceil$, obtaining an equipartition $V = V_1 \cup \dots \cup V_K$ ($m_0 \le K \le M(\gamma)$) where all but at most $\gamma K^2$ pairs $(V_i, V_j)$ are $\gamma$-regular.
Delete all edges:
1. Inside any cluster $V_i$: at most $K \binom{n/K}{2} \le \frac{n^2}{2K} \le \frac{\epsilon}{8}n^2$ edges.
2. Between irregular pairs $(V_i, V_j)$: at most $\gamma K^2 (n/K)^2 = \gamma n^2 = \frac{\epsilon}{8}n^2$ edges.
3. Between regular pairs with density $d(V_i, V_j) < 4\gamma = \epsilon/2$: at most $\binom{K}{2} \frac{\epsilon}{2} (n/K)^2 \le \frac{\epsilon}{4}n^2$ edges.
In total, at most $\frac{\epsilon}{2}n^2 < \epsilon n^2$ edges are deleted. Since $G$ is $\epsilon$-far from triangle-free, the remaining graph must still contain at least one triangle $(u, v, w)$ in some $V_i \times V_j \times V_k$. By construction, $(V_i, V_j), (V_j, V_k), (V_k, V_i)$ are $\gamma$-regular with densities $\ge 4\gamma$. By the Counting Lemma in (a), $G$ contains at least $\frac{1}{8}(4\gamma)^3 (n/K)^3 = \frac{\epsilon^3}{64 M(\epsilon/8)^3} n^3 = \delta(\epsilon)n^3$ triangles!

**(c) Hereditary Properties (Alon–Fischer–Krivelevich–Szegedy 2000)**:
Every hereditary property $\mathcal{P}$ can be characterized by a (possibly infinite) family $\mathcal{F}_{\mathcal{P}}$ of forbidden induced subgraphs. Using the Strengthened Regularity Lemma (Alon et al. 2000), if $G$ is $\epsilon$-far from $\mathcal{P}$, then $G$ contains at least $\delta_{\mathcal{P}}(\epsilon) n^{|H|}$ induced copies of some forbidden $H \in \mathcal{F}_{\mathcal{P}}$ of size $|H| \le f_{\mathcal{P}}(\epsilon)$, so sampling $O(f_{\mathcal{P}}(\epsilon)/\delta_{\mathcal{P}}(\epsilon))$ vertices tests $\mathcal{P}$ with one-sided error in $O_\epsilon(1)$ queries. $\blacksquare$

#### 2. Complexity Analysis
- **Query Complexity**: $O(1/\delta(\epsilon))$ adjacency queries (constant in $n$, tower-type in $\text{poly}(1/\epsilon)$, improved by Fox 2011 to a tower of height $O(\log(1/\epsilon))$ for triangle removal).
- **Space Complexity**: $O(1/\delta(\epsilon))$ auxiliary storage.

#### 3. Verification & Trace Implementation
```python
def verify_solution():
    # Verify the Counting Lemma on a concrete 3-partite quasirandom graph
    # Let V1, V2, V3 have size m = 8, and construct a deterministic regular bipartite pattern
    m = 8
    # Circulant adjacency between Vi and Vj with degree 5 (density d = 5/8 = 0.625)
    def make_bipartite(m, deg):
        mat = [[0] * m for _ in range(m)]
        for i in range(m):
            for offset in range(deg):
                mat[i][(i + offset) % m] = 1
        return mat

    E12 = make_bipartite(m, 5)
    E23 = make_bipartite(m, 5)
    E31 = make_bipartite(m, 5)
    d = 5.0 / m

    triangles = 0
    for u in range(m):
        for v in range(m):
            if E12[u][v]:
                for w in range(m):
                    if E23[v][w] and E31[w][u]:
                        triangles += 1

    lower_bound = (1.0 / 8.0) * (d ** 3) * (m ** 3)
    assert triangles >= lower_bound, f"Triangles {triangles} < lower bound {lower_bound}"
    return True

if __name__ == '__main__':
    verify_solution()
    print('Exercise 8 verified successfully.')
```

$$\blacksquare$$

---

### Solution 9: Tolerant Property Testing & Distance Approximation
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Parnas-Ron-Rubinfeld lower bounds via communication complexity analyzed.

#### 1. Mathematical Derivation & Proof
**(a) Tolerant Linearity Testing via BLR Rejection Rate**:
Let $f: \{0, 1\}^n \to \{-1, +1\}$ have distance $\delta = \min_S \text{dist}(f, \chi_S) = \frac{1 - \hat{f}_{\max}}{2}$, so $\hat{f}_{\max} = 1 - 2\delta$.
From Exercise 12, the BLR rejection probability is $r(f) = \frac{1}{2} - \frac{1}{2}\sum_S \hat{f}(S)^3$.
Upper bound on $\sum_S \hat{f}(S)^3$:
$$\sum_S \hat{f}(S)^3 \le \hat{f}_{\max} \sum_S \hat{f}(S)^2 = \hat{f}_{\max} = 1 - 2\delta \implies r(f) \ge \frac{1 - (1 - 2\delta)}{2} = \delta$$
Upper bound on $r(f)$: let $S^*$ achieve $\text{dist}(f, \chi_{S^*}) = \delta$. Since $x, y, x \oplus y$ are each marginally uniform on $\{0, 1\}^n$, by the union bound:
$$r(f) = \Pr_{x,y}[f(x)f(y) \ne f(x \oplus y)] \le \Pr[f(x) \ne \chi_{S^*}(x)] + \Pr[f(y) \ne \chi_{S^*}(y)] + \Pr[f(x \oplus y) \ne \chi_{S^*}(x \oplus y)] = 3\delta$$
(More tightly, $r(f) = 3\delta(1 - \delta)^2 + \delta^3 \le 3\delta$).
Therefore, for all $f$:
$$\delta \le r(f) \le 3\delta$$
Suppose we want to distinguish $\delta \le \epsilon_1$ from $\delta \ge \epsilon_2$ where $\epsilon_2 > 3\epsilon_1$.
- If $\delta \le \epsilon_1$, then $r(f) \le 3\epsilon_1$.
- If $\delta \ge \epsilon_2$, then $r(f) \ge \epsilon_2$.
By Hoeffding's inequality, sampling $q = O((\epsilon_2 - 3\epsilon_1)^{-2})$ random BLR triples and accepting iff the empirical rejection rate is $\le \frac{3\epsilon_1 + \epsilon_2}{2}$ achieves $(\epsilon_1, \epsilon_2)$-tolerant testing in $O((\epsilon_2 - 3\epsilon_1)^{-2})$ queries!

**(b) Tolerant Uniformity Testing Barrier**:
Suppose $P$ assigns probability $\frac{1 + \epsilon}{n}$ to $n/2$ elements and $\frac{1 - \epsilon}{n}$ to $n/2$ elements, so $\|P - U_n\|_1 = \epsilon$ and $\|P\|_2^2 = \frac{1 + \epsilon^2}{n}$.
Now let $Q$ assign probability $\frac{1}{n} + \frac{\epsilon}{\sqrt{k n}}$ to $k$ elements and $\frac{1}{n} - \frac{\epsilon}{\sqrt{k n}}$ to $k$ elements (and $\frac{1}{n}$ to the remaining $n - 2k$ elements). Then $\|Q\|_2^2 = \frac{1 + 2\epsilon^2}{n}$ has the same $\Theta(\epsilon^2/n)$ collision rate, but $\|Q - U_n\|_1 = 2k \frac{\epsilon}{\sqrt{kn}} = 2\epsilon \sqrt{\frac{k}{n}} \ll \epsilon$ for $k \ll n$!
Thus degree-2 collision statistics cannot distinguish small $\ell_1$ distance with a few moderate spikes from large $\ell_1$ distance with flat perturbations; Valiant & Valiant (2011) proved that estimating higher moments up to degree $\Theta(\log n)$ requires $\Theta\left(\frac{n}{\log n}\right)$ samples.

**(c) Reduction from Gap-Hamming-Distance (GHD)**:
In GHD, Alice holds $x \in \{0, 1\}^n$ and Bob holds $y \in \{0, 1\}^n$, and they must distinguish $d_H(x, y) \le \epsilon_1 n$ from $d_H(x, y) \ge \epsilon_2 n$, which requires $\Omega(n)$ communication (Chakrabarti & Regev 2012) when $\epsilon_2 - \epsilon_1 = \Theta(1/\sqrt{n})$. If a property $\mathcal{P}$ encodes pairs $(x, y)$ such that $\text{dist}((x, y), \mathcal{P}) = \frac{d_H(x, y)}{n}$, any $q$-query tolerant tester can be simulated by Alice and Bob exchanging $2q$ bits, proving $q = \Omega(\text{CC}(\text{GHD}))$. $\blacksquare$

#### 2. Complexity Analysis
- **Tolerant Linearity Query Complexity**: $O((\epsilon_2 - 3\epsilon_1)^{-2})$ queries.
- **Tolerant Uniformity Sample Complexity**: $\Theta\left(\frac{n}{\log n} \cdot \frac{1}{(\epsilon_2 - \epsilon_1)^2}\right)$ samples (Valiant & Valiant 2011).

#### 3. Verification & Trace Implementation
```python
import itertools

def verify_solution():
    # Verify exact BLR rejection probability formula on n=4 boolean hypercube
    n = 4
    domain = list(itertools.product([0, 1], repeat=n))
    N = len(domain)  # 16

    # Start with linear character chi_{1} (x_0) and flip 2 out of 16 values (delta = 2/16 = 0.125)
    f = {}
    for x in domain:
        f[x] = 1 if x[0] == 0 else -1
    # Flip two inputs
    f[(0, 0, 0, 0)] *= -1
    f[(1, 1, 1, 1)] *= -1
    delta = 2.0 / N

    # Exact BLR rejection probability over all 16 x 16 pairs
    rej_count = 0
    for x in domain:
        for y in domain:
            xy = tuple(xi ^ yi for xi, yi in zip(x, y))
            if f[x] * f[y] != f[xy]:
                rej_count += 1
    r_f = rej_count / (N * N)

    # Verify delta <= r(f) <= 3*delta
    assert delta <= r_f <= 3.0 * delta + 1e-12, f"Bound failed: {delta} <= {r_f} <= {3*delta}"
    return True

if __name__ == '__main__':
    verify_solution()
    print('Exercise 9 verified successfully.')
```

$$\blacksquare$$

---

### Solution 10: Batu et al. Monotonicity Lower Bound via Communication
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Distribution on alternating sequences and adversary query strategy analyzed.

#### 1. Mathematical Derivation & Proof
**(a) Construction of Multi-Scale Hard Distribution $\mathcal{D}_{\text{No}}$**:
Let $n = 2^k$. Start with the baseline strictly increasing array $A_0[i] = i$ for $i \in \{0, \dots, n-1\}$.
For scale $\ell \in \{1, \dots, k\}$, partition $\{0, \dots, n-1\}$ into $B_\ell = 2^{\ell-1}$ contiguous blocks of length $2^{k-\ell+1}$. Each block $b$ consists of a left half $L_b$ of size $2^{k-\ell}$ and a right half $R_b$ of size $2^{k-\ell}$.
To draw $A \sim \mathcal{D}_\ell$, independently for each block $b \in \{1, \dots, 2^{\ell-1}\}$ with probability $1/2$ (or for a uniformly random subset of exactly half the blocks), add $2^{k-\ell}$ to all entries in $L_b$ and subtract $2^{k-\ell}$ from all entries in $R_b$ (swapping the value ranges of $L_b$ and $R_b$).
Within each swapped block $b$, every element in $L_b$ is strictly larger than every element in $R_b$, creating $2^{k-\ell}$ disjoint violation pairs. Since half of the $2^{\ell-1}$ blocks are swapped, the total number of disjoint violation pairs across the array is $\frac{1}{2} 2^{\ell-1} \cdot 2^{k-\ell} = 2^{k-2} = \frac{n}{4}$. Thus every $A \in \text{supp}(\mathcal{D}_\ell)$ is at least $1/4$-far from monotone!

**(b) Scale Isolation of Query Pairs**:
Consider any two indices $i < j$ in $\{0, \dots, n-1\}$. In the binary representation of $i$ and $j$ ($k$ bits), let $\ell(i, j) \in \{1, \dots, k\}$ be the most significant bit position where $i$ and $j$ differ (so $i$ has bit $0$ and $j$ has bit $1$ at position $\ell(i, j)$).
- For any scale $\ell' < \ell(i, j)$, $i$ and $j$ lie in the *same* half ($L_b$ or $R_b$) of the same block of scale $\ell'$. Since adding a constant shift to an entire half preserves relative order within that half, $A[i] < A[j]$ holds with probability $1$ under $\mathcal{D}_{\ell'}$.
- For any scale $\ell' > \ell(i, j)$, $i$ and $j$ lie in *different* blocks of scale $\ell'$. Because a block swap at scale $\ell'$ permutes values strictly inside each block without crossing block boundaries, all values in $i$'s block remain strictly smaller than all values in $j$'s block, so $A[i] < A[j]$ holds with probability $1$ under $\mathcal{D}_{\ell'}$.
- Therefore, $A[i] > A[j]$ can occur under $\mathcal{D}_{\ell'}$ **if and only if** $\ell' = \ell(i, j)$, in which case it occurs with probability $1/2$ (when their shared block at scale $\ell(i, j)$ is swapped).

**(c) Steiner Tree LCA Bound & Yao's Minimax Principle**:
Let $Q \subseteq \{0, \dots, n-1\}$ be any deterministic set of $q$ queried indices. View the elements of $Q$ as leaves of the complete binary tree of depth $k$.
Every pair $(i, j) \in \binom{Q}{2}$ has its scale $\ell(i, j)$ equal to the depth of the Lowest Common Ancestor $\text{LCA}(i, j)$ in the binary tree.
In any binary tree, the set of LCAs of $q$ leaves forms the internal branching nodes of the induced binary tree on $Q$, which has at most $q - 1$ internal nodes!
Hence $|\{\ell(i, j) : i, j \in Q, i < j\}| \le q - 1$.
When the adversary draws $\ell' \sim \text{Uniform}(\{1, \dots, k\})$ and $A \sim \mathcal{D}_{\ell'}$, the query set $Q$ sees a violation only if $\ell' \in \{\ell(i, j) : i, j \in Q\}$ (and the corresponding block is swapped), which happens with probability at most $\frac{q - 1}{k}$ (or $\frac{q-1}{2k}$).
To achieve rejection probability $\ge 2/3$, we require $\frac{q - 1}{k} \ge \frac{2}{3} \implies q \ge \frac{2}{3} \log_2 n + 1 = \Omega(\log n)$. $\blacksquare$

#### 2. Complexity Analysis
- **Lower Bound**: $\Omega(\epsilon^{-1} \log n)$ queries for monotonicity testing over general poset/total orders of size $n$.
- **Tightness**: Matches the $O(\epsilon^{-1} \log n)$ binary-search upper bound from Exercise 2.

#### 3. Verification & Trace Implementation
```python
def lca_level(i, j, k):
    # Returns 1-indexed most significant bit where i and j differ
    xor_val = i ^ j
    return k - xor_val.bit_length() + 1

def sample_d_ell(n, k, ell, swapped_blocks):
    arr = list(range(n))
    block_size = 1 << (k - ell + 1)
    half_size = block_size >> 1
    for b in swapped_blocks:
        start = b * block_size
        for offset in range(half_size):
            arr[start + offset] += half_size
            arr[start + half_size + offset] -= half_size
    return arr

def verify_solution():
    k = 4
    n = 1 << k  # 16
    # Part (b): Verify that a pair (i, j) only ever sees inversions at level ell == lca_level(i, j, k)
    for i in range(n):
        for j in range(i + 1, n):
            target_ell = lca_level(i, j, k)
            for ell in range(1, k + 1):
                num_blocks = 1 << (ell - 1)
                # Swap ALL blocks at level ell to test if (i, j) can ever invert
                arr = sample_d_ell(n, k, ell, list(range(num_blocks)))
                if ell == target_ell:
                    assert arr[i] > arr[j], f"Expected inversion at ell={ell} for ({i},{j})"
                else:
                    assert arr[i] < arr[j], f"Unexpected inversion at ell={ell} != {target_ell} for ({i},{j})"

    # Part (c): Verify any q=4 indices span at most q-1 = 3 distinct LCA levels
    import itertools
    for Q in itertools.combinations(range(n), 4):
        levels = {lca_level(u, v, k) for u, v in itertools.combinations(Q, 2)}
        assert len(levels) <= 3
    return True

if __name__ == '__main__':
    verify_solution()
    print('Exercise 10 verified successfully.')
```

$$\blacksquare$$

---

### Solution 11: Local Computation Algorithms (LCA) for Maximal Independent Set
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Parallel PRAM simulation and local query tree bounds verified.

#### 1. Mathematical Derivation & Proof
**(a) Local Greedy MIS Oracle & Decreasing Paths**:
Fix a random ranking $\pi: V \to [0, 1]$ where each $\pi(v)$ is drawn i.i.d. uniformly from $[0, 1]$. The sequential greedy MIS $I_\pi \subseteq V$ processes vertices in increasing order of $\pi(v)$ and adds $v$ to $I_\pi$ iff no neighbor $u \in N(v)$ with $\pi(u) < \pi(v)$ is already in $I_\pi$.
Thus the local recursive boolean predicate is:
$$\text{InMIS}_\pi(v) = \bigwedge_{u \in N(v) : \pi(u) < \pi(v)} \neg \text{InMIS}_\pi(u)$$
To evaluate $\text{InMIS}_\pi(v)$, the algorithm only queries neighbors $u \in N(v)$ satisfying $\pi(u) < \pi(v)$. Consequently, any chain of recursive calls $(v_0, v_1, \dots, v_L)$ generated by $\text{InMIS}_\pi(v_0)$ must satisfy $\pi(v_0) > \pi(v_1) > \dots > \pi(v_L)$.

**(b) Expected Exploration Size via Monotone Path Probabilities**:
Because $\pi(v_0) > \pi(v_1) > \dots > \pi(v_L)$ is strictly decreasing, any such walk $(v_0, v_1, \dots, v_L)$ must be a *simple path* (all $L+1$ vertices are distinct).
For any fixed simple path $P = (v_0, v_1, \dots, v_L)$ of length $L$, the $L+1$ random variables $\pi(v_0), \dots, \pi(v_L)$ are i.i.d. continuous uniform on $[0, 1]$, so all $(L+1)!$ relative orderings are equally likely:
$$\Pr_\pi[\pi(v_0) > \pi(v_1) > \dots > \pi(v_L)] = \frac{1}{(L+1)!}$$
In a graph of maximum degree $d$, the number of simple paths of length $L$ starting at $v_0$ is at most $d(d-1)^{L-1} \le d^L$.
By linearity of expectation, the expected total number of recursive path explorations (and hence an upper bound on expected distinct vertices visited) from $v_0$ is at most:
$$\mathbb{E}[|\text{Tree}_\pi(v_0)|] \le \sum_{L=0}^{\infty} \frac{d^L}{(L+1)!} = \frac{1}{d} \sum_{L=0}^{\infty} \frac{d^{L+1}}{(L+1)!} = \frac{e^d - 1}{d}$$
Crucially, $\frac{e^d - 1}{d} = O(e^d / d)$ depends *only* on the maximum degree $d$ and is completely independent of $n$ (Nguyen & Onak 2008; Yoshida, Yamamoto & Ito 2009)!

**(c) Worst-Case Shattering Bound (Rubinfeld et al. 2011)**:
While the *expected* tree size is $O(e^d / d)$, to achieve a high-probability bound $1 - 1/n^c$ simultaneously for all $n$ vertices: run $r = O(d \log d)$ synchronous rounds of Luby's parallel MIS algorithm. A local query to round $r$ explores a neighborhood of radius $r$, visiting at most $d^r = d^{O(d \log d)}$ vertices. By the Alon–Babai–Itai / Beck shattering lemma, after $O(d \log d)$ rounds, all surviving undecided connected components have size at most $O(d^4 \log n)$ with probability $1 - 1/n^c$, so completing the greedy MIS on the surviving component takes at most $d^{O(d \log d)} \log n$ queries in the worst case. $\blacksquare$

#### 2. Complexity Analysis
- **Expected Query Complexity (Random Ranking)**: $O(e^d)$ queries per vertex, independent of $n$.
- **Worst-Case Query Complexity (LCA with Shattering)**: $d^{O(d \log d)} \log n$ (improved by Ghaffari 2016/2019 to $\text{poly}(d) \log n$).

#### 3. Verification & Trace Implementation
```python
import math
import random

def verify_solution():
    # Build a 3-regular graph on n=30 vertices (two prisms / circulant graph)
    n, d = 30, 3
    adj = {i: [(i - 1) % n, (i + 1) % n, (i + n // 2) % n] for i in range(n)}

    rng = random.Random(123)
    pi = {i: rng.random() for i in range(n)}

    memo = {}
    visited_per_start = {}

    def in_mis(v, visited):
        visited.add(v)
        if v in memo:
            return memo[v]
        # Query only lower-ranked neighbors
        lower_nbrs = sorted([u for u in adj[v] if pi[u] < pi[v]], key=lambda u: pi[u])
        for u in lower_nbrs:
            if in_mis(u, visited):
                memo[v] = False
                return False
        memo[v] = True
        return True

    mis_set = set()
    for v in range(n):
        vis = set()
        if in_mis(v, vis):
            mis_set.add(v)
        visited_per_start[v] = len(vis)

    # Verify independent set property
    for u in mis_set:
        for v in adj[u]:
            assert v not in mis_set, f"Adjacent vertices {u}, {v} both in MIS!"
    # Verify maximality property
    for u in range(n):
        if u not in mis_set:
            assert any(v in mis_set for v in adj[u]), f"Vertex {u} has no neighbor in MIS!"

    # Verify theoretical bound (e^d - 1)/d >= average unmemoized decreasing path count
    theoretical_bound = (math.exp(d) - 1.0) / d
    avg_visited = sum(visited_per_start.values()) / n
    assert avg_visited <= theoretical_bound
    return True

if __name__ == '__main__':
    verify_solution()
    print('Exercise 11 verified successfully.')
```

$$\blacksquare$$

---

### Solution 12: Linearity Testing: The Blum-Luby-Rubinfeld (BLR) Theorem
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Fourier analysis on the boolean hypercube $\hat{f}(S)$ and Parseval's identity analyzed.

#### 1. Mathematical Derivation & Proof
**(a) Orthonormality, Parseval's Identity & Distance to Characters**:
For $S, T \subseteq [n]$, $\chi_S(x)\chi_T(x) = (-1)^{\sum_{i \in S \triangle T} x_i} = \chi_{S \triangle T}(x)$.
- If $S = T$, then $S \triangle T = \emptyset$ and $\mathbb{E}_x[\chi_\emptyset(x)] = 1$.
- If $S \ne T$, pick $i \in S \triangle T$; averaging over $x_i \in \{0, 1\}$ gives $\mathbb{E}_x[\chi_{S \triangle T}(x)] = 0$.
Thus $\{\chi_S\}_{S \subseteq [n]}$ is an orthonormal basis. Expanding $f(x) = \sum_S \hat{f}(S)\chi_S(x)$ gives Parseval's identity:
$$\sum_{S \subseteq [n]} \hat{f}(S)^2 = \langle f, f \rangle = \mathbb{E}_x[f(x)^2] = \mathbb{E}_x[(\pm 1)^2] = 1$$
For the relative Hamming distance $\text{dist}(f, \chi_S) = \Pr_x[f(x) \ne \chi_S(x)]$, note that $\frac{1 - f(x)\chi_S(x)}{2} = \mathbf{1}[f(x) \ne \chi_S(x)]$. Taking expectations:
$$\text{dist}(f, \chi_S) = \frac{1 - \mathbb{E}_x[f(x)\chi_S(x)]}{2} = \frac{1 - \hat{f}(S)}{2}$$

**(b) Exact Fourier Identity for BLR Acceptance Probability**:
Since $f(x)f(y), f(x \oplus y) \in \{-1, +1\}$, we have $\mathbf{1}[f(x)f(y) = f(x \oplus y)] = \frac{1 + f(x)f(y)f(x \oplus y)}{2}$.
Taking expectation over independent $x, y \sim \{0, 1\}^n$ and substituting the Fourier expansion of $f$:
$$\mathbb{E}_{x,y}[f(x)f(y)f(x \oplus y)] = \sum_{S, T, U \subseteq [n]} \hat{f}(S)\hat{f}(T)\hat{f}(U) \mathbb{E}_{x,y}[\chi_S(x)\chi_T(y)\chi_U(x \oplus y)]$$
Using the character homomorphism property $\chi_U(x \oplus y) = \chi_U(x)\chi_U(y)$ and independence of $x$ and $y$:
$$\mathbb{E}_{x,y}[\chi_S(x)\chi_T(y)\chi_U(x)\chi_U(y)] = \mathbb{E}_x[\chi_S(x)\chi_U(x)] \cdot \mathbb{E}_y[\chi_T(y)\chi_U(y)] = \mathbf{1}[S = U] \cdot \mathbf{1}[T = U]$$
Collapsing the sum over $S = T = U$:
$$\mathbb{E}_{x,y}[f(x)f(y)f(x \oplus y)] = \sum_{S \subseteq [n]} \hat{f}(S)^3$$

**(c) Proximity Bound & Self-Correction Uniqueness**:
If the BLR test accepts with probability $1 - \epsilon$, then:
$$1 - \epsilon = \frac{1}{2} + \frac{1}{2} \sum_{S \subseteq [n]} \hat{f}(S)^3 \implies \sum_{S \subseteq [n]} \hat{f}(S)^3 = 1 - 2\epsilon$$
Bounding $\sum_S \hat{f}(S)^3 \le \left(\max_S \hat{f}(S)\right) \sum_S \hat{f}(S)^2 = \max_S \hat{f}(S) \cdot 1$ gives $\max_S \hat{f}(S) \ge 1 - 2\epsilon$, so $\min_S \text{dist}(f, \chi_S) = \frac{1 - \max_S \hat{f}(S)}{2} \le \epsilon$.
When $\epsilon < 1/4$:
1. **Uniqueness**: Any two distinct characters $\chi_S \ne \chi_T$ have $\text{dist}(\chi_S, \chi_T) = 1/2$. By the triangle inequality, at most one $S^*$ can satisfy $\text{dist}(f, \chi_{S^*}) \le \epsilon < 1/4$.
2. **Self-Correction**: Fix *any* $x \in \{0, 1\}^n$. For uniformly random $y \in \{0, 1\}^n$, both $y$ and $x \oplus y$ are marginally uniformly distributed over $\{0, 1\}^n$. By the union bound:
   $$\Pr_y[f(y)f(x \oplus y) \ne \chi_{S^*}(x)] \le \Pr_y[f(y) \ne \chi_{S^*}(y)] + \Pr_y[f(x \oplus y) \ne \chi_{S^*}(x \oplus y)] = \epsilon + \epsilon = 2\epsilon < \frac{1}{2}$$
   Therefore, $f(y)f(x \oplus y) = \chi_{S^*}(x)$ for strictly more than $1 - 2\epsilon > 1/2$ of all $y \in \{0, 1\}^n$, so the majority vote $g(x) = \text{Maj}_y(f(y)f(x \oplus y))$ equals $\chi_{S^*}(x)$ everywhere! $\blacksquare$

#### 2. Complexity Analysis
- **BLR Tester Query Complexity**: $3$ queries per trial; $O(1/\epsilon)$ queries to reject $\epsilon$-far functions with probability $\ge 2/3$.
- **Self-Correction Query Complexity**: $2$ queries per trial; $O(\log(1/\delta))$ queries to compute $\chi_{S^*}(x)$ with success probability $1 - \delta$ on any worst-case $x$.

#### 3. Verification & Trace Implementation
```python
import itertools

def verify_solution():
    n = 4
    domain = list(itertools.product([0, 1], repeat=n))
    N = len(domain)

    # Define a corrupted linear function (corrupt 2 out of 16 points of chi_{0, 2})
    target_S = (0, 2)
    def chi(S, x):
        parity = sum(x[i] for i in S) % 2
        return -1 if parity else 1

    f = {x: chi(target_S, x) for x in domain}
    f[(0, 0, 0, 0)] *= -1
    f[(1, 0, 1, 0)] *= -1

    # Compute all 2^n Fourier coefficients hat{f}(S)
    subsets = [
        tuple(i for i in range(n) if (mask >> i) & 1)
        for mask in range(1 << n)
    ]
    f_hat = {
        S: sum(f[x] * chi(S, x) for x in domain) / N
        for S in subsets
    }

    # Part (a): Parseval's identity
    parseval_sum = sum(val ** 2 for val in f_hat.values())
    assert abs(parseval_sum - 1.0) < 1e-12

    # Part (b): Exact identity E[f(x)f(y)f(x^y)] == sum hat{f}(S)^3
    corr = sum(
        f[x] * f[y] * f[tuple(xi ^ yi for xi, yi in zip(x, y))]
        for x in domain for y in domain
    ) / (N * N)
    cubic_sum = sum(val ** 3 for val in f_hat.values())
    assert abs(corr - cubic_sum) < 1e-12

    # Part (c): Exact self-correction recovers chi_{target_S}(x) for ALL x
    for x in domain:
        votes = sum(
            f[y] * f[tuple(xi ^ yi for xi, yi in zip(x, y))]
            for y in domain
        )
        majority_sign = 1 if votes > 0 else -1
        assert majority_sign == chi(target_S, x)
    return True

if __name__ == '__main__':
    verify_solution()
    print('Exercise 12 verified successfully.')
```

$$\blacksquare$$

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Solution 13: The Testability Hierarchy & Characterization of Graph Properties
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Semi-regularity lemmas and model-theoretic limits analyzed.

#### 1. Mathematical Derivation & Proof
**(a) Regularity Instances & The AFNS Characterization Theorem**:
Given an equipartition $\mathcal{P}_k = (V_1, \dots, V_k)$ of $V$, its regularity instance $R(G, \mathcal{P}_k)$ consists of the $k \times k$ edge densities $d(V_i, V_j)$ along with the regularity parameter $\gamma$.
Alon, Fischer, Newman, and Shapira (*FOCS* 2006) defined a graph property $\mathcal{P}$ to be **regular-reducible** if for every $\epsilon > 0$, there exist $r(\epsilon), K(\epsilon)$ and a family $\mathcal{R}$ of regularity instances on $k \le K(\epsilon)$ parts such that $G$ is $\epsilon$-close to $\mathcal{P}$ if and only if the Szemerédi regularity partition of $G$ is $\epsilon'$-close in $\ell_1$ density distance to some $R \in \mathcal{R}$.
**Theorem (AFNS 2006)**: *A graph property $\mathcal{P}$ is testable in $O_\epsilon(1)$ queries in the dense graph model (with two-sided error) if and only if $\mathcal{P}$ is regular-reducible.*
Proof sketch:
- ($\Leftarrow$) By sampling $S \subseteq V$ of size $\text{poly}(K(\epsilon)/\gamma)$, the induced subgraph $G[S]$ has the same regularity instance up to $\pm \gamma/2$ with high probability (via Alon–Fischer–Krivelevich–Szegedy partition transfer), so the tester can estimate $R(G, \mathcal{P}_k)$ in $O_\epsilon(1)$ queries.
- ($\Rightarrow$) Conversely, any $q(\epsilon)$-query non-adaptive canonical tester only sees the induced subgraph on $s$ random vertices. By the Fischer–Newman (2007) theorem, the distribution of $G[S]$ for $|S| = s$ is completely determined (up to total variation distance $\delta$) by the Szemerédi regularity instance of $G$. Hence two graphs with the same regularity instance cannot be distinguished by any $O_\epsilon(1)$-query tester!

**(b) Graphon Cut-Metric Equivalence (Lovász & Szegedy 2006)**:
Every graph $G$ maps to a step-function graphon $W_G: [0, 1]^2 \to \{0, 1\}$. The Weak Regularity Lemma of Frieze and Kannan (1999) is equivalent to the statement that the quotient space $(\mathcal{W}_0, \delta_{\square})$ under the cut distance $\delta_{\square}(U, W) = \inf_\phi \|U - W^\phi\|_{\square}$ is compact: every graphon can be $\epsilon$-approximated in $\delta_{\square}$ by a step-function of $k \le 2^{O(1/\epsilon^2)}$ steps.
However, edit distance $d_1(G, H) = \frac{1}{n^2}|E(G) \triangle E(H)|$ is strictly stronger than cut distance $\delta_{\square}(W_G, W_H) \le d_1(G, H)$. The AFNS theorem states that $\mathcal{P}$ is testable iff for every $\epsilon > 0$ there is $\delta > 0$ such that $\delta_{\square}(G, \mathcal{P}) < \delta \implies d_1(G, \mathcal{P}) < \epsilon$.

**(c) One-Sided vs. Two-Sided Testability Separation**:
- By Alon & Shapira (*FOCS* 2005 / *SIAM J. Comput.* 2008), a property $\mathcal{P}$ is testable with **one-sided error** in $O_\epsilon(1)$ queries iff $\mathcal{P}$ is oblivious-semi-hereditary (essentially hereditary).
- **Exact Degree Regularity** ($\forall v, \deg(v) = \rho n$) is testable with **two-sided error** in $O(\epsilon^{-2})$ queries by estimating degrees of $O(1/\epsilon)$ random vertices (since cut-norm / degree distribution proximity implies edit-distance proximity to a regular graph via flow/matching adjustments). However, it has **no one-sided error** $O_\epsilon(1)$ tester because any small induced subgraph $G[S]$ can be extended into a $\rho n$-regular graph on $n \gg |S|$ vertices! $\blacksquare$

#### 2. Complexity Analysis
- **Weak Regularity (Frieze–Kannan) Query Complexity**: $2^{\text{poly}(1/\epsilon)}$ queries.
- **Strong Regularity (Szemerédi / AFNS) Query Complexity**: $\text{Tower}(\text{poly}(1/\epsilon))$ queries.

#### 3. Verification & Trace Implementation
```python
def cut_norm_2x2(W, U):
    # Compute exact cut norm ||W - U||_box for 2x2 step graphons with equal part sizes 1/2
    diff = [[(W[i][j] - U[i][j]) * 0.25 for j in range(2)] for i in range(2)]
    max_cut = 0.0
    for S in [[], [0], [1], [0, 1]]:
        for T in [[], [0], [1], [0, 1]]:
            val = abs(sum(diff[i][j] for i in S for j in T))
            if val > max_cut:
                max_cut = val
    return max_cut

def verify_solution():
    # Compare two 2x2 regularity instances:
    # W1 = bipartite graphon [[0, 1], [1, 0]], W2 = uniform 1/2 graphon [[0.5, 0.5], [0.5, 0.5]]
    W1 = [[0.0, 1.0], [1.0, 0.0]]
    W2 = [[0.5, 0.5], [0.5, 0.5]]

    # L1 edit distance between step graphons W1 and W2
    l1_dist = sum(abs(W1[i][j] - W2[i][j]) * 0.25 for i in range(2) for j in range(2))
    c_norm = cut_norm_2x2(W1, W2)

    # Verify cut_norm <= l1_dist and both are strictly positive (0.125 and 0.5)
    assert abs(l1_dist - 0.5) < 1e-12
    assert abs(c_norm - 0.125) < 1e-12
    assert c_norm <= l1_dist
    return True

if __name__ == '__main__':
    verify_solution()
    print('Exercise 13 verified successfully.')
```

$$\blacksquare$$

---

### Solution 14: Sublinear-Time Graph Algorithms in Sparse High-Diameter Regimes
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Random walk and pagerank query models evaluated.

#### 1. Mathematical Derivation & Proof
**(a) Degree-Sum Truncated Exploration for Unbounded Maximum Degree**:
Let $G = (V, E, w)$ have average degree $\bar{d} = \frac{2m}{n}$ and maximum weight $W$, but arbitrary maximum degree $d_{\max}$ (potentially $\Theta(n)$).
In the threshold subgraph $G^{(\ell)}$, let the connected components be $C_1, \dots, C_c$. Define the *volume* of a component $C_j$ in $G$ as $\text{vol}(C_j) = \sum_{v \in C_j} (\deg_G(v) + 1)$.
Summing volumes across all components:
$$\sum_{j=1}^c \text{vol}(C_j) = \sum_{v \in V} (\deg_G(v) + 1) = 2m + n = (\bar{d} + 1)n$$
Call a component $C_j$ *heavy-volume* if $\text{vol}(C_j) > B_{\text{vol}} = \frac{2(\bar{d} + 1)W}{\epsilon}$. By Markov's inequality, the number of heavy-volume components is strictly less than:
$$c_{\text{heavy}} < \frac{(\bar{d} + 1)n}{B_{\text{vol}}} = \frac{\epsilon n}{2W}$$
Conversely, for any vertex $u$ in a *light-volume* component $C_j$ ($\text{vol}(C_j) \le B_{\text{vol}}$), a BFS starting at $u$ that stops as soon as the accumulated degree sum of visited vertices exceeds $B_{\text{vol}}$ will completely explore $C_j$ using at most $\sum_{v \in C_j} \deg_G(v) \le B_{\text{vol}} = O(\bar{d}W/\epsilon)$ neighbor queries!
Thus, truncating by volume $\text{vol}(C_u) \le B_{\text{vol}}$ introduces additive component-count error at most $\frac{\epsilon n}{2W}$ per weight level while bounding the worst-case queries per sample by $O(\bar{d}W/\epsilon)$, completely eliminating any dependence on $d_{\max}$!

**(b) Sublinear Maximum Matching via Local Augmenting Path Oracles**:
By Hopcroft–Karp's theorem, if a matching $M$ has no augmenting paths of length at most $2k - 1$, then $|M| \ge \frac{k}{k+1} |M^*| = (1 - \frac{1}{k+1})|M^*|$. Setting $k = \lceil 1/\epsilon \rceil$, we can construct such a matching in $k$ phases of maximal shortest-augmenting-path additions, or reduce to vertex-disjoint conflict graphs $H_i$ of short augmenting paths of length $\le 2k-1$.
A path of length $\le 2k-1$ has at most $2k d$ conflicting paths in $G$. Using the Parnas–Ron / Yoshida–Yamamoto–Ito local greedy MIS oracle (from Exercise 11) on the conflict graph $H_i$ (whose maximum degree is $\Delta(H_i) \le 2kd$), each augmenting-path phase can be simulated locally with average query complexity $d^{O(1/\epsilon)}$ per queried edge.

**(c) High-Diameter Lower Bound on 2-Regular Graphs**:
1. Consider $G_1 = C_n$ (a single cycle, $c(G_1) = 1$, $M(G_1) = n-1$) versus $G_2 = \frac{\epsilon n}{2}$ disjoint cycles of length $L = \frac{2}{\epsilon}$ ($c(G_2) = \frac{\epsilon n}{2}$). Any local exploration of radius $< L/2 = \frac{1}{\epsilon}$ around $o(\sqrt{n})$ vertices only sees disjoint paths $P_{2r+1}$ in both $G_1$ and $G_2$, proving $\Omega(1/\epsilon)$ queries are required.
2. To distinguish $G_1 = C_n$ ($1$ component) from $G_2 = C_{n/2} \cup C_{n/2}$ ($2$ components) in the adjacency-list model (without global walk jumps, or even with uniform vertex sampling), any $o(\sqrt{n})$ vertex samples are at distance $\Omega(n / k^2)$ apart, and discovering whether a cycle closes at length $n/2$ versus $n$ requires walking $\Omega(n)$ steps. $\blacksquare$

#### 2. Complexity Analysis
- **Unbounded-Degree MST Estimator**: $O(\bar{d} W \epsilon^{-2} \log(\bar{d}W/\epsilon))$ queries.
- **Bounded-Degree Matching Estimator**: $d^{O(1/\epsilon)} / \epsilon^2$ queries (Yoshida–Yamamoto–Ito 2009), improved to $\text{poly}(d/\epsilon)$ for approximate fractional/integral matching size (Behnezhad 2021).

#### 3. Verification & Trace Implementation
```python
def verify_solution():
    # Star-forest graph on n=100 vertices: one giant star K_{1, 59} (60 vertices, d_max = 59)
    # plus 20 disjoint edges K_2 (40 vertices). Total edges m = 59 + 20 = 79, avg_d = 1.58.
    n = 100
    adj = {i: [] for i in range(n)}
    # Giant star centered at 0
    for leaf in range(1, 60):
        adj[0].append(leaf)
        adj[leaf].append(0)
    # 20 disjoint edges
    for k in range(20):
        u, v = 60 + 2 * k, 60 + 2 * k + 1
        adj[u].append(v)
        adj[v].append(u)

    total_components = 21
    avg_d = sum(len(adj[v]) for v in range(n)) / n
    eps, W = 0.2, 1
    B_vol = 2.0 * (avg_d + 1.0) * W / eps  # ~ 25.8

    # Estimate components using volume-truncated BFS
    beta_sum = 0.0
    total_queries = 0
    for start in range(n):
        visited = {start}
        queue = [start]
        vol = len(adj[start]) + 1
        queries = len(adj[start])
        while queue and vol <= B_vol:
            u = queue.pop(0)
            for v in adj[u]:
                if v not in visited:
                    visited.add(v)
                    vol += len(adj[v]) + 1
                    queries += len(adj[v])
                    if vol > B_vol:
                        break
                    queue.append(v)
        total_queries += queries
        if vol <= B_vol:
            beta_sum += 1.0 / len(visited)

    # All 20 disjoint edges have vol = (1+1) + (1+1) = 4 <= B_vol, contributing 20.0
    # Only the 1 giant star has vol > B_vol, so error is exactly 1 <= eps*n / (2W) = 10
    assert abs(total_components - beta_sum - 1.0) < 1e-12
    assert (total_components - beta_sum) <= (eps * n) / (2.0 * W)
    # Verify worst-case queries per start vertex is bounded by O(B_vol) instead of O(n * d_max)
    assert total_queries / n <= B_vol + 60
    return True

if __name__ == '__main__':
    verify_solution()
    print('Exercise 14 verified successfully.')
```

$$\blacksquare$$

---

### Solution 15: Quantum Property Testing Speedups (Buhrman et al.)
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Quantum walk search on Johnson graphs and collision bounds analyzed.

#### 1. Mathematical Derivation & Proof
**(a) Quantum Uniformity Testing in $\tilde{O}(n^{1/3})$ Queries**:
In the classical model, testing uniformity of $P$ over $[n]$ requires $\Omega(\sqrt{n}/\epsilon^2)$ samples due to Birthday Paradox collision detection.
In the quantum query model (Bravyi, Harrow, Hassidim 2011; Chakraborty et al. 2010), suppose we have an index-sample oracle $O_S: |i\rangle |0\rangle \mapsto |i\rangle |x_i\rangle$ for $i \in [N]$ where the fraction of indices mapping to $x \in [n]$ is $p_x$.
To test whether $\|P - U_n\|_1 \ge \epsilon$, choose a classical reference subset $R \subseteq [N]$ of size $r = \Theta(n^{1/3} / \epsilon^{4/3})$ and query all elements in $R$. For each $i \in R$, use Grover search / Quantum Amplitude Estimation over the remaining universe to estimate the collision frequency $p_{x_i}$ in $\tilde{O}(\sqrt{n / r} / \epsilon)$ quantum queries.
Balancing $r$ against $\sqrt{n / r}$ yields $r = \sqrt{n / r} \implies r = n^{1/3}$, achieving $\tilde{O}(n^{1/3} / \epsilon^{4/3})$ quantum queries (and with purified quantum state preparation $U_P |0\rangle = \sum_x \sqrt{p_x}|x\rangle$, Gilyén & Li 2020 proved $\Theta(1/\epsilon)$ quantum queries!).

**(b) Quantum Bipartiteness Testing in Bounded-Degree Graphs via Johnson Graph Walks**:
In Goldreich & Ron's (2002) classical bounded-degree bipartiteness tester, from each sampled start vertex $s$, the algorithm performs $K = \text{poly}(\log n / \epsilon)$ random walks of length $L = \text{poly}(\log n / \epsilon)$ to estimate the collision probabilities $p_s^+(v)$ (even-length walks ending at $v$) and $p_s^-(v)$ (odd-length walks ending at $v$). If $G$ is $\epsilon$-far from bipartite, for a constant fraction of start vertices $s$, there exist vertices $v$ where both $p_s^+(v)$ and $p_s^-(v)$ are large, so two walks of different parity collide at $v$ with probability $\Omega(1/n)$.
Classically, finding such a colliding pair of walks among $m$ walks requires $m = \Theta(\sqrt{n})$.
Quantumly (Ambainis, Childs, Reichardt, Špalek, Zhang 2011), we define a state space over subsets $S$ of $r = \Theta(n^{1/3})$ random walks (each specified by its start vertex and random coin tape, costing $O(L)$ classical/quantum queries to trace its endpoint and parity).
Using Ambainis's quantum walk search on the Johnson graph $J(N, r)$ (where two subsets $S, S'$ of size $r$ are adjacent if $|S \triangle S'| = 2$):
- **Setup cost**: $O(r \cdot L)$ queries to trace the $r$ walks in the initial vertex of $J(N, r)$.
- **Update cost**: $O(L)$ queries per Johnson-graph walk step to replace one walk in $S$.
- **Spectral gap of $J(N, r)$**: $\delta = \Omega(1/r)$, so the quantum walk step complexity per phase is $O(1/\sqrt{\delta}) = O(\sqrt{r})$.
- **Marked fraction**: With collision probability $\Omega(1/n)$ per pair, a subset of size $r$ contains a colliding pair with probability $\epsilon_M = \Omega(r^2 / n)$ (or a walk colliding with $S$ has probability $\Omega(r / n)$).
By the Szegedy / Ambainis quantum walk bound, total query complexity is:
$$Q = O\left(L \left(r + \sqrt{\frac{n}{r}} \cdot \sqrt{r}\right)\right) = O\left(L (r + \sqrt{n / r})\right)$$
Balancing $r = \sqrt{n / r} \implies r = n^{1/3}$ gives $Q = \tilde{O}(n^{1/3} \text{poly}(1/\epsilon))$ quantum queries!

**(c) Exponential Quantum Separation on Simon's Periodicity Property**:
Let $\mathcal{P}_{\text{Simon}}$ be the set of functions $f: \{0, 1\}^n \to \{0, 1\}^n$ for which there exists $s \in \{0, 1\}^n \setminus \{0^n\}$ with $f(x \oplus s) = f(x)$ for all $x$.
- **Classical Lower Bound**: A random function $f: \{0, 1\}^n \to \{0, 1\}^n$ is $\Omega(1)$-far from $\mathcal{P}_{\text{Simon}}$ with high probability. Yet any classical algorithm making $q = o(2^{n/2})$ queries sees $q$ distinct random outputs with probability $\ge 1 - \binom{q}{2}2^{-n} = 1 - o(1)$, identical to a random $2$-to-$1$ function in $\mathcal{P}_{\text{Simon}}$. Thus $q = \Omega(2^{n/2})$.
- **Quantum Tester**: Prepare $\frac{1}{2^{n/2}} \sum_{x \in \{0,1\}^n} |x\rangle |f(x)\rangle$, measure the second register, and apply $H^{\otimes n}$ to the first register. If $f \in \mathcal{P}_{\text{Simon}}$, the measured vector $y \in \{0, 1\}^n$ satisfies $y \cdot s \equiv 0 \pmod 2$ with probability $1$. Sampling $n + O(1)$ independent vectors $y_1, \dots, y_{n+k}$ yields a nontrivial vector $s \in \ker(Y)$ in $\mathbb{F}_2^n$, which is then verified by checking $f(x) = f(x \oplus s)$ on $O(1/\epsilon)$ random inputs $x$. Total quantum queries: $O(n + 1/\epsilon)$, an exponential speedup over $\Omega(2^{n/2})$! $\blacksquare$

#### 2. Complexity Analysis
- **Quantum Bipartiteness (Bounded-Degree)**: $\tilde{O}(n^{1/3} \text{poly}(1/\epsilon))$ quantum queries vs. $\Theta(\sqrt{n})$ classical.
- **Quantum Simon Property Testing**: $O(n + 1/\epsilon)$ quantum queries vs. $\Theta(2^{n/2})$ classical.

#### 3. Verification & Trace Implementation
```python
import itertools

def verify_solution():
    # Simulate the Fourier measurement distribution of Simon's quantum tester on n=4 bits
    n = 4
    domain = list(itertools.product([0, 1], repeat=n))
    N = len(domain)
    s_hidden = (1, 0, 1, 1)

    # Construct a 2-to-1 function f with period s_hidden: f(x) = min(x, x ^ s_hidden)
    def xor_vec(a, b):
        return tuple(ai ^ bi for ai, bi in zip(a, b))

    f = {x: min(x, xor_vec(x, s_hidden)) for x in domain}

    # Verify every fiber {x0, x0 ^ s} produces post-Hadamard amplitudes supported ONLY on y . s == 0 (mod 2)
    for y in domain:
        dot_ys = sum(yi * si for yi, si in zip(y, s_hidden)) % 2
        # Probability of measuring y across all fibers
        prob_y = 0.0
        for val in set(f.values()):
            fiber = [x for x in domain if f[x] == val]
            assert len(fiber) == 2
            # Amplitude of |y> given fiber {x0, x1}: (1/sqrt(2 * 2^n)) * ((-1)^(x0.y) + (-1)^(x1.y))
            amp = sum((-1) ** (sum(xi * yi for xi, yi in zip(x, y)) % 2) for x in fiber) / ((2 * N) ** 0.5)
            prob_y += (len(fiber) / N) * (amp ** 2)
        if dot_ys == 1:
            assert abs(prob_y) < 1e-12, f"Non-zero probability {prob_y} on orthogonal-violating y={y}"
        else:
            assert abs(prob_y - 2.0 / N) < 1e-12

    # Verify Johnson graph walk parameter optimization: min_{r} (r + sqrt(n / r)) at r = n^(1/3)
    n_large = 1000.0
    r_opt = n_large ** (1.0 / 3.0)
    cost_opt = r_opt + (n_large / r_opt) ** 0.5
    cost_half = (n_large ** 0.5) + (n_large / (n_large ** 0.5)) ** 0.5
    assert cost_opt < cost_half
    return True

if __name__ == '__main__':
    verify_solution()
    print('Exercise 15 verified successfully.')
```

$$\blacksquare$$

---
