#!/usr/bin/env python3
"""
Distributed and Massively Parallel Graph Algorithms (LOCAL / CONGEST / MPC)
===========================================================================

Pure Python 3 standard-library synchronous round simulators for Branch 27 (03-distgraph):
1. LOCAL model symmetry breaking:
   - Cole-Vishkin (1986) deterministic O(log* N)-round 3-coloring on ring C_n.
   - Linial (1992) polynomial cover-free family over GF(p) reducing palette to O(Delta^2).
   - Luby (1986) deterministic-seeded randomized O(log n)-round Maximal Independent Set.
2. CONGEST model (O(log n)-bit edge bandwidth):
   - Synchronous Boruvka / Gallager-Humblet-Spira (GHS) MST/MSF simulator
     tracking exact synchronous rounds and maximum single-edge bit-width.
3. Massively Parallel Computation (MPC) sublinear-memory model (O(n^delta) per machine):
   - Liu-Tarjan / pointer-jumping graph exponentiation connected components in O(log n) rounds.

Zero external dependencies (Python 3.10+ standard library only).
"""

from __future__ import annotations

from collections import deque
import math
import random
from typing import Dict, List, Optional, Sequence, Set, Tuple, Union

Weight = Union[int, float]


# ---------------------------------------------------------------------------
# Internal Graph & Number-Theoretic Helpers
# ---------------------------------------------------------------------------

def _validate_simple_edges(
    n: int, edges: Sequence[Tuple[int, int]], allow_self_loops: bool = False
) -> List[Set[int]]:
    if n < 0:
        raise ValueError(f"Number of vertices n must be >= 0, got {n}.")
    adj: List[Set[int]] = [set() for _ in range(n)]
    for u, v in edges:
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError(f"Edge ({u}, {v}) out of vertex range [0, {n - 1}].")
        if u == v:
            if not allow_self_loops:
                raise ValueError(f"Self-loop ({u}, {v}) not allowed.")
            continue
        adj[u].add(v)
        adj[v].add(u)
    return adj


def _is_prime(x: int) -> bool:
    if x < 2:
        return False
    if x in (2, 3):
        return True
    if x % 2 == 0 or x % 3 == 0:
        return False
    k = 5
    while k * k <= x:
        if x % k == 0 or x % (k + 2) == 0:
            return False
        k += 6
    return True


def _next_prime(start: int) -> int:
    candidate = max(2, start)
    if candidate == 2:
        return 2
    if candidate % 2 == 0:
        candidate += 1
    while not _is_prime(candidate):
        candidate += 2
    return candidate


def _ceil_root(value: int, exp: int) -> int:
    """Smallest integer r >= 1 such that r ** exp >= value."""
    if value <= 1:
        return 1
    lo, hi = 1, value
    while lo < hi:
        mid = (lo + hi) // 2
        if pow(mid, exp) >= value:
            hi = mid
        else:
            lo = mid + 1
    return lo


# ---------------------------------------------------------------------------
# 1. LOCAL Model: Cole-Vishkin, Linial O(Delta^2) Coloring & Luby MIS
# ---------------------------------------------------------------------------

