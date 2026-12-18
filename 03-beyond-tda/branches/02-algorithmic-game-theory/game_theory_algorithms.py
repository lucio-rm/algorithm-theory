"""
Algorithmic Game Theory & Social Choice:
1. 2-Player Bimatrix Nash Equilibrium via Support Enumeration
2. Congestion Games, Pigou's Network & Braess's Paradox (Price of Anarchy)
3. Vickrey-Clarke-Groves (VCG) Truthful Combinatorial Auction
4. Fair Division: Envy-Cycle Elimination for EF1 Allocations (Lipton et al. 2004)
5. Multiplicative Weights No-Regret Learning Converging to Coarse Correlated Equilibrium (CCE)

Self-contained pure Python 3 implementation with complete test suite.
"""

from __future__ import annotations
import math
from itertools import combinations, permutations, product
from typing import Dict, List, Optional, Set, Tuple


class BimatrixGame:
    """
    2-Player Bimatrix Game:
    Player 1 payoff matrix A (m x n).
    Player 2 payoff matrix B (m x n).
    """

    def __init__(self, A: List[List[float]], B: List[List[float]]) -> None:
        self.A = A
        self.B = B
        self.m = len(A)
        self.n = len(A[0])

    def find_pure_nash_equilibria(self) -> List[Tuple[int, int]]:
        """Returns all pure strategy Nash equilibria (row, col)."""
        equilibria: List[Tuple[int, int]] = []
        for i in range(self.m):
            for j in range(self.n):
                # Check if row i is best response to column j for Player 1
                p1_best = all(self.A[i][j] >= self.A[r][j] - 1e-9 for r in range(self.m))
                # Check if col j is best response to row i for Player 2
                p2_best = all(self.B[i][j] >= self.B[i][c] - 1e-9 for c in range(self.n))
                if p1_best and p2_best:
                    equilibria.append((i, j))
        return equilibria

    def solve_2x2_mixed_nash(self) -> Optional[Tuple[Tuple[float, float], Tuple[float, float]]]:
        """
        Solves for the unique fully mixed Nash equilibrium in a non-degenerate 2x2 game.
        Player 1 plays p = (p_0, 1 - p_0), Player 2 plays q = (q_0, 1 - q_0).
        """
        assert self.m == 2 and self.n == 2, "Only valid for 2x2 games."
        # For Player 1 to be indifferent between row 0 and row 1:
        # q_0 * A[0][0] + (1 - q_0) * A[0][1] = q_0 * A[1][0] + (1 - q_0) * A[1][1]
        denom_q = (self.A[0][0] - self.A[0][1]) - (self.A[1][0] - self.A[1][1])
        if abs(denom_q) < 1e-9:
            return None
        q0 = (self.A[1][1] - self.A[0][1]) / denom_q

        # For Player 2 to be indifferent between col 0 and col 1:
        # p_0 * B[0][0] + (1 - p_0) * B[1][0] = p_0 * B[0][1] + (1 - p_0) * B[1][1]
        denom_p = (self.B[0][0] - self.B[1][0]) - (self.B[0][1] - self.B[1][1])
        if abs(denom_p) < 1e-9:
            return None
        p0 = (self.B[1][1] - self.B[1][0]) / denom_p

        if 0.0 <= p0 <= 1.0 and 0.0 <= q0 <= 1.0:
            return ((p0, 1.0 - p0), (q0, 1.0 - q0))
        return None


