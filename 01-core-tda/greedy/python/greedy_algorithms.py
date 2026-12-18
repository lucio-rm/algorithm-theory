"""Greedy Algorithms Reference Implementation.

Module: 01.02 — Greedy Algorithms
Pure-Python standard-library implementations of canonical greedy algorithms
with rigorous structural invariants, docstrings, type annotations, and self-tests.
"""

from __future__ import annotations
import heapq
from typing import List, Tuple, Dict, Any, Optional
from collections import deque


# =====================================================================
# 1. Interval Scheduling (Earliest Finish Time — EFT)
# =====================================================================

def interval_scheduling(intervals: List[Tuple[float, float, Any]]) -> List[Tuple[float, float, Any]]:
    """Selects a maximum-cardinality subset of mutually compatible intervals.

    Greedy Criterion: Earliest Finish Time (EFT).
    Time Complexity: O(n log n) due to sorting by finish time.
    Space Complexity: O(n) to store the schedule.

    Args:
        intervals: List of tuples (start, finish, job_id).

    Returns:
        List of selected mutually compatible intervals.
    """
    if not intervals:
        return []

    # Sort primarily by finish time
    sorted_intervals = sorted(intervals, key=lambda x: (x[1], x[0]))

    selected = [sorted_intervals[0]]
    last_finish = sorted_intervals[0][1]

    for item in sorted_intervals[1:]:
        start, finish, _ = item
        if start >= last_finish:
            selected.append(item)
            last_finish = finish

    return selected


# =====================================================================
# 2. Interval Partitioning (Minimizing Classrooms / Resources)
# =====================================================================

def interval_partitioning(intervals: List[Tuple[float, float, Any]]) -> Tuple[int, Dict[int, List[Tuple[float, float, Any]]]]:
    """Partitions intervals into a minimum number of compatible tracks (classrooms).

    Greedy Criterion: Earliest Start Time (EST) allocated to earliest freeing track.
    Optimality: Number of tracks allocated d equals the maximum overlap depth.
    Time Complexity: O(n log n).
    Space Complexity: O(n).

    Args:
        intervals: List of tuples (start, finish, job_id).

    Returns:
        (num_tracks, track_allocations)
    """
    if not intervals:
        return 0, {}

    # Sort intervals by start time
    sorted_intervals = sorted(intervals, key=lambda x: (x[0], x[1]))

    # Min-heap storing tuples: (free_time, track_id)
    heap: List[Tuple[float, int]] = []
    track_allocations: Dict[int, List[Tuple[float, float, Any]]] = {}
    next_track_id = 1

    for item in sorted_intervals:
        start, finish, _ = item
        if heap and heap[0][0] <= start:
            # Re-use an existing track
            earliest_free, track_id = heapq.heappop(heap)
            heapq.heappush(heap, (finish, track_id))
            track_allocations[track_id].append(item)
        else:
            # Allocate new track
            track_id = next_track_id
            next_track_id += 1
            heapq.heappush(heap, (finish, track_id))
            track_allocations[track_id] = [item]

    return len(heap), track_allocations


# =====================================================================
# 3. Minimizing Maximum Lateness (Earliest Deadline First — EDF)
# =====================================================================

def minimize_max_lateness(jobs: List[Tuple[float, float, Any]]) -> Tuple[float, List[Tuple[Any, float, float, float]]]:
    """Schedules single-machine jobs to minimize the maximum lateness L = max_i max(0, C_i - d_i).

    Greedy Criterion: Earliest Deadline First (EDF / Jackson's Rule).
    Time Complexity: O(n log n).
    Space Complexity: O(n).

    Args:
        jobs: List of (processing_time, deadline, job_id).

    Returns:
        (max_lateness, schedule) where schedule has elements (job_id, start, completion, lateness).
    """
    if not jobs:
        return 0.0, []

    # Sort jobs by deadline
    sorted_jobs = sorted(jobs, key=lambda x: x[1])

    current_time = 0.0
    max_lateness = 0.0
    schedule = []

    for p_i, d_i, job_id in sorted_jobs:
        start = current_time
        completion = start + p_i
        lateness = max(0.0, completion - d_i)
        if lateness > max_lateness:
            max_lateness = lateness
        schedule.append((job_id, start, completion, lateness))
        current_time = completion

    return max_lateness, schedule


# =====================================================================
# 4. Optimal Offline Caching (Belady's Farthest-in-Future Rule)
# =====================================================================

