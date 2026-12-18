# Scientific Computing, Fast Multipole & Multigrid PDE Solvers — Standardized Exercise Set (`problems.md`)

**Branch**: [`03-beyond-tda/branches/23-scientific-computing-and-pde-solvers`](../README.md)  
**Companion Implementation**: [`../scicomp_and_pde_solvers.py`](../scicomp_and_pde_solvers.py)  
**Distribution**: 15 graded exercises across Levels 0–6 (`Level 0`: 1, `Level 1`: 1, `Level 2`: 4, `Level 3`: 2, `Level 4`: 3, `Level 5`: 2, `Level 6`: 2).  
**Instructions**: Attempt each problem independently before consulting [`hints.md`](./hints.md) and [`solutions.md`](./solutions.md).

---

## Level 0 — Foundational Comprehension & Trace (1 Problem)

### Problem 1: Barnes–Hut Multipole Acceptance Criterion (MAC) & Monopole Potential Trace <a id="problem-1"></a>
- **Difficulty**: `Level 0`
- **Sub-Branch**: [23.1 Barnes–Hut & Fast Multipole Method](../01-barnes-hut-and-fast-multipole-method/README.md)
- **Problem Focus**: Trace a 2D Barnes–Hut quadtree query by hand, apply the Multipole Acceptance Criterion $w / R < \theta$, and compare monopole approximation error against exact pairwise logarithmic summation.
- **Statement**:
  Suppose a 2D source box $B$ of side length $w = 0.4$ centered at $(0, 0)$ contains two point charges: $q_1 = +1$ at $z_1 = (0.1, 0)$ and $q_2 = +3$ at $z_2 = (-0.1, 0)$. A target particle is located at $z_{\text{tgt}} = (2.0, 0)$.
  1. Compute the total charge $Q = q_1 + q_2$ and the charge-weighted center of mass $\mathbf{x}_{\text{com}} = \frac{q_1 z_1 + q_2 z_2}{Q}$ of box $B$.
  2. Calculate the distance $R = |z_{\text{tgt}} - \mathbf{x}_{\text{com}}|$ and the MAC ratio $w / R$. For which thresholds $\theta \in \{0.15, 0.25, 0.50\}$ does Barnes–Hut accept the monopole approximation without opening box $B$'s children?
  3. Compute both the exact 2D logarithmic potential $\Phi_{\text{exact}}(z_{\text{tgt}}) = \sum_{j=1}^2 q_j \ln|z_{\text{tgt}} - z_j|$ and the monopole approximation $\Phi_{\text{BH}}(z_{\text{tgt}}) = Q \ln|z_{\text{tgt}} - \mathbf{x}_{\text{com}}|$, and verify that $|\Phi_{\text{exact}} - \Phi_{\text{BH}}| < 2 \times 10^{-3}$.
  4. Verify your calculation in Python using `BarnesHutQuadtree2D` and `direct_nbody_2d`.
