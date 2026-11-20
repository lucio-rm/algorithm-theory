#!/usr/bin/env python3
"""
Branch 20: Compilers, Polyhedral Scheduling & Equality Saturation
Companion Implementation: compilers_and_polyhedral.py

Zero-dependency pure Python 3 standard-library implementations covering:
1. SSA Dominance & Register Allocation:
   - Lengauer-Tarjan immediate dominator tree (`lengauer_tarjan_idom`)
   - Dominance frontiers & iterated dominance frontiers (`compute_dominance_frontiers`, `iterated_dominance_frontier`)
   - Interference graph construction, Chaitin-Briggs k-coloring (`chaitin_briggs_color`),
     and Tarjan-Yannakakis Maximum Cardinality Search chordality verification (`is_chordal_and_simplicial`)
2. Congruence Closure & Equality Saturation:
   - Nelson-Oppen O(m log m)-style congruence closure decision procedure (`nelson_oppen_congruence_closure`)
   - E-graph (`EGraph`) with hashconsing, Union-Find, deferred amortized `rebuild()`,
     recursive `ematch()`, equality saturation loop (`saturate()`), and Bellman-Ford DP `extract_min_cost()`
3. Polyhedral Scheduling & Affine Farkas Optimization:
   - Exact rational `Fraction` two-phase Simplex LP solver (`solve_lp_fraction`)
   - Exact Affine Farkas Lemma certificate verifier (`verify_farkas_certificate`)
   - Feautrier-style affine schedule + dual Farkas multiplier synthesizer (`synthesize_affine_schedule`)
   - Bounded integer domain causality checker & Pluto tiling permutability verifier (`check_pluto_tilability`)
"""

from __future__ import annotations

from dataclasses import dataclass, field
from fractions import Fraction
from typing import Any, Callable, Dict, Iterable, List, Mapping, Optional, Sequence, Set, Tuple


# ===========================================================================
# PART 1: SSA FORM, LENGAUER-TARJAN DOMINATORS & REGISTER ALLOCATION
# ===========================================================================


@dataclass(frozen=True)
class ControlFlowGraph:
    """Directed Control Flow Graph G = (V, E, entry)."""

    entry: str
    succs: Mapping[str, Tuple[str, ...]]

    @property
    def nodes(self) -> List[str]:
        seen: Set[str] = set(self.succs.keys())
        for targets in self.succs.values():
            seen.update(targets)
        return sorted(seen)

    def preds(self) -> Dict[str, List[str]]:
        p: Dict[str, List[str]] = {u: [] for u in self.nodes}
        for u, targets in self.succs.items():
            for v in targets:
                p[v].append(u)
        return p

    def reachable_nodes(self) -> Set[str]:
        visited: Set[str] = set()
        stack = [self.entry]
        while stack:
            u = stack.pop()
            if u in visited:
                continue
            visited.add(u)
            for v in self.succs.get(u, ()):
                if v not in visited:
                    stack.append(v)
        return visited


def lengauer_tarjan_idom(cfg: ControlFlowGraph) -> Dict[str, str]:
    """
    Computes immediate dominators (idom) from `cfg.entry` using the
    Lengauer-Tarjan (1979) algorithm with path-compressing EVAL/LINK.

    Returns:
        Mapping v -> idom[v] for all reachable nodes v (with idom[entry] = entry).
    """
    # Step 1: DFS numbering over reachable nodes
    dfn: Dict[str, int] = {}
    vertex: List[str] = []
    parent: Dict[str, Optional[str]] = {cfg.entry: None}

    def dfs(u: str) -> None:
        dfn[u] = len(vertex)
        vertex.append(u)
        for v in cfg.succs.get(u, ()):
            if v not in dfn:
                parent[v] = u
                dfs(v)

    dfs(cfg.entry)
    n = len(vertex)
    reachable = set(vertex)
    preds_all = cfg.preds()
    preds: Dict[str, List[str]] = {
        u: [p for p in preds_all.get(u, []) if p in reachable] for u in vertex
    }

    semi: Dict[str, int] = {u: dfn[u] for u in vertex}
    idom_map: Dict[str, str] = {}
    bucket: Dict[str, List[str]] = {u: [] for u in vertex}
    ancestor: Dict[str, Optional[str]] = {u: None for u in vertex}
    label: Dict[str, str] = {u: u for u in vertex}
    size: Dict[str, int] = {u: 1 for u in vertex}
    child: Dict[str, Optional[str]] = {u: None for u in vertex}

    def compress(v: str) -> None:
        anc = ancestor[v]
        if anc is not None and ancestor[anc] is not None:
            compress(anc)
            if semi[label[anc]] < semi[label[v]]:
                label[v] = label[anc]
            ancestor[v] = ancestor[anc]

    def eval_node(v: str) -> str:
        if ancestor[v] is None:
            return label[v]
        compress(v)
        anc = ancestor[v]
        assert anc is not None
        if semi[label[anc]] >= semi[label[v]]:
            return label[v]
        return label[anc]

    def link(v: str, w: str) -> None:
        # Balanced link maintaining O(m alpha(m, n)) forest depth
        s = w
        while child[s] is not None and semi[label[w]] < semi[label[child[s]]]:  # type: ignore[index]
            c = child[s]
            assert c is not None
            cc = child[c]
            cc_size = size[cc] if cc is not None else 0
            if size[s] + cc_size >= 2 * size[c]:
                ancestor[c] = s
                child[s] = cc
            else:
                size[c] = size[s]
                ancestor[s] = c
                s = c
        label[s] = label[w]
        size[v] += size[w]
        if size[v] < 2 * size[w]:
            s, child[v] = child[v], s  # type: ignore[assignment]
        while s is not None:
            ancestor[s] = v
            s = child[s]

    # Step 2 & 3: Compute semidominators and implicit idoms in reverse DFS order
    for i in range(n - 1, 0, -1):
        w = vertex[i]
        for v in preds[w]:
            u = eval_node(v)
            if semi[u] < semi[w]:
                semi[w] = semi[u]
        bucket[vertex[semi[w]]].append(w)
        pw = parent[w]
        assert pw is not None
        link(pw, w)
        for v in bucket[pw]:
            u = eval_node(v)
            idom_map[v] = u if semi[u] < semi[v] else pw
        bucket[pw].clear()

    # Step 4: Explicit idom adjustment in forward DFS order
    for i in range(1, n):
        w = vertex[i]
        if idom_map[w] != vertex[semi[w]]:
            idom_map[w] = idom_map[idom_map[w]]
    idom_map[cfg.entry] = cfg.entry
    return idom_map


def compute_dominance_frontiers(
    cfg: ControlFlowGraph, idom: Mapping[str, str]
) -> Dict[str, Set[str]]:
    """
    Computes the Dominance Frontier DF(x) for every reachable node x
    using the Cytron et al. (1991) / Cooper-Harvey-Kennedy join-walk algorithm.
    """
    reachable = set(idom.keys())
    preds = cfg.preds()
    df: Dict[str, Set[str]] = {u: set() for u in reachable}

    for b in reachable:
        b_preds = [p for p in preds.get(b, []) if p in reachable]
        if len(b_preds) >= 2:
            for p in b_preds:
                runner = p
                while runner != idom[b]:
                    df[runner].add(b)
                    runner = idom[runner]
    return df


