# Sub-Branch 05.3 — Optimal Transport and Wasserstein Spaces

> **Parent Branch**: [Continuous Optimization and Manifolds](../README.md)  
> **Companion Module**: [`continuous_optimization_and_info_geometry.py`](../continuous_optimization_and_info_geometry.py) (`Sinkhorn` also in [`geometry_and_tda.py`](../../09-computational-geometry-and-tda/geometry_and_tda.py))  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Suppose you compare two sharp distributions: a spike at $x = 0$ ($\delta_0$) and a spike at $x = \varepsilon$ ($\delta_\varepsilon$). Total Variation distance says they are maximally far apart ($1.0$), and KL divergence blows up to $+\infty$ regardless of whether $\varepsilon = 0.001$ or $\varepsilon = 1{,}000$! Neither metric knows that $0.001$ is geometrically close to $0$.

**Optimal Transport (OT)** measures the minimum physical work required to morph one probability pile $\mu$ into another pile $\nu$, weighted by ground distance $c(x, y)$. This induces the **Wasserstein metric** $W_p(\mu, \nu)$, which shifts smoothly ($W_1(\delta_0, \delta_\varepsilon) = \varepsilon$) even when supports are disjoint—and Cuturi's **entropic Sinkhorn scaling** reduces exact $O(n^3)$ transportation LPs to simple GPU-friendly matrix multiplications converging geometrically in $O(\log(1/\varepsilon))$ steps!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\mu \in \Delta_n,\, \nu \in \Delta_m$ | Discrete probability vectors ($\sum_i \mu_i = \sum_j \nu_j = 1$, $\mu, \nu \ge 0$). |
| $C \in \mathbb{R}_{\ge 0}^{n \times m}$ | Ground cost matrix ($C_{ij} = d(x_i, y_j)^p$ for $p$-Wasserstein $W_p^p$). |
| $U(\mu, \nu)$ | Transportation polytope $\{ P \in \mathbb{R}_{\ge 0}^{n \times m} : P \mathbf{1}_m = \mu, \; P^T \mathbf{1}_n = \nu \}$. |
| $W_p(\mu, \nu)$ | $p$-Wasserstein distance: $\big(\min_{P \in U(\mu, \nu)} \langle P, C \rangle\big)^{1/p}$ with $C_{ij} = d(x_i, y_j)^p$. |
| $H(P) = -\sum_{i,j} P_{ij} \ln P_{ij}$ | Shannon entropy of coupling matrix $P$; entropic penalty $-\gamma H(P)$ ($\gamma > 0$). |
| $K = \exp(-C / \gamma)$ | Entrywise Gibbs kernel $K_{ij} = e^{-C_{ij}/\gamma} > 0$ used in Sinkhorn–Knopp scaling. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Kantorovich Duality & Structure of Entropic Sinkhorn Solution
**Theorem 3.1 (Kantorovich LP Duality & Cuturi 2013 Scaling Structure).**
1. *(LP Duality)*: For discrete $(\mu, \nu, C)$, $\min_{P \in U(\mu, \nu)} \langle P, C \rangle = \max_{\phi \in \mathbb{R}^n, \psi \in \mathbb{R}^m} \{ \langle \mu, \phi \rangle + \langle \nu, \psi \rangle : \phi_i + \psi_j \le C_{ij} \}$.
2. *(Entropic Solution)*: For $\gamma > 0$, the unique strictly convex minimizer $P^*$ of $\min_{P \in U(\mu, \nu)} \langle P, C \rangle - \gamma H(P)$ takes the exact diagonal-scaling form $P^* = \operatorname{diag}(u) K \operatorname{diag}(v)$ for $u \in \mathbb{R}_{>0}^n, v \in \mathbb{R}_{>0}^m$.

*Proof (Step-by-Step via KKT Conditions).*
1. Form the Lagrangian with dual potentials $\alpha \in \mathbb{R}^n$ (for $P \mathbf{1} = \mu$) and $\beta \in \mathbb{R}^m$ (for $P^T \mathbf{1} = \nu$):
   $$\mathcal{L}(P, \alpha, \beta) = \sum_{i,j} P_{ij} C_{ij} + \gamma \sum_{i,j} P_{ij} \ln P_{ij} - \sum_i \alpha_i \Big(\sum_j P_{ij} - \mu_i\Big) - \sum_j \beta_j \Big(\sum_i P_{ij} - \nu_j\Big).$$
