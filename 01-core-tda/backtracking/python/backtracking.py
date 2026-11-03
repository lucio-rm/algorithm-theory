"""Backtracking and State-Space Search Reference Implementations.

Module: 01.03 — Backtracking
Pure-Python standard-library implementations of canonical backtracking,
Branch-and-Bound, and CSP algorithms with type annotations, docstrings, and self-tests.
"""

from __future__ import annotations
from typing import List, Tuple, Dict, Set, Optional, Any
import copy


# =====================================================================
# 1. N-Queens with Bitmask Representation
# =====================================================================

def n_queens_solve(n: int) -> List[List[str]]:
    """Finds all non-attacking placements of N queens on an N x N chessboard.

    Uses bitmask tracking for columns, left diagonals, and right diagonals.
    Each state transition takes O(1) bitwise operations.

    Args:
        n: Board size (N x N).

    Returns:
        List of board configurations formatted as strings with 'Q' and '.'.
    """
    if n <= 0:
        return []

    solutions: List[List[int]] = []
    all_ones = (1 << n) - 1

    def _backtrack(row: int, cols: int, diag1: int, diag2: int, current_queens: List[int]):
        if row == n:
            solutions.append(list(current_queens))
            return

        # Available positions in this row: bits that are 0 in cols, diag1, diag2
        available = (~(cols | diag1 | diag2)) & all_ones

        while available:
            # Extract lowest set bit (rightmost available column)
            bit = available & (-available)
            available &= available - 1
            col_idx = (bit.bit_length() - 1)

            current_queens.append(col_idx)
            # Recurse: diag1 shifts left, diag2 shifts right
            _backtrack(row + 1,
                       cols | bit,
                       (diag1 | bit) << 1,
                       (diag2 | bit) >> 1,
                       current_queens)
            current_queens.pop()

    _backtrack(0, 0, 0, 0, [])

    # Format solutions into board strings
    formatted = []
    for sol in solutions:
        board = []
        for col in sol:
            row_str = "." * col + "Q" + "." * (n - col - 1)
            board.append(row_str)
        formatted.append(board)
    return formatted


def n_queens_count(n: int) -> int:
    """Counts the total number of distinct solutions to the N-Queens problem."""
    all_ones = (1 << n) - 1
    count = 0

    def _count(cols: int, diag1: int, diag2: int):
        nonlocal count
        if cols == all_ones:
            count += 1
            return
        available = (~(cols | diag1 | diag2)) & all_ones
        while available:
            bit = available & (-available)
            available &= available - 1
            _count(cols | bit, (diag1 | bit) << 1, (diag2 | bit) >> 1)

    _count(0, 0, 0)
    return count


# =====================================================================
# 2. Subset Sum with Dual Pruning (Overcapacity + Suffix Sum)
# =====================================================================

def subset_sum(numbers: List[int], target: int) -> Optional[List[int]]:
    """Finds a subset of positive integers that sums exactly to target.

    Pruning Predicates:
      1. Overcapacity: if current_sum + numbers[i] > target, prune branch.
      2. Insufficiency: if current_sum + suffix_sum[i] < target, prune subtree.

    Args:
        numbers: List of positive integers.
        target: Target sum.

    Returns:
        A list of elements summing to target, or None if no such subset exists.
    """
    if target == 0:
        return []
    if not numbers or target < 0:
        return None

    # Sort descending for aggressive early pruning
    sorted_nums = sorted(numbers, reverse=True)
    n = len(sorted_nums)

    # Precompute suffix sums
    suffix = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suffix[i] = suffix[i + 1] + sorted_nums[i]

    chosen: List[int] = []

    def _search(idx: int, current_sum: int) -> bool:
        if current_sum == target:
            return True
        if idx == n:
            return False

        # Prune if remaining numbers cannot reach target
        if current_sum + suffix[idx] < target:
            return False

        num = sorted_nums[idx]

        # Branch 1: Include sorted_nums[idx] if it doesn't exceed target
        if current_sum + num <= target:
            chosen.append(num)
            if _search(idx + 1, current_sum + num):
                return True
            chosen.pop()

        # Branch 2: Exclude sorted_nums[idx]
        if _search(idx + 1, current_sum):
            return True

        return False

    if _search(0, 0):
        return chosen
    return None


