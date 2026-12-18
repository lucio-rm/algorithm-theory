# Reductions and Complexity — Complete Solutions (`solutions.md`)

**Module**: `01.07` — Reductions and Computational Complexity  
**Companion Problem Set**: [`problems.md`](problems.md)  
**Distribution**: Level 0 (1), Level 1 (1), Level 2 (5), Level 4 (5), Level 5 (3). Total = 15 exercises.

---

## Level 0 — Foundational Mechanics & Traces

### Solution 1: 2-SAT Implication Graph and SCC Assignment Trace

#### 1. Implication Graph Construction
The formula has $n = 4$ variables and $m = 6$ clauses:
1. $(x_1 \lor x_2) \iff (\neg x_1 \implies x_2)$ and $(\neg x_2 \implies x_1)$.
2. $(\neg x_1 \lor x_3) \iff (x_1 \implies x_3)$ and $(\neg x_3 \implies \neg x_1)$.
3. $(\neg x_2 \lor \neg x_3) \iff (x_2 \implies \neg x_3)$ and $(x_3 \implies \neg x_2)$.
4. $(x_2 \lor x_4) \iff (\neg x_2 \implies x_4)$ and $(\neg x_4 \implies x_2)$.
5. $(\neg x_4 \lor \neg x_1) \iff (x_4 \implies \neg x_1)$ and $(x_1 \implies \neg x_4)$.
6. $(x_1 \lor \neg x_3) \iff (\neg x_1 \implies \neg x_3)$ and $(x_3 \implies x_1)$.

Directed edges of $G_\Phi$:
- From $x_1$: $\to x_3$, $\to \neg x_4$.
- From $\neg x_1$: $\to x_2$, $\to \neg x_3$.
- From $x_2$: $\to \neg x_3$.
- From $\neg x_2$: $\to x_1$, $\to x_4$.
- From $x_3$: $\to \neg x_2$, $\to x_1$.
- From $\neg x_3$: $\to \neg x_1$.
- From $x_4$: $\to \neg x_1$.
- From $\neg x_4$: $\to x_2$.

#### 2. Strongly Connected Components (SCCs)
Tracing directed paths:
- Notice $x_1 \to x_3 \to x_1$, so $\{x_1, x_3\}$ form a cycle.
- Furthermore, $x_3 \to \neg x_2$, and $\neg x_2 \to x_1$.
- Thus, $x_1 \to x_3 \to \neg x_2 \to x_1$ forms a directed cycle: $C_A = \{x_1, x_3, \neg x_2\}$.
- By contrapositive symmetry, the negations must form an inverted SCC:
  From $\neg x_3 \to \neg x_1$ and $\neg x_1 \to x_2 \to \neg x_3 \implies C_B = \{\neg x_1, \neg x_3, x_2\}$.
- Now check $x_4$ and $\neg x_4$:
  - From $x_4 \to \neg x_1 \in C_B$.
  - From $\neg x_4 \to x_2 \in C_B$.
  - From $x_1 \in C_A \to \neg x_4$.
  - From $\neg x_2 \in C_A \to x_4$.
  Thus $\{x_4\}$ and $\{\neg x_4\}$ are singletons.

SCC partition:
- $\text{SCC}_1 = \{ \neg x_4 \}$
- $\text{SCC}_2 = \{ x_4 \}$
- $\text{SCC}_A = \{ x_1, x_3, \neg x_2 \}$
- $\text{SCC}_B = \{ \neg x_1, \neg x_3, x_2 \}$

#### 3. Satisfiability and Assignment
- For all variables $i \in \{1, 2, 3, 4\}$, variable $x_i$ and its negation $\neg x_i$ lie in completely separate SCCs:
  - $x_1 \in C_A, \neg x_1 \in C_B$ ($C_A \neq C_B$).
  - $x_2 \in C_B, \neg x_2 \in C_A$ ($C_A \neq C_B$).
  - $x_3 \in C_A, \neg x_3 \in C_B$ ($C_A \neq C_B$).
  - $x_4 \in \text{SCC}_2, \neg x_4 \in \text{SCC}_1$ ($\text{SCC}_1 \neq \text{SCC}_2$).
- Therefore, the formula $\Phi$ is **SATISFIABLE**.
- To extract a valid assignment, assign True to literals in topological sinks:
  The condensation DAG has sources in $C_A$ and sinks in $C_B$.
  Thus, $C_B$ is topologically downstream of $C_A$.
  Therefore, we set all literals in $C_B$ to True:
  $$\neg x_1 = \text{True} \implies x_1 = \text{False}$$
  $$\neg x_3 = \text{True} \implies x_3 = \text{False}$$
  $$x_2 = \text{True} \implies x_2 = \text{True}$$
  Setting $x_4 = \text{True}$ satisfies clause 4 $(x_2 \lor x_4)$ and clause 5 $(\neg x_4 \lor \neg x_1)$.
  **Satisfying assignment**: $(x_1, x_2, x_3, x_4) = (\text{False}, \text{True}, \text{False}, \text{True})$. $\blacksquare$

