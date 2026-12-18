# Branch 23 — Scientific Computing, Fast Multipole & Multigrid PDE Solvers (`03-scicomp`)

> **Position in Curriculum**: Stage 03 (Beyond Core TDA) — Branch 23 (`03.23`)  
> **Primary Companion Module**: [`scicomp_and_pde_solvers.py`](./scicomp_and_pde_solvers.py)  
> **Interactive Lecture Deck**: [`23-scientific-computing-and-pde-solvers.html`](../../../slides/beyond-tda/23-scientific-computing-and-pde-solvers.html)  
> **Exercise Suite**: [`problems.md`](./exercises/problems.md) | [`hints.md`](./exercises/hints.md) | [`solutions.md`](./exercises/solutions.md)  
> **Sub-Branches**: [01 Barnes–Hut & Fast Multipole Method](./01-barnes-hut-and-fast-multipole-method/README.md) | [02 Algebraic Multigrid & XZ Identity](./02-algebraic-multigrid-and-xz-identity/README.md) | [03 Krylov Preconditioning & SDD Laplacians](./03-krylov-preconditioning-and-sdd-laplacians/README.md)

---

## Stage A — Plain-Language Intuition: Taming Long-Range Physics and Mesh Ill-Conditioning

Scientific computing simulates continuous physical laws—gravitational and electrostatic $N$-body interactions, heat diffusion, fluid pressure, and electromagnetic waves—on discrete digital computers. Immediately, two fundamental algorithmic bottlenecks arise:

1. **The Dense $N$-Body Bottleneck ($\Theta(N^2)$ All-Pairs Coupling)**: Every charged particle or gravitational mass interacts with every other particle across the entire domain because the Coulomb/Laplace potential $\Phi(r)$ decays slowly with distance ($\ln r$ in 2D, $1/r$ in 3D) rather than vanishing outside a small cutoff radius. Evaluating all $\binom{N}{2}$ pairwise forces directly requires $\Theta(N^2)$ operations—making a $10^8$-star galaxy simulation ($10^{16}$ operations per time step) intractable.
2. **The Sparse Elliptic PDE Conditioning Bottleneck ($\kappa = \Theta(h^{-2})$)**: When a partial differential equation such as the Poisson equation $-\Delta u = f$ is discretized on a grid of spacing $h = 1/(n+1)$ with $N = n^d$ unknowns, the resulting matrix $A \in \mathbb{R}^{N \times N}$ is sparse ($\text{nnz}(A) = \Theta(N)$), yet its condition number explodes as $\kappa(A) = \lambda_{\max}(A)/\lambda_{\min}(A) = \Theta(h^{-2}) = \Theta(N^{2/d})$. Local relaxation schemes (Jacobi, Gauss–Seidel) damp high-frequency grid oscillations in $O(1)$ sweeps but stall on smooth, long-wavelength errors, requiring $\Theta(h^{-2})$ iterations; even optimal Krylov methods (Conjugate Gradient) require $\Theta(\sqrt{\kappa}) = \Theta(h^{-1})$ iterations.

This branch resolves both bottlenecks by **hierarchical multiscale decomposition**:

- **Spatial Tree & Multipole Compression (`03.23.1`)**: Distant clusters of particles look like a single aggregate source when viewed from far away. **Barnes–Hut** ($O(N \log N)$) replaces well-separated boxes of diameter $w$ at distance $R$ ($w/R < \theta$) by their monopole center of mass, while the **Greengard–Rokhlin Fast Multipole Method (FMM)** ($O(N \log^d(1/\varepsilon))$) translates truncated complex harmonic / spherical harmonic series between boxes on a quadtree/octree (`P2M -> M2M -> M2L -> L2L -> L2P`), achieving machine precision $\varepsilon$ in strict linear time $O(N)$.
- **Multigrid & Algebraic Subspace Correction (`03.23.2`)**: A smooth low-frequency error wave on a fine grid $h$ looks oscillatory on a coarser grid $2h, 4h, \dots$. **Geometric Multigrid (GMG)** and **Ruge–Stüben Algebraic Multigrid (AMG)** pair a local smoother with Galerkin coarse-grid projections $A_c = P^T A P$. Governed by the exact **Xu–Zikatanov (XZ) subspace-correction identity**, a symmetric V-cycle contracts energy-norm error by a mesh-independent constant $\rho < 1$, solving SPD elliptic PDEs in optimal $O(N)$ work.
- **Krylov Subspace Acceleration & SDD Laplacian Preconditioning (`03.23.3`)**: Wrapping an AMG V-cycle or a Spielman–Teng spectral graph preconditioner inside **Preconditioned Conjugate Gradient (PCG)** collapses the effective condition number from $\Theta(h^{-2})$ to $\kappa(M^{-1}A) = O(1)$, guaranteeing Chebyshev-optimal convergence in $O(\ln(1/\varepsilon))$ matrix-vector passes.

### Curriculum Map of Branch 23 Sub-Branches

| Sub-Branch | Core Mathematical Object | Flagship Guarantee | Companion Code Target |
| :--- | :--- | :--- | :--- |
| [01 Barnes–Hut & Fast Multipole Method](./01-barnes-hut-and-fast-multipole-method/README.md) | Quadtrees/octrees, MAC $w/R < \theta$, Laurent/Taylor expansions (`M2M`, `M2L`, `L2L`) | $O(N \log N)$ Barnes–Hut; $O(N \log^d(1/\varepsilon))$ FMM with $O(\eta^{p+1})$ truncation decay | `Particle2D`, `direct_nbody_2d`, `BarnesHutQuadtree2D`, `FastMultipole2D` |
| [02 Algebraic Multigrid & XZ Identity](./02-algebraic-multigrid-and-xz-identity/README.md) | Ruge–Stüben strength $S_i$, C/F split, prolongation $P$, Galerkin $A_c = P^T A P$ | $\lVert E_{\text{TG}} \rVert_A^2 = 1 - 1/K_{\text{XZ}}$ exact energy identity; $O(N)$ mesh-independent solve | `geometric_multigrid_vcycle_1d`, `solve_poisson_2d_gmg`, `AlgebraicMultigrid`, `verify_xz_two_grid_identity` |
| [03 Krylov Preconditioning & SDD Laplacians](./03-krylov-preconditioning-and-sdd-laplacians/README.md) | Krylov space $\mathcal{K}_k(A, r_0)$, Chebyshev polynomials $T_k$, SDDM Laplacians | $\lVert e_k \rVert_A \le 2\big(\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}\big)^k \lVert e_0 \rVert_A$; AMG-PCG $\kappa(M^{-1}A) = O(1)$ | `conjugate_gradient`, `preconditioned_conjugate_gradient`, `make_amg_preconditioner`, `random_sdd_laplacian` |

---

## Stage B — Historical Genesis & Intellectual Lineage

- **1952 (Krylov Subspace Optimization)**: Magnus Hestenes and Eduard Stiefel introduced the **Conjugate Gradient (CG)** method as an exact $N$-step direct solver; Reid (1971) and Concus, Golub, and O'Leary (1976) reinterpreted CG as an iterative preconditioned solver governed by Chebyshev min-max polynomial bounds in the $A$-energy norm.
- **1964–1977 (Geometric Multigrid)**: Fedorenko (1964) formulated the first two-grid relaxation cycle for Poisson's equation, and **Achi Brandt (1977)** (*Mathematics of Computation*) established multi-level adaptive Geometric Multigrid (GMG), proving via Local Fourier Analysis (LFA) that combining local smoothing with coarse-grid correction achieves textbook $O(N)$ work per digit of accuracy.
- **1986 (Hierarchical Tree $N$-Body)**: **Josh Barnes and Piet Hut (1986)** (*Nature*) introduced the adaptive octree $N$-body algorithm with the Multipole Acceptance Criterion (MAC) $w/R < \theta$, lowering astrophysical force calculations from $O(N^2)$ to $O(N \log N)$.
- **1987 (The Fast Multipole Revolution)**: **Leslie Greengard and Vladimir Rokhlin (1987)** (*Journal of Computational Physics*) recognized that Barnes–Hut evaluates tree nodes per target particle ($O(N \log N)$) without compressing target interactions; by introducing **Multipole-to-Local (`M2L`)** and **Local-to-Local (`L2L`)** operators across a constant-size interaction list (at most $27$ boxes in 2D, $189$ in 3D), they achieved true $O(N)$ complexity with analytical error bounds $O(\eta^{p+1})$.
- **1987 (Algebraic Multigrid)**: **John Ruge and Klaus Stüben (1987)** (*Multigrid Methods*, SIAM) freed multigrid from structured geometric meshes by inventing **Algebraic Multigrid (AMG)**, inferring coarse variables ($C/F$ splitting) and interpolation weights $P$ purely from the sparse matrix graph $A$.
- **2004–2017 (Nearly-Linear Graph Laplacians & Exact XZ Subspace Theory)**: **Daniel Spielman and Shang-Hua Teng (STOC 2004 / SIAM J. Comput. 2014)** proved that symmetric diagonally dominant (SDD) linear systems can be solved in nearly-linear $\tilde{O}(m \log(1/\varepsilon))$ time via spectral sparsification and low-stretch subgraph preconditioners. In parallel, **Jinchao Xu and Ludmil Zikatanov (2002; *Acta Numerica* 2017)** proved the exact multiplicative subspace-correction identity (`XZ Identity`), unifying GMG, AMG, and domain decomposition under a single operator-norm equality without loose triangle-inequality constants.

