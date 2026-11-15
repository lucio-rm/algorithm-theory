# Branch 15: Randomized Numerical Linear Algebra (RandNLA) & Linear Sketching

**Disciplinary Code**: `03.15`  
**Parent Stage**: Stage 03 (Beyond Theory of Algorithms & The Multiverse)  
**Classification**: Algorithmic Intensive Neighbor  
**Divergence Origin**: Core TDA Topic `01.07` (Randomized Algorithms) and Stage 02 `02.04` (Streaming Algorithms & Linear Sketches)  
**Companion Implementation**: [`randomized_nla.py`](randomized_nla.py)  
**Verification Suite**: `tests/test_all_algorithms.py::TestStage03BeyondTDA::test_randomized_nla`

---

## 1. Stage A — Intuition & The Computational Bottleneck

### 1.1 The Classical Matrix Factorization Wall
In classical numerical linear algebra (NLA), fundamental matrix factorizations—such as Singular Value Decomposition (SVD), Principal Component Analysis (PCA), QR factorization, and ordinary least-squares regression—are solved using deterministic orthogonal transformations (Householder reflections, Givens rotations, Lanczos iterations). 

For an $m \times n$ matrix $A$ (assume without loss of generality $m \ge n$):
- Computing the exact full SVD requires $\Theta(m n^2)$ floating-point operations.
- Solving overdetermined linear regression $\min_x \|A x - b\|_2$ requires $\Theta(m n^2)$ flops.
- Truncated rank-$k$ approximation via deterministic Lanczos or Krylov subspace methods requires $O(m n k)$ operations per iteration, requiring $O(k)$ passes over the matrix from slow disk or distributed storage.

In modern applications (genomic sequencing, high-dimensional web graphs, large-scale deep learning embeddings, telescope surveys), matrices easily have dimensions $m, n \in [10^6, 10^9]$. When $m = 10^7$ and $n = 10^4$, a cubic or super-quadratic complexity of $m n^2 = 10^{15}$ operations becomes computationally intractable. Moreover, data is frequently sparse ($\text{nnz}(A) \ll m n$), yet classical algorithms immediately destroy sparsity during orthogonalization ("fill-in").

### 1.2 The Core Algorithmic Idea: Random Dimension Reduction & Oblivious Sketching
**Randomized Numerical Linear Algebra (RandNLA)** breaks this computational bottleneck by trading exact analytical solutions for $(1 \pm \varepsilon)$-provably approximate solutions running in **input-sparsity time** $O(\text{nnz}(A) + \text{poly}(k/\varepsilon))$.

The paradigm rests on three algorithmic mechanisms:
1. **Oblivious Linear Sketching**: Premultiplying or postmultiplying $A$ by an oblivious random matrix $S \in \mathbb{R}^{k \times m}$ where $k \ll m$. Because $S$ is generated independently of the data $A$, $S$ acts as a random metric-preserving lens.
2. **Subspace Embeddings**: The sketch matrix $S$ preserves the Euclidean geometry of an entire $d$-dimensional subspace simultaneously:
   $$\forall x \in \mathbb{R}^d, \quad (1 - \varepsilon)\|A x\|_2^2 \le \|S A x\|_2^2 \le (1 + \varepsilon)\|A x\|_2^2$$
3. **Randomized Range Finding & Two-Stage Factorization**: By probing the range of $A$ with a small number $l = k + p$ of random Gaussian or Fourier vectors $Y = A \Omega$, the orthogonal projector $Q = \text{orth}(Y)$ captures nearly all the spectral energy of the top-$k$ singular subspace.

