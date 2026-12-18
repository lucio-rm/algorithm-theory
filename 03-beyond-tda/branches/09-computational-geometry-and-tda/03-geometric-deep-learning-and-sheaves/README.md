# Sub-Branch 09.3 — Geometric Deep Learning and Sheaves

> **Parent Branch**: [Computational Geometry and TDA](../README.md)  
> **Companion Module**: [`geometry_and_tda.py`](../geometry_and_tda.py)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Standard Convolutional Neural Networks (CNNs) work brilliantly on images because pixels sit on a rigid rectangular grid with well-defined "up/down/left/right" shifts. Yet molecules, social graphs, 3D point clouds, and distributed sensor arrays live on irregular graphs and manifolds with no global grid! Naive graph neural networks (GNNs) assume every neighboring node wants to look *identical* (homophily via scalar graph Laplacians $L x = 0$), which destroys performance on heterophilic graphs where connected nodes represent opposite roles or different coordinate frames.

**Geometric Deep Learning** builds neural layers that strictly respect symmetry groups (**equivariance** under translations, permutations, or 3D rotations $\text{SE}(3)$), while **Cellular Sheaves** attach local vector spaces and linear transport maps $\mathcal{F}_{v \trianglelefteq e}$ to every edge—turning global agreement into the harmonic kernel $\ker(L_{\mathcal{F}})$ of the **Sheaf Laplacian**!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $G = (V, E)$ | Graph / 1D cell complex; $v \trianglelefteq e$ denotes vertex $v$ is incident to edge $e$. |
| $\mathcal{F}(v),\, \mathcal{F}(e)$ | Vertex and edge vector spaces (stalks, e.g., $\mathbb{R}^d$) of a cellular sheaf $\mathcal{F}$ on $G$. |
| $\mathcal{F}_{v \trianglelefteq e} : \mathcal{F}(v) \to \mathcal{F}(e)$ | Linear restriction (transport) map from vertex stalk $v$ into edge stalk $e$. |
| $\delta : C^0(G;\mathcal{F}) \to C^1(G;\mathcal{F})$ | Sheaf coboundary $(\delta x)_e = \mathcal{F}_{v \trianglelefteq e} x_v - \mathcal{F}_{u \trianglelefteq e} x_u$ for oriented $e = (u \to v)$. |
| $L_{\mathcal{F}} = \delta^T \delta$ | Symmetric positive semidefinite **Sheaf Laplacian** over $\bigoplus_{v \in V} \mathcal{F}(v)$. |
| $H^0(G; \mathcal{F}) = \ker(\delta)$ | Zeroth sheaf cohomology: global sections agreeing across all edges. |
| $T_g : X \to X$ | Symmetry group action ($g \in \text{SE}(3)$ or $S_n$); $f$ is **equivariant** iff $f(\rho_{\text{in}}(g) x) = \rho_{\text{out}}(g) f(x)$. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Hodge Characterization of Sheaf Harmony & Consensus Diffusion
**Theorem 3.1 (Hansen & Ghrist, 2019 — Sheaf Laplacian Spectral Consensus).** *For any cellular sheaf $\mathcal{F}$ on a finite graph $G$, the Sheaf Laplacian $L_{\mathcal{F}} = \delta^T \delta$ is symmetric positive semidefinite ($L_{\mathcal{F}} \succeq 0$), its kernel equals the global sections $\ker(L_{\mathcal{F}}) = \ker(\delta) = H^0(G; \mathcal{F})$, and continuous sheaf diffusion $\dot{x}(t) = -L_{\mathcal{F}} x(t)$ converges exponentially at rate $\lambda_{\min}^+(L_{\mathcal{F}})$ to the orthogonal projection of $x(0)$ onto $H^0(G; \mathcal{F})$.*

