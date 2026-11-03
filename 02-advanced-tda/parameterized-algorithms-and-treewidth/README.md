# Parameterized Algorithms, Kernelization, and Treewidth

> **Stage 02 — Advanced Algorithm Design & Mathematical Paradigms (`02-advanced-tda/`)**  
> **Bridge from Stage 01**: Generalizing [`01-core-tda/backtracking/`](../../01-core-tda/backtracking/README.md), [`01-core-tda/dynamic-programming/`](../../01-core-tda/dynamic-programming/README.md), and [`01-core-tda/reductions-and-complexity/`](../../01-core-tda/reductions-and-complexity/README.md).

---

## 1. Classical Paradigm Extended

In classical complexity theory ([`01-core-tda/reductions-and-complexity/`](../../01-core-tda/reductions-and-complexity/README.md)), algorithmic efficiency is measured exclusively as a univariate function of the total input length $n = |x|$. Once a problem is proved $\text{NP}$-complete via a Karp reduction, classical worst-case analysis treats all exponential-time exact methods—such as naive $\Theta(2^n)$ backtracking ([`01-core-tda/backtracking/`](../../01-core-tda/backtracking/README.md))—as qualitatively equivalent.Similarly, in [`01-core-tda/dynamic-programming/`](../../01-core-tda/dynamic-programming/README.md), exact polynomial-time Dynamic Programming is restricted to trees, DAGs, and linear sequences, failing on cyclic graphs because no small vertex separator decouples the subproblems.

**Parameterized Complexity** (Downey & Fellows, 1999; Cygan et al., 2015) and **Structural Graph Theory** (Robertson & Seymour, Graph Minors I–XX, 1983–2004) refine this coarse picture along two orthogonal axes:
1. **Multivariate Complexity ($\text{FPT}$ & Kernelization)**: By introducing a secondary parameter $k \in \mathbb{Z}_{\ge 0}$ capturing either target solution size or structural complexity, we isolate the combinatorial explosion *exclusively* inside a factor $f(k)$ while maintaining uniform polynomial dependence $n^{O(1)}$ on the input size: $T(n, k) = f(k) \cdot n^{O(1)}$.
2. **Treewidth ($tw(G)$) & Nice Tree Decompositions**: Any graph $G$ can be mapped onto a tree backbone of overlapping vertex separators ("bags") of width $tw(G)$, lifting linear-time tree Dynamic Programming to arbitrary graphs in $O(c^{tw(G)} \cdot n)$ time.

---

## 2. Why the Classical Approach Is Insufficient

### 2.1 The $\text{XP}$ vs. $\text{FPT}$ Divide ($n^{O(k)}$ vs. $f(k) n^{O(1)}$)
Consider three canonical $\text{NP}$-complete graph problems parameterized by target size $k$:
- **$k$-Vertex Cover**: Does $G$ have a set of $\le k$ vertices hitting every edge?
- **$k$-Clique**: Does $G$ have a complete subgraph on $k$ vertices?
- **$k$-Coloring**: Can $V(G)$ be properly colored with $k$ colors?

Through the lens of classical univariate complexity, all three are $\text{NP}$-complete, and for the first two, brute-force enumeration of all $\binom{n}{k}$ subsets runs in $O(n^k \cdot k^2)$ time (the class **$\text{XP}$**, *slice-wise polynomial*). Yet for $n = 10{,}000$ and $k = 20$:
- $n^k = 10^{80}$ exceeds the number of atoms in the observable universe;
- $2^k \cdot n \approx 10^6 \cdot 10^4 = 10^{10}$ operations executes in seconds!
Meanwhile, for **$k$-Coloring**, even when $k = 3$ is a small constant, the problem is already $\text{NP}$-complete (**$\text{Para-NP}$-complete**). Univariate $\text{NP}$-completeness conflates $\text{FPT}$ ($2^k n$), $W[1]$-complete ($n^{\Omega(k)}$ under $\text{ETH}$), and $\text{Para-NP}$-complete ($\text{NP}$-hard for $k = 3$) regimes into a single undifferentiated class.

### 2.2 Breakdown of Naive Dynamic Programming on Cyclic Graphs
On a tree $T$, Maximum Weight Independent Set is solved in $O(n)$ time via bottom-up DP because removing any vertex $v$ splits its subtree from the rest of the graph. In a general graph $G$, removing a single vertex does not disconnect the graph; naive DP across cutsets requires tracking up to $2^{\Omega(n)}$ boundary states unless we decompose $G$ along balanced tree-structured separators—precisely what **Treewidth** formalizes.

---

## 3. New Mathematical Concepts Introduced

### 3.1 Parameterized Problems, $\text{FPT}$, and Kernelization

**Definition 3.1 (Parameterized Problem & Fixed-Parameter Tractability).** A parameterized problem is a language $\Pi \subseteq \Sigma^* \times \mathbb{Z}_{\ge 0}$, where for an instance $(x, k)$, $n = |x|$ is the input size and $k$ is the parameter.
- $\Pi \in \textbf{FPT}$ (*Fixed-Parameter Tractable*) if there exists a computable function $f: \mathbb{Z}_{\ge 0} \to \mathbb{Z}_{\ge 0}$, a constant $c > 0$, and an algorithm deciding $(x, k) \in \Pi$ in time $O\big(f(k) \cdot n^c\big)$.
- $\Pi \in \textbf{XP}$ (*Slice-wise Polynomial*) if there exist computable functions $f, g: \mathbb{Z}_{\ge 0} \to \mathbb{Z}_{\ge 0}$ and an algorithm deciding $(x, k) \in \Pi$ in time $O\big(f(k) \cdot n^{g(k)}\big)$.

**Definition 3.2 (Kernelization).** A **kernelization algorithm** (or **kernel**) for a parameterized problem $\Pi$ is a polynomial-time algorithm $\mathcal{A}$ that, given an instance $(x, k)$ of $\Pi$, outputs an equivalent instance $(x', k')$ in time $(|x| + k)^{O(1)}$ such that:
1. **Equivalence**: $(x, k) \in \Pi \iff (x', k') \in \Pi$;
2. **Bounded Size**: $|x'| + k' \le g(k)$ for some computable function $g: \mathbb{Z}_{\ge 0} \to \mathbb{Z}_{\ge 0}$ depending *only* on $k$.
If $g(k) = k^{O(1)}$, then $(x', k')$ is called a **polynomial kernel**.

**Theorem 3.3 (FPT–Kernelization Equivalence).** *A decidable parameterized problem $\Pi$ belongs to $\text{FPT}$ if and only if $\Pi$ admits a kernelization algorithm.*

*Proof.*
- **($\impliedby$)**: If $\Pi$ is decidable (say in time $h(|I|)$ on instance $I$) and has a kernel reducing $(x, k)$ in $n^{O(1)}$ time to $(x', k')$ of size $\le g(k)$, then running the kernel followed by the decider on $(x', k')$ takes total time $n^{O(1)} + h(g(k)) = f(k) \cdot n^{O(1)}$, placing $\Pi \in \text{FPT}$.
- **($\implies$)**: Suppose $\Pi \in \text{FPT}$ is decided in time $f(k) \cdot n^c$. Given $(x, k)$ with $n = |x|$:
  - **Case 1 ($f(k) \le n$)**: Run the $\text{FPT}$ algorithm to completion in time $f(k) \cdot n^c \le n^{c+1}$ (which is polynomial in $n$!), and output a constant-size trivial YES-instance $(x_{\text{yes}}, 1)$ or NO-instance $(x_{\text{no}}, 1)$.
  - **Case 2 ($f(k) > n$)**: Output $(x, k)$ unchanged! Its size already satisfies $|x| + k = n + k < f(k) + k \triangleq g(k)$.
  In both cases, the transformation runs in $O(n^{c+1})$ polynomial time and outputs an equivalent instance of size bounded purely by $g(k) = f(k) + k$. $\blacksquare$

### 3.2 Tree Decompositions, Treewidth, and Nice Tree Decompositions

**Definition 3.4 (Tree Decomposition & Treewidth — Robertson & Seymour, 1986).** A **tree decomposition** of an undirected graph $G = (V, E)$ is a pair $\mathcal{T} = (T, \{X_t\}_{t \in V(T)})$, where $T$ is a tree and each node $t \in V(T)$ is assigned a subset of vertices $X_t \subseteq V$ (called a **bag**) satisfying three axioms:
- **(T1) Vertex Coverage**: $\bigcup_{t \in V(T)} X_t = V$.
- **(T2) Edge Coverage**: For every edge $(u, v) \in E$, there exists at least one node $t \in V(T)$ such that $\{u, v\} \subseteq X_t$.
- **(T3) Running Intersection (Coherence / Connected Subtree) Property**: For every vertex $v \in V$, the set of tree nodes containing $v$, denoted $T_v = \{t \in V(T) : v \in X_t\}$, induces a **connected subtree** of $T$. Equivalently, for all $t_1, t_2, t_3 \in V(T)$, if $t_2$ lies on the unique path between $t_1$ and $t_3$ in $T$, then $X_{t_1} \cap X_{t_3} \subseteq X_{t_2}$.

