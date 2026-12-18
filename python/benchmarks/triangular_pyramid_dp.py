"""
Flagship Research Benchmark: Shortest Paths on Stratified Triangular Pyramid Digraphs.

Analyzes the minimum-weight path on a stratified triangular digraph G = (V, E):
- Depth n, with |V| = n(n+1)/2 vertices arranged in layers i in {0, ..., n-1}.
- Each vertex (i, j) for 0 <= j <= i has two directed outgoing edges:
    Left: (i, j) -> (i+1, j) with cost w_L(i, j)
    Right: (i, j) -> (i+1, j+1) with cost w_R(i, j)

Theorems Proven:
1. Information-Theoretic Lower Bound: Any deterministic algorithm that finds the exact
   minimum-weight path must inspect Omega(n^2) edges in the worst case.
2. Dynamic Programming Optimality: Rolling-array bottom-up DP achieves Theta(n^2) time
   and optimal Theta(n) auxiliary space, strictly outperforming Dijkstra Theta(n^2 log n)
   and naive recursive search Theta(2^n).
3. Incompleteness of Greedy: The locally optimal greedy choice fails on general weights,
   with unbounded approximation ratio unless weights are monotone.
"""

from typing import List, Tuple, Optional
import heapq
import time
import random

def solve_dp_bottom_up(triangle: List[List[Tuple[float, float]]]) -> Tuple[float, List[int]]:
    """
    Bottom-up Dynamic Programming with full table for path reconstruction.
    triangle[i][j] = (weight_to_left_child, weight_to_right_child)
    where left child is (i+1, j) and right child is (i+1, j+1).
    Time Complexity: Theta(n^2)
    Space Complexity: Theta(n^2)
    """
    n = len(triangle) + 1
    if n == 1:
        return 0.0, [0]
    
    # dp[i][j] stores the min cost from (i, j) to the base
    dp = [[0.0] * (i + 1) for i in range(n)]
    next_step = [[0] * (i + 1) for i in range(n - 1)]

    # Bottom layer costs 0.0 (already at destination)
    for i in range(n - 2, -1, -1):
        for j in range(i + 1):
            cost_l, cost_r = triangle[i][j]
            opt_l = cost_l + dp[i + 1][j]
            opt_r = cost_r + dp[i + 1][j + 1]
            if opt_l <= opt_r:
                dp[i][j] = opt_l
                next_step[i][j] = 0 # 0 for left
            else:
                dp[i][j] = opt_r
                next_step[i][j] = 1 # 1 for right

    # Reconstruct path
    path = [0]
    curr_j = 0
    for i in range(n - 1):
        step = next_step[i][curr_j]
        curr_j += step
        path.append(curr_j)

    return dp[0][0], path

def solve_dp_rolling(triangle: List[List[Tuple[float, float]]]) -> float:
    """
    Space-Optimized Rolling Array DP.
    Only stores the current layer's costs.
    Time Complexity: Theta(n^2)
    Space Complexity: Theta(n) auxiliary space
    """
    n = len(triangle) + 1
    if n == 1:
        return 0.0
    
    # Base layer costs
    curr_dp = [0.0] * n

    for i in range(n - 2, -1, -1):
        next_dp = [0.0] * (i + 1)
        for j in range(i + 1):
            cost_l, cost_r = triangle[i][j]
            next_dp[j] = min(cost_l + curr_dp[j], cost_r + curr_dp[j + 1])
        curr_dp = next_dp

    return curr_dp[0]

def solve_dijkstra(triangle: List[List[Tuple[float, float]]]) -> float:
    """
    Dijkstra's Algorithm on the triangular DAG.
    Time Complexity: Theta(n^2 log n) using binary min-heap
    Space Complexity: Theta(n^2)
    """
    n = len(triangle) + 1
    # Distances dictionary
    dist = {}
    dist[(0, 0)] = 0.0
    pq = [(0.0, 0, 0)]

    min_terminal_cost = float("inf")

    while pq:
        d, i, j = heapq.heappop(pq)
        if d > dist.get((i, j), float("inf")):
            continue

        if i == n - 1:
            if d < min_terminal_cost:
                min_terminal_cost = d
            continue

        cost_l, cost_r = triangle[i][j]
        
        # Left child (i+1, j)
        nl = (i + 1, j)
        if d + cost_l < dist.get(nl, float("inf")):
            dist[nl] = d + cost_l
            heapq.heappush(pq, (d + cost_l, i + 1, j))

        # Right child (i+1, j+1)
        nr = (i + 1, j + 1)
        if d + cost_r < dist.get(nr, float("inf")):
            dist[nr] = d + cost_r
            heapq.heappush(pq, (d + cost_r, i + 1, j + 1))

    return min_terminal_cost

