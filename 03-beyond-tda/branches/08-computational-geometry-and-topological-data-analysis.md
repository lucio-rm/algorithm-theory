# Stage 03 Branch 08: Computational Geometry, Metric Embeddings, and Topological Data Analysis

**Stage**: `03 — Beyond Theory of Algorithms (Foundational & Adjacent Branches)`  
**Branch Code**: `03.08` (Branch `08` of `05–08`)  
**Prerequisites**: [`01-core-tda/`](../../01-core-tda/), [`02-advanced-tda/`](../../02-advanced-tda/), [`03-beyond-tda/other-fields/computational-topology-and-persistent-homology.md`](../other-fields/computational-topology-and-persistent-homology.md)  
**Rarity Index**: ⭐⭐⭐⭐⭐ (5/5 — Graduate & Research Geometric Frontier)  
**Verification Cutoff Date**: November 2026

---

## 1. Why Study Computational Geometry, Metric Embeddings, and TDA?

In classical algorithm design, data is predominantly modeled as combinatorial graphs or discrete key-value items. However, data in modern scientific computing, robotics, generative AI, and high-dimensional statistics possesses **geometric shape**, **metric distances**, and **topological invariants**:
1. **The Multiscale Topological Paradigm**: High-dimensional datasets—such as single-cell RNA sequencing manifolds, molecular docking conformations, and neural activation manifolds—are non-linear and noisy. Classical Euclidean geometry fails because data does not lie on flat hyperplanes. **Persistent Homology** (Edelsbrunner, Letscher & Zomorodian 2002; Carlsson 2009) extracts coordinate-free topological signatures (connected components, 1D loops, 2D cavities) by tracking features across a continuum of filtration scales, backed by the **Bottleneck Stability Theorem**.
2. **Dimension Reduction and Metric Embeddings**: High-dimensional spaces suffer from the *curse of dimensionality* (exponential volume growth, distance concentration). The **Johnson–Lindenstrauss Lemma** proves that any $n$ points in arbitrary dimension $\mathbb{R}^D$ can be projected down to $O(\epsilon^{-2} \log n)$ dimensions while preserving all pairwise Euclidean distances within $(1 \pm \epsilon)$, with the **Fast JL Transform (FJLT)** running in near-linear time. For arbitrary abstract metric spaces, **Bourgain's Embedding Theorem** provides the fundamental $O(\log n)$ distortion bridge into Hilbert space.
3. **Continuous Partitions and Optimal Transport**: From spatial partitioning via **Voronoi diagrams and Delaunay triangulations** to comparing probability measures via **Optimal Transport and Earth Mover's Distance (Sinkhorn's algorithm)**, computational geometry provides the mathematical and algorithmic foundation for computer vision, autonomous LiDAR processing, and generative modeling (WGANs).

```mermaid
flowchart TD
    subgraph Topology["1. Topological Data Analysis (TDA)"]
        T1["Point Cloud P in R^d"] --> T2["Multiscale Filtration\n(Vietoris-Rips vs. Cech)"]
        T2 --> T3["Boundary Matrix Reduction\n(low(j) Pivot Elimination O(m^3) / O(m^omega))"]
        T3 --> T4["Persistence Diagrams & Barcodes\n(Interval Decomposition & Elder Rule)"]
        T4 --> T5["Metric Stability Theorem\nW_inf(Dgm(f), Dgm(g)) <= ||f - g||_inf"]
    end

    subgraph Embeddings["2. Metric Embeddings & Dimension Reduction"]
        E1["Johnson-Lindenstrauss Lemma\n(k = O(eps^(-2) log n) Projections)"]
        E2["Fast JL Transform (FJLT: P H D)\n(Near-Linear Time Projection)"]
        E3["Bourgain's Theorem (1985)\n(Arbitrary Metric Space into l_2 with O(log n) Distortion)"]
    end

    subgraph GeometryTransport["3. Geometry & Optimal Transport"]
        G1["Delaunay Triangulation & Voronoi Diagrams\n(Fortune's Sweep-Line O(n log n) & Parabolic Lifting)"]
        G2["Monge-Kantorovich Optimal Transport\n(Earth Mover's Distance W_1)"]
        G3["Cuturi's Sinkhorn Algorithm (2013)\n(Entropic Regularization & GPU Scaling)"]
    end

    T2 -->|"Alpha Complex Subgeometry"| G1
    T5 -->|"Wasserstein Metrics on Diagrams"| G2
    E1 -->|"Preserves Neighborhood Topology"| T2
    G2 --> G3
    E1 --> E2
    E3 --> E1
```

---

## 2. Topological Data Analysis and Persistent Homology

### 2.1 Chain Complexes, Boundary Maps, and Homology Groups

Let $P = \{p_1, \dots, p_n\} \subset \mathbb{R}^d$ be a finite point cloud.
- A **$k$-simplex** $\sigma = [v_0, \dots, v_k]$ is the convex hull of $k+1$ affinely independent vertices.
- A **simplicial complex** $\mathcal{K}$ is a finite set of simplices closed under taking faces ($\tau \le \sigma \in \mathcal{K} \implies \tau \in \mathcal{K}$) and non-empty intersections.

**The Chain Complex:**
Over the field $\mathbb{F}_2 = \{0, 1\}$, the $k$-th chain group $C_k(\mathcal{K})$ is the vector space whose basis elements are the $k$-simplices of $\mathcal{K}$. The **boundary operator** $\partial_k: C_k(\mathcal{K}) \to C_{k-1}(\mathcal{K})$ acts linearly on basis simplices:
$$\partial_k([v_0, v_1, \dots, v_k]) = \sum_{i=0}^k [v_0, \dots, \hat{v}_i, \dots, v_k]$$
(where $\hat{v}_i$ denotes omission of vertex $v_i$).

