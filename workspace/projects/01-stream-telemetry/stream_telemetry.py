#!/usr/bin/env python3
"""
stream_telemetry.py
Production-grade Sublinear Streaming Telemetry & Heavy-Hitter Defense Engine.
Implements:
1. HyperLogLog with 64-bit hashing, harmonic mean, and small-cardinality bias correction.
2. Count-Min Sketch with Conservative Update heuristic.
3. Top-K Heavy Hitters with Min-Heap tracking.

Pure Python 3 standard library.
"""

import math
import struct
import hashlib
import heapq
from typing import List, Tuple, Dict, Optional, Set
from dataclasses import dataclass

@dataclass
class TelemetryEvent:
    source_ip: str
    packet_size: int
    timestamp: float

class HyperLogLog:
    """
    Sublinear cardinality estimator implementing Flajolet et al. (2007).
    Fixed register size m = 2^p registers, 64-bit hashing.
    Space Complexity: O(2^p) bytes.
    Update Time: O(1).
    Cardinality Query Time: O(2^p).
    """
    def __init__(self, p: int = 12):
        assert 4 <= p <= 16, "Precision parameter p must be in [4, 16]"
        self.p: int = p
        self.m: int = 1 << p
        self.registers: bytearray = bytearray(self.m)
        self.alpha_m: float = self._compute_alpha(self.m)

    @staticmethod
    def _compute_alpha(m: int) -> float:
        if m == 16:
            return 0.673
        elif m == 32:
            return 0.697
        elif m == 64:
            return 0.709
        else:
            return 0.7213 / (1.0 + 1.079 / m)

    def _hash(self, key: str) -> int:
        digest = hashlib.sha256(key.encode('utf-8')).digest()
        return struct.unpack('>Q', digest[:8])[0]

    def add(self, key: str) -> None:
        h = self._hash(key)
        j = h >> (64 - self.p)
        w = h & ((1 << (64 - self.p)) - 1)
        if w == 0:
            lz = 64 - self.p + 1
        else:
            lz = (64 - self.p) - w.bit_length() + 1
        if lz > self.registers[j]:
            self.registers[j] = lz

    def estimate(self) -> float:
        z = sum(2.0 ** (-reg) for reg in self.registers)
        e = self.alpha_m * (self.m ** 2) / z
        # Small range correction (Linear Counting)
        if e <= 2.5 * self.m:
            v = self.registers.count(0)
            if v > 0:
                e = self.m * math.log(self.m / float(v))
        return e

    def merge(self, other: 'HyperLogLog') -> 'HyperLogLog':
        assert self.p == other.p, "Cannot merge sketches with different precision p"
        merged = HyperLogLog(self.p)
        for i in range(self.m):
            merged.registers[i] = max(self.registers[i], other.registers[i])
        return merged


class CountMinSketch:
    """
    Conservative Update Count-Min Sketch for frequency estimation.
    Width w = ceil(e / epsilon), Depth d = ceil(ln(1 / delta)).
    Space Complexity: O(w * d) integers.
    Update Time: O(d). Query Time: O(d).
    """
    def __init__(self, epsilon: float = 0.001, delta: float = 0.01):
        self.w: int = int(math.ceil(math.e / epsilon))
        self.d: int = int(math.ceil(math.log(1.0 / delta)))
        self.tables: List[List[int]] = [[0] * self.w for _ in range(self.d)]
        self.total_count: int = 0

    def _hashes(self, key: str) -> List[int]:
        indexes = []
        for i in range(self.d):
            seed_bytes = struct.pack('>I', i)
            digest = hashlib.md5(seed_bytes + key.encode('utf-8')).digest()
            idx = struct.unpack('>I', digest[:4])[0] % self.w
            indexes.append(idx)
        return indexes

    def add(self, key: str, count: int = 1) -> None:
        """Conservative update: only increment counters at minimum value."""
        indexes = self._hashes(key)
        cur_estimates = [self.tables[i][indexes[i]] for i in range(self.d)]
        min_val = min(cur_estimates)
        target = min_val + count
        for i in range(self.d):
            if self.tables[i][indexes[i]] < target:
                self.tables[i][indexes[i]] = target
        self.total_count += count

    def estimate(self, key: str) -> int:
        indexes = self._hashes(key)
        return min(self.tables[i][indexes[i]] for i in range(self.d))


class TopKHeavyHitters:
    """
    Maintains top-k elements using Count-Min Sketch and a Min-Heap.
    """
    def __init__(self, k: int, sketch: CountMinSketch):
        self.k: int = k
        self.sketch: CountMinSketch = sketch
        self.heap: List[Tuple[int, str]] = []
        self.key_set: Set[str] = set()

    def add(self, key: str, count: int = 1) -> None:
        self.sketch.add(key, count)
        est = self.sketch.estimate(key)
        if key in self.key_set:
            self.heap = [(self.sketch.estimate(k), k) for _, k in self.heap if k != key]
            heapq.heapify(self.heap)
            heapq.heappush(self.heap, (est, key))
        elif len(self.heap) < self.k:
            heapq.heappush(self.heap, (est, key))
            self.key_set.add(key)
        elif est > self.heap[0][0]:
            _, removed_key = heapq.heappop(self.heap)
            self.key_set.remove(removed_key)
            heapq.heappush(self.heap, (est, key))
            self.key_set.add(key)

    def get_top_k(self) -> List[Tuple[str, int]]:
        return sorted([(k, est) for est, k in self.heap], key=lambda x: x[1], reverse=True)
