# Branch 21 — Information Retrieval, Metric Indexing & Vector Similarity Search

> **Position in Curriculum**: Stage 03 (Beyond Core TDA) — Branch 21  
> **Primary Companion Module**: [`ir_and_vector_search.py`](./ir_and_vector_search.py)  
> **Lecture Deck**: `../../../slides/beyond-tda/21-information-retrieval-and-vector-search.html`  
> **Exercise Suite**: [`problems.md`](./exercises/problems.md) | [`hints.md`](./exercises/hints.md) | [`solutions.md`](./exercises/solutions.md)  
> **Sub-Branches**: [01 Lexical Retrieval, BM25 & WAND Pruning](./01-lexical-retrieval-bm25-and-wand-pruning/README.md) | [02 Locality-Sensitive Hashing & ANN Bounds](./02-locality-sensitive-hashing-and-ann-bounds/README.md) | [03 Proximity Graphs: HNSW & DiskANN](./03-proximity-graphs-hnsw-and-diskann/README.md)

---

## Stage A — Plain-Language Intuition: Sublinear Search Across Sparse Words and Dense High-Dimensional Spaces

Modern search engines, recommendation systems, and Retrieval-Augmented Generation (RAG) pipelines face a single overarching algorithmic challenge: given a corpus of $N \sim 10^9$ items and an incoming query $q$, return the top-$k$ most relevant items in **sub-10-millisecond tail latency** without scanning all $N$ items.

Depending on whether items are represented as **sparse lexical token bags** ($D \sim 10^6$ vocabulary words, $\le 200$ non-zeros per document) or **dense semantic vector embeddings** ($d \in [128, 1536]$ dense floating-point coordinates), naive algorithms hit two distinct walls—and algorithmic retrieval overcomes both:

1. **The High-Frequency Posting List Wall (Solved by BM25 & Block-Max WAND)**: In an inverted index, common query terms (`"the"`, `"system"`, `"algorithm"`) appear in millions of documents. Exhaustively summing term scores across entire posting lists wastes $95\%+$ of CPU cycles on documents that can never beat the current $k$-th best score $\theta$. **Okapi BM25** bounds every term's score contribution via a concave saturation ceiling $(k_1 + 1)\operatorname{IDF}(t)$, and **WAND / Block-Max WAND (BMW)** maintain per-list and per-block upper bounds $U_{t,b}$ to leap over entire compressed blocks of non-competitive documents while guaranteeing **100% exact top-$k$ equivalence** with exhaustive search.
2. **The Curse of Dimensionality Wall (Solved by LSH & Product Quantization)**: In dense Euclidean or cosine space ($\mathbb{R}^d$, $d \ge 100$), classical $k$-d trees and R-trees degrade to $\Theta(n d)$ linear scans—a barrier proven conditional on the **Orthogonal Vectors Hypothesis (OVH / SETH)** for exact nearest neighbors! **Locality-Sensitive Hashing (LSH)** trades exactness for provable $(c, r)$-approximation, designing random projections where near points collide with probability $p_1$ and far points with $p_2 < p_1$, achieving sublinear $\tilde{O}(d n^\rho)$ query time with $\rho = \frac{\ln(1/p_1)}{\ln(1/p_2)}$ (pushed to $\rho = \frac{1}{2c^2 - 1}$ via data-dependent spherical hashing). Meanwhile, **Product Quantization (PQ)** decomposes $\mathbb{R}^d$ into $m$ orthogonal $d/m$-dimensional subspaces, compressing vectors $32\times$–$64\times$ into $m$-byte codes and evaluating distances in $O(m)$ table additions (**Asymmetric Distance Computation**).
3. **The Billion-Scale Graph Navigation Wall (Solved by HNSW & Vamana / DiskANN)**: To avoid LSH's $O(n^{1+\rho})$ multi-table memory blowup, **navigable proximity graphs** wire dataset vectors directly into a small-world network. **HNSW** layers a probabilistic skip-list hierarchy over relative-neighborhood ($\text{RNG}$) diverse edges for fast in-RAM logarithmic descent, while **Vamana / DiskANN** builds a single-layer graph with two-pass $\alpha$-RNG `RobustPrune` ($\alpha > 1.0$) so beam search routed by in-RAM PQ codes converges in $\sim 10$ hops of co-located 4 KB SSD page reads.

### Curriculum Map of Branch 21 Sub-Branches

| Sub-Branch | Core Mathematical Object | Flagship Guarantee | Companion Code Target |
| :--- | :--- | :--- | :--- |
| [01 Lexical Retrieval, BM25 & WAND Pruning](./01-lexical-retrieval-bm25-and-wand-pruning/README.md) | Inverted posting blocks $\mathcal{B}_{t,b}$, concave 2-Poisson BM25 score $s(t,d)$, pivot threshold $\theta$ | Exact top-$k$ retrieval skipping blocks where $\sum_{i \le p} q_i U_{t_i, b_i} < \theta$ | `InvertedBM25Index`, `Posting`, `PostingBlock`, `SearchStats` |
| [02 Locality-Sensitive Hashing & ANN Bounds](./02-locality-sensitive-hashing-and-ann-bounds/README.md) | $(r, cr, p_1, p_2)$-LSH family, AND/OR exponent $\rho$, PQ codebook $C^{(1)} \times \dots \times C^{(m)}$ | $\tilde{O}(d n^\rho)$ query time ($\rho = 1/(2c^2-1)$ data-dependent); $O(m)$ PQ-ADC distance lookups | `EuclideanLSH`, `SimHashLSH`, `ProductQuantizer`, `e2lsh_collision_prob` |
| [03 Proximity Graphs: HNSW & DiskANN](./03-proximity-graphs-hnsw-and-diskann/README.md) | Multi-layer skip graph (HNSW), $\alpha$-RNG lune pruning (`RobustPrune`), SSD page co-location | Slow-build DiskANN achieves $O(\operatorname{polylog} \Delta)$ query time under bounded doubling dimension (Indyk–Xu 2023) | `HNSWIndex`, `VamanaIndex`, `DiskANNIndex` |

---

## Stage B — Historical Genesis & Intellectual Lineage

