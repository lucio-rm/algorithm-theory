#!/usr/bin/env python3
"""
Branch 23 (03-scicomp): Scientific Computing, Fast Multipole & Multigrid PDE Solvers.
Companion pure-Python module: scicomp_and_pde_solvers.py

Implemented algorithms (Zero external dependencies — pure Python stdlib only):
1. Hierarchical N-Body Methods (2D):
   - Direct O(N^2) logarithmic potential and force evaluation
   - Barnes-Hut Quadtree with tunable Multipole Acceptance Criterion (MAC theta)
   - Greengard-Rokhlin 2D Fast Multipole Method (M2M, M2L, L2L complex expansions)
2. Geometric & Algebraic Multigrid (GMG / AMG):
   - 1D and 2D Poisson matrix-free Geometric Multigrid V-cycle (RBGS / damped Jacobi)
   - Sparse CSR-like / dict-of-dicts SparseMatrix algebra + dense coarse solver
   - Ruge-Stuben Algebraic Multigrid (strength of connection, C/F split, interpolation P,
     Galerkin coarsening A_c = P^T A P, symmetric V-cycle)
   - Two-grid Xu-Zikatanov (XZ) energy-norm convergence factor verifier
3. Krylov Subspace Solvers & SDD Laplacian Preconditioning:
   - Unpreconditioned Conjugate Gradient (CG)
   - Preconditioned Conjugate Gradient (PCG) with Jacobi, SSOR, GMG, or AMG preconditioners
   - 2D Dirichlet Poisson and Symmetric Diagonally Dominant (SDD / SDDM) Graph Laplacians
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional, Sequence, Tuple


# =============================================================================
# 1. HIERARCHICAL N-BODY: DIRECT, BARNES-HUT QUADTREE & 2D GREENGARD-ROKHLIN FMM
# =============================================================================


@dataclass(frozen=True)
class Particle2D:
    """Point charge/mass in 2D Euclidean space."""

    x: float
    y: float
    q: float


def direct_nbody_2d(
    particles: Sequence[Particle2D],
    softening: float = 0.0,
) -> Tuple[List[float], List[Tuple[float, float]]]:
    """
    Exact O(N^2) 2D Laplace potential and gradient field:
      Phi(z_i) = sum_{j != i} q_j * 0.5 * ln(|z_i - z_j|^2 + eps^2)
      F(z_i)   = sum_{j != i} q_j * (z_i - z_j) / (|z_i - z_j|^2 + eps^2)
    """
    n = len(particles)
    potentials = [0.0] * n
    forces: List[Tuple[float, float]] = [(0.0, 0.0)] * n
    eps2 = softening * softening

    for i in range(n):
        xi, yi = particles[i].x, particles[i].y
        phi = 0.0
        fx = 0.0
        fy = 0.0
        for j in range(n):
            if i == j:
                continue
            dx = xi - particles[j].x
            dy = yi - particles[j].y
            r2 = dx * dx + dy * dy + eps2
            if r2 <= 0.0:
                continue
            qj = particles[j].q
            phi += 0.5 * qj * math.log(r2)
            inv_r2 = qj / r2
            fx += dx * inv_r2
            fy += dy * inv_r2
        potentials[i] = phi
        forces[i] = (fx, fy)
    return potentials, forces


@dataclass
class _BHNode:
    cx: float
    cy: float
    size: float
    indices: List[int] = field(default_factory=list)
    children: Optional[List[Optional["_BHNode"]]] = None
    total_q: float = 0.0
    com_x: float = 0.0
    com_y: float = 0.0
    is_leaf: bool = True


class BarnesHutQuadtree2D:
    """
    2D Barnes-Hut Quadtree for O(N log N) N-body logarithmic potential and force.

    Multipole Acceptance Criterion (MAC):
      Accept box summary if (size / dist(target, com)) < theta (and target not in box).
    """

    def __init__(self, particles: Sequence[Particle2D], max_leaf: int = 1) -> None:
        self.particles = list(particles)
        self.max_leaf = max(1, max_leaf)
        self.root: Optional[_BHNode] = None
        if self.particles:
            self._build_tree()

    def _build_tree(self) -> None:
        min_x = min(p.x for p in self.particles)
        max_x = max(p.x for p in self.particles)
        min_y = min(p.y for p in self.particles)
        max_y = max(p.y for p in self.particles)
        span = max(max_x - min_x, max_y - min_y, 1e-6) * 1.001
        cx = 0.5 * (min_x + max_x)
        cy = 0.5 * (min_y + max_y)
        self.root = self._insert_group(cx, cy, span, list(range(len(self.particles))), depth=0)

    def _insert_group(
        self,
        cx: float,
        cy: float,
        size: float,
        indices: List[int],
        depth: int,
    ) -> Optional[_BHNode]:
        if not indices:
            return None
        node = _BHNode(cx=cx, cy=cy, size=size, indices=indices)

        # Compute net charge and safe representative center inside the box.
        total_q = sum(self.particles[idx].q for idx in indices)
        abs_q = sum(abs(self.particles[idx].q) for idx in indices)
        node.total_q = total_q
        if abs_q > 0.0 and abs(total_q) > 0.5 * abs_q:
            # Convex combination weights when signs mostly agree -> center lies inside box
            node.com_x = sum(abs(self.particles[idx].q) * self.particles[idx].x for idx in indices) / abs_q
            node.com_y = sum(abs(self.particles[idx].q) * self.particles[idx].y for idx in indices) / abs_q
        else:
            node.com_x = cx
            node.com_y = cy

        if len(indices) <= self.max_leaf or depth >= 40:
            node.is_leaf = True
            return node

        # Check coincident points to prevent infinite recursion
        p0 = self.particles[indices[0]]
        if all(
            abs(self.particles[idx].x - p0.x) < 1e-13 and abs(self.particles[idx].y - p0.y) < 1e-13
            for idx in indices[1:]
        ):
            node.is_leaf = True
            return node

        node.is_leaf = False
        half = 0.5 * size
        quarter = 0.25 * size
        buckets: List[List[int]] = [[], [], [], []]
        for idx in indices:
            p = self.particles[idx]
            quad = (1 if p.x >= cx else 0) + (2 if p.y >= cy else 0)
            buckets[quad].append(idx)

        offsets = [
            (-quarter, -quarter),
            (quarter, -quarter),
            (-quarter, quarter),
            (quarter, quarter),
        ]
        node.children = [
            self._insert_group(cx + ox, cy + oy, half, buckets[q_idx], depth + 1)
            for q_idx, (ox, oy) in enumerate(offsets)
        ]
        return node

    def evaluate(
        self,
        theta: float = 0.5,
        softening: float = 0.0,
    ) -> Tuple[List[float], List[Tuple[float, float]], int]:
        """
        Evaluate 2D potential and force for all particles under MAC theta.
        Returns (potentials, forces, interaction_count).
        """
        n = len(self.particles)
        potentials = [0.0] * n
        forces: List[Tuple[float, float]] = [(0.0, 0.0)] * n
        if self.root is None:
            return potentials, forces, 0

        eps2 = softening * softening
        interactions = 0

        for i, target in enumerate(self.particles):
            phi = 0.0
            fx = 0.0
            fy = 0.0
            stack: List[_BHNode] = [self.root]
            while stack:
                node = stack.pop()
                if node.is_leaf:
                    for j in node.indices:
                        if j == i:
                            continue
                        dx = target.x - self.particles[j].x
                        dy = target.y - self.particles[j].y
                        r2 = dx * dx + dy * dy + eps2
                        if r2 <= 0.0:
                            continue
                        qj = self.particles[j].q
                        phi += 0.5 * qj * math.log(r2)
                        inv_r2 = qj / r2
                        fx += dx * inv_r2
                        fy += dy * inv_r2
                        interactions += 1
                else:
                    dx = target.x - node.com_x
                    dy = target.y - node.com_y
                    dist = math.hypot(dx, dy)
                    in_box = (
                        abs(target.x - node.cx) <= 0.5 * node.size
                        and abs(target.y - node.cy) <= 0.5 * node.size
                    )
                    if (not in_box) and dist > 0.0 and (node.size / dist) < theta:
                        r2 = dx * dx + dy * dy + eps2
                        phi += 0.5 * node.total_q * math.log(r2)
                        inv_r2 = node.total_q / r2
                        fx += dx * inv_r2
                        fy += dy * inv_r2
                        interactions += 1
                    else:
                        if node.children is not None:
                            for ch in node.children:
                                if ch is not None:
                                    stack.append(ch)
            potentials[i] = phi
            forces[i] = (fx, fy)
        return potentials, forces, interactions


def _binomial_table(max_n: int) -> List[List[int]]:
    """Precompute Pascal's triangle up to max_n."""
    comb = [[0] * (max_n + 1) for _ in range(max_n + 1)]
    for n in range(max_n + 1):
        comb[n][0] = 1
        comb[n][n] = 1
        for k in range(1, n):
            comb[n][k] = comb[n - 1][k - 1] + comb[n - 1][k]
    return comb


