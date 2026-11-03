# Matroid Theory and Submodular Optimization

> **Stage 02 — Advanced Algorithm Design & Mathematical Paradigms (`02-advanced-tda/`)**  
> **Bridge from Stage 01**: Generalizing [`01-core-tda/greedy/`](../../01-core-tda/greedy/README.md), [`01-core-tda/approximation-algorithms/`](../../01-core-tda/approximation-algorithms/README.md), and [`01-core-tda/linear-programming/`](../../01-core-tda/linear-programming/README.md).

---

## 1. Classical Paradigm Extended

In undergraduate algorithm design ([`01-core-tda/greedy/`](../../01-core-tda/greedy/README.md)), the **Greedy Paradigm** is typically introduced through a collection of isolated case studies: Kruskal's algorithm for Minimum Spanning Trees, Huffman coding, interval scheduling, and fractional knapsack. For each problem, correctness is established via an ad-hoc *exchange argument* or a *greedy stays ahead* induction, leaving a fundamental structural question unanswered:

> *What is the exact mathematical boundary separating combinatorial structures where a myopic local choice is globally optimal from those where it fails?*

Simultaneously, in [`01-core-tda/approximation-algorithms/`](../../01-core-tda/approximation-algorithms/README.md), the greedy heuristic for **Maximum $k$-Coverage** (selecting $k$ subsets to maximize the cardinality of their union) achieves a $(1 - 1/e)$-approximation ratio. Matroid theory and submodular optimization unify both phenomena under a single polyhedral and discrete-convex framework:
1. **Matroids** (Whitney, 1935; Rado, 1957; Edmonds, 1970) characterize the exact family of downward-closed constraint systems $(E, \mathcal{I})$ over which the greedy algorithm maximizes *every* non-negative linear (modular) objective $w(S) = \sum_{e \in S} w_e$.
2. **Submodular Set Functions** generalize linear objectives to discrete functions exhibiting *diminishing marginal returns*—the discrete analogue of concavity and convexity (Lovász, 1983)—enabling provable $(1 - 1/e)$-approximations via discrete greedy algorithms (Nemhauser, Wolsey & Fisher, 1978) and continuous relaxations via the **Multilinear Extension** (Calinescu, Chekuri, Pál & Vondrák, 2011).

---

## 2. Why the Classical Approach Is Insufficient

### 2.1 Breakdown of Ad-Hoc Greedy Exchange Arguments
Consider two seemingly similar graph optimization problems on a weighted graph $G = (V, E, w)$ with $w: E \to \mathbb{R}_{\ge 0}$:
- **Maximum Weight Forest**: Find an acyclic subset of edges $F \subseteq E$ maximizing $w(F)$. Sorting edges in non-increasing order of weight and greedily adding any edge that does not create a cycle finds the exact global optimum.
- **Maximum Weight Matching**: Find a subset of vertex-disjoint edges $M \subseteq E$ maximizing $w(M)$. Consider the 4-vertex path $P_4 = (v_1, v_2, v_3, v_4)$ with edge weights $w(v_1, v_2) = 10$, $w(v_2, v_3) = 12$, and $w(v_3, v_4) = 10$. The greedy algorithm selects $(v_2, v_3)$ of weight $12$, blocking both $(v_1, v_2)$ and $(v_3, v_4)$, whereas the optimal matching $\{(v_1, v_2), (v_3, v_4)\}$ has weight $20$.

Why does the greedy algorithm succeed on forests for *all* weight vectors $w \ge 0$, yet fail on matchings? Because the acyclic edge sets form a single **graphic matroid** $\mathcal{M}(G)$, whereas matchings in a bipartite graph are the common independent sets of the **intersection of two partition matroids** $\mathcal{M}_1 \cap \mathcal{M}_2$. A single greedy choice can violate exchangeability across two simultaneous matroid constraints, reducing the worst-case greedy guarantee from $1$ to $1/2$.

### 2.2 Breakdown of Simple Greedy on Submodular Objectives Under Matroid Constraints
When moving from a linear objective $w(S) = \sum_{e \in S} w_e$ to a monotone submodular objective $f: 2^E \to \mathbb{R}_{\ge 0}$, the discrete greedy algorithm achieves the optimal $(1 - 1/e) \approx 0.6321$ approximation under a uniform cardinality constraint $|S| \le k$ (a uniform matroid $U_{n,k}$). However, under a general matroid constraint $S \in \mathcal{I}$ (such as a partition matroid), the discrete greedy algorithm degrades to a tight **$1/2$-approximation** (Fisher, Nemhauser & Wolsey, 1978). Overcoming this $1/2$ barrier requires lifting the discrete set function $f$ into the continuous unit cube $[0,1]^E$ via the **Multilinear Extension** $F(x)$, running Vondrák's **Continuous Greedy** differential equation over the matroid polytope $P(\mathcal{M})$, and applying lossless **Pipage Rounding** or **Swap Rounding**.

---

## 3. New Mathematical Concepts Introduced

### 3.1 Independence Systems and Matroids

**Definition 3.1 (Independence System and Matroid).** A finite **independence system** is a pair $\mathcal{M} = (E, \mathcal{I})$, where $E$ is a finite ground set of size $n = |E|$ and $\mathcal{I} \subseteq 2^E$ is a family of subsets (called *independent sets*) satisfying:
- **(I1) Non-emptiness**: $\emptyset \in \mathcal{I}$.
- **(I2) Hereditary Property (Downward Closure)**: If $B \in \mathcal{I}$ and $A \subseteq B$, then $A \in \mathcal{I}$.

An independence system $\mathcal{M} = (E, \mathcal{I})$ is a **matroid** if it additionally satisfies:
- **(I3) Augmentation (Exchange) Axiom**: For all $A, B \in \mathcal{I}$ with $|A| < |B|$, there exists an element $e \in B \setminus A$ such that $A \cup \{e\} \in \mathcal{I}$.

**Canonical Classes of Matroids**:
1. **Uniform Matroid $U_{n,k}$**: $\mathcal{I} = \{S \subseteq E : |S| \le k\}$.
2. **Partition Matroid**: Given a partition $E = E_1 \sqcup \dots \sqcup E_\ell$ and capacities $d_1, \dots, d_\ell \in \mathbb{Z}_{\ge 0}$, $\mathcal{I} = \{S \subseteq E : |S \cap E_i| \le d_i \text{ for all } i\}$.
3. **Graphic Matroid $\mathcal{M}(G)$**: Given an undirected graph $G = (V, E)$, $\mathcal{I} = \{F \subseteq E : (V, F) \text{ is acyclic (a forest)}\}$.
4. **Linear (Matric) Matroid**: Given a matrix $A \in \mathbb{F}^{m \times n}$ over a field $\mathbb{F}$ with column index set $E = \{1, \dots, n\}$, $\mathcal{I} = \{S \subseteq E : \text{columns } \{A_{\cdot, j}\}_{j \in S} \text{ are linearly independent over } \mathbb{F}\}$.

**Definition 3.2 (Bases, Circuits, and Rank Function).** Let $\mathcal{M} = (E, \mathcal{I})$ be a matroid:
- A **base** is an inclusion-wise maximal independent set. By (I3), all bases of $\mathcal{M}$ have the exact same cardinality $r(\mathcal{M})$.
- A **circuit** is an inclusion-wise minimal dependent set ($C \notin \mathcal{I}$, but $C \setminus \{e\} \in \mathcal{I}$ for all $e \in C$).
- The **rank function** $r: 2^E \to \mathbb{Z}_{\ge 0}$ is defined by $r(S) = \max\{|I| : I \subseteq S, I \in \mathcal{I}\}$. By (I3), every maximal independent subset of $S$ has cardinality exactly $r(S)$.

**Proposition 3.3 (Rank Axioms).** The rank function $r: 2^E \to \mathbb{Z}_{\ge 0}$ of a matroid satisfies for all $X, Y \subseteq E$:
1. **Normalization and Boundedness**: $0 \le r(X) \le |X|$ and $r(\emptyset) = 0$.
2. **Monotonicity**: If $X \subseteq Y$, then $r(X) \le r(Y)$.
3. **Submodularity**: $r(X) + r(Y) \ge r(X \cup Y) + r(X \cap Y)$.

### 3.2 Submodular Set Functions

**Definition 3.4 (Submodular Function).** A set function $f: 2^E \to \mathbb{R}$ is **submodular** if for all subsets $X, Y \subseteq E$:
$$f(X) + f(Y) \ge f(X \cup Y) + f(X \cap Y)$$
For any $S \subseteq E$ and $e \in E$, define the **marginal gain** (discrete derivative) of $e$ with respect to $S$ as:
$$\Delta_f(e \mid S) \triangleq f(S \cup \{e\}) - f(S)$$
A set function $f$ is **monotone** if $f(A) \le f(B)$ for all $A \subseteq B$ (equivalently, $\Delta_f(e \mid S) \ge 0$ for all $S \subseteq E, e \in E$), and **normalized** if $f(\emptyset) = 0$.

**Theorem 3.5 (Equivalence of Submodularity and Diminishing Returns).** *A set function $f: 2^E \to \mathbb{R}$ satisfies $f(X) + f(Y) \ge f(X \cup Y) + f(X \cap Y)$ for all $X, Y \subseteq E$ if and only if it satisfies the **diminishing marginal returns** property:*
$$\forall A \subseteq B \subseteq E, \; \forall e \in E \setminus B: \quad \Delta_f(e \mid A) \ge \Delta_f(e \mid B)$$

*Proof.*
- **($\implies$) Submodularity implies Diminishing Returns**: Suppose $A \subseteq B \subseteq E$ and $e \notin B$. Set $X = A \cup \{e\}$ and $Y = B$. Then $X \cup Y = B \cup \{e\}$ and $X \cap Y = A$. Applying the submodular inequality yields $f(A \cup \{e\}) + f(B) \ge f(B \cup \{e\}) + f(A)$, which rearranges to $f(A \cup \{e\}) - f(A) \ge f(B \cup \{e\}) - f(B)$, i.e., $\Delta_f(e \mid A) \ge \Delta_f(e \mid B)$.
- **($\impliedby$) Diminishing Returns implies Submodularity**: Let $X, Y \subseteq E$ be arbitrary, and enumerate $X \setminus Y = \{e_1, e_2, \dots, e_m\}$. Define $A_0 = X \cap Y$ and $A_i = (X \cap Y) \cup \{e_1, \dots, e_i\}$ for $1 \le i \le m$, so $A_m = X$. Similarly, define $B_0 = Y$ and $B_i = Y \cup \{e_1, \dots, e_i\}$, so $B_m = X \cup Y$. Since $A_{i-1} \subseteq B_{i-1}$ and $e_i \notin B_{i-1}$, diminishing returns yields $\Delta_f(e_i \mid A_{i-1}) \ge \Delta_f(e_i \mid B_{i-1})$ for each $i = 1, \dots, m$. Summing over $i = 1, \dots, m$ produces a telescoping sum on both sides:
  $$f(X) - f(X \cap Y) = \sum_{i=1}^m \Delta_f(e_i \mid A_{i-1}) \ge \sum_{i=1}^m \Delta_f(e_i \mid B_{i-1}) = f(X \cup Y) - f(Y)$$
  Rearranging yields $f(X) + f(Y) \ge f(X \cup Y) + f(X \cap Y)$. $\blacksquare$