- **1972–1994 (TF-IDF to Probabilistic 2-Poisson & Okapi BM25)**: Karen Spärck Jones (1972) introduced Inverse Document Frequency (IDF). Stephen Robertson, Steve Walker, and colleagues (TREC-3, 1994; consolidated by Robertson & Zaragoza, *Found. Trends Inf. Retr.* 2009) derived **Okapi BM25** from the probabilistic Binary Independence Model and 2-Poisson elite-topic mixture, solving raw TF linearity and document-length bias.
- **1998–2004 (Locality-Sensitive Hashing & $p$-Stable Distributions)**: Piotr Indyk and Rajeev Motwani (*STOC* 1998) introduced LSH to break the curse of dimensionality for $(c, r)$-ANN. Moses Charikar (*STOC* 2002) designed random-hyperplane **SimHash** for cosine similarity, and Mayur Datar, Nicole Immorlica, Piotr Indyk, and Vahab Mirrokni (*SoCG* 2004) constructed **E2LSH** over $\ell_p$ ($p \in (0, 2]$) using $p$-stable Gaussian/Cauchy projections.
- **2003–2011 (Dynamic Pruning: WAND & Block-Max WAND)**: Andrei Broder, David Carmel, Michael Herscovici, Aya Soffer, and Jason Zien (*CIKM* 2003) introduced the two-level **WAND** (Weak AND) pivot cursor operator. Shuai Ding and Torsten Suel (*SIGIR* 2011) invented **Block-Max WAND (BMW)**, replacing global term ceilings $U_t$ with block-granularity upper bounds $U_{t,b}$ to skip entire compressed blocks without decompression.
- **2011 (Product Quantization for Billion-Scale Vectors)**: Hervé Jégou, Matthijs Douze, and Cordelia Schmid (*IEEE TPAMI* 2011) introduced **Product Quantization (PQ)** and **Asymmetric Distance Computation (ADC)**, enabling billion-vector datasets to reside in a few gigabytes of RAM.
- **2014–2015 (Optimal LSH Lower Bounds & Data-Dependent Hashing)**: Ryan O'Donnell, Yi Wu, and Yuan Zhou (*ACM TOCT* 2014) proved $\rho \ge 1/c$ for data-independent $\ell_2$ LSH. Alexandr Andoni and Ilya Razenshteyn (*STOC* 2015) bypassed this barrier using **data-dependent** spherical-cap LSH, achieving the optimal exponent $\rho = \frac{1}{2c^2 - 1} + o(1)$.
- **2018–2023 (HNSW, DiskANN/Vamana, and Worst-Case Proximity-Graph Theory)**: Yury Malkov and Dmitry Yashunin (*IEEE TPAMI* 2020, preprint 2016) introduced **HNSW**. Suhas Jayaram Subramanya et al. (*NeurIPS* 2019) introduced **Vamana / DiskANN** for SSD-resident billion-scale search. Piotr Indyk and Haike Xu (*NeurIPS* 2023) established the first rigorous worst-case theoretical separation between slow-preprocessing DiskANN ($O(\operatorname{polylog} \Delta)$ query time) and fast-build HNSW/NSG/DiskANN ($\Omega(n)$ worst-case query instances).

---

## Stage C — Concrete Motivating Problem & Worked Numerical Traces

### Motivating Problem
A hybrid RAG search engine indexes $N$ technical documents both lexically (token posting lists) and semantically ($d$-dimensional vectors). For a user query, it must:
1. Retrieve the exact top-$k$ lexical BM25 matches while skipping non-competitive posting blocks via Block-Max WAND.
2. Retrieve approximate nearest neighbors in vector space via E2LSH, PQ-ADC, HNSW, and DiskANN.

### Worked Trace 1 — Okapi BM25 & Block-Max WAND Skipping Where WAND Evaluates
Consider a 4-document corpus ($k_1 = 1.2, b = 0.75$) with lengths $|d_0|=4, |d_1|=4, |d_2|=8, |d_3|=4$ ($\operatorname{avgdl} = 5.0$):
1. **BM25 Length Normalization & Scoring**:
   - $K(d) = 1.2(0.25 + 0.75 \cdot |d|/5.0)$ gives $K(d_0) = K(d_1) = K(d_3) = 1.02$ and $K(d_2) = 1.74$.
   - For term $t_1 = \text{"graph"}$ appearing in $d_0$ ($\operatorname{tf}=2$) and $d_2$ ($\operatorname{tf}=2$), $\operatorname{df}(t_1) = 2$:
     $$\operatorname{IDF}(t_1) = \ln\!\left(1 + \frac{4 - 2 + 0.5}{2 + 0.5}\right) = \ln 2 \approx 0.69315.$$
     $$s(t_1, d_0) = \ln 2 \cdot \frac{2(2.2)}{2 + 1.02} \approx 1.00988, \qquad s(t_1, d_2) = \ln 2 \cdot \frac{2(2.2)}{2 + 1.74} \approx 0.81547.$$
2. **Block-Max WAND Bypass Trace**:
   - Suppose current top-$1$ heap threshold is $\theta = 2.0$, and query terms $A, B, C$ have global ceilings $U_A = 1.8, U_B = 1.6, U_C = 1.5$.
   - Cursors point at $c_A.\text{doc} = 10$, $c_B.\text{doc} = 10$, $c_C.\text{doc} = 45$.
   - **Standard WAND**: Accumulates $U_A + U_B = 3.4 \ge 2.0$, selects pivot $d_{\text{piv}} = 10$, and because $c_A.\text{doc} = c_B.\text{doc} = 10$, **decompresses and scores doc 10**.
   - **Block-Max WAND**: Inspects the current block metadata covering doc $10$: block $b_A$ ($\operatorname{maxdoc}=30$) has local ceiling $U_{A, b_A} = 0.7$, and block $b_B$ ($\operatorname{maxdoc}=28$) has local ceiling $U_{B, b_B} = 0.9$. Since $U_{A, b_A} + U_{B, b_B} = 1.6 < 2.0 = \theta$, doc $10$ (and every document up to $\min(28, 30) = 28$) cannot reach $\theta$! BMW skips the entire block range $[10, 28]$ and leaps directly to doc $29$.

### Worked Trace 2 — E2LSH Collision Probability & Product Quantization ADC Lookup
1. **E2LSH Analytical Collision Probability ($w = 4.0$)**:
   - For near pair $\|u - v\|_2 = c_1 = 0.5$, ratio $r_1 = w/c_1 = 8.0$:
     $$p(0.5) = 1 - 2\Phi(-8) - \frac{2}{8\sqrt{2\pi}}(1 - e^{-32}) \approx 1 - 0 - 0.09974 = 0.90026.$$
   - For far pair $\|u - v\|_2 = c_2 = 8.0$, ratio $r_2 = w/c_2 = 0.5$:
     $$p(8.0) = 1 - 2\Phi(-0.5) - \frac{2}{0.5\sqrt{2\pi}}(1 - e^{-0.125}) \approx 1 - 0.61708 - 1.59577(0.11750) \approx 0.19543.$$
   - Resulting finite-width amplification exponent: $\rho = \frac{\ln(1/0.90026)}{\ln(1/0.19543)} \approx \frac{0.10507}{1.63255} \approx 0.0644$.
2. **PQ Asymmetric Distance Computation ($d = 4, m = 2, K = 2$)**:
   - Subspace 0 centroids: $C^{(0)}_0 = (0, 0), C^{(0)}_1 = (4, 0)$. Subspace 1 centroids: $C^{(1)}_0 = (0, 1), C^{(1)}_1 = (0, 5)$.
   - Vector $x = (3.8, 0.2, 0.1, 4.9)$ quantizes to code $c(x) = (1, 1)$ (reconstruction $\hat{x} = (4, 0, 0, 5)$).
   - Unquantized query $y = (3, 1, 0, 4)$ precomputes the $2 \times 2$ lookup table:
     $$T[0] = \big[\|(3,1)-(0,0)\|_2^2,\, \|(3,1)-(4,0)\|_2^2\big] = [10, 2], \quad T[1] = \big[\|(0,4)-(0,1)\|_2^2,\, \|(0,4)-(0,5)\|_2^2\big] = [9, 1].$$
   - ADC distance for $c(x) = (1, 1)$ requires just $m = 2$ table lookups: $T[0][1] + T[1][1] = 2 + 1 = 3 = \|y - \hat{x}\|_2^2$.

