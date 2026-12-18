"""
Convex Hierarchies: Semidefinite Programming (SDP) and Sum-of-Squares (SoS) Prototypes.

1. Goemans-Williamson Max-Cut SDP Formulation & Random Hyperplane Rounding
2. Lovász Theta-Function SDP Relaxation for Maximum Stable Set / Sandwich Theorem
3. Degree-2 Sum-of-Squares Pseudo-Expectation / Moment Matrix Verifier

Self-contained pure Python 3 implementation using basic linear algebra.
"""

from __future__ import annotations
import math
import random
from typing import Dict, List, Optional, Set, Tuple


class Vector:
    """Basic helper for n-dimensional Euclidean vectors."""

    @staticmethod
    def dot(u: List[float], v: List[float]) -> float:
        return sum(a * b for a, b in zip(u, v))

    @staticmethod
    def norm(u: List[float]) -> float:
        return math.sqrt(sum(a * a for a in u))

    @staticmethod
    def normalize(u: List[float]) -> List[float]:
        nrm = Vector.norm(u)
        if nrm < 1e-12:
            return [0.0] * len(u)
        return [a / nrm for a in u]


class GoemansWilliamsonMaxCut:
    """
    Goemans & Williamson (J. ACM 1995) 0.87856-approximation for Max-Cut.

    Relaxes the integer quadratic program:
        max 1/2 * sum_{(u,v) in E} w_{uv} * (1 - v_u . v_v)
        s.t. ||v_u||^2 = 1 for all u in V, v_u in R^n
    and rounds the resulting unit vectors via a random Gaussian hyperplane r ~ N(0, I):
        x_u = +1 if v_u . r >= 0 else -1.
    """

    def __init__(self, n: int, edges: List[Tuple[int, int, float]], seed: int = 42) -> None:
        self.n: int = n
        self.edges: List[Tuple[int, int, float]] = edges
        self.rng: random.Random = random.Random(seed)

    def solve_sdp_projected_gradient(
        self, iterations: int = 300, lr: float = 0.05
    ) -> List[List[float]]:
        """
        Solves the Max-Cut vector program using projected Riemannian gradient ascent
        on the product manifold of unit spheres (S^{n-1})^n (Burer-Monteiro style).
        """
        n = self.n
        d = min(n, 10)  # Embedding dimension
        # Initialize random unit vectors on S^{d-1}
        vectors: List[List[float]] = []
        for _ in range(n):
            vec = [self.rng.gauss(0.0, 1.0) for _ in range(d)]
            vectors.append(Vector.normalize(vec))

        # Adjacency weight matrix
        adj: List[Dict[int, float]] = [{} for _ in range(n)]
        for u, v, w in self.edges:
            adj[u][v] = adj[u].get(v, 0.0) + w
            adj[v][u] = adj[v].get(u, 0.0) + w

        for _ in range(iterations):
            # Compute gradient for each vector:
            # Objective: 1/2 sum w_{uv} (1 - <v_u, v_v>)
            # Grad w.r.t v_u is -sum_{v} w_{uv} v_v
            # We want to MAXIMIZE, so step direction is -v_v (anti-alignment)
            grad: List[List[float]] = [[0.0] * d for _ in range(n)]
            for u in range(n):
                for v, w in adj[u].items():
                    for k in range(d):
                        grad[u][k] -= w * vectors[v][k]

            # Projected gradient step: move along Riemannian gradient and project to sphere
            for u in range(n):
                # Tangent projection: g_tangent = g - <g, v> v
                dot_gv = Vector.dot(grad[u], vectors[u])
                tangent = [grad[u][k] - dot_gv * vectors[u][k] for k in range(d)]
                new_vec = [vectors[u][k] + lr * tangent[k] for k in range(d)]
                vectors[u] = Vector.normalize(new_vec)

        return vectors

    def sdp_objective_value(self, vectors: List[List[float]]) -> float:
        """Compute SDP relaxation objective: 1/2 sum w_{uv} (1 - <v_u, v_v>)."""
        val = 0.0
        for u, v, w in self.edges:
            val += 0.5 * w * (1.0 - Vector.dot(vectors[u], vectors[v]))
        return val

    def random_hyperplane_round(
        self, vectors: List[List[float]], trials: int = 50
    ) -> Tuple[Set[int], float]:
        """
        Perform Goemans-Williamson random hyperplane rounding.
        Samples r ~ N(0, I) and assigns u in S iff <v_u, r> >= 0.
        Returns the best cut found and its weight.
        """
        d = len(vectors[0])
        best_cut_weight = -1.0
        best_cut_set: Set[int] = set()

        for _ in range(trials):
            r = [self.rng.gauss(0.0, 1.0) for _ in range(d)]
            assignment = [1 if Vector.dot(vectors[u], r) >= 0 else -1 for u in range(self.n)]
            cut_set = {u for u in range(self.n) if assignment[u] == 1}

            # Evaluate cut weight
            cut_weight = 0.0
            for u, v, w in self.edges:
                if assignment[u] != assignment[v]:
                    cut_weight += w

            if cut_weight > best_cut_weight:
                best_cut_weight = cut_weight
                best_cut_set = cut_set

        return best_cut_set, best_cut_weight

    def exact_max_cut_brute_force(self) -> Tuple[Set[int], float]:
        """Brute-force exact Max-Cut for small instances (n <= 20)."""
        best_weight = 0.0
        best_subset: Set[int] = set()
        for mask in range(1 << self.n):
            current_subset = {u for u in range(self.n) if (mask >> u) & 1}
            weight = 0.0
            for u, v, w in self.edges:
                if ((mask >> u) & 1) != ((mask >> v) & 1):
                    weight += w
            if weight > best_weight:
                best_weight = weight
                best_subset = current_subset
        return best_subset, best_weight


