# Practical Project 07: Randomized Numerical Linear Algebra (RandNLA) Sketching Engine

**Identifier**: `07-randnla-sketch-engine`  
**Branch Alignment**: [Branch 15: Randomized Numerical Linear Algebra (`03.15`)](../../../03-beyond-tda/branches/15-randomized-numerical-linear-algebra/README.md) + [Stage 02 Streaming & Linear Sketches (`02.08`)](../../../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md)  
**Standard**: AGENTS.md Rules 3, 4, 6, 9, 10 & `integrative-project-design` Protocol  
**Language**: Pure Python 3 standard library only (zero external dependencies)

---

## 1. Problem Statement & Motivation

Classical dense linear algebra algorithms—Householder QR factorization, exact overdetermined least-squares regression, and Golub-Kahan Singular Value Decomposition (SVD)—incur $\Theta(m d^2)$ or $\Theta(m n^2)$ floating-point operations on an $m \times n$ matrix ($m \ge n$). At modern machine learning and scientific data scales ($m \gg d$), exact orthogonalization destroys input sparsity ("fill-in") and requires repeated full passes over memory.

**Randomized Numerical Linear Algebra (RandNLA)** overcomes these deterministic bottlenecks using **Oblivious Subspace Embeddings (OSEs)** and **Randomized Range Finding**:

1. **Input-Sparsity Subspace Embedding (CountSketch)**: Given a sparse or tall-and-skinny matrix $A \in \mathbb{R}^{m \times d}$, construct a random sparse matrix $S \in \mathbb{R}^{s \times m}$ with one non-zero Rademacher entry per column so that $S A$ is computed in $O(\mathrm{nnz}(A))$ time and preserves every vector norm in $\operatorname{range}(A)$ within $(1 \pm \varepsilon)$.
2. **Structured Fast Embedding (SRHT)**: Apply the Subsampled Randomized Hadamard Transform $\Pi = \sqrt{\frac{M}{s}} P H_M D$ using an $O(M \log M)$ iterative Fast Walsh-Hadamard butterfly transform ($M = 2^{\lceil \log_2 m \rceil}$) to flatten high-leverage rows before uniform coordinate subsampling.
3. **Sketched Overdetermined Least Squares ($m \gg d$)**:
   - *Sketch-and-Solve*: $\hat{x} = \arg\min_{x} \|(S A) x - (S b)\|_2$, reducing QR cost from $O(m d^2)$ to $O(\mathrm{nnz}(A) + s d^2)$ with provable $(1 + \varepsilon)$ residual optimality.
   - *Sketch-and-Precondition*: Extract $R_s$ from thin QR of $S A$ to precondition Conjugate Gradient on the normal equations, driving condition number $\kappa(A R_s^{-1}) \le \frac{1+\varepsilon}{1-\varepsilon}$ for machine-precision convergence in $O(\log(1/\text{tol}))$ iterations.
4. **Power-Iterated Randomized SVD**: Compute an approximate rank-$k$ decomposition $A \approx U \Sigma V^T$ matching the Eckart-Young-Mirsky optimum $\|A - A_k\|_F$ and spectral decay $\|A - A_k\|_2$ via two-stage projection and orthonormalized subspace iteration.

---

## 2. System Architecture

```text
                       +---------------------------------------+
                       | Input Matrix A in R^(m x d), b in R^m |
                       +---------------------------------------+
                                           |
             +-----------------------------+-----------------------------+
             |                                                           |
             v                                                           v
+------------------------------+                           +------------------------------+
| Oblivious Sketching Engine   |                           | Randomized SVD Engine        |
| 1. CountSketch: O(nnz(A))    |                           | 1. Gaussian Probe Omega      |
| 2. SRHT (FWHT): O(d m log m) |                           | 2. q Subspace Power Steps    |
+------------------------------+                           |    with Householder QR       |
             |                                             | 3. Small Dense Jacobi SVD    |
             +--------------------+                        |    on B = Q^T A in R^(l x n) |
             |                    |                        +------------------------------+
             v                    v                                      |
+---------------------+  +-----------------------+                       v
| Sketch-and-Solve    |  | Sketch-and-Precond.   |         [Rank-k U, Sigma, V^T +
| QR(S A) -> x_hat    |  | Precond. CG via R_s   |          Exact Eckart-Young
| (1 + eps) Optimal   |  | Machine-Precision OLS |          Spectral & Frob Checks]
+---------------------+  +-----------------------+
```

---

## 3. Mathematical Guarantees & Core Theorems

### 3.1 Oblivious Subspace Embedding & Least-Squares Reduction

