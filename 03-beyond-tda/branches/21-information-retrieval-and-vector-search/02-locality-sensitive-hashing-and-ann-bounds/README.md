# Sub-Branch 21.2 — Locality-Sensitive Hashing, Quantization, and ANN Lower Bounds

> **Parent Treatise**: [Branch 21 Monograph](../README.md)  
> **Companion Module**: [`ir_and_vector_search.py`](../ir_and_vector_search.py) (`EuclideanLSH`, `SimHashLSH`, `ProductQuantizer`, `e2lsh_collision_prob`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) (Exercises 3–4, 6) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Once retrieval shifts from sparse lexical tokens to dense $d$-dimensional semantic embeddings ($d \in [128, 1536]$), inverted posting lists lose their sparsity advantage. Classical spatial trees such as $k$-d trees or R-trees partition space along axis-aligned hyperplanes, thriving in $d = 2$ or $3$ but collapsing in high dimension: almost every query ball intersects $2^d$ hypercubes or forces visiting nearly all $n$ points (the **curse of dimensionality**).

Two complementary breakthroughs tame high-dimensional nearest-neighbor search:

1. **Locality-Sensitive Hashing (LSH)**: Classical hash functions deliberately destroy locality so colliding keys look random. LSH flips that objective: design random hash families where *nearby* vectors collide with high probability $p_1$ while *far* vectors collide with low probability $p_2 \ll p_1$. Amplifying via $k$-hash concatenation (AND) and $L$-table replication (OR) finds $c$-approximate nearest neighbors in sublinear $O(n^\rho)$ query time, where **data-dependent** spherical hashing pushes $\rho$ down to $\frac{1}{2c^2 - 1}$ (Andoni & Razenshteyn 2015).
2. **Product Quantization (PQ)**: When $n = 10^9$ vectors cannot fit in DRAM ($10^9 \times 512 \text{ B} = 512\text{ GB}$), split each $d$-dimensional vector into $m$ short blocks of dimension $d/m$, quantize each block independently to $K = 256$ learned centroids ($1$ byte per subspace), compressing vectors $32\times$–$64\times$ while computing distances via $O(m)$ lookup additions (**Asymmetric Distance Computation**).

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $P \subset \mathbb{R}^d,\; \lvert P \rvert = n$ | Dataset of $n$ points in $d$-dimensional Euclidean space under metric $\operatorname{dist}(u, v) = \lVert u - v \rVert_2$. |
| $(c, r)$-ANN | Decision/search promise problem: if $\exists p \in P$ with $\lVert q - p \rVert_2 \le r$, return $p' \in P$ with $\lVert q - p' \rVert_2 \le c r$ ($c > 1$). |
| $(r, cr, p_1, p_2)$-LSH | Distribution $\mathcal{H}$ over hash functions $h: \mathbb{R}^d \to U$ such that $\lVert u-v \rVert_2 \le r \implies \mathbb{P}[h(u)=h(v)] \ge p_1$ and $\lVert u-v \rVert_2 \ge cr \implies \mathbb{P}[h(u)=h(v)] \le p_2$, with $p_1 > p_2$. |
| $\rho = \frac{\ln(1/p_1)}{\ln(1/p_2)}$ | Sublinear LSH exponent governing query time $\tilde{O}(n^\rho)$ and space $\tilde{O}(n^{1+\rho})$. |
| $m, K, d_{\text{sub}} = d/m$ | Number of PQ subspaces $m$, centroids per subspace $K$ (codebook $C^{(s)} \in \mathbb{R}^{K \times d_{\text{sub}}}$), and subvector length $d_{\text{sub}}$. |
| $T \in \mathbb{R}^{m \times K}$ | ADC distance lookup table for query $q$: $T[s][j] = \lVert q^{(s)} - C^{(s)}_j \rVert_2^2$. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Indyk–Motwani (1998) AND/OR LSH Amplification Theorem
**Theorem**: *Given an $(r, cr, p_1, p_2)$-sensitive family $\mathcal{H}$ with $0 < p_2 < p_1 < 1$, choosing $k = \lceil \log_{1/p_2} n \rceil$ and $L = \lceil n^\rho \rceil$ where $\rho = \frac{\ln(1/p_1)}{\ln(1/p_2)} \in (0, 1)$ solves $(c, r)$-ANN in $O(d n^\rho)$ expected query time and $O(n^{1+\rho} + dn)$ space with constant success probability.*

