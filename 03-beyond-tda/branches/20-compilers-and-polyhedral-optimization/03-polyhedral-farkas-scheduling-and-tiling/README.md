# Sub-Branch 20.3 — Polyhedral Compilation, Affine Farkas Scheduling & Tiling

> **Parent Treatise**: [Branch 20 Monograph](../README.md)  
> **Companion Module**: [`compilers_and_polyhedral.py`](../compilers_and_polyhedral.py) (`LinearInequality`, `PolyhedralDomain`, `AffineDependence`, `verify_farkas_certificate`, `solve_lp_fraction`, `synthesize_affine_schedule`, `synthesize_multidim_schedule`, `check_pluto_tilability`, `tile_band_schedule`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) (Exercises 5, 7) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Scalar compiler optimizations inspect one instruction at a time, leaving nested `for`-loops—which dominate linear algebra kernels, stencil solvers, and tensor ML workloads—locked in their programmer-written loop order. If a 2D wavefront stencil `A[i][j] = A[i-1][j] + A[i][j-1]` runs row-by-row, both the outer `i` loop and inner `j` loop carry data dependences, making both loops look strictly sequential to naive syntactic loop checks.

The **Polyhedral Model** lifts loop nests out of syntax trees into **convex geometry over integer lattices ($\mathbb{Z}^d$)**:

1. **Iteration Domains & Dependence Polyhedra**: Each loop statement $S$ lives over a polytope $\mathcal{D}_S = \{\vec{i} \in \mathbb{Z}^{d_S} : A_S \vec{i} + \vec{b}_S \ge \vec{0}\}$, and every producer-consumer dependence is another polytope $\mathcal{D}_e$ linking source iteration $\vec{i}$ to sink iteration $\vec{j}$.
2. **Affine Farkas Lemma Scheduling (Feautrier 1992)**: A schedule $\Theta_S(\vec{i}) = \vec{\theta}_S \cdot \vec{i} + t_S$ is valid iff $\Theta_T(\vec{j}) - \Theta_S(\vec{i}) \ge 1$ for *every* $(\vec{i}, \vec{j}) \in \mathcal{D}_e$—a universally quantified constraint over infinitely many parametric loop bounds! The **Affine Farkas Lemma** dualizes $\forall (\vec{i}, \vec{j}) \in \mathcal{D}_e$ into *existential* non-negative rational multipliers $\vec{\lambda} \ge \vec{0}$, converting loop parallelization into a pure Linear Program!
3. **Pluto Hyperplane Tiling (Bondhugula et al. 2008)**: Finding affine hyperplanes $(\phi_1, \dots, \phi_k)$ with *non-negative* dependence components ($\phi_p(\vec{j}) - \phi_p(\vec{i}) \ge 0$) makes all $k$ transformed dimensions **fully permutable**, enabling rectangular cache-blocking tiling and wavefront parallelism simultaneously.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\mathcal{D}_S \subseteq \mathbb{Z}^{d_S}$ | Iteration domain of statement $S$ of loop depth $d_S$: $\mathcal{D}_S = \{\vec{i} \in \mathbb{Z}^{d_S} : A_S \vec{i} + \vec{b}_S \ge \vec{0}\}$. |
| $\mathcal{D}_e \subseteq \mathbb{Z}^{d_S + d_T}$ | Data-dependence polyhedron for edge $e = (S \to T)$: $\{(\vec{i}, \vec{j}) : D_e \begin{pmatrix}\vec{i} \\ \vec{j}\end{pmatrix} + \vec{d}_{0,e} \ge \vec{0}\}$ where $\vec{i} \in \mathcal{D}_S$, $\vec{j} \in \mathcal{D}_T$, and $\vec{i} \prec_{\text{orig}} \vec{j}$ access the same array cell with at least one write. |
| $\Theta_S(\vec{i})$ | 1D affine schedule $\vec{\theta}_S \cdot \vec{i} + t_S$, or $k$-dimensional affine schedule $\Theta_S(\vec{i}) = T_S \vec{i} + \vec{t}_S \in \mathbb{Q}^k$. |
| $\succ_{\text{lex}}$ | Lexicographic order on $\mathbb{Q}^k$: $\vec{u} \succ_{\text{lex}} \vec{v}$ iff $\exists p$ with $u_1 = v_1, \dots, u_{p-1} = v_{p-1}$ and $u_p > v_p$. |
| $\lambda_0, \vec{\lambda} \ge \vec{0}$ | Non-negative Farkas multipliers certifying $\Theta_T(\vec{j}) - \Theta_S(\vec{i}) - \delta \ge 0$ on $\mathcal{D}_e$. |
| $B_1, \dots, B_k$ | Rectangular tile sizes mapping hyperplane coordinates $\phi_p$ into inter-tile $\lfloor \phi_p / B_p \rfloor$ and intra-tile $\phi_p \bmod B_p$. |

