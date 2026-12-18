# Canonical Multi-Level Integrative Projects Catalog (`docs/projects-catalog.md`)

**Mission**: Mission 16 (R8 Multi-Level Integrative Projects & Two-Month Roadmap Subset)  
**Authority**: [`AGENTS.md`](../AGENTS.md) Rules 3, 4, 8, 9, 10 & [`.agents/skills/integrative-project-design/SKILL.md`](../.agents/skills/integrative-project-design/SKILL.md)  
**Total Portfolio**: **11 Capstones** (`Level 2`–`Level 5` strictly) · **117 Estimated Hours** · Pure Python 3.10+ Standard Library  
**Two-Month Core Subset**: **3 Projects (`01`, `02`, `03`) = 20 Hours** (`8.9%` of the default 224-hour 8-week schedule)  
**Last Updated**: November 26, 2026  

---

## 1. Complete 11-Project Multi-Level Catalog

| ID | Directory | Title | Tier | Difficulty | Est. Hours | Core Paradigms & Branches | Two-Month Fit | Target Weeks | Primary Verification Command | Benchmark Command |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- | :---: | :--- | :--- |
| **01** | [`01-stream-telemetry`](../workspace/projects/01-stream-telemetry/README.md) | Sublinear Streaming Telemetry & Heavy-Hitter Defense Engine | `Foundational` | `Level 2` | `6` | `01-rand`, `02-streaming` (HyperLogLog, Count-Min Sketch, Top-$K$ Heap) | `mandatory_core` | Week 4 | `python3 -B -m unittest workspace/projects/01-stream-telemetry/test_stream_telemetry.py -v` | `python3 -B workspace/projects/01-stream-telemetry/benchmark.py` |
| **02** | [`02-dispatch-pacing`](../workspace/projects/02-dispatch-pacing/README.md) | Real-Time Bipartite Batch Dispatch & Dual-Pacing Marketplace Engine | `Foundational` | `Level 2` | `6` | `01-flows`, `01-lp`, `02-online` (Hungarian Matching, Mehta Dual Pacing) | `mandatory_core` | Week 5 | `python3 -B -m unittest workspace/projects/02-dispatch-pacing/test_dispatch_pacing.py -v` | `python3 -B workspace/projects/02-dispatch-pacing/benchmark.py` |
| **03** | [`03-distributed-consensus`](../workspace/projects/03-distributed-consensus/README.md) | Fault-Tolerant Distributed Consensus & State Machine Replication Engine | `Intermediate` | `Level 3` | `8` | `00-graphs`, `01-flows`, `03-distrib` (Branch 03: Raft Consensus & Partitions) | `mandatory_core` (`recommended_depth` in `3h/day`) | Week 6 | `python3 -B -m unittest workspace/projects/03-distributed-consensus/test_consensus_engine.py -v` | `python3 -B workspace/projects/03-distributed-consensus/benchmark.py` |
| **04** | [`04-smt-solver`](../workspace/projects/04-smt-solver/README.md) | SMT DPLL(T) Decision Procedure Engine for Linear Real Arithmetic | `Advanced` | `Level 4` | `12` | `01-bt`, `01-lp`, `03-verif` (Branch 06: CDCL + Rational Simplex + Farkas) | `post_two_month` | Weeks 13–16 | `python3 -B -m unittest workspace/projects/04-smt-solver/test_smt_engine.py -v` | `python3 -B workspace/projects/04-smt-solver/benchmark.py` |
| **05** | [`05-spectral-graph-partitioner`](../workspace/projects/05-spectral-graph-partitioner/README.md) | Spectral Graph Partitioning, Cheeger Sweep Cuts & Semidefinite Max-Cut Engine | `Advanced` | `Level 4` | `12` | `01-approx`, `02-sdp-sos`, `03-opt` (Branch 05: Jacobi, Cheeger, GW SDP) | `post_two_month` | Weeks 13–16 | `python3 -B -m unittest workspace/projects/05-spectral-graph-partitioner/test_spectral_partitioner.py -v` | `python3 -B workspace/projects/05-spectral-graph-partitioner/benchmark.py` |
| **06** | [`06-quantum-error-correction`](../workspace/projects/06-quantum-error-correction/README.md) | Quantum Stabilizer Code Syndrome Decoding & Topological Surface Code Engine | `Research-oriented` | `Level 5` | `16` | `01-flows`, `03-quantum`, `03-info` (Branch 04/08: Symplectic, Toric MWPM & UF) | `post_two_month` | Weeks 17–24 | `python3 -B -m unittest workspace/projects/06-quantum-error-correction/test_stabilizer_decoder.py -v` | `python3 -B workspace/projects/06-quantum-error-correction/benchmark.py` |
| **07** | [`07-randnla-sketch-engine`](../workspace/projects/07-randnla-sketch-engine/README.md) | Randomized Numerical Linear Algebra (RandNLA) Sketching Engine | `Advanced` | `Level 4` | `12` | `01-rand`, `02-streaming`, `03-rnla` (Branch 15: CountSketch, SRHT, PCG, RSVD) | `post_two_month` | Weeks 13–16 | `python3 -B -m unittest workspace/projects/07-randnla-sketch-engine/test_randnla_sketch_engine.py -v` | `python3 -B workspace/projects/07-randnla-sketch-engine/benchmark.py` |
| **08** | [`08-wcoj-triangle-query-engine`](../workspace/projects/08-wcoj-triangle-query-engine/README.md) | Worst-Case Optimal Join (WCOJ) Triangle & Cyclic Query Engine | `Intermediate` | `Level 3` | `9` | `01-dyc`, `01-lp`, `03-dbtheory` (Branch 16: Leapfrog Triejoin & AGM LP) | `week7_elective` (5h/6h) / `post_two_month` | Week 7 or 9–12 | `python3 -B -m unittest workspace/projects/08-wcoj-triangle-query-engine/test_wcoj_triangle_query_engine.py -v` | `python3 -B workspace/projects/08-wcoj-triangle-query-engine/benchmark.py` |
| **09** | [`09-suffix-and-dp-sequence-engine`](../workspace/projects/09-suffix-and-dp-sequence-engine/README.md) | Multi-Pattern Aho–Corasick, Suffix Array / FM-Index & Cache-Blocked Sequence Engine | `Intermediate` | `Level 3` | `10` | `01-dp`, `03-strings` (25), `03-compbio` (18), `03-parallel` (24) | `post_two_month` | Weeks 9–12 | `python3 -B -m unittest discover -s workspace/projects/09-suffix-and-dp-sequence-engine/tests -p "test_*.py" -v` | `python3 -B workspace/projects/09-suffix-and-dp-sequence-engine/benchmarks/benchmark.py` |
| **10** | [`10-egraph-and-polyhedral-optimizer`](../workspace/projects/10-egraph-and-polyhedral-optimizer/README.md) | Equality Saturation (`egg`-Style E-Graph) & Polyhedral Affine Loop Optimizer | `Research-oriented` | `Level 5` | `16` | `00-ds`, `01-lp`, `03-verif` (06), `03-compilers` (Branch 20) | `post_two_month` | Weeks 17–24 | `python3 -B -m unittest discover -s workspace/projects/10-egraph-and-polyhedral-optimizer/tests -p "test_*.py" -v` | `python3 -B workspace/projects/10-egraph-and-polyhedral-optimizer/benchmarks/benchmark.py` |
| **11** | [`11-vector-ann-and-lsh-router`](../workspace/projects/11-vector-ann-and-lsh-router/README.md) | Hybrid BM25 Block-Max WAND & HNSW / Vamana Vector Similarity Engine | `Intermediate` | `Level 3` | `10` | `00-ds`, `01-rand`, `02-embeddings`, `03-ir` (Branch 21) | `week7_elective` (5h/6h) / `post_two_month` | Week 7 or 9–12 | `python3 -B -m unittest discover -s workspace/projects/11-vector-ann-and-lsh-router/tests -p "test_*.py" -v` | `python3 -B workspace/projects/11-vector-ann-and-lsh-router/benchmarks/benchmark.py` |

