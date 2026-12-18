#!/usr/bin/env python3
"""
Capstone Project 07: Randomized Numerical Linear Algebra (RandNLA) Sketching Engine
===================================================================================

Pure Python 3 standard-library implementation of input-sparsity and fast
structured linear sketching, sketched overdetermined least-squares regression,
and randomized low-rank matrix approximation (Halko-Martinsson-Tropp 2011).

Modules Implemented:
1. Householder QR & Cyclic Jacobi Symmetric Eigensolver (exact reference primitives)
2. CountSketch Sparse Oblivious Subspace Embedding (Clarkson-Woodruff O(nnz(A)))
3. Subsampled Randomized Hadamard Transform (SRHT via O(m log m) FWHT butterfly)
4. Sketched Overdetermined Least Squares (Sketch-and-Solve + Sketch-and-Precondition)
5. Power-Iterated Randomized SVD with Exact Spectral & Frobenius Verification

Zero external dependencies (pure Python 3 stdlib: math, random, time, dataclasses).
"""

from __future__ import annotations

from dataclasses import dataclass
import math
import random
import time
from typing import Dict, List, Literal, Sequence, Tuple

Matrix = List[List[float]]
Vector = List[float]


# ---------------------------------------------------------------------------
# Pure Python Linear Algebra & Exact Reference Primitives
# ---------------------------------------------------------------------------


def zeros(rows: int, cols: int) -> Matrix:
    """Allocates a rows x cols zero matrix."""
    return [[0.0] * cols for _ in range(rows)]


def identity_matrix(n: int) -> Matrix:
    """Allocates an n x n identity matrix."""
    mat = zeros(n, n)
    for i in range(n):
        mat[i][i] = 1.0
    return mat


def matrix_shape(A: Sequence[Sequence[float]]) -> Tuple[int, int]:
    """Returns (rows, cols) for a non-empty rectangular matrix."""
    m = len(A)
    n = len(A[0]) if m > 0 else 0
    return m, n


def dot(u: Sequence[float], v: Sequence[float]) -> float:
    """Computes Euclidean inner product <u, v>."""
    if len(u) != len(v):
        raise ValueError(f"Dimension mismatch in dot: {len(u)} != {len(v)}")
    return sum(a * b for a, b in zip(u, v))


def vec_norm(u: Sequence[float]) -> float:
    """Computes Euclidean L2 vector norm ||u||_2."""
    return math.sqrt(sum(x * x for x in u))


def frobenius_norm(A: Sequence[Sequence[float]]) -> float:
    """Computes matrix Frobenius norm ||A||_F = sqrt(sum_{i,j} A_{ij}^2)."""
    return math.sqrt(sum(val * val for row in A for val in row))


def transpose(A: Sequence[Sequence[float]]) -> Matrix:
    """Returns matrix transpose A^T."""
    m, n = matrix_shape(A)
    if m == 0 or n == 0:
        return []
    return [[float(A[i][j]) for i in range(m)] for j in range(n)]


def matmul(A: Sequence[Sequence[float]], B: Sequence[Sequence[float]]) -> Matrix:
    """Computes dense matrix product C = A @ B."""
    m, k1 = matrix_shape(A)
    k2, n = matrix_shape(B)
    if k1 != k2:
        raise ValueError(f"Shape mismatch in matmul: ({m}, {k1}) x ({k2}, {n})")
    B_T = transpose(B)
    C = zeros(m, n)
    for i in range(m):
        row_a = A[i]
        row_c = C[i]
        for j in range(n):
            col_b = B_T[j]
            s = 0.0
            for idx in range(k1):
                s += row_a[idx] * col_b[idx]
            row_c[j] = s
    return C


def matvec(A: Sequence[Sequence[float]], x: Sequence[float]) -> Vector:
    """Computes matrix-vector product y = A @ x."""
    m, n = matrix_shape(A)
    if len(x) != n:
        raise ValueError(f"Shape mismatch in matvec: ({m}, {n}) x ({len(x)},)")
    return [sum(row[j] * x[j] for j in range(n)) for row in A]


def mat_sub(A: Sequence[Sequence[float]], B: Sequence[Sequence[float]]) -> Matrix:
    """Computes elementwise difference A - B."""
    m, n = matrix_shape(A)
    m2, n2 = matrix_shape(B)
    if (m, n) != (m2, n2):
        raise ValueError(f"Shape mismatch in mat_sub: {(m, n)} vs {(m2, n2)}")
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(m)]


