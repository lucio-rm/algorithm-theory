# Sub-Branch 15.3 — Laplacian Systems and Spectral Graph Sparsification

> **Parent Treatise**: [Branch 15 Monograph](../../15-randomized-numerical-linear-algebra.md) | [Branch Folder](../README.md)  
> **Companion Modules**: [`randomized_nla.py`](../randomized_nla.py) (`jacobi_symmetric_eigen`, `qr_decomposition`) | [`randomized_linear_algebra.py`](../randomized_linear_algebra.py)  
> **Stage 02 & Frontier Links**: [`dynamic-and-nearly-linear-flows`](../../../../02-advanced-tda/dynamic-and-nearly-linear-flows/README.md) | [`spectral-graph-theory-and-geometric-layouts.md`](../../../other-fields/spectral-graph-theory-and-geometric-layouts.md)

---

## 1. Plain-Language Intuition

Dense graphs with $m \sim n^2$ edges turn linear solves $L_G x = b$ into an $O(n^3)$ Cholesky or $O(mn)$ unpreconditioned iterative bottleneck. Yet an edge connecting two vertices already linked by dozens of parallel high-conductance paths barely affects electrical energy across *any* potential vector $x$. **Spectral graph sparsification** constructs a reweighted sparse subgraph $H$ having only $O(n \log n / \varepsilon^2)$ edges such that $x^T L_H x$ remains within $(1 \pm \varepsilon)$ of $x^T L_G x$ for *every* $x \in \mathbb{R}^n$ simultaneously. Unlike combinatorial cut sparsifiers, spectral sparsifiers preserve eigenvalues, condition numbers, electrical resistance distances, and linear-system preconditioners.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $G = (V, E, w)$ | Connected undirected weighted graph with $|V| = n$, $|E| = m$, edge weights $w_e > 0$. |
| $B \in \mathbb{R}^{m \times n},\; W = \operatorname{diag}(w_e)$ | Edge-vertex incidence matrix (row $b_e = \mathbf{e}_u - \mathbf{e}_v$ for $e = \{u,v\}$) and positive weight matrix. |
| $L_G = B^T W B = D_G - A_G$ | Symmetric positive-semidefinite graph Laplacian satisfying $x^T L_G x = \sum_{(u,v) \in E} w_{uv}(x_u - x_v)^2 \ge 0$, $\ker(L_G) = \operatorname{span}(\mathbf{1})$. |
| $L_G^\dagger$ | Moore–Penrose pseudoinverse of $L_G$, inverting $L_G$ orthogonally on $\mathbf{1}^\perp$. |
| $R_{\text{eff}}(e) = b_e^T L_G^\dagger b_e$ | Electrical effective resistance between endpoints of $e$ when each edge has resistance $1/w_e$. |
| $\preceq$ | Loewner order: $A \preceq B \iff x^T A x \le x^T B x$ for all $x \in \mathbb{R}^n$. |

- **SDD Linear Solve**: Compute $\tilde{x}$ solving $M x = b$ for symmetric diagonally dominant ($M_{ii} \ge \sum_{j \neq i} |M_{ij}|$) matrices within energy error $\|x^* - \tilde{x}\|_M \le \varepsilon \|x^*\|_M$ (reducible in $O(m)$ time to Laplacian solves $L_G y = \tilde{b}$).
- **$\varepsilon$-Spectral Sparsifier**: Construct $H = (V, E', w')$ ($E' \subseteq E$, $|E'| = O(n \log n / \varepsilon^2)$) satisfying:
  $$(1-\varepsilon) L_G \preceq L_H \preceq (1+\varepsilon) L_G.$$

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Foster's Theorem & Leverage-Score Equivalence
1. Define $\Pi_L = W^{1/2} B L_G^\dagger B^T W^{1/2} \in \mathbb{R}^{m \times m}$. Using $B^T W B = L_G$ and the pseudoinverse identity $L_G^\dagger L_G L_G^\dagger = L_G^\dagger$:
   $$\Pi_L^2 = W^{1/2} B (L_G^\dagger L_G L_G^\dagger) B^T W^{1/2} = \Pi_L.$$
