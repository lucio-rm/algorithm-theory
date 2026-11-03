# Reductions and Complexity — Complete Solutions (`solutions.md`)

**Module**: `01.07` — Reductions and Computational Complexity  
**Companion Problem Set**: [`problems.md`](problems.md)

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
- Furthermore, $x_3 \to \neg x_2$, $\neg x_2 \to x_1$.
- Thus, $x_1 \to x_3 \to \neg x_2 \to x_1$ forms a directed cycle: $C_A = \{x_1, x_3, \neg x_2\}$.
- By contrapositive symmetry, the negations must form an inverted SCC:
  $\neg x_1 \to \neg x_3 \to \neg x_1$? From $\neg x_3 \to \neg x_1$ and $\neg x_1 \to x_2 \to \neg x_3 \implies C_B = \{\neg x_1, \neg x_3, x_2\}$.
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

Edges in the condensation DAG:
- $C_A \to \text{SCC}_1$ (since $x_1 \to \neg x_4$)
- $C_A \to \text{SCC}_2$ (since $\neg x_2 \to x_4$)
- $\text{SCC}_1 \to C_B$ (since $\neg x_4 \to x_2$)
- $\text{SCC}_2 \to C_B$ (since $x_4 \to \neg x_1$)
- Also $C_A \to C_B$ (e.g., $x_1 \to x_3 \to \neg x_2 \to \dots \to C_B$).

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
  For $x_4$: $\text{SCC}_2 = \{x_4\}$ leads to $C_B$. Setting $x_4 = \text{False}$ (so $\neg x_4 = \text{True}$) or $x_4 = \text{True}$.
  Setting $x_4 = \text{True}$: clause 4 $(x_2 \lor x_4)$ is True; clause 5 $(\neg x_4 \lor \neg x_1)$ is True since $\neg x_1$ is True.
  **Satisfying assignment**: $(x_1, x_2, x_3, x_4) = (\text{False}, \text{True}, \text{False}, \text{True})$.

---

### Solution 2: Polynomial-Time Certificate Verification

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
- **Verification Time**: $O(n)$ with adjacency matrix or hash set lookup, $O(n \log n)$ or $O(n + |E|)$ with adjacency list. Strictly polynomial $O(|V| + |E|)$.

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
- **Verification Time**: $O(n)$ steps after $O(|T|)$ setup: $O(|T| + n)$ time.

---

## Level 1 — Elementary Modeling & Valid Reductions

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
If a polynomial-time reduction $g: \text{3-SAT} \to \text{2-SAT}$ existed, then every 3-SAT instance could be converted in poly-time to 2-SAT and solved in linear time $O(V + E)$ by the SCC algorithm. Because 3-SAT is NP-complete, this would imply that every problem in $\mathbf{NP}$ can be solved in polynomial time: it would prove $\mathbf{P} = \mathbf{NP}$.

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

Since each clause is replaced by at most $O(k)$ clauses and $O(k)$ variables, the reduction runs in $O(|x|)$ time and preserves satisfiability.

---

### Solution 5: Half-Clique from Clique

#### 1. Membership in NP
Given graph $G$ on $n$ vertices, a certificate is a subset of $n/2$ vertices. A verifier checks in $O(n^2)$ time that all $\binom{n/2}{2}$ pairs have an edge in $G$. Thus Half-Clique $\in \mathbf{NP}$.

#### 2. Reduction from Clique
Given an arbitrary instance $\langle G = (V, E), k \rangle$ of Clique with $|V| = n$:
We construct a new graph $G' = (V', E')$ such that $G'$ has a clique of size $|V'|/2$ if and only if $G$ has a clique of size $k$.
Let $n = |V|$. We consider three cases depending on the relation between $k$ and $n/2$:

- **Case 1: $k = n/2$**: $G' = G$, and the question is already a Half-Clique instance.
- **Case 2: $k < n/2$**: We must add dummy vertices that cannot be included in any clique.
  Add $p$ isolated vertices $I = \{u_1, \dots, u_p\}$ with no incident edges.
  The new graph has $|V'| = n + p$ vertices, and its maximum clique size is unchanged (still the max clique of $G$).
  We want $k = \frac{n + p}{2} \iff 2k = n + p \iff p = 2k - n$.
  Wait: if $k < n/2$, then $2k - n < 0$. We want the target clique size in $G'$ to be $k$, which must equal $|V'|/2$. To make $k$ equal to half of the new vertex count, we need $|V'| = 2k$, which is smaller than $n$.
  Instead, add $p$ isolated vertices so that we increase total vertices to $n' = n + p$, but we also need the clique size to become $n'/2$.
  Specifically:
  - If $k < n/2$: Add $n - 2k$ vertices that are connected to **every** vertex in $G$ and to each other (a clique of size $n - 2k$ fully connected to $V$).
    Then $|V'| = n + (n - 2k) = 2n - 2k$.
    The maximum clique in $G'$ consists of the original clique in $G$ plus all $n - 2k$ added vertices, giving size $k + (n - 2k) = n - k$.
    Half the new size is $\frac{|V'|}{2} = \frac{2n - 2k}{2} = n - k$.
    Thus $G$ has a clique of size $k \iff G'$ has a clique of size $|V'|/2$.
  - If $k > n/2$: Add $2k - n$ isolated vertices (degree 0).
    Then $|V'| = n + (2k - n) = 2k$.
    The maximum clique in $G'$ is strictly identical to the maximum clique in $G$ (isolated vertices cannot be part of any clique of size $\ge 2$).
    Half the new size is $\frac{|V'|}{2} = \frac{2k}{2} = k$.
    Thus $G$ has a clique of size $k \iff G'$ has a clique of size $|V'|/2$.

In all cases, $G'$ has size polynomial in $n$ and can be constructed in $O(n^2)$ time. This completes the proof that Half-Clique is NP-complete. $\blacksquare$

---

## Level 2 — Canonical Graph Reductions

### Solution 6: Dominating Set from Vertex Cover

#### 1. Membership in NP
A certificate is a subset $D \subseteq V$ with $|D| \le k$. A verifier checks that for every $u \in V \setminus D$, there exists $v \in D$ such that $(u, v) \in E$. This check takes $O(V + E)$ time.

#### 2. Reduction Construction
Let $\langle G = (V, E), k \rangle$ be an instance of Vertex Cover. We construct $G' = (V', E')$:
1. Initialize $V' = V$ and $E' = E$.
2. For each edge $e = (u, v) \in E$, create an auxiliary vertex $w_e$.
   Add edges $(u, w_e)$ and $(v, w_e)$ to $E'$.
3. The budget remains $k' = k$.

#### 3. Correctness Proof
**$(\implies)$**: Suppose $G$ has a vertex cover $S \subseteq V$ of size $|S| \le k$.
We claim $S$ is a dominating set of $G'$:
- For every original vertex $u \in V \setminus S$: since $G$ has no isolated edges uncovered, if $u$ has any incident edge $e = (u, v)$, then $v \in S$, so $u$ is adjacent to $v \in S$. If $u$ is an isolated vertex in $G$, we can include $u$ in $S$ without exceeding size.
- For every auxiliary vertex $w_e$ where $e = (u, v)$: since $S$ is a vertex cover, at least one of $u$ or $v$ is in $S$. Thus $w_e$ is adjacent to a vertex in $S$.
Thus $S$ dominates all vertices in $G'$, so $G'$ has a dominating set of size $\le k$.

**$(\impliedby)$**: Suppose $G'$ has a dominating set $D$ of size $|D| \le k$.
If $D$ contains an auxiliary vertex $w_e$ for $e = (u, v)$, we can replace $w_e$ in $D$ with $u$.
- The only neighbors of $w_e$ in $G'$ are $u$ and $v$. Replacing $w_e$ with $u$ still dominates $w_e$, still dominates $u$, and only potentially dominates more vertices.
Applying this modification repeatedly yields a dominating set $D' \subseteq V$ of size $|D'| \le |D| \le k$.
Now, for every edge $e = (u, v) \in E$, the auxiliary vertex $w_e$ must be dominated by $D'$.
Since the only neighbors of $w_e$ are $u$ and $v$, and $w_e \notin D'$, at least one of $u$ or $v$ must be in $D'$.
Therefore, $D'$ covers every edge $e \in E$, meaning $D'$ is a valid vertex cover of $G$ of size $\le k$. $\blacksquare$

---

### Solution 7: Feedback Vertex Set from Vertex Cover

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
**$(\implies)$**: If $G$ has a vertex cover $S \subseteq V$ with $|S| \le k$, then for every edge $e = (u, v)$, at least one of $u$ or $v$ is in $S$.
Removing $S$ removes at least one vertex from every triangle $\{u, v, w_e\}$.
What remains from each triangle is at most the vertex $w_e$ connected to at most one surviving neighbor. Since the auxiliary vertices $w_e$ have degree at most 1 in $G' \setminus S$, they cannot belong to any cycle.
Any cycle in $G' \setminus S$ would have to consist of original vertices, but there are no edges left between original vertices (since $S$ is a vertex cover). Thus $G' \setminus S$ is completely acyclic.

**$(\impliedby)$**: Suppose $G'$ has a feedback vertex set $S'$ of size $\le k$.
If $S'$ contains an auxiliary vertex $w_e$, replace it with $u$. The cycle $\{u, v, w_e\}$ is still broken, and $u$ can only help break more cycles.
Hence there exists an FVS $S \subseteq V$ consisting entirely of original vertices with $|S| \le k$.
Since $\{u, v, w_e\}$ is a cycle for every edge $e = (u, v) \in E$, and $w_e \notin S$, $S$ must contain either $u$ or $v$.
Thus $S$ covers every edge $e \in E$, forming a valid vertex cover of size $\le k$. $\blacksquare$

---

### Solution 8: Set Splitting from 3-SAT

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
Without loss of generality, let $T \in B$. (Because $(A, B)$ is symmetric, we can designate the side containing $T$ as $B$, representing "False", and $A$ as "True").
- For each variable $x_i$, $P_i = \{x_i, \neg x_i\}$ cannot be entirely in $A$ or entirely in $B$. Thus exactly one of $x_i, \neg x_i$ is in $A$, and the other is in $B$.
  This defines a valid truth assignment: literal $l$ is True iff $l \in A$.
- For each clause $C_j$, the subset $K_j = \{ l_{j,1}, l_{j,2}, l_{j,3}, T \}$ cannot be monochromatic:
  - $K_j$ cannot be entirely in $A$, because $T \in B$.
  - For $K_j$ not to be entirely in $B$, at least one element of $\{l_{j,1}, l_{j,2}, l_{j,3}\}$ must belong to $A$ (i.e., must be True).
Thus, $S$ can be split if and only if $\Phi$ is satisfiable. $\blacksquare$

---

## Level 3 — Paths, Cycles, and Non-Trivial Gadgets

### Solution 9: Directed Hamiltonian Path to Undirected Hamiltonian Path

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

### Solution 10: Longest Simple Path on Unweighted Graphs

#### 1. NP-Completeness Proof
- **Membership in NP**: A certificate is a sequence of vertices $P = (v_1, \dots, v_k)$. A verifier checks in $O(k)$ time that all vertices are distinct, $v_1 = s, v_k = t$, $(v_i, v_{i+1}) \in E$ for all $i$, and $k - 1 \ge L$.
- **Reduction from Hamiltonian Path**:
  Given graph $G = (V, E)$ with $|V| = n$:
  To decide if $G$ has a Hamiltonian Path between any pair: for every pair $u, v \in V$, ask if there is a simple path from $u$ to $v$ of length at least $L = n - 1$.
  If the Longest Simple Path decision oracle can be evaluated in polynomial time, running it for all $\binom{n}{2}$ pairs decides Hamiltonian Path in polynomial time. Thus Longest Simple Path is NP-complete.

#### 2. Failure of Subproblem Optimality
In Shortest Path, any subpath of a shortest path must itself be a shortest path between its endpoints (optimal substructure).
In Longest Simple Path, this property fails catastrophically:
A longest simple path from $s$ to $t$ through an intermediate vertex $u$ is **not** composed of the longest simple path from $s$ to $u$ and the longest simple path from $u$ to $t$, because those two paths could share vertices, creating cycles and violating simplicity. Keeping track of visited vertices to prevent cycles requires tracking the full subset of visited vertices, requiring state space $2^n$.

---

### Solution 11: Monotone 3-SAT (No Mixed Clauses)

#### 1. Construction
A clause is mixed if it contains both positive and negative literals:
- **Type 1 (2 positive, 1 negative)**: $(p_1 \lor p_2 \lor \neg n_1)$.
  Introduce a new auxiliary variable $y$. Replace the clause with:
  $$(p_1 \lor p_2 \lor y) \land (\neg y \lor \neg n_1 \lor \neg n_1)$$
  The first clause has all positive literals; the second has all negative literals!
- **Type 2 (1 positive, 2 negative)**: $(p_1 \lor \neg n_1 \lor \neg n_2)$.
  Introduce a new auxiliary variable $z$. Replace the clause with:
  $$(p_1 \lor z \lor z) \land (\neg z \lor \neg n_1 \lor \neg n_2)$$
  The first clause is all-positive; the second is all-negative.

#### 2. Equivalence Proof
- For Type 1: If $y = \text{False}$, the second clause $(\neg y \lor \dots)$ is trivially True, and the first clause requires $(p_1 \lor p_2)$. If $y = \text{True}$, the first clause is trivially True, and the second requires $\neg n_1$.
  Thus the conjunction is satisfiable iff $(p_1 \lor p_2 \lor \neg n_1)$ is satisfiable.
- The same holds symmetrically for Type 2.
Every clause in the resulting formula is purely positive or purely negative. The reduction is linear time. Thus Monotone 3-SAT is NP-complete. $\blacksquare$

---

### Solution 12: Max-Degree-3 Vertex Cover

#### 1. Gadget Construction
Let $G = (V, E)$ be an arbitrary instance of Vertex Cover.
If a vertex $v \in V$ has degree $d > 3$, with incident edges $e_1, e_2, \dots, e_d$:
Replace $v$ with a cycle of $d$ vertices: $C_v = (u_1, u_2, \dots, u_d, u_1)$.
Connect each $u_i$ to the other endpoint of edge $e_i$.
Now each vertex $u_i$ has degree 3: two edges within the cycle $C_v$ and one external edge $e_i$.
Repeat this for every vertex of degree $> 3$.

#### 2. Target Adjustment and Correctness
To cover all edges of a cycle of length $d$, any vertex cover must select at least $\lceil d/2 \rceil$ vertices from $C_v$.
Furthermore:
- If $v$ was NOT in the vertex cover of $G$, then all $d$ external edges incident to $C_v$ must be covered by their other endpoints. The cycle $C_v$ itself can then be covered using exactly $\lceil d/2 \rceil$ vertices (alternating vertices on the cycle).
- If $v$ WAS in the vertex cover of $G$, we can select $\lceil d/2 \rceil + 1$ (or up to $d$) vertices in $C_v$ to cover all external edges as well as the cycle.
By replacing each vertex of degree $d$ with a gadget where covering external edges requires picking $k_v$ additional vertices, we set $k' = k + \sum_{v: \deg(v) > 3} \lfloor d_v / 2 \rfloor$.
This preserves the exact threshold while bounding maximum vertex degree to 3. $\blacksquare$

---

## Level 4 — Structural Complexity & Number Problems

### Solution 13: Weak vs Strong NP-Hardness: Subset Sum vs 3-Partition

#### 1. Why $O(n W)$ does not imply P = NP
The size of the input is measured in bits. An integer $W$ is encoded in $\lceil \log_2 W \rceil + 1$ bits.
Thus, the input size is $N = \Theta(n \log W)$.
In terms of $N$, $W = 2^{\Theta(N/n)}$. Therefore, $O(n W) = O(n 2^{N/n})$, which is exponential in the input length $N$.
An algorithm is polynomial-time only if its runtime is polynomial in the *bit length* of the input.

#### 2. Subset Sum and Strong NP-Completeness
If Subset Sum were strongly NP-complete, it would remain NP-complete even when all numbers are encoded in unary ($1^W$). In unary, the input length is $N \ge W$, so $W \le N$.
The dynamic program would then run in $O(n W) \le O(n N) \le O(N^2)$ time, which is polynomial in the input size.
Solving an NP-complete problem in true polynomial time would prove $\mathbf{P} = \mathbf{NP}$.

#### 3. Implication for 3-Partition
Because 3-Partition is strongly NP-complete, it cannot be solved in pseudo-polynomial time $O(\text{poly}(n, B))$ unless $\mathbf{P} = \mathbf{NP}$. Any pseudo-polynomial dynamic program would automatically become a true polynomial-time algorithm under unary encoding.

---

### Solution 14: Minimal Unsatisfiable Subformulas and co-NP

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
By symmetry, this implies $\mathbf{NP} = \mathbf{co\text{-}NP}$, collapsing this major structural boundary.

---

### Solution 15: Exact Cover by 3-Sets (X3C) to 3-Dimensional Matching

#### 1. Construction
Let $X = \{x_1, \dots, x_{3q}\}$ and $\mathcal{C} = \{S_1, \dots, S_m\}$ with $|S_j| = 3$.
We construct 3DM instance with disjoint sets $A, B, C$:
- Let $A = X \cup D_A$ where $D_A$ are dummy elements.
- Let $B$ and $C$ contain coordinating elements for each subset $S_j$.
For each subset $S_j = \{u_j, v_j, w_j\}$, construct 3 triples:
$$(u_j, b_{j,1}, c_{j,1}), \quad (v_j, b_{j,2}, c_{j,2}), \quad (w_j, b_{j,3}, c_{j,3})$$
Introduce cleanup/slack triples that allow matching $(b_{j,k}, c_{j,k})$ if subset $S_j$ is NOT selected in the cover.
Setting the number of dummy and slack elements appropriately ensures that exactly $q$ subsets are chosen to cover $X$, and the remaining $m - q$ subsets are absorbed by slack elements.
This is a standard Karp reduction computable in $O(m \cdot q)$ time. $\blacksquare$

---

## Level 5 — Advanced Foundations & Complexity Barriers

### Solution 16: Ladner's Theorem and the Existence of NP-Intermediate Problems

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
Ladner's language $L$ is an artificial language constructed via Turing machine step-counting; it cannot be expressed as a CSP with a finite set of relations. Thus Schaefer's result does not contradict Ladner.

---

### Solution 17: The Relativization Barrier (Baker–Gill–Solovay)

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
If a proof technique relativizes, it must yield the same conclusion for both $\mathbf{P}^A \text{ vs } \mathbf{NP}^A$ and $\mathbf{P}^B \text{ vs } \mathbf{NP}^B$. But since one is equal and the other is unequal, no relativizing technique can ever prove $\mathbf{P} \neq \mathbf{NP}$ or $\mathbf{P} = \mathbf{NP}$. Non-relativizing techniques (such as arithmetization and circuit lower bounds) are required.

---

### Solution 18: Fine-Grained Lower Bounds from the Exponential Time Hypothesis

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
