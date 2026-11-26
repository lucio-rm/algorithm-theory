# Practical Project 11: Hybrid BM25 Block-Max WAND & HNSW / Vamana Vector Similarity Engine

**Identifier**: `11-vector-ann-and-lsh-router`  
**Project Tier**: `Intermediate`  
**Difficulty**: `Level 3`  
**Estimated Hours**: `10 hours`  
**Stage / Branch Alignment**: [Stage 03 Branch 21 — Information Retrieval & Vector Search (`03-ir`)](../../../03-beyond-tda/branches/21-information-retrieval-and-vector-search/README.md) × [Stage 00 — Data Structures (`00-ds`)](../../../00-prerequisites/data-structures/README.md) × [Stage 01 — Randomized Algorithms (`01-rand`)](../../../01-core-tda/randomized-algorithms/README.md) × [Stage 02 — Metric Embeddings (`02-embeddings`)](../../../02-advanced-tda/metric-embeddings-bourgain-and-frt/README.md)  
**Two-Month Roadmap Subset**: `Optional Depth Elective (Week 7 in 5h/6h/day mode) / Post-Two-Month Track (Weeks 9–12)`  
**Language**: Pure Python 3.10+ standard library only (`math`, `heapq`, `random`, `collections`, `dataclasses`, `typing`)

---

## 1. Problem Statement & Motivation

Modern search engines and Retrieval-Augmented Generation (RAG) backends (Apache Lucene / Elasticsearch, Microsoft `DiskANN`, Qdrant, Weaviate) must combine **exact sparse lexical retrieval** with **sublinear dense vector approximate nearest-neighbor ($k$-ANN) search**, merging heterogeneous rankings via **Reciprocal Rank Fusion (RRF)**.