def iterated_dominance_frontier(
    df: Mapping[str, Set[str]], def_nodes: Iterable[str]
) -> Set[str]:
    """
    Computes the Iterated Dominance Frontier DF^+(S) via a worklist fixpoint,
    identifying the exact minimal set of basic blocks requiring phi-nodes.
    """
    idf: Set[str] = set()
    worklist: List[str] = list(dict.fromkeys(def_nodes))
    in_worklist: Set[str] = set(worklist)

    while worklist:
        n = worklist.pop()
        in_worklist.discard(n)
        for y in df.get(n, set()):
            if y not in idf:
                idf.add(y)
                if y not in in_worklist:
                    worklist.append(y)
                    in_worklist.add(y)
    return idf


def build_interference_graph(
    live_sets: Sequence[Set[str]],
    defs_at: Optional[Sequence[Set[str]]] = None,
) -> Dict[str, Set[str]]:
    """
    Builds an undirected interference graph G = (V, E) from program-point live sets
    and optional per-instruction definition sets (edges between defined var and live-out vars).
    """
    adj: Dict[str, Set[str]] = {}

    def ensure_node(v: str) -> None:
        if v not in adj:
            adj[v] = set()

    for live in live_sets:
        vars_list = sorted(live)
        for v in vars_list:
            ensure_node(v)
        for i, u in enumerate(vars_list):
            for v in vars_list[i + 1 :]:
                adj[u].add(v)
                adj[v].add(u)

    if defs_at is not None:
        if len(defs_at) != len(live_sets):
            raise ValueError("defs_at and live_sets must have equal length")
        for defs, live in zip(defs_at, live_sets):
            for d in defs:
                ensure_node(d)
                for u in live:
                    ensure_node(u)
                    if d != u:
                        adj[d].add(u)
                        adj[u].add(d)
    return adj


def chaitin_briggs_color(
    graph: Mapping[str, Set[str]],
    k: int,
    spill_cost: Optional[Mapping[str, float]] = None,
) -> Dict[str, Any]:
    """
    Chaitin-Briggs k-coloring register allocator with simplify, optimistic
    potential-spill selection, and select phases.
    """
    if k <= 0:
        raise ValueError("Number of hardware registers k must be positive")

    rem: Dict[str, Set[str]] = {u: set(nbrs) - {u} for u, nbrs in graph.items()}
    costs: Dict[str, float] = {
        u: float(spill_cost[u]) if spill_cost and u in spill_cost else 1.0 for u in rem
    }

    stack: List[Tuple[str, bool]] = []  # (node, was_potential_spill)
    simplify_order: List[str] = []

    while rem:
        low_deg = sorted(u for u, nbrs in rem.items() if len(nbrs) < k)
        if low_deg:
            u = low_deg[0]
            was_spill = False
        else:
            # Chaitin heuristic: pick node minimizing spill_cost(u) / degree(u)
            u = min(
                sorted(rem.keys()),
                key=lambda x: (costs[x] / max(1, len(rem[x])), x),
            )
            was_spill = True

        nbrs = rem.pop(u)
        for v in nbrs:
            if v in rem:
                rem[v].discard(u)
        stack.append((u, was_spill))
        simplify_order.append(u)

    coloring: Dict[str, int] = {}
    spilled: List[str] = []

    while stack:
        u, _ = stack.pop()
        used = {coloring[v] for v in graph.get(u, set()) if v in coloring}
        chosen: Optional[int] = None
        for c in range(k):
            if c not in used:
                chosen = c
                break
        if chosen is not None:
            coloring[u] = chosen
        else:
            spilled.append(u)

    # Validate proper coloring on non-spilled subgraph
    valid = True
    for u, c in coloring.items():
        for v in graph.get(u, set()):
            if v in coloring and coloring[v] == c:
                valid = False

    return {
        "k": k,
        "coloring": coloring,
        "spilled": sorted(spilled),
        "simplify_order": simplify_order,
        "valid": valid,
    }


def maximum_cardinality_search(graph: Mapping[str, Set[str]]) -> List[str]:
    """
    Tarjan-Yannakakis Maximum Cardinality Search (MCS).
    Returns vertices in elimination order (reverse of MCS visit order),
    which is a Perfect Elimination Ordering (PEO) if and only if `graph` is chordal.
    """
    unvisited = set(graph.keys())
    weight: Dict[str, int] = {u: 0 for u in unvisited}
    visit_order: List[str] = []

    while unvisited:
        u = max(sorted(unvisited), key=lambda x: weight[x])
        unvisited.remove(u)
        visit_order.append(u)
        for v in graph.get(u, set()):
            if v in unvisited:
                weight[v] += 1

    visit_order.reverse()
    return visit_order


def is_chordal_and_simplicial(graph: Mapping[str, Set[str]]) -> Tuple[bool, List[str]]:
    """
    Tests whether `graph` is chordal by verifying if the reversed MCS order
    is a Perfect Elimination Ordering (every vertex's later neighbors form a clique).
    """
    peo = maximum_cardinality_search(graph)
    pos = {u: idx for idx, u in enumerate(peo)}
    for idx, u in enumerate(peo):
        later = [v for v in graph.get(u, set()) if pos[v] > idx]
        for i, a in enumerate(later):
            for b in later[i + 1 :]:
                if b not in graph.get(a, set()):
                    return False, peo
    return True, peo


def greedy_color_peo(graph: Mapping[str, Set[str]], peo: Sequence[str]) -> Dict[str, int]:
    """
    Colors a chordal graph optimally in O(|V| + |E|) time by greedily coloring
    vertices in reverse Perfect Elimination Ordering.
    """
    coloring: Dict[str, int] = {}
    for u in reversed(peo):
        used = {coloring[v] for v in graph.get(u, set()) if v in coloring}
        c = 0
        while c in used:
            c += 1
        coloring[u] = c
    return coloring


# ===========================================================================
# PART 2: CONGRUENCE CLOSURE & EQUALITY SATURATION (E-GRAPHS)
# ===========================================================================


@dataclass(frozen=True)
class ENode:
    """Immutable expression node whose children are canonical e-class IDs."""

    op: str
    children: Tuple[int, ...] = ()


