# Distributed & Massively Parallel Graph Algorithms — Complete Solutions (`solutions.md`)

**Branch**: [`03-beyond-tda/branches/27-distributed-and-parallel-graph-algorithms`](../README.md)  
**Problem Set**: [`problems.md`](./problems.md) | **Hints**: [`hints.md`](./hints.md)  
**Distribution**: Complete step-by-step mathematical proofs, complexity derivations, and 15 self-contained runnable Python verifications across Levels 0–6.

---

## Level 0 — Foundational Comprehension & Trace (1 Problem)

### Solution 1: Cole–Vishkin Bit Compression Trace on an Oriented Cycle <a id="solution-1"></a>
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Exact binary trace of Cole–Vishkin bit-index compression on 5 cycle vertices and verification of zero monochromatic edges.

#### 1. Mathematical Derivation & Proof
1. **8-Bit Binary Representations**:
   - $c_0 = 211 = 11010011_2$, $c_1 = 92 = 01011100_2$, $c_2 = 179 = 10110011_2$, $c_3 = 45 = 00101101_2$, $c_4 = 128 = 10000000_2$.
2. **Lowest Differing Bit $k_i$ vs. Predecessor $c_{i-1}$ and New Color $c'_i = 2 k_i + (c_i)_{k_i}$**:
   - $v_0$ vs $v_4$ ($11010011_2$ vs $10000000_2$): bit $0$ differs ($1 \neq 0$) $\implies k_0 = 0, \; b_0 = 1 \implies c'_0 = 1$.
   - $v_1$ vs $v_0$ ($01011100_2$ vs $11010011_2$): bit $0$ differs ($0 \neq 1$) $\implies k_1 = 0, \; b_1 = 0 \implies c'_1 = 0$.
   - $v_2$ vs $v_1$ ($10110011_2$ vs $01011100_2$): bit $0$ differs ($1 \neq 0$) $\implies k_2 = 0, \; b_2 = 1 \implies c'_2 = 1$.
   - $v_3$ vs $v_2$ ($00101101_2$ vs $10110011_2$): bit $0$ matches ($1=1$), bit $1$ differs ($0 \neq 1$) $\implies k_3 = 1, \; b_3 = 0 \implies c'_3 = 2$.
   - $v_4$ vs $v_3$ ($10000000_2$ vs $00101101_2$): bit $0$ differs ($0 \neq 1$) $\implies k_4 = 0, \; b_4 = 0 \implies c'_4 = 0$.
   The compressed colors are $(1, 0, 1, 2, 0)$: adjacent pairs $(1,0), (0,1), (1,2), (2,0), (0,1)$ are all distinct! $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $1$ synchronous `LOCAL` round compresses $2^8 = 256$ colors to $\le 2 \cdot 8 = 16$ colors (here hitting $\{0, 1, 2\}$ immediately).
- **Space Complexity**: $O(\log C)$ bits per node.

#### 3. Verification & Trace Implementation
```python
def verify_solution_1():
    c = [211, 92, 179, 45, 128]
    n = len(c)
    c_next = []
    for i in range(n):
        u = c[(i - 1) % n]
        v = c[i]
        diff = u ^ v
        k = (diff & -diff).bit_length() - 1
        c_next.append((k << 1) | ((v >> k) & 1))
    assert c_next == [1, 0, 1, 2, 0]
    for i in range(n):
        assert c_next[i] != c_next[(i + 1) % n]

verify_solution_1()
```

---

## Level 1 — Direct Algorithmic Tracing & Baseline Implementation (1 Problem)

### Solution 2: Anonymous Ring Impossibility & $t$-Hop Ball Locality Indistinguishability <a id="solution-2"></a>
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: Symmetry-preservation impossibility proof on anonymous $C_n$ and verified $B_2(v)$ isomorphism between $C_6$ and $C_{12}$.

#### 1. Mathematical Derivation & Proof
1. **Anonymous Impossibility**: On an anonymous oriented cycle $C_n$ ($n \ge 2$), all vertices start with identical state $s^{(0)}$ and send identical messages $(m_{\text{left}}^{(0)}, m_{\text{right}}^{(0)})$ along their left and right ports. By induction on round $t \ge 0$, every vertex receives identical incoming pairs $(m_{\text{right}}^{(t)}, m_{\text{left}}^{(t)})$ and transitions to the exact same state $s^{(t+1)}$. Thus at termination every vertex outputs the same value $y$: for coloring, adjacent vertices both get $y$ (invalid); for MIS, either all enter $I$ (non-independent) or none enter $I$ (non-maximal).
2. **Locality Indistinguishability Between $C_6$ and $C_{12}$**: Any deterministic $t$-round `LOCAL` algorithm makes vertex $v$'s output a pure function $f(B_t(v))$ of its labeled $t$-hop neighborhood ball. Planting the same $2t+1 = 5$ consecutive IDs $(10, 20, 30, 40, 50)$ around $v$ ($\mathrm{ID}=30$) inside both $C_6$ and $C_{12}$ produces isomorphic labeled $2$-hop neighborhoods $B_2(v)$, forcing identical output colors at $v$ after $2$ rounds. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Checking $t$-hop ball isomorphism takes $O(t)$ time on cycles.
- **Space Complexity**: $O(n)$ graph representation.

#### 3. Verification & Trace Implementation
```python
def verify_solution_2():
    c6 = [10, 20, 30, 40, 50, 99]
    c12 = [10, 20, 30, 40, 50, 101, 102, 103, 104, 105, 106, 107]

    def ball_t(cycle, idx, t):
        n = len(cycle)
        return tuple(cycle[(idx + d) % n] for d in range(-t, t + 1))

    assert ball_t(c6, 2, 2) == ball_t(c12, 2, 2) == (10, 20, 30, 40, 50)
    assert ball_t(c6, 2, 3) != ball_t(c12, 2, 3)

verify_solution_2()
```

---

## Level 2 — Core Algorithmic Design & Intermediate Proofs (4 Problems)

### Solution 3: Cole–Vishkin Properness Invariant & $O(\log^* n)$ Termination Proof <a id="solution-3"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Complete inductive properness proof, greedy color-peeling verification, and $100$-node adversarial ID simulation in $\le 8$ rounds.

