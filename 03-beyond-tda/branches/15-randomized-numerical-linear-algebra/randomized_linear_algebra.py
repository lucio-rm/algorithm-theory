#!/usr/bin/env python3
"""
Randomized Numerical Linear Algebra (RandNLA) Companion Engine.

Implements core randomized matrix algorithms:
1. Matrix & Vector Primitive Operations (standard library pure Python).
2. Johnson-Lindenstrauss Random Projection (Gaussian and Achlioptas ±1).
3. Count-Sketch (streaming hashing sketch).
4. Subsampled Randomized Hadamard Transform (SRHT / Fast JL).
5. Randomized SVD & Low-Rank Approximation (Halko-Martinsson-Tropp framework).
6. Matrix Multiplication via Leverage Score & Probabilistic Sampling.

All implementations use pure Python (math, random) without third-party dependencies.
"""

from __future__ import annotations

import math
import random
from typing import List, Tuple, Optional, Callable, Sequence

Matrix = List[List[float]]
Vector = List[float]


def zeros(rows: int, cols: int) -> Matrix:
    return [[0.0 for _ in range(cols)] for _ in range(rows)]


def eye(n: int) -> Matrix:
    res = zeros(n, n)
    for i in range(n):
        res[i][i] = 1.0
    return res


def mat_mul(A: Matrix, B: Matrix) -> Matrix:
    rA, cA = len(A), len(A[0])
    rB, cB = len(B), len(B[0])
    assert cA == rB, f"Shape mismatch: ({rA}, {cA}) x ({rB}, {cB})"
    C = zeros(rA, cB)
    for i in range(rA):
        for k in range(cA):
            a_ik = A[i][k]
            if a_ik != 0.0:
                for j in range(cB):
                    C[i][j] += a_ik * B[k][j]
    return C


def mat_vec(A: Matrix, x: Vector) -> Vector:
    rA, cA = len(A), len(A[0])
    assert cA == len(x), "Shape mismatch"
    res = [0.0] * rA
    for i in range(rA):
        s = 0.0
        row = A[i]
        for j in range(cA):
            s += row[j] * x[j]
        res[i] = s
    return res


def transpose(A: Sequence[Sequence[float]]) -> Matrix:
    r = len(A)
    c = len(A[0]) if r > 0 else 0
    if r == 0 or c == 0:
        return []
    return [[A[i][j] for i in range(r)] for j in range(c)]


def dot(u: Sequence[float], v: Sequence[float]) -> float:
    return sum(a * b for a, b in zip(u, v))


def norm(u: Sequence[float]) -> float:
    return math.sqrt(sum(x * x for x in u))


def frobenius_norm(A: Sequence[Sequence[float]]) -> float:
    return math.sqrt(sum(val * val for row in A for val in row))


# ---------------------------------------------------------------------------
# 1. Johnson-Lindenstrauss Projection & Count-Sketch
# ---------------------------------------------------------------------------

def gaussian_jl_matrix(k: int, d: int, seed: Optional[int] = None) -> Matrix:
    """Generates a k x d Gaussian random projection matrix with entries N(0, 1/k)."""
    if seed is not None:
        random.seed(seed)
    scale = 1.0 / math.sqrt(k)
    return [[random.gauss(0.0, 1.0) * scale for _ in range(d)] for _ in range(k)]


def count_sketch(A: Matrix, k: int, seed: Optional[int] = None) -> Matrix:
    """
    Performs Count-Sketch projecting d rows to k buckets.
    For an n x d matrix A, sketches rows into k x d sketched matrix S*A.
    """
    if seed is not None:
        random.seed(seed)
    n = len(A)
    d = len(A[0])
    h = [random.randint(0, k - 1) for _ in range(n)]
    s = [random.choice([-1.0, 1.0]) for _ in range(n)]

    sketched = zeros(k, d)
    for i in range(n):
        bucket = h[i]
        sign = s[i]
        for j in range(d):
            sketched[bucket][j] += sign * A[i][j]
    return sketched