The **width** of $\mathcal{T}$ is $\text{width}(\mathcal{T}) = \max_{t \in V(T)} (|X_t| - 1)$ (subtracting $1$ so that trees have treewidth $1$). The **treewidth** of $G$, denoted $tw(G)$, is the minimum width over all valid tree decompositions of $G$.

**Definition 3.5 (Nice Tree Decomposition — Kloks, 1994).** A rooted tree decomposition $(T, \{X_t\}_{t \in V(T)})$ with root $r$ is **nice** if $X_r = \emptyset$, every leaf $\ell$ has $X_\ell = \emptyset$, and every internal node $t \in V(T)$ is of one of four types:
1. **Leaf Node**: A leaf $\ell$ of $T$ with $X_\ell = \emptyset$.
2. **Introduce Node ($\text{Intro}_v$)**: Has a single child $t'$ such that $X_t = X_{t'} \cup \{v\}$ for some $v \notin X_{t'}$.
3. **Forget Node ($\text{Forget}_v$)**: Has a single child $t'$ such that $X_t = X_{t'} \setminus \{v\}$ for some $v \in X_{t'}$.
4. **Join Node ($\text{Join}$)**: Has exactly two children $t_1, t_2$ with identical bags: $X_t = X_{t_1} = X_{t_2}$.

Any tree decomposition of width $w$ on $n$ vertices can be converted in $O(w^2 \cdot n)$ time into a Nice Tree Decomposition of the exact same width $w$ with $O(w \cdot n)$ tree nodes.

```mermaid
flowchart TD
    A["Parameterized Instance (G, k)"] --> B["Polynomial-Time Kernelization<br/>Nemhauser-Trotter LP / Crown Rules"]
    B -->|"Reduced Kernel |V'| <= 2k"| C{"Structural Exploitation"}
    C -->|"Small Solution Parameter k"| D["Bounded Search Tree Branching<br/>O(1.618^k n) or O(1.2738^k + kn)"]
    C -->|"Small Structural Width tw(G)"| E["Nice Tree Decomposition (Leaf, Intro, Forget, Join)<br/>Bottom-Up DP in O(c^{tw} * n)"]
```

---

## 4. What the Advanced Technique Does & Formal Proofs

### 4.1 Bounded Search Trees: Degree-3 Branching for Vertex Cover

Consider deciding whether $G = (V, E)$ has a Vertex Cover of size $\le k$:
- **Basic Edge Branching ($O(2^k (n+m))$)**: Any uncovered edge $(u, v) \in E$ must have at least one endpoint in any valid vertex cover $S$. Branching into $(G - u, k - 1)$ and $(G - v, k - 1)$ creates a binary search tree of depth $k$ and $\le 2^k$ leaves.
- **Refined Degree-Branching ($O(1.6181^k (n+m))$)**: Pick a vertex $v \in V$ of maximum degree $\Delta(G)$:
  1. If $\Delta(G) \le 2$, $G$ is a disjoint union of paths and cycles, so Minimum Vertex Cover is solvable in **$O(n)$ time** without branching!
  2. If $\deg(v) \ge 3$, either (Branch 1) $v$ is placed into the vertex cover ($k \gets k - 1$), or (Branch 2) $v$ is excluded from the vertex cover, which *forces all $\deg(v) \ge 3$ neighbors $N(v)$ into the vertex cover* ($k \gets k - \deg(v) \le k - 3$).
  The number of leaves $L(k)$ satisfies the linear recurrence:
  $$L(k) \le L(k - 1) + L(k - 3)$$
  with characteristic equation $\lambda^3 - \lambda^2 - 1 = 0$, whose unique positive real root is $\lambda \approx 1.4656 < 1.6181$ (the golden ratio $\phi = \frac{1+\sqrt{5}}{2}$ from $L(k) \le L(k-1) + L(k-2)$). Thus Vertex Cover is solved in $O(1.4656^k (n + m))$ time!

### 4.2 The Nemhauser–Trotter $2k$-Vertex Kernel via LP Half-Integrality

The Linear Programming relaxation of Minimum Vertex Cover on $G = (V, E)$ is:
$$\text{(VC-LP)} \qquad \min \sum_{v \in V} x_v \quad \text{s.t.} \quad x_u + x_v \ge 1 \;\; \forall (u,v) \in E, \quad x_v \ge 0 \;\; \forall v \in V$$

**Theorem 4.1 (Nemhauser & Trotter, *Math. Program.* 1975).**
1. *(Half-Integrality)* Every extreme-point (basic feasible) optimal solution $x^*$ of $\text{(VC-LP)}$ is **half-integral**: $x^*_v \in \{0, \frac{1}{2}, 1\}$ for all $v \in V$, and can be computed in $O(m \sqrt{n})$ combinatorial time via bipartite matching on the double cover $G \times K_2$.
2. *(Persistency)* Partition $V$ into $V_0 = \{v : x^*_v = 0\}$, $V_{1/2} = \{v : x^*_v = 1/2\}$, and $V_1 = \{v : x^*_v = 1\}$. There exists a **minimum-cardinality integral vertex cover** $S^*$ of $G$ such that:
   $$V_1 \subseteq S^* \subseteq V_1 \cup V_{1/2}$$
3. *(Kernel of Size $2k$)* Deleting $V_0 \cup V_1$ and setting $k' = k - |V_1|$ produces an equivalent kernel $G' = G[V_{1/2}]$ with at most **$2k'$ vertices** (or reports NO if $\sum_{v \in V} x^*_v > k$).

*Proof.*
1. **Proof of Half-Integrality (Part 1)**: Let $x \in [0,1]^V$ be any feasible solution to $\text{(VC-LP)}$. Define $V_+ = \{v : 0 < x_v < 1\}$. Since no edge can have one endpoint in $V_0$ and the other in $V_+$, for any small $\epsilon > 0$ we are restricted only by edges with $x_u + x_v = 1$. Suppose some component of tight edges inside $V_+$ is bipartite with parts $(A, B)$, or non-bipartite: if $x_v \ne 1/2$ on $V_+$, define $x^{\pm}_v = x_v + \epsilon$ on $\{v : x_v < 1/2\}$, $x^{\pm}_v = x_v - \epsilon$ on $\{v : x_v > 1/2\}$, and $x^{\pm}_v = x_v$ for $x_v \in \{0, 1/2, 1\}$. For small enough $\epsilon > 0$, both $x^+$ and $x^-$ satisfy $x^{\pm}_u + x^{\pm}_v \ge 1$ on all edges, and $x = \frac{1}{2}(x^+ + x^-)$, showing $x$ is not an extreme point!
   Equivalently, construct the bipartite double cover $B_G = (V_L \cup V_R, E_B)$ where each edge $(u, v) \in E$ produces $(u_L, v_R)$ and $(v_L, u_R)$. By Kőnig's Theorem, the LP relaxation of Vertex Cover on $B_G$ is integral with minimum cover $(C_L, C_R)$, and setting $x^*_v = \frac{1}{2}\big(\mathbf{1}[v_L \in C_L] + \mathbf{1}[v_R \in C_R]\big) \in \{0, \frac{1}{2}, 1\}$ solves $\text{(VC-LP)}$ in $O(m\sqrt{n})$ Hopcroft–Karp time.

2. **Proof of Persistency (Part 2)**: Let $S$ be any minimum integral vertex cover of $G$. We modify $S$ into $S^* = (S \cap V_{1/2}) \cup V_1$ and show that $S^*$ is a valid vertex cover with $|S^*| \le |S|$:
   - *Validity*: Notice that no edge can exist between $V_0$ and $V_0 \cup V_{1/2}$, because $x^*_u + x^*_v \ge 1$ and $x^*_u = 0 \implies x^*_v = 1 \implies v \in V_1$. Thus every neighbor of $V_0$ lies entirely inside $V_1$! Since $V_1 \subseteq S^*$ and $S^* \cap V_{1/2} = S \cap V_{1/2}$, every edge touches either $V_1 \subseteq S^*$ or has both endpoints in $V_{1/2}$ (which is covered by $S \cap V_{1/2}$). Thus $S^*$ is a valid vertex cover.
   - *Cardinality*: Suppose for contradiction that $|S^*| > |S|$. Since $S^* \setminus S = V_1 \setminus S$ and $S \setminus S^* = S \cap V_0$, this means $|V_1 \setminus S| > |S \cap V_0|$.
     Now define a new fractional vector $\tilde{x}$ from $x^*$ by decreasing $V_1 \setminus S$ by $1/2$ and increasing $S \cap V_0$ by $1/2$:
     $$\tilde{x}_v = \begin{cases} 1/2 & \text{if } v \in (V_1 \setminus S) \cup (S \cap V_0) \cup V_{1/2} \\ 1 & \text{if } v \in V_1 \cap S \\ 0 & \text{if } v \in V_0 \setminus S \end{cases}$$
     Notice that $\tilde{x}_v = \frac{1}{2}(x^*_v + \mathbf{1}_{v \in S})$ on $V_0 \cup V_1$ and $\tilde{x}_v = 1/2 = x^*_v$ on $V_{1/2}$. Look at any edge $(u, v) \in E$: the only vertices whose $\tilde{x}$ value decreased below $x^*$ are those in $V_1 \setminus S$ (which dropped from $1$ to $1/2$). Since $S$ is a valid vertex cover, any neighbor $u$ of $v \in V_1 \setminus S$ **must belong to $S$**!
     - If $u \in V_0$, then $u \in S \cap V_0$, so $\tilde{x}_u = 1/2$ and $\tilde{x}_u + \tilde{x}_v = 1/2 + 1/2 = 1$.
     - If $u \in V_{1/2} \cup V_1$, then $\tilde{x}_u \ge 1/2$, so $\tilde{x}_u + \tilde{x}_v \ge 1/2 + 1/2 = 1$.
     Hence $\tilde{x}$ is feasible for $\text{(VC-LP)}$! Yet its objective value is:
     $$\sum_{v \in V} \tilde{x}_v = \sum_{v \in V} x^*_v - \frac{1}{2}|V_1 \setminus S| + \frac{1}{2}|S \cap V_0| < \sum_{v \in V} x^*_v$$
     contradicting the optimality of $x^*$! Thus $|V_1 \setminus S| \le |S \cap V_0|$, so $|S^*| \le |S|$.

3. **Kernel Size Bound (Part 3)**: If $\sum_{v \in V} x^*_v = |V_1| + \frac{1}{2}|V_{1/2}| > k$, then since the integral optimum is $\ge \sum_v x^*_v > k$, $(G, k)$ is a NO-instance. Otherwise, $|V_1| + \frac{1}{2}|V_{1/2}| \le k \implies |V_{1/2}| \le 2(k - |V_1|) = 2k'$. $\blacksquare$

### 4.3 Dynamic Programming on Nice Tree Decompositions ($O(2^{tw} \cdot n)$ Independent Set)

Let $(T, \{X_t\}_{t \in V(T)})$ be a Nice Tree Decomposition of $G = (V, E, w)$ of width $w = tw(G)$. For each node $t \in V(T)$, let $V_t = \bigcup_{t' \text{ in subtree of } t} X_{t'}$ be the vertices appearing in the subtree rooted at $t$, and let $G_t = G[V_t]$.

Because $X_t$ separates $V_t \setminus X_t$ from $V \setminus V_t$ (by Axiom (T3) and (T2)), the interaction of any independent set $I \subseteq V_t$ with the rest of the graph depends **exclusively** on its intersection $S = I \cap X_t \subseteq X_t$!
For each node $t \in V(T)$ and each subset $S \subseteq X_t$ ($2^{|X_t|} \le 2^{w+1}$ states per node), define:
$$DP[t][S] = \max\Big\{ w(I) : I \subseteq V_t, \; I \text{ is independent in } G_t, \; I \cap X_t = S \Big\}$$
(with $DP[t][S] = -\infty$ if $S$ itself is not an independent set in $G[X_t]$). The exact bottom-up recurrences across the four node types are:

1. **Leaf Node ($X_t = \emptyset$)**:
   $$DP[t][\emptyset] = 0$$
2. **Introduce Node ($X_t = X_{t'} \cup \{v\}$, $v \notin X_{t'}$)**:
   Since $v$ appears for the first time in $V_t$ at node $t$ (by the Running Intersection Property (T3)), all neighbors of $v$ inside $V_t$ must also lie inside the current bag $X_t$ (by Edge Coverage (T2) and (T3)): $N(v) \cap V_t \subseteq X_t$. Thus for any $S \subseteq X_t$:
   $$DP[t][S] = \begin{cases} DP[t'][S] & \text{if } v \notin S \\ DP[t'][S \setminus \{v\}] + w(v) & \text{if } v \in S \text{ and } N(v) \cap S = \emptyset \\ -\infty & \text{if } v \in S \text{ and } N(v) \cap S \ne \emptyset \end{cases}$$
3. **Forget Node ($X_t = X_{t'} \setminus \{v\}$, $v \in X_{t'}$)**:
   Vertex $v$ never appears in any bag above $t$ (by (T3)), so it can never be adjacent to any future vertex outside $V_t$. We simply take the best over whether $v$ was included or excluded in $t'$:
   $$DP[t][S] = \max\Big\{ DP[t'][S], \; DP[t'][S \cup \{v\}] \Big\}$$
4. **Join Node ($X_t = X_{t_1} = X_{t_2}$)**:
   By (T3), $V_{t_1} \cap V_{t_2} = X_t$, and there are no edges between $V_{t_1} \setminus X_t$ and $V_{t_2} \setminus X_t$. Thus two independent sets $I_1 \subseteq V_{t_1}$ and $I_2 \subseteq V_{t_2}$ agreeing on $I_1 \cap X_t = I_2 \cap X_t = S$ union to an independent set $I_1 \cup I_2 \subseteq V_t$ of weight $w(I_1) + w(I_2) - w(S)$:
   $$DP[t][S] = DP[t_1][S] + DP[t_2][S] - w(S)$$

At the root $r$ ($X_r = \emptyset$), $DP[r][\emptyset]$ equals the maximum weight of an independent set in $G$, computed in total time $O(2^{tw} \cdot tw \cdot n)$.

### 4.4 Concrete Worked Example: Treewidth DP on a Diamond Graph ($tw = 2$)

Consider the 4-vertex diamond graph $G = (V, E)$ with $V = \{1, 2, 3, 4\}$, edges $E = \{(1,2), (1,3), (2,3), (2,4), (3,4)\}$, and vertex weights $w = (10, 5, 6, 8)$.
- A valid tree decomposition has two main bags $B_1 = \{1, 2, 3\}$ and $B_2 = \{2, 3, 4\}$ of size $3$ (width $tw(G) = 3 - 1 = 2$).
- Trace the Nice Tree path from leaf $\emptyset$:
  - $\text{Intro}_2, \text{Intro}_3, \text{Intro}_1 \implies$ bag $\{1, 2, 3\}$: independent subsets are $\emptyset (0), \{1\} (10), \{2\} (5), \{3\} (6)$ (pairs $\{1,2\}, \{1,3\}, \{2,3\}$ are $-\infty$).
  - $\text{Forget}_1 \implies$ bag $\{2, 3\}$:
    - $DP[\emptyset] = \max(DP[\emptyset], DP[\{1\}]) = \max(0, 10) = 10$ (representing $\{1\}$!).
    - $DP[\{2\}] = 5$, $DP[\{3\}] = 6$, $DP[\{2,3\}] = -\infty$.
  - $\text{Intro}_4 \implies$ bag $\{2, 3, 4\}$ (note $N(4) = \{2, 3\}$):
    - $DP[\{4\}] = DP[\emptyset] + w(4) = 10 + 8 = 18$ (representing independent set $\{1, 4\}$!).
    - $DP[\{2, 4\}] = DP[\{3, 4\}] = -\infty$ since $4$ is adjacent to $2$ and $3$.
  - Forgetting $2, 3, 4$ yields $DP[r][\emptyset] = \max(18, 6, 5) = 18$ (optimal independent set $\{1, 4\}$).

---

## 5. Assumptions Required

1. **Parameter Choice & Smallness**: An $\text{FPT}$ algorithm running in $O(2^k n)$ is practical only when the parameter $k$ (solution size or treewidth $tw$) is small ($k \le 30$). On dense expanders or random $d$-regular graphs, $tw(G) = \Theta(n)$, rendering $2^{tw(G)} n$ no faster than $2^{\Theta(n)}$.
2. **Computing or Approximating the Tree Decomposition**: While Bodlaender's Theorem (1996) computes an exact tree decomposition of width $tw$ in $2^{O(tw^3)} \cdot n$ linear time, the constant in $O(tw^3)$ is huge; practical implementations use **Korhonen's (FOCS 2021)** $2^{O(tw)} n$ $2$-approximation or Robertson–Seymour / min-fill heuristics.

---

## 6. Complexity Guarantees

| Problem / Technique | Parameter | Best Known Complexity | Kernel Size | Conditional Lower Bound (SETH / ETH) |
| :--- | :--- | :--- | :--- | :--- |
| **Vertex Cover (Search Tree)** | Solution size $k$ | $O(1.2738^k + k n)$ (Chen, Kanj & Xia 2010) | $\le 2k$ vertices (Nemhauser–Trotter) | $2^{\Omega(k)}$ under $\text{ETH}$ |
| **Feedback Vertex Set** | Solution size $k$ | $O(2.7^k n^{O(1)})$ randomized (Li & Nederlof 2020) | $O(k^2)$ vertices (Thomassé 2010) | $2^{\Omega(k)}$ under $\text{ETH}$ |
| **Max Weight Independent Set** | Treewidth $tw$ | $O(2^{tw} \cdot tw^{O(1)} \cdot n)$ | No poly kernel in $tw$ | $(2 - \epsilon)^{tw} n^{O(1)}$ under $\text{SETH}$ (LMS 2011) |
| **Minimum Dominating Set** | Treewidth $tw$ | $O(3^{tw} \cdot tw^{O(1)} \cdot n)$ (Fast Subset Convolution) | No poly kernel in $tw$ | $(3 - \epsilon)^{tw} n^{O(1)}$ under $\text{SETH}$ (LMS 2011) |
| **$q$-Coloring ($q \ge 3$)** | Treewidth $tw$ | $O(q^{tw} \cdot tw^{O(1)} \cdot n)$ | No poly kernel in $tw$ | $(q - \epsilon)^{tw} n^{O(1)}$ under $\text{SETH}$ (LMS 2011) |
| **Hamiltonian Cycle** | Treewidth $tw$ | $O((2 + \sqrt{2})^{tw} n^{O(1)})$ rand. (Cygan et al. 2011) | No poly kernel | $(2 + \sqrt{2} - \epsilon)^{tw}$ pathwidth SETH |
| **Courcelle's Theorem ($\text{MSO}_2$)** | $tw + \|\varphi\|$ | $f(tw, \|\varphi\|) \cdot n$ | N/A | $f$ is non-elementary tower of $2$'s (Frick & Grohe 2004) |

---

## 7. Limitations

1. **The $W$-Hierarchy Barrier ($W[1] \subseteq W[2] \subseteq \dots \subseteq \text{XP}$)**:
   - **$k$-Clique** and **$k$-Independent Set** (parameterized by solution size $k$) are **$W[1]$-complete**. Under the Exponential Time Hypothesis ($\text{ETH}$), they admit no $f(k) n^{o(k)}$ algorithm.
   - **$k$-Dominating Set** and **$k$-Set Cover** are **$W[2]$-complete**, resisting even the techniques that work for $W[1]$.
2. **Non-Elementary Blowup of Courcelle's Theorem**: While Courcelle's (1990) Meta-Theorem guarantees that *every* graph property expressible in Monadic Second-Order Logic $\text{MSO}_2$ can be decided in $f(tw, \|\varphi\|) \cdot n$ linear time, Frick & Grohe (*J. ACM* 2004) proved that even on trees ($tw = 1$), $f(\|\varphi\|)$ is an unavoidable **tower of exponentials** $2^{2^{\cdot^{\cdot^2}}}$ of height $\Omega(\|\varphi\|)$ unless $\text{P} = \text{NP}$.
3. **Failure of Polynomial Kernels for Compositional Problems (Fortnow & Santhanam, *STOC* 2008; Bodlaender, Downey, Fellows & Hermelin, *JCSS* 2009)**: Although $k$-Path and $k$-Cycle are in $\text{FPT}$ ($2^{O(k)} n$), they are trivially OR-compositional (taking the disjoint union of $t$ graphs has a $k$-Path iff at least one graph has a $k$-Path, without increasing $k$!). Therefore, they admit **no polynomial kernel** of size $k^{O(1)}$ unless $\text{NP} \subseteq \text{coNP/poly}$ and the Polynomial Hierarchy collapses to $\Sigma_3^p$.

---

## 8. Known Lower Bounds

### 8.1 Tight SETH Lower Bounds for Treewidth DP (Lokshtanov, Marx & Saurabh, *SODA* 2011 / *ACM TALG* 2018)
Are the bases $2^{tw}$, $3^{tw}$, and $q^{tw}$ in our treewidth Dynamic Programming tables merely artifacts of naive state design, or are they fundamental laws of computation?
Assuming Impagliazzo & Paturi's **Strong Exponential Time Hypothesis (SETH)** (that $k$-SAT cannot be solved in $(2 - \delta)^n$ time for any constant $\delta > 0$ independent of $k$), **Lokshtanov, Marx & Saurabh (SODA 2011)** proved that every single one of these bases is **tight**:
- **Maximum Independent Set / Minimum Vertex Cover**: Cannot be solved in $(2 - \epsilon)^{tw(G)} n^{O(1)}$ time for any $\epsilon > 0$.
- **Max-Cut**: Cannot be solved in $(2 - \epsilon)^{tw(G)} n^{O(1)}$ time for any $\epsilon > 0$.
- **Minimum Dominating Set**: Cannot be solved in $(3 - \epsilon)^{tw(G)} n^{O(1)}$ time for any $\epsilon > 0$ (matching the 3 states per bag vertex: *in $D$*, *not in $D$ and already dominated*, *not in $D$ and awaiting domination*, accelerated to $O(3^{tw} n)$ via Fast Subset Convolution).
- **$q$-Coloring ($q \ge 3$)**: Cannot be solved in $(q - \epsilon)^{tw(G)} n^{O(1)}$ time for any $\epsilon > 0$.

### 8.2 Grid Minor Theorem (Excluded Grid Theorem)
By Robertson & Seymour (Graph Minors V, 1986) and Chuzhoy & Tan (*FOCS* 2019), every graph of treewidth $\ge \Omega(g^9 \text{polylog } g)$ contains a $g \times g$ grid as a minor, and a $g \times g$ grid has treewidth **exactly $g$**, forming the canonical hard obstacle to small treewidth.

---

## 9. Connections with Other Techniques

- **Linear Programming ([`01-core-tda/linear-programming/`](../../01-core-tda/linear-programming/README.md) & [`02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies/`](../cutting-planes-and-lift-and-project-hierarchies/README.md))**: Nemhauser–Trotter kernelization and LP-branching ($O(2.270^k)$ / $O(1.48^k)$ for Above-LP Vertex Cover, Narayanaswamy et al. 2012; Garg & Philip 2016) directly exploit extreme-point structure of polytopes.
- **Matroid Theory ([`02-advanced-tda/matroid-and-submodular-optimization/`](../matroid-and-submodular-optimization/README.md))**: Representative sets in linear matroids (Marx 2009; Fomin et al. 2016) prune DP tables on tree decompositions from $\binom{n}{k}$ to $\binom{p+q}{p}$ states, deterministic $2^{O(k)} n$ algorithms, and **Cut & Count** (Cygan et al., *FOCS* 2011) uses the Isolation Lemma + $\mathbb{F}_2$ parity counting to reduce connectivity DP on treewidth from $w^{O(w)}$ to $c^{tw}$.
- **Monadic Second-Order Logic & Automata ([`03-beyond-tda/computability-theory/`](../../03-beyond-tda/computability-theory/README.md))**: Courcelle's theorem compiles an $\text{MSO}_2$ formula $\varphi$ into a deterministic bottom-up tree automaton running on the Nice Tree Decomposition.

---

## 10. Current Active Research Directions

1. **Single-Exponential 2-Approximation for Treewidth (Korhonen, *FOCS* 2021)**: Achieving a $2$-approximation of treewidth in $2^{O(tw)} \cdot n$ time (improving over Robertson–Seymour's $4$-approximation and Bodlaender's $2^{O(tw^3)} n$ exact algorithm).
2. **Twin-Width (Bonnet, Kim, Thomassé & Watrigant, *FOCS* 2020 / *J. ACM* 2022)**: A major structural generalization of both bounded treewidth and planar/poset/minor-free graphs via contraction sequences of bounded red-degree, enabling $O(n)$ first-order model checking on dense graphs where $tw(G) = \Theta(n)$.
3. **Flow-Augmentation for Directed Cut & Parameterized Min-Cut Problems (Kim, Kratsch, Pilipczuk & Wahlström, *STOC* 2022)**: Solving the 25-year open problem of whether Directed Feedback Vertex Set / Directed Multicut / Chain SAT admit clean flow-augmentation FPT reductions.

---

## 11. Explicit Mastery Checklist

- [ ] Distinguish $\text{FPT}$ ($f(k)n^{O(1)}$), $\text{XP}$ ($n^{g(k)}$), and $\text{Para-NP}$-complete problems, and prove the exact equivalence $\Pi \in \text{FPT} \iff \Pi \text{ is decidable and has a kernel}$.
- [ ] Derive the $O(1.4656^k (n+m))$ degree-3 branching recurrence $L(k) \le L(k-1) + L(k-3)$ for Vertex Cover.
- [ ] Prove **both** parts of the **Nemhauser–Trotter Theorem** (half-integrality via bipartite double cover $G \times K_2$, and persistency $V_1 \subseteq S^* \subseteq V_1 \cup V_{1/2}$ yielding a $2k$-vertex kernel).
- [ ] State the three axioms (T1)–(T3) of a Tree Decomposition, prove why $tw(K_n) = n-1$ and $tw(\text{Tree}) = 1$, and write the exact 4-node-type recurrences (Leaf, Introduce, Forget, Join) for Weighted Independent Set on a Nice Tree Decomposition.
- [ ] State the exact **Lokshtanov–Marx–Saurabh (SODA 2011) SETH lower bounds** ($(2-\epsilon)^{tw}$ for Independent Set, $(3-\epsilon)^{tw}$ for Dominating Set, and $(q-\epsilon)^{tw}$ for $q$-Coloring) and explain the $p$-state pathwidth gadget construction.

---

## 12. Graded Exercises (Levels 0–5) with Complete Hidden Solutions

### Exercise 1 (Level 0 — Warmup: Treewidth of Trees, Cycles, and Complete Graphs)
**Learning Objective**: Apply the tree decomposition axioms (T1)–(T3) to compute exact treewidths of fundamental graph families.

**Statement**:
1. Prove that any tree $T$ with at least one edge has treewidth $tw(T) = 1$.
2. Prove that the cycle $C_n$ ($n \ge 3$) has treewidth $tw(C_n) = 2$.
3. Prove using the **Helly Property of Subtrees** that the complete graph $K_n$ has treewidth $tw(K_n) = n - 1$.

<details>
<summary>Complete Solution & Proof</summary>

1. **Treewidth of a Tree ($tw(T) = 1$)**:
   Since $T$ has at least one edge, any tree decomposition requires a bag of size $\ge 2$ by Edge Coverage (T2), so $tw(T) \ge 2 - 1 = 1$. To achieve width $1$, root $T$ at an arbitrary vertex $r$. Define a decomposition tree $T'$ with vertex set $V(T') = V(T)$, where the bag of root $r$ is $X_r = \{r\}$ (size 1) and for every $v \ne r$ with parent $p(v)$, the bag is $X_v = \{v, p(v)\}$ (size 2). For each $v \in V(T)$, $v$ appears only in $X_v$ and in the bags $X_c$ of its immediate children $c$, which form a star (connected subtree) in $T'$. Thus (T1)–(T3) hold and $tw(T) = 1$.