---

## 2. Multi-Level Tier Distribution Summary

In strict accordance with [`AGENTS.md`](../AGENTS.md) Rule 8 and [`docs/study-methodology.md`](study-methodology.md), practical projects span **internal educational difficulty Levels 2–5** only (unresolved frontier open problems reside exclusively in `04-research-frontier/`).

| Project Tier | Internal Difficulty | Project IDs | Count | Total Hours | Pedagogical & Architectural Scope |
| :--- | :---: | :--- | :---: | :---: | :--- |
| **`Foundational`** | `Level 2` | `01`, `02` | `2` | `12h` | Synthesizes 2–3 Stage 01/02 paradigms with direct invariant checks and sub-200 LOC core engines. |
| **`Intermediate`** | `Level 3` | `03`, `08`, `09`, `11` | `4` | `37h` | Integrates Stage 00–02 primitives with a concrete Stage 03 systems branch (`03-distrib`, `03-dbtheory`, `03-strings`/`18`/`24`, `03-ir`). |
| **`Advanced`** | `Level 4` | `04`, `05`, `07` | `3` | `36h` | Demands exact algebraic/numerical rigor, dual certificates (`Farkas`, `Cheeger`, `GW SDP`), or preconditioned numerical linear algebra (`Blendenpik`/`HMT11`). |
| **`Research-oriented`** | `Level 5` | `06`, `10` | `2` | `32h` | Replicates frontier paper architectures ($\mathbb{F}_2$ symplectic homology + Union-Find QEC peeling; Nelson–Oppen `egg` congruence closure + Simplex/Farkas polyhedral tiling). |
| **Total** | **`Level 2–5`** | **`01`–`11`** | **`11`** | **`117h`** | Complete zero-dependency Python 3.10+ portfolio |

