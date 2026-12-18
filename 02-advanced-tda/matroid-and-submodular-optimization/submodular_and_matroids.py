"""
Matroid Theory and Submodular Optimization — Reference Implementations
======================================================================

Stage 02: Advanced Algorithm Design & Mathematical Paradigms (02-advanced-tda)
Module: matroid-and-submodular-optimization

Implemented Algorithms:
1. Rado-Edmonds Matroid Greedy Algorithm (Uniform, Partition, and Graphic Matroids).
2. Edmonds-Cunningham Matroid Intersection Algorithm (shortest augmenting paths
   in the directed bipartite exchange graph D_{M1, M2}(I) + dual certificate).
3. Nemhauser-Wolsey Monotone Submodular Greedy Maximization (and exact verification
   of the 1 - (1 - 1/k)^k Nemhauser-Wolsey coverage tightness construction).
4. Vondrak's Continuous Greedy on the Multilinear Extension F(x) with deterministic
   Pipage Rounding over a Partition Matroid (recovering 1 - 1/e where discrete
   greedy gets stuck at the 1/2 barrier).
"""

from __future__ import annotations
from abc import ABC, abstractmethod
from collections import deque
import math
import random
from typing import Callable, Dict, Iterable, List, Optional, Sequence, Set, Tuple


# ============================================================================
# 1. Abstract Matroid Oracle & Concrete Matroid Classes
# ============================================================================


class Matroid(ABC):
    """Abstract base class for a finite matroid M = (E, I)."""

    def __init__(self, ground_set: Sequence[int]) -> None:
        self.ground_set: List[int] = list(ground_set)

    @abstractmethod
    def is_independent(self, subset: Set[int]) -> bool:
        """Independence oracle: returns True iff subset in I."""

    def rank(self, subset: Set[int]) -> int:
        """Computes the matroid rank r(subset) via unweighted greedy."""
        indep: Set[int] = set()
        for e in subset:
            candidate = indep | {e}
            if self.is_independent(candidate):
                indep = candidate
        return len(indep)


class UniformMatroid(Matroid):
    """Uniform matroid U_{n, k}: I = {S subseteq E : |S| <= k}."""

    def __init__(self, ground_set: Sequence[int], k: int) -> None:
        super().__init__(ground_set)
        self.k = k

    def is_independent(self, subset: Set[int]) -> bool:
        return len(subset) <= self.k


class PartitionMatroid(Matroid):
    """
    Partition matroid over disjoint blocks B_1, ..., B_m with capacities d_1, ..., d_m.
    """

    def __init__(
        self,
        ground_set: Sequence[int],
        element_to_block: Dict[int, int],
        capacities: Dict[int, int],
    ) -> None:
        super().__init__(ground_set)
        self.element_to_block = dict(element_to_block)
        self.capacities = dict(capacities)

    def is_independent(self, subset: Set[int]) -> bool:
        counts: Dict[int, int] = {}
        for e in subset:
            b = self.element_to_block[e]
            counts[b] = counts.get(b, 0) + 1
            if counts[b] > self.capacities[b]:
                return False
        return True


class GraphicMatroid(Matroid):
    """
    Graphic matroid M(G): ground set is edge indices {0, ..., m-1}, and a subset
    of edges is independent iff it forms an acyclic forest in G = (V, E).
    """

    def __init__(self, num_vertices: int, edges: Sequence[Tuple[int, int]]) -> None:
        super().__init__(range(len(edges)))
        self.num_vertices = num_vertices
        self.edges = list(edges)

    def is_independent(self, subset: Set[int]) -> bool:
        parent = list(range(self.num_vertices))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for edge_idx in subset:
            u, v = self.edges[edge_idx]
            ru, rv = find(u), find(v)
            if ru == rv:
                return False
            parent[ru] = rv
        return True


