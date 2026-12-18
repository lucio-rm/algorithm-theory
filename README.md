# Theory of Algorithms (`theory-of-algorithms`) - Lucio Romero Mascaró.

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

    subgraph S3["Stage 03: The Algorithmic Multiverse (27 Disciplinary Branches, 82 Sub-Branches, 9 Monographs)"]
        B1["03.01–03.05 Markets, Games, Consensus, Quantum & Continuous Opt"]
        B2["03.06–03.10 Verification, Lattice Crypto, Info Theory, Geom/TDA & Proofs"]
        B3["03.11–03.15 Stat Phys, Evolutionary Search, RL, Logic & RandNLA"]
        B4["03.16–03.20 WCOJ Databases, Robotics, Genomics, OR & Compilers"]
        B5["03.21–03.25 Vector Search, Routing Algebras, PDE/FMM, Parallel & Strings"]
        B6["03.26–03.27 Algebraic Complexity/Tensor Rank & Distributed/MPC Graphs"]
        B7["03.OF.1–03.OF.9 Connected Monographs (Persistence, Privacy, Conformal, IRL, Lattices, OCO, Spectral, Bandits, Tropical)"]
    end

    subgraph S4["Stage 04: Scientific Research Frontier"]
        R1["04.01 Research Areas (7 Frontier Surveys)"]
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
├── index.html                     # Offline interactive root dashboard (View A Yggdrasil + View B 8-Week Roadmap + View C Timeline)
├── README.md                      # Primary repository onboarding and inventory documentation
├── state.md                       # Current factual project state and verification summary
├── roadmap.md                     # Long-term workstreams, milestones, and completion criteria
│
├── workspace/                     # Dedicated Personal Student Lab & Learning Environment
│   ├── README.md                  # Student onboarding and workflow guide
│   ├── my-solutions/              # Personal markdown notebooks across Stages 00–03 (52 modules)
│   ├── notes-and-questions/       # Question logs, intuition journal, and exam cheatsheets
│   ├── projects/                  # 11 cumulative integrative capstone projects (01–11; 01–03 core 20h two-month subset)
│   └── sandbox/                   # Python laboratory (sandbox.py, test_my_solutions.py)
│
├── 00-prerequisites/             # Stage 00: Foundations & Undergraduate Prerequisites (5 nodes)
│   ├── mathematical-foundations/  # Induction, recurrence relations, Master/Akra-Bazzi theorems
│   ├── data-structures/           # Balanced BSTs, Hash tables, Heaps, Disjoint Sets
│   ├── graph-foundations/         # Traversal, shortest paths, MST, topological sort, SCC
│   ├── elementary-algorithms/     # Divide-and-conquer sorting, linear selection, binary search
│   └── diagnostic-exercises/      # Self-evaluation diagnostic assessments
│
├── 01-core-tda/                   # Stage 01: Core Theory of Algorithms (9 canonical pillars)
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
├── 02-advanced-tda/               # Stage 02: Advanced Algorithmic Paradigms (11 nodes)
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
├── 03-beyond-tda/                 # Stage 03: The Algorithmic Multiverse (27 Branches, 82 Sub-Branches, 9 Monographs)
│   ├── README.md                  # Stage 03 directory index spanning Branches 01–27 & 03.OF.1–03.OF.9 monographs
│   ├── multiverse-algorithmic-branches.md # Master Multiverse architecture & Sacred Timeline map
│   ├── branches/                  # 27 Graduate-to-PhD Branch Trees (01–27), exercises, hints & Python engines
│   └── other-fields/              # 9 specialized monographs (03.OF.1–03.OF.9: persistence, privacy, lattices, spectral, etc.)
│
├── 04-research-frontier/          # Stage 04: Research Frontier, Papers, and Doctoral Pathways (10 nodes)
│   ├── research-areas/            # 7 active TCS area dossiers (Flows, Space, HDX, Online, Barriers, Quantum, Evo)
│   ├── research-papers/           # 52 landmark papers analyzed with primary DOIs and replication notes
│   ├── open-problems/             # 18 Level 6 Frontier Research Challenge dossiers
│   └── phd-pathways/              # 18 Level 5 Doctoral Thesis replication assignments
│
├── contacts/                      # Verified Global Academic Contact Directory (120 living researchers across 30 countries & 7 world regions)
│   ├── academic_contacts.md       # Branch-organized academic contact directory with outreach protocols
│   └── academic_contacts.json     # Machine-readable verified contact dataset synchronized with 153-node branch IDs
│
├── slides/                        # Offline presentation system (71 standalone HTML lecture decks + template.html)
│   ├── README.md                  # Master presentation index across Stages 00–04
│   ├── shared/                    # Shared stylesheets, quiz engine, keyboard/touch controller, and base template
│   ├── prerequisites/             # 5 decks for Stage 00 (consolidated + 00a–00d split modules)
│   ├── core-tda/                  # 27 decks for Stage 01 (9 consolidated + 18 modular split decks)
│   ├── advanced-tda/              # 9 decks for Stage 02 (survey + paradigm-specific decks)
│   ├── beyond-tda/                # 27 standalone branch decks (01–27) covering every Stage 03 branch
│   └── research-frontier/         # 3 Stage 04 frontier decks (breakthroughs, Millennium barriers, meta-complexity)
│
├── python/                        # Reference standard-library algorithm implementations
│   ├── __init__.py                # Root package re-exporting 70+ canonical symbols
│   ├── algorithms/                # Categorized algorithmic modules
│   ├── benchmarks/                # Benchmarking suites (e.g. DP vs Dijkstra vs Greedy)
│   ├── examples/                  # Quickstart runnable walkthroughs (quickstart_algorithms.py)
│   └── tools/                     # Repository inspection and verification utilities
│
├── data/                          # Structured JSON data stores (see data/README.md)
│   ├── README.md                  # Dataset schema and validation documentation
│   ├── references.json            # 357 authoritative bibliography records with verified DOIs / URLs
│   ├── timeline.json              # 55 historical algorithmic milestones (c. 300 BCE–2026)
│   ├── study-path.json            # 153 curriculum DAG nodes, 523 typed edges (8 types) & Master Journey metadata
│   └── two-month-roadmap.json     # 8-week (56-day) Two-Month Master Study Roadmap covering 153/153 nodes
│
├── docs/                          # Intellectual provenance, audits, methodology, and roadmap guides
│   ├── README.md                  # Full index of methodology, industrial, bibliography & audit documents
│   ├── two-month-master-roadmap.md # Printable companion to the 8-week (56-day) roadmap in View B
│   ├── projects-catalog.md        # 11 multi-level projects catalog (117h total; 20h Two-Month Core Subset 01–03)
│   ├── bibliography.md            # Master bibliography (357 records) with DOIs and cross-references
│   ├── curriculum-map.md          # Complete prerequisite graph and topic sequencing
│   ├── study-methodology.md       # Cognitive progression framework and level guide (Levels 0–6)
│   ├── industry-applications.md   # Documented real-world industrial engineering applications
│   ├── audit/                     # Release quality, mathematical syntax, lecture readiness & E2E browser audits
│   └── ...                        # Official course material, source inventory, open decisions & gap logs
│
├── tests/                         # Automated unittest suites (see tests/README.md)
│   ├── README.md                  # Test suite index and verification invocation guide
│   ├── test_all_algorithms.py     # Master end-to-end Python syntax, Stage 00–04 & exercise verification
│   ├── test_branches_20_25.py     # Stage 03 Branches 20–25 & Master Study Journey DAG tests
│   ├── test_branches_26_27.py     # Stage 03 Branches 26–27 (Algebraic Complexity & Distributed/MPC Graphs) tests
│   ├── test_m16_projects_and_contacts.py # Projects catalog (11 capstones) & 120-researcher contact verification tests
│   └── test_final_release_readiness.py # Release gate assertions (math, HTML, 153-node DAG, 56-day roadmap)
│
├── history/                       # Append-only chronological mission reports (0001 through 0021)
└── scripts/                       # Integrity verification, dashboard, roadmap & browser E2E tooling
    ├── README.md                  # Complete CLI guide for active tools & archived migration scripts
    ├── build_two_month_roadmap.py # Generates data/two-month-roadmap.json & docs/two-month-master-roadmap.md
    ├── build_yggdrasil_2.py       # Interactive dashboard generator for index.html (Views A, B & C)
    ├── validate_structure.py      # Structural, naming, link, and cleanliness auditor
    ├── validate_math_syntax.py    # Context-aware Markdown/HTML/JSON LaTeX & delimiter validator
    ├── validate_html.py           # Presentation deck (71) and dashboard HTML/tag/link validator
    ├── validate_master_journey.py # 153-node DAG, 56-day roadmap & L5/L6 anchor validator
    ├── verify_yggdrasil_collisions.py # Buchheim-Jünger-Leipert 154-node AABB collision prover (>= 32px)
    ├── verify_all_exercises.py    # Universal exercise code-block verifier across Stages 00–03
    ├── sync_bib_and_ledger.py     # Bibliography and research ledger synchronization checker
    ├── verify_browser_e2e.mjs     # Headless Chromium CDP end-to-end walkthrough & 71-deck DOM renderer check
    └── archive/                   # Archived Milestone 01–14 one-off migration scripts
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

