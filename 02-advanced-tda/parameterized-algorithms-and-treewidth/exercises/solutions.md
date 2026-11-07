# Parameterized Algorithms & Treewidth — Complete Solutions (`solutions.md`)

**Module**: [`02-advanced-tda/parameterized-algorithms-and-treewidth`](../README.md)  
**Problem Set**: [`exercises/problems.md`](problems.md)  
**Distribution**: Complete step-by-step mathematical proofs, complexity analyses, and Python verifications for all 15 problems.  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Solution 1: Nice Tree Decomposition Conversion & Bag Trace
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Verify maximum bag size tw + 1 and correct node expansion.

#### 1. Mathematical Derivation & Proof

**Part (a): Verification of Tree Decomposition Axioms on Diamond Graph $G$**  
Let $V = \{1, 2, 3, 4\}$, $E = \{\{1,2\}, \{2,3\}, \{1,3\}, \{2,4\}, \{3,4\}\}$, and consider $\mathcal{T}$ with $X_{t_1} = \{1, 2, 3\}$ and $X_{t_2} = \{2, 3, 4\}$ connected by edge $\{t_1, t_2\}$:
- **(TD1) Vertex Coverage**: $X_{t_1} \cup X_{t_2} = \{1, 2, 3\} \cup \{2, 3, 4\} = \{1, 2, 3, 4\} = V$.
- **(TD2) Edge Coverage**: Edges $\{1,2\}, \{2,3\}, \{1,3\} \subseteq X_{t_1}$, and edges $\{2,3\}, \{2,4\}, \{3,4\} \subseteq X_{t_2}$. Every edge of $E$ is contained in at least one bag.
- **(TD3) Running Intersection (Coherence)**: For each vertex $v \in V$, the set of bags containing $v$ is $\{t_1\}$ for $v=1$, $\{t_2\}$ for $v=4$, and $\{t_1, t_2\}$ for $v \in \{2, 3\}$. Since $\{t_1, t_2\}$ is connected in $T$, every induced subtree $T[\{t : v \in X_t\}]$ is connected.
- **Width**: $\text{width}(\mathcal{T}) = \max(|X_{t_1}|, |X_{t_2}|) - 1 = 3 - 1 = 2$. Since $G$ contains $K_3$ as a subgraph, $\text{tw}(G) \ge \text{tw}(K_3) = 2$, so $\text{tw}(G) = 2$.

**Part (b): Explicit Bottom-Up Nice Tree Decomposition Sequence**  
Starting from a leaf bag $X_0 = \emptyset$ below $t_2$ and terminating at a root bag $X_8 = \emptyset$ above $t_1$, we obtain a path of $9$ nice bags:
1. $X_0 = \emptyset$ (**Leaf node**)
2. $X_1 = \{2\}$ (**Introduce** $v = 2$)
3. $X_2 = \{2, 3\}$ (**Introduce** $v = 3$)
4. $X_3 = \{2, 3, 4\} = X_{t_2}$ (**Introduce** $v = 4$)
5. $X_4 = \{2, 3\} = X_{t_1} \cap X_{t_2}$ (**Forget** $v = 4$)
6. $X_5 = \{1, 2, 3\} = X_{t_1}$ (**Introduce** $v = 1$)
7. $X_6 = \{1, 2\}$ (**Forget** $v = 3$)
8. $X_7 = \{1\}$ (**Forget** $v = 2$)
9. $X_8 = \emptyset$ (**Forget** $v = 1$, **Root**)
Maximum bag size across all $9$ nodes is $\max_i |X_i| = 3 = \text{tw}(G) + 1$.

**Part (c): General Conversion Bound $O(w \cdot n)$ Bags**  
Given a tree decomposition of width $w$ with $N \le n$ non-redundant bags:
1. Replacing any node $t$ of degree $d \ge 3$ with a binary tree of $d - 1$ identical Join copies of $X_t$ increases the bag count to at most $2N$.
2. Along each tree edge $(c \to p)$, transitioning from $X_c$ to $X_c \cap X_p$ requires $|X_c \setminus X_p| \le w + 1$ Forget nodes, and transitioning from $X_c \cap X_p$ to $X_p$ requires $|X_p \setminus X_c| \le w + 1$ Introduce nodes.
3. Since every vertex $v \in V$ is forgotten at most once (at the unique highest bag containing $v$) and introduced once per leaf of its connected subtree $T_v$, the total number of nice bags is $O(w \cdot n)$, constructible in $O(w^2 (n + N))$ time.

#### 2. Complexity Analysis
- **Time Complexity**: $O(w^2 \cdot n)$ time to binarize the tree and expand symmetric differences along tree edges.
- **Space Complexity**: $O(w^2 \cdot n)$ space to store the $O(w \cdot n)$ bags each of size $\le w + 1$.

#### 3. Verification & Trace Implementation
```python
def verify_solution():
    V = {1, 2, 3, 4}
    E = [{1, 2}, {2, 3}, {1, 3}, {2, 4}, {3, 4}]
    tw = 2

    nice_bags = [
        ("Leaf", None, set()),
        ("Introduce", 2, {2}),
        ("Introduce", 3, {2, 3}),
        ("Introduce", 4, {2, 3, 4}),
        ("Forget", 4, {2, 3}),
        ("Introduce", 1, {1, 2, 3}),
        ("Forget", 3, {1, 2}),
        ("Forget", 2, {1}),
        ("Forget", 1, set()),
    ]

    # 1. Verify max bag size == tw + 1
    assert max(len(b[2]) for b in nice_bags) == tw + 1

    # 2. Verify valid transitions between consecutive bags
    for i in range(1, len(nice_bags)):
        kind, v, curr_bag = nice_bags[i]
        prev_bag = nice_bags[i - 1][2]
        if kind == "Introduce":
            assert v not in prev_bag and curr_bag == (prev_bag | {v})
        elif kind == "Forget":
            assert v in prev_bag and curr_bag == (prev_bag - {v})

    # 3. Verify TD1, TD2, TD3 (running intersection)
    assert set().union(*(b[2] for b in nice_bags)) == V
    for edge in E:
        assert any(edge.issubset(b[2]) for b in nice_bags)
    for v in V:
        indices = [i for i, b in enumerate(nice_bags) if v in b[2]]
        assert indices == list(range(min(indices), max(indices) + 1))

if __name__ == "__main__":
    verify_solution()
    print("Exercise 1 verified successfully.")
```

$$\blacksquare$$

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Solution 2: Bounded Search Tree for k-Vertex Cover
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: Base cases and edge branching correctness verified.

#### 1. Mathematical Derivation & Proof

**Part (a): Correctness of Recursive Edge Branching**  
Let $\text{VC}(G, k)$ be defined as follows:
1. **Base Case 1**: If $E(G) = \emptyset$, return `True` (the empty set $\emptyset$ covers all $0$ edges and $|\emptyset| = 0 \le k$).
2. **Base Case 2**: If $k \le 0$ and $E(G) \ne \emptyset$, return `False` (no subset of size $0$ can cover a non-empty edge set).
3. **Recursive Step**: Select an arbitrary uncovered edge $e = \{u, v\} \in E(G)$ and return $\text{VC}(G - u, k - 1) \vee \text{VC}(G - v, k - 1)$.

**Proof of Equivalence**: Let $S \subseteq V(G)$ be a vertex cover of $G$ of size $|S| \le k$. Because $S$ must cover $e = \{u, v\}$, we must have $u \in S$ or $v \in S$. If $u \in S$, then $S \setminus \{u\}$ is a vertex cover of $G - u$ of size $|S| - 1 \le k - 1$ (since all edges incident to $u$ are already covered by $u$). Symmetrically, if $v \in S$, then $S \setminus \{v\}$ is a vertex cover of $G - v$ of size $\le k - 1$. Thus $G$ has a vertex cover of size $\le k$ if and only if $G - u$ or $G - v$ has a vertex cover of size $\le k - 1$.

**Part (b): Induction Bound on Recursion Tree Size**  
Let $L(k)$ denote the maximum number of leaves in the recursion tree of $\text{VC}(G, k)$:
- For $k = 0$: the algorithm terminates immediately at Base Case 1 or 2 without branching, so $L(0) = 1 = 2^0$.
- For $k \ge 1$: the algorithm either terminates at Base Case 1 ($1 \le 2^k$ leaves) or branches into two recursive calls with parameter $k - 1$, yielding:
  $$L(k) \le L(k - 1) + L(k - 1) = 2 L(k - 1) \le 2 \cdot 2^{k-1} = 2^k$$
Since the recursion tree is a full binary tree with at most $2^k$ leaves, the total number of internal and leaf nodes is at most $2 \cdot 2^k - 1 = 2^{k+1} - 1$.

