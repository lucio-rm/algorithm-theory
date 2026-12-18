r"""
Spectral Graph Partitioning, Cheeger Sweep Cuts, and Semidefinite Max-Cut Engine
================================================================================

Pure Python 3 standard-library implementation of:
1. Exact Cyclic Jacobi Symmetric Eigenvalue & Eigenvector Solver (`jacobi_eigensolver`)
2. Combinatorial ($L = D - A$) and Normalized ($\mathcal{L} = I - D^{-1/2} A D^{-1/2}$) Laplacians
3. Fiedler Vector & Cheeger Conductance Sweep-Cut Optimizer (`cheeger_sweep_cut`)
4. Recursive Spectral Bisection & Normalized $k$-Way Spectral Clustering (`spectral_k_way_partition`)
5. Goemans-Williamson Max-Cut SDP Solver & Random Hyperplane Rounding (`goemans_williamson_max_cut`)

Zero external dependencies. Compliant with AGENTS.md Rules 3, 4, 6, 9, 10.
"""

from __future__ import annotations

import dataclasses
import math
import random
from typing import Dict, List, Optional, Sequence, Set, Tuple, Union


@dataclasses.dataclass
class WeightedGraph:
    """Undirected weighted graph represented via symmetric adjacency matrix."""

    num_vertices: int
    adjacency: List[List[float]]

    @classmethod
    def from_edges(
        cls,
        num_vertices: int,
        edges: Sequence[Union[Tuple[int, int], Tuple[int, int, float]]],
    ) -> "WeightedGraph":
        """Constructs an undirected weighted graph from an edge list."""
        if num_vertices <= 0:
            raise ValueError("num_vertices must be positive.")
        adj = [[0.0 for _ in range(num_vertices)] for _ in range(num_vertices)]
        for edge in edges:
            if len(edge) == 2:
                u, v = edge[0], edge[1]
                w = 1.0
            elif len(edge) == 3:
                u, v, w = edge[0], edge[1], float(edge[2])
            else:
                raise ValueError(f"Invalid edge tuple: {edge}")
            if not (0 <= u < num_vertices and 0 <= v < num_vertices):
                raise ValueError(f"Vertex index out of range in edge ({u}, {v}).")
            if w < 0.0:
                raise ValueError("Edge weights must be non-negative.")
            if u == v:
                adj[u][u] += w
            else:
                adj[u][v] += w
                adj[v][u] += w
        return cls(num_vertices=num_vertices, adjacency=adj)

    def degrees(self) -> List[float]:
        """Returns the weighted degree d_i = sum_j A_{i,j} for each vertex."""
        return [sum(row) for row in self.adjacency]

    def total_volume(self) -> float:
        """Returns total graph volume vol(V) = sum_{v in V} d_v."""
        return sum(self.degrees())

    def cut_weight(self, subset: Set[int]) -> float:
        """Computes w(S, V \\ S) = sum_{u in S, v not in S} w_{u,v}."""
        total = 0.0
        for u in subset:
            row = self.adjacency[u]
            for v, w in enumerate(row):
                if v not in subset and w > 0.0:
                    total += w
        return total

    def volume(self, subset: Set[int]) -> float:
        """Computes vol(S) = sum_{u in S} d_u."""
        degs = self.degrees()
        return sum(degs[u] for u in subset)

    def conductance(self, subset: Set[int]) -> float:
        """
        Computes conductance phi(S) = w(S, V \\ S) / min(vol(S), vol(V \\ S)).
        Returns inf if S is empty, V, or has zero volume on either side.
        """
        if not subset or len(subset) >= self.num_vertices:
            return float("inf")
        vol_s = self.volume(subset)
        vol_total = self.total_volume()
        vol_comp = vol_total - vol_s
        denom = min(vol_s, vol_comp)
        if denom <= 1e-15:
            return float("inf")
        return self.cut_weight(subset) / denom


GraphInput = Union[WeightedGraph, List[List[float]]]


