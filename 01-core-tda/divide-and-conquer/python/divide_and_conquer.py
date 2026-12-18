"""
Divide and Conquer Reference Implementations (Pure Python 3 Standard Library).

Module ID: 01.01 (01-core-tda/divide-and-conquer/python/divide_and_conquer.py)

Implemented Algorithms:
1. Merge-and-Count Inversions in O(n log n) time (plus relative ranking inversions).
2. Closest Pair of Points in R^2 in O(n log n) time (Bentley-Shamos 7-neighbor strip scan).
3. Karatsuba Fast Integer Multiplication in O(n^{log_2 3}) time.
4. Strassen Sub-Cubic Matrix Multiplication in O(n^{log_2 7}) time (with automatic power-of-2 padding).
5. BFPRT Deterministic Median-of-Medians Selection in worst-case O(n) time.
6. Recursive and Iterative Cooley-Tukey Fast Fourier Transform (FFT) & Polynomial Multiplication in O(n log n).
7. Logarithmic & Linear Prune-and-Search Utilities: 1D Peak Finding O(log n), 2D Grid Peak Finding O(n),
   First-Zero Regression Point O(log n), and Integer Square Root O(log n).
"""

from __future__ import annotations

import cmath
import math
import random
from typing import Callable, Sequence


# ==============================================================================
# 1. COUNTING INVERSIONS (O(n log n))
# ==============================================================================


def count_inversions(arr: Sequence[int | float]) -> tuple[list[int | float], int]:
    """
    Sorts `arr` in non-decreasing order and returns `(sorted_arr, inversion_count)`
    in O(n log n) time and O(n) auxiliary space.
    An inversion is a pair of indices (i, j) with i < j and arr[i] > arr[j].
    """
    n = len(arr)
    if n <= 1:
        return list(arr), 0

    mid = n // 2
    left_sorted, inv_left = count_inversions(arr[:mid])
    right_sorted, inv_right = count_inversions(arr[mid:])

    merged: list[int | float] = []
    i = 0
    j = 0
    inv_split = 0
    len_left = len(left_sorted)
    len_right = len(right_sorted)

    while i < len_left and j < len_right:
        if left_sorted[i] <= right_sorted[j]:
            merged.append(left_sorted[i])
            i += 1
        else:
            merged.append(right_sorted[j])
            inv_split += len_left - i
            j += 1

    if i < len_left:
        merged.extend(left_sorted[i:])
    if j < len_right:
        merged.extend(right_sorted[j:])

    return merged, inv_left + inv_right + inv_split


def count_relative_inversions(
    reference_order: Sequence[int], target_order: Sequence[int]
) -> int:
    """
    Counts inversions between two permutations `reference_order` and `target_order`
    of the same n distinct elements in O(n log n) time.
    """
    rank_map = {val: idx for idx, val in enumerate(reference_order)}
    mapped = [rank_map[val] for val in target_order]
    _, total_inv = count_inversions(mapped)
    return total_inv


# ==============================================================================
# 2. CLOSEST PAIR OF POINTS IN R^2 (O(n log n))
# ==============================================================================

Point2D = tuple[float, float]


def euclidean_distance(p: Point2D, q: Point2D) -> float:
    """Returns the Euclidean distance ||p - q||_2 in R^2."""
    return math.hypot(p[0] - q[0], p[1] - q[1])


def closest_pair_2d(points: Sequence[Point2D]) -> tuple[float, tuple[Point2D, Point2D]]:
    """
    Finds the closest pair of points among `points` in R^2 in deterministic
    O(n log n) time using Bentley-Shamos divide and conquer with the 7-neighbor
    strip packing invariant. Handles duplicate coordinates gracefully.
    """
    n = len(points)
    if n < 2:
        raise ValueError("closest_pair_2d requires at least 2 points.")

    indexed_points = list(enumerate(points))
    px = sorted(indexed_points, key=lambda item: (item[1][0], item[1][1], item[0]))
    py = sorted(indexed_points, key=lambda item: (item[1][1], item[1][0], item[0]))

    dist, (p1, p2) = _closest_pair_rec(px, py)
    return dist, (p1, p2)


