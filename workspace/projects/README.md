# Theory of Algorithms: Integrative Practical Projects & Portfolio Capstones (`workspace/projects/`)

**Repository**: `theory-of-algorithms`  
**Authority**: Governed by AGENTS.md Rules 3, 4, 9, 10 & integrative-project-design Protocol  
**Language Standard**: Pure Python 3 standard library only (zero external third-party dependencies)  
**Last Updated**: November 20, 2026  

---

## 1. Architectural Philosophy & Capstone Objectives

The Theory of Algorithms curriculum maintains an uncompromising commitment: **every major mathematical abstraction must connect to verified, production-grade systems reality.** 

In compliance with AGENTS.md Rules 9 and 10, the practical project suite in `workspace/projects/` provides eleven production-grade capstone implementations. Each project bridges theoretical computer science paradigms with real-world infrastructure systems deployed at scale by major global technology organizations.

All capstones are designed according to four strict engineering criteria:
1. **Zero External Dependencies**: Built 100% with the standard Python 3 library (`math`, `random`, `collections`, `heapq`, `fractions`, `array`, `bisect`, `dataclasses`, `unittest`, `time`, `tracemalloc`), requiring no external installations (`pip`).
2. **Verified Mathematical Guarantees**: Every engine guarantees and certifies its theoretical bounds (e.g., $1.6\%$ cardinality error in HyperLogLog, $1 - 1/e$ competitive ratio in budget pacing, Raft safety invariants under network partitions, exact rational Farkas certificates in SMT, Cheeger conductance bounds $\phi \le \sqrt{2\lambda_2}$, Steane $[[7,1,3]]$ error correction, $(1+\varepsilon)$ OSE/Eckart–Young low-rank bounds in RandNLA, $O(m^{3/2} \log m)$ AGM-optimal join execution with zero materialized intermediates, $O(n \log n)$ Suffix Array / Kasai $O(n)$ LCP / cache-blocked Gotoh DP, Nelson–Oppen E-Graph congruence closure & exact Simplex polyhedral loop scheduling, and exact Block-Max WAND pruning + sublinear HNSW vector search).
3. **Rigorous Automated Unit Testing**: Accompanied by self-contained unit tests passing cleanly via `python3 -m unittest` and unified into the master suite `workspace/projects/test_all_projects.py`.
4. **Empirical Benchmarking Harnesses**: Includes reproducible performance benchmark scripts evaluating throughput, asymptotic scaling convergence (`Time / f(N)`), and peak memory footprint (`tracemalloc`) against documented production SLAs.

---

## 2. Master Portfolio Matrix of Capstones