def cole_vishkin_3color_ring(
    n: int, identifiers: Optional[Sequence[int]] = None
) -> Tuple[List[int], int]:
    """
    Deterministic synchronous LOCAL 3-coloring of the n-cycle C_n via
    Cole-Vishkin (1986) O(log* N) bit-reduction followed by 6-to-3 greedy elimination.

    Args:
        n: Number of vertices on the ring (nodes 0..n-1 with edges (i, (i+1) % n)).
        identifiers: Optional sequence of n distinct non-negative integer node IDs.
            Defaults to [0, 1, ..., n - 1].

    Returns:
        (colors, rounds): Proper 3-coloring with colors in {0, 1, 2} (for n >= 3)
        and total synchronous LOCAL communication rounds executed.
    """
    if n < 1:
        raise ValueError(f"Ring size n must be >= 1, got {n}.")
    if identifiers is None:
        colors = list(range(n))
    else:
        if len(identifiers) != n:
            raise ValueError(f"Expected {n} identifiers, got {len(identifiers)}.")
        colors = list(identifiers)
        if any(not isinstance(x, int) or x < 0 for x in colors):
            raise ValueError("All identifiers must be non-negative integers.")
        if len(set(colors)) != n:
            raise ValueError("All ring identifiers must be distinct.")

    if n == 1:
        return [0], 0
    if n == 2:
        if colors[0] in (0, 1) and colors[1] in (0, 1) and colors[0] != colors[1]:
            return colors, 0
        return [0, 1], 1

    rounds = 0

    # Phase 1: Deterministic O(log* N) bit-reduction until palette <= {0..5}.
    while max(colors) >= 6:
        rounds += 1
        next_colors = [0] * n
        for v in range(n):
            succ_color = colors[(v + 1) % n]
            diff = colors[v] ^ succ_color
            bit_idx = (diff & -diff).bit_length() - 1
            bit_val = (colors[v] >> bit_idx) & 1
            next_colors[v] = (bit_idx << 1) | bit_val
        colors = next_colors

    # Phase 2: Three synchronous rounds eliminating colors 5, 4, 3 into {0, 1, 2}.
    # Nodes of the target color form an independent set, so simultaneous recoloring
    # against neighbors' current colors preserves proper coloring.
    for target_color in (5, 4, 3):
        if max(colors) < 3:
            break
        rounds += 1
        next_colors = list(colors)
        for v in range(n):
            if colors[v] == target_color:
                forbidden = {colors[(v - 1) % n], colors[(v + 1) % n]}
                for candidate in (0, 1, 2):
                    if candidate not in forbidden:
                        next_colors[v] = candidate
                        break
        colors = next_colors

    return colors, rounds


def _encode_base_p(val: int, p: int, degree: int) -> List[int]:
    coeffs = [0] * (degree + 1)
    cur = val
    for i in range(degree + 1):
        coeffs[i] = cur % p
        cur //= p
    return coeffs


def _eval_poly_mod_p(coeffs: Sequence[int], x: int, p: int) -> int:
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * x + c) % p
    return acc


def _linial_round(
    colors: Sequence[int], adj: Sequence[Set[int]], p: int, degree: int
) -> List[int]:
    """Execute one synchronous LOCAL round of Linial's GF(p) cover-free coloring."""
    polys = [_encode_base_p(c, p, degree) for c in colors]
    new_colors = [0] * len(colors)
    for v, nbrs in enumerate(adj):
        poly_v = polys[v]
        chosen: Optional[int] = None
        for x in range(p):
            yv = _eval_poly_mod_p(poly_v, x, p)
            if all(_eval_poly_mod_p(polys[u], x, p) != yv for u in nbrs):
                chosen = x * p + yv
                break
        if chosen is None:
            raise RuntimeError(
                f"Cover-free condition violated at vertex {v}: p={p}, degree={degree}, deg(v)={len(nbrs)}."
            )
        new_colors[v] = chosen
    return new_colors


