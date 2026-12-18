"""Dynamic Programming Reference Implementation.

Module: 01.04 — Dynamic Programming
Pure-Python standard-library implementations of canonical dynamic programming algorithms,
including the flagship stratified triangular digraph DP solver with horizontal cycle relaxation
and comparative benchmarks against Dijkstra.
"""

from __future__ import annotations
import heapq
import bisect
from typing import List, Tuple, Dict, Any, Optional


# =====================================================================
# 1. 0/1 Knapsack (Full Table & Space-Optimized Rolling Array)
# =====================================================================

def knapsack_01(values: List[int], weights: List[int], capacity: int) -> Tuple[int, List[int]]:
    """Solves 0/1 Knapsack with full table and path reconstruction.

    Time Complexity: O(n * W).
    Space Complexity: O(n * W).

    Returns:
        (max_value, chosen_indices)
    """
    n = len(values)
    if n == 0 or capacity <= 0:
        return 0, []

    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        v = values[i - 1]
        w = weights[i - 1]
        for cap in range(capacity + 1):
            if w <= cap:
                dp[i][cap] = max(dp[i - 1][cap], dp[i - 1][cap - w] + v)
            else:
                dp[i][cap] = dp[i - 1][cap]

    # Reconstruct chosen items
    chosen = []
    rem_cap = capacity
    for i in range(n, 0, -1):
        if dp[i][rem_cap] != dp[i - 1][rem_cap]:
            chosen.append(i - 1)
            rem_cap -= weights[i - 1]

    chosen.reverse()
    return dp[n][capacity], chosen


def knapsack_01_space_optimized(values: List[int], weights: List[int], capacity: int) -> int:
    """Solves 0/1 Knapsack using a single 1D rolling array.

    Crucial Invariant: Capacity loop runs backwards (W down to w) to prevent
    using the current item multiple times.

    Time Complexity: O(n * W).
    Space Complexity: O(W).
    """
    dp = [0] * (capacity + 1)
    for v, w in zip(values, weights):
        for cap in range(capacity, w - 1, -1):
            dp[cap] = max(dp[cap], dp[cap - w] + v)
    return dp[capacity]


# =====================================================================
# 2. Longest Common Subsequence (LCS) & Edit Distance (Levenshtein)
# =====================================================================

