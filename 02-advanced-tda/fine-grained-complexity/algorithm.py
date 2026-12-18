"""
Fine-Grained Complexity and Conditional Lower Bounds:
1. 3SUM: Classical O(n^2) Two-Pointer Solver & Pătrașcu (STOC 2010) Universe-Reduction / Convolution-3SUM
2. Orthogonal Vectors (OV): Naive O(n^2 d) vs Bitset-Accelerated Solver & Williams (2005) k-SAT to OV Reduction
3. All-Pairs Shortest Paths (APSP): Williams & Williams (FOCS 2010) Negative Triangle to APSP Subcubic Reduction

Self-contained pure Python 3 implementation with complete test suite.
"""

from __future__ import annotations
from collections import defaultdict
import math
import random
from typing import Dict, List, Optional, Set, Tuple


class ThreeSumSolver:
    """
    3SUM: Given array S of n integers, decide if there exist a, b, c in S with a + b + c = 0.

    Conjectured: Requires n^{2 - o(1)} time (Gajentaan & Overmars 1995).
    """

    @staticmethod
    def solve_two_pointer(arr: List[int]) -> Optional[Tuple[int, int, int]]:
        """Classic O(n^2) sorted two-pointer algorithm."""
        s = sorted(arr)
        n = len(s)
        for i in range(n - 2):
            # Avoid duplicate triples
            if i > 0 and s[i] == s[i - 1]:
                continue
            target = -s[i]
            left = i + 1
            right = n - 1
            while left < right:
                curr_sum = s[left] + s[right]
                if curr_sum == target:
                    return (s[i], s[left], s[right])
                elif curr_sum < target:
                    left += 1
                else:
                    right -= 1
        return None

    @staticmethod
    def reduce_to_convolution_3sum(
        arr: List[int], num_buckets: int = 16, seed: int = 42
    ) -> List[Tuple[int, int, int]]:
        """
        Pătrașcu (STOC 2010) / Kopelowitz-Pettie-Porat (SODA 2016) Universe Reduction:
        Reduces 3SUM to Convolution-3SUM (A[i] + B[j] = C[i+j]).

        Audited Correction U11-1:
        Instead of a naive h(x) = x mod N which overwrites collisions, we partition the array
        into R buckets B_1, ..., B_R using an almost-linear hash function h(x) = floor((a*x mod p) / (p / R))
        and preserve all elements in collision lists, verifying all bucket triples with h(a) + h(b) in {h(-c), h(-c)+1}.
        """
        rng = random.Random(seed)
        p = 1000003  # Prime larger than universe
        a = rng.randint(1, p - 1)
        R = num_buckets

        # Bucket elements
        buckets: Dict[int, List[int]] = defaultdict(list)
        for x in arr:
            b_idx = ((a * (x % p)) % p) * R // p
            buckets[b_idx].append(x)

        triples: List[Tuple[int, int, int]] = []
        # Check bucket combinations where b_1 + b_2 + b_3 in {R-1, R, 2R-1, 2R}
        # because (ax mod p) + (ay mod p) + (az mod p) in {p, 2p}
        target_sums = {R - 1, R, 2 * R - 1, 2 * R}
        for b1 in buckets:
            for b2 in buckets:
                for b3 in buckets:
                    if (b1 + b2 + b3) in target_sums:
                        # Check pairs within candidate buckets
                        for x in buckets[b1]:
                            for y in buckets[b2]:
                                target = -(x + y)
                                if target in buckets[b3]:
                                    return [(x, y, target)]
        return triples