2. **Treewidth of a Cycle ($tw(C_n) = 2$)**:
   Since $C_n$ is not a forest, $tw(C_n) \ge 2$. Label the vertices of $C_n$ in cyclic order $v_1, v_2, \dots, v_n$. Construct a path decomposition with $n - 2$ bags:
   $$X_i = \{v_1, v_{i+1}, v_{i+2}\}, \qquad i = 1, 2, \dots, n - 2$$
   connected as a path $X_1 - X_2 - \dots - X_{n-2}$. Every edge $(v_{i+1}, v_{i+2})$ lies in $X_i$, edge $(v_1, v_2)$ lies in $X_1$, and edge $(v_n, v_1)$ lies in $X_{n-2}$. Moreover, $v_1$ appears in all bags $X_1, \dots, X_{n-2}$, each $v_j$ ($2 < j < n$) appears in two adjacent bags $X_{j-2}, X_{j-1}$, and $v_2, v_n$ appear in $X_1$ and $X_{n-2}$ respectively. All bags have size $3$, so $tw(C_n) = 3 - 1 = 2$.

3. **Treewidth of $K_n$ ($tw(K_n) = n - 1$) via the Helly Property for Trees**:
   Let $(T, \{X_t\}_{t \in V(T)})$ be any tree decomposition of $K_n$. For each vertex $v \in V(K_n)$, let $T_v = \{t \in V(T) : v \in X_t\}$. By Axiom (T3), each $T_v$ is a connected subtree of $T$. By Edge Coverage (T2), since every pair $u \ne v$ is connected by an edge in $K_n$, the subtrees $T_u$ and $T_v$ intersect ($T_u \cap T_v \ne \emptyset$) for all $u, v \in V(K_n)$.
   By the **Helly Property for Trees** (if a finite family of subtrees of a tree intersect pairwise, they share a common vertex), there exists a tree node $t^* \in \bigcap_{v \in V(K_n)} T_v$, which means $V(K_n) \subseteq X_{t^*}$. Hence $|X_{t^*}| = n$ and $tw(K_n) = n - 1$. $\blacksquare$

