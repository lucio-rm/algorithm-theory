# Stage 03 Branch 08: Computational Geometry, Metric Embeddings, and Topological Data Analysis

**Stage**: `03 — Beyond Theory of Algorithms (Foundational & Adjacent Branches)`  
**Branch Code**: `03.08` (Branch `08` of `05–08`)  
**Prerequisites**: [`01-core-tda/`](../../01-core-tda/), [`02-advanced-tda/`](../../02-advanced-tda/), [`03-beyond-tda/other-fields/computational-topology-and-persistent-homology.md`](../other-fields/computational-topology-and-persistent-homology.md)  
**Rarity Index**: Level 5 (5/5 — Graduate & Research Geometric Frontier)  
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

#### Step D: Worked Numerical Execution of 6-Simplex Boundary Matrix Column Reduction

Consider a filtered simplicial complex $\mathcal{K}$ on 3 vertices $\{v_0, v_1, v_2\}$ with 6 simplices ordered by filtration time:
1. $\sigma_1 = [v_0]$ at $t = 0.0$ (0-simplex)
2. $\sigma_2 = [v_1]$ at $t = 0.0$ (0-simplex)
3. $\sigma_3 = [v_2]$ at $t = 0.0$ (0-simplex)
4. $\sigma_4 = [v_0, v_1]$ at $t = 1.0$ (1-simplex, edge $e_{01}$)
5. $\sigma_5 = [v_1, v_2]$ at $t = 1.0$ (1-simplex, edge $e_{12}$)
6. $\sigma_6 = [v_0, v_2]$ at $t = 1.414$ (1-simplex, edge $e_{02}$)

**1. Initial Boundary Matrix $\partial$ over $\mathbb{Z}_2$:**
Columns index simplices $\sigma_j$; rows index boundary faces $\sigma_i$:
$$\partial = \begin{pmatrix}
0 & 0 & 0 & 1 & 0 & 1 \\
0 & 0 & 0 & 1 & 1 & 0 \\
0 & 0 & 0 & 0 & 1 & 1 \\
0 & 0 & 0 & 0 & 0 & 0 \\
0 & 0 & 0 & 0 & 0 & 0 \\
0 & 0 & 0 & 0 & 0 & 0
\end{pmatrix}$$
- Column 1 ($\sigma_1$): empty $\implies \operatorname{low}(1) = \text{undefined}$.
- Column 2 ($\sigma_2$): empty $\implies \operatorname{low}(2) = \text{undefined}$.
- Column 3 ($\sigma_3$): empty $\implies \operatorname{low}(3) = \text{undefined}$.
- Column 4 ($\sigma_4$): entries at rows 1 and 2 $\implies \operatorname{low}(4) = 2$.
- Column 5 ($\sigma_5$): entries at rows 2 and 3 $\implies \operatorname{low}(5) = 3$.
- Column 6 ($\sigma_6$): entries at rows 1 and 3 $\implies \operatorname{low}(6) = 3$.

**2. Column Reduction Over $\mathbb{Z}_2$:**
- For $j = 1, 2, 3$: Columns are empty, no reductions.
- For $j = 4$: $\operatorname{low}(4) = 2$. No previous column has $\operatorname{low} = 2$. Record pair $(\sigma_2, \sigma_4)$: $H_0$ feature born at $t=0.0$ dies at $t=1.0$.
- For $j = 5$: $\operatorname{low}(5) = 3$. No previous column has $\operatorname{low} = 3$. Record pair $(\sigma_3, \sigma_5)$: $H_0$ feature born at $t=0.0$ dies at $t=1.0$.
- For $j = 6$: $\operatorname{low}(6) = 3$. Collision with column 5 ($\operatorname{low}(5) = 3$)!
  - Add column 5 to column 6 over $\mathbb{Z}_2$:
    $$\operatorname{Col}(6) \leftarrow \operatorname{Col}(6) \oplus \operatorname{Col}(5) = \begin{pmatrix} 1 \\ 0 \\ 1 \\ 0 \\ 0 \\ 0 \end{pmatrix} \oplus \begin{pmatrix} 0 \\ 1 \\ 1 \\ 0 \\ 0 \\ 0 \end{pmatrix} = \begin{pmatrix} 1 \\ 1 \\ 0 \\ 0 \\ 0 \\ 0 \end{pmatrix}$$
  - Now, non-zero entries in updated column 6 are at rows 1 and 2 $\implies \operatorname{low}(6) = 2$.
  - Collision with column 4 ($\operatorname{low}(4) = 2$)!
  - Add column 4 to column 6:
    $$\operatorname{Col}(6) \leftarrow \operatorname{Col}(6) \oplus \operatorname{Col}(4) = \begin{pmatrix} 1 \\ 1 \\ 0 \\ 0 \\ 0 \\ 0 \end{pmatrix} \oplus \begin{pmatrix} 1 \\ 1 \\ 0 \\ 0 \\ 0 \\ 0 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ 0 \\ 0 \\ 0 \\ 0 \end{pmatrix}$$
  - Column 6 has completely reduced to zero! $\operatorname{low}(6) = \text{undefined}$.
  - Since column 6 is a 1-cycle that was NOT killed, $\sigma_6$ creates an essential 1-dimensional cycle (loop)!

