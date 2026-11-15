#!/usr/bin/env python3
"""
Branch 15: Randomized Numerical Linear Algebra (RandNLA)
Companion Implementation: randomized_nla.py

Provides standard-library Python 3 implementations for:
1. Johnson-Lindenstrauss (JL) Random Projection (Gaussian embeddings & distance preservation).
2. CountSketch (Clarkson-Woodruff linear hashing sketch in O(nnz) time).
3. Subsampled Randomized Hadamard Transform (SRHT fast sketching in O(d log d) time).
4. Randomized SVD and Low-Rank Matrix Approximation (Halko-Martinsson-Tropp 2011 algorithm).

Zero external dependencies (pure Python math & random).
"""

from __future__ import annotations

import math
import random
from typing import Sequence, Tuple, List


# ---------------------------------------------------------------------------
# Basic Linear Algebra Operations (Pure Python)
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


def transpose(A: Sequence[Sequence[float]]) -> List[List[float]]:
    """Computes matrix transpose A^T."""
    m, n = matrix_shape(A)
    if m == 0 or n == 0:
        return []
    return [[A[i][j] for i in range(m)] for j in range(n)]


def matrix_multiply(A: Sequence[Sequence[float]], B: Sequence[Sequence[float]]) -> List[List[float]]:
    """Computes matrix multiplication C = A * B."""
    m, k1 = matrix_shape(A)
    k2, n = matrix_shape(B)
    if k1 != k2:
        raise ValueError(f"Shape mismatch in matrix multiplication: ({m}, {k1}) x ({k2}, {n})")
    
    # Transpose B for row-wise dot products
    B_T = transpose(B)
    return [[dot_product(A[i], B_T[j]) for j in range(n)] for i in range(m)]


def matrix_vector_multiply(A: Sequence[Sequence[float]], v: Sequence[float]) -> List[float]:
    """Computes matrix-vector product y = A * v."""
    m, n = matrix_shape(A)
    if n != len(v):
        raise ValueError(f"Shape mismatch: matrix cols {n} != vector length {len(v)}")
    return [dot_product(row, v) for row in A]


def frobenius_norm(A: Sequence[Sequence[float]]) -> float:
    """Computes matrix Frobenius norm ||A||_F = sqrt(sum A_ij^2)."""
    return math.sqrt(sum(val * val for row in A for val in row))


def qr_decomposition(A: Sequence[Sequence[float]]) -> Tuple[List[List[float]], List[List[float]]]:
    """
    Computes thin QR decomposition of m x k matrix A (m >= k) via Gram-Schmidt with reorthogonalization.
    Returns:
        Q: m x k orthogonal matrix (columns are orthonormal)
        R: k x k upper-triangular matrix
    """
    m, k = matrix_shape(A)
    if m < k:
        raise ValueError("Gram-Schmidt requires m >= k for column basis")

    Q: List[List[float]] = [[0.0] * k for _ in range(m)]
    R: List[List[float]] = [[0.0] * k for _ in range(k)]

    for j in range(k):
        # Extract column j of A
        v = [A[i][j] for i in range(m)]
        for i in range(j):
            r_ij = sum(Q[r][i] * A[r][j] for r in range(m))
            R[i][j] = r_ij
            for r in range(m):
                v[r] -= r_ij * Q[r][i]
        
        # Twice is enough: reorthogonalization step for numerical stability
        for i in range(j):
            correction = sum(Q[r][i] * v[r] for r in range(m))
            R[i][j] += correction
            for r in range(m):
                v[r] -= correction * Q[r][i]

        norm_v = math.sqrt(sum(x * x for x in v))
        if norm_v < 1e-13:
            norm_v = 1.0  # Avoid division by zero on linearly dependent columns
        R[j][j] = norm_v
        for r in range(m):
            Q[r][j] = v[r] / norm_v

    return Q, R


