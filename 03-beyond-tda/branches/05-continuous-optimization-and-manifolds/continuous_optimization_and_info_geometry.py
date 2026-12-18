"""
Continuous Optimization and Information Geometry Companion (Stage 03 — Branch 11)
=================================================================================

Pure Python 3 standard-library implementation of first-order accelerated methods,
non-Euclidean Bregman geometry, projection-free conditional gradients, Riemannian
information geometry, and self-concordant interior-point methods from Branch 11:

1. Nesterov Accelerated Gradient Descent (`NesterovAcceleratedGradient`):
   - Achieves the optimal O(L ||x_0 - x^*||^2 / k^2) convergence rate on L-smooth
     convex functions vs O(1/k) for standard Euclidean Gradient Descent.
   - Tracks and verifies strict monotonicity of the discrete Lyapunov energy:
         E_k = t_k^2 (f(x_k) - f(x^*)) + (L / 2) ||z_k - x^*||_2^2.

2. Bregman Mirror Descent & Exponentiated Gradient (`MirrorDescentSimplex`):
   - Non-Euclidean optimization over the probability simplex Delta_n endowed with
     the Shannon entropy mirror map psi(x) = sum_i x_i ln(x_i) and Kullback-Leibler
     Bregman divergence D_psi(x || y) = D_KL(x || y).
   - Verifies the O(sqrt(ln(n) / T)) dimension-logarithmic regret guarantee.

3. Frank-Wolfe Conditional Gradient (`FrankWolfeOptimizer`):
   - Projection-free optimization via Linear Minimization Oracles (LMO) over the
     probability simplex and l_1-ball with exact Frank-Wolfe duality gap certificates
     g(x_k) = <grad f(x_k), x_k - s_k> >= f(x_k) - f(x^*).

4. Amari Natural Gradient Descent on Statistical Manifolds (`NaturalGradientFisher`):
   - Exact Fisher-Rao metric tensor G(theta) on Gaussian statistical manifolds.
   - Verifies covariant reparameterization invariance between (mu, sigma) and
     (mu, v = sigma^2) coordinates and demonstrates dramatic speedup over
     ill-conditioned Euclidean Gradient Descent.

5. Self-Concordant Logarithmic Barrier Interior-Point Solver (`InteriorPointBarrierLP`):
   - Nesterov-Nemirovski central path tracking for min c^T x s.t. A x <= b using
     the m-self-concordant barrier Phi(x) = -sum_{i=1}^m ln(b_i - a_i^T x),
     exact Dikin-ellipsoid Newton decrement lambda(x), and damped Newton steps.

Adheres strictly to AGENTS.md rules: pure Python 3 standard library only,
fully typed, deterministic mathematical verification, zero external dependencies.
"""

from dataclasses import dataclass
import math
from typing import Callable, List, Sequence, Tuple


Vector = Tuple[float, ...]
Matrix = Tuple[Tuple[float, ...], ...]


def vec_sub(a: Sequence[float], b: Sequence[float]) -> Vector:
    return tuple(x - y for x, y in zip(a, b))


def vec_add(a: Sequence[float], b: Sequence[float]) -> Vector:
    return tuple(x + y for x, y in zip(a, b))


def vec_scale(s: float, a: Sequence[float]) -> Vector:
    return tuple(s * x for x in a)