This project implements a complete hybrid retrieval stack in [`src/vector_ir_engine.py`](src/vector_ir_engine.py):
1. **Sparse Lexical Inverted Index with Block-Max WAND (`BM25InvertedIndex`)**: Computes Lucene-smoothed positive Okapi BM25 scores (`search_exhaustive`) and skips entire posting blocks via dynamic upper-bound pruning (`search_block_max_wand`) with zero loss of top-$k$ exactness.
2. **Johnson–Lindenstrauss Dimensionality Reduction (`JohnsonLindenstraussProjector`)**: Random Gaussian linear projections preserving pairwise $\ell_2$ geometry within $(1 \pm \varepsilon)$.
3. **HNSW Multi-Layer Proximity Graph & Vamana $\alpha$-RNG Pruning (`HNSWIndex`, `robust_prune`)**: Hierarchical navigable small-world search using Malkov–Yashunin Algorithm 4 diversity heuristics alongside Vamana $\alpha$-RNG `robust_prune` (Note: although the directory slug is `11-vector-ann-and-lsh-router`, `src/vector_ir_engine.py` implements BM25 BMW, JL, HNSW, Vamana, and RRF, while `E2LSH` is implemented in Branch 21's [`ir_and_vector_search.py`](../../../03-beyond-tda/branches/21-information-retrieval-and-vector-search/ir_and_vector_search.py)).
4. **Hybrid Reciprocal Rank Fusion (`hybrid_rrf_search`)**: Rank-based aggregation across sparse BM25 and dense HNSW candidate sets without fragile score calibration.

### System Architecture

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

## 2. Mathematical Foundations & Algorithms

### 2.1 Okapi BM25 & Block-Max WAND Exact Pruning
For a corpus of $N$ documents with average length $\mathrm{avgdl}$ and parameters $k_1 = 1.5, b = 0.75$, the Lucene-smoothed Okapi BM25 score of document $d$ for query $Q$ is:
$$\mathrm{BM25}(Q, d) = \sum_{t \in Q} q_t \cdot \ln\!\left(1 + \frac{N - \mathrm{df}(t) + 0.5}{\mathrm{df}(t) + 0.5}\right) \cdot \frac{\mathrm{tf}(t, d) \cdot (k_1 + 1)}{\mathrm{tf}(t, d) + k_1 \left(1 - b + b \cdot \frac{|d|}{\mathrm{avgdl}}\right)}.$$
Because $\ln(1 + \frac{N - \mathrm{df}(t) + 0.5}{\mathrm{df}(t) + 0.5}) > 0$ even when $\mathrm{df}(t) = N$, every posting score is strictly positive. Partitioning each sorted posting list into fixed blocks of size $B = 16$ with precomputed block-level upper bounds $U_{t, \text{blk}} = \max_{d \in \text{blk}} w(t, d)$ and global term bounds $U_t = \max_{\text{blk}} U_{t, \text{blk}}$, **Block-Max WAND** (Ding & Suel, *SIGIR* 2011) sorts active cursors by `doc_id`, finds pivot term $p$ where $\sum_{i=0}^p U_{t_i} > \theta$ (current $k$-th heap threshold), and skips entire blocks whenever $\sum_{i=0}^p U_{t_i, \text{blk}} \le \theta$, guaranteeing exact top-$k$ parity with exhaustive scoring.

### 2.2 Johnson–Lindenstrauss Metric Projection
Given $X \subset \mathbb{R}^D$ ($|X| = N$) and projection matrix $R \in \mathbb{R}^{k \times D}$ with i.i.d. entries $R_{ij} \sim \mathcal{N}(0, 1/k)$, the Johnson–Lindenstrauss Lemma (1984) guarantees that for $k = O(\varepsilon^{-2} \ln N)$,
$$(1 - \varepsilon)\|u - v\|_2^2 \le \|Ru - Rv\|_2^2 \le (1 + \varepsilon)\|u - v\|_2^2 \quad \forall u, v \in X$$
with high probability.

### 2.3 HNSW Navigable Small-World Graphs, Vamana `robust_prune` & RRF
- **HNSW Hierarchy** (Malkov & Yashunin, *IEEE TPAMI* 2020): Each inserted vector $x$ receives maximum layer $\ell = \lfloor -\ln(\mathrm{Uniform}(0,1)) \cdot m_L \rfloor$ ($m_L = 1/\ln M$). Upper layers $\ell > 0$ perform greedy 1-NN descent in $O(\log N)$ hops, while layer $0$ runs beam search of width `ef_search`.
- **Vamana $\alpha$-RNG Pruning (`robust_prune`)** (Subramanya et al., *NeurIPS* 2019): Rejects candidate $c$ whenever an already-selected neighbor $s \in \mathcal{N}(u)$ satisfies $\alpha \cdot d(s, c) \le d(u, c)$ ($\alpha \ge 1.0$), enforcing angular diversity and long-range navigable bridge edges across clusters.
- **Reciprocal Rank Fusion** (Cormack, Clarke & Büttcher, *SIGIR* 2009): Scores $\mathrm{RRF}(d) = \sum_{r \in \{\text{BM25}, \text{HNSW}\}} \frac{1}{k_{\text{rrf}} + \mathrm{rank}_r(d)}$ ($k_{\text{rrf}} = 60$).

---

## 3. Evidence-Backed Real-World Relevance

| Organization / System | Deployed Algorithmic Component | Production Engineering Problem Solved | Primary Reference |
| :--- | :--- | :--- | :--- |
| **Apache Lucene / Elasticsearch / OpenSearch** | `Block-Max WAND` (Lucene 8+) & `HNSW` graph indexing (Lucene 9+) | Early termination of multi-term lexical queries and low-latency hybrid semantic + keyword retrieval | Ding & Suel (*SIGIR* 2011); Malkov & Yashunin (*TPAMI* 2020) |
| **Microsoft (`DiskANN` / Bing / Azure AI Search)** | Vamana $\alpha$-RNG `RobustPrune` proximity graphs + compressed coordinates | Billion-scale SSD-resident vector search with single-digit millisecond latency and $>0.95$ Recall@10 | Subramanya et al. (*NeurIPS* 2019) |
| **Qdrant / Weaviate / Milvus / `pgvector`** | HNSW multi-layer small-world graphs & Reciprocal Rank Fusion (`RRF`) | Production Retrieval-Augmented Generation (RAG) and dense embedding similarity search | Cormack et al. (*SIGIR* 2009); Malkov & Yashunin (*TPAMI* 2020) |

**Systems Engineering Trade-Offs**: Pure Python clarifies BMW block-skipping mechanics and HNSW layer traversal, while production vector databases (`Lucene`, `Qdrant`, `DiskANN`) use SIMD AVX-512 / NEON inner-product kernels, Product/Scalar Quantization (`PQ`/`SQ8`) to keep distance tables in L2/L3 cache, and bit-packed integer posting blocks (`PFOR-DELTA` / `SIMD-BP128`).

---

## 4. Testing Strategy

Automated verification in [`tests/test_vector_ann_engine.py`](tests/test_vector_ann_engine.py) (`TestVectorANNEngine`) implements all four [`integrative-project-design`](../../../.agents/skills/integrative-project-design/SKILL.md) tiers:

1. **Smoke / Minimal Inputs**: `test_01_smoke_and_boundary_cases` tests empty indices, single-document insertion, `k=0`, `k > N`, unknown query terms, empty document token lists, and `ValueError` dimension/parameter guards across `BM25InvertedIndex`, `HNSWIndex`, and `JohnsonLindenstraussProjector`.
2. **Differential / Oracle Baseline Comparison**: `test_02_block_max_wand_exact_oracle_equivalence` verifies `search_block_max_wand` matches `search_exhaustive` within `1e-12` across 20 random multi-term queries (including duplicate query terms and deterministic doc-ID tie breaking) while evaluating strictly fewer postings; `test_03` checks `HNSWIndex` `Recall@10 >= 0.90` against exact search and verifies `hybrid_rrf_search` against manual RRF arithmetic.
3. **Boundary & Pathological Cases**: `test_04_pathological_duplicates_zero_norm_and_all_doc_term` evaluates 25 identical duplicate vectors, a zero-norm vector, and a single-term query hitting `df == N` documents.
4. **Structural Invariants**: `test_03_hnsw_clustered_recall_and_jl_distortion` enforces Johnson–Lindenstrauss pairwise distance distortion bounds $(1 \pm \varepsilon)$ for $D = 256 \to k = 220$ and checks Vamana `robust_prune` geometric exclusion of collinear candidate `2` behind `1` at `alpha=1.2` while retaining orthogonal/opposite vectors `3` and `4`.

```bash
python3 -B -m unittest discover -s workspace/projects/11-vector-ann-and-lsh-router/tests -p "test_*.py" -v
```

---

## 5. Benchmark Protocol

[`benchmarks/benchmark.py`](benchmarks/benchmark.py) executes two scaling studies with `tracemalloc`:
- **Part 1 — BM25 Block-Max WAND vs. Exhaustive Scan**: Zipf-distributed corpora over $N \in \{500, 1000, 2000, 4000\}$ (`block_size=16`, `k=10`, 25 multi-term queries), measuring `Exh Postings`, `BMW Postings`, `Skip Ratio (%)`, latency (`ms`), and `Speedup`.
- **Part 2 — HNSW Sublinear Scaling vs. Exact Linear Scan**: Clustered $D = 24$ Gaussian vectors over $N \in \{250, 500, 1000, 2000, 4000\}$ (`M=8`, `efC=32`, `efS=48`, `k=10`), measuring distance op reduction (`HNSW / log2(N)`), latency (`ms`), `Recall@10`, and `Peak KB`.

```bash
python3 -B workspace/projects/11-vector-ann-and-lsh-router/benchmarks/benchmark.py
```

---

## 6. Evaluation Criteria & Rubric

Passing requires **100% unit test pass rate** (`4/4` test groups) and a total score $\ge 80/100$:

| Criterion | Max Points | Grading Standard |
| :--- | :---: | :--- |
| **Correctness & Algorithmic Invariants** | 35 | Block-Max WAND matches exhaustive BM25 within `1e-12` across all queries and tie-breaks; HNSW achieves Recall@10 $\ge 0.90$ on clustered Gaussians; JL distortion and Vamana `robust_prune` invariants hold. |
| **Asymptotic & Empirical Scaling** | 25 | BMW posting skip ratio exceeds $80\%$ at $N \ge 2000$; HNSW distance ops scale sublinearly near $O(\log N)$ with $>10\times$ op reduction at $N = 4000$ and $\ge 0.97$ Recall@10. |
| **Mathematical Documentation & Proofs** | 20 | Clear derivation of positive smoothed BM25 upper bounds, Ding–Suel pivot/block-skip correctness, JL concentration, HNSW diversity heuristic, and Vamana $\alpha$-RNG pruning. |
| **Edge Cases & Pure-Python Code Quality** | 20 | Pure Python 3.10+ stdlib only, clean handling of identical duplicates, zero vectors, `k=0`, `df == N` queries, and invalid parameter/dimension errors. |
| **Total** | **100** | **Pass threshold: $\ge 80/100$ with zero failing tests** |

---

## 7. Deliverables

- [ ] [`src/vector_ir_engine.py`](src/vector_ir_engine.py): Complete `BM25InvertedIndex`, `JohnsonLindenstraussProjector`, `robust_prune`, `HNSWIndex`, and `hybrid_rrf_search`.
- [ ] [`tests/test_vector_ann_engine.py`](tests/test_vector_ann_engine.py): Passing `unittest` suite across all 4 test groups.
- [ ] [`benchmarks/benchmark.py`](benchmarks/benchmark.py): Clean exit-0 benchmark log across BM25 BMW skipping and HNSW sublinear scaling.
- [ ] Short analytical note explaining why Block-Max WAND dynamic pruning cannot introduce false negatives under strictly positive BM25 scores and how Vamana $\alpha > 1$ prevents cluster trapping.

---

## 8. Skills Demonstrated

- **Algorithmic Skills**: Inverted indexing & Block-Max WAND dynamic pruning, Johnson–Lindenstrauss projections, HNSW proximity graphs, Vamana $\alpha$-RNG pruning, Reciprocal Rank Fusion.
- **Systems Engineering Skills**: Block upper-bound metadata design, differential top-$k$ equivalence testing, recall–latency Pareto benchmarking, `tracemalloc` index profiling.
- **Related Engineering Domains**: Search engine internals, vector database engines, hybrid RAG retrieval infrastructure.

---

## 9. Two-Month Roadmap Fit & File Organization

- **Catalog Reference**: [`docs/projects-catalog.md`](../../../docs/projects-catalog.md)
- **Two-Month Schedule Placement**: **Optional Depth Elective (Week 7 in `5h/day` and `6h/day` scenarios)** (`optional_advanced` / `recommended_depth`), or **Post-Two-Month Track Phase 1 (Weeks 9–12, Intermediate Tier)**.
- **Prerequisites**: [`00-prerequisites/data-structures/`](../../../00-prerequisites/data-structures/README.md) (`00-ds`), [`01-core-tda/randomized-algorithms/`](../../../01-core-tda/randomized-algorithms/README.md) (`01-rand`), [`02-advanced-tda/metric-embeddings-bourgain-and-frt/`](../../../02-advanced-tda/metric-embeddings-bourgain-and-frt/README.md) (`02-embeddings`), [`03-beyond-tda/branches/21-information-retrieval-and-vector-search/`](../../../03-beyond-tda/branches/21-information-retrieval-and-vector-search/README.md) (`03-ir`).

| File | Description |
| :--- | :--- |
| [`src/__init__.py`](src/__init__.py) | Package marker exporting Project 11 retrieval components. |
| [`src/vector_ir_engine.py`](src/vector_ir_engine.py) | `BM25InvertedIndex` (exhaustive + Block-Max WAND), `JohnsonLindenstraussProjector`, `HNSWIndex`, `robust_prune`, `hybrid_rrf_search`. |
| [`tests/test_vector_ann_engine.py`](tests/test_vector_ann_engine.py) | 4-group `unittest` suite covering smoke/guards, BMW oracle parity, HNSW Recall@10, JL bounds, Vamana pruning, RRF, and duplicates/zero-norm vectors. |
| [`benchmarks/benchmark.py`](benchmarks/benchmark.py) | 2-part benchmark profiling BM25 Block-Max WAND skip ratios and HNSW sublinear scaling vs. linear scan. |

```bash
# Run Project 11 unit tests standalone
python3 -B -m unittest discover -s workspace/projects/11-vector-ann-and-lsh-router/tests -p "test_*.py" -v

# Run Project 11 empirical scaling and memory benchmark
python3 -B workspace/projects/11-vector-ann-and-lsh-router/benchmarks/benchmark.py
```
