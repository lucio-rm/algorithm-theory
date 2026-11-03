"""
Randomized Algorithms: 9 Canonical Probabilistic Paradigms
Module 01.09 - Core Theory of Algorithms

This module provides standard-library implementations of:
1. Randomized Quicksort (expected O(n log n) comparisons, in-place).
2. Randomized Quickselect (expected O(n) order statistics selection).
3. Karger's Min-Cut via Random Contraction (O(V^2) per trial, success >= 2 / (n(n-1))).
4. Karger-Stein Fast Min-Cut (Recursive contraction in O(n^2 log n) time).
5. Freivalds' Matrix Product Verification (O(n^2) verification with error <= 1/2^k).
6. Miller-Rabin Probabilistic Primality Test (error <= (1/4)^k).
7. Universal Hashing (2-Universal Hash Family Carter-Wegman).
8. Method of Conditional Expectations (Deterministic 1/2-approximation for Max-Cut).
9. Moser-Tardos Algorithmic Lovász Local Lemma (Resampling solver for k-CNF).
"""

import random
import math
from typing import List, Tuple, Dict, Set, Optional, Any, Callable
from collections import defaultdict


# =====================================================================
# 1. Randomized Quicksort (In-Place, Expected O(n log n))
# =====================================================================

def randomized_quicksort(arr: List[Any], low: int = 0, high: Optional[int] = None) -> List[Any]:
    """
    Randomized Quicksort in-place.
    Chooses a uniform random pivot in [low, high] to defeat adversarial inputs.
    Expected comparisons: 2 * n * ln(n) ~ 1.386 * n * log2(n).
    """
    if high is None:
        high = len(arr) - 1

    def _quicksort(l: int, r: int):
        if l < r:
            # Pick random pivot and swap with r
            pivot_idx = random.randint(l, r)
            arr[pivot_idx], arr[r] = arr[r], arr[pivot_idx]

            pivot = arr[r]
            i = l - 1
            for j in range(l, r):
                if arr[j] <= pivot:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]
            arr[i + 1], arr[r] = arr[r], arr[i + 1]
            p = i + 1

            _quicksort(l, p - 1)
            _quicksort(p + 1, r)

    _quicksort(low, high)
    return arr


# =====================================================================
# 2. Randomized Quickselect (Expected O(n))
# =====================================================================

def randomized_quickselect(arr: List[Any], k: int) -> Any:
    """
    Randomized Quickselect: finds the k-th smallest element (0-indexed).
    Expected running time: O(n).
    """
    if not 0 <= k < len(arr):
        raise IndexError("Index k out of bounds.")

    items = list(arr)

    def _select(l: int, r: int, target_k: int) -> Any:
        if l == r:
            return items[l]

        pivot_idx = random.randint(l, r)
        items[pivot_idx], items[r] = items[r], items[pivot_idx]
        pivot = items[r]

        i = l - 1
        for j in range(l, r):
            if items[j] <= pivot:
                i += 1
                items[i], items[j] = items[j], items[i]
        items[i + 1], items[r] = items[r], items[i + 1]
        p = i + 1

        if p == target_k:
            return items[p]
        elif target_k < p:
            return _select(l, p - 1, target_k)
        else:
            return _select(p + 1, r, target_k)

    return _select(0, len(items) - 1, k)


# =====================================================================
# 3. Karger's Min-Cut via Random Contraction
# =====================================================================

class DisjointSet:
    """Disjoint Set Union (Union-Find) with path compression and union by rank."""
    def __init__(self, elements: List[int]):
        self.parent = {x: x for x in elements}
        self.rank = {x: 0 for x in elements}
        self.num_components = len(elements)

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        self.num_components -= 1
        return True


def karger_single_contraction(n: int, edges: List[Tuple[int, int]], target_vertices: int = 2) -> Tuple[int, DisjointSet]:
    """
    Single run of Karger's contraction algorithm until 'target_vertices' components remain.
    Returns (cut_size, dsu).
    """
    dsu = DisjointSet(list(range(n)))
    edge_list = list(edges)
    random.shuffle(edge_list)

    for u, v in edge_list:
        if dsu.num_components <= target_vertices:
            break
        dsu.union(u, v)

    # Count cut edges between distinct remaining components
    cut_size = 0
    for u, v in edges:
        if dsu.find(u) != dsu.find(v):
            cut_size += 1

    return cut_size, dsu


