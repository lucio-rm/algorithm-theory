"""
Approximation Algorithms: 8 Canonical Approximation Paradigms
Module 01.08 - Core Theory of Algorithms

This module provides standard-library implementations of:
1. 2-Approximation for Vertex Cover via Maximal Matching.
2. 2-Approximation for Weighted Vertex Cover via Primal-Dual schema.
3. H_n-Approximation for Set Cover via Greedy Cost-Effectiveness.
4. LPT (Longest Processing Time) Makespan Scheduling (4/3 - 1/(3m) bound).
5. Gonzalez 2-Approximation for Metric k-Center via Farthest-First Traversal.
6. Christofides 3/2-Approximation for Metric TSP (MST + Min-Weight Matching + Shortcut).
7. Fully Polynomial-Time Approximation Scheme (FPTAS) for 0/1 Knapsack.
8. Local Search 1/2-Approximation for Maximum Cut (1-flip neighborhood).
"""

import math
from typing import List, Tuple, Dict, Set, Optional, Any
from collections import defaultdict
import heapq


# =====================================================================
# 1. 2-Approximation for Unweighted Vertex Cover via Maximal Matching
# =====================================================================

def vertex_cover_matching_2approx(vertices: List[int], edges: List[Tuple[int, int]]) -> Set[int]:
    """
    2-Approximation for Unweighted Minimum Vertex Cover.
    Finds a maximal matching M greedily, and returns all endpoints of edges in M.

    Theoretical Guarantee:
      |M| <= OPT_VC (any vertex cover must pick at least 1 vertex per matching edge)
      |C| = 2 * |M| <= 2 * OPT_VC
    Time Complexity: O(V + E)
    """
    cover: Set[int] = set()
    matched_vertices: Set[int] = set()

    for u, v in edges:
        if u not in matched_vertices and v not in matched_vertices:
            # Add edge (u, v) to maximal matching
            matched_vertices.add(u)
            matched_vertices.add(v)
            cover.add(u)
            cover.add(v)

    return cover


# =====================================================================
# 2. 2-Approximation for Weighted Vertex Cover via Primal-Dual Schema
# =====================================================================

def weighted_vertex_cover_primal_dual(weights: Dict[int, float], edges: List[Tuple[int, int]]) -> Set[int]:
    """
    2-Approximation for Minimum Weight Vertex Cover using the Primal-Dual schema.

    Dual problem:
      max sum_{e in E} y_e
      s.t. sum_{e incident to v} y_e <= w_v  for all v in V
           y_e >= 0

    Algorithm:
      Initialize dual edge variables y_e = 0.
      For each edge e = (u, v):
        Increase y_e until one of the endpoints becomes tight:
          sum_{e' incident to u} y_e' == w_u  OR  sum_{e' incident to v} y_e' == w_v
        Add tight vertices to cover.
    Returns: Cover set C with weight(C) <= 2 * OPT.
    Time Complexity: O(V + E)
    """
    # Track residual slack for each vertex: slack[v] = w_v - sum_{e incident to v} y_e
    slack = {v: float(w) for v, w in weights.items()}
    cover: Set[int] = set()

    for u, v in edges:
        if u in cover or v in cover:
            continue
        # Both u and v are not yet tight
        # Maximum we can increase y_{uv} is min(slack[u], slack[v])
        delta = min(slack[u], slack[v])
        slack[u] -= delta
        slack[v] -= delta

        if slack[u] <= 1e-9:
            cover.add(u)
        if slack[v] <= 1e-9:
            cover.add(v)

    return cover


# =====================================================================
# 3. Greedy Set Cover (H_n Approximation)
# =====================================================================

def set_cover_greedy(universe: Set[Any], subsets: Dict[str, Set[Any]], costs: Optional[Dict[str, float]] = None) -> List[str]:
    """
    Greedy Set Cover algorithm.
    If costs is None, unweighted (all costs = 1).
    At each step, picks the subset S with minimum cost per newly covered element:
      cost(S) / |S \\ U_covered|

    Theoretical Guarantee:
      Cost(ALG) <= H_d * OPT <= (ln |U| + 1) * OPT
      where d = max |S_i|.
    Time Complexity: O(|U| * sum |S_i|)
    """
    if costs is None:
        costs = {s_id: 1.0 for s_id in subsets}

    uncovered = set(universe)
    selected_subsets: List[str] = []

    while uncovered:
        best_subset: Optional[str] = None
        best_cost_effectiveness = float('inf')

        for s_id, elements in subsets.items():
            new_elements = elements & uncovered
            if new_elements:
                cost_eff = costs[s_id] / len(new_elements)
                if cost_eff < best_cost_effectiveness:
                    best_cost_effectiveness = cost_eff
                    best_subset = s_id

        if best_subset is None:
            raise ValueError("Subsets do not cover the universe!")

        selected_subsets.append(best_subset)
        uncovered -= subsets[best_subset]

    return selected_subsets


