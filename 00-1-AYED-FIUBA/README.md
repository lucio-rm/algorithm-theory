# Algoritmos y Estructuras de Datos (AYED) — FIUBA Coursework Archive

## Overview

This directory preserves the coursework, lecture materials, problem guides, Go and Python practical assignments, core abstract data type (`TDA`) libraries, midterm evaluations, graded exam returns, and solved final examinations for **Algoritmos y Estructuras de Datos (AYED)** at the Faculty of Engineering, University of Buenos Aires (**FIUBA**).

The course establishes the foundational data structures and algorithmic toolkit required before *Teoría de Algoritmos*: abstract data types (Stacks, Queues, Linked Lists, Hash Tables, Binary Search Trees, AVL Trees, Binary Heaps), Master Theorem and Divide-and-Conquer analysis, comparative and linear-time sorting, and fundamental graph algorithms. Implementations use **Go** (with generics and unit test suites) for core data structures and **Python** for graph algorithms.

Within the broader repository, this folder serves as the foundational university coursework archive connecting to [`../00-prerequisites/`](../00-prerequisites/README.md) and preparing directly for [`../00-0-TDA-FIUBA/`](../00-0-TDA-FIUBA/README.md) and [`../01-core-tda/`](../01-core-tda/README.md).

---

## Directory Guide

| Path | Tracked Files | Contents and Purpose |
| :--- | :---: | :--- |
| [`Calendario/`](Calendario/) | 3 | Official course calendar snapshots (`calendario_1.png`, `calendario_2.png`, `calendario_3.png`). |
| [`material/`](material/) | 84 | Core lecture materials: 2 Go reference PDFs (`go.pdf` and `Clases/1_Go/3. Estructuras - Strings - Archivos - Go.pdf`), 77 `.pptx` lecture and practice slide decks (59 organized across units `2_TDAs_Iniciales` through `8_Grafos`, plus 18 theory decks in `Clases/teorica/`), 3 Jupyter notebooks, and 2 HTML complexity plots. |
| [`guia/`](guia/) | 290 | Official consolidated problem guide [`guias.pdf`](guia/guias.pdf) (7 units, 134 active exercises + 1 deleted slot + 7 course-solved examples) and student practice tree `guia/ejercicios/`: Go RPL drills (`rpl/1/`), unit-by-unit guide practice (`premium/guia/U_1..U_7`), midterm-1 and midterm-2 drill suites (`premium/pre_parcial1/`, `premium/pre_parcial2/`), extra drills (`premium/extra/`), reusable Go/Python ADT packages (`premium/tdas/`), and handwritten Xournal++ notebooks (`premium/xournal/`). |
| [`trabajos_practicos/`](trabajos_practicos/) | 203 | Complete Go and Python practical assignments and core ADT deliverables (`0_TP0`, `1_TDAs`, `2_TP1`, `3_TP2`, `4_TP3`), including official test scripts, datasets, and 4 submission `.zip` packages. |
| [`parciales/`](parciales/) | 39 | Official exam grading criteria PDF, 7 Midterm 1 PDFs (`1er_P/`), 18 quiz/midterm PDFs + 1 `.docx` in `parcialitos/` (`parcialito_1..3`, of which 6 `2025` PDFs overlap with `1er_P/`), 2 pre-midterm workshop `.pptx` decks (`tallerPreParcial/`), and actual student exam submissions and graded returns (`Resoluciones-correcciones/` and `2do_P/resolucionP2/`). |
| [`finales/`](finales/) | 87 | 11 past final exam PDFs (`2024/`, `2025/`, `2026/`), 4 exam photo JPEGs from `2026`, final course grade record (`notaFinal.png`), and the complete final-exam practice archive `practicaFinales/` (6 fully solved past finals, additional graph/heap/list drills, `rtas.txt`, `previaFinal.pdf`, Xournal++ boards, and local `tdas/`). |
| [`repaso/`](repaso/) | 2 | Detailed written conceptual review guides for Binary Search / AVL Trees ([`abb.txt`](repaso/abb.txt), 481 lines) and Binary Heaps / Heapsort ([`heap.txt`](repaso/heap.txt), 250 lines). |

*Note on gitignored local files*: Four untracked local files remain preserved on disk (`finales/practicaFinales/.leer.autosave.xopp`, `guia/ejercicios/premium/xournal/.pre2P.autosave.xopp`, and two Python bytecode `.pyc` files under `trabajos_practicos/4_TP3/tp3/__pycache__/`).