**3. Output Persistence Barcodes:**
- **$H_0$ (Connected Components):**
  - $[\text{birth}(\sigma_2), \text{death}(\sigma_4)) = [0.0, 1.0)$
  - $[\text{birth}(\sigma_3), \text{death}(\sigma_5)) = [0.0, 1.0)$
  - $[\text{birth}(\sigma_1), \infty) = [0.0, \infty)$ (essential connected component)
- **$H_1$ (1-Cycles):**
  - $[\text{birth}(\sigma_6), \infty) = [1.414, \infty)$ (essential 1-hole formed by triangle cycle).
This matches the exact barcode intervals output by `geometry_and_tda.py`!

#### Step K: Complexity Derivation — Worst-Case Reduction vs. Empirical Near-Linearity

**1. Worst-Case Matrix Reduction Complexity:**
Let $m$ be the total number of simplices in the filtration.
In the standard algorithm:
- There are $m$ columns.
- For column $j$, there are at most $j - 1$ previous columns that can trigger a cancellation of $\operatorname{low}(j)$.
- In each elimination step, two sparse or dense bit-vectors of length $m$ are added (XORed) over $\mathbb{Z}_2$, taking $O(m)$ bit operations.
- The maximum number of column operations is $\sum_{j=1}^m j = O(m^2)$.
- Multiplying by $O(m)$ cost per column addition gives:
  $$T_{\text{worst}}(m) = O(m^3)$$
Morozov (2005) constructed explicit "comb" filtrations where a cascade of column eliminations forces $\Theta(m^3)$ bit operations.

**2. Empirical Near-Linearity in Practical Point Clouds:**
In typical geometric applications (e.g. Ripser, PHAT):
- Most cycles created in the Vietoris-Rips or alpha filtration die almost immediately (local short-lived pairs where $\text{death} - \text{birth} \approx 0$).
- By employing the **clearing optimization** (Chen & Kerber 2011), any simplex that serves as a death simplex in dimension $k$ can be immediately cleared in dimension $k+1$ without computing its boundary reduction.
- Dual cohomology reduction (de Silva, Morozov & Vejdemo-Johansson 2011) processes columns from right to left, reducing empirical running time on geometric data from $O(m^3)$ to nearly **linear**: $O(m^{1.1 - 1.3})$. $\blacksquare$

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

#### Step I & J: Complete Proof of the Bottleneck Stability Theorem via Box-Interleaving

**Theorem 3.1.1 (Algebraic Stability and Bottleneck Interleaving).**
Let $f, g: X \to \mathbb{R}$ be tame continuous functions on a topological space $X$, with $\|f - g\|_\infty = \epsilon$.
Then $d_B(\operatorname{Dgm}(f), \operatorname{Dgm}(g)) \le \epsilon$.

*Complete Rigorous Proof:*
1. **Regularity Assumptions (Step I):**
   - The topological space $X$ is triangulable and compact.
   - Functions $f, g$ are tame: for every $a \in \mathbb{R}$, the homology groups $H_k(f^{-1}(-\infty, a])$ are finite-dimensional, and critical values where homology changes are discrete and finite in number.
   - Let $\epsilon = \|f - g\|_\infty = \sup_{x \in X} |f(x) - g(x)|$.