**Step-by-Step Proof**:
1. Define composite hash $g_j(x) = (h_{j,1}(x), \dots, h_{j,k}(x))$ from $k$ independent draws of $\mathcal{H}$ across $j = 1, \dots, L$ tables.
2. For any far point $v$ with $\|q - v\|_2 \ge cr$, independence gives $\mathbb{P}[g_j(q) = g_j(v)] \le p_2^k \le p_2^{\log_{1/p_2} n} = \frac{1}{n}$. By linearity of expectation, the expected number of far collisions per table is $\le n \cdot \frac{1}{n} = 1$, so across all $L$ tables at most $L = n^\rho$ far candidates are examined in expectation.
3. For a near neighbor $p^*$ with $\|q - p^*\|_2 \le r$, each table collides with probability at least:
   $$p_1^k \ge p_1^{\log_{1/p_2} n + 1} = p_1 \cdot n^{-\frac{\ln(1/p_1)}{\ln(1/p_2)}} = p_1 n^{-\rho}.$$
4. Choosing $L = \lceil \frac{1}{p_1} n^\rho \rceil$ tables makes the probability that *every* table misses $p^*$ satisfy $(1 - p_1 n^{-\rho})^L \le \exp(-L p_1 n^{-\rho}) \le e^{-1}$, giving constant recall $\ge 1 - e^{-1} \approx 0.632$ (boosted to $1 - \delta$ via $O(\ln(1/\delta))$ repetition) in $O(d k L) = \tilde{O}(d n^\rho)$ time. $\blacksquare$

### B. Data-Independent vs. Data-Dependent Euclidean Exponent & SETH Hardness
1. **Gaussian $p$-Stable E2LSH** (Datar et al. 2004): $h_{a,b}(x) = \lfloor (\langle a, x \rangle + b)/w \rfloor$ ($a \sim \mathcal{N}(0, I_d), b \sim U[0,w)$) has collision probability $p(c) = \int_0^w \frac{1}{c} f_{\mathcal{N}}(t/c)(1 - t/w)\,dt$, achieving $\rho \to 1/c$ as $w$ scales—which O'Donnell–Wu–Zhou (2014) proved optimal among all data-independent hashes.
2. **Optimal Data-Dependent Hashing (Andoni & Razenshteyn 2015)**: By recursively partitioning dense clusters onto spheres and applying spherical cap LSH (where points inside a cone avoid worst-case ambient curvature), the exponent improves strictly to:
   $$\rho = \frac{1}{2c^2 - 1} + o(1) \qquad (\text{e.g. for } c = 2:\; \rho = \tfrac{1}{7} \approx 0.143 \text{ vs. } \tfrac{1}{2} = 0.5).$$
3. **Why Exact High-Dim NN Hits a Barrier (OVH / SETH)**: Reducing $N$-vector Orthogonal Vectors ($a_i, b_j \in \{0,1\}^d$) to exact nearest-neighbor search in $\{0,1\}^{d}$ shows that any exact subquadratic $O(n^{2-\varepsilon})$ high-dimensional NN data structure with $d = \omega(\log n)$ refutes the Strong Exponential Time Hypothesis (SETH).

