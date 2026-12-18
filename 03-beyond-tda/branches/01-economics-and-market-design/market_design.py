"""
Economics and Market Design Companion Module:
1. Fisher Market Equilibrium via Eisenberg-Gale Convex Program & KKT Conditions
2. Cobb-Douglas Market Equilibrium (Closed-Form Analytical Solution)
3. Discrete Fair Division: Lipton et al. (2004) Envy-Cycle Elimination for EF1 Allocations
4. Continuous Fair Division: Dubins-Spanier Moving-Knife Proportional Allocation

Pure Python 3 implementation with zero external dependencies.
"""

from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
import math
from typing import Dict, List, Optional, Sequence, Set, Tuple


class FisherMarket:
    """
    Fisher Market Model with Linear Utilities:
    - Buyers i in {0, ..., n-1} with positive budgets w_i > 0.
    - Divisible goods j in {0, ..., m-1} with unit supplies s_j = 1.0.
    - Utility of buyer i is u_i(x_i) = sum_{j} u_{ij} * x_{ij}.
    
    Eisenberg-Gale Convex Program (1959):
        max sum_{i} w_i * ln( sum_{j} u_{ij} * x_{ij} )
        s.t. sum_{i} x_{ij} <= s_j  forall j
             x_{ij} >= 0             forall i, j
             
    Equilibrium properties:
    - Dual variables p_j >= 0 are market clearing prices.
    - If x_{ij} > 0, then u_{ij} / p_j = max_k (u_{ik} / p_k) (bang-per-buck optimality).
    - sum_{j} p_j * x_{ij} = w_i (each buyer exhausts their budget).
    - sum_{i} x_{ij} = s_j for all goods with p_j > 0 (market clears).
    """

    def __init__(
        self,
        budgets: List[float],
        valuations: List[List[float]],
        supplies: Optional[List[float]] = None,
    ) -> None:
        self.n = len(budgets)
        self.m = len(valuations[0])
        self.w = [float(b) for b in budgets]
        self.u = [[float(v) for v in row] for row in valuations]
        self.s = [1.0] * self.m if supplies is None else [float(s) for s in supplies]
        assert self.n == len(self.u), "Valuation matrix rows must match buyer count."
        assert all(len(row) == self.m for row in self.u), "Inconsistent good count."

    def solve_eisenberg_gale(
        self,
        max_iters: int = 1500,
        tol: float = 1e-7,
        learning_rate: float = 0.05,
    ) -> Tuple[List[List[float]], List[float]]:
        """
        Computes equilibrium allocation X (n x m) and clearing prices p (m)
        using Proportional Response Dynamics (Kelly mechanism) for linear utilities.
        """
        total_wealth = sum(self.w)
        if total_wealth <= 1e-12:
            # Defect 4 Guard: Zero total wealth -> zero prices and zero allocations
            p = [0.0] * self.m
            x = [[0.0] * self.m for _ in range(self.n)]
            return x, p

        # Initialize bids b_{ij} (buyer i's spending on good j)
        b = [[0.0] * self.m for _ in range(self.n)]
        for i in range(self.n):
            if self.w[i] <= 1e-12:
                continue
            pos = [j for j in range(self.m) if self.u[i][j] > 1e-12]
            if pos:
                for j in pos:
                    b[i][j] = self.w[i] / len(pos)
            else:
                for j in range(self.m):
                    b[i][j] = self.w[i] / self.m

        gamma = max(0.1, min(0.9, learning_rate * 10.0)) if 0.0 < learning_rate <= 0.1 else 0.5

        for it in range(max_iters):
            # Market clearing prices: p_j = sum_i b_{ij} / s_j
            p = [sum(b[i][j] for i in range(self.n)) / max(self.s[j], 1e-15) for j in range(self.m)]

            # Allocations: x_{ij} = b_{ij} / p_j
            x = [[b[i][j] / max(p[j], 1e-15) for j in range(self.m)] for i in range(self.n)]

            # Compute proportional response target bids
            new_b = [[0.0] * self.m for _ in range(self.n)]
            max_diff = 0.0
            for i in range(self.n):
                if self.w[i] <= 1e-12:
                    continue
                util_j = [self.u[i][j] * x[i][j] for j in range(self.m)]
                total_util = sum(util_j)
                if total_util > 1e-12:
                    for j in range(self.m):
                        new_b[i][j] = self.w[i] * (util_j[j] / total_util)
                else:
                    pos = [j for j in range(self.m) if self.u[i][j] > 1e-12]
                    count = len(pos) if pos else self.m
                    targets = pos if pos else range(self.m)
                    for j in targets:
                        new_b[i][j] = self.w[i] / count

                for j in range(self.m):
                    max_diff = max(max_diff, abs(new_b[i][j] - b[i][j]))

            # Damped update for convergence stability
            for i in range(self.n):
                if self.w[i] <= 1e-12:
                    continue
                for j in range(self.m):
                    b[i][j] = (1.0 - gamma) * b[i][j] + gamma * new_b[i][j]

            if max_diff < tol and it > 20:
                break

        # Final prices and allocations
        p = [sum(b[i][j] for i in range(self.n)) / max(self.s[j], 1e-15) for j in range(self.m)]
        x = [[b[i][j] / max(p[j], 1e-15) for j in range(self.m)] for i in range(self.n)]
        return x, p

    def verify_kkt_conditions(
        self,
        x: List[List[float]],
        p: List[float],
        tol: float = 0.05,
    ) -> Dict[str, float]:
        """
        Verifies KKT conditions:
        1. Market clearing error: max_j |sum_i x_{ij} - s_j| for p_j > 1e-5 (complementary slackness)
        2. Budget exhaustion error: max_i |sum_j p_j * x_{ij} - w_i|
        3. Bang-per-buck optimality error.
        """
        # Market clearing (complementary slackness: positive price requires exact clearing)
        clearing_err = max(
            abs(sum(x[i][j] for i in range(self.n)) - self.s[j]) if p[j] > 1e-5
            else max(0.0, sum(x[i][j] for i in range(self.n)) - self.s[j])
            for j in range(self.m)
        )

        # Budget exhaustion
        budget_err = max(abs(sum(p[j] * x[i][j] for j in range(self.m)) - self.w[i]) for i in range(self.n))

        # MBB optimality: for each buyer, any good with positive allocation has b_{ij} >= max_k b_{ik} - tol
        mbb_violations = 0.0
        for i in range(self.n):
            if self.w[i] <= 1e-12:
                continue
            ratios = [self.u[i][j] / max(p[j], 1e-12) for j in range(self.m)]
            max_r = max(ratios)
            for j in range(self.m):
                if x[i][j] > 0.01:
                    mbb_violations = max(mbb_violations, max_r - ratios[j])

        return {
            "clearing_error": float(clearing_err),
            "budget_error": float(budget_err),
            "mbb_violation": float(mbb_violations),
        }