---

## Academic Material Inventory

Total Git-tracked files in `00-1-AYED-FIUBA/`: **708** (712 on disk including 2 `.pyc` files and 2 `.autosave.xopp` files).

| Category | Count | Location and Details |
| :--- | :---: | :--- |
| Lecture & workshop slide decks (`.pptx`) | 79 | 77 in `material/Clases/` (59 topical + 18 `teorica/`) and 2 in `parciales/tallerPreParcial/`. |
| Course reference & rubric PDFs | 4 | `material/go.pdf`, `material/Clases/1_Go/3. Estructuras...pdf`, `guia/guias.pdf`, `parciales/Criterios Generales...pdf`. |
| Practical assignments & ADT libraries | 5 | `trabajos_practicos/`: `0_TP0`, `1_TDAs`, `2_TP1`, `3_TP2`, `4_TP3` (plus 4 `.zip` submission archives). |
| Go source & test files (`.go`) | 323 | Across `trabajos_practicos/`, `guia/ejercicios/`, and `finales/practicaFinales/` (including `*_test.go` and reusable `tdas/`). |
| Python source files (`.py`) | 49 | Tracked across `trabajos_practicos/` (4), `guia/ejercicios/` (23), and `finales/practicaFinales/` (22). |
| Tracked PDF documents (`.pdf`) | 47 | 4 course reference/rubric PDFs, 25 midterm/quiz statement PDFs (19 distinct by SHA-256), 4 student P2 submission/graded PDFs (2 unique files mirrored across two folders), 11 past final statements, and 3 student study/annotated PDFs (`pre2P_annotated.pdf`, `pre2P_parceEmi.pdf`, `previaFinal.pdf`). |
| Official study-guide exercises (`guias.pdf`) | 134 | 135 numbered slots across Units 1–7 (`2.3` is officially marked deleted in the guide), plus 7 course-solved examples (`Ejercicio resuelto`, 1 per unit). |
| Distinct midterm / quiz statement PDFs | 19 | 7 in `parciales/1er_P/` + 12 additional unique PDFs in `parciales/parcialitos/parcialito_{2,3}/` (6 in `parcialito_1/` duplicate `1er_P/`). |
| Student exam submissions / graded returns | 2 | `P1R1` handwritten exam scans (6 JPEGs in `Resoluciones-correcciones/resolucionP1R1/`) and `P2` submitted + officially graded PDF (`Corregido - Mascaro0001.pdf` in `2do_P/resolucionP2/`, mirrored in `Resoluciones-correcciones/resolucionP2/`). |
| Past final exam statements (`finales/`) | 11 PDFs + 4 JPEGs | 2024 (2 PDFs), 2025 (8 PDFs), 2026 (1 PDF + 4 exam photos), plus `notaFinal.png`. |
| Handwritten Xournal++ study notebooks (`.xopp`) | 8 | 5 in `guia/ejercicios/premium/xournal/` (+ 2 annotated PDFs) and 3 in `finales/practicaFinales/`. |

---

## Exercise and Completed-Work Tracking

Status definitions used strictly throughout this catalogue:

- **`Completed`**: A complete code implementation, complete written algorithmic trace/complexity proof, or archived submitted/graded deliverable is present and verified.
- **`Partially completed`**: Partial code scaffolding or incomplete notes exist without a finished solution.
- **`Statement only`**: Only the problem statement, empty `package` stub, or skipped placeholder exists.
- **`Unknown`**: Existing files do not allow reliable determination of completion status.

Course-solved guide examples (`ej_resuelto.go` / `ej_resuelto.py`) and consolidated text copies (`guia5-3E4E5E.txt`, `guia6-3E4E5E.txt`, `guia7-3E4E5E.txt`) are excluded from student completion totals to avoid double-counting. Inside `pre_parcial1/` and `pre_parcial2/`, the four `literalmente*` folders (`19` completed exercises across `2026` midterms/make-ups) are digital Go/Python re-implementations tracked separately from the `2` archived handwritten midterm exam submissions (`P1R1` scans and `P2` graded PDF) in `parciales/`.

### Summary of Verifiable Student Work