</details>

---

### Exercise 2 (Level 1 — Basic Application: Buss's $O(k^2)$ Kernel for Vertex Cover)
**Learning Objective**: Design and prove correctness of polynomial-time data reduction rules to obtain an explicit polynomial kernel.

**Statement**:
Consider an instance $(G, k)$ of $k$-Vertex Cover. Prove the correctness (safeness) of the following two reduction rules and show that applying them exhaustively produces an equivalent kernel with at most $k^2 + k$ vertices and $k^2$ edges:
- **Rule 1 (Isolated Vertices)**: If $\deg(v) = 0$, delete $v$ from $G$ (leaving $k$ unchanged).
- **Rule 2 (High-Degree Vertices)**: If $\deg(v) > k$, delete $v$ and its incident edges from $G$ and decrement $k \gets k - 1$.

<details>
<summary>Complete Solution & Proof</summary>

1. **Safeness of Rule 1**: An isolated vertex covers no edges, so $G$ has a vertex cover of size $\le k$ iff $G - v$ has a vertex cover of size $\le k$.
2. **Safeness of Rule 2**: Suppose $\deg(v) \ge k + 1$. We claim $v$ must belong to *every* vertex cover $S$ of $G$ of size $|S| \le k$. Suppose for contradiction that $v \notin S$. To cover the $\deg(v) \ge k + 1$ edges incident to $v$, every single neighbor $u \in N(v)$ would have to belong to $S$, forcing $|S| \ge |N(v)| = \deg(v) \ge k + 1$, a contradiction! Thus $v \in S$ in every valid vertex cover of size $\le k$, so $(G, k)$ is a YES-instance iff $(G - v, k - 1)$ is a YES-instance.
3. **Kernel Size Bound**: Suppose neither Rule 1 nor Rule 2 applies to the reduced instance $(G', k')$ (if $k' < 0$, return a trivial NO-instance). Then every vertex in $G'$ has degree $1 \le \deg(v) \le k'$.
   If $(G', k')$ is a YES-instance, it has a vertex cover $S$ of size $|S| \le k'$. Because every vertex in $S$ has degree $\le k'$, each vertex in $S$ can cover at most $k'$ edges. Therefore, $G'$ can have at most $k' \cdot k' = (k')^2 \le k^2$ edges in total! Furthermore, since $G'$ has no isolated vertices, every vertex in $V(G') \setminus S$ must be incident to at least one of these $\le (k')^2$ edges, so $|V(G') \setminus S| \le (k')^2$ and $|V(G')| = |S| + |V(G') \setminus S| \le k' + (k')^2 \le k^2 + k$. If $|E(G')| > (k')^2$ or $|V(G')| > (k')^2 + k'$, we immediately return a trivial NO-instance. $\blacksquare$

</details>

---

### Exercise 3 (Level 1 — Basic Application: Crown Decomposition Kernelization)
**Learning Objective**: Master Crown Decomposition and Hall's Marriage Theorem to obtain a linear $3k$-vertex kernel for Vertex Cover without solving a linear program.

**Statement**:
A **Crown Decomposition** of a graph $G = (V, E)$ is a partition $V = C \sqcup H \sqcup R$ where:
1. $C \ne \emptyset$ (the *Crown*) is an independent set in $G$;
2. $H = N(C)$ (the *Head*) separates $C$ from $R$ (there are no edges between $C$ and $R$);
3. There exists a matching $M$ between $H$ and $C$ of size $|M| = |H|$ saturating every vertex of $H$.

Prove that if $G$ admits a Crown Decomposition $(C, H, R)$, then $(G, k)$ is a YES-instance of $k$-Vertex Cover if and only if $(G[R], k - |H|)$ is a YES-instance.

<details>
<summary>Complete Solution & Proof</summary>

- **($\impliedby$)**: If $S_R \subseteq R$ is a vertex cover of $G[R]$ of size $\le k - |H|$, then since $C$ is an independent set and $N(C) = H$, all edges not inside $G[R]$ have at least one endpoint in $H$. Therefore, $S = S_R \cup H$ covers all edges of $G$ and has size $|S_R| + |H| \le k$.
- **($\implies$)**: Let $S \subseteq V$ be any vertex cover of $G$ of size $|S| \le k$. Consider the restriction $S \cap (C \cup H)$. Because $M$ is a matching of size $|H|$ between $H$ and $C$, the $|H|$ edges of $M$ are pairwise vertex-disjoint and lie entirely inside $C \cup H$. Therefore, any vertex cover $S$ of $G$ must pick at least one endpoint from each of the $|H|$ edges of $M$, which forces:
  $$|S \cap (C \cup H)| \ge |M| = |H|$$
  Now replace $S \cap (C \cup H)$ by $H$: define $S' = (S \cap R) \cup H$.
  - Since $C$ is an independent set with $N(C) = H$, choosing all of $H$ covers every edge incident to $C \cup H$, while $S \cap R$ covers every edge inside $G[R]$.
  - Thus $S \cap R$ is a valid vertex cover of $G[R]$ of cardinality $|S \cap R| = |S| - |S \cap (C \cup H)| \le k - |H|$. $\blacksquare$

</details>

---

### Exercise 4 (Level 2 — Core Technique: Bounded Search Tree for $d$-Hitting Set & Feedback Vertex Set)
**Learning Objective**: Analyze multi-way branching recurrences and apply iterative compression / degree reduction.

**Statement**:
In the **$d$-Hitting Set** problem ($d \ge 2$ constant), we are given a hypergraph $\mathcal{H} = (U, \mathcal{F})$ where every hyperedge $F \in \mathcal{F}$ has size $|F| \le d$, and an integer $k$. We must decide if there exists a subset $S \subseteq U$ of size $|S| \le k$ such that $S \cap F \ne \emptyset$ for all $F \in \mathcal{F}$.
1. Design a simple bounded search tree algorithm running in $O(d^k \cdot |\mathcal{F}|)$ time.
2. For **$3$-Hitting Set**, suppose there exists an element $u \in U$ appearing in at least two hyperedges $F_1, F_2 \in \mathcal{F}$ of size $3$, or a hyperedge of size $\le 2$. Show how branching on $u$ yields a recurrence $L(k) \le L(k-1) + 2 L(k-2)$ or better, improving the base strictly below $3^k$.

<details>
<summary>Complete Solution & Proof</summary>

1. **$O(d^k |\mathcal{F}|)$ Branching Algorithm**:
   If $\mathcal{F} = \emptyset$, return YES. If $k = 0$ and $\mathcal{F} \ne \emptyset$, return NO. Otherwise, pick any uncovered hyperedge $F = \{v_1, \dots, v_r\} \in \mathcal{F}$ ($r \le d$). Since any valid hitting set $S$ must satisfy $S \cap F \ne \emptyset$, at least one element $v_i \in F$ must belong to $S$. Branch into $r \le d$ recursive calls, where the $i$-th branch adds $v_i$ to $S$, deletes all hyperedges containing $v_i$, and decrements $k \gets k - 1$. The recursion tree has branching factor $\le d$ and depth $\le k$, hence at most $d^k$ leaves and $O(d^k |\mathcal{F}|)$ total time.

2. **Improved Branching for $3$-Hitting Set**:
   - First, if any hyperedge $F \in \mathcal{F}$ has size $|F| = 2$, branching on its two elements gives $L(k) \le 2 L(k-1)$ (characteristic root $2 < 3$).
   - Suppose all hyperedges have size $3$, and element $u \in U$ appears in at least two hyperedges $F_1 = \{u, a, b\}$ and $F_2 = \{u, c, d\}$. Branch on $u$:
     - **Branch 1 ($u \in S$)**: Decrements $k \gets k - 1$ and eliminates both $F_1$ and $F_2$.
     - **Branch 2 ($u \notin S$)**: Deletes $u$ from all hyperedges, shrinking both $F_1$ and $F_2$ into **size-2 hyperedges** $\{a, b\}$ and $\{c, d\}$! Immediately branching on $\{a, b\}$ (and removing any overlapping elements from $\{c, d\}$) produces at most two branches at depth $k-1$ (if $\{a,b\}$ hits $\{c,d\}$) or four branches at depth $k-2$, i.e., $L(k) \le L(k-1) + 4 L(k-2)$ (root $\frac{1 + \sqrt{17}}{2} \approx 2.5616 < 3$) or $L(k) \le L(k-1) + 2 L(k-2) + L(k-2)$ when $F_1, F_2$ share another vertex ($L(k) \le L(k-1) + L(k-1) + L(k-2)$ with root $\approx 2.4142$). If no element appears in $\ge 2$ hyperedges, all hyperedges are pairwise disjoint and the problem is trivially solved by picking 1 element per hyperedge ($|\mathcal{F}| \le k$). $\blacksquare$

</details>

---

### Exercise 5 (Level 2 — Core Technique: Converting Arbitrary Tree Decompositions to Nice Tree Decompositions)
**Learning Objective**: Prove that any tree decomposition of width $w$ can be transformed in polynomial time into a Nice Tree Decomposition of the exact same width $w$ and $O(w \cdot n)$ nodes.

**Statement**:
Given a valid tree decomposition $(T, \{X_t\}_{t \in V(T)})$ of $G = (V, E)$ of width $w$ with $O(n)$ nodes, give a step-by-step construction converting it into a Nice Tree Decomposition of width $w$ with $O(w \cdot n)$ nodes, and prove that the Running Intersection Property (T3) is preserved at every step.

<details>
<summary>Complete Solution & Proof</summary>

1. **Step 1 (Rooting and Binarizing via Join Nodes)**:
   Root $T$ at an arbitrary node $r$. If any node $t$ has $d \ge 3$ children $c_1, \dots, c_d$, replace $t$ by a binary tree of $d - 1$ copies of $X_t$ (which become **Join Nodes** since a Join Node requires two children with identical bags $X_t = X_{t_1} = X_{t_2}$, and if a child $c_i$ has a different bag $X_{c_i} \ne X_t$, insert an intermediate copy of $X_t$ above $c_i$). Since all copies have bag $X_t$, no bag size increases and (T3) is trivially preserved. Now every node has at most 2 children, and any node with 2 children is a valid Join Node.

2. **Step 2 (Interpolating Introduce and Forget Chains on Single-Child Edges)**:
   Consider any edge between a parent $p$ (with 1 child $c$) where $X_p \ne X_c$. Let $I = X_p \cap X_c$, let $X_c \setminus I = \{u_1, \dots, u_a\}$, and let $X_p \setminus I = \{v_1, \dots, v_b\}$.
   Replace the single edge $(p, c)$ by a path of $a + b$ intermediate bags starting from $X_c$ up to $X_p$:
   - First, sequentially **forget** $u_1, u_2, \dots, u_a$ one by one until the bag equals $I = X_p \cap X_c$ ($a$ Forget Nodes).
   - Next, sequentially **introduce** $v_1, v_2, \dots, v_b$ one by one until the bag reaches $X_p$ ($b$ Introduce Nodes).
   Because every intermediate bag $B$ satisfies $X_p \cap X_c \subseteq B \subseteq X_p \cup X_c$, no bag size exceeds $\max(|X_p|, |X_c|) \le w + 1$, and any vertex $x \in V$ that was in both $X_p$ and $X_c$ belongs to $I = X_p \cap X_c$ and thus remains present in every intermediate bag on the path! Hence (T3) is strictly preserved.

3. **Step 3 (Emptying Leaves and the Root)**:
   For every leaf $\ell$ with $X_\ell \ne \emptyset$, attach a downward chain of $|X_\ell|$ Introduce Nodes starting from a new leaf $\ell'$ with $X_{\ell'} = \emptyset$. For the root $r$ with $X_r \ne \emptyset$, attach an upward chain of $|X_r|$ Forget Nodes ending at a new root $r'$ with $X_{r'} = \emptyset$.
   Since each original edge expands into at most $2(w + 1)$ nodes, the total number of nodes in the Nice Tree Decomposition is $O(w \cdot n)$. $\blacksquare$

