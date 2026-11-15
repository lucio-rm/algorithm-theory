# Sub-Branch 15.2 — Randomized Low-Rank Approximation

> **Parent Treatise**: [Branch 15 Monograph](../../15-randomized-numerical-linear-algebra.md) | [Branch Folder](../README.md)  
> **Companion Modules**: [`randomized_nla.py`](../randomized_nla.py) (`RandomizedSVD`, `qr_decomposition`, `jacobi_symmetric_eigen`) | [`randomized_linear_algebra.py`](../randomized_linear_algebra.py)  
> **Exercises**: [`problems.md`](../exercises/problems.md) (Exercises 4–5, 7) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Computing an exact singular value decomposition of a matrix $A \in \mathbb{R}^{m \times n}$ via Golub–Kahan Householder bidiagonalization requires $O(mn \min(m,n))$ floating-point operations and $\Theta(\min(m,n))$ random-access passes over memory—completely infeasible when $A$ stores millions of user interactions or PDE integral blocks. However, when the singular values decay beyond some target rank $k \ll \min(m,n)$, multiplying $A$ by $\ell = k + p$ random test columns ($\Omega \in \mathbb{R}^{n \times \ell}$) forms a narrow sketch $Y = A\Omega$ whose columns capture nearly all of $A$'s dominant range in a **single pass**. Orthonormalizing $Y = QR$ allows us to project $A$ down to a compact $\ell \times n$ matrix $B = Q^T A$, run exact SVD cheaply on $B$, and lift singular vectors back via $U = Q\tilde{U}$.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $A = U\Sigma V^T \in \mathbb{R}^{m \times n}$ | Thin SVD of $A$ with singular values $\sigma_1 \ge \dots \ge \sigma_r > 0$ ($r = \operatorname{rank}(A)$). |
| $k, p, \ell = k + p, q$ | Target rank $k$, oversampling $p \ge 2$, sketch width $\ell$, and power-iteration depth $q \in \mathbb{Z}_{\ge 0}$. |
| $A_k = \sum_{i=1}^k \sigma_i u_i v_i^T$ | Exact rank-$k$ Eckart–Young–Mirsky optimal truncation ($A_k$). |
| $\Omega \in \mathbb{R}^{n \times \ell}$ | Standard Gaussian test matrix ($\Omega_{ij} \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, 1)$), partitioned as $\Omega_1 = V_1^T \Omega \in \mathbb{R}^{k \times \ell}$ and $\Omega_2 = V_2^T \Omega \in \mathbb{R}^{(n-k) \times \ell}$. |
| $P_Q = Q Q^T$ | Orthogonal projector onto $\operatorname{range}(Q)$ where $Q \in \mathbb{R}^{m \times \ell}$ satisfies $Q^T Q = I_\ell$. |
| $\ell_j^{(k)} = \|e_j^T V_k\|_2^2$ | Column statistical leverage score of index $j \in [n]$ relative to the top-$k$ right singular subspace $V_k$. |

- **Subspace Approximation Objective**: Construct $Q \in \mathbb{R}^{m \times \ell}$ ($Q^T Q = I_\ell$) and rank-$k$ approximation $\hat{A}_k = U_k \Sigma_k V_k^T$ minimizing relative residual error against $A_k$:
  $$\|A - Q Q^T A\|_\xi \le (1 + \varepsilon) \|A - A_k\|_\xi, \qquad \xi \in \{2, F\}.$$