# =====================================================================
# 4. Graham's LPT (Longest Processing Time) Makespan Scheduling
# =====================================================================

def makespan_lpt(processing_times: List[float], num_machines: int) -> Tuple[float, List[List[float]]]:
    """
    Graham's LPT (Longest Processing Time) rule for P || C_max.
    Sorts jobs in non-increasing order: p_1 >= p_2 >= ... >= p_n.
    Assigns each job greedily to the machine with minimum current load.

    Theoretical Guarantee:
      Makespan <= (4/3 - 1/(3m)) * OPT
    Time Complexity: O(n log n + n log m)
    """
    if num_machines <= 0:
        raise ValueError("Number of machines must be positive.")

    # Sort jobs descending
    sorted_jobs = sorted(processing_times, reverse=True)

    # Min-heap of machines: (current_load, machine_id)
    heap: List[Tuple[float, int]] = [(0.0, i) for i in range(num_machines)]
    heapq.heapify(heap)

    schedule: List[List[float]] = [[] for _ in range(num_machines)]

    for p in sorted_jobs:
        current_load, m_id = heapq.heappop(heap)
        schedule[m_id].append(p)
        new_load = current_load + p
        heapq.heappush(heap, (new_load, m_id))

    makespan = max(sum(m_jobs) for m_jobs in schedule)
    return makespan, schedule


# =====================================================================
# 5. Gonzalez 2-Approximation for Metric k-Center
# =====================================================================

def k_center_gonzalez(points: List[int], dist_matrix: List[List[float]], k: int) -> Tuple[List[int], float]:
    """
    Gonzalez's Farthest-First Traversal for Metric k-Center.
    Picks an arbitrary initial center, then iteratively picks the point whose
    distance to its closest current center is maximized.

    Theoretical Guarantee:
      Maximum radius <= 2 * OPT_k
      (Best possible: approximating within 2 - epsilon is NP-hard).
    Time Complexity: O(k * n)
    """
    n = len(points)
    if k >= n:
        return points, 0.0

    # Pick first center (index 0)
    centers = [0]
    # min_dist[i] is distance from point i to nearest chosen center
    min_dist = [dist_matrix[0][i] for i in range(n)]

    for _ in range(1, k):
        # Pick point with maximum min_dist
        farthest_point = max(range(n), key=lambda i: min_dist[i])
        centers.append(farthest_point)
        # Update distances
        for i in range(n):
            d = dist_matrix[farthest_point][i]
            if d < min_dist[i]:
                min_dist[i] = d

    # Radius is the distance from the farthest point to its closest center
    radius = max(min_dist)
    return [points[c] for c in centers], radius


# =====================================================================
# 6. Christofides 3/2-Approximation for Metric TSP
# =====================================================================