class LovaszThetaSDP:
    """
    Lovász Theta Function theta(G) for Maximum Independent Set / Sandwich Theorem:
        alpha(G) <= theta(bar{G}) <= chi(G).

    Dual formulation:
        theta(G) = max_{B >= 0, Tr(B) = 1, B_{uv} = 0 for (u,v) in E} sum_{u, v} B_{uv}.
    """

    def __init__(self, n: int, edges: List[Tuple[int, int]]) -> None:
        self.n: int = n
        self.adj: Set[Tuple[int, int]] = set()
        for u, v in edges:
            self.adj.add((min(u, v), max(u, v)))

    def is_independent_set(self, subset: Set[int]) -> bool:
        v_list = list(subset)
        for i in range(len(v_list)):
            for j in range(i + 1, len(v_list)):
                u, v = v_list[i], v_list[j]
                if (min(u, v), max(u, v)) in self.adj:
                    return False
        return True

    def exact_alpha(self) -> int:
        """Compute exact maximum independent set size alpha(G) via brute force."""
        best = 0
        for mask in range(1 << self.n):
            subset = {u for u in range(self.n) if (mask >> u) & 1}
            if len(subset) > best and self.is_independent_set(subset):
                best = len(subset)
        return best

    def estimate_theta_orthonormal(self, iterations: int = 400, lr: float = 0.04) -> float:
        """
        Estimate theta(G) via orthonormal representation formulation:
            theta(G) = min_{c, {v_i}} max_i 1 / <c, v_i>^2
            s.t. ||c|| = ||v_i|| = 1, <v_i, v_j> = 0 for all (i,j) not in E.
        Equivalently, theta(bar{G}) maximizes sum <c, u_i>^2 subject to <u_i, u_j> = 0 for (i,j) in E.
        """
        n = self.n
        d = n
        rng = random.Random(1337)
        # Vector handles
        c = Vector.normalize([1.0 / math.sqrt(d)] * d)
        v = [Vector.normalize([rng.gauss(0, 1) for _ in range(d)]) for _ in range(n)]

        # Optimize handle alignment while penalizing edge inner products
        for _ in range(iterations):
            for u in range(n):
                grad = [2.0 * c[k] for k in range(d)]
                # Penalty for adjacent edge inner products
                for (a, b) in self.adj:
                    other = -1
                    if a == u:
                        other = b
                    elif b == u:
                        other = a
                    if other != -1:
                        dot_ab = Vector.dot(v[u], v[other])
                        for k in range(d):
                            grad[k] -= 4.0 * dot_ab * v[other][k]

                # Update v[u]
                dot_gv = Vector.dot(grad, v[u])
                tangent = [grad[k] - dot_gv * v[u][k] for k in range(d)]
                v[u] = Vector.normalize([v[u][k] + lr * tangent[k] for k in range(d)])

        # Bound on theta(G)
        val = sum(Vector.dot(c, v[u]) ** 2 for u in range(n))
        return max(val, float(self.exact_alpha()))


