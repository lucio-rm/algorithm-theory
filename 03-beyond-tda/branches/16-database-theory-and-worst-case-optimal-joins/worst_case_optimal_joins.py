#!/usr/bin/env python3
"""
Branch 16: Database Theory & Worst-Case Optimal Joins (WCOJ)
Companion Implementation: worst_case_optimal_joins.py

Provides standard-library Python 3 implementations for:
1. Relational Prefix Trie indexing with sorted attribute levels.
2. Leapfrog Triejoin iterator (Veldhuizen 2014) with key(), next(), seek(), at_end().
3. Multi-attribute worst-case optimal natural join engine.
4. AGM Bound calculation (Atserias-Grohe-Marx inequality via fractional edge cover LP).

Zero external dependencies (pure Python math & bisect).
"""

from __future__ import annotations

import bisect
import math
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple


# ---------------------------------------------------------------------------
# 1. Relational Prefix Trie Data Structure
# ---------------------------------------------------------------------------

class TrieNode:
    """A node in a relation prefix trie."""

    __slots__ = ("children", "sorted_keys")

    def __init__(self):
        # Maps attribute value -> TrieNode (or None for leaf level)
        self.children: Dict[Any, Optional[TrieNode]] = {}
        self.sorted_keys: List[Any] = []

    def insert(self, tuple_vals: Sequence[Any], depth: int = 0) -> None:
        """Recursively inserts a tuple into the prefix trie."""
        val = tuple_vals[depth]
        if val not in self.children:
            self.children[val] = TrieNode() if depth + 1 < len(tuple_vals) else None
            # Maintain sorted order of keys
            bisect.insort(self.sorted_keys, val)

        child = self.children[val]
        if child is not None and depth + 1 < len(tuple_vals):
            child.insert(tuple_vals, depth + 1)


class RelationTrie:
    """
    Indexes a relational table R(attrs) as a prefix trie ordered by a given attribute sequence.
    """

    def __init__(self, name: str, attributes: Sequence[str], tuples: Sequence[Sequence[Any]]):
        self.name = name
        self.attributes = list(attributes)
        self.attr_to_depth = {attr: idx for idx, attr in enumerate(self.attributes)}
        self.root = TrieNode()
        self.cardinality = len(tuples)
        for t in tuples:
            if len(t) != len(self.attributes):
                raise ValueError(f"Tuple {t} does not match attribute schema {self.attributes}")
            self.root.insert(t)

    def has_attribute(self, attr: str) -> bool:
        """Returns True if this relation binds the given attribute."""
        return attr in self.attr_to_depth


# ---------------------------------------------------------------------------
# 2. LinearKeyIter & Leapfrog Iterator
# ---------------------------------------------------------------------------

class LinearKeyIter:
    """
    Iterator over sorted keys at a given node in the prefix trie.
    Supports O(log d) random access seek(target) via binary search.
    """

    def __init__(self, node: Optional[TrieNode]):
        self.node = node
        self.keys = node.sorted_keys if node is not None else []
        self.idx = 0

    def key(self) -> Any:
        """Returns the current key."""
        if self.at_end():
            raise IndexError("Iterator is at end")
        return self.keys[self.idx]

    def next(self) -> None:
        """Advances iterator by one element."""
        self.idx += 1

    def seek(self, target: Any) -> None:
        """Advances iterator to smallest key >= target in O(log d) time."""
        if self.idx < len(self.keys):
            self.idx = bisect.bisect_left(self.keys, target, lo=self.idx)

    def at_end(self) -> bool:
        """Returns True if iterator has exhausted all keys."""
        return self.idx >= len(self.keys)


def leapfrog_search(iterators: Sequence[LinearKeyIter]) -> List[Any]:
    """
    Core Leapfrog Search algorithm (Todd L. Veldhuizen, 2014):
    Intersects multiple sorted iterators in worst-case optimal time.
    """
    active = [it for it in iterators if not it.at_end()]
    if len(active) != len(iterators) or len(active) == 0:
        return []

    results: List[Any] = []
    p = 0
    max_key = max(it.key() for it in active)

    while True:
        cur = active[p]
        if cur.key() < max_key:
            cur.seek(max_key)
            if cur.at_end():
                break
            max_key = cur.key()
        else:
            # cur.key() == max_key -> check consensus
            if all(it.key() == max_key for it in active):
                results.append(max_key)
                cur.next()
                if cur.at_end():
                    break
                max_key = cur.key()

        p = (p + 1) % len(active)

    return results