### C. Product Quantization ADC Identity & Error Decomposition (Jégou et al. 2011)
Writing $x = (x^{(0)}, \dots, x^{(m-1)})$ and quantized reconstruction $q_{\text{pq}}(x) = (C^{(0)}_{c_0}, \dots, C^{(m-1)}_{c_{m-1}})$:
$$\|y - q_{\text{pq}}(x)\|_2^2 = \sum_{s=0}^{m-1} \|y^{(s)} - C^{(s)}_{c_s}\|_2^2 = \sum_{s=0}^{m-1} T[s][c_s],$$
which costs $O(dK)$ once per query to build $T$, then $O(m)$ additions per database code—independently of ambient dimension $d$! Moreover, by orthogonality of subspaces, total MSE splits additively: $\mathbb{E}[\|x - q_{\text{pq}}(x)\|_2^2] = \sum_{s=0}^{m-1} \mathbb{E}[\|x^{(s)} - C^{(s)}_{c_s}\|_2^2]$.

---

## 4. Worked Numerical Trace

### Trace A — SimHash & E2LSH Collision Arithmetic
Let $d = 4$, $x = (1, 0, 0, 0)^T$, $y = (\cos\theta, \sin\theta, 0, 0)^T$ at angle $\theta = \pi/6$ ($30^\circ$).
- **SimHash** single hyperplane probability: $\mathbb{P}[\operatorname{sgn}(\langle r, x \rangle) = \operatorname{sgn}(\langle r, y \rangle)] = 1 - \frac{\theta}{\pi} = 1 - \frac{1}{6} = \frac{5}{6} \approx 0.8333$. With $k = 4$ bits per table, collision probability is $(5/6)^4 \approx 0.4823$; across $L = 6$ tables, recall is $1 - (1 - 0.4823)^6 \approx 0.9808$. Meanwhile an orthogonal vector ($\theta = \pi/2$) collides per table with $(1/2)^4 = 1/16 = 0.0625$.
- **E2LSH** with $w = 4.0$: At distance $c_1 = 0.5$ ($r = w/c_1 = 8$), `e2lsh_collision_prob(0.5, 4.0)` $= 1 - 2\Phi(-8) - \frac{2}{8\sqrt{2\pi}}(1 - e^{-32}) \approx 0.90026$. At far distance $c_2 = 8.0$ ($r = 0.5$), `e2lsh_collision_prob(8.0, 4.0)` $\approx 0.19542$, giving empirical ratio $\rho = \frac{\ln(1/0.90026)}{\ln(1/0.19542)} \approx 0.0644$ at finite $w = 4$.

### Trace B — Product Quantization ADC Lookup
Take $d = 4$, $m = 2$ subspaces ($d_{\text{sub}} = 2$), $K = 2$ centroids per subspace:
- Codebook $0$: $C^{(0)}_0 = (0, 0)$, $C^{(0)}_1 = (4, 0)$.
- Codebook $1$: $C^{(1)}_0 = (0, 1)$, $C^{(1)}_1 = (0, 5)$.
- Database vector $x = (3.8, 0.2, 0.1, 4.9)$ encodes to $c(x) = (1, 1)$ (decoded $\hat{x} = (4, 0, 0, 5)$).
- Query $y = (3, 1, 0, 4)$ builds $2 \times 2$ table $T$:
  - $T[0] = [\|(3,1)-(0,0)\|_2^2,\, \|(3,1)-(4,0)\|_2^2] = [10, 2]$.
  - $T[1] = [\|(0,4)-(0,1)\|_2^2,\, \|(0,4)-(0,5)\|_2^2] = [9, 1]$.
- ADC score for $x$: $T[0][1] + T[1][1] = 2 + 1 = 3$, matching exact $\|y - \hat{x}\|_2^2 = (3-4)^2 + 1^2 + 0^2 + (4-5)^2 = 3$ identically!

---

## 5. Algorithm Construction & Complexity Comparison Table