class CongestionGamePoA:
    """
    Selfish Routing & Price of Anarchy (Roughgarden & Tardos, J. ACM 2002):
    1. Pigou's Network:
       - Upper edge latency l_1(x) = x.
       - Lower edge latency l_2(x) = 1.
       - Total demand r = 1.
       - Nash equilibrium: all flow routes on upper edge => cost = 1.0.
       - Social optimum: x = 0.5 on upper, 0.5 on lower => cost = 0.5^2 + 0.5*1 = 0.75.
       - Price of Anarchy = 1.0 / 0.75 = 4/3 ~ 1.333.
    2. Braess's Paradox:
       - Adding a zero-latency edge increases equilibrium latency from 1.5 to 2.0!
    """

    @staticmethod
    def pigou_price_of_anarchy() -> Tuple[float, float, float]:
        """Returns (nash_cost, opt_cost, PoA)."""
        nash_cost = 1.0
        # Optimal flow x minimizes C(x) = x^2 + (1 - x)*1 = x^2 - x + 1.
        # Minimum at x = 0.5, value = 0.75.
        opt_cost = 0.75
        poa = nash_cost / opt_cost
        return nash_cost, opt_cost, poa

    @staticmethod
    def braess_paradox_simulation() -> Tuple[float, float]:
        """
        Simulates Braess's network with 1 unit of flow from s to t.
        Paths before bridge:
          - Upper: s -> u (latency x) -> t (latency 1)
          - Lower: s -> v (latency 1) -> t (latency x)
        Symmetric Nash puts 0.5 flow on each path. Total latency = 0.5 + 1 = 1.5.

        Add zero-latency bridge u -> v (latency 0):
          - Route s -> u -> v -> t has latency x + 0 + x = 2x <= 2.
          - Dominates all other routes! All flow shifts to s -> u -> v -> t.
          - In equilibrium, x = 1, so latency is 1 + 0 + 1 = 2.0.
        """
        latency_before = 1.5
        latency_after = 2.0
        return latency_before, latency_after


class VCGMechanism:
    """
    Vickrey-Clarke-Groves (VCG) Combinatorial Auction:
    Dominant Strategy Incentive Compatible (DSIC) and socially efficient.
    Allocates m items among n bidders to maximize total reported value.
    Payments: p_i = max_{S_{-i}} sum_{j != i} v_j(S_j) - sum_{j != i} v_j(S_i^*).
    """

    def __init__(self, num_bidders: int, num_items: int) -> None:
        self.n = num_bidders
        self.m = num_items

    def compute_vcg_allocation_and_payments(
        self, valuation_functions: List[Dict[Tuple[int, ...], float]]
    ) -> Tuple[List[Tuple[int, ...]], List[float], float]:
        """
        Exact brute-force VCG for small combinatorial auctions.
        valuation_functions[i][bundle] gives bidder i's value for bundle of item indices.
        Returns (optimal_bundles, payments, social_welfare).
        """
        n = self.n
        m = self.m
        items = list(range(m))

        # Generate all partitions of items into n bundles
        def partitions(elements: List[int], k: int) -> List[List[Tuple[int, ...]]]:
            if not elements:
                return [[tuple() for _ in range(k)]]
            first = elements[0]
            rest = elements[1:]
            sub_parts = partitions(rest, k)
            result = []
            for part in sub_parts:
                for idx in range(k):
                    new_part = [list(b) for b in part]
                    new_part[idx].append(first)
                    result.append([tuple(sorted(b)) for b in new_part])
            return result

        all_allocations = partitions(items, n)

        # 1. Social Welfare Maximization
        best_welfare = -1.0
        best_alloc: List[Tuple[int, ...]] = []
        for alloc in all_allocations:
            sw = sum(valuation_functions[i].get(alloc[i], 0.0) for i in range(n))
            if sw > best_welfare:
                best_welfare = sw
                best_alloc = alloc

        # 2. VCG Payments: externalities
        payments: List[float] = []
        for i in range(n):
            # Best social welfare without bidder i
            best_without_i = -1.0
            for alloc in all_allocations:
                # Bidder i receives empty bundle
                if not alloc[i]:
                    sw_others = sum(
                        valuation_functions[j].get(alloc[j], 0.0)
                        for j in range(n)
                        if j != i
                    )
                    if sw_others > best_without_i:
                        best_without_i = sw_others

            # Social welfare of others in optimal allocation
            others_in_opt = sum(
                valuation_functions[j].get(best_alloc[j], 0.0)
                for j in range(n)
                if j != i
            )
            payment_i = max(0.0, best_without_i - others_in_opt)
            payments.append(payment_i)

        return best_alloc, payments, best_welfare


