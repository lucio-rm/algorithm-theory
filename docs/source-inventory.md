# Complete Workspace Source Inventory (`docs/source-inventory.md`)

**Verification Date**: November 3, 2026  
**Repository Root**: `/home/lucio_romero_m/Documents/materias_fiuba/3_año3_Cuatri1/tda_premium/Teoria-Algoritmica`  
**Branch**: `agent/theory-of-algorithms`  
**Baseline Commit**: `90a192b`

---

## 1. Executive Summary

Prior to structural transformation, the workspace contained three top-level legacy directories (`ayed/`, `tda/`, and `teoria/`) comprising **1,651 raw filesystem entries** (reduced to **1,277 tracked files** at the Phase 0 baseline after stripping over 800 MB of virtual environments `.venv`, Python bytecode caches `__pycache__`, and a nested `.git` folder inside `tda/`).

| Top-Level Directory | Tracked File Count | Primary Languages | Nature of Material |
| :--- | ---: | :--- | :--- |
| `ayed/` | 613 files (708 entries incl. dirs) | Go (`.go`), Spanish (`.pptx`, `.pdf`, `.md`) | Undergraduate *Algoritmos y Estructuras de Datos* (FIUBA Buchwald–Genender): Go ADTs, sorting, divide & conquer, trees/heaps/hashes, graphs, 66 `.pptx` slide decks, 31 PDFs, exams, and TPs. |
| `tda/` | 609 files (incl. dirs) | Python (`.py`), LaTeX (`.tex`), Spanish (`.pptx`, `.pdf`, `.md`) | Undergraduate *Teoría de Algoritmos* (FIUBA Buchwald–Genender): 44 `.pptx` slide decks across all 9 core paradigms, `guia/` and `rpl/` Python exercises, exam solutions, 3 TPs, and a complete research paper (`investigacion/pd_triangular_cm/`). |
| `teoria/` | 54 files (28 dirs) | Spanish (`.md`) | Previously generated 26-unit doctoral monograph corpus (`17,554` total lines, `442` solved exercises across Levels 0–6), heavily contaminated by the external `estilista` project and containing significant mathematical errors documented in [`docs/audit/legacy-mathematics.md`](audit/legacy-mathematics.md). |
| **Total (Baseline)** | **1,277 files** | Go, Python, Spanish Markdown/LaTeX/PPTX/PDF | Complete raw source corpus audited in Phase 1. |

---

## 2. File Counts by Extension Across Workspace

| Extension | `ayed/` | `tda/` | `teoria/` | Total | Action / Destination Policy |
| :--- | ---: | ---: | ---: | ---: | :--- |
| `.go` | 217 | 0 | 0 | **217** | Translate canonical data structures and algorithms into Python under `00-prerequisites/` and `python/algorithms/`; remove Go source files. |
| `.py` | 12 | 211 | 0 | **223** | Audit, refactor into clean English Python modules with type annotations and tests in `00-prerequisites/`, `01-core-tda/`, `python/`, and `tests/`. |
| `.pptx` | 66 | 44 | 0 | **110** | Extract all pedagogical diagrams, traces, proofs, and examples into the HTML presentation system (`slides/`); delete all `.pptx` files (zero `.pptx` permitted). |
| `.md` | 6 | 17 | 54 | **77** | Audit, rewrite, and expand in rigorous English across `00-prerequisites/` through `04-research-frontier/` and `docs/`. |
| `.pdf` | 31 | 31 | 0 | **62** | Incorporate exam problems, guide exercises, and lecture notes into English Markdown theory and exercise banks (`problems.md` / `solutions.md`). |
| `.txt` | 228 | 113 | 0 | **341** | Test datasets and problem statements: consolidate representative test fixtures into `tests/` and exercise statements into `exercises/problems.md`. |
| `.tex` / `.bib` | 0 | 2 | 0 | **2** | Translate and integrate the triangular pyramid DP research paper (`tda/investigacion/pd_triangular_cm/paper/main.tex`) into `01-core-tda/dynamic-programming/` and `04-research-frontier/`. |
| `.png` / `.jpg` / `.svg` | 8 | 28 | 0 | **36** | Replace raster screenshots with clean, theme-aware inline SVG diagrams in `slides/` and Markdown docs; retain high-resolution analytical plots where useful. |
| `.zip` / ELF binaries / misc | 47 | 40 | 0 | **87** | Delete compiled ELF binaries (`tp2`, `vamosmoshi`), `.zip` archives, `.mod`/`.sum` files, and temporary test artifacts. |