| Material | Available | Completed | Partially completed | Statement only | Completion evidence | Notes |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| Practical Assignments & Core ADTs (`trabajos_practicos/`) | 5 | 5 | 0 | 0 | Full Go/Python codebases, unit & integration test suites, 4 submission `.zip` packages | Covers `TP0`, generic Go `TDAs` library, `TP1` Calculator, `TP2` Clínica `zyxcba`, and `TP3` *VamosMoshi*. |
| Official Study Guide (`guia/guias.pdf`, Units 1–7) | 134 | 26 | 0 | 108 | 22 code implementations + 4 written tree/AVL/heap proofs in `premium/guia/U_1..U_7` | Represents 26/62 (41.9%) of the curated 3–5 star priority exercises in `enunciados.txt`; excludes 1 deleted slot (`2.3`) and 7 course-solved `ej_resuelto` files. |
| RPL Go Drills (`guia/ejercicios/rpl/1/`) | 5 | 5 | 0 | 0 | `ej_1.go` through `ej_5.go` + `check.txt` | All 5 Go exercises implemented. |
| Extra Practice (`guia/ejercicios/premium/extra/`) | 5 | 4 | 1 | 0 | `ejercicio1, 2, 4.go` (Go code), `ejercicio3.go` (written code & complexity) | `ejercicioGem.go` contains commented struct definitions only (`Partially completed`). |
| Midterm 1 Prep Sets (`premium/pre_parcial1/`) | 49 | 44 | 0 | 5 | 40 active Go implementations + 2 commented complete functions (`tallerPreP`) + 2 written traces/analyses | 8 of 9 sets are 100% completed; `extra5/ej1..ej5.go` (5 files) are statement-only prompts. |
| Midterm 2 Prep Sets (`premium/pre_parcial2/`) | 39 | 35 | 0 | 4 | 31 Go implementations + 4 detailed written AVL/Heapsort/Median solutions | 4 statement-only code files (`algoritmos/grafos/ej1..2.py`, `extra2/ej2.go`, `literalmente2P2R/ej2.go`); accompanied by handwritten AVL/graph sheets in `premium/xournal/`. |
| Actual Midterm Submissions (`parciales/`) | 2 | 2 | 0 | 0 | `P1R1` handwritten exam scans (6 JPEGs) and `P2` officially graded return (`Corregido - Mascaro0001.pdf`) | Preserved alongside 19 distinct past midterm/quiz statement PDFs. |
| Solved Past Final Exams (`finales/practicaFinales/`) | 30 | 30 | 0 | 0 | 6 full 5-problem exams across `2025C1`, `2025C2`, `2026C1` (25 Go/Python implementations + 5 written traces/proofs) | Every problem in all 6 archived practice finals is completed (100%). |
| Extra Final-Prep Drills (`practicaFinales/extra/`) | 13 | 4 | 0 | 9 | `extra/grafos/ej1.py`, `extra/grafos/extraje/ej1.py`, `extra/heap/ej1.go`, `extra/lista/ej1.go` + `rtas.txt` (534 lines) | `extra/grafos/ej2..ej10.py` (9 files) contain graph problem statements only. |

### Detailed Breakdown: Practical Assignments (`trabajos_practicos/`)

| Assignment | Language | Scope and Key Modules | Completion Status | Evidence |
| :--- | :---: | :--- | :---: | :--- |
| [`0_TP0/`](trabajos_practicos/0_TP0/) | Go | Introductory slices, vector comparison, selection sort (`tp0.go`, `tp0_test.go`, `main.go`) | `Completed` | Implementation, unit tests, and `entrega_tp0.zip`. |
| [`1_TDAs/`](trabajos_practicos/1_TDAs/) | Go | Full generic ADT suite: Dynamic Stack (`pila`), Linked Queue (`cola`), Linked List (`lista` + internal/external iterators), Hash Dictionary (`diccionario`), Binary Search Tree (`abb`), Binary Heap (`cola_prioridad`) | `Completed` | 18 `.go` implementation and `*_test.go` test suite files. |
| [`2_TP1/`](trabajos_practicos/2_TP1/) | Go | Infix-to-Postfix Shunting-Yard expression translator (`infix.go`, `calculadora/{parser,shuntingYard,tokens}.go`) | `Completed` | 11 `.go` files, 20 automated I/O tests (`pruebas.sh`, `csvdiff.py`), and `entrega2_tp1.zip`. |
| [`3_TP2/`](trabajos_practicos/3_TP2/) | Go | *Clínica `zyxcba`* hospital scheduling system combining Hash, ABB, Heap, Queue, and List (`tp2/`, `clinica/`, `tdas/`) | `Completed` | 27 `.go` files, integration tests (`01a`–`07`), compiled CLI binary, and `entregaCorrecciones_2_Tp2.zip`. |
| [`4_TP3/`](trabajos_practicos/4_TP3/) | Python | *VamosMoshi* graph routing and network-analysis CLI (BFS, Dijkstra, MST, Topological Sort, Centrality, KML/Pajek exports) | `Completed` | `grafo.py`, `biblioteca.py`, `vamosmoshi.py`, datasets/maps, `entrega.mk`, and `entregaCorreccionesTp3.zip`. |

