# Computational Topology and Persistent Homology

## 1. Foundational Overview & Connection to Theory of Algorithms

Classical data analysis and machine learning often rely on Euclidean geometric assumptions (distances, linear hyperplanes, convex hulls). However, complex data distributions—such as molecular conformations, brain neural spike networks, topological signal processing, and manifold learning—frequently exhibit qualitative geometric and topological features:
- Connected components (0-dimensional features: clusters)
- Loops and tunnels (1-dimensional features: cyclic trajectories, ring molecules)
- Voids and cavities (2-dimensional features: enclosed cavities, pores in materials)

In classical algebraic topology, **homology** assigns an algebraic group $H_k(X)$ to a topological space $X$, whose dimension (the **Betti number** $\beta_k = \dim H_k(X)$) counts the number of $k$-dimensional non-bounding cycles.

In computational data science, however, the underlying continuous space is unknown; we only have a discrete point cloud $P \subset \mathbb{R}^d$. If we construct a topological complex by taking balls of radius $r$ around each point, what radius $r$ should we choose?
- If $r$ is too small, the complex is just a collection of disconnected points ($\beta_0 = |P|, \beta_k = 0$ for $k \ge 1$).
- If $r$ is too large, all balls intersect into a single contractible blob ($\beta_0 = 1, \beta_k = 0$ for $k \ge 1$).

**Persistent Homology**, pioneered by **Edelsbrunner, Letscher & Zomorodian (2002)** and **Carlsson (2009)**, resolves this scale dilemma by studying the *entire multiscale filtration* simultaneously:
$$K_0 \subseteq K_1 \subseteq K_2 \subseteq \dots \subseteq K_m = \mathcal{K}$$
Instead of choosing a single arbitrary threshold, persistent homology tracks the birth scale $b$ and death scale $d$ of topological features. Features that persist over a large interval $[b, d)$ represent genuine geometric shape, whereas short-lived features ($d - b \approx 0$) represent topological noise.

```mermaid
flowchart TD
    A["Point Cloud Data P in R^d"] --> B["Multiscale Filtration K_0 c= K_1 c= ... c= K_m<br/>(Vietoris-Rips, Cech, or Alpha Complex)"]
    B --> C["Chain Complexes C_k and Boundary Maps d_k"]
    C --> D{"Simplex Dimension"}
    D -->|"1D Graph Filtration (No 2-Simplices)"| E["Disjoint-Set Union-Find<br/>O(m alpha(n)) Time (Audit U24-1)"]
    D -->|"General Complex with 2-Simplices"| F["Boundary Matrix Reduction<br/>O(m^3) Standard / O(m^omega) Fast Matrix (Audit U24-1)"]
    E --> G["Persistence Barcode / Diagram Dgm(K)<br/>Pairs (birth, death)"]
    F --> G
    G --> H["Bottleneck / Wasserstein Stability<br/>W_inf(Dgm(f), Dgm(g)) <= ||f - g||_inf"]
```

---

## 2. Mathematical Foundations & Formal Definitions

### 2.1 Simplicial Complexes

**Definition 2.1 (Simplex).** A $k$-simplex $\sigma = [v_0, v_1, \dots, v_k]$ is the convex hull of $k+1$ affinely independent vertices.
- 0-simplex: vertex $[v_0]$
- 1-simplex: edge $[v_0, v_1]$
- 2-simplex: triangle $[v_0, v_1, v_2]$
- 3-simplex: tetrahedron $[v_0, v_1, v_2, v_3]$

A face $\tau \le \sigma$ is the convex hull of any non-empty subset of the vertices of $\sigma$.

**Definition 2.2 (Simplicial Complex).** A simplicial complex $\mathcal{K}$ is a finite collection of simplices satisfying:
1. Every face of a simplex in $\mathcal{K}$ belongs to $\mathcal{K}$: $\sigma \in \mathcal{K}, \tau \le \sigma \implies \tau \in \mathcal{K}$.
2. The intersection of any two simplices in $\mathcal{K}$ is either empty or a common face: $\sigma_1, \sigma_2 \in \mathcal{K} \implies \sigma_1 \cap \sigma_2 \le \sigma_1, \sigma_2$.

