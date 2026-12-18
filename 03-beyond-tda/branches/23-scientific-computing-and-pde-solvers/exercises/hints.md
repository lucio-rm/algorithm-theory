# Scientific Computing, Fast Multipole & Multigrid PDE Solvers — Pedagogical Hints (`hints.md`)

**Branch**: [`03-beyond-tda/branches/23-scientific-computing-and-pde-solvers`](../README.md)  
**Problem Set**: [`problems.md`](./problems.md) | **Solutions**: [`solutions.md`](./solutions.md)

---

## Hint 1: Barnes–Hut Multipole Acceptance Criterion (MAC) & Monopole Potential Trace <a id="hint-1"></a>
- **Tier 1 (Conceptual)**: The monopole approximation treats all particles inside box $B$ as a single point particle of charge $Q = \sum q_j$ located at the center of mass $\mathbf{x}_{\text{com}}$.
- **Tier 2 (Structural)**: Here $Q = 1 + 3 = 4$ and $\mathbf{x}_{\text{com}} = \frac{1(0.1) + 3(-0.1)}{4} = (-0.05, 0)$. The distance to $z_{\text{tgt}} = (2.0, 0)$ is $R = 2.0 - (-0.05) = 2.05$.
- **Tier 3 (Analytical)**: The MAC ratio is $w / R = 0.4 / 2.05 \approx 0.19512$. Compare $0.19512 < \theta$ against $\theta \in \{0.15, 0.25, 0.50\}$, and evaluate $\Phi_{\text{exact}} = \ln(1.9) + 3\ln(2.1)$ versus $4\ln(2.05)$.
- **Links**: [Problem 1](./problems.md#problem-1) | [Solution 1](./solutions.md#solution-1)

---

## Hint 2: Complex 2D Multipole Expansion (`P2M`) & Truncation Decay Verification <a id="hint-2"></a>
- **Tier 1 (Conceptual)**: Factor $(z - z_0)$ out of $(z - z_j) = (z - z_0) - (z_j - z_0)$ so the logarithm splits into $\ln(z - z_0)$ plus $\ln(1 - u)$ with $|u| = \big|\frac{z_j - z_0}{z - z_0}\big| \le \eta < 1$.
- **Tier 2 (Structural)**: Recall $\ln(1 - u) = -\sum_{k=1}^\infty \frac{u^k}{k}$. Multiply by $q_j$ and exchange the finite sum over $j=1..m$ with the series over $k$.
- **Tier 3 (Analytical)**: Bound the tail $\sum_{k=p+1}^\infty |a_k| |z - z_0|^{-k}$ using $|a_k| \le \frac{\sum |q_j| r^k}{k} \le \frac{Q r^k}{p+1}$ and the geometric series $\sum_{k=p+1}^\infty \eta^k = \frac{\eta^{p+1}}{1-\eta}$.
- **Links**: [Problem 2](./problems.md#problem-2) | [Solution 2](./solutions.md#solution-2)

---

## Hint 3: Exactness and Algebraic Derivation of `M2M` and `L2L` Translation Operators <a id="hint-3"></a>
- **Tier 1 (Conceptual)**: `L2L` re-centers a polynomial of degree $p$ from $z_P$ to $z_C$, which remains a polynomial of degree $p$; `M2M` re-centers $(z - z_0)^{-k}$ around $z_P$ using the negative binomial series.
- **Tier 2 (Structural)**: For `L2L`, write $z - z_P = (z - z_C) + (z_C - z_P)$ and expand $\sum_{k=0}^p c_k \sum_{\ell=0}^k \binom{k}{\ell} (z - z_C)^\ell \Delta_C^{k-\ell}$, then swap the summation order $\sum_{\ell=0}^p \sum_{k=\ell}^p$.
- **Tier 3 (Analytical)**: For `M2M`, combine the logarithmic shift $a_0 \ln(z - z_0) = a_0 \ln(z - z_P) - \sum_{\ell=1}^\infty \frac{a_0 \Delta^\ell}{\ell (z - z_P)^\ell}$ with the negative binomial expansion $(1 - u)^{-k} = \sum_{m=0}^\infty \binom{k+m-1}{k-1} u^m$ where $\ell = k + m$.
- **Links**: [Problem 3](./problems.md#problem-3) | [Solution 3](./solutions.md#solution-3)

---

## Hint 4: Quadtree Interaction List Geometry & `M2L` Complexity Bound <a id="hint-4"></a>
- **Tier 1 (Conceptual)**: A box's parent has $3^d$ colleagues (a $3 \times \dots \times 3$ block of parent boxes). Subdividing each parent colleague into $2^d$ children gives a $6 \times \dots \times 6$ grid of $6^d$ level-$\ell$ boxes.
- **Tier 2 (Structural)**: Removing the $3^d$ immediate colleagues of $B$ from the $6^d$ children of parent colleagues leaves at most $6^d - 3^d$ well-separated boxes in $\mathcal{I}(B)$.
- **Tier 3 (Analytical)**: In 2D, any non-colleague box has center separated by at least $|\Delta| \ge 2 h_\ell$, while the circumradius of a box of side $h_\ell$ is $r = \frac{\sqrt{2}}{2}h_\ell$.
- **Links**: [Problem 4](./problems.md#problem-4) | [Solution 4](./solutions.md#solution-4)

---

## Hint 5: 1D Poisson Eigenmodes, $\Theta(h^{-2})$ Conditioning & Minimax $\omega = 2/3$ Damped Jacobi <a id="hint-5"></a>
- **Tier 1 (Conceptual)**: Discrete finite-difference Laplacians share the same sinusoidal eigenfunctions $\sin(k \pi x)$ as the continuous operator $-d^2/dx^2$ on $(0,1)$.
- **Tier 2 (Structural)**: Use the trigonometric identity $2\sin(j\theta) - \sin((j-1)\theta) - \sin((j+1)\theta) = 2(1 - \cos\theta)\sin(j\theta) = 4\sin^2(\theta/2)\sin(j\theta)$ with $\theta = k\pi h$.
- **Tier 3 (Analytical)**: On the oscillatory half $k \in [(n+1)/2, n]$, $s = \sin^2(k\pi h / 2)$ ranges over $[1/2, 1]$. Since $\mu(\omega, s) = 1 - 2\omega s$ is monotone in $s$, minimax optimality equates $|1 - 2\omega(1/2)| = |1 - 2\omega(1)| \implies 1 - \omega = 2\omega - 1 \implies \omega = 2/3$.
- **Links**: [Problem 5](./problems.md#problem-5) | [Solution 5](./solutions.md#solution-5)

---

## Hint 6: Galerkin Coarse-Grid Variational Orthogonality ($\Pi_P^2 = \Pi_P$) <a id="hint-6"></a>
- **Tier 1 (Conceptual)**: Coarse-grid correction solves $\min_{w_c} \|e - P w_c\|_A^2$, which is the orthogonal projection of $e$ onto $\operatorname{range}(P)$ under the $\langle \cdot, \cdot \rangle_A$ inner product.
- **Tier 2 (Structural)**: Compute $\Pi_P^2 = (P A_c^{-1} P^T A)(P A_c^{-1} P^T A) = P A_c^{-1} (P^T A P) A_c^{-1} P^T A$. Substitute $P^T A P = A_c$.
- **Tier 3 (Analytical)**: Since $\langle \Pi_P e, (I - \Pi_P) e \rangle_A = e^T \Pi_P^T A (I - \Pi_P) e = e^T A \Pi_P (I - \Pi_P) e = 0$, Pythagoras holds in $\|\cdot\|_A$.
- **Links**: [Problem 6](./problems.md#problem-6) | [Solution 6](./solutions.md#solution-6)

---

## Hint 7: Full Multigrid (FMG) Nested Iteration & V-Cycle vs. W-Cycle Work Recurrences <a id="hint-7"></a>
- **Tier 1 (Conceptual)**: Each coarser level has $2^d$ times fewer grid points, while the cycle visits the coarser level $\gamma$ times.
- **Tier 2 (Structural)**: Unroll $W(N) = c N \sum_{\ell=0}^L (\gamma / 2^d)^\ell$. When $\gamma < 2^d$, the geometric series converges to $\frac{1}{1 - \gamma / 2^d}$. When $\gamma = 2^d$ (1D W-cycle, $\gamma = 2 = 2^1$), each of the $\log_2 N$ levels costs $c N$.
- **Tier 3 (Analytical)**: In FMG, level $2h$ already furnishes an initial guess on grid $h$ whose algebraic error is $O((2h)^2) = 4 \cdot O(h^2)$. Because one V-cycle contracts error by a constant factor $\rho \le 0.2$, $O(1)$ V-cycles suffice at each nested grid level, giving total work $\sum_{\ell} O(N / 2^{d\ell}) = O(N)$.
- **Links**: [Problem 7](./problems.md#problem-7) | [Solution 7](./solutions.md#solution-7)

---

## Hint 8: Ruge–Stüben Two-Pass C/F Splitting & Direct Prolongation Weight Construction <a id="hint-8"></a>
- **Tier 1 (Conceptual)**: If two fine nodes $i, m \in F$ are strongly coupled ($m \in D_i^s$), direct interpolation distributes $A_{im}$ onto their shared coarse neighbors $C_i \cap C_m$. Pass 2 guarantees $C_i \cap C_m \neq \emptyset$.
- **Tier 2 (Structural)**: When $D_i^s = \emptyset$, all neighbors $j \neq i$ of $i$ belong either to $C_i$ or to $D_i^w$.
- **Tier 3 (Analytical)**: If $\sum_j A_{ij} = A_{ii} + \sum_{n \in D_i^w} A_{in} + \sum_{j \in C_i} A_{ij} = 0$, then $\sum_{j \in C_i} (-A_{ij}) = A_{ii} + \sum_{n \in D_i^w} A_{in}$, so summing $w_{ij}$ over $j \in C_i$ yields $1$.
- **Links**: [Problem 8](./problems.md#problem-8) | [Solution 8](./solutions.md#solution-8)

---

## Hint 9: Anisotropic Diffusion Failure of Isotropic Coarsening vs. AMG Semi-Coarsening <a id="hint-9"></a>
- **Tier 1 (Conceptual)**: In $-\varepsilon u_{xx} - u_{yy} = f$ with $\varepsilon = 10^{-3}$, vertical off-diagonals have magnitude $1$ while horizontal off-diagonals have magnitude $10^{-3}$.
- **Tier 2 (Structural)**: Ruge–Stüben's threshold $\theta \max_{k \neq i}(-A_{ik}) = 0.25 \times 1 = 0.25$ exceeds $\varepsilon = 10^{-3}$, so horizontal neighbors are excluded from $S_i$.
- **Tier 3 (Analytical)**: Because $S_i$ decomposes into decoupled vertical 1D chains, Ruge–Stüben C/F splitting coarsens alternating nodes along each vertical column (semi-coarsening), where point smoothers are already effective!
- **Links**: [Problem 9](./problems.md#problem-9) | [Solution 9](./solutions.md#solution-9)

---

## Hint 10: Symmetrized Gauss–Seidel Identity & the Xu–Zikatanov Constant $K_{\text{XZ}}$ <a id="hint-10"></a>
- **Tier 1 (Conceptual)**: Expand $(I - R_{\text{gs}}^T A)(I - R_{\text{gs}} A) = I - (R_{\text{gs}} + R_{\text{gs}}^T - R_{\text{gs}}^T A R_{\text{gs}}) A$.
- **Tier 2 (Structural)**: Factor $R_{\text{gs}}^T = (D+L^T)^{-1}$ on the left and $R_{\text{gs}} = (D+L)^{-1}$ on the right: $(D+L^T)^{-1}\big[(D+L) + (D+L^T) - A\big] \, (D+L)^{-1}$. Since $A = D + L + L^T$, the bracket simplifies to $D$!
- **Tier 3 (Analytical)**: Inverting $(D+L^T)^{-1} D (D+L)^{-1}$ gives $M_{\text{sym}} = (D+L) D^{-1} (D+L^T)$. Minimizing the quadratic form $(v - P w_c)^T M_{\text{sym}} (v - P w_c)$ with respect to $w_c$ sets $w_c^* = (P^T M_{\text{sym}} P)^{-1} P^T M_{\text{sym}} v$.
- **Links**: [Problem 10](./problems.md#problem-10) | [Solution 10](./solutions.md#solution-10)

---

## Hint 11: Conjugate Gradient Orthogonality, $A$-Conjugacy & Chebyshev Rate Proof <a id="hint-11"></a>
- **Tier 1 (Conceptual)**: Use $r_{k+1} = r_k - \alpha_k A p_k$ and $A p_i = \frac{1}{\alpha_i}(r_i - r_{i+1})$ to show that $A p_k$ is orthogonal to $r_i$ for $i < k-1$.
- **Tier 2 (Structural)**: For the Chebyshev bound, substitute $\gamma = \frac{\kappa+1}{\kappa-1}$ into $\gamma + \sqrt{\gamma^2 - 1} = \frac{\kappa + 1 + 2\sqrt{\kappa}}{\kappa - 1} = \frac{(\sqrt{\kappa}+1)^2}{\kappa - 1} = \frac{\sqrt{\kappa}+1}{\sqrt{\kappa}-1}$.
- **Tier 3 (Analytical)**: Since $T_k(\gamma) = \frac{1}{2}(\xi^k + \xi^{-k}) \ge \frac{1}{2}\xi^k$, its reciprocal is bounded above by $2 \xi^{-k} = 2\big(\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}\big)^k$.
- **Links**: [Problem 11](./problems.md#problem-11) | [Solution 11](./solutions.md#solution-11)

---

## Hint 12: Gremban's Double-Cover Reduction from General SDD Matrices to SDDM Graph Laplacians <a id="hint-12"></a>
- **Tier 1 (Conceptual)**: Replace each variable $x_i$ by a pair of opposite-phase variables $(x_{+,i}, x_{-,i})$ so that every positive off-diagonal entry $A_{ij} > 0$ becomes a negative off-diagonal coupling $-A_{ij} < 0$ between $x_{+,i}$ and $x_{-,j}$.
- **Tier 2 (Structural)**: Take the difference of the top and bottom block equations of $\tilde{A}\begin{pmatrix} x_+ \\ x_- \end{pmatrix} = \begin{pmatrix} b/2 \\ -b/2 \end{pmatrix}$: $(D + A_n + A_p)(x_+ - x_-) = b$.
- **Tier 3 (Analytical)**: Taking the sum of the top and bottom block equations gives $(D + A_n - A_p)(x_+ + x_-) = 0$; since $D + A_n - A_p$ is strictly diagonally dominant, it is invertible, forcing $x_+ + x_- = 0$.
- **Links**: [Problem 12](./problems.md#problem-12) | [Solution 12](./solutions.md#solution-12)

---

## Hint 13: Multigrid-Preconditioned Conjugate Gradient (AMG-PCG) Spectral Equivalence & Scaling <a id="hint-13"></a>
- **Tier 1 (Conceptual)**: The V-cycle error operator is $E = I - B^{-1} A$, so the preconditioned operator is $B^{-1} A = I - E$.
- **Tier 2 (Structural)**: Because $E$ is $A$-self-adjoint with eigenvalues in $[0, \rho]$, the eigenvalues of $B^{-1} A = I - E$ lie in $[1 - \rho, 1]$.
- **Tier 3 (Analytical)**: Substitute $1 - \rho = 1 / K_{\text{XZ}}$ into $\kappa(B^{-1} A) = \frac{\lambda_{\max}(B^{-1}A)}{\lambda_{\min}(B^{-1}A)} \le \frac{1}{1 - \rho} = K_{\text{XZ}}$.
- **Links**: [Problem 13](./problems.md#problem-13) | [Solution 13](./solutions.md#solution-13)

---

## Hint 14: High-Wavenumber Indefinite Helmholtz Breakdown & Complex-Shifted Laplacian Preconditioning (`Dossier 18B`) <a id="hint-14"></a>
- **Tier 1 (Conceptual)**: On a fine grid $h$ vs. coarse grid $H = 2h$, the discrete eigenvalues for mode $m$ are $\lambda_m^{(h)} = \frac{4}{h^2}\sin^2(\frac{m\pi h}{2}) - k^2$ and $\lambda_m^{(H)} = \frac{1}{h^2}\sin^2(m\pi h) - k^2$.
- **Tier 2 (Structural)**: Because $\frac{1}{h^2}\sin^2(m\pi h) < \frac{4}{h^2}\sin^2(\frac{m\pi h}{2})$, there exist wavenumbers $k$ near $m\pi$ where $\lambda_m^{(h)} > 0$ while $\lambda_m^{(H)} < 0$ (opposite signs!), making the coarse correction $1 - \lambda_m^{(h)}/\lambda_m^{(H)} > 1$.
- **Tier 3 (Analytical)**: Adding an imaginary shift $-i \beta k^2 I$ moves the eigenvalues of $M_\beta$ away from the origin into the lower half-plane $\operatorname{Im}(\lambda) = -\beta k^2 \neq 0$, preventing near-zero coarse denominator blowup.
- **Links**: [Problem 14](./problems.md#problem-14) | [Solution 14](./solutions.md#solution-14)

---

## Hint 15: Kernel-Independent Low-Rank Off-Diagonal Compression ($\mathcal{H}$-Matrix / FMM Rank Dual) <a id="hint-15"></a>
- **Tier 1 (Conceptual)**: In the `M2L` / `L2P` expansion, the potential at $z_i \in T$ due to $z_j' \in S$ is approximated by a sum of separable terms $\sum_{\ell=0}^p \psi_\ell(z_i) \phi_\ell(z_j')$.
- **Tier 2 (Structural)**: A sum of $p+1$ complex outer products $\operatorname{Re}\sum_{\ell=0}^p u_\ell v_\ell^T$ has real rank at most $2(p+1)$ (splitting real and imaginary parts).
- **Tier 3 (Analytical)**: Since $|(K_{T,S} - \tilde{K}_p)_{i,j}| \le \frac{1}{p+1}\frac{\eta^{p+1}}{1-\eta}$, its Frobenius norm is at most $\sqrt{\ell m}$ times the entrywise bound, and Eckart–Young–Mirsky bounds $\sigma_{2p+3}(K_{T,S}) \le \|K_{T,S} - \tilde{K}_p\|_F$.
- **Links**: [Problem 15](./problems.md#problem-15) | [Solution 15](./solutions.md#solution-15)
