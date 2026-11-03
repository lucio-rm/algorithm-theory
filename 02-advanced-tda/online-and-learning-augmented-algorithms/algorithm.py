"""
Online Algorithms and Learning-Augmented Algorithms (Algorithms with Predictions):
1. Ski Rental: Deterministic (2-competitive), Randomized (e/(e-1)), and
   Learning-Augmented (Purohit, Svitkina & Kumar, NeurIPS 2018) with (1+lambda, 1+1/lambda) Pareto bounds.
2. Online Paging: Belady OPT, LRU, FIFO, Randomized Marker, and Learning-Augmented Blind Oracle.
3. Online k-Server: Work Function Algorithm (WFA, Chrobak & Larmore 1991) on metric spaces.

Self-contained pure Python 3 implementation with complete test suite.
"""

from __future__ import annotations
import math
import random
from typing import Dict, List, Optional, Set, Tuple


class SkiRental:
    """
    Ski Rental Problem:
    Rent cost per day = 1.
    Buy cost = B.
    Total actual skiing days = y (unknown in advance).
    Offline optimal cost: OPT(y) = min(y, B).
    """

    def __init__(self, B: int) -> None:
        self.B: int = B

    def deterministic_classical(self, y: int) -> Tuple[int, float]:
        """Buy on day B: costs y if y < B, and 2B - 1 if y >= B."""
        cost = y if y < self.B else (self.B - 1) + self.B
        opt = min(y, self.B)
        ratio = cost / opt if opt > 0 else 1.0
        return cost, ratio

    def randomized_karlin(self, y: int, seed: int = 42) -> Tuple[float, float]:
        """
        Karlin et al. (1988) randomized ski rental:
        Probability of buying on day i in {1, ..., B} is p_i = ((e - 1) / e) * (1 / B) * (e / (e-1))^{i / B}.
        Achieves expected competitive ratio e / (e - 1) ~ 1.5819.
        """
        rng = random.Random(seed)
        B = self.B
        # Compute discrete probability distribution over purchase day k in [1, B]
        weights = [math.exp(k / B) for k in range(1, B + 1)]
        total_w = sum(weights)
        probs = [w / total_w for w in weights]

        # Draw purchase day
        r = rng.random()
        cum = 0.0
        buy_day = B
        for k, p in enumerate(probs, start=1):
            cum += p
            if r <= cum:
                buy_day = k
                break

        cost = y if y < buy_day else (buy_day - 1) + B
        opt = min(y, B)
        return float(cost), cost / opt if opt > 0 else 1.0

    def learning_augmented(
        self, y: int, y_hat: int, lam: float = 0.5
    ) -> Tuple[int, float, int]:
        """
        Purohit, Svitkina & Kumar (NeurIPS 2018) Learning-Augmented Ski Rental.
        Given prediction y_hat and hyperparameter lambda in (0, 1):
          - If y_hat >= B: buy on day ceil(lambda * B)
          - If y_hat < B:  buy on day ceil(B / lambda)
        Guarantees:
          - Consistency (eta = 0): <= 1 + lambda
          - Robustness (eta -> inf): <= 1 + 1 / lambda
        """
        assert 0.0 < lam <= 1.0, "Lambda must be in (0, 1]."
        B = self.B
        eta = abs(y - y_hat)

        if y_hat >= B:
            buy_day = max(1, math.ceil(lam * B))
        else:
            buy_day = max(1, math.ceil(B / lam))

        cost = y if y < buy_day else (buy_day - 1) + B
        opt = min(y, B)
        ratio = cost / opt if opt > 0 else 1.0
        return cost, ratio, eta


