# Spectral Graph Theory,Topological Graph Invariants, and Geometric Layouts

## 1. Foundational Overview & Connection to Theory of Algorithms

Spectral Graph Theory studies the interplay between the combinatorial topology of a graph $G = (V, E, w)$ and the algebraic spectrum (eigenvalues and eigenvectors) of matrices associated with $G$, most notably the unnormalized and normalized graph Laplacians. Within the broader architecture of the Theory of Algorithms, spectral methods bridge **continuous optimization** (Rayleigh quotients, semidefinite relaxations, and interior-point Laplacian solvers) and **discrete combinatorics** (graph cuts, expansion, planarity obstructions, and metric embeddings).

A second, closely coupled algorithmic pillar is **geometric graph layout and physical simulation**: embedding an abstract graph into $\mathbb{R}^d$ so as to minimize quadratic spring energy (Hall's spectral layout) or balance spring attractions against $N$-body electrostatic repulsions via hierarchical spatial decompositions (**Barnes–Hut octrees**). Together, these tools underpin spectral partitioning, nearly-linear-time Laplacian solvers, topological planarity testing via the **Colin de Verdière invariant** $\mu(G)$, and large-scale network layout algorithms.

---

## 2. Mathematical Foundations & Formal Definitions

Let $G = (V, E, w)$ be an undirected weighted graph with $n = |V|$ vertices, $m = |E|$ edges, and non-negative edge weights $w: E \to \mathbb{R}_{>0}$.

### 2.1 Incidence, Adjacency, and Laplacian Operators

- **Weighted Adjacency Matrix** $A \in \mathbb{R}^{n \times n}$: $A_{uv} = w_{uv}$ if $\{u,v\} \in E$, and $0$ otherwise.
- **Degree Matrix** $D \in \mathbb{R}^{n \times n}$: Diagonal matrix with $D_{uu} = d_u = \sum_{v \in V} w_{uv}$.
- **Signed Edge-Vertex Incidence Matrix** $B \in \mathbb{R}^{m \times n}$: After assigning an arbitrary orientation to each edge $e = (u,v) \in E$, set $B_{e,u} = +\sqrt{w_e}$, $B_{e,v} = -\sqrt{w_e}$, and $B_{e,z} = 0$ for $z \notin \{u,v\}$.
- **Unnormalized Graph Laplacian** $L \in \mathbb{R}^{n \times n}$:
  $$L = D - A = B^T B$$
- **Symmetric Normalized Graph Laplacian** $\mathcal{L} \in \mathbb{R}^{n \times n}$ (for graphs without isolated vertices):
  $$\mathcal{L} = D^{-1/2} L D^{-1/2} = I - D^{-1/2} A D^{-1/2}$$

### 2.2 The Laplacian Quadratic Form (Dirichlet Energy)

For any vector $x \in \mathbb{R}^n$ (or more generally a $d$-dimensional vertex embedding $X = [x_1, \dots, x_n]^T \in \mathbb{R}^{n \times d}$), the Laplacian quadratic form measures the weighted Dirichlet energy across edges:

$$x^T L x = x^T B^T B x = \|Bx\|_2^2 = \sum_{\{u,v\} \in E} w_{uv} (x_u - x_v)^2$$

Because $x^T L x \ge 0$ for all $x \in \mathbb{R}^n$, $L$ is symmetric positive semidefinite ($L \succeq 0$) with real eigenvalues ordered as:
$$0 = \lambda_1(L) \le \lambda_2(L) \le \dots \le \lambda_n(L)$$
The constant vector $\mathbf{1} = (1, 1, \dots, 1)^T$ always satisfies $L\mathbf{1} = 0$. The multiplicity of $0$ as an eigenvalue of $L$ equals the number of connected components of $G$.

### 2.3 Conductance and the Cheeger Constant

For a non-empty proper vertex subset $S \subset V$ ($0 < |S| < n$), define the cut weight $\partial(S) = \sum_{u \in S, v \notin S} w_{uv}$ and the volume $\text{vol}(S) = \sum_{u \in S} d_u$. The **conductance** of $S$ and the **Cheeger constant** $\phi(G)$ are:

$$\phi(S) = \frac{\partial(S)}{\min(\text{vol}(S), \text{vol}(V \setminus S))}, \qquad \phi(G) = \min_{\emptyset \subsetneq S \subsetneq V} \phi(S)$$

For a $d$-regular unweighted graph, $\text{vol}(S) = d|S|$, and one also defines edge expansion $h(G) = \min_{0 < |S| \le n/2} \frac{|\partial(S)|}{|S|} = d \cdot \phi(G)$.

---

## 3. Core Algorithms, Theorems & Complete Proofs

### 3.1 Courant–Fischer Min-Max Theorem and the Fiedler Value

**Theorem 3.1 (Courant–Fischer Min-Max Characterization).** Let $L \in \mathbb{R}^{n \times n}$ be a symmetric matrix with eigenvalues $\lambda_1 \le \lambda_2 \le \dots \le \lambda_n$. Then for every $1 \le k \le n$:
$$\lambda_k = \min_{\substack{U \subseteq \mathbb{R}^n \\ \dim(U) = k}} \max_{\substack{x \in U \\ x \ne 0}} \frac{x^T L x}{x^T x} = \max_{\substack{W \subseteq \mathbb{R}^n \\ \dim(W) = n - k + 1}} \min_{\substack{x \in W \\ x \ne 0}} \frac{x^T L x}{x^T x}$$

In particular, since $v_1 = \frac{1}{\sqrt{n}}\mathbf{1}$ spans the $\lambda_1 = 0$ eigenspace on a connected graph, the **algebraic connectivity (Fiedler value)** $\lambda_2(L)$ satisfies:
$$\lambda_2(L) = \min_{\substack{x \in \mathbb{R}^n \setminus \{0\} \\ \langle x, \mathbf{1} \rangle = 0}} \frac{\sum_{\{u,v\} \in E} w_{uv}(x_u - x_v)^2}{\sum_{u \in V} x_u^2}$$

**Hall's Spectral Layout (1970):** Finding an orthogonal $k$-dimensional geometric layout $X = [y_1, \dots, y_k] \in \mathbb{R}^{n \times k}$ minimizing the spring energy $\mathcal{E}(X) = \text{Tr}(X^T L X) = \sum_{\{u,v\}\in E} w_{uv} \|x_u - x_v\|_2^2$ subject to $X^T \mathbf{1} = 0$ and $X^T X = I_k$ is solved exactly by taking the columns $y_1, \dots, y_k$ to be the unit eigenvectors of $L$ corresponding to $\lambda_2, \lambda_3, \dots, \lambda_{k+1}$, yielding minimum energy $\sum_{j=2}^{k+1} \lambda_j$.

---

### 3.2 The Discrete Poincaré Inequality (With Exact $1/n$ Normalization)

A common pitfall in spectral geometry is omitting the normalization factor $1/n$ when converting from centered vertex norms $\sum_u \|x_u\|^2$ to all-pairs squared distances $\sum_{u < v} \|x_u - x_v\|^2$. We state and prove the exact identity.

**Theorem 3.2 (Discrete Poincaré Inequality on Graphs).** Let $G = (V, E)$ be an unweighted graph on $n = |V|$ vertices with unnormalized Laplacian $L$ and algebraic connectivity $\lambda_2(L) > 0$. Then for every vector assignment $x_1, \dots, x_n \in \mathbb{R}^d$:
$$\sum_{\{u,v\} \in E} \|x_u - x_v\|_2^2 \ge \frac{\lambda_2(L)}{n} \sum_{1 \le u < v \le n} \|x_u - x_v\|_2^2$$
Moreover, this inequality is **tight**: equality holds whenever each coordinate of $x$ lies in the $\lambda_2(L)$-eigenspace of $L$.

*Proof.* By linearity across the $d$ coordinates of $\mathbb{R}^d$, it suffices to prove the scalar case $d = 1$ for $x \in \mathbb{R}^n$. Both sides of the inequality are invariant under shifting $x$ by any scalar multiple of $\mathbf{1}$, so we may assume without loss of generality that $x$ is centered: $\sum_{u \in V} x_u = \langle x, \mathbf{1} \rangle = 0$.

First, we expand the all-pairs sum of squared differences (which is the quadratic form of the complete graph Laplacian $L_{K_n} = n I_n - \mathbf{1}\mathbf{1}^T$):
$$\sum_{1 \le u < v \le n} (x_u - x_v)^2 = \frac{1}{2} \sum_{u \in V} \sum_{v \in V} (x_u^2 - 2x_u x_v + x_v^2) = n \sum_{u \in V} x_u^2 - \left(\sum_{u \in V} x_u\right)^2 = n \|x\|_2^2$$
where the second term vanishes because $\sum_{u \in V} x_u = 0$.

Second, because $\langle x, \mathbf{1} \rangle = 0$, the Courant–Fischer variational characterization of $\lambda_2(L)$ implies:
$$\sum_{\{u,v\} \in E} (x_u - x_v)^2 = x^T L x \ge \lambda_2(L) \|x\|_2^2$$
Substituting $\|x\|_2^2 = \frac{1}{n} \sum_{1 \le u < v \le n} (x_u - x_v)^2$ yields:
$$\sum_{\{u,v\} \in E} (x_u - x_v)^2 \ge \frac{\lambda_2(L)}{n} \sum_{1 \le u < v \le n} (x_u - x_v)^2 \qquad \blacksquare$$

> [!IMPORTANT]
> **Why the $1/n$ factor is mandatory:** In the complete graph $K_n$, $\lambda_2(L_{K_n}) = n$, so $\frac{\lambda_2(L_{K_n})}{n} = 1$, and both sides are identically equal. Omitting the $1/n$ factor would falsely assert $\sum_{E} \|x_u - x_v\|^2 \ge n \sum_{u<v} \|x_u - x_v\|^2$, violating conservation of energy by a factor of $n$.

---

### 3.3 Cheeger's Inequality and Spectral Sweep-Cut Partitioning

Let $\lambda_2 = \lambda_2(\mathcal{L})$ denote the second smallest eigenvalue of the **normalized Laplacian** $\mathcal{L} = I - D^{-1/2} A D^{-1/2}$.

**Theorem 3.3 (Discrete Cheeger Inequality — Alon & Milman 1985; Sinclair & Jerrum 1989; Chung 1997).** For any connected weighted graph $G = (V, E, w)$:
$$\frac{\lambda_2(\mathcal{L})}{2} \le \phi(G) \le \sqrt{2 \lambda_2(\mathcal{L})}$$
Furthermore, ordering the vertices by their coordinates in $f = D^{-1/2} v_2$ (where $\mathcal{L} v_2 = \lambda_2 v_2$) and evaluating the $n-1$ prefix sweep cuts $S_i = \{v_{(1)}, \dots, v_{(i)}\}$ produces a cut $S_{i^*}$ satisfying $\phi(S_{i^*}) \le \sqrt{2\lambda_2(\mathcal{L})}$ in $O(m + n \log n)$ time after eigenvector computation.

*Proof.*
**Part 1 (Lower Bound $\phi(G) \ge \lambda_2(\mathcal{L})/2$):**
By Courant–Fischer applied to $\mathcal{L}$ with substitution $y = D^{-1/2} z$:
$$\lambda_2(\mathcal{L}) = \min_{\substack{y \ne 0 \\ \langle y, D\mathbf{1} \rangle = 0}} \frac{y^T L y}{y^T D y} = \min_{\substack{y \ne 0 \\ \sum_u d_u y_u = 0}} \frac{\sum_{\{u,v\} \in E} w_{uv}(y_u - y_v)^2}{\sum_{u \in V} d_u y_u^2}$$
Let $S \subset V$ achieve $\phi(G)$ with $0 < \text{vol}(S) \le \text{vol}(V)/2$, and let $\bar{S} = V \setminus S$. Define the test vector $y \in \mathbb{R}^n$:
$$y_u = \begin{cases} \frac{1}{\text{vol}(S)} & \text{if } u \in S, \\ -\frac{1}{\text{vol}(\bar{S})} & \text{if } u \in \bar{S}. \end{cases}$$
Clearly $\sum_{u \in V} d_u y_u = \frac{\text{vol}(S)}{\text{vol}(S)} - \frac{\text{vol}(\bar{S})}{\text{vol}(\bar{S})} = 0$. For the numerator, $(y_u - y_v)^2$ is non-zero only on edges crossing the cut $E(S, \bar{S})$:
$$y^T L y = \partial(S) \left(\frac{1}{\text{vol}(S)} + \frac{1}{\text{vol}(\bar{S})}\right)^2$$
For the denominator:
$$y^T D y = \text{vol}(S) \frac{1}{\text{vol}(S)^2} + \text{vol}(\bar{S}) \frac{1}{\text{vol}(\bar{S})^2} = \frac{1}{\text{vol}(S)} + \frac{1}{\text{vol}(\bar{S})}$$
Thus:
$$\lambda_2(\mathcal{L}) \le \frac{y^T L y}{y^T D y} = \partial(S) \left(\frac{1}{\text{vol}(S)} + \frac{1}{\text{vol}(\bar{S})}\right) \le \frac{2 \partial(S)}{\text{vol}(S)} = 2\phi(G) \implies \phi(G) \ge \frac{\lambda_2(\mathcal{L})}{2}$$

**Part 2 (Upper Bound $\phi(G) \le \sqrt{2\lambda_2(\mathcal{L})}$ via Sweep Cuts):**
Let $y = D^{-1/2} v_2$ be the generalized eigenvector satisfying $\sum_u d_u y_u = 0$ and $\frac{y^T L y}{y^T D y} = \lambda_2(\mathcal{L})$. Order the vertices $v_1, \dots, v_n$ such that $y_{v_1} \ge y_{v_2} \ge \dots \ge y_{v_n}$, and let $r$ be the median index where $\sum_{i=1}^{r-1} d_{v_i} < \text{vol}(V)/2$ and $\sum_{i=1}^r d_{v_i} \ge \text{vol}(V)/2$. Setting $z = y - y_{v_r}\mathbf{1}$, we have $z^T L z = y^T L y$ and $z^T D z = y^T D y + y_{v_r}^2 \text{vol}(V) \ge y^T D y$, so $\frac{z^T L z}{z^T D z} \le \lambda_2(\mathcal{L})$.
Define positive and negative parts $z^+_u = \max(z_u, 0)$ and $z^-_u = \max(-z_u, 0)$. Since $(z_u - z_v)^2 \ge (z^+_u - z^+_v)^2 + (z^-_u - z^-_v)^2$, at least one of $g \in \{z^+, z^-\}$ (supported on at most half the volume of $G$) satisfies $R(g) = \frac{g^T L g}{g^T D g} \le \lambda_2(\mathcal{L})$.
Assume without loss of generality $g = z^+$, supported on $S_+ = \{v_1, \dots, v_{r-1}\}$ with $\text{vol}(S_+) \le \text{vol}(V)/2$, and normalize so $g_{v_1}^2 = 1$. By the Cauchy–Schwarz inequality and the triangle inequality:
$$\left(\sum_{\{u,v\} \in E} w_{uv} |g_u^2 - g_v^2|\right)^2 = \left(\sum_{\{u,v\} \in E} w_{uv} |g_u - g_v|(g_u + g_v)\right)^2 \le \left(\sum_{\{u,v\} \in E} w_{uv}(g_u - g_v)^2\right) \left(\sum_{\{u,v\} \in E} w_{uv}(g_u + g_v)^2\right)$$
Using $(g_u + g_v)^2 \le 2(g_u^2 + g_v^2)$, the second factor is bounded by $2 \sum_{\{u,v\}\in E} w_{uv}(g_u^2 + g_v^2) = 2 \sum_{u \in V} d_u g_u^2 = 2 g^T D g$. On the other hand, writing $|g_u^2 - g_v^2|$ as a telescoping sum over the threshold cuts $S_i = \{v_1, \dots, v_i\}$ for $1 \le i < r$ (where $\partial(S_i) \ge \phi_{\text{sweep}} \cdot \text{vol}(S_i)$):
$$\sum_{\{u,v\} \in E} w_{uv} |g_u^2 - g_v^2| = \sum_{i=1}^{r-1} (g_{v_i}^2 - g_{v_{i+1}}^2) \partial(S_i) \ge \phi_{\text{sweep}} \sum_{i=1}^{r-1} (g_{v_i}^2 - g_{v_{i+1}}^2) \text{vol}(S_i) = \phi_{\text{sweep}} \sum_{i=1}^{r-1} d_{v_i} g_{v_i}^2 = \phi_{\text{sweep}} (g^T D g)$$
Combining both inequalities gives:
$$\phi_{\text{sweep}}^2 (g^T D g)^2 \le (g^T L g)(2 g^T D g) \implies \phi(G) \le \phi_{\text{sweep}} \le \sqrt{2 \frac{g^T L g}{g^T D g}} \le \sqrt{2 \lambda_2(\mathcal{L})} \qquad \blacksquare$$

---

### 3.4 The Colin de Verdière Spectral Invariant $\mu(G)$ and Planarity

In 1990, Yves Colin de Verdière introduced a minor-monotone spectral graph invariant $\mu(G)$ characterizing planarity and topological embeddability via generalized Schrödinger operators.

**Definition 3.4 (Colin de Verdière Matrix and Invariant $\mu(G)$).** Let $G = (V, E)$ be a connected undirected graph on $V = \{1, \dots, n\}$. A symmetric real matrix $M \in \mathbb{R}^{n \times n}$ is a **Colin de Verdière matrix** for $G$ if it satisfies four axioms:
1. **Negative Off-Diagonal Support on Edges:** For all $i \ne j$, $M_{ij} < 0$ if $\{i,j\} \in E$, and $M_{ij} = 0$ if $\{i,j\} \notin E$.
2. **Unrestricted Diagonal:** The diagonal entries $M_{ii} \in \mathbb{R}$ may take any real values (positive, zero, or negative).
3. **Exactly One Negative Eigenvalue:** $M$ has **strictly one negative eigenvalue** $\lambda_1(M) < 0$ (counted with multiplicity), so $0 = \lambda_2(M) = \dots = \lambda_{k+1}(M) < \lambda_{k+2}(M) \le \dots \le \lambda_n(M)$ where $k = \text{corank}(M) = \dim \ker(M)$.
4. **Strong Arnold Property (SAP):** There exists no non-zero symmetric matrix $X \in \mathbb{R}^{n \times n}$ such that $MX = 0$ and $X_{ij} = 0$ whenever $i = j$ or $\{i,j\} \in E$. (Geometrically, the manifold of matrices with the same off-diagonal zero pattern intersects the manifold of matrices of corank $k$ transversally at $M$.)

The **Colin de Verdière invariant** $\mu(G)$ is the maximum corank among all valid Colin de Verdière matrices for $G$:
$$\mu(G) = \max \{ \text{corank}(M) : M \text{ satisfies Conditions 1–4 for } G \}$$

**Theorem 3.5 (Colin de Verdière 1990; Robertson, Seymour & Thomas 1993; Lovász & Schrijver 1998).** The invariant $\mu(G)$ is minor-monotone (if $H$ is a minor of $G$, then $\mu(H) \le \mu(G)$) and characterizes topological graph families as follows:
- $\mu(G) \le 1 \iff G$ is a disjoint union of paths (linear forest).
- $\mu(G) \le 2 \iff G$ is outerplanar.
- $\mu(G) \le 3 \iff G$ is **planar** (equivalently, $G$ excludes $K_5$ and $K_{3,3}$ as minors).
- $\mu(G) \le 4 \iff G$ is **linklessly embeddable** in $\mathbb{R}^3$.

#### Exact Spectral Proof that $\mu(K_{3,3}) = 4$

To prove via Colin de Verdière's theorem that the complete bipartite utility graph $K_{3,3}$ is non-planar, we must construct a valid Colin de Verdière matrix $M$ for $K_{3,3}$ with **1 negative eigenvalue** and **corank 4**.

> [!WARNING]
> **Critical Spectral Audit Note (Fixing the Laplacian Diagonal Trap):**
> Suppose one naively defines $M_{\text{bad}} = \begin{pmatrix} 3I_3 & -J_3 \\ -J_3 & 3I_3 \end{pmatrix}$, where $J_3 = \mathbf{1}_3 \mathbf{1}_3^T$ is the $3 \times 3$ all-ones matrix. Because every vertex in $K_{3,3}$ has degree $3$, $M_{\text{bad}} = D - A = L_{K_{3,3}}$ is simply the **unnormalized graph Laplacian** of $K_{3,3}$!
> Its quadratic form is $x^T M_{\text{bad}} x = \sum_{\{u,v\} \in E} (x_u - x_v)^2 \ge 0$, which is **positive semidefinite**. Specifically, the eigenvalues of $M_{\text{bad}}$ are:
> $$\text{spec}(M_{\text{bad}}) = \{0, 3, 3, 3, 3, 6\}$$
> Thus $M_{\text{bad}}$ has **zero negative eigenvalues** and **corank $1$** (not corank $4$!), completely violating Condition 3 of Definition 3.4.

**Theorem 3.6 (Exact Construction Proving $\mu(K_{3,3}) = 4$).** Order the vertices of $K_{3,3}$ by its two bipartition classes $A = \{1,2,3\}$ and $B = \{4,5,6\}$, and set all diagonal entries $M_{ii} = 0$ and all edge entries $M_{ij} = -1$:
$$M = \begin{pmatrix} 0_3 & -J_3 \\ -J_3 & 0_3 \end{pmatrix} \in \mathbb{R}^{6 \times 6}$$
Then $M$ is a valid Colin de Verdière matrix for $K_{3,3}$ with spectrum $\{-3, 0, 0, 0, 0, 3\}$, possessing **1 negative eigenvalue** ($\lambda_1 = -3$) and **corank $4$**, proving $\mu(K_{3,3}) = 4 > 3$ and hence non-planarity.

*Proof.*
1. **Off-Diagonal Pattern (Condition 1 & 2):** For $i \in A, j \in B$, $M_{ij} = -1 < 0$; for non-edges $(i \ne j$ within $A$ or within $B)$, $M_{ij} = 0$; on the diagonal, $M_{ii} = 0 \in \mathbb{R}$.
2. **Exact Eigenvalue Spectrum (Condition 3):** The $3 \times 3$ all-ones matrix $J_3 = \mathbf{1}_3 \mathbf{1}_3^T$ has rank $1$ with eigenvalues $\{3, 0, 0\}$. Let $u_1 = \frac{1}{\sqrt{3}}(1,1,1)^T$ be the eigenvector of $J_3$ with eigenvalue $3$, and let $\{u_2, u_3\} \subset \mathbb{R}^3$ be an orthonormal basis for $\ker(J_3) = \{z \in \mathbb{R}^3 : z_1 + z_2 + z_3 = 0\}$. Then in $\mathbb{R}^6$:
   - The vector $v_- = \frac{1}{\sqrt{2}} \begin{pmatrix} u_1 \\ u_1 \end{pmatrix}$ satisfies $M v_- = \frac{1}{\sqrt{2}} \begin{pmatrix} -J_3 u_1 \\ -J_3 u_1 \end{pmatrix} = -3 v_-$, giving the **unique negative eigenvalue $\lambda_1 = -3$**.
   - The vector $v_+ = \frac{1}{\sqrt{2}} \begin{pmatrix} u_1 \\ -u_1 \end{pmatrix}$ satisfies $M v_+ = \frac{1}{\sqrt{2}} \begin{pmatrix} J_3 u_1 \\ -J_3 u_1 \end{pmatrix} = +3 v_+$, giving $\lambda_6 = +3$.
   - The four orthonormal vectors $\begin{pmatrix} u_2 \\ 0 \end{pmatrix}, \begin{pmatrix} u_3 \\ 0 \end{pmatrix}, \begin{pmatrix} 0 \\ u_2 \end{pmatrix}, \begin{pmatrix} 0 \\ u_3 \end{pmatrix}$ span $\ker(M)$, because $J_3 u_2 = J_3 u_3 = 0$.
   Hence $\text{spec}(M) = \{-3, 0, 0, 0, 0, 3\}$, so $M$ has **1 negative eigenvalue** and $\text{corank}(M) = 4$.
3. **Strong Arnold Property (Condition 4):** Suppose $X = \begin{pmatrix} X_{AA} & X_{AB} \\ X_{AB}^T & X_{BB} \end{pmatrix}$ is symmetric with $X_{ij} = 0$ on the diagonal and on all edges of $K_{3,3}$. Since every pair $(i,j) \in A \times B$ is an edge, $X_{AB} = 0_3$. Moreover, $X_{AA}$ and $X_{BB}$ have zero diagonals. The condition $MX = 0$ expands to:
   $$\begin{pmatrix} 0 & -J_3 \\ -J_3 & 0 \end{pmatrix} \begin{pmatrix} X_{AA} & 0 \\ 0 & X_{BB} \end{pmatrix} = \begin{pmatrix} 0 & -J_3 X_{BB} \\ -J_3 X_{AA} & 0 \end{pmatrix} = 0 \implies J_3 X_{AA} = 0 \text{ and } J_3 X_{BB} = 0$$
   Thus every row and column of the symmetric $3 \times 3$ zero-diagonal matrix $X_{AA}$ sums to $0$:
   $$\begin{pmatrix} 0 & a & b \\ a & 0 & c \\ b & c & 0 \end{pmatrix} \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix} = \begin{pmatrix} a+b \\ a+c \\ b+c \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix} \implies a = b = c = 0$$
   Similarly $X_{BB} = 0_3$, so $X = 0$. Thus $M$ satisfies the Strong Arnold Property.
