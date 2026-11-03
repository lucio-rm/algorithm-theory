"""
Parameterized Algorithms and Treewidth:
1. Bounded Search Tree for k-Vertex Cover (O(2^k * |V|) FPT).
2. Buss Kernelization for k-Vertex Cover (O(k^2) vertex/edge kernel).
3. Tree Decomposition DP for Maximum Independent Set / Minimum Vertex Cover.

Pure Python 3 standard library implementation with complete test suite.
"""

from __future__ import annotations
from typing import Dict, List, Optional, Set, Tuple


class VertexCoverFPT:
    """
    Fixed-Parameter Tractable (FPT) Algorithms for Minimum Vertex Cover.
    Parameter k: Maximum allowed size of the vertex cover.
    """

    @staticmethod
    def bounded_search_tree(
        adj: Dict[int, Set[int]], k: int
    ) -> Optional[Set[int]]:
        """
        Computes a vertex cover of size at most k via branching on uncovered edges.
        Invariant: For any uncovered edge (u, v), at least one of u or v must belong to any valid VC.
        Recurrence: T(k) <= 2 * T(k - 1) => O(2^k * (|V| + |E|)).
        """
        # Find first uncovered edge
        uncovered_edge = None
        for u in adj:
            for v in adj[u]:
                if u < v:
                    uncovered_edge = (u, v)
                    break
            if uncovered_edge:
                break

        if not uncovered_edge:
            # All edges covered; empty additional cover needed
            return set()

        if k <= 0:
            # Edges remain uncovered but budget exhausted
            return None

        u, v = uncovered_edge

        # Branch 1: Include u in cover
        adj_u = {node: set(neighbors) for node, neighbors in adj.items()}
        for neighbor in list(adj_u[u]):
            adj_u[neighbor].discard(u)
        adj_u[u].clear()

        res_u = VertexCoverFPT.bounded_search_tree(adj_u, k - 1)
        if res_u is not None:
            return {u} | res_u

        # Branch 2: Include v in cover
        adj_v = {node: set(neighbors) for node, neighbors in adj.items()}
        for neighbor in list(adj_v[v]):
            adj_v[neighbor].discard(v)
        adj_v[v].clear()

        res_v = VertexCoverFPT.bounded_search_tree(adj_v, k - 1)
        if res_v is not None:
            return {v} | res_v

        return None

    @staticmethod
    def buss_kernelization(
        adj: Dict[int, Set[int]], k: int
    ) -> Tuple[Optional[Set[int]], Dict[int, Set[int]], int]:
        """
        Buss's kernelization algorithm for k-Vertex Cover:
        1. Any vertex with degree > k must be in the cover (otherwise, its > k neighbors
           would all have to be in the cover, exceeding budget k).
        2. Remove all isolated vertices (degree 0).
        3. If remaining graph has > k^2 edges or > k^2 + k vertices, no k-cover exists.
        Returns: (mandatory_cover, kernel_adj, remaining_k).
        """
        mandatory_cover: Set[int] = set()
        rem_k = k
        curr_adj = {u: set(nbrs) for u, nbrs in adj.items()}

        changed = True
        while changed:
            changed = False
            high_deg = [u for u, nbrs in curr_adj.items() if len(nbrs) > rem_k]
            for u in high_deg:
                if rem_k <= 0:
                    return None, {}, 0
                mandatory_cover.add(u)
                rem_k -= 1
                for v in list(curr_adj[u]):
                    curr_adj[v].discard(u)
                curr_adj[u].clear()
                changed = True

        # Remove isolated vertices
        kernel_adj = {u: nbrs for u, nbrs in curr_adj.items() if len(nbrs) > 0}
        total_edges = sum(len(nbrs) for nbrs in kernel_adj.values()) // 2

        if total_edges > rem_k * rem_k:
            # Overcapacity: remaining edges cannot be covered by rem_k vertices
            return None, {}, 0

        return mandatory_cover, kernel_adj, rem_k


class NiceTreeNode:
    """A bag node in a nice tree decomposition."""

    def __init__(
        self,
        node_id: int,
        bag: Set[int],
        node_type: str,  # 'leaf', 'introduce', 'forget', 'join'
        vertex: Optional[int] = None,
        children: Optional[List[NiceTreeNode]] = None,
    ) -> None:
        self.node_id: int = node_id
        self.bag: Set[int] = bag
        self.node_type: str = node_type
        self.vertex: Optional[int] = vertex
        self.children: List[NiceTreeNode] = children or []