### 3.3 Matroid Polytopes and the Multilinear Extension

**Definition 3.6 (Matroid Independence Polytope — Edmonds, 1970).** Given a matroid $\mathcal{M} = (E, \mathcal{I})$ with rank function $r$, the convex hull of indicator vectors $\{\mathbf{1}_I : I \in \mathcal{I}\}$ equals the polyhedron:
$$P(\mathcal{M}) = \text{conv}\{\mathbf{1}_I : I \in \mathcal{I}\} = \left\{ x \in \mathbb{R}_{\ge 0}^E : \sum_{e \in S} x_e \le r(S) \quad \forall S \subseteq E \right\}$$

**Definition 3.7 (Multilinear Extension — Calinescu, Chekuri, Pál & Vondrák, 2011).** For a set function $f: 2^E \to \mathbb{R}_{\ge 0}$, its **multilinear extension** $F: [0,1]^E \to \mathbb{R}_{\ge 0}$ maps each fractional vector $x \in [0,1]^E$ to the expected value of $f(R_x)$, where $R_x \subseteq E$ includes each element $e \in E$ independently with probability $x_e$:
$$F(x) = \mathbb{E}_{R \sim x}[f(R)] = \sum_{S \subseteq E} f(S) \prod_{e \in S} x_e \prod_{e \notin S} (1 - x_e)$$

By multilinearity, for every $e \in E$ and $i \ne j \in E$:
$$\frac{\partial F}{\partial x_e}(x) = \mathbb{E}_{R \sim x}\big[f(R \cup \{e\}) - f(R \setminus \{e\})\big]$$
$$\frac{\partial^2 F}{\partial x_i \partial x_j}(x) = \mathbb{E}_{R \sim x}\big[f(R \cup \{i,j\}) - f(R \cup \{i\} \setminus \{j\}) - f(R \cup \{j\} \setminus \{i\}) + f(R \setminus \{i,j\})\big]$$
Consequently, **$f$ is monotone iff $\nabla F(x) \ge 0$ everywhere on $[0,1]^E$**, and **$f$ is submodular iff $\frac{\partial^2 F}{\partial x_i \partial x_j}(x) \le 0$ for all $i \ne j$** (implying $F$ is concave along any non-negative direction $d \ge 0$ and convex along any difference direction $\mathbf{1}_i - \mathbf{1}_j$).

---

## 4. What the Advanced Technique Does & Formal Proofs

```mermaid
flowchart TD
    A["Combinatorial Optimization max_{S in I} f(S)"] --> B{"Objective & Constraint Type"}
    B -->|"Linear f(S) = w(S), Matroid I"| C["Rado-Edmonds Greedy Algorithm<br/>Exact Optimum in O(n log n + n T_oracle)"]
    B -->|"Linear f(S) = w(S), Intersection M1 cap M2"| D["Edmonds-Cunningham Augmenting Paths<br/>Exact Optimum in O(r^2 n (T_1 + T_2))"]
    B -->|"Monotone Submodular f, Uniform |S| <= k"| E["Nemhauser-Wolsey Discrete Greedy<br/>Tight (1 - 1/e)-Approximation"]
    B -->|"Monotone Submodular f, General Matroid I"| F["Vondrak Continuous Greedy on F(x) + Pipage Rounding<br/>Tight (1 - 1/e)-Approximation"]
```

### 4.1 The Rado–Edmonds Theorem (Exact Characterization of Matroids via Greedy)

Given an independence system $(E, \mathcal{I})$ and weight vector $w \in \mathbb{R}_{\ge 0}^E$, the **Standard Greedy Algorithm** sorts $E = \{e_1, \dots, e_n\}$ such that $w(e_1) \ge w(e_2) \ge \dots \ge w(e_n)$, initializes $I_0 = \emptyset$, and for $i = 1, \dots, n$ sets $I_i = I_{i-1} \cup \{e_i\}$ if $I_{i-1} \cup \{e_i\} \in \mathcal{I}$ (and $I_i = I_{i-1}$ otherwise).

**Theorem 4.1 (Rado, 1957; Edmonds, 1970).** *Let $(E, \mathcal{I})$ be an independence system (satisfying (I1) and (I2)). The Standard Greedy Algorithm returns a maximum-weight independent set $\max_{I \in \mathcal{I}} \sum_{e \in I} w(e)$ for **every** non-negative weight function $w: E \to \mathbb{R}_{\ge 0}$ if and only if $(E, \mathcal{I})$ is a matroid (satisfies (I3)).*

*Proof.*
- **($\impliedby$) Matroid implies Greedy Optimality**: Suppose $(E, \mathcal{I})$ is a matroid and let $w: E \to \mathbb{R}_{\ge 0}$. Let $G = \{g_1, g_2, \dots, g_k\}$ be the set returned by Greedy, indexed in the order added, so $w(g_1) \ge w(g_2) \ge \dots \ge w(g_k)$. Since $w \ge 0$ and Greedy considers all elements, $G$ is a maximal independent set (a base of $\mathcal{M}$). Let $O = \{o_1, o_2, \dots, o_m\} \in \mathcal{I}$ be an optimal independent set of maximum weight, chosen to maximize $|O|$ (so $O$ is also a base and $m = k$), indexed so that $w(o_1) \ge w(o_2) \ge \dots \ge w(o_k)$.
  We claim that $w(g_j) \ge w(o_j)$ for every $1 \le j \le k$. Suppose for contradiction that there is a smallest index $j$ where $w(g_j) < w(o_j)$. Consider the independent sets $A = \{g_1, \dots, g_{j-1}\}$ of size $j-1$ and $B = \{o_1, \dots, o_j\}$ of size $j$. By the Matroid Exchange Axiom (I3), there exists an element $o_p \in B \setminus A$ ($1 \le p \le j$) such that $A \cup \{o_p\} \in \mathcal{I}$.
  Notice that $w(o_p) \ge w(o_j) > w(g_j)$. Therefore, element $o_p$ was inspected by the Greedy Algorithm strictly before $g_j$ was selected. At the moment $o_p$ was inspected, the current greedy set was some subset $A' \subseteq A$. By the Hereditary Property (I2), since $A \cup \{o_p\} \in \mathcal{I}$ and $A' \cup \{o_p\} \subseteq A \cup \{o_p\}$, we had $A' \cup \{o_p\} \in \mathcal{I}$. Thus Greedy was required to add $o_p$ into $A$, contradicting $o_p \notin A$. Hence $w(g_j) \ge w(o_j)$ for all $j$, so $w(G) = \sum_{j=1}^k w(g_j) \ge \sum_{j=1}^k w(o_j) = w(O)$.

- **($\implies$) Greedy Optimality for all $w \ge 0$ implies Matroid Exchange (I3)**: Suppose $(E, \mathcal{I})$ violates (I3). Then there exist $A, B \in \mathcal{I}$ with $p = |A| < |B| = p + 1$ (by (I2), we may truncate $B$ to size $p+1$) such that for every $e \in B \setminus A$, $A \cup \{e\} \notin \mathcal{I}$.
  Let $s = |A \setminus B|$. Since $|B \setminus A| = |B| - |A \cap B| = p + 1 - (p - s) = s + 1 \ge 1$, choose $\epsilon > 0$ small enough that $(s + 1)(1) > s(1 + \epsilon)$, specifically $0 < \epsilon < \frac{1}{s+1}$ (if $s=0$, any $\epsilon > 0$ works). Define the weight function $w: E \to \mathbb{R}_{\ge 0}$ by:
  $$w(e) = \begin{cases} 1 + \epsilon & \text{if } e \in A \\ 1 & \text{if } e \in B \setminus A \\ 0 & \text{if } e \in E \setminus (A \cup B) \end{cases}$$
  When the Greedy Algorithm runs on $w$, all elements of $A$ have strictly largest weight $1 + \epsilon$. Since $A \in \mathcal{I}$ (and every subset of $A$ is in $\mathcal{I}$ by (I2)), Greedy selects every element of $A$ first. Next, Greedy inspects the elements of $B \setminus A$ (weight $1$). By assumption, for every $e \in B \setminus A$, $A \cup \{e\} \notin \mathcal{I}$, so Greedy rejects every element of $B \setminus A$. Finally, any remaining elements in $E \setminus (A \cup B)$ have weight $0$. Thus the greedy solution $G$ has total weight:
  $$w(G) = w(A) = |A \cap B|(1 + \epsilon) + s(1 + \epsilon)$$
  However, $B \in \mathcal{I}$ is a valid independent set of weight:
  $$w(B) = |A \cap B|(1 + \epsilon) + (s + 1)(1)$$
  Since $\epsilon < \frac{1}{s+1}$, we have $s(1 + \epsilon) = s + s\epsilon < s + \frac{s}{s+1} < s + 1$, which implies $w(G) < w(B)$. Thus Greedy fails to find the maximum-weight independent set for $w$. $\blacksquare$

### 4.2 Matroid Intersection and Edmonds' Min-Max Theorem

Let $\mathcal{M}_1 = (E, \mathcal{I}_1)$ and $\mathcal{M}_2 = (E, \mathcal{I}_2)$ be two matroids on the same ground set $E$ with rank functions $r_1, r_2$. We seek a maximum-cardinality common independent set $I \in \mathcal{I}_1 \cap \mathcal{I}_2$.

**Definition 4.2 (Exchange Bipartite Digraph).** Given $I \in \mathcal{I}_1 \cap \mathcal{I}_2$, construct the directed bipartite **exchange graph** $D_{\mathcal{M}_1, \mathcal{M}_2}(I)$ with vertex bipartition $(I, E \setminus I)$:
- For $y \in I$ and $x \in E \setminus I$, add a directed arc $(y \to x)$ if $I \setminus \{y\} \cup \{x\} \in \mathcal{I}_1$ (i.e., $y$ lies in the unique fundamental circuit $C_1(I, x)$ of $x$ in $\mathcal{M}_1$).
- For $x \in E \setminus I$ and $y \in I$, add a directed arc $(x \to y)$ if $I \setminus \{y\} \cup \{x\} \in \mathcal{I}_2$ (i.e., $y \in C_2(I, x)$).
- Define the source set $X_1 = \{x \in E \setminus I : I \cup \{x\} \in \mathcal{I}_1\}$ and sink set $X_2 = \{x \in E \setminus I : I \cup \{x\} \in \mathcal{I}_2\}$.

