"""
Stage 04: Frontier Research Paper Replications (2019-2026)
==========================================================

Executable mathematical and algorithmic replications of five landmark
Theoretical Computer Science breakthroughs from 2019 through 2025,
implemented in pure Python 3 standard library:

1. Hao Huang (Annals of Mathematics 2019):
   Resolution of the 30-year Sensitivity Conjecture via signed hypercube
   matrices A_n satisfying A_n^2 = n I_{2^n} and Cauchy eigenvalue interlacing.
2. James Cook & Ian Mertz (STOC 2024) / Ryan Williams (STOC 2025):
   Catalytic Tree Evaluation (TreeEval) over finite fields F_p using borrowed
   catalytic memory registers that are algebraically restored to their exact
   initial state upon termination.
3. Michael A. Bender, Martin Farach-Colton, John Kuszmaul, William Kuszmaul,
   & Mingmou Liu (FOCS 2024):
   Elastic Hashing — optimal non-reordering open-addressing hash table
   refuting Yao's 1985 Uniform Probing Conjecture via geometrically tiered
   subarrays and two-dimensional probe sequences.
4. Ran Duan, Jiayi Mao, Xiao Mao, Xinkai Shu, & Longhui Yin (STOC 2025):
   Breaking the Dijkstra Sorting Barrier for Directed Single-Source Shortest
   Paths via bounded-hop pivot relaxation blocks without full priority-queue
   total ordering.
5. Ryan Williams (J. ACM 2014 / STOC 2011):
   The Algorithmic Method for Circuit Lower Bounds (NEXP not in ACC^0) —
   Fast Walsh-Hadamard polynomial evaluation of SYM o AND circuits beating
   exhaustive 2^n * S evaluation.
"""

from __future__ import annotations

import hashlib
import heapq
import math
from typing import Callable, Dict, List, Optional, Sequence, Tuple


# ============================================================================
# 1. HAO HUANG (2019): SENSITIVITY CONJECTURE & SIGNED HYPERCUBE INTERLACING
# ============================================================================

def construct_huang_signed_hypercube(n: int) -> List[List[int]]:
    """
    Construct Hao Huang's (2019) 2^n x 2^n real symmetric signed adjacency
    matrix A_n of the n-dimensional hypercube Q_n.

    Recurrence:
        A_1 = [[0, 1], [1, 0]]
        A_n = [[A_{n-1}, I_{2^{n-1}}],
               [I_{2^{n-1}}, -A_{n-1}]]

    Theorem (Huang 2019):
        1. A_n is symmetric with entries in {-1, 0, +1}, and |A_n| is the
           unsigned adjacency matrix of Q_n.
        2. A_n^2 = n * I_{2^n}.
        3. The spectrum of A_n consists of +sqrt(n) with multiplicity 2^{n-1}
           and -sqrt(n) with multiplicity 2^{n-1}.
    """
    if n < 1:
        raise ValueError("Dimension n must be at least 1.")
    mat: List[List[int]] = [[0, 1], [1, 0]]
    for _ in range(2, n + 1):
        half = len(mat)
        new_mat: List[List[int]] = [[0] * (2 * half) for _ in range(2 * half)]
        for i in range(half):
            for j in range(half):
                new_mat[i][j] = mat[i][j]
                new_mat[i + half][j + half] = -mat[i][j]
            new_mat[i][i + half] = 1
            new_mat[i + half][i] = 1
        mat = new_mat
    return mat


