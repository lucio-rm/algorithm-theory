"""
Unit Tests for Project 05: Spectral Graph Partitioning & Max-Cut SDP Engine
===========================================================================

Validates:
1. Cyclic Jacobi eigensolver orthogonality (V^T V = I) & reconstruction (A = V Lambda V^T).
2. Combinatorial & Normalized Laplacian spectrum and Rayleigh quotient identities.
3. Barbell / dumbbell graph bottleneck identification via Cheeger sweep cut.
4. Double-sided Cheeger inequality bounds (lambda_2 / 2 <= phi(S*) <= sqrt(2 * lambda_2)).
5. Normalized k-way spectral clustering on planted Stochastic Block Models (SBM).
6. Goemans-Williamson SDP relaxation & hyperplane rounding (>= 0.87856 ratio) on C_5
   and the Petersen graph, plus brute-force oracle verification.
"""

import math
import pathlib
import random
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from spectral_partitioner import (
    WeightedGraph,
    cheeger_sweep_cut,
    goemans_williamson_max_cut,
    jacobi_eigensolver,
    laplacian_matrix,
    normalized_laplacian,
    rayleigh_quotient,
    spectral_k_way_partition,
)


class TestSpectralPartitioner(unittest.TestCase):
    """Comprehensive test suite for Spectral Graph Partitioning & SDP Max-Cut."""

    def test_01_jacobi_eigensolver_orthogonality_and_reconstruction(self) -> None:
        """Verifies V^T V = I and A = V Lambda V^T to < 10^{-10} Frobenius residual."""
        rng = random.Random(101)
        n = 12
        a = [[0.0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                val = rng.uniform(-5.0, 5.0)
                a[i][j] = val
                a[j][i] = val

        evals, evecs = jacobi_eigensolver(a, tol=1e-13)

        # Eigenvalues must be sorted ascending
        for i in range(n - 1):
            self.assertLessEqual(evals[i], evals[i + 1] + 1e-12)

        # Check V^T V = I
        ortho_err = 0.0
        for p in range(n):
            for q in range(n):
                dot = sum(evecs[i][p] * evecs[i][q] for i in range(n))
                target = 1.0 if p == q else 0.0
                ortho_err += (dot - target) ** 2
        self.assertLess(math.sqrt(ortho_err), 1e-10)

        # Check A = V * diag(evals) * V^T
        recon_err = 0.0
        for i in range(n):
            for j in range(n):
                reconstructed = sum(
                    evecs[i][k] * evals[k] * evecs[j][k] for k in range(n)
                )
                recon_err += (a[i][j] - reconstructed) ** 2
        self.assertLess(math.sqrt(recon_err), 1e-10)

    def test_02_laplacian_spectrum_and_courant_fischer(self) -> None:
        """Verifies exact Laplacian eigenvalues of complete graph K_n and Courant-Fischer."""
        n = 6
        edges = [(i, j, 1.0) for i in range(n) for j in range(i + 1, n)]
        g = WeightedGraph.from_edges(n, edges)
        lap = laplacian_matrix(g)
        norm_lap = normalized_laplacian(g)

        evals_l, evecs_l = jacobi_eigensolver(lap)
        evals_nl, _ = jacobi_eigensolver(norm_lap)

        # For K_n, L has eigenvalues 0 (mult 1) and n (mult n-1)
        self.assertAlmostEqual(evals_l[0], 0.0, places=10)
        for k in range(1, n):
            self.assertAlmostEqual(evals_l[k], float(n), places=10)

        # For K_n, L_norm has eigenvalues 0 (mult 1) and n/(n-1) (mult n-1)
        self.assertAlmostEqual(evals_nl[0], 0.0, places=10)
        for k in range(1, n):
            self.assertAlmostEqual(evals_nl[k], n / (n - 1.0), places=10)

        # Rayleigh quotient of second eigenvector equals lambda_2
        v2 = [evecs_l[i][1] for i in range(n)]
        self.assertAlmostEqual(rayleigh_quotient(lap, v2), evals_l[1], places=10)

    def test_03_barbell_bottleneck_identification(self) -> None:
        """Verifies that Cheeger sweep cut isolates the exact bridge in a barbell graph."""
        # Two K_5 cliques {0,1,2,3,4} and {5,6,7,8,9} joined by single weak bridge (4, 5)
        edges = []
        for i in range(5):
            for j in range(i + 1, 5):
                edges.append((i, j, 2.0))
        for i in range(5, 10):
            for j in range(i + 1, 10):
                edges.append((i, j, 2.0))
        edges.append((4, 5, 0.25))

        barbell = WeightedGraph.from_edges(10, edges)
        res = cheeger_sweep_cut(barbell)

        expected_left = {0, 1, 2, 3, 4}
        expected_right = {5, 6, 7, 8, 9}
        self.assertTrue(
            res.cut_set == expected_left or res.cut_set == expected_right,
            f"Expected clique half, got {res.cut_set}",
        )
        self.assertAlmostEqual(res.cut_weight, 0.25, places=9)
        # Volume of each clique is 5 * (4 * 2.0) + 0.25 = 40.25
        expected_phi = 0.25 / 40.25
        self.assertAlmostEqual(res.conductance, expected_phi, places=9)
        self.assertTrue(res.cheeger_certified)

    def test_04_cheeger_inequality_bounds_across_graph_families(self) -> None:
        """Certifies lambda_2 / 2 <= phi(S*) <= sqrt(2 * lambda_2) across graph families."""
        # 1. Path graph P_10
        path_edges = [(i, i + 1, 1.0) for i in range(9)]
        # 2. Cycle graph C_12
        cycle_edges = [(i, (i + 1) % 12, 1.0) for i in range(12)]
        # 3. 3D Hypercube Q_3 (8 vertices)
        cube_edges = [
            (i, i ^ (1 << b), 1.0)
            for i in range(8)
            for b in range(3)
            if i < (i ^ (1 << b))
        ]
        # 4. Random weighted connected graph (14 vertices)
        rng = random.Random(77)
        rand_edges = [(i, i + 1, rng.uniform(0.5, 3.0)) for i in range(13)]
        for i in range(14):
            for j in range(i + 2, 14):
                if rng.random() < 0.35:
                    rand_edges.append((i, j, rng.uniform(0.2, 2.5)))

        families = [
            WeightedGraph.from_edges(10, path_edges),
            WeightedGraph.from_edges(12, cycle_edges),
            WeightedGraph.from_edges(8, cube_edges),
            WeightedGraph.from_edges(14, rand_edges),
        ]

        for g in families:
            res = cheeger_sweep_cut(g)
            self.assertTrue(res.cheeger_certified)
            self.assertLessEqual(res.cheeger_lower_bound, res.conductance + 1e-8)
            self.assertLessEqual(res.conductance, res.cheeger_upper_bound + 1e-8)

    def test_05_k_way_spectral_clustering_planted_sbm(self) -> None:
        """Recovers exact 3-way planted partition on a high-contrast Stochastic Block Model."""
        # 3 communities of 6 vertices each: {0..5}, {6..11}, {12..17}
        rng = random.Random(2026)
        n = 18
        ground_truth = [{0, 1, 2, 3, 4, 5}, {6, 7, 8, 9, 10, 11}, {12, 13, 14, 15, 16, 17}]
        edges = []
        for u in range(n):
            for v in range(u + 1, n):
                same_cluster = (u // 6) == (v // 6)
                if same_cluster:
                    edges.append((u, v, rng.uniform(2.5, 4.0)))
                elif rng.random() < 0.25:
                    edges.append((u, v, rng.uniform(0.05, 0.15)))

        g = WeightedGraph.from_edges(n, edges)
        clusters = spectral_k_way_partition(g, k=3, seed=42)

        self.assertEqual(len(clusters), 3)
        self.assertEqual(clusters, ground_truth)

    def test_06_goemans_williamson_c5_and_petersen_graph(self) -> None:
        """Verifies Goemans-Williamson SDP bound and >= 0.87856 ratio on C_5 and Petersen graph."""
        gw_const = 0.87856

        # 1. Odd cycle C_5: exact Max-Cut = 4, exact SDP value = (25 + 5*sqrt(5))/8 ≈ 4.5225425
        c5_edges = [(i, (i + 1) % 5, 1.0) for i in range(5)]
        c5 = WeightedGraph.from_edges(5, c5_edges)
        res_c5 = goemans_williamson_max_cut(c5, num_trials=200, sdp_iterations=300, seed=42)

        exact_c5_sdp = (25.0 + 5.0 * math.sqrt(5.0)) / 8.0
        self.assertAlmostEqual(res_c5.sdp_upper_bound, exact_c5_sdp, places=3)
        self.assertAlmostEqual(res_c5.cut_weight, 4.0, places=9)
        self.assertGreaterEqual(res_c5.approximation_ratio, gw_const)
        self.assertGreaterEqual(res_c5.expected_approximation_ratio, gw_const)

        # 2. Petersen graph (10 vertices, 15 edges): exact Max-Cut = 12, SDP = 12.5
        petersen_edges = [
            # Outer pentagon
            (0, 1, 1.0), (1, 2, 1.0), (2, 3, 1.0), (3, 4, 1.0), (4, 0, 1.0),
            # Inner star
            (5, 7, 1.0), (7, 9, 1.0), (9, 6, 1.0), (6, 8, 1.0), (8, 5, 1.0),
            # Spokes
            (0, 5, 1.0), (1, 6, 1.0), (2, 7, 1.0), (3, 8, 1.0), (4, 9, 1.0),
        ]
        petersen = WeightedGraph.from_edges(10, petersen_edges)
        res_pet = goemans_williamson_max_cut(
            petersen, num_trials=250, sdp_iterations=300, seed=42
        )

        self.assertAlmostEqual(res_pet.sdp_upper_bound, 12.5, places=2)
        self.assertAlmostEqual(res_pet.cut_weight, 12.0, places=9)
        self.assertGreaterEqual(res_pet.approximation_ratio, gw_const)
        self.assertGreaterEqual(res_pet.expected_approximation_ratio, gw_const)

        # Verify against brute-force Max-Cut oracle on Petersen graph
        best_bf = 0.0
        for mask in range(1 << 9):
            s = {i for i in range(10) if (mask >> i) & 1}
            w = petersen.cut_weight(s)
            if w > best_bf:
                best_bf = w
        self.assertAlmostEqual(res_pet.cut_weight, best_bf, places=9)


if __name__ == "__main__":
    unittest.main()
