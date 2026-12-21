# Teoría de Algoritmos (TDA) — FIUBA Coursework Archive

> Original archive note preserved from the initial README: *"Teoría de Algoritmos. — P = NP."*

## Overview

This directory preserves the coursework, lecture materials, reference textbook, problem guides, automated-judge (`RPL`) submissions, graded practical assignments (`TPs`), and exam preparation materials for **Teoría de Algoritmos (TDA)** at the Faculty of Engineering, University of Buenos Aires (**FIUBA**).

The course covers classical algorithm design paradigms and computational complexity: Divide and Conquer, Greedy Algorithms, Backtracking, Dynamic Programming, Linear Programming, Network Flows, Polynomial Reductions and NP-Completeness, Approximation Algorithms, Randomized Algorithms, Automata, and Computability.

Within the broader repository, this directory serves as the authentic university coursework archive alongside the structured English curriculum in [`../01-core-tda/`](../01-core-tda/README.md). Prerequisite coursework in data structures and foundational algorithms is archived in [`../00-1-AYED-FIUBA/`](../00-1-AYED-FIUBA/README.md).

---

## Directory Guide

| Path | Tracked Files | Contents and Purpose |
| :--- | :---: | :--- |
| Root files | 8 | Course reference textbook (`Algorithm_Design-Kleinberg-Tardos.pdf`), official exam grading criteria PDF, English/Spanish complexity cheat-sheets, `2026C1` difficult-topics chart, `LICENSE`, `.gitignore`, and this `README.md`. |
| [`clases/`](clases/) | 55 | Official lecture materials organized into `prePRIMERparcial/` (intro, induction/graph proofs, D&C, greedy, backtracking, dynamic programming), `preSEGUNDOparcial/` (linear programming, network flows, reductions, complexity classes, PSPACE, approximation, randomized algorithms, computability), `ejemplos_demostraciones/` (16 worked proof and NP-completeness reduction PDFs), 6 DP/approximation `.xlsx` tabular traces, and 1 Python class demo (`06b - Sudoku.py`). |
| [`ejemplos/`](ejemplos/) | 53 | **Course-provided reference implementations and proof handouts** (not student exercise submissions): 18 non-empty Python files across `backtracking/`, `dyc/`, `geneticos/`, `mochila/`, and `pl/` (PuLP models), 1 Jupyter notebook (`cuadrados_minimos.ipynb`), 11 Markdown proof/reduction notes with 8 PNG diagrams, 10 `.txt` files (9 sample inputs + `requirements.txt`), 2 empty placeholder files (`subsetsum.py`, `__init__.py`), and 3 `.gitignore` files. |
| [`enunciadoTPsC1/`](enunciadoTPsC1/) | 5 | Official assignment specifications for `TP0`, `TP1`, `TP2`, `TP3`, and the Randomized Algorithms & Automata assignment (`algoRandomAutoC1.txt`). |
| [`guia/`](guia/) | 137 | Official problem statements (`enunciados_*.txt`) and local student workspace across 7 topical units (`1_dyc`, `2_greedy`, `3_backtracking`, `4_pd`, `5_pl`, `6_networkFlow`, `7_reducciones`), plus `ds/grafo.py` (graph ADT stub). Many guide problems left as stubs here were implemented directly in `rpl/`. |
| [`rpl/`](rpl/) | 90 | Student Python submissions for FIUBA's **RPL** automated online judge: 88 completed exercise implementations across 10 tracks (`0_grafos`, `0_tp0`, `1_dYc`, `2_greedy`, `3_backtracking`, `4_pd`, `5_pl`, `6_redes`, `7_algoRandom`, `8_automatas`), plus `3_backtracking/grafo.py` and `4_pd/enunciados_pd.txt`. |
| [`tps/`](tps/) | 326 | Complete practical assignment codebases (`1_tp1/`, `2_tp2/`, `3_tp3/`) with CLI entry points, unit tests, benchmark notebooks (`mediciones.ipynb`), test datasets, LaTeX report sources, compiled `informe.pdf` deliverables, and completion log [`tps/README.md`](tps/README.md). |
| [`parciales/`](parciales/) | 112 | 16 past midterm and make-up exam PDFs, 1 exam image (`C2_2026_11-11.jpeg`), `calculador_nota.py`, exam-by-exam practice directories (`1_Parcial1/`, `2_Parcial2/`), and `recu_all/` (45 targeted make-up drill exercises plus `plan.md`). |
| [`latex/`](latex/) | 1 | `queHacer.txt` — local TeX Live / `latexmk` setup notes used when compiling practical assignment reports. |
| [`niveles/`](niveles/) | 8 | Early personal curriculum directory skeleton (`pre-tda/`, `tda/`, `post-tda/`) preserved via 8 zero-byte `basura.py` keeper files; superseded by the root `00-prerequisites/` through `04-research-frontier/` architecture. |

