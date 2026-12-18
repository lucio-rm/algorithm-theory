#!/usr/bin/env python3
"""
Empirical Performance & Scaling Benchmark: Project 07 (RandNLA Sketching Engine)
================================================================================

Evaluates:
1. Part 1 — Overdetermined OLS Scaling (Exact Householder QR vs CountSketch vs
   SRHT vs Blendenpik/LSRN Sketch-and-Precondition PCG) across m in
   {400, 800, 1600, 3200, 6400} with d = 12, sketch_dim = 160, reporting
   Exact/(m*d^2) asymptotic convergence and tracemalloc peak memory.
2. Part 1b — Input-Sparsity CountSketch COO Sweep (5% nonzero density) vs Dense
   CountSketch across m in {800, 1600, 3200, 6400}.
3. Part 2 — Randomized SVD Subspace Power-Iteration & Size Scaling across
   (m, n) in {(32, 24), (64, 48), (128, 96)} at rank k = 4, oversampling p = 6,
   q in {0, 1, 2}, reporting spectral/Frobenius ratios against Eckart-Young,
   throughput (entries/s), and tracemalloc peak memory.
"""

from __future__ import annotations

import pathlib
import random
import sys
import time
import tracemalloc
from typing import List, Tuple

_PROJECT_DIR = pathlib.Path(__file__).resolve().parent
if str(_PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(_PROJECT_DIR))

import project as p07


def _generate_sparse_coo_matrix(
    m: int, d: int, density: float = 0.05, seed: int = 42
) -> Tuple[p07.Matrix, List[Tuple[int, int, float]]]:
    """Generates a sparse m x d matrix in both dense and COO formats."""
    rng = random.Random(seed)
    dense = p07.zeros(m, d)
    entries: List[Tuple[int, int, float]] = []
    for i in range(m):
        for j in range(d):
            if rng.random() < density:
                val = rng.gauss(0.0, 1.0)
                dense[i][j] = val
                entries.append((i, j, val))
    return dense, entries


