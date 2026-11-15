# Sub-Branch 15.3: Laplacian Solvers and Spectral Sparsification

**Parent Branch**: [`../`](../README.md) (Randomized Numerical Linear Algebra)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation
The Laplacian matrix $L = D - A$ of a graph $G$ governs diffusion processes, random walks, electrical networks, and graph partitioning. Solving linear systems $L x = b$ is central to algorithmic graph theory. The Spielman-Teng (2004) and Cohen et al. breakthroughs demonstrated that SDD (Symmetric Diagonally Dominant) systems can be solved in nearly-linear time $\tilde{O}(m \log(1/\varepsilon))$ using randomized spectral sparsification.

---

## 2. Mathematical Formalization & Theorems
### 2.1 Spectral Graph Sparsification
A graph $H$ is an $\varepsilon$-spectral sparsifier of graph $G$ if for all $x \in \mathbb{R}^V$:
$$(1 - \varepsilon) x^T L_G x \le x^T L_H x \le (1 + \varepsilon) x^T L_G x$$

### 2.2 Effective Resistance Sampling (Spielman & Srivastava 2011)
Assign each edge $e = (u, v)$ an electrical resistance $r_e = 1/w_e$. The effective resistance is $R_{\text{eff}}(e) = (\chi_u - \chi_v)^T L^+ (\chi_u - \chi_v)$.
Sampling $O(n \log n / \varepsilon^2)$ edges with probability proportional to $w_e R_{\text{eff}}(e)$ yields an $\varepsilon$-spectral sparsifier with high probability.

---

## 3. Algorithmic Applications
- **Ultra-Fast Min-Cost and Max-Flow Solvers** via interior point methods operating on Laplacian pre-conditioners.
- **Semi-Supervised Learning on Massive Graphs** via fast harmonic function propagation.