### Features & How to Use Each View
1. **View A — Yggdrasil Complete Algorithmic Universe (`#tab-overview`)**:
   - Fullscreen-capable, aspect-ratio-safe zoom/pan Buchheim-Jünger-Leipert visualization of all **153 canonical nodes** (`154` tree placards including root) and **523 typed relationships** across **8 distinct edge types** (`PREREQUISITE_OF`, `SPECIALIZES_IN`, `GENERALIZES`, `HISTORICALLY_DERIVED_FROM`, `SHARES_MATHEMATICS_WITH`, `APPLIES_TO`, `INTERACTS_WITH`, `UNLOCKS`).
   - Supports semantic zoom (Overview / Intermediate / Full 153 / Subtree Focus), expand/collapse, live search, breadcrumbs, minimap, and clickable inspector links to theory, exercises, solutions, Python engines, and HTML slide decks.
2. **View B — The Two-Month Master Study Roadmap & 153-Node DAG (`#tab-roadmap`, Primary Learning Interface)**:
   - Leads with the interactive **8-Week (56-Day) Two-Month Master Study Roadmap** (also printable at [`docs/two-month-master-roadmap.md`](docs/two-month-master-roadmap.md)) covering `153/153` nodes in strict topological prerequisite order.
   - Features **4 realistic workload scenarios** (`3h/day = 168h`, `4h/day ★ Recommended Default = 224h`, `5h/day = 280h`, `6h/day = 336h`), **Catch-Up adaptive mode** (`All 56 Days`, `Core + Recommended`, `Mandatory Core Only`), **7 progress states** (`Not started`, `In progress`, `Studied`, `Practiced`, `Assessed`, `Mastered`, `Needs review`), **5 separated honest progress meters** (*Curriculum Exposure*, *Exercises Completed*, *Assessments Passed*, *Practical Implementations*, *Demonstrated Mastery* — opening a lecture never marks a topic as mastered), weekly readiness gates, Day 56 9-dimension final assessment, Weeks 9–24 continuation plan, and unified `localStorage` JSON Export/Import/Reset.
   - Companion subtabs provide the 153-node interactive DAG, Common Foundational Trunk & 7 Divergence Gates, Parallel Tracks Matrix (`27` branches + `9` monographs), `12` Integration Milestones & `32` Checkpoints, and `18` Level 5 Thesis Assignments paired with `18` Level 6 Frontier Dossiers.