| ID | Directory | Theoretical Paradigms | Industrial Systems Lineage | Production SLA / Benchmark Target | Target Engineering Role |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **01** | [`01-stream-telemetry/`](01-stream-telemetry/) | Streaming Sketches, HyperLogLog ($p=12$), Count-Min Sketch, Top-$K$ Heavy Hitters | Cloudflare Pingora Edge Proxy, Databricks Spark Streaming, Redis Streams | Sub-microsecond insertion ($<1\,\mu\text{s}$), $<2\%$ cardinality error, guaranteed zero-underestimate | Cache & Edge Systems Engineer |
| **02** | [`02-dispatch-pacing/`](02-dispatch-pacing/) | Minimum-Weight Bipartite Matching (Hungarian), Primal-Dual LP, Online Budget Pacing | Uber Batch Dispatch Engine, Google / Meta Ad Auction Budget Pacing | $<5\,\text{ms}$ cohort matching for $50 \times 50$ matrix, $1 - 1/e \approx 0.632$ competitive spend pacing | Marketplace Algorithmic Engineer |
| **03** | [`03-distributed-consensus/`](03-distributed-consensus/) | Raft Protocol, State Machine Replication, Vector Clocks, Asynchronous Lossy Network Simulation | Kubernetes etcd, CockroachDB Multi-Raft, HashiCorp Consul | 100% election safety, zero split-brain in 3-vs-2 network partitions, automatic log reconciliation | Distributed Systems Architect |
| **04** | [`04-smt-solver/`](04-smt-solver/) | SMT DPLL(T), CDCL Propositional SAT (2WL, 1UIP), Exact Rational Simplex (Bland's Rule, Farkas Certificates) | Microsoft Z3 Theorem Prover, AWS Automated Reasoning Group (Zelkova), Airbus Astrée | Exact rational arithmetic (`fractions.Fraction`), Farkas refutation certificate generation, $T$-conflict learning | Formal Verification Engineer |
| **05** | [`05-spectral-graph-partitioner/`](05-spectral-graph-partitioner/) | Spectral Graph Theory, Fiedler Vector, Cheeger Sweep Cuts, Courant-Fischer Min-Max, Cyclic Jacobi, Goemans-Williamson SDP | Cadence Innovus / Synopsys IC Compiler II (VLSI), METIS, Google Maps CRP | Machine-precision orthogonality ($<10^{-12}$), Cheeger certified conductance $\phi(S^*) \le \sqrt{2\lambda_2}$, Goemans-Williamson ratio $\ge 0.87856$ | Scientific Computing & EDA Engineer |
| **06** | [`06-quantum-error-correction/`](06-quantum-error-correction/) | Gottesman Stabilizer Formalism, Symplectic Geometry over $\mathbb{F}_2$, Steane $[[7,1,3]]$, Shor $[[9,1,3]]$, Kitaev Toric Code, MWPM & Union-Find | Google Quantum AI (Willow / Sycamore), IBM Quantum (Heron / Gross Code), Riverlane Deltaflow QEC | $100\%$ single-qubit error correction on Steane/Shor codes, Toric code homology preservation, $O(N \alpha(N))$ Union-Find vs. $O(N^3)$ MWPM | Quantum Systems Software Engineer |
| **07** | [`07-randnla-sketch-engine/`](07-randnla-sketch-engine/) | Clarkson–Woodruff CountSketch ($O(\mathrm{nnz}(A))$), Subsampled Randomized Hadamard Transform (FWHT), Blendenpik/LSRN Sketch-and-Precondition CG, Halko–Martinsson–Tropp Randomized SVD | Scikit-learn `randomized_svd`, Apache Spark MLlib, Meta `fbpca`, RandBLAS / RandLAPACK | Exact input-sparsity embedding, $\le 1.04\times$ Sketch-and-Solve residual, machine-precision Preconditioned OLS, Eckart–Young certified rank-$k$ SVD ($q=2$) | Numerical Linear Algebra & ML Systems Engineer |
| **08** | [`08-wcoj-triangle-query-engine/`](08-wcoj-triangle-query-engine/) | Veldhuizen Leapfrog Triejoin (`leapfrog_init`/`next`/`seek`), Sorted Prefix Tries, Atserias–Grohe–Marx (AGM) Fractional Edge Cover LP, Galloping Intersection | LogicBlox, TU Munich Umbra, Graphflow / Kùzu Graph DB, Free Join | $0$ intermediate tuples materialized & $O(1)$ extra query RAM vs. $\Omega(m^2)$ binary hash blowup ($168{,}460$ tuples / $13.3\,\text{MB}$ on lollipop $k=400$), $O(m^{3/2} \log m)$ AGM-optimal scaling | Database Query Engine & Graph Systems Engineer |
| **09** | [`09-suffix-and-dp-sequence-engine/`](09-suffix-and-dp-sequence-engine/) | Aho–Corasick Dictionary Automaton, Prefix-Doubling Suffix Array, Kasai $O(n)$ LCP, BWT/FM-Index Backward Search, Cache-Blocked Banded Gotoh Affine-Gap DP | Broad Institute `BWA-MEM2` / `Minimap2`, Rust `ripgrep` (`aho-corasick`), Cloudflare WAF / Suricata IDS | $O(n + \sum |P_i| + z)$ multi-pattern scan, $O(n)$ Kasai LCP, monotonic FM-Index memory compression, $>60\times$ Seed-and-Extend speedup & $>1000\times$ memory reduction vs. full Gotoh DP | Genomics & High-Performance Text Indexing Engineer |
| **10** | [`10-egraph-and-polyhedral-optimizer/`](10-egraph-and-polyhedral-optimizer/) | Nelson–Oppen Congruence Closure, `egg` Deferred Batched Rebuilding, Equality Saturation, Exact Rational Simplex Polyhedral Loop Scheduling & Unimodular Tiling | Bytecode Alliance `Cranelift` (`aegraph`/`ISLE`), UW `egg` / `Tensat`, LLVM `Polly` / `MLIR Affine` / `Pluto` | Phase-ordering resolution (`(x*2)/2 -> x`), cycle-safe Bellman–Ford AST extraction, exact Simplex affine schedules $\vec{c} \cdot \vec{d}_r \ge 1$ & Farkas cycle certificates | Compiler Middle-End & ML Graph Optimization Engineer |
| **11** | [`11-vector-ann-and-lsh-router/`](11-vector-ann-and-lsh-router/) | Okapi BM25 Block-Max WAND Dynamic Pruning, Johnson–Lindenstrauss Random Projection, HNSW Multi-Layer Proximity Graph, Vamana `RobustPrune`, Hybrid RRF | Apache Lucene 9+ / Elasticsearch, Microsoft `DiskANN` (Azure AI Search), Qdrant / Weaviate / Milvus | Exact zero-loss Block-Max WAND top-$k$ retrieval with block skipping, Recall@10 $\ge 0.90$ on clustered Gaussians in sublinear $O(\log N)$ distance ops | Search Infrastructure & Vector Database Engineer |

---

## 3. Capstone Architectural Deep Dives

### Project 01: Sublinear Streaming Telemetry & Heavy-Hitter Defense Engine
- **Location**: [`01-stream-telemetry/`](01-stream-telemetry/)
- **Core Algorithms**: `HyperLogLog(p=12)`, `CountMinSketch(epsilon=0.01, delta=0.01)`, `TopKHeavyHitters(k=3)`.
- **System Problem Solved**: Modern edge networks process tens of millions of HTTP requests per second. Tracking exact per-IP connection counts using hash tables consumes unbounded $O(N)$ RAM and causes severe garbage collection latency spikes. This engine compresses high-volume telemetry into fixed-size sketches to detect volumetric DDoS attacks and heavy-hitter IP addresses in sub-microsecond time.
- **Execution**:
  ```bash
  python3 -m unittest workspace/projects/01-stream-telemetry/test_stream_telemetry.py
  python3 workspace/projects/01-stream-telemetry/benchmark.py
  ```

### Project 02: Real-Time Bipartite Batch Dispatch & Dual-Pacing Marketplace Engine
- **Location**: [`02-dispatch-pacing/`](02-dispatch-pacing/)
- **Core Algorithms**: `BipartiteMinCostMatcher` (Hungarian $O(V^3)$), `DualBudgetPacer` ($\psi(s) = 1 - e^{s-1}$ Mehta et al. pacing), `BatchDispatchEngine`.
- **System Problem Solved**: Overcomes the "myopic greedy dispatch dilemma" in two-sided ride-hailing and advertising marketplaces. Accumulating riders and drivers into discrete 2–5 second spatio-temporal cohorts enables global welfare-maximizing bipartite assignment, while primal-dual shadow pricing smooths budget consumption over campaign horizons.
- **Execution**:
  ```bash
  python3 -m unittest workspace/projects/02-dispatch-pacing/test_dispatch_pacing.py
  python3 workspace/projects/02-dispatch-pacing/benchmark.py
  ```

### Project 03: Fault-Tolerant Distributed Consensus & State Machine Replication Engine
- **Location**: [`03-distributed-consensus/`](03-distributed-consensus/)
- **Core Algorithms**: `RaftConsensusCluster`, `SimulatedLossyNetwork`, `RaftNode` (`FOLLOWER`, `CANDIDATE`, `LEADER`), `ReplicatedKVStore`.
- **System Problem Solved**: Replicates mission-critical state machines across distributed cloud nodes despite arbitrary network delays, packet loss, and server crashes. Formally implements randomized leader election timers, log replication, and partition healing that reconciles divergent follower logs after asymmetric 3-vs-2 network partitions.
- **Execution**:
  ```bash
  python3 -m unittest workspace/projects/03-distributed-consensus/test_consensus_engine.py
  python3 workspace/projects/03-distributed-consensus/benchmark.py
  ```

### Project 04: SMT DPLL(T) Decision Procedure Engine for Linear Real Arithmetic
- **Location**: [`04-smt-solver/`](04-smt-solver/)
- **Core Algorithms**: `DPLLTSmtSolver`, `CDCLSatSolver` (Two-Watched Literals, 1UIP Conflict Analysis), `ExactRationalSimplexLRA` (Phase-I exact rational Simplex, Bland's pivot rule, `verify_farkas_certificate`).
- **System Problem Solved**: Powers automated formal verification of safety-critical cloud IAM policies and aerospace avionics code. Combines boolean satisfiability reasoning with linear inequality theories ($\text{QF\_LRA}$) and exact Farkas dual conflict core extraction without floating-point error drift.
- **Execution**:
  ```bash
  python3 -m unittest workspace/projects/04-smt-solver/test_smt_engine.py
  python3 workspace/projects/04-smt-solver/benchmark.py
  ```

### Project 05: Spectral Graph Partitioning, Cheeger Sweep Cuts & Semidefinite Max-Cut Relaxation Engine
- **Location**: [`05-spectral-graph-partitioner/`](05-spectral-graph-partitioner/)
- **Core Algorithms**: `jacobi_eigensolver`, `cheeger_sweep_cut`, `spectral_k_means_clustering`, `goemans_williamson_max_cut`.
- **System Problem Solved**: Solves NP-hard graph partitioning and sparsest cut problems essential to VLSI chip floorplanning, parallel finite-element mesh distribution, and road network routing (Google Maps CRP). Delivers mathematically certified Cheeger conductance bounds and Goemans-Williamson $\ge 0.87856$ approximation ratios.
- **Execution**:
  ```bash
  python3 -m unittest workspace/projects/05-spectral-graph-partitioner/test_spectral_partitioner.py
  python3 workspace/projects/05-spectral-graph-partitioner/benchmark.py
  ```

### Project 06: Quantum Stabilizer Code Syndrome Decoding & Topological Surface Code Fault-Tolerance Engine
- **Location**: [`06-quantum-error-correction/`](06-quantum-error-correction/)
- **Core Algorithms**: `PauliOperator`, `StabilizerCode`, `ToricCodeLattice`, `ToricMinimumWeightDecoder` (MWPM), `UnionFindPeelingDecoder` ($O(N \alpha(N))$).
- **System Problem Solved**: Implements the fault-tolerance decoding layer for utility-scale quantum computation. Extracts discrete multi-qubit error syndromes via symplectic geometry without collapsing superpositions, comparing exact graph matching with real-time Union-Find cluster growth decoders designed for cryogenic FPGA/ASIC execution.
- **Execution**:
  ```bash
  python3 -m unittest workspace/projects/06-quantum-error-correction/test_stabilizer_decoder.py
  python3 workspace/projects/06-quantum-error-correction/benchmark.py
  ```

### Project 07: Randomized Numerical Linear Algebra (RandNLA) Sketching Engine
- **Location**: [`07-randnla-sketch-engine/`](07-randnla-sketch-engine/)
- **Core Algorithms**: `CountSketchEmbedder`, `SRHTEmbedder` (in-place Fast Walsh–Hadamard Transform), `solve_sketched_ols`, `solve_sketch_and_precondition_ols`, `randomized_svd` (Halko–Martinsson–Tropp subspace iteration).
- **System Problem Solved**: Eliminates $O(md^2)$ exact dense QR bottlenecks in overdetermined regression and large-scale PCA/SVD via CountSketch input-sparsity embeddings, SRHT structured orthogonal mixing, Blendenpik/LSRN right-preconditioned Conjugate Gradient, and power-iterated range finders verified against exact Householder QR and Cyclic Jacobi Eckart–Young bounds.
- **Execution**:
  ```bash
  python3 -m unittest workspace/projects/07-randnla-sketch-engine/test_randnla_sketch_engine.py
  python3 workspace/projects/07-randnla-sketch-engine/benchmark.py
  ```

### Project 08: Worst-Case Optimal Join (WCOJ) Triangle & Cyclic Query Engine
- **Location**: [`08-wcoj-triangle-query-engine/`](08-wcoj-triangle-query-engine/)
- **Core Algorithms**: `SortedRelationTrie`, `TrieIterator` (galloping + binary search `seek`), `leapfrog_init` / `leapfrog_next` / `leapfrog_seek`, `LeapfrogTrieJoin`, `compute_agm_bound`.
- **System Problem Solved**: Eliminates the $\Omega(m^2)$ intermediate tuple blowup suffered by pairwise Binary Hash Joins on cyclic queries (triangles, 4-cycles, adversarial stars, lollipop graphs, symmetric 3-hub graphs) by intersecting sorted prefix tries attribute-at-a-time with $0$ materialized intermediates, $O(1)$ extra query RAM, and $O(m^{3/2} \log m)$ AGM-optimal work.
- **Execution**:
  ```bash
  python3 -m unittest workspace/projects/08-wcoj-triangle-query-engine/test_wcoj_triangle_query_engine.py
  python3 workspace/projects/08-wcoj-triangle-query-engine/benchmark.py
  ```

### Project 09: Multi-Pattern Aho–Corasick, Suffix Array / FM-Index & Cache-Blocked Sequence Engine
- **Location**: [`09-suffix-and-dp-sequence-engine/`](09-suffix-and-dp-sequence-engine/)
- **Core Algorithms**: `AhoCorasickMatcher` (trie + failure & dictionary exit links), `SuffixArrayIndex` ($O(n \log n)$ counting-sort prefix doubling + $O(n)$ Kasai LCP), `FMIndex` (BWT + checkpointed `Occ` + text-position sampled SA), `gotoh_affine_align`, `blocked_banded_align` ($B \times B$ cache-tiled banded Gotoh DP), `SeedAndExtendAligner`.
- **System Problem Solved**: Combines linear-time multi-pattern scanning and compressed Burrows–Wheeler full-text indexing with seed-and-extend cache-blocked affine-gap alignment, achieving $>60\times$ speedup and $>1000\times$ memory reduction over full quadratic Gotoh dynamic programming.
- **Execution**:
  ```bash
  python3 -B -m unittest discover -s workspace/projects/09-suffix-and-dp-sequence-engine/tests -p "test_*.py" -v
  python3 -B workspace/projects/09-suffix-and-dp-sequence-engine/benchmarks/benchmark.py
  ```

### Project 10: Equality Saturation (`egg`-Style E-Graph) & Polyhedral Affine Loop Optimizer
- **Location**: [`10-egraph-and-polyhedral-optimizer/`](10-egraph-and-polyhedral-optimizer/)
- **Core Algorithms**: `EGraph` (`add_node`, `add_expr`, `union`, deferred batched `rebuild`, non-linear `e_match`, `saturate`, cycle-safe Bellman–Ford `extract_min_cost`), `PolyhedralDependenceSystem` (`find_valid_affine_schedule_simplex`, `verify_farkas_infeasibility_certificate`, `check_tilable_band`, `synthesize_skewed_tilable_band`, `simulate_tiled_execution_order`).
- **System Problem Solved**: Resolves the compiler phase-ordering dilemma by exploring all equivalent algebraic rewrites simultaneously in a congruence-closed E-Graph, and synthesizes mathematically certified 1D affine schedules and skewed $B \times B$ cache-tiling hyperplanes via exact rational Simplex and Farkas duality.
- **Execution**:
  ```bash
  python3 -B -m unittest discover -s workspace/projects/10-egraph-and-polyhedral-optimizer/tests -p "test_*.py" -v
  python3 -B workspace/projects/10-egraph-and-polyhedral-optimizer/benchmarks/benchmark.py
  ```

### Project 11: Hybrid BM25 Block-Max WAND & HNSW / Vamana Vector Similarity Engine
- **Location**: [`11-vector-ann-and-lsh-router/`](11-vector-ann-and-lsh-router/)
- **Core Algorithms**: `BM25InvertedIndex` (`search_exhaustive`, `search_block_max_wand`), `JohnsonLindenstraussProjector`, `HNSWIndex` (Malkov–Yashunin Algorithm 4 diversity heuristic), `robust_prune` (Vamana $\alpha$-RNG pruning), `hybrid_rrf_search` (Reciprocal Rank Fusion).
- **System Problem Solved**: Combines exact upper-bound block-skipping sparse lexical retrieval with sublinear hierarchical navigable small-world vector search and Reciprocal Rank Fusion for low-latency hybrid search and RAG pipelines.
- **Execution**:
  ```bash
  python3 -B -m unittest discover -s workspace/projects/11-vector-ann-and-lsh-router/tests -p "test_*.py" -v
  python3 -B workspace/projects/11-vector-ann-and-lsh-router/benchmarks/benchmark.py
  ```

---

## 4. Verification & Continuous Integration Suite

All eleven projects are verified as part of the repository's continuous integration battery:

```bash
# Run the master practical project test suite (Projects 01–11)
python3 -B workspace/projects/test_all_projects.py -v

# Alternative unittest discovery entrypoint across all capstones
python3 -B -m unittest discover -s workspace/projects -p "test_*.py" -v

# Run the master unified algorithm test suite
python3 -B -m unittest tests/test_all_algorithms.py

# Run repository structural and link validation
python3 -B scripts/validate_structure.py
```