### Worked Trace 3 — Vamana / DiskANN Two-Pass $\alpha$-RNG `RobustPrune`
Let pivot node $p = (0, 0) \in \mathbb{R}^2$ have degree bound $R = 3$ and candidate neighbors $a = (1, 0)$ ($d=1$), $b = (2, 0)$ ($d=2$), $c = (3, 0)$ ($d=3$), and $d = (0, 2.5)$ ($d=2.5$):
- **Pass 1 ($\alpha = 1.0$)**: After selecting closest neighbor $p^* = a = (1, 0)$, candidate $b = (2, 0)$ has $1.0 \cdot \|a - b\|_2 = 1.0 \le \|p - b\|_2 = 2.0$ (**pruned!**) and $c = (3, 0)$ has $1.0 \cdot \|a - c\|_2 = 2.0 \le 3.0$ (**pruned!**), while orthogonal candidate $d = (0, 2.5)$ has $\|a - d\|_2 = \sqrt{7.25} \approx 2.693 > 2.5$ (**kept!**). Result: $\{a, d\}$ (diverse directions, but short reach along the $x$-axis).
- **Pass 2 ($\alpha = 2.1$)**: After selecting $p^* = a = (1, 0)$, candidate $b = (2, 0)$ satisfies $2.1 \cdot \|a - b\|_2 = 2.1 > \|p - b\|_2 = 2.0$ (**survives!**). When $b$ is selected next, $c = (3, 0)$ satisfies $2.1 \cdot \|b - c\|_2 = 2.1 \le \|p - c\|_2 = 3.0$ (**pruned by $b$!**). Result: $\{a, b, d\}$—retaining both local step $a$, long-range shortcut $b$, and orthogonal bridge $d$!

---

## Stage D — Algorithmic Walkthrough: Hybrid Lexical + Dense Vector Search Architecture

```
                       Incoming User Query Q (Tokens + Embedding q ∈ R^d)
                                              │
                 ┌────────────────────────────┴────────────────────────────┐
                 ▼                                                         ▼
  [Path 1: Sparse Lexical Engine (21.1)]                    [Path 2: Dense Vector ANN Engine (21.2 & 21.3)]
    1. Tokenize Q -> query weights q_tf(t)                    Option A — Multi-Table LSH:
    2. Initialize cursors over Block-Max posting lists          • Hash q into L tables of k projections
    3. Sort active cursors by cur_doc                           • Union bucket collisions & rerank top-k
    4. Find lowest pivot p with Σ_{i≤p} q_i U_{t_i} ≥ θ       Option B — HNSW In-RAM Proximity Graph:
    5. Evaluate Block-Max bound Σ_{i≤p} q_i U_{t_i,b_i}:        • 1-NN greedy descent from max_level to 1
       • If < θ: skip entire block to min(maxdoc+1)!            • Beam search (width ef_search) at layer 0
       • If ≥ θ & aligned: score BM25(Q, d_piv), update θ     Option C — DiskANN (RAM PQ + SSD Vamana):
                                                                • Precompute m × K PQ-ADC lookup table T
                                                                • Route beam search in RAM via ADC lookups
                                                                • Fetch top visited 4KB SSD pages & exact rerank
```

---

## Stage E — Mathematical Foundations & Formal Definitions

| Symbol | Domain & Definition |
| :--- | :--- |
| $\mathcal{D}, N, \lvert d \rvert, \operatorname{avgdl}$ | Corpus of $N$ documents, token length $\lvert d \rvert$ of document $d$, and average document length $\frac{1}{N}\sum_{d \in \mathcal{D}} \lvert d \rvert$. |
| $\operatorname{tf}(t, d),\, \operatorname{df}(t)$ | Term frequency of token $t$ in document $d$; number of documents containing $t$. |
| $U_t,\, U_{t,b}$ | Global max score $\max_{d \in \mathcal{L}(t)} s(t, d)$ and block-local max score $\max_{d \in \mathcal{B}_{t,b}} s(t, d)$. |
| $(r, cr, p_1, p_2)\text{-LSH}$ | Hash family $\mathcal{H}$ where $\lVert x-y \rVert \le r \implies \mathbb{P}[h(x)=h(y)] \ge p_1$ and $\lVert x-y \rVert \ge cr \implies \mathbb{P}[h(x)=h(y)] \le p_2$. |
| $\rho = \frac{\ln(1/p_1)}{\ln(1/p_2)}$ | LSH query/space exponent governing $\tilde{O}(d n^\rho)$ query time and $\tilde{O}(n^{1+\rho})$ table space. |
| $q_{\text{pq}}(x) \in C^{(0)} \times \dots \times C^{(m-1)}$ | Cartesian product quantizer mapping $x \in \mathbb{R}^d$ to $m$ subvector centroids of dimension $d_{\text{sub}} = d/m$. |
| $\ell(p) = \lfloor -\ln(U)\cdot m_L \rfloor$ | HNSW geometric level assignment with $U \sim \operatorname{Uniform}(0, 1]$ and $m_L = 1/\ln M$. |
| $\alpha \ge 1.0$ | Vamana / DiskANN $\alpha$-RNG pruning slack: $p'$ is pruned by $p^*$ iff $\alpha \lVert p^* - p' \rVert_2 \le \lVert p - p' \rVert_2$. |

---

## Stage F — Algorithm Construction & Correctness Invariants

### 1. Block-Max WAND (Ding & Suel 2011)
- **Precondition**: Each term $t \in Q$ has non-negative posting scores $s(t, d) \ge 0$ partitioned into ascending `doc_id` blocks $\mathcal{B}_{t,0}, \mathcal{B}_{t,1}, \dots$ with exact block maxima $U_{t,b} = \max_{d \in \mathcal{B}_{t,b}} s(t, d)$ and global maximum $U_t = \max_b U_{t,b}$.
- **Loop Invariant**: At the beginning of every while-loop step, active cursors are sorted by current document ID ($c_0.\text{doc} \le c_1.\text{doc} \le \dots$), and the min-heap `top_heap` holds the exact top-$k$ documents among all documents strictly smaller than $c_0.\text{doc}$ that could ever achieve score $> \theta$. Whenever pivot $d_{\text{piv}} = c_p.\text{doc}$ fails the block-max test $\sum_{i \le \text{last\_piv}} q_i U_{t_i, b(i, d_{\text{piv}})} < \theta$, no document $d \in [d_{\text{piv}}, \text{next\_target} - 1]$ can achieve score $\ge \theta$, and advancing the highest-$U_t$ cursor in $0 \dots \text{last\_piv}$ to $\text{next\_target} \ge d_{\text{piv}} + 1$ strictly advances the state while preserving all true top-$k$ results.

### 2. Product Quantization with Asymmetric Distance Computation (Jégou et al. 2011)
- **Construction**: Partition $\mathbb{R}^d = \mathbb{R}^{d_{\text{sub}}} \oplus \dots \oplus \mathbb{R}^{d_{\text{sub}}}$ ($m$ orthogonal blocks). Run Lloyd's $k$-means independently on each block to learn $K$ centroids $C^{(s)}_0, \dots, C^{(s)}_{K-1} \in \mathbb{R}^{d_{\text{sub}}}$. Encode each database vector $x$ as $c(x) = (c_0, \dots, c_{m-1}) \in \{0, \dots, K-1\}^m$ where $c_s = \arg\min_{j} \|x^{(s)} - C^{(s)}_j\|_2^2$. At query time, precompute $T[s][j] = \|q^{(s)} - C^{(s)}_j\|_2^2$ in $O(dK)$ time, then evaluate $\|q - \hat{x}\|_2^2 = \sum_{s=0}^{m-1} T[s][c_s]$ in $O(m)$ additions per vector.

