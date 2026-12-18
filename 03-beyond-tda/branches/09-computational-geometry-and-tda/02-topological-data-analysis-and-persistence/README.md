# Sub-Branch 09.2 — Topological Data Analysis and Persistence

> **Parent Branch**: [Computational Geometry and TDA](../README.md)  
> **Companion Module**: [`geometry_and_tda.py`](../geometry_and_tda.py) (`Simplex`, `VietorisRipsComplex`, `PersistentHomologyBoundaryReduction`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Suppose a point cloud in $\mathbb{R}^d$ lies roughly on a circle, contaminated with tiny measurement noise. If you connect points closer than distance $r$, picking $r$ too small shatters the circle into dust; picking $r$ too large fills the entire circle into a solid blob! No single scale $r$ works cleanly.

**Persistent Homology** (Edelsbrunner–Letscher–Zomorodian 2002; Zomorodian–Carlsson 2005) sweeps the radius continuously from $r = 0$ to $\infty$ and records the **birth** and **death** scale $(b_i, d_i)$ of every topological feature—connected components ($\beta_0$), loops ($\beta_1$), and cavities ($\beta_2$). Short-lived features near the diagonal ($d_i - b_i$ tiny) are noise, while long-lived features far above the diagonal capture the true underlying shape—and by the **Stability Theorem**, small perturbations of the input barely budge the persistence diagram!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $P \subset \mathbb{R}^d$ | Finite point cloud in metric space $(X, d)$. |
| $\mathcal{C}(P, r),\, \mathcal{R}(P, r)$ | Čech complex ($\bigcap_{p \in \sigma} \bar{B}(p, r) \neq \emptyset$) and Vietoris–Rips complex ($\operatorname{diam}(\sigma) \le 2r$). |
| $\emptyset = K_0 \subseteq K_1 \subseteq \dots \subseteq K_m$ | Filtered simplicial complex ordered by non-decreasing filtration values $r(\sigma_1) \le \dots \le r(\sigma_m)$. |
| $\partial_k : C_k \to C_{k-1}$ | $\mathbb{F}_2$-boundary map $\partial_k([v_0,\dots,v_k]) = \sum_{i=0}^k [v_0,\dots,\hat{v}_i,\dots,v_k]$ ($\partial_{k-1}\circ\partial_k = 0$). |
| $\beta_k = \dim(\ker \partial_k / \operatorname{im} \partial_{k+1})$ | $k$-th Betti number ($k$-dimensional homology rank over $\mathbb{F}_2$). |
| $\operatorname{low}(j)$ | Row index of the lowest $1$ in column $j$ of boundary matrix $R$ (undefined if column $j$ is zero). |
| $d_B(D_1, D_2)$ | Bottleneck distance $\inf_{\gamma} \sup_{x \in D_1} \lVert x - \gamma(x) \rVert_\infty$ over bijections $\gamma$ (allowing diagonal matches). |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Vietoris–Rips Interleaving & Boundary Reduction Correctness
**Lemma 3.1 (Čech–Rips Sandwiching).** *For any Euclidean point cloud $P \subset \mathbb{R}^d$ and any $r \ge 0$:*
$$\mathcal{C}(P, r) \subseteq \mathcal{R}(P, r) \subseteq \mathcal{C}(P, \sqrt{2} r) \quad \text{(in Euclidean } \mathbb{R}^d\text{; in arbitrary metrics, factor } 2\text{)}.$$

*Proof.*
- Left inclusion: If $\bigcap_{i=0}^k \bar{B}(p_i, r) \neq \emptyset$, pick $z$ in the intersection; by triangle inequality, $d(p_i, p_j) \le d(p_i, z) + d(z, p_j) \le 2r$, so $\sigma \in \mathcal{R}(P, r)$.
- Right inclusion (arbitrary metric uses $z = p_0$, giving radius $2r$; tighter Jung's Theorem in Euclidean $\mathbb{R}^d$): Any simplex $\sigma$ with pairwise distances $\le 2r$ fits inside a Euclidean ball of radius $\sqrt{\frac{2d}{d+1}} r < \sqrt{2} r$ centered at its circumcenter! $\blacksquare$

**Theorem 3.2 (ELZ Boundary Reduction Pairing Invariant).** *Executing left-to-right column XOR elimination (`while low(j) == low(j') for j' < j: R[:,j] ^= R[:,j']`) yields a reduced matrix $R = D V$ ($V$ upper-triangular invertible) whose non-zero pivots $(\operatorname{low}(j), j)$ are the **exact** persistent homology birth–death pairs $(b, d)$!*

*Proof Idea.* Because $V$ is upper-triangular with $1$s on the diagonal, column $j$ of $R$ represents a chain $\sigma_j + \sum_{j' < j} V_{j' j} \sigma_{j'}$ born at filtration step $j$ whose boundary lies in $K_{\operatorname{low}(j)}$. When all lowest row indices $\{\operatorname{low}(j) : R_{:, j} \neq 0\}$ are distinct, columns with $\operatorname{low}(j) = i$ form a basis for the exact boundary image $\operatorname{im} \partial$ killing cycles born at $i$; any zero column $i$ not paired as $\operatorname{low}(j)$ represents an essential infinite-death class $(i, +\infty)$! $\blacksquare$

### B. Bottleneck Stability Theorem (Cohen-Steiner, Edelsbrunner & Harer, 2007)
**Theorem 3.3 (Persistence Diagram Stability).** *Let $f, g : X \to \mathbb{R}$ be tame functions on a triangulable space (or finite point clouds $P, Q$ under Gromov–Hausdorff distance $d_{\text{GH}}(P, Q)$). Then:*
$$d_B(\operatorname{Dgm}(f), \operatorname{Dgm}(g)) \le \|f - g\|_\infty \qquad \text{and} \qquad d_B(\operatorname{Dgm}(\mathcal{R}(P)), \operatorname{Dgm}(\mathcal{R}(Q))) \le 2 \, d_{\text{GH}}(P, Q).$$
Thus small measurement noise $\|f - g\|_\infty \le \varepsilon$ can move persistence points by at most $\varepsilon$, guaranteeing robustness against outliers near the diagonal!

---

## 4. Worked Numerical Trace

Execute exact **$\mathbb{F}_2$ Boundary Matrix Reduction** on a $3$-vertex triangle filtration:
- Filtration order: `0: [a]` ($t=0$), `1: [b]` ($t=0$), `2: [c]` ($t=0$), `3: [ab]` ($t=1$), `4: [bc]` ($t=1$), `5: [ac]` ($t=2$), `6: [abc]` ($t=3$).
1. **Vertices (`0, 1, 2`)**: Boundary columns are zero $\implies$ $3$ births at $t = 0$.
2. **Edges**:
   - Col `3 ([ab])`: entries `{0, 1}` $\implies \operatorname{low}(3) = 1$. Pair **`(1, 3)`**: component `[b]` dies at $t = 1$ ($\beta_0: 3 \to 2$).
   - Col `4 ([bc])`: entries `{1, 2}` $\implies \operatorname{low}(4) = 2$ (distinct from $1$). Pair **`(2, 4)`**: component `[c]` dies at $t = 1$ ($\beta_0: 2 \to 1$).
   - Col `5 ([ac])`: entries `{0, 2}` $\implies \operatorname{low}(5) = 2 == \operatorname{low}(4)$!
     - XOR Col 5 with Col 4: `{0, 2} ^ {1, 2} = {0, 1}` $\implies \operatorname{low}(5) = 1 == \operatorname{low}(3)$!
     - XOR Col 5 with Col 3: `{0, 1} ^ {0, 1} = 0`!
     Column `5` becomes **zero**: $H_1$ **loop `[ab] + [bc] + [ac]` is born at step `5` ($t = 2$)**!
3. **Face `6 ([abc])`**: Entries `{3, 4, 5}` $\implies \operatorname{low}(6) = 5$ (unique!).
   Pair **`(5, 6)`**: the 1-cycle born at $t = 2$ dies when face `[abc]` fills it at $t = 3$, giving finite persistence interval **$[2, 3)$** in $H_1$ (and essential interval $[0, \infty)$ in $H_0$ for vertex `0`)!

---

## 5. Complexity Comparison Table

| Algorithm / Representation | Input Size ($m$ simplices) | Time Complexity | Practical Acceleration |
| :--- | :--- | :--- | :--- |
| **Standard ELZ Reduction** | $m$ simplices | $O(m^3)$ worst-case; $O(m)$ empirical | `clear` optimization (kill pivot rows of creators!) |
| **Cohomology Dual Reduction (Ripser)** | $m$ simplices ($O(n^{k+1})$ Rips) | $O(m^3)$ worst; orders faster in practice | Emergent pairs + implicit coboundary matrix |
| **Bottleneck Distance $d_B$** | Diagrams of size $N$ | $O(N^{1.5} \log N)$ | Hopcroft–Karp + binary search / $k$-d trees |
| **Mapper Topological Skeleton** | $n$ points | $O(n \log n)$ + clustering | Reeb-graph nerve approximation |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Exponential Vietoris–Rips Blowup**: Building the full $k$-skeleton of $\mathcal{R}(P, r)$ on $n$ points creates $\binom{n}{k+1}$ simplices ($O(n^3)$ triangles, $O(n^4)$ tetrahedra!), exhausting RAM for $n > 5{,}000$ unless sparse filtrations or alpha complexes (Delaunay subcomplexes in low $d$) are used!
2. **Non-Symmetric Tie-Breaking Without Dimension Ordering**: Ordering simplices by filtration value *without* breaking ties by dimension ($0$-simplices before $1$-simplices before $2$-simplices) breaks the boundary invariant ($\partial\sigma$ must appear in earlier rows than $\sigma$).
3. **Python Implementation Walkthrough ([`geometry_and_tda.py`](../geometry_and_tda.py))**:
   - `VietorisRipsComplex` & `PersistentHomologyBoundaryReduction`: Constructs filtered Vietoris–Rips complexes and performs $\mathbb{F}_2$ column reduction returning exact $(b, d)$ persistence pairs.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`discrete-and-computational-geometry`](../01-discrete-and-computational-geometry/README.md) | [`other-fields/computational-topology-and-persistent-homology.md`](../../../other-fields/computational-topology-and-persistent-homology.md).
- **Verified References**: Edelsbrunner & Harer (2010, *Computational Topology: An Introduction*); Cohen-Steiner, Edelsbrunner & Harer (2007, *Discrete Comput. Geom.*).
- **Mastery Check**:
  - [ ] Prove the Čech–Rips interleaving $\mathcal{C}(P, r) \subseteq \mathcal{R}(P, r) \subseteq \mathcal{C}(P, 2r)$ (and $\sqrt{2}r$ in Euclidean space).
  - [ ] Execute $\mathbb{F}_2$ boundary reduction by hand on a triangle or square filtration and extract all $(b, d)$ pairs.
  - [ ] State the Bottleneck Stability Theorem and explain why points near the diagonal $(b, b+\varepsilon)$ represent topological noise.
  - [ ] Explain why Alpha Complexes outperform Vietoris–Rips Complexes when ambient dimension $d \le 3$.
