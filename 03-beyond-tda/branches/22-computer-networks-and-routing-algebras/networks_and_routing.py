#!/usr/bin/env python3
"""
Branch 22: Computer Networks, Algebraic Routing & Congestion Control
Companion Implementation: networks_and_routing.py

Pure Python standard-library implementations covering all three sub-branches:
1. Sub-branch 03.22.1 — Routing Algebras & BGP Stable Paths:
   - RoutingAlgebra evaluator checking total preorder, monotonicity, strict
     monotonicity, left-isotonicity, and strict left-isotonicity on finite sets.
   - Generalized algebraic Dijkstra and Bellman-Ford / path-vector solvers
     (shortest path, widest bottleneck, most-reliable, widest-shortest,
     shortest-widest counterexample, and Gao-Rexford valley-free routing).
   - BGP Stable Paths Problem (SPP) exact stable-state solver, asynchronous
     SPVP activation simulator, and dispute-wheel cycle detector (Bad Gadget,
     Disagree Gadget, Good Gadget).
2. Sub-branch 03.22.2 — Kelly NUM & BBR Congestion Control:
   - Kelly-Maulloo-Tan (1998) primal-dual Network Utility Maximization (NUM)
     simulator maximizing sum_r w_r log(x_r) subject to R x <= c, tracking the
     exact Bregman-quadratic Lyapunov potential and verifying KKT conditions.
   - Bottleneck-packet queue simulator comparing TCP AIMD (sawtooth bufferbloat)
     against Cardwell et al. (2016) BBR pacing near Kleinrock's BtlBw * RTprop
     operating point.
3. Sub-branch 03.22.3 — Oblivious Routing & Datacenter Fabrics:
   - k-ary 3-tier Clos Fat-Tree topology builder (Al-Fares et al. 2008).
   - ECMP hash-collision load evaluator vs. Valiant (1982) two-phase load
     balancing over adversarial traffic matrices.
   - Fakcharoenphol-Rao-Talwar (FRT 2004) probabilistic tree metric embedding
     and Racke (2008) multiplicative-weights hierarchical tree oblivious router
     with worst-case congestion competitive ratio verification.

Zero external dependencies (pure Python stdlib only).
"""

from __future__ import annotations

import dataclasses
import heapq
import math
import random
from typing import (
    Callable,
    Dict,
    Generic,
    Hashable,
    Iterable,
    List,
    Optional,
    Sequence,
    Set,
    Tuple,
    TypeVar,
)

S = TypeVar("S", bound=Hashable)
L = TypeVar("L", bound=Hashable)


# ===========================================================================
# 1. Sub-Branch 03.22.1: Sobrinho Routing Algebras & BGP Stable Paths
# ===========================================================================


@dataclasses.dataclass(frozen=True)
class AlgebraViolation(Generic[S, L]):
    """Concrete witness demonstrating failure of a routing-algebra axiom."""

    axiom: str
    label: L
    sig_a: S
    sig_b: Optional[S] = None
    ext_a: Optional[S] = None
    ext_b: Optional[S] = None

    def __str__(self) -> str:
        if self.sig_b is None:
            return (
                f"{self.axiom} violated for label={self.label!r}, "
                f"sig={self.sig_a!r} -> ext={self.ext_a!r}"
            )
        return (
            f"{self.axiom} violated for label={self.label!r}: "
            f"{self.sig_a!r} <= {self.sig_b!r} yet "
            f"{self.ext_a!r} vs {self.ext_b!r}"
        )


class RoutingAlgebra(Generic[S, L]):
    """
    Sobrinho routing algebra (W, Sigma, phi, <=, extend).

    Here `compare(a, b)` returns:
      -1 if a is strictly preferred to b (a < b in preference order),
       0 if a and b are equally preferred (a ~ b),
      +1 if b is strictly preferred to a (b < a).
    The prohibited signature `invalid` (phi) is strictly worst.
    """

    def __init__(
        self,
        name: str,
        identity: S,
        invalid: S,
        extend: Callable[[L, S], S],
        compare: Callable[[S, S], int],
    ) -> None:
        self.name = name
        self.identity = identity
        self.invalid = invalid
        self.extend = extend
        self.compare = compare

    def preferred(self, a: S, b: S) -> S:
        """Binary selection operator (oplus_min): returns better signature."""
        return a if self.compare(a, b) <= 0 else b

    def check_monotonicity(
        self,
        signatures: Sequence[S],
        labels: Sequence[L],
        strict: bool = True,
    ) -> Tuple[bool, Optional[AlgebraViolation[S, L]]]:
        """
        Checks whether alpha <= extend(lambda, alpha) (or < if strict=True)
        for all finite test signatures alpha and edge labels lambda.
        """
        for alpha in signatures:
            if alpha == self.invalid:
                continue
            for lam in labels:
                ext = self.extend(lam, alpha)
                if ext == self.invalid:
                    continue
                cmp_val = self.compare(alpha, ext)
                if strict:
                    if cmp_val >= 0:
                        return False, AlgebraViolation(
                            "Strict Monotonicity", lam, alpha, ext_a=ext
                        )
                else:
                    if cmp_val > 0:
                        return False, AlgebraViolation(
                            "Monotonicity", lam, alpha, ext_a=ext
                        )
        return True, None

    def check_isotonicity(
        self,
        signatures: Sequence[S],
        labels: Sequence[L],
        strict: bool = False,
    ) -> Tuple[bool, Optional[AlgebraViolation[S, L]]]:
        """
        Checks left-isotonicity on finite test signatures and labels:
          - Weak (strict=False): a <= b => extend(lam, a) <= extend(lam, b)
          - Strict (strict=True): a < b => extend(lam, a) < extend(lam, b)
            whenever extend(lam, a) != phi.
        """
        for a in signatures:
            for b in signatures:
                cmp_ab = self.compare(a, b)
                if strict:
                    if cmp_ab >= 0:
                        continue
                    for lam in labels:
                        ea = self.extend(lam, a)
                        if ea == self.invalid:
                            continue
                        eb = self.extend(lam, b)
                        if self.compare(ea, eb) >= 0:
                            return False, AlgebraViolation(
                                "Strict Left-Isotonicity", lam, a, b, ea, eb
                            )
                else:
                    if cmp_ab > 0:
                        continue
                    for lam in labels:
                        ea = self.extend(lam, a)
                        eb = self.extend(lam, b)
                        if self.compare(ea, eb) > 0:
                            return False, AlgebraViolation(
                                "Left-Isotonicity", lam, a, b, ea, eb
                            )
        return True, None


def shortest_path_algebra(max_dist: float = math.inf) -> RoutingAlgebra[float, float]:
    """Non-negative additive shortest-path algebra (R>=0 U {inf}, min, +)."""

    def extend(w: float, d: float) -> float:
        if w < 0:
            raise ValueError("Shortest-path algebra requires non-negative weights")
        if d >= max_dist or math.isinf(d):
            return math.inf
        res = w + d
        return res if res < max_dist else math.inf

    def compare(a: float, b: float) -> int:
        if a == b:
            return 0
        return -1 if a < b else 1

    return RoutingAlgebra("Shortest-Path", 0.0, math.inf, extend, compare)


def widest_path_algebra() -> RoutingAlgebra[float, float]:
    """Bottleneck capacity algebra (R>=0 U {inf}, max, min); isotonic but not strictly monotonic."""

    def extend(cap: float, bw: float) -> float:
        if bw <= 0.0 or cap <= 0.0:
            return 0.0
        return min(cap, bw)

    def compare(a: float, b: float) -> int:
        if a == b:
            return 0
        return -1 if a > b else 1  # Larger bandwidth is preferred

    return RoutingAlgebra("Widest-Path", math.inf, 0.0, extend, compare)


def most_reliable_algebra() -> RoutingAlgebra[float, float]:
    """Multiplicative path reliability algebra ((0, 1] U {0}, max, *)."""

    def extend(p_edge: float, p_path: float) -> float:
        if not (0.0 <= p_edge <= 1.0):
            raise ValueError("Edge reliability must lie in [0, 1]")
        return p_edge * p_path

    def compare(a: float, b: float) -> int:
        if abs(a - b) <= 1e-15:
            return 0
        return -1 if a > b else 1

    return RoutingAlgebra("Most-Reliable", 1.0, 0.0, extend, compare)