A random matrix $S \in \mathbb{R}^{s \times m}$ is an $(\varepsilon, \delta, d)$-**Oblivious Subspace Embedding** if, for any fixed $d$-dimensional subspace $\mathcal{U} \subset \mathbb{R}^m$ with orthonormal basis $U \in \mathbb{R}^{m \times d}$:
$$\Pr\left[\forall y \in \mathbb{R}^d,\; (1 - \varepsilon)\|U y\|_2^2 \le \|S U y\|_2^2 \le (1 + \varepsilon)\|U y\|_2^2\right] \ge 1 - \delta,$$
equivalently $\|U^T S^T S U - I_d\|_2 \le \varepsilon$.

**Theorem (Sarlós 2006 / Clarkson-Woodruff 2013)**:
Let $\mathcal{U} = \operatorname{span}(A, b)$ have dimension at most $d + 1$, and let $S$ be an $(\varepsilon', \delta, d+1)$-OSE with $\varepsilon' = O(\sqrt{\varepsilon})$. If $\hat{x} = \arg\min_{x \in \mathbb{R}^d} \|S(A x - b)\|_2$ and $x^* = \arg\min_{x \in \mathbb{R}^d} \|A x - b\|_2$, then with probability at least $1 - \delta$:
$$\|A \hat{x} - b\|_2 \le (1 + \varepsilon) \|A x^* - b\|_2.$$
- **CountSketch** achieves this with $s = O(d^2 / (\varepsilon^2 \delta))$ rows in **$O(\mathrm{nnz}(A))$** time (Clarkson & Woodruff, *STOC* 2013).
- **SRHT** flattens coherence via the Parseval-isometric Hadamard transform $\|H_M D x\|_2 = \sqrt{M}\|x\|_2$, achieving OSE guarantees with $s = O((d + \log m) \varepsilon^{-2} \log(d / \delta))$ rows in **$O(d \, m \log m)$** time (Tropp 2011).

### 3.2 Halko-Martinsson-Tropp Power-Iterated Randomized SVD

For $A \in \mathbb{R}^{m \times n}$, target rank $k$, oversampling $p \ge 2$, and $q$ subspace power iterations producing orthonormal basis $Q$ spanning $\operatorname{range}((A A^T)^q A \Omega)$:
$$\mathbb{E}\left[\|A - Q Q^T A\|_2\right] \le \left(1 + \sqrt{\frac{k}{p - 1}} + \frac{e\sqrt{k+p}}{p}\sqrt{\min(m,n)-k}\right)^{\frac{1}{2q+1}} \sigma_{k+1}(A).$$
Notice how orthonormalizing at every half-step ($Z = A^T Q \to \text{QR}$, $Y = A Q_z \to \text{QR}$) prevents numerical rank collapse of trailing singular modes while amplifying the spectral gap $\left(\sigma_{k+1} / \sigma_j\right)^{2q+1}$.

---

## 4. Documented Industrial Deployments

| Organization / Library | Engineering Domain | Verified Deployment |
| :--- | :--- | :--- |
| **scikit-learn (`randomized_svd`)** | Enterprise Data Science & ML Pipelines | Implements two-stage Halko-Martinsson-Tropp range finding with power iterations for truncated SVD and large sparse PCA (Pedregosa et al., *JMLR* 2011). |
| **Meta (`fbpca`) & LBNL/UC Berkeley (`RandBLAS` / `RandLAPACK`)** | Large-Scale Matrix Analytics & HPC Linear Algebra | `fbpca` implements randomized PCA/SVD (Szlam, Kluger & Tygert 2014); `RandBLAS` standardizes oblivious CountSketch/SRHT sketching primitives atop BLAS/LAPACK (Murray et al., arXiv:2302.11474). |
| **Apache Spark MLlib (`RowMatrix.computeSVD`)** | Distributed Tall-and-Skinny Factorizations | Computes distributed low-rank matrix factorizations across worker partitions with minimized shuffle volume (Meng et al., *JMLR* 2016). |

---

## 5. File Organization & Execution

| File | Description |
| :--- | :--- |
| [`project.py`](project.py) | Pure Python 3 standard-library implementations of Householder QR, Cyclic Jacobi SVD reference, `CountSketchEmbedder` (dense & COO sparse), `SRHTEmbedder` (FWHT butterfly), Sketched OLS (`sketch_and_solve` & `sketch_and_precondition`), `randomized_svd`, and empirical benchmark runner. |
| [`README.md`](README.md) | Architectural specification, mathematical guarantees, and execution guide. |

### Execution Instructions

```bash
# Run empirical OLS speedup and Randomized SVD spectral/Frobenius benchmark
python3 workspace/projects/07-randnla-sketch-engine/project.py

# Run unified capstone project test suite (including Project 07 verification tests)
python3 workspace/projects/test_all_projects.py -v
```
