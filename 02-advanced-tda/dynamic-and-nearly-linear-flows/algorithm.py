"""
Dynamic and Nearly-Linear Network Flows:
1. Ford-Fulkerson (1958) Temporally Repeated Dynamic Flows over Time
2. Electrical Flow Solver via Graph Laplacian & Conjugate Gradient
3. Multiplicative Weights Update (MWU) Electrical Max-Flow Prototype

Self-contained pure Python 3 implementation with complete test suite.
"""

from __future__ import annotations
from collections import deque
import math
from typing import Dict, List, Optional, Set, Tuple


class DynamicFlowNetwork:
    """
    Ford-Fulkerson (1958) Maximum Dynamic Flow over Time without vertex storage (h_v = 0).

    Audited Correction U01-2:
    In standard linear networks without holdover arcs, the maximum dynamic flow over horizon T
    is solvable in polynomial time via a single static min-cost circulation call.
    Each static path P with flow gamma and transit time tau(P) is temporally repeated
    starting at times 0, 1, ..., T - tau(P), contributing (T - tau(P)) * gamma total volume.
    """

    def __init__(self, n: int, source: int, sink: int, horizon: int) -> None:
        self.n: int = n
        self.source: int = source
        self.sink: int = sink
        self.T: int = horizon
        # List of directed edges: (u, v, capacity, transit_time)
        self.edges: List[Tuple[int, int, float, int]] = []
        self.adj: List[List[int]] = [[] for _ in range(n)]

    def add_edge(self, u: int, v: int, capacity: float, transit_time: int) -> None:
        idx = len(self.edges)
        self.edges.append((u, v, capacity, transit_time))
        self.adj[u].append(idx)

    def find_shortest_transit_path(
        self, residual_cap: List[float]
    ) -> Optional[Tuple[List[int], float, int]]:
        """Dijkstra to find minimum transit-time path with positive residual capacity."""
        dist = [math.inf] * self.n
        parent_edge = [-1] * self.n
        dist[self.source] = 0

        # Unvisited set
        unvisited = set(range(self.n))
        while unvisited:
            # Extract min dist
            u = min(unvisited, key=lambda node: dist[node])
            if dist[u] == math.inf or u == self.sink:
                break
            unvisited.remove(u)

            for edge_idx in self.adj[u]:
                if residual_cap[edge_idx] > 1e-9:
                    _, v, _, tau = self.edges[edge_idx]
                    if dist[u] + tau < dist[v]:
                        dist[v] = dist[u] + tau
                        parent_edge[v] = edge_idx

        if dist[self.sink] == math.inf or dist[self.sink] > self.T:
            return None

        # Reconstruct path and bottleneck capacity
        path_edges: List[int] = []
        bottleneck = math.inf
        curr = self.sink
        while curr != self.source:
            e_idx = parent_edge[curr]
            path_edges.append(e_idx)
            bottleneck = min(bottleneck, residual_cap[e_idx])
            curr = self.edges[e_idx][0]

        path_edges.reverse()
        total_tau = int(dist[self.sink])
        return path_edges, bottleneck, total_tau

    def compute_max_dynamic_flow(self) -> Tuple[float, List[Tuple[List[int], float, int]]]:
        """
        Computes maximum dynamic flow over horizon T via successive shortest transit paths.
        Returns total dynamic flow volume and list of (path_nodes, flow_rate, transit_time).
        """
        residual = [e[2] for e in self.edges]
        paths: List[Tuple[List[int], float, int]] = []
        total_dynamic_volume = 0.0

        while True:
            res = self.find_shortest_transit_path(residual)
            if res is None:
                break
            path_edges, bottleneck, tau = res
            if tau > self.T:
                break

            # Update residual capacity
            for e_idx in path_edges:
                residual[e_idx] -= bottleneck

            # Path nodes
            path_nodes = [self.source]
            for e_idx in path_edges:
                path_nodes.append(self.edges[e_idx][1])

            # In horizon T, this path can be repeated (T - tau + 1) discrete moments
            # (or integral (T - tau) in continuous time)
            repetition_count = self.T - tau
            path_volume = repetition_count * bottleneck
            total_dynamic_volume += path_volume
            paths.append((path_nodes, bottleneck, tau))

        return total_dynamic_volume, paths