def karger_min_cut(n: int, edges: List[Tuple[int, int]], num_trials: Optional[int] = None) -> int:
    """
    Karger's Min-Cut Algorithm:
    Repeats random contraction T = O(n^2 log n) times to achieve high success probability.
    """
    if num_trials is None:
        num_trials = max(1, int(n * (n - 1) * math.log(max(2, n)) / 2))

    min_cut = len(edges)
    for _ in range(num_trials):
        cut_size, _ = karger_single_contraction(n, edges, target_vertices=2)
        if cut_size < min_cut:
            min_cut = cut_size

    return min_cut


# =====================================================================
# 4. Karger-Stein Fast Recursive Contraction
# =====================================================================

def karger_stein_fast_min_cut(n: int, edges: List[Tuple[int, int]]) -> int:
    """
    Karger-Stein Recursive Min-Cut Algorithm:
    Contract to n / sqrt(2) vertices, then recurse twice.
    Time Complexity: O(n^2 log n).
    Success Probability: Omega(1 / log n) per full run.
    """
    def _contract_subgraph(node_list: List[int], edge_list: List[Tuple[int, int]], target: int) -> Tuple[List[int], List[Tuple[int, int]]]:
        dsu = DisjointSet(node_list)
        random.shuffle(edge_list)
        for u, v in edge_list:
            if dsu.num_components <= target:
                break
            dsu.union(u, v)

        # Remaining super-nodes
        remaining_nodes = list(set(dsu.find(x) for x in node_list))
        # Filter multi-edges between surviving components (remove self-loops)
        new_edges = []
        for u, v in edge_list:
            ru, rv = dsu.find(u), dsu.find(v)
            if ru != rv:
                new_edges.append((ru, rv))
        return remaining_nodes, new_edges

    def _fast_min_cut(nodes: List[int], curr_edges: List[Tuple[int, int]]) -> int:
        num_v = len(nodes)
        if num_v <= 6:
            # Base case: run basic contraction directly
            if not curr_edges:
                return 0
            best = len(curr_edges)
            for _ in range(15):
                cut, _ = karger_single_contraction(max(nodes) + 1, curr_edges, target_vertices=2)
                if cut < best:
                    best = cut
            return best

        target = max(2, int(math.ceil(num_v / math.sqrt(2))))

        # Branch 1
        nodes1, edges1 = _contract_subgraph(nodes, curr_edges, target)
        cut1 = _fast_min_cut(nodes1, edges1)

        # Branch 2
        nodes2, edges2 = _contract_subgraph(nodes, curr_edges, target)
        cut2 = _fast_min_cut(nodes2, edges2)

        return min(cut1, cut2)

    all_nodes = list(range(n))
    # Run repeated rounds to amplify success
    rounds = max(1, int(math.log(max(2, n)) ** 2))
    best_cut = len(edges)
    for _ in range(rounds):
        cut = _fast_min_cut(all_nodes, list(edges))
        if cut < best_cut:
            best_cut = cut

    return best_cut


# =====================================================================
# 5. Freivalds' Matrix Product Verification
# =====================================================================

def freivalds_verify(A: List[List[int]], B: List[List[int]], C: List[List[int]], k_trials: int = 20) -> bool:
    """
    Freivalds' Algorithm: Verifies if A * B == C in O(k * n^2) time.
    Random test vector r in {0, 1}^n.
    Checks whether A * (B * r) == C * r.
    If A * B != C, Pr[A * B * r == C * r] <= 1/2.
    Repeating k times reduces error probability to <= (1/2)^k.
    """
    n = len(A)
    if not (len(B) == n and len(C) == n and len(A[0]) == n and len(B[0]) == n and len(C[0]) == n):
        raise ValueError("Matrices must be n x n square matrices.")

    def mat_vec_mul(M: List[List[int]], v: List[int]) -> List[int]:
        res = [0] * n
        for i in range(n):
            s = 0
            row = M[i]
            for j in range(n):
                s += row[j] * v[j]
            res[i] = s
        return res

    for _ in range(k_trials):
        # Choose random vector r in {0, 1}^n
        r = [random.randint(0, 1) for _ in range(n)]

        # Compute Br = B * r in O(n^2)
        Br = mat_vec_mul(B, r)
        # Compute ABr = A * (B * r) in O(n^2)
        ABr = mat_vec_mul(A, Br)
        # Compute Cr = C * r in O(n^2)
        Cr = mat_vec_mul(C, r)

        # Compare ABr and Cr
        if ABr != Cr:
            return False  # Definitely not equal

    return True  # Equal with probability >= 1 - (1/2)^k


# =====================================================================
# 6. Miller-Rabin Probabilistic Primality Test
# =====================================================================