class EGraph:
    """
    E-graph implementing Union-Find, hashconsing, deferred amortized congruence
    rebuilding (Willsey et al. 2021, `egg`), recursive E-matching, equality
    saturation, and Bellman-Ford cost extraction.
    """

    def __init__(self) -> None:
        self._parent: List[int] = []
        self.eclasses: Dict[int, Set[ENode]] = {}
        self.parents: Dict[int, List[Tuple[ENode, int]]] = {}
        self.hashcons: Dict[ENode, int] = {}
        self.worklist: List[int] = []

    def find(self, eid: int) -> int:
        root = eid
        while self._parent[root] != root:
            root = self._parent[root]
        curr = eid
        while curr != root:
            nxt = self._parent[curr]
            self._parent[curr] = root
            curr = nxt
        return root

    def canonicalize(self, node: ENode) -> ENode:
        return ENode(node.op, tuple(self.find(c) for c in node.children))

    def add_enode(self, op: str, children: Sequence[int] = ()) -> int:
        canon = self.canonicalize(ENode(op, tuple(children)))
        existing = self.hashcons.get(canon)
        if existing is not None:
            return self.find(existing)

        eid = len(self._parent)
        self._parent.append(eid)
        self.eclasses[eid] = {canon}
        self.parents[eid] = []
        self.hashcons[canon] = eid
        for c in canon.children:
            self.parents[self.find(c)].append((canon, eid))
        return eid

    def add_expr(self, expr: Any) -> int:
        """Recursively interns an S-expression tuple `(op, arg1, ...)` or atom `str`."""
        if isinstance(expr, int):
            return self.add_enode(str(expr))
        if isinstance(expr, str):
            return self.add_enode(expr)
        if isinstance(expr, tuple) and len(expr) >= 1:
            op = str(expr[0])
            child_ids = [self.add_expr(arg) for arg in expr[1:]]
            return self.add_enode(op, child_ids)
        raise TypeError(f"Unsupported expression node: {expr!r}")

    def merge(self, id1: int, id2: int) -> int:
        r1 = self.find(id1)
        r2 = self.find(id2)
        if r1 == r2:
            return r1

        # Union by e-class size (keep larger e-class as canonical root)
        if len(self.eclasses[r1]) < len(self.eclasses[r2]):
            r1, r2 = r2, r1

        self._parent[r2] = r1
        self.eclasses[r1].update(self.eclasses.pop(r2))
        self.parents[r1].extend(self.parents.pop(r2))
        self.worklist.append(r1)
        return r1

    def _repair(self, eid: int) -> None:
        eid = self.find(eid)
        old_parents = self.parents[eid]
        self.parents[eid] = []

        # Deduplicate hashcons entries pointing to stale children
        for p_node, p_class in old_parents:
            self.hashcons.pop(p_node, None)
            canon_p = self.canonicalize(p_node)
            p_root = self.find(p_class)
            existing = self.hashcons.get(canon_p)
            if existing is not None and self.find(existing) != p_root:
                self.merge(existing, p_root)
            self.hashcons[canon_p] = self.find(p_root)

        # Deduplicate parent list per e-class
        new_parents: Dict[ENode, int] = {}
        for p_node, p_class in old_parents:
            canon_p = self.canonicalize(p_node)
            p_root = self.find(p_class)
            if canon_p in new_parents:
                self.merge(new_parents[canon_p], p_root)
            new_parents[canon_p] = self.find(p_root)
        self.parents[eid] = list(new_parents.items())

        # Canonicalize e-nodes stored inside the e-class itself
        canon_nodes = {self.canonicalize(n) for n in self.eclasses[eid]}
        self.eclasses[eid] = canon_nodes
        for n in canon_nodes:
            self.hashcons[n] = eid

    def rebuild(self) -> int:
        """
        Restores the congruence invariant across all dirty e-classes using
        deferred upward merging (Willsey et al. 2021). Returns number of
        e-class merges triggered by congruence propagation.
        """
        congruence_merges = 0
        while self.worklist:
            todo = sorted({self.find(c) for c in self.worklist})
            self.worklist.clear()
            before_count = len(self.eclasses)
            for c in todo:
                if c in self.eclasses:
                    self._repair(c)
            after_count = len(self.eclasses)
            congruence_merges += max(0, before_count - after_count)
        return congruence_merges

    def canonical_classes(self) -> List[int]:
        return sorted(self.eclasses.keys())

    def ematch_in_eclass(
        self, pattern: Any, eclass_id: int, env: Optional[Dict[str, int]] = None
    ) -> List[Dict[str, int]]:
        """Matches `pattern` (variables start with '?') against a specific e-class."""
        eid = self.find(eclass_id)
        base_env = dict(env) if env is not None else {}

        if isinstance(pattern, str) and pattern.startswith("?"):
            bound = base_env.get(pattern)
            if bound is None:
                base_env[pattern] = eid
                return [base_env]
            return [base_env] if self.find(bound) == eid else []

        if isinstance(pattern, (str, int)):
            op = str(pattern)
            sub_pats: Tuple[Any, ...] = ()
        elif isinstance(pattern, tuple) and len(pattern) >= 1:
            op = str(pattern[0])
            sub_pats = pattern[1:]
        else:
            raise TypeError(f"Invalid pattern: {pattern!r}")

        results: List[Dict[str, int]] = []
        for enode in self.eclasses[eid]:
            if enode.op != op or len(enode.children) != len(sub_pats):
                continue
            envs = [dict(base_env)]
            for sub_p, child_id in zip(sub_pats, enode.children):
                next_envs: List[Dict[str, int]] = []
                for e in envs:
                    next_envs.extend(self.ematch_in_eclass(sub_p, child_id, e))
                envs = next_envs
                if not envs:
                    break
            results.extend(envs)
        return results

    def ematch(self, pattern: Any) -> List[Tuple[int, Dict[str, int]]]:
        """Finds all `(eclass_id, substitution)` matches of `pattern` across the E-graph."""
        matches: List[Tuple[int, Dict[str, int]]] = []
        for eid in self.canonical_classes():
            for env in self.ematch_in_eclass(pattern, eid):
                matches.append((eid, env))
        return matches

    def _instantiate(self, template: Any, env: Mapping[str, int]) -> int:
        if isinstance(template, str) and template.startswith("?"):
            return self.find(env[template])
        if isinstance(template, (str, int)):
            return self.add_enode(str(template))
        if isinstance(template, tuple) and len(template) >= 1:
            op = str(template[0])
            children = [self._instantiate(arg, env) for arg in template[1:]]
            return self.add_enode(op, children)
        raise TypeError(f"Invalid template: {template!r}")

    def saturate(
        self,
        rules: Sequence[Tuple[str, Any, Any]],
        max_iters: int = 10,
        node_limit: int = 5000,
    ) -> Dict[str, Any]:
        """
        Runs equality saturation: read-only E-matching followed by batched
        instantiation/merging and deferred `rebuild()` until fixpoint or limit.
        """
        self.rebuild()
        iters = 0
        saturated = False
        for it in range(1, max_iters + 1):
            iters = it
            total_nodes = sum(len(s) for s in self.eclasses.values())
            if total_nodes >= node_limit:
                break

            # Read-only search phase
            pending_matches: List[Tuple[int, Any, Dict[str, int]]] = []
            for _name, lhs, rhs in rules:
                for eid, env in self.ematch(lhs):
                    pending_matches.append((eid, rhs, env))

            # Write / union phase
            before_classes = len(self.eclasses)
            before_nodes = total_nodes
            changed = False
            for eid, rhs, env in pending_matches:
                new_id = self._instantiate(rhs, env)
                if self.find(eid) != self.find(new_id):
                    self.merge(eid, new_id)
                    changed = True
                if sum(len(s) for s in self.eclasses.values()) >= node_limit:
                    break

            self.rebuild()
            after_classes = len(self.eclasses)
            after_nodes = sum(len(s) for s in self.eclasses.values())
            if not changed and before_classes == after_classes and before_nodes == after_nodes:
                saturated = True
                break

        return {
            "iterations": iters,
            "saturated": saturated,
            "num_eclasses": len(self.eclasses),
            "num_enodes": sum(len(s) for s in self.eclasses.values()),
        }

    def extract_min_cost(
        self,
        root_eclass: int,
        op_cost: Optional[Callable[[str, int], float]] = None,
    ) -> Tuple[float, Any]:
        """
        Bellman-Ford-style bottom-up dynamic programming extraction selecting
        the minimum-cost term tree represented in `root_eclass`.
        Handles cycles inside the E-graph cleanly via monotone relaxation.
        """
        self.rebuild()
        cost_of = op_cost if op_cost is not None else (lambda _op, _arity: 1.0)
        best_cost: Dict[int, float] = {c: float("inf") for c in self.eclasses}
        best_node: Dict[int, ENode] = {}

        changed = True
        while changed:
            changed = False
            for c, nodes in self.eclasses.items():
                for n in nodes:
                    child_sum = sum(best_cost[self.find(ch)] for ch in n.children)
                    cand = cost_of(n.op, len(n.children)) + child_sum
                    if cand < best_cost[c]:
                        best_cost[c] = cand
                        best_node[c] = n
                        changed = True

        def build_term(eid: int) -> Any:
            c = self.find(eid)
            n = best_node[c]
            if not n.children:
                return n.op
            return (n.op, *(build_term(ch) for ch in n.children))

        root = self.find(root_eclass)
        return best_cost[root], build_term(root)