class CobbDouglasMarket:
    """
    Closed-form Arrow-Debreu Fisher Market with Cobb-Douglas Preferences:
    u_i(x_i) = prod_j (x_{ij} ** alpha_{ij}), where sum_j alpha_{ij} = 1.
    
    Theorem:
    In a Cobb-Douglas Fisher market, each buyer i spends exactly alpha_{ij} * w_i
    on good j, regardless of prices.
    Clearing price is: p_j = (sum_i alpha_{ij} * w_i) / s_j
    Allocation is:     x_{ij} = (alpha_{ij} * w_i) / p_j
    """

    @staticmethod
    def solve(
        budgets: List[float],
        alphas: List[List[float]],
        supplies: Optional[List[float]] = None,
    ) -> Tuple[List[List[float]], List[float]]:
        n = len(budgets)
        m = len(alphas[0])
        s = [1.0] * m if supplies is None else supplies

        # Clearing prices
        prices = [0.0] * m
        for j in range(m):
            expenditure_on_j = sum(alphas[i][j] * budgets[i] for i in range(n))
            prices[j] = expenditure_on_j / s[j] if s[j] > 1e-15 else 0.0

        # Equilibrium allocations
        x = [[0.0] * m for _ in range(n)]
        for i in range(n):
            for j in range(m):
                if prices[j] > 1e-15:
                    x[i][j] = (alphas[i][j] * budgets[i]) / prices[j]
                else:
                    x[i][j] = 0.0

        return x, prices