- **Links**: [Hint 1](./hints.md#hint-1) | [Solution 1](./solutions.md#solution-1)

---

## Level 1 — Direct Algorithmic Tracing & Baseline Implementation (1 Problem)

### Problem 2: Complex 2D Multipole Expansion (`P2M`) & Truncation Decay Verification <a id="problem-2"></a>
- **Difficulty**: `Level 1`
- **Sub-Branch**: [23.1 Barnes–Hut & Fast Multipole Method](../01-barnes-hut-and-fast-multipole-method/README.md)
- **Problem Focus**: Derive and compute the complex Laurent multipole moments $a_0, a_1, \dots, a_p$ around box center $z_0$ and verify the Greengard–Rokhlin geometric truncation bound $O(\eta^{p+1})$.
- **Statement**:
  Let $m$ charges $\{(z_j, q_j)\}_{j=1}^m$ lie inside a disk of radius $r$ centered at $z_0 \in \mathbb{C}$.
  1. Starting from $\ln(z - z_j) = \ln(z - z_0) + \ln\!\big(1 - \frac{z_j - z_0}{z - z_0}\big)$, use the Taylor expansion of $\ln(1 - u)$ for $|u| < 1$ to derive the exact multipole coefficients $a_0 = \sum_{j=1}^m q_j$ and $a_k = -\sum_{j=1}^m \frac{q_j (z_j - z_0)^k}{k}$ ($k \ge 1$).
  2. Prove that for $|z - z_0| \ge r / \eta$ with $\eta \in (0, 1)$, the $p$-term truncation remainder satisfies $|R_p(z)| \le \frac{\sum |q_j|}{p+1} \frac{\eta^{p+1}}{1 - \eta}$.
  3. Implement a standalone `p2m_and_eval` verification in Python for 4 charges inside $|z_j| \le 0.3$ evaluated at $z = 1.5 + 0.5i$, checking that error decays monotonically for $p \in \{1, 3, 6, 10\}$ and obeys the theoretical upper bound.
- **Links**: [Hint 2](./hints.md#hint-2) | [Solution 2](./solutions.md#solution-2)

---

## Level 2 — Core Algorithmic Design & Intermediate Proofs (4 Problems)

### Problem 3: Exactness and Algebraic Derivation of `M2M` and `L2L` Translation Operators <a id="problem-3"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [23.1 Barnes–Hut & Fast Multipole Method](../01-barnes-hut-and-fast-multipole-method/README.md)
- **Problem Focus**: Prove the binomial translation formulas for shifting multipole centers (`M2M`) and local Taylor centers (`L2L`).
- **Statement**:
  1. (**`L2L` Shift**) Suppose a parent box centered at $z_P$ holds a degree-$p$ local polynomial $\Phi_P(z) = \sum_{k=0}^p c_k (z - z_P)^k$. Express $(z - z_P)^k = \big((z - z_C) + \Delta_C\big)^k$ where $\Delta_C = z_C - z_P$, and prove that the shifted coefficients $d_\ell = \sum_{k=\ell}^p \binom{k}{\ell} c_k \Delta_C^{k-\ell}$ satisfy $\sum_{\ell=0}^p d_\ell (z - z_C)^\ell \equiv \Phi_P(z)$ identically for all $z \in \mathbb{C}$ with **zero truncation error**.
  2. (**`M2M` Shift**) Using negative-exponent binomial expansion $(z - z_0)^{-k} = (z - z_P)^{-k}(1 - \Delta / (z - z_P))^{-k} = \sum_{m=0}^\infty \binom{k+m-1}{k-1} \Delta^m (z - z_P)^{-(k+m)}$ where $\Delta = z_0 - z_P$, prove that shifting child moments $a_0, \dots, a_p$ via $b_\ell = -\frac{a_0 \Delta^\ell}{\ell} + \sum_{k=1}^\ell \binom{\ell-1}{k-1} a_k \Delta^{\ell-k}$ produces the exact order-$p$ multipole moments around $z_P$.
  3. Verify both identities numerically in Python to machine precision $10^{-14}$.
- **Links**: [Hint 3](./hints.md#hint-3) | [Solution 3](./solutions.md#solution-3)

---

### Problem 4: Quadtree Interaction List Geometry & `M2L` Complexity Bound <a id="problem-4"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [23.1 Barnes–Hut & Fast Multipole Method](../01-barnes-hut-and-fast-multipole-method/README.md)
- **Problem Focus**: Prove the $27$-box (2D) and $189$-box (3D) uniform upper bounds on the FMM interaction list $\mathcal{I}(B)$ and verify `FastMultipole2D` convergence on zero-net-charge dipole configurations.
- **Statement**:
  In a uniform $d$-dimensional $2^d$-tree, the colleagues of a level-$\ell$ box $B$ are all level-$\ell$ boxes sharing at least a corner with $B$ (including $B$ itself). The interaction list $\mathcal{I}(B)$ is the set of all level-$\ell$ boxes that are children of colleagues of $B$'s parent, excluding $B$'s own colleagues.
  1. Prove that every interior box $B$ has at most $3^d$ colleagues and at most $6^d - 3^d$ boxes in $\mathcal{I}(B)$ ($27$ in 2D, $189$ in 3D).
  2. Compute the worst-case center-to-center distance $|\Delta| = |z_L - z_0|$ and maximum charge radius $r$ in 2D in terms of box width $h_\ell$, and show that $\eta = r / (|\Delta| - r) = \frac{1}{2\sqrt{2} - 1} < 0.55$.
  3. Run `FastMultipole2D` on a 32-particle dipole cloud with $\sum q_j = 0$ for orders $p \in \{4, 12\}$ and verify that relative $L_2$ potential error drops below $10^{-6}$ at $p=12$.
- **Links**: [Hint 4](./hints.md#hint-4) | [Solution 4](./solutions.md#solution-4)

---

### Problem 5: 1D Poisson Eigenmodes, $\Theta(h^{-2})$ Conditioning & Minimax $\omega = 2/3$ Damped Jacobi <a id="problem-5"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [23.2 Algebraic Multigrid & XZ Identity](../02-algebraic-multigrid-and-xz-identity/README.md)
- **Problem Focus**: Diagonalize the 1D Dirichlet Poisson matrix analytically, derive $\kappa(A_h) = \Theta(h^{-2})$, and prove that $\omega^* = 2/3$ is the minimax-optimal smoother weight for the upper half of the frequency spectrum.
- **Statement**:
  Consider the 1D Dirichlet Poisson matrix $A_h = h^{-2} \operatorname{tridiag}(-1, 2, -1) \in \mathbb{R}^{n \times n}$ where $h = 1/(n+1)$.
  1. Prove that $v^{(k)}_j = \sin(k \pi j h)$ ($1 \le k, j \le n$) is an eigenvector of $A_h$ with eigenvalue $\lambda_k = \frac{4}{h^2}\sin^2\!\big(\frac{k\pi h}{2}\big)$, and show that $\kappa(A_h) = \cot^2\!\big(\frac{\pi h}{2}\big) = \frac{4}{\pi^2 h^2} + O(1)$.
  2. Derive the eigenvalue $\mu_k(\omega) = 1 - 2\omega \sin^2\!\big(\frac{k\pi h}{2}\big)$ of the damped Jacobi iteration matrix $G_\omega = I - \omega D^{-1} A_h$.
  3. Prove that minimizing $\max_{\theta \in [\pi/4, \pi/2]} |1 - 2\omega \sin^2 \theta|$ over $\omega \in (0, 1]$ yields the unique optimum $\omega^* = 2/3$ with smoothing factor $\rho_{\text{osc}}(2/3) = 1/3$, whereas undamped Jacobi ($\omega = 1$) fails with $\rho_{\text{osc}}(1) = 1$.
  4. Verify these exact eigenvalues and smoothing contraction factors in Python for $n = 15$.
- **Links**: [Hint 5](./hints.md#hint-5) | [Solution 5](./solutions.md#solution-5)

---

### Problem 6: Galerkin Coarse-Grid Variational Orthogonality ($\Pi_P^2 = \Pi_P$) <a id="problem-6"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [23.2 Algebraic Multigrid & XZ Identity](../02-algebraic-multigrid-and-xz-identity/README.md)
- **Problem Focus**: Prove that the Galerkin coarse condition $A_c = P^T A P$ makes coarse-grid correction $I - \Pi_P$ an $A$-orthogonal projector that strictly minimizes fine energy error over $\operatorname{range}(P)$.
- **Statement**:
  Let $A \in \mathbb{R}^{N \times N}$ be SPD and let $P \in \mathbb{R}^{N \times N_c}$ have full column rank $N_c < N$. Define the Galerkin operator $A_c = P^T A P$ and coarse-grid correction operator $I - \Pi_P$ where $\Pi_P = P A_c^{-1} P^T A$.
  1. Prove that $A_c$ is SPD.
  2. Prove that $\Pi_P$ is idempotent ($\Pi_P^2 = \Pi_P$) and self-adjoint in the $A$-inner product ($\langle \Pi_P u, v \rangle_A = \langle u, \Pi_P v \rangle_A$ for all $u, v \in \mathbb{R}^N$).
  3. Deduce the Pythagorean energy identity $\|e\|_A^2 = \|\Pi_P e\|_A^2 + \|(I - \Pi_P) e\|_A^2$ and show that $w_c^* = A_c^{-1} P^T A e$ uniquely minimizes $\|e - P w_c\|_A$.
  4. Verify this Pythagorean identity numerically in Python on a 1D Poisson matrix and linear prolongation operator $P$.
- **Links**: [Hint 6](./hints.md#hint-6) | [Solution 6](./solutions.md#solution-6)

---

## Level 3 — Intermediate Synthesis & Structural Analysis (2 Problems)

### Problem 7: Full Multigrid (FMG) Nested Iteration & V-Cycle vs. W-Cycle Work Recurrences <a id="problem-7"></a>
- **Difficulty**: `Level 3`
- **Sub-Branch**: [23.2 Algebraic Multigrid & XZ Identity](../02-algebraic-multigrid-and-xz-identity/README.md)
- **Problem Focus**: Solve the multigrid work recurrence $W(N) = c N + \gamma W(N / 2^d)$ across dimensions $d \in \{1, 2, 3\}$ and prove that Full Multigrid (FMG) reaches discretization accuracy $O(h^2)$ in strict $O(N)$ work.
- **Statement**:
  1. Solve the multigrid cycle work recurrence $W(N) = c N + \gamma W(N / 2^d)$ in closed asymptotic form for all cases of $\gamma$ vs. $2^d$. Specifically, compute the exact geometric series multiplier $\frac{1}{1 - \gamma/2^d}$ for 2D/3D V-cycles ($\gamma=1$) and W-cycles ($\gamma=2$), and prove why a 1D W-cycle degrades to $\Theta(N \log N)$.
  2. Explain why solving $A_h u_h = f_h$ to algebraic residual tolerance $\varepsilon = O(h^2)$ (matching second-order finite-difference truncation error $\|u_{\text{cont}} - u_h\| = O(h^2)$) takes $\Theta(N \log N)$ work if started from $u_h^{(0)} = 0$, whereas **Full Multigrid (FMG)** (solving on $2h$, prolongating to $h$, and running $O(1)$ V-cycles per level) achieves $O(h^2)$ error in **strict $O(N)$ work** with no log factor.
  3. Benchmark 2D Geometric Multigrid (`solve_poisson_2d_gmg`) across grid sizes $n \in \{7, 15, 31\}$ in Python and verify that V-cycle count to reach $10^{-10}$ remains bounded by $\le 12$ independent of $n$.
- **Links**: [Hint 7](./hints.md#hint-7) | [Solution 7](./solutions.md#solution-7)

---

### Problem 8: Ruge–Stüben Two-Pass C/F Splitting & Direct Prolongation Weight Construction <a id="problem-8"></a>
- **Difficulty**: `Level 3`
- **Sub-Branch**: [23.2 Algebraic Multigrid & XZ Identity](../02-algebraic-multigrid-and-xz-identity/README.md)
- **Problem Focus**: Trace and analyze Ruge–Stüben strength of connection $S_i$, two-pass greedy independent-set coarsening, and constant-preserving direct interpolation weights $w_{ij}$.
- **Statement**:
  1. State the two Ruge–Stüben C/F splitting properties (Pass 1 maximal independent set weighted by $\lambda_i = |S_i^T \cap U| + 2|S_i^T \cap F|$; Pass 2 common-coarse-neighbor promotion for every strong $F$–$F$ edge). Explain why Pass 2 is required before applying the standard interpolation formula.
  2. Prove that if row $i \in F$ of an SDDM matrix $A$ has zero row sum ($\sum_j A_{ij} = 0$) and has no strong $F$–$F$ neighbors ($D_i^s = \emptyset$), then the direct interpolation weights $w_{ij} = -\frac{A_{ij}}{A_{ii} + \sum_{n \in D_i^w} A_{in}}$ for $j \in C_i$ satisfy $\sum_{j \in C_i} w_{ij} = 1$ (constant functions are interpolated exactly!).
  3. Run `ruge_stuben_cf_splitting` and `ruge_stuben_interpolation` on `dirichlet_laplacian_2d(5)` in Python, verifying that $0 < |C| < 25$, every $i \in F$ has at least one coarse interpolatory neighbor, and $A_c = P^T A P$ is strictly SPD.
- **Links**: [Hint 8](./hints.md#hint-8) | [Solution 8](./solutions.md#solution-8)

---

## Level 4 — Advanced Reductions, Approximation & Operator Analysis (3 Problems)

### Problem 9: Anisotropic Diffusion Failure of Isotropic Coarsening vs. AMG Semi-Coarsening <a id="problem-9"></a>
- **Difficulty**: `Level 4`
- **Sub-Branch**: [23.2 Algebraic Multigrid & XZ Identity](../02-algebraic-multigrid-and-xz-identity/README.md)
- **Problem Focus**: Construct the anisotropic 2D diffusion operator $-\varepsilon u_{xx} - u_{yy} = f$ ($\varepsilon \ll 1$) and prove why Ruge–Stüben strength-of-connection automatically performs 1D semi-coarsening along the strong $y$-direction.
- **Statement**:
  Consider the 2D anisotropic stencil on an $n \times n$ grid with $\varepsilon = 10^{-3}$:
  $$(A_{\varepsilon} u)_{r,c} = 2(1 + \varepsilon) u_{r,c} - \varepsilon(u_{r,c-1} + u_{r,c+1}) - (u_{r-1,c} + u_{r+1,c}).$$
  1. Prove that for any threshold $\theta_{\text{AMG}} \in (\varepsilon, 1]$ (e.g. $\theta_{\text{AMG}} = 0.25$), the strong-connection set $S_{(r,c)}$ contains **only** the vertical neighbors $(r-1, c)$ and $(r+1, c)$, while horizontal edges are classified as weak ($D_i^w$).
  2. Explain why standard geometric $2h \times 2h$ full coarsening fails on $A_\varepsilon$ with point smoothers (consider the error mode $e_{r,c} = (-1)^c \sin(\pi r h)$), whereas Ruge–Stüben AMG automatically semi-coarsens only along $y$ within each vertical column.
  3. Build $A_\varepsilon$ in Python for $n = 6, \varepsilon = 10^{-3}$, inspect `ruge_stuben_strength(A_eps, theta=0.25)`, and verify that zero horizontal edges appear in $S_i$ and that `AlgebraicMultigrid(A_eps)` converges in $\le 10$ V-cycles.
- **Links**: [Hint 9](./hints.md#hint-9) | [Solution 9](./solutions.md#solution-9)

---

### Problem 10: Symmetrized Gauss–Seidel Identity & the Xu–Zikatanov Constant $K_{\text{XZ}}$ <a id="problem-10"></a>
- **Difficulty**: `Level 4`
- **Sub-Branch**: [23.2 Algebraic Multigrid & XZ Identity](../02-algebraic-multigrid-and-xz-identity/README.md)
- **Problem Focus**: Prove the algebraic factorization $(I - R_{\text{gs}}^T A)(I - R_{\text{gs}} A) = I - M_{\text{sym}}^{-1} A$ with $M_{\text{sym}} = (D+L)D^{-1}(D+L^T)$ and derive the Schur-complement formula for $K_{\text{XZ}}$.
- **Statement**:
  Let $A = D + L + L^T \succ 0$ and $R_{\text{gs}} = (D + L)^{-1}$.
  1. Prove algebraically that the symmetric Gauss–Seidel error propagation matrix $(I - R_{\text{gs}}^T A)(I - R_{\text{gs}} A)$ equals $I - R_{\text{sym}} A$ where $R_{\text{sym}}^{-1} = M_{\text{sym}} = (D + L) D^{-1} (D + L^T) = A + L D^{-1} L^T$.
  2. Prove that for any fixed fine vector $v \in \mathbb{R}^N$, minimizing $\|v - P w_c\|_{M_{\text{sym}}}^2$ over $w_c \in \mathbb{R}^{N_c}$ yields $v^T Q_{\text{XZ}} v$ where $Q_{\text{XZ}} = M_{\text{sym}} - M_{\text{sym}} P (P^T M_{\text{sym}} P)^{-1} P^T M_{\text{sym}}$.
  3. Execute `verify_xz_two_grid_identity` on `poisson_1d_matrix(9)` in Python and assert that $\|E_{\text{TG}}\|_A^2$ and $1 - 1/K_{\text{XZ}}$ agree to within $10^{-6}$.
- **Links**: [Hint 10](./hints.md#hint-10) | [Solution 10](./solutions.md#solution-10)

---

### Problem 11: Conjugate Gradient Orthogonality, $A$-Conjugacy & Chebyshev Rate Proof <a id="problem-11"></a>
- **Difficulty**: `Level 4`
- **Sub-Branch**: [23.3 Krylov Preconditioning & SDD Laplacians](../03-krylov-preconditioning-and-sdd-laplacians/README.md)
- **Problem Focus**: Prove the inductive orthogonality invariants of CG, derive the Chebyshev polynomial bound $2\big(\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}\big)^k$, and verify exact $N$-step termination and $A$-conjugacy numerically.
- **Statement**:
  1. Prove by mathematical induction on $k$ that in exact arithmetic, Conjugate Gradient generates residuals satisfying $\langle r_i, r_j \rangle = 0$ ($i \neq j$) and search directions satisfying $\langle p_i, A p_j \rangle = 0$ ($i \neq j$), with $\operatorname{span}\{p_0, \dots, p_{k-1}\} = \mathcal{K}_k(A, r_0)$.
  2. Prove that evaluating the degree-$k$ Chebyshev polynomial $T_k(t) = \frac{1}{2}\big((t + \sqrt{t^2-1})^k + (t - \sqrt{t^2-1})^k\big)$ at $t = \frac{\kappa+1}{\kappa-1}$ yields $T_k\!\big(\frac{\kappa+1}{\kappa-1}\big)^{-1} \le 2\big(\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}\big)^k$.
  3. Write a Python test tracking the search directions $p_0, \dots, p_{N-1}$ and residuals $r_0, \dots, r_{N-1}$ on an $N = 8$ SPD system, asserting pairwise orthogonality $|p_i^T A p_j| < 10^{-11}$ and $|r_i^T r_j| < 10^{-11}$ for all $i \neq j$, and verifying $\|e_k\|_A \le 2\big(\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}\big)^k \|e_0\|_A$ at every step.
- **Links**: [Hint 11](./hints.md#hint-11) | [Solution 11](./solutions.md#solution-11)

---

## Level 5 — Doctoral-Level Research Preparation (2 Problems)

### Problem 12: Gremban's Double-Cover Reduction from General SDD Matrices to SDDM Graph Laplacians <a id="problem-12"></a>
- **Difficulty**: `Level 5`
- **Sub-Branch**: [23.3 Krylov Preconditioning & SDD Laplacians](../03-krylov-preconditioning-and-sdd-laplacians/README.md)
- **Problem Focus**: Formulate and prove Gremban's (1996) double-cover reduction used by Spielman–Teng (2014) to reduce any Symmetric Diagonally Dominant (SDD) linear system with positive off-diagonals to an SDDM graph Laplacian system.
- **Statement**:
  Let $A \in \mathbb{R}^{n \times n}$ be a strictly Symmetric Diagonally Dominant (SDD) matrix ($A = A^T$ and $A_{ii} > \sum_{j \neq i} |A_{ij}|$), where off-diagonal entries may have **both positive and negative signs**. Decompose $A = D + A_n + A_p$, where $D = \operatorname{diag}(A)$, $(A_n)_{ij} = \min(0, A_{ij}) \le 0$ ($i \neq j$), and $(A_p)_{ij} = \max(0, A_{ij}) \ge 0$ ($i \neq j$). Define the $2n \times 2n$ block matrix:
  $$\tilde{A} = \begin{pmatrix} D + A_n & -A_p \\ -A_p & D + A_n \end{pmatrix}.$$
  1. Prove that $\tilde{A}$ is an **SDDM matrix** (symmetric, all off-diagonal entries $\le 0$, and strictly diagonally dominant with identical row-dominance margins to $A$).
  2. Prove that if $\tilde{x} = \begin{pmatrix} x_+ \\ x_- \end{pmatrix}$ solves $\tilde{A} \tilde{x} = \begin{pmatrix} b/2 \\ -b/2 \end{pmatrix}$, then $x = x_+ - x_-$ satisfies $A x = b$ and $x_+ + x_- = 0$.
  3. Implement Gremban's reduction in Python, solve an SDD system containing positive off-diagonal entries by running `AlgebraicMultigrid` + `preconditioned_conjugate_gradient` on $\tilde{A}$, and verify $\|A(x_+ - x_-) - b\|_2 < 10^{-9}$.
- **Links**: [Hint 12](./hints.md#hint-12) | [Solution 12](./solutions.md#solution-12)

---

### Problem 13: Multigrid-Preconditioned Conjugate Gradient (AMG-PCG) Spectral Equivalence & Scaling <a id="problem-13"></a>
- **Difficulty**: `Level 5`
- **Sub-Branch**: [23.3 Krylov Preconditioning & SDD Laplacians](../03-krylov-preconditioning-and-sdd-laplacians/README.md)
- **Problem Focus**: Prove that a symmetric AMG V-cycle with energy contraction $\rho = \|I - B^{-1}A\|_A < 1$ yields a preconditioned condition number $\kappa(B^{-1}A) \le \frac{1+\rho}{1-\rho}$ (or $\frac{1}{1-\rho}$ when $B \succeq A$) and benchmark CG vs. SSOR-PCG vs. AMG-PCG across 2D Poisson and random SDDM graphs.
- **Statement**:
  Let $B^{-1}$ be the linear operator corresponding to one symmetric V-cycle starting from $x_0 = 0$, with error operator $E = I - B^{-1} A$.
  1. Suppose $E$ is self-adjoint in $\langle \cdot, \cdot \rangle_A$ with $0 \preceq E \preceq \rho I$ ($\rho < 1$). Prove that all eigenvalues of $B^{-1} A$ lie in $[1 - \rho, 1]$, so $\kappa(B^{-1} A) \le \frac{1}{1 - \rho}$.
  2. Using Theorem 3 ($\rho = 1 - 1/K_{\text{XZ}}$), deduce that $\kappa(B^{-1} A) \le K_{\text{XZ}}$, directly linking the Xu–Zikatanov approximation constant to the Chebyshev convergence rate of AMG-PCG:
     $$\|e_k\|_A \le 2 \left(\frac{\sqrt{K_{\text{XZ}}} - 1}{\sqrt{K_{\text{XZ}}} + 1}\right)^k \|e_0\|_A.$$
  3. Run a comparative Python experiment on `dirichlet_laplacian_2d(15)` and `random_sdd_laplacian(50, extra_edges=80, ground_weight=0.05)`, verifying that AMG-PCG converges in fewer than $1/3$ the iterations of unpreconditioned CG.
- **Links**: [Hint 13](./hints.md#hint-13) | [Solution 13](./solutions.md#solution-13)

---

## Level 6 — Frontier Research Challenges (2 Problems)

### Problem 14: High-Wavenumber Indefinite Helmholtz Breakdown & Complex-Shifted Laplacian Preconditioning (`Dossier 18B`) <a id="problem-14"></a>
- **Difficulty**: `Level 6`
- **Sub-Branch**: [23.2 Algebraic Multigrid & XZ Identity](../02-algebraic-multigrid-and-xz-identity/README.md) / [Dossier 18B](../../../../04-research-frontier/open-problems/level-6-frontier-dossiers.md)
- **Problem Focus**: Demonstrate mathematically and empirically why standard Galerkin coarse-grid correction fails on the indefinite Helmholtz equation $(-\Delta - k^2) u = f$ once $k H \sim \pi$, and analyze the Erlangga–Vuik–Oosterlee complex-shifted Laplacian preconditioner.
- **Statement**:
  Discretizing the 1D Helmholtz equation $-u'' - k^2 u = f$ on spacing $h = 1/(n+1)$ yields the symmetric **indefinite** matrix $A_k = A_0 - k^2 I$, whose eigenvalues are $\lambda_m(A_k) = \frac{4}{h^2}\sin^2\!\big(\frac{m\pi h}{2}\big) - k^2$.
  1. Show that when $k > \pi$, $A_k$ has both negative eigenvalues (for $m \lesssim k / \pi$) and positive eigenvalues (for $m \gtrsim k / \pi$). Prove that a coarse grid of spacing $H = 2h$ underestimates phase speed (dispersion pollution), shifting a near-zero fine eigenvalue $\lambda_m(A_k) > 0$ into a negative coarse eigenvalue $\lambda_m(A_{k,H}) < 0$ (or vice versa) so that $I - P A_{k,c}^{-1} P^T A_k$ **amplifies** rather than damps modes near $m \approx k/\pi$.
  2. Analyze the **Complex-Shifted Laplacian (CSL)** preconditioner $M_\beta = A_0 - (1 + i \beta) k^2 I$ ($\beta > 0$): prove that all eigenvalues of $M_\beta^{-1} A_k$ lie on a circle in the complex plane passing through $1$ with diameter bounded away from $0$ when $\beta = \Omega(1)$, and explain the fundamental trade-off of Dossier 18B ($\beta = O(1/k)$ is needed for $O(1)$ outer Krylov steps, but multigrid fails on $M_\beta$ unless $\beta = \Omega(1)$).
  3. Implement a 1D Helmholtz two-grid spectral analyzer in Python comparing the spectral radius / operator norm of standard two-grid correction on SPD Poisson ($k = 0$) versus indefinite Helmholtz ($k > \pi$), verifying the breakdown predicted in Part 1.
- **Links**: [Hint 14](./hints.md#hint-14) | [Solution 14](./solutions.md#solution-14)

---

### Problem 15: Kernel-Independent Low-Rank Off-Diagonal Compression ($\mathcal{H}$-Matrix / FMM Rank Dual) <a id="problem-15"></a>
- **Difficulty**: `Level 6`
- **Sub-Branch**: [23.1 Barnes–Hut & Fast Multipole Method](../01-barnes-hut-and-fast-multipole-method/README.md) & [Branch 15 RandNLA](../../15-randomized-numerical-linear-algebra/README.md)
- **Problem Focus**: Connect the analytical Greengard–Rokhlin `M2L` operator to algebraic numerical low-rank off-diagonal compression ($\mathcal{H}$-matrices / HODLR), proving that any well-separated interaction block $K_{T, S} \in \mathbb{R}^{|T| \times |S|}$ has numerical $\varepsilon$-rank $r_\varepsilon \le p + 1 = O(\log(1/\varepsilon))$.
- **Statement**:
  Let $S = \{z_1', \dots, z_m'\} \subset B(z_0, r)$ and $T = \{z_1, \dots, z_\ell\} \subset B(z_L, r)$ be well-separated 2D particle clusters ($|z_L - z_0| \ge r / \eta$ with $\eta < 1/2$), and define the dense interaction block $(K_{T,S})_{i,j} = \ln|z_i - z_j'|$.
  1. Using the degree-$p$ local Taylor expansion of $\ln(z_i - z_j')$ around $z_L$, prove that $K_{T,S}$ decomposes as a sum of a rank-$\le (2p + 2)$ real matrix $U_p V_p^T$ plus a remainder $E_p$ satisfying $|(E_p)_{i,j}| \le \frac{1}{p+1}\frac{\eta^{p+1}}{1-\eta}$.
  2. Deduce by the Eckart–Young–Mirsky Theorem (`Stage G, Branch 15`) that the $(2p + 3)$-th singular value of $K_{T,S}$ decays exponentially:
     $$\sigma_{2p+3}(K_{T,S}) \le \|E_p\|_F \le \frac{\sqrt{\ell m}}{p+1}\frac{\eta^{p+1}}{1-\eta},$$
     explaining why Randomized SVD / Proxy-Surface KIFMM can compress well-separated blocks algebraically in $O((m+\ell)p^2)$ time even when no analytic multipole expansion is known for the PDE Green's function!
  3. Construct a $24 \times 24$ well-separated 2D logarithmic interaction matrix $K_{T,S}$ in Python, compute its low-rank approximation via Gram–Schmidt / SVD truncation at rank $r = 10$, and verify that relative Frobenius error is $< 10^{-5}$, whereas an overlapping (near-field) block has slow singular value decay ($> 10^{-1}$ at rank $10$).
- **Links**: [Hint 15](./hints.md#hint-15) | [Solution 15](./solutions.md#solution-15)
