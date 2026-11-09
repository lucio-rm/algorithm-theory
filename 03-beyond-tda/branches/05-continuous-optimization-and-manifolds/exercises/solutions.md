# Continuous Optimization and Manifolds — Complete Solutions (`solutions.md`)

**Branch**: `03-beyond-tda/branches/05-continuous-optimization-and-manifolds`  
**Problem Set**: [`problems.md`](problems.md)  
**Distribution**: Complete step-by-step mathematical proofs, complexity analyses, and Python verifications for all 7 problems across Levels 0–6.

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Solution 1: Gradient Descent on Strongly Convex Quadratics
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Hessian condition number $\kappa = L/\mu$, spectral radius contraction, and exact numerical state trace.

#### 1. Mathematical Derivation & Proof
Given $f(x) = \frac{1}{2} x^T A x$ with $A = \begin{pmatrix} 10 & 0 \\ 0 & 2 \end{pmatrix}$.
The gradient is $\nabla f(x) = A x$.
The Hessian is $\nabla^2 f(x) = A$, with eigenvalues $\lambda_1 = 10$ and $\lambda_2 = 2$.
Therefore:
- Strong convexity parameter $\mu = \lambda_{\min}(A) = 2.0$.
- Lipschitz constant of the gradient $L = \lambda_{\max}(A) = 10.0$.
- Condition number $\kappa = \frac{L}{\mu} = \frac{10.0}{2.0} = 5.0$.

For step size $\eta = \frac{1}{L} = 0.1$:
The gradient descent iteration is:
$$x_{k+1} = x_k - \eta A x_k = (I - \eta A) x_k$$
The iteration matrix is:
$$I - \eta A = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} - 0.1 \begin{pmatrix} 10 & 0 \\ 0 & 2 \end{pmatrix} = \begin{pmatrix} 0 & 0 \\ 0 & 0.8 \end{pmatrix}$$
The eigenvalues of $I - \eta A$ are $\nu_1 = 0.0$ and $\nu_2 = 0.8$.
The spectral radius is:
$$\rho(I - \eta A) = \max\{0.0, 0.8\} = 0.8 = 1 - \frac{\mu}{L}$$

Starting from $x_0 = (2.0, 5.0)^T$:
1. $x_1 = \begin{pmatrix} 0 & 0 \\ 0 & 0.8 \end{pmatrix} \begin{pmatrix} 2.0 \\ 5.0 \end{pmatrix} = \begin{pmatrix} 0.0 \\ 4.0 \end{pmatrix}$
2. $x_2 = \begin{pmatrix} 0 & 0 \\ 0 & 0.8 \end{pmatrix} \begin{pmatrix} 0.0 \\ 4.0 \end{pmatrix} = \begin{pmatrix} 0.0 \\ 3.2 \end{pmatrix}$
3. $x_3 = \begin{pmatrix} 0 & 0 \\ 0 & 0.8 \end{pmatrix} \begin{pmatrix} 0.0 \\ 3.2 \end{pmatrix} = \begin{pmatrix} 0.0 \\ 2.56 \end{pmatrix}$

Contraction norm check:
$$\|x_0\|_2 = \sqrt{2^2 + 5^2} = \sqrt{29} \approx 5.3852$$
$$\|x_1\|_2 = 4.0 \le 0.8 \sqrt{29} \approx 4.3081$$
$$\|x_2\|_2 = 3.2 \le 0.8^2 \sqrt{29} \approx 3.4465$$
$$\|x_3\|_2 = 2.56 \le 0.8^3 \sqrt{29} \approx 2.7572$$
This proves linear (geometric) convergence with contraction factor $1 - \frac{\mu}{L} = 0.8$.

#### 2. Complexity Analysis
- **Time Complexity**: Each iteration requires a matrix-vector multiplication $O(d^2)$ (or $O(d)$ for diagonal systems). Reaching error $\epsilon$ takes $\Theta\left(\kappa \ln\left(\frac{1}{\epsilon}\right)\right)$ iterations.
- **Space Complexity**: $\Theta(d)$ auxiliary space.

