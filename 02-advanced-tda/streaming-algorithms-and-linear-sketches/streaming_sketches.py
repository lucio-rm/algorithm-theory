"""
Streaming Algorithms and Linear Sketches:
1. Morris Approximate Counter (Morris, CACM 1978)
2. Flajolet-Martin / HyperLogLog F0 Distinct Elements Estimator
3. Alon-Matias-Szegedy (AMS, JCSS 1999) F2 Tug-of-War Sketch with 4-Wise Independent Polynomial Hashing
4. Count-Min Sketch (Cormode & Muthukrishnan, J. Algorithms 2005)
5. Count-Sketch (Charikar, Chen & Farach-Colton, TCS 2004)

All implementations are self-contained in pure Python 3 and verified on turnstile streams.
"""

from __future__ import annotations
import hashlib
import math
import random
import statistics
from typing import Dict, List, Tuple

MERSENNE_61: int = (1 << 61) - 1


class PolynomialHash:
    """
    k-wise independent hash family over GF(p) where p = 2^61 - 1 (Mersenne prime),
    constructed via degree-(k-1) random polynomials h(x) = sum_{j=0}^{k-1} a_j x^j mod p.
    """

    def __init__(self, k: int, rng: random.Random) -> None:
        if k < 1:
            raise ValueError("Independence parameter k must be >= 1.")
        self.k: int = k
        self.coeffs: List[int] = [
            rng.randrange(0, MERSENNE_61) for _ in range(k)
        ]

    def eval_fp(self, x: int) -> int:
        """Evaluate the polynomial at integer key x in GF(2^61 - 1)."""
        res = 0
        x_mod = x % MERSENNE_61
        for coeff in reversed(self.coeffs):
            res = (res * x_mod + coeff) % MERSENNE_61
        return res

    def eval_bucket(self, x: int, width: int) -> int:
        """Map key x to a bucket in [0, width - 1]."""
        return self.eval_fp(x) % width

    def eval_rademacher(self, x: int) -> int:
        """Map key x to a symmetric Rademacher sign in {-1, +1}."""
        # Compare against (p - 1) // 2; map 0 to +1 with probability 1/2 embedded in parity
        val = self.eval_fp(x)
        return 1 if (val & 1) == 0 else -1


class MorrisCounter:
    """
    Morris (1978) Approximate Counter using averaged independent registers.
    Each register X increments with probability 2^{-X} and estimates m as 2^X - 1.
    """

    def __init__(self, num_counters: int = 64, seed: int = 42) -> None:
        self.num_counters = num_counters
        self.registers: List[int] = [0] * num_counters
        self.rng = random.Random(seed)

    def increment(self, steps: int = 1) -> None:
        """Process `steps` unit increments in the stream."""
        for _ in range(steps):
            for i in range(self.num_counters):
                x = self.registers[i]
                # Increment with probability 2^{-x}
                if self.rng.getrandbits(x) == 0:
                    self.registers[i] = x + 1

    def estimate(self) -> float:
        """Return the averaged unbiased estimate 1/s * sum_{i=1}^s (2^{X_i} - 1)."""
        return sum((1 << x) - 1 for x in self.registers) / self.num_counters


class HyperLogLogF0:
    """
    Flajolet-Martin / HyperLogLog F0 Distinct Elements Estimator.
    Partitions the stream into m = 2^b substreams and aggregates trailing-zero maxima
    using the bias-corrected harmonic mean.
    """

    def __init__(self, b: int = 8, seed: int = 42) -> None:
        if not (4 <= b <= 16):
            raise ValueError("Precision exponent b must lie in [4, 16].")
        self.b: int = b
        self.m: int = 1 << b
        self.registers: List[int] = [0] * self.m
        self.seed: int = seed
        if self.m == 16:
            self.alpha_m = 0.673
        elif self.m == 32:
            self.alpha_m = 0.697
        elif self.m == 64:
            self.alpha_m = 0.709
        else:
            self.alpha_m = 0.7213 / (1.0 + 1.079 / self.m)

    def _hash64(self, item: int) -> int:
        h = hashlib.blake2b(
            f"{self.seed}:{item}".encode("ascii"), digest_size=8
        ).digest()
        return int.from_bytes(h, "little")

    @staticmethod
    def _rho(w: int, max_bits: int) -> int:
        """Position of the least-significant 1-bit in w (1-indexed)."""
        if w == 0:
            return max_bits + 1
        return (w & -w).bit_length()

    def add(self, item: int) -> None:
        """Observe item in the stream."""
        x = self._hash64(item)
        j = x & (self.m - 1)
        w = x >> self.b
        self.registers[j] = max(self.registers[j], self._rho(w, 64 - self.b))

    def estimate(self) -> float:
        """Compute the HyperLogLog harmonic mean estimate with small-range LinearCounting."""
        harmonic_denom = sum(2.0 ** (-r) for r in self.registers)
        raw_est = self.alpha_m * (self.m ** 2) / harmonic_denom
        zero_regs = self.registers.count(0)
        if raw_est <= 2.5 * self.m and zero_regs > 0:
            return self.m * math.log(self.m / zero_regs)
        return raw_est