4. **Upper Bound $\mu(K_{3,3}) \le 4$:** For any connected graph $G$ on $n \ge 2$ vertices that is not a single vertex, any Colin de Verdière matrix has at least one negative eigenvalue ($\lambda_1 < 0$) and is non-zero, and because $K_{3,3}$ has a vertex whose removal leaves a connected graph with edges, $\mu(K_{3,3}) \le n - 2 = 6 - 2 = 4$. Therefore $\mu(K_{3,3}) = 4$. $\blacksquare$

---

### 3.5 Barnes–Hut $O(N \log N)$ Octree Multipole Approximation

Spectral layouts minimize purely attractive quadratic springs $x^T L x$, which can cluster dense subgraphs too tightly. Force-directed layouts (Fruchterman–Reingold, Kamada–Kawai) augment spring attractions with all-pairs Coulomb repulsions:
$$F_{\text{rep}}(u) = \sum_{v \ne u} \frac{C_{\text{rep}} (x_u - x_v)}{\|x_u - x_v\|_2^3}$$
Evaluating this sum directly across all $\binom{N}{2}$ vertex pairs requires $\Theta(N^2)$ operations per time step.

**The Barnes–Hut Algorithm (Barnes & Hut, *Nature* 1986):**
1. **Hierarchical Spatial Partitioning:** Enclose all $N$ vertices in a root bounding box $B_0 \subset \mathbb{R}^3$ of side length $s_0$. Recursively subdivide any cubic cell containing more than $1$ vertex into $2^3 = 8$ congruent child octants (or $2^2 = 4$ quadrants in $\mathbb{R}^2$) until every non-empty leaf contains a single vertex (assuming distinct positions with bounded aspect ratio).
2. **Monopole Center-of-Mass Aggregation:** In a single bottom-up post-order traversal of the octree $T$, compute for each internal node $c \in T$ its total mass $M_c = \sum_{v \in c} m_v$ and center of mass $\mathbf{r}_c = \frac{1}{M_c} \sum_{v \in c} m_v \mathbf{x}_v$.
3. **Multipole Acceptance Criterion (MAC):** To compute the net repulsive force on vertex $u$, traverse $T$ top-down starting at the root. For a visited octree cell $c$ of side length $s_c$ whose center of mass is at distance $d(u, c) = \|\mathbf{x}_u - \mathbf{r}_c\|_2$ from $u$:
   - If $c$ is a leaf ($c \ne u$) or satisfies the opening angle threshold:
     $$\frac{s_c}{d(u, c)} < \theta \qquad (\text{typically } \theta \in (0, 1], \text{ e.g., } \theta = 0.5)$$
     approximate the entire subtree of $c$ as a single point charge of mass $M_c$ at $\mathbf{r}_c$ in $O(1)$ time.
   - Otherwise ($s_c / d(u,c) \ge \theta$), recursively visit the non-empty children of $c$.