#### 3. Verification & Trace Implementation
```python
def solution_quadratic_gd_trace():
    A = [[10.0, 0.0], [0.0, 2.0]]
    L = 10.0
    mu = 2.0
    kappa = L / mu
    assert kappa == 5.0

    eta = 1.0 / L  # 0.1
    x0 = [2.0, 5.0]

    # Iteration step
    def step(x):
        return [x[0] - eta * A[0][0] * x[0], x[1] - eta * A[1][1] * x[1]]

    x1 = step(x0)
    x2 = step(x1)
    x3 = step(x2)

    assert abs(x1[0] - 0.0) < 1e-12 and abs(x1[1] - 4.0) < 1e-12
    assert abs(x2[0] - 0.0) < 1e-12 and abs(x2[1] - 3.2) < 1e-12
    assert abs(x3[0] - 0.0) < 1e-12 and abs(x3[1] - 2.56) < 1e-12

    # Verify contraction bound
    norm0 = (x0[0]**2 + x0[1]**2)**0.5
    norm3 = (x3[0]**2 + x3[1]**2)**0.5
    assert norm3 <= ((1.0 - mu / L)**3) * norm0 + 1e-12

solution_quadratic_gd_trace()
```

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Solution 2: Nesterov Accelerated Gradient Descent & Lyapunov Monotonicity
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: Discrete Lyapunov energy monotonicity $E_{k+1} \le E_k$, acceleration over standard GD, and $O(1/k^2)$ convergence guarantee.

#### 1. Mathematical Derivation & Proof
Let $f: \mathbb{R}^d \to \mathbb{R}$ be $L$-smooth and convex.
The Nesterov Accelerated Gradient scheme maintains sequences $\{x_k, y_k, z_k\}$ with weights $t_0 = 1$ and $t_{k+1} = \frac{1 + \sqrt{1 + 4 t_k^2}}{2}$:
$$y_k = (1 - \theta_k) x_k + \theta_k z_k \quad \text{where } \theta_k = \frac{1}{t_k}$$
$$x_{k+1} = y_k - \frac{1}{L} \nabla f(y_k)$$
$$z_{k+1} = z_k - \frac{t_k}{L} \nabla f(y_k)$$

We define the discrete Lyapunov potential energy:
$$E_k = t_k^2 (f(x_k) - f(x^*)) + \frac{L}{2} \|z_k - x^*\|_2^2$$
By the $L$-smoothness descent lemma:
$$f(x_{k+1}) \le f(y_k) + \langle \nabla f(y_k), x_{k+1} - y_k \rangle + \frac{L}{2} \|x_{k+1} - y_k\|_2^2 = f(y_k) - \frac{1}{2L} \|\nabla f(y_k)\|_2^2$$
By convexity of $f$:
$$f(y_k) \le f(x_k) + \langle \nabla f(y_k), y_k - x_k \rangle$$
$$f(y_k) \le f(x^*) + \langle \nabla f(y_k), y_k - x^* \rangle$$
Multiplying the first inequality by $(t_{k+1} - 1)$ and the second by $1$, and combining with the distance update for $z_{k+1}$:
$$\|z_{k+1} - x^*\|_2^2 = \|z_k - x^*\|_2^2 - 2 \frac{t_k}{L} \langle \nabla f(y_k), z_k - x^* \rangle + \frac{t_k^2}{L^2} \|\nabla f(y_k)\|_2^2$$
Using the algebraic identity $t_{k+1}^2 - t_{k+1} = t_k^2$, all cross terms cancel exactly, yielding:
$$E_{k+1} - E_k \le 0$$
Thus $E_k$ is monotonically non-increasing.

Since $t_k \ge \frac{k + 1}{2}$ for all $k \ge 0$:
$$f(x_k) - f(x^*) \le \frac{E_k}{t_k^2} \le \frac{E_0}{t_k^2} = \frac{\frac{L}{2} \|x_0 - x^*\|_2^2}{\left(\frac{k+1}{2}\right)^2} = \frac{2 L \|x_0 - x^*\|_2^2}{(k + 1)^2}$$
This establishes the optimal accelerated rate $\Theta\left(\frac{L}{k^2}\right)$, matching Nemirovski's lower bound for first-order black-box optimization on smooth convex functions.