def metric_tsp_christofides(n: int, dist: List[List[float]]) -> Tuple[List[int], float]:
    """
    Christofides-Serdyukov 3/2-Approximation for Metric TSP:
    1. Compute Minimum Spanning Tree (MST) T using Prim's algorithm.
    2. Identify subset O of vertices with odd degree in T.
    3. Compute Minimum Weight Perfect Matching M on the induced complete subgraph on O.
    4. Combine edges of T and M to form Eulerian multigraph G'.
    5. Find Eulerian circuit in G'.
    6. Shortcut Eulerian circuit to obtain Hamiltonian cycle.

    Theoretical Guarantee:
      Cost(T) <= OPT
      Cost(M) <= OPT / 2
      Cost(ALG) <= 3/2 * OPT
    Time Complexity: O(n^3)
    """
    # Step 1: Prim's MST
    mst_adj = defaultdict(list)
    visited = [False] * n
    visited[0] = True
    # Heap stores (weight, u, v)
    edges_heap: List[Tuple[float, int, int]] = []
    for v in range(1, n):
        heapq.heappush(edges_heap, (dist[0][v], 0, v))

    mst_edges: List[Tuple[int, int, float]] = []
    mst_degrees = [0] * n

    while edges_heap and len(mst_edges) < n - 1:
        w, u, v = heapq.heappop(edges_heap)
        if visited[v]:
            continue
        visited[v] = True
        mst_edges.append((u, v, w))
        mst_adj[u].append(v)
        mst_adj[v].append(u)
        mst_degrees[u] += 1
        mst_degrees[v] += 1
        for nxt in range(n):
            if not visited[nxt]:
                heapq.heappush(edges_heap, (dist[v][nxt], v, nxt))

    # Step 2: Odd-degree vertices in MST
    odd_vertices = [v for v in range(n) if mst_degrees[v] % 2 != 0]

    # Step 3: Minimum Weight Perfect Matching on odd vertices
    # Since n is typically small in pedagogical examples, we find the min-weight
    # perfect matching via exact DP / recursive branch (standard library pure Python).
    matching_edges = _min_weight_perfect_matching(odd_vertices, dist)

    # Step 4: Combine edges to form Eulerian multigraph
    euler_adj = defaultdict(list)
    for u, v, _ in mst_edges:
        euler_adj[u].append(v)
        euler_adj[v].append(u)
    for u, v in matching_edges:
        euler_adj[u].append(v)
        euler_adj[v].append(u)

    # Step 5: Hierholzer's Algorithm for Eulerian Circuit
    curr_adj = {u: list(neighbors) for u, neighbors in euler_adj.items()}
    curr_path = [0]
    circuit: List[int] = []

    while curr_path:
        curr_node = curr_path[-1]
        if curr_adj[curr_node]:
            next_node = curr_adj[curr_node].pop()
            curr_adj[next_node].remove(curr_node)
            curr_path.append(next_node)
        else:
            circuit.append(curr_path.pop())

    # Step 6: Shortcut Eulerian circuit to get Hamiltonian cycle
    seen = set()
    tour: List[int] = []
    for node in circuit:
        if node not in seen:
            seen.add(node)
            tour.append(node)

    # Close the tour
    tour.append(tour[0])

    # Compute tour cost
    total_cost = sum(dist[tour[i]][tour[i+1]] for i in range(len(tour) - 1))
    return tour[:-1], total_cost


def _min_weight_perfect_matching(nodes: List[int], dist: List[List[float]]) -> List[Tuple[int, int]]:
    """
    Computes minimum weight perfect matching on 'nodes' using bitmask DP.
    Pure Python standard library implementation for Christofides.
    """
    m = len(nodes)
    if m == 0:
        return []

    memo: Dict[int, Tuple[float, List[Tuple[int, int]]]] = {}

    def solve_mask(mask: int) -> Tuple[float, List[Tuple[int, int]]]:
        if mask == 0:
            return 0.0, []
        if mask in memo:
            return memo[mask]

        # Find first unmatched element
        i = 0
        while not (mask & (1 << i)):
            i += 1

        best_cost = float('inf')
        best_matching: List[Tuple[int, int]] = []

        for j in range(i + 1, m):
            if mask & (1 << j):
                # Pair nodes[i] and nodes[j]
                weight = dist[nodes[i]][nodes[j]]
                rem_mask = mask ^ (1 << i) ^ (1 << j)
                sub_cost, sub_matching = solve_mask(rem_mask)
                total = weight + sub_cost
                if total < best_cost:
                    best_cost = total
                    best_matching = [(nodes[i], nodes[j])] + sub_matching

        memo[mask] = (best_cost, best_matching)
        return memo[mask]

    _, matching = solve_mask((1 << m) - 1)
    return matching


# =====================================================================
# 7. Fully Polynomial-Time Approximation Scheme (FPTAS) for 0/1 Knapsack
# =====================================================================