2. Setting $\frac{\partial \mathcal{L}}{\partial P_{ij}} = C_{ij} + \gamma(1 + \ln P_{ij}) - \alpha_i - \beta_j = 0$ (since $P_{ij} \ln P_{ij}$ has infinite negative slope as $P_{ij} \to 0^+$, the optimum lies strictly in $P_{ij} > 0$ whenever $\mu_i, \nu_j > 0$!):
   $$P_{ij}^* = \exp\!\left(\frac{\alpha_i}{\gamma} - \frac{1}{2}\right) \exp\!\left(-\frac{C_{ij}}{\gamma}\right) \exp\!\left(\frac{\beta_j}{\gamma} - \frac{1}{2}\right) = u_i K_{ij} v_j.$$
3. Defining $u_i = \exp(\alpha_i/\gamma - 1/2) > 0$ and $v_j = \exp(\beta_j/\gamma - 1/2) > 0$, enforcing the marginal constraints $P^* \mathbf{1} = \mu$ and $(P^*)^T \mathbf{1} = \nu$ yields the fixed-point equations $u = \mu \oslash (K v)$ and $v = \nu \oslash (K^T u)$ — exactly **Sinkhorn's alternating Bregman projections**! Because $K > 0$, Birkhoff's contraction theorem guarantees linear (geometric) convergence in the Hilbert projective metric! $\blacksquare$

### B. Kantorovich–Rubinstein Duality for $W_1$
When $C_{ij} = d(x_i, y_j)$ is a metric, any dual pair $(\phi, \psi)$ maximizing $\langle \mu, \phi \rangle + \langle \nu, \psi \rangle$ satisfies $\psi_j \le \min_i (d(x_i, y_j) - \phi_i) \triangleq \phi^c(y_j)$. Taking the $c$-transform $\phi^c$ twice shows optimal $\phi$ can be replaced by a $1$-Lipschitz potential ($|\phi(x) - \phi(y)| \le d(x, y)$) with $\psi = -\phi$, proving:
$$W_1(\mu, \nu) = \sup_{\|\phi\|_{\text{Lip}} \le 1} \big(\mathbb{E}_{X \sim \mu}[\phi(X)] - \mathbb{E}_{Y \sim \nu}[\phi(Y)]\big).$$

---

## 4. Worked Numerical Trace

1. **Metric Sensitivity Gap ($\delta_0$ vs. $\delta_\varepsilon$)**:
   For point masses at $0$ and $\varepsilon = 0.01$ on $\mathbb{R}$: $\operatorname{TV}(\delta_0, \delta_\varepsilon) = 1$, $D_{\text{KL}}(\delta_0 \parallel \delta_\varepsilon) = +\infty$, yet $W_1(\delta_0, \delta_\varepsilon) = |0 - 0.01| = \mathbf{0.01}$ (smooth gradient $\nabla_\varepsilon W_1 = 1$!).
2. **Exact Sinkhorn Iteration Trace ($n = m = 2$)**:
   Let $\mu = (0.5, 0.5)^T$, $\nu = (0.5, 0.5)^T$, cost $C = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, and regularization $\gamma = 1.0$:
   - Exact unregularized OT ($W_1$): identity coupling $P^{\text{exact}} = \begin{pmatrix} 0.5 & 0 \\ 0 & 0.5 \end{pmatrix}$, cost $= 0$.
   - Gibbs kernel: $K = \begin{pmatrix} 1 & e^{-1} \\ e^{-1} & 1 \end{pmatrix} \approx \begin{pmatrix} 1 & 0.3679 \\ 0.3679 & 1 \end{pmatrix}$.
   - Initialize $v^{(0)} = (1, 1)^T$:
     - $K v^{(0)} = (1 + e^{-1}, 1 + e^{-1}) \approx (1.3679, 1.3679)^T$.
     - $u^{(1)} = \mu \oslash (K v^{(0)}) = (0.3655, 0.3655)^T$.
     - $K^T u^{(1)} = 0.3655 \cdot (1.3679, 1.3679) = (0.5, 0.5)^T \implies v^{(1)} = \nu \oslash (K^T u^{(1)}) = (1, 1)^T$!
   - Converged coupling at $\gamma = 1$: $P^* = \operatorname{diag}(u^{(1)}) K \operatorname{diag}(v^{(1)}) = \begin{pmatrix} 0.3655 & 0.1345 \\ 0.1345 & 0.3655 \end{pmatrix}$ (transport cost $0.2690$; shrinking $\gamma \to 0.1$ drops off-diagonal mass to $0.5 e^{-10} \approx 2.27 \times 10^{-5}$!).

