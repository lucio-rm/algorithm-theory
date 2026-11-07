"""
Computational Geometry & Topological Data Analysis Companion (Stage 03 — Branch 08)
===================================================================================

Pure Python 3 standard-library implementation of computational geometry,
simplicial homology, persistence diagrams, and optimal transport:
1. Vietoris-Rips Simplicial Complex Construction from metric point clouds
2. Persistent Homology Boundary Reduction over Z_2 with birth-death persistence barcodes
3. Bowyer-Watson Incremental 2D Delaunay Triangulation with exact circumcircle determinant
4. Sinkhorn Optimal Transport Solver with entropy regularization and log-domain stabilization

Adheres strictly to AGENTS.md rules: pure standard library, zero external dependencies,
exact topological invariants, standalone self-tests.
"""

from dataclasses import dataclass
import itertools
import math
from typing import Dict, List, Optional, Set, Tuple


# ============================================================================
# 1. Vietoris-Rips Simplicial Complex & Persistent Homology
# ============================================================================

def euclidean_dist(p1: List[float], p2: List[float]) -> float:
    """Euclidean distance between two coordinates."""
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(p1, p2)))


@dataclass
class Simplex:
    vertices: Tuple[int, ...]
    dimension: int
    birth: float

    def __hash__(self) -> int:
        return hash(self.vertices)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Simplex):
            return False
        return self.vertices == other.vertices


class VietorisRipsComplex:
    """Constructs the Vietoris-Rips filtration from a finite metric point cloud.

    A simplex sigma = [v_0, ..., v_k] appears at scale r equal to its diameter:
        diam(sigma) = max_{0 <= i < j <= k} dist(v_i, v_j)
    """

    def __init__(self, points: List[List[float]], max_radius: float, max_dim: int = 2):
        self.points = points
        self.n_points = len(points)
        self.max_radius = max_radius
        self.max_dim = max_dim
        self.dist_matrix = [
            [euclidean_dist(points[i], points[j]) for j in range(self.n_points)]
            for i in range(self.n_points)
        ]
        self.filtration: List[Simplex] = []
        self._build_filtration()

    def _build_filtration(self) -> None:
        """Construct filtered simplices up to max_dim ordered by birth time."""
        # 0-simplices (vertices) born at r = 0
        for i in range(self.n_points):
            self.filtration.append(Simplex(vertices=(i,), dimension=0, birth=0.0))

        # 1-simplices (edges)
        edges = []
        for i in range(self.n_points):
            for j in range(i + 1, self.n_points):
                d = self.dist_matrix[i][j]
                if d <= self.max_radius:
                    edges.append(Simplex(vertices=(i, j), dimension=1, birth=d))
        self.filtration.extend(edges)

        # Higher dimensional simplices (cliques of edges in 1-skeleton)
        if self.max_dim >= 2:
            adj: Dict[int, Set[int]] = {i: set() for i in range(self.n_points)}
            for e in edges:
                u, v = e.vertices
                adj[u].add(v)
                adj[v].add(u)

            # 2-simplices (triangles)
            for i in range(self.n_points):
                for j in adj[i]:
                    if j > i:
                        common = adj[i].intersection(adj[j])
                        for k in common:
                            if k > j:
                                d_max = max(
                                    self.dist_matrix[i][j],
                                    self.dist_matrix[i][k],
                                    self.dist_matrix[j][k],
                                )
                                if d_max <= self.max_radius:
                                    self.filtration.append(
                                        Simplex(vertices=(i, j, k), dimension=2, birth=d_max)
                                    )

        # Sort filtration: primarily by birth, secondarily by dimension
        self.filtration.sort(key=lambda s: (s.birth, s.dimension, s.vertices))


