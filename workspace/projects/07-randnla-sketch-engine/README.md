# Practical Project 07: Randomized Numerical Linear Algebra (RandNLA) Sketching Engine

**Identifier**: `07-randnla-sketch-engine`  
**Project Tier**: `Advanced`  
**Difficulty**: `Level 4`  
**Estimated Hours**: `12 hours`  
**Stage / Branch Alignment**: [Stage 03 Branch 15 — Randomized Numerical Linear Algebra (`03-rnla`)](../../../03-beyond-tda/branches/15-randomized-numerical-linear-algebra/README.md) × [Stage 01 — Randomized Algorithms (`01-rand`)](../../../01-core-tda/randomized-algorithms/README.md) × [Stage 02 — Streaming Algorithms & Linear Sketches (`02-streaming`)](../../../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md)  
**Two-Month Roadmap Subset**: `Post-Two-Month Track (Weeks 13–16)`  
**Language**: Pure Python 3.10+ standard library only (zero external dependencies)

---

## 1. Problem Statement & Motivation

Classical dense linear algebra algorithms—Householder QR factorization, exact overdetermined least-squares regression, and Golub–Kahan Singular Value Decomposition (SVD)—incur $\Theta(m d^2)$ or $\Theta(m n^2)$ floating-point operations on an $m \times n$ matrix ($m \ge n$). At large data scales ($m \gg d$), exact orthogonalization destroys input sparsity ("fill-in") and requires repeated full passes over memory.

**Randomized Numerical Linear Algebra (RandNLA)** overcomes these deterministic bottlenecks using **Oblivious Subspace Embeddings (OSEs)** and **Randomized Range Finding** in [`project.py`](project.py):
1. **Input-Sparsity Subspace Embedding (`CountSketchEmbedder`)**: Given a sparse or tall-and-skinny matrix $A \in \mathbb{R}^{m \times d}$, applies a sparse matrix $S \in \mathbb{R}^{s \times m}$ with one non-zero Rademacher sign per column so $S A$ runs in $O(\mathrm{nnz}(A))$ time (dense & COO interfaces) while preserving subspace norms within $(1 \pm \varepsilon)$.
2. **Structured Fast Embedding (`SRHTEmbedder`)**: Applies the Subsampled Randomized Hadamard Transform $\Pi = \sqrt{\frac{M}{s}} P H_M D$ via an $O(M \log M)$ in-place Fast Walsh–Hadamard butterfly (`fwht_inplace`, $M = 2^{\lceil \log_2 m \rceil}$) to flatten high-leverage rows before uniform coordinate subsampling.
3. **Sketched Overdetermined Least Squares (`solve_sketched_ols`, `solve_sketch_and_precondition_ols`)**:
   - *Sketch-and-Solve*: $\hat{x} = \arg\min_{x} \|(S A) x - (S b)\|_2$, cutting QR cost from $O(m d^2)$ to $O(\mathrm{nnz}(A) + s d^2)$ with $(1 + \varepsilon)$ residual optimality.
   - *Sketch-and-Precondition*: Extracts $R_s$ from thin QR of $S A$ to right-precondition Conjugate Gradient on the normal equations, driving condition number $\kappa(A R_s^{-1}) \le \frac{1+\varepsilon}{1-\varepsilon}$ for machine-precision convergence in $O(\log(1/\text{tol}))$ steps.
4. **Power-Iterated Randomized SVD (`randomized_svd`)**: Computes rank-$k$ $U, \Sigma, V^T$ matching the Eckart–Young–Mirsky optimum (`eckart_young_errors`) via orthonormalized subspace iteration.

### System Architecture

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

## 2. Mathematical Foundations & Algorithms

### 2.1 Oblivious Subspace Embedding & Least-Squares Reduction