---

## Stage C — Concrete Motivating Problem & Worked Numerical Traces

### Motivating Problem
1. **Continuous-Field Interaction ($N$-Body)**: Given $N$ point charges $\{(z_j, q_j)\}_{j=1}^N \subset \mathbb{C} \times \mathbb{R}$ in 2D, evaluate all potentials $\Phi(z_i) = \sum_{j \neq i} q_j \ln|z_i - z_j|$ and electric fields $\mathbf{F}(z_i) = \sum_{j \neq i} q_j \frac{z_i - z_j}{|z_i - z_j|^2}$ to tolerance $\varepsilon$ in $O(N)$ operations.
2. **Discrete Elliptic Boundary-Value PDE**: Solve the 1D/2D Dirichlet Poisson system $A u = f$ where $(-u''(x) = f(x)$ on $(0,1)$, $u(0)=u(1)=0$) has tridiagonal stiffness matrix $A = h^{-2} \operatorname{tridiag}(-1, 2, -1) \in \mathbb{R}^{n \times n}$, without paying $\Theta(n^2)$ relaxation sweeps.

### Worked Trace 1 — 2D Complex Multipole Expansion & `M2L` Translation
Consider two source charges inside a box centered at $z_0 = 0 + 0i$ of radius $r = 0.5$:
- Particle 1: $z_1 = 0.2 + 0i$, charge $q_1 = +1$.
- Particle 2: $z_2 = -0.2 + 0i$, charge $q_2 = +1$.
We evaluate the complex potential $\Phi(z) = \operatorname{Re}\big(\sum_{j=1}^2 q_j \ln(z - z_j)\big)$ at a well-separated target point $z = 2 + 0i$ ($|z - z_0| = 2$, ratio $\eta = |z_j - z_0| / |z - z_0| = 0.2 / 2.0 = 0.1 < 1$):
1. **Exact Potential**:
   $$\Phi_{\text{exact}}(2) = 1 \cdot \ln|2 - 0.2| + 1 \cdot \ln|2 - (-0.2)| = \ln(1.8) + \ln(2.2) = \ln(3.96) \approx 1.37624403.$$
2. **Particle-to-Multipole (`P2M`) Moments up to Order $p = 2$**:
   - Monopole moment: $a_0 = q_1 + q_2 = 1 + 1 = 2$.
   - Dipole moment ($k=1$): $a_1 = -\frac{1}{1}\big(q_1(z_1 - z_0) + q_2(z_2 - z_0)\big) = -(0.2 - 0.2) = 0$ (symmetric cancellation!).
   - Quadrupole moment ($k=2$): $a_2 = -\frac{1}{2}\big(q_1(z_1 - z_0)^2 + q_2(z_2 - z_0)^2\big) = -\frac{1}{2}(0.04 + 0.04) = -0.04$.
3. **Multipole Evaluation at $z = 2$**:
   - Order $p = 0$ (Barnes–Hut monopole): $\Phi^{(0)}(2) = a_0 \ln(2) = 2 \ln(2) = \ln(4.00) \approx 1.38629436$ (absolute error $1.005 \times 10^{-2}$).
   - Order $p = 2$ (FMM quadrupole):
     $$\Phi^{(2)}(2) = a_0 \ln(2) + \frac{a_1}{2^1} + \frac{a_2}{2^2} = 2\ln(2) + 0 - \frac{0.04}{4} = 2\ln(2) - 0.01 \approx 1.37629436.$$
   The error drops by a factor of $200\times$ to $5.03 \times 10^{-5} \approx \frac{2}{4}\eta^4 = 0.5 \times 10^{-4}$!

### Worked Trace 2 — Two-Grid V-Cycle & Xu–Zikatanov Identity on 1D Poisson ($n = 3$)
Let $n = 3$ interior nodes ($h = 1/4$) with unscaled 1D Poisson matrix $A$ and right-hand side $b = (2, 0, 2)^T$:
$$A = \begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{pmatrix}, \qquad u^* = A^{-1} b = \begin{pmatrix} 2 \\ 2 \\ 2 \end{pmatrix}.$$
Notice $u^* = (2, 2, 2)^T$ is a smooth (flat-interior) mode, whereas any initial guess $u^{(0)} = (0, 0, 0)^T$ has initial error $e^{(0)} = u^* - u^{(0)} = (2, 2, 2)^T = (1, \sqrt{2}, 1)^T + (1, -\sqrt{2}, 1)^T$ mixing the lowest eigenmode $v_1 = (1, \sqrt{2}, 1)^T$ ($\lambda_1 = 2 - \sqrt{2} \approx 0.5858$) and highest eigenmode $v_3 = (1, -\sqrt{2}, 1)^T$ ($\lambda_3 = 2 + \sqrt{2} \approx 3.4142$).
1. **Pre-Smoothing (1 step of Damped Jacobi with $\omega = 2/3$, $D^{-1} = \frac{1}{2}I_3$)**:
   $$u^{(1)} = u^{(0)} + \frac{\omega}{2} r^{(0)} = \frac{1}{3} b = \begin{pmatrix} 2/3 \\ 0 \\ 2/3 \end{pmatrix}.$$
   Look at the new error $e^{(1)} = u^* - u^{(1)} = (\frac{4}{3}, 2, \frac{4}{3})^T$: because $1 - \frac{\omega}{2}\lambda_3 = 1 - \frac{2+\sqrt{2}}{3} = \frac{1-\sqrt{2}}{3} \approx -0.138$, the oscillatory component $v_3$ shrunk by $7.2\times$, leaving an almost purely smooth triangle wave $(\frac{4}{3}, 2, \frac{4}{3})^T \approx \frac{4}{3}(1, 1.5, 1)^T$!
2. **Residual & Restriction to Coarse Node $x_2$ ($n_c = 1$)**:
   - Fine residual: $r^{(1)} = b - A u^{(1)} = (2, 0, 2)^T - (\frac{4}{3}, -\frac{4}{3}, \frac{4}{3})^T = (\frac{2}{3}, \frac{4}{3}, \frac{2}{3})^T$.
   - Linear prolongation $P = \big(\frac{1}{2}, 1, \frac{1}{2}\big)^T \in \mathbb{R}^{3 \times 1}$ and restriction $R = P^T = \big(\frac{1}{2}, 1, \frac{1}{2}\big)$.
   - Restricted coarse residual: $r_c = R r^{(1)} = \frac{1}{2}\big(\frac{2}{3}\big) + 1\big(\frac{4}{3}\big) + \frac{1}{2}\big(\frac{2}{3}\big) = 2$.
3. **Exact Galerkin Coarse Solve ($A_c = P^T A P$)**:
   $$A_c = \begin{pmatrix} \frac{1}{2} & 1 & \frac{1}{2} \end{pmatrix} \begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{pmatrix} \begin{pmatrix} 1/2 \\ 1 \\ 1/2 \end{pmatrix} = \begin{pmatrix} \frac{1}{2} & 1 & \frac{1}{2} \end{pmatrix} \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix} = 1.$$
   Therefore the coarse error equation $A_c e_c = r_c$ gives $1 \cdot e_c = 2 \implies e_c = 2$.
4. **Prolongation & Coarse-Grid Correction**:
   $$u^{(2)} = u^{(1)} + P e_c = \begin{pmatrix} 2/3 \\ 0 \\ 2/3 \end{pmatrix} + \begin{pmatrix} 1 \\ 2 \\ 1 \end{pmatrix} = \begin{pmatrix} 5/3 \\ 2 \\ 5/3 \end{pmatrix}, \qquad e^{(2)} = u^* - u^{(2)} = \begin{pmatrix} 1/3 \\ 0 \\ 1/3 \end{pmatrix}.$$
