"""
Graph Foundations Reference Algorithms.

Module: 00-prerequisites/graph-foundations/python/graph_algorithms.py
Stage: 00-prerequisites

Contains complete, type-annotated implementations of foundational graph algorithms
using exclusively the Python 3 standard library:
- Graph: Adjacency map representation supporting directed/undirected, weighted/unweighted graphs.
- bfs: Breadth-First Search returning distances and predecessor tree.
- is_bipartite: Graph 2-coloring test returning bipartition or an odd cycle certificate.
- dfs_cycle_detection: Directed and undirected cycle detection returning the cycle path.
- topological_sort_kahn: Kahn's in-degree queue algorithm for Topological Sorting.
- tarjan_scc: Tarjan's low-link algorithm for Strongly Connected Components (SCCs).
- articulation_points_and_bridges: Hopcroft-Tarjan DFS for Cut Vertices and Bridges.
- dijkstra: Shortest paths on non-negative weighted graphs using a binary heap.
- bellman_ford: Dynamic programming shortest paths with negative weight and cycle detection.
- prim_mst: Prim's Minimum Spanning Tree algorithm using a priority queue.
- kruskal_mst: Kruskal's Minimum Spanning Tree algorithm using Disjoint-Set Union-Find.
"""

from __future__ import annotations

from collections import deque
import heapq
import math
from typing import Any, Dict, Iterator, List, Optional, Set, Tuple, TypeVar

V = TypeVar("V")


# =============================================================================
# 1. Graph Data Structure (Adjacency Map)
# =============================================================================


class Graph:
    """
    Graph representation using an adjacency map (dictionary of dictionaries).
    Space Complexity: O(V + E).
    Neighbor lookup: O(1) expected time.
    Supports both directed and undirected graphs, with real-valued edge weights.
    """

    def __init__(self, directed: bool = False) -> None:
        self._directed: bool = directed
        self._adj: Dict[Any, Dict[Any, float]] = {}
        self._in_degree: Dict[Any, int] = {}

    @property
    def is_directed(self) -> bool:
        return self._directed

    def add_vertex(self, v: Any) -> None:
        """Add a vertex to the graph if not already present. O(1) amortized."""
        if v not in self._adj:
            self._adj[v] = {}
            self._in_degree[v] = 0

    def add_edge(self, u: Any, v: Any, weight: float = 1.0) -> None:
        """
        Add an edge from u to v with specified weight.
        If undirected, also adds symmetric edge from v to u.
        O(1) amortized.
        """
        self.add_vertex(u)
        self.add_vertex(v)

        if v not in self._adj[u]:
            self._in_degree[v] += 1
        self._adj[u][v] = weight

        if not self._directed:
            if u != v:  # Avoid double increment for self-loops
                if u not in self._adj[v]:
                    self._in_degree[u] += 1
                self._adj[v][u] = weight

    def remove_edge(self, u: Any, v: Any) -> None:
        """Remove edge (u, v) from the graph if present."""
        if u in self._adj and v in self._adj[u]:
            del self._adj[u][v]
            self._in_degree[v] -= 1
            if not self._directed and u != v:
                if v in self._adj and u in self._adj[v]:
                    del self._adj[v][u]
                    self._in_degree[u] -= 1

    def has_vertex(self, v: Any) -> bool:
        return v in self._adj

    def has_edge(self, u: Any, v: Any) -> bool:
        return u in self._adj and v in self._adj[u]

    def get_weight(self, u: Any, v: Any) -> float:
        if not self.has_edge(u, v):
            raise KeyError(f"Edge ({u}, {v}) does not exist in graph.")
        return self._adj[u][v]

    def vertices(self) -> List[Any]:
        return list(self._adj.keys())

    def neighbors(self, v: Any) -> Dict[Any, float]:
        """Return a mapping of neighbor -> edge weight."""
        if v not in self._adj:
            raise KeyError(f"Vertex {v} not in graph.")
        return dict(self._adj[v])

    def out_degree(self, v: Any) -> int:
        if v not in self._adj:
            raise KeyError(f"Vertex {v} not in graph.")
        return len(self._adj[v])

    def in_degree(self, v: Any) -> int:
        if v not in self._adj:
            raise KeyError(f"Vertex {v} not in graph.")
        return self._in_degree[v]

    def edges(self) -> List[Tuple[Any, Any, float]]:
        """Return list of (u, v, weight) tuples. Undirected edges returned once."""
        res: List[Tuple[Any, Any, float]] = []
        seen: Set[Tuple[Any, Any]] = set()
        for u in self._adj:
            for v, w in self._adj[u].items():
                if self._directed:
                    res.append((u, v, w))
                else:
                    canonical = (min(str(u), str(v)), max(str(u), str(v)))
                    # To handle arbitrary types safely, we also index by identity if comparable
                    try:
                        canonical = (u, v) if u <= v else (v, u)
                    except TypeError:
                        pass
                    if (u, v) not in seen and (v, u) not in seen:
                        seen.add((u, v))
                        seen.add((v, u))
                        res.append((u, v, w))
        return res

    def __len__(self) -> int:
        return len(self._adj)

    def __iter__(self) -> Iterator[Any]:
        return iter(self._adj)


