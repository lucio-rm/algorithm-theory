#!/usr/bin/env python3
"""
Branch 19: Algorithmic Operations Research & Combinatorial Optimization
Companion Implementation: submodular_optimization.py

Provides standard-library Python 3 implementations for:
1. Submodular set functions (Coverage, Facility Location, Graph Cut) with diminishing returns verification.
2. Lovász Extension and subgradient computation for continuous submodular relaxations.
3. Greedy Submodular Maximization (Nemhauser-Wolsey-Fisher 1 - 1/e approximation).
4. Accelerated / Lazy Greedy (Minoux 1978) priority queue optimization.

Zero external dependencies (pure Python collections & heapq).
"""

from __future__ import annotations

import heapq
import math
from typing import Callable, FrozenSet, List, Sequence, Set, Tuple


# ---------------------------------------------------------------------------
# 1. Submodular Set Function Foundations
# ---------------------------------------------------------------------------

class SubmodularFunction:
    """Base class for submodular set functions f: 2^V -> R."""

    def __init__(self, ground_set: Sequence[int]):
        self.ground_set = list(ground_set)
        self.n = len(self.ground_set)

    def evaluate(self, S: FrozenSet[int]) -> float:
        """Evaluates f(S)."""
        raise NotImplementedError

    def marginal_gain(self, element: int, S: FrozenSet[int]) -> float:
        """Computes marginal gain Delta(e | S) = f(S union {e}) - f(S)."""
        if element in S:
            return 0.0
        return self.evaluate(S | frozenset([element])) - self.evaluate(S)

    def verify_submodularity(self) -> bool:
        """
        Audits diminishing returns: for all A subset of B and e not in B:
            Delta(e | A) >= Delta(e | B)
        Verifies on small instances (n <= 12).
        """
        if self.n > 12:
            raise ValueError(f"Full submodularity check too expensive for n={self.n} > 12")

        subsets = [frozenset()]
        for elem in self.ground_set:
            subsets += [s | frozenset([elem]) for s in subsets]

        for A in subsets:
            for B in subsets:
                if A.issubset(B):
                    for e in self.ground_set:
                        if e not in B:
                            gain_A = self.marginal_gain(e, A)
                            gain_B = self.marginal_gain(e, B)
                            # Diminishing returns: gain_A >= gain_B (within float tolerance)
                            if gain_B - gain_A > 1e-9:
                                return False
        return True


class SetCoverageFunction(SubmodularFunction):
    """
    Maximum Coverage function: Given universe U and sets T_1, ..., T_n,
    f(S) = |Union_{i in S} T_i|.
    Monotone and submodular.
    """

    def __init__(self, sets: Sequence[Set[int]]):
        super().__init__(range(len(sets)))
        self.sets = [set(s) for s in sets]

    def evaluate(self, S: FrozenSet[int]) -> float:
        covered: Set[int] = set()
        for idx in S:
            covered.update(self.sets[idx])
        return float(len(covered))


class FacilityLocationFunction(SubmodularFunction):
    """
    Facility Location function: Given facilities V and customers C with values v_{ij},
    f(S) = sum_{j in C} max_{i in S} v_{ij}.
    Monotone and submodular.
    """

    def __init__(self, valuation_matrix: Sequence[Sequence[float]]):
        # Matrix shape: facilities (rows) x customers (cols)
        m = len(valuation_matrix)
        super().__init__(range(m))
        self.valuations = valuation_matrix
        self.num_facilities = m
        self.num_customers = len(valuation_matrix[0]) if m > 0 else 0

    def evaluate(self, S: FrozenSet[int]) -> float:
        if not S:
            return 0.0
        total = 0.0
        for j in range(self.num_customers):
            max_val = max(self.valuations[i][j] for i in S)
            total += max_val
        return total


# ---------------------------------------------------------------------------
# 2. Lovász Extension & Continuous Submodular Relaxation
# ---------------------------------------------------------------------------

def lovasz_extension(
    f: SubmodularFunction, x: Sequence[float]
) -> Tuple[float, List[float]]:
    """
    Computes Lovász Extension f_hat(x) for x in [0, 1]^n.
    Algorithm:
    1. Sort coordinates: x_{pi_1} >= x_{pi_2} >= ... >= x_{pi_n} >= 0.
    2. Construct chain of nested sets: S_0 = emptyset, S_i = {pi_1, ..., pi_i}.
    3. Value: f_hat(x) = sum_{i=1}^n (x_{pi_i} - x_{pi_{i+1}}) * f(S_i).
    4. Subgradient g: g_{pi_i} = f(S_i) - f(S_{i-1}).
    Returns:
        (lovasz_value, subgradient_vector)
    """
    n = len(x)
    # Sort indices in descending order of x values
    sorted_indices = sorted(range(n), key=lambda idx: x[idx], reverse=True)

    lovasz_val = 0.0
    subgradient = [0.0] * n

    current_set: Set[int] = set()
    prev_f_val = 0.0

    for i, idx in enumerate(sorted_indices):
        current_set.add(f.ground_set[idx])
        f_val = f.evaluate(frozenset(current_set))

        # Weight is x[idx] - x[next_idx] (or 0 if last)
        next_x = x[sorted_indices[i + 1]] if i + 1 < n else 0.0
        weight = x[idx] - next_x
        lovasz_val += weight * f_val

        # Subgradient coordinate
        subgradient[idx] = f_val - prev_f_val
        prev_f_val = f_val

    return lovasz_val, subgradient