class FairDivisionEF1:
    r"""
    Discrete Indivisible Goods Fair Division:
    Envy-Cycle Elimination Algorithm (Lipton, Markakis, Mossel & Saberi, EC 2004).
    
    Guarantees an allocation that is Envy-Free up to One Item (EF1):
    For every pair of agents (i, j), either u_i(A_i) >= u_i(A_j), or
    there exists an item g in A_j such that u_i(A_i) >= u_i(A_j \ {g}).
    """

    @staticmethod
    def allocate(
        n: int,
        m: int,
        valuations: List[List[float]],
    ) -> List[List[int]]:
        """
        Allocates m items among n agents using Envy-Cycle Elimination.
        Returns bundles: List of item indices assigned to each agent.
        """
        bundles: List[List[int]] = [[] for _ in range(n)]

        def bundle_utility(agent: int, bundle: List[int]) -> float:
            return sum(valuations[agent][item] for item in bundle)

        def build_envy_graph() -> List[List[int]]:
            # adj[i] contains all j such that agent i strictly envies agent j
            adj: List[List[int]] = [[] for _ in range(n)]
            for i in range(n):
                u_self = bundle_utility(i, bundles[i])
                for j in range(n):
                    if i != j:
                        if bundle_utility(i, bundles[j]) > u_self + 1e-9:
                            adj[i].append(j)
            return adj

        def find_cycle(adj: List[List[int]]) -> Optional[List[int]]:
            visited = [0] * n  # 0: unvisited, 1: on stack, 2: visited
            parent = [-1] * n

            def dfs(u: int) -> Optional[List[int]]:
                visited[u] = 1
                for v in adj[u]:
                    if visited[v] == 1:
                        # Cycle detected: backtrack from u to v
                        cycle = [v]
                        curr = u
                        while curr != v:
                            cycle.append(curr)
                            curr = parent[curr]
                        cycle.reverse()
                        return cycle
                    elif visited[v] == 0:
                        parent[v] = u
                        res = dfs(v)
                        if res is not None:
                            return res
                visited[u] = 2
                return None

            for i in range(n):
                if visited[i] == 0:
                    c = dfs(i)
                    if c is not None:
                        return c
            return None

        # Process each item one by one
        for item in range(m):
            # Step 1: Eliminate all envy cycles by shifting bundles along cycles
            while True:
                adj = build_envy_graph()
                cycle = find_cycle(adj)
                if cycle is None:
                    break
                # Shift bundles backward along cycle:
                # cycle: c_0 -> c_1 -> ... -> c_{k-1} -> c_0
                # agent c_t envies c_{t+1}, so agent c_t receives the bundle of c_{t+1}
                k = len(cycle)
                temp = bundles[cycle[0]]
                for idx in range(k - 1):
                    bundles[cycle[idx]] = bundles[cycle[idx + 1]]
                bundles[cycle[k - 1]] = temp

            # Step 2: Now the envy graph is a DAG, find a source (in-degree 0)
            in_degrees = [0] * n
            for i in range(n):
                for j in adj[i]:
                    in_degrees[j] += 1

            unenvied_agents = [i for i in range(n) if in_degrees[i] == 0]
            assert len(unenvied_agents) > 0, "Acyclic graph must have at least one source."
            chosen_agent = unenvied_agents[0]

            # Step 3: Allocate item to the unenvied agent
            bundles[chosen_agent].append(item)

        return bundles

    @staticmethod
    def is_ef1(
        n: int,
        bundles: List[List[int]],
        valuations: List[List[float]],
    ) -> bool:
        """
        Checks whether the given allocation satisfies the EF1 property.
        """
        def val(agent: int, bundle: List[int]) -> float:
            return sum(valuations[agent][item] for item in bundle)

        for i in range(n):
            u_i = val(i, bundles[i])
            for j in range(n):
                if i == j:
                    continue
                u_j = val(i, bundles[j])
                if u_i >= u_j - 1e-9:
                    continue  # No envy

                # Check if envy is eliminated by removing at least one item from j's bundle
                can_eliminate = False
                for g in bundles[j]:
                    reduced_bundle = [item for item in bundles[j] if item != g]
                    if u_i >= val(i, reduced_bundle) - 1e-9:
                        can_eliminate = True
                        break

                if not can_eliminate:
                    return False

        return True


class CakeCuttingProtocols:
    """
    Continuous Fair Division (Cake-Cutting):
    Dubins-Spanier Moving-Knife Protocol (1961):
    Achieves a proportional allocation among n players on the interval [0, 1].
    Each player receives a piece S_i such that mu_i(S_i) >= 1/n.
    """

    @staticmethod
    def dubins_spanier_proportional(
        densities: List[List[float]],
        num_pieces: int = 1000,
    ) -> List[Tuple[float, float]]:
        """
        Simulates Dubins-Spanier for piecewise constant value densities over [0, 1].
        densities[i]: list of length num_pieces representing f_i(x).
        Returns list of intervals (left, right) allocated to each player.
        """
        n = len(densities)
        dx = 1.0 / num_pieces

        # Total value for each agent
        total_vals = [sum(row) * dx for row in densities]
        target_vals = [tv / n for tv in total_vals]

        allocations: List[Tuple[float, float]] = [(0.0, 0.0)] * n
        unallocated_agents = set(range(n))
        left_bound = 0.0

        for round_idx in range(n - 1):
            # Move knife from left_bound until some agent shouts 'STOP'
            best_agent = -1
            earliest_cut = 1.0

            for agent in unallocated_agents:
                # Find the mark where agent achieves target_vals[agent] from left_bound
                acc = 0.0
                cut = left_bound
                start_step = int(left_bound * num_pieces)
                for step in range(start_step, num_pieces):
                    acc += densities[agent][step] * dx
                    if acc >= target_vals[agent] - 1e-9:
                        cut = (step + 1) * dx
                        break
                else:
                    cut = 1.0

                if cut < earliest_cut:
                    earliest_cut = cut
                    best_agent = agent

            assert best_agent != -1
            allocations[best_agent] = (left_bound, min(1.0, earliest_cut))
            unallocated_agents.remove(best_agent)
            left_bound = earliest_cut

        # Last agent receives the remainder [left_bound, 1.0]
        last_agent = list(unallocated_agents)[0]
        allocations[last_agent] = (left_bound, 1.0)
        return allocations