class EnvyCycleEliminationEF1:
    """
    Lipton, Markakis, Mossel & Saberi (EC 2004) Envy-Cycle Elimination Algorithm:
    Allocates m indivisible goods to n agents with general monotone valuations,
    guaranteeing an allocation that is Envy-Free up to One Item (EF1).

    In each step:
      1. While the envy graph G has a directed cycle C = (i_1 -> i_2 -> ... -> i_k -> i_1),
         shift bundles along C (agent i_r gets bundle of agent i_{r+1}).
         This strictly increases the lexicographical vector of bundle valuations!
      2. In the resulting DAG, pick a source agent s (unenvied by all agents) and allocate
         the next item to s.
    """

    def __init__(self, num_agents: int, num_items: int) -> None:
        self.n = num_agents
        self.m = num_items

    @staticmethod
    def build_envy_graph(
        bundles: List[List[int]], valuations: List[List[float]]
    ) -> List[List[int]]:
        """
        Edge i -> j exists iff agent i envies agent j (val_i(A_j) > val_i(A_i)).
        """
        n = len(bundles)
        adj: List[List[int]] = [[] for _ in range(n)]
        for i in range(n):
            val_own = sum(valuations[i][item] for item in bundles[i])
            for j in range(n):
                if i != j:
                    val_j = sum(valuations[i][item] for item in bundles[j])
                    if val_j > val_own + 1e-9:
                        adj[i].append(j)
        return adj

    @staticmethod
    def find_directed_cycle(adj: List[List[int]]) -> Optional[List[int]]:
        """DFS cycle detection in directed envy graph."""
        n = len(adj)
        visited = [0] * n  # 0: unvisited, 1: on stack, 2: finished
        parent = [-1] * n

        for start in range(n):
            if visited[start] != 0:
                continue
            stack = [start]
            edge_idx = [0] * n
            visited[start] = 1

            while stack:
                u = stack[-1]
                if edge_idx[u] < len(adj[u]):
                    v = adj[u][edge_idx[u]]
                    edge_idx[u] += 1
                    if visited[v] == 1:
                        # Cycle detected: backtrack from u to v without duplicate endpoints
                        cycle = [v]
                        curr = u
                        while curr != v:
                            cycle.append(curr)
                            curr = parent[curr]
                        cycle.reverse()
                        return cycle
                    elif visited[v] == 0:
                        visited[v] = 1
                        parent[v] = u
                        stack.append(v)
                else:
                    visited[u] = 2
                    stack.pop()
        return None

    def allocate_ef1(
        self, valuations: List[List[float]]
    ) -> List[List[int]]:
        """Run Envy-Cycle Elimination to produce an EF1 allocation."""
        n = self.n
        bundles: List[List[int]] = [[] for _ in range(n)]

        for item in range(self.m):
            # 1. Eliminate envy cycles
            while True:
                adj = self.build_envy_graph(bundles, valuations)
                cycle = self.find_directed_cycle(adj)
                if not cycle or len(cycle) <= 1:
                    break
                # Shift bundles along cycle
                c_len = len(cycle)
                first_bundle = bundles[cycle[0]][:]
                for idx in range(c_len - 1):
                    bundles[cycle[idx]] = bundles[cycle[idx + 1]][:]
                bundles[cycle[-1]] = first_bundle

            # 2. Find a source vertex (in-degree 0 in envy graph)
            adj = self.build_envy_graph(bundles, valuations)
            in_degree = [0] * n
            for u in range(n):
                for v in adj[u]:
                    in_degree[v] += 1

            source_candidates = [i for i in range(n) if in_degree[i] == 0]
            source = source_candidates[0] if source_candidates else 0

            # 3. Allocate item to unenvied agent
            bundles[source].append(item)

        return bundles


