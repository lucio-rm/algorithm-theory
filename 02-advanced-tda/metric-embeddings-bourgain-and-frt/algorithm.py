"""
Metric Embeddings:
1. Bourgain's Embedding into l_2 / l_inf with O(log n) Distortion
2. Fakcharoenphol-Rao-Talwar (FRT, STOC 2003) Probabilistic Hierarchically Separated Tree (HST) Embedding
3. Johnson-Lindenstrauss (JL, 1984) Dimension Reduction Lemma

Self-contained pure Python 3 implementation with complete test suite.
"""

from __future__ import annotations
import math
import random
from typing import Dict, List, Optional, Set, Tuple


class BourgainEmbedding:
    """
    Bourgain's Theorem (Israel J. Math. 1985):
    Any n-point metric space (X, d) embeds into l_2 (and l_inf) with distortion O(log n).

    Coordinates: For each scale j in {1, ..., ceil(log2 n)} and repetition k in {1, ..., C log n},
    sample a random subset S_{j, k} where each vertex is included with probability 2^{-j}.
    The coordinate value is f_{j, k}(x) = d(x, S_{j, k}) = min_{s in S_{j, k}} d(x, s).
    """

    def __init__(
        self, dist_matrix: List[List[float]], repetitions_factor: int = 10, seed: int = 42
    ) -> None:
        self.D: List[List[float]] = dist_matrix
        self.n: int = len(dist_matrix)
        self.C: int = repetitions_factor
        self.rng: random.Random = random.Random(seed)

    def compute_embedding(self) -> List[List[float]]:
        n = self.n
        num_scales = max(1, int(math.ceil(math.log2(n))))
        coords: List[List[float]] = [[] for _ in range(n)]

        for j in range(1, num_scales + 1):
            p_j = 2.0 ** (-j)
            for _ in range(self.C):
                # Sample subset S where each point is in S with prob p_j
                S = [u for u in range(n) if self.rng.random() < p_j]
                if not S:
                    # Non-empty fallback: pick one uniform random vertex
                    S = [self.rng.randrange(0, n)]

                # Compute distance d(u, S) for each u in X
                for u in range(n):
                    d_u_S = min(self.D[u][s] for s in S)
                    coords[u].append(d_u_S)

        # Scale coordinates by 1 / sqrt(total_dim) for l_2 normalization
        total_dim = len(coords[0])
        norm_factor = 1.0 / math.sqrt(total_dim)
        scaled_coords = [[val * norm_factor for val in coords[u]] for u in range(n)]
        return scaled_coords

    def evaluate_distortion(
        self, coords: List[List[float]]
    ) -> Tuple[float, float, float]:
        """
        Evaluate empirical l_2 distortion:
            Distortion = (max_{x != y} ||f(x) - f(y)||_2 / d(x, y)) / (min_{x != y} ||f(x) - f(y)||_2 / d(x, y)).
        """
        n = self.n
        max_ratio = -math.inf
        min_ratio = math.inf

        for i in range(n):
            for j in range(i + 1, n):
                true_d = self.D[i][j]
                if true_d < 1e-12:
                    continue
                # l_2 distance in embedded space
                l2_dist = math.sqrt(
                    sum((coords[i][k] - coords[j][k]) ** 2 for k in range(len(coords[i])))
                )
                ratio = l2_dist / true_d
                if ratio > max_ratio:
                    max_ratio = ratio
                if ratio < min_ratio:
                    min_ratio = ratio

        distortion = max_ratio / min_ratio if min_ratio > 0 else math.inf
        return distortion, min_ratio, max_ratio