### 3. Two-Pass Vamana / DiskANN Graph Construction (Subramanya et al. 2019)
- **Construction**: Initialize an $R$-out-regular random directed graph on $P$ and compute dataset medoid $s^*$. Run two passes over all $i \in \{0, \dots, n-1\}$ with $\alpha_1 = 1.0$ (Pass 1) and $\alpha_2 = \alpha > 1.0$ (Pass 2): execute `greedy_search(x_i, L_build, start=s^*)` to collect visited nodes $\mathcal{V}_i$, set $N_{\text{out}}(i) \leftarrow \text{RobustPrune}(i, N_{\text{out}}(i) \cup \mathcal{V}_i, \alpha_{\text{pass}}, R)$, and insert backward edges $j \to i$ for each $j \in N_{\text{out}}(i)$ (invoking `RobustPrune(j, ...)` whenever $|N_{\text{out}}(j)| > R$).

---

## Stage G — Theorems, Explicit Assumptions & Step-by-Step Proofs

### Theorem 1 (BM25 Strict Concavity, Monotonicity & Upper-Bound Saturation)
**Statement**: *For any term $t$ with $\operatorname{IDF}(t) > 0$, document length $|d| > 0$, parameters $k_1 > 0, b \in [0, 1]$, and length normalizer $K(d) = k_1(1 - b + b |d|/\operatorname{avgdl}) > 0$, the Okapi BM25 term score $s(t, d) = \operatorname{IDF}(t) \frac{\operatorname{tf}(k_1 + 1)}{\operatorname{tf} + K(d)}$ is strictly increasing, strictly concave for $\operatorname{tf} \ge 0$, and uniformly bounded above by $(k_1 + 1)\operatorname{IDF}(t)$.*

**Step-by-Step Proof**:
1. Let $x = \operatorname{tf}(t, d) \ge 0$ and write $s(x) = \operatorname{IDF}(t)(k_1 + 1) \frac{x}{x + K(d)} = \operatorname{IDF}(t)(k_1 + 1)\left(1 - \frac{K(d)}{x + K(d)}\right)$.
2. Differentiating with respect to $x$ yields:
   $$s'(x) = \operatorname{IDF}(t)(k_1 + 1)\frac{K(d)}{(x + K(d))^2} > 0, \qquad s''(x) = -\operatorname{IDF}(t)(k_1 + 1)\frac{2 K(d)}{(x + K(d))^3} < 0.$$
3. Since $s'(x) > 0$ and $s''(x) < 0$ for all $x \ge 0$, $s(x)$ is strictly increasing and strictly concave. Because $\frac{K(d)}{x + K(d)} > 0$, we have $s(x) < (k_1 + 1)\operatorname{IDF}(t)$ for all finite $x$, with $\lim_{x \to \infty} s(x) = (k_1 + 1)\operatorname{IDF}(t)$. $\blacksquare$

### Theorem 2 (Exactness & Termination of WAND and Block-Max WAND, Broder et al. 2003 / Ding & Suel 2011)
**Statement**: *Suppose every query term $t \in Q$ has non-negative query weight $q_t > 0$ and non-negative document scores $s(t, d) \ge 0$. Then WAND and Block-Max WAND terminate in finite steps and return the exact same top-$k$ ranking as exhaustive evaluation.*

**Step-by-Step Proof**:
1. *No False Negatives on Pivot Skips*: At any step, active cursors are sorted by document ID: $c_0.\text{doc} \le c_1.\text{doc} \le \dots \le c_{m-1}.\text{doc}$. Let $p$ be the first index where $\sum_{i=0}^p q_i U_{t_i} \ge \theta$, and let $d_{\text{piv}} = c_p.\text{doc}$. For any document $d < d_{\text{piv}}$ not yet evaluated, $d$ can appear only in lists $i$ with $c_i.\text{doc} \le d < d_{\text{piv}}$, which is a subset of $\{0, \dots, p-1\}$. Therefore:
   $$\operatorname{BM25}(Q, d) = \sum_{i : d \in \mathcal{L}(t_i)} q_i s(t_i, d) \le \sum_{i=0}^{p-1} q_i U_{t_i} < \theta,$$
   proving that no skipped document $d < d_{\text{piv}}$ can enter the top-$k$.
2. *No False Negatives on Block-Max Skips*: Let $\text{last\_piv} \ge p$ be the last cursor with $c_i.\text{doc} = d_{\text{piv}}$, and for each $i \in \{0, \dots, \text{last\_piv}\}$, let $(U_{t_i, b_i}, \text{end}_i)$ be the block maximum and end document ID of the block covering $d_{\text{piv}}$ (or $(0, \text{next\_start}_i - 1)$ if $d_{\text{piv}}$ falls in a gap before the next block). For every document $d$ in the interval $[d_{\text{piv}}, \min(\min_{i \le \text{last\_piv}} \text{end}_i,\; c_{\text{last\_piv}+1}.\text{doc} - 1)]$, only lists $i \le \text{last\_piv}$ can contain $d$, and inside that interval each list $i$'s score is bounded by $U_{t_i, b_i}$. Thus if $\sum_{i=0}^{\text{last\_piv}} q_i U_{t_i, b_i} < \theta$, every document $d$ in that interval has $\operatorname{BM25}(Q, d) < \theta$ and is safely bypassed!
3. *Strict Termination*: In every branch of the loop, either (a) the loop terminates (`pivot_idx == -1`), (b) `active[0].doc == pivot_doc` is scored and every cursor at `pivot_doc` advances by $1$ posting, (c) a cursor with `cur_doc < pivot_doc` is advanced to $\ge d_{\text{piv}}$, or (d) in a BMW skip, a cursor with `cur_doc <= pivot_doc` is advanced to $\text{next\_target} \ge d_{\text{piv}} + 1$. Thus the tuple of cursor indices advances strictly in every iteration and terminates in at most $\sum_{t \in Q} |\mathcal{L}(t)|$ steps. $\blacksquare$

### Theorem 3 (E2LSH Exact Collision Formula & Indyk–Motwani $\tilde{O}(d n^\rho)$ Amplification)
**Statement**: *For $h_{a,b}(x) = \lfloor (\langle a, x \rangle + b)/w \rfloor$ with $a \sim \mathcal{N}(0, I_d)$ and $b \sim \operatorname{Uniform}[0, w)$, the collision probability of $u, v \in \mathbb{R}^d$ at Euclidean distance $c = \|u - v\|_2 > 0$ is:*
$$p(c) = 1 - 2\Phi\!\left(-\frac{w}{c}\right) - \frac{2}{\sqrt{2\pi}(w/c)}\left(1 - e^{-w^2/(2c^2)}\right).$$
*Moreover, concatenating $k = \lceil \log_{1/p_2} n \rceil$ independent hashes across $L = \lceil \frac{1}{p_1} n^\rho \rceil$ tables with $\rho = \frac{\ln(1/p_1)}{\ln(1/p_2)}$ solves $(c, r)$-ANN with constant recall $\ge 1 - 1/e$ in $O(d n^\rho \log n)$ expected query time.*