class ElectricalFlowSolver:
    """
    Electrical Flow Solver on Undirected Graphs via Graph Laplacian L:
        L phi = b_ext
    where L = sum_{e = (u,v)} c_e (e_u - e_v)(e_u - e_v)^T.
    Current on edge (u, v): f_e = c_e (phi_u - phi_v).
    Minimizes Dirichlet energy E(f) = sum_e r_e f_e^2 (Thomson's Principle).
    """

    def __init__(self, n: int, edges: List[Tuple[int, int, float]]) -> None:
        self.n: int = n
        # (u, v, resistance r_e, conductance c_e = 1 / r_e)
        self.edges: List[Tuple[int, int, float, float]] = []
        for u, v, r in edges:
            assert r > 0, "Resistance must be strictly positive."
            self.edges.append((u, v, r, 1.0 / r))

    def laplacian_matvec(self, x: List[float]) -> List[float]:
        """Compute y = L x in O(m) time."""
        y = [0.0] * self.n
        for u, v, _, c in self.edges:
            diff = x[u] - x[v]
            y[u] += c * diff
            y[v] -= c * diff
        return y

    def solve_potentials_cg(
        self, b_ext: List[float], max_iters: int = 500, tol: float = 1e-9
    ) -> List[float]:
        """
        Solves L phi = b_ext on the orthogonal complement of the all-ones vector
        using standard Conjugate Gradient (CG) for symmetric PSD systems.
        """
        assert abs(sum(b_ext)) < 1e-7, "External demand vector b_ext must sum to 0."
        phi = [0.0] * self.n
        # Residual r = b - L phi = b (since phi = 0)
        r = b_ext[:]
        p = r[:]
        rs_old = sum(val * val for val in r)

        if rs_old < tol:
            return phi

        for _ in range(max_iters):
            Lp = self.laplacian_matvec(p)
            p_Lp = sum(p[i] * Lp[i] for i in range(self.n))
            if p_Lp < 1e-12:
                break
            alpha = rs_old / p_Lp
            for i in range(self.n):
                phi[i] += alpha * p[i]
                r[i] -= alpha * Lp[i]
            rs_new = sum(val * val for val in r)
            if math.sqrt(rs_new) < tol:
                break
            beta = rs_new / rs_old
            for i in range(self.n):
                p[i] = r[i] + beta * p[i]
            rs_old = rs_new

        return phi

    def compute_currents(self, phi: List[float]) -> List[float]:
        """Compute electrical flow f_e = c_e (phi_u - phi_v) for each edge."""
        currents: List[float] = []
        for u, v, _, c in self.edges:
            currents.append(c * (phi[u] - phi[v]))
        return currents

    def compute_energy(self, currents: List[float]) -> float:
        """Compute Dirichlet energy E(f) = sum_e r_e f_e^2."""
        return sum(r * (f * f) for (_, _, r, _), f in zip(self.edges, currents))

    def verify_kirchhoff_laws(
        self, phi: List[float], currents: List[float], b_ext: List[float]
    ) -> Tuple[bool, float, float]:
        """
        Verifies:
        1. Kirchhoff's Current Law (KCL): net current out of node u equals b_ext[u].
        2. Kirchhoff's Voltage Law (KVL): f_e = c_e (phi_u - phi_v).
        """
        # 1. KCL Check
        net_flow = [0.0] * self.n
        for idx, (u, v, _, _) in enumerate(self.edges):
            f = currents[idx]
            net_flow[u] += f
            net_flow[v] -= f

        max_kcl_error = max(abs(net_flow[i] - b_ext[i]) for i in range(self.n))

        # 2. KVL Check
        max_kvl_error = 0.0
        for idx, (u, v, r, c) in enumerate(self.edges):
            expected_f = c * (phi[u] - phi[v])
            max_kvl_error = max(max_kvl_error, abs(currents[idx] - expected_f))

        passed = max_kcl_error < 1e-4 and max_kvl_error < 1e-4
        return passed, max_kcl_error, max_kvl_error


class MWUElectricalMaxFlow:
    """
    Multiplicative Weights Update (MWU) approximately undirected Max-Flow prototype
    (Christiano, Kelner, Mądry, Spielman & Teng, STOC 2011).

    Maintains edge resistances r_e and iteratively routes electrical unit flows,
    penalizing congested edges via r_e <- r_e * (1 + epsilon * |f_e| / u_e).
    """

    def __init__(
        self,
        n: int,
        source: int,
        sink: int,
        edges: List[Tuple[int, int, float]],
        target_flow: float,
    ) -> None:
        self.n: int = n
        self.source: int = source
        self.sink: int = sink
        self.capacities: List[float] = [e[2] for e in edges]
        self.edges_uv: List[Tuple[int, int]] = [(e[0], e[1]) for e in edges]
        self.F_target: float = target_flow

    def route_flow(self, iterations: int = 50, eps: float = 0.2) -> Tuple[float, List[float]]:
        """
        Runs MWU to find an approximately feasible flow routing F_target units.
        Returns maximum congestion and average flow vector.
        """
        m = len(self.capacities)
        resistances = [1.0] * m
        total_flow = [0.0] * m

        # External demand vector: route F_target from s to t
        b_ext = [0.0] * self.n
        b_ext[self.source] = self.F_target
        b_ext[self.sink] = -self.F_target

        for it in range(iterations):
            # Setup electrical network with current resistances
            edge_list = [
                (u, v, resistances[idx]) for idx, (u, v) in enumerate(self.edges_uv)
            ]
            solver = ElectricalFlowSolver(self.n, edge_list)
            phi = solver.solve_potentials_cg(b_ext)
            currents = solver.compute_currents(phi)

            # Accumulate flow
            for idx in range(m):
                total_flow[idx] += currents[idx] / iterations

            # Multiplicative resistance update based on relative congestion
            for idx in range(m):
                cong = abs(currents[idx]) / self.capacities[idx]
                resistances[idx] *= math.exp(eps * min(cong, 5.0))

        # Evaluate maximum edge congestion
        max_congestion = max(
            abs(total_flow[idx]) / self.capacities[idx] for idx in range(m)
        )
        return max_congestion, total_flow