- **1D Causal Affine Scheduling Problem**: Find $\vec{\theta}_S \in \mathbb{Q}^{d_S}, t_S \in \mathbb{Q}$ for all statements $S$ such that for every dependence $e = (S \to T)$:
  $$\forall (\vec{i}, \vec{j}) \in \mathcal{D}_e:\qquad \Theta_T(\vec{j}) - \Theta_S(\vec{i}) \ge 1.$$
- **Multidimensional Causal Scheduling**: Find $\Theta_S: \mathbb{Z}^{d_S} \to \mathbb{Z}^k$ such that $\forall (\vec{i}, \vec{j}) \in \mathcal{D}_e,\; \Theta_T(\vec{j}) \succ_{\text{lex}} \Theta_S(\vec{i})$.

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Affine Farkas Lemma (Polyhedral Dualization)
**Statement**: Let $\mathcal{P} = \{\vec{x} \in \mathbb{R}^n : A \vec{x} + \vec{b} \ge \vec{0}\}$ be a non-empty polyhedron ($A \in \mathbb{R}^{m \times n}, \vec{b} \in \mathbb{R}^m$). An affine function $\psi(\vec{x}) = \vec{c}^T \vec{x} + c_0$ satisfies $\psi(\vec{x}) \ge 0$ for all $\vec{x} \in \mathcal{P}$ **if and only if** there exist scalars $\lambda_0 \ge 0$ and $\vec{\lambda} \in \mathbb{R}^m_{\ge 0}$ such that identically for all $\vec{x} \in \mathbb{R}^n$:
$$\vec{c}^T \vec{x} + c_0 \equiv \lambda_0 + \sum_{r=1}^m \lambda_r (A_r \vec{x} + b_r), \quad\text{i.e.,}\quad \vec{c}^T = \vec{\lambda}^T A \;\land\; c_0 = \lambda_0 + \vec{\lambda}^T \vec{b}.$$

**Step-by-Step Proof (via LP Strong Duality)**:
1. *($\Leftarrow$) Sufficiency*: Suppose $\lambda_0 \ge 0$ and $\vec{\lambda} \ge \vec{0}$ satisfy the polynomial identity. For any $\vec{x} \in \mathcal{P}$, every constraint $A_r \vec{x} + b_r \ge 0$ holds; multiplying by $\lambda_r \ge 0$ and summing with $\lambda_0 \ge 0$ preserves non-negativity, so $\psi(\vec{x}) = \lambda_0 + \sum_r \lambda_r (A_r \vec{x} + b_r) \ge 0$.
2. *($\Rightarrow$) Necessity*: Consider the primal linear program
   $$v^* = \min_{\vec{x} \in \mathbb{R}^n} \{\vec{c}^T \vec{x} : A \vec{x} \ge -\vec{b}\}.$$
   Since $\mathcal{P} \neq \emptyset$ and $\vec{c}^T \vec{x} + c_0 \ge 0$ on $\mathcal{P}$, the primal is feasible and bounded below by $-c_0$, so $v^* \ge -c_0$ is finite. By LP Strong Duality, the dual LP
   $$\max_{\vec{\lambda} \ge \vec{0}} \{-\vec{b}^T \vec{\lambda} : A^T \vec{\lambda} = \vec{c}\}$$
   attains the same optimal value $-\vec{b}^T \vec{\lambda}^* = v^* \ge -c_0$. Setting $\lambda_0 = c_0 - \vec{b}^T \vec{\lambda}^* = c_0 + v^* \ge 0$ yields $\vec{c}^T = (\vec{\lambda}^*)^T A$ and $c_0 = \lambda_0 + (\vec{\lambda}^*)^T \vec{b}$. $\blacksquare$

### B. Feautrier Greedy Multidimensional Scheduling Theorem (1992)
**Statement**: If a loop nest has no cyclic zero-length dependence chain (any valid sequential affine program admits a causal lexicographic schedule of depth bounded by its loop nesting depth plus inter-statement SCC ordering dimensions), iteratively solving Farkas LPs that maximize the number of dependence edges strictly satisfied ($\delta_e = 1$) while keeping remaining edges weakly satisfied ($\delta_e \ge 0$) produces a valid lexicographic schedule $\Theta_S(\vec{i}) = (\Theta_S^{(1)}(\vec{i}), \dots, \Theta_S^{(k)}(\vec{i}))$.