def householder_qr(A: Sequence[Sequence[float]]) -> Tuple[Matrix, Matrix]:
    """
    Computes thin QR decomposition A = Q @ R for m x d matrix (m >= d)
    using numerically stable Householder reflections.

    Returns:
        Q: m x d matrix with orthonormal columns (||Q^T Q - I_d||_F < 1e-12)
        R: d x d upper-triangular matrix
    """
    m, d = matrix_shape(A)
    if m < d:
        raise ValueError(f"Thin QR requires rows >= cols, got ({m}, {d})")

    R_work = [[float(A[i][j]) for j in range(d)] for i in range(m)]
    vs: List[Tuple[int, Vector, float]] = []

    for k in range(d):
        norm_x = math.sqrt(sum(R_work[i][k] * R_work[i][k] for i in range(k, m)))
        if norm_x == 0.0:
            vs.append((k, [], 0.0))
            continue

        x0 = R_work[k][k]
        sign = 1.0 if x0 >= 0.0 else -1.0
        v = [R_work[i][k] for i in range(k, m)]
        v[0] += sign * norm_x
        v_sq = sum(val * val for val in v)
        if v_sq == 0.0:
            vs.append((k, [], 0.0))
            continue
        beta = 2.0 / v_sq
        vs.append((k, v, beta))

        # Apply I - beta v v^T from the left to trailing columns k..d-1
        for j in range(k, d):
            proj = beta * sum(v[i - k] * R_work[i][j] for i in range(k, m))
            for i in range(k, m):
                R_work[i][j] -= proj * v[i - k]
        # Zero exact subdiagonals
        for i in range(k + 1, m):
            R_work[i][k] = 0.0

    # Accumulate thin Q in reverse order: Q = H_0 H_1 ... H_{d-1} I_{m, d}
    Q = [[1.0 if i == j else 0.0 for j in range(d)] for i in range(m)]
    for k, v, beta in reversed(vs):
        if beta == 0.0:
            continue
        for j in range(k, d):
            proj = beta * sum(v[i - k] * Q[i][j] for i in range(k, m))
            for i in range(k, m):
                Q[i][j] -= proj * v[i - k]

    R = [[R_work[i][j] if j >= i else 0.0 for j in range(d)] for i in range(d)]
    return Q, R


def solve_upper_triangular(R: Sequence[Sequence[float]], rhs: Sequence[float]) -> Vector:
    """Solves R x = rhs by backward substitution for upper-triangular R."""
    d = len(R)
    if len(rhs) != d:
        raise ValueError("Dimension mismatch in upper-triangular solve")
    x = [0.0] * d
    for i in range(d - 1, -1, -1):
        s = float(rhs[i])
        for j in range(i + 1, d):
            s -= R[i][j] * x[j]
        diag = R[i][i]
        if abs(diag) < 1e-14:
            raise ValueError(f"Near-singular upper-triangular factor at index {i}: {diag}")
        x[i] = s / diag
    return x


def solve_upper_triangular_transpose(R: Sequence[Sequence[float]], rhs: Sequence[float]) -> Vector:
    """Solves R^T x = rhs by forward substitution."""
    d = len(R)
    if len(rhs) != d:
        raise ValueError("Dimension mismatch in R^T solve")
    x = [0.0] * d
    for i in range(d):
        s = float(rhs[i])
        for j in range(i):
            s -= R[j][i] * x[j]
        diag = R[i][i]
        if abs(diag) < 1e-14:
            raise ValueError(f"Near-singular R^T factor at index {i}: {diag}")
        x[i] = s / diag
    return x


