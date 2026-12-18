# Sub-Branch 05.2 — Riemannian and Information Geometry

> **Parent Branch**: [Continuous Optimization and Manifolds](../README.md)  
> **Companion Module**: [`continuous_optimization_and_info_geometry.py`](../continuous_optimization_and_info_geometry.py) (`NaturalGradientFisher`, `NaturalGradientComparison`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Standard gradient descent assumes the parameter space is flat Euclidean $\mathbb{R}^d$, where moving $x \mapsto x - \eta \nabla f(x)$ makes sense. Yet many problems live on curved geometric manifolds—3D rotation matrices $\text{SO}(3)$, orthonormal subspace frames (Stiefel/Grassmann manifolds), or families of probability distributions $p_\theta(x)$! On a sphere, subtracting a Euclidean gradient throws your iterate off the surface into thin air; in a probability family, a $0.1$ shift in $\mu$ means something totally different when $\sigma = 0.01$ versus $\sigma = 100$!

**Riemannian Optimization** replaces straight lines with tangent-space steps followed by smooth **retractions** back onto the manifold, while **Information Geometry** equips statistical manifolds with the **Fisher Information Metric**—turning KL divergence curvature into Amari's reparameterization-invariant **Natural Gradient**.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $(\mathcal{M}, g)$ | Smooth manifold $\mathcal{M}$ with Riemannian inner product $g_x : T_x \mathcal{M} \times T_x \mathcal{M} \to \mathbb{R}$. |
| $T_x \mathcal{M},\, \operatorname{grad} f(x)$ | Tangent space at $x$ and Riemannian gradient satisfying $g_x(\operatorname{grad} f(x), \xi) = D f(x)[\xi] \; \forall \xi \in T_x\mathcal{M}$. |
| $R_x : T_x \mathcal{M} \to \mathcal{M}$ | Retraction map satisfying $R_x(0) = x$ and $D R_x(0) = \operatorname{id}_{T_x\mathcal{M}}$. |
| $\text{St}(p, n)$ | Stiefel manifold $\{ X \in \mathbb{R}^{n \times p} : X^T X = I_p \}$ with $T_X \text{St} = \{ Z : X^T Z + Z^T X = 0 \}$. |
| $F(\theta) \in \mathbb{R}^{d \times d}$ | Fisher Information Matrix $\mathbb{E}_{x \sim p_\theta}[\nabla_\theta \ln p_\theta(x) \, \nabla_\theta \ln p_\theta(x)^T] \succeq 0$. |
| $\tilde{\nabla}_\theta \mathcal{L} = F(\theta)^{-1} \nabla_\theta \mathcal{L}$ | Amari's Natural Gradient vector on statistical manifold $\{p_\theta\}$. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Fisher Metric as the Second-Order Hessian of KL Divergence
**Theorem 3.1 (Amari, 1998).** *For any smooth parametric statistical family $\{p_\theta : \theta \in \Theta\}$, the Kullback–Leibler divergence admits the local quadratic expansion:*
$$D_{\text{KL}}(p_\theta \parallel p_{\theta + d\theta}) = \frac{1}{2} \, d\theta^T F(\theta) \, d\theta + O(\|d\theta\|_2^3),$$
*and consequently the steepest descent direction minimizing $\mathcal{L}(\theta + d\theta)$ subject to fixed information step $D_{\text{KL}}(p_\theta \parallel p_{\theta + d\theta}) \le \varepsilon$ is proportional to $F(\theta)^{-1} \nabla_\theta \mathcal{L}(\theta)$.*

*Proof (Step-by-Step).*
1. Expand $\ln p_{\theta + d\theta}(x)$ to second order in $d\theta$:
   $$\ln p_{\theta + d\theta}(x) - \ln p_\theta(x) = \nabla_\theta \ln p_\theta(x)^T d\theta + \frac{1}{2} d\theta^T \big(\nabla_\theta^2 \ln p_\theta(x)\big) d\theta + O(\|d\theta\|^3).$$
2. Take expectation over $x \sim p_\theta$ (remembering $D_{\text{KL}}(p_\theta \parallel p_{\theta + d\theta}) = -\mathbb{E}_{p_\theta}[\ln p_{\theta + d\theta} - \ln p_\theta]$):
   - First-order term vanishes identically because $\mathbb{E}_{p_\theta}[\nabla_\theta \ln p_\theta(x)] = \int \nabla_\theta p_\theta(x) \, dx = \nabla_\theta (1) = 0$!
   - For the second-order term, differentiating $\frac{\nabla p_\theta}{p_\theta}$ gives $\nabla_\theta^2 \ln p_\theta = \frac{\nabla_\theta^2 p_\theta}{p_\theta} - (\nabla_\theta \ln p_\theta)(\nabla_\theta \ln p_\theta)^T$. Taking $\mathbb{E}_{p_\theta}$ kills $\int \nabla_\theta^2 p_\theta \, dx = \nabla_\theta^2(1) = 0$, leaving $-\mathbb{E}_{p_\theta}[\nabla_\theta^2 \ln p_\theta] = F(\theta)$!
   - Thus $D_{\text{KL}}(p_\theta \parallel p_{\theta + d\theta}) = \frac{1}{2} d\theta^T F(\theta) d\theta + O(\|d\theta\|^3)$.
3. Forming the Lagrangian $\mathcal{L}(\theta) + \nabla_\theta \mathcal{L}(\theta)^T d\theta + \lambda\left(\frac{1}{2} d\theta^T F(\theta) d\theta - \varepsilon\right)$ and setting $\nabla_{d\theta} = 0$ yields $d\theta^* = -\frac{1}{\lambda} F(\theta)^{-1} \nabla_\theta \mathcal{L}(\theta)$! $\blacksquare$

### B. Reparameterization Invariance & Geodesic Convexity
Under any smooth invertible reparameterization $\phi = \psi(\theta)$ with Jacobian $J = \frac{\partial \phi}{\partial \theta}$, gradients transform covariantly ($\nabla_\theta = J^T \nabla_\phi$) while the Fisher metric transforms as $F_\theta = J^T F_\phi J$. Hence the Natural Gradient update $d\theta = -\eta F_\theta^{-1} \nabla_\theta = -\eta (J^T F_\phi J)^{-1} (J^T \nabla_\phi) = -\eta J^{-1} F_\phi^{-1} \nabla_\phi = J^{-1} d\phi$ produces the **exact same first-order distribution trajectory** regardless of coordinate system! Similarly, functions that are non-convex in Euclidean $\mathbb{R}^{n \times n}$ (e.g., Brascamp–Lieb constants, operator scaling, matrix geometric mean on the SPD cone) become **geodesically convex** along Riemannian geodesics $\gamma(t) = X^{1/2}(X^{-1/2} Y X^{-1/2})^t X^{1/2}$!

---

## 4. Worked Numerical Trace

Compute the **Fisher Information Matrix & Natural Gradient** for a 1D Gaussian family $p_\theta(x) = \mathcal{N}(\mu, \sigma^2)$ with $\theta = (\mu, \sigma)$:
1. Log-density: $\ln p_\theta(x) = -\ln \sigma - \frac{(x - \mu)^2}{2\sigma^2} - \frac{1}{2}\ln(2\pi)$.
2. Score vector: $\nabla_\theta \ln p_\theta(x) = \begin{pmatrix} \frac{x - \mu}{\sigma^2} \\ -\frac{1}{\sigma} + \frac{(x - \mu)^2}{\sigma^3} \end{pmatrix}$.
3. Expectations under $X \sim \mathcal{N}(\mu, \sigma^2)$ ($\mathbb{E}[(X-\mu)^2] = \sigma^2$, $\mathbb{E}[(X-\mu)^3] = 0$, $\mathbb{E}[(X-\mu)^4] = 3\sigma^4$):
   - $F_{\mu\mu} = \mathbb{E}\!\left[\frac{(X-\mu)^2}{\sigma^4}\right] = \frac{\sigma^2}{\sigma^4} = \frac{1}{\sigma^2}$,
   - $F_{\mu\sigma} = \mathbb{E}\!\left[\frac{X-\mu}{\sigma^2}\left(-\frac{1}{\sigma} + \frac{(X-\mu)^2}{\sigma^3}\right)\right] = 0$,
   - $F_{\sigma\sigma} = \mathbb{E}\!\left[\frac{1}{\sigma^2} - \frac{2(X-\mu)^2}{\sigma^4} + \frac{(X-\mu)^4}{\sigma^6}\right] = \frac{1 - 2 + 3}{\sigma^2} = \frac{2}{\sigma^2}$.
4. Thus $F(\mu, \sigma) = \begin{pmatrix} 1/\sigma^2 & 0 \\ 0 & 2/\sigma^2 \end{pmatrix}$ and $F(\mu, \sigma)^{-1} = \begin{pmatrix} \sigma^2 & 0 \\ 0 & \sigma^2 / 2 \end{pmatrix}$!
   Notice at $\sigma = 0.1$, Euclidean GD takes $100\times$ too-large steps relative to distribution geometry (overshooting the narrow peak), whereas Natural Gradient automatically scales $\Delta\mu \propto \sigma^2 \nabla_\mu \mathcal{L}$!

---

## 5. Complexity Comparison Table

| Geometric Setting / Optimizer | Metric / Manifold | Per-Step Cost | Key Advantage |
| :--- | :--- | :--- | :--- |
| **Stiefel RGD ($\text{St}(p, n)$)** | $X^T X = I_p$, QR/polar retraction | $O(n p^2)$ | Maintains exact orthogonality (PCA, spectral nets) |
| **SPD Cone Geodesic Opt.** | $g_X(U, V) = \operatorname{Tr}(X^{-1} U X^{-1} V)$ | $O(n^3)$ | Turns log-det / matrix scaling geodesically convex |
| **Exact Natural Gradient** | $F(\theta)^{-1} \nabla \mathcal{L}$ | $O(d^3)$ (or K-FAC / CG) | Coordinate invariant; eliminates flat Fisher plateaus |
| **TRPO / PPO (RL)** | KL-ball trust region | $O(d \cdot \text{CG iters})$ | Prevents catastrophic policy collapse |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Singular Fisher Information Matrix**: When a model has redundant parameters (e.g., overparameterized neural layers or collinear features), $F(\theta)$ becomes singular or ill-conditioned, blowing up $F(\theta)^{-1} \nabla \mathcal{L}$; practical solvers add Tikhonov damping $(F(\theta) + \lambda I)^{-1}$ or solve via truncated Conjugate Gradient (Hessian-free / Fisher-vector products).
2. **Invalid Retraction Order**: Using an un-projected update or a map failing $D R_x(0) = \operatorname{id}$ breaks first-order descent guarantees on curved manifolds.
3. **Python Implementation Walkthrough ([`continuous_optimization_and_info_geometry.py`](../continuous_optimization_and_info_geometry.py))**:
   - `NaturalGradientFisher`, `NaturalGradientComparison`: Demonstrates exact Fisher metric inversion and compares vanilla GD vs. Amari Natural Gradient convergence rates.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`first-order-and-interior-point`](../01-first-order-and-interior-point/README.md) | [`markov-decision-processes-and-rl`](../../13-cognitive-science-and-reinforcement-learning/01-markov-decision-processes-and-rl/README.md).
- **Verified References**: Amari (1998, *Neural Computation*); Boumal (2023, *An Introduction to Optimization on Smooth Manifolds*).
- **Mastery Check**:
  - [ ] Prove $D_{\text{KL}}(p_\theta \parallel p_{\theta + d\theta}) = \frac{1}{2} d\theta^T F(\theta) d\theta + O(\|d\theta\|^3)$ from the score identity $\mathbb{E}[\nabla \ln p_\theta] = 0$.
  - [ ] Compute the exact $2 \times 2$ Fisher Information Matrix of $\mathcal{N}(\mu, \sigma^2)$ and verify reparameterization invariance.
  - [ ] Derive the tangent space characterization $X^T Z + Z^T X = 0$ and QR retraction on the Stiefel manifold $\text{St}(p, n)$.
  - [ ] Explain why geodesic convexity on the SPD cone solves matrix scaling problems unreachable in Euclidean space.