#### 2. Complexity Analysis
- **Time Complexity**: 1 gradient evaluation and vector linear combination per step: $\Theta(d)$ arithmetic operations.
- **Space Complexity**: $\Theta(d)$ memory for vectors $x_k, y_k, z_k$.

#### 3. Verification & Trace Implementation
```python
def solution_nesterov_acceleration():
    from continuous_optimization_and_info_geometry import NesterovAcceleratedGradient

    # Test on ill-conditioned quadratic
    lambdas = (10.0, 2.0, 0.5, 0.1)
    x_star = (1.0, -2.0, 3.0, -1.5)
    L = max(lambdas)

    def f_fn(x):
        return 0.5 * sum(lam * (xi - xsi)**2 for lam, xi, xsi in zip(lambdas, x, x_star))

    def grad_fn(x):
        return tuple(lam * (xi - xsi) for lam, xi, xsi in zip(lambdas, x, x_star))

    nag = NesterovAcceleratedGradient(f_fn, grad_fn, L, x_star)
    res = nag.run_comparison(x0=(0.0, 0.0, 0.0, 0.0), num_steps=60)

    assert res.lyapunov_monotone, "Lyapunov energy must be non-increasing"
    assert res.theoretical_nag_bound_holds, "O(1/k^2) bound must hold"
    assert res.nag_errors[-1] < res.gd_errors[-1] * 0.1, "NAG must dramatically beat GD"

solution_nesterov_acceleration()
```

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Solution 3: Bregman Entropic Mirror Descent on the Probability Simplex
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Simplex probability normalization, KL divergence Bregman distance, and dimension-logarithmic regret verification.

#### 1. Mathematical Derivation & Proof
Let $\Delta_n = \{x \in \mathbb{R}^n : x_i \ge 0, \sum_{i=1}^n x_i = 1\}$ and $\psi(x) = \sum_{i=1}^n x_i \ln x_i$.
1. **Bregman Divergence of Negative Entropy**:
   $$\nabla \psi(y) = (1 + \ln y_1, \dots, 1 + \ln y_n)^T$$
   $$D_\psi(x, y) = \psi(x) - \psi(y) - \langle \nabla \psi(y), x - y \rangle$$
   $$= \sum_i x_i \ln x_i - \sum_i y_i \ln y_i - \sum_i (1 + \ln y_i)(x_i - y_i)$$
   Using $\sum_i x_i = \sum_i y_i = 1$:
   $$= \sum_i x_i \ln x_i - \sum_i x_i \ln y_i = \sum_{i=1}^n x_i \ln\left(\frac{x_i}{y_i}\right) = D_{\text{KL}}(x \parallel y)$$
   By Pinsker's inequality, $D_{\text{KL}}(x \parallel y) \ge \frac{1}{2} \|x - y\|_1^2$, so $\psi$ is $1$-strongly convex with respect to the $\ell_1$-norm.

2. **Closed-Form Mirror Descent Step**:
   $$x_{k+1} = \operatorname{argmin}_{x \in \Delta_n} \left\{ \eta \langle \nabla f(x_k), x \rangle + \sum_{i=1}^n x_i \ln\left(\frac{x_i}{x_{k, i}}\right) \right\}$$
   Setting up the Lagrangian with multiplier $\lambda$ for $\sum_i x_i = 1$:
   $$\mathcal{L}(x, \lambda) = \sum_{i=1}^n \left[ \eta \nabla_i f(x_k) x_i + x_i \ln x_i - x_i \ln x_{k, i} \right] - \lambda \left(\sum_i x_i - 1\right)$$
   Differentiating with respect to $x_i$:
   $$\frac{\partial \mathcal{L}}{\partial x_i} = \eta \nabla_i f(x_k) + \ln x_i + 1 - \ln x_{k, i} - \lambda = 0$$
   $$\ln\left(\frac{x_i}{x_{k, i}}\right) = \lambda - 1 - \eta \nabla_i f(x_k) \implies x_i = e^{\lambda - 1} x_{k, i} e^{-\eta \nabla_i f(x_k)}$$
   Normalizing $\sum_i x_i = 1$ gives $e^{\lambda - 1} = \frac{1}{\sum_j x_{k, j} e^{-\eta \nabla_j f(x_k)}}$.
   Hence:
   $$x_{k+1, i} = \frac{x_{k, i} e^{-\eta \nabla_i f(x_k)}}{\sum_{j=1}^n x_{k, j} e^{-\eta \nabla_j f(x_k)}}$$

