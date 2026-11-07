# Parameterized Algorithms & Treewidth — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/parameterized-algorithms-and-treewidth`](../README.md)  
**Companion Implementation**: [`algorithm.py`](../algorithm.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Nice Tree Decomposition Conversion & Bag Trace
- **Difficulty**: `Level 0`
- **Problem Focus**: Transform a general tree decomposition into a nice tree decomposition (leaf, introduce, forget, join).
- **Audit Criteria**: Verify maximum bag size tw + 1 and correct node expansion.
- **Statement**:
  Let $G = (V, E)$ be the diamond graph on $V = \{1, 2, 3, 4\}$ with edges $E = \{\{1,2\}, \{2,3\}, \{1,3\}, \{2,4\}, \{3,4\}\}$ (two triangles $\{1,2,3\}$ and $\{2,3,4\}$ sharing the chord $\{2,3\}$). Consider the standard 2-bag tree decomposition $\mathcal{T} = (T, \{X_t\}_{t \in V(T)})$ having $V(T) = \{t_1, t_2\}$, edge $\{t_1, t_2\}$, and bags $X_{t_1} = \{1, 2, 3\}$ and $X_{t_2} = \{2, 3, 4\}$.
  1. **(a)** Verify that $\mathcal{T}$ satisfies all three tree decomposition axioms—(TD1) Vertex coverage $\bigcup_{t} X_t = V$, (TD2) Edge coverage $\forall \{u,v\} \in E, \exists t : \{u,v\} \subseteq X_t$, and (TD3) Running intersection (coherence) $X_{t_1} \cap X_{t_3} \subseteq X_{t_2}$ along tree paths—and confirm that its width is $\text{width}(\mathcal{T}) = \max_t |X_t| - 1 = 2 = \text{tw}(G)$.
  2. **(b)** Convert $\mathcal{T}$ (rooted at $t_1$ with an empty root bag added above $t_1$ and an empty leaf bag added below $t_2$) into a **Nice Tree Decomposition** where every node is classified as a **Leaf** ($X_t = \emptyset$), **Introduce** ($X_t = X_{c} \cup \{v\}, v \notin X_c$), **Forget** ($X_t = X_{c} \setminus \{v\}, v \in X_c$), or **Join** ($X_t = X_{c_1} = X_{c_2}$). List the exact sequence of bags from leaf to root.
  3. **(c)** Prove that any tree decomposition of width $w$ with $N$ bags on an $n$-vertex graph can be converted into a nice tree decomposition of width at most $w$ containing $O(w \cdot n)$ bags in $O(w^2 \cdot (n + N))$ time.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
To transition from $X_{t_2} = \{2, 3, 4\}$ up to $X_{t_1} = \{1, 2, 3\}$ along the tree edge $(t_2 \to t_1)$, first pass through their intersection $X_{t_1} \cap X_{t_2} = \{2, 3\}$ by forgetting vertex $4$, and then introduce vertex $1$. Above $X_{t_1}$, forget vertices $1, 2, 3$ one by one until reaching $X_{\text{root}} = \emptyset$; below $X_{t_2}$, start from $X_{\text{leaf}} = \emptyset$ and introduce $2, 3, 4$ one by one.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Bounded Search Tree for k-Vertex Cover
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement pure recursive search tree achieving O(2^k * n) time for Vertex Cover.
- **Audit Criteria**: Base cases and edge branching correctness verified.
- **Statement**:
  In the parameterized **$k$-Vertex Cover** problem, we are given an undirected graph $G = (V, E)$ and an integer parameter $k \ge 0$, and we must decide whether there exists a vertex subset $S \subseteq V$ of size $|S| \le k$ such that every edge $e = \{u, v\} \in E$ has $\{u, v\} \cap S \ne \emptyset$.
  1. **(a)** Formulate the recursive bounded search tree algorithm $\text{VC}(G, k)$ based on the fundamental edge-coverage invariant: for any uncovered edge $e = \{u, v\} \in E(G)$, every valid vertex cover $S$ of $G$ must satisfy either $u \in S$ or $v \in S$. Specify the exact base cases when $E(G) = \emptyset$ or $k = 0$.
  2. **(b)** Prove by induction on $k$ that the recursion tree has at most $2^k$ leaves and $2^{k+1} - 1$ total internal and leaf nodes.
  3. **(c)** Combine the bounded search tree with Buss's degree-$k$ kernelization (or kernel-on-leaves stop condition when $|E| > k \cdot \Delta$) to reduce the per-node work from $O(m)$ to $O(n)$ (and total time to $O(2^k k + n + m)$), and trace the search tree on $G = C_4$ with $k = 2$.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
At each recursive call $\text{VC}(G, k)$, if $E(G) = \emptyset$ return `True`; if $k = 0$ and $E(G) \ne \emptyset$ return `False`. Otherwise pick an arbitrary edge $\{u, v\} \in E(G)$ and branch into $\text{VC}(G - u, k - 1)$ and $\text{VC}(G - v, k - 1)$. Since each branch decreases $k$ by $1$, the depth of the binary recursion tree is at most $k$.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Tree Decomposition DP: Maximum Independent Set
- **Difficulty**: `Level 2`
- **Problem Focus**: Write out the 4 DP transition recurrences across nice tree decomposition nodes.
- **Audit Criteria**: Forget and join table merging complexities verified.
- **Statement**:
  Let $G = (V, E)$ be an $n$-vertex graph with vertex weights $w : V \to \mathbb{R}_{\ge 0}$, given together with a rooted nice tree decomposition $\mathcal{T} = (T, \{X_t\}_{t \in V(T)})$ of width $w = \text{tw}(G)$. For each node $t \in V(T)$, let $V_t = \bigcup_{t' \text{ in subtree of } t} X_{t'}$ be the vertices appearing in the subtree rooted at $t$, and for every subset $S \subseteq X_t$, define the DP state $DP[t, S]$ as the maximum weight of an independent set $I \subseteq V_t$ of $G[V_t]$ such that $I \cap X_t = S$ (or $-\infty$ if $S$ is not independent in $G[X_t]$).
  1. **(a)** Write the exact closed-form DP recurrence equations for $DP[t, S]$ across all four node types:
     - **Leaf node** ($X_t = \emptyset$),
     - **Introduce node** ($X_t = X_c \cup \{v\}$, where $v \notin X_c$),
     - **Forget node** ($X_t = X_c \setminus \{v\}$, where $v \in X_c$),
     - **Join node** ($X_t = X_{c_1} = X_{c_2}$).
  2. **(b)** Prove the correctness of the Introduce and Join transitions using the tree decomposition separator property: $X_t$ separates $V_t \setminus X_t$ from $V \setminus V_t$, and in a Join node, $X_t$ separates $V_{c_1} \setminus X_t$ from $V_{c_2} \setminus X_t$. Explain why $w(S)$ must be subtracted in the Join transition.
  3. **(c)** Derive the exact time complexity $O(2^w \cdot w \cdot n)$ and space complexity $O(2^w + w \cdot n)$ of the bottom-up evaluation.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
In an Introduce node $X_t = X_c \cup \{v\}$, if $v \in S$, check whether $N_G(v) \cap S = \emptyset$. By the running intersection property, $v$ cannot have any neighbors in $V_t \setminus X_t$ because $v \notin X_c$ and $v$ is being introduced for the first time in $V_t$! Thus $DP[t, S] = DP[c, S \setminus \{v\}] + w(v)$ if $N_G(v) \cap S = \emptyset$, and $-\infty$ otherwise. In a Join node, $I_1 \cap X_t = I_2 \cap X_t = S$ double-counts the weight $w(S)$ of vertices in $S$, so $DP[t, S] = DP[c_1, S] + DP[c_2, S] - w(S)$.
</details>

---

### Exercise 4: Crown Decomposition for Vertex Cover Kernelization
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that finding a crown (C, H, R) yields a reduction to (G', k') with |V(G')| <= 3k.
- **Audit Criteria**: Matching expansion via Hall's Marriage Theorem verified.
- **Statement**:
  A **crown decomposition** of a graph $G = (V, E)$ is a partition of $V = C \sqcup H \sqcup R$ into three sets (the **Crown** $C$, the **Head** $H$, and the **Remainder** $R$) such that:
  1. $C \ne \emptyset$ is an independent set in $G$,
  2. There are no edges between $C$ and $R$ ($N_G(C) \subseteq H$), and
  3. The bipartite graph $G[C, H]$ contains a matching $M_{\text{crown}}$ of size $|H|$ (saturating every vertex of $H$ into $C$).
  1. **(a)** Prove the **Crown ReductionSafeness Theorem**: there exists a minimum vertex cover of $G$ that contains all of $H$ and none of $C$, so $(G, k)$ is a YES-instance of $k$-Vertex Cover if and only if $(G - (C \cup H), k - |H|)$ is a YES-instance.
  2. **(b)** Using Hall's Marriage Theorem and König's Theorem, prove the **Crown Lemma**: if $G$ has no isolated vertices and $|V(G)| > 3k$, then in polynomial time we can either conclude that $(G, k)$ is a NO-instance or find a crown decomposition $(C, H, R)$.
  3. **(c)** Conclude that iterating the Crown Reduction yields a problem kernel $(G', k')$ with at most $3k'$ vertices, and analyze the total polynomial running time using Hopcroft-Karp bipartite matching.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
For part (a), let $S^*$ be any minimum vertex cover of $G$, and consider $S^* \cap (C \cup H)$. Since $M_{\text{crown}}$ has $|H|$ vertex-disjoint edges between $H$ and $C$, $S^*$ must pick at least one endpoint from each edge of $M_{\text{crown}}$, so $|S^* \cap (C \cup H)| \ge |H|$. Since $C$ is an independent set and $N_G(C) \subseteq H$, replacing $S^* \cap (C \cup H)$ by $H$ covers all edges incident to $C \cup H$ while using $|H| \le |S^* \cap (C \cup H)|$ vertices. For part (b), greedily find a maximal matching $M_1$ in $G$; if $|M_1| > k$, return NO; otherwise $|V(M_1)| \le 2k$ and $I = V \setminus V(M_1)$ is an independent set of size $> k$.
</details>

---

### Exercise 5: Color-Coding for Length-k Simple Path
- **Difficulty**: `Level 2`
- **Problem Focus**: Design a randomized color-coding algorithm finding a k-path in O((2e)^k * poly(n)) time.
- **Audit Criteria**: Probability of colorful path (k!/k^k >= e^{-k}) and derandomization via splitters.
- **Statement**:
  In the **$k$-Path** problem, we are given a graph $G = (V, E)$ with $|V| = n, |E| = m$ and an integer $k$, and we ask whether $G$ contains a simple path of $k$ vertices ($k - 1$ edges). Naive dynamic programming fails because tracking path length without vertex-set memory allows self-intersecting walks, while tracking exact vertex subsets costs $\binom{n}{k}$. Alon, Yuster, and Zwick (*J. ACM* 1995) introduced **Color-Coding**: assign each vertex $v \in V$ a random color $c(v) \in \{1, 2, \dots, k\}$ independently and uniformly.
  1. **(a)** Prove that if $G$ contains a simple $k$-vertex path $P^* = (v_1, \dots, v_k)$, the probability that $P^*$ is **colorful** (all $k$ vertices receive pairwise distinct colors) is exactly $\frac{k!}{k^k} > e^{-k}$ (specifically $\ge \sqrt{2\pi k} e^{-k}$ by Stirling's inequality).
  2. **(b)** Design a dynamic programming algorithm over the boolean hypercube of color subsets $S \subseteq \{1, \dots, k\}$ that decides in $O(2^k \cdot m)$ time whether a fixed coloring $c : V \to [k]$ admits a colorful $k$-path.
  3. **(c)** Show how repeating the randomized experiment $T = \lceil e^k \ln(1/\delta) \rceil$ times achieves success probability at least $1 - \delta$ in $O((2e)^k m \ln(1/\delta))$ time, and explain how Naor-Schulman-Srinivasan $(n, k, k)$-universal hash families (splitters) derandomize the algorithm to $2^{O(k)} m \log n$ deterministic time.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
For part (b), define boolean DP states $DP[S, v] \in \{0, 1\}$ for every non-empty color subset $S \subseteq \{1, \dots, k\}$ and vertex $v \in V$, where $DP[S, v] = 1$ iff there exists a path of $|S|$ vertices ending at $v$ whose vertices use each color in $S$ exactly once. Base cases: $DP[\{c(v)\}, v] = 1$ for all $v \in V$. Transition: $DP[S, v] = \bigvee_{u \in N(v)} DP[S \setminus \{c(v)\}, u]$ whenever $c(v) \in S$.
</details>

---

### Exercise 6: Iterative Compression for Feedback Vertex Set
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate the compression subproblem: given a solution of size k+1, find one of size k in O(c^k n) time.
- **Audit Criteria**: Disjoint cycles branching and 2-way cuts verified.
- **Statement**:
  A **Feedback Vertex Set (FVS)** of an undirected graph $G = (V, E)$ is a subset $X \subseteq V$ such that $G - X$ is a forest (acyclic). Reed, Smith, and Vetta (2004) introduced **Iterative Compression** to solve $k$-FVS: order $V = \{v_1, \dots, v_n\}$, let $V_i = \{v_1, \dots, v_i\}$, and maintain an FVS $X_i$ of $G[V_i]$ of size $\le k$. Given $X_{i-1}$ of size $\le k$, setting $Z = X_{i-1} \cup \{v_i\}$ gives a valid FVS of $G[V_i]$ of size $|Z| \le k + 1$.
  1. **(a)** Formulate the **Disjoint-FVS Compression Subproblem**: given a graph $G$ and an FVS $Z$ of size $k + 1$, enumerate all $2^{k+1}$ guesses for the intersection $Y = X^* \cap Z$ (with $|Y| \le k$), delete $Y$, and reduce to finding an FVS $W \subseteq V(G) \setminus Z$ of size $k' = k - |Y|$ in $G' = G - Y$ that is disjoint from $Z' = Z \setminus Y$, assuming $G'[Z']$ is already acyclic.
  2. **(b)** Specify the polynomial-time reduction rules on $(G', Z', k')$: (R1) Delete vertices of degree $\le 1$; (R2) If a vertex $v \in F = V(G') \setminus Z'$ has $\ge 2$ neighbors in the same connected component of $G'[Z']$, include $v$ in $W$ immediately ($k' \leftarrow k' - 1$); (R3) Contract degree-2 vertices in $F$ having neighbors in $F$.
  3. **(c)** Prove that after exhaustively applying (R1)–(R3), the forest $F = G' - Z'$ is non-empty and every leaf $x$ of $F$ has degree $\ge 3$ in $G'$, with at least $2$ neighbors in *distinct* components of $Z'$. Show why branching on whether $x \in W$ or $x \notin W$ (in which case $x$ is merged into $Z'$, reducing the number of connected components of $Z'$ by at least $1$) yields the measure $\mu = k' + c(Z') - 1 \le 2k$ and an $O^*(5^k)$ (or $O^*(4^k)$) algorithm.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
In part (c), let $\mu(G', Z', k') = k' + c(Z') - 1$, where $c(Z')$ is the number of connected components of $G'[Z']$. When we branch on a leaf $x$ of $F$: in Branch 1 ($x \in W$), $k'$ drops by $1$ and $c(Z')$ does not change, so $\mu$ drops by $1$. In Branch 2 ($x \notin W$, so $x$ is added to $Z'$), since $x$ had neighbors in at least $2$ distinct components of $Z'$ (by R1, R2, and the fact that $x$ has at most $1$ neighbor in $F$), adding $x$ to $Z'$ merges at least $2$ components of $Z'$ without creating a cycle, so $c(Z')$ drops by at least $1$ and $\mu$ drops by at least $1$!Since initially $k' + c(Z') \le k' + |Z'| = k - |Y| + (k + 1 - |Y|) \le 2k + 1$, the binary search tree has size at most $2^{\mu} \le 4^k$. Combining with $\sum_{j=0}^k \binom{k+1}{j} 4^{k-j} = 5^k$ gives $O^*(5^k)$.
</details>

---

### Exercise 7: Fast Subset Convolution on Treewidth DP Tables
- **Difficulty**: `Level 2`
- **Problem Focus**: Apply Yates' algorithm and Mobius inversion to optimize join bags from O(3^{tw}) to O(2^{tw} * poly(tw)).
- **Audit Criteria**: Fourier transform over boolean hypercube verified.
- **Statement**:
  In treewidth dynamic programming for problems such as Minimum Dominating Set or Chromatic Number on a Join node $X_t = X_{c_1} = X_{c_2}$ of size $b = |X_t| \le \text{tw} + 1$, merging the two child tables requires computing the **subset convolution** (or union/covering product) over the Boolean lattice $(2^{X_t}, \subseteq)$:
  $$(f * g)(S) = \sum_{T \subseteq S} f(T) g(S \setminus T) \quad \forall S \subseteq X_t$$
  Direct evaluation iterates over all $3^b$ pairs $(T, S \setminus T)$ of disjoint subsets. Björklund, Husfeldt, Kaski, and Koivisto (*STOC* 2007) reduced this to $O(b^2 2^b)$ arithmetic operations.
  1. **(a)** Define the **Zeta Transform** $\hat{f}(S) = \sum_{A \subseteq S} f(A)$ and **Möbius Inversion** $\mu(A, S) = (-1)^{|S \setminus A|}$ on the Boolean lattice $2^{X_t}$. Prove how Yates' Fast Zeta Transform (SOS DP) computes $\hat{f}$ (and its inverse) for all $2^b$ subsets in $O(b 2^b)$ additions.
  2. **(b)** Explain why the pointwise product $\hat{f}(S) \cdot \hat{g}(S)$ computes the covering product $\sum_{A \cup B \subseteq S} f(A) g(B)$ (which includes overlapping pairs $A \cap B \ne \emptyset$), and prove that introducing a **ranked polynomial stratification** $f_k(A) = [|A| = k] f(A)$ for $k \in \{0, 1, \dots, b\}$ and convolving over ranks:
     $$\widehat{(f * g)}_k(S) = \sum_{i=0}^k \hat{f}_i(S) \hat{g}_{k-i}(S)$$
     isolates the disjoint pairs $A \cap B = \emptyset$ when inverted at $|S| = k$.
  3. **(c)** Show how embedding the min-sum $(\min, +)$ semiring into standard integer ring arithmetic via $\tilde{f}(S) = \beta^{f(S)}$ (for an appropriate base $\beta > 2^b$ and bounded integer weights $f(S) \in \{0, \dots, M\}$) speeds up $(\min, +)$ subset convolution to $O(b^2 2^b M \log M)$ time.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
For part (b), observe that for any two subsets $A, B \subseteq S$, we have $|A| + |B| = |A \cup B| + |A \cap B|$. When $|A| = i$ and $|B| = k - i$, we have $|A| + |B| = k$. If we restrict our final answer for $S$ to rank $k = |S|$, then $A \cup B \subseteq S$ implies $|A \cup B| \le |S| = k$. Combined with $|A \cup B| + |A \cap B| = k$, this forces $|A \cup B| = k \implies A \cup B = S$ and $|A \cap B| = 0 \implies A \cap B = \emptyset$!
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Courcelle's Theorem: MSO_2 Formula Construction
- **Difficulty**: `Level 4`
- **Problem Focus**: Formulate Hamiltonian Path and 3-Coloring in Monadic Second-Order Logic with edge quantification.
- **Audit Criteria**: Tree-automaton translation and running time f(phi, tw) * n established.
- **Statement**:
  In **Monadic Second-Order Logic of Graphs ($\text{MSO}_2$)**, a graph $G = (V, E)$ is represented as a relational structure with universe $V \sqcup E$ and incidence relation $\text{inc}(v, e)$ ("vertex $v$ is an endpoint of edge $e$"). Formulas may quantify over individual vertices/edges ($\forall v, \exists e$) and over *subsets* of vertices and edges ($\forall X \subseteq V, \exists F \subseteq E$). **Courcelle's Theorem** (1990) states that any graph property definable by an $\text{MSO}_2$ sentence $\varphi$ can be decided in $O(f(|\varphi|, \text{tw}(G)) \cdot n)$ linear time.
  1. **(a)** Write an explicit $\text{MSO}_1$ formula $\Phi_{\text{3COL}}(G)$ (using only vertex and vertex-subset quantifiers and the adjacency macro $\text{adj}(u, v) \equiv \exists e (\text{inc}(u, e) \wedge \text{inc}(v, e) \wedge u \ne v)$) expressing that $G$ is properly 3-colorable.
  2. **(b)** Write an explicit $\text{MSO}_2$ formula $\Phi_{\text{HAM}}(G)$ expressing that $G$ contains a **Hamiltonian Cycle** (or Hamiltonian Path) by quantifying a spanning edge subset $F \subseteq E$, enforcing degree constraints in $F$, and writing a purely logical connectivity subformula $\text{Conn}(V, F)$ without counting paths.
  3. **(c)** Explain the Büchi-Thatcher-Wright compilation of an $\text{MSO}_2$ formula $\varphi$ of quantifier alternation depth $q$ into a deterministic bottom-up finite tree automaton $\mathcal{A}_{\varphi, w}$ over $w$-boundaried nice tree decompositions, and explain why the state-space size $f(|\varphi|, w)$ is a tower of exponentials $2^{2^{\cdot^{\cdot^{O(w)}}}}$ of height $O(q)$ (Frick and Grohe 2004).

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
For part (b), a subgraph $(V, F)$ is connected if and only if there is no non-trivial bipartition $V = A \sqcup B$ ($A \ne \emptyset, B \ne \emptyset$) such that no edge of $F$ has one endpoint in $A$ and one endpoint in $B$:
$$\text{Conn}(V, F) \equiv \forall A \subseteq V \Bigl( (\exists u (u \in A) \wedge \exists v (v \notin A)) \implies \exists e \in F \exists x \exists y (x \in A \wedge y \notin A \wedge \text{inc}(x, e) \wedge \text{inc}(y, e)) \Bigr)$$
Combine $\text{Conn}(V, F)$ with the condition that every vertex $v \in V$ is incident to exactly 2 distinct edges in $F$.
</details>

---

### Exercise 9: W[1]-Hardness Reduction: Independent Set to Clique
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that k-Independent Set is W[1]-complete via parameterized reduction from k-Multicolor Clique.
- **Audit Criteria**: Parameter-preserving reduction and gadget gadgetry verified.
- **Statement**:
  A **parameterized reduction** (FPT-reduction) from a parameterized problem $(P, k)$ to $(Q, k')$ is an algorithm that maps an instance $(I, k)$ to $(I', k')$ in $f(k) \cdot |I|^{O(1)}$ time such that $(I, k) \in P \iff (I', k') \in Q$ and $k' \le g(k)$ for computable functions $f, g : \mathbb{N} \to \mathbb{N}$ depending *only* on $k$.
  1. **(a)** Explain why the classical polynomial-time duality reduction $(G, k) \in \text{Vertex-Cover} \iff (G, n - k) \in \text{Independent-Set}$ is **not** a valid FPT-reduction (whereas $(G, k) \in \text{Clique} \iff (\overline{G}, k) \in \text{Independent-Set}$ **is** an FPT-reduction).
  2. **(b)** Prove that **$k$-Multicolor Clique**—given a graph $G = (V_1 \sqcup \dots \sqcup V_k, E)$ partitioned into $k$ color classes, decide whether there exists a clique of size $k$ containing one vertex from each $V_i$—is $\text{W}[1]$-hard by giving an explicit FPT-reduction from standard $k$-Clique with $k' = k$ and $|V(G')| = k |V(G)|$.
  3. **(c)** Construct the reverse FPT-reduction from $k$-Multicolor Clique to **$k'$-Independent Set** (and to **$k''$-Dominating Set** with $k'' = k$), proving that both $k$-Independent Set and $k$-Dominating Set cannot be solved in $f(k) \cdot n^{o(k)}$ time under the Exponential Time Hypothesis (ETH).

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
For part (b), given $(G = (V, E), k)$, create $k$ copies of the vertex set: $V_i = \{v^{(i)} : v \in V\}$ for $i \in \{1, \dots, k\}$. Connect $u^{(i)} \in V_i$ and $v^{(j)} \in V_j$ (for $i \ne j$) if and only if $u \ne v$ and $\{u, v\} \in E(G)$. For part (c), to reduce $k$-Multicolor Clique to $k$-Independent Set, make each color class $V_i$ a clique (by complementing inside $V_i$) and complement the edges between $V_i$ and $V_j$ ($i \ne j$).
</details>

---

### Exercise 10: Cross-Composition & Polynomial Kernel Impossibility
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that OR-cross-composition from an NP-complete problem to (Q, k) rules out polynomial kernels unless NP subseteq coNP/poly.
- **Audit Criteria**: Polynomial equivalence relation and OR-composition gadget verified.
- **Statement**:
  While every FPT problem admits a kernel of size $g(k)$ (by the trivial equivalence $\text{FPT} \iff \text{Kernelizable}$), many FPT problems such as $k$-Path and $k$-Treewidth do not admit **polynomial kernels** ($g(k) = k^{O(1)}$). Bodlaender, Downey, Fellows, and Hermelin (*J. CSS* 2009) and Bodlaender, Jansen, and Kratsch (*SIAM J. Discrete Math.* 2014) developed the **OR-Cross-Composition** framework to prove kernel lower bounds.
  1. **(a)** Define a **Polynomial Equivalence Relation** $\mathcal{R}$ on $\Sigma^*$ and an **OR-Cross-Composition** of an NP-hard language $L \subseteq \Sigma^*$ into a parameterized problem $Q \subseteq \Sigma^* \times \mathbb{N}$: given $t$ $\mathcal{R}$-equivalent instances $x_1, \dots, x_t \in \Sigma^*$ each of size $n$, an algorithm running in $\text{poly}(\sum_{i=1}^t |x_i|)$ time outputs $(y^*, k^*)$ with $k^* \le \text{poly}(n + \log t)$ such that $(y^*, k^*) \in Q \iff \bigvee_{i=1}^t (x_i \in L)$.
  2. **(b)** Explain how Fortnow and Santhanam (*STOC* 2008) proved that if an NP-hard language $L$ has an OR-Cross-Composition into $(Q, k)$ and $(Q, k)$ admits a polynomial kernel of size $(k^*)^c$, then $L$ admits an **OR-distillation**, which implies $\text{NP} \subseteq \text{coNP/poly}$ and collapses the Polynomial Hierarchy to its third level ($\text{PH} = \Sigma_3^p$).
  3. **(c)** Construct an explicit OR-Cross-Composition from the NP-complete **Hamiltonian Path** problem to **$k$-Path** (parameterized by path length $k$), proving that $k$-Path has no polynomial kernel unless $\text{NP} \subseteq \text{coNP/poly}$.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
For part (c), define the equivalence relation $\mathcal{R}$ where two graphs $G_1, G_2$ are $\mathcal{R}$-equivalent iff $|V(G_1)| = |V(G_2)| = n$. Given $t$ graphs $G_1, \dots, G_t$ each having $n$ vertices, take their **disjoint union** $G^* = G_1 \sqcup G_2 \sqcup \dots \sqcup G_t$ and set the target path parameter to $k^* = n = \text{poly}(n + \log t)$! Since any connected path in $G^*$ must lie entirely inside a single connected component $G_i$, $G^*$ contains a simple path of $k^* = n$ vertices if and only if at least one $G_i$ contains a Hamiltonian path!
</details>

---

### Exercise 11: Cut & Count Method for Connected Vertex Cover
- **Difficulty**: `Level 4`
- **Problem Focus**: Solve Connected Vertex Cover in O(4^{tw} * poly(n)) time using the Cut & Count algebraic framework.
- **Audit Criteria**: Modulo 2 counting and cancellation of disconnected states via isolated vertices.
- **Statement**:
  In **Connected Vertex Cover**, we seek a vertex cover $S \subseteq V$ of size $|S| = k$ such that the induced subgraph $G[S]$ is connected. Standard deterministic treewidth DP must track the partition of $S \cap X_t$ into connected components, costing $\text{Bell}(w) \approx w^w$ states. Cygan, Nederlof, Pilipczuk, Pilipczuk, van Rooij, and Wojtaszczyk (*FOCS* 2011) invented **Cut & Count** to solve connectivity problems in $c^{\text{tw}} n^{O(1)}$ time by transforming "connectivity" into "counting consistent cuts modulo 2":
  1. **(a)** Let $S \subseteq V$ be a vertex cover with a fixed root vertex $v_0 \in S$, and let $cc(G[S])$ denote the number of connected components of $G[S]$. Define a **consistent cut** of $G[S]$ as an ordered partition $(S_L, S_R)$ of $S$ ($S_L \sqcup S_R = S$) such that $v_0 \in S_L$ and there are no edges of $G[S]$ between $S_L$ and $S_R$. Prove that the number of consistent cuts of $G[S]$ is exactly $2^{cc(G[S]) - 1}$, so:
     $$2^{cc(G[S]) - 1} \equiv \begin{cases} 1 \pmod 2 & \text{if } cc(G[S]) = 1 \text{ ($G[S]$ is connected)} \\ 0 \pmod 2 & \text{if } cc(G[S]) \ge 2 \text{ ($G[S]$ is disconnected)} \end{cases}$$
  2. **(b)** Explain why counting modulo 2 still suffers from cancellation if there are multiple connected vertex covers $S$ of size $k$, and prove how the **Isolation Lemma** (Mulmuley, Vazirani, and Vazirani 1987)—assigning each vertex $v \in V$ an independent random weight $\omega(v) \in \{1, \dots, 2n\}$ and stratifying the DP by total weight $W = \sum_{v \in S} \omega(v)$—ensures that with probability $\ge 1/2$, the minimum-weight connected vertex cover of size $k$ is unique (hence cannot cancel modulo 2).
  3. **(c)** Show that in each bag $X_t$ of a nice tree decomposition, a vertex $v \in X_t$ only needs $3$ states (`Excluded` $\notin S$, `Included-Left` $\in S_L$, `Included-Right` $\in S_R$), yielding $3^w$ states (or $O(4^w \text{poly}(n))$ without fast subset convolution) and solving Connected Vertex Cover in randomized $O^*(3^{\text{tw}})$ time.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
For part (a), in any consistent cut $(S_L, S_R)$ of $G[S]$, no edge can cross between $S_L$ and $S_R$, which means every connected component $C_i$ of $G[S]$ must lie entirely inside $S_L$ or entirely inside $S_R$. The component $C_1$ containing $v_0$ is forced into $S_L$; each of the remaining $cc(G[S]) - 1$ components has $2$ independent choices ($S_L$ or $S_R$), giving $2^{cc(G[S]) - 1}$ consistent cuts!
</details>

---

### Exercise 12: Bidimensionality Theory on Planar Graphs
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that minor-bidimensional problems admit subexponential parameterized algorithms in 2^{O(sqrt{k})} * n time.
- **Audit Criteria**: Grid minor size Omega(sqrt{k}) and branchwidth bounds audited.
- **Statement**:
  Demaine, Fomin, Hajiaghayi, and Thilikos (*J. ACM* 2005) established **Bidimensionality Theory**, explaining why almost all natural parameterized problems on planar (and $H$-minor-free) graphs admit **subexponential** $2^{O(\sqrt{k})} n^{O(1)}$ FPT algorithms (escaping the $2^{\Omega(k)}$ ETH lower bound on general graphs):
  1. **(a)** Define a graph parameter $P(G)$ to be **minor-bidimensional** with density $\delta > 0$ if: (1) $P(H) \le P(G)$ whenever $H$ is a minor of $G$ (monotonicity under edge contractions and deletions), and (2) on the $(r \times r)$-grid graph $\boxplus_r$, $P(\boxplus_r) \ge \delta r^2$. Verify that **Vertex Cover**, **Feedback Vertex Set**, and **Minimum Dominating Set** are minor-bidimensional (or contraction-bidimensional) by bounding their values on $\boxplus_r$.
  2. **(b)** State the **Robertson-Seymour-Thomas Planar Grid Minor Theorem** (1994): every planar graph $G$ of treewidth $\text{tw}(G) \ge 9r / 2$ (or $\ge 6r$) contains the $(r \times r)$-grid $\boxplus_r$ as a minor.
  3. **(c)** Combine parts (a) and (b) into a win/win subexponential algorithm for deciding $P(G) \le k$ on planar graphs: prove that if $P(G) \le k$, then $\text{tw}(G) \le O(\sqrt{k})$, and running an $O(c^{\text{tw}} n)$ treewidth DP solves the problem in $2^{O(\sqrt{k})} n$ time.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
For part (a), in the $(r \times r)$-grid $\boxplus_r$, we can pack $\lfloor r/2 \rfloor^2$ vertex-disjoint $4$-cycles $C_4$, each requiring at least $2$ vertices in any Vertex Cover and at least $1$ vertex in any Feedback Vertex Set, so $\text{VC}(\boxplus_r) \ge \lfloor r^2/2 \rfloor$ and $\text{FVS}(\boxplus_r) \ge \lfloor r/2 \rfloor^2 \approx r^2/4$. Similarly, any vertex in $\boxplus_r$ has degree $\le 4$ and therefore dominates at most $5$ vertices, so $\gamma(\boxplus_r) \ge (r-2)^2 / 5 = \Omega(r^2)$ even under contractions.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: Robertson-Seymour Graph Minors Algorithmic Engine
- **Difficulty**: `Level 5`
- **Problem Focus**: Audit the cubic-time algorithm O(f(H) * n^3) for testing if H is a minor of G.
- **Audit Criteria**: Kuratowski-Wagner topological barriers and Robertson-Seymour 20-paper structure.
- **Statement**:
  Across their monumental 20-paper series *Graph Minors I–XX* (1983–2004), Neil Robertson and Paul Seymour proved **Wagner's Conjecture**: in the infinite class of all finite graphs, the minor relation $H \preceq_m G$ is a **well-quasi-ordering (WQO)** (no infinite antichain exists). As an algorithmic consequence, every minor-closed graph family $\mathcal{F}$ is characterized by a finite set of **forbidden minors** $\text{Obs}(\mathcal{F}) = \{H_1, \dots, H_t\}$.
  1. **(a)** State Kuratowski's and Wagner's Theorem characterizing planar graphs ($\text{Obs}(\text{Planar}) = \{K_5, K_{3,3}\}$), and identify the exact forbidden minor sets $\text{Obs}(\mathcal{F}_w)$ for graphs of treewidth $\le w$ when $w = 1$ (forests) and $w = 2$ (series-parallel graphs).
  2. **(b)** Dissect the win/win architecture of the **Graph Minors XIII** (*Disjoint Paths Problem*, 1995) $O(f(|H|) \cdot n^3)$ minor-testing algorithm (improved to $O(f(|H|) \cdot n^2)$ by Kawarabayashi, Kobayashi, and Reed 2012, and $O(f(|H|) \cdot n^{1+o(1)})$ by Korhonen, Pilipczuk, and Stamoulis *FOCS* 2024): explain the three structural outcomes when testing $H \preceq_m G$:
     - **Case 1 (Small Treewidth)**: $\text{tw}(G) \le w(H) \implies$ solve via treewidth DP.
     - **Case 2 (Large Clique Minor)**: $G$ contains a huge clique minor $K_{|H|} \implies H \preceq_m K_{|H|} \preceq_m G$ immediately returns YES.
     - **Case 3 (Irrelevant Vertex in Flat Wall)**: $G$ contains a huge grid/wall minor whose interior is topologically flat; the central vertex $v_{\text{irr}}$ of the wall is **irrelevant** ($H \preceq_m G \iff H \preceq_m G - v_{\text{irr}}$), allowing $v_{\text{irr}}$ to be deleted.
  3. **(c)** State the **Graph Minors XVI Structure Theorem**: any graph excluding $K_t$ as a minor can be decomposed via clique-sums into graphs that are "almost embeddable" on a surface of bounded genus with boundedly many vortices and apex vertices.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
For part (a), a graph has $\text{tw}(G) \le 1$ iff it is a forest, which excludes $K_3$ ($\text{Obs}(\mathcal{F}_1) = \{K_3\}$). A graph has $\text{tw}(G) \le 2$ iff all its biconnected components are series-parallel, which is characterized by excluding $K_4$ as a minor ($\text{Obs}(\mathcal{F}_2) = \{K_4\}$). In part (b), deleting one irrelevant vertex $v_{\text{irr}}$ takes $O(n^2)$ (or $O(n)$) time to locate via iterative treewidth/wall approximation, and repeating at most $n$ times yields $O(n^3)$ (or $O(n^2)$).
</details>

---

### Exercise 14: Parameterized Inapproximability Hypothesis (PIH)
- **Difficulty**: `Level 5`
- **Problem Focus**: Examine the status of PIH: is parameterized Max E3-SAT hard to approximate within constant factor?
- **Audit Criteria**: PCP theorems in parameterized complexity analyzed.
- **Statement**:
  The **Parameterized Inapproximability Hypothesis (PIH)** (Lokshtanov, Ramanujan, Saurabh, and Zehavi, *SODA* 2020) is the parameterized analogue of the classical PCP Theorem. In parameterized **Binary CSP** over variable set $X = \{x_1, \dots, x_k\}$ (where $k$ is the parameter) and alphabet $\Sigma$ of size $|\Sigma| = n$ (where $n$ is the input size), an instance consists of constraints $C_{ij} \subseteq \Sigma \times \Sigma$ between pairs of variables $(x_i, x_j)$.
  1. **(a)** State the **PIH**: there exists an absolute constant $\epsilon > 0$ such that no FPT algorithm running in $f(k) \cdot n^{O(1)}$ time can distinguish between a satisfiable parameterized Binary CSP instance (where some assignment $\sigma : [k] \to \Sigma$ satisfies $100\%$ of constraints) and an instance where every assignment satisfies at most a $(1 - \epsilon)$ fraction of constraints, assuming $\text{W}[1] \ne \text{FPT}$ (or ETH).
  2. **(b)** Explain the recent breakthrough of Guruswami, Lin, Ren, Sun, and Wu (*STOC* 2024, **Proving the Parameterized Inapproximability Hypothesis under ETH**) via **Vector-Valued Algebraic PCPs** and Walsh-Hadamard / Reed-Muller multilinearity testing over $\mathbb{F}_2^k$, and clarify why classical parallel repetition fails in the parameterized regime (blowing up $k \to k^\ell$ and alphabet $n \to n^\ell$).
  3. **(c)** Show how PIH implies that **$k$-Clique** (and **$k$-Set-Cover**) cannot be approximated within any constant factor (and via gap amplification, within $k^{o(1)}$) in $f(k) \cdot n^{O(1)}$ time, by constructing the FGLSS constraint-satisfaction conflict graph $G_{\text{FGLSS}}$ partitioned into $m = \binom{k}{2}$ constraint clouds.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
For part (c), given a parameterized Binary CSP on $k$ variables (or on a $d$-regular expander graph of $k$ variables with $m = dk/2$ constraints), the FGLSS graph has one vertex cloud $V_e$ of size $\le n^2$ for each constraint $e = (x_i, x_j)$, representing all satisfying local assignments $(a_i, a_j) \in C_{ij}$. Two vertices $(a_i, a_j) \in V_e$ and $(b_u, b_v) \in V_{e'}$ are connected by an edge iff they assign identical values to any shared variable. A satisfiable CSP yields a clique of size $m$, whereas a $(1 - \epsilon)$-unsatisfiable CSP has maximum clique size at most $(1 - \epsilon') m$.
</details>

---

### Exercise 15: Constant-Factor Approximation for Treewidth in Polynomial Time
- **Difficulty**: `Level 5`
- **Problem Focus**: Evaluate the open problem: does there exist an O(1)-approximation for treewidth running in poly(n) time?
- **Audit Criteria**: Robertson-Seymour 4x approximation vs. Feige et al. O(sqrt{log(tw)}) analyzed.
- **Statement**:
  Computing the exact treewidth $\text{tw}(G)$ of a graph is NP-hard (Arnborg, Corneil, and Proskurowski 1987). In parameterized time $2^{O(w)} n^{O(1)}$, constant-factor approximations exist (Robertson-Seymour 1995 $4w + 3$ in $O(3^{3w} n^2)$; Bodlaender et al. *FOCS* 2013 $5$-approximation in $2^{O(w)} n$; Korhonen *FOCS* 2021 $2$-approximation in $2^{O(w)} n$). However, in **purely polynomial time $n^{O(1)}$** (independent of $w$), the best known approximation ratio is $O(\sqrt{\log w})$ by Feige, Hajiaghayi, and Lee (*SIAM J. Comput.* 2008). Whether a polynomial-time $O(1)$-approximation for treewidth exists remains one of the flagship open problems in graph algorithms.
  1. **(a)** Prove the **Balanced Vertex Separator Lemma**: if $\text{tw}(G) \le w$, then for every vertex weight function $\mu : V \to \mathbb{R}_{\ge 0}$, there exists a separator $S \subseteq V$ of size $|S| \le w + 1$ such that every connected component $C$ of $G - S$ has $\mu(C) \le \frac{1}{2} \mu(V \setminus S)$.
  2. **(b)** Prove the converse (Robertson and Seymour 1995): if every vertex subset $W \subseteq V$ of size $|W| = 3w + 4$ admits a balanced separator $S \subseteq V$ of size $|S| \le c \cdot (w + 1)$ that splits $W$ so that no connected component of $G - S$ contains more than $\frac{2}{3} |W|$ vertices of $W$, then recursively partitioning $G$ constructs a tree decomposition of width at most $(3c + 3)(w + 1) - 1$.
  3. **(c)** Explain how Feige, Hajiaghayi, and Lee (2008) relax the minimum balanced vertex separator problem to a semidefinite program with $\ell_2^2$ triangle inequality constraints, achieving an $O(\sqrt{\log w})$ approximation via Arora-Rao-Vazirani (ARV) metric embeddings, and why Wu, Austrin, Pitassi, and Liu (2014) proved that beating $O(1)$ requires refuting the **Small Set Expansion Hypothesis (SSEH)**.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
For part (a), orient each edge $\{t_1, t_2\}$ of the tree decomposition $T$ toward the side of $T - \{t_1, t_2\}$ whose vertices $V_{t_i} \setminus (X_{t_1} \cap X_{t_2})$ have strictly larger weight $> \frac{1}{2} \mu(V)$. Since $T$ is a tree with $|E(T)| = |V(T)| - 1$, at least one node $t^* \in V(T)$ has out-degree $0$ (a sink), and its bag $S = X_{t^*}$ of size $\le w + 1$ is the desired $1/2$-balanced separator!
</details>