**Theorem 4.3 (Augmenting Path & Min-Max Theorem — Edmonds, 1970).**
1. *If there exists a directed path in $D_{\mathcal{M}_1, \mathcal{M}_2}(I)$ from $X_1$ to $X_2$, then for a **shortest** (minimum-edge) directed $X_1$-$X_2$ path $P = (x_0, y_1, x_1, \dots, y_k, x_k)$, the symmetric difference $I' = I \triangle V(P)$ satisfies $I' \in \mathcal{I}_1 \cap \mathcal{I}_2$ and $|I'| = |I| + 1$.*
2. *If no directed path from $X_1$ to $X_2$ exists in $D_{\mathcal{M}_1, \mathcal{M}_2}(I)$, let $U \subseteq E$ be the set of vertices that can reach $X_2$ in $D_{\mathcal{M}_1, \mathcal{M}_2}(I)$. Then $|I| = r_1(U) + r_2(E \setminus U)$, establishing strong duality:*
$$\max_{I \in \mathcal{I}_1 \cap \mathcal{I}_2} |I| = \min_{U \subseteq E} \big( r_1(U) + r_2(E \setminus U) \big)$$

*Proof of Weak and Strong Duality (Part 2).*
- **Weak Duality**: For any $I \in \mathcal{I}_1 \cap \mathcal{I}_2$ and any $U \subseteq E$, $I \cap U \in \mathcal{I}_1$ implies $|I \cap U| \le r_1(U)$, and $I \setminus U \in \mathcal{I}_2$ implies $|I \setminus U| \le r_2(E \setminus U)$. Adding these gives $|I| = |I \cap U| + |I \setminus U| \le r_1(U) + r_2(E \setminus U)$.
- **Strong Duality at Termination**: Suppose $X_1$ cannot reach $X_2$, and let $U$ be the set of vertices that can reach $X_2$. Thus $X_2 \subseteq U$ and $X_1 \cap U = \emptyset$, and no arc enters $U$ from $E \setminus U$.
  - First, claim $r_1(U) = |I \cap U|$. Suppose $r_1(U) > |I \cap U|$. Since $I \cap U \in \mathcal{I}_1$, by the matroid augmentation axiom in $\mathcal{M}_1$, there is some $x \in U \setminus I$ such that $(I \cap U) \cup \{x\} \in \mathcal{I}_1$. Since $x \in U$ and $X_1 \cap U = \emptyset$, we know $x \notin X_1$, so $I \cup \{x\} \notin \mathcal{I}_1$. Hence the fundamental circuit $C_1(I, x)$ is well-defined. Because $(I \cap U) \cup \{x\} \in \mathcal{I}_1$, the circuit $C_1(I, x)$ cannot be contained inside $(I \cap U) \cup \{x\}$, so there exists $y \in C_1(I, x) \cap (I \setminus U)$. By definition of $D_{\mathcal{M}_1, \mathcal{M}_2}(I)$, this yields a directed arc $(y \to x)$ from $y \notin U$ to $x \in U$, contradicting that $U$ has no incoming arcs from $E \setminus U$! Thus $r_1(U) = |I \cap U|$.
  - Second, claim $r_2(E \setminus U) = |I \setminus U|$. Suppose $r_2(E \setminus U) > |I \setminus U|$. Then there is some $x \in (E \setminus U) \setminus I$ such that $(I \setminus U) \cup \{x\} \in \mathcal{I}_2$. Since $X_2 \subseteq U$, $x \notin X_2$, so $I \cup \{x\} \notin \mathcal{I}_2$. Because $(I \setminus U) \cup \{x\} \in \mathcal{I}_2$, the fundamental circuit $C_2(I, x)$ must contain some $y \in I \cap U$. This creates a directed arc $(x \to y)$ from $x \notin U$ to $y \in U$, again contradicting that $U$ has no incoming arcs! Thus $r_2(E \setminus U) = |I \setminus U|$, and $|I| = |I \cap U| + |I \setminus U| = r_1(U) + r_2(E \setminus U)$. $\blacksquare$

### 4.3 Nemhauser–Wolsey $(1 - 1/e)$ Submodular Maximization & Tightness

Consider maximizing a normalized, monotone, submodular function $f: 2^E \to \mathbb{R}_{\ge 0}$ subject to $|S| \le k$. The **Nemhauser–Wolsey Greedy Algorithm** starts with $S_0 = \emptyset$ and for $i = 1, \dots, k$ selects:
$$e_i \in \arg\max_{e \in E \setminus S_{i-1}} \Delta_f(e \mid S_{i-1}), \qquad S_i = S_{i-1} \cup \{e_i\}$$

**Theorem 4.4 (Nemhauser, Wolsey & Fisher, 1978).** *For any normalized, monotone, submodular function $f: 2^E \to \mathbb{R}_{\ge 0}$, the set $S_k$ returned by the Greedy Algorithm satisfies:*
$$f(S_k) \ge \left(1 - \left(1 - \frac{1}{k}\right)^k\right) f(S^*) \ge \left(1 - \frac{1}{e}\right) f(S^*)$$
*where $S^* \in \arg\max_{|S| \le k} f(S)$.*

*Proof.* For each step $i \in \{1, \dots, k\}$, let $S^* \setminus S_{i-1} = \{o_1, \dots, o_m\}$ where $m \le k$. By monotonicity and telescoping submodularity (diminishing returns):
$$f(S^*) - f(S_{i-1}) \le f(S^* \cup S_{i-1}) - f(S_{i-1}) = \sum_{j=1}^m \Delta_f\big(o_j \mid S_{i-1} \cup \{o_1, \dots, o_{j-1}\}\big) \le \sum_{j=1}^m \Delta_f(o_j \mid S_{i-1})$$
Since $e_i$ maximizes $\Delta_f(e \mid S_{i-1})$ over all $e \in E \setminus S_{i-1}$, each term in the sum is bounded by $\Delta_f(e_i \mid S_{i-1}) = f(S_i) - f(S_{i-1})$. Since $m \le k$:
$$f(S^*) - f(S_{i-1}) \le k \big(f(S_i) - f(S_{i-1})\big)$$
Rearranging this recurrence for the optimality gap $\delta_i \triangleq f(S^*) - f(S_i)$ gives:
$$\delta_i \le \left(1 - \frac{1}{k}\right) \delta_{i-1}$$
Unrolling from $i = k$ down to $i = 0$ (where $\delta_0 = f(S^*) - f(\emptyset) = f(S^*)$) yields:
$$f(S^*) - f(S_k) = \delta_k \le \left(1 - \frac{1}{k}\right)^k f(S^*) \le \frac{1}{e} f(S^*)$$
since $1 - x \le e^{-x}$ for all $x \in \mathbb{R}$. Rearranging gives $f(S_k) \ge \big(1 - (1 - 1/k)^k\big) f(S^*) \ge (1 - 1/e) f(S^*)$. $\blacksquare$

#### Exact Coverage Tightness Construction (Nemhauser & Wolsey, 1978; Feige, 1998)
To verify that the bound $1 - (1 - 1/k)^k$ is **exact** for every $k \ge 1$, we construct an explicit weighted coverage instance (a monotone submodular function) rather than any flawed additive/capped formula:
- Let the ground universe $U$ have total weight $1$, partitioned into $k$ disjoint blocks $A_1, A_2, \dots, A_k$, each of weight $w(A_j) = \frac{1}{k}$. Clearly, the collection $S^* = \{A_1, \dots, A_k\}$ covers all of $U$, achieving $f(S^*) = 1$.
- Introduce $k$ "decoy" sets $B_1, B_2, \dots, B_k$ that slice orthogonally across $A_1, \dots, A_k$:
  - $B_1$ covers exactly a $\frac{1}{k}$ fraction of each $A_j$. Its total weight is $f(\{B_1\}) = k \cdot \frac{1}{k^2} = \frac{1}{k}$.
  - Inductively, for each $i = 2, \dots, k$, after $B_1, \dots, B_{i-1}$ have been chosen, the uncovered portion of each block $A_j$ has weight $\frac{1}{k}\big(1 - \frac{1}{k}\big)^{i-1}$. Define $B_i$ to cover a $\frac{1}{k}$ fraction of the remaining uncovered part of each $A_j$ (plus an optional subset of the already-covered region).
- Let us trace the Greedy Algorithm at step $i \in \{1, \dots, k\}$ assuming $S_{i-1} = \{B_1, \dots, B_{i-1}\}$:
  - The marginal gain of selecting any optimal block $A_j$ is the uncovered weight of $A_j$:
    $$\Delta_f(A_j \mid S_{i-1}) = \frac{1}{k}\left(1 - \frac{1}{k}\right)^{i-1}$$
  - The marginal gain of selecting the $i$-th decoy set $B_i$ is $k$ times a $\frac{1}{k}$ fraction of each $A_j$'s uncovered weight:
    $$\Delta_f(B_i \mid S_{i-1}) = k \cdot \frac{1}{k} \cdot \left[\frac{1}{k}\left(1 - \frac{1}{k}\right)^{i-1}\right] = \frac{1}{k}\left(1 - \frac{1}{k}\right)^{i-1}$$
- Thus at every step $i = 1, \dots, k$, $B_i$ ties with every $A_j$ for the maximum marginal gain (or strictly beats $A_j$ if $w(B_i)$ is perturbed by $+\epsilon$). Greedy selects $S_k = \{B_1, \dots, B_k\}$, achieving total coverage:
  $$f(S_k) = \sum_{i=1}^k \frac{1}{k}\left(1 - \frac{1}{k}\right)^{i-1} = 1 - \left(1 - \frac{1}{k}\right)^k \xrightarrow{k \to \infty} 1 - \frac{1}{e}$$
  while $f(S^*) = f(\{A_1, \dots, A_k\}) = 1$.

### 4.4 Vondrák's Continuous Greedy and Pipage/Swap Rounding

To maximize a monotone submodular function $f$ subject to an arbitrary matroid constraint $S \in \mathcal{I}$:
1. **Continuous Greedy Phase (Vondrák, STOC 2008)**: Start at $x(0) = \mathbf{0} \in P(\mathcal{M})$. For time $t \in [0, 1]$, compute the direction $v^*(x(t)) \in \arg\max_{v \in P(\mathcal{M})} \langle v, \nabla F(x(t)) \rangle$ (which is solved by the Rado–Edmonds Matroid Greedy Algorithm with weights $w_e = \frac{\partial F}{\partial x_e}(x(t))$!) and evolve:
   $$\frac{dx}{dt} = v^*(x(t))$$
   Since $x(1) = \int_0^1 v^*(x(t))\,dt$ is a convex combination of points in $P(\mathcal{M})$, we have $x(1) \in P(\mathcal{M})$. Furthermore, for every $t \in [0,1]$, $\mathbf{1}_{S^*} \in P(\mathcal{M})$ implies:
   $$\frac{d}{dt} F(x(t)) = \langle \nabla F(x(t)), v^*(x(t)) \rangle \ge \langle \nabla F(x(t)), \mathbf{1}_{S^*} \rangle \ge F(x(t) \vee \mathbf{1}_{S^*}) - F(x(t)) \ge f(S^*) - F(x(t))$$
   Solving the differential inequality $\frac{d}{dt}[f(S^*) - F(x(t))] \le -[f(S^*) - F(x(t))]$ with $F(x(0)) = 0$ gives $F(x(1)) \ge (1 - 1/e) f(S^*)$.
