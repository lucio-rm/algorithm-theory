"""
Empirical Scaling Benchmark: Project 11 — Hybrid BM25 Block-Max WAND & HNSW Engine
==================================================================================

Measures:
1. Part 1 — BM25 Block-Max WAND vs Exhaustive Scan across N in {500, 1000, 2000, 4000}:
   Postings Evaluated, Skip Ratio (%), Exhaustive (ms), BMW (ms), Speedup.
2. Part 2 — HNSW Sublinear Scaling vs Exact Linear Scan across N in {250, 500, 1000, 2000, 4000} at D=24:
   Linear Dist Ops, HNSW Dist Ops, Op Reduction, Linear (ms), HNSW (ms),
   HNSW / log2(N), Recall@10, and tracemalloc Peak KB.
"""

from __future__ import annotations

import math
import pathlib
import random
import sys
import time
import tracemalloc
from typing import List, Sequence, Tuple

_SRC_DIR = pathlib.Path(__file__).resolve().parent.parent / "src"
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))

from vector_ir_engine import BM25InvertedIndex, HNSWIndex


def build_synthetic_bm25_corpus(
    num_docs: int,
    seed: int = 42,
) -> Tuple[BM25InvertedIndex, List[List[str]]]:
    """Builds a Zipf-distributed corpus and multi-term query workload."""
    rng = random.Random(seed)
    vocab_size = 180
    vocab = [f"tok_{i}" for i in range(vocab_size)]
    weights = [1.0 / ((i + 1) ** 1.1) for i in range(vocab_size)]

    index = BM25InvertedIndex(block_size=16, k1=1.5, b=0.75)
    for doc_id in range(num_docs):
        dl = rng.randint(18, 52)
        tokens = rng.choices(vocab, weights=weights, k=dl)
        if doc_id % 41 == 0:
            tokens.extend([vocab[25 + (doc_id % 35)]] * 4)
        index.add_document(doc_id, tokens)

    queries: List[List[str]] = [
        rng.sample(vocab[:80], k=rng.randint(3, 5)) for _ in range(25)
    ]
    return index, queries


def build_clustered_vectors(
    num_points: int,
    dim: int = 24,
    num_clusters: int = 12,
    seed: int = 42,
) -> Tuple[List[List[float]], List[List[float]]]:
    """Generates clustered Gaussian dataset and held-out query vectors."""
    rng = random.Random(seed)
    centers = [
        [rng.gauss(0.0, 2.5) for _ in range(dim)]
        for _ in range(num_clusters)
    ]
    data = [
        [centers[i % num_clusters][d] + rng.gauss(0.0, 0.45) for d in range(dim)]
        for i in range(num_points)
    ]
    queries = [
        [centers[q % num_clusters][d] + rng.gauss(0.0, 0.5) for d in range(dim)]
        for q in range(20)
    ]
    return data, queries