| Method | Query Exponent / Time | Space Footprint | Guarantees & Limitations |
| :--- | :--- | :--- | :--- |
| **Linear Scan (Exact)** | $\Theta(n d)$ | $\Theta(n d)$ | Exact; SETH barrier blocks $O(n^{2-\varepsilon})$ all-pairs exact NN |
| **E2LSH (Data-Independent)** | $\tilde{O}(d n^{1/c})$ (or $\tilde{O}(d n^\rho)$) | $\tilde{O}(n^{1+\rho} + nd)$ | Worst-case probabilistic $(c, r)$-ANN; high memory for large $L$ |
| **Andoni–Razenshteyn (2015)** | $O(d n^{1/(2c^2-1) + o(1)})$ | $O(n^{1 + 1/(2c^2-1)+o(1)} + nd)$ | Optimal cell-probe/LSH exponent for $\ell_2$ via spherical data-dependent trees |
| **Product Quantization (ADC)** | $O(dK + n m)$ scan | $O(n m \log_2 K + d K)$ | Compact $m$ bytes/vector; heuristic distortion (depends on subspace correlation) |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Correlated Subspaces Without Rotation in PQ**: If all variance sits in the first $d_{\text{sub}}$ coordinates while remaining subspaces are near zero, $m - 1$ codebooks waste bits while subspace $0$ saturates distortion. Applying a random orthogonal JL/Hadamard rotation (OPQ/ITQ) before PQ equalizes variance across subspaces.
2. **Symmetric vs. Asymmetric Quantized Distance (SDC vs. ADC)**: Quantizing *both* query and database adds quantization noise twice ($\|q(y) - q(x)\|_2^2$); ADC keeps query $y$ unquantized in lookup table $T$, strictly reducing expected error.
3. **Under-Parameterized LSH Tables ($L$ too small, $k$ too large)**: Increasing $k$ shrinks false positives exponentially ($p_2^k$), but if $L \ll p_1^{-k}$ misses true near neighbors, recall collapses to zero.
4. **Python Correspondence**: Inspect `EuclideanLSH`, `SimHashLSH`, `e2lsh_collision_prob`, and `ProductQuantizer` (`.fit`, `.encode`, `.compute_distance_table`, `.adc_squared_distance`, `.search_adc`) in [`ir_and_vector_search.py`](../ir_and_vector_search.py).

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Related Branches**: [`../README.md`](../README.md) | [`02-advanced-tda/streaming-algorithms-and-linear-sketches`](../../../../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md) | [`02-advanced-tda/metric-embeddings-bourgain-and-frt`](../../../../02-advanced-tda/metric-embeddings-bourgain-and-frt/README.md) | [`02-advanced-tda/fine-grained-complexity`](../../../../02-advanced-tda/fine-grained-complexity/README.md).
- **Verified References**: Johnson & Lindenstrauss (1984, `jl-1984-lemma`, DOI `10.1090/conm/026/737400`); Indyk & Motwani (1998, `indyk1998approximate`, DOI `10.1145/276698.276876`); Jégou, Douze & Schmid (2011, `jegou2011product`, DOI `10.1109/TPAMI.2010.57`); Andoni & Razenshteyn (2015, `andoni2015optimal`, DOI `10.1145/2746539.2746555`).
- **Mastery Check**:
  - [ ] Derive $k = \lceil \log_{1/p_2} n \rceil$, $L = \lceil n^\rho \rceil$, and $\rho = \frac{\ln(1/p_1)}{\ln(1/p_2)}$ from the Indyk–Motwani false-positive / false-negative trade-off.
  - [ ] Contrast data-independent $\rho \approx 1/c$ against Andoni–Razenshteyn's data-dependent $\rho = 1/(2c^2 - 1)$.
  - [ ] Prove that PQ-ADC evaluates $\|y - q_{\text{pq}}(x)\|_2^2$ in $O(m)$ additions after $O(dK)$ precomputation.
  - [ ] Verify `EuclideanLSH`, `SimHashLSH`, and `ProductQuantizer` in [`ir_and_vector_search.py`](../ir_and_vector_search.py).