5. **Post-Smoothing (1 step of Damped Jacobi $\omega = 2/3$)**:
   Residual $r^{(2)} = A e^{(2)} = (\frac{2}{3}, -\frac{2}{3}, \frac{2}{3})^T$, so
   $$u^{(3)} = u^{(2)} + \frac{1}{3} r^{(2)} = \begin{pmatrix} 5/3 + 2/9 \\ 2 - 2/9 \\ 5/3 + 2/9 \end{pmatrix} = \begin{pmatrix} 17/9 \\ 16/9 \\ 17/9 \end{pmatrix}, \qquad e^{(3)} = \begin{pmatrix} 1/9 \\ 2/9 \\ 1/9 \end{pmatrix} = \frac{1}{9}\begin{pmatrix} 1 \\ 2 \\ 1 \end{pmatrix}.$$
   In **one** two-grid V-cycle, the initial error $(2, 2, 2)^T$ shrunk to $(\frac{1}{9}, \frac{2}{9}, \frac{1}{9})^T$—a $>9\times$ reduction per cycle!

---

## Stage D — Algorithmic Walkthrough: The FMM and AMG V-Cycle Pipelines

```
 [A] GREENGARD-ROKHLIN FAST MULTIPOLE PIPELINE (O(N) TOTAL WORK)
 ───────────────────────────────────────────────────────────────
   Leaves (Level L) ──(P2M)──► Multipole Moments a_k(box)
         │
      (M2M) Upward Pass (Level L -> 2): Shift child moments to parent center
         ▼
   Interaction Lists ──(M2L)──► Local Taylor Coefficients c_l(target_box)
         │                      (<= 27 well-separated boxes per node in 2D)
      (L2L) Downward Pass (Level 2 -> L): Shift parent local series to children
         ▼
   Leaves (Level L) ──(L2P + P2P)──► Far-field Horner eval + 9-box near-field direct sum


 [B] ALGEBRAIC MULTIGRID (AMG) SETUP & SYMMETRIC V-CYCLE PIPELINE
 ────────────────────────────────────────────────────────────────
   Setup Phase (Purely from Sparse Matrix Graph A_0 = A):
     1. Strength of Connection: S_i = { j != i : -A_{ij} >= theta * max_{k != i}(-A_{ik}) }
     2. Two-Pass Ruge-Stuben C/F Splitting -> Coarse nodes C, Fine nodes F
     3. Direct/Standard Prolongation P in R^{n x n_c}, Restriction R = P^T
     4. Galerkin Coarse Operator: A_{l+1} = P_l^T A_l P_l  (recurse until n_L <= N_min)

   Solve Phase — Symmetric V-Cycle V(A_l, u_l, b_l):
     u_l ──► [Forward GS Pre-Smooth] ──► r_l = b_l - A_l u_l
                                                 │
                                          r_{l+1} = P_l^T r_l  (Restriction)
                                                 ▼
     u_l ◄── [Backward GS Post-Smooth] ◄── u_l += P_l V(A_{l+1}, 0, r_{l+1})
```

---

## Stage E — Mathematical Foundations & Formal Definitions

| Symbol | Domain & Definition |
| :--- | :--- |
| $z_j = x_j + i y_j \in \mathbb{C}$, $q_j \in \mathbb{R}$ | Complex 2D coordinates and charge/mass of particle $j \in \{1, \dots, N\}$. |
| $\Phi(z) = \operatorname{Re}\sum_{j} q_j \ln(z - z_j)$ | 2D harmonic electrostatic/gravitational logarithmic potential ($\Delta \Phi = 0$ away from sources). |
| $\theta \in (0, 1)$, $\eta \in (0, 1/\sqrt{2})$ | Barnes–Hut MAC opening angle $w/R < \theta$; FMM multipole convergence ratio $r / \lvert z - z_0 \rvert \le \eta$. |
| $p \in \mathbb{Z}_{\ge 1}$ | Multipole/Taylor truncation order ($p+1$ complex coefficients $a_0, \dots, a_p$ per box). |
| $A \in \mathbb{R}^{N \times N}$, $A \succ 0$ | Symmetric Positive Definite (SPD) stiffness/Laplacian matrix ($x^T A x > 0$ for all $x \neq 0$). |
| $\lVert v \rVert_A = \sqrt{v^T A v}$, $\langle u, v \rangle_A = u^T A v$ | Energy norm and $A$-inner product induced by SPD operator $A$. |
| $\kappa(A) = \lambda_{\max}(A)/\lambda_{\min}(A)$ | Spectral condition number of SPD matrix $A$. |
| $A = D + L + L^T$ | Splitting of SPD matrix $A$ into diagonal $D$, strictly lower triangular $L$, and upper $U = L^T$. |
| $M_{\text{sym}} = (D + L) D^{-1} (D + L^T)$ | Symmetrized Gauss–Seidel preconditioner matrix satisfying $R_{\text{sym}} = M_{\text{sym}}^{-1} = R_{\text{gs}} + R_{\text{gs}}^T - R_{\text{gs}}^T A R_{\text{gs}}$. |
| $P \in \mathbb{R}^{N \times N_c}$, $A_c = P^T A P$ | Full-column-rank prolongation operator and Galerkin coarse-grid operator. |
| $\Pi_P = P A_c^{-1} P^T A$ | $A$-orthogonal projector onto coarse subspace $V_c = \operatorname{range}(P)$ ($\Pi_P^2 = \Pi_P$, $\Pi_P^T A = A \Pi_P$). |
| $\mathcal{K}_k(A, r_0)$ | Order-$k$ Krylov subspace $\operatorname{span}\{r_0, A r_0, A^2 r_0, \dots, A^{k-1} r_0\}$. |
| $T_k(t) = \cos(k \arccos t)$ | Degree-$k$ Chebyshev polynomial of the first kind ($t \in [-1, 1]$, $\cosh(k \operatorname{arccosh} t)$ for $\lvert t \rvert \ge 1$). |
| $\text{SDD} / \text{SDDM}$ | Symmetric Diagonally Dominant ($A_{ii} \ge \sum_{j \neq i} \lvert A_{ij} \rvert$); SDDM adds $A_{ij} \le 0$ ($i \neq j$) and strict dominance/invertibility. |

### Core Structural Definitions

1. **Well-Separated Boxes in Quadtrees/Octrees**: Two boxes $B_{\text{src}}, B_{\text{tgt}}$ at tree level $\ell$ (side length $h_\ell = 2^{-\ell} L$) are **colleagues** if they touch (at most $9$ boxes including self in 2D, $27$ in 3D), and **well-separated** if they are separated by at least one box width $h_\ell$. The **Interaction List** $\mathcal{I}(B)$ of box $B$ consists of all children of $B$'s parent's colleagues that are well-separated from $B$ ($|\mathcal{I}(B)| \le 6^2 - 3^2 = 27$ in 2D; $|\mathcal{I}(B)| \le 6^3 - 3^3 = 189$ in 3D).
2. **Galerkin Orthogonality & $A$-Norm Complementary Decomposition**: Because $A_c = P^T A P$, the coarse-grid projector $\Pi_P = P A_c^{-1} P^T A$ is self-adjoint in the $\langle \cdot, \cdot \rangle_A$ inner product ($\langle \Pi_P u, v \rangle_A = u^T A P A_c^{-1} P^T A v = \langle u, \Pi_P v \rangle_A$) and idempotent ($\Pi_P^2 = \Pi_P$). Consequently, for every vector $e \in \mathbb{R}^N$:
   $$\|e\|_A^2 = \|\Pi_P e\|_A^2 + \|(I - \Pi_P) e\|_A^2.$$
3. **Ruge–Stüben Strength of Connection & $C/F$ Splitting Axioms**: Given threshold $\theta_{\text{AMG}} \in (0, 1]$ (typically $0.25$), variable $i$ **strongly depends** on $j$ ($j \in S_i$) if $-A_{ij} \ge \theta_{\text{AMG}} \max_{k \neq i} (-A_{ik})$. A partition $V = C \sqcup F$ satisfies Ruge–Stüben compatibility if:
   - **(A1)** Every $i \in F$ strongly coupled to another $j \in F$ ($j \in S_i \cap F$) shares at least one common coarse interpolatory neighbor $k \in C_i \cap C_j$ ($C_i = S_i \cap C$).
   - **(A2)** $C$ is a maximal subset with fewer than two mutually strongly coupled $C$-points where possible, bounding operator complexity $\sigma_{\text{op}} = \sum_\ell \text{nnz}(A_\ell) / \text{nnz}(A_0) = O(1)$.

---

## Stage F — Algorithm Construction & Correctness Invariants

### 1. Greengard–Rokhlin 2D Fast Multipole Operators (`P2M`, `M2M`, `M2L`, `L2L`)
Let $w(z) = \sum_{j=1}^m q_j \ln(z - z_j)$ be the analytic logarithmic potential of $m$ charges inside a disk of radius $r$ centered at $z_0$:
- **P2MInvariant**: For any $|z - z_0| > r$, factoring $z - z_j = (z - z_0)\big(1 - \frac{z_j - z_0}{z - z_0}\big)$ and expanding $-\ln(1 - u) = \sum_{k=1}^\infty \frac{u^k}{k}$ yields the exact Laurent series
  $$w(z) = a_0 \ln(z - z_0) + \sum_{k=1}^\infty \frac{a_k}{(z - z_0)^k}, \qquad a_0 = \sum_{j=1}^m q_j, \quad a_k = \sum_{j=1}^m \frac{-q_j (z_j - z_0)^k}{k}.$$