*Note on gitignored local build files*: The working tree also preserves gitignored LaTeX auxiliary output directories (`tps/{1_tp1,2_tp2,3_tp3}/informe/build/`) and a local Python virtual environment and LaTeX build directory under `guia/4_pd/ej18/`. These are excluded from Git tracking via `.gitignore`.

---

## Academic Material Inventory

Total Git-tracked files in `00-0-TDA-FIUBA/`: **795** (excluding untracked `.gitignore` build directories).

| Category | Count | Location and Details |
| :--- | :---: | :--- |
| Reference textbook & exam rubric PDFs | 2 | `Algorithm_Design-Kleinberg-Tardos.pdf` (44.86 MB) and `Criterios Generales Exámenes - Teoría de Algoritmos.pdf`. |
| Visual reference charts | 3 | `ENG_Cota_algoritmica_y_tiempos.png`, `ESP_Cota_algoritmica_y_tiempos.png`, `temas_dificiles2026C1.png`. |
| Lecture slide decks (`.pptx`) | 31 | `clases/prePRIMERparcial/` (16), `clases/preSEGUNDOparcial/` (14), `clases/24a - Autómatas.pptx` (1). |
| Lecture & proof-handout PDFs | 17 | `clases/24b - Computabilidad y Máquinas de Turing.pdf` (1) and `clases/ejemplos_demostraciones/` (16: 3 D&C, 5 Greedy, 8 NP-completeness reductions). |
| Spreadsheet tabular traces (`.xlsx`) | 6 | Dynamic Programming and Approximation table traces in `clases/` (`09a/09b`, `09c`, `10b`, `11b`, `22b`). |
| Course reference examples (`ejemplos/`) | 38 | 18 non-empty Python files, 1 `.ipynb` notebook, 11 Markdown proof notes, and 8 PNG reduction diagrams provided by the course staff (counted separately from student work; plus 10 `.txt` files, 2 empty `.py` files, and 3 `.gitignore` = 53 tracked files). |
| Practical assignment specifications | 5 | `enunciadoTPsC1/`: `tp0C1.txt`, `tp1C1.txt`, `tp2C1.txt`, `tp3C1.txt`, `algoRandomAutoC1.txt`. |
| Full practical assignment repositories + compiled PDFs | 3 | `tps/1_tp1/`, `tps/2_tp2/`, `tps/3_tp3/` (each with source code, tests, notebooks, and compiled PDF report; `TP0` and Randomized/Automata were delivered via `rpl/`). |
| Numbered study-guide exercises (`guia/`) | 126 | Across 7 topical units (`enunciados_*.txt`), plus 3 course-solved `ejResuelto` reference scripts (units 1–3). |
| RPL automated-judge exercise scripts (`rpl/`) | 88 | Completed student Python implementations across 10 tracks (plus 1 graph helper module and 1 statements file). |
| Past exam PDFs (`parciales/`) | 16 | 7 Midterm 1 PDFs (28 problems), 7 Midterm 2 PDFs (27 problems), and 2 integrative 2026C2 PDFs (10 problems) = **65 exam problems**, plus 1 exam photo JPEG. |
| Exam & make-up practice slots (`parciales/`) | 93 | 24 slots in `1_Parcial1/`, 24 slots in `2_Parcial2/`, and 45 targeted drill exercises in `recu_all/`. |