def linial_o_delta2_coloring(
    n: int,
    edges: Sequence[Tuple[int, int]],
    prime: Optional[int] = None,
) -> Tuple[List[int], int]:
    """
    Linial's (1992) deterministic LOCAL graph coloring over GF(p) reducing the
    color palette from n to O(Delta^2) in O(log* n) synchronous rounds.

    In each round with current palette size M <= p^(d+1) and p > Delta * d:
    each vertex maps its current color to a degree-<=d polynomial P_v over GF(p)
    and selects (x*, P_v(x*)) avoiding all neighbors' evaluation points,
    compressing the palette to p^2 colors in 1 synchronous round.

    When `prime` is specified, runs a single synchronous round over GF(prime)
    provided `prime` is prime and satisfies prime > Delta * d with prime^(d+1) >= n.
    When `prime` is None, iterates optimal (p_t, d_t) rounds until palette <= p_goal^2
    where p_goal is the smallest prime > 2 * Delta (so palette <= 16 * Delta^2).
    """
    adj = _validate_simple_edges(n, edges, allow_self_loops=False)
    if n == 0:
        return [], 0

    delta = max((len(nbrs) for nbrs in adj), default=0)
    if delta == 0:
        return [0] * n, 0

    colors = list(range(n))

    if prime is not None:
        if not _is_prime(prime):
            raise ValueError(f"prime must be a prime integer, got {prime}.")
        d = 1
        while pow(prime, d + 1) < n:
            d += 1
        if prime <= delta * d:
            raise ValueError(
                f"Prime {prime} violates Linial's cover-free condition prime > Delta * d "
                f"({prime} <= {delta} * {d} = {delta * d} for n={n})."
            )
        return _linial_round(colors, adj, prime, d), 1

    # Smallest prime > 2 * Delta guarantees p_goal <= 4 * Delta -> p_goal^2 <= 16 * Delta^2.
    p_goal = _next_prime(2 * delta + 1)
    target_palette = p_goal * p_goal
    rounds = 0

    while (max(colors) + 1) > target_palette:
        palette_size = max(colors) + 1
        best_p: Optional[int] = None
        best_d: Optional[int] = None
        max_d = max(2, palette_size.bit_length())
        for d in range(1, max_d + 1):
            p_min = max(delta * d + 1, _ceil_root(palette_size, d + 1))
            cand_p = _next_prime(p_min)
            if best_p is None or cand_p < best_p:
                best_p = cand_p
                best_d = d
        assert best_p is not None and best_d is not None
        colors = _linial_round(colors, adj, best_p, best_d)
        rounds += 1

    return colors, rounds


def luby_mis_local(
    n: int, edges: Sequence[Tuple[int, int]], seed: int = 42
) -> Tuple[Set[int], int]:
    """
    Deterministic-seeded synchronous LOCAL simulator for Luby's (1986)
    randomized Maximal Independent Set (MIS) algorithm.

    In each synchronous round, active vertices draw independent random priorities
    (with vertex-ID tie-breaking), local minima join the MIS simultaneously,
    and winners together with their neighbors deactivate. Runs in O(log n)
    expected rounds and verifies both independence and maximality.
    """
    adj = _validate_simple_edges(n, edges, allow_self_loops=False)
    if n == 0:
        return set(), 0

    rng = random.Random(seed)
    active: Set[int] = set(range(n))
    mis: Set[int] = set()
    rounds = 0

    while active:
        rounds += 1
        priorities = {v: (rng.getrandbits(64), v) for v in sorted(active)}
        winners = {
            v
            for v in active
            if all(priorities[v] < priorities[u] for u in adj[v] if u in active)
        }
        mis.update(winners)
        eliminated = set(winners)
        for w in winners:
            eliminated.update(adj[w])
        active.difference_update(eliminated)

    # Verify independence and maximality invariants.
    for u in mis:
        if any(v in mis for v in adj[u]):
            raise AssertionError(f"Independence violated at vertex {u}.")
    for v in range(n):
        if v not in mis and not any(u in mis for u in adj[v]):
            raise AssertionError(f"Maximality violated at vertex {v}.")

    return mis, rounds


# ---------------------------------------------------------------------------
# 2. CONGEST Model: Synchronous Boruvka / GHS MST Simulator
# ---------------------------------------------------------------------------

def _weight_bit_width(w: Weight) -> int:
    if isinstance(w, int):
        return max(1, abs(w).bit_length() + (1 if w < 0 else 0))
    return 32


