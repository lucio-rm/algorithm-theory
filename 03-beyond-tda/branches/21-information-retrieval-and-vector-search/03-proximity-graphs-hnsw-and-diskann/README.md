# Sub-Branch 21.3 — Proximity Graphs: HNSW and Vamana / DiskANN

> **Parent Treatise**: [Branch 21 Monograph](../README.md)  
> **Companion Module**: [`ir_and_vector_search.py`](../ir_and_vector_search.py) (`HNSWIndex`, `VamanaIndex`, `DiskANNIndex`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) (Exercises 5, 7) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

While LSH needs $O(n^\rho)$ space overhead across many hash tables to hit $>95\%$ recall, modern production vector engines (`Faiss`, `Qdrant`, `Milvus`, `Lucene HNSW`, `DiskANN`) achieve $95\%$–$99\%$ recall at sub-millisecond latency by turning the dataset itself into a **navigable proximity graph**. Imagine navigating across a country: first take long-range interstate highways connecting distant hubs, then exit onto regional arterials, and finally follow local neighborhood streets directly to the destination address.

Two landmark graph designs dominate modern vector search:

1. **HNSW (Malkov & Yashunin 2020)**: Adapts Pugh's probabilistic skip-list to metric graphs. A tiny fraction of nodes rises into sparse upper layers forming long-range highways, while layer $0$ holds every vector with dense local links. A query descends greedily from the top layer (`1-NN`) down to layer $0$, where a bounded beam search (`ef_search`) explores the neighborhood.
2. **Vamana / DiskANN (Subramanya et al. 2019)**: Eliminates multi-layer overhead for billion-scale SSD storage. A single flat graph of bounded degree $\le R$ is built in **two passes** starting from the dataset medoid: Pass 1 ($\alpha = 1.0$) connects local Delaunay-like neighbors; Pass 2 ($\alpha > 1.0$) aggressively prunes redundant detours via $\alpha$-RNG `RobustPrune`, retaining long-range bridges so beam search converges in just a few SSD reads while PQ codes in RAM route every hop.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $G = (P, E)$ | Directed proximity graph on $n = \lvert P \rvert$ vectors $P \subset \mathbb{R}^d$ with out-degree bound $\deg_{\text{out}}(p) \le R$ (or $M$ / $M_{\max 0}$). |
| $\ell(p) = \lfloor -\ln(U) \cdot m_L \rfloor$ | HNSW random layer assignment for $U \sim \operatorname{Uniform}(0, 1]$, scale $m_L \approx 1 / \ln M$. |
| $\operatorname{ef}_{\text{build}},\; \operatorname{ef}_{\text{search}}$ | Beam width during HNSW `search_layer` construction and querying ($\operatorname{ef}_{\text{search}} \ge k$). |
| $\alpha \ge 1.0$ | Vamana pruning slack parameter: candidate $p'$ is pruned by accepted neighbor $p^*$ iff $\alpha \cdot \lVert p^* - p' \rVert_2 \le \lVert p - p' \rVert_2$. |
| $L_{\text{build}},\; L_{\text{search}}$ | Vamana / DiskANN beam pool capacity during `greedy_search`. |
| $\operatorname{Medoid}(P)$ | Entry pivot minimizing $\sum_{x \in P} \lVert p - x \rVert_2^2$ (approximated by $\arg\min_{p \in P} \lVert p - \mu \rVert_2$). |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Why Naive $k$-NN Graphs Fail & Relative-Neighborhood Angular Diversity
Suppose $p$ lies at the center of a narrow cone pointing toward a dense cluster $C$ of $20$ vectors while one vector $q_{\text{opp}}$ lies directly behind $p$. A naive `select_neighbors_simple` keeping the $M = 8$ closest vectors fills all $8$ slots with vectors from $C$, leaving $p$ **disconnected** from the opposite half-space!

Both HNSW's Algorithm 4 (`select_neighbors_heuristic`) and Vamana's `RobustPrune` fix this using the **Relative Neighborhood Graph (RNG)** criterion:
- After accepting $p^*$ as a neighbor of $p$, candidate $p'$ is rejected if
  $$\alpha \cdot \operatorname{dist}(p^*, p') \le \operatorname{dist}(p, p').$$