```mermaid
flowchart TD
    A["Input Matrix A in R^(m x n)"] --> RangeFinder["1. Randomized Range Finder: Y = A * Omega"]
    Omega["Gaussian / SRHT Test Matrix Omega in R^(n x l)"] --> RangeFinder
    RangeFinder --> QR["2. Orthonormalization: Q = qr(Y) in R^(m x l)"]
    QR --> Projection["3. Small Matrix Projection: B = Q^T * A in R^(l x n)"]
    A --> Projection
    Projection --> SmallSVD["4. Small Dense SVD: B = U_tilde * Sigma * V^T"]
    SmallSVD --> Synthesis["5. Reconstruct Singular Vectors: U = Q * U_tilde"]
    Synthesis --> Output["Rank-k Approximation: A_k = U * Sigma * V^T"]
```

---

## 2. Stage B — Small Worked Numerical Example

Consider a concrete low-rank matrix $A \in \mathbb{R}^{4 \times 3}$ with target rank $k = 1$:
$$A = \begin{pmatrix} 2 & 4 & 2 \\ 1 & 2 & 1 \\ 4 & 8 & 4 \\ 2 & 4 & 2 \end{pmatrix}$$
Notice that every row of $A$ is a scalar multiple of $(1, 2, 1)$, so $A$ has exact rank 1.

### Step 1: Draw Random Test Matrix $\Omega$
We choose oversampling $p = 1$, setting $l = k + p = 2$.
Sample random vector $\Omega \in \mathbb{R}^{3 \times 2}$:
$$\Omega = \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{pmatrix}$$

### Step 2: Form Sample Matrix $Y = A \Omega$
$$Y = \begin{pmatrix} 2 & 4 & 2 \\ 1 & 2 & 1 \\ 4 & 8 & 4 \\ 2 & 4 & 2 \end{pmatrix} \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{pmatrix} = \begin{pmatrix} 4 & 6 \\ 2 & 3 \\ 8 & 12 \\ 4 & 6 \end{pmatrix}$$

### Step 3: Compute Orthonormal Basis $Q$ via QR Decomposition
Notice that column 2 is $1.5 \times$ column 1.
The first column is $v_1 = (4, 2, 8, 4)^T$.
Norm $\|v_1\|_2 = \sqrt{16 + 4 + 64 + 16} = \sqrt{100} = 10$.
Normalized first basis vector:
$$q_1 = \frac{1}{10} (4, 2, 8, 4)^T = (0.4, 0.2, 0.8, 0.4)^T$$
Because the second column of $Y$ is linearly dependent on $q_1$, the orthogonal component after Gram-Schmidt projection is 0 (or an arbitrary orthogonal vector to complete the basis). Thus $Q = (q_1) \in \mathbb{R}^{4 \times 1}$.

### Step 4: Project $A$ onto Lower-Dimensional Space $B = Q^T A$
$$B = q_1^T A = \begin{pmatrix} 0.4 & 0.2 & 0.8 & 0.4 \end{pmatrix} \begin{pmatrix} 2 & 4 & 2 \\ 1 & 2 & 1 \\ 4 & 8 & 4 \\ 2 & 4 & 2 \end{pmatrix}$$
$$B = \begin{pmatrix} 0.4(2) + 0.2(1) + 0.8(4) + 0.4(2) & 0.4(4) + 0.2(2) + 0.8(8) + 0.4(4) & 0.4(2) + 0.2(1) + 0.8(4) + 0.4(2) \end{pmatrix}$$
$$B = \begin{pmatrix} 0.8 + 0.2 + 3.2 + 0.8 & 1.6 + 0.4 + 6.4 + 1.6 & 0.8 + 0.2 + 3.2 + 0.8 \end{pmatrix} = \begin{pmatrix} 5 & 10 & 5 \end{pmatrix}$$

### Step 5: Compute SVD of Small Matrix $B$
Matrix $B$ is $1 \times 3$.
Norm $\|B\|_2 = \sqrt{25 + 100 + 25} = \sqrt{150} = 5\sqrt{6} \approx 12.247$.
Singular value $\sigma_1 = 5\sqrt{6}$.
Right singular vector $v_1 = \frac{1}{5\sqrt{6}} (5, 10, 5) = \frac{1}{\sqrt{6}} (1, 2, 1)$.
Left singular vector of $B$: $\tilde{u}_1 = (1)$.
Left singular vector of $A$: $u_1 = Q \tilde{u}_1 = q_1 = (0.4, 0.2, 0.8, 0.4)^T$.