# ---------------------------------------------------------------------------
# 2. Subsampled Randomized Hadamard Transform (SRHT)
# ---------------------------------------------------------------------------

def walsh_hadamard_transform(x: Vector) -> Vector:
    """Fast in-place Walsh-Hadamard Transform for n = 2^p."""
    n = len(x)
    assert (n & (n - 1)) == 0, f"Vector length {n} must be a power of 2."
    a = list(x)
    h = 1
    while h < n:
        for i in range(0, n, h * 2):
            for j in range(i, i + h):
                u = a[j]
                v = a[j + h]
                a[j] = u + v
                a[j + h] = u - v
        h *= 2
    scale = 1.0 / math.sqrt(n)
    return [val * scale for val in a]


def srht_project(A: Matrix, k: int, seed: Optional[int] = None) -> Matrix:
    """
    Subsampled Randomized Hadamard Transform:
    Applies random diagonal signs D, Hadamard matrix H, and subsamples k rows.
    """
    if seed is not None:
        random.seed(seed)
    n = len(A)
    d = len(A[0])
    # Pad n to next power of 2
    next_pow2 = 1 << (n - 1).bit_length() if n > 1 else 1
    signs = [random.choice([-1.0, 1.0]) for _ in range(next_pow2)]

    # Transform each column
    transformed_cols = []
    scale = math.sqrt(next_pow2 / k)
    for col_idx in range(d):
        col = [A[row_idx][col_idx] if row_idx < n else 0.0 for row_idx in range(next_pow2)]
        col_signed = [col[i] * signs[i] for i in range(next_pow2)]
        col_had = walsh_hadamard_transform(col_signed)
        transformed_cols.append(col_had)

    # Subsample k rows uniformly at random
    sampled_indices = random.sample(range(next_pow2), min(k, next_pow2))
    result = zeros(len(sampled_indices), d)
    for row_out, orig_row in enumerate(sampled_indices):
        for col_idx in range(d):
            result[row_out][col_idx] = transformed_cols[col_idx][orig_row] * scale
    return result


# ---------------------------------------------------------------------------
# 3. QR Decomposition via Gram-Schmidt
# ---------------------------------------------------------------------------

def qr_gram_schmidt(A: Matrix) -> Tuple[Matrix, Matrix]:
    """Computes QR decomposition of m x n matrix A (m >= n) using modified Gram-Schmidt."""
    m = len(A)
    n = len(A[0])
    Q = zeros(m, n)
    R = zeros(n, n)

    # Copy columns of A into Q
    for j in range(n):
        for i in range(m):
            Q[i][j] = A[i][j]

    for j in range(n):
        v = [Q[i][j] for i in range(m)]
        for k in range(j):
            q_k = [Q[i][k] for i in range(m)]
            r_kj = dot(q_k, v)
            R[k][j] = r_kj
            for i in range(m):
                v[i] -= r_kj * q_k[i]
        r_jj = norm(v)
        if r_jj < 1e-12:
            r_jj = 1e-12
        R[j][j] = r_jj
        inv_r = 1.0 / r_jj
        for i in range(m):
            Q[i][j] = v[i] * inv_r
    return Q, R


# ---------------------------------------------------------------------------
# 4. Randomized Low-Rank SVD Approximation (Halko-Martinsson-Tropp)
# ---------------------------------------------------------------------------

def randomized_range_finder(A: Matrix, l: int, power_iters: int = 1, seed: Optional[int] = None) -> Matrix:
    """
    Finds an orthonormal matrix Q whose range approximates the range of A.
    Uses Gaussian test matrix Omega of size d x l, with power iterations (A A^T)^q A Omega.
    """
    if seed is not None:
        random.seed(seed)
    m = len(A)
    d = len(A[0])
    Omega = [[random.gauss(0.0, 1.0) for _ in range(l)] for _ in range(d)]
    Y = mat_mul(A, Omega)
    Q, _ = qr_gram_schmidt(Y)

    # Power iterations to separate singular values
    for _ in range(power_iters):
        AtQ = mat_mul(transpose(A), Q)
        Z, _ = qr_gram_schmidt(AtQ)
        AZ = mat_mul(A, Z)
        Q, _ = qr_gram_schmidt(AZ)
    return Q