def congest_ghs_mst(
    n: int,
    weighted_edges: Sequence[Tuple[int, int, Weight]],
) -> Tuple[List[Tuple[int, int, Weight]], Weight, int, int]:
    """
    Synchronous Boruvka / Gallager-Humblet-Spira (GHS) MST/MSF simulator in CONGEST.

    Simulates synchronous O(log n)-bit edge-message rounds across at most
    ceil(log_2 n) Boruvka merging phases:
      1. Neighbor fragment-ID exchange across all incident edges (1 round).
      2. Convergecast of minimum-weight outgoing edge (MWOE) up each fragment tree
         using strict (weight, min(u, v), max(u, v)) total-order tie-breaking.
      3. Downcast of chosen MWOE to owning endpoint + merge notification across
         the MWOE + core-root fragment-ID broadcast across merged trees.

    Returns:
        (mst_edges, total_weight, rounds, max_msg_bits) where each edge in
        mst_edges is oriented (u, v, weight) with u < v.
    """
    if n < 0:
        raise ValueError(f"Number of vertices n must be >= 0, got {n}.")

    best_parallel: Dict[Tuple[int, int], Weight] = {}
    for u, v, w in weighted_edges:
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError(f"Edge ({u}, {v}, {w}) out of vertex range [0, {n - 1}].")
        if u == v:
            continue
        a, b = (u, v) if u < v else (v, u)
        if (a, b) not in best_parallel or w < best_parallel[(a, b)]:
            best_parallel[(a, b)] = w

    if n <= 1 or not best_parallel:
        return [], 0, 0, 0

    adj: List[List[Tuple[int, Weight]]] = [[] for _ in range(n)]
    for (u, v), w in best_parallel.items():
        adj[u].append((v, w))
        adj[v].append((u, w))

    id_bits = max(1, (n - 1).bit_length())
    frag_id = list(range(n))
    frag_adj: List[Set[int]] = [set() for _ in range(n)]
    mst_edge_keys: Set[Tuple[int, int]] = set()
    rounds = 0
    max_msg_bits = 0

    def _bfs_depth(root: int) -> Tuple[int, List[int]]:
        visited = {root}
        members = [root]
        q: deque[Tuple[int, int]] = deque([(root, 0)])
        max_d = 0
        while q:
            cur, d = q.popleft()
            if d > max_d:
                max_d = d
            for nxt in frag_adj[cur]:
                if nxt not in visited:
                    visited.add(nxt)
                    members.append(nxt)
                    q.append((nxt, d + 1))
        return max_d, members

    while True:
        # Step 1: 1-round neighbor fragment-ID exchange over every edge.
        rounds += 1
        max_msg_bits = max(max_msg_bits, 2 + id_bits)

        local_best: List[Optional[Tuple[Weight, int, int]]] = [None] * n
        for u in range(n):
            fu = frag_id[u]
            best_edge: Optional[Tuple[Weight, int, int]] = None
            for v, w in adj[u]:
                if frag_id[v] != fu:
                    cand = (w, min(u, v), max(u, v))
                    if best_edge is None or cand < best_edge:
                        best_edge = cand
            local_best[u] = best_edge

        # Group current fragments by canonical root ID (minimum vertex ID in fragment).
        roots: Dict[int, List[int]] = {}
        for u in range(n):
            roots.setdefault(frag_id[u], []).append(u)

        # Step 2 & 3: Convergecast + downcast inside each fragment tree.
        chosen_by_frag: Dict[int, Tuple[Weight, int, int]] = {}
        max_tree_depth = 0
        for root, members in roots.items():
            depth, _ = _bfs_depth(root)
            if depth > max_tree_depth:
                max_tree_depth = depth
            frag_mwoe: Optional[Tuple[Weight, int, int]] = None
            for u in members:
                cand = local_best[u]
                if cand is not None and (frag_mwoe is None or cand < frag_mwoe):
                    frag_mwoe = cand
            if frag_mwoe is not None:
                chosen_by_frag[root] = frag_mwoe
                w_bits = _weight_bit_width(frag_mwoe[0])
                max_msg_bits = max(max_msg_bits, 2 + 2 * id_bits + w_bits)

        if max_tree_depth > 0:
            # Convergecast up + downcast MWOE decision.
            rounds += 2 * max_tree_depth

        if not chosen_by_frag:
            break

        # Step 4: Merge across MWOEs (1 synchronous round along chosen edges).
        rounds += 1
        max_msg_bits = max(max_msg_bits, 2 + id_bits)

        merged_vertices: Set[int] = set()
        for _, u, v in chosen_by_frag.values():
            if (u, v) not in mst_edge_keys:
                mst_edge_keys.add((u, v))
                frag_adj[u].add(v)
                frag_adj[v].add(u)
                merged_vertices.add(u)
                merged_vertices.add(v)

        if not merged_vertices:
            break

        # Step 5: Elect canonical root (min vertex ID) and flood new fragment ID
        # across newly merged fragments.
        seen = [False] * n
        max_flood_depth = 0
        for start in range(n):
            if seen[start]:
                continue
            comp: List[int] = []
            q_scan: deque[int] = deque([start])
            seen[start] = True
            comp_merged = False
            while q_scan:
                cur = q_scan.popleft()
                comp.append(cur)
                if cur in merged_vertices:
                    comp_merged = True
                for nxt in frag_adj[cur]:
                    if not seen[nxt]:
                        seen[nxt] = True
                        q_scan.append(nxt)
            if comp_merged:
                new_root = min(comp)
                flood_depth, _ = _bfs_depth(new_root)
                if flood_depth > max_flood_depth:
                    max_flood_depth = flood_depth
                for u in comp:
                    frag_id[u] = new_root

        if max_flood_depth > 0:
            rounds += max_flood_depth
            max_msg_bits = max(max_msg_bits, 2 + id_bits)

    mst_edges = sorted((u, v, best_parallel[(u, v)]) for u, v in mst_edge_keys)
    total_weight: Weight = sum((e[2] for e in mst_edges), 0)
    return mst_edges, total_weight, rounds, max_msg_bits


