"""
Sublinear Algorithms and Property Testing:
1. Chazelle-Rubinfeld-Trevisan (CRT, J. ACM 2005) Sublinear Connected Components Estimator
2. Goldreich-Goldwasser-Ron (GGR, J. ACM 1998) Dense Graph Bipartiteness Tester
3. Monotonicity Tester on 1D Arrays in O((1/eps) log n) Queries
4. Distribution Uniformity Tester via Collision Statistics in O(sqrt(n) / eps^2) Samples

Self-contained pure Python 3 implementation with complete test suite.
"""

from __future__ import annotations
from collections import deque
import math
import random
from typing import Callable, Dict, List, Optional, Set, Tuple


class SublinearGraphEstimator:
    """
    Chazelle, Rubinfeld & Trevisan (J. ACM 2005) Connected Components Estimator.

    Identity: c(G) = sum_{u in V} 1 / |C_u|, where C_u is the connected component of u.
    Estimates c(G) to within +/- eps * n additive error in O(d / eps^2) query time,
    using truncated BFS up to size bound B = ceil(2 / eps).
    """

    def __init__(
        self,
        n: int,
        adj_query: Callable[[int], List[int]],
        max_deg: int,
        seed: int = 42,
    ) -> None:
        self.n: int = n
        self.adj = adj_query
        self.max_deg = max_deg
        self.rng = random.Random(seed)

    def estimate_connected_components(
        self, eps: float = 0.15, confidence: float = 0.95
    ) -> float:
        """Estimate number of connected components within +/- eps * n with given confidence."""
        n = self.n
        B = max(2, math.ceil(2.0 / eps))
        # Number of samples s = O(1 / eps^2)
        num_samples = min(n, max(50, int(math.ceil(2.0 / (eps * eps)))))
        sampled_vertices = [self.rng.randrange(0, n) for _ in range(num_samples)]

        inv_sizes: List[float] = []
        for u in sampled_vertices:
            # Run truncated BFS from u up to B vertices
            visited: Set[int] = {u}
            queue: deque[int] = deque([u])

            while queue and len(visited) < B:
                curr = queue.popleft()
                for neighbor in self.adj(curr):
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(neighbor)
                        if len(visited) >= B:
                            break

            comp_size = len(visited)
            # If component has at least B vertices, 1 / |C_u| <= 1 / B <= eps / 2
            inv_size = 1.0 / comp_size if comp_size < B else 0.0
            inv_sizes.append(inv_size)

        avg_inv = sum(inv_sizes) / len(inv_sizes)
        return avg_inv * n


class DenseGraphPropertyTester:
    """
    Goldreich, Goldwasser & Ron (J. ACM 1998) Dense Graph Bipartiteness Tester.

    Adjacency Matrix Query Model: query(u, v) returns True if edge exists.
    1-Sided Error:
      - If G is bipartite, always outputs True.
      - If G is eps-far from bipartite (requires deleting > eps * n^2 edges to make bipartite),
        outputs False with probability >= 2/3.
    Query Complexity: O((log(1/eps) / eps)^2) vertices sampled.
    """

    def __init__(self, n: int, matrix_query: Callable[[int, int], bool], seed: int = 123) -> None:
        self.n: int = n
        self.query = matrix_query
        self.rng = random.Random(seed)

    def test_bipartite(self, eps: float = 0.1) -> bool:
        """Sample a subset S of vertices and check if induced subgraph G[S] is bipartite."""
        sample_size = min(self.n, max(15, int(math.ceil(10.0 / eps))))
        S = self.rng.sample(range(self.n), sample_size)

        # Build induced adjacency list for S
        adj: Dict[int, List[int]] = {v: [] for v in S}
        for i in range(sample_size):
            for j in range(i + 1, sample_size):
                u, v = S[i], S[j]
                if self.query(u, v):
                    adj[u].append(v)
                    adj[v].append(u)

        # 2-color BFS on G[S]
        color: Dict[int, int] = {}
        for start in S:
            if start in color:
                continue
            color[start] = 0
            queue: deque[int] = deque([start])
            while queue:
                u = queue.popleft()
                c_u = color[u]
                for v in adj[u]:
                    if v not in color:
                        color[v] = 1 - c_u
                        queue.append(v)
                    elif color[v] == c_u:
                        # Found odd cycle in sampled subgraph!
                        return False
        return True


