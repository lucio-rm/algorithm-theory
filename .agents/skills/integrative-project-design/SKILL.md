---
name: integrative-project-design
description: Step-by-step procedure for creating cumulative, runnable Python practical projects with benchmarks, unit tests, and documented industrial relevance.
---

# Integrative Project Design: Practical Systems & Capstone Project Protocol

## 1. Overview & Objective
This skill provides a comprehensive methodology for designing, implementing, and validating cumulative practical projects across the Theory of Algorithms curriculum. It bridges rigorous theoretical concepts with software engineering realities, requiring students to implement algorithmic solutions to substantial problems using pure standard-library Python, verified benchmarks, comprehensive unit tests, and documented industrial relevance.

## 2. Activation Triggers
Activate this skill whenever:
- Designing a cumulative practical project for Stages 00–02.
- Authoring capstone implementations, benchmark suites, or algorithmic testbeds.
- Translating verified industrial engineering challenges (e.g., CDN routing, network flow scheduling, streaming analytics) into student lab projects.
- Creating reproducible research implementations for Stage 03/04 branch papers.

## 3. Project Architecture & Design Protocol

### Step 1: Pedagogical & Algorithmic Scope Formulation
- **Cross-Paradigm Integration**: Each integrative project must require synthesizing at least two distinct algorithmic paradigms, such as:
  - Dynamic Programming + Graph Shortest Paths (e.g., constrained routing).
  - Network Flows + Bipartite Matching + LP duality (e.g., cloud resource allocation).
  - Sublinear Streaming Sketches + Hash Tables + Priority Queues (e.g., real-time telemetry analytics).
  - Branch-and-Bound / Backtracking + Greedy Heuristics (e.g., exact NP-hard optimization with pruning).
- **Clear Problem Statement**: Define the mathematical problem formally, with explicit input schemas, output contracts, objective functions, and operational constraints.

### Step 2: Implementation Standards (Pure Python Standard Library)
- **Zero Heavy External Dependencies**: Implementations must rely strictly on Python's standard library (`sys`, `math`, `heapq`, `collections`, `itertools`, `typing`, `dataclasses`, `time`, `random`). Avoid external packages (NumPy, SciPy, NetworkX) so that projects remain universally runnable across any Python 3.10+ environment without environment installation barriers.
- **Type Safety & Documentation**:
  - Full type annotations on all function signatures (`typing.List`, `typing.Dict`, `typing.Tuple`, `typing.Optional`, `typing.Callable`).
  - Google-style or Sphinx-style docstrings documenting algorithm methodology, invariants, time complexity, and space complexity.
- **Defensive Invariant Assertions**: Include internal assertions verifying loop invariants, feasibility conditions, or capacity constraints in debug/testing modes.

### Step 3: Comprehensive Automated Unit Testing
- Author unit tests using Python's standard `unittest` framework:
  ```bash
  python3 -m unittest discover -s tests
  ```
- **Mandatory Test Cases**:
  1. *Smoke / Minimal Tests*: Trivial input instances (empty graph, single-node, 2-element array).
  2. *Correctness & Oracle Baseline Comparison*: Compare the optimized algorithm against a simple, certified brute-force oracle on small randomized instances ($n \le 15$).
  3. *Boundary & Pathological Cases*: Disconnected graphs, negative values (where disallowed or allowed), duplicate weights, dense cliques, star topologies, worst-case recursion depths.
  4. *Invariant Verification*: Verify structural invariants (e.g., max-flow equals min-cut capacity, residual graph has no augmenting paths, triangle inequality maintained).

### Step 4: Empirical Benchmarking & Profiling
- Provide a standalone benchmark runner (e.g., `benchmark.py`):
  - Measure execution wall-clock time and memory usage across scaling input sizes ($n = 10^1, 10^2, 10^3, 10^4, \dots$).
  - Measure operation throughput (e.g., operations per second, stream throughput in MB/s).
  - Print structured comparison tables demonstrating theoretical vs. empirical scaling behavior:
    ```text
    | Input Size (N) | Theoretical O(N log N) | Empirical Time (s) | Ratio Time/(N log N) |
    |----------------|------------------------|--------------------|----------------------|
    | 1,000          | 9,965                  | 0.0021 s           | 2.11e-07             |
    | 10,000         | 132,877                | 0.0248 s           | 1.87e-07             |
    | 100,000        | 1,660,964              | 0.2982 s           | 1.80e-07             |
    ```
  - Verify that the ratio converges to a constant factor, validating the theoretical asymptotic bound.

### Step 5: Documented Industrial Relevance
- Document real-world systems engineering context:
  - Cite concrete technology companies and production systems solving this exact problem (e.g., Akamai CDN for flow-based traffic routing, Google Spanner for timestamp ordering, Redis for HyperLogLog probabilistic cardinality).
  - Reference published engineering whitepapers, blog articles, or systems conference papers (OSDI, SOSP, SIGCOMM, VLDB).
  - **Strict Integrity Rule**: Never fabricate salary statistics, developer demographic counts, or hiring rarity claims.

### Step 6: Educational Lab Package Organization
Deliver the project cleanly in the student workspace:
```text
workspace/projects/<project-name>/
├── README.md           # Formal problem specification, objectives, and deliverables
├── src/                # Pure Python implementation modules
│   └── __init__.py
├── tests/              # Unittest test cases and oracles
│   └── test_<project>.py
├── benchmarks/         # Empirical scaling and performance scripts
│   └── benchmark.py
└── presentation/       # Optional HTML summary slide deck or interactive demo
```

## 4. Quality Checklist & Acceptance Criteria
- [ ] Problem integrates multiple algorithmic paradigms into a coherent scenario.
- [ ] Code is 100% standard library Python with complete type hints and docstrings.
- [ ] Unit tests pass cleanly with 100% success rate via `python3 -m unittest`.
- [ ] Pathological inputs and boundary conditions are explicitly tested.
- [ ] Benchmark runner demonstrates asymptotic scalability matching theoretical predictions.
- [ ] Industrial context cites verified public engineering sources without fabricated claims.
