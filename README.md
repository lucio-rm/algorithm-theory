# Algorithm Theory

An academic archive and structured theoretical computer science repository combining preserved **FIUBA** university coursework (*Algorithms and Data Structures* and *Theory of Algorithms*) with a five-stage algorithmic curriculum, offline HTML lecture decks, zero-dependency Python implementations, and research frontier dossiers.

---

## Overview

This repository serves two complementary purposes:

1. **University Coursework Archive (FIUBA)**: Preserves original lecture materials, problem guides, Go and Python practical assignments (`TPs`), LaTeX reports, automated-judge (`RPL`) submissions, graded midterms, and solved past final exams from *Algoritmos y Estructuras de Datos (AYED)* and *Teoría de Algoritmos (TDA)*.
2. **Structured Curriculum & Research Knowledge Base**: Organizes algorithmic theory from mathematical prerequisites through graduate paradigms, 27 interdisciplinary branches, 71 offline HTML lecture presentations, an interactive visual dashboard ([`index.html`](index.html)), and a structured **Two-Month Master Study Roadmap** ([`docs/two-month-master-roadmap.md`](docs/two-month-master-roadmap.md)).

---

## Repository Map

```text
teoria-algoritmica/
├── index.html                   # Offline interactive dashboard (View A Yggdrasil + View B Two-Month Roadmap + View C Timeline)
├── 00-1-AYED-FIUBA/             # FIUBA Algorithms & Data Structures archive (Go & Python TPs, guides, midterms, solved finals)
├── 00-0-TDA-FIUBA/              # FIUBA Theory of Algorithms archive (Python TPs + LaTeX reports, RPL, guides, exams)
├── 00-prerequisites/            # Stage 00: Mathematical foundations, core data structures, graph fundamentals
├── 01-core-tda/                 # Stage 01: Nine canonical Theory of Algorithms paradigms
├── 02-advanced-tda/             # Stage 02: Eleven graduate-level algorithmic paradigms
├── 03-beyond-tda/               # Stage 03: 27 interdisciplinary branches + 9 monographs
├── 04-research-frontier/        # Stage 04: Area surveys, 52 paper analyses, 18 PhD pathways, 18 open problems
├── slides/                      # 71 standalone offline HTML5 lecture presentations
├── python/                      # Pure Python 3 standard-library implementations and benchmarks
├── workspace/                   # 52 personal solution notebooks + 11 cumulative Python capstone projects
├── data/                        # Canonical JSON datasets (153-node DAG, 56-day roadmap, 357 references)
├── docs/                        # Navigation guide, curriculum map, printable roadmap, bibliography & audits
├── contacts/                    # Verified global academic contact directory (120 researchers across 30 countries)
└── tests/                       # Automated unittest suites
```

For a detailed directory-by-directory breakdown, see [`docs/REPOSITORY_GUIDE.md`](docs/REPOSITORY_GUIDE.md).

---

## Academic Coursework

- **Teoría de Algoritmos — FIUBA** ([`00-0-TDA-FIUBA/README.md`](00-0-TDA-FIUBA/README.md)): Complete coursework archive containing the Kleinberg & Tardos reference textbook, 31 lecture slide decks, 16 worked proof/reduction handouts, **5/5 completed practical assignments** (`TP0`, `TP1`–`TP3` with compiled LaTeX reports, and Randomized/Automata), **80/126 completed study-guide exercises** across `guia/` and `rpl/` (88 RPL judge implementations in total), and 16 past exam PDFs with midterm and make-up practice solutions.
- **Algoritmos y Estructuras de Datos — FIUBA** ([`00-1-AYED-FIUBA/README.md`](00-1-AYED-FIUBA/README.md)): Foundational prerequisite coursework containing 79 slide decks, the official 7-unit problem guide (`guias.pdf`), **5/5 completed Go and Python practical assignments** (including a full generic Go ADT library and graph CLI), graded midterm records, **6/6 completely solved past final exams (30/30 problems)**, and 100+ completed Go/Python practice exercises.

---

## Learning and Research Structure