---

## 3. Two-Month Roadmap Subset Contract (8 Weeks / 56 Days)

This section specifies the exact project interface consumed by **View B (`data/two-month-roadmap.json`)** so learners complete authentic hands-on synthesis without displacing core proof reconstruction, spaced repetition, and weekly assessments.

### 3.1 Default `4h/day` Schedule (`224h` Gross Budget) — **20-Hour Core Subset**

1. **`01-stream-telemetry`** (`Foundational`, `Level 2`, `6h`) — **Week 4** (Days 24–28; prerequisites: `01-rand`, `02-streaming`).
   - Focus: HyperLogLog $1.04/\sqrt{m}$ standard error ($p=12$), Count-Min Sketch deterministic non-underestimation + conservative update, Top-$K$ heap maintenance.
2. **`02-dispatch-pacing`** (`Foundational`, `Level 2`, `6h`) — **Week 5** (Days 31–35; prerequisites: `01-flows`, `01-lp`, `02-online`).
   - Focus: $O(V^3)$ Hungarian minimum-weight bipartite assignment and Mehta et al. $\psi(s) = 1 - e^{s-1}$ dual pacing ($1 - 1/e$ competitive ratio).
3. **`03-distributed-consensus`** (`Intermediate`, `Level 3`, `8h`) — **Week 6** (Days 38–42; prerequisites: `00-graphs`, `01-flows`, `03-distrib`).
   - Focus: Raft leader election, quorum commit $\lfloor N/2 \rfloor + 1$, asymmetric 3-vs-2 network partition healing, and 5 formal safety invariants.

### 3.2 Workload Adaptation & Week-7 Electives (`3h` / `4h` / `5h` / `6h` Modes)