2. **Pipage / Swap Rounding Phase (Ageev & Sviridenko, 2004; Calinescu et al., 2011)**: Given $x \in P(\mathcal{M})$, if $x$ is fractional, there exist two fractional coordinates $i \ne j$ belonging to the same minimal tight set $T$ ($x(T) = r(T)$) such that $x(\epsilon) = x + \epsilon(\mathbf{1}_i - \mathbf{1}_j)$ stays inside $P(\mathcal{M})$ for $\epsilon \in [-\delta_-, \delta_+]$. Because $\frac{\partial^2 F}{\partial x_i \partial x_j} \le 0$, the univariate function $g(\epsilon) = F(x + \epsilon(\mathbf{1}_i - \mathbf{1}_j))$ is **convex** in $\epsilon$! Therefore, $\max(g(-\delta_-), g(+\delta_+)) \ge g(0) = F(x)$, moving $x$ to an extreme point $\mathbf{1}_S$ ($S \in \mathcal{I}$) with strictly fewer fractional coordinates without decreasing $F$, yielding $f(S) = F(\mathbf{1}_S) \ge F(x(1)) \ge (1 - 1/e) f(S^*)$.

### 4.5 Concrete Worked Example: Greedy vs. Continuous Greedy on a Partition Matroid

Consider a partition matroid on $E = \{a_1, a_2, b_1, b_2\}$ with two parts $P_1 = \{a_1, a_2\}$ ($d_1 = 1$) and $P_2 = \{b_1, b_2\}$ ($d_2 = 1$). Let $U = \{u_1, u_2, u_3\}$ have weights $w(u_1) = 1, w(u_2) = 1, w(u_3) = \epsilon$, and define sets:
- $a_1 = \{u_1, u_3\}$ (weight $1 + \epsilon$), $a_2 = \{u_2\}$ (weight $1$).
- $b_1 = \{u_1\}$ (weight $1$), $b_2 = \emptyset$ (weight $0$).

1. **Discrete Greedy Failure ($1/2 + \epsilon$)**: At step 1, $a_1$ has the largest marginal gain $1 + \epsilon$, so Greedy picks $a_1 \in P_1$. Now part $P_1$ is full ($a_2$ is blocked!). At step 2, from $P_2$, $b_1 = \{u_1\}$ is already covered by $a_1$ ($\Delta_f(b_1 \mid \{a_1\}) = 0$) and $b_2 = \emptyset$ has gain $0$. Thus Discrete Greedy gets value $1 + \epsilon$, whereas the optimal independent set $S^* = \{a_2, b_1\}$ covers $\{u_1, u_2\}$ with value $2$. Ratio $\to 1/2$.
2. **Continuous Greedy Recovery**: At $t = 0$, Continuous Greedy takes an infinitesimal step $dt$ toward $\{a_1, b_1\}$. As $x_{b_1}$ increases, $u_1$ becomes increasingly covered, causing the partial derivative $\frac{\partial F}{\partial x_{a_1}} = (1 - x_{b_1}) + \epsilon$ to drop below $\frac{\partial F}{\partial x_{a_2}} = 1$ at $t = \epsilon$! For all $t \in (\epsilon, 1]$, Continuous Greedy shifts weight in $P_1$ onto $a_2$ instead of $a_1$, ending at $x(1) \approx (0, 1, 1, 0) = \mathbf{1}_{\{a_2, b_1\}}$ and recovering the $(1 - 1/e)$ guarantee.

---

## 5. Assumptions Required

1. **Oracle Model**:
   - **Independence Oracle**: Given $S \subseteq E$, decides whether $S \in \mathcal{I}$ in time $T_{\text{ind}}$.
   - **Value Oracle**: Given $S \subseteq E$, returns $f(S)$ in time $T_{\text{val}}$.
2. **Monotonicity & Non-Negativity**: The $(1 - 1/e)$ approximation requires $f(\emptyset) = 0$, $f(S) \ge 0$, and $f(A) \le f(B)$ for $A \subseteq B$.
   - If $f$ is non-negative submodular but **non-monotone** (e.g., Directed Max-Cut), standard greedy fails completely; specialized algorithms such as Buchbinder, Feldman, Naor & Schwartz (FOCS 2012) Double Greedy ($1/2$ unconstrained) or Measured Continuous Greedy ($1/e \approx 0.3678$ under matroid constraints) are required.
   - If $f(S)$ can be negative, no multiplicative approximation is possible in polynomial time.

---

## 6. Complexity Guarantees

| Problem / Algorithm | Objective & Constraint | Approximation / Exactness | Time / Oracle Complexity | Space Complexity |
| :--- | :--- | :--- | :--- | :--- |
| **Rado–Edmonds Greedy** | Modular $\max_{S \in \mathcal{I}} w(S)$ | **Exact ($1$)** | $O(n \log n + n \cdot T_{\text{ind}})$ | $O(n)$ |
| **Matroid Intersection** (Edmonds 1970; Cunningham 1986) | Cardinality $\max |I|$, $I \in \mathcal{I}_1 \cap \mathcal{I}_2$ | **Exact ($1$)** | $O(r^{1.5} n \cdot T_{\text{ind}})$ (Cunningham)<br>$\tilde{O}(n r \cdot T_{\text{ind}})$ (Blikstad 2021) | $O(n + r^2)$ |
| **Nemhauser–Wolsey Greedy** | Monotone Submodular, $\|S\| \le k$ | **$1 - 1/e \approx 0.6321$** (Tight) | $O(n k \cdot T_{\text{val}})$ | $O(n)$ |
| **Stochastic Greedy** (Mirzasoleiman et al. 2015) | Monotone Submodular, $\|S\| \le k$ | **$1 - 1/e - \epsilon$** (in expectation) | $O\big(n \log(1/\epsilon) \cdot T_{\text{val}}\big)$ | $O(n)$ |
| **Discrete Greedy on Matroid** (Fisher et al. 1978) | Monotone Submodular, $S \in \mathcal{I}$ | **$1/2 = 0.5$** (Tight) | $O(n^2 (T_{\text{val}} + T_{\text{ind}}))$ | $O(n)$ |
| **Continuous Greedy + Pipage/Swap Rounding** (Calinescu et al. 2011) | Monotone Submodular, $S \in \mathcal{I}$ | **$1 - 1/e - o(1)$** (Tight) | $\tilde{O}(n^8)$ classic; $\tilde{O}(n r \epsilon^{-3})$ accelerated (Badanidiyuru & Vondrák 2014) | $O(n)$ |

---

## 7. Limitations

1. **Intersection of $p \ge 3$ Matroids Is NP-Hard**: While $2$-Matroid Intersection is solvable in polynomial time, deciding whether there is a common base in $\mathcal{I}_1 \cap \mathcal{I}_2 \cap \mathcal{I}_3$ encodes the **Directed Hamiltonian Path** problem: on a digraph $G = (V, A)$ with specified start $s$ and end $t$, a subset $S \subseteq A$ of $n-1$ arcs is a Hamiltonian $s$-$t$ dipath iff (1) the underlying undirected edges form a spanning tree ($\mathcal{M}_1$, graphic matroid), (2) every vertex $v \ne t$ has out-degree $\le 1$ and $t$ has out-degree $0$ ($\mathcal{M}_2$, partition matroid), and (3) every vertex $v \ne s$ has in-degree $\le 1$ and $s$ has in-degree $0$ ($\mathcal{M}_3$, partition matroid).
2. **Computational Overhead of Multilinear Extension Sampling**: Because exact evaluation of $F(x)$ sums over $2^n$ subsets, Continuous Greedy must estimate $\nabla F(x)$ via Monte-Carlo sampling of $\Theta(\frac{n^2}{\epsilon^2} \log n)$ independent indicator vectors, which is prohibitively slow for massive $n$ unless $f$ has an explicit closed-form multilinear extension (such as Coverage or Facility Location).
3. **Failure of Submodular Minimization Dualities for Maximization**: While **Submodular Function Minimization (SFM)** is solvable *exactly* in strongly polynomial time via the **Lovász Extension** $f^L(x)$ (which is convex!), **Submodular Maximization** corresponds to maximizing a convex function or concave-along-positive-directions function, which is NP-hard even for simple coverage or cut functions.

---

## 8. Known Lower Bounds

1. **Unconditional Value-Oracle Lower Bound (Nemhauser & Wolsey, 1978)**: In the value-oracle model, any deterministic or randomized algorithm achieving an approximation ratio of $1 - 1/e + \epsilon$ for monotone submodular maximization under a cardinality constraint $|S| \le k$ requires **exponentially many ($e^{\Omega(\epsilon^2 n)}$) value queries**, even without complexity assumptions ($\text{P} = \text{NP}$).
2. **Conditional NP-Hardness Lower Bound (Feige, *J. ACM* 1998)**: Even when the submodular function is given explicitly as an unweighted **Maximum $k$-Coverage** instance (where value queries take $O(1)$ time), achieving a $(1 - 1/e + \epsilon)$-approximation for any constant $\epsilon > 0$ is **NP-hard**, proved via multi-prover interactive proofs and Raz's Parallel Repetition Theorem.
3. **Symmetry Gap for Non-Monotone Submodular Maximization (Vondrák, *SIAM J. Comput.* 2013; Qi, *STOC* 2022)**: Using Vondrák's symmetry gap method, unconstrained non-monotone submodular maximization requires exponentially many oracle queries to beat $1/2$ (matching Buchbinder et al.'s $1/2$-approximation), and recently **Qi (STOC 2022)** broke the $0.478$ barrier for **monotone submodular maximization subject to a matroid constraint in the random-order streaming model** or under non-monotone constraints (Gharan & Vondrák, 2011; Buchbinder & Feldman, 2024).

---

## 9. Connections with Other Techniques

- **Linear Programming & Polyhedral Combinatorics ([`02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies/`](../cutting-planes-and-lift-and-project-hierarchies/README.md))**: Edmonds (1970) proved that the linear system $\{x \ge 0 : x(S) \le r(S) \ \forall S \subseteq E\}$ is **Totally Dual Integral (TDI)**, and the intersection of two matroid polytopes $P(\mathcal{M}_1) \cap P(\mathcal{M}_2)$ remains integral!
- **Network Flows ([`01-core-tda/network-flows/`](../../01-core-tda/network-flows/README.md) & [`02-advanced-tda/dynamic-and-nearly-linear-flows/`](../dynamic-and-nearly-linear-flows/README.md))**: Bipartite matching is the special case of Matroid Intersection where both $\mathcal{M}_1$ and $\mathcal{M}_2$ are partition matroids; Hopcroft–Karp augmenting paths are a special case of Cunningham's blocking-flow matroid intersection algorithm.
- **Parameterized Algorithms ([`02-advanced-tda/parameterized-algorithms-and-treewidth/`](../parameterized-algorithms-and-treewidth/README.md))**: Marx (2009) and Fomin, Lokshtanov, Panolan & Saurabh (*J. ACM* 2016) introduced **representative sets in linear matroids** to obtain deterministic $2^{O(k)} n^{O(1)}$ FPT algorithms for $k$-Path and Matroid Parity.
- **Streaming Algorithms ([`02-advanced-tda/streaming-algorithms-and-linear-sketches/`](../streaming-algorithms-and-linear-sketches/README.md))**: Preemption and sieve-streaming algorithms (Badanidiyuru et al., KDD 2014; Feldman, Karbasi & Kazemi, NeurIPS 2018) adapt threshold greedy to single-pass streams.