def rado_edmonds_greedy(
    matroid: Matroid, weights: Dict[int, float]
) -> Tuple[Set[int], float]:
    """
    Rado-Edmonds Matroid Greedy Algorithm for max_{I in M} sum_{e in I} w(e).

    Time Complexity: O(n log n + n * T_ind).
    """
    sorted_elements = sorted(
        matroid.ground_set, key=lambda e: weights.get(e, 0.0), reverse=True
    )
    selected: Set[int] = set()
    total_weight = 0.0
    for e in sorted_elements:
        w = weights.get(e, 0.0)
        if w <= 0.0:
            break
        candidate = selected | {e}
        if matroid.is_independent(candidate):
            selected = candidate
            total_weight += w
    return selected, total_weight


# ============================================================================
# 2. Edmonds-Cunningham Matroid Intersection (M_1 cap M_2)
# ============================================================================


def matroid_intersection(
    m1: Matroid, m2: Matroid
) -> Tuple[Set[int], Set[int]]:
    """
    Computes a maximum-cardinality common independent set I in I_1 cap I_2
    and the dual certificate U subseteq E satisfying |I| = r_1(U) + r_2(E \\ U).

    Uses shortest augmenting paths in the directed exchange graph D_{M1, M2}(I).
    """
    assert m1.ground_set == m2.ground_set, "Matroids must share the same ground set."
    ground = m1.ground_set
    current_i: Set[int] = set()

    while True:
        outside = [x for x in ground if x not in current_i]
        x1 = {x for x in outside if m1.is_independent(current_i | {x})}
        x2 = {x for x in outside if m2.is_independent(current_i | {x})}

        # Trivial 1-element augmentation if X1 cap X2 != empty
        common_free = x1 & x2
        if common_free:
            elem = min(common_free)
            current_i.add(elem)
            continue

        # Build directed exchange graph D_{M1, M2}(I)
        # Arcs y -> x for y in I, x in E \ I if I - {y} + {x} in I_1
        # Arcs x -> y for x in E \ I, y in I if I - {y} + {x} in I_2
        adj: Dict[int, List[int]] = {e: [] for e in ground}
        rev_adj: Dict[int, List[int]] = {e: [] for e in ground}

        for x in outside:
            for y in current_i:
                swapped = (current_i - {y}) | {x}
                if x not in x1 and m1.is_independent(swapped):
                    adj[y].append(x)
                    rev_adj[x].append(y)
                if x not in x2 and m2.is_independent(swapped):
                    adj[x].append(y)
                    rev_adj[y].append(x)

        # BFS for shortest directed path from X1 to X2
        queue: deque[int] = deque(sorted(x1))
        parent: Dict[int, Optional[int]] = {x: None for x in x1}
        target_reached: Optional[int] = None

        while queue:
            u = queue.popleft()
            if u in x2:
                target_reached = u
                break
            for v in adj[u]:
                if v not in parent:
                    parent[v] = u
                    queue.append(v)

        if target_reached is not None:
            # Reconstruct augmenting path and take symmetric difference
            path_nodes: Set[int] = set()
            curr: Optional[int] = target_reached
            while curr is not None:
                path_nodes.add(curr)
                curr = parent[curr]
            current_i ^= path_nodes
        else:
            # No augmenting path exists: compute dual certificate U = vertices that can reach X2
            can_reach_x2: Set[int] = set(x2)
            rev_queue: deque[int] = deque(sorted(x2))
            while rev_queue:
                u = rev_queue.popleft()
                for prev in rev_adj[u]:
                    if prev not in can_reach_x2:
                        can_reach_x2.add(prev)
                        rev_queue.append(prev)
            return current_i, can_reach_x2


# ============================================================================
# 3. Nemhauser-Wolsey Submodular Maximization & Tightness Instance
# ============================================================================


def nemhauser_wolsey_greedy(
    ground_set: Sequence[int],
    f_oracle: Callable[[Set[int]], float],
    k: int,
) -> Tuple[List[int], float]:
    """
    Nemhauser-Wolsey (1978) Greedy Algorithm for maximizing a normalized
    monotone submodular function f(S) subject to |S| <= k.
    """
    selected_set: Set[int] = set()
    selected_order: List[int] = []
    current_val = f_oracle(selected_set)

    for _ in range(min(k, len(ground_set))):
        best_elem: Optional[int] = None
        best_gain = -1.0
        for e in ground_set:
            if e in selected_set:
                continue
            gain = f_oracle(selected_set | {e}) - current_val
            if gain > best_gain + 1e-12:
                best_gain = gain
                best_elem = e
        if best_elem is None or best_gain <= 0.0:
            break
        selected_set.add(best_elem)
        selected_order.append(best_elem)
        current_val += best_gain

    return selected_order, current_val