@dataclass
class _FMMBox:
    level: int
    ix: int
    iy: int
    center: complex
    size: float
    particle_indices: List[int] = field(default_factory=list)
    multipole: List[complex] = field(default_factory=list)
    local: List[complex] = field(default_factory=list)


class FastMultipole2D:
    """
    2D Greengard-Rokhlin Fast Multipole Method (FMM) for the Laplace kernel:
      Phi(z_i) = Re( sum_{j != i} q_j * ln(z_i - z_j) )
      F(z_i)   = (Re(Phi'(z_i)), -Im(Phi'(z_i)))

    Uses a sparse hierarchical quadtree over [x_min, x_max] x [y_min, y_max] with
    depth L, complex multipole expansions of order p (a_0, a_1, ..., a_p),
    exact M2M upward translation, 27-box M2L interaction-list translation,
    L2L downward translation, and direct near-field colleague summation.
    """

    def __init__(
        self,
        particles: Sequence[Particle2D],
        order: int = 12,
        depth: Optional[int] = None,
    ) -> None:
        if order < 1:
            raise ValueError("Multipole truncation order p must be >= 1.")
        self.particles = list(particles)
        self.order = order
        n = len(self.particles)
        if depth is None:
            # Choose depth so average leaf occupancy is O(1..16)
            depth = max(2, min(6, int(math.ceil(math.log(max(n / 8.0, 1.0), 4.0)))))
        if depth < 2:
            depth = 2
        self.depth = depth
        self._comb = _binomial_table(2 * order + 2)

        self.x0 = 0.0
        self.y0 = 0.0
        self.domain_size = 1.0
        self.levels: List[Dict[Tuple[int, int], _FMMBox]] = [{} for _ in range(self.depth + 1)]
        if n > 0:
            self._build_hierarchy()

    def _box_center(self, level: int, ix: int, iy: int) -> Tuple[complex, float]:
        h = self.domain_size / (1 << level)
        cx = self.x0 + (ix + 0.5) * h
        cy = self.y0 + (iy + 0.5) * h
        return complex(cx, cy), h

    def _build_hierarchy(self) -> None:
        min_x = min(p.x for p in self.particles)
        max_x = max(p.x for p in self.particles)
        min_y = min(p.y for p in self.particles)
        max_y = max(p.y for p in self.particles)
        span = max(max_x - min_x, max_y - min_y, 1e-6)
        pad = 0.01 * span
        self.x0 = min_x - pad
        self.y0 = min_y - pad
        self.domain_size = span + 2.0 * pad

        p_ord = self.order
        n_grid = 1 << self.depth
        leaf_map = self.levels[self.depth]
        for idx, pt in enumerate(self.particles):
            ix = min(n_grid - 1, max(0, int((pt.x - self.x0) / self.domain_size * n_grid)))
            iy = min(n_grid - 1, max(0, int((pt.y - self.y0) / self.domain_size * n_grid)))
            key = (ix, iy)
            if key not in leaf_map:
                c, h = self._box_center(self.depth, ix, iy)
                leaf_map[key] = _FMMBox(
                    level=self.depth,
                    ix=ix,
                    iy=iy,
                    center=c,
                    size=h,
                    multipole=[0j] * (p_ord + 1),
                    local=[0j] * (p_ord + 1),
                )
            leaf_map[key].particle_indices.append(idx)

        # Propagate non-empty boxes upward to level 0
        for lvl in range(self.depth, 0, -1):
            parent_map = self.levels[lvl - 1]
            for (ix, iy) in self.levels[lvl]:
                pix, piy = ix >> 1, iy >> 1
                pkey = (pix, piy)
                if pkey not in parent_map:
                    c, h = self._box_center(lvl - 1, pix, piy)
                    parent_map[pkey] = _FMMBox(
                        level=lvl - 1,
                        ix=pix,
                        iy=piy,
                        center=c,
                        size=h,
                        multipole=[0j] * (p_ord + 1),
                        local=[0j] * (p_ord + 1),
                    )

    def _p2m(self) -> None:
        """Form multipole moments a_0, ..., a_p on all non-empty leaf boxes."""
        p_ord = self.order
        for box in self.levels[self.depth].values():
            a = [0j] * (p_ord + 1)
            z0 = box.center
            for idx in box.particle_indices:
                pt = self.particles[idx]
                q = pt.q
                dz = complex(pt.x, pt.y) - z0
                a[0] += q
                dz_pow = dz
                for k in range(1, p_ord + 1):
                    a[k] -= (q * dz_pow) / k
                    dz_pow *= dz
            box.multipole = a

    def _m2m(self) -> None:
        """Upward pass: translate child multipole expansions to parents."""
        p_ord = self.order
        comb = self._comb
        for lvl in range(self.depth, 1, -1):
            child_map = self.levels[lvl]
            parent_map = self.levels[lvl - 1]
            for (ix, iy), child in child_map.items():
                parent = parent_map[(ix >> 1, iy >> 1)]
                delta = child.center - parent.center
                a = child.multipole
                b = parent.multipole
                b[0] += a[0]
                # Precompute powers of delta: delta_pow[m] = delta^m
                delta_pow = [1.0 + 0j] * (p_ord + 1)
                for m in range(1, p_ord + 1):
                    delta_pow[m] = delta_pow[m - 1] * delta
                for l_idx in range(1, p_ord + 1):
                    acc = -(a[0] * delta_pow[l_idx]) / l_idx
                    for k in range(1, l_idx + 1):
                        acc += comb[l_idx - 1][k - 1] * a[k] * delta_pow[l_idx - k]
                    b[l_idx] += acc

    def _m2l(self) -> None:
        """Interaction-list pass: convert well-separated multipoles into local expansions."""
        p_ord = self.order
        comb = self._comb
        for lvl in range(2, self.depth + 1):
            lvl_map = self.levels[lvl]
            for (ix, iy), target in lvl_map.items():
                pix, piy = ix >> 1, iy >> 1
                z_l = target.center
                c_loc = target.local
                # Iterate over children of parent's colleagues (6x6 grid around parent)
                for dpx in (-1, 0, 1):
                    for dpy in (-1, 0, 1):
                        npix, npiy = pix + dpx, piy + dpy
                        for cx in (2 * npix, 2 * npix + 1):
                            for cy in (2 * npiy, 2 * npiy + 1):
                                if abs(cx - ix) <= 1 and abs(cy - iy) <= 1:
                                    continue  # colleague (near field)
                                src = lvl_map.get((cx, cy))
                                if src is None:
                                    continue
                                delta = z_l - src.center  # z_L - z_0
                                inv_delta = 1.0 / delta
                                a = src.multipole
                                # Precompute inv_delta^m for m = 0 .. 2*p_ord
                                inv_pow = [1.0 + 0j] * (2 * p_ord + 1)
                                for m in range(1, 2 * p_ord + 1):
                                    inv_pow[m] = inv_pow[m - 1] * inv_delta

                                # c_0 += a_0 * ln(z_L - z_0) + sum_{k=1}^p a_k / delta^k
                                c_loc[0] += a[0] * complex(math.log(abs(delta)), math.atan2(delta.imag, delta.real))
                                for k in range(1, p_ord + 1):
                                    c_loc[0] += a[k] * inv_pow[k]

                                # c_l for l >= 1:
                                #   (-1)^(l-1) * a_0 / (l * delta^l)
                                # + (-1)^l * sum_{k=1}^p comb(k+l-1, l) * a_k / delta^(k+l)
                                sign = -1.0  # (-1)^l for l=1
                                for l_idx in range(1, p_ord + 1):
                                    term_0 = (-sign) * a[0] * inv_pow[l_idx] / l_idx
                                    acc_k = 0j
                                    for k in range(1, p_ord + 1):
                                        acc_k += comb[k + l_idx - 1][l_idx] * a[k] * inv_pow[k + l_idx]
                                    c_loc[l_idx] += term_0 + sign * acc_k
                                    sign = -sign

    def _l2l(self) -> None:
        """Downward pass: shift parent local expansions to child centers."""
        p_ord = self.order
        comb = self._comb
        for lvl in range(2, self.depth):
            parent_map = self.levels[lvl]
            child_map = self.levels[lvl + 1]
            for (ix, iy), child in child_map.items():
                parent = parent_map[(ix >> 1, iy >> 1)]
                delta_c = child.center - parent.center
                c_par = parent.local
                d_loc = child.local
                delta_pow = [1.0 + 0j] * (p_ord + 1)
                for m in range(1, p_ord + 1):
                    delta_pow[m] = delta_pow[m - 1] * delta_c
                for l_idx in range(p_ord + 1):
                    acc = 0j
                    for k in range(l_idx, p_ord + 1):
                        acc += comb[k][l_idx] * c_par[k] * delta_pow[k - l_idx]
                    d_loc[l_idx] += acc

    def evaluate(
        self,
        softening: float = 0.0,
    ) -> Tuple[List[float], List[Tuple[float, float]]]:
        """
        Execute full FMM pipeline (P2M -> M2M -> M2L -> L2L -> L2P + P2P near field).
        Returns (potentials, forces) matching `direct_nbody_2d`.
        """
        n = len(self.particles)
        potentials = [0.0] * n
        forces: List[Tuple[float, float]] = [(0.0, 0.0)] * n
        if n == 0:
            return potentials, forces

        # Reset expansions in case evaluate() is called multiple times
        p_ord = self.order
        for lvl_map in self.levels:
            for box in lvl_map.values():
                box.multipole = [0j] * (p_ord + 1)
                box.local = [0j] * (p_ord + 1)

        self._p2m()
        self._m2m()
        self._m2l()
        self._l2l()

        eps2 = softening * softening
        leaf_map = self.levels[self.depth]
        for (ix, iy), box in leaf_map.items():
            # Gather colleague particle indices (including self box)
            near_indices: List[int] = []
            for dx_b in (-1, 0, 1):
                for dy_b in (-1, 0, 1):
                    col = leaf_map.get((ix + dx_b, iy + dy_b))
                    if col is not None:
                        near_indices.extend(col.particle_indices)

            d_loc = box.local
            z_c = box.center
            for i in box.particle_indices:
                pt_i = self.particles[i]
                dz = complex(pt_i.x, pt_i.y) - z_c

                # Far-field evaluation via Horner's method for Phi_c and Phi_c'
                val = 0j
                deriv = 0j
                for l_idx in range(p_ord, -1, -1):
                    val = val * dz + d_loc[l_idx]
                    if l_idx >= 1:
                        deriv = deriv * dz + l_idx * d_loc[l_idx]

                phi = val.real
                fx = deriv.real
                fy = -deriv.imag

                # Near-field direct evaluation (P2P)
                for j in near_indices:
                    if j == i:
                        continue
                    dx = pt_i.x - self.particles[j].x
                    dy = pt_i.y - self.particles[j].y
                    r2 = dx * dx + dy * dy + eps2
                    if r2 <= 0.0:
                        continue
                    qj = self.particles[j].q
                    phi += 0.5 * qj * math.log(r2)
                    inv_r2 = qj / r2
                    fx += dx * inv_r2
                    fy += dy * inv_r2

                potentials[i] = phi
                forces[i] = (fx, fy)
        return potentials, forces