# =====================================================================
# 3. 0/1 Knapsack via Branch-and-Bound (Continuous LP Relaxation)
# =====================================================================

def knapsack_branch_and_bound(values: List[float], weights: List[float], capacity: float) -> Tuple[float, List[int]]:
    """Solves the 0/1 Knapsack problem using Branch-and-Bound with continuous relaxation bounds.

    Upper bound at any node: current value + greedy fractional knapsack on remaining items.
    Pruning: If upper_bound <= best_value, prune node.

    Args:
        values: Positive values of items.
        weights: Positive weights of items.
        capacity: Maximum knapsack capacity.

    Returns:
        (optimal_value, selected_item_indices_in_original_order)
    """
    n = len(values)
    if n == 0 or capacity <= 0:
        return 0.0, []

    # Pack items with original indices and sort by density descending
    items = sorted(
        [(values[i], weights[i], i) for i in range(n)],
        key=lambda x: x[0] / x[1],
        reverse=True
    )

    best_val = 0.0
    best_taken: List[int] = []
    current_taken: List[int] = []

    def _fractional_bound(idx: int, rem_cap: float, curr_val: float) -> float:
        bound = curr_val
        cap = rem_cap
        for i in range(idx, n):
            v, w, _ = items[i]
            if w <= cap:
                cap -= w
                bound += v
            else:
                bound += v * (cap / w)
                break
        return bound

    def _explore(idx: int, rem_cap: float, curr_val: float):
        nonlocal best_val, best_taken

        if idx == n:
            if curr_val > best_val:
                best_val = curr_val
                best_taken = list(current_taken)
            return

        # Check optimistic upper bound
        if _fractional_bound(idx, rem_cap, curr_val) <= best_val:
            return  # PRUNE

        v, w, orig_idx = items[idx]

        # Branch 1: Include item (if it fits)
        if w <= rem_cap:
            current_taken.append(orig_idx)
            _explore(idx + 1, rem_cap - w, curr_val + v)
            current_taken.pop()

        # Branch 2: Exclude item
        _explore(idx + 1, rem_cap, curr_val)

    _explore(0, capacity, 0.0)
    best_taken.sort()
    return best_val, best_taken


# =====================================================================
# 4. Sudoku Solver with Minimum Remaining Values (MRV)
# =====================================================================

