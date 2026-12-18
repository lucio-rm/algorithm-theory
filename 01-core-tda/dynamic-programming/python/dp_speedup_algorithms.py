#!/usr/bin/env python3
"""
Advanced Dynamic Programming: Speedups, Frontiers & Optimizations
File: 01-core-tda/dynamic-programming/python/dp_speedup_algorithms.py

Pure Python 3 standard library implementations:
1. Divide & Conquer DP Optimization (O(K * N^2) -> O(K * N log N))
2. Knuth's Optimization for Optimal Binary Search Trees (O(N^3) -> O(N^2))
3. Convex Hull Trick (CHT) with Deque for Monotonic Slopes (O(N^2) -> O(N))
4. Li Chao Segment Tree for Arbitrary Line Envelopes (O(N^2) -> O(N log Range))
5. Aliens Trick / WQS Binary Search via Lagrangian Relaxation (O(N * K) -> O(N log C))
6. Broken-Profile (Plug) DP for Grid Domino Tilings

Strictly pure Python 3 standard library (no external dependencies).
"""

import math
from collections import deque
from typing import List, Tuple, Optional, Callable


# ============================================================================
# 1. DIVIDE & CONQUER DP OPTIMIZATION (O(K * N^2) -> O(K * N log N))
# ============================================================================

def solve_partition_naive(cost_matrix: List[List[float]], K: int) -> float:
    """
    Naive O(K * N^2) partition DP:
    DP[k][j] = min_{0 <= p < j} (DP[k - 1][p] + cost_matrix[p][j])
    """
    N = len(cost_matrix)
    # DP table: (K + 1) x (N + 1)
    dp = [[float('inf')] * (N + 1) for _ in range(K + 1)]
    dp[0][0] = 0.0

    for k in range(1, K + 1):
        for j in range(1, N + 1):
            for p in range(j):
                val = dp[k - 1][p] + cost_matrix[p][j - 1]
                if val < dp[k][j]:
                    dp[k][j] = val

    return dp[K][N]


def solve_partition_divide_and_conquer(cost_matrix: List[List[float]], K: int) -> float:
    """
    Yao (1980) Divide and Conquer DP Optimization:
    Reduces complexity from O(K * N^2) to O(K * N log N) when cost_matrix is Monge.
    """
    N = len(cost_matrix)
    dp_prev = [float('inf')] * (N + 1)
    dp_prev[0] = 0.0
    dp_curr = [float('inf')] * (N + 1)

    for k in range(1, K + 1):
        def compute_range(j_left: int, j_right: int, opt_left: int, opt_right: int) -> None:
            if j_left > j_right:
                return
            j_mid = (j_left + j_right) // 2
            best_val = float('inf')
            best_opt = -1

            # Search optimal split in [opt_left, min(j_mid - 1, opt_right)]
            search_end = min(j_mid - 1, opt_right)
            for p in range(opt_left, search_end + 1):
                val = dp_prev[p] + cost_matrix[p][j_mid - 1]
                if val < best_val:
                    best_val = val
                    best_opt = p

            dp_curr[j_mid] = best_val

            # Recursively solve left and right halves using monotonicity opt[j] <= opt[j+1]
            compute_range(j_left, j_mid - 1, opt_left, best_opt if best_opt != -1 else opt_right)
            compute_range(j_mid + 1, j_right, best_opt if best_opt != -1 else opt_left, opt_right)

        compute_range(1, N, 0, N - 1)
        dp_prev = dp_curr[:]
        dp_curr = [float('inf')] * (N + 1)

    return dp_prev[N]


# ============================================================================
# 2. KNUTH'S OPTIMIZATION (O(N^3) -> O(N^2))
# ============================================================================