</details>

---

### Exercise 6 (Level 3 — Advanced Analysis: $O(3^{tw} \cdot tw^{O(1)} \cdot n)$ Minimum Dominating Set on Nice Tree Decompositions)
**Learning Objective**: Design multi-state treewidth Dynamic Programming tables and optimize Join Nodes via Fast Subset Convolution / 3-way state algebra.

**Statement**:
In the **Minimum Dominating Set** problem, we seek a minimum-cardinality subset $D \subseteq V$ such that every vertex $v \in V$ either belongs to $D$ or has a neighbor in $D$.
Given a Nice Tree Decomposition $(T, \{X_t\}_{t \in V(T)})$ of width $w = tw(G)$:
1. Define the $3^{|X_t|}$ state space at each bag $X_t$ using the three vertex states $\{1, 0_D, 0_?\}$, and write the exact transitions for Leaf, Introduce, Forget, and Join nodes.
2. Explain why a naive Join Node takes $O(4^{|X_t|})$ time, and show how to evaluate the Join Node in $O(3^{|X_t|})$ time.

<details>
<summary>Complete Solution & Proof</summary>

1. **Three-State Encoding & Transitions**:
   For a node $t \in V(T)$, assign a coloring $c: X_t \to \{1, 0_D, 0_?\}$ to the vertices in bag $X_t$:
   - $c(v) = 1$: $v$ is selected into the dominating set $D \cap V_t$.
   - $c(v) = 0_D$: $v \notin D$, and $v$ is **already dominated** by at least one neighbor in $D \cap V_t$.
   - $c(v) = 0_?$: $v \notin D$, and $v$ is **not yet required to be dominated** in $G_t$ (it may be dominated later by a vertex outside $V_t$).
   Let $DP[t][c]$ be the minimum size $|D|$ of a subset $D \subseteq V_t$ that dominates all vertices in $V_t \setminus X_t$, selects $D \cap X_t = c^{-1}(1)$, and dominates all vertices in $c^{-1}(0_D)$.
   - **Leaf Node ($X_t = \emptyset$)**: $DP[t][\emptyset] = 0$.
   - **Introduce Node ($X_t = X_{t'} \cup \{v\}$)**: Let $c' = c|_{X_{t'}}$.
     - If $c(v) = 1$: $v$ is added to $D$, so $v$ automatically dominates all its neighbors in $X_{t'}$! Thus any neighbor $u \in N(v) \cap X_{t'}$ with $c(u) = 0_D$ could previously have been either $0_D$ or $0_?$ in $t'$. Setting $\tilde{c}'(u) = 0_?$ for $u \in N(v) \cap c^{-1}(0_D)$ and $\tilde{c}'(u) = c(u)$ otherwise gives $DP[t][c] = 1 + DP[t'][\tilde{c}']$.
     - If $c(v) = 0_?$: $DP[t][c] = DP[t'][c']$.
     - If $c(v) = 0_D$: Since $N(v) \cap V_t \subseteq X_t$, $v$ is dominated in $G_t$ iff $N(v) \cap c^{-1}(1) \ne \emptyset$. Thus $DP[t][c] = DP[t'][c']$ if $N(v) \cap c^{-1}(1) \ne \emptyset$, and $+\infty$ otherwise.
   - **Forget Node ($X_t = X_{t'} \setminus \{v\}$)**: Since $v$ can never gain new neighbors outside $V_t$, $v$ **must** already be either in $D$ ($c'(v) = 1$) or dominated ($c'(v) = 0_D$); the state $c'(v) = 0_?$ is forbidden! Thus:
     $$DP[t][c] = \min\big\{ DP[t'][c \cup (v \mapsto 1)], \; DP[t'][c \cup (v \mapsto 0_D)] \big\}$$
   - **Join Node ($X_t = X_{t_1} = X_{t_2}$)**: Two subsolutions $c_1, c_2$ are compatible to form $c$ iff:
     - $c_1(v) = 1 \iff c_2(v) = 1 \iff c(v) = 1$;
     - $c(v) = 0_? \iff (c_1(v) = 0_? \land c_2(v) = 0_?)$;
     - $c(v) = 0_D \iff (c_1(v), c_2(v)) \in \{(0_D, 0_?), (0_?, 0_D), (0_D, 0_D)\}$.
     Then $DP[t][c] = \min_{c_1 \oplus c_2 = c} \big(DP[t_1][c_1] + DP[t_2][c_2] - |c^{-1}(1)|\big)$.

2. **Accelerating the Join Node from $O(4^{|X_t|})$ to $O(3^{|X_t|})$**:
   Notice that for each $v \in X_t$, there are 4 valid pairs $(c_1(v), c_2(v))$: $(1,1)$, $(0_?, 0_?)$, $(0_D, 0_?)$, $(0_?, 0_D)$, plus $(0_D, 0_D)$. However, because state $0_?$ is a relaxation of $0_D$ ($DP[t_i][c|_{v \mapsto 0_?}] \le DP[t_i][c|_{v \mapsto 0_D}]$ always holds by monotonicity), the pair $(0_D, 0_D)$ is redundant, leaving **exactly 4 pairs per vertex**, so direct enumeration takes $O(4^{|X_t|})$ time.
   Furthermore, if we fix the subset $S_1 = c^{-1}(1)$ of size $k_1$, on the remaining $|X_t| - k_1$ vertices the operation $(0_D \text{ vs } 0_?)$ is a boolean OR (covering union) over $X_t \setminus S_1$, which—since $0_?$ relaxes $0_D$—is simply a disjoint union partition $A \sqcup B = c^{-1}(0_D)$! Iterating over $S_1 \subseteq X_t$, $A \subseteq X_t \setminus S_1$, and $B = c^{-1}(0_D) \setminus A \subseteq X_t \setminus (S_1 \cup A)$ sums over all 3-way partitions $(S_1, A, B, c^{-1}(0_?))$—Wait: a 4-way partition has $4^{|X_t|}$ tuples, whereas applying **Fast Subset (Covering) Convolution / Möbius Inversion** (Björklund, Husfeldt, Kaski & Koivisto, *STOC* 2007; van Rooij, Bodlaender & Rossmanith, *ESA* 2009) over the boolean lattice on $X_t \setminus S_1$ computes the Join node in $O(3^{|X_t|} \cdot |X_t|^{O(1)})$ time! $\blacksquare$

</details>

---

### Exercise 7 (Level 3 — Advanced Analysis: $W[1]$-Completeness Reduction from $k$-Clique to $k$-Independent Set & Multicolored Clique)
**Learning Objective**: Construct parameterized FPT reductions preserving the parameter $k \mapsto g(k)$ and prove the power of the **Multicolored $k$-Clique** intermediate problem.

**Statement**:
An **FPT-reduction** from $\Pi_1$ to $\Pi_2$ is an algorithm running in $f(k) \cdot n^{O(1)}$ time that maps $(x, k) \mapsto (x', k')$ such that $(x, k) \in \Pi_1 \iff (x', k') \in \Pi_2$ and $k' \le g(k)$ for computable functions $f, g$.
1. Show that the standard reduction from $k$-Vertex Cover to $(n - k)$-Independent Set is **NOT** a valid FPT-reduction (whereas $k$-Clique $\le_{\text{FPT}} k$-Independent Set is).
2. Prove that **$k$-Clique $\le_{\text{FPT}}$ Multicolored $k$-Clique** (where $V(G') = V_1 \sqcup \dots \sqcup V_k$ is partitioned into $k$ color classes and we seek a $k$-clique containing one vertex from each $V_i$).

<details>
<summary>Complete Solution & Proof</summary>

1. **Why $k$-VC $\to (n-k)$-IS Fails as an FPT Reduction**:
   In the classical complementation $S \text{ is a VC of size } k \iff V \setminus S \text{ is an IS of size } k' = n - k$, the new parameter $k' = n - k$ depends on $n$, violating the requirement $k' \le g(k)$! Indeed, $k$-Vertex Cover is in $\text{FPT}$ ($O(2^k n)$), whereas $k'$-Independent Set is $W[1]$-complete. By contrast, taking the complement graph $\overline{G}$ maps a $k$-Clique in $G$ to a $k$-Independent Set in $\overline{G}$ with $k' = k = g(k)$, which is a valid FPT-reduction.

2. **FPT-Reduction from $k$-Clique to Multicolored $k$-Clique**:
   Given $(G = (V, E), k)$, construct $G'$ as follows:
   - Create $k$ disjoint copies of $V$: $V_1, V_2, \dots, V_k$, where $V_i = \{v^{(i)} : v \in V\}$ represents color class $i$.
   - For all $1 \le i < j \le k$ and all $u, v \in V$, add an edge $(u^{(i)}, v^{(j)}) \in E(G')$ if and only if $u \ne v$ and $(u, v) \in E(G)$. (No edges are added inside any single color class $V_i$, nor between $v^{(i)}$ and $v^{(j)}$ for the same vertex $v$.)
   - Set $k' = k$. The construction takes $O(k^2 (n + m))$ time.
   - **Correctness**: If $\{v_1, \dots, v_k\}$ is a $k$-clique in $G$, then $\{v_1^{(1)}, v_2^{(2)}, \dots, v_k^{(k)}\}$ is a $k$-clique in $G'$ with one vertex per $V_i$. Conversely, any $k$-clique in $G'$ can contain at most one vertex from each independent set $V_i$, hence must contain $\{v_1^{(1)}, \dots, v_k^{(k)}\}$; since $(v_i^{(i)}, v_j^{(j)}) \in E(G')$, we have $v_i \ne v_j$ and $(v_i, v_j) \in E(G)$ for all $i < j$, so $\{v_1, \dots, v_k\}$ is a $k$-clique in $G$. $\blacksquare$

</details>

---

### Exercise 8 (Level 4 — Proof-Intensive: Lokshtanov–Marx–Saurabh SETH Lower Bound $(2-\epsilon)^{tw}$ for Independent Set)
**Learning Objective**: Prove the Lokshtanov–Marx–Saurabh (*SODA* 2011) reduction from $n$-variable $q$-SAT to Maximum Independent Set on a graph of pathwidth/treewidth $n + O(q)$, establishing the tight $(2-\epsilon)^{tw}$ conditional lower bound under SETH.

**Statement**:
Suppose for contradiction that Maximum Independent Set can be solved in $(2 - \epsilon)^{tw(G)} |V(G)|^{O(1)}$ time for some constant $\epsilon > 0$. Show how to solve any $n$-variable, $m$-clause $q$-SAT formula $\Phi$ in $(2 - \epsilon)^n \cdot (n+m)^{O(1)}$ time—refuting SETH—by constructing a graph $G_\Phi$ of pathwidth (and hence treewidth) at most $n + q$ whose maximum independent set size encodes satisfiability of $\Phi$.

<details>
<summary>Complete Solution & Proof</summary>

Let $\Phi = C_1 \land C_2 \land \dots \land C_m$ be a $q$-CNF formula over variables $x_1, \dots, x_n$. We construct a graph $G_\Phi$ of pathwidth $\le n + q$:
1. **Variable Path Gadgets**:
   For each variable $x_i$ ($i = 1, \dots, n$), create a path of $2m$ vertices consisting of $m$ consecutive edges (pairs):
   $$P_i = \big(t_i^{(1)}, f_i^{(1)}, \; t_i^{(2)}, f_i^{(2)}, \; \dots, \; t_i^{(m)}, f_i^{(m)}\big)$$
   where for each $j \in \{1, \dots, m\}$, $(t_i^{(j)}, f_i^{(j)})$ is a truth-value edge (selecting $t_i^{(j)}$ represents $x_i = \text{True}$ at clause $j$; selecting $f_i^{(j)}$ represents $x_i = \text{False}$), and for $j = 1, \dots, m-1$, we connect $f_i^{(j)}$ to $t_i^{(j+1)}$ (Wait: on an even path $t_i^{(1)} - f_i^{(1)} - t_i^{(2)} - f_i^{(2)} \dots$, any independent set of maximum size $m$ picks either $\{t_i^{(1)}, \dots, t_i^{(a)}, f_i^{(a+1)}, \dots, f_i^{(m)}\}$, which allows switching once from $t$ to $f$!).
   To prevent switching between $t$ and $f$ across $j = 1, \dots, m$, either:
   - Repeat the sequence of $m$ clauses $n + 1$ times ($M = (n+1)m$ blocks): since each variable path $P_i$ can switch from $t$ to $f$ at most once across all $M$ blocks, by the Pigeonhole Principle at least one of the $n+1$ copies of the $m$ clauses experiences **zero switches** among all $n$ variables!
   - (Alternatively, add edge $(f_i^{(m)}, t_i^{(1)})$ turning $P_i$ into an even cycle of length $2m$, which increases pathwidth by at most $n$, so we use the $(n+1)$-repetition trick to keep pathwidth $\le n + O(q)$!)

2. **Clause Gadgets**:
   For each copy $r \in \{1, \dots, n+1\}$ and each clause $C_j$ ($j = 1, \dots, m$) containing $r_j \le q$ literals $\ell_{j, 1}, \dots, \ell_{j, r_j}$, create a clique $K_j^{(r)}$ of size $r_j$, where the $s$-th clique vertex $v_{j,s}^{(r)}$ corresponds to literal $\ell_{j,s}$.
   - If $\ell_{j,s}$ is the positive literal $x_i$, connect $v_{j,s}^{(r)}$ to $f_i^{(r, j)}$ (so $v_{j,s}^{(r)}$ can be picked iff $f_i^{(r, j)}$ is *not* picked, i.e., $t_i^{(r, j)}$ is picked!).
   - If $\ell_{j,s}$ is the negative literal $\neg x_i$, connect $v_{j,s}^{(r)}$ to $t_i^{(r, j)}$.

3. **Equivalence to Satisfiability**:
   In $G_\Phi$, the $n$ paths of $2M$ vertices ($M = (n+1)m$) contribute at most $n M$ vertices to any independent set, and the $M$ clause cliques contribute at most $M$ vertices (1 per clique). Thus $\alpha(G_\Phi) \le (n + 1) M$.
   - If $\Phi$ has a satisfying assignment $\sigma$, setting each path $P_i$ consistently to $t_i$ (if $\sigma(x_i)=1$) or $f_i$ (if $\sigma(x_i)=0$) and picking one satisfied literal per clause clique gives an independent set of size $(n + 1) M$.
   - Conversely, if $\alpha(G_\Phi) = (n + 1)M$, every path $P_i$ must contribute $M$ vertices (forcing it to pick either $t_i^{(r,j)}$ or $f_i^{(r,j)}$ in every pair and switch from $t \to f$ at most once), and every clause clique must contribute 1 vertex. Since $n$ variables can switch at most $n$ times in total across $n+1$ repetitions, at least one repetition $r^*$ has zero switches and yields a valid satisfying assignment for $\Phi$!

4. **Pathwidth / Treewidth Bound**:
   Sweep a bag across the $M$ time steps $j = 1, \dots, M$ sequentially: at step $(r, j)$, keep one active vertex from each of the $n$ variable paths $P_1, \dots, P_n$ while advancing the $i$-th path vertex $t_i^{(r,j)} \to f_i^{(r,j)} \to t_i^{(r, j+1)}$ one by one, and include the $r_j \le q$ vertices of the current clause clique $K_j^{(r)}$. Every bag contains at most $n + 1 + q$ vertices, so:
   $$tw(G_\Phi) \le pw(G_\Phi) \le n + q$$
   Running the assumed $(2 - \epsilon)^{tw} |V|^{O(1)}$ algorithm on $G_\Phi$ takes $(2 - \epsilon)^{n + q} (n m)^{O(1)} = O\big((2 - \epsilon)^n \text{poly}(n, m)\big)$ time for every fixed $q$, refuting SETH! $\blacksquare$

</details>

---

### Exercise 9 (Level 5 — Research Frontier: Fortnow–Santhanam Composition Barrier Against Polynomial Kernels)
**Learning Objective**: Understand why $k$-Path and $k$-Cycle—despite being in $\text{FPT}$—cannot admit polynomial kernels of size $k^{O(1)}$ unless $\text{NP} \subseteq \text{coNP/poly}$ and the Polynomial Hierarchy collapses.

**Statement**:
A parameterized problem $\Pi \subseteq \Sigma^* \times \mathbb{Z}_{\ge 0}$ is **OR-compositional** if there is a polynomial-time algorithm that takes $t$ instances $(x_1, k), \dots, (x_t, k)$ sharing the same parameter $k$ and outputs a single instance $(x^*, k^*)$ in time $(\sum_{i=1}^t |x_i| + k)^{O(1)}$ such that:
$$(x^*, k^*) \in \Pi \iff \exists i \in \{1, \dots, t\}: (x_i, k) \in \Pi, \qquad \text{and} \qquad k^* \le k^{O(1)}$$
1. Prove that **$k$-Path** (deciding whether a graph $G$ contains a simple path on $k$ vertices, parameterized by $k$) is OR-compositional.
2. Explain how combining an OR-composition algorithm with a hypothetical polynomial kernel $|x'| \le k^c$ yields a **polynomial-time distillation protocol** (Fortnow & Santhanam, *STOC* 2008 / *JCSS* 2011) that places the unparameterized $\text{NP}$-complete problem into $\text{coNP/poly}$ (collapsing $\text{PH} = \Sigma_3^p$ by Yap's Theorem).

<details>
<summary>Complete Solution & Proof</summary>

1. **$k$-Path Is Trivially OR-Compositional**:
   Given $t$ instances $(G_1, k), (G_2, k), \dots, (G_t, k)$ of $k$-Path with the same parameter $k$, simply define $G^* = G_1 \sqcup G_2 \sqcup \dots \sqcup G_t$ as the **disjoint union** of the $t$ graphs, and set $k^* = k$.
   Because any simple path on $k$ vertices is connected, a $k$-path in $G^*$ must lie entirely inside one connected component $G_i$. Therefore, $(G^*, k) \in k\text{-Path} \iff \exists i \in \{1, \dots, t\}$ such that $(G_i, k) \in k\text{-Path}$, with $k^* = k \le k^1$.

2. **Reduction to Polynomial Distillation and Collapse of $\text{PH}$**:
   Consider the classical $\text{NP}$-complete Hamiltonian Path problem (which is $k$-Path with $k = |V(G)|$). For any fixed input length $n$, every instance $x_i$ of Hamiltonian Path has parameter $k \le n$.
   Suppose $k$-Path admitted a polynomial kernel reducing any instance $(G, k)$ to an equivalent instance $(G', k')$ of bit-length $|G'| \le k^c \le n^c$.
   Then, given $t = n^{c+1}$ instances $x_1, \dots, x_t$ of Hamiltonian Path (padded to share the exact same $k = n$):
   - First, run the OR-composition algorithm (disjoint union) to obtain $(G^*, n)$ in polynomial time.
   - Second, run the hypothetical polynomial kernelization algorithm on $(G^*, n)$ to obtain an equivalent instance $y = (G', k')$ of bit-length $|y| \le n^c < t$.
   This constitutes an **OR-distillation** compressing $t$ instances of an $\text{NP}$-complete language $L$ into a single string $y$ of length $|y| \le n^c$ strictly smaller than the number of inputs $t = n^{c+1}$!
   By the **Fortnow–Santhanam Theorem (2008)**, a probabilistic / pigeonhole covering argument over all $\overline{L}$-instances of length $n$ constructs a polynomial-size advice string $A_n$ of $\le n^{c+1}$ kernel outputs covering $\overline{L} \cap \{0,1\}^n$, placing $\overline{L} \in \text{NP/poly} \implies \text{NP} \subseteq \text{coNP/poly} \implies \text{PH} = \Sigma_3^p$ (Yap, 1983). $\blacksquare$

</details>

---

## 13. Companion Python Implementation

See [`treewidth_and_fpt.py`](./algorithm.py) in this directory for runnable, tested implementations of:
1. **Bounded Search Tree for $k$-Vertex Cover** (degree-3 branching $O(1.4656^k (n+m))$ + exact degree-$\le 2$ solver).
2. **Nemhauser–Trotter Half-Integral LP Kernelization** via Hopcroft–Karp bipartite matching & Kőnig's theorem on the double cover $G \times K_2$, producing the $(V_0, V_{1/2}, V_1)$ partition and $\le 2k$ kernel.
3. **Nice Tree Decomposition Builder** (converting a tree decomposition into Leaf, Introduce, Forget, and Join nodes).
4. **Treewidth Dynamic Programming** for **Maximum Weight Independent Set** in $O(2^{tw} \cdot n)$ time.