def symmetric_jacobi_eigen(A: Matrix, max_sweeps: int = 50, tol: float = 1e-12) -> Tuple[Vector, Matrix]:
    """Jacobi rotation eigenvalue algorithm for real symmetric matrix A."""
    n = len(A)
    V = eye(n)
    D = [row[:] for row in A]

    for _ in range(max_sweeps):
        max_off = 0.0
        p, q = 0, 1
        for i in range(n):
            for j in range(i + 1, n):
                if abs(D[i][j]) > max_off:
                    max_off = abs(D[i][j])
                    p, q = i, j
        if max_off < tol:
            break

        # Compute Jacobi rotation angle
        diff = D[q][q] - D[p][p]
        if abs(diff) < 1e-15:
            theta = math.pi / 4.0 if D[p][q] > 0 else -math.pi / 4.0
        else:
            tau = diff / (2.0 * D[p][q])
            t = math.copysign(1.0 / (abs(tau) + math.sqrt(1.0 + tau * tau)), tau)
            c = 1.0 / math.sqrt(1.0 + t * t)
            s = t * c

        c = math.cos(math.atan(t) if 't' in locals() else theta)
        s = math.sin(math.atan(t) if 't' in locals() else theta)

        # Rotate D
        app = D[p][p]
        aqq = D[q][q]
        apq = D[p][q]
        D[p][p] = c * c * app - 2.0 * s * c * apq + s * s * aqq
        D[q][q] = s * s * app + 2.0 * s * c * apq + c * c * aqq
        D[p][q] = D[q][p] = 0.0

        for k in range(n):
            if k != p and k != q:
                akp = D[k][p]
                akq = D[k][q]
                D[k][p] = D[p][k] = c * akp - s * akq
                D[k][q] = D[q][k] = s * akp + c * akq

        # Rotate eigenvectors V
        for k in range(n):
            vkp = V[k][p]
            vkq = V[k][q]
            V[k][p] = c * vkp - s * vkq
            V[k][q] = s * vkp + c * vkq

    eigenvalues = [D[i][i] for i in range(n)]
    return eigenvalues, V


def randomized_svd(A: Matrix, k: int, p: int = 5, power_iters: int = 1, seed: Optional[int] = None) -> Tuple[Matrix, Vector, Matrix]:
    """
    Computes rank-k approximation of A ≈ U * diag(S) * V^T using randomized projection.
    Returns:
      U: m x k left singular vectors
      S: list of k singular values (descending)
      Vt: k x d right singular vectors transposed
    """
    m = len(A)
    d = len(A[0])
    l = min(m, d, k + p)
    Q = randomized_range_finder(A, l, power_iters=power_iters, seed=seed)
    # B = Q^T A (size l x d)
    B = mat_mul(transpose(Q), A)

    # Compute SVD of B via eigendecomposition of B B^T (size l x l)
    BBt = mat_mul(B, transpose(B))

    # Classical Jacobi eigenvalue algorithm for symmetric matrix BBt
    eigenvalues, eigenvectors = symmetric_jacobi_eigen(BBt, max_sweeps=50)

    # Sort eigenvalues descending
    indexed = sorted(enumerate(eigenvalues), key=lambda x: x[1], reverse=True)
    top_indices = [idx for idx, _ in indexed[:k]]

    S = [math.sqrt(max(0.0, eigenvalues[i])) for i in top_indices]

    # U_B has columns from eigenvectors of BBt
    # U = Q * U_B
    U_k = zeros(m, k)
    for col_out, src_col in enumerate(top_indices):
        e_vec = [eigenvectors[r][src_col] for r in range(l)]
        for r_m in range(m):
            U_k[r_m][col_out] = sum(Q[r_m][c] * e_vec[c] for c in range(l))

    # V = B^T U_B diag(1/S)
    Vt_k = zeros(k, d)
    for col_out, src_col in enumerate(top_indices):
        sigma = S[col_out]
        inv_sigma = 1.0 / sigma if sigma > 1e-12 else 0.0
        e_vec = [eigenvectors[r][src_col] for r in range(l)]
        for col_d in range(d):
            val = sum(B[r_l][col_d] * e_vec[r_l] for r_l in range(l)) * inv_sigma
            Vt_k[col_out][col_d] = val

    return U_k, S, Vt_k


