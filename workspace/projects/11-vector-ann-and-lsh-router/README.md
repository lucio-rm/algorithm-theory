# Project 11: Hybrid BM25 Block-Max WAND & HNSW / Vamana Vector Similarity Engine

**Stage Alignment**: Candidate Branch 21 (Information Retrieval & Vector Search) $\times$ Stage 00 (Proximity Graphs & Skip-List Hierarchies) $\times$ Stage 02 Topic 09 (Johnson–Lindenstrauss Metric Embeddings)  
**Implementation Language**: Pure Python 3 Standard Library (`math`, `heapq`, `random`, `collections`, `dataclasses`, `typing`)  
**Verification Entrypoint**: `python3 -B -m unittest discover -s workspace/projects/11-vector-ann-and-lsh-router/tests -p "test_*.py" -v`

---

## 1. System Architecture & Algorithmic Synthesis

Modern search and retrieval-augmented generation (RAG) engines (such as Apache Lucene / Elasticsearch 9+, Microsoft DiskANN / Azure AI Search, and Qdrant / Weaviate) combine **exact sparse lexical retrieval** with **sublinear dense vector approximate nearest-neighbor ($k$-ANN) search**, fusing ranked candidate lists via **Reciprocal Rank Fusion (RRF)**:

```text
+-----------------------------------------------------------------------------------+
|                Hybrid Lexical + Dense Vector Retrieval Architecture               |
+-----------------------------------------------------------------------------------+
|                                                                                   |
|  1. Sparse Lexical Retrieval (Exact Top-k)    2. Dense Vector k-ANN & Embeddings  |
|  +---------------------------------------+    +--------------------------------+  |
|  | BM25InvertedIndex                     |    | JohnsonLindenstraussProjector  |  |
|  | - Okapi BM25 + Lucene positive IDF    |    | - Random Gaussian 1/sqrt(k)    |  |
|  | - Block-Max WAND (Ding & Suel 2011)   |    | HNSWIndex (Malkov & Yashunin)  |  |
|  |   dynamic upper-bound block skipping  |    | - Multi-layer skip graph       |  |
|  | - Exact equivalence to exhaustive     |    | - Heuristic RobustPrune (Alg 4)|  |
|  +-------------------+-------------------+    +----------------+---------------+  |
|                      |                                         |                  |
|                      +--------------------+--------------------+                  |
|                                           |                                       |
|                                           v                                       |
|                     3. Hybrid Reciprocal Rank Fusion (RRF)                        |
|                     +-----------------------------------------+                   |
|                     | hybrid_rrf_search(k_rrf = 60)           |                   |
|                     | RRF(d) = sum_{r in {BM25, HNSW}} 1/(60+r)|                  |
|                     +-----------------------------------------+                   |
+-----------------------------------------------------------------------------------+
```

---

## 2. Mathematical Foundations & Formal Guarantees

### 2.1 Okapi BM25 & Block-Max WAND Exact Pruning
For a corpus of $N$ documents with average length $\mathrm{avgdl}$ and parameters $k_1 = 1.5, b = 0.75$, the Lucene-smoothed Okapi BM25 score of document $d$ for query $Q$ is:
$$\mathrm{BM25}(Q, d) = \sum_{t \in Q} q_t \cdot \ln\!\left(1 + \frac{N - \mathrm{df}(t) + 0.5}{\mathrm{df}(t) + 0.5}\right) \cdot \frac{\mathrm{tf}(t, d) \cdot (k_1 + 1)}{\mathrm{tf}(t, d) + k_1 \left(1 - b + b \cdot \frac{|d|}{\mathrm{avgdl}}\right)}$$
Because $\ln(1 + \frac{N - \mathrm{df}(t) + 0.5}{\mathrm{df}(t) + 0.5}) > 0$ even when $\mathrm{df}(t) = N$, every posting score is strictly positive. Partitioning each term's sorted posting list into fixed blocks of size $B = 16$ with precomputed block-level upper bounds $U_{t, \text{blk}} = \max_{d \in \text{blk}} w(t, d)$ and global term upper bounds $U_t = \max_{\text{blk}} U_{t, \text{blk}}$, **Block-Max WAND** (Ding & Suel, *SIGIR* 2011) sorts active cursors by current `doc_id`, identifies the pivot term $p$ where $\sum_{i=0}^p U_{t_i} > \theta$ (the current $k$-th heap threshold), and skips entire blocks whenever $\sum_{i=0}^p U_{t_i, \text{blk}} \le \theta$, returning the **exact** top-$k$ documents while evaluating a fraction of the postings.

