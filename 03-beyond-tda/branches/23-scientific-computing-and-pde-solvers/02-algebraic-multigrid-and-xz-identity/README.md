# Sub-Branch 23.2 — Geometric & Algebraic Multigrid (AMG) and the Xu–Zikatanov (XZ) Identity

> **Parent Treatise**: [Branch 23 Hub (`23-scientific-computing-and-pde-solvers`)](../README.md)  
> **Companion Module**: [`scicomp_and_pde_solvers.py`](../scicomp_and_pde_solvers.py) (`geometric_multigrid_vcycle_1d`, `geometric_multigrid_vcycle_2d`, `solve_poisson_2d_gmg`, `ruge_stuben_strength`, `ruge_stuben_cf_splitting`, `ruge_stuben_interpolation`, `AlgebraicMultigrid`, `verify_xz_two_grid_identity`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) ([Problems 5, 6, 8, 10, 13, 14](../exercises/problems.md#problem-5)) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition (Stages A–B)

Why do classical relaxation iterations (Jacobi, Gauss–Seidel, SOR) converge so painfully slowly on discretized elliptic PDEs like $-\Delta u = f$? Because a local stencil update at grid node $i$ only averages immediate neighbors $i \pm 1$. When the error $e = u^* - u$ oscillates rapidly from node to node (high spatial frequency, wavelength $\sim 2h$), averaging neighbors cancels opposite signs immediately and wipes out the error in $2\text{--}3$ sweeps. However, when the error is a smooth, long-wavelength arch spanning the entire domain (low spatial frequency, wavelength $\sim 1$), every node's neighbors have almost the same value as the node itself—so local relaxation barely changes the error ($\mu_1 = 1 - O(h^2)$), requiring $\Theta(h^{-2})$ sweeps for boundary information to diffuse across $n = 1/h$ grid points!

**Multigrid (Brandt 1977; Ruge & Stüben 1987; Xu & Zikatanov 2017)** turns this weakness into an $O(N)$ triumph via two complementary principles:

1. **Smoothing + Coarse-Grid Aliasing (Geometric Multigrid)**: Apply $1\text{--}2$ sweeps of damped Jacobi or Gauss–Seidel to kill the oscillatory half of the spectrum. The remaining smooth error $e$ satisfies the residual equation $A e = r = b - A u$ and can be accurately restricted onto a coarse grid of spacing $2h$. On the $2h$ grid, the smooth wave has **twice the relative frequency** (it looks more oscillatory!) and only $1/2^d$ as many unknowns. Recurse down to a trivial $O(1)$-node grid!
2. **Graph-Driven Coarsening (Algebraic Multigrid, AMG)**: When solving PDEs on unstructured meshes, heterogeneous media ($-\nabla \cdot (\kappa(x)\nabla u) = f$), or general networks where no geometric grid hierarchy exists, **Ruge–Stüben AMG** defines "smooth error" algebraically as any error vector that a point smoother fails to reduce ($A e \approx 0$ locally). AMG inspects the off-diagonal magnitudes of $A$ to identify **strong connections** $S_i$, partitions vertices into Coarse ($C$) and Fine ($F$) points via a two-pass greedy maximal independent set algorithm, constructs an algebraic prolongation matrix $P$, and forms the coarse operator algebraically via the **Galerkin triple product** $A_c = P^T A P$.

---

## 2. Formal Problem Definition, Symbol Table & Worked Trace (Stages C–E)

| Symbol | Formal Definition |
| :--- | :--- |
| $A \in \mathbb{R}^{N \times N}$, $A \succ 0$ | Fine-level SPD stiffness matrix; split as $A = D + L + L^T$ (diagonal $D$, strictly lower $L$). |
| $S_i \subseteq \{1, \dots, N\} \setminus \{i\}$ | Ruge–Stüben strong-dependence set of row $i$: $j \in S_i \iff -A_{ij} \ge \theta_{\text{AMG}} \max_{k \neq i} (-A_{ik})$. |
| $S_i^T = \{j : i \in S_j\}$ | Strong-influence transpose set (variables $j$ that strongly depend on $i$). |
| $V = C \sqcup F$ | Partition of fine variables into Coarse grid points $C$ ($\lvert C \rvert = N_c$) and Fine points $F$. |
| $C_i = S_i \cap C$, $D_i^s = S_i \cap F$, $D_i^w$ | For $i \in F$: strong coarse neighbors $C_i$, strong fine neighbors $D_i^s$, weak neighbors $D_i^w = N_i \setminus S_i$. |
| $P \in \mathbb{R}^{N \times N_c}$, $R = P^T$ | Prolongation operator mapping coarse vectors to fine space; variational restriction $R = P^T$. |
| $A_c = P^T A P \in \mathbb{R}^{N_c \times N_c}$ | Galerkin coarse-grid operator (automatically SPD whenever $A \succ 0$ and $\operatorname{rank}(P) = N_c$). |
| $\Pi_P = P A_c^{-1} P^T A$ | $A$-orthogonal projector onto coarse subspace $\operatorname{range}(P)$. |
| $M_{\text{sym}} = (D + L) D^{-1} (D + L^T)$ | Symmetrized Gauss–Seidel preconditioner matrix governing the two-grid XZ constant $K_{\text{XZ}}$. |

### Worked Numerical & Symbolic Walkthrough: Ruge–Stüben AMG & XZ Identity on $n = 5$
Consider the 1D Dirichlet Poisson matrix $A = \operatorname{tridiag}(-1, 2, -1) \in \mathbb{R}^{5 \times 5}$ on vertices $\{0, 1, 2, 3, 4\}$ with $\theta_{\text{AMG}} = 0.25$:
1. **Strength of Connection ($S_i$ and $S_i^T$)**: Every off-diagonal is $-1$, so $\max_{k \neq i}(-A_{ik}) = 1 \ge 0.25$. Thus $S_i$ is simply the graph adjacency list: $S_0 = \{1\}$, $S_1 = \{0, 2\}$, $S_2 = \{1, 3\}$, $S_3 = \{2, 4\}$, $S_4 = \{3\}$, with initial influence weights $\lambda = (|S_i^T|)_{i=0}^4 = (1, 2, 2, 2, 1)$.
2. **Pass 1 Greedy C/F Splitting**:
   - Pick earliest maximum-$\lambda$ undecided node: node $1$ ($\lambda_1 = 2$) $\implies 1 \in C$. Its undecided strong dependents $S_1^T = \{0, 2\}$ become Fine ($0, 2 \in F$), which increments $\lambda_3$ (neighbor of new $F$-node $2$) from $2$ to $3$.
   - Next maximum-$\lambda$ undecided node: node $3$ ($\lambda_3 = 3$) $\implies 3 \in C$. Its undecided dependent $4 \in S_3^T$ becomes Fine ($4 \in F$).
   - Result: $C = \{1, 3\}$ ($N_c = 2$) and $F = \{0, 2, 4\}$ ($|F| = 3$). Every $F$-node has no $F$–$F$ edges ($D_i^s = \emptyset$), so Pass 2 promotes zero extra nodes.
3. **Prolongation $P \in \mathbb{R}^{5 \times 2}$ and Galerkin Coarse Operator $A_c = P^T A P$**:
   - For $i = 2 \in F$: $C_2 = \{1, 3\}$, $A_{22} = 2$, $A_{21} = A_{23} = -1 \implies w_{2,1} = -\frac{-1}{2} = \frac{1}{2}$ and $w_{2,3} = \frac{1}{2}$.
   - For boundary fine nodes $i = 0$ ($C_0 = \{1\}$) and $i = 4$ ($C_4 = \{3\}$): $w_{0,1} = -\frac{-1}{2} = \frac{1}{2}$ and $w_{4,3} = \frac{1}{2}$.
   $$P = \begin{pmatrix} 1/2 & 0 \\ 1 & 0 \\ 1/2 & 1/2 \\ 0 & 1 \\ 0 & 1/2 \end{pmatrix} \implies A_c = P^T A P = \begin{pmatrix} 1 & -1/2 \\ -1/2 & 1 \end{pmatrix} = \frac{1}{2} \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix},$$
   recovering the exact half-scaled coarse 1D Poisson stencil on $N_c = 2$ nodes!

---

## 3. Algorithm Construction, Theorems & Proofs (Stages F–J)

### Ruge–Stüben Two-Pass C/F Splitting & Symmetric V-Cycle Pseudocode
```
Algorithm RugeStuben_AMG_Setup(A, theta=0.25):
  Invariant: At every level l, A_l is SPD, rank(P_l) = N_{l+1} < N_l, and A_{l+1} = P_l^T A_l P_l is SPD.
  1. Build S_i = { j != i : -A_{ij} >= theta * max_{k != i}(-A_{ik}) } and transpose S_i^T.
  2. Pass 1: Initialize U = {0..n-1}, C = empty, F = empty, lambda_i = |S_i^T|.
     While U is non-empty:
       Pick i in U maximizing lambda_i; move i to C.
       For each j in (S_i^T intersect U): move j to F; for each k in (S_j intersect U): lambda_k += 1.
       For each k in (S_i intersect U): lambda_k -= 1.
  3. Pass 2 (Common-C Enforcement): For each i in F and each j in (S_i intersect F):
       If (S_i intersect C) and (S_j intersect C) are disjoint: promote j (or i if >=2 fails) from F to C.
  4. Construct direct interpolation P in R^{n x |C|} and Galerkin coarse matrix A_c = P^T A P.
```

### Theorem 23.2.1 (Galerkin Variational Principle & Xu–Zikatanov Two-Grid Exactness)
1. **Galerkin Energy Minimization & $A$-Orthogonality**:
   For any fine error $e \in \mathbb{R}^N$, the exact Galerkin coarse correction $e_c^* = A_c^{-1} P^T A e = (P^T A P)^{-1} P^T A e$ uniquely minimizes the fine energy norm $\|e - P w_c\|_A$ over all $w_c \in \mathbb{R}^{N_c}$:
   $$\nabla_{w_c} \|e - P w_c\|_A^2 = -2 P^T A (e - P w_c) = 0 \iff (P^T A P) w_c = P^T A e \iff P w_c = \Pi_P e.$$
   Because $\Pi_P^2 = \Pi_P$ and $\Pi_P^T A = A \Pi_P$, the post-correction error $(I - \Pi_P)e$ is strictly $A$-orthogonal to $\operatorname{range}(P)$:
   $$\|(I - \Pi_P)e\|_A^2 = \|e\|_A^2 - \|\Pi_P e\|_A^2 \le \|e\|_A^2.$$
2. **Exact Two-Grid XZ Convergence Rate (Xu & Zikatanov 2002 / 2017)**:
   Combining pre-smoothing $I - R_{\text{gs}} A$ with Galerkin coarse projection $I - \Pi_P$ and post-smoothing $I - R_{\text{gs}}^T A$ yields
   $$\|(I - R_{\text{gs}}^T A)(I - \Pi_P)(I - R_{\text{gs}} A)\|_A = \|(I - \Pi_P)(I - R_{\text{gs}} A)\|_A^2 = 1 - \frac{1}{K_{\text{XZ}}},$$
   where $K_{\text{XZ}} = \sup_{v \neq 0} \min_{w_c \in \mathbb{R}^{N_c}} \frac{\|v - P w_c\|_{M_{\text{sym}}}^2}{\|v\|_A^2}$. On 1D/2D Poisson with Ruge–Stüben coarsening, $K_{\text{XZ}} \le 1.25$ independently of $h$, proving energy contraction $\|E_{\text{sym}}\|_A \le 0.20$ per V-cycle! (`verify_xz_two_grid_identity` in [`scicomp_and_pde_solvers.py`](../scicomp_and_pde_solvers.py) confirms $\|E_{\text{TG}}\|_A^2 = 0.1981600 = 1 - 1/1.2471316$ to $< 10^{-7}$). $\blacksquare$

---

## 4. Complexity Derivations, Failure Modes & Python Correspondence (Stages K–M)

| Multigrid Variant | Grid / Graph Requirement | Work per Cycle | Cycles to Tolerance $\varepsilon$ | Total Solve Complexity |
| :--- | :--- | :--- | :--- | :--- |
| **1D/2D Geometric V-Cycle** | Structured $n = 2^L - 1$ mesh | $\frac{2^d}{2^d - 1} c N = O(N)$ | $O\big(\ln(1/\varepsilon)\big)$ | $O\big(N \ln(1/\varepsilon)\big)$ |
| **2D/3D Geometric W-Cycle** | Structured $d \ge 2$ mesh ($\gamma = 2 < 2^d$) | $\frac{2^d}{2^d - 2} c N = O(N)$ | $O\big(\ln(1/\varepsilon)\big)$ | $O\big(N \ln(1/\varepsilon)\big)$ |
| **Ruge–Stüben AMG V-Cycle** | Unstructured SPD / SDDM $M$-matrix | $O\big(\sigma_{\text{op}} \cdot \text{nnz}(A)\big)$ | $O\big(\ln(1/\varepsilon)\big)$ | $O\big(\text{nnz}(A) \ln(1/\varepsilon)\big)$ |

### Structural Failure Modes & Counterexamples
1. **1D W-Cycle Logarithmic Blowup ($\gamma = \sigma = 2$)**: In 1D, coarsening halves the grid size ($\sigma = 2$), while a W-cycle makes $\gamma = 2$ recursive calls per level. The work recurrence $W(N) = c N + 2 W(N/2)$ sums $L = \log_2 N$ equal layers of cost $c N$, degrading from $O(N)$ to $\Theta(N \log N)$.
2. **Positive Off-Diagonal Non-$M$-Matrices**: Classical Ruge–Stüben interpolation assumes off-diagonal entries of $A$ are predominantly negative ($A_{ij} \le 0$, as in scalar diffusion / SDDM matrices) so that strong connections satisfy $-A_{ij} \ge \theta_{\text{AMG}} \max(-A_{ik})$ and coarse weights $w_{ij} > 0$ are convex. On higher-order biharmonic ($\Delta^2 u = f$) or vector elasticity stencils with oscillating off-diagonal signs, classical direct interpolation can divide by near-zero denominators unless **Smoothed Aggregation AMG** or signed strength-of-connection is used.
3. **Stencil Growth / Fill-In on Coarse Levels ($\sigma_{\text{op}}$ Explosion)**: In 3D unstructured grids, $A_{c} = P^T A P$ creates edges between every pair of coarse nodes sharing a common fine neighbor ($2$-hop closure), increasing average degree on coarse levels if $\theta_{\text{AMG}}$ is too small ($\theta_{\text{AMG}} \to 0$). Setting $\theta_{\text{AMG}} \in [0.25, 0.5]$ keeps $\sigma_{\text{op}} \le 2.5$.

---

## 5. Connections, Frontier Status & Sub-Branch Mastery Check (Stages N–P)

- **Cross-Branch Bridges**: Connects directly to Sub-Branch `23.3` (where `make_amg_preconditioner` wraps `AlgebraicMultigrid.vcycle` as an SPD preconditioner for PCG) and to spectral graph sparsification in [`15-randomized-numerical-linear-algebra`](../../15-randomized-numerical-linear-algebra/README.md).
- **Research Frontier (`Dossier 18B`)**: Extending the XZ identity to non-Hermitian advective ($-\varepsilon \Delta u + \mathbf{b}\cdot \nabla u = f$ at high Peclet number) and indefinite wave systems ($-\Delta u - k^2 u = f$) via ideal restriction/prolongation (`AIR` / $\ell_1$-Jacobi smoothers) is a premier research frontier through 2026.
- **Verified References**: Brandt (1977, DOI `10.1090/S0025-5718-1977-0431719-X`); Ruge & Stüben (1987, DOI `10.1137/1.9781611971057.ch4`); Xu & Zikatanov (2017, DOI `10.1017/S0962492917000083`).
- **Sub-Branch Mastery Checklist**:
  - [ ] Prove why $\Pi_P = P (P^T A P)^{-1} P^T A$ is an $A$-orthogonal projector ($\Pi_P^2 = \Pi_P$ and $\langle \Pi_P u, v \rangle_A = \langle u, \Pi_P v \rangle_A$).
  - [ ] Trace Ruge–Stüben Pass 1 and Pass 2 on a graph and explain why every strong $F$–$F$ edge must share a common $C$-neighbor.
  - [ ] Derive $R_{\text{sym}}^{-1} = (D+L)D^{-1}(D+L^T) = M_{\text{sym}}$ and compute $K_{\text{XZ}}$ via the Schur complement of $M_{\text{sym}}$.
  - [ ] Run `verify_xz_two_grid_identity` and `solve_poisson_2d_gmg` in [`scicomp_and_pde_solvers.py`](../scicomp_and_pde_solvers.py) and confirm mesh-independent convergence.