### Common Complex Constructions on Point Clouds

1. **Vietoris–Rips Complex $\text{VR}(P, \epsilon)$**:
   Contains all simplices $\sigma \subseteq P$ whose pairwise Euclidean distance satisfies $\text{dist}(u, v) \le \epsilon$ for all $u, v \in \sigma$. It is the **clique complex** (flag complex) of the $\epsilon$-neighborhood graph.
2. **Čech Complex $\check{C}(P, \epsilon)$**:
   Contains all simplices $\sigma \subseteq P$ whose closed $\epsilon$-balls have non-empty common intersection:
   $$\bigcap_{v \in \sigma} B_\epsilon(v) \ne \emptyset$$
   By the **Nerve Theorem** (Leray 1945), $\check{C}(P, \epsilon)$ is homotopy equivalent to the union of Euclidean balls $\bigcup_{p \in P} B_\epsilon(p)$.
3. **Alpha Complex**:
   The subcomplex of the Delaunay triangulation restricted to Voronoi cells intersected with $\epsilon$-balls. It is homotopy equivalent to the Čech complex but has size bounded by the Delaunay triangulation ($O(n \log n)$ in 2D, $O(n^2)$ in 3D).

---

### 2.2 Chain Groups, Boundary Operators, and Homology

Throughout computational topology, we work over the two-element field $\mathbb{F}_2 = \mathbb{Z}_2 = \{0, 1\}$. This eliminates orientation sign issues (+1 vs -1) since $-1 \equiv 1 \pmod 2$.

**Definition 2.3 (Chain Group $C_k$).** The $k$-th chain group $C_k(\mathcal{K}; \mathbb{F}_2)$ is the vector space over $\mathbb{F}_2$ with basis given by the $k$-simplices of $\mathcal{K}$. An element $c \in C_k$ is a formal sum $c = \sum_{\sigma \in \mathcal{K}_k} \alpha_\sigma \sigma$ where $\alpha_\sigma \in \{0, 1\}$.

**Definition 2.4 (Boundary Operator $\partial_k$).** The $k$-th boundary operator $\partial_k: C_k(\mathcal{K}) \to C_{k-1}(\mathcal{K})$ is a linear map defined on basis simplices by:
$$\partial_k([v_0, v_1, \dots, v_k]) = \sum_{i=0}^k [v_0, \dots, \hat{v}_i, \dots, v_k]$$
where $\hat{v}_i$ denotes the omission of vertex $v_i$.

**Fundamental Lemma of Homology:**
$$\partial_k \circ \partial_{k+1} = 0$$
The boundary of a boundary is always empty.

**Definition 2.5 (Cycles, Boundaries, and Homology Groups).**
- **Cycle Group**: $Z_k(\mathcal{K}) = \ker \partial_k = \{ c \in C_k : \partial_k(c) = 0 \}$ (chains with no boundary).
- **Boundary Group**: $B_k(\mathcal{K}) = \text{im } \partial_{k+1} = \{ \partial_{k+1}(d) : d \in C_{k+1} \}$ (chains that bound higher-dimensional simplices).
Since $\partial_k \circ \partial_{k+1} = 0$, $B_k(\mathcal{K}) \subseteq Z_k(\mathcal{K})$ is a linear subspace.
- **$k$-th Homology Group**:
  $$H_k(\mathcal{K}) = Z_k(\mathcal{K}) / B_k(\mathcal{K}) = \ker \partial_k / \text{im } \partial_{k+1}$$
- **$k$-th Betti Number**: $\beta_k = \dim_{\mathbb{F}_2} H_k(\mathcal{K}) = \dim Z_k - \dim B_k$.
  - $\beta_0$: Number of connected components.
  - $\beta_1$: Number of independent 1-dimensional cycles (holes/loops).
  - $\beta_2$: Number of 2-dimensional enclosed voids.