---

## 3. Detailed Inventory of `ayed/` (Algorithms & Data Structures)

### 3.1 `ayed/estructuras/` (58 files: 50 `.go`, 8 `go.mod`)
Canonical Go implementations and randomized/black-box test suites for the FIUBA AyED course:
- **`lista/`** (`lista.go`, `lista_enlazada.go`, `lista_test.go`): Singly linked list with O(1) head/tail operations and external/internal iterators (`Iterar`, `IteradorExterno`).
- **`pila/`** (`pila.go`, `pila_dinamica.go`, `pila_test.go`): Dynamic array stack with geometric resizing ($\times 2$ growth, $\div 2$ shrink at $1/4$ capacity).
- **`cola/`** (`cola.go`, `cola_enlazada.go`, `cola_test.go`): Pointer-based FIFO queue.
- **`abb/`** (`diccionario.go`, `diccionario_ordenado.go`, `abb.go`, `pila.go`, `abb_test.go`): Unbalanced Binary Search Tree implementing `DiccionarioOrdenado` with in-order range iterators (`IterarRango`).
- **`tabla_hash/`**:
  - `hash_abierto/` (`hash.go`, `lista.go`, `lista_enlazada.go`, `hash_test.go`): Open hashing (separate chaining with linked lists) using FNV-1a.
  - `hash_cerrado/` (`hash.go`, `hash_test.go`): Closed hashing (open addressing with linear probing and tombstone deletion states `VACIO`, `OCUPADO`, `BORRADO`).
- **`cola_prioridad/`** (`cola_prioridad.go`, `heap.go`, `cola_prioridad_test.go`): Binary max-heap with `CrearHeapArr` ($O(n)$ Floyd heapify) and `HeapSort`.
- **`grafo/`** (`grafo.py`, `Vertice.py`, `Arista.py`): Python adjacency-map graph implementation.
- **Migration Decision**: Translate all data structures (`DynamicStack`, `LinkedQueue`, `SinglyLinkedList`, `OpenAddressingHashTable`, `ChainedHashTable`, `BinarySearchTree`, `AVLTree`, `BinaryHeap`, `Graph`) into idiomatic, type-annotated Python in `00-prerequisites/data-structures/python/` and `python/algorithms/data_structures/`, preserving all edge-case invariants and unit tests.

### 3.2 `ayed/guia/` (65 files across 7 topic folders)
- **`1_introAGo/`** (7 `.go`): Basic Go syntax exercises. **Decision**: Exclude (language-specific Go warmups; replaced by Python algorithmic complexity warmups in `00-prerequisites/`).
- **`2_divisionYConquista/`** (19 `.go`): Peak element (`elemento_desordenado`), magic index (`indice_espejo`), integer square root (`raiz_cuadrada`), first zero in binary array (`buscar_ceros`), majority element (`mas_de_la_mitad`, `mas_de_dos_tercios`), Karatsuba multiplication (`multiplicar`), $k$-th smallest in two sorted arrays, merge sort (`merge_sort`), and alternate-merging. **Decision**: Translate all algorithmic problems and solutions to English + Python in `00-prerequisites/elementary-algorithms/` and `01-core-tda/divide-and-conquer/`.
- **`3_TDA_pilas_colas_listas/`** (13 `.go`): Stack sorting, pyramidal stack verification, $k$-way merge, linked list reversal and folding (`plegar_carta`), composition of functions. **Decision**: Migrate to `00-prerequisites/data-structures/exercises/`.
- **`4_ordenamientos/`** (9 `.go`, 1 `.md`): Counting Sort, Radix Sort, Bucket Sort, and hybrid multi-criteria sorting exercises. **Decision**: Migrate to `00-prerequisites/elementary-algorithms/` (`sorting.py` and exercises).
- **`5_diccionarios_hash/`** (6 `.go`, 2 `.md`): Closed vs. open hash table internal mechanics, multi-dictionary, array intersection, and $O(n)$ longest consecutive subsequence. **Decision**: Migrate to `00-prerequisites/data-structures/`.
- **`6_arboles_heaps/`** (4 `.go`, 3 `.md`): Tree height, sum, quasi-completeness test, level-order reconstruction, BST predecessor search, heap top-$k$ queries. **Decision**: Migrate to `00-prerequisites/data-structures/`.
- **`7_grafos/`** (1 `.md`): Comprehensive 359-line guide of graph problems (bipartiteness, cycle detection, topological sort, articulation points, strongly connected components, Eulerian/Hamiltonian paths, Dijkstra, Bellman-Ford, Prim, Kruskal). **Decision**: Migrate and solve in `00-prerequisites/graph-foundations/`.