---

## Exercise and Completed-Work Tracking

Status definitions used strictly throughout this catalogue:

- **`Completed`**: A complete implementation, full mathematical/ILP formulation, or verified deliverable is present in the repository.
- **`Partially completed`**: Substantive student work, notes, or draft formulations exist, but the solution is incomplete or explicitly contains unresolved questions.
- **`Statement only`**: The problem statement or an empty/template placeholder file is present, with no student solution.
- **`Unknown`**: Existing files do not allow reliable determination of completion status.

Course-provided reference materials (`ejemplos/`, `clases/ejemplos_demostraciones/`, and the 3 `ejResuelto` files in `guia/`) are **excluded** from student completion totals.

To avoid double-counting, the **88 completed RPL exercise scripts** in `rpl/` partition into three disjoint groups: **69** solve numbered guide problems in Units 1–6 (counted once in the Study Guide row), **9** fulfill Practical Assignments (`2` in `rpl/0_tp0`, `1` in `rpl/7_algoRandom`, and `6` in `rpl/8_automatas`, counted once in the Practical Assignments row), and **10** are standalone extra RPL exercises (`7` in `rpl/0_grafos`, `rpl/1_dYc/ej00.py`, `rpl/2_greedy/ej07b.py`, and `rpl/4_pd/ej17.py`).

### Summary of Verifiable Student Work

| Material | Available | Completed | Partially completed | Statement only | Completion evidence | Notes |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| Practical Assignments (`TP0`–`TP3` + Randomized/Automata) | 5 | 5 | 0 | 0 | Codebases, test suites, compiled LaTeX PDFs, `rpl/` tracks, [`tps/README.md`](tps/README.md) | `TP1` and `TP2` logged with grade `10`; `TP0` and `TP3` marked completed in `tps/README.md`; Randomized & Automata requirements satisfied in `rpl/7_algoRandom` + `rpl/8_automatas` (date window listed in `tps/README.md` without checkmark). |
| Study Guide Units 1–7 (combined `guia/` + `rpl/`) | 126 | 80 | 0 | 46 | Runnable `.py` solutions in `guia/` and `rpl/`, plus written proofs/ILP models in `guia/2_greedy` and `guia/5_pl` | Units 3, 4, and 6 were primarily coded in `rpl/`; `guia/` retains statement stubs for those units. Excludes 3 course-solved `ejResuelto` files. `guia/4_pd/ej18.py` contains a single unexecuted syntax typo on line 319 preserved unmodified. |
| Standalone RPL Tracks (outside guide units 1–7 and TPs) | 10 | 10 | 0 | 0 | `rpl/0_grafos/ej01..07.py`, `rpl/1_dYc/ej00.py`, `rpl/2_greedy/ej07b.py`, `rpl/4_pd/ej17.py` | Disjoint from the 69 guide RPL scripts and 9 TP RPL scripts (69 + 9 + 10 = 88 total completed RPL exercise scripts). |
| Midterm 1 Past Exams (`parciales/1_Parcial1/`) | 28 | 12 | 0 | 16 | 12 Python solutions with complexity analysis across `1_PC1_2025`, `2_RC1_2025`, `5_PC1_2026` | 12 zero-byte slots (`3_PC2_2025`, `4_RC2_2025`, `6_RC1_2026`) + 4 problems in `7_29-09-2026_PC2.pdf`. |
| Midterm 2 Past Exams (`parciales/2_Parcial2/`) | 27 | 7 | 4 | 16 | 6 Python solutions + 1 multi-pass written ILP model (`Completed`); 4 draft ILP/reduction files (`Partially completed`) | `6_RC1_2026/ej1` is classified as `Partially completed` because the student's own model was incomplete and followed by a classmate's Slack reference. `3_PC2_2025/ej2` and `5_PC1_2026/ej2` target paper-exam `Grafo` pseudocode and contain minor keyword-argument syntax typos preserved unmodified. |
| Integrative 2026C2 Exams (`parciales/parcial-2026c2-*.pdf`) | 10 | 0 | 0 | 10 | Statement PDFs only (`parcial-2026c2-3.pdf`, `parcial-2026c2-4.pdf`) | Archived as reference exam statements. |
| Make-Up Drill Sets (`parciales/recu_all/`) | 45 | 26 | 2 | 17 | 8 written ILP models + 18 Python solutions (`Completed`); 2 partial draft/note files (`Partially completed`) | Targeted review exercises organized by paradigm (`0_PL` through `4_reducciones`). |