def nelson_oppen_congruence_closure(
    equalities: Sequence[Tuple[Any, Any]],
    disequalities: Sequence[Tuple[Any, Any]] = (),
) -> Dict[str, Any]:
    """
    Decision procedure for quantifier-free Equality with Uninterpreted Functions (QF_EUF)
    via Nelson-Oppen (1980) congruence closure.
    Returns `{"satisfiable": bool, "egraph": EGraph}`.
    """
    eg = EGraph()
    for lhs, rhs in equalities:
        l_id = eg.add_expr(lhs)
        r_id = eg.add_expr(rhs)
        eg.merge(l_id, r_id)
    congruence_merges = eg.rebuild()

    for lhs, rhs in disequalities:
        l_id = eg.add_expr(lhs)
        r_id = eg.add_expr(rhs)
        if eg.find(l_id) == eg.find(r_id):
            return {
                "satisfiable": False,
                "conflict": (lhs, rhs),
                "congruence_merges": congruence_merges,
                "egraph": eg,
            }
    return {
        "satisfiable": True,
        "conflict": None,
        "congruence_merges": congruence_merges,
        "egraph": eg,
    }


# ===========================================================================
# PART 3: POLYHEDRAL MODEL, AFFINE FARKAS LEMMA & PLUTO TILING
# ===========================================================================


def _to_frac(x: Any) -> Fraction:
    return x if isinstance(x, Fraction) else Fraction(x)


@dataclass(frozen=True)
class LinearInequality:
    """Represents sum_k coeffs[k] * x_k + const >= 0 over Q^n."""

    coeffs: Tuple[Fraction, ...]
    const: Fraction

    @classmethod
    def from_seq(cls, coeffs: Sequence[Any], const: Any) -> "LinearInequality":
        return cls(tuple(_to_frac(c) for c in coeffs), _to_frac(const))

    def evaluate(self, point: Sequence[Any]) -> Fraction:
        if len(point) != len(self.coeffs):
            raise ValueError("Point dimension mismatch")
        return sum((c * _to_frac(p) for c, p in zip(self.coeffs, point)), self.const)


@dataclass(frozen=True)
class PolyhedralDomain:
    """Bounded or parametric integer polyhedron D = { i in Z^d : A i + b >= 0 }."""

    name: str
    dim: int
    constraints: Tuple[LinearInequality, ...]

    def contains(self, point: Sequence[int]) -> bool:
        return all(c.evaluate(point) >= 0 for c in self.constraints)

    def enumerate_points(self, bounds: Sequence[Tuple[int, int]]) -> List[Tuple[int, ...]]:
        if len(bounds) != self.dim:
            raise ValueError("Bounds dimension mismatch")
        pts: List[Tuple[int, ...]] = []

        def rec(idx: int, curr: List[int]) -> None:
            if idx == self.dim:
                t = tuple(curr)
                if self.contains(t):
                    pts.append(t)
                return
            lo, hi = bounds[idx]
            for val in range(lo, hi + 1):
                curr.append(val)
                rec(idx + 1, curr)
                curr.pop()

        rec(0, [])
        return pts


@dataclass(frozen=True)
class AffineDependence:
    """
    Data-dependence polyhedron D_e over combined iteration vector (i, j) in Z^(d_src + d_dst),
    defined by constraints sum c_k x_k + const >= 0.
    """

    name: str
    src: str
    dst: str
    src_dim: int
    dst_dim: int
    constraints: Tuple[LinearInequality, ...]

    @property
    def total_dim(self) -> int:
        return self.src_dim + self.dst_dim


def verify_farkas_certificate(
    dep: AffineDependence,
    sched_src_coeffs: Sequence[Any],
    sched_src_const: Any,
    sched_dst_coeffs: Sequence[Any],
    sched_dst_const: Any,
    lambdas: Sequence[Any],
    min_delay: Any = 1,
) -> Dict[str, Any]:
    """
    Exact rational verifier for the Affine Farkas Lemma dual certificate of
    causality Theta_dst(j) - Theta_src(i) - min_delay >= 0 over `dep`.

    Verifies:
      1. Every Farkas multiplier lambda_r >= 0.
      2. Polynomial identity of linear coefficients on (i, j):
         (-theta_src, +theta_dst) == sum_r lambda_r * D_r
      3. Non-negativity of residual constant term lambda_0:
         lambda_0 = (t_dst - t_src - min_delay) - sum_r lambda_r * d_0,r >= 0.
    """
    if len(sched_src_coeffs) != dep.src_dim or len(sched_dst_coeffs) != dep.dst_dim:
        raise ValueError("Schedule dimension mismatch")
    if len(lambdas) != len(dep.constraints):
        raise ValueError("Multiplier count mismatch")

    lam_f = [_to_frac(l) for l in lambdas]
    delta = _to_frac(min_delay)
    t_s = _to_frac(sched_src_const)
    t_d = _to_frac(sched_dst_const)

    # LHS affine form: Theta_dst(j) - Theta_src(i) - delta
    lhs_coeffs = [-_to_frac(c) for c in sched_src_coeffs] + [
        _to_frac(c) for c in sched_dst_coeffs
    ]
    lhs_const = t_d - t_s - delta

    # RHS combination of dependence constraints
    rhs_coeffs = [Fraction(0)] * dep.total_dim
    rhs_const = Fraction(0)
    for l_r, ineq in zip(lam_f, dep.constraints):
        for k, a_rk in enumerate(ineq.coeffs):
            rhs_coeffs[k] += l_r * a_rk
        rhs_const += l_r * ineq.const

    coeff_residuals = [lhs_coeffs[k] - rhs_coeffs[k] for k in range(dep.total_dim)]
    lambda_0 = lhs_const - rhs_const

    nonneg_lambdas = all(l >= 0 for l in lam_f)
    zero_residuals = all(r == 0 for r in coeff_residuals)
    valid = nonneg_lambdas and zero_residuals and (lambda_0 >= 0)

    return {
        "valid": valid,
        "lambda_0": lambda_0,
        "nonneg_lambdas": nonneg_lambdas,
        "zero_residuals": zero_residuals,
        "coeff_residuals": coeff_residuals,
    }