- **M2M Translation** (shifting child center $z_0$ to parent center $z_P$, $\Delta = z_0 - z_P$):
  $$b_0 = a_0, \qquad b_\ell = -\frac{a_0 \Delta^\ell}{\ell} + \sum_{k=1}^\ell \binom{\ell - 1}{k - 1} a_k \Delta^{\ell - k} \quad (1 \le \ell \le p).$$
- **M2L Translation** (converting multipole about $z_0$ into local Taylor series $\sum_{\ell=0}^p c_\ell (z - z_L)^\ell$ about target center $z_L$, $\Delta = z_L - z_0$):
  $$c_0 = a_0 \ln \Delta + \sum_{k=1}^p \frac{a_k}{\Delta^k}, \qquad c_\ell = \frac{(-1)^{\ell - 1} a_0}{\ell \Delta^\ell} + (-1)^\ell \sum_{k=1}^p \binom{k + \ell - 1}{\ell} \frac{a_k}{\Delta^{k + \ell}} \quad (1 \le \ell \le p).$$
- **L2L Translation** (shifting parent local center $z_P$ to child center $z_C$, $\Delta_C = z_C - z_P$):
  $$d_\ell = \sum_{k=\ell}^p \binom{k}{\ell} c_k \Delta_C^{k - \ell} \quad (0 \le \ell \le p).$$

### 2. Ruge–Stüben Direct/Standard Prolongation & Symmetric V-Cycle
For any fine point $i \in F$, partition its neighbors $N_i = \{j \neq i : A_{ij} \neq 0\}$ into coarse interpolatory neighbors $C_i = S_i \cap C$, strong fine neighbors $D_i^s = S_i \cap F$, and weak neighbors $D_i^w = N_i \setminus S_i$. To ensure zero-row-sum constants are interpolated exactly ($\sum_{j \in C_i} w_{ij} = 1$ when $\sum_j A_{ij} = 0$), collapse weak couplings onto the diagonal and distribute each strong $F$–$F$ coupling $m \in D_i^s$ proportionally across common coarse neighbors $k \in C_i$:
$$w_{ij} = -\frac{1}{A_{ii} + \sum_{n \in D_i^w} A_{in}} \left( A_{ij} + \sum_{m \in D_i^s} \frac{A_{im} A_{mj}}{\sum_{k \in C_i} A_{mk}} \right), \qquad (P e_c)_i = \begin{cases} (e_c)_i & i \in C, \\ \sum_{j \in C_i} w_{ij} (e_c)_j & i \in F. \end{cases}$$
- **V-Cycle Symmetry Invariant**: Using forward Gauss–Seidel $(D+L)^{-1}$ for pre-smoothing, exact recursion on $A_c = P^T A P$, and backward Gauss–Seidel $(D+L^T)^{-1}$ for post-smoothing makes the full V-cycle linear operator $B_{\text{AMG}}^{-1}$ symmetric positive definite ($B_{\text{AMG}}^{-T} = B_{\text{AMG}}^{-1} \succ 0$), which is a strict prerequisite for using AMG as a preconditioner inside PCG!

### 3. Preconditioned Conjugate Gradient (PCG)
Given SPD matrix $A \succ 0$ and SPD preconditioner $M^{-1} \succ 0$:
- **Initialization**: $x_0 = 0$, $r_0 = b - A x_0$, $z_0 = M^{-1} r_0$, $p_0 = z_0$.
- **Loop Invariants at step $k$**:
  1. $x_k = \arg\min_{x \in \mathcal{K}_k(M^{-1}A, z_0)} \|x^* - x\|_A$.
  2. Preconditioned residuals are $M$-orthogonal ($\langle r_i, M^{-1} r_j \rangle = 0$ for $i \neq j$), and search directions are $A$-conjugate ($\langle p_i, A p_j \rangle = 0$ for $i \neq j$).

---

## Stage G — Theorems, Explicit Assumptions & Step-by-Step Proofs

### Theorem 1 (Greengard–Rokhlin Multipole Truncation Decay & $O(N \log^d(1/\varepsilon))$ Complexity)
**Statement**: Let $m$ charges $\{q_j\}_{j=1}^m$ lie inside a disk $D(z_0, r) \subset \mathbb{C}$ with total absolute charge $Q = \sum_{j=1}^m |q_j|$. For any target point $z \in \mathbb{C}$ satisfying $|z - z_0| \ge (1/\eta) r$ with separation ratio $\eta \in (0, 1)$ (in a standard 2D quadtree interaction list, $r = \frac{\sqrt{2}}{2}h_\ell$ and $|z - z_0| \ge \frac{3}{2}h_\ell$, so $\eta \le \frac{\sqrt{2}}{3} \approx 0.4714 < \frac{1}{2}$), the $p$-term truncated multipole expansion $\Phi_p(z) = \operatorname{Re}\big(a_0 \ln(z - z_0) + \sum_{k=1}^p a_k (z - z_0)^{-k}\big)$ satisfies:
$$\big|\Phi(z) - \Phi_p(z)\big| \le \frac{Q}{p+1} \frac{\eta^{p+1}}{1 - \eta}.$$
Consequently, choosing truncation order $p = \lceil \log_{1/\eta}(Q/\varepsilon) \rceil = \Theta(\log(1/\varepsilon))$ achieves uniform error $\le \varepsilon$ across all levels in $O(N p^2) = O(N \log^2(1/\varepsilon))$ total operations.

**Step-by-Step Proof**:
1. *Exact tail series*: By the expansion $-\ln\big(1 - \frac{z_j - z_0}{z - z_0}\big) = \sum_{k=1}^\infty \frac{1}{k}\big(\frac{z_j - z_0}{z - z_0}\big)^k$, Valid for $|z_j - z_0| \le r < |z - z_0|$, the complex potential truncation remainder is:
   $$R_p(z) = \sum_{k=p+1}^\infty \frac{a_k}{(z - z_0)^k} = -\sum_{k=p+1}^\infty \frac{1}{k} \sum_{j=1}^m q_j \left(\frac{z_j - z_0}{z - z_0}\right)^k.$$
2. *Triangle inequality and geometric ratio*: Since $|z_j - z_0| \le r$ and $|z - z_0| \ge r/\eta$, each ratio satisfies $\big|\frac{z_j - z_0}{z - z_0}\big| \le \eta < 1$. Applying the triangle inequality and factoring $\frac{1}{k} \le \frac{1}{p+1}$ for all $k \ge p+1$:
   $$\big|\Phi(z) - \Phi_p(z)\big| \le |R_p(z)| \le \sum_{k=p+1}^\infty \frac{1}{p+1} \left(\sum_{j=1}^m |q_j|\right) \eta^k = \frac{Q}{p+1} \sum_{k=p+1}^\infty \eta^k = \frac{Q}{p+1} \frac{\eta^{p+1}}{1 - \eta}.$$
3. *Operation count derivation*: With tree depth $L = \Theta(\log_4 N)$ so each leaf holds $O(1)$ particles, there are $O(N)$ boxes total across all levels.
   - `P2M` costs $O(p)$ per particle $\implies O(N p)$.
   - `M2M` and `L2L` cost $O(p^2)$ per box $\implies O(N p^2)$.
   - `M2L` executes at most $27$ translations of cost $O(p^2)$ per box $\implies O(27 N p^2) = O(N p^2)$.
   - `L2P` costs $O(p)$ per particle and `P2P` checks $9$ colleague leaves of $O(1)$ particles $\implies O(N p + N)$.
   Summing all phases yields $O(N p^2) = O(N \log^2(1/\varepsilon))$ in 2D (and $O(N \log^d(1/\varepsilon))$ via FFT/planewave-accelerated spherical harmonics in $d$ dimensions). $\blacksquare$

---

### Theorem 2 (Spectral Conditioning $\kappa(A_h) = \Theta(h^{-2})$ & Smoother High-Frequency Damping)
**Statement**: Let $A_h \in \mathbb{R}^{n \times n}$ be the 1D Dirichlet Poisson matrix on grid spacing $h = 1/(n+1)$: $(A_h u)_i = h^{-2}(2 u_i - u_{i-1} - u_{i+1})$. Then:
1. The normalized eigenvectors $v^{(k)}_j = \sqrt{2h} \sin(k \pi j h)$ ($k = 1, \dots, n$) have exact eigenvalues
   $$\lambda_k(A_h) = \frac{4}{h^2} \sin^2\!\left(\frac{k \pi h}{2}\right), \qquad \kappa(A_h) = \frac{\lambda_n}{\lambda_1} = \frac{\sin^2(n\pi h / 2)}{\sin^2(\pi h / 2)} = \frac{\cos^2(\pi h / 2)}{\sin^2(\pi h / 2)} = \frac{4}{\pi^2 h^2} + O(1) = \Theta(h^{-2}).$$