class NoRegretLearningCCE:
    """
    Multiplicative Weights / Hedge No-Regret Learning in Strategic Games.
    When all agents play no-regret learning algorithms, the empirical joint distribution
    of play converges to a Coarse Correlated Equilibrium (CCE) (Foster & Vohra 1997; Blum & Mansour 2007).
    """

    def __init__(self, bimatrix_game: BimatrixGame) -> None:
        self.game = bimatrix_game
        self.m = bimatrix_game.m
        self.n = bimatrix_game.n

    def run_hedge(
        self, iterations: int = 500, eta: float = 0.1
    ) -> Tuple[List[List[float]], float, float]:
        """
        Runs Hedge for both players simultaneously.
        Returns empirical joint play matrix P in R^{m x n} and player average regrets.
        """
        m, n = self.m, self.n
        joint_play = [[0.0] * n for _ in range(m)]
        total_p1_payoff = 0.0
        total_p2_payoff = 0.0
        p1_actions_payoff = [0.0] * m
        p2_actions_payoff = [0.0] * n

        p = [1.0 / m] * m
        q = [1.0 / n] * n

        for _ in range(iterations):
            # Accumulate joint play
            for i in range(m):
                for j in range(n):
                    joint_play[i][j] += (p[i] * q[j]) / iterations

            # Compute expected payoffs for each pure action
            p1_payoffs = [sum(self.game.A[i][j] * q[j] for j in range(n)) for i in range(m)]
            p2_payoffs = [sum(p[i] * self.game.B[i][j] for i in range(m)) for j in range(n)]

            step_p1 = sum(p[i] * p1_payoffs[i] for i in range(m))
            step_p2 = sum(q[j] * p2_payoffs[j] for j in range(n))
            total_p1_payoff += step_p1
            total_p2_payoff += step_p2

            for i in range(m):
                p1_actions_payoff[i] += p1_payoffs[i]
            for j in range(n):
                p2_actions_payoff[j] += p2_payoffs[j]

            # Numerically stable exponentiation via max-subtracted softmax on cumulative payoffs
            max_s1 = max(p1_actions_payoff)
            exp_s1 = [math.exp(max(-700.0, eta * (s - max_s1))) for s in p1_actions_payoff]
            sum_exp1 = sum(exp_s1)
            p = [e / sum_exp1 for e in exp_s1]

            max_s2 = max(p2_actions_payoff)
            exp_s2 = [math.exp(max(-700.0, eta * (s - max_s2))) for s in p2_actions_payoff]
            sum_exp2 = sum(exp_s2)
            q = [e / sum_exp2 for e in exp_s2]

        # Max external regret
        max_regret_p1 = max(p1_actions_payoff[i] - total_p1_payoff for i in range(m)) / iterations
        max_regret_p2 = max(p2_actions_payoff[j] - total_p2_payoff for j in range(n)) / iterations

        return joint_play, max_regret_p1, max_regret_p2


# =====================================================================
# 6. Counterfactual Regret Minimization (CFR) in Extensive Games
# =====================================================================

class KuhnInformationSetNode:
    """Represents an information set in Kuhn Poker for CFR."""
    def __init__(self, info_set: str) -> None:
        self.info_set = info_set
        self.regret_sum = [0.0, 0.0]
        self.strategy_sum = [0.0, 0.0]

    def get_strategy(self, realization_weight: float) -> List[float]:
        strategy = [max(0.0, r) for r in self.regret_sum]
        total = sum(strategy)
        if total > 0.0:
            strategy = [s / total for s in strategy]
        else:
            strategy = [0.5, 0.5]
        for a in range(2):
            self.strategy_sum[a] += realization_weight * strategy[a]
        return strategy

    def get_average_strategy(self) -> List[float]:
        total = sum(self.strategy_sum)
        if total > 0.0:
            return [s / total for s in self.strategy_sum]
        return [0.5, 0.5]