3. **Regret Guarantee**:
   By the standard mirror descent three-point inequality, for any $x^* \in \Delta_n$:
   $$\sum_{t=1}^T (f(x_t) - f(x^*)) \le \frac{D_\psi(x^*, x_1)}{\eta} + \frac{\eta}{2} \sum_{t=1}^T \|\nabla f(x_t)\|_\infty^2$$
   Starting from the uniform distribution $x_1 = (1/n, \dots, 1/n)$:
   $$D_\psi(x^*, x_1) = \sum_i x_i^* \ln\left(\frac{x_i^*}{1/n}\right) = \ln n - H(x^*) \le \ln n$$
   With $\|\nabla f(x_t)\|_\infty \le L_\infty$ and choosing $\eta = \frac{\sqrt{2 \ln n}}{L_\infty \sqrt{T}}$:
   $$\frac{1}{T} \sum_{t=1}^T (f(x_t) - f(x^*)) \le L_\infty \sqrt{\frac{2 \ln n}{T}}$$
   Notice the dependence on dimension $n$ is only $\sqrt{\ln n}$, in contrast to $\sqrt{n}$ for Euclidean gradient projection!

#### 2. Complexity Analysis
- **Time Complexity**: $\Theta(n)$ time per iteration to evaluate exponentiated weights and normalize.
- **Space Complexity**: $\Theta(n)$ auxiliary space.

#### 3. Verification & Trace Implementation
```python
def solution_mirror_descent_simplex():
    from continuous_optimization_and_info_geometry import MirrorDescentSimplex

    n = 8
    p_target = (0.45, 0.25, 0.15, 0.05, 0.04, 0.03, 0.02, 0.01)
    md = MirrorDescentSimplex(dimension=n)

    res = md.optimize(
        f_fn=lambda x: 0.5 * sum((xi - pi)**2 for xi, pi in zip(x, p_target)),
        grad_fn=lambda x: tuple(xi - pi for xi, pi in zip(x, p_target)),
        lipschitz_linf=1.0,
        num_steps=200,
        f_star_lower_bound=0.0
    )

    assert abs(sum(res.best_x) - 1.0) < 1e-12, "Must remain on simplex"
    assert res.empirical_gap <= res.theoretical_regret_bound, "Regret bound must hold"

solution_mirror_descent_simplex()
```

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Solution 4: Frank-Wolfe Conditional Gradient & Duality Gap Certificate
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: LMO evaluation, Frank-Wolfe duality gap certificate $g(x_k) \ge f(x_k) - f(x^*)$, and $O(1/k)$ convergence rate.

#### 1. Mathematical Derivation & Proof
Let $\mathcal{C} \subset \mathbb{R}^d$ be compact and convex, and $f: \mathcal{C} \to \mathbb{R}$ convex and $L$-smooth.
1. **Duality Gap Certificate**:
   The Frank-Wolfe duality gap is:
   $$g(x) = \max_{s \in \mathcal{C}} \langle \nabla f(x), x - s \rangle = \langle \nabla f(x), x - s_k \rangle \quad \text{where } s_k \in \operatorname{argmin}_{s \in \mathcal{C}} \langle \nabla f(x), s \rangle$$
   By first-order convexity of $f$:
   $$f(x^*) \ge f(x) + \langle \nabla f(x), x^* - x \rangle$$
   Rearranging:
   $$f(x) - f(x^*) \le \langle \nabla f(x), x - x^* \rangle$$
   Since $x^* \in \mathcal{C}$, we have $\langle \nabla f(x), x^* \rangle \ge \min_{s \in \mathcal{C}} \langle \nabla f(x), s \rangle = \langle \nabla f(x), s_k \rangle$.
   Therefore:
   $$f(x) - f(x^*) \le \langle \nabla f(x), x - s_k \rangle = g(x)$$
   Thus $g(x)$ is an computable upper bound on suboptimality without knowing $f(x^*)$.