```python
def verify_2sat_implication_scc() -> None:
    # Clauses on x1..x4 represented as (lit_a, lit_b) where literal i>0 is x_i, i<0 is ~x_|i|
    clauses = [(1, 2), (-1, 3), (-2, -3), (2, 4), (-4, -1), (1, -3)]
    lits = [1, -1, 2, -2, 3, -3, 4, -4]
    adj: dict[int, list[int]] = {l: [] for l in lits}
    for a, b in clauses:
        adj[-a].append(b)
        adj[-b].append(a)

    # Tarjan's SCC algorithm
    idx = 0
    indices: dict[int, int] = {}
    lowlink: dict[int, int] = {}
    stack: list[int] = []
    on_stack: set[int] = set()
    sccs: list[list[int]] = []

    def strongconnect(v: int) -> None:
        nonlocal idx
        indices[v] = lowlink[v] = idx
        idx += 1
        stack.append(v)
        on_stack.add(v)
        for w in adj[v]:
            if w not in indices:
                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif w in on_stack:
                lowlink[v] = min(lowlink[v], indices[w])
        if lowlink[v] == indices[v]:
            comp = []
            while True:
                w = stack.pop()
                on_stack.remove(w)
                comp.append(w)
                if w == v:
                    break
            sccs.append(comp)

    for l in lits:
        if l not in indices:
            strongconnect(l)

    comp_id = {l: cid for cid, comp in enumerate(sccs) for l in comp}
    for v in [1, 2, 3, 4]:
        assert comp_id[v] != comp_id[-v]
    # Tarjan outputs SCCs in reverse topological order (sinks first): x_v is True iff comp_id[v] < comp_id[-v]
    assign = {v: comp_id[v] < comp_id[-v] for v in [1, 2, 3, 4]}
    assert all(
        (assign[abs(a)] if a > 0 else not assign[abs(a)])
        or (assign[abs(b)] if b > 0 else not assign[abs(b)])
        for a, b in clauses
    )

if __name__ == "__main__":
    verify_2sat_implication_scc()
```

---

## Level 1 — Standard Baseline Implementation & Verifiers

### Solution 2: Polynomial-Time Certificate Verification across Diverse NP Domains

#### 1. Subset Sum
- **Certificate $u$**: A list of indices $I \subseteq \{1, \dots, n\}$ of selected elements.
- **Verification Algorithm $V(S, W, I)$**:
  1. Verify that all elements in $I$ are distinct and lie in $\{1, \dots, n\}$.
  2. Compute $T = \sum_{i \in I} S[i]$.
  3. Accept if and only if $T = W$.
- **Verification Time**: Summing $|I| \le n$ integers of bit-length $L$ takes $O(n L)$ bit operations, which is strictly linear in input size $O(|x|)$.

#### 2. Hamiltonian Cycle
- **Certificate $u$**: An ordered sequence of $n$ vertices $C = (v_1, v_2, \dots, v_n)$.
- **Verification Algorithm $V(G, C)$**:
  1. Check that $|C| = n$.
  2. Check that all elements in $C$ are distinct (e.g., using a boolean visited array of size $n$).
  3. For every $i \in \{1, \dots, n-1\}$, check that $(v_i, v_{i+1}) \in E$.
  4. Check that $(v_n, v_1) \in E$.
  5. Accept if all checks pass.
- **Verification Time**: $O(n)$ with adjacency matrix or hash set lookup, $O(|V| + |E|)$ with adjacency list. Strictly polynomial.

#### 3. 3-Dimensional Matching (3DM)
- **Certificate $u$**: A subset of triples $M \subseteq T$ of size $n$.
- **Verification Algorithm $V((X, Y, Z, T), M)$**:
  1. Verify $|M| = n$.
  2. Initialize three boolean tracking arrays/hash sets of size $n$: $\text{seen}_X, \text{seen}_Y, \text{seen}_Z$.
  3. For each triple $(x, y, z) \in M$:
     - Check $(x, y, z) \in T$.
     - If $x \in \text{seen}_X$ or $y \in \text{seen}_Y$ or $z \in \text{seen}_Z$, reject.
     - Add $x, y, z$ to their respective sets.
  4. Accept if all $n$ triples process without conflict and all elements of $X, Y, Z$ are marked.
- **Verification Time**: $O(n)$ steps after $O(|T|)$ setup: $O(|T| + n)$ time. $\blacksquare$

```python
def verify_np_verifiers() -> None:
    def verify_subset_sum(S: list[int], W: int, idx_cert: list[int]) -> bool:
        return len(set(idx_cert)) == len(idx_cert) and all(0 <= i < len(S) for i in idx_cert) and sum(S[i] for i in idx_cert) == W

    def verify_ham_cycle(n: int, edges: set[tuple[int, int]], cert: list[int]) -> bool:
        if len(cert) != n or len(set(cert)) != n:
            return False
        return all(((cert[i], cert[(i + 1) % n]) in edges or (cert[(i + 1) % n], cert[i]) in edges) for i in range(n))

    def verify_3dm(n: int, triples: set[tuple[int, int, int]], cert: list[tuple[int, int, int]]) -> bool:
        if len(cert) != n or any(t not in triples for t in cert):
            return False
        return len({t[0] for t in cert}) == len({t[1] for t in cert}) == len({t[2] for t in cert}) == n

    assert verify_subset_sum([3, 7, 1, 8, 4], 12, [1, 2, 4])
    assert not verify_subset_sum([3, 7, 1, 8, 4], 12, [1, 1])
    edges = {(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)}
    assert verify_ham_cycle(4, edges, [0, 1, 2, 3])
    assert not verify_ham_cycle(4, edges, [0, 2, 1, 3])
    triples = {(0, 0, 0), (1, 1, 1), (0, 1, 0)}
    assert verify_3dm(2, triples, [(0, 0, 0), (1, 1, 1)])
    assert not verify_3dm(2, triples, [(0, 0, 0), (0, 1, 0)])

if __name__ == "__main__":
    verify_np_verifiers()
```