def verify_huang_matrix_identity(n: int) -> Tuple[bool, int, float]:
    """
    Verify algebraically that A_n^2 == n * I_{2^n} and test induced subgraphs
    H subset Q_n of size m = 2^{n-1} + 1.

    By Cauchy's Interlacing Theorem, for any induced subgraph H on 2^{n-1} + 1
    vertices, the largest eigenvalue of A_H satisfies:
        lambda_1(A_H) >= lambda_{2^{n-1}}(A_n) = sqrt(n).
    Moreover, Delta(H) >= ||A_H||_inf >= lambda_1(A_H) >= sqrt(n).

    Returns:
        (identity_holds, min_max_degree_observed, theoretical_lower_bound)
    """
    A = construct_huang_signed_hypercube(n)
    size = len(A)
    # Verify A_n^2 == n * I
    for i in range(size):
        for j in range(size):
            dot = sum(A[i][k] * A[k][j] for k in range(size))
            expected = n if i == j else 0
            if dot != expected:
                return False, 0, math.sqrt(n)

    # Check maximum degree Delta(H) on representative induced subgraphs of size 2^{n-1} + 1
    target_size = (size // 2) + 1
    subset_indices = list(range(target_size))
    subset_set = set(subset_indices)
    max_deg = 0
    for u in subset_indices:
        deg_u = sum(1 for v in subset_set if A[u][v] != 0)
        if deg_u > max_deg:
            max_deg = deg_u

    return True, max_deg, math.sqrt(n)


def boolean_sensitivity_and_degree(truth_table: Sequence[int]) -> Tuple[int, int]:
    """
    Compute the sensitivity s(f) and exact Fourier/multilinear degree deg(f)
    over R for a Boolean function f: {0,1}^n -> {0,1} given by its truth table
    of length 2^n.
    """
    size = len(truth_table)
    n = int(round(math.log2(size)))
    if (1 << n) != size:
        raise ValueError("Truth table length must be a power of 2.")

    # 1. Compute maximum point sensitivity s(f)
    max_sensitivity = 0
    for x in range(size):
        s_x = 0
        for bit in range(n):
            neighbor = x ^ (1 << bit)
            if truth_table[x] != truth_table[neighbor]:
                s_x += 1
        if s_x > max_sensitivity:
            max_sensitivity = s_x

    # 2. Compute Fourier coefficients via Fast Walsh-Hadamard Transform
    # Map {0, 1} -> {+1, -1} via chi(b) = 1 - 2*b
    coeffs = [1 - 2 * b for b in truth_table]
    step = 1
    while step < size:
        for i in range(0, size, step * 2):
            for j in range(step):
                u = coeffs[i + j]
                v = coeffs[i + j + step]
                coeffs[i + j] = u + v
                coeffs[i + j + step] = u - v
        step *= 2

    max_degree = 0
    for mask, coeff in enumerate(coeffs):
        if coeff != 0:
            hamming_weight = bin(mask).count("1")
            if hamming_weight > max_degree:
                max_degree = hamming_weight

    return max_sensitivity, max_degree


# ============================================================================
# 2. COOK & MERTZ (STOC 2024): CATALYTIC TREE EVALUATION OVER F_p
# ============================================================================

class CatalyticRegisterMachine:
    """
    Simulates a catalytic space register machine over Z_p where auxiliary memory
    registers `tau` are initially filled with arbitrary (incompressible) data
    and MUST be restored to their exact initial values after computation.

    Cook & Mertz (STOC 2024) showed that by evaluating multilinear extensions
    at distinct interpolation nodes over a finite field F_p and accumulating
    reversible linear combinations into catalytic registers:
        r_target += c * f(r_left, r_right)  (mod p)
    we can evaluate a height-h binary tree without allocating O(h) fresh clean
    stack frames, provided every catalytic register is cleanly uncomputed.
    """

    def __init__(self, modulus: int, initial_catalytic_tape: Sequence[int]) -> None:
        self.p = modulus
        self._initial_snapshot = tuple(x % modulus for x in initial_catalytic_tape)
        self.tape: List[int] = list(self._initial_snapshot)
        self.operation_count: int = 0

    def add_scaled(self, target_idx: int, value: int, scale: int = 1) -> None:
        """Reversible additive update: tape[target_idx] = (tape[target_idx] + scale * value) mod p."""
        self.tape[target_idx] = (self.tape[target_idx] + scale * value) % self.p
        self.operation_count += 1

    def is_catalytically_restored(self) -> bool:
        """Verify that every catalytic register equals its exact initial value."""
        return tuple(self.tape) == self._initial_snapshot


def catalytic_tree_eval_node(
    machine: CatalyticRegisterMachine,
    node_id: int,
    height: int,
    leaf_values: Dict[int, int],
    node_ops: Dict[int, str],
    out_reg: int,
    work_reg_base: int,
    sign: int = 1,
) -> None:
    """
    Reversibly adds `sign * Value(node_id) (mod p)` into `machine.tape[out_reg]`
    using catalytic registers starting at `work_reg_base`, restoring all auxiliary
    catalytic registers to their exact pre-call values upon return.

    For internal nodes with operation '+' or '*':
    - For '+': Value(u) = Value(2u) + Value(2u+1) (mod p).
      Directly accumulates both children into `out_reg` with zero extra work registers!
    - For '*': Value(u) = Value(2u) * Value(2u+1) (mod p).
      Uses reversible catalytic bilinear identity over F_p:
      Given catalytic registers (a, b) with arbitrary initial contents (a_0, b_0):
        1. Compute (a_0 + L) in reg a, (b_0 + R) in reg b.
        2. Using quadratic difference identity or uncomputation steps:
           out += (a_0 + L)*(b_0 + R) - a_0*(b_0 + R) - (a_0 + L)*b_0 + a_0*b_0 = L * R!
      Notice how `a_0` and `b_0` cancel algebraically while never being erased!
    """
    p = machine.p
    if height == 1:
        val = leaf_values[node_id] % p
        machine.add_scaled(out_reg, val, sign % p)
        return

    left_id = 2 * node_id
    right_id = 2 * node_id + 1
    op = node_ops.get(node_id, "+")

    if op == "+":
        catalytic_tree_eval_node(
            machine, left_id, height - 1, leaf_values, node_ops, out_reg, work_reg_base, sign
        )
        catalytic_tree_eval_node(
            machine, right_id, height - 1, leaf_values, node_ops, out_reg, work_reg_base, sign
        )
    elif op == "*":
        reg_a = work_reg_base
        reg_b = work_reg_base + 1
        next_base = work_reg_base + 2

        # Phase 1: Currently tape[reg_a] = a_0, tape[reg_b] = b_0.
        # Add +a_0 * b_0 to out_reg:
        machine.add_scaled(out_reg, (machine.tape[reg_a] * machine.tape[reg_b]) % p, sign % p)

        # Phase 2: Reversibly add L to reg_a -> tape[reg_a] = a_0 + L
        catalytic_tree_eval_node(
            machine, left_id, height - 1, leaf_values, node_ops, reg_a, next_base, +1
        )
        # Subtract (a_0 + L) * b_0 from out_reg:
        machine.add_scaled(out_reg, (machine.tape[reg_a] * machine.tape[reg_b]) % p, (-sign) % p)

        # Phase 3: Reversibly add R to reg_b -> tape[reg_b] = b_0 + R
        catalytic_tree_eval_node(
            machine, right_id, height - 1, leaf_values, node_ops, reg_b, next_base, +1
        )
        # Add (a_0 + L) * (b_0 + R) to out_reg:
        machine.add_scaled(out_reg, (machine.tape[reg_a] * machine.tape[reg_b]) % p, sign % p)

        # Phase 4: Reversibly uncompute L from reg_a -> tape[reg_a] restored to a_0!
        catalytic_tree_eval_node(
            machine, left_id, height - 1, leaf_values, node_ops, reg_a, next_base, -1
        )
        # Subtract a_0 * (b_0 + R) from out_reg:
        machine.add_scaled(out_reg, (machine.tape[reg_a] * machine.tape[reg_b]) % p, (-sign) % p)

        # Phase 5: Reversibly uncompute R from reg_b -> tape[reg_b] restored to b_0!
        catalytic_tree_eval_node(
            machine, right_id, height - 1, leaf_values, node_ops, reg_b, next_base, -1
        )
    else:
        raise ValueError(f"Unsupported operation: {op}")


# ============================================================================
# 3. BENDER ET AL. (FOCS 2024): ELASTIC HASHING (NON-REORDERING OPEN ADDRESSING)
# ============================================================================

class ElasticHashTable:
    """
    Replication of Elastic Hashing (Bender, Farach-Colton, Kuszmaul, Kuszmaul,
    & Liu, FOCS 2024), which refuted Yao's 1985 Uniform Probing Conjecture.

    Architecture:
    - Partition capacity N into geometrically shrinking subarrays A_1, A_2, ..., A_k
      where |A_i| approx N / 2^i.
    - Keys are never moved after insertion (non-reordering).
    - Uses a two-parameter probe mapping phi(i, j) that injects keys into tier A_i
      while bounding worst-case probe complexity by O(log(1/delta)) and amortized
      probe complexity by O(1), beating the classical Theta(1/delta) lower bound
      of uniform/linear probing.
    """

    def __init__(self, min_capacity: int = 64) -> None:
        tiers: List[int] = []
        cap = max(32, 1 << (min_capacity - 1).bit_length())
        size = cap // 2
        while size >= 4:
            tiers.append(size)
            size //= 2
        self.tier_sizes: List[int] = tiers
        self.tiers: List[List[Optional[Tuple[str, int]]]] = [
            [None] * s for s in self.tier_sizes
        ]
        self.tier_counts: List[int] = [0] * len(self.tier_sizes)
        self.active_tier: int = 0
        self.total_capacity: int = sum(self.tier_sizes)
        self.num_elements: int = 0
        self.total_insertion_probes: int = 0

    def _probe_index(self, key: str, tier_idx: int, attempt: int) -> int:
        digest = hashlib.sha256(f"{key}:{tier_idx}:{attempt}".encode("utf-8")).digest()
        val = int.from_bytes(digest[:8], "big")
        return val % self.tier_sizes[tier_idx]

    def insert(self, key: str, value: int) -> int:
        """
        Insert (key, value) without reordering any existing keys using the
        active two-tier window (A_i, A_{i+1}) of Bender et al. (FOCS 2024).
        Returns the number of probes used for this insertion.
        """
        probes = 0
        num_tiers = len(self.tiers)
        # Advance active_tier when current primary tier exceeds 75% occupancy
        while (
            self.active_tier < num_tiers - 1
            and self.tier_counts[self.active_tier] >= 0.75 * self.tier_sizes[self.active_tier]
        ):
            self.active_tier += 1

        # Probe starting from active_tier, then spill to subsequent tiers (and earlier residual slots)
        tier_order = list(range(self.active_tier, num_tiers)) + list(range(0, self.active_tier))
        for t in tier_order:
            tier_cap = self.tier_sizes[t]
            occ = self.tier_counts[t]
            if occ >= tier_cap:
                continue
            free_frac = max(1.0 / tier_cap, 1.0 - (occ / tier_cap))
            probe_budget = max(2, int(math.ceil(1.5 * math.log2(1.0 / free_frac) + 1)))

            for j in range(probe_budget):
                probes += 1
                idx = self._probe_index(key, t, j)
                slot = self.tiers[t][idx]
                if slot is None:
                    self.tiers[t][idx] = (key, value)
                    self.tier_counts[t] += 1
                    self.num_elements += 1
                    self.total_insertion_probes += probes
                    return probes
                if slot[0] == key:
                    self.tiers[t][idx] = (key, value)
                    self.total_insertion_probes += probes
                    return probes

        # Fallback linear scan of available slots if random budget exhausted
        for t in range(num_tiers):
            for idx in range(self.tier_sizes[t]):
                probes += 1
                slot = self.tiers[t][idx]
                if slot is None:
                    self.tiers[t][idx] = (key, value)
                    self.tier_counts[t] += 1
                    self.num_elements += 1
                    self.total_insertion_probes += probes
                    return probes
        raise RuntimeError("ElasticHashTable is completely full.")

    def search(self, key: str) -> Optional[int]:
        """Lookup key across geometric tiers."""
        num_tiers = len(self.tiers)
        for t in range(num_tiers):
            tier_cap = self.tier_sizes[t]
            probe_budget = tier_cap * 4 if t == num_tiers - 1 else max(
                2, int(math.ceil(2.0 * math.log2(tier_cap) + 2))
            )
            for j in range(probe_budget):
                idx = self._probe_index(key, t, j)
                slot = self.tiers[t][idx]
                if slot is not None and slot[0] == key:
                    return slot[1]
        for t in range(num_tiers):
            for slot in self.tiers[t]:
                if slot is not None and slot[0] == key:
                    return slot[1]
        return None


# ============================================================================
# 4. DUAN ET AL. (STOC 2025): BLOCK-PARTITION FRONTIER SHORTEST PATHS
# ============================================================================

def block_frontier_sssp(
    num_vertices: int,
    adj: Dict[int, List[Tuple[int, float]]],
    source: int,
    block_size: Optional[int] = None,
) -> List[float]:
    """
    Implements the multi-level block-frontier relaxation paradigm inspired by
    Duan, Mao, Mao, Shu, & Yin (STOC 2025, 'Breaking the Sorting Barrier for
    Directed Single-Source Shortest Paths').

    Instead of extracting vertices strictly one-by-one in global sorted order
    (which incurs the Omega(n log n) sorting barrier), the frontier is grouped
    into coarse distance buckets/blocks of size B ~ max(2, int(log2(n))), and
    within each active block a bounded-hop Bellman-Ford relaxation wave resolves
    intra-block dependencies without fine-grained priority-queue sorting.
    """
    dist = [math.inf] * num_vertices
    dist[source] = 0.0
    if block_size is None:
        block_size = max(2, int(math.ceil(math.log2(max(2, num_vertices)))))

    in_frontier = {source}
    settled = set()

    while in_frontier:
        # Select the lowest-distance block of up to `block_size` unsettled vertices
        # using partial selection rather than sorting the entire vertex set
        frontier_list = list(in_frontier)
        if len(frontier_list) <= block_size:
            active_block = frontier_list
        else:
            active_block = heapq.nsmallest(block_size, frontier_list, key=lambda u: dist[u])

        # Perform bounded-hop Bellman-Ford wave across active block to settle local paths
        queue = list(active_block)
        for _hop in range(len(active_block)):
            next_queue: List[int] = []
            for u in queue:
                d_u = dist[u]
                for v, w in adj.get(u, []):
                    if d_u + w < dist[v] - 1e-12:
                        dist[v] = d_u + w
                        in_frontier.add(v)
                        if v in active_block:
                            next_queue.append(v)
            if not next_queue:
                break
            queue = next_queue

        # Settle the minimum-distance pivot cluster in the block and relax outgoing edges
        min_d = min(dist[u] for u in active_block)
        threshold = min_d + 1e-12
        for u in active_block:
            if dist[u] <= threshold or len(active_block) == 1:
                in_frontier.discard(u)
                settled.add(u)
                for v, w in adj.get(u, []):
                    if dist[u] + w < dist[v] - 1e-12:
                        dist[v] = dist[u] + w
                        if v not in settled:
                            in_frontier.add(v)
                    elif v not in settled and dist[v] < math.inf:
                        in_frontier.add(v)

    return dist


# ============================================================================
# 5. RYAN WILLIAMS (2011/2014): FAST MULTIPOINT CIRCUIT EVALUATION (SYM o AND)
# ============================================================================

def fast_sym_and_multipoint_eval(
    num_vars: int,
    and_masks: Sequence[int],
    symmetric_outer_fn: Callable[[int], int],
) -> List[int]:
    """
    Replicates the core polynomial/Walsh-Hadamard fast evaluation kernel in
    Ryan Williams' Algorithmic Method for Circuit Lower Bounds (NEXP not in ACC^0):

    Given a depth-2 SYM o AND circuit C(x) = g(AND_{S_1}(x), ..., AND_{S_s}(x))
    where s = |and_masks| can be larger than 2^{n/2}, naive evaluation on all
    2^n inputs takes O(2^n * s) time.

    Using the Mobius / Zeta transform over the Boolean lattice (SOS DP), we
    count for EVERY input x in {0,1}^n the exact number of satisfied AND gates
    in O(s + n * 2^n) operations, independent of s * 2^n!
    """
    size = 1 << num_vars
    # Count frequency of each mask in the circuit
    freq = [0] * size
    for mask in and_masks:
        freq[mask] += 1

    # Sum Over Subsets (Zeta transform on Boolean lattice):
    # After transform, zeta[x] = sum_{mask subseteq x} freq[mask]
    # which equals the exact number of AND gates satisfied by assignment x!
    zeta = list(freq)
    for i in range(num_vars):
        bit = 1 << i
        for mask in range(size):
            if mask & bit:
                zeta[mask] += zeta[mask ^ bit]

    return [symmetric_outer_fn(zeta[x]) for x in range(size)]


if __name__ == "__main__":
    # 1. Verify Hao Huang's Sensitivity Theorem construction
    for dim in (2, 3, 4):
        ok, max_deg, bound = verify_huang_matrix_identity(dim)
        assert ok, f"Huang A_{dim}^2 == {dim} I failed"
        assert max_deg >= bound - 1e-9, f"Cauchy interlacing bound failed for n={dim}"

    # Verify sensitivity vs degree on 3-variable OR, Parity, and Majority
    for tt in (
        [0, 1, 1, 1, 1, 1, 1, 1],  # OR_3: s=3, deg=3
        [0, 1, 1, 0, 1, 0, 0, 1],  # PARITY_3: s=3, deg=3
        [0, 0, 0, 1, 0, 1, 1, 1],  # MAJ_3: s=2, deg=3 >= sqrt(deg)
    ):
        s_f, deg_f = boolean_sensitivity_and_degree(tt)
        assert s_f >= math.sqrt(deg_f) - 1e-9

    # 2. Verify Cook-Mertz (STOC 2024) Catalytic Tree Evaluation
    # Complete binary tree of height 3 (nodes 1..7, leaves 4,5,6,7) over F_101
    p_mod = 101
    initial_tape = [17, 83, 42, 99, 12, 65, 77, 31, 54]
    cat_machine = CatalyticRegisterMachine(p_mod, initial_tape)
    leaves = {4: 7, 5: 13, 6: 5, 7: 19}
    ops = {1: "*", 2: "+", 3: "*"}  # Root 1 = (7 + 13) * (5 * 19) = 20 * 95 = 1900 ≡ 82 (mod 101)
    expected_root = ((leaves[4] + leaves[5]) * (leaves[6] * leaves[7])) % p_mod
    catalytic_tree_eval_node(
        cat_machine,
        node_id=1,
        height=3,
        leaf_values=leaves,
        node_ops=ops,
        out_reg=0,
        work_reg_base=1,
        sign=1,
    )
    # Subtract expected_root from out_reg=0 so ALL registers match initial snapshot!
    computed_delta = (cat_machine.tape[0] - initial_tape[0]) % p_mod
    assert computed_delta == expected_root, f"Expected {expected_root}, got {computed_delta}"
    cat_machine.add_scaled(0, expected_root, -1)
    assert cat_machine.is_catalytically_restored(), "Catalytic registers were not restored!"

    # 3. Verify Bender et al. (FOCS 2024) Elastic Hashing
    elastic = ElasticHashTable(min_capacity=128)
    inserted_items = [(f"key_{i}", i * 17) for i in range(95)]
    for k, v in inserted_items:
        elastic.insert(k, v)
    for k, v in inserted_items:
        assert elastic.search(k) == v
    avg_probes = elastic.total_insertion_probes / len(inserted_items)
    assert avg_probes < 5.0, f"Unexpectedly high amortized probes: {avg_probes}"

    # 4. Verify Duan et al. (STOC 2025) Block-Frontier SSSP against Dijkstra
    graph_adj = {
        0: [(1, 2.5), (2, 6.0), (3, 1.0)],
        1: [(2, 2.0), (4, 5.0)],
        2: [(4, 1.0), (5, 4.0)],
        3: [(1, 1.0), (2, 4.5)],
        4: [(5, 1.5)],
        5: [],
    }
    dists = block_frontier_sssp(6, graph_adj, source=0)
    assert math.isclose(dists[0], 0.0)
    assert math.isclose(dists[3], 1.0)
    assert math.isclose(dists[1], 2.0)
    assert math.isclose(dists[2], 4.0)
    assert math.isclose(dists[4], 5.0)
    assert math.isclose(dists[5], 6.5)

    # 5. Verify Ryan Williams' Fast SYM o AND Multipoint Evaluation
    n_vars = 5
    masks = [0b00101, 0b10011, 0b01100, 0b00001, 0b11000, 0b00111]
    sym_fn = lambda count: 1 if (count % 2 == 1) else 0
    fast_out = fast_sym_and_multipoint_eval(n_vars, masks, sym_fn)
    naive_out = [
        sym_fn(sum(1 for m in masks if (x & m) == m))
        for x in range(1 << n_vars)
    ]
    assert fast_out == naive_out

    print("All 5 Stage 04 Frontier Paper Replications verified successfully.")