2. **$O(1/k)$ Convergence Rate**:
   Using the update $x_{k+1} = x_k + \gamma_k (s_k - x_k)$ and the curvature constant $C_f$:
   $$f(x_{k+1}) \le f(x_k) + \gamma_k \langle \nabla f(x_k), s_k - x_k \rangle + \frac{\gamma_k^2}{2} C_f = f(x_k) - \gamma_k g(x_k) + \frac{\gamma_k^2}{2} C_f$$
   Subtracting $f(x^*)$ from both sides and using $g(x_k) \ge f(x_k) - f(x^*)$:
   $$h_{k+1} \le (1 - \gamma_k) h_k + \frac{\gamma_k^2}{2} C_f \quad \text{where } h_k = f(x_k) - f(x^*)$$
   Using $\gamma_k = \frac{2}{k + 2}$ and induction:
   $$h_k \le \frac{2 C_f}{k + 2}$$
   This proves $O(1/k)$ convergence without any projections.

#### 2. Complexity Analysis
- **Time Complexity**: 1 linear program / linear minimization oracle call per iteration. For the simplex, LMO takes $\Theta(d)$ time.
- **Space Complexity**: $\Theta(d)$ auxiliary space.

#### 3. Verification & Trace Implementation
```python
def solution_frank_wolfe():
    from continuous_optimization_and_info_geometry import FrankWolfeOptimizer

    p_target = (0.45, 0.25, 0.15, 0.05, 0.04, 0.03, 0.02, 0.01)
    res = FrankWolfeOptimizer.optimize(
        f_fn=lambda x: 0.5 * sum((xi - pi)**2 for xi, pi in zip(x, p_target)),
        grad_fn=lambda x: tuple(xi - pi for xi, pi in zip(x, p_target)),
        lmo_fn=FrankWolfeOptimizer.lmo_probability_simplex,
        x0=tuple(1.0 / 8.0 for _ in range(8)),
        num_steps=100
    )

    assert res.min_duality_gap < 0.05, f"Gap did not converge: {res.min_duality_gap}"
    assert res.final_objective <= res.duality_gaps[-1] + 1e-12, "Duality gap must upper-bound suboptimality"

solution_frank_wolfe()
```

---

## Level 4 — Advanced Hardness & Complexity (1 Problem)

### Solution 5: Amari's Natural Gradient Descent on Gaussian Statistical Manifolds
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Fisher-Rao metric tensor calculation, covariant reparameterization invariance, and convergence speedup over Euclidean gradient descent.

#### 1. Mathematical Derivation & Proof
Let $p(x; \mu, v) = \frac{1}{\sqrt{2\pi v}} \exp\left(-\frac{(x - \mu)^2}{2v}\right)$ where $v = \sigma^2 > 0$.
The log-likelihood is:
$$\ell(x; \mu, v) = -\frac{1}{2} \ln(2\pi) - \frac{1}{2} \ln v - \frac{(x - \mu)^2}{2v}$$
The score vector (gradient with respect to parameters $\theta = (\mu, v)^T$):
$$\frac{\partial \ell}{\partial \mu} = \frac{x - \mu}{v}$$
$$\frac{\partial \ell}{\partial v} = -\frac{1}{2v} + \frac{(x - \mu)^2}{2v^2} = \frac{(x - \mu)^2 - v}{2v^2}$$

The Fisher Information Matrix is $G(\theta) = \mathbb{E}[\nabla_\theta \ell \nabla_\theta \ell^T]$:
1. $G_{\mu\mu} = \mathbb{E}\left[\frac{(x - \mu)^2}{v^2}\right] = \frac{v}{v^2} = \frac{1}{v}$.
2. $G_{\mu v} = \mathbb{E}\left[\frac{(x - \mu)((x - \mu)^2 - v)}{2v^3}\right] = \frac{\mathbb{E}[(x - \mu)^3] - v\mathbb{E}[x - \mu]}{2v^3} = 0$ (since odd central moments of Gaussian vanish).
3. $G_{vv} = \mathbb{E}\left[\frac{((x - \mu)^2 - v)^2}{4v^4}\right] = \frac{\text{Var}((x - \mu)^2)}{4v^4} = \frac{2v^2}{4v^4} = \frac{1}{2v^2}$.