2. For $\omega$-damped Jacobi iteration $e^{(\nu+1)} = (I - \omega D^{-1} A_h) e^{(\nu)}$ ($D = \frac{2}{h^2}I_n$), choosing optimal damping $\omega^* = \frac{2}{3}$ uniformly contracts all **oscillatory (high-frequency) modes** $k \in [\frac{n+1}{2}, n]$ (where $\frac{k\pi h}{2} \in [\frac{\pi}{4}, \frac{\pi}{2})$) by a mesh-independent factor:
   $$\max_{k \ge (n+1)/2} \big|\mu_k(\tfrac{2}{3})\big| = \max_{\theta \in [\pi/4, \pi/2]} \left|1 - \frac{4}{3}\sin^2\theta\right| = \frac{1}{3},$$
   whereas the **smoothest mode** $k = 1$ has amplification factor $\mu_1(\frac{2}{3}) = 1 - \frac{4}{3}\sin^2(\frac{\pi h}{2}) = 1 - \frac{\pi^2}{3}h^2 + O(h^4) \to 1$ as $h \to 0$.

**Step-by-Step Proof**:
1. *Trigonometric eigenmode verification*: Using $\sin(\alpha - \beta) + \sin(\alpha + \beta) = 2\sin\alpha \cos\beta$ with $\alpha = k \pi j h$ and $\beta = k \pi h$, and noting $v^{(k)}_0 = \sin(0) = 0$ and $v^{(k)}_{n+1} = \sin(k\pi) = 0$:
   $$(A_h v^{(k)})_j = \frac{1}{h^2}\big(2 \sin(k\pi j h) - \sin(k\pi(j-1)h) - \sin(k\pi(j+1)h)\big) = \frac{2(1 - \cos(k\pi h))}{h^2} v^{(k)}_j = \frac{4\sin^2(k\pi h / 2)}{h^2} v^{(k)}_j.$$
   By Taylor expansion $\sin(\pi h / 2) = \frac{\pi h}{2} + O(h^3)$ and $\sin(n\pi h/2) = \cos(\pi h/2) = 1 - O(h^2)$, we obtain $\lambda_1 = \pi^2 + O(h^2)$, $\lambda_n = \frac{4}{h^2} - \pi^2 + O(h^2)$, and $\kappa(A_h) = \frac{4}{\pi^2 h^2} + O(1) = \Theta(h^{-2})$.
2. *Minimax optimal damping $\omega^* = 2/3$*: Because $D^{-1} = \frac{h^2}{2}I_n$, the smoother multiplier on mode $k$ is $\mu_k(\omega) = 1 - \omega \frac{h^2}{2}\lambda_k = 1 - 2\omega \sin^2(\frac{k\pi h}{2})$. On the oscillatory range $\sin^2(\frac{k\pi h}{2}) \in [\frac{1}{2}, 1]$, $\mu_k(\omega)$ decreases linearly from $1 - \omega$ at $\sin^2 = \frac{1}{2}$ to $1 - 2\omega$ at $\sin^2 = 1$. Equating magnitudes at the two endpoints to minimize the worst-case oscillatory factor gives:
   $$1 - \omega = -(1 - 2\omega) \implies 3\omega = 2 \implies \omega^* = \frac{2}{3}, \qquad \max_{k \ge (n+1)/2} |\mu_k(\tfrac{2}{3})| = 1 - \frac{2}{3} = \frac{1}{3}. \quad \blacksquare$$

---

### Theorem 3 (Xu–Zikatanov Exact Two-Grid Energy-Norm Convergence Identity)
**Statement** (Falgout–Vassilevski 2004; Xu–Zikatanov 2002 / *Acta Numerica* 2017): Let $A \in \mathbb{R}^{N \times N}$ be SPD with splitting $A = D + L + L^T$, let $R_{\text{gs}} = (D + L)^{-1}$ be the forward Gauss–Seidel smoother, let $M_{\text{sym}} = (D + L)D^{-1}(D + L^T)$ be the symmetrized Gauss–Seidel matrix ($M_{\text{sym}}^{-1} = R_{\text{gs}} + R_{\text{gs}}^T - R_{\text{gs}}^T A R_{\text{gs}}$), and let $\Pi_P = P (P^T A P)^{-1} P^T A$ be the $A$-orthogonal Galerkin coarse projector. Then the two-grid error propagation operator $E_{\text{TG}} = (I - \Pi_P)(I - R_{\text{gs}} A)$ (and the symmetric two-grid V-cycle operator $E_{\text{sym}} = (I - R_{\text{gs}}^T A)(I - \Pi_P)(I - R_{\text{gs}} A)$) satisfies the **exact equality**:
$$\|E_{\text{TG}}\|_A^2 = \|E_{\text{sym}}\|_A = 1 - \frac{1}{K_{\text{XZ}}}, \qquad \text{where} \quad K_{\text{XZ}} = \sup_{v \in \mathbb{R}^N \setminus \{0\}} \frac{\min_{w_c \in \mathbb{R}^{N_c}} \|v - P w_c\|_{M_{\text{sym}}}^2}{\|v\|_A^2} \ge 1.$$

**Step-by-Step Proof**:
1. *Adjoint of $(I - R_{\text{gs}} A)$ in the $A$-inner product*: For any matrix $X$, its $A$-adjoint is $X^{*_A} = A^{-1} X^T A$. Thus $(I - R_{\text{gs}} A)^{*_A} = I - R_{\text{gs}}^T A$, and their product is:
   $$(I - R_{\text{gs}} A)(I - R_{\text{gs}} A)^{*_A} = (I - R_{\text{gs}} A)(I - R_{\text{gs}}^T A) = I - (R_{\text{gs}} + R_{\text{gs}}^T - R_{\text{gs}} A R_{\text{gs}}^T) A = I - \tilde{R}_{\text{sym}} A,$$
   while reversing the order gives $(I - R_{\text{gs}}^T A)(I - R_{\text{gs}} A) = I - R_{\text{sym}} A$ where $R_{\text{sym}} = R_{\text{gs}} + R_{\text{gs}}^T - R_{\text{gs}}^T A R_{\text{gs}}$.
2. *Evaluating $R_{\text{sym}}^{-1} = M_{\text{sym}}$*: Factor $(D + L^T)^{-1}$ on the left and $(D + L)^{-1}$ on the right:
   $$R_{\text{sym}} = (D + L^T)^{-1}\big[(D + L^T) + (D + L) - A\big] \, (D + L)^{-1} = (D + L^T)^{-1} D (D + L)^{-1} = M_{\text{sym}}^{-1}.$$
   Moreover, since $M_{\text{sym}} - A = L D^{-1} L^T \succeq 0$, we have $M_{\text{sym}} \succeq A$, which ensures $0 \preceq I - M_{\text{sym}}^{-1} A \prec I$.
3. *Reducing $\|E_{\text{TG}}\|_A^2$ via complementary $A$-orthogonal projectors*: Since $I - \Pi_P$ is an $A$-orthogonal projector, $\|E_{\text{TG}}\|_A^2 = \|E_{\text{TG}} E_{\text{TG}}^{*_A}\|_A = \|(I - \Pi_P)(I - R_{\text{gs}} A)(I - R_{\text{gs}}^T A)(I - \Pi_P)\|_A$ (by $\|Y^{*_A} Y\|_A = \|Y Y^{*_A}\|_A$ applied to $Y = (I - \Pi_P)(I - R_{\text{gs}} A)$, or equivalently for $E_{\text{sym}} = (I - R_{\text{gs}} A)^{*_A}(I - \Pi_P)(I - R_{\text{gs}} A) = Y^{*_A} Y$). Note that on $\operatorname{range}(I - \Pi_P)$, for any $v \in \mathbb{R}^N$, the $M_{\text{sym}}$-orthogonal projection onto $\operatorname{range}(P)$ minimizes $\|v - P w_c\|_{M_{\text{sym}}}^2$, giving the Schur complement operator
   $$Q_{\text{XZ}} = M_{\text{sym}} - M_{\text{sym}} P (P^T M_{\text{sym}} P)^{-1} P^T M_{\text{sym}}, \qquad \min_{w_c} \|v - P w_c\|_{M_{\text{sym}}}^2 = v^T Q_{\text{XZ}} v.$$