2. **Sublevel Set Inclusions:**
   For any threshold $a \in \mathbb{R}$ and any point $x \in X$:
   $$f(x) \le a \implies g(x) \le f(x) + |g(x) - f(x)| \le a + \epsilon$$
   $$g(x) \le a \implies f(x) \le g(x) + |f(x) - g(x)| \le a + \epsilon$$
   Consequently, the sublevel sets satisfy the mutual geometric inclusions:
   $$f^{-1}(-\infty, a] \subseteq g^{-1}(-\infty, a + \epsilon] \subseteq f^{-1}(-\infty, a + 2\epsilon]$$
3. **Induced Persistence Module Homomorphisms:**
   Applying the homology functor $H_k(\cdot)$ with field coefficients, the inclusions induce linear maps:
   $$\phi_a: H_k(f^{-1}(-\infty, a]) \to H_k(g^{-1}(-\infty, a + \epsilon])$$
   $$\psi_a: H_k(g^{-1}(-\infty, a]) \to H_k(f^{-1}(-\infty, a + \epsilon])$$
4. **Commutative Interleaving Triangles:**
   Because the composition of topological inclusions is the standard inclusion map:
   $$f^{-1}(-\infty, a] \hookrightarrow g^{-1}(-\infty, a + \epsilon] \hookrightarrow f^{-1}(-\infty, a + 2\epsilon]$$
   The induced homology maps factorize the internal persistence maps:
   $$\psi_{a+\epsilon} \circ \phi_a = f_k^{a, a+2\epsilon}, \qquad \phi_{a+\epsilon} \circ \psi_a = g_k^{a, a+2\epsilon}$$
   Thus the persistence modules $\mathbb{U} = H_k(f)$ and $\mathbb{V} = H_k(g)$ are **strongly $\epsilon$-interleaved**.
5. **Box-Interleaving and Interpolation via Rectangles (Step J):**
   For any rectangle $R = [a, b] \times [c, d]$ in the half-plane with $a \le b \le c \le d$:
   The number of persistence diagram points in $R$ is given by the rank invariant formula (Chazal et al. 2014):
   $$\mu(R) = \operatorname{rank}(f_k^{b, c}) - \operatorname{rank}(f_k^{a, c}) - \operatorname{rank}(f_k^{b, d}) + \operatorname{rank}(f_k^{a, d})$$
   Under an $\epsilon$-interleaving, every rank invariant satisfies:
   $$\operatorname{rank}(f_k^{b+\epsilon, c-\epsilon}) \le \operatorname{rank}(g_k^{b, c}) \le \operatorname{rank}(f_k^{b-\epsilon, c+\epsilon})$$
6. **Matching Construction via Hall's Marriage Theorem:**
   By applying Hall's Marriage Theorem to the multiset of intervals dilated by $\epsilon$ in the infinity norm:
   Every off-diagonal point $(b, d) \in \operatorname{Dgm}(f)$ with persistence $d - b > 2\epsilon$ must be matched to a unique point $(b', d') \in \operatorname{Dgm}(g)$ satisfying:
   $$\max(|b - b'|, |d - d'|) \le \epsilon$$
   All points with persistence $d - b \le 2\epsilon$ can be matched to the diagonal $\Delta$ at distance $\frac{d - b}{2} \le \epsilon$.
   Therefore, there exists a bijection $\gamma: \operatorname{Dgm}(f) \to \operatorname{Dgm}(g)$ such that:
   $$\sup_{p \in \operatorname{Dgm}(f)} \|p - \gamma(p)\|_\infty \le \epsilon$$
   Taking the infimum over all bijections:
   $$d_B(\operatorname{Dgm}(f), \operatorname{Dgm}(g)) \le \epsilon = \|f - g\|_\infty \quad \blacksquare$$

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

## 7. Industry & High-Tech Grounding and Talent Landscape