2. Any symmetric idempotent matrix is an orthogonal projector, so its trace equals its rank: $\operatorname{tr}(\Pi_L) = \operatorname{rank}(W^{1/2} B) = n - 1$ for connected $G$.
3. Meanwhile, its $e$-th diagonal entry is $(\Pi_L)_{ee} = w_e b_e^T L_G^\dagger b_e = w_e R_{\text{eff}}(e)$, proving **Foster's Theorem**:
   $$\sum_{e \in E} w_e R_{\text{eff}}(e) = n - 1.$$
   Thus $w_e R_{\text{eff}}(e)$ equals the exact **statistical leverage score** of edge $e$ in the incidence matrix $W^{1/2} B$.

### B. Effective-Resistance Sampling & Matrix Chernoff (Spielman–Srivastava Mechanism)
1. Sample $q = \lceil C n \ln n / \varepsilon^2 \rceil$ edges i.i.d. with probability $p_e = \frac{w_e R_{\text{eff}}(e)}{n-1}$ and add weight $\frac{w_e}{q p_e} = \frac{n-1}{q R_{\text{eff}}(e)}$ on each draw.
2. Transform each draw into $Y_j = \frac{1}{q}\frac{w_{e_j}}{p_{e_j}} (L_G^\dagger)^{1/2} b_{e_j} b_{e_j}^T (L_G^\dagger)^{1/2}$, so $L_H = L_G^{1/2} \big(\sum_{j=1}^q Y_j\big) L_G^{1/2}$. By design, $\mathbb{E}[\sum_{j=1}^q Y_j] = I_{\mathbf{1}^\perp}$ and **every** sample has uniformly bounded spectral norm:
   $$\|Y_j\|_2 = \frac{1}{q}\frac{w_{e_j}}{p_{e_j}} b_{e_j}^T L_G^\dagger b_{e_j} = \frac{n-1}{q} \qquad \text{(independent of edge-weight dynamic range)}.$$
3. Applying the Matrix Chernoff inequality forces all eigenvalues of $\sum_{j=1}^q Y_j$ on $\mathbf{1}^\perp$ into $[1-\varepsilon, 1+\varepsilon]$ once $q = \Theta(\varepsilon^{-2} n \ln n)$, giving $(1-\varepsilon) L_G \preceq L_H \preceq (1+\varepsilon) L_G$. Via JL projection $Z = \Pi W^{1/2} B L_G^\dagger$, all $m$ resistances are estimated within $(1\pm 1/2)$ using just $O(\log n)$ SDD solves inside the **Spielman–Teng** recursive preconditioning hierarchy.

---

## 4. Worked Numerical Trace