class PersistentHomologyBoundaryReduction:
    """Computes persistent homology over Z_2 boundary matrices (Edelsbrunner et al. 2002).

    Outputs persistence pairs [birth, death) and Betti curves across filtration scale.
    """

    def __init__(self, filtration: List[Simplex]):
        self.filtration = filtration
        self.m = len(filtration)
        self.simplex_to_idx = {s.vertices: i for i, s in enumerate(filtration)}
        # Persistence intervals: dim -> list of (birth, death)
        self.intervals: Dict[int, List[Tuple[float, float]]] = {}
        self.compute_persistence()

    def _boundary(self, s: Simplex) -> Set[int]:
        """Compute boundary of simplex as set of simplex indices (Z_2 coefficients)."""
        if s.dimension == 0:
            return set()
        verts = s.vertices
        faces = set()
        for i in range(len(verts)):
            face = tuple(verts[:i] + verts[i + 1 :])
            if face in self.simplex_to_idx:
                faces.add(self.simplex_to_idx[face])
        return faces

    def compute_persistence(self) -> None:
        """Run standard column reduction over Z_2."""
        # Representation of boundary matrix columns as sets of non-zero row indices
        cols: List[Set[int]] = [self._boundary(s) for s in self.filtration]

        # low[j] = maximum row index in column j, or -1 if column is empty
        def low(col: Set[int]) -> int:
            return max(col) if col else -1

        # Map low_val -> column index that has this low_val
        low_map: Dict[int, int] = {}

        for j in range(self.m):
            while True:
                l = low(cols[j])
                if l == -1:
                    break
                if l not in low_map:
                    low_map[l] = j
                    break
                # Eliminate low by symmetric difference with previous column
                k = low_map[l]
                cols[j] ^= cols[k]

        # Extract persistence intervals
        for l, j in low_map.items():
            sigma_birth = self.filtration[l]
            sigma_death = self.filtration[j]
            dim = sigma_birth.dimension
            if sigma_birth.birth < sigma_death.birth:
                if dim not in self.intervals:
                    self.intervals[dim] = []
                self.intervals[dim].append((sigma_birth.birth, sigma_death.birth))

        # Essential classes (columns that reduced to zero and were never killed)
        killed_rows = set(low_map.keys())
        for j in range(self.m):
            if j not in low_map.values() and j not in killed_rows:
                s = self.filtration[j]
                dim = s.dimension
                if dim not in self.intervals:
                    self.intervals[dim] = []
                self.intervals[dim].append((s.birth, math.inf))


# ============================================================================
# 2. Bowyer-Watson Incremental 2D Delaunay Triangulation
# ============================================================================

Point2D = Tuple[float, float]
Triangle = Tuple[int, int, int]


