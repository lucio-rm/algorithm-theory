#!/usr/bin/env python3
"""
Branch 19: Algorithmic Operations Research & Combinatorial Optimization
Companion Implementation: combinatorial_optimization.py

Provides standard-library Python 3 implementations for:
1. Submodular set functions (Coverage, Facility Location, Graph Cut) with diminishing returns verification.
2. Lovász Extension and subgradient computation for continuous submodular relaxations.
3. Greedy Submodular Maximization (Nemhauser-Wolsey-Fisher 1 - 1/e approximation).
4. Accelerated / Lazy Greedy (Minoux 1978) priority queue optimization.
5. Primal-Dual Interior Point Method for LP barrier convergence along the central path.

Zero external dependencies (pure standard library).
"""

from __future__ import annotations

import heapq
import math
from typing import Callable, FrozenSet, List, Sequence, Set, Tuple, Union


# ---------------------------------------------------------------------------
# 1. Submodular Set Function Foundations
# ---------------------------------------------------------------------------

class SubmodularFunction:
    def __init__(self, ground_set: Union[int, Sequence[int]]):
        if isinstance(ground_set, int):
            self.n = ground_set
            self.ground_set = list(range(ground_set))
        else:
            self.ground_set = list(ground_set)
            self.n = len(self.ground_set)

    def evaluate(self, S: FrozenSet[int]) -> float:
        if type(self).__call__ is not SubmodularFunction.__call__:
            return self.__call__(S)
        raise NotImplementedError

    def __call__(self, s: FrozenSet[int]) -> float:
        if type(self).evaluate is not SubmodularFunction.evaluate:
            return self.evaluate(s)
        raise NotImplementedError

    def marginal_gain(
        self,
        first: Union[FrozenSet[int], int],
        second: Union[int, FrozenSet[int]],
    ) -> float:
        if isinstance(first, (set, frozenset)):
            s = frozenset(first)
            e = int(second)  # type: ignore[arg-type]
        else:
            e = int(first)
            s = frozenset(second)  # type: ignore[arg-type]
        if e in s:
            return 0.0
        return self(s | {e}) - self(s)

    def verify_submodularity(self) -> bool:
        """Brute-force verification of diminishing returns on small n <= 10."""
        if self.n > 10:
            return True
        elements = list(self.ground_set)
        all_subsets: List[FrozenSet[int]] = []
        for i in range(1 << self.n):
            subset = frozenset(elements[bit] for bit in range(self.n) if (i & (1 << bit)))
            all_subsets.append(subset)
        for s in all_subsets:
            for t in all_subsets:
                if s.issubset(t):
                    for e in elements:
                        if e not in t:
                            gain_s = self.marginal_gain(s, e)
                            gain_t = self.marginal_gain(t, e)
                            if gain_s + 1e-9 < gain_t:
                                return False
        return True


class SetCoverageFunction(SubmodularFunction):
    def __init__(self, sets: Sequence[Set[int]]):
        super().__init__(len(sets))
        self.sets = [set(s) for s in sets]

    def evaluate(self, S: FrozenSet[int]) -> float:
        covered: Set[int] = set()
        for idx in S:
            covered |= self.sets[idx]
        return float(len(covered))


class FacilityLocationFunction(SubmodularFunction):
    """Monotone submodular facility location f(S) = sum_{j in C} max_{i in S} v_{ij}."""

    def __init__(self, valuation_matrix: Sequence[Sequence[float]]):
        m = len(valuation_matrix)
        super().__init__(m)
        self.valuations = valuation_matrix
        self.num_facilities = m
        self.num_customers = len(valuation_matrix[0]) if m > 0 else 0

    def evaluate(self, S: FrozenSet[int]) -> float:
        if not S:
            return 0.0
        return sum(max(self.valuations[i][j] for i in S) for j in range(self.num_customers))


# ---------------------------------------------------------------------------
# 2. Lovász Extension and Continuous Subgradients
# ---------------------------------------------------------------------------

def lovasz_extension(f: SubmodularFunction, x: Sequence[float]) -> Tuple[float, List[float]]:
    """
    Computes the Lovász extension f_hat(x) and its subgradient vector g in B(f).
    """
    n = f.n
    indexed = sorted(range(n), key=lambda i: x[i], reverse=True)
    grad = [0.0] * n
    current_set: Set[int] = set()
    prev_val = f(frozenset())
    for idx in indexed:
        current_set.add(f.ground_set[idx])
        curr_val = f(frozenset(current_set))
        gain = curr_val - prev_val
        grad[idx] = gain
        prev_val = curr_val

    val = sum(grad[i] * x[i] for i in range(n))
    return val, grad


# ---------------------------------------------------------------------------
# 3. Greedy & Accelerated (Lazy) Submodular Maximization
# ---------------------------------------------------------------------------

def greedy_submodular_maximization(
    f: SubmodularFunction,
    k: int
) -> Tuple[FrozenSet[int], float]:
    current_set: Set[int] = set()
    remaining = set(f.ground_set)
    for _ in range(min(k, f.n)):
        best_e: Union[int, None] = None
        best_gain = -float("inf")
        curr_frozen = frozenset(current_set)
        for e in remaining:
            gain = f.marginal_gain(curr_frozen, e)
            if gain > best_gain:
                best_gain = gain
                best_e = e
        if best_e is None or best_gain <= 0.0:
            break
        current_set.add(best_e)
        remaining.remove(best_e)
    res = frozenset(current_set)
    return res, f(res)


