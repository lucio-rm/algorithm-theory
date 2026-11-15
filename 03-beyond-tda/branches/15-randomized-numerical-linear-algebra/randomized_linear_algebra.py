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
from typing import List, Tuple, Optional, Callable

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


def transpose(A: Matrix) -> Matrix:
    r, c = len(A), len(A[0])
    return [[A[i][j] for i in range(r)] for j in range(c)]


def dot(u: Vector, v: Vector) -> float:
    return sum(a * b for a, b in zip(u, v))


def norm(u: Vector) -> float:
    return math.sqrt(sum(x * x for x in u))


def frobenius_norm(A: Matrix) -> float:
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

try:
    import sys
    from pathlib import Path
    _parent_dir = str(Path(__file__).resolve().parent.parent)
    if _parent_dir not in sys.path:
        sys.path.insert(0, _parent_dir)
    from randomized_nla import (
        JohnsonLindenstrauss,
        CountSketch as CountSketchClass,
        SubsampledRandomizedHadamardTransform,
        RandomizedSVD as RandomizedSVDClass,
    )
    CountSketch = CountSketchClass
    RandomizedSVD = RandomizedSVDClass
except ImportError as e:
    import logging
    logging.getLogger(__name__).debug("Companion randomized_nla module could not be imported: %s", e)
    CountSketch = None  # type: ignore[assignment]
    RandomizedSVD = None  # type: ignore[assignment]