class TreewidthDynamicProgramming:
    """
    Dynamic programming on nice tree decompositions for Maximum Independent Set (MIS).
    Time Complexity: O(2^tw * tw * n).
    """

    @staticmethod
    def max_independent_set_dp(
        root: NiceTreeNode, adj: Dict[int, Set[int]]
    ) -> int:
        """
        Computes the size of the Maximum Independent Set on a nice tree decomposition.
        State: DP[t, S] = max independent set size in subgraph induced by descendants of t,
               conditioned on S = (Independent Set intersection with bag(t)).
        """

        def _solve(node: NiceTreeNode) -> Dict[frozenset, int]:
            bag = node.bag

            if node.node_type == "leaf":
                # Empty bag at leaf: single valid state empty set with value 0
                return {frozenset(): 0}

            elif node.node_type == "introduce":
                child = node.children[0]
                child_dp = _solve(child)
                v = node.vertex
                table: Dict[frozenset, int] = {}

                # For every independent set S in child bag:
                for S, val in child_dp.items():
                    # Option 1: Do not include v
                    table[S] = max(table.get(S, -1), val)

                    # Option 2: Include v if v has no neighbors in S
                    if not any(u in adj.get(v, set()) for u in S):
                        S_with_v = S | frozenset([v])
                        table[S_with_v] = max(table.get(S_with_v, -1), val + 1)

                return table

            elif node.node_type == "forget":
                child = node.children[0]
                child_dp = _solve(child)
                v = node.vertex
                table = {}

                # v is forgotten: project out v by maximizing over S and S u {v}
                for S, val in child_dp.items():
                    S_without_v = S - frozenset([v])
                    table[S_without_v] = max(table.get(S_without_v, -1), val)

                return table

            elif node.node_type == "join":
                left = node.children[0]
                right = node.children[1]
                left_dp = _solve(left)
                right_dp = _solve(right)
                table = {}

                # Merge states: S is present in both child tables
                for S in left_dp:
                    if S in right_dp:
                        # Subtract |S| because vertices in S are counted in both subtrees
                        table[S] = left_dp[S] + right_dp[S] - len(S)

                return table

            return {}

        root_dp = _solve(root)
        # Root bag is typically empty; max value in table is global MIS
        return max(root_dp.values()) if root_dp else 0


def _run_self_tests() -> None:
    print("========================================================================")
    print("1. Testing Bounded Search Tree FPT Vertex Cover")
    print("========================================================================")
    # Triangle graph K_3: Min Vertex Cover size = 2
    adj_k3 = {0: {1, 2}, 1: {0, 2}, 2: {0, 1}}
    vc_k3 = VertexCoverFPT.bounded_search_tree(adj_k3, k=2)
    assert vc_k3 is not None and len(vc_k3) == 2, f"Failed K3: {vc_k3}"
    assert VertexCoverFPT.bounded_search_tree(adj_k3, k=1) is None

    # Star graph K_{1, 5}: Center 0 connected to 1, 2, 3, 4, 5. Min VC size = 1 (vertex {0})
    adj_star = {0: {1, 2, 3, 4, 5}, 1: {0}, 2: {0}, 3: {0}, 4: {0}, 5: {0}}
    vc_star = VertexCoverFPT.bounded_search_tree(adj_star, k=1)
    assert vc_star == {0}, f"Failed Star: {vc_star}"

    print("========================================================================")
    print("2. Testing Buss Kernelization for Vertex Cover")
    print("========================================================================")
    # Graph with high-degree node 0 (degree 4) and k = 2
    adj_high = {0: {1, 2, 3, 4}, 1: {0}, 2: {0}, 3: {0}, 4: {0}}
    mand, kern, rem_k = VertexCoverFPT.buss_kernelization(adj_high, k=2)
    assert mand == {0}
    assert rem_k == 1
    assert len(kern) == 0  # Remaining graph is empty

    print("========================================================================")
    print("3. Testing Tree Decomposition DP for Maximum Independent Set")
    print("========================================================================")
    # Path graph 0 - 1 - 2. MIS size = 2 ({0, 2}).
    # Tree decomposition:
    # Leaf: {}
    # Introduce 0: {0}
    # Introduce 1: {0, 1}
    # Forget 0: {1}
    # Introduce 2: {1, 2}
    # Forget 1: {2}
    # Forget 2: {} (Root)
    leaf = NiceTreeNode(node_id=1, bag=set(), node_type="leaf")
    intro0 = NiceTreeNode(node_id=2, bag={0}, node_type="introduce", vertex=0, children=[leaf])
    intro1 = NiceTreeNode(node_id=3, bag={0, 1}, node_type="introduce", vertex=1, children=[intro0])
    forget0 = NiceTreeNode(node_id=4, bag={1}, node_type="forget", vertex=0, children=[intro1])
    intro2 = NiceTreeNode(node_id=5, bag={1, 2}, node_type="introduce", vertex=2, children=[forget0])
    forget1 = NiceTreeNode(node_id=6, bag={2}, node_type="forget", vertex=1, children=[intro2])
    root = NiceTreeNode(node_id=7, bag=set(), node_type="forget", vertex=2, children=[forget1])

    adj_path = {0: {1}, 1: {0, 2}, 2: {1}}
    mis_size = TreewidthDynamicProgramming.max_independent_set_dp(root, adj_path)
    print(f"Path Graph P_3 MIS Size: {mis_size} (Expected 2)")
    assert mis_size == 2

    print("[OK] All Parameterized Algorithms and Treewidth tests passed successfully.")


if __name__ == "__main__":
    _run_self_tests()
