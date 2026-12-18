#!/usr/bin/env python3
"""
Unit tests for stream-telemetry-engine.
"""

import unittest
import collections
import random
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stream_telemetry import HyperLogLog, CountMinSketch, TopKHeavyHitters

class TestStreamTelemetry(unittest.TestCase):
    def test_hll_cardinality(self):
        hll = HyperLogLog(p=12)
        true_set = set()
        rng = random.Random(42)
        for _ in range(5000):
            ip = f"192.168.{rng.randint(0, 50)}.{rng.randint(0, 255)}"
            true_set.add(ip)
            hll.add(ip)
        
        est = hll.estimate()
        rel_err = abs(est - len(true_set)) / len(true_set)
        # Expected error for p=12: 1.04 / sqrt(4096) = 1.04 / 64 = 1.625%
        self.assertLess(rel_err, 0.05, f"HLL relative error {rel_err:.4f} exceeds 5%")

    def test_count_min_no_underestimate(self):
        cms = CountMinSketch(epsilon=0.01, delta=0.01)
        freq = collections.Counter()
        rng = random.Random(1337)
        for _ in range(2000):
            item = f"key_{rng.randint(1, 50)}"
            freq[item] += 1
            cms.add(item, 1)

        for item, true_cnt in freq.items():
            est = cms.estimate(item)
            self.assertGreaterEqual(est, true_cnt, "Count-Min underestimated true count!")

    def test_top_k_heavy_hitters(self):
        cms = CountMinSketch(epsilon=0.005, delta=0.01)
        topk = TopKHeavyHitters(k=3, sketch=cms)
        
        for _ in range(500):
            topk.add("heavy_1")
        for _ in range(300):
            topk.add("heavy_2")
        for _ in range(150):
            topk.add("heavy_3")
        for i in range(100):
            topk.add(f"noise_{i}")

        result = topk.get_top_k()
        keys = [k for k, _ in result]
        self.assertIn("heavy_1", keys)
        self.assertIn("heavy_2", keys)
        self.assertIn("heavy_3", keys)

if __name__ == "__main__":
    unittest.main()
