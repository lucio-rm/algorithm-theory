"""
Equality Saturation (E-Graph) & Polyhedral Affine Loop Optimizer Engine
=======================================================================

Pure Python 3 standard-library engine synthesizing three algorithmic paradigms:
1. Compiler Equality Saturation & Nelson-Oppen Congruence Closure (`egg`, Willsey et al. 2021):
   - Hashconsed E-Nodes and E-Classes with deferred batched `rebuild()` congruence restoration.
   - Non-linear algebraic pattern E-matching and read-then-write saturation (`saturate()`).
   - Cycle-safe Bellman-Ford bottom-up minimum-cost AST extraction (`extract_min_cost()`).
2. Disjoint-Set Union-Find (Stage 00):
   - Path-compressed canonical e-class representative maintenance and parent dependency lists.
3. Polyhedral Loop Dependence Analysis & Exact Rational Simplex / Farkas Scheduling:
   - Exact rational Phase-I/Phase-II Simplex (`fractions.Fraction`) with Bland's anti-cycling
     rule to synthesize 1D affine schedules Theta(i) = c . i satisfying c . d_r >= 1, or
     extract certified Farkas dual infeasibility multipliers lambda >= 0 with sum lambda_r d_r = 0.
   - Pluto/Irigoin-Triolet band tilability verification (H d_r >= 0), unimodular loop skewing,
     and B x B cache-tiled execution order simulation with topological causality verification.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from fractions import Fraction
import math
from typing import Any, Callable, Dict, Iterable, List, Optional, Sequence, Set, Tuple, Union


# ============================================================================
# 1. Expression AST & Pattern Representation
# ============================================================================


@dataclass(frozen=True)
class Expr:
    """Immutable Abstract Syntax Tree (AST) node for algebraic and tensor expressions."""

    op: str
    children: Tuple["Expr", ...] = ()

    def is_leaf(self) -> bool:
        return len(self.children) == 0

    def to_tuple(self) -> Union[str, Tuple[Any, ...]]:
        if not self.children:
            return self.op
        return (self.op,) + tuple(ch.to_tuple() for ch in self.children)

    def node_count(self) -> int:
        return 1 + sum(ch.node_count() for ch in self.children)

    def __str__(self) -> str:
        if not self.children:
            return self.op
        if len(self.children) == 2 and self.op in {"+", "-", "*", "/", "<<", ">>"}:
            return f"({self.children[0]} {self.op} {self.children[1]})"
        args = ", ".join(str(c) for c in self.children)
        return f"{self.op}({args})"


ExprLike = Union[Expr, Tuple[Any, ...], str, int]


def coerce_expr(raw: ExprLike) -> Expr:
    """Coerces nested tuples, strings, ints, or `Expr` instances into a canonical `Expr`."""
    if isinstance(raw, Expr):
        return raw
    if isinstance(raw, int):
        return Expr(str(raw), ())
    if isinstance(raw, str):
        return Expr(raw, ())
    if isinstance(raw, tuple):
        if len(raw) == 0:
            raise ValueError("Expression tuple cannot be empty.")
        op = str(raw[0])
        children = tuple(coerce_expr(arg) for arg in raw[1:])
        return Expr(op=op, children=children)
    raise TypeError(f"Unsupported expression type: {type(raw)!r}")


DEFAULT_COST_MODEL: Dict[str, float] = {
    "+": 2.0,
    "-": 2.0,
    "*": 8.0,
    "/": 16.0,
    "<<": 1.5,
    ">>": 1.5,
    "neg": 1.5,
}


def op_base_cost(op: str, cost_model: Optional[Dict[str, float]] = None) -> float:
    """Returns strictly positive operator/leaf cost (> 0) for cycle-safe AST extraction."""
    table = cost_model if cost_model is not None else DEFAULT_COST_MODEL
    if op in table:
        return float(table[op])
    # Numeric literals cost slightly less than symbolic variable reads.
    if op.lstrip("-").isdigit():
        return 0.5
    return 1.0


def expr_cost(expr: ExprLike, cost_model: Optional[Dict[str, float]] = None) -> float:
    """Computes total tree cost of an AST under `cost_model`."""
    node = coerce_expr(expr)
    return op_base_cost(node.op, cost_model) + sum(
        expr_cost(ch, cost_model) for ch in node.children
    )


def eval_expr(expr: ExprLike, env: Dict[str, int]) -> int:
    """Evaluates an integer arithmetic expression AST under variable assignment `env`."""
    node = coerce_expr(expr)
    if not node.children:
        if node.op.lstrip("-").isdigit():
            return int(node.op)
        if node.op not in env:
            raise KeyError(f"Unbound variable {node.op!r} in environment.")
        return int(env[node.op])

    vals = [eval_expr(ch, env) for ch in node.children]
    if node.op == "+" and len(vals) == 2:
        return vals[0] + vals[1]
    if node.op == "-" and len(vals) == 2:
        return vals[0] - vals[1]
    if node.op == "*" and len(vals) == 2:
        return vals[0] * vals[1]
    if node.op == "/" and len(vals) == 2:
        if vals[1] == 0:
            raise ZeroDivisionError("Division by zero in eval_expr.")
        return int(vals[0] // vals[1])
    if node.op == "<<" and len(vals) == 2:
        return vals[0] << vals[1]
    if node.op == ">>" and len(vals) == 2:
        return vals[0] >> vals[1]
    if node.op == "neg" and len(vals) == 1:
        return -vals[0]
    raise ValueError(f"Unsupported operator {node.op!r} with arity {len(vals)}.")


def is_pattern_var(op: str) -> bool:
    """Returns True if `op` is a pattern wildcard variable (prefixed with '?')."""
    return len(op) >= 2 and op.startswith("?")


@dataclass(frozen=True)
class RewriteRule:
    """Equational rewrite rule `lhs -> rhs` over pattern expressions with `?var` wildcards."""

    name: str
    lhs: Expr
    rhs: Expr
    condition: Optional[Callable[[Dict[str, int], "EGraph"], bool]] = None

    @staticmethod
    def create(
        name: str,
        lhs: ExprLike,
        rhs: ExprLike,
        condition: Optional[Callable[[Dict[str, int], "EGraph"], bool]] = None,
    ) -> "RewriteRule":
        return RewriteRule(
            name=name,
            lhs=coerce_expr(lhs),
            rhs=coerce_expr(rhs),
            condition=condition,
        )


# ============================================================================
# 2. Congruence-Closed E-Graph & Equality Saturation Engine (`egg`)
# ============================================================================


@dataclass(frozen=True)
class ENode:
    """Hashconsed operator node whose children are canonical E-Class IDs."""

    op: str
    children: Tuple[int, ...] = ()


@dataclass
class EClass:
    """Equivalence class of congruent E-Nodes and parent dependencies."""

    id: int
    nodes: List[ENode] = field(default_factory=list)
    parents: List[Tuple[ENode, int]] = field(default_factory=list)


@dataclass(frozen=True)
class SaturationStats:
    """Telemetry returned by `EGraph.saturate()`."""

    iterations: int
    saturated: bool
    num_eclasses: int
    num_enodes: int
    rebuilds: int


class EGraph:
    """
    Congruence-closed E-Graph with deferred batched rebuilding (`egg`, Willsey et al. 2021).

    Invariants (post-`rebuild()`):
        1. Canonical Children: Every `ENode` stored in `memo` and in `eclasses[c].nodes`
           has canonical children `tuple(find(ch) for ch in node.children)`.
        2. Hashcons Bijection: For every active e-class `c` and every `node` in `eclasses[c].nodes`,
           `memo[node] == find(c)`.
        3. Congruence Closure: No two distinct canonical e-classes `c1 != c2` contain
           the same canonical `ENode`.

    Time Complexity:
        - `add_node` / `union`: O(arity * alpha(N)) amortized.
        - `rebuild`: O(|dirty_parents| * log(|N|)) amortized per batch.
        - `extract_min_cost`: O(|E-Classes| * |E-Nodes|) via cycle-safe Bellman-Ford relaxation.
    """

    def __init__(self) -> None:
        self._uf_parent: List[int] = []
        self.eclasses: Dict[int, EClass] = {}
        self.memo: Dict[ENode, int] = {}
        self.worklist: List[int] = []
        self.total_rebuilds: int = 0

    def find(self, eclass_id: int) -> int:
        """Returns the canonical representative ID of `eclass_id` with path compression."""
        if eclass_id < 0 or eclass_id >= len(self._uf_parent):
            raise IndexError(f"Invalid e-class ID: {eclass_id}")
        root = eclass_id
        while self._uf_parent[root] != root:
            root = self._uf_parent[root]
        curr = eclass_id
        while curr != root:
            nxt = self._uf_parent[curr]
            self._uf_parent[curr] = root
            curr = nxt
        return root

    def canonicalize(self, node: ENode) -> ENode:
        """Replaces each child e-class ID of `node` with its canonical representative."""
        if not node.children:
            return node
        return ENode(node.op, tuple(self.find(ch) for ch in node.children))

    def add_node(self, node: ENode) -> int:
        """Inserts `node` into the E-Graph with hashconsing and returns its canonical E-Class ID."""
        canon = self.canonicalize(node)
        existing = self.memo.get(canon)
        if existing is not None:
            return self.find(existing)

        new_id = len(self._uf_parent)
        self._uf_parent.append(new_id)
        eclass = EClass(id=new_id, nodes=[canon], parents=[])
        self.eclasses[new_id] = eclass
        self.memo[canon] = new_id

        for ch in canon.children:
            self.eclasses[self.find(ch)].parents.append((canon, new_id))

        return new_id

    def add_expr(self, expr: ExprLike) -> int:
        """Recursively adds an expression AST to the E-Graph and returns its root E-Class ID."""
        ast_node = coerce_expr(expr)
        child_ids = tuple(self.add_expr(ch) for ch in ast_node.children)
        return self.add_node(ENode(op=ast_node.op, children=child_ids))

    def union(self, id1: int, id2: int) -> int:
        """Merges equivalence classes `id1` and `id2` and queues parent congruence repair."""
        r1 = self.find(id1)
        r2 = self.find(id2)
        if r1 == r2:
            return r1

        # Keep smaller ID as canonical representative for determinism.
        if r1 > r2:
            r1, r2 = r2, r1

        self._uf_parent[r2] = r1
        ec1 = self.eclasses[r1]
        ec2 = self.eclasses.pop(r2)

        ec1.nodes.extend(ec2.nodes)
        ec1.parents.extend(ec2.parents)
        self.worklist.append(r1)
        return r1

    def rebuild(self) -> int:
        """
        Restores the Nelson-Oppen congruence closure invariant across all merged e-classes
        using Willsey et al.'s deferred batched upward merging algorithm.
        """
        upward_merges = 0
        while self.worklist:
            todo = {self.find(cid) for cid in self.worklist}
            self.worklist.clear()
            for cid in sorted(todo):
                root = self.find(cid)
                eclass = self.eclasses.get(root)
                if eclass is None:
                    continue
                self._repair_eclass(root, eclass)
                upward_merges += 1

        # Final pass: canonicalize & deduplicate all active e-class node lists and memo table.
        self.memo.clear()
        for cid, eclass in list(self.eclasses.items()):
            root = self.find(cid)
            seen_nodes: Set[ENode] = set()
            dedup_nodes: List[ENode] = []
            for n in eclass.nodes:
                cn = self.canonicalize(n)
                if cn not in seen_nodes:
                    seen_nodes.add(cn)
                    dedup_nodes.append(cn)
                prev_owner = self.memo.get(cn)
                if prev_owner is not None and self.find(prev_owner) != root:
                    self.union(root, prev_owner)
                else:
                    self.memo[cn] = root
            eclass.nodes = dedup_nodes

        if self.worklist:
            return upward_merges + self.rebuild()

        self.total_rebuilds += 1
        return upward_merges

    def _repair_eclass(self, root: int, eclass: EClass) -> None:
        """Repairs parent hashcons entries for a single merged e-class."""
        old_parents = list(eclass.parents)
        eclass.parents.clear()

        dedup_parents: Dict[ENode, int] = {}
        for p_node, p_eclass in old_parents:
            self.memo.pop(p_node, None)
            canon_p = self.canonicalize(p_node)
            canon_target = self.find(p_eclass)

            existing = self.memo.get(canon_p)
            if existing is not None:
                canon_target = self.union(canon_target, existing)
            self.memo[canon_p] = canon_target

            if canon_p in dedup_parents:
                dedup_parents[canon_p] = self.union(dedup_parents[canon_p], canon_target)
            else:
                dedup_parents[canon_p] = canon_target

        for canon_p, target_id in dedup_parents.items():
            eclass.parents.append((canon_p, self.find(target_id)))

    def num_eclasses(self) -> int:
        return len(self.eclasses)

    def num_enodes(self) -> int:
        return sum(len(ec.nodes) for ec in self.eclasses.values())

    def verify_congruence_invariant(self) -> bool:
        """Asserts that the E-Graph satisfies strict congruence closure after `rebuild()`."""
        if self.worklist:
            return False
        seen_canon: Dict[ENode, int] = {}
        for cid, eclass in self.eclasses.items():
            if self.find(cid) != cid:
                return False
            for node in eclass.nodes:
                if self.canonicalize(node) != node:
                    return False
                if self.memo.get(node) != cid:
                    return False
                if node in seen_canon and seen_canon[node] != cid:
                    return False
                seen_canon[node] = cid
        return True

    def _match_pattern_in_eclass(
        self,
        pattern: Expr,
        eclass_id: int,
        subst: Dict[str, int],
    ) -> List[Dict[str, int]]:
        """Recursively E-matches `pattern` against `eclass_id` given bindings `subst`."""
        canon_id = self.find(eclass_id)
        if pattern.is_leaf() and is_pattern_var(pattern.op):
            var_name = pattern.op
            bound = subst.get(var_name)
            if bound is not None:
                return [subst] if self.find(bound) == canon_id else []
            new_subst = dict(subst)
            new_subst[var_name] = canon_id
            return [new_subst]

        eclass = self.eclasses.get(canon_id)
        if eclass is None:
            return []

        results: List[Dict[str, int]] = []
        arity = len(pattern.children)
        for enode in eclass.nodes:
            if enode.op != pattern.op or len(enode.children) != arity:
                continue
            partials = [subst]
            for pat_child, ch_eclass in zip(pattern.children, enode.children):
                next_partials: List[Dict[str, int]] = []
                for s in partials:
                    next_partials.extend(
                        self._match_pattern_in_eclass(pat_child, ch_eclass, s)
                    )
                partials = next_partials
                if not partials:
                    break
            results.extend(partials)
        return results

    def e_match(self, pattern: ExprLike) -> List[Tuple[int, Dict[str, int]]]:
        """Finds all `(eclass_id, substitution)` matches of `pattern` across the E-Graph."""
        pat = coerce_expr(pattern)
        matches: List[Tuple[int, Dict[str, int]]] = []
        for cid in sorted(self.eclasses.keys()):
            for subst in self._match_pattern_in_eclass(pat, cid, {}):
                matches.append((cid, subst))
        return matches

    def _instantiate_pattern(self, pattern: Expr, subst: Dict[str, int]) -> int:
        """Instantiates an RHS pattern into the E-Graph using matched variable bindings."""
        if pattern.is_leaf() and is_pattern_var(pattern.op):
            return self.find(subst[pattern.op])
        child_ids = tuple(
            self._instantiate_pattern(ch, subst) for ch in pattern.children
        )
        return self.add_node(ENode(op=pattern.op, children=child_ids))

    def saturate(
        self,
        rules: Sequence[RewriteRule],
        max_iters: int = 10,
        max_nodes: int = 2000,
    ) -> SaturationStats:
        """
        Executes read-then-write equality saturation with a node budget cap.

        Each iteration:
            1. Reads all pattern matches across all rules without mutating the E-Graph.
            2. Applies RHS instantiations and `union` merges up to `max_nodes`.
            3. Unconditionally executes `rebuild()` so congruence closure always holds.
        """
        self.rebuild()
        iters = 0
        saturated = False

        for _ in range(max_iters):
            if self.num_enodes() >= max_nodes:
                break

            iters += 1
            pending_matches: List[Tuple[RewriteRule, int, Dict[str, int]]] = []
            for rule in rules:
                for cid, subst in self.e_match(rule.lhs):
                    if rule.condition is None or rule.condition(subst, self):
                        pending_matches.append((rule, cid, subst))

            before_nodes = len(self.memo)
            before_classes = len(self.eclasses)
            merges_applied = 0

            for rule, cid, subst in pending_matches:
                if len(self.memo) >= max_nodes:
                    break
                rhs_id = self._instantiate_pattern(rule.rhs, subst)
                if self.find(cid) != self.find(rhs_id):
                    self.union(cid, rhs_id)
                    merges_applied += 1

            self.rebuild()

            if (
                merges_applied == 0
                and len(self.memo) == before_nodes
                and len(self.eclasses) == before_classes
            ):
                saturated = True
                break

        return SaturationStats(
            iterations=iters,
            saturated=saturated,
            num_eclasses=self.num_eclasses(),
            num_enodes=self.num_enodes(),
            rebuilds=self.total_rebuilds,
        )

    def extract_min_cost(
        self,
        root_eclass: int,
        cost_model: Optional[Dict[str, float]] = None,
    ) -> Tuple[float, Expr]:
        """
        Extracts the minimum-cost AST equivalent to `root_eclass` via cycle-safe
        bottom-up Bellman-Ford fixed-point relaxation across e-classes.
        """
        self.rebuild()
        root = self.find(root_eclass)

        best_cost: Dict[int, float] = {}
        best_node: Dict[int, ENode] = {}

        num_classes = max(1, len(self.eclasses))
        for _ in range(num_classes + 1):
            changed = False
            for cid in sorted(self.eclasses.keys()):
                eclass = self.eclasses[cid]
                cur_best = best_cost.get(cid, math.inf)
                for node in eclass.nodes:
                    if all(self.find(ch) in best_cost for ch in node.children):
                        c_val = op_base_cost(node.op, cost_model) + sum(
                            best_cost[self.find(ch)] for ch in node.children
                        )
                        if c_val + 1e-12 < cur_best:
                            cur_best = c_val
                            best_cost[cid] = c_val
                            best_node[cid] = node
                            changed = True
            if not changed:
                break

        if root not in best_node:
            raise RuntimeError(f"Could not extract acyclic AST from e-class {root}.")

        def _build_ast(cid: int) -> Expr:
            canon = self.find(cid)
            chosen = best_node[canon]
            return Expr(
                op=chosen.op,
                children=tuple(_build_ast(ch) for ch in chosen.children),
            )

        return best_cost[root], _build_ast(root)


def build_standard_algebraic_rules(include_associativity: bool = True) -> List[RewriteRule]:
    """
    Constructs a verified algebraic and strength-reduction rewrite rule library:
    - Identity & annihilation: `x + 0 -> x`, `0 + x -> x`, `x - x -> 0`, `x * 1 -> x`,
      `1 * x -> x`, `x * 0 -> 0`, `0 * x -> 0`, `x << 0 -> x`, `x / 1 -> x`
    - Strength reduction: `x * 2 -> x << 1`, `2 * x -> x << 1`, `x + x -> x * 2`
    - Phase-ordering cancellation: `(x * 2) / 2 -> x`, `(x << 1) >> 1 -> x`
    - Distributive factoring: `(a * b) + (a * c) -> a * (b + c)`
    - Commutativity & optional associativity: `a + b -> b + a`, `a * b -> b * a`
    """
    rules = [
        RewriteRule.create("add-zero-right", ("+", "?x", "0"), "?x"),
        RewriteRule.create("add-zero-left", ("+", "0", "?x"), "?x"),
        RewriteRule.create("sub-zero", ("-", "?x", "0"), "?x"),
        RewriteRule.create("sub-self", ("-", "?x", "?x"), "0"),
        RewriteRule.create("mul-one-right", ("*", "?x", "1"), "?x"),
        RewriteRule.create("mul-one-left", ("*", "1", "?x"), "?x"),
        RewriteRule.create("mul-zero-right", ("*", "?x", "0"), "0"),
        RewriteRule.create("mul-zero-left", ("*", "0", "?x"), "0"),
        RewriteRule.create("div-one", ("/", "?x", "1"), "?x"),
        RewriteRule.create("shl-zero", ("<<", "?x", "0"), "?x"),
        RewriteRule.create("mul-two-to-shl", ("*", "?x", "2"), ("<<", "?x", "1")),
        RewriteRule.create("two-mul-to-shl", ("*", "2", "?x"), ("<<", "?x", "1")),
        RewriteRule.create("add-self-to-mul2", ("+", "?x", "?x"), ("*", "?x", "2")),
        RewriteRule.create("mul2-div2-cancel", ("/", ("*", "?x", "2"), "2"), "?x"),
        RewriteRule.create("shl1-shr1-cancel", (">>", ("<<", "?x", "1"), "1"), "?x"),
        RewriteRule.create(
            "factor-left",
            ("+", ("*", "?a", "?b"), ("*", "?a", "?c")),
            ("*", "?a", ("+", "?b", "?c")),
        ),
        RewriteRule.create(
            "factor-right",
            ("+", ("*", "?b", "?a"), ("*", "?c", "?a")),
            ("*", ("+", "?b", "?c"), "?a"),
        ),
        RewriteRule.create("comm-add", ("+", "?a", "?b"), ("+", "?b", "?a")),
        RewriteRule.create("comm-mul", ("*", "?a", "?b"), ("*", "?b", "?a")),
    ]
    if include_associativity:
        rules.extend(
            [
                RewriteRule.create(
                    "assoc-add-right",
                    ("+", ("+", "?a", "?b"), "?c"),
                    ("+", "?a", ("+", "?b", "?c")),
                ),
                RewriteRule.create(
                    "assoc-add-left",
                    ("+", "?a", ("+", "?b", "?c")),
                    ("+", ("+", "?a", "?b"), "?c"),
                ),
            ]
        )
    return rules


# ============================================================================
# 3. Polyhedral Loop Dependence Analysis, Exact Rational Simplex & Tiling
# ============================================================================


@dataclass(frozen=True)
class ScheduleResult:
    """Result of exact rational Simplex 1D affine schedule synthesis."""

    is_feasible: bool
    schedule_coeffs: Optional[Tuple[int, ...]]
    rational_coeffs: Optional[Tuple[Fraction, ...]]
    farkas_infeasibility_dual: Optional[Tuple[Fraction, ...]]


def _lcm(a: int, b: int) -> int:
    return abs(a * b) // math.gcd(a, b) if (a and b) else 0


class PolyhedralDependenceSystem:
    """
    Polyhedral Affine Loop Scheduler and Rectangular Cache-Tiling Transformer.

    Problem Statement:
        Given a k-dimensional nested loop with uniform dependence distance vectors
        D = {d_1, ..., d_m} subset Z^k, synthesize a 1D affine schedule
        Theta(i) = c . i (c in Z^k) minimizing ||c||_1 subject to strict causality:
            c . d_r >= 1   for all d_r in D.

    Methodology:
        1. Variable Splitting LP: Write each unrestricted coefficient c_j = c_j^+ - c_j^-
           with c_j^+, c_j^- >= 0. Minimize sum_j (c_j^+ + c_j^-) subject to
           -sum_j d_{r,j} (c_j^+ - c_j^-) <= -1 for r = 1..m.
        2. Exact Rational Simplex: Solve Phase-I and Phase-II in exact `fractions.Fraction`
           arithmetic using Bland's smallest-subscript pivot rule.
        3. Certified Duality:
           - If Phase-I optimum == 0: Phase-II yields rational optimal c^* in Q^k,
             scaled by L = lcm(denominators) >= 1 to integer c = L * c^* in Z^k.
           - If Phase-I optimum > 0: Extract exact Farkas dual multipliers lambda >= 0
             certifying sum_r lambda_r d_r = 0 and sum_r lambda_r > 0 (causal cycle).
    """

    def __init__(
        self,
        dimension: int,
        dependence_vectors: Iterable[Sequence[int]],
    ) -> None:
        if dimension < 1:
            raise ValueError("Loop nest dimension must be >= 1.")
        self.dimension: int = dimension
        deps: List[Tuple[int, ...]] = []
        for vec in dependence_vectors:
            tup = tuple(int(v) for v in vec)
            if len(tup) != dimension:
                raise ValueError(
                    f"Dependence vector {tup} does not match loop dimension {dimension}."
                )
            deps.append(tup)
        self.dependences: Tuple[Tuple[int, ...], ...] = tuple(deps)

    def verify_schedule_causality(self, schedule_coeffs: Sequence[int]) -> bool:
        """Checks whether `c . d_r >= 1` holds for every dependence `d_r in D`."""
        if len(schedule_coeffs) != self.dimension:
            raise ValueError("Schedule coefficient dimension mismatch.")
        for d in self.dependences:
            dot = sum(int(c) * int(dv) for c, dv in zip(schedule_coeffs, d))
            if dot < 1:
                return False
        return True

    def verify_farkas_infeasibility_certificate(
        self, dual_weights: Sequence[Fraction]
    ) -> bool:
        """
        Verifies in exact Fraction arithmetic that `dual_weights` (lambda_1, ..., lambda_m)
        proves infeasibility of `{c . d_r >= 1}`:
            1. lambda_r >= 0 for all r
            2. sum_r lambda_r * d_{r, j} == 0 for every dimension j = 0..k-1
            3. sum_r lambda_r > 0 (which implies 0 = c . (sum lambda_r d_r) >= sum lambda_r > 0, contradiction!)
        """
        m = len(self.dependences)
        if m == 0 or len(dual_weights) != m:
            return False
        lam = [Fraction(w) for w in dual_weights]
        if any(w < Fraction(0) for w in lam):
            return False
        if sum(lam, Fraction(0)) <= Fraction(0):
            return False
        for j in range(self.dimension):
            col_sum = sum(lam[r] * self.dependences[r][j] for r in range(m))
            if col_sum != Fraction(0):
                return False
        return True

    @staticmethod
    def _simplex_pivot(
        tableau: List[List[Fraction]],
        obj_row: List[Fraction],
        basis: List[int],
        leaving: int,
        entering: int,
        total_cols: int,
    ) -> None:
        """Performs an exact rational Gauss-Jordan pivot on `(leaving, entering)`."""
        pivot_val = tableau[leaving][entering]
        for col in range(total_cols + 1):
            tableau[leaving][col] /= pivot_val

        m = len(tableau)
        for r in range(m):
            if r != leaving:
                factor = tableau[r][entering]
                if factor != Fraction(0):
                    for col in range(total_cols + 1):
                        tableau[r][col] -= factor * tableau[leaving][col]

        obj_factor = obj_row[entering]
        if obj_factor != Fraction(0):
            for col in range(total_cols + 1):
                obj_row[col] -= obj_factor * tableau[leaving][col]

        basis[leaving] = entering

    @staticmethod
    def _run_bland_simplex(
        tableau: List[List[Fraction]],
        obj_row: List[Fraction],
        basis: List[int],
        allowed_cols: Set[int],
        total_cols: int,
    ) -> None:
        """Runs Simplex using Bland's smallest-subscript rule for both entering and leaving variables."""
        m = len(tableau)
        sorted_allowed = sorted(allowed_cols)
        while True:
            entering = -1
            for j in sorted_allowed:
                if obj_row[j] < Fraction(0):
                    entering = j
                    break
            if entering == -1:
                break

            leaving = -1
            min_ratio: Optional[Fraction] = None
            for i in range(m):
                a_ij = tableau[i][entering]
                if a_ij > Fraction(0):
                    ratio = tableau[i][-1] / a_ij
                    if (
                        min_ratio is None
                        or ratio < min_ratio
                        or (ratio == min_ratio and basis[i] < basis[leaving])
                    ):
                        min_ratio = ratio
                        leaving = i

            if leaving == -1:
                break

            PolyhedralDependenceSystem._simplex_pivot(
                tableau, obj_row, basis, leaving, entering, total_cols
            )

    def find_valid_affine_schedule_simplex(self) -> ScheduleResult:
        """
        Synthesizes an optimal 1D integer affine schedule `c in Z^k` minimizing `||c||_1`
        via two-phase exact rational Simplex, or returns an exact Farkas dual certificate
        proving the dependence graph has a causal cycle.
        """
        k = self.dimension
        m = len(self.dependences)
        if m == 0:
            default_c = tuple(1 if j == 0 else 0 for j in range(k))
            default_q = tuple(Fraction(v) for v in default_c)
            return ScheduleResult(True, default_c, default_q, None)

        # Quick zero-vector check: d_r == 0 has immediate Farkas witness e_r.
        for r, d in enumerate(self.dependences):
            if all(v == 0 for v in d):
                farkas = tuple(Fraction(1 if i == r else 0) for i in range(m))
                return ScheduleResult(False, None, None, farkas)

        # Columns:
        #   0 .. 2k-1        : c_0^+, c_0^-, ..., c_{k-1}^+, c_{k-1}^-
        #   2k .. 2k+m-1     : surplus variables s_0, ..., s_{m-1} (for c . d_r - s_r = 1)
        #   2k+m .. 2k+2m-1  : artificial variables a_0, ..., a_{m-1}
        n_pos_neg = 2 * k
        total_cols = n_pos_neg + 2 * m
        tableau: List[List[Fraction]] = []
        basis: List[int] = []

        for r, d in enumerate(self.dependences):
            row = [Fraction(0)] * (total_cols + 1)
            for j in range(k):
                row[2 * j] = Fraction(d[j])
                row[2 * j + 1] = Fraction(-d[j])
            row[n_pos_neg + r] = Fraction(-1)
            art_col = n_pos_neg + m + r
            row[art_col] = Fraction(1)
            row[-1] = Fraction(1)
            tableau.append(row)
            basis.append(art_col)

        # Phase I: minimize sum_{r=0}^{m-1} a_r
        obj_phase1 = [Fraction(0)] * (total_cols + 1)
        for r in range(m):
            for col in range(total_cols + 1):
                obj_phase1[col] -= tableau[r][col]

        non_art_cols = set(range(n_pos_neg + m))
        self._run_bland_simplex(tableau, obj_phase1, basis, non_art_cols, total_cols)

        phase1_opt = -obj_phase1[-1]
        if phase1_opt > Fraction(0):
            # Infeasible! Since row_r initially had -1 in column (n_pos_neg + r),
            # the multiplier on original constraint r in `obj_phase1` is `obj_phase1[n_pos_neg + r]`.
            farkas_dual = tuple(obj_phase1[n_pos_neg + r] for r in range(m))
            return ScheduleResult(False, None, None, farkas_dual)

        # Pivot out any artificial variable remaining in basis at zero level if possible.
        art_set = set(range(n_pos_neg + m, total_cols))
        for r in range(m):
            if basis[r] in art_set:
                for col in range(n_pos_neg + m):
                    if tableau[r][col] != Fraction(0):
                        self._simplex_pivot(tableau, obj_phase1, basis, r, col, total_cols)
                        break

        # Phase II: minimize L1 norm sum_{j=0}^{k-1} (c_j^+ + c_j^-)
        obj_phase2 = [Fraction(0)] * (total_cols + 1)
        for j in range(n_pos_neg):
            obj_phase2[j] = Fraction(1)
        for r, b_col in enumerate(basis):
            factor = obj_phase2[b_col]
            if factor != Fraction(0):
                for col in range(total_cols + 1):
                    obj_phase2[col] -= factor * tableau[r][col]

        self._run_bland_simplex(tableau, obj_phase2, basis, non_art_cols, total_cols)

        sol = [Fraction(0)] * total_cols
        for r, b_col in enumerate(basis):
            if b_col < n_pos_neg + m:
                sol[b_col] = tableau[r][-1]

        rat_coeffs = tuple(sol[2 * j] - sol[2 * j + 1] for j in range(k))
        scale = 1
        for q in rat_coeffs:
            scale = _lcm(scale, q.denominator)
        scale = max(1, scale)
        int_coeffs = tuple(int(q * scale) for q in rat_coeffs)

        return ScheduleResult(True, int_coeffs, rat_coeffs, None)

    def check_tilable_band(
        self, band_hyperplanes: Sequence[Sequence[int]]
    ) -> bool:
        """
        Verifies the Irigoin-Triolet / Bondhugula-Pluto permutable band tilability condition:
        1. Every hyperplane `h_q` in the band satisfies `h_q . d_r >= 0` for all `d_r in D`.
        2. For every non-zero dependence `d_r in D`, at least one hyperplane in the band
           makes strict forward progress (`h_q . d_r > 0`).
        """
        if not band_hyperplanes:
            return False
        hyps = [tuple(int(v) for v in h) for h in band_hyperplanes]
        for h in hyps:
            if len(h) != self.dimension:
                raise ValueError("Hyperplane dimension does not match loop dimension.")

        for d in self.dependences:
            for h in hyps:
                if sum(hv * dv for hv, dv in zip(h, d)) < 0:
                    return False
            if any(dv != 0 for dv in d):
                if not any(sum(hv * dv for hv, dv in zip(h, d)) > 0 for h in hyps):
                    return False
        return True

    def synthesize_skewed_tilable_band(self) -> Optional[List[Tuple[int, ...]]]:
        """
        Synthesizes a full-rank tilable band `(h_1, ..., h_k)` via exact Simplex schedule
        synthesis and unimodular loop skewing (`h_q = e_q + alpha_q * h_1`).
        """
        sched = self.find_valid_affine_schedule_simplex()
        if not sched.is_feasible or sched.schedule_coeffs is None:
            return None

        h1 = sched.schedule_coeffs
        band: List[Tuple[int, ...]] = [h1]

        for dim_idx in range(self.dimension):
            if len(band) >= self.dimension:
                break
            # Unit basis candidate e_{dim_idx}
            e_vec = tuple(1 if j == dim_idx else 0 for j in range(self.dimension))
            if e_vec == h1 or (-e_vec[0] if self.dimension == 1 else None) == h1:
                continue
            # Find minimum skew factor alpha >= 0 such that (e_vec + alpha * h1) . d_r >= 0
            alpha = 0
            for d in self.dependences:
                e_dot = sum(ev * dv for ev, dv in zip(e_vec, d))
                h1_dot = sum(hv * dv for hv, dv in zip(h1, d))
                if e_dot < 0:
                    need = (-e_dot + h1_dot - 1) // h1_dot
                    if need > alpha:
                        alpha = need
            skewed = tuple(e_vec[j] + alpha * h1[j] for j in range(self.dimension))
            if skewed not in band:
                band.append(skewed)

        return band if self.check_tilable_band(band) else None

    def simulate_tiled_execution_order(
        self,
        bounds: Sequence[int],
        tile_sizes: Sequence[int],
        band_hyperplanes: Optional[Sequence[Sequence[int]]] = None,
    ) -> List[Tuple[int, ...]]:
        """
        Simulates rectangular cache-tiled loop execution over `[0..bounds[0]-1] x ...`
        under `band_hyperplanes` (defaulting to identity hyperplanes) and verifies that
        every dependence `p -> p + d_r` executes in strict causal order.
        """
        if len(bounds) != self.dimension or len(tile_sizes) != self.dimension:
            raise ValueError("bounds and tile_sizes must match loop dimension.")
        if any(b <= 0 for b in bounds) or any(t <= 0 for t in tile_sizes):
            raise ValueError("bounds and tile_sizes must be strictly positive.")

        if band_hyperplanes is None:
            hyps = [
                tuple(1 if i == j else 0 for j in range(self.dimension))
                for i in range(self.dimension)
            ]
        else:
            hyps = [tuple(int(v) for v in h) for h in band_hyperplanes]

        if not self.check_tilable_band(hyps):
            raise ValueError("Cannot tile loop nest: band hyperplanes violate H . d >= 0.")

        # Enumerate all points in the iteration domain `[0..B_0-1] x ... x [0..B_{k-1}-1]`.
        points: List[Tuple[int, ...]] = [()]
        for b in bounds:
            points = [p + (coord,) for p in points for coord in range(b)]

        def _tile_sort_key(pt: Tuple[int, ...]) -> Tuple[Tuple[int, ...], Tuple[int, ...], Tuple[int, ...]]:
            transformed = tuple(
                sum(h[j] * pt[j] for j in range(self.dimension)) for h in hyps
            )
            tile_coords = tuple(
                t_val // t_sz for t_val, t_sz in zip(transformed, tile_sizes)
            )
            intra_coords = tuple(
                t_val % t_sz for t_val, t_sz in zip(transformed, tile_sizes)
            )
            return (tile_coords, intra_coords, pt)

        ordered_points = sorted(points, key=_tile_sort_key)
        timestamp = {pt: idx for idx, pt in enumerate(ordered_points)}

        # Defensive invariant assertion: verify every active dependence is respected.
        for pt, ts_src in timestamp.items():
            for d in self.dependences:
                if all(dv == 0 for dv in d):
                    continue
                dst = tuple(pt[j] + d[j] for j in range(self.dimension))
                ts_dst = timestamp.get(dst)
                if ts_dst is not None and ts_src >= ts_dst:
                    raise AssertionError(
                        f"Tiled execution violated dependence {pt} -> {dst} "
                        f"(timestamps {ts_src} >= {ts_dst})."
                    )

        return ordered_points