### 3.3 `ayed/material/` (85 files: 66 `.pptx`, 19 `.pdf`)
- **`Clases/teorica/`** (19 `.pptx`): Theoretical lecture decks T01–T12 covering ADTs, Divide & Conquer, Master Theorem, Non-Comparative Sorting, Hashing, BSTs, AVL/B-Trees, Heaps, Graphs, Shortest Paths, MSTs, and Union-Find, plus 3 special workshop decks (`Taller de Arboles.pptx`, `Taller de Grafos.pptx`, `Ultima Teorica - Cierre (2025-1c).pptx`). Contains 4 exact duplicates (`(1).pptx` copies).
- **`Clases/practica/`** (47 `.pptx`): Practical recitation decks across `1_Parcial1/` (Go, Structs, Complexity, D&C, TPs, Sorting), `2_Parcial2/` (Iterators, Hashing, Trees, AVL, Heaps), and `3_Parcial3/` (Graphs, BFS/DFS, Topological Sort, Shortest Paths, MST, Python Graph library).
- **`apuntes/`** (5 `.pdf`): Course notes on Coding Style, Non-Comparative Sorting (`Ordenamientos no comparativos.pdf`), Red-Black Trees (`Arboles Rojo-Negro.pdf`), B-Trees (`Arboles B.pdf`), and Streaming Top-$K$ (`Top K en Streaming.pdf`).
- **`parcialito_practica/`** (13 `.pdf`): Historical exams (`Parcial 1`, `Parcial 2`, `Parcial 3`, `Recuperatorios`, and resolved exams).
- **`extra/libro.pdf`**: Reference textbook PDF.
- **Migration Decision**: Synthesize all theoretical content, diagrams, and exam problems into `00-prerequisites/` and `slides/prerequisites/`. Remove all `.pptx` files and duplicate PDFs.

### 3.4 `ayed/parciales/` (25 `.go`, 4 `.py`, 4 `.pdf`) & `ayed/tps/` (470 files)
- **`parciales/`**: Student-solved exam problems for Parcial 1 (D&C, ADTs, Sorting), Parcial 2 (Hash, Trees, Heaps), and Parcial 3 (Graphs in Python).
- **`tps/`**: `tp0`, `tp1` (RPN calculator `dc`), `tp2` (Flight log system `algueiza` with duplicated `tdas/` directory and compiled binary `tp2`), `tp3` (`vamosmoshi` graph routing system with duplicated `tdas/` directory and compiled binary `vamosmoshi`), and `tps_catedra/` (test harnesses).
- **Migration Decision**: Incorporate the algorithmic essence of exam problems into `00-prerequisites/diagnostic-exercises/` and `00-prerequisites/graph-foundations/exercises/`. Delete compiled binaries, `.zip` files, and redundant `tdas/` copies.

---

## 4. Detailed Inventory of `tda/` (Theory of Algorithms)