# =============================================================================
# 2. Breadth-First Search (BFS) & Bipartiteness Testing
# =============================================================================


def bfs(graph: Graph, start: Any) -> Tuple[Dict[Any, int], Dict[Any, Optional[Any]]]:
    """
    Breadth-First Search traversal from start vertex.
    Returns:
        distances: dict mapping vertex -> hop distance from start (math.inf if unreachable).
        parents: dict mapping vertex -> predecessor on shortest unweighted path (None for start).
    Time: O(V + E), Space: O(V).
    """
    if not graph.has_vertex(start):
        raise KeyError(f"Start vertex {start} not in graph.")

    distances: Dict[Any, int] = {v: math.inf for v in graph.vertices()}  # type: ignore
    parents: Dict[Any, Optional[Any]] = {v: None for v in graph.vertices()}

    distances[start] = 0
    queue: deque[Any] = deque([start])

    while queue:
        u = queue.popleft()
        for v in graph.neighbors(u):
            if distances[v] == math.inf:
                distances[v] = distances[u] + 1
                parents[v] = u
                queue.append(v)

    return distances, parents


def is_bipartite(graph: Graph) -> Tuple[bool, Optional[Dict[Any, int]], Optional[List[Any]]]:
    """
    Determine whether a graph is bipartite (2-colorable).
    Works on both directed and undirected graphs across all connected components.
    Returns:
        (True, color_map, None): If bipartite, color_map assigns each vertex 0 or 1.
        (False, None, odd_cycle): If not bipartite, returns an odd-length cycle certificate.
    Time: O(V + E), Space: O(V).
    """
    color: Dict[Any, int] = {}
    parent: Dict[Any, Optional[Any]] = {}

    for start in graph.vertices():
        if start in color:
            continue

        color[start] = 0
        parent[start] = None
        queue: deque[Any] = deque([start])

        while queue:
            u = queue.popleft()
            for v in graph.neighbors(u):
                if v not in color:
                    color[v] = 1 - color[u]
                    parent[v] = u
                    queue.append(v)
                elif color[v] == color[u]:
                    # Odd-cycle detected! Reconstruct the cycle certificate.
                    # Trace back paths from u and v to their lowest common ancestor in BFS tree
                    path_u: List[Any] = []
                    curr: Optional[Any] = u
                    while curr is not None:
                        path_u.append(curr)
                        curr = parent[curr]

                    path_v: List[Any] = []
                    curr = v
                    while curr is not None:
                        path_v.append(curr)
                        curr = parent[curr]

                    # Find lowest common ancestor
                    set_v = set(path_v)
                    lca = None
                    for node in path_u:
                        if node in set_v:
                            lca = node
                            break

                    u_to_lca: List[Any] = []
                    for node in path_u:
                        u_to_lca.append(node)
                        if node == lca:
                            break

                    v_to_lca: List[Any] = []
                    for node in path_v:
                        if node == lca:
                            break
                        v_to_lca.append(node)

                    # Cycle: u -> ... -> lca <- ... <- v -> u
                    odd_cycle = u_to_lca + list(reversed(v_to_lca)) + [u]
                    return False, None, odd_cycle

    return True, color, None