class AMSF2Sketch:
    """
    Alon, Matias & Szegedy (JCSS 1999) Tug-of-War F2 Sketch using 4-wise independent
    degree-3 polynomial Rademacher hashes and Median-of-Means amplification.
    """

    def __init__(self, cols: int = 32, rows: int = 9, seed: int = 42) -> None:
        self.cols: int = cols
        self.rows: int = rows
        rng = random.Random(seed)
        self.hashes: List[List[PolynomialHash]] = [
            [PolynomialHash(k=4, rng=rng) for _ in range(cols)]
            for _ in range(rows)
        ]
        self.counters: List[List[float]] = [
            [0.0 for _ in range(cols)] for _ in range(rows)
        ]

    def update(self, key: int, delta: float) -> None:
        """Process turnstile update (key, delta)."""
        for r in range(self.rows):
            row_hashes = self.hashes[r]
            row_counters = self.counters[r]
            for c in range(self.cols):
                row_counters[c] += delta * row_hashes[c].eval_rademacher(key)

    def estimate_f2(self) -> float:
        """Return Median-of-Means estimate of F2 = sum_i x_i^2."""
        row_means: List[float] = []
        for r in range(self.rows):
            mean_z = sum(y * y for y in self.counters[r]) / self.cols
            row_means.append(mean_z)
        return float(statistics.median(row_means))


class CountMinSketch:
    """
    Cormode & Muthukrishnan (J. Algorithms 2005) Count-Min Sketch.
    Provides one-sided L1 point query error: x_i <= hat{x}_i <= x_i + eps * ||x||_1
    in Strict Turnstile / Cash-Register streams.
    """

    def __init__(self, width: int = 128, depth: int = 7, seed: int = 42) -> None:
        self.width: int = width
        self.depth: int = depth
        rng = random.Random(seed)
        self.bucket_hashes: List[PolynomialHash] = [
            PolynomialHash(k=2, rng=rng) for _ in range(depth)
        ]
        self.table: List[List[float]] = [
            [0.0 for _ in range(width)] for _ in range(depth)
        ]

    def update(self, key: int, delta: float) -> None:
        """Add delta to key's frequency in all depth rows."""
        for r in range(self.depth):
            b = self.bucket_hashes[r].eval_bucket(key, self.width)
            self.table[r][b] += delta

    def query(self, key: int) -> float:
        """Return min_{1 <= r <= depth} table[r][h_r(key)]."""
        return min(
            self.table[r][self.bucket_hashes[r].eval_bucket(key, self.width)]
            for r in range(self.depth)
        )


class CountSketch:
    """
    Charikar, Chen & Farach-Colton (TCS 2004) Count-Sketch.
    Provides unbiased two-sided L2 point query error: |hat{x}_i - x_i| <= eps * ||x_{-k}||_2
    in General Turnstile streams.
    """

    def __init__(self, width: int = 256, depth: int = 9, seed: int = 42) -> None:
        self.width: int = width
        self.depth: int = depth
        rng = random.Random(seed)
        self.bucket_hashes: List[PolynomialHash] = [
            PolynomialHash(k=2, rng=rng) for _ in range(depth)
        ]
        self.sign_hashes: List[PolynomialHash] = [
            PolynomialHash(k=4, rng=rng) for _ in range(depth)
        ]
        self.table: List[List[float]] = [
            [0.0 for _ in range(width)] for _ in range(depth)
        ]

    def update(self, key: int, delta: float) -> None:
        """Update key by delta with random +/-1 signs in each row."""
        for r in range(self.depth):
            b = self.bucket_hashes[r].eval_bucket(key, self.width)
            s = self.sign_hashes[r].eval_rademacher(key)
            self.table[r][b] += delta * s

    def query(self, key: int) -> float:
        """Return median_{1 <= r <= depth} (s_r(key) * table[r][h_r(key)])."""
        estimates = [
            self.sign_hashes[r].eval_rademacher(key)
            * self.table[r][self.bucket_hashes[r].eval_bucket(key, self.width)]
            for r in range(self.depth)
        ]
        return float(statistics.median(estimates))


