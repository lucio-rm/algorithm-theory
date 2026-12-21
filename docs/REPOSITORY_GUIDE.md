# Repository Navigation and Architecture Guide

This guide documents the complete layout of the repository, explains the role of every top-level directory, clarifies how preserved FIUBA university coursework connects to the structured multi-stage curriculum, and identifies internal maintenance directories that ordinary visitors can safely ignore.

---

## 1. Top-Level Directory Map

```text
teoria-algoritmica/
├── index.html                   # Offline interactive dashboard (View A Yggdrasil, View B 8-Week Roadmap, View C Timeline)
├── README.md                    # Concise public landing page
├── LICENSE                      # MIT License
│
├── 00-1-AYED-FIUBA/             # University coursework archive: Algorithms & Data Structures (FIUBA, Go & Python)
├── 00-0-TDA-FIUBA/              # University coursework archive: Theory of Algorithms (FIUBA, Python & LaTeX)
│
├── 00-prerequisites/            # Stage 00: Mathematical foundations, core data structures, graph fundamentals
├── 01-core-tda/                 # Stage 01: Nine canonical Theory of Algorithms design & complexity paradigms
├── 02-advanced-tda/             # Stage 02: Eleven graduate-level algorithmic paradigms
├── 03-beyond-tda/               # Stage 03: 27 interdisciplinary branches + 9 specialized monographs
├── 04-research-frontier/        # Stage 04: Frontier area surveys, 52 paper analyses, 18 PhD pathways, 18 open problems
│
├── slides/                      # 71 standalone offline HTML5 lecture presentations
├── workspace/                   # Student practice notebooks (52 modules) + 11 cumulative Python capstone projects
├── python/                      # Zero-dependency Python 3 standard-library algorithm package & benchmarks
├── tests/                       # Automated unittest verification suites
├── data/                        # Canonical JSON datasets (153-node DAG, 56-day roadmap, 357 references, timeline)
├── docs/                        # Curriculum maps, printable roadmap, project catalog, bibliography & quality audits
├── contacts/                    # Verified global academic contact directory (120 researchers across 30 countries)
├── research-ledger/             # Source provenance and bibliographic verification ledger
├── scripts/                     # Dashboard builders, roadmap generators, and automated quality validators
│
└── [Internal maintenance]       # AGENTS.md, .agents/, state.md, roadmap.md, history/ (see Section 5)
```

---

## 2. Role of Every Top-Level Directory