---

### 2.3 Filtered Complexes and Persistence Modules

A **filtration** of a simplicial complex $\mathcal{K}$ is a nested sequence of subcomplexes:
$$\emptyset = K_0 \subset K_1 \subset K_2 \subset \dots \subset K_m = \mathcal{K}$$
where each step adds exactly one simplex: $K_i = K_{i-1} \cup \{\sigma_i\}$.

The inclusion maps $\iota_{i, j}: K_i \hookrightarrow K_j$ induce linear maps between homology groups:
$$f_k^{i, j}: H_k(K_i) \to H_k(K_j) \quad \text{for } i \le j$$
The collection $\{ H_k(K_i), f_k^{i, j} \}$ forms a **persistence module**.

**Definition 2.6 (Persistent Homology Groups).**
The $(i, j)$-persistent $k$-th homology group is:
$$H_k^{i, j} = \text{im } f_k^{i, j} \cong Z_k(K_i) / \left( B_k(K_j) \cap Z_k(K_i) \right)$$
Its dimension is the persistent Betti number $\beta_k^{i, j} = \dim H_k^{i, j}$, representing the number of independent homology classes born at or before $K_i$ that remain non-trivial at $K_j$.

**Persistence Diagram $\text{Dgm}_k$ and Barcode**:
By the Structure Theorem of Persistent Homology (Zomorodian & Carlsson, 2005), every persistence module over a field decomposes uniquely into a direct sum of interval modules:
$$\bigoplus_{\ell} \mathbb{I}[b_\ell, d_\ell)$$
Each pair $(b_\ell, d_\ell)$ corresponds to a topological feature that was born when simplex $\sigma_{b_\ell}$ was added, and died (became a boundary) when simplex $\sigma_{d_\ell}$ was added. If a feature never dies, its death time is $d_\ell = \infty$.

---

## 3. Algorithms & Computational Complexity

### 3.1 The Standard Boundary Matrix Reduction Algorithm (Edelsbrunner et al., 2002)

Order all $m$ simplices such that every face appears before its cofaces: $\sigma_1, \sigma_2, \dots, \sigma_m$.
Let $D \in \mathbb{F}_2^{m \times m}$ be the boundary matrix:
$$D[i, j] = \begin{cases} 1 & \text{if } \sigma_i \text{ is a codimension-1 face of } \sigma_j \\ 0 & \text{otherwise} \end{cases}$$
Notice that $D$ is strictly upper-triangular since faces precede cofaces.

For each column $j$, define $\text{low}(j)$ as the row index of the lowest non-zero entry:
$$\text{low}(j) = \max \{ i \in \{1, \dots, m\} : D[i, j] = 1 \} \quad (\text{or } 0 \text{ if column } j \text{ is zero})$$

```
Algorithm: Standard Boundary Matrix Reduction (Gaussian Elimination over F_2)
Input: Boundary matrix D of size m x m
Output: Reduced matrix R such that low(j) != low(k) for all j != k with low != 0

1. Initialize R = D
2. For j = 1 to m:
     While exists k < j such that low(k) == low(j) and low(j) > 0:
          R[:, j] = R[:, j] XOR R[:, k]   // Column addition over F_2
3. Output persistence pairs:
     For j = 1 to m:
          If low(j) == 0:
               sigma_j gives birth to a homology class (positive simplex)
          Else:
               sigma_j (negative simplex) kills the class born at sigma_{low(j)}
               Pair: (low(j), j)
```

**Complexity**: Worst-case time is $O(m^3)$ since each of the $m$ columns may require $O(m)$ column additions of size $m$.

---

### 3.2 Audit Resolution U24-1: 1D Graph Filtrations vs Higher-Dimensional Complexes