4. *Generalized Rayleigh quotient duality*: Because $\operatorname{ker}(Q_{\text{XZ}}) = \operatorname{range}(P) = \operatorname{ker}(I - \Pi_P)$, on $\operatorname{range}(A(I - \Pi_P))$ the pseudo-inverse of $Q_{\text{XZ}}$ equals $(I - \Pi_P) M_{\text{sym}}^{-1} (I - \Pi_P^T)$. Therefore the minimum nonzero eigenvalue of $(I - \Pi_P) M_{\text{sym}}^{-1} A (I - \Pi_P)$ is the reciprocal of the maximum generalized Rayleigh quotient $\sup_{v \neq 0} \frac{v^T Q_{\text{XZ}} v}{v^T A v} = K_{\text{XZ}}$, yielding:
   $$\|E_{\text{TG}}\|_A^2 = 1 - \lambda_{\min,\perp}\big((I - \Pi_P) M_{\text{sym}}^{-1} A (I - \Pi_P)\big) = 1 - \frac{1}{K_{\text{XZ}}}. \quad \blacksquare$$

---

### Theorem 4 (Conjugate Gradient Chebyshev Min-Max Energy Error Bound)
**Statement**: Let $A \in \mathbb{R}^{N \times N}$ be SPD with condition number $\kappa = \lambda_{\max}(A)/\lambda_{\min}(A) \ge 1$. Starting from initial guess $x_0$ with initial error $e_0 = x^* - x_0$, the $k$-th iterate $x_k$ of Conjugate Gradient ($e_k = x^* - x_k$) satisfies:
$$\|e_k\|_A = \min_{\substack{p_k \in \mathbb{P}_k \\ p_k(0) = 1}} \|p_k(A) e_0\|_A \le \frac{1}{T_k\!\left(\frac{\kappa + 1}{\kappa - 1}\right)} \|e_0\|_A \le 2 \left(\frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1}\right)^k \|e_0\|_A.$$
For Preconditioned Conjugate Gradient (PCG) with SPD preconditioner $M^{-1}$, the same bound holds with $\kappa$ replaced by $\kappa(M^{-1} A) = \lambda_{\max}(M^{-1}A)/\lambda_{\min}(M^{-1}A)$.

**Step-by-Step Proof**:
1. *Krylov polynomial representation*: Every vector $x \in x_0 + \mathcal{K}_k(A, r_0)$ has the form $x = x_0 + q_{k-1}(A) r_0 = x_0 + q_{k-1}(A) A e_0$ for some polynomial $q_{k-1}$ of degree $\le k-1$. Hence $e_k = x^* - x_k = \big(I - A q_{k-1}(A)\big) e_0 = p_k(A) e_0$ where $p_k \in \mathbb{P}_k$ satisfies $p_k(0) = 1$. Since CG minimizes $\|x^* - x\|_A$ over $x_0 + \mathcal{K}_k(A, r_0)$:
   $$\|e_k\|_A \le \min_{\substack{p_k \in \mathbb{P}_k \\ p_k(0) = 1}} \max_{\lambda \in [\lambda_{\min}, \lambda_{\max}]} |p_k(\lambda)| \cdot \|e_0\|_A.$$
2. *Shifted Chebyshev polynomial construction*: Map $[\lambda_{\min}, \lambda_{\max}]$ affinely onto $[-1, 1]$ via $\psi(\lambda) = \frac{\lambda_{\max} + \lambda_{\min} - 2\lambda}{\lambda_{\max} - \lambda_{\min}}$, andnote $\psi(0) = \frac{\lambda_{\max} + \lambda_{\min}}{\lambda_{\max} - \lambda_{\min}} = \frac{\kappa + 1}{\kappa - 1} = \gamma > 1$. Define the normalized degree-$k$ polynomial $p_k^*(\lambda) = \frac{T_k(\psi(\lambda))}{T_k(\gamma)}$. Since $|T_k(t)| \le 1$ on $[-1, 1]$, we have $\max_{\lambda \in [\lambda_{\min}, \lambda_{\max}]} |p_k^*(\lambda)| = \frac{1}{T_k(\gamma)}$.
3. *Hyperbolic evaluation of $T_k(\gamma)$*: For $\gamma = \frac{\kappa + 1}{\kappa - 1} > 1$, write $T_k(\gamma) = \frac{1}{2}(\xi^k + \xi^{-k})$ where $\xi = \gamma + \sqrt{\gamma^2 - 1}$. Algebraic simplification gives:
   $$\xi = \frac{\kappa + 1 + \sqrt{(\kappa+1)^2 - (\kappa-1)^2}}{\kappa - 1} = \frac{\kappa + 1 + 2\sqrt{\kappa}}{\kappa - 1} = \frac{(\sqrt{\kappa} + 1)^2}{(\sqrt{\kappa} - 1)(\sqrt{\kappa} + 1)} = \frac{\sqrt{\kappa} + 1}{\sqrt{\kappa} - 1}.$$
   Therefore $T_k(\gamma) = \frac{1}{2}\left[\left(\frac{\sqrt{\kappa}+1}{\sqrt{\kappa}-1}\right)^k + \left(\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}\right)^k\right] \ge \frac{1}{2}\left(\frac{\sqrt{\kappa}+1}{\sqrt{\kappa}-1}\right)^k$, whose reciprocal yields $2\left(\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}\right)^k$. $\blacksquare$

---

## Stage H — Complexity Derivations (Asymptotic & Non-Asymptotic)

### 1. Multigrid Work Recurrence Across Grid Hierarchy
Suppose level $\ell = 0, 1, \dots, L$ has $N_\ell = N_0 / \sigma^\ell$ unknowns (where coarsening ratio $\sigma = 2^d = 4$ in 2D and $8$ in 3D) and performs $\gamma$ recursive coarse-grid calls per level ($\gamma = 1$ for V-cycle, $\gamma = 2$ for W-cycle) with $c \cdot N_\ell$ smoothing/transfer work at level $\ell$:
$$W(N_0) = c N_0 + \gamma W(N_0 / \sigma) = c N_0 \sum_{\ell=0}^L \left(\frac{\gamma}{\sigma}\right)^\ell \le \frac{c}{1 - \gamma/\sigma} N_0 \quad \text{whenever } \gamma < \sigma.$$
- In **2D ($\sigma = 4$)**: A V-cycle ($\gamma = 1$) does $\le \frac{4}{3} c N_0$ total work ($33\%$ coarse overhead); a W-cycle ($\gamma = 2$) does $\le 2 c N_0$ work.
- In **1D ($\sigma = 2$)**: A V-cycle ($\gamma = 1$) does $\le 2 c N_0$ work, whereas a W-cycle ($\gamma = 2 = \sigma$) costs $\Theta(N_0 \log N_0)$!

### 2. Master Complexity Comparison Table ($d$-Dimensional Domain, $N = n^d$ Unknowns / Particles)

| Algorithm | Problem Solved | Time Complexity (to tolerance $\varepsilon$) | Space Complexity | Mesh/Scale Dependence |
| :--- | :--- | :--- | :--- | :--- |
| **Direct Pairwise $N$-Body** | $N$-body Laplace/Coulomb | $\Theta(N^2)$ | $\Theta(N)$ | Quadratic wall at $N \ge 10^5$ |
| **Barnes–Hut Tree** | $N$-body ($\text{MAC } \theta$) | $O(N \log N)$ (fixed $\theta$) | $O(N)$ | Fixed $\theta$ gives fixed approx error |
| **Greengard–Rokhlin FMM** | $N$-body to tolerance $\varepsilon$ | $O\big(N \log^d(1/\varepsilon)\big)$ | $O\big(N \log^d(1/\varepsilon)\big)$ | True $O(N)$ in particle count |
| **Dense Gaussian Elimination** | $A u = f$ ($N \times N$) | $\Theta(N^3)$ | $\Theta(N^2)$ | Ignores sparsity |
| **Jacobi / Gauss–Seidel** | 2D/3D Poisson $A u = f$ | $\Theta\big(N^{1 + 2/d} \ln(1/\varepsilon)\big)$ | $\Theta(N)$ | $\Theta(h^{-2})$ iterations |
| **Unpreconditioned CG** | SPD $A u = f$ | $\Theta\big(N^{1 + 1/d} \ln(1/\varepsilon)\big)$ | $\Theta(N)$ | $\Theta(h^{-1}) = \Theta(\sqrt{\kappa})$ iterations |
| **GMG / AMG V-Cycle (or AMG-PCG)** | SPD Elliptic PDE $A u = f$ | $\Theta\big(N \ln(1/\varepsilon)\big)$ | $\Theta(N)$ | **$O(1)$ iterations ($\kappa(M^{-1}A) = O(1)$)** |
| **Full Multigrid (FMG)** | Discretization-accuracy $O(h^2)$ | $\Theta(N)$ (single nested pass) | $\Theta(N)$ | Zero outer log factor |
| **Spielman–Teng SDD Solver** | General Graph SDD $L x = b$ | $\tilde{O}\big(m \ln(1/\varepsilon)\big)$ | $O(m)$ | Nearly-linear on arbitrary graphs |

---

## Stage I — Counterexamples, Tightness & Structural Failure Cases