- **Relative-Error CUR Decomposition**: Select $c$ actual columns $C \in \mathbb{R}^{m \times c}$ and $r'$ actual rows $R \in \mathbb{R}^{r' \times n}$ of $A$ plus linking matrix $U_{\text{core}}$ such that $\|A - C U_{\text{core}} R\|_F \le (1+\varepsilon)\|A - A_k\|_F$.

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Halko–Martinsson–Tropp Frobenius Bound & Inverse-Wishart Expectation (HMT 2011)
1. *Orthogonal Splitting*: Partition $U = [U_1 \; U_2]$, $V = [V_1 \; V_2]$, $\Sigma = \operatorname{diag}(\Sigma_1, \Sigma_2)$. By orthogonal invariance of Gaussian distributions, $\Omega_1 = V_1^T \Omega$ and $\Omega_2 = V_2^T \Omega$ are **independent** standard Gaussian matrices. Because $p \ge 2$, $\Omega_1$ has full row rank $k$ almost surely, so $\Omega_1 \Omega_1^\dagger = I_k$.
2. *Deterministic Projection Bound*: Multiplying $Y = U_1 \Sigma_1 \Omega_1 + U_2 \Sigma_2 \Omega_2$ by $\Omega_1^\dagger$ yields $U_1 \Sigma_1 = Y \Omega_1^\dagger - U_2 \Sigma_2 \Omega_2 \Omega_1^\dagger$. Since $(I - P_Q)$ annihilates $Y \in \operatorname{range}(Q)$ and satisfies $\|I - P_Q\|_2 \le 1$, $\|U_2\|_2 \le 1$:
   $$\|(I - P_Q) A\|_F^2 = \|(I - P_Q) U_2 \Sigma_2 \Omega_2 \Omega_1^\dagger\|_F^2 + \|(I - P_Q) U_2 \Sigma_2\|_F^2 \le \|\Sigma_2\|_F^2 + \|\Sigma_2 \Omega_2 \Omega_1^\dagger\|_F^2.$$
3. *Gaussian + Inverse-Wishart Integration*: Taking $\mathbb{E}_{\Omega_2}[\cdot \mid \Omega_1]$ gives $\|\Sigma_2\|_F^2 (1 + \|\Omega_1^\dagger\|_F^2)$. Writing $\|\Omega_1^\dagger\|_F^2 = \operatorname{tr}((\Omega_1 \Omega_1^T)^{-1})$, each diagonal reciprocal is $1/X_i$ with $X_i \sim \chi^2(p+1)$ (orthogonal complement of $k-1$ rows in $\mathbb{R}^{k+p}$), whose exact gamma integral gives $\mathbb{E}[1/X_i] = \frac{1}{(p+1)-2} = \frac{1}{p-1}$. Summing $k$ diagonals and applying Jensen's inequality proves:
   $$\mathbb{E}\big[\|(I - P_Q)A\|_F\big] \le \Big(1 + \frac{k}{p-1}\Big)^{1/2} \|A - A_k\|_F.$$

### B. Power-Iteration Gap Amplification ($Y_q = (AA^T)^q A\Omega$)
For $B_q = (AA^T)^q A = U \Sigma^{2q+1} V^T$, the convex map $t \mapsto t^{2q+1}$ gives $\|(I - P_Q)A\|_2 \le \|(I - P_Q)B_q\|_2^{1/(2q+1)}$ via Jensen's inequality in $AA^T$'s eigenbasis, amplifying spectral gaps to $(\sigma_{k+1}/\sigma_k)^{2q+1}$ and shrinking slow-decay errors to $(1+\varepsilon)\sigma_{k+1}$ within $q = O(\varepsilon^{-1}\ln \min(m,n))$ stabilized passes.

---

## 4. Worked Numerical Trace