**Step-by-Step Proof**:
1. *2-Stability of Gaussian Projections*: By rotational invariance of the standard multivariate normal distribution $a \sim \mathcal{N}(0, I_d)$, the inner product difference $\langle a, u - v \rangle$ is distributed as $\|u - v\|_2 Z = c Z$ where $Z \sim \mathcal{N}(0, 1)$ has density $f_Z(z) = \frac{1}{\sqrt{2\pi}}e^{-z^2/2}$.
2. *Uniform Offset Averaging*: Given absolute projected distance $t = |\langle a, u - v \rangle| = c|Z|$, the random shift $b \sim \operatorname{Uniform}[0, w)$ places $\langle a, u \rangle + b$ and $\langle a, v \rangle + b$ in the same width-$w$ floor bucket iff $t < w$ and $b$ avoids the single bucket boundary in $[0, w)$, which occurs with conditional probability $1 - t/w$.
3. *Exact Integration*: Integrating over $t \in [0, w]$ with density $\frac{2}{c} f_Z(t/c)$ (and substituting $z = t/c \in [0, w/c]$) gives:
   $$p(c) = \int_0^{w/c} \frac{2}{\sqrt{2\pi}} e^{-z^2/2} \left(1 - \frac{c}{w}z\right) dz = \big(2\Phi(w/c) - 1\big) - \frac{2}{\sqrt{2\pi}(w/c)}\left[-e^{-z^2/2}\right]_0^{w/c} = 1 - 2\Phi(-w/c) - \frac{2}{\sqrt{2\pi}(w/c)}\left(1 - e^{-w^2/(2c^2)}\right).$$
4. *AND/OR Amplification*: Setting $k = \lceil \log_{1/p_2} n \rceil$ bounds the collision probability of any far point ($\|q - v\|_2 \ge cr$) in a single table by $p_2^k \le 1/n$, so each table has $\le 1$ far collision in expectation ($L$ far collisions total across $L$ tables). Meanwhile a near point ($\|q - p^*\|_2 \le r$) collides in a single table with probability $p_1^k \ge p_1 n^{-\ln(1/p_1)/\ln(1/p_2)} = p_1 n^{-\rho}$, so across $L = \lceil \frac{1}{p_1}n^\rho \rceil$ independent tables, $\mathbb{P}[\text{all } L \text{ tables miss } p^*] = (1 - p_1^k)^L \le (1 - p_1 n^{-\rho})^L \le e^{-1}$. $\blacksquare$

### Theorem 4 (Charikar SimHash Hyperplane Collision Identity, 2002)
**Statement**: *For any two non-zero vectors $u, v \in \mathbb{R}^d$ with angle $\theta = \arccos\!\left(\frac{\langle u, v \rangle}{\|u\|_2 \|v\|_2}\right) \in [0, \pi]$ and random Gaussian vector $r \sim \mathcal{N}(0, I_d)$:*
$$\mathbb{P}_{r}\big[\operatorname{sgn}(\langle r, u \rangle) = \operatorname{sgn}(\langle r, v \rangle)\big] = 1 - \frac{\theta}{\pi}.$$

**Step-by-Step Proof**:
Project $r$ onto the 2-dimensional plane $\operatorname{span}(u, v)$. By spherical symmetry of $\mathcal{N}(0, I_d)$, the direction of the 2D projection of $r$ is uniformly distributed on the unit circle $[0, 2\pi)$. The hyperplanes $u^\perp$ and $v^\perp$ divide this circle into four sectors of angles $\theta, \pi - \theta, \theta, \pi - \theta$. The signs $\operatorname{sgn}(\langle r, u \rangle)$ and $\operatorname{sgn}(\langle r, v \rangle)$ disagree if and only if the projected normal falls into one of the two sectors of angle $\theta$ separating $u$ and $v$, which has probability $\frac{2\theta}{2\pi} = \frac{\theta}{\pi}$. Thus they agree with probability $1 - \frac{\theta}{\pi}$. $\blacksquare$

### Theorem 5 (Orthogonal Vectors Hypothesis (OVH / SETH) Hardness of Exact High-Dimensional NN)
**Statement**: *Under the Orthogonal Vectors Hypothesis (implied by SETH), for every $\varepsilon > 0$, there is no data structure for exact nearest-neighbor search in $\mathbb{R}^d$ ($d = \omega(\log n)$) with $\operatorname{poly}(d) \cdot n^{2-\varepsilon}$ preprocessing time and $\operatorname{poly}(d) \cdot n^{1-\varepsilon}$ query time.*

**Step-by-Step Proof**:
1. Given an Orthogonal Vectors instance with two sets $A, B \subset \{0, 1\}^d$ of size $|A| = |B| = n$, we must decide if there exist $a \in A, b \in B$ with $\langle a, b \rangle = 0$.
2. For each $a \in A$ with Hamming weight $w_a = \|a\|_2^2 \in \{0, \dots, d\}$, partition $A = \bigsqcup_{w=0}^d A_w$. For any fixed weight $w$ and any query $b \in B$ of weight $w_b = \|b\|_2^2$:
   $$\|a - b\|_2^2 = \|a\|_2^2 + \|b\|_2^2 - 2\langle a, b \rangle = w + w_b - 2\langle a, b \rangle.$$
   Specifically, to minimize $\|a - b\|_2^2$ precisely when $\langle a, b \rangle = 0$, flip each query $b \mapsto \bar{b} = \mathbf{1} - b \in \{0, 1\}^d$: for every $a \in A_w$,
   $$\langle a, \bar{b} \rangle = \sum_{j=1}^d a_j (1 - b_j) = w - \langle a, b \rangle \implies \|a - \bar{b}\|_2^2 = w + \|\bar{b}\|_2^2 - 2(w - \langle a, b \rangle) = \|\bar{b}\|_2^2 - w + 2\langle a, b \rangle.$$