A random matrix $S \in \mathbb{R}^{s \times m}$ is an $(\varepsilon, \delta, d)$-**Oblivious Subspace Embedding** if, for any fixed $d$-dimensional subspace $\mathcal{U} \subset \mathbb{R}^m$ with orthonormal basis $U \in \mathbb{R}^{m \times d}$:
$$\Pr\left[\forall y \in \mathbb{R}^d,\; (1 - \varepsilon)\|U y\|_2^2 \le \|S U y\|_2^2 \le (1 + \varepsilon)\|U y\|_2^2\right] \ge 1 - \delta,$$
equivalently $\|U^T S^T S U - I_d\|_2 \le \varepsilon$.

**Theorem (Sarlós 2006 / Clarkson–Woodruff 2013)**:
Let $\mathcal{U} = \operatorname{span}(A, b)$ have dimension at most $d + 1$, and let $S$ be an $(\varepsilon', \delta, d+1)$-OSE with $\varepsilon' = O(\sqrt{\varepsilon})$. If $\hat{x} = \arg\min_{x \in \mathbb{R}^d} \|S(A x - b)\|_2$ and $x^* = \arg\min_{x \in \mathbb{R}^d} \|A x - b\|_2$, then with probability at least $1 - \delta$:
$$\|A \hat{x} - b\|_2 \le (1 + \varepsilon) \|A x^* - b\|_2.$$
- **CountSketch** achieves this with $s = O(d^2 / (\varepsilon^2 \delta))$ rows in **$O(\mathrm{nnz}(A))$** time (Clarkson & Woodruff, *STOC* 2013).
- **SRHT** flattens row coherence via the Parseval-isometric Hadamard transform $\|H_M D x\|_2 = \sqrt{M}\|x\|_2$, achieving OSE guarantees with $s = O((d + \log m) \varepsilon^{-2} \log(d / \delta))$ rows in **$O(d \, m \log m)$** time (Tropp 2011).

### 2.2 Halko–Martinsson–Tropp Power-Iterated Randomized SVD

For $A \in \mathbb{R}^{m \times n}$, target rank $k$, oversampling $p \ge 2$, and $q$ subspace power iterations producing orthonormal basis $Q$ spanning $\operatorname{range}((A A^T)^q A \Omega)$:
$$\mathbb{E}\left[\|A - Q Q^T A\|_2\right] \le \left(1 + \sqrt{\frac{k}{p - 1}} + \frac{e\sqrt{k+p}}{p}\sqrt{\min(m,n)-k}\right)^{\frac{1}{2q+1}} \sigma_{k+1}(A).$$
Orthonormalizing via Householder QR at every half-step prevents numerical rank collapse of trailing singular modes while amplifying the spectral gap $(\sigma_{k+1} / \sigma_j)^{2q+1}$.

---

## 3. Evidence-Backed Real-World Relevance

| Organization / Library | Engineering Domain | Documented Deployment & Verifiable Public Reference |
| :--- | :--- | :--- |
| **`scikit-learn` (`randomized_svd`)** | Enterprise Data Science & ML Pipelines | Implements two-stage Halko–Martinsson–Tropp range finding with power iterations for truncated SVD and large sparse PCA (Pedregosa et al., *JMLR* 2011). |
| **Meta (`fbpca`) & LBNL / UC Berkeley (`RandBLAS` / `RandLAPACK`)** | Large-Scale Matrix Analytics & HPC Linear Algebra | `fbpca` implements randomized PCA/SVD (Szlam, Kluger & Tygert 2014); `RandBLAS` standardizes oblivious CountSketch/SRHT primitives atop BLAS/LAPACK (Murray et al., arXiv:2302.11474). |
| **Apache Spark MLlib (`RowMatrix.computeSVD`)** | Distributed Tall-and-Skinny Factorizations | Computes distributed low-rank matrix factorizations across worker partitions with minimized shuffle volume (Meng et al., *JMLR* 2016). |
| **Avron, Maymounkov & Toledo (`Blendenpik`)** | High-Performance Numerical Linear Algebra | Demonstrated that randomized Walsh–Hadamard/DCT preconditioning + LSQR/CG outperforms LAPACK exact QR on tall-and-skinny overdetermined systems (*SIAM J. Sci. Comput.* 2010). |

**Systems Engineering Trade-Offs**: Pure Python nested lists expose exact algebraic mechanics and `O(nnz(A))` COO sparsity scaling without dependencies, whereas production `RandBLAS`/`Blendenpik` kernels rely on cache-blocked BLAS Level-3 (`GEMM`) and SIMD butterfly routines to saturate memory bandwidth.

---

## 4. Testing Strategy

Automated verification in [`test_randnla_sketch_engine.py`](test_randnla_sketch_engine.py) (`TestProject07RandNLA`) covers all four [`integrative-project-design`](../../../.agents/skills/integrative-project-design/SKILL.md) tiers:

1. **Smoke / Minimal Inputs**: `test_empty_and_invalid_inputs_raise_value_error` checks empty matrices, mismatched RHS dimensions, `sketch_dim=1` bounds, `target_rank=0`, and negative oversampling validation guards across all solvers.
2. **Differential / Oracle Baseline Comparison**: `test_sketched_ols_and_preconditioned_cg_accuracy` compares `solve_sketched_ols` (CountSketch & SRHT, `<= 1.15 * exact.residual_norm`) and `solve_sketch_and_precondition_ols` (`1e-8` residual match, `1e-7` coefficient match) against exact Householder QR (`solve_exact_ols_qr`); `test_randomized_svd_eckart_young_and_orthonormality` checks $q=2$ against exact Jacobi `eckart_young_errors`.
3. **Boundary & Pathological Cases**: `test_srht_fwht_parseval_and_padding` validates non-power-of-two zero padding (`m=300 -> padded_m=512`); `test_rank_deficient_and_zero_matrix_svd` verifies zero matrices and rank-2 matrices requested at `target_rank=4` yield zero NaNs and exact orthonormal bases.
4. **Structural Invariants**: `test_countsketch_unbiased_inner_product_and_sparse_coo` verifies unbiased inner-product expectation and dense-vs-COO equivalence to `1e-12`; `test_srht_fwht_parseval_and_padding` enforces Parseval isometry $\|H_M x\|_2^2 = M \|x\|_2^2$; `test_randomized_svd` enforces $U^T U = I_k$ and $V^T V = I_k$.

```bash
python3 -B -m unittest workspace/projects/07-randnla-sketch-engine/test_randnla_sketch_engine.py -v
```

---

## 5. Benchmark Protocol

[`benchmark.py`](benchmark.py) executes three scaling experiments with `tracemalloc` peak memory (`KB`):
- **Part 1 — Overdetermined OLS Scaling**: $m \in \{400, 800, 1600, 3200, 4800\}$, $d = 12$, $s = 160$ comparing Exact QR, CountSketch OLS, SRHT OLS, and Blendenpik Sketch-and-Precondition PCG (`Exact / (m * d^2)` convergence).
- **Part 1b — Input-Sparsity COO Sweep**: $5\%$ nonzero density across $m \in \{800, 1600, 3200, 6400\}$, validating `COO / nnz(A)` linearity and max abs diff $\le 10^{-12}$ vs. dense CountSketch.
- **Part 2 — Randomized SVD Subspace Iteration**: $(m, n) \in \{(32, 24), (64, 48), (128, 96)\}$ at $k = 4, p = 6, q \in \{0, 1, 2\}$, tracking spectral/Frobenius ratios against Eckart–Young.

```bash
python3 -B workspace/projects/07-randnla-sketch-engine/benchmark.py
```

---

## 6. Evaluation Criteria & Rubric

Passing requires **100% unit test pass rate** (`6/6` tests) and a total score $\ge 80/100$:

| Criterion | Max Points | Grading Standard |
| :--- | :---: | :--- |
| **Correctness & Algorithmic Invariants** | 35 | FWHT Parseval identity holds to $10^{-9}$; COO matches dense CountSketch to $10^{-12}$; Preconditioned CG achieves $10^{-7}$ exact QR coefficient match; SVD factors orthonormal to $10^{-8}$ even on zero/rank-deficient inputs. |
| **Asymptotic & Empirical Scaling** | 25 | `COO / nnz(A)` scales linearly; Sketch-and-Solve / PCG beats dense QR on tall $m \gg d$ systems; $q=2$ power iterations tighten spectral ratio toward $1.0\times$ Eckart–Young. |
| **Mathematical Documentation & Proofs** | 20 | Accurate derivation of $(\varepsilon, \delta, d)$-OSE condition, Sarlós/Clarkson–Woodruff least-squares reduction, SRHT coherence flattening, and HMT spectral-gap exponent $1/(2q+1)$. |
| **Edge Cases & Pure-Python Code Quality** | 20 | Pure Python 3.10+ stdlib only, complete type hints, non-power-of-two FWHT padding, rank-deficiency guards, and clean error raising. |
| **Total** | **100** | **Pass threshold: $\ge 80/100$ with zero failing tests** |

---

## 7. Deliverables

- [ ] [`project.py`](project.py): Pure-Python Householder QR, Cyclic Jacobi SVD, `CountSketchEmbedder`, `SRHTEmbedder`, sketched/preconditioned OLS solvers, and `randomized_svd`.
- [ ] [`test_randnla_sketch_engine.py`](test_randnla_sketch_engine.py): Passing `unittest` suite across all 6 unit tests.
- [ ] [`benchmark.py`](benchmark.py): Clean exit-0 benchmark log across OLS, sparse COO, and power-iterated SVD scaling.
- [ ] Short analytical note explaining why preconditioned CG recovers machine precision even when sketch dimension $s$ only gives $\varepsilon \approx 0.2$ in Sketch-and-Solve.

---

## 8. Skills Demonstrated

- **Algorithmic Skills**: Oblivious subspace embeddings (CountSketch, SRHT), Fast Walsh–Hadamard butterfly transforms, preconditioned Conjugate Gradient, randomized range finding, Eckart–Young spectral bounds.
- **Systems Engineering Skills**: Input-sparsity COO matrix traversal, numerical conditioning and QR stability, differential verification against exact Householder/Jacobi oracles, `tracemalloc` profiling.
- **Related Engineering Domains**: Numerical linear algebra libraries, large-scale machine learning systems, scientific data-compression pipelines.

---

## 9. Two-Month Roadmap Fit & File Organization

- **Catalog Reference**: [`docs/projects-catalog.md`](../../../docs/projects-catalog.md)
- **Two-Month Schedule Placement**: **Post-Two-Month Track (Weeks 13–16, Advanced Tier)** — follow-on capstone synthesizing Stage 01/02 sketching with Stage 03 Branch 15.
- **Prerequisites**: [`01-core-tda/randomized-algorithms/`](../../../01-core-tda/randomized-algorithms/README.md) (`01-rand`), [`02-advanced-tda/streaming-algorithms-and-linear-sketches/`](../../../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md) (`02-streaming`), [`03-beyond-tda/branches/15-randomized-numerical-linear-algebra/`](../../../03-beyond-tda/branches/15-randomized-numerical-linear-algebra/README.md) (`03-rnla`).

| File | Description |
| :--- | :--- |
| [`project.py`](project.py) | Pure Python 3.10+ stdlib implementations of Householder QR, Cyclic Jacobi SVD, `CountSketchEmbedder`, `SRHTEmbedder`, Sketched & Preconditioned OLS, and `randomized_svd`. |
| [`test_randnla_sketch_engine.py`](test_randnla_sketch_engine.py) | 6 unit tests verifying CountSketch unbiasedness/COO parity, FWHT Parseval & padding, OLS/PCG accuracy, Eckart–Young RSVD bounds, invalid inputs, and rank-deficient matrices. |
| [`benchmark.py`](benchmark.py) | Multi-part benchmark profiling exact QR vs. sketched OLS, COO $O(\mathrm{nnz}(A))$ scaling, and $q \in \{0,1,2\}$ RSVD scaling with `tracemalloc`. |

```bash
# Run unit test suite
python3 -B -m unittest workspace/projects/07-randnla-sketch-engine/test_randnla_sketch_engine.py -v

# Run empirical OLS, COO sparsity, and Randomized SVD benchmark
python3 -B workspace/projects/07-randnla-sketch-engine/benchmark.py
```