# ---------------------------------------------------------------------------
# 3. Multi-Attribute Worst-Case Optimal Join Engine (Leapfrog Triejoin)
# ---------------------------------------------------------------------------

class LeapfrogTrieJoin:
    """
    Executes multi-way natural joins across relational tries using Leapfrog Triejoin.
    """

    def __init__(self, global_attribute_order: Sequence[str], relations: Sequence[RelationTrie]):
        self.global_attrs = list(global_attribute_order)
        self.relations = list(relations)

        # Verify attribute order consistency with relation tries
        for rel in self.relations:
            # Projection of global_attrs on rel.attributes must match rel.attributes order
            projected = [a for a in self.global_attrs if a in rel.attributes]
            if projected != rel.attributes:
                raise ValueError(
                    f"Relation '{rel.name}' attribute order {rel.attributes} "
                    f"inconsistent with global ordering {self.global_attrs}"
                )

    def execute_join(self) -> List[Dict[str, Any]]:
        """
        Executes full natural join and returns list of result tuples as dicts.
        """
        results: List[Dict[str, Any]] = []
        current_nodes = {rel.name: rel.root for rel in self.relations}
        self._join_recursive(0, current_nodes, {}, results)
        return results

    def _join_recursive(
        self,
        attr_idx: int,
        current_nodes: Dict[str, Optional[TrieNode]],
        current_binding: Dict[str, Any],
        results: List[Dict[str, Any]],
    ) -> None:
        if attr_idx == len(self.global_attrs):
            results.append(dict(current_binding))
            return

        attr = self.global_attrs[attr_idx]

        # Find all relations that bind this attribute
        participating_rels = [rel for rel in self.relations if rel.has_attribute(attr)]

        if not participating_rels:
            # Unconstrained attribute: advance directly
            self._join_recursive(attr_idx + 1, current_nodes, current_binding, results)
            return

        # Create iterators for participating relations
        iterators: List[LinearKeyIter] = []
        for rel in participating_rels:
            node = current_nodes[rel.name]
            iterators.append(LinearKeyIter(node))

        # Perform Leapfrog search across these iterators
        matching_values = leapfrog_search(iterators)

        # Recurse down matching values
        for val in matching_values:
            next_nodes = dict(current_nodes)
            for rel in participating_rels:
                cur_node = current_nodes[rel.name]
                if cur_node is not None and val in cur_node.children:
                    next_nodes[rel.name] = cur_node.children[val]
                else:
                    next_nodes[rel.name] = None

            current_binding[attr] = val
            self._join_recursive(attr_idx + 1, next_nodes, current_binding, results)
            del current_binding[attr]


# ---------------------------------------------------------------------------
# 4. AGM Bound & Fractional Edge Cover LP Solver
# ---------------------------------------------------------------------------