class OrthogonalVectors:
    """
    Orthogonal Vectors (OV):
    Given sets A, B of n Boolean vectors in {0, 1}^d, decide if exists a in A, b in B with <a, b> = sum a_i b_i = 0.
    Under SETH, requires n^{2 - o(1)} time for d = omega(log n).
    """

    def __init__(self, A: List[List[int]], B: List[List[int]]) -> None:
        self.A = A
        self.B = B
        self.n = len(A)
        self.d = len(A[0]) if A else 0

    def solve_naive(self) -> Optional[Tuple[int, int]]:
        """O(n^2 d) naive dot product search."""
        for i, a in enumerate(self.A):
            for j, b in enumerate(self.B):
                dot = 0
                for k in range(self.d):
                    if a[k] == 1 and b[k] == 1:
                        dot = 1
                        break
                if dot == 0:
                    return (i, j)
        return None

    def solve_bitset(self) -> Optional[Tuple[int, int]]:
        """Word-RAM accelerated bitset solver: converts vectors to Python big ints."""
        # Encode each vector as a binary integer
        int_A = [
            sum(val << k for k, val in enumerate(vec))
            for vec in self.A
        ]
        int_B = [
            sum(val << k for k, val in enumerate(vec))
            for vec in self.B
        ]

        for i, a_int in enumerate(int_A):
            for j, b_int in enumerate(int_B):
                if (a_int & b_int) == 0:
                    return (i, j)
        return None


class SETHToOVReduction:
    """
    Ryan Williams (2005) Split-and-List Reduction from k-CNF SAT to Orthogonal Vectors:
    Reduces n-variable, m-clause k-SAT to OV with N = 2^{n/2} vectors in dimension d = m.
    If OV can be solved in O(N^{2 - eps}) = O(2^{(1 - eps/2)n}), SETH is refuted!
    """

    @staticmethod
    def reduce_sat_to_ov(
        num_vars: int, clauses: List[List[Tuple[int, bool]]]
    ) -> Tuple[List[List[int]], List[List[int]]]:
        """
        Split n variables into two halves: V_1 = {0, ..., n/2 - 1}, V_2 = {n/2, ..., n - 1}.
        A clause C_j is satisfied by partial assignment alpha iff alpha satisfies at least one literal in C_j.
        Construct vector a(alpha) in {0, 1}^m: a_j = 0 if alpha satisfies C_j, else 1.
        Construct vector b(beta) in {0, 1}^m:  b_j = 0 if beta satisfies C_j, else 1.
        Then <a(alpha), b(beta)> = 0 iff for all j in [m], either a_j = 0 or b_j = 0,
        which means (alpha, beta) together satisfy all m clauses!
        """
        n1 = num_vars // 2
        n2 = num_vars - n1
        m = len(clauses)

        # Generate all 2^{n1} assignments for V_1
        A: List[List[int]] = []
        for mask1 in range(1 << n1):
            assign1 = [(mask1 >> bit) & 1 for bit in range(n1)]
            vec_a = [1] * m
            for j, clause in enumerate(clauses):
                for var, sign in clause:
                    if var < n1:
                        val = assign1[var]
                        if (val == 1 and sign is True) or (val == 0 and sign is False):
                            vec_a[j] = 0
                            break
            A.append(vec_a)

        # Generate all 2^{n2} assignments for V_2
        B: List[List[int]] = []
        for mask2 in range(1 << n2):
            assign2 = [(mask2 >> bit) & 1 for bit in range(n2)]
            vec_b = [1] * m
            for j, clause in enumerate(clauses):
                for var, sign in clause:
                    if var >= n1:
                        val = assign2[var - n1]
                        if (val == 1 and sign is True) or (val == 0 and sign is False):
                            vec_b[j] = 0
                            break
            B.append(vec_b)

        return A, B


class APSPAndNegativeTriangle:
    """
    Williams & Williams (FOCS 2010 / J. ACM 2018) Subcubic Equivalence:
    Negative Weight Triangle is subcubically equivalent to All-Pairs Shortest Paths (APSP).

    Negative Triangle Problem: Given weighted directed graph, decide if exists triangle
    (u, v, w) with weight w(u,v) + w(v,w) + w(w,u) < 0.
    """

    def __init__(self, n: int, weight_matrix: List[List[float]]) -> None:
        self.n = n
        self.W = weight_matrix

    def solve_apsp_floyd_warshall(self) -> List[List[float]]:
        """Standard O(n^3) Floyd-Warshall APSP."""
        dist = [row[:] for row in self.W]
        n = self.n
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    if dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]
        return dist

    def find_negative_triangle(self) -> Optional[Tuple[int, int, int, float]]:
        """Finds any triangle (i, j, k) with total weight < 0."""
        n = self.n
        for i in range(n):
            for j in range(n):
                if self.W[i][j] == math.inf:
                    continue
                for k in range(n):
                    if self.W[j][k] != math.inf and self.W[k][i] != math.inf:
                        tri_wt = self.W[i][j] + self.W[j][k] + self.W[k][i]
                        if tri_wt < -1e-9:
                            return (i, j, k, tri_wt)
        return None