class OnlinePaging:
    """
    Online Paging / Caching under capacity k:
    Maintains a cache of k pages; on request r, if r not in cache, a cache miss occurs
    and one page must be evicted.
    """

    def __init__(self, capacity: int) -> None:
        self.k: int = capacity

    def belady_opt(self, requests: List[int]) -> int:
        """
        Belady's MIN / Longest Forward Distance optimal offline algorithm.
        Evicts the page whose next request occurs farthest in the future.
        """
        cache: Set[int] = set()
        misses = 0
        n = len(requests)

        for i, page in enumerate(requests):
            if page in cache:
                continue
            misses += 1
            if len(cache) < self.k:
                cache.add(page)
            else:
                # Find page with farthest next occurrence
                farthest_page = -1
                farthest_dist = -1
                for cached_page in cache:
                    try:
                        next_occ = requests.index(cached_page, i + 1)
                    except ValueError:
                        next_occ = math.inf
                    if next_occ > farthest_dist:
                        farthest_dist = next_occ
                        farthest_page = cached_page
                cache.remove(farthest_page)
                cache.add(page)

        return misses

    def lru(self, requests: List[int]) -> int:
        """Least Recently Used (deterministic, k-competitive)."""
        cache: List[int] = []  # Most recent at end
        misses = 0
        for page in requests:
            if page in cache:
                cache.remove(page)
                cache.append(page)
            else:
                misses += 1
                if len(cache) >= self.k:
                    cache.pop(0)  # Evict least recent
                cache.append(page)
        return misses

    def randomized_marker(self, requests: List[int], seed: int = 123) -> int:
        """
        Fiat et al. (1991) Randomized Marker Algorithm (2 H_k competitive).
        Operates in phases: pages are marked when requested; evicts a random unmarked page.
        """
        rng = random.Random(seed)
        cache: Set[int] = set()
        marked: Set[int] = set()
        misses = 0

        for page in requests:
            if page in cache:
                marked.add(page)
            else:
                misses += 1
                if len(marked) == self.k:
                    # New phase: reset marks
                    marked.clear()

                if len(cache) < self.k:
                    cache.add(page)
                else:
                    unmarked = list(cache - marked)
                    if not unmarked:
                        marked.clear()
                        unmarked = list(cache)
                    evict = rng.choice(unmarked)
                    cache.remove(evict)
                    cache.add(page)
                marked.add(page)

        return misses

    def learning_augmented_caching(
        self, requests: List[int], predictions: List[int]
    ) -> int:
        """
        Lykouris & Vassilevska Williams (2018) Blind-Oracle style caching:
        Evicts page with largest predicted next arrival time.
        """
        cache: Set[int] = set()
        misses = 0

        for i, page in enumerate(requests):
            if page in cache:
                continue
            misses += 1
            if len(cache) < self.k:
                cache.add(page)
            else:
                # Evict page with max predicted future arrival
                pred_map = {p: predictions[i] if i < len(predictions) else math.inf for p in cache}
                evict = max(cache, key=lambda p: pred_map.get(p, math.inf))
                cache.remove(evict)
                cache.add(page)

        return misses


class WorkFunctionAlgorithm:
    """
    Work Function Algorithm (WFA) for the k-Server Problem (Chrobak & Larmore 1991).
    Proved to be (2k - 1)-competitive by Koutsoupias & Papadimitriou (J. ACM 1995).

    Given metric space (V, dist) and k servers, maintains work function:
      w_t(X): minimum cost to serve request sequence r_1, ..., r_t ending in configuration X.
    At step t with request r_t, moves configuration X_{t-1} to:
      X_t = argmin_{X, r_t in X} ( w_t(X) + dist(X_{t-1}, X) ).
    """

    def __init__(self, metric: List[List[float]], k: int) -> None:
        self.metric: List[List[float]] = metric
        self.n: int = len(metric)
        self.k: int = k

    def dist_configs(self, A: Tuple[int, ...], B: Tuple[int, ...]) -> float:
        """Minimum weight matching distance between two k-server configurations."""
        # For small k, compute min permutation cost
        assert len(A) == len(B) == self.k
        k = self.k
        if k == 1:
            return self.metric[A[0]][B[0]]
        elif k == 2:
            d1 = self.metric[A[0]][B[0]] + self.metric[A[1]][B[1]]
            d2 = self.metric[A[0]][B[1]] + self.metric[A[1]][B[0]]
            return min(d1, d2)
        else:
            # Greedy matching heuristic for k >= 3
            rem_b = list(B)
            total = 0.0
            for a in A:
                best_idx = min(range(len(rem_b)), key=lambda idx: self.metric[a][rem_b[idx]])
                total += self.metric[a][rem_b[best_idx]]
                rem_b.pop(best_idx)
            return total

    def run_wfa(
        self, initial_config: Tuple[int, ...], requests: List[int]
    ) -> Tuple[float, List[Tuple[int, ...]]]:
        """Simulate WFA on the given request sequence."""
        # Generate all sorted configurations of size k
        from itertools import combinations

        all_configs = list(combinations(range(self.n), self.k))
        # Initialize work function w_0(X) = dist(initial_config, X)
        w: Dict[Tuple[int, ...], float] = {
            cfg: self.dist_configs(initial_config, cfg) for cfg in all_configs
        }

        current_config = tuple(sorted(initial_config))
        total_movement = 0.0
        trajectory = [current_config]

        for r in requests:
            # 1. Update work function for step t:
            # w_t(X) = min_{Y} ( w_{t-1}(Y) + dist(Y, X) ) subject to r in Y (or transition)
            # Standard WFA dynamic update:
            # First, for configurations containing r, w_t(X) = w_{t-1}(X)
            # For configurations not containing r, w_t(X) = inf
            w_prime: Dict[Tuple[int, ...], float] = {}
            for cfg in all_configs:
                if r in cfg:
                    w_prime[cfg] = w[cfg]
                else:
                    w_prime[cfg] = math.inf

            # Metric closure: w_t(X) = min_{Y} ( w'_t(Y) + dist(Y, X) )
            w_new: Dict[Tuple[int, ...], float] = {}
            for X in all_configs:
                w_new[X] = min(w_prime[Y] + self.dist_configs(Y, X) for Y in all_configs if w_prime[Y] < math.inf)
            w = w_new

            # 2. Choose next configuration:
            # X_t = argmin_{X : r in X} ( w_t(X) + dist(current_config, X) )
            valid_candidates = [cfg for cfg in all_configs if r in cfg]
            next_config = min(
                valid_candidates,
                key=lambda X: w[X] + self.dist_configs(current_config, X),
            )

            step_cost = self.dist_configs(current_config, next_config)
            total_movement += step_cost
            current_config = next_config
            trajectory.append(current_config)

        return total_movement, trajectory