### Detailed Breakdown: Practical Assignments (`enunciadoTPsC1/` and `tps/`)

| Assignment | Specification | Implementation & Deliverables | Completion Status | Evidence |
| :--- | :--- | :--- | :---: | :--- |
| **TP0** — Introductory RPL Algorithms (Logarithmic Search & Graph Bipartiteness) | [`enunciadoTPsC1/tp0C1.txt`](enunciadoTPsC1/tp0C1.txt) | [`rpl/0_tp0/`](rpl/0_tp0/) (`ej1.py`, `ej2.py`) | `Completed` | Unimodal binary search (`ej1.py`) and BFS bipartiteness check (`ej2.py`) implemented; marked completed in [`tps/README.md`](tps/README.md). |
| **TP1** — Greedy Algorithms (Two-Player Coin Game) | [`enunciadoTPsC1/tp1C1.txt`](enunciadoTPsC1/tp1C1.txt) | [`tps/1_tp1/`](tps/1_tp1/) (`tp1`, `algoritmo.py`, `test.py`, `mediciones.ipynb`, 12 test datasets, LaTeX report) | `Completed` | Full runnable CLI, benchmarks, compiled [`informe.pdf`](tps/1_tp1/informe.pdf); logged grade `10` in `tps/README.md`. |
| **TP2** — Dynamic Programming | [`enunciadoTPsC1/tp2C1.txt`](enunciadoTPsC1/tp2C1.txt) | [`tps/2_tp2/`](tps/2_tp2/) (`tp2`, `utils/`, `test.py`, `mediciones.ipynb`, 17 test datasets, LaTeX report) | `Completed` | Bottom-up, top-down, and greedy comparisons, compiled [`informe.pdf`](tps/2_tp2/informe/informe.pdf); logged grade `10` in `tps/README.md`. |
| **TP3** — NP-Completeness, Backtracking, ILP & Approximation | [`enunciadoTPsC1/tp3C1.txt`](enunciadoTPsC1/tp3C1.txt) | [`tps/3_tp3/`](tps/3_tp3/) (`tp3`, `utils/{backtracking,pl,aproximaciones,validador}.py`, `generador.py`, 192 benchmark files, LaTeX report) | `Completed` | Exact/ILP/approximation solvers, validator, compiled [`informe.pdf`](tps/3_tp3/informe/informe.pdf); marked completed in `tps/README.md`. |
| **Randomized Algorithms & Automata** | [`enunciadoTPsC1/algoRandomAutoC1.txt`](enunciadoTPsC1/algoRandomAutoC1.txt) | [`rpl/7_algoRandom/ej01.py`](rpl/7_algoRandom/ej01.py) & [`rpl/8_automatas/`](rpl/8_automatas/) (`ej_automatas0..5.py`) | `Completed` | Specification requires 1 randomized exercise + 5 automata exercises (excluding `automatas0`); 1 randomized π-estimation algorithm + 5 required automata (plus warmup `ej_automatas0.py`) implemented in `rpl/` (`tps/README.md` lists the date window without a checkmark). |

### Detailed Breakdown: Study Guide Units (`guia/` + `rpl/`)