Consider $A = \begin{pmatrix} 2 & 2 & 1 \\ 1 & 1 & -2 \\ 2 & 2 & 0 \end{pmatrix}$ with exact singular values $\sigma_1 = 3\sqrt{2}$ ($\sigma_1^2 = 18$, $u_1 = \frac{1}{3}(2,1,2)^T$), $\sigma_2 = \sqrt{5}$ ($\sigma_2^2 = 5$, $u_2 = \frac{1}{\sqrt{5}}(1,-2,0)^T$), $\sigma_3 = 0$. Run target rank $k = 1$, oversampling $p = 0$, test vector $\omega = (1, 0, 1)^T$:
1. **Pass $q = 0$**: $y^{(0)} = A\omega = (3, -1, 2)^T = 3 u_1 + \sqrt{5} u_2$, normalized $q^{(0)} = \frac{1}{\sqrt{14}}(3, -1, 2)^T$. Residual error is $\|A - q^{(0)}(q^{(0)})^T A\|_F^2 = 18 \cdot \frac{5}{14} + 5 \cdot \frac{9}{14} = \frac{135}{14} \approx 9.6429$ vs optimal $\sigma_2^2 = 5.0000$.
2. **Pass $q = 1$**: $z = A^T y^{(0)} = (9, 9, 5)^T$, then $y^{(1)} = A z = (41, 8, 36)^T = 54 u_1 + 5\sqrt{5} u_2$, $\|y^{(1)}\|_2^2 = 3041$. Error collapses to $18 \cdot \frac{125}{3041} + 5 \cdot \frac{2916}{3041} = \frac{16830}{3041} \approx 5.5344$, reducing excess error from $4.6429$ to $0.5344$ in one power cycle.
3. **Oversampling $p = 1$ ($\ell = 2$)**: Adding $\omega^{(2)} = (0, 1, -1)^T$ gives $y_2 = (1, 3, 2)^T$; modified Gram–Schmidt QR on $[y^{(0)}, y_2]$ spans $\operatorname{range}(A)$ exactly, yielding exact $\sigma_1 = 3\sqrt{2}$ from $B = Q^T A \in \mathbb{R}^{2 \times 3}$.
4. **Non-Asymptotic Resource Comparison ($m = 10^6, n = 10^4, k = 20, p = 5, q = 1$)**:
   - Exact dense Golub–Kahan SVD costs $\Theta(mn^2) \approx 10^{14}$ flops and $\approx 80\,\text{GB}$ working memory across $\sim 10^4$ passes.
   - Stabilized RSVD executes $2(q+1) = 4$ streaming passes ($\approx 4 \cdot 10^{10} \cdot 25 = 10^{12}$ flops dense, or $\approx 10^{10}$ flops at $1\%$ sparsity) while holding the $25 \times 10^4$ projected matrix $B = Q^T A$ in $2\,\text{MB}$ cache.
5. **Exact $B = Q^T A$ Projection Arithmetic ($\ell = 2$)**: With $q_1 = \frac{1}{\sqrt{14}}(3,-1,2)^T$ and $q_2 = \frac{1}{\sqrt{630}}(1, 23, 10)^T$ spanning $\operatorname{range}(A)$, forming $B = Q^T A \in \mathbb{R}^{2 \times 3}$ reduces the $3 \times 3$ decomposition to:
   $$B = \begin{pmatrix} 9/\sqrt{14} & 9/\sqrt{14} & 5/\sqrt{14} \\ 45/\sqrt{630} & 45/\sqrt{630} & -45/\sqrt{630} \end{pmatrix}.$$
   Checking column norms confirms $\frac{81}{14} + \frac{2025}{630} = 9 = \|\operatorname{col}_1(A)\|_2^2$, $\frac{25}{14} + \frac{2025}{630} = 5 = \|\operatorname{col}_3(A)\|_2^2$, and cross-term $\frac{45}{14} - \frac{45}{14} = 0$, so `jacobi_symmetric_eigen(B^T B)` recovers $\sigma_1^2 = 18$, $\sigma_2^2 = 5$, $\sigma_3^2 = 0$ identically.

### Algorithmic Steps & Parameter Tuning Guide
- **When spectrum decays rapidly** ($\sigma_k \gg \sigma_{k+1}$): $q = 0$ or $q = 1$ with $p = 5$ achieves within $1\%$ of optimal Frobenius residual in $2$–$4$ passes.
- **When spectrum decays flatly** ($\sigma_{k+1}/\sigma_k \approx 0.9$): increase $q \in \{2, 3, 4\}$ so $(\sigma_{k+1}/\sigma_k)^{2q+1}$ amplifies separation exponentially while keeping QR stabilization between every pass.
- **When interpretability/sparsity of factors is required**: prefer Leverage-Score CUR over orthogonal SVD bases $U_k, V_k$, because columns $C$ and rows $R$ preserve original non-zero feature coordinates.

---

## 5. Algorithm Construction & Complexity Comparison Table

### Stabilized Subspace Iteration + Leverage-Score CUR Recipe
1. Draw $\Omega \in \mathbb{R}^{n \times (k+p)}$; initialize $Y_0 = A\Omega$, factor $Y_0 = Q_0 R_0$.
2. For $t = 1, \dots, q$: compute $Z_t = A^T Q_{t-1} = \tilde{Q}_t \tilde{R}_t$, then $Y_t = A \tilde{Q}_t = Q_t R_t$ (**Loop Invariant**: $\operatorname{span}(Q_t) = \operatorname{span}((AA^T)^t A\Omega)$ while $Q_t^T Q_t = I_{k+p}$ prevents IEEE-754 rank collapse).
3. Form $B = Q_q^T A \in \mathbb{R}^{(k+p)\times n}$, compute exact thin SVD $B = \tilde{U} \Sigma V^T$, lift $U_k = (Q_q \tilde{U})_{:,:k}$.
4. For sparse interpretable **CUR**, sketch approximate leverage scores $\tilde{\ell}_j = \|e_j^T V_k G\|_2^2$, importance-sample $c = O(k\log k/\varepsilon^2)$ columns ($C$) and $r'$ rows ($R$), and set $U_{\text{core}} = C^\dagger A R^\dagger$.