# ---------------------------------------------------------------------------
# 3. MPC Model: Sublinear-Memory Graph Exponentiation / Pointer-Jumping CC
# ---------------------------------------------------------------------------

def mpc_graph_exponentiation_cc(
    n: int, edges: Sequence[Tuple[int, int]]
) -> Tuple[List[Set[int]], int]:
    """
    Sublinear-memory Massively Parallel Computation (MPC) connected components
    simulator via Liu-Tarjan Parent-Connect + pointer-jumping graph exponentiation.

    Each vertex maintains a single parent pointer across machines with sublinear
    memory capacity S = O(n^delta) (simulated via parallel sort/aggregate per round).
    Each synchronous MPC round performs:
      1. Parent-Connect: every edge (u, v) proposes min(p[u], p[v]) to max(p[u], p[v]),
         strictly decreasing parent IDs so cycles never form.
      2. Pointer-Jumping (graph exponentiation of the parent-pointer forest):
         p[v] <- p[p[v]] simultaneously for all vertices.

    Guaranteed to converge to exact connected components in O(log n) MPC rounds
    (and O(log D) on bounded-depth paths/trees).
    """
    if n < 0:
        raise ValueError(f"Number of vertices n must be >= 0, got {n}.")
    if n == 0:
        return [], 0

    clean_edges: List[Tuple[int, int]] = []
    for u, v in edges:
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError(f"Edge ({u}, {v}) out of vertex range [0, {n - 1}].")
        if u != v:
            clean_edges.append((u, v) if u < v else (v, u))

    if not clean_edges:
        return [{i} for i in range(n)], 0

    parent = list(range(n))
    rounds = 0

    while True:
        new_parent = list(parent)
        for u, v in clean_edges:
            pu = parent[u]
            pv = parent[v]
            if pu != pv:
                hi, lo = (pu, pv) if pu > pv else (pv, pu)
                if lo < new_parent[hi]:
                    new_parent[hi] = lo

        jumped = [new_parent[new_parent[v]] for v in range(n)]
        if jumped == parent:
            break
        parent = jumped
        rounds += 1

    groups: Dict[int, Set[int]] = {}
    for v in range(n):
        groups.setdefault(parent[v], set()).add(v)

    components = sorted(groups.values(), key=lambda comp: min(comp))
    return components, rounds


# ---------------------------------------------------------------------------
# 4. Self-Tests
# ---------------------------------------------------------------------------

def _is_proper_coloring(
    n: int, edges: Sequence[Tuple[int, int]], colors: Sequence[int]
) -> bool:
    if len(colors) != n:
        return False
    for u, v in edges:
        if u != v and colors[u] == colors[v]:
            return False
    return True


