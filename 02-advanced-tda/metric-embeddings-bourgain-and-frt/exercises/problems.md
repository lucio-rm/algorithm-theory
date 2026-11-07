# Metric Embeddings, Bourgain & FRT Tree Metrics — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/metric-embeddings-bourgain-and-frt`](../README.md)  
**Companion Implementation**: [`algorithm.py`](../algorithm.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Metric Space Verification & Bi-Lipschitz Distortion Trace
- **Difficulty**: `Level 0`
- **Problem Focus**: Verify metric space axioms (non-negativity, identity of indiscernibles, symmetry, triangle inequality) and compute expansion, contraction, and bi-Lipschitz distortion.
- **Audit Criteria**: Distortion $D = \alpha \cdot \beta$ evaluated on a 4-point cycle graph metric embedded into a spanning tree.
- **Statement**:
  Let $G = C_4 = (V, E)$ be the unweighted 4-cycle with vertices $V = \{v_1, v_2, v_3, v_4\}$ and edges $E = \{\{v_1, v_2\}, \{v_2, v_3\}, \{v_3, v_4\}, \{v_4, v_1\}\}$. Let $d_{C_4}$ be the shortest-path metric on $V$. Consider the spanning tree $T = (V, E \setminus \{\{v_1, v_4\}\})$ obtained by deleting the edge $\{v_1, v_4\}$, equipped with its tree shortest-path metric $d_T$.
  1. **(a)** Compute the complete $4 \times 4$ distance matrices for both $(V, d_{C_4})$ and $(V, d_T)$. Verify explicitly that $d_{C_4}$ satisfies all four metric axioms for all pairs and triples.
  2. **(b)** For the identity embedding $f: (V, d_{C_4}) \to (V, d_T)$ defined by $f(v) = v$, determine the expansion $\alpha = \max_{u \ne v} \frac{d_T(f(u), f(v))}{d_{C_4}(u, v)}$ and the contraction $\beta = \max_{u \ne v} \frac{d_{C_4}(u, v)}{d_T(f(u), f(v))}$. Identify the critical vertex pair that attains the maximum stretch.
  3. **(c)** Calculate the bi-Lipschitz distortion $D = \alpha \cdot \beta$. Explain why $d_T(u, v) \ge d_{C_4}(u, v)$ holds for every pair of vertices in any spanning tree of an arbitrary connected graph $G$.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
The shortest path between $v_1$ and $v_4$ in $C_4$ is the direct edge of length 1, but in the path tree $T = (v_1 - v_2 - v_3 - v_4)$, the unique path between $v_1$ and $v_4$ has length 3. Because $T$ is a subgraph of $C_4$, paths in $T$ are valid walks in $C_4$, guaranteeing non-contraction ($\beta \le 1$).
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Gaussian Random Projection Engine (Johnson-Lindenstrauss)
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement random projection matrix $A = \frac{1}{\sqrt{k}} G$ with $G_{ij} \sim \mathcal{N}(0, 1)$ and verify pairwise distance preservation within $1 \pm \epsilon$.
- **Audit Criteria**: Empirical scaling $\epsilon \cdot \sqrt{k}$ constant verified across dimensions with concentration of measure bounds.
- **Statement**:
  Let $X \subset \mathbb{R}^d$ be a set of $n$ points. The Johnson-Lindenstrauss lemma states that for any $\epsilon \in (0, 1)$, a random linear map $A: \mathbb{R}^d \to \mathbb{R}^k$ with target dimension $k \ge \frac{8 \ln n}{\epsilon^2}$ preserves all pairwise Euclidean distances within a factor of $1 \pm \epsilon$ with high probability.
  1. **(a)** Let $u \in \mathbb{R}^d$ be any fixed unit vector ($\|u\|_2 = 1$), and let $A = \frac{1}{\sqrt{k}} G \in \mathbb{R}^{k \times d}$ where each entry $G_{ij} \sim \mathcal{N}(0, 1)$ independently. Show that the random variable $Y = \|Au\|_2^2$ is distributed as $\frac{1}{k} \chi_k^2$, where $\chi_k^2$ is a chi-squared random variable with $k$ degrees of freedom. Compute $\mathbb{E}[Y]$ and $\text{Var}(Y)$.
  2. **(b)** Using the moment generating function $\mathbb{E}[e^{t \chi_k^2}] = (1 - 2t)^{-k/2}$ for $t < 1/2$ and Chernoff bounding, prove that $\Pr[|\|Au\|_2^2 - 1| \ge \epsilon] \le 2 e^{-\frac{k}{4}(\epsilon^2 - \epsilon^3)}$. Deduce the union bound over all $\binom{n}{2}$ pairs to bound failure probability by $\le 1/n$.
  3. **(c)** For $n = 30$ points in $\mathbb{R}^{50}$ and distortion parameter $\epsilon = 0.25$, compute the theoretical dimension $k_{\text{theor}} = \lceil \frac{8 \ln n}{\epsilon^2} \rceil$. Trace the projection and measure the maximum empirical stretch $\max_{x \ne y} \frac{\|Ax - Ay\|_2}{\|x - y\|_2}$ and contraction $\min_{x \ne y} \frac{\|Ax - Ay\|_2}{\|x - y\|_2}$.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
Each coordinate of $Au$ is $Z_i = \frac{1}{\sqrt{k}} \sum_{j=1}^d G_{ij} u_j$. Since the linear combination of independent standard Gaussians with weights $\sum u_j^2 = 1$ is itself a standard Gaussian $\mathcal{N}(0, 1)$, $k \|Au\|_2^2 = \sum_{i=1}^k Z_i^2$ is a sum of $k$ independent squared standard Gaussians.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Bourgain's Embedding: Multiscale Dyadic Subsets
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that Fréchet distance coordinate mapping $f_S(x) = d(x, S)$ is unconditionally 1-Lipschitz non-expanding and analyze multiscale dyadic decomposition.
- **Audit Criteria**: Triangle inequality $|d(x, S) - d(y, S)| \le d(x, y)$ proved and multiscale concatenation norm verified.
- **Statement**:
  Let $(X, d)$ be a finite metric space with $|X| = n$. For any non-empty subset $S \subseteq X$, define the point-to-set distance function $d(x, S) = \min_{s \in S} d(x, s)$. Bourgain's embedding constructs coordinates by sampling random subsets at dyadic probability scales $p_j = 2^{-j}$ for $j \in \{1, \dots, \lceil \log_2 n \rceil\}$.
  1. **(a)** Prove that for any non-empty subset $S \subseteq X$ and all $x, y \in X$, $|d(x, S) - d(y, S)| \le d(x, y)$. Conclude that the coordinate map $f_S: X \to \mathbb{R}$ is 1-Lipschitz.
  2. **(b)** Let $F: X \to \mathbb{R}^M$ be the concatenated mapping $F(x) = \frac{1}{\sqrt{M}} (d(x, S_1), \dots, d(x, S_M))$ formed by $M$ arbitrary non-empty subsets $S_1, \dots, S_M \subseteq X$. Prove that $\|F(x) - F(y)\|_2 \le d(x, y)$ for all $x, y \in X$, establishing that $F$ is non-expanding under the Euclidean norm.
  3. **(c)** Let $u, v \in X$ be a fixed pair with $d(u, v) = \Delta$. Let $B(u, r) = \{w \in X : d(u, w) \le r\}$ and $B^\circ(v, r + \Delta/4) = \{w \in X : d(v, w) < r + \Delta/4\}$. Prove that if a subset $S$ satisfies $S \cap B(u, r) \ne \emptyset$ and $S \cap B^\circ(v, r + \Delta/4) = \emptyset$, then $|d(u, S) - d(v, S)| \ge \Delta / 4$.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
For part (a), let $s^* \in \arg\min_{s \in S} d(y, s)$. Then $d(x, S) \le d(x, s^*) \le d(x, y) + d(y, s^*) = d(x, y) + d(y, S)$. Subtracting $d(y, S)$ yields one direction; swapping $x$ and $y$ gives the absolute value bound. For (c), $d(u, S) \le r$ while every element in $S$ is at distance at least $r + \Delta/4$ from $v$.
</details>

---

### Exercise 4: Linial-London-Rabinovich (LLR) Tightness on Expanders
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that constant-degree expanders require $\Omega(\log n)$ distortion to embed into $\ell_2$ or $\ell_1$.
- **Audit Criteria**: Poincaré inequality and spectral gap $\lambda_2$ bound on edge stretch verified.
- **Statement**:
  Let $G = (V, E)$ be a $d$-regular graph on $n$ vertices with normalized adjacency matrix $M = \frac{1}{d} A_G$ having eigenvalues $1 = \lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n \ge -1$. The spectral expansion gap is $\gamma = 1 - \lambda_2 > 0$.
  1. **(a)** Prove the Poincaré inequality for $G$: for any embedding $f: V \to \mathbb{R}^k$,
     $$\sum_{u, v \in V} \|f(u) - f(v)\|_2^2 \le \frac{n}{\gamma \cdot d} \sum_{\{u, v\} \in E} \|f(u) - f(v)\|_2^2$$
  2. **(b)** Assume $G$ is an expander where the diameter is $O(\log n)$ and for at least $n^2 / 4$ pairs of vertices, the shortest-path distance satisfies $d_G(u, v) \ge c \log_d n$ for a universal constant $c > 0$. Suppose $f$ is non-contracting: $\|f(u) - f(v)\|_2 \ge d_G(u, v)$ for all $u, v \in V$. Give a lower bound on the left-hand sum $\sum_{u, v} \|f(u) - f(v)\|_2^2$ in terms of $n$ and $\log_d n$.
  3. **(c)** Let $\alpha = \max_{\{u, v\} \in E} \|f(u) - f(v)\|_2$ be the maximum edge stretch under $f$. Use the Poincaré inequality to prove that the distortion $\alpha \ge c' \sqrt{\gamma} \log_d n = \Omega(\log n)$, proving that Bourgain's $O(\log n)$ distortion theorem is asymptotically tight.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
Expand the quadratic form: centering $f$ so that $\sum_v f(v) = 0$ gives $\sum_{u, v} \|f(u) - f(v)\|^2 = 2n \sum_v \|f(v)\|^2$. On the right-hand side, the Dirichlet energy $\sum_{\{u, v\} \in E} \|f(u) - f(v)\|^2 = d \cdot \langle (I - M) f, f \rangle \ge d \cdot (1 - \lambda_2) \sum_v \|f(v)\|^2$ by the variational characterization of the second eigenvalue.
</details>

---

### Exercise 5: Deterministic Cycle Obstruction for Tree Embeddings
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that an unweighted $n$-cycle $C_n$ requires $\Omega(n)$ distortion to embed into ANY single tree metric.
- **Audit Criteria**: Rabinovich-Raz (1998) topological edge-cut obstruction analyzed.
- **Statement**:
  Let $C_n = (V, E)$ be the cycle of length $n$ with vertex set $V = \{0, 1, \dots, n-1\}$ and edge set $E = \{\{i, (i+1) \bmod n\} : 0 \le i < n\}$, equipped with the shortest-path metric $d_{C_n}$.
  1. **(a)** Let $T = (V, E_T)$ be an arbitrary spanning tree of $C_n$. Prove that $E_T$ must be obtained by removing exactly one edge $e^* = \{u^*, v^*\}$ from $E$. Compute the tree distance $d_T(u^*, v^*)$ and show that the distortion of embedding $C_n$ into $T$ is exactly $n - 1$.
  2. **(b)** Now let $T = (V_T, E_T, w)$ be ANY dominating tree metric on a possibly larger vertex set $V_T \supseteq V$ (allowing arbitrary Steiner vertices and non-negative edge lengths) such that $d_T(u, v) \ge d_{C_n}(u, v)$ for all $u, v \in V$. Prove that $\sum_{i=0}^{n-1} d_T(i, (i+1) \bmod n) \ge 2(n - 1) - O(1)$, and deduce that at least one cycle edge has tree stretch $\ge \frac{n-1}{2} = \Omega(n)$.
  3. **(c)** Contrast this deterministic obstruction with probabilistic embeddings: explain conceptually how a probability distribution $\mathcal{D}$ over trees can achieve expected stretch $\mathbb{E}_{T \sim \mathcal{D}}[d_T(u, v)] \le O(1) \cdot d_{C_n}(u, v)$ for the cycle.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
For part (b), consider the mapping of the cycle vertices into $T$. The path in $T$ between 0 and $\lfloor n/2 \rfloor$ and the path between $\lfloor n/2 \rfloor$ and 0 must traverse tree edges. In any tree, any cut edge separates the cycle into two sets of vertices. Since the cycle must cross every such cut an even number of times, tree paths cannot all be short simultaneously.
</details>

---

### Exercise 6: Fakcharoenphol-Rao-Talwar (FRT 2004) Probabilistic Tree Embedding
- **Difficulty**: `Level 2`
- **Problem Focus**: Trace the FRT algorithm: random permutation $\pi$ + uniformly shifted ball radius $\beta \cdot 2^i$ with $\beta \in [1, 2]$.
- **Audit Criteria**: Expected stretch $\mathbb{E}[d_T(u, v)] \le O(\log n) d(u, v)$ proved via harmonic series and center-settling probabilities.
- **Statement**:
  Let $(X, d)$ be a finite metric space with $|X| = n$ and diameter $\Delta = \max_{u, v} d(u, v)$. Let $2^{\delta}$ be the smallest power of 2 such that $\Delta \le 2^{\delta}$. The FRT algorithm samples a uniform random permutation $\pi$ of $X$ and a uniform random scaling parameter $\beta \in [1, 2]$, defining cluster ball radii $R_i = \beta \cdot 2^{i-1}$ at scale $i$.
  1. **(a)** Trace the partitioning rule at scale $i$: given a cluster $S \subseteq X$, show how each vertex $x \in S$ is assigned to center $w = \pi(k)$ where $k = \min \{j \in \{1, \dots, n\} : d(x, \pi(j)) \le R_i\}$. Prove that the diameter of any cluster formed at scale $i$ is at most $2 R_i \le 2^{i+1}$.
  2. **(b)** For a fixed pair of vertices $u, v \in X$ with distance $d(u, v) = d$, analyze the event that center $w \in X$ *cuts* the pair $\{u, v\}$ at scale $i$ (meaning $w$ captures exactly one of $u, v$). Prove that this event requires $R_i - d < d(u, w) \le R_i$, and that for a uniform random $\beta \in [1, 2]$, $\Pr_{\beta}[\text{center } w \text{ cuts } \{u, v\} \text{ at scale } i] \le \frac{d(u, v)}{2^{i-1}}$.
  3. **(c)** Sort all vertices $w \in X$ by $\min(d(u, w), d(v, w))$ as $w_1, w_2, \dots, w_n$. Prove that the probability that $w_k$ is the first center in the permutation $\pi$ to settle either $u$ or $v$ at scale $i$ is at most $1/k$. Conclude by summing over all scales $i$ and all centers $w_k$ that $\mathbb{E}[d_T(u, v)] \le 8 d(u, v) \sum_{k=1}^n \frac{1}{k} = O(\log n) d(u, v)$.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
The tree distance $d_T(u, v)$ in a 2-HST is determined by the highest scale $i$ at which $u$ and $v$ are placed into separate clusters, contributing edge cost $2^{i+1}$. Center $w_k$ can only cut the pair at scale $i$ if $w_k$ appears before all $w_1, \dots, w_{k-1}$ in $\pi$, which occurs with probability $1/k$ by symmetry.
</details>

---

### Exercise 7: Ailon-Chazelle Fast JL Transform (FJLT): $A = P \cdot H \cdot D$
- **Difficulty**: `Level 2`
- **Problem Focus**: Trace the 3-matrix decomposition: sign flip $D$, normalized Hadamard $H$, and sparse projection $P$.
- **Audit Criteria**: Discrete uncertainty principle and coordinate flattening analyzed.
- **Statement**:
  The Fast Johnson-Lindenstrauss Transform (FJLT) of Ailon & Chazelle (2006) reduces the projection time of a vector $x \in \mathbb{R}^d$ (where $d = 2^p$) from $O(d \cdot k)$ to $O(d \log d + k)$ using the factorization $A = P \cdot H \cdot D$, where:
  - $D \in \mathbb{R}^{d \times d}$ is a diagonal matrix of i.i.d. Rademacher signs ($D_{ii} \in \{-1, +1\}$ with probability $1/2$).
  - $H \in \mathbb{R}^{d \times d}$ is the normalized Walsh-Hadamard matrix defined by $H_1 = (1)$ and $H_{2m} = \frac{1}{\sqrt{2}} \begin{pmatrix} H_m & H_m \\ H_m & -H_m \end{pmatrix}$.
  - $P \in \mathbb{R}^{k \times d}$ is a sparse projection matrix where each entry $P_{ij}$ is non-zero with probability $q \ll 1$.
  1. **(a)** Prove that $H$ is an orthogonal matrix ($H^T H = I_d$) and that for any $x \in \mathbb{R}^d$, the product $H x$ can be evaluated in exactly $O(d \log d)$ operations via the Fast Walsh-Hadamard Transform (FWHT).
  2. **(b)** Let $y = H D x$ for a fixed unit vector $x \in \mathbb{R}^d$ ($\|x\|_2 = 1$). Prove using Hoeffding's inequality that with probability at least $1 - \delta$, the coordinates of $y$ are "flattened": $\|y\|_\infty \le \sqrt{\frac{2 \ln(2d/\delta)}{d}}$.
  3. **(c)** Explain why coordinate flattening allows $P$ to be chosen with sparsity $q = O\left(\frac{\log^2 n}{d}\right)$ non-zeros per row without losing concentration of measure. Compute the total runtime to embed $n$ points from $\mathbb{R}^d$ into $\mathbb{R}^k$.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
Each coordinate $y_i = \frac{1}{\sqrt{d}} \sum_{j=1}^d H_{ij} D_{jj} x_j$. Since $D_{jj}$ are independent symmetric $\pm 1$ variables and $\sum_j (H_{ij} x_j)^2 = \|x\|_2^2 = 1$, Hoeffding's inequality guarantees exponential tail decay. If every coordinate of $y$ has magnitude $O(\sqrt{\log d / d})$, a sparse sampling matrix $P$ will not miss the energy of $y$.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Larsen-Nelson Optimality Breakthrough (FOCS 2017)
- **Difficulty**: `Level 4`
- **Problem Focus**: Dissect the lower bound proof that ANY linear or non-linear embedding preserving distances within $1 \pm \epsilon$ requires target dimension $k = \Omega(\epsilon^{-2} \log n)$.
- **Audit Criteria**: Equilateral simplex codewords and spherical cap packing bounds audited.
- **Statement**:
  For over three decades after Johnson & Lindenstrauss (1984) proved that $k = O(\epsilon^{-2} \log n)$ dimensions suffice, it was an open question whether non-linear embeddings could achieve a smaller dimension. In 2017, Kasper Green Larsen and Jelani Nelson proved that the bound is unconditionally optimal.
  1. **(a)** Let $S = \{e_1, \dots, e_m\} \subset \mathbb{R}^m$ be the standard basis vectors representing an equilateral simplex of $m$ points with pairwise distances $\|e_i - e_j\|_2 = \sqrt{2}$ for all $i \ne j$. Show that if $f: S \to \mathbb{R}^k$ preserves all pairwise distances within $1 \pm \epsilon$, then the normalized vectors $u_i = f(e_i) / \|f(e_i)\|_2$ satisfy $|\langle u_i, u_j \rangle| \le O(\epsilon)$ for all $i \ne j$.
  2. **(b)** Formulate the spherical packing argument: on the unit sphere $\mathbb{S}^{k-1} \subset \mathbb{R}^k$, let $C(u, \theta) = \{v \in \mathbb{S}^{k-1} : \langle u, v \rangle \ge \cos \theta\}$ be a spherical cap of angular radius $\theta$. Using the volume ratio of spherical caps to $\mathbb{S}^{k-1}$, prove that the maximum number $m$ of unit vectors in $\mathbb{R}^k$ with pairwise inner products bounded by $\epsilon$ satisfies $m \le 2^{O(k \epsilon^2)}$.
  3. **(c)** Relate $m$ to $n$ to conclude that $k = \Omega(\epsilon^{-2} \log n)$. Explain why this lower bound applies not only to linear projections, but to arbitrary non-linear functions $f: X \to \mathbb{R}^k$.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
When $\langle u_i, u_j \rangle \le \epsilon$, disjoint spherical caps of angular radius $\approx \arcsin(\epsilon / 2)$ centered at $u_i$ can be packed onto $\mathbb{S}^{k-1}$. The surface area of a cap of radius $\approx \pi/2 - \epsilon$ relative to the entire sphere scales as $(1 - \epsilon^2)^{k/2} \approx e^{-k \epsilon^2 / 2}$.
</details>

---

### Exercise 9: Metrical Lifting: Buy-at-Bulk Network Design via FRT Trees
- **Difficulty**: `Level 4`
- **Problem Focus**: Formulate Buy-at-Bulk network design, prove tree dynamic programming solvability, and bound expected approximation ratio via FRT trees.
- **Audit Criteria**: Unique tree paths, exact tree DP, and linearity of expectation analyzed.
- **Statement**:
  In the Buy-at-Bulk network design problem, we are given an undirected graph $G = (V, E)$ with edge lengths $\ell_e \ge 0$, a subadditive concave cable cost function $f: \mathbb{R}_{\ge 0} \to \mathbb{R}_{\ge 0}$ (satisfying $f(0) = 0$, $f(x + y) \le f(x) + f(y)$, and $f(c x) \le c f(x)$ for $c \ge 1$), and a set of demand pairs $\{(s_i, t_i, d_i)\}_{i=1}^m$. The total cost of routing flow $x_e$ on edge $e$ is $\sum_{e \in E} \ell_e f(x_e)$.
  1. **(a)** Prove that when the underlying network is a tree $T$, the routing between each demand pair $(s_i, t_i)$ is unique and fixed, allowing the total cost on $T$ to be computed in polynomial time.
  2. **(b)** Let $\mathcal{D}$ be an FRT distribution over dominating 2-HST metrics $d_T$ such that $d_T(u, v) \ge d_G(u, v)$ for all $u, v \in V$ and $\mathbb{E}_{T \sim \mathcal{D}}[d_T(u, v)] \le O(\log n) d_G(u, v)$. Show how a solution on a sampled tree $T$ is lifted to $G$ by replacing each tree edge with a shortest path in $G$.
  3. **(c)** Using subadditivity of $f$ and linearity of expectation, prove that the expected cost of the lifted solution on $G$ is at most $O(\log n) \cdot \text{OPT}_G$. Trace this on a 4-vertex diamond graph.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
For part (c), if edge $e \in T$ carries flow $x_e$, replacing it with the shortest path $P_G(u, v)$ in $G$ incurs cost $\sum_{e' \in P_G(u, v)} \ell_{e'} f(x_e) = d_G(u, v) f(x_e)$. Taking expectation over the random tree embedding replaces $d_T(u, v)$ with $\mathbb{E}[d_T(u, v)] \le O(\log n) d_G(u, v)$.
</details>

---

### Exercise 10: Leighton-Rao Sparsest Cut Dual via Bourgain's $\ell_1$ Embedding
- **Difficulty**: `Level 4`
- **Problem Focus**: Formulate Sparsest Cut as metric labeling LP relaxation and prove the $O(\log n)$ integrality gap using cut-cone decomposition.
- **Audit Criteria**: Cut-metric decomposition into $\ell_1$ cuts and Linial-London-Rabinovich duality verified.
- **Statement**:
  The Sparsest Cut problem asks to find a subset of vertices $S \subset V$ ($S \ne \emptyset, S \ne V$) minimizing the sparsity ratio $\Phi(S) = \frac{\sum_{u \in S, v \in V \setminus S} c_{uv}}{|S| \cdot |V \setminus S|}$. The Leighton-Rao linear programming relaxation minimizes $\sum_{\{u, v\} \in E} c_{uv} d(u, v)$ subject to $\sum_{u < v} d(u, v) = 1$ and $d$ being a pseudo-metric on $V$.
  1. **(a)** Prove that every cut metric $d_S(u, v) = \mathbf{1}_{|\{u, v\} \cap S| = 1}$ is an $\ell_1$ metric. Prove the cut-cone decomposition theorem: any finite metric $d$ that is isometrically embeddable in $\ell_1$ can be expressed as a non-negative linear combination of cut metrics: $d = \sum_{S \subseteq V} \lambda_S d_S$ with $\lambda_S \ge 0$.
  2. **(b)** Show that for any $\ell_1$ metric $d$, the LP objective value satisfies:
     $$\frac{\sum_{\{u, v\} \in E} c_{uv} d(u, v)}{\sum_{u < v} d(u, v)} \ge \min_{S \subseteq V, \lambda_S > 0} \Phi(S)$$
  3. **(c)** Combine Bourgain's theorem (embedding any $n$-point metric into $\ell_1$ with distortion $O(\log n)$) with the cut-cone decomposition to prove that the integrality gap of the Leighton-Rao LP relaxation is at most $O(\log n)$.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
For a 1D coordinate vector $x_1 \le x_2 \le \dots \le x_n$, $|x_i - x_j| = \sum_{k=1}^{n-1} (x_{k+1} - x_k) d_{S_k}(i, j)$ where $S_k = \{1, \dots, k\}$. Since any $\ell_1$ metric is a sum of coordinate 1D metrics, summing these decompositions gives the cut-cone representation. Then use the mediant inequality $\frac{\sum a_i}{\sum b_i} \ge \min \frac{a_i}{b_i}$.
</details>

---

### Exercise 11: Terminal Dimension Reduction (Mahabadi et al. STOC 2018)
- **Difficulty**: `Level 4`
- **Problem Focus**: Preserve Euclidean distances from ANY point in $\mathbb{R}^d$ to a designated set of $n$ terminals in dimension $k = O(\epsilon^{-2} \log n)$.
- **Audit Criteria**: Failure of linear projections and outer net chaining argument analyzed.
- **Statement**:
  In terminal dimension reduction, we are given a fixed terminal set $T \subset \mathbb{R}^d$ of size $|T| = n$. The goal is to construct an embedding $f: \mathbb{R}^d \to \mathbb{R}^k$ such that for *every* terminal $u \in T$ and *every* arbitrary point $x \in \mathbb{R}^d$, $(1 - \epsilon) \|u - x\|_2 \le \|f(u) - f(x)\|_2 \le (1 + \epsilon) \|u - x\|_2$.
  1. **(a)** Prove that no linear map $A: \mathbb{R}^d \to \mathbb{R}^k$ can achieve terminal dimension reduction for $k < d$. (Show that for any matrix $A$, there exists an $x \in \mathbb{R}^d \setminus \{0\}$ in $\ker(A)$).
  2. **(b)** Describe the non-linear terminal embedding framework: partition $\mathbb{R}^d$ into Voronoi or dyadic rings around $T$, embed $T$ using a standard JL matrix, and define the image of query point $x$ as a non-linear combination of projections.
  3. **(c)** Analyze the net construction over spheres centered at terminal points and explain how chaining bounds preserve distances from all $x \in \mathbb{R}^d$ using target dimension $k = O(\epsilon^{-2} \log n)$.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
For part (a), if $k < d$, $\dim(\ker(A)) \ge 1$. Pick $u \in T$ and choose non-zero $z \in \ker(A)$. Then $x = u + z$ has $\|u - x\|_2 = \|z\|_2 > 0$ but $\|A(u - x)\|_2 = \|Az\|_2 = 0$, giving an infinite contraction ratio.
</details>

---

### Exercise 12: Brinkman-Charikar $\ell_1$ Dimension Reduction Impossibility
- **Difficulty**: `Level 4`
- **Problem Focus**: Dissect the theorem of Brinkman & Charikar (FOCS 2003 / J. ACM 2005) proving that $\ell_1$ does not admit dimension reduction.
- **Audit Criteria**: Hypercube edge-disjoint path cuts and linear programming duality analyzed.
- **Statement**:
  While the Johnson-Lindenstrauss lemma allows dimension reduction in $\ell_2$ down to $O(\epsilon^{-2} \log n)$, the geometry of $\ell_1$ is fundamentally different. Brinkman & Charikar (2005) proved that embedding an $n$-point subset of $\ell_1$ into $\ell_1^k$ with $O(1)$ distortion requires $k = n^{\Omega(1)}$.
  1. **(a)** State the difference between unit balls in $\ell_2$ (the round Euclidean sphere $\mathbb{S}^{k-1}$) and $\ell_1$ (the cross-polytope $\lozenge_k = \{x : \sum |x_i| \le 1\}$ with $2^k$ facets).
  2. **(b)** Describe the Laakso graph or hypercube subgraphs used in the Brinkman-Charikar obstruction: explain how recursive diamond decompositions create many mutually orthogonal topological cut constraints.
  3. **(c)** Formulate the embedding into $\ell_1^k$ as a linear program over coordinate cut vectors, and explain why packing the required cut metrics requires coordinate dimension $k = n^{\Omega(1)}$.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
In $\ell_1^k$, any metric is the sum of at most $k$ line metrics (monotone paths). If a graph family requires $\Omega(n)$ independent edge-cut metrics that cannot be collinear or linearly combined without causing distortion on transverse paths, $k$ must be polynomial in $n$.
</details>

---

## Level 5 — Doctoral Frontiers & Advanced Research (3 Problems)

### Exercise 13: The GNRS Conjecture (Gupta-Newman-Rabinovich-Sinclair 2004)
- **Difficulty**: `Level 5`
- **Problem Focus**: Examine the GNRS conjecture that minor-closed graph families embed into $\ell_1$ with $O(1)$ distortion.
- **Audit Criteria**: 0-extensions, stochastic decompositions, and planar graph bounds evaluated.
- **Statement**:
  The GNRS conjecture (Gupta, Newman, Rabinovich & Sinclair 2004) posits that for any fixed graph $H$, the shortest-path metrics of graphs excluding $H$ as a minor embed into $\ell_1$ with $O_H(1)$ distortion, independent of the number of vertices $n$.
  1. **(a)** State the exact mathematical conjecture for planar graphs ($K_5$- and $K_{3,3}$-minor-free) and series-parallel graphs ($K_4$-minor-free).
  2. **(b)** Review established milestones: explain why series-parallel graphs embed into $\ell_1$ with distortion at most 2, while for general planar graphs the best known upper bound remains $O(\sqrt{\log n})$ (via Rao 1999).
  3. **(c)** Formulate the stochastic decomposition approach: relate $\ell_1$ embeddability to the existence of random partitions with padding parameter $\Delta$ such that the probability of any edge $e$ being cut is at most $O(d(e) / \Delta)$.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
Series-parallel graphs have treewidth 2 and can be recursively decomposed across 2-vertex separators. For planar graphs, Kuratowski's theorem and the Klein-Plotkin-Rao (KPR 1993) decomposition yield padding parameters with $O(\sqrt{\log n})$ bounds.
</details>

---

### Exercise 14: Deterministic Johnson-Lindenstrauss in Polynomial Time
- **Difficulty**: `Level 5`
- **Problem Focus**: Derandomization of the Johnson-Lindenstrauss lemma via the method of conditional expectations and pessimistic estimators.
- **Audit Criteria**: Derandomization with small-bias spaces and algebraic geometry codes analyzed.
- **Statement**:
  The standard JL lemma is randomized, requiring $O(k \cdot d)$ random bits. The problem of deterministically constructing an embedding matrix $A \in \mathbb{R}^{k \times d}$ in polynomial time $\text{poly}(n, d)$ preserving pairwise distances of a given point set $X \subset \mathbb{R}^d$ within $1 \pm \epsilon$ is a classic derandomization challenge.
  1. **(a)** Formulate the derandomization goal using the method of conditional expectations: define an explicit exponential potential function $\Phi(A) = \sum_{u \ne v \in X} \left( \mathbb{E}[e^{\lambda (\|A(u - v)\|_2^2 - \|u - v\|_2^2)}] + \mathbb{E}[e^{-\lambda (\|A(u - v)\|_2^2 - \|u - v\|_2^2)}] \right)$.
  2. **(b)** Explain how to choose the entries of $A$ row-by-row or entry-by-entry to monotonically decrease $\Phi(A)$.
  3. **(c)** Discuss Sivakumar's (2002) deterministic algorithm and the limits of derandomization using $k$-wise independent and small-bias sample spaces (Alon-Goldreich-Håstad-Peralta).

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
By Markov's inequality, if $\Phi(A) < 1$, then no pair violates the $1 \pm \epsilon$ distortion condition. Computing the conditional expectation of $\Phi(A)$ given the first $r$ choices requires numerical integration of Gaussian moments, which can be discretized over a polynomial grid.
</details>

---

### Exercise 15: Metric Dimension Reduction on Riemannian Manifolds
- **Difficulty**: `Level 5`
- **Problem Focus**: Investigate bi-Lipschitz embeddings of Riemannian manifolds with bounded Ricci curvature into low-dimensional Euclidean space.
- **Audit Criteria**: Nash embedding theorem vs. bi-Lipschitz finite-dimensional bounds analyzed.
- **Statement**:
  Let $(M, g)$ be a smooth, compact $m$-dimensional Riemannian manifold with geodesic distance $d_g$, diameter $\Delta$, and Ricci curvature lower bound $\text{Ric} \ge -K g$ for $K \ge 0$.
  1. **(a)** Contrast the Nash Isometric Embedding Theorem (which guarantees a smooth embedding into $\mathbb{R}^N$ with $N = O(m^2)$ where lengths of intrinsic curves are preserved) with bi-Lipschitz embeddings where extrinsic chord distances $\|f(x) - f(y)\|_2$ must approximate the geodesic distance $d_g(x, y)$ for all pairs.
  2. **(b)** By the Bishop-Gromov volume comparison theorem, the geodesic metric space $(M, d_g)$ has doubling dimension $\text{ddim} \le C(m, K \Delta^2)$. State Assouad's Embedding Theorem: for any metric space with doubling dimension $D$ and any $\alpha \in (0, 1)$, the "snowflaked" metric $(M, d_g^\alpha)$ embeds bi-Lipschitzly into $\mathbb{R}^N$ with $N = O(D)$.
  3. **(c)** Explain why Assouad's theorem requires $\alpha < 1$ and cannot achieve $\alpha = 1$ in general, citing the topological obstruction of manifolds (e.g., the Heisenberg group metric space).

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
On a circle $\mathbb{S}^1$, the geodesic distance between antipodal points is $\pi R$, but the maximum chord distance in any Euclidean embedding is $2 R$, incurring distortion at least $\pi / 2 \approx 1.57$. For Riemannian manifolds, local flatness ensures distortion 1 as $d_g \to 0$, but global curvature creates topological bottlenecks.
</details>