def jacobi_symmetric_eigen(
    M: Sequence[Sequence[float]],
    tol: float = 1e-13,
    max_sweeps: int = 80,
) -> Tuple[Vector, Matrix]:
    """
    Cyclic Jacobi symmetric eigensolver: M = V @ diag(evals) @ V^T.

    Returns eigenvalues sorted in descending order and corresponding orthonormal
    eigenvectors as columns of V.
    """
    n, cols = matrix_shape(M)
    if n != cols:
        raise ValueError(f"Jacobi eigensolver requires square matrix, got {(n, cols)}")
    if n == 0:
        return [], []
    if n == 1:
        return [float(M[0][0])], [[1.0]]

    A = [[0.5 * (float(M[i][j]) + float(M[j][i])) for j in range(n)] for i in range(n)]
    V = identity_matrix(n)

    for _ in range(max_sweeps):
        off_sq = 0.0
        for i in range(n):
            for j in range(i + 1, n):
                off_sq += A[i][j] * A[i][j]
        if math.sqrt(2.0 * off_sq) <= tol:
            break

        for p in range(n - 1):
            for q in range(p + 1, n):
                apq = A[p][q]
                if abs(apq) <= tol / max(1, n):
                    continue
                app = A[p][p]
                aqq = A[q][q]
                tau = (aqq - app) / (2.0 * apq)
                if tau >= 0.0:
                    t = 1.0 / (tau + math.sqrt(1.0 + tau * tau))
                else:
                    t = -1.0 / (-tau + math.sqrt(1.0 + tau * tau))
                c = 1.0 / math.sqrt(1.0 + t * t)
                s = t * c

                A[p][p] = app - t * apq
                A[q][q] = aqq + t * apq
                A[p][q] = 0.0
                A[q][p] = 0.0

                for r in range(n):
                    if r != p and r != q:
                        arp = A[r][p]
                        arq = A[r][q]
                        A[r][p] = A[p][r] = c * arp - s * arq
                        A[r][q] = A[q][r] = s * arp + c * arq

                for r in range(n):
                    vrp = V[r][p]
                    vrq = V[r][q]
                    V[r][p] = c * vrp - s * vrq
                    V[r][q] = s * vrp + c * vrq

    raw_evals = [A[i][i] for i in range(n)]
    order = sorted(range(n), key=lambda idx: raw_evals[idx], reverse=True)
    evals = [raw_evals[idx] for idx in order]
    V_sorted = [[V[row][idx] for idx in order] for row in range(n)]
    return evals, V_sorted


def exact_singular_values(A: Sequence[Sequence[float]]) -> Vector:
    """
    Computes exact singular values (descending) of A in R^{m x n} via
    symmetric Jacobi eigendecomposition of the smaller Gram matrix.
    """
    m, n = matrix_shape(A)
    if m == 0 or n == 0:
        return []
    A_T = transpose(A)
    gram = matmul(A_T, A) if m >= n else matmul(A, A_T)
    evals, _ = jacobi_symmetric_eigen(gram)
    return [math.sqrt(max(0.0, ev)) for ev in evals]


def spectral_norm(A: Sequence[Sequence[float]]) -> float:
    """Computes exact spectral norm ||A||_2 = sigma_1(A)."""
    svs = exact_singular_values(A)
    return svs[0] if svs else 0.0


def eckart_young_errors(A: Sequence[Sequence[float]], k: int) -> Tuple[float, float]:
    """
    Returns the exact optimal rank-k Eckart-Young-Mirsky errors:
        (optimal_spectral_error = sigma_{k+1},
         optimal_frobenius_error = sqrt(sum_{j > k} sigma_j^2))
    """
    svs = exact_singular_values(A)
    if k >= len(svs):
        return 0.0, 0.0
    spec_err = svs[k]
    frob_err = math.sqrt(sum(s * s for s in svs[k:]))
    return spec_err, frob_err


# ---------------------------------------------------------------------------
# 1. CountSketch Sparse Oblivious Subspace Embedding
# ---------------------------------------------------------------------------