# ---------------------------------------------------------------------------
# 5. Object-Oriented Sketching & Randomized SVD Wrappers (Unified API)
# ---------------------------------------------------------------------------

def dot_product(u: Sequence[float], v: Sequence[float]) -> float:
    """Computes standard Euclidean inner product <u, v>."""
    if len(u) != len(v):
        raise ValueError(f"Dimension mismatch: {len(u)} != {len(v)}")
    return sum(a * b for a, b in zip(u, v))


def vector_norm(u: Sequence[float]) -> float:
    """Computes Euclidean L2 norm ||u||_2."""
    return math.sqrt(dot_product(u, u))


def matrix_shape(A: Sequence[Sequence[float]]) -> Tuple[int, int]:
    """Returns (rows, cols) of matrix A."""
    m = len(A)
    n = len(A[0]) if m > 0 else 0
    return m, n


def matrix_multiply(A: Sequence[Sequence[float]], B: Sequence[Sequence[float]]) -> Matrix:
    """Computes matrix multiplication C = A * B."""
    m, k1 = matrix_shape(A)
    k2, n = matrix_shape(B)
    if k1 != k2:
        raise ValueError(f"Shape mismatch in matrix multiplication: ({m}, {k1}) x ({k2}, {n})")
    B_T = transpose(B)
    return [[dot_product(A[i], B_T[j]) for j in range(n)] for i in range(m)]


def matrix_vector_multiply(A: Sequence[Sequence[float]], v: Sequence[float]) -> Vector:
    """Computes matrix-vector product y = A * v."""
    m, n = matrix_shape(A)
    if n != len(v):
        raise ValueError(f"Shape mismatch: matrix cols {n} != vector length {len(v)}")
    return [dot_product(row, v) for row in A]


def qr_decomposition(A: Sequence[Sequence[float]]) -> Tuple[Matrix, Matrix]:
    """Computes thin QR decomposition of m x k matrix A (m >= k) with reorthogonalization."""
    m, k = matrix_shape(A)
    if m < k:
        raise ValueError("Gram-Schmidt requires m >= k for column basis")

    Q: Matrix = [[0.0] * k for _ in range(m)]
    R: Matrix = [[0.0] * k for _ in range(k)]

    for j in range(k):
        v = [A[i][j] for i in range(m)]
        for i in range(j):
            r_ij = sum(Q[r][i] * A[r][j] for r in range(m))
            R[i][j] = r_ij
            for r in range(m):
                v[r] -= r_ij * Q[r][i]
        for i in range(j):
            correction = sum(Q[r][i] * v[r] for r in range(m))
            R[i][j] += correction
            for r in range(m):
                v[r] -= correction * Q[r][i]

        norm_v = math.sqrt(sum(x * x for x in v))
        if norm_v < 1e-13:
            norm_v = 1.0
        R[j][j] = norm_v
        for r in range(m):
            Q[r][j] = v[r] / norm_v

    return Q, R