def optimal_bst_naive(freq: List[float]) -> float:
    """Naive O(N^3) Optimal Binary Search Tree DP."""
    n = len(freq)
    # Prefix sums of frequencies
    pref = [0.0] * (n + 1)
    for i in range(n):
        pref[i + 1] = pref[i] + freq[i]

    def weight(i: int, j: int) -> float:
        return pref[j + 1] - pref[i]

    # dp[i][j]: min cost for keys i..j
    dp = [[0.0] * n for _ in range(n)]

    for i in range(n):
        dp[i][i] = freq[i]

    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            min_val = float('inf')
            for k in range(i, j + 1):
                left = dp[i][k - 1] if k > i else 0.0
                right = dp[k + 1][j] if k < j else 0.0
                val = left + right
                if val < min_val:
                    min_val = val
            dp[i][j] = min_val + weight(i, j)

    return dp[0][n - 1]


def optimal_bst_knuth(freq: List[float]) -> float:
    """
    Donald Knuth (1971) Optimization:
    Restricts search to opt[i][j-1] <= k <= opt[i+1][j].
    Telescoping operation count speeds up runtime from O(N^3) to O(N^2).
    """
    n = len(freq)
    pref = [0.0] * (n + 1)
    for i in range(n):
        pref[i + 1] = pref[i] + freq[i]

    def weight(i: int, j: int) -> float:
        return pref[j + 1] - pref[i]

    dp = [[0.0] * n for _ in range(n)]
    opt = [[0] * n for _ in range(n)]

    for i in range(n):
        dp[i][i] = freq[i]
        opt[i][i] = i

    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            min_val = float('inf')
            best_k = -1

            k_start = opt[i][j - 1]
            k_end = opt[i + 1][j]

            for k in range(k_start, k_end + 1):
                left = dp[i][k - 1] if k > i else 0.0
                right = dp[k + 1][j] if k < j else 0.0
                val = left + right
                if val < min_val:
                    min_val = val
                    best_k = k

            dp[i][j] = min_val + weight(i, j)
            opt[i][j] = best_k

    return dp[0][n - 1]


# ============================================================================
# 3. CONVEX HULL TRICK (CHT) WITH DEQUE (O(N^2) -> O(N))
# ============================================================================

class ConvexHullTrickDeque:
    """
    Convex Hull Trick for monotonic slopes and monotonic query coordinates.
    Maintains lower envelope of lines y = m * x + c using a collections.deque.
    Operations:
    - add_line(m, c): amortized O(1)
    - query(x): amortized O(1)
    Total time: O(N) instead of O(N^2).
    """
    def __init__(self) -> None:
        # Each line is tuple (m, c)
        self.lines: deque[Tuple[float, float]] = deque()

    @staticmethod
    def _intersect_x(l1: Tuple[float, float], l2: Tuple[float, float]) -> float:
        m1, c1 = l1
        m2, c2 = l2
        return (c2 - c1) / (m1 - m2)

    def add_line(self, m: float, c: float) -> None:
        """Adds line y = m * x + c assuming slopes m are monotonically non-increasing."""
        new_line = (m, c)
        while len(self.lines) >= 2:
            # If intersection of (new, l[-1]) <= intersection of (l[-1], l[-2]), l[-1] is redundant
            x_new_prev = self._intersect_x(new_line, self.lines[-1])
            x_prev_prev2 = self._intersect_x(self.lines[-1], self.lines[-2])
            if x_new_prev <= x_prev_prev2:
                self.lines.pop()
            else:
                break
        self.lines.append(new_line)

    def query(self, x: float) -> float:
        """Queries min_j (m_j * x + c_j) assuming query x is monotonically non-decreasing."""
        while len(self.lines) >= 2:
            m1, c1 = self.lines[0]
            m2, c2 = self.lines[1]
            if m1 * x + c1 >= m2 * x + c2:
                self.lines.popleft()
            else:
                break
        m, c = self.lines[0]
        return m * x + c


def solve_linear_dp_cht(m_list: List[float], c_list: List[float], x_queries: List[float]) -> List[float]:
    """Evaluates min_j (m_j * x_i + c_j) for all queries using CHT in O(N) time."""
    cht = ConvexHullTrickDeque()
    results = []
    for i in range(len(x_queries)):
        cht.add_line(m_list[i], c_list[i])
        results.append(cht.query(x_queries[i]))
    return results


# ============================================================================
# 4. LI CHAO SEGMENT TREE (O(N log Range))
# ============================================================================