3. **View C — Historical Algorithmic Timeline (`#tab-timeline`)**:
   - Interactive chronology of **55 landmark milestones** from Euclid (*Elements*, c. 300 BCE) and Turing (1936) through 2022–2026 breakthroughs in almost-linear flows, shortest paths, catalytic space, and elastic hashing, filterable by era and paradigm.

---

## 4. Lecture Presentation Decks (`slides/`)

The repository features **71 standalone offline HTML lecture presentations** across all five stages (see [`slides/README.md`](slides/README.md) for the complete catalog, including modular split decks and all **27 Stage 03 branch decks**) built strictly in accessible, responsive offline HTML5/CSS3/vanilla JS (zero `.pptx` or CDN dependencies). Highlights:

| Stage | Path | Slide Count | Focus Topics |
| :--- | :--- | :---: | :--- |
| **Stage 00** | [`slides/prerequisites/00-foundations-and-data-structures.html`](slides/prerequisites/00-foundations-and-data-structures.html) | 13 | Proof by Induction, Master Theorem, AVL Trees, BFS/DFS, Invariants |
| **Stage 01** | [`slides/core-tda/01-divide-and-conquer.html`](slides/core-tda/01-divide-and-conquer.html) | 14 | Karatsuba, Master Theorem Case Analysis, Closest Pair, BFPRT |
| **Stage 01** | [`slides/core-tda/02-greedy-algorithms.html`](slides/core-tda/02-greedy-algorithms.html) | 14 | Greedy-Stays-Ahead, Exchange Arguments, Matroids, Huffman Coding |
| **Stage 01** | [`slides/core-tda/03-backtracking-and-branch-and-bound.html`](slides/core-tda/03-backtracking-and-branch-and-bound.html) | 14 | Pruning, State Space Trees, Branch-and-Bound, TSP Relaxations |
| **Stage 01** | [`slides/core-tda/04-dynamic-programming.html`](slides/core-tda/04-dynamic-programming.html) | 15 | Optimal Substructure, Memoization vs Tabulation, DAGs, Stratified DP |
| **Stage 01** | [`slides/core-tda/05-linear-programming.html`](slides/core-tda/05-linear-programming.html) | 14 | Standard Form, Simplex Tableau, Duality Theorem, Farkas Lemma, Slackness |
| **Stage 01** | [`slides/core-tda/06-network-flows.html`](slides/core-tda/06-network-flows.html) | 14 | Max-Flow Min-Cut Theorem, Residual Networks, Edmonds-Karp, Dinic |
| **Stage 01** | [`slides/core-tda/07-reductions-and-complexity.html`](slides/core-tda/07-reductions-and-complexity.html) | 14 | P vs NP, Cook-Levin, Karp Reductions (3-SAT $\to$ Clique $\to$ Vertex Cover) |
| **Stage 01** | [`slides/core-tda/08-approximation-algorithms.html`](slides/core-tda/08-approximation-algorithms.html) | 14 | Approximation Ratios, Metric TSP ($3/2$-Christofides), Knapsack FPTAS, LP Rounding |
| **Stage 01** | [`slides/core-tda/09-randomized-algorithms.html`](slides/core-tda/09-randomized-algorithms.html) | 14 | Las Vegas vs Monte Carlo, Tail Bounds, Randomized Quicksort, Karger Min-Cut |
| **Stage 02** | [`slides/advanced-tda/01-advanced-algorithmic-paradigms.html`](slides/advanced-tda/01-advanced-algorithmic-paradigms.html) | 13 | Matroid Intersection, FPT/Treewidth, SDP/SoS, Dynamic Flows, Fine-Grained Complexity |
| **Stage 03** | [`slides/beyond-tda/02-algorithmic-game-theory.html`](slides/beyond-tda/02-algorithmic-game-theory.html) | 12 | Nash Equilibria, PPAD, Smoothness & Price of Anarchy, Mechanisms |
| **Stage 03** | [`slides/beyond-tda/08-information-theory-and-coding.html`](slides/beyond-tda/08-information-theory-and-coding.html) | 12 | Shannon Entropy, Pinsker Inequality, Polar & LDPC Codes, Fano Bounds |
| **Stage 03** | [`slides/beyond-tda/14-computability-theory-and-mathematical-logic.html`](slides/beyond-tda/14-computability-theory-and-mathematical-logic.html) | 15 | Turing Undecidability, Rice Theorem, Parity Games, Curry–Howard |
| **Stage 03** | [`slides/beyond-tda/26-algebraic-complexity-and-tensor-rank.html`](slides/beyond-tda/26-algebraic-complexity-and-tensor-rank.html) | 14 | Arithmetic Circuits, VP vs. VNP, Strassen/Bini Tensor Rank, PIT & GCT |
| **Stage 03** | [`slides/beyond-tda/27-distributed-and-parallel-graph-algorithms.html`](slides/beyond-tda/27-distributed-and-parallel-graph-algorithms.html) | 14 | LOCAL Symmetry Breaking, Luby MIS, CONGEST MST & MPC Graph Exponentiation |
| **Stage 04** | [`slides/research-frontier/01-contemporary-breakthroughs-2022-2026.html`](slides/research-frontier/01-contemporary-breakthroughs-2022-2026.html) | 14 | Almost-Linear Max-Flow ($m^{1+o(1)}$), Directed SSSP, Space Compression & Elastic Hashing |

