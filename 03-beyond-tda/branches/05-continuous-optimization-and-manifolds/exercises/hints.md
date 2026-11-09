# Continuous Optimization and Manifolds — Pedagogical Hints (`hints.md`)

**Branch**: `03-beyond-tda/branches/05-continuous-optimization-and-manifolds`  
**Problem Set**: [`problems.md`](problems.md)  
**Instructions**: Attempt problems independently first. If stuck, consult Tier 1 for conceptual direction. If still stuck, consult Tier 2 for structural decomposition. Use Tier 3 only when you need algebraic or algorithmic specifics.

---

## Hints for Exercise 1: Gradient Descent on Strongly Convex Quadratics
- **Tier 1 (Conceptual Clue)**: The Hessian of a quadratic function $f(x) = \frac{1}{2} x^T A x - b^T x$ is the constant symmetric matrix $A$. The gradient is $\nabla f(x) = A x - b$.
- **Tier 2 (Structural / Decomposition Clue)**: With $b = 0$, the optimum is $x^* = 0$. The update rule is $x_{k+1} = x_k - \eta A x_k = (I - \eta A) x_k$. The eigenvalues of $I - \eta A$ are $1 - \eta \lambda_i(A)$.
- **Tier 3 (Algorithmic / Analytical Clue)**: Here $\lambda_1 = 10$ and $\lambda_2 = 2$, so $L = 10, \mu = 2$, condition number $\kappa = 10/2 = 5$. With $\eta = 1/L = 0.1$, the eigenvalues are $1 - 0.1(10) = 0$ and $1 - 0.1(2) = 0.8$. The spectral radius is $0.8 = 1 - \mu/L$.

---

## Hints for Exercise 2: Nesterov Accelerated Gradient Descent & Lyapunov Monotonicity
- **Tier 1 (Conceptual Clue)**: Accelerated gradient methods achieve $O(1/k^2)$ convergence by maintaining an auxiliary extrapolation sequence $y_k$ that carries momentum from previous steps.
- **Tier 2 (Structural / Decomposition Clue)**: The sequence of momentum parameters $t_k$ satisfies $t_{k+1}^2 - t_{k+1} = t_k^2$. The discrete Lyapunov function combines objective suboptimality with distance from an anchor point $z_k$ to the optimum $x^*$.
- **Tier 3 (Algorithmic / Analytical Clue)**: In `continuous_optimization_and_info_geometry.py`, `NesterovAcceleratedGradient` tracks $E_k = t_k^2 (f(x_k) - f(x^*)) + \frac{L}{2} \|z_k - x^*\|_2^2$. By convexity and $L$-smoothness, the difference $E_{k+1} - E_k \le 0$ at every step.

---

## Hints for Exercise 3: Bregman Entropic Mirror Descent on the Probability Simplex
- **Tier 1 (Conceptual Clue)**: Euclidean projection onto the simplex requires expensive sorting or root-finding. Entropic mirror descent replaces Euclidean distance with the KL-divergence, leading to closed-form exponential updates.
- **Tier 2 (Structural / Decomposition Clue)**: The Bregman divergence of $\psi(x) = \sum_i x_i \ln x_i$ is $D_\psi(x, y) = \psi(x) - \psi(y) - \langle \nabla \psi(y), x - y \rangle = \sum_i x_i \ln(x_i / y_i)$.
- **Tier 3 (Algorithmic / Analytical Clue)**: Solving $\min_{x \in \Delta_n} \sum_i [\eta \nabla_i f(x_k) x_i + x_i \ln(x_i / x_{k, i})]$ with Lagrange multiplier for $\sum_i x_i = 1$ yields $x_i \propto x_{k, i} e^{-\eta \nabla_i f(x_k)}$.

---