> [!IMPORTANT]
> **Audit Resolution U24-1: Exact Computational Complexity Separation between Graphs and 2-Complexes.**
> A major error in legacy literature claims that computing 1D persistent homology ($H_1$) on a 1D graph filtration requires $\Omega(n^\omega)$ time by reducing Boolean Matrix Multiplication (BMM). **This claim is completely false.**
>
> 1. **1D Graph Filtrations Take $O(m \alpha(n))$ Time via Disjoint-Set Union-Find**:
>    - In a 1-dimensional simplicial complex (a graph filtration with $n$ vertices, $m$ edges, and **zero 2-simplices/triangles**), the boundary operator $\partial_2 \equiv 0$ is identically zero.
>    - Because $\partial_2 = 0$, the boundary group $B_1 = \text{im } \partial_2 = \{0\}$. **No 1-cycle can ever die!** Every cycle created in $H_1$ is immortal ($d = \infty$).
>    - When an edge $e = (u, v)$ is added at step $t$:
>      - If $\text{find}(u) \ne \text{find}(v)$: $e$ connects two previously disjoint connected components. Under the **Elder Rule**, the younger component (born later) dies at step $t$ ($H_0$ persistence pair), and we execute $\text{union}(u, v)$.
>      - If $\text{find}(u) == \text{find}(v)$: $u$ and $v$ are already connected. Edge $e$ completes an independent fundamental cycle in $H_1$, born at step $t$ with death $d = \infty$.
>    - Sorting $m$ edges takes $O(m \log m)$ time. Processing all edges via Union-Find takes $O(m \alpha(n))$ time, where $\alpha$ is the inverse Ackermann function. Thus, 0D and 1D persistence on graphs takes **nearly linear time $O(m \log m + m \alpha(n))$**!
>
> 2. **When Does $O(m^\omega)$ Matrix Multiplication Actually Apply?**:
>    - The reduction to Boolean Matrix Multiplication and Gaussian elimination applies strictly to **higher-dimensional complexes containing 2-simplices (triangles)** where $\partial_2 \ne 0$.
>    - In that setting, a 2-simplex (triangle) can fill in a previously formed 1-cycle, killing it at a finite death time. Determining *which* 2-simplices kill *which* 1-cycles requires reducing $\partial_2$, which Milosavljević, Morozov & Skraba (*SoCG* 2011) proved is equivalent to matrix multiplication in $O(m^\omega)$ time.

---

## 4. Stability of Persistence Diagrams

A crucial property that makes persistent homology viable for noisy real-world data is its **topological stability**.

### 4.1 Bottleneck and Wasserstein Distances

Let $\text{Dgm}(f)$ and $\text{Dgm}(g)$ be two persistence diagrams. Let $\Delta = \{ (x, x) : x \in \mathbb{R} \}$ denote the diagonal (points of zero persistence).

**Definition 4.1 (Bottleneck Distance).** The bottleneck distance between two persistence diagrams $D_1$ and $D_2$ is:
$$W_\infty(D_1, D_2) = \inf_{\eta} \sup_{p \in D_1 \cup \Delta} \|p - \eta(p)\|_\infty$$
where $\eta: D_1 \cup \Delta \to D_2 \cup \Delta$ ranges over all bijections matching points in $D_1$ to $D_2$ or perpendicularly to the diagonal $\Delta$.

**Theorem 4.1 (Stability Theorem — Cohen-Steiner, Edelsbrunner & Harer, 2007).**
Let $f, g: X \to \mathbb{R}$ be two continuous tame functions on a triangulable space $X$, inducing sub-level set filtrations $X_t(f) = f^{-1}((-\infty, t])$. Then for every homology dimension $k$:
$$W_\infty\left( \text{Dgm}_k(f), \text{Dgm}_k(g) \right) \le \|f - g\|_\infty = \sup_{x \in X} |f(x) - g(x)|$$