**Theorem 3.7 (Barnes–Hut Complexity and Multipole Error).** For $N$ particles distributed with bounded spatial aspect ratio (so octree depth is $h = O(\log N)$) and opening threshold $\theta \in (0, 1)$, constructing the octree and evaluating all $N$ approximate repulsive forces takes **$O(N \log N)$** time per step, with relative quadrupole truncation error $O(\theta^2)$ per cell interaction.

*Proof.* At each depth level $\ell \in \{0, 1, \dots, h\}$ of the octree, the cells have side length $s_\ell = s_0 2^{-\ell}$. A cell $c$ at depth $\ell$ is subdivided only if its parent failed the MAC criterion, meaning $d(u, \text{parent}(c)) \le \frac{s_{\ell-1}}{\theta} = \frac{2 s_\ell}{\theta}$. Because cells at depth $\ell$ are disjoint cubes of volume $s_\ell^3$ packed inside a ball of radius $R_\ell = \frac{2s_\ell}{\theta} + \sqrt{3}s_\ell$ around $\mathbf{x}_u$, the volume packing ratio bounds the number of visited nodes at depth $\ell$ by:
$$N_\ell \le \frac{\frac{4}{3}\pi (2/\theta + \sqrt{3})^3 s_\ell^3}{s_\ell^3} = O(\theta^{-3})$$
Summing over $h = O(\log N)$ levels gives $O(\theta^{-3} \log N)$ cell interactions per vertex $u$, and $O(\theta^{-3} N \log N) = O(N \log N)$ total work for fixed $\theta > 0$. By Taylor expanding the potential $\Phi(\mathbf{x}_u - \mathbf{x}_v)$ around $\mathbf{r}_c = \frac{1}{M_c}\sum_{v \in c} m_v \mathbf{x}_v$, the dipole moment $\sum_{v \in c} m_v (\mathbf{x}_v - \mathbf{r}_c) = 0$ vanishes identically by definition of center of mass, so the leading truncation error is the quadrupole term of order $O((s_c / d)^2) = O(\theta^2)$. $\blacksquare$