| Unit | Guide Exercises | Completed (`guia/` + `rpl/`) | Statement Only | Course-Solved Ref | Evidence and Verification Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `1_dyc` — Divide & Conquer | 17 | 17 | 0 | 1 (`ejResuelto.py`) | `ej2..ej17.py` completed in `guia/1_dyc/`; `Ej. 1` has partial notes in `guia/1_dyc/ej1.py` and a complete Python solution in `rpl/1_dYc/ej01.py`. |
| `2_greedy` — Greedy Algorithms | 17 | 16 | 1 (`ej17.py`) | 1 (`ejercicioResuelto.py`) | 12 Python implementations (`ej4, ej6..16.py` in `guia/` and `rpl/`) + 4 complete written proofs/traces (`ej1..ej3.py`, `ej5.py` Huffman trace). |
| `3_backtracking` — Backtracking | 19 | 18 | 1 (`Ej. 19`) | 1 (`ejResuelto.py`) | `ej1..ej18.py` completed in `rpl/3_backtracking/` (+ `grafo.py`); `guia/3_backtracking/` holds 19 empty stubs. |
| `4_pd` — Dynamic Programming | 18 | 17 | 1 (`guia/4_pd/ej17.py`) | 0 | `ej1..ej16.py` completed in `rpl/4_pd/`; `ej18.py` completed in `guia/4_pd/ej18.py` (409 lines with recurrence, reconstruction & complexity analysis; contains one unexecuted chained-assignment syntax typo `d = p+1 = 1` on line 319 preserved unmodified). `guia/4_pd/ej17.py` (Euler series) is statement-only (`rpl/4_pd/ej17.py` solves an additional non-guide DP problem). |
| `5_pl` — Linear Programming | 13 | 8 | 5 (`ej9..ej13.py`) | 0 | `ej1..ej8.py` contain complete written ILP formulations in `guia/5_pl/`; `ej2`, `ej3`, and `ej8` also have runnable PuLP code in `rpl/5_pl/`. `ej9..ej13.py` have empty `"planteo:"` placeholders. |
| `6_networkFlow` — Network Flows | 17 | 4 | 13 | 0 | `ej6`, `ej7`, `ej10`, `ej14` completed in `rpl/6_redes/`; all 17 files in `guia/6_networkFlow/` contain empty `"planteo:"` placeholders. |
| `7_reducciones` — Reductions & NP-Completeness | 25 | 0 | 25 | 0 | All `ej01..ej25.py` files contain problem statements with empty `"planteo:"` placeholders. |
| **Total (Units 1–7)** | **126** | **80** | **46** | **3** | **63.5% of numbered guide exercises verifiably completed across `guia/` and `rpl/`.** |

### Detailed Breakdown: Exam and Make-Up Practice (`parciales/`)

| Practice Area | Folder | Available | Completed | Partially completed | Statement only | Evidence |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| Midterm 1 | `1_Parcial1/` (`7` PDFs) | 28 | 12 | 0 | 16 | `1_PC1_2025` (4/4), `2_RC1_2025` (4/4), `5_PC1_2026` (4/4) solved in Python; `3_PC2_2025`, `4_RC2_2025`, `6_RC1_2026` (12 zero-byte files) and `7_29-09-2026_PC2.pdf` (4) are statement-only. |
| Midterm 2 | `2_Parcial2/` (`7` PDFs) | 27 | 7 | 4 | 16 | Completed: 6 Python scripts (`1_PC1_2025/ej2`, `3_PC2_2025/ej2`, `5_PC1_2026/ej2,ej3`, `6_RC1_2026/ej2,ej3`, with paper-exam `Grafo(dirigido=True, ...)` syntax typos in `3_PC2_2025/ej2` and `5_PC1_2026/ej2`) + 1 multi-pass written ILP model (`3_PC2_2025/ej1`). Partially completed: `2_RC1_2025/ej1`, `2_RC1_2025/ej3` (general reduction template), `5_PC1_2026/ej1`, and `6_RC1_2026/ej1` (incomplete student ILP followed by classmate Slack reference). |
| Integrative Exams | `parcial-2026c2-{3,4}.pdf` | 10 | 0 | 0 | 10 | Statement PDFs only. |
| Make-Up: Linear Programming | `recu_all/0_PL/` | 10 | 8 | 0 | 2 | `ej_pl01..08.py` complete written ILP formulations; `ej_pl09..10.py` statement-only. |
| Make-Up: Greedy | `recu_all/1_greedy/` | 10 | 7 | 1 | 2 | `ej_greedy01..04, 06..08.py` Python solutions; `ej_greedy05.py` partial study notes + unfinished 2nd attempt; `ej_greedy09..10.py` statement-only. |
| Make-Up: Divide & Conquer | `recu_all/2_dyc/` | 10 | 2 | 1 | 7 | `ej_dyc01..02.py` Python solutions; `ej_dyc03.py` partial recurrence notes; `ej_dyc04..10.py` statement-only. |
| Make-Up: Backtracking | `recu_all/3_BT/` | 10 | 9 | 0 | 1 | `ej_bt01..09.py` Python solutions; `ej_bt10.py` statement-only. |
| Make-Up: Reductions | `recu_all/4_reducciones/` | 5 | 0 | 0 | 5 | `ej_red01..05.py` statement-only (`"planteo:"` placeholders). |

