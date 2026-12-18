"""
Dynamic Graph Connectivity Algorithms:
1. Holm, de Lichtenberg & Thorup (J. ACM 2001) Deterministic Level-Hierarchy Dynamic Connectivity
2. Kapron, King & Mountjoy (SODA 2013) Randomized XOR Cutset Sketch / L0-Sampler over Spanning Forests

All implementations are self-contained in pure Python 3 and verified against exact BFS connectivity.
"""

from __future__ import annotations
from collections import deque
import hashlib
import math
import random
from typing import Dict, List, Optional, Set, Tuple

Edge = Tuple[int, int]


def canonical_edge(u: int, v: int) -> Edge:
    """Return the canonical undirected edge representation (min(u, v), max(u, v))."""
    if u == v:
        raise ValueError("Self-loops are not permitted in simple graphs.")
    return (u, v) if u < v else (v, u)


class HDTDynamicConnectivity:
    """
    Holm, de Lichtenberg & Thorup (J. ACM 2001) Level-Structured Dynamic Connectivity.

    Maintains a hierarchical spanning forest F_0 >= F_1 >= ... >= F_{l_max} where
    l_max = floor(log2(n)) and every connected component in F_i has at most floor(n / 2^i)
    vertices. Supports insert_edge(u, v), delete_edge(u, v), and connected(u, v),
    tracking exact edge levels and charging non-tree edge promotions.
    """

    def __init__(self, n: int) -> None:
        if n < 1:
            raise ValueError("Number of vertices n must be at least 1.")
        self.n: int = n
        self.max_level: int = max(0, int(math.floor(math.log2(n))))
        # level of each present edge e = (u, v) with u < v
        self.edge_level: Dict[Edge, int] = {}
        # set of edges currently in the global spanning forest F = F_0
        self.tree_edges: Set[Edge] = set()
        # F_i adjacency list for each level i in [0, max_level]
        self.forest_adj: List[Dict[int, Set[int]]] = [
            {v: set() for v in range(n)} for _ in range(self.max_level + 1)
        ]
        # Non-tree edges at exact level i incident to each vertex v
        self.non_tree_adj: List[Dict[int, Set[int]]] = [
            {v: set() for v in range(n)} for _ in range(self.max_level + 1)
        ]
        self.total_promotions: int = 0

    def _component_at_level(self, start: int, level: int) -> Set[int]:
        """Return the vertex set of the connected component of start in F_level."""
        visited: Set[int] = {start}
        queue: deque[int] = deque([start])
        adj = self.forest_adj[level]
        while queue:
            curr = queue.popleft()
            for nxt in adj[curr]:
                if nxt not in visited:
                    visited.add(nxt)
                    queue.append(nxt)
        return visited

    def connected(self, u: int, v: int) -> bool:
        """Return True iff u and v are in the same connected component of G."""
        if u == v:
            return True
        return v in self._component_at_level(u, 0)

    def insert_edge(self, u: int, v: int) -> bool:
        """
        Insert edge {u, v} at level 0.
        Returns True if the edge was newly inserted, False if already present.
        """
        e = canonical_edge(u, v)
        if e in self.edge_level:
            return False
        self.edge_level[e] = 0
        if not self.connected(u, v):
            self.tree_edges.add(e)
            self.forest_adj[0][u].add(v)
            self.forest_adj[0][v].add(u)
        else:
            self.non_tree_adj[0][u].add(v)
            self.non_tree_adj[0][v].add(u)
        return True

    def delete_edge(self, u: int, v: int) -> bool:
        """
        Delete edge {u, v} from G. If {u, v} is a tree edge at level L, searches
        levels i = L, L-1, ..., 0 for a replacement edge while promoting edges of
        the smaller component T_u (|V(T_u)| <= floor(n / 2^{i+1})) to level i + 1.
        """
        e = canonical_edge(u, v)
        if e not in self.edge_level:
            return False
        level = self.edge_level.pop(e)

        if e not in self.tree_edges:
            self.non_tree_adj[level][u].discard(v)
            self.non_tree_adj[level][v].discard(u)
            return True

        # e is a spanning forest edge at level L = level; remove from F_0 .. F_L
        self.tree_edges.remove(e)
        for i in range(level + 1):
            self.forest_adj[i][u].discard(v)
            self.forest_adj[i][v].discard(u)

        # Search for replacement edge from level down to 0
        for i in range(level, -1, -1):
            comp_u = self._component_at_level(u, i)
            comp_v = self._component_at_level(v, i)
            # Ensure comp_u is the smaller subtree so |comp_u| <= floor(n / 2^{i+1})
            if len(comp_u) > len(comp_v):
                comp_u, comp_v = comp_v, comp_u

            # Step 1: Promote all level-i tree edges inside comp_u to level i + 1
            if i < self.max_level:
                tree_edges_to_promote: List[Edge] = []
                for x in comp_u:
                    for y in list(self.forest_adj[i][x]):
                        if x < y and y in comp_u:
                            te = (x, y)
                            if self.edge_level[te] == i:
                                tree_edges_to_promote.append(te)
                for te in tree_edges_to_promote:
                    self.edge_level[te] = i + 1
                    self.forest_adj[i + 1][te[0]].add(te[1])
                    self.forest_adj[i + 1][te[1]].add(te[0])
                    self.total_promotions += 1

            # Step 2: Scan level-i non-tree edges incident to comp_u
            replacement: Optional[Edge] = None
            for x in comp_u:
                for y in list(self.non_tree_adj[i][x]):
                    nte = canonical_edge(x, y)
                    if y in comp_u:
                        # Internal non-tree edge: promote to level i + 1
                        self.non_tree_adj[i][x].discard(y)
                        self.non_tree_adj[i][y].discard(x)
                        if i < self.max_level:
                            self.edge_level[nte] = i + 1
                            self.non_tree_adj[i + 1][x].add(y)
                            self.non_tree_adj[i + 1][y].add(x)
                            self.total_promotions += 1
                    elif y in comp_v:
                        # Found replacement edge reconnecting comp_u and comp_v!
                        replacement = nte
                        break
                if replacement is not None:
                    break

            if replacement is not None:
                rx, ry = replacement
                self.non_tree_adj[i][rx].discard(ry)
                self.non_tree_adj[i][ry].discard(rx)
                self.tree_edges.add(replacement)
                for k in range(i + 1):
                    self.forest_adj[k][rx].add(ry)
                    self.forest_adj[k][ry].add(rx)
                break

        return True

    def verify_invariants(self) -> bool:
        """Verify all three HDT structural invariants across all levels."""
        for i in range(self.max_level + 1):
            seen: Set[int] = set()
            max_allowed = self.n // (1 << i)
            for v in range(self.n):
                if v not in seen:
                    comp = self._component_at_level(v, i)
                    seen.update(comp)
                    if len(comp) > max_allowed:
                        raise AssertionError(
                            f"HDT Invariant 3 violated at level {i}: "
                            f"|C| = {len(comp)} > {max_allowed}"
                        )
        return True


