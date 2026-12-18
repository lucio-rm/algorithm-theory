#!/usr/bin/env python3
"""
Empirical Performance & Memory Scaling Benchmark: Project 09
============================================================
Multi-Pattern Aho-Corasick, Suffix Array / FM-Index & Cache-Blocked Sequence Engine.

Evaluates:
1. Part 1 — Suffix Array + Kasai LCP O(N log N) Scaling & Aho-Corasick Multi-Pattern
   Throughput across N in {1000, 2000, 4000, 8000, 16000} (with Time/(N log2 N)
   asymptotic convergence and tracemalloc Peak KB).
2. Part 2 — Compressed FM-Index Suffix Array Sampling Trade-Off (sa_sample_rate in
   {1, 2, 4, 8, 16}) measuring tracemalloc memory footprint shrinkage and locate()
   query latency vs uncompressed SuffixArrayIndex.
3. Part 3 — Seed-and-Extend Cache-Blocked Banded Alignment vs Full O(N * M) Gotoh
   Affine-Gap DP across reference lengths N in {400, 800, 1600, 3200} (query M = 80),
   measuring DP cell reduction, speedup, and tracemalloc Peak KB.
"""

from __future__ import annotations

import math
import pathlib
import random
import sys
import time
import tracemalloc
from typing import List

_SRC_DIR = pathlib.Path(__file__).resolve().parent.parent / "src"
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))

from suffix_dp_engine import (
    AhoCorasickMatcher,
    FMIndex,
    SeedAndExtendAligner,
    SuffixArrayIndex,
    gotoh_affine_align,
)


def _generate_dna_sequence(length: int, seed: int = 42) -> str:
    rng = random.Random(seed)
    return "".join(rng.choice("ACGT") for _ in range(length))