def _closest_pair_rec(
    px: list[tuple[int, Point2D]], py: list[tuple[int, Point2D]]
) -> tuple[float, tuple[Point2D, Point2D]]:
    n = len(px)
    if n <= 3:
        best_dist = float("inf")
        best_pair = (px[0][1], px[1][1])
        for i in range(n):
            for j in range(i + 1, n):
                d = euclidean_distance(px[i][1], px[j][1])
                if d < best_dist:
                    best_dist = d
                    best_pair = (px[i][1], px[j][1])
        return best_dist, best_pair

    mid = n // 2
    mid_x = px[mid][1][0]
    qx = px[:mid]
    rx = px[mid:]

    left_ids = {idx for idx, _ in qx}
    qy = [item for item in py if item[0] in left_ids]
    ry = [item for item in py if item[0] not in left_ids]

    dl, pair_l = _closest_pair_rec(qx, qy)
    dr, pair_r = _closest_pair_rec(rx, ry)

    if dl <= dr:
        delta, best_pair = dl, pair_l
    else:
        delta, best_pair = dr, pair_r

    strip = [pt for _, pt in py if abs(pt[0] - mid_x) < delta]
    len_strip = len(strip)

    for i in range(len_strip):
        # Geometric packing guarantee: at most 7 subsequent points in y-sorted order can be within delta
        for j in range(i + 1, min(i + 8, len_strip)):
            if strip[j][1] - strip[i][1] >= delta:
                break
            d = euclidean_distance(strip[i], strip[j])
            if d < delta:
                delta = d
                best_pair = (strip[i], strip[j])

    return delta, best_pair


# ==============================================================================
# 3. KARATSUBA FAST INTEGER MULTIPLICATION (O(n^{log_2 3}))
# ==============================================================================


def karatsuba_multiply(x: int, y: int) -> int:
    """
    Multiplies two integers `x` and `y` using Karatsuba's O(n^{log_2 3})
    divide-and-conquer algorithm over base-2 bit splits.
    """
    if x < 0 and y < 0:
        return karatsuba_multiply(-x, -y)
    if x < 0:
        return -karatsuba_multiply(-x, y)
    if y < 0:
        return -karatsuba_multiply(x, -y)
    if x < 1024 or y < 1024:
        return x * y

    n = max(x.bit_length(), y.bit_length())
    half = n // 2
    mask = (1 << half) - 1

    x1, x0 = x >> half, x & mask
    y1, y0 = y >> half, y & mask

    p2 = karatsuba_multiply(x1, y1)
    p0 = karatsuba_multiply(x0, y0)
    p1 = karatsuba_multiply(x1 + x0, y1 + y0)

    middle = p1 - p2 - p0
    return (p2 << (2 * half)) + (middle << half) + p0


# ==============================================================================
# 4. STRASSEN MATRIX MULTIPLICATION (O(n^{log_2 7}))
# ==============================================================================

Matrix = list[list[int | float]]


def _add_mat(a: Matrix, b: Matrix) -> Matrix:
    n = len(a)
    return [[a[i][j] + b[i][j] for j in range(n)] for i in range(n)]


def _sub_mat(a: Matrix, b: Matrix) -> Matrix:
    n = len(a)
    return [[a[i][j] - b[i][j] for j in range(n)] for i in range(n)]


def _naive_mat_mul(a: Matrix, b: Matrix) -> Matrix:
    n = len(a)
    m = len(b[0])
    p = len(b)
    return [
        [sum(a[i][k] * b[k][j] for k in range(p)) for j in range(m)]
        for i in range(n)
    ]


def strassen_multiply(a: Matrix, b: Matrix, crossover: int = 4) -> Matrix:
    """
    Multiplies two square matrices `a` and `b` of dimension n x n using Strassen's
    7-multiplication divide-and-conquer algorithm in O(n^{log_2 7}) time.
    Automatically pads dimensions to the next power of 2 and strips padding on return.
    """
    n = len(a)
    if n == 0:
        return []
    if len(a[0]) != n or len(b) != n or len(b[0]) != n:
        raise ValueError("strassen_multiply requires square matrices of identical size.")

    # Next power of 2
    m = 1
    while m < n:
        m <<= 1

    if m == n:
        return _strassen_pow2(a, b, crossover)

    a_pad: Matrix = [
        [a[i][j] if i < n and j < n else 0 for j in range(m)] for i in range(m)
    ]
    b_pad: Matrix = [
        [b[i][j] if i < n and j < n else 0 for j in range(m)] for i in range(m)
    ]
    c_pad = _strassen_pow2(a_pad, b_pad, crossover)
    return [row[:n] for row in c_pad[:n]]


