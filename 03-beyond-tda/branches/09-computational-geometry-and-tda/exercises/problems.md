# Exercises: Computational Geometry and Topological Data Analysis (Stage 03 — Branch 09)

Welcome to the exercise suite for **Computational Geometry and Topological Data Analysis**. This curriculum spans Euclidean geometric algorithms, simplicial complexes, persistence diagrams, optimal transport, cellular sheaf Laplacians, and multi-parameter topological invariants.

---

### Exercise 1 (Level 0 - Intuitive Introduction): Monotone Chain 2D Convex Hull
Let $P = \{p_1, \dots, p_n\} \subset \mathbb{R}^2$ be a finite set of $n \ge 3$ planar points. The convex hull $\mathrm{conv}(P)$ is the smallest convex polygon containing all points in $P$. Andrew's monotone chain algorithm computes $\mathrm{conv}(P)$ in $O(n \log n)$ time by sorting points lexicographically by $(x, y)$ coordinate and constructing lower and upper hulls via counter-clockwise orientation checks.
1. Formulate the $2 \times 2$ cross-product orientation determinant $\mathrm{ccw}(a, b, c) = (b_x - a_x)(c_y - a_y) - (b_y - a_y)(c_x - a_x)$.
2. Prove why points making non-left turns ($\le 0$) can be safely pruned while scanning left-to-right.
3. Implement `monotone_chain_hull(points)` and verify that all original points lie in the closure of the computed hull.

---

### Exercise 2 (Level 1 - Formal Foundations): Bowyer-Watson Delaunay Triangulation
Let $P \subset \mathbb{R}^2$ be a point set in general position (no four points concyclic). The Delaunay triangulation $\mathrm{DT}(P)$ is the planar geometric dual of the Voronoi diagram $\mathrm{Vor}(P)$.
1. State the Empty Circumcircle Theorem: prove that an edge $(u, v)$ belongs to $\mathrm{DT}(P)$ if and only if there exists a disk containing $u, v$ on its boundary and containing no points of $P$ in its interior.
2. Formulate the Bowyer-Watson incremental insertion algorithm: when a new point $p$ is inserted, identify all "bad" triangles whose circumcircles enclose $p$, remove them, and connect $p$ to the boundary edges of the resulting cavity.
3. Execute Bowyer-Watson on a non-trivial planar configuration and verify that every triangle circumcircle contains no external points of $P$.

---

### Exercise 3 (Level 2 - Theoretical Analysis): Simplicial Boundary Operator and Nilpotence ($\partial^2 = 0$)
Let $K$ be an abstract simplicial complex. For $k \ge 1$, let $C_k(K; \mathbb{Z}_2)$ denote the vector space of formal sums of oriented $k$-simplices over the field $\mathbb{Z}_2$.
1. Define the simplicial boundary map $\partial_k: C_k(K; \mathbb{Z}_2) \to C_{k-1}(K; \mathbb{Z}_2)$ on basis simplex $\sigma = [v_0, v_1, \dots, v_k]$:
   $$\partial_k(\sigma) = \sum_{i=0}^k [v_0, \dots, \hat{v}_i, \dots, v_k]$$
2. Prove algebraically that the composition is identical to zero:
   $$\partial_{k-1} \circ \partial_k = 0$$
3. Conclude that $\mathrm{im}(\partial_{k+1}) \subseteq \ker(\partial_k)$, which guarantees that the $k$-th homology group $H_k(K; \mathbb{Z}_2) = \ker(\partial_k) / \mathrm{im}(\partial_{k+1})$ is well-defined.
4. Construct a triangular 2-simplex $\sigma = [0, 1, 2]$, write out its boundary matrices $D_2$ and $D_1$, and verify numerically that $D_1 \cdot D_2 \equiv 0 \pmod 2$.

---

### Exercise 4 (Level 3 - Algorithmic Implementation): Vietoris-Rips Filtration and Boundary Reduction
Given a metric point cloud $(X, d)$, the Vietoris-Rips complex $\mathrm{VR}_r(X)$ contains simplex $\sigma = [v_0, \dots, v_k]$ whenever $\max_{i, j} d(v_i, v_j) \le 2r$. As $r$ increases, this defines an increasing filtration $\emptyset \subseteq K_1 \subseteq K_2 \subseteq \dots \subseteq K_m$.
1. Formulate the persistent homology boundary matrix reduction algorithm over $\mathbb{Z}_2$ (Edelsbrunner, Letscher, Zomorodian 2002).
2. For each column $j$ from $1$ to $m$, if column $j$ has low-index $i = \mathrm{low}(j)$ that already appears as the low-index of an earlier column $k < j$, perform column addition $C_j \leftarrow C_j \oplus C_k$ until either $C_j$ is empty or its low-index is unique.
3. Prove that each paired column $(i, j)$ corresponds to a topological feature born at filtration index $i$ and killed at filtration index $j$, yielding persistence interval $[r_i, r_j)$.
4. Run this reduction on a noisy circle of 12 points and verify the detection of a single persistent 1-dimensional topological loop ($H_1$) that survives over a wide scale range.