- **Geometric Consequence (Law of Cosines)**: Let $a = \operatorname{dist}(p, p^*)$, $b = \operatorname{dist}(p, p')$, and $\phi = \angle(p^*, p, p')$. By the Law of Cosines, $\operatorname{dist}(p^*, p')^2 = a^2 + b^2 - 2ab\cos\phi$.
  - For $\alpha = 1$, $p'$ is pruned iff $a^2 + b^2 - 2ab\cos\phi \le b^2 \iff \cos\phi \ge \frac{a}{2b}$: whenever $a \le b$ and $\phi \le 60^\circ$, $p'$ lies in the exclusion lune $\mathcal{L}(p, p^*) = B(p, b) \cap B(p^*, b)$ and is masked by $p^*$.
  - For $\alpha > 1$, pruning strengthens to $\alpha^2 (a^2 + b^2 - 2ab\cos\phi) \le b^2$, which **shrinks** the exclusion cone as $\alpha$ grows ($2\arcsin(\frac{1}{2\alpha})$ max guaranteed separation when $a \approx b$ and even tighter when $a \ll b$ since $\alpha a$ can surpass $b$), letting long-range shortcuts survive alongside short neighbors and reducing greedy routing diameter toward $O(\log_\alpha \Delta)$!

### B. DiskANN SSD Co-Location & Slow-Preprocessing Guarantees (Indyk & Xu 2023)
1. **DiskANN Hardware Co-Location**: Each 4 KB SSD page for node $p$ stores both $p$'s full-precision vector $x_p \in \mathbb{R}^d$ and its $R$ neighbor IDs $N_{\text{out}}(p)$, while RAM stores only compact PQ codes $c(x_p)$. During beam search, expanding node $p$ issues **one random SSD read** to fetch $x_p$ and $N_{\text{out}}(p)$, evaluates all $R$ neighbors in RAM via PQ-ADC tables (`compute_distance_table`), and finally reranks the visited set with exact fetched vectors—cutting SSD IOPS to $\sim 50$–$100$ reads on $10^9$ points.
2. **Indyk & Xu (NeurIPS 2023) Dichotomy**:
   - **Slow-Preprocessing DiskANN Upper Bound**: On datasets with bounded doubling/aspect ratio $\Delta$ (where `RobustPrune` runs over *all* $n$ points rather than a tiny $L$-beam), DiskANN guarantees constant-factor approximate nearest neighbor convergence in $O(\log_\alpha \Delta)$ hops and $\operatorname{polylog}(\Delta)$ distance computations!
   - **Worst-Case $\Omega(n)$ Failure of Fast Heuristics**: Conversely, Indyk & Xu explicitly construct adversarial $n$-point instances in $O(\log n)$ dimensions where standard fast-build HNSW, NSG, and fast DiskANN (`L_build` $\ll n$) get trapped in local minima or visit $\Omega(n)$ nodes to return a $c$-approximate nearest neighbor!

---

## 4. Worked Numerical Trace

### Trace A — $\alpha$-RNG `RobustPrune` Step-by-Step in 1D / 2D
Let node $p = (0, 0)$ have degree bound $R = 3$ and candidate set sorted by distance from $p$:
- $a = (1, 0)$ ($\|p - a\|_2 = 1.0$)
- $b = (2, 0)$ ($\|p - b\|_2 = 2.0$, collinear behind $a$)
- $c = (3, 0)$ ($\|p - c\|_2 = 3.0$, collinear further behind $a$)
- $d = (0, 2.5)$ ($\|p - d\|_2 = 2.5$, orthogonal direction)

1. **Pass 1 ($\alpha = 1.0$)**:
   - Accept closest $p^* = a = (1, 0)$. Check remaining candidates:
     - For $b = (2, 0)$: $\alpha \|a - b\|_2 = 1.0 \cdot 1.0 = 1.0 \le \|p - b\|_2 = 2.0 \implies$ **pruned!**
     - For $c = (3, 0)$: $\alpha \|a - c\|_2 = 1.0 \cdot 2.0 = 2.0 \le \|p - c\|_2 = 3.0 \implies$ **pruned!**
     - For $d = (0, 2.5)$: $\alpha \|a - d\|_2 = \sqrt{1 + 6.25} = \sqrt{7.25} \approx 2.693 > \|p - d\|_2 = 2.5 \implies$ **kept!**
   - Next accept $p^* = d = (0, 2.5)$. Final Pass-1 neighbors: $\{a, d\}$.
2. **Pass 2 ($\alpha = 2.1$)**:
   - Accept $p^* = a = (1, 0)$.
     - For $b = (2, 0)$: $2.1 \cdot \|a - b\|_2 = 2.1 > 2.0 \implies$ **kept!** (Notice $b$ survives!)
     - For $c = (3, 0)$: $2.1 \cdot \|a - c\|_2 = 4.2 > 3.0 \implies$ **kept!**
   - Next accept $p^* = b = (2, 0)$. Check $c$: $2.1 \cdot \|b - c\|_2 = 2.1 \le 3.0 \implies$ $c$ is now pruned by $b$!
   - Next accept $d = (0, 2.5)$. Final Pass-2 neighbors: $\{a, b, d\}$, creating a $2\times$ longer hop to $b$ while preserving orthogonal direction $d$!

### Trace B — HNSW Level Distribution ($M = 8$)
With $m_L = 1 / \ln(8) \approx 0.4809$:
- $\mathbb{P}[\ell(p) \ge 1] = \mathbb{P}[-\ln(U)/\ln 8 \ge 1] = \mathbb{P}[U \le 1/8] = 1/8$.
- $\mathbb{P}[\ell(p) \ge k] = M^{-k} = 8^{-k}$. On $n = 10^6$ points, expected nodes at layer $0, 1, 2, \dots, 6$ are $10^6, 1.25\times 10^5, 15{,}625, 1{,}953, 244, 30, 4$, yielding expected maximum layer $\approx \log_8(10^6) \approx 6.64$.

---

## 5. Algorithm Construction & Complexity Comparison Table

| Graph Index | Hierarchy / Passes | Degree Bound | RAM Memory ($n = 10^9, d = 128$) | Query Complexity (Empirical vs Worst-Case) |
| :--- | :--- | :--- | :--- | :--- |
| **NSW (Flat)** | $1$ layer, $1$ pass | Unbounded / growing | High (long links mix everywhere) | Empirical $O(\log^2 n)$, worst-case $\Omega(n)$ |
| **HNSW (Malkov–Yashunin 2020)** | $\approx \log_M n$ skip layers | $M$ (upper), $2M$ (layer $0$) | $> 600\text{ GB}$ (raw vectors + multi-layer edges) | Empirical $O(\log n)$, adversarial $\Omega(n)$ (Indyk–Xu 2023) |
| **Vamana / DiskANN (Subramanya et al. 2019)** | $1$ flat layer, $2$ passes ($\alpha=1.0$, $\alpha>1.0$) | $\le R$ (all nodes) | $\sim 64\text{ GB}$ PQ in RAM; graph + raw vectors on SSD | Empirical $O(\text{diam} \cdot R)$; slow-build $O(\operatorname{polylog} \Delta)$ (Indyk–Xu 2023) |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Clustering Trap Without RNG Diversity**: Keeping the $M$ nearest neighbors (`select_neighbors_simple`) breaks reachability across cluster boundaries, trapping greedy search in disconnected islands. Both `HNSWIndex._select_neighbors_heuristic` and `VamanaIndex.robust_prune` enforce angular/lune pruning.
2. **Single-Pass Vamana ($\alpha = 1.0$ only)**: Without Pass 2 ($\alpha > 1.0$), edges remain strictly local Delaunay-like links, inflating graph diameter and hop count on high-dimensional manifolds.
3. **PQ Drift Without Exact Reranking**: Routing `DiskANNIndex` solely by PQ-ADC without reranking visited candidates against exact vectors suffers quantization tie-breaking errors on close neighbors.
4. **Python Correspondence**: Inspect `HNSWIndex` (`.insert`, `._search_layer`, `._select_neighbors_heuristic`, `.search`), `VamanaIndex` (`.build`, `.greedy_search`, `.robust_prune`), and `DiskANNIndex` in [`ir_and_vector_search.py`](../ir_and_vector_search.py).

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Related Branches**: [`../README.md`](../README.md) | [`../exercises/problems.md`](../exercises/problems.md) (Exercises 5, 7) | [`04-research-frontier/open-problems/level-6-frontier-dossiers.md`](../../../../04-research-frontier/open-problems/level-6-frontier-dossiers.md).
- **Verified References**: Subramanya et al. (2019, `subramanya2019diskann`); Malkov & Yashunin (2020, `malkov2020efficient`, DOI `10.1109/TPAMI.2018.2889473`); Indyk & Xu (2023, `indyk2023worstcase`, arXiv `2310.19126`).
- **Mastery Check**:
  - [ ] Derive $\mathbb{P}[\ell(p) \ge k] = M^{-k}$ from $\ell(p) = \lfloor -\ln(U) / \ln M \rfloor$ and compute expected total edges across all layers.
  - [ ] Trace $\alpha$-RNG `RobustPrune` on collinear vs. orthogonal points for $\alpha = 1.0$ vs. $\alpha > 1.0$.
  - [ ] Explain DiskANN's SSD page layout and why RAM PQ codes + SSD co-located adjacency lists minimize IOPS.
  - [ ] Contrast Indyk & Xu (2023)'s positive slow-preprocessing guarantee with their $\Omega(n)$ adversarial counterexample.