| Stage | Directory | Scope |
| :--- | :--- | :--- |
| **Stage 00** | [`00-prerequisites/`](00-prerequisites/README.md) | Mathematical foundations, recurrences, core data structures, graph fundamentals, and diagnostic exercises. |
| **Stage 01** | [`01-core-tda/`](01-core-tda/README.md) | Divide & Conquer, Greedy, Backtracking, Dynamic Programming, Linear Programming, Network Flows, NP-Completeness, Approximation, and Randomized Algorithms. |
| **Stage 02** | [`02-advanced-tda/`](02-advanced-tda/README.md) | Matroids & Submodular Optimization, Parameterized Complexity, Convex/SDP/SoS Hierarchies, Cutting Planes, Nearly-Linear Flows, Online, Dynamic, Streaming, Sublinear, Metric Embeddings, and Fine-Grained Complexity. |
| **Stage 03** | [`03-beyond-tda/`](03-beyond-tda/README.md) | 27 interdisciplinary algorithmic branches (Game Theory, Quantum, Cryptography, Geometry/TDA, RL, Databases, Distributed/MPC, Algebraic Complexity, etc.) and 9 focused monographs. |
| **Stage 04** | [`04-research-frontier/`](04-research-frontier/README.md) | 7 active TCS frontier dossiers, 52 annotated landmark papers, 18 Level 5 doctoral replication pathways, and 18 Level 6 open research challenges. |

Visual and presentation entry points:
- **Interactive Dashboard** ([`index.html`](index.html)): Open locally in any browser for **View A** (153-node Yggdrasil dependency universe), **View B** (interactive 8-week / 56-day Two-Month Master Study Roadmap with progress tracking), and **View C** (55-milestone historical timeline).
- **Offline HTML Lectures** ([`slides/README.md`](slides/README.md)): 71 standalone HTML5 lecture decks covering every stage and all 27 Stage 03 branches.

---

## Where to Start

1. **Reviewing completed university coursework**: Start with [`00-0-TDA-FIUBA/README.md`](00-0-TDA-FIUBA/README.md) and [`00-1-AYED-FIUBA/README.md`](00-1-AYED-FIUBA/README.md) for full inventories and verified completion tables.
2. **Following a structured self-study schedule**: Open [`index.html`](index.html) (View B) or read [`docs/two-month-master-roadmap.md`](docs/two-month-master-roadmap.md).
3. **Studying theory and lectures directly**: Follow [`docs/curriculum-map.md`](docs/curriculum-map.md) alongside the HTML decks in [`slides/README.md`](slides/README.md).
4. **Running Python code and automated tests**: Inspect [`python/__init__.py`](python/__init__.py) and run the verification suite below.

---

## Academic Practice

- **University Exams, Guides, and Practical Assignments**: Archived unmodified in [`00-0-TDA-FIUBA/`](00-0-TDA-FIUBA/README.md) (`tps/`, `guia/`, `rpl/`, `parciales/`) and [`00-1-AYED-FIUBA/`](00-1-AYED-FIUBA/README.md) (`trabajos_practicos/`, `guia/`, `parciales/`, `finales/`).
- **Structured Curriculum Exercises**: Progressive problem sets with separated hints and solutions inside `00-prerequisites/` through `03-beyond-tda/`, paired with 52 personal solution notebooks and 11 cumulative Python capstone projects in [`workspace/`](workspace/README.md).
- **Reference Implementations and Verification**: All modules in [`python/`](python/__init__.py) use only the Python 3 standard library. Run the test suite from the repository root:

```bash
python3 -B -m unittest discover -s tests -v
```

---

## Documentation

| Document | Purpose |
| :--- | :--- |
| [`docs/REPOSITORY_GUIDE.md`](docs/REPOSITORY_GUIDE.md) | Complete directory architecture, learning progression, and quick lookup by goal. |
| [`00-0-TDA-FIUBA/README.md`](00-0-TDA-FIUBA/README.md) | Detailed catalogue and completion inventory for FIUBA *Teoría de Algoritmos*. |
| [`00-1-AYED-FIUBA/README.md`](00-1-AYED-FIUBA/README.md) | Detailed catalogue and completion inventory for FIUBA *Algoritmos y Estructuras de Datos*. |
| [`docs/two-month-master-roadmap.md`](docs/two-month-master-roadmap.md) | Printable 8-week (56-day) study plan with workload scenarios and assessments. |
| [`docs/curriculum-map.md`](docs/curriculum-map.md) | Prerequisite graph and topic sequencing across all 153 canonical nodes. |
| [`docs/projects-catalog.md`](docs/projects-catalog.md) | Catalog of 11 cumulative multi-level Python projects. |
| [`docs/bibliography.md`](docs/bibliography.md) | Master bibliography indexing 357 verified textbooks, papers, and DOIs. |
| [`contacts/academic_contacts.md`](contacts/academic_contacts.md) | Verified global directory of 120 researchers across 30 countries. |
| [`docs/README.md`](docs/README.md) | Full index of methodology, industrial applications, and technical audit reports. |

---

## Repository Maintenance

This repository follows a preservation-first policy: original FIUBA coursework, assignment statements, student implementations, exams, and compiled reports are preserved unmodified alongside the structured English curriculum. Public-facing documentation, reference code, and HTML lectures are distributed under the [MIT License](LICENSE).