---

## 10. Current Active Research Directions

1. **Nearly-Linear Time Matroid Intersection (Chakrabarty, Lee, Sidford, Singla & Wong, *FOCS* 2019; Blikstad, *ICALP* 2021; Blikstad, van den Brand, Mukhopadhyay & Nanongkai, *STOC* 2022)**: Breaking the classic 1986 Cunningham $O(n r^{1.5})$ bound, modern algorithms achieve $\tilde{O}(n r^{3/4})$ and $\tilde{O}(n \sqrt{r})$ independence-oracle queries and nearly-linear rank-oracle complexity via binary-search tree augmentations.
2. **Tight Approximations for Constrained Non-Monotone Submodular Maximization (Buchbinder & Feldman, *FOCS* 2024)**: Resolving a 15-year open question on the exact approximability of non-monotone submodular maximization subject to a matroid constraint beyond the $0.385$ / $0.401$ bounds.
3. **Submodular Function Minimization in Nearly-Quadratic Time (Lee, Sidford & Wong, *FOCS* 2015; Axelrod, Liu & Sidford, *SODA* 2020; Jiang, *SODA* 2021)**: Reducing the oracle query complexity of exact SFM to $O(n^2 \log n)$ and strongly polynomial $O(n^3)$ via cutting-plane methods on the Lovász extension.

---

## 11. Explicit Mastery Checklist

Before moving to the next module, verify that you can do the following from memory without consulting notes:

- [ ] State the three independence axioms (I1)–(I3) and rank axioms (R1)–(R3) of a matroid and prove their equivalence.
- [ ] Prove **both directions** of the **Rado–Edmonds Theorem** (why Matroid Exchange implies greedy optimality via the first divergence index $j$, and why failure of (I3) allows constructing weights $\{1+\epsilon, 1, 0\}$ that fool Greedy).
- [ ] Construct the directed exchange graph $D_{\mathcal{M}_1, \mathcal{M}_2}(I)$ and prove Edmonds' **Matroid Intersection Min-Max Theorem** $\max |I| = \min_U (r_1(U) + r_2(E \setminus U))$.
- [ ] Prove the equivalence between $f(X) + f(Y) \ge f(X \cup Y) + f(X \cap Y)$ and diminishing marginal returns $\Delta_f(e \mid A) \ge \Delta_f(e \mid B)$.
- [ ] Prove the **Nemhauser–Wolsey $(1 - 1/e)$ theorem** via the recurrence $\delta_i \le (1 - 1/k)\delta_{i-1}$ and construct the **exact orthogonal coverage instance** achieving $1 - (1 - 1/k)^k$.
- [ ] Derive $\frac{\partial F}{\partial x_e}$ and $\frac{\partial^2 F}{\partial x_i \partial x_j}$ for the Multilinear Extension $F(x)$ and explain why Continuous Greedy + Pipage Rounding beats the $1/2$ barrier of discrete greedy on partition matroids.

---

## 12. Graded Exercises (Levels 0–5) with Complete Hidden Solutions

### Exercise 1 (Level 0 — Warmup: Graphic Matroid Verification & Counterexample for Matchings)
**Learning Objective**: Verify matroid axioms on concrete graph structures and identify exact failure modes of non-matroid independence systems.

**Statement**:
1. Let $G = (V, E)$ be an undirected graph and let $\mathcal{I} = \{F \subseteq E : (V, F) \text{ contains no cycle}\}$. Prove directly using connected-component counting that $(E, \mathcal{I})$ satisfies the Matroid Exchange Axiom (I3).
2. Let $G = C_4 = (v_1, v_2, v_3, v_4)$ be the 4-cycle and let $\mathcal{I}_{\text{match}}$ be the family of all matchings in $C_4$. Exhibit two matchings $A, B \in \mathcal{I}_{\text{match}}$ with $|A| < |B|$ that violate (I3), and construct a weight vector $w \in \mathbb{R}_{\ge 0}^4$ on which the greedy algorithm fails.

<details>
<summary>Complete Solution & Proof</summary>

**Part 1 (Graphic Matroid Exchange Axiom)**:
Let $A, B \in \mathcal{I}$ be two forests on vertex set $V$ with $|A| < |B|$. Because a forest on $|V| = n$ vertices with $m$ edges has exactly $c = n - m$ connected components, the spanning forest $(V, A)$ has $c(A) = n - |A|$ connected components, while $(V, B)$ has $c(B) = n - |B|$ connected components. Since $|A| < |B|$, we have $c(A) > c(B)$.

Suppose for contradiction that every edge $e = (u, v) \in B \setminus A$ has both endpoints $u$ and $v$ in the **same** connected component of $(V, A)$. Then every connected component of $(V, B)$ is completely contained within a single connected component of $(V, A)$, meaning the vertex partition induced by $B$ refines the vertex partition induced by $A$. This would imply $c(B) \ge c(A)$, contradicting $c(A) > c(B)$!

Therefore, there must exist at least one edge $e = (u, v) \in B \setminus A$ whose endpoints lie in **two distinct** connected components of $(V, A)$. Adding $e$ to $A$ merges those two components without creating a cycle, so $A \cup \{e\} \in \mathcal{I}$. Thus (I3) holds.

**Part 2 (Matchings on $C_4$ Violate (I3))**:
Let the edges of $C_4$ be $e_1 = (v_1, v_2)$, $e_2 = (v_2, v_3)$, $e_3 = (v_3, v_4)$, and $e_4 = (v_4, v_1)$.
- Choose $A = \{e_2\}$ ($|A| = 1$) and $B = \{e_1, e_3\}$ ($|B| = 2$). Both $A$ and $B$ are valid matchings in $\mathcal{I}_{\text{match}}$.
- However, $e_1$ shares vertex $v_2$ with $e_2$, so $A \cup \{e_1\} = \{e_1, e_2\} \notin \mathcal{I}_{\text{match}}$, and $e_3$ shares vertex $v_3$ with $e_2$, so $A \cup \{e_3\} = \{e_2, e_3\} \notin \mathcal{I}_{\text{match}}$. Thus (I3) fails!
- Following the Rado–Edmonds converse construction with $s = |A \setminus B| = 1$ and $\epsilon = 0.2 < 1/2$, set $w(e_2) = 1.2$, $w(e_1) = w(e_3) = 1.0$, and $w(e_4) = 0$. Greedy selects $e_2$ (weight $1.2$) and blocks $e_1, e_3$, returning weight $1.2 < w(B) = 2.0$. $\blacksquare$

</details>

---

### Exercise 2 (Level 1 — Basic Application: Equivalence of Circuit Elimination and Exchange Axiom)
**Learning Objective**: Master the dual characterization of matroids via circuits and fundamental circuits.

**Statement**:
Prove that in any matroid $\mathcal{M} = (E, \mathcal{I})$:
1. **(Circuit Elimination Axiom)**: If $C_1, C_2$ are distinct circuits and $e \in C_1 \cap C_2$, then there exists a circuit $C_3 \subseteq (C_1 \cup C_2) \setminus \{e\}$.
2. **(Unique Fundamental Circuit)**: If $I \in \mathcal{I}$ and $e \in E \setminus I$ is such that $I \cup \{e\} \notin \mathcal{I}$, then $I \cup \{e\}$ contains a **unique** circuit $C(I, e)$, and for any $y \in I$, we have $I \setminus \{y\} \cup \{e\} \in \mathcal{I} \iff y \in C(I, e)$.

<details>
<summary>Complete Solution & Proof</summary>

**Part 1 (Circuit Elimination)**:
Suppose for contradiction that $(C_1 \cup C_2) \setminus \{e\}$ contains no circuit, which means $A \triangleq (C_1 \cup C_2) \setminus \{e\} \in \mathcal{I}$.
Since $C_1 \ne C_2$ and neither circuit can properly contain the other (by minimal dependence), there exists an element $f \in C_2 \setminus C_1$. Because $C_2$ is a minimal dependent set, $I \triangleq C_2 \setminus \{f\} \in \mathcal{I}$.
Extend $I$ inside $C_1 \cup C_2$ to a maximal independent subset $B \subseteq C_1 \cup C_2$ with $I \subseteq B \in \mathcal{I}$.
- Since $C_2 \notin \mathcal{I}$ and $C_2 \setminus \{f\} \subseteq B$, we must have $f \notin B$.
- Also, $C_1 \notin \mathcal{I}$ implies $C_1 \not\subseteq B$, so there is at least one element $g \in C_1 \setminus B$. Since $f \notin C_1$, we know $g \ne f$.
- Therefore, $B \subseteq (C_1 \cup C_2) \setminus \{f, g\}$, which forces $|B| \le |C_1 \cup C_2| - 2$.
On the other hand, $A = (C_1 \cup C_2) \setminus \{e\} \in \mathcal{I}$ has size $|A| = |C_1 \cup C_2| - 1 > |B|$. By the Matroid Exchange Axiom (I3) applied to $B$ and $A$, there exists $x \in A \setminus B \subseteq (C_1 \cup C_2) \setminus B$ such that $B \cup \{x\} \in \mathcal{I}$, contradicting the maximality of $B$ as an independent subset of $C_1 \cup C_2$! Thus $(C_1 \cup C_2) \setminus \{e\}$ is dependent and contains a circuit $C_3$.

**Part 2 (Unique Fundamental Circuit)**:
Since $I \cup \{e\} \notin \mathcal{I}$, it contains at least one circuit $C$, and since $I \in \mathcal{I}$, every circuit in $I \cup \{e\}$ must contain $e$. Suppose $I \cup \{e\}$ contained two distinct circuits $C_1 \ne C_2$, both containing $e$. By Part 1 (Circuit Elimination), $(C_1 \cup C_2) \setminus \{e\} \subseteq I$ would contain a circuit $C_3$, contradicting $I \in \mathcal{I}$! Thus $C(I, e)$ is unique.
Finally, $I \setminus \{y\} \cup \{e\} \in \mathcal{I}$ holds iff $I \setminus \{y\} \cup \{e\}$ contains no circuit, which—since $C(I, e)$ is the *unique* circuit in $I \cup \{e\}$—holds iff $y \in C(I, e)$. $\blacksquare$

</details>