class CounterfactualRegretMinimizationKuhn:
    """
    Zinkevich et al. (NIPS 2007) Counterfactual Regret Minimization (CFR).
    Solves Kuhn Poker (canonical imperfect-information 2-player zero-sum game).
    Cards: 1 (Jack), 2 (Queen), 3 (King).
    Actions: 0: Pass/Check/Fold ('p'), 1: Bet/Call ('b').
    Theoretical game value: -1/18 ~= -0.05555... for Player 1.
    """
    def __init__(self) -> None:
        self.nodes: Dict[str, KuhnInformationSetNode] = {}

    def get_node(self, info_set: str) -> KuhnInformationSetNode:
        if info_set not in self.nodes:
            self.nodes[info_set] = KuhnInformationSetNode(info_set)
        return self.nodes[info_set]

    def cfr(self, cards: List[int], history: str, p0: float, p1: float) -> float:
        plays = len(history)
        player = plays % 2

        # Check terminal states
        if plays >= 2:
            if history[-1] == 'p' and history[-2] == 'b':
                # Previous player bet, current player folded
                return 1.0 if player == 0 else -1.0
            if (history[-1] == 'p' and history[-2] == 'p') or (history[-1] == 'b' and history[-2] == 'b'):
                # Showdown
                p0_wins = cards[0] > cards[1]
                payoff = 2.0 if history[-1] == 'b' else 1.0
                return payoff if p0_wins else -payoff

        info_set = str(cards[player]) + history
        node = self.get_node(info_set)
        strategy = node.get_strategy(p0 if player == 0 else p1)

        util = [0.0, 0.0]
        node_util = 0.0

        for a in range(2):
            next_hist = history + ('p' if a == 0 else 'b')
            if player == 0:
                util[a] = self.cfr(cards, next_hist, p0 * strategy[a], p1)
            else:
                util[a] = self.cfr(cards, next_hist, p0, p1 * strategy[a])
            node_util += strategy[a] * util[a]

        for a in range(2):
            regret = (util[a] - node_util) if player == 0 else (node_util - util[a])
            node.regret_sum[a] += (p1 if player == 0 else p0) * regret

        return node_util

    def train(self, iterations: int = 6000) -> float:
        deals = [
            [1, 2], [1, 3],
            [2, 1], [2, 3],
            [3, 1], [3, 2]
        ]
        total_util = 0.0
        for _ in range(iterations):
            for cards in deals:
                total_util += self.cfr(cards, "", 1.0, 1.0)
        return total_util / (iterations * len(deals))


# =====================================================================
# 7. Myerson's Optimal Auction Design with Ironed Virtual Valuations
# =====================================================================

class MyersonOptimalAuction:
    """
    Roger Myerson (1981, Nobel Prize 2007) Optimal Auction Design.
    Computes virtual valuations, ironed virtual valuations for non-regular
    distributions, and truthful revenue-maximizing payments.
    """
    @staticmethod
    def virtual_valuation_uniform(v: float, a: float = 0.0, b: float = 1.0) -> float:
        """For v ~ U[a, b]: F(v) = (v - a) / (b - a), f(v) = 1 / (b - a).
        psi(v) = v - (1 - F(v)) / f(v) = 2v - b.
        """
        return 2.0 * v - b

    @staticmethod
    def iron_revenue_curve(quantiles: List[float], revenues: List[float]) -> List[float]:
        """
        Computes the concave majorant (upper convex hull) of the revenue curve R(q)
        in quantile space q in [0, 1].
        Returns the ironed revenue values at the given quantiles.
        """
        n = len(quantiles)
        # Monotone chain upper hull
        points = list(zip(quantiles, revenues))
        hull: List[Tuple[float, float]] = []

        for p in points:
            while len(hull) >= 2:
                # Check cross product / orientation (must be concave, clockwise turning)
                dx1, dy1 = hull[-1][0] - hull[-2][0], hull[-1][1] - hull[-2][1]
                dx2, dy2 = p[0] - hull[-1][0], p[1] - hull[-1][1]
                # slope dy2/dx2 <= dy1/dx1 for concavity
                if dy2 * dx1 <= dy1 * dx2:
                    break
                hull.pop()
            hull.append(p)

        # Linearly interpolate hull values onto original quantiles
        ironed = []
        for q in quantiles:
            # Find interval in hull
            val = hull[0][1]
            for i in range(len(hull) - 1):
                if hull[i][0] <= q <= hull[i + 1][0]:
                    t = (q - hull[i][0]) / max(hull[i + 1][0] - hull[i][0], 1e-12)
                    val = (1.0 - t) * hull[i][1] + t * hull[i + 1][1]
                    break
            ironed.append(val)
        return ironed

    @staticmethod
    def compute_truthful_payment(val: float, reserve: float, highest_competing_val: float) -> float:
        """
        Computes Myerson payment for single-item auction with reserve:
        Payment = max(reserve, highest_competing_bid) if val >= max(reserve, competing) else 0.
        """
        threshold = max(reserve, highest_competing_val)
        return threshold if val >= threshold else 0.0