---

### Exercise 5 (Level 4 - Practical / Applied): Entropy-Regularized Optimal Transport via Sinkhorn Algorithm
Let $\mu \in \Delta^{n-1}$ and $\nu \in \Delta^{m-1}$ be probability distributions supported on metric spaces with cost matrix $C \in \mathbb{R}^{n \times m}_{\ge 0}$.
1. Formulate the Kantorovich optimal transport problem and its entropic regularization:
   $$W_\varepsilon(\mu, \nu) = \min_{P \in U(\mu, \nu)} \langle P, C \rangle - \varepsilon H(P)$$
   where $U(\mu, \nu) = \{P \in \mathbb{R}^{n \times m}_{\ge 0} : P \mathbf{1}_m = \mu, P^T \mathbf{1}_n = \nu\}$ and $H(P) = -\sum_{i,j} P_{ij} (\log P_{ij} - 1)$.
2. Prove that the optimal transport plan has Gibbs kernel form $P_{ij}^* = u_i K_{ij} v_j$ with $K_{ij} = \exp(-C_{ij} / \varepsilon)$ and scaling vectors $u \in \mathbb{R}^n_{> 0}, v \in \mathbb{R}^m_{> 0}$.
3. Formulate the Sinkhorn-Knopp fixed-point iterations $u^{(t+1)} = \mu / (K v^{(t)})$ and $v^{(t+1)} = \nu / (K^T u^{(t+1)})$.
4. Implement numerical log-domain Sinkhorn iterations, verify convergence to precision $\delta \le 10^{-5}$, and compute the transport plan between two 1D geometric distributions.

---

### Exercise 6 (Level 5 - Research Frontier & Rigorous Proofs): Cellular Sheaves and Discrete Hodge Laplacians
Let $G = (V, E)$ be a cell complex (directed graph). A cellular sheaf $\mathcal{F}$ over $G$ associates a vector space $\mathcal{F}(v)$ to each vertex $v \in V$, a vector space $\mathcal{F}(e)$ to each edge $e \in E$, and linear restriction maps $\mathcal{F}_{v \trianglelefteq e}: \mathcal{F}(v) \to \mathcal{F}(e)$ for each incident vertex-edge pair.
1. Define the 0-cochains $C^0(G; \mathcal{F}) = \bigoplus_{v \in V} \mathcal{F}(v)$ and 1-cochains $C^1(G; \mathcal{F}) = \bigoplus_{e \in E} \mathcal{F}(e)$.
2. Define the Sheaf Coboundary Operator $\delta: C^0(G; \mathcal{F}) \to C^1(G; \mathcal{F})$ by:
   $$(\delta x)_e = \mathcal{F}_{v \trianglelefteq e}(x_v) - \mathcal{F}_{u \trianglelefteq e}(x_u)$$
   where $e = (u, v)$ is a directed edge.
3. Define the Sheaf Laplacian $L_\mathcal{F} = \delta^* \delta: C^0(G; \mathcal{F}) \to C^0(G; \mathcal{F})$.
4. Prove the discrete Hodge theorem for 0-cochains:
   $$\ker(L_\mathcal{F}) \cong H^0(G; \mathcal{F}) = \{x \in C^0(G; \mathcal{F}) : \delta x = 0\}$$
   (the space of global sections).
5. Implement sheaf Laplacian construction for an opinion/consensus network and verify that harmonic 0-cochains represent consensus states across differing local coordinates.

---

### Exercise 7 (Level 6 - Frontier Research Challenge): The Wildness Obstruction to Multi-Parameter Persistence Barcodes
In classical 1-parameter persistent homology, the Structure Theorem for graded modules over PID $\mathbb{k}[t]$ guarantees that every finitely presented persistence module decomposes uniquely as a direct sum of interval modules:
$$M \cong \bigoplus_{i=1}^N \mathbb{k}[t] / (t^{d_i}) \cdot \Sigma^{b_i}$$
yielding an unambiguous persistence barcode $\{[b_i, d_i)\}_{i=1}^N$.
1. For multi-parameter persistence indexed by grid $\mathbb{N}^2$, persistence modules correspond to graded modules over the polynomial ring $\mathbb{k}[x, y]$ in two variables.
2. Prove that $\mathbb{k}[x, y]$ is NOT a principal ideal domain.
3. Formulate the Carlsson-Zomorodian (2009) wild representation theorem: the classification of 2-parameter persistence modules up to isomorphism is equivalent to the simultaneous reduction of pairs of commuting square matrices, which is a known representation-wild problem.
4. Construct a concrete 2-parameter persistence module over a $2 \times 2$ grid that cannot be decomposed into a direct sum of rectangular interval modules, and explain the modern approaches (rank invariants, fibered barcodes, and signed barcodes) used to bypass this obstruction.