def main() -> None:
    print("=" * 108)
    print("  PROJECT 09 BENCHMARK: AHO-CORASICK, SUFFIX ARRAY / FM-INDEX & CACHE-BLOCKED DP ALIGNMENT")
    print("=" * 108)

    # ------------------------------------------------------------------
    # Part 1: Suffix Array + Kasai LCP Scaling & Aho-Corasick Throughput
    # ------------------------------------------------------------------
    print("\n[Part 1] Suffix Array + Kasai LCP Construction & Aho-Corasick Multi-Pattern Scan (32 patterns)")
    print("-" * 108)
    print(
        f"{'Text N':<9}{'SA+LCP (ms)':<14}{'Time/(N log2 N)':<18}{'SA Peak KB':<13}"
        f"{'AC Hits':<10}{'AC Scan (ms)':<15}{'AC Throughput':<16}{'Max LCP':<8}"
    )
    print("-" * 108)

    base_patterns: List[str] = [
        "ACGTAC", "TGCATG", "GGGAAAC", "CCCTTTG", "ATATCG", "CGCGTA", "TTAGGC", "GCTAGC",
        "AACCGG", "TTGGCC", "CGATCG", "TACGTA", "GATTACA", "CATGCA", "AAACCC", "GGGTTT",
        "CTCTCT", "AGAGAG", "GTGTGT", "CACACA", "TGCAA", "ACGTT", "CGTAC", "GTACG",
        "TACGT", "GCATG", "CATGC", "ATGCA", "TTCGA", "TCGAA", "CGAAT", "GAATT",
    ]
    ac_matcher = AhoCorasickMatcher(base_patterns)

    for n in (1000, 2000, 4000, 8000, 16000):
        text = _generate_dna_sequence(n, seed=100 + n)

        tracemalloc.start()
        t0 = time.perf_counter()
        sa_idx = SuffixArrayIndex(text)
        sa_sec = time.perf_counter() - t0
        _, sa_peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        t0 = time.perf_counter()
        hits = ac_matcher.search(text)
        ac_sec = time.perf_counter() - t0

        sa_ms = sa_sec * 1000.0
        ac_ms = ac_sec * 1000.0
        ratio_nlogn = sa_sec / (n * math.log2(n))
        mb_per_sec = (n / (1024.0 * 1024.0)) / max(1e-12, ac_sec)
        max_lcp = max(sa_idx.lcp) if sa_idx.lcp else 0
        tp_str = f"{mb_per_sec:.2f} MB/s"

        print(
            f"{n:<9}{sa_ms:<14.2f}{ratio_nlogn:<18.3e}{sa_peak / 1024.0:<13.1f}"
            f"{len(hits):<10}{ac_ms:<15.3f}{tp_str:<16}{max_lcp:<8}"
        )

    # ------------------------------------------------------------------
    # Part 2: Compressed FM-Index Sampling Rate vs Memory & Locate Latency
    # ------------------------------------------------------------------
    n_fm = 12000
    fm_text = _generate_dna_sequence(n_fm, seed=777)
    queries = [fm_text[i : i + 9] for i in range(200, 3200, 150)]  # 20 exact 9-mer queries

    print(f"\n[Part 2] FM-Index Suffix-Array Sampling Trade-Off (N={n_fm}, 20 queries of length 9)")
    print("-" * 108)
    print(
        f"{'SA Sample s':<14}{'Sampled Entries':<18}{'Retained Memory (KB)':<22}"
        f"{'Total Hits':<14}{'20-Query Locate (ms)':<22}{'Queries/sec':<14}"
    )
    print("-" * 108)

    for s_rate in (1, 2, 4, 8, 16):
        tracemalloc.start()
        fm = FMIndex(fm_text, sa_sample_rate=s_rate, occ_step=32)
        retained_bytes, _ = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        total_hits = 0
        t0 = time.perf_counter()
        for q in queries:
            res = fm.locate(q)
            total_hits += len(res)
        loc_sec = time.perf_counter() - t0
        q_per_sec = len(queries) / max(1e-12, loc_sec)

        print(
            f"{s_rate:<14}{len(fm._sampled_sa):<18}{retained_bytes / 1024.0:<22.2f}"
            f"{total_hits:<14}{loc_sec * 1000.0:<22.3f}{q_per_sec:<14.1f}"
        )

    # ------------------------------------------------------------------
    # Part 3: Seed-and-Extend Blocked Banded DP vs Full Gotoh Affine DP
    # ------------------------------------------------------------------
    q_len = 80
    print(f"\n[Part 3] Seed-and-Extend Cache-Blocked Banded Alignment vs Full O(N*M) Gotoh DP (Query M={q_len})")
    print("-" * 108)
    print(
        f"{'Ref N':<8}{'Full Cells':<13}{'Seeded Cells':<14}{'Cell Reduc':<12}"
        f"{'Full DP(ms)':<14}{'Seed+Ext(ms)':<14}{'Speedup':<10}{'Full KB':<10}{'Seed KB':<9}"
    )
    print("-" * 108)

    for n_ref in (400, 800, 1600, 3200):
        ref_seq = _generate_dna_sequence(n_ref, seed=900 + n_ref)
        start_pos = n_ref // 2 - q_len // 2
        q_chars = list(ref_seq[start_pos : start_pos + q_len])
        q_chars[20] = "A" if q_chars[20] != "A" else "C"
        q_chars[55] = "G" if q_chars[55] != "G" else "T"
        query_seq = "".join(q_chars)

        aligner = SeedAndExtendAligner(ref_seq, kmer_len=8, band_width=8, block_size=16)

        tracemalloc.start()
        t0 = time.perf_counter()
        full_res = gotoh_affine_align(ref_seq, query_seq)
        full_sec = time.perf_counter() - t0
        _, full_peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        tracemalloc.start()
        t0 = time.perf_counter()
        seed_res = aligner.align(query_seq)
        seed_sec = time.perf_counter() - t0
        _, seed_peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        cell_reduc = full_res.cells_evaluated / max(1, seed_res.cells_evaluated)
        speedup = full_sec / max(1e-12, seed_sec)
        cr_str = f"{cell_reduc:.1f}x"
        sp_str = f"{speedup:.2f}x"

        print(
            f"{n_ref:<8}{full_res.cells_evaluated:<13}{seed_res.cells_evaluated:<14}{cr_str:<12}"
            f"{full_sec * 1000.0:<14.2f}{seed_sec * 1000.0:<14.2f}{sp_str:<10}"
            f"{full_peak / 1024.0:<10.1f}{seed_peak / 1024.0:<9.1f}"
        )

    print("=" * 108)


if __name__ == "__main__":
    main()