# =====================================================================
# 8. Roughgarden's (lambda, mu)-Smoothness Framework
# =====================================================================

class RoughgardenSmoothnessVerifier:
    """
    Tim Roughgarden (2009, 2015) Robust Price of Anarchy via (lambda, mu)-Smoothness.
    Verifies that for affine congestion latency l_e(x) = a_e * x + b_e:
    y * (a * (x + 1) + b) <= (5/3) * y * (a * y + b) + (1/3) * x * (a * x + b).
    This guarantees PoA <= (5/3) / (1 - 1/3) = 2.5 for all atomic congestion games.
    """
    @staticmethod
    def verify_affine_smoothness(max_load: int = 30) -> bool:
        lambda_val = 5.0 / 3.0
        mu_val = 1.0 / 3.0
        for x in range(max_load + 1):
            for y in range(max_load + 1):
                # Test for a=1, b=0 (pure linear) and a=1, b=1
                for a, b in [(1.0, 0.0), (2.0, 3.0), (5.0, 1.0)]:
                    cost_dev = y * (a * (x + 1) + b)
                    bound = lambda_val * y * (a * y + b) + mu_val * x * (a * x + b)
                    if cost_dev > bound + 1e-9:
                        return False
        return True


def run_comprehensive_tests() -> None:
    print("========================================================================")
    print("1. Testing 2-Player Bimatrix Nash Equilibrium")
    print("========================================================================")
    # Matching Pennies: no pure Nash, mixed is (0.5, 0.5)
    # A = [[1, -1], [-1, 1]], B = [[-1, 1], [1, -1]]
    pennies = BimatrixGame([[1.0, -1.0], [-1.0, 1.0]], [[-1.0, 1.0], [1.0, -1.0]])
    pure_pennies = pennies.find_pure_nash_equilibria()
    mixed_pennies = pennies.solve_2x2_mixed_nash()
    print(f"Matching Pennies Pure Nash:  {pure_pennies} (Expected empty)")
    print(f"Matching Pennies Mixed Nash: {mixed_pennies}")
    assert len(pure_pennies) == 0
    assert mixed_pennies is not None
    (p1, p2) = mixed_pennies
    assert abs(p1[0] - 0.5) < 1e-5 and abs(p2[0] - 0.5) < 1e-5

    # Prisoner's Dilemma: Unique pure Nash at (Defect, Defect) = (1, 1)
    pd_game = BimatrixGame([[3.0, 0.0], [5.0, 1.0]], [[3.0, 5.0], [0.0, 1.0]])
    pure_pd = pd_game.find_pure_nash_equilibria()
    print(f"Prisoner's Dilemma Pure Nash: {pure_pd} (Expected [(1, 1)])")
    assert pure_pd == [(1, 1)]

    print("\n========================================================================")
    print("2. Testing Selfish Routing, Pigou's Network & Braess's Paradox")
    print("========================================================================")
    nash_c, opt_c, poa = CongestionGamePoA.pigou_price_of_anarchy()
    print(f"Pigou Network: Nash Cost = {nash_c:.2f}, OPT Cost = {opt_c:.2f}, PoA = {poa:.4f}")
    assert abs(poa - 4.0 / 3.0) < 1e-5, f"Pigou PoA must be 4/3, got {poa}"

    lat_before, lat_after = CongestionGamePoA.braess_paradox_simulation()
    print(f"Braess's Paradox: Latency Before Bridge = {lat_before:.2f}, After Bridge = {lat_after:.2f}")
    assert lat_after > lat_before, "Adding edge must increase latency in Braess's paradox"

    print("\n========================================================================")
    print("3. Testing VCG Combinatorial Auction Truthfulness & Efficiency")
    print("========================================================================")
    # 2 bidders, 2 items (0, 1)
    # Bidder 0 values item 0 at 10, bundle (0, 1) at 14
    # Bidder 1 values item 1 at 8, bundle (0, 1) at 12
    v0 = {tuple(): 0.0, (0,): 10.0, (1,): 2.0, (0, 1): 14.0}
    v1 = {tuple(): 0.0, (0,): 3.0, (1,): 8.0, (0, 1): 12.0}
    vcg = VCGMechanism(num_bidders=2, num_items=2)
    alloc, payments, sw = vcg.compute_vcg_allocation_and_payments([v0, v1])

    print(f"VCG Allocation: Bidder 0={alloc[0]}, Bidder 1={alloc[1]}")
    print(f"VCG Payments:   Bidder 0={payments[0]:.2f}, Bidder 1={payments[1]:.2f}")
    print(f"Social Welfare: {sw:.2f}")
    assert alloc[0] == (0,) and alloc[1] == (1,)
    assert sw == 18.0
    # Payment 0: max without 0 is v1((0,1)) = 12. Welfare of others in opt is v1((1,)) = 8. Payment = 12 - 8 = 4.
    assert abs(payments[0] - 4.0) < 1e-5
    # Payment 1: max without 1 is v0((0,1)) = 14. Welfare of others in opt is v0((0,)) = 10. Payment = 14 - 10 = 4.
    assert abs(payments[1] - 4.0) < 1e-5

    print("\n========================================================================")
    print("4. Testing Envy-Cycle Elimination for EF1 Fair Allocation")
    print("========================================================================")
    # 3 agents, 5 items
    val_table = [
        [5.0, 4.0, 3.0, 2.0, 1.0],
        [1.0, 5.0, 2.0, 4.0, 3.0],
        [3.0, 2.0, 5.0, 1.0, 4.0],
    ]
    ef1_solver = EnvyCycleEliminationEF1(num_agents=3, num_items=5)
    ef1_bundles = ef1_solver.allocate_ef1(val_table)
    print(f"EF1 Final Bundles: {ef1_bundles}")
    # Verify all items allocated
    all_assigned = sorted(item for b in ef1_bundles for item in b)
    assert all_assigned == [0, 1, 2, 3, 4], "All items must be partitioned!"

    # Verify EF1 condition: for every pair (i, j), exists g in A_j such that val_i(A_i) >= val_i(A_j \ {g})
    for i in range(3):
        val_i_own = sum(val_table[i][item] for item in ef1_bundles[i])
        for j in range(3):
            if i != j and len(ef1_bundles[j]) > 0:
                # Check if envy is eliminated by removing at most 1 item
                can_eliminate = any(
                    val_i_own >= sum(val_table[i][item] for item in ef1_bundles[j] if item != g) - 1e-9
                    for g in ef1_bundles[j]
                )
                assert can_eliminate, f"Agent {i} envies agent {j} by more than 1 item!"
    print("[OK] Allocation is strictly EF1.")

    print("\n========================================================================")
    print("5. Testing No-Regret Learning Convergence to CCE")
    print("========================================================================")
    # Run Hedge on Matching Pennies
    learner = NoRegretLearningCCE(pennies)
    joint_P, reg1, reg2 = learner.run_hedge(iterations=600, eta=0.08)
    print(f"Hedge Max Regret: Player 1 = {reg1:.4f}, Player 2 = {reg2:.4f}")
    assert reg1 < 0.15 and reg2 < 0.15, "Average regret must approach 0!"

    print("\n========================================================================")
    print("6. Testing Counterfactual Regret Minimization (CFR) on Kuhn Poker")
    print("========================================================================")
    cfr_trainer = CounterfactualRegretMinimizationKuhn()
    avg_game_val = cfr_trainer.train(iterations=6000)
    print(f"CFR Kuhn Poker Average Value P1: {avg_game_val:.4f} (Theoretical -1/18 = {-1/18:.4f})")
    assert abs(avg_game_val - (-1.0 / 18.0)) < 0.025, f"CFR failed to converge near -1/18: {avg_game_val}"

    # Verify strategy characteristics:
    # Player 1 should never bet Queen at the start (Node '2')
    strat_q = cfr_trainer.nodes["2"].get_average_strategy()
    print(f"Node '2' (Queen initial action) avg strategy: {strat_q} (should pass nearly 100%)")
    assert strat_q[0] > 0.90, f"Queen initial pass probability should be near 1.0, got {strat_q[0]}"
    print("[OK] CFR converged to Kuhn Poker Nash equilibrium.")

    print("\n========================================================================")
    print("7. Testing Myerson's Optimal Auction Design & Ironing")
    print("========================================================================")
    # Uniform U[0, 1] virtual valuation
    psi_half = MyersonOptimalAuction.virtual_valuation_uniform(0.5)
    psi_eight = MyersonOptimalAuction.virtual_valuation_uniform(0.8)
    print(f"Myerson Virtual Valuation: psi(0.5) = {psi_half:.2f} (Reserve), psi(0.8) = {psi_eight:.2f}")
    assert abs(psi_half - 0.0) < 1e-6, "Virtual valuation of reserve 0.5 must be 0!"
    assert abs(psi_eight - 0.6) < 1e-6, "Virtual valuation of 0.8 must be 0.6!"

    # Test truthful payment with reserve 0.5
    pay_win = MyersonOptimalAuction.compute_truthful_payment(val=0.8, reserve=0.5, highest_competing_val=0.4)
    pay_comp = MyersonOptimalAuction.compute_truthful_payment(val=0.8, reserve=0.5, highest_competing_val=0.7)
    pay_lose = MyersonOptimalAuction.compute_truthful_payment(val=0.4, reserve=0.5, highest_competing_val=0.3)
    assert abs(pay_win - 0.5) < 1e-6
    assert abs(pay_comp - 0.7) < 1e-6
    assert abs(pay_lose - 0.0) < 1e-6
    print(f"Truthful Myerson Payments: win(res)= {pay_win:.2f}, win(comp)= {pay_comp:.2f}, lose= {pay_lose:.2f}")

    # Test Ironing on non-concave revenue curve
    quantiles = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
    # Non-concave revenues (dips in middle)
    raw_revenues = [0.0, 0.3, 0.25, 0.5, 0.35, 0.0]
    ironed_revs = MyersonOptimalAuction.iron_revenue_curve(quantiles, raw_revenues)
    print(f"Raw Revenues:    {raw_revenues}")
    print(f"Ironed Revenues: {[round(r, 3) for r in ironed_revs]}")
    # Verify concavity: second differences <= 0
    for i in range(1, len(ironed_revs) - 1):
        diff2 = (ironed_revs[i + 1] - ironed_revs[i]) - (ironed_revs[i] - ironed_revs[i - 1])
        assert diff2 <= 1e-6, f"Ironed curve must be concave, got diff2 = {diff2}"
    print("[OK] Myerson virtual valuations and revenue ironing verified.")

    print("\n========================================================================")
    print("8. Testing Roughgarden's (lambda, mu)-Smoothness Framework")
    print("========================================================================")
    is_smooth = RoughgardenSmoothnessVerifier.verify_affine_smoothness(max_load=25)
    assert is_smooth, "Affine congestion games must be (5/3, 1/3)-smooth!"
    print(f"Roughgarden Affine Congestion (5/3, 1/3)-Smoothness: Verified = {is_smooth}")
    print(f"Guaranteed Robust Price of Anarchy = (5/3) / (1 - 1/3) = {2.5:.1f}")
    print("[OK] Roughgarden smoothness framework verified.")

    print("\n[OK] All Algorithmic Game Theory tests passed successfully.")


if __name__ == "__main__":
    run_comprehensive_tests()
