"""
Unit test suite covering Stage 03 Branches 26 and 27:
- Branch 26: Algebraic Complexity, Tensor Rank, Border Rank, Berkowitz Det, Ryser Perm, PIT
- Branch 27: Distributed & Massively Parallel Graph Algorithms (LOCAL / CONGEST / MPC)

Pure Python 3.10+ standard library only, deterministic RNG seeds, and exact differential oracles.
"""

from __future__ import annotations

from collections import deque
from fractions import Fraction
import importlib.util
import itertools
import math
import pathlib
import random
import sys
import unittest
from typing import List, Sequence, Set, Tuple

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _load_module(mod_name: str, file_path: pathlib.Path):
    spec = importlib.util.spec_from_file_location(mod_name, file_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules[mod_name] = mod
    spec.loader.exec_module(mod)
    return mod


def _naive_matmul_oracle(a: Sequence[Sequence], b: Sequence[Sequence]) -> List[List]:
    n, m, p = len(a), len(b), len(b[0])
    zero = a[0][0] * b[0][0] * 0
    return [
        [sum((a[i][j] * b[j][k] for j in range(m)), zero) for k in range(p)]
        for i in range(n)
    ]


def _laplace_det_oracle(mat: Sequence[Sequence]):
    n = len(mat)
    if n == 0:
        return 1
    if n == 1:
        return mat[0][0]
    total = mat[0][0] * 0
    for col in range(n):
        minor = [[mat[r][c] for c in range(n) if c != col] for r in range(1, n)]
        sign = 1 if col % 2 == 0 else -1
        total = total + sign * mat[0][col] * _laplace_det_oracle(minor)
    return total


def _perm_oracle(mat: Sequence[Sequence]):
    n = len(mat)
    if n == 0:
        return 1
    zero = mat[0][0] * 0
    one = zero + 1
    total = zero
    for perm in itertools.permutations(range(n)):
        term = one
        for r, c in enumerate(perm):
            term = term * mat[r][c]
        total = total + term
    return total


def _kruskal_msf_oracle(
    n: int, weighted_edges: Sequence[Tuple[int, int, int | float]]
) -> Tuple[List[Tuple[int, int, int | float]], int | float]:
    parent = list(range(n))
    rank = [0] * n

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a: int, b: int) -> bool:
        ra, rb = find(a), find(b)
        if ra == rb:
            return False
        if rank[ra] < rank[rb]:
            ra, rb = rb, ra
        parent[rb] = ra
        if rank[ra] == rank[rb]:
            rank[ra] += 1
        return True

    sorted_edges = sorted(
        ((w, min(u, v), max(u, v)) for u, v, w in weighted_edges if u != v)
    )
    mst: List[Tuple[int, int, int | float]] = []
    total: int | float = 0
    for w, u, v in sorted_edges:
        if union(u, v):
            mst.append((u, v, w))
            total += w
    return mst, total


def _bfs_components_oracle(n: int, edges: Sequence[Tuple[int, int]]) -> List[Set[int]]:
    adj: List[Set[int]] = [set() for _ in range(n)]
    for u, v in edges:
        if u != v:
            adj[u].add(v)
            adj[v].add(u)
    visited = [False] * n
    comps: List[Set[int]] = []
    for start in range(n):
        if visited[start]:
            continue
        comp: Set[int] = set()
        q: deque[int] = deque([start])
        visited[start] = True
        while q:
            cur = q.popleft()
            comp.add(cur)
            for nxt in adj[cur]:
                if not visited[nxt]:
                    visited[nxt] = True
                    q.append(nxt)
        comps.append(comp)
    return sorted(comps, key=lambda c: min(c))


