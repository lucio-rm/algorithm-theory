# Branch 15 — Randomized Numerical Linear Algebra (RandNLA)

> **Position in Curriculum**: Stage 03 (Beyond Core TDA) — Branch 15  
> **Primary Companion Module**: [`randomized_linear_algebra.py`](randomized_linear_algebra.py)  
> **Exercise Suite**: [`problems.md`](exercises/problems.md) | [`hints.md`](exercises/hints.md) | [`solutions.md`](exercises/solutions.md)  
> **Solution Workspace**: [`03.15-randomized-numerical-linear-algebra.md`](../../../workspace/my-solutions/03-beyond-tda/03.15-randomized-numerical-linear-algebra.md)  
> **Sub-Branches**: [01 Sketching & Dimension Reduction](01-sketching-and-dimension-reduction/README.md) | [02 Randomized Low-Rank Approximation](02-randomized-low-rank-approximation/README.md) | [03 Laplacian Systems & Spectral Sparsification](03-laplacian-systems-and-spectral-graph-sparsification/README.md)

---

## Stage A — Plain-Language Intuition: Passing Matrices Through Low-Dimensional Mirrors

Classical numerical linear algebra treats a matrix $A \in \mathbb{R}^{m \times n}$ as a rigid numeric block whose rows and columns must be touched in carefully ordered pivots or Householder reflections—costing $\Theta(mn \min(m, n))$ arithmetic operations for a full singular value decomposition (SVD) or QR factorization. When $m, n \ge 10^6$, exact deterministic decomposition fails twice: first asymptotically ($mn^2$ operations become prohibitive), and second physically (random-access memory hierarchies bottleneck whenever an algorithm makes $\min(m,n)$ uncached passes over matrix entries residing on disk or across distributed memory).

**Randomized Numerical Linear Algebra (RandNLA)** solves both bottlenecks by passing the matrix through a carefully engineered random linear operator $S$ before doing any expensive exact computation:

1. **Random Projection Preserves Geometry**: A narrow random matrix $\Pi \in \mathbb{R}^{k \times d}$ acts like an isotropic shadow-caster—pairwise distances and angles among any finite point cloud of $N$ vectors stay within $(1 \pm \varepsilon)$ once $k = \Theta(\varepsilon^{-2} \ln N)$, completely *independent* of the ambient dimension $d$.
2. **Column Mixing Exposes Dominant Subspaces**: Multiplying $Y = A\Omega$ with $\Omega \in \mathbb{R}^{n \times \ell}$ ($\ell = k + p$, just slightly larger than target rank $k$) takes $\ell$ random linear combinations of all columns of $A$. Because a tiny random vector almost never lands exactly orthogonal to a dominant singular vector, $Y$'s column span traps almost all of $A$'s top-$k$ energy in just $O(1)$ matrix-matrix passes over $A$.
3. **Structured Transforms Replace Dense Randomness**: Replacing dense Gaussians by Fast Fourier/Hadamard transforms (SRHT) or streaming hash buckets (Count-Sketch) lowers the cost of applying the sketch from $O(k \cdot \text{nnz}(A))$ all the way down to **input-sparsity time** $O(\text{nnz}(A))$.

### Curriculum Map of Branch 15 Sub-Branches
| Sub-Branch | Core Mathematical Object | Flagship Guarantee | Companion Code Target |
| :--- | :--- | :--- | :--- |
| [01 Sketching & Dimension Reduction](01-sketching-and-dimension-reduction/README.md) | JL matrices $\Pi$, SRHT $H_d D$, Count-Sketch $S$ | $(1\pm\varepsilon)$ distance & subspace embeddings in $O(\text{nnz}(A))$ / $O(d\log d)$ | `JohnsonLindenstrauss`, `CountSketch`, `SubsampledRandomizedHadamardTransform` |
| [02 Randomized Low-Rank Approximation](02-randomized-low-rank-approximation/README.md) | Stabilized range finder $Q$, power iteration, leverage-score CUR | $\mathbb{E}[\lVert (I-QQ^T)A \rVert_F] \le \sqrt{1+\frac{k}{p-1}}\lVert A-A_k \rVert_F$ | `RandomizedSVD`, `qr_decomposition` |
| [03 Laplacian Systems & Spectral Sparsification](03-laplacian-systems-and-spectral-graph-sparsification/README.md) | Graph Laplacians $L_G$, effective resistance $R_{\text{eff}}(e)$ | $(1\pm\varepsilon)L_G$ with $O(n\log n / \varepsilon^2)$ edges & $\tilde{O}(m)$ solves | `jacobi_symmetric_eigen`, Foster trace invariants |

---

## Stage B — Historical Genesis & Intellectual Lineage

RandNLA arose from the convergence of functional analysis, streaming algorithms, and scientific computing:

- **1984 (Geometric Roots)**: William B. Johnson and Joram Lindenstrauss proved that any $N$-point subset of Euclidean space embeds into $O(\varepsilon^{-2} \ln N)$ dimensions with $(1 \pm \varepsilon)$ metric distortion via random orthogonal projection.
- **2000–2008 (Pass-Efficient & Subspace Embeddings)**: Streaming models demanded algorithms scanning massive matrices in $O(1)$ passes. Sarlós (2006) introduced the **Oblivious Subspace Embedding (OSE)** framework, showing that preserving norms of an *entire* $d$-dimensional subspace rather than a finite point set unlocks $(1+\varepsilon)$ approximate least-squares regression and low-rank approximation.
- **2004–2014 (Spectral Graph Theory & Nearly-Linear Solvers)**: Spielman and Teng (STOC 2004; *SIAM J. Comput.* 2014) constructed the first nearly-linear-time $O(m \operatorname{polylog} n)$ solvers for symmetric diagonally dominant (SDD) / graph Laplacian systems by marrying spectral sparsification with multilevel preconditioning.
- **2011 (Algorithmic Synthesis)**: Halko, Martinsson, and Tropp unified randomized range finding, power iteration, and Gaussian singular-value concentration in their landmark *SIAM Review* treatise, while Mahoney crystallized RandNLA's connections to statistical leverage scores and large-scale data analysis.
- **2013–2014 (Input-Sparsity Revolution)**: Clarkson and Woodruff (STOC 2013) proved that a sparse Count-Sketch matrix embeds any $d$-dimensional subspace with $O(\text{nnz}(A)) + \operatorname{poly}(d/\varepsilon)$ total work; Woodruff's 2014 monograph consolidated sketching lower bounds and algorithmic optimality.
- **2017–2025 (Lower Bounds & Fast Matrix Multiplication Context)**: Larsen and Nelson (FOCS 2017) proved the Johnson-Lindenstrauss target dimension $\Theta(\varepsilon^{-2} \ln N)$ is strictly optimal even for nonlinear embeddings. Meanwhile, exact algebraic matrix multiplication progressed via Strassen (1969, $\omega \approx 2.807$) down to Williams et al. (SODA 2024, $\omega < 2.37156$) and Alman, Duan, Williams, Xu, Xu, and Zhou (SODA 2025, $\omega < 2.37155$), highlighting why RandNLA targets $\text{nnz}(A) + \operatorname{poly}(k)$ rather than $\omega$.

---

## Stage C — Concrete Motivating Problem & Worked Numerical Traces

### Motivating Problem
Suppose an engineering simulation produces a dense (or sparse) matrix $A \in \mathbb{R}^{m \times n}$ whose singular values decay moderately, plus an $n$-sample ridge/least-squares system $\min_x \|Ax - b\|_2$. Standard SVD or QR takes $O(mn^2)$ operations when $m \gg n$. How can we compress $A$ into an explicit small factorization $A \approx U_k \Sigma_k V_k^T$ or solve $\min_x \|SAx - Sb\|_2$ without touching $O(mn^2)$?

### Worked Trace 1 — Count-Sketch Exact Arithmetic and Variance Cancellation
Let $d = 4$, $k = 2$, and consider vectors
$$u = (3, -1, 0, 2)^T, \qquad v = (1, 4, -2, 0)^T.$$
The true inner product and squared Euclidean norms are:
$$\langle u, v \rangle = 3(1) + (-1)(4) + 0(-2) + 2(0) = -1, \qquad \|u\|_2^2 = 14, \qquad \|v\|_2^2 = 21.$$
Choose a hash map $h: \{0,1,2,3\} \to \{0,1\}$ with $h = (0, 1, 0, 1)$ and Rademacher sign assignment $s = (+1, -1, +1, +1)$. Define $(Sx)_b = \sum_{i: h(i)=b} s(i) x_i$:
- Bucket $b = 0$ receives indices $\{0, 2\}$:
  $$(Su)_0 = (+1)(3) + (+1)(0) = 3, \qquad (Sv)_0 = (+1)(1) + (+1)(-2) = -1.$$
- Bucket $b = 1$ receives indices $\{1, 3\}$:
  $$(Su)_1 = (-1)(-1) + (+1)(2) = 3, \qquad (Sv)_1 = (-1)(4) + (+1)(0) = -4.$$

The sketched inner product is:
$$\langle Su, Sv \rangle = (Su)_0(Sv)_0 + (Su)_1(Sv)_1 = 3(-1) + 3(-4) = -15.$$
Expanding by coordinate pairs shows *why* the estimate deviated on this single $k=2$ seed:
$$\langle Su, Sv \rangle = \underbrace{\sum_{i=0}^3 s(i)^2 u_i v_i}_{=\,\langle u, v\rangle = -1} + \underbrace{s(0)s(2)(u_0 v_2 + u_2 v_0)}_{=(+1)(+1)(3\cdot(-2)+0) = -6} + \underbrace{s(1)s(3)(u_1 v_3 + u_3 v_1)}_{=(-1)(+1)(0 + 2\cdot 4) = -8} = -15.$$
For $k=2$, the theoretical variance formula proven in Stage G is
$$\operatorname{Var}(\langle Su, Sv \rangle) = \frac{1}{k}\big(\|u\|_2^2 \|v\|_2^2 + \langle u, v \rangle^2 - 2\sum_{i=0}^{d-1} u_i^2 v_i^2\big) \le \frac{1}{k}\big(\|u\|_2^2 \|v\|_2^2 + \langle u, v \rangle^2\big) = \frac{1}{2}(14 \cdot 21 + 1) = 147.5.$$
Because standard deviation is $\sqrt{147.5} \approx 12.14$, a single $k=2$ trial has wide noise, whereas raising $k = \lceil 2/(\varepsilon^2 \delta) \rceil$ (or taking the median of $O(\ln(1/\delta))$ independent sketches) forces concentration around $\langle u, v \rangle$.