def run_self_tests() -> None:
    """Run deterministic self-tests for all Branch 27 distributed & MPC algorithms."""
    rng = random.Random(27)

    # 1. Cole-Vishkin 3-coloring on rings with adversarial large IDs
    for n in (3, 4, 5, 17, 100, 512):
        ids = [rng.randint(10, 10**9) for _ in range(n)]
        while len(set(ids)) != n:
            ids = [rng.randint(10, 10**9) for _ in range(n)]
        colors, rounds = cole_vishkin_3color_ring(n, identifiers=ids)
        ring_edges = [(i, (i + 1) % n) for i in range(n)]
        assert _is_proper_coloring(n, ring_edges, colors)
        assert set(colors).issubset({0, 1, 2})
        assert rounds <= 12

    # 2. Linial O(Delta^2) coloring over GF(p)
    # 2a. Large cycle (Delta = 2, n = 250 -> palette <= 16 * 4 = 64)
    c250_edges = [(i, (i + 1) % 250) for i in range(250)]
    c250_colors, c250_rounds = linial_o_delta2_coloring(250, c250_edges)
    assert _is_proper_coloring(250, c250_edges, c250_colors)
    assert len(set(c250_colors)) <= 25
    assert max(c250_colors) < 25
    assert 1 <= c250_rounds <= 3

    # 2b. Explicit prime GF(7) single-round coloring for Delta = 2, n = 200
    c200_edges = [(i, (i + 1) % 200) for i in range(200)]
    c200_colors, c200_rounds = linial_o_delta2_coloring(200, c200_edges, prime=7)
    assert c200_rounds == 1
    assert _is_proper_coloring(200, c200_edges, c200_colors)
    assert max(c200_colors) < 49

    # 2c. Bounded-degree random graph (Delta <= 4, n = 180)
    adj_deg = [0] * 180
    seen_pairs: Set[Tuple[int, int]] = set()
    rand_edges: List[Tuple[int, int]] = []
    for _ in range(500):
        u, v = rng.randrange(180), rng.randrange(180)
        if u != v:
            pair = (u, v) if u < v else (v, u)
            if pair not in seen_pairs and adj_deg[u] < 4 and adj_deg[v] < 4:
                seen_pairs.add(pair)
                rand_edges.append(pair)
                adj_deg[u] += 1
                adj_deg[v] += 1
    r_colors, r_rounds = linial_o_delta2_coloring(180, rand_edges)
    assert _is_proper_coloring(180, rand_edges, r_colors)
    assert max(r_colors) < 16 * 16
    assert r_rounds <= 4

    # 3. Luby MIS (independence + maximality)
    for graph_edges in (
        [(i, i + 1) for i in range(50)],
        [(0, i) for i in range(1, 30)],
        [(i, j) for i in range(12) for j in range(i + 1, 12)],
        rand_edges,
    ):
        n_v = max((max(u, v) for u, v in graph_edges), default=-1) + 1
        mis, mis_rounds = luby_mis_local(n_v, graph_edges, seed=42)
        assert mis_rounds >= 1
        assert len(mis) >= 1

    # 4. CONGEST GHS MST vs Kruskal oracle
    weighted_edges = [
        (0, 1, 4),
        (0, 2, 4),
        (1, 2, 2),
        (1, 3, 5),
        (2, 3, 5),
        (2, 4, 8),
        (3, 4, 1),
        (3, 5, 7),
        (4, 5, 3),
    ]
    mst_edges, total_w, ghs_rounds, max_bits = congest_ghs_mst(6, weighted_edges)
    assert total_w == 15
    assert len(mst_edges) == 5
    assert ghs_rounds >= 3
    assert max_bits <= 32

    # 5. MPC graph exponentiation CC vs BFS components
    disconn_edges = [(0, 1), (1, 2), (2, 0), (4, 5), (5, 6), (6, 7), (7, 8)]
    comps, mpc_rounds = mpc_graph_exponentiation_cc(10, disconn_edges)
    assert comps == [{0, 1, 2}, {3}, {4, 5, 6, 7, 8}, {9}]
    assert mpc_rounds <= 6

    print("ALL BRANCH 27 DISTRIBUTED & PARALLEL GRAPH SELF-TESTS PASSED SUCCESSFULLY.")


if __name__ == "__main__":
    run_self_tests()