def solve_sudoku(grid: List[List[int]]) -> Optional[List[List[int]]]:
    """Solves a 9x9 Sudoku puzzle using backtracking with the MRV heuristic.

    Args:
        grid: 9x9 matrix where empty cells are represented by 0.

    Returns:
        A solved 9x9 matrix, or None if unsolvable.
    """
    board = [row[:] for row in grid]

    # Pre-populate bitmasks for rows, cols, and 3x3 boxes
    row_used = [0] * 9
    col_used = [0] * 9
    box_used = [0] * 9

    empty_cells = []
    for r in range(9):
        for c in range(9):
            val = board[r][c]
            if val != 0:
                bit = 1 << val
                row_used[r] |= bit
                col_used[c] |= bit
                box_used[(r // 3) * 3 + (c // 3)] |= bit
            else:
                empty_cells.append((r, c))

    def _get_legal_mask(r: int, c: int) -> int:
        b = (r // 3) * 3 + (c // 3)
        used = row_used[r] | col_used[c] | box_used[b]
        # Valid numbers are 1 to 9 (bits 1 to 9)
        return (~used) & 0x3FE

    def _solve() -> bool:
        # Find empty cell with Minimum Remaining Values (MRV)
        min_options = 10
        best_cell = None
        best_mask = 0

        for r, c in empty_cells:
            if board[r][c] == 0:
                mask = _get_legal_mask(r, c)
                options_count = bin(mask).count("1")
                if options_count == 0:
                    return False  # Dead end! Fail early!
                if options_count < min_options:
                    min_options = options_count
                    best_cell = (r, c)
                    best_mask = mask
                    if options_count == 1:
                        break  # Can't beat 1 option

        if best_cell is None:
            return True  # All cells filled!

        r, c = best_cell
        b = (r // 3) * 3 + (c // 3)
        mask = best_mask

        while mask:
            bit = mask & (-mask)
            mask &= mask - 1
            digit = bit.bit_length() - 1

            # Choose
            board[r][c] = digit
            row_used[r] |= bit
            col_used[c] |= bit
            box_used[b] |= bit

            # Explore
            if _solve():
                return True

            # Unchoose
            board[r][c] = 0
            row_used[r] &= ~bit
            col_used[c] &= ~bit
            box_used[b] &= ~bit

        return False

    if _solve():
        return board
    return None


# =====================================================================
# 5. Graph k-Coloring with Adjacency Pruning
# =====================================================================

def graph_k_coloring(n: int, edges: List[Tuple[int, int]], k: int) -> Optional[List[int]]:
    """Determines if graph G can be colored with at most k colors such that no adjacent vertices share a color.

    Args:
        n: Number of vertices (0 to n-1).
        edges: List of undirected edges (u, v).
        k: Maximum number of colors (colors indexed 1 to k).

    Returns:
        Color assignment list of length n, or None if not k-colorable.
    """
    adj: Dict[int, List[int]] = {i: [] for i in range(n)}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    colors = [0] * n

    def _is_safe(u: int, c: int) -> bool:
        return all(colors[v] != c for v in adj[u])

    def _color(u: int) -> bool:
        if u == n:
            return True

        for c in range(1, k + 1):
            if _is_safe(u, c):
                colors[u] = c
                if _color(u + 1):
                    return True
                colors[u] = 0

        return False

    if _color(0):
        return colors
    return None


# =====================================================================
# 6. Hamiltonian Cycle Finder
# =====================================================================

def find_hamiltonian_cycle(n: int, edges: List[Tuple[int, int]]) -> Optional[List[int]]:
    """Finds a Hamiltonian cycle visiting every vertex exactly once and returning to the start.

    Args:
        n: Number of vertices (0 to n-1).
        edges: List of undirected edges.

    Returns:
        List of vertex sequence [v0, v1, ..., vn-1, v0], or None if no cycle exists.
    """
    if n <= 2:
        return None

    adj: Dict[int, Set[int]] = {i: set() for i in range(n)}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)

    path = [0]
    visited = [False] * n
    visited[0] = True

    def _backtrack(u: int) -> bool:
        if len(path) == n:
            # Check if there is an edge closing the cycle back to 0
            return 0 in adj[u]

        for v in adj[u]:
            if not visited[v]:
                visited[v] = True
                path.append(v)
                if _backtrack(v):
                    return True
                path.pop()
                visited[v] = False

        return False

    if _backtrack(0):
        return path + [0]
    return None


# =====================================================================
# 7. Exact Traveling Salesperson Problem (TSP) Branch-and-Bound
# =====================================================================

def tsp_branch_and_bound(dist_matrix: List[List[float]]) -> Tuple[float, List[int]]:
    """Finds the optimal TSP tour using Branch-and-Bound with minimum-outgoing-edge lower bounds.

    Args:
        dist_matrix: n x n symmetric or asymmetric distance matrix.

    Returns:
        (min_cost, tour) where tour is a list of vertices starting and ending at 0.
    """
    n = len(dist_matrix)
    if n <= 1:
        return 0.0, [0]

    # Precalculate minimum outgoing edge from each vertex
    min_out = [min(dist_matrix[i][j] for j in range(n) if i != j) for i in range(n)]

    best_cost = float("inf")
    best_tour: List[int] = []

    visited = [False] * n
    visited[0] = True
    current_tour = [0]

    def _lower_bound(curr_cost: float) -> float:
        bound = curr_cost
        for i in range(n):
            if not visited[i]:
                bound += min_out[i]
        # Include return from last vertex
        bound += min_out[current_tour[-1]]
        return bound

    def _tsp(curr_node: int, curr_cost: float):
        nonlocal best_cost, best_tour

        if len(current_tour) == n:
            total_cost = curr_cost + dist_matrix[curr_node][0]
            if total_cost < best_cost:
                best_cost = total_cost
                best_tour = current_tour + [0]
            return

        # Prune if optimistic bound exceeds incumbent
        if _lower_bound(curr_cost) >= best_cost:
            return

        # Search unvisited neighbors sorted by edge weight (heuristic ordering)
        unvisited = [(dist_matrix[curr_node][v], v) for v in range(n) if not visited[v]]
        unvisited.sort()

        for weight, next_node in unvisited:
            if curr_cost + weight < best_cost:
                visited[next_node] = True
                current_tour.append(next_node)
                _tsp(next_node, curr_cost + weight)
                current_tour.pop()
                visited[next_node] = False

    _tsp(0, 0.0)
    return best_cost, best_tour


# =====================================================================
# Verification and Self-Tests
# =====================================================================

def run_all_tests():
    print("Running Backtracking Self-Tests...")

    # 1. N-Queens
    assert n_queens_count(4) == 2, f"4-Queens has 2 solutions, got {n_queens_count(4)}"
    assert n_queens_count(8) == 92, f"8-Queens has 92 solutions, got {n_queens_count(8)}"
    sols_4 = n_queens_solve(4)
    assert len(sols_4) == 2
    print("✓ N-Queens bitmask solver and count verified (4-Queens: 2, 8-Queens: 92).")

    # 2. Subset Sum
    nums = [15, 22, 14, 26, 32, 9, 16, 8]
    sub = subset_sum(nums, 53)
    assert sub is not None, "Subset sum should find a solution"
    assert sum(sub) == 53, f"Expected sum 53, got {sum(sub)}"
    assert subset_sum([10, 20, 30], 15) is None
    print("✓ Subset Sum dual-pruned search verified.")

    # 3. 0/1 Knapsack B&B
    values = [60.0, 100.0, 120.0]
    weights = [10.0, 20.0, 30.0]
    cap = 50.0
    # Optimal for 0/1 is items with wt 20 and 30 -> val 220
    opt_val, opt_items = knapsack_branch_and_bound(values, weights, cap)
    assert abs(opt_val - 220.0) < 1e-6, f"Expected 220.0, got {opt_val}"
    assert opt_items == [1, 2], f"Expected items [1, 2], got {opt_items}"
    print("✓ 0/1 Knapsack Branch-and-Bound verified.")

    # 4. Sudoku Solver
    puzzle = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9],
    ]
    solved = solve_sudoku(puzzle)
    assert solved is not None, "Sudoku should be solvable"
    assert solved[0][0] == 5 and solved[0][2] == 4 and solved[0][8] == 2
    # Verify each row contains digits 1-9
    for r in range(9):
        assert sorted(solved[r]) == list(range(1, 10))
    print("✓ Sudoku MRV solver verified.")

    # 5. Graph Coloring
    # Petersen graph has chromatic number 3
    # Simpler graph: Triangle K3 is 3-colorable, not 2-colorable
    k3_edges = [(0, 1), (1, 2), (2, 0)]
    assert graph_k_coloring(3, k3_edges, 2) is None
    col3 = graph_k_coloring(3, k3_edges, 3)
    assert col3 is not None and len(set(col3)) == 3
    print("✓ Graph k-Coloring verified.")

    # 6. Hamiltonian Cycle
    cube_edges = [
        (0, 1), (1, 2), (2, 3), (3, 0),  # Top face
        (4, 5), (5, 6), (6, 7), (7, 4),  # Bottom face
        (0, 4), (1, 5), (2, 6), (3, 7)   # Vertical edges
    ]
    h_cycle = find_hamiltonian_cycle(8, cube_edges)
    assert h_cycle is not None and len(h_cycle) == 9 and h_cycle[0] == h_cycle[-1]
    print("✓ Hamiltonian Cycle finder verified.")

    # 7. TSP Branch-and-Bound
    tsp_dist = [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0]
    ]
    tsp_cost, tsp_tour = tsp_branch_and_bound(tsp_dist)
    # Optimal tour: 0 -> 1 -> 3 -> 2 -> 0: 10 + 25 + 30 + 15 = 80
    assert tsp_cost == 80.0, f"Expected TSP cost 80.0, got {tsp_cost}"
    print("✓ TSP Branch-and-Bound verified.")

    print("All Backtracking tests passed successfully!")


if __name__ == "__main__":
    run_all_tests()