class CountSketchEmbedder:
    """
    Clarkson-Woodruff CountSketch linear embedding S in R^{s x m}.

    Each column i in {0, ..., m-1} contains exactly one non-zero entry equal to
    sign[i] in {-1, +1} at row bucket[i] in {0, ..., s-1}.
    Matrix application S @ A runs in true input-sparsity time O(nnz(A)).
    """

    def __init__(self, num_rows: int, sketch_dim: int, seed: int = 42) -> None:
        if num_rows <= 0 or sketch_dim <= 0:
            raise ValueError("num_rows and sketch_dim must be positive")
        self.m = num_rows
        self.s = sketch_dim
        self.seed = seed
        rng = random.Random(seed)
        self.buckets: List[int] = [rng.randrange(self.s) for _ in range(self.m)]
        self.signs: List[float] = [1.0 if rng.random() < 0.5 else -1.0 for _ in range(self.m)]

    def sketch_vector(self, v: Sequence[float]) -> Vector:
        """Computes S @ v in O(nnz(v)) time."""
        if len(v) != self.m:
            raise ValueError(f"Expected vector length {self.m}, got {len(v)}")
        out = [0.0] * self.s
        for i, val in enumerate(v):
            if val != 0.0:
                out[self.buckets[i]] += self.signs[i] * val
        return out

    def sketch_matrix(self, A: Sequence[Sequence[float]]) -> Matrix:
        """Computes S @ A in R^{s x d} in O(nnz(A)) time without materializing S."""
        m, d = matrix_shape(A)
        if m != self.m:
            raise ValueError(f"Expected {self.m} rows in A, got {m}")
        out = zeros(self.s, d)
        for i in range(m):
            row = A[i]
            target = out[self.buckets[i]]
            sgn = self.signs[i]
            for j in range(d):
                val = row[j]
                if val != 0.0:
                    target[j] += sgn * val
        return out

    def sketch_sparse_coo(
        self,
        num_cols: int,
        entries: Sequence[Tuple[int, int, float]],
    ) -> Matrix:
        """
        Sketches a sparse matrix specified as (row, col, value) COO triplets
        in strict O(|entries|) time and O(s * num_cols) space.
        """
        out = zeros(self.s, num_cols)
        for r, c, val in entries:
            if not (0 <= r < self.m and 0 <= c < num_cols):
                raise IndexError(f"COO index out of bounds: ({r}, {c})")
            if val != 0.0:
                out[self.buckets[r]][c] += self.signs[r] * val
        return out

    def estimate_inner_product(self, u: Sequence[float], v: Sequence[float]) -> float:
        """Unbiased estimator <S u, S v> for <u, v>."""
        return dot(self.sketch_vector(u), self.sketch_vector(v))


# ---------------------------------------------------------------------------
# 2. Subsampled Randomized Hadamard Transform (SRHT)
# ---------------------------------------------------------------------------


class SRHTEmbedder:
    """
    Subsampled Randomized Hadamard Transform Pi = sqrt(M / s) * P * H_M * D.

    Here M = 2^ceil(log2(m)), D = diag(sigma_i) with i.i.d. Rademacher signs,
    H_M is the normalized orthogonal Walsh-Hadamard transform, and P samples s
    coordinates uniformly without replacement. Application takes O(d * M log M).
    """

    def __init__(self, num_rows: int, sketch_dim: int, seed: int = 42) -> None:
        if num_rows <= 0 or sketch_dim <= 0:
            raise ValueError("num_rows and sketch_dim must be positive")
        p = 1
        while p < num_rows:
            p *= 2
        if sketch_dim > p:
            raise ValueError(f"sketch_dim={sketch_dim} exceeds padded power-of-2 dim M={p}")

        self.m = num_rows
        self.padded_m = p
        self.s = sketch_dim
        self.seed = seed

        rng = random.Random(seed)
        self.signs: List[float] = [1.0 if rng.random() < 0.5 else -1.0 for _ in range(p)]
        self.sample_indices: List[int] = sorted(rng.sample(range(p), sketch_dim))
        # Since unnormalized FWHT scales L2 norm by sqrt(M), sqrt(M/s) * (1/sqrt(M)) = 1/sqrt(s)
        self.scale: float = 1.0 / math.sqrt(float(sketch_dim))

    @staticmethod
    def fwht_inplace(buf: List[float]) -> List[float]:
        """
        Iterative in-place unnormalized Fast Walsh-Hadamard Transform on length M = 2^k.
        Satisfies Parseval's identity: ||fwht_inplace(x)||_2^2 = M * ||x||_2^2.
        """
        n = len(buf)
        if n == 0 or (n & (n - 1)) != 0:
            raise ValueError(f"FWHT length must be a power of 2, got {n}")
        h = 1
        while h < n:
            step = h * 2
            for i in range(0, n, step):
                for j in range(i, i + h):
                    u = buf[j]
                    v = buf[j + h]
                    buf[j] = u + v
                    buf[j + h] = u - v
            h = step
        return buf

    def sketch_vector(self, v: Sequence[float]) -> Vector:
        """Applies SRHT to vector v in R^m in O(M log M) time."""
        if len(v) != self.m:
            raise ValueError(f"Expected vector length {self.m}, got {len(v)}")
        buf = [0.0] * self.padded_m
        for i in range(self.m):
            buf[i] = v[i] * self.signs[i]
        self.fwht_inplace(buf)
        return [buf[idx] * self.scale for idx in self.sample_indices]

    def sketch_matrix(self, A: Sequence[Sequence[float]]) -> Matrix:
        """Applies SRHT column-wise to m x d matrix A in O(d * M log M) time."""
        m, d = matrix_shape(A)
        if m != self.m:
            raise ValueError(f"Expected {self.m} rows in A, got {m}")
        out = zeros(self.s, d)
        for j in range(d):
            col = [A[i][j] for i in range(m)]
            sketched_col = self.sketch_vector(col)
            for row_idx in range(self.s):
                out[row_idx][j] = sketched_col[row_idx]
        return out