| Directory / File | Category | Role and Primary Contents | Audience |
| :--- | :--- | :--- | :--- |
| [`index.html`](../index.html) | Interactive UI | Self-contained offline HTML5/CSS3/JS dashboard featuring **View A** (153-node Yggdrasil knowledge graph with 523 typed edges), **View B** (interactive 8-week / 56-day Two-Month Master Study Roadmap with progress tracking), and **View C** (55-milestone historical timeline). | All visitors |
| [`00-1-AYED-FIUBA/`](../00-1-AYED-FIUBA/README.md) | University Coursework | Preserved FIUBA *Algoritmos y Estructuras de Datos* coursework: 5 completed Go/Python practical assignments (including generic Go ADT library), 79 lecture decks, official problem guide (`guias.pdf`), graded midterms, 6 completely solved past final exams (30/30 problems), and 100+ Go/Python practice drills. | Students & reviewers |
| [`00-0-TDA-FIUBA/`](../00-0-TDA-FIUBA/README.md) | University Coursework | Preserved FIUBA *Teoría de Algoritmos* coursework: Kleinberg & Tardos textbook, 31 lecture decks, 16 worked proof/reduction PDFs, 5 completed practical assignments (3 with compiled LaTeX PDF reports), 80/126 completed guide exercises across `guia/` and `rpl/`, 88 RPL judge implementations, and 16 past exam PDFs with practice solutions. | Students & reviewers |
| [`00-prerequisites/`](../00-prerequisites/README.md) | Structured Curriculum | Stage 00 foundations: mathematical proof techniques, recurrences, core data structures, graph foundations, elementary algorithms, and diagnostics (5 canonical nodes). | New students |
| [`01-core-tda/`](../01-core-tda/README.md) | Structured Curriculum | Stage 01 Core Theory of Algorithms: 9 canonical paradigms (Divide & Conquer, Greedy, Backtracking, Dynamic Programming, Linear Programming, Network Flows, Reductions & Complexity, Approximation, Randomized Algorithms). | Undergraduate / Core |
| [`02-advanced-tda/`](../02-advanced-tda/README.md) | Structured Curriculum | Stage 02 Advanced Theory of Algorithms: 11 modules covering Matroids & Submodular Optimization, Parameterized Algorithms & Treewidth, Convex/SDP/SoS Hierarchies, Cutting Planes, Nearly-Linear Flows, Online & Learning-Augmented Algorithms, Dynamic Graphs, Streaming, Sublinear Property Testing, Metric Embeddings, and Fine-Grained Complexity. | Advanced / Graduate |
| [`03-beyond-tda/`](../03-beyond-tda/README.md) | Structured Curriculum | Stage 03 Interdisciplinary Multiverse: 27 specialized branch trees (`branches/01`–`27`, spanning algorithmic game theory, quantum, cryptography, TDA, RL, databases, distributed/MPC graphs, algebraic complexity, etc.) and 9 focused monographs (`other-fields/`). | Graduate / Specialized |
| [`04-research-frontier/`](../04-research-frontier/README.md) | Research Frontier | Stage 04 Scientific Frontier: 7 active TCS area dossiers, 52 annotated landmark papers, 18 Level 5 doctoral replication pathways, and 18 Level 6 open research challenge dossiers. | Doctoral / Research |
| [`slides/`](../slides/README.md) | Lectures | 71 standalone offline HTML5 lecture presentations (Stages 00–04, including modular Stage 01 decks and all 27 Stage 03 branch decks) with keyboard navigation, speaker notes, and self-check quizzes. | All students |
| [`workspace/`](../workspace/README.md) | Practice & Projects | Personal student laboratory containing 52 solution notebooks (`my-solutions/`), notes/cheatsheets (`notes-and-questions/`), Python sandbox (`sandbox/`), and 11 cumulative integrative Python capstone projects (`projects/01`–`11`). | Active learners |
| [`python/`](../python/__init__.py) | Source Code | Pure Python 3 standard-library package (zero external dependencies) exporting canonical algorithm implementations, benchmarks (`benchmarks/`), and runnable quickstart examples (`examples/`). | Engineers & learners |
| [`tests/`](../tests/README.md) | Verification | Automated `unittest` suites covering algorithm correctness, Stage 00–04 modules, Branches 20–27, integrative projects, contact integrity, and release-readiness gates. | Maintainers & learners |
| [`data/`](../data/README.md) | Structured Data | Canonical JSON source of truth: `study-path.json` (153 nodes, 523 typed edges), `two-month-roadmap.json` (56-day curriculum), `references.json` (357 verified works), and `timeline.json` (55 milestones). | Tooling & researchers |
| [`docs/`](README.md) | Documentation | Architectural maps ([`curriculum-map.md`](curriculum-map.md)), printable roadmap ([`two-month-master-roadmap.md`](two-month-master-roadmap.md)), capstone index ([`projects-catalog.md`](projects-catalog.md)), master bibliography ([`bibliography.md`](bibliography.md)), industrial applications, and technical audit reports (`audit/`). | All visitors |
| [`contacts/`](../contacts/academic_contacts.md) | Academic Reference | Verified global directory of 120 living researchers across 30 countries and 7 world regions, with official affiliations, verified public links, and outreach protocols. | Researchers |
| [`research-ledger/`](../research-ledger/ledger.md) | Research Provenance | Traceable source ledger recording investigated literature, bibliographic verification metadata, and synchronization with `data/references.json`. | Researchers |
| [`scripts/`](../scripts/README.md) | Automation Tooling | Python and Node.js utilities for generating `index.html`, building roadmap/bibliography artifacts, and validating structure, LaTeX/math syntax, HTML decks, and exercises. | Maintainers |