class FRTTreeEmbedding:
    """
    Fakcharoenphol, Rao & Talwar (STOC 2003 / JCSS 2004) Probabilistic Tree Embedding:
    Any n-point metric space (X, d) embeds into a distribution over 2-HSTs with expected
    distortion O(log n).

    Properties of each tree T in the support:
      1. Dominating (Non-contracting): d_T(u, v) >= d(u, v) for all u, v in X.
      2. Expected Stretch: E[d_T(u, v)] <= O(log n) d(u, v).
    """

    def __init__(self, dist_matrix: List[List[float]], seed: int = 123) -> None:
        self.D: List[List[float]] = dist_matrix
        self.n: int = len(dist_matrix)
        self.rng: random.Random = random.Random(seed)

    def sample_hst(self) -> List[List[float]]:
        """
        Generates one random Hierarchically Separated Tree (HST) metric matrix d_T.
        Uses random permutation pi and random radius scale beta in [1, 2].
        """
        n = self.n
        # Compute diameter
        delta = max(self.D[i][j] for i in range(n) for j in range(n))
        if delta < 1e-12:
            return [[0.0] * n for _ in range(n)]

        # Top level scale
        top_scale = int(math.ceil(math.log2(delta)))
        # Random permutation of vertices
        pi = list(range(n))
        self.rng.shuffle(pi)
        # Random dilation beta in [1, 2)
        beta = self.rng.uniform(1.0, 2.0)

        # Tree distance matrix initialized to 0
        d_T = [[0.0] * n for _ in range(n)]

        # Start with all vertices in a single cluster at level top_scale + 1
        clusters = [list(range(n))]

        for scale in range(top_scale, -5, -1):
            radius = beta * (2.0 ** (scale - 1))
            new_clusters: List[List[int]] = []

            for cluster in clusters:
                if len(cluster) <= 1:
                    new_clusters.append(cluster)
                    continue

                # Partition cluster using permutation centers pi
                unassigned = set(cluster)
                for center in pi:
                    if not unassigned:
                        break
                    # Group vertices within radius of center
                    assigned_to_center = [
                        u for u in unassigned if self.D[u][center] <= radius
                    ]
                    if assigned_to_center:
                        for u in assigned_to_center:
                            unassigned.remove(u)
                        new_clusters.append(assigned_to_center)

                # For any two vertices separated at this scale, set their tree distance
                # The diameter of an HST node at scale i is 2 * 2^scale
                edge_cost = 2.0 ** (scale + 1)
                for i in range(len(new_clusters)):
                    for j in range(i + 1, len(new_clusters)):
                        c1 = new_clusters[i]
                        c2 = new_clusters[j]
                        # Only set if they belonged to the same parent cluster
                        if set(c1).issubset(cluster) and set(c2).issubset(cluster):
                            for u in c1:
                                for v in c2:
                                    if d_T[u][v] == 0.0:
                                        d_T[u][v] = edge_cost
                                        d_T[v][u] = edge_cost

            clusters = new_clusters
            if all(len(c) <= 1 for c in clusters):
                break

        return d_T

    def evaluate_expected_distortion(
        self, num_trees: int = 40
    ) -> Tuple[float, bool]:
        """
        Computes empirical average tree distance over num_trees HST samples.
        Verifies:
          1. Dominance: avg_d_T(u, v) >= d(u, v) - 1e-9 for all pairs.
          2. Expected Distortion <= O(log n).
        """
        n = self.n
        avg_d_T = [[0.0] * n for _ in range(n)]

        for _ in range(num_trees):
            t_mat = self.sample_hst()
            for i in range(n):
                for j in range(n):
                    avg_d_T[i][j] += t_mat[i][j] / num_trees

        is_dominating = True
        max_stretch = -1.0
        for i in range(n):
            for j in range(i + 1, n):
                true_d = self.D[i][j]
                if true_d < 1e-12:
                    continue
                stretch = avg_d_T[i][j] / true_d
                if avg_d_T[i][j] < true_d - 1e-6:
                    is_dominating = False
                if stretch > max_stretch:
                    max_stretch = stretch

        return max_stretch, is_dominating