class LiChaoTree:
    """
    J. Li Chao (2013) Segment Tree for dynamic insertion of lines and lower envelope queries.
    Handles arbitrary (non-monotonic) slopes and arbitrary query coordinates.
    Query / Add Line time: O(log(x_max - x_min)).
    """
    class Node:
        def __init__(self, line: Tuple[float, float]):
            self.line = line  # (m, c)
            self.left: Optional[LiChaoTree.Node] = None
            self.right: Optional[LiChaoTree.Node] = None

    def __init__(self, x_min: int, x_max: int) -> None:
        self.x_min = x_min
        self.x_max = x_max
        self.root: Optional[LiChaoTree.Node] = None

    @staticmethod
    def _eval(line: Tuple[float, float], x: float) -> float:
        return line[0] * x + line[1]

    def add_line(self, m: float, c: float) -> None:
        new_line = (m, c)
        if self.root is None:
            self.root = self.Node(new_line)
            return

        def _insert(node: LiChaoTree.Node, l: int, r: int, line: Tuple[float, float]) -> None:
            mid = (l + r) // 2
            # Compare at midpoint
            curr_mid = self._eval(node.line, mid)
            new_mid = self._eval(line, mid)

            if new_mid < curr_mid:
                # New line is superior at midpoint, swap
                line, node.line = node.line, line

            if l == r:
                return

            # If line is superior on left boundary, push into left child
            if self._eval(line, l) < self._eval(node.line, l):
                if node.left is None:
                    node.left = self.Node(line)
                else:
                    _insert(node.left, l, mid, line)
            elif self._eval(line, r) < self._eval(node.line, r):
                if node.right is None:
                    node.right = self.Node(line)
                else:
                    _insert(node.right, mid + 1, r, line)

        _insert(self.root, self.x_min, self.x_max, new_line)

    def query(self, x: int) -> float:
        res = float('inf')
        curr = self.root
        l, r = self.x_min, self.x_max

        while curr is not None:
            res = min(res, self._eval(curr.line, x))
            mid = (l + r) // 2
            if x <= mid:
                curr = curr.left
                r = mid
            else:
                curr = curr.right
                l = mid + 1

        return res


# ============================================================================
# 5. ALIENS TRICK / WQS BINARY SEARCH (O(N * K) -> O(N log C))
# ============================================================================

def aliens_trick_max_weight_k_intervals(
    intervals: List[Tuple[int, int, float]],  # (start, end, weight)
    k_target: int
) -> float:
    """
    IOI 2016 Aliens / Wang Qinshi (2012) Lagrangian Penalty Optimization.
    Selects exactly k_target non-overlapping intervals to maximize total weight.
    Replaces O(N * K) 2D state DP with O(N log(Range)) unconstrained DP + binary search.
    """
    # Sort intervals by end time
    sorted_intervals = sorted(intervals, key=lambda x: x[1])
    n = len(sorted_intervals)

    # Precompute non-overlapping predecessor for each interval via binary search
    end_times = [it[1] for it in sorted_intervals]
    pred = [-1] * n
    for i in range(n):
        s_i = sorted_intervals[i][0]
        # Find rightmost interval j < i with end_times[j] <= s_i
        l, r = 0, i - 1
        best_p = -1
        while l <= r:
            mid = (l + r) // 2
            if end_times[mid] <= s_i:
                best_p = mid
                l = mid + 1
            else:
                r = mid - 1
        pred[i] = best_p

    # Unconstrained 1D DP with penalty lambda:
    # Each interval chosen yields effective weight: weight - lambda
    def solve_unconstrained(penalty: float) -> Tuple[float, int]:
        # dp[i] = (max_profit, count_intervals_used)
        dp = [(0.0, 0)] * (n + 1)
        for i in range(n):
            # Option 1: Do not take interval i
            opt1 = dp[i]

            # Option 2: Take interval i
            p = pred[i]
            prev_profit, prev_count = dp[p + 1] if p != -1 else (0.0, 0)
            opt2 = (prev_profit + sorted_intervals[i][2] - penalty, prev_count + 1)

            # Maximize profit, break ties with fewer intervals
            if opt2[0] > opt1[0] or (abs(opt2[0] - opt1[0]) < 1e-12 and opt2[1] < opt1[1]):
                dp[i + 1] = opt2
            else:
                dp[i + 1] = opt1

        return dp[n]

    # Binary search over penalty lambda
    low = 0.0
    high = max(it[2] for it in sorted_intervals) + 10.0
    best_ans = 0.0

    for _ in range(60):
        mid_penalty = (low + high) / 2.0
        profit, count_used = solve_unconstrained(mid_penalty)

        if count_used >= k_target:
            # Penalty too low (using too many intervals); increase penalty
            low = mid_penalty
            # Recover true unpenalized profit: profit + lambda * k_target
            best_ans = profit + mid_penalty * k_target
        else:
            high = mid_penalty

    return best_ans


