# Matroid & Submodular Optimization — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/matroid-and-submodular-optimization`](../README.md)  
**Companion Implementation**: [`submodular_and_matroids.py`](../submodular_and_matroids.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Matroid Axioms & Rank Function Verification
- **Difficulty**: `Level 0`
- **Problem Focus**: Verify the submodular rank function r(X) and augmentation axiom on a 4-element graphic matroid.
- **Audit Criteria**: Base cases verified and rank inequalities r(A cup B) + r(A cap B) <= r(A) + r(B) checked.
- **Statement**:
  Let $G = (V, E)$ be the 4-vertex paw graph (a triangle on $\{1, 2, 3\}$ with a pendant edge to vertex $4$, having 4 edges $e_1 = \{1,2\}$, $e_2 = \{2,3\}$, $e_3 = \{1,3\}$, and $e_4 = \{3,4\}$). Let $\mathcal{M} = (E, \mathcal{I})$ be the graphic matroid of $G$, where a subset $X \subseteq E$ is independent ($X \in \mathcal{I}$) if and only if the subgraph $(V, X)$ contains no cycle. The rank function $r : 2^E \to \mathbb{Z}_{\ge 0}$ is defined by $r(X) = \max\{|I| : I \subseteq X, I \in \mathcal{I}\} = |V| - c(V, X)$, where $c(V, X)$ is the number of connected components of $(V, X)$.
  1. **(a)** Enumerate all $2^4 = 16$ subsets $X \subseteq E$, classify each as independent or dependent, identify all bases $\mathcal{B}$ and circuits $\mathcal{C}$ of $\mathcal{M}$, and compute $r(X)$ for every subset.
  2. **(b)** Explicitly verify the submodular inequality $r(A \cup B) + r(A \cap B) \le r(A) + r(B)$ on the pair $A = \{e_1, e_2\}$ and $B = \{e_2, e_3\}$, and explain why strict inequality holds for this pair.
  3. **(c)** Verify the independence augmentation axiom (I3) for $I_1 = \{e_3\}$ and $I_2 = \{e_1, e_2, e_4\}$, and determine the exact time and space complexity of evaluating $r(X)$ for an arbitrary graph with $|V| = n$ and $|E| = m$.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
Notice that $\{e_1, e_2, e_3\}$ forms a triangle on vertices $\{1, 2, 3\}$, whereas $e_4 = \{3, 4\}$ is a bridge connected to vertex 3. Use the connected components formula $r(X) = 4 - c(V, X)$. For (b), examine what happens structurally when you take the union $A \cup B$: adding $e_3$ closes a cycle without reducing the number of connected components.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Baseline Greedy Base Selection on Graphic Matroids
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement greedy maximum-weight independent set using cycle detection or disjoint-set union.
- **Audit Criteria**: O(m log m) sort + O(m alpha(n)) union-find operations verified.
- **Statement**:
  Let $\mathcal{M} = (E, \mathcal{I})$ be a matroid equipped with a non-negative weight function $w : E \to \mathbb{R}_{\ge 0}$. The Rado-Edmonds theorem states that the standard greedy algorithm—which sorts $E = \{e_1, \dots, e_m\}$ in non-increasing order $w(e_1) \ge w(e_2) \ge \dots \ge w(e_m)$ and iteratively adds $e_i$ to $I$ if $I \cup \{e_i\} \in \mathcal{I}$—computes a maximum-weight independent set.
  1. **(a)** Prove by contradiction using the matroid augmentation axiom (I3) that if $I_{\text{greedy}} = \{x_1, \dots, x_k\}$ (ordered by selection) and $I^* = \{y_1, \dots, y_k\}$ (sorted by non-increasing weight) is any other base, then $w(x_j) \ge w(y_j)$ for every index $1 \le j \le k$.
  2. **(b)** Specialize the independence oracle to a graphic matroid $\mathcal{M}(G)$ on a graph $G = (V, E)$ with $|V| = n$ and $|E| = m$ using a Disjoint-Set Union (DSU) data structure with path compression and union by rank. Trace the algorithm on $V = \{1, 2, 3, 4\}$ with weighted edges $e_1 = (\{1,2\}, 10)$, $e_2 = (\{2,3\}, 8)$, $e_3 = (\{1,3\}, 7)$, $e_4 = (\{3,4\}, 6)$, $e_5 = (\{1,4\}, 5)$.
  3. **(c)** Derive the exact asymptotic time complexity $O(m \log m + m \alpha(n))$ and space complexity $O(n + m)$, where $\alpha(n)$ is the inverse Ackermann function.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
For part (a), let $j$ be the smallest index where $w(x_j) < w(y_j)$. Consider the independent sets $A = \{x_1, \dots, x_{j-1}\}$ and $B = \{y_1, \dots, y_j\}$. Since $|B| = j > |A| = j - 1$, the augmentation axiom guarantees some $y_i \in B \setminus A$ such that $A \cup \{y_i\} \in \mathcal{I}$. Because $w(y_i) \ge w(y_j) > w(x_j)$, explain why the greedy algorithm must have considered and accepted $y_i$ before selecting $x_j$.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Matroid Intersection: Exchange Graph & Augmenting Path
- **Difficulty**: `Level 2`
- **Problem Focus**: Construct the bipartite exchange graph D_M(I) and trace an augmenting path for graphic cap transversal matroids.
- **Audit Criteria**: Strong exchange property and path alternating cycle cancellations verified.
- **Statement**:
  Let $\mathcal{M}_1 = (E, \mathcal{I}_1)$ and $\mathcal{M}_2 = (E, \mathcal{I}_2)$ be two matroids over a common ground set $E$, and let $I \in \mathcal{I}_1 \cap \mathcal{I}_2$ be a common independent set. Define the directed bipartite exchange graph $D_{\mathcal{M}_1, \mathcal{M}_2}(I)$ with bipartition $(I, E \setminus I)$ and source/sink sets:
  - $X_1 = \{y \in E \setminus I : I \cup \{y\} \in \mathcal{I}_1\}$ and $X_2 = \{y \in E \setminus I : I \cup \{y\} \in \mathcal{I}_2\}$.
  - Directed arcs $(x \to y)$ for $x \in I, y \in E \setminus I$ whenever $I \cup \{y\} \notin \mathcal{I}_1$ and $x \in C_1(I, y)$ (the unique fundamental circuit of $y$ in $\mathcal{M}_1$).
  - Directed arcs $(y \to x)$ for $y \in E \setminus I, x \in I$ whenever $I \cup \{y\} \notin \mathcal{I}_2$ and $x \in C_2(I, y)$ (the unique fundamental circuit of $y$ in $\mathcal{M}_2$).
  1. **(a)** State Brualdi's strong exchange lemma and prove that if $P = (y_0, x_1, y_1, \dots, x_k, y_k)$ is a *shortest* directed path from $X_1$ to $X_2$ in $D_{\mathcal{M}_1, \mathcal{M}_2}(I)$ (containing no chords), then the symmetric difference $I' = I \triangle V(P)$ satisfies $I' \in \mathcal{I}_1 \cap \mathcal{I}_2$ and $|I'| = |I| + 1$.
  2. **(b)** Construct $D_{\mathcal{M}_1, \mathcal{M}_2}(I)$ for $E = \{e_1, e_2, e_3, e_4\}$, where $\mathcal{M}_1$ has circuits $\{e_1, e_2, e_3\}$ and $\mathcal{M}_2$ is the partition matroid with blocks $B_1 = \{e_1, e_2\}$ (capacity 1) and $B_2 = \{e_3, e_4\}$ (capacity 1), starting from $I = \{e_2\}$. Find the shortest $X_1$-$X_2$ path and compute $I'$.
  3. **(c)** Analyze why taking a *non-shortest* path with chords can violate independence in $\mathcal{M}_1$ or $\mathcal{M}_2$, and state the overall complexity of Edmonds' matroid intersection algorithm in terms of $n = |E|$, $r = \max_{I \in \mathcal{I}_1 \cap \mathcal{I}_2} |I|$, and independence oracle time $\mathcal{T}_{\text{ind}}$.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
Because $P$ is a shortest path, there are no forward chords $(x_i \to y_j)$ with $i < j$ in $\mathcal{M}_1$ (except $y_0 \notin X_1$ is impossible since $y_0 \in X_1$, and no $y_j$ with $j \ge 1$ lies in $X_1$). Order the pairs $(x_i, y_i)$ so that $y_i$ has $x_i \in C_1(I, y_i)$ but $x_i \notin C_1(I, y_j)$ for $j > i$. This upper-triangular circuit dependency guarantees that sequential exchanges preserve rank $r_1(I \cup \{y_0\}) = |I| + 1$.
</details>

---

### Exercise 4: Lovasz Extension Convexity & Submodular Minimization
- **Difficulty**: `Level 2`
- **Problem Focus**: Formally prove that a set function f is submodular if and only if its Lovasz extension f^hat is convex.
- **Audit Criteria**: Convexity proof via subgradient inequality or Jensen's inequality verified.
- **Statement**:
  Let $f : 2^E \to \mathbb{R}$ be a set function normalized so that $f(\emptyset) = 0$ on $E = \{1, \dots, n\}$. For any vector $x \in \mathbb{R}^n$, let $\pi$ be a permutation of $E$ sorting the coordinates in non-increasing order $x_{\pi(1)} \ge x_{\pi(2)} \ge \dots \ge x_{\pi(n)}$, and define the chain of prefix sets $S_i^\pi = \{\pi(1), \dots, \pi(i)\}$ with $S_0^\pi = \emptyset$. The **Lovász extension** $\hat{f} : \mathbb{R}^n \to \mathbb{R}$ is defined by:
  $$\hat{f}(x) = \sum_{i=1}^n x_{\pi(i)} \bigl(f(S_i^\pi) - f(S_{i-1}^\pi)\bigr) = \sum_{i=1}^{n-1} (x_{\pi(i)} - x_{\pi(i+1)}) f(S_i^\pi) + x_{\pi(n)} f(E)$$
  1. **(a)** Prove that $\hat{f}$ is positively homogeneous of degree 1 ($\hat{f}(\alpha x) = \alpha \hat{f}(x)$ for all $\alpha \ge 0$) and satisfies $\hat{f}(\mathbf{1}_S) = f(S)$ for every indicator vector $\mathbf{1}_S \in \{0, 1\}^n$.
  2. **(b)** Prove Edmonds' characterization: if $f$ is submodular, then for every $x \in \mathbb{R}^n$, $\hat{f}(x) = \max\{\langle w, x \rangle : w \in B(f)\}$, where $B(f) = \{w \in \mathbb{R}^n : w(S) \le f(S)\ \forall S \subseteq E,\ w(E) = f(E)\}$ is the base polyhedron. Conclude that $\hat{f}$ is a pointwise maximum of linear functions and hence convex.
  3. **(c)** Prove the converse: if $\hat{f}$ is convex, then for all $A, B \subseteq E$, applying convexity to $\frac{1}{2}(\mathbf{1}_A + \mathbf{1}_B)$ yields $f(A \cup B) + f(A \cap B) \le f(A) + f(B)$.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
For part (b), define the greedy marginal vector $w^\pi \in \mathbb{R}^n$ by $w^\pi_{\pi(i)} = f(S_i^\pi) - f(S_{i-1}^\pi)$. Use telescoping sums and submodularity (diminishing returns) to prove that $w^\pi \in B(f)$. Then use summation by parts (Abel's lemma) on any $w \in B(f)$ to show $\langle w, x \rangle = \sum_{i=1}^{n-1} (x_{\pi(i)} - x_{\pi(i+1)}) w(S_i^\pi) + x_{\pi(n)} w(E) \le \hat{f}(x)$. For part (c), notice that $\mathbf{1}_A + \mathbf{1}_B = \mathbf{1}_{A \cup B} + \mathbf{1}_{A \cap B}$ has sorted level sets $A \cap B \subseteq A \cup B$.
</details>

---

### Exercise 5: Continuous Greedy Algorithm on the Multilinear Relaxation
- **Difficulty**: `Level 2`
- **Problem Focus**: Integrate dx_e/dt = E[f(R(x) cup {e}) - f(R(x))] along the matroid base polytope and prove (1 - 1/e) approximation.
- **Audit Criteria**: Derivation of dF/dt >= f(OPT) - F(x) and Euler discretization error bounded.
- **Statement**:
  Let $f : 2^E \to \mathbb{R}_{\ge 0}$ be a normalized, monotone submodular function and let $\mathcal{M} = (E, \mathcal{I})$ be a matroid with matroid polytope $P(\mathcal{M}) = \text{conv}\{\mathbf{1}_I : I \in \mathcal{I}\} \subseteq [0, 1]^n$. The **multilinear extension** $F : [0, 1]^n \to \mathbb{R}_{\ge 0}$ is defined as $F(x) = \mathbb{E}_{R \sim x}[f(R)] = \sum_{S \subseteq E} f(S) \prod_{e \in S} x_e \prod_{e \notin S} (1 - x_e)$, where each $e \in E$ is included in $R$ independently with probability $x_e$.
  1. **(a)** Prove that $F(x)$ is multilinear (linear in each coordinate $x_e$ when all other coordinates are fixed), so that $\frac{\partial F}{\partial x_e}(x) = \mathbb{E}[f(R \cup \{e\}) - f(R \setminus \{e\})]$ and $\frac{\partial^2 F}{\partial x_e^2}(x) = 0$. Furthermore, show using submodularity that $\frac{\partial^2 F}{\partial x_e \partial x_{e'}}(x) \le 0$ for all $e \ne e'$.
  2. **(b)** In Vondrák's Continuous Greedy algorithm, a fractional trajectory $x(t)$ for $t \in [0, 1]$ starts at $x(0) = \mathbf{0}$ and evolves via $\frac{dx}{dt} = v(x(t))$, where $v(x) \in \arg\max_{v \in P(\mathcal{M})} \langle \nabla F(x), v \rangle$. Prove that $\frac{d}{dt} F(x(t)) \ge f(\text{OPT}) - F(x(t))$, and solve this differential inequality to establish $F(x(1)) \ge (1 - 1/e) f(\text{OPT})$.
  3. **(c)** Bound the discretization error when replacing the continuous ODE by Euler steps $x(t + \delta) = x(t) + \delta v(x(t))$ with step size $\delta = 1/N$, using the Hessian bound $|\frac{\partial^2 F}{\partial x_e \partial x_{e'}}| \le f(\text{OPT})$.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
For part (b), since $\text{OPT} \in \mathcal{I}$, its indicator vector $\mathbf{1}_{\text{OPT}}$ belongs to $P(\mathcal{M})$. Therefore $\langle \nabla F(x), v(x) \rangle \ge \langle \nabla F(x), \mathbf{1}_{\text{OPT}} \rangle = \sum_{e \in \text{OPT}} \frac{\partial F}{\partial x_e}(x)$. By submodularity and monotonicity, for any realization $R$, $f(\text{OPT}) \le f(R \cup \text{OPT}) \le f(R) + \sum_{e \in \text{OPT}} (f(R \cup \{e\}) - f(R))$. Take expectations and multiply the differential inequality $\frac{dF}{dt} + F \ge f(\text{OPT})$ by the integrating factor $e^t$.
</details>

---

### Exercise 6: Matroid Union & Edmonds Packing Theorem
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate the rank function of the union of k graphic matroids and derive the Nash-Williams arboricity condition.
- **Audit Criteria**: Graph decomposed into k forests iff |E(U)| <= k(|U| - 1) for all subgraphs U.
- **Statement**:
  Let $\mathcal{M}_1 = (E, \mathcal{I}_1), \dots, \mathcal{M}_k = (E, \mathcal{I}_k)$ be $k$ matroids on the same ground set $E$ with rank functions $r_1, \dots, r_k$. The **matroid union** $\mathcal{M}_1 \vee \dots \vee \mathcal{M}_k = (E, \mathcal{I})$ defines $I \in \mathcal{I}$ if and only if $I = I_1 \cup \dots \cup I_k$ for some $I_j \in \mathcal{I}_j$. Edmonds' Matroid Union Theorem states that $\mathcal{M}_1 \vee \dots \vee \mathcal{M}_k$ is a matroid with rank function:
  $$r(X) = \min_{A \subseteq X} \left( |X \setminus A| + \sum_{j=1}^k r_j(A) \right)$$
  1. **(a)** Prove that the ground set $E$ can be partitioned into $k$ independent sets $I_1 \in \mathcal{I}_1, \dots, I_k \in \mathcal{I}_k$ if and only if $|A| \le \sum_{j=1}^k r_j(A)$ for every subset $A \subseteq E$.
  2. **(b)** Specialize part (a) to $k$ identical copies of the graphic matroid $\mathcal{M}(G)$ of an undirected graph $G = (V, E)$ to derive the **Nash-Williams Arboricity Theorem**: $E$ can be partitioned into at most $k$ forests if and only if $|E(U)| \le k(|U| - 1)$ for every non-empty vertex subset $U \subseteq V$ with $|U| \ge 2$, where $E(U)$ denotes the edges with both endpoints in $U$.
  3. **(c)** Apply this formula to determine the exact arboricity $\Upsilon(K_n)$ of the complete graph $K_n$ for $n \ge 2$, and verify it explicitly for $K_4$ and $K_5$.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
For part (a), $E$ can be partitioned into $k$ independent sets if and only if $E$ itself is independent in $\mathcal{M}_1 \vee \dots \vee \mathcal{M}_k$, which is equivalent to $r(E) = |E|$. Set $X = E$ in the union rank formula. For part (b), if $A \subseteq E$ is a set of edges, the graphic rank is $r_G(A) = |V| - c(V, A)$. Show that the tightest sets $A$ are edge-induced subgraphs on connected components $U \subseteq V$ where $r_G(E(U)) = |U| - 1$.
</details>

---

### Exercise 7: Dual Matroid Rank Function & Cycle-Cocycle Duality
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that r*(X) = |X| - r(E) + r(E \ X) satisfies the matroid rank axioms.
- **Audit Criteria**: Verify non-negativity, monotonicity, and submodularity of r*.
- **Statement**:
  Let $\mathcal{M} = (E, \mathcal{I})$ be a matroid with bases $\mathcal{B}$ and rank function $r : 2^E \to \mathbb{Z}_{\ge 0}$. The **dual matroid** $\mathcal{M}^* = (E, \mathcal{I}^*)$ has bases $\mathcal{B}^* = \{E \setminus B : B \in \mathcal{B}\}$.
  1. **(a)** Prove that the rank function of $\mathcal{M}^*$ is given by the formula:
     $$r^*(X) = |X| - r(E) + r(E \setminus X) \quad \forall X \subseteq E$$
  2. **(b)** Directly verify that $r^*$ satisfies all three matroid rank axioms:
     - **(R1 Boundedness)**: $0 \le r^*(X) \le |X|$ for all $X \subseteq E$, with $r^*(\emptyset) = 0$.
     - **(R2 Monotonicity)**: If $X \subseteq Y \subseteq E$, then $r^*(X) \le r^*(Y)$.
     - **(R3 Submodularity)**: For all $A, B \subseteq E$, $r^*(A \cup B) + r^*(A \cap B) \le r^*(A) + r^*(B)$.
  3. **(c)** Show that in a graphic matroid $\mathcal{M}(G)$, a subset $C^* \subseteq E$ is a circuit of $\mathcal{M}^*(G)$ (a **cocircuit** of $\mathcal{M}(G)$) if and only if $C^*$ is a minimal cut (bond) of $G$, and verify the orthogonality property $|C \cap C^*| \ne 1$ for every circuit $C$ and cocircuit $C^*$.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
For (R2), write $r^*(Y) - r^*(X) = |Y \setminus X| - (r(E \setminus X) - r(E \setminus Y))$ and use the submodular unit-increase property $r(S \cup T) - r(S) \le |T|$ with $S = E \setminus Y$ and $T = Y \setminus X$. For (R3), apply De Morgan's laws: $(E \setminus A) \cup (E \setminus B) = E \setminus (A \cap B)$ and $(E \setminus A) \cap (E \setminus B) = E \setminus (A \cup B)$, combined with modular cardinality $|A \cup B| + |A \cap B| = |A| + |B|$.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Feige Inapproximability of Max k-Coverage
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that approximating Max k-Coverage within (1 - 1/e + epsilon) is NP-hard under P != NP via gap-preserving reduction.
- **Audit Criteria**: Reduction from 3-SAT to Label Cover to Max k-Coverage verified.
- **Statement**:
  In the **Max $k$-Coverage** problem (a special case of monotone submodular maximization under a uniform matroid constraint of rank $k$), we are given a universe $\mathcal{U}$ and a collection of subsets $\mathcal{S} = \{S_1, \dots, S_m\}$ of $\mathcal{U}$, and we seek $I \subseteq [m]$ with $|I| \le k$ maximizing $|\bigcup_{i \in I} S_i|$. Feige (1998) proved that achieving an approximation ratio of $(1 - 1/e + \epsilon)$ is NP-hard for every $\epsilon > 0$.
  1. **(a)** Consider an idealized $d$-prover system where a verifier selects $d$ coordinated queries $(q_1, \dots, q_d)$ to $d$ provers, each having alphabet $[L]$. Explain how partitioning the universe $\mathcal{U}$ into hypercubes $[d]^R$ using a $(d, L)$-partition system guarantees:
     - **Completeness (YES instance)**: If the provers share consistent answers $(a_1, \dots, a_d)$, the $d$ corresponding sets $S_{1, a_1}, \dots, S_{d, a_d}$ form a partition of $\mathcal{U}$ and cover $100\%$ of the elements.
     - **Soundness (NO instance)**: If no consistent assignment exists, any $d$ chosen sets behave like independent complements of $(1 - 1/d)$-fraction slices, covering at most $1 - (1 - 1/d)^d$ of $\mathcal{U}$.
  2. **(b)** Take the limit as $d \to \infty$ of the soundness coverage fraction $1 - (1 - 1/d)^d$ and derive the exact rate of convergence $1 - 1/e - \Theta(1/d)$.
  3. **(c)** Construct an explicit finite partition gadget for $d = 3$ coordinates over $\mathcal{U} = \{1, 2, 3\}^2$ (9 elements) and compare the coverage of 3 coordinated sets from the same coordinate axis versus 3 uncoordinated sets chosen across distinct axes.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
In part (c), for $\mathcal{U} = \{1, 2, 3\}^2$, let axis $r \in \{1, 2\}$ and value $v \in \{1, 2, 3\}$ define the set $S_{r, v} = \{x \in \mathcal{U} : x_r = v\}$. Notice that for a fixed axis $r$, $\{S_{r,1}, S_{r,2}, S_{r,3}\}$ partitions $\mathcal{U}$ and covers all $3^2 = 9$ elements. However, if we pick sets across different axes, their complements have independent sizes $(1 - 1/3)$, leaving $(2/3)^d$ of the hypercube uncovered.
</details>

---

### Exercise 9: Non-Monotone Submodular Maximization: Double Greedy
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze the deterministic 1/3 and randomized 1/2 approximation double greedy algorithm (Buchbinder et al. 2012).
- **Audit Criteria**: Potential change Delta_i bounded against OPT additions and deletions.
- **Statement**:
  Let $f : 2^E \to \mathbb{R}_{\ge 0}$ be a non-negative, **non-monotone** submodular function (such as graph Max-Cut). Buchbinder, Feldman, Naor, and Schwartz (*FOCS* 2012) designed the **Double Greedy** algorithm: maintain two nested sets $X_0 = \emptyset$ and $Y_0 = E$. In step $i = 1, \dots, n$, compute the marginal gain of adding $e_i$ to $X_{i-1}$ and the marginal gain of removing $e_i$ from $Y_{i-1}$:
  $$a_i = f(X_{i-1} \cup \{e_i\}) - f(X_{i-1}), \qquad b_i = f(Y_{i-1} \setminus \{e_i\}) - f(Y_{i-1})$$
  1. **(a)** Prove using submodularity that $a_i + b_i \ge 0$ for every step $i \in \{1, \dots, n\}$.
  2. **(b)** Let $\text{OPT} \subseteq E$ be an optimal subset, and define the hybrid tracking set $O_i = (\text{OPT} \cup X_i) \cap Y_i$ (so $O_0 = \text{OPT}$ and $O_n = X_n = Y_n$). In the **Deterministic Double Greedy** algorithm, if $a_i \ge b_i$, we set $X_i = X_{i-1} \cup \{e_i\}, Y_i = Y_{i-1}$; otherwise we set $X_i = X_{i-1}, Y_i = Y_{i-1} \setminus \{e_i\}$. Prove that at every step $i$:
     $$f(X_i) - f(X_{i-1}) + f(Y_i) - f(Y_{i-1}) \ge f(O_{i-1}) - f(O_i)$$
     and telescope this inequality from $i = 1$ to $n$ to prove $f(X_n) \ge \frac{1}{3} f(\text{OPT})$.
  3. **(c)** In the **Randomized Double Greedy** algorithm, let $a'_i = \max(a_i, 0)$ and $b'_i = \max(b_i, 0)$, and add $e_i$ to $X_{i-1}$ with probability $p_i = \frac{a'_i}{a'_i + b'_i}$ (and remove $e_i$ from $Y_{i-1}$ with probability $1 - p_i$). Prove that:
     $$\frac{1}{2} \mathbb{E}[f(X_i) - f(X_{i-1}) + f(Y_i) - f(Y_{i-1})] \ge \mathbb{E}[f(O_{i-1}) - f(O_i)]$$
     and conclude that $\mathbb{E}[f(X_n)] \ge \frac{1}{2} f(\text{OPT})$.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
For part (a), apply submodularity to the sets $A = X_{i-1} \cup \{e_i\}$ and $B = Y_{i-1} \setminus \{e_i\}$. Since $X_{i-1} \subseteq Y_{i-1} \setminus \{e_i\}$, we have $A \cup B = Y_{i-1}$ and $A \cap B = X_{i-1}$. For parts (b) and (c), split into two cases: $e_i \in \text{OPT}$ vs $e_i \notin \text{OPT}$. When $e_i \in \text{OPT}$ and the algorithm removes $e_i$ from $Y_{i-1}$, bound $f(O_{i-1}) - f(O_i) = f(O_i \cup \{e_i\}) - f(O_i) \le f(X_{i-1} \cup \{e_i\}) - f(X_{i-1}) = a_i \le a'_i$. Then use the identity $\frac{a'_i b'_i}{a'_i + b'_i} \le \frac{(a'_i)^2 + (b'_i)^2}{2(a'_i + b'_i)}$.
</details>

---

### Exercise 10: Linear Matroid Parity via Lovasz Algebraic Pfaffians
- **Difficulty**: `Level 4`
- **Problem Focus**: Formulate the linear matroid parity problem as rank determination of a skew-symmetric matrix symbolic determinant.
- **Audit Criteria**: Schwartz-Zippel lemma probability of false singularity analyzed.
- **Statement**:
  In the **Linear Matroid Parity** problem, we are given $m$ pairs of vectors $P_i = \{u_i, v_i\} \subset \mathbb{F}^d$ (for $i = 1, \dots, m$, with $d = 2k$ even), and we wish to find a subset of $k$ pairs $I \subseteq [m]$ with $|I| = k$ whose $2k$ vectors $\bigcup_{i \in I} \{u_i, v_i\}$ are linearly independent in $\mathbb{F}^{2k}$ (spanning the entire space).
  1. **(a)** For each pair $P_i = \{u_i, v_i\}$, define the rank-2 skew-symmetric wedge-product matrix $W_i = u_i v_i^T - v_i u_i^T \in \mathbb{F}^{2k \times 2k}$, and introduce an indeterminate $x_i$ to form the symbolic Lovász matrix $A(x) = \sum_{i=1}^m x_i W_i$. Using the Pfaffian expansion $\text{Pf}(A(x)) = \sqrt{\det A(x)}$, prove that $A(x)$ is non-singular over the polynomial ring $\mathbb{F}[x_1, \dots, x_m]$ if and only if there exists a valid parity basis $I \subseteq [m]$ of size $k$.
  2. **(b)** State the **Schwartz-Zippel Lemma** and determine the total polynomial degree $\deg(\det A(x))$. If we substitute independent uniform random values $r_1, \dots, r_m \in S \subseteq \mathbb{F}$ with $|S| \ge 4k$, bound the probability of false singularity $\Pr[\det A(r) = 0 \mid \det A(x) \not\equiv 0]$.
  3. **(c)** Show how to reduce self-reducibility (finding the actual parity basis $I$ rather than just deciding existence) to $O(m)$ matrix determinant evaluations in total $O(m d^\omega)$ time.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
Notice that $W_i = \begin{pmatrix} u_i & v_i \end{pmatrix} \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} \begin{pmatrix} u_i^T \\ v_i^T \end{pmatrix}$. By the Cauchy-Binet formula for Pfaffians, $\text{Pf}\left(\sum_{i=1}^m x_i W_i\right) = \sum_{I \subseteq [m], |I|=k} \left(\prod_{i \in I} x_i\right) \det(U_I)$, where $U_I$ is the $2k \times 2k$ matrix formed by concatenating the columns $(u_i, v_i)$ for $i \in I$. Thus the coefficient of the multilinear monomial $\prod_{i \in I} x_i$ in $\text{Pf}(A(x))$ is non-zero iff $I$ is a parity basis!
</details>

---

### Exercise 11: Schrijver's Strongly Polynomial SFM Convergence
- **Difficulty**: `Level 4`
- **Problem Focus**: Trace Schrijver's algorithm using shortest augmenting paths in the exchange graph and establish O(n^8) bound.
- **Audit Criteria**: Strict distance progress in the exchange graph proved.
- **Statement**:
  Let $f : 2^E \to \mathbb{R}$ be a submodular function on $n = |E|$ elements. By Fujishige-Wolsey duality, $\min_{S \subseteq E} f(S) = \max\{w^-(E) : w \in B(f)\}$, where $w^-(E) = \sum_{e \in E} \min(w_e, 0)$, and $w^* \in B(f)$ is optimal if and only if there exists a subset $S^* \subseteq E$ such that $w^*_e \le 0$ for all $e \in S^*$, $w^*_e \ge 0$ for all $e \notin S^*$, and $w^*(S^*) = f(S^*)$. Schrijver (2000) maintains a convex combination $w = \sum_{k \in K} \lambda_k b^{\pi_k} \in B(f)$ of extreme bases $b^{\pi_k}$ defined by linear orderings $\pi_k$.
  1. **(a)** Define the directed exchange graph $G(w) = (E, A(w))$ where $(u \to v) \in A(w)$ if $u$ immediately precedes $v$ in at least one active ordering $\pi_k$ (so $v - u$ is a feasible exchange direction keeping $w + \alpha(\mathbf{1}_v - \mathbf{1}_u) \in B(f)$). Define the source set $P = \{e \in E : w_e > 0\}$ and sink set $N = \{e \in E : w_e < 0\}$. Prove that if there is no directed path from $P$ to $N$ in $G(w)$, then the set $S^*$ of vertices that cannot be reached from $P$ satisfies $f(S^*) = w(S^*) = w^-(E)$, certifying optimality.
  2. **(b)** In Schrijver's push step, let $d(v)$ be the shortest-path distance from $P$ to $v$ in $G(w)$. Among all vertices $t \in N$ maximizing $d(t)$, select the lexicographically largest $(d(t), d(s))$ pair with arc $(s \to t)$ on a shortest path ($d(t) = d(s) + 1$). Explain how the Elementary Step replaces the active orderings $\pi_k$ having $s <_{\pi_k} t$ so that the arc $(s \to t)$ is removed from $G(w)$ while only adding arcs $(u \to v)$ with $d(u) \ge d(s)$ and $d(v) \le d(t)$, combined with Carathéodory reduction keeping $|K| \le n$.
  3. **(c)** Combine the lexicographic distance potential over $O(n^2)$ pairs $(s, t)$, the $O(n^2)$ bound on non-saturating pushes per arc removal, and the $O(n^4)$ work per Carathéodory reduction to derive the strongly polynomial $O(n^8)$ oracle call bound.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
For part (a), let $R$ be the set of vertices reachable from $P$ in $G(w)$, and set $S^* = E \setminus R$. Because no arc leaves $R$, in every active ordering $\pi_k$, all elements of $S^*$ must precede all elements of $R$ (otherwise an adjacent boundary pair $(u \in R, v \in S^*)$ would create an arc $u \to v$). Therefore $S^*$ is a prefix of every $\pi_k$, which implies $b^{\pi_k}(S^*) = f(S^*)$ for all $k$, and hence $w(S^*) = f(S^*)$.
</details>

---

### Exercise 12: Submodular Secretary Problem with Matroid Constraints
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze the 1/e or constant-factor competitive ratio for online matroid secretary with random order arrivals.
- **Audit Criteria**: Dynkin's threshold stopping rule and matroid contraction analyzed.
- **Statement**:
  In the **Matroid Secretary Problem** (Babaioff, Immorlica, Kempe, and Kleinberg, *SODA* 2007), elements of a matroid $\mathcal{M} = (E, \mathcal{I})$ of size $n = |E|$ have adversarial non-negative weights $w : E \to \mathbb{R}_{\ge 0}$ (or monotone submodular values) and arrive online in a uniformly random permutation $\pi$. Upon seeing element $e$, the algorithm must irrevocably accept or reject $e$ while maintaining $I \in \mathcal{I}$.
  1. **(a)** For a rank-1 uniform matroid $\mathcal{M} = U_{1,n}$ (the classical Secretary Problem), analyze Dynkin's threshold rule that observes the first $t = \lfloor n/e \rfloor$ elements without accepting any, sets threshold $\tau = \max_{1 \le i \le t} w(\pi(i))$, and accepts the first subsequent element $j > t$ with $w(\pi(j)) > \tau$. Prove that the probability of selecting the global maximum element $e^*$ is at least $\frac{t}{n} \sum_{j=t+1}^n \frac{1}{j-1} \ge \frac{1}{e} - O(1/n)$.
  2. **(b)** For a general partition matroid $\mathcal{M} = \bigoplus_{\ell=1}^r U_{1, B_\ell}$ (or a $k$-uniform matroid $U_{k,n}$ using Kleinberg's 2005 recursive binomial halving), show how running independent threshold rules or random stream partitioning achieves an $O(1)$-competitive (specifically $1/e$ for partition matroids and $1 - O(1/\sqrt{k})$ for $U_{k,n}$) expected weight.
  3. **(c)** State the **Matroid Secretary Conjecture** for arbitrary matroids, and explain why the naive greedy extension (accepting any element $e$ after time $n/e$ if $e$ beats the sample maximum and $I \cup \{e\} \in \mathcal{I}$) fails on graphic matroids with star-plus-heavy-cycle topologies.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
For part (a), condition on the position $j \in \{t+1, \dots, n\}$ of the global maximum $e^*$ (which occurs with probability $1/n$) and the event that the maximum among the first $j-1$ elements lies in the sample $\{1, \dots, t\}$ (which occurs with conditional probability $t / (j-1)$). Bound the harmonic sum $\sum_{j=t+1}^n \frac{1}{j-1} \ge \int_{t}^{n} \frac{dx}{x} = \ln(n/t)$.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: Rado's Selection Principle & Compactness in Infinite Matroids
- **Difficulty**: `Level 5`
- **Problem Focus**: Investigate the formal axiomatic extension of matroids to infinite ground sets (Bruhn et al. 2013).
- **Audit Criteria**: Topological closure of cycle matroids and thin sums verified.
- **Statement**:
  Extending matroid theory to infinite ground sets $E$ while preserving duality ($(\mathcal{M}^*)^* = \mathcal{M}$) baffled combinatorists for decades until Bruhn, Diestel, Kriesell, Pendavingh, and Wollan (*Advances in Mathematics* 2013) introduced the five **B-matroid axioms**: (I1) $\emptyset \in \mathcal{I}$; (I2) downward closure; (I3) augmentation of a non-maximal independent set $I$ from a maximal independent set (base) $B$; and **(IM) Maximal Independence**: for every $I \subseteq X \subseteq E$, the set $\{I' \in \mathcal{I} : I \subseteq I' \subseteq X\}$ has a maximal element.
  1. **(a)** Explain why requiring all independent sets to be finite (**finitary matroids**) destroys matroid duality on infinite graphs. Specifically, let $G$ be the one-way infinite ladder graph (or an infinite tree of countably infinite degree); show that the dual of the finite-cycle matroid $\mathcal{M}_{\text{FC}}(G)$ contains infinite bonds, so its dual is not finitary unless topological cycles and **thin sums** are permitted.
  2. **(b)** Prove that if $\mathcal{M} = (E, \mathcal{I})$ satisfies (I1)–(I3) and (IM), then its dual $\mathcal{M}^* = (E, \mathcal{I}^*)$—defined by $I^* \in \mathcal{I}^* \iff \exists B \in \mathcal{B}(\mathcal{M})$ with $I^* \subseteq E \setminus B$—also satisfies (I1)–(I3) and (IM), and that for every partition $E = P \sqcup Q$ and base $B_P$ of $\mathcal{M} \upharpoonright P$, extending $B_P$ to a base $B$ of $\mathcal{M}$ makes $Q \setminus B$ a base of $\mathcal{M}^* \upharpoonright Q$.
  3. **(c)** State **Rado's Selection Principle** (compactness of product topologies $[E]^{<\omega}$ via Tychonoff's theorem) and prove how it implies that if every finite subgraph of an infinite graph $G$ is $k$-arboric (decomposable into $k$ forests), then the entire infinite graph $G$ can be decomposed into $k$ forests.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
For part (b), to verify (IM) for $\mathcal{M}^*$ given $I^* \subseteq X \subseteq E$, set $Q = X$ and $P = E \setminus X$. Since $I^* \in \mathcal{I}^*$, there is a base $B$ of $\mathcal{M}$ disjoint from $I^*$. Apply (IM) in $\mathcal{M}$ to extend $B \cap P$ to a maximal independent subset $B_P$ of $P$, and then extend $B_P$ to a maximal independent subset $B'$ inside $E \setminus I^*$. Show that $B'$ is a base of $\mathcal{M}$ and $X \setminus B'$ is a maximal $\mathcal{I}^*$-subset of $X$ containing $I^*$.
</details>

---

### Exercise 14: Heron-Rota-Welsh Log-Concavity via Hodge Theory
- **Difficulty**: `Level 5`
- **Problem Focus**: Analyze the Adiprasito-Huh-Katz (2018) proof of log-concavity for matroid characteristic polynomials.
- **Audit Criteria**: Hard Lefschetz and Hodge-Riemann bilinear relations on the Chow ring of matroids audited.
- **Statement**:
  Let $\mathcal{M} = (E, \mathcal{I})$ be a loopless matroid of rank $r = r(E)$. The **characteristic polynomial** $\chi_{\mathcal{M}}(\lambda)$ is defined by:
  $$\chi_{\mathcal{M}}(\lambda) = \sum_{X \subseteq E} (-1)^{|X|} \lambda^{r - r(X)} = \sum_{k=0}^r (-1)^k w_k(\mathcal{M}) \lambda^{r - k}$$
  where $w_k(\mathcal{M}) \ge 0$ are the **Whitney numbers of the first kind**. The **Heron-Rota-Welsh Conjecture** (proved for all matroids by Adiprasito, Huh, and Katz, *Annals of Mathematics* 2018) states that the sequence $w_0, w_1, \dots, w_r$ is log-concave: $w_k^2 \ge w_{k-1} w_{k+1}$ for all $1 \le k \le r-1$.
  1. **(a)** Prove the deletion-contraction recurrence $\chi_{\mathcal{M}}(\lambda) = \chi_{\mathcal{M} \setminus e}(\lambda) - \chi_{\mathcal{M} / e}(\lambda)$ for any element $e \in E$ that is neither a loop nor a coloop, and compute $\chi_{\mathcal{M}}(\lambda)$ and the Whitney numbers $(w_0, \dots, w_r)$ explicitly for the uniform matroid $U_{3,4}$ and the graphic matroid $\mathcal{M}(K_4)$.
  2. **(b)** Define the **Feichtner-Yuzvinsky Chow ring** $A^*(\mathcal{M}) = \bigoplus_{k=0}^{r-1} A^k(\mathcal{M})$ generated by variables $x_F$ for proper non-empty flats $F \in \mathcal{L}(\mathcal{M}) \setminus \{\emptyset, E\}$, modulo the ideals $I_1 = \langle x_F x_{F'} : F, F' \text{ incomparable}\rangle$ and $I_2 = \langle \sum_{F \ni i} x_F - \sum_{F \ni j} x_F : i, j \in E \rangle$. State the **Hard Lefschetz Theorem** and **Hodge-Riemann Bilinear Relations** on $A^*(\mathcal{M})$.
  3. **(c)** Show how applying the Hodge-Riemann bilinear relation in degree $1$ to two nef/ample divisor classes $\alpha, \beta \in A^1(\mathcal{M})$ defines a Lorentzian quadratic form whose $2 \times 2$ determinant inequality $\deg(\alpha^k \beta^{r-1-k})^2 \ge \deg(\alpha^{k-1} \beta^{r-k}) \deg(\alpha^{k+1} \beta^{r-2-k})$ yields $w_k^2 \ge w_{k-1} w_{k+1}$.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
For part (a), split the sum over $X \subseteq E$ into subsets $X \not\ni e$ (which give $\chi_{\mathcal{M} \setminus e}(\lambda)$ since $r_{\mathcal{M}\setminus e}(X) = r(X)$) and subsets $X = Y \cup \{e\}$ with $e \notin Y$ (which give $-\chi_{\mathcal{M}/e}(\lambda)$ since $r_{\mathcal{M}/e}(Y) = r(Y \cup \{e\}) - 1$). For part (c), the Hodge-Riemann relation in degree $1$ states that the symmetric bilinear form $(u, v) \mapsto -\deg(u \cdot v \cdot \ell^{r-3})$ is positive definite on the primitive subspace $\ker(\cdot \ell^{r-2}) \subset A^1(\mathcal{M})$, meaning the $2 \times 2$ matrix of mixed degrees of $\alpha, \beta$ has signature $(1, 1)$ and thus non-positive determinant.
</details>

---

### Exercise 15: Submodular Curvature & Distribution-Free Learning Limits
- **Difficulty**: `Level 5`
- **Problem Focus**: Derive tight approximation and learning barriers as a function of total curvature c = 1 - min_e (f_S(e)/f_empty(e)).
- **Audit Criteria**: Information-theoretic lower bound under value query oracle verified.
- **Statement**:
  Let $f : 2^E \to \mathbb{R}_{\ge 0}$ be a normalized, monotone submodular function with $f(\{e\}) > 0$ for all $e \in E$. The **total curvature** $c \in [0, 1]$ of $f$ (Conforti and Cornuéjols 1984; Vondrák 2010) measures how far $f$ deviates from modularity:
  $$c = 1 - \min_{e \in E} \frac{f(E) - f(E \setminus \{e\})}{f(\{e\})}$$
  1. **(a)** Prove that $c = 0$ if and only if $f$ is modular ($f(S) = \sum_{e \in S} f(\{e\})$), and show that for any monotone submodular function with curvature $c$, every subset $S \subseteq E$ and element $e \notin S$ satisfy:
     $$(1 - c) f(\{e\}) \le f(S \cup \{e\}) - f(S) \le f(\{e\})$$
  2. **(b)** Prove that the standard discrete greedy algorithm for cardinality-constrained maximization $\max_{|S| \le k} f(S)$ achieves an approximation ratio of at least $\frac{1}{c}(1 - e^{-c})$ (Conforti-Cornuéjols 1984), and that the Continuous Greedy algorithm with curvature adjustment achieves $\frac{1 - e^{-c}}{c}$ on any matroid constraint (Vondrák 2010). Verify that as $c \to 0^+$, $\frac{1 - e^{-c}}{c} \to 1$, and as $c \to 1^-$, $\frac{1 - e^{-c}}{c} \to 1 - 1/e$.
  3. **(c)** Explain Vondrák's symmetry gap / Goemans-Harvey-Iwata-Mirrokni (2009) information-theoretic lower bound: construct two monotone submodular functions $f_{\text{sym}}$ and $f_{R}$ with curvature $c$ that are indistinguishable to any polynomial-query algorithm on balanced sets $|S| = k$, proving that no randomized algorithm making polynomially many value queries can beat $\frac{1 - e^{-c}}{c} + \epsilon$ (or $\tilde{O}(\sqrt{n})$ in distribution-free PMAC learning).

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
For part (a), use diminishing returns $f(E) - f(E \setminus \{e\}) \le f(S \cup \{e\}) - f(S) \le f(\{e\})$. For part (b), let $S_i$ be the greedy prefix of size $i$ and $\text{OPT}$ be an optimal set of size $k$. Notice that $\sum_{e \in \text{OPT} \setminus S_i} \Delta(e \mid S_i) \ge f(\text{OPT} \cup S_i) - f(S_i) \ge f(\text{OPT}) - f(S_i) + \sum_{e \in S_i \setminus \text{OPT}} \Delta(e \mid \text{OPT} \cup S_{i-1}) \ge f(\text{OPT}) - f(S_i) + (1 - c) f(S_i \setminus \text{OPT})$, which tightens the single-step recurrence to $f(S_{i+1}) - f(S_i) \ge \frac{1}{k}(f(\text{OPT}) - c f(S_i))$.
</details>