def build_nemhauser_wolsey_tight_coverage_instance(
    k: int,
) -> Tuple[List[int], Callable[[Set[int]], float]]:
    """
    Constructs the exact Nemhauser-Wolsey (1978) / Feige (1998) 2D orthogonal
    coverage instance on U = [0, 1]^2 with 2k sets:
      - Sets 0 .. k-1 are decoy horizontal strips B_1, ..., B_k (with tiny tie-break
        perturbation so Greedy deterministically selects B_1, ..., B_k).
      - Sets k .. 2k-1 are optimal vertical strips A_1, ..., A_k covering U of measure 1.

    Because A_j and B_i are orthogonal rectangles in [0, 1]^2, for any subset S:
      union(S) has exact measure:
      (# of chosen A_j / k) + (1 - # of chosen A_j / k) * sum_{B_i in S} height(B_i).
    This is an exact measure-coverage function (100% monotone submodular).
    """
    ground_set = list(range(2 * k))
    b_heights = [
        (1.0 / k) * ((1.0 - 1.0 / k) ** i) * (1.0 + 1e-11 * (k - i))
        for i in range(k)
    ]

    def coverage_oracle(subset: Set[int]) -> float:
        num_a = sum(1 for e in subset if k <= e < 2 * k)
        frac_a = num_a / float(k)
        sum_b = sum(b_heights[e] for e in subset if 0 <= e < k)
        return frac_a + (1.0 - frac_a) * sum_b

    return ground_set, coverage_oracle


# ============================================================================
# 4. Multilinear Extension, Continuous Greedy & Pipage Rounding
# ============================================================================


def exact_multilinear_extension(
    ground_set: Sequence[int],
    f_oracle: Callable[[Set[int]], float],
    x: Dict[int, float],
) -> float:
    """
    Computes F(x) = E_{R ~ x}[f(R)] exactly by enumerating 2^n subsets (for small n).
    """
    n = len(ground_set)
    total = 0.0
    for mask in range(1 << n):
        subset: Set[int] = set()
        prob = 1.0
        for bit, e in enumerate(ground_set):
            xe = max(0.0, min(1.0, x.get(e, 0.0)))
            if (mask >> bit) & 1:
                subset.add(e)
                prob *= xe
            else:
                prob *= 1.0 - xe
        if prob > 0.0:
            total += prob * f_oracle(subset)
    return total


def exact_multilinear_gradient(
    ground_set: Sequence[int],
    f_oracle: Callable[[Set[int]], float],
    x: Dict[int, float],
) -> Dict[int, float]:
    """
    Computes partial derivatives dF/dx_e = E_{R ~ x}[f(R + e) - f(R - e)].
    """
    grad: Dict[int, float] = {}
    for e in ground_set:
        x_plus = dict(x)
        x_plus[e] = 1.0
        x_minus = dict(x)
        x_minus[e] = 0.0
        grad[e] = exact_multilinear_extension(
            ground_set, f_oracle, x_plus
        ) - exact_multilinear_extension(ground_set, f_oracle, x_minus)
    return grad


def monte_carlo_multilinear_gradient(
    ground_set: Sequence[int],
    f_oracle: Callable[[Set[int]], float],
    x: Dict[int, float],
    num_samples: int = 250,
    rng: Optional[random.Random] = None,
) -> Dict[int, float]:
    """
    Estimates dF/dx_e via Monte-Carlo sampling of R ~ x.
    """
    if rng is None:
        rng = random.Random(42)
    grad = {e: 0.0 for e in ground_set}
    for _ in range(num_samples):
        sampled = {e for e in ground_set if rng.random() < x.get(e, 0.0)}
        base_val = f_oracle(sampled)
        for e in ground_set:
            if e in sampled:
                grad[e] += base_val - f_oracle(sampled - {e})
            else:
                grad[e] += f_oracle(sampled | {e}) - base_val
    for e in ground_set:
        grad[e] /= float(num_samples)
    return grad