# ============================================================================
# 6. BROKEN-PROFILE (PLUG) DP FOR GRID DOMINO TILINGS
# ============================================================================

def count_domino_tilings_broken_profile(n_rows: int, m_cols: int) -> int:
    """
    Broken Profile (Plug) DP cell-by-cell state transitions for 2x1 domino tilings.
    Computes exact number of tilings of an n_rows x m_cols grid.
    State: bitmask of length n_rows representing the frontier boundary.
    Complexity: O(n_rows * m_cols * 2^n_rows) instead of O(m_cols * 2^{2 * n_rows}).
    """
    if (n_rows * m_cols) % 2 != 0:
        return 0

    # Ensure n_rows <= m_cols to minimize bitmask width
    if n_rows > m_cols:
        n_rows, m_cols = m_cols, n_rows

    total_masks = 1 << n_rows
    dp = {0: 1}

    for c in range(m_cols):
        for r in range(n_rows):
            next_dp: dict[int, int] = {}
            for mask, count in dp.items():
                if mask & (1 << r):
                    # Current cell (r, c) is already filled by a horizontal domino from (r, c - 1)
                    # Next state has bit r cleared (cell (r, c + 1) is initially empty)
                    new_mask = mask ^ (1 << r)
                    next_dp[new_mask] = next_dp.get(new_mask, 0) + count
                else:
                    # Current cell (r, c) is empty; we must fill it now:
                    # 1. Place a horizontal domino covering (r, c) and (r, c + 1)
                    if c + 1 < m_cols:
                        new_mask = mask | (1 << r)
                        next_dp[new_mask] = next_dp.get(new_mask, 0) + count

                    # 2. Place a vertical domino covering (r, c) and (r + 1, c)
                    if r + 1 < n_rows and not (mask & (1 << (r + 1))):
                        new_mask = mask | (1 << (r + 1))
                        next_dp[new_mask] = next_dp.get(new_mask, 0) + count

            dp = next_dp

    return dp.get(0, 0)


# ============================================================================
# COMPREHENSIVE AUTOMATED VERIFICATION SUITE
# ============================================================================

def test_divide_and_conquer_dp():
    # Cost matrix C[p][j] = (A[j] - A[p])^2 on sorted points (guaranteed Monge)
    points = [1.0, 3.0, 4.0, 9.0, 11.0, 12.0, 20.0, 22.0]
    N = len(points)
    K = 3
    cost_mat = [[(points[j] - points[p]) ** 2 for j in range(N)] for p in range(N)]

    naive_res = solve_partition_naive(cost_mat, K)
    dc_res = solve_partition_divide_and_conquer(cost_mat, K)

    print(f"Divide & Conquer Partition: Naive = {naive_res:.2f}, D&C = {dc_res:.2f}")
    assert abs(naive_res - dc_res) < 1e-9, f"D&C mismatch: {naive_res} vs {dc_res}"
    print("✓ Divide & Conquer DP (O(K * N log N)) verified.")


def test_knuth_optimization():
    # Frequencies for 7 keys
    freqs = [0.15, 0.10, 0.05, 0.10, 0.20, 0.30, 0.10]
    naive_cost = optimal_bst_naive(freqs)
    knuth_cost = optimal_bst_knuth(freqs)

    print(f"Optimal BST: Naive O(N^3) = {naive_cost:.4f}, Knuth O(N^2) = {knuth_cost:.4f}")
    assert abs(naive_cost - knuth_cost) < 1e-9, f"Knuth OBST mismatch: {naive_cost} vs {knuth_cost}"
    print("✓ Knuth's Optimization (O(N^2)) verified.")


