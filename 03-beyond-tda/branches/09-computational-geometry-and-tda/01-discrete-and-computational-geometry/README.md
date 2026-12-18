# Sub-Branch 09.1 — Discrete and Computational Geometry

> **Parent Branch**: [Computational Geometry and TDA](../README.md)  
> **Companion Module**: [`geometry_and_tda.py`](../geometry_and_tda.py) (`euclidean_dist`, `BowyerWatsonDelaunay2D`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

How do you find the tightest rubber-band boundary wrapping $n$ GPS points, or slice a terrain into well-shaped triangles without skinny needle slivers that ruin finite-element physics simulations? **Computational Geometry** develops exact, topology-safe algorithms for discrete geometric objects in $\mathbb{R}^2$ and $\mathbb{R}^d$.

Instead of computing messy trigonometric angles (`atan2`) that suffer floating-point rounding bugs, geometric algorithms rely on exact algebraic **orientation predicates** ($\operatorname{orient}(p, q, r)$ determinants) and **in-circle predicates**—powering $O(n \log n)$ Convex Hulls (Graham Scan), output-sensitive $O(n \log h)$ hulls (Chan's Algorithm), and **Delaunay Triangulations**, the geometric dual of Voronoi diagrams that provably maximize the minimum triangle angle.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $P = \{p_1, \dots, p_n\} \subset \mathbb{R}^2$ | Finite planar point set ($p_i = (x_i, y_i)$); $h$ denotes vertices on $\operatorname{conv}(P)$. |
| $\operatorname{orient}(p, q, r)$ | Signed $2\times$ triangle area $(q_x - p_x)(r_y - p_y) - (q_y - p_y)(r_x - p_x)$ ($>0 \iff$ CCW left turn). |
| $\operatorname{InCircle}(a, b, c, d)$ | $4 \times 4$ determinant testing whether $d$ lies strictly inside the circumcircle of CCW $\triangle abc$. |
| $\operatorname{Vor}(P),\, V(p_i)$ | Voronoi diagram partitioning $\mathbb{R}^2$ into cells $V(p_i) = \{x \in \mathbb{R}^2 : \lVert x - p_i \rVert_2 \le \lVert x - p_j \rVert_2 \; \forall j\}$. |
| $\operatorname{DT}(P)$ | Delaunay triangulation: planar straight-line dual of $\operatorname{Vor}(P)$ (empty circumcircle property). |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. $\Omega(n \log n)$ Algebraic Lower Bound & Output-Sensitive Chan's Algorithm
**Theorem 3.1 (Convex Hull Lower Bound & Chan 1996).** *Any algebraic decision-tree algorithm computing the ordered convex hull of $n$ points requires $\Omega(n \log n)$ comparisons in the worst case; parameterized by output hull size $h$, Chan's algorithm achieves optimal $O(n \log h)$ time.*

*Proof of $\Omega(n \log n)$ Reduction from Sorting.* Given arbitrary numbers $x_1, \dots, x_n \in \mathbb{R}$, map each $x_i$ in $O(n)$ time onto the strictly convex parabola $p_i = (x_i, x_i^2) \in \mathbb{R}^2$. Because $y = x^2$ is strictly convex, *every* point $p_i$ is an extreme vertex of $\operatorname{conv}(P)$, and reading the lower convex hull counter-clockwise from its leftmost point immediately outputs $(x_1, \dots, x_n)$ in exact sorted ascending order! Since comparison-based sorting requires $\Omega(n \log n)$ comparisons, computing the ordered convex hull requires $\Omega(n \log n)$ time! $\blacksquare$

### B. Delaunay Empty-Circle & Angle-Vector Optimality (Sibson 1978; Lawson 1977)
**Theorem 3.2 (Delaunay Empty-Circle Characterization).** *A triangulation $T$ of points $P$ in general position (no 4 cocircular) is the unique Delaunay triangulation $\operatorname{DT}(P)$ if and only if every triangle's open circumdisk contains no point of $P$—and equivalently, every interior edge $e = (a, c)$ shared by triangles $\triangle abc$ and $\triangle cda$ is **locally Delaunay** ($\angle abc + \angle cda \le \pi$), maximizing the sorted vector of all interior angles lexicographically.*

*Proof of Edge-Flip Angle Gain.* Consider a convex quadrilateral $abcd$ with diagonal $ac$ (split into $\triangle abc, \triangle cda$). By the Inscribed Angle Theorem, $d$ lies strictly inside the circumcircle of $\triangle abc$ **if and only if** the sum of opposite angles satisfies $\alpha + \gamma = \angle abc + \angle cda > \pi$. Because the 4 interior angles of $abcd$ sum to $2\pi$, flipping the diagonal from $ac$ to $bd$ replaces $(\alpha + \gamma > \pi)$ with $(\beta + \delta < \pi)$—and elementary circle geometry shows the minimum of the six new triangle angles strictly increases! Since there are finitely many triangulations of $P$, Lawson edge-flipping terminates at $\operatorname{DT}(P)$, which maximizes the minimum interior angle globally! $\blacksquare$

---

## 4. Worked Numerical Trace

Trace **Graham Scan** on $P = \{(0,0), (2,0), (1,1), (2,2), (0,2)\}$:
1. **Pivot & Polar Sort**: Lowest-leftmost point is $P_0 = (0, 0)$. Remaining points sorted counter-clockwise around $P_0$:
   $p_1 = (2, 0)$ ($0^\circ$), $p_2 = (2, 2)$ ($45^\circ$), $p_3 = (1, 1)$ ($45^\circ$, nearer — placed before $(2,2)$!), $p_4 = (0, 2)$ ($90^\circ$).
   Ordered list: $[(2,0), (1,1), (2,2), (0,2)]$.
2. **Stack Execution**:
   - Push $P_0 = (0,0)$, $p_1 = (2,0)$. Stack: `[(0,0), (2,0)]`.
   - Process $(1,1)$: $\operatorname{orient}((0,0), (2,0), (1,1)) = (2-0)(1-0) - (0-0)(1-0) = +2 > 0$ (CCW left turn!). Push `(1,1)`. Stack: `[(0,0), (2,0), (1,1)]`.
   - Process $(2,2)$: $\operatorname{orient}((2,0), (1,1), (2,2)) = (1-2)(2-0) - (1-0)(2-2) = -2 < 0$ (**right turn!** Pop reflex/interior `(1,1)`!).
     Recheck top two `[(0,0), (2,0)]`: $\operatorname{orient}((0,0), (2,0), (2,2)) = 2(2) - 0 = +4 > 0$ (left turn!). Push `(2,2)`. Stack: `[(0,0), (2,0), (2,2)]`.
   - Process $(0,2)$: $\operatorname{orient}((2,0), (2,2), (0,2)) = (0)(0) - (2)(-2) = +4 > 0$ (left turn!). Push `(0,2)`.
3. **Final Hull**: `[(0,0), (2,0), (2,2), (0,2)]` (correctly excludes interior $(1,1)$!).

---

## 5. Complexity Comparison Table

| Geometric Algorithm | Problem | Time Complexity | Space | Output-Sensitive / Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Graham Scan / Andrew Monotone** | 2D Convex Hull | $O(n \log n)$ | $O(n)$ | Optimal worst-case |
| **Chan's Algorithm (1996)** | 2D / 3D Convex Hull | $O(n \log h)$ | $O(n)$ | Optimal output-sensitive ($h$ hull vertices) |
| **Fortune's Sweep-Line** | Voronoi / Delaunay 2D | $O(n \log n)$ | $O(n)$ | Deterministic worst-case |
| **Bowyer–Watson Incremental** | Delaunay 2D / $d$D | $O(n \log n)$ randomized | $O(n)$ | Simple cavity retriangulation; $O(n^2)$ worst-case |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Floating-Point Predicate Sign Inversion**: Evaluating $\operatorname{orient}(p, q, r)$ or $\operatorname{InCircle}$ using standard `float64` on nearly collinear or cocircular inputs produces contradictory topological decisions (e.g., declaring edge $ac$ illegal *and* $bd$ illegal, causing infinite flip loops!). Exact integer arithmetic or Shewchuk's adaptive floating-point expansion predicates are mandatory.
2. **Collinear Points on Hull Edges**: Sorting tie-breaks at identical polar angles without keeping the furthest point last (or popping $\operatorname{orient} \le 0$) can leave redundant collinear points or drop extreme corners.
3. **Python Implementation Walkthrough ([`geometry_and_tda.py`](../geometry_and_tda.py))**:
   - `BowyerWatsonDelaunay2D`: Implements super-triangle initialization, determinant circumcircle cavity detection, and boundary polygon re-triangulation.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`divide-and-conquer`](../../../../01-core-tda/divide-and-conquer/README.md) | [`metric-embeddings-bourgain-and-frt`](../../../../02-advanced-tda/metric-embeddings-bourgain-and-frt/README.md).
- **Verified References**: de Berg et al. (2008, *Computational Geometry: Algorithms and Applications*, 3rd ed.); Chan (1996, *Discrete Comput. Geom.*).
- **Mastery Check**:
  - [ ] Prove the $\Omega(n \log n)$ convex hull lower bound via reduction from sorting on $(x_i, x_i^2)$.
  - [ ] Prove the Delaunay empty-circle $\iff$ angle-sum $\le \pi$ equivalence for quadrilateral edge flips.
  - [ ] Trace Graham Scan by hand on $5+$ points including collinear/interior cases.
  - [ ] Explain how Chan's algorithm achieves $O(n \log h)$ without knowing $h$ in advance (squaring guess $H_t = 2^{2^t}$).