### Detailed Breakdown: Official Study Guide (`guia/guias.pdf` and `guia/ejercicios/premium/guia/`)

| Unit | Topic | Active in `guias.pdf` | Curated in `U_*` | Completed | Statement Only | Course-Solved Ref | Evidence |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `U_1` | Abstract Data Types (Stack, Queue, List) | 20 | 8 | 2 | 18 | 1 (`ej_resuelto.go`) | `ej_11.go` (+ `ej_11_test.go`), `ej_14.go`; 6 `12B` package stubs (`ej_5, 6, 13, 15, 16, 19.go`). |
| `U_2` | Divide & Conquer / Master Theorem | 19 (+ `2.3` deleted) | 10 | 4 | 15 | 1 (`ej_resuelto.go`) | `ej_11.go` (+ test), `ej_12.go` (+ test), `ej_16.go`, `ej_17.go`; 4 `12B` stubs + 2 unattempted statement files (`ej_18, 19.go`). |
| `U_3` | Comparative & Linear Sorting | 15 | 7 | 2 | 13 | 1 (`ej_resuelto.go`) | `ej_8.go`, `ej_15.go`; 2 `12B` stubs + 3 unattempted statement files (`ej_10, 11, 13.go`). |
| `U_4` | Dictionaries & Hashing | 14 | 5 | 1 | 13 | 1 (`ej_resuelto.go`) | `ej_13.go`; 4 `12B` stubs (`ej_8, 9, 11, 14.go`). |
| `U_5` | Binary Trees, BST (ABB), AVL, B-Trees | 18 | 8 | 7 | 11 | 1 (`ej_resuelto.go`) | 4 Go implementations (`ej_9, 12, 13, 17.go`) + 3 written traces/proofs (`ej_7.go`, `ej_14.go`, `ej_15.go`); `ej_8.go` skipped optional B-tree. Consolidated in `guia5-3E4E5E.txt`. |
| `U_6` | Priority Queues & Binary Heaps | 14 | 7 | 7 | 7 | 1 (`ej_resuelto.go`) | 6 Go implementations (`ej_6, 8, 10, 11, 12, 13.go`) + 1 written complexity analysis (`ej_9.go`). Consolidated in `guia6-3E4E5E.txt`. |
| `U_7` | Graphs (Traversals, Shortest Paths, MST, SCC) | 34 | 17 | 3 | 31 | 1 (`ej_resuelto.py`) | 3 Python implementations (`ej_5.py`, `ej_8.py`, `ej_9.py`); 14 `12B` stubs. Consolidated in `guia7-3E4E5E.txt`. |
| **Total** | **Units 1–7** | **134** | **62** | **26** | **108** | **7** | **26 completed guide exercises alongside 122 additional completed RPL/extra/midterm-prep/final-exam exercise files below (148 completed exercise files in total).** |

### Detailed Breakdown: Exam-Prep Drills and Solved Past Finals