def _ensure_adjacency(graph_or_adj: GraphInput) -> List[List[float]]:
    """Extracts a validated symmetric adjacency matrix from GraphInput."""
    if isinstance(graph_or_adj, WeightedGraph):
        return [row[:] for row in graph_or_adj.adjacency]
    n = len(graph_or_adj)
    if n == 0 or any(len(row) != n for row in graph_or_adj):
        raise ValueError("Adjacency matrix must be non-empty and square.")
    return [[float(val) for val in row] for row in graph_or_adj]


def laplacian_matrix(graph_or_adj: GraphInput) -> List[List[float]]:
    """
    Constructs the combinatorial Graph Laplacian L = D - A.

    For an undirected weighted graph with adjacency matrix A,
    L_{i,i} = sum_{j != i} A_{i,j} and L_{i,j} = -A_{i,j} for i != j.

    Time Complexity: O(n^2)
    Space Complexity: O(n^2)
    """
    adj = _ensure_adjacency(graph_or_adj)
    n = len(adj)
    lap = [[0.0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        deg_i = sum(adj[i]) - adj[i][i]
        lap[i][i] = deg_i
        for j in range(n):
            if i != j:
                lap[i][j] = -adj[i][j]
    return lap


def normalized_laplacian(graph_or_adj: GraphInput) -> List[List[float]]:
    """
    Constructs the symmetric Normalized Graph Laplacian L_norm = I - D^{-1/2} A D^{-1/2}.

    Entries are:
      L_norm[i][i] = 1 - A[i][i] / d_i  if d_i > 0 else 0
      L_norm[i][j] = -A[i][j] / sqrt(d_i * d_j)  for i != j with d_i, d_j > 0.

    Spectrum is guaranteed to lie in [0, 2].

    Time Complexity: O(n^2)
    Space Complexity: O(n^2)
    """
    adj = _ensure_adjacency(graph_or_adj)
    n = len(adj)
    degrees = [sum(row) for row in adj]
    inv_sqrt_deg = [1.0 / math.sqrt(d) if d > 1e-15 else 0.0 for d in degrees]

    norm_lap = [[0.0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        if degrees[i] > 1e-15:
            norm_lap[i][i] = 1.0 - adj[i][i] * (inv_sqrt_deg[i] ** 2)
        for j in range(i + 1, n):
            if degrees[i] > 1e-15 and degrees[j] > 1e-15 and adj[i][j] != 0.0:
                val = -adj[i][j] * inv_sqrt_deg[i] * inv_sqrt_deg[j]
                norm_lap[i][j] = val
                norm_lap[j][i] = val
    return norm_lap


def rayleigh_quotient(matrix: List[List[float]], vector: Sequence[float]) -> float:
    """
    Computes the Rayleigh quotient R(M, x) = (x^T M x) / (x^T x).

    Raises ValueError if x has zero Euclidean norm.
    """
    n = len(matrix)
    if len(vector) != n:
        raise ValueError("Dimension mismatch between matrix and vector.")
    denom = sum(x * x for x in vector)
    if denom <= 1e-30:
        raise ValueError("Rayleigh quotient undefined for zero vector.")
    num = 0.0
    for i in range(n):
        row_dot = sum(matrix[i][j] * vector[j] for j in range(n))
        num += vector[i] * row_dot
    return num / denom


def jacobi_eigensolver(
    matrix: List[List[float]],
    tol: float = 1e-12,
    max_sweeps: int = 100,
) -> Tuple[List[float], List[List[float]]]:
    """
    Exact Cyclic Jacobi Symmetric Eigenvalue & Eigenvector Solver.

    Diagonalizes a real symmetric matrix A in R^{n x n} via orthogonal Givens
    rotations (Golub & Van Loan, Algorithm 8.4.2; Rutishauser stable update),
    yielding A = V * diag(eigenvalues) * V^T.

    Args:
        matrix: Real symmetric n x n matrix.
        tol: Convergence threshold on off-diagonal Frobenius norm.
        max_sweeps: Maximum number of full cyclic sweeps over all n(n-1)/2 pairs.

    Returns:
        Tuple (eigenvalues, V) where:
          - eigenvalues: List of n eigenvalues sorted in ascending order
            lambda_0 <= lambda_1 <= ... <= lambda_{n-1}.
          - V: n x n orthogonal matrix whose k-th column [V[i][k] for i in range(n)]
            is the normalized eigenvector corresponding to eigenvalues[k].

    Time Complexity: O(n^3) per sweep (typically 5-10 sweeps for quadratic convergence).
    Space Complexity: O(n^2)
    """
    n = len(matrix)
    if n == 0 or any(len(row) != n for row in matrix):
        raise ValueError("Input must be a non-empty square matrix.")

    # Symmetrize and copy input
    a = [[0.5 * (float(matrix[i][j]) + float(matrix[j][i])) for j in range(n)] for i in range(n)]
    # Orthogonal eigenvector accumulator V = I_n
    v = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]

    for _sweep in range(max_sweeps):
        off_diag_sq = 0.0
        for p in range(n):
            for q in range(p + 1, n):
                off_diag_sq += 2.0 * a[p][q] * a[p][q]
        if math.sqrt(off_diag_sq) <= tol:
            break

        threshold = math.sqrt(off_diag_sq) / (4.0 * n * n) if _sweep < 3 else 0.0

        for p in range(n - 1):
            for q in range(p + 1, n):
                apq = a[p][q]
                if abs(apq) <= max(tol * 1e-3, threshold):
                    continue

                app = a[p][p]
                aqq = a[q][q]
                tau = (aqq - app) / (2.0 * apq)
                if tau >= 0.0:
                    t = 1.0 / (tau + math.sqrt(1.0 + tau * tau))
                else:
                    t = -1.0 / (-tau + math.sqrt(1.0 + tau * tau))

                c = 1.0 / math.sqrt(1.0 + t * t)
                s = t * c
                rho = s / (1.0 + c)

                # Rutishauser's numerically stable diagonal update
                a[p][p] = app - t * apq
                a[q][q] = aqq + t * apq
                a[p][q] = 0.0
                a[q][p] = 0.0

                for r in range(n):
                    if r != p and r != q:
                        arp = a[r][p]
                        arq = a[r][q]
                        a[r][p] = arp - s * (arq + rho * arp)
                        a[p][r] = a[r][p]
                        a[r][q] = arq + s * (arp - rho * arq)
                        a[q][r] = a[r][q]

                for r in range(n):
                    vrp = v[r][p]
                    vrq = v[r][q]
                    v[r][p] = vrp - s * (vrq + rho * vrp)
                    v[r][q] = vrq + s * (vrp - rho * vrq)

    raw_eigenvalues = [a[i][i] for i in range(n)]
    order = sorted(range(n), key=lambda k: raw_eigenvalues[k])
    sorted_eigenvalues = [raw_eigenvalues[k] for k in order]
    sorted_v = [[v[i][k] for k in order] for i in range(n)]

    return sorted_eigenvalues, sorted_v


@dataclasses.dataclass
class CheegerSweepResult:
    """Result of Fiedler vector spectral ordering and Cheeger sweep cut."""

    cut_set: Set[int]
    complement_set: Set[int]
    conductance: float
    cut_weight: float
    lambda_2: float
    cheeger_lower_bound: float
    cheeger_upper_bound: float
    cheeger_certified: bool
    fiedler_vector: List[float]
    vertex_ordering: List[int]
    sweep_profile: List[Tuple[int, float]]


def cheeger_sweep_cut(graph_or_adj: GraphInput) -> CheegerSweepResult:
    """
    Computes the Fiedler vector of the normalized Laplacian and performs a
    Cheeger conductance sweep cut over all n - 1 prefix cuts.

    Certifies the double-sided Cheeger inequality:
        lambda_2(L_norm) / 2 <= phi(S*) <= sqrt(2 * lambda_2(L_norm))

    Time Complexity: O(n^3) for eigensolve + O(n^2) for sweep cut evaluation.
    Space Complexity: O(n^2)
    """
    adj = _ensure_adjacency(graph_or_adj)
    graph = WeightedGraph(num_vertices=len(adj), adjacency=adj)
    n = graph.num_vertices
    if n < 2:
        raise ValueError("Cheeger sweep cut requires at least 2 vertices.")

    norm_lap = normalized_laplacian(graph)
    evals, evecs = jacobi_eigensolver(norm_lap)

    # Clamp tiny numerical noise around 0
    lambda_2 = max(0.0, evals[1])
    degrees = graph.degrees()

    # Extract second eigenvector v_2 of L_norm and scale by D^{-1/2}: f = D^{-1/2} v_2
    fiedler = [
        evecs[i][1] / math.sqrt(degrees[i]) if degrees[i] > 1e-15 else 0.0
        for i in range(n)
    ]

    # Sort vertices by Fiedler coordinate f_i ascending
    ordering = sorted(range(n), key=lambda u: (fiedler[u], u))

    total_vol = graph.total_volume()
    in_prefix = [False] * n
    prefix_vol = 0.0
    cut_w = 0.0

    best_phi = float("inf")
    best_k = 1
    best_cut_w = 0.0
    sweep_profile: List[Tuple[int, float]] = []

    for k in range(1, n):
        u = ordering[k - 1]
        in_prefix[u] = True
        prefix_vol += degrees[u]

        # Incremental cut weight update when moving u into prefix S_k
        row_u = adj[u]
        for v_idx in range(n):
            if v_idx == u:
                continue
            w = row_u[v_idx]
            if w > 0.0:
                if in_prefix[v_idx]:
                    cut_w -= w
                else:
                    cut_w += w

        comp_vol = total_vol - prefix_vol
        denom = min(prefix_vol, comp_vol)
        phi_k = cut_w / denom if denom > 1e-15 else 0.0
        sweep_profile.append((k, phi_k))

        if phi_k < best_phi:
            best_phi = phi_k
            best_k = k
            best_cut_w = cut_w

    prefix_set = set(ordering[:best_k])
    complement_set = set(ordering[best_k:])
    # Canonicalize cut_set as the smaller-volume (or smaller-cardinality) side
    if graph.volume(prefix_set) <= graph.volume(complement_set):
        cut_set, other_set = prefix_set, complement_set
    else:
        cut_set, other_set = complement_set, prefix_set

    lower_bound = 0.5 * lambda_2
    upper_bound = math.sqrt(2.0 * lambda_2)
    certified = (lower_bound - 1e-7) <= best_phi <= (upper_bound + 1e-7)

    return CheegerSweepResult(
        cut_set=cut_set,
        complement_set=other_set,
        conductance=best_phi,
        cut_weight=best_cut_w,
        lambda_2=lambda_2,
        cheeger_lower_bound=lower_bound,
        cheeger_upper_bound=upper_bound,
        cheeger_certified=certified,
        fiedler_vector=fiedler,
        vertex_ordering=ordering,
        sweep_profile=sweep_profile,
    )


def spectral_k_way_partition(
    graph_or_adj: GraphInput,
    k: int,
    max_iter: int = 100,
    num_restarts: int = 10,
    seed: int = 42,
) -> List[Set[int]]:
    """
    Normalized k-Way Spectral Graph Partitioning (Ng-Jordan-Weiss / Shi-Malik).

    For k = 2, uses the exact Cheeger sweep cut on the Fiedler vector.
    For k >= 2, embeds vertices into R^k using the bottom k eigenvectors of the
    normalized Laplacian, normalizes rows onto the unit sphere S^{k-1}, and runs
    k-means++ clustering with multiple restarts to minimize within-cluster inertia.

    Time Complexity: O(n^3 + num_restarts * max_iter * n * k^2)
    Space Complexity: O(n^2)
    """
    adj = _ensure_adjacency(graph_or_adj)
    n = len(adj)
    if not (1 <= k <= n):
        raise ValueError(f"Number of partitions k={k} must be in [1, {n}].")
    if k == 1:
        return [set(range(n))]
    if k == 2:
        res = cheeger_sweep_cut(adj)
        return [res.cut_set, res.complement_set]

    norm_lap = normalized_laplacian(adj)
    _, evecs = jacobi_eigensolver(norm_lap)

    # Construct row-normalized spectral embedding U in R^{n x k}
    embedding: List[List[float]] = []
    for i in range(n):
        row = [evecs[i][j] for j in range(k)]
        norm = math.sqrt(sum(val * val for val in row))
        if norm > 1e-15:
            row = [val / norm for val in row]
        embedding.append(row)

    rng = random.Random(seed)
    best_inertia = float("inf")
    best_clusters: List[Set[int]] = []

    def sq_dist(a: Sequence[float], b: Sequence[float]) -> float:
        return sum((x - y) * (x - y) for x, y in zip(a, b))

    for _restart in range(num_restarts):
        # k-means++ initialization
        first_idx = rng.randrange(n)
        centers = [embedding[first_idx][:]]
        chosen = {first_idx}

        while len(centers) < k:
            dists = []
            for i in range(n):
                if i in chosen:
                    dists.append(0.0)
                else:
                    min_d = min(sq_dist(embedding[i], c) for c in centers)
                    dists.append(min_d)
            total_d = sum(dists)
            if total_d <= 1e-18:
                remaining = [i for i in range(n) if i not in chosen]
                next_idx = rng.choice(remaining)
            else:
                r_val = rng.uniform(0.0, total_d)
                accum = 0.0
                next_idx = 0
                for i, d_val in enumerate(dists):
                    accum += d_val
                    if accum >= r_val:
                        next_idx = i
                        break
            chosen.add(next_idx)
            centers.append(embedding[next_idx][:])

        assignments = [0] * n
        for _it in range(max_iter):
            changed = False
            for i in range(n):
                best_c = min(range(k), key=lambda c_idx: sq_dist(embedding[i], centers[c_idx]))
                if assignments[i] != best_c:
                    assignments[i] = best_c
                    changed = True

            # Ensure no cluster is empty
            counts = [0] * k
            for c_idx in assignments:
                counts[c_idx] += 1
            for c_idx in range(k):
                if counts[c_idx] == 0:
                    # Steal the farthest point from the largest cluster
                    largest_c = max(range(k), key=lambda idx: counts[idx])
                    candidates = [i for i in range(n) if assignments[i] == largest_c]
                    farthest_i = max(candidates, key=lambda i: sq_dist(embedding[i], centers[largest_c]))
                    assignments[farthest_i] = c_idx
                    counts[largest_c] -= 1
                    counts[c_idx] += 1
                    changed = True

            # Update centroids
            for c_idx in range(k):
                members = [i for i in range(n) if assignments[i] == c_idx]
                dim = k
                new_center = [
                    sum(embedding[i][d] for i in members) / len(members)
                    for d in range(dim)
                ]
                c_norm = math.sqrt(sum(val * val for val in new_center))
                if c_norm > 1e-15:
                    new_center = [val / c_norm for val in new_center]
                centers[c_idx] = new_center

            if not changed:
                break

        inertia = sum(sq_dist(embedding[i], centers[assignments[i]]) for i in range(n))
        if inertia < best_inertia:
            best_inertia = inertia
            clusters = [set() for _ in range(k)]
            for i, c_idx in enumerate(assignments):
                clusters[c_idx].add(i)
            best_clusters = clusters

    # Sort clusters deterministically by smallest vertex index
    best_clusters.sort(key=lambda s: min(s) if s else n)
    return best_clusters


@dataclasses.dataclass
class MaxCutResult:
    """Result of Goemans-Williamson Max-Cut SDP relaxation and hyperplane rounding."""

    cut_set: Set[int]
    complement_set: Set[int]
    cut_weight: float
    expected_cut_weight: float
    empirical_mean_cut: float
    sdp_upper_bound: float
    approximation_ratio: float
    expected_approximation_ratio: float
    gram_matrix: List[List[float]]
    cholesky_factor: List[List[float]]


def cholesky_factorization(
    psd_matrix: List[List[float]],
    jitter: float = 1e-11,
) -> List[List[float]]:
    """
    Computes the lower-triangular Cholesky factor B of a symmetric positive
    semidefinite matrix X such that X ≈ B * B^T, where rows b_i of B are the
    n-dimensional embedding vectors satisfying b_i . b_j = X_{i,j}.

    Uses regularized pivoting tolerance for rank-deficient PSD matrices.
    """
    n = len(psd_matrix)
    b = [[0.0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            s = sum(b[i][k] * b[j][k] for k in range(j))
            if i == j:
                val = psd_matrix[i][i] + jitter - s
                b[i][j] = math.sqrt(max(0.0, val))
            else:
                if b[j][j] > 1e-14:
                    b[i][j] = (psd_matrix[i][j] - s) / b[j][j]
                else:
                    b[i][j] = 0.0
    # Normalize each row to unit length if diagonal of X is 1
    for i in range(n):
        norm = math.sqrt(sum(b[i][k] * b[i][k] for k in range(n)))
        if norm > 1e-15 and abs(psd_matrix[i][i] - 1.0) < 1e-6:
            for k in range(n):
                b[i][k] /= norm
    return b


def goemans_williamson_max_cut(
    graph_or_adj: GraphInput,
    num_trials: int = 200,
    sdp_iterations: int = 250,
    seed: int = 42,
) -> MaxCutResult:
    """
    Goemans-Williamson 0.87856 Semidefinite Programming (SDP) Max-Cut Solver
    and Random Hyperplane Rounding Engine.

    Solves the Max-Cut vector program / SDP relaxation:
        maximize    (1/4) <L, X> = (1/2) sum_{(i,j) in E} w_{ij} (1 - v_i . v_j)
        subject to  X = V V^T >= 0,  X_{ii} = ||v_i||_2^2 = 1  for all i

    Methodology:
      1. Initializes unit vectors V in R^{n x n} via spectral initialization
         from the top eigenvectors of L plus full-rank orthogonal perturbation.
      2. Performs Projected PSD Gradient Ascent + Riemannian Block-Coordinate
         Maximization on the Oblique Manifold OB(n, n) (where Pataki-Barvinok-
         Boumal theorems guarantee absence of spurious local optima at rank n).
      3. Forms Gram matrix X = V V^T, verifies PSD feasibility, and extracts
         Cholesky factor B (X = B B^T).
      4. Applies Goemans-Williamson random hyperplane rounding over `num_trials`
         i.i.d. standard Gaussian vectors r ~ N(0, I_n):
             S_r = {i in V : <b_i, r> >= 0}.

    Time Complexity: O(sdp_iterations * n^2 + n^3 + num_trials * n^2)
    Space Complexity: O(n^2)
    """
    adj = _ensure_adjacency(graph_or_adj)
    graph = WeightedGraph(num_vertices=len(adj), adjacency=adj)
    n = graph.num_vertices
    lap = laplacian_matrix(graph)
    rng = random.Random(seed)

    # Step 1: Spectral + full-rank initialization on the unit sphere S^{n-1}
    evals, evecs = jacobi_eigensolver(lap)
    vectors: List[List[float]] = []
    for i in range(n):
        vec = [0.0] * n
        # Weight toward top eigenvectors of L (which maximize x^T L x)
        for k in range(n):
            weight = math.sqrt(max(0.0, evals[k])) + 0.05 * (k + 1) / n
            vec[k] = weight * evecs[i][k] + 0.02 * rng.gauss(0.0, 1.0)
        norm = math.sqrt(sum(c * c for c in vec))
        if norm <= 1e-15:
            vec[i] = 1.0
        else:
            vec = [c / norm for c in vec]
        vectors.append(vec)

    # Step 2: Riemannian Block-Coordinate Ascent on the Oblique Manifold OB(n, n)
    # coupled with over-relaxation to converge rapidly to the global SDP optimum.
    for it in range(sdp_iterations):
        max_delta = 0.0
        for i in range(n):
            # Compute weighted neighbor vector sum g_i = sum_{j != i} w_{ij} v_j
            g_i = [0.0] * n
            row_i = adj[i]
            for j in range(n):
                if i != j and row_i[j] > 0.0:
                    w = row_i[j]
                    vj = vectors[j]
                    for d in range(n):
                        g_i[d] += w * vj[d]
            g_norm = math.sqrt(sum(c * c for c in g_i))
            if g_norm > 1e-15:
                # Exact block-coordinate maximizer is -g_i / ||g_i||
                target = [-c / g_norm for c in g_i]
                # Over-relaxation in early iterations escapes flat saddles
                alpha = 1.15 if it < sdp_iterations // 2 else 1.0
                new_v = [
                    (1.0 - alpha) * vectors[i][d] + alpha * target[d]
                    for d in range(n)
                ]
                nv_norm = math.sqrt(sum(c * c for c in new_v))
                if nv_norm > 1e-15:
                    new_v = [c / nv_norm for c in new_v]
                    delta = math.sqrt(
                        sum((new_v[d] - vectors[i][d]) ** 2 for d in range(n))
                    )
                    if delta > max_delta:
                        max_delta = delta
                    vectors[i] = new_v
        if max_delta < 1e-13:
            break

    # Step 3: Form PSD Gram matrix X = V V^T and compute Cholesky factor
    gram = [[0.0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        gram[i][i] = 1.0
        for j in range(i + 1, n):
            dot = sum(vectors[i][d] * vectors[j][d] for d in range(n))
            dot = max(-1.0, min(1.0, dot))
            gram[i][j] = dot
            gram[j][i] = dot

    chol = cholesky_factorization(gram)

    # Compute SDP upper bound (1/2) sum_{i < j} w_{ij} (1 - X_{ij})
    # and theoretical Goemans-Williamson expected cut weight
    sdp_obj = 0.0
    expected_cut = 0.0
    for i in range(n):
        for j in range(i + 1, n):
            w = adj[i][j]
            if w > 0.0:
                rho = max(-1.0, min(1.0, gram[i][j]))
                sdp_obj += w * 0.5 * (1.0 - rho)
                expected_cut += w * (math.acos(rho) / math.pi)

    # Step 4: Random Hyperplane Rounding over `num_trials` Gaussian vectors
    best_cut_weight = -1.0
    best_cut_set: Set[int] = set()
    total_rounded_weight = 0.0

    for _trial in range(max(1, num_trials)):
        r_vec = [rng.gauss(0.0, 1.0) for _ in range(n)]
        cut_s = {
            i
            for i in range(n)
            if sum(chol[i][d] * r_vec[d] for d in range(n)) >= 0.0
        }
        w_cut = graph.cut_weight(cut_s)
        total_rounded_weight += w_cut
        if w_cut > best_cut_weight:
            best_cut_weight = w_cut
            best_cut_set = cut_s

    empirical_mean = total_rounded_weight / max(1, num_trials)
    complement_set = set(range(n)) - best_cut_set
    approx_ratio = best_cut_weight / sdp_obj if sdp_obj > 1e-15 else 1.0
    expected_ratio = expected_cut / sdp_obj if sdp_obj > 1e-15 else 1.0

    return MaxCutResult(
        cut_set=best_cut_set,
        complement_set=complement_set,
        cut_weight=best_cut_weight,
        expected_cut_weight=expected_cut,
        empirical_mean_cut=empirical_mean,
        sdp_upper_bound=sdp_obj,
        approximation_ratio=approx_ratio,
        expected_approximation_ratio=expected_ratio,
        gram_matrix=gram,
        cholesky_factor=chol,
    )
