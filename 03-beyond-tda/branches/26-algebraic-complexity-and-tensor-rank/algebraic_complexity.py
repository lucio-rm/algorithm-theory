#!/usr/bin/env python3
"""
Algebraic Complexity, Tensor Rank, Border Rank, and Arithmetic Circuits
=======================================================================

Pure Python 3 standard-library implementations for Branch 26 (03-algcomp):
1. Bilinear tensor decompositions for matrix multiplication <n, m, p>:
   - Exact rank-7 Strassen decomposition for <2, 2, 2> and verification over Q.
   - Power-of-two padded recursive Strassen matrix multiplication.
   - Bini-Capovani-Romani-Lotti (1979) rank-5 border-rank approximate
     decomposition for <2, 2, 2> - E_{22} verified with exact Fraction.
2. Division-free determinant (VP witness) vs. permanent (VNP target):
   - Berkowitz (1984) division-free Toeplitz matrix-product determinant circuit.
   - Ryser O(2^n n) Gray-code inclusion-exclusion permanent.
3. Syntactically multilinear arithmetic DAG evaluator and Schwartz-Zippel
   randomized Polynomial Identity Testing (PIT).

Zero external dependencies (Python 3.10+ standard library only).
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
import random
from typing import Any, Callable, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple, Union

Scalar = Union[int, float, Fraction]
Matrix = List[List[Any]]


# ---------------------------------------------------------------------------
# 1. Tensor Rank, Strassen Matrix Multiplication & Bini Border Rank
# ---------------------------------------------------------------------------

def strassen_2x2_tensor() -> Tuple[List[List[Fraction]], List[List[Fraction]], List[List[Fraction]]]:
    """
    Return an exact rank-7 bilinear tensor decomposition (U, V, W) for <2, 2, 2>.

    Flattens 2x2 matrices in row-major order [00, 01, 10, 11]. Each returned
    factor matrix has 7 rows (one per bilinear product M_0..M_6) and 4 columns:
        M_r = (sum_a U[r][a] * A_a) * (sum_b V[r][b] * B_b)
        C_c = sum_r W[r][c] * M_r
    """
    raw_u = [
        [1, 0, 0, 1],    # M0 = (A00 + A11)(B00 + B11)
        [0, 0, 1, 1],    # M1 = (A10 + A11)B00
        [1, 0, 0, 0],    # M2 = A00(B01 - B11)
        [0, 0, 0, 1],    # M3 = A11(B10 - B00)
        [1, 1, 0, 0],    # M4 = (A00 + A01)B11
        [-1, 0, 1, 0],   # M5 = (A10 - A00)(B00 + B01)
        [0, 1, 0, -1],   # M6 = (A01 - A11)(B10 + B11)
    ]
    raw_v = [
        [1, 0, 0, 1],
        [1, 0, 0, 0],
        [0, 1, 0, -1],
        [-1, 0, 1, 0],
        [0, 0, 0, 1],
        [1, 1, 0, 0],
        [0, 0, 1, 1],
    ]
    # C00 = M0 + M3 - M4 + M6
    # C01 = M2 + M4
    # C10 = M1 + M3
    # C11 = M0 - M1 + M2 + M5
    raw_w = [
        [1, 0, 0, 1],
        [0, 0, 1, -1],
        [0, 1, 0, 1],
        [1, 0, 1, 0],
        [-1, 1, 0, 0],
        [0, 0, 0, 1],
        [1, 0, 0, 0],
    ]
    u = [[Fraction(x) for x in row] for row in raw_u]
    v = [[Fraction(x) for x in row] for row in raw_v]
    w = [[Fraction(x) for x in row] for row in raw_w]
    return u, v, w


def verify_tensor_decomposition(
    u: Sequence[Sequence[Scalar]],
    v: Sequence[Sequence[Scalar]],
    w: Sequence[Sequence[Scalar]],
    n: int,
    m: int,
    p: int,
) -> bool:
    """
    Verify over exact rational arithmetic whether (u, v, w) realizes <n, m, p>.

    Checks for all (i, j) in [n]x[m], (j', k') in [m]x[p], (i'', k'') in [n]x[p]:
        sum_r u[r][i*m + j] * v[r][j'*p + k'] * w[r][i''*p + k'']
        == 1 if (i == i'' and j == j' and k' == k'') else 0.
    """
    if n <= 0 or m <= 0 or p <= 0:
        raise ValueError(f"Matrix dimensions must be positive, got ({n}, {m}, {p}).")
    rank = len(u)
    if rank == 0 or len(v) != rank or len(w) != rank:
        return False

    dim_a = n * m
    dim_b = m * p
    dim_c = n * p
    if (
        any(len(row) != dim_a for row in u)
        or any(len(row) != dim_b for row in v)
        or any(len(row) != dim_c for row in w)
    ):
        return False

    uf = [[Fraction(x) for x in row] for row in u]
    vf = [[Fraction(x) for x in row] for row in v]
    wf = [[Fraction(x) for x in row] for row in w]

    # Accumulate non-zero tensor contributions per rank-1 term to avoid redundant work.
    tensor: Dict[Tuple[int, int, int], Fraction] = {}
    for r in range(rank):
        nz_a = [(idx, val) for idx, val in enumerate(uf[r]) if val != 0]
        nz_b = [(idx, val) for idx, val in enumerate(vf[r]) if val != 0]
        nz_c = [(idx, val) for idx, val in enumerate(wf[r]) if val != 0]
        for a_idx, ua in nz_a:
            for b_idx, vb in nz_b:
                uavb = ua * vb
                for c_idx, wc in nz_c:
                    key = (a_idx, b_idx, c_idx)
                    tensor[key] = tensor.get(key, Fraction(0)) + uavb * wc

    for a_idx in range(dim_a):
        i, j = divmod(a_idx, m)
        for b_idx in range(dim_b):
            jp, kp = divmod(b_idx, p)
            for c_idx in range(dim_c):
                ipp, kpp = divmod(c_idx, p)
                expected = Fraction(1) if (i == ipp and j == jp and kp == kpp) else Fraction(0)
                if tensor.get((a_idx, b_idx, c_idx), Fraction(0)) != expected:
                    return False
    return True


def eval_tensor_decomposition(
    u: Sequence[Sequence[Scalar]],
    v: Sequence[Sequence[Scalar]],
    w: Sequence[Sequence[Scalar]],
    a: Sequence[Sequence[Scalar]],
    b: Sequence[Sequence[Scalar]],
) -> Matrix:
    """
    Evaluate a bilinear tensor decomposition (u, v, w) on matrices a (n x m) and b (m x p).
    """
    if not a or not a[0] or not b or not b[0]:
        raise ValueError("Input matrices must be non-empty.")
    n, m = len(a), len(a[0])
    m2, p = len(b), len(b[0])
    if any(len(row) != m for row in a) or any(len(row) != p for row in b):
        raise ValueError("Input matrices must be rectangular.")
    if m != m2:
        raise ValueError(f"Inner dimension mismatch: {m} != {m2}.")

    rank = len(u)
    if len(v) != rank or len(w) != rank:
        raise ValueError("Factor rank mismatch across (u, v, w).")
    if (
        any(len(row) != n * m for row in u)
        or any(len(row) != m * p for row in v)
        or any(len(row) != n * p for row in w)
    ):
        raise ValueError("Factor row length mismatch with matrix dimensions.")

    a_flat = [a[i][j] for i in range(n) for j in range(m)]
    b_flat = [b[j][k] for j in range(m) for k in range(p)]

    zero = a_flat[0] * b_flat[0] * 0
    c_flat = [zero for _ in range(n * p)]
    for r in range(rank):
        lhs = sum(u[r][idx] * a_flat[idx] for idx in range(n * m))
        rhs = sum(v[r][idx] * b_flat[idx] for idx in range(m * p))
        prod = lhs * rhs
        for idx in range(n * p):
            coeff = w[r][idx]
            if coeff != 0:
                c_flat[idx] = c_flat[idx] + coeff * prod

    return [[c_flat[i * p + k] for k in range(p)] for i in range(n)]


def _validate_matrix_pair(
    a: Sequence[Sequence[Any]], b: Sequence[Sequence[Any]]
) -> Tuple[int, int, int]:
    if not a or not a[0] or not b or not b[0]:
        raise ValueError("Matrices must be non-empty.")
    n, m = len(a), len(a[0])
    m2, p = len(b), len(b[0])
    if any(len(row) != m for row in a) or any(len(row) != p for row in b):
        raise ValueError("Matrices must be rectangular.")
    if m != m2:
        raise ValueError(f"Incompatible matrix shapes ({n}x{m}) and ({m2}x{p}).")
    return n, m, p


def _naive_matmul(a: Sequence[Sequence[Any]], b: Sequence[Sequence[Any]]) -> Matrix:
    n, m, p = _validate_matrix_pair(a, b)
    zero = a[0][0] * b[0][0] * 0
    out: Matrix = []
    for i in range(n):
        row_out = []
        row_a = a[i]
        for k in range(p):
            acc = zero
            for j in range(m):
                acc = acc + row_a[j] * b[j][k]
            row_out.append(acc)
        out.append(row_out)
    return out


def _add_mat(a: Matrix, b: Matrix) -> Matrix:
    return [[x + y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def _sub_mat(a: Matrix, b: Matrix) -> Matrix:
    return [[x - y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def _strassen_pow2(a: Matrix, b: Matrix, leaf_threshold: int) -> Matrix:
    size = len(a)
    if size <= leaf_threshold:
        return _naive_matmul(a, b)

    half = size // 2
    a11 = [row[:half] for row in a[:half]]
    a12 = [row[half:] for row in a[:half]]
    a21 = [row[:half] for row in a[half:]]
    a22 = [row[half:] for row in a[half:]]

    b11 = [row[:half] for row in b[:half]]
    b12 = [row[half:] for row in b[:half]]
    b21 = [row[:half] for row in b[half:]]
    b22 = [row[half:] for row in b[half:]]

    m1 = _strassen_pow2(_add_mat(a11, a22), _add_mat(b11, b22), leaf_threshold)
    m2 = _strassen_pow2(_add_mat(a21, a22), b11, leaf_threshold)
    m3 = _strassen_pow2(a11, _sub_mat(b12, b22), leaf_threshold)
    m4 = _strassen_pow2(a22, _sub_mat(b21, b11), leaf_threshold)
    m5 = _strassen_pow2(_add_mat(a11, a12), b22, leaf_threshold)
    m6 = _strassen_pow2(_sub_mat(a21, a11), _add_mat(b11, b12), leaf_threshold)
    m7 = _strassen_pow2(_sub_mat(a12, a22), _add_mat(b21, b22), leaf_threshold)

    c11 = _add_mat(_sub_mat(_add_mat(m1, m4), m5), m7)
    c12 = _add_mat(m3, m5)
    c21 = _add_mat(m2, m4)
    c22 = _add_mat(_add_mat(_sub_mat(m1, m2), m3), m6)

    top = [r1 + r2 for r1, r2 in zip(c11, c12)]
    bot = [r1 + r2 for r1, r2 in zip(c21, c22)]
    return top + bot


def strassen_matmul(
    a: Sequence[Sequence[Any]],
    b: Sequence[Sequence[Any]],
    leaf_threshold: int = 2,
) -> Matrix:
    """
    Compute the exact matrix product A @ B via power-of-two padded Strassen recursion.

    Supports arbitrary rectangular dimensions (n x m) * (m x p) and exact
    scalar types (int, Fraction) as well as float. Recurses using Strassen's
    7-multiplication scheme until the padded square dimension <= leaf_threshold.
    """
    if leaf_threshold < 1:
        raise ValueError(f"leaf_threshold must be >= 1, got {leaf_threshold}.")
    n, m, p = _validate_matrix_pair(a, b)
    max_dim = max(n, m, p)
    if max_dim <= leaf_threshold:
        return _naive_matmul(a, b)

    pad_dim = 1 << (max_dim - 1).bit_length()
    zero = a[0][0] * b[0][0] * 0
    a_pad = [list(a[i]) + [zero] * (pad_dim - m) for i in range(n)] + [
        [zero] * pad_dim for _ in range(pad_dim - n)
    ]
    b_pad = [list(b[i]) + [zero] * (pad_dim - p) for i in range(m)] + [
        [zero] * pad_dim for _ in range(pad_dim - m)
    ]
    c_pad = _strassen_pow2(a_pad, b_pad, leaf_threshold)
    return [row[:p] for row in c_pad[:n]]


def bini_border_rank_2x2_tensor(
    eps: Scalar,
) -> Tuple[List[List[Fraction]], List[List[Fraction]], List[List[Fraction]]]:
    """
    Construct the rank-5 approximate tensor decomposition (U, V, W) of Bini et al. (1979)
    over Q(eps) for partial 2x2 matrix multiplication <2, 2, 2> - E_{22}.

    For any nonzero eps, evaluating this rank-5 tensor produces:
        z_00 = (a_00*b_00 + a_01*b_10) + eps * (a_11*b_10 + a_00*b_01)
        z_01 = (a_00*b_01 + a_01*b_11) + eps * (a_10*b_11)
        z_10 = (a_10*b_00 + a_11*b_10) + eps * (a_10*b_11)
        z_11 = 0  (omitted in <2, 2, 2> - E_{22})
    """
    eps_f = Fraction(eps)
    if eps_f == 0:
        raise ValueError("eps must be nonzero.")
    inv_eps = Fraction(1) / eps_f

    # Variables flattened as [00, 01, 10, 11].
    u = [
        [Fraction(0), Fraction(1), Fraction(0), eps_f],         # p1: a01 + eps*a11
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0)],   # p2: a00
        [Fraction(0), Fraction(1), Fraction(0), Fraction(0)],   # p3: a01
        [Fraction(1), Fraction(1), eps_f, Fraction(0)],         # p4: a00 + a01 + eps*a10
        [Fraction(0), Fraction(1), eps_f, Fraction(0)],         # p5: a01 + eps*a10
    ]
    v = [
        [Fraction(0), Fraction(0), Fraction(1), Fraction(0)],   # p1: b10
        [Fraction(1), eps_f, Fraction(0), Fraction(0)],         # p2: b00 + eps*b01
        [Fraction(1), Fraction(0), Fraction(1), eps_f],         # p3: b00 + b10 + eps*b11
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0)],   # p4: b00
        [Fraction(1), Fraction(0), Fraction(0), eps_f],         # p5: b00 + eps*b11
    ]
    w = [
        [Fraction(1), Fraction(0), inv_eps, Fraction(0)],       # p1 -> c00 + (1/eps)*c10
        [Fraction(1), inv_eps, Fraction(0), Fraction(0)],       # p2 -> c00 + (1/eps)*c01
        [Fraction(0), Fraction(0), -inv_eps, Fraction(0)],      # p3 -> -(1/eps)*c10
        [Fraction(0), -inv_eps, Fraction(0), Fraction(0)],      # p4 -> -(1/eps)*c01
        [Fraction(0), inv_eps, inv_eps, Fraction(0)],           # p5 -> (1/eps)*(c01 + c10)
    ]
    return u, v, w


def bini_border_rank_2x2_approx(
    a: Sequence[Sequence[Scalar]],
    b: Sequence[Sequence[Scalar]],
    eps: Scalar,
) -> List[List[Fraction]]:
    """
    Evaluate Bini-Capovani-Lotti-Romani (1979) rank-5 border-rank approximate
    algorithm for <2, 2, 2> - E_{22} partial 2x2 matrix multiplication using
    exact Fraction arithmetic (avoiding floating-point cancellation).

    Returns a 2x2 matrix of exact Fraction entries [[z00, z01], [z10, 0]] where
    z00, z01, z10 match (A @ B) up to exact O(eps) error and z11 is omitted (0).
    """
    if len(a) != 2 or any(len(row) != 2 for row in a):
        raise ValueError("Matrix a must be 2x2.")
    if len(b) != 2 or any(len(row) != 2 for row in b):
        raise ValueError("Matrix b must be 2x2.")

    af = [[Fraction(x) for x in row] for row in a]
    bf = [[Fraction(x) for x in row] for row in b]
    u, v, w = bini_border_rank_2x2_tensor(eps)
    return eval_tensor_decomposition(u, v, w, af, bf)


# ---------------------------------------------------------------------------
# 2. VP Determinant (Berkowitz) vs. VNP Permanent (Ryser)
# ---------------------------------------------------------------------------

def _validate_square_matrix(matrix: Sequence[Sequence[Any]]) -> int:
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        raise ValueError("Matrix must be square (n x n).")
    return n


def berkowitz_charpoly(matrix: Sequence[Sequence[Any]]) -> List[Any]:
    """
    Compute the characteristic polynomial det(lambda * I - A) = sum_j c_j lambda^(n-j)
    via Berkowitz's (1984) division-free Toeplitz matrix-product circuit.

    Returns coefficients [c_0, c_1, ..., c_n] with c_0 = 1 and c_n = (-1)^n det(A).
    Executes zero divisions, working over integers, Fraction, or general rings.
    """
    n = _validate_square_matrix(matrix)
    if n == 0:
        return [1]

    zero = matrix[0][0] * 0
    one = zero + 1
    toeplitz_mats: List[Matrix] = []

    for step in range(n):
        sz = n - step
        a00 = matrix[step][step]
        if sz == 1:
            toeplitz_mats.append([[one], [-a00]])
            continue

        r_vec = [matrix[step][j] for j in range(step + 1, n)]
        c_vec = [matrix[i][step] for i in range(step + 1, n)]
        sub_m = [
            [matrix[i][j] for j in range(step + 1, n)] for i in range(step + 1, n)
        ]

        g = [one, -a00]
        cur_vec = list(c_vec)
        sub_sz = sz - 1
        for k in range(sub_sz):
            dot_val = zero
            for t in range(sub_sz):
                dot_val = dot_val + r_vec[t] * cur_vec[t]
            g.append(-dot_val)
            if k < sub_sz - 1:
                cur_vec = [
                    sum((sub_m[i][t] * cur_vec[t] for t in range(sub_sz)), zero)
                    for i in range(sub_sz)
                ]

        t_mat = [
            [g[i - j] if i >= j else zero for j in range(sz)] for i in range(sz + 1)
        ]
        toeplitz_mats.append(t_mat)

    def _prod_tree(mats: List[Matrix]) -> Matrix:
        if len(mats) == 1:
            return mats[0]
        mid = len(mats) // 2
        return _naive_matmul(_prod_tree(mats[:mid]), _prod_tree(mats[mid:]))

    poly_col = _prod_tree(toeplitz_mats)
    return [row[0] for row in poly_col]


def berkowitz_det(matrix: Sequence[Sequence[Any]]) -> Any:
    """
    Compute det(matrix) via Berkowitz's division-free polynomial-size arithmetic circuit (VP).
    """
    n = _validate_square_matrix(matrix)
    if n == 0:
        return 1
    cp = berkowitz_charpoly(matrix)
    return cp[-1] if n % 2 == 0 else -cp[-1]


def ryser_perm(matrix: Sequence[Sequence[Any]]) -> Any:
    """
    Compute the matrix permanent perm(matrix) in O(2^n n) operations via Ryser's
    inclusion-exclusion formula in binary reflected Gray-code order (VNP target).
    """
    n = _validate_square_matrix(matrix)
    if n == 0:
        return 1

    zero = matrix[0][0] * 0
    one = zero + 1
    row_sums = [zero for _ in range(n)]
    total = zero
    prev_gray = 0
    popcount = 0

    for step in range(1, 1 << n):
        gray = step ^ (step >> 1)
        diff = gray ^ prev_gray
        col = diff.bit_length() - 1
        if (gray >> col) & 1:
            for i in range(n):
                row_sums[i] = row_sums[i] + matrix[i][col]
            popcount += 1
        else:
            for i in range(n):
                row_sums[i] = row_sums[i] - matrix[i][col]
            popcount -= 1
        prev_gray = gray

        prod = one
        for val in row_sums:
            prod = prod * val
        if (n - popcount) % 2 == 0:
            total = total + prod
        else:
            total = total - prod

    return total


# ---------------------------------------------------------------------------
# 3. Multilinear Arithmetic Circuits & Schwartz-Zippel PIT
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class ArithmeticGate:
    """Node in an arithmetic circuit DAG."""

    gate_id: str
    op: str  # "const", "var", "neg", "add", "sub", "mul"
    inputs: Tuple[str, ...] = ()
    value: Any = None


def _normalize_gates(
    gates: Sequence[Union[ArithmeticGate, Tuple[Any, ...], Mapping[str, Any]]],
) -> List[ArithmeticGate]:
    normalized: List[ArithmeticGate] = []
    for item in gates:
        if isinstance(item, ArithmeticGate):
            normalized.append(item)
        elif isinstance(item, Mapping):
            normalized.append(
                ArithmeticGate(
                    gate_id=str(item["gate_id"]),
                    op=str(item["op"]),
                    inputs=tuple(item.get("inputs", ())),
                    value=item.get("value"),
                )
            )
        elif isinstance(item, tuple):
            if len(item) < 3:
                raise ValueError(f"Gate tuple too short: {item}")
            op = str(item[0])
            gate_id = str(item[1])
            if op in ("const", "var"):
                if len(item) != 3:
                    raise ValueError(f"{op} gate expects (op, gate_id, value), got {item}")
                normalized.append(ArithmeticGate(gate_id=gate_id, op=op, value=item[2]))
            else:
                inputs = tuple(str(x) for x in item[2:])
                normalized.append(ArithmeticGate(gate_id=gate_id, op=op, inputs=inputs))
        else:
            raise TypeError(f"Unsupported gate specification: {type(item).__name__}")
    return normalized


def multilinear_circuit_eval(
    gates: Sequence[Union[ArithmeticGate, Tuple[Any, ...], Mapping[str, Any]]],
    env: Mapping[str, Any],
    output_gate: Optional[str] = None,
    modulus: Optional[int] = None,
    enforce_syntactic_multilinearity: bool = True,
) -> Any:
    """
    Topologically validate and evaluate an arithmetic circuit DAG over `env`.

    When `enforce_syntactic_multilinearity=True`, verifies Raz's syntactic
    multilinearity condition: at every multiplication gate, the input sub-circuits
    depend on pairwise disjoint sets of input variables.
    """
    if not gates:
        raise ValueError("Arithmetic circuit must contain at least one gate.")
    if modulus is not None and modulus < 2:
        raise ValueError(f"modulus must be >= 2, got {modulus}.")

    norm_gates = _normalize_gates(gates)
    gate_map: Dict[str, ArithmeticGate] = {}
    for g in norm_gates:
        if g.gate_id in gate_map:
            raise ValueError(f"Duplicate gate id: {g.gate_id!r}")
        gate_map[g.gate_id] = g

    target_id = norm_gates[-1].gate_id if output_gate is None else output_gate
    if target_id not in gate_map:
        raise ValueError(f"Output gate {target_id!r} not found in circuit.")

    # Iterative DFS topological order with 3-color cycle detection.
    state: Dict[str, int] = {}  # 1 = visiting, 2 = done
    order: List[str] = []
    for root_id in gate_map:
        if root_id in state:
            continue
        stack: List[Tuple[str, int]] = [(root_id, 0)]
        state[root_id] = 1
        while stack:
            gid, idx = stack[-1]
            g = gate_map[gid]
            if idx < len(g.inputs):
                child = g.inputs[idx]
                stack[-1] = (gid, idx + 1)
                if child not in gate_map:
                    raise ValueError(f"Gate {gid!r} references missing input {child!r}.")
                c_state = state.get(child, 0)
                if c_state == 1:
                    raise ValueError(f"Cycle detected involving gate {child!r}.")
                if c_state == 0:
                    state[child] = 1
                    stack.append((child, 0))
            else:
                stack.pop()
                state[gid] = 2
                order.append(gid)

    var_supports: Dict[str, frozenset[str]] = {}
    values: Dict[str, Any] = {}

    for gid in order:
        g = gate_map[gid]
        if g.op == "const":
            if g.inputs:
                raise ValueError(f"const gate {gid!r} cannot have inputs.")
            val = g.value
            var_supports[gid] = frozenset()
        elif g.op == "var":
            if g.inputs:
                raise ValueError(f"var gate {gid!r} cannot have inputs.")
            var_name = str(g.value)
            if var_name not in env:
                raise KeyError(f"Variable {var_name!r} missing from evaluation environment.")
            val = env[var_name]
            var_supports[gid] = frozenset({var_name})
        elif g.op == "neg":
            if len(g.inputs) != 1:
                raise ValueError(f"neg gate {gid!r} requires exactly 1 input.")
            src = g.inputs[0]
            val = -values[src]
            var_supports[gid] = var_supports[src]
        elif g.op == "add":
            if not g.inputs:
                raise ValueError(f"add gate {gid!r} requires at least 1 input.")
            val = values[g.inputs[0]]
            sup = var_supports[g.inputs[0]]
            for inp in g.inputs[1:]:
                val = val + values[inp]
                sup = sup | var_supports[inp]
            var_supports[gid] = sup
        elif g.op == "sub":
            if len(g.inputs) != 2:
                raise ValueError(f"sub gate {gid!r} requires exactly 2 inputs.")
            lhs, rhs = g.inputs
            val = values[lhs] - values[rhs]
            var_supports[gid] = var_supports[lhs] | var_supports[rhs]
        elif g.op == "mul":
            if len(g.inputs) < 2:
                raise ValueError(f"mul gate {gid!r} requires at least 2 inputs.")
            val = values[g.inputs[0]]
            sup = var_supports[g.inputs[0]]
            for inp in g.inputs[1:]:
                inp_sup = var_supports[inp]
                if enforce_syntactic_multilinearity and (sup & inp_sup):
                    overlap = sorted(sup & inp_sup)
                    raise ValueError(
                        f"Gate {gid!r} violates syntactic multilinearity on variables {overlap}."
                    )
                val = val * values[inp]
                sup = sup | inp_sup
            var_supports[gid] = sup
        else:
            raise ValueError(f"Unknown arithmetic gate op {g.op!r} at gate {gid!r}.")

        values[gid] = val % modulus if modulus is not None else val

    return values[target_id]


def schwartz_zippel_witness(
    poly_eval: Callable[[Tuple[int, ...]], int],
    degree: int,
    num_vars: int,
    modulus: int,
    trials: int = 20,
    seed: int = 42,
) -> Optional[Tuple[int, ...]]:
    """
    Search for a nonzero witness of `poly_eval(x) != 0 (mod modulus)` via
    independent uniform random samples over {0, ..., modulus - 1}^num_vars.

    Returns the first witnessing assignment tuple if found, or None if all
    `trials` evaluations vanish modulo `modulus`.
    """
    if degree < 0:
        raise ValueError(f"degree must be >= 0, got {degree}.")
    if num_vars < 0:
        raise ValueError(f"num_vars must be >= 0, got {num_vars}.")
    if modulus < 2:
        raise ValueError(f"modulus must be >= 2, got {modulus}.")
    # Enforce prime modulus so Z / (modulus)Z is a field (integral domain) for Schwartz-Zippel.
    if modulus == 2:
        is_prime = True
    elif modulus % 2 == 0:
        is_prime = False
    else:
        is_prime = True
        d_check = 3
        while d_check * d_check <= modulus:
            if modulus % d_check == 0:
                is_prime = False
                break
            d_check += 2
    if not is_prime:
        raise ValueError(f"modulus must be prime so Z/pZ is a field, got composite {modulus}.")
    if degree >= modulus:
        raise ValueError(
            f"modulus ({modulus}) must strictly exceed total degree ({degree}) "
            f"for nontrivial Schwartz-Zippel bound d/|S| < 1."
        )
    if trials < 1:
        raise ValueError(f"trials must be >= 1, got {trials}.")

    rng = random.Random(seed)
    for _ in range(trials):
        point = tuple(rng.randrange(modulus) for _ in range(num_vars))
        if poly_eval(point) % modulus != 0:
            return point
    return None


def schwartz_zippel_pit(
    poly_eval: Callable[[Tuple[int, ...]], int],
    degree: int,
    num_vars: int,
    modulus: int,
    trials: int = 20,
    seed: int = 42,
) -> bool:
    """
    Randomized Polynomial Identity Testing via the Schwartz-Zippel Lemma.

    Evaluates `poly_eval` at `trials` deterministic-seeded random points in
    {0, ..., modulus - 1}^num_vars. Returns True if all evaluations equal
    0 (mod modulus) (likely identically zero, with one-sided error at most
    (degree / modulus)^trials when degree < modulus), or False if a nonzero
    evaluation witness is discovered.
    """
    return (
        schwartz_zippel_witness(
            poly_eval=poly_eval,
            degree=degree,
            num_vars=num_vars,
            modulus=modulus,
            trials=trials,
            seed=seed,
        )
        is None
    )


# ---------------------------------------------------------------------------
# 4. Self-Tests
# ---------------------------------------------------------------------------

def run_self_tests() -> None:
    """Run deterministic self-tests for all Branch 26 algebraic complexity algorithms."""
    # 1. Strassen <2,2,2> rank-7 tensor decomposition
    u, v, w = strassen_2x2_tensor()
    assert len(u) == 7 and len(v) == 7 and len(w) == 7
    assert verify_tensor_decomposition(u, v, w, 2, 2, 2)
    # Perturbing one entry must invalidate the decomposition
    u_bad = [list(row) for row in u]
    u_bad[0][0] += 1
    assert not verify_tensor_decomposition(u_bad, v, w, 2, 2, 2)

    # 2. Strassen padded matmul vs naive exact matmul
    rng = random.Random(26)
    for shapes in [(1, 1, 1), (2, 2, 2), (3, 5, 4), (7, 6, 9), (8, 8, 8)]:
        n, m, p = shapes
        a = [[rng.randint(-10, 10) for _ in range(m)] for _ in range(n)]
        b = [[rng.randint(-10, 10) for _ in range(p)] for _ in range(m)]
        expected = _naive_matmul(a, b)
        assert strassen_matmul(a, b, leaf_threshold=1) == expected
        assert strassen_matmul(a, b, leaf_threshold=2) == expected

    # Exact Fraction Strassen matmul
    a_frac = [[Fraction(1, 3), Fraction(-2, 5)], [Fraction(7, 2), Fraction(4, 9)]]
    b_frac = [[Fraction(3, 7), Fraction(5, 11)], [Fraction(-1, 2), Fraction(8, 3)]]
    assert strassen_matmul(a_frac, b_frac, leaf_threshold=1) == _naive_matmul(a_frac, b_frac)

    # 3. Bini border rank-5 approximation for <2,2,2> - E_{22} with exact Fraction O(eps) check
    a2 = [[Fraction(3), Fraction(-5)], [Fraction(7), Fraction(11)]]
    b2 = [[Fraction(2), Fraction(13)], [Fraction(-4), Fraction(6)]]
    exact2 = _naive_matmul(a2, b2)
    prev_err = None
    for exp in (3, 6, 9):
        eps = Fraction(1, 10**exp)
        approx = bini_border_rank_2x2_approx(a2, b2, eps)
        assert approx[1][1] == Fraction(0)
        err00 = abs(approx[0][0] - exact2[0][0])
        err01 = abs(approx[0][1] - exact2[0][1])
        err10 = abs(approx[1][0] - exact2[1][0])
        assert err00 == eps * abs(a2[1][1] * b2[1][0] + a2[0][0] * b2[0][1])
        assert err01 == eps * abs(a2[1][0] * b2[1][1])
        assert err10 == eps * abs(a2[1][0] * b2[1][1])
        max_err = max(err00, err01, err10)
        if prev_err is not None:
            assert max_err * 1000 == prev_err
        prev_err = max_err

    # 4. Berkowitz division-free determinant vs exact Laplace expansion oracle
    def _laplace_det(mat: Sequence[Sequence[Any]]) -> Any:
        sz = len(mat)
        if sz == 0:
            return 1
        if sz == 1:
            return mat[0][0]
        total = mat[0][0] * 0
        for col in range(sz):
            minor = [
                [mat[r][c] for c in range(sz) if c != col] for r in range(1, sz)
            ]
            sign = 1 if col % 2 == 0 else -1
            total = total + sign * mat[0][col] * _laplace_det(minor)
        return total

    m_zero_pivot = [
        [0, 2, 3, 1],
        [4, 0, -1, 5],
        [2, 1, 0, 3],
        [-3, 2, 4, 0],
    ]
    assert berkowitz_det(m_zero_pivot) == _laplace_det(m_zero_pivot) == 22
    for n_sz in range(0, 6):
        mat = [[rng.randint(-5, 5) for _ in range(n_sz)] for _ in range(n_sz)]
        assert berkowitz_det(mat) == _laplace_det(mat)
    assert berkowitz_det([[Fraction(1, 2), Fraction(1, 3)], [Fraction(1, 5), Fraction(1, 7)]]) == Fraction(
        1, 210
    )
    assert berkowitz_det([]) == 1

    # 5. Ryser permanent vs explicit permutation oracle on n <= 5
    import itertools

    def _oracle_perm(mat: Sequence[Sequence[Any]]) -> Any:
        sz = len(mat)
        if sz == 0:
            return 1
        acc = mat[0][0] * 0
        for perm in itertools.permutations(range(sz)):
            term = (mat[0][0] * 0) + 1
            for i, j in enumerate(perm):
                term = term * mat[i][j]
            acc = acc + term
        return acc

    for n_sz in range(0, 6):
        mat = [[rng.randint(-4, 4) for _ in range(n_sz)] for _ in range(n_sz)]
        assert ryser_perm(mat) == _oracle_perm(mat)
    # 0/1 bipartite matching matrix: perm == number of perfect matchings
    all_ones_4 = [[1] * 4 for _ in range(4)]
    assert ryser_perm(all_ones_4) == 24
    assert berkowitz_det(all_ones_4) == 0

    # 6. Multilinear arithmetic circuit evaluation & Schwartz-Zippel PIT
    # Evaluate 2x2 determinant (x00*x11 - x01*x10) as a multilinear DAG
    det2_gates = [
        ArithmeticGate("x00", "var", value="x00"),
        ArithmeticGate("x01", "var", value="x01"),
        ArithmeticGate("x10", "var", value="x10"),
        ArithmeticGate("x11", "var", value="x11"),
        ArithmeticGate("p1", "mul", inputs=("x00", "x11")),
        ArithmeticGate("p2", "mul", inputs=("x01", "x10")),
        ArithmeticGate("out", "sub", inputs=("p1", "p2")),
    ]
    assert multilinear_circuit_eval(
        det2_gates, {"x00": 5, "x01": 3, "x10": 2, "x11": 7}
    ) == 29

    # Reject non-multilinear gate (x00 * x00)
    non_ml_gates = [
        ("var", "x", "x00"),
        ("mul", "sq", "x", "x"),
    ]
    try:
        multilinear_circuit_eval(non_ml_gates, {"x00": 3}, enforce_syntactic_multilinearity=True)
        raise AssertionError("Expected ValueError for non-multilinear multiplication gate.")
    except ValueError:
        pass

    # Schwartz-Zippel PIT: Vandermonde identity vs non-zero polynomial mod prime
    prime = 1000000007
    zero_poly = lambda pt: (pt[0] + pt[1]) ** 2 - (pt[0] ** 2 + 2 * pt[0] * pt[1] + pt[1] ** 2)
    nonzero_poly = lambda pt: (pt[0] - pt[1]) * (pt[1] - pt[2]) * (pt[2] - pt[0])
    assert schwartz_zippel_pit(zero_poly, degree=2, num_vars=2, modulus=prime, trials=20, seed=42)
    assert not schwartz_zippel_pit(nonzero_poly, degree=3, num_vars=3, modulus=prime, trials=20, seed=42)

    print("ALL BRANCH 26 ALGEBRAIC COMPLEXITY SELF-TESTS PASSED SUCCESSFULLY.")


if __name__ == "__main__":
    run_self_tests()