### Keyboard & Navigation Controls in All Decks
- `ArrowRight` / `Space` / `PageDown`: Next slide.
- `ArrowLeft` / `PageUp`: Previous slide.
- `Home` / `End`: Jump to first / last slide.
- `F`: Toggle Fullscreen mode.
- `N`: Toggle Speaker Notes panel.
- `O`: Toggle Slide Overview grid.
- Toolbar `[⌂ Dashboard]` button: Return directly to [`index.html`](index.html). Touch swipe left/right is supported on mobile viewports.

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

## 6. Pedagogical Exercise Framework & Practice Workflow

Exercises across Stages 00–03 follow a progressive multi-level difficulty model (**15 graded problems per core and multiverse module**):
- **Stages 00–01 (Foundations & Core TDA)**: 15 problems per topic spanning mechanical traces, implementations, structural variants, formal mathematical proofs, and frontier challenges (`problems.md` + `solutions.md`).
- **Stages 02–03 (Advanced TDA & Multiverse Branches 01–27)**: 15 graded exercises per branch across Levels 0–6, separating **problem statements** (`exercises/problems.md`), **3-tier progressive hints** (`exercises/hints.md`, avoiding solution leaks), and **complete reference proofs/code** (`exercises/solutions.md`).

Recommended practice flow:
1. Open the topic's `problems.md` from View B or the module directory.
2. Draft your derivations, proofs, and code in your dedicated notebook inside [`workspace/my-solutions/`](workspace/my-solutions/README.md) (`52` notebooks covering Stages 00–03).
3. Consult `hints.md` only if stuck; verify implementations with the module's companion Python engine before comparing against `solutions.md`.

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
# 1. Structural and link integrity verification (0 broken links)
python3 -B scripts/validate_structure.py