---

## 5. Complexity Comparison Table

| OT Solver / Variant | Precision & Objective | Time Complexity ($n$ support points) | Practical Advantage |
| :--- | :--- | :--- | :--- |
| **Network Simplex / Hungarian** | Exact $W_p^p$ | $O(n^3 \log n)$ | Exact optimal coupling |
| **Sinkhorn–Knopp Scaling** | $\varepsilon$-approx OT ($-\gamma H(P)$) | $\tilde{O}(n^2 / \varepsilon^2)$ (GPU matvec) | Differentiable, massively parallel |
| **Log-Domain Stabilized Sinkhorn** | Small $\gamma \ll \max C_{ij}$ | $\tilde{O}(n^2 / \varepsilon^2)$ | Prevents $e^{-C_{ij}/\gamma}$ underflow |
| **1D Exact Wasserstein ($p \ge 1$)** | Exact quantile matching | $O(n \log n)$ (sort!) | $W_p^p(\mu, \nu) = \int_0^1 \lvert F_\mu^{-1}(t) - F_\nu^{-1}(t) \rvert^p dt$ |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Numerical Underflow in Naive Sinkhorn**: When $\gamma$ is small (e.g. $\gamma = 0.01$ with $C_{ij} = 1$), $K_{ij} = e^{-100} \approx 3.7 \times 10^{-44}$ underflows IEEE-754 floats to `0.0`, dividing `mu / 0` into `NaN`! Production solvers must compute updates in **log-space** using the `log-sum-exp` trick on dual potentials $(f, g) = (\gamma \ln u, \gamma \ln v)$.
2. **Entropic Bias ($W_{\gamma}(\mu, \mu) \neq 0$)**: Because Sinkhorn adds $-\gamma H(P)$, $W_\gamma(\mu, \mu) > 0$! Debiasing requires the **Sinkhorn Divergence** $S_\gamma(\mu, \nu) = W_\gamma(\mu, \nu) - \frac{1}{2}(W_\gamma(\mu, \mu) + W_\gamma(\nu, \nu)) \ge 0$.
3. **Python Implementation Walkthrough**:
   - `SinkhornOptimalTransport` in [`geometry_and_tda.py`](../../09-computational-geometry-and-tda/geometry_and_tda.py) and optimization primitives in [`continuous_optimization_and_info_geometry.py`](../continuous_optimization_and_info_geometry.py).

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`network-flows`](../../../../01-core-tda/network-flows/README.md) | [`topological-data-analysis-and-persistence`](../../09-computational-geometry-and-tda/02-topological-data-analysis-and-persistence/README.md).
- **Verified References**: Cuturi (2013, *NeurIPS* — Sinkhorn Distances); Peyré & Cuturi (2019, *Computational Optimal Transport*).
- **Mastery Check**:
  - [ ] Derive $P_{ij}^* = u_i e^{-C_{ij}/\gamma} v_j$ from the KKT stationarity condition of entropy-regularized OT.
  - [ ] Prove Kantorovich–Rubinstein duality for $W_1$ using $1$-Lipschitz potentials.
  - [ ] Execute 2 Sinkhorn scaling steps on a $2 \times 2$ matrix and verify marginal preservation.
  - [ ] Explain why log-domain `log-sum-exp` stabilization and Sinkhorn Divergence debiasing are necessary in practice.