def continuous_greedy_and_pipage_rounding(
    matroid: PartitionMatroid,
    f_oracle: Callable[[Set[int]], float],
    steps: int = 100,
    use_exact_gradient: bool = True,
) -> Tuple[Set[int], float, Dict[int, float]]:
    """
    Vondrak's Continuous Greedy + Deterministic Pipage Rounding over a Partition Matroid.
    """
    ground = matroid.ground_set
    x: Dict[int, float] = {e: 0.0 for e in ground}
    dt = 1.0 / float(steps)

    # Phase 1: Continuous Greedy ODE integration dx/dt = argmax_{v in P(M)} <v, grad F(x)>
    for _ in range(steps):
        if use_exact_gradient and len(ground) <= 12:
            grad = exact_multilinear_gradient(ground, f_oracle, x)
        else:
            grad = monte_carlo_multilinear_gradient(ground, f_oracle, x)
        base_v, _ = rado_edmonds_greedy(matroid, grad)
        for e in base_v:
            x[e] = min(1.0, x[e] + dt)

    fractional_x = dict(x)

    # Phase 2: Deterministic Pipage Rounding within each partition block
    blocks: Dict[int, List[int]] = {}
    for e in ground:
        b = matroid.element_to_block[e]
        blocks.setdefault(b, []).append(e)

    for b, elems in blocks.items():
        while True:
            frac_elems = [
                e for e in elems if 1e-9 < x[e] < 1.0 - 1e-9
            ]
            if len(frac_elems) >= 2:
                i, j = frac_elems[0], frac_elems[1]
                delta_plus = min(1.0 - x[i], x[j])
                delta_minus = min(x[i], 1.0 - x[j])

                x_plus = dict(x)
                x_plus[i] += delta_plus
                x_plus[j] -= delta_plus

                x_minus = dict(x)
                x_minus[i] -= delta_minus
                x_minus[j] += delta_minus

                val_plus = exact_multilinear_extension(ground, f_oracle, x_plus)
                val_minus = exact_multilinear_extension(ground, f_oracle, x_minus)
                if val_plus >= val_minus:
                    x = x_plus
                else:
                    x = x_minus
            elif len(frac_elems) == 1:
                # Single fractional element left in block; round up to 1 if capacity allows
                i = frac_elems[0]
                ones_in_block = sum(1 for e in elems if x[e] >= 1.0 - 1e-9)
                if ones_in_block < matroid.capacities[b]:
                    x[i] = 1.0
                else:
                    x[i] = 0.0
                break
            else:
                break

    rounded_set = {e for e in ground if x[e] >= 0.5}
    return rounded_set, f_oracle(rounded_set), fractional_x


# ============================================================================
# Verification & Unit Tests
# ============================================================================