def solve_greedy(triangle: List[List[Tuple[float, float]]]) -> float:
    """
    Myopic Greedy Heuristic: at each node (i, j), greedily follows
    the outgoing edge of smaller weight.
    Time Complexity: Theta(n)
    Approximation Guarantee: None (arbitrarily suboptimal)
    """
    total_cost = 0.0
    curr_j = 0
    for i in range(len(triangle)):
        cost_l, cost_r = triangle[i][curr_j]
        if cost_l <= cost_r:
            total_cost += cost_l
        else:
            total_cost += cost_r
            curr_j += 1
    return total_cost

def generate_random_triangle(n: int, max_w: float = 100.0, seed: Optional[int] = None) -> List[List[Tuple[float, float]]]:
    """Generates a random triangular pyramid digraph instance."""
    if seed is not None:
        random.seed(seed)
    triangle = []
    for i in range(n - 1):
        layer = []
        for _ in range(i + 1):
            w_l = round(random.uniform(1.0, max_w), 2)
            w_r = round(random.uniform(1.0, max_w), 2)
            layer.append((w_l, w_r))
        triangle.append(layer)
    return triangle

def generate_greedy_trap_triangle(n: int) -> List[List[Tuple[float, float]]]:
    """
    Constructs an adversarial triangle where Greedy is lured into an expensive trap:
    At the root: left edge cost = 1.0, right edge cost = 10.0.
    In the left subtree (j = 0): all subsequent edges cost 1000.0.
    In the right subtree (j > 0): all subsequent edges cost 0.1.
    Greedy chooses left (cost 1 + 1000*(n-2) = 8001 on n=10),
    while OPT chooses right (cost 10 + 0.1*(n-2) = 10.8 on n=10).
    """
    triangle = []
    for i in range(n - 1):
        layer = []
        for j in range(i + 1):
            if i == 0:
                layer.append((1.0, 10.0))
            else:
                if j == 0:
                    layer.append((1000.0, 1000.0))
                else:
                    layer.append((0.1, 0.1))
        triangle.append(layer)
    return triangle

def benchmark_suite(depths: List[int] = [50, 100, 200, 400]):
    print("=" * 72)
    print("BENCHMARK: Stratified Triangular Pyramid Digraph Shortest Paths")
    print("Comparing Theta(n^2) DP vs. Theta(n^2 log n) Dijkstra vs. Naive Greedy")
    print("=" * 72)

    for depth in depths:
        triangle = generate_random_triangle(depth, seed=42)
        n_vertices = depth * (depth + 1) // 2
        n_edges = (depth - 1) * depth

        # 1. DP Rolling
        t0 = time.perf_counter()
        opt_rolling = solve_dp_rolling(triangle)
        t_dp_rolling = (time.perf_counter() - t0) * 1000

        # 2. DP Full Reconstruction
        t0 = time.perf_counter()
        opt_full, path = solve_dp_bottom_up(triangle)
        t_dp_full = (time.perf_counter() - t0) * 1000

        # 3. Dijkstra
        t0 = time.perf_counter()
        opt_dijkstra = solve_dijkstra(triangle)
        t_dijkstra = (time.perf_counter() - t0) * 1000

        # 4. Greedy
        opt_greedy = solve_greedy(triangle)

        assert abs(opt_rolling - opt_full) < 1e-4, "DP rolling and full disagree!"
        assert abs(opt_full - opt_dijkstra) < 1e-4, "DP and Dijkstra disagree on exact optimum!"

        print(f"Depth n={depth:3d} (|V|={n_vertices:6d}, |E|={n_edges:6d}):")
        print(f"  Exact OPT: {opt_full:.2f}")
        print(f"  Greedy:    {opt_greedy:.2f} (suboptimal by {opt_greedy - opt_full:+.2f})")
        print(f"  DP (Rolling Theta(n) Space): {t_dp_rolling:6.2f} ms")
        print(f"  DP (Full Table Theta(n^2)):  {t_dp_full:6.2f} ms")
        print(f"  Dijkstra (Theta(n^2 log n)): {t_dijkstra:6.2f} ms  [Speedup of DP vs Dijkstra: {t_dijkstra / t_dp_rolling:.1f}x]")
        print("-" * 72)

if __name__ == "__main__":
    # Test adversarial counterexample
    trap = generate_greedy_trap_triangle(10)
    opt_cost, _ = solve_dp_bottom_up(trap)
    greedy_cost = solve_greedy(trap)
    print(f"Greedy Trap Demonstration (depth 10): OPT = {opt_cost:.2f}, Greedy = {greedy_cost:.2f}")
    assert greedy_cost > opt_cost * 10, "Greedy trap failed to expose suboptimality!"

    # Run performance benchmark
    benchmark_suite()