if __name__ == "__main__":
    print("=" * 72)
    print("1. Testing Morris Approximate Counter")
    print("=" * 72)
    true_m = 10_000
    morris = MorrisCounter(num_counters=128, seed=2026)
    morris.increment(true_m)
    morris_est = morris.estimate()
    morris_rel_err = abs(morris_est - true_m) / true_m
    print(f"True count m = {true_m}, Morris estimate = {morris_est:.1f} (rel err = {morris_rel_err:.4f})")
    assert morris_rel_err < 0.15, f"Morris relative error too large: {morris_rel_err}"

    print("\n" + "=" * 72)
    print("2. Testing HyperLogLog F0 Distinct Elements Estimator")
    print("=" * 72)
    hll = HyperLogLogF0(b=10, seed=2026)
    true_f0 = 15_000
    for item_id in range(true_f0):
        hll.add(item_id)
        if item_id % 5 == 0:
            hll.add(item_id)  # duplicate insertions must not inflate F0
    hll_est = hll.estimate()
    hll_rel_err = abs(hll_est - true_f0) / true_f0
    print(f"True F0 = {true_f0}, HyperLogLog estimate = {hll_est:.1f} (rel err = {hll_rel_err:.4f})")
    assert hll_rel_err < 0.08, f"HLL relative error too large: {hll_rel_err}"

    print("\n" + "=" * 72)
    print("3. Testing AMS F2 Sketch, Count-Min Sketch, and Count-Sketch on Turnstile Stream")
    print("=" * 72)
    ams = AMSF2Sketch(cols=64, rows=11, seed=2026)
    cm = CountMinSketch(width=256, depth=7, seed=2026)
    cs = CountSketch(width=512, depth=9, seed=2026)

    exact_freq: Dict[int, float] = {}
    rng = random.Random(2026)

    # Inject heavy hitters + background zipfian noise + turnstile deletions
    heavy_keys: List[Tuple[int, int]] = [(10, 500), (42, 350), (99, 250)]
    for hk, count in heavy_keys:
        exact_freq[hk] = exact_freq.get(hk, 0.0) + count
        ams.update(hk, count)
        cm.update(hk, count)
        cs.update(hk, count)

    for _ in range(1500):
        k = rng.randint(100, 999)
        delta = 3.0
        exact_freq[k] = exact_freq.get(k, 0.0) + delta
        ams.update(k, delta)
        cm.update(k, delta)
        cs.update(k, delta)

    # Strict turnstile deletions on heavy keys
    for hk, del_amt in [(10, -100), (42, -50)]:
        exact_freq[hk] += del_amt
        ams.update(hk, del_amt)
        cm.update(hk, del_amt)
        cs.update(hk, del_amt)

    true_f1 = sum(abs(v) for v in exact_freq.values())
    true_f2 = sum(v * v for v in exact_freq.values())
    ams_f2_est = ams.estimate_f2()
    ams_rel_err = abs(ams_f2_est - true_f2) / true_f2
    print(f"True F2 = {true_f2:.1f}, AMS F2 estimate = {ams_f2_est:.1f} (rel err = {ams_rel_err:.4f})")
    assert ams_rel_err < 0.20, f"AMS F2 relative error too large: {ams_rel_err}"

    l2_norm = math.sqrt(true_f2)
    for hk, _ in heavy_keys:
        true_val = exact_freq[hk]
        cm_val = cm.query(hk)
        cs_val = cs.query(hk)
        print(
            f"Heavy Key {hk}: True={true_val:.1f}, Count-Min={cm_val:.1f}, Count-Sketch={cs_val:.1f}"
        )
        assert cm_val >= true_val - 1e-9, "Count-Min violated one-sided lower bound!"
        assert cm_val <= true_val + 0.05 * true_f1, "Count-Min L1 error bound exceeded!"
        assert abs(cs_val - true_val) <= 0.12 * l2_norm, "Count-Sketch L2 error bound exceeded!"

    print("[OK] All 5 streaming sketches verified successfully.")