if __name__ == "__main__":
    print("=== Module 1: Matroid & Submodular Optimization Verification ===")

    # 1. Verify Rado-Edmonds Greedy on Graphic Matroid (MST / Maximum Spanning Forest)
    edges = [(0, 1), (1, 2), (0, 2), (2, 3), (0, 3)]
    weights = {0: 10.0, 1: 20.0, 2: 25.0, 3: 30.0, 4: 15.0}
    graphic_m = GraphicMatroid(num_vertices=4, edges=edges)
    opt_tree, opt_weight = rado_edmonds_greedy(graphic_m, weights)
    # Edges 3 (w=30), 1 (w=20), 2 (w=25) connect {0,1,2,3} with weight 30+25+20 = 75
    assert opt_tree == {1, 2, 3}, f"Expected tree {{1, 2, 3}}, got {opt_tree}"
    assert math.isclose(opt_weight, 75.0), f"Expected 75.0, got {opt_weight}"
    print(f"[PASS] Graphic Matroid Rado-Edmonds Greedy: base={opt_tree}, weight={opt_weight}")

    # 2. Verify Edmonds-Cunningham Matroid Intersection & Min-Max Dual Certificate
    # Bipartite graph matching modeled as intersection of two partition matroids
    bip_edges = [(0, 0), (0, 1), (1, 1), (1, 2), (2, 1)]
    m_left = PartitionMatroid(
        range(len(bip_edges)),
        {idx: u for idx, (u, _) in enumerate(bip_edges)},
        {0: 1, 1: 1, 2: 1},
    )
    m_right = PartitionMatroid(
        range(len(bip_edges)),
        {idx: v for idx, (_, v) in enumerate(bip_edges)},
        {0: 1, 1: 1, 2: 1},
    )
    common_indep, dual_u = matroid_intersection(m_left, m_right)
    dual_bound = m_left.rank(dual_u) + m_right.rank(set(range(len(bip_edges))) - dual_u)
    assert len(common_indep) == 3, f"Expected max matching size 3, got {len(common_indep)}"
    assert len(common_indep) == dual_bound, "Strong Matroid Intersection Duality failed!"
    print(
        f"[PASS] Matroid Intersection Min-Max Duality: |I|={len(common_indep)} == "
        f"r_1(U) + r_2(E\\U)={dual_bound}"
    )

    # 3. Verify Exact Nemhauser-Wolsey Coverage Tightness Instance
    for k_test in [2, 4, 8]:
        ground_nw, oracle_nw = build_nemhauser_wolsey_tight_coverage_instance(k_test)
        greedy_nw, val_nw = nemhauser_wolsey_greedy(ground_nw, oracle_nw, k_test)
        exact_formula = 1.0 - (1.0 - 1.0 / k_test) ** k_test
        opt_val = oracle_nw(set(range(k_test, 2 * k_test)))
        assert math.isclose(opt_val, 1.0, abs_tol=1e-9)
        assert math.isclose(val_nw, exact_formula, rel_tol=1e-7), (
            f"Mismatch: got {val_nw}, expected {exact_formula}"
        )
    print(
        f"[PASS] Nemhauser-Wolsey Exact Tightness Instance (k=8): "
        f"f(S_k)={val_nw:.6f} vs 1-(1-1/k)^k={exact_formula:.6f} (1-1/e={1-1/math.e:.6f})"
    )

    # 4. Verify Section 4.5 Worked Example: Discrete Greedy (1/2) vs Continuous Greedy + Pipage
    # Ground set E = {0: a1, 1: a2, 2: b1, 3: b2}, Partition P1={0,1}, P2={2,3}
    eps = 0.05
    part_m = PartitionMatroid(
        ground_set=[0, 1, 2, 3],
        element_to_block={0: 0, 1: 0, 2: 1, 3: 1},
        capacities={0: 1, 1: 1},
    )

    def partition_coverage_oracle(subset: Set[int]) -> float:
        u1 = 1.0 if (0 in subset or 2 in subset) else 0.0
        u2 = 1.0 if (1 in subset) else 0.0
        u3 = eps if (0 in subset) else 0.0
        return u1 + u2 + u3

    # Discrete Matroid Greedy picks 0 (a1, gain 1+eps), blocking 1 (a2), then 2/3 give gain 0
    disc_set: Set[int] = set()
    for _ in range(2):
        best_e = max(
            [
                e
                for e in part_m.ground_set
                if e not in disc_set and part_m.is_independent(disc_set | {e})
            ],
            key=lambda e: partition_coverage_oracle(disc_set | {e})
            - partition_coverage_oracle(disc_set),
        )
        disc_set.add(best_e)
    disc_val = partition_coverage_oracle(disc_set)
    assert math.isclose(disc_val, 1.0 + eps), f"Expected 1+eps, got {disc_val}"

    cont_set, cont_val, frac_x = continuous_greedy_and_pipage_rounding(
        part_m, partition_coverage_oracle, steps=200, use_exact_gradient=True
    )
    assert cont_set == {1, 2}, f"Expected optimal {{1, 2}} from Pipage Rounding, got {cont_set}"
    assert math.isclose(cont_val, 2.0), f"Expected optimal value 2.0, got {cont_val}"
    print(
        f"[PASS] Partition Matroid Submodular Maximization: "
        f"Discrete Greedy={disc_val:.3f} (ratio {disc_val/2.0:.3f}) vs "
        f"Continuous Greedy + Pipage Rounding={cont_val:.3f} (set={cont_set})"
    )
    print("=== All Module 1 Assertions Passed Successfully ===")