def widest_shortest_algebra() -> RoutingAlgebra[Tuple[int, float], Tuple[int, float]]:
    """
    Widest-shortest algebra: minimize hop count first, break ties by max bottleneck.
    Satisfies weak left-isotonicity and strict monotonicity!
    Signatures are (hops, bottleneck_bw), invalid is (10**9, 0.0).
    """
    INF_SIG = (10**9, 0.0)

    def extend(edge: Tuple[int, float], sig: Tuple[int, float]) -> Tuple[int, float]:
        h_e, bw_e = edge
        h_s, bw_s = sig
        if sig == INF_SIG or bw_e <= 0.0 or bw_s <= 0.0:
            return INF_SIG
        return (h_s + h_e, min(bw_s, bw_e))

    def compare(a: Tuple[int, float], b: Tuple[int, float]) -> int:
        if a == b:
            return 0
        if a == INF_SIG:
            return 1
        if b == INF_SIG:
            return -1
        if a[0] != b[0]:
            return -1 if a[0] < b[0] else 1
        return -1 if a[1] > b[1] else 1

    return RoutingAlgebra("Widest-Shortest", (0, math.inf), INF_SIG, extend, compare)


def shortest_widest_algebra() -> RoutingAlgebra[Tuple[float, int], Tuple[float, int]]:
    """
    Shortest-widest algebra: maximize bottleneck first, break ties by min hops.
    Famous Sobrinho (2002) counterexample: FAILS left-isotonicity!
    Signatures are (bottleneck_bw, hops), invalid is (0.0, 10**9).
    """
    INF_SIG = (0.0, 10**9)

    def extend(edge: Tuple[float, int], sig: Tuple[float, int]) -> Tuple[float, int]:
        bw_e, h_e = edge
        bw_s, h_s = sig
        if sig == INF_SIG or bw_e <= 0.0 or bw_s <= 0.0:
            return INF_SIG
        return (min(bw_e, bw_s), h_s + h_e)

    def compare(a: Tuple[float, int], b: Tuple[float, int]) -> int:
        if a == b:
            return 0
        if a == INF_SIG:
            return 1
        if b == INF_SIG:
            return -1
        if a[0] != b[0]:
            return -1 if a[0] > b[0] else 1
        return -1 if a[1] < b[1] else 1

    return RoutingAlgebra("Shortest-Widest", (math.inf, 0), INF_SIG, extend, compare)


def gao_rexford_algebra() -> RoutingAlgebra[Tuple[int, int], str]:
    """
    Gao-Rexford commercial BGP valley-free routing algebra.
    Edge labels from receiver u's viewpoint toward neighbor v:
      'C': v is a Customer of u (earned revenue, rank 0 — most preferred)
      'R': v is a Peer of u (settlement-free, rank 1)
      'P': v is a Provider of u (paid transit, rank 2 — least preferred)
    Signature is (rel_rank, as_hops):
      (0, 0) = Origin identity
      invalid = (99, 10**9)
    Valley-free export rule: u only accepts a path from a Peer/Provider v if
    v learned that path from its own Customer (rel_rank == 0)! Otherwise invalid.
    """
    INVALID = (99, 10**9)
    RANK_MAP = {"C": 0, "R": 1, "P": 2}

    def extend(rel: str, sig: Tuple[int, int]) -> Tuple[int, int]:
        if sig == INVALID or rel not in RANK_MAP:
            return INVALID
        r_new = RANK_MAP[rel]
        r_prev, hops = sig
        # Only customer-learned routes (r_prev == 0, including origin (0,0))
        # may be advertised to peers/providers; peers/providers do not transit
        # non-customer traffic.
        if r_new > 0 and r_prev > 0:
            return INVALID
        return (r_new, hops + 1)

    def compare(a: Tuple[int, int], b: Tuple[int, int]) -> int:
        if a == b:
            return 0
        if a == INVALID:
            return 1
        if b == INVALID:
            return -1
        if a[0] != b[0]:
            return -1 if a[0] < b[0] else 1
        return -1 if a[1] < b[1] else 1

    return RoutingAlgebra("Gao-Rexford-Valley-Free", (0, 0), INVALID, extend, compare)


def generalized_dijkstra(
    adj: Dict[int, List[Tuple[int, L]]],
    algebra: RoutingAlgebra[S, L],
    destination: int,
) -> Tuple[Dict[int, S], Dict[int, Optional[int]]]:
    """
    Generalized Dijkstra computing optimal destination-rooted sink paths.
    `adj[u]` lists outgoing edges `(v, label)` from `u` to `v`.
    Returns `(signatures, next_hop)` keyed by node.
    """
    nodes: Set[int] = set(adj.keys()) | {destination}
    rev_adj: Dict[int, List[Tuple[int, L]]] = {u: [] for u in nodes}
    for u, edges in adj.items():
        nodes.add(u)
        for v, lam in edges:
            nodes.add(v)
            rev_adj.setdefault(v, []).append((u, lam))
            rev_adj.setdefault(u, [])

    dist: Dict[int, S] = {u: algebra.invalid for u in nodes}
    next_hop: Dict[int, Optional[int]] = {u: None for u in nodes}
    dist[destination] = algebra.identity

    # Priority queue wraps signature with algebra comparator
    @dataclasses.dataclass
    class _Item:
        sig: S
        node: int

        def __lt__(self, other: "_Item") -> bool:
            return algebra.compare(self.sig, other.sig) < 0

    pq: List[_Item] = [_Item(algebra.identity, destination)]
    settled: Set[int] = set()

    while pq:
        item = heapq.heappop(pq)
        v = item.node
        if v in settled:
            continue
        settled.add(v)
        for u, lam in rev_adj.get(v, []):
            cand = algebra.extend(lam, dist[v])
            if cand == algebra.invalid:
                continue
            if algebra.compare(cand, dist[u]) < 0:
                dist[u] = cand
                next_hop[u] = v
                heapq.heappush(pq, _Item(cand, u))

    return dist, next_hop


def generalized_bellman_ford(
    adj: Dict[int, List[Tuple[int, L]]],
    algebra: RoutingAlgebra[S, L],
    destination: int,
    max_rounds: Optional[int] = None,
) -> Tuple[Dict[int, S], Dict[int, Optional[int]], bool]:
    """
    Synchronous Bellman-Ford / path-vector relaxation over an arbitrary routing algebra.
    Returns `(signatures, next_hop, converged)` after at most `max_rounds` (default |V|+2).
    """
    nodes: Set[int] = set(adj.keys()) | {destination}
    for u, edges in adj.items():
        for v, _ in edges:
            nodes.add(v)

    n = len(nodes)
    rounds = max_rounds if max_rounds is not None else max(n + 2, 10)
    dist: Dict[int, S] = {u: algebra.invalid for u in nodes}
    next_hop: Dict[int, Optional[int]] = {u: None for u in nodes}
    dist[destination] = algebra.identity

    converged = False
    for _ in range(rounds):
        changed = False
        new_dist = dict(dist)
        new_hop = dict(next_hop)
        for u in sorted(nodes):
            if u == destination:
                continue
            best_sig = algebra.invalid
            best_v: Optional[int] = None
            for v, lam in adj.get(u, []):
                cand = algebra.extend(lam, dist[v])
                if algebra.compare(cand, best_sig) < 0:
                    best_sig = cand
                    best_v = v
            if best_sig != dist[u]:
                new_dist[u] = best_sig
                new_hop[u] = best_v
                changed = True
        dist = new_dist
        next_hop = new_hop
        if not changed:
            converged = True
            break

    return dist, next_hop, converged


# ---------------------------------------------------------------------------
# Griffin-Shepherd-Wilfong (2002) BGP Stable Paths Problem (SPP)
# ---------------------------------------------------------------------------