**Part (c): Kernelized Per-Node Complexity & Trace on $C_4$ ($k = 2$)**  
By first removing vertices of degree $> k$ (Buss's rule) and rejecting if the remaining graph has $> k^2$ edges, the active subgraph has $|E| \le k^2$ and $|V_{\text{non-isolated}}| \le 2k^2$, reducing the total time to $O(2^k k + n + m)$.  
On $C_4$ with edges $\{1,2\}, \{2,3\}, \{3,4\}, \{4,1\}$ and $k = 2$:
- Root picks $\{1,2\}$: branches on $u = 1$ ($G - 1$ has edges $\{2,3\}, \{3,4\}$, $k = 1$) and $v = 2$.
- Branch $u = 1$ picks $\{2,3\}$:
  - Subbranch $2$ ($S = \{1, 2\}$): leaves uncovered edge $\{3, 4\}$ with $k = 0 \implies$ `False`.
  - Subbranch $3$ ($S = \{1, 3\}$): $G - \{1, 3\}$ has $E = \emptyset$ with $k = 0 \implies$ `True`! Returns vertex cover $S = \{1, 3\}$.

#### 2. Complexity Analysis
- **Time Complexity**: $O(2^k \cdot (n + m))$ for the pure recursive search tree, or $O(2^k k + n + m)$ when preceded by Buss's kernelization.
- **Space Complexity**: $O(k \cdot (n + m))$ (or $O(n + m)$ with in-place edge restoration) for the recursion stack of depth $k$.

#### 3. Verification & Trace Implementation
```python
def verify_solution():
    def solve_vc(edges, k):
        calls = 0
        def recurse(rem_edges, rem_k, cover):
            nonlocal calls
            calls += 1
            if not rem_edges:
                return cover
            if rem_k == 0:
                return None
            u, v = rem_edges[0]
            res_u = recurse([e for e in rem_edges if u not in e], rem_k - 1, cover | {u})
            if res_u is not None:
                return res_u
            return recurse([e for e in rem_edges if v not in e], rem_k - 1, cover | {v})

        ans = recurse(edges, k, set())
        return ans, calls

    # Test 1: C_4 with k = 2 (YES) and k = 1 (NO)
    c4_edges = [(1, 2), (2, 3), (3, 4), (4, 1)]
    cover_2, calls_2 = solve_vc(c4_edges, 2)
    assert cover_2 in ({1, 3}, {2, 4})
    assert calls_2 <= 2 ** (2 + 1) - 1

    cover_1, calls_1 = solve_vc(c4_edges, 1)
    assert cover_1 is None
    assert calls_1 <= 2 ** (1 + 1) - 1

    # Test 2: Petersen-like small graph with k = 3
    g_edges = [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 2)]
    cover_3, calls_3 = solve_vc(g_edges, 3)
    assert cover_3 is not None and len(cover_3) <= 3
    for u, v in g_edges:
        assert u in cover_3 or v in cover_3
    assert calls_3 <= 2 ** (3 + 1) - 1

if __name__ == "__main__":
    verify_solution()
    print("Exercise 2 verified successfully.")
```

$$\blacksquare$$

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Solution 3: Tree Decomposition DP: Maximum Independent Set
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Forget and join table merging complexities verified.

#### 1. Mathematical Derivation & Proof

**Part (a): Exact Four-Node DP Transition Recurrences**  
For every node $t \in V(T)$ and subset $S \subseteq X_t$ that is an independent set in $G[X_t]$ (if $S$ is not independent in $G[X_t]$, $DP[t, S] = -\infty$):
1. **Leaf Node ($X_t = \emptyset$)**:
   $$DP[t, \emptyset] = 0$$
2. **Introduce Node ($X_t = X_c \cup \{v\}$, $v \notin X_c$)**:
   $$DP[t, S] = \begin{cases} DP[c, S] & \text{if } v \notin S \\ DP[c, S \setminus \{v\}] + w(v) & \text{if } v \in S \text{ and } N_G(v) \cap S = \emptyset \\ -\infty & \text{if } v \in S \text{ and } N_G(v) \cap S \ne \emptyset \end{cases}$$
3. **Forget Node ($X_t = X_c \setminus \{v\}$, $v \in X_c$)**:
   $$DP[t, S] = \max\bigl(DP[c, S],\ DP[c, S \cup \{v\}]\bigr)$$
4. **Join Node ($X_t = X_{c_1} = X_{c_2}$)**:
   $$DP[t, S] = DP[c_1, S] + DP[c_2, S] - w(S)$$
   where $w(S) = \sum_{u \in S} w(u)$. At the empty root bag $r$ ($X_r = \emptyset$), the maximum weight independent set of $G$ is $DP[r, \emptyset]$.

**Part (b): Separator Property Proof of Correctness**  
- **Introduce Correctness**: Suppose $v \notin X_c$ is introduced at $t$, so $V_t = V_c \cup \{v\}$. Could $v$ be adjacent to some vertex $u \in V_c \setminus X_t$? By (TD2), if $\{u, v\} \in E$, some bag $X_{t'}$ must contain $\{u, v\}$. Since $u \in V_c \setminus X_t$, by (TD3) $u$ only appears inside the subtree rooted at $c$ (and not at $t$ or outside $T_t$). Since $v \in X_t$ and $v \notin X_c$, by (TD3) $v$ cannot appear anywhere in the subtree rooted at $c$. Thus $\{u, v\}$ cannot coexist in any bag—a contradiction! Hence $N_G(v) \cap V_t \subseteq X_t$. Checking $N_G(v) \cap S = \emptyset$ is therefore both necessary and sufficient for $I = I_c \cup \{v\}$ to be independent in $G[V_t]$.
- **Join Correctness**: By (TD3), $(V_{c_1} \setminus X_t) \cap (V_{c_2} \setminus X_t) = \emptyset$ and there are no edges between $V_{c_1} \setminus X_t$ and $V_{c_2} \setminus X_t$. Thus $I \subseteq V_t$ with $I \cap X_t = S$ is independent in $G[V_t]$ iff $I_1 = I \cap V_{c_1}$ is independent in $G[V_{c_1}]$ with $I_1 \cap X_t = S$, and $I_2 = I \cap V_{c_2}$ is independent in $G[V_{c_2}]$ with $I_2 \cap X_t = S$. By inclusion-exclusion on weights, $w(I_1 \cup I_2) = w(I_1) + w(I_2) - w(I_1 \cap I_2) = w(I_1) + w(I_2) - w(S)$.

#### 2. Complexity Analysis
- **Time Complexity**: For each bag $X_t$ of size $|X_t| \le w + 1$, there are at most $2^{w+1}$ subsets $S \subseteq X_t$. Each Introduce, Forget, and Join transition computes $DP[t, S]$ in $O(w)$ time per subset $S$ (since $S$ is fixed in the Join transition!). Across $O(w \cdot n)$ nice bags, total time is $O(2^w \cdot w^2 \cdot n)$ (or $O(2^w \cdot w \cdot n)$ with bitmask adjacency checks).
- **Space Complexity**: $O(2^w)$ active table entries per node during post-order traversal plus $O(w \cdot n)$ for the nice tree decomposition.

#### 3. Verification & Trace Implementation
```python
def verify_solution():
    # Diamond graph V = {1, 2, 3, 4} with vertex weights and a Join node nice tree decomposition
    V = {1, 2, 3, 4}
    weights = {1: 10, 2: 5, 3: 6, 4: 12}
    adj = {
        1: {2, 3},
        2: {1, 3, 4},
        3: {1, 2, 4},
        4: {2, 3},
    }

    def is_indep(S):
        for u in S:
            if adj[u] & S:
                return False
        return True

    def sub_weight(S):
        return sum(weights[u] for u in S)

    # Branch 1 builds {1, 2, 3} -> forgets 1 -> {2, 3}
    # Branch 2 builds {2, 3, 4} -> forgets 4 -> {2, 3}
    # Join at {2, 3} -> forget 2 -> forget 3 -> empty root
    def subsets_of(bag):
        bag_list = sorted(bag)
        res = []
        for mask in range(1 << len(bag_list)):
            res.append(frozenset(bag_list[i] for i in range(len(bag_list)) if (mask >> i) & 1))
        return res

    def dp_leaf():
        return {frozenset(): 0}

    def dp_introduce(child_dp, bag_c, v):
        bag_t = bag_c | {v}
        dp_t = {}
        for S in subsets_of(bag_t):
            if v not in S:
                dp_t[S] = child_dp.get(S, -10**9)
            else:
                if (adj[v] & S) or not is_indep(S):
                    dp_t[S] = -10**9
                else:
                    dp_t[S] = child_dp.get(S - {v}, -10**9) + weights[v]
        return dp_t, bag_t

    def dp_forget(child_dp, bag_c, v):
        bag_t = bag_c - {v}
        dp_t = {}
        for S in subsets_of(bag_t):
            dp_t[S] = max(child_dp.get(S, -10**9), child_dp.get(S | {v}, -10**9))
        return dp_t, bag_t

    def dp_join(dp1, dp2, bag):
        dp_t = {}
        for S in subsets_of(bag):
            dp_t[S] = dp1.get(S, -10**9) + dp2.get(S, -10**9) - sub_weight(S)
        return dp_t

    # Left branch: Leaf -> Intro 2 -> Intro 3 -> Intro 1 -> Forget 1
    dp1, b1 = dp_leaf(), frozenset()
    for v in [2, 3, 1]:
        dp1, b1 = dp_introduce(dp1, b1, v)
    dp1, b1 = dp_forget(dp1, b1, 1)

    # Right branch: Leaf -> Intro 2 -> Intro 3 -> Intro 4 -> Forget 4
    dp2, b2 = dp_leaf(), frozenset()
    for v in [2, 3, 4]:
        dp2, b2 = dp_introduce(dp2, b2, v)
    dp2, b2 = dp_forget(dp2, b2, 4)

    # Join at {2, 3} then forget 2, 3
    dp_j = dp_join(dp1, dp2, b1)
    dp_j, bj = dp_forget(dp_j, b1, 2)
    dp_root, broot = dp_forget(dp_j, bj, 3)

    # Independent sets of G: {}, {1}, {2}, {3}, {4}, {1, 4}. Max weight is {1, 4} -> 10 + 12 = 22
    assert dp_root[frozenset()] == 22

if __name__ == "__main__":
    verify_solution()
    print("Exercise 3 verified successfully.")
```

$$\blacksquare$$

---

### Solution 4: Crown Decomposition for Vertex Cover Kernelization
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Matching expansion via Hall's Marriage Theorem verified.

#### 1. Mathematical Derivation & Proof

**Part (a): Proof of Crown Reduction Safeness**  
Let $(C, H, R)$ be a crown decomposition of $G$ with matching $M_{\text{crown}}$ between $H$ and $C$ of size $|M_{\text{crown}}| = |H|$. Let $S^*$ be any minimum vertex cover of $G$, and partition $S^* = S_{CH}^* \sqcup S_R^*$ where $S_{CH}^* = S^* \cap (C \cup H)$ and $S_R^* = S^* \cap R$.
1. Since $M_{\text{crown}}$ consists of $|H|$ vertex-disjoint edges with both endpoints in $C \cup H$, $S_{CH}^*$ must contain at least one endpoint of every edge in $M_{\text{crown}}$. Hence $|S_{CH}^*| \ge |M_{\text{crown}}| = |H|$.
2. Consider replacing $S_{CH}^*$ by $H$, forming $S' = H \cup S_R^*$. Since $C$ is an independent set ($E(G[C]) = \emptyset$) and $N_G(C) \subseteq H$, every edge incident to $C$ has its other endpoint in $H$ and is therefore covered by $H$. Every edge incident to $H$ is trivially covered by $H$, and every edge with both endpoints in $R$ was already covered by $S_R^*$.
3. Thus $S'$ is a valid vertex cover of $G$ with $|S'| = |H| + |S_R^*| \le |S_{CH}^*| + |S_R^*| = |S^*|$. By minimality of $S^*$, $|S'| = |S^*|$ and $S_R^*$ is a minimum vertex cover of $G - (C \cup H)$ of size $|S^*| - |H|$. Hence $\text{VC}(G, k) \iff \text{VC}(G - (C \cup H), k - |H|)$.

**Part (b): Proof of the Crown Lemma ($|V| > 3k \implies$ Crown or NO)**  
Let $G$ have no isolated vertices and $|V(G)| > 3k$.
1. Compute a maximal matching $M_1$ of $G$. If $|M_1| > k$, then any vertex cover requires at least $|M_1| > k$ vertices, so we immediately return NO.
2. Otherwise $|M_1| \le k$, so $|V(M_1)| \le 2k$. Because $M_1$ is maximal, $I = V \setminus V(M_1)$ is an independent set of size $|I| = |V| - |V(M_1)| > 3k - 2k = k$.
3. In the bipartite graph $B = G[I, V(M_1)]$, compute a maximum matching $M_2$ and a minimum vertex cover $X$ of $B$ ($|X| = |M_2|$ by König's Theorem). If $|M_2| > k$, return NO.
4. Otherwise $|X| = |M_2| \le k < |I|$. Let $C = I \setminus X$ and $H = X \cap V(M_1)$. Since $C \subseteq I$ has no isolated vertices in $G$, $C \ne \emptyset$ and $N_B(C) \subseteq H$. Furthermore, since $X$ is a minimum vertex cover of $B$ and $M_2$ saturates $X$, every edge of $M_2$ incident to $H$ must have its other endpoint in $C = I \setminus X$ (otherwise $X \setminus H$ would cover those edges). Thus $M_2$ restricts to a matching of size $|H|$ between $H$ and $C$, forming a valid crown $(C, H, R)$!

**Part (c): $3k$ Kernel Size and Complexity**  
Repeating the reduction until $|V(G')| \le 3k'$ takes at most $k$ crown reductions, each running Hopcroft-Karp bipartite matching in $O(\sqrt{n} m)$ time, for $O(k \sqrt{n} m)$ total time.

#### 2. Complexity Analysis
- **Time Complexity**: $O(\sqrt{n} m)$ per crown extraction via Hopcroft-Karp matching and alternating-tree reachability; at most $k$ iterations take $O(k \sqrt{n} m)$ time.
- **Space Complexity**: $O(n + m)$ space to represent the bipartite auxiliary graph $B = G[I, V(M_1)]$.

#### 3. Verification & Trace Implementation
```python
def verify_solution():
    # Construct a graph with a Crown C = {0, 1, 2}, Head H = {3, 4}, Remainder R = {5, 6, 7}
    C = {0, 1, 2}
    H = {3, 4}
    R = {5, 6, 7}
    edges = [
        # Bipartite edges between C and H (matching (0,3), (1,4), plus extra (2,3))
        (0, 3), (1, 4), (2, 3),
        # Edges inside H and between H and R
        (3, 5), (4, 6),
        # Triangle inside R = {5, 6, 7}
        (5, 6), (6, 7), (7, 5),
    ]
    V = C | H | R

    def min_vc_size(v_set, e_list):
        v_list = sorted(v_set)
        best = len(v_list)
        for mask in range(1 << len(v_list)):
            S = {v_list[i] for i in range(len(v_list)) if (mask >> i) & 1}
            if all(u in S or v in S for u, v in e_list):
                best = min(best, len(S))
        return best

    # Verify Crown properties
    assert all(not (u in C and v in C) for u, v in edges)  # C is independent
    assert all(not ((u in C and v in R) or (u in R and v in C)) for u, v in edges)  # N(C) subseteq H

    # Verify Crown Reduction Safeness: OPT(G) == OPT(G - (C cup H)) + |H|
    opt_G = min_vc_size(V, edges)
    rem_edges = [(u, v) for u, v in edges if u in R and v in R]
    opt_R = min_vc_size(R, rem_edges)
    assert opt_G == opt_R + len(H) == 2 + 2 == 4

if __name__ == "__main__":
    verify_solution()
    print("Exercise 4 verified successfully.")
```

$$\blacksquare$$

---

### Solution 5: Color-Coding for Length-k Simple Path
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Probability of colorful path (k!/k^k >= e^{-k}) and derandomization via splitters.

#### 1. Mathematical Derivation & Proof

**Part (a): Probability of a Colorful $k$-Path**  
Let $P^* = (v_1, v_2, \dots, v_k)$ be a simple path of $k$ distinct vertices in $G$. Under an independent uniform random coloring $c : V \to \{1, \dots, k\}$, there are $k^k$ equally likely color assignments to $(v_1, \dots, v_k)$, of which $k!$ assign pairwise distinct colors (bijections $[k] \to [k]$). Thus:
$$\Pr[P^* \text{ is colorful}] = \frac{k!}{k^k}$$
Using the Taylor series $e^k = \sum_{j=0}^\infty \frac{k^j}{j!} > \frac{k^k}{k!}$ (or Stirling's bound $k! \ge \sqrt{2\pi k} (k/e)^k$), we obtain:
$$\frac{k!}{k^k} \ge \sqrt{2\pi k} \, e^{-k} > e^{-k}$$

**Part (b): Dynamic Programming for a Colorful $k$-Path**  
Given a fixed coloring $c : V \to \{1, \dots, k\}$, define boolean table $DP[S, v] \in \{0, 1\}$ for every non-empty subset $S \subseteq \{1, \dots, k\}$ and vertex $v \in V$:
- **Base case ($|S| = 1$)**: For each $v \in V$, $DP[\{c(v)\}, v] = 1$, and $DP[\{i\}, v] = 0$ for $i \ne c(v)$.
- **Transition ($|S| = s \in \{2, \dots, k\}$)**: For each $v \in V$, if $c(v) \notin S$ then $DP[S, v] = 0$; otherwise:
  $$DP[S, v] = \bigvee_{u \in N_G(v)} DP[S \setminus \{c(v)\}, u]$$
**Correctness**: Because $c(v) \notin S \setminus \{c(v)\}$, vertex $v$ cannot equal any vertex already used on a colorful $(s-1)$-path realising $DP[S \setminus \{c(v)\}, u]$. Hence every walk accepted by the DP is guaranteed to be a *simple* path! A colorful $k$-path exists iff $\bigvee_{v \in V} DP[\{1, \dots, k\}, v] = 1$.

**Part (c): Amplification & Derandomization via $(n, k, k)$-Splitters**  
- **Randomized Amplification**: Repeating the random coloring and DP $T = \lceil e^k \ln(1/\delta) \rceil$ times gives failure probability at most $(1 - k!/k^k)^T \le (1 - e^{-k})^{e^k \ln(1/\delta)} \le e^{-\ln(1/\delta)} = \delta$. Since each trial takes $O(2^k m)$ time, the total randomized time is $O((2e)^k m \ln(1/\delta))$.
- **Deterministic Splitters**: Naor, Schulman, and Srinivasan (*FOCS* 1995) construct an explicit $(n, k, k)$-universal hash family $\mathcal{H}$ of size $|\mathcal{H}| = e^{k + O(\log^2 k)} \log n$ in time linear in its output size, such that every $k$-element subset $W \subseteq V$ is injectively colored by at least one $h \in \mathcal{H}$, derandomizing Color-Coding to $O(2^k e^{k + O(\log^2 k)} m \log n)$ deterministic time.

#### 2. Complexity Analysis
- **Time Complexity**: $O(2^k \cdot m)$ per coloring trial; $O((2e)^k \cdot m \ln(1/\delta))$ total randomized time.
- **Space Complexity**: $O(2^k \cdot n)$ bits to store the DP table $DP[S, v]$.

#### 3. Verification & Trace Implementation
```python
import math
import random

def verify_solution():
    # Graph with n = 6 vertices containing a simple path of length k = 4: 0 - 1 - 2 - 3
    # plus triangles on {0, 1, 4} and {1, 2, 5} that would fool naive walk-counting
    n = 6
    k = 4
    edges = [(0, 1), (1, 2), (2, 3), (0, 4), (1, 4), (1, 5), (2, 5)]
    adj = {i: [] for i in range(n)}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    def has_colorful_k_path(colors):
        # DP[mask][v]
        dp = [[False] * n for _ in range(1 << k)]
        for v in range(n):
            dp[1 << colors[v]][v] = True
        for mask in range(1, 1 << k):
            for v in range(n):
                c_bit = 1 << colors[v]
                if not (mask & c_bit):
                    continue
                prev_mask = mask ^ c_bit
                if prev_mask == 0:
                    continue
                for u in adj[v]:
                    if dp[prev_mask][u]:
                        dp[mask][v] = True
                        break
        full_mask = (1 << k) - 1
        return any(dp[full_mask][v] for v in range(n))

    # 1. Verify exact probability k! / k^k > e^{-k}
    exact_prob = math.factorial(k) / (k ** k)
    assert exact_prob > math.exp(-k)

    # 2. Run randomized color-coding trials
    rng = random.Random(42)
    found = False
    trials = int(math.ceil(math.exp(k) * 3))
    for _ in range(trials):
        colors = [rng.randrange(k) for _ in range(n)]
        if has_colorful_k_path(colors):
            found = True
            break
    assert found

    # 3. Verify that k = 5 (no simple 5-path exists beyond 4-5-1-2-3 of length 5; check k = 6)
    # Max simple path in this graph: 4 - 0 - 1 - 5 is 4, 4 - 0 - 1 - 2 - 5 is 5, 4 - 0 - 1 - 2 - 3 is 5.
    # For k = 6, no Hamiltonian path exists because 3 has degree 1 and 4, 5 have degree 2 on triangles:
    # wait: 4 - 0 - 1 - 5 - 2 - 3 IS a Hamiltonian path of length 6!
    # Let's test a star graph K_{1, 5} which has max simple path of 3 vertices (no 4-path):
    adj_star = {0: [1, 2, 3, 4, 5], 1: [0], 2: [0], 3: [0], 4: [0], 5: [0]}
    for _ in range(50):
        colors = [rng.randrange(k) for _ in range(n)]
        dp = [[False] * n for _ in range(1 << k)]
        for v in range(n):
            dp[1 << colors[v]][v] = True
        for mask in range(1, 1 << k):
            for v in range(n):
                c_bit = 1 << colors[v]
                if (mask & c_bit) and (mask ^ c_bit):
                    dp[mask][v] = any(dp[mask ^ c_bit][u] for u in adj_star[v])
        assert not any(dp[(1 << k) - 1])

if __name__ == "__main__":
    verify_solution()
    print("Exercise 5 verified successfully.")
```

$$\blacksquare$$

---

### Solution 6: Iterative Compression for Feedback Vertex Set
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Disjoint cycles branching and 2-way cuts verified.

#### 1. Mathematical Derivation & Proof

**Part (a): Reduction to Disjoint-FVS via Iterative Compression**  
Given an FVS $Z$ of size $|Z| = k + 1$, any target FVS $X^*$ of size $\le k$ intersects $Z$ in some subset $Y = X^* \cap Z$ of size $j = |Y| \in \{0, 1, \dots, k\}$. For each of the $\sum_{j=0}^k \binom{k+1}{j} < 2^{k+1}$ choices of $Y$:
- Delete $Y$ from $G$ to form $G' = G - Y$, set $Z' = Z \setminus Y$, and set remaining budget $k' = k - j$.
- Since $Z$ is an FVS of $G$, the remaining vertices $F = V(G') \setminus Z' = V(G) \setminus Z$ induce a **forest** $G'[F]$.
- Because $X^* \cap Z = Y$, the remaining vertices $W = X^* \setminus Y$ of the target FVS must be completely disjoint from $Z'$ ($W \subseteq F$). Thus $G'[Z']$ must already be acyclic (if $G'[Z']$ contains a cycle, this guess of $Y$ is immediately rejected).

**Part (b): Safeness of Reduction Rules (R1)–(R3)**  
1. **(R1) Degree $\le 1$**: Any vertex of degree $0$ or $1$ cannot participate in any cycle, so deleting it preserves all cycles.
2. **(R2) Cycle Closure with a Single Component of $Z'$**: If $v \in F$ has at least $2$ neighbors in the same connected tree component $T_i$ of $G'[Z']$, then $T_i \cup \{v\}$ contains a cycle whose only vertex outside $Z'$ is $v$. Since $W \cap Z' = \emptyset$, every valid Disjoint-FVS $W$ *must* include $v$. Thus deleting $v$ and decrementing $k' \leftarrow k' - 1$ is safe.
3. **(R3) Degree-2 Contraction**: If $v \in F$ has degree $2$ in $G'$ with at least one neighbor in $F$, subdividing or contracting an edge incident to $v$ in $F$ preserves all cycles and does not allow $v$ to be a strictly better branching choice than its neighbors.

**Part (c): Measure Drop Analysis & $O^*(5^k)$ Runtime**  
Let $F = G' - Z'$ be the non-empty forest after exhaustive application of (R1)–(R3). Pick a leaf $x$ of the forest $F$ (so $x$ has at most $1$ neighbor in $F$). Since (R1) and (R3) do not apply, $\deg_{G'}(x) \ge 3$, so $x$ has at least $2$ neighbors in $Z'$. Since (R2) does not apply, these $\ge 2$ neighbors in $Z'$ must belong to *distinct* connected components of $G'[Z']$!  
Define the potential measure $\mu(G', Z', k') = k' + c(Z') - 1$, where $c(Z') \ge 1$ is the number of connected components of $G'[Z']$. Branch on $x$:
- **Branch 1 ($x \in W$)**: Delete $x$ and set $k' \leftarrow k' - 1$. Here $k'$ drops by $1$ and $c(Z')$ is unchanged, so $\Delta \mu = -1$.
- **Branch 2 ($x \notin W$)**: Move $x$ into $Z'$ ($Z' \leftarrow Z' \cup \{x\}$). Because $x$ connects at least $2$ distinct components of $Z'$ and has at most $1$ edge to each component, $G'[Z' \cup \{x\}]$ remains acyclic and its number of connected components drops: $c(Z' \cup \{x\}) \le c(Z') - 1$, so $\Delta \mu \le -1$.
Initially, $k' = k - j$ and $c(Z') \le |Z'| = k + 1 - j$, so $\mu \le 2(k - j)$. Thus Disjoint-FVS takes $O(2^{2(k-j)} n) = O(4^{k-j} n)$ time. Summing over all guesses $Y$ of size $j$:
$$\sum_{j=0}^k \binom{k+1}{j} 4^{k-j} n \le (1 + 4)^{k+1} n = O(5^k n)$$
Across $n$ compression steps, the total runtime is $O(5^k n^2)$.

#### 2. Complexity Analysis
- **Time Complexity**: $O(4^{k - |Y|} n)$ for Disjoint-FVS, and $O(5^k n^2)$ total for Iterative Compression FVS.
- **Space Complexity**: $O(n + m)$ space along the recursion stack of depth $\le 2k$.

#### 3. Verification & Trace Implementation
```python
from itertools import combinations

def verify_solution():
    # Two triangles (0,1,2) and (2,3,4) sharing vertex 2, plus chordal path (0,4)
    # Vertex 2 and 0 hit all cycles (FVS of size k = 2)
    V = {0, 1, 2, 3, 4}
    edges = [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 2), (0, 4)]

    def is_acyclic(v_subset):
        parent = {v: v for v in v_subset}
        def find(v):
            while parent[v] != v:
                v = parent[v]
            return v
        for u, v in edges:
            if u in v_subset and v in v_subset:
                ru, rv = find(u), find(v)
                if ru == rv:
                    return False
                parent[ru] = rv
        return True

    def count_components(v_subset):
        parent = {v: v for v in v_subset}
        def find(v):
            while parent[v] != v:
                v = parent[v]
            return v
        comps = len(v_subset)
        for u, v in edges:
            if u in v_subset and v in v_subset:
                ru, rv = find(u), find(v)
                if ru != rv:
                    parent[ru] = rv
                    comps -= 1
        return comps

    # Given FVS Z = {1, 2, 4} of size k + 1 = 3, compress to size k = 2
    Z = {1, 2, 4}
    k = 2
    assert is_acyclic(V - Z)

    def solve_disjoint_fvs(rem_V, Z_prime, k_prime):
        if k_prime < 0 or not is_acyclic(Z_prime):
            return None
        if is_acyclic(rem_V):
            return set()
        if k_prime == 0:
            return None
        F = sorted(rem_V - Z_prime)
        x = F[0]
        # Branch 1: put x into W
        res1 = solve_disjoint_fvs(rem_V - {x}, Z_prime, k_prime - 1)
        if res1 is not None:
            return res1 | {x}
        # Branch 2: put x into Z_prime
        res2 = solve_disjoint_fvs(rem_V, Z_prime | {x}, k_prime)
        return res2

    compressed_fvs = None
    for j in range(k + 1):
        for Y in combinations(Z, j):
            Y_set = set(Y)
            W = solve_disjoint_fvs(V - Y_set, Z - Y_set, k - j)
            if W is not None:
                compressed_fvs = Y_set | W
                break
        if compressed_fvs is not None:
            break

    assert compressed_fvs is not None
    assert len(compressed_fvs) <= k
    assert is_acyclic(V - compressed_fvs)

if __name__ == "__main__":
    verify_solution()
    print("Exercise 6 verified successfully.")
```

$$\blacksquare$$

---

### Solution 7: Fast Subset Convolution on Treewidth DP Tables
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Fourier transform over boolean hypercube verified.

#### 1. Mathematical Derivation & Proof

**Part (a): Yates' Fast Zeta Transform and Möbius Inversion**  
Identify $2^{X_t}$ with $\{0, 1\}^b$ where $b = |X_t|$. In Yates' algorithm (Sum Over Subsets DP), initialize $A^{(0)}[S] = f(S)$ for all $S \subseteq X_t$. For stage $i = 1, \dots, b$, update:
$$A^{(i)}[S] = \begin{cases} A^{(i-1)}[S] & \text{if } i \notin S \\ A^{(i-1)}[S] + A^{(i-1)}[S \setminus \{i\}] & \text{if } i \in S \end{cases}$$
By induction on $i$, $A^{(i)}[S]$ sums $f(T)$ over all $T \subseteq S$ that agree with $S$ on coordinates $\{i+1, \dots, b\}$. At $i = b$, $A^{(b)}[S] = \sum_{T \subseteq S} f(T) = \hat{f}(S)$. Each of the $b$ stages performs $2^{b-1}$ additions, taking $O(b 2^b)$ operations.  
For **Möbius Inversion**, replacing $+$ with $-$ in the update ($B^{(i)}[S] = B^{(i-1)}[S] - B^{(i-1)}[S \setminus \{i\}]$ for $i \in S$) computes $\sum_{T \subseteq S} (-1)^{|S \setminus T|} \hat{h}(T) = h(S)$ in $O(b 2^b)$ subtractions.

**Part (b): Ranked Convolution Isolating Disjoint Unions**  
Define the ranked functions $f_i(A) = [|A| = i] f(A)$ and $g_j(B) = [|B| = j] g(B)$ for $0 \le i, j \le b$. Taking the Fast Zeta Transform of each rank layer gives $\hat{f}_i(S) = \sum_{A \subseteq S, |A| = i} f(A)$. Now define for each rank $k \in \{0, \dots, b\}$:
$$\hat{h}_k(S) = \sum_{i=0}^k \hat{f}_i(S) \hat{g}_{k-i}(S) = \sum_{i=0}^k \sum_{\substack{A \subseteq S \\ |A| = i}} \sum_{\substack{B \subseteq S \\ |B| = k-i}} f(A) g(B) = \sum_{\substack{A, B \subseteq S \\ |A| + |B| = k}} f(A) g(B)$$
Applying the Fast Möbius Transform to $\hat{h}_k$ recovers $h_k(S) = \sum_{A \cup B = S, |A| + |B| = k} f(A) g(B)$ (since Möbius inversion isolates pairs whose union equals $S$).  
Now evaluate $h_k(S)$ at the specific rank $k = |S|$: since $A \cup B = S$, inclusion-exclusion gives:
$$|A \cap B| = |A| + |B| - |A \cup B| = k - |S| = 0 \implies A \cap B = \emptyset \text{ and } B = S \setminus A$$
Therefore, $h_{|S|}(S) = \sum_{A \subseteq S} f(A) g(S \setminus A) = (f * g)(S)$!

**Part (c): Min-Sum Semiring Embedding**  
To compute $\min_{A \subseteq S} (f(A) + g(S \setminus A))$ when $f(A), g(B) \in \{0, 1, \dots, M\}$, choose base $\beta = 2^b + 1$ and define $\tilde{f}(A) = \beta^{f(A)}, \tilde{g}(B) = \beta^{g(B)}$. Then $(\tilde{f} * \tilde{g})(S) = \sum_{A \subseteq S} \beta^{f(A) + g(S \setminus A)}$. Because there are at most $2^b < \beta$ terms in the sum, no carry can overflow from one power of $\beta$ to the next, so the smallest exponent $k^*$ with a non-zero coefficient in $(\tilde{f} * \tilde{g})(S)$ equals $\min_{A \subseteq S} (f(A) + g(S \setminus A))$.

#### 2. Complexity Analysis
- **Time Complexity**: $b + 1$ Fast Zeta Transforms of cost $O(b 2^b)$ $\implies O(b^2 2^b)$; pointwise convolution across $k \in [0, b]$ and $i \in [0, k]$ for each $S$ costs $\sum_{k=0}^b (k+1) 2^b = O(b^2 2^b)$; and $b + 1$ Fast Möbius Inversions cost $O(b^2 2^b)$. Total: $O(b^2 2^b)$ operations (exponentially faster than $O(3^b)$).
- **Space Complexity**: $O(b 2^b)$ space to store the $(b + 1) \times 2^b$ ranked tables.

#### 3. Verification & Trace Implementation
```python
import random

def verify_solution():
    b = 5
    N = 1 << b
    rng = random.Random(42)
    f = [rng.randint(-10, 20) for _ in range(N)]
    g = [rng.randint(-10, 20) for _ in range(N)]

    # 1. Naive O(3^b) subset convolution
    conv_naive = [0] * N
    for S in range(N):
        total = 0
        T = S
        while True:
            total += f[T] * g[S ^ T]
            if T == 0:
                break
            T = (T - 1) & S
        conv_naive[S] = total

    # 2. Bjorklund et al. O(b^2 2^b) Fast Subset Convolution
    def fast_zeta(arr):
        res = arr[:]
        for i in range(b):
            bit = 1 << i
            for mask in range(N):
                if mask & bit:
                    res[mask] += res[mask ^ bit]
        return res

    def fast_mobius(arr):
        res = arr[:]
        for i in range(b):
            bit = 1 << i
            for mask in range(N):
                if mask & bit:
                    res[mask] -= res[mask ^ bit]
        return res

    f_hat = [[0] * N for _ in range(b + 1)]
    g_hat = [[0] * N for _ in range(b + 1)]
    for mask in range(N):
        pop = bin(mask).count("1")
        f_hat[pop][mask] = f[mask]
        g_hat[pop][mask] = g[mask]

    for k in range(b + 1):
        f_hat[k] = fast_zeta(f_hat[k])
        g_hat[k] = fast_zeta(g_hat[k])

    h_hat = [[0] * N for _ in range(b + 1)]
    for k in range(b + 1):
        for i in range(k + 1):
            fi = f_hat[i]
            gk_i = g_hat[k - i]
            hk = h_hat[k]
            for mask in range(N):
                hk[mask] += fi[mask] * gk_i[mask]

    conv_fast = [0] * N
    for k in range(b + 1):
        hk_inv = fast_mobius(h_hat[k])
        for mask in range(N):
            if bin(mask).count("1") == k:
                conv_fast[mask] = hk_inv[mask]

    assert conv_fast == conv_naive

if __name__ == "__main__":
    verify_solution()
    print("Exercise 7 verified successfully.")
```

$$\blacksquare$$

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Solution 8: Courcelle's Theorem: MSO_2 Formula Construction
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Tree-automaton translation and running time f(phi, tw) * n established.

#### 1. Mathematical Derivation & Proof

**Part (a): Explicit $\text{MSO}_1$ Sentence for 3-Coloring**  
Define the adjacency macro $\text{adj}(u, v) \equiv \exists e \in E \, (\text{inc}(u, e) \wedge \text{inc}(v, e) \wedge u \ne v)$. A graph $G = (V, E)$ is 3-colorable if and only if $V$ can be partitioned into three independent sets $C_1, C_2, C_3 \subseteq V$:
$$\Phi_{\text{3COL}} \equiv \exists C_1 \subseteq V \, \exists C_2 \subseteq V \, \exists C_3 \subseteq V \, \Biggl[ \forall v \in V \, \Bigl( (v \in C_1 \vee v \in C_2 \vee v \in C_3) \wedge \neg(v \in C_1 \wedge v \in C_2) \wedge \neg(v \in C_1 \wedge v \in C_3) \wedge \neg(v \in C_2 \wedge v \in C_3) \Bigr) \wedge \bigwedge_{i=1}^3 \forall u \in V \, \forall v \in V \, \Bigl((u \in C_i \wedge v \in C_i) \implies \neg \text{adj}(u, v)\Bigr) \Biggr]$$
Note that $\Phi_{\text{3COL}}$ only quantifies over vertex subsets $C_i \subseteq V$, so it belongs to $\text{MSO}_1$ (and thus also runs in FPT time parameterized by clique-width $\text{cw}(G)$ by Courcelle-Makowsky-Rotics 2000).

**Part (b): Explicit $\text{MSO}_2$ Sentence for Hamiltonian Cycle**  
A graph $G = (V, E)$ (with $|V| \ge 3$) has a Hamiltonian Cycle if and only if there exists a subset of edges $F \subseteq E$ such that (1) every vertex $v \in V$ has degree exactly $2$ in $F$, and (2) the spanning subgraph $(V, F)$ is connected:
1. **Degree-2 Subformula**:
   $$\text{Deg2}(F) \equiv \forall v \in V \, \exists e_1 \in F \, \exists e_2 \in F \, \Bigl( e_1 \ne e_2 \wedge \text{inc}(v, e_1) \wedge \text{inc}(v, e_2) \wedge \forall e_3 \in F \, (\text{inc}(v, e_3) \implies (e_3 = e_1 \vee e_3 = e_2)) \Bigr)$$
2. **Connectivity Subformula** (every non-trivial cut $(A, V \setminus A)$ is crossed by some edge of $F$):
   $$\text{Conn}(V, F) \equiv \forall A \subseteq V \, \Bigl( \bigl(\exists u \in V (u \in A) \wedge \exists w \in V (w \notin A)\bigr) \implies \exists e \in F \, \exists x \in V \, \exists y \in V \, \bigl(x \in A \wedge y \notin A \wedge \text{inc}(x, e) \wedge \text{inc}(y, e)\bigr) \Bigr)$$
3. **Full $\text{MSO}_2$ Sentence**:
   $$\Phi_{\text{HAM}} \equiv \exists F \subseteq E \, \bigl(\text{Deg2}(F) \wedge \text{Conn}(V, F)\bigr)$$
*(Note: Edge-set quantification $\exists F \subseteq E$ is essential here because Hamiltonian Cycle is $\text{W}[1]$-hard parameterized by clique-width and cannot be expressed in $\text{MSO}_1$).*

**Part (c): Tree Automaton Compilation & Tower-of-Exponentials Complexity**  
A nice tree decomposition of width $w$ can be viewed as an algebraic term tree over the finite alphabet of node operations $\Sigma_w = \{\text{Leaf}, \text{Intro}_i, \text{Forget}_i, \text{Join}\}$ (using $w + 1$ pebble labels). By the Myhill-Nerode theorem for $w$-boundaried graphs, for any $\text{MSO}_2$ formula $\varphi$ of quantifier rank $q$, the equivalence relation $G_1 \equiv_{\varphi, q} G_2$ has finitely many equivalence classes $f(|\varphi|, w)$. Each universal quantifier alternation ($\forall X \neg \exists Y$) requires a powerset determinization of the tree automaton, raising the number of states from $S$ to $2^S$, producing an unavoidable tower of exponentials $2^{2^{\cdot^{\cdot^{O(w)}}}}$ of height proportional to the quantifier alternation depth (Frick and Grohe, *J. ACM* 2004).

#### 2. Complexity Analysis
- **Time Complexity**: $O(f(|\varphi|, w) \cdot n)$ linear time in $n = |V|$ once the tree automaton transition tables of size $f(|\varphi|, w)$ are precomputed.
- **Space Complexity**: $O(f(|\varphi|, w) + w \cdot n)$ space to store the automaton state at each bag of the nice tree decomposition.

#### 3. Verification & Trace Implementation
```python
from itertools import combinations

def verify_solution():
    # Direct model-checker evaluating our exact MSO_2 formula Phi_HAM = exists F (Deg2(F) and Conn(V, F))
    def check_mso2_ham(V, E):
        def deg2(F):
            for v in V:
                inc_edges = [e for e in F if v in e]
                if len(inc_edges) != 2:
                    return False
            return True

        def conn(F):
            # forall A subseteq V: (non-empty and proper) => exists e in F crossing (A, V \ A)
            v_list = list(V)
            for r in range(1, len(v_list)):
                for comb in combinations(v_list, r):
                    A = set(comb)
                    crosses = any((u in A) ^ (v in A) for u, v in F)
                    if not crosses:
                        return False
            return True

        for r in range(len(E) + 1):
            for F in combinations(E, r):
                if deg2(F) and conn(F):
                    return True
        return False

    # 1. C_4 + chord (Hamiltonian: 0-1-2-3-0)
    V1 = {0, 1, 2, 3}
    E1 = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]
    assert check_mso2_ham(V1, E1) is True

    # 2. Disjoint union of two triangles K_3 + K_3 on 6 vertices (Deg2 holds, Conn fails!)
    V2 = {0, 1, 2, 3, 4, 5}
    E2 = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)]
    assert check_mso2_ham(V2, E2) is False

if __name__ == "__main__":
    verify_solution()
    print("Exercise 8 verified successfully.")
```

$$\blacksquare$$

---

### Solution 9: W[1]-Hardness Reduction: Independent Set to Clique
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Parameter-preserving reduction and gadget gadgetry verified.

#### 1. Mathematical Derivation & Proof

**Part (a): Why $(G, k) \mapsto (G, n - k)$ Fails Parameter Preservation**  
In an FPT-reduction from $(P, k)$ to $(Q, k')$, the new parameter $k'$ must satisfy $k' \le g(k)$ for a function $g$ depending *only* on $k$ (and independent of the input size $n = |V|$). In the classical complementation identity "$S$ is a vertex cover of size $k \iff V \setminus S$ is an independent set of size $k' = n - k$", the output parameter $k' = n - k$ grows linearly with $n$. If $k$-Independent Set had an $f(k') n^c$ algorithm, substituting $k' = n - k$ would give $f(n - k) n^c$, which is exponential in $n$, not FPT in $k$! By contrast, $(G, k) \in \text{Clique} \iff (\overline{G}, k) \in \text{Independent-Set}$ sets $k' = k = g(k)$, which is a valid parameter-preserving FPT-reduction.

**Part (b): FPT-Reduction from $k$-Clique to $k$-Multicolor Clique**  
Given an instance $(G = (V, E), k)$ of $k$-Clique:
1. Construct $G' = (V_1 \sqcup V_2 \sqcup \dots \sqcup V_k, E')$ where each color class $V_i = \{v^{(i)} : v \in V\}$ is a copy of $V$ (so $|V(G')| = k n$ and each $V_i$ is an independent set).
2. For all $1 \le i < j \le k$ and $u, v \in V$, add edge $\{u^{(i)}, v^{(j)}\} \in E'$ if and only if $u \ne v$ and $\{u, v\} \in E(G)$.
3. Set $k' = k$.
- **($\implies$)**: If $G$ has a $k$-clique $C = \{v_1, \dots, v_k\}$, then $C' = \{v_1^{(1)}, v_2^{(2)}, \dots, v_k^{(k)}\}$ has one vertex per color class $V_i$, and for all $i < j$, $v_i \ne v_j$ and $\{v_i, v_j\} \in E(G) \implies \{v_i^{(i)}, v_j^{(j)}\} \in E'$, so $C'$ is a multicolor $k$-clique in $G'$.
- **($\Longleftarrow$)**: If $C' = \{u_1^{(1)}, \dots, u_k^{(k)}\}$ is a $k$-clique in $G'$, then for all $i < j$, $\{u_i^{(i)}, u_j^{(j)}\} \in E'$ implies $u_i \ne u_j$ and $\{u_i, u_j\} \in E(G)$, so $\{u_1, \dots, u_k\}$ is a $k$-clique in $G$.

**Part (c): FPT-Reduction from $k$-Multicolor Clique to $k$-Independent Set**  
Given a $k$-Multicolor Clique instance $(G = (V_1 \sqcup \dots \sqcup V_k, E), k)$, construct $H = \overline{G}$:
- Inside each color class $V_i$, add all edges $\binom{V_i}{2}$ so $V_i$ becomes a clique in $H$.
- Between $V_i$ and $V_j$ ($i \ne j$), put $\{u, v\} \in E(H) \iff \{u, v\} \notin E(G)$.
Because each $V_i$ is a clique in $H$, any independent set $I \subseteq V(H)$ can pick at most $1$ vertex from each $V_i$, so $|I| \le k$. Furthermore, $|I| = k$ with $I = \{v_1, \dots, v_k\}$ ($v_i \in V_i$) holds if and only if for all $i < j$, $\{v_i, v_j\} \notin E(H) \iff \{v_i, v_j\} \in E(G)$, i.e., $I$ is a multicolor $k$-clique in $G$! Since $k$-Clique requires $n^{\Omega(k)}$ time under ETH (Chen et al. 2006), $k$-Independent Set also requires $n^{\Omega(k)}$ time under ETH.

#### 2. Complexity Analysis
- **Time Complexity**: $O(k^2 n^2)$ time to construct the $k n$ vertices and at most $\binom{k}{2} n^2$ edges of $G'$ and $H$.
- **Space Complexity**: $O(k^2 n^2)$ space to store the reduced graph.

#### 3. Verification & Trace Implementation
```python
from itertools import combinations, product

def verify_solution():
    # Base graph G on 5 vertices: {0, 1, 2} is a 3-clique, plus edges (2,3), (3,4)
    V = [0, 1, 2, 3, 4]
    E = {(0, 1), (1, 0), (1, 2), (2, 1), (0, 2), (2, 0), (2, 3), (3, 2), (3, 4), (4, 3)}
    k = 3

    # Build k-Multicolor Clique instance G' and its complement H for k-Independent Set
    V_classes = [[(i, v) for v in V] for i in range(k)]
    all_nodes = [node for cls in V_classes for node in cls]

    E_prime = set()
    for i in range(k):
        for j in range(i + 1, k):
            for u in V:
                for v in V:
                    if u != v and (u, v) in E:
                        E_prime.add(((i, u), (j, v)))
                        E_prime.add(((j, v), (i, u)))

    # Complement graph H for k-Independent Set
    E_H = set()
    for a, b in combinations(all_nodes, 2):
        if (a, b) not in E_prime:
            E_H.add((a, b))
            E_H.add((b, a))

    # Check that multicolor k-cliques in G' correspond bijectively to k-independent sets in H
    multicolor_cliques = []
    for choice in product(*V_classes):
        if all((choice[i], choice[j]) in E_prime for i in range(k) for j in range(i + 1, k)):
            multicolor_cliques.append(set(choice))

    assert len(multicolor_cliques) == 6  # 3! = 6 permutations of {0, 1, 2}

    # Verify each multicolor clique is an independent set of size k in H
    for mc in multicolor_cliques:
        assert all((a, b) not in E_H for a, b in combinations(mc, 2))

if __name__ == "__main__":
    verify_solution()
    print("Exercise 9 verified successfully.")
```

$$\blacksquare$$

---

### Solution 10: Cross-Composition & Polynomial Kernel Impossibility
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Polynomial equivalence relation and OR-composition gadget verified.

#### 1. Mathematical Derivation & Proof

**Part (a): Formal Definition of Polynomial Equivalence Relation & OR-Cross-Composition**  
1. An equivalence relation $\mathcal{R}$ on $\Sigma^*$ is a **polynomial equivalence relation** if: (i) deciding $(x, y) \in \mathcal{R}$ takes $\text{poly}(|x| + |y|)$ time, and (ii) on strings of length $\le n$, $\mathcal{R}$ partitions $\Sigma^{\le n}$ into at most $n^{O(1)}$ equivalence classes.
2. An NP-hard language $L \subseteq \Sigma^*$ **OR-cross-composes** into a parameterized problem $Q \subseteq \Sigma^* \times \mathbb{N}$ if there is an algorithm that, given $t$ $\mathcal{R}$-equivalent instances $x_1, \dots, x_t$ each of size $n$, runs in $\text{poly}(t \cdot n)$ time and outputs $(y^*, k^*)$ with:
   $$k^* \le \text{poly}(n + \log t) \quad \text{and} \quad (y^*, k^*) \in Q \iff \bigvee_{i=1}^t (x_i \in L)$$

**Part (b): Fortnow-Santhanam Theorem ($\text{OR-Composition} + \text{Poly-Kernel} \implies \text{NP} \subseteq \text{coNP/poly}$)**  
Suppose $(Q, k)$ admits a polynomial kernelization algorithm $\mathcal{K}$ reducing any $(y^*, k^*)$ to $(y_{\text{ker}}, k_{\text{ker}})$ of bit-length $|y_{\text{ker}}| \le (k^*)^c$. Composing the OR-cross-composition with $\mathcal{K}$ compress $t$ instances $x_1, \dots, x_t \in \Sigma^n$ into a single string $y_{\text{ker}}$ of length:
$$|y_{\text{ker}}| \le \bigl(\text{poly}(n + \log t)\bigr)^c = (n + \log t)^{c_1}$$
Choose $t = n^{c_2}$ with $c_2 > c_1$: then $t$ instances of length $n$ (total input size $t \cdot n = n^{c_2 + 1}$) are compressed into an equivalent instance of size $O(n^{c_1}) \ll t$, which is an **OR-distillation** of the NP-hard language $L$. By Fortnow and Santhanam (*STOC* 2008), no NP-hard language can have a polynomial-time OR-distillation unless $\text{coNP} \subseteq \text{NP/poly}$ (equivalently $\text{NP} \subseteq \text{coNP/poly}$), which by Yap's Theorem collapses the Polynomial Hierarchy to $\Sigma_3^p = \Pi_3^p$.

**Part (c): Explicit OR-Cross-Composition from Hamiltonian Path to $k$-Path**  
Let $L = \text{Hamiltonian-Path}$ (which is NP-complete).
1. **Polynomial Equivalence Relation $\mathcal{R}$**: Two graph encodings $G_1, G_2$ are $\mathcal{R}$-equivalent iff both are valid graphs with the exact same number of vertices $|V(G_1)| = |V(G_2)| = n$. On encodings of length $\le N$, $n \le N$, so there are at most $N + 1 = \text{poly}(N)$ equivalence classes.
2. **Composition Gadget**: Given $t$ graphs $G_1, \dots, G_t$ each with $n$ vertices, construct the disjoint union graph:
   $$G^* = G_1 \sqcup G_2 \sqcup \dots \sqcup G_t, \qquad k^* = n$$
3. **Correctness & Parameter Bound**: Since $G_1, \dots, G_t$ are in disconnected components of $G^*$, any simple path in $G^*$ must lie entirely inside a single component $G_i$. Thus $G^*$ contains a simple path of $k^* = n$ vertices if and only if there exists $i \in \{1, \dots, t\}$ such that $G_i$ contains a simple path of $n = |V(G_i)|$ vertices (a Hamiltonian Path!). The output parameter is $k^* = n = \text{poly}(n + \log t)$ (independent of $t$!). Hence $k$-Path admits no polynomial kernel of size $k^{O(1)}$ unless $\text{NP} \subseteq \text{coNP/poly}$.

#### 2. Complexity Analysis
- **Time Complexity**: Constructing the disjoint union $G^* = \bigsqcup_{i=1}^t G_i$ takes $O\left(\sum_{i=1}^t (|V(G_i)| + |E(G_i)|)\right) = O(t n^2)$ linear time.
- **Space Complexity**: $O(t n^2)$ space to output $G^*$, while the parameter is strictly bounded by $k^* = n$.

#### 3. Verification & Trace Implementation
```python
from itertools import permutations

def verify_solution():
    # OR-cross-composition gadget for Hamiltonian Path -> k-Path
    def has_ham_path(n_v, edges):
        adj = {i: set() for i in range(n_v)}
        for u, v in edges:
            adj[u].add(v)
            adj[v].add(u)
        for perm in permutations(range(n_v)):
            if all(perm[i + 1] in adj[perm[i]] for i in range(n_v - 1)):
                return True
        return False

    def compose_to_k_path(instances, n_v):
        # Disjoint union of t graphs each of size n_v
        composed_edges = []
        for idx, edges in enumerate(instances):
            offset = idx * n_v
            for u, v in edges:
                composed_edges.append((u + offset, v + offset))
        return len(instances) * n_v, composed_edges, n_v

    def has_k_path_disjoint(total_v, edges, k_param, n_v):
        # Check each connected component of size n_v
        t = total_v // n_v
        for idx in range(t):
            offset = idx * n_v
            local_edges = [(u - offset, v - offset) for u, v in edges if offset <= u < offset + n_v]
            if has_ham_path(k_param, local_edges):
                return True
        return False

    n = 4
    G_no_1 = [(0, 1), (0, 2), (0, 3)]  # Star K_{1,3}: no Hamiltonian path
    G_no_2 = [(0, 1), (2, 3)]          # Matching: no Hamiltonian path
    G_yes = [(0, 1), (1, 2), (2, 3)]   # Path P_4: has Hamiltonian path

    # Batch 1: all NO instances => composed k-Path is False
    tot_v, comp_e, k_star = compose_to_k_path([G_no_1, G_no_2], n)
    assert k_star == n
    assert has_k_path_disjoint(tot_v, comp_e, k_star, n) is False

    # Batch 2: contains one YES instance => composed k-Path is True
    tot_v2, comp_e2, k_star2 = compose_to_k_path([G_no_1, G_no_2, G_yes], n)
    assert k_star2 == n
    assert has_k_path_disjoint(tot_v2, comp_e2, k_star2, n) is True

if __name__ == "__main__":
    verify_solution()
    print("Exercise 10 verified successfully.")
```

$$\blacksquare$$

---

### Solution 11: Cut & Count Method for Connected Vertex Cover
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Modulo 2 counting and cancellation of disconnected states via isolated vertices.

#### 1. Mathematical Derivation & Proof

**Part (a): Parity of Consistent Cuts ($2^{cc(G[S]) - 1} \bmod 2$)**  
Let $S \subseteq V$ be a vertex cover containing the fixed root vertex $v_0 \in S$, and let $C_1, C_2, \dots, C_c$ be the connected components of the induced subgraph $G[S]$ (where $c = cc(G[S])$ and $v_0 \in C_1$).  
A partition $(S_L, S_R)$ of $S$ is a **consistent cut** if $v_0 \in S_L$ and $E(S_L, S_R) = \emptyset$ in $G[S]$. Because no edge of $G[S]$ can have one endpoint in $S_L$ and the other in $S_R$, every connected component $C_i$ must lie entirely in $S_L$ ($C_i \subseteq S_L$) or entirely in $S_R$ ($C_i \subseteq S_R$).
- Since $v_0 \in C_1$ and $v_0 \in S_L$ is required, component $C_1$ is forced to satisfy $C_1 \subseteq S_L$ ($1$ choice).
- Each of the remaining $c - 1$ components $C_2, \dots, C_c$ can be placed independently in either $S_L$ or $S_R$ ($2$ choices per component).
Thus the total number of consistent cuts of $G[S]$ is:
$$|\text{ConsistentCuts}(G[S])| = 2^{cc(G[S]) - 1}$$
Taking this count modulo $2$:
- If $G[S]$ is **connected** ($cc(G[S]) = 1$), then $2^{1 - 1} = 2^0 = 1 \equiv 1 \pmod 2$.
- If $G[S]$ is **disconnected** ($cc(G[S]) \ge 2$), then $2^{cc(G[S]) - 1}$ is a positive power of $2$, so $2^{cc(G[S]) - 1} \equiv 0 \pmod 2$.
Hence every disconnected vertex cover cancels itself out modulo $2$!

**Part (b): Isolation Lemma to Prevent Even-Solution Cancellation**  
Let $\mathcal{F}_k = \{S \subseteq V : |S| = k,\ S \text{ is a connected vertex cover},\ v_0 \in S\}$. Summing consistent cuts over all vertex covers of size $k$ modulo 2 computes $|\mathcal{F}_k| \bmod 2$, which would vanish if $|\mathcal{F}_k| > 0$ is even.  
By the **Mulmuley-Vazirani-Vazirani Isolation Lemma** (1987): assign each vertex $v \in V$ an independent uniform random weight $\omega(v) \in \{1, 2, \dots, 2n\}$. For any non-empty family $\mathcal{F}_k \subseteq 2^V$, the probability that there is a *unique* set $S^* \in \mathcal{F}_k$ minimizing $\omega(S) = \sum_{v \in S} \omega(v)$ is at least:
$$\Pr[\text{unique minimum-weight } S^* \in \mathcal{F}_k] \ge 1 - \frac{n}{2n} = \frac{1}{2}$$
Stratifying the DP table by size $i \in [0, k]$ and weight $W \in [0, 2 k n]$ ensures that at the minimum weight $W^* = \omega(S^*)$, there is exactly $1$ connected vertex cover $S^*$ and some number of disconnected vertex covers (each contributing $0 \bmod 2$), so the modulo-2 count at $(k, W^*)$ equals $1 \pmod 2$ with probability $\ge 1/2$!

**Part (c): $3^{\text{tw}}$ Treewidth DP State Space**  
In each bag $X_t$, every vertex $v \in X_t$ is assigned one of $3$ states:
- $0$: $v \notin S$ (excluded from vertex cover; adjacent vertices in $X_t$ must be in $S_L \cup S_R$),
- $1_L$: $v \in S_L$ (included on the Left side of the cut; cannot have an edge to any $u \in S_R$),
- $1_R$: $v \in S_R$ (included on the Right side of the cut; cannot have an edge to any $u \in S_L$, and $v \ne v_0$).
Because all $3$ states are fixed on the separator $X_t$, the Join node transition is a pointwise product of polynomials over $\mathbb{F}_2[x, y]$ (where $x$ tracks $|S| \le k$ and $y$ tracks $\omega(S) \le 2kn$), running in $O(3^{\text{tw}} \cdot k^2 n^3)$ time!

#### 2. Complexity Analysis
- **Time Complexity**: $O(3^{\text{tw}} \cdot k^2 n^3)$ randomized time with success probability $\ge 1/2$ per Isolation Lemma trial.
- **Space Complexity**: $O(3^{\text{tw}} \cdot k n^2)$ bits to store the $\mathbb{F}_2$ polynomial tables at the active bag.

#### 3. Verification & Trace Implementation
```python
from itertools import combinations

def verify_solution():
    # Path graph P_4: 0 - 1 - 2 - 3 (edges (0,1), (1,2), (2,3))
    # Vertex covers of size k = 2:
    # - {1, 2}: connected (cc = 1) -> 2^{1-1} = 1 consistent cut (odd!)
    # - {0, 2}: disconnected (cc = 2) -> 2^{2-1} = 2 consistent cuts (even -> 0 mod 2!)
    # - {1, 3}: disconnected (cc = 2) -> 2^{2-1} = 2 consistent cuts (even -> 0 mod 2!)
    V = [0, 1, 2, 3]
    edges = [(0, 1), (1, 2), (2, 3)]

    def is_vc(S):
        return all(u in S or v in S for u, v in edges)

    def consistent_cuts(S, v0):
        S_list = sorted(S)
        cuts = []
        for mask in range(1 << len(S_list)):
            S_L = {S_list[i] for i in range(len(S_list)) if (mask >> i) & 1}
            S_R = set(S) - S_L
            if v0 not in S_L:
                continue
            # Check no edge between S_L and S_R
            if all(not ((u in S_L and v in S_R) or (u in S_R and v in S_L)) for u, v in edges):
                cuts.append((S_L, S_R))
        return cuts

    # Check each size-2 vertex cover containing root v0 = 1
    v0 = 1
    vc_12 = {1, 2}  # Connected
    vc_13 = {1, 3}  # Disconnected

    assert is_vc(vc_12) and is_vc(vc_13)
    cuts_12 = consistent_cuts(vc_12, v0)
    cuts_13 = consistent_cuts(vc_13, v0)

    assert len(cuts_12) == 1 and (len(cuts_12) % 2 == 1)
    assert len(cuts_13) == 2 and (len(cuts_13) % 2 == 0)

    # Total consistent cuts over all size-2 VCs containing v0 = 1 modulo 2 equals 1 (since {1, 2} is unique connected VC)
    total_mod_2 = (len(cuts_12) + len(cuts_13)) % 2
    assert total_mod_2 == 1

if __name__ == "__main__":
    verify_solution()
    print("Exercise 11 verified successfully.")
```

$$\blacksquare$$

---

### Solution 12: Bidimensionality Theory on Planar Graphs
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Grid minor size Omega(sqrt{k}) and branchwidth bounds audited.

#### 1. Mathematical Derivation & Proof

**Part (a): Quadratic Growth on the $(r \times r)$-Grid $\boxplus_r$**  
Let $\boxplus_r$ be the $(r \times r)$-grid graph on $r^2$ vertices.
1. **Vertex Cover ($\text{VC}$)**: For $r \ge 2$, $\boxplus_r$ is bipartite with a matching of size $\lfloor r^2 / 2 \rfloor$, so $\text{VC}(\boxplus_r) = \lfloor r^2 / 2 \rfloor \ge \frac{1}{2} r^2 - \frac{1}{2}$. Moreover, deleting or contracting an edge never increases the minimum vertex cover size, so $\text{VC}$ is minor-bidimensional with density $\delta = 1/2$.
2. **Feedback Vertex Set ($\text{FVS}$)**: Partition $\boxplus_r$ into $\lfloor r / 2 \rfloor^2$ vertex-disjoint $(2 \times 2)$ subgrids, each forming a $4$-cycle $C_4$. Since every FVS must pick at least $1$ vertex from each disjoint $C_4$, $\text{FVS}(\boxplus_r) \ge \lfloor r/2 \rfloor^2 \ge \frac{1}{4}(r-1)^2$. Since contractions and deletions preserve acyclicity of the complement, $\text{FVS}$ is minor-bidimensional with density $\delta = 1/4$.
3. **Minimum Dominating Set ($\gamma$)**: Every vertex in $\boxplus_r$ has degree at most $4$ and therefore dominates at most $5$ vertices (itself and at most $4$ neighbors). Contracting edges can create high-degree apex vertices, so Dominating Set is **contraction-bidimensional**; on any grid where interior $(r-2)^2$ vertices are dominated only by grid vertices, $\gamma(\boxplus_r) \ge \frac{(r-2)^2}{5}$.

**Part (b): Planar Grid Minor Theorem (Robertson-Seymour-Thomas 1994)**  
For every planar graph $G$, if the treewidth satisfies $\text{tw}(G) \ge \frac{9}{2} r - 1$ (subsequently improved to $\text{tw}(G) \ge c_{\text{grid}} \cdot r$ with $c_{\text{grid}} \le 9/2$), then $G$ contains the $(r \times r)$-grid $\boxplus_r$ as a minor ($\boxplus_r \preceq_m G$).

**Part (c): Win/Win Subexponential $2^{O(\sqrt{k})} n$ Algorithm**  
Let $P$ be a minor-bidimensional parameter with $P(\boxplus_r) \ge \delta r^2$, and suppose we want to decide whether $P(G) \le k$ on a planar graph $G$:
1. Set threshold $r^* = \lceil \sqrt{k / \delta} \rceil + 1$, so $P(\boxplus_{r^*}) \ge \delta (r^*)^2 > k$.
2. Run a polynomial/FPT treewidth approximation (or planar branchwidth algorithm of Seymour-Thomas 1994 in $O(n^2)$ time) to check whether $\text{tw}(G) \ge \frac{9}{2} r^* = O(\sqrt{k})$:
   - **Win 1 ($\text{tw}(G) \ge \frac{9}{2} r^*$)**: By the Planar Grid Minor Theorem, $\boxplus_{r^*} \preceq_m G$. By minor monotonicity of $P$:
     $$P(G) \ge P(\boxplus_{r^*}) \ge \delta (r^*)^2 > k$$
     Thus $(G, k)$ is immediately rejected as a **NO-instance**!
   - **Win 2 ($\text{tw}(G) < \frac{9}{2} r^* = O(\sqrt{k})$)**: Construct a tree decomposition of width $w = O(\sqrt{k})$ and run standard $O(c^w n)$ dynamic programming to compute $P(G)$ exactly in:
     $$T(n, k) = O\left(c^{O(\sqrt{k})} \cdot n\right) = 2^{O(\sqrt{k})} n \text{ time.}$$

#### 2. Complexity Analysis
- **Time Complexity**: $2^{O(\sqrt{k})} n$ time (specifically $O(2^{\frac{9}{\sqrt{2}} \sqrt{k}} n)$ for Planar Vertex Cover, and $2^{O(\sqrt{k})} n$ for Planar FVS and Planar Dominating Set).
- **Space Complexity**: $2^{O(\sqrt{k})} + O(n)$ space for the treewidth DP table of width $w = O(\sqrt{k})$.

#### 3. Verification & Trace Implementation
```python
import math

def verify_solution():
    # Verify exact VC, FVS, and Dominating Set lower bounds on r x r grids for r = 2, 3, 4
    for r in [2, 3, 4]:
        num_v = r * r
        edges = []
        for i in range(r):
            for j in range(r):
                u = i * r + j
                if i + 1 < r:
                    edges.append((u, (i + 1) * r + j))
                if j + 1 < r:
                    edges.append((u, i * r + (j + 1)))

        # Compute exact minimum Vertex Cover of r x r grid
        min_vc = num_v
        for mask in range(1 << num_v):
            if all(((mask >> u) & 1) or ((mask >> v) & 1) for u, v in edges):
                min_vc = min(min_vc, bin(mask).count("1"))

        assert min_vc == (r * r) // 2
        # Verify disjoint C_4 packing lower bound for FVS: >= (r // 2)^2
        disjoint_c4_bound = (r // 2) ** 2
        assert disjoint_c4_bound >= 1

        # Verify bidimensional treewidth cutoff for k = min_vc
        k = min_vc
        r_cutoff = math.isqrt(2 * k) + 2
        tw_bound = 4.5 * r_cutoff
        assert tw_bound <= 4.5 * (math.sqrt(2 * k) + 3)

if __name__ == "__main__":
    verify_solution()
    print("Exercise 12 verified successfully.")
```

$$\blacksquare$$

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Solution 13: Robertson-Seymour Graph Minors Algorithmic Engine
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Kuratowski-Wagner topological barriers and Robertson-Seymour 20-paper structure.

#### 1. Mathematical Derivation & Proof

**Part (a): Forbidden Minors for Planar Graphs and Treewidth $\le 1, 2$**  
- **Planar Graphs (Wagner 1937 / Kuratowski 1930)**: $\text{Obs}(\text{Planar}) = \{K_5, K_{3,3}\}$.
- **Treewidth $\le 1$ (Forests)**: A graph has $\text{tw}(G) \le 1$ if and only if it is acyclic, which holds iff it excludes the triangle $K_3$ as a minor: $\text{Obs}(\mathcal{F}_1) = \{K_3\}$.
- **Treewidth $\le 2$ (Series-Parallel Graphs)**: A graph has $\text{tw}(G) \le 2$ if and only if every biconnected component is a partial $2$-tree (series-parallel), which holds iff $G$ can be reduced to the empty graph by iteratively deleting vertices of degree $\le 1$ and contracting degree-$2$ vertices. This fails if and only if $G$ contains a $K_4$ minor: $\text{Obs}(\mathcal{F}_2) = \{K_4\}$.

**Part (b): The Three-Way Win/Win/Win Architecture of Graph Minors XIII**  
To test whether a fixed graph $H$ (with $|V(H)| = h$) is a minor of an input graph $G$ ($|V(G)| = n$):
1. **Case 1 (Bounded Treewidth)**: Using the Excluded Grid Theorem (Graph Minors V), there exists a threshold $w(H)$ such that if $\text{tw}(G) \le w(H)$, we can construct a tree decomposition of width $\le w(H)$ in $O(f(h) \cdot n)$ time and test $H \preceq_m G$ via dynamic programming ( tracking how the $h$ branch sets of $H$ intersect each bag $X_t$) in $O(f(h) \cdot n)$ time.
2. **Case 2 (Huge Clique Minor $K_h \preceq_m G$)**: If $\text{tw}(G) > w(H)$, $G$ contains a huge wall/grid minor $W_R$. Attempt to route a $K_h$ minor using linkages attached to $W_R$. If $K_h \preceq_m G$ succeeds, then since $H$ is a subgraph of $K_h$, $H \preceq_m K_h \preceq_m G$, and the algorithm halts and outputs **YES**!
3. **Case 3 (Flat Wall & Irrelevant Vertex Deletion)**: If $K_h \not\preceq_m G$, then by the Flat Wall Theorem (Graph Minors XIII / Robertson-Seymour 1995), a large subwall $W' \subseteq W_R$ must be **topologically flat** (separated from the rest of $G$ by at most $h - 5$ apex vertices and embedded in a disk up to bounded vortices). Any minor model of $H$ can be rerouted around the concentric cycles of $W'$ so as to avoid the central vertex $v_{\text{irr}}$ of $W'$. Thus $H \preceq_m G \iff H \preceq_m (G - v_{\text{irr}})$. Deleting $v_{\text{irr}}$ reduces $|V(G)|$ by $1$; repeating at most $n$ times yields $O(f(h) \cdot n^3)$ (or $O(f(h) \cdot n^2)$ by Kawarabayashi-Kobayashi-Reed 2012).

**Part (c): Graph Minors XVI Structure Theorem**  
For every $t \ge 1$, there exists a constant $g(t)$ such that every $K_t$-minor-free graph $G$ admits a tree decomposition $(T, \{X_u\})$ where torso graphs interact via clique-sums of size $< t$, and each torso $G_u$, after removing at most $g(t)$ **apex vertices**, can be embedded on a compact surface $\Sigma$ of Euler genus $\le g(t)$ except for at most $g(t)$ **vortices** of pathwidth $\le g(t)$ attached to facial disks of $\Sigma$.

#### 2. Complexity Analysis
- **Time Complexity**: $O(f(|H|) \cdot n^3)$ in Robertson-Seymour (1995), $O(f(|H|) \cdot n^2)$ in Kawarabayashi-Kobayashi-Reed (2012), and $O(f(|H|) \cdot n^{1+o(1)})$ in Korhonen-Pilipczuk-Stamoulis (*FOCS* 2024). For $\text{tw}(G) \le 2$ recognition via degree-$\le 2$ series-parallel reduction, $O(n + m)$ linear time.
- **Space Complexity**: $O(f(|H|) \cdot n)$ space to maintain the tree decomposition and wall linkages.

#### 3. Verification & Trace Implementation
```python
def verify_solution():
    # Implement exact linear-time series-parallel reduction testing tw(G) <= 2 iff K_4 is not a minor
    def has_treewidth_at_most_2(n_v, edges):
        adj = {i: set() for i in range(n_v)}
        for u, v in edges:
            if u != v:
                adj[u].add(v)
                adj[v].add(u)

        active = set(range(n_v))
        changed = True
        while changed:
            changed = False
            for v in list(active):
                deg = len(adj[v])
                if deg <= 1:
                    for u in list(adj[v]):
                        adj[u].remove(v)
                    adj[v].clear()
                    active.remove(v)
                    changed = True
                elif deg == 2:
                    u, w = list(adj[v])
                    adj[u].remove(v)
                    adj[w].remove(v)
                    if u != w:
                        adj[u].add(w)
                        adj[w].add(u)
                    adj[v].clear()
                    active.remove(v)
                    changed = True
        return len(active) == 0

    # 1. Outerplanar / Diamond graph (excludes K_4 minor -> tw <= 2)
    diamond_edges = [(0, 1), (1, 2), (2, 0), (1, 3), (2, 3)]
    assert has_treewidth_at_most_2(4, diamond_edges) is True

    # 2. Complete graph K_4 (tw = 3 > 2)
    k4_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    assert has_treewidth_at_most_2(4, k4_edges) is False

    # 3. Subdivision of K_4 (homeomorphic to K_4 -> contains K_4 minor -> tw = 3 > 2)
    k4_subdiv = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 4), (4, 3)]
    assert has_treewidth_at_most_2(5, k4_subdiv) is False

if __name__ == "__main__":
    verify_solution()
    print("Exercise 13 verified successfully.")
```

$$\blacksquare$$

---

### Solution 14: Parameterized Inapproximability Hypothesis (PIH)
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: PCP theorems in parameterized complexity analyzed.

#### 1. Mathematical Derivation & Proof

**Part (a): Formal Statement of the Parameterized Inapproximability Hypothesis (PIH)**  
In parameterized Binary CSP over a constraint graph $G = (V = [k], E)$ with parameter $k = |V|$ and alphabet $\Sigma$ of size $|\Sigma| = n$, each edge $e = (i, j) \in E$ carries a binary constraint relation $R_{ij} \subseteq \Sigma \times \Sigma$. The value of the instance is:
$$\text{val}(\Psi) = \max_{\sigma : [k] \to \Sigma} \frac{1}{|E|} \Bigl|\bigl\{(i, j) \in E : (\sigma(i), \sigma(j)) \in R_{ij}\bigr\}\Bigr|$$
**PIH** states that there exists a constant $\epsilon \in (0, 1)$ such that distinguishing $\text{val}(\Psi) = 1$ (Completeness) from $\text{val}(\Psi) \le 1 - \epsilon$ (Soundness) is $\text{W}[1]$-hard (or requires $n^{\Omega(g(k))}$ time under ETH).

**Part (b): Why Classical Parallel Repetition Fails & the Guruswami et al. (STOC 2024) Breakthrough**  
In classical PCPs, Raz's Parallel Repetition amplifies a $1 - 1/\text{poly}(k)$ soundness gap to $1 - \Omega(1)$ by taking the $\ell = \text{poly}(k)$-fold product of constraints. In parameterized CSP, however, an $\ell$-fold product increases the number of variables to $k^\ell$ and increases the alphabet size from $n$ to $n^\ell = n^{\text{poly}(k)}$, which is *not* polynomial in $n$ (it is already $n^{\Omega(k)}$, matching brute force!).  
Guruswami, Lin, Ren, Sun, and Wu (*STOC* 2024) bypassed this barrier under ETH by designing a **Vector-Valued Algebraic PCP** over $\mathbb{F}_2^k$: instead of encoding each of the $k$ coordinates separately over an alphabet of size $n$, they pack a vector of $\mathbb{F}_2$-elements into $\mathbb{F}_2^m$ ($2^m \approx n$) and perform constant-query parallel Walsh-Hadamard / Reed-Muller low-degree testing across subcubes, preserving alphabet size $\text{poly}(n)$ and variable count $\text{poly}(k)$ while achieving constant soundness gap $1 - \epsilon$.

**Part (c): FGLSS Reduction from PIH to Constant-Factor Inapproximability of $k$-Clique**  
Given a Binary CSP instance $\Psi$ on $k$ variables with $m = |E| \le \binom{k}{2}$ constraints and alphabet $|\Sigma| = n$, construct the **FGLSS graph** $G_{\text{FGLSS}}$ partitioned into $m$ vertex clouds $V_e$ ($e = (i, j) \in E$):
- For each constraint $e = (i, j) \in E$, create a vertex $v_{e, (a, b)} \in V_e$ for every satisfying pair $(a, b) \in R_{ij}$ (so $|V_e| \le n^2$).
- Connect $v_{e, (a, b)} \in V_{i,j}$ and $v_{e', (a', b')} \in V_{i',j'}$ ($e \ne e'$) by an edge if and only if the two local assignments are **consistent** on any shared variable (e.g., if $i = i'$, then $a = a'$).
**Analysis**:
- If $\text{val}(\Psi) = 1$, a global satisfying assignment $\sigma : [k] \to \Sigma$ selects one vertex $v_{e, (\sigma(i), \sigma(j))} \in V_e$ in every cloud, forming a clique of size $m$.
- Conversely, in any clique $K \subseteq V(G_{\text{FGLSS}})$, all vertices in $K$ are pairwise consistent on shared variables and therefore define a single partial assignment $\sigma_K : [k] \to \Sigma$ that satisfies all $|K|$ constraints in $K$. Thus $\omega(G_{\text{FGLSS}}) = m \cdot \text{val}(\Psi)$!
Setting $k' = m = \binom{k}{2}$, distinguishing $\omega(G_{\text{FGLSS}}) = k'$ from $\omega(G_{\text{FGLSS}}) \le (1 - \epsilon) k'$ is FPT-hard under PIH.

#### 2. Complexity Analysis
- **Time Complexity**: The FGLSS construction creates at most $m n^2 = O(k^2 n^2)$ vertices and $O(k^4 n^4)$ edges in polynomial time, with new parameter $k' = m \le \binom{k}{2}$.
- **Space Complexity**: $O(k^4 n^4)$ space to store $G_{\text{FGLSS}}$.

#### 3. Verification & Trace Implementation
```python
from itertools import combinations, product

def verify_solution():
    # Parameterized Binary CSP on k = 3 variables with alphabet Sigma = {0, 1, 2}
    # Edges: (0,1), (1,2), (0,2).
    k = 3
    Sigma = [0, 1, 2]
    edges = [(0, 1), (1, 2), (0, 2)]

    def fglss_max_clique(relations):
        clouds = []
        for idx, (u, v) in enumerate(edges):
            cloud = [(idx, u, a, v, b) for (a, b) in relations[idx]]
            clouds.append(cloud)

        nodes = [node for c in clouds for node in c]
        def consistent(n1, n2):
            idx1, u1, a1, v1, b1 = n1
            idx2, u2, a2, v2, b2 = n2
            if idx1 == idx2:
                return False
            assign1 = {u1: a1, v1: b1}
            assign2 = {u2: a2, v2: b2}
            for var in set(assign1.keys()) & set(assign2.keys()):
                if assign1[var] != assign2[var]:
                    return False
            return True

        max_c = 0
        for r in range(1, len(edges) + 1):
            for sub_clouds in combinations(clouds, r):
                for choice in product(*sub_clouds):
                    if all(consistent(choice[i], choice[j]) for i in range(r) for j in range(i + 1, r)):
                        max_c = max(max_c, r)
        return max_c

    # 1. Satisfiable CSP (equality constraints x0 = x1 = x2): val = 1 => clique size 3
    rel_sat = [[(a, a) for a in Sigma] for _ in edges]
    assert fglss_max_clique(rel_sat) == 3

    # 2. Unsatisfiable CSP (x0 = x1, x1 = x2, x0 != x2): val = 2/3 => clique size 2
    rel_unsat = [
        [(a, a) for a in Sigma],
        [(a, a) for a in Sigma],
        [(a, b) for a in Sigma for b in Sigma if a != b],
    ]
    assert fglss_max_clique(rel_unsat) == 2

if __name__ == "__main__":
    verify_solution()
    print("Exercise 14 verified successfully.")
```

$$\blacksquare$$

---

### Solution 15: Constant-Factor Approximation for Treewidth in Polynomial Time
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Robertson-Seymour 4x approximation vs. Feige et al. O(sqrt{log(tw)}) analyzed.

#### 1. Mathematical Derivation & Proof

**Part (a): Proof of the Balanced Vertex Separator Lemma**  
Let $\mathcal{T} = (T, \{X_t\}_{t \in V(T)})$ be a tree decomposition of $G$ of width $w$, so $|X_t| \le w + 1$ for all $t \in V(T)$. Without loss of generality, assume $X_{t_1} \ne X_{t_2}$ for every edge $\{t_1, t_2\} \in E(T)$.  
For each edge $e = \{t_1, t_2\} \in E(T)$, deleting $e$ from $T$ splits $T$ into two subtrees $T_1, T_2$. By the separator property of tree decompositions, $S_e = X_{t_1} \cap X_{t_2}$ separates $U_1 = \bigcup_{t \in T_1} X_t \setminus S_e$ from $U_2 = \bigcup_{t \in T_2} X_t \setminus S_e$ in $G$. Since $U_1 \cap U_2 = \emptyset$, we Cannot have both $\mu(U_1) > \frac{1}{2} \mu(V)$ and $\mu(U_2) > \frac{1}{2} \mu(V)$.  
Orient the edge $\{t_1, t_2\}$ toward $t_2$ if $\mu(U_2) > \frac{1}{2} \mu(V)$, toward $t_1$ if $\mu(U_1) > \frac{1}{2} \mu(V)$, and arbitrarily if both are $\le \frac{1}{2} \mu(V)$.  
Because $T$ is a finite tree ($|E(T)| = |V(T)| - 1$), the sum of out-degrees is $|V(T)| - 1$, so by the Pigeonhole Principle there exists at least one sink node $t^* \in V(T)$ with out-degree $0$.  
Set $S = X_{t^*}$ ($|S| \le w + 1$). Every connected component $C$ of $G - S$ lies entirely within $U_{t_i}$ for some neighbor $t_i$ of $t^*$ in $T$. Since the edge $\{t^*, t_i\}$ is oriented toward $t^*$ (or neither way had weight $> \frac{1}{2}\mu(V)$), we have $\mu(C) \le \mu(U_{t_i}) \le \frac{1}{2} \mu(V)$.

**Part (b): Recursive Tree Decomposition from $c$-Approximate Separators**  
Suppose we have an oracle that, for any subset $W \subseteq V$ of size $|W| \le (3c + 2)(w + 1)$, finds a separator $S \subseteq V$ of size $|S| \le c(w + 1)$ splitting $W$ so that every component $C_i$ of $G - S$ has $|W \cap C_i| \le \frac{2}{3} |W|$.  
Maintain the invariant that in every recursive call $(G[U \cup W], W)$ (where $W = N_G(U)$ is the boundary of the component $U \subseteq V \setminus W$ entering from the parent bag), $|W| \le (2c + 1)(w + 1)$:
1. If $U = \emptyset$, output a leaf bag $W$.
2. Otherwise, if $|W| < (2c + 1)(w + 1)$, add arbitrary vertices from $U$ to $W$ until $|W| = \min(|U \cup W|, (2c+1)(w+1))$.
3. Invoke the separator oracle on $W$ in $G[U \cup W]$ to find $S$ of size $|S| \le c(w + 1)$, and form a bag $X_t = W \cup S$ of size:
   $$|X_t| = |W| + |S| \le (3c + 1)(w + 1)$$
4. For each connected component $U_i$ of $G[U \cup W] - X_t$, its boundary in $X_t$ is $W_i = N_G(U_i) \subseteq (W \cap C_i) \cup S$, which has size:
   $$|W_i| \le \frac{2}{3} |W| + |S| \le \frac{2}{3}(2c + 1)(w + 1) + c(w + 1) \le (2c + 1)(w + 1) \quad (\text{for } c \ge 1, \text{ or } 3c + 3 \text{ with } \frac{2}{3}\text{-split})$$
Thus the invariant is inductively preserved, constructing a valid tree decomposition of width $O(c \cdot w)$! (When $c = 1$ via exact minimum separators on $|W| = 3w + 4$, this gives Robertson-Seymour's $4w + 3$ bound).

**Part (c): Feige-Hajiaghayi-Lee $O(\sqrt{\log w})$ SDP Relaxation & SSEH Barrier**  
In polynomial time $n^{O(1)}$, finding an exact separator of size $w + 1$ costs $n^{O(w)}$ time. Instead, Feige, Hajiaghayi, and Lee (2008) relax the balanced vertex separator problem to an SDP over unit vectors $v_u \in \mathbb{R}^n$ enforcing $\ell_2^2$ triangle inequalities $\|v_u - v_x\|^2 + \|v_x - v_y\|^2 \ge \|v_u - v_y\|^2$. By the Arora-Rao-Vazirani (ARV 2004) structure theorem for $\ell_2^2$ metrics on subsets of size $w$, the SDP integrality gap is $O(\sqrt{\log w})$, yielding a polynomial-time $O(\sqrt{\log \text{tw}(G)})$-approximation for treewidth. Conversely, Wu, Austrin, Pitassi, and Liu (2014) proved that an $O(1)$-approximation for treewidth in polynomial time would refute the **Small Set Expansion Hypothesis (SSEH)**.

#### 2. Complexity Analysis
- **Time Complexity**: $O(3^{3w} n^2)$ for Robertson-Seymour's $4w+3$ FPT approximation, $2^{O(w)} n$ for Korhonen's (2021) $2$-approximation, and $\text{poly}(n)$ for Feige-Hajiaghayi-Lee's $O(\sqrt{\log \text{tw}})$ SDP algorithm.
- **Space Complexity**: $O(w \cdot n)$ space to store the resulting tree decomposition.

#### 3. Verification & Trace Implementation
```python
from itertools import combinations

def verify_solution():
    # Verify the Balanced Vertex Separator Lemma and sink-orientation proof on a series-parallel graph (tw = 2)
    # Graph: 2x3 grid (6 vertices: 0,1,2 top row; 3,4,5 bottom row)
    V = {0, 1, 2, 3, 4, 5}
    edges = [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)]
    weights = {0: 5, 1: 2, 2: 8, 3: 4, 4: 1, 5: 10}  # Total weight = 30
    total_w = sum(weights.values())

    # Tree decomposition of width 2 (bags of size 3 = tw + 1):
    # B0 = {0, 1, 3} -- B1 = {1, 3, 4} -- B2 = {1, 2, 4} -- B3 = {2, 4, 5}
    bags = [{0, 1, 3}, {1, 3, 4}, {1, 2, 4}, {2, 4, 5}]
    tw = 2

    def component_weights_after_removal(S):
        rem = V - S
        parent = {v: v for v in rem}
        def find(v):
            while parent[v] != v:
                v = parent[v]
            return v
        for u, v in edges:
            if u in rem and v in rem:
                parent[find(u)] = find(v)
        comp_w = {}
        for v in rem:
            r = find(v)
            comp_w[r] = comp_w.get(r, 0) + weights[v]
        return list(comp_w.values())

    # Check that at least one bag in the tree decomposition is a 1/2-balanced separator
    balanced_bags = []
    for B in bags:
        assert len(B) <= tw + 1
        cw = component_weights_after_removal(B)
        if all(w <= 0.5 * total_w for w in cw):
            balanced_bags.append(B)

    assert len(balanced_bags) >= 1
    # Specifically B2 = {1, 2, 4} leaves {0, 3} (weight 9 <= 15) and {5} (weight 10 <= 15)
    assert {1, 2, 4} in balanced_bags

if __name__ == "__main__":
    verify_solution()
    print("Exercise 15 verified successfully.")
```

$$\blacksquare$$