# ---------------------------------------------------------------------------
# 3. Sketched Overdetermined Least Squares (m >> d)
# ---------------------------------------------------------------------------


@dataclass
class OLSResult:
    """Container for Overdetermined Least-Squares solver output and diagnostics."""

    method: str
    coefficients: Vector
    residual_norm: float
    elapsed_seconds: float
    sketch_dim: int
    iterations: int = 0


def solve_exact_ols_qr(A: Sequence[Sequence[float]], b: Sequence[float]) -> OLSResult:
    """
    Exact reference overdetermined least squares min_x ||A x - b||_2 via thin
    Householder QR in O(m d^2) time.
    """
    t0 = time.perf_counter()
    m, d = matrix_shape(A)
    if m == 0 or d == 0:
        raise ValueError("Input matrix A cannot be empty")
    if len(b) != m:
        raise ValueError(f"RHS length {len(b)} != row count {m}")
    Q, R = householder_qr(A)
    Q_T = transpose(Q)
    qtb = matvec(Q_T, b)
    x_opt = solve_upper_triangular(R, qtb)
    res_vec = [val - bi for val, bi in zip(matvec(A, x_opt), b)]
    elapsed = time.perf_counter() - t0
    return OLSResult(
        method="exact_qr",
        coefficients=x_opt,
        residual_norm=vec_norm(res_vec),
        elapsed_seconds=elapsed,
        sketch_dim=m,
    )


def solve_sketched_ols(
    A: Sequence[Sequence[float]],
    b: Sequence[float],
    sketch_dim: int,
    method: Literal["countsketch", "srht"] = "countsketch",
    seed: int = 42,
) -> OLSResult:
    """
    Sketch-and-Solve Overdetermined Least Squares:
        x_hat = argmin_x || (S A) x - (S b) ||_2
    Computes sketched system in O(nnz(A)) (CountSketch) or O(d m log m) (SRHT)
    and solves reduced s x d QR in O(s d^2) time, guaranteeing
    ||A x_hat - b||_2 <= (1 + eps) ||A x* - b||_2 with high probability.
    """
    t0 = time.perf_counter()
    m, d = matrix_shape(A)
    if m == 0 or d == 0:
        raise ValueError("Input matrix A cannot be empty")
    if len(b) != m:
        raise ValueError(f"RHS length {len(b)} != row count {m}")
    if sketch_dim < d:
        raise ValueError(f"sketch_dim ({sketch_dim}) must be >= d ({d})")

    aug = [list(A[i]) + [float(b[i])] for i in range(m)]
    if method == "countsketch":
        embedder = CountSketchEmbedder(m, sketch_dim, seed=seed)
        sketched_aug = embedder.sketch_matrix(aug)
    elif method == "srht":
        embedder_srht = SRHTEmbedder(m, sketch_dim, seed=seed)
        sketched_aug = embedder_srht.sketch_matrix(aug)
    else:
        raise ValueError(f"Unknown sketch method: {method}")

    SA = [row[:d] for row in sketched_aug]
    Sb = [row[d] for row in sketched_aug]

    Qs, Rs = householder_qr(SA)
    qstb = matvec(transpose(Qs), Sb)
    x_hat = solve_upper_triangular(Rs, qstb)

    res_vec = [val - bi for val, bi in zip(matvec(A, x_hat), b)]
    elapsed = time.perf_counter() - t0
    return OLSResult(
        method=f"sketch_and_solve_{method}",
        coefficients=x_hat,
        residual_norm=vec_norm(res_vec),
        elapsed_seconds=elapsed,
        sketch_dim=sketch_dim,
    )


