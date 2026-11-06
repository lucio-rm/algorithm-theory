#!/usr/bin/env python3
"""
benchmark.py: Performance and throughput benchmarks for stream-telemetry-engine.
"""

import time
import random
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stream_telemetry import HyperLogLog, CountMinSketch, TopKHeavyHitters

def run_benchmark(n_events: int = 50000):
    print(f"--- Running Stream Telemetry Benchmark (N = {n_events} events) ---")
    rng = random.Random(2026)
    keys = [f"ip_{rng.randint(1, 1000)}" for _ in range(n_events)]

    # 1. HyperLogLog Throughput
    hll = HyperLogLog(p=12)
    t0 = time.perf_counter()
    for k in keys:
        hll.add(k)
    t1 = time.perf_counter()
    hll_throughput = n_events / (t1 - t0)
    print(f"HyperLogLog Throughput: {hll_throughput:,.0f} events/sec (Elapsed: {t1 - t0:.3f}s)")
    print(f"HLL Cardinality Estimate: {hll.estimate():.1f} (True Unique: {len(set(keys))})")

    # 2. CountMinSketch Throughput
    cms = CountMinSketch(epsilon=0.005, delta=0.01)
    topk = TopKHeavyHitters(k=10, sketch=cms)
    t0 = time.perf_counter()
    for k in keys:
        topk.add(k, 1)
    t1 = time.perf_counter()
    cms_throughput = n_events / (t1 - t0)
    print(f"Count-Min + Top-K Throughput: {cms_throughput:,.0f} events/sec (Elapsed: {t1 - t0:.3f}s)")
    print("Top 3 Detected Heavy Hitters:", topk.get_top_k()[:3])
    print("[OK] Benchmark completed successfully.")

if __name__ == "__main__":
    run_benchmark()
