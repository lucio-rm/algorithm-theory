# Sub-Branch 09.1: Discrete and Computational Geometry

**Parent Branch**: [`../`](../README.md) (Computational Geometry and TDA)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Computational geometry designs efficient algorithms and data structures for geometric objects: points, lines, polygons, polyhedra, and arrangements in $\mathbb{R}^2$ and $\mathbb{R}^d$. Foundational problems include convex hulls, intersection detection, Voronoi partitions, and range searching.

---

## 2. Mathematical Formalization

### 2.1 Convex Hulls in $\mathbb{R}^2$
- **Graham Scan ($O(n \log n)$)**: Sort points radially around lowest pivot point; maintain stack of upper/lower hull vertices using the 2D cross-product orientation test:
  $$\text{orient}(p, q, r) = (q_x - p_x)(r_y - p_y) - (q_y - p_y)(r_x - p_x)$$
  A non-left turn indicates a reflex vertex that must be popped from the stack.
- **Chan's Algorithm ($O(n \log h)$)**: Combines Graham scan on groups of size $m$ with Jarvis march, achieving output-sensitive optimal runtime where $h$ is the number of vertices on the hull.

### 2.2 Voronoi Diagrams & Delaunay Triangulations
- **Voronoi Diagram**: Given points $P = \{p_1, \dots, p_n\}$, the Voronoi cell of $p_i$ is $V(p_i) = \{x \in \mathbb{R}^2 : \|x - p_i\| \le \|x - p_j\| \; \forall j \ne i\}$.
- **Delaunay Triangulation**: The geometric dual graph of the Voronoi diagram. Maximizes the minimum interior angle of all triangles across all possible triangulations.
- **Fortune's Sweep-Line ($O(n \log n)$)**: Sweeps a horizontal line downward while maintaining a parabolic beach line. Site events and circle events are processed via a priority event queue.
- **Bowyer-Watson Algorithm**: Incremental insertion adding points one by one into an existing Delaunay triangulation by identifying and replacing all triangles whose circumcircle contains the new point.

---

## 3. Enterprise Applications

- **Geographic Information Systems (GIS / Mapbox)**: Vector tile polygon clipping and spatial point-in-polygon queries using trapezoidal maps and R-trees.
- **Finite Element Analysis (FEA / ANSYS)**: Generating high-quality Delaunay meshes for structural stress and aerodynamic CFD simulations.