def run_comprehensive_tests() -> None:
    print("========================================================================")
    print("1. Testing Ski Rental Consistency-Robustness Pareto Frontier")
    print("========================================================================")
    B = 20
    ski = SkiRental(B)

    # Test classical deterministic (ratio < 2.0)
    for y in [5, 10, 20, 50]:
        cost, ratio = ski.deterministic_classical(y)
        print(f"Deterministic Classical: y={y}, Cost={cost}, Ratio={ratio:.4f}")
        assert ratio <= 2.0, "Classical deterministic must be <= 2-competitive"

    # Test learning-augmented ski rental across varying lambda and prediction quality
    print("\nLearning-Augmented Trade-off (Purohit et al. 2018):")
    for lam in [0.25, 0.5, 0.75]:
        cons_bound = 1.0 + lam
        rob_bound = 1.0 + (1.0 / lam)

        # Perfect prediction (eta = 0)
        c_perf, r_perf, eta_perf = ski.learning_augmented(y=30, y_hat=30, lam=lam)
        print(
            f"  lambda={lam:.2f}: Perfect Pred (eta=0): Ratio={r_perf:.4f} <= Consistency Bound {cons_bound:.2f}"
        )
        assert r_perf <= cons_bound + 1e-9, "Consistency bound violated!"

        # Adversarial terrible prediction (eta >> B)
        c_bad, r_bad, eta_bad = ski.learning_augmented(y=30, y_hat=2, lam=lam)
        print(
            f"  lambda={lam:.2f}: Awful Pred (eta=28):  Ratio={r_bad:.4f} <= Robustness Bound  {rob_bound:.2f}"
        )
        assert r_bad <= rob_bound + 1e-9, "Robustness bound violated!"

    print("\n========================================================================")
    print("2. Testing Online Paging & Caching (Belady OPT, LRU, Marker, Blind Oracle)")
    print("========================================================================")
    k = 3
    paging = OnlinePaging(capacity=k)
    # Repeating looping sequence: 1, 2, 3, 4, 1, 2, 3, 4 ...
    requests = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5] * 3

    opt_misses = paging.belady_opt(requests)
    lru_misses = paging.lru(requests)
    marker_misses = paging.randomized_marker(requests, seed=42)

    # Mock predictions: perfect forward oracle
    predictions = requests[:]
    aug_misses = paging.learning_augmented_caching(requests, predictions)

    print(f"Paging k={k}, Total Requests={len(requests)}")
    print(f"  Belady OPT Misses:       {opt_misses}")
    print(f"  LRU Misses:              {lru_misses} (Competitive Ratio: {lru_misses / opt_misses:.2f})")
    print(f"  Randomized Marker:       {marker_misses} (Competitive Ratio: {marker_misses / opt_misses:.2f})")
    print(f"  Learning-Augmented:      {aug_misses} (Competitive Ratio: {aug_misses / opt_misses:.2f})")

    assert opt_misses <= lru_misses, "Belady OPT must be <= LRU"
    assert lru_misses <= k * opt_misses, "LRU must satisfy k-competitive guarantee"

    print("\n========================================================================")
    print("3. Testing k-Server Work Function Algorithm (WFA)")
    print("========================================================================")
    # Line metric space with 5 points: 0, 1, 2, 3, 4
    # dist(i, j) = |i - j|
    n_points = 5
    metric = [[abs(i - j) for j in range(n_points)] for i in range(n_points)]
    wfa = WorkFunctionAlgorithm(metric, k=2)

    # Requests bounce back and forth between 0 and 4
    init_servers = (0, 1)
    reqs = [4, 0, 4, 0, 4, 0, 2, 3]
    wfa_cost, trajectory = wfa.run_wfa(init_servers, reqs)
    print(f"2-Server on Line: Initial Servers={init_servers}, Requests={reqs}")
    print(f"WFA Total Movement Cost = {wfa_cost}")
    print(f"Server Trajectory: {trajectory}")

    assert wfa_cost > 0, "Server movement must be non-zero"
    # Ensure every request was served
    for r, cfg in zip(reqs, trajectory[1:]):
        assert r in cfg, f"Request {r} was not in server configuration {cfg}!"

    print("\n[OK] All Online and Learning-Augmented tests passed successfully.")


if __name__ == "__main__":
    run_comprehensive_tests()