def solve_lp_fraction(
    c: Sequence[Any],
    A_ub: Sequence[Sequence[Any]],
    b_ub: Sequence[Any],
    A_eq: Sequence[Sequence[Any]] = (),
    b_eq: Sequence[Any] = (),
) -> Tuple[str, Optional[List[Fraction]], Optional[Fraction]]:
    """
    Exact rational two-phase Simplex LP solver over Q (variables x >= 0):
        minimize    c^T x
        subject to  A_ub x <= b_ub
                    A_eq x == b_eq
                    x >= 0

    Returns `(status, x_opt, obj_val)` where `status` is `'optimal'`,
    `'infeasible'`, or `'unbounded'`.
    """
    n_vars = len(c)
    c_f = [_to_frac(v) for v in c]

    # Build standard form rows: A x == b with b >= 0
    rows: List[List[Fraction]] = []
    rhs: List[Fraction] = []
    n_slacks = 0

    # First pass to count slacks
    for _ in A_ub:
        n_slacks += 1

    slack_idx = 0
    for row, b in zip(A_ub, b_ub):
        b_f = _to_frac(b)
        r_full = [_to_frac(v) for v in row] + [Fraction(0)] * n_slacks
        r_full[n_vars + slack_idx] = Fraction(1)
        slack_idx += 1
        if b_f < 0:
            r_full = [-v for v in r_full]
            b_f = -b_f
        rows.append(r_full)
        rhs.append(b_f)

    for row, b in zip(A_eq, b_eq):
        b_f = _to_frac(b)
        r_full = [_to_frac(v) for v in row] + [Fraction(0)] * n_slacks
        if b_f < 0:
            r_full = [-v for v in r_full]
            b_f = -b_f
        rows.append(r_full)
        rhs.append(b_f)

    m = len(rows)
    total_non_art = n_vars + n_slacks
    if m == 0:
        # Unconstrained non-negative variables
        if any(ci < 0 for ci in c_f):
            return "unbounded", None, None
        return "optimal", [Fraction(0)] * n_vars, Fraction(0)

    # Identify existing slack identity columns (positive unit vector in single row)
    basis: List[int] = [-1] * m
    for j in range(n_vars, total_non_art):
        nz = [i for i in range(m) if rows[i][j] != 0]
        if len(nz) == 1 and rows[nz[0]][j] == 1 and basis[nz[0]] == -1:
            basis[nz[0]] = j

    # Add artificial variables for rows lacking an initial basic variable
    art_indices: List[int] = []
    art_row_map: List[int] = []
    for i in range(m):
        if basis[i] == -1:
            art_col = total_non_art + len(art_indices)
            art_indices.append(art_col)
            art_row_map.append(i)
            basis[i] = art_col

    n_art = len(art_indices)
    total_cols = total_non_art + n_art
    tableau: List[List[Fraction]] = []
    for i in range(m):
        ext = rows[i] + [Fraction(0)] * n_art
        if i in art_row_map:
            col = art_indices[art_row_map.index(i)]
            ext[col] = Fraction(1)
        ext.append(rhs[i])
        tableau.append(ext)

    def pivot(p_row: int, p_col: int) -> None:
        piv = tableau[p_row][p_col]
        tableau[p_row] = [v / piv for v in tableau[p_row]]
        for r in range(len(tableau)):
            if r != p_row and tableau[r][p_col] != 0:
                factor = tableau[r][p_col]
                tableau[r] = [
                    tableau[r][k] - factor * tableau[p_row][k]
                    for k in range(total_cols + 1)
                ]
        basis[p_row] = p_col

    def run_simplex(obj_row: List[Fraction], active_cols: int) -> str:
        tableau.append(obj_row)
        while True:
            # Bland's rule: smallest-index entering column with negative reduced cost
            enter_col = -1
            for j in range(active_cols):
                if tableau[-1][j] < 0:
                    enter_col = j
                    break
            if enter_col == -1:
                tableau.pop()
                return "optimal"

            # Ratio test with Bland's tie-breaking on smallest basic variable index
            best_row = -1
            best_ratio: Optional[Fraction] = None
            for i in range(m):
                a_ij = tableau[i][enter_col]
                if a_ij > 0:
                    ratio = tableau[i][-1] / a_ij
                    if (
                        best_ratio is None
                        or ratio < best_ratio
                        or (ratio == best_ratio and basis[i] < basis[best_row])
                    ):
                        best_ratio = ratio
                        best_row = i

            if best_row == -1:
                tableau.pop()
                return "unbounded"

            pivot(best_row, enter_col)

    # Phase I: Minimize sum of artificial variables
    if n_art > 0:
        p1_obj = [Fraction(0)] * total_cols + [Fraction(0)]
        for col in art_indices:
            p1_obj[col] = Fraction(1)
        for i in range(m):
            if basis[i] >= total_non_art:
                p1_obj = [p1_obj[k] - tableau[i][k] for k in range(total_cols + 1)]
        run_simplex(p1_obj, total_cols)

        # Objective stored in negated RHS of objective row -> infeasible if non-zero
        # Recompute sum of artificials directly
        art_val = sum(
            tableau[i][-1] for i in range(m) if basis[i] >= total_non_art
        )
        if art_val != 0:
            return "infeasible", None, None

        # Drive any degenerate zero-valued artificials out of basis
        for i in range(m):
            if basis[i] >= total_non_art:
                piv_col = -1
                for j in range(total_non_art):
                    if tableau[i][j] != 0:
                        piv_col = j
                        break
                if piv_col != -1:
                    pivot(i, piv_col)

    # Phase II: Minimize c^T x over non-artificial columns
    p2_obj = c_f + [Fraction(0)] * (total_cols - n_vars) + [Fraction(0)]
    for i in range(m):
        b_col = basis[i]
        if b_col < n_vars and p2_obj[b_col] != 0:
            factor = p2_obj[b_col]
            p2_obj = [p2_obj[k] - factor * tableau[i][k] for k in range(total_cols + 1)]

    status = run_simplex(p2_obj, total_non_art)
    if status != "optimal":
        return status, None, None

    x_sol = [Fraction(0)] * n_vars
    for i in range(m):
        if basis[i] < n_vars:
            x_sol[basis[i]] = tableau[i][-1]
    obj_val = sum((c_f[j] * x_sol[j] for j in range(n_vars)), Fraction(0))
    return "optimal", x_sol, obj_val