---

## Important Resources

- **Primary Textbook**: [`Algorithm_Design-Kleinberg-Tardos.pdf`](Algorithm_Design-Kleinberg-Tardos.pdf) — Jon Kleinberg and Éva Tardos, *Algorithm Design*, the primary reference text for FIUBA TDA.
- **Exam Evaluation Standards**: [`Criterios Generales Exámenes - Teoría de Algoritmos.pdf`](Criterios%20Generales%20Exámenes%20-%20Teoría%20de%20Algoritmos.pdf) — official grading rubric detailing proof, complexity, and correctness expectations.
- **Complexity Quick References**: [`ENG_Cota_algoritmica_y_tiempos.png`](ENG_Cota_algoritmica_y_tiempos.png), [`ESP_Cota_algoritmica_y_tiempos.png`](ESP_Cota_algoritmica_y_tiempos.png), and [`temas_dificiles2026C1.png`](temas_dificiles2026C1.png).
- **Worked Proof & Reduction Handouts**: [`clases/ejemplos_demostraciones/`](clases/ejemplos_demostraciones/) — 16 official PDF walkthroughs covering D&C, Greedy proofs, and NP-completeness reductions.
- **Compiled Practical Assignment Reports**: [`tps/1_tp1/informe.pdf`](tps/1_tp1/informe.pdf), [`tps/2_tp2/informe/informe.pdf`](tps/2_tp2/informe/informe.pdf), and [`tps/3_tp3/informe/informe.pdf`](tps/3_tp3/informe/informe.pdf).

---

## Recommended Navigation

1. **Start with the syllabus and grading rubric**: Read `Criterios Generales Exámenes` and skim the slide progression in [`clases/prePRIMERparcial/`](clases/prePRIMERparcial/) and [`clases/preSEGUNDOparcial/`](clases/preSEGUNDOparcial/).
2. **Review worked proofs and reference code**: Study [`clases/ejemplos_demostraciones/`](clases/ejemplos_demostraciones/) and the course-provided examples in [`ejemplos/`](ejemplos/).
3. **Inspect completed practical assignments**: Review the three major projects and compiled LaTeX reports in [`tps/1_tp1/`](tps/1_tp1/), [`tps/2_tp2/`](tps/2_tp2/), and [`tps/3_tp3/`](tps/3_tp3/).
4. **Explore exercise practice**: Compare statements in [`guia/`](guia/) with completed automated-judge implementations in [`rpl/`](rpl/).
5. **Review exam preparation**: Inspect past exam statements and student practice solutions in [`parciales/`](parciales/).
6. **Connect to the broader curriculum**: Continue to [`../01-core-tda/README.md`](../01-core-tda/README.md) or the full repository navigation guide in [`../docs/REPOSITORY_GUIDE.md`](../docs/REPOSITORY_GUIDE.md).

---

## Preservation Notice

This directory preserves original FIUBA academic materials, official statements, lecture slides, exam PDFs, student code, draft formulations, and compiled reports exactly as archived. No exercise statements, student solutions, practical assignments, or exam files have been rewritten, cleaned up, or modified as part of repository documentation.