def belady_farthest_in_future(requests: List[Any], cache_capacity: int) -> Tuple[int, List[str]]:
    """Simulates Belady's optimal offline caching (MIN / Farthest-in-Future).

    Evicts the page in cache whose next access is furthest in the future (or never).
    Time Complexity: O(m * k) where m = len(requests), k = cache_capacity.
    Space Complexity: O(m + k).

    Args:
        requests: Sequence of requested items/page IDs.
        cache_capacity: Maximum number of pages cache can hold.

    Returns:
        (miss_count, action_log)
    """
    if cache_capacity <= 0:
        return len(requests), ["Miss and no cache"] * len(requests)

    # Pre-index next arrival times for each page
    next_access: Dict[Any, deque[int]] = {}
    for idx, page in enumerate(requests):
        if page not in next_access:
            next_access[page] = deque()
        next_access[page].append(idx)

    cache: set[Any] = set()
    misses = 0
    actions: List[str] = []

    for idx, page in enumerate(requests):
        next_access[page].popleft()

        if page in cache:
            actions.append(f"Hit: {page}")
        else:
            misses += 1
            if len(cache) < cache_capacity:
                cache.add(page)
                actions.append(f"Miss (Load): {page}")
            else:
                # Evict page whose next access is furthest
                furthest_page = None
                furthest_time = -1
                for cached_page in cache:
                    if not next_access[cached_page]:
                        # Never requested again
                        furthest_page = cached_page
                        furthest_time = float("inf")
                        break
                    elif next_access[cached_page][0] > furthest_time:
                        furthest_time = next_access[cached_page][0]
                        furthest_page = cached_page

                cache.remove(furthest_page)
                cache.add(page)
                actions.append(f"Miss (Evict {furthest_page}, Load {page})")

    return misses, actions


# =====================================================================
# 5. Huffman Prefix-Free Coding
# =====================================================================

class HuffmanNode:
    def __init__(self, weight: float, char: Optional[str] = None,
                 left: Optional[HuffmanNode] = None, right: Optional[HuffmanNode] = None):
        self.weight = weight
        self.char = char
        self.left = left
        self.right = right

    def __lt__(self, other: HuffmanNode) -> bool:
        return self.weight < other.weight


def build_huffman_tree(frequencies: Dict[str, float]) -> Optional[HuffmanNode]:
    """Constructs an optimal prefix-free code tree using Huffman's greedy algorithm.

    Time Complexity: O(n log n).
    """
    if not frequencies:
        return None

    heap: List[HuffmanNode] = [HuffmanNode(freq, char) for char, freq in frequencies.items()]
    heapq.heapify(heap)

    if len(heap) == 1:
        # Single element case
        only = heapq.heappop(heap)
        return HuffmanNode(only.weight, left=only)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = HuffmanNode(left.weight + right.weight, left=left, right=right)
        heapq.heappush(heap, merged)

    return heap[0]


def generate_huffman_codes(root: Optional[HuffmanNode]) -> Dict[str, str]:
    """Extracts prefix-free binary codes from the Huffman tree."""
    if root is None:
        return {}

    codes: Dict[str, str] = {}

    def _traverse(node: HuffmanNode, current_code: str):
        if node.char is not None:
            codes[node.char] = current_code or "0"
            return
        if node.left:
            _traverse(node.left, current_code + "0")
        if node.right:
            _traverse(node.right, current_code + "1")

    _traverse(root, "")
    return codes


def huffman_encode(text: str, codes: Dict[str, str]) -> str:
    """Encodes text using the generated prefix-free codes."""
    return "".join(codes[char] for char in text)


def huffman_decode(bitstring: str, root: Optional[HuffmanNode]) -> str:
    """Decodes a prefix-free bitstring using the Huffman tree."""
    if not bitstring or root is None:
        return ""
    if root.left is None and root.right is None:
        return root.char * len(bitstring) if root.char else ""

    result = []
    curr = root
    for bit in bitstring:
        curr = curr.left if bit == "0" else curr.right
        assert curr is not None
        if curr.char is not None:
            result.append(curr.char)
            curr = root
    return "".join(result)


# =====================================================================
# 6. Fractional Knapsack
# =====================================================================