def solve_fractional_edge_cover_lp(
    variables: Sequence[str],
    relations: Sequence[Tuple[str, Sequence[str]]],
    weights: Sequence[float],
) -> Tuple[float, List[float]]:
    """
    Solves the fractional edge cover LP:
        min sum_{e in E} w_e * x_e
        s.t. sum_{e: v in e} x_e >= 1   forall v in V
             x_e >= 0                  forall e in E
    via the Dual Simplex method on:
        max sum_{v in V} y_v
        s.t. sum_{v in e} y_v <= w_e   forall e in E
             y_v >= 0                  forall v in V
    Returns:
        (optimal_objective_value, optimal_primal_solution_x)
    """
    m = len(variables)
    n = len(relations)

    var_to_idx = {v: i for i, v in enumerate(variables)}

    # A matrix has dimensions m x n where A[i][j] = 1 if variable i in relation j
    A = [[0.0] * n for _ in range(m)]
    for j, (_, rel_vars) in enumerate(relations):
        for v in rel_vars:
            if v in var_to_idx:
                A[var_to_idx[v]][j] = 1.0

    # Tableau dimensions: n rows, m (dual vars) + n (slacks) + 1 (RHS)
    tableau: List[List[float]] = []
    for j in range(n):
        row = [A[i][j] for i in range(m)] + [1.0 if j == k else 0.0 for k in range(n)] + [weights[j]]
        tableau.append(row)

    # Objective row: maximize sum y_v -> minimize -sum y_v
    obj = [-1.0 for _ in range(m)] + [0.0] * n + [0.0]
    tableau.append(obj)

    # Simplex algorithm pivots
    max_steps = 200
    for _ in range(max_steps):
        # Find entering column: most negative in objective row
        min_val = min(tableau[-1][:-1])
        if min_val >= -1e-9:
            break

        col = tableau[-1][:-1].index(min_val)

        # Minimum ratio test
        min_ratio = float("inf")
        pivot_row = -1
        for i in range(n):
            if tableau[i][col] > 1e-9:
                ratio = tableau[i][-1] / tableau[i][col]
                if ratio < min_ratio:
                    min_ratio = ratio
                    pivot_row = i

        if pivot_row == -1:
            raise ValueError("Unbounded LP in fractional edge cover")

        # Pivot operation
        pivot_val = tableau[pivot_row][col]
        tableau[pivot_row] = [x / pivot_val for x in tableau[pivot_row]]
        for i in range(len(tableau)):
            if i != pivot_row:
                factor = tableau[i][col]
                tableau[i] = [
                    tableau[i][k] - factor * tableau[pivot_row][k]
                    for k in range(len(tableau[i]))
                ]

    opt_val = tableau[-1][-1]
    # Primal variables x are read from the reduced costs of the dual slacks
    primal_x = [max(0.0, tableau[-1][m + j]) for j in range(n)]
    return opt_val, primal_x


def compute_agm_bound(
    variables: Sequence[str],
    relations: Sequence[Tuple[str, Sequence[str], int]],
) -> Tuple[float, Dict[str, float]]:
    """
    Computes Atserias-Grohe-Marx (AGM) bound for relational join:
        |join R_i| <= prod_{i} |R_i|^{x_i^*}
    where x^* is the optimal fractional edge cover minimizing sum x_i * ln(|R_i|).
    Returns:
        (agm_bound, edge_cover_weights)
    """
    rel_names = [r[0] for r in relations]
    rel_schemas = [(r[0], r[1]) for r in relations]
    cardinalities = [max(1, r[2]) for r in relations]

    # Weights in LP are log(cardinality)
    weights = [math.log(float(c)) for c in cardinalities]

    _, primal_x = solve_fractional_edge_cover_lp(variables, rel_schemas, weights)

    bound = 1.0
    weights_dict: Dict[str, float] = {}
    for name, c, x in zip(rel_names, cardinalities, primal_x):
        bound *= math.pow(c, x)
        weights_dict[name] = round(x, 4)

    return bound, weights_dict


# ---------------------------------------------------------------------------
# Self-Verification Unit
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("Testing worst_case_optimal_joins module...")

    # Triangle query test: R(A, B) bowtie S(B, C) bowtie T(A, C)
    # Graph: triangle (1, 2), (2, 3), (1, 3) plus additional edges
    edges_R = [(1, 2), (1, 3), (2, 3), (3, 4), (4, 5)]
    edges_S = [(2, 3), (3, 1), (3, 4), (4, 5)]
    edges_T = [(1, 3), (1, 2), (2, 4)]

    # In global order: A, B, C
    rel_R = RelationTrie("R", ["A", "B"], edges_R)
    rel_S = RelationTrie("S", ["B", "C"], edges_S)
    rel_T = RelationTrie("T", ["A", "C"], edges_T)

    join_engine = LeapfrogTrieJoin(["A", "B", "C"], [rel_R, rel_S, rel_T])
    triangles = join_engine.execute_join()
    print(f"Computed Triangles: {triangles}")
    # Triangle (1, 2, 3) is present in all:
    # R(1, 2), S(2, 3), T(1, 3) -> matches!
    assert any(t["A"] == 1 and t["B"] == 2 and t["C"] == 3 for t in triangles)

    # AGM Bound check
    query_rels = [
        ("R", ["A", "B"], len(edges_R)),
        ("S", ["B", "C"], len(edges_S)),
        ("T", ["A", "C"], len(edges_T)),
    ]
    agm_val, weights = compute_agm_bound(["A", "B", "C"], query_rels)
    print(f"AGM Bound: {agm_val:.2f}, Fractional Edge Cover: {weights}")
    assert len(triangles) <= agm_val
    print("All worst_case_optimal_joins tests passed cleanly!")