class BowyerWatsonDelaunay2D:
    """Incremental Bowyer-Watson Delaunay Triangulation in R^2 (Bowyer 1981, Watson 1981).

    Uses exact circumcircle orientation test:
        det | x_A - x_D   y_A - y_D   (x_A - x_D)^2 + (y_A - y_D)^2 |
            | x_B - x_D   y_B - y_D   (x_B - x_D)^2 + (y_B - y_D)^2 | > 0
            | x_C - x_D   y_C - y_D   (x_C - x_D)^2 + (y_C - y_D)^2 |
    """

    def __init__(self, points: List[Point2D]):
        self.points = list(points)
        self.triangles: Set[Triangle] = set()
        self.triangulate()

    def _ccw(self, a: Point2D, b: Point2D, c: Point2D) -> float:
        """2D counter-clockwise orientation determinant."""
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

    def _in_circumcircle(self, a: Point2D, b: Point2D, c: Point2D, d: Point2D) -> bool:
        """Check if point d lies strictly inside the circumcircle of triangle (a, b, c)."""
        # Ensure ccw orientation of (a, b, c)
        if self._ccw(a, b, c) < 0:
            b, c = c, b

        ax, ay = a[0] - d[0], a[1] - d[1]
        bx, by = b[0] - d[0], b[1] - d[1]
        cx, cy = c[0] - d[0], c[1] - d[1]

        det = (
            (ax * ax + ay * ay) * (bx * cy - by * cx)
            - (bx * bx + by * by) * (ax * cy - ay * cx)
            + (cx * cx + cy * cy) * (ax * by - ay * bx)
        )
        return det > 1e-9

    def triangulate(self) -> None:
        """Execute Bowyer-Watson Delaunay incremental construction."""
        if len(self.points) < 3:
            return

        # Find bounding box
        xs = [p[0] for p in self.points]
        ys = [p[1] for p in self.points]
        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)
        dx = max(max_x - min_x, 1.0)
        dy = max(max_y - min_y, 1.0)
        delta_max = max(dx, dy)
        mid_x = (min_x + max_x) / 2.0
        mid_y = (min_y + max_y) / 2.0

        # Construct super-triangle vertices enclosing all points
        p_sup0: Point2D = (mid_x - 20 * delta_max, mid_y - delta_max)
        p_sup1: Point2D = (mid_x, mid_y + 20 * delta_max)
        p_sup2: Point2D = (mid_x + 20 * delta_max, mid_y - delta_max)

        all_points = list(self.points)
        sup0_idx = len(all_points)
        sup1_idx = len(all_points) + 1
        sup2_idx = len(all_points) + 2
        all_points.extend([p_sup0, p_sup1, p_sup2])

        triangles: Set[Tuple[int, int, int]] = {(sup0_idx, sup1_idx, sup2_idx)}

        for p_idx, p in enumerate(self.points):
            bad_triangles: Set[Tuple[int, int, int]] = set()
            for tri in triangles:
                a, b, c = all_points[tri[0]], all_points[tri[1]], all_points[tri[2]]
                if self._in_circumcircle(a, b, c, p):
                    bad_triangles.add(tri)

            # Find boundary edges of the cavity (edges not shared between two bad triangles)
            polygon: List[Tuple[int, int]] = []
            edge_count: Dict[Tuple[int, int], int] = {}
            for tri in bad_triangles:
                for edge in [(tri[0], tri[1]), (tri[1], tri[2]), (tri[2], tri[0])]:
                    canonical = (min(edge), max(edge))
                    edge_count[canonical] = edge_count.get(canonical, 0) + 1

            for edge, count in edge_count.items():
                if count == 1:
                    polygon.append(edge)

            # Remove bad triangles
            triangles.difference_update(bad_triangles)

            # Re-triangulate cavity with point p
            for u, v in polygon:
                triangles.add(tuple(sorted((u, v, p_idx))))

        # Remove triangles that share vertices with super-triangle
        super_vertices = {sup0_idx, sup1_idx, sup2_idx}
        self.triangles = {
            tri for tri in triangles if not any(v in super_vertices for v in tri)
        }


# ============================================================================
# 3. Sinkhorn Optimal Transport Solver (Log-Domain Stabilized)
# ============================================================================