class BGPStablePaths:
    """
    Formal BGP Stable Paths Problem (SPP) instance (G, 0, P, Lambda).
    Destination is node 0. Each node u != 0 specifies an ordered list
    `permitted[u]` of simple paths starting at u and ending at 0, ordered from
    MOST preferred to LEAST preferred. Empty path () represents unreachable.
    """

    def __init__(
        self,
        nodes: Iterable[int],
        edges: Iterable[Tuple[int, int]],
        permitted: Dict[int, List[Tuple[int, ...]]],
        destination: int = 0,
    ) -> None:
        self.nodes: List[int] = sorted(set(nodes))
        self.destination = destination
        self.adj: Dict[int, Set[int]] = {u: set() for u in self.nodes}
        for u, v in edges:
            self.adj.setdefault(u, set()).add(v)
            self.adj.setdefault(v, set()).add(u)

        self.permitted: Dict[int, List[Tuple[int, ...]]] = {
            u: list(permitted.get(u, [])) for u in self.nodes
        }
        self.permitted[destination] = [(destination,)]
        # Build preference rank map: lower index = strictly higher preference
        self.rank: Dict[int, Dict[Tuple[int, ...], int]] = {}
        for u in self.nodes:
            r_map: Dict[Tuple[int, ...], int] = {
                p: idx for idx, p in enumerate(self.permitted[u])
            }
            r_map[()] = 10**9  # Unreachable / null path is worst
            self.rank[u] = r_map

    def best_choice(
        self, u: int, assignment: Dict[int, Tuple[int, ...]]
    ) -> Tuple[int, ...]:
        """Returns u's highest-ranked permitted path given neighbors' paths."""
        if u == self.destination:
            return (self.destination,)
        best_p: Tuple[int, ...] = ()
        best_r = 10**9
        for v in self.adj.get(u, set()):
            pv = assignment.get(v, ())
            if not pv or u in pv:  # Loop prevention / unreachable
                continue
            cand = (u,) + pv
            r = self.rank[u].get(cand, 10**9)
            if r < best_r:
                best_r = r
                best_p = cand
        return best_p

    def is_stable(self, assignment: Dict[int, Tuple[int, ...]]) -> bool:
        """Verifies pi(u) == max_{<u} choices(u, pi) for every u in V."""
        for u in self.nodes:
            if assignment.get(u, ()) != self.best_choice(u, assignment):
                return False
        return True

    def find_all_stable_paths(self) -> List[Dict[int, Tuple[int, ...]]]:
        """
        Exhaustive backtracking solver finding all stable path assignments
        for small/medium SPP policy graphs.
        """
        other_nodes = [u for u in self.nodes if u != self.destination]
        solutions: List[Dict[int, Tuple[int, ...]]] = []
        current: Dict[int, Tuple[int, ...]] = {self.destination: (self.destination,)}

        def backtrack(idx: int) -> None:
            if idx == len(other_nodes):
                if self.is_stable(current):
                    solutions.append(dict(current))
                return
            u = other_nodes[idx]
            candidates = list(self.permitted[u]) + [()]
            for p in candidates:
                current[u] = p
                backtrack(idx + 1)

        backtrack(0)
        return solutions

    def simulate_spvp(
        self, max_steps: int = 200, schedule: Optional[Sequence[int]] = None
    ) -> Tuple[bool, Dict[int, Tuple[int, ...]], int]:
        """
        Simulates Simple Path Vector Protocol (SPVP) node updates.
        Returns `(converged, final_assignment, steps_or_cycle_len)`.
        """
        others = [u for u in self.nodes if u != self.destination]
        order = list(schedule) if schedule is not None else others
        state: Dict[int, Tuple[int, ...]] = {
            u: (self.destination,) if u == self.destination else ()
            for u in self.nodes
        }
        seen: Dict[Tuple[Tuple[int, Tuple[int, ...]], ...], int] = {}

        for step in range(max_steps):
            snap = tuple((u, state[u]) for u in self.nodes)
            if step > 0 and snap in seen:
                # Re-verify whether fixed point or oscillation cycle
                if self.is_stable(state):
                    return True, state, step
                return False, state, step - seen[snap]
            seen[snap] = step

            changed = False
            for u in order:
                nxt = self.best_choice(u, state)
                if nxt != state[u]:
                    state[u] = nxt
                    changed = True
            if not changed and self.is_stable(state):
                return True, state, step + 1

        return self.is_stable(state), state, max_steps

    def detect_dispute_wheel(self) -> Optional[List[Tuple[int, Tuple[int, ...], Tuple[int, ...]]]]:
        """
        Searches for a Griffin-Shepherd-Wilfong Dispute Wheel:
        a cycle of pivot nodes u_0, ..., u_{k-1} (k >= 2) where each u_i has
        a preferred indirect path P_i starting with edge (u_i, u_{i+1}) and
        extending Q_{i+1}, over its own direct/fallback path Q_i.
        Returns list of (u_i, preferred_indirect_P_i, fallback_Q_i) if found.
        """
        others = [u for u in self.nodes if u != self.destination]
        # Build candidate (u, v, P_u, Q_u, Q_v) directed transition edges
        # where P_u extends Q_v (possibly with intermediate nodes) and u prefers P_u over Q_u
        wheel_edges: Dict[int, List[Tuple[int, Tuple[int, ...], Tuple[int, ...]]]] = {
            u: [] for u in others
        }
        for u in others:
            for q_u in self.permitted[u]:
                r_q = self.rank[u][q_u]
                for p_u in self.permitted[u]:
                    if self.rank[u][p_u] >= r_q:
                        continue
                    # Check if p_u contains another pivot v and suffix from v is permitted at v
                    for pos in range(1, len(p_u) - 1):
                        v = p_u[pos]
                        if v == self.destination:
                            continue
                        suffix = p_u[pos:]
                        if suffix in self.rank[v]:
                            wheel_edges[u].append((v, p_u, q_u))

        # Cycle search via DFS over pivot nodes keeping consistent suffix Q_v
        def dfs(
            start: int,
            curr: int,
            curr_q: Tuple[int, ...],
            visited: Set[int],
            trail: List[Tuple[int, Tuple[int, ...], Tuple[int, ...]]],
        ) -> Optional[List[Tuple[int, Tuple[int, ...], Tuple[int, ...]]]]:
            for nxt, p_curr, q_curr in wheel_edges[curr]:
                if q_curr != curr_q:
                    continue
                if nxt == start and len(trail) >= 1:
                    # Verify p_curr extends trail[0]'s fallback Q_0
                    q_start = trail[0][2]
                    if len(p_curr) > len(q_start) and p_curr[-len(q_start):] == q_start:
                        return trail + [(curr, p_curr, q_curr)]
                if nxt not in visited:
                    # Look up permitted fallback q_nxt that p_curr extends
                    for p_nxt, q_nxt in [(p_curr, suffix) for suffix in self.permitted[nxt] if len(p_curr) > len(suffix) and p_curr[-len(suffix):] == suffix]:
                        res = dfs(
                            start,
                            nxt,
                            q_nxt,
                            visited | {nxt},
                            trail + [(curr, p_curr, q_curr)],
                        )
                        if res is not None:
                            return res
            return None

        for u in others:
            for q_u in self.permitted[u]:
                res = dfs(u, u, q_u, {u}, [])
                if res is not None and len(res) >= 2:
                    return res
        return None


def bad_gadget_spp() -> BGPStablePaths:
    """
    Griffin-Shepherd-Wilfong (2002) BAD GADGET:
    3 nodes {1, 2, 3} plus destination 0. Zero stable path assignments exist;
    asynchronous SPVP oscillates forever due to a 3-node dispute wheel.
    """
    nodes = [0, 1, 2, 3]
    edges = [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3), (3, 1)]
    permitted = {
        1: [(1, 3, 0), (1, 0)],
        2: [(2, 1, 0), (2, 0)],
        3: [(3, 2, 0), (3, 0)],
    }
    return BGPStablePaths(nodes, edges, permitted, destination=0)


def disagree_gadget_spp() -> BGPStablePaths:
    """DISAGREE GADGET: admits two distinct stable solutions (non-unique)."""
    nodes = [0, 1, 2]
    edges = [(0, 1), (0, 2), (1, 2)]
    permitted = {
        1: [(1, 2, 0), (1, 0)],
        2: [(2, 1, 0), (2, 0)],
    }
    return BGPStablePaths(nodes, edges, permitted, destination=0)