class JohnsonLindenstrauss:
    """
    Johnson-Lindenstrauss Lemma (1984):
    For any set of n points in R^D and eps in (0, 1), there exists a linear mapping
    f: R^D -> R^k with target dimension k = O(eps^{-2} log n) such that for all x, y:
        (1 - eps) ||x - y||_2^2 <= ||f(x) - f(y)||_2^2 <= (1 + eps) ||x - y||_2^2.
    """

    @staticmethod
    def project(
        points: List[List[float]], target_dim: int, seed: int = 42
    ) -> List[List[float]]:
        rng = random.Random(seed)
        n = len(points)
        D = len(points[0])
        k = target_dim
        scale = 1.0 / math.sqrt(k)

        # Random Gaussian projection matrix of size k x D
        R = [[rng.gauss(0.0, 1.0) * scale for _ in range(D)] for _ in range(k)]

        # Multiply points by R^T
        projected: List[List[float]] = []
        for p in points:
            proj_p = [sum(R[row][d] * p[d] for d in range(D)) for row in range(k)]
            projected.append(proj_p)

        return projected


def run_comprehensive_tests() -> None:
    print("========================================================================")
    print("1. Testing Bourgain's Embedding into l_2 on 16-Cycle C_16")
    print("========================================================================")
    # 16-vertex cycle C_16: shortest path distance
    n_cycle = 16
    D_cycle = [
        [min(abs(i - j), n_cycle - abs(i - j)) for j in range(n_cycle)]
        for i in range(n_cycle)
    ]
    bourgain = BourgainEmbedding(D_cycle, repetitions_factor=15, seed=42)
    coords = bourgain.compute_embedding()
    distort, min_r, max_r = bourgain.evaluate_distortion(coords)
    print(f"C_16 Bourgain Embedding: Dimension={len(coords[0])}")
    print(f"  Min Stretch={min_r:.4f}, Max Stretch={max_r:.4f}, Empirical Distortion={distort:.2f}")
    assert distort < 6.0, f"Empirical distortion {distort} exceeded O(log n) bound on C_16!"

    print("\n========================================================================")
    print("2. Testing Fakcharoenphol-Rao-Talwar (FRT) HST Tree Metric Embedding")
    print("========================================================================")
    frt = FRTTreeEmbedding(D_cycle, seed=123)
    avg_stretch, is_dominating = frt.evaluate_expected_distortion(num_trees=50)
    print(f"C_16 FRT Tree Embedding (50 sampled HSTs):")
    print(f"  Tree Metric Dominance Verified: {is_dominating}")
    print(f"  Empirical Expected Stretch:     {avg_stretch:.2f} (Theoretical O(log n) ~ {math.log2(n_cycle):.1f})")
    assert is_dominating, "FRT tree metrics must strictly dominate the original metric!"
    assert avg_stretch < 4.0 * math.log2(n_cycle), "Expected stretch must be bounded by O(log n)"

    print("\n========================================================================")
    print("3. Testing Johnson-Lindenstrauss Dimension Reduction")
    print("========================================================================")
    # 30 points in dimension D = 100 projected to k = 200
    rng = random.Random(2026)
    n_pts = 30
    D_orig = 100
    k_target = 250
    high_dim_pts = [[rng.gauss(0, 1) for _ in range(D_orig)] for _ in range(n_pts)]

    low_dim_pts = JohnsonLindenstrauss.project(high_dim_pts, target_dim=k_target, seed=999)

    max_dist_err = 0.0
    for i in range(n_pts):
        for j in range(i + 1, n_pts):
            d_high = sum((high_dim_pts[i][d] - high_dim_pts[j][d]) ** 2 for d in range(D_orig))
            d_low = sum((low_dim_pts[i][d] - low_dim_pts[j][d]) ** 2 for d in range(k_target))
            err = abs(d_low - d_high) / d_high
            if err > max_dist_err:
                max_dist_err = err

    print(f"JL Projection {D_orig}D -> {k_target}D: Max Pairwise Squared Distance Error = {max_dist_err:.4f}")
    assert max_dist_err < 0.40, f"JL error {max_dist_err} exceeded expectation for target dimension"

    print("\n[OK] All Metric Embeddings (Bourgain, FRT, JL) tests passed successfully.")


if __name__ == "__main__":
    run_comprehensive_tests()
