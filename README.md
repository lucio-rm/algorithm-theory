# Theory of Algorithms (`theory-of-algorithms`)

[![Python 3 Standard Library](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Zero External Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen.svg)](#python-computational-engine)
[![Mathematical Rigor](https://img.shields.io/badge/rigor-graduate%20level-darkred.svg)](#mathematical-audit--scientific-integrity)
[![Interactive Dashboard](https://img.shields.io/badge/dashboard-offline%20HTML5-purple.svg)](index.html)

> A rigorous, comprehensive, and permanently maintainable intellectual infrastructure for studying, implementing, auditing, and advancing theoretical computer science and algorithmic theory.

---

## 1. Mission and Intellectual Architecture

`theory-of-algorithms` bridges the gap between undergraduate computer science curricula (such as the University of Buenos Aires / FIUBA *Algorithms and Data Structures* and *Theory of Algorithms* courses) and modern research in Theoretical Computer Science (TCS). 

Rather than presenting algorithms as disconnected recipes or ad-hoc programming tricks, this repository organizes algorithmic theory into a unified mathematical and structural continuum: from foundational discrete mathematics and abstract data types to modern linear programming hierarchies, nearly-linear time graph algorithms, derandomization, fine-grained complexity, and doctoral research pathways.

```mermaid
flowchart TD
    subgraph S0["Stage 00: Prerequisites"]
        M0["00.1 Mathematical Foundations<br/>(Recurrences, Proof Techniques, Asymptotics)"]
        D0["00.2 Core Data Structures<br/>(Trees, Heaps, Hash Tables, Union-Find)"]
        G0["00.3 Graph Foundations<br/>(BFS/DFS, Dijkstra, Kruskal, Kosaraju)"]
        E0["00.4 Elementary Algorithms & Diagnostics"]
    end

    subgraph S1["Stage 01: Core Theory of Algorithms (FIUBA Baseline)"]
        C1["01.01 Divide & Conquer"]
        C2["01.02 Greedy Algorithms"]
        C3["01.03 Backtracking & Branch-and-Bound"]
        C4["01.04 Dynamic Programming"]
        C5["01.05 Linear Programming & Duality"]
        C6["01.06 Network Flows"]
        C7["01.07 Reductions & Complexity Classes"]
        C8["01.08 Approximation Algorithms"]
        C9["01.09 Randomized Algorithms"]
    end

    subgraph S2["Stage 02: Advanced Theory of Algorithms"]
        A1["02.01 Matroids & Submodular Optimization"]
        A2["02.02 Parameterized Algorithms & Treewidth"]
        A3["02.03 Convex Hierarchies, SDP & SoS"]
        A4["02.04 Cutting Planes & Lift-and-Project"]
        A5["02.05 Dynamic & Nearly-Linear Flows"]
        A6["02.06 Online & Learning-Augmented Algorithms"]
        A7["02.07 Dynamic Graph Algorithms & Cell-Probe"]
        A8["02.08 Streaming Algorithms & Linear Sketches"]
        A9["02.09 Sublinear Algorithms & Property Testing"]
        A10["02.10 Metric Embeddings (Bourgain & FRT)"]
        A11["02.11 Fine-Grained Complexity (3SUM, APSP, SETH)"]
    end

    subgraph S3["Stage 03: The Multiverse of Algorithmic Theory (8 Disciplinary Branches)"]
        B1["03.01 Economics & Game Theory (Amber)"]
        B2["03.02 Biology & Evolutionary Search (Emerald)"]
        B3["03.03 Physics & Quantum Computation (Violet)"]
        B4["03.04 Cognitive Science & RL (Rose)"]
        B5["03.05 Algebra, Number Theory & Lattice Crypto (Indigo)"]
        B6["03.06 Information Theory & Coding (Teal)"]
        B7["03.07 Distributed Systems & Consensus (Orange)"]
        B8["03.08 Computational Geometry & TDA (Lime)"]
    end

    subgraph S4["Stage 04: Scientific Research Frontier"]
        R1["04.01 Research Areas (6 Frontier Surveys)"]
        R2["04.02 Landmark Research Papers (52 Annotated Studies)"]
        R3["04.03 Open Mathematical Conjectures"]
        R4["04.04 PhD Pathways & Graduate Syllabi"]
    end

    S0 --> S1
    S1 --> S2
    S2 --> S3
    S2 --> S4
    S3 --> S4
```

---

## 2. Directory Hierarchy and Curriculum Map

The repository is organized into five progressive pedagogical stages, accompanied by lecture slides, an interactive dashboard, and a testable Python standard-library computational engine:

```text
theory-of-algorithms/
├── index.html                     # Offline interactive root dashboard (Multiverse Universe + Study Path + Timeline)
├── README.md                      # Primary repository documentation
├── state.md                       # Current execution state and milestones
│
├── workspace/                     # Dedicated Personal Student Lab & Learning Environment
│   ├── README.md                  # Student onboarding and workflow guide
│   ├── my-solutions/              # Personal markdown answer sheets for Stages 00, 01, 02, 03
│   ├── notes-and-questions/       # Question logs, intuition journal, and exam cheatsheets
│   └── sandbox/                   # Python laboratory (sandbox.py, test_my_solutions.py)
│
├── 00-prerequisites/             # Stage 00: Foundations & Undergraduate Prerequisites
│   ├── mathematical-foundations/  # Induction, recurrence relations, Master/Akra-Bazzi theorems
│   ├── data-structures/           # Balanced BSTs, Hash tables, Heaps, Disjoint Sets
│   ├── graph-foundations/         # Traversal, shortest paths, MST, topological sort, SCC
│   ├── elementary-algorithms/     # Divide-and-conquer sorting, linear selection, binary search
│   └── diagnostic-exercises/      # Self-evaluation diagnostic assessments
│
├── 01-core-tda/                   # Stage 01: Core Theory of Algorithms (The Sacred Timeline)
│   ├── divide-and-conquer/        # Karatsuba, Strassen, Closest Pair, Median of Medians
│   ├── greedy/                    # Exchange arguments, matroid basis, interval scheduling, Huffman
│   ├── backtracking/              # State trees, pruning bounds, Branch and Bound, TSP
│   ├── dynamic-programming/       # DAG reachability, stratified DP, Speedups (Monge, Knuth, CHT, Aliens)
│   ├── linear-programming/        # Simplex, dual certificates, complementary slackness, Farkas
│   ├── network-flows/             # Residual graphs, Edmonds-Karp, Dinic, min-cut applications
│   ├── reductions-and-complexity/ # Polynomial reductions, Cook-Levin, Karp's 21 NP-complete problems
│   ├── approximation-algorithms/  # PTAS/FPTAS, metric TSP, LP rounding, primal-dual schema
│   └── randomized-algorithms/     # Markov, Chebyshev, Chernoff bounds, Quicksort, Min-Cut
│
├── 02-advanced-tda/               # Stage 02: Advanced Algorithmic Paradigms
│   ├── matroid-and-submodular-optimization/
│   ├── parameterized-algorithms-and-treewidth/
│   ├── convex-hierarchies-sdp-and-sos/
│   ├── cutting-planes-and-lift-and-project-hierarchies/
│   ├── dynamic-and-nearly-linear-flows/
│   ├── online-and-learning-augmented-algorithms/
│   ├── dynamic-graph-algorithms-and-cell-probe/
│   ├── streaming-algorithms-and-linear-sketches/
│   ├── sublinear-algorithms-and-property-testing/
│   ├── metric-embeddings-bourgain-and-frt/
│   └── fine-grained-complexity/
│
├── 03-beyond-tda/                 # Stage 03: The Algorithmic Multiverse (8 Disciplinary Branches)
│   ├── multiverse-algorithmic-branches.md # Master Multiverse architecture & Sacred Timeline map
│   ├── branches/                  # 8 Graduate-to-PhD Monographs (Econ, Bio, Quantum, CogSci, Algebra, Info, Distrib, Geom)
│   ├── algorithmic-game-theory/   # Nash equilibria, CFR Kuhn Poker, Myerson auctions, PoA smoothness
│   ├── evolutionary-algorithms/   # Genetic Algorithms, Schema Theorem, DE, CMA-ES, SA, ACO, PSO
│   ├── information-theory/        # Shannon entropy, Pinsker inequality, communication complexity
│   ├── computability-theory/      # Turing undecidability, Rice theorem, Parity games, Curry-Howard
│   └── other-fields/              # Spectral graph theory, lattices, differential privacy, conformal
│
├── 04-research-frontier/          # Stage 04: Research Frontier, Papers, and Doctoral Pathways
│   ├── research-areas/            # 7 active TCS areas (Flows, Catalytic Space, Quantum, Metaheuristics)
│   ├── research-papers/           # 52 landmark papers analyzed with bidirectional links
│   ├── open-problems/             # P vs NP, 2-to-2 Games, 3SUM, matrix multiplication $\omega$ bounds
│   └── phd-pathways/              # Detailed graduate study sequences across 7 specializations
│
├── slides/                        # Offline presentation system (31 complete HTML decks)
│   ├── shared/                    # Shared stylesheets, quiz engine, and keyboard controller
│   ├── prerequisites/             # Slide deck for Stage 00
│   ├── core-tda/                  # 9 consolidated decks + 18 modular split decks (01a/b through 09a/b)
│   ├── advanced-tda/              # Survey presentation for Stage 02
│   ├── beyond-tda/                # Survey presentation for Stage 03
│   └── research-frontier/         # Breakthroughs (2022–2026) deck for Stage 04
│
├── python/                        # Reference standard-library algorithm implementations
│   ├── __init__.py                # Root package re-exporting 50+ canonical symbols
│   ├── algorithms/                # Categorized algorithmic modules
│   ├── benchmarks/                # Benchmarking suites (e.g. DP vs Dijkstra vs Greedy)
│   └── tools/                     # Repository inspection and verification utilities
│
├── data/                          # Structured JSON data stores
│   ├── references.json            # 141 authoritative bibliography records with active DOIs
│   ├── timeline.json              # 36 historical algorithmic milestones (1936–2026)
│   └── study-path.json            # 37 curriculum roadmap nodes across Stages 00–04
│
├── docs/                          # Intellectual provenance, audits, and curriculum specifications
│   ├── audit/legacy-mathematics.md # Mathematical refutation of 35+ legacy errors
│   ├── curriculum-map.md          # Complete prerequisite graph and topic sequencing
│   ├── study-methodology.md       # Cognitive progression framework and level guide
│   ├── official-course-material.md# Coverage analysis against official FIUBA websites
│   ├── source-inventory.md        # Migration inventory of all 1,277 baseline files
│   ├── open-decisions.md          # Architectural decisions log (OD-001 through OD-004)
│   ├── bibliography.md            # Master bibliography with DOIs and cross-references
│   └── gaps.md                    # Gap identification and remediation report
│
├── tests/                         # Automated test suites
│   └── test_all_algorithms.py     # End-to-end Python syntax and algorithm verification
└── scripts/                       # Integrity verification tooling
    ├── validate_structure.py      # Structural, naming, link, and cleanliness auditor
    └── validate_html.py           # Presentation deck and dashboard validator
```

---

## 3. Interactive Root Dashboard (`index.html`)

The repository includes a self-contained, offline-first HTML5/CSS3/Vanilla JS visual interface accessible by opening [`index.html`](index.html) in any modern browser:

```bash
# Open locally with your default web browser
xdg-open index.html   # Linux
open index.html       # macOS
start index.html      # Windows
```

### Features
1. **View A — The Algorithmic Timeline**:
   - Spans from Turing’s 1936 *Universal Machine* to the 2026 Breakthroughs in Dynamic Flows and Fine-Grained Complexity.
   - Filterable by era (Foundational, Golden Age, Complexity Revolution, Modern Frontier) and paradigm.
   - Modal inspection reveals formal problem definitions, breakthrough theorems, mathematical formulations, and primary literature citations.
2. **View B — The Master Study Roadmap**:
   - Interactive tree rendering 36 modular nodes across Stages 00 through 04.
   - Live search, difficulty filtering (Prerequisite, Core, Advanced, Research), and topic selection.
   - Direct clickable deep links to markdown theory documents, exercises, solutions, companion code, and slide decks.
3. **Mastery Progress Tracker**:
   - Persistent `localStorage`-based checklist allowing students and researchers to track topic completion across the entire curriculum.

---

## 4. Lecture Presentation Decks (`slides/`)

The repository features 13 lecture presentations built strictly in accessible, responsive offline HTML (zero `.pptx` dependencies):

| Stage | Path | Slide Count | Focus Topics |
| :--- | :--- | :---: | :--- |
| **Stage 00** | [`slides/prerequisites/00-foundations-and-data-structures.html`](slides/prerequisites/00-foundations-and-data-structures.html) | 14 | Proof by Induction, Master Theorem, AVL Trees, BFS/DFS, Invariants |
| **Stage 01** | [`slides/core-tda/01-divide-and-conquer.html`](slides/core-tda/01-divide-and-conquer.html) | 14 | Karatsuba, Master Theorem Case Analysis, Closest Pair, BFPRT |
| **Stage 01** | [`slides/core-tda/02-greedy-algorithms.html`](slides/core-tda/02-greedy-algorithms.html) | 14 | Greedy-Stays-Ahead, Exchange Arguments, Matroids, Huffman Coding |
| **Stage 01** | [`slides/core-tda/03-backtracking-and-branch-and-bound.html`](slides/core-tda/03-backtracking-and-branch-and-bound.html) | 14 | Pruning, State Space Trees, Branch-and-Bound, TSP Relaxations |
| **Stage 01** | [`slides/core-tda/04-dynamic-programming.html`](slides/core-tda/04-dynamic-programming.html) | 14 | Optimal Substructure, Memoization vs Tabulation, DAGs, Stratified DP |
| **Stage 01** | [`slides/core-tda/05-linear-programming.html`](slides/core-tda/05-linear-programming.html) | 14 | Standard Form, Simplex Tableau, Duality Theorem, Farkas Lemma, Slackness |
| **Stage 01** | [`slides/core-tda/06-network-flows.html`](slides/core-tda/06-network-flows.html) | 14 | Max-Flow Min-Cut Theorem, Residual Networks, Edmonds-Karp, Dinic |
| **Stage 01** | [`slides/core-tda/07-reductions-and-complexity.html`](slides/core-tda/07-reductions-and-complexity.html) | 14 | P vs NP, Cook-Levin, Karp Reductions (3-SAT $\to$ Clique $\to$ Vertex Cover) |
| **Stage 01** | [`slides/core-tda/08-approximation-algorithms.html`](slides/core-tda/08-approximation-algorithms.html) | 14 | Approximation Ratios, Metric TSP ($3/2$-Christofides), Knapsack FPTAS, LP Rounding |
| **Stage 01** | [`slides/core-tda/09-randomized-algorithms.html`](slides/core-tda/09-randomized-algorithms.html) | 14 | Las Vegas vs Monte Carlo, Tail Bounds, Randomized Quicksort, Karger Min-Cut |
| **Stage 02** | [`slides/advanced-tda/01-advanced-algorithmic-paradigms.html`](slides/advanced-tda/01-advanced-algorithmic-paradigms.html) | 14 | Matroid Intersection, FPT/Treewidth, SDP/SoS, Dynamic Flows, Fine-Grained Complexity |
| **Stage 03** | [`slides/beyond-tda/01-game-theory-information-and-computability.html`](slides/beyond-tda/01-game-theory-information-and-computability.html) | 14 | Strategic Games, Price of Anarchy, Shannon Entropy, Fano Bound, Rice's Theorem |
| **Stage 04** | [`slides/research-frontier/01-contemporary-breakthroughs-2022-2026.html`](slides/research-frontier/01-contemporary-breakthroughs-2022-2026.html) | 14 | Nearly-Linear Max-Flow ($m^{1+o(1)}$), Catalytic Space, Asymmetric Metric TSP |

### Keyboard Controls in All Decks
- `Right Arrow` / `Space`: Next slide / advance bullet point.
- `Left Arrow`: Previous slide.
- `F`: Toggle Fullscreen mode.
- `T`: Toggle Table of Contents overlay.
- `H`: Display keyboard shortcuts modal.

---

## 5. Python Computational Engine (`python/`)

All algorithmic implementations are written in **pure Python 3 using strictly the standard library** (no `numpy`, `scipy`, `networkx`, or external packages required). 

### Importing from Root Package
The `python` directory is structured as a proper Python package. You can import any canonical symbol directly:

```python
import python as top

# 1. Solve recurrence via Master Theorem
# T(n) = 2 T(n/2) + Theta(n)
sol = top.solve_master_theorem(a=2, b=2, k=1, c=1.0)
print(sol.asymptotic_bound)  # "Theta(n^1.0000 * log(n))"

# 2. Balanced Search Tree & Dynamic Data Structures
avl = top.AVLTree()
for val in [10, 20, 30, 40, 50, 25]:
    avl.put(val, f"data_{val}")
assert avl.check_avl_invariant()

# 3. Maximum Flow via Dinic's Algorithm
flow_net = top.Dinic(vertices_count=4)
flow_net.add_edge(0, 1, 10)
flow_net.add_edge(0, 2, 10)
flow_net.add_edge(1, 2, 1)
flow_net.add_edge(1, 3, 10)
flow_net.add_edge(2, 3, 10)
max_flow = flow_net.max_flow(source=0, sink=3)
assert max_flow == 20
```

### Running Benchmark Demonstrations
The repository includes empirical benchmarks validating theoretical speedups:

```bash
# Triangular Pyramid Stratified Dynamic Programming Benchmark
# Demonstrates Theta(n^2) DP achieving up to 8x speedup over Theta(n^2 log n) Dijkstra,
# and refuting greedy heuristics on asymmetric triangular pyramid digraphs.
python3 python/benchmarks/triangular_pyramid_dp.py
```

---

## 6. Pedagogical Exercise Framework: Standardized 15-Problem Distribution

Exercises in this repository strictly adhere to an audited 15-exercise standard across every foundational and core algorithmic module:

```text
Level 0: Direct Mechanical Application (1 exercise)
         Plugging into formulas, step-by-step hand execution on small instances.
Level 1: Standard Implementation (1 exercise)
         Writing clean, unadorned reference algorithms matching formal specs.
Level 2: Structural Variant (5 exercises)
         Adapting invariants, data structures, or recurrence bounds to non-standard constraints.
Level 4: Rigorous Mathematical Proof (5 exercises)
         Exchange arguments, duality certificates, NP-completeness reductions, approximation ratios.
Level 5: Research Frontier Challenge (3 exercises)
         Open problems, lower bounds, state-of-the-art competitive ratios, doctoral frontier breakthroughs.
--------------------------------------------------------------------------------------------------
Total:   EXACTLY 15 EXERCISES PER TOPIC (1 + 1 + 5 + 5 + 3 = 15; 0 Level 3, 0 Level 6)
```

Every single exercise is paired 1-to-1 with a complete, mathematically rigorous proof and implementation trace in `solutions.md`, backed by primary historical references in `fundamentals.md`.

### 6.1 Dedicated Student Workspace (`workspace/`)

A dedicated student laboratory is provided at [`workspace/`](workspace/README.md) to facilitate active recall, exercise solving, question logging, and Python experimentation:
- [`workspace/my-solutions/`](workspace/my-solutions/): Pre-structured markdown answer sheets for Stages 00, 01, 02, and 03 where students write their own solutions before consulting `solutions.md`.
- [`workspace/notes-and-questions/`](workspace/notes-and-questions/): Active inquiry logs including [`questions-log.md`](workspace/notes-and-questions/questions-log.md), [`intuition-journal.md`](workspace/notes-and-questions/intuition-journal.md), and [`exam-prep-cheatsheet.md`](workspace/notes-and-questions/exam-prep-cheatsheet.md).
- [`workspace/sandbox/`](workspace/sandbox/): Python experimentation laboratory with [`sandbox.py`](workspace/sandbox/sandbox.py) (importing `python as top`) and [`test_my_solutions.py`](workspace/sandbox/test_my_solutions.py).

---

## 7. Mathematical Audit & Scientific Integrity

During the construction of this repository, a rigorous line-by-line audit was conducted across 26 legacy course units and 442 legacy exercises. All discovered mathematical errors, hand-waving proofs, and incorrect bounds were refuted, documented with primary citations, and corrected.

Detailed refutations are archived in [`docs/audit/legacy-mathematics.md`](docs/audit/legacy-mathematics.md). Key corrected results include:

1. **Cheeger's Inequality Constant (Spectral Graph Theory)**:
   - *Legacy Error*: Claimed Cheeger's lower bound was $\frac{h^2}{2d_{\max}}$.
   - *Correction*: Restored the exact normalized bound $\frac{\lambda_2}{2} \le h(G) \le \sqrt{2\lambda_2}$ and the unweighted continuous factor $\frac{\lambda_2}{n}$.
2. **Colin de Verdière Invariant for $K_{3,3}$**:
   - *Legacy Error*: Claimed $\mu(K_{3,3}) = 3$.
   - *Correction*: Formally proved $\mu(K_{3,3}) = 4$ using the canonical rank-4 nullspace matrix $M = \begin{pmatrix} 0 & -J_3 \\ -J_3 & 0 \end{pmatrix}$.
3. **Sectional Curvature of Information Geometry Simplex**:
   - *Legacy Error*: Stated the $\alpha$-Tsallis metric has constant negative curvature $-1$.
   - *Correction*: Corrected the algebraic sign error $(-a)^2 > 0$ to demonstrate positive sectional curvature $K > 0$ for all $\alpha > 1$.
4. **Sub-Bucketing Collision Avoidance in 3SUM (Fine-Grained Complexity)**:
   - *Legacy Error*: Partitioned keys into buckets modulo $R$ without resolving key collisions, producing silent bucket overwrites.
   - *Correction*: Implemented Pătrașcu's (STOC 2010) collision-safe nested hash architecture.
5. **Minimum Vertex Cover of Complete Graphs $K_n$ (Lift-and-Project Hierarchies)**:
   - *Legacy Error*: Claimed the minimum vertex cover size of $K_n$ is $\lceil n/2 \rceil$.
   - *Correction*: Restored the exact mathematical ground truth $\tau(K_n) = n - 1$.

---

## 8. Verification and Quality Assurance

The repository includes automated integrity verification scripts in `scripts/` and `tests/`:

```bash
# 1. Structural and link integrity verification (verifies 0 broken links and 0 forbidden terms)
python3 scripts/validate_structure.py

# 2. HTML presentation and dashboard validation
python3 scripts/validate_html.py

# 3. Complete algorithmic syntax and unit test verification
python3 tests/test_all_algorithms.py

# 4. End-to-end execution of all algorithm companion scripts
for f in 00-prerequisites/*/python/*.py 01-core-tda/*/python/*.py 02-advanced-tda/*/algorithm.py 03-beyond-tda/*/*.py; do
    python3 "$f" > /dev/null || echo "Failure in $f"
done
```

---

## 9. Master Bibliography, Coverage Matrix & Architecture

The repository contains an authoritative master bibliography cataloguing 141 landmark works across the history of computer science in [`docs/bibliography.md`](docs/bibliography.md) and machine-readable [`data/references.json`](data/references.json).

For full architectural blueprints and scope analysis:
- **Algorithmic Universe Coverage Matrix**: [`research-ledger/mission-14-coverage-matrix.md`](research-ledger/mission-14-coverage-matrix.md) — 36-domain taxonomy spanning core TCS, intensive neighbors (Branches 01–19), and research frontiers.
- **Yggdrasil 2.0 Architectural Specification**: [`docs/yggdrasil-2-architecture.md`](docs/yggdrasil-2-architecture.md) — High-performance DAG visualization, projection views, and dynamic telemetry layout.

If you use this repository for your studies, teaching, or research, please cite it as follows:

```bibtex
@misc{theory_of_algorithms_2026,
  author       = {Theory of Algorithms Architecture and Educational Initiative},
  title        = {Theory of Algorithms: A Comprehensive Graduate-Level Intellectual Infrastructure},
  year         = {2026},
  publisher    = {GitHub},
  howpublished = {\url{https://github.com/lucio-romero/theory-of-algorithms}},
  note         = {Complete curriculum from undergraduate foundations to contemporary research frontiers}
}
```

---

## 10. License

This repository is distributed under the [MIT License](LICENSE). All written theory, pedagogical slide decks, and Python implementations are free to use, modify, and distribute for academic and educational purposes.