# =============================================================================
# 2. SPARSE MATRIX ALGEBRA & POISSON / SDD LAPLACIAN BUILDERS
# =============================================================================


class SparseMatrix:
    """Pure-Python row-oriented sparse matrix using list of {col: val} dicts."""

    def __init__(self, n_rows: int, n_cols: int, rows: Optional[List[Dict[int, float]]] = None) -> None:
        self.n_rows = n_rows
        self.n_cols = n_cols
        if rows is None:
            self.rows: List[Dict[int, float]] = [{} for _ in range(n_rows)]
        else:
            self.rows = rows

    def set_entry(self, i: int, j: int, val: float) -> None:
        if val == 0.0:
            self.rows[i].pop(j, None)
        else:
            self.rows[i][j] = float(val)

    def add_entry(self, i: int, j: int, val: float) -> None:
        if val == 0.0:
            return
        nv = self.rows[i].get(j, 0.0) + val
        if abs(nv) < 1e-16:
            self.rows[i].pop(j, None)
        else:
            self.rows[i][j] = nv

    def get(self, i: int, j: int) -> float:
        return self.rows[i].get(j, 0.0)

    def nnz(self) -> int:
        return sum(len(r) for r in self.rows)

    def diagonal(self) -> List[float]:
        return [self.rows[i].get(i, 0.0) for i in range(min(self.n_rows, self.n_cols))]

    def matvec(self, x: Sequence[float]) -> List[float]:
        return [sum(v * x[j] for j, v in row.items()) for row in self.rows]

    def residual(self, b: Sequence[float], x: Sequence[float]) -> List[float]:
        return [b[i] - sum(v * x[j] for j, v in self.rows[i].items()) for i in range(self.n_rows)]

    def energy_norm(self, x: Sequence[float]) -> float:
        ax = self.matvec(x)
        val = sum(xi * axi for xi, axi in zip(x, ax))
        return math.sqrt(max(0.0, val))

    def transpose(self) -> "SparseMatrix":
        t_rows: List[Dict[int, float]] = [{} for _ in range(self.n_cols)]
        for i, row in enumerate(self.rows):
            for j, v in row.items():
                t_rows[j][i] = v
        return SparseMatrix(self.n_cols, self.n_rows, t_rows)

    def matmul(self, other: "SparseMatrix") -> "SparseMatrix":
        if self.n_cols != other.n_rows:
            raise ValueError("Incompatible dimensions for sparse matrix multiplication.")
        out_rows: List[Dict[int, float]] = [{} for _ in range(self.n_rows)]
        for i, row_a in enumerate(self.rows):
            acc: Dict[int, float] = {}
            for k, aik in row_a.items():
                for j, bkj in other.rows[k].items():
                    acc[j] = acc.get(j, 0.0) + aik * bkj
            out_rows[i] = {j: v for j, v in acc.items() if abs(v) > 1e-15}
        return SparseMatrix(self.n_rows, other.n_cols, out_rows)

    def to_dense(self) -> List[List[float]]:
        mat = [[0.0] * self.n_cols for _ in range(self.n_rows)]
        for i, row in enumerate(self.rows):
            for j, v in row.items():
                mat[i][j] = v
        return mat

    @classmethod
    def from_dense(cls, mat: Sequence[Sequence[float]], tol: float = 1e-15) -> "SparseMatrix":
        n_rows = len(mat)
        n_cols = len(mat[0]) if n_rows > 0 else 0
        rows: List[Dict[int, float]] = []
        for r in mat:
            rows.append({j: float(v) for j, v in enumerate(r) if abs(v) > tol})
        return cls(n_rows, n_cols, rows)


def solve_dense_linear(A: Sequence[Sequence[float]], b: Sequence[float]) -> List[float]:
    """Gaussian elimination with partial pivoting for small dense systems."""
    n = len(b)
    if n == 0:
        return []
    aug = [list(map(float, A[i])) + [float(b[i])] for i in range(n)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(aug[r][col]))
        if abs(aug[piv][col]) < 1e-15:
            raise ValueError("Singular matrix encountered in dense coarse solver.")
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        diag = aug[col][col]
        for r in range(col + 1, n):
            factor = aug[r][col] / diag
            if factor != 0.0:
                for c in range(col, n + 1):
                    aug[r][c] -= factor * aug[col][c]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = aug[i][n] - sum(aug[i][j] * x[j] for j in range(i + 1, n))
        x[i] = s / aug[i][i]
    return x


def poisson_1d_matrix(n: int, scale_by_inv_h2: bool = True) -> SparseMatrix:
    """1D Dirichlet Poisson tridiagonal SPD matrix on n interior points."""
    h = 1.0 / (n + 1)
    scale = (1.0 / (h * h)) if scale_by_inv_h2 else 1.0
    mat = SparseMatrix(n, n)
    for i in range(n):
        mat.set_entry(i, i, 2.0 * scale)
        if i > 0:
            mat.set_entry(i, i - 1, -1.0 * scale)
        if i + 1 < n:
            mat.set_entry(i, i + 1, -1.0 * scale)
    return mat