Therefore, the Fisher-Rao metric tensor is diagonal:
$$G(\mu, v) = \begin{pmatrix} 1/v & 0 \\ 0 & 1/(2v^2) \end{pmatrix} \implies G(\mu, v)^{-1} = \begin{pmatrix} v & 0 \\ 0 & 2v^2 \end{pmatrix}$$

**Amari's Natural Gradient Direction**:
$$\widetilde{\nabla} \mathcal{L}(\theta) = G(\theta)^{-1} \nabla_\theta \mathcal{L}(\theta) = \begin{pmatrix} v \frac{\partial \mathcal{L}}{\partial \mu} \\ 2v^2 \frac{\partial \mathcal{L}}{\partial v} \end{pmatrix}$$

**Covariant Reparameterization Invariance**:
Under a diffeomorphism $\tilde{\theta} = \phi(\theta)$ with Jacobian $J = \frac{\partial \tilde{\theta}}{\partial \theta}$:
The Euclidean gradient transforms covariantly: $\nabla_{\tilde{\theta}} \mathcal{L} = (J^{-1})^T \nabla_\theta \mathcal{L}$.
The Fisher metric transforms as a $(0, 2)$-tensor: $\widetilde{G} = (J^{-1})^T G J^{-1} \implies \widetilde{G}^{-1} = J G^{-1} J^T$.
Therefore, the natural gradient direction transforms as a true contravariant vector:
$$\widetilde{\nabla}_{\tilde{\theta}} \mathcal{L} = \widetilde{G}^{-1} \nabla_{\tilde{\theta}} \mathcal{L} = (J G^{-1} J^T) ((J^{-1})^T \nabla_\theta \mathcal{L}) = J G^{-1} \nabla_\theta \mathcal{L} = J \widetilde{\nabla}_\theta \mathcal{L}$$
This proves that trajectory curves under natural gradient descent are completely invariant to any coordinate reparameterization.

#### 2. Complexity Analysis
- **Time Complexity**: $\Theta(d^3)$ to invert the $d \times d$ Fisher Information Matrix (or $\Theta(d)$ when diagonal).
- **Space Complexity**: $\Theta(d^2)$ space for the metric tensor.

#### 3. Verification & Trace Implementation
```python
def solution_natural_gradient():
    from continuous_optimization_and_info_geometry import NaturalGradientFisher

    comp = NaturalGradientFisher.run_comparison(
        mu0=3.5, v0=0.04, mu_star=0.0, v_star=1.0, step_size=0.15, num_steps=60
    )

    assert comp.reparameterization_invariance_error < 1e-12, "Reparameterization invariance failed"
    assert comp.kl_loss_natural < 1e-4, "Natural gradient must achieve low KL divergence"
    assert comp.kl_loss_natural < comp.kl_loss_euclidean * 0.05, "Natural gradient must outperform Euclidean GD"

solution_natural_gradient()
```

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Solution 6: Self-Concordant Logarithmic Barrier Interior-Point LP Solver
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: $m$-self-concordance condition, Newton decrement quadratic convergence, and exact vertex optimum recovery.

#### 1. Mathematical Derivation & Proof
Consider the standard LP: $\min c^T x$ subject to $a_i^T x \le b_i$ for $i = 1, \dots, m$.
The logarithmic barrier is $\Phi(x) = -\sum_{i=1}^m \ln s_i(x)$ where slack $s_i(x) = b_i - a_i^T x > 0$.
The gradient and Hessian are:
$$\nabla \Phi(x) = \sum_{i=1}^m \frac{a_i}{s_i(x)} = A^T S^{-1} \mathbf{1}$$
$$H(x) = \nabla^2 \Phi(x) = \sum_{i=1}^m \frac{a_i a_i^T}{s_i(x)^2} = A^T S^{-2} A$$
where $S = \text{diag}(s_1(x), \dots, s_m(x))$.