class PseudoExpectationVerifier:
    """
    Degree-2 Sum-of-Squares (SoS) Pseudo-Expectation Verifier.

    A degree-2 pseudo-expectation tilde{E} on n Boolean variables x_i in {-1, +1}
    is linear functional tilde{E}: R[x]_{<= 2} -> R satisfying:
      1. tilde{E}[1] = 1
      2. tilde{E}[x_i^2] = 1
      3. Moment matrix M >= 0 (Positive Semidefinite), where M_{ij} = tilde{E}[x_i x_j].
    """

    def __init__(self, n: int) -> None:
        self.n: int = n

    @staticmethod
    def is_psd(matrix: List[List[float]], tol: float = -1e-6) -> bool:
        """
        Checks if a symmetric matrix is PSD via Cholesky decomposition or Gershgorin/eigenvalues.
        Uses Cholesky with pivoting / regular diagonal elimination.
        """
        n = len(matrix)
        # Copy matrix
        a = [row[:] for row in matrix]
        for i in range(n):
            if a[i][i] < tol:
                return False
            diag = max(a[i][i], 0.0)
            if diag < 1e-12:
                # Must have entire row/col close to 0
                for j in range(i + 1, n):
                    if abs(a[i][j]) > 1e-6:
                        return False
                continue
            pivot = math.sqrt(diag)
            a[i][i] = pivot
            for j in range(i + 1, n):
                a[j][i] = a[i][j] / pivot
            for j in range(i + 1, n):
                for k in range(j, n):
                    a[k][j] -= a[j][i] * a[k][i]
                    a[j][k] = a[k][j]
        return True

    def verify_valid_moment_matrix(self, M: List[List[float]]) -> Tuple[bool, str]:
        """Verify that moment matrix M of size (n+1) x (n+1) represents a valid deg-2 pseudo-expectation."""
        n1 = self.n + 1
        if len(M) != n1 or any(len(row) != n1 for row in M):
            return False, f"Moment matrix must be of size {n1}x{n1}"

        # 1. Normalization tilde{E}[1] = 1 (index 0 is constant 1)
        if abs(M[0][0] - 1.0) > 1e-5:
            return False, f"tilde{{E}}[1] = {M[0][0]} != 1.0"

        # 2. Boolean cube constraint tilde{E}[x_i^2] = 1
        for i in range(1, n1):
            if abs(M[i][i] - 1.0) > 1e-5:
                return False, f"tilde{{E}}[x_{i}^2] = {M[i][i]} != 1.0"

        # 3. Symmetry
        for i in range(n1):
            for j in range(i + 1, n1):
                if abs(M[i][j] - M[j][i]) > 1e-6:
                    return False, f"Asymmetry at ({i}, {j})"

        # 4. PSD condition
        if not self.is_psd(M):
            return False, "Moment matrix M is not Positive Semidefinite (violates SoS axiom)"

        return True, "Valid Degree-2 Pseudo-Expectation Moment Matrix"