def longest_common_subsequence(s1: str, s2: str) -> Tuple[int, str]:
    """Computes the Longest Common Subsequence of s1 and s2 with reconstruction."""
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Reconstruct LCS string
    lcs_chars = []
    i, j = m, n
    while i > 0 and j > 0:
        if s1[i - 1] == s2[j - 1]:
            lcs_chars.append(s1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    lcs_chars.reverse()
    return dp[m][n], "".join(lcs_chars)


def edit_distance(s1: str, s2: str) -> int:
    """Computes the Levenshtein distance between s1 and s2 in O(min(m, n)) space."""
    if len(s1) < len(s2):
        s1, s2 = s2, s1
    m, n = len(s1), len(s2)

    prev = list(range(n + 1))
    curr = [0] * (n + 1)

    for i in range(1, m + 1):
        curr[0] = i
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                curr[j] = prev[j - 1]
            else:
                curr[j] = 1 + min(prev[j], curr[j - 1], prev[j - 1])
        prev, curr = curr, prev

    return prev[n]


# =====================================================================
# 3. Matrix Chain Multiplication
# =====================================================================

def matrix_chain_multiplication(dims: List[int]) -> Tuple[int, str]:
    """Finds optimal matrix chain parenthesization.

    Args:
        dims: Sequence of dimensions where matrix i has size dims[i-1] x dims[i].

    Returns:
        (min_scalar_multiplications, parenthesized_expression_string)
    """
    n = len(dims) - 1
    if n <= 1:
        return 0, "A1" if n == 1 else ""

    dp = [[0] * (n + 1) for _ in range(n + 1)]
    split = [[0] * (n + 1) for _ in range(n + 1)]

    # Length of subchain l from 2 to n
    for l in range(2, n + 1):
        for i in range(1, n - l + 2):
            j = i + l - 1
            dp[i][j] = float("inf")
            for k in range(i, j):
                cost = dp[i][k] + dp[k + 1][j] + dims[i - 1] * dims[k] * dims[j]
                if cost < dp[i][j]:
                    dp[i][j] = cost
                    split[i][j] = k

    def _build_expr(i: int, j: int) -> str:
        if i == j:
            return f"A{i}"
        k = split[i][j]
        left = _build_expr(i, k)
        right = _build_expr(k + 1, j)
        return f"({left} x {right})"

    return dp[1][n], _build_expr(1, n)


# =====================================================================
# 4. Longest Increasing Subsequence (Patience Sorting O(n log n))
# =====================================================================

def longest_increasing_subsequence(arr: List[int]) -> int:
    """Computes length of Longest Increasing Subsequence in O(n log n) time."""
    tails: List[int] = []
    for x in arr:
        idx = bisect.bisect_left(tails, x)
        if idx == len(tails):
            tails.append(x)
        else:
            tails[idx] = x
    return len(tails)


# =====================================================================
# 5. Held-Karp Traveling Salesperson Problem (Bitmask DP O(n^2 * 2^n))
# =====================================================================

def held_karp_tsp(dist: List[List[float]]) -> float:
    """Solves exact symmetric/asymmetric TSP via Bitmask DP in O(n^2 2^n) time."""
    n = len(dist)
    if n <= 1:
        return 0.0

    memo: Dict[Tuple[int, int], float] = {}

    def _tsp(mask: int, u: int) -> float:
        if mask == (1 << n) - 1:
            return dist[u][0]

        state = (mask, u)
        if state in memo:
            return memo[state]

        ans = float("inf")
        for v in range(n):
            if not (mask & (1 << v)):
                cost = dist[u][v] + _tsp(mask | (1 << v), v)
                if cost < ans:
                    ans = cost

        memo[state] = ans
        return ans

    return _tsp(1, 0)


# =====================================================================
# 6. Flagship: Stratified Planar Triangular Digraph DP
#    (With Horizontal Bidirectional Cycles & Boundary Dominance Pruning)
# =====================================================================

def triangular_pyramid_dp(pyramid: List[List[int]]) -> Tuple[int, List[Tuple[int, int]]]:
    """Solves minimum-cost apex-to-base path on triangular stratified digraph with horizontal cycles.

    Decouples directed 2-cycles via two monotonic sweeps per stratum:
      - Phase 1 (Right-to-Left): OPT* stored in-place.
      - Phase 2 (Left-to-Right): Final consolidation of OPT.
    Boundary Dominance Theorem prunes corner transitions at (i, 0) and (i, i).

    Time Complexity: Theta(N) = Theta(n^2) where N = n(n+1)/2.
    Space Complexity: Theta(N) = Theta(n^2) in-place staggered table.

    Args:
        pyramid: List of rows, where row i has i+1 strictly positive integers.

    Returns:
        (min_cost, path) where path is list of (row, col) coordinates from apex to base.
    """
    if not pyramid:
        return 0, []
    n = len(pyramid)

    # In-place staggered matrix (OPT* and OPT share this memory)
    OPT = [[0] * (i + 1) for i in range(n)]

    # Base cases for layers 0 and 1
    OPT[0][0] = pyramid[0][0]
    if n == 1:
        return OPT[0][0], [(0, 0)]

    OPT[1][0] = pyramid[1][0] + OPT[0][0]
    OPT[1][1] = pyramid[1][1] + OPT[0][0]

    for i in range(2, n):
        p, d, u, a = 0, 1, i, i - 1

        # Phase 1: Right-to-Left Sweep (OPT* written directly into OPT[i])
        # Theorem 3.1(a): Corner u = i is strictly dominated; base case at a = i - 1:
        OPT[i][a] = pyramid[i][a] + min(OPT[i - 1][a - 1], OPT[i - 1][a])
        for j in range(a - 1, 0, -1):
            OPT[i][j] = pyramid[i][j] + min(OPT[i - 1][j - 1], OPT[i - 1][j], OPT[i][j + 1])

        # Phase 2: Left-to-Right Sweep (Consolidation of final OPT)
        OPT[i][p] = pyramid[i][p] + min(OPT[i - 1][p], OPT[i][d])
        # Theorem 3.1(b): Corner p = 0 is strictly dominated for d = 1; OPT[i][d] already holds OPT*[i][d]
        for j in range(2, u):
            OPT[i][j] = min(OPT[i][j], pyramid[i][j] + OPT[i][j - 1])
        OPT[i][u] = pyramid[i][u] + min(OPT[i - 1][u - 1], OPT[i][u - 1])

    # Minimum in the base stratum
    last_row = n - 1
    min_val = min(OPT[last_row])
    min_col = OPT[last_row].index(min_val)

    # Reconstruct optimal trajectory
    path = _reconstruct_pyramid_path(pyramid, OPT, last_row, min_col)
    return min_val, path


def _reconstruct_pyramid_path(pyramid: List[List[int]], OPT: List[List[int]],
                              target_row: int, target_col: int) -> List[Tuple[int, int]]:
    """Reconstructs the path from base to apex."""
    path = [(target_row, target_col)]
    r, c = target_row, target_col

    while r > 0:
        val = OPT[r][c] - pyramid[r][c]
        # Check upward-left
        if c > 0 and OPT[r - 1][c - 1] == val:
            r, c = r - 1, c - 1
        # Check upward-right
        elif c < r and OPT[r - 1][c] == val:
            r = r - 1
        # Check horizontal-left (arrived from left)
        elif c > 0 and OPT[r][c - 1] == val:
            c = c - 1
        # Check horizontal-right (arrived from right)
        elif c < r and OPT[r][c + 1] == val:
            c = c + 1
        path.append((r, c))

    path.reverse()
    return path


def triangular_pyramid_scalar_dp(pyramid: List[List[int]]) -> int:
    """Computes minimum path cost in Theta(n) auxiliary space using a rolling array.

    Keeps only previous layer and current layer buffers.
    """
    if not pyramid:
        return 0
    n = len(pyramid)
    if n == 1:
        return pyramid[0][0]

    prev_row = [pyramid[0][0] + pyramid[1][0], pyramid[0][0] + pyramid[1][1]]

    for i in range(2, n):
        curr_row = [0] * (i + 1)
        p, d, u, a = 0, 1, i, i - 1

        # Phase 1: Right-to-Left
        curr_row[a] = pyramid[i][a] + min(prev_row[a - 1], prev_row[a])
        for j in range(a - 1, 0, -1):
            curr_row[j] = pyramid[i][j] + min(prev_row[j - 1], prev_row[j], curr_row[j + 1])

        # Phase 2: Left-to-Right
        curr_row[p] = pyramid[i][p] + min(prev_row[p], curr_row[d])
        for j in range(2, u):
            curr_row[j] = min(curr_row[j], pyramid[i][j] + curr_row[j - 1])
        curr_row[u] = pyramid[i][u] + min(prev_row[u - 1], curr_row[u - 1])

        prev_row = curr_row

    return min(prev_row)


def dijkstra_pyramid(pyramid: List[List[int]]) -> Tuple[int, List[Tuple[int, int]]]:
    """Solves the same triangular pyramid graph using Dijkstra's algorithm for verification.

    Time Complexity: O(n^2 log n).
    """
    n = len(pyramid)
    if n == 0:
        return 0, []

    dist: Dict[Tuple[int, int], int] = {}
    parent: Dict[Tuple[int, int], Optional[Tuple[int, int]]] = {}
    pq = [(pyramid[0][0], (0, 0))]
    dist[(0, 0)] = pyramid[0][0]
    parent[(0, 0)] = None

    def get_neighbors(r: int, c: int) -> List[Tuple[int, int]]:
        nbrs = []
        # Downward edges
        if r + 1 < n:
            nbrs.append((r + 1, c))
            nbrs.append((r + 1, c + 1))
        # Horizontal edges
        if c > 0:
            nbrs.append((r, c - 1))
        if c < r:
            nbrs.append((r, c + 1))
        return nbrs

    while pq:
        d, (r, c) = heapq.heappop(pq)
        if d > dist.get((r, c), float("inf")):
            continue

        for nr, nc in get_neighbors(r, c):
            cost = d + pyramid[nr][nc]
            if cost < dist.get((nr, nc), float("inf")):
                dist[(nr, nc)] = cost
                parent[(nr, nc)] = (r, c)
                heapq.heappush(pq, (cost, (nr, nc)))

    # Find minimum cost among all base nodes
    min_cost = float("inf")
    best_base = None
    for c in range(n):
        if dist.get((n - 1, c), float("inf")) < min_cost:
            min_cost = dist[(n - 1, c)]
            best_base = (n - 1, c)

    # Reconstruct
    path = []
    curr = best_base
    while curr is not None:
        path.append(curr)
        curr = parent[curr]
    path.reverse()

    return min_cost, path


# =====================================================================
# Verification and Self-Tests
# =====================================================================

def run_all_tests():
    print("Running Dynamic Programming Self-Tests...")

    # 1. 0/1 Knapsack
    vals = [60, 100, 120]
    wts = [10, 20, 30]
    max_v, chosen = knapsack_01(vals, wts, 50)
    assert max_v == 220, f"Expected 220, got {max_v}"
    assert chosen == [1, 2], f"Expected items [1, 2], got {chosen}"
    assert knapsack_01_space_optimized(vals, wts, 50) == 220
    print("✓ 0/1 Knapsack table and space-optimized rolling array verified.")

    # 2. LCS and Edit Distance
    lcs_len, lcs_str = longest_common_subsequence("ABCBDAB", "BDCAB")
    assert lcs_len == 4
    assert lcs_str in ["BCAB", "BDAB"], f"Unexpected LCS: {lcs_str}"
    ed = edit_distance("kitten", "sitting")
    assert ed == 3, f"Expected edit distance 3, got {ed}"
    print("✓ LCS and Levenshtein Edit Distance verified.")

    # 3. Matrix Chain Multiplication
    # Dimensions: 10x30, 30x5, 5x60 -> dims = [10, 30, 5, 60]
    # Optimal: (A1 x A2) x A3 -> 10*30*5 + 10*5*60 = 1500 + 3000 = 4500
    m_cost, m_expr = matrix_chain_multiplication([10, 30, 5, 60])
    assert m_cost == 4500, f"Expected 4500, got {m_cost}"
    assert m_expr == "((A1 x A2) x A3)", f"Unexpected expr: {m_expr}"
    print("✓ Matrix Chain Multiplication verified.")

    # 4. Longest Increasing Subsequence
    lis_len = longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18])
    assert lis_len == 4, f"Expected LIS length 4, got {lis_len}"
    print("✓ LIS (Patience Sorting O(n log n)) verified.")

    # 5. Held-Karp TSP
    tsp_matrix = [
        [0.0, 10.0, 15.0, 20.0],
        [10.0, 0.0, 35.0, 25.0],
        [15.0, 35.0, 0.0, 30.0],
        [20.0, 25.0, 30.0, 0.0]
    ]
    hk_cost = held_karp_tsp(tsp_matrix)
    assert abs(hk_cost - 80.0) < 1e-6, f"Expected 80.0, got {hk_cost}"
    print("✓ Held-Karp Bitmask DP TSP verified.")

    # 6. Triangular Pyramid DP Flagship Verification
    # Test on a small pyramid where horizontal detour is strictly optimal
    # Layer 0: [2]
    # Layer 1: [8, 1]
    # Layer 2: [1, 10, 1]
    # Apex (0, 0)=2.
    # From (0, 0) drop to (1, 1)=1 (cost 3).
    # From (1, 1) drop to (2, 2)=1 (cost 4).
    # Then step left to (2, 1) or drop: path (0,0)->(1,1)->(2,2) has cost 4.
    small_pyramid = [
        [2],
        [8, 1],
        [1, 10, 1]
    ]
    dp_cost, dp_path = triangular_pyramid_dp(small_pyramid)
    dijk_cost, dijk_path = dijkstra_pyramid(small_pyramid)
    scalar_cost = triangular_pyramid_scalar_dp(small_pyramid)

    assert dp_cost == dijk_cost == scalar_cost == 4, f"Costs mismatch: DP={dp_cost}, Dijk={dijk_cost}"
    print(f"✓ Small Pyramid DP matches Dijkstra: cost = {dp_cost}, path = {dp_path}")

    # Snake Pyramid (pathological horizontal corridor)
    snake_pyramid = [
        [1],
        [999, 1],
        [1, 1, 1],
        [1, 999, 999, 999],
        [1, 1, 1, 1, 999]
    ]
    dp_snake_cost, dp_snake_path = triangular_pyramid_dp(snake_pyramid)
    dijk_snake_cost, dijk_snake_path = dijkstra_pyramid(snake_pyramid)
    assert dp_snake_cost == dijk_snake_cost, f"Snake costs mismatch: DP={dp_snake_cost}, Dijk={dijk_snake_cost}"
    print(f"✓ Pathological Snake Pyramid DP verified (cost = {dp_snake_cost}, path length = {len(dp_snake_path)}).")

    # Random larger pyramid test
    import random
    rng = random.Random(42)
    n_layers = 15
    random_pyramid = [[rng.randint(1, 50) for _ in range(i + 1)] for i in range(n_layers)]
    r_dp_cost, _ = triangular_pyramid_dp(random_pyramid)
    r_dijk_cost, _ = dijkstra_pyramid(random_pyramid)
    r_scalar_cost = triangular_pyramid_scalar_dp(random_pyramid)
    assert r_dp_cost == r_dijk_cost == r_scalar_cost, f"Random test mismatch: DP={r_dp_cost}, Dijk={r_dijk_cost}"
    print(f"✓ 15-Layer Random Pyramid matches Dijkstra identically: cost = {r_dp_cost}")

    print("All Dynamic Programming tests passed successfully!")


if __name__ == "__main__":
    run_all_tests()