3. Since $\langle a, b \rangle \ge 0$ for binary vectors, the minimum Euclidean distance from $\bar{b}$ to $A_w$ equals $\sqrt{\|\bar{b}\|_2^2 - w}$ **if and only if** there exists $a \in A_w$ with $\langle a, b \rangle = 0$!
4. Building $d + 1$ exact nearest-neighbor structures on $A_0, \dots, A_d$ and querying each $\bar{b}$ ($b \in B$) across the $d+1$ structures solves Orthogonal Vectors in $(d+1)(T_{\text{prep}}(n) + n T_{\text{query}}(n))$ time. If $T_{\text{prep}}(n) + n T_{\text{query}}(n) = O(\operatorname{poly}(d) n^{2-\varepsilon})$, this solves OV in $O(n^{2-\varepsilon'})$ time for $d = \omega(\log n)$, refuting OVH and SETH. $\blacksquare$

### Theorem 6 (Slow-Preprocessing DiskANN Query Bound vs. Fast-Build Worst-Case $\Omega(n)$, Indyk & Xu 2023)
**Statement**: *Let $P \subset \mathbb{R}^d$ be an $n$-point dataset with aspect ratio $\Delta = \frac{\max_{u \neq v} \|u - v\|_2}{\min_{u \neq v} \|u - v\|_2}$ and doubling constant $C_{\text{db}}$. In the slow-preprocessing Vamana graph (where `RobustPrune` with $\alpha > 1$ runs over the full candidate set $P \setminus \{p\}$ for every vertex $p \in P$), greedy 1-NN search from any start node $s_0 \in P$ to any query $q \in \mathbb{R}^d$ reaches an $\left(\frac{\alpha+1}{\alpha-1}\right)$-approximate nearest neighbor in $O(\log_\alpha \Delta)$ hops.*

**Step-by-Step Proof**:
1. Let $p^* = \arg\min_{p \in P} \|q - p\|_2$ be the true nearest neighbor of query $q$, with distance $r^* = \|q - p^*\|_2$.
2. Suppose greedy search is currently at vertex $u \neq p^*$ with $\|u - q\|_2 > \frac{\alpha + 1}{\alpha - 1} r^*$. By the triangle inequality:
   $$\|u - p^*\|_2 \le \|u - q\|_2 + \|q - p^*\|_2 = \|u - q\|_2 + r^*, \qquad \|u - p^*\|_2 \ge \|u - q\|_2 - r^*.$$
3. Because slow-preprocessing `RobustPrune` considered $p^*$ as a candidate neighbor of $u$, either $u$ has a direct edge to $p^*$ (setting $v = p^*$), or $p^*$ was pruned by some selected out-neighbor $v \in N_{\text{out}}(u)$ satisfying the $\alpha$-RNG condition:
   $$\alpha \|v - p^*\|_2 \le \|u - p^*\|_2 \implies \|v - p^*\|_2 \le \frac{1}{\alpha}\|u - p^*\|_2.$$
4. Applying the triangle inequality to $\|v - q\|_2$:
   $$\|v - q\|_2 \le \|v - p^*\|_2 + \|p^* - q\|_2 \le \frac{1}{\alpha}(\|u - q\|_2 + r^*) + r^* = \frac{1}{\alpha}\|u - q\|_2 + \left(1 + \frac{1}{\alpha}\right)r^*.$$
5. Since $\|u - q\|_2 > \frac{\alpha + 1}{\alpha - 1}r^*$ (say $\|u - q\|_2 \ge \frac{\alpha + 1}{\alpha - 1}(1 + \eta)r^*$), the distance $\|v - q\|_2$ shrinks by a constant multiplicative factor $< 1$ at every greedy hop! Since initial distance is at most $\Delta \cdot d_{\min}$ and stops once distance falls below $d_{\min}/2$ or $\frac{\alpha+1}{\alpha-1}r^*$, greedy search terminates in $O(\log_\alpha \Delta)$ hops. $\blacksquare$

---

## Stage H — Complexity Derivations (Asymptotic & Non-Asymptotic)

| Indexing / Search Method | Preprocessing Time | Space Complexity | Query Time | Guarantee Type |
| :--- | :--- | :--- | :--- | :--- |
| **Exhaustive BM25 (DAAT/TAAT)** | $O(\sum_{d} \lvert d \rvert)$ | $O(\sum_{t} \operatorname{df}(t))$ | $\Theta(\sum_{t \in Q} \operatorname{df}(t))$ | Exact top-$k$ lexical |
| **Block-Max WAND (Ding–Suel 2011)** | $O(\sum_d \lvert d \rvert)$ | $O(\sum_t \operatorname{df}(t)(1 + 1/B))$ | $O(\sum_{t \in Q} (\text{eval}_t + \frac{\operatorname{df}(t)}{B}\log \lvert Q \rvert))$ | **Exact** top-$k$ lexical ($3\times$–$10\times$ fewer postings) |
| **E2LSH / SimHash (Indyk–Motwani)** | $O(d n L k_{\text{hash}})$ | $O(n L + n d)$ ($L = \Theta(n^\rho)$) | $O(d k_{\text{hash}} L + d \cdot \text{cands}) = \tilde{O}(d n^\rho)$ | Randomized $(c, r)$-ANN ($\rho \le 1/c$) |
| **Data-Dependent LSH (Andoni–Razenshteyn)** | $\tilde{O}(d n^{1 + 1/(2c^2-1)})$ | $\tilde{O}(n^{1 + 1/(2c^2-1)} + nd)$ | $\tilde{O}(d n^{1/(2c^2 - 1)})$ | Optimal cell-probe $(c, r)$-ANN in $\ell_2$ |
| **Product Quantization (PQ-ADC Scan)** | $O(n d K \cdot I_{\text{kmeans}})$ | $n m \lceil \log_2 K \rceil$ bits $+ O(dK)$ | $O(d K + n m)$ | Compact $m$ B/vec heuristic distortion |
| **HNSW (Malkov–Yashunin 2020)** | $O(n \log n \cdot d M \operatorname{ef}_c)$ | $O(n d + n M)$ in RAM | Empirical $O(d M \operatorname{ef}_s \log n)$; worst-case $\Omega(dn)$ | High empirical recall; no worst-case bound |
| **DiskANN / Vamana (Subramanya et al.)** | $O(n d R L_{\text{build}})$ (fast) | $O(n m)$ RAM $+ O(n(d + R))$ SSD | $O(d K + L_{\text{search}} R m)$ RAM $+ O(L_{\text{search}})$ SSD I/Os | Slow-build $O(\operatorname{polylog} \Delta)$; SSD-scalable |

### Concrete Non-Asymptotic Sizing Comparison ($N = 10^9$ Vectors, $d = 128$ Float32)
- **Raw Uncompressed Vectors**: $10^9 \times 128 \times 4\text{ B} = 512\text{ GB}$ of DRAM.
- **In-RAM HNSW ($M = 32$, 64-bit IDs)**: $512\text{ GB}$ (vectors) $+ 10^9 \times 64 \times 8\text{ B} \approx 1{,}024\text{ GB}$ ($\sim 1\text{ TB}$ DRAM required!).
- **DiskANN ($m = 32$ PQ subspaces, $K = 256$ centroids, $R = 64$ neighbors on NVMe SSD)**:
  - **DRAM Footprint**: $10^9 \times 32\text{ B} = 32\text{ GB}$ (PQ codes) $+ \text{routing metadata} \approx \mathbf{36\text{ GB DRAM}}$ (fits on a single commodity server!).
  - **NVMe SSD Footprint**: Each vector's $512\text{ B}$ float32 coordinates + $64 \times 4\text{ B} = 256\text{ B}$ adjacency list $= 768\text{ B}$, co-located inside a single 4 KB SSD sector ($\sim 768\text{ GB}$ SSD, served in $\sim 50$ parallel NVMe page reads at $< 2\text{ ms}$ query latency).

---

## Stage I — Counterexamples, Tightness & Structural Failure Cases

1. **Negative Classic BM25 IDF Breaks WAND Pruning**: The classic unsmoothed formula $\ln\frac{N - \operatorname{df}(t) + 0.5}{\operatorname{df}(t) + 0.5}$ evaluates to a *negative* number whenever $\operatorname{df}(t) > N / 2$, violating WAND's non-negativity invariant $s(t, d) \ge 0$ and causing WAND to skip true top-$k$ documents. Always use the non-negative Robertson–Zaragoza formula $\ln(1 + \frac{N - \operatorname{df}(t) + 0.5}{\operatorname{df}(t) + 0.5}) > 0$.
2. **WAND Global Outlier Vulnerability**: If term $t$ has score $\le 0.1$ in $999{,}999$ documents and score $5.0$ in $1$ tiny single-word document, WAND's global upper bound $U_t = 5.0$ triggers false pivots across the entire posting list. Block-Max WAND isolates the $5.0$ spike inside its single $B$-posting block and uses $U_{t,b} \le 0.1$ everywhere else.
3. **PQ Subspace Variance Skew Counterexample**: If vector coordinates $0 \dots d_{\text{sub}}-1$ have variance $100$ while coordinates $d_{\text{sub}} \dots d-1$ have variance $10^{-6}$, standard axis-aligned PQ spends $(m-1)/m$ of its bit budget quantizing zero-variance noise while suffering large distortion in subspace $0$. Pre-multiplying by a random orthogonal matrix (Optimized Product Quantization, OPQ) equalizes variance across all $m$ subspaces.
4. **Naive $k$-NN Proximity Graph Disconnection**: Connecting each point only to its $M$ closest Euclidean neighbors without angular $\alpha$-RNG pruning disconnects dense clusters of size $> M$ from the rest of the dataset, causing beam search to get permanently trapped in the entry cluster.
5. **Indyk–Xu (2023) $\Omega(n)$ Worst-Case Counterexample for Fast HNSW/Vamana**: When `L_build` $\ll n$, adversarial hierarchical cluster arrangements hide long-range bridge candidates during construction, forcing any greedy/beam query to explore $\Omega(n)$ vertices before escaping a deceptive basin.

---

## Stage J — Companion Pure Python Implementation Walkthrough

The companion module [`ir_and_vector_search.py`](./ir_and_vector_search.py) implements all three sub-branches in pure Python 3 standard library (`heapq`, `math`, `random`, `dataclasses`):

- **Pillar 1 — Lexical Retrieval (`03.21.1`)**:
  - `Posting(doc_id, tf, bm25_score)`, `PostingBlock(postings, max_doc_id, max_score)`, `SearchStats`: Core inverted-index structures.
  - `InvertedBM25Index(k1, b, block_size)`: Implements `.build(documents)`, `.search_exhaustive(query, k)`, `.search_wand(query, k)`, and `.search_bmw(query, k)`, with deterministic tie-breaking and diagnostic work counters (`postings_scored`, `blocks_skipped`, `pivots_tested`).
- **Pillar 2 — LSH & Product Quantization (`03.21.2`)**:
  - `e2lsh_collision_prob(distance, width)`: Exact analytical Datar et al. (2004) Gaussian $p$-stable collision integral using `math.erfc`.
  - `EuclideanLSH(dim, num_tables, num_hashes, bucket_width, seed)`: Multi-table AND/OR E2LSH index.
  - `SimHashLSH(dim, num_tables, num_bits, seed)`: Charikar (2002) random-hyperplane angular LSH index.
  - `ProductQuantizer(dim, num_subspaces, num_centroids, max_iters, seed)`: Farthest-first seeded Lloyd $k$-means codebook trainer with `.encode()`, `.decode()`, `.compute_distance_table()`, `.adc_squared_distance()`, and `.search_adc()`.
- **Pillar 3 — Proximity Graphs (`03.21.3`)**:
  - `HNSWIndex(dim, M, ef_construction, m_L, seed)`: Malkov & Yashunin (2020) multi-layer index with exponential level sampling, `_search_layer` (Algorithm 2), and `_select_neighbors_heuristic` RNG pruning (Algorithm 4).
  - `VamanaIndex(dim, R, L_build, alpha, seed)`: Subramanya et al. (2019) medoid-rooted graph with two-pass $\alpha$-RNG `robust_prune` ($\alpha = 1.0$ then $\alpha > 1.0$) and `greedy_search`.
  - `DiskANNIndex(...)`: Hybrid Vamana + PQ-ADC beam router with full-precision candidate reranking.

Run the verification suite directly:
```bash
python3 -B 03-beyond-tda/branches/21-information-retrieval-and-vector-search/ir_and_vector_search.py
```

---

## Stage K — Industrial & Scientific Grounding

### Documented Engineering Systems
- **Apache Lucene / Elasticsearch / OpenSearch / Tantivy**: Use Okapi BM25 as the default lexical scoring function and **Block-Max WAND** (`BlockMaxConjunctionScorer` / `WANDScorer` introduced in Lucene 8.0) for sub-millisecond top-$k$ query pruning, paired with Lucene `HnswGraphBuilder` for hybrid vector search.
- **Meta Faiss (`IndexPQ`, `IndexIVFPQ`, `IndexHNSW`)**: Implements Jégou et al.'s Product Quantization with SIMD register-resident ADC lookup tables and Malkov–Yashunin HNSW coarse quantizers across billions of embeddings.
- **Microsoft DiskANN / Azure AI Search / Bing Vector Search**: Productionizes the two-pass Vamana $\alpha$-RNG graph with in-RAM PQ codes and 4 KB NVMe SSD co-located vector+neighbor pages.
- **Dedicated Vector Databases (Qdrant, Milvus, Weaviate, Pinecone, pgvector)**: Build directly on HNSW, DiskANN, and PQ/Scalar Quantization with filtered predicate pushdown.

### Relevant Engineering Roles & Required Skills
- **Search & Information Retrieval Infrastructure Engineer**: Requires mastery of inverted-index compression (PForDelta / Elias–Fano), BM25 tuning, WAND / Block-Max WAND / MaxScore dynamic pruning, and hybrid RRF (Reciprocal Rank Fusion).
- **Vector Database & Applied ML Systems Engineer**: Requires quantitative command of HNSW/Vamana parameter trade-offs ($M, R, \alpha, \operatorname{ef}$), PQ/OPQ quantization distortion, and SIMD/SSD I/O profiling.

---

## Stage L — Cross-Multiverse Connections & Interdisciplinary Boundaries (R3(F))

1. **Why It Belongs**: Diverges from Randomized Hashing (`01.09`), Metric Embeddings (`02.10`), and Fine-Grained Complexity (`02.11`) when massive high-dimensional vector collections and inverted document indexes require sublinear $(1+\varepsilon)$ / $c$-approximate nearest-neighbor retrieval and exact block-max pruning rather than quadratic all-pairs or brute-force scans.
2. **What Is Genuinely Algorithmic**: Okapi BM25 term-saturation concavity, exact top-$k$ pruning invariants of WAND and Block-Max WAND (`Ding–Suel`), Indyk–Motwani $(r, cr, p_1, p_2)$-LSH amplification ($\rho = \frac{\ln(1/p_1)}{\ln(1/p_2)}$), E2LSH and Charikar SimHash collision laws, Andoni–Razenshteyn data-dependent spherical LSH, Asymmetric Distance Computation for Product Quantization, Vamana $\alpha$-RNG `RobustPrune` hop bounds (`Indyk–Xu`), and OVH/SETH exact ANN lower bounds.
3. **Required Mathematical Foundations**: Probability concentration and randomized hashing (`01.09`), metric spaces, doubling dimension, and JL projections (`02.10`), linear sketches (`02.08`), and Orthogonal Vectors / SETH fine-grained reductions (`02.11`).
4. **Topics Belonging to a Separate Discipline**: Neural bi-encoder/cross-encoder transformer training, RLHF relevance labeling, search UI/UX snippet rendering, query autocomplete NLP semantics, and distributed sharded cluster ops belong to Applied Machine Learning / NLP and Distributed Systems Engineering rather than TDA.
5. **Cross-Branch Knowledge Transfer**:
   - *Upstream Prerequisites*: [`01-core-tda/randomized-algorithms`](../../../01-core-tda/randomized-algorithms/README.md) (Chernoff bounds and universal/LSH families); [`02-advanced-tda/metric-embeddings-bourgain-and-frt`](../../../02-advanced-tda/metric-embeddings-bourgain-and-frt/README.md) (metric distortion, doubling dimension, JL projections); [`02-advanced-tda/streaming-algorithms-and-linear-sketches`](../../../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md) (SimHash / Count-Sketch dimensionality reduction); [`02-advanced-tda/fine-grained-complexity`](../../../02-advanced-tda/fine-grained-complexity/README.md) (OVH/SETH exact nearest-neighbor lower bounds).
   - *Sibling Stage 03 Bridges*: [`03-beyond-tda/branches/15-randomized-numerical-linear-algebra`](../15-randomized-numerical-linear-algebra/README.md) (JL/SRHT rotations for OPQ); [`03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins`](../16-database-theory-and-worst-case-optimal-joins/README.md) (hybrid vector-relational join filtering); [`03-beyond-tda/branches/18-computational-biology-and-genomics`](../18-computational-biology-and-genomics/README.md) (MinHash / $k$-mer minimizers); [`03-beyond-tda/branches/24-parallel-and-cache-oblivious-algorithms`](../24-parallel-and-cache-oblivious-algorithms/README.md) (SSD I/O-aware DiskANN adjacency layouts).
6. **What a Student Should Learn**: Prove WAND/BMW pruning exactness, derive LSH $\rho$ amplification and Gaussian E2LSH / SimHash collision probabilities, trace Vamana's $\alpha$-RNG `RobustPrune` and Indyk–Xu's slow-build bound, construct OVH exact ANN hardness reductions, and verify implementations in [`ir_and_vector_search.py`](./ir_and_vector_search.py).

---

## Stages M & N — Level 5 Doctoral Preparation & Level 6 Frontier Challenges

- **Level 5 Doctoral Research Pathway** (see [`04-research-frontier/phd-pathways/README.md`](../../../04-research-frontier/phd-pathways/README.md)):
  - *Replicating & Extending Indyk–Xu (2023) Proximity Graph Guarantees*: Empirically and theoretically compare slow-build vs. fast-build Vamana and HNSW across synthetic doubling-dimension manifolds and adversarial cluster traps, measuring hop count vs. $\log_\alpha \Delta$.
  - *Learned Sparse Retrieval (SPLADE) & Dynamic Block-Max Pruning*: Analyze how neural expansion weights alter posting-list score distributions and block-max skip ratios compared to classical Zipfian BM25 weights.
- **Level 6 Frontier Open Problems** (Dossier 18A in [`04-research-frontier/open-problems/level-6-frontier-dossiers.md`](../../../04-research-frontier/open-problems/level-6-frontier-dossiers.md)):
  1. **Fast-Preprocessing Proximity Graphs with Sublinear Worst-Case / Smoothed Query Bounds**: Can a proximity graph constructed in $o(n^2)$ preprocessing time guarantee $O(\operatorname{polylog} n)$ query time and $(1+\varepsilon)$ or constant-factor ANN accuracy on bounded doubling dimension datasets, closing the gap between fast DiskANN/HNSW and Indyk–Xu's $\Omega(n^2)$–$O(n^3)$ slow-build theorem?
  2. **High-Churn Dynamic Deletions & Out-of-Distribution (OOD) Filtered Graph ANN**: Maintaining $\alpha$-RNG navigability under streaming deletions (FreshDiskANN) and arbitrary low-selectivity boolean metadata predicates without degrading into disconnected subgraphs or linear scans remains an unresolved algorithmic frontier.

---

## Stage O — Authoritative Verified Bibliography

1. **Johnson, W. B., & Lindenstrauss, J. (1984)**. *Extensions of Lipschitz mappings into a Hilbert space*. Contemporary Mathematics, 26:189–206. DOI: `10.1090/conm/026/737400` (`[jl-1984-lemma]`).
2. **Indyk, P., & Motwani, R. (1998)**. *Approximate Nearest Neighbors: Towards Removing the Curse of Dimensionality*. In Proceedings of the 30th Annual ACM Symposium on Theory of Computing (STOC 1998), pp. 604–613. DOI: `10.1145/276698.276876` (`[indyk1998approximate]`).
3. **Robertson, S., & Zaragoza, H. (2009)**. *The Probabilistic Relevance Framework: BM25 and Beyond*. Foundations and Trends in Information Retrieval, 3(4):333–389. DOI: `10.1561/1500000019` (`[robertson2009probabilistic]`).
4. **Ding, S., & Suel, T. (2011)**. *Faster Top-k Document Retrieval Using Block-Max Indexes*. In Proceedings of the 34th International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR 2011), pp. 993–1002. DOI: `10.1145/2009916.2010048` (`[ding2011faster]`).
5. **Jégou, H., Douze, M., & Schmid, C. (2011)**. *Product Quantization for Nearest Neighbor Search*. IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI), 33(1):117–128. DOI: `10.1109/TPAMI.2010.57` (`[jegou2011product]`).
6. **Andoni, A., & Razenshteyn, I. (2015)**. *Optimal Data-Dependent Hashing for Approximate Near Neighbors*. In Proceedings of the 47th Annual ACM Symposium on Theory of Computing (STOC 2015), pp. 793–801. DOI: `10.1145/2746539.2746555` (`[andoni2015optimal]`).
7. **Subramanya, S. J., Devvrit, F., Simhadri, H. V., Krishnawamy, R., & Kadekodi, R. (2019)**. *DiskANN: Fast Accurate Billion-point Nearest Neighbor Search on a Single Node*. In Advances in Neural Information Processing Systems (NeurIPS 2019), Vol. 32, pp. 13771–13781 (`[subramanya2019diskann]`).
8. **Malkov, Y. A., & Yashunin, D. A. (2020)**. *Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs*. IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI), 42(4):824–836. DOI: `10.1109/TPAMI.2018.2889473` (`[malkov2020efficient]`).
9. **Indyk, P., & Xu, H. (2023)**. *Worst-Case Performance of Popular Approximate Nearest Neighbor Search Implementations: Guarantees and Limitations*. In Advances in Neural Information Processing Systems (NeurIPS 2023), Vol. 36. arXiv: `2310.19126` (`[indyk2023worstcase]`).

