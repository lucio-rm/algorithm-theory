# Branch 09: Computational Geometry and Topological Data Analysis (TDA)

**Disciplinary Code**: `03.09`  
**Parent Stage**: Stage 03 (Beyond Theory of Algorithms & The Multiverse)  
**Divergence Origin**: Core TDA Topic `01.01` (Divide & Conquer: Closest Pair) and Stage 02 Topic `02.10` (Metric Embeddings)  
**Companion Implementation**: [`geometry_and_tda.py`](geometry_and_tda.py)

---

## 1. Plain-Language Overview & Epistemological Motivation

Classical graph algorithms operate on discrete relational connections where distances are abstract edge weights. In **Computational Geometry and Topological Data Analysis (TDA)**, algorithms operate directly on geometric space, Euclidean configurations in $\mathbb{R}^d$, continuous manifolds, and multiscale topological shapes extracted from high-dimensional metric point clouds.

The central branches of this discipline include:
1. **Discrete & Computational Geometry**: The sweep-line paradigm (Bentley-Ottmann), convex hulls (Graham scan, Chan's output-sensitive algorithm), Voronoi diagrams and Delaunay triangulations (Fortune's sweep line), and spatial hierarchical trees (kd-trees, range trees).
2. **Topological Data Analysis (TDA) & Persistent Homology**: Replacing static geometric thresholds with multiscale filtrations (Vietoris-Rips complexes). Computing topological invariants across scales using the boundary matrix reduction algorithm, represented as **Persistence Diagrams** and **Barcodes**.
3. **Topological Stability & Geometric Learning**: Proving that small perturbations in raw point clouds produce small shifts in persistence diagrams (Cohen-Steiner, Edelsbrunner, Harer Bottleneck Stability Theorem), and extending topology to cellular sheaves and geometric deep learning on manifolds.

---

## 2. Mathematical Foundations, Formal Definitions & Landmark Theorems

### 2.1 Simplicial Complexes & Homology
An **abstract simplicial complex** $K$ on a finite vertex set $V$ is a collection of non-empty subsets (simplices) closed under taking subsets: if $\sigma \in K$ and $\tau \subseteq \sigma$, then $\tau \in K$. A $k$-simplex $\sigma = [v_0, \dots, v_k]$ has dimension $k$.

For a field $\mathbb{F}_2$, the $k$-th chain group $C_k(K)$ is the vector space of formal sums of $k$-simplices.
The **boundary operator** $\partial_k: C_k \to C_{k-1}$ is defined by:
$$\partial_k [v_0, \dots, v_k] = \sum_{i=0}^k [v_0, \dots, \hat{v}_i, \dots, v_k]$$

**Fundamental Lemma of Homology**: $\partial_k \circ \partial_{k+1} = 0$.
- $k$-cycles: $Z_k = \ker \partial_k$ (chains with zero boundary).
- $k$-boundaries: $B_k = \text{im } \partial_{k+1}$ (chains that are boundaries of $(k+1)$-simplices).
- The **$k$-th Homology Group** is the quotient vector space:
  $$H_k(K) = Z_k / B_k = \ker \partial_k / \text{im } \partial_{k+1}$$
- The $k$-th **Betti number** $\beta_k = \dim H_k(K)$ counts independent topological features: $\beta_0$ counts connected components, $\beta_1$ counts 1D loops/holes, and $\beta_2$ counts 2D trapped voids.

### 2.2 Filtered Complexes and Persistent Homology
A filtration of a simplicial complex $K$ is a nested sequence of subcomplexes:
$$\emptyset = K_0 \subseteq K_1 \subseteq K_2 \subseteq \dots \subseteq K_m = K$$
As simplices are added, homology classes are born at filtration step $b$ and die at filtration step $d$ (when they become boundaries). The pair $(b, d)$ defines a **persistence interval**.

**Theorem 2.1 (Boundary Matrix Reduction Algorithm, Edelsbrunner, Letscher, Zomorodian 2002).**
Let $D \in \mathbb{F}_2^{m \times m}$ be the boundary matrix where $D_{i,j} = 1$ iff simplex $\sigma_i$ is a codimension-1 face of simplex $\sigma_j$.
Reducing $D$ via left-to-right column additions so that every non-zero column has a unique lowest non-zero row index $\text{low}(j)$ takes at most $O(m^3)$ arithmetic operations. The resulting pairs $(\text{low}(j), j)$ give the exact birth-death intervals of all persistent homology classes across all dimensions!