def synthesize_affine_schedule(
    stmt_dims: Mapping[str, int],
    dependences: Sequence[AffineDependence],
    min_delay: Any = 1,
) -> Dict[str, Any]:
    """
    Synthesizes a 1-dimensional valid affine schedule Theta_S(i) = theta_S . i + t_S
    together with exact rational Farkas multipliers lambda >= 0 for every
    dependence edge, using Feautrier's (1992) Affine Farkas LP formulation
    solved via exact `Fraction` Simplex.

    To avoid negative unbounded variables in standard Simplex, splits each
    schedule coefficient theta_{S,k} = theta^+_{S,k} - theta^-_{S,k} (>= 0)
    and constant t_S = t^+_S - t^-_S (>= 0), minimizing sum of L1 schedule norms
    subject to Farkas identity constraints on every dependence edge.
    """
    stmts = sorted(stmt_dims.keys())
    # Variable layout:
    # For each stmt S: for k in range(dim_S): (theta^+, theta^-), then (t^+, t^-)
    # For each dep e: lambda_{e,0} >= 0, then lambda_{e,1..m_e} >= 0
    var_idx: Dict[Tuple[Any, ...], int] = {}
    obj_c: List[Fraction] = []

    for s in stmts:
        for k in range(stmt_dims[s]):
            var_idx[("th+", s, k)] = len(obj_c)
            obj_c.append(Fraction(1))
            var_idx[("th-", s, k)] = len(obj_c)
            obj_c.append(Fraction(1))
        var_idx[("t+", s)] = len(obj_c)
        obj_c.append(Fraction(1))
        var_idx[("t-", s)] = len(obj_c)
        obj_c.append(Fraction(1))

    for e_idx, dep in enumerate(dependences):
        var_idx[("lam0", e_idx)] = len(obj_c)
        obj_c.append(Fraction(0))
        for r in range(len(dep.constraints)):
            var_idx[("lam", e_idx, r)] = len(obj_c)
            obj_c.append(Fraction(0))

    n_total = len(obj_c)
    A_eq: List[List[Fraction]] = []
    b_eq: List[Fraction] = []
    delta = _to_frac(min_delay)

    for e_idx, dep in enumerate(dependences):
        # Source i_k coefficients: (-theta_src_k) - sum_r lam_{e,r} * D_{r,k} == 0
        for k in range(dep.src_dim):
            row = [Fraction(0)] * n_total
            row[var_idx[("th+", dep.src, k)]] -= Fraction(1)
            row[var_idx[("th-", dep.src, k)]] += Fraction(1)
            for r, ineq in enumerate(dep.constraints):
                row[var_idx[("lam", e_idx, r)]] -= ineq.coeffs[k]
            A_eq.append(row)
            b_eq.append(Fraction(0))

        # Target j_k coefficients: (+theta_dst_k) - sum_r lam_{e,r} * D_{r,src_dim+k} == 0
        for k in range(dep.dst_dim):
            row = [Fraction(0)] * n_total
            row[var_idx[("th+", dep.dst, k)]] += Fraction(1)
            row[var_idx[("th-", dep.dst, k)]] -= Fraction(1)
            for r, ineq in enumerate(dep.constraints):
                row[var_idx[("lam", e_idx, r)]] -= ineq.coeffs[dep.src_dim + k]
            A_eq.append(row)
            b_eq.append(Fraction(0))

        # Constant identity: (t_dst - t_src) - lam0 - sum_r lam_{e,r} * d_0,r == delta
        row = [Fraction(0)] * n_total
        row[var_idx[("t+", dep.dst)]] += Fraction(1)
        row[var_idx[("t-", dep.dst)]] -= Fraction(1)
        row[var_idx[("t+", dep.src)]] -= Fraction(1)
        row[var_idx[("t-", dep.src)]] += Fraction(1)
        row[var_idx[("lam0", e_idx)]] -= Fraction(1)
        for r, ineq in enumerate(dep.constraints):
            row[var_idx[("lam", e_idx, r)]] -= ineq.const
        A_eq.append(row)
        b_eq.append(delta)

    status, x_sol, _ = solve_lp_fraction(obj_c, [], [], A_eq, b_eq)
    if status != "optimal" or x_sol is None:
        return {"feasible": False, "status": status, "schedules": {}, "certificates": {}}

    schedules: Dict[str, Tuple[List[Fraction], Fraction]] = {}
    for s in stmts:
        th = [
            x_sol[var_idx[("th+", s, k)]] - x_sol[var_idx[("th-", s, k)]]
            for k in range(stmt_dims[s])
        ]
        t_c = x_sol[var_idx[("t+", s)]] - x_sol[var_idx[("t-", s)]]
        schedules[s] = (th, t_c)

    certificates: Dict[str, Dict[str, Any]] = {}
    for e_idx, dep in enumerate(dependences):
        lams = [x_sol[var_idx[("lam", e_idx, r)]] for r in range(len(dep.constraints))]
        th_s, t_s = schedules[dep.src]
        th_d, t_d = schedules[dep.dst]
        cert = verify_farkas_certificate(dep, th_s, t_s, th_d, t_d, lams, delta)
        cert["lambdas"] = lams
        certificates[dep.name] = cert

    return {
        "feasible": True,
        "status": "optimal",
        "schedules": schedules,
        "certificates": certificates,
    }


def synthesize_multidim_schedule(
    stmt_dims: Mapping[str, int],
    dependences: Sequence[AffineDependence],
    max_dims: int = 4,
) -> Dict[str, Any]:
    """
    Feautrier-style iterative multidimensional affine scheduling:
    At each schedule level d = 0, 1, ..., maximizes the number of remaining
    uncovered dependence edges strictly satisfied (delta_e = 1) while keeping
    all remaining edges non-negative (delta_e >= 0) via exact Fraction Simplex +
    Farkas multipliers. Stops once every dependence edge is strongly satisfied.
    """
    stmts = sorted(stmt_dims.keys())
    remaining = list(dependences)
    levels: List[Dict[str, Tuple[List[Fraction], Fraction]]] = []

    for _ in range(max_dims):
        if not remaining:
            break

        # Build LP with binary relaxation indicator z_e in [0, 1] (or continuous delta_e in [0, 1])
        # Maximize sum_e delta_e  <=>  minimize -sum_e delta_e + tiny L1 norm tie-breaker
        var_idx: Dict[Tuple[Any, ...], int] = {}
        obj_c: List[Fraction] = []

        for s in stmts:
            for k in range(stmt_dims[s]):
                var_idx[("th+", s, k)] = len(obj_c)
                obj_c.append(Fraction(1, 1000))
                var_idx[("th-", s, k)] = len(obj_c)
                obj_c.append(Fraction(1, 1000))
            var_idx[("t+", s)] = len(obj_c)
            obj_c.append(Fraction(1, 1000))
            var_idx[("t-", s)] = len(obj_c)
            obj_c.append(Fraction(1, 1000))

        for e_idx, dep in enumerate(remaining):
            var_idx[("delta", e_idx)] = len(obj_c)
            obj_c.append(Fraction(-1))
            var_idx[("lam0", e_idx)] = len(obj_c)
            obj_c.append(Fraction(0))
            for r in range(len(dep.constraints)):
                var_idx[("lam", e_idx, r)] = len(obj_c)
                obj_c.append(Fraction(0))

        n_total = len(obj_c)
        A_ub: List[List[Fraction]] = []
        b_ub: List[Fraction] = []
        A_eq: List[List[Fraction]] = []
        b_eq: List[Fraction] = []

        for e_idx, dep in enumerate(remaining):
            # 0 <= delta_e <= 1
            row_ub = [Fraction(0)] * n_total
            row_ub[var_idx[("delta", e_idx)]] = Fraction(1)
            A_ub.append(row_ub)
            b_ub.append(Fraction(1))

            for k in range(dep.src_dim):
                row = [Fraction(0)] * n_total
                row[var_idx[("th+", dep.src, k)]] -= Fraction(1)
                row[var_idx[("th-", dep.src, k)]] += Fraction(1)
                for r, ineq in enumerate(dep.constraints):
                    row[var_idx[("lam", e_idx, r)]] -= ineq.coeffs[k]
                A_eq.append(row)
                b_eq.append(Fraction(0))

            for k in range(dep.dst_dim):
                row = [Fraction(0)] * n_total
                row[var_idx[("th+", dep.dst, k)]] += Fraction(1)
                row[var_idx[("th-", dep.dst, k)]] -= Fraction(1)
                for r, ineq in enumerate(dep.constraints):
                    row[var_idx[("lam", e_idx, r)]] -= ineq.coeffs[dep.src_dim + k]
                A_eq.append(row)
                b_eq.append(Fraction(0))

            row = [Fraction(0)] * n_total
            row[var_idx[("t+", dep.dst)]] += Fraction(1)
            row[var_idx[("t-", dep.dst)]] -= Fraction(1)
            row[var_idx[("t+", dep.src)]] -= Fraction(1)
            row[var_idx[("t-", dep.src)]] += Fraction(1)
            row[var_idx[("delta", e_idx)]] -= Fraction(1)
            row[var_idx[("lam0", e_idx)]] -= Fraction(1)
            for r, ineq in enumerate(dep.constraints):
                row[var_idx[("lam", e_idx, r)]] -= ineq.const
            A_eq.append(row)
            b_eq.append(Fraction(0))

        status, x_sol, _ = solve_lp_fraction(obj_c, A_ub, b_ub, A_eq, b_eq)
        if status != "optimal" or x_sol is None:
            return {"feasible": False, "levels": levels, "remaining": [d.name for d in remaining]}

        level_sched: Dict[str, Tuple[List[Fraction], Fraction]] = {}
        for s in stmts:
            th = [
                x_sol[var_idx[("th+", s, k)]] - x_sol[var_idx[("th-", s, k)]]
                for k in range(stmt_dims[s])
            ]
            t_c = x_sol[var_idx[("t+", s)]] - x_sol[var_idx[("t-", s)]]
            level_sched[s] = (th, t_c)

        satisfied_any = False
        next_remaining: List[AffineDependence] = []
        for e_idx, dep in enumerate(remaining):
            d_val = x_sol[var_idx[("delta", e_idx)]]
            if d_val >= Fraction(1):
                satisfied_any = True
            else:
                next_remaining.append(dep)

        if not satisfied_any:
            return {"feasible": False, "levels": levels, "remaining": [d.name for d in remaining]}

        levels.append(level_sched)
        remaining = next_remaining

    return {
        "feasible": len(remaining) == 0,
        "levels": levels,
        "remaining": [d.name for d in remaining],
    }