---

## Level 2 — Structural Variants & Core Problem Solving

### Solution 3: The Direction Fallacy and Trivial Reductions

#### 1. Validity of the Reduction
Given 2-CNF formula $\Phi$, the map $f$ replaces each clause $(u \lor v)$ with $(u \lor v \lor v)$.
By idempotent law of boolean logic:
$$(u \lor v \lor v) \equiv (u \lor v)$$
Hence any assignment satisfies $\Phi$ if and only if it satisfies $f(\Phi)$. The transformation runs in linear time $O(|\Phi|)$. Thus $f$ is a mathematically valid Karp reduction: $\text{2-SAT} \le_P \text{3-SAT}$.

#### 2. Does this prove 3-SAT is in P?
**No**. A reduction $A \le_P B$ shows that $A$ is at most as hard as $B$ (or that $B$ is at least as hard as $A$). Knowing that $A \in \mathbf{P}$ provides an upper bound on $A$, but provides no upper bound whatsoever on $B$.

#### 3. Does this prove 2-SAT is NP-complete?
**No**. To prove 2-SAT is NP-complete, one must reduce a *known NP-complete problem* to 2-SAT ($\text{3-SAT} \le_P \text{2-SAT}$). The proposed reduction goes the opposite way ($\text{2-SAT} \le_P \text{3-SAT}$).

#### 4. Consequence if 3-SAT $\le_P$ 2-SAT
If a polynomial-time reduction $g: \text{3-SAT} \to \text{2-SAT}$ existed, then every 3-SAT instance could be converted in poly-time to 2-SAT and solved in linear time $O(V + E)$ by the SCC algorithm. Because 3-SAT is NP-complete, this would imply that every problem in $\mathbf{NP}$ can be solved in polynomial time: it would prove $\mathbf{P} = \mathbf{NP}$. $\blacksquare$

---

### Solution 4: Exact-3-SAT from General SAT via Clause Splitting

Let $C$ be a clause in a general SAT formula. We construct an equivalent set of clauses where each clause has exactly 3 distinct literals by introducing private auxiliary variables:

1. **Clause of length 1**: $C = (l_1)$.
   Introduce two new auxiliary variables $y_1, y_2$. Replace $(l_1)$ with the 4 clauses:
   $$(l_1 \lor y_1 \lor y_2) \land (l_1 \lor y_1 \lor \neg y_2) \land (l_1 \lor \neg y_1 \lor y_2) \land (l_1 \lor \neg y_1 \lor \neg y_2)$$
   If $l_1 = \text{True}$, all 4 clauses are immediately satisfied. If $l_1 = \text{False}$, the 4 clauses require $(y_1 \lor y_2) \land (y_1 \lor \neg y_2) \land (\neg y_1 \lor y_2) \land (\neg y_1 \lor \neg y_2)$, which is unsatisfiable. Hence the conjunction is satisfiable iff $l_1 = \text{True}$.

2. **Clause of length 2**: $C = (l_1 \lor l_2)$.
   Introduce one new auxiliary variable $y$. Replace $(l_1 \lor l_2)$ with the 2 clauses:
   $$(l_1 \lor l_2 \lor y) \land (l_1 \lor l_2 \lor \neg y)$$
   Since either $y$ or $\neg y$ is False, $(l_1 \lor l_2)$ must be True to satisfy both clauses.

3. **Clause of length $k \ge 4$**: $C = (l_1 \lor l_2 \lor \dots \lor l_k)$.
   Introduce $k - 3$ auxiliary variables $y_1, y_2, \dots, y_{k-3}$. Replace $C$ with $k - 2$ clauses of length 3:
   $$(l_1 \lor l_2 \lor y_1) \land (\neg y_1 \lor l_3 \lor y_2) \land (\neg y_2 \lor l_4 \lor y_3) \land \dots \land (\neg y_{k-3} \lor l_{k-1} \lor l_k)$$
   If at least one $l_i$ is True, we can satisfy the chain by setting $y_j = \text{True}$ for $j < i$ and $y_j = \text{False}$ for $j \ge i$. If all $l_i$ are False, the chain becomes $y_1 \land (\neg y_1 \lor y_2) \land \dots \land \neg y_{k-3}$, which forces $y_1 \implies y_2 \implies \dots \implies y_{k-3} \implies \text{False}$, impossible.

Since each clause is replaced by at most $O(k)$ clauses and $O(k)$ variables, the reduction runs in $O(|x|)$ time and preserves satisfiability. $\blacksquare$