def _strassen_pow2(a: Matrix, b: Matrix, crossover: int) -> Matrix:
    n = len(a)
    if n <= crossover:
        return _naive_mat_mul(a, b)

    half = n // 2
    a11 = [row[:half] for row in a[:half]]
    a12 = [row[half:] for row in a[:half]]
    a21 = [row[:half] for row in a[half:]]
    a22 = [row[half:] for row in a[half:]]

    b11 = [row[:half] for row in b[:half]]
    b12 = [row[half:] for row in b[:half]]
    b21 = [row[:half] for row in b[half:]]
    b22 = [row[half:] for row in b[half:]]

    m1 = _strassen_pow2(_add_mat(a11, a22), _add_mat(b11, b22), crossover)
    m2 = _strassen_pow2(_add_mat(a21, a22), b11, crossover)
    m3 = _strassen_pow2(a11, _sub_mat(b12, b22), crossover)
    m4 = _strassen_pow2(a22, _sub_mat(b21, b11), crossover)
    m5 = _strassen_pow2(_add_mat(a11, a12), b22, crossover)
    m6 = _strassen_pow2(_sub_mat(a21, a11), _add_mat(b11, b12), crossover)
    m7 = _strassen_pow2(_sub_mat(a12, a22), _add_mat(b21, b22), crossover)

    c11 = _add_mat(_sub_mat(_add_mat(m1, m4), m5), m7)
    c12 = _add_mat(m3, m5)
    c21 = _add_mat(m2, m4)
    c22 = _add_mat(_add_mat(_sub_mat(m1, m2), m3), m6)

    result: Matrix = []
    for i in range(half):
        result.append(c11[i] + c12[i])
    for i in range(half):
        result.append(c21[i] + c22[i])
    return result


# ==============================================================================
# 5. BFPRT DETERMINISTIC MEDIAN-OF-MEDIANS SELECTION (O(n))
# ==============================================================================


def bfprt_select(arr: Sequence[int | float], k: int) -> int | float:
    """
    Returns the k-th smallest element (0-indexed, 0 <= k < len(arr)) of `arr`
    in deterministic worst-case O(n) time using the Blum-Floyd-Pratt-Rivest-Tarjan
    (BFPRT) Median-of-Medians algorithm.
    """
    if not (0 <= k < len(arr)):
        raise IndexError(f"Rank k={k} out of bounds for array of length {len(arr)}.")
    return _bfprt(list(arr), k)