---

## 4. Complexity Guarantees, Limitations & Lower Bounds

| Algorithmic Problem | Method / Paradigm | Time Complexity | Approximation / Optimality Guarantee |
| :--- | :--- | :--- | :--- |
| **Fiedler Vector / Spectral Layout** | Lanczos / Spielman–Teng SDD Solver | $\tilde{O}(m)$ | Exact minimizer of $x^T L x$ over $x \perp \mathbf{1}, \lVert x \rVert_2=1$ |
| **Sparsest Cut / Conductance $\phi(G)$** | Spectral Sweep Cut (Cheeger) | $\tilde{O}(m + n \log n)$ | $\phi(G) \le \phi_{\text{sweep}} \le \sqrt{2\lambda_2(\mathcal{L})} \le 2\sqrt{\phi(G)}$ |
| **Sparsest Cut (Worst-Case Polytime)** | Arora–Rao–Vazirani (ARV 2009) SDP | $\tilde{O}(n^2)$ to $\text{poly}(n)$ | $O(\sqrt{\log n})$-approximation |
| **All-Pairs $N$-Body Repulsion** | Exact Pairwise Summation | $\Theta(N^2)$ | Exact |
| **Hierarchical $N$-Body Repulsion** | Barnes–Hut Octree ($\theta > 0$) | $O(\theta^{-3} N \log N)$ | $O(\theta^2)$ relative quadrupole error |
| **Fast Multipole Method (FMM)** | Greengard–Rokhlin Spherical Harmonics | $O(N \log^2(1/\epsilon))$ | $\epsilon$ arbitrary precision |

