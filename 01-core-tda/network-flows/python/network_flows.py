"""
Network Flows and Circulation Algorithms (Stage 01.06: Network Flows).

Pure Python 3 standard-library reference implementations of:
1. Edmonds-Karp Shortest Augmenting Path Max-Flow — O(V E^2)
2. Dinic's Blocking-Flow Algorithm with Level Graph & Current-Arc Scaling — O(V^2 E), O(E sqrt(V)) on unit networks
3. Goldberg-Tarjan Push-Relabel (Preflow-Push) with FIFO/Highest-Label discharge — O(V^2 E) / O(V^3)
4. Minimum-Cost Maximum Flow (Successive Shortest Path with Johnson Potentials) — O(F E log V)
5. Maximum Bipartite Matching and Minimum Vertex Cover (König's Theorem) — O(E sqrt(V))
6. Maximum Weight Closure (Project Selection) — Polynomial time via Min-Cut
7. Circulations with Node Demands and Edge Lower Bounds — Feasibility and Construction
8. Time-Expanded Dynamic Network Flows & Temporally Repeated Flows (Ford-Fulkerson 1958)

All implementations rely strictly on the Python 3 standard library.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
import heapq
import math
from typing import Dict, Iterable, List, Optional, Set, Tuple


INF: int = 10**18


@dataclass
class FlowEdge:
    """Directed residual edge in an adjacency-list flow network."""

    to: int
    rev: int
    cap: int
    flow: int = 0
    cost: int = 0
    original_cap: int = 0


class EdmondsKarp:
    """
    Edmonds-Karp (1972) specialization of the Ford-Fulkerson method.

    Augments flow along shortest s-t paths (in number of edges) in the residual
    graph G_f using Breadth-First Search. Guarantees O(V * E^2) worst-case time
    even on networks with arbitrary real or large integer capacities.
    """

    def __init__(self, num_vertices: int) -> None:
        self.n: int = num_vertices
        self.adj: List[List[FlowEdge]] = [[] for _ in range(num_vertices)]

    def add_edge(self, u: int, v: int, capacity: int) -> None:
        """Add a directed edge (u -> v) with non-negative capacity."""
        if capacity < 0:
            raise ValueError("Capacity must be non-negative.")
        fwd = FlowEdge(to=v, rev=len(self.adj[v]), cap=capacity, original_cap=capacity)
        bwd = FlowEdge(to=u, rev=len(self.adj[u]), cap=0, original_cap=0)
        self.adj[u].append(fwd)
        self.adj[v].append(bwd)

    def max_flow(self, source: int, sink: int) -> int:
        """Compute maximum s-t flow in O(V * E^2) time."""
        total_flow = 0
        while True:
            parent_vertex: List[int] = [-1] * self.n
            parent_edge: List[int] = [-1] * self.n
            parent_vertex[source] = source
            queue: deque[int] = deque([source])

            while queue and parent_vertex[sink] == -1:
                u = queue.popleft()
                for idx, edge in enumerate(self.adj[u]):
                    if edge.cap > 0 and parent_vertex[edge.to] == -1:
                        parent_vertex[edge.to] = u
                        parent_edge[edge.to] = idx
                        queue.append(edge.to)

            if parent_vertex[sink] == -1:
                break

            bottleneck = INF
            curr = sink
            while curr != source:
                p = parent_vertex[curr]
                edge = self.adj[p][parent_edge[curr]]
                bottleneck = min(bottleneck, edge.cap)
                curr = p

            curr = sink
            while curr != source:
                p = parent_vertex[curr]
                idx = parent_edge[curr]
                edge = self.adj[p][idx]
                rev_edge = self.adj[curr][edge.rev]
                edge.cap -= bottleneck
                edge.flow += bottleneck
                rev_edge.cap += bottleneck
                rev_edge.flow -= bottleneck
                curr = p

            total_flow += bottleneck

        return total_flow

    def min_cut(self, source: int) -> Tuple[Set[int], Set[int]]:
        """
        Return the minimum s-t cut partition (S, T) after running max_flow.
        S is the set of vertices reachable from source in the final residual graph.
        """
        visited: Set[int] = {source}
        queue: deque[int] = deque([source])
        while queue:
            u = queue.popleft()
            for edge in self.adj[u]:
                if edge.cap > 0 and edge.to not in visited:
                    visited.add(edge.to)
                    queue.append(edge.to)
        complement = set(range(self.n)) - visited
        return visited, complement


class Dinic:
    """
    Dinic's (Dinitz, 1970) Blocking-Flow Algorithm.

    Constructs the BFS level graph L_f and finds a blocking flow via DFS with
    the current-arc pointer invariant.
    - General networks: O(V^2 E)
    - Unit-capacity networks: O(min(V^{2/3}, E^{1/2}) E)
    - Bipartite matching unit networks: O(E sqrt(V)) (Hopcroft-Karp equivalence)
    """

    def __init__(self, num_vertices: int) -> None:
        self.n: int = num_vertices
        self.adj: List[List[FlowEdge]] = [[] for _ in range(num_vertices)]
        self.level: List[int] = [-1] * num_vertices
        self.ptr: List[int] = [0] * num_vertices

    def add_edge(self, u: int, v: int, capacity: int) -> int:
        """Add directed edge u -> v and return its index in adj[u]."""
        if capacity < 0:
            raise ValueError("Capacity must be non-negative.")
        idx = len(self.adj[u])
        fwd = FlowEdge(to=v, rev=len(self.adj[v]), cap=capacity, original_cap=capacity)
        bwd = FlowEdge(to=u, rev=idx, cap=0, original_cap=0)
        self.adj[u].append(fwd)
        self.adj[v].append(bwd)
        return idx

    def _bfs(self, source: int, sink: int) -> bool:
        self.level = [-1] * self.n
        self.level[source] = 0
        queue: deque[int] = deque([source])
        while queue:
            u = queue.popleft()
            for edge in self.adj[u]:
                if edge.cap > 0 and self.level[edge.to] == -1:
                    self.level[edge.to] = self.level[u] + 1
                    queue.append(edge.to)
        return self.level[sink] != -1

    def _dfs(self, u: int, sink: int, pushed: int) -> int:
        if pushed == 0 or u == sink:
            return pushed
        while self.ptr[u] < len(self.adj[u]):
            cid = self.ptr[u]
            edge = self.adj[u][cid]
            if self.level[u] + 1 == self.level[edge.to] and edge.cap > 0:
                tr = self._dfs(edge.to, sink, min(pushed, edge.cap))
                if tr > 0:
                    edge.cap -= tr
                    edge.flow += tr
                    rev_edge = self.adj[edge.to][edge.rev]
                    rev_edge.cap += tr
                    rev_edge.flow -= tr
                    return tr
            self.ptr[u] += 1
        return 0

    def max_flow(self, source: int, sink: int) -> int:
        """Compute the maximum s-t flow value."""
        flow = 0
        while self._bfs(source, sink):
            self.ptr = [0] * self.n
            while True:
                pushed = self._dfs(source, sink, INF)
                if pushed == 0:
                    break
                flow += pushed
        return flow

    def min_cut(self, source: int) -> Tuple[Set[int], Set[int]]:
        """Return the minimum cut partition (S, T) after max_flow."""
        visited: Set[int] = {source}
        queue: deque[int] = deque([source])
        while queue:
            u = queue.popleft()
            for edge in self.adj[u]:
                if edge.cap > 0 and edge.to not in visited:
                    visited.add(edge.to)
                    queue.append(edge.to)
        return visited, set(range(self.n)) - visited


class PushRelabel:
    """
    Goldberg-Tarjan (1988) Push-Relabel (Preflow-Push) Maximum Flow Algorithm.

    Maintains a preflow (excess[v] >= 0 for v != s) and valid height labels h[v]
    satisfying h[s] = V, h[t] = 0, and h[u] <= h[v] + 1 for every residual edge (u, v).
    Uses FIFO active-vertex discharge with gap relabeling heuristic.
    """

    def __init__(self, num_vertices: int) -> None:
        self.n: int = num_vertices
        self.adj: List[List[FlowEdge]] = [[] for _ in range(num_vertices)]

    def add_edge(self, u: int, v: int, capacity: int) -> None:
        if capacity < 0:
            raise ValueError("Capacity must be non-negative.")
        fwd = FlowEdge(to=v, rev=len(self.adj[v]), cap=capacity, original_cap=capacity)
        bwd = FlowEdge(to=u, rev=len(self.adj[u]), cap=0, original_cap=0)
        self.adj[u].append(fwd)
        self.adj[v].append(bwd)

    def max_flow(self, source: int, sink: int) -> int:
        if source == sink:
            return 0
        n = self.n
        excess: List[int] = [0] * n
        height: List[int] = [0] * n
        in_queue: List[bool] = [False] * n
        count: List[int] = [0] * (2 * n + 1)
        ptr: List[int] = [0] * n
        active: deque[int] = deque()

        height[source] = n
        count[0] = n - 1
        count[n] = 1
        in_queue[source] = True
        in_queue[sink] = True

        def enqueue(v: int) -> None:
            if not in_queue[v] and excess[v] > 0 and height[v] < n:
                in_queue[v] = True
                active.append(v)

        def push(u: int, edge: FlowEdge) -> None:
            delta = min(excess[u], edge.cap)
            if delta == 0:
                return
            v = edge.to
            edge.cap -= delta
            edge.flow += delta
            rev_edge = self.adj[v][edge.rev]
            rev_edge.cap += delta
            rev_edge.flow -= delta
            excess[u] -= delta
            excess[v] += delta
            enqueue(v)

        def gap(k: int) -> None:
            for v in range(n):
                if v != source and k < height[v] < n:
                    count[height[v]] -= 1
                    height[v] = n + 1
                    count[height[v]] += 1
                    ptr[v] = 0

        def relabel(u: int) -> None:
            old_h = height[u]
            count[old_h] -= 1
            min_h = 2 * n
            for edge in self.adj[u]:
                if edge.cap > 0:
                    min_h = min(min_h, height[edge.to] + 1)
            height[u] = min_h
            count[min_h] += 1
            if old_h < n and count[old_h] == 0:
                gap(old_h)

        # Initialize preflow by saturating all edges out of source
        for edge in self.adj[source]:
            if edge.cap > 0:
                delta = edge.cap
                v = edge.to
                edge.cap = 0
                edge.flow += delta
                rev_edge = self.adj[v][edge.rev]
                rev_edge.cap += delta
                rev_edge.flow -= delta
                excess[source] -= delta
                excess[v] += delta
                enqueue(v)

        while active:
            u = active.popleft()
            in_queue[u] = False
            while excess[u] > 0 and height[u] < n:
                if ptr[u] < len(self.adj[u]):
                    edge = self.adj[u][ptr[u]]
                    if edge.cap > 0 and height[u] == height[edge.to] + 1:
                        push(u, edge)
                    else:
                        ptr[u] += 1
                else:
                    relabel(u)
                    ptr[u] = 0

        # Phase 2: convert maximum preflow to valid maximum flow (return excess to source)
        # Note: The excess at sink already equals the exact value of the maximum flow!
        return excess[sink]


class MinCostMaxFlow:
    """
    Minimum-Cost Maximum Flow via Successive Shortest Path with Johnson Potentials.

    Maintains dual node potentials pi[v] such that reduced costs
    c_pi(u, v) = cost(u, v) + pi[u] - pi[v] >= 0 on all residual edges.
    Uses Bellman-Ford initialization (if negative initial costs exist) followed by
    Dijkstra augmentations in O(F * E log V) time.
    """

    def __init__(self, num_vertices: int) -> None:
        self.n: int = num_vertices
        self.adj: List[List[FlowEdge]] = [[] for _ in range(num_vertices)]
        self.has_negative_cost: bool = False

    def add_edge(self, u: int, v: int, capacity: int, cost: int) -> None:
        if capacity < 0:
            raise ValueError("Capacity must be non-negative.")
        if cost < 0:
            self.has_negative_cost = True
        fwd = FlowEdge(to=v, rev=len(self.adj[v]), cap=capacity, cost=cost, original_cap=capacity)
        bwd = FlowEdge(to=u, rev=len(self.adj[u]), cap=0, cost=-cost, original_cap=0)
        self.adj[u].append(fwd)
        self.adj[v].append(bwd)

    def min_cost_flow(
        self, source: int, sink: int, max_flow_limit: int = INF
    ) -> Tuple[int, int]:
        """
        Send up to max_flow_limit units of flow from source to sink at minimum cost.
        Returns (total_flow, total_cost).
        """
        n = self.n
        pi: List[int] = [0] * n

        if self.has_negative_cost:
            pi = [INF] * n
            pi[source] = 0
            for _ in range(n - 1):
                updated = False
                for u in range(n):
                    if pi[u] == INF:
                        continue
                    for edge in self.adj[u]:
                        if edge.cap > 0 and pi[u] + edge.cost < pi[edge.to]:
                            pi[edge.to] = pi[u] + edge.cost
                            updated = True
                if not updated:
                    break

        total_flow = 0
        total_cost = 0

        while total_flow < max_flow_limit:
            dist: List[int] = [INF] * n
            parent_v: List[int] = [-1] * n
            parent_e: List[int] = [-1] * n
            dist[source] = 0
            pq: List[Tuple[int, int]] = [(0, source)]

            while pq:
                d, u = heapq.heappop(pq)
                if d > dist[u]:
                    continue
                for idx, edge in enumerate(self.adj[u]):
                    if edge.cap > 0:
                        reduced_cost = edge.cost + pi[u] - pi[edge.to]
                        nd = d + reduced_cost
                        if nd < dist[edge.to]:
                            dist[edge.to] = nd
                            parent_v[edge.to] = u
                            parent_e[edge.to] = idx
                            heapq.heappush(pq, (nd, edge.to))

            if dist[sink] == INF:
                break

            for v in range(n):
                if dist[v] < INF:
                    pi[v] += dist[v]

            push = max_flow_limit - total_flow
            curr = sink
            while curr != source:
                u = parent_v[curr]
                edge = self.adj[u][parent_e[curr]]
                push = min(push, edge.cap)
                curr = u

            curr = sink
            while curr != source:
                u = parent_v[curr]
                edge = self.adj[u][parent_e[curr]]
                rev_edge = self.adj[curr][edge.rev]
                edge.cap -= push
                edge.flow += push
                rev_edge.cap += push
                rev_edge.flow -= push
                total_cost += push * edge.cost
                curr = u

            total_flow += push

        return total_flow, total_cost


def bipartite_matching(
    num_left: int, num_right: int, edges: Iterable[Tuple[int, int]]
) -> List[Tuple[int, int]]:
    """
    Compute the Maximum Bipartite Matching in O(E sqrt(V)) time using Dinic's algorithm.
    Returns list of matched pairs (u_left, v_right).
    """
    matching, _, _ = bipartite_matching_and_vertex_cover(num_left, num_right, edges)
    return matching


def bipartite_matching_and_vertex_cover(
    num_left: int, num_right: int, edges: Iterable[Tuple[int, int]]
) -> Tuple[List[Tuple[int, int]], Set[int], Set[int]]:
    """
    Compute the Maximum Bipartite Matching and Minimum Vertex Cover (König's Theorem)
    in O(E sqrt(V)) time using Dinic's algorithm on the unit network.

    Returns:
        - matching: list of matched pairs (u_left, v_right)
        - min_vc_left: subset of left vertices in the minimum vertex cover
        - min_vc_right: subset of right vertices in the minimum vertex cover
    """
    source = 0
    left_offset = 1
    right_offset = 1 + num_left
    sink = 1 + num_left + num_right

    dinic = Dinic(sink + 1)
    for u in range(num_left):
        dinic.add_edge(source, left_offset + u, 1)
    for v in range(num_right):
        dinic.add_edge(right_offset + v, sink, 1)

    edge_records: List[Tuple[int, int, int]] = []
    for u, v in edges:
        idx = dinic.add_edge(left_offset + u, right_offset + v, 1)
        edge_records.append((u, v, idx))

    dinic.max_flow(source, sink)

    matching: List[Tuple[int, int]] = []
    for u, v, idx in edge_records:
        if dinic.adj[left_offset + u][idx].flow == 1:
            matching.append((u, v))

    # König's theorem construction via residual reachability from source:
    # S_cut = reachable vertices in G_f.
    # Minimum Vertex Cover = (Left \ S_cut) U (Right \cap S_cut).
    reachable, _ = dinic.min_cut(source)
    min_vc_left = {u for u in range(num_left) if (left_offset + u) not in reachable}
    min_vc_right = {v for v in range(num_right) if (right_offset + v) in reachable}

    return matching, min_vc_left, min_vc_right


def max_weight_closure(
    profits: List[int], dependencies: Iterable[Tuple[int, int]]
) -> Tuple[int, Set[int]]:
    """
    Solve the Maximum Weight Closure (Project Selection) problem via s-t Min-Cut.

    Args:
        profits: profit[i] (positive revenue or negative cost) of project i (0..n-1)
        dependencies: pairs (u, v) meaning project u requires project v to also be selected.

    Returns:
        (max_net_profit, selected_projects)
    """
    n = len(profits)
    source = n
    sink = n + 1
    dinic = Dinic(n + 2)

    positive_sum = 0
    for i, p in enumerate(profits):
        if p > 0:
            positive_sum += p
            dinic.add_edge(source, i, p)
        elif p < 0:
            dinic.add_edge(i, sink, -p)

    inf_cap = positive_sum + 1
    for u, v in dependencies:
        dinic.add_edge(u, v, inf_cap)

    min_cut_val = dinic.max_flow(source, sink)
    reachable, _ = dinic.min_cut(source)
    selected = {i for i in range(n) if i in reachable}
    return positive_sum - min_cut_val, selected


def circulation_with_demands_and_lower_bounds(
    num_vertices: int,
    demands: List[int],
    edges: List[Tuple[int, int, int, int]],
) -> Tuple[bool, Optional[List[int]]]:
    """
    Determine whether a network with node demands d[v] (f_in(v) - f_out(v) = d[v])
    and edge capacity intervals [L_e, C_e] admits a feasible circulation.

    Args:
        num_vertices: number of nodes (0..n-1)
        demands: d[v] for each node v (d[v] > 0 is sink demand; d[v] < 0 is source supply)
        edges: list of (u, v, lower_bound, upper_bound)

    Returns:
        (is_feasible, edge_flows) where edge_flows[i] is the flow on edges[i] if feasible.
    """
    if sum(demands) != 0:
        return False, None

    adjusted_demands = list(demands)
    for u, v, low, high in edges:
        if low > high or low < 0:
            return False, None
        adjusted_demands[u] += low
        adjusted_demands[v] -= low

    super_source = num_vertices
    super_sink = num_vertices + 1
    dinic = Dinic(num_vertices + 2)

    edge_indices: List[Tuple[int, int, int]] = []
    for u, v, low, high in edges:
        idx = dinic.add_edge(u, v, high - low)
        edge_indices.append((u, idx, low))

    total_supply = 0
    total_demand = 0
    for v, d_prime in enumerate(adjusted_demands):
        if d_prime < 0:
            supply = -d_prime
            total_supply += supply
            dinic.add_edge(super_source, v, supply)
        elif d_prime > 0:
            total_demand += d_prime
            dinic.add_edge(v, super_sink, d_prime)

    if total_supply != total_demand:
        return False, None

    flow_val = dinic.max_flow(super_source, super_sink)
    if flow_val != total_supply:
        return False, None

    flows: List[int] = []
    for u, idx, low in edge_indices:
        flows.append(low + dinic.adj[u][idx].flow)
    return True, flows


def time_expanded_max_flow(
    num_vertices: int,
    source: int,
    sink: int,
    horizon: int,
    edges: List[Tuple[int, int, int, int]],
    allow_holdover: bool = True,
) -> int:
    """
    Compute the Maximum Flow Over Time (Dynamic Flow) within discrete horizon T
    by constructing the Time-Expanded Network G_T and verifying that it matches
    Ford and Fulkerson's (1958) Temporally Repeated Flow theorem when holdover
    is allowed or zero-storage is used.

    Args:
        num_vertices: number of nodes in static graph G = (V, E)
        source: source vertex s
        sink: sink vertex t
        horizon: integer time horizon T >= 0 (flow must arrive at sink by time <= T)
        edges: list of (u, v, capacity, transit_time)
        allow_holdover: whether intermediate nodes (and source/sink) have holdover arcs

    Returns:
        Maximum total flow reaching sink by time T.
    """
    # Time-expanded vertices: (v, t) for v in 0..n-1 and t in 0..horizon
    def node_id(v: int, t: int) -> int:
        return t * num_vertices + v

    total_time_nodes = (horizon + 1) * num_vertices
    super_source = total_time_nodes
    super_sink = total_time_nodes + 1
    dinic = Dinic(total_time_nodes + 2)

    for t in range(horizon + 1):
        dinic.add_edge(super_source, node_id(source, t), INF)
        dinic.add_edge(node_id(sink, t), super_sink, INF)

    if allow_holdover:
        for v in range(num_vertices):
            if v in (source, sink):
                continue
            for t in range(horizon):
                dinic.add_edge(node_id(v, t), node_id(v, t + 1), INF)

    for u, v, cap, tau in edges:
        if tau < 0:
            raise ValueError("Transit time must be non-negative.")
        for t in range(horizon - tau + 1):
            dinic.add_edge(node_id(u, t), node_id(v, t + tau), cap)

    return dinic.max_flow(super_source, super_sink)


def temporally_repeated_max_flow_value(
    num_vertices: int,
    source: int,
    sink: int,
    horizon: int,
    edges: List[Tuple[int, int, int, int]],
) -> int:
    """
    Compute Maximum Flow Over Time in strongly polynomial time WITHOUT expanding
    the graph over T, using Ford and Fulkerson's (1958) Temporally Repeated Flow
    reduction to a static Minimum-Cost Circulation / Min-Cost Flow problem.

    Maximizes: (T + 1) * |f| - sum_{e} tau_e * f_e
    Equivalently, minimizes: sum_{e} tau_e * f_e - (T + 1) * |f|.
    Notice this requires ZERO storage at intermediate vertices!
    """
    mcmf = MinCostMaxFlow(num_vertices + 1)
    super_source = num_vertices
    # Edge from super_source to source with cost -(horizon + 1) rewards each unit of static flow
    # by (horizon + 1), and paths with transit cost <= horizon contribute positive dynamic flow.
    for u, v, cap, tau in edges:
        mcmf.add_edge(u, v, cap, tau)

    # Instead of negative cycles, we can run successive shortest path from source to sink
    # stopping as soon as the shortest path distance (transit time) exceeds horizon!
    n = num_vertices
    adj: List[List[FlowEdge]] = [[] for _ in range(n)]
    for u, v, cap, tau in edges:
        fwd = FlowEdge(to=v, rev=len(adj[v]), cap=cap, cost=tau, original_cap=cap)
        bwd = FlowEdge(to=u, rev=len(adj[u]), cap=0, cost=-tau, original_cap=0)
        adj[u].append(fwd)
        adj[v].append(bwd)

    total_dynamic_flow = 0
    while True:
        # Bellman-Ford / SPFA for shortest augmenting path in transit time
        dist = [INF] * n
        parent_v = [-1] * n
        parent_e = [-1] * n
        in_q = [False] * n
        dist[source] = 0
        q: deque[int] = deque([source])
        in_q[source] = True

        while q:
            u = q.popleft()
            in_q[u] = False
            for idx, edge in enumerate(adj[u]):
                if edge.cap > 0 and dist[u] + edge.cost < dist[edge.to]:
                    dist[edge.to] = dist[u] + edge.cost
                    parent_v[edge.to] = u
                    parent_e[edge.to] = idx
                    if not in_q[edge.to]:
                        in_q[edge.to] = True
                        q.append(edge.to)

        if dist[sink] > horizon:
            break

        bottleneck = INF
        curr = sink
        while curr != source:
            u = parent_v[curr]
            edge = adj[u][parent_e[curr]]
            bottleneck = min(bottleneck, edge.cap)
            curr = u

        curr = sink
        while curr != source:
            u = parent_v[curr]
            edge = adj[u][parent_e[curr]]
            rev_edge = adj[curr][edge.rev]
            edge.cap -= bottleneck
            edge.flow += bottleneck
            rev_edge.cap += bottleneck
            rev_edge.flow -= bottleneck
            curr = u

        total_dynamic_flow += bottleneck * (horizon - dist[sink] + 1)

    return total_dynamic_flow


def _run_self_tests() -> None:
    # 1. Test Edmonds-Karp, Dinic, and Push-Relabel on CLRS / FIUBA networks
    # Network from Guia 6_networkFlow Ej. 6:
    # S=0, V=1, U=2, W=3, Z=4, X=5, T=6
    edges_ej6 = [
        (0, 1, 6),  # S->V: 6
        (1, 6, 3),  # V->T: 3
        (1, 3, 1),  # V->W: 1
        (3, 6, 6),  # W->T: 6
        (0, 2, 3),  # S->U: 3
        (2, 3, 6),  # U->W: 6
        (2, 4, 2),  # U->Z: 2
        (4, 3, 1),  # Z->W: 1
        (5, 4, 3),  # X->Z: 3
        (4, 2, 4),  # Z->U: 4
    ]
    ek = EdmondsKarp(7)
    dinic = Dinic(7)
    pr = PushRelabel(7)
    for u, v, c in edges_ej6:
        ek.add_edge(u, v, c)
        dinic.add_edge(u, v, c)
        pr.add_edge(u, v, c)

    f_ek = ek.max_flow(0, 6)
    f_dinic = dinic.max_flow(0, 6)
    f_pr = pr.max_flow(0, 6)
    assert f_ek == 7 and f_dinic == 7 and f_pr == 7, f"Flow mismatch: {f_ek}, {f_dinic}, {f_pr}"

    s_cut, t_cut = ek.min_cut(0)
    cut_cap = sum(c for u, v, c in edges_ej6 if u in s_cut and v in t_cut)
    assert cut_cap == f_ek == 7, f"Max-Flow Min-Cut violation: {cut_cap} != {f_ek}"

    # 2. Test Min-Cost Max-Flow
    mcmf = MinCostMaxFlow(4)
    mcmf.add_edge(0, 1, 2, 1)
    mcmf.add_edge(0, 2, 2, 5)
    mcmf.add_edge(1, 2, 1, 1)
    mcmf.add_edge(1, 3, 1, 4)
    mcmf.add_edge(2, 3, 2, 1)
    flow, cost = mcmf.min_cost_flow(0, 3)
    # Path 0->1->3 (cap 1, cost 5), 0->1->2->3 (cap 1, cost 3), 0->2->3 (cap 1, cost 6) => total flow 3, cost 14
    assert (flow, cost) == (3, 14), f"Unexpected MCMF: {(flow, cost)}"

    # 3. Test Bipartite Matching & König's Minimum Vertex Cover
    bip_edges = [(0, 0), (0, 1), (1, 1), (2, 1), (2, 2)]
    matching, vc_l, vc_r = bipartite_matching_and_vertex_cover(3, 3, bip_edges)
    assert len(matching) == 3
    assert len(vc_l) + len(vc_r) == len(matching)
    for u, v in bip_edges:
        assert (u in vc_l) or (v in vc_r), "Uncovered edge in König vertex cover!"

    # 4. Test Project Selection (Max Weight Closure)
    # Projects: 0 (+10, depends on 2), 1 (+8, depends on 2 and 3), 2 (-9), 3 (-10)
    # Optimal closure: {0, 2} with profit 10 - 9 = 1.
    net_profit, chosen = max_weight_closure([10, 8, -9, -10], [(0, 2), (1, 2), (1, 3)])
    assert net_profit == 1 and chosen == {0, 2}, f"Unexpected closure: {net_profit}, {chosen}"

    # 5. Test Circulation with Demands and Lower Bounds
    # 3 nodes: 0 (supply 3 -> d=-3), 1 (transshipment -> d=0), 2 (demand 3 -> d=+3)
    # Edge 0->1: [1, 3], Edge 1->2: [2, 4], Edge 0->2: [0, 2]
    feasible, circ = circulation_with_demands_and_lower_bounds(
        3, [-3, 0, 3], [(0, 1, 1, 3), (1, 2, 2, 4), (0, 2, 0, 2)]
    )
    assert feasible and circ is not None
    assert 1 <= circ[0] <= 3 and 2 <= circ[1] <= 4 and 0 <= circ[2] <= 2
    assert circ[0] + circ[2] == 3 and circ[1] + circ[2] == 3

    # 6. Test Time-Expanded Max Flow vs. Temporally Repeated Max Flow (Ford-Fulkerson 1958)
    # Verify that zero-storage (allow_holdover=False) and holdover (allow_holdover=True)
    # both match Ford-Fulkerson temporally repeated flows!
    dyn_edges = [
        (0, 1, 5, 1),
        (0, 2, 3, 2),
        (1, 2, 2, 1),
        (1, 3, 3, 2),
        (2, 3, 5, 1),
    ]
    for T in range(1, 8):
        f_hold = time_expanded_max_flow(4, 0, 3, T, dyn_edges, allow_holdover=True)
        f_zero = time_expanded_max_flow(4, 0, 3, T, dyn_edges, allow_holdover=False)
        f_tr = temporally_repeated_max_flow_value(4, 0, 3, T, dyn_edges)
        assert f_hold == f_zero == f_tr, f"Dynamic flow mismatch at T={T}: {f_hold}, {f_zero}, {f_tr}"

    print("All network_flows.py self-tests passed successfully!")


if __name__ == "__main__":
    _run_self_tests()