**Fundamental Lemma of Homology:**
$$\partial_k \circ \partial_{k+1} \equiv 0$$
- **Cycles**: $Z_k(\mathcal{K}) = \ker(\partial_k) = \{ c \in C_k : \partial_k(c) = 0 \}$
- **Boundaries**: $B_k(\mathcal{K}) = \text{im}(\partial_{k+1}) = \{ \partial_{k+1}(d) : d \in C_{k+1} \}$
Because $\partial_k \circ \partial_{k+1} = 0$, $B_k \subseteq Z_k$.
The **$k$-th homology group** is the quotient vector space:
$$H_k(\mathcal{K}) = \frac{Z_k(\mathcal{K})}{B_k(\mathcal{K})} = \frac{\ker(\partial_k)}{\text{im}(\partial_{k+1})}$$
Its dimension is the **$k$-th Betti number** $\beta_k = \dim H_k(\mathcal{K})$, counting the number of independent $k$-dimensional topological holes ($\beta_0$: connected components, $\beta_1$: loops/tunnels, $\beta_2$: voids).

### 2.2 Multiscale Filtrations: Vietoris–Rips vs. Čech

A **filtration** of a simplicial complex $\mathcal{K}$ is an ascending sequence of subcomplexes indexed by scale $\epsilon \ge 0$:
$$\emptyset = K_0 \subseteq K_1 \subseteq K_2 \subseteq \dots \subseteq K_m = \mathcal{K}$$

1. **Čech Complex $\check{C}(P, \epsilon)$**:
   A simplex $\sigma = [v_0, \dots, v_k] \in \check{C}(P, \epsilon)$ if and only if the closed Euclidean balls of radius $\epsilon$ centered at the vertices have non-empty common intersection:
   $$\bigcap_{i=0}^k B_\epsilon(v_i) \ne \emptyset$$
   **Nerve Theorem (Leray 1945):** The Čech complex $\check{C}(P, \epsilon)$ is homotopy equivalent to the continuous union of balls $\bigcup_{p \in P} B_\epsilon(p)$.
   *Computational drawback*: Checking multi-ball intersections in dimension $d$ requires exact minimal enclosing ball computations ($O(n^{k+1})$ combinatorial blowup).
2. **Vietoris–Rips Complex $\text{VR}(P, \epsilon)$**:
   A simplex $\sigma \in \text{VR}(P, \epsilon)$ if and only if all pairwise distances satisfy $\|u - v\|_2 \le \epsilon$ for all $u, v \in \sigma$. $\text{VR}(P, \epsilon)$ is the **clique (flag) complex** of the $\epsilon$-neighborhood graph.
   *Computational advantage*: Determined purely by pairwise distances; no higher-order continuous intersections needed.

**Theorem 2.1 (Topological Interleaving of Čech and Vietoris–Rips).** *For any point cloud $P \subset \mathbb{R}^d$ and $\epsilon \ge 0$:*
$$\check{C}(P, \epsilon) \subseteq \text{VR}(P, 2\epsilon) \subseteq \check{C}\left(P, \epsilon \sqrt{\frac{2d}{d+1}}\right)$$

### 2.3 Persistence Modules, Gabriel's Theorem, and Matrix Reduction

As scale advances from $K_i$ to $K_j$ ($i \le j$), the inclusion map $\iota: K_i \hookrightarrow K_j$ induces a linear homomorphism on homology groups:
$$f^{i,j}_k: H_k(K_i) \to H_k(K_j)$$
A **persistence module** $\mathbb{V} = \{ (V_i)_{i \in \mathbb{N}}, (\phi_{i,j})_{i \le j} \}$ is a quiver representation of type $A_m$:
$$V_0 \xrightarrow{\phi_{0,1}} V_1 \xrightarrow{\phi_{1,2}} V_2 \xrightarrow{\phi_{2,3}} \dots \xrightarrow{\phi_{m-1,m}} V_m$$