### Fundamental Limitations
1. **Tightness of Cheeger's Quadratic Loss:** On the unweighted cycle $C_n$, $\phi(C_n) = \frac{2}{n/2} = \frac{4}{n}$, whereas $\lambda_2(\mathcal{L}_{C_n}) = 1 - \cos(2\pi/n) = \Theta(1/n^2)$, so $\sqrt{2\lambda_2} = \Theta(1/n) = \Theta(\phi(C_n))$. Conversely, on the hypercube $Q_d$ ($n = 2^d$), $\phi(Q_d) = \frac{1}{d}$ and $\lambda_2(\mathcal{L}_{Q_d}) = \frac{2}{d}$, so $\frac{\lambda_2}{2} = \phi(Q_d)$. Thus both endpoints of Cheeger's inequality are asymptotically unimprovable.
2. **Small-Set Expansion & Unique Games Barrier:** Approximating conductance $\phi(G)$ within any constant factor is Small-Set Expansion hard and Unique Games hard (Raghavendra & Steurer, *STOC* 2010).

---

## 5. Mastery Checklist & Canonical References

### Mastery Checklist
- [ ] Derive $L = B^T B$ and prove $\dim \ker(L)$ equals the number of connected components of $G$.
- [ ] State and apply the Courant–Fischer Min-Max Theorem to both $L$ and $\mathcal{L}$.
- [ ] Prove the Discrete Poincaré Inequality with the exact $\frac{\lambda_2(L)}{n}$ factor and verify tightness on $K_n$.
- [ ] Prove both sides of Cheeger's Inequality $\frac{\lambda_2(\mathcal{L})}{2} \le \phi(G) \le \sqrt{2\lambda_2(\mathcal{L})}$ and implement the sweep-cut algorithm.
- [ ] Verify all four conditions of the Colin de Verdière matrix for $K_{3,3}$, explaining why diagonal $0$ yields spectrum $\{-3, 0, 0, 0, 0, 3\}$ whereas diagonal $3I_3$ fails.
- [ ] Analyze the $O(\theta^{-3} N \log N)$ complexity and vanishing dipole moment in Barnes–Hut octrees.

### Canonical References
- **Chung, F. R. K.** (1997). *Spectral Graph Theory*. CBMS Regional Conference Series in Mathematics, Vol. 92, American Mathematical Society.
- **Spielman, D. A.** (2019). *Spectral and Algebraic Graph Theory*. Yale University Lecture Notes / Monograph.
- **Alon, N., & Milman, V. D.** (1985). $\lambda_1$, isoperimetric inequalities for graphs, and superconcentrators. *Journal of Combinatorial Theory, Series B*, 38(1), 73–88.
- **Colin de Verdière, Y.** (1990). Sur un nouvel invariant des graphes et un critère de planarité. *Journal of Combinatorial Theory, Series B*, 50(1), 11–45. (English translation by F. Goldberg, 2017).
- **van der Holst, H., Lovász, L., & Schrijver, A.** (1999). The Colin de Verdière graph parameter. In *Graph Theory and Combinatorial Biology* (Bolyai Soc. Math. Stud., Vol. 7, pp. 29–85).
- **Hall, K. M.** (1970). An $r$-dimensional quadratic placement algorithm. *Management Science*, 17(3), 219–229.
- **Barnes, J., & Hut, P.** (1986). A hierarchical $O(N \log N)$ force-calculation algorithm. *Nature*, 324(6096), 446–449.

---

## 6. Graded Exercises (Levels 0–5)

### Exercise 1 (Level 0 — Warmup: Incidence Factorization & Connected Components)
Let $G = (V, E, w)$ be an undirected weighted graph with signed incidence matrix $B \in \mathbb{R}^{m \times n}$ and Laplacian $L = D - A$.
1. Prove algebraically that $L = B^T B$ and deduce that $x^T L x = \sum_{\{u,v\} \in E} w_{uv}(x_u - x_v)^2$.
2. Prove that $\dim \ker(L)$ equals the number of connected components $c(G)$ of $G$.

<details>
<summary><strong>Solution to Exercise 1</strong></summary>

1. For each edge $e = (u,v) \in E$, the row $b_e^T$ of $B$ has non-zero entries $B_{e,u} = \sqrt{w_e}$ and $B_{e,v} = -\sqrt{w_e}$. Thus:
   $$B^T B = \sum_{e \in E} b_e b_e^T$$
   For any $i \ne j$, $(B^T B)_{ij} = \sum_{e \in E} B_{e,i} B_{e,j}$, which equals $-\sqrt{w_e}\sqrt{w_e} = -w_{ij} = -A_{ij}$ if $\{i,j\} \in E$, and $0$ otherwise. For $i = j$, $(B^T B)_{ii} = \sum_{e \ni i} (\pm \sqrt{w_e})^2 = \sum_{j \sim i} w_{ij} = d_i = D_{ii}$. Therefore $B^T B = D - A = L$. Consequently:
   $$x^T L x = x^T B^T B x = \|Bx\|_2^2 = \sum_{e=(u,v) \in E} (b_e^T x)^2 = \sum_{\{u,v\} \in E} w_{uv}(x_u - x_v)^2$$

2. Since $L = B^T B$, we have $Lx = 0 \iff x^T L x = \|Bx\|_2^2 = 0 \iff \sum_{\{u,v\} \in E} w_{uv}(x_u - x_v)^2 = 0$. Since $w_{uv} > 0$ for every edge $\{u,v\} \in E$, this holds if and only if $x_u = x_v$ for every edge $\{u,v\} \in E$. By induction on path length, $x_u = x_v$ whenever $u$ and $v$ belong to the same connected component $C_r \subseteq V$. Thus $x \in \ker(L)$ if and only if $x$ is constant on each connected component $C_1, \dots, C_{c(G)}$. The indicator vectors $\mathbf{1}_{C_1}, \dots, \mathbf{1}_{C_{c(G)}}$ are mutually orthogonal and span $\ker(L)$, so $\dim \ker(L) = c(G)$. $\blacksquare$
</details>

---

### Exercise 2 (Level 1 — Foundational: Exact Spectra of $K_n$, $K_{p,q}$, and $C_n$)
Compute the complete unnormalized Laplacian eigenvalue spectra (with multiplicities) for:
1. The complete graph $K_n$.
2. The complete bipartite graph $K_{p,q}$.
3. The cycle graph $C_n$.