def jacobi_symmetric_eigen(M: Sequence[Sequence[float]], max_iter: int = 100, tol: float = 1e-12) -> Tuple[List[float], List[List[float]]]:
    """
    Computes spectral decomposition of a real symmetric matrix M = V * diag(eigenvalues) * V^T
    using the classical Jacobi rotation method.
    Returns:
        eigenvalues: list of eigenvalues sorted in descending order
        V: orthogonal matrix of eigenvectors (columns)
    """
    n, cols = matrix_shape(M)
    if n != cols:
        raise ValueError("Matrix must be square")

    # Make working copy of M
    A = [[float(M[i][j]) for j in range(n)] for i in range(n)]
    V = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]

    for _ in range(max_iter):
        # Find maximum off-diagonal entry
        max_val = 0.0
        p, q = 0, 1
        for i in range(n):
            for j in range(i + 1, n):
                if abs(A[i][j]) > max_val:
                    max_val = abs(A[i][j])
                    p, q = i, j

        if max_val < tol:
            break

        # Compute Givens angle
        app = A[p][p]
        aqq = A[q][q]
        apq = A[p][q]

        theta = 0.5 * math.atan2(2.0 * apq, aqq - app)
        c = math.cos(theta)
        s = math.sin(theta)

        # Update A
        for i in range(n):
            if i != p and i != q:
                a_ip = A[i][p]
                a_iq = A[i][q]
                A[i][p] = A[p][i] = c * a_ip - s * a_iq
                A[i][q] = A[q][i] = s * a_ip + c * a_iq

        A[p][p] = c * c * app - 2.0 * s * c * apq + s * s * aqq
        A[q][q] = s * s * app + 2.0 * s * c * apq + c * c * aqq
        A[p][q] = A[q][p] = 0.0

        # Update V
        for i in range(n):
            v_ip = V[i][p]
            v_iq = V[i][q]
            V[i][p] = c * v_ip - s * v_iq
            V[i][q] = s * v_ip + c * v_iq

    eigenvalues = [A[i][i] for i in range(n)]

    # Sort eigenvalues in descending order
    indices = sorted(range(n), key=lambda idx: eigenvalues[idx], reverse=True)
    sorted_eigenvalues = [eigenvalues[i] for i in indices]
    sorted_V = [[V[r][i] for i in indices] for r in range(n)]

    return sorted_eigenvalues, sorted_V


# ---------------------------------------------------------------------------
# 1. Johnson-Lindenstrauss (JL) Random Projection
# ---------------------------------------------------------------------------

class JohnsonLindenstrauss:
    """
    Gaussian Random Projection embedding: Pi in R^{k x d} where Pi_{ij} ~ N(0, 1/k).
    Guarantees (1 +/- epsilon) metric preservation with probability >= 1 - delta
    for k >= O(epsilon^{-2} log(1/delta)).
    """

    def __init__(self, input_dim: int, target_dim: int, seed: int | None = None):
        self.d = input_dim
        self.k = target_dim
        self.rng = random.Random(seed)
        scale = 1.0 / math.sqrt(self.k)
        # Sample k x d Gaussian matrix using standard Box-Muller generator
        self.matrix: List[List[float]] = []
        for _ in range(self.k):
            row = [self.rng.gauss(0.0, scale) for _ in range(self.d)]
            self.matrix.append(row)

    def project(self, v: Sequence[float]) -> List[float]:
        """Embeds vector v in R^d into R^k."""
        if len(v) != self.d:
            raise ValueError(f"Vector dim {len(v)} != projection input dim {self.d}")
        return [dot_product(row, v) for row in self.matrix]

    def project_matrix(self, A: Sequence[Sequence[float]]) -> List[List[float]]:
        """Projects each row vector of A in R^{m x d} into R^{m x k}."""
        return [self.project(row) for row in A]

    def verify_distance_preservation(
        self, u: Sequence[float], v: Sequence[float], epsilon: float
    ) -> Tuple[bool, float, float]:
        """
        Verifies (1 - eps) ||u - v||^2 <= ||Pi(u) - Pi(v)||^2 <= (1 + eps) ||u - v||^2.
        Returns:
            (is_preserved, true_dist_sq, projected_dist_sq)
        """
        diff_orig = [a - b for a, b in zip(u, v)]
        true_dist_sq = dot_product(diff_orig, diff_orig)

        u_proj = self.project(u)
        v_proj = self.project(v)
        diff_proj = [a - b for a, b in zip(u_proj, v_proj)]
        proj_dist_sq = dot_product(diff_proj, diff_proj)

        if true_dist_sq == 0.0:
            return proj_dist_sq == 0.0, 0.0, 0.0

        ratio = proj_dist_sq / true_dist_sq
        preserved = (1.0 - epsilon) <= ratio <= (1.0 + epsilon)
        return preserved, true_dist_sq, proj_dist_sq


# ---------------------------------------------------------------------------
# 2. CountSketch (Clarkson-Woodruff Linear Sketch)
# ---------------------------------------------------------------------------