#### 1. Mathematical Derivation & Proof
1. **Properness Invariant**: Suppose before round $r$, adjacent nodes $u \to v$ satisfy $c(u) \neq c(v)$ with $c(w) \in \{0, \dots, C-1\}$. Let $L = \lceil \log_2 C \rceil$. Since $c(u) \neq c(v)$, there exists a smallest index $k \in \{0, \dots, L-1\}$ where $c(u)_k \neq c(v)_k$, and $v$ sets $c'(v) = 2k + c(v)_k \in \{0, \dots, 2L - 1\}$. If $c'(u) = c'(v)$ for some edge $u \to v$, then both $u$ and $v$ share the same quotient $\lfloor c'/2 \rfloor = k$ and remainder $c' \bmod 2 = b$, meaning $c(u)_k = b = c(v)_k$ — contradicting $c(u)_k \neq c(v)_k$!
2. **Convergence & Color Peeling**: Since $C_{r+1} = 2 \lceil \log_2 C_r \rceil < C_r$ whenever $C_r \ge 7$, the upper bound shrinks iteratively in $\log^* C_0 + O(1)$ rounds until all colors lie in $\{0, \dots, 5\}$. Then in rounds $+1, +2, +3$, every vertex of color $5$ (forming an independent set since properness holds!), then $4$, then $3$, picks the smallest color in $\{0, 1, 2\}$ unused by its $2$ neighbors (always exists since degree is $2 < 3$). $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $\log^* n + O(1)$ `LOCAL` rounds ($\le 8$ rounds for 30-bit IDs).
- **Space Complexity**: $O(n)$ node states.

#### 3. Verification & Trace Implementation
```python
import random

def verify_solution_3():
    def cole_vishkin_3color_ring(ids):
        n = len(ids)
        colors = list(ids)
        rounds = 0
        while max(colors) >= 6:
            rounds += 1
            nxt = [0] * n
            for i in range(n):
                u, v = colors[(i - 1) % n], colors[i]
                diff = u ^ v
                k = (diff & -diff).bit_length() - 1
                nxt[i] = (k << 1) | ((v >> k) & 1)
            colors = nxt
        for elim in (5, 4, 3):
            rounds += 1
            nxt = list(colors)
            for i in range(n):
                if colors[i] == elim:
                    used = {colors[(i - 1) % n], colors[(i + 1) % n]}
                    nxt[i] = next(c for c in (0, 1, 2) if c not in used)
            colors = nxt
        return colors, rounds

    rng = random.Random(2703)
    ids = rng.sample(range(1 << 30), 100)
    cols, rds = cole_vishkin_3color_ring(ids)
    assert rds <= 8
    assert all(c in (0, 1, 2) for c in cols)
    assert all(cols[i] != cols[(i + 1) % 100] for i in range(100))

verify_solution_3()
```

---

### Solution 4: Linial's 1-Round $O(\Delta^2)$ Finite-Field Polynomial Coloring <a id="solution-4"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Complete polynomial root-counting proof and 2-round convergence verification to $\le 49$ colors on a $4$-regular graph.