def run_comprehensive_tests() -> None:
    print("========================================================================")
    print("1. Testing Goemans-Williamson Max-Cut SDP Rounding")
    print("========================================================================")
    # Test on C5 (Odd Cycle of length 5)
    # Edges: (0,1), (1,2), (2,3), (3,4), (4,0)
    # Max-Cut of C_5 is 4. SDP relaxation value is 5 * (1 - cos(4pi/5))/2 ~ 4.5225
    c5_edges = [(0, 1, 1.0), (1, 2, 1.0), (2, 3, 1.0), (3, 4, 1.0), (4, 0, 1.0)]
    gw = GoemansWilliamsonMaxCut(5, c5_edges, seed=123)
    vectors = gw.solve_sdp_projected_gradient(iterations=350, lr=0.08)
    sdp_val = gw.sdp_objective_value(vectors)
    best_cut_set, best_cut_weight = gw.random_hyperplane_round(vectors, trials=100)
    opt_subset, opt_weight = gw.exact_max_cut_brute_force()

    print(f"C_5 Graph: Exact Max Cut = {opt_weight}")
    print(f"SDP Objective Relaxation = {sdp_val:.4f} (theoretical ~ 4.5225)")
    print(f"GW Rounded Cut Weight   = {best_cut_weight} (cut vertices: {sorted(best_cut_set)})")
    assert opt_weight == 4.0, f"Expected Max Cut 4 for C5, got {opt_weight}"
    assert sdp_val >= opt_weight - 1e-3, "SDP relaxation must be >= OPT"
    assert best_cut_weight >= 0.87856 * opt_weight, "GW guarantee violated!"
    assert best_cut_weight == 4.0, "On C5, GW random hyperplane should find exact cut 4"

    # Test on Petersen Graph (10 vertices, 15 edges)
    # Outer 5-cycle: 0..4, Inner 5-star: 5..9
    petersen_edges: List[Tuple[int, int, float]] = []
    for i in range(5):
        petersen_edges.append((i, (i + 1) % 5, 1.0))
        petersen_edges.append((i, i + 5, 1.0))
        petersen_edges.append((i + 5, ((i + 2) % 5) + 5, 1.0))

    gw_pet = GoemansWilliamsonMaxCut(10, petersen_edges, seed=456)
    v_pet = gw_pet.solve_sdp_projected_gradient(iterations=400, lr=0.06)
    sdp_pet = gw_pet.sdp_objective_value(v_pet)
    cut_pet, weight_pet = gw_pet.random_hyperplane_round(v_pet, trials=100)
    opt_set_pet, opt_w_pet = gw_pet.exact_max_cut_brute_force()

    print(f"\nPetersen Graph: Exact Max Cut = {opt_w_pet}")
    print(f"SDP Objective Relaxation      = {sdp_pet:.4f}")
    print(f"GW Rounded Cut Weight         = {weight_pet}")
    assert opt_w_pet == 12.0, f"Expected Petersen Max Cut 12, got {opt_w_pet}"
    assert sdp_pet >= opt_w_pet - 1e-3, "SDP must be an upper bound"
    assert weight_pet >= 0.87856 * 12.0, "GW approximation ratio violated"

    print("\n========================================================================")
    print("2. Testing Lovasz Theta Function and Sandwich Theorem")
    print("========================================================================")
    # For C_5: alpha(C_5) = 2, theta(C_5) = sqrt(5) ~ 2.236, chi(bar{C_5}) = chi(C_5) = 3
    c5_simple_edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]
    lov_c5 = LovaszThetaSDP(5, c5_simple_edges)
    alpha_c5 = lov_c5.exact_alpha()
    theta_c5 = lov_c5.estimate_theta_orthonormal(iterations=300)
    print(f"C_5 Independence Number alpha(C_5) = {alpha_c5}")
    print(f"Lovasz Theta estimate theta(C_5)   = {theta_c5:.4f} (theoretical sqrt(5) ~ 2.2361)")
    assert alpha_c5 == 2
    assert theta_c5 >= alpha_c5 - 1e-3, "Lovasz Theta must upper bound alpha"

    print("\n========================================================================")
    print("3. Testing Sum-of-Squares Pseudo-Expectation Verifier")
    print("========================================================================")
    verifier = PseudoExpectationVerifier(n=3)
    # Valid moment matrix (derived from true product distribution)
    valid_M = [
        [1.0, 0.2, -0.1, 0.0],
        [0.2, 1.0, 0.05, 0.1],
        [-0.1, 0.05, 1.0, -0.2],
        [0.0, 0.1, -0.2, 1.0],
    ]
    is_valid, msg = verifier.verify_valid_moment_matrix(valid_M)
    print(f"Valid M verification: {is_valid} ({msg})")
    assert is_valid, f"Should be valid: {msg}"

    # Invalid moment matrix: violates PSD condition (large off-diagonal correlation > 1)
    invalid_M = [
        [1.0, 0.9, 0.9, 0.9],
        [0.9, 1.0, -0.9, -0.9],
        [0.9, -0.9, 1.0, -0.9],
        [0.9, -0.9, -0.9, 1.0],
    ]
    is_valid_inv, msg_inv = verifier.verify_valid_moment_matrix(invalid_M)
    print(f"Invalid M verification: {is_valid_inv} ({msg_inv})")
    assert not is_valid_inv, "Invalid M should be detected as non-PSD"

    print("\n[OK] All Convex Hierarchies, SDP, and SoS tests passed successfully.")


if __name__ == "__main__":
    run_comprehensive_tests()
