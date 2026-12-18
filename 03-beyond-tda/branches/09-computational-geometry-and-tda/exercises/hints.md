# Hints: Computational Geometry and Topological Data Analysis (Stage 03 — Branch 09)

---

### Exercise 1: Monotone Chain 2D Convex Hull
- **Hint 1 (Structural Insight)**: Sort the points first by $x$-coordinate, and break ties by $y$-coordinate. The leftmost and rightmost points are guaranteed to be vertices of the convex hull.
- **Hint 2 (Algorithmic Step)**: When adding point $p$ to the current hull sequence `hull`, compute the cross product of vectors `(hull[-1] - hull[-2])` and `(p - hull[-1])`. If the cross product is $\le 0$, the turn is clockwise or collinear; pop `hull[-1]` and repeat until a strict left turn is formed.
- **Hint 3 (Complete Recipe)**: Build the lower hull scanning from index $0$ to $n-1$. Then build the upper hull scanning from $n-1$ down to $0$. Concatenate both chains, dropping the duplicate endpoints (`lower[:-1] + upper[:-1]`).

---

### Exercise 2: Bowyer-Watson Delaunay Triangulation
- **Hint 1 (Structural Insight)**: The circumcircle determinant for three counter-clockwise points $a, b, c$ and test point $d$ is positive if and only if $d$ lies inside the circumcircle of $\triangle abc$.
- **Hint 2 (Algorithmic Step)**: When removing "bad" triangles whose circumcircle encloses $p$, an edge belongs to the boundary of the cavity if and only if it appears in exactly one bad triangle.
- **Hint 3 (Complete Recipe)**: For each boundary edge $(u, v)$ of the cavity, form a new triangle $(u, v, p)$. After inserting all points, remove any triangle containing vertices from the initial enclosing bounding super-triangle.

---

### Exercise 3: Simplicial Boundary Operator and Nilpotence ($\partial^2 = 0$)
- **Hint 1 (Structural Insight)**: Expanding $\partial_{k-1}(\partial_k(\sigma))$ produces double-indexed terms $[v_0, \dots, \hat{v}_i, \dots, \hat{v}_j, \dots, v_k]$ where two vertices are removed.
- **Hint 2 (Mathematical Proof)**: In the double sum, each specific $(k-2)$-face with vertices $v_i$ and $v_j$ deleted ($i < j$) is generated twice: once by omitting $v_j$ first then $v_i$, and once by omitting $v_i$ first then $v_j$. Over $\mathbb{Z}_2$, $1 + 1 \equiv 0 \pmod 2$.
- **Hint 3 (Computational Verification)**: Represent boundary operators as matrices with entries in $\{0, 1\}$. Matrix multiplication modulo 2 ($D_1 \cdot D_2 \pmod 2$) must yield the all-zero matrix.

---

### Exercise 4: Vietoris-Rips Filtration and Boundary Reduction
- **Hint 1 (Structural Insight)**: The boundary matrix $D$ has columns ordered by simplex appearance in the filtration (ordered by birth scale, then dimension).
- **Hint 2 (Algorithmic Step)**: Maintain an array or map `low_map: low_index -> col_index`. For each column $j$, while $\mathrm{low}(j) \ne -1$ and $\mathrm{low}(j) \in \text{low\_map}$, let $k = \text{low\_map}[\mathrm{low}(j)]$ and replace $C_j \leftarrow C_j \oplus C_k$.
- **Hint 3 (Interpretation)**: If column $j$ has final $\mathrm{low}(j) = i \ne -1$, simplex $\sigma_j$ kills the homology cycle born at simplex $\sigma_i$, giving a persistence pair $[\text{birth}(\sigma_i), \text{birth}(\sigma_j))$. If $C_j$ reduces to empty and row $j$ is never in `low_map`, $\sigma_j$ generates an essential (infinite) cycle.

---

### Exercise 5: Entropy-Regularized Optimal Transport via Sinkhorn Algorithm
- **Hint 1 (Structural Insight)**: The dual problem maximizes $\langle u, \mu \rangle + \langle v, \nu \rangle - \varepsilon \sum_{i,j} \exp((u_i + v_j - C_{ij}) / \varepsilon)$. The optimality conditions equate the marginal sums of $P_{ij} = \exp(u_i/\varepsilon) \exp(-C_{ij}/\varepsilon) \exp(v_j/\varepsilon)$ to $\mu_i$ and $\nu_j$.
- **Hint 2 (Algorithmic Step)**: With $K_{ij} = \exp(-C_{ij}/\varepsilon)$, iteratively set vector $a \leftarrow \mu / (K b)$ and $b \leftarrow \nu / (K^T a)$.
- **Hint 3 (Log-Domain Stabilization)**: In log-space, update $f_i \leftarrow \varepsilon \log \mu_i - \varepsilon \text{logsumexp}_j ((g_j - C_{ij})/\varepsilon)$ to prevent underflow from large scale ratios.

---

### Exercise 6: Cellular Sheaves and Discrete Hodge Laplacians
- **Hint 1 (Structural Insight)**: The coboundary operator $\delta$ can be viewed as an incidence matrix where each block entry is a linear map between stalk vector spaces.
- **Hint 2 (Mathematical Proof)**: For any $x \in C^0(G; \mathcal{F})$, $\langle x, L_\mathcal{F} x \rangle = \langle x, \delta^* \delta x \rangle = \|\delta x\|^2$. Because the inner product is positive definite, $L_\mathcal{F} x = 0 \iff \|\delta x\|^2 = 0 \iff \delta x = 0$.
- **Hint 3 (Network Interpretation)**: When $\mathcal{F}_{v \trianglelefteq e} = I$, the sheaf Laplacian reduces to the classical graph Laplacian $L = D - A$. Non-trivial restriction maps represent rotations or gauge transformations between local frames of reference.

---

### Exercise 7: The Wildness Obstruction to Multi-Parameter Persistence Barcodes
- **Hint 1 (Structural Insight)**: The polynomial ring $\mathbb{k}[x, y]$ is not a PID because the ideal $\langle x, y \rangle$ cannot be generated by a single element (if $p$ divides both $x$ and $y$, $p$ must be a unit, but $\langle 1 \rangle = \mathbb{k}[x, y] \ne \langle x, y \rangle$).
- **Hint 2 (Algorithmic Obstruction)**: In 1D, the Gabriel theorem and Krull-Schmidt-Azumaya theorem ensure that every indecomposable module is an interval $\mathbb{I}_{[b, d)}$. In 2D, the category of representations contains indecomposable modules of arbitrarily high dimension parametrized by continuous families (e.g. pencil of matrices $A + \lambda B$).
- **Hint 3 (Bypass Strategies)**: Modern TDA uses invariants that do not require full indecomposable decomposition: the Rank Invariant $r(u, v) = \dim(\mathrm{im}(M(u \le v)))$, the Hilbert function, or the matching distance via 1D slices (fibered barcodes).