---

### Exercise 3 (Level 1 — Basic Application: Matroid Rank Submodularity and Weighted Greedy Trace)
**Learning Objective**: Prove the submodularity of the matroid rank function $r(S)$ from (I3) and execute the Rado–Edmonds greedy algorithm.

**Statement**:
Let $\mathcal{M} = (E, \mathcal{I})$ be a matroid with rank function $r(S) = \max\{|I| : I \subseteq S, I \in \mathcal{I}\}$. Prove that for all $X, Y \subseteq E$:
$$r(X) + r(Y) \ge r(X \cup Y) + r(X \cap Y)$$

<details>
<summary>Complete Solution & Proof</summary>

Let $I_{\cap} \subseteq X \cap Y$ be a maximal independent subset of $X \cap Y$, so $|I_{\cap}| = r(X \cap Y)$.
By the Matroid Exchange Axiom (I3), any independent subset of $X \cup Y$ can be extended to a maximal independent subset of $X \cup Y$ of cardinality $r(X \cup Y)$. Specifically:
1. First, extend $I_{\cap}$ inside $X$ to a maximal independent subset $I_X \subseteq X$ of size $|I_X| = r(X)$.
2. Next, extend $I_X$ inside $X \cup Y$ to a maximal independent subset $I_{\cup} \subseteq X \cup Y$ of size $|I_{\cup}| = r(X \cup Y)$.

Observe where the elements of $I_{\cup}$ lie:
- Because $I_X$ is already a maximal independent subset of $X$, no element added in Step 2 can belong to $X$, so $I_{\cup} \cap X = I_X$ and $I_{\cup} \setminus I_X \subseteq Y \setminus X$.
- Moreover, $I_{\cup} \cap (X \cap Y) = I_X \cap Y = I_{\cap}$ (since $I_{\cap}$ was maximal in $X \cap Y$).
Now consider the set $I_Y \triangleq I_{\cup} \cap Y$. Because $I_Y \subseteq I_{\cup} \in \mathcal{I}$, by the Hereditary Property (I2) we have $I_Y \in \mathcal{I}$ and $I_Y \subseteq Y$, which implies $|I_Y| \le r(Y)$.
By inclusion-exclusion on the finite sets $I_X = I_{\cup} \cap X$ and $I_Y = I_{\cup} \cap Y$ whose union is $I_{\cup}$ and intersection is $I_{\cap}$:
$$r(X \cup Y) + r(X \cap Y) = |I_{\cup}| + |I_{\cap}| = |I_X \cup I_Y| + |I_X \cap I_Y| = |I_X| + |I_Y| \le r(X) + r(Y)$$
establishing submodularity of $r$. $\blacksquare$

</details>

---

### Exercise 4 (Level 2 — Core Technique: Submodular Preservation Operations & Cut Functions)
**Learning Objective**: Prove submodularity of canonical combinatorial objectives and identify operations that preserve or destroy submodularity.

**Statement**:
1. Let $G = (V, E, w)$ be a directed or undirected graph with non-negative edge weights $w: E \to \mathbb{R}_{\ge 0}$. Prove that the directed cut function $f(S) = \sum_{u \in S, v \in V \setminus S} w(u, v)$ is normalized and submodular, but **not** monotone.
2. Let $g: 2^E \to \mathbb{R}_{\ge 0}$ be a normalized monotone submodular function and let $c > 0$ be a constant. Prove that the truncated function $h(S) = \min\{g(S), c\}$ is also normalized, monotone, and submodular.
3. Show by an explicit 2-element counterexample that the pointwise maximum $m(S) = \max\{g_1(S), g_2(S)\}$ of two monotone submodular functions need **not** be submodular.

<details>
<summary>Complete Solution & Proof</summary>

**Part 1 (Directed Cut Function)**:
Since $f(\emptyset) = 0$ and $f$ is a non-negative linear combination of single-arc cut functions $f_{(u,v)}(S) = \mathbf{1}[u \in S \land v \notin S]$, it suffices to check submodularity for a single arc $a = (u,v)$ of weight $1$. For any $A \subseteq B \subseteq V \setminus \{e\}$:
$$\Delta_{f_a}(e \mid A) - \Delta_{f_a}(e \mid B) = \begin{cases} \mathbf{1}[v \notin A] - \mathbf{1}[v \notin B] \ge 0 & \text{if } e = u \\ -\mathbf{1}[u \in A] + \mathbf{1}[u \in B] \ge 0 & \text{if } e = v \\ 0 & \text{if } e \notin \{u, v\} \end{cases}$$
since $A \subseteq B$ implies $\mathbf{1}[v \notin A] \ge \mathbf{1}[v \notin B]$ and $\mathbf{1}[u \in B] \ge \mathbf{1}[u \in A]$. Thus $f_a$ satisfies diminishing returns and is submodular. It is not monotone because $f(V) = 0 < f(\{u\})$ whenever $(u,v)$ has positive weight.

**Part 2 (Truncation $h(S) = \min\{g(S), c\}$)**:
Clearly $h(\emptyset) = \min\{0, c\} = 0$, and $A \subseteq B \implies g(A) \le g(B) \implies \min\{g(A), c\} \le \min\{g(B), c\}$. For diminishing returns, let $A \subseteq B \subseteq E \setminus \{e\}$. We check two cases:
- **Case 1 ($g(B) \ge c$)**: Then $h(B) = c$ and $h(B \cup \{e\}) = \min\{g(B \cup \{e\}), c\} = c$, so $\Delta_h(e \mid B) = 0 \le \Delta_h(e \mid A)$ by monotonicity of $h$.
- **Case 2 ($g(B) < c$)**: Since $A \subseteq B$, $g(A) \le g(B) < c$, so $h(A) = g(A)$ and $h(B) = g(B)$. Then:
  $$\Delta_h(e \mid B) = \min\{g(B \cup \{e\}), c\} - g(B) = \min\{\Delta_g(e \mid B), c - g(B)\} \le \min\{\Delta_g(e \mid A), c - g(A)\} = \Delta_h(e \mid A)$$
  because $\Delta_g(e \mid B) \le \Delta_g(e \mid A)$ (submodularity of $g$) and $c - g(B) \le c - g(A)$ (monotonicity of $g$). Thus $h$ is submodular.

**Part 3 (Counterexample for Pointwise Maximum)**:
Let $E = \{1, 2\}$, $g_1(S) = |S \cap \{1\}|$, and $g_2(S) = |S \cap \{2\}|$. Both $g_1, g_2$ are modular (hence submodular). For $m(S) = \max\{g_1(S), g_2(S)\}$:
$$m(\{1\}) + m(\{2\}) = 1 + 1 = 2 \quad \text{and} \quad m(\{1,2\}) + m(\emptyset) = 1 + 0 = 1$$
Wait—here $m$ is OR, which is submodular! Instead, take $g_1(S) = 2|S \cap \{1\}|$ and $g_2(S) = 2|S \cap \{2\}|$? No, take $g_1(S) = |S \cap \{1\}| + |S \cap \{2\}| = |S|$ and $g_2(S) = 2|S \cap \{1\}|$? Still $m(\{1\})+m(\{2\}) = 2+1=3 \ge 2$.
To get a violation $m(\{1\}) + m(\{2\}) < m(\{1,2\}) + m(\emptyset)$, let $g_1(S) = |S|$ and $g_2(\emptyset) = 0, g_2(\{1\}) = 0.6, g_2(\{2\}) = 0.6, g_2(\{1,2\}) = 1.2$? Wait: if $g_1(\emptyset)=g_2(\emptyset)=0$, to have $m(\{1,2\}) > m(\{1\}) + m(\{2\})$, suppose $g_1(\{1,2\}) > \max(g_1(\{1\}), g_2(\{1\})) + \max(g_1(\{2\}), g_2(\{2\}))$, which is impossible for a single submodular $g_1$ since $g_1(\{1,2\}) \le g_1(\{1\}) + g_1(\{2\}) \le m(\{1\}) + m(\{2\})$!
That's why we need **3 elements** $E = \{1, 2, 3\}$ for two normalized monotone submodular functions! Let $g_1(S) = |S \cap \{1, 3\}|$ and $g_2(S) = |S \cap \{2, 3\}|$. Both are modular. Now take $X = \{1, 3\}$ and $Y = \{2, 3\}$? No, take $A = \{1\}, B = \{1, 2\}$ and $e = 3$:
- $m(A) = m(\{1\}) = \max(1, 0) = 1$, and $m(A \cup \{3\}) = m(\{1, 3\}) = \max(2, 1) = 2 \implies \Delta_m(3 \mid \{1\}) = 1$? Wait: what about $A = \emptyset, B = \{2\}, e = 2$?
Check $A = \{1\}, B = \{1, 2\}$ with $g_1(S) = |S \cap \{1\}|$ and $g_2(S) = |S \cap \{2, 3\}|$:
- $m(\{1\}) = \max(1, 0) = 1$, $m(\{1, 3\}) = \max(1, 1) = 1 \implies \Delta_m(3 \mid \{1\}) = 0$.
- $m(\{1, 2\}) = \max(1, 1) = 1$, $m(\{1, 2, 3\}) = \max(1, 2) = 2 \implies \Delta_m(3 \mid \{1, 2\}) = 2 - 1 = 1$.
Here $A = \{1\} \subset B = \{1, 2\}$, yet $\Delta_m(3 \mid A) = 0 < 1 = \Delta_m(3 \mid B)$, violating diminishing returns! $\blacksquare$

</details>

---

### Exercise 5 (Level 2 — Core Technique: Lazy & Stochastic Greedy Acceleration)
**Learning Objective**: Analyze Minoux's (1978) Lazy Greedy priority-queue acceleration and Mirzasoleiman et al.'s (2015) $O(n \log(1/\epsilon))$ Stochastic Greedy algorithm.

**Statement**:
At each iteration $i = 1, \dots, k$ of Stochastic Greedy (Mirzasoleiman, Badanidiyuru, Karbasi, Vondrák & Krause, *AAAI* 2015), instead of evaluating $\Delta_f(e \mid S_{i-1})$ on all $n$ elements, the algorithm samples a random subset $R_i \subseteq E \setminus S_{i-1}$ of size $s = \lceil \frac{n}{k} \ln(1/\epsilon) \rceil$ uniformly at random and selects $e_i \in \arg\max_{e \in R_i} \Delta_f(e \mid S_{i-1})$.
Prove that $\mathbb{E}[f(S_k)] \ge (1 - 1/e - \epsilon) f(S^*)$ using only $O(n \log(1/\epsilon))$ value-oracle calls in total.

<details>
<summary>Complete Solution & Proof</summary>