*Proof (Step-by-Step).*
1. **Quadratic Form & PSD**: For any 0-cochain $x \in C^0(G; \mathcal{F}) = \bigoplus_{v \in V} \mathcal{F}(v)$:
   $$\langle x, L_{\mathcal{F}} x \rangle = \langle x, \delta^T \delta x \rangle = \|\delta x\|_2^2 = \sum_{e = (u \to v) \in E} \big\| \mathcal{F}_{v \trianglelefteq e} x_v - \mathcal{F}_{u \trianglelefteq e} x_u \big\|_2^2 \ge 0.$$
   Hence $L_{\mathcal{F}} \succeq 0$, and $L_{\mathcal{F}} x = 0 \iff \langle x, L_{\mathcal{F}} x \rangle = 0 \iff \|\delta x\|_2^2 = 0 \iff \mathcal{F}_{v \trianglelefteq e} x_v = \mathcal{F}_{u \trianglelefteq e} x_u$ for every edge $e$, which is the exact definition of a global section $x \in H^0(G; \mathcal{F})$!
2. **Exponential Convergence of Sheaf Diffusion**: Because $L_{\mathcal{F}}$ is real symmetric, it admits an orthonormal eigenbasis $\{u_k\}$ with eigenvalues $0 = \lambda_1 = \dots = \lambda_r < \lambda_{r+1} \le \dots \le \lambda_D$ ($r = \dim H^0(G; \mathcal{F})$). Expanding $x(0) = \sum_{k=1}^D c_k u_k$, the ODE solution is $x(t) = e^{-t L_{\mathcal{F}}} x(0) = \sum_{k=1}^r c_k u_k + \sum_{k > r} c_k e^{-\lambda_k t} u_k$. Every component orthogonal to $H^0$ decays as $e^{-\lambda_{r+1} t} \to 0$, converging to $\Pi_{H^0}(x(0))$! $\blacksquare$

*(Notice how setting all stalks to $\mathbb{R}$ and all restriction maps to $\mathcal{F}_{v \trianglelefteq e} = 1$ recovers the classical graph Laplacian $L = D - A$ whose kernel is only constant vectors $\operatorname{span}\{\mathbf{1}\}$!)*

### B. Avoiding GNN Over-Smoothing via Orthogonal Sheaves (Bodnar et al., *NeurIPS* 2022)
Standard GNNs iterate $X^{(t+1)} = \sigma((I - \gamma \tilde{L}) X^{(t)} W)$, driving all connected node features toward a single constant subspace (**over-smoothing**). By equipping edges with learned orthogonal transport maps $\mathcal{F}_{v \trianglelefteq e} \in O(d)$, sheaf diffusion preserves feature norms and allows neighboring nodes of opposite classes to anti-align or rotate cleanly, maintaining $\dim H^0 > 0$ even at infinite depth!

---

## 4. Worked Numerical Trace

Compare the **Trivial Sheaf** vs. a **Signed / Frustrated Sheaf** on a 3-vertex triangle $V = \{1, 2, 3\}$ with 1D stalks $\mathcal{F}(v) = \mathbb{R}$:
1. **Anti-Aligned Edge Pair** ($1 \text{—} 2$ with maps $\mathcal{F}_{1 \trianglelefteq e} = +1, \mathcal{F}_{2 \trianglelefteq e} = -1$):
   - Coboundary $(\delta x)_e = x_1 - (-x_2) = x_1 + x_2$, so $\delta = \begin{pmatrix} 1 & 1 \end{pmatrix}$ and $L_{\mathcal{F}} = \delta^T \delta = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$.
   - Eigenvalues: $\lambda_1 = 0$ (eigenvector $(1, -1)^T$, anti-aligned equilibrium $x_1 = -x_2$!), $\lambda_2 = 2$.