| Daily Scenario | 8-Week Budget | `mandatory_core` Projects | `recommended_depth` / `optional_advanced` | Total Project Hours | Budget Share |
| :--- | :---: | :--- | :--- | :---: | :---: |
| **`3h/day` (Catch-Up)** | `168h` | `01-stream-telemetry` (`6h`), `02-dispatch-pacing` (`6h`) | `03-distributed-consensus` (`8h` — `recommended_depth`, or Week 9 bridge) | `12h` core (`20h` w/ depth) | `7.1%` (`11.9%`) |
| **`4h/day` (Recommended Default)** | `224h` | `01` (`6h`), `02` (`6h`), `03` (`8h`) | Week-7 electives deferred to Weeks 9–12 | **`20h`** | **`8.9%`** |
| **`5h/day` (Intensive)** | `280h` | `01` (`6h`), `02` (`6h`), `03` (`8h`) | **Choose 1 Week-7 Intermediate Elective**: `08` (`9h`) OR `11` (`10h`) | `29h` or `30h` | `10.4%–10.7%` |
| **`6h/day` (Full Immersion)** | `336h` | `01` (`6h`), `02` (`6h`), `03` (`8h`) | **Choose 1 Week-7 Intermediate Elective**: `08` (`9h`) OR `11` (`10h`) (`optional_advanced` reading for the second) | `29h` or `30h` | `8.6%–8.9%` |

### 3.3 Post-Two-Month Continuation Sequence (Weeks 9–24)

1. **Phase 1 — Intermediate Consolidation (Weeks 9–12)**: Complete remaining Intermediate capstones from `{08-wcoj-triangle-query-engine, 09-suffix-and-dp-sequence-engine, 11-vector-ann-and-lsh-router}` (`19h–29h`).
2. **Phase 2 — Advanced Algebraic & Numerical Synthesis (Weeks 13–16)**: Complete `04-smt-solver` (`12h`), `05-spectral-graph-partitioner` (`12h`), and `07-randnla-sketch-engine` (`12h`) (`36h`).
3. **Phase 3 — Research-Oriented Frontier Replications (Weeks 17–24)**: Complete `06-quantum-error-correction` (`16h`) and `10-egraph-and-polyhedral-optimizer` (`16h`) (`32h`).

---

## 4. Standardized Testing & 100-Point Evaluation Contract

Every project in `workspace/projects/01..11` enforces a uniform 4-tier testing standard (`Smoke / Minimal`, `Differential / Oracle Baseline`, `Boundary & Pathological`, `Structural Invariants`) and a **100-point mastery rubric**:

| Rubric Component | Weight | Verification Standard |
| :--- | :---: | :--- |
| **Correctness & Invariants** | `35 pts` | All `unittest` assertions pass (`100%` test pass rate mandatory) and structural invariants hold across randomized and adversarial inputs. |
| **Asymptotic & Empirical Scaling** | `25 pts` | Standalone `benchmark.py` / `benchmarks/benchmark.py` exits `0` and confirms theoretical time/memory ratios (`Time / f(N)`, `tracemalloc` Peak KB). |
| **Mathematical Documentation & Proofs** | `20 pts` | Complete definitions, complexity derivations, theorem assumptions, and brief trade-off note contrasting theoretical model vs. production systems. |
| **Edge Cases & Code Quality** | `20 pts` | Pure Python 3.10+ standard library only, full type hints, deterministic seeds, and robust empty/degenerate input handling. |
| **Pass Threshold** | **`>= 80 / 100`** | Zero failing tests required. |

---

## 5. Machine-Readable Catalog (`JSON`)