### 2.3 Bottleneck Stability Theorem
Let $X, Y$ be two compact metric spaces with Gromov-Hausdorff distance $d_{\text{GH}}(X, Y)$. Let $\text{Dgm}(X), \text{Dgm}(Y)$ be their persistence diagrams.
The **bottleneck distance** between two persistence diagrams is:
$$d_B(\text{Dgm}(X), \text{Dgm}(Y)) = \inf_{\gamma} \sup_{p} \|p - \gamma(p)\|_\infty$$
where $\gamma$ ranges over all bijections between diagrams (allowing points to match to the diagonal $\Delta$).

**Theorem 2.2 (Stability Theorem, Cohen-Steiner, Edelsbrunner, Harer 2007).**
$$d_B(\text{Dgm}(X), \text{Dgm}(Y)) \le 2 \, d_{\text{GH}}(X, Y)$$
Topological persistence diagrams are robust to metric noise, making TDA a reliable descriptor for statistical data analysis!

---

## 3. Sub-Branches and Specialized Leaf Topics

1. [`01-discrete-and-computational-geometry/`](01-discrete-and-computational-geometry/)
   - Convex hulls: Graham scan ($O(n \log n)$), Chan's output-sensitive algorithm ($O(n \log h)$).
   - Bentley-Ottmann plane-sweep line segment intersection ($O((n + k) \log n)$).
   - Voronoi Diagrams & Delaunay Triangulations: Fortune's sweep-line algorithm ($O(n \log n)$), empty circumcircle property, Bowyer-Watson incremental insertion.
   - Spatial index trees: kd-trees, range trees, fractional cascading.
2. [`02-topological-data-analysis-and-persistence/`](02-topological-data-analysis-and-persistence/)
   - Abstract simplicial complexes: Čech complexes, Vietoris-Rips complexes.
   - Simplicial homology groups and Betti numbers.
   - Filtered complexes and the $O(m^3)$ Boundary Matrix Reduction algorithm.
   - Persistence Barcodes, Persistence Diagrams, Bottleneck Distance, and Stability Theorems.
3. [`03-geometric-deep-learning-and-sheaves/`](03-geometric-deep-learning-and-sheaves/)
   - Mapper algorithm: filter functions, overlapping cover pullback, clustering.
   - Discrete Morse Theory: gradient vector fields, critical simplices, and cell collapse.
   - Cellular sheaves, sheaf cohomology, and message-passing neural networks on manifolds.

---

## 4. Multi-Level Progressive Curriculum (Levels 0–5)

- **Level 0 (Intuition)**: The coffee cup and the donut (topological equivalence); why shapes matter in data; Delaunay triangulations as duals of Voronoi cells.
- **Level 1 (Basic Geometry)**: Graham scan convex hull implementation; 2D orientation test ($2 \times 2$ determinant cross product); verifying empty circle test.
- **Level 2 (Simplicial Complexes & Homology)**: Constructing Vietoris-Rips complexes from metric points; defining chain groups and boundary matrices $\partial_1, \partial_2$.
- **Level 3 (Algorithmic Implementations)**: Building the Gaussian elimination boundary matrix reduction in Python; extracting persistence barcodes; Bowyer-Watson Delaunay triangulation.
- **Level 4 (Doctoral Advanced Topics)**: Cohen-Steiner bottleneck stability proof; dual and chunk persistence algorithms for sub-cubic runtime; discrete Morse theory collapse.
- **Level 5 (Frontier Doctoral Research)**: Multi-parameter persistent homology algebraic invariants; cellular sheaf neural networks; topological cavitation analysis in structural biology.

---

## 5. Level 6 Open Research Challenges

- **Challenge 6.1 (Multi-Parameter Persistence Invariants)**: Finding computationally tractable, stable, complete discrete algebraic invariants for multi-parameter persistence modules without undecidability obstructions.
- **Challenge 6.2 (Near-Linear Persistent Homology)**: Can persistent homology of 3D point cloud filtrations be computed in near-linear time $O(n^{1+o(1)})$?

---

## 6. Documented Historical Enterprise Optimization Use Cases

1. **Waymo / Autonomous Driving (LiDAR Spatial Perception)**:
   - *Problem*: Real-time 3D object detection and collision avoidance processing 100,000+ spatial points per second.
   - *Mechanism*: Spatial kd-trees, bounding volume hierarchies (BVH), and Delaunay surface reconstructions identifying road obstacles.
2. **DeepMind AlphaFold 3 / Rosetta (Structural Protein Cavitation)**:
   - *Problem*: Detecting cryptic drug-binding pockets on dynamic, folding protein surfaces.
   - *Mechanism*: Multi-scale persistent homology and topological alpha complexes computing persistence voids ($\beta_2$) that correspond to molecular active sites.
