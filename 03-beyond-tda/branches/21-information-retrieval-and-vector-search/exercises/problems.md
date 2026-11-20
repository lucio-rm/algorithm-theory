# Information Retrieval, Metric Indexing & Vector Search — Exercise Set (`problems.md`)

**Branch**: `03-beyond-tda/branches/21-information-retrieval-and-vector-search`  
**Companion Implementation**: [`../ir_and_vector_search.py`](../ir_and_vector_search.py)  
**Distribution**: 15 progressive problems across Levels 0–6 (`#problem-1` through `#problem-15`).  
**Instructions**: Attempt each problem independently before consulting [`hints.md`](hints.md) and [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces

<a id="problem-1"></a>
### Exercise 1: Okapi BM25 Term Saturation, Concavity, and Length Normalization
- **Difficulty**: `Level 0`
- **Problem Focus**: Derive the analytical properties of the Okapi BM25 scoring function and trace exact document scores on a small corpus.
- **Statement**:
  Consider the smoothed Robertson–Zaragoza (2009) Okapi BM25 term score for term $t$ in document $d$:
  $$s(t, d) = \operatorname{IDF}(t) \cdot \frac{\operatorname{tf}(t, d)(k_1 + 1)}{\operatorname{tf}(t, d) + K(d)}, \qquad K(d) = k_1\left(1 - b + b \cdot \frac{|d|}{\operatorname{avgdl}}\right), \qquad \operatorname{IDF}(t) = \ln\!\left(1 + \frac{N - \operatorname{df}(t) + 0.5}{\operatorname{df}(t) + 0.5}\right).$$
  1. Prove by differentiating with respect to $x = \operatorname{tf}(t, d) \ge 0$ that $s(t, d)$ is strictly increasing ($s'(x) > 0$), strictly concave ($s''(x) < 0$), and bounded above by the finite saturation ceiling $\sup_{x \ge 0} s(x) = (k_1 + 1)\operatorname{IDF}(t)$.
  2. Explain why the classic unsmoothed IDF formula $\ln\frac{N - \operatorname{df}(t) + 0.5}{\operatorname{df}(t) + 0.5}$ turns negative when $\operatorname{df}(t) > N/2$, and why non-negativity $s(t, d) \ge 0$ is mandatory for WAND dynamic pruning.
  3. On the 4-document corpus $d_0 = [\text{"graph"}, \text{"search"}, \text{"graph"}, \text{"index"}]$, $d_1 = [\text{"vector"}, \text{"search"}, \text{"lsh"}, \text{"index"}]$, $d_2 = [\text{"graph"}, \text{"bm25"}, \text{"wand"}, \text{"block"}, \text{"search"}, \text{"prune"}, \text{"graph"}, \text{"index"}]$, $d_3 = [\text{"wand"}, \text{"index"}, \text{"bm25"}, \text{"prune"}]$ with $k_1 = 1.2, b = 0.75$, compute $\operatorname{BM25}(Q, d)$ for $Q = [\text{"graph"}, \text{"wand"}]$ by hand and verify in Python using `InvertedBM25Index`.

<a id="problem-2"></a>
### Exercise 2: Charikar's SimHash Random Hyperplane LSH & Cosine Collision Law
- **Difficulty**: `Level 0`
- **Problem Focus**: Prove the exact collision probability $1 - \theta/\pi$ of a random Gaussian hyperplane and verify angular locality preservation.
- **Statement**:
  Let $u, v \in \mathbb{R}^d \setminus \{0\}$ form angle $\theta = \arccos\!\left(\frac{\langle u, v \rangle}{\|u\|_2 \|v\|_2}\right) \in [0, \pi]$, and draw $r \sim \mathcal{N}(0, I_d)$. Define the 1-bit SimHash function $h_r(x) = \mathbf{1}[\langle r, x \rangle \ge 0]$.
  1. Using the 2D projection of $r$ onto $\operatorname{span}(u, v)$ and rotational invariance of $\mathcal{N}(0, I_d)$, prove that $\mathbb{P}_r[h_r(u) = h_r(v)] = 1 - \frac{\theta}{\pi}$.
  2. For a $k$-bit concatenated signature $g(x) = (h_{r_1}(x), \dots, h_{r_k}(x))$ across $L$ independent hash tables, derive the exact probability $1 - (1 - (1 - \theta/\pi)^k)^L$ that $u$ and $v$ collide in at least one table.
  3. Verify the collision probability law and multi-table retrieval in Python using `SimHashLSH`.

---

## Level 1 — Standard Baseline Implementation

<a id="problem-3"></a>
### Exercise 3: Broder's WAND (Weak AND) Pivot Pruning Invariant
- **Difficulty**: `Level 1`
- **Problem Focus**: Prove the exactness invariant of the WAND dynamic pruning operator and trace cursor jumps against exhaustive scoring.
- **Statement**:
  1. State the WAND pivot selection rule over sorted active cursors $c_0.\text{doc} \le c_1.\text{doc} \le \dots \le c_{m-1}.\text{doc}$ with term upper bounds $U_{t_i} = \max_{d \in \mathcal{L}(t_i)} s(t_i, d)$ and current top-$k$ heap threshold $\theta$.
  2. Prove rigorously that if $p$ is the smallest index such that $\sum_{i=0}^p q_i U_{t_i} \ge \theta$ and $d_{\text{piv}} = c_p.\text{doc}$, then no document $d$ with $c_0.\text{doc} \le d < d_{\text{piv}}$ can have total score $\operatorname{BM25}(Q, d) \ge \theta$.
  3. Explain why, when $c_0.\text{doc} < d_{\text{piv}}$, WAND must select a leading cursor $c_i$ satisfying $c_i.\text{doc} < d_{\text{piv}}$ (rather than merely $i < p$) to advance to $d_{\text{piv}}$ so termination is guaranteed when multiple cursors tie at $d_{\text{piv}}$.
  4. Verify in Python that `InvertedBM25Index.search_wand` returns top-$k$ results identical to `search_exhaustive` while scoring fewer postings.

<a id="problem-4"></a>
### Exercise 4: Datar–Immorlica–Indyk–Mirrokni Euclidean $p$-Stable LSH (E2LSH)
- **Difficulty**: `Level 1`
- **Problem Focus**: Derive the closed-form Gaussian E2LSH bucket collision probability $p(c)$ and verify monotonicity in distance $c$ and bucket width $w$.
- **Statement**:
  In E2LSH (Datar et al. 2004), each hash function is $h_{a,b}(x) = \lfloor (\langle a, x \rangle + b)/w \rfloor$ where $a \sim \mathcal{N}(0, I_d)$ and $b \sim \operatorname{Uniform}[0, w)$.
  1. Using 2-stability of Gaussian projections ($\langle a, u - v \rangle \sim \|u - v\|_2 Z$ with $Z \sim \mathcal{N}(0, 1)$), derive the exact collision probability at distance $c = \|u - v\|_2 > 0$:
     $$p(c) = \int_0^w \frac{2}{c} f_Z\!\left(\frac{t}{c}\right)\left(1 - \frac{t}{w}\right) dt = 1 - 2\Phi\!\left(-\frac{w}{c}\right) - \frac{2}{\sqrt{2\pi}(w/c)}\left(1 - e^{-w^2/(2c^2)}\right).$$
  2. Prove that $p(c)$ is strictly decreasing in $c \in (0, \infty)$ for fixed $w > 0$ and strictly increasing in $w \in (0, \infty)$ for fixed $c > 0$.
  3. Verify the exact closed-form integral against Monte Carlo bucket simulation and `EuclideanLSH` in Python.

---

## Level 2 — Core Algorithmic Design

<a id="problem-5"></a>
### Exercise 5: Ding–Suel Block-Max WAND (BMW) & Block-Skip Mechanics
- **Difficulty**: `Level 2`
- **Problem Focus**: Construct a concrete posting-list instance where WAND evaluates a false pivot due to a global outlier while Block-Max WAND skips the entire block without decoding postings.
- **Statement**:
  1. Prove the Block-Max WAND skip theorem: when pivot $d_{\text{piv}}$ passes the global WAND test $\sum_{i=0}^{\text{last\_piv}} q_i U_{t_i} \ge \theta$ but fails the local block-max test $\sum_{i=0}^{\text{last\_piv}} q_i U_{t_i, b(i, d_{\text{piv}})} < \theta$, every document $d \in [d_{\text{piv}}, \text{next\_target} - 1]$ has score $< \theta$, where $\text{next\_target} = \max(d_{\text{piv}} + 1,\; \min(\min_{i \le \text{last\_piv}} \text{end}_i + 1,\; c_{\text{last\_piv}+1}.\text{doc}))$.
  2. Construct a synthetic corpus with rare high-scoring outlier blocks and verify in Python using `InvertedBM25Index` (`search_exhaustive`, `search_wand`, `search_bmw`) that all three return the exact same top-$k$ list while `search_bmw` records `blocks_skipped > 0` and strictly fewer `postings_scored` than both exhaustive search and WAND.

<a id="problem-6"></a>
### Exercise 6: Product Quantization (PQ) & Asymmetric Distance Computation (ADC)
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove the additive subspace decomposition of squared Euclidean distance under Product Quantization and verify $O(m)$ ADC lookup exactness.
- **Statement**:
  Let $\mathbb{R}^d = \mathbb{R}^{d_{\text{sub}}} \times \dots \times \mathbb{R}^{d_{\text{sub}}}$ ($m$ subspaces, $d_{\text{sub}} = d / m$), with learned codebooks $C^{(s)} = \{C^{(s)}_0, \dots, C^{(s)}_{K-1}\} \subset \mathbb{R}^{d_{\text{sub}}}$ for $s \in \{0, \dots, m-1\}$.
  1. Prove that for any unquantized query $q = (q^{(0)}, \dots, q^{(m-1)}) \in \mathbb{R}^d$ and any quantized database code $c(x) = (c_0, \dots, c_{m-1})$ with reconstruction $\hat{x} = (C^{(0)}_{c_0}, \dots, C^{(m-1)}_{c_{m-1}})$:
     $$\|q - \hat{x}\|_2^2 = \sum_{s=0}^{m-1} \|q^{(s)} - C^{(s)}_{c_s}\|_2^2 = \sum_{s=0}^{m-1} T[s][c_s].$$
  2. Derive the bit compression ratio $\frac{32 d}{m \log_2 K}$ for 32-bit floats and compare the query operation count $O(dK + nm)$ of PQ-ADC against $\Theta(nd)$ exact scanning.
  3. Verify in Python using `ProductQuantizer` that `adc_squared_distance` matches `l2_dist_sq(query, pq.decode(code))` to machine precision ($< 10^{-10}$) on all encoded vectors.

<a id="problem-7"></a>
### Exercise 7: HNSW Skip-List Level Distribution & Memory Bound
- **Difficulty**: `Level 2`
- **Problem Focus**: Derive the geometric tail distribution of HNSW node levels $\ell(p) = \lfloor -\ln(U) \cdot m_L \rfloor$ and compute expected total graph edges across all layers.
- **Statement**:
  In HNSW (Malkov & Yashunin 2020), each inserted node $p$ draws $U \sim \operatorname{Uniform}(0, 1]$ and is assigned maximum layer $\ell(p) = \lfloor -\ln(U) \cdot m_L \rfloor$ with scale $m_L = 1 / \ln M$ ($M \ge 2$).
  1. Prove that for every integer $k \ge 0$, $\mathbb{P}[\ell(p) \ge k] = e^{-k / m_L} = M^{-k}$, so $\ell(p)$ follows a geometric distribution with parameter $1 - 1/M$.
  2. Given degree cap $M_{\max 0} = 2M$ at layer $0$ and $M$ at every upper layer $k \ge 1$, prove that the expected total number of directed edges across all layers in an $n$-node HNSW index is bounded by:
     $$\mathbb{E}[|E_{\text{total}}|] \le n \left(2M + M \sum_{k=1}^\infty M^{-k}\right) = n M \left(2 + \frac{1}{M - 1}\right).$$
  3. Verify the empirical level distribution and layer-degree invariants in Python using `HNSWIndex`.

<a id="problem-8"></a>
### Exercise 8: Relative Neighborhood Graph (RNG) Diversity vs. Naive $k$-NN Disconnection
- **Difficulty**: `Level 2`
- **Problem Focus**: Construct a clustered geometric point set where naive $M$-nearest-neighbor graph construction disconnects clusters while HNSW's Algorithm 4 / Vamana's `RobustPrune` preserves global reachability.
- **Statement**:
  Consider two clusters $C_1, C_2 \subset \mathbb{R}^2$ separated by distance $10.0$, where each cluster has $6$ points tightly packed within radius $0.1$, and degree cap is $M = 4$.
  1. Prove that if each point $p \in C_1$ connects solely to its $M = 4$ closest Euclidean neighbors (`select_neighbors_simple`), every edge from $C_1$ stays inside $C_1$ ($|C_1| - 1 = 5 \ge 4$), leaving $C_1$ and $C_2$ in **disconnected components**!
  2. Prove that under HNSW's Algorithm 4 (`_select_neighbors_heuristic` with `keep_pruned=False`) or Vamana's `robust_prune(alpha=1.0)`, the first selected intra-cluster neighbor $r \in C_1$ occludes all other intra-cluster points $e \in C_1$ sharing the same direction ($\|r - e\|_2 < \|p - e\|_2$), forcing the node to reserve an out-edge for the inter-cluster bridge to $C_2$!
  3. Verify in Python that RNG heuristic selection connects $C_1 \leftrightarrow C_2$ while naive $M$-closest selection fails to reach $C_2$ from $C_1$.

---

## Level 3 — Intermediate Synthesis

<a id="problem-9"></a>
### Exercise 9: Indyk–Motwani LSH Amplification Theorem & Optimal $(k, L)$ Sizing
- **Difficulty**: `Level 3`
- **Problem Focus**: Prove the Indyk–Motwani $(r, cr, p_1, p_2)$-LSH amplification theorem and derive the exact exponent $\rho = \frac{\ln(1/p_1)}{\ln(1/p_2)}$.
- **Statement**:
  Given an $(r, cr, p_1, p_2)$-sensitive family $\mathcal{H}$ with $0 < p_2 < p_1 < 1$:
  1. Prove that setting $k = \lceil \log_{1/p_2} n \rceil$ guarantees that any far point $v$ ($\|q - v\|_2 \ge cr$) collides with query $q$ in a fixed $k$-hash table with probability $p_2^k \le 1/n$.
  2. Prove that the near neighbor $p^*$ ($\|q - p^*\|_2 \le r$) collides with $q$ in a fixed table with probability $p_1^k \ge p_1 n^{-\rho}$ where $\rho = \frac{\ln(1/p_1)}{\ln(1/p_2)}$, and that using $L = \lceil \frac{1}{p_1} n^\rho \ln(1/\delta) \rceil$ tables achieves recall $\ge 1 - \delta$ while examining at most $L$ far candidates in expectation.
  3. Write a Python optimization routine that computes $(k, L, \rho)$ from `e2lsh_collision_prob` across candidate bucket widths $w$ to minimize $\rho$ for $c = 2.0$, and verifies empirical recall vs. false-positive rate.

---

## Level 4 — Advanced Reductions & Approximation Algorithms

<a id="problem-10"></a>
### Exercise 10: Vamana Two-Pass $\alpha$-RNG `RobustPrune` ($\alpha = 1.0$ vs. $\alpha > 1.0$)
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze why Vamana / DiskANN runs two passes ($\alpha = 1.0$ then $\alpha > 1.0$) and prove how $\alpha > 1.0$ shrinks the exclusion lune to admit long-range shortcuts.
- **Statement**:
  In Vamana (`VamanaIndex.robust_prune`), candidate $p'$ is pruned by already-selected neighbor $p^*$ of $p$ iff $\alpha \|p^* - p'\|_2 \le \|p - p'\|_2$.
  1. On a 1D line of $n$ equally spaced points $x_i = i \in \mathbb{R}^1$ ($i = 0, \dots, n-1$), prove that for $\alpha = 1.0$, once $p = 0$ selects its closest right neighbor $p^* = 1$, *every* further point $p' = m \ge 2$ satisfies $1.0 \cdot |1 - m| = m - 1 \le |0 - m| = m$ and is pruned! Conclude that $\alpha = 1.0$ on a 1D line produces only unit-step edges $i \to i \pm 1$ of diameter $n - 1$.
  2. Now suppose $\alpha = 2.0$. Prove that after $p = 0$ selects $p_1^* = 1$, point $p' = 2$ satisfies $2.0 \cdot |1 - 2| = 2 \le |0 - 2| = 2$ (pruned), whereas $p_2^* = 3$ satisfies $2.0 \cdot |1 - 3| = 4 > |0 - 3| = 3$ (**survives!**), and inductively $p = 0$ selects exponentially spaced powers $p_k^* = 2^k - 1 \in \{1, 3, 7, 15, \dots\}$, collapsing greedy search hop count from $\Theta(n)$ to $O(\log n)$!
  3. Verify this exact exponential shortcut formation and hop-count collapse on a 1D line in Python using `VamanaIndex.robust_prune`.

<a id="problem-11"></a>
### Exercise 11: DiskANN Hybrid Architecture: In-RAM PQ Routing + SSD Full-Precision Reranking
- **Difficulty**: `Level 4`
- **Problem Focus**: Quantify the recall improvement and I/O budget of DiskANN's two-tier search (beam routing via RAM PQ-ADC tables followed by exact vector reranking of visited SSD pages).
- **Statement**:
  1. Show that during a beam search of width $L_{\text{search}}$ over an $R$-regular Vamana graph, at most $L_{\text{search}}$ vertices are expanded (each fetching 1 SSD page containing the node's exact vector and $R$ neighbor IDs), while up to $L_{\text{search}} \cdot R$ neighbor distances are evaluated in RAM using PQ-ADC lookup tables.
  2. Explain why pure PQ-ADC ranking without exact reranking suffers quantization rank-inversion errors among the top-$k$ closest neighbors, and how reranking the $\le L_{\text{search}}$ already-fetched exact vectors eliminates quantization error at **zero extra SSD I/Os**.
  3. Verify in Python using `DiskANNIndex` that hybrid PQ-beam + exact reranking achieves higher top-$k$ recall than raw PQ-ADC ranking while bounding expanded SSD node reads by $L_{\text{search}}$.

<a id="problem-12"></a>
### Exercise 12: Subspace Correlation Trap & Orthogonal Pre-Rotation (OPQ / JL-PQ)
- **Difficulty**: `Level 4`
- **Problem Focus**: Construct a skewed-variance dataset where axis-aligned Product Quantization fails, and prove how random orthogonal pre-rotation equalizes per-subspace distortion.
- **Statement**:
  Suppose $P \subset \mathbb{R}^d$ ($d = 16, m = 4, d_{\text{sub}} = 4$) has all signal energy concentrated in subspace $0$ ($\operatorname{Var}(x_j) = 100$ for $0 \le j < 4$) and near-zero energy in subspaces $1, 2, 3$ ($\operatorname{Var}(x_j) = 10^{-4}$ for $4 \le j < 16$).
  1. Prove that axis-aligned PQ assigns only $K$ centroids ($1$ codebook) to the $4$-dimensional high-variance manifold in subspace $0$, leaving its quantization MSE equal to single-codebook $k$-means on $\mathbb{R}^4$, while wasting $3$ codebooks on noise.
  2. Prove that applying an orthogonal rotation $Q \in O(d)$ (e.g., QR-orthonormalized Gaussian or Walsh–Hadamard matrix) preserves all pairwise Euclidean distances $\|Qx - Qy\|_2 = \|x - y\|_2$ exactly while equalizing expected coordinate variance $\mathbb{E}[(Qx)_j^2] = \frac{1}{d}\mathbb{E}[\|x\|_2^2]$ across all $m$ subspaces.
  3. Implement orthogonal pre-rotation + `ProductQuantizer` in Python and verify that rotated PQ achieves strictly lower quantization MSE on skewed-subspace data than axis-aligned PQ.

---

## Level 5 — Doctoral Research Preparation

<a id="problem-13"></a>
### Exercise 13: Orthogonal Vectors Hypothesis (OVH / SETH) Reduction to Exact High-Dimensional NN
- **Difficulty**: `Level 5`
- **Problem Focus**: Prove Theorem 5 in full detail and implement the exact reduction from Orthogonal Vectors to Exact Euclidean Nearest Neighbor Search.
- **Statement**:
  1. Complete the formal proof that for binary vectors $a, b \in \{0, 1\}^d$ with complement $\bar{b} = \mathbf{1} - b$, restricting $a$ to fixed Hamming weight $w = \|a\|_1 = \|a\|_2^2$ gives:
     $$\|a - \bar{b}\|_2^2 = \|\bar{b}\|_2^2 - w + 2\langle a, b \rangle,$$
     so $\min_{a \in A_w} \|a - \bar{b}\|_2^2 = \|\bar{b}\|_2^2 - w \iff \exists a \in A_w \text{ with } \langle a, b \rangle = 0$.
  2. Deduce via Williams' (2005) SETH $\implies$ OVH reduction that any exact Euclidean NN data structure with $O(n^{2-\varepsilon})$ preprocessing and $O(n^{1-\varepsilon})$ query time for $d = \omega(\log n)$ refutes SETH.
  3. Implement this exact OV-to-NN reduction in Python and verify it against brute-force inner-product search across random and planted orthogonal binary vector sets.

<a id="problem-14"></a>
### Exercise 14: Data-Independent vs. Data-Dependent LSH Exponents ($\rho = 1/c$ vs. $\rho = 1/(2c^2 - 1)$)
- **Difficulty**: `Level 5`
- **Problem Focus**: Analyze why data-independent $\ell_2$ LSH cannot beat $\rho = 1/c$ (O'Donnell–Wu–Zhou 2014) and how Andoni–Razenshteyn (2015) spherical cap hashing achieves $\rho = \frac{1}{2c^2 - 1}$.
- **Statement**:
  1. Prove that for two points $u, v$ on the unit sphere $S^{d-1}$ separated by Euclidean distance $\sqrt{2}$ (orthogonal vectors, $\langle u, v \rangle = 0$), any point $q$ at distance $r = \sqrt{2}/c$ from $u$ has distance $\approx \sqrt{2}$ ($c$-far) from typical sphere points, and derive why carving the sphere with Gaussian caps centered at distance $\sqrt{2}$ improves the near-vs-far collision exponent on $S^{d-1}$ to $\rho_{\text{sphere}}(c) = \frac{1}{2c^2 - 1}$ when $r \ll \sqrt{2}$.
  2. Explain how Andoni & Razenshteyn (2015) reduce general Euclidean space $\mathbb{R}^d$ to the isotropic spherical case by recursively isolating dense clusters of diameter $\le 2cr$ and applying spherical LSH to the residual points.
  3. Write a Python numerical verification comparing the data-independent exponent $1/c$, the finite-$w$ E2LSH exponent $\frac{\ln(1/p(1))}{\ln(1/p(c))}$, and the Andoni–Razenshteyn exponent $\frac{1}{2c^2 - 1}$ for $c \in \{1.5, 2.0, 3.0\}$.

---

## Level 6 — Frontier Research Challenge

<a id="problem-15"></a>
### Exercise 15: Indyk–Xu (2023) Worst-Case Proximity-Graph Guarantees vs. Fast-Build Local Minimum Traps
- **Difficulty**: `Level 6`
- **Problem Focus**: Prove Indyk & Xu's (NeurIPS 2023) dichotomy between slow-preprocessing Vamana ($O(\log_\alpha \Delta)$ hops) and fast-preprocessing beam-limited proximity graphs ($\Omega(n)$ trap instances).
- **Statement**:
  1. Prove Theorem 6: when `RobustPrune` with $\alpha > 1$ runs over all $n - 1$ candidates (**slow preprocessing**), every vertex $u$ either links directly to the true nearest neighbor $p^*$ or links to a witness $v \in N_{\text{out}}(u)$ satisfying $\|v - p^*\|_2 \le \frac{1}{\alpha}\|u - p^*\|_2$, guaranteeing geometric distance decay to an $\frac{\alpha+1}{\alpha-1}$-ANN in $O(\log_\alpha \Delta)$ greedy hops.
  2. Construct an explicit adversarial dataset where **fast-preprocessing** Vamana (with small beam `L_build` during construction) fails to discover the long-range bridge between two distant clusters during `greedy_search(L_build)`, whereas **slow-preprocessing** Vamana (evaluating all $n - 1$ candidates in `robust_prune`) retains the bridge and reaches the target in $O(1)$ hops!
  3. Implement and verify this exact slow-preprocessing vs. fast-preprocessing separation in Python using `VamanaIndex`.