**Proof Mechanism**: At level $p$, any dependence $e$ achieving $\delta_e = 1$ satisfies $\Theta_T^{(p)}(\vec{j}) - \Theta_S^{(p)}(\vec{i}) \ge 1$, so regardless of coordinates $p+1, \dots, k$, we already have $\Theta_T(\vec{j}) \succ_{\text{lex}} \Theta_S(\vec{i})$; thus $e$ can be permanently deleted from the remaining constraint set. Every remaining edge satisfies $\Theta_T^{(p)}(\vec{j}) - \Theta_S^{(p)}(\vec{i}) \ge 0$, guaranteeing it is never violated at coordinate $p$. When the remaining set empties, lexicographic positivity holds for every dependence. $\blacksquare$

### C. Pluto Full-Permutability & Rectangular Tiling Criterion (Bondhugula et al. 2008)
**Statement**: A band of $k$ affine hyperplanes $(\phi_1, \dots, \phi_k)$ is legally **rectangularly tileable** (for any tile sizes $B_1, \dots, B_k \ge 1$) if and only if every dependence $e$ has **non-negative** component along every hyperplane in the band ($\phi_p(\vec{j}) - \phi_p(\vec{i}) \ge 0$ for all $p \in \{1, \dots, k\}$) and strict positivity in at least one dimension ($\sum_{p=1}^k (\phi_p(\vec{j}) - \phi_p(\vec{i})) \ge 1$ or lexicographic positivity).

**Proof Mechanism**: Because $\lfloor a / B \rfloor \ge \lfloor b / B \rfloor$ whenever $a \ge b$ for $B \ge 1$ (monotonicity of floor division), $\phi_p(\vec{j}) \ge \phi_p(\vec{i})$ implies $\lfloor \phi_p(\vec{j}) / B_p \rfloor \ge \lfloor \phi_p(\vec{i}) / B_p \rfloor$ for all $p$. If all inter-tile coordinates match ($\lfloor \phi_p(\vec{j})/B_p \rfloor = \lfloor \phi_p(\vec{i})/B_p \rfloor$), then $\vec{i}$ and $\vec{j}$ lie in the *same* tile, where $(\phi_p(\vec{j}) \bmod B_p) - (\phi_p(\vec{i}) \bmod B_p) = \phi_p(\vec{j}) - \phi_p(\vec{i})$, preserving lexicographic order! Conversely, if some $\phi_p(\vec{j}) < \phi_p(\vec{i})$, choosing $B_p$ dividing $\phi_p(\vec{j}) + 1$ puts $\vec{j}$ in an *earlier* tile than $\vec{i}$, violating causality. $\blacksquare$

---

## 4. Worked Numerical Trace

Consider the 2D wavefront stencil `A[i][j] = A[i-1][j] + A[i][j-1]` over $0 \le i, j \le 3$ in [`compilers_and_polyhedral.py`](../compilers_and_polyhedral.py):
- **Dependence `north`**: $(i, j) \to (i+1, j)$, encoded by $i' - i - 1 \ge 0$, $i - i' + 1 \ge 0$, $j' - j \ge 0$, $j - j' \ge 0$, plus domain bounds $0 \le i \le 2$, $0 \le j \le 3$.
- **Dependence `west`**: $(i, j) \to (i, j+1)$, encoded similarly with $j' - j - 1 \ge 0$.
- **Farkas Certificate for Lamport Wavefront $\Theta(i, j) = i + j$**:
  - LHS of `north`: $(i' + j') - (i + j) - 1 = (-1)i + (-1)j + (1)i' + (1)j' - 1$.
  - Setting $\lambda_1 = 1$ (on $i' - i - 1 \ge 0$), $\lambda_3 = 1$ (on $j' - j \ge 0$), and all other $\lambda_r = 0$ yields $1\cdot(i' - i - 1) + 1\cdot(j' - j) = (i' + j') - (i + j) - 1$ identically, with $\lambda_0 = 0 \ge 0$!
  - Exact rational Simplex (`synthesize_affine_schedule`) discovers $\Theta(i, j) = i + j$ automatically!