class CountSketch:
    """
    CountSketch linear projection: S in R^{k x d} where each column has exactly
    one non-zero entry at row h(j) in {0, ..., k-1} with sign s(j) in {-1, +1}.
    Computes S * x in O(d) time (linear in non-zeros) without materializing S.
    """

    def __init__(self, input_dim: int, sketch_size: int, seed: int | None = None):
        self.d = input_dim
        self.k = sketch_size
        self.rng = random.Random(seed)
        # 2-universal hash function h: [d] -> [k] and sign s: [d] -> {-1, +1}
        self.h = [self.rng.randint(0, self.k - 1) for _ in range(self.d)]
        self.s = [self.rng.choice([-1.0, 1.0]) for _ in range(self.d)]

    def sketch_vector(self, x: Sequence[float]) -> List[float]:
        """Sketches vector x in R^d to y in R^k in O(d) time."""
        if len(x) != self.d:
            raise ValueError(f"Vector dim {len(x)} != sketch input dim {self.d}")
        sketch = [0.0] * self.k
        for j in range(self.d):
            val = x[j]
            if val != 0.0:
                sketch[self.h[j]] += self.s[j] * val
        return sketch

    def sketch_matrix(self, A: Sequence[Sequence[float]]) -> List[List[float]]:
        """Sketches each row of matrix A."""
        return [self.sketch_vector(row) for row in A]

    def estimate_inner_product(self, u: Sequence[float], v: Sequence[float]) -> float:
        """Estimates <u, v> via unbiased inner product <S u, S v>."""
        su = self.sketch_vector(u)
        sv = self.sketch_vector(v)
        return dot_product(su, sv)


# ---------------------------------------------------------------------------
# 3. Subsampled Randomized Hadamard Transform (SRHT)
# ---------------------------------------------------------------------------

class SubsampledRandomizedHadamardTransform:
    """
    Subsampled Randomized Hadamard Transform (SRHT): Pi = sqrt(d/k) * S * H * D
    - D: diagonal matrix of uniform random signs in {-1, +1}
    - H: normalized Walsh-Hadamard matrix
    - S: uniform subsampling matrix picking k coordinates out of d
    Runs in O(d log d) time via Fast Walsh-Hadamard butterfly transform.
    """

    def __init__(self, input_dim: int, target_dim: int, seed: int | None = None):
        # Round up input_dim to next power of 2
        p = 1
        while p < input_dim:
            p *= 2
        self.d_padded = p
        self.d_orig = input_dim
        self.k = target_dim
        self.rng = random.Random(seed)

        # Random Rademacher signs
        self.D = [self.rng.choice([-1.0, 1.0]) for _ in range(self.d_padded)]
        # Sample k indices uniformly without replacement from [0, d_padded - 1]
        self.sample_indices = sorted(self.rng.sample(range(self.d_padded), self.k))
        self.scaling = math.sqrt(self.d_padded / self.k) / math.sqrt(self.d_padded)

    @staticmethod
    def fwht(x: List[float]) -> List[float]:
        """Fast Walsh-Hadamard Transform of length 2^p in O(d log d) time."""
        h = 1
        a = x[:]
        n = len(a)
        while h < n:
            for i in range(0, n, h * 2):
                for j in range(i, i + h):
                    u = a[j]
                    v = a[j + h]
                    a[j] = u + v
                    a[j + h] = u - v
            h *= 2
        return a

    def transform(self, x: Sequence[float]) -> List[float]:
        """Applies SRHT to vector x."""
        # Pad with zeros if necessary
        padded = list(x) + [0.0] * (self.d_padded - len(x))
        # 1. Multiply by D
        Dx = [val * sign for val, sign in zip(padded, self.D)]
        # 2. Fast Walsh-Hadamard Transform
        HDx = self.fwht(Dx)
        # 3. Subsample and scale
        return [HDx[idx] * self.scaling for idx in self.sample_indices]


# ---------------------------------------------------------------------------
# 4. Randomized SVD & Low-Rank Matrix Approximation
# ---------------------------------------------------------------------------