def run_tests() -> None:
    """Self-contained test battery for market design and fair division algorithms."""
    # 1. Fisher Market with Linear Utilities
    budgets = [10.0, 20.0]
    valuations = [
        [4.0, 2.0],  # Buyer 0 prefers Good 0
        [1.0, 5.0],  # Buyer 1 prefers Good 1
    ]
    market = FisherMarket(budgets, valuations)
    x, p = market.solve_eisenberg_gale()
    assert len(x) == 2 and len(p) == 2, "Dimensions must match"
    # Buyer 0 should consume mostly good 0, Buyer 1 mostly good 1
    assert x[0][0] > 0.5, "Buyer 0 must win majority of good 0"
    assert x[1][1] > 0.5, "Buyer 1 must win majority of good 1"
    kkt = market.verify_kkt_conditions(x, p)
    assert kkt["clearing_error"] < 0.05, f"Market must clear: {kkt}"
    assert kkt["budget_error"] < 1.0, f"Budget exhaustion: {kkt}"

    # 2. Cobb-Douglas Market Analytical Solution
    cb_budgets = [100.0, 200.0]
    alphas = [
        [0.6, 0.4],
        [0.3, 0.7],
    ]
    cb_x, cb_p = CobbDouglasMarket.solve(cb_budgets, alphas)
    # Good 0 total spending: 0.6*100 + 0.3*200 = 60 + 60 = 120 => price 120
    # Good 1 total spending: 0.4*100 + 0.7*200 = 40 + 140 = 180 => price 180
    assert abs(cb_p[0] - 120.0) < 1e-6
    assert abs(cb_p[1] - 180.0) < 1e-6
    assert abs(sum(cb_x[i][0] for i in range(2)) - 1.0) < 1e-6

    # 3. Fair Division EF1 (Lipton et al.)
    n_agents = 3
    n_items = 7
    # 3 agents, 7 items
    val_matrix = [
        [10.0, 5.0, 2.0, 1.0, 0.0, 4.0, 8.0],
        [1.0, 8.0, 7.0, 3.0, 5.0, 2.0, 4.0],
        [4.0, 2.0, 9.0, 6.0, 3.0, 7.0, 1.0],
    ]
    bundles = FairDivisionEF1.allocate(n_agents, n_items, val_matrix)
    assert sum(len(b) for b in bundles) == n_items, "All items must be allocated"
    assert FairDivisionEF1.is_ef1(n_agents, bundles, val_matrix), "Allocation must be EF1"

    # 4. Continuous Fair Division: Dubins-Spanier
    densities = [
        [1.0] * 1000,  # Uniform agent
        [2.0 if k < 500 else 0.0 for k in range(1000)],  # Agent interested in first half
        [0.0 if k < 500 else 2.0 for k in range(1000)],  # Agent interested in second half
    ]
    slices = CakeCuttingProtocols.dubins_spanier_proportional(densities)
    assert len(slices) == 3
    assert abs(slices[0][0] - 0.0) < 1e-6 or abs(slices[1][0] - 0.0) < 1e-6 or abs(slices[2][0] - 0.0) < 1e-6
    # Check total length covers [0, 1]
    sorted_slices = sorted(slices, key=lambda s: s[0])
    assert abs(sorted_slices[0][0]) < 1e-4
    assert abs(sorted_slices[-1][1] - 1.0) < 1e-4

    print("All market design algorithms, Fisher markets, and EF1 tests passed successfully!")