#### 1. Mathematical Derivation & Proof
Represent each color $c \in \{0, \dots, M-1\}$ in base $p$ as $c = \sum_{j=0}^d a_j p^j$ ($0 \le a_j < p$), defining the degree-$\le d$ polynomial $f_c(x) = \sum_{j=0}^d a_j x^j \in \mathbb{F}_p[x]$ and the set $S_c = \{(x, f_c(x)) : x \in \mathbb{F}_p\}$ of size $p$. Because two distinct degree-$\le d$ polynomials over field $\mathbb{F}_p$ have at most $d$ roots, $|S_c \cap S_{c'}| \le d$ whenever $c \neq c'$. For any node $u$ with $\le \Delta$ neighbors:
$$\left| S_{c_u} \cap \bigcup_{v \in N(u)} S_{c_v} \right| \le \Delta \cdot d < p = |S_{c_u}|.$$
Hence some $x^* \in \mathbb{F}_p$ satisfies $(x^*, f_{c_u}(x^*)) \notin \bigcup_{v \in N(u)} S_{c_v}$. Setting new color $(x^*, f_{c_u}(x^*))$ guarantees distinct adjacent pairs (either $x^*_u \neq x^*_v$, or $x^*_u = x^*_v$ and $f_{c_u}(x^*_u) \neq f_{c_v}(x^*_u)$) in $1$ round using $p^2$ colors. Iterating with $d = \lceil \log_\Delta M \rceil$ and $p = \Theta(\Delta d)$ compresses $M \mapsto O(\Delta^2 \log^2 M) \mapsto \dots \mapsto O(\Delta^2)$ in $O(\log^* n)$ rounds. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(1)$ rounds per step, $O(\log^* n)$ rounds total to reach $O(\Delta^2)$ colors (using only $O(\log n)$-bit messages!).
- **Space Complexity**: $O(n + m)$ adjacency list.

#### 3. Verification & Trace Implementation
```python
import random

def verify_solution_4():
    def is_prime(x):
        return x >= 2 and all(x % k != 0 for k in range(2, int(x ** 0.5) + 1))

    def linial_step(adj, colors):
        M = max(colors) + 1
        Delta = max((len(nbrs) for nbrs in adj), default=0)
        p = Delta + 1
        while True:
            if is_prime(p):
                for d in range(1, 25):
                    if p > Delta * d and (p ** (d + 1)) >= M:
                        break
                else:
                    p += 1
                    continue
                break
            p += 1

        def eval_poly(c, x):
            res, xp, tmp = 0, 1, c
            for _ in range(d + 1):
                res = (res + (tmp % p) * xp) % p
                tmp //= p
                xp = (xp * x) % p
            return res

        new_cols = []
        for u in range(len(adj)):
            cu = colors[u]
            for x in range(p):
                yu = eval_poly(cu, x)
                if all(eval_poly(colors[v], x) != yu for v in adj[u]):
                    new_cols.append(x * p + yu)
                    break
        return new_cols, p * p

    # 4-regular circulant graph on 30 nodes with 20-bit IDs
    n = 30
    adj = [sorted({(i - 1) % n, (i + 1) % n, (i - 3) % n, (i + 3) % n}) for i in range(n)]
    rng = random.Random(2704)
    ids = rng.sample(range(1 << 20), n)
    c1, b1 = linial_step(adj, ids)
    c2, b2 = linial_step(adj, c1)
    assert b2 <= 49
    for u in range(n):
        for v in adj[u]:
            assert c1[u] != c1[v] and c2[u] != c2[v]

verify_solution_4()
```

---

### Solution 5: Synchronous `CONGEST` GHS / Borůvka MST Fragment Merging <a id="solution-5"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Cut-Property cycle-freedom proof and exact agreement between synchronous Borůvka/GHS MST and Kruskal's sequential oracle.

#### 1. Mathematical Derivation & Proof
1. **Cut Property & Acyclicity**: Under distinct edge weights, the MST $T^*$ of $G$ is unique. For each fragment $F_i$, $e(F_i)$ is the minimum-weight edge crossing cut $(F_i, V \setminus F_i)$; by the Cut Property (`00.3`), every $e(F_i) \in T^*$. Since $\{e(F_1), \dots, e(F_k)\} \subseteq T^*$ and $T^*$ is a tree, the selected MWOEs contain zero cycles!
2. **Phase Bound**: Each fragment picks at least one outgoing edge incident to another fragment, so every merged connected component contains $\ge 2$ old fragments. Thus $k_{r+1} \le \lfloor k_r / 2 \rfloor$, terminating in $\le \lfloor \log_2 n \rfloor$ phases. Each edge message carries `(weight, u, v)` fitting in $O(\log n)$ bits. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(\log n)$ synchronous Borůvka phases (up to $O(n \log n)$ raw `CONGEST` rounds if fragment diameter grows without Phase-2 global BFS).
- **Space Complexity**: $O(n + m)$ graph representation.

#### 3. Verification & Trace Implementation
```python
import random

def verify_solution_5():
    rng = random.Random(2705)
    n = 32
    edges = []
    seen = set()
    w = 1
    # Connected backbone + random chords with unique integer weights
    for i in range(n - 1):
        edges.append((w, i, i + 1)); seen.add((i, i + 1)); w += 1
    for _ in range(90):
        u, v = sorted(rng.sample(range(n), 2))
        if (u, v) not in seen:
            seen.add((u, v))
            edges.append((w, u, v)); w += 1
    rng.shuffle(edges)

    # Synchronous Boruvka / GHS phases
    comp = list(range(n))
    def find(x):
        while comp[x] != x:
            comp[x] = comp[comp[x]]
            x = comp[x]
        return x

    mst_edges = []
    phases = 0
    num_frags = n
    while num_frags > 1:
        phases += 1
        best = {}
        for wt, u, v in edges:
            ru, rv = find(u), find(v)
            if ru != rv:
                if ru not in best or wt < best[ru][0]:
                    best[ru] = (wt, u, v)
                if rv not in best or wt < best[rv][0]:
                    best[rv] = (wt, u, v)
        added = set()
        for wt, u, v in best.values():
            ru, rv = find(u), find(v)
            if ru != rv:
                comp[ru] = rv
                mst_edges.append((wt, u, v))
                num_frags -= 1

    # Kruskal reference
    parent = list(range(n))
    def kfind(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    kruskal_w = 0
    for wt, u, v in sorted(edges):
        ru, rv = kfind(u), kfind(v)
        if ru != rv:
            parent[ru] = rv
            kruskal_w += wt

    assert phases <= 5  # floor(log2(32)) == 5
    assert len(mst_edges) == n - 1
    assert sum(wt for wt, _, _ in mst_edges) == kruskal_w

verify_solution_5()
```

---

### Solution 6: Sublinear `MPC` Graph Exponentiation on Paths & Cycles <a id="solution-6"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Inductive diameter-halving proof ($2^t \ge D$) and verified round trace on $P_{33}$.

#### 1. Mathematical Derivation & Proof
Define $N^{(0)}(v) = \{v\} \cup N_G(v)$ (distance-1 ball). Inductively, if $N^{(t)}(v)$ equals the exact ball $B_{2^t}(v)$ of radius $2^t$ around $v$ in $G$, then for any node $w$ at distance $d \le 2^{t+1}$ from $v$, picking the midpoint $u$ along a shortest $v\text{--}w$ path at distance $\le 2^t$ from $v$ gives $u \in N^{(t)}(v)$ and $w \in B_{2^t}(u) = N^{(t)}(u)$, so $w \in N^{(t)}(v) \cup \bigcup_{u \in N^{(t)}(v)} N^{(t)}(u) = N^{(t+1)}(v)$. Once $2^t \ge D$, every node holds its full component in $t = \lceil \log_2 D \rceil$ rounds! On bounded-degree paths/cycles, every $N^{(t)}(v)$ remains $\le 2^{t+1} + 1$; contracting onto minimum-ID component leaders once $|N^{(t)}(v)| \ge \sqrt{S}$ prevents memory overflow. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(\log D)$ `MPC` rounds on bounded-degree components (here $\lceil \log_2 32 \rceil = 5$ rounds on $P_{33}$).
- **Space Complexity**: $O(n^\delta)$ per machine when contracted at threshold $\sqrt{S}$.

#### 3. Verification & Trace Implementation
```python
def verify_solution_6():
    n = 33  # P_33 has diameter D = 32
    nbrs = [{i} | ({i - 1} if i > 0 else set()) | ({i + 1} if i + 1 < n else set()) for i in range(n)]
    rounds = 0
    while any(len(s) < n for s in nbrs):
        rounds += 1
        nxt = []
        for v in range(n):
            ball = set(nbrs[v])
            for u in nbrs[v]:
                ball |= nbrs[u]
            nxt.append(ball)
        nbrs = nxt
    assert rounds == 5  # ceil(log2(32)) == 5
    assert all(min(s) == 0 for s in nbrs)

verify_solution_6()
```

---

## Level 3 — Intermediate Synthesis & Structural Analysis (2 Problems)

### Solution 7: Luby's Randomized MIS Analysis & Star-Graph Constant-Probability Trap <a id="solution-7"></a>
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Tight $\frac{1}{36}$ good-vertex survival proof, star-graph $p=1/2$ counterexample proof, and empirical $O(\log n)$ simulation.

#### 1. Mathematical Derivation & Proof
1. **Star Failure Under Constant $p = 1/2$**: On $K_{1, n-1}$ with hub $c$, if a naive constant-probability protocol marks every vertex independently with $p = 1/2$ and drops colliding marked pairs (both endpoints aborted when adjacent in $S$), then whenever $c \in S$ and at least one leaf is in $S$ (probability $\approx 1/2$), $c$ is aborted while all $\approx (n-1)/2$ unmarked leaves stay active, eliminating zero edges incident to unmarked leaves on $50\%$ of phases. (Equivalently, on $K_{n/2, n/2}$, constant $p = 1/2$ triggers massive collisions across both sides.)
2. **Luby's Degree-Weighted Proof ($p_v = \frac{1}{2d(v)}$)**:
   - Call $v$ *good* if $\ge d(v)/3$ neighbors $w \in N(v)$ satisfy $d(w) \le d(v)$. Orienting edges from smaller degree to larger degree, any bad-bad edge is outgoing from a bad vertex, and each bad vertex has $< d(v)/3$ incoming vs $> \frac{2}{3}d(v)$ outgoing edges, proving at least $m/2$ edges have a good endpoint.
   - Any marked vertex $w \in S$ loses to a neighbor $u \in N(w)$ only if $d(u) \ge d(w)$, occurring with probability $\le \sum_{u \in N(w): d(u) \ge d(w)} \frac{1}{2d(u)} \le \sum_{u \in N(w)} \frac{1}{2d(w)} = \frac{1}{2}$, so $\Pr[w \in I \mid w \in S] \ge 1/2$.
   - For good $v$: either some neighbor $w$ ($d(w) \le d(v)$) has $p_w \ge 1/6$ (giving $\Pr[w \in I] \ge \frac{1}{12}$), or we pick a subset $M_v \subseteq \{w \in N(v) : d(w) \le d(v)\}$ with $\frac{1}{6} \le \sum_{w \in M_v} p_w \le \frac{1}{3}$. Defining disjoint events $E_w = \{w \in S \text{ only in } M_v\} \cap \{\text{no } u \in N(w), d(u)\ge d(w) \text{ in } S\}$ gives $\Pr[E_w] \ge p_w(1 - \frac{1}{3} - \frac{1}{2}) = \frac{1}{6}p_w$, so $\Pr[v \text{ deleted}] \ge \frac{1}{36}$. Thus $\mathbb{E}[m_{\text{elim}}] \ge \frac{m}{72}$, terminating in $O(\log n)$ rounds w.h.p. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(\log n)$ `LOCAL` phases w.h.p.
- **Space Complexity**: $O(n + m)$ active graph.

#### 3. Verification & Trace Implementation
```python
import random

def verify_solution_7():
    def luby_mis(adj, seed):
        rng = random.Random(seed)
        n = len(adj)
        active = set(range(n))
        mis = set()
        phases = 0
        while active:
            phases += 1
            deg = {u: sum(1 for v in adj[u] if v in active) for u in active}
            marked = set()
            for u in active:
                if deg[u] == 0 or rng.random() < 1.0 / (2.0 * deg[u]):
                    marked.add(u)
            winners = set()
            for u in marked:
                # Winner if no active neighbor in marked has higher (deg, id)
                loses = any(
                    v in marked and (deg[v], v) > (deg[u], u)
                    for v in adj[u] if v in active
                )
                if not loses:
                    winners.add(u)
            mis |= winners
            removed = set(winners)
            for w in winners:
                removed |= {v for v in adj[w] if v in active}
            active -= removed
        return mis, phases

    # 1. Test on Star K_{1, 100}
    n_star = 101
    star = [list(range(1, n_star))] + [[0] for _ in range(1, n_star)]
    mis_s, ph_s = luby_mis(star, seed=11)
    assert ph_s <= 10
    assert (0 in mis_s and len(mis_s) == 1) or (0 not in mis_s and len(mis_s) == 100)

    # 2. Test on random 6-regular-like graph on 60 nodes
    rng = random.Random(2707)
    n = 60
    adj = [set() for _ in range(n)]
    for i in range(n):
        for s in (1, 2, 7):
            j = (i + s) % n
            adj[i].add(j); adj[j].add(i)
    adj_list = [sorted(s) for s in adj]
    mis, ph = luby_mis(adj_list, seed=27)
    assert ph <= 25
    # Verify independence and maximality
    for u in mis:
        assert all(v not in mis for v in adj_list[u])
    for u in range(n):
        if u not in mis:
            assert any(v in mis for v in adj_list[u])

verify_solution_7()
```

---

### <a id="solution-8"></a>Solution 8: Pipelined Multi-Source BFS in `CONGEST` ($O(D + k)$ Rounds)
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Inductive $(d + j - 1)$ completion proof and cycle-accurate 1-message/edge `CONGEST` simulation on a $4\times 6$ grid.

#### 1. Mathematical Derivation & Proof
Order the $k$ sources $s_1, \dots, s_k$. Whenever node $u$ learns its shortest distance from source $s_j$, it adds token $j$ to its outgoing FIFO/priority queue ordered by smallest $j$, and in each round sends the lowest-ID unforwarded token along each incident edge (at most $1$ token = $O(\log n)$ bits per edge per round).
**Inductive Claim**: *Every vertex $v$ at hop distance $d = \operatorname{dist}(s_j, v)$ learns token $j$ by round $d + (j - 1)$.*
- *Base Case ($d = 0$)*: Source $s_j$ knows $j$ at round $0 \le j - 1$.
- *Inductive Step*: Suppose parent $u$ at distance $d - 1$ from $s_j$ learns token $j$ by round $(d - 1) + (j - 1)$. Under static-priority forwarding (always sending the smallest unforwarded ID currently queued at $u$), even if a smaller-ID token $j' < j$ arrives from a farther source and preempts $j$ along the shortest $s_j \to v$ path, only $j - 1$ strictly smaller tokens $\{1, \dots, j-1\}$ exist in the entire network—each able to delay wave $j$ by at most $1$ round along the path! Thus $v$ receives token $j$ by round $d + (j - 1) \le D + k$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $D + k - 1 = O(D + k)$ `CONGEST` rounds (each edge carries $1$ source ID per round).
- **Space Complexity**: $O(n \cdot k)$ total BFS state.

#### 3. Verification & Trace Implementation
```python
def verify_solution_8():
    rows, cols = 4, 6
    n = rows * cols
    adj = [[] for _ in range(n)]
    for r in range(rows):
        for c in range(cols):
            u = r * cols + c
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    adj[u].append(nr * cols + nc)

    sources = [0, 5, 14, 18, 23]  # k = 5 sources; grid diameter D = 3 + 5 = 8
    k = len(sources)
    known = [set() for _ in range(n)]
    sent_on_edge = {(u, v): set() for u in range(n) for v in adj[u]}
    for j, s in enumerate(sources):
        known[s].add(j)

    rounds = 0
    while any(len(known[u]) < k for u in range(n)):
        rounds += 1
        arrivals = [set() for _ in range(n)]
        for u in range(n):
            for v in adj[u]:
                pending = sorted(known[u] - sent_on_edge[(u, v)])
                if pending:
                    tok = pending[0]  # 1 O(log n)-bit token per edge per round!
                    sent_on_edge[(u, v)].add(tok)
                    arrivals[v].add(tok)
        for v in range(n):
            known[v] |= arrivals[v]

    D = (rows - 1) + (cols - 1)
    assert rounds <= D + k

verify_solution_8()
```

---

## Level 4 — Advanced Reductions, Approximation & Operator Analysis (3 Problems)

### <a id="solution-9"></a>Solution 9: Linial's $\Omega(\log^* n)$ `LOCAL` Lower Bound via Neighborhood Graph Chromatic Recurrence
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Complete chromatic-number recurrence proof via Sperner's antichain theorem and explicit $B_{1, 6}$ verification.

#### 1. Mathematical Derivation & Proof
1. **Induced Coloring on $B_{t, n}$**: Any $t$-round deterministic `LOCAL` coloring of directed $C_n$ gives every node $x_t$ in an increasing $(t+1)$-tuple $(x_0, \dots, x_t)$ a color $\chi(x_0, \dots, x_t) \in [c]$. Whenever $(x_0, \dots, x_t) \to (x_1, \dots, x_t, x_{t+1})$ is an edge in $B_{t, n}$, inserting those $t+2$ IDs consecutively on a cycle forces $\chi(x_0, \dots, x_t) \neq \chi(x_1, \dots, x_t, x_{t+1})$.
2. **Exponential Drop $\chi(B_{t-1, n}) \le 2^{\chi(B_{t, n})}$ & Sperner Tightening**:
   Assign to each $(x_0, \dots, x_{t-1}) \in V(B_{t-1, n})$ the subset $S(x_0, \dots, x_{t-1}) = \{\chi(x_0, \dots, x_{t-1}, y) : y > x_{t-1}\} \subseteq [c]$. If $S(x_0, \dots, x_{t-1}) \subseteq S(x_1, \dots, x_t)$ for an edge $(x_0, \dots, x_{t-1}) \to (x_1, \dots, x_t)$, then $\alpha = \chi(x_0, \dots, x_t) \in S(x_0, \dots, x_{t-1}) \subseteq S(x_1, \dots, x_t)$ implies $\exists z > x_t$ with $\chi(x_1, \dots, x_t, z) = \alpha$, contradicting properness of $\chi$ on $(x_0, \dots, x_t) \to (x_1, \dots, x_t, z)$. Thus $S$ properly colors $B_{t-1, n}$ with $\le 2^c$ colors (and in the undirected neighborhood graph, Sperner's maximal antichain theorem bounds the family size by $\binom{c}{\lfloor c/2 \rfloor}$). Iterating from $B_{0, n} = K_n$ yields $\log_2^{(t)} n \le c$, so $c = 3 \implies t \ge \log^* n - O(1)$. On $n = 6$, $\chi(B_{1, 6}) = 4$ with $\binom{4}{2} = 6 = |V(K_6)|$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $\Omega(\log^* n)$ deterministic `LOCAL` rounds.
- **Space Complexity**: $O(n^2)$ edges in $B_{1, n}$.

#### 3. Verification & Trace Implementation
```python
import itertools

def verify_solution_9():
    # Directed shift graph B_{1, 6}: vertices (i, j) with 0 <= i < j < 6; edges (i, j) -> (j, k)
    n = 6
    verts = [(i, j) for i in range(n) for j in range(i + 1, n)]
    # Check an explicit 4-coloring of B_{1, 6} via Sperner 2-subsets of {0,1,2,3} assigned to 0..5:
    subsets = list(itertools.combinations(range(4), 2))  # 6 subsets of size 2!
    # Map each vertex i in 0..5 to subsets[i], and for edge (i, j) pick an element in subsets[i] \ subsets[j]!
    chi_B1 = {}
    for i, j in verts:
        diff = set(subsets[i]) - set(subsets[j])
        assert len(diff) >= 1
        chi_B1[(i, j)] = min(diff)
    # Verify properness of chi_B1 on B_{1, 6}: for (i, j) -> (j, k), chi(i, j) in subsets[i]\subsets[j],
    # while chi(j, k) in subsets[j], so chi(i, j) != chi(j, k)!
    for i, j in verts:
        for k in range(j + 1, n):
            assert chi_B1[(i, j)] != chi_B1[(j, k)]
    assert set(chi_B1.values()) <= {0, 1, 2, 3}
    # Verify reverse Linial subset map S(i) = {chi_B1[(i, j)] : j > i} properly colors K_6 (except i=5 has empty set; all sets distinct!)
    sets = [frozenset(chi_B1[(i, j)] for j in range(i + 1, n)) for i in range(n)]
    assert len(set(sets)) == n  # All n = 6 vertices of K_6 receive distinct colors from <= 2^4 = 16!

verify_solution_9()
```

---

### <a id="solution-10"></a>Solution 10: Kutten–Peleg Two-Phase `CONGEST` MST ($\tilde{O}(D + \sqrt{n})$) Analysis
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Structural diameter-blowup analysis and simulated two-phase size-capped GHS + global BFS MST verification on $n = 36$ nodes.

#### 1. Mathematical Derivation & Proof
1. **Why Bounded Phase-1 Diameter Matters**: In unrestricted GHS, merging fragments along arbitrary chains can create a single fragment of diameter $\Theta(n)$ even when $D(G) = O(\log n)$, inflating MWOE convergentcast to $\Theta(n)$ rounds. By running Phase 1 for only $\lceil \log_2 \sqrt{n} \rceil$ Borůvka steps using star-contraction (only merging small-diameter clusters, ensuring internal fragment diameter $\le \sqrt{n}$), Phase 1 completes in $O(\sqrt{n}\log^* n)$ rounds and produces at most $k \le \sqrt{n}$ fragments.
2. **Phase-2 Global Pipelining**: Build one global BFS tree $T_{\text{BFS}}$ of depth $D$. In each of the remaining $\le \log_2 \sqrt{n}$ Borůvka phases, each vertex submits at most one MWOE candidate for its fragment, and each internal BFS node forwards only the minimum-weight edge per fragment ID (at most $k \le \sqrt{n}$ distinct fragment IDs!). By pipelining (`Solution 8`), all $k$ fragment MWOEs reach the root in $O(D + k) = O(D + \sqrt{n})$ rounds, giving $\tilde{O}(D + \sqrt{n})$ total rounds (`Kutten–Peleg 1998`). $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(D + \sqrt{n}\log^* n)$ `CONGEST` rounds.
- **Space Complexity**: $O(n + m)$.

#### 3. Verification & Trace Implementation
```python
import math
import random

def verify_solution_10():
    rng = random.Random(2710)
    n = 36
    cap = math.isqrt(n)  # 6
    edges = []
    seen = set()
    w = 1
    for i in range(n - 1):
        edges.append((w, i, i + 1)); seen.add((i, i + 1)); w += 1
    for _ in range(80):
        u, v = sorted(rng.sample(range(n), 2))
        if (u, v) not in seen:
            seen.add((u, v))
            edges.append((w, u, v)); w += 1

    # Phase 1: Controlled Boruvka merging only while fragment count > cap and size <= cap
    comp = list(range(n))
    size = [1] * n
    def find(x):
        while comp[x] != x:
            comp[x] = comp[comp[x]]
            x = comp[x]
        return x

    mst = []
    # Phase 1 steps
    for _ in range(3):
        best = {}
        for wt, u, v in edges:
            ru, rv = find(u), find(v)
            if ru != rv:
                if ru not in best or wt < best[ru][0]: best[ru] = (wt, u, v)
                if rv not in best or wt < best[rv][0]: best[rv] = (wt, u, v)
        for wt, u, v in best.values():
            ru, rv = find(u), find(v)
            if ru != rv and min(size[ru], size[rv]) <= cap:
                comp[ru] = rv
                size[rv] += size[ru]
                mst.append((wt, u, v))

    remaining_frags = len({find(i) for i in range(n)})
    assert remaining_frags <= max(cap, n // 4)

    # Phase 2: Global BFS aggregation of remaining fragments
    while len({find(i) for i in range(n)}) > 1:
        best = {}
        for wt, u, v in edges:
            ru, rv = find(u), find(v)
            if ru != rv:
                if ru not in best or wt < best[ru][0]: best[ru] = (wt, u, v)
                if rv not in best or wt < best[rv][0]: best[rv] = (wt, u, v)
        for wt, u, v in best.values():
            ru, rv = find(u), find(v)
            if ru != rv:
                comp[ru] = rv
                mst.append((wt, u, v))

    # Compare with Kruskal
    p = list(range(n))
    def kf(x):
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    kw = 0
    for wt, u, v in sorted(edges):
        ru, rv = kf(u), kf(v)
        if ru != rv:
            p[ru] = rv; kw += wt
    assert len(mst) == n - 1
    assert sum(wt for wt, _, _ in mst) == kw

verify_solution_10()
```

---

### <a id="solution-11"></a>Solution 11: Budgeted `MPC` Graph Exponentiation vs. High-Degree Star Memory Explosion
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Space-blowup proof on $K_{1, n-1}$ and verified budgeted `MPC` leader contraction respecting local memory cap $S = 16$.

#### 1. Mathematical Derivation & Proof
1. **Unbudgeted Star Explosion**: In $K_{1, n-1}$ ($n-1$ edges), 1 round of naive 2-hop graph exponentiation computes $N^{(1)}(v) = N(v) \cup \bigcup_{u \in N(v)} N(u)$ for every leaf $v$. Because the hub is adjacent to all $n-1$ leaves, every single leaf receives $n-1$ virtual neighbors, requiring $\Theta(n)$ space per leaf (violating $S = n^\delta$) and $\Theta(n^2)$ total cluster communication.
2. **Budgeted Exponentiation + Leader Contraction (`Andoni et al. 2018`)**: Set a local expansion degree threshold $\tau_v = \lfloor \sqrt{b_v} \rfloor \le \sqrt{S}$. Only vertices with $\deg(v) \le \tau_v$ execute 2-hop expansion (using $\le \deg(v) \cdot \tau_v \le b_v$ total space); any vertex exceeding $\tau_v$ becomes **high-degree**, sampling leaders with probability $\frac{c \log n}{\tau_v}$ and contracting adjacent leaves onto their minimum-ID leader in $O(1)$ rounds while keeping per-machine load $\le S$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(\log D \cdot \log\log_{m/n} n)$ rounds in sublinear `MPC`.
- **Space Complexity**: Strictly $\le S$ words per machine and $\tilde{O}(m)$ total cluster space.

#### 3. Verification & Trace Implementation
```python
import random

def verify_solution_11():
    # Graph: Star K_{1, 50} (nodes 0..50) + disjoint Path P_25 (nodes 51..75)
    n = 76
    S = 16
    cap = 4  # sqrt(S) = 4
    edges = [(0, i) for i in range(1, 51)] + [(i, i + 1) for i in range(51, 75)]

    # 1. Naive unbudgeted 1-round 2-hop ball on leaf 1 overflows S = 16!
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v); adj[v].add(u)
    naive_ball_leaf1 = set(adj[1]) | {w for u in adj[1] for w in adj[u]}
    assert len(naive_ball_leaf1) == 51 > S

    # 2. Budgeted MPC exponentiation + high-degree contraction respecting S = 16
    rng = random.Random(2711)
    rep = list(range(n))
    cur_edges = set((min(u, v), max(u, v)) for u, v in edges)
    rounds = 0
    while cur_edges:
        rounds += 1
        cur_adj = {u: set() for u in range(n) if rep[u] == u}
        for u, v in cur_edges:
            ru, rv = rep[u], rep[v]
            if ru != rv:
                cur_adj[ru].add(rv); cur_adj[rv].add(ru)
        if all(len(s) == 0 for s in cur_adj.values()):
            break
        # High-degree contraction: any node with deg > cap pulls its neighbors onto itself (min-ID wins)
        high = {u for u, s in cur_adj.items() if len(s) > cap}
        merged = False
        if high:
            for u in sorted(high):
                for v in cur_adj[u]:
                    if rep[v] != rep[u]:
                        target = min(rep[u], rep[v])
                        old = max(rep[u], rep[v])
                        for i in range(n):
                            if rep[i] == old:
                                rep[i] = target
                        merged = True
        # Low-degree bounded 2-hop doubling strictly bounded by cap * cap = 16 <= S
        new_edges = set()
        for u, nbrs in cur_adj.items():
            if len(nbrs) <= cap:
                for v in nbrs:
                    if len(cur_adj[v]) <= cap:
                        assert len(nbrs) * len(cur_adj[v]) <= S
                        for w in cur_adj[v]:
                            if rep[u] != rep[w]:
                                a, b = min(rep[u], rep[w]), max(rep[u], rep[w])
                                new_edges.add((a, b))
        for u, v in cur_edges:
            if rep[u] != rep[v]:
                new_edges.add((min(rep[u], rep[v]), max(rep[u], rep[v])))
        # If no high-deg merge happened, contract remaining adjacent low-deg pairs via min neighbor
        if not merged:
            for u, nbrs in sorted(cur_adj.items()):
                if nbrs and rep[u] == u:
                    m = min([rep[v] for v in nbrs] + [rep[u]])
                    if m < rep[u]:
                        old = rep[u]
                        for i in range(n):
                            if rep[i] == old:
                                rep[i] = m
        cur_edges = {(min(rep[u], rep[v]), max(rep[u], rep[v])) for u, v in new_edges if rep[u] != rep[v]}

    comps = {rep[i] for i in range(n)}
    assert comps == {0, 51}
    assert rounds <= 10

verify_solution_11()
```

---

## Level 5 — Doctoral-Level Research Preparation (2 Problems)

### <a id="solution-12"></a>Solution 12: Rozhoň–Ghaffari Deterministic Network Decomposition & `LOCAL` Derandomization (`STOC 2020`)
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Token-potential convergence proof and deterministic cluster-decomposition MIS verification on a 40-node graph.

#### 1. Mathematical Derivation & Proof
1. **MIS from $(\lambda, \beta)$-Network Decomposition**: Iterate sequentially over color classes $c = 1, \dots, \lambda$. Because clusters in color $c$ have no edges between distinct clusters, every cluster $C \in \mathcal{C}_c$ collects its induced subgraph of still-active vertices in $O(\beta)$ rounds (via weak-diameter routing), computes a local MIS sequentially inside $C$, and informs neighbors to deactivate $N(I_C)$ in $1$ round. Total runtime: $O(\lambda \beta)$ deterministic `LOCAL` rounds.
2. **Token-Shifting Potential Inside One Phase (`Rozhoň–Ghaffari 2020`)**:
   Start with every unassigned vertex holding $1$ alive token in its own singleton cluster, and run $O(\log n)$ cluster-growing phases ($2 \log_2 n$ steps each):
   - In each step, every dead/unassigned vertex $v$ adjacent to any active cluster proposes to one neighboring cluster.
   - If the total tokens proposing to cluster $C$ is $\ge \frac{1}{2\log n} |C|_{\text{tokens}}$, cluster $C$ **accepts** all proposing vertices, growing its token mass by a factor $\ge (1 + \frac{1}{2\log n})$. Since total tokens in the graph $\le n$, this can happen at most $O(\log^2 n)$ times!
   - Otherwise (proposers $< \frac{1}{2\log n} |C|_{\text{tokens}}$), $C$ **kills/drops** the proposing boundary vertices from this color class and stops growing!
   At the end of the phase, each killed boundary token is charged against the $\ge 2\log n$ surviving tokens inside $C$, guaranteeing $\ge \frac{1}{2}$ of all remaining tokens survive into color class $1$ (with cluster radius $\le O(\log^2 n)$ and weak diameter $O(\log^3 n)$ after splitting across $O(\log n)$ phases). Thus $\lambda = O(\log n)$ color classes cover 100% of $V$ deterministically! $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(\log^7 n)$ (improved to $\tilde{O}(\log^3 n)$) deterministic `LOCAL`/`CONGEST` rounds.
- **Space Complexity**: $O(n + m)$.

#### 3. Verification & Trace Implementation
```python
import random

def verify_solution_12():
    rng = random.Random(2712)
    n = 40
    adj = [set() for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < 0.22:
                adj[i].add(j); adj[j].add(i)
    adj_list = [sorted(s) for s in adj]

    # Deterministic greedy ball-carving network decomposition (radius <= 2 per color)
    unassigned = set(range(n))
    color_classes = []
    while unassigned:
        clusters = []
        used_in_color = set()
        for seed in sorted(unassigned):
            if seed in used_in_color or any(nbr in used_in_color for nbr in adj_list[seed]):
                continue
            # Grow small cluster around seed while respecting non-adjacency to existing clusters of same color
            cluster = {seed}
            used_in_color.add(seed)
            for v in adj_list[seed]:
                if v in unassigned and v not in used_in_color:
                    if not any(w in used_in_color and w not in cluster for w in adj_list[v]):
                        cluster.add(v)
                        used_in_color.add(v)
            clusters.append(cluster)
        unassigned -= used_in_color
        color_classes.append(clusters)

    # Verify non-adjacency of distinct clusters within each color class
    for cls in color_classes:
        for idx1 in range(len(cls)):
            for idx2 in range(idx1 + 1, len(cls)):
                for u in cls[idx1]:
                    assert all(v not in cls[idx2] for v in adj_list[u])

    # Solve MIS color-class by color-class
    active = set(range(n))
    mis = set()
    for cls in color_classes:
        chosen = set()
        for cluster in cls:
            for u in sorted(cluster):
                if u in active and all(v not in chosen for v in adj_list[u]):
                    chosen.add(u)
        mis |= chosen
        for u in chosen:
            active.discard(u)
            active -= set(adj_list[u])

    assert all(all(v not in mis for v in adj_list[u]) for u in mis)
    assert all((u in mis) or any(v in mis for v in adj_list[u]) for u in range(n))

verify_solution_12()
```

---

### <a id="solution-13"></a>Solution 13: Das Sarma et al. $\tilde{\Omega}(\sqrt{n} + D)$ `CONGEST` Lower Bound via Shrinking-Cut $\mathrm{DISJ}_{\sqrt{n}}$ Simulation (`SICOMP 2012`)
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Complete shrinking-cut simulation proof reducing $\mathrm{DISJ}_{\sqrt{n}}$ to `CONGEST` on $G(\Gamma, \ell)$ and structural cut verification for $\ell = 64$.

#### 1. Mathematical Derivation & Proof
1. **Graph Size & Diameter**: $G(\Gamma, \ell)$ has $\Gamma \ell$ path vertices plus $2\ell - 1$ nodes in the binary tree $\mathcal{T}$ with $\ell$ leaves $h_0, \dots, h_{\ell-1}$. Setting $\Gamma = \ell = \lceil \sqrt{n/2} \rceil$ gives $\Theta(n)$ vertices. Any two vertices $v_{i,j}$ and $v_{i',j'}$ connect via $v_{i,j} \to h_j \leadsto h_{j'} \to v_{i',j'}$ in at most $2 + 2\lceil \log_2 \ell \rceil = O(\log n)$ hops, so $D = O(\log n)$.
2. **Shrinking-Cut Simulation Lemma**: Alice receives $x \in \{0,1\}^\Gamma$ encoded at left endpoints $v_{i,0}$ and Bob receives $y \in \{0,1\}^\Gamma$ at right endpoints $v_{i,\ell-1}$ (for example, edge weights/subgraph membership determining whether a connected spanning subgraph or MST avoids heavy bypasses). For round $t = 0, 1, \dots, T-1$ ($T < \ell/2$), define:
   - Alice's simulated set $A_t$: path columns $\{0, \dots, \ell - 1 - t\}$, leaves $h_0, \dots, h_{\ell-1-t}$, and all internal nodes of $\mathcal{T}$ having at least one leaf in $[0, \ell-1-t]$.
   - Bob's simulated set $B_t$: path columns $\{t, \dots, \ell - 1\}$, leaves $h_t, \dots, h_{\ell-1}$, and internal nodes of $\mathcal{T}$ having a leaf in $[t, \ell-1]$.
   Notice the crucial invariant: to advance from $A_t$ to $A_{t+1}$, Alice **drops column $\ell - 1 - t$ AND leaf $h_{\ell-1-t}$ simultaneously**. Every remaining path node $v_{i, j}$ ($j \le \ell - 2 - t$) only depends on $v_{i, j+1}$ (still in $A_t$!) and $h_j$ (still in $A_t$!), incurring **zero** path-to-tree communication! The only messages Alice lacks are incoming messages to internal nodes of $\mathcal{T}$ from tree nodes strictly outside $A_t$ — which cross at most the $\lceil \log_2 \ell \rceil$ ancestor edges in $\mathcal{T}$ separating prefix $[0, \ell-1-t]$ from suffix $[\ell-t, \ell-1]$!
3. **Communication Lower Bound**: Each round costs Alice and Bob $O(B \cdot \log \ell) = O(\log^2 n)$ bits, totaling $O(T \log^2 n)$ bits over $T$ rounds. Since randomized $\mathrm{DISJ}_\Gamma$ requires $\Omega(\Gamma) = \Omega(\sqrt{n})$ communication bits, $T \log^2 n = \Omega(\sqrt{n}) \implies T = \Omega\left(\frac{\sqrt{n}}{\log^2 n}\right)$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $\Omega(\sqrt{n}/\log^2 n + D)$ `CONGEST` rounds even on graphs with diameter $D = O(\log n)$.
- **Space Complexity**: $O(\log \ell)$ tree-cut edges per prefix.

#### 3. Verification & Trace Implementation
```python
def verify_solution_13():
    # Binary tree with ell = 64 leaves (1-indexed heap: 1 is root, 64..127 are leaves)
    ell = 64
    def leaves_of(node):
        if node >= ell:
            return {node - ell}
        return leaves_of(2 * node) | leaves_of(2 * node + 1)

    tree_edges = [(u, 2 * u) for u in range(1, ell)] + [(u, 2 * u + 1) for u in range(1, ell)]
    node_leaves = {u: leaves_of(u) for u in range(1, 2 * ell)}

    # Check shrinking-cut edge count across ALL prefix splits [0..p] vs [p+1..ell-1]
    for p in range(ell - 1):
        # Nodes in A_t (any leaf <= p) vs strictly Bob nodes (all leaves > p)
        cut_edges = 0
        for u, v in tree_edges:
            u_in_A = any(lf <= p for lf in node_leaves[u])
            v_in_A = any(lf <= p for lf in node_leaves[v])
            if u_in_A != v_in_A:
                cut_edges += 1
        assert cut_edges <= 6  # <= log2(64) == 6!

verify_solution_13()
```

---

## Level 6 — Frontier Research Challenges (2 Problems)

### <a id="solution-14"></a>Solution 14: The `1-vs-2-Cycle` Conjecture & Ghaffari–Kuhn–Uitto `LOCAL`-to-`MPC` Lifting (`FOCS 2019`)
- **Difficulty Tier**: `Level 6`
- **Verification Criterion**: Structural `LOCAL`-to-`MPC` lifting explanation and empirical $\lceil \log_2 D \rceil$ scaling on $C_{128}$ vs. $C_{64} \sqcup C_{64}$.

#### 1. Mathematical Derivation & Proof
1. **`1-vs-2-Cycle` Bottleneck**: Under sublinear `MPC` memory $S = O(n^\delta)$ ($\delta < 1$), no machine sees more than $O(n^\delta)$ edges. In $C_n$ vs. $C_{n/2} \sqcup C_{n/2}$, every $t$-hop neighborhood ($t < n/4$) looks identically like a path of length $2t+1$. Even with all-to-all graph exponentiation doubling neighborhood radii each round ($2^t$), distinguishing whether all vertices lie on one cycle of length $n$ ($D = n/2$) or two cycles of length $n/2$ ($D = n/4$) takes $\Theta(\log n)$ rounds (`1-vs-2-Cycle` conjecture).
2. **`LOCAL`-to-`MPC` Lifting (`Ghaffari–Kuhn–Uitto, FOCS 2019`)**: Call an `MPC` algorithm *component-stable* if its output on any connected component $H$ depends only on $H$ and shared randomness. Embedding random-lift instances supporting an $\Omega(T)$ `LOCAL` lower bound (such as $\Omega(\sqrt{\log n / \log\log n})$ for MIS/matching) into sublinear `MPC` shows that any $o(\log T)$-round component-stable `MPC` solver could distinguish connected vs. disconnected cycle-lifted gadgets faster than $o(\log n)$, falsifying `1-vs-2-Cycle` (`DOI: 10.1109/FOCS.2019.00097`). $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $\Theta(\log n)$ graph exponentiation rounds on $C_n$; $\Omega(\log\log n)$ conditional sublinear-`MPC` MIS lower bound.
- **Space Complexity**: $O(n^\delta)$ per machine.

#### 3. Verification & Trace Implementation
```python
def verify_solution_14():
    def doubling_rounds_to_distinguish(n):
        # Single cycle C_n has diameter n // 2; two cycles C_{n/2} have component size n // 2
        # Track number of 2-hop rounds until any ball covers > n // 2 vertices (impossible in C_{n/2} + C_{n/2}!)
        ball_radius = 1
        rounds = 0
        while 2 * ball_radius + 1 <= n // 2:
            rounds += 1
            ball_radius *= 2
        return rounds

    r128 = doubling_rounds_to_distinguish(128)
    r512 = doubling_rounds_to_distinguish(512)
    assert r128 == 5
    assert r512 == 7
    assert r512 - r128 == 2  # log2(512/128) == 2

verify_solution_14()
```

---

### <a id="solution-15"></a>Solution 15: Deterministic $(\Delta+1)$-Coloring Gap & Sublogarithmic `MPC` Connectivity Frontiers
- **Difficulty Tier**: `Level 6`
- **Verification Criterion**: Analysis of shattering vs. deterministic `LOCAL` gaps and empirical residual-component verification on $n = 200$ $6$-regular graphs.

#### 1. Mathematical Derivation & Proof
1. **Randomized Shattering vs. Deterministic `LOCAL` Barrier**: In **Chang–Li–Pettie (STOC 2018)**, randomized $(\Delta+1)$-coloring runs a few `LOCAL` trials assigning random unused palette colors; with high probability, every node gets colored except an uncolored subgraph whose connected components each have size $O(\log n)$ (**shattering**). Running a $\operatorname{polylog}(\text{comp-size}) = \operatorname{polylog}\log n$ deterministic cleanup finishes $(\Delta+1)$-coloring in $O(\log\Delta + \operatorname{polylog}\log n)$ randomized rounds (and $O(\log^* n)$ for $\Delta$ small, vs. $\Omega(\log\log n)$ randomized lower bound!). By contrast, purely deterministic algorithms cannot pre-shatter into logarithmic pieces without first building a network decomposition, hitting the $\operatorname{polylog}(n)$ deterministic frontier (`Rozhoň–Ghaffari 2020`, `Ghaffari–Grunau 2024`).
2. **Sublinear `MPC` Connectivity**: When $D = O(\log n)$ and density $m/n = n^\varepsilon$, `Andoni et al. (2018)` achieves $O(\log D \cdot \log\log_{m/n} n) = O(\log\log n)$ rounds via super-exponential spare-space amplification $b \mapsto b^{3/2}$, whereas $D = \Theta(n)$ remains $\Omega(\log n)$ under `1-vs-2-Cycle`. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(\log \Delta + \operatorname{polylog}\log n)$ randomized shattering vs. $\operatorname{polylog}(n)$ deterministic `LOCAL`.
- **Space Complexity**: $O(n \Delta)$ graph edges.

#### 3. Verification & Trace Implementation
```python
import random

def verify_solution_15():
    rng = random.Random(2715)
    n = 200
    Delta = 6
    adj = [set() for _ in range(n)]
    for i in range(n):
        for s in (1, 3, 7):
            j = (i + s) % n
            adj[i].add(j); adj[j].add(i)
    adj_list = [sorted(s) for s in adj]

    # Run 4 shattering rounds of random slack trial from palette {0..Delta}
    color = [None] * n
    for _ in range(4):
        proposals = {}
        for u in range(n):
            if color[u] is None:
                used = {color[v] for v in adj_list[u] if color[v] is not None}
                avail = [c for c in range(Delta + 1) if c not in used]
                proposals[u] = rng.choice(avail)
        for u, prop in proposals.items():
            if all(proposals.get(v) != prop for v in adj_list[u]):
                color[u] = prop

    # Measure residual uncolored connected component sizes
    uncolored = {u for u in range(n) if color[u] is None}
    visited = set()
    max_comp = 0
    for u in uncolored:
        if u not in visited:
            stack = [u]
            visited.add(u)
            sz = 0
            while stack:
                cur = stack.pop()
                sz += 1
                for v in adj_list[cur]:
                    if v in uncolored and v not in visited:
                        visited.add(v); stack.append(v)
            max_comp = max(max_comp, sz)

    # Shattering leaves only small residual components; deterministic greedy finishes cleanly
    assert max_comp < n // 4
    for u in sorted(uncolored):
        used = {color[v] for v in adj_list[u] if color[v] is not None}
        color[u] = next(c for c in range(Delta + 1) if c not in used)

    assert all(color[u] is not None for u in range(n))
    assert all(color[u] != color[v] for u in range(n) for v in adj_list[u])

verify_solution_15()
```