def check_pluto_tilability(
    dependences: Sequence[AffineDependence],
    hyperplanes: Mapping[str, Sequence[Tuple[Sequence[Any], Any]]],
    domain_bounds: Mapping[str, Sequence[Tuple[int, int]]],
) -> Dict[str, Any]:
    """
    Verifies Bondhugula et al. (2008) Pluto full-permutability / rectangular tiling
    legality over bounded integer dependence polyhedra:
      For every dependence e = (S -> T) and every hyperplane dimension p in 1..k,
      phi_{T,p}(j) - phi_{S,p}(i) >= 0 on every (i, j) in D_e, AND
      lexicographic positivity Theta_T(j) >_lex Theta_S(i) holds.
    """
    band_len = len(next(iter(hyperplanes.values())))
    nonneg_all = True
    lex_pos_all = True
    checked_pairs = 0
    violations: List[Tuple[str, Tuple[int, ...], List[Fraction]]] = []

    for dep in dependences:
        b_src = domain_bounds[dep.src]
        b_dst = domain_bounds[dep.dst]
        combined_bounds = list(b_src) + list(b_dst)

        # Enumerate all (i, j) inside combined bounds satisfying dep.constraints
        pts: List[Tuple[int, ...]] = []

        def rec(idx: int, curr: List[int]) -> None:
            if idx == len(combined_bounds):
                t = tuple(curr)
                if all(c.evaluate(t) >= 0 for c in dep.constraints):
                    pts.append(t)
                return
            lo, hi = combined_bounds[idx]
            for v in range(lo, hi + 1):
                curr.append(v)
                rec(idx + 1, curr)
                curr.pop()

        rec(0, [])
        for pt in pts:
            checked_pairs += 1
            i_pt = pt[: dep.src_dim]
            j_pt = pt[dep.src_dim :]
            diffs: List[Fraction] = []
            for p in range(band_len):
                th_s, t_s = hyperplanes[dep.src][p]
                th_d, t_d = hyperplanes[dep.dst][p]
                val_s = sum((_to_frac(c) * v for c, v in zip(th_s, i_pt)), _to_frac(t_s))
                val_d = sum((_to_frac(c) * v for c, v in zip(th_d, j_pt)), _to_frac(t_d))
                diffs.append(val_d - val_s)

            if any(d < 0 for d in diffs):
                nonneg_all = False
                violations.append((dep.name, pt, diffs))
            first_nz = next((d for d in diffs if d != 0), Fraction(0))
            if first_nz <= 0:
                lex_pos_all = False

    return {
        "tileable": nonneg_all and lex_pos_all,
        "all_components_nonneg": nonneg_all,
        "lexicographically_positive": lex_pos_all,
        "checked_dependence_instances": checked_pairs,
        "violations": violations,
    }