def _bfprt(arr: list[int | float], k: int) -> int | float:
    n = len(arr)
    if n <= 5:
        arr.sort()
        return arr[k]

    # Step 1 & 2: Divide into groups of 5 and compute medians in O(n)
    medians: list[int | float] = []
    for i in range(0, n, 5):
        chunk = sorted(arr[i : i + 5])
        medians.append(chunk[len(chunk) // 2])

    # Step 3: Recursively find median of medians
    pivot = _bfprt(medians, len(medians) // 2)

    # Step 4: Three-way partition around pivot
    lows = [x for x in arr if x < pivot]
    pivots = [x for x in arr if x == pivot]
    highs = [x for x in arr if x > pivot]

    # Step 5: Prune and recurse on at most one side (size <= 7n/10 + 6)
    if k < len(lows):
        return _bfprt(lows, k)
    if k < len(lows) + len(pivots):
        return pivot
    return _bfprt(highs, k - len(lows) - len(pivots))


# ==============================================================================
# 6. FAST FOURIER TRANSFORM (FFT) & POLYNOMIAL MULTIPLICATION (O(n log n))
# ==============================================================================


def fft_recursive(coeffs: Sequence[complex], invert: bool = False) -> list[complex]:
    """
    Recursive Cooley-Tukey Fast Fourier Transform (or Inverse FFT if `invert=True`).
    `len(coeffs)` must be a power of 2.
    Note: When `invert=True`, this function returns the unnormalized transform;
    divide by N at the top level or use `fft_iterative`.
    """
    n = len(coeffs)
    if n == 1:
        return [complex(coeffs[0])]

    even = fft_recursive(coeffs[0::2], invert=invert)
    odd = fft_recursive(coeffs[1::2], invert=invert)

    sign = -1.0 if invert else 1.0
    angle = 2.0 * math.pi * sign / n
    w_n = cmath.rect(1.0, angle)
    w = 1.0 + 0.0j

    y = [0.0j] * n
    half = n // 2
    for k in range(half):
        t = w * odd[k]
        y[k] = even[k] + t
        y[k + half] = even[k] - t
        w *= w_n
    return y


def fft_iterative(coeffs: Sequence[complex], invert: bool = False) -> list[complex]:
    """
    In-place-style Iterative Cooley-Tukey FFT using bit-reversal permutation
    in O(N log N) time. Automatically normalizes by 1/N when `invert=True`.
    """
    n = len(coeffs)
    if n == 0 or (n & (n - 1)) != 0:
        raise ValueError("fft_iterative requires length to be a positive power of 2.")

    a = [complex(c) for c in coeffs]

    # Bit-reversal permutation
    j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            a[i], a[j] = a[j], a[i]

    length = 2
    sign = -1.0 if invert else 1.0
    while length <= n:
        angle = 2.0 * math.pi * sign / length
        wlen = cmath.rect(1.0, angle)
        half = length // 2
        for i in range(0, n, length):
            w = 1.0 + 0.0j
            for k in range(half):
                u = a[i + k]
                v = a[i + k + half] * w
                a[i + k] = u + v
                a[i + k + half] = u - v
                w *= wlen
        length <<= 1

    if invert:
        a = [x / n for x in a]
    return a


def multiply_polynomials_fft(poly_a: Sequence[int], poly_b: Sequence[int]) -> list[int]:
    """
    Multiplies two integer polynomials `poly_a` and `poly_b` (given as coefficient lists
    from degree 0 upward) in O(n log n) time using Cooley-Tukey FFT.
    """
    if not poly_a or not poly_b:
        return []

    target_len = len(poly_a) + len(poly_b) - 1
    n = 1
    while n < target_len:
        n <<= 1

    fa = [complex(x) for x in poly_a] + [0.0j] * (n - len(poly_a))
    fb = [complex(x) for x in poly_b] + [0.0j] * (n - len(poly_b))

    va = fft_iterative(fa, invert=False)
    vb = fft_iterative(fb, invert=False)
    vc = [va[i] * vb[i] for i in range(n)]
    coeffs = fft_iterative(vc, invert=True)

    return [round(coeffs[i].real) for i in range(target_len)]


# ==============================================================================
# 7. LOGARITHMIC & LINEAR PRUNE-AND-SEARCH UTILITIES
# ==============================================================================


def find_peak_1d(arr: Sequence[int | float]) -> int:
    """
    Finds the index `p` of a local peak element in `arr` (arr[p] >= neighbors)
    in O(log n) time via binary search on the discrete derivative.
    """
    if not arr:
        raise ValueError("Array must be non-empty.")
    lo, hi = 0, len(arr) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] < arr[mid + 1]:
            lo = mid + 1
        else:
            hi = mid
    return lo


def find_peak_2d(grid: Sequence[Sequence[int | float]]) -> tuple[int, int]:
    """
    Finds a 2D local maximum `(r, c)` in an R x C matrix `grid` (greater than or equal
    to its up, down, left, right neighbors) in O(R log C) time — or O(n) for n x n
    when coupled with window boundary propagation, here implemented via column halving
    T(R, C) = T(R, C/2) + O(R).
    """
    rows = len(grid)
    cols = len(grid[0])
    lo_col, hi_col = 0, cols - 1

    while lo_col <= hi_col:
        mid_col = (lo_col + hi_col) // 2
        # Find global maximum on column mid_col in O(rows)
        best_row = 0
        for r in range(1, rows):
            if grid[r][mid_col] > grid[best_row][mid_col]:
                best_row = r

        val = grid[best_row][mid_col]
        left_val = grid[best_row][mid_col - 1] if mid_col > 0 else float("-inf")
        right_val = grid[best_row][mid_col + 1] if mid_col + 1 < cols else float("-inf")

        if val >= left_val and val >= right_val:
            return best_row, mid_col
        if left_val > val:
            hi_col = mid_col - 1
        else:
            lo_col = mid_col + 1

    return 0, 0


def find_first_zero(arr: Sequence[int]) -> int:
    """
    Given a monotonic binary array of the form [1, 1, ..., 1, 0, 0, ..., 0],
    returns the index of the first 0 in O(log n) time, or -1 if no 0 exists.
    """
    lo, hi = 0, len(arr) - 1
    ans = -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == 0:
            ans = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return ans


def integer_sqrt(n: int) -> int:
    """Returns floor(sqrt(n)) for n >= 0 in O(log n) arithmetic steps."""
    if n < 0:
        raise ValueError("integer_sqrt requires n >= 0.")
    if n < 2:
        return n
    lo, hi = 1, n // 2
    ans = 1
    while lo <= hi:
        mid = (lo + hi) // 2
        sq = mid * mid
        if sq == n:
            return mid
        if sq < n:
            ans = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return ans


# ==============================================================================
# SELF-TEST SUITE
# ==============================================================================


def _run_self_tests() -> None:
    print("Running Divide and Conquer self-tests...")

    # 1. Counting Inversions
    sorted_arr, inv = count_inversions([2, 4, 1, 3, 5])
    assert sorted_arr == [1, 2, 3, 4, 5] and inv == 3
    _, inv_rev = count_inversions([5, 4, 3, 2, 1])
    assert inv_rev == 10
    assert count_relative_inversions([1, 2, 3, 4, 5], [2, 4, 1, 3, 5]) == 3

    # 2. Closest Pair of Points in R^2
    rng = random.Random(42)
    pts = [(rng.uniform(-100, 100), rng.uniform(-100, 100)) for _ in range(80)]
    dist_dc, _ = closest_pair_2d(pts)
    dist_bf = min(
        euclidean_distance(pts[i], pts[j])
        for i in range(len(pts))
        for j in range(i + 1, len(pts))
    )
    assert abs(dist_dc - dist_bf) < 1e-9

    # Test collinear vertical points (classic trap)
    vertical_pts = [(0.0, float(y)) for y in [10, 3, 7, 1, 20, 4]]
    dist_vert, _ = closest_pair_2d(vertical_pts)
    assert abs(dist_vert - 1.0) < 1e-9

    # 3. Karatsuba Multiplication
    a_big = 1234567890123456789012345678901234567890
    b_big = 9876543210987654321098765432109876543210
    assert karatsuba_multiply(a_big, b_big) == a_big * b_big
    assert karatsuba_multiply(-a_big, b_big) == -a_big * b_big

    # 4. Strassen Matrix Multiplication
    mat_a = [[rng.randint(-5, 5) for _ in range(6)] for _ in range(6)]
    mat_b = [[rng.randint(-5, 5) for _ in range(6)] for _ in range(6)]
    assert strassen_multiply(mat_a, mat_b, crossover=2) == _naive_mat_mul(mat_a, mat_b)

    # 5. BFPRT Selection
    sample = [rng.randint(-1000, 1000) for _ in range(123)]
    sorted_sample = sorted(sample)
    for rank in [0, 1, 17, 61, 122]:
        assert bfprt_select(sample, rank) == sorted_sample[rank]

    # 6. FFT Polynomial Multiplication
    p1 = [1, 2, 3, 4]  # 1 + 2x + 3x^2 + 4x^3
    p2 = [5, 6, 7]     # 5 + 6x + 7x^2
    expected_poly = [5, 16, 34, 52, 45, 28]
    assert multiply_polynomials_fft(p1, p2) == expected_poly
    # Check recursive FFT matches iterative FFT
    c_in = [1, 2, 3, 4, 5, 6, 7, 8]
    r_out = fft_recursive(c_in)
    i_out = fft_iterative(c_in)
    for x, y in zip(r_out, i_out):
        assert abs(x - y) < 1e-9

    # 7. Prune-and-Search Utilities
    arr_peak = [1, 3, 7, 9, 4, 2, -1]
    assert find_peak_1d(arr_peak) == 3
    grid = [
        [10, 8, 10, 10],
        [14, 13, 12, 11],
        [15, 9, 11, 21],
        [16, 17, 19, 20],
    ]
    pr, pc = find_peak_2d(grid)
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = pr + dr, pc + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
            assert grid[pr][pc] >= grid[nr][nc]

    assert find_first_zero([1, 1, 0, 0, 0]) == 2
    assert find_first_zero([0, 0, 0]) == 0
    assert find_first_zero([1, 1, 1]) == -1
    assert integer_sqrt(10) == 3 and integer_sqrt(25) == 5 and integer_sqrt(0) == 0

    print("All Divide and Conquer self-tests passed successfully!")


if __name__ == "__main__":
    _run_self_tests()