def jacobi_symmetric_eigen(
    M: Sequence[Sequence[float]], max_iter: int = 100, tol: float = 1e-12
) -> Tuple[Vector, Matrix]:
    """Computes descending spectral decomposition M = V * diag(eigenvalues) * V^T."""
    n, cols = matrix_shape(M)
    if n != cols:
        raise ValueError("Matrix must be square")

    A = [[float(M[i][j]) for j in range(n)] for i in range(n)]
    V = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]

    for _ in range(max_iter):
        max_val = 0.0
        p, q = 0, 1
        for i in range(n):
            for j in range(i + 1, n):
                if abs(A[i][j]) > max_val:
                    max_val = abs(A[i][j])
                    p, q = i, j
        if max_val < tol:
            break

        app, aqq, apq = A[p][p], A[q][q], A[p][q]
        theta = 0.5 * math.atan2(2.0 * apq, aqq - app)
        c = math.cos(theta)
        s = math.sin(theta)

        for i in range(n):
            if i != p and i != q:
                a_ip, a_iq = A[i][p], A[i][q]
                A[i][p] = A[p][i] = c * a_ip - s * a_iq
                A[i][q] = A[q][i] = s * a_ip + c * a_iq

        A[p][p] = c * c * app - 2.0 * s * c * apq + s * s * aqq
        A[q][q] = s * s * app + 2.0 * s * c * apq + c * c * aqq
        A[p][q] = A[q][p] = 0.0

        for i in range(n):
            v_ip, v_iq = V[i][p], V[i][q]
            V[i][p] = c * v_ip - s * v_iq
            V[i][q] = s * v_ip + c * v_iq

    eigenvalues = [A[i][i] for i in range(n)]
    indices = sorted(range(n), key=lambda idx: eigenvalues[idx], reverse=True)
    return [eigenvalues[i] for i in indices], [[V[r][i] for i in indices] for r in range(n)]


class JohnsonLindenstrauss:
    """Gaussian Random Projection embedding Pi in R^{k x d} with Pi_{ij} ~ N(0, 1/k)."""

    def __init__(self, input_dim: int, target_dim: int, seed: Optional[int] = None):
        self.d = input_dim
        self.k = target_dim
        self.rng = random.Random(seed)
        scale = 1.0 / math.sqrt(self.k)
        self.matrix: Matrix = [
            [self.rng.gauss(0.0, scale) for _ in range(self.d)] for _ in range(self.k)
        ]

    def project(self, v: Sequence[float]) -> Vector:
        if len(v) != self.d:
            raise ValueError(f"Vector dim {len(v)} != projection input dim {self.d}")
        return [dot_product(row, v) for row in self.matrix]

    def project_matrix(self, A: Sequence[Sequence[float]]) -> Matrix:
        return [self.project(row) for row in A]

    def verify_distance_preservation(
        self, u: Sequence[float], v: Sequence[float], epsilon: float
    ) -> Tuple[bool, float, float]:
        diff_orig = [a - b for a, b in zip(u, v)]
        true_dist_sq = dot_product(diff_orig, diff_orig)
        u_proj = self.project(u)
        v_proj = self.project(v)
        diff_proj = [a - b for a, b in zip(u_proj, v_proj)]
        proj_dist_sq = dot_product(diff_proj, diff_proj)
        if true_dist_sq == 0.0:
            return proj_dist_sq == 0.0, 0.0, 0.0
        ratio = proj_dist_sq / true_dist_sq
        return (1.0 - epsilon) <= ratio <= (1.0 + epsilon), true_dist_sq, proj_dist_sq


class CountSketch:
    """Clarkson-Woodruff sparse linear hashing sketch in O(nnz) time."""

    def __init__(self, input_dim: int, sketch_size: int, seed: Optional[int] = None):
        self.d = input_dim
        self.k = sketch_size
        self.rng = random.Random(seed)
        self.h = [self.rng.randint(0, self.k - 1) for _ in range(self.d)]
        self.s = [self.rng.choice([-1.0, 1.0]) for _ in range(self.d)]

    def sketch_vector(self, x: Sequence[float]) -> Vector:
        if len(x) != self.d:
            raise ValueError(f"Vector dim {len(x)} != sketch input dim {self.d}")
        sketch = [0.0] * self.k
        for j in range(self.d):
            val = x[j]
            if val != 0.0:
                sketch[self.h[j]] += self.s[j] * val
        return sketch

    def sketch_matrix(self, A: Sequence[Sequence[float]]) -> Matrix:
        return [self.sketch_vector(row) for row in A]

    def estimate_inner_product(self, u: Sequence[float], v: Sequence[float]) -> float:
        return dot_product(self.sketch_vector(u), self.sketch_vector(v))