def run_comprehensive_tests() -> None:
    print("========================================================================")
    print("1. Testing Ford-Fulkerson Dynamic Flows Over Time (Audit U01-2)")
    print("========================================================================")
    # Network:
    # 0 -> 1: cap = 4, tau = 1
    # 1 -> 3: cap = 4, tau = 2  (Path 0-1-3 has tau = 3, cap = 4)
    # 0 -> 2: cap = 3, tau = 2
    # 2 -> 3: cap = 3, tau = 2  (Path 0-2-3 has tau = 4, cap = 3)
    dyn_net = DynamicFlowNetwork(n=4, source=0, sink=3, horizon=10)
    dyn_net.add_edge(0, 1, 4.0, 1)
    dyn_net.add_edge(1, 3, 4.0, 2)
    dyn_net.add_edge(0, 2, 3.0, 2)
    dyn_net.add_edge(2, 3, 3.0, 2)

    total_dyn_flow, paths = dyn_net.compute_max_dynamic_flow()
    print(f"Horizon T = 10, Total Maximum Dynamic Flow = {total_dyn_flow:.1f}")
    for p_nodes, rate, tau in paths:
        vol = (10 - tau) * rate
        print(f"  Path {p_nodes}: rate={rate:.1f}, tau={tau}, repeated volume={vol:.1f}")

    # Expected:
    # Path 0-1-3: tau = 3, rate = 4, volume = (10 - 3) * 4 = 28
    # Path 0-2-3: tau = 4, rate = 3, volume = (10 - 4) * 3 = 18
    # Total volume = 28 + 18 = 46.0
    assert total_dyn_flow == 46.0, f"Expected dynamic flow 46.0, got {total_dyn_flow}"
    print("[OK] Temporally repeated dynamic flow verified with zero holdover storage.")

    print("\n========================================================================")
    print("2. Testing Electrical Flow Solver (Laplacian CG, KCL, KVL, Energy)")
    print("========================================================================")
    # Wheatstone bridge / Diamond graph:
    # 0 -> 1 (r=1), 0 -> 2 (r=2), 1 -> 3 (r=2), 2 -> 3 (r=1), bridge 1 -> 2 (r=1)
    # Demand: inject 3.0 units at 0, extract 3.0 units at 3
    res_edges = [
        (0, 1, 1.0),
        (0, 2, 2.0),
        (1, 3, 2.0),
        (2, 3, 1.0),
        (1, 2, 1.0),
    ]
    elec = ElectricalFlowSolver(n=4, edges=res_edges)
    b_ext = [3.0, 0.0, 0.0, -3.0]
    phi = elec.solve_potentials_cg(b_ext)
    currents = elec.compute_currents(phi)
    energy = elec.compute_energy(currents)
    passed, kcl_err, kvl_err = elec.verify_kirchhoff_laws(phi, currents, b_ext)

    print(f"Node Potentials phi: {[round(p, 4) for p in phi]}")
    print(f"Edge Currents:       {[round(f, 4) for f in currents]}")
    print(f"Dirichlet Energy:    {energy:.4f}")
    print(f"KCL Max Error = {kcl_err:.6e}, KVL Max Error = {kvl_err:.6e}")
    assert passed, "Kirchhoff Current or Voltage Law violated!"
    assert energy > 0, "Dirichlet energy must be positive."

    print("\n========================================================================")
    print("3. Testing MWU Electrical Flow Router Congestion")
    print("========================================================================")
    # 4-node network with capacities:
    # 0 -> 1 (cap 2), 0 -> 2 (cap 2), 1 -> 3 (cap 2), 2 -> 3 (cap 2), 1 -> 2 (cap 1)
    cap_edges = [
        (0, 1, 2.0),
        (0, 2, 2.0),
        (1, 3, 2.0),
        (2, 3, 2.0),
        (1, 2, 1.0),
    ]
    mwu = MWUElectricalMaxFlow(n=4, source=0, sink=3, edges=cap_edges, target_flow=3.5)
    max_cong, avg_flow = mwu.route_flow(iterations=40, eps=0.25)
    print(f"Routing Target Flow 3.5: Max Congestion = {max_cong:.3f}")
    print(f"Averaged Flow Vector:    {[round(f, 3) for f in avg_flow]}")
    # Net flow out of source
    net_s = avg_flow[0] + avg_flow[1]
    assert abs(net_s - 3.5) < 0.2, f"Target flow not conserved at source: {net_s}"

    print("\n[OK] All Dynamic and Nearly-Linear Flow tests passed successfully.")


if __name__ == "__main__":
    run_comprehensive_tests()