def fractional_knapsack(items: List[Tuple[float, float, Any]], capacity: float) -> Tuple[float, List[Tuple[Any, float]]]:
    """Solves the continuous fractional knapsack problem via greedy density sorting.

    Args:
        items: List of (value, weight, item_id).
        capacity: Maximum weight knapsack can carry.

    Returns:
        (total_value, fractions_taken) where fractions_taken is (item_id, fraction_in_[0, 1]).
    """
    if capacity <= 0 or not items:
        return 0.0, []

    # Sort items by value-to-weight ratio descending
    sorted_items = sorted(items, key=lambda x: x[0] / x[1], reverse=True)

    total_value = 0.0
    remaining_capacity = capacity
    fractions = []

    for v, w, item_id in sorted_items:
        if remaining_capacity <= 0:
            break
        if w <= remaining_capacity:
            total_value += v
            remaining_capacity -= w
            fractions.append((item_id, 1.0))
        else:
            fraction = remaining_capacity / w
            total_value += v * fraction
            remaining_capacity = 0.0
            fractions.append((item_id, fraction))
            break

    return total_value, fractions


# =====================================================================
# 7. Minimum Spanning Tree (Kruskal with Disjoint Set & Prim)
# =====================================================================

class DisjointSet:
    """Union-Find Disjoint Set with path compression and union by rank."""
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, u: int) -> int:
        if self.parent[u] != u:
            self.parent[u] = self.find(self.parent[u])
        return self.parent[u]

    def union(self, u: int, v: int) -> bool:
        root_u = self.find(u)
        root_v = self.find(v)
        if root_u == root_v:
            return False
        if self.rank[root_u] < self.rank[root_v]:
            self.parent[root_u] = root_v
        elif self.rank[root_u] > self.rank[root_v]:
            self.parent[root_v] = root_u
        else:
            self.parent[root_v] = root_u
            self.rank[root_u] += 1
        return True


def kruskal_mst(n: int, edges: List[Tuple[float, int, int]]) -> Tuple[float, List[Tuple[int, int, float]]]:
    """Finds Minimum Spanning Forest/Tree using Kruskal's greedy algorithm.

    Time Complexity: O(m log m) = O(m log n).
    Space Complexity: O(n).

    Args:
        n: Number of vertices (indexed 0 to n-1).
        edges: List of (weight, u, v).

    Returns:
        (total_mst_weight, mst_edges)
    """
    sorted_edges = sorted(edges, key=lambda x: x[0])
    uf = DisjointSet(n)
    mst = []
    total_weight = 0.0

    for weight, u, v in sorted_edges:
        if uf.union(u, v):
            mst.append((u, v, weight))
            total_weight += weight
            if len(mst) == n - 1:
                break

    return total_weight, mst


def prim_mst(n: int, adj: Dict[int, List[Tuple[int, float]]]) -> Tuple[float, List[Tuple[int, int, float]]]:
    """Finds Minimum Spanning Tree of connected graph using Prim's algorithm.

    Time Complexity: O(m log n).
    """
    if n <= 1:
        return 0.0, []

    visited = [False] * n
    pq: List[Tuple[float, int, int]] = []
    visited[0] = True

    for neighbor, weight in adj.get(0, []):
        heapq.heappush(pq, (weight, 0, neighbor))

    mst = []
    total_weight = 0.0

    while pq and len(mst) < n - 1:
        weight, u, v = heapq.heappop(pq)
        if visited[v]:
            continue
        visited[v] = True
        mst.append((u, v, weight))
        total_weight += weight

        for next_node, w in adj.get(v, []):
            if not visited[next_node]:
                heapq.heappush(pq, (w, v, next_node))

    return total_weight, mst


# =====================================================================
# 8. Tree Minimum Dominating Set (Bottom-up Greedy)
# =====================================================================

def tree_minimum_dominating_set(n: int, adj: Dict[int, List[int]], root: int = 0) -> List[int]:
    """Computes a minimum dominating set on an unweighted tree via greedy bottom-up selection.

    Greedy rule: Visit nodes in reverse BFS/topological order. If a node u is not dominated,
    we greedily place u's parent into the dominating set (or u if u is the root), which dominates
    u, u's parent, u's siblings, and u's grandparent.

    Time Complexity: O(n).
    Space Complexity: O(n).
    """
    if n == 0:
        return []
    if n == 1:
        return [0]

    # BFS from root to construct parent array and reverse topological order
    parent = [-1] * n
    order = []
    visited = [False] * n
    queue = deque([root])
    visited[root] = True

    while queue:
        u = queue.popleft()
        order.append(u)
        for v in adj.get(u, []):
            if not visited[v]:
                visited[v] = True
                parent[v] = u
                queue.append(v)

    dominated = [False] * n
    in_set = [False] * n

    # Traverse in bottom-up (reverse topological) order
    for u in reversed(order):
        if not dominated[u]:
            p = parent[u]
            target = p if p != -1 else u
            in_set[target] = True
            dominated[target] = True
            if parent[target] != -1:
                dominated[parent[target]] = True
            for child in adj.get(target, []):
                dominated[child] = True

    return [i for i, chosen in enumerate(in_set) if chosen]