class RandomizedSVD:
    """
    Randomized SVD algorithm (Halko, Martinsson, Tropp 2011):
    Computes rank-k approximation A approx U * Sigma * V^T in O(m * n * log k) time.
    """

    def __init__(
        self,
        target_rank: int,
        oversampling: int = 5,
        power_iterations: int = 2,
        seed: int | None = None,
    ):
        self.k = target_rank
        self.p = oversampling
        self.q = power_iterations
        self.l = target_rank + oversampling
        self.rng = random.Random(seed)

    def decompose(
        self, A: Sequence[Sequence[float]]
    ) -> Tuple[List[List[float]], List[float], List[List[float]]]:
        """
        Performs randomized SVD on matrix A (m x n).
        Returns:
            U: m x k orthogonal matrix (left singular vectors)
            Sigma: list of top k singular values
            V_T: k x n matrix (right singular vectors transposed)
        """
        m, n = matrix_shape(A)
        effective_l = min(self.l, m, n)
        effective_k = min(self.k, effective_l)

        # Stage 1: Randomized Range Finder with Orthonormalized Subspace Iteration
        # Sample random Gaussian test matrix Omega in R^{n x effective_l}
        Omega = [
            [self.rng.gauss(0.0, 1.0) for _ in range(effective_l)]
            for _ in range(n)
        ]

        # Initial range sample Y = A * Omega and orthonormalize
        Y = matrix_multiply(A, Omega)
        Q, _ = qr_decomposition(Y)

        # Subspace power iterations for spectral decay (Algorithm 4.4 Halko et al.)
        A_T = transpose(A)
        for _ in range(self.q):
            Y_tilde = matrix_multiply(A_T, Q)
            Q, _ = qr_decomposition(Y_tilde)
            Y = matrix_multiply(A, Q)
            Q, _ = qr_decomposition(Y)

        # Stage 2: Direct SVD on small projected matrix B = Q^T * A (effective_l x n)
        Q_T = transpose(Q)
        B = matrix_multiply(Q_T, A)

        # Form Gram matrix M = B * B^T (effective_l x effective_l)
        B_T = transpose(B)
        M = matrix_multiply(B, B_T)

        # Eigen-decomposition of M = U_tilde * Sigma^2 * U_tilde^T
        evals, U_tilde = jacobi_symmetric_eigen(M)

        # Singular values are sqrt of non-negative eigenvalues
        sigma_vals = [math.sqrt(max(0.0, ev)) for ev in evals[:effective_k]]

        # Compute left singular vectors U = Q * U_tilde (truncate to k)
        U_full = matrix_multiply(Q, U_tilde)
        U = [[U_full[i][j] for j in range(effective_k)] for i in range(m)]

        # Compute right singular vectors V = B^T * U_tilde * Sigma^{-1}
        V_T: List[List[float]] = []
        for j in range(effective_k):
            s = sigma_vals[j]
            if s > 1e-12:
                # Row of V_T is (B^T * u_tilde_j) / s
                u_tilde_col = [U_tilde[r][j] for r in range(effective_l)]
                v_j = matrix_vector_multiply(B_T, u_tilde_col)
                V_T.append([val / s for val in v_j])
            else:
                V_T.append([0.0] * n)

        return U, sigma_vals, V_T

    def low_rank_approximation(self, A: Sequence[Sequence[float]]) -> List[List[float]]:
        """Reconstructs rank-k matrix A_k = U * diag(Sigma) * V^T."""
        U, Sigma, V_T = self.decompose(A)
        m = len(U)
        n = len(V_T[0]) if V_T else 0
        k = len(Sigma)

        # Multiply U * Sigma
        U_sigma = [[U[i][j] * Sigma[j] for j in range(k)] for i in range(m)]
        # Multiply (U * Sigma) * V_T
        return matrix_multiply(U_sigma, V_T)

    def reconstruction_relative_error(self, A: Sequence[Sequence[float]]) -> float:
        """Computes relative Frobenius reconstruction error ||A - A_k||_F / ||A||_F."""
        A_k = self.low_rank_approximation(A)
        m, n = matrix_shape(A)
        diff = [[A[i][j] - A_k[i][j] for j in range(n)] for i in range(m)]
        f_norm_A = frobenius_norm(A)
        if f_norm_A == 0.0:
            return 0.0
        return frobenius_norm(diff) / f_norm_A


# ---------------------------------------------------------------------------
# Self-Verification Unit
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("Testing randomized_nla module...")
    
    # 1. Johnson-Lindenstrauss
    jl = JohnsonLindenstrauss(input_dim=100, target_dim=50, seed=42)
    u = [1.0 if i < 10 else 0.0 for i in range(100)]
    v = [0.0 if i < 10 else 1.0 for i in range(100)]
    preserved, orig_dist, proj_dist = jl.verify_distance_preservation(u, v, epsilon=0.5)
    print(f"JL preserved: {preserved}, Orig dist: {orig_dist:.2f}, Proj dist: {proj_dist:.2f}")
    assert preserved

    # 2. CountSketch
    cs = CountSketch(input_dim=64, sketch_size=16, seed=123)
    x = [float(i % 5) for i in range(64)]
    sk = cs.sketch_vector(x)
    assert len(sk) == 16
    print("CountSketch verified.")

    # 3. SRHT
    srht = SubsampledRandomizedHadamardTransform(input_dim=32, target_dim=8, seed=999)
    tx = srht.transform(x[:32])
    assert len(tx) == 8
    print("SRHT verified.")

    # 4. Randomized SVD on low-rank matrix + noise
    m, n = 20, 15
    true_k = 3
    # Construct rank-3 matrix
    A = [[sum(float(i + r) * float(j - r) for r in range(true_k)) for j in range(n)] for i in range(m)]
    rsvd = RandomizedSVD(target_rank=3, oversampling=4, power_iterations=2, seed=42)
    U, Sigma, V_T = rsvd.decompose(A)
    err = rsvd.reconstruction_relative_error(A)
    print(f"Randomized SVD Singular Values: {[round(s, 2) for s in Sigma]}")
    print(f"Relative Frobenius Reconstruction Error: {err:.4e}")
    assert err < 1e-4
    print("All randomized_nla tests passed cleanly!")