# =============================================================================
# 3. Depth-First Search (DFS) & Cycle Detection
# =============================================================================


def dfs_cycle_detection(graph: Graph) -> Optional[List[Any]]:
    """
    Detect a cycle in a directed or undirected graph using DFS.
    Returns:
        List of vertices forming the cycle (e.g. [A, B, C, A]), or None if acyclic.
    Time: O(V + E), Space: O(V).
    """
    if graph.is_directed:
        # 3-color states: 0 = UNVISITED, 1 = VISITING (in recursion stack), 2 = VISITED
        state: Dict[Any, int] = {v: 0 for v in graph.vertices()}
        parent: Dict[Any, Optional[Any]] = {v: None for v in graph.vertices()}
        cycle: List[Any] = []

        def dfs_directed(u: Any) -> bool:
            state[u] = 1
            for v in graph.neighbors(u):
                if state[v] == 1:
                    # Back-edge (u, v) detected! Reconstruct cycle from u back to v.
                    curr = u
                    cycle.append(v)
                    while curr != v:
                        cycle.append(curr)
                        curr = parent[curr]
                    cycle.append(v)
                    cycle.reverse()
                    return True
                elif state[v] == 0:
                    parent[v] = u
                    if dfs_directed(v):
                        return True
            state[u] = 2
            return False

        for node in graph.vertices():
            if state[node] == 0:
                if dfs_directed(node):
                    return cycle
        return None

    else:
        # Undirected graph cycle detection: ignore the edge directly back to parent
        visited: Set[Any] = set()
        parent: Dict[Any, Optional[Any]] = {v: None for v in graph.vertices()}
        cycle: List[Any] = []

        def dfs_undirected(u: Any, p: Optional[Any]) -> bool:
            visited.add(u)
            parent[u] = p
            for v in graph.neighbors(u):
                if v == p:
                    continue
                if v in visited:
                    # Cycle found! Back edge (u, v)
                    curr = u
                    cycle.append(v)
                    while curr is not None and curr != v:
                        cycle.append(curr)
                        curr = parent[curr]
                    cycle.append(v)
                    cycle.reverse()
                    return True
                else:
                    if dfs_undirected(v, u):
                        return True
            return False

        for node in graph.vertices():
            if node not in visited:
                if dfs_undirected(node, None):
                    return cycle
        return None


# =============================================================================
# 4. Topological Sorting (Kahn's Algorithm & DFS Post-Order)
# =============================================================================


def topological_sort_kahn(graph: Graph) -> Optional[List[Any]]:
    """
    Kahn's in-degree queue algorithm for Topological Sorting.
    Requires a Directed Acyclic Graph (DAG).
    Returns:
        List of vertices in topological order, or None if the graph contains a cycle.
    Time: O(V + E), Space: O(V).
    """
    if not graph.is_directed:
        raise ValueError("Topological sort is only defined for directed graphs.")

    in_deg: Dict[Any, int] = {v: graph.in_degree(v) for v in graph.vertices()}
    queue: deque[Any] = deque([v for v, deg in in_deg.items() if deg == 0])
    order: List[Any] = []

    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph.neighbors(u):
            in_deg[v] -= 1
            if in_deg[v] == 0:
                queue.append(v)

    if len(order) != len(graph):
        return None  # Cycle detected; not all vertices processed
    return order


# =============================================================================
# 5. Strongly Connected Components (Tarjan's Low-Link Algorithm)
# =============================================================================