1. **Undamped Jacobi Instability on Highest Frequency ($\omega = 1$)**: Setting $\omega = 1$ in 1D Jacobi gives mode-$n$ multiplier $\mu_n(1) = 1 - 2\sin^2(\frac{n\pi h}{2}) \to -1$. Undamped Jacobi **diverges/stalls** as a smoother inside multigrid because it flips the sign of the sawtooth grid mode $(-1)^j$ without damping its amplitude! Damping $\omega = 2/3$ (1D) or $\omega = 4/5$ (2D) or switching to Red–Black Gauss–Seidel is essential.
2. **Anisotropic PDE Failure of Isotropic Coarsening**: Consider $-\varepsilon_{\text{anis}} u_{xx} - u_{yy} = f$ with $\varepsilon_{\text{anis}} = 10^{-4}$ on a uniform square mesh. Pointwise smoothers only smooth in the strongly coupled $y$-direction, leaving high-frequency oscillatory errors in the weakly coupled $x$-direction untouched. Standard geometric full-coarsening ($2h \times 2h$) fails to represent those $x$-oscillations, causing GMG convergence factor $\rho \to 1$. Remediating this requires either **line-relaxation smoothers** or **Ruge–Stüben AMG semi-coarsening** (where $S_i$ automatically detects strong $y$-edges and coarsens only along $y$).
3. **Barnes–Hut Net-Zero Dipole Center-of-Mass Pathology**: If a quadtree box contains two equal and opposite charges $q_1 = +1$ at $x = +0.2$ and $q_2 = -1$ at $x = -0.2$, the net monopole charge is $Q_{\text{box}} = q_1 + q_2 = 0$ and the naive charge-weighted center of mass $\frac{\sum q_j \mathbf{x}_j}{\sum q_j}$ divides by zero (or escapes outside the box when $Q_{\text{box}} \approx 0$)! `BarnesHutQuadtree2D` in [`scicomp_and_pde_solvers.py`](./scicomp_and_pde_solvers.py) guards against this by using $|q_j|$-weighted convex centers when signs agree and geometric box center otherwise, while FMM resolves dipoles exactly via $a_1 \neq 0$.
4. **High-Wavenumber Indefinite Helmholtz Breakdown (`Dossier 18B`)**: For the wave equation $-\Delta u - k^2 u = f$ at large wavenumber $k$, the matrix $A = L - k^2 I$ has eigenvalues of both positive and negative signs near zero. Coarse grids cannot resolve wavelengths $\lambda = 2\pi / k$ once $k H \gtrsim 1$ (Nyquist limit), and standard Galerkin $P^T A P$ shifts eigenvalues across zero, turning coarse-grid corrections into **amplifiers** rather than contractions.

---

## Stage J — Companion Pure Python Implementation Walkthrough

The self-contained standard-library module [`scicomp_and_pde_solvers.py`](./scicomp_and_pde_solvers.py) implements every algorithm from this branch with zero external dependencies:

- **Section 1 — Hierarchical $N$-Body (`Particle2D`, `direct_nbody_2d`, `BarnesHutQuadtree2D`, `FastMultipole2D`)**:
  - `direct_nbody_2d(particles, softening)` computes exact $\Theta(N^2)$ 2D logarithmic potentials and forces.
  - `BarnesHutQuadtree2D(particles).evaluate(theta, softening)` builds an adaptive spatial quadtree with coincident-point safeguards and evaluates forces under MAC $w/R < \theta$, achieving relative $L_2$ error $0.0154$ at $\theta = 0.7$ and $0.00056$ at $\theta = 0.2$.
  - `FastMultipole2D(particles, order=p, depth=L).evaluate()` executes complex-arithmetic `P2M`, `M2M`, 27-box `M2L`, `L2L`, Horner `L2P`, and 9-box `P2P`, demonstrating exponential error decay: $2.18 \times 10^{-4}$ ($p=4$), $3.29 \times 10^{-8}$ ($p=12$), and $6.05 \times 10^{-12}$ ($p=20$).
- **Section 2 — Sparse Matrix & Laplacian Builders (`SparseMatrix`, `solve_dense_linear`, `poisson_1d_matrix`, `dirichlet_laplacian_2d`, `random_sdd_laplacian`)**:
  - Pure-Python CSR-like dictionary sparse matrix supporting `.matvec()`, `.residual()`, `.energy_norm()`, `.transpose()`, and `.matmul()` (for Galerkin $P^T A P$).
- **Section 3 — Matrix-Free Geometric Multigrid (`geometric_multigrid_vcycle_1d`, `geometric_multigrid_vcycle_2d`, `solve_poisson_2d_gmg`)**:
  - Implements 1D damped-Jacobi ($\omega = 2/3$) and 2D Red–Black Gauss–Seidel V-cycles with full-weighting restriction and bilinear prolongation, converging to $10^{-10}$ in $\le 11$ V-cycles across $7\times 7$, $15\times 15$, and $31\times 31$ grids.
- **Section 4 — Ruge–Stüben AMG & Xu–Zikatanov Verifier (`ruge_stuben_strength`, `ruge_stuben_cf_splitting`, `ruge_stuben_interpolation`, `AlgebraicMultigrid`, `verify_xz_two_grid_identity`)**:
  - Two-pass greedy C/F splitting (maximizing $\lambda_i = |S_i^T \cap U|$ plus Pass-2 common-$C$ promotion), direct interpolation $P$, Galerkin hierarchy $A_{\ell+1} = P_\ell^T A_\ell P_\ell$, and exact numerical verification that $\|E_{\text{TG}}\|_A^2 = 0.198160 = 1 - 1/K_{\text{XZ}}$ ($K_{\text{XZ}} = 1.247$).
- **Section 5 — Krylov Solvers (`conjugate_gradient`, `preconditioned_conjugate_gradient`, `make_jacobi_preconditioner`, `make_ssor_preconditioner`, `make_gmg_2d_preconditioner`, `make_amg_preconditioner`)**:
  - On $15 \times 15$ 2D Poisson ($N = 225$), unpreconditioned CG takes $50$ iterations to reach $10^{-9}$, SSOR-PCG takes $22$, AMG-PCG takes **$8$ iterations**, and GMG-PCG takes **$6$ iterations**.

---

## Stage K — Industrial & Scientific Grounding

- **Documented Production & National-Lab Systems**:
  - *Exascale Algebraic Multigrid (`hypre` / `BoomerAMG` at LLNL, `PETSc` / `GAMG` at ANL, `Trilinos` / `MueLu` at Sandia)*: Ruge–Stüben and smoothed-aggregation AMG preconditioning inside PCG/GMRES powers nuclear fusion MHD solvers, reservoir simulation, and structural mechanics across $10^9+$ unknowns.
  - *Astrophysical & Molecular Dynamics $N$-Body Engines (`GADGET-4`, `GROMACS`, `ExaFMM`, `FMMLIB`)*: Barnes–Hut tree-PM hybrids simulate cosmological dark-matter structure formation ($10^{11}$ particles), while FMM accelerates boundary-element acoustics, radar cross-section scattering, and biomolecular electrostatics.
  - *CFD & Semiconductor TCAD (`OpenFOAM`, `ANSYS Fluent`, `Synopsys Sentaurus`)*: Pressure-Poisson projection in incompressible Navier–Stokes (` Chorin / PISO`) spends $70\text{--}85\%$ of runtime inside AMG-preconditioned Krylov solvers.
- **Relevant Engineering Roles & Required Skills**: HPC Scientific Computing Engineer, Computational Physics Architect, Numerical Solver Developer; core skills include sparse matrix graph coarsening, Krylov subspace preconditioning, cache-friendly stencil blocking, and MPI halo/octree partitioning.
- **Reproducible Portfolio Project**: Build an adaptive 2D/3D Poisson + Variable-Coefficient Diffusion solver comparing unpreconditioned CG, SSOR-PCG, and Ruge–Stüben AMG-PCG across $10^4\times$ jumping conductivity coefficients, plotting energy-norm contraction against the theoretical XZ bound.

---

## Stage L — Cross-Multiverse Connections & Interdisciplinary Boundaries (R3(F))