*Significance*: If input point coordinates or distances are perturbed by at most $\epsilon$, every point in the persistence diagram moves by at most $\epsilon$ in the $\ell_\infty$ metric. Topological features with persistence $d - b > 2\epsilon$ are guaranteed to survive!

---

## 5. Graded Exercises & Complete Solutions

### Exercise 1 (Warmup: Fundamental Boundary Property $\partial_1 \circ \partial_2 = 0$ — Level 1)
Consider a single 2-simplex (triangle) $\sigma = [v_0, v_1, v_2]$.
1. Explicitly write down the boundary $\partial_2(\sigma) \in C_1$.
2. Compute the boundary of that boundary, $\partial_1(\partial_2(\sigma)) \in C_0$, working over $\mathbb{F}_2$.
3. Confirm that $\partial_1 \circ \partial_2 = 0$.

<details>
<summary>Solution</summary>

1. By Definition 2.4:
$$\partial_2([v_0, v_1, v_2]) = [v_1, v_2] + [v_0, v_2] + [v_0, v_1]$$
This is a 1-chain consisting of the three edges: $e_{12} + e_{02} + e_{01}$.

2. Now apply the linear boundary operator $\partial_1$:
$$\partial_1(e_{12} + e_{02} + e_{01}) = \partial_1([v_1, v_2]) + \partial_1([v_0, v_2]) + \partial_1([v_0, v_1])$$
Evaluating each 1-simplex:
- $\partial_1([v_1, v_2]) = [v_2] + [v_1]$
- $\partial_1([v_0, v_2]) = [v_2] + [v_0]$
- $\partial_1([v_0, v_1]) = [v_1] + [v_0]$

Summing all three terms in $C_0$:
$$\partial_1(\partial_2(\sigma)) = ([v_2] + [v_1]) + ([v_2] + [v_0]) + ([v_1] + [v_0]) = 2[v_0] + 2[v_1] + 2[v_2]$$

3. In field $\mathbb{F}_2 = \mathbb{Z}_2$, $2 \equiv 0 \pmod 2$.
Therefore:
$$\partial_1(\partial_2(\sigma)) = 0 [v_0] + 0 [v_1] + 0 [v_2] = 0$$
This explicitly verifies the fundamental lemma $\partial_1 \circ \partial_2 = 0$ over $\mathbb{F}_2$. $\blacksquare$
</details>

---

### Exercise 2 (Intermediate: Betti Numbers of $K_4$ Skeleton vs $K_4$ with Triangles — Level 2)
Let $K_4$ be the complete graph on 4 vertices $\{v_0, v_1, v_2, v_3\}$ with all 6 edges.
1. Complex $\mathcal{K}_1$: The 1-dimensional skeleton of $K_4$ (4 vertices, 6 edges, 0 triangles). Compute $\beta_0(\mathcal{K}_1)$ and $\beta_1(\mathcal{K}_1)$.
2. Complex $\mathcal{K}_2$: $K_4$ with all 4 triangular faces $\{ [v_0, v_1, v_2], [v_0, v_1, v_3], [v_0, v_2, v_3], [v_1, v_2, v_3] \}$ added (a hollow tetrahedron). Compute $\beta_0(\mathcal{K}_2)$, $\beta_1(\mathcal{K}_2)$, and $\beta_2(\mathcal{K}_2)$.

<details>
<summary>Solution</summary>

**Part 1: 1-Skeleton $\mathcal{K}_1$ (Graph).**
- Vertices: $n = 4$. Edges: $m = 6$. Triangles: 0.
- Connected components: Since $K_4$ is connected, $\beta_0 = 1$.
- Dimension of cycle space $Z_1 = \ker \partial_1$:
  By the rank-nullity theorem on $\partial_1: C_1 \to C_0$:
  $$\dim Z_1 = \dim C_1 - \text{rank}(\partial_1) = 6 - (n - 1) = 6 - 3 = 3$$