### Step 6: Reconstruction Verification
$$A_1 = \sigma_1 u_1 v_1^T = (5\sqrt{6}) \begin{pmatrix} 0.4 \\ 0.2 \\ 0.8 \\ 0.4 \end{pmatrix} \frac{1}{\sqrt{6}} \begin{pmatrix} 1 & 2 & 1 \end{pmatrix} = 5 \begin{pmatrix} 0.4 \\ 0.2 \\ 0.8 \\ 0.4 \end{pmatrix} \begin{pmatrix} 1 & 2 & 1 \end{pmatrix} = \begin{pmatrix} 2 \\ 1 \\ 4 \\ 2 \end{pmatrix} \begin{pmatrix} 1 & 2 & 1 \end{pmatrix} = \begin{pmatrix} 2 & 4 & 2 \\ 1 & 2 & 1 \\ 4 & 8 & 4 \\ 2 & 4 & 2 \end{pmatrix} = A$$
The randomized SVD achieved **zero reconstruction error** with a single random probe!

---

## 3. Stage C — Visual Walkthrough & State Trace

```
========================================================================================
RANDOMIZED SVD RANGE FINDER WITH SUBSPACE POWER ITERATION
========================================================================================

Matrix A (m x n)  [Large Data Space]
  │
  ├──► [Sample Random Omega] ~ N(0, 1) in R^(n x l)
  │
  ├──► Compute Y_0 = A * Omega
  │
  ├──► Power Iterations (q = 1, 2) to amplify spectral gap:
  │      Iteration 1:
  │        Q_0, _ = QR(Y_0)           [Re-orthogonalize to prevent float overflow]
  │        Y_tilde = A^T * Q_0
  │        Q_tilde, _ = QR(Y_tilde)
  │        Y_1 = A * Q_tilde
  │        Q_1, _ = QR(Y_1)
  │
  ├──► Final Orthonormal Basis Q in R^(m x l)
  │
  ├──► Project: B = Q^T * A  in R^(l x n)    [Dimension: l << min(m, n)]
  │
  ├──► Dense SVD of small B:
  │        B = U_tilde * Sigma * V^T
  │
  └──► Lift Singular Vectors: U = Q * U_tilde in R^(m x k)
       Result: A_k = U * Sigma * V^T
========================================================================================
```

---

## 4. Stage D — Necessary Mathematical Foundations

### 4.1 Matrix Norms & Spectral Theory
Let $A \in \mathbb{R}^{m \times n}$ with singular value decomposition $A = U \Sigma V^T = \sum_{i=1}^{\min(m, n)} \sigma_i u_i v_i^T$, where $\sigma_1 \ge \sigma_2 \ge \dots \ge 0$.
- **Spectral Norm**: $\|A\|_2 = \sigma_1 = \max_{x \ne 0} \frac{\|A x\|_2}{\|x\|_2}$.
- **Frobenius Norm**: $\|A\|_F = \sqrt{\sum_{i,j} A_{ij}^2} = \sqrt{\text{Tr}(A^T A)} = \sqrt{\sum_i \sigma_i^2}$.
- **Schatten-$p$ Norm**: $\|A\|_p = \left( \sum_i \sigma_i^p \right)^{1/p}$. Note $\|A\|_\infty = \|A\|_2$ and $\|A\|_2 = \|A\|_F$.
- **Eckart-Young-Mirsky Theorem**: For any $k < \text{rank}(A)$, the optimal rank-$k$ approximation under both spectral and Frobenius norms is $A_k = \sum_{i=1}^k \sigma_i u_i v_i^T$:
  $$\min_{\text{rank}(X) \le k} \|A - X\|_2 = \|A - A_k\|_2 = \sigma_{k+1}$$
  $$\min_{\text{rank}(X) \le k} \|A - X\|_F = \|A - A_k\|_F = \sqrt{\sum_{j=k+1}^{\min(m,n)} \sigma_j^2}$$