### 4.1 `tda/clases/` (44 `.pptx` across `prePRIMERparcial/` and `preSEGUNDOparcial/`)
Complete slide deck collection of the official FIUBA Buchwald–Genender TDA course:
- **`prePRIMERparcial/` (20 `.pptx`)**:
  - `0_Presentacion.pptx`, `1_Complejidad.pptx`
  - Divide & Conquer: `2_DyC.pptx`, `3_DyC - Conteo de Inversiones.pptx`, `4_DyC - Puntos mas cercanos.pptx`
  - Greedy: `5_Greedy.pptx`, `6_Greedy - Scheduling y Caminos Minimos.pptx`, `7_Greedy - Arbol de Tendido Minimo y Huffman.pptx`
  - Backtracking: `8_Backtracking.pptx`, `9_Backtracking - Coloreo y N Reinas.pptx`, `10_Backtracking - Ciclo Hamiltoniano y Sudoku.pptx`, `11_Backtracking - Isomorfismo e Independent Set.pptx`, `12_Branch and Bound.pptx`
  - Dynamic Programming: `13_Programacion Dinamica - Intro, Fib, Sche1D.pptx`, `14_Programacion Dinamica - Sche2D, Knapsack, CamMin.pptx`, `15_Programacion Dinamica - SubsetSum, Cambio, SegOp.pptx`
  - Linear Programming & Exam Review: `16_Programacion Lineal.pptx`, `17_Repaso Primer Parcial.pptx`, `18_Resolucion Parcial.pptx`, `19_TP1 - La Batalla Naval.pptx`
- **`preSEGUNDOparcial/` (24 `.pptx`)**:
  - Network Flows: `1_Redes de Flujo - Definiciones, FF.pptx`, `2_Redes de Flujo - EK, camino de aumento, corte min.pptx`, `3_Redes de Flujo - Ejercicios.pptx`, `4_Redes de Flujo - Disjuntos, Matching, Circulaciones.pptx`, `5_Redes de Flujo - Ejercicio integrador.pptx`
  - Reductions & Complexity: `6_Reducciones - Intro, IS y VC, P y NP.pptx`, `7_Reducciones - 3SAT y Clique, NP-C, SS y mochila.pptx`, `8_Reducciones - 3-Coloreo y Ciclo Hamiltoniano.pptx`, `9_Reducciones - Ejercicios de repaso.pptx`, `10_Co-NP.pptx`, `11_Reducciones - Validador IS y Coloreo, e Hitting Set.pptx`, `12_Reducciones - Dominanting Set y Subgrafo Iso.pptx`, `13_Reducciones - K-ciclo y cambio.pptx`, `14_Orden Topologico, Clases y Arboles.pptx`, `15_Camino Hamiltoniano y viajante.pptx`, `16_2-SAT.pptx`, `17_Flujo y PL.pptx`, `18_Repaso Reducciones.pptx`, `19_Jerarquia Exponencial.pptx`
  - Approximation Algorithms: `20_Aproximaciones.pptx`, `21_Aproximaciones - Greedy.pptx`, `22_Aproximaciones - PL y otros.pptx`
  - Randomized Algorithms & Automata: `23_Algoritmos Randomizados.pptx`, `24_Automatas Finitos.pptx`
- **Migration Decision**: Every one of these 44 decks has been catalogued in `/tmp/pptx_inventory.json`. Their theorems, algorithm traces, counterexamples, and visual structures are transformed into the English HTML lecture sequences in `slides/core-tda/` and the written chapters in `01-core-tda/`. All `.pptx` files are subsequently removed.