class TestBranch26AlgebraicComplexity(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        mod_path = (
            ROOT
            / "03-beyond-tda"
            / "branches"
            / "26-algebraic-complexity-and-tensor-rank"
            / "algebraic_complexity.py"
        )
        cls.mod = _load_module("branch_26_algebraic_complexity", mod_path)

    def test_module_self_tests(self) -> None:
        self.mod.run_self_tests()

    def test_strassen_tensor_and_padded_matmul_oracle(self) -> None:
        u, v, w = self.mod.strassen_2x2_tensor()
        self.assertEqual(len(u), 7)
        self.assertTrue(self.mod.verify_tensor_decomposition(u, v, w, 2, 2, 2))

        # Invalid rank-6 truncation must fail tensor verification
        self.assertFalse(
            self.mod.verify_tensor_decomposition(u[:6], v[:6], w[:6], 2, 2, 2)
        )

        # Evaluate Strassen tensor directly on 2x2 matrices
        a2 = [[3, -4], [7, 2]]
        b2 = [[-1, 5], [6, 8]]
        self.assertEqual(
            self.mod.eval_tensor_decomposition(u, v, w, a2, b2),
            _naive_matmul_oracle(a2, b2),
        )

        # Randomized rectangular & power-of-two matrix multiplication vs naive oracle
        rng = random.Random(2601)
        for n, m, p in [(1, 1, 1), (2, 3, 2), (5, 7, 3), (9, 6, 11), (16, 16, 16)]:
            a = [[rng.randint(-12, 12) for _ in range(m)] for _ in range(n)]
            b = [[rng.randint(-12, 12) for _ in range(p)] for _ in range(m)]
            oracle = _naive_matmul_oracle(a, b)
            self.assertEqual(self.mod.strassen_matmul(a, b, leaf_threshold=1), oracle)
            self.assertEqual(self.mod.strassen_matmul(a, b, leaf_threshold=2), oracle)

        # Exact Fraction matrices
        af = [[Fraction(1, 2), Fraction(-3, 4), Fraction(5, 6)] for _ in range(3)]
        bf = [[Fraction(2, 3), Fraction(7, 5)] for _ in range(3)]
        self.assertEqual(
            self.mod.strassen_matmul(af, bf, leaf_threshold=2),
            _naive_matmul_oracle(af, bf),
        )

    def test_bini_border_rank_exact_fraction_error(self) -> None:
        a = [[Fraction(5, 3), Fraction(-7, 2)], [Fraction(11, 5), Fraction(13, 7)]]
        b = [[Fraction(-2, 3), Fraction(4, 9)], [Fraction(3, 4), Fraction(-8, 5)]]
        exact = _naive_matmul_oracle(a, b)

        errors = []
        for eps in (Fraction(1, 100), Fraction(1, 10**4), Fraction(1, 10**6), Fraction(1, 10**8)):
            approx = self.mod.bini_border_rank_2x2_approx(a, b, eps)
            self.assertEqual(approx[1][1], Fraction(0))
            err00 = abs(approx[0][0] - exact[0][0])
            err01 = abs(approx[0][1] - exact[0][1])
            err10 = abs(approx[1][0] - exact[1][0])
            self.assertEqual(err00, eps * abs(a[1][1] * b[1][0] + a[0][0] * b[0][1]))
            self.assertEqual(err01, eps * abs(a[1][0] * b[1][1]))
            self.assertEqual(err10, eps * abs(a[1][0] * b[1][1]))
            errors.append(max(err00, err01, err10))

        for prev, nxt in zip(errors, errors[1:]):
            self.assertEqual(prev, nxt * 100)

        with self.assertRaises(ValueError):
            self.mod.bini_border_rank_2x2_approx(a, b, Fraction(0))

    def test_berkowitz_det_and_ryser_perm_vs_oracles(self) -> None:
        rng = random.Random(2602)

        # Differential test for n = 0..6 against Laplace & permutation oracles
        for n in range(0, 7):
            trials = 1 if n == 0 else (3 if n == 6 else 5)
            for t in range(trials):
                mat = [[rng.randint(-4, 4) for _ in range(n)] for _ in range(n)]
                if n >= 2 and t == 0:
                    mat[0][0] = 0  # Ensure division-free zero pivot handling
                self.assertEqual(self.mod.berkowitz_det(mat), _laplace_det_oracle(mat))
                self.assertEqual(self.mod.ryser_perm(mat), _perm_oracle(mat))

        # Singular matrix vs permanent separation and Fraction matrix
        singular = [[1, 2, 3], [2, 4, 6], [1, 1, 1]]
        self.assertEqual(self.mod.berkowitz_det(singular), 0)
        self.assertEqual(self.mod.ryser_perm(singular), _perm_oracle(singular))

        frac_mat = [
            [Fraction(1, 2), Fraction(1, 3), Fraction(1, 5)],
            [Fraction(1, 7), Fraction(1, 11), Fraction(1, 13)],
            [Fraction(1, 17), Fraction(1, 19), Fraction(1, 23)],
        ]
        self.assertEqual(self.mod.berkowitz_det(frac_mat), _laplace_det_oracle(frac_mat))
        self.assertEqual(self.mod.ryser_perm(frac_mat), _perm_oracle(frac_mat))

        # Characteristic polynomial trace invariant: c_1 == -tr(A)
        cp = self.mod.berkowitz_charpoly(singular)
        self.assertEqual(cp[0], 1)
        self.assertEqual(cp[1], -(1 + 4 + 1))

    def test_multilinear_circuit_and_schwartz_zippel_pit(self) -> None:
        # 3-variable multilinear polynomial: (x + y) * z - x*z - y*z == 0
        gates_zero = [
            ("var", "x", "x"),
            ("var", "y", "y"),
            ("var", "z", "z"),
            ("add", "xy", "x", "y"),
            ("mul", "lhs", "xy", "z"),
            ("mul", "xz", "x", "z"),
            ("mul", "yz", "y", "z"),
            ("add", "rhs", "xz", "yz"),
            ("sub", "out", "lhs", "rhs"),
        ]
        mod = 1000000007
        self.assertTrue(
            self.mod.schwartz_zippel_pit(
                lambda pt: self.mod.multilinear_circuit_eval(
                    gates_zero, {"x": pt[0], "y": pt[1], "z": pt[2]}, modulus=mod
                ),
                degree=2,
                num_vars=3,
                modulus=mod,
                trials=20,
                seed=42,
            )
        )

        # Nonzero polynomial: permanent of 2x2 matrix minus determinant = 2 * x01 * x10
        gates_diff = [
            ("const", "two", 2),
            ("var", "x01", "x01"),
            ("var", "x10", "x10"),
            ("mul", "prod", "x01", "x10"),
            ("mul", "out", "two", "prod"),
        ]
        self.assertFalse(
            self.mod.schwartz_zippel_pit(
                lambda pt: self.mod.multilinear_circuit_eval(
                    gates_diff, {"x01": pt[0], "x10": pt[1]}, modulus=mod
                ),
                degree=2,
                num_vars=2,
                modulus=mod,
                trials=10,
                seed=42,
            )
        )

        # Cycle detection and syntactic multilinearity violation
        with self.assertRaises(ValueError):
            self.mod.multilinear_circuit_eval(
                [("var", "x", "x"), ("add", "s", "x", "x"), ("mul", "bad", "s", "x")],
                {"x": 5},
            )
        with self.assertRaises(ValueError):
            self.mod.multilinear_circuit_eval(
                [("add", "a", "b", "c"), ("add", "b", "a", "c"), ("const", "c", 1)],
                {},
            )


class TestBranch27DistributedGraphAlgorithms(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        mod_path = (
            ROOT
            / "03-beyond-tda"
            / "branches"
            / "27-distributed-and-parallel-graph-algorithms"
            / "distributed_graph_algorithms.py"
        )
        cls.mod = _load_module("branch_27_distributed_graph_algorithms", mod_path)

    def test_module_self_tests(self) -> None:
        self.mod.run_self_tests()

    def test_cole_vishkin_3color_ring(self) -> None:
        # Minimal edge cases
        self.assertEqual(self.mod.cole_vishkin_3color_ring(1), ([0], 0))
        c2, _ = self.mod.cole_vishkin_3color_ring(2, identifiers=[99, 100])
        self.assertEqual(len(set(c2)), 2)

        # Odd and even rings up to n=1000 with 30-bit arbitrary unique IDs
        rng = random.Random(2701)
        for n in (3, 5, 16, 101, 1000):
            ids = rng.sample(range(1 << 30), n)
            colors, rounds = self.mod.cole_vishkin_3color_ring(n, identifiers=ids)
            self.assertEqual(len(colors), n)
            self.assertTrue(set(colors).issubset({0, 1, 2}))
            for i in range(n):
                self.assertNotEqual(colors[i], colors[(i + 1) % n])
            self.assertLessEqual(rounds, 12)

        with self.assertRaises(ValueError):
            self.mod.cole_vishkin_3color_ring(4, identifiers=[1, 2, 2, 3])

    def test_linial_o_delta2_coloring(self) -> None:
        # Empty and edgeless graphs
        self.assertEqual(self.mod.linial_o_delta2_coloring(0, []), ([], 0))
        self.assertEqual(self.mod.linial_o_delta2_coloring(5, []), ([0, 0, 0, 0, 0], 0))

        # Path/cycle & random bounded-degree graphs
        rng = random.Random(2702)
        n = 300
        delta_cap = 3
        deg = [0] * n
        edge_set: Set[Tuple[int, int]] = set()
        for _ in range(1500):
            u, v = rng.randrange(n), rng.randrange(n)
            if u != v:
                e = (u, v) if u < v else (v, u)
                if e not in edge_set and deg[u] < delta_cap and deg[v] < delta_cap:
                    edge_set.add(e)
                    deg[u] += 1
                    deg[v] += 1
        edges = sorted(edge_set)
        actual_delta = max(deg)

        colors, rounds = self.mod.linial_o_delta2_coloring(n, edges)
        self.assertGreaterEqual(rounds, 1)
        for u, v in edges:
            self.assertNotEqual(colors[u], colors[v])
        self.assertLessEqual(max(colors) + 1, 16 * actual_delta * actual_delta)

        # Explicit prime test over GF(11): 11 > 3 * 2, 11^3 = 1331 >= 300
        colors_p, rounds_p = self.mod.linial_o_delta2_coloring(n, edges, prime=11)
        self.assertEqual(rounds_p, 1)
        for u, v in edges:
            self.assertNotEqual(colors_p[u], colors_p[v])
        self.assertLess(max(colors_p), 121)

        with self.assertRaises(ValueError):
            self.mod.linial_o_delta2_coloring(n, edges, prime=5)  # 5 <= Delta * d

    def test_luby_mis_local_invariants(self) -> None:
        self.assertEqual(self.mod.luby_mis_local(0, []), (set(), 0))
        self.assertEqual(self.mod.luby_mis_local(4, []), ({0, 1, 2, 3}, 1))

        rng = random.Random(2703)
        for n, prob in [(15, 0.3), (40, 0.2), (80, 0.15)]:
            edges = [
                (u, v)
                for u in range(n)
                for v in range(u + 1, n)
                if rng.random() < prob
            ]
            mis1, rounds1 = self.mod.luby_mis_local(n, edges, seed=99)
            mis2, rounds2 = self.mod.luby_mis_local(n, edges, seed=99)
            self.assertEqual((mis1, rounds1), (mis2, rounds2))

            adj: List[Set[int]] = [set() for _ in range(n)]
            for u, v in edges:
                adj[u].add(v)
                adj[v].add(u)
            for u in mis1:
                self.assertTrue(all(v not in mis1 for v in adj[u]))
            for v in range(n):
                if v not in mis1:
                    self.assertTrue(any(u in mis1 for u in adj[v]))

    def test_congest_ghs_mst_vs_kruskal_oracle(self) -> None:
        # Empty and singleton graphs
        self.assertEqual(self.mod.congest_ghs_mst(0, []), ([], 0, 0, 0))
        self.assertEqual(self.mod.congest_ghs_mst(1, []), ([], 0, 0, 0))

        # Randomized connected & disconnected graphs with duplicate weights & parallel edges
        rng = random.Random(2704)
        for trial in range(15):
            n = rng.randint(5, 25)
            edges: List[Tuple[int, int, int]] = []
            # Create 1 or 2 components
            split = n if trial % 3 != 0 else n // 2
            for start, end in [(0, split), (split, n)]:
                for v in range(start + 1, end):
                    u = rng.randrange(start, v)
                    edges.append((u, v, rng.randint(1, 20)))
            for _ in range(n * 2):
                u, v = rng.randrange(n), rng.randrange(n)
                if u != v and ((u < split) == (v < split)):
                    edges.append((u, v, rng.randint(1, 20)))

            oracle_mst, oracle_weight = _kruskal_msf_oracle(n, edges)
            ghs_mst, ghs_weight, rounds, max_bits = self.mod.congest_ghs_mst(n, edges)

            self.assertEqual(ghs_weight, oracle_weight)
            self.assertEqual(len(ghs_mst), len(oracle_mst))
            # Verify acyclicity & same connected components
            self.assertEqual(
                _bfs_components_oracle(n, [(u, v) for u, v, _ in ghs_mst]),
                _bfs_components_oracle(n, [(u, v) for u, v, _ in edges]),
            )
            self.assertGreaterEqual(rounds, 1)
            # CONGEST O(log n)-bit edge message bound
            self.assertLessEqual(max_bits, 2 + 2 * math.ceil(math.log2(max(n, 2))) + 10)

    def test_mpc_graph_exponentiation_cc_vs_bfs_oracle(self) -> None:
        self.assertEqual(self.mod.mpc_graph_exponentiation_cc(0, []), ([], 0))
        self.assertEqual(
            self.mod.mpc_graph_exponentiation_cc(4, []),
            ([{0}, {1}, {2}, {3}], 0),
        )

        rng = random.Random(2705)
        for n in (6, 20, 64, 150):
            edges = [
                (rng.randrange(n), rng.randrange(n))
                for _ in range(n)
            ]
            oracle_comps = _bfs_components_oracle(n, edges)
            mpc_comps, rounds = self.mod.mpc_graph_exponentiation_cc(n, edges)
            self.assertEqual(mpc_comps, oracle_comps)
            self.assertLessEqual(rounds, 2 * math.ceil(math.log2(max(n, 2))) + 1)

        # Long path check (O(log n) rounds)
        path_edges = [(i, i + 1) for i in range(255)]
        comps, path_rounds = self.mod.mpc_graph_exponentiation_cc(256, path_edges)
        self.assertEqual(comps, [set(range(256))])
        self.assertLessEqual(path_rounds, 10)


class TestInspectCurriculumTool(unittest.TestCase):
    def test_dynamic_exercise_scan(self) -> None:
        sys.path.insert(0, str(ROOT / "python" / "tools"))
        import inspect_curriculum as ic

        stats = ic.scan_exercise_counts()
        self.assertGreaterEqual(stats["total_suites"], 50)
        self.assertGreaterEqual(stats["total_exercises"], 598)
        self.assertEqual(stats["stages"]["00"]["exercises"], 75)
        self.assertEqual(stats["stages"]["01"]["exercises"], 135)
        self.assertEqual(stats["stages"]["02"]["exercises"], 165)
        self.assertGreaterEqual(stats["stages"]["03"]["exercises"], 223)


if __name__ == "__main__":
    unittest.main()