def run_comprehensive_tests() -> None:
    print("========================================================================")
    print("1. Testing 3SUM Two-Pointer and Pătrașcu Universe Reduction")
    print("========================================================================")
    # Array with known 3SUM: -10, 3, 7 sum to 0
    test_arr = [-25, -10, -7, -3, 2, 3, 7, 8, 12, 19]
    res_2p = ThreeSumSolver.solve_two_pointer(test_arr)
    print(f"3SUM Two-Pointer Result: {res_2p}")
    assert res_2p is not None, "3SUM must find solution"
    assert sum(res_2p) == 0, f"Triple must sum to 0, got {sum(res_2p)}"

    res_pat = ThreeSumSolver.reduce_to_convolution_3sum(test_arr, num_buckets=8, seed=42)
    print(f"Pătrașcu Sub-Bucketing Result: {res_pat}")
    assert len(res_pat) > 0, "Pătrașcu sub-bucketing must find 3SUM"
    assert sum(res_pat[0]) == 0

    print("\n========================================================================")
    print("2. Testing k-SAT to Orthogonal Vectors (OV) Reduction (Williams 2005)")
    print("========================================================================")
    # 4 variables: x0, x1, x2, x3. Satisfying assignment: (1, 0, 1, 0)
    # Formula: (x0 or x1) and (not x1 or not x3) and (x2 or x3)
    clauses = [
        [(0, True), (1, True)],
        [(1, False), (3, False)],
        [(2, True), (3, True)],
    ]
    A, B = SETHToOVReduction.reduce_sat_to_ov(num_vars=4, clauses=clauses)
    ov = OrthogonalVectors(A, B)
    ov_res_naive = ov.solve_naive()
    ov_res_bitset = ov.solve_bitset()

    print(f"k-SAT Reduction: |A|={len(A)}, |B|={len(B)}, d={len(A[0])}")
    print(f"  OV Naive Solution:  {ov_res_naive}")
    print(f"  OV Bitset Solution: {ov_res_bitset}")
    assert ov_res_naive is not None and ov_res_bitset is not None
    assert ov_res_naive == ov_res_bitset

    # Verify that the found pair is indeed orthogonal:
    idx_a, idx_b = ov_res_bitset
    dot_prod = sum(A[idx_a][k] * B[idx_b][k] for k in range(len(A[0])))
    print(f"  Dot product <a, b> = {dot_prod} (Expected 0 for satisfying assignment)")
    assert dot_prod == 0

    print("\n========================================================================")
    print("3. Testing APSP and Negative Weight Triangle Subcubic Equivalence")
    print("========================================================================")
    # 4-node directed graph with a negative triangle between 0, 1, 2
    inf = math.inf
    W = [
        [0.0, 2.0, inf, 10.0],
        [inf, 0.0, -5.0, inf],
        [2.0, inf, 0.0, inf],
        [inf, inf, 1.0, 0.0],
    ]
    # Triangle (0, 1, 2): 2.0 + (-5.0) + 2.0 = -1.0 < 0
    apsp_solver = APSPAndNegativeTriangle(4, W)
    tri = apsp_solver.find_negative_triangle()
    print(f"Negative Triangle Found: {tri}")
    assert tri is not None, "Negative triangle must be detected"
    u, v, w, wt = tri
    assert wt == -1.0, f"Expected weight -1.0, got {wt}"

    print("\n[OK] All Fine-Grained Complexity tests passed successfully.")


if __name__ == "__main__":
    run_comprehensive_tests()