def tile_band_schedule(
    point: Sequence[int],
    hyperplanes: Sequence[Tuple[Sequence[int], int]],
    tile_sizes: Sequence[int],
) -> Tuple[int, ...]:
    """
    Applies a k-dimensional Pluto affine hyperplane band plus rectangular
    tile-size blocking (B_1, ..., B_k), returning the 2k-dimensional schedule:
      (floor(phi_1 / B_1), ..., floor(phi_k / B_k), phi_1 mod B_1, ..., phi_k mod B_k).
    """
    if len(hyperplanes) != len(tile_sizes):
        raise ValueError("Tile size count must match hyperplane band depth")
    vals = [sum(c * x for c, x in zip(th, point)) + tc for th, tc in hyperplanes]
    inter_tile = [v // b for v, b in zip(vals, tile_sizes)]
    intra_tile = [v % b for v, b in zip(vals, tile_sizes)]
    return tuple(inter_tile + intra_tile)


# ===========================================================================
# SELF-TESTS
# ===========================================================================


def run_self_tests() -> None:
    # 1. Lengauer-Tarjan, Dominance Frontiers, and IDF
    cfg = ControlFlowGraph(
        entry="B0",
        succs={
            "B0": ("B1", "B2"),
            "B1": ("B3",),
            "B2": ("B3",),
            "B3": ("B4", "B5"),
            "B4": ("B3",),
            "B5": (),
        },
    )
    idom = lengauer_tarjan_idom(cfg)
    assert idom == {
        "B0": "B0",
        "B1": "B0",
        "B2": "B0",
        "B3": "B0",
        "B4": "B3",
        "B5": "B3",
    }, f"Unexpected idom: {idom}"
    df = compute_dominance_frontiers(cfg, idom)
    assert df["B1"] == {"B3"}
    assert df["B2"] == {"B3"}
    assert df["B4"] == {"B3"}
    assert df["B3"] == {"B3"}
    assert df["B0"] == set()
    assert iterated_dominance_frontier(df, ["B1", "B4"]) == {"B3"}

    # 2. Interference Graph, Chaitin-Briggs Coloring, and SSA Chordality
    # Diamond / triangle K3 requires 3 colors; k=2 triggers spill
    k3_graph = {
        "x": {"y", "z"},
        "y": {"x", "z"},
        "z": {"x", "y"},
    }
    res_3 = chaitin_briggs_color(k3_graph, k=3)
    assert res_3["valid"] and len(res_3["spilled"]) == 0
    res_2 = chaitin_briggs_color(k3_graph, k=2, spill_cost={"x": 10.0, "y": 5.0, "z": 1.0})
    assert res_2["valid"] and res_2["spilled"] == ["z"]
    chordal_k3, peo_k3 = is_chordal_and_simplicial(k3_graph)
    assert chordal_k3 and len(set(greedy_color_peo(k3_graph, peo_k3).values())) == 3

    # Non-chordal 4-cycle C4 (impossible in strict SSA without copies!)
    c4_graph = {
        "a": {"b", "d"},
        "b": {"a", "c"},
        "c": {"b", "d"},
        "d": {"c", "a"},
    }
    chordal_c4, _ = is_chordal_and_simplicial(c4_graph)
    assert not chordal_c4

    # 3. Congruence Closure & Equality Saturation
    # Nelson-Oppen classic: f(f(f(a))) = a, f(f(f(f(f(a))))) = a => f(a) = a!
    cc_res = nelson_oppen_congruence_closure(
        equalities=[
            (("f", ("f", ("f", "a"))), "a"),
            (("f", ("f", ("f", ("f", ("f", "a"))))), "a"),
        ],
        disequalities=[(("f", "a"), "a")],
    )
    assert not cc_res["satisfiable"], "f^3(a)=a and f^5(a)=a must entail f(a)=a"

    # Equality saturation strength reduction: (x * 2) / 2 -> (x << 1) / 2 and x * (2 / 2) -> x
    eg = EGraph()
    root = eg.add_expr(("div", ("mul", "x", "2"), "2"))
    rules = [
        ("mul2-shift", ("mul", "?a", "2"), ("shl", "?a", "1")),
        ("mul-div-assoc", ("div", ("mul", "?a", "?b"), "?c"), ("mul", "?a", ("div", "?b", "?c"))),
        ("div-self", ("div", "?b", "?b"), "1"),
        ("mul-one", ("mul", "?a", "1"), "?a"),
    ]
    sat_stats = eg.saturate(rules, max_iters=6)
    assert sat_stats["saturated"]
    assert eg.find(root) == eg.find(eg.add_expr("x"))
    min_cost, best_term = eg.extract_min_cost(root)
    assert min_cost == 1.0 and best_term == "x"

    # 4. Polyhedral Farkas Lemma & Pluto Tiling
    # 2D wave-front stencil: A[i, j] = A[i-1, j] + A[i, j-1] over 0 <= i <= 3, 0 <= j <= 3
    # Dependence north: (i, j) -> (i+1, j) with 0 <= i <= 2, 0 <= j <= 3
    # Dependence west:  (i, j) -> (i, j+1) with 0 <= i <= 3, 0 <= j <= 2
    dep_e1 = AffineDependence(
        name="north",
        src="S",
        dst="S",
        src_dim=2,
        dst_dim=2,
        constraints=(
            LinearInequality.from_seq([-1, 0, 1, 0], -1),  # i' - i - 1 >= 0
            LinearInequality.from_seq([1, 0, -1, 0], 1),   # i - i' + 1 >= 0
            LinearInequality.from_seq([0, -1, 0, 1], 0),   # j' - j >= 0
            LinearInequality.from_seq([0, 1, 0, -1], 0),   # j - j' >= 0
            LinearInequality.from_seq([1, 0, 0, 0], 0),    # i >= 0
            LinearInequality.from_seq([-1, 0, 0, 0], 2),   # 2 - i >= 0
            LinearInequality.from_seq([0, 1, 0, 0], 0),    # j >= 0
            LinearInequality.from_seq([0, -1, 0, 0], 3),   # 3 - j >= 0
        ),
    )
    dep_e2 = AffineDependence(
        name="west",
        src="S",
        dst="S",
        src_dim=2,
        dst_dim=2,
        constraints=(
            LinearInequality.from_seq([-1, 0, 1, 0], 0),   # i' - i >= 0
            LinearInequality.from_seq([1, 0, -1, 0], 0),   # i - i' >= 0
            LinearInequality.from_seq([0, -1, 0, 1], -1),  # j' - j - 1 >= 0
            LinearInequality.from_seq([0, 1, 0, -1], 1),   # j - j' + 1 >= 0
            LinearInequality.from_seq([1, 0, 0, 0], 0),    # i >= 0
            LinearInequality.from_seq([-1, 0, 0, 0], 3),   # 3 - i >= 0
            LinearInequality.from_seq([0, 1, 0, 0], 0),    # j >= 0
            LinearInequality.from_seq([0, -1, 0, 0], 2),   # 2 - j >= 0
        ),
    )

    # Verify manual Lamport hyperplane Theta(i, j) = i + j:
    # On north: (i'+j') - (i+j) - 1 = 1*(i'-i-1) + 1*(j'-j) >= 0 -> lam=[1,0,1,0,0,0,0,0], lam0=0
    cert_e1 = verify_farkas_certificate(
        dep_e1, [1, 1], 0, [1, 1], 0, [1, 0, 1, 0, 0, 0, 0, 0], min_delay=1
    )
    assert cert_e1["valid"] and cert_e1["lambda_0"] == Fraction(0)

    # Synthesize 1D schedule automatically via exact Fraction Simplex + Farkas LP!
    synth = synthesize_affine_schedule({"S": 2}, [dep_e1, dep_e2], min_delay=1)
    assert synth["feasible"], f"Synthesis failed: {synth}"
    assert synth["certificates"]["north"]["valid"]
    assert synth["certificates"]["west"]["valid"]
    th_s, t_s = synth["schedules"]["S"]
    assert th_s == [Fraction(1), Fraction(1)] and t_s == Fraction(0)

    # Multidimensional Feautrier test: (i, j) -> (i+1, j') where j' can decrease!
    # e_outer: (i, j) -> (i+1, j'), 0 <= i <= 2, 0 <= j, j' <= 3
    # e_inner: (i, j) -> (i, j+1), 0 <= i <= 3, 0 <= j <= 2
    dep_outer = AffineDependence(
        name="outer",
        src="S",
        dst="S",
        src_dim=2,
        dst_dim=2,
        constraints=(
            LinearInequality.from_seq([-1, 0, 1, 0], -1),  # i' - i - 1 >= 0
            LinearInequality.from_seq([1, 0, -1, 0], 1),   # i - i' + 1 >= 0
            LinearInequality.from_seq([1, 0, 0, 0], 0),
            LinearInequality.from_seq([-1, 0, 0, 0], 2),
            LinearInequality.from_seq([0, 1, 0, 0], 0),
            LinearInequality.from_seq([0, -1, 0, 0], 3),
            LinearInequality.from_seq([0, 0, 0, 1], 0),
            LinearInequality.from_seq([0, 0, 0, -1], 3),
        ),
    )
    # 1D schedule fails (no affine i*a + j*b has a*1 + b*(j'-j) >= 1 for all 0<=j,j'<=3 unless a>=4, wait bounded j'-j >= -3 allows 4i+j!
    # With parametric/unbounded N or explicitly forcing smaller coefficients, or 2D multi-dim synthesis:
    md_res = synthesize_multidim_schedule({"S": 2}, [dep_outer, dep_e2], max_dims=3)
    assert md_res["feasible"] and len(md_res["levels"]) >= 1

    # Check Pluto tiling legality for 2D band (i + j, j) vs illegal (i - j, j)
    pluto_ok = check_pluto_tilability(
        [dep_e1, dep_e2],
        {"S": [([1, 1], 0), ([0, 1], 0)]},
        {"S": [(0, 3), (0, 3)]},
    )
    assert pluto_ok["tileable"] and pluto_ok["checked_dependence_instances"] == 24
    assert tile_band_schedule((3, 2), [([1, 1], 0), ([0, 1], 0)], [2, 2]) == (2, 1, 1, 0)

    pluto_bad = check_pluto_tilability(
        [dep_e1, dep_e2],
        {"S": [([1, 1], 0), ([1, -1], 0)]},
        {"S": [(0, 3), (0, 3)]},
    )
    assert not pluto_bad["tileable"] and not pluto_bad["all_components_nonneg"]

    print("compilers_and_polyhedral.py self-tests passed cleanly!")


if __name__ == "__main__":
    run_self_tests()