def tarjan_scc(graph: Graph) -> List[List[Any]]:
    """
    Tarjan's algorithm for finding all Strongly Connected Components (SCCs) of a directed graph.
    Returns a list of SCCs (each SCC is a list of vertices) in reverse topological order of the condensation DAG.
    Time: O(V + E), Space: O(V).
    """
    if not graph.is_directed:
        raise ValueError("SCCs are defined for directed graphs.")

    index = 0
    discovery: Dict[Any, int] = {}
    lowlink: Dict[Any, int] = {}
    stack: List[Any] = []
    on_stack: Set[Any] = set()
    sccs: List[List[Any]] = []

    def strongconnect(v: Any) -> None:
        nonlocal index
        discovery[v] = index
        lowlink[v] = index
        index += 1
        stack.append(v)
        on_stack.add(v)

        for w in graph.neighbors(v):
            if w not in discovery:
                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif w in on_stack:
                lowlink[v] = min(lowlink[v], discovery[w])

        # If v is a root node of an SCC, pop stack until v
        if lowlink[v] == discovery[v]:
            scc: List[Any] = []
            while True:
                w = stack.pop()
                on_stack.remove(w)
                scc.append(w)
                if w == v:
                    break
            sccs.append(scc)

    for vertex in graph.vertices():
        if vertex not in discovery:
            strongconnect(vertex)

    return sccs


# =============================================================================
# 6. Articulation Points (Cut Vertices) and Bridges
# =============================================================================


def articulation_points_and_bridges(graph: Graph) -> Tuple[Set[Any], List[Tuple[Any, Any]]]:
    """
    Hopcroft-Tarjan DFS algorithm to find all Articulation Points (Cut Vertices) and Bridges
    in an undirected graph.
    Returns:
        (articulation_points, bridges)
        articulation_points: Set of vertices whose removal increases connected components.
        bridges: List of edges (u, v) whose removal disconnects the graph.
    Time: O(V + E), Space: O(V).
    """
    if graph.is_directed:
        raise ValueError("Articulation points and bridges are defined for undirected graphs.")

    discovery: Dict[Any, int] = {}
    lowlink: Dict[Any, int] = {}
    parent: Dict[Any, Optional[Any]] = {}
    ap: Set[Any] = set()
    bridges: List[Tuple[Any, Any]] = []
    timer = 0

    def dfs(u: Any) -> None:
        nonlocal timer
        timer += 1
        discovery[u] = lowlink[u] = timer
        children = 0

        for v in graph.neighbors(u):
            if v == parent[u]:
                continue
            if v in discovery:
                # Back-edge
                lowlink[u] = min(lowlink[u], discovery[v])
            else:
                # Tree-edge
                parent[v] = u
                children += 1
                dfs(v)
                lowlink[u] = min(lowlink[u], lowlink[v])

                # Condition 1 for Articulation Point: Non-root vertex with lowlink[v] >= discovery[u]
                if parent[u] is not None and lowlink[v] >= discovery[u]:
                    ap.add(u)

                # Bridge condition: lowlink[v] > discovery[u]
                if lowlink[v] > discovery[u]:
                    bridges.append((u, v))

        # Condition 2 for Articulation Point: Root of DFS tree with >= 2 children
        if parent[u] is None and children >= 2:
            ap.add(u)

    for node in graph.vertices():
        if node not in discovery:
            parent[node] = None
            dfs(node)

    return ap, bridges


# =============================================================================
# 7. Shortest Paths: Dijkstra & Bellman-Ford
# =============================================================================


def dijkstra(graph: Graph, start: Any) -> Tuple[Dict[Any, float], Dict[Any, Optional[Any]]]:
    """
    Dijkstra's Single-Source Shortest Paths algorithm using a binary min-heap.
    Requires all edge weights to be non-negative (w >= 0).
    Returns:
        (distances, parents)
        distances: dict mapping vertex -> minimum path weight from start.
        parents: dict mapping vertex -> predecessor along optimal path.
    Time: O((V + E) log V), Space: O(V).
    """
    if not graph.has_vertex(start):
        raise KeyError(f"Start vertex {start} not in graph.")

    distances: Dict[Any, float] = {v: math.inf for v in graph.vertices()}
    parents: Dict[Any, Optional[Any]] = {v: None for v in graph.vertices()}
    distances[start] = 0.0

    # Heap contains tuples: (distance, vertex)
    pq: List[Tuple[float, Any]] = [(0.0, start)]
    visited: Set[Any] = set()

    while pq:
        d, u = heapq.heappop(pq)
        if u in visited:
            continue
        visited.add(u)

        for v, weight in graph.neighbors(u).items():
            if weight < 0:
                raise ValueError("Dijkstra does not support negative edge weights.")
            new_dist = d + weight
            if new_dist < distances[v]:
                distances[v] = new_dist
                parents[v] = u
                heapq.heappush(pq, (new_dist, v))

    return distances, parents