### 2.2 Johnson–Lindenstrauss Metric Projection
Given $X \subset \mathbb{R}^D$ ($|X| = N$) and projection matrix $R \in \mathbb{R}^{k \times D}$ with i.i.d. entries $R_{ij} \sim \mathcal{N}(0, 1/k)$, the Johnson–Lindenstrauss Lemma (1984) guarantees that for $k = O(\varepsilon^{-2} \ln N)$,
$$(1 - \varepsilon)\|u - v\|_2^2 \le \|Ru - Rv\|_2^2 \le (1 + \varepsilon)\|u - v\|_2^2 \quad \forall u, v \in X$$
with high probability.

### 2.3 HNSW Multi-Layer Navigable Small-World Graphs & Vamana `RobustPrune`
- **HNSW Hierarchy** (Malkov & Yashunin, *IEEE TPAMI* 2020): Each inserted vector $x$ is assigned a maximum layer $\ell = \lfloor -\ln(\mathrm{Uniform}(0,1)) \cdot m_L \rfloor$ ($m_L = 1/\ln M$). Upper layers $\ell > 0$ perform greedy 1-nearest-neighbor descent to localize the basin of attraction in $O(\log N)$ hops, while layer $0$ executes beam search of width $\mathrm{efSearch}$.
- **Heuristic Neighbor Selection & Vamana $\alpha$-RNG Pruning** (Subramanya et al., *NeurIPS* 2019): Rather than keeping the $M$ closest neighbors (which collapses into disconnected clusters), `robust_prune` selects candidate $c$ only if for all already-selected neighbors $s \in \mathcal{N}(u)$, $\alpha \cdot \|u - s\|_2 > \|c - s\|_2$ fails ($\alpha \ge 1.0$), enforcing angular diversity and long-range navigable bridge edges.

---

## 3. Verified Industrial Deployments

| Organization / System | Deployed Algorithmic Component | Production Engineering Problem Solved | Primary Reference |
| :--- | :--- | :--- | :--- |
| **Apache Lucene / Elasticsearch / OpenSearch** | `Block-Max WAND` (Lucene 8+) & `HNSW` graph indexing (Lucene 9+) | Early termination of multi-term lexical queries and sub-10ms hybrid semantic + keyword retrieval | Ding & Suel (*SIGIR* 2011); Malkov & Yashunin (*TPAMI* 2020) |
| **Microsoft (`DiskANN` / Bing / Azure AI Search)** | Vamana $\alpha$-RNG `RobustPrune` proximity graphs + compressed coordinates | Billion-scale SSD-resident vector search with single-digit millisecond latency and $>0.95$ Recall@10 | Subramanya et al. (*NeurIPS* 2019) |
| **Qdrant / Weaviate / Milvus / pgvector** | HNSW multi-layer small-world graphs & Reciprocal Rank Fusion (`RRF`) | Production Retrieval-Augmented Generation (RAG) and dense embedding similarity search | Cormack et al. (*SIGIR* 2009); Malkov & Yashunin (*TPAMI* 2020) |

---

## 4. Package Structure & Verification Commands

```text
workspace/projects/11-vector-ann-and-lsh-router/
├── README.md
├── src/
│   ├── __init__.py
│   └── vector_ir_engine.py
├── tests/
│   └── test_vector_ann_engine.py
└── benchmarks/
    └── benchmark.py
```

```bash
# Run Project 11 unit tests standalone
python3 -B -m unittest discover -s workspace/projects/11-vector-ann-and-lsh-router/tests -p "test_*.py" -v

# Run Project 11 empirical scaling and memory benchmark
python3 -B workspace/projects/11-vector-ann-and-lsh-router/benchmarks/benchmark.py
```