def solve_sketch_and_precondition_ols(
    A: Sequence[Sequence[float]],
    b: Sequence[float],
    sketch_dim: int,
    method: Literal["countsketch", "srht"] = "srht",
    tol: float = 1e-10,
    max_iter: int = 60,
    seed: int = 42,
) -> OLSResult:
    """
    Blendenpik/LSRN-style Sketch-and-Precondition Least Squares:
    1. Sketch S A in R^{s x d} and compute QR factorization S A = Q_s R_s.
    2. Use R_s^{-1} as a right preconditioner so kappa(A R_s^{-1}) <= (1+eps)/(1-eps) = O(1).
    3. Run Preconditioned Conjugate Gradient on normal equations (A R_s^{-1})^T (A R_s^{-1}) z = R_s^{-T} A^T b.
    Achieves near-machine-precision convergence in O(log(1/tol)) iterations.
    """
    t0 = time.perf_counter()
    m, d = matrix_shape(A)
    if m == 0 or d == 0:
        raise ValueError("Input matrix A cannot be empty")
    if len(b) != m:
        raise ValueError(f"RHS length {len(b)} != row count {m}")
    if sketch_dim < d:
        raise ValueError(f"sketch_dim ({sketch_dim}) must be >= d ({d})")

    if method == "countsketch":
        SA = CountSketchEmbedder(m, sketch_dim, seed=seed).sketch_matrix(A)
    elif method == "srht":
        SA = SRHTEmbedder(m, sketch_dim, seed=seed).sketch_matrix(A)
    else:
        raise ValueError(f"Unknown sketch method: {method}")

    _, Rs = householder_qr(SA)
    A_T = transpose(A)

    # Initial warm start from sketched RHS
    if method == "countsketch":
        Sb = CountSketchEmbedder(m, sketch_dim, seed=seed).sketch_vector(b)
    else:
        Sb = SRHTEmbedder(m, sketch_dim, seed=seed).sketch_vector(b)
    Qs, _ = householder_qr(SA)
    z = matvec(transpose(Qs), Sb)
    x = solve_upper_triangular(Rs, z)

    # Compute residual in preconditioned gradient space: g = R_s^{-T} A^T (b - A x)
    r_data = [bi - ai for bi, ai in zip(b, matvec(A, x))]
    r = solve_upper_triangular_transpose(Rs, matvec(A_T, r_data))
    p = r[:]
    rr = dot(r, r)
    rhs_norm = max(1.0, vec_norm(solve_upper_triangular_transpose(Rs, matvec(A_T, b))))

    iters = 0
    while iters < max_iter and math.sqrt(rr) > tol * rhs_norm:
        iters += 1
        y = solve_upper_triangular(Rs, p)
        Ay = matvec(A, y)
        # q = (R_s^{-T} A^T A R_s^{-1}) p
        q = solve_upper_triangular_transpose(Rs, matvec(A_T, Ay))
        pq = dot(p, q)
        if pq <= 1e-20:
            break
        alpha = rr / pq
        z = [zi + alpha * pi for zi, pi in zip(z, p)]
        r = [ri - alpha * qi for ri, qi in zip(r, q)]
        rr_new = dot(r, r)
        beta = rr_new / rr
        p = [ri + beta * pi for ri, pi in zip(r, p)]
        rr = rr_new

    x_final = solve_upper_triangular(Rs, z)
    res_vec = [val - bi for val, bi in zip(matvec(A, x_final), b)]
    elapsed = time.perf_counter() - t0
    return OLSResult(
        method=f"sketch_and_precondition_{method}",
        coefficients=x_final,
        residual_norm=vec_norm(res_vec),
        elapsed_seconds=elapsed,
        sketch_dim=sketch_dim,
        iterations=iters,
    )


# ---------------------------------------------------------------------------
# 4. Randomized SVD (Halko-Martinsson-Tropp 2011)
# ---------------------------------------------------------------------------