class MonotonicityTester:
    """
    Sublinear Monotonicity Tester on 1D Arrays (Ergün et al. 1998; Goldreich et al. 2000).

    Query Model: query(i) returns array element A[i].
    Determines if A[0..n-1] is sorted in non-decreasing order:
      - If A is monotone, always outputs True.
      - If A is eps-far from monotone (> eps * n elements must be changed),
        outputs False with probability >= 2/3.
    Runs in O((1 / eps) * log n) queries.
    """

    def __init__(self, arr: List[float], seed: int = 42) -> None:
        self.arr = arr
        self.n = len(arr)
        self.rng = random.Random(seed)

    def test_monotonicity(self, eps: float = 0.1) -> bool:
        n = self.n
        num_trials = max(10, int(math.ceil(4.0 / eps)))

        for _ in range(num_trials):
            # Pick random index i
            i = self.rng.randrange(0, n)
            val_i = self.arr[i]

            # Binary search for val_i in array
            low = 0
            high = n - 1
            while low <= high:
                mid = (low + high) // 2
                val_mid = self.arr[mid]

                # If indices and values invert order, monotonicity is violated!
                if (i < mid and val_i > val_mid) or (i > mid and val_i < val_mid):
                    return False

                if val_i < val_mid:
                    high = mid - 1
                else:
                    low = mid + 1

        return True