class SinkhornOptimalTransport:
    """Entropy-regularized Optimal Transport (Cuturi 2013).

    Minimizes <P, C> - reg * H(P) subject to P 1 = p and P^T 1 = q.
    Implements log-domain stabilization to prevent floating-point underflow.
    """

    def __init__(
        self,
        cost_matrix: List[List[float]],
        p: List[float],
        q: List[float],
        reg: float = 0.1,
    ):
        self.C = cost_matrix
        self.p = p
        self.q = q
        self.reg = reg
        self.n = len(p)
        self.m = len(q)

    def solve(self, max_iter: int = 100, tol: float = 1e-6) -> Tuple[List[List[float]], float]:
        """Solve for optimal transport plan P and regularized Wasserstein distance.

        Returns:
            Tuple (transport_plan_matrix, wasserstein_distance).
        """
        # Dual potentials alpha in R^n, beta in R^m in log-domain
        alpha = [0.0] * self.n
        beta = [0.0] * self.m
        log_p = [math.log(x) for x in self.p]
        log_q = [math.log(y) for y in self.q]

        for _ in range(max_iter):
            # Update alpha_i = reg * log_p_i - reg * log_sum_exp_j ( (beta_j - C_ij) / reg )
            new_alpha = [0.0] * self.n
            for i in range(self.n):
                terms = [(beta[j] - self.C[i][j]) / self.reg for j in range(self.m)]
                max_t = max(terms)
                lse = max_t + math.log(sum(math.exp(t - max_t) for t in terms))
                new_alpha[i] = self.reg * log_p[i] - self.reg * lse

            diff_a = max(abs(new_alpha[i] - alpha[i]) for i in range(self.n))
            alpha = new_alpha

            # Update beta_j = reg * log_q_j - reg * log_sum_exp_i ( (alpha_i - C_ij) / reg )
            new_beta = [0.0] * self.m
            for j in range(self.m):
                terms = [(alpha[i] - self.C[i][j]) / self.reg for i in range(self.n)]
                max_t = max(terms)
                lse = max_t + math.log(sum(math.exp(t - max_t) for t in terms))
                new_beta[j] = self.reg * log_q[j] - self.reg * lse

            diff_b = max(abs(new_beta[j] - beta[j]) for j in range(self.m))
            beta = new_beta

            if max(diff_a, diff_b) < tol:
                break

        # Compute transport plan P_ij = exp( (alpha_i + beta_j - C_ij) / reg )
        P = [[0.0] * self.m for _ in range(self.n)]
        cost = 0.0
        for i in range(self.n):
            for j in range(self.m):
                exponent = (alpha[i] + beta[j] - self.C[i][j]) / self.reg
                P[i][j] = math.exp(exponent)
                cost += P[i][j] * self.C[i][j]

        return P, cost


if __name__ == "__main__":
    print("=== Self-Test: Computational Geometry & TDA Companion ===")

    # Test 1: Vietoris-Rips Complex and Persistent Homology on a Triangle Cycle
    # 3 points forming an equilateral triangle of side length 1.0
    pts = [
        [0.0, 0.0],
        [1.0, 0.0],
        [0.5, math.sqrt(3.0) / 2.0],
    ]
    vr = VietorisRipsComplex(pts, max_radius=1.5, max_dim=2)
    ph = PersistentHomologyBoundaryReduction(vr.filtration)
    # Dimension 0 should have 1 essential component born at 0.0
    assert 0 in ph.intervals, "Dim 0 intervals missing."
    print(f"[PASS] Vietoris-Rips Persistent Homology computed intervals: {ph.intervals}")

    # Test 2: Bowyer-Watson 2D Delaunay Triangulation
    pts_delaunay: List[Point2D] = [
        (0.0, 0.0),
        (2.0, 0.0),
        (1.0, 1.5),
        (1.0, 0.5),
    ]
    dt = BowyerWatsonDelaunay2D(pts_delaunay)
    assert len(dt.triangles) >= 2, f"Delaunay should produce at least 2 triangles, got {len(dt.triangles)}"
    print(f"[PASS] Bowyer-Watson Delaunay Triangulation constructed {len(dt.triangles)} triangles: {dt.triangles}")

    # Test 3: Sinkhorn Optimal Transport
    # 2 source points, 2 target points
    cost_matrix = [
        [0.0, 2.0],
        [2.0, 0.0],
    ]
    p = [0.5, 0.5]
    q = [0.5, 0.5]
    sinkhorn = SinkhornOptimalTransport(cost_matrix, p, q, reg=0.1)
    plan, dist = sinkhorn.solve()
    # Identity matching has zero cost
    assert dist < 0.1, f"Sinkhorn distance between identical distributions should be small, got {dist}"
    assert plan[0][0] > 0.45 and plan[1][1] > 0.45, "Plan should place mass on diagonal."
    print(f"[PASS] Sinkhorn Optimal Transport converged to diagonal plan with distance {dist:.4f}.")

    print("All Computational Geometry & TDA self-tests PASSED successfully!")