def miller_rabin_test(n: int, k_trials: int = 20) -> bool:
    """
    Miller-Rabin Probabilistic Primality Test.
    Returns False if n is composite, True if n is probably prime.
    Error probability for composite n: <= (1/4)^k.
    Time Complexity: O(k * log^3 n).
    """
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    # Write n - 1 = 2^s * d with d odd
    s = 0
    d = n - 1
    while d % 2 == 0:
        d //= 2
        s += 1

    for _ in range(k_trials):
        a = random.randint(2, n - 2)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue

        composite = True
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                composite = False
                break

        if composite:
            return False

    return True


# =====================================================================
# 7. Universal Hashing (Carter-Wegman 2-Universal Family)
# =====================================================================

class UniversalHashFamily:
    """
    Carter-Wegman 2-Universal Hash Family:
      h_{a,b}(x) = ((a * x + b) mod p) mod m
    where p is a prime > max(universe), a in {1, ..., p-1}, b in {0, ..., p-1}.

    Property: For any x != y, Pr_{a,b}[h_{a,b}(x) == h_{a,b}(y)] <= 1 / m.
    """
    def __init__(self, m: int, prime: int = 1000000007):
        self.m = m
        self.p = prime
        self.a = random.randint(1, self.p - 1)
        self.b = random.randint(0, self.p - 1)

    def hash(self, x: int) -> int:
        return ((self.a * x + self.b) % self.p) % self.m

    def rehash(self) -> None:
        self.a = random.randint(1, self.p - 1)
        self.b = random.randint(0, self.p - 1)


# =====================================================================
# 8. Method of Conditional Expectations (Derandomizing Max-Cut)
# =====================================================================

def max_cut_conditional_expectations(n: int, edges: List[Tuple[int, int]]) -> Tuple[Set[int], Set[int], int]:
    """
    Deterministic 1/2-Approximation for Max-Cut via the Method of Conditional Expectations.
    Derandomizes the uniform random coin toss (Pr[v in A] = 1/2).
    At each step i (0..n-1), chooses v_i in A or v_i in B to maximize:
      E[Cut | x_0, ..., x_i]

    Guarantee:
      Cut(A, B) >= |E| / 2 >= OPT / 2.
    Time Complexity: O(V + E).
    """
    adj = defaultdict(list)
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    assignment: Dict[int, int] = {}  # 0 for A, 1 for B

    for v in range(n):
        # Calculate cut contribution with already decided neighbors
        # If we put v in A (0):
        # Edges to neighbors in B (1) are cut (+1).
        # Edges to neighbors in A (0) are not cut (0).
        # Edges to undecided neighbors contribute 1/2 each (independent of v's assignment!).
        edges_to_B = sum(1 for u in adj[v] if u in assignment and assignment[u] == 1)
        edges_to_A = sum(1 for u in adj[v] if u in assignment and assignment[u] == 0)

        # E[Cut | v in A] - E[Cut | v in B] = edges_to_B - edges_to_A
        if edges_to_B >= edges_to_A:
            assignment[v] = 0  # Place v in A
        else:
            assignment[v] = 1  # Place v in B

    A = {v for v, side in assignment.items() if side == 0}
    B = {v for v, side in assignment.items() if side == 1}

    cut_edges = sum(1 for u, v in edges if assignment[u] != assignment[v])
    return A, B, cut_edges


# =====================================================================
# 9. Moser-Tardos Algorithmic Lovász Local Lemma (Resampling Solver)
# =====================================================================

def moser_tardos_kcnf_solve(num_vars: int, clauses: List[List[int]], max_steps: int = 100000) -> Optional[Dict[int, bool]]:
    """
    Moser-Tardos Algorithmic Lovász Local Lemma for k-CNF formulas.
    Variables: 1..num_vars.
    Clauses: list of clauses, each a list of literals.
    Condition: If e * p * (d + 1) <= 1, where p = 2^(-k) and d is the max degree
    in the dependency graph, the algorithm halts in expected O(m / d) resampling steps.

    Returns a satisfying assignment if found within max_steps, else None.
    """
    # Initialize variables uniformly at random in {True, False}
    assignment: Dict[int, bool] = {i: random.choice([True, False]) for i in range(1, num_vars + 1)}

    def is_clause_violated(c: List[int]) -> bool:
        for lit in c:
            var = abs(lit)
            val = assignment[var]
            if lit > 0 and val:
                return False
            if lit < 0 and not val:
                return False
        return True

    steps = 0
    while steps < max_steps:
        # Find any violated clause
        violated_idx: Optional[int] = None
        for idx, c in enumerate(clauses):
            if is_clause_violated(c):
                violated_idx = idx
                break

        if violated_idx is None:
            # All clauses satisfied!
            return assignment

        # Resample all variables in the violated clause
        violated_clause = clauses[violated_idx]
        for lit in violated_clause:
            var = abs(lit)
            assignment[var] = random.choice([True, False])

        steps += 1

    return None


