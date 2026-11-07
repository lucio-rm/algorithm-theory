"""
Empirical Benchmark: Spectral Graph Partitioning & Goemans-Williamson Max-Cut
=============================================================================

Measures:
1. Cyclic Jacobi Eigensolver & Cheeger Sweep Cut scalability (Time / N^3 ratio)
   and conductance improvement over random balanced cuts on planted bottleneck graphs.
2. Goemans-Williamson Max-Cut SDP Relaxation & Hyperplane Rounding approximation
   ratios across canonical and random graphs versus random cut baselines.
"""

import math
import pathlib
import random
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from spectral_partitioner import (
    WeightedGraph,
    cheeger_sweep_cut,
    goemans_williamson_max_cut,
)


def generate_planted_bisection_graph(n: int, seed: int) -> WeightedGraph:
    """Generates a two-cluster graph of size n with a sparse inter-cluster bottleneck."""
    rng = random.Random(seed)
    half = n // 2
    edges = []
    # Ensure internal connectivity in both halves
    for i in range(half - 1):
        edges.append((i, i + 1, 2.0))
    for i in range(half, n - 1):
        edges.append((i, i + 1, 2.0))
    # Dense intra-cluster edges
    for i in range(n):
        for j in range(i + 2, n):
            same = (i < half and j < half) or (i >= half and j >= half)
            if same and rng.random() < 0.45:
                edges.append((i, j, rng.uniform(1.0, 2.5)))
            elif (not same) and rng.random() < 0.05:
                edges.append((i, j, rng.uniform(0.05, 0.2)))
    # Guarantee at least one weak bridge
    edges.append((half - 1, half, 0.15))
    return WeightedGraph.from_edges(n, edges)


def main() -> None:
    print("=" * 88)
    print("  PROJECT 05 BENCHMARK: SPECTRAL GRAPH PARTITIONING & GOEMANS-WILLIAMSON SDP MAX-CUT")
    print("=" * 88)

    print("\n[Part 1] Jacobi Eigensolver & Cheeger Sweep-Cut Scalability (Planted Bisection Graphs)")
    print("-" * 88)
    header1 = (
        f"{'Vertices (N)':<14}{'lambda_2':<12}{'Cheeger phi':<14}"
        f"{'Random phi':<14}{'Certified':<11}{'Time (ms)':<12}{'Time/N^3 (s)':<12}"
    )
    print(header1)
    print("-" * 88)

    rng = random.Random(42)
    for n in [10, 16, 24, 32, 40]:
        g = generate_planted_bisection_graph(n, seed=100 + n)
        t0 = time.perf_counter()
        res = cheeger_sweep_cut(g)
        elapsed = time.perf_counter() - t0

        # Average conductance of 20 random balanced cuts
        rand_phis = []
        nodes = list(range(n))
        for _ in range(20):
            rng.shuffle(nodes)
            rand_phis.append(g.conductance(set(nodes[: n // 2])))
        mean_rand_phi = sum(rand_phis) / len(rand_phis)

        ratio_n3 = elapsed / (n ** 3)
        cert_str = "YES" if res.cheeger_certified else "NO"
        print(
            f"{n:<14}{res.lambda_2:<12.5f}{res.conductance:<14.5f}"
            f"{mean_rand_phi:<14.5f}{cert_str:<11}{elapsed * 1000.0:<12.2f}{ratio_n3:<12.3e}"
        )

    print("\n[Part 2] Goemans-Williamson SDP Max-Cut Approximation Benchmark (alpha_GW >= 0.87856)")
    print("-" * 88)
    header2 = (
        f"{'Graph Instance':<22}{'N':<6}{'SDP Bound':<13}{'GW Cut':<12}"
        f"{'Mean Trial':<13}{'GW Ratio':<11}{'Time (ms)':<10}"
    )
    print(header2)
    print("-" * 88)

    # 1. Odd cycle C_5
    c5 = WeightedGraph.from_edges(5, [(i, (i + 1) % 5, 1.0) for i in range(5)])
    # 2. Petersen graph (N=10)
    petersen_edges = [
        (0, 1, 1.0), (1, 2, 1.0), (2, 3, 1.0), (3, 4, 1.0), (4, 0, 1.0),
        (5, 7, 1.0), (7, 9, 1.0), (9, 6, 1.0), (6, 8, 1.0), (8, 5, 1.0),
        (0, 5, 1.0), (1, 6, 1.0), (2, 7, 1.0), (3, 8, 1.0), (4, 9, 1.0),
    ]
    petersen = WeightedGraph.from_edges(10, petersen_edges)
    # 3. 3D Hypercube Q_3 (N=8, bipartite -> Max-Cut = 12)
    q3_edges = [
        (i, i ^ (1 << b), 1.0)
        for i in range(8)
        for b in range(3)
        if i < (i ^ (1 << b))
    ]
    q3 = WeightedGraph.from_edges(8, q3_edges)
    # 4. Random Weighted Graph (N=16)
    r_edges = []
    for i in range(16):
        for j in range(i + 1, 16):
            if rng.random() < 0.4:
                r_edges.append((i, j, round(rng.uniform(0.5, 3.0), 2)))
    rand16 = WeightedGraph.from_edges(16, r_edges)

    instances = [
        ("Odd Cycle C_5", c5),
        ("3D Hypercube Q_3", q3),
        ("Petersen Graph", petersen),
        ("Weighted Erdos-Renyi", rand16),
    ]

    for name, graph in instances:
        t0 = time.perf_counter()
        gw = goemans_williamson_max_cut(graph, num_trials=200, sdp_iterations=250, seed=42)
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        print(
            f"{name:<22}{graph.num_vertices:<6}{gw.sdp_upper_bound:<13.4f}"
            f"{gw.cut_weight:<12.4f}{gw.empirical_mean_cut:<13.4f}"
            f"{gw.approximation_ratio:<11.5f}{elapsed_ms:<10.2f}"
        )

    print("=" * 88)


if __name__ == "__main__":
    main()