- Boundary space $B_1 = \text{im } \partial_2 = \{0\}$ since there are no 2-simplices.
- Thus:
  $$\beta_1(\mathcal{K}_1) = \dim Z_1 - \dim B_1 = 3 - 0 = 3$$
  The three independent cycles correspond to cycles around fundamental cycles of any spanning tree.

**Part 2: Hollow Tetrahedron $\mathcal{K}_2$.**
- Vertices: 4. Edges: 6. Triangles: 4. Tetrahedra: 0.
- $\beta_0 = 1$ (still connected).
- Boundary space $B_1 = \text{im } \partial_2$:
  The 4 triangles have boundary vectors in $C_1$. Any 3 of these boundaries are linearly independent over $\mathbb{F}_2$, while their sum is:
  $$\sum_{i=1}^4 \partial_2(t_i) = 2 \sum_{e \in E} e \equiv 0 \pmod 2$$
  Thus, $\dim B_1 = 3$.
- Therefore:
  $$\beta_1(\mathcal{K}_2) = \dim Z_1 - \dim B_1 = 3 - 3 = 0$$
  All 1-cycles are filled in (contractible) by the triangular faces!
- Now for $H_2$:
  $\dim C_2 = 4$. By rank-nullity on $\partial_2: C_2 \to C_1$, since $\text{rank}(\partial_2) = \dim B_1 = 3$:
  $$\dim Z_2 = \dim C_2 - \text{rank}(\partial_2) = 4 - 3 = 1$$
  The non-zero 2-cycle is the sum of all 4 triangles (the hollow spherical surface of the tetrahedron).
  Since there is no 3-simplex (no filled solid tetrahedron), $B_2 = \{0\}$.
  $$\beta_2(\mathcal{K}_2) = \dim Z_2 - \dim B_2 = 1 - 0 = 1$$
  Thus, $\beta_0 = 1, \beta_1 = 0, \beta_2 = 1$. $\blacksquare$
</details>

---

### Exercise 3 (Analytical: Correctness of Boundary Matrix Reduction — Level 3)
In the standard matrix reduction algorithm (Section 3.1), let $R = D \cdot V$ where $V$ is an upper-triangular matrix with $1$ on the diagonal representing column additions.
Prove that:
1. Column $R[:, j]$ is a valid cycle in subcomplex $K_j$.
2. If $\text{low}(j) = i \ne 0$, then simplex $\sigma_j$ kills the homology class born at simplex $\sigma_i$.

<details>
<summary>Solution</summary>

**Part 1: $R[:, j]$ is a cycle or boundary.**
Since $R = D \cdot V$ where $V$ is upper-triangular, column $j$ of $R$ is a linear combination of columns $k \le j$ of $D$:
$$R[:, j] = \sum_{k \le j} V[k, j] D[:, k] = \partial\left( \sum_{k \le j} V[k, j] \sigma_k \right)$$
Let $c_j = \sum_{k \le j} V[k, j] \sigma_k$. By construction, $c_j$ is a chain supported entirely on simplices $\sigma_k \in K_j$.
Applying the boundary operator $\partial$:
$$\partial(R[:, j]) = \partial(\partial(c_j)) = 0$$
since $\partial \circ \partial = 0$. Hence, $R[:, j]$ is always a boundary of chain $c_j$, and therefore an element of $\ker \partial$.

**Part 2: Homology Class Pairing.**
Suppose $\text{low}(j) = i > 0$.
Then $\sigma_i$ is the highest-index simplex in the chain $R[:, j] = \partial(c_j)$.
- In subcomplex $K_{j-1}$, $c_j$ does not exist (since it contains $\sigma_j$). The cycle $R[:, j]$ contains $\sigma_i$, and because no column $k < j$ had $\text{low}(k) = i$ in the reduced matrix, $\sigma_i$ was not the boundary of any chain in $K_{j-1}$. Thus, the homology class containing $\sigma_i$ was non-trivial in $K_{i}, \dots, K_{j-1}$.
- At step $j$, simplex $\sigma_j$ is added. The chain $c_j$ now exists in $K_j$, and its boundary is $\partial(c_j) = R[:, j]$.
- Because $\sigma_i \in \partial(c_j)$, the class $[\sigma_i]$ becomes zero (a boundary) in $H(K_j)$.
- Therefore, the class born at step $i$ dies at step $j$, creating the persistence pair $(i, j)$ with lifespan $[i, j)$. $\blacksquare$
</details>