# 2. Mathematical syntax & LaTeX delimiter verification across Markdown/HTML/JSON
python3 -B scripts/validate_math_syntax.py

# 3. HTML presentation (71 decks) and dashboard validation
python3 -B scripts/validate_html.py

# 4. Canonical 153-node DAG, 56-day Two-Month Roadmap & L5/L6 anchor verification
python3 -B scripts/validate_master_journey.py

# 5. Yggdrasil Buchheim-Jünger-Leipert 154-node AABB non-overlap verification (>= 32px)
python3 -B scripts/verify_yggdrasil_collisions.py

# 6. Complete algorithmic, Stage 00–04, Branch 20–27 & release-readiness unit tests
python3 -B -m unittest discover -s tests -v

# 7. All 11 cumulative integrative capstone project test suites
python3 -B workspace/projects/test_all_projects.py -v

# 8. Universal exercise code-block & bibliography/ledger sync verification
python3 -B scripts/verify_all_exercises.py && python3 -B scripts/sync_bib_and_ledger.py --check

# 9. Headless Chromium browser E2E walkthrough (index.html across 3 viewports + all 71 decks)
node scripts/verify_browser_e2e.mjs
```

---

## 9. Research Materials, Bibliography, Contacts & Audit Reports

- **Master Bibliography (`357` verified works)**: [`docs/bibliography.md`](docs/bibliography.md) and machine-readable [`data/references.json`](data/references.json), synchronized with [`research-ledger/ledger.md`](research-ledger/ledger.md).
- **Verified Global Academic Contact Directory (`120` living researchers across `30` countries & `7` world macro-regions: `79` Worldwide International + `41` Latin America)**: [`contacts/academic_contacts.md`](contacts/academic_contacts.md) and [`contacts/academic_contacts.json`](contacts/academic_contacts.json) (zero guessed emails; explicit distinction between email syntax, official public source, and mailbox deliverability; see [`docs/audit/mission-16-contact-verification-report.md`](docs/audit/mission-16-contact-verification-report.md)).
- **Two-Month Study Roadmap & Projects Catalog**: [`docs/two-month-master-roadmap.md`](docs/two-month-master-roadmap.md) (`56` days across `3h/4h/5h/6h` scenarios) and [`docs/projects-catalog.md`](docs/projects-catalog.md) (`11` capstones totaling `117h`, including the `20h` Two-Month Core Subset `01–03`).
- **Release Quality & Verification Reports**: [`docs/audit/final_quality_audit.md`](docs/audit/final_quality_audit.md), [`docs/audit/mathematical_syntax_audit.md`](docs/audit/mathematical_syntax_audit.md), [`docs/audit/lecture_readiness_audit.md`](docs/audit/lecture_readiness_audit.md), and [`docs/audit/end_to_end_validation.md`](docs/audit/end_to_end_validation.md).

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