def knapsack_fptas(values: List[int], weights: List[int], capacity: int, epsilon: float) -> Tuple[int, List[int]]:
    """
    FPTAS for 0/1 Knapsack:
    Achieves (1 - epsilon) * OPT value in O(n^3 / epsilon) time.

    Scaling Factor:
      theta = (epsilon * V_max) / n
      v'_i = floor(v_i / theta)
    Runs exact DP on scaled values, then evaluates actual value.
    """
    n = len(values)
    if n == 0 or capacity <= 0 or epsilon <= 0:
        return 0, []

    v_max = max(values)
    if v_max == 0:
        return 0, []

    theta = (epsilon * v_max) / n
    if theta < 1e-9:
        theta = 1.0  # Exact when epsilon is extremely small

    # Scaled values
    scaled_values = [int(v / theta) for v in values]
    max_scaled_val = sum(scaled_values)

    # DP[v]: minimum weight needed to achieve scaled value v
    # dp[v] = min weight
    dp = [float('inf')] * (max_scaled_val + 1)
    dp[0] = 0
    # To reconstruct solution: parent[i][v] = was item i chosen?
    chosen_item: List[Dict[int, bool]] = [{} for _ in range(n)]

    for i in range(n):
        s_val = scaled_values[i]
        wt = weights[i]
        # Traverse backwards to prevent multiple use
        for v in range(max_scaled_val, s_val - 1, -1):
            if dp[v - s_val] + wt < dp[v]:
                dp[v] = dp[v - s_val] + wt
                chosen_item[i][v] = True

    # Find maximum scaled value achievable within capacity
    best_scaled_val = 0
    for v in range(max_scaled_val, -1, -1):
        if dp[v] <= capacity:
            best_scaled_val = v
            break

    # Reconstruct chosen items
    chosen_indices: List[int] = []
    curr_v = best_scaled_val
    for i in range(n - 1, -1, -1):
        if chosen_item[i].get(curr_v, False):
            chosen_indices.append(i)
            curr_v -= scaled_values[i]

    actual_value = sum(values[i] for i in chosen_indices)
    return actual_value, chosen_indices[::-1]


# =====================================================================
# 8. Local Search 1/2-Approximation for Maximum Cut
# =====================================================================