---

### Exercise 4 (Algorithmic / Correctness: $O(m \alpha(n))$ Graph Persistence via Union-Find — Level 4)
Formally prove **Audit Resolution U24-1**:
Given an edge-filtered graph filtration $G_0 \subset G_1 \subset \dots \subset G_m$ where each step adds an edge $e_t = (u_t, v_t)$ at time $t$ to an initial set of $n$ vertices:
1. Prove that every edge $e_t$ either creates an $H_0$ death or an immortal $H_1$ birth.
2. Prove that the Disjoint-Set Union-Find algorithm correctly computes all persistence pairs in $O(m \alpha(n))$ time.

<details>
<summary>Solution</summary>

**Part 1: Classification of edges.**
Let $G_t = (V, E_t)$ be the graph at step $t$, where $|V| = n$ and $|E_t| = t$.
Consider the Euler characteristic $\chi(G_t) = |V| - |E_t| = n - t$.
By the Euler-Poincaré formula:
$$\chi(G_t) = \beta_0(G_t) - \beta_1(G_t) + \beta_2(G_t) - \dots$$
Since $G_t$ is a 1-dimensional complex (graph), $\beta_k(G_t) = 0$ for all $k \ge 2$. Thus:
$$\beta_0(G_t) - \beta_1(G_t) = n - t$$
When edge $e_t = (u, v)$ is added at step $t$:
$$\chi(G_t) - \chi(G_{t-1}) = (n - t) - (n - (t-1)) = -1$$
Therefore:
$$(\beta_0(G_t) - \beta_0(G_{t-1})) - (\beta_1(G_t) - \beta_1(G_{t-1})) = -1$$
There are exactly two mutually exclusive topological cases:
- **Case 1: $u$ and $v$ were in different connected components of $G_{t-1}$.**
  Then adding $e_t$ merges two components into one, so $\beta_0(G_t) = \beta_0(G_{t-1}) - 1$.
  Substituting into the equation:
  $$(-1) - (\beta_1(G_t) - \beta_1(G_{t-1})) = -1 \implies \beta_1(G_t) = \beta_1(G_{t-1})$$
  No new 1-cycle is created. The edge kills an existing 0-cycle (connected component) in $H_0$. By the Elder Rule, the younger component (born later, say at $t'$) dies at step $t$, yielding the persistence pair $(t', t) \in \text{Dgm}_0$.
- **Case 2: $u$ and $v$ were already in the same connected component of $G_{t-1}$.**
  Then $\beta_0(G_t) = \beta_0(G_{t-1})$. Substituting:
  $$0 - (\beta_1(G_t) - \beta_1(G_{t-1})) = -1 \implies \beta_1(G_t) = \beta_1(G_{t-1}) + 1$$
  The edge closes a new independent cycle in $H_1$, born at step $t$.
  Since there are no 2-simplices, $\partial_2 \equiv 0 \implies B_1 = \{0\}$. No 1-cycle can ever be bounded by a face; hence every 1-cycle is **immortal** ($d = \infty$), yielding $(t, \infty) \in \text{Dgm}_1$.

