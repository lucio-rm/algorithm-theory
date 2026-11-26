# Theory of Algorithms: Integrative Practical Projects & Portfolio Capstones (`workspace/projects/`)

**Repository**: `theory-of-algorithms`  
**Canonical Catalog**: [`docs/projects-catalog.md`](../../docs/projects-catalog.md)  
**Authority**: Governed by AGENTS.md Rules 3, 4, 8, 9, 10 & `integrative-project-design` Protocol  
**Language Standard**: Pure Python 3.10+ standard library only (zero external third-party dependencies)  
**Total Portfolio Scope**: 11 Projects (`Foundational` / `Intermediate` / `Advanced` / `Research-oriented`), `Level 2`–`Level 5`, `117` Estimated Hours (`20h` Core Two-Month Subset)  
**Last Updated**: November 26, 2026  

---

## 1. Architectural Philosophy & Capstone Objectives

The Theory of Algorithms curriculum connects **every major mathematical abstraction to verified, production-grade systems reality**.

In compliance with AGENTS.md Rules 8, 9, and 10, the practical project suite in `workspace/projects/` provides eleven pure-Python capstone implementations spanning internal difficulty `Level 2` through `Level 5` strictly (unresolved frontier open research challenges reside exclusively in `04-research-frontier/`). Each capstone integrates at least two distinct algorithmic paradigms with real-world systems documented in peer-reviewed papers or public engineering literature.

All capstones adhere to four strict engineering standards:
1. **Zero External Dependencies**: Built 100% with the standard Python 3.10+ library (`math`, `random`, `collections`, `heapq`, `fractions`, `array`, `bisect`, `dataclasses`, `unittest`, `time`, `tracemalloc`), requiring no third-party packages (`pip`).
2. **Verified Mathematical Guarantees**: Every engine certifies its theoretical bounds (e.g., $\approx 1.625\%$ standard cardinality error in HyperLogLog at $p=12$, $1 - 1/e$ competitive ratio in budget pacing, Raft safety invariants under 3-vs-2 network partitions, exact rational Farkas certificates in SMT, Cheeger conductance bounds $\lambda_2 / 2 \le \phi(S^*) \le \sqrt{2\lambda_2}$, Steane $[[7,1,3]]$ & Shor $[[9,1,3]]$ error correction, $(1+\varepsilon)$ OSE/Eckart–Young low-rank bounds in RandNLA, $O(m^{3/2} \log m)$ AGM-optimal join execution with zero materialized intermediates, $O(n \log n)$ prefix-doubling Suffix Array / Kasai $O(n)$ LCP / cache-blocked Gotoh DP, Nelson–Oppen E-Graph congruence closure & exact Simplex polyhedral loop scheduling, and exact Block-Max WAND pruning + sublinear HNSW vector search).
3. **Rigorous Four-Tier Automated Unit Testing**: Every project includes a self-contained `unittest` suite (`python3 -B -m unittest`) aggregated into [`test_all_projects.py`](test_all_projects.py) and audited for R8 metadata integrity by [`tests/test_m16_projects_and_contacts.py`](../../tests/test_m16_projects_and_contacts.py).
4. **Empirical Benchmarking Harnesses**: Every project includes a standalone `benchmark.py` / `benchmarks/benchmark.py` evaluating throughput, asymptotic scaling convergence (`Time / f(N)`), and peak memory (`tracemalloc`).

---

## 2. Master Portfolio Matrix of Capstones (11 Projects · 117 Hours)