def dirichlet_laplacian_2d(nx: int, ny: Optional[int] = None, scale_by_inv_h2: bool = True) -> SparseMatrix:
    """
    2D 5-point Dirichlet Poisson / grounded grid Laplacian on nx * ny interior vertices.
    Strictly Symmetric Positive Definite (SDDM) with O(nx^2) condition number.
    """
    if ny is None:
        ny = nx
    n = nx * ny
    h = 1.0 / (max(nx, ny) + 1)
    scale = (1.0 / (h * h)) if scale_by_inv_h2 else 1.0
    mat = SparseMatrix(n, n)
    for r in range(ny):
        for c in range(nx):
            idx = r * nx + c
            mat.set_entry(idx, idx, 4.0 * scale)
            if c > 0:
                mat.set_entry(idx, idx - 1, -1.0 * scale)
            if c + 1 < nx:
                mat.set_entry(idx, idx + 1, -1.0 * scale)
            if r > 0:
                mat.set_entry(idx, idx - nx, -1.0 * scale)
            if r + 1 < ny:
                mat.set_entry(idx, idx + nx, -1.0 * scale)
    return mat


def random_sdd_laplacian(
    n: int,
    extra_edges: int = 0,
    ground_weight: float = 0.0,
    seed: int = 42,
) -> SparseMatrix:
    """
    Build a connected weighted graph Laplacian (SDD) plus optional diagonal grounding
    `ground_weight > 0` to yield a strictly SPD SDDM matrix.
    """
    rng = random.Random(seed)
    mat = SparseMatrix(n, n)
    edges: set[Tuple[int, int]] = set()

    def add_edge(u: int, v: int, w: float) -> None:
        if u == v:
            return
        a, b = (u, v) if u < v else (v, u)
        if (a, b) in edges:
            return
        edges.add((a, b))
        mat.add_entry(a, a, w)
        mat.add_entry(b, b, w)
        mat.add_entry(a, b, -w)
        mat.add_entry(b, a, -w)

    # Spanning tree for guaranteed connectivity
    for i in range(1, n):
        parent = rng.randrange(0, i)
        add_edge(parent, i, rng.uniform(0.5, 5.0))

    # Extra random chords
    attempts = 0
    target_edges = len(edges) + extra_edges
    while len(edges) < target_edges and attempts < 10 * (extra_edges + n):
        attempts += 1
        u = rng.randrange(0, n)
        v = rng.randrange(0, n)
        if u != v:
            add_edge(u, v, rng.uniform(0.2, 4.0))

    if ground_weight > 0.0:
        for i in range(n):
            mat.add_entry(i, i, ground_weight)
    return mat


# =============================================================================
# 3. GEOMETRIC MULTIGRID (1D & 2D MATRIX-FREE POISSON V-CYCLE)
# =============================================================================


def _smooth_1d_jacobi(u: List[float], f: Sequence[float], h: float, steps: int, omega: float = 2.0 / 3.0) -> None:
    n = len(u)
    h2 = h * h
    for _ in range(steps):
        u_new = list(u)
        for i in range(n):
            left = u[i - 1] if i > 0 else 0.0
            right = u[i + 1] if i + 1 < n else 0.0
            gs_target = 0.5 * (h2 * f[i] + left + right)
            u_new[i] = (1.0 - omega) * u[i] + omega * gs_target
        u[:] = u_new


def _residual_1d(u: Sequence[float], f: Sequence[float], h: float) -> List[float]:
    n = len(u)
    inv_h2 = 1.0 / (h * h)
    res = [0.0] * n
    for i in range(n):
        left = u[i - 1] if i > 0 else 0.0
        right = u[i + 1] if i + 1 < n else 0.0
        au = (2.0 * u[i] - left - right) * inv_h2
        res[i] = f[i] - au
    return res