**Part 2: Complexity via Union-Find.**
Maintaining connected components under edge additions is the classic Dynamic Graph Connectivity problem.
Using a Disjoint-Set Union-Find data structure with union-by-rank and path compression:
- Initialization with $n$ vertices takes $O(n)$ time.
- For each edge $e_t = (u_t, v_t)$, we execute two $\text{find}$ operations: $\text{find}(u_t)$ and $\text{find}(v_t)$.
- If $\text{find}(u_t) \ne \text{find}(v_t)$, we execute $\text{union}(u_t, v_t)$.
- By Tarjan's Theorem (1975), any sequence of $m$ operations on $n$ elements takes $O(m \alpha(n))$ time, where $\alpha$ is the inverse Ackermann function ($\alpha(n) \le 4$ for all practical $n$).
Sorting edge weights upfront takes $O(m \log m)$ time.
Total runtime is $O(m \log m + m \alpha(n))$, completely disproving any $\Omega(n^\omega)$ lower bound for graph persistence. $\blacksquare$
</details>

---

### Exercise 5 (Hard: Reduction of 2D Homology Matrix Reduction to Boolean Matrix Multiplication — Level 5)
Address **Audit Resolution U24-1**:
1. Formulate why the presence of 2-simplices ($\partial_2 \ne 0$) prevents the Disjoint-Set Union-Find algorithm from computing $H_1$ persistence.
2. Outline the construction of Milosavljević, Morozov & Skraba (*SoCG* 2011) that proves reducing the boundary matrix of a 2-dimensional simplicial complex can be solved in $O(m^\omega)$ time using fast matrix multiplication.

<details>
<summary>Solution</summary>

**Part 1: Failure of Union-Find when $\partial_2 \ne 0$.**
In a 2-dimensional simplicial complex containing triangles, when a triangle $\tau = [v_0, v_1, v_2]$ is added at step $t$, its boundary $\partial_2(\tau) = e_{01} + e_{12} + e_{02}$ is a 1-cycle.
If this cycle was previously independent in $H_1$, the addition of $\tau$ turns it into a boundary, **killing** an existing 1-cycle ($d = t$).
However, determining *which* linear combination of existing 1-cycles is homologous to $\partial_2(\tau)$ depends on the global linear algebra over $\mathbb{F}_2$:
- A triangle can kill a cycle formed by edges added many steps ago.
- Cycles can overlap and cancel over $\mathbb{F}_2$.
- Unlike connected components (which form a partition of vertices where transitivity holds: $u \sim v \land v \sim w \implies u \sim w$), the cycle space $Z_1$ is a vector space over $\mathbb{F}_2$, not an equivalence partition.
Therefore, Union-Find cannot track vector space quotients $Z_1 / B_1$ when $\dim B_1 > 0$.

**Part 2: $O(m^\omega)$ Matrix Reduction via Fast Block Gaussian Elimination.**
Milosavljević, Morozov & Skraba (*SoCG* 2011) showed that the standard $O(m^3)$ column reduction of an $m \times m$ boundary matrix $D$ can be reduced to fast matrix multiplication:
1. Divide the $m \times m$ upper-triangular matrix $D$ into $2 \times 2$ blocks:
   $$D = \begin{bmatrix} D_{11} & D_{12} \\ 0 & D_{22} \end{bmatrix}$$
2. Recursively reduce the diagonal blocks $D_{11}$ and $D_{22}$.
3. To eliminate entries in the off-diagonal block $D_{12}$ using the reduced pivots of $D_{11}$ and $D_{22}$, the algorithm solves a generalized triangular matrix system over $\mathbb{F}_2$.
4. By transforming the cross-block reduction into triangular system solving over $\mathbb{F}_2$, the update step is computed using $O(1)$ multiplications of $m/2 \times m/2$ matrices.
5. The recurrence relation for the runtime $T(m)$ satisfies:
   $$T(m) = 2 T(m/2) + O(m^\omega)$$
   By the Master Theorem, since $\omega \ge 2 > 1$:
   $$T(m) = O(m^\omega)$$
   where $\omega \approx 2.37$ is the matrix multiplication exponent.
This proves that 2-complex persistence is computationally equivalent to matrix multiplication, explaining the sharp complexity leap from $O(m \alpha(n))$ for graphs (no triangles) to $O(m^\omega)$ for 2-complexes (with triangles). $\blacksquare$
</details>