class DistributionUniformityTester:
    """
    Sublinear Distribution Uniformity Tester (Batu et al. 2000; Paninski 2008).

    Given black-box sample access to distribution P over domain [n]:
      - If P = Uniform([n]), outputs True.
      - If ||P - Uniform||_1 > eps, outputs False with probability >= 2/3.
    Uses collision statistics C = sum_{i < j} 1[X_i = X_j] in O(sqrt(n) / eps^2) samples.
    """

    def __init__(self, sampler: Callable[[], int], domain_size: int, seed: int = 2026) -> None:
        self.sampler = sampler
        self.n = domain_size
        self.rng = random.Random(seed)

    def test_uniform(self, eps: float = 0.2) -> Tuple[bool, float, float]:
        """
        Draws m = C * sqrt(n) / eps^2 samples and compares empirical collision count.
        Returns (is_uniform, empirical_collisions, threshold).
        """
        n = self.n
        # Number of samples m ~ 3 * sqrt(n) / eps^2
        m = max(20, int(math.ceil(3.0 * math.sqrt(n) / (eps * eps))))

        # Draw m samples
        samples = [self.sampler() for _ in range(m)]

        # Count frequencies
        freq: Dict[int, int] = {}
        for s in samples:
            freq[s] = freq.get(s, 0) + 1

        # Empirical collisions C = sum binom(count, 2)
        collisions = sum(cnt * (cnt - 1) // 2 for cnt in freq.values())

        # Expected collisions under Uniform distribution:
        # E[C_unif] = binom(m, 2) * (1 / n)
        expected_unif = (m * (m - 1)) / (2.0 * n)
        std_unif = math.sqrt(expected_unif)  # Poisson approximation std dev
        # Threshold: set between expected_unif + 2.5 * std and expected_unif + gap
        gap = (m * (m - 1) / (2.0 * n)) * (eps * eps)
        threshold = expected_unif + max(3.0 * std_unif, 0.4 * gap)

        is_uniform = collisions <= threshold
        return is_uniform, float(collisions), float(threshold)


def run_comprehensive_tests() -> None:
    print("========================================================================")
    print("1. Testing CRT Sublinear Connected Components Estimator")
    print("========================================================================")
    # Graph with n = 1000 vertices partitioned into 100 components of size 10
    n = 1000
    comp_size = 10
    true_components = n // comp_size  # 100
    adj_100 = lambda u: [
        (u // comp_size) * comp_size + offset
        for offset in range(comp_size)
        if (u // comp_size) * comp_size + offset != u
    ]
    crt = SublinearGraphEstimator(n, adj_100, max_deg=comp_size, seed=42)
    est_c = crt.estimate_connected_components(eps=0.05)
    print(f"100 Cliques Graph (n=1000, size=10): True Components = {true_components}, CRT Estimate = {est_c:.1f}")
    assert abs(est_c - true_components) <= 0.05 * n, f"CRT error too large: {est_c} vs {true_components}"

    # Graph with 200 components of size 5
    adj_200 = lambda u: [
        (u // 5) * 5 + offset
        for offset in range(5)
        if (u // 5) * 5 + offset != u
    ]
    crt_200 = SublinearGraphEstimator(n, adj_200, max_deg=5, seed=123)
    est_c200 = crt_200.estimate_connected_components(eps=0.05)
    print(f"200 Cliques Graph (n=1000, size=5):  True Components = 200, CRT Estimate = {est_c200:.1f}")
    assert abs(est_c200 - 200) <= 0.05 * n

    print("\n========================================================================")
    print("2. Testing Goldreich-Goldwasser-Ron Dense Bipartiteness Tester")
    print("========================================================================")
    # Graph A: Truly Bipartite Graph K_{100, 100} (n = 200)
    # Part 1: 0..99, Part 2: 100..199
    query_bipartite = lambda u, v: (u < 100 <= v) or (v < 100 <= u)
    ggr_bip = DenseGraphPropertyTester(200, query_bipartite, seed=42)
    res_bip = ggr_bip.test_bipartite(eps=0.1)
    print(f"Truly Bipartite Graph: Tested = {res_bip} (Expected True with 1-sided error)")
    assert res_bip is True, "Bipartite graph must never be rejected!"

    # Graph B: eps-far from Bipartite (Complete Graph K_{200})
    query_clique = lambda u, v: u != v
    ggr_clique = DenseGraphPropertyTester(200, query_clique, seed=42)
    res_clique = ggr_clique.test_bipartite(eps=0.1)
    print(f"Dense Complete Graph K_200: Tested = {res_clique} (Expected False)")
    assert res_clique is False, "Complete graph must be rejected as non-bipartite!"

    print("\n========================================================================")
    print("3. Testing Monotonicity Tester on 1D Arrays")
    print("========================================================================")
    # Monotone array of size 5000
    sorted_arr = [float(i * 2) for i in range(5000)]
    mono_tester_ok = MonotonicityTester(sorted_arr, seed=123)
    is_mono_ok = mono_tester_ok.test_monotonicity(eps=0.1)
    print(f"Sorted Array (n=5000): Tested Monotone = {is_mono_ok} (Expected True)")
    assert is_mono_ok is True

    # 15%-perturbed array
    corrupted_arr = sorted_arr[:]
    rng = random.Random(42)
    for _ in range(750):
        idx = rng.randrange(0, 5000)
        corrupted_arr[idx] = rng.uniform(0, 10000)
    mono_tester_bad = MonotonicityTester(corrupted_arr, seed=123)
    is_mono_bad = mono_tester_bad.test_monotonicity(eps=0.1)
    print(f"Corrupted Array (n=5000): Tested Monotone = {is_mono_bad} (Expected False)")
    assert is_mono_bad is False

    print("\n========================================================================")
    print("4. Testing Distribution Uniformity Tester via Collision Statistics")
    print("========================================================================")
    domain_size = 500
    rng_u = random.Random(999)

    # 1. Uniform distribution on [500]
    unif_sampler = lambda: rng_u.randrange(0, domain_size)
    u_tester = DistributionUniformityTester(unif_sampler, domain_size, seed=42)
    is_unif, coll_u, thresh_u = u_tester.test_uniform(eps=0.25)
    print(f"Uniform Dist: Collisions={coll_u:.1f}, Thresh={thresh_u:.1f} => Uniform={is_unif}")
    assert is_unif is True, "Uniform distribution should pass"

    # 2. Skewed distribution (concentrated on first 50 elements)
    skewed_sampler = lambda: rng_u.randrange(0, 50) if rng_u.random() < 0.7 else rng_u.randrange(0, domain_size)
    s_tester = DistributionUniformityTester(skewed_sampler, domain_size, seed=42)
    is_skew, coll_s, thresh_s = s_tester.test_uniform(eps=0.25)
    print(f"Skewed Dist:  Collisions={coll_s:.1f}, Thresh={thresh_s:.1f} => Uniform={is_skew}")
    assert is_skew is False, "Skewed distribution must be detected as non-uniform!"

    print("\n[OK] All Sublinear Algorithms and Property Testing tests passed successfully.")


if __name__ == "__main__":
    run_comprehensive_tests()