| ID | Directory | Tier | Level | Hours | Two-Month Fit | Theoretical Paradigms | Documented Systems Lineage |
| :---: | :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| **01** | [`01-stream-telemetry/`](01-stream-telemetry/) | `Foundational` | `Level 2` | `6h` | **Core (Week 4)** | Streaming Sketches, HyperLogLog ($p=12$), Count-Min Sketch (`epsilon=0.001` default), Top-$K$ Heap | Cloudflare `pingora-limits`, Apache Spark SQL (`approx_count_distinct`), Redis `PFADD`/`RedisBloom` |
| **02** | [`02-dispatch-pacing/`](02-dispatch-pacing/) | `Foundational` | `Level 2` | `6h` | **Core (Week 5)** | Min-Weight Bipartite Matching (Hungarian), Primal-Dual LP, Online Budget Pacing | Uber `DISCO` batch bipartite matching, Google/Meta AdWords pacing (DoorDash evolved 1-to-1 matching to MIP/Gurobi for multi-order routing) |
| **03** | [`03-distributed-consensus/`](03-distributed-consensus/) | `Intermediate` | `Level 3` | `8h` | **Core (Week 6)** (`recommended_depth` in 3h mode) | Raft Protocol, State Machine Replication, Lossy Partition Network Simulation | Kubernetes `etcd`, CockroachDB Multi-Raft, HashiCorp `Consul`, Apache Kafka `KRaft` |
| **04** | [`04-smt-solver/`](04-smt-solver/) | `Advanced` | `Level 4` | `12h` | Post-2M (Wks 13–16) | SMT DPLL(T), CDCL SAT (2WL, 1-UIP), Exact Rational Simplex (Bland's Rule, Farkas) | Microsoft `Z3`, AWS Automated Reasoning (`Zelkova`), AbsInt/Airbus `Astrée` |
| **05** | [`05-spectral-graph-partitioner/`](05-spectral-graph-partitioner/) | `Advanced` | `Level 4` | `12h` | Post-2M (Wks 13–16) | Spectral Graph Theory, Cheeger Sweep Cuts, Courant–Fischer, Cyclic Jacobi, Goemans–Williamson SDP | Cadence `Innovus` / Synopsys `IC Compiler II`, `METIS`, Google Maps `CRP` |
| **06** | [`06-quantum-error-correction/`](06-quantum-error-correction/) | `Research-oriented` | `Level 5` | `16h` | Post-2M (Wks 17–24) | Gottesman Stabilizer Formalism, $\mathbb{F}_2$ Symplectic Geometry, Steane/Shor CSS, Toric Code MWPM & Union-Find | Google Quantum AI (`Willow`/`Sycamore`), IBM Quantum (`Gross` code), Riverlane `Deltaflow` |
| **07** | [`07-randnla-sketch-engine/`](07-randnla-sketch-engine/) | `Advanced` | `Level 4` | `12h` | Post-2M (Wks 13–16) | Clarkson–Woodruff CountSketch ($O(\mathrm{nnz}(A))$), SRHT (FWHT), Blendenpik Preconditioned CG, HMT Randomized SVD | `scikit-learn` `randomized_svd`, Apache Spark MLlib, Meta `fbpca`, `RandBLAS`/`RandLAPACK` |
| **08** | [`08-wcoj-triangle-query-engine/`](08-wcoj-triangle-query-engine/) | `Intermediate` | `Level 3` | `9h` | **Wk-7 Elective** (5h/6h) / Wks 9–12 | Veldhuizen Leapfrog Triejoin, Sorted Prefix Tries, AGM Fractional Edge Cover LP, Galloping Seek | LogicBlox, TU Munich `Umbra`, `Graphflow` / `Kùzu`, `Free Join` |
| **09** | [`09-suffix-and-dp-sequence-engine/`](09-suffix-and-dp-sequence-engine/) | `Intermediate` | `Level 3` | `10h` | Post-2M (Wks 9–12) | Aho–Corasick Automaton, Prefix-Doubling Suffix Array ($O(n \log n)$) + Kasai $O(n)$ LCP, FM-Index, Cache-Blocked Gotoh DP | Broad Institute `BWA-MEM2` / `Minimap2`, Rust `ripgrep` (`aho-corasick`), Cloudflare WAF / Suricata |
| **10** | [`10-egraph-and-polyhedral-optimizer/`](10-egraph-and-polyhedral-optimizer/) | `Research-oriented` | `Level 5` | `16h` | Post-2M (Wks 17–24) | Nelson–Oppen Congruence Closure, `egg` Batched `rebuild()`, Bellman–Ford Extraction, Exact Simplex Polyhedral Scheduling & Tiling | Bytecode Alliance `Cranelift`, UW `egg` / `Tensat`, LLVM `Polly` / `MLIR Affine` / `Pluto` |
| **11** | [`11-vector-ann-and-lsh-router/`](11-vector-ann-and-lsh-router/) | `Intermediate` | `Level 3` | `10h` | **Wk-7 Elective** (5h/6h) / Wks 9–12 | Okapi BM25 Block-Max WAND, Johnson–Lindenstrauss Projection, HNSW Proximity Graph, Vamana `RobustPrune`, Hybrid RRF | Apache Lucene 8+/9+ / Elasticsearch, Microsoft `DiskANN`, Qdrant / Weaviate / Milvus |

### 2.1 Multi-Level Tier Distribution & Two-Month Roadmap Subset

Full machine-readable specifications, 100-point rubrics, and adaptive workload mappings reside in [`docs/projects-catalog.md`](../../docs/projects-catalog.md):
- **Tier Breakdown (`117h` total)**: `Foundational` (`01, 02` — `12h`), `Intermediate` (`03, 08, 09, 11` — `37h`), `Advanced` (`04, 05, 07` — `36h`), `Research-oriented` (`06, 10` — `32h`).
- **20-Hour Core Two-Month Subset (`4h/day` Default)**: `01-stream-telemetry` (`6h`, Week 4) + `02-dispatch-pacing` (`6h`, Week 5) + `03-distributed-consensus` (`8h`, Week 6) = **`20h` (`8.9%` of the 224h 8-week schedule)**. Under `3h/day` catch-up mode, `01` and `02` (`12h`) remain `mandatory_core` and `03` becomes `recommended_depth`. Under `5h/day` or `6h/day`, learners optionally add **one Week-7 Intermediate elective**: `08-wcoj-triangle-query-engine` (`9h`) or `11-vector-ann-and-lsh-router` (`10h`).

---

## 3. Capstone Architectural Deep Dives

### Project 01: Sublinear Streaming Telemetry & Heavy-Hitter Defense Engine
- **Location**: [`01-stream-telemetry/`](01-stream-telemetry/) · **Tier**: `Foundational` · **Difficulty**: `Level 2` · **Hours**: `6h` · **Two-Month Subset**: `Mandatory Core (Week 4)`
- **Core Algorithms**: `HyperLogLog(p=12)`, `CountMinSketch(epsilon=0.001, delta=0.01)` default (configurable per workload), `TopKHeavyHitters`.
- **System Problem Solved**: Compresses high-volume telemetry streams into fixed-size $O(2^p)$ registers and $O(\frac{1}{\varepsilon} \ln \frac{1}{\delta})$ frequency sketches to track unique active sources and volumetric heavy hitters without unbounded $O(N)$ hash-table growth.
- **Execution**:
  ```bash
  python3 -B -m unittest workspace/projects/01-stream-telemetry/test_stream_telemetry.py -v
  python3 -B workspace/projects/01-stream-telemetry/benchmark.py
  ```

### Project 02: Real-Time Bipartite Batch Dispatch & Dual-Pacing Marketplace Engine
- **Location**: [`02-dispatch-pacing/`](02-dispatch-pacing/) · **Tier**: `Foundational` · **Difficulty**: `Level 2` · **Hours**: `6h` · **Two-Month Subset**: `Mandatory Core (Week 5)`
- **Core Algorithms**: `BipartiteMinCostMatcher` (Hungarian $O(V^3)$), `DualBudgetPacer` ($\psi(s) = 1 - e^{s-1}$ Mehta et al. pacing), `BatchDispatchEngine`.
- **System Problem Solved**: Solves the myopic greedy dispatch dilemma via 2–5 second rolling cohort bipartite matching while modulating sponsor fleet expenditures via primal-dual shadow discounting (`1 - 1/e` competitive ratio).
- **Execution**:
  ```bash
  python3 -B -m unittest workspace/projects/02-dispatch-pacing/test_dispatch_pacing.py -v
  python3 -B workspace/projects/02-dispatch-pacing/benchmark.py
  ```

### Project 03: Fault-Tolerant Distributed Consensus & State Machine Replication Engine
- **Location**: [`03-distributed-consensus/`](03-distributed-consensus/) · **Tier**: `Intermediate` · **Difficulty**: `Level 3` · **Hours**: `8h` · **Two-Month Subset**: `Mandatory Core (Week 6; recommended_depth in 3h/day)`
- **Core Algorithms**: `RaftConsensusCluster`, `SimulatedNetwork`, `RaftStateMachineNode` (`FOLLOWER`, `CANDIDATE`, `LEADER`), `LogEntry`, `Packet`.
- **System Problem Solved**: Replicates deterministic key-value state machines (`kv_store`) across lossy, partitioned clusters using Raft leader election, quorum commit $\lfloor N/2 \rfloor + 1$, and asymmetric 3-vs-2 partition log reconciliation aligned with Stage 03 Branch 03.
- **Execution**:
  ```bash
  python3 -B -m unittest workspace/projects/03-distributed-consensus/test_consensus_engine.py -v
  python3 -B workspace/projects/03-distributed-consensus/benchmark.py
  ```

### Project 04: SMT DPLL(T) Decision Procedure Engine for Linear Real Arithmetic
- **Location**: [`04-smt-solver/`](04-smt-solver/) · **Tier**: `Advanced` · **Difficulty**: `Level 4` · **Hours**: `12h` · **Two-Month Subset**: `Post-Two-Month Track (Weeks 13–16)`
- **Core Algorithms**: `DPLLTSmtSolver`, `CDCLSatSolver` (Two-Watched Literals, 1-UIP Conflict Analysis), `ExactRationalSimplexLRA` (Phase-I exact rational Simplex, Bland's rule, `verify_farkas_certificate`).
- **System Problem Solved**: Combines propositional CDCL search with exact rational $\text{QF\_LRA}$ feasibility checking and Farkas dual conflict core extraction aligned with Stage 03 Branch 06.
- **Execution**:
  ```bash
  python3 -B -m unittest workspace/projects/04-smt-solver/test_smt_engine.py -v
  python3 -B workspace/projects/04-smt-solver/benchmark.py
  ```

### Project 05: Spectral Graph Partitioning, Cheeger Sweep Cuts & Semidefinite Max-Cut Relaxation Engine
- **Location**: [`05-spectral-graph-partitioner/`](05-spectral-graph-partitioner/) · **Tier**: `Advanced` · **Difficulty**: `Level 4` · **Hours**: `12h` · **Two-Month Subset**: `Post-Two-Month Track (Weeks 13–16)`
- **Core Algorithms**: `jacobi_eigensolver`, `cheeger_sweep_cut`, `spectral_k_way_partition`, `cholesky_factorization`, `goemans_williamson_max_cut`.
- **System Problem Solved**: Computes certified balanced low-conductance partitions ($\lambda_2/2 \le \phi(S^*) \le \sqrt{2\lambda_2}$) and $\ge 0.87856$-approximate Max-Cut solutions via oblique manifold SDP relaxation and hyperplane rounding.
- **Execution**:
  ```bash
  python3 -B -m unittest workspace/projects/05-spectral-graph-partitioner/test_spectral_partitioner.py -v
  python3 -B workspace/projects/05-spectral-graph-partitioner/benchmark.py
  ```

### Project 06: Quantum Stabilizer Code Syndrome Decoding & Topological Surface Code Fault-Tolerance Engine
- **Location**: [`06-quantum-error-correction/`](06-quantum-error-correction/) · **Tier**: `Research-oriented` · **Difficulty**: `Level 5` · **Hours**: `16h` · **Two-Month Subset**: `Post-Two-Month Track (Weeks 17–24)`
- **Core Algorithms**: `PauliOperator`, `StabilizerCode`, `steane_7_1_3_code`, `shor_9_1_3_code`, `ToricCodeLattice`, `ToricMinimumWeightDecoder` (MWPM), `UnionFindPeelingDecoder` ($O(n \alpha(n))$).
- **System Problem Solved**: Performs binary symplectic syndrome decoding over $\mathbb{F}_2$ for CSS block codes and Kitaev 2D Toric lattices aligned with Stage 03 Branch 04, benchmarking exact MWPM against near-linear Union-Find cluster peeling.
- **Execution**:
  ```bash
  python3 -B -m unittest workspace/projects/06-quantum-error-correction/test_stabilizer_decoder.py -v
  python3 -B workspace/projects/06-quantum-error-correction/benchmark.py
  ```

### Project 07: Randomized Numerical Linear Algebra (RandNLA) Sketching Engine
- **Location**: [`07-randnla-sketch-engine/`](07-randnla-sketch-engine/) · **Tier**: `Advanced` · **Difficulty**: `Level 4` · **Hours**: `12h` · **Two-Month Subset**: `Post-Two-Month Track (Weeks 13–16)`
- **Core Algorithms**: `CountSketchEmbedder`, `SRHTEmbedder` (Fast Walsh–Hadamard Transform), `solve_sketched_ols`, `solve_sketch_and_precondition_ols`, `randomized_svd` (Halko–Martinsson–Tropp subspace iteration).
- **System Problem Solved**: Eliminates $\Theta(m d^2)$ exact dense QR bottlenecks in overdetermined regression and large-scale SVD via $O(\mathrm{nnz}(A))$ CountSketch, SRHT embeddings, Blendenpik preconditioned CG, and power-iterated range finding.
- **Execution**:
  ```bash
  python3 -B -m unittest workspace/projects/07-randnla-sketch-engine/test_randnla_sketch_engine.py -v
  python3 -B workspace/projects/07-randnla-sketch-engine/benchmark.py
  ```

### Project 08: Worst-Case Optimal Join (WCOJ) Triangle & Cyclic Query Engine
- **Location**: [`08-wcoj-triangle-query-engine/`](08-wcoj-triangle-query-engine/) · **Tier**: `Intermediate` · **Difficulty**: `Level 3` · **Hours**: `9h` · **Two-Month Subset**: `Optional Depth Elective (Week 7 in 5h/6h mode) / Weeks 9–12`
- **Core Algorithms**: `SortedRelationTrie`, `TrieIterator` (galloping + binary `seek`), `leapfrog_init` / `leapfrog_next` / `leapfrog_seek`, `LeapfrogTrieJoin`, `compute_agm_bound`.
- **System Problem Solved**: Eliminates $\Omega(m^2)$ intermediate tuple blowup suffered by pairwise Binary Hash Joins on cyclic queries (triangles, $C_4$, adversarial stars, lollipops, 3-hub graphs) with `0` materialized intermediates and $O(m^{3/2} \log m)$ AGM-optimal scaling.
- **Execution**:
  ```bash
  python3 -B -m unittest workspace/projects/08-wcoj-triangle-query-engine/test_wcoj_triangle_query_engine.py -v
  python3 -B workspace/projects/08-wcoj-triangle-query-engine/benchmark.py
  ```

### Project 09: Multi-Pattern Aho–Corasick, Suffix Array / FM-Index & Cache-Blocked Sequence Engine
- **Location**: [`09-suffix-and-dp-sequence-engine/`](09-suffix-and-dp-sequence-engine/) · **Tier**: `Intermediate` · **Difficulty**: `Level 3` · **Hours**: `10h` · **Two-Month Subset**: `Post-Two-Month Track (Weeks 9–12)`
- **Core Algorithms**: `AhoCorasickMatcher` (failure & dictionary exit links), `SuffixArrayIndex` ($O(n \log n)$ counting-sort prefix doubling + $O(n)$ Kasai LCP), `FMIndex` (BWT + checkpointed `Occ` + sampled SA), `gotoh_affine_align`, `blocked_banded_align`, `SeedAndExtendAligner`.
- **System Problem Solved**: Combines linear-time multi-pattern scanning and compressed BWT indexing with seed-and-extend $B \times B$ cache-blocked affine-gap alignment, achieving $>60\times$ speedup and $>1{,}000\times$ peak memory reduction over full Gotoh DP at $N=3200$.
- **Execution**:
  ```bash
  python3 -B -m unittest discover -s workspace/projects/09-suffix-and-dp-sequence-engine/tests -p "test_*.py" -v
  python3 -B workspace/projects/09-suffix-and-dp-sequence-engine/benchmarks/benchmark.py
  ```

### Project 10: Equality Saturation (`egg`-Style E-Graph) & Polyhedral Affine Loop Optimizer
- **Location**: [`10-egraph-and-polyhedral-optimizer/`](10-egraph-and-polyhedral-optimizer/) · **Tier**: `Research-oriented` · **Difficulty**: `Level 5` · **Hours**: `16h` · **Two-Month Subset**: `Post-Two-Month Track (Weeks 17–24)`
- **Core Algorithms**: `EGraph` (`add_node`, `add_expr`, `union`, deferred batched `rebuild`, non-linear `e_match`, `saturate`, cycle-safe Bellman–Ford `extract_min_cost`), `PolyhedralDependenceSystem` (`find_valid_affine_schedule_simplex`, `verify_farkas_infeasibility_certificate`, `check_tilable_band`, `synthesize_skewed_tilable_band`, `simulate_tiled_execution_order`).
- **System Problem Solved**: Resolves compiler phase-ordering via congruence-closed equality saturation and synthesizes certified 1D affine schedules and unimodularly skewed $B \times B$ cache-tiling bands via exact rational Simplex and Farkas duality.
- **Execution**:
  ```bash
  python3 -B -m unittest discover -s workspace/projects/10-egraph-and-polyhedral-optimizer/tests -p "test_*.py" -v
  python3 -B workspace/projects/10-egraph-and-polyhedral-optimizer/benchmarks/benchmark.py
  ```

### Project 11: Hybrid BM25 Block-Max WAND & HNSW / Vamana Vector Similarity Engine
- **Location**: [`11-vector-ann-and-lsh-router/`](11-vector-ann-and-lsh-router/) · **Tier**: `Intermediate` · **Difficulty**: `Level 3` · **Hours**: `10h` · **Two-Month Subset**: `Optional Depth Elective (Week 7 in 5h/6h mode) / Weeks 9–12`
- **Core Algorithms**: `BM25InvertedIndex` (`search_exhaustive`, `search_block_max_wand`), `JohnsonLindenstraussProjector`, `HNSWIndex` (Malkov–Yashunin Algorithm 4 heuristic), `robust_prune` (Vamana $\alpha$-RNG), `hybrid_rrf_search`.
- **System Problem Solved**: Combines exact upper-bound block-skipping sparse lexical retrieval with sublinear HNSW vector search and Reciprocal Rank Fusion for hybrid search pipelines (complementing Branch 21's `E2LSH` in `ir_and_vector_search.py`).
- **Execution**:
  ```bash
  python3 -B -m unittest discover -s workspace/projects/11-vector-ann-and-lsh-router/tests -p "test_*.py" -v
  python3 -B workspace/projects/11-vector-ann-and-lsh-router/benchmarks/benchmark.py
  ```

---

## 4. Verification & Continuous Integration Suite

All eleven projects and their Mission 16 catalog/metadata invariants are verified automatically:

```bash
# Run the master practical project test suite (Projects 01–11: 53 tests)
python3 -B workspace/projects/test_all_projects.py -v

# Run Mission 16 project catalog, metadata, and academic contacts suite
python3 -B -m unittest tests/test_m16_projects_and_contacts.py -v

# Run the master unified algorithm test suite
python3 -B -m unittest tests/test_all_algorithms.py

# Run repository structural and link validation
python3 -B scripts/validate_structure.py
```