```python
import itertools

def verify_clause_splitting_e3sat() -> None:
    def split_clause(lits: list[int], next_aux: int) -> tuple[list[tuple[int, int, int]], int]:
        if len(lits) == 1:
            a, y1, y2 = lits[0], next_aux, next_aux + 1
            return [(a, y1, y2), (a, y1, -y2), (a, -y1, y2), (a, -y1, -y2)], next_aux + 2
        if len(lits) == 2:
            a, b, y = lits[0], lits[1], next_aux
            return [(a, b, y), (a, b, -y)], next_aux + 1
        if len(lits) == 3:
            return [(lits[0], lits[1], lits[2])], next_aux
        out = []
        k = len(lits)
        ys = list(range(next_aux, next_aux + k - 3))
        out.append((lits[0], lits[1], ys[0]))
        for j in range(1, k - 3):
            out.append((-ys[j - 1], lits[j + 1], ys[j]))
        out.append((-ys[-1], lits[-2], lits[-1]))
        return out, next_aux + k - 3

    for cl in [[1], [1, -2], [1, 2, -3, 4], [1, -2, 3, -4, 5]]:
        e3_clauses, top_var = split_clause(cl, 10)
        assert all(len(set(abs(x) for x in c)) == 3 for c in e3_clauses)
        orig_vars = sorted({abs(x) for x in cl})
        aux_vars = sorted({abs(x) for c in e3_clauses for x in c if abs(x) >= 10})
        for orig_vals in itertools.product([False, True], repeat=len(orig_vars)):
            env0 = dict(zip(orig_vars, orig_vals))
            orig_sat = any((env0[abs(l)] if l > 0 else not env0[abs(l)]) for l in cl)
            e3_sat = any(
                all(
                    any(((env0 | dict(zip(aux_vars, av)))[abs(l)] if l > 0 else not (env0 | dict(zip(aux_vars, av)))[abs(l)]) for l in c)
                    for c in e3_clauses
                )
                for av in itertools.product([False, True], repeat=len(aux_vars))
            )
            assert orig_sat == e3_sat

if __name__ == "__main__":
    verify_clause_splitting_e3sat()
```

---

### Solution 5: Half-Clique from Clique via Vertex Padding

#### 1. Membership in NP
Given graph $G$ on $n$ vertices, a certificate is a subset of $n/2$ vertices. A verifier checks in $O(n^2)$ time that all $\binom{n/2}{2}$ pairs have an edge in $G$. Thus Half-Clique $\in \mathbf{NP}$.