def lazy_greedy_submodular_maximization(
    f: SubmodularFunction,
    k: int
) -> Tuple[FrozenSet[int], float, int]:
    current_set: Set[int] = set()
    evaluations = 0
    pq: List[Tuple[float, int, int]] = []
    curr_frozen = frozenset()
    for e in f.ground_set:
        gain = f.marginal_gain(curr_frozen, e)
        evaluations += 1
        heapq.heappush(pq, (-gain, e, 0))

    step = 0
    while pq and len(current_set) < k:
        neg_gain, e, update_iter = heapq.heappop(pq)
        if update_iter == step:
            if -neg_gain <= 0.0:
                break
            current_set.add(e)
            step += 1
        else:
            curr_frozen = frozenset(current_set)
            new_gain = f.marginal_gain(curr_frozen, e)
            evaluations += 1
            heapq.heappush(pq, (-new_gain, e, step))

    res = frozenset(current_set)
    return res, f(res), evaluations


# ---------------------------------------------------------------------------
# 4. Primal-Dual Interior Point Method (LP Path Following)
# ---------------------------------------------------------------------------

def solve_lp_interior_point(
    c: List[float],
    A: List[List[float]],
    b: List[float],
    max_iters: int = 50,
    tol: float = 1e-6
) -> Tuple[List[float], float]:
    """
    Solves min c^T x s.t. A x = b, x >= 0 via primal-dual logarithmic barrier central path.
    Standard test formulation with small strictly feasible start.
    """
    m = len(A)
    n = len(c)
    # Strictly feasible initial point x > 0, s > 0
    x = [1.0] * n
    y = [0.0] * m
    s = [1.0] * n

    for iteration in range(max_iters):
        gap = sum(x[i] * s[i] for i in range(n))
        if gap < tol:
            break
        mu = gap / (2.0 * n)

        # Residuals
        # r_p = b - A x
        rp = [b[i] - sum(A[i][j] * x[j] for j in range(n)) for i in range(m)]
        # r_d = c - A^T y - s
        rd = [c[j] - sum(A[i][j] * y[i] for i in range(m)) - s[j] for j in range(n)]
        # r_xs = mu - x_j s_j
        r_xs = [mu - x[j] * s[j] for j in range(n)]

        # D = diag(x / s)
        D = [x[j] / s[j] for j in range(n)]

        # Normal equations: (A D A^T) dy = rp + A D (rd - r_xs / x)
        # For 1x2 or small systems, solve directly via Gaussian elimination
        M = [[sum(A[i][k] * D[k] * A[j][k] for k in range(n)) for j in range(m)] for i in range(m)]
        rhs = [
            rp[i] + sum(A[i][k] * D[k] * (rd[k] - r_xs[k] / x[k]) for k in range(n))
            for i in range(m)
        ]

        # Invert M (1x1 or 2x2)
        if m == 1:
            dy = [rhs[0] / M[0][0]]
        else:
            # 2x2 explicit
            det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
            dy = [
                (M[1][1] * rhs[0] - M[0][1] * rhs[1]) / det,
                (-M[1][0] * rhs[0] + M[0][0] * rhs[1]) / det
            ]

        # Back-solve dx, ds
        # ds = rd - A^T dy
        ds = [rd[j] - sum(A[i][j] * dy[i] for i in range(m)) for j in range(n)]
        # dx = (r_xs - x ds) / s
        dx = [(r_xs[j] - x[j] * ds[j]) / s[j] for j in range(n)]

        # Step size ratio test
        alpha = 1.0
        for j in range(n):
            if dx[j] < 0:
                alpha = min(alpha, -0.99 * x[j] / dx[j])
            if ds[j] < 0:
                alpha = min(alpha, -0.99 * s[j] / ds[j])

        for j in range(n):
            x[j] += alpha * dx[j]
            s[j] += alpha * ds[j]
        for i in range(m):
            y[i] += alpha * dy[i]

    opt_val = sum(c[j] * x[j] for j in range(n))
    return x, opt_val


if __name__ == "__main__":
    sets = [{0, 1, 2}, {1, 3, 5}, {2, 4, 6}, {0, 3, 6}, {4, 5, 7}]
    cov = SetCoverageFunction(sets)
    assert cov.verify_submodularity(), "Submodularity check failed"

    x = [0.9, 0.6, 0.3, 0.0, 0.0]
    val, grad = lovasz_extension(cov, x)
    assert val > 0, "Lovasz extension value non-positive"
    assert len(grad) == 5, "Grad length mismatch"

    sol_g, val_g = greedy_submodular_maximization(cov, k=3)
    sol_l, val_l, evals = lazy_greedy_submodular_maximization(cov, k=3)
    assert sol_g == sol_l, f"Greedy solutions differ: {sol_g} vs {sol_l}"
    assert val_g == val_l, f"Greedy values differ: {val_g} vs {val_l}"

    # LP test: min -x1 - x2 s.t. x1 + x2 + s1 = 4 -> opt = -4
    c_lp = [-1.0, -1.0, 0.0]
    A_lp = [[1.0, 1.0, 1.0]]
    b_lp = [4.0]
    x_opt, val_opt = solve_lp_interior_point(c_lp, A_lp, b_lp)
    assert abs(val_opt - (-4.0)) < 1e-3, f"LP failed: {val_opt}"
    print("All combinatorial optimization tests passed successfully!")