<details>
<summary><strong>Solution to Exercise 2</strong></summary>

1. **Complete Graph $K_n$:** Here $D = (n-1)I_n$ and $A = J_n - I_n$, where $J_n = \mathbf{1}\mathbf{1}^T$. Thus:
   $$L_{K_n} = (n-1)I_n - (J_n - I_n) = nI_n - J_n$$
   Since $J_n$ has eigenvalue $n$ with multiplicity $1$ (eigenvector $\mathbf{1}$) and eigenvalue $0$ with multiplicity $n-1$ (on $\mathbf{1}^\perp$), $L_{K_n}$ has eigenvalue $\lambda_1 = 0$ (multiplicity $1$) and $\lambda_2 = \dots = \lambda_n = n$ (multiplicity $n-1$).

2. **Complete Bipartite Graph $K_{p,q}$:** Ordering vertices by the two parts $P$ ($|P|=p$) and $Q$ ($|Q|=q$), the Laplacian is:
   $$L_{K_{p,q}} = \begin{pmatrix} q I_p & -\mathbf{1}_p \mathbf{1}_q^T \\ -\mathbf{1}_q \mathbf{1}_p^T & p I_q \end{pmatrix}$$
   - For any $u \in \mathbb{R}^p$ with $\mathbf{1}_p^T u = 0$ ($p-1$ linearly independent vectors), $\begin{pmatrix} u \\ 0 \end{pmatrix}$ is an eigenvector with eigenvalue $q$.
   - For any $v \in \mathbb{R}^q$ with $\mathbf{1}_q^T v = 0$ ($q-1$ linearly independent vectors), $\begin{pmatrix} 0 \\ v \end{pmatrix}$ is an eigenvector with eigenvalue $p$.
   - On the remaining 2-dimensional subspace spanned by $\begin{pmatrix} \mathbf{1}_p \\ \mathbf{1}_q \end{pmatrix}$ and $\begin{pmatrix} q \mathbf{1}_p \\ -p \mathbf{1}_q \end{pmatrix}$, the eigenvalues are $0$ and $p+q$.
   Thus $\text{spec}(L_{K_{p,q}}) = \{0^{(1)}, q^{(p-1)}, p^{(q-1)}, (p+q)^{(1)}\}$. (For $K_{3,3}$, this gives $\{0, 3, 3, 3, 3, 6\}$.)

3. **Cycle Graph $C_n$:** $L_{C_n}$ is a circulant matrix with $(L_{C_n} x)_j = 2x_j - x_{j-1} - x_{j+1} \pmod n$. Using the discrete Fourier modes $\chi_k(j) = \omega^{kj}$ where $\omega = e^{2\pi i / n}$ for $k = 0, 1, \dots, n-1$:
   $$(L_{C_n} \chi_k)_j = (2 - \omega^{-k} - \omega^k) \omega^{kj} = (2 - 2\cos(2\pi k/n)) \chi_k(j) = 4\sin^2\left(\frac{\pi k}{n}\right) \chi_k(j)$$
   Taking real and imaginary parts gives real eigenvectors with eigenvalues $\lambda_{(k)} = 2 - 2\cos\left(\frac{2\pi k}{n}\right) = 4\sin^2\left(\frac{\pi k}{n}\right)$ for $k = 0, 1, \dots, n-1$. $\blacksquare$
</details>

---

### Exercise 3 (Level 2 — Application: Hall's Multi-Dimensional Spectral Energy Minimization)
Prove that for any connected graph $G = (V, E, w)$ and integer $1 \le k \le n-1$, the constrained optimization problem:
$$\min_{X \in \mathbb{R}^{n \times k}} \sum_{\{u,v\} \in E} w_{uv} \|x_u - x_v\|_2^2 \quad \text{subject to} \quad X^T \mathbf{1}_n = 0_k \text{ and } X^T X = I_k$$
(where $x_u^T \in \mathbb{R}^k$ is the $u$-th row of $X$) has minimum value $\sum_{j=2}^{k+1} \lambda_j(L)$, achieved when the columns of $X$ are orthonormal eigenvectors $v_2, \dots, v_{k+1}$ of $L$.

<details>
<summary><strong>Solution to Exercise 3</strong></summary>

Let $y_1, \dots, y_k \in \mathbb{R}^n$ be the columns of $X$. The objective function can be written as:
$$\sum_{\{u,v\} \in E} w_{uv} \|x_u - x_v\|_2^2 = \sum_{r=1}^k \sum_{\{u,v\} \in E} w_{uv} (y_{r,u} - y_{r,v})^2 = \sum_{r=1}^k y_r^T L y_r = \text{Tr}(X^T L X)$$
The constraints $X^T \mathbf{1}_n = 0$ and $X^T X = I_k$ mean that $y_1, \dots, y_k$ are orthonormal vectors in the $(n-1)$-dimensional subspace $H = \mathbf{1}_n^\perp$. If we append the unit eigenvector $y_0 = v_1 = \frac{1}{\sqrt{n}}\mathbf{1}_n$ (for which $L y_0 = 0$), the matrix $\tilde{X} = [y_0, y_1, \dots, y_k] \in \mathbb{R}^{n \times (k+1)}$ has orthonormal columns ($\tilde{X}^T \tilde{X} = I_{k+1}$) and satisfies $\text{Tr}(\tilde{X}^T L \tilde{X}) = 0 + \text{Tr}(X^T L X)$.

By Ky Fan's Trace Minimization Theorem (a direct consequence of Courant–Fischer and majorization of Rayleigh quotients over orthonormal frames), for any symmetric matrix $L$ with eigenvalues $\lambda_1 \le \lambda_2 \le \dots \le \lambda_n$:
$$\min_{\tilde{X}^T \tilde{X} = I_{k+1}} \text{Tr}(\tilde{X}^T L \tilde{X}) = \sum_{j=1}^{k+1} \lambda_j(L)$$
Since $\lambda_1(L) = 0$ with eigenvector $v_1 = \frac{1}{\sqrt{n}}\mathbf{1}_n$, setting the columns of $X$ to the orthonormal eigenvectors $v_2, \dots, v_{k+1}$ achieves $\text{Tr}(X^T L X) = \sum_{j=2}^{k+1} \lambda_j(L)$ while satisfying $X^T \mathbf{1}_n = 0$ and $X^T X = I_k$. $\blacksquare$
</details>

---

### Exercise 4 (Level 3 — Analysis: Barnes–Hut Quadrupole Error & Vanishing Dipole Moment)
Let $c$ be an octree cell centered at the center of mass $\mathbf{r}_c = \frac{1}{M_c} \sum_{v \in c} m_v \mathbf{x}_v$ with $M_c = \sum_{v \in c} m_v$ and diameter $\max_{v \in c} \|\mathbf{x}_v - \mathbf{r}_c\|_2 \le \frac{\sqrt{3}}{2} s_c$. For an external target vertex $\mathbf{x}_u$ at distance $d = \|\mathbf{x}_u - \mathbf{r}_c\|_2 > \sqrt{3} s_c$, perform a second-order multivariable Taylor expansion of the Coulomb potential $\Phi_c(\mathbf{x}_u) = \sum_{v \in c} \frac{m_v}{\|\mathbf{x}_u - \mathbf{x}_v\|_2}$ around $\mathbf{x}_v = \mathbf{r}_c$. Prove that the first-order (dipole) error term vanishes identically and bound the relative second-order (quadrupole) error in terms of the Barnes–Hut opening parameter $\theta = s_c / d$.

<details>
<summary><strong>Solution to Exercise 4</strong></summary>