3. **Single-Cell Genomics (CellRank / Waddington-OT)**:
   - *Problem*: Mapping cellular differentiation trajectories from high-dimensional RNA sequencing point clouds.
   - *Mechanism*: Topological persistence diagrams identifying branching developmental paths and state manifolds.

---

## 6.5 Interdisciplinary Boundaries (R3(F))

1. **Why It Belongs**: Diverges from Divide-and-Conquer Closest Pair (`01.01`) and Metric Embeddings (`02.10`) when discrete point clouds carry Euclidean/metric geometry and multi-scale topological invariants (connected components, loops, voids) computed via exact combinatorial and linear-algebraic reductions.
2. **What Is Genuinely Algorithmic**: Fortune's sweepline Voronoi diagrams, Bowyer–Watson Delaunay triangulation, exact $O(m^3)$ persistence boundary-matrix reduction (`Edelsbrunner–Letscher–Zomorodian`), Ripser cohomology clearing, bottleneck-distance stability proofs (`Cohen-Steiner et al.`), and Sinkhorn/Wasserstein diagram distances.
3. **Required Mathematical Foundations**: Determinants and orientation predicates (`00.1`), simplicial complexes and $\mathbb{F}_2$ chain-group homology, metric spaces and Lipschitz functions (`02.10`), and graph/tree decompositions (`00.3`).
4. **Topics Belonging to a Separate Discipline**: Pure homotopy theory and derived algebraic topology (spectral sequences, stable homotopy groups of spheres), CAD NURBS spline UI engineering, and commercial GIS cartography software belong outside TDA.
5. **Cross-Branch Knowledge Transfer**: Shares Optimal Transport with Continuous Optimization (`03.05`), spatial BVH/kd-trees and proximity graphs with Robotics (`03.17`) and Vector IR (`03.21`), high-dimensional expanders/cohomology with `04-hdx`, and the standalone monograph [`computational-topology-and-persistent-homology.md`](../../other-fields/computational-topology-and-persistent-homology.md).
6. **What a Student Should Learn**: Prove the empty-circle Delaunay duality theorem, execute boundary-matrix reduction to extract persistence barcodes, prove bottleneck stability, and verify geometric/topological primitives in [`geometry_and_tda.py`](geometry_and_tda.py).

---

## 7. Verified Scientific Bibliography

1. **Edelsbrunner, H., Letscher, D., & Zomorodian, A. (2002)**. *Topological persistence and simplification*. **Discrete & Computational Geometry**, 28(4), 511–533. [DOI: 10.1007/s00454-002-2885-2]
2. **Cohen-Steiner, D., Edelsbrunner, H., & Harer, J. (2007)**. *Stability of persistence diagrams*. **Discrete & Computational Geometry**, 37(1), 103–120. [DOI: 10.1007/s00454-006-1276-5]
3. **De Berg, M., Cheong, O., Van Kreveld, M., & Overmars, M. (2008)**. *Computational Geometry: Algorithms and Applications*. **Springer**, 3rd Edition.
4. **Fortune, S. (1987)**. *A sweepline algorithm for Voronoi diagrams*. **Algorithmica**, 2(1–4), 153–174. [DOI: 10.1007/BF01840357]
5. **Carlsson, G. (2009)**. *Topology and data*. **Bulletin of the American Mathematical Society**, 46(2), 255–308. [DOI: 10.1090/S0273-0979-09-01249-X]
6. **Singh, G., Mémoli, F., & Carlsson, G. (2007)**. *Topological methods for the analysis of high dimensional data sets and 3D object recognition*. **Eurographics Symposium on Point-Based Graphics**, 91–100.

---

## 8. Mastery Verification Checklist

- [ ] Can prove exact geometric orientation and in-circle determinant predicates and verify Delaunay empty-circle optimality via Bowyer–Watson or Fortune's sweepline.
- [ ] Can construct Vietoris–Rips simplicial filtrations and compute $\mathbb{F}_2$ boundary-matrix column reduction (`low(j)`) to read off persistence barcodes $(\text{birth}, \text{death})$.
- [ ] Can prove the Cohen–Steiner bottleneck stability theorem ($d_B(\text{Dgm}(f), \text{Dgm}(g)) \le \|f - g\|_\infty$) for tame filtrations.
- [ ] Can compute Wasserstein/Sinkhorn distances between persistence diagrams and verify cellular sheaf Laplacians.
- [ ] Solved all 7 exercises in [`exercises/problems.md`](exercises/problems.md) against [`exercises/solutions.md`](exercises/solutions.md) and verified [`geometry_and_tda.py`](geometry_and_tda.py).