def max_cut_local_search(n: int, edges: List[Tuple[int, int]]) -> Tuple[Set[int], Set[int], int]:
    """
    Local Search 1/2-Approximation for Maximum Cut (1-flip neighborhood).
    Partition V into (A, B).
    While there exists a vertex v that has strictly more neighbors on its own side
    than across the cut:
      Move v to the other side.

    Theoretical Guarantee:
      Cut(A, B) >= |E| / 2 >= OPT / 2
    Time Complexity: At most |E| iterations, each taking O(deg(v)).
    """
    adj = defaultdict(set)
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)

    # Initial arbitrary partition
    A: Set[int] = set(range(n // 2))
    B: Set[int] = set(range(n // 2, n))

    def cut_edges() -> int:
        return sum(1 for u, v in edges if (u in A and v in B) or (u in B and v in A))

    improved = True
    while improved:
        improved = False
        for v in range(n):
            # Count neighbors in A and in B
            neighbors = adj[v]
            in_A = len(neighbors & A)
            in_B = len(neighbors & B)

            if v in A and in_A > in_B:
                # Moving v to B increases cut by (in_A - in_B) > 0
                A.remove(v)
                B.add(v)
                improved = True
                break
            elif v in B and in_B > in_A:
                # Moving v to A increases cut by (in_B - in_A) > 0
                B.remove(v)
                A.add(v)
                improved = True
                break

    return A, B, cut_edges()


# =====================================================================
# 9. Self-Tests and Verification
# =====================================================================

def test_matching_vc():
    print("Testing 2-Approx Vertex Cover via Matching...")
    # Cycle graph C_4: vertices 0, 1, 2, 3
    # OPT is 2. Matching cover should be size 2 or 4.
    edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
    cover = vertex_cover_matching_2approx(list(range(4)), edges)
    # Check valid cover
    for u, v in edges:
        assert u in cover or v in cover
    assert len(cover) <= 2 * 2  # 2 * OPT
    print("  Matching VC tests passed.")


def test_primal_dual_vc():
    print("Testing Primal-Dual Weighted Vertex Cover...")
    weights = {0: 10.0, 1: 1.0, 2: 1.0, 3: 10.0}
    edges = [(0, 1), (1, 2), (2, 3)]
    # OPT is {1, 2} with weight 2.0.
    cover = weighted_vertex_cover_primal_dual(weights, edges)
    for u, v in edges:
        assert u in cover or v in cover
    total_w = sum(weights[v] for v in cover)
    assert total_w <= 2.0 * 2.0 + 1e-6
    print("  Primal-Dual VC tests passed.")


def test_greedy_set_cover():
    print("Testing Greedy Set Cover...")
    universe = {1, 2, 3, 4, 5, 6}
    subsets = {
        'S1': {1, 2, 3},
        'S2': {3, 4, 5},
        'S3': {5, 6},
        'S4': {1, 4},
        'S5': {2, 5}
    }
    chosen = set_cover_greedy(universe, subsets)
    covered = set()
    for s_id in chosen:
        covered |= subsets[s_id]
    assert covered == universe
    print("  Greedy Set Cover tests passed.")


def test_makespan_lpt():
    print("Testing Graham's LPT Makespan...")
    jobs = [5.0, 5.0, 4.0, 4.0, 3.0, 3.0, 3.0]
    m = 3
    makespan, sched = makespan_lpt(jobs, m)
    # Total work = 27. Average = 9. Max job = 5. OPT >= 9.
    # LPT <= (4/3 - 1/9) * 9 = 12 - 1 = 11.
    assert makespan <= 11.0 + 1e-6
    print(f"  LPT Makespan achieved: {makespan}")
    print("  LPT tests passed.")


def test_k_center():
    print("Testing Gonzalez k-Center...")
    points = [0, 1, 2, 3, 4]
    # 1D line: 0, 10, 20, 100, 110
    coords = [0, 10, 20, 100, 110]
    dist = [[abs(coords[i] - coords[j]) for j in range(5)] for i in range(5)]
    centers, radius = k_center_gonzalez(points, dist, k=2)
    assert len(centers) == 2
    # The two natural clusters are {0, 10, 20} (radius 10) and {100, 110} (radius 5 or 10)
    # Gonzalez guarantees <= 2 * 10 = 20.
    assert radius <= 20.0
    print(f"  Gonzalez centers: {centers}, radius: {radius}")
    print("  k-Center tests passed.")


def test_christofides():
    print("Testing Christofides Metric TSP...")
    # 4 points forming a square: (0,0), (0,1), (1,1), (1,0)
    # OPT is 4.0.
    coords = [(0, 0), (0, 1), (1, 1), (1, 0)]
    n = 4
    dist = [[math.hypot(coords[i][0] - coords[j][0], coords[i][1] - coords[j][1]) for j in range(n)] for i in range(n)]
    tour, cost = metric_tsp_christofides(n, dist)
    assert len(tour) == 4
    assert set(tour) == {0, 1, 2, 3}
    assert cost <= 1.5 * 4.0 + 1e-6
    print(f"  Christofides tour: {tour}, cost: {cost:.4f}")
    print("  Christofides tests passed.")


def test_knapsack_fptas():
    print("Testing Knapsack FPTAS...")
    values = [60, 100, 120]
    weights = [10, 20, 30]
    capacity = 50
    # Exact OPT = 220 (items 1 and 2: weights 20+30=50, values 100+120=220)
    approx_val, items = knapsack_fptas(values, weights, capacity, epsilon=0.2)
    assert approx_val >= (1 - 0.2) * 220
    assert sum(weights[i] for i in items) <= capacity
    print(f"  FPTAS Knapsack value: {approx_val} (OPT=220)")
    print("  Knapsack FPTAS tests passed.")


def test_max_cut_local_search():
    print("Testing Max-Cut Local Search...")
    # Complete graph K_4: 6 edges. Max cut is bipartite 2 vs 2: 4 edges.
    n = 4
    edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    A, B, cut_size = max_cut_local_search(n, edges)
    assert cut_size >= len(edges) / 2  # At least 3 edges
    assert cut_size >= 2  # >= OPT / 2
    print(f"  Max-Cut achieved: {cut_size} / {len(edges)} edges")
    print("  Max-Cut tests passed.")


if __name__ == "__main__":
    test_matching_vc()
    test_primal_dual_vc()
    test_greedy_set_cover()
    test_makespan_lpt()
    test_k_center()
    test_christofides()
    test_knapsack_fptas()
    test_max_cut_local_search()
    print("All Approximation Algorithm tests passed successfully!")