### 4.2 Concentration of Measure in High Dimensions
- **Johnson-Lindenstrauss Lemma (1984)**: For any set $X \subset \mathbb{R}^d$ of $|X| = N$ points and $\varepsilon \in (0, 1)$, there exists a linear map $f: \mathbb{R}^d \to \mathbb{R}^k$ with $k = O(\varepsilon^{-2} \ln N)$ such that:
  $$\forall u, v \in X, \quad (1 - \varepsilon)\|u - v\|_2^2 \le \|f(u) - f(v)\|_2^2 \le (1 + \varepsilon)\|u - v\|_2^2$$
- **Hanson-Wright Inequality**: For a random vector $X = (X_1, \dots, X_n)$ of independent mean-zero sub-Gaussian variables and symmetric matrix $M \in \mathbb{R}^{n \times n}$:
  $$\mathbb{P}\left( |X^T M X - \mathbb{E}[X^T M X]| > t \right) \le 2 \exp\left( -c \min\left( \frac{t^2}{K^4 \|M\|_F^2}, \frac{t}{K^2 \|M\|_2} \right) \right)$$

---

## 5. Stage E — Formal Problem Model

### 5.1 Low-Rank Approximation Problem
Given matrix $A \in \mathbb{R}^{m \times n}$, target rank $k \ll \min(m, n)$, and error tolerance $\varepsilon > 0$:
Compute matrix $\tilde{A}_k$ of rank at most $k$ satisfying:
$$\|A - \tilde{A}_k\|_F \le (1 + \varepsilon) \min_{\text{rank}(X) \le k} \|A - X\|_F$$
with probability at least $1 - \delta$.

### 5.2 Oblivious Subspace Embedding (OSE)
A distribution $\mathcal{D}$ over matrices $S \in \mathbb{R}^{k \times m}$ is an $(\varepsilon, \delta, d)$-OSE if for any fixed $d$-dimensional subspace $\mathcal{W} \subset \mathbb{R}^m$, a matrix $S \sim \mathcal{D}$ satisfies:
$$\mathbb{P}_{S \sim \mathcal{D}}\left( \forall x \in \mathcal{W}, \; (1 - \varepsilon)\|x\|_2 \le \|S x\|_2 \le (1 + \varepsilon)\|x\|_2 \right) \ge 1 - \delta$$

---

## 6. Stage F — Algorithmic Construction & Loop Invariants

### 6.1 Algorithm: Subspace Power-Iterated Randomized SVD
```python
def randomized_svd(A, k, p=5, q=2):
    """
    Preconditions:
      - A in R^(m x n)
      - k >= 1, p >= 0, l = k + p <= min(m, n)
      - q >= 0 (number of subspace power iterations)
    Postconditions:
      - Returns U in R^(m x k), Sigma in R^k, V_T in R^(k x n)
      - U^T U = I_k, V_T V_T^T = I_k
      - ||A - U Sigma V_T||_F <= (1 + eps) ||A - A_k||_F
    """
    m, n = shape(A)
    l = min(k + p, m, n)
    
    # 1. Generate Gaussian test matrix
    Omega = sample_gaussian_matrix(n, l)
    
    # 2. Sample range and orthogonalize
    Y = A @ Omega
    Q, _ = qr(Y)
    
    # Loop Invariant for Subspace Power Iteration:
    # At step t in {1, ..., q}:
    # range(Q) spans the dominant subspace of (A A^T)^t A Omega,
    # and Q^T Q = I_l with condition number kappa(Q) = 1.0.
    for t in range(q):
        Y_tilde = A.T @ Q
        Q, _ = qr(Y_tilde)
        Y = A @ Q
        Q, _ = qr(Y)
        
    # 3. Project A onto Q
    B = Q.T @ A
    
    # 4. Dense SVD of small B
    U_tilde, Sigma_full, V_T_full = svd(B)
    
    # 5. Lift and truncate
    U = Q @ U_tilde[:, :k]
    Sigma = Sigma_full[:k]
    V_T = V_T_full[:k, :]
    
    return U, Sigma, V_T
```

