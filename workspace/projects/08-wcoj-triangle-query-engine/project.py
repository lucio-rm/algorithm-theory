#!/usr/bin/env python3
"""
Capstone Project 08: Worst-Case Optimal Join (WCOJ) Triangle & Cyclic Query Engine
===================================================================================

Pure Python 3 standard-library implementation of Todd Veldhuizen's (ICDT 2014)
Leapfrog Triejoin algorithm with explicit `leapfrog_init`, `leapfrog_next`, and
`leapfrog_seek` primitives over sorted prefix tries, benchmarked head-to-head
against a Naive Binary Hash Join engine on adversarial star and lollipop graphs.

Demonstrates:
1. Generic sorted prefix trie (`SortedRelationTrie`) and stateful `TrieIterator`
   with `open()`, `up()`, `key()`, `next()`, `seek(target)`, and `at_end()`.
2. Explicit Leapfrog ring intersection (`leapfrog_init`, `leapfrog_next`, `leapfrog_seek`)
   with galloping + binary search achieving O(N^{rho*} log N) AGM-optimal work.
3. Zero intermediate tuple materialization (0 blowup) vs Omega(m^2) intermediate
   tuple explosion under pairwise Binary Hash Joins on adversarial star/lollipop graphs.
4. Atserias-Grohe-Marx (AGM) fractional edge cover LP bound certification.

Zero external dependencies (pure Python 3 stdlib: dataclasses, math, time, typing).
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
import math
import time
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# Instrumentation Metrics
# ---------------------------------------------------------------------------


@dataclass
class QueryMetrics:
    """Tracks exact algorithmic work and materialization costs during join execution."""

    algorithm: str
    output_tuples: int = 0
    intermediate_tuples_materialized: int = 0
    peak_intermediate_size: int = 0
    seek_calls: int = 0
    comparisons: int = 0
    hash_probes: int = 0
    elapsed_seconds: float = 0.0


# ---------------------------------------------------------------------------
# 1. Generic Sorted Prefix Trie & Stateful TrieIterator
# ---------------------------------------------------------------------------


class TrieNode:
    """Node in a sorted relational prefix trie."""

    __slots__ = ("sorted_keys", "children")

    def __init__(self) -> None:
        self.sorted_keys: List[Any] = []
        self.children: Dict[Any, Optional[TrieNode]] = {}


class SortedRelationTrie:
    """
    Indexes a relation R(attrs) as a sorted prefix trie ordered by `attributes`.
    Deduplicates tuples and builds sorted key arrays in O(|R| log |R|) time.
    """

    def __init__(
        self,
        name: str,
        attributes: Sequence[str],
        tuples: Iterable[Sequence[Any]],
    ) -> None:
        self.name = name
        self.attributes = list(attributes)
        self.arity = len(self.attributes)
        self.attr_to_depth: Dict[str, int] = {
            attr: idx for idx, attr in enumerate(self.attributes)
        }
        self.root = TrieNode()

        # Build unsorted dictionary tree first, then sort keys once per node in O(|R| log |R|)
        unique_count = 0
        for row in tuples:
            if len(row) != self.arity:
                raise ValueError(
                    f"Tuple {row} arity {len(row)} != schema {self.attributes}"
                )
            node = self.root
            for depth, val in enumerate(row):
                is_leaf = depth + 1 == self.arity
                if val not in node.children:
                    node.children[val] = None if is_leaf else TrieNode()
                    if is_leaf:
                        unique_count += 1
                if not is_leaf:
                    next_node = node.children[val]
                    assert next_node is not None
                    node = next_node
        self.cardinality = unique_count
        self._finalize_sorted_keys(self.root)

    def _finalize_sorted_keys(self, node: TrieNode) -> None:
        node.sorted_keys = sorted(node.children.keys())
        for key in node.sorted_keys:
            child = node.children[key]
            if child is not None:
                self._finalize_sorted_keys(child)

    def has_attribute(self, attr: str) -> bool:
        return attr in self.attr_to_depth


class TrieIterator:
    """
    Stateful Veldhuizen (2014) TrieIterator supporting hierarchical open()/up()
    and galloping + binary search seek(target) over sorted keys at the active depth.
    """

    __slots__ = ("relation", "_stack", "_node", "_idx", "metrics")

    def __init__(
        self,
        relation: SortedRelationTrie,
        metrics: Optional[QueryMetrics] = None,
    ) -> None:
        self.relation = relation
        self._stack: List[Tuple[Optional[TrieNode], int]] = []
        self._node: Optional[TrieNode] = relation.root
        self._idx: int = 0
        self.metrics = metrics

    def at_end(self) -> bool:
        """Returns True when exhausted at the current trie level."""
        if self._node is None:
            return True
        return self._idx >= len(self._node.sorted_keys)

    def key(self) -> Any:
        """Returns the key at the current cursor position."""
        if self._node is None or self._idx >= len(self._node.sorted_keys):
            raise IndexError(f"TrieIterator for {self.relation.name} is at_end()")
        return self._node.sorted_keys[self._idx]

    def next(self) -> None:
        """Advances cursor to the next key at the current trie level."""
        if self._node is not None and self._idx < len(self._node.sorted_keys):
            self._idx += 1
            if self.metrics is not None:
                self.metrics.comparisons += 1

    def seek(self, target: Any) -> None:
        """
        Advances cursor to the smallest key >= target at the current trie level
        using galloping (exponential) bracketing + binary search in O(log(gap)).
        """
        if self._node is None:
            return
        keys = self._node.sorted_keys
        n = len(keys)
        if self._idx >= n:
            return
        if self.metrics is not None:
            self.metrics.seek_calls += 1

        if keys[self._idx] >= target:
            if self.metrics is not None:
                self.metrics.comparisons += 1
            return

        # Exponential galloping phase to bracket [lo, hi] in O(log(pos - idx))
        lo = self._idx
        step = 1
        while lo + step < n:
            if self.metrics is not None:
                self.metrics.comparisons += 1
            if keys[lo + step] < target:
                lo = lo + step
                step *= 2
            else:
                break
        hi = min(n, lo + step + 1)
        lo = lo + 1

        # Exact binary search inside [lo, hi)
        while lo < hi:
            mid = (lo + hi) // 2
            if self.metrics is not None:
                self.metrics.comparisons += 1
            if keys[mid] < target:
                lo = mid + 1
            else:
                hi = mid
        self._idx = lo

    def open(self) -> None:
        """Descends into the child trie node for the current key()."""
        if self.at_end():
            raise IndexError(f"Cannot open() at_end() for {self.relation.name}")
        assert self._node is not None
        cur_key = self._node.sorted_keys[self._idx]
        child = self._node.children[cur_key]
        self._stack.append((self._node, self._idx))
        self._node = child
        self._idx = 0

    def up(self) -> None:
        """Ascends back to the parent trie level and restores cursor position."""
        if not self._stack:
            raise IndexError(f"Cannot up() from root for {self.relation.name}")
        self._node, self._idx = self._stack.pop()

    def reset_level(self) -> None:
        """Resets cursor to the first key of the currently opened trie node."""
        self._idx = 0

    def depth(self) -> int:
        return len(self._stack)


# ---------------------------------------------------------------------------
# 2. Leapfrog Intersection Primitives: leapfrog_init, leapfrog_next, leapfrog_seek
# ---------------------------------------------------------------------------


@dataclass
class LeapfrogState:
    """Mutable state of a multi-way Leapfrog intersection at one trie depth."""

    iterators: List[TrieIterator]
    p: int = 0
    at_end: bool = False
    metrics: Optional[QueryMetrics] = None


def _leapfrog_search(state: LeapfrogState) -> None:
    """
    Core Veldhuizen Leapfrog search loop: repeatedly advances the smallest
    iterator via seek(x_max) until all r iterators reach consensus on a shared
    key or one iterator hits at_end().
    """
    r = len(state.iterators)
    if r == 0:
        state.at_end = True
        return
    for it in state.iterators:
        if it.at_end():
            state.at_end = True
            return

    x_max = max(it.key() for it in state.iterators)
    streak = 0

    while True:
        cur = state.iterators[state.p]
        x = cur.key()
        if state.metrics is not None:
            state.metrics.comparisons += 1

        if x == x_max:
            streak += 1
            if streak == r:
                state.at_end = False
                return
            state.p = (state.p + 1) % r
        else:
            cur.seek(x_max)
            if cur.at_end():
                state.at_end = True
                return
            x_new = cur.key()
            if state.metrics is not None:
                state.metrics.comparisons += 1
            if x_new > x_max:
                x_max = x_new
                streak = 1
            else:
                streak += 1
                if streak == r:
                    state.at_end = False
                    return
            state.p = (state.p + 1) % r


def leapfrog_init(
    iterators: Sequence[TrieIterator],
    metrics: Optional[QueryMetrics] = None,
) -> LeapfrogState:
    """
    Initializes Leapfrog intersection over `iterators`, positioning all iterators
    at their first common consensus key (or marking state.at_end = True).
    """
    its = list(iterators)
    if not its or any(it.at_end() for it in its):
        return LeapfrogState(iterators=its, p=0, at_end=True, metrics=metrics)

    its.sort(key=lambda it: it.key())
    if metrics is not None:
        metrics.comparisons += len(its) * max(1, int(math.log2(max(2, len(its)))))
    state = LeapfrogState(iterators=its, p=0, at_end=False, metrics=metrics)
    _leapfrog_search(state)
    return state


def leapfrog_next(state: LeapfrogState) -> None:
    """
    Advances past the current consensus key to the next key common to all
    iterators in `state` (or sets state.at_end = True).
    """
    if state.at_end or not state.iterators:
        state.at_end = True
        return
    cur = state.iterators[state.p]
    cur.next()
    if cur.at_end():
        state.at_end = True
        return
    state.p = (state.p + 1) % len(state.iterators)
    _leapfrog_search(state)


def leapfrog_seek(state: LeapfrogState, target: Any) -> None:
    """
    Seeks the Leapfrog ring to the smallest consensus key >= target
    (or sets state.at_end = True if no such consensus exists).
    """
    if state.at_end or not state.iterators:
        state.at_end = True
        return
    cur = state.iterators[state.p]
    if cur.key() < target:
        cur.seek(target)
        if cur.at_end():
            state.at_end = True
            return
        state.p = (state.p + 1) % len(state.iterators)
    _leapfrog_search(state)


# ---------------------------------------------------------------------------
# 3. Generic Leapfrog Triejoin Engine
# ---------------------------------------------------------------------------


class LeapfrogTrieJoin:
    """
    Generic Worst-Case Optimal Join (WCOJ) engine over SortedRelationTrie instances.

    Evaluates any full conjunctive natural join (triangles, 4-cycles, k-cliques,
    bowties, stars) with zero intermediate tuple materialization.
    """

    def __init__(
        self,
        global_attr_order: Sequence[str],
        relations: Sequence[SortedRelationTrie],
    ) -> None:
        self.global_attrs = list(global_attr_order)
        self.relations = list(relations)

        for rel in self.relations:
            projected = [a for a in self.global_attrs if a in rel.attr_to_depth]
            if projected != rel.attributes:
                raise ValueError(
                    f"Relation {rel.name} attributes {rel.attributes} do not align "
                    f"with global order {self.global_attrs}"
                )

    def execute(self) -> Tuple[List[Tuple[Any, ...]], QueryMetrics]:
        """
        Executes the multi-way join and returns:
            (sorted_or_discovered_tuples_in_global_order, QueryMetrics)
        """
        metrics = QueryMetrics(algorithm="leapfrog_triejoin_wcoj")
        t0 = time.perf_counter()

        trie_iters = [TrieIterator(rel, metrics=metrics) for rel in self.relations]
        # Map attribute index -> participating TrieIterators
        attr_iters: List[List[TrieIterator]] = [
            [it for it in trie_iters if it.relation.has_attribute(attr)]
            for attr in self.global_attrs
        ]

        results: List[Tuple[Any, ...]] = []
        binding: List[Any] = [None] * len(self.global_attrs)

        def recurse(depth: int) -> None:
            if depth == len(self.global_attrs):
                results.append(tuple(binding))
                return

            participating = attr_iters[depth]
            if not participating:
                raise ValueError(
                    f"Attribute '{self.global_attrs[depth]}' is unbound by all relations"
                )

            for it in participating:
                it.reset_level()
            lf_state = leapfrog_init(participating, metrics=metrics)
            while not lf_state.at_end:
                val = lf_state.iterators[lf_state.p].key()
                binding[depth] = val
                for it in participating:
                    it.open()
                recurse(depth + 1)
                for it in participating:
                    it.up()
                leapfrog_next(lf_state)

        recurse(0)
        metrics.elapsed_seconds = time.perf_counter() - t0
        metrics.output_tuples = len(results)
        metrics.intermediate_tuples_materialized = 0
        metrics.peak_intermediate_size = 0
        return results, metrics


# ---------------------------------------------------------------------------
# 4. Naive Binary Hash Join Engine (Baseline Demonstrating Omega(m^2) Blowup)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class RelationTable:
    """In-memory relational table storing tuples for binary hash join baseline."""

    name: str
    attributes: Tuple[str, ...]
    tuples: Tuple[Tuple[Any, ...], ...]


def binary_hash_join_pair(
    left: RelationTable,
    right: RelationTable,
    metrics: QueryMetrics,
) -> RelationTable:
    """
    Executes a pairwise binary hash join between `left` and `right` on their
    shared attributes, materializing the full intermediate relation.
    """
    shared = [a for a in left.attributes if a in right.attributes]
    left_key_idx = [left.attributes.index(a) for a in shared]
    right_key_idx = [right.attributes.index(a) for a in shared]
    right_extra_idx = [
        i for i, a in enumerate(right.attributes) if a not in left.attributes
    ]
    out_attrs = left.attributes + tuple(right.attributes[i] for i in right_extra_idx)

    # Build hash table on the smaller relation when sizes are comparable or on right
    hash_table: Dict[Tuple[Any, ...], List[Tuple[Any, ...]]] = defaultdict(list)
    for row in right.tuples:
        key = tuple(row[idx] for idx in right_key_idx)
        extra = tuple(row[idx] for idx in right_extra_idx)
        hash_table[key].append(extra)

    out_rows: List[Tuple[Any, ...]] = []
    for row in left.tuples:
        metrics.hash_probes += 1
        key = tuple(row[idx] for idx in left_key_idx)
        matches = hash_table.get(key)
        if matches:
            for extra in matches:
                out_rows.append(row + extra)

    return RelationTable(
        name=f"({left.name} |><| {right.name})",
        attributes=out_attrs,
        tuples=tuple(out_rows),
    )


def execute_binary_hash_join_plan(
    tables: Sequence[RelationTable],
    output_attr_order: Sequence[str],
) -> Tuple[List[Tuple[Any, ...]], QueryMetrics]:
    """
    Executes a left-deep binary hash join plan ((T_0 |><| T_1) |><| T_2)...
    and tracks every intermediate tuple materialized before the final projection.
    """
    metrics = QueryMetrics(algorithm="binary_hash_join")
    t0 = time.perf_counter()

    if not tables:
        return [], metrics

    current = tables[0]
    for step_idx in range(1, len(tables)):
        nxt = tables[step_idx]
        joined = binary_hash_join_pair(current, nxt, metrics=metrics)
        is_final = step_idx == len(tables) - 1
        if not is_final:
            size = len(joined.tuples)
            metrics.intermediate_tuples_materialized += size
            if size > metrics.peak_intermediate_size:
                metrics.peak_intermediate_size = size
        current = joined

    idx_map = [current.attributes.index(a) for a in output_attr_order]
    projected = [tuple(row[i] for i in idx_map) for row in current.tuples]
    metrics.elapsed_seconds = time.perf_counter() - t0
    metrics.output_tuples = len(projected)
    return projected, metrics


# ---------------------------------------------------------------------------
# 5. Triangle Query Wrappers & AGM Bound Calculator
# ---------------------------------------------------------------------------


def triangle_query_wcoj(
    edges_ab: Sequence[Tuple[Any, Any]],
    edges_bc: Sequence[Tuple[Any, Any]],
    edges_ac: Sequence[Tuple[Any, Any]],
) -> Tuple[List[Tuple[Any, Any, Any]], QueryMetrics]:
    """
    Evaluates the triangle query Q_Delta(A, B, C) = R(A,B) |><| S(B,C) |><| T(A,C)
    using Leapfrog Triejoin (WCOJ) in O(N^{3/2} log N) worst-case time.
    """
    rel_r = SortedRelationTrie("R", ["A", "B"], edges_ab)
    rel_s = SortedRelationTrie("S", ["B", "C"], edges_bc)
    rel_t = SortedRelationTrie("T", ["A", "C"], edges_ac)
    engine = LeapfrogTrieJoin(["A", "B", "C"], [rel_r, rel_s, rel_t])
    return engine.execute()


def triangle_query_binary_hash(
    edges_ab: Sequence[Tuple[Any, Any]],
    edges_bc: Sequence[Tuple[Any, Any]],
    edges_ac: Sequence[Tuple[Any, Any]],
) -> Tuple[List[Tuple[Any, Any, Any]], QueryMetrics]:
    """
    Evaluates Q_Delta(A, B, C) = (R(A,B) |><| S(B,C)) |><| T(A,C)
    via naive left-deep Binary Hash Join.
    """
    tab_r = RelationTable("R", ("A", "B"), tuple(edges_ab))
    tab_s = RelationTable("S", ("B", "C"), tuple(edges_bc))
    tab_t = RelationTable("T", ("A", "C"), tuple(edges_ac))
    return execute_binary_hash_join_plan([tab_r, tab_s, tab_t], ["A", "B", "C"])


def compute_agm_bound(
    variables: Sequence[str],
    relations: Sequence[Tuple[str, Sequence[str], int]],
) -> Tuple[float, Dict[str, float]]:
    """
    Computes the Atserias-Grohe-Marx (AGM) upper bound:
        |Q(D)| <= prod_e |R_e|^{x_e^*}
    by solving the dual LP of the fractional edge cover program via Simplex.
    """
    m = len(variables)
    n = len(relations)
    var_to_idx = {v: i for i, v in enumerate(variables)}
    cardinalities = [max(1, r[2]) for r in relations]
    weights = [math.log(float(c)) for c in cardinalities]

    A = [[0.0] * n for _ in range(m)]
    for j, (_, rel_vars, _) in enumerate(relations):
        for v in rel_vars:
            if v in var_to_idx:
                A[var_to_idx[v]][j] = 1.0

    tableau: List[List[float]] = []
    for j in range(n):
        row = (
            [A[i][j] for i in range(m)]
            + [1.0 if j == k else 0.0 for k in range(n)]
            + [weights[j]]
        )
        tableau.append(row)
    tableau.append([-1.0] * m + [0.0] * n + [0.0])

    for _ in range(300):
        min_val = min(tableau[-1][:-1])
        if min_val >= -1e-9:
            break
        col = tableau[-1][:-1].index(min_val)
        min_ratio = float("inf")
        pivot_row = -1
        for i in range(n):
            if tableau[i][col] > 1e-9:
                ratio = tableau[i][-1] / tableau[i][col]
                if ratio < min_ratio:
                    min_ratio = ratio
                    pivot_row = i
        if pivot_row == -1:
            raise ValueError("Unbounded dual LP in AGM fractional edge cover")
        pv = tableau[pivot_row][col]
        tableau[pivot_row] = [val / pv for val in tableau[pivot_row]]
        for i in range(len(tableau)):
            if i != pivot_row:
                factor = tableau[i][col]
                if factor != 0.0:
                    tableau[i] = [
                        tableau[i][k] - factor * tableau[pivot_row][k]
                        for k in range(len(tableau[i]))
                    ]

    primal_x = [max(0.0, tableau[-1][m + j]) for j in range(n)]
    bound = 1.0
    cover: Dict[str, float] = {}
    for (name, _, _), card, x_val in zip(relations, cardinalities, primal_x):
        bound *= math.pow(card, x_val)
        cover[name] = round(x_val, 6)
    return bound, cover


# ---------------------------------------------------------------------------
# 6. Adversarial Graph Generators (Star, Lollipop, Symmetric 3-Hub)
# ---------------------------------------------------------------------------


def build_adversarial_star_graph(num_leaves: int) -> List[Tuple[int, int]]:
    """
    Constructs a symmetric directed star graph K_{1, num_leaves}:
    hub 0 connected bidirectionally to leaves 1..num_leaves.
    Total directed edges m = 2 * num_leaves.
    Contains 0 triangles, yet (E |><| E) materializes >= num_leaves^2 = Omega(m^2) wedges.
    """
    edges: List[Tuple[int, int]] = []
    for leaf in range(1, num_leaves + 1):
        edges.append((0, leaf))
        edges.append((leaf, 0))
    return edges


def build_adversarial_lollipop_graph(
    star_leaves: int,
    clique_size: int,
) -> List[Tuple[int, int]]:
    """
    Constructs an adversarial symmetric Lollipop graph:
    - Tail: star hub `0` connected to `star_leaves` leaves {1..star_leaves}.
    - Bridge: `(0, star_leaves + 1)` linking the star hub to a clique head.
    - Head: complete graph K_{clique_size} on {star_leaves + 1 .. star_leaves + clique_size}.

    When star_leaves = Theta(N) and clique_size = Theta(sqrt(N)):
    - Edge count m = Theta(N).
    - Output triangles = 6 * C(clique_size, 3) = Theta(m^{3/2}) (saturates AGM bound).
    - Naive Binary Hash Join materializes >= star_leaves^2 = Omega(m^2) intermediate wedges.
    - Leapfrog Triejoin materializes 0 intermediates in O(m^{3/2} log m) work.
    """
    edges: List[Tuple[int, int]] = []
    hub = 0
    for leaf in range(1, star_leaves + 1):
        edges.append((hub, leaf))
        edges.append((leaf, hub))

    head_start = star_leaves + 1
    edges.append((hub, head_start))
    edges.append((head_start, hub))

    for u in range(head_start, head_start + clique_size):
        for v in range(u + 1, head_start + clique_size):
            edges.append((u, v))
            edges.append((v, u))
    return edges


def build_three_hub_adversarial_relations(
    k: int,
) -> Tuple[List[Tuple[int, int]], List[Tuple[int, int]], List[Tuple[int, int]]]:
    """
    Constructs the canonical Ngo-Porat-Re-Rudra 3-way adversarial triangle
    instance where EVERY pairwise binary join order (R|><|S, S|><|T, or R|><|T)
    materializes >= k^2 = Omega(m^2) intermediate tuples while Q_Delta = empty,
    whereas Leapfrog Triejoin runs in O(k log k) time.
    """
    u0 = k + 10
    v0 = k + 20
    w0 = k + 30
    R = [(u0, b) for b in range(1, k + 1)] + [(a, v0) for a in range(1, k + 1)]
    S = [(v0, c) for c in range(1, k + 1)] + [(b, w0) for b in range(1, k + 1)]
    T = [(u0, c) for c in range(1, k + 1)] + [(a, w0) for a in range(1, k + 1)]
    return R, S, T


# ---------------------------------------------------------------------------
# Reproducible Scaling Benchmark Runner
# ---------------------------------------------------------------------------


def run_benchmarks() -> None:
    """Demonstrates O(m^{3/2}) WCOJ / zero blowup vs Omega(m^2) Binary Hash Join."""
    print("=" * 84)
    print("Project 08: WCOJ Leapfrog Triejoin vs Binary Hash Join — Adversarial Benchmarks")
    print("=" * 84)

    print("\n[1] Adversarial Lollipop Graph Scaling (star_leaves=k, clique=ceil(sqrt(k)))")
    print(
        f"{'k':>5s} | {'Edges m':>7s} | {'Triangles':>9s} | {'AGM m^1.5':>9s} | "
        f"{'BHJ Interm':>10s} | {'WCOJ Interm':>11s} | {'WCOJ Seeks':>10s} | "
        f"{'BHJ (ms)':>8s} | {'WCOJ (ms)':>9s}"
    )
    print("-" * 92)
    for k in (50, 100, 200, 400):
        c = max(3, int(math.ceil(math.sqrt(k))))
        edges = build_adversarial_lollipop_graph(star_leaves=k, clique_size=c)
        m = len(edges)
        agm_bound, _ = compute_agm_bound(
            ["A", "B", "C"],
            [("R", ["A", "B"], m), ("S", ["B", "C"], m), ("T", ["A", "C"], m)],
        )
        wcoj_res, wcoj_m = triangle_query_wcoj(edges, edges, edges)
        bhj_res, bhj_m = triangle_query_binary_hash(edges, edges, edges)
        assert set(wcoj_res) == set(bhj_res)
        assert len(wcoj_res) <= agm_bound + 1e-6
        print(
            f"{k:5d} | {m:7d} | {len(wcoj_res):9d} | {agm_bound:9.1f} | "
            f"{bhj_m.intermediate_tuples_materialized:10d} | "
            f"{wcoj_m.intermediate_tuples_materialized:11d} | {wcoj_m.seek_calls:10d} | "
            f"{bhj_m.elapsed_seconds * 1000.0:8.2f} | {wcoj_m.elapsed_seconds * 1000.0:9.2f}"
        )

    print("\n[2] Symmetric 3-Hub Adversarial Query (All 3 Binary Join Orders Blow Up)")
    for k in (200, 500):
        R, S, T = build_three_hub_adversarial_relations(k)
        w_res, w_m = triangle_query_wcoj(R, S, T)
        b_res, b_m = triangle_query_binary_hash(R, S, T)
        assert len(w_res) == 0 and len(b_res) == 0
        print(
            f"  k={k:3d} (|R|=|S|=|T|={len(R):4d}): "
            f"BHJ Interm={b_m.intermediate_tuples_materialized:7d} ({b_m.elapsed_seconds*1000:.2f} ms) | "
            f"WCOJ Interm={w_m.intermediate_tuples_materialized:1d}, Seeks={w_m.seek_calls:5d} "
            f"({w_m.elapsed_seconds*1000:.2f} ms)"
        )


if __name__ == "__main__":
    run_benchmarks()