def bellman_ford(
    graph: Graph, start: Any
) -> Tuple[Dict[Any, float], Dict[Any, Optional[Any]], bool]:
    """
    Bellman-Ford Single-Source Shortest Paths algorithm.
    Supports negative edge weights and detects negative weight cycles reachable from start.
    Returns:
        (distances, parents, has_negative_cycle)
        If has_negative_cycle is True, at least one negative-weight cycle is reachable.
    Time: O(V * E), Space: O(V).
    """
    if not graph.has_vertex(start):
        raise KeyError(f"Start vertex {start} not in graph.")

    distances: Dict[Any, float] = {v: math.inf for v in graph.vertices()}
    parents: Dict[Any, Optional[Any]] = {v: None for v in graph.vertices()}
    distances[start] = 0.0

    vertices = graph.vertices()
    num_v = len(vertices)
    edges = graph.edges()

    # Relax edges up to |V| - 1 times
    for _ in range(num_v - 1):
        updated = False
        for u, v, w in edges:
            if distances[u] != math.inf and distances[u] + w < distances[v]:
                distances[v] = distances[u] + w
                parents[v] = u
                updated = True
        if not updated:
            break

    # Check for negative-weight cycles
    has_negative_cycle = False
    for u, v, w in edges:
        if distances[u] != math.inf and distances[u] + w < distances[v]:
            has_negative_cycle = True
            break

    return distances, parents, has_negative_cycle


# =============================================================================
# 8. Minimum Spanning Trees: Prim & Kruskal
# =============================================================================


def prim_mst(graph: Graph) -> Tuple[List[Tuple[Any, Any, float]], float]:
    """
    Prim's Minimum Spanning Tree algorithm for connected undirected graphs.
    Returns:
        (mst_edges, total_weight)
        mst_edges: list of (u, v, weight) forming the MST.
    Time: O(E log V), Space: O(V + E).
    """
    if graph.is_directed:
        raise ValueError("MST algorithms are defined for undirected graphs.")
    if len(graph) == 0:
        return [], 0.0

    vertices = graph.vertices()
    start = vertices[0]

    mst_edges: List[Tuple[Any, Any, float]] = []
    total_weight = 0.0
    visited: Set[Any] = {start}

    # Priority queue stores (weight, u, v) where u in visited and v not in visited
    pq: List[Tuple[float, Any, Any]] = []
    for neighbor, weight in graph.neighbors(start).items():
        heapq.heappush(pq, (weight, start, neighbor))

    while pq and len(visited) < len(graph):
        weight, u, v = heapq.heappop(pq)
        if v in visited:
            continue

        visited.add(v)
        mst_edges.append((u, v, weight))
        total_weight += weight

        for next_neighbor, next_weight in graph.neighbors(v).items():
            if next_neighbor not in visited:
                heapq.heappush(pq, (next_weight, v, next_neighbor))

    if len(visited) < len(graph):
        raise ValueError("Graph is not connected; MST does not span all vertices.")

    return mst_edges, total_weight


class _DisjointSetForest:
    """Internal Union-Find with rank and path compression for Kruskal's algorithm."""

    def __init__(self, elements: List[Any]) -> None:
        self.parent: Dict[Any, Any] = {x: x for x in elements}
        self.rank: Dict[Any, int] = {x: 0 for x in elements}

    def find(self, x: Any) -> Any:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: Any, y: Any) -> bool:
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x == root_y:
            return False
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1
        return True