| Practice Suite | Folder | Exercises | Completed | Partially completed | Statement only | Evidence |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| Midterm 1 Prep (`9` sets) | `guia/ejercicios/premium/pre_parcial1/` | 49 | 44 | 0 | 5 | `extra` (5/5), `extra2` (5/5), `extra3` (2/2), `extra4` (5/5), `extraEm` (12/12), `literalmente1erParcial-270426` (5/5), `literalmenteP1R1` (5/5), `tallerPreP` (5/5); `extra5` (0/5 statement-only). |
| Midterm 2 Prep (`7` sets) | `guia/ejercicios/premium/pre_parcial2/` | 39 | 35 | 0 | 4 | `extra1` (2/2), `extra2` (4/5), `extraPremium` (15/15), `literalmente2P2R` (4/5), `literalmente2doParcial` (5/5), `tallerPreP` (5/5); `algoritmos/grafos` (0/2 statements + 6 concept `.txt` guides). |
| Final `14/07/2025` (2025C1) | `finales/practicaFinales/2025C1/final_140725/` | 5 | 5 | 0 | 0 | 4 code implementations + 1 written Master Theorem / D&C analysis (`ej3.go`). |
| Final `15/12/2025` (2025C2) | `finales/practicaFinales/2025C2/final_151225/` | 5 | 5 | 0 | 0 | 5 code implementations (`ej1`–`ej5`). |
| Final `04/02/2026` (2025C2) | `finales/practicaFinales/2025C2/final_040226/` | 5 | 5 | 0 | 0 | 4 code implementations + 1 full CountingSort trace (`ej1.go`, 92 lines). |
| Final `09/02/2026` (2025C2) | `finales/practicaFinales/2025C2/final_090226/` | 5 | 5 | 0 | 0 | 5 code implementations (`ej1`–`ej5`). |
| Final `06/07/2026` (2026C1) | `finales/practicaFinales/2026C1/final_060726/` | 5 | 5 | 0 | 0 | 2 code implementations + 3 written traces/analyses (`ej2.py` Dijkstra trace, `ej3.go`, `ej5.go`) + `rtaFinal1C12026.txt`. |
| Final `13/07/2026` (2026C1) | `finales/practicaFinales/2026C1/final_130726/` | 5 | 5 | 0 | 0 | 5 code implementations (`ej1`–`ej5`). |
| Extra Final Drills | `finales/practicaFinales/extra/` | 13 | 4 | 0 | 9 | 2 graph implementations, 1 heap, 1 list + `rtas.txt` (534 lines); `extra/grafos/ej2..10.py` statement-only. |

---

## Important Resources

- **Consolidated Problem Guide**: [`guia/guias.pdf`](guia/guias.pdf) — all 7 official AYED problem units with star difficulty ratings and solved examples.
- **Go Programming Reference**: [`material/go.pdf`](material/go.pdf) — course introduction to Go syntax, pointers, structs, and testing.
- **Exam Evaluation Standards**: [`parciales/Criterios Generales de exámenes - Algoritmos y Estructuras de Datos.pdf`](parciales/Criterios%20Generales%20de%20exámenes%20-%20Algoritmos%20y%20Estructuras%20de%20Datos.pdf).
- **Written Defense & Review Notes**: [`repaso/abb.txt`](repaso/abb.txt) (BST/AVL invariants) and [`repaso/heap.txt`](repaso/heap.txt) (Heap invariants and Heapsort).
- **Final Outcome Record**: [`finales/notaFinal.png`](finales/notaFinal.png).

---

## Recommended Navigation

1. **Review the course schedule and theory slides**: Check [`Calendario/`](Calendario/) and the topical slide progression in [`material/Clases/`](material/Clases/).
2. **Inspect core ADT implementations**: Review the generic Go data structure implementations and test suites in [`trabajos_practicos/1_TDAs/`](trabajos_practicos/1_TDAs/).
3. **Explore applied practical assignments**: Examine the Shunting-Yard calculator ([`2_TP1/`](trabajos_practicos/2_TP1/)), hospital system ([`3_TP2/`](trabajos_practicos/3_TP2/)), and Python graph engine ([`4_TP3/`](trabajos_practicos/4_TP3/)).
4. **Practice with guides and exam drills**: Consult [`guia/guias.pdf`](guia/guias.pdf) alongside completed Go/Python exercises in [`guia/ejercicios/`](guia/ejercicios/).
5. **Review past midterms and solved finals**: Inspect graded midterm work in [`parciales/`](parciales/) and the 6 completely solved final exams in [`finales/practicaFinales/`](finales/practicaFinales/).
6. **Continue to Theory of Algorithms**: Proceed to [`../00-prerequisites/README.md`](../00-prerequisites/README.md), [`../00-0-TDA-FIUBA/README.md`](../00-0-TDA-FIUBA/README.md), or [`../docs/REPOSITORY_GUIDE.md`](../docs/REPOSITORY_GUIDE.md).

---

## Preservation Notice

This directory preserves original FIUBA academic materials, official statements, lecture slides, exam scans, graded PDFs, Go/Python student implementations, handwritten Xournal++ notes, and submission archives unmodified. No exercises, solutions, practical assignments, or exam documents have been rewritten or altered as part of repository documentation.