Consider unweighted $K_4$ ($n = 4, m = 6, w_e = 1$):
1. **Exact Pseudoinverse**: $L_{K_4} = 4I_4 - \mathbf{1}\mathbf{1}^T$ has spectrum $\{0, 4, 4, 4\}$, hence $L_{K_4}^\dagger = \frac{1}{4}(I_4 - \frac{1}{4}\mathbf{1}\mathbf{1}^T)$.
2. **Effective Resistances**: For every edge $e = \{u, v\}$, $b_e = \mathbf{e}_u - \mathbf{e}_v \perp \mathbf{1}$, so $R_{\text{eff}}(e) = \frac{1}{4}\|b_e\|_2^2 = \frac{2}{4} = \frac{1}{2}$, yielding sampling probability $p_e = \frac{1/2}{3} = \frac{1}{6}$ and Foster sum $\sum_{e=1}^6 1 \cdot \frac{1}{2} = 3 = n - 1$.
3. **Energy Check on Reweighted Cycle**: Dropping opposite edges $\{0, 2\}$ and $\{1, 3\}$ leaves $4$-cycle $C_4$; reweighting remaining edges by $m / |E'| = 6 / 4 = 3/2$ gives $H = \frac{3}{2} C_4$. On $x = (1, 0, -1, 0)^T$: $x^T L_{K_4} x = 1 + 1 + 4 + 1 + 1 = 8$ vs $x^T L_H x = \frac{3}{2}(1+1+1+1) = 6$, while on $y = (1, 1, -1, -1)^T$: $y^T L_{K_4} y = 16$ vs $y^T L_H y = 12$—illustrating why expander-grade oversampling ($q = \Theta(\varepsilon^{-2} n \ln n)$ with random edge reuse) is necessary for tight $(1\pm\varepsilon)$ bounds.
4. **Comparison Against Path Graph $P_4$**: In a $4$-vertex path ($m = 3$ unit edges), every edge is a bridge carrying unit current between separated subtrees, so $R_{\text{eff}}(e) = 1$ for all $3$ edges, sampling probabilities are $p_e = \frac{1}{3}$, and Foster's sum again equals $3 = n - 1$, ensuring bridge edges receive maximal protective sampling weight.
5. **SDD-to-Laplacian Double Cover Numerical Example**: Take $M = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$ (note the *positive* off-diagonal $+1$ violates standard negative off-diagonal Laplacian signs):
   - Split vertices into $\{1^+, 1^-, 2^+, 2^-, 0\}$ (grounded node $0$).
   - Positive entry $M_{12} = +1$ creates cross-edges $(1^+, 2^-)$ and $(1^-, 2^+)$ of weight $1$.
   - Diagonal excesses $3 - 1 = 2$ and $2 - 1 = 1$ wire $(1^\pm, 0)$ with weight $2$ and $(2^\pm, 0)$ with weight $1$.
   - Evaluating quadratic form at antisymmetric potentials $(x_1, -x_1, x_2, -x_2, 0)$ yields:
     $$(x_1 + x_2)^2 + (-x_1 - x_2)^2 + 2(2x_1^2) + 2(x_2^2) = 2(3x_1^2 + 2x_1 x_2 + 2x_2^2) = 2 x^T M x,$$
     converting any SDD system into a pure positive-edge-weight graph Laplacian solve.
6. **Preconditioned Speedup Numerics**: On an $n = 10^4$-node planar grid graph with weight dynamic range $10^6$, unpreconditioned CG hits $\kappa(L_G) \sim 10^{10}$ requiring $\sim 10^5$ iterations, whereas a low-stretch tree + spectral sparsifier drops effective condition number to $O(\operatorname{polylog} n)$, solving to $10^{-8}$ relative error in dozens of iterations.

---

## 5. Algorithm Construction & Complexity Comparison Table

### Spielman–Teng / Spielman–Srivastava Bootstrap Pipeline
1. **SDD-to-Laplacian Double Cover**: Given an $n \times n$ SDD system $M x = b$, split each vertex $i$ into $\{i^+, i^-\}$: negative off-diagonals $M_{ij} < 0$ wire $(i^+, j^+)$ and $(i^-, j^-)$, positive off-diagonals $M_{ij} > 0$ wire $(i^+, j^-)$ and $(i^-, j^+)$, and excess diagonal mass attaches to a grounded auxiliary vertex, yielding a pure graph Laplacian solve in $O(m)$ preprocessing.
2. **JL Effective-Resistance Oracle**: Rather than inverting $L_G$ directly ($O(n^3)$), compute $\tilde{R}_{\text{eff}}(e) = \|Z b_e\|_2^2$ where $Z = \Pi W^{1/2} B L_G^\dagger$ uses $k = O(\log n)$ Gaussian/Rademacher rows—costing only $O(\log n)$ approximate Laplacian solves.
3. **Recursive Preconditioned Chain**: Build a decreasing sequence of spectral sparsifiers and ultra-sparsifiers $G = G_0, G_1, \dots, G_d$ linked by low-stretch spanning trees, preconditioning Conjugate Gradient down to $O(m \operatorname{polylog}(n) \ln(1/\varepsilon))$ total time.