Let $\mathbf{R} = \mathbf{x}_u - \mathbf{r}_c$ with $d = \|\mathbf{R}\|_2$, and for each particle $v \in c$, define the displacement from the center of mass $\boldsymbol{\delta}_v = \mathbf{x}_v - \mathbf{r}_c$, so $\mathbf{x}_u - \mathbf{x}_v = \mathbf{R} - \boldsymbol{\delta}_v$. By the multivariable Taylor expansion of $f(\boldsymbol{\delta}) = \|\mathbf{R} - \boldsymbol{\delta}\|_2^{-1} = (d^2 - 2\mathbf{R}\cdot\boldsymbol{\delta} + \|\boldsymbol{\delta}\|_2^2)^{-1/2}$ around $\boldsymbol{\delta} = \mathbf{0}$:
$$\frac{1}{\|\mathbf{R} - \boldsymbol{\delta}_v\|_2} = \frac{1}{d} + \frac{\mathbf{R} \cdot \boldsymbol{\delta}_v}{d^3} + \frac{1}{2} \sum_{i,j=1}^3 \frac{3 R_i R_j - d^2 \delta_{ij}}{d^5} (\delta_v)_i (\delta_v)_j + O\left(\frac{\|\boldsymbol{\delta}_v\|_2^3}{d^4}\right)$$
Multiplying by $m_v$ and summing over all $v \in c$:
$$\Phi_c(\mathbf{x}_u) = \frac{\sum_{v \in c} m_v}{d} + \frac{\mathbf{R}}{d^3} \cdot \underbrace{\left(\sum_{v \in c} m_v (\mathbf{x}_v - \mathbf{r}_c)\right)}_{= \mathbf{0} \text{ (Dipole Moment)}} + \frac{1}{2 d^5} \sum_{i,j=1}^3 R_i R_j Q_{ij} + O\left(\frac{M_c s_c^3}{d^4}\right)$$
By the definition of center of mass $\mathbf{r}_c = \frac{1}{M_c}\sum_{v \in c} m_v \mathbf{x}_v$, the dipole moment $\sum_{v \in c} m_v (\mathbf{x}_v - \mathbf{r}_c) = M_c \mathbf{r}_c - M_c \mathbf{r}_c = \mathbf{0}$ **vanishes identically**!
In the quadrupole term, $Q_{ij} = \sum_{v \in c} m_v (3(\delta_v)_i (\delta_v)_j - \|\boldsymbol{\delta}_v\|_2^2 \delta_{ij})$. By Cauchy–Schwarz, $|\mathbf{R}^T Q \mathbf{R}| \le 2 d^2 \sum_{v \in c} m_v \|\boldsymbol{\delta}_v\|_2^2 \le 2 d^2 M_c \left(\frac{\sqrt{3}}{2}s_c\right)^2 = \frac{3}{2} d^2 M_c s_c^2$. Dividing by the monopole potential $\Phi_{\text{mono}}(\mathbf{x}_u) = \frac{M_c}{d}$, the relative error satisfies:
$$\frac{|\Phi_c(\mathbf{x}_u) - \Phi_{\text{mono}}(\mathbf{x}_u)|}{\Phi_{\text{mono}}(\mathbf{x}_u)} \le \frac{\frac{1}{2d^5} \cdot \frac{3}{2} d^2 M_c s_c^2}{M_c / d} + O\left(\frac{s_c^3}{d^3}\right) = \frac{3}{4} \left(\frac{s_c}{d}\right)^2 + O(\theta^3) \le \frac{3}{4} \theta^2 + O(\theta^3)$$
Thus the relative error scales quadratically as $O(\theta^2)$. $\blacksquare$
</details>

---

### Exercise 5 (Level 4 — Synthesis: Tightness of Cheeger's Inequality on Cycles vs. Hypercubes)
Prove that both the lower bound and upper bound in Cheeger's Inequality $\frac{\lambda_2(\mathcal{L})}{2} \le \phi(G) \le \sqrt{2\lambda_2(\mathcal{L})}$ are asymptotically tight up to constant factors by computing $\phi(G)$ and $\lambda_2(\mathcal{L})$ explicitly for:
1. The $d$-dimensional hypercube $Q_d$ on $n = 2^d$ vertices (where $\phi(Q_d) = \Theta(\lambda_2(\mathcal{L}))$).
2. The even cycle $C_{2k}$ on $n = 2k$ vertices (where $\phi(C_n) = \Theta(\sqrt{\lambda_2(\mathcal{L})})$).

<details>
<summary><strong>Solution to Exercise 5</strong></summary>

1. **Hypercube $Q_d$ ($n = 2^d$, $d$-regular):**
   The unnormalized Laplacian of $Q_d = K_2 \square K_2 \square \dots \square K_2$ is the Kronecker sum of $d$ copies of $L_{K_2}$ (which has eigenvalues $\{0, 2\}$). Hence the eigenvalues of $L_{Q_d}$ are $2|S|$ for $S \subseteq \{1, \dots, d\}$, so $\lambda_2(L_{Q_d}) = 2$. Since $Q_d$ is $d$-regular, $\mathcal{L}_{Q_d} = \frac{1}{d} L_{Q_d}$, giving:
   $$\lambda_2(\mathcal{L}_{Q_d}) = \frac{2}{d}$$
   Consider the coordinate subcube cut $S = \{x \in \{0,1\}^d : x_1 = 0\}$ of size $|S| = 2^{d-1} = n/2$. Its volume is $\text{vol}(S) = d \cdot 2^{d-1}$, and the number of edges crossing $S$ is $|\partial(S)| = 2^{d-1}$. Hence $\phi(S) = \frac{2^{d-1}}{d \cdot 2^{d-1}} = \frac{1}{d}$. By Cheeger's lower bound, for *every* cut $T$, $\phi(T) \ge \frac{\lambda_2(\mathcal{L}_{Q_d})}{2} = \frac{1}{d}$. Therefore:
   $$\phi(Q_d) = \frac{1}{d} = \frac{\lambda_2(\mathcal{L}_{Q_d})}{2}$$
   which achieves the **exact lower bound** of Cheeger's inequality!

2. **Even Cycle $C_n$ ($n = 2k$, $2$-regular):**
   Every non-trivial cut $S \subset V$ ($1 \le |S| \le k$) on a connected cycle has at least $|\partial(S)| \ge 2$ boundary edges, and $\text{vol}(S) = 2|S| \le 2k = n$. Taking $S$ to be a contiguous arc of $k = n/2$ vertices gives $|\partial(S)| = 2$ and $\text{vol}(S) = n$, so:
   $$\phi(C_n) = \frac{2}{n}$$
   Since $C_n$ is $2$-regular, $\mathcal{L}_{C_n} = \frac{1}{2} L_{C_n}$. From Exercise 2, $\lambda_2(L_{C_n}) = 2 - 2\cos(2\pi/n) = 4\sin^2(\pi/n)$, so:
   $$\lambda_2(\mathcal{L}_{C_n}) = 2\sin^2\left(\frac{\pi}{n}\right) = \frac{2\pi^2}{n^2} + O(n^{-4})$$
   Consequently, $\sqrt{2\lambda_2(\mathcal{L}_{C_n})} = 2\sin(\pi/n) \sim \frac{2\pi}{n} = \pi \phi(C_n) = \Theta(\phi(C_n))$, while $\frac{\lambda_2(\mathcal{L}_{C_n})}{2} = \Theta(1/n^2) \ll \phi(C_n)$. This demonstrates that the square-root loss in the upper bound $\phi(G) \le \sqrt{2\lambda_2(\mathcal{L})}$ is unavoidable in general. $\blacksquare$
</details>

---