### 4.2 `tda/guia/` (74 files) & `tda/rpl/` (77 files)
- **`1_dyc/`**: 16 exercises in `guia/1_dyc` and 15 in `rpl/1_dyc` (closest pair, counting inversions, Karatsuba, peak finding, unbalanced recurrence relations, master theorem applications).
- **`2_greedy/`**: 16 exercises in `guia/2_greedy` and 16 in `rpl/2_greedy` (interval scheduling, minimize maximum lateness, fractional knapsack, Huffman coding, coin change greedy vs. counterexamples, cellular base station placement, Kruskal/Prim applications).
- **`3_backtracking/`**: `guia/3_backtracking` contains 18 empty (0-byte) `.py` files (`ej1.py`–`ej18.py`), whereas `rpl/3_backtracking` contains **19 complete, working Python implementations** ($N$-Queens, Graph $k$-Coloring, Independent Set with bounding pruning, Vertex Cover, Hamiltonian Cycle/Path, Knights Tour, Subset Sum, Bodegon knapsack, Colectivos/Paintball, Dominoes, Submarine placement, Sudoku).
- **`4_pd/`**: `guia/4_pd` contains 17 docstring-only stubs (`ej1.py`–`ej17.py`) plus the duplicate research directory `ej18/`, whereas `rpl/4_pd` contains **17 complete Python DP solutions** (Fibonacci, Weighted Interval Scheduling, Segmented Least Squares, 0/1 Knapsack, Subset Sum, Coin Change, Edit Distance, Matrix Chain / Parenthesization, Optimal BST, Catalan numbers, Rope Cutting, London/California switching cost, Square Decomposition).
- **`5_pl/`**: 9 exercises in `guia/5_pl` and 6 in `rpl/5_pl` using `pulp` LP/ILP modeling (Vertex Cover, Independent Set, Knapsack, Set Cover, Minimum Spanning Tree, Max Flow, Graph Coloring, Minimum Dominating Set).
- **`6_flujo/`**: 14 exercises in `guia/6_flujo` and 4 in `rpl/6_flujo` (Ford-Fulkerson / Edmonds-Karp, minimum cut reconstruction, edge/vertex disjoint paths, bipartite matching, project selection, circulation with demands and lower bounds, airline scheduling).
- **`7_reducciones/`**: 10 files in `guia/7_reducciones` (including empty 0-byte `basura.py` stubs in `ej1`–`ej3` and written reductions in `ej4`–`ej7`).
- **`8_aproximaciones/` & `9_randomizados/`**: Empty directories in `guia/` and `rpl/` (`rpl/7_algoRandom`, `rpl/8_automatas`).
- **Migration Decision**: Merge and refactor all working Python implementations from `rpl/` and `guia/` into clean, documented English Python modules in `01-core-tda/<topic>/python/` and `python/algorithms/`, and incorporate all exercise statements and solutions into `01-core-tda/<topic>/exercises/problems.md` and `solutions.md`. Fill the empty Approximation and Randomized coding/exercise collections from scratch using `tda/clases/preSEGUNDOparcial/20..24*.pptx`, the official FIUBA website guides, and standard textbooks (Kleinberg–Tardos, Vazirani, Mitzenmacher–Upfal).

### 4.3 `tda/parciales/` (69 files) & `tda/tps/` (255 files)
- **`parciales/`**:
  - `1_Parcial1/` (43 files): Resolved historical exams (`2023-2C`, `2024-1C`, `2024-2C`, `2025-1C`, etc.) covering Divide & Conquer, Greedy, Backtracking, Dynamic Programming, and Linear Programming.
  - `2_Parcial2/` (26 files): Resolved historical exams covering Network Flows, Polynomial-Time Reductions (NP-completeness, co-NP), Approximation Algorithms, and Randomized Algorithms.
- **`tps/`**:
  - `tp0/`: Warmup exercises (`aldo_y_su_mesa`, `bipartito`).
  - `tp1/` (76 files): Greedy sorting & scheduling (`Camino hacia la fama`), including empirical complexity measurement scripts (`mediciones.py`).
  - `tp2/` (80 files): Dynamic Programming & Backtracking (`Optimizacion de batallas navales`).
  - `tp3/` (93 files): NP-completeness, Backtracking, ILP, and Approximation Algorithms for the ** Louvain / Modularity Community Detection / Clustering Problem** (`clusters.py`, `validador.py`, `algoritmos.py`, `cota.py`, `informe.pdf`).
- **Migration Decision**: Distill the richest exam and TP problems (especially TP1 greedy optimality proof + counterexamples, TP2 DP vs. Backtracking battle optimization, and TP3 NP-completeness + LP/Greedy approximation) into `01-core-tda/` exercises and `python/examples/`.

### 4.4 `tda/investigacion/pd_triangular_cm/` (52 files; duplicated identically in `tda/guia/4_pd/ej18/`)
- **Contents**: A complete, original theoretical and experimental research project analyzing the shortest path / minimum cost path in a stratified triangular pyramid digraph $G=(V,E)$ with $|V| = n(n+1)/2$:
  - `paper/main.tex` (1,076 lines) and `paper/main.pdf`: Proves the information-theoretic adversary lower bound $\Omega(n^2)$ and matches it with rolling-array bottom-up Dynamic Programming in $\Theta(n^2)$ time and $\Theta(n)$ auxiliary space, outperforming Dijkstra $\Theta(n^2 \log n)$ and naive recursion $\Theta(2^n)$.
  - `src/`: `graph.py`, `solvers.py` (`solve_dp_bottom_up`, `solve_dp_rolling`, `solve_dp_memo`, `solve_dijkstra`, `solve_dag_relaxation`, `solve_bellman_ford`, `solve_astar`, `solve_branch_and_bound`, `solve_ilp`, `solve_greedy`), `generators.py`, `metrics.py`.
  - `tests/test_all.py`: Unit test suite verifying exact agreement across all exact solvers.