| Method | Solve Time for $L_G x = b$ ($\varepsilon$-energy accuracy) | Sparsifier Edge Count $|E'|$ | Deterministic vs Randomized |
| :--- | :--- | :--- | :--- |
| **Exact Cholesky / Gaussian Elim.** | $O(n^3)$ general ($O(n^{1.5})$ planar) | Fill-in up to $O(n^2)$ | Deterministic |
| **Unpreconditioned CG** | $O\big(m \sqrt{\kappa(L_G)} \ln(1/\varepsilon)\big)$ | Full graph ($m$ edges) | Deterministic |
| **Spielman–Teng SDD Solver** | $O\big(m \operatorname{polylog}(n) \ln(1/\varepsilon)\big)$ | $O(n \log n / \varepsilon^2)$ | Randomized |
| **Linear-Size Sparsifier (BSS)** | N/A (subsequent nearly-linear algorithms exist) | **$O(n / \varepsilon^2)$** (removes $\log n$) | Deterministic |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Uniform Edge Sampling on Weighted Barbell Graphs**: If a single bridge edge $e^*$ joins two dense cliques, uniform sampling drops $e^*$ with probability $1 - q/m$, disconnecting $H$ ($\lambda_2(L_H) = 0$, infinite distortion). Effective-resistance sampling sets $w_{e^*} R_{\text{eff}}(e^*) = 1$ (maximum leverage), protecting every cut bridge.
2. **Cut Sparsifiers vs Spectral Sparsifiers**: Preserving all $\{0,1\}^n$ cuts does not prevent unbounded distortion on smooth oscillatory vectors $x \in \mathbb{R}^n$ along cycles or paths.
3. **Conditioning & Pseudoinverse Nullspace**: Inverting $L_G$ directly fails because $L_G \mathbf{1} = 0$; numerical implementations work orthogonally on $\mathbf{1}^\perp$ or shift by rank-1 projection.
4. **Python Implementation Walkthrough**: Use [`jacobi_symmetric_eigen`](../randomized_nla.py) and [`qr_decomposition`](../randomized_nla.py) to verify $x^T L_G x \ge 0$, inspect eigenvalue ratios $\lambda_i(L_H)/\lambda_i(L_G) \in [1-\varepsilon, 1+\varepsilon]$, and verify Foster's identity $\sum_e w_e R_{\text{eff}}(e) = n - 1$ numerically on test graphs.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Related Frontier**: [`modern-graph-and-flow-algorithms.md`](../../../../04-research-frontier/research-areas/modern-graph-and-flow-algorithms.md) | Branch 19 (`03-interior-point-methods-and-primal-dual-flows`).
- **Verified References**: Spielman & Teng (2014 / STOC 2004, DOI `10.1137/090771430`); Spielman (2019, *Spectral and Algebraic Graph Theory*); Chen et al. (2025, DOI `10.1145/3728631`).
- **Mastery Check**:
  - [ ] Prove $\Pi_L = W^{1/2} B L_G^\dagger B^T W^{1/2}$ is an orthogonal projector and derive Foster's Theorem from $\operatorname{tr}(\Pi_L) = \operatorname{rank}(\Pi_L)$.
  - [ ] Show why sampling with $p_e = w_e R_{\text{eff}}(e)/(n-1)$ uniformly bounds every sampled rank-1 matrix norm $\|Y_j\|_2 = (n-1)/q$.
  - [ ] Explain how $O(\log n)$ JL columns estimate all $m$ effective resistances without forming $L_G^\dagger$ explicitly.
  - [ ] Distinguish between $(1\pm\varepsilon)$ cut sparsifiers and Loewner spectral sparsifiers $(1-\varepsilon)L_G \preceq L_H \preceq (1+\varepsilon)L_G$.