def main() -> None:
    print("=" * 106)
    print("  PROJECT 07 BENCHMARK: RANDOMIZED NUMERICAL LINEAR ALGEBRA (RandNLA) SKETCHING ENGINE")
    print("=" * 106)

    # ------------------------------------------------------------------
    # Part 1: Overdetermined OLS Scaling
    # ------------------------------------------------------------------
    d = 12
    s = 160
    print(f"\n[Part 1] Overdetermined Least Squares Scaling (d={d}, sketch_dim s={s})")
    print("-" * 106)
    print(
        f"{'m':<7}{'d':<4}{'Exact QR(ms)':<14}{'CountSk(ms)':<13}{'SRHT(ms)':<11}"
        f"{'Sketch+PCG(ms)':<16}{'QR/CS':<8}{'PCG RelErr':<13}{'Exact/(m*d^2)':<15}{'Peak KB':<8}"
    )
    print("-" * 106)

    for m in (400, 800, 1600, 3200, 4800):
        A, b, _ = p07._generate_overdetermined_ols_instance(m=m, d=d, noise_std=0.05, seed=100 + m)

        tracemalloc.start()
        res_qr = p07.solve_exact_ols_qr(A, b)
        res_cs = p07.solve_sketched_ols(A, b, sketch_dim=s, method="countsketch", seed=42)
        res_srht = p07.solve_sketched_ols(A, b, sketch_dim=s, method="srht", seed=42)
        res_pcg = p07.solve_sketch_and_precondition_ols(
            A, b, sketch_dim=s, method="countsketch", tol=1e-10, max_iter=40, seed=42
        )
        _, peak_bytes = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        qr_ms = res_qr.elapsed_seconds * 1000.0
        cs_ms = res_cs.elapsed_seconds * 1000.0
        srht_ms = res_srht.elapsed_seconds * 1000.0
        pcg_ms = res_pcg.elapsed_seconds * 1000.0
        speedup_cs = qr_ms / cs_ms if cs_ms > 0.0 else 0.0
        pcg_rel_err = abs(res_pcg.residual_norm - res_qr.residual_norm) / max(1e-15, res_qr.residual_norm)
        ratio_md2 = res_qr.elapsed_seconds / (m * (d ** 2))
        peak_kb = peak_bytes / 1024.0
        sp_str = f"{speedup_cs:.2f}x"

        print(
            f"{m:<7}{d:<4}{qr_ms:<14.2f}{cs_ms:<13.2f}{srht_ms:<11.2f}"
            f"{pcg_ms:<16.2f}{sp_str:<8}{pcg_rel_err:<13.2e}{ratio_md2:<15.3e}{peak_kb:<8.1f}"
        )

    # ------------------------------------------------------------------
    # Part 1b: Sparse COO CountSketch Input-Sparsity Scaling (5% density)
    # ------------------------------------------------------------------
    print(f"\n[Part 1b] Input-Sparsity O(nnz(A)) CountSketch COO vs Dense Sketching (5% nonzero, d={d}, s={s})")
    print("-" * 106)
    print(
        f"{'m':<8}{'nnz(A)':<10}{'Dense CS (ms)':<16}{'COO CS (ms)':<15}"
        f"{'Speedup':<11}{'COO/(nnz) (s)':<16}{'Max Abs Diff':<15}{'Peak KB':<8}"
    )
    print("-" * 106)

    for m in (800, 1600, 3200, 6400):
        dense_a, coo_entries = _generate_sparse_coo_matrix(m, d, density=0.05, seed=300 + m)
        embedder = p07.CountSketchEmbedder(m, s, seed=77)

        t0 = time.perf_counter()
        sk_dense = embedder.sketch_matrix(dense_a)
        dense_ms = (time.perf_counter() - t0) * 1000.0

        tracemalloc.start()
        t0 = time.perf_counter()
        sk_coo = embedder.sketch_sparse_coo(d, coo_entries)
        coo_sec = time.perf_counter() - t0
        _, peak_coo = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        coo_ms = coo_sec * 1000.0
        max_diff = max(
            abs(sk_dense[i][j] - sk_coo[i][j]) for i in range(s) for j in range(d)
        )
        nnz = max(1, len(coo_entries))
        sp = dense_ms / coo_ms if coo_ms > 0.0 else 0.0

        print(
            f"{m:<8}{nnz:<10}{dense_ms:<16.3f}{coo_ms:<15.3f}"
            f"{sp:<10.2f}x{coo_sec / nnz:<16.3e}{max_diff:<15.2e}{peak_coo / 1024.0:<8.1f}"
        )

    # ------------------------------------------------------------------
    # Part 2: Randomized SVD Power-Iteration & Size Scaling
    # ------------------------------------------------------------------
    print("\n[Part 2] Randomized SVD Subspace Iteration & Matrix Size Scaling (target_rank k=4, oversampling p=6)")
    print("-" * 106)
    print(
        f"{'Shape (m,n)':<14}{'Power q':<9}{'Time (ms)':<12}{'Spec Ratio':<13}"
        f"{'Frob Ratio':<13}{'Entries/sec':<15}{'Time/(mnk) (s)':<16}{'Peak KB':<8}"
    )
    print("-" * 106)

    k = 4
    p = 6
    for m, n in ((32, 24), (64, 48), (128, 96)):
        mat = p07._generate_spiked_matrix(m=m, n=n, rank=k, tail_decay=0.35, seed=500 + m)
        opt_spec, opt_frob = p07.eckart_young_errors(mat, k)

        for q in (0, 1, 2):
            tracemalloc.start()
            res = p07.randomized_svd(mat, target_rank=k, oversampling=p, power_iterations=q, seed=42)
            _, peak_svd = tracemalloc.get_traced_memory()
            tracemalloc.stop()

            spec_ratio = res.spectral_error(mat) / max(1e-15, opt_spec)
            frob_ratio = res.frobenius_error(mat) / max(1e-15, opt_frob)
            entries_per_sec = (m * n) / max(1e-12, res.elapsed_seconds)
            ratio_mnk = res.elapsed_seconds / (m * n * k)
            shape_str = f"({m},{n})"

            print(
                f"{shape_str:<14}{q:<9}{res.elapsed_seconds * 1000.0:<12.2f}"
                f"{spec_ratio:<13.4f}{frob_ratio:<13.4f}{entries_per_sec:<15.1f}"
                f"{ratio_mnk:<16.3e}{peak_svd / 1024.0:<8.1f}"
            )

    print("=" * 106)


if __name__ == "__main__":
    main()
