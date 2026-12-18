"""
Mathematical Foundations, Recurrence Verifiers, and Amortized/Probabilistic Simulators.

Module: 00-prerequisites/mathematical-foundations/python/math_and_recurrences.py
Standard Library Only (Python 3).
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class MasterTheoremResult:
    """Structured classification of a recurrence T(n) = a * T(n/b) + Theta(n^d * log^k(n))."""

    a: float
    b: float
    d: float
    k: float
    critical_exponent: float
    case: str
    asymptotic_complexity: str


def solve_master_theorem(a: float, b: float, d: float, k: float = 0.0) -> MasterTheoremResult:
    """
    Classify and solve T(n) = a * T(n / b) + Theta(n^d * log^k(n)) using the Master Theorem.

    Parameters
    ----------
    a : float
        Number of recursive subproblems (must be >= 1).
    b : float
        Subproblem size reduction factor (must be > 1).
    d : float
        Polynomial exponent of the non-recursive work f(n) = Theta(n^d * log^k(n)).
    k : float
        Logarithmic exponent of f(n) (default 0.0).

    Returns
    -------
    MasterTheoremResult
        Classification into Case 1, Case 2, Case 3, or Gap/Inapplicable.
    """
    if a < 1.0 or b <= 1.0:
        raise ValueError("Master Theorem requires a >= 1 and b > 1.")
    if d < 0.0:
        raise ValueError("Exponent d must be non-negative.")

    c_crit = math.log(a, b)
    tol = 1e-9

    if d < c_crit - tol:
        exp_str = f"{c_crit:.4g}"
        return MasterTheoremResult(
            a=a,
            b=b,
            d=d,
            k=k,
            critical_exponent=c_crit,
            case="Case 1 (Leaf-Dominated)",
            asymptotic_complexity=f"Theta(n^{exp_str})",
        )

    if abs(d - c_crit) <= tol:
        exp_str = f"{c_crit:.4g}"
        if k > -1.0 + tol:
            new_k = k + 1.0
            log_part = "log(n)" if abs(new_k - 1.0) <= tol else f"log^{new_k:.4g}(n)"
            return MasterTheoremResult(
                a=a,
                b=b,
                d=d,
                k=k,
                critical_exponent=c_crit,
                case="Case 2 (Balanced Across Levels)",
                asymptotic_complexity=f"Theta(n^{exp_str} * {log_part})",
            )
        if abs(k + 1.0) <= tol:
            return MasterTheoremResult(
                a=a,
                b=b,
                d=d,
                k=k,
                critical_exponent=c_crit,
                case="Case 2 Harmonic Boundary (k = -1)",
                asymptotic_complexity=f"Theta(n^{exp_str} * log(log(n)))",
            )
        return MasterTheoremResult(
            a=a,
            b=b,
            d=d,
            k=k,
            critical_exponent=c_crit,
            case="Case 2 Convergent Log Series (k < -1)",
            asymptotic_complexity=f"Theta(n^{exp_str})",
        )

    # d > c_crit
    exp_str = f"{d:.4g}"
    log_suffix = ""
    if abs(k - 1.0) <= tol:
        log_suffix = " * log(n)"
    elif abs(k) > tol:
        log_suffix = f" * log^{k:.4g}(n)"
    return MasterTheoremResult(
        a=a,
        b=b,
        d=d,
        k=k,
        critical_exponent=c_crit,
        case="Case 3 (Root-Dominated)",
        asymptotic_complexity=f"Theta(n^{exp_str}{log_suffix})",
    )


def solve_akra_bazzi_exponent(
    weights: list[float], scale_factors: list[float], tol: float = 1e-12
) -> float:
    """
    Numerically solve sum_{i=1}^k a_i * b_i^p = 1 for the Akra-Bazzi critical exponent p
    using monotone bisection.
    """
    if len(weights) != len(scale_factors) or not weights:
        raise ValueError("weights and scale_factors must be non-empty lists of equal length.")
    for a_i, b_i in zip(weights, scale_factors):
        if a_i <= 0 or not (0.0 < b_i < 1.0):
            raise ValueError("Require a_i > 0 and 0 < b_i < 1 for all terms.")

    def phi(p: float) -> float:
        return sum(a_i * (b_i**p) for a_i, b_i in zip(weights, scale_factors)) - 1.0

    low, high = -20.0, 20.0
    while phi(low) < 0.0:
        low *= 2.0
    while phi(high) > 0.0:
        high *= 2.0

    for _ in range(100):
        mid = 0.5 * (low + high)
        val = phi(mid)
        if abs(val) < tol:
            return mid
        if val > 0.0:
            low = mid
        else:
            high = mid
    return 0.5 * (low + high)


def evaluate_recurrence_exact(
    n: int,
    a: int,
    b: int,
    f: Callable[[int], float],
    base_value: float = 1.0,
) -> float:
    """
    Evaluate T(n) = a * T(n // b) + f(n) with T(1) = base_value via memoization.
    Useful for verifying asymptotic ratios T(n) / g(n) empirically.
    """
    memo: dict[int, float] = {0: base_value, 1: base_value}

    def _rec(m: int) -> float:
        if m <= 1:
            return base_value
        if m in memo:
            return memo[m]
        res = a * _rec(m // b) + f(m)
        memo[m] = res
        return res

    return _rec(n)


@dataclass
class AmortizedStepRecord:
    """Record of a single operation in the dynamic array potential-method simulation."""

    step: int
    size_after: int
    capacity_after: int
    actual_cost: int
    potential_after: int
    amortized_cost: int


def simulate_dynamic_array_potential(num_insertions: int) -> list[AmortizedStepRecord]:
    """
    Simulate geometric table doubling on a dynamic array starting at capacity 1.
    Potential function: Phi(D_i) = 2 * size_i - capacity_i (with Phi(D_0) = 0).

    Verifies that every single insertion has amortized cost <= 3, even when
    actual resizing cost is O(n).
    """
    size = 0
    capacity = 1
    phi_prev = 0
    records: list[AmortizedStepRecord] = []

    for step in range(1, num_insertions + 1):
        if size == capacity:
            # Resize from capacity to 2 * capacity: copy `size` existing elements + 1 new element
            actual_cost = size + 1
            capacity *= 2
        else:
            actual_cost = 1

        size += 1
        phi_curr = 2 * size - capacity
        amortized_cost = actual_cost + (phi_curr - phi_prev)
        records.append(
            AmortizedStepRecord(
                step=step,
                size_after=size,
                capacity_after=capacity,
                actual_cost=actual_cost,
                potential_after=phi_curr,
                amortized_cost=amortized_cost,
            )
        )
        phi_prev = phi_curr

    return records


def compare_tail_bounds_bernoulli_sum(
    n: int, p: float, delta: float, trials: int = 5000, seed: int = 42
) -> dict[str, float]:
    """
    Compare empirical tail probability Pr[X >= (1 + delta) * mu] for X ~ Binomial(n, p)
    against Markov's Inequality, Chebyshev's Inequality, and the Multiplicative Chernoff Bound.
    """
    rng = random.Random(seed)
    mu = n * p
    variance = n * p * (1.0 - p)
    threshold = (1.0 + delta) * mu

    exceed_count = 0
    for _ in range(trials):
        x = sum(1 for _ in range(n) if rng.random() < p)
        if x >= threshold:
            exceed_count += 1

    empirical_prob = exceed_count / trials
    markov_bound = min(1.0, mu / threshold)
    chebyshev_bound = min(1.0, variance / ((delta * mu) ** 2))
    chernoff_bound = min(
        1.0,
        math.exp(delta * mu) / ((1.0 + delta) ** ((1.0 + delta) * mu)),
    )

    return {
        "empirical_prob": empirical_prob,
        "markov_bound": markov_bound,
        "chebyshev_bound": chebyshev_bound,
        "chernoff_bound": chernoff_bound,
    }


def _run_self_tests() -> None:
    # 1. Master Theorem tests
    r1 = solve_master_theorem(a=7, b=2, d=2)  # Strassen: T(n) = 7T(n/2) + Theta(n^2)
    assert "Case 1" in r1.case
    assert abs(r1.critical_exponent - math.log2(7)) < 1e-9

    r2 = solve_master_theorem(a=2, b=2, d=1, k=0)  # Merge sort: T(n) = 2T(n/2) + Theta(n)
    assert "Case 2" in r2.case
    assert r2.asymptotic_complexity == "Theta(n^1 * log(n))"

    r3 = solve_master_theorem(a=2, b=2, d=1, k=1)  # T(n) = 2T(n/2) + Theta(n log n)
    assert r3.asymptotic_complexity == "Theta(n^1 * log^2(n))"

    r4 = solve_master_theorem(a=3, b=4, d=1, k=1)  # T(n) = 3T(n/4) + Theta(n log n)
    assert "Case 3" in r4.case

    # 2. Akra-Bazzi test: T(n) = T(n/3) + T(2n/3) + n -> p = 1.0
    p_val = solve_akra_bazzi_exponent([1.0, 1.0], [1.0 / 3.0, 2.0 / 3.0])
    assert abs(p_val - 1.0) < 1e-9

    # 3. Exact recurrence verification for T(n) = 2T(n/2) + n: T(2^k) = 2^k * (k + 1)
    for k in range(1, 12):
        n_val = 1 << k
        exact = evaluate_recurrence_exact(n_val, 2, 2, lambda m: float(m), base_value=1.0)
        assert abs(exact - n_val * (k + 1)) < 1e-9

    # 4. Amortized dynamic array potential verification
    records = simulate_dynamic_array_potential(64)
    assert all(rec.potential_after >= 0 for rec in records)
    assert all(rec.amortized_cost <= 3 for rec in records)
    total_actual = sum(rec.actual_cost for rec in records)
    total_amortized = sum(rec.amortized_cost for rec in records)
    assert total_actual <= total_amortized

    # 5. Probability bounds ordering check: empirical <= chernoff <= chebyshev <= markov
    bounds = compare_tail_bounds_bernoulli_sum(n=200, p=0.5, delta=0.3, trials=2000)
    assert (
        bounds["empirical_prob"]
        <= bounds["chernoff_bound"] + 0.01
        <= bounds["chebyshev_bound"] + 0.01
        <= bounds["markov_bound"] + 0.01
    )
    print("math_and_recurrences.py: all self-tests passed.")


if __name__ == "__main__":
    _run_self_tests()