### Worked Trace 2 — Randomized Range Finder & Power Iteration ($3 \times 3$ Exact Arithmetic)
Consider the rank-$2$ matrix
$$A = \begin{pmatrix} 2 & 2 & 1 \\ 1 & 1 & -2 \\ 2 & 2 & 0 \end{pmatrix}.$$
Notice $\operatorname{col}_1(A) = \operatorname{col}_2(A) = 3 u_1$ where $u_1 = \frac{1}{3}(2, 1, 2)^T$ ($\|u_1\|_2 = 1$), and $\operatorname{col}_3(A) = \sqrt{5} u_2$ where $u_2 = \frac{1}{\sqrt{5}}(1, -2, 0)^T$ ($\|u_2\|_2 = 1$). Since $u_1^T u_2 = \frac{2-2+0}{3\sqrt{5}} = 0$, the exact SVD of $A$ has:
$$\sigma_1 = 3\sqrt{2} \;\; (\sigma_1^2 = 18), \qquad \sigma_2 = \sqrt{5} \;\; (\sigma_2^2 = 5), \qquad \sigma_3 = 0,$$
with top singular vector $u_1$ and optimal rank-$1$ Frobenius error $\|A - A_1\|_F^2 = \sigma_2^2 = 5$.

Run `RandomizedSVD` with target rank $k = 1$, zero oversampling ($p = 0, \ell = 1$), and test vector $\omega = (1, 0, 1)^T$:
1. **Zero power iterations ($q = 0$)**:
   $$y^{(0)} = A \omega = \begin{pmatrix} 3 \\ -1 \\ 2 \end{pmatrix} = 3 u_1 + \sqrt{5} u_2, \qquad \|y^{(0)}\|_2^2 = 3^2 + (-1)^2 + 2^2 = 14.$$
   Normalized basis $q^{(0)} = \frac{1}{\sqrt{14}}(3, -1, 2)^T$. Projecting $A$ onto $q^{(0)}$ leaves residual orthogonal direction $q_\perp = \frac{1}{\sqrt{14}}(\sqrt{5} u_1 - 3 u_2)$, yielding squared Frobenius error:
   $$\|A - q^{(0)}(q^{(0)})^T A\|_F^2 = \sigma_1^2 \frac{5}{14} + \sigma_2^2 \frac{9}{14} = \frac{18(5) + 5(9)}{14} = \frac{135}{14} \approx 9.6429,$$
   an excess of $4.6429$ above the optimal rank-$1$ error $\sigma_2^2 = 5$!
2. **One power iteration ($q = 1$)**:
   First compute $z = A^T y^{(0)}$:
   $$z = \begin{pmatrix} 2 & 1 & 2 \\ 2 & 1 & 2 \\ 1 & -2 & 0 \end{pmatrix} \begin{pmatrix} 3 \\ -1 \\ 2 \end{pmatrix} = \begin{pmatrix} 6 - 1 + 4 \\ 6 - 1 + 4 \\ 3 + 2 + 0 \end{pmatrix} = \begin{pmatrix} 9 \\ 9 \\ 5 \end{pmatrix}.$$
   Next compute $y^{(1)} = A z$:
   $$y^{(1)} = \begin{pmatrix} 2(9)+2(9)+1(5) \\ 1(9)+1(9)-2(5) \\ 2(9)+2(9)+0(5) \end{pmatrix} = \begin{pmatrix} 41 \\ 8 \\ 36 \end{pmatrix} = 54 u_1 + 5\sqrt{5} u_2.$$
   Check the norm: $\|y^{(1)}\|_2^2 = 41^2 + 8^2 + 36^2 = 1681 + 64 + 1296 = 3041 = 54^2 + 125$.
   Normalizing $q^{(1)} = \frac{1}{\sqrt{3041}}(41, 8, 36)^T$, the squared error drops to:
   $$\|A - q^{(1)}(q^{(1)})^T A\|_F^2 = 18 \cdot \frac{125}{3041} + 5 \cdot \frac{2916}{3041} = \frac{2250 + 14580}{3041} = \frac{16830}{3041} \approx 5.5344.$$
   In **one** power iteration, the excess error above $\sigma_2^2 = 5$ collapsed from $4.6429$ to $0.5344$—a factor of $(\sigma_1/\sigma_2)^2 = 18/5$ in amplitude and $(\sigma_1/\sigma_2)^4 \approx 12.96$ in tail weight!
3. **Oversampling ($k=1, p=1 \implies \ell = 2$)**: If instead we use $\Omega = [\omega^{(1)}, \omega^{(2)}]$ with $\omega^{(2)} = (0, 1, -1)^T$, then $y_2 = A\omega^{(2)} = (1, 3, 2)^T$. Applying modified Gram-Schmidt QR to $[y^{(0)}, y_2]$ produces $Q = [q_1, q_2]$ whose span equals $\operatorname{range}(A)$ *exactly*, making $B = Q^T A \in \mathbb{R}^{2 \times 3}$ exact and recovering $\sigma_1 = 3\sqrt{2}$ with zero subspace approximation error.

### Worked Trace 3 — $4 \times 4$ Walsh–Hadamard Butterfly Coherence Flattening
Consider a maximally spiked standard basis vector $x = (1, 0, 0, 0)^T \in \mathbb{R}^4$, which has maximal coordinate squared energy $1$ (coherence $4$). Sampling rows of $x$ directly misses index $0$ with probability $1 - k/4$. Now apply a Rademacher diagonal flip $D = \operatorname{diag}(+1, -1, +1, -1)$ so $Dx = (1, 0, 0, 0)^T$ (if $x = \frac{1}{\sqrt{2}}(1,0,1,0)^T$, $Dx = \frac{1}{\sqrt{2}}(1, 0, 1, 0)^T$; take $x = \frac{1}{\sqrt{2}}(1, 1, 0, 0)^T$ to observe cancellation prevention: $Dx = \frac{1}{\sqrt{2}}(1, -1, 0, 0)^T$), then execute the $2$-stage in-place butterfly $H_4$:
- Stage 1 (stride $1$, pairs $(0,1)$ and $(2,3)$): $(a, b) \mapsto (a+b, a-b)$ yields $\frac{1}{\sqrt{2}}(0, 2, 0, 0)^T$.
- Stage 2 (stride $2$, pairs $(0,2)$ and $(1,3)$): yields $H_4 D x = \frac{1}{\sqrt{2}}(0, 2, 0, 2)^T = (0, \sqrt{2}, 0, \sqrt{2})^T$ (or for $x = e_1$, $H_4 D e_1 = (1, 1, 1, 1)^T$).
Rescaling by $\frac{1}{\sqrt{4}} = \frac{1}{2}$ preserves Euclidean norm $\| \frac{1}{2} H_4 D x \|_2 = 1$ while reducing peak squared coordinate energy from $1$ (or $1/2$) evenly across entries without forming a $4 \times 4$ dense matrix.

### Worked Trace 4 — Foster's Theorem & Effective Resistance on $K_4$
Consider the unweighted complete graph $K_4$ ($n = 4, m = 6, w_e = 1$). Its Laplacian is $L_{K_4} = 4 I_4 - \mathbf{1}\mathbf{1}^T$, whose eigenvalues are $0$ (eigenvector $\mathbf{1}$) and $4$ (multiplicity $3$ on $\mathbf{1}^\perp$). Therefore the pseudoinverse is
$$L_{K_4}^\dagger = \frac{1}{4}\Big(I_4 - \frac{1}{4}\mathbf{1}\mathbf{1}^T\Big).$$
For any edge $e = \{u, v\}$ with incidence vector $b_e = \mathbf{e}_u - \mathbf{e}_v \in \mathbf{1}^\perp$:
$$R_{\text{eff}}(e) = b_e^T L_{K_4}^\dagger b_e = \frac{1}{4} \|b_e\|_2^2 = \frac{2}{4} = \frac{1}{2},$$
matching parallel-resistor circuit intuition (direct $1\Omega$ edge in parallel with two $2\Omega$ two-hop paths and series cross-bridge). Summing over all $m = 6$ edges gives:
$$\sum_{e \in E(K_4)} w_e R_{\text{eff}}(e) = 6 \cdot \frac{1}{2} = 3 = n - 1,$$
confirming Foster's identity exactly. In contrast, on a $4$-edge path $P_4$, every bridge edge carries $100\%$ of unit current between its endpoints ($R_{\text{eff}}(e) = 1$, sum $= 3$), so Spielman–Srivastava sampling never drops a bridge edge: bridge sampling probability $p_e = 1/(n-1)$ receives maximum relative weight.

---

## Stage D — Algorithmic Walkthrough: The RandNLA Pipeline

```
  Input Matrix A (m x n), target rank k, oversampling p, power q
         │
         ▼
  [Stage 1: Sketch / Range Finder]
    Draw test matrix Ω ∈ R^{n × (k+p)}   (Gaussian, SRHT, or Count-Sketch)
    Compute Y_0 = A Ω                    (1 matrix-matrix pass)
    For t = 1..q: Y_t = A (A^T Y_{t-1})  (2q extra passes; orthonormalize each step for stability)
    QR factorize Y_q = Q R               (Q ∈ R^{m × (k+p)} has orthonormal columns)
         │
         ▼
  [Stage 2: Deterministic Compression & Exact Small SVD]
    Form small matrix B = Q^T A ∈ R^{(k+p) × n}   (1 pass over A)
    Compute exact SVD: B = Ũ Σ V^T                (cost O(n(k+p)^2))
    Lift left singular vectors: U = Q Ũ           (cost O(m(k+p)^2))
    Truncate to first k modes: U_k, Σ_k, V_k^T
```

**Why Stage 1 + Stage 2 avoids $O(mn^2)$**: Neither QR nor SVD ever runs directly on an $m \times n$ matrix; QR runs on an $m \times (k+p)$ tall-skinny sketch and SVD runs on a $(k+p) \times n$ short-fat matrix $B$.

---

## Stage E — Mathematical Foundations & Formal Definitions

Every symbol used in later theorems is defined below before first appearance:

| Symbol | Domain & Definition |
| :--- | :--- |
| $\mathbb{R}^{m \times n}$, $\text{nnz}(A)$ | Real $m$-row, $n$-column matrix space; number of nonzero entries of $A \in \mathbb{R}^{m \times n}$. |
| $\lVert x \rVert_2$, $\lVert A \rVert_2$, $\lVert A \rVert_F$ | Euclidean norm $(\sum_i x_i^2)^{1/2}$; spectral norm $\sup_{\lVert x \rVert_2=1} \lVert Ax \rVert_2 = \sigma_1(A)$; Frobenius norm $(\sum_{i,j} A_{ij}^2)^{1/2} = (\sum_i \sigma_i^2)^{1/2}$. |
| $A = U \Sigma V^T$ | Full SVD with orthogonal $U \in \mathbb{R}^{m \times m}$, $V \in \mathbb{R}^{n \times n}$, singular values $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_{\min(m,n)} \ge 0$. |
| $A_k$, $P_Q = QQ^T$ | Optimal rank-$k$ SVD truncation $\sum_{i=1}^k \sigma_i u_i v_i^T$; orthogonal projector onto $\operatorname{range}(Q)$ where $Q^T Q = I_\ell$. |
| $A^\dagger$ | Moore-Penrose pseudoinverse of $A$; when $A$ has full column rank, $A^\dagger = (A^T A)^{-1} A^T$. |
| $\Pi \in \mathbb{R}^{k \times d}$ | Random projection matrix; e.g., scaled i.i.d. Gaussian $\Pi_{ij} \sim \mathcal{N}(0, 1/k)$. |
| $\chi^2(k)$ | Chi-squared distribution with $k$ degrees of freedom: law of $\sum_{i=1}^k Z_i^2$ for independent $Z_i \sim \mathcal{N}(0, 1)$. |
| $S \in \mathbb{R}^{k \times d}$ | Count-Sketch or SRHT linear sketching operator. For Count-Sketch, $S_{h(j), j} = s(j) \in \{-1, +1\}$ with $2$-universal hash $h: [d] \to [k]$ and pairwise independent Rademacher signs $s: [d] \to \{-1,+1\}$. |
| $H_d$, $D$ | Unnormalized Walsh-Hadamard matrix of order $d = 2^t$ defined recursively by $H_1 = [1]$ and $H_{2m} = \begin{pmatrix} H_m & H_m \\ H_m & -H_m \end{pmatrix}$ (so $H_d^T H_d = d I_d$); random diagonal Rademacher matrix $D = \operatorname{diag}(d_1,\dots,d_d)$, $d_j \in \{-1,+1\}$ uniformly. |
| $U_{\text{col}} \in \mathbb{R}^{n \times r}$ | Orthonormal basis for $\operatorname{col}(A)$ ($U_{\text{col}}^T U_{\text{col}} = I_r$, $r = \operatorname{rank}(A)$). |
| $\ell_i(A)$ | **Statistical leverage score** of row $i \in [n]$ of $A \in \mathbb{R}^{n \times d}$: $\ell_i = \lVert e_i^T U_{\text{col}} \rVert_2^2 = (U_{\text{col}} U_{\text{col}}^T)_{ii}$, satisfying $\sum_{i=1}^n \ell_i = \operatorname{rank}(A)$. |
| $L_G = D_G - A_G$ | Graph Laplacian of weighted undirected graph $G=(V, E, w)$ ($w_e > 0$): $D_G = \operatorname{diag}(d_v)$, $d_v = \sum_{u \sim v} w_{uv}$, so $x^T L_G x = \sum_{(u,v)\in E} w_{uv}(x_u - x_v)^2 \ge 0$. |
| $A \preceq B$ | Loewner positive semidefinite order on symmetric matrices: $x^T A x \le x^T B x$ for every $x \in \mathbb{R}^n$. |

### Core Structural Definitions

1. **$(\varepsilon, \delta)$-Johnson-Lindenstrauss Distribution**: A distribution $\mathcal{D}$ over $\mathbb{R}^{k \times d}$ is $(\varepsilon, \delta)$-JL if for every unit vector $x \in \mathbb{R}^d$,
   $$\mathbb{P}_{\Pi \sim \mathcal{D}}\Big[\big|\|\Pi x\|_2^2 - 1\big| > \varepsilon\Big] \le \delta.$$
2. **$(\varepsilon, \delta)$-Oblivious Subspace Embedding (OSE)**: A distribution $\mathcal{D}$ over $\mathbb{R}^{k \times n}$ is an $(\varepsilon, \delta)$-OSE for $d$-dimensional subspaces if for *any* fixed $d$-dimensional subspace $W \subseteq \mathbb{R}^n$ (equivalently for any matrix $U \in \mathbb{R}^{n \times d}$ with $U^T U = I_d$),
   $$\mathbb{P}_{S \sim \mathcal{D}}\Big[\forall y \in W,\; (1-\varepsilon)\|y\|_2^2 \le \|Sy\|_2^2 \le (1+\varepsilon)\|y\|_2^2\Big] \ge 1 - \delta.$$
   Equivalently, every singular value of $SU$ lies in $[\sqrt{1-\varepsilon}, \sqrt{1+\varepsilon}]$, or $(1-\varepsilon) I_d \preceq U^T S^T S U \preceq (1+\varepsilon) I_d$.