### Exercise 6 (Level 4 — Synthesis:Discrete Poincaré Inequality and Spectral Expander Embedding Distortion)
Let $G = (V, E)$ be a connected $d$-regular expander graph on $n$ vertices with normalized second eigenvalue $\lambda_2(\mathcal{L}) \ge \gamma > 0$ (so $\lambda_2(L) = d \lambda_2(\mathcal{L}) \ge \gamma d$) and girth/shortest-path average distance $\frac{1}{\binom{n}{2}} \sum_{u < v} d_G(u,v) \ge c \log_d n$ for a constant $c > 0$.
Using the Discrete Poincaré Inequality (Theorem 3.2), prove the **Linial–London–Rabinovich (1995) Theorem**: any metric embedding $f: V \to \ell_2$ of the shortest-path metric $(V, d_G)$ into Euclidean space must incur worst-case bi-Lipschitz distortion at least $\Omega(\log n)$ (for fixed $d \ge 3$ and $\gamma > 0$).

<details>
<summary><strong>Solution to Exercise 6</strong></summary>

Let $f: V \to \mathbb{R}^k$ be any embedding satisfying $\frac{1}{\alpha} d_G(u,v) \le \|f(u) - f(v)\|_2 \le d_G(u,v)$ for all $u,v \in V$ (after scaling so $f$ is $1$-Lipschitz, where $\alpha \ge 1$ is the distortion).
1. **Upper Bound on Edge Energy via 1-Lipschitzness:** For every edge $\{u,v\} \in E$, $d_G(u,v) = 1$, so $\|f(u) - f(v)\|_2^2 \le 1$. Since $G$ is $d$-regular, $|E| = \frac{nd}{2}$, yielding:
   $$\sum_{\{u,v\} \in E} \|f(u) - f(v)\|_2^2 \le |E| = \frac{nd}{2}$$
2. **Lower Bound on All-Pairs Energy via Distortion and Diameter:** For all $u < v$, $\|f(u) - f(v)\|_2 \ge \frac{1}{\alpha} d_G(u,v)$. By Cauchy–Schwarz (or Jensen's inequality), at least half the pairs in a regular graph have $d_G(u,v) \ge \frac{1}{2}\log_d n$, so:
   $$\sum_{1 \le u < v \le n} \|f(u) - f(v)\|_2^2 \ge \frac{1}{\alpha^2} \sum_{1 \le u < v \le n} d_G(u,v)^2 \ge \frac{1}{\alpha^2} \binom{n}{2} \left(\frac{1}{\binom{n}{2}} \sum_{u<v} d_G(u,v)\right)^2 \ge \frac{c^2 n(n-1)}{2\alpha^2} (\log_d n)^2$$
3. **Applying the Exact Discrete Poincaré Inequality (Theorem 3.2):**
   $$\sum_{\{u,v\} \in E} \|f(u) - f(v)\|_2^2 \ge \frac{\lambda_2(L)}{n} \sum_{1 \le u < v \le n} \|f(u) - f(v)\|_2^2$$
   Substituting the bounds from Steps 1 and 2 and using $\lambda_2(L) \ge \gamma d$:
   $$\frac{nd}{2} \ge \frac{\gamma d}{n} \cdot \frac{c^2 n(n-1)}{2\alpha^2} (\log_d n)^2 \implies 1 \ge \gamma c^2 \frac{n-1}{n} \frac{(\log_d n)^2}{\alpha^2}$$
   Taking square roots yields:
   $$\alpha \ge c \sqrt{\gamma \left(1 - \frac{1}{n}\right)} \log_d n = \Omega(\log n)$$
   Note how the exact $1/n$ factor in Theorem 3.2 cancels the $n^2$ factor in $\binom{n}{2}$ to match the $O(n)$ edge count on the left-hand side! $\blacksquare$
</details>

---

### Exercise 7 (Level 5 — Research Frontier: Colin de Verdière Invariant $\mu(K_5) = 4$ and Planarity Obstructions)
Complete the spectral proof of Kuratowski's / Wagner's planarity theorem via the Colin de Verdière invariant by analyzing $K_5$ alongside $K_{3,3}$:
1. Construct an explicit $5 \times 5$ Colin de Verdière matrix $M$ for the complete graph $K_5$ with $1$ negative eigenvalue and corank $4$, proving $\mu(K_5) = 4 > 3$.
2. Explain why the Strong Arnold Property holds trivially for *every* matrix on $K_n$.
3. Summarize why any non-planar graph $G$ must satisfy $\mu(G) \ge 4$.

<details>
<summary><strong>Solution to Exercise 7</strong></summary>

1. **Explicit Construction for $K_5$:** In $K_5$, every pair of distinct vertices $i \ne j$ forms an edge. Set all off-diagonal entries to $M_{ij} = -1$ and all diagonal entries to $M_{ii} = 1$:
   $$M = 2I_5 - J_5 = \begin{pmatrix} 1 & -1 & -1 & -1 & -1 \\ -1 & 1 & -1 & -1 & -1 \\ -1 & -1 & 1 & -1 & -1 \\ -1 & -1 & -1 & 1 & -1 \\ -1 & -1 & -1 & -1 & 1 \end{pmatrix}$$
   Wait—let us check the eigenvalues of $2I_5 - J_5$ vs. $I_5 - J_5$!
   Since $J_5$ has eigenvalues $\{5, 0, 0, 0, 0\}$, a matrix of the form $cI_5 - J_5$ has eigenvalues $\{c - 5, c, c, c, c\}$.
   To achieve **corank $4$** (four zero eigenvalues), we must choose **$c = 0$**, i.e., diagonal entries $M_{ii} = -1$:
   $$M = -J_5 = -\mathbf{1}_5 \mathbf{1}_5^T$$
   Let us check all four axioms for $M = -J_5$ on $K_5$:
   - **Condition 1 (Off-Diagonal):** For all $i \ne j$, $\{i,j\} \in E(K_5)$ and $M_{ij} = -1 < 0$.
   - **Condition 2 (Diagonal):** $M_{ii} = -1 \in \mathbb{R}$ (remember Definition 3.4 places *no sign restriction* on $M_{ii}$!).
   - **Condition 3 (Spectrum):** Since $J_5 = \mathbf{1}_5 \mathbf{1}_5^T$ is rank-1 with eigenvalue $5$ on $\text{span}(\mathbf{1}_5)$ and $0$ on $\mathbf{1}_5^\perp$, $M = -J_5$ has eigenvalues:
     $$\text{spec}(-J_5) = \{-5, 0, 0, 0, 0\}$$
     Thus $M$ has **strictly one negative eigenvalue** ($\lambda_1 = -5$) and **corank $4$** ($\dim \ker(M) = 4$).

2. **Strong Arnold Property on $K_n$:** A symmetric matrix $X \in \mathbb{R}^{n \times n}$ satisfies $X_{ij} = 0$ for all $i = j$ and all $\{i,j\} \in E(K_n)$ if and only if $X_{ij} = 0$ for *every* pair $(i,j) \in \{1,\dots,n\}^2$, because every off-diagonal pair is an edge in $K_n$! Thus the only such matrix is $X = 0$ trivially, so the Strong Arnold Property holds automatically for any matrix on $K_n$. (And since any valid $M$ has at least one negative eigenvalue $\lambda_1 < 0$, $\text{corank}(M) \le n - 1 = 4$, proving $\mu(K_5) = 4$, and more generally $\mu(K_n) = n - 1$.)

3. **Conclusion via Minor Monotonicity:** By Wagner's Theorem (1937), a finite graph $G$ is non-planar if and only if it contains $K_5$ or $K_{3,3}$ as a minor. By Colin de Verdière (1990), $\mu$ is minor-monotone ($\mu(H) \le \mu(G)$ if $H \preceq G$). Since $\mu(K_5) = 4$ (proven above) and $\mu(K_{3,3}) = 4$ (proven in Theorem 3.6), every non-planar graph satisfies $\mu(G) \ge \min(\mu(K_5), \mu(K_{3,3})) = 4 > 3$. $\blacksquare$
</details>