@dataclass
class RandomizedSVDResult:
    """Rank-k randomized SVD decomposition A approx U @ diag(Sigma) @ V^T."""

    U: Matrix
    Sigma: Vector
    V_T: Matrix
    elapsed_seconds: float

    def reconstruct(self) -> Matrix:
        """Reconstructs rank-k approximation A_hat = U @ diag(Sigma) @ V_T."""
        m = len(self.U)
        k = len(self.Sigma)
        U_sig = [[self.U[i][j] * self.Sigma[j] for j in range(k)] for i in range(m)]
        return matmul(U_sig, self.V_T)

    def frobenius_error(self, A: Sequence[Sequence[float]]) -> float:
        """Computes ||A - U diag(Sigma) V^T||_F."""
        return frobenius_norm(mat_sub(A, self.reconstruct()))

    def spectral_error(self, A: Sequence[Sequence[float]]) -> float:
        """Computes exact spectral error ||A - U diag(Sigma) V^T||_2."""
        return spectral_norm(mat_sub(A, self.reconstruct()))


def randomized_svd(
    A: Sequence[Sequence[float]],
    target_rank: int,
    oversampling: int = 8,
    power_iterations: int = 2,
    seed: int = 42,
) -> RandomizedSVDResult:
    """
    Two-stage Halko-Martinsson-Tropp Randomized SVD with orthonormalized
    subspace power iterations:
        Stage 1: Build orthonormal range basis Q spanning dominant subspace of A.
        Stage 2: Project B = Q^T A in R^{l x n} and compute exact dense SVD of B.

    Args:
        A: m x n input matrix.
        target_rank: target truncation rank k >= 1.
        oversampling: Gaussian probe oversampling p >= 0 (l = min(k + p, m, n)).
        power_iterations: subspace power iteration count q >= 0.
        seed: deterministic PRNG seed.
    """
    t0 = time.perf_counter()
    m, n = matrix_shape(A)
    if m == 0 or n == 0:
        raise ValueError("Input matrix A cannot be empty")
    if target_rank <= 0:
        raise ValueError("target_rank must be positive")
    if oversampling < 0 or power_iterations < 0:
        raise ValueError("oversampling and power_iterations must be non-negative")

    k = min(target_rank, m, n)
    ell = min(k + oversampling, m, n)
    rng = random.Random(seed)

    # Stage 1: Gaussian Range Finder + Subspace Iteration (Algorithm 4.4, HMT 2011)
    Omega = [[rng.gauss(0.0, 1.0) for _ in range(ell)] for _ in range(n)]
    Y = matmul(A, Omega)
    Q, _ = householder_qr(Y)

    A_T = transpose(A)
    for _ in range(power_iterations):
        Z = matmul(A_T, Q)
        Qz, _ = householder_qr(Z)
        Y = matmul(A, Qz)
        Q, _ = householder_qr(Y)

    # Stage 2: Exact small SVD on B = Q^T A in R^{ell x n}
    Q_T = transpose(Q)
    B = matmul(Q_T, A)
    B_T = transpose(B)
    M = matmul(B, B_T)
    evals, U_tilde = jacobi_symmetric_eigen(M)

    sigma_vals = [math.sqrt(max(0.0, ev)) for ev in evals[:k]]
    U_full = matmul(Q, U_tilde)
    U = [[U_full[i][j] for j in range(k)] for i in range(m)]

    V_T: Matrix = []
    for j in range(k):
        s = sigma_vals[j]
        if s > 1e-12:
            u_col = [U_tilde[r][j] for r in range(ell)]
            v_col = matvec(B_T, u_col)
            V_T.append([val / s for val in v_col])
        else:
            # Orthonormalize zero-singular direction against prior V_T rows (2-pass MGS)
            added = False
            for cand_idx in range(n):
                vec = [1.0 if r == cand_idx else 0.0 for r in range(n)]
                for _ in range(2):
                    for prev in V_T:
                        proj = dot(vec, prev)
                        vec = [vi - proj * pi for vi, pi in zip(vec, prev)]
                nrm = vec_norm(vec)
                if nrm > 1e-12:
                    V_T.append([vi / nrm for vi in vec])
                    added = True
                    break
            if not added:
                V_T.append([0.0] * n)

    elapsed = time.perf_counter() - t0
    return RandomizedSVDResult(U=U, Sigma=sigma_vals, V_T=V_T, elapsed_seconds=elapsed)


# ---------------------------------------------------------------------------
# Reproducible Benchmark & Self-Check Harness
# ---------------------------------------------------------------------------