def vec_dot(a: Sequence[float], b: Sequence[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def vec_norm2_sq(a: Sequence[float]) -> float:
    return sum(x * x for x in a)


def solve_linear_system(mat: Sequence[Sequence[float]], rhs: Sequence[float]) -> Vector:
    """Solve A x = b for an n x n non-singular matrix A via Gaussian elimination
    with partial pivoting.
    """
    n = len(rhs)
    aug = [list(mat[i]) + [float(rhs[i])] for i in range(n)]
    for col in range(n):
        pivot_row = max(range(col, n), key=lambda r: abs(aug[r][col]))
        if abs(aug[pivot_row][col]) < 1e-15:
            raise ValueError("Singular matrix in linear solver.")
        aug[col], aug[pivot_row] = aug[pivot_row], aug[col]
        piv = aug[col][col]
        for j in range(col, n + 1):
            aug[col][j] /= piv
        for r in range(n):
            if r != col:
                factor = aug[r][col]
                if factor != 0.0:
                    for j in range(col, n + 1):
                        aug[r][j] -= factor * aug[col][j]
    return tuple(aug[i][n] for i in range(n))


# ============================================================================
# 1. NESTEROV ACCELERATED GRADIENT DESCENT & LYAPUNOV POTENTIAL VERIFICATION
# ============================================================================

@dataclass(frozen=True)
class NAGTrajectoryResult:
    """Comparison of Nesterov Accelerated Gradient vs Standard Gradient Descent."""
    final_x_nag: Vector
    final_x_gd: Vector
    nag_errors: Tuple[float, ...]
    gd_errors: Tuple[float, ...]
    lyapunov_energies: Tuple[float, ...]
    lyapunov_monotone: bool
    theoretical_nag_bound_holds: bool


class NesterovAcceleratedGradient:
    """Nesterov's (1983) Optimal First-Order Method for L-Smooth Convex Optimization.

    Maintains the three coupled sequences (x_k, y_k, z_k) with step weight t_k:
        t_0 = 0,  t_{k+1} = (1 + sqrt(1 + 4 t_k^2)) / 2   (so t_{k+1}^2 - t_{k+1} = t_k^2)
        y_k = (1 - 1 / t_{k+1}) x_k + (1 / t_{k+1}) z_k
        x_{k+1} = y_k - (1 / L) grad f(y_k)
        z_{k+1} = z_k - (t_{k+1} / L) grad f(y_k)
    Guarantees exact non-increasing discrete Lyapunov potential:
        E_k = t_k^2 (f(x_k) - f(x^*)) + (L / 2) ||z_k - x^*||_2^2 <= E_0.
    """

    def __init__(
        self,
        f_fn: Callable[[Sequence[float]], float],
        grad_fn: Callable[[Sequence[float]], Vector],
        lipschitz_l: float,
        x_star: Sequence[float],
    ):
        if lipschitz_l <= 0.0:
            raise ValueError("Lipschitz constant L must be positive.")
        self.f_fn = f_fn
        self.grad_fn = grad_fn
        self.L = lipschitz_l
        self.x_star: Vector = tuple(x_star)
        self.f_star: float = f_fn(self.x_star)

    def run_comparison(
        self, x0: Sequence[float], num_steps: int = 80
    ) -> NAGTrajectoryResult:
        """Run both Nesterov Accelerated Gradient and Standard GD for `num_steps`."""
        x_nag: Vector = tuple(x0)
        z_nag: Vector = tuple(x0)
        t_k = 0.0

        x_gd: Vector = tuple(x0)

        nag_errors: List[float] = []
        gd_errors: List[float] = []
        lyapunov_energies: List[float] = []

        e_0 = 0.5 * self.L * vec_norm2_sq(vec_sub(x_nag, self.x_star))
        lyapunov_energies.append(e_0)
        lyapunov_monotone = True
        bound_holds = True

        for k in range(1, num_steps + 1):
            # 1. Nesterov step
            t_next = 0.5 * (1.0 + math.sqrt(1.0 + 4.0 * t_k * t_k))
            tau = 1.0 / t_next
            y_k = vec_add(vec_scale(1.0 - tau, x_nag), vec_scale(tau, z_nag))
            g_y = self.grad_fn(y_k)
            x_nag = vec_sub(y_k, vec_scale(1.0 / self.L, g_y))
            z_nag = vec_sub(z_nag, vec_scale(t_next / self.L, g_y))
            t_k = t_next

            err_nag = max(0.0, self.f_fn(x_nag) - self.f_star)
            nag_errors.append(err_nag)

            e_k = (t_k * t_k) * err_nag + 0.5 * self.L * vec_norm2_sq(
                vec_sub(z_nag, self.x_star)
            )
            if e_k > lyapunov_energies[-1] + 1e-10:
                lyapunov_monotone = False
            lyapunov_energies.append(e_k)

            # Theoretical bound: f(x_k) - f(x^*) <= 2 L ||x_0 - x^*||^2 / (k + 1)^2
            theo_bound = (4.0 * e_0) / float((k + 1) * (k + 1))
            if err_nag > theo_bound + 1e-10:
                bound_holds = False

            # 2. Standard Gradient Descent step
            g_gd = self.grad_fn(x_gd)
            x_gd = vec_sub(x_gd, vec_scale(1.0 / self.L, g_gd))
            err_gd = max(0.0, self.f_fn(x_gd) - self.f_star)
            gd_errors.append(err_gd)

        return NAGTrajectoryResult(
            final_x_nag=x_nag,
            final_x_gd=x_gd,
            nag_errors=tuple(nag_errors),
            gd_errors=tuple(gd_errors),
            lyapunov_energies=tuple(lyapunov_energies),
            lyapunov_monotone=lyapunov_monotone,
            theoretical_nag_bound_holds=bound_holds,
        )


# ============================================================================
# 2. BREGMAN MIRROR DESCENT & EXPONENTIATED GRADIENT ON THE SIMPLEX
# ============================================================================

@dataclass(frozen=True)
class MirrorDescentResult:
    """Result of Entropic Mirror Descent (Exponentiated Gradient) on Delta_n."""
    best_x: Vector
    average_x: Vector
    best_objective: float
    empirical_gap: float
    theoretical_regret_bound: float


class MirrorDescentSimplex:
    """Entropic Bregman Mirror Descent (Exponentiated Gradient) over Delta_n.

    Mirror map:
        psi(x) = sum_{i=1}^n x_i ln(x_i)
    Bregman divergence:
        D_psi(x || y) = D_KL(x || y) = sum_{i=1}^n x_i ln(x_i / y_i)
    which is 1-strongly convex on Delta_n with respect to the l_1 norm ||.||_1
    by Pinsker's inequality, yielding dual norm ||grad||_* = ||grad||_infty.
    """

    def __init__(self, dimension: int):
        if dimension < 2:
            raise ValueError("Simplex dimension n must be at least 2.")
        self.n = dimension

    @staticmethod
    def kl_divergence(p: Sequence[float], q: Sequence[float]) -> float:
        """Compute Kullback-Leibler Bregman divergence D_KL(p || q)."""
        total = 0.0
        for pi, qi in zip(p, q):
            if pi > 1e-16:
                total += pi * math.log(pi / max(qi, 1e-16))
        return total

    def optimize(
        self,
        f_fn: Callable[[Sequence[float]], float],
        grad_fn: Callable[[Sequence[float]], Vector],
        lipschitz_linf: float,
        num_steps: int = 200,
        f_star_lower_bound: float = 0.0,
    ) -> MirrorDescentResult:
        """Run Entropic Mirror Descent starting from the uniform distribution x_0 = (1/n, ..., 1/n)."""
        x: Vector = tuple(1.0 / self.n for _ in range(self.n))
        eta = math.sqrt(2.0 * math.log(self.n)) / (
            lipschitz_linf * math.sqrt(float(num_steps))
        )

        best_x = x
        best_val = f_fn(x)
        avg_accum = [0.0] * self.n

        for _ in range(num_steps):
            val = f_fn(x)
            if val < best_val:
                best_val = val
                best_x = x
            for i in range(self.n):
                avg_accum[i] += x[i] / float(num_steps)

            g = grad_fn(x)
            # Stabilized multiplicative update: x_{i} <- x_i * exp(-eta * (g_i - min_j g_j))
            min_g = min(g)
            weights = [x[i] * math.exp(-eta * (g[i] - min_g)) for i in range(self.n)]
            z_norm = sum(weights)
            x = tuple(w / z_norm for w in weights)

        avg_x = tuple(avg_accum)
        avg_val = f_fn(avg_x)
        if avg_val < best_val:
            best_val = avg_val
            best_x = avg_x

        theo_bound = lipschitz_linf * math.sqrt(
            2.0 * math.log(self.n) / float(num_steps)
        )
        return MirrorDescentResult(
            best_x=best_x,
            average_x=avg_x,
            best_objective=best_val,
            empirical_gap=best_val - f_star_lower_bound,
            theoretical_regret_bound=theo_bound,
        )


# ============================================================================
# 3. FRANK-WOLFE CONDITIONAL GRADIENT OPTIMIZER
# ============================================================================

@dataclass(frozen=True)
class FrankWolfeResult:
    """Result and duality gap trace of Frank-Wolfe Conditional Gradient."""
    final_x: Vector
    final_objective: float
    duality_gaps: Tuple[float, ...]
    min_duality_gap: float


class FrankWolfeOptimizer:
    """Projection-Free Conditional Gradient (Frank-Wolfe 1956 / Jaggi 2013) Optimizer."""

    @staticmethod
    def lmo_probability_simplex(grad: Sequence[float]) -> Vector:
        """Linear Minimization Oracle over Delta_n: argmin_{s in Delta_n} <grad, s>."""
        n = len(grad)
        best_idx = min(range(n), key=lambda i: grad[i])
        return tuple(1.0 if i == best_idx else 0.0 for i in range(n))

    @staticmethod
    def lmo_l1_ball(grad: Sequence[float], radius: float = 1.0) -> Vector:
        """Linear Minimization Oracle over l_1 ball B_1(radius): argmin_{||s||_1 <= R} <grad, s>."""
        n = len(grad)
        best_idx = max(range(n), key=lambda i: abs(grad[i]))
        if grad[best_idx] == 0.0:
            return tuple(0.0 for _ in range(n))
        sign = -radius if grad[best_idx] > 0.0 else radius
        return tuple(sign if i == best_idx else 0.0 for i in range(n))

    @classmethod
    def optimize(
        cls,
        f_fn: Callable[[Sequence[float]], float],
        grad_fn: Callable[[Sequence[float]], Vector],
        lmo_fn: Callable[[Sequence[float]], Vector],
        x0: Sequence[float],
        num_steps: int = 150,
    ) -> FrankWolfeResult:
        """Run Frank-Wolfe with step-size gamma_k = 2 / (k + 2) and track duality gaps."""
        x: Vector = tuple(x0)
        gaps: List[float] = []

        for k in range(num_steps):
            g = grad_fn(x)
            s_k = lmo_fn(g)
            # Frank-Wolfe duality gap: g(x_k) = <grad f(x_k), x_k - s_k> >= f(x_k) - f(x^*)
            gap_k = vec_dot(g, vec_sub(x, s_k))
            gaps.append(gap_k)
            gamma = 2.0 / float(k + 2)
            x = vec_add(vec_scale(1.0 - gamma, x), vec_scale(gamma, s_k))

        g_final = grad_fn(x)
        s_final = lmo_fn(g_final)
        gaps.append(vec_dot(g_final, vec_sub(x, s_final)))

        return FrankWolfeResult(
            final_x=x,
            final_objective=f_fn(x),
            duality_gaps=tuple(gaps),
            min_duality_gap=min(gaps),
        )


# ============================================================================
# 4. AMARI NATURAL GRADIENT DESCENT ON GAUSSIAN STATISTICAL MANIFOLDS
# ============================================================================

@dataclass(frozen=True)
class NaturalGradientComparison:
    """Comparison of Amari Natural Gradient vs Euclidean Gradient on N(mu, sigma^2)."""
    final_theta_natural: Tuple[float, float]
    final_theta_euclidean: Tuple[float, float]
    kl_loss_natural: float
    kl_loss_euclidean: float
    reparameterization_invariance_error: float


class NaturalGradientFisher:
    """Amari (1998) Natural Gradient Descent on the Gaussian Manifold M = {N(mu, v)}.

    In coordinate system theta = (mu, v) where v = sigma^2 > 0:
        Log-density: l(x; mu, v) = -0.5 ln(2 pi v) - (x - mu)^2 / (2 v)
        Exact Fisher Information Matrix:
            G(mu, v) = diag(1 / v, 1 / (2 v^2))
        Inverse Fisher Metric:
            G(mu, v)^{-1} = diag(v, 2 v^2)

    In alternative coordinate system xi = (mu, sigma) where sigma = sqrt(v) > 0:
        Exact Fisher Information Matrix:
            G_xi(mu, sigma) = diag(1 / sigma^2, 2 / sigma^2)
        Inverse Fisher Metric:
            G_xi(mu, sigma)^{-1} = diag(sigma^2, sigma^2 / 2)
    """

    @staticmethod
    def kl_divergence_gaussians(
        mu: float, v: float, mu_star: float, v_star: float
    ) -> float:
        """Compute exact KL divergence L(mu, v) = D_KL(N(mu, v) || N(mu_star, v_star))."""
        return 0.5 * (
            math.log(v_star / v)
            + (v + (mu - mu_star) ** 2) / v_star
            - 1.0
        )

    @staticmethod
    def euclidean_grad_mu_v(
        mu: float, v: float, mu_star: float, v_star: float
    ) -> Tuple[float, float]:
        """Exact Euclidean gradient (dL/dmu, dL/dv) of D_KL(N(mu, v) || N(mu*, v*))."""
        d_mu = (mu - mu_star) / v_star
        d_v = 0.5 * (1.0 / v_star - 1.0 / v)
        return (d_mu, d_v)

    @classmethod
    def natural_grad_mu_v(
        cls, mu: float, v: float, mu_star: float, v_star: float
    ) -> Tuple[float, float]:
        """Exact Riemannian Natural Gradient G(mu, v)^{-1} grad_{mu,v} L."""
        d_mu, d_v = cls.euclidean_grad_mu_v(mu, v, mu_star, v_star)
        return (v * d_mu, (2.0 * v * v) * d_v)

    @classmethod
    def verify_coordinate_invariance(
        cls, mu: float, sigma: float, mu_star: float, sigma_star: float
    ) -> float:
        """Verify exact covariance of the Natural Gradient between xi = (mu, sigma)
        and theta = phi(xi) = (mu, sigma^2).

        Under phi(mu, sigma) = (mu, v = sigma^2), the Jacobian is:
            J = diag(1, 2 * sigma).
        Therefore, the pushforward of the natural gradient in (mu, sigma)-coordinates:
            J * (G_xi^{-1} grad_xi L)
        must equal the natural gradient in (mu, v)-coordinates:
            G_theta^{-1} grad_theta L.
        Returns the L2 norm of the difference between the two expressions.
        """
        v = sigma * sigma
        v_star = sigma_star * sigma_star

        # 1. Natural gradient directly in theta = (mu, v) coordinates
        ng_mu_v = cls.natural_grad_mu_v(mu, v, mu_star, v_star)

        # 2. Euclidean gradient in xi = (mu, sigma) coordinates:
        # dL/dsigma = (dL/dv) * (2 * sigma)
        d_mu, d_v = cls.euclidean_grad_mu_v(mu, v, mu_star, v_star)
        d_sigma = d_v * (2.0 * sigma)

        # Apply inverse Fisher metric in (mu, sigma): G_xi^{-1} = diag(sigma^2, sigma^2 / 2)
        ng_xi_mu = (sigma * sigma) * d_mu
        ng_xi_sigma = (0.5 * sigma * sigma) * d_sigma

        # Pushforward via Jacobian J = diag(1, 2 * sigma) to (mu, v) tangent space
        pushforward_mu = 1.0 * ng_xi_mu
        pushforward_v = (2.0 * sigma) * ng_xi_sigma

        err_mu = ng_mu_v[0] - pushforward_mu
        err_v = ng_mu_v[1] - pushforward_v
        return math.hypot(err_mu, err_v)

    @classmethod
    def run_comparison(
        cls,
        mu0: float = 3.5,
        v0: float = 0.04,
        mu_star: float = 0.0,
        v_star: float = 1.0,
        step_size: float = 0.15,
        num_steps: int = 60,
    ) -> NaturalGradientComparison:
        """Compare Natural Gradient vs Euclidean Gradient starting in a high-curvature
        small-variance region (v_0 = 0.04) where Euclidean gradients explode or stall.
        """
        mu_nat, v_nat = mu0, v0
        mu_euc, v_euc = mu0, v0

        # Use smaller stable step size for Euclidean GD to prevent v_euc <= 0 blowup,
        # or project v_euc > 1e-4
        eta_euc = 0.01

        for _ in range(num_steps):
            ng_mu, ng_v = cls.natural_grad_mu_v(mu_nat, v_nat, mu_star, v_star)
            mu_nat -= step_size * ng_mu
            v_nat = max(1e-6, v_nat - step_size * ng_v)

            eg_mu, eg_v = cls.euclidean_grad_mu_v(mu_euc, v_euc, mu_star, v_star)
            mu_euc -= eta_euc * eg_mu
            v_euc = max(1e-6, v_euc - eta_euc * eg_v)

        kl_nat = cls.kl_divergence_gaussians(mu_nat, v_nat, mu_star, v_star)
        kl_euc = cls.kl_divergence_gaussians(mu_euc, v_euc, mu_star, v_star)
        inv_err = cls.verify_coordinate_invariance(
            mu0, math.sqrt(v0), mu_star, math.sqrt(v_star)
        )

        return NaturalGradientComparison(
            final_theta_natural=(mu_nat, v_nat),
            final_theta_euclidean=(mu_euc, v_euc),
            kl_loss_natural=kl_nat,
            kl_loss_euclidean=kl_euc,
            reparameterization_invariance_error=inv_err,
        )


# ============================================================================
# 5. SELF-CONCORDANT LOGARITHMIC BARRIER INTERIOR-POINT LP SOLVER
# ============================================================================

@dataclass(frozen=True)
class InteriorPointResult:
    """Result of Nesterov-Nemirovski Self-Concordant Barrier Interior-Point Method."""
    optimal_x: Vector
    optimal_value: float
    outer_barrier_steps: int
    total_newton_steps: int
    final_duality_gap: float
    strictly_feasible: bool


class InteriorPointBarrierLP:
    """Self-Concordant Logarithmic Barrier Interior-Point Solver for Linear Programs.

    Solves:
        minimize    c^T x
        subject to  a_i^T x <= b_i   for i = 1, ..., m
    using the m-self-concordant logarithmic barrier:
        Phi(x) = - sum_{i=1}^m ln(b_i - a_i^T x).
    """

    def __init__(
        self,
        c: Sequence[float],
        a_mat: Sequence[Sequence[float]],
        b_vec: Sequence[float],
    ):
        self.n = len(c)
        self.m = len(b_vec)
        if len(a_mat) != self.m or any(len(row) != self.n for row in a_mat):
            raise ValueError("Incompatible dimensions in LP A, b, c.")
        self.c: Vector = tuple(float(x) for x in c)
        self.A: Matrix = tuple(
            tuple(float(val) for val in row) for row in a_mat
        )
        self.b: Vector = tuple(float(x) for x in b_vec)

    def slacks(self, x: Sequence[float]) -> Vector:
        """Compute slack vector s_i(x) = b_i - a_i^T x."""
        return tuple(
            self.b[i] - vec_dot(self.A[i], x) for i in range(self.m)
        )

    def is_strictly_feasible(self, x: Sequence[float], tol: float = 1e-12) -> bool:
        return all(s > tol for s in self.slacks(x))

    def barrier_grad_and_hessian(
        self, x: Sequence[float], t: float
    ) -> Tuple[Vector, List[List[float]]]:
        """Compute gradient grad Phi_t(x) and Riemannian metric Hessian grad^2 Phi(x)."""
        s = self.slacks(x)
        grad = [t * self.c[j] for j in range(self.n)]
        hess = [[0.0] * self.n for _ in range(self.n)]

        for i in range(self.m):
            inv_s = 1.0 / s[i]
            inv_s2 = inv_s * inv_s
            ai = self.A[i]
            for j in range(self.n):
                grad[j] += ai[j] * inv_s
                for k in range(self.n):
                    hess[j][k] += ai[j] * ai[k] * inv_s2

        return tuple(grad), hess

    def solve(
        self,
        x0: Sequence[float],
        t0: float = 1.0,
        mu: float = 5.0,
        tol: float = 1e-8,
    ) -> InteriorPointResult:
        """Track the central path x*(t) from t = t0 until duality gap m / t < tol."""
        x: Vector = tuple(float(v) for v in x0)
        if not self.is_strictly_feasible(x):
            raise ValueError("Initial point x0 must lie in the strict interior Ax < b.")

        t = t0
        outer_steps = 0
        total_newton = 0

        while True:
            outer_steps += 1
            # Centering phase via damped self-concordant Newton method
            for _ in range(100):
                grad, hess = self.barrier_grad_and_hessian(x, t)
                neg_grad = [-g for g in grad]
                dx = solve_linear_system(hess, neg_grad)

                # Local Riemannian norm (Newton decrement): lambda(x) = sqrt(dx^T H dx)
                h_dx = [
                    sum(hess[j][k] * dx[k] for k in range(self.n))
                    for j in range(self.n)
                ]
                lam_sq = max(0.0, vec_dot(dx, h_dx))
                lam = math.sqrt(lam_sq)

                if lam < 1e-9:
                    break

                total_newton += 1
                # Damped step size alpha = 1 / (1 + lambda(x)) guaranteed to stay inside Dikin ellipsoid
                step_alpha = 1.0 / (1.0 + lam) if lam > 0.25 else 1.0
                x_cand = vec_add(x, vec_scale(step_alpha, dx))
                while not self.is_strictly_feasible(x_cand):
                    step_alpha *= 0.5
                    x_cand = vec_add(x, vec_scale(step_alpha, dx))
                x = x_cand

            gap = float(self.m) / t
            if gap < tol:
                break
            t *= mu

        return InteriorPointResult(
            optimal_x=x,
            optimal_value=vec_dot(self.c, x),
            outer_barrier_steps=outer_steps,
            total_newton_steps=total_newton,
            final_duality_gap=float(self.m) / t,
            strictly_feasible=self.is_strictly_feasible(x, tol=0.0),
        )


if __name__ == "__main__":
    print("=== Self-Test: Continuous Optimization and Information Geometry Companion ===")

    # -------------------------------------------------------------------------
    # Test 1: Nesterov Accelerated Gradient vs GD & Lyapunov Monotonicity
    # -------------------------------------------------------------------------
    # Ill-conditioned quadratic f(x) = 0.5 * sum_{i=1}^n lam_i (x_i - x_i^*)^2
    lambdas = (10.0, 2.0, 0.5, 0.1)
    x_star_quad = (1.0, -2.0, 3.0, -1.5)
    L_quad = max(lambdas)

    def f_quad(x: Sequence[float]) -> float:
        return 0.5 * sum(
            lam * (xi - x_si) ** 2 for lam, xi, x_si in zip(lambdas, x, x_star_quad)
        )

    def grad_quad(x: Sequence[float]) -> Vector:
        return tuple(
            lam * (xi - x_si) for lam, xi, x_si in zip(lambdas, x, x_star_quad)
        )

    nag_solver = NesterovAcceleratedGradient(f_quad, grad_quad, L_quad, x_star_quad)
    nag_res = nag_solver.run_comparison(x0=(0.0, 0.0, 0.0, 0.0), num_steps=80)

    assert nag_res.lyapunov_monotone, (
        "Discrete Nesterov Lyapunov energy E_k must be monotonically non-increasing!"
    )
    assert nag_res.theoretical_nag_bound_holds, (
        "Nesterov O(1/k^2) upper bound must hold at every iteration!"
    )
    assert nag_res.nag_errors[-1] < nag_res.gd_errors[-1] * 0.05, (
        f"NAG final error {nag_res.nag_errors[-1]} must be significantly smaller than "
        f"GD error {nag_res.gd_errors[-1]}"
    )
    print(
        f"[PASS] NesterovAcceleratedGradient verified: Lyapunov monotone=True, "
        f"NAG err={nag_res.nag_errors[-1]:.2e} << GD err={nag_res.gd_errors[-1]:.2e}."
    )

    # -------------------------------------------------------------------------
    # Test 2: Bregman Entropic Mirror Descent (Exponentiated Gradient) on Simplex
    # -------------------------------------------------------------------------
    # Minimize f(x) = 0.5 * ||x - p_target||_2^2 over x in Delta_8 where p_target in Delta_8
    p_target = (0.45, 0.25, 0.15, 0.05, 0.04, 0.03, 0.02, 0.01)
    md_simplex = MirrorDescentSimplex(dimension=8)
    md_res = md_simplex.optimize(
        f_fn=lambda x: 0.5 * sum((xi - pi) ** 2 for xi, pi in zip(x, p_target)),
        grad_fn=lambda x: tuple(xi - pi for xi, pi in zip(x, p_target)),
        lipschitz_linf=1.0,
        num_steps=300,
        f_star_lower_bound=0.0,
    )
    assert abs(sum(md_res.best_x) - 1.0) < 1e-12, "Simplex iterate must sum to 1."
    assert md_res.empirical_gap <= md_res.theoretical_regret_bound, (
        f"Mirror descent gap {md_res.empirical_gap} exceeded bound {md_res.theoretical_regret_bound}"
    )
    print(
        f"[PASS] MirrorDescentSimplex verified: empirical gap={md_res.empirical_gap:.4e} "
        f"<= O(sqrt(ln n / T)) bound={md_res.theoretical_regret_bound:.4e}."
    )

    # -------------------------------------------------------------------------
    # Test 3: Frank-Wolfe Conditional Gradient over Probability Simplex
    # -------------------------------------------------------------------------
    fw_res = FrankWolfeOptimizer.optimize(
        f_fn=lambda x: 0.5 * sum((xi - pi) ** 2 for xi, pi in zip(x, p_target)),
        grad_fn=lambda x: tuple(xi - pi for xi, pi in zip(x, p_target)),
        lmo_fn=FrankWolfeOptimizer.lmo_probability_simplex,
        x0=tuple(1.0 / 8.0 for _ in range(8)),
        num_steps=150,
    )
    assert fw_res.min_duality_gap < 0.02, (
        f"Frank-Wolfe duality gap {fw_res.min_duality_gap} did not converge as O(1/k)."
    )
    assert fw_res.final_objective <= fw_res.duality_gaps[-1] + 1e-12, (
        "Frank-Wolfe duality gap must upper-bound suboptimality f(x_k) - f(x*)."
    )
    print(
        f"[PASS] FrankWolfeOptimizer verified: final obj={fw_res.final_objective:.4e} "
        f"<= duality gap certificate={fw_res.duality_gaps[-1]:.4e}."
    )

    # -------------------------------------------------------------------------
    # Test 4: Amari Natural Gradient on Gaussian Statistical Manifold
    # -------------------------------------------------------------------------
    ng_comp = NaturalGradientFisher.run_comparison(
        mu0=3.5, v0=0.04, mu_star=0.0, v_star=1.0, step_size=0.15, num_steps=80
    )
    assert ng_comp.reparameterization_invariance_error < 1e-12, (
        f"Natural gradient coordinate invariance failed: err={ng_comp.reparameterization_invariance_error}"
    )
    assert ng_comp.kl_loss_natural < 1e-5 and ng_comp.kl_loss_natural < ng_comp.kl_loss_euclidean * 0.01, (
        f"Natural gradient KL loss {ng_comp.kl_loss_natural} did not outperform "
        f"Euclidean GD {ng_comp.kl_loss_euclidean}"
    )
    print(
        f"[PASS] NaturalGradientFisher verified: KL_nat={ng_comp.kl_loss_natural:.2e} "
        f"<< KL_euc={ng_comp.kl_loss_euclidean:.2e}, "
        f"coordinate invariance err={ng_comp.reparameterization_invariance_error:.1e}."
    )

    # -------------------------------------------------------------------------
    # Test 5: Self-Concordant Logarithmic Barrier Interior-Point LP Solver
    # -------------------------------------------------------------------------
    # LP: maximize 3 x_1 + 2 x_2  <=>  minimize -3 x_1 - 2 x_2
    # s.t.  2 x_1 + x_2 <= 18
    #       2 x_1 + 3 x_2 <= 42
    #       3 x_1 + x_2 <= 24
    #       x_1 >= 0, x_2 >= 0
    # Exact vertex optimum is at (x_1, x_2) = (3, 12) with objective -3(3) - 2(12) = -33.0!
    c_lp = (-3.0, -2.0)
    a_lp = [
        [2.0, 1.0],
        [2.0, 3.0],
        [3.0, 1.0],
        [-1.0, 0.0],
        [0.0, -1.0],
    ]
    b_lp = (18.0, 42.0, 24.0, 0.0, 0.0)
    ipm_solver = InteriorPointBarrierLP(c_lp, a_lp, b_lp)
    ipm_res = ipm_solver.solve(x0=(1.0, 1.0), t0=1.0, mu=5.0, tol=1e-8)

    assert ipm_res.strictly_feasible, "Interior-point solution must remain strictly feasible."
    assert abs(ipm_res.optimal_value - (-33.0)) < 1e-6, (
        f"IPM optimal value {ipm_res.optimal_value} != exact -33.0"
    )
    assert (
        abs(ipm_res.optimal_x[0] - 3.0) < 1e-6
        and abs(ipm_res.optimal_x[1] - 12.0) < 1e-6
    ), f"IPM optimal point {ipm_res.optimal_x} != (3.0, 12.0)"
    print(
        f"[PASS] InteriorPointBarrierLP verified: x*={tuple(round(v, 6) for v in ipm_res.optimal_x)}, "
        f"obj={ipm_res.optimal_value:.6f} (exact -33.0), gap={ipm_res.final_duality_gap:.2e}."
    )

    print("All Continuous Optimization and Information Geometry self-tests PASSED successfully!")