class ParticipatoryBudgetingMES:
    """
    Exact-rational Method of Equal Shares (MES) for Participatory Budgeting
    (Peters, Pierczynski, and Skowron, NeurIPS 2021) with EJR-1 certification.
    """

    @staticmethod
    def run_mes(
        costs: Sequence[int],
        utilities: Sequence[Sequence[int]],
        budget: int,
    ) -> Tuple[List[int], List[Fraction]]:
        """
        Executes Method of Equal Shares over exact Fractions.
        Returns `(selected_project_indices, remaining_voter_budgets)`.
        """
        n_voters = len(utilities)
        n_projects = len(costs)
        b = [Fraction(budget, n_voters) for _ in range(n_voters)]
        remaining = set(range(n_projects))
        selected: List[int] = []

        while remaining:
            best_p: Optional[int] = None
            best_rho: Optional[Fraction] = None
            for p in sorted(remaining):
                c_p = Fraction(costs[p])
                supporters = [(b[i] / utilities[i][p], i) for i in range(n_voters) if utilities[i][p] > 0]
                if sum(b[i] for _, i in supporters) < c_p:
                    continue
                supporters.sort(key=lambda item: item[0])
                active_w = sum(Fraction(utilities[i][p]) for _, i in supporters)
                capped = Fraction(0)
                rho_p: Optional[Fraction] = None
                for thresh, i in supporters:
                    if capped + thresh * active_w >= c_p:
                        rho_p = (c_p - capped) / active_w
                        break
                    capped += b[i]
                    active_w -= Fraction(utilities[i][p])
                if rho_p is not None and (best_rho is None or rho_p < best_rho):
                    best_rho = rho_p
                    best_p = p

            if best_p is None or best_rho is None:
                break
            selected.append(best_p)
            remaining.remove(best_p)
            for i in range(n_voters):
                if utilities[i][best_p] > 0:
                    pay = min(b[i], best_rho * utilities[i][best_p])
                    b[i] -= pay

        return selected, b

    @staticmethod
    def verify_ejr_1_approval(
        costs: Sequence[int],
        approvals: Sequence[Sequence[int]],
        budget: int,
        selected: Sequence[int],
    ) -> bool:
        """
        Exhaustively verifies Extended Justified Representation up to one project (EJR-1)
        for small-to-medium approval PB instances (|C| <= 14).
        """
        n_voters = len(approvals)
        n_projects = len(costs)
        sel_set = set(selected)
        if sum(costs[p] for p in selected) > budget:
            return False

        for mask in range(1, 1 << n_projects):
            T = [p for p in range(n_projects) if (mask >> p) & 1]
            cost_T = sum(costs[p] for p in T)
            cohesive_S = [i for i in range(n_voters) if all(approvals[i][p] > 0 for p in T)]
            if cost_T <= Fraction(len(cohesive_S) * budget, n_voters):
                satisfied = any(
                    sum(1 for p in sel_set if approvals[i][p] > 0) >= len(T) - 1
                    for i in cohesive_S
                )
                if not satisfied:
                    return False
        return True


def _run_mes_tests() -> None:
    # 10 voters, budget 100, 4 projects:
    # Voters 0..5 (60%) approve {0, 1} (costs 30, 30); Voters 6..9 (40%) approve {2, 3} (costs 40, 50)
    costs = [30, 30, 40, 50]
    approvals = [[1, 1, 0, 0] for _ in range(6)] + [[0, 0, 1, 1] for _ in range(4)]
    selected, rem = ParticipatoryBudgetingMES.run_mes(costs, approvals, budget=100)
    assert set(selected) == {0, 1, 2}, f"Expected proportional outcome {{0, 1, 2}}, got {selected}"
    assert sum(rem) == Fraction(0)
    assert ParticipatoryBudgetingMES.verify_ejr_1_approval(costs, approvals, 100, selected)

    # Anti-majority test: 6 voters approve costly {0} (cost 70), 4 voters approve {1, 2} (costs 20, 20)
    # 6 voters' equal share is 60 < 70, while 4 voters own 40 >= 20+20 -> MES funds {1, 2}!
    costs2 = [70, 20, 20]
    approvals2 = [[1, 0, 0] for _ in range(6)] + [[0, 1, 1] for _ in range(4)]
    sel2, _ = ParticipatoryBudgetingMES.run_mes(costs2, approvals2, budget=100)
    assert set(sel2) == {1, 2}, f"Expected minority-protected {{1, 2}}, got {sel2}"
    assert ParticipatoryBudgetingMES.verify_ejr_1_approval(costs2, approvals2, 100, sel2)
    print("Participatory Budgeting MES and EJR-1 verification PASSED!")


if __name__ == "__main__":
    run_tests()
    _run_mes_tests()