---

## 3. Intended Learning Progression

The repository connects authentic university coursework with a continuous five-stage theoretical progression:

1. **Foundations (`00-1-AYED-FIUBA/` + `00-prerequisites/`)**: Build fluency in discrete proofs, recurrence relations, abstract data types (Go/Python), sorting, hashing, balanced trees, heaps, and elementary graph algorithms.
2. **Core Theory of Algorithms (`00-0-TDA-FIUBA/` + `01-core-tda/`)**: Master the nine classical algorithm design and complexity paradigms through both FIUBA practical assignments/exams and the structured English theory, exercises, and HTML lectures.
3. **Advanced Paradigms (`02-advanced-tda/`)**: Progress to modern combinatorial optimization, parameterized complexity, convex relaxations, streaming/sublinear models, online algorithms, metric embeddings, and fine-grained lower bounds.
4. **Interdisciplinary Specialization (`03-beyond-tda/`)**: Branch independently into any of the 27 specialized fields and 9 monographs after clearing the prerequisite gates documented in [`curriculum-map.md`](curriculum-map.md).
5. **Research Frontier (`04-research-frontier/`)**: Engage with contemporary landmark papers (through 2026), Level 5 doctoral paper replications, and Level 6 open problems.

For a structured 8-week breadth-and-core-depth schedule across all 153 canonical nodes, open **View B** in [`index.html`](../index.html) or follow the printable guide in [`two-month-master-roadmap.md`](two-month-master-roadmap.md).

---

## 4. Quick Lookup by Goal

| If you want to... | Go here |
| :--- | :--- |
| **Start studying from Day 1 with a concrete schedule** | Open [`index.html`](../index.html) (View B) or read [`two-month-master-roadmap.md`](two-month-master-roadmap.md). |
| **Explore the full topic dependency graph visually** | Open [`index.html`](../index.html) (View A — Yggdrasil) or read [`curriculum-map.md`](curriculum-map.md). |
| **Review preserved FIUBA university coursework, TPs, and exams** | Read [`00-0-TDA-FIUBA/README.md`](../00-0-TDA-FIUBA/README.md) and [`00-1-AYED-FIUBA/README.md`](../00-1-AYED-FIUBA/README.md). |
| **Study standalone HTML lecture decks** | Browse [`slides/README.md`](../slides/README.md). |
| **Solve graded exercises (with separate hints and solutions)** | Use `exercises/` inside `00-prerequisites/`–`03-beyond-tda/` and write work in [`workspace/my-solutions/`](../workspace/my-solutions/README.md). |
| **Build multi-stage Python capstone projects** | Consult [`projects-catalog.md`](projects-catalog.md) and [`workspace/projects/`](../workspace/README.md). |
| **Run Python algorithm implementations and unit tests** | Inspect [`python/__init__.py`](../python/__init__.py) and [`tests/README.md`](../tests/README.md); run `python3 -B -m unittest discover -s tests -v`. |
| **Consult verified literature, papers, and academic researchers** | Browse [`bibliography.md`](bibliography.md), [`04-research-frontier/`](../04-research-frontier/README.md), and [`contacts/academic_contacts.md`](../contacts/academic_contacts.md). |

---

## 5. Internal & Maintenance Files (Optional for Visitors)

Several root files and directories exist to support automated repository maintenance, documentation synchronization, and historical change provenance. **Ordinary students and external visitors can ignore them**:

- `roadmap.md` and `state.md`: Internal maintenance records tracking repository-level workstreams, milestones, and validation snapshots.
- `history/`: Append-only chronological maintenance logs documenting past repository construction passes.
- `AGENTS.md` and `.agents/`: Repository workflow instructions and tool configuration files kept at their required root paths so existing automation and validation scripts continue to function without broken references.

*Transparency note*: Omitting these files from the primary public landing page (`README.md`) keeps visitor navigation focused on academic study; however, because they are tracked in Git, they remain publicly accessible in a public Git repository.