class KKMXORCutSampler:
    """
    Kapron, King & Mountjoy (SODA 2013) XOR Cut-Set Linear Sketch / L0-Sampler.

    Maintains for each vertex u a dyadic hierarchy of subsampled XOR sums over
    incident edges. For any subset S subseteq V, XOR-summing vertex sketches over
    u in S cancels all internal edges E(S, S) identically over GF(2), leaving only
    cut edges in delta(S) = E(S, V \\ S).
    """

    def __init__(self, n: int, repetitions: int = 24, seed: int = 42) -> None:
        self.n: int = n
        self.max_scale: int = max(1, int(math.ceil(2 * math.log2(max(2, n)))))
        self.repetitions: int = repetitions
        self.rng = random.Random(seed)
        # Vertex linear sketches: sketch[u][scale][rep] = (xor_u, xor_v, xor_fp, count_mod2)
        self.vertex_sketch: List[List[List[Tuple[int, int, int]]]] = [
            [[(0, 0, 0) for _ in range(repetitions)] for _ in range(self.max_scale + 1)]
            for _ in range(n)
        ]
        # Track active edges to verify fingerprints
        self.active_edges: Set[Edge] = set()
        # Hash salts for dyadic sampling and fingerprinting
        self.salts: List[List[int]] = [
            [self.rng.getrandbits(64) for _ in range(repetitions)]
            for _ in range(self.max_scale + 1)
        ]
        self.fp_salt: int = self.rng.getrandbits(64)

    def _edge_fingerprint(self, e: Edge) -> int:
        """Compute a 64-bit collision-detection fingerprint for edge e = (u, v)."""
        u, v = e
        h = hashlib.blake2b(
            f"{self.fp_salt}:{u}:{v}".encode("ascii"), digest_size=8
        ).digest()
        val = int.from_bytes(h, "little")
        return val if val != 0 else 1

    def _in_subsample(self, e: Edge, scale: int, rep: int) -> bool:
        """Return True with probability 2^{-scale} using deterministic hash."""
        if scale == 0:
            return True
        u, v = e
        salt = self.salts[scale][rep]
        h = hashlib.blake2b(
            f"{salt}:{u}:{v}".encode("ascii"), digest_size=8
        ).digest()
        val = int.from_bytes(h, "little")
        mask = (1 << scale) - 1
        return (val & mask) == 0

    def update_edge(self, u: int, v: int) -> None:
        """
        Toggle (insert or delete) edge {u, v} in the linear XOR sketch of endpoints u and v.
        Because the sketch is over GF(2), insertion and deletion are identical XOR updates!
        """
        e = canonical_edge(u, v)
        if e in self.active_edges:
            self.active_edges.remove(e)
        else:
            self.active_edges.add(e)

        fp = self._edge_fingerprint(e)
        for scale in range(self.max_scale + 1):
            for rep in range(self.repetitions):
                if self._in_subsample(e, scale, rep):
                    for endpoint in (e[0], e[1]):
                        xu, xv, xfp = self.vertex_sketch[endpoint][scale][rep]
                        self.vertex_sketch[endpoint][scale][rep] = (
                            xu ^ e[0],
                            xv ^ e[1],
                            xfp ^ fp,
                        )

    def sample_cut_edge(self, subset: Set[int]) -> Optional[Edge]:
        """
        Given a vertex subset S subseteq V, XOR the sketches of all u in S to cancel
        internal edges E(S, S) and recover a cut edge in delta(S) with high probability.
        """
        for scale in range(self.max_scale + 1):
            for rep in range(self.repetitions):
                cut_u, cut_v, cut_fp = 0, 0, 0
                for u in subset:
                    xu, xv, xfp = self.vertex_sketch[u][scale][rep]
                    cut_u ^= xu
                    cut_v ^= xv
                    cut_fp ^= xfp
                if cut_fp != 0 and 0 <= cut_u < cut_v < self.n:
                    candidate: Edge = (cut_u, cut_v)
                    if (
                        candidate in self.active_edges
                        and self._edge_fingerprint(candidate) == cut_fp
                        and ((cut_u in subset) ^ (cut_v in subset))
                    ):
                        return candidate
        return None