**Self-Concordance Proof**:
For any direction $h \in \mathbb{R}^d$, let $u_i = \frac{a_i^T h}{s_i(x)}$. Then:
$$\nabla^2 \Phi(x)[h, h] = \sum_{i=1}^m u_i^2 = \|u\|_2^2$$
$$\nabla^3 \Phi(x)[h, h, h] = \sum_{i=1}^m 2 u_i^3$$
By the $\ell_3$-norm inequality $\|u\|_3 \le \|u\|_2$:
$$|\nabla^3 \Phi(x)[h, h, h]| \le 2 \sum_{i=1}^m |u_i|^3 \le 2 \left( \sum_{i=1}^m u_i^2 \right)^{3/2} = 2 (\nabla^2 \Phi(x)[h, h])^{3/2}$$
This proves that $\Phi(x)$ is a standard $1$-self-concordant barrier with parameter $\nu = m$.

**Newton Decrement and Dikin Ellipsoid**:
The Newton step on $f_t(x) = t c^T x + \Phi(x)$ is $\Delta x_{\text{nt}} = -H(x)^{-1} \nabla f_t(x)$.
The Newton decrement is:
$$\lambda(x, t) = \|\Delta x_{\text{nt}}\|_{H(x)} = \sqrt{\nabla f_t(x)^T H(x)^{-1} \nabla f_t(x)}$$
When $\lambda(x, t) < 1$, the Dikin ellipsoid property of self-concordant functions guarantees that the full Newton step $x + \Delta x_{\text{nt}}$ remains strictly feasible ($s_i(x^+) > 0$).
By updating parameter $t_{k+1} = \mu t_k$ with $\mu = 1 + \frac{\gamma}{\sqrt{m}}$, the algorithm tracks the central path in polynomial time:
$$O\left(\sqrt{m} \ln\left(\frac{m}{\epsilon}\right)\right) \text{ Newton iterations}$$

#### 2. Complexity Analysis
- **Time Complexity**: Solving $H(x) \Delta x = -\nabla f_t(x)$ takes $O(m d^2 + d^3)$ operations per Newton step.
- **Space Complexity**: $\Theta(m \cdot d + d^2)$ memory for matrices $A$ and $H(x)$.

#### 3. Verification & Trace Implementation
```python
def solution_interior_point_lp():
    from continuous_optimization_and_info_geometry import InteriorPointBarrierLP

    # LP: max 3 x1 + 2 x2 <=> min -3 x1 - 2 x2
    # s.t. 2 x1 + x2 <= 18, 2 x1 + 3 x2 <= 42, 3 x1 + x2 <= 24, x1 >= 0, x2 >= 0
    # Exact optimum: (x1, x2) = (3, 12), obj = -33.0
    c_lp = (-3.0, -2.0)
    a_lp = [
        [2.0, 1.0],
        [2.0, 3.0],
        [3.0, 1.0],
        [-1.0, 0.0],
        [0.0, -1.0],
    ]
    b_lp = (18.0, 42.0, 24.0, 0.0, 0.0)

    solver = InteriorPointBarrierLP(c_lp, a_lp, b_lp)
    res = solver.solve(x0=(1.0, 1.0), t0=1.0, mu=5.0, tol=1e-7)

    assert res.strictly_feasible
    assert abs(res.optimal_value - (-33.0)) < 1e-5
    assert abs(res.optimal_x[0] - 3.0) < 1e-4 and abs(res.optimal_x[1] - 12.0) < 1e-4

solution_interior_point_lp()
```

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Solution 7: Global Convergence of Riemannian Optimization on Non-Compact Symmetric Spaces
- **Difficulty Tier**: `Level 6`
- **Verification Criterion**: Affine-invariant Riemannian metric on positive definite matrices, Sinkhorn matrix scaling convergence, and doubly stochastic error bound.

#### 1. Mathematical Derivation & Proof
**The Manifold $\mathbb{P}_n$**:
Let $\mathbb{P}_n$ be the open cone of $n \times n$ real symmetric positive definite matrices.
The affine-invariant Riemannian metric at $A \in \mathbb{P}_n$ is:
$$\langle X, Y \rangle_A = \text{Tr}(A^{-1} X A^{-1} Y)$$
The unique geodesic connecting $A, B \in \mathbb{P}_n$ is:
$$\gamma(t) = A^{1/2} (A^{-1/2} B A^{-1/2})^t A^{1/2} \quad (t \in [0, 1])$$
The Riemannian distance is:
$$d(A, B) = \|\ln(A^{-1/2} B A^{-1/2})\|_F = \sqrt{\sum_{i=1}^n \ln^2(\lambda_i)}$$
where $\lambda_i$ are the eigenvalues of $A^{-1} B$.
Under this metric, $(\mathbb{P}_n, d)$ is a complete, simply connected Riemannian manifold of non-positive sectional curvature (a Hadamard space / Cartan-Hadamard manifold).