## Hints for Exercise 4: Frank-Wolfe Conditional Gradient & Duality Gap Certificate
- **Tier 1 (Conceptual Clue)**: Frank-Wolfe avoids projections by solving a linear problem over the constraint set at each iteration: $\min_{s \in \mathcal{C}} \langle \nabla f(x_k), s \rangle$.
- **Tier 2 (Structural / Decomposition Clue)**: Over the probability simplex, minimizing a linear function $\langle c, s \rangle$ simply picks the vertex corresponding to the minimum component of $c$: $s = e_{i^*}$ where $i^* = \operatorname{argmin}_i c_i$.
- **Tier 3 (Algorithmic / Analytical Clue)**: By convexity, $f(x^*) \ge f(x) + \langle \nabla f(x), x^* - x \rangle$. Since $x^* \in \mathcal{C}$, $\langle \nabla f(x), x^* - x \rangle \ge \min_{s \in \mathcal{C}} \langle \nabla f(x), s - x \rangle = -g(x)$. Rearranging yields $g(x) \ge f(x) - f(x^*)$.

---

## Hints for Exercise 5: Amari's Natural Gradient Descent on Gaussian Statistical Manifolds
- **Tier 1 (Conceptual Clue)**: The Euclidean gradient $\nabla_\theta \mathcal{L}$ depends on the arbitrary choice of coordinate system. Amari's natural gradient pre-multiplies by the inverse Fisher information matrix: $\widetilde{\nabla} \mathcal{L} = G(\theta)^{-1} \nabla \mathcal{L}$.
- **Tier 2 (Structural / Decomposition Clue)**: For a univariate Gaussian $\mathcal{N}(\mu, v)$, the log-likelihood is $-\frac{1}{2} \ln(2\pi v) - \frac{(x - \mu)^2}{2v}$. Taking partial derivatives with respect to $\mu$ and $v$ and computing expectations gives $G_{\mu\mu} = 1/v$ and $G_{vv} = 1/(2v^2)$.
- **Tier 3 (Algorithmic / Analytical Clue)**: Notice that $G(\mu, v)^{-1} = \begin{pmatrix} v & 0 \\ 0 & 2v^2 \end{pmatrix}$. When variance $v$ is small, the Euclidean gradient on $\mu$ is huge while variance updates crawl. The natural gradient automatically rescales the steps, moving along the steepest descent direction in the intrinsic Riemannian geometry.

---

## Hints for Exercise 6: Self-Concordant Logarithmic Barrier Interior-Point LP Solver
- **Tier 1 (Conceptual Clue)**: Interior-point methods replace hard inequality constraints $Ax \le b$ with a smooth logarithmic barrier $\Phi(x) = -\sum_i \ln(s_i)$ where $s_i = b_i - a_i^T x > 0$ is the slack.
- **Tier 2 (Structural / Decomposition Clue)**: As parameter $t \to \infty$, the minimizer $x^*(t)$ of $t c^T x + \Phi(x)$ traces the central path, converging to the optimal LP vertex. The duality gap at parameter $t$ is exactly $m / t$.
- **Tier 3 (Algorithmic / Analytical Clue)**: Newton decrement $\lambda(x, t) = \sqrt{\nabla f_t(x)^T (\nabla^2 \Phi(x))^{-1} \nabla f_t(x)}$ measures the local quadratic proximity to the central path. Damping the step by $\frac{1}{1 + \lambda(x, t)}$ guarantees strict feasibility.

---

## Hints for Exercise 7: Global Convergence of Riemannian Optimization
- **Tier 1 (Conceptual Clue)**: Many matrix problems that are non-convex in Euclidean space become convex along geodesics on Riemannian manifolds (e.g. positive definite matrices with the metric $d(A, B) = \|\ln(A^{-1/2} B A^{-1/2})\|_F$).
- **Tier 2 (Structural / Decomposition Clue)**: Sinkhorn's algorithm alternately normalizes rows and columns of a positive matrix $M$. This corresponds to coordinate ascent on a strictly concave dual potential function over the manifold of diagonal scalings.
- **Tier 3 (Algorithmic / Analytical Clue)**: In your Python implementation, iteratively scale rows by $D_1^{-1} M$ so row sums equal 1, then scale columns by $M D_2^{-1}$ so column sums equal 1. Prove that the entropy increases at each iteration and the error $\|r - \mathbf{1}\| + \|c - \mathbf{1}\|$ decreases linearly.