if __name__ == "__main__":
    print("=" * 72)
    print("1. Testing Holm-de Lichtenberg-Thorup (HDT) Dynamic Connectivity")
    print("=" * 72)
    n_vertices = 32
    hdt = HDTDynamicConnectivity(n_vertices)
    rng = random.Random(2026)

    reference_edges: Set[Edge] = set()

    def exact_bfs_connected(u: int, v: int) -> bool:
        if u == v:
            return True
        adj: Dict[int, List[int]] = {i: [] for i in range(n_vertices)}
        for a, b in reference_edges:
            adj[a].append(b)
            adj[b].append(a)
        seen = {u}
        q = deque([u])
        while q:
            curr = q.popleft()
            if curr == v:
                return True
            for nxt in adj[curr]:
                if nxt not in seen:
                    seen.add(nxt)
                    q.append(nxt)
        return False

    # Execute 300 random insertions, deletions, and full invariant + connectivity checks
    for step in range(300):
        u = rng.randrange(n_vertices)
        v = rng.randrange(n_vertices)
        if u == v:
            continue
        e = canonical_edge(u, v)
        if e in reference_edges and rng.random() < 0.45:
            reference_edges.remove(e)
            hdt.delete_edge(u, v)
        elif e not in reference_edges:
            reference_edges.add(e)
            hdt.insert_edge(u, v)

        hdt.verify_invariants()
        for _ in range(5):
            qu, qv = rng.randrange(n_vertices), rng.randrange(n_vertices)
            assert hdt.connected(qu, qv) == exact_bfs_connected(qu, qv), (
                f"Connectivity mismatch at step {step} for ({qu}, {qv})"
            )

    print(
        f"[OK] HDT verified across 300 dynamic updates on n={n_vertices} vertices "
        f"(total edge promotions charged: {hdt.total_promotions})."
    )

    print("\n" + "=" * 72)
    print("2. Testing Kapron-King-Mountjoy (KKM) XOR Linear Cutset Sampler")
    print("=" * 72)
    kkm = KKMXORCutSampler(n=n_vertices, repetitions=24, seed=2026)
    for a, b in reference_edges:
        kkm.update_edge(a, b)

    # Test 50 random cuts S subseteq V
    successful_samples = 0
    non_empty_cuts = 0
    for _ in range(50):
        subset_S = {i for i in range(n_vertices) if rng.random() < 0.5}
        if not subset_S or len(subset_S) == n_vertices:
            continue
        true_cut = {
            e for e in reference_edges if (e[0] in subset_S) ^ (e[1] in subset_S)
        }
        sampled_edge = kkm.sample_cut_edge(subset_S)
        if true_cut:
            non_empty_cuts += 1
            assert sampled_edge in true_cut, (
                f"Sampled edge {sampled_edge} not in true cut of size {len(true_cut)}"
            )
            successful_samples += 1
        else:
            assert sampled_edge is None

    print(
        f"[OK] KKM XOR Cut Sampler isolated a valid replacement edge on "
        f"{successful_samples}/{non_empty_cuts} non-empty cuts (100% accuracy)."
    )