3. **$\varepsilon$-Spectral Sparsifier**: For a weighted graph $G = (V, E, w)$, a sparser weighted graph $H = (V, E', w')$ ($E' \subseteq E$) is an $\varepsilon$-spectral sparsifier of $G$ if
   $$(1-\varepsilon) L_G \preceq L_H \preceq (1+\varepsilon) L_G.$$
4. **Statistical Leverage Scores & Matrix Coherence**: Given $A \in \mathbb{R}^{n \times d}$ of rank $r$ with thin SVD $A = U_{\text{col}} \Sigma_r V_r^T$, the leverage score of row $i$ is $\ell_i(A) = \|e_i^T U_{\text{col}}\|_2^2 = \|e_i^T A (A^T A)^\dagger A^T\|_2^2$ (note $\ell_i \in [0, 1]$ and $\sum_{i=1}^n \ell_i = r$). The **coherence** of $U_{\text{col}}$ is $\mu(A) = \frac{n}{r}\max_{1 \le i \le n} \ell_i(A) \in [1, n/r]$, measuring how unevenly spectral mass concentrates on single rows.

---

## Stage F — Algorithm Construction & Correctness Invariants

### 1. Subsampled Randomized Hadamard Transform (SRHT)
Given ambient power-of-two dimension $d = 2^t$ and target dimension $k$:
$$\Phi_{\text{SRHT}} = \sqrt{\frac{d}{k}}\, P H_d D \in \mathbb{R}^{k \times d},$$
where $D = \operatorname{diag}(\pm 1)$ flips entry signs uniformly at random, $H_d / \sqrt{d}$ is orthogonal, and $P \in \mathbb{R}^{k \times d}$ samples $k$ rows uniformly at random (with or without replacement). Applying $H_d x$ via the butterfly recursion requires $d \log_2 d$ additions/subtractions and zero explicit $d \times d$ matrix storage.

### 2. Stabilized Randomized Range Finder + RSVD (Halko–Martinsson–Tropp 2011)
When $q \ge 1$, naive multiplication $Y = (AA^T)^q A \Omega$ squares the condition number $\kappa(A)^{2q+1}$ and erases small singular vectors in IEEE-754 arithmetic. **Subspace iteration with intermediate QR re-orthogonalization** preserves numerical rank:
- **Loop Invariant** at step $t \in \{0, \dots, q\}$: $Q_t \in \mathbb{R}^{m \times \ell}$ has orthonormal columns ($Q_t^T Q_t = I_\ell$) and spans $\operatorname{range}\big((AA^T)^t A \Omega\big)$ identically in exact arithmetic, preventing catastrophic collinearity among columns of $Y_t$.
- Compute $Y_0 = A \Omega$; factorize $Y_0 = Q_0 R_0$.
- For $t = 1, \dots, q$: compute $Z_t = A^T Q_{t-1}$, factorize $Z_t = \tilde{Q}_t \tilde{R}_t$; compute $Y_t = A \tilde{Q}_t$, factorize $Y_t = Q_t R_t$.
- Set $B = Q_q^T A$, compute exact thin SVD $B = \tilde{U} \Sigma V^T$, return $U_k = (Q_q \tilde{U})_{:, :k}$, $\Sigma_k$, $V_k = V_{:, :k}$.

### 3. Fast Leverage-Score Sampling & CUR Decomposition
Exact leverage scores $\ell_i = \|e_i^T U_{\text{col}}\|_2^2$ take $O(nd^2)$ via full QR. To estimate all $\ell_i$ in $O(\text{nnz}(A)\log n + d^3)$ time:
1. Sketch $A$ using an OSE $S \in \mathbb{R}^{k \times n}$ to obtain $SA$ and compute thin QR $SA = Q_S R_S$ (so $R_S^{-1}$ acts as an approximate preconditioner making $A R_S^{-1}$ nearly orthonormal).
2. Post-multiply $A R_S^{-1}$ on the right by a Gaussian JL matrix $G \in \mathbb{R}^{d \times s}$ with $s = \Theta(\varepsilon^{-2} \ln n)$: row norms $\tilde{\ell}_i = \|e_i^T A R_S^{-1} G\|_2^2$ preserve $\ell_i$ up to $(1 \pm \varepsilon)$ simultaneously across all $n$ rows.
3. Importance-sample $c = O(k \log k / \varepsilon^2)$ columns (giving $C$) and $r = O(k \log k / \varepsilon^2)$ rows (giving $R$) proportional to leverage scores, then solve $U_{\text{core}} = C^\dagger A R^\dagger$ to form a $(1+\varepsilon)$ relative-error **CUR factorization** $A \approx C U_{\text{core}} R$ preserving sparsity and interpretability.

### 4. Sketch-and-Precondition vs Sketch-and-Solve ($O(\ln(1/\varepsilon))$ Precision)
Direct **sketch-and-solve** ($\hat{x} = \arg\min_x \|SAx - Sb\|_2$) requires sketch rows $k = \Omega(d/\varepsilon^2)$, which becomes prohibitive when machine-precision accuracy ($\varepsilon = 10^{-12}$) is needed. Instead, **sketch-and-precondition**:
1. Draw a *coarse* constant-distortion OSE $S \in \mathbb{R}^{k \times n}$ with $\varepsilon_0 = 1/3$ (independent of target $\varepsilon$!), taking only $k = O(d \log d)$ (SRHT) or $O(d^2)$ (Count-Sketch) rows.
2. Compute QR factorization $SA = Q_S R_S$. By the OSE property, all singular values of $A R_S^{-1}$ satisfy
   $$\frac{1}{\sqrt{1 + \varepsilon_0}} \le \sigma_j(A R_S^{-1}) \le \frac{1}{\sqrt{1 - \varepsilon_0}} \implies \kappa(A R_S^{-1}) \le \sqrt{\frac{1 + 1/3}{1 - 1/3}} = \sqrt{2} \approx 1.414!$$
3. Solve $\min_z \|(A R_S^{-1}) z - b\|_2$ via preconditioned CGLS (Conjugate Gradient on Least Squares) and return $x = R_S^{-1} z$. Because condition number $\kappa \le \sqrt{2}$ is $O(1)$, CGLS converges geometrically by $(\frac{\sqrt{2}-1}{\sqrt{2}+1})^t \approx 0.171^t$ per iteration, reaching machine precision $\varepsilon$ in $O(\ln(1/\varepsilon))$ passes instead of $O(\varepsilon^{-2})$.

---

## Stage G — Theorems, Explicit Assumptions & Step-by-Step Proofs

### Theorem 0 (Eckart–Young–Mirsky Baseline Optimality of Truncated SVD)
**Statement**: Let $A = \sum_{i=1}^r \sigma_i u_i v_i^T \in \mathbb{R}^{m \times n}$ ($\sigma_1 \ge \dots \ge \sigma_r > 0$) and let $A_k = \sum_{i=1}^k \sigma_i u_i v_i^T$ ($k < r$). For every matrix $M \in \mathbb{R}^{m \times n}$ with $\operatorname{rank}(M) \le k$:
$$\|A - M\|_2 \ge \|A - A_k\|_2 = \sigma_{k+1}, \qquad \|A - M\|_F \ge \|A - A_k\|_F = \Big(\sum_{j=k+1}^r \sigma_j^2\Big)^{1/2}.$$

**Step-by-Step Proof**:
1. *Spectral norm via nullspace intersection*: Since $\operatorname{rank}(M) \le k$, $\dim\ker(M) \ge n - k$ by Rank–Nullity. Meanwhile $W_{k+1} = \operatorname{span}\{v_1, \dots, v_{k+1}\}$ has dimension $k+1$. Because $(n-k) + (k+1) = n + 1 > n$, $\ker(M) \cap W_{k+1}$ contains a unit vector $w = \sum_{i=1}^{k+1} c_i v_i$ ($\sum c_i^2 = 1$). Since $Mw = 0$ and $A v_i = \sigma_i u_i$ with orthogonal $u_i$:
   $$\|A - M\|_2^2 \ge \|(A - M)w\|_2^2 = \|Aw\|_2^2 = \sum_{i=1}^{k+1} c_i^2 \sigma_i^2 \ge \sigma_{k+1}^2 \sum_{i=1}^{k+1} c_i^2 = \sigma_{k+1}^2 = \|A - A_k\|_2^2.$$
2. *Frobenius norm via Weyl / Mirsky singular-value inequality*: Writing $A = M + (A - M)$, the Courant–Fischer characterization gives $\sigma_{i+k}(A) \le \sigma_{k+1}(M) + \sigma_i(A - M)$ for $i \ge 1$. Since $\operatorname{rank}(M) \le k$, $\sigma_{k+1}(M) = 0$, so $\sigma_i(A - M) \ge \sigma_{i+k}(A)$ for every $i = 1, \dots, r-k$. Summing squares yields $\|A - M\|_F^2 = \sum_i \sigma_i(A - M)^2 \ge \sum_{j=k+1}^r \sigma_j^2 = \|A - A_k\|_F^2$. $\blacksquare$

---

### Theorem 1 (Distributional Johnson–Lindenstrauss Lemma for Gaussian Projections)
**Statement**: Let $\Pi \in \mathbb{R}^{k \times d}$ have i.i.d. entries $\Pi_{ij} \sim \mathcal{N}(0, 1/k)$, and fix any nonzero vector $x \in \mathbb{R}^d$ and distortion parameter $\varepsilon \in (0, 1/2]$. Then:
1. $\mathbb{E}[\|\Pi x\|_2^2] = \|x\|_2^2$.
2. $\mathbb{P}\big[\big|\|\Pi x\|_2^2 - \|x\|_2^2\big| > \varepsilon \|x\|_2^2\big] \le 2 \exp\!\Big(-\frac{k(\varepsilon^2/2 - \varepsilon^3/3)}{2}\Big) \le 2 \exp\!\Big(-\frac{k\varepsilon^2}{8}\Big)$.
Consequently, for any finite set $\mathcal{X} \subset \mathbb{R}^d$ of $|\mathcal{X}| = N$ points and target failure probability $\delta \in (0, 1)$, choosing
$$k \ge \frac{8}{\varepsilon^2} \ln\!\Big(\frac{N(N-1)}{\delta}\Big) = O\!\left(\frac{\ln(N/\delta)}{\varepsilon^2}\right)$$
guarantees $(1-\varepsilon)\|u-v\|_2^2 \le \|\Pi u - \Pi v\|_2^2 \le (1+\varepsilon)\|u-v\|_2^2$ simultaneously for all pairs $u, v \in \mathcal{X}$ with probability at least $1 - \delta$.

**Step-by-Step Proof**:
1. *Scaling invariance and rotation symmetry*: Without loss of generality set $\hat{x} = x / \|x\|_2$ so $\|\hat{x}\|_2 = 1$, because $\Pi$ is linear. Consider the $i$-th coordinate $Y_i = \sqrt{k}(\Pi \hat{x})_i = \sum_{j=1}^d (\sqrt{k}\,\Pi_{ij})\hat{x}_j$. Since each $\sqrt{k}\,\Pi_{ij} \sim \mathcal{N}(0, 1)$ independently across $j$, any linear combination of independent normal variables is normal with mean $0$ and variance $\sum_{j=1}^d \hat{x}_j^2 \cdot 1 = \|\hat{x}\|_2^2 = 1$. Moreover, $\Pi$'s rows are independent, so $Y_1, \dots, Y_k \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, 1)$, making $W = \sum_{i=1}^k Y_i^2 = k \|\Pi \hat{x}\|_2^2 \sim \chi^2(k)$.
2. *Unbiasedness*: By linearity of expectation, $\mathbb{E}[\|\Pi \hat{x}\|_2^2] = \frac{1}{k}\sum_{i=1}^k \mathbb{E}[Y_i^2] = \frac{1}{k} \cdot k \cdot 1 = 1$, hence $\mathbb{E}[\|\Pi x\|_2^2] = \|x\|_2^2$.
3. *Moment generating function (MGF) of $\chi^2(k)$*: For $Z \sim \mathcal{N}(0,1)$ and any $\lambda < 1/2$, direct Gaussian integration gives:
   $$\mathbb{E}[e^{\lambda Z^2}] = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^\infty e^{\lambda z^2 - z^2/2}\, dz = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^\infty e^{-(1-2\lambda)z^2/2}\, dz = (1 - 2\lambda)^{-1/2}.$$
   By independence across $i = 1, \dots, k$, $\mathbb{E}[e^{\lambda W}] = \prod_{i=1}^k \mathbb{E}[e^{\lambda Y_i^2}] = (1 - 2\lambda)^{-k/2}$.
4. *Upper tail via Chernoff's method*: For any $\theta \in (0, 1/2)$, Markov's inequality on the non-negative variable $e^{\theta W}$ yields:
   $$\mathbb{P}[W \ge k(1+\varepsilon)] = \mathbb{P}\big[e^{\theta W} \ge e^{\theta k(1+\varepsilon)}\big] \le e^{-\theta k(1+\varepsilon)} (1-2\theta)^{-k/2} = \exp\!\Big(-k\big[\theta(1+\varepsilon) + \tfrac{1}{2}\ln(1-2\theta)\big]\Big).$$
   Differentiating the bracket with respect to $\theta$ gives the optimum $1+\varepsilon = \frac{1}{1-2\theta}$, i.e. $2\theta = \frac{\varepsilon}{1+\varepsilon} < 1$, which implies $1-2\theta = \frac{1}{1+\varepsilon}$. Substituting this into the exponent:
   $$\mathbb{P}[W \ge k(1+\varepsilon)] \le \Big((1+\varepsilon)e^{-\varepsilon}\Big)^{k/2} = \exp\!\Big(\frac{k}{2}\big(\ln(1+\varepsilon) - \varepsilon\big)\Big).$$
   Using the Taylor bound $\ln(1+\varepsilon) \le \varepsilon - \frac{\varepsilon^2}{2} + \frac{\varepsilon^3}{3}$ valid for all $\varepsilon > 0$ (whose derivative difference is $\frac{1}{1+\varepsilon} - (1 - \varepsilon + \varepsilon^2) = \frac{-\varepsilon^3}{1+\varepsilon} \le 0$), the exponent satisfies $\frac{k}{2}(\ln(1+\varepsilon)-\varepsilon) \le -\frac{k}{2}\big(\frac{\varepsilon^2}{2} - \frac{\varepsilon^3}{3}\big) \le -\frac{k\varepsilon^2}{6}$ whenever $\varepsilon \in (0, 1/2]$.
5. *Lower tail*: Analogously for $\theta \in (0, 1/2)$, $\mathbb{P}[W \le k(1-\varepsilon)] = \mathbb{P}[e^{-\theta W} \ge e^{-\theta k(1-\varepsilon)}] \le e^{\theta k(1-\varepsilon)} (1+2\theta)^{-k/2}$. Choosing $2\theta = \frac{\varepsilon}{1-\varepsilon}$ gives $1+2\theta = \frac{1}{1-\varepsilon}$ and bound $\exp(\frac{k}{2}(\ln(1-\varepsilon) + \varepsilon))$. Since $\ln(1-\varepsilon) = -\sum_{m=1}^\infty \frac{\varepsilon^m}{m} \le -\varepsilon - \frac{\varepsilon^2}{2}$ for all $\varepsilon \in (0, 1)$, we obtain $\mathbb{P}[W \le k(1-\varepsilon)] \le \exp(-k\varepsilon^2/4)$.
6. *Union bound*: Combining the upper and lower tails for $\varepsilon \in (0, 1/2]$ yields total per-vector failure probability at most $\exp(-k\varepsilon^2/6) + \exp(-k\varepsilon^2/4) \le 2\exp(-k\varepsilon^2/8)$. Choosing $k \ge 8\varepsilon^{-2}\ln(N(N-1)/\delta)$ ensures each of the $\binom{N}{2} \le \frac{N(N-1)}{2}$ difference pairs fails with probability at most $\frac{\delta}{N(N-1)/2}$, so the union bound across all pairs yields simultaneous preservation probability at least $1 - \delta$. $\blacksquare$

---

### Theorem 2 (Count-Sketch Inner Product Unbiasedness, Variance, and OSE Bound)
**Statement**: Let $S \in \mathbb{R}^{k \times d}$ be a Count-Sketch matrix built from a $2$-universal hash family $h: [d] \to [k]$ ($\mathbb{P}[h(i)=h(j)] \le 1/k$ for $i \neq j$) and $4$-wise independent (for variance/OSE; $2$-wise suffices for unbiasedness and inner product variance!) Rademacher signs $s: [d] \to \{-1, +1\}$ independent of $h$. Then for any fixed $u, v \in \mathbb{R}^d$:
1. $\mathbb{E}[\langle Su, Sv \rangle] = \langle u, v \rangle$.
2. $\operatorname{Var}(\langle Su, Sv \rangle) \le \frac{1}{k}\big(\|u\|_2^2 \|v\|_2^2 + \langle u, v \rangle^2\big) \le \frac{2}{k}\|u\|_2^2 \|v\|_2^2$.
3. (Clarkson–Woodruff 2013) Choosing $k = \Theta(d^2 / (\varepsilon^2 \delta))$ yields an $(\varepsilon, \delta)$-Oblivious Subspace Embedding for any fixed $d$-dimensional subspace $W \subset \mathbb{R}^n$ in $O(\text{nnz}(A))$ time!

**Step-by-Step Proof of (1) and (2) plus OSE Mechanism**:
Let $\delta_{ij} = \mathbf{1}[h(i) = h(j)]$. Expanding the sketched inner product:
$$\langle Su, Sv \rangle = \sum_{b=1}^k \Big(\sum_{i: h(i)=b} s(i) u_i\Big)\Big(\sum_{j: h(j)=b} s(j) v_j\Big) = \sum_{i=1}^d \sum_{j=1}^d \delta_{ij} s(i)s(j) u_i v_j = \langle u, v \rangle + \sum_{i \neq j} \delta_{ij} s(i)s(j) u_i v_j,$$
because $s(i)^2 = 1$ and $\delta_{ii} = 1$ identically.
1. *Unbiasedness*: By independence of $s$ and $h$ and $2$-wise sign independence, for any $i \neq j$, $\mathbb{E}[s(i)s(j)] = \mathbb{E}[s(i)]\mathbb{E}[s(j)] = 0$. Therefore every off-diagonal term vanishes in expectation:
   $$\mathbb{E}[\langle Su, Sv \rangle] = \langle u, v \rangle + \sum_{i \neq j} \mathbb{E}[\delta_{ij}] \underbrace{\mathbb{E}[s(i)s(j)]}_{=0} u_i v_j = \langle u, v \rangle.$$
2. *Variance*: Let $Z = \langle Su, Sv \rangle - \langle u, v \rangle = \sum_{i \neq j} \delta_{ij} s(i)s(j) u_i v_j$. Then:
   $$\operatorname{Var}(\langle Su, Sv \rangle) = \mathbb{E}[Z^2] = \sum_{i \neq j} \sum_{p \neq q} \mathbb{E}[\delta_{ij}\delta_{pq}]\, \mathbb{E}[s(i)s(j)s(p)s(q)]\, u_i v_j u_p v_q.$$
   Because $s$ is $4$-wise independent with zero odd moments ($\mathbb{E}[s(a)] = 0$ and $\mathbb{E}[s(a)^2] = 1$), $\mathbb{E}[s(i)s(j)s(p)s(q)] \neq 0$ **if and only if** the indices $\{i, j\}$ and $\{p, q\}$ are equal as unordered pairs (recall $i \neq j$ and $p \neq q$)! Thus either $(p,q) = (i,j)$ or $(p,q) = (j,i)$. Since $\delta_{ij}^2 = \delta_{ij}$ and $\mathbb{E}[\delta_{ij}] \le \frac{1}{k}$ (for $i \neq j$ by $2$-universality of $h$):
   $$\mathbb{E}[Z^2] = \sum_{i \neq j} \mathbb{E}[\delta_{ij}] (u_i^2 v_j^2 + u_i v_j u_j v_i) \le \frac{1}{k}\Big(\sum_{i,j} u_i^2 v_j^2 + \sum_{i,j} u_i v_i u_j v_j - 2\sum_{i=1}^d u_i^2 v_i^2\Big) \le \frac{1}{k}\big(\|u\|_2^2 \|v\|_2^2 + \langle u, v \rangle^2\big).$$
   By Cauchy–Schwarz, $\langle u, v \rangle^2 \le \|u\|_2^2 \|v\|_2^2$, completing the $\frac{2}{k}\|u\|_2^2 \|v\|_2^2$ bound.
3. *Why $k = \Theta(d^2 / (\varepsilon^2 \delta))$ gives an OSE*: Apply the bound to all $d^2$ pairs of orthonormal basis vectors $(u_a, u_b)$ of $U \in \mathbb{R}^{n \times d}$. Since $\|u_a\|_2 = \|u_b\|_2 = 1$, $\operatorname{Var}\big((U^T S^T S U - I_d)_{ab}\big) \le 2/k$. Summing variances across all $d^2$ matrix entries yields $\mathbb{E}[\|U^T S^T S U - I_d\|_F^2] \le \frac{2d^2}{k}$. By Markov's inequality, for $k = \frac{2d^2}{\varepsilon^2 \delta}$, $\|U^T S^T S U - I_d\|_2 \le \|U^T S^T S U - I_d\|_F \le \varepsilon$ with probability $\ge 1 - \delta$, which is precisely $(1-\varepsilon)I_d \preceq U^T S^T S U \preceq (1+\varepsilon)I_d$! $\blacksquare$

---

### Theorem 3 (Halko–Martinsson–Tropp Expected Error of Gaussian Randomized Range Finder)
**Statement**: Let $A \in \mathbb{R}^{m \times n}$ have singular values $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_{\min(m,n)}$, target rank $k \ge 1$, oversampling $p \ge 2$, and $\Omega \in \mathbb{R}^{n \times (k+p)}$ have i.i.d. $\mathcal{N}(0, 1)$ entries. Set $Y = A\Omega$, let $Q$ be an orthonormal basis for $\operatorname{range}(Y)$, and let $P_Q = QQ^T$. Then:
1. *(Zero power iterations, $q=0$)*:
   $$\mathbb{E}\big[\|(I - P_Q) A\|_F\big] \le \Big(1 + \frac{k}{p-1}\Big)^{1/2} \Big(\sum_{j > k} \sigma_j^2\Big)^{1/2} = \Big(1 + \frac{k}{p-1}\Big)^{1/2} \|A - A_k\|_F.$$
2. *(Power-iteration amplification, $q \ge 1$)*: Setting $Y_q = (A A^T)^q A \Omega$, for spectral norm we have
   $$\mathbb{E}\big[\|(I - P_Q) A\|_2\big] \le \left[\Big(1 + \sqrt{\frac{k}{p-1}}\Big)\sigma_{k+1}^{2q+1} + \frac{e\sqrt{k+p}}{p}\Big(\sum_{j>k} \sigma_j^{2(2q+1)}\Big)^{1/2}\right]^{1/(2q+1)},$$
   which drops to $(1 + \varepsilon)\sigma_{k+1}$ as soon as $q = O\!\big(\frac{\ln(\min(m,n)/\varepsilon)}{\varepsilon}\big)$ even when singular values decay very slowly!

**Step-by-Step Proof of Part (1) (Halko–Martinsson–Tropp 2011, Theorem 10.5)**:
Let $A = U \Sigma V^T$ with partitions $V = [V_1 \; V_2]$ where $V_1 \in \mathbb{R}^{n \times k}$ and $V_2 \in \mathbb{R}^{n \times (n-k)}$, and $\Sigma = \operatorname{diag}(\Sigma_1, \Sigma_2)$ where $\Sigma_1 = \operatorname{diag}(\sigma_1,\dots,\sigma_k)$ and $\Sigma_2 = \operatorname{diag}(\sigma_{k+1},\dots,\sigma_{\min(m,n)})$.
1. *Orthogonal invariance of standard Gaussians*: Because $V^T$ is orthogonal and $\Omega$ has i.i.d. $\mathcal{N}(0, 1)$ entries, the matrices $\Omega_1 = V_1^T \Omega \in \mathbb{R}^{k \times (k+p)}$ and $\Omega_2 = V_2^T \Omega \in \mathbb{R}^{(n-k) \times (k+p)}$ are **statistically independent** standard Gaussian matrices! Since $\Omega_1$ has $k$ rows and $k + p > k$ columns, $\Omega_1$ has full row rank $k$ almost surely, so its right pseudoinverse $\Omega_1^\dagger = \Omega_1^T (\Omega_1 \Omega_1^T)^{-1}$ satisfies $\Omega_1 \Omega_1^\dagger = I_k$.
2. *Deterministic structural inequality (HMT Lemma 9.1)*: Let $U = [U_1 \;\; U_2]$ partition left singular vectors conformally with $\Sigma = \operatorname{diag}(\Sigma_1, \Sigma_2)$, and note $\|(I - P_Q) A\|_F^2 = \|(I - P_Q) U \Sigma\|_F^2 = \|(I - P_Q) U_1 \Sigma_1\|_F^2 + \|(I - P_Q) U_2 \Sigma_2\|_F^2$. Multiplying $Y = U_1 \Sigma_1 \Omega_1 + U_2 \Sigma_2 \Omega_2$ on the right by $\Omega_1^\dagger$ gives:
   $$Y \Omega_1^\dagger = U_1 \Sigma_1 (\Omega_1 \Omega_1^\dagger) + U_2 \Sigma_2 \Omega_2 \Omega_1^\dagger = U_1 \Sigma_1 + U_2 \Sigma_2 \Omega_2 \Omega_1^\dagger,$$
   so rearranging yields $U_1 \Sigma_1 = Y \Omega_1^\dagger - U_2 \Sigma_2 \Omega_2 \Omega_1^\dagger$. Because $I - P_Q$ annihilates $\operatorname{range}(Y)$ (whence $(I - P_Q)(Y \Omega_1^\dagger) = 0$) and satisfies $\|I - P_Q\|_2 \le 1$ and $\|U_2\|_2 \le 1$:
   $$\|(I - P_Q) A\|_F^2 = \|(I - P_Q) U_2 \Sigma_2 \Omega_2 \Omega_1^\dagger\|_F^2 + \|(I - P_Q) U_2 \Sigma_2\|_F^2 \le \|\Sigma_2 \Omega_2 \Omega_1^\dagger\|_F^2 + \|\Sigma_2\|_F^2.$$
3. *Taking expectation over $\Omega_2$ conditioned on $\Omega_1$*: Fix $\Omega_1$ and use statistical independence of $\Omega_2$. For any fixed matrices $B, C$ and standard normal matrix $G$ with i.i.d. $\mathcal{N}(0,1)$ entries, $\mathbb{E}[\|B G C\|_F^2] = \mathbb{E}[\operatorname{tr}(B G C C^T G^T B^T)] = \|B\|_F^2 \|C\|_F^2$. Applying this with $B = \Sigma_2$, $G = \Omega_2$, $C = \Omega_1^\dagger$ yields:
   $$\mathbb{E}_{\Omega_2}\big[\|(I - P_Q) A\|_F^2 \mid \Omega_1\big] \le \|\Sigma_2\|_F^2 + \|\Sigma_2\|_F^2 \|\Omega_1^\dagger\|_F^2.$$
4. *Evaluating the inverse-Wishart trace $\mathbb{E}[\|\Omega_1^\dagger\|_F^2]$*: Observe $\|\Omega_1^\dagger\|_F^2 = \operatorname{tr}\big((\Omega_1 \Omega_1^T)^{-1}\big)$. Decomposing each row $i$ of $\Omega_1 \in \mathbb{R}^{k \times (k+p)}$ orthogonally against the subspace spanned by the remaining $k-1$ rows projects a $(k+p)$-dimensional standard Gaussian onto a $(k+p)-(k-1) = p+1$-dimensional subspace; therefore the $i$-th diagonal entry of $(\Omega_1 \Omega_1^T)^{-1}$ equals $1/X_i$ where $X_i \sim \chi^2(p+1)$. Writing $\nu = p + 1 \ge 3$, direct gamma integration gives:
   $$\mathbb{E}\Big[\frac{1}{X_i}\Big] = \frac{1}{2^{\nu/2}\Gamma(\nu/2)} \int_0^\infty x^{\nu/2 - 2} e^{-x/2}\,dx = \frac{2^{\nu/2 - 1} \Gamma(\nu/2 - 1)}{2^{\nu/2} \Gamma(\nu/2)} = \frac{1}{\nu - 2} = \frac{1}{p - 1}.$$
   Summing across all $k$ diagonal entries gives $\mathbb{E}[\|\Omega_1^\dagger\|_F^2] = \frac{k}{p-1}$.
5. *Jensen's inequality*: By concavity of $t \mapsto \sqrt{t}$,
   $$\mathbb{E}\big[\|(I - P_Q) A\|_F\big] \le \Big(\mathbb{E}\big[\|(I - P_Q) A\|_F^2\big]\Big)^{1/2} \le \Big(1 + \frac{k}{p-1}\Big)^{1/2} \|\Sigma_2\|_F = \Big(1 + \frac{k}{p-1}\Big)^{1/2} \|A - A_k\|_F.$$
   This proves Part (1) and explains why $p \ge 2$ is strictly required ($p = 1$ makes $\mathbb{E}[1/\chi^2(2)] = \infty$).

**Step-by-Step Proof of Part (2) (Power-Iteration Spectral Amplification)**:
Let $B = (AA^T)^q A = U \Sigma^{2q+1} V^T$, so $Y_q = B \Omega$, and set $P_\perp = I - P_Q$ and $M = AA^T = \sum_{i} \sigma_i^2 u_i u_i^T$. Take a unit vector $x \in \operatorname{range}(P_\perp)$ maximizing $x^T M x = \|P_\perp M P_\perp\|_2 = \|P_\perp A\|_2^2$, and expand $x = \sum_i \alpha_i u_i$ ($\sum_i \alpha_i^2 = 1$). Because $t \mapsto t^{2q+1}$ is convex on $[0, \infty)$, Jensen's inequality yields:
$$\|P_\perp A\|_2^{2(2q+1)} = (x^T M x)^{2q+1} = \Big(\sum_i \alpha_i^2 \sigma_i^2\Big)^{2q+1} \le \sum_i \alpha_i^2 \sigma_i^{2(2q+1)} = x^T M^{2q+1} x \le \|P_\perp B\|_2^2.$$
Taking $2(2q+1)$-th roots gives $\|P_\perp A\|_2 \le \|P_\perp B\|_2^{1/(2q+1)}$. Applying the standard $q=0$ spectral-norm expectation bound of Halko–Martinsson–Tropp (Theorem 10.6) to $B$ replaces $\sigma_j$ by $\sigma_j^{2q+1}$, yielding the $(2q+1)$-th root in Part (2) and shrinking the tail factor $(\sigma_j / \sigma_{k+1})^{2q+1}$ exponentially with $q$. $\blacksquare$

---

### Theorem 4 (Subspace Embedding Guarantee for Sketched Least-Squares Regression)
**Statement**: Let $A \in \mathbb{R}^{n \times d}$, $b \in \mathbb{R}^n$, and let $S \in \mathbb{R}^{k \times n}$ be an $(\varepsilon, \delta)$-OSE for the $(d+1)$-dimensional subspace $W = \operatorname{col}([A \;\; b]) \subseteq \mathbb{R}^n$ with $\varepsilon \in (0, 1/2]$. Let $x^* = \arg\min_{x \in \mathbb{R}^d} \|Ax - b\|_2$ and $\hat{x} = \arg\min_{x \in \mathbb{R}^d} \|SAx - Sb\|_2$. Then with probability at least $1 - \delta$:
$$\|A\hat{x} - b\|_2 \le \sqrt{\frac{1+\varepsilon}{1-\varepsilon}}\,\|Ax^* - b\|_2 \le (1 + 2\varepsilon)\|Ax^* - b\|_2.$$

**Step-by-Step Proof**:
With probability at least $1 - \delta$, the OSE condition holds simultaneously for every $y \in W$: $\sqrt{1-\varepsilon}\,\|y\|_2 \le \|Sy\|_2 \le \sqrt{1+\varepsilon}\,\|y\|_2$. Because both residual vectors $A\hat{x} - b$ and $Ax^* - b$ lie in $W = \operatorname{col}([A \;\; b])$, chaining the lower embedding bound at $\hat{x}$, optimality of $\hat{x}$ for the sketched objective $\|S(Ax - b)\|_2$, and the upper embedding bound at $x^*$ gives:
$$\sqrt{1-\varepsilon}\,\|A\hat{x} - b\|_2 \le \|S(A\hat{x} - b)\|_2 \le \|S(Ax^* - b)\|_2 \le \sqrt{1+\varepsilon}\,\|Ax^* - b\|_2.$$
Dividing by $\sqrt{1-\varepsilon}$ establishes the first inequality. For $\varepsilon \in (0, 1/2]$, clearing denominators shows $(1-\varepsilon)(1+2\varepsilon)^2 - (1+\varepsilon) = (1 + 3\varepsilon - 4\varepsilon^3) - (1+\varepsilon) = 2\varepsilon(1 - 2\varepsilon^2) > 0$, whence $\sqrt{\frac{1+\varepsilon}{1-\varepsilon}} \le 1 + 2\varepsilon$. $\blacksquare$

---

### Theorem 5 (SRHT Coherence Flattening Lemma)
**Statement**: For any fixed unit vector $x \in \mathbb{R}^d$ ($d = 2^t$, $\|x\|_2 = 1$) and randomized Walsh–Hadamard transform $z = \frac{1}{\sqrt{d}} H_d D x$ with independent uniform Rademacher signs $D = \operatorname{diag}(d_1, \dots, d_d)$, $d_j \in \{-1, +1\}$,
$$\mathbb{P}\!\left[\|z\|_\infty \ge \sqrt{\frac{2 \ln(2d/\delta)}{d}}\right] \le \delta.$$

**Step-by-Step Proof**:
Fix any coordinate $i \in [d]$ and write $z_i = \sum_{j=1}^d Z_j$ where $Z_j = \frac{1}{\sqrt{d}} (H_d)_{ij} d_j x_j$. Since $(H_d)_{ij} \in \{-1, +1\}$ is deterministic and $d_j$ is symmetric $\pm 1$, each $Z_j$ is an independent zero-mean variable supported on $\big[-\frac{|x_j|}{\sqrt{d}}, +\frac{|x_j|}{\sqrt{d}}\big]$ (interval width $w_j = \frac{2|x_j|}{\sqrt{d}}$). By **Hoeffding's inequality**:
$$\mathbb{P}\big[|z_i| \ge t\big] \le 2\exp\!\left(-\frac{2t^2}{\sum_{j=1}^d w_j^2}\right) = 2\exp\!\left(-\frac{2t^2}{\frac{4}{d}\sum_{j=1}^d x_j^2}\right) = 2\exp\!\left(-\frac{d t^2}{2}\right),$$
using $\|x\|_2^2 = 1$. Choosing $t = \sqrt{\frac{2\ln(2d/\delta)}{d}}$ sets the per-coordinate probability to $\delta/d$, and a union bound over all $d$ coordinates completes the proof. Applying this simultaneously to all $r$ orthonormal columns of $U \in \mathbb{R}^{n \times r}$ shows that $H_d D U$ has bounded maximum row norm $O(\sqrt{\frac{r \ln(nr/\delta)}{n}})$, enabling uniform row sampling via Matrix Chernoff at sketch dimension $k = O(\varepsilon^{-2} r \ln(nr/\delta) \ln(r/\delta))$. $\blacksquare$

---

### Theorem 6 (Foster's Theorem and Effective-Resistance Spectral Sparsification)
**Statement**: Let $G = (V, E, w)$ ($|V| = n$, $|E| = m$, $w_e > 0$) be a connected undirected graph with edge-vertex incidence matrix $B \in \mathbb{R}^{m \times n}$ ($b_e = \mathbf{e}_u - \mathbf{e}_v$ for $e = \{u,v\}$), weight matrix $W = \operatorname{diag}(w_e)$, and Laplacian $L_G = B^T W B$. Define the **effective resistance** of edge $e$ by $R_{\text{eff}}(e) = b_e^T L_G^\dagger b_e$. Then:
1. *(Foster's Theorem)*: $\sum_{e \in E} w_e R_{\text{eff}}(e) = n - 1$.
2. *(Spielman–Srivastava Mechanism)*: Drawing $q$ edges i.i.d. with probability $p_e = \frac{w_e R_{\text{eff}}(e)}{n-1}$ and adding weight $\frac{w_e}{q p_e}$ on each sampled edge produces a graph $H$ satisfying $\mathbb{E}[L_H] = L_G$ whose edge-sample spectral norms are uniformly bounded by $(n-1)/q$, guaranteeing $(1-\varepsilon)L_G \preceq L_H \preceq (1+\varepsilon)L_G$ with high probability once $q = \Omega(n \log n / \varepsilon^2)$.

**Step-by-Step Proof**:
1. *Orthogonal projector identity*: Form $\Pi_L = W^{1/2} B L_G^\dagger B^T W^{1/2} \in \mathbb{R}^{m \times m}$. Since $L_G^\dagger L_G L_G^\dagger = L_G^\dagger$ by definition of the Moore–Penrose pseudoinverse and $B^T W B = L_G$, we verify idempotence directly:
   $$\Pi_L^2 = W^{1/2} B (L_G^\dagger L_G L_G^\dagger) B^T W^{1/2} = \Pi_L.$$
   Symmetric idempotent matrices are orthogonal projectors, so $\Pi_L$'s trace equals its rank: $\operatorname{tr}(\Pi_L) = \operatorname{tr}(L_G L_G^\dagger) = \operatorname{rank}(L_G) = n - 1$ (since $G$ is connected). Meanwhile, the $e$-th diagonal entry of $\Pi_L$ is $w_e b_e^T L_G^\dagger b_e = w_e R_{\text{eff}}(e)$, giving $\sum_{e \in E} w_e R_{\text{eff}}(e) = \operatorname{tr}(\Pi_L) = n - 1$. Notice $w_e R_{\text{eff}}(e)$ is precisely the **statistical leverage score** of row $e$ of $W^{1/2} B$!
2. *Uniform operator-norm control*: Set $Y_j = \frac{1}{q} \frac{w_{e_j}}{p_{e_j}} (L_G^\dagger)^{1/2} b_{e_j} b_{e_j}^T (L_G^\dagger)^{1/2}$ on draw $j \in [q]$, so $L_H = L_G^{1/2} \big(\sum_{j=1}^q Y_j\big) L_G^{1/2}$. By design $\mathbb{E}[\sum_{j=1}^q Y_j] = \sum_{e \in E} w_e (L_G^\dagger)^{1/2} b_e b_e^T (L_G^\dagger)^{1/2} = L_G^{\dagger/2} L_G L_G^{\dagger/2} = I_{\mathbf{1}^\perp}$. Crucially, each rank-$1$ term $Y_j$ has exact operator norm:
   $$\|Y_j\|_2 = \frac{1}{q} \frac{w_{e_j}}{p_{e_j}} b_{e_j}^T L_G^\dagger b_{e_j} = \frac{1}{q} \frac{w_{e_j} R_{\text{eff}}(e_j)}{w_{e_j} R_{\text{eff}}(e_j)/(n-1)} = \frac{n-1}{q}.$$
   Because the maximum per-sample spectral norm shrinks linearly in $1/q$ independent of arbitrary edge-weight ratios, Matrix Chernoff concentration forces $\lambda_{\max}\big(\sum_{j=1}^q Y_j - I_{\mathbf{1}^\perp}\big) \le \varepsilon$ with probability $1 - n^{-\Omega(1)}$ for $q = \Theta(\varepsilon^{-2} n \ln n)$. Multiplying left and right by $L_G^{1/2}$ yields $(1-\varepsilon)L_G \preceq L_H \preceq (1+\varepsilon)L_G$. $\blacksquare$

---

## Stage H — Complexity Derivations (Asymptotic & Non-Asymptotic)

Let $A \in \mathbb{R}^{m \times n}$ with target rank $k$, oversampling $p = O(1)$ (e.g. $p=5$), power $q$, and distortion $\varepsilon \in (0, 1/2)$.

| Algorithm / Operation | Non-Asymptotic Operation Count | Memory / Passes | Key Trade-off |
| :--- | :--- | :--- | :--- |
| **Exact SVD** (Golub–Kahan) | $O\big(mn \min(m,n)\big)$ (dense); $O(m^\omega)$ via fast MM ($\omega < 2.37155$) | $O(mn)$ RAM, $\Theta(\min(m,n))$ passes | Exact $\sigma_i$, intractable at scale |
| **Gaussian JL ($N$ points in $\mathbb{R}^d$)** | $k = \lceil 8\varepsilon^{-2}\ln(N/\delta)\rceil$; $O(kd)$ per vector ($O(Nkd)$ total) | $O(kd)$ projection matrix | Optimal $k$, dense transform |
| **SRHT ($N$ vectors in $\mathbb{R}^d$, $d=2^t$)** | $k = O(\varepsilon^{-2} \ln(N/\delta) \ln d)$; $O(Nd \log d)$ butterfly work | $O(d)$ diagonal signs ($D, P$) | Eliminates $kd$ matrix multiply |
| **Count-Sketch OSE ($A \in \mathbb{R}^{n \times d}$)** | $k = O(d^2 / (\varepsilon^2 \delta))$; $O(\text{nnz}(A))$ sketch + $O(d^3 / (\varepsilon^2\delta))$ solve | $1$ streaming pass, $O(kd)$ words | Input-sparsity time for $n \gg d$ |
| **Sketch-and-Precondition (`Blendenpik`/`LSRN`)** | $O(\text{nnz}(A)\ln d + d^3) + O\big(\text{nnz}(A)\ln(1/\varepsilon)\big)$ | $O(\ln(1/\varepsilon))$ CGLS passes | Machine precision without $1/\varepsilon^2$ sketch |
| **RSVD (Gaussian $\Omega$, $q$ power iters)** | $2(q+1) \cdot \text{nnz}(A)(k+p) + O\big((m+n)(k+p)^2\big)$ | $2q + 2$ streaming passes | Near-optimal low-rank error |

*Derivation of RSVD pass/flop count*: Forming $Y_0 = A\Omega$ costs $2 \cdot \text{nnz}(A)(k+p)$ flops (1 pass). Each power step $Z_t = A^T Q_{t-1}$ and $Y_t = A \tilde{Q}_t$ adds $4 \cdot \text{nnz}(A)(k+p)$ flops (2 passes) plus two thin QR steps costing $O((m+n)(k+p)^2)$. Finally $B = Q_q^T A$ adds $2 \cdot \text{nnz}(A)(k+p)$ flops (1 pass) and thin SVD of $B$ costs $O(n(k+p)^2)$. Total: $(2q + 2)$ passes and $O\big((q+1)\text{nnz}(A)(k+p) + (m+n)(k+p)^2\big)$ operations.

*Derivation of Sketch-and-Precondition iteration bound*: Using $S$ with constant distortion $\varepsilon_0 = 1/3$ guarantees $\kappa(A R_S^{-1}) \le \sqrt{(1+\varepsilon_0)/(1-\varepsilon_0)} = \sqrt{2}$. Because Conjugate Gradient on the normal equations contracts the $(A^TA)$-energy error norm by a factor of $\big(\frac{\kappa - 1}{\kappa + 1}\big) \le \frac{\sqrt{2}-1}{\sqrt{2}+1} < 0.172$ per step, reaching relative residual tolerance $\varepsilon = 10^{-12}$ requires only $\lceil \ln(10^{12}) / \ln(1/0.172) \rceil \le 16$ matrix-vector passes—independent of the raw conditioning $\kappa(A)$!

**Concrete Non-Asymptotic Comparison ($m = 10^6, n = 10^4, k = 20, p = 5, q = 1, \varepsilon = 0.1$)**:
- *Full deterministic SVD*: requires $\Theta(m n^2) \approx 10^{14}$ operations and $\approx 80\,\text{GB}$ RAM in double precision (`float64`).
- *Randomized SVD ($\ell = 25, q = 1$)*: even if $A$ is completely dense ($\text{nnz}(A) = 10^{10}$), sketch + power passes execute $\approx 4 \cdot 10^{10} \cdot 25 = 10^{12}$ sequential GEMM flops ($100\times$ fewer) across only $4$ streaming passes, and the $25 \times 10^4$ matrix $B$ occupies just $2\,\text{MB}$ in cache. If $A$ has $1\%$ sparsity ($\text{nnz}(A) = 10^8$), work falls to $\approx 10^{10}$ flops ($10^4\times$ faster).
- *Gaussian JL vs SRHT ($N = 10^6, d = 4096, \delta = 0.01$)*: JL sets $k = \lceil 8 \cdot 100 \cdot \ln(10^{12}/0.01)\rceil \approx 25{,}800$ (which exceeds $d$ for small $\varepsilon$, proving why asymptotic $k = \Theta(\varepsilon^{-2} \ln N)$ only wins when $d \gg \varepsilon^{-2} \ln N$!); when $d = 2^{20} \approx 10^6$ and $\varepsilon = 0.25$, $k \approx 4{,}130$, Gaussian JL needs $4{,}130 \cdot d \approx 4.3 \cdot 10^9$ ops/vector vs SRHT butterfly $20 d \approx 2.1 \cdot 10^7$ ops/vector.
- *High-Precision Regression ($n = 10^6, d = 500, \varepsilon = 10^{-12}$)*: Direct Count-Sketch (`sketch-and-solve`) requires $k \propto \varepsilon^{-2} = 10^{24}$ rows (impossible), whereas `Sketch-and-Precondition` uses a tiny $k \approx 10^4$ SRHT sketch followed by $16$ passes of CGLS ($16 \cdot \text{nnz}(A)$ ops total).

---

## Stage I — Counterexamples, Tightness & Structural Failure Cases

1. **Flat-Spectrum Degradation ($q = 0$)**: Suppose $A \in \mathbb{R}^{n \times n}$ has $\sigma_1 = 2$ and $\sigma_2 = \dots = \sigma_n = 1$. Then $\|A - A_1\|_F = \sqrt{n-1}$, so Theorem 3 yields an additive tail proportional to $\sqrt{n}$ on top of $\sigma_2$. Without $q = \Omega(\ln n)$ power iterations, a $q=0$ Gaussian range finder suffers $\Theta(\sqrt{n/k})$ spectral-norm error!
2. **High-Coherence Failure of Uniform Column Sampling**: Let $A = e_1 e_1^T \in \mathbb{R}^{n \times n}$ (one nonzero entry $A_{11}=1$, leverage score $\ell_1 = 1$, all other rows $\ell_i = 0$). Sampling $s \ll n$ rows *uniformly* at random misses row $1$ with probability $1 - s/n$, yielding the zero approximation $\tilde{A} = 0$ and **100% relative error**! Remediating this requires either importance sampling proportional to leverage scores $\ell_i$ or preconditioners (SRHT/Count-Sketch) that flatten coherence across all coordinates.
3. **Oversampling Boundary $p=1$ Breakdown**: Setting $p = 1$ in Gaussian RSVD gives inverse-Wishart parameter $\chi^2(2)$, whose reciprocal expectation $\mathbb{E}[1/\chi^2(2)] = \infty$ diverges logarithmically near $0$. Heavy-tailed error spikes actually appear empirically when $p \in \{0, 1\}$ on adversarial $\Omega_1$; $p \ge 5$ stabilizes the tail exponent exponentially in $p$.
4. **JL Lower Bound Tightness (Larsen–Nelson 2017)**: No data-oblivious or even adaptive *nonlinear* map $f: \mathbb{R}^d \to \mathbb{R}^k$ can reduce $k$ below $\Omega(\varepsilon^{-2} \ln(\varepsilon^2 N))$ for $N$ points (when $d = \Omega(\varepsilon^{-2}\ln N)$) without violating $(1 \pm \varepsilon)$ distortion on hard configurations such as $N$ orthogonal basis vectors plus midpoints.
5. **Single-Universal vs $4$-Wise Sign Hash Failure**: Replacing Rademacher $4$-wise independent signs $s(i)$ in Count-Sketch with fixed all-$+1$ signs causes cross-collision bias $\mathbb{E}[\langle Su, Sv \rangle] = \langle u, v \rangle + \frac{1}{k}\sum_{i \neq j} u_i v_j$, turning positive off-diagonal entries into deterministic additive overestimation.

---

## Stage J — Companion Pure Python Implementation Walkthrough

The verified pure Python standard-library module [`randomized_linear_algebra.py`](randomized_linear_algebra.py) builds every primitive from scratch without NumPy/SciPy (providing both functional helpers and unified OOP classes):

- **Linear Algebra Core**: `dot_product(u, v)`, `vector_norm(v)`, `matrix_shape(A)`, `transpose(A)`, `matrix_multiply(A, B)`, `matrix_vector_multiply(A, v)`, `frobenius_norm(A)`, `qr_decomposition(A)` (Modified Gram–Schmidt returning thin $(Q, R)$ with zero-pivot tolerance $10^{-14}$), and `jacobi_symmetric_eigen(M)` (iterative Givens/Jacobi sweeps diagonalizing $M = B^T B$ within tolerance).
- **`JohnsonLindenstrauss(input_dim, target_dim, seed=None)`**: Samples $\Pi_{ij} \sim \mathcal{N}(0, 1/k)$ using `random.gauss(0.0, 1.0 / math.sqrt(k))` (matching Theorem 1 scaling); `.project(v)` and `.project_matrix(X)` map vectors/matrices into $\mathbb{R}^k$, while `.verify_distance_preservation(vectors, eps)` evaluates pairwise relative distortions across all $\binom{N}{2}$ pairs.
- **`CountSketch(input_dim, sketch_size, seed=None)`**: Generates bucket mapping `self.h[j] in range(sketch_size)` and Rademacher signs `self.s[j] in {-1, +1}`; `.sketch_vector(v)` and `.sketch_matrix(A)` execute single-pass $O(\text{nnz})$ accumulation, and `.estimate_inner_product(u, v)` computes $\langle Su, Sv \rangle$.
- **`SubsampledRandomizedHadamardTransform(input_dim, target_dim, seed=None)`**: Pads `input_dim` up to the next power of two $d_{\text{pad}} = 2^t$, executes in-place butterfly recursion in `.fwht(vec)`, and computes $\sqrt{d_{\text{pad}}/k}\, P H_{d_{\text{pad}}} D x$ in `.transform(vec)` without ever materializing $H_{d_{\text{pad}}}$.
- **`RandomizedSVD(target_rank, oversampling=5, power_iterations=2, seed=None)`**: `.decompose(A)` runs the Stage F stabilized power loop with `qr_decomposition` after every $A^T Q$ and $A \tilde{Q}$ step, forms $B = Q^T A$, extracts singular triples via `jacobi_symmetric_eigen(B^T B)` sorted descending, lifts $U = Q \tilde{U}$, and exposes `.low_rank_approximation(A)` and `.reconstruction_relative_error(A)`.
- **Functional Mirror (`randomized_linear_algebra.py`)**: Provides standalone functional counterparts (`gaussian_jl_matrix`, `count_sketch`, `walsh_hadamard_transform`, `srht_project`, `qr_gram_schmidt`, `randomized_range_finder`, `symmetric_jacobi_eigen`, `randomized_svd`, plus `run_self_tests`).

---

## Stage K — Industrial & Scientific Grounding

- **Documented Engineering Systems**:
  - *Out-of-Core & Large-Scale SVD (`scikit-learn`, `fbpca`, `SciPy`)*: Randomized range finding (`Halko–Martinsson–Tropp 2011`) reduces disk and cache passes over dense or sparse interaction matrices from $\Theta(\min(m,n))$ down to $2q+2$ sequential passes.
  - *Scientific Computing & PDE Solvers*: Hierarchical off-diagonal low-rank compressions (`HSS`/`H`-matrices) replace $O(n^3)$ boundary-element dense inversions with $O(n k^2)$ matrix-vector-driven range probes.
  - *Graph Laplacian & Preconditioning Pipelines*: Effective-resistance sparsification ([`03-laplacian-systems-and-spectral-graph-sparsification`](03-laplacian-systems-and-spectral-graph-sparsification/README.md)) underpins fast SDD solvers, circuit simulation netlist reduction, semi-supervised label propagation, and interior-point flow subroutines ([`dynamic-and-nearly-linear-flows`](../../../02-advanced-tda/dynamic-and-nearly-linear-flows/README.md)).
- **Relevant Engineering Roles & Required Skills**: Scientific Computing / HPC Numerical Engineer, Machine Learning Systems Architect, Quantitative Research Engineer; core skills include floating-point conditioning analysis, out-of-core BLAS-3 blocking, Krylov preconditioning, and sketching error budgeting.
- **Reproducible Portfolio Project**: Benchmark `CountSketch` + `QR` preconditioning against unpreconditioned CGLS on sparse $10^5 \times 200$ ill-conditioned regression matrices ($\kappa = 10^8$), logging iteration count vs wall-clock pass count.

---

## Stage L — Cross-Multiverse Connections & Interdisciplinary Boundaries (R3(F))

1. **Why It Belongs**: Diverges from Randomized Algorithms (`01.09`) and Matrix Linear Algebra (`00.1`) when dense or streaming matrices are too large for $O(nd^2)$ exact factorizations or $O(n^3)$ Laplacian solves, replacing exact deterministic passes with oblivious random embeddings and effective-resistance sampling.
2. **What Is Genuinely Algorithmic**: Johnson–Lindenstrauss $\chi^2$ concentration, $O(\text{nnz}(A))$ Count-Sketch via $4$-wise independent signs, Subsampled Randomized Hadamard Transform (SRHT) coherence flattening, Halko–Martinsson–Tropp range-finder with power iterations, Spielman–Srivastava effective-resistance sparsification (`Foster's Theorem`), and Larsen–Nelson adaptive/nonlinear JL lower bounds.
3. **Required Mathematical Foundations**: Linear algebra, SVD/Eckart–Young theorem, Courant–Fischer, PSD cones (`00.1`), Chernoff/Markov/matrix-Chernoff bounds (`01.09`), and graph Laplacians/electrical flows (`02.05`, [`spectral-graph-theory-and-geometric-layouts.md`](../../other-fields/spectral-graph-theory-and-geometric-layouts.md)).
4. **Topics Belonging to a Separate Discipline**: Hardware-specific SIMD/BLAS-3/cuBLAS kernel tiling, floating-point IEEE-754 rounding micro-architecture, and pure infinite-dimensional Banach/Hilbert functional analysis belong outside TDA.
5. **Cross-Branch Knowledge Transfer**:
   - *Upstream*: Linear algebra and probability (`00.1`), concentration/hashing ([`01-core-tda/randomized-algorithms`](../../../01-core-tda/randomized-algorithms/README.md)).
   - *Advanced TDA*: Feeds directly into streaming linear sketches ([`02-advanced-tda/streaming-algorithms-and-linear-sketches`](../../../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md)), metric distortion ([`02-advanced-tda/metric-embeddings-bourgain-and-frt`](../../../02-advanced-tda/metric-embeddings-bourgain-and-frt/README.md)), and nearly-linear electrical-flow/Laplacian solvers ([`02-advanced-tda/dynamic-and-nearly-linear-flows`](../../../02-advanced-tda/dynamic-and-nearly-linear-flows/README.md)).
   - *Stage 03 Siblings*: Connects to Cheeger bounds ([`spectral-graph-theory-and-geometric-layouts.md`](../../other-fields/spectral-graph-theory-and-geometric-layouts.md)), interior-point solvers in OR ([`19-operations-research-and-combinatorial-optimization/README.md`](../19-operations-research-and-combinatorial-optimization/README.md)), AMG/Krylov preconditioning (`03.23`), and OPQ/JL rotations (`03.21`).
6. **What a Student Should Learn**: Derive the JL tail bound and Count-Sketch $4$-wise variance bound, prove HMT singular-value tail decay and Foster's effective-resistance identity, diagnose high-coherence sampling failures, and verify decompositions in [`randomized_linear_algebra.py`](randomized_linear_algebra.py).

---

## Stages M & N — Level 5 Doctoral Preparation & Level 6 Frontier Challenges

- **Level 5 Doctoral Seminar Track** (see [`phd-pathways/README.md`](../../../04-research-frontier/phd-pathways/README.md)):
  1. Derive $O(\text{nnz}(A) + \operatorname{poly}(d/\varepsilon))$ least-squares and ridge regression via Clarkson–Woodruff OSE plus fast leverage-score estimation, verifying spectral preconditioning bounds for iterative CG/LSQR.
  2. Replicate the Spielman–Teng recursive graph-Laplacian preconditioning hierarchy combining spectral sparsification, low-stretch spanning trees, and Chebyshev preconditioning.
  3. Prove distributed matrix-approximation communication lower bounds across $s$ machines (Exercise 7 in [`problems.md`](exercises/problems.md)), showing $\Omega(s k d)$ bits are required to reconstruct rank-$k$ spaces without passing raw matrices.
- **Level 6 Frontier Open Questions** (see [`open-problems/README.md`](../../../04-research-frontier/open-problems/README.md) & [`modern-graph-and-flow-algorithms.md`](../../../04-research-frontier/research-areas/modern-graph-and-flow-algorithms.md)):
  - *Single-Pass High-Accuracy Subspace Tracking under Adaptive Turnstile Streams*: Closing bit-complexity and condition-number gaps when queries can adaptively depend on prior sketch outputs.
  - *Instance-Optimal & Learned Sketching*: Separating worst-case OSE lower bounds from distribution-dependent sparse sketches without losing worst-case stability guarantees.
  - *Deterministic Derandomized Nearly-Linear Solvers*: Removing hidden polylogarithmic factors between randomized spectral sparsifiers and fully deterministic Laplacian/flow solvers (cf. van den Brand et al. FOCS 2023 in Branch 19).

---

## Stage O — Authoritative Verified Bibliography

1. **Johnson, W. B., & Lindenstrauss, J. (1984)**. *Extensions of Lipschitz Mappings into a Hilbert Space*. Contemporary Mathematics, 26:189–206. DOI: `10.1090/conm/026/737400`.
2. **Halko, N., Martinsson, P.-G., & Tropp, J. A. (2011)**. *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*. SIAM Review, 53(2):217–288. DOI: `10.1137/090771806` | arXiv: `0909.4061`.
3. **Mahoney, M. W. (2011)**. *Randomized Algorithms for Matrices and Data*. Foundations and Trends in Machine Learning, 3(2):123–224. DOI: `10.1561/2200000035` | arXiv: `1104.5557`.
4. **Clarkson, K. L., & Woodruff, D. P. (2013)**. *Low Rank Approximation and Regression in Input Sparsity Time*. STOC 2013, pp. 81–90. DOI: `10.1145/2488608.2488620` | arXiv: `1207.6365`.
5. **Woodruff, D. P. (2014)**. *Sketching as a Tool for Numerical Linear Algebra*. Foundations and Trends in Theoretical Computer Science, 10(1–2):1–157. DOI: `10.1561/0400000060` | arXiv: `1411.4357`.
6. **Spielman, D. A., & Teng, S.-H. (2014 / STOC 2004)**. *Nearly-Linear Time Algorithms for Graph Laplacians*. SIAM Journal on Computing, 43(3):845–873. DOI: `10.1137/090771430` | arXiv: `cs/0607105`.
7. **Larsen, K. G., & Nelson, J. (2017)**. *Optimality of the Johnson-Lindenstrauss Lemma*. FOCS 2017, pp. 633–638. DOI: `10.1109/FOCS.2017.64` | arXiv: `1609.02094`.
8. **Alman, J., Duan, R., Vassilevska Williams, V., Xu, Y., Xu, Z., & Zhou, R. (2025)**. *More Asymmetry Yields Faster Matrix Multiplication*. SODA 2025 (bounds $\omega < 2.371339$). DOI: `10.1137/1.9781611978322.63` | arXiv: `2404.16349`.

---

## Stage P — Mastery Verification Checklist

- [ ] Can derive the $\chi^2(k)$ MGF and complete Chernoff upper/lower tail proof of the JL lemma ($k \ge 8\varepsilon^{-2}\ln(2/\delta)$) without notes.
- [ ] Can prove Count-Sketch inner-product unbiasedness via $2$-wise sign independence and variance $\le \frac{2}{k}\|u\|_2^2 \|v\|_2^2$ via $4$-wise independence, and lift it to an OSE via Markov's inequality.
- [ ] Can explain why HMT Theorem 10.5 splits $V^T \Omega = (\Omega_1, \Omega_2)$, why $p \ge 2$ is necessary for $\mathbb{E}[\|\Omega_1^\dagger\|_F^2] = k/(p-1) < \infty$, and how power iteration shrinks tail error via $t \mapsto t^{2q+1}$ convexity.
- [ ] Can prove Foster's Theorem ($\sum_e w_e R_{\text{eff}}(e) = n - 1$) via orthogonal projector idempotence $\Pi_L^2 = \Pi_L$ and explain why effective-resistance sampling bounds $\|Y_j\|_2 = (n-1)/q$.
- [ ] Can diagnose high-coherence failure ($e_1 e_1^T$) under uniform sampling and show how SRHT Hoeffding flattening prevents it.
- [ ] Completed all 7 exercises in [`problems.md`](exercises/problems.md) and verified [`randomized_linear_algebra.py`](randomized_linear_algebra.py) against exact reference decompositions.