1. **Why It Belongs**: Diverges from Divide-and-Conquer (`01.01`) and Electrical Flows (`02.05`) when dense $\Theta(N^2)$ continuous-kernel $N$-body couplings and ill-conditioned $\kappa = \Theta(h^{-2})$ discrete elliptic PDE linear systems demand hierarchical multiscale compression (`Barnes–Hut`/`FMM`) and multilevel subspace projection (`GMG`/`AMG`/`PCG`) to achieve optimal $O(N)$ or $\tilde{O}(m)$ complexity.
2. **What Is Genuinely Algorithmic**: Spatial quadtree/octree MAC pruning ($w/R < \theta$), Greengard–Rokhlin complex/spherical `P2M/M2M/M2L/L2L/L2P` analytic truncation ($O(\eta^{p+1})$) on 27/189-box interaction lists, 1D/2D Poisson spectral conditioning and minimax $\omega^* = 2/3$ damped-Jacobi smoothing, Ruge–Stüben two-pass $C/F$ coarsening and Galerkin $P^T A P$, exact Xu–Zikatanov identity $\|E_{\text{TG}}\|_A^2 = 1 - 1/K_{\text{XZ}}$, Chebyshev min-max Conjugate Gradient bounds, and Gremban double-cover SDD-to-SDDM reductions.
3. **Required Mathematical Foundations**: Divide-and-Conquer recurrences (`01.01`), sparse graphs and matrix norms (`00.1`, `00.3`), orthogonal projections and Chebyshev polynomials (`00.1`), and SDD graph Laplacians / electrical flows (`02.05`).
4. **Topics Belonging to a Separate Discipline**: Continuum constitutive PDE physics (Navier–Stokes turbulence modeling, magnetohydrodynamics, Maxwell boundary geometry), finite-element CAD meshing software, and GPU/MPI vendor kernel instruction tuning belong to Applied Physics, Computational Mechanics, and HPC Systems Engineering rather than TDA.
5. **Cross-Branch Knowledge Transfer**:
   - *Core & Advanced TDA*: Quadtree recursion and two-level frequency splitting generalize [`01-core-tda/divide-and-conquer`](../../../01-core-tda/divide-and-conquer/README.md); nearly-linear SDD Laplacian preconditioners serve as the inner linear solver of interior-point flows in [`02-advanced-tda/dynamic-and-nearly-linear-flows`](../../../02-advanced-tda/dynamic-and-nearly-linear-flows/README.md).
   - *Stage 03 Sister Branches*: Branch 15 ([`15-randomized-numerical-linear-algebra`](../15-randomized-numerical-linear-algebra/README.md)) shares SDD spectral sparsifiers (`15.3`) and low-rank off-diagonal HODLR/$\mathcal{H}$-matrix compression; Branch 05 ([`05-continuous-optimization-and-manifolds`](../05-continuous-optimization-and-manifolds/README.md)) invokes Newton–Krylov PCG; Branch 09 ([`09-computational-geometry-and-tda`](../09-computational-geometry-and-tda/README.md)) shares spatial quadtrees and WSPD; Branch 24 ([`24-parallel-and-cache-oblivious-algorithms`](../24-parallel-and-cache-oblivious-algorithms/README.md)) supplies parallel Z-order octree scans and cache-oblivious stencil layouts.
6. **What a Student Should Learn**: Derive 2D complex multipole expansions and truncation bounds, prove $\kappa(A_h) = \Theta(h^{-2})$ and $\omega^* = 2/3$ smoothing optimality, prove the exact XZ two-grid energy identity and CG Chebyshev rate, diagnose anisotropic and indefinite Helmholtz failures, and verify all solvers in [`scicomp_and_pde_solvers.py`](./scicomp_and_pde_solvers.py).

---

## Stages M & N — Level 5 Doctoral Preparation & Level 6 Frontier Challenges

- **Level 5 Doctoral Seminar Track** (see [`phd-pathways/README.md`](../../../04-research-frontier/phd-pathways/README.md)):
  1. Prove the complete **Xu–Zikatanov (2002/2017) Multilevel Identity** $\|I - B^{-1}A\|_A^2 = 1 - \frac{1}{1 + c_0}$ across $J$ arbitrary subspaces $V = \sum_{i=1}^J V_i$ via Hilbert-space alternating projections.
  2. Derive the **Kernel-Independent Fast Multipole Method (KIFMM)** of Ying, Biros, and Zorin (2004), replacing analytic Laurent expansions with equivalent-density boundary check surfaces and SVD/RandNLA compression.
  3. Replicate the **Koutis–Miller–Peng (FOCS 2010 / 2011)** $O(m \log n \log(1/\varepsilon))$ SDD Laplacian solver using spine-heavy low-stretch trees and recursive Chebyshev preconditioning.
- **Level 6 Frontier Open Questions — Dossier 18B** (see [`level-6-frontier-dossiers.md`](../../../04-research-frontier/open-problems/level-6-frontier-dossiers.md)):
  - **Scalable $O(N)$ Grid-Independent Algebraic Preconditioning for High-Wavenumber Indefinite Wave PDEs**:
    - *What is Proven*: For SPD elliptic PDEs ($-\nabla \cdot (\kappa(x)\nabla u) = f$), the XZ identity guarantees mesh-independent $O(1)$ AMG condition numbers. For the high-frequency Helmholtz equation $(-\Delta - k^2) u = f$, shifted-Laplacian preconditioners $-\Delta - (k^2 + i \beta k^2)$ achieve convergence only when $\beta = \Omega(1)$, which leaves $O(k)$ outer GMRES iterations; sweeping/domain-decomposition methods (Engquist–Ying 2011) require geometric layer ordering and suffer in 3D heterogeneous media with trapped rays.
    - *What Remains Open*: Does there exist a purely algebraic, sparse $O(N)$-work multilevel solver or preconditioner for 3D high-wavenumber indefinite Helmholtz and curl-curl Maxwell equations whose iteration count and setup complexity remain $O(1)$ (or $\operatorname{polylog}(k)$) as wavenumber $k \to \infty$ ($k h = \text{const}$) without geometric ray tracing or dense $O(N^{4/3})$ frontal factorizations?

---

## Stage O — Authoritative Verified Bibliography

1. **Hestenes, M. R., & Stiefel, E. (1952)**. *Methods of Conjugate Gradients for Solving Linear Systems*. Journal of Research of the National Bureau of Standards, 49(6):409–436. DOI: `10.6028/jres.049.044`.
2. **Brandt, A. (1977)**. *Multi-Level Adaptive Solutions to Boundary-Value Problems*. Mathematics of Computation, 31(138):333–390. DOI: `10.1090/S0025-5718-1977-0431719-X`.
3. **Barnes, J., & Hut, P. (1986)**. *A Hierarchical $O(N \log N)$ Force-Calculation Algorithm*. Nature, 324(6096):446–449. DOI: `10.1038/324446a0`.
4. **Greengard, L., & Rokhlin, V. (1987)**. *A Fast Algorithm for Particle Simulations*. Journal of Computational Physics, 73(2):325–348. DOI: `10.1016/0021-9991(87)90140-9`.
5. **Ruge, J. W., & Stüben, K. (1987)**. *Algebraic Multigrid*. In S. F. McCormick (Ed.), *Multigrid Methods* (Frontiers in Applied Mathematics, Vol. 3, pp. 73–130). SIAM. DOI: `10.1137/1.9781611971057.ch4`.
6. **Spielman, D. A., & Teng, S.-H. (2014 / STOC 2004)**. *Nearly-Linear Time Algorithms for Preconditioning and Solving Symmetric, Diagonally Dominant Linear Systems*. SIAM Journal on Matrix Analysis and Applications, 35(3):835–885. DOI: `10.1137/090771430`.
7. **Xu, J., & Zikatanov, L. (2017)**. *Algebraic Multigrid Methods*. Acta Numerica, 26:591–721. DOI: `10.1017/S0962492917000083`.

---

## Stage P — Mastery Verification Checklist

- [ ] Can derive the 2D complex multipole expansion (`P2M`) and the three translation operators (`M2M`, `M2L`, `L2L`) and prove the $O(\eta^{p+1})$ truncation bound (Theorem 1).
- [ ] Can explain why Barnes–Hut costs $O(N \log N)$ whereas Greengard–Rokhlin FMM achieves $O(N \log^d(1/\varepsilon))$ via `M2L` on constant-size interaction lists ($27$ boxes in 2D, $189$ in 3D) plus `L2L` downward propagation.
- [ ] Can prove that the 1D Poisson matrix has condition number $\kappa(A_h) = \Theta(h^{-2})$ and prove that $\omega^* = 2/3$ is the minimax-optimal damped-Jacobi smoother parameter for oscillatory modes (Theorem 2).
- [ ] Can construct a Ruge–Stüben AMG hierarchy ($S_i$, two-pass $C/F$ splitting, direct interpolation $P$, Galerkin $A_c = P^T A P$) and verify the exact Xu–Zikatanov two-grid energy identity $\|E_{\text{TG}}\|_A^2 = 1 - 1/K_{\text{XZ}}$ (Theorem 3).
- [ ] Can prove the Chebyshev min-max energy-norm bound $2\big(\frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}\big)^k$ for Conjugate Gradient (Theorem 4) and explain why AMG preconditioning reduces iteration count from $\Theta(h^{-1})$ to $O(1)$.
- [ ] Completed all 15 graded exercises in [`problems.md`](./exercises/problems.md) and verified [`scicomp_and_pde_solvers.py`](./scicomp_and_pde_solvers.py).
