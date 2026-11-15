# Sub-Branch 15.2: Randomized Low-Rank Matrix Approximation

**Parent Branch**: [`../`](../README.md) (Randomized Numerical Linear Algebra)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation
Large matrices in scientific computing, recommender systems, and natural language processing exhibit low effective rank. Computing exact full Singular Value Decomposition (SVD) requires $O(\min(m n^2, m^2 n))$ arithmetic operations, which is completely unscalable. Randomized low-rank matrix approximation constructs an accurate rank-$k$ factorization $A \approx U \Sigma V^T$ in time proportional to non-zero entries.

---

## 2. Mathematical Formalization & Theorems
### 2.1 The Two-Stage Randomized SVD (Halko-Martinsson-Tropp)
1. **Stage 1 (Randomized Range Finder)**: Generate a random Gaussian matrix $\Omega \in \mathbb{R}^{n \times (k+p)}$ and form sketch $Y = A \Omega$. Orthonormalize columns to obtain $Q \in \mathbb{R}^{m \times (k+p)}$ such that $A \approx Q Q^T A$. Power iterations $Y = (A A^T)^q A \Omega$ dramatically improve approximation quality for matrices with slow spectral decay.
2. **Stage 2 (Direct SVD)**: Form $B = Q^T A \in \mathbb{R}^{(k+p) \times n}$, compute deterministic SVD $B = \tilde{U} \Sigma V^T$, and set $U = Q \tilde{U}$.

### 2.2 CUR Matrix Decomposition
Decomposes $A \approx C U R$ where $C$ comprises actual columns of $A$, $R$ comprises actual rows of $A$, and $U$ is a small linking matrix. Columns and rows are sampled according to statistical leverage scores $p_i = \frac{1}{k} \|(V_k)_{i,:}\|_2^2$.

---

## 3. Algorithmic Applications
- **Principal Component Analysis (PCA)** on massive genomic and image matrices.
- **Interpretable Data Mining**: CUR decomposition preserves sparsity and physical meaning of original features.