| Method ($A \in \mathbb{R}^{m \times n}$, target rank $k$) | Operations | Passes Over $A$ | Guarantee / Caveat |
| :--- | :--- | :--- | :--- |
| **Golub–Kahan Exact SVD** | $O(mn \min(m,n))$ | $\Theta(\min(m,n))$ | Exact Eckart–Young optimum; infeasible out-of-core |
| **Gaussian RSVD ($p=5, q$ iters)** | $O\big((q+1)\text{nnz}(A)(k+p) + (m+n)(k+p)^2\big)$ | $2q + 2$ | Near-optimal error; $O(\ln n)$ passes for flat $\sigma_j$ |
| **Input-Sparsity Sketch + SVD** | $O(\text{nnz}(A)) + (m+n)\operatorname{poly}(k/\varepsilon)$ | $2$ ($1$-pass streaming variant) | Optimal sparse work when $k \ll \min(m,n)$ |
| **Leverage-Score CUR** | $O(\text{nnz}(A)\log n) + \operatorname{poly}(k/\varepsilon)$ | $2$–$3$ | Retains actual sparse rows/columns of $A$ |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Unstabilized Power Iteration**: Computing $(AA^T)^q A \Omega$ without intermediate QR squashes small singular vectors below machine epsilon $2^{-53}$ once $(\sigma_k/\sigma_1)^{2q+1} < 10^{-16}$. Both `RandomizedSVD` ([`randomized_nla.py`](../randomized_nla.py)) and `randomized_range_finder` ([`randomized_linear_algebra.py`](../randomized_linear_algebra.py)) re-orthonormalize at every $A^T Q$ and $A \tilde{Q}$ step.
2. **Oversampling $p \le 1$**: At $p = 1$, $\mathbb{E}[1/\chi^2(2)] = \infty$ creates heavy-tailed instability; $p \ge 5$ is used by default in `RandomizedSVD(oversampling=5)`.
3. **Uniform Sampling on Localized Rank-1 Spikes**: Uniform column sampling misses $A = e_1 e_1^T$ completely unless importance weights use statistical leverage scores $\ell_j^{(k)}$.
4. **Python Implementation Walkthrough**: Inspect `qr_decomposition`, `jacobi_symmetric_eigen`, and `RandomizedSVD` (`.decompose`, `.low_rank_approximation`, `.reconstruction_relative_error`) in [`randomized_nla.py`](../randomized_nla.py).

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Related Branch**: [`../exercises/problems.md`](../exercises/problems.md) (Exercises 4–5, 7) | [`19-operations-research-and-combinatorial-optimization.md`](../../19-operations-research-and-combinatorial-optimization.md).
- **Verified References**: Halko, Martinsson & Tropp (2011, DOI `10.1137/090771806`); Mahoney (2011, DOI `10.1561/2200000035`); Clarkson & Woodruff (2013, DOI `10.1145/2488608.2488620`).
- **Mastery Check**:
  - [ ] Prove Eckart–Young–Mirsky optimality for $\|\cdot\|_2$ via nullspace dimension intersection $\dim\ker(M) + (k+1) > n$.
  - [ ] Derive why $V^T \Omega = [\Omega_1; \Omega_2]$ yields statistically independent Gaussian blocks and why $\mathbb{E}[\|\Omega_1^\dagger\|_F^2] = k/(p-1)$ requires $p \ge 2$.
  - [ ] Explain why `jacobi_symmetric_eigen(B^T B)` recovers right singular vectors of $B = Q^T A$ without computing an $m \times n$ SVD.
  - [ ] Explain why uniform column sampling fails on coherent matrices and how approximate leverage-score CUR fixes it.