def main() -> None:
    print("=" * 98)
    print("  PROJECT 11 BENCHMARK: BM25 BLOCK-MAX WAND & HNSW SUBLINEAR VECTOR SIMILARITY")
    print("=" * 98)

    # ------------------------------------------------------------------
    # Part 1: BM25 Block-Max WAND vs Exhaustive Scan
    # ------------------------------------------------------------------
    print("\n[Part 1] BM25 Block-Max WAND vs Exhaustive Scan (top-k=10, block_size=16, 25 queries)")
    print("-" * 98)
    header1 = (
        f"{'N':<8}{'Exh Postings':<15}{'BMW Postings':<15}"
        f"{'Skip Ratio (%)':<17}{'Exhaustive (ms)':<18}{'BMW (ms)':<13}{'Speedup':<10}"
    )
    print(header1)
    print("-" * 98)

    for n in [500, 1000, 2000, 4000]:
        bm25, queries = build_synthetic_bm25_corpus(n, seed=100 + n)
        # Warm up lazy compilation before timing queries
        bm25.search_exhaustive(queries[0], k=10)

        exh_postings = 0
        t0 = time.perf_counter()
        for q in queries:
            bm25.search_exhaustive(q, k=10)
            exh_postings += bm25.last_postings_evaluated
        exh_ms = (time.perf_counter() - t0) * 1000.0

        bmw_postings = 0
        t0 = time.perf_counter()
        for q in queries:
            bm25.search_block_max_wand(q, k=10)
            bmw_postings += bm25.last_postings_evaluated
        bmw_ms = (time.perf_counter() - t0) * 1000.0

        skip_ratio = (
            100.0 * (exh_postings - bmw_postings) / exh_postings
            if exh_postings > 0
            else 0.0
        )
        speedup = (exh_ms / bmw_ms) if bmw_ms > 0.0 else 0.0
        sp_str = f"{speedup:.2f}x"
        print(
            f"{n:<8}{exh_postings:<15}{bmw_postings:<15}"
            f"{skip_ratio:<17.2f}{exh_ms:<18.3f}{bmw_ms:<13.3f}{sp_str:<10}"
        )

    # ------------------------------------------------------------------
    # Part 2: HNSW Sublinear Scaling vs Exact Linear Scan (D = 24)
    # ------------------------------------------------------------------
    print("\n[Part 2] HNSW Sublinear Scaling vs Exact Linear Scan (D=24, M=8, efC=32, efS=48, k=10)")
    print("-" * 98)
    header2 = (
        f"{'N':<7}{'Linear Ops':<12}{'HNSW Ops':<11}{'Op Reduc':<11}"
        f"{'Linear (ms)':<13}{'HNSW (ms)':<12}{'HNSW/log2(N)':<14}{'Recall@10':<11}{'Peak KB':<9}"
    )
    print(header2)
    print("-" * 98)

    dim = 24
    k = 10
    for n in [250, 500, 1000, 2000, 4000]:
        data, queries = build_clustered_vectors(n, dim=dim, seed=500 + n)

        tracemalloc.start()
        hnsw = HNSWIndex(m=8, ef_construction=32, seed=42)
        for doc_id, vec in enumerate(data):
            hnsw.insert(doc_id, vec)
        _, peak_bytes = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        # Measure exact linear scan over all 20 queries
        exact_sets = []
        t0 = time.perf_counter()
        for q in queries:
            exact_hits = hnsw.exact_search(q, k=k)
            exact_sets.append({d for d, _ in exact_hits})
        linear_ms = ((time.perf_counter() - t0) * 1000.0) / len(queries)

        # Measure HNSW search over all 20 queries
        total_hnsw_ops = 0
        recalls = []
        t0 = time.perf_counter()
        for q, truth in zip(queries, exact_sets):
            approx_hits = hnsw.search(q, k=k, ef_search=48)
            total_hnsw_ops += hnsw.last_search_dist_ops
            approx_set = {d for d, _ in approx_hits}
            recalls.append(len(truth & approx_set) / k)
        hnsw_ms = ((time.perf_counter() - t0) * 1000.0) / len(queries)

        mean_hnsw_ops = total_hnsw_ops / len(queries)
        op_reduction = n / mean_hnsw_ops if mean_hnsw_ops > 0.0 else 0.0
        ops_per_log2 = mean_hnsw_ops / math.log2(n)
        mean_recall = sum(recalls) / len(recalls)
        peak_kb = peak_bytes / 1024.0
        op_red_str = f"{op_reduction:.2f}x"

        print(
            f"{n:<7}{n:<12}{mean_hnsw_ops:<11.1f}{op_red_str:<11}"
            f"{linear_ms:<13.3f}{hnsw_ms:<12.3f}{ops_per_log2:<14.2f}"
            f"{mean_recall:<11.3f}{peak_kb:<9.1f}"
        )

    print("=" * 98)


if __name__ == "__main__":
    main()
