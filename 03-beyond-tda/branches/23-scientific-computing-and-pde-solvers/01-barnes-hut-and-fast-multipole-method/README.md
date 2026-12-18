# Sub-Branch 23.1 — Hierarchical $N$-Body Trees: Barnes–Hut & the Greengard–Rokhlin Fast Multipole Method

> **Parent Treatise**: [Branch 23 Hub (`23-scientific-computing-and-pde-solvers`)](../README.md)  
> **Companion Module**: [`scicomp_and_pde_solvers.py`](../scicomp_and_pde_solvers.py) (`Particle2D`, `direct_nbody_2d`, `BarnesHutQuadtree2D`, `FastMultipole2D`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) ([Problems 1, 2, 3, 4, 7, 9, 12](../exercises/problems.md#problem-1)) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition (Stages A–B)

Every particle in a gravitational galaxy or electrostatic plasma pulls or pushes every other particle. Because the 2D logarithmic potential $\ln r$ and 3D Coulomb potential $1/r$ never vanish, summing all pairwise forces directly takes $\binom{N}{2} = \Theta(N^2)$ operations. Yet human intuition immediately suggests an approximation: when computing the gravitational pull of the Andromeda galaxy on the Earth, we do not sum over $10^{12}$ individual stars in Andromeda—we treat Andromeda as a single point mass (or a compact multipole expansion) located at its center of mass.

1. **Barnes–Hut ($O(N \log N)$, Barnes & Hut 1986)**: Recursively subdivides space into a quadtree (2D) or octree (3D) until leaves hold at most $O(1)$ particles. For each target particle $z_i$, we traverse the tree from the root: whenever an internal box of side length $w$ lies at distance $R$ satisfying the **Multipole Acceptance Criterion (MAC)** $w / R < \theta$, we prune the entire subtree and evaluate a single monopole interaction. Because each target particle inspects $O(1)$ boxes per tree level across $O(\log N)$ levels, total runtime drops to $O(N \log N)$.
2. **Greengard–Rokhlin Fast Multipole Method ($O(N \log^d(1/\varepsilon))$, Greengard & Rokhlin 1987)**: Barnes–Hut still loops over every target particle independently ($N \times O(\log N)$) and relies on low-order monopole approximations. FMM eliminates the $\log N$ factor and achieves arbitrary precision $\varepsilon$ by introducing **local Taylor expansions** inside target boxes: instead of every particle inside box $B$ querying a distant source box $S$, box $S$ translates its $p$-term multipole expansion once into a $p$-term local Taylor expansion inside $B$ (**`M2L`**), and $B$ shifts that local expansion down to its children (**`L2L`**). Each particle evaluates only its own leaf's local polynomial plus $O(1)$ adjacent near-field colleagues!

---

## 2. Formal Problem Definition, Symbol Table & Worked Trace (Stages C–E)

| Symbol | Formal Definition |
| :--- | :--- |
| $z_j = x_j + i y_j \in \mathbb{C}$, $q_j \in \mathbb{R}$ | 2D complex coordinate and charge/mass of particle $j \in \{1, \dots, N\}$. |
| $\Phi(z_i) = \sum_{j \neq i} q_j \ln\lvert z_i - z_j \rvert$ | Exact 2D harmonic potential at particle $i$, equal to $\operatorname{Re}\sum_{j \neq i} q_j \ln(z_i - z_j)$. |
| $\mathbf{F}(z_i) = \nabla_{z_i} \Phi(z_i)$ | Force/field $\sum_{j \neq i} q_j \frac{(x_i - x_j, y_i - y_j)}{\lvert z_i - z_j \rvert^2} = \big(\operatorname{Re} \Phi'(z_i), -\operatorname{Im} \Phi'(z_i)\big)$. |
| $\theta \in (0, 1)$ | Barnes–Hut MAC threshold ($w / R < \theta$). |
| $a_0, a_1, \dots, a_p \in \mathbb{C}$ | Order-$p$ multipole coefficients about box center $z_0$: $a_0 = \sum q_j$, $a_k = -\sum \frac{q_j (z_j - z_0)^k}{k}$. |
| $c_0, c_1, \dots, c_p \in \mathbb{C}$ | Order-$p$ local Taylor coefficients about target box center $z_L$: $w(z) \approx \sum_{\ell=0}^p c_\ell (z - z_L)^\ell$. |
| $\mathcal{I}(B)$ | Interaction list of level-$\ell$ box $B$: children of $B$'s parent's colleagues that are non-adjacent to $B$ ($\lvert \mathcal{I}(B) \rvert \le 27$ in 2D). |

### Worked Numerical & Symbolic Walkthrough (Stages D–E)
Let two source charges reside in a child box centered at $z_0 = 0.25 + 0i$: $q_1 = +2$ at $z_1 = 0.35 + 0i$ ($z_1 - z_0 = +0.1$) and $q_2 = +2$ at $z_2 = 0.15 + 0i$ ($z_2 - z_0 = -0.1$).
1. **`P2M` at child center $z_0 = 0.25$ (order $p = 2$)**:
   $$a_0 = 2 + 2 = 4, \qquad a_1 = -\big(2(0.1) + 2(-0.1)\big) = 0, \qquad a_2 = -\frac{1}{2}\big(2(0.01) + 2(0.01)\big) = -0.02.$$
2. **`M2M` shift to parent center $z_P = 0$ ($\Delta = z_0 - z_P = 0.25$)**:
   Using $b_0 = a_0$, $b_1 = -a_0 \Delta + a_1$, and $b_2 = -\frac{a_0 \Delta^2}{2} + a_1 \Delta + a_2$:
   $$b_0 = 4, \qquad b_1 = -4(0.25) + 0 = -1.0, \qquad b_2 = -\frac{4(0.0625)}{2} + 0 - 0.02 = -0.125 - 0.02 = -0.145.$$
   *Verification*: Direct `P2M` around $z_P = 0$ gives $b_1 = -(2(0.35)+2(0.15)) = -1.0$ and $b_2 = -\frac{1}{2}(2(0.35^2) + 2(0.15^2)) = -(0.1225 + 0.0225) = -0.145$—**exact identity**!
3. **`M2L` translation from $z_P = 0$ to target center $z_L = 2.0$ ($\Delta_{L} = z_L - z_P = 2.0$)**:
   - $c_0 = b_0 \ln(2) + \frac{b_1}{2} + \frac{b_2}{4} = 4\ln(2) - 0.5 - 0.03625 \approx 2.2363387$.
   - $c_1 = \frac{b_0}{2} - \big(\frac{b_1}{4} + \frac{2 b_2}{8}\big) = 2 - (-0.25 - 0.03625) = 2.28625$.
   - $c_2 = -\frac{b_0}{2 \cdot 4} + \big(\frac{b_1}{8} + \frac{3 b_2}{16}\big) = -0.5 + (-0.125 - 0.0271875) = -0.6521875$.
   Evaluating the local polynomial $\sum_{\ell=0}^2 c_\ell(z - 2)^\ell$ at $z = 2.1$ gives $2.2363387 + 2.28625(0.1) - 0.6521875(0.01) \approx 2.458442$, compared to exact $2\ln(1.75) + 2\ln(1.95) \approx 2.454887$ (error $< 3.6 \times 10^{-3}$ at $p=2$, decaying exponentially as $p$ increases).

---

## 3. Algorithm Construction, Theorems & Proofs (Stages F–J)

### FMM Five-Phase Invariant Pipeline
```
Phase 1 (P2M): For each non-empty leaf box B at level L, compute a_0..a_p about center(B).
Phase 2 (M2M): For level l = L down to 2, translate each box's a_0..a_p into parent's b_0..b_p.
Phase 3 (M2L): For level l = 2 up to L, for each box T and each S in InteractionList(T),
               accumulate M2L(S -> T) into T.local[0..p].
Phase 4 (L2L): For level l = 2 up to L-1, shift parent T.local[0..p] down to each child.local[0..p].
Phase 5 (L2P+P2P): At level L, evaluate leaf.local via Horner's rule + sum direct P2P over <= 9 colleagues.
```

### Theorem 23.1.1 (Exactness of `M2M` and `L2L` & Exponential Convergence of `M2L`)
1. **Algebraic Exactness of `M2M` on Polynomial Tail and `L2L` on Degree-$p$ Polynomials**:
   - In `L2L`, any degree-$p$ polynomial $P(z) = \sum_{k=0}^p c_k (z - z_P)^k$ expanded via the Binomial Theorem $(z - z_P)^k = \big((z - z_C) + (z_C - z_P)\big)^k = \sum_{\ell=0}^k \binom{k}{\ell}(z_C - z_P)^{k-\ell}(z - z_C)^\ell$ satisfies $P(z) \equiv \sum_{\ell=0}^p d_\ell (z - z_C)^\ell$ with **zero truncation error** at degree $p$.
   - In `M2M`, writing $\ln(z - z_0) = \ln(z - z_P) + \ln\big(1 - \frac{\Delta}{z - z_P}\big)$ and $(z - z_0)^{-k} = (z - z_P)^{-k}\big(1 - \frac{\Delta}{z - z_P}\big)^{-k} = \sum_{m=0}^\infty \binom{k+m-1}{k-1} \Delta^m (z - z_P)^{-(k+m)}$ matches every coefficient of $(z - z_P)^{-\ell}$ for $1 \le \ell \le p$ identically to direct `P2M` around $z_P$.
2. **`M2L` Error Bound on the 27-Box Quadtree Interaction List**:
   For any level-$\ell$ box $T$ of side $h_\ell$ and source box $S \in \mathcal{I}(T)$, every charge $z_j \in S$ satisfies $|z_j - z_0| \le \frac{\sqrt{2}}{2}h_\ell = r$, the box centers satisfy $|\Delta| = |z_L - z_0| \ge 2 h_\ell$ (separated by at least one box), and every target $z \in T$ satisfies $|z - z_L| \le \frac{\sqrt{2}}{2}h_\ell = r$. Therefore the expansion ratios satisfy:
   $$\eta_{\text{M2L}} = \frac{r}{|\Delta| - r} \le \frac{\sqrt{2}/2}{2 - \sqrt{2}/2} = \frac{1}{2\sqrt{2} - 1} \approx 0.5469 < 1,$$
   guaranteeing geometric decay $O(\eta_{\text{M2L}}^{p+1})$ as truncation order $p \to \infty$. $\blacksquare$

---

## 4. Complexity Derivations, Failure Modes & Python Correspondence (Stages K–M)

| Method | Precomputation / Tree Build | Evaluation Time ($N$ particles) | Error Behaviour | Companion Implementation |
| :--- | :--- | :--- | :--- | :--- |
| **Direct Pairwise** | $0$ | $\Theta(N^2)$ | Exact (machine epsilon) | `direct_nbody_2d(particles, softening)` |
| **Barnes–Hut Quadtree** | $O(N \log N)$ (expected/bounded spread) | $O\big(\theta^{-2} N \log N\big)$ | $O(\theta^2)$ monopole error | `BarnesHutQuadtree2D(particles).evaluate(theta)` |
| **2D Greengard–Rokhlin FMM** | $O(N L) = O(N \log N)$ or $O(N)$ radix | $O(N p^2) = O\big(N \log^2(1/\varepsilon)\big)$ | $O(\eta^{p+1})$ exponential decay | `FastMultipole2D(particles, order=p, depth=L).evaluate()` |

### Structural Failure Modes & Edge Cases
1. **Coincident or Arbitrarily Clustered Particles (Degenerate Quadtree Depth)**: If two particles share identical coordinates $(x_1, y_1) = (x_2, y_2)$, naive spatial subdivision recurses infinitely trying to separate them into different quadrants. `BarnesHutQuadtree2D._insert_group` checks both `depth >= 40` and pairwise coordinate coincidence $< 10^{-13}$ before splitting.
2. **Dipole Cancellation in Barnes–Hut Center of Mass**: When positive and negative charges coexist in a box with $\sum q_j \approx 0$, the charge-weighted center $\frac{\sum q_j \mathbf{x}_j}{\sum q_j}$ can shoot to $\infty$, violating the multipole convergence disk. `BarnesHutQuadtree2D` uses $|q_j|$-convex centers or geometric box centers, while `FastMultipole2D` always expands around the fixed geometric box center $z_0$ where $|z_j - z_0| \le \frac{\sqrt{2}}{2}h_\ell$ holds unconditionally.
3. **Derivative Amplification in Force Evaluation**: Because $\mathbf{F}(z) = \nabla \Phi(z)$ differentiates the local Taylor series $\sum_{\ell=1}^p \ell d_\ell (z - z_C)^{\ell-1}$, the truncation error in $\mathbf{F}$ carries an extra factor of $\frac{p+1}{r}$ relative to $\Phi$. In [`scicomp_and_pde_solvers.py`](../scicomp_and_pde_solvers.py), `FastMultipole2D.evaluate()` computes both $\Phi$ and $\Phi'$ simultaneously via Horner's method in $O(p)$ complex operations per particle.

---

## 5. Connections, Frontier Status & Sub-Branch Mastery Check (Stages N–P)

- **Cross-Branch Bridges**: Connects to Callahan–Kosaraju Well-Separated Pair Decompositions in [`09-computational-geometry-and-tda`](../../09-computational-geometry-and-tda/README.md), Hierarchical Off-Diagonal Low-Rank (`HODLR` / $\mathcal{H}$-matrices) via Randomized SVD in [`15-randomized-numerical-linear-algebra`](../../15-randomized-numerical-linear-algebra/README.md), and parallel Z-order Morton octrees in [`24-parallel-and-cache-oblivious-algorithms`](../../24-parallel-and-cache-oblivious-algorithms/README.md).
- **Research Frontier**: While Laplace/Coulomb FMM achieves $O(N \log^d(1/\varepsilon))$ (and $O(N \log(1/\varepsilon))$ via diagonal exponential/planewave `M2L` translations of Greengard & Rokhlin 1997), high-frequency oscillatory Helmholtz kernels $e^{i k r}/r$ require directional FMM (`Engquist–Ying 2007`) because multipole rank grows linearly with box wave-size $k w$.
- **Verified References**: Barnes & Hut (1986, DOI `10.1038/324446a0`); Greengard & Rokhlin (1987, DOI `10.1016/0021-9991(87)90140-9`).
- **Sub-Branch Mastery Checklist**:
  - [ ] Derive the complex logarithmic Taylor expansion $-\ln(1 - u) = \sum_{k=1}^\infty u^k / k$ and extract the `P2M` formula $a_k = -\sum q_j (z_j - z_0)^k / k$.
  - [ ] Prove why every 2D quadtree node has at most $27$ boxes in its interaction list $\mathcal{I}(B)$ ($6^2 - 3^2 = 27$) and at most $9$ colleagues ($3^2 = 9$).
  - [ ] Explain why `L2L` is algebraically exact on degree-$p$ polynomials and why `M2L` governs the asymptotic truncation error.
  - [ ] Run `FastMultipole2D` in [`scicomp_and_pde_solvers.py`](../scicomp_and_pde_solvers.py) across $p \in \{4, 12, 20\}$ and verify $\approx 10^{-4} \to 10^{-8} \to 10^{-12}$ error decay.