---

## 7. Stage G — Step-by-Step Rigorous Proofs

### Theorem 7.1 (Halko, Martinsson, Tropp 2011 Expected Frobenius Error Bound)
Let $A \in \mathbb{R}^{m \times n}$ with singular values $\sigma_1 \ge \sigma_2 \ge \dots$. Let $l = k + p$ with $p \ge 2$. Then the randomized range finder with standard Gaussian $\Omega \in \mathbb{R}^{n \times l}$ satisfies:
$$\mathbb{E}[\|A - Q Q^T A\|_F] \le \left( 1 + \frac{k}{p - 1} \right)^{1/2} \left( \sum_{j=k+1}^{\min(m, n)} \sigma_j^2 \right)^{1/2} = \left( 1 + \frac{k}{p - 1} \right)^{1/2} \|A - A_k\|_F$$

*Proof.*
1. Partition the SVD of $A$ into dominant and tail subspaces:
   $$A = U_1 \Sigma_1 V_1^T + U_2 \Sigma_2 V_2^T$$
   where $U_1 \in \mathbb{R}^{m \times k}, \Sigma_1 \in \mathbb{R}^{k \times k}, V_1 \in \mathbb{R}^{n \times k}$ and $U_2, \Sigma_2, V_2$ contain the remaining singular components.
2. The random test matrix $\Omega$ is projected onto these subspaces:
   $$\Omega_1 = V_1^T \Omega \in \mathbb{R}^{k \times l}, \quad \Omega_2 = V_2^T \Omega \in \mathbb{R}^{(n - k) \times l}$$
   Since $\Omega$ is Gaussian and $V_1, V_2$ are orthonormal, $\Omega_1$ and $\Omega_2$ are statistically independent standard Gaussian matrices.
3. The sample matrix is $Y = A \Omega = U_1 \Sigma_1 \Omega_1 + U_2 \Sigma_2 \Omega_2$.
4. Since $l \ge k$, $\Omega_1$ has full row rank $k$ almost surely. We can right-multiply $Y$ by $\Omega_1^+ = \Omega_1^T (\Omega_1 \Omega_1^T)^{-1}$ without changing its column span:
   $$\text{range}(Y) = \text{range}(Y \Omega_1^+) = \text{range}\left( U_1 \Sigma_1 + U_2 \Sigma_2 \Omega_2 \Omega_1^+ \right)$$
5. The oblique projection error satisfies:
   $$\|A - Q Q^T A\|_F^2 \le \|U_2 \Sigma_2 (I - P_{Y})\|_F^2 \le \|\Sigma_2\|_F^2 + \|\Sigma_2 \Omega_2 \Omega_1^+\|_F^2$$
6. Taking expectation over $\Omega_2$ first (which is independent of $\Omega_1$):
   $$\mathbb{E}_{\Omega_2}\left[ \|\Sigma_2 \Omega_2 \Omega_1^+\|_F^2 \right] = \|\Sigma_2\|_F^2 \cdot \text{Tr}\left( (\Omega_1^+)^T \Omega_1^+ \right) = \|\Sigma_2\|_F^2 \cdot \|\Omega_1^+\|_F^2$$
7. For a $k \times (k + p)$ Gaussian matrix $\Omega_1$, standard Wishart matrix theory yields:
   $$\mathbb{E}\left[ \|\Omega_1^+\|_F^2 \right] = \frac{k}{(k + p) - k - 1} = \frac{k}{p - 1}$$
8. Combining inequalities:
   $$\mathbb{E}[\|A - Q Q^T A\|_F^2] \le \|\Sigma_2\|_F^2 \left( 1 + \frac{k}{p - 1} \right)$$
   Taking the square root and applying Jensen's inequality completes the proof. $\blacksquare$

---