- **Migration Decision**: Deduplicate `tda/guia/4_pd/ej18/` immediately. Translate and integrate this flagship case study into `01-core-tda/dynamic-programming/theory/dag-and-stratified-dp.md`, `python/benchmarks/triangular_pyramid_dp.py`, and `tests/test_dynamic_programming.py`.

---

## 5. Detailed Inventory & Classification of `teoria/` (26 Legacy Units)

All 26 legacy units in `teoria/` (`54` files, `17,554` lines total, `442` exercises) were audited line by line. Full mathematical audit findings are recorded in [`docs/audit/legacy-mathematics.md`](audit/legacy-mathematics.md). Below is the inventory and architectural destination for each unit:

| Unit | Original Directory (`teoria/`) | Lines (`fund` + `guia`) | Exercises | Audit Summary & Identified Defects | New Architectural Destination |
| :---: | :--- | ---: | ---: | :--- | :--- |
| **01** | `unidad_01_redes_flujo_tiempo_expandidas` | 180 + 504 | 17 (2 Lv.6) | `estilista` contamination; fabricated Dantzig quote; false P-completeness of zero-storage flow; broken 3SUM-to-dynamic-flow reduction; false $\Omega(n/\log n)$ tree distortion on $Q_d$. | `01-core-tda/network-flows/` (time-expanded networks) & `02-advanced-tda/dynamic-and-nearly-linear-flows/` |
| **02** | `unidad_02_optimizacion_submodular_matroides` | 171 + 494 | 17 (2 Lv.6) | `estilista` contamination; fabricated literacy %; discontinuous non-submodular $f(S)$ in Ex. 16 Nemhauser-Wolsey proof. | `02-advanced-tda/matroid-and-submodular-optimization/` |
| **03** | `unidad_03_programacion_dinamica_parametrizada` | 164 + 485 | 17 (2 Lv.6) | `estilista` contamination; fabricated literacy %; vague Ex. 17 counting-ETH statement. Core treewidth DP is solid. | `02-advanced-tda/parameterized-algorithms-and-treewidth/` |
| **04** | `unidad_04_restless_bandits_politicas_whittle` | 176 + 508 | 17 (2 Lv.6) | `estilista` contamination; duplicate Ex. 13 & 16; fabricated theorem in Ex. 17 claiming Whittle indexability testing is NP-hard via 3-SAT (contradicting $O(\lvert \mathcal{S} \rvert^3)$ in `fundamentos`). | `03-beyond-tda/other-fields/stochastic-control-and-restless-bandits.md` |
| **05** | `unidad_05_jerarquias_convexas_sdp_sos` | 166 + 487 | 17 (2 Lv.6) | `estilista` contamination; misattribution of Planted Clique SoS lower bounds to Grigoriev/Schoenebeck (Ex. 16); false $\tilde{\mathbb{E}}[1]=1$ in Ex. 17. | `02-advanced-tda/convex-hierarchies-sdp-and-sos/` |
| **06** | `unidad_06_algoritmos_online_predictions` | 172 + 496 | 17 (2 Lv.6) | `estilista` contamination; duplicate Ex. 11 & 16; missing boundary conditions in Ex. 17 PDE. | `02-advanced-tda/online-and-learning-augmented-algorithms/` |
| **07** | `unidad_07_visualizacion_grafos_3d_fisica` | 168 + 474 | 17 (2 Lv.6) | `estilista` contamination; missing $2n$ factor in Ex. 16 Poincaré inequality; wrong matrix $D_1=D_2=3I$ in Ex. 17 Colin de Verdière $\mu(K_{3,3})=4$ proof. | `03-beyond-tda/other-fields/spectral-graph-theory-and-geometric-layouts.md` |
| **08** | `unidad_08_flujos_casi_lineales_interior_point` | 160 + 502 | 17 (2 Lv.6) | `estilista` contamination; altered paper title (`arXiv:2011.03023`); broken OMv-to-static-max-flow reduction in Ex. 15. | `02-advanced-tda/dynamic-and-nearly-linear-flows/` & `04-research-frontier/research-areas/modern-graph-and-flow-algorithms.md` |
| **09** | `unidad_09_geometria_informacion_mirror_descent` | 162 + 490 | 17 (2 Lv.6) | `estilista` contamination; sign error $(-a)^2 = -a^2 < 0$ in Ex. 17 claiming negative curvature on Tsallis simplex and inverting Bakry-Émery. | `03-beyond-tda/other-fields/online-convex-optimization-and-mirror-descent.md` |
| **10** | `unidad_10_teoria_juegos_nash_social_welfare` | 164 + 498 | 17 (2 Lv.6) | `estilista` contamination; contradictory closed 1-form $\oint\omega=0$ in Ex. 16; Brouwer fixed-point applied to discontinuous step functions in Ex. 17. | `03-beyond-tda/algorithmic-game-theory/` |
| **11** | `unidad_11_meta_complejidad_complejidad_fina_hdx` | 150 + 601 | 17 (5 Lv.6) | `estilista` contamination; broken 3SUM-to-Conv3SUM indexing (Ex. 4); wrong Oppenheim Trickle-Down denominator $\frac{\lambda}{1+\lambda}$ instead of $\frac{\lambda}{1-\lambda}$ (Ex. 9); swapped $\mathbb{F}_2$/$\mathbb{Z}$ cohomology of $\mathbb{R}\mathbb{P}^2$ (Ex. 17). | `02-advanced-tda/fine-grained-complexity/` & `04-research-frontier/research-areas/high-dimensional-expanders-and-meta-complexity.md` |
| **12** | `unidad_12_barreras_estructurales_algoritmos_no_relativizantes` | 148 + 590 | 17 (5 Lv.6) | `estilista` contamination; pseudoscientific Ex. 17 claiming convex polytopes have non-zero middle Betti numbers in de Rham cohomology. | `03-beyond-tda/computability-theory/` & `04-research-frontier/research-areas/complexity-barriers-and-circuit-lower-bounds.md` |
| **13** | `unidad_13_optimizacion_cuantica_qaoa_reticulos` | 152 + 628 | 17 (5 Lv.6) | `estilista` contamination; calling ML-KEM homomorphic encryption; wrong Pauli product $ZX=-iY$ (Ex. 1); fabricated $0.9621$ QAOA $p=1$ ratio on $C_3$ (true ratio $5/6 \approx 0.8333$, Ex. 5); hallucinated "Haviv-Regev CCC 2014 Micro-Collision Theorem" (Ex. 17). | `03-beyond-tda/other-fields/lattice-algorithms-and-cryptography.md` & `04-research-frontier/research-areas/quantum-algorithms-and-optimization.md` |
| **14** | `unidad_14_verificacion_formal_lean4_hott` | 158 + 512 | 17 (2 Lv.6) | `estilista` contamination; fabricated literacy %; unverified 2024–2027 claims. Core Curry-Howard, Lean 4, and HoTT foundations are clean. | `03-beyond-tda/computability-theory/` (Type Theory & Formal Verification) |
| **15** | `unidad_15_algoritmos_holograficos_matchgates_tutte` | 162 + 520 | 17 (2 Lv.6) | `estilista` contamination; wrong skew-symmetric Kasteleyn matrix (Ex. 5); false claim that planar cubic Hamiltonian Cycle is #P-hard rather than NP-complete (Ex. 9). | `04-research-frontier/research-areas/counting-complexity-and-holographic-algorithms.md` |
| **16** | `unidad_16_logica_monadica_teorema_rabin_juegos_borel` | 161 + 426 | 17 (2 Lv.6) | `estilista` contamination; unbound free variable $x$ in S1S formula (Ex. 1); omitting Safra/Piterman determinization in Büchi complementation (Ex. 5). | `03-beyond-tda/computability-theory/` (Automata on Infinite Words, MSO Logic & Parity Games) |
| **17** | `unidad_17_conectividad_dinamica_cell_probe_hdt` | 162 + 431 | 17 (2 Lv.6) | `estilista` contamination; misattributing $\Omega(\log^2 n)$ dynamic range counting lower bound to Larsen (FOCS 2012) instead of Pătrașcu (STOC 2007). | `02-advanced-tda/dynamic-graph-algorithms-and-cell-probe/` |
| **18** | `unidad_18_geometria_tropical_semianillos_newton` | 165 + 426 | 17 (2 Lv.6) | `estilista` contamination; min-plus vs. max-plus convention flip in tropical root valuation (Ex. 2); omitting graph-size factor in Karp's algorithm (Ex. 12). | `03-beyond-tda/other-fields/tropical-geometry-and-min-plus-algebra.md` |
| **19** | `unidad_19_embeddings_metricos_bourgain_frt` | 161 + 414 | 17 (2 Lv.6) | `estilista` contamination; hallucinated "discrete Calabi-Yau partitions" and "Bourgain-Milman theorem"; fatal probability blunder $(1-2^{-j})^{n-2^{j-1}}$ in Bourgain's lemma (Ex. 9); missing $1/p$ exponent in $\ell_p$ distortion (Ex. 16). | `02-advanced-tda/metric-embeddings-bourgain-and-frt/` |
| **20** | `unidad_20_algoritmos_sublineales_property_testing_valiant` | 161 + 410 | 17 (2 Lv.6) | `estilista` contamination; fabricated theorem attributing undecidability/non-testability of $\Pi \in \text{NP} \setminus \text{P}$ to Alon et al. (2006) (Ex. 17). | `02-advanced-tda/sublinear-algorithms-and-property-testing/` |
| **21** | `unidad_21_algoritmos_conformes_distribucion_libre` | 161 + 414 | 17 (2 Lv.6) | `estilista` contamination; fabricated literacy %; unverified 2024–2027 claims. Mathematical derivations of Split Conformal, CQR, and Barber et al. (2021) impossibility are sound. | `03-beyond-tda/other-fields/distribution-free-uncertainty-and-conformal-prediction.md` |
| **22** | `unidad_22_privacidad_diferencial_observacion_continua` | 163 + 415 | 17 (2 Lv.6) | `estilista` contamination; non-Lipschitz greedy degree truncation sensitivity error (Ex. 14); broken pure $\epsilon$-DP proof for Wishart covariance protection (Ex. 15). | `03-beyond-tda/other-fields/differential-privacy-and-continual-observation.md` |
| **23** | `unidad_23_aprendizaje_por_refuerzo_inverso_maxent` | 161 + 415 | 17 (2 Lv.6) | `estilista` contamination; fabricated citation "Chen & Kearns (COLT 2022)" and false $\Omega(\exp(H))$ lower bound in tabular MDPs (Ex. 17). | `03-beyond-tda/other-fields/inverse-reinforcement-learning-and-maxent.md` |
| **24** | `unidad_24_topologia_algebraica_homologia_persistente` | 161 + 422 | 17 (2 Lv.6) | `estilista` contamination; broken reduction from Boolean Matrix Multiplication to 1D graph persistence (which actually takes $O(m \alpha(n))$ via Union-Find, Ex. 17). | `03-beyond-tda/other-fields/computational-topology-and-persistent-homology.md` |
| **25** | `unidad_25_algoritmos_streaming_bosquejos_lineales` | 173 + 459 | 17 (2 Lv.6) | `estilista` contamination; biased $\mathbb{F}_p$ parity estimator for odd $p$ (Ex. 16); broken 2-party reduction for $t$-party BJKS $F_\infty$ lower bound (Ex. 17). | `02-advanced-tda/streaming-algorithms-and-linear-sketches/` & `03-beyond-tda/information-theory/` |
| **26** | `unidad_26_planos_corte_jerarquias_chvatal_gomory` | 171 + 462 | 17 (2 Lv.6) | `estilista` contamination; false claim that 1 round of $N_+$ reaches the integral Vertex Cover hull on $K_n$ with opt $\lceil n/2 \rceil$ instead of $n-1$ (Ex. 6 & 9). | `02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies/` |