```json
{
  "schema_version": "1.0.0",
  "mission": "Mission 16 (R8)",
  "generated_date": "2026-11-26",
  "total_projects": 11,
  "total_hours": 117,
  "core_two_month_hours": 20,
  "core_two_month_ids": [
    "01-stream-telemetry",
    "02-dispatch-pacing",
    "03-distributed-consensus"
  ],
  "week7_elective_ids": [
    "08-wcoj-triangle-query-engine",
    "11-vector-ann-and-lsh-router"
  ],
  "tier_summary": {
    "Foundational": {"count": 2, "hours": 12, "projects": ["01-stream-telemetry", "02-dispatch-pacing"]},
    "Intermediate": {"count": 4, "hours": 37, "projects": ["03-distributed-consensus", "08-wcoj-triangle-query-engine", "09-suffix-and-dp-sequence-engine", "11-vector-ann-and-lsh-router"]},
    "Advanced": {"count": 3, "hours": 36, "projects": ["04-smt-solver", "05-spectral-graph-partitioner", "07-randnla-sketch-engine"]},
    "Research-oriented": {"count": 2, "hours": 32, "projects": ["06-quantum-error-correction", "10-egraph-and-polyhedral-optimizer"]}
  },
  "workload_scenarios": {
    "3h": {
      "budget_hours": 168,
      "mandatory_core": ["01-stream-telemetry", "02-dispatch-pacing"],
      "recommended_depth": ["03-distributed-consensus"],
      "optional_advanced": [],
      "core_hours": 12,
      "with_depth_hours": 20
    },
    "4h": {
      "budget_hours": 224,
      "mandatory_core": ["01-stream-telemetry", "02-dispatch-pacing", "03-distributed-consensus"],
      "recommended_depth": [],
      "optional_advanced": ["08-wcoj-triangle-query-engine", "11-vector-ann-and-lsh-router"],
      "core_hours": 20
    },
    "5h": {
      "budget_hours": 280,
      "mandatory_core": ["01-stream-telemetry", "02-dispatch-pacing", "03-distributed-consensus"],
      "recommended_depth": ["08-wcoj-triangle-query-engine", "11-vector-ann-and-lsh-router"],
      "week7_elective_count": 1,
      "core_hours": 20,
      "with_elective_hours": [29, 30]
    },
    "6h": {
      "budget_hours": 336,
      "mandatory_core": ["01-stream-telemetry", "02-dispatch-pacing", "03-distributed-consensus"],
      "recommended_depth": ["08-wcoj-triangle-query-engine", "11-vector-ann-and-lsh-router"],
      "week7_elective_count": 1,
      "core_hours": 20,
      "with_elective_hours": [29, 30]
    }
  },
  "projects": [
    {
      "id": "01-stream-telemetry",
      "number": "01",
      "identifier": "stream-telemetry-engine",
      "dir": "workspace/projects/01-stream-telemetry",
      "title": "Sublinear Streaming Telemetry & Heavy-Hitter Defense Engine",
      "tier": "Foundational",
      "level": "Level 2",
      "levelNumeric": 2,
      "hours": 6,
      "twoMonthFit": "mandatory_core",
      "workloadTags": {"3h": "mandatory_core", "4h": "mandatory_core", "5h": "mandatory_core", "6h": "mandatory_core"},
      "targetWeeks": "Week 4",
      "branchIds": ["01-rand", "02-streaming"],
      "sourceFiles": ["workspace/projects/01-stream-telemetry/stream_telemetry.py"],
      "testFiles": ["workspace/projects/01-stream-telemetry/test_stream_telemetry.py"],
      "benchmarkFiles": ["workspace/projects/01-stream-telemetry/benchmark.py"],
      "testCommand": "python3 -B -m unittest workspace/projects/01-stream-telemetry/test_stream_telemetry.py -v",
      "benchmarkCommand": "python3 -B workspace/projects/01-stream-telemetry/benchmark.py"
    },
    {
      "id": "02-dispatch-pacing",
      "number": "02",
      "identifier": "dispatch-pacing-engine",
      "dir": "workspace/projects/02-dispatch-pacing",
      "title": "Real-Time Bipartite Batch Dispatch & Dual-Pacing Marketplace Engine",
      "tier": "Foundational",
      "level": "Level 2",
      "levelNumeric": 2,
      "hours": 6,
      "twoMonthFit": "mandatory_core",
      "workloadTags": {"3h": "mandatory_core", "4h": "mandatory_core", "5h": "mandatory_core", "6h": "mandatory_core"},
      "targetWeeks": "Week 5",
      "branchIds": ["01-flows", "01-lp", "02-online"],
      "sourceFiles": ["workspace/projects/02-dispatch-pacing/dispatch_pacing.py"],
      "testFiles": ["workspace/projects/02-dispatch-pacing/test_dispatch_pacing.py"],
      "benchmarkFiles": ["workspace/projects/02-dispatch-pacing/benchmark.py"],
      "testCommand": "python3 -B -m unittest workspace/projects/02-dispatch-pacing/test_dispatch_pacing.py -v",
      "benchmarkCommand": "python3 -B workspace/projects/02-dispatch-pacing/benchmark.py"
    },
    {
      "id": "03-distributed-consensus",
      "number": "03",
      "identifier": "distributed-consensus-engine",
      "dir": "workspace/projects/03-distributed-consensus",
      "title": "Fault-Tolerant Distributed Consensus & State Machine Replication Engine",
      "tier": "Intermediate",
      "level": "Level 3",
      "levelNumeric": 3,
      "hours": 8,
      "twoMonthFit": "mandatory_core",
      "workloadTags": {"3h": "recommended_depth", "4h": "mandatory_core", "5h": "mandatory_core", "6h": "mandatory_core"},
      "targetWeeks": "Week 6",
      "branchIds": ["00-graphs", "01-flows", "03-distrib"],
      "sourceFiles": ["workspace/projects/03-distributed-consensus/consensus_engine.py"],
      "testFiles": ["workspace/projects/03-distributed-consensus/test_consensus_engine.py"],
      "benchmarkFiles": ["workspace/projects/03-distributed-consensus/benchmark.py"],
      "testCommand": "python3 -B -m unittest workspace/projects/03-distributed-consensus/test_consensus_engine.py -v",
      "benchmarkCommand": "python3 -B workspace/projects/03-distributed-consensus/benchmark.py"
    },
    {
      "id": "04-smt-solver",
      "number": "04",
      "identifier": "smt-decision-engine",
      "dir": "workspace/projects/04-smt-solver",
      "title": "SMT DPLL(T) Decision Procedure Engine for Linear Real Arithmetic",
      "tier": "Advanced",
      "level": "Level 4",
      "levelNumeric": 4,
      "hours": 12,
      "twoMonthFit": "post_two_month",
      "workloadTags": {"3h": "post_two_month", "4h": "post_two_month", "5h": "post_two_month", "6h": "post_two_month"},
      "targetWeeks": "Weeks 13-16",
      "branchIds": ["01-bt", "01-lp", "03-verif"],
      "sourceFiles": ["workspace/projects/04-smt-solver/smt_engine.py"],
      "testFiles": ["workspace/projects/04-smt-solver/test_smt_engine.py"],
      "benchmarkFiles": ["workspace/projects/04-smt-solver/benchmark.py"],
      "testCommand": "python3 -B -m unittest workspace/projects/04-smt-solver/test_smt_engine.py -v",
      "benchmarkCommand": "python3 -B workspace/projects/04-smt-solver/benchmark.py"
    },
    {
      "id": "05-spectral-graph-partitioner",
      "number": "05",
      "identifier": "spectral-graph-partitioner",
      "dir": "workspace/projects/05-spectral-graph-partitioner",
      "title": "Spectral Graph Partitioning, Cheeger Sweep Cuts, and Semidefinite Max-Cut Relaxation Engine",
      "tier": "Advanced",
      "level": "Level 4",
      "levelNumeric": 4,
      "hours": 12,
      "twoMonthFit": "post_two_month",
      "workloadTags": {"3h": "post_two_month", "4h": "post_two_month", "5h": "post_two_month", "6h": "post_two_month"},
      "targetWeeks": "Weeks 13-16",
      "branchIds": ["01-approx", "02-sdp-sos", "03-opt"],
      "sourceFiles": ["workspace/projects/05-spectral-graph-partitioner/spectral_partitioner.py"],
      "testFiles": ["workspace/projects/05-spectral-graph-partitioner/test_spectral_partitioner.py"],
      "benchmarkFiles": ["workspace/projects/05-spectral-graph-partitioner/benchmark.py"],
      "testCommand": "python3 -B -m unittest workspace/projects/05-spectral-graph-partitioner/test_spectral_partitioner.py -v",
      "benchmarkCommand": "python3 -B workspace/projects/05-spectral-graph-partitioner/benchmark.py"
    },
    {
      "id": "06-quantum-error-correction",
      "number": "06",
      "identifier": "quantum-error-correction",
      "dir": "workspace/projects/06-quantum-error-correction",
      "title": "Quantum Stabilizer Code Syndrome Decoding & Topological Surface Code Fault-Tolerance Engine",
      "tier": "Research-oriented",
      "level": "Level 5",
      "levelNumeric": 5,
      "hours": 16,
      "twoMonthFit": "post_two_month",
      "workloadTags": {"3h": "post_two_month", "4h": "post_two_month", "5h": "post_two_month", "6h": "post_two_month"},
      "targetWeeks": "Weeks 17-24",
      "branchIds": ["01-flows", "03-quantum", "03-info"],
      "sourceFiles": ["workspace/projects/06-quantum-error-correction/stabilizer_decoder.py"],
      "testFiles": ["workspace/projects/06-quantum-error-correction/test_stabilizer_decoder.py"],
      "benchmarkFiles": ["workspace/projects/06-quantum-error-correction/benchmark.py"],
      "testCommand": "python3 -B -m unittest workspace/projects/06-quantum-error-correction/test_stabilizer_decoder.py -v",
      "benchmarkCommand": "python3 -B workspace/projects/06-quantum-error-correction/benchmark.py"
    },
    {
      "id": "07-randnla-sketch-engine",
      "number": "07",
      "identifier": "07-randnla-sketch-engine",
      "dir": "workspace/projects/07-randnla-sketch-engine",
      "title": "Randomized Numerical Linear Algebra (RandNLA) Sketching Engine",
      "tier": "Advanced",
      "level": "Level 4",
      "levelNumeric": 4,
      "hours": 12,
      "twoMonthFit": "post_two_month",
      "workloadTags": {"3h": "post_two_month", "4h": "post_two_month", "5h": "post_two_month", "6h": "post_two_month"},
      "targetWeeks": "Weeks 13-16",
      "branchIds": ["01-rand", "02-streaming", "03-rnla"],
      "sourceFiles": ["workspace/projects/07-randnla-sketch-engine/project.py"],
      "testFiles": ["workspace/projects/07-randnla-sketch-engine/test_randnla_sketch_engine.py"],
      "benchmarkFiles": ["workspace/projects/07-randnla-sketch-engine/benchmark.py"],
      "testCommand": "python3 -B -m unittest workspace/projects/07-randnla-sketch-engine/test_randnla_sketch_engine.py -v",
      "benchmarkCommand": "python3 -B workspace/projects/07-randnla-sketch-engine/benchmark.py"
    },
    {
      "id": "08-wcoj-triangle-query-engine",
      "number": "08",
      "identifier": "08-wcoj-triangle-query-engine",
      "dir": "workspace/projects/08-wcoj-triangle-query-engine",
      "title": "Worst-Case Optimal Join (WCOJ) Triangle & Cyclic Query Engine",
      "tier": "Intermediate",
      "level": "Level 3",
      "levelNumeric": 3,
      "hours": 9,
      "twoMonthFit": "week7_elective",
      "workloadTags": {"3h": "post_two_month", "4h": "optional_advanced", "5h": "recommended_depth", "6h": "recommended_depth"},
      "targetWeeks": "Week 7 (5h/6h elective) / Weeks 9-12",
      "branchIds": ["01-dyc", "01-lp", "03-dbtheory"],
      "sourceFiles": ["workspace/projects/08-wcoj-triangle-query-engine/project.py"],
      "testFiles": ["workspace/projects/08-wcoj-triangle-query-engine/test_wcoj_triangle_query_engine.py"],
      "benchmarkFiles": ["workspace/projects/08-wcoj-triangle-query-engine/benchmark.py"],
      "testCommand": "python3 -B -m unittest workspace/projects/08-wcoj-triangle-query-engine/test_wcoj_triangle_query_engine.py -v",
      "benchmarkCommand": "python3 -B workspace/projects/08-wcoj-triangle-query-engine/benchmark.py"
    },
    {
      "id": "09-suffix-and-dp-sequence-engine",
      "number": "09",
      "identifier": "09-suffix-and-dp-sequence-engine",
      "dir": "workspace/projects/09-suffix-and-dp-sequence-engine",
      "title": "Multi-Pattern Aho-Corasick, Suffix Array / FM-Index & Cache-Blocked Sequence Engine",
      "tier": "Intermediate",
      "level": "Level 3",
      "levelNumeric": 3,
      "hours": 10,
      "twoMonthFit": "post_two_month",
      "workloadTags": {"3h": "post_two_month", "4h": "post_two_month", "5h": "post_two_month", "6h": "post_two_month"},
      "targetWeeks": "Weeks 9-12",
      "branchIds": ["01-dp", "03-strings", "03-compbio", "03-parallel"],
      "sourceFiles": ["workspace/projects/09-suffix-and-dp-sequence-engine/src/suffix_dp_engine.py"],
      "testFiles": ["workspace/projects/09-suffix-and-dp-sequence-engine/tests/test_suffix_dp_engine.py"],
      "benchmarkFiles": ["workspace/projects/09-suffix-and-dp-sequence-engine/benchmarks/benchmark.py"],
      "testCommand": "python3 -B -m unittest discover -s workspace/projects/09-suffix-and-dp-sequence-engine/tests -p \"test_*.py\" -v",
      "benchmarkCommand": "python3 -B workspace/projects/09-suffix-and-dp-sequence-engine/benchmarks/benchmark.py"
    },
    {
      "id": "10-egraph-and-polyhedral-optimizer",
      "number": "10",
      "identifier": "10-egraph-and-polyhedral-optimizer",
      "dir": "workspace/projects/10-egraph-and-polyhedral-optimizer",
      "title": "Equality Saturation (egg-Style E-Graph) & Polyhedral Affine Loop Optimizer",
      "tier": "Research-oriented",
      "level": "Level 5",
      "levelNumeric": 5,
      "hours": 16,
      "twoMonthFit": "post_two_month",
      "workloadTags": {"3h": "post_two_month", "4h": "post_two_month", "5h": "post_two_month", "6h": "post_two_month"},
      "targetWeeks": "Weeks 17-24",
      "branchIds": ["00-ds", "01-lp", "03-verif", "03-compilers"],
      "sourceFiles": ["workspace/projects/10-egraph-and-polyhedral-optimizer/src/polyhedral_egraph_engine.py", "workspace/projects/10-egraph-and-polyhedral-optimizer/src/egraph_polyhedral.py"],
      "testFiles": ["workspace/projects/10-egraph-and-polyhedral-optimizer/tests/test_polyhedral_egraph_engine.py"],
      "benchmarkFiles": ["workspace/projects/10-egraph-and-polyhedral-optimizer/benchmarks/benchmark.py"],
      "testCommand": "python3 -B -m unittest discover -s workspace/projects/10-egraph-and-polyhedral-optimizer/tests -p \"test_*.py\" -v",
      "benchmarkCommand": "python3 -B workspace/projects/10-egraph-and-polyhedral-optimizer/benchmarks/benchmark.py"
    },
    {
      "id": "11-vector-ann-and-lsh-router",
      "number": "11",
      "identifier": "11-vector-ann-and-lsh-router",
      "dir": "workspace/projects/11-vector-ann-and-lsh-router",
      "title": "Hybrid BM25 Block-Max WAND & HNSW / Vamana Vector Similarity Engine",
      "tier": "Intermediate",
      "level": "Level 3",
      "levelNumeric": 3,
      "hours": 10,
      "twoMonthFit": "week7_elective",
      "workloadTags": {"3h": "post_two_month", "4h": "optional_advanced", "5h": "recommended_depth", "6h": "recommended_depth"},
      "targetWeeks": "Week 7 (5h/6h elective) / Weeks 9-12",
      "branchIds": ["00-ds", "01-rand", "02-embeddings", "03-ir"],
      "sourceFiles": ["workspace/projects/11-vector-ann-and-lsh-router/src/vector_ir_engine.py"],
      "testFiles": ["workspace/projects/11-vector-ann-and-lsh-router/tests/test_vector_ann_engine.py"],
      "benchmarkFiles": ["workspace/projects/11-vector-ann-and-lsh-router/benchmarks/benchmark.py"],
      "testCommand": "python3 -B -m unittest discover -s workspace/projects/11-vector-ann-and-lsh-router/tests -p \"test_*.py\" -v",
      "benchmarkCommand": "python3 -B workspace/projects/11-vector-ann-and-lsh-router/benchmarks/benchmark.py"
    }
  ]
}
```