- **Pluto Tiling Check**:
  - Band $\Phi_1 = (\phi_1, \phi_2) = (i + j, j)$ has dependence diffs $(1, 0) \ge \vec{0}$ on `north` and $(0, 1) \ge \vec{0}$ on `west` $\implies$ `check_pluto_tilability` returns `tileable = True` across all 24 dependence instances!
  - Band $\Phi_2 = (i + j, i - j)$ has `west` diff $(1, -1)$ with negative second component $-1 < 0$ $\implies$ `tileable = False`!

---

## 5. Complexity Comparison Table

| Operation | Exact Complexity / Class | Practical Solver & Domain Size |
| :--- | :--- | :--- |
| **Rational Simplex over Farkas LP** | Exponential worst-case (Klee–Minty); $O(\text{poly})$ in practice | Exact `Fraction` tableau for $d \le 10$ loop nests |
| **Exact Polynomial-Time LP (Khachiyan/IPM)** | $O(\operatorname{poly}(n, L))$ weak poly-time | Industrial polyhedral schedulers (PLuTo, Polly, ISL) |
| **Integer Programming (ILP) Schedule / Dependence Test** | **NP-complete** in general dimension | Small dimensions ($d \le 8$) solved exactly via PipLib / ISL / Omega |
| **Integer Lattice Point Counting (Ehrhart)** | Polynomial for *fixed* dimension $d$ (Barvinok 1994) | Used for memory footprint & tile-size selection |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Integer vs Rational Polytope Gap (Farkas Integrality Caveat)**: The Affine Farkas Lemma is exact over $\mathbb{R}^n$, which suffices when $\mathcal{P}_{\mathbb{R}} \neq \emptyset$ and every real point satisfies $\psi \ge 0$. However, if $\mathcal{P}_{\mathbb{Z}} \neq \emptyset$ has integer points satisfying $\psi \ge 0$ while a fractional vertex inside $\mathcal{P}_{\mathbb{R}} \setminus \mathcal{P}_{\mathbb{Z}}$ violates $\psi \ge 0$, Farkas over the un-tightened relaxation fails to certify a valid integer schedule! *Fix*: tighten dependence polyhedra with Gomory/Chvátal cuts (integer hull) or integer-programming dependence solvers.
2. **Empty Polyhedron Degeneracy**: If a dependence polyhedron $\mathcal{D}_e$ is *empty* ($\mathcal{P} = \emptyset$), $\forall x \in \emptyset$ holds vacuously, yet Farkas's Lemma of the Alternative instead produces a certificate of $-1 \ge 0$ (infeasibility).
3. **Negative Schedule Components Break Rectangular Tiling**: Even when $(i+j, i-j)$ is lexicographically positive on $(0,1)$ and $(1,0)$, negative second component $-1$ causes a tile $(t_1, t_2)$ to depend on $(t_1, t_2 + 1)$ *and* $(t_1 + 1, t_2 - 1)$ across reverse directions, creating tile-level cycles!
4. **Python Correspondence**:
   - `verify_farkas_certificate` checks $\vec{\lambda} \ge \vec{0}$, polynomial coefficient identity, and $\lambda_0 \ge 0$ in exact `Fraction` arithmetic.
   - `solve_lp_fraction` implements two-phase exact Simplex with Bland's anti-cycling rule.
   - `synthesize_affine_schedule` and `synthesize_multidim_schedule` automatically solve Feautrier Farkas LPs.
   - `check_pluto_tilability` and `tile_band_schedule` verify and execute Pluto hyperplanes.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Cross-Branch Connections**: [`01-core-tda/linear-programming`](../../../../01-core-tda/linear-programming/README.md) (Simplex & Strong Duality) | [`02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies`](../../../../02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies/README.md) (integer hulls & Chvátal cuts).
- **Verified Literature**: Feautrier (1992, `feautrier1992some`, DOI `10.1007/BF01407835`); Aho, Lam, Sethi & Ullman (2006, `aho2006compilers`); Bondhugula et al. (2008, `bondhugula2008practical`, DOI `10.1145/1375581.1375595`).
- **Mastery Check**:
  - [ ] Derive the Affine Farkas Lemma from LP Strong Duality and explain why non-emptiness of $\mathcal{P}$ is required.
  - [ ] Construct exact Farkas multipliers $\vec{\lambda} \ge \vec{0}$ certifying $\Theta(i, j) = i + j$ on 2D wavefront stencil dependences.
  - [ ] Explain why $\phi_p(\vec{j}) - \phi_p(\vec{i}) \ge 0$ across all band dimensions is necessary and sufficient for rectangular loop tiling.
  - [ ] Run `compilers_and_polyhedral.py` and verify `synthesize_affine_schedule` recovers $\Theta(i, j) = i + j$ automatically.