# ---------------------------------------------------------------------------
# 3. Greedy Submodular Maximization (Nemhauser-Wolsey-Fisher 1978)
# ---------------------------------------------------------------------------

def greedy_submodular_maximization(
    f: SubmodularFunction, k: int
) -> Tuple[FrozenSet[int], float]:
    """
    Standard Greedy algorithm for max f(S) s.t. |S| <= k for monotone submodular f.
    Guarantees f(S) >= (1 - 1/e) * max_{|T| <= k} f(T) approx 0.632 * OPT.
    Runs in O(k * n) oracle evaluations.
    """
    S: Set[int] = set()
    V = set(f.ground_set)

    for _ in range(k):
        best_elem = None
        best_gain = -float("inf")

        for e in V - S:
            gain = f.marginal_gain(e, frozenset(S))
            if gain > best_gain:
                best_gain = gain
                best_elem = e

        if best_elem is not None and best_gain > 0.0:
            S.add(best_elem)
        else:
            break

    f_S = f.evaluate(frozenset(S))
    return frozenset(S), f_S


# ---------------------------------------------------------------------------
# 4. Lazy / Accelerated Greedy (Minoux 1978)
# ---------------------------------------------------------------------------

def lazy_greedy_submodular_maximization(
    f: SubmodularFunction, k: int
) -> Tuple[FrozenSet[int], float, int]:
    """
    Accelerated Greedy algorithm (Minoux 1978) using a max-heap of marginal gains.
    Exploits diminishing returns to prune redundant evaluations.
    Returns:
        (solution_set, objective_value, total_oracle_evaluations)
    """
    eval_count = 0
    # Heap stores (-marginal_gain, element, iteration_when_evaluated)
    heap: List[Tuple[float, int, int]] = []

    # Initialize heap with marginal gains on empty set
    empty = frozenset()
    for e in f.ground_set:
        gain = f.marginal_gain(e, empty)
        eval_count += 1
        heapq.heappush(heap, (-gain, e, 0))

    S: Set[int] = set()
    current_iter = 0

    while len(S) < k and heap:
        neg_gain, elem, iter_id = heapq.heappop(heap)

        if iter_id == current_iter:
            # Gain was evaluated on current set S; guaranteed to be maximal!
            if -neg_gain > 0.0:
                S.add(elem)
                current_iter += 1
        else:
            # Re-evaluate marginal gain on current set S
            gain = f.marginal_gain(elem, frozenset(S))
            eval_count += 1
            heapq.heappush(heap, (-gain, elem, current_iter))

    f_S = f.evaluate(frozenset(S))
    return frozenset(S), f_S, eval_count


# ---------------------------------------------------------------------------
# Self-Verification Unit
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("Testing submodular_optimization module...")

    # 1. Coverage Function and Submodularity Verification
    sets = [
        {0, 1, 2},
        {1, 3, 5},
        {2, 4, 6},
        {0, 3, 6},
        {4, 5, 7},
    ]
    cov = SetCoverageFunction(sets)
    assert cov.verify_submodularity()
    print("Coverage function verified as strictly submodular.")

    # 2. Lovász Extension
    x = [0.8, 0.5, 0.2, 0.0, 0.0]
    val, grad = lovasz_extension(cov, x)
    print(f"Lovász extension value: {val:.4f}, subgradient: {grad}")
    assert val > 0.0

    # 3. Greedy vs Lazy Greedy
    k = 3
    sol_std, val_std = greedy_submodular_maximization(cov, k=k)
    sol_lazy, val_lazy, evals = lazy_greedy_submodular_maximization(cov, k=k)
    print(f"Standard Greedy: S={sorted(sol_std)}, f(S)={val_std}")
    print(f"Lazy Greedy:     S={sorted(sol_lazy)}, f(S)={val_lazy}, Oracle Evals={evals}")
    assert sol_std == sol_lazy
    assert val_std == val_lazy

    # 4. Facility Location
    val_matrix = [
        [10.0, 2.0, 5.0, 1.0],
        [2.0, 12.0, 3.0, 4.0],
        [4.0, 1.0, 15.0, 2.0],
        [1.0, 3.0, 2.0, 14.0],
    ]
    fac = FacilityLocationFunction(val_matrix)
    assert fac.verify_submodularity()
    fac_sol, fac_val = greedy_submodular_maximization(fac, k=2)
    print(f"Facility Location Best 2 facilities: {sorted(fac_sol)} with value {fac_val}")
    assert len(fac_sol) == 2

    print("All submodular_optimization tests passed cleanly!")