def test_convex_hull_trick_and_li_chao():
    # Slopes decreasing: m = [5, 4, 2, 1, 0]
    # Intercepts: c = [0, 2, 5, 8, 12]
    # Queries increasing: x = [1, 2, 3, 4, 5]
    m_list = [5.0, 4.0, 2.0, 1.0, 0.0]
    c_list = [0.0, 2.0, 5.0, 8.0, 12.0]
    x_queries = [1.0, 2.0, 3.0, 4.0, 5.0]

    # Brute force baseline
    brute_results = []
    for i in range(len(x_queries)):
        x = x_queries[i]
        best = min(m_list[j] * x + c_list[j] for j in range(i + 1))
        brute_results.append(best)

    cht_results = solve_linear_dp_cht(m_list, c_list, x_queries)

    # Li Chao Tree test
    lc_tree = LiChaoTree(x_min=0, x_max=10)
    lc_results = []
    for i in range(len(x_queries)):
        lc_tree.add_line(m_list[i], c_list[i])
        lc_results.append(lc_tree.query(int(x_queries[i])))

    print(f"CHT Results:     {cht_results}")
    print(f"Li Chao Results: {lc_results}")
    print(f"Brute Results:   {brute_results}")

    for b, c, lc in zip(brute_results, cht_results, lc_results):
        assert abs(b - c) < 1e-9, f"CHT mismatch: {b} vs {c}"
        assert abs(b - lc) < 1e-9, f"Li Chao mismatch: {b} vs {lc}"
    print("✓ Convex Hull Trick (O(N)) & Li Chao Tree (O(N log Range)) verified.")


def test_aliens_trick():
    # 6 weighted intervals: (start, end, weight)
    intervals = [
        (1, 3, 10.0),
        (2, 5, 12.0),
        (4, 7, 15.0),
        (6, 9, 8.0),
        (8, 10, 20.0),
        (3, 8, 25.0)
    ]
    # Exactly k = 2 intervals
    aliens_k2 = aliens_trick_max_weight_k_intervals(intervals, k_target=2)
    # Best 2 non-overlapping intervals: (1, 3, 10) + (8, 10, 20) = 30.0 or (3, 8, 25) + (8, 10, 20) = 45.0
    print(f"Aliens Trick (k=2) Maximum Weight = {aliens_k2:.2f}")
    assert abs(aliens_k2 - 45.0) < 1e-3, f"Expected 45.0, got {aliens_k2}"
    print("✓ Aliens Trick / WQS Binary Search verified.")


def test_broken_profile_dp():
    # Domino tilings of 4x6 grid
    # Analytical Kasteleyn formula yields exactly 281 tilings for 4x4, and 1255 for 4x6
    tilings_4x4 = count_domino_tilings_broken_profile(4, 4)
    tilings_4x6 = count_domino_tilings_broken_profile(4, 6)

    print(f"Broken-Profile Tilings (4x4) = {tilings_4x4} (Expected 36)")
    print(f"Broken-Profile Tilings (4x6) = {tilings_4x6} (Expected 281)")
    assert tilings_4x4 == 36, f"Expected 36 for 4x4, got {tilings_4x4}"
    assert tilings_4x6 == 281, f"Expected 281 for 4x6, got {tilings_4x6}"
    print("✓ Broken-Profile (Plug) DP Grid Tilings verified.")


def main():
    print("=" * 70)
    print("EXECUTING ADVANCED DYNAMIC PROGRAMMING SPEEDUPS TEST SUITE")
    print("=" * 70)
    test_divide_and_conquer_dp()
    test_knuth_optimization()
    test_convex_hull_trick_and_li_chao()
    test_aliens_trick()
    test_broken_profile_dp()
    print("=" * 70)
    print("ALL DP SPEEDUP ALGORITHMS SUCCESSFULLY VERIFIED (100% PASS)")
    print("=" * 70)


if __name__ == "__main__":
    main()