### 7.1 Industrial Deployment & Real-World Implementations
1. **Structural Biology & Protein Design**:
   - AlphaFold 2/3 (DeepMind) and ESMFold (Meta) utilize spatial Delaunay triangulations, invariant coordinate frames, and persistent homology to predict complex 3D protein folds and catalytic binding pockets.
2. **Autonomous Vehicles & Robotics**:
   - Waymo, Cruise, and Tesla: Real-time LiDAR point cloud perception using dynamic $k$-d trees, octrees, and Voronoi safety corridors for obstacle avoidance.
3. **Genomics & Single-Cell Transcriptomics**:
   - Topological Data Analysis (Mapper algorithm) identifies continuous cellular differentiation trajectories and cancer evolutionary lineages from high-dimensional single-cell RNA-seq datasets (e.g., Scanpy, Giotto).
4. **Machine Learning & Optimal Transport**:
   - Generative modeling via Wasserstein GANs (WGAN-GP) and Flow Matching computes optimal transport geodesics to model continuous probability distributions.

### 7.2 Talent Landscape & Rarity Metric
- **Rarity Metric:** **Doctoral-level research in computational geometry, algebraic topology, and topological data analysis.**
- **Interdisciplinary Requirements:** Demands deep command over algebraic topology (simplicial homology, persistence modules, quiver representations), differential geometry (Riemannian metrics, Wasserstein manifold curvature), and numerical linear algebra (matrix reduction algorithms, fast Fourier transforms on simplexes).

---

## 8. Doctoral Seminars & Proof Barriers

### 8.1 The 5-Year PhD Trajectory in Computational Geometry & TDA

```mermaid
flowchart TD
    Y1["Year 1: Combinatorial Geometry & Arrangements
Convex Hulls, Voronoi/Delaunay Duality, Hyperplane Arrangements, Davenport-Schinzel"] --> Y2["Year 2: Algebraic Topology & Persistent Homology
Simplicial Complexes, Boundary Operators, Smith Normal Form, Persistence Diagrams"]
    Y3["Year 3: Metric Stability & Geometric Inference
Bottleneck & Wasserstein Distabilities, Chazal-Oudot Interleaving, Mapper Graph"] --> Y4["Year 4: Computational Optimal Transport
Monge-Kantorovich Duality, Sinkhorn-Knopp Regularization, Earth Mover's Distance"]
    Y4 --> Y5["Year 5: Multi-Parameter Persistence & Quiver Representations
Multi-Filtrations, Gabriel's Theorem, Commutative Graded Rings, Sheaf Theory"]
```

---

### 8.2 Fundamental Mathematical Barriers in Geometry & Topology

#### 1. The Multi-Parameter Persistence Algebraic Barrier
For 1-parameter filtrations, the structure theorem of persistent homology (Zomorodian-Carlsson 2005) guarantees that every persistence module decomposes into a direct sum of interval representations $\bigoplus_i I[b_i, d_i)$, enabling persistence diagrams. However, for multi-parameter filtrations ($d \ge 2$, such as point density and spatial scale simultaneously), **Gabriel's Theorem** from quiver theory shows that the underlying quiver $A_n \times A_m$ is of **wild representation type**. There is no discrete set of indecomposable interval representations! Multi-parameter persistence modules cannot be completely classified by barcodes, forcing researchers to pursue coarse approximations such as the Hilbert function, rank invariant, or sheaf-theoretic interleavings.

#### 2. The Johnson-Lindenstrauss Optimality Barrier
The Johnson-Lindenstrauss (JL) Lemma guarantees that $n$ points in Euclidean space can be embedded into $\mathbb{R}^k$ with $k = O(\epsilon^{-2} \log n)$ while preserving all pairwise distances within $1 \pm \epsilon$. In 2017, Kasper Green Larsen and Jelani Nelson proved the tight lower bound: any embedding preserving pairwise distances within $1 \pm \epsilon$ requires $k = \Omega(\epsilon^{-2} \log n)$ dimensions. This confirms that the JL lemma is mathematically optimal and cannot be improved by any non-linear embedding.

---

## 9. Five Frontier Unsolved Problems