def _generate_overdetermined_ols_instance(
    m: int,
    d: int,
    noise_std: float = 0.05,
    seed: int = 123,
) -> Tuple[Matrix, Vector, Vector]:
    """Generates a coherent+dense overdetermined system A x_true + noise = b."""
    rng = random.Random(seed)
    x_true = [rng.uniform(-2.0, 2.0) for _ in range(d)]
    A = [[rng.gauss(0.0, 1.0) for _ in range(d)] for _ in range(m)]
    # Inject modest non-uniform row scaling to test leverage robustness
    for i in range(0, m, max(1, m // 10)):
        scale = 4.0
        A[i] = [val * scale for val in A[i]]
    b = [dot(row, x_true) + rng.gauss(0.0, noise_std) for row in A]
    return A, b, x_true


def _generate_spiked_matrix(
    m: int,
    n: int,
    rank: int,
    tail_decay: float = 0.05,
    seed: int = 777,
) -> Matrix:
    """Generates m x n matrix with planted rank-k spectrum plus decaying noise."""
    rng = random.Random(seed)
    U_raw = [[rng.gauss(0.0, 1.0) for _ in range(rank)] for _ in range(m)]
    V_raw = [[rng.gauss(0.0, 1.0) for _ in range(rank)] for _ in range(n)]
    U_q, _ = householder_qr(U_raw)
    V_q, _ = householder_qr(V_raw)
    sigmas = [25.0 / (r + 1.0) for r in range(rank)]
    A = [[0.0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            s = sum(U_q[i][r] * sigmas[r] * V_q[j][r] for r in range(rank))
            s += tail_decay * rng.gauss(0.0, 1.0) / math.sqrt(float(max(m, n)))
            A[i][j] = s
    return A


def run_benchmarks() -> None:
    """Executes reproducible OLS and Randomized SVD accuracy & timing benchmarks."""
    print("=" * 78)
    print("Project 07: RandNLA Sketching Engine — Empirical Benchmark Report")
    print("=" * 78)

    # 1. Overdetermined Least Squares Benchmark
    m, d, s = 1200, 10, 160
    A, b, _ = _generate_overdetermined_ols_instance(m, d, noise_std=0.1, seed=42)
    exact = solve_exact_ols_qr(A, b)
    cs_res = solve_sketched_ols(A, b, sketch_dim=s, method="countsketch", seed=42)
    srht_res = solve_sketched_ols(A, b, sketch_dim=s, method="srht", seed=42)
    pcg_res = solve_sketch_and_precondition_ols(A, b, sketch_dim=s, method="srht", seed=42)

    print(f"\n[1] Overdetermined Least Squares (m={m}, d={d}, sketch s={s})")
    print(f"{'Solver':34s} | {'||Ax-b||_2':>11s} | {'RelRatio':>9s} | {'Time (ms)':>10s}")
    print("-" * 74)
    for res in (exact, cs_res, srht_res, pcg_res):
        ratio = res.residual_norm / exact.residual_norm
        print(
            f"{res.method:34s} | {res.residual_norm:11.6f} | {ratio:9.6f} | "
            f"{res.elapsed_seconds * 1000.0:10.2f}"
        )

    # 2. Randomized SVD vs Eckart-Young Optimal Low-Rank Approximation
    mat = _generate_spiked_matrix(m=64, n=48, rank=4, tail_decay=0.4, seed=99)
    opt_spec, opt_frob = eckart_young_errors(mat, k=4)
    print(f"\n[2] Randomized SVD Accuracy vs Eckart-Young Optimum (64 x 48, rank k=4)")
    print(f"    Exact Eckart-Young optimal: spectral = {opt_spec:.6f}, frobenius = {opt_frob:.6f}")
    print(f"{'Power q':>8s} | {'Spec Err':>10s} | {'Spec Ratio':>10s} | {'Frob Err':>10s} | {'Frob Ratio':>10s}")
    print("-" * 64)
    for q in (0, 1, 2):
        rsvd = randomized_svd(mat, target_rank=4, oversampling=6, power_iterations=q, seed=42)
        s_err = rsvd.spectral_error(mat)
        f_err = rsvd.frobenius_error(mat)
        print(
            f"{q:8d} | {s_err:10.6f} | {s_err / opt_spec:10.6f} | "
            f"{f_err:10.6f} | {f_err / opt_frob:10.6f}"
        )


if __name__ == "__main__":
    run_benchmarks()