2. **Frustrated Triangle** ($e_{12}$ has $(+1, +1)$, $e_{23}$ has $(+1, +1)$, $e_{13}$ has $(+1, -1)$):
   - Coboundary matrix $\delta = \begin{pmatrix} 1 & -1 & 0 \\ 0 & 1 & -1 \\ 1 & 0 & 1 \end{pmatrix}$ ($\det \delta = 1(1 - 0) + 1(0 + 1) = 2 \neq 0$).
   - Sheaf Laplacian: $L_{\mathcal{F}} = \delta^T \delta = \begin{pmatrix} 2 & -1 & 1 \\ -1 & 2 & -1 \\ 1 & -1 & 2 \end{pmatrix}$.
   - Because $\det(\delta) = 2 \neq 0$, $\ker(L_{\mathcal{F}}) = H^0(G; \mathcal{F}) = \{0\}$! No non-zero consistent global assignment exists (a discrete holonomy obstruction around the cycle!).

---

## 5. Complexity Comparison Table

| Architecture / Mathematical Tool | Symmetry / Domain | Complexity per Layer | Key Strength |
| :--- | :--- | :--- | :--- |
| **Spectral / Spatial GNN (GCN, MPNN)** | $S_n$ permutation equivariant | $O(\lvert E \rvert d + \lvert V \rvert d^2)$ | Fast; suffers over-smoothing on heterophily |
| **Neural Sheaf Diffusion (NSD)** | Learned $O(d)$ or $GL(d)$ stalks | $O(\lvert E \rvert d^2)$ (or $O(\lvert E \rvert d)$ diag) | Prevents over-smoothing; models heterophily |
| **$\text{SE}(3)$-Equivariant Nets (EGNN, TFN)** | 3D rotations & translations | $O(\lvert E \rvert L_{\max}^2)$ (harmonics) | Exact 3D physical invariance (AlphaFold, docking) |
| **Mapper Topological Skeleton** | Arbitrary high-dim point clouds | $O(n \log n)$ + clustering | Compresses point clouds into nerve graphs |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Symmetry Breaking in Non-Equivariant Coordinates**: Feeding raw 3D Cartesian coordinates $(x_i, y_i, z_i)$ into a standard MLP violates $\text{SE}(3)$ invariance: rotating a protein by $45^\circ$ alters predictions unpredictably unless layers operate strictly on invariant pairwise distances $\|x_i - x_j\|_2$ or spherical harmonic irreps.
2. **Over-Smoothing vs. Over-Squashing**: Even when orthogonal sheaves cure over-smoothing, tree-like bottlenecks with small Cheeger constant cause **over-squashing** (exponentially many distant messages compressed through one bridge edge, bounded by Jacobian sensitivity $\propto (\tilde{A}^k)_{uv}$).
3. **Python Implementation Walkthrough ([`geometry_and_tda.py`](../geometry_and_tda.py))**:
   - Inspect simplicial boundary operators, Vietoris–Rips complexes, and discrete Laplacian / optimal transport building blocks in [`geometry_and_tda.py`](../geometry_and_tda.py).

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`mathematical-foundations`](../../../../00-prerequisites/mathematical-foundations/README.md) | [`topological-data-analysis-and-persistence`](../02-topological-data-analysis-and-persistence/README.md).
- **Verified References**: Hansen & Ghrist (2019, *SIAM J. Appl. Math.* — Toward a Spectral Theory of Cellular Sheaves); Bronstein et al. (2021, *Geometric Deep Learning*); Bodnar et al. (2022, *NeurIPS*).
- **Mastery Check**:
  - [ ] Prove $\langle x, L_{\mathcal{F}} x \rangle = \|\delta x\|_2^2 \ge 0$ and show $\ker(L_{\mathcal{F}}) = H^0(G; \mathcal{F})$.
  - [ ] Construct a 3-node cellular sheaf with non-trivial holonomy where $H^0(G; \mathcal{F}) = \{0\}$.
  - [ ] Explain why scalar graph diffusion causes over-smoothing while orthogonal sheaf restriction maps preserve feature separation.
  - [ ] Walk through the 4 steps of the Mapper algorithm (filter, cover, pull-back clustering, nerve).