| Rank | Problem Name | First Formulated | Primary Obstruction | Millennium Impact |
| :--- | :--- | :--- | :--- | :--- |
| **F-01** | **Tractable Complete Invariants for 2-Parameter Persistent Homology** | Carlsson & Zomorodian (2009) | Wild representation type of $d$-parameter quivers (Gabriel's Theorem) | Enables simultaneous filtering by spatial scale and noise density in data analysis |
| **F-02** | **Optimal True Euclidean Minimum Spanning Tree in Linear Time in $\mathbb{R}^3$** | Shamos & Hoey (1975) | Spherical Voronoi complexity and Yao graph overhead $\Omega(n \log n)$ | Determines whether Euclidean geometry confers a speedup over general graph MST |
| **F-03** | **Sub-Quadratic Exact Wasserstein Distance in $\mathbb{R}^d$ ($d \ge 2$)** | Monge (1781) / Kantorovich (1942) | Hungarian / min-cost flow algebraic complexity barrier | Revolutionizes geometric deep learning and generative transport modeling |
| **F-04** | **Topological Complexity of Configuration Spaces of Metric Graphs** | Ghrist (2001) | Exponential growth of cell complexes for multi-agent motion planning | Provides provable bounds for autonomous drone and robot swarm coordination |
| **F-05** | **Tight Bounds on Range Searching and Stabbing Numbers in $\mathbb{R}^d$** | Chazelle (1990) / Matoušek (1992) | Discrepancy theory barriers and hyperbolic partition bounds | Settles the fundamental limit of spatial indexing structures in database systems |

### Problem 1: Tractable Invariants for Multi-Parameter Persistence
- **Statement:** Construct a computable, stable, polynomial-time complete invariant for 2-parameter persistence modules that distinguishes non-isomorphic modules without wild representation explosion.
- **Current Status:** Invariants such as the Rank Invariant and Generalized Barcodes provide partial approximations (Lesnick 2015, Oudot 2017). Computing the exact interleaving distance between 2-parameter modules is $\mathbf{NP}$-hard (Bjerkevik et al. 2020).

---

## 10. Foundational Literature and Landmark Citations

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

## 11. Graded Problem Set (Levels 0–5) with Complete Step-by-Step Proofs

### Exercise 1 (Level 0 — Warmup: Boundary Matrix Reduction Execution)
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

### Exercise 2 (Level 1 — Foundational: Johnson–Lindenstrauss Dimension Calculation)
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

### Exercise 3 (Level 2 — Application: Sinkhorn Kernel Scaling Step)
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

---

### Exercise 4 (Level 3 — Analysis: Computational Topology — Vietoris–Rips vs. Čech Interleaving)
**Problem**: For a finite point set $P \subset \mathbb{R}^d$ and spatial scale $\epsilon > 0$, define the Čech complex $\check{C}(P, \epsilon)$ and the Vietoris–Rips complex $\text{VR}(P, 2\epsilon)$.
1. State the **Nerve Theorem** and explain why the Čech complex is homotopy equivalent to the union of balls $\bigcup_{p \in P} B(p, \epsilon)$.
2. Prove the topological interleaving inclusion:
   $$\check{C}(P, \epsilon) \subseteq \text{VR}(P, 2\epsilon) \subseteq \check{C}(P, 2\epsilon)$$
   and explain why computational pipelines prefer Vietoris–Rips over Čech complexes despite the topological distortion.

<details>
<summary>Solution</summary>

**Step 1: The Nerve Theorem and Čech Complex.**
The Čech complex $\check{C}(P, \epsilon)$ is the nerve of the family of closed balls $\mathcal{U} = \{B(p, \epsilon)\}_{p \in P}$:
$$\sigma = [p_0, \dots, p_k] \in \check{C}(P, \epsilon) \iff \bigcap_{i=0}^k B(p_i, \epsilon) \ne \emptyset$$
Since Euclidean balls in $\mathbb{R}^d$ are convex, any non-empty intersection of closed balls is also convex, and hence contractible (all higher homotopy groups vanish).
By the **Leray Nerve Theorem** (1945), if a collection of closed sets has contractible non-empty finite intersections, then the nerve of the collection is homotopy equivalent to its union:
$$\check{C}(P, \epsilon) \simeq \bigcup_{p \in P} B(p, \epsilon)$$
Thus, the Čech complex preserves the exact topological invariants (homology groups $H_k$, Betti numbers $\beta_k$) of the continuous union of balls.

**Step 2: Proving the Interleaving Inclusions.**
- **First Inclusion ($\check{C}(P, \epsilon) \subseteq \text{VR}(P, 2\epsilon)$):**
  Suppose $\sigma = [p_0, \dots, p_k] \in \check{C}(P, \epsilon)$.
  Then there exists a common intersection point $x \in \bigcap_{i=0}^k B(p_i, \epsilon)$.
  For any pair of vertices $p_i, p_j \in \sigma$:
  $$\|p_i - p_j\|_2 \le \|p_i - x\|_2 + \|x - p_j\|_2 \le \epsilon + \epsilon = 2\epsilon$$
  By definition, the Vietoris–Rips complex $\text{VR}(P, 2\epsilon)$ contains simplex $\sigma$ if and only if all pairwise distances satisfy $\|p_i - p_j\|_2 \le 2\epsilon$.
  Since every pair in $\sigma$ satisfies this condition, $\sigma \in \text{VR}(P, 2\epsilon)$.
- **Second Inclusion ($\text{VR}(P, 2\epsilon) \subseteq \check{C}(P, 2\epsilon)$):**
  Suppose $\sigma = [p_0, \dots, p_k] \in \text{VR}(P, 2\epsilon)$.
  Then for any $p_i, p_j \in \sigma$, $\|p_i - p_j\|_2 \le 2\epsilon$.
  In particular, taking $p_0$ as the center, for every other vertex $p_i$, $\|p_i - p_0\|_2 \le 2\epsilon \implies p_0 \in B(p_i, 2\epsilon)$.
  Therefore, $p_0 \in \bigcap_{i=0}^k B(p_i, 2\epsilon)$, which proves the intersection of balls of radius $2\epsilon$ is non-empty.
  Thus, $\sigma \in \check{C}(P, 2\epsilon)$.

Combining both inclusions yields the interleaving:
$$\check{C}(P, \epsilon) \subseteq \text{VR}(P, 2\epsilon) \subseteq \check{C}(P, 2\epsilon) \qquad \blacksquare$$

**Step 3: Computational Trade-off.**
Computing the Čech complex requires checking whether $k+1$ balls in $\mathbb{R}^d$ share a common point of intersection, which requires solving non-linear mini-ball optimization problems for every subset of size up to $k+1$.
In contrast, the Vietoris–Rips complex is a **clique complex**: its structure is completely determined by its 1-skeleton (the graph of pairwise distances $\le 2\epsilon$). Once the graph edges are identified, higher-dimensional simplices are added purely by finding cliques, which is substantially faster in practice and avoids geometric intersection tests. $\blacksquare$
</details>

---

### Exercise 5 (Level 4 — Synthesis: Discrete Geometry — Parabolic Lifting and Voronoi Polyhedra)
**Problem**: Consider $n$ points $P = \{p_1, \dots, p_n\} \subset \mathbb{R}^d$. Define the **Parabolic Lifting Map** $\Pi: \mathbb{R}^d \to \mathbb{R}^{d+1}$ by:
$$\Pi(x) = (x_1, x_2, \dots, x_d, \|x\|^2)$$
1. Prove that the Voronoi cell of point $p_i$ corresponds to the upper envelope of tangent hyperplanes to the paraboloid $x_{d+1} = \|x\|^2$ at the lifted points $\Pi(p_i)$.
2. Use McMullen's Upper Bound Theorem on convex polyhedra in $\mathbb{R}^{d+1}$ to derive the maximum combinatorial complexity of the Voronoi diagram and Delaunay triangulation in dimension $d$.

<details>
<summary>Solution</summary>

**Step 1: Parabolic Lifting Equivalence.**
Consider the paraboloid $\mathcal{P} \subset \mathbb{R}^{d+1}$ given by the equation $x_{d+1} = \sum_{j=1}^d x_j^2 = \|x\|^2$.
The gradient of $F(x, x_{d+1}) = \|x\|^2 - x_{d+1}$ at lifted point $\Pi(p_i) = (p_i, \|p_i\|^2)$ is:
$$\nabla F = (2p_i, -1)$$
The tangent hyperplane $H_i$ to the paraboloid at $\Pi(p_i)$ has equation:
$$2 \langle p_i, x \rangle - x_{d+1} = \|p_i\|^2 \implies x_{d+1} = 2 \langle p_i, x \rangle - \|p_i\|^2$$
Now evaluate the vertical distance from any point $(x, \|x\|^2)$ on the paraboloid down to the tangent hyperplane $H_i$:
$$\Delta(x, H_i) = \|x\|^2 - (2 \langle p_i, x \rangle - \|p_i\|^2) = \|x\|^2 - 2 \langle p_i, x \rangle + \|p_i\|^2 = \|x - p_i\|^2$$
Notice this astonishing identity:
*The vertical distance from the paraboloid at $x$ down to the tangent hyperplane $H_i$ is exactly equal to the squared Euclidean distance $\|x - p_i\|^2$ in the base space $\mathbb{R}^d$!*

Therefore, a point $x \in \mathbb{R}^d$ is closer to $p_i$ than to any other site $p_j$ if and only if:
$$\|x - p_i\|^2 \le \|x - p_j\|^2 \iff \Delta(x, H_i) \le \Delta(x, H_j) \iff H_i(x) \ge H_j(x)$$
Thus, the tangent hyperplane $H_i$ is the highest (upper envelope) among all $\{H_1, \dots, H_n\}$ at point $x$.
The Voronoi cells in $\mathbb{R}^d$ are precisely the vertical projections of the facets of the upper convex polyhedron formed by the intersection of halfspaces above the tangent hyperplanes.
Dually, the Delaunay triangulation in $\mathbb{R}^d$ is the vertical projection of the lower convex hull of the lifted points $\{\Pi(p_1), \dots, \Pi(p_n)\} \subset \mathbb{R}^{d+1}$. $\blacksquare$

**Step 2: Combinatorial Complexity via McMullen's Upper Bound Theorem.**
The Delaunay triangulation is the projection of the lower convex hull of $n$ points in dimension $D = d + 1$.
By **McMullen's Upper Bound Theorem** (1970), the maximum number of faces of all dimensions of a convex polytope with $n$ vertices in dimension $D$ is achieved by the cyclic polytope $C(n, D)$, and the number of facets is:
$$f_{D-1} \le \binom{n - \lfloor (D+1)/2 \rfloor}{\lfloor D/2 \rfloor} + \binom{n - \lfloor D/2 \rfloor - 1}{\lfloor (D-1)/2 \rfloor} = \Theta\left(n^{\lfloor D/2 \rfloor}\right)$$
Substituting $D = d + 1$:
$$f_d = \Theta\left(n^{\lfloor (d+1)/2 \rfloor}\right) = \Theta\left(n^{\lceil d/2 \rceil}\right)$$
- In dimension $d = 2$: complexity is $\Theta(n^{\lceil 2/2 \rceil}) = \Theta(n)$.
- In dimension $d = 3$: complexity is $\Theta(n^{\lceil 3/2 \rceil}) = \Theta(n^2)$.
- In dimension $d = 4$: complexity is $\Theta(n^{\lceil 4/2 \rceil}) = \Theta(n^2)$.
- In general dimension $d$: complexity is $\Theta(n^{\lceil d/2 \rceil})$.
This proves that 2D Voronoi diagrams have linear complexity $O(n)$, while in dimensions $d \ge 3$ the complexity can grow as $\Omega(n^2)$ or higher. $\blacksquare$
</details>

---

### Exercise 6 (Level 5 — Research Frontier: Bottleneck Stability of Persistence Diagrams)
**Problem**: State the **Bottleneck Stability Theorem** of Cohen-Steiner, Edelsbrunner, and Harer (2007) for persistent homology. Let $f, g: X \to \mathbb{R}$ be two tame Lipschitz functions on a triangulable space $X$. Prove that the bottleneck distance between their persistence diagrams satisfies:
$$d_B(\text{Dgm}_k(f), \text{Dgm}_k(g)) \le \|f - g\|_\infty$$
Explain why this theorem guarantees that persistent topological features are robust against empirical measurement noise.

<details>
<summary>Solution</summary>

**Step 1: Bottleneck Distance Definition.**
Let $\text{Dgm}(f)$ and $\text{Dgm}(g)$ be the multiset of persistence points $(b_i, d_i)$ in the half-plane $\Omega = \{(b, d) \in \mathbb{R}^2 : b < d\}$, augmented with all points on the diagonal $\Delta = \{(x, x) : x \in \mathbb{R}\}$ counted with infinite multiplicity (allowing points with short lifespans to be matched to the diagonal).
The **Bottleneck Distance** is:
$$d_B(\text{Dgm}(f), \text{Dgm}(g)) = \inf_{\gamma} \sup_{p \in \text{Dgm}(f)} \|p - \gamma(p)\|_\infty$$
where $\gamma: \text{Dgm}(f) \to \text{Dgm}(g)$ ranges over all bijections between the augmented multisets, and $\|(b_1, d_1) - (b_2, d_2)\|_\infty = \max(|b_1 - b_2|, |d_1 - d_2|)$.

**Step 2: Proof via Algebraic Interleaving.**
Let $\delta = \|f - g\|_\infty = \sup_{x \in X} |f(x) - g(x)|$.
Then for any spatial threshold $\alpha \in \mathbb{R}$:
$$f(x) \le \alpha \implies g(x) \le \alpha + \delta$$
$$g(x) \le \alpha \implies f(x) \le \alpha + \delta$$
Let $F_\alpha = f^{-1}(-\infty, \alpha]$ and $G_\alpha = g^{-1}(-\infty, \alpha]$ be the sublevel sets.
These inequalities induce continuous inclusion maps:
$$F_\alpha \hookrightarrow G_{\alpha + \delta} \hookrightarrow F_{\alpha + 2\delta}$$
Applying the homology functor $H_k(-; \mathbb{F})$ translates these topological inclusions into a sequence of vector spaces and linear maps:
$$U_\alpha \xrightarrow{\phi_\alpha} V_{\alpha + \delta} \xrightarrow{\psi_{\alpha + \delta}} U_{\alpha + 2\delta}$$
where $U_\alpha = H_k(F_\alpha)$ and $V_\alpha = H_k(G_\alpha)$ are persistence modules over $\mathbb{R}$.
Notice that the composition $\psi_{\alpha + \delta} \circ \phi_\alpha: U_\alpha \to U_{\alpha + 2\delta}$ is the internal transition map of the persistence module $U$ shifting the index by $2\delta$.
This property defines an **algebraic $\delta$-interleaving** between persistence modules $U$ and $V$.

By the **Algebraic Interleaving Theorem** (Chazal, Cohen-Steiner, Glisse, Guibas, Oudot 2009):
*Two tame persistence modules $U$ and $V$ are $\delta$-interleaved if and only if the bottleneck distance between their barcode interval decompositions satisfies:*
$$d_B(\text{Dgm}(U), \text{Dgm}(V)) \le \delta$$
Since the sublevel persistence modules are $\delta$-interleaved with $\delta = \|f - g\|_\infty$, we directly conclude:
$$d_B(\text{Dgm}_k(f), \text{Dgm}_k(g)) \le \|f - g\|_\infty \qquad \blacksquare$$

**Step 3: Engineering Consequence for Data Analysis.**
Suppose a dataset is sampled from an underlying manifold $M$ corrupted by measurement noise: $\tilde{P} = P + \eta$, where $\|\eta\|_\infty \le \epsilon$.
The Bottleneck Stability Theorem guarantees that every topological feature with lifespan $d - b > 2\epsilon$ in the persistence diagram **must survive**: its birth and death coordinates shift by at most $\epsilon$, and it can never be destroyed or matched to the diagonal!
Conversely, all spurious topological artifacts created by the noise have lifespans $d - b \le 2\epsilon$ and lie within distance $\epsilon$ of the diagonal.
This provides a mathematically rigorous threshold to distinguish true geometric signal from noise: features far from the diagonal are provably real properties of the underlying manifold. $\blacksquare$
</details>