def geometric_multigrid_vcycle_1d(
    u: List[float],
    f: Sequence[float],
    pre_steps: int = 2,
    post_steps: int = 2,
) -> List[float]:
    """
    Matrix-free 1D Geometric Multigrid V-cycle for -u'' = f on (0,1), u(0)=u(1)=0.
    Requires n = 2^L - 1 interior grid points.
    """
    n = len(u)
    h = 1.0 / (n + 1)
    if n <= 1:
        if n == 1:
            u[0] = 0.5 * (h * h) * f[0]
        return u
    if (n + 1) & n != 0:
        raise ValueError(f"1D GMG requires n = 2^L - 1, got n={n}.")

    _smooth_1d_jacobi(u, f, h, pre_steps)
    res = _residual_1d(u, f, h)

    # Full-weighting restriction onto coarse grid of size nc = (n - 1) // 2
    nc = (n - 1) // 2
    res_c = [0.25 * (res[2 * ic] + 2.0 * res[2 * ic + 1] + res[2 * ic + 2]) for ic in range(nc)]

    err_c = [0.0] * nc
    geometric_multigrid_vcycle_1d(err_c, res_c, pre_steps=pre_steps, post_steps=post_steps)

    # Linear prolongation & coarse-grid correction
    for ic in range(nc):
        u[2 * ic + 1] += err_c[ic]
    for i_even in range(0, n, 2):
        left_c = err_c[(i_even // 2) - 1] if i_even > 0 else 0.0
        right_c = err_c[i_even // 2] if (i_even // 2) < nc else 0.0
        u[i_even] += 0.5 * (left_c + right_c)

    _smooth_1d_jacobi(u, f, h, post_steps)
    return u


def _smooth_2d_rbgs(u: List[float], f: Sequence[float], n: int, h: float, steps: int, reverse: bool = False) -> None:
    """In-place 2D Red-Black Gauss-Seidel smoother for n x n interior Poisson grid."""
    h2 = h * h
    colors = (1, 0) if reverse else (0, 1)
    for _ in range(steps):
        for parity in colors:
            for r in range(n):
                row_off = r * n
                start_c = (parity ^ (r & 1))
                for c in range(start_c, n, 2):
                    idx = row_off + c
                    up = u[idx - n] if r > 0 else 0.0
                    down = u[idx + n] if r + 1 < n else 0.0
                    left = u[idx - 1] if c > 0 else 0.0
                    right = u[idx + 1] if c + 1 < n else 0.0
                    u[idx] = 0.25 * (h2 * f[idx] + up + down + left + right)


def _smooth_2d_jacobi(u: List[float], f: Sequence[float], n: int, h: float, steps: int, omega: float = 0.8) -> None:
    """Damped Jacobi smoother (optimal 2D damping factor omega = 4/5)."""
    h2 = h * h
    for _ in range(steps):
        u_new = list(u)
        for r in range(n):
            row_off = r * n
            for c in range(n):
                idx = row_off + c
                up = u[idx - n] if r > 0 else 0.0
                down = u[idx + n] if r + 1 < n else 0.0
                left = u[idx - 1] if c > 0 else 0.0
                right = u[idx + 1] if c + 1 < n else 0.0
                gs = 0.25 * (h2 * f[idx] + up + down + left + right)
                u_new[idx] = (1.0 - omega) * u[idx] + omega * gs
        u[:] = u_new


def _residual_2d(u: Sequence[float], f: Sequence[float], n: int, h: float) -> List[float]:
    inv_h2 = 1.0 / (h * h)
    res = [0.0] * (n * n)
    for r in range(n):
        row_off = r * n
        for c in range(n):
            idx = row_off + c
            up = u[idx - n] if r > 0 else 0.0
            down = u[idx + n] if r + 1 < n else 0.0
            left = u[idx - 1] if c > 0 else 0.0
            right = u[idx + 1] if c + 1 < n else 0.0
            au = (4.0 * u[idx] - up - down - left - right) * inv_h2
            res[idx] = f[idx] - au
    return res


def geometric_multigrid_vcycle_2d(
    u: List[float],
    f: Sequence[float],
    n: int,
    pre_steps: int = 2,
    post_steps: int = 2,
    smoother: str = "rbgs",
) -> List[float]:
    """
    Matrix-free 2D Geometric Multigrid V-cycle for -Delta u = f on (0,1)^2.
    Requires n = 2^L - 1 interior points per axis (len(u) == n * n).
    When smoother="rbgs", uses Red->Black pre-smoothing and Black->Red post-smoothing
    so the resulting V-cycle operator is symmetric positive definite for PCG.
    """
    h = 1.0 / (n + 1)
    if n <= 1:
        if n == 1:
            u[0] = 0.25 * (h * h) * f[0]
        return u
    if (n + 1) & n != 0:
        raise ValueError(f"2D GMG requires n = 2^L - 1 per side, got n={n}.")

    if smoother == "rbgs":
        _smooth_2d_rbgs(u, f, n, h, pre_steps, reverse=False)
    elif smoother == "jacobi":
        _smooth_2d_jacobi(u, f, n, h, pre_steps)
    else:
        raise ValueError(f"Unknown smoother '{smoother}'.")

    res = _residual_2d(u, f, n, h)
    nc = (n - 1) // 2
    res_c = [0.0] * (nc * nc)

    # 2D Full-Weighting Restriction (9-point stencil / 16)
    for rc in range(nc):
        rf = 2 * rc + 1
        for cc in range(nc):
            cf = 2 * cc + 1
            c_idx = rc * nc + cc
            f_idx = rf * n + cf
            center = 4.0 * res[f_idx]
            cardinal = 2.0 * (res[f_idx - 1] + res[f_idx + 1] + res[f_idx - n] + res[f_idx + n])
            diag = (
                res[f_idx - n - 1]
                + res[f_idx - n + 1]
                + res[f_idx + n - 1]
                + res[f_idx + n + 1]
            )
            res_c[c_idx] = (center + cardinal + diag) / 16.0

    err_c = [0.0] * (nc * nc)
    geometric_multigrid_vcycle_2d(err_c, res_c, nc, pre_steps=pre_steps, post_steps=post_steps, smoother=smoother)

    # 2D Bilinear Prolongation & Correction
    for rc in range(nc):
        rf = 2 * rc + 1
        for cc in range(nc):
            cf = 2 * cc + 1
            val = err_c[rc * nc + cc]
            # Coincident fine point
            u[rf * n + cf] += val
            # Cardinal half-weight neighbors
            u[rf * n + (cf - 1)] += 0.5 * val
            u[rf * n + (cf + 1)] += 0.5 * val
            u[(rf - 1) * n + cf] += 0.5 * val
            u[(rf + 1) * n + cf] += 0.5 * val
            # Diagonal quarter-weight neighbors
            u[(rf - 1) * n + (cf - 1)] += 0.25 * val
            u[(rf - 1) * n + (cf + 1)] += 0.25 * val
            u[(rf + 1) * n + (cf - 1)] += 0.25 * val
            u[(rf + 1) * n + (cf + 1)] += 0.25 * val

    if smoother == "rbgs":
        _smooth_2d_rbgs(u, f, n, h, post_steps, reverse=True)
    else:
        _smooth_2d_jacobi(u, f, n, h, post_steps)
    return u


def solve_poisson_2d_gmg(
    f: Sequence[float],
    n: int,
    tol: float = 1e-10,
    max_cycles: int = 50,
    smoother: str = "rbgs",
) -> Tuple[List[float], List[float], int]:
    """Solve 2D Poisson via Geometric Multigrid V-cycles until relative residual <= tol."""
    u = [0.0] * (n * n)
    h = 1.0 / (n + 1)
    f_norm = math.sqrt(sum(v * v for v in f))
    if f_norm == 0.0:
        return u, [0.0], 0
    rel_hist: List[float] = []
    for cyc in range(1, max_cycles + 1):
        geometric_multigrid_vcycle_2d(u, f, n, pre_steps=2, post_steps=2, smoother=smoother)
        res = _residual_2d(u, f, n, h)
        rel = math.sqrt(sum(r * r for r in res)) / f_norm
        rel_hist.append(rel)
        if rel <= tol:
            return u, rel_hist, cyc
    return u, rel_hist, max_cycles


# =============================================================================
# 4. ALGEBRAIC MULTIGRID (RUGE-STUBEN 1987) & XU-ZIKATANOV (XZ) CONVERGENCE
# =============================================================================


def _gauss_seidel_step(A: SparseMatrix, x: List[float], b: Sequence[float], reverse: bool = False) -> None:
    """One forward (or backward) Gauss-Seidel sweep on A x = b."""
    n = A.n_rows
    order = range(n - 1, -1, -1) if reverse else range(n)
    for i in order:
        row = A.rows[i]
        aii = row.get(i, 0.0)
        if abs(aii) < 1e-15:
            continue
        sigma = 0.0
        for j, aij in row.items():
            if j != i:
                sigma += aij * x[j]
        x[i] = (b[i] - sigma) / aii


def ruge_stuben_strength(A: SparseMatrix, theta: float = 0.25) -> Tuple[List[List[int]], List[List[int]]]:
    """
    Compute Ruge-Stuben (1987) strong-dependence sets S_i and transpose S_i^T:
      j in S_i  iff  -A_{ij} >= theta * max_{k != i} (-A_{ik})  (with fallback to |A_{ij}| if no negative off-diag).
    """
    n = A.n_rows
    S: List[List[int]] = [[] for _ in range(n)]
    S_T: List[List[int]] = [[] for _ in range(n)]
    for i in range(n):
        row = A.rows[i]
        max_neg = 0.0
        for j, aij in row.items():
            if j != i and -aij > max_neg:
                max_neg = -aij
        if max_neg > 0.0:
            thresh = theta * max_neg
            for j, aij in row.items():
                if j != i and -aij >= thresh:
                    S[i].append(j)
                    S_T[j].append(i)
        else:
            max_abs = max((abs(aij) for j, aij in row.items() if j != i), default=0.0)
            if max_abs > 0.0:
                thresh = theta * max_abs
                for j, aij in row.items():
                    if j != i and abs(aij) >= thresh:
                        S[i].append(j)
                        S_T[j].append(i)
    return S, S_T


def ruge_stuben_cf_splitting(A: SparseMatrix, theta: float = 0.25) -> Tuple[List[int], List[int], List[List[int]]]:
    """
    Two-pass Ruge-Stuben C/F splitting.
    Returns (coarse_indices, fine_indices, strong_sets S).
    """
    n = A.n_rows
    S, S_T = ruge_stuben_strength(A, theta=theta)
    # state: 0 = undecided, 1 = C, -1 = F
    state = [0] * n
    lam = [len(S_T[i]) for i in range(n)]
    undecided_count = n

    # Pass 1: greedy maximal independent set selection weighted by lambda_i
    while undecided_count > 0:
        best_i = -1
        best_lam = -1
        for i in range(n):
            if state[i] == 0 and lam[i] > best_lam:
                best_lam = lam[i]
                best_i = i
        if best_i == -1:
            break
        state[best_i] = 1  # Mark C
        undecided_count -= 1

        newly_f: List[int] = []
        for j in S_T[best_i]:
            if state[j] == 0:
                state[j] = -1  # Mark F
                undecided_count -= 1
                newly_f.append(j)
        for j in newly_f:
            for k in S[j]:
                if state[k] == 0:
                    lam[k] += 1
        for k in S[best_i]:
            if state[k] == 0:
                lam[k] = max(0, lam[k] - 1)

    # Pass 2: ensure every strong F-F edge shares a common strong C-neighbor
    for i in range(n):
        if state[i] != -1:
            continue
        ci_set = {k for k in S[i] if state[k] == 1}
        need_promote: List[int] = []
        for j in S[i]:
            if state[j] == -1:
                cj_set = {k for k in S[j] if state[k] == 1}
                if not (ci_set & cj_set):
                    need_promote.append(j)
        if len(need_promote) >= 2:
            state[i] = 1
        elif len(need_promote) == 1:
            state[need_promote[0]] = 1

    coarse = [i for i in range(n) if state[i] == 1]
    fine = [i for i in range(n) if state[i] == -1]
    return coarse, fine, S


def ruge_stuben_interpolation(
    A: SparseMatrix,
    coarse: Sequence[int],
    S: Sequence[Sequence[int]],
) -> SparseMatrix:
    """
    Construct Ruge-Stuben classical direct/standard prolongation matrix P in R^{n x nc}.
    """
    n = A.n_rows
    nc = len(coarse)
    coarse_map: Dict[int, int] = {node: c_idx for c_idx, node in enumerate(coarse)}
    strong_sets = [set(s_i) for s_i in S]

    P = SparseMatrix(n, nc)
    for i in range(n):
        if i in coarse_map:
            P.set_entry(i, coarse_map[i], 1.0)
            continue

        row = A.rows[i]
        aii = row.get(i, 0.0)
        c_i = [j for j in S[i] if j in coarse_map]
        if not c_i:
            # Fallback if an isolated F-node has no strong C-neighbor: use any C-neighbor
            c_i = [j for j in row if j != i and j in coarse_map]
        if not c_i:
            continue
        c_i_set = set(c_i)
        d_s = [m for m in S[i] if m not in coarse_map and m != i]
        d_w_sum = sum(aij for j, aij in row.items() if j != i and j not in strong_sets[i] and j not in c_i_set)

        denom_i = aii + d_w_sum
        # Distribute strong F-F couplings m in D_i^s onto C_i
        extra_c: Dict[int, float] = {j: 0.0 for j in c_i}
        for m in d_s:
            aim = row.get(m, 0.0)
            row_m = A.rows[m]
            sum_amk = sum(row_m.get(k, 0.0) for k in c_i)
            if abs(sum_amk) > 1e-15:
                for j in c_i:
                    amj = row_m.get(j, 0.0)
                    if amj != 0.0:
                        extra_c[j] += aim * amj / sum_amk
            else:
                denom_i += aim

        if abs(denom_i) < 1e-15:
            denom_i = aii if abs(aii) > 1e-15 else 1.0

        for j in c_i:
            w_ij = -(row.get(j, 0.0) + extra_c[j]) / denom_i
            if abs(w_ij) > 1e-15:
                P.set_entry(i, coarse_map[j], w_ij)
    return P


@dataclass
class _AMGLevel:
    A: SparseMatrix
    P: Optional[SparseMatrix] = None
    R: Optional[SparseMatrix] = None


class AlgebraicMultigrid:
    """
    Ruge-Stuben Algebraic Multigrid (AMG) V-cycle solver with Galerkin coarsening A_c = P^T A P.
    Supports standalone solving and symmetric positive-definite preconditioning for PCG.
    """

    def __init__(
        self,
        A: SparseMatrix,
        theta: float = 0.25,
        max_coarse_size: int = 12,
        max_levels: int = 15,
        pre_steps: int = 1,
        post_steps: int = 1,
    ) -> None:
        self.theta = theta
        self.max_coarse_size = max_coarse_size
        self.max_levels = max_levels
        self.pre_steps = pre_steps
        self.post_steps = post_steps
        self.levels: List[_AMGLevel] = []
        self._build_hierarchy(A)
        self.coarsest_dense = self.levels[-1].A.to_dense()

    def _build_hierarchy(self, A: SparseMatrix) -> None:
        curr = A
        for _ in range(self.max_levels):
            if curr.n_rows <= self.max_coarse_size:
                self.levels.append(_AMGLevel(A=curr))
                return
            coarse, _, S = ruge_stuben_cf_splitting(curr, theta=self.theta)
            if len(coarse) == 0 or len(coarse) >= curr.n_rows:
                self.levels.append(_AMGLevel(A=curr))
                return
            P = ruge_stuben_interpolation(curr, coarse, S)
            R = P.transpose()
            A_c = R.matmul(curr).matmul(P)
            self.levels.append(_AMGLevel(A=curr, P=P, R=R))
            curr = A_c
        self.levels.append(_AMGLevel(A=curr))

    def vcycle(self, b: Sequence[float], x0: Optional[List[float]] = None, lvl: int = 0) -> List[float]:
        """Execute one symmetric AMG V-cycle (forward GS pre-smooth, backward GS post-smooth)."""
        level = self.levels[lvl]
        n = level.A.n_rows
        x = [0.0] * n if x0 is None else list(x0)

        if lvl == len(self.levels) - 1 or level.P is None or level.R is None:
            return solve_dense_linear(self.coarsest_dense, b)

        for _ in range(self.pre_steps):
            _gauss_seidel_step(level.A, x, b, reverse=False)

        res = level.A.residual(b, x)
        res_c = level.R.matvec(res)
        err_c = self.vcycle(res_c, x0=None, lvl=lvl + 1)
        corr = level.P.matvec(err_c)
        for i in range(n):
            x[i] += corr[i]

        for _ in range(self.post_steps):
            _gauss_seidel_step(level.A, x, b, reverse=True)
        return x

    def solve(
        self,
        b: Sequence[float],
        tol: float = 1e-10,
        max_cycles: int = 50,
    ) -> Tuple[List[float], List[float], int]:
        """Solve A x = b via repeated AMG V-cycles."""
        x = [0.0] * self.levels[0].A.n_rows
        b_norm = math.sqrt(sum(v * v for v in b))
        if b_norm == 0.0:
            return x, [0.0], 0
        A0 = self.levels[0].A
        rel_hist: List[float] = []
        for cyc in range(1, max_cycles + 1):
            x = self.vcycle(b, x0=x, lvl=0)
            res = A0.residual(b, x)
            rel = math.sqrt(sum(r * r for r in res)) / b_norm
            rel_hist.append(rel)
            if rel <= tol:
                return x, rel_hist, cyc
        return x, rel_hist, max_cycles


def _mat_mul_dense(M1: Sequence[Sequence[float]], M2: Sequence[Sequence[float]]) -> List[List[float]]:
    r1, c1 = len(M1), len(M1[0])
    c2 = len(M2[0])
    out = [[0.0] * c2 for _ in range(r1)]
    for i in range(r1):
        for k in range(c1):
            m1ik = M1[i][k]
            if m1ik == 0.0:
                continue
            for j in range(c2):
                out[i][j] += m1ik * M2[k][j]
    return out


def _dense_inverse(M: Sequence[Sequence[float]]) -> List[List[float]]:
    n = len(M)
    inv_cols = []
    for j in range(n):
        ej = [1.0 if i == j else 0.0 for i in range(n)]
        inv_cols.append(solve_dense_linear(M, ej))
    return [[inv_cols[j][i] for j in range(n)] for i in range(n)]


def verify_xz_two_grid_identity(A: SparseMatrix, P: SparseMatrix) -> Tuple[float, float, float]:
    """
    Numerically compute and verify the Xu-Zikatanov (2017) exact energy-norm convergence
    identity for a symmetric two-grid method with forward/backward Gauss-Seidel smoothing
    and exact Galerkin coarse-grid correction A_c = P^T A P:

      E_TG = (I - R_gs^T A) (I - P A_c^{-1} P^T A) (I - R_gs A)
      ||E_TG||_A^2 = 1 - 1 / K_XZ,

    Verify the exact Xu-Zikatanov (2002/2017) / Falgout-Vassilevski (2004) two-grid
    energy-norm convergence identity:
        ||(I - Pi_P)(I - R_gs A)||_A^2 = 1 - 1 / K_XZ,
    where R_gs = (D + L)^{-1}, M_sym = (D + L) D^{-1} (D + L)^T = R_sym^{-1} is the
    symmetrized Gauss-Seidel matrix, and
        K_XZ = max_{v != 0} min_{w_c} ||v - P w_c||_{M_sym}^2 / ||v||_A^2.
    Verified on small SPD matrices via power iteration in the A-inner product.
    Returns (e_tg_norm_sq, xz_predicted_norm_sq, c0_xz).
    """
    n = A.n_rows
    A_dense = A.to_dense()
    P_dense = P.to_dense()
    PT_dense = P.transpose().to_dense()
    Ac_dense = P.transpose().matmul(A).matmul(P).to_dense()
    Ac_inv = _dense_inverse(Ac_dense)

    # Coarse projector Pi_P = P Ac^{-1} P^T A
    P_Acinv_PT = _mat_mul_dense(_mat_mul_dense(P_dense, Ac_inv), PT_dense)
    Pi_P = _mat_mul_dense(P_Acinv_PT, A_dense)
    I_minus_PiP = [[(1.0 if i == j else 0.0) - Pi_P[i][j] for j in range(n)] for i in range(n)]

    # Lower triangular (D + L) and diagonal D of A
    DL = [[A_dense[i][j] if j <= i else 0.0 for j in range(n)] for i in range(n)]
    DL_T = [[DL[j][i] for j in range(n)] for i in range(n)]
    D_inv = [[(1.0 / A_dense[i][i]) if i == j else 0.0 for j in range(n)] for i in range(n)]
    R_gs = _dense_inverse(DL)
    # Forward GS error propagator G_gs = I - R_gs A
    Rgs_A = _mat_mul_dense(R_gs, A_dense)
    G_gs = [[(1.0 if i == j else 0.0) - Rgs_A[i][j] for j in range(n)] for i in range(n)]

    # Two-grid error operator E_tg = (I - Pi_P) G_gs  (and its A-adjoint product E_tg^* E_tg in A-norm)
    E_tg = _mat_mul_dense(I_minus_PiP, G_gs)

    # Power iteration for max Rayleigh quotient (E_tg x)^T A (E_tg x) / (x^T A x)
    # Using generalized matrix A^{-1} E_tg^T A E_tg
    A_inv = _dense_inverse(A_dense)
    Etg_T = [[E_tg[j][i] for j in range(n)] for i in range(n)]
    M_err = _mat_mul_dense(A_inv, _mat_mul_dense(Etg_T, _mat_mul_dense(A_dense, E_tg)))

    def spectral_radius(M: List[List[float]], iters: int = 800) -> float:
        v = [math.sin(i + 1.0) for i in range(n)]
        norm = math.sqrt(sum(vi * vi for vi in v))
        v = [vi / norm for vi in v]
        lam = 0.0
        for _ in range(iters):
            mv = [sum(M[i][j] * v[j] for j in range(n)) for i in range(n)]
            lam = sum(vi * mvi for vi, mvi in zip(v, mv))
            mnorm = math.sqrt(sum(mvi * mvi for mvi in mv))
            if mnorm < 1e-15:
                return 0.0
            v = [mvi / mnorm for mvi in mv]
        mv = [sum(M[i][j] * v[j] for j in range(n)) for i in range(n)]
        return sum(vi * mvi for vi, mvi in zip(v, mv))

    e_tg_norm_sq = max(0.0, min(1.0, spectral_radius(M_err)))

    # Symmetrized GS matrix M_sym = R_sym^{-1} = (D + L) D^{-1} (D + L)^T,
    # satisfying R_sym = R_gs + R_gs^T - R_gs^T A R_gs = (D + L^T)^{-1} D (D + L)^{-1}.
    # By Xu-Zikatanov (2017, Thm 4.2) / Falgout-Vassilevski (2004, Thm 3.1),
    #   ||(I - Pi_P)(I - R_gs A)||_A^2 = 1 - 1 / K_XZ,
    # where min_{w_c} ||v - P w_c||_{M_sym}^2 = v^T (M_sym - M_sym P (P^T M_sym P)^{-1} P^T M_sym) v.
    M_sym = _mat_mul_dense(_mat_mul_dense(DL, D_inv), DL_T)
    PtMsymP = _mat_mul_dense(_mat_mul_dense(PT_dense, M_sym), P_dense)
    PtMsymP_inv = _dense_inverse(PtMsymP)
    Msym_P = _mat_mul_dense(M_sym, P_dense)
    Pt_Msym = _mat_mul_dense(PT_dense, M_sym)
    Schur_Msym = _mat_mul_dense(_mat_mul_dense(Msym_P, PtMsymP_inv), Pt_Msym)
    Q_xz = [[M_sym[i][j] - Schur_Msym[i][j] for j in range(n)] for i in range(n)]
    M_xz = _mat_mul_dense(A_inv, Q_xz)
    c0_xz = max(1.0, spectral_radius(M_xz))
    xz_predicted = 1.0 - 1.0 / c0_xz
    return e_tg_norm_sq, xz_predicted, c0_xz


# =============================================================================
# 5. KRYLOV SUBSPACE SOLVERS: CG & PRECONDITIONED CONJUGATE GRADIENT (PCG)
# =============================================================================


def conjugate_gradient(
    A: SparseMatrix,
    b: Sequence[float],
    x0: Optional[Sequence[float]] = None,
    tol: float = 1e-10,
    max_iter: Optional[int] = None,
) -> Tuple[List[float], List[float], int]:
    """
    Standard unpreconditioned Conjugate Gradient (Hestenes & Stiefel 1952) for SPD A x = b.
    Returns (x, relative_residual_history, iterations).
    """
    n = A.n_rows
    if max_iter is None:
        max_iter = max(2 * n, 100)
    x = [0.0] * n if x0 is None else list(x0)
    b_norm = math.sqrt(sum(v * v for v in b))
    if b_norm == 0.0:
        return x, [0.0], 0

    r = A.residual(b, x)
    p = list(r)
    rr = sum(ri * ri for ri in r)
    rel = math.sqrt(rr) / b_norm
    hist = [rel]
    if rel <= tol:
        return x, hist, 0

    for it in range(1, max_iter + 1):
        Ap = A.matvec(p)
        pAp = sum(pi * api for pi, api in zip(p, Ap))
        if pAp <= 1e-30:
            return x, hist, it - 1
        alpha = rr / pAp
        for i in range(n):
            x[i] += alpha * p[i]
            r[i] -= alpha * Ap[i]
        rr_new = sum(ri * ri for ri in r)
        rel = math.sqrt(rr_new) / b_norm
        hist.append(rel)
        if rel <= tol:
            return x, hist, it
        beta = rr_new / rr
        for i in range(n):
            p[i] = r[i] + beta * p[i]
        rr = rr_new
    return x, hist, max_iter


def preconditioned_conjugate_gradient(
    A: SparseMatrix,
    b: Sequence[float],
    precond_fn: Callable[[Sequence[float]], List[float]],
    x0: Optional[Sequence[float]] = None,
    tol: float = 1e-10,
    max_iter: Optional[int] = None,
) -> Tuple[List[float], List[float], int]:
    """
    Preconditioned Conjugate Gradient (PCG) for SPD A x = b with SPD preconditioner M^{-1}
    implemented as `precond_fn(r) -> M^{-1} r`.
    Returns (x, relative_residual_history, iterations).
    """
    n = A.n_rows
    if max_iter is None:
        max_iter = max(2 * n, 100)
    x = [0.0] * n if x0 is None else list(x0)
    b_norm = math.sqrt(sum(v * v for v in b))
    if b_norm == 0.0:
        return x, [0.0], 0

    r = A.residual(b, x)
    rel = math.sqrt(sum(ri * ri for ri in r)) / b_norm
    hist = [rel]
    if rel <= tol:
        return x, hist, 0

    z = precond_fn(r)
    p = list(z)
    rz = sum(ri * zi for ri, zi in zip(r, z))

    for it in range(1, max_iter + 1):
        Ap = A.matvec(p)
        pAp = sum(pi * api for pi, api in zip(p, Ap))
        if pAp <= 1e-30:
            return x, hist, it - 1
        alpha = rz / pAp
        for i in range(n):
            x[i] += alpha * p[i]
            r[i] -= alpha * Ap[i]
        rel = math.sqrt(sum(ri * ri for ri in r)) / b_norm
        hist.append(rel)
        if rel <= tol:
            return x, hist, it
        z_new = precond_fn(r)
        rz_new = sum(ri * zi for ri, zi in zip(r, z_new))
        beta = rz_new / rz
        for i in range(n):
            p[i] = z_new[i] + beta * p[i]
        z = z_new
        rz = rz_new
    return x, hist, max_iter


def make_jacobi_preconditioner(A: SparseMatrix) -> Callable[[Sequence[float]], List[float]]:
    """Diagonal Jacobi SPD preconditioner D^{-1} r."""
    inv_diag = [1.0 / d if abs(d) > 1e-15 else 1.0 for d in A.diagonal()]

    def apply(r: Sequence[float]) -> List[float]:
        return [inv_diag[i] * r[i] for i in range(len(r))]

    return apply


def make_ssor_preconditioner(A: SparseMatrix, omega: float = 1.0) -> Callable[[Sequence[float]], List[float]]:
    """
    Symmetric Successive Over-Relaxation (SSOR) SPD preconditioner:
      One forward SOR sweep from x=0 followed by one backward SOR sweep.
    With omega = 1.0, reduces to Symmetric Gauss-Seidel (D+L) D^{-1} (D+U).
    """
    n = A.n_rows

    def apply(r: Sequence[float]) -> List[float]:
        x = [0.0] * n
        # Forward sweep
        for i in range(n):
            row = A.rows[i]
            aii = row.get(i, 1.0)
            sigma = sum(aij * x[j] for j, aij in row.items() if j != i)
            x[i] = (1.0 - omega) * x[i] + (omega / aii) * (r[i] - sigma)
        # Backward sweep
        for i in range(n - 1, -1, -1):
            row = A.rows[i]
            aii = row.get(i, 1.0)
            sigma = sum(aij * x[j] for j, aij in row.items() if j != i)
            x[i] = (1.0 - omega) * x[i] + (omega / aii) * (r[i] - sigma)
        return x

    return apply


def make_gmg_2d_preconditioner(n_side: int) -> Callable[[Sequence[float]], List[float]]:
    """Symmetric 2D Geometric Multigrid V-cycle preconditioner for n_side x n_side Poisson."""

    def apply(r: Sequence[float]) -> List[float]:
        u = [0.0] * (n_side * n_side)
        geometric_multigrid_vcycle_2d(u, r, n_side, pre_steps=2, post_steps=2, smoother="rbgs")
        return u

    return apply


def make_amg_preconditioner(amg: AlgebraicMultigrid) -> Callable[[Sequence[float]], List[float]]:
    """Symmetric AMG V-cycle preconditioner wrapping an AlgebraicMultigrid hierarchy."""

    def apply(r: Sequence[float]) -> List[float]:
        return amg.vcycle(r, x0=None, lvl=0)

    return apply


# =============================================================================
# SELF-VERIFICATION SUITE
# =============================================================================


def run_self_tests() -> None:
    rng = random.Random(2026)

    # 1. Barnes-Hut vs Direct 2D N-Body
    particles = [
        Particle2D(rng.uniform(0.0, 1.0), rng.uniform(0.0, 1.0), rng.uniform(0.5, 2.0))
        for _ in range(48)
    ]
    phi_ref, f_ref = direct_nbody_2d(particles, softening=1e-4)
    bh = BarnesHutQuadtree2D(particles)
    phi_coarse, f_coarse, ops_coarse = bh.evaluate(theta=0.7, softening=1e-4)
    phi_fine, f_fine, ops_fine = bh.evaluate(theta=0.2, softening=1e-4)

    def rel_l2_scalar(a: Sequence[float], b: Sequence[float]) -> float:
        num = math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))
        den = math.sqrt(sum(y * y for y in b))
        return num / max(den, 1e-15)

    def rel_l2_vec(a: Sequence[Tuple[float, float]], b: Sequence[Tuple[float, float]]) -> float:
        num = math.sqrt(sum((ax - bx) ** 2 + (ay - by) ** 2 for (ax, ay), (bx, by) in zip(a, b)))
        den = math.sqrt(sum(bx * bx + by * by for bx, by in b))
        return num / max(den, 1e-15)

    err_bh_coarse = rel_l2_vec(f_coarse, f_ref)
    err_bh_fine = rel_l2_vec(f_fine, f_ref)
    assert err_bh_coarse < 0.05, f"Barnes-Hut coarse force error too high: {err_bh_coarse}"
    assert err_bh_fine < 0.005, f"Barnes-Hut fine force error too high: {err_bh_fine}"
    assert err_bh_fine < err_bh_coarse, "Barnes-Hut error should decrease as MAC theta shrinks"
    assert ops_coarse < len(particles) * (len(particles) - 1), "Barnes-Hut should prune interactions"

    # 2. Greengard-Rokhlin 2D FMM exponential error decay in truncation order p
    mixed_particles = [
        Particle2D(rng.uniform(0.0, 1.0), rng.uniform(0.0, 1.0), rng.uniform(-1.5, 1.5))
        for _ in range(64)
    ]
    phi_mref, f_mref = direct_nbody_2d(mixed_particles)
    fmm_p4 = FastMultipole2D(mixed_particles, order=4, depth=3)
    fmm_p12 = FastMultipole2D(mixed_particles, order=12, depth=3)
    fmm_p20 = FastMultipole2D(mixed_particles, order=20, depth=3)

    phi4, f4 = fmm_p4.evaluate()
    phi12, f12 = fmm_p12.evaluate()
    phi20, f20 = fmm_p20.evaluate()

    e_phi4 = rel_l2_scalar(phi4, phi_mref)
    e_phi12 = rel_l2_scalar(phi12, phi_mref)
    e_phi20 = rel_l2_scalar(phi20, phi_mref)
    e_f20 = rel_l2_vec(f20, f_mref)
    assert e_phi12 < e_phi4 * 0.02, f"FMM p=12 ({e_phi12}) must beat p=4 ({e_phi4})"
    assert e_phi20 < 1e-5 and e_f20 < 1e-4, f"FMM p=20 accuracy insufficient: phi={e_phi20}, f={e_f20}"

    # 3. 1D and 2D Geometric Multigrid mesh-independent convergence
    for n_side in (7, 15, 31):
        rhs = [math.sin(math.pi * (c + 1) / (n_side + 1)) * math.sin(math.pi * (r + 1) / (n_side + 1))
               for r in range(n_side) for c in range(n_side)]
        u_gmg, hist_gmg, cyc_gmg = solve_poisson_2d_gmg(rhs, n_side, tol=1e-10, max_cycles=25)
        assert hist_gmg[-1] <= 1e-10, f"2D GMG failed to converge on {n_side}x{n_side}: {hist_gmg[-1]}"
        assert cyc_gmg <= 15, f"2D GMG cycles grew too large ({cyc_gmg}) for n={n_side}"

    # 1D GMG check
    n1 = 31
    A1 = poisson_1d_matrix(n1)
    f1 = [1.0] * n1
    u1 = [0.0] * n1
    for _ in range(15):
        geometric_multigrid_vcycle_1d(u1, f1)
    r1 = A1.residual(f1, u1)
    assert math.sqrt(sum(v * v for v in r1)) / math.sqrt(n1) < 1e-9

    # 4. Algebraic Multigrid + Xu-Zikatanov (XZ) Two-Grid Identity
    A_small = poisson_1d_matrix(7)
    coarse_s, _, S_s = ruge_stuben_cf_splitting(A_small)
    P_s = ruge_stuben_interpolation(A_small, coarse_s, S_s)
    e_sq, xz_pred, c0_xz = verify_xz_two_grid_identity(A_small, P_s)
    assert abs(e_sq - xz_pred) < 1e-6, f"XZ identity mismatch: {e_sq} vs {xz_pred}"
    assert e_sq < 0.25, f"Two-grid energy contraction too weak: {e_sq}"

    # 5. CG vs PCG (Jacobi, SSOR, GMG, AMG) on 15x15 Dirichlet Laplacian
    n_test = 15
    A_2d = dirichlet_laplacian_2d(n_test)
    b_2d = [math.sin(0.3 * i) + 0.5 for i in range(n_test * n_test)]

    x_cg, _, it_cg = conjugate_gradient(A_2d, b_2d, tol=1e-9)
    x_jac, _, it_jac = preconditioned_conjugate_gradient(A_2d, b_2d, make_jacobi_preconditioner(A_2d), tol=1e-9)
    x_ssor, _, it_ssor = preconditioned_conjugate_gradient(A_2d, b_2d, make_ssor_preconditioner(A_2d), tol=1e-9)
    x_gmg_pcg, _, it_gmg = preconditioned_conjugate_gradient(A_2d, b_2d, make_gmg_2d_preconditioner(n_test), tol=1e-9)

    amg_2d = AlgebraicMultigrid(A_2d, theta=0.25)
    x_amg_pcg, _, it_amg = preconditioned_conjugate_gradient(A_2d, b_2d, make_amg_preconditioner(amg_2d), tol=1e-9)

    assert it_gmg <= 10, f"GMG-PCG took too many iterations: {it_gmg}"
    assert it_amg <= 14, f"AMG-PCG took too many iterations: {it_amg}"
    assert it_amg < it_ssor < it_cg, f"Expected it_amg ({it_amg}) < it_ssor ({it_ssor}) < it_cg ({it_cg})"
    assert max(abs(a - b) for a, b in zip(x_cg, x_amg_pcg)) < 1e-7

    # 6. Random connected SDDM Graph Laplacian solved by AMG-PCG
    L_sdd = random_sdd_laplacian(n=40, extra_edges=60, ground_weight=0.05, seed=99)
    b_sdd = [((i % 7) - 3.0) for i in range(40)]
    _, _, it_sdd_cg = conjugate_gradient(L_sdd, b_sdd, tol=1e-9)
    amg_sdd = AlgebraicMultigrid(L_sdd, theta=0.25)
    _, _, it_sdd_amg = preconditioned_conjugate_gradient(L_sdd, b_sdd, make_amg_preconditioner(amg_sdd), tol=1e-9)
    assert it_sdd_amg < it_sdd_cg, f"SDD AMG-PCG ({it_sdd_amg}) must beat CG ({it_sdd_cg})"

    print(
        f"[Branch 23 Self-Tests Passed] "
        f"BH err(0.7/0.2)={err_bh_coarse:.4f}/{err_bh_fine:.5f}; "
        f"FMM err(p4/p12/p20)={e_phi4:.2e}/{e_phi12:.2e}/{e_phi20:.2e}; "
        f"XZ two-grid ||E||_A^2={e_sq:.6f}=={xz_pred:.6f} (K_XZ={c0_xz:.3f}); "
        f"15x15 Poisson iters: CG={it_cg}, Jac={it_jac}, SSOR={it_ssor}, AMG-PCG={it_amg}, GMG-PCG={it_gmg}; "
        f"SDD graph iters: CG={it_sdd_cg}, AMG-PCG={it_sdd_amg}."
    )


if __name__ == "__main__":
    run_self_tests()