# =====================================================================
# Verification and Self-Tests
# =====================================================================

def run_all_tests():
    print("Running Greedy Algorithms Self-Tests...")

    # 1. Interval Scheduling
    intervals = [(0, 3, "A"), (1, 5, "B"), (3, 6, "C"), (6, 8, "D"), (5, 9, "E")]
    sched = interval_scheduling(intervals)
    assert len(sched) == 3, f"Expected 3 intervals, got {len(sched)}"
    assert [x[2] for x in sched] == ["A", "C", "D"]
    print("✓ Interval Scheduling EFT verified.")

    # 2. Interval Partitioning
    part_intervals = [(1, 4, "A"), (2, 5, "B"), (3, 7, "C"), (5, 9, "D"), (6, 8, "E"), (7, 10, "F")]
    # Max overlap at time 3.5: A, B, C overlap -> depth 3
    num_tracks, allocations = interval_partitioning(part_intervals)
    assert num_tracks == 3, f"Expected 3 tracks, got {num_tracks}"
    print("✓ Interval Partitioning depth certificate verified.")

    # 3. Minimize Max Lateness
    jobs = [(3, 6, "1"), (2, 8, "2"), (1, 9, "3"), (4, 9, "4"), (3, 14, "5"), (2, 15, "6")]
    max_lat, sched_jobs = minimize_max_lateness(jobs)
    assert max_lat == 1.0, f"Expected max lateness 1.0, got {max_lat}"
    print("✓ Minimizing Max Lateness (EDF) verified.")

    # 4. Belady's Farthest-in-Future
    reqs = ["A", "B", "C", "D", "A", "B", "E", "A", "B", "C", "D", "E"]
    misses, log = belady_farthest_in_future(reqs, cache_capacity=3)
    # Theoretical optimum for this sequence is 7 misses
    assert misses == 7, f"Expected 7 misses, got {misses}"
    print("✓ Belady Caching verified.")

    # 5. Huffman Coding
    freqs = {"a": 45, "b": 13, "c": 12, "d": 16, "e": 9, "f": 5}
    tree = build_huffman_tree(freqs)
    codes = generate_huffman_codes(tree)
    text = "abacdeff"
    encoded = huffman_encode(text, codes)
    decoded = huffman_decode(encoded, tree)
    assert decoded == text, f"Decoded {decoded} does not match {text}"
    print("✓ Huffman Coding & Codec roundtrip verified.")

    # 6. Fractional Knapsack
    knap_items = [(60, 10, "A"), (100, 20, "B"), (120, 30, "C")]  # densities 6, 5, 4
    val, fracs = fractional_knapsack(knap_items, 50)
    # Take all A (10 wt, 60 val), all B (20 wt, 100 val), 2/3 of C (20 wt, 80 val) -> total 240
    assert abs(val - 240.0) < 1e-6, f"Expected 240.0, got {val}"
    print("✓ Fractional Knapsack verified.")

    # 7. Kruskal & Prim MST
    mst_edges = [
        (1.0, 0, 1),
        (3.0, 0, 2),
        (3.0, 1, 2),
        (6.0, 1, 3),
        (4.0, 2, 3),
        (2.0, 2, 4),
        (5.0, 3, 4),
    ]
    k_weight, k_tree = kruskal_mst(5, mst_edges)
    assert abs(k_weight - 10.0) < 1e-6, f"Expected MST weight 10.0, got {k_weight}"

    adj: Dict[int, List[Tuple[int, float]]] = {i: [] for i in range(5)}
    for w, u, v in mst_edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    p_weight, p_tree = prim_mst(5, adj)
    assert abs(p_weight - 10.0) < 1e-6, f"Expected Prim MST weight 10.0, got {p_weight}"
    print("✓ Kruskal and Prim MST verified.")

    # 8. Tree Minimum Dominating Set
    # Path graph: 0 - 1 - 2 - 3 - 4
    tree_adj = {0: [1], 1: [0, 2], 2: [1, 3], 3: [2, 4], 4: [3]}
    dom = tree_minimum_dominating_set(5, tree_adj, root=0)
    # Dominating set of path P5 has size 2 (e.g. {1, 4} or {1, 3})
    assert len(dom) == 2, f"Expected size 2, got {len(dom)}: {dom}"
    print("✓ Tree Minimum Dominating Set verified.")

    print("All Greedy tests passed successfully!")


if __name__ == "__main__":
    run_all_tests()