# =====================================================================
# 10. Self-Tests and Verification
# =====================================================================

def test_quicksort_quickselect():
    print("Testing Randomized Quicksort and Quickselect...")
    arr = [42, 17, 88, 3, 5, 23, 99, 1, 14, 27]
    sorted_arr = randomized_quicksort(list(arr))
    assert sorted_arr == sorted(arr)

    for k in range(len(arr)):
        val = randomized_quickselect(arr, k)
        assert val == sorted_arr[k]
    print("  Quicksort and Quickselect passed.")


def test_min_cut():
    print("Testing Karger and Karger-Stein Min-Cut...")
    # Graph with 2 triangles connected by a single bridge edge (2, 3)
    # Triangle 1: 0, 1, 2
    # Triangle 2: 3, 4, 5
    # Min cut is exactly 1 (the edge (2, 3))
    n = 6
    edges = [
        (0, 1), (1, 2), (2, 0),
        (3, 4), (4, 5), (5, 3),
        (2, 3)
    ]
    cut_karger = karger_min_cut(n, edges, num_trials=30)
    assert cut_karger == 1
    cut_karger_stein = karger_stein_fast_min_cut(n, edges)
    assert cut_karger_stein == 1
    print(f"  Min-cut found: {cut_karger}")
    print("  Karger and Karger-Stein tests passed.")


def test_freivalds():
    print("Testing Freivalds Matrix Product Verification...")
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]
    # Actual product: [[19, 22], [43, 50]]
    C_correct = [[19, 22], [43, 50]]
    C_wrong = [[19, 22], [43, 51]]

    assert freivalds_verify(A, B, C_correct, k_trials=15) is True
    assert freivalds_verify(A, B, C_wrong, k_trials=15) is False
    print("  Freivalds verification tests passed.")


def test_miller_rabin():
    print("Testing Miller-Rabin Primality Test...")
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 101, 1009, 10007]
    composites = [4, 6, 8, 9, 15, 21, 25, 27, 33, 35, 91, 561, 1105, 1729]  # Includes Carmichael numbers

    for p in primes:
        assert miller_rabin_test(p, k_trials=10) is True, f"Failed for prime {p}"

    for c in composites:
        assert miller_rabin_test(c, k_trials=10) is False, f"Failed for composite {c}"
    print("  Miller-Rabin primality tests passed.")


def test_universal_hashing():
    print("Testing Universal Hashing...")
    uh = UniversalHashFamily(m=10)
    hashes = [uh.hash(x) for x in range(100)]
    assert all(0 <= h < 10 for h in hashes)
    print("  Universal Hashing passed.")


def test_conditional_expectations_max_cut():
    print("Testing Method of Conditional Expectations for Max-Cut...")
    # K_4 has 6 edges. Max-cut is 4. Deterministic bound is >= 6/2 = 3.
    n = 4
    edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    A, B, cut_size = max_cut_conditional_expectations(n, edges)
    assert cut_size >= len(edges) / 2
    assert cut_size >= 3
    print(f"  Derandomized Max-Cut achieved: {cut_size} / {len(edges)} edges.")
    print("  Conditional Expectations passed.")


def test_moser_tardos():
    print("Testing Moser-Tardos Algorithmic Lovasz Local Lemma...")
    # Simple satisfiable 3-CNF formula
    num_vars = 6
    clauses = [
        [1, 2, 3],
        [-1, -2, 4],
        [2, -3, 5],
        [-4, -5, 6],
        [-1, 3, -6]
    ]
    assignment = moser_tardos_kcnf_solve(num_vars, clauses)
    assert assignment is not None
    # Verify assignment satisfies all clauses
    for c in clauses:
        sat = any(assignment[abs(lit)] if lit > 0 else (not assignment[abs(lit)]) for lit in c)
        assert sat is True
    print(f"  Moser-Tardos satisfying assignment found: {assignment}")
    print("  Moser-Tardos passed.")


if __name__ == "__main__":
    test_quicksort_quickselect()
    test_min_cut()
    test_freivalds()
    test_miller_rabin()
    test_universal_hashing()
    test_conditional_expectations_max_cut()
    test_moser_tardos()
    print("All Randomized Algorithms tests passed successfully!")