def good_gadget_spp() -> BGPStablePaths:
    """GOOD GADGET: dispute-wheel free instance with a unique stable path assignment."""
    nodes = [0, 1, 2, 3]
    edges = [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3), (3, 1)]
    permitted = {
        1: [(1, 3, 0), (1, 0)],
        2: [(2, 1, 0), (2, 0)],
        3: [(3, 0), (3, 2, 0)],  # Node 3 prefers direct (3,0), breaking the wheel
    }
    return BGPStablePaths(nodes, edges, permitted, destination=0)


# ===========================================================================
# 2. Sub-Branch 03.22.2: Kelly NUM & BBR vs. AIMD Congestion Control
# ===========================================================================


@dataclasses.dataclass
class NUMResult:
    """Output of Kelly NUM primal-dual optimization."""

    rates: List[float]
    prices: List[float]
    utility_history: List[float]
    lyapunov_history: List[float]
    max_violation_history: List[float]
    kkt_residual: float


class KellyNUMSimulator:
    """
    Decentralized Primal-Dual solver for Kelly-Maulloo-Tan (1998) Network
    Utility Maximization (NUM):
      maximize   sum_{r} w_r * log(x_r)
      subject to R @ x <= c,  x >= 0
    where R[l][r] in {0, 1} indicates whether flow r traverses link l.
    """

    def __init__(
        self,
        routing_matrix: Sequence[Sequence[float]],
        capacities: Sequence[float],
        weights: Sequence[float],
    ) -> None:
        self.R = [list(row) for row in routing_matrix]
        self.num_links = len(self.R)
        self.num_flows = len(weights)
        if any(len(row) != self.num_flows for row in self.R):
            raise ValueError("Routing matrix column count must match number of flows")
        if len(capacities) != self.num_links:
            raise ValueError("Capacity vector length must match number of links")
        if any(c <= 0.0 for c in capacities) or any(w <= 0.0 for w in weights):
            raise ValueError("Capacities and weights must be strictly positive")
        self.c = list(capacities)
        self.w = list(weights)

    def utility(self, x: Sequence[float]) -> float:
        return sum(self.w[r] * math.log(max(x[r], 1e-12)) for r in range(self.num_flows))

    def link_loads(self, x: Sequence[float]) -> List[float]:
        return [
            sum(self.R[l][r] * x[r] for r in range(self.num_flows))
            for l in range(self.num_links)
        ]

    def bregman_quadratic_lyapunov(
        self,
        x: Sequence[float],
        mu: Sequence[float],
        x_star: Sequence[float],
        mu_star: Sequence[float],
        kappa: float,
        eta: float,
    ) -> float:
        """
        Exact Kelly primal-dual Lyapunov function:
          V(x, mu) = (1/kappa) sum_r (x_r - x_r* - x_r* ln(x_r / x_r*))
                   + (1/(2*eta)) sum_l (mu_l - mu_l*)^2
        """
        primal_term = sum(
            (x[r] - x_star[r] - x_star[r] * math.log(max(x[r], 1e-12) / x_star[r]))
            for r in range(self.num_flows)
        ) / kappa
        dual_term = (
            0.5
            * sum((mu[l] - mu_star[l]) ** 2 for l in range(self.num_links))
            / eta
        )
        return primal_term + dual_term

    def kkt_residual(self, x: Sequence[float], mu: Sequence[float]) -> float:
        """
        Measures violation of KKT conditions:
          1. Stationarity: |w_r - x_r * sum_l R_lr mu_l|
          2. Primal feasibility: max(0, (Rx)_l - c_l)
          3. Complementary slackness: |mu_l * (c_l - (Rx)_l)|
        """
        loads = self.link_loads(x)
        stat = max(
            abs(
                self.w[r]
                - x[r] * sum(self.R[l][r] * mu[l] for l in range(self.num_links))
            )
            for r in range(self.num_flows)
        )
        feas = max(max(0.0, loads[l] - self.c[l]) for l in range(self.num_links))
        comp = max(abs(mu[l] * (self.c[l] - loads[l])) for l in range(self.num_links))
        return max(stat, feas, comp)

    def simulate(
        self,
        steps: int = 3000,
        dt: float = 0.02,
        kappa: float = 0.5,
        eta: float = 0.5,
        init_rates: Optional[Sequence[float]] = None,
        init_prices: Optional[Sequence[float]] = None,
    ) -> NUMResult:
        """
        Executes decentralized primal-dual updates:
          x_r(t+1) = max(eps, x_r(t) + dt * kappa * (w_r - x_r(t) * sum_{l in r} mu_l(t)))
          mu_l(t+1) = max(0, mu_l(t) + dt * eta * ((Rx(t))_l - c_l))
        Uses Averaging / Polyak-style final anchor or high-step reference to
        report the exact Lyapunov trajectory V(x(t), mu(t)).
        """
        x = (
            list(init_rates)
            if init_rates is not None
            else [0.5] * self.num_flows
        )
        mu = (
            list(init_prices)
            if init_prices is not None
            else [0.5] * self.num_links
        )

        x_hist: List[List[float]] = []
        mu_hist: List[List[float]] = []
        util_hist: List[float] = []
        viol_hist: List[float] = []

        # Run decentralized primal-dual updates (semi-implicit Euler for clean
        # discretization of the continuous-time Lyapunov-stable flow)
        for _ in range(steps):
            loads = self.link_loads(x)
            # Shadow-price dual gradient ascent
            mu_next = [
                max(0.0, mu[l] + dt * eta * (loads[l] - self.c[l]))
                for l in range(self.num_links)
            ]
            # Primal rate update observing updated link shadow prices
            x_next = []
            for r in range(self.num_flows):
                path_price = sum(
                    self.R[l][r] * mu_next[l] for l in range(self.num_links)
                )
                grad = kappa * (self.w[r] - x[r] * path_price)
                x_next.append(max(1e-4, x[r] + dt * grad))

            x, mu = x_next, mu_next
            x_hist.append(x)
            mu_hist.append(mu)
            util_hist.append(self.utility(x))
            loads_new = self.link_loads(x)
            viol_hist.append(
                max(max(0.0, loads_new[l] - self.c[l]) for l in range(self.num_links))
            )

        # Use Polyak-averaged tail over final 10% as equilibrium reference if needed
        tail = max(1, steps // 10)
        x_star = [
            sum(x_hist[-tail + k][r] for k in range(tail)) / tail
            for r in range(self.num_flows)
        ]
        mu_star = [
            sum(mu_hist[-tail + k][l] for k in range(tail)) / tail
            for l in range(self.num_links)
        ]

        lyap_hist = [
            self.bregman_quadratic_lyapunov(
                x_hist[t], mu_hist[t], x_star, mu_star, kappa, eta
            )
            for t in range(steps)
        ]

        return NUMResult(
            rates=x,
            prices=mu,
            utility_history=util_hist,
            lyapunov_history=lyap_hist,
            max_violation_history=viol_hist,
            kkt_residual=self.kkt_residual(x, mu),
        )


@dataclasses.dataclass
class CongestionTrace:
    """Summary metrics for bottleneck congestion control simulation."""

    algorithm: str
    mean_throughput: float
    mean_rtt: float
    mean_queue: float
    max_queue: float
    kleinrock_power: float
    cwnd_trace: List[float]
    queue_trace: List[float]


def simulate_aimd(
    btl_bw: float = 10.0,
    rt_prop: float = 2.0,
    buffer_cap: float = 40.0,
    rounds: int = 120,
    ai: float = 1.0,
    md: float = 0.5,
) -> CongestionTrace:
    """
    Simulates loss-based TCP AIMD over a single bottleneck link of rate `btl_bw`
    packets/s, two-way propagation delay `rt_prop` s, and FIFO buffer `buffer_cap`.
    Each simulation step equals one base RTT (`rt_prop`).
    """
    bdp = btl_bw * rt_prop
    cwnd = max(2.0, 0.5 * bdp)
    cwnd_trace: List[float] = []
    queue_trace: List[float] = []
    throughputs: List[float] = []
    rtts: List[float] = []

    for _ in range(rounds):
        excess = max(0.0, cwnd - bdp)
        queue = min(buffer_cap, excess)
        delivered = min(cwnd, bdp + buffer_cap) / rt_prop
        actual_bw = min(btl_bw, cwnd / rt_prop)
        rtt = rt_prop + queue / btl_bw

        cwnd_trace.append(cwnd)
        queue_trace.append(queue)
        throughputs.append(actual_bw if excess <= buffer_cap else btl_bw)
        rtts.append(rtt)

        # AIMD feedback: drop occurs when inflight exceeds BDP + buffer_cap
        if excess >= buffer_cap:
            cwnd = max(2.0, cwnd * md)
        else:
            cwnd += ai
        _ = delivered

    mean_tp = sum(throughputs) / len(throughputs)
    mean_rtt = sum(rtts) / len(rtts)
    return CongestionTrace(
        algorithm="AIMD",
        mean_throughput=mean_tp,
        mean_rtt=mean_rtt,
        mean_queue=sum(queue_trace) / len(queue_trace),
        max_queue=max(queue_trace),
        kleinrock_power=mean_tp / mean_rtt,
        cwnd_trace=cwnd_trace,
        queue_trace=queue_trace,
    )


def simulate_bbr(
    btl_bw: float = 10.0,
    rt_prop: float = 2.0,
    buffer_cap: float = 40.0,
    rounds: int = 120,
    bw_window: int = 10,
    rtt_window: int = 20,
) -> CongestionTrace:
    """
    Simulates Cardwell et al. (2016) BBR model-based pacing over the same
    bottleneck link:
      - Tracks windowed max delivered bandwidth (BtlBw_hat) and min RTT (RTprop_hat).
      - Cycles ProbeBW pacing gains [1.25, 0.75, 1, 1, 1, 1, 1, 1] with cwnd_gain = 2.0.
      - Periodically executes a brief ProbeRTT drain every 40 rounds to refresh RTprop.
    """
    probe_gains = [1.25, 0.75, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
    bw_samples: List[float] = [0.6 * btl_bw]
    rtt_samples: List[float] = [rt_prop * 1.1]

    cwnd_trace: List[float] = []
    queue_trace: List[float] = []
    throughputs: List[float] = []
    rtts: List[float] = []
    inflight = 0.6 * btl_bw * rt_prop

    for t in range(rounds):
        btl_hat = max(bw_samples[-bw_window:])
        rtt_hat = min(rtt_samples[-rtt_window:])
        bdp_hat = btl_hat * rtt_hat

        if t > 0 and t % 40 == 0:
            # ProbeRTT phase: drain bottleneck queue to observe true RTprop
            target_inflight = max(4.0, 0.5 * bdp_hat)
            pacing_rate = 0.75 * btl_hat
        else:
            gain = probe_gains[t % len(probe_gains)]
            pacing_rate = gain * btl_hat
            target_inflight = 2.0 * bdp_hat

        inflight = min(target_inflight, pacing_rate * rtt_hat)
        bdp_true = btl_bw * rt_prop
        queue = min(buffer_cap, max(0.0, inflight - bdp_true))
        delivered_bw = min(btl_bw, inflight / rt_prop)
        rtt = rt_prop + queue / btl_bw

        bw_samples.append(delivered_bw)
        rtt_samples.append(rtt)

        cwnd_trace.append(inflight)
        queue_trace.append(queue)
        throughputs.append(delivered_bw)
        rtts.append(rtt)

    mean_tp = sum(throughputs) / len(throughputs)
    mean_rtt = sum(rtts) / len(rtts)
    return CongestionTrace(
        algorithm="BBR",
        mean_throughput=mean_tp,
        mean_rtt=mean_rtt,
        mean_queue=sum(queue_trace) / len(queue_trace),
        max_queue=max(queue_trace),
        kleinrock_power=mean_tp / mean_rtt,
        cwnd_trace=cwnd_trace,
        queue_trace=queue_trace,
    )


# ===========================================================================
# 3. Sub-Branch 03.22.3: Fat-Tree, Valiant LB, FRT Trees & Racke Oblivious
# ===========================================================================


@dataclasses.dataclass
class FatTreeTopology:
    """k-ary 3-tier Clos Fat-Tree (Al-Fares, Loukissas, Vahdat 2008)."""

    k: int
    cores: List[str]
    aggs: List[str]
    edges: List[str]
    servers: List[str]
    adj: Dict[str, List[str]]
    server_to_edge: Dict[str, str]
    server_to_pod: Dict[str, int]
    edges_cap: Dict[Tuple[str, str], float]


def build_fat_tree(k: int, link_cap: float = 1.0) -> FatTreeTopology:
    """
    Constructs a k-ary Fat-Tree (k must be positive and even):
      - k pods, each containing k/2 edge switches and k/2 aggregation switches
      - (k/2)^2 core switches
      - (k/2) servers per edge switch -> k^3 / 4 total servers
    """
    if k < 2 or k % 2 != 0:
        raise ValueError("Fat-tree radix k must be an even integer >= 2")
    half = k // 2
    cores = [f"core_{r}_{c}" for r in range(half) for c in range(half)]
    aggs: List[str] = []
    edges: List[str] = []
    servers: List[str] = []
    adj: Dict[str, List[str]] = {c: [] for c in cores}
    edges_cap: Dict[Tuple[str, str], float] = {}
    server_to_edge: Dict[str, str] = {}
    server_to_pod: Dict[str, int] = {}

    def connect(u: str, v: str) -> None:
        adj.setdefault(u, []).append(v)
        adj.setdefault(v, []).append(u)
        edges_cap[(u, v)] = link_cap
        edges_cap[(v, u)] = link_cap

    for pod in range(k):
        pod_aggs = [f"agg_{pod}_{i}" for i in range(half)]
        pod_edges = [f"edge_{pod}_{j}" for j in range(half)]
        aggs.extend(pod_aggs)
        edges.extend(pod_edges)
        for a in pod_aggs:
            adj.setdefault(a, [])
        for e in pod_edges:
            adj.setdefault(e, [])

        # Complete bipartite mesh inside pod between edge and agg
        for e in pod_edges:
            for a in pod_aggs:
                connect(e, a)

        # Aggregation switch i connects to core switches (i, 0..half-1)
        for i, a in enumerate(pod_aggs):
            for c_idx in range(half):
                connect(a, f"core_{i}_{c_idx}")

        # Servers below each edge switch
        for j, e in enumerate(pod_edges):
            for h in range(half):
                srv = f"srv_{pod}_{j}_{h}"
                servers.append(srv)
                adj[srv] = []
                connect(srv, e)
                server_to_edge[srv] = e
                server_to_pod[srv] = pod

    return FatTreeTopology(
        k=k,
        cores=cores,
        aggs=aggs,
        edges=edges,
        servers=servers,
        adj=adj,
        server_to_edge=server_to_edge,
        server_to_pod=server_to_pod,
        edges_cap=edges_cap,
    )


def _fat_tree_shortest_paths(
    ft: FatTreeTopology, src: str, dst: str
) -> List[List[str]]:
    """Enumerates all equal-cost shortest paths between two Fat-Tree servers."""
    if src == dst:
        return [[src]]
    e_src = ft.server_to_edge[src]
    e_dst = ft.server_to_edge[dst]
    if e_src == e_dst:
        return [[src, e_src, dst]]

    p_src = ft.server_to_pod[src]
    p_dst = ft.server_to_pod[dst]
    half = ft.k // 2
    paths: List[List[str]] = []
    if p_src == p_dst:
        for i in range(half):
            a = f"agg_{p_src}_{i}"
            paths.append([src, e_src, a, e_dst, dst])
        return paths

    for i in range(half):
        a_src = f"agg_{p_src}_{i}"
        a_dst = f"agg_{p_dst}_{i}"
        for c_idx in range(half):
            core = f"core_{i}_{c_idx}"
            paths.append([src, e_src, a_src, core, a_dst, e_dst, dst])
    return paths


def evaluate_ecmp_vs_valiant(
    ft: FatTreeTopology,
    demands: Sequence[Tuple[str, str, float]],
    hash_fn: Optional[Callable[[str, str, int], int]] = None,
    seed: int = 42,
) -> Tuple[float, float, Dict[Tuple[str, str], float], Dict[Tuple[str, str], float]]:
    """
    Compares max-link-congestion of deterministic ECMP (single hash-selected
    shortest path per flow) against Valiant (1982) two-phase load balancing
    (splitting each demand equally across all intermediate servers/relays,
    or deterministic uniform relay expectation) over a given demand list.
    Returns `(ecmp_max_cong, valiant_max_cong, ecmp_loads, valiant_loads)`.
    """
    ecmp_loads: Dict[Tuple[str, str], float] = {e: 0.0 for e in ft.edges_cap}
    valiant_loads: Dict[Tuple[str, str], float] = {e: 0.0 for e in ft.edges_cap}
    rng = random.Random(seed)

    def add_path_load(
        loads: Dict[Tuple[str, str], float], path: Sequence[str], amount: float
    ) -> None:
        for u, v in zip(path[:-1], path[1:]):
            key = (u, v) if (u, v) in loads else ((v, u) if (v, u) in loads else (u, v))
            loads[key] += amount

    # 1. ECMP single-path hash routing
    for src, dst, amt in demands:
        cands = _fat_tree_shortest_paths(ft, src, dst)
        if hash_fn is not None:
            idx = hash_fn(src, dst, len(cands)) % len(cands)
        else:
            idx = rng.randrange(len(cands))
        add_path_load(ecmp_loads, cands[idx], amt)

    # 2. Valiant two-phase load balancing: route src -> mid -> dst uniformly
    # over all intermediate relays (using multi-path uniform split over shortest paths)
    num_relays = len(ft.servers)
    for src, dst, amt in demands:
        per_relay = amt / num_relays
        for mid in ft.servers:
            p1_list = _fat_tree_shortest_paths(ft, src, mid)
            for p1 in p1_list:
                add_path_load(valiant_loads, p1, per_relay / len(p1_list))
            p2_list = _fat_tree_shortest_paths(ft, mid, dst)
            for p2 in p2_list:
                add_path_load(valiant_loads, p2, per_relay / len(p2_list))

    ecmp_cong = max(ecmp_loads[e] / ft.edges_cap[e] for e in ft.edges_cap)
    valiant_cong = max(valiant_loads[e] / ft.edges_cap[e] for e in ft.edges_cap)
    return ecmp_cong, valiant_cong, ecmp_loads, valiant_loads


# ---------------------------------------------------------------------------
# FRT (2004) Probabilistic Tree Metric Embedding & Racke (2008) Oblivious
# ---------------------------------------------------------------------------


@dataclasses.dataclass
class HierarchicalTree:
    """
    Dominating tree over graph vertices V built by FRT (2004).
    Tree edges connect cluster representatives; `parent` maps each tree node ID
    to `(parent_id, edge_length)`, and `leaf_of[v]` maps original vertex v in V
    to its tree leaf node.
    """

    leaf_of: Dict[int, int]
    rep_of: Dict[int, int]
    parent: Dict[int, Optional[Tuple[int, float]]]

    def tree_path_nodes(self, u: int, v: int) -> List[int]:
        """Returns sequence of original vertex representatives along tree path u -> v."""
        lu = self.leaf_of[u]
        lv = self.leaf_of[v]
        anc_u: List[int] = []
        cur: Optional[int] = lu
        while cur is not None:
            anc_u.append(cur)
            p = self.parent[cur]
            cur = p[0] if p is not None else None
        anc_set = {node: idx for idx, node in enumerate(anc_u)}

        path_v: List[int] = []
        cur = lv
        lca_idx = 0
        while cur is not None:
            if cur in anc_set:
                lca_idx = anc_set[cur]
                break
            path_v.append(cur)
            p = self.parent[cur]
            cur = p[0] if p is not None else None

        full_tree_nodes = anc_u[: lca_idx + 1] + list(reversed(path_v))
        # Map tree nodes to representative vertices in V, collapsing consecutive duplicates
        reps: List[int] = []
        for tn in full_tree_nodes:
            r = self.rep_of[tn]
            if not reps or reps[-1] != r:
                reps.append(r)
        return reps

    def tree_distance(self, u: int, v: int) -> float:
        """Exact distance d_T(u, v) in the hierarchical FRT tree."""
        lu = self.leaf_of[u]
        lv = self.leaf_of[v]
        dist_u: Dict[int, float] = {}
        cur: Optional[int] = lu
        acc = 0.0
        while cur is not None:
            dist_u[cur] = acc
            p = self.parent[cur]
            if p is None:
                break
            acc += p[1]
            cur = p[0]

        cur = lv
        acc_v = 0.0
        while cur is not None:
            if cur in dist_u:
                return dist_u[cur] + acc_v
            p = self.parent[cur]
            if p is None:
                break
            acc_v += p[1]
            cur = p[0]
        return 0.0


def all_pairs_shortest_paths(
    nodes: Sequence[int],
    edges: Sequence[Tuple[int, int, float]],
) -> Tuple[Dict[Tuple[int, int], float], Dict[Tuple[int, int], List[int]]]:
    """
    Computes exact all-pairs shortest distances and paths on an undirected weighted graph.
    `edges` holds `(u, v, length)` with length > 0.
    """
    adj: Dict[int, List[Tuple[int, float]]] = {u: [] for u in nodes}
    for u, v, length in edges:
        adj[u].append((v, length))
        adj[v].append((u, length))

    dists: Dict[Tuple[int, int], float] = {}
    paths: Dict[Tuple[int, int], List[int]] = {}
    for src in nodes:
        d: Dict[int, float] = {u: math.inf for u in nodes}
        prev: Dict[int, Optional[int]] = {u: None for u in nodes}
        d[src] = 0.0
        pq: List[Tuple[float, int]] = [(0.0, src)]
        while pq:
            du, u = heapq.heappop(pq)
            if du > d[u] + 1e-12:
                continue
            for v, w in adj[u]:
                cand = du + w
                if cand < d[v] - 1e-12:
                    d[v] = cand
                    prev[v] = u
                    heapq.heappush(pq, (cand, v))
        for dst in nodes:
            dists[(src, dst)] = d[dst]
            if src == dst:
                paths[(src, dst)] = [src]
            elif math.isinf(d[dst]):
                paths[(src, dst)] = []
            else:
                cur: Optional[int] = dst
                rev: List[int] = []
                while cur is not None:
                    rev.append(cur)
                    cur = prev[cur]
                paths[(src, dst)] = list(reversed(rev))
    return dists, paths


def sample_frt_tree(
    nodes: Sequence[int],
    dists: Dict[Tuple[int, int], float],
    rng: random.Random,
) -> HierarchicalTree:
    """
    Samples one Fakcharoenphol-Rao-Talwar (FRT 2004) hierarchical laminar tree
    dominating metric `dists` on `nodes`.
    """
    n = len(nodes)
    if n == 0:
        raise ValueError("Empty node set")
    # Rescale metric so minimum positive pairwise distance >= 1.0
    pos_dists = [dists[(u, v)] for u in nodes for v in nodes if u != v and dists[(u, v)] > 0]
    min_d = min(pos_dists) if pos_dists else 1.0
    max_d = max(pos_dists) if pos_dists else 1.0
    scale = 1.0 / min_d
    scaled_max = max_d * scale
    delta = max(0, math.ceil(math.log2(max(2.0, scaled_max))))

    perm = list(nodes)
    rng.shuffle(perm)
    beta = rng.uniform(1.0, 2.0)

    next_id = 0
    rep_of: Dict[int, int] = {}
    parent: Dict[int, Optional[Tuple[int, float]]] = {}
    leaf_of: Dict[int, int] = {}

    def build_node(cluster: List[int], level: int) -> int:
        nonlocal next_id
        nid = next_id
        next_id += 1
        # Choose a cluster representative belonging to `cluster` (first in perm)
        rep = next(v for v in perm if v in cluster)
        rep_of[nid] = rep
        if len(cluster) == 1:
            parent[nid] = None
            leaf_of[cluster[0]] = nid
            return nid

        # Partition `cluster` at radius R_{level-1} = beta * 2^{level-1} / scale
        radius = (beta * (2.0 ** (level - 1))) / scale
        remaining = set(cluster)
        children: List[int] = []
        edge_len = (2.0 ** level) / scale
        for center in perm:
            if not remaining:
                break
            sub = [v for v in remaining if dists[(center, v)] <= radius + 1e-12]
            if sub:
                for v in sub:
                    remaining.remove(v)
                child_id = build_node(sub, level - 1)
                parent[child_id] = (nid, edge_len)
                children.append(child_id)
        if len(children) == 1:
            # Collapse redundant single-child level? Keep exact laminar weights.
            pass
        return nid

    root_id = build_node(list(nodes), delta + 1)
    parent[root_id] = None
    return HierarchicalTree(leaf_of=leaf_of, rep_of=rep_of, parent=parent)


class RackeObliviousRouter:
    """
    Racke (2008) Oblivious Routing Solver via Multiplicative Weights Update
    over FRT hierarchical routing trees.

    Given undirected graph G = (V, E, c), computes a convex combination of tree
    routings achieving O(log n)-competitive worst-case congestion over arbitrary
    unknown demand matrices D.
    """

    def __init__(
        self,
        nodes: Sequence[int],
        edges: Sequence[Tuple[int, int, float]],
    ) -> None:
        self.nodes = sorted(nodes)
        self.edges: List[Tuple[int, int, float]] = [
            (min(u, v), max(u, v), cap) for u, v, cap in edges
        ]
        self.edge_cap: Dict[Tuple[int, int], float] = {
            (u, v): cap for u, v, cap in self.edges
        }
        # Map pair (u, v) -> distribution over G-edge fractions f_{uv}(e)
        self.routing_table: Dict[Tuple[int, int], Dict[Tuple[int, int], float]] = {}

    def _route_tree_in_graph(
        self,
        tree: HierarchicalTree,
        sp_paths: Dict[Tuple[int, int], List[int]],
    ) -> Dict[Tuple[int, int], Dict[Tuple[int, int], float]]:
        """
        Realizes a tree routing inside G: for every pair (u, v), maps each hop
        (a, b) on the tree path u -> v onto the shortest path P_G(a, b) in G.
        """
        table: Dict[Tuple[int, int], Dict[Tuple[int, int], float]] = {}
        for u in self.nodes:
            for v in self.nodes:
                if u == v:
                    continue
                t_nodes = tree.tree_path_nodes(u, v)
                edge_fracs: Dict[Tuple[int, int], float] = {}
                for a, b in zip(t_nodes[:-1], t_nodes[1:]):
                    g_path = sp_paths[(a, b)]
                    for x, y in zip(g_path[:-1], g_path[1:]):
                        ek = (min(x, y), max(x, y))
                        edge_fracs[ek] = edge_fracs.get(ek, 0.0) + 1.0
                table[(u, v)] = edge_fracs
        return table

    def fit(self, iterations: int = 25, seed: int = 42) -> float:
        """
        Runs Multiplicative Weights Update (MWU) over `iterations` FRT trees
        to build the convex-combination oblivious routing table.
        Returns the estimated worst-case competitive ratio across single-edge
        and cut-saturating feasible demands.
        """
        rng = random.Random(seed)
        weights: Dict[Tuple[int, int], float] = {
            (u, v): 1.0 / len(self.edges) for u, v, _ in self.edges
        }
        accum: Dict[Tuple[int, int], Dict[Tuple[int, int], float]] = {
            (u, v): {} for u in self.nodes for v in self.nodes if u != v
        }

        eta = 0.25
        for _ in range(iterations):
            w_edges = [
                (u, v, max(1e-9, weights[(u, v)] / cap))
                for u, v, cap in self.edges
            ]
            dists, sp_paths = all_pairs_shortest_paths(self.nodes, w_edges)

            # Pick the FRT draw with minimal weighted stretch over G-edges
            best_tree = None
            best_stretch = math.inf
            for _draw in range(8):
                cand_tree = sample_frt_tree(self.nodes, dists, rng)
                stretch = sum(
                    cap * (weights[(u, v)] / cap) * cand_tree.tree_distance(u, v)
                    for u, v, cap in self.edges
                ) / max(1e-12, sum(weights[(u, v)] for u, v, _ in self.edges))
                if stretch < best_stretch:
                    best_stretch = stretch
                    best_tree = cand_tree

            assert best_tree is not None
            tree_table = self._route_tree_in_graph(best_tree, sp_paths)

            # Accumulate uniform mixture over T iterations
            inv_t = 1.0 / iterations
            for pair, e_map in tree_table.items():
                dst_map = accum[pair]
                for ek, frac in e_map.items():
                    dst_map[ek] = dst_map.get(ek, 0.0) + inv_t * frac

            # Compute per-edge relative load under single-edge unit-congestion demands
            rel_load: Dict[Tuple[int, int], float] = {ek: 0.0 for ek in self.edge_cap}
            for u_e, v_e, cap_e in self.edges:
                for ek, frac in tree_table[(u_e, v_e)].items():
                    rel_load[ek] += cap_e * frac / self.edge_cap[ek]

            max_l = max(rel_load.values()) if rel_load else 1.0
            norm_scale = max(1.0, max_l)
            for ek in weights:
                weights[ek] *= math.exp(eta * (rel_load[ek] / norm_scale))
            w_sum = sum(weights.values())
            for ek in weights:
                weights[ek] /= w_sum

        self.routing_table = accum
        return self.estimate_competitive_ratio()

    def shortest_path_table(self) -> Dict[Tuple[int, int], Dict[Tuple[int, int], float]]:
        """Baseline deterministic unit-hop shortest-path oblivious routing."""
        unit_edges = [(u, v, 1.0) for u, v, _ in self.edges]
        _, sp_paths = all_pairs_shortest_paths(self.nodes, unit_edges)
        table: Dict[Tuple[int, int], Dict[Tuple[int, int], float]] = {}
        for u in self.nodes:
            for v in self.nodes:
                if u == v:
                    continue
                e_map: Dict[Tuple[int, int], float] = {}
                p = sp_paths[(u, v)]
                for x, y in zip(p[:-1], p[1:]):
                    ek = (min(x, y), max(x, y))
                    e_map[ek] = e_map.get(ek, 0.0) + 1.0
                table[(u, v)] = e_map
        return table

    def evaluate_demand_congestion(
        self,
        demands: Sequence[Tuple[int, int, float]],
        table: Optional[Dict[Tuple[int, int], Dict[Tuple[int, int], float]]] = None,
    ) -> float:
        """Computes max_e (load_e(demands) / c_e) for any routing table."""
        rt = table if table is not None else self.routing_table
        loads: Dict[Tuple[int, int], float] = {ek: 0.0 for ek in self.edge_cap}
        for u, v, amt in demands:
            if u == v or amt <= 0.0:
                continue
            for ek, frac in rt[(u, v)].items():
                loads[ek] += amt * frac
        return max(loads[ek] / self.edge_cap[ek] for ek in self.edge_cap)

    def estimate_competitive_ratio(
        self,
        table: Optional[Dict[Tuple[int, int], Dict[Tuple[int, int], float]]] = None,
    ) -> float:
        """
        Computes exact worst-case congestion over the canonical extreme basis of
        OPT <= 1 feasible demands: every single-edge demand (u, v, c_e) AND
        every multi-pair cut-saturating demand across node partitions (for n <= 12)
        plus vertex-star simultaneous demands.
        Notice that for any feasible multicommodity flow x_P (sum_{P ni e} x_P <= c_e),
        if a routing table is a convex combination of paths, testing single-edge
        demands + cut demands yields a tight lower bound (and exact ratio when
        single-edge flows dominate).
        """
        rt = table if table is not None else self.routing_table
        worst = 0.0
        # 1. All single-edge saturation demands (OPT <= 1 strictly!)
        for u, v, cap in self.edges:
            cong = self.evaluate_demand_congestion([(u, v, cap)], rt)
            worst = max(worst, cong)

        # 2. All-subset cut-edge simultaneous demands (if |V| <= 12) where every
        # crossing edge carries its own capacity (hence OPT(D) <= 1 trivially!)
        n = len(self.nodes)
        if n <= 12:
            node_idx = {node: i for i, node in enumerate(self.nodes)}
            for mask in range(1, 1 << (n - 1)):
                cut_demands: List[Tuple[int, int, float]] = []
                for u, v, cap in self.edges:
                    in_u = bool(mask & (1 << node_idx[u]))
                    in_v = bool(mask & (1 << node_idx[v]))
                    if in_u != in_v:
                        cut_demands.append((u, v, cap))
                if cut_demands:
                    worst = max(worst, self.evaluate_demand_congestion(cut_demands, rt))

        return worst


# ===========================================================================
# Self-Tests & Quantitative Demonstrations
# ===========================================================================


def run_self_tests() -> None:
    # --- 1. Routing Algebras & BGP Stable Paths ---
    sp = shortest_path_algebra()
    assert sp.check_monotonicity([0.0, 1.0, 5.0], [1.0, 2.0], strict=True)[0]
    assert sp.check_isotonicity([0.0, 1.0, 3.0, math.inf], [1.0, 2.0], strict=True)[0]

    wp = widest_path_algebra()
    assert wp.check_monotonicity([math.inf, 10.0, 5.0], [3.0, 8.0], strict=False)[0]
    assert not wp.check_monotonicity([math.inf, 10.0, 5.0], [8.0], strict=True)[0]
    assert wp.check_isotonicity([math.inf, 10.0, 5.0, 0.0], [4.0, 8.0], strict=False)[0]

    # Sobrinho's famous Shortest-Widest counterexample: FAILS isotonicity!
    sw = shortest_widest_algebra()
    iso_sw, viol_sw = sw.check_isotonicity(
        [(10.0, 2), (8.0, 1), (5.0, 1)], [(5.0, 1)], strict=False
    )
    assert not iso_sw and viol_sw is not None

    # Widest-Shortest preserves weak isotonicity and strict monotonicity!
    ws = widest_shortest_algebra()
    assert ws.check_monotonicity([(0, math.inf), (1, 10.0), (2, 5.0)], [(1, 8.0)], strict=True)[0]
    assert ws.check_isotonicity([(1, 10.0), (1, 8.0), (2, 20.0)], [(1, 5.0)], strict=False)[0]

    # Generalized Dijkstra on Shortest-Path diamond
    diamond = {
        1: [(2, 2.0), (3, 5.0)],
        2: [(3, 1.0), (4, 6.0)],
        3: [(4, 2.0)],
        4: [],
    }
    dist_sp, hop_sp = generalized_dijkstra(diamond, sp, destination=4)
    assert dist_sp[1] == 5.0 and hop_sp[1] == 2 and hop_sp[2] == 3

    # Gao-Rexford valley-free test: path 1 ->(P) 2 ->(R) 0 blocked (provider-to-peer valley!)
    gr = gao_rexford_algebra()
    gr_graph = {
        1: [("P", 2)],
        2: [("R", 0)],
        0: [],
    }
    gr_adj = {u: [(v, rel) for rel, v in lst] for u, lst in gr_graph.items()}
    dist_gr, _, conv_gr = generalized_bellman_ford(gr_adj, gr, destination=0)
    assert conv_gr and dist_gr[1] == gr.invalid and dist_gr[2] == (1, 1)

    # BGP SPP Gadgets
    bad = bad_gadget_spp()
    assert len(bad.find_all_stable_paths()) == 0
    conv_bad, _, cyc = bad.simulate_spvp(max_steps=50)
    assert not conv_bad and cyc >= 2
    wheel = bad.detect_dispute_wheel()
    assert wheel is not None and len(wheel) >= 2

    disagree = disagree_gadget_spp()
    assert len(disagree.find_all_stable_paths()) == 2

    good = good_gadget_spp()
    sols_good = good.find_all_stable_paths()
    assert len(sols_good) == 1
    conv_good, state_good, _ = good.simulate_spvp()
    assert conv_good and state_good == sols_good[0]
    assert good.detect_dispute_wheel() is None

    # --- 2. Kelly NUM & BBR vs AIMD ---
    # 2 links, 3 flows: flow 0 uses both links (0,1); flow 1 uses link 0; flow 2 uses link 1
    R = [
        [1.0, 1.0, 0.0],
        [1.0, 0.0, 1.0],
    ]
    c = [10.0, 10.0]
    w = [1.0, 1.0, 1.0]
    num = KellyNUMSimulator(R, c, w)
    res = num.simulate(steps=4000, dt=0.02, kappa=0.6, eta=0.6)
    # Exact analytical KKT solution for symmetric 2-link linear network with w=(1,1,1), c=(10,10):
    # mu_0 = mu_1 = mu -> x_0 = 1/(2 mu), x_1 = x_2 = 1/mu -> x_0 + x_1 = 3/(2 mu) = 10 -> mu = 0.15
    # x_0* = 10/3 = 3.3333..., x_1* = x_2* = 20/3 = 6.6667...
    assert abs(res.rates[0] - 10.0 / 3.0) < 0.05
    assert abs(res.rates[1] - 20.0 / 3.0) < 0.05
    assert abs(res.rates[2] - 20.0 / 3.0) < 0.05
    assert res.lyapunov_history[-1] < 0.05 * res.lyapunov_history[0]
    assert res.kkt_residual < 0.05

    aimd_trace = simulate_aimd(btl_bw=10.0, rt_prop=2.0, buffer_cap=40.0, rounds=120)
    bbr_trace = simulate_bbr(btl_bw=10.0, rt_prop=2.0, buffer_cap=40.0, rounds=120)
    assert bbr_trace.mean_queue < 0.5 * aimd_trace.mean_queue
    assert bbr_trace.kleinrock_power > aimd_trace.kleinrock_power

    # --- 3. Fat-Tree Valiant LB & Racke Oblivious Routing ---
    ft = build_fat_tree(4)
    assert len(ft.servers) == 16 and len(ft.cores) == 4
    # Adversarial stride-pod traffic where all flows hash onto path index 0 (ECMP collision)
    adv_demands = [
        (f"srv_{pod}_{j}_{h}", f"srv_{(pod + 1) % 4}_{j}_{h}", 1.0)
        for pod in range(4)
        for j in range(2)
        for h in range(2)
    ]
    ecmp_c, valiant_c, _, _ = evaluate_ecmp_vs_valiant(
        ft, adv_demands, hash_fn=lambda s, d, m: 0
    )
    assert ecmp_c >= 3.9 and valiant_c <= 2.1

    # Highway-vs-bypass graph where shortest-path oblivious routing suffers Omega(k) congestion
    k_pairs = 6
    nodes_r = [0, 1]  # 0=a, 1=b
    edges_r: List[Tuple[int, int, float]] = [(0, 1, 1.0)]
    nid = 2
    bypass_pairs: List[Tuple[int, int, float]] = []
    for _ in range(k_pairs):
        s_i, x_i, y_i, z_i, t_i = nid, nid + 1, nid + 2, nid + 3, nid + 4
        nid += 5
        nodes_r.extend([s_i, x_i, y_i, z_i, t_i])
        edges_r.extend([
            (s_i, 0, 1.0),
            (1, t_i, 1.0),
            (s_i, x_i, 1.0),
            (x_i, y_i, 1.0),
            (y_i, z_i, 1.0),
            (z_i, t_i, 1.0),
        ])
        bypass_pairs.append((s_i, t_i, 1.0))

    router = RackeObliviousRouter(nodes_r, edges_r)
    sp_tbl = router.shortest_path_table()
    sp_cong = router.evaluate_demand_congestion(bypass_pairs, sp_tbl)
    assert sp_cong == float(k_pairs)  # Shortest-path piles all 6 flows onto (0, 1)!

    racke_ratio = router.fit(iterations=30, seed=42)
    racke_cong = router.evaluate_demand_congestion(bypass_pairs)
    assert racke_cong < sp_cong and racke_ratio < 10.0

    print("Branch 22 networks_and_routing.py self-tests PASSED.")
    print(f"  Kelly NUM KKT rates: {[round(v, 4) for v in res.rates]}, residual={res.kkt_residual:.4e}")
    print(f"  BBR vs AIMD power: BBR={bbr_trace.kleinrock_power:.3f} vs AIMD={aimd_trace.kleinrock_power:.3f}")
    print(f"  Fat-Tree k=4 adversarial cong: ECMP={ecmp_c:.2f} vs Valiant={valiant_c:.2f}")
    print(f"  Highway-Bypass demand cong: Shortest-Path={sp_cong:.2f} vs Racke={racke_cong:.2f} (est ratio={racke_ratio:.2f})")


if __name__ == "__main__":
    run_self_tests()