## 8. Stage H — Complexity Derivations

| Algorithm | Model | Construction Time | Sketch Size $k$ | Total Query / Solve Time |
|---|---|---|---|---|
| **Gaussian JL** | Dense | $\Theta(m n k)$ | $O(\varepsilon^{-2} \log N)$ | $\Theta(m n k)$ |
| **CountSketch** | Sparse / Streaming | $O(\text{nnz}(A))$ | $O(d^2 / \varepsilon^2)$ | $O(\text{nnz}(A) + d^3/\varepsilon^2)$ |
| **SRHT** | Structured / Dense | $O(m n \log m)$ | $O((d + \log n)\varepsilon^{-2})$ | $O(m n \log d)$ |
| **Randomized SVD** | Two-Stage Range | $O(m n \log k + (m+n)k^2)$ | $k + p$ | $O(m n \log k)$ |
| **Classical SVD** | Deterministic QR/Golub | None | Exact $n$ | $\Theta(m n^2)$ |

---

## 9. Stage I — Limitations & Pathological Counterexamples

### 9.1 The Slow Spectral Decay Failure Mode
When a matrix has an extremely flat spectrum ($\sigma_1 \approx \sigma_2 \approx \dots \approx \sigma_n = 1$), such as a scaled identity matrix or a random Wigner matrix, $Y = A \Omega$ captures no preferential subspace. Without power iterations ($q = 0$), the approximation factor degrades to $(1 + \sqrt{k/p})$. Power iterations $(A A^T)^q$ amplify the singular values to $\sigma_i^{2q+1}$, creating an artificial spectral gap that restores exponential convergence.

### 9.2 Coherence Breakdown in Uniform Sampling
If matrix $A$ contains a single isolated heavy element (e.g. $A = e_1 e_1^T$), uniform row/column sampling misses this coordinate with probability $1 - k/n \approx 1$. Statistical leverage score sampling $p_i \propto \ell_i$ is mandatory to guarantee zero information loss.

---

## 10. Stage J — Advanced Theory & Modern Research Papers (through 2026)

1. **Input-Sparsity Time Matrix Decompositions**:
   - Clarkson & Woodruff (*STOC 2013 / JACM 2017*): Introduced CountSketch oblivious subspace embeddings, proving that least-squares regression and low-rank approximation can be solved in $O(\text{nnz}(A)) + \text{poly}(k/\varepsilon)$ time.
2. **Optimal Kernel Ridge Regression via Sketching**:
   - Musco & Musco (*NeurIPS 2017*): Recursive leverage score sampling for Nyström approximation, matching empirical kernel PCA accuracy in linear time.
3. **High-Precision RandNLA Solvers**:
   - Dong, Lee, Peng (*FOCS 2021*): Laplacian linear equation solvers via randomized sketching in nearly-linear time $O(m \log^{O(1)} n)$.
4. **Frontier Limits (2026)**:
   - Matrix multiplication exponent $\omega$: While $\omega \to 2$ continues to drop (currently $\omega < 2.371559$, Duan et al. 2023), RandNLA provides practical $O(nnz(A))$ execution that bypasses the astronomical constant factors of galactic tensor algorithms.

---

## 11. Stage K — Independent Mastery: Multi-Level Exercises

Refer to:
- Problem Statements: [`15-randomized-numerical-linear-algebra/exercises/problems.md`](15-randomized-numerical-linear-algebra/exercises/problems.md)
- Progressive Hints: [`15-randomized-numerical-linear-algebra/exercises/hints.md`](15-randomized-numerical-linear-algebra/exercises/hints.md)
- Complete Verified Solutions: [`15-randomized-numerical-linear-algebra/exercises/solutions.md`](15-randomized-numerical-linear-algebra/exercises/solutions.md)
- Student Workspace: [`workspace/my-solutions/03-beyond-tda/03.15-randomized-numerical-linear-algebra.md`](../../workspace/my-solutions/03-beyond-tda/03.15-randomized-numerical-linear-algebra.md)