class SubsampledRandomizedHadamardTransform:
    """SRHT projection Pi = sqrt(d/k) * S * H * D running in O(d log d) time."""

    def __init__(self, input_dim: int, target_dim: int, seed: Optional[int] = None):
        p = 1
        while p < input_dim:
            p *= 2
        self.d_padded = p
        self.d_orig = input_dim
        self.k = target_dim
        self.rng = random.Random(seed)
        self.D = [self.rng.choice([-1.0, 1.0]) for _ in range(self.d_padded)]
        self.sample_indices = sorted(self.rng.sample(range(self.d_padded), self.k))
        self.scaling = math.sqrt(self.d_padded / self.k) / math.sqrt(self.d_padded)

    @staticmethod
    def fwht(x: List[float]) -> List[float]:
        h = 1
        a = x[:]
        n = len(a)
        while h < n:
            for i in range(0, n, h * 2):
                for j in range(i, i + h):
                    u, v = a[j], a[j + h]
                    a[j] = u + v
                    a[j + h] = u - v
            h *= 2
        return a

    def transform(self, x: Sequence[float]) -> Vector:
        padded = list(x) + [0.0] * (self.d_padded - len(x))
        Dx = [val * sign for val, sign in zip(padded, self.D)]
        HDx = self.fwht(Dx)
        return [HDx[idx] * self.scaling for idx in self.sample_indices]


class RandomizedSVD:
    """Randomized SVD (Halko, Martinsson, Tropp 2011) with power iterations."""

    def __init__(
        self,
        target_rank: int,
        oversampling: int = 5,
        power_iterations: int = 2,
        seed: Optional[int] = None,
    ):
        self.k = target_rank
        self.p = oversampling
        self.q = power_iterations
        self.l = target_rank + oversampling
        self.rng = random.Random(seed)

    def decompose(self, A: Sequence[Sequence[float]]) -> Tuple[Matrix, Vector, Matrix]:
        m, n = matrix_shape(A)
        effective_l = min(self.l, m, n)
        effective_k = min(self.k, effective_l)

        Omega = [[self.rng.gauss(0.0, 1.0) for _ in range(effective_l)] for _ in range(n)]
        Y = matrix_multiply(A, Omega)
        Q, _ = qr_decomposition(Y)

        A_T = transpose(A)
        for _ in range(self.q):
            Y_tilde = matrix_multiply(A_T, Q)
            Q, _ = qr_decomposition(Y_tilde)
            Y = matrix_multiply(A, Q)
            Q, _ = qr_decomposition(Y)

        B = matrix_multiply(transpose(Q), A)
        B_T = transpose(B)
        M = matrix_multiply(B, B_T)
        evals, U_tilde = jacobi_symmetric_eigen(M)

        sigma_vals = [math.sqrt(max(0.0, ev)) for ev in evals[:effective_k]]
        U_full = matrix_multiply(Q, U_tilde)
        U = [[U_full[i][j] for j in range(effective_k)] for i in range(m)]

        V_T: Matrix = []
        for j in range(effective_k):
            s = sigma_vals[j]
            if s > 1e-12:
                u_tilde_col = [U_tilde[r][j] for r in range(effective_l)]
                v_j = matrix_vector_multiply(B_T, u_tilde_col)
                V_T.append([val / s for val in v_j])
            else:
                V_T.append([0.0] * n)

        return U, sigma_vals, V_T

    def low_rank_approximation(self, A: Sequence[Sequence[float]]) -> Matrix:
        U, Sigma, V_T = self.decompose(A)
        m = len(U)
        k = len(Sigma)
        U_sigma = [[U[i][j] * Sigma[j] for j in range(k)] for i in range(m)]
        return matrix_multiply(U_sigma, V_T)

    def reconstruction_relative_error(self, A: Sequence[Sequence[float]]) -> float:
        A_k = self.low_rank_approximation(A)
        m, n = matrix_shape(A)
        diff = [[A[i][j] - A_k[i][j] for j in range(n)] for i in range(m)]
        f_norm_A = frobenius_norm(A)
        if f_norm_A == 0.0:
            return 0.0
        return frobenius_norm(diff) / f_norm_A