Fix step $i$ and condition on $S_{i-1}$. Let $S^* \setminus S_{i-1}$ be the remaining optimal elements, where $|S^* \setminus S_{i-1}| \le k$.
Let $A_i$ be the event that $R_i \cap (S^* \setminus S_{i-1}) \ne \emptyset$. Since sampling without replacement is at least as likely to hit $S^* \setminus S_{i-1}$ as sampling with replacement:
$$\Pr[A_i \mid S_{i-1}] = 1 - \Pr[R_i \cap (S^* \setminus S_{i-1}) = \emptyset] \ge 1 - \left(1 - \frac{|S^* \setminus S_{i-1}|}{n}\right)^s \ge 1 - e^{-s \frac{|S^* \setminus S_{i-1}|}{n}}$$
Because the function $g(x) = \frac{1 - e^{-s x / n}}{x}$ is non-increasing for $x > 0$ (as $1 - e^{-u}$ is concave) and $|S^* \setminus S_{i-1}| \le k$:
$$\frac{\Pr[A_i \mid S_{i-1}]}{|S^* \setminus S_{i-1}|} \ge \frac{1 - e^{-s k / n}}{k} \ge \frac{1 - \epsilon}{k}$$
where the last inequality uses $s \ge \frac{n}{k} \ln(1/\epsilon)$.
Furthermore, conditioned on the event $A_i$ ($R_i \cap (S^* \setminus S_{i-1}) \ne \emptyset$), the element $e_i \in \arg\max_{e \in R_i} \Delta_f(e \mid S_{i-1})$ does at least as well as a uniformly random element of $R_i \cap (S^* \setminus S_{i-1})$. Since $R_i$ is symmetric with respect to $S^* \setminus S_{i-1}$, a uniformly random element of $R_i \cap (S^* \setminus S_{i-1})$ is distributed uniformly over $S^* \setminus S_{i-1}$! Therefore:
$$\mathbb{E}[\Delta_f(e_i \mid S_{i-1}) \mid S_{i-1}] \ge \Pr[A_i \mid S_{i-1}] \cdot \frac{1}{|S^* \setminus S_{i-1}|} \sum_{o \in S^* \setminus S_{i-1}} \Delta_f(o \mid S_{i-1}) \ge \frac{1 - \epsilon}{k} \big(f(S^*) - f(S_{i-1})\big)$$
Taking unconditional expectations and setting $\delta_i = f(S^*) - \mathbb{E}[f(S_i)]$:
$$\delta_i \le \left(1 - \frac{1 - \epsilon}{k}\right) \delta_{i-1} \implies f(S^*) - \mathbb{E}[f(S_k)] \le \left(1 - \frac{1 - \epsilon}{k}\right)^k f(S^*) \le e^{-(1-\epsilon)} f(S^*) \le \left(\frac{1}{e} + \epsilon\right) f(S^*)$$
Rearranging gives $\mathbb{E}[f(S_k)] \ge (1 - 1/e - \epsilon) f(S^*)$, with total oracle calls $k \cdot s = O(n \log(1/\epsilon))$. $\blacksquare$

</details>

---

### Exercise 6 (Level 3 — Advanced Analysis: Discrete Greedy Is $1/2$-Approximate on General Matroids)
**Learning Objective**: Prove Fisher, Nemhauser & Wolsey's (1978) theorem that the discrete greedy algorithm achieves a tight $1/2$-approximation for monotone submodular maximization under an arbitrary matroid constraint.

**Statement**:
Let $\mathcal{M} = (E, \mathcal{I})$ be an arbitrary matroid of rank $k = r(\mathcal{M})$ and let $f: 2^E \to \mathbb{R}_{\ge 0}$ be a normalized monotone submodular function. The Discrete Matroid Greedy algorithm starts with $S_0 = \emptyset$ and at each step $i = 1, \dots, k$ picks $e_i \in \arg\max\{\Delta_f(e \mid S_{i-1}) : e \in E \setminus S_{i-1}, S_{i-1} \cup \{e\} \in \mathcal{I}\}$, setting $S_i = S_{i-1} \cup \{e_i\}$.
Prove that $f(S_k) \ge \frac{1}{2} f(S^*)$ for all $S^* \in \mathcal{I}$, using the **Brualdi Bijective Base Exchange Lemma**.

<details>
<summary>Complete Solution & Proof</summary>

Let $S_k = \{e_1, \dots, e_k\}$ be the base returned by Greedy (ordered as selected) and let $S^*$ be an optimal base in $\mathcal{I}$.
By **Brualdi's Theorem (1969)** (or sequential matroid exchange), there exists a bijection $\pi: S_k \to S^*$ such that for every $i \in \{1, \dots, k\}$, replacing $e_i$ by $o_i \triangleq \pi(e_i)$ preserves independence:
$$(S_k \setminus \{e_i\}) \cup \{o_i\} \in \mathcal{I}$$
By the Hereditary Property (I2), since $S_{i-1} \subseteq S_k \setminus \{e_i\}$, we also have:
$$S_{i-1} \cup \{o_i\} \in \mathcal{I} \quad \forall i \in \{1, \dots, k\}$$
Therefore, at iteration $i$, element $o_i \in S^*$ was a valid candidate that could be added to $S_{i-1}$ without violating independence in $\mathcal{M}$! By the greedy selection rule for $e_i$:
$$\Delta_f(e_i \mid S_{i-1}) \ge \Delta_f(o_i \mid S_{i-1}) \ge \Delta_f(o_i \mid S_k)$$
where the second inequality follows from diminishing returns ($S_{i-1} \subseteq S_k$).
Now bound $f(S^*)$ using monotonicity and submodularity:
$$f(S^*) \le f(S_k \cup S^*) = f(S_k) + \sum_{i=1}^k \Delta_f\big(o_i \mid S_k \cup \{o_1, \dots, o_{i-1}\}\big) \le f(S_k) + \sum_{i=1}^k \Delta_f(o_i \mid S_k)$$
Substituting $\Delta_f(o_i \mid S_k) \le \Delta_f(e_i \mid S_{i-1})$ into the right-hand side yields:
$$f(S^*) \le f(S_k) + \sum_{i=1}^k \Delta_f(e_i \mid S_{i-1}) = f(S_k) + f(S_k) = 2 f(S_k)$$
Thus $f(S_k) \ge \frac{1}{2} f(S^*)$. Tightness follows from the worked example in Section 4.5. $\blacksquare$

</details>

---

### Exercise 7 (Level 4 — Proof-Intensive: Exact Nemhauser–Wolsey Coverage Tightness Instance)
**Learning Objective**: Construct and rigorously analyze the exact coverage instance proving that no analysis of the Nemhauser–Wolsey Greedy Algorithm can beat $1 - (1 - 1/k)^k$.

**Statement**:
For any integer $k \ge 1$, construct an explicit family of subsets $\mathcal{F} = \{A_1, \dots, A_k, B_1, \dots, B_k\}$ over a continuous measure space $(U, \mu)$ of total measure $\mu(U) = 1$ such that:
1. $f(S) = \mu\big(\bigcup_{X \in S} X\big)$ is a normalized, monotone, submodular coverage function;
2. The optimal $k$-element collection $S^* = \{A_1, \dots, A_k\}$ satisfies $f(S^*) = 1$;
3. At every iteration $i = 1, \dots, k$, the greedy choice $B_i$ achieves the exact maximum marginal gain $\Delta_f(B_i \mid S_{i-1}) = \max_{X \in \mathcal{F}} \Delta_f(X \mid S_{i-1}) = \frac{1}{k}\big(1 - \frac{1}{k}\big)^{i-1}$, and the final greedy output $S_k = \{B_1, \dots, B_k\}$ satisfies $f(S_k) = 1 - \big(1 - \frac{1}{k}\big)^k$.

<details>
<summary>Complete Solution & Proof</summary>

Let $U = [0, 1]^2$ equipped with the standard 2D Lebesgue measure $\mu$ ($\mu(U) = 1$).
1. **Optimal Sets $A_1, \dots, A_k$**: Partition $U$ vertically into $k$ disjoint strips:
   $$A_j = \left[\frac{j-1}{k}, \frac{j}{k}\right) \times [0, 1], \qquad j = 1, \dots, k$$
   Clearly $\mu(A_j) = \frac{1}{k}$, the $A_j$ are pairwise disjoint, and $S^* = \{A_1, \dots, A_k\}$ covers $U$ completely, so $f(S^*) = \mu(U) = 1$.

2. **Decoy Sets $B_1, \dots, B_k$**: Define a sequence of horizontal thresholds $y_0 = 0$ and $y_i = 1 - \left(1 - \frac{1}{k}\right)^i$ for $i = 1, \dots, k$. Notice that the height of the $i$-th horizontal strip $[y_{i-1}, y_i)$ is:
   $$y_i - y_{i-1} = \left(1 - \frac{1}{k}\right)^{i-1} - \left(1 - \frac{1}{k}\right)^i = \frac{1}{k}\left(1 - \frac{1}{k}\right)^{i-1}$$
   Define the horizontal strip $B_i = [0, 1] \times [y_{i-1}, y_i)$ for each $i = 1, \dots, k$.

3. **Verification of Submodularity and Greedy Execution**:
   - Since $f(S) = \mu\big(\bigcup_{X \in S} X\big)$ is a set coverage function over a non-negative measure space, it is normalized, monotone, and submodular.
   - Inductively assume Greedy has chosen $S_{i-1} = \{B_1, \dots, B_{i-1}\}$ after $i-1$ steps. The union of $S_{i-1}$ is $[0, 1] \times [0, y_{i-1})$ of measure $y_{i-1} = 1 - (1 - 1/k)^{i-1}$.
   - At step $i$, what is the marginal gain of each remaining candidate set?
     - For any $B_r$ ($r \ge i$), since $B_r$ is disjoint from $[0, 1] \times [0, y_{i-1})$, its marginal gain is its full measure:
       $$\Delta_f(B_r \mid S_{i-1}) = \mu(B_r) = \frac{1}{k}\left(1 - \frac{1}{k}\right)^{r-1}$$
       which is maximized at $r = i$, giving $\Delta_f(B_i \mid S_{i-1}) = \frac{1}{k}\left(1 - \frac{1}{k}\right)^{i-1}$.
     - For any optimal strip $A_j$ ($1 \le j \le k$), its uncovered region is $A_j \setminus \big([0,1] \times [0, y_{i-1})\big) = \left[\frac{j-1}{k}, \frac{j}{k}\right) \times [y_{i-1}, 1]$, which has width $\frac{1}{k}$ and height $1 - y_{i-1} = \left(1 - \frac{1}{k}\right)^{i-1}$. Thus:
       $$\Delta_f(A_j \mid S_{i-1}) = \frac{1}{k}\left(1 - \frac{1}{k}\right)^{i-1}$$
   - Hence $\Delta_f(B_i \mid S_{i-1}) = \Delta_f(A_j \mid S_{i-1}) = \max_{X \in \mathcal{F}} \Delta_f(X \mid S_{i-1})$, so $B_i$ is a valid greedy selection at every step $i = 1, \dots, k$. (If we wish to make $B_i$ the *unique* strict maximizer, we simply scale the height of $B_i$ by $(1 + \epsilon 2^{-i})$ and take $\epsilon \downarrow 0$.)
   - After $k$ steps, $S_k = \{B_1, \dots, B_k\}$ covers $[0, 1] \times [0, y_k)$ of total measure:
     $$f(S_k) = y_k = 1 - \left(1 - \frac{1}{k}\right)^k \xrightarrow{k \to \infty} 1 - \frac{1}{e}. \quad \blacksquare$$