#### 2. Reduction from Clique
Given an arbitrary instance $\langle G = (V, E), k \rangle$ of Clique with $|V| = n$:
We construct a new graph $G' = (V', E')$ such that $G'$ has a clique of size $|V'|/2$ if and only if $G$ has a clique of size $k$.
We consider three cases:
- **Case 1: $k = n/2$**: $G' = G$, and the question is already a Half-Clique instance.
- **Case 2: $k < n/2$**:
  Add $n - 2k$ vertices $U = \{u_1, \dots, u_{n - 2k}\}$ that are fully connected to each other and to **every** vertex in $V$.
  The new graph has $|V'| = n + (n - 2k) = 2n - 2k$ vertices.
  The maximum clique in $G'$ consists of the maximum clique in $G$ plus all $n - 2k$ added vertices: size $k + (n - 2k) = n - k$.
  Half the new vertex count is $\frac{|V'|}{2} = \frac{2n - 2k}{2} = n - k$.
  Thus $G$ has a clique of size $k \iff G'$ has a clique of size $|V'|/2$.
- **Case 3: $k > n/2$**:
  Add $2k - n$ isolated vertices (degree 0).
  The new graph has $|V'| = n + (2k - n) = 2k$ vertices.
  The maximum clique size is unchanged (isolated vertices cannot belong to any clique of size $\ge 2$).
  Half the new vertex count is $\frac{|V'|}{2} = \frac{2k}{2} = k$.
  Thus $G$ has a clique of size $k \iff G'$ has a clique of size $|V'|/2$.

In all cases, $G'$ has size polynomial in $n$ and is constructed in $O(n^2)$ time. This completes the proof that Half-Clique is NP-complete. $\blacksquare$

```python
import itertools

def verify_clique_to_half_clique() -> None:
    def has_clique(n: int, edges: set[tuple[int, int]], k: int) -> bool:
        return any(
            all((min(u, v), max(u, v)) in edges for u, v in itertools.combinations(sub, 2))
            for sub in itertools.combinations(range(n), k)
        )

    def reduce_clique_to_half_clique(n: int, edges: set[tuple[int, int]], k: int):
        new_edges = set(edges)
        if k == n // 2 and n % 2 == 0:
            return n, new_edges
        if k < n / 2:
            add = n - 2 * k
            new_n = n + add
            for u in range(n, new_n):
                for v in range(new_n):
                    if u != v:
                        new_edges.add((min(u, v), max(u, v)))
            return new_n, new_edges
        add = 2 * k - n
        return n + add, new_edges

    # Test k < n/2, k == n/2, and k > n/2 on a 6-vertex graph with max clique 3
    G_edges = {(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (4, 5)}
    for k in [2, 3, 4]:
        n2, e2 = reduce_clique_to_half_clique(6, G_edges, k)
        assert n2 % 2 == 0
        assert has_clique(6, G_edges, k) == has_clique(n2, e2, n2 // 2)

if __name__ == "__main__":
    verify_clique_to_half_clique()
```

---

### Solution 6: Dominating Set from Vertex Cover via Edge-to-Vertex Gadgets

#### 1. Membership in NP
A certificate is a subset $D \subseteq V$ with $|D| \le k$. A verifier checks that for every $u \in V \setminus D$, there exists $v \in D$ such that $(u, v) \in E$. This check takes $O(V + E)$ time.

#### 2. Reduction Construction
Let $\langle G = (V, E), k \rangle$ be an instance of Vertex Cover. We construct $G' = (V', E')$:
1. Initialize $V' = V$ and $E' = E$.
2. For each edge $e = (u, v) \in E$, create an auxiliary vertex $w_e$.
   Add edges $(u, w_e)$ and $(v, w_e)$ to $E'$.
3. The budget remains $k' = k$.

#### 3. Correctness Proof
- **$(\implies)$**: Suppose $G$ has a vertex cover $S \subseteq V$ of size $|S| \le k$.
  For every edge $e = (u, v)$, at least one of $u$ or $v$ is in $S$. Thus auxiliary vertex $w_e$ is adjacent to a vertex in $S$, so $w_e$ is dominated. Every original vertex $u \in V \setminus S$ with an incident edge is adjacent to some $v \in S$. (Isolated vertices can be added to $S$). Thus $S$ dominates all vertices in $G'$.
- **$(\impliedby)$**: Suppose $G'$ has a dominating set $D$ of size $|D| \le k$.
  If $D$ contains an auxiliary vertex $w_e$ for $e = (u, v)$, we can replace $w_e$ with $u$. Since the only neighbors of $w_e$ are $u$ and $v$, $u$ still dominates $w_e$ and can only dominate additional vertices.
  Applying this yields a dominating set $D' \subseteq V$ of size $\le k$.
  For every edge $e = (u, v) \in E$, the auxiliary vertex $w_e$ must be dominated by $D'$.
  Since $w_e \notin D'$, at least one of $u$ or $v$ must be in $D'$.
  Therefore, $D'$ covers every edge $e \in E$, forming a valid vertex cover of size $\le k$. $\blacksquare$

```python
import itertools

def verify_vc_to_dominating_set() -> None:
    n = 5
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (1, 3)]  # no isolated vertices; min VC = 2 ({1, 3})
    V2 = list(range(n + len(edges)))
    adj2: dict[int, set[int]] = {v: set() for v in V2}
    for u, v in edges:
        adj2[u].add(v); adj2[v].add(u)
    for idx, (u, v) in enumerate(edges):
        w = n + idx
        adj2[u].add(w); adj2[w].add(u)
        adj2[v].add(w); adj2[w].add(v)

    for k in [1, 2, 3]:
        has_vc = any(
            all(u in S or v in S for u, v in edges)
            for S in itertools.combinations(range(n), k)
        )
        has_ds = any(
            all((v in D) or any(nb in D for nb in adj2[v]) for v in V2)
            for D in itertools.combinations(V2, k)
        )
        assert has_vc == has_ds

if __name__ == "__main__":
    verify_vc_to_dominating_set()
```

---

### Solution 7: Feedback Vertex Set from Vertex Cover via Triangle Gadgets

#### 1. Membership in NP
A certificate is a subset $S \subseteq V$ of size $\le k$. Removing $S$ from $G$ and running BFS/DFS verifies in $O(V + E)$ time that the remaining graph contains no cycles (is a collection of trees).

#### 2. Reduction Construction
Given $\langle G = (V, E), k \rangle$ for Vertex Cover:
Construct $G' = (V', E')$ by replacing each edge $e = (u, v) \in E$ with a triangle:
- Add a new auxiliary vertex $w_e$.
- Connect $w_e$ to $u$ and $w_e$ to $v$.
Together with the edge $(u, v)$, the vertices $\{u, v, w_e\}$ form a simple cycle $C_e$ of length 3.
Set $k' = k$.

#### 3. Correctness Proof
- **$(\implies)$**: If $G$ has a vertex cover $S \subseteq V$ with $|S| \le k$, then for every edge $e = (u, v)$, at least one of $u$ or $v$ is in $S$.
  Removing $S$ removes at least one vertex from every triangle $\{u, v, w_e\}$.
  What remains from each triangle is at most the vertex $w_e$ connected to at most one surviving neighbor. Since the auxiliary vertices $w_e$ have degree at most 1 in $G' \setminus S$, they cannot belong to any cycle.
  Any cycle in $G' \setminus S$ would have to consist of original vertices, but there are no edges left between original vertices (since $S$ is a vertex cover). Thus $G' \setminus S$ is completely acyclic.
- **$(\impliedby)$**: Suppose $G'$ has a feedback vertex set $S'$ of size $\le k$.
  If $S'$ contains an auxiliary vertex $w_e$, replace it with $u$. The cycle $\{u, v, w_e\}$ is still broken, and $u$ can only help break more cycles.
  Hence there exists an FVS $S \subseteq V$ of original vertices with $|S| \le k$.
  Since $\{u, v, w_e\}$ is a cycle for every edge $e = (u, v) \in E$, and $w_e \notin S$, $S$ must contain either $u$ or $v$.
  Thus $S$ covers every edge $e \in E$, forming a valid vertex cover of size $\le k$. $\blacksquare$

---

## Level 4 — Rigorous Mathematical Proofs, Hardness & Invariants

### Solution 8: Set Splitting (Hypergraph 2-Coloring) from 3-SAT

#### 1. Membership in NP
A certificate is a partition $(A, B)$ of $S$. The verifier checks in $O(\sum |S_j|)$ time that no $S_j \subseteq A$ and no $S_j \subseteq B$.

#### 2. Reduction Construction
Given a 3-SAT formula $\Phi$ with variables $x_1, \dots, x_n$ and clauses $C_1, \dots, C_m$:
1. Base set $S$:
   $$S = \{ x_1, \neg x_1, x_2, \neg x_2, \dots, x_n, \neg x_n \} \cup \{ T \}$$
   where $T$ is a special anchor element representing "True".
2. Subsets $C$:
   - For each variable $x_i$: subset $P_i = \{ x_i, \neg x_i \}$.
   - For each clause $C_j = (l_{j,1} \lor l_{j,2} \lor l_{j,3})$: subset $K_j = \{ l_{j,1}, l_{j,2}, l_{j,3}, T \}$.

#### 3. Correctness Proof
Without loss of generality, let $T \in B$ (designating $B$ as "False" and $A$ as "True").
- For each variable $x_i$, $P_i = \{x_i, \neg x_i\}$ cannot be monochromatic. Thus exactly one of $x_i, \neg x_i$ is in $A$, and the other is in $B$.
  This defines a valid truth assignment: literal $l$ is True iff $l \in A$.
- For each clause $C_j$, the subset $K_j = \{ l_{j,1}, l_{j,2}, l_{j,3}, T \}$ cannot be monochromatic:
  - $K_j$ cannot be entirely in $A$, because $T \in B$.
  - For $K_j$ not to be entirely in $B$, at least one element of $\{l_{j,1}, l_{j,2}, l_{j,3}\}$ must belong to $A$ (i.e., must be True).
Thus, $S$ can be split if and only if $\Phi$ is satisfiable. $\blacksquare$

```python
import itertools

def verify_3sat_to_set_splitting() -> None:
    def check_equiv(n_vars: int, clauses: list[tuple[int, int, int]]) -> None:
        sat = any(
            all(
                any((assign[abs(l) - 1] if l > 0 else not assign[abs(l) - 1]) for l in cl)
                for cl in clauses
            )
            for assign in itertools.product([False, True], repeat=n_vars)
        )
        elems = [l for i in range(1, n_vars + 1) for l in (i, -i)] + ["T"]
        subsets = [{i, -i} for i in range(1, n_vars + 1)] + [{a, b, c, "T"} for a, b, c in clauses]
        # Fix "T" in B without loss of generality
        other = [e for e in elems if e != "T"]
        split_ok = False
        for bits in itertools.product([0, 1], repeat=len(other)):
            A = {e for e, b in zip(other, bits) if b == 1}
            B = set(elems) - A
            if all(not (sub <= A or sub <= B) for sub in subsets):
                split_ok = True
                break
        assert sat == split_ok

    check_equiv(3, [(1, 2, 3), (-1, -2, 3), (-1, 2, -3)])  # satisfiable
    check_equiv(2, [(1, 1, 2), (1, 1, -2), (-1, -1, 2), (-1, -1, -2)])  # unsatisfiable

if __name__ == "__main__":
    verify_3sat_to_set_splitting()
```

---

### Solution 9: Directed Hamiltonian Path to Undirected Hamiltonian Path via 3-Vertex Gadgets

#### 1. Vertex Gadget
Replace every vertex $v \in V$ with a path of 3 undirected vertices:
$$v_{\text{in}} - v_{\text{mid}} - v_{\text{out}}$$
Each of these 3 vertices has degree at least 1 inside the gadget. Notice that $v_{\text{mid}}$ is adjacent *only* to $v_{\text{in}}$ and $v_{\text{out}}$.

#### 2. Edge Gadget
For each directed edge $(u \to v) \in E$, add an undirected edge:
$$(u_{\text{out}}, v_{\text{in}})$$

#### 3. Correctness Proof
- **$(\implies)$**: Suppose $G$ has a directed Hamiltonian path $(v^{(1)}, v^{(2)}, \dots, v^{(n)})$.
  Then in $G'$, we traverse:
  $$v^{(1)}_{\text{in}} - v^{(1)}_{\text{mid}} - v^{(1)}_{\text{out}} - v^{(2)}_{\text{in}} - v^{(2)}_{\text{mid}} - v^{(2)}_{\text{out}} - \dots - v^{(n)}_{\text{out}}$$
  This is an undirected simple path visiting every vertex in $G'$ exactly once.
- **$(\impliedby)$**: Suppose $G'$ has an undirected Hamiltonian path $P'$.
  Consider any internal vertex $v_{\text{mid}}$. In $G'$, its only neighbors are $v_{\text{in}}$ and $v_{\text{out}}$.
  Since $P'$ must visit every vertex, whenever $P'$ enters $v_{\text{mid}}$ from $v_{\text{in}}$, it *must immediately exit* to $v_{\text{out}}$ (or vice versa).
  Furthermore, the only edges connecting different gadgets are of the form $(u_{\text{out}}, w_{\text{in}})$.
  Thus $P'$ can only transition between gadgets from an "out" node to an "in" node (or in full reverse).
  Collapsing each triplet $(v_{\text{in}}, v_{\text{mid}}, v_{\text{out}})$ back to $v$ recovers a valid directed Hamiltonian path in $G$. $\blacksquare$

---

### Solution 10: Longest Simple Path on Unweighted Graphs and the Collapse of Subproblem Optimality

#### 1. NP-Completeness Proof
- **Membership in NP**: A certificate is a sequence of vertices $P = (v_1, \dots, v_k)$. A verifier checks in $O(k)$ time that all vertices are distinct, $v_1 = s, v_k = t$, $(v_i, v_{i+1}) \in E$ for all $i$, and $k - 1 \ge L$.
- **Reduction from Hamiltonian Path**:
  Given graph $G = (V, E)$ with $|V| = n$:
  To decide if $G$ has a Hamiltonian Path between any pair: for every pair $u, v \in V$, ask if there is a simple path from $u$ to $v$ of length at least $L = n - 1$.
  If the Longest Simple Path decision oracle can be evaluated in polynomial time, running it for all $\binom{n}{2}$ pairs decides Hamiltonian Path in polynomial time. Thus Longest Simple Path is NP-complete.

#### 2. Failure of Subproblem Optimality
In Shortest Path, any subpath of a shortest path must itself be a shortest path between its endpoints (optimal substructure).
In Longest Simple Path, this property fails catastrophically:
A longest simple path from $s$ to $t$ through an intermediate vertex $u$ is **not** composed of the longest simple path from $s$ to $u$ and the longest simple path from $u$ to $t$, because those two paths could share vertices, creating cycles and violating simplicity. Keeping track of visited vertices to prevent cycles requires tracking the full subset of visited vertices, requiring state space $2^n$. $\blacksquare$

---

### Solution 11: Weak vs Strong NP-Hardness: Subset Sum vs 3-Partition & Unary Encodings

#### 1. Why $O(n W)$ does not imply P = NP
The size of the input is measured in bits. An integer $W$ is encoded in $\lceil \log_2 W \rceil + 1$ bits.
Thus, the input size is $N = \Theta(n \log W)$.
In terms of $N$, $W = 2^{\Theta(N/n)}$. Therefore, $O(n W) = O(n 2^{N/n})$, which is exponential in the input length $N$.
An algorithm is polynomial-time only if its runtime is polynomial in the *bit length* of the input.

#### 2. Subset Sum and Strong NP-Completeness
If Subset Sum were strongly NP-complete, it would remain NP-complete even when all numbers are encoded in unary ($1^W$). In unary, the input length is $N \ge W$, so $W \le N$.
The dynamic program would then run in $O(n W) \le O(n N) \le O(N^2)$ time, which is polynomial in the input size.
Solving an NP-complete problem in true polynomial time would prove $\mathbf{P} = \mathbf{NP}$.

```python
def verify_subset_sum_pseudo_poly_dp() -> None:
    S = [3, 34, 4, 12, 5, 2]
    for W, expected in [(9, True), (30, False), (15, True)]:
        dp = [False] * (W + 1)
        dp[0] = True
        for val in S:
            for s in range(W, val - 1, -1):
                if dp[s - val]:
                    dp[s] = True
        brute = any(
            sum(S[i] for i in range(len(S)) if (mask >> i) & 1) == W
            for mask in range(1 << len(S))
        )
        assert dp[W] == brute == expected

if __name__ == "__main__":
    verify_subset_sum_pseudo_poly_dp()
```

#### 3. Implication for 3-Partition
Because 3-Partition is strongly NP-complete, it cannot be solved in pseudo-polynomial time $O(\text{poly}(n, B))$ unless $\mathbf{P} = \mathbf{NP}$. Any pseudo-polynomial dynamic program would automatically become a true polynomial-time algorithm under unary encoding. $\blacksquare$

---

### Solution 12: Tautology, Minimal Unsatisfiable Subformulas, and co-NP Completeness

#### 1. TAUTOLOGY $\in$ co-NP
A language $L \in \mathbf{co\text{-}NP} \iff \bar{L} \in \mathbf{NP}$.
The complement is:
$$\overline{\text{TAUTOLOGY}} = \{ \phi : \exists \tau \text{ such that } \tau(\phi) = \text{False} \}$$
A certificate for $\overline{\text{TAUTOLOGY}}$ is a truth assignment $\tau$ under which $\phi$ evaluates to False. A verifier evaluates $\phi$ on $\tau$ in $O(|\phi|)$ time. Thus $\overline{\text{TAUTOLOGY}} \in \mathbf{NP}$, which implies $\text{TAUTOLOGY} \in \mathbf{co\text{-}NP}$.

#### 2. TAUTOLOGY is co-NP-complete
Since SAT is $\mathbf{NP}$-complete, its complement $\text{UNSAT}$ is $\mathbf{co\text{-}NP}$-complete.
For any formula $\phi$:
$$\phi \in \text{UNSAT} \iff \neg \phi \in \text{TAUTOLOGY}$$
The reduction $f(\phi) = \neg \phi$ takes $O(1)$ time. Thus $\text{UNSAT} \le_P \text{TAUTOLOGY}$, proving that $\text{TAUTOLOGY}$ is $\mathbf{co\text{-}NP}$-complete.

#### 3. Consequence of TAUTOLOGY $\le_P$ 3-SAT
If $\text{TAUTOLOGY} \le_P \text{3-SAT}$, then because 3-SAT $\in \mathbf{NP}$, we would have $\text{TAUTOLOGY} \in \mathbf{NP}$.
Since $\text{TAUTOLOGY}$ is $\mathbf{co\text{-}NP}$-complete, every problem in $\mathbf{co\text{-}NP}$ would reduce to a problem in $\mathbf{NP}$, implying:
$$\mathbf{co\text{-}NP} \subseteq \mathbf{NP}$$
By symmetry, this implies $\mathbf{NP} = \mathbf{co\text{-}NP}$, collapsing this major structural boundary. $\blacksquare$

---

## Level 5 — Research Frontier Challenge / State-of-the-Art / Open Barriers

### Solution 13: Ladner's Theorem & The Existence of NP-Intermediate Problems

#### 1. Failure of General Dichotomy
If $\mathbf{P} \neq \mathbf{NP}$, the class $\mathbf{NP} \setminus \mathbf{P}$ is not homogeneous: it does not consist solely of NP-complete problems. There exists an infinite, dense hierarchy of intermediate degrees of intractability between $\mathbf{P}$ and NP-complete.

#### 2. Delayed Diagonalization Construction
Let $M_1, M_2, \dots$ be an enumeration of all polynomial-time Turing machines, and $f_1, f_2, \dots$ be an enumeration of all polynomial-time reductions.
Define a function $H(n)$ that grows extremely slowly (computed by checking machine behaviors up to step $\log \log n$):
$$L = \{ x \in \text{SAT} : H(|x|) \text{ is even} \}$$
- When $H(n) = 2k$ is even, $L$ mimics SAT, ensuring that $M_k$ fails to decide $L$ in polynomial time. Once $M_k$ is defeated, $H(n)$ transitions to $2k + 1$.
- When $H(n) = 2k + 1$ is odd, $L$ becomes sparse (virtually empty), making it impossible for $f_k$ to reduce SAT to $L$. Once $f_k$ is defeated, $H(n)$ transitions to $2k + 2$.
By alternating between these two diagonalization phases, $L$ is guaranteed to satisfy $L \notin \mathbf{P}$ and $L \notin \text{NPC}$.

#### 3. Schaefer's Dichotomy vs Ladner's Theorem
Schaefer's Dichotomy Theorem applies exclusively to Boolean Constraint Satisfaction Problems where constraints are drawn from a fixed, finite constraint language $\Gamma$.
Ladner's language $L$ is an artificial language constructed via Turing machine step-counting; it cannot be expressed as a CSP with a finite set of relations. Thus Schaefer's result does not contradict Ladner. $\blacksquare$

---

### Solution 14: The Baker–Gill–Solovay Relativization Barrier

#### 1. Oracle Turing Machine
An Oracle Turing Machine $M^A$ is a Turing machine equipped with a query tape and an oracle language $A \subseteq \{0, 1\}^*$. In a single computational step, $M^A$ can query whether a string $y \in A$, receiving an instantaneous answer.

#### 2. Baker–Gill–Solovay Theorem (1975)
There exist recursive oracles $A$ and $B$ such that:
$$\mathbf{P}^A = \mathbf{NP}^A \quad \text{and} \quad \mathbf{P}^B \neq \mathbf{NP}^B$$

#### 3. Existence of $A$ such that $\mathbf{P}^A = \mathbf{NP}^A$
Let $A = \text{TQBF}$ (True Quantified Boolean Formulas), which is PSPACE-complete.
Then:
$$\mathbf{P}^{\text{TQBF}} \subseteq \mathbf{NP}^{\text{TQBF}} \subseteq \mathbf{NPSPACE} \subseteq \mathbf{PSPACE}$$
By Savitch's Theorem, $\mathbf{NPSPACE} = \mathbf{PSPACE}$.
Since deciding TQBF can simulate any polynomial-space computation, a deterministic polynomial-time machine with access to TQBF can already solve all of $\mathbf{PSPACE}$:
$$\mathbf{PSPACE} \subseteq \mathbf{P}^{\text{TQBF}}$$
Hence:
$$\mathbf{P}^{\text{TQBF}} = \mathbf{NP}^{\text{TQBF}} = \mathbf{PSPACE}$$

#### 4. Consequence for P vs NP Proofs
Standard mathematical techniques (such as simulation, diagonalization, and reduction) treat the underlying machine as a black box and hold equally well when all machines have access to an arbitrary oracle $O$.
If a proof technique relativizes, it must yield the same conclusion for both $\mathbf{P}^A \text{ vs } \mathbf{NP}^A$ and $\mathbf{P}^B \text{ vs } \mathbf{NP}^B$. But since one is equal and the other is unequal, no relativizing technique can ever prove $\mathbf{P} \neq \mathbf{NP}$ or $\mathbf{P} = \mathbf{NP}$. Non-relativizing techniques (such as arithmetization and circuit lower bounds) are required. $\blacksquare$

---

### Solution 15: Fine-Grained Complexity: Conditional Lower Bounds from the Exponential Time Hypothesis (ETH)

#### 1. Size of the Reduction Graph
In the reduction from 3-SAT to Independent Set, each clause $C_j$ generates 3 vertices.
Thus, $N = |V| = 3m$, and $|E| \le 3m + 9\binom{m}{2} = O(m^2)$.

#### 2. Deriving the Lower Bound
Suppose there existed an algorithm solving Independent Set on an $N$-vertex graph in time $O(2^{o(N)})$.
By the **Sparsification Lemma** (Impagliazzo, Paturi, Zane, 2001), any 3-SAT formula on $n$ variables can be expressed as a disjunction of $2^{o(n)}$ 3-SAT formulas where the number of clauses is linear in the number of variables: $m = O(n)$.
For each sparsified formula, the reduction produces an Independent Set instance with $N = 3m = O(n)$ vertices.
Running the hypothetical $2^{o(N)}$ algorithm on each would solve 3-SAT in time:
$$2^{o(n)} \cdot 2^{o(N)} = 2^{o(n)} \cdot 2^{o(O(n))} = 2^{o(n)}$$
This would violate the Exponential Time Hypothesis ($\text{3-SAT} \notin 2^{o(n)}$).
Therefore, under ETH, Independent Set cannot be solved in $2^{o(N)}$ time.

#### 3. Strength of the ETH Bound
Merely stating that Independent Set is NP-complete tells us only that it cannot be solved in polynomial time $O(N^c)$ under $\mathbf{P} \neq \mathbf{NP}$. It leaves open the possibility that it could be solved in sub-exponential time, such as $2^{O(\sqrt{N})}$ or $2^{O(N^{1/3})}$.
The ETH lower bound rules out *all* sub-exponential algorithms, establishing that $\Omega(2^{c N})$ brute force is asymptotically unavoidable. $\blacksquare$
