# Sub-Branch 05.1 — First-Order and Interior-Point Methods

> **Parent Branch**: [Continuous Optimization and Manifolds](../README.md)  
> **Companion Module**: [`continuous_optimization_and_info_geometry.py`](../continuous_optimization_and_info_geometry.py) (`NesterovAcceleratedGradient`, `MirrorDescentSimplex`, `FrankWolfeOptimizer`, `InteriorPointBarrierLP`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

How do you find the lowest point of a convex valley in $10^6$ dimensions? Two fundamentally different algorithmic philosophies dominate continuous optimization:
1. **First-Order Methods** (Gradient Descent, Nesterov Momentum, Mirror Descent, Frank–Wolfe) look only at the local slope $\nabla f(x)$ at each step. Each iteration costs a cheap matrix-vector product, trading modest $O(1/k)$ or $O(1/k^2)$ convergence rates for massive scalability.
2. **Interior-Point Methods (IPMs)** refuse to bounce along polyhedral edges like the Simplex algorithm. Instead, they repel iterates away from constraint walls using a **logarithmic barrier** $-\mu \sum_j \ln x_j$ and ride Newton's second-order quadratic step smoothly down the **central path**—solving LPs and SDPs to $\varepsilon$-precision in just $O(\sqrt{n}\log(1/\varepsilon))$ steps!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $f : \mathbb{R}^d \to \mathbb{R}$ | Differentiable convex objective with minimizer $x^* \in \arg\min_{x \in K} f(x)$. |
| $L > 0,\, \mu \ge 0$ | Smoothness constant ($\lVert \nabla f(x) - \nabla f(y) \rVert_2 \le L\lVert x - y \rVert_2$) and strong convexity ($\ge \mu$). |
| $\kappa = L / \mu$ | Condition number of strongly convex $L$-smooth function $f$. |
| $F_\mu(x) = \langle c, x \rangle - \mu \sum_{j=1}^n \ln x_j$ | Primal logarithmic barrier objective for LP $\min \{c^T x : Ax = b, x \ge 0\}$ ($\mu > 0$). |
| $D_\psi(x, y)$ | Bregman divergence $\psi(x) - \psi(y) - \langle \nabla \psi(y), x - y \rangle$ for mirror map $\psi$. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Smooth Convex Gradient Descent $O(1/k)$ Proof
**Theorem 3.1 (Descent Lemma & GD Convergence).** *If $f$ is convex and $L$-smooth, then gradient descent $x_{t+1} = x_t - \frac{1}{L} \nabla f(x_t)$ satisfies $f(x_k) - f(x^*) \le \frac{L \|x_0 - x^*\|_2^2}{2k}$.*

*Proof (Step-by-Step).*
1. **Quadratic Upper Bound (Descent Lemma)**: Integrating along the segment $x + \tau(y - x)$ ($\tau \in [0, 1]$) via Cauchy–Schwarz and $L$-Lipschitzness of $\nabla f$:
   $$f(y) - f(x) - \langle \nabla f(x), y - x \rangle = \int_0^1 \langle \nabla f(x + \tau(y - x)) - \nabla f(x), \, y - x \rangle \, d\tau \le \int_0^1 L \tau \|y - x\|_2^2 \, d\tau = \frac{L}{2} \|y - x\|_2^2.$$
   Setting $y = x_{t+1} = x_t - \frac{1}{L}\nabla f(x_t)$ yields:
   $$f(x_{t+1}) \le f(x_t) - \frac{1}{2L} \|\nabla f(x_t)\|_2^2.$$
2. **Convexity Telescoping**: By convexity, $f(x_t) - f(x^*) \le \langle \nabla f(x_t), x_t - x^* \rangle$. Substituting $\nabla f(x_t) = L(x_t - x_{t+1})$:
   $$f(x_{t+1}) - f(x^*) \le L\langle x_t - x_{t+1}, \, x_t - x^* \rangle - \frac{L}{2}\|x_t - x_{t+1}\|_2^2 = \frac{L}{2}\Big(\|x_t - x^*\|_2^2 - \|x_{t+1} - x^*\|_2^2\Big),$$
   by the algebraic identity $2\langle a, b \rangle - \|a\|_2^2 = \|b\|_2^2 - \|b - a\|_2^2$ with $a = x_t - x_{t+1}$, $b = x_t - x^*$.
3. Summing over $t = 0, \dots, k - 1$ telescopes the right side to $\frac{L}{2}(\|x_0 - x^*\|_2^2 - \|x_k - x^*\|_2^2) \le \frac{L}{2}\|x_0 - x^*\|_2^2$. Since $f(x_t)$ is non-increasing by step 1, $k(f(x_k) - f(x^*)) \le \sum_{t=0}^{k-1}(f(x_{t+1}) - f(x^*)) \le \frac{L}{2}\|x_0 - x^*\|_2^2$. $\blacksquare$

*(Note: Nesterov's accelerated gradient achieves $O(1/k^2)$ for convex smooth $f$ and $O(\sqrt{\kappa}\ln(1/\varepsilon))$ for $\mu$-strongly convex $f$, matching Nemirovsky–Yudin's first-order oracle lower bound!)*

### B. IPM Duality Gap on the Central Path
For any point $(x(\mu), y(\mu), s(\mu))$ on the central path solving $Ax = b, A^T y + s = c$ ($x, s > 0$) with $x_j s_j = \mu$:
$$c^T x(\mu) - b^T y(\mu) = (A^T y(\mu) + s(\mu))^T x(\mu) - (A x(\mu))^T y(\mu) = x(\mu)^T s(\mu) = n \mu!$$
Reducing $\mu$ by factor $(1 - \frac{c_0}{\sqrt{n}})$ per damped Newton step keeps iterates inside the $\ell_2$ neighborhood $\|X S \mathbf{1} - \mu \mathbf{1}\|_2 \le \beta \mu$, shrinking the duality gap $n \mu$ below $\varepsilon$ in $O(\sqrt{n} \ln(n \mu_0 / \varepsilon))$ iterations!

---

## 4. Worked Numerical Trace

1. **Condition-Number Slowdown in Vanilla GD vs. Nesterov Momentum**:
   Minimize $f(x_1, x_2) = \frac{1}{2}(x_1^2 + 10 x_2^2)$ ($L = 10, \mu = 1, \kappa = 10$) from $x_0 = (10, 1)$:
   - Vanilla GD with $\eta = 1/L = 0.1$: $\nabla f(x) = (x_1, 10 x_2)^T$.
     - $x_1 = (10, 1) - 0.1(10, 10) = (9.0, 0.0)$ ($f(x_1) = 40.5$ from $55.0$).
     - $x_2 = (9.0, 0.0) - 0.1(9.0, 0.0) = (8.1, 0.0)$: along the flat valley $x_1$, every step shrinks error only by $(1 - 1/\kappa) = 0.9$, needing $\approx 10 \ln(1/\varepsilon)$ steps, whereas Heavy-Ball / Nesterov cuts dependence to $\sqrt{10} \approx 3.16\times$ fewer steps!
2. **Exact Central Path Trace**:
   Minimize $x$ subject to $x \ge 0$ ($n = 1, c = 1$):
   - Barrier $F_\mu(x) = x - \mu \ln x$. Setting $F_\mu'(x) = 1 - \mu / x = 0 \implies x^*(\mu) = \mu$, $s^*(\mu) = \mu / x^*(\mu) = 1$? Wait: in dual form $x s = \mu$ with $s = c - A^T y = 1$, so $x^*(\mu) \cdot 1 = \mu$, and the exact duality gap is $c^T x^*(\mu) - 0 = \mu = n \mu$!

---

## 5. Complexity Comparison Table

| Method | Problem Class | Iteration Complexity | Per-Iteration Cost |
| :--- | :--- | :--- | :--- |
| **Gradient Descent** | $L$-smooth convex / $\mu$-strongly convex | $O(L/\varepsilon)$ / $O(\kappa \log(1/\varepsilon))$ | $O(d)$ (1 gradient) |
| **Nesterov Accelerated (NAG)** | $L$-smooth convex / $\mu$-strongly convex | $O(\sqrt{L/\varepsilon})$ / $O(\sqrt{\kappa} \log(1/\varepsilon))$ | $O(d)$ (optimal oracle!) |
| **Frank–Wolfe (Conditional Grad)** | Smooth over polytope $K$ (LMO) | $O(L D^2 / \varepsilon)$ (projection-free!) | $O(\text{LMO})$ (e.g., 1 LP/matching) |
| **Path-Following IPM** | LP / SOCP / SDP ($n$ vars) | $O(\sqrt{n} \log(1/\varepsilon))$ | $O(n^\omega)$ linear solve (or fast-matrix / $\tilde{O}(m)$ for graph LPs) |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Step-Size Overshoot ($\eta > 2/L$)**: Setting $\eta > 2/L$ on $f(x) = \frac{L}{2} x^2$ makes $|1 - \eta L| > 1$, causing iterates to diverge exponentially to $\pm\infty$.
2. **Centering Loss in Aggressive IPMs**: Shrinking $\mu \leftarrow \sigma \mu$ with $\sigma$ too close to $0$ without predictor-corrector centering steps throws iterates against the boundary $x_j = 0$, crashing Newton's quadratic convergence.
3. **Python Implementation Walkthrough ([`continuous_optimization_and_info_geometry.py`](../continuous_optimization_and_info_geometry.py))**:
   - `NesterovAcceleratedGradient`, `MirrorDescentSimplex`, `FrankWolfeOptimizer`, `InteriorPointBarrierLP`: Pure-Python implementations with exact trajectory tracking and duality-gap checks.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`linear-programming`](../../../../01-core-tda/linear-programming/README.md) | [`dynamic-and-nearly-linear-flows`](../../../../02-advanced-tda/dynamic-and-nearly-linear-flows/README.md).
- **Verified References**: Nesterov (2018, *Lectures on Convex Optimization*); Vladu et al. (2025, *Breaking the Barrier of Self-Concordant Barriers*, research ledger `vladu2025breaking`).
- **Mastery Check**:
  - [ ] Prove the Descent Lemma $f(y) \le f(x) + \langle \nabla f(x), y-x\rangle + \frac{L}{2}\|y-x\|_2^2$ and derive $O(1/k)$ GD convergence.
  - [ ] Prove $c^T x(\mu) - b^T y(\mu) = n \mu$ on the LP central path.
  - [ ] Explain why Frank–Wolfe avoids projections onto complex polytopes (e.g., nuclear-norm balls or matchings) using a linear minimization oracle.
  - [ ] Contrast $O(\sqrt{\kappa}\log(1/\varepsilon))$ accelerated first-order rates with $O(\sqrt{n}\log(1/\varepsilon))$ IPM rates when high precision $\varepsilon = 10^{-12}$ is needed.