def kruskal_mst(graph: Graph) -> Tuple[List[Tuple[Any, Any, float]], float]:
    """
    Kruskal's Minimum Spanning Tree algorithm for connected undirected graphs.
    Returns:
        (mst_edges, total_weight)
    Time: O(E log E) = O(E log V), Space: O(V + E).
    """
    if graph.is_directed:
        raise ValueError("MST algorithms are defined for undirected graphs.")
    if len(graph) == 0:
        return [], 0.0

    edges = graph.edges()
    edges.sort(key=lambda e: e[2])

    dsu = _DisjointSetForest(graph.vertices())
    mst_edges: List[Tuple[Any, Any, float]] = []
    total_weight = 0.0

    for u, v, weight in edges:
        if dsu.union(u, v):
            mst_edges.append((u, v, weight))
            total_weight += weight
            if len(mst_edges) == len(graph) - 1:
                break

    if len(mst_edges) != len(graph) - 1 and len(graph) > 1:
        raise ValueError("Graph is not connected; spanning tree cannot be formed.")

    return mst_edges, total_weight


# =============================================================================
# Self-Test Verification Suite
# =============================================================================


def _run_self_tests() -> None:
    print("[*] Running Graph Algorithms test suite...")

    # Test 1: Graph creation and basic operations
    g = Graph(directed=False)
    for v in ["A", "B", "C", "D"]:
        g.add_vertex(v)
    g.add_edge("A", "B", 1.0)
    g.add_edge("B", "C", 2.0)
    g.add_edge("C", "D", 1.5)
    g.add_edge("D", "A", 3.0)
    assert len(g) == 4
    assert g.has_edge("A", "B") and g.has_edge("B", "A")
    assert g.get_weight("B", "C") == 2.0

    # Test 2: BFS shortest paths
    dists, parents = bfs(g, "A")
    assert dists["A"] == 0
    assert dists["B"] == 1
    assert dists["C"] == 2
    assert dists["D"] == 1

    # Test 3: Bipartiteness
    # g is a 4-cycle (C4), which is bipartite!
    is_bip, color, odd_cycle = is_bipartite(g)
    assert is_bip is True
    assert color is not None
    assert color["A"] != color["B"]
    assert color["B"] != color["C"]
    assert color["C"] != color["D"]
    assert color["D"] != color["A"]

    # Add diagonal edge (A, C) to make triangle (odd cycle)
    g.add_edge("A", "C", 1.0)
    is_bip, color, odd_cycle = is_bipartite(g)
    assert is_bip is False
    assert odd_cycle is not None
    assert len(odd_cycle) % 2 == 0  # e.g., A -> B -> C -> A has length 4 with first == last (3 edges)

    # Test 4: Cycle detection
    # Directed graph with cycle
    dg = Graph(directed=True)
    dg.add_edge(1, 2)
    dg.add_edge(2, 3)
    dg.add_edge(3, 1)
    cycle = dfs_cycle_detection(dg)
    assert cycle is not None
    assert cycle[0] == cycle[-1]

    # Directed DAG
    dag = Graph(directed=True)
    dag.add_edge(1, 2)
    dag.add_edge(1, 3)
    dag.add_edge(2, 4)
    dag.add_edge(3, 4)
    assert dfs_cycle_detection(dag) is None

    # Test 5: Kahn's Topological Sort
    topo = topological_sort_kahn(dag)
    assert topo is not None
    assert topo.index(1) < topo.index(2)
    assert topo.index(1) < topo.index(3)
    assert topo.index(2) < topo.index(4)
    assert topo.index(3) < topo.index(4)

    # Test 6: Tarjan's SCC
    scc_graph = Graph(directed=True)
    # Component 1: {1, 2, 3}
    scc_graph.add_edge(1, 2)
    scc_graph.add_edge(2, 3)
    scc_graph.add_edge(3, 1)
    # Edge to component 2
    scc_graph.add_edge(2, 4)
    # Component 2: {4, 5}
    scc_graph.add_edge(4, 5)
    scc_graph.add_edge(5, 4)

    sccs = tarjan_scc(scc_graph)
    scc_sets = [set(c) for c in sccs]
    assert len(sccs) == 2
    assert {1, 2, 3} in scc_sets
    assert {4, 5} in scc_sets

    # Test 7: Articulation Points & Bridges
    # Bridge graph: (1-2), (2-3), (3-4), (4-5), (4-6), (5-6)
    bg = Graph(directed=False)
    bg.add_edge(1, 2)
    bg.add_edge(2, 3)
    bg.add_edge(3, 4)
    bg.add_edge(4, 5)
    bg.add_edge(4, 6)
    bg.add_edge(5, 6)
    aps, bridges = articulation_points_and_bridges(bg)
    assert 2 in aps and 3 in aps and 4 in aps
    # Bridges are (1, 2), (2, 3), (3, 4)
    bridge_set = {tuple(sorted(e)) for e in bridges}
    assert (1, 2) in bridge_set
    assert (2, 3) in bridge_set
    assert (3, 4) in bridge_set
    assert (4, 5) not in bridge_set

    # Test 8: Dijkstra
    wg = Graph(directed=True)
    wg.add_edge("S", "A", 4.0)
    wg.add_edge("S", "B", 2.0)
    wg.add_edge("B", "A", 1.0)
    wg.add_edge("A", "C", 5.0)
    wg.add_edge("B", "C", 8.0)
    wg.add_edge("B", "D", 10.0)
    wg.add_edge("C", "D", 2.0)
    dists, p = dijkstra(wg, "S")
    assert dists["S"] == 0.0
    assert dists["B"] == 2.0
    assert dists["A"] == 3.0  # S -> B -> A is 2 + 1 = 3 < 4
    assert dists["C"] == 8.0  # S -> B -> A -> C is 3 + 5 = 8
    assert dists["D"] == 10.0  # S -> B -> A -> C -> D is 8 + 2 = 10

    # Test 9: Bellman-Ford (with negative weights)
    bfg = Graph(directed=True)
    bfg.add_edge("A", "B", 1.0)
    bfg.add_edge("B", "C", -3.0)
    bfg.add_edge("C", "D", 2.0)
    bf_dists, _, has_neg = bellman_ford(bfg, "A")
    assert not has_neg
    assert bf_dists["C"] == -2.0
    assert bf_dists["D"] == 0.0

    # Add negative cycle
    bfg.add_edge("D", "B", -1.0)  # Cycle B->C->D->B has weight -3 + 2 - 1 = -2
    _, _, has_neg = bellman_ford(bfg, "A")
    assert has_neg is True

    # Test 10: Prim and Kruskal MST
    mst_g = Graph(directed=False)
    mst_g.add_edge("A", "B", 4.0)
    mst_g.add_edge("A", "H", 8.0)
    mst_g.add_edge("B", "C", 8.0)
    mst_g.add_edge("B", "H", 11.0)
    mst_g.add_edge("C", "D", 7.0)
    mst_g.add_edge("C", "I", 2.0)
    mst_g.add_edge("C", "F", 4.0)
    mst_g.add_edge("D", "E", 9.0)
    mst_g.add_edge("D", "F", 14.0)
    mst_g.add_edge("E", "F", 10.0)
    mst_g.add_edge("F", "G", 2.0)
    mst_g.add_edge("G", "I", 6.0)
    mst_g.add_edge("G", "H", 1.0)
    mst_g.add_edge("H", "I", 7.0)

    prim_edges, prim_wt = prim_mst(mst_g)
    kruskal_edges, kruskal_wt = kruskal_mst(mst_g)
    assert prim_wt == 37.0
    assert kruskal_wt == 37.0
    assert len(prim_edges) == len(mst_g) - 1
    assert len(kruskal_edges) == len(mst_g) - 1

    print("[+] All Graph Algorithms self-tests passed successfully!")


if __name__ == "__main__":
    _run_self_tests()