</details>

---

### Exercise 8 (Level 4 — Proof-Intensive: Second Derivatives of the Multilinear Extension & Pipage Rounding)
**Learning Objective**: Prove the exact differential characterizations of the Multilinear Extension $F(x)$ and establish why Pipage Rounding is lossless over any matroid polytope.

**Statement**:
Let $f: 2^E \to \mathbb{R}_{\ge 0}$ be a set function and $F(x) = \mathbb{E}_{R \sim x}[f(R)]$ be its multilinear extension on $[0,1]^E$.
1. Prove that for every $i \ne j \in E$:
   $$\frac{\partial^2 F}{\partial x_i \partial x_j}(x) = \mathbb{E}_{R \sim x}\big[f(R \cup \{i,j\}) - f(R \cup \{i\} \setminus \{j\}) - f(R \cup \{j\} \setminus \{i\}) + f(R \setminus \{i,j\})\big] \le 0$$
   whenever $f$ is submodular.
2. Deduce that for any point $x \in [0,1]^E$ and any pair of coordinates $i \ne j$, the univariate function $\phi(t) = F(x + t(\mathbf{1}_i - \mathbf{1}_j))$ is **convex** in $t$, and explain how this yields a deterministic rounding step on $P(\mathcal{M})$.

<details>
<summary>Complete Solution & Proof</summary>

**Part 1 (Exact Second Partial Derivative)**:
Fix $i \ne j \in E$ and condition on the random subset $R' = R \setminus \{i, j\}$ drawn over $E \setminus \{i, j\}$. Since $i$ and $j$ are included independently with probabilities $x_i$ and $x_j$:
$$\mathbb{E}[f(R) \mid R'] = x_i x_j f(R' \cup \{i,j\}) + x_i(1 - x_j) f(R' \cup \{i\}) + (1 - x_i) x_j f(R' \cup \{j\}) + (1 - x_i)(1 - x_j) f(R')$$
Differentiating with respect to $x_i$ and then $x_j$ inside the finite expectation over $R' \subseteq E \setminus \{i, j\}$ gives:
$$\frac{\partial^2}{\partial x_i \partial x_j} \mathbb{E}[f(R) \mid R'] = f(R' \cup \{i,j\}) - f(R' \cup \{i\}) - f(R' \cup \{j\}) + f(R') = \Delta_f(i \mid R' \cup \{j\}) - \Delta_f(i \mid R')$$
By submodularity (diminishing returns), since $R' \subseteq R' \cup \{j\}$ and $i \notin R' \cup \{j\}$, we have $\Delta_f(i \mid R' \cup \{j\}) - \Delta_f(i \mid R') \le 0$ for every realization of $R'$. Taking the expectation over $R'$ proves $\frac{\partial^2 F}{\partial x_i \partial x_j}(x) \le 0$.

**Part 2 (Convexity Along $\mathbf{1}_i - \mathbf{1}_j$ and Pipage Rounding)**:
Let $d = \mathbf{1}_i - \mathbf{1}_j$. Since $F(x)$ is linear in each individual variable $x_k$ (so $\frac{\partial^2 F}{\partial x_k^2} = 0$ for all $k$), the second derivative of $\phi(t) = F(x + t(\mathbf{1}_i - \mathbf{1}_j))$ by the chain rule is:
$$\phi''(t) = d^T \nabla^2 F(x + t d) d = \frac{\partial^2 F}{\partial x_i^2} - 2 \frac{\partial^2 F}{\partial x_i \partial x_j} + \frac{\partial^2 F}{\partial x_j^2} = -2 \frac{\partial^2 F}{\partial x_i \partial x_j}(x + t d) \ge 0$$
Thus $\phi(t)$ is convex on the interval $[-\delta_-, \delta_+]$ where $x + t(\mathbf{1}_i - \mathbf{1}_j) \in P(\mathcal{M})$.
A convex function on a compact interval attains its maximum at one of the two endpoints $-\delta_-$ or $+\delta_+$. At either endpoint, either $x_i$ or $x_j$ hits $0$ or $1$, or a new matroid rank constraint $x(S) = r(S)$ becomes tight. Because the family of tight sets $\{S : x(S) = r(S)\}$ is closed under intersection and union (by submodularity of $r$), choosing $i, j$ inside a minimal non-singleton tight set $T$ guarantees at most $O(n^2)$ updates until $x \in \{0,1\}^E \cap P(\mathcal{M})$ is an integral independent set $\mathbf{1}_I$ with $f(I) = F(\mathbf{1}_I) \ge F(x)$. $\blacksquare$

</details>

---

### Exercise 9 (Level 5 — Research Frontier: Nemhauser–Wolsey Unconditional Value-Oracle Lower Bound)
**Learning Objective**: Prove that in the value-oracle model, any algorithm achieving a $(1 - 1/e + \epsilon)$-approximation for monotone submodular maximization requires exponentially many queries, independent of $\text{P}$ vs. $\text{NP}$.

**Statement**:
Let $E$ be a ground set of $n$ elements and let $R \subseteq E$ be a hidden uniformly random subset of cardinality $k = \omega(1)$ with $k \le n/2$. Consider the family of monotone submodular functions $f_R: 2^E \to \mathbb{R}_{\ge 0}$ that behave identically to a symmetric baseline function $f_0(|S|)$ unless $|S \cap R|$ is abnormally large:
Specifically, using Vondrák's continuous symmetry-gap / Nemhauser–Wolsey hard distribution, let $F_0(x_1, \dots, x_n) = 1 - \prod_{e \in E} \left(1 - \frac{x_e}{k}\right)$ be the symmetric multilinear coverage baseline, and let $F_R(x)$ boost the value on $R$ to $1$ at $x = \mathbf{1}_R$ while gluing smoothly whenever $\sum_{e \in R} x_e \le \tau$.
Prove via Yao's Principle and hypergeometric tail bounds why any algorithm making $e^{o(\epsilon^2 k)}$ value queries cannot distinguish $f_R$ from the symmetric baseline $f_0$, limiting its approximation ratio to $\frac{f_0(k)}{f_R(R)} = 1 - (1 - 1/k)^k + o(1) \to 1 - 1/e$.

<details>
<summary>Complete Solution & Proof</summary>

1. **Baseline vs. Planted Optimum**:
   On the hidden set $R$ of size $|R| = k$, the planted function satisfies $f_R(R) = 1$. Meanwhile, on any query set $S \subseteq E$ of size $|S| = s$ that has "typical" overlap $|S \cap R| \le \frac{s k}{n} + \delta k$, the function $f_R(S)$ depends *only* on $|S|$ (taking the symmetric value $f_0(S) = 1 - (1 - 1/k)^{\min(s, k)}$ plus a smooth monotone extension for $s > k$ capped at $1 - 1/e + \epsilon/2$).
    specifically, following Nemhauser & Wolsey (1978) and Mirrokni, Schapira & Vondrák (2008), define for $S \subseteq E$ with $i = |S \cap R|$ and $j = |S \setminus R|$:
   $$f_R(S) = \min\left\{ 1, \; 1 - \left(1 - \frac{1}{k}\right)^k + \frac{i}{k}\left(1 - \frac{1}{k}\right)^k, \; 1 - \left(1 - \frac{1}{k}\right)^{i+j} + \text{smooth}(\max(0, i - \tau)) \right\}$$
   Specifically, whenever $|S \cap R| \le \tau \triangleq \frac{|S| k}{n} + \delta k$, $f_R(S)$ is **completely independent of $R$** and equals $f_0(|S|)$.

2. **Hypergeometric Concentration for a Single Query**:
   Fix any deterministic query $S \subseteq E$ of size $s = |S|$. Since $R \subseteq E$ is chosen uniformly at random among all $\binom{n}{k}$ subsets of size $k$, the intersection size $X = |S \cap R|$ follows a Hypergeometric distribution with mean $\mathbb{E}[X] = \frac{s k}{n}$.
   By Hoeffding's inequality for sampling without replacement (Chvátal, 1979), for any $\delta > 0$:
   $$\Pr_{R}\left[ |S \cap R| - \frac{s k}{n} > \delta k \right] \le \exp(-2 \delta^2 k)$$

3. **Union Bound Over an Adaptive Query Transcript**:
   By Yao's Minimax Principle, it suffices to bound the success probability of any deterministic adaptive algorithm $\mathcal{A}$ making $Q$ value queries $S^{(1)}, S^{(2)}, \dots, S^{(Q)}$ against the uniform distribution over $R \in \binom{E}{k}$.
   As long as every query $S^{(t)}$ satisfies $|S^{(t)} \cap R| \le \frac{|S^{(t)}| k}{n} + \delta k$, the oracle returns $f_0(|S^{(t)}|)$, which reveals zero information about $R$. Thus the deterministic algorithm follows a single fixed query path $S^{(1)}_{\text{fixed}}, \dots, S^{(Q)}_{\text{fixed}}$.
   By a union bound over all $Q$ fixed queries (plus the final output set $S_{\text{out}}$ of size $k$):
   $$\Pr_R\big[\mathcal{A} \text{ ever queries or outputs } S \text{ with } |S \cap R| > \frac{|S|k}{n} + \delta k\big] \le (Q + 1) \exp(-2 \delta^2 k)$$
   Setting $k / n = \delta = \Theta(\epsilon)$, whenever $Q \le \frac{1}{2} \exp(\delta^2 k) = \exp(\Omega(\epsilon^2 k))$, with probability $1 - o(1)$ the algorithm never distinguishes $f_R$ from $f_0$ and outputs a set $S_{\text{out}}$ of size $k$ with $f_R(S_{\text{out}}) \le 1 - (1 - 1/k)^k + O(\delta) \le 1 - 1/e + \epsilon$, while $\max_{|S|=k} f_R(S) = f_R(R) = 1$. $\blacksquare$

</details>

---

## 13. Companion Python Implementation

See [`submodular_and_matroids.py`](./submodular_and_matroids.py) in this directory for runnable, tested implementations of:
1. **Rado–Edmonds Matroid Greedy Algorithm** (with Graphic Matroid via Disjoint-Set Union and Uniform/Partition Matroids).
2. **Edmonds–Cunningham Matroid Intersection Algorithm** via shortest augmenting paths in the directed exchange graph $D_{\mathcal{M}_1, \mathcal{M}_2}(I)$.
3. **Nemhauser–Wolsey Submodular Greedy Algorithm** (including the exact Nemhauser–Wolsey coverage tightness benchmark).
4. **Vondrák's Monte-Carlo Continuous Greedy + Pipage Rounding** on the Multilinear Extension $F(x)$ over a Partition Matroid.