**Theorem 2.2 (Gabriel's Theorem & Interval Decomposition).** *Over a field $\mathbb{F}$, every finite-dimensional persistence module decomposes uniquely (up to isomorphism and permutation of summands) into a direct sum of elementary interval modules $\mathbb{I}[b_j, d_j)$:*
$$\mathbb{V} \cong \bigoplus_{j \in \mathcal{J}} \mathbb{I}[b_j, d_j)$$
Each interval $[b_j, d_j)$ records a topological feature born at filtration step $b_j$ and dying (becoming a boundary or merging with an older feature) at step $d_j$.

```
Algorithm: Standard Boundary Matrix Reduction (Edelsbrunner et al. 2002)
Input: Boundary matrix D of size m x m, where D[i, j] = 1 if sigma_i is a codimension-1 face of sigma_j
Output: Reduced matrix R and persistence pairs (birth, death)
1: Initialize R <- D, V <- I_m
2: for j = 1 to m do
3:     while low(j) is defined AND exists j' < j such that low(j') = low(j) do
4:         R[:, j] <- R[:, j] XOR R[:, j']  (column addition over F_2)
5:         V[:, j] <- V[:, j] XOR V[:, j']
6:     end while
7:     if low(j) is defined then
8:         Record persistence pair (low(j), j)  [Feature born at low(j), dies at j]
9:     end if
10: end for
```
- **Worst-Case Complexity**: $O(m^3)$ column operations.
- **Fast Matrix Multiplication**: Milosavljević, Morozov, and Skraba (*SoCG* 2011) proved that boundary matrix reduction for 2-complexes reduces to boolean matrix multiplication in $O(m^\omega)$ time ($\omega \approx 2.37$).
- **0D Persistence**: When restricted to connected components ($H_0$), Disjoint-Set Union-Find computes all persistence pairs in $O(m \alpha(n))$ time (**Elder Rule**).

---

## 3. Persistence Diagrams and Metric Stability

### 3.1 Persistence Diagrams and Bottleneck Distance

**Definition 3.1 (Persistence Diagram).** The $k$-th persistence diagram $\text{Dgm}_k(\mathcal{K})$ is a multiset of points in the extended half-plane $\overline{\mathbb{R}}^2$:
$$\text{Dgm}_k(\mathcal{K}) = \{ (b_j, d_j) : [b_j, d_j) \in \text{Interval Decomp} \} \cup \Delta$$
where $\Delta = \{ (x, x) : x \in \mathbb{R} \}$ is the diagonal, included with infinite multiplicity to permit matching of transient features.

```
                         PERSISTENCE DIAGRAM GEOMETRY
      Death (d)
         ^
         |             * (b_1, d_1) Persistent Feature (Large lifetime d - b)
         |
         |                   * (b_2, d_2)
         |               *  *  * (Topological Noise near diagonal)
         |             * *
         |            /
         |           /   Diagonal Delta: d = b (Infinite multiplicity)
         |          /
         +---------/----------------------------------> Birth (b)
```

**Definition 3.2 (Bottleneck Distance $W_\infty$).** For persistence diagrams $D_1, D_2$:
$$W_\infty(D_1, D_2) = \inf_{\gamma: D_1 \to D_2} \sup_{p \in D_1} \|p - \gamma(p)\|_\infty$$
where $\gamma$ ranges over all bijections between $D_1$ and $D_2$, and $\|(b_1, d_1) - (b_2, d_2)\|_\infty = \max(|b_1 - b_2|, |d_1 - d_2|)$.

### 3.2 The Stability Theorem

**Theorem 3.1 (Cohen-Steiner, Edelsbrunner, Harer 2007; Chazal et al. 2014).** *Let $f, g: X \to \mathbb{R}$ be continuous tame functions on a triangulable space $X$. Then the bottleneck distance between their sublevel-set persistence diagrams is upper-bounded by the uniform distance between the functions:*
$$W_\infty(\text{Dgm}(f), \text{Dgm}(g)) \le \|f - g\|_\infty = \sup_{x \in X} |f(x) - g(x)|$$

*Significance*: If experimental point cloud data is corrupted by noise of magnitude $\le \epsilon$, no point in the persistence diagram shifts by more than $\epsilon$. Topological features with lifetime $d - b > 2\epsilon$ are guaranteed to reflect genuine underlying manifold topology, not sampling noise!

---

## 4. Metric Embeddings and Dimension Reduction

### 4.1 Bourgain's Metric Embedding Theorem (1985)

Let $(X, d)$ be a finite metric space with $|X| = n$. An embedding $f: X \to \ell_p$ has **distortion $D \ge 1$** if there exists a scaling factor $s > 0$ such that for all $x, y \in X$:
$$\frac{1}{D} \cdot d(x, y) \le \|f(x) - f(y)\|_p \le d(x, y)$$

**Theorem 4.1 (Bourgain 1985).** *Every $n$-point metric space $(X, d)$ embeds into Hilbert space $\ell_2$ with distortion $O(\log n)$ using dimension $k = O(\log^2 n)$.*

```
                       BOURGAIN'S FRÉCHET EMBEDDING ARCHITECTURE
                       
    Scales: j = 0, 1, 2, ..., floor(log_2 n)
    At each scale j, sample m = O(log n) random subsets S_{j,k} subset X
    Each subset S_{j,k} contains each x in X independently with probability 2^(-j).
    
    Point x in X  ------------------------> Coordinate f_{j,k}(x) = dist(x, S_{j,k})
                                            = min_{s in S_{j,k}} d(x, s)
                                            
    Concatenate all (log n) * O(log n) coordinates:
    f(x) in R^(O(log^2 n))
```

*Proof Sketch:*
1. **Contraction (Upper Bound)**: By the triangle inequality, for any subset $S \subseteq X$ and points $x, y$:
   $$|\text{dist}(x, S) - \text{dist}(y, S)| \le d(x, y)$$
   Summing across all coordinates yields $\|f(x) - f(y)\|_2 \le \sqrt{k} \cdot d(x, y)$. After normalizing by $1/\sqrt{k}$, the mapping is 1-Lipschitz.
2. **Expansion (Lower Bound)**: For fixed $x, y \in X$, let $r = d(x, y)$. Consider concentric balls $B(x, 2^{-j} r)$ and $B(x, 2^{-(j-1)} r)$. By probabilistic analysis of the random subsets $S_{j,k}$, with constant probability $S_{j,k}$ contains a point inside $B(x, 2^{-j} r)$ and no point inside $B(y, 2^{-(j-1)} r)$.
3. Across the $\Theta(\log n)$ scales, these separations accumulate:
   $$\|f(x) - f(y)\|_2 \ge \Omega\left(\frac{1}{\log n}\right) d(x, y)$$
   Hence, the distortion is $O(\log n)$. $\blacksquare$

**Optimality:** Linial, London, and Rabinovich (1995) proved that **expander graphs** require $\Omega(\log n)$ distortion to embed into $\ell_2$, confirming Bourgain's theorem is strictly tight.

### 4.2 The Johnson–Lindenstrauss (JL) Lemma

**Theorem 4.2 (Johnson & Lindenstrauss 1984).** *Given $\epsilon \in (0, 1)$ and any set $P \subset \mathbb{R}^D$ of $n$ points, let:*
$$k \ge \frac{8 \ln n}{\epsilon^2}$$
*There exists a linear map $f: \mathbb{R}^D \to \mathbb{R}^k$ such that for all $u, v \in P$:*
$$(1 - \epsilon) \|u - v\|_2^2 \le \|f(u) - f(v)\|_2^2 \le (1 + \epsilon) \|u - v\|_2^2$$

*Proof.* Let $A \in \mathbb{R}^{k \times D}$ be a random matrix with entries $A_{i,j} \sim \mathcal{N}(0, 1/k)$.
Let $x = \frac{u - v}{\|u - v\|_2}$ be a unit vector in $\mathbb{R}^D$.
The projection $y = A x \in \mathbb{R}^k$ has components $y_i = \sum_{j=1}^D A_{i,j} x_j$.
Since linear combinations of independent Gaussians are Gaussian, $y_i \sim \mathcal{N}(0, 1/k)$ are i.i.d.
The squared Euclidean norm is:
$$\|A x\|_2^2 = \sum_{i=1}^k y_i^2 = \frac{1}{k} \sum_{i=1}^k Z_i^2 = \frac{1}{k} \chi_k^2$$
where $\chi_k^2$ is a chi-squared random variable with $k$ degrees of freedom ($\mathbb{E}[\|A x\|_2^2] = 1$).
By standard Chernoff tail bounds for chi-squared distributions:
$$\Pr\left[ \left| \|A x\|_2^2 - 1 \right| \ge \epsilon \right] \le 2 e^{-\frac{k}{4}(\epsilon^2 - \epsilon^3)} \le 2 e^{-k \epsilon^2 / 8}$$
For $k \ge \frac{8 \ln n + 2 \ln(1/\delta)}{\epsilon^2}$, this probability is at most $\frac{2 \delta}{n^2}$.
Applying the union bound over all $\binom{n}{2} = \frac{n(n-1)}{2} < \frac{n^2}{2}$ pairs of points in $P$:
$$\Pr\left[ \exists u, v \in P : \left| \frac{\|A u - A v\|_2^2}{\|u - v\|_2^2} - 1 \right| \ge \epsilon \right] < \binom{n}{2} \cdot \frac{2 \delta}{n^2} < \delta$$
Setting $\delta = 1/n$ ensures success with probability at least $1 - 1/n$. $\blacksquare$

### 4.3 The Fast Johnson–Lindenstrauss Transform (FJLT)

Computing $A x$ for a dense Gaussian matrix $A \in \mathbb{R}^{k \times D}$ takes $O(k D)$ arithmetic operations. For large $D$, this dominates processing time.

**Ailon & Chazelle (2006) FJLT Construction:**
Factor the projection matrix as:
$$\Phi = P \cdot H \cdot D$$
1. $D \in \mathbb{R}^{D \times D}$ is a diagonal matrix with independent Rademacher entries $D_{i,i} \in \{-1, +1\}$ with probability $1/2$. (Randomizes signs).
2. $H \in \mathbb{R}^{D \times D}$ is the normalized **Walsh–Hadamard matrix** ($H_{i,j} = \pm D^{-1/2}$). Multiplications $H x$ are computed in $O(D \log D)$ time using the Fast Hadamard Transform (FFT).
3. $P \in \mathbb{R}^{k \times D}$ is a **sparse projection matrix** where each entry is non-zero with probability $q = O(\epsilon^{-1} \log^2 n / D)$.
- **Total Projection Runtime**: Reduced from $O(k D)$ to:
  $$O\left(D \log D + \frac{\epsilon^{-1} \log^2 n}{D} \cdot k D\right) = O(D \log D + k^3)$$

---

## 5. Computational Geometry: Voronoi Diagrams and Delaunay Triangulations

### 5.1 Duality and The Empty Circumsphere Property

Let $P = \{p_1, \dots, p_n\} \subset \mathbb{R}^d$ be a set of sites.
- **Voronoi Cell**:
  $$\text{Vor}(p_i) = \{ x \in \mathbb{R}^d : \|x - p_i\|_2 \le \|x - p_j\|_2 \ \forall j \ne i \}$$
- **Delaunay Triangulation $\text{Del}(P)$**: The geometric dual of the Voronoi diagram. Vertices $p_i, p_j$ share an edge in $\text{Del}(P)$ if and only if their Voronoi cells share a $(d-1)$-dimensional facet.

**Theorem 5.1 (Empty Circumsphere Characterization).** *A simplex $\sigma = [v_0, \dots, v_k]$ belongs to the Delaunay triangulation $\text{Del}(P)$ if and only if there exists a sphere $S \subset \mathbb{R}^d$ passing through all vertices of $\sigma$ whose interior contains no point of $P$ ($S \cap P = \{v_0, \dots, v_k\}$).*

```
                          VORONOI / DELAUNAY DUALITY
                          
             \         /                          * p_1
              \ Vor(1)/                          / \
               \     /                          /   \  Delaunay
                \   /                          /     \ Triangulation
                 \ /       Voronoi Edge       /       \
      ------------*--------------------------*---------*
                 / \                         p_2       p_3
                /   \
               /Vor(2\Vor(3)
              /       \
```

### 5.2 Fortune's Sweep-Line Algorithm in 2D ($O(n \log n)$)

In 1987, Steven Fortune invented the sweep-line algorithm for 2D Voronoi diagrams, avoiding non-local circular dependency using a parabolic wavefront:
- As the horizontal sweep line $L: y = y_0$ moves downward, the locus of points equidistant from a site $p_i$ and the sweep line $L$ is a **parabola**.
- The lower envelope of these parabolas forms the **beach line**.
- Two types of priority queue events drive the sweep:
  1. **Site Event**: Sweep line reaches a new site $p_i$. A new parabolic arc is inserted into the beach line binary search tree ($O(\log n)$).
  2. **Circle Event**: Three consecutive arcs on the beach line define a circle tangent to the sweep line from above. When the sweep line hits the bottom of this circle, the middle arc shrinks to zero and disappears, creating a Voronoi vertex!
- **Total Runtime**: Exactly $2n$ site events and at most $2n - 5$ circle events. Total runtime is $O(n \log n)$ using $O(n)$ working space.

### 5.3 Parabolic Lifting and Convex Hulls in Higher Dimensions

How do we compute Delaunay triangulations in $\mathbb{R}^d$ for $d \ge 3$?

**The Parabolic Lifting Map $\Pi: \mathbb{R}^d \to \mathbb{R}^{d+1}$:**
$$\Pi(x_1, \dots, x_d) = \left( x_1, \dots, x_d, \sum_{i=1}^d x_i^2 \right) = (x, \|x\|_2^2)$$
Points in $\mathbb{R}^d$ are projected onto the paraboloid of revolution in $\mathbb{R}^{d+1}$.

```
                 PARABOLIC LIFTING TO CONVEX HULL IN R^(d+1)
      x_(d+1)
         ^                    * Lifted point Pi(p_2)
         |     * Pi(p_1)     /
         |      \           /
         |       \  Lower  /     * Pi(p_3)
         |        \ Convex/     /
         |         \ Hull/     /
         |          \   /     /
         +-----------\-/-----/--------------------> x_1, ..., x_d
                      v
             Project lower hull facets downward to R^d
             ===> Exact Delaunay Triangulation Del(P)!
```

**Theorem 5.2 (Lifting Equivalence).** *A simplex $\sigma = [v_0, \dots, v_d]$ belongs to $\text{Del}(P)$ in $\mathbb{R}^d$ if and only if the lifted points $[\Pi(v_0), \dots, \Pi(v_d)]$ form a facet of the **lower convex hull** of $\Pi(P)$ in $\mathbb{R}^{d+1}$.*
- **McMullen's Upper Bound Theorem**: The complexity of the Delaunay triangulation of $n$ points in $\mathbb{R}^d$ is:
  $$\Theta\left( n^{\lceil d/2 \rceil} \right)$$
  In 2D: $O(n)$ simplices. In 3D: $O(n^2)$ simplices.

---

## 6. Optimal Transport, Earth Mover's Distance, and Sinkhorn's Algorithm

### 6.1 Monge vs. Kantorovich Formulations

Given two probability distributions $\mu, \nu$ with cost metric $c(x, y) = \|x - y\|$:
1. **Monge's Formulation (1781)**: Find a deterministic map $T: X \to Y$ pushing $\mu$ forward to $\nu$ ($T_\# \mu = \nu$) minimizing $\int c(x, T(x)) d\mu(x)$. Monge's problem is non-convex and often has no solution (e.g., splitting a Dirac mass).
2. **Kantorovich's Formulation (1942)**: Relax to joint couplings $\pi \in \Pi(\mu, \nu)$:
   $$\text{OT}(\mu, \nu) = \min_{\pi \in \Pi(\mu, \nu)} \int_{X \times Y} c(x, y) \, d\pi(x, y)$$
   where $\Pi(\mu, \nu) = \{ \pi : \int_Y d\pi(x, y) = \mu(x), \ \int_X d\pi(x, y) = \nu(y) \}$.

**Kantorovich–Rubinstein Duality (1-Wasserstein / EMD):**
$$W_1(\mu, \nu) = \sup_{\|f\|_{\text{Lip}} \le 1} \left( \mathbb{E}_{X \sim \mu}[f(X)] - \mathbb{E}_{Y \sim \nu}[f(Y)] \right)$$

### 6.2 Entropic Regularization & Sinkhorn's Algorithm (Cuturi 2013)

For discrete histograms $a \in \Delta_n, b \in \Delta_m$ and cost matrix $C \in \mathbb{R}_+^{n \times m}$, exact OT is a linear program solvable in $O(n^3 \log n)$ time.

Marco Cuturi (NeurIPS 2013) introduced **Entropic Regularization**:
$$\min_{P \in U(a, b)} \langle P, C \rangle - \gamma H(P)$$
where $U(a, b) = \{ P \in \mathbb{R}_+^{n \times m} : P \mathbf{1}_m = a, P^T \mathbf{1}_n = b \}$ and $H(P) = - \sum_{i,j} P_{ij} (\log P_{ij} - 1)$.

**Theorem 6.1 (Sinkhorn Representation).** *The unique optimal regularized transport plan $P^*$ has the form:*
$$P^* = \text{diag}(u) \cdot K \cdot \text{diag}(v), \quad \text{where } K_{i,j} = \exp\left(-\frac{C_{i,j}}{\gamma}\right)$$
*for positive scaling vectors $u \in \mathbb{R}_+^n$ and $v \in \mathbb{R}_+^m$.*

```
Algorithm: Sinkhorn-Knopp Matrix Scaling
Input: Histograms a in R^n, b in R^m, Kernel K = exp(-C / gamma)
1: Initialize v <- 1_m
2: repeat
3:     u <- a ./ (K * v)       (element-wise division)
4:     v <- b ./ (K^T * u)
5: until convergence (||u .* (K*v) - a||_1 < tolerance)
6: return P* = diag(u) * K * diag(v)
```
- **Complexity**: Every iteration consists purely of matrix-vector multiplications ($O(n m)$ operations), perfectly parallelizable on modern GPUs.
- **Convergence**: Contraction mapping under **Hilbert's Projective Metric**:
  $$d_{\mathcal{H}}(x, y) = \ln \left( \max_{i,j} \frac{x_i y_j}{x_j y_i} \right)$$
  converging linearly in $O(\gamma^{-2} \log(1/\epsilon))$ iterations.

---

## 7. Real-World Systems, Grounding, and Pedagogical Context

### 7.1 Industrial Deployment & Real-World Implementations

1. **Single-Cell Genomics & Developmental Biology**:
   - **Waddington-OT**: Uses optimal transport to reconstruct the developmental trajectories of billions of differentiating stem cells from time-stamped scRNA-seq distributions.
   - **Ripser & Giotto-tda**: Compute persistent homology signatures of cancer biopsy cell spatial graphs, outperforming classical convolutional features in predicting metastatic recurrence.
2. **Autonomous Driving & Robotics Point Clouds**:
   - **Fast Voronoi / Delaunay**: Tesla Autopilot and Waymo perception stacks construct real-time 3D Delaunay tessellations over LiDAR point clouds to extract free-space navigational corridors and detect road boundaries.
3. **Generative Modeling (WGAN / WGAN-GP)**:
   - Arjovsky et al. (2017) replaced cross-entropy loss in GANs with the Kantorovich–Rubinstein 1-Wasserstein dual distance, stabilizing training dynamics and preventing mode collapse.
4. **Vector Search & High-Dimensional Databases**:
   - Milvus, FAISS (Meta), and Pinecone utilize Fast Johnson–Lindenstrauss random projections and Voronoi cell inverted file indexing (IVF-PQ) to execute sub-millisecond nearest neighbor queries across billions of embedding vectors.

### 7.2 Proven Theorems vs. Major Open Questions

| Question / Conjecture | Status | Implications & Frontiers |
| :--- | :--- | :--- |
| **Lower Bound for Persistent Homology Computation** | **Open** | Classical persistence is $O(m^3)$; 2-complex persistence is $O(m^\omega)$ via fast matrix multiplication. Whether persistent homology for general complexes can be computed in strictly $o(m^\omega)$ time without full matrix reduction is open. |
| **Multi-Parameter Persistence Representation Wildness** | **Active Frontier** | Single-parameter persistence yields complete interval barcodes by Gabriel's Theorem. Over $\mathbb{N}^2$ (bivariate filtrations by density and scale), quiver representation type is **wild** (Carlsson & Zomorodian 2009); no complete discrete barcode exists. Developing stable computable invariants (Hilbert functions, rank invariants) is a premier frontier. |
| **Exact Near-Linear Time Earth Mover's Distance** | **Partially Resolved** | While Sinkhorn achieves near-linear time for regularized OT, computing *exact* unregularized EMD in $O(n^{1 + o(1)})$ time in general metric spaces remains an open quest. |

---

## 8. Foundational Literature and Landmark Citations

### Essential Reference Books
- **Herbert Edelsbrunner and John L. Harer**, *Computational Topology: An Introduction*, American Mathematical Society, 2010.
- **Mark de Berg, Otfried Cheong, Marc van Kreveld, and Mark Overmars**, *Computational Geometry: Algorithms and Applications*, 3rd Edition, Springer, 2008.
- **Gabriel Peyré and Marco Cuturi**, *Computational Optimal Transport: With Applications to Data Science*, *Foundations and Trends in Machine Learning*, 11(5–6):355–607, 2019.
- **Jiří Matoušek**, *Lectures on Discrete Geometry*, Graduate Texts in Mathematics, Springer, 2002.

### Landmark Papers with DOIs
1. **H. Edelsbrunner, D. Letscher, and A. Zomorodian**, *Topological Persistence and Simplification*, *Discrete & Computational Geometry*, 28(4):511–533, 2002. `DOI:10.1007/s00453-001-0088-3`
2. **G. Carlsson**, *Topology and Data*, *Bulletin of the American Mathematical Society*, 46(2):255–308, 2009. `DOI:10.1090/S0273-0979-09-01249-X`
3. **D. Cohen-Steiner, H. Edelsbrunner, and J. Harer**, *Stability of Persistence Diagrams*, *Discrete & Computational Geometry*, 37(1):103–120, 2007. `DOI:10.1007/s00453-006-0112-8`
4. **J. Bourgain**, *On Lipschitz Embedding of Finite Metric Spaces in Hilbert Space*, *Israel Journal of Mathematics*, 52(1–2):46–52, 1985. `DOI:10.1007/BF02774392`
5. **W. B. Johnson and J. Lindenstrauss**, *Extensions of Lipschitz Mappings into a Hilbert Space*, *Contemporary Mathematics*, 26:189–206, 1984. `DOI:10.1090/conm/026/737400`
6. **N. Ailon and B. Chazelle**, *Approximate Nearest Neighbors in Sublinear Time and the Fast Johnson-Lindenstrauss Transform*, STOC 2006, pp. 557–563. `DOI:10.1145/1132516.1132597`
7. **S. Fortune**, *A Sweepline Algorithm for Voronoi Diagrams*, *Algorithmica*, 2(1–4):153–174, 1987. `DOI:10.1007/BF01840357`
8. **M. Cuturi**, *Sinkhorn Distances: Lightspeed Computation of Optimal Transport*, *Advances in Neural Information Processing Systems (NeurIPS)*, 26:2292–2300, 2013. `DOI:10.5555/2999611.2999792`
9. **U. Bauer**, *Ripser: Efficient Computation of Vietoris-Rips Persistence Barcodes*, *Journal of Applied and Computational Topology*, 5(3):391–423, 2021. `DOI:10.1007/s41468-021-00073-4`

---

## 9. Exercises with Fully Worked Solutions

### Exercise 1: Boundary Matrix Reduction Execution
**Problem**: Consider a simplicial complex filtration with 6 simplices ordered by addition time:
1. Vertex $v_1$ (time 0)
2. Vertex $v_2$ (time 1)
3. Vertex $v_3$ (time 2)
4. Edge $e_1 = [v_1, v_2]$ (time 3)
5. Edge $e_2 = [v_2, v_3]$ (time 4)
6. Edge $e_3 = [v_1, v_3]$ (time 5)
1. Write the initial $6 \times 6$ boundary matrix $D$ over $\mathbb{F}_2$.
2. Perform column reduction to compute $R$.
3. Extract all persistence pairs $(b, d)$ for $H_0$ and $H_1$.

<details>
<summary>Solution</summary>

**Step 1: Initial Boundary Matrix $D$:**
Simplices are ordered $v_1 (1), v_2 (2), v_3 (3), e_1 (4), e_2 (5), e_3 (6)$.
- $\partial(v_1) = \partial(v_2) = \partial(v_3) = 0$.
- $\partial(e_1) = v_1 + v_2$ (rows 1 and 2).
- $\partial(e_2) = v_2 + v_3$ (rows 2 and 3).
- $\partial(e_3) = v_1 + v_3$ (rows 1 and 3).

$$D = \begin{pmatrix}
0 & 0 & 0 & 1 & 0 & 1 \\
0 & 0 & 0 & 1 & 1 & 0 \\
0 & 0 & 0 & 0 & 1 & 1 \\
0 & 0 & 0 & 0 & 0 & 0 \\
0 & 0 & 0 & 0 & 0 & 0 \\
0 & 0 & 0 & 0 & 0 & 0
\end{pmatrix}$$

**Step 2: Column Reduction Process:**
- Columns 1, 2, 3 have no non-zero entries: $\text{low}(1) = \text{low}(2) = \text{low}(3) = \emptyset$.
- Column 4: Non-zero entries at row 1 and row 2. Lowest one is $\text{low}(4) = 2$. No preceding column has $\text{low} = 2$. Done.
- Column 5: Non-zero entries at row 2 and row 3. Lowest one is $\text{low}(5) = 3$. No preceding column has $\text{low} = 3$. Done.
- Column 6: Non-zero entries at row 1 and row 3. Lowest one is $\text{low}(6) = 3$.
  - Collision! $\text{low}(5) = 3 = \text{low}(6)$.
  - Add column 5 to column 6 over $\mathbb{F}_2$:
    $$R[:, 6] \leftarrow R[:, 6] \oplus R[:, 5] = \begin{pmatrix} 1 \\ 0 \\ 1 \\ 0 \\ 0 \\ 0 \end{pmatrix} \oplus \begin{pmatrix} 0 \\ 1 \\ 1 \\ 0 \\ 0 \\ 0 \end{pmatrix} = \begin{pmatrix} 1 \\ 1 \\ 0 \\ 0 \\ 0 \\ 0 \end{pmatrix}$$
  - New lowest one is row 2: $\text{low}(6) = 2$.
  - Collision! $\text{low}(4) = 2 = \text{low}(6)$.
  - Add column 4 to column 6 over $\mathbb{F}_2$:
    $$R[:, 6] \leftarrow R[:, 6] \oplus R[:, 4] = \begin{pmatrix} 1 \\ 1 \\ 0 \\ 0 \\ 0 \\ 0 \end{pmatrix} \oplus \begin{pmatrix} 1 \\ 1 \\ 0 \\ 0 \\ 0 \\ 0 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ 0 \\ 0 \\ 0 \\ 0 \end{pmatrix}$$
  - Column 6 becomes identically 0! $\text{low}(6) = \emptyset$.

**Reduced Matrix $R$:**
$$R = \begin{pmatrix}
0 & 0 & 0 & 1 & 0 & 0 \\
0 & 0 & 0 & 1 & 1 & 0 \\
0 & 0 & 0 & 0 & 1 & 0 \\
0 & 0 & 0 & 0 & 0 & 0 \\
0 & 0 & 0 & 0 & 0 & 0 \\
0 & 0 & 0 & 0 & 0 & 0
\end{pmatrix}$$

**Step 3: Persistence Extraction:**
- Column 4: $\text{low}(4) = 2 \implies$ edge $e_1$ kills component born at $v_2$. Persistence pair: **$(1, 3) \in \text{Dgm}_0$**.
- Column 5: $\text{low}(5) = 3 \implies$ edge $e_2$ kills component born at $v_3$. Persistence pair: **$(2, 4) \in \text{Dgm}_0$**.
- Column 1: never killed $\implies$ **$(0, \infty) \in \text{Dgm}_0$** (the persistent connected component).
- Column 6: $\text{low}(6) = \emptyset$ (reduced to zero), meaning edge $e_3$ closed an independent 1-cycle ($e_1 + e_2 + e_3$). Since there are no 2-simplices (triangles) to kill it, this cycle never dies!
  Persistence pair: **$(5, \infty) \in \text{Dgm}_1$**. $\blacksquare$
</details>

---

### Exercise 2: Johnson–Lindenstrauss Dimension Calculation
**Problem**: A machine learning dataset consists of $n = 1,000,000$ points in $\mathbb{R}^{50,000}$. We wish to project the dataset into $\mathbb{R}^k$ such that all pairwise Euclidean distances are preserved within a relative error of $\pm 10\%$ ($\epsilon = 0.10$) with failure probability at most $\delta = 10^{-4}$.
1. Using the Johnson–Lindenstrauss bound $k \ge \frac{4 \ln(n^2 / \delta)}{\epsilon^2 / 2 - \epsilon^3 / 3}$, calculate a sufficient target dimension $k$.
2. What is the compression ratio $D / k$?

<details>
<summary>Solution</summary>

**Step 1: Calculate Target Dimension $k$:**
Given:
- $n = 10^6 \implies n^2 = 10^{12}$
- $\delta = 10^{-4} \implies \frac{n^2}{\delta} = \frac{10^{12}}{10^{-4}} = 10^{16}$
- $\ln(10^{16}) = 16 \ln(10) \approx 16 \times 2.302585 = 36.8414$
- Numerator: $4 \ln(n^2 / \delta) \approx 4 \times 36.8414 = 147.365$
- Denominator:
  $$\frac{\epsilon^2}{2} - \frac{\epsilon^3}{3} = \frac{(0.10)^2}{2} - \frac{(0.10)^3}{3} = \frac{0.01}{2} - \frac{0.001}{3} = 0.005 - 0.0003333 = 0.0046667$$
- Target dimension:
  $$k \ge \frac{147.365}{0.0046667} \approx 31,578$$
(Alternatively, using the classical simplified bound $k = \frac{8 \ln n}{\epsilon^2} = \frac{8 \times 13.8155}{0.01} \approx 11,052$).

**Step 2: Compression Ratio:**
Original dimension $D = 50,000$.
Target dimension $k \approx 31,578$ (or $\approx 11,052$ under simplified constant).
Notice that $k$ is completely independent of the original dimension $D = 50,000$ and depends only logarithmically on the dataset size $n$! $\blacksquare$
</details>

---

### Exercise 3: Sinkhorn Kernel Scaling Step
**Problem**: Consider two 2-point distributions $a = [0.5, 0.5]^T$ and $b = [0.5, 0.5]^T$ with cost matrix:
$$C = \begin{pmatrix} 0 & 2 \\ 2 & 0 \end{pmatrix}$$
Set regularization parameter $\gamma = 2$.
1. Compute the Gibbs kernel $K = \exp(-C / \gamma)$.
2. Initializing $v = [1, 1]^T$, execute one full iteration of Sinkhorn scaling (computing $u$ and updating $v$).
3. Verify that the row sums of $P = \text{diag}(u) K \text{diag}(v)$ match $a$.

<details>
<summary>Solution</summary>

**Step 1: Compute Gibbs Kernel $K$:**
$$\frac{C}{\gamma} = \begin{pmatrix} 0/2 & 2/2 \\ 2/2 & 0/2 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$$
$$K = \exp\left(-\frac{C}{\gamma}\right) = \begin{pmatrix} e^0 & e^{-1} \\ e^{-1} & e^0 \end{pmatrix} = \begin{pmatrix} 1 & e^{-1} \\ e^{-1} & 1 \end{pmatrix} \approx \begin{pmatrix} 1 & 0.3679 \\ 0.3679 & 1 \end{pmatrix}$$

**Step 2: First Sinkhorn Iteration:**
Given $v = [1, 1]^T$:
1. Compute $K v$:
   $$K v = \begin{pmatrix} 1 & e^{-1} \\ e^{-1} & 1 \end{pmatrix} \begin{pmatrix} 1 \\ 1 \end{pmatrix} = \begin{pmatrix} 1 + e^{-1} \\ 1 + e^{-1} \end{pmatrix} \approx \begin{pmatrix} 1.3679 \\ 1.3679 \end{pmatrix}$$
2. Compute $u = a \oslash (K v)$:
   $$u_1 = \frac{0.5}{1 + e^{-1}} \approx \frac{0.5}{1.3679} \approx 0.3655, \quad u_2 = 0.3655$$
3. Compute $K^T u$:
   $$K^T u = \begin{pmatrix} 1 & e^{-1} \\ e^{-1} & 1 \end{pmatrix} \begin{pmatrix} 0.3655 \\ 0.3655 \end{pmatrix} = \begin{pmatrix} 0.3655(1 + e^{-1}) \\ 0.3655(1 + e^{-1}) \end{pmatrix} = \begin{pmatrix} 0.5 \\ 0.5 \end{pmatrix}$$
4. Compute updated $v = b \oslash (K^T u)$:
   $$v = \begin{pmatrix} 0.5 / 0.5 \\ 0.5 / 0.5 \end{pmatrix} = \begin{pmatrix} 1 \\ 1 \end{pmatrix}$$
Notice $v$ remains $[1, 1]^T$ because the problem is completely symmetric!

**Step 3: Verification of Row and Column Sums:**
$$P = \text{diag}(u) K \text{diag}(v) = 0.3655 \begin{pmatrix} 1 & 0.3679 \\ 0.3679 & 1 \end{pmatrix} = \begin{pmatrix} 0.3655 & 0.1345 \\ 0.1345 & 0.3655 \end{pmatrix}$$
- Row sums:
  - Row 1: $0.3655 + 0.1345 = 0.5000 = a_1$.
  - Row 2: $0.1345 + 0.3655 = 0.5000 = a_2$.
- Column sums:
  - Col 1: $0.3655 + 0.1345 = 0.5000 = b_1$.
  - Col 2: $0.1345 + 0.3655 = 0.5000 = b_2$.
The transport plan has converged in a single iteration to the exact optimal regularized solution. $\blacksquare$
</details>