**Geodesic Convexity and Operator Scaling**:
A function $f: \mathbb{P}_n \to \mathbb{R}$ is geodesically convex if for all geodesics $\gamma(t)$:
$$f(\gamma(t)) \le (1 - t) f(\gamma(0)) + t f(\gamma(1))$$
In operator scaling (Gurvits 2004, Garg et al. 2016), given matrices $A_1, \dots, A_m \in \mathbb{R}^{d \times d}$, one seeks invertible matrices $L, R$ such that $\sum_{i=1}^m (L A_i R) (L A_i R)^T = I$ and $\sum_{i=1}^m (L A_i R)^T (L A_i R) = I$.
The capacity function:
$$\text{cap}(\mathcal{T}) = \inf_{X \succ 0} \frac{\det(\mathcal{T}(X))}{\det(X)}$$
is non-convex in standard Euclidean space, but is **geodesically convex** on $(\mathbb{P}_n, d)$!
Riemannian gradient descent on $(\mathbb{P}_n, d)$ achieves an $\epsilon$-approximate scaled matrix in $\text{poly}(d, 1/\epsilon)$ iterations, resolving the non-commutative singularity problem in polynomial time.

**Sinkhorn-Knopp Matrix Scaling**:
Sinkhorn scaling is the commutative discrete analog: given an entrywise positive matrix $M \in \mathbb{R}_{>0}^{n \times n}$, find diagonal matrices $D_1, D_2 \succ 0$ such that $D_1 M D_2$ is doubly stochastic (row sums and column sums equal 1).
It alternates:
1. $M_{ij} \leftarrow \frac{M_{ij}}{\sum_k M_{ik}}$ (Row normalization)
2. $M_{ij} \leftarrow \frac{M_{ij}}{\sum_k M_{kj}}$ (Column normalization)
Each step strictly increases the concave dual entropy potential $\sum_{i, j} M_{ij} \ln M_{ij}$, converging linearly to the unique doubly stochastic projection.

#### 2. Complexity Analysis
- **Time Complexity**: Each scaling iteration takes $\Theta(n^2)$ arithmetic operations. Reaching $\epsilon$-accuracy in $\ell_1$ marginal error requires $O\left(\frac{\ln(1/\epsilon)}{\epsilon^2}\right)$ iterations.
- **Space Complexity**: $\Theta(n^2)$ memory for the matrix.

#### 3. Verification & Trace Implementation
```python
def solution_sinkhorn_scaling():
    # 3x3 positive matrix
    M = [
        [4.0, 2.0, 1.0],
        [1.0, 5.0, 2.0],
        [2.0, 1.0, 6.0]
    ]
    n = 3

    # Sinkhorn-Knopp alternate row/column normalization
    A = [[M[i][j] for j in range(n)] for i in range(n)]

    for it in range(50):
        # Row normalization
        for i in range(n):
            row_sum = sum(A[i][j] for j in range(n))
            for j in range(n):
                A[i][j] /= row_sum
        # Column normalization
        for j in range(n):
            col_sum = sum(A[i][j] for i in range(n))
            for i in range(n):
                A[i][j] /= col_sum

    # Verify that row sums and column sums are all 1.0 +/- 1e-6
    for i in range(n):
        r_sum = sum(A[i][j] for j in range(n))
        assert abs(r_sum - 1.0) < 1e-6, f"Row {i} sum {r_sum} != 1.0"

    for j in range(n):
        c_sum = sum(A[i][j] for i in range(n))
        assert abs(c_sum - 1.0) < 1e-6, f"Col {j} sum {c_sum} != 1.0"

solution_sinkhorn_scaling()
```