---

## Stage P — Mastery Verification Checklist

- [ ] Prove that Okapi BM25 term scoring is strictly concave in $\operatorname{tf}(t, d)$ and bounded above by $(k_1 + 1)\operatorname{IDF}(t)$, and explain why smoothed non-negative IDF is required for WAND.
- [ ] Prove the exactness invariant of WAND and Block-Max WAND and verify on a multi-term query that BMW scores strictly fewer postings than exhaustive evaluation with zero loss in recall.
- [ ] Derive the exact Gaussian E2LSH collision probability $p(c)$, Charikar's SimHash collision law $1 - \theta/\pi$, and the Indyk–Motwani amplification exponent $\rho = \frac{\ln(1/p_1)}{\ln(1/p_2)}$.
- [ ] Prove that Product Quantization with Asymmetric Distance Computation evaluates $\|q - \hat{x}\|_2^2$ exactly in $O(m)$ lookups after $O(dK)$ table construction.
- [ ] Trace Vamana's two-pass $\alpha$-RNG `RobustPrune` ($\alpha = 1.0$ vs. $\alpha > 1.0$) and prove Indyk & Xu's $O(\log_\alpha \Delta)$ hop bound for slow-preprocessing DiskANN.
- [ ] Prove the OVH/SETH conditional lower bound for exact high-dimensional nearest-neighbor search and execute all 15 verification exercises in [`exercises/solutions.md`](./exercises/solutions.md).