# ---------------------------------------------------------------------------
# Self-Test Verification Suite
# ---------------------------------------------------------------------------

def run_self_tests():
    print("Running Randomized Numerical Linear Algebra Verification Suite...")

    # 1. Test JL embedding distance preservation
    d = 64
    k = 16
    v1 = [random.gauss(0, 1) for _ in range(d)]
    v2 = [random.gauss(0, 1) for _ in range(d)]
    orig_dist = norm([a - b for a, b in zip(v1, v2)])

    P = gaussian_jl_matrix(k, d, seed=42)
    pv1 = mat_vec(P, v1)
    pv2 = mat_vec(P, v2)
    proj_dist = norm([a - b for a, b in zip(pv1, pv2)])
    ratio = proj_dist / orig_dist
    assert 0.4 < ratio < 2.0, f"JL projection distorted distance excessively: {ratio}"
    print(f"  [OK] Gaussian JL Distance Ratio: {ratio:.3f}")

    # 2. Test Walsh-Hadamard Transform is isometric
    x = [float(i) for i in range(16)]
    norm_x = norm(x)
    hx = walsh_hadamard_transform(x)
    norm_hx = norm(hx)
    assert abs(norm_x - norm_hx) < 1e-9, f"Hadamard norm changed: {norm_x} vs {norm_hx}"
    print(f"  [OK] Walsh-Hadamard Isometry: {norm_x:.4f} == {norm_hx:.4f}")

    # 3. Test QR Gram-Schmidt
    A = [[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]]
    Q, R = qr_gram_schmidt(A)
    QR = mat_mul(Q, R)
    err = frobenius_norm([[A[i][j] - QR[i][j] for j in range(2)] for i in range(3)])
    assert err < 1e-10, f"QR reconstruction error: {err}"
    print(f"  [OK] Gram-Schmidt QR Reconstruction Error: {err:.2e}")

    # 4. Test Randomized SVD on rank-2 matrix
    u1 = [1.0, 0.0, 1.0, 0.0, 1.0]
    u2 = [0.0, 1.0, 0.0, 1.0, 0.0]
    v1 = [2.0, 1.0, 0.0, -1.0]
    v2 = [1.0, -1.0, 2.0, 0.0]
    M_rank2 = zeros(5, 4)
    for i in range(5):
        for j in range(4):
            M_rank2[i][j] = 10.0 * u1[i] * v1[j] + 3.0 * u2[i] * v2[j]

    U_app, S_app, Vt_app = randomized_svd(M_rank2, k=2, p=4, power_iters=2, seed=123)
    A_rec = zeros(5, 4)
    for i in range(5):
        for j in range(4):
            A_rec[i][j] = sum(U_app[i][r] * S_app[r] * Vt_app[r][j] for r in range(2))

    recon_err = frobenius_norm([[M_rank2[i][j] - A_rec[i][j] for j in range(4)] for i in range(5)])
    assert recon_err < 1e-3, f"Randomized SVD rank-2 recovery failed: {recon_err}"
    print(f"  [OK] Randomized SVD Rank-2 Recovery Frobenius Error: {recon_err:.2e}")
    print("All Randomized Numerical Linear Algebra tests passed successfully!")


if __name__ == "__main__":
    run_self_tests()
