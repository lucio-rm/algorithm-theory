# Official FIUBA Course Material Analysis (`docs/official-course-material.md`)

**Last Verification Date**: November 3, 2026  
**Instructors / Course Chair**: Martín Buchwald & Ezequiel Genender (Facultad de Ingeniería, Universidad de Buenos Aires — FIUBA)

---

## 1. Overview & Investigation Scope

Two official FIUBA course websites serve as mandatory foundational references for Stages `00-prerequisites/` and `01-core-tda/` of the `theory-of-algorithms` repository:

1. **Algorithms and Data Structures (*Algoritmos y Estructuras de Datos*, CB100 / TB021)**:  
   [`https://algoritmos-rw.github.io/algoritmos/`](https://algoritmos-rw.github.io/algoritmos/)
2. **Theory of Algorithms (*Teoría de Algoritmos*, TB024 / 75.29 / 95.06)**:  
   [`https://algoritmos-rw.github.io/tda_bg/`](https://algoritmos-rw.github.io/tda_bg/)

Both websites were systematically investigated across all navigation sections, exercise guides, course notes, bibliography lists, FAQs, and linked external resources. In accordance with Section 1.2 of the repository standards, all Go code examples from the Algorithms & Data Structures course are translated into clean, idiomatic Python.

---

## 2. Investigation of Website 1: Algorithms and Data Structures (`algoritmos-rw.github.io/algoritmos/`)

### 2.1 Sections Investigated & Accessibility Status

| Section / URL Path | Subject & Contents Discovered | Relation to Local Material | Accessibility Status |Last Verified |
| :--- | :--- | :--- | :--- | :--- |
| **Main Page** (`/algoritmos/`) | Course calendar, syllabus overview, evaluation regime (3 partial exams + 3 TPs: `tp0`, `tp1` RPN, `tp2` flight log, `tp3` graph routing), links to RPL automated grading platform. | Matches local `ayed/tps/` and `ayed/parciales/` structure. | Publicly accessible (verified). | 2026-11-03 |
| **Bibliography** (`/algoritmos/bibliografia/`) | Core textbooks: Cormen, Leiserson, Rivest & Stein (*Introduction to Algorithms*, CLRS); Weiss (*Data Structures and Algorithm Analysis*); Sedgewick & Wayne (*Algorithms*); Kernighan & Donovan (*The Go Programming Language*). | Local `ayed/material/extra/libro.pdf` corresponds to Spanish course textbook material. | Publicly accessible (verified). | 2026-11-03 |
| **Course Material & Notes** (`/algoritmos/material/` & `/algoritmos/material/apuntes/`) | Downloadable PDF notes: Coding Style Guide, Non-Comparative Sorting (*Ordenamientos no comparativos*: Counting, Radix, Bucket Sort), Red-Black Trees (*Árboles Rojo-Negro*), B-Trees (*Árboles B / B+*), and Top-$K$ in Streaming (*Top K en Streaming* using min-heaps). Links to lecture slides and recorded YouTube playlists. | All 5 PDFs are present locally in `ayed/material/apuntes/`, alongside 66 `.pptx` lecture and practice decks in `ayed/material/Clases/`. | Website pages and PDFs publicly accessible; external Google Drive folders linked for historical slides are mirrored locally in `ayed/material/Clases/`. | 2026-11-03 |
| **Exercise Guides Index** (`/algoritmos/material/guias/`) | Seven thematic exercise guides: (1) Intro to Go & Complexity, (2) Divide and Conquer, (3) ADTs, Stacks, Queues & Linked Lists, (4) Comparative & Non-Comparative Sorting, (5) Dictionaries & Hashing, (6) Binary Search Trees, AVL Trees, B-Trees & Priority Queues/Heaps, (7) Graphs. | Local `ayed/guia/1_introAGo` through `7_grafos` mirror these 7 guides with Go implementations and Markdown problem lists. | Publicly accessible (verified). | 2026-11-03 |
| **Frequently Asked Questions** (`/algoritmos/faq/`) | Clarifications on asymptotic notation ($O, \Omega, \Theta$), Master Theorem applicability conditions, iterator invariants (internal vs. external iterators), hash table load factor resizing criteria, and graph representation trade-offs (adjacency list vs. matrix vs. hash map of maps). | Directly informs the pedagogical explanations and misconception warnings in `00-prerequisites/`. | Publicly accessible (verified). | 2026-11-03 |

### 2.2 Detailed Breakdown of the 7 Official AyED Exercise Guides

1. **Abstract Data Types (ADTs), Stacks, Queues, and Linked Lists** (`/algoritmos/material/guias/tdas/`):
   - *Topics*: ADT contracts vs. concrete data structures, LIFO/FIFO invariants, amortized $O(1)$ dynamic array resizing, internal iterators with early termination vs. external iterators (`HaySiguiente`, `VerActual`, `Siguiente`, `Insertar`, `Borrar`), stack-based expression evaluation, $k$-way sorted list merging.
   - *Python Translation*: Implemented in `00-prerequisites/data-structures/python/linear_structures.py`.
2. **Divide and Conquer** (`/algoritmos/material/guias/dyc/`):
   - *Topics*: Master Theorem ($T(n) = a T(n/b) + f(n)$), binary search variants (rotated arrays, peak element, magic index $A[i]=i$, integer square root), majority element in $O(n \log n)$ and $O(n)$ Boyer-Moore, Merge Sort, Karatsuba multiplication.
   - *Python Translation*: Integrated into `00-prerequisites/elementary-algorithms/` and `01-core-tda/divide-and-conquer/`.
3. **Comparative and Non-Comparative Sorting** (`/algoritmos/material/guias/ordenamientos/`):
   - *Topics*: Decision-tree $\Omega(n \log n)$ lower bound for comparison sorting, stability invariants, Counting Sort $O(n+k)$, LSD/MSD Radix Sort $O(d(n+b))$, Bucket Sort expected $O(n)$ under uniform distribution, hybrid multi-key sorting.
   - *Python Translation*: Implemented in `00-prerequisites/elementary-algorithms/python/sorting.py`.
4. **Dictionaries and Hashing** (`/algoritmos/material/guias/hash/`):
   - *Topics*: Universal and cryptographic/non-cryptographic hash functions (FNV-1a, polynomial rolling, Murmur/SipHash), Separate Chaining (open hashing) vs. Open Addressing (closed hashing with linear/quadratic probing and tombstone states), load factor $\alpha = n/m$ analysis, $O(n)$ set/sequence algorithms using hash tables.
   - *Python Translation*: Implemented in `00-prerequisites/data-structures/python/hash_tables.py`.
5. **Binary Search Trees, AVL Trees, and B-Trees** (`/algoritmos/material/guias/abb/`):
   - *Topics*: BST invariant, preorder/inorder/postorder/level-order traversals, Hibbard deletion, bounded range iteration (`IterarRango(ini, fin)` in $O(h + k)$), AVL balance factor $\text{bf}(v) \in \{-1,0,1\}$ and single/double rotations (LL, RR, LR, RL), Red-Black tree 2-3-4 isomorphism, B-Tree disk-page branching for external memory.
   - *Python Translation*: Implemented in `00-prerequisites/data-structures/python/trees.py`.
6. **Priority Queues and Heaps** (`/algoritmos/material/guias/heap/`):
   - *Topics*: Complete binary tree array representation, `upheap` ($O(\log n)$) and `downheap` ($O(\log n)$), Floyd's bottom-up `heapify` in $\Theta(n)$ time (with series summation proof $\sum_{h=0}^{\lfloor\log n\rfloor} \frac{n}{2^{h+1}} O(h) = O(n)$), in-place `heapsort`, streaming Top-$K$ in $O(n \log k)$ time.
   - *Python Translation*: Implemented in `00-prerequisites/data-structures/python/heap.py`.
7. **Graphs** (`/algoritmos/material/guias/grafos/`):
   - *Topics*: Directed/undirected/weighted representations, BFS (shortest unweighted paths, bipartiteness), DFS (tree/back/forward/cross edges, cycle detection, Tarjan's articulation points, bridges, and strongly connected components), topological sorting (Kahn's in-degree & DFS post-order), Dijkstra's algorithm, Bellman-Ford algorithm, Prim's and Kruskal's MST algorithms with Union-Find (path compression + union by rank).
   - *Python Translation*: Implemented in `00-prerequisites/graph-foundations/python/graph_algorithms.py`.

---

## 3. Investigation of Website 2: Theory of Algorithms (`algoritmos-rw.github.io/tda_bg/`)

### 3.1 Sections Investigated & Accessibility Status

| Section / URL Path | Subject & Contents Discovered | Relation to Local Material | Accessibility Status | Last Verified |
| :--- | :--- | :--- | :--- | :--- |
| **Main Page** (`/tda_bg/`) | Course overview, schedule, evaluation rules, links to lectures and practical assignments. | Matches local `tda/` structure. | Publicly accessible (verified). | 2026-11-03 |
| **Bibliography** (`/tda_bg/bibliografia/`) | Core textbooks: **Kleinberg & Tardos** (*Algorithm Design*, 2005 — primary course textbook); **Cormen, Leiserson, Rivest & Stein** (*Introduction to Algorithms*, CLRS); **Roughgarden** (*Algorithms Illuminated*); **Erickson** (*Algorithms*, 2019); **Sipser** (*Introduction to the Theory of Computation*); **Vazirani** (*Approximation Algorithms*); **Garey & Johnson** (*Computers and Intractability*). | Used as the primary reference baseline across all 9 units of `01-core-tda/`. | Publicly accessible (verified). | 2026-11-03 |
| **Course Material** (`/tda_bg/material/`) | Lecture slides, recorded YouTube lectures (Buchwald/Genender), solved class problems, and TP specifications. | All 44 `.pptx` slide decks are stored locally in `tda/clases/prePRIMERparcial/` and `tda/clases/preSEGUNDOparcial/`. | Website publicly accessible; external Google Drive links for slides are mirrored locally in `tda/clases/`. | 2026-11-03 |
| **Exercise Guides Index** (`/tda_bg/material/guias/`) | Nine thematic exercise guides covering the complete undergraduate TDA syllabus: (1) Divide and Conquer, (2) Greedy, (3) Backtracking, (4) Dynamic Programming, (5) Linear Programming, (6) Network Flows, (7) Reductions & Complexity Classes, (8) Approximation Algorithms, (9) Randomized Algorithms. | Partially mirrored in `tda/guia/` and `tda/rpl/`, where folders `8_aproximaciones` and `9_randomizados` were empty locally. | Publicly accessible (verified). | 2026-11-03 |

### 3.2 Detailed Analysis of All Nine Official TDA Themes (`/tda_bg/material/guias/`)

1. **Theme 1: Divide and Conquer (`/tda_bg/material/guias/dyc/`)**
   - *Official Scope*: Recurrence relations, Master Theorem, substitution/recursion-tree proofs, counting inversions in $O(n \log n)$, closest pair of points in $\mathbb{R}^2$ in $O(n \log n)$, Karatsuba integer multiplication $O(n^{\log_2 3})$, Strassen matrix multiplication $O(n^{\log_2 7})$, local minima in grids/trees.
   - *Additions Needed Beyond Official Baseline*: Akra–Bazzi theorem for unbalanced recurrences, Fast Fourier Transform (FFT) polynomial multiplication in $O(n \log n)$, linear-time deterministic selection (Median of Medians BFPRT).

2. **Theme 2: Greedy Algorithms (`/tda_bg/material/guias/greedy/`)**
   - *Official Scope*: Interval scheduling (earliest finish time), interval partitioning (depth lower bound), scheduling to minimize maximum lateness (earliest deadline first + exchange argument), Huffman prefix-free codes, Dijkstra/Prim/Kruskal optimality proofs, fractional knapsack, counterexamples showing when greedy fails.
   - *Additions Needed Beyond Official Baseline*: Formal distinction between **Greedy Stays Ahead**, **Exchange Arguments**, and **Matroid Theory** (Rado–Edmonds characterization of when greedy is exact for all non-negative weight functions).

3. **Theme 3: Backtracking (`/tda_bg/material/guias/bt/`)**
   - *Official Scope*: State-space tree exploration, feasibility pruning (*poda por factibilidad*) vs. optimality pruning (*poda por optimalidad* / Branch and Bound), $N$-Queens, Graph $k$-Coloring, Maximum Independent Set / Minimum Vertex Cover, Hamiltonian Cycle, Sudoku, Subset Sum, Isomorphism.
   - *Additions Needed Beyond Official Baseline*: Dancing Links (Algorithm X) for exact cover, DPLL / CDCL SAT solver connection, measure-and-conquer exact exponential time bounds (e.g., $O^*(1.3803^n)$ for Independent Set).

4. **Theme 4: Dynamic Programming (`/tda_bg/material/guias/pd/`)**
   - *Official Scope*: Bellman's Principle of Optimality, memoization vs. bottom-up tabulation, solution reconstruction via backpointers, Weighted Interval Scheduling (1D/2D), Segmented Least Squares, 0/1 Knapsack & pseudo-polynomial complexity, Subset Sum, Coin Change, Edit Distance (Levenshtein), Bellman-Ford & Floyd-Warshall, Matrix Chain Multiplication, Optimal BST.
   - *Additions Needed Beyond Official Baseline*: Convex Hull Trick & Divide-and-Conquer DP optimization (Knuth–Yao quadrangle inequality), bitmask DP (Held–Karp TSP in $O(n^2 2^n)$), and the complete $\Theta(n^2)$ Stratified Triangular Pyramid Digraph research case study (`tda/investigacion/pd_triangular_cm/`).

5. **Theme 5: Linear Programming (`/tda_bg/material/guias/pl/`)**
   - *Official Scope*: Continuous LP vs. Mixed-Integer Linear Programming (ILP/MILP), standard & canonical forms, geometric interpretation (convex polytopes, extreme points), modeling combinatorial problems (Vertex Cover, Set Cover, Max Flow, Min-Cost Flow, Matching, Knapsack, Coloring), LP relaxations, Simplex intuition.
   - *Additions Needed Beyond Official Baseline*: Rigorous proofs of Weak and Strong Duality (Farkas' Lemma), Complementary Slackness conditions, Total Unimodularity (Hoffman–Kruskal theorem explaining why bipartite matching and network flow LPs have integral vertices), Integrality Gaps, and equivalence of Separation and Optimization (Ellipsoid / Interior-Point overview).

6. **Theme 6: Network Flows (`/tda_bg/material/guias/flujo/`)**
   - *Official Scope*: Flow networks, capacity & conservation constraints, residual graphs $G_f$, augmenting paths, Ford–Fulkerson method, Max-Flow Min-Cut Theorem, Edmonds–Karp $O(V E^2)$, Dinic's algorithm $O(V^2 E)$ ($O(E\sqrt{V})$ on unit networks), maximum bipartite matching, edge-disjoint and vertex-disjoint paths (Menger's theorem), Project Selection (maximum weight closure), Baseball Elimination, Circulations with demands and lower bounds.
   - *Additions Needed Beyond Official Baseline*: Push–Relabel (Goldberg–Tarjan $O(V^2 E)$ / $O(V^3)$), Min-Cost Max-Flow (cycle-canceling and successive shortest path with Johnson potentials), Time-Expanded Networks (Ford–Fulkerson dynamic flows over time), and a bridge to modern $m^{1+o(1)}$ nearly-linear-time flow (Chen et al., FOCS 2022).

7. **Theme 7: Reductions and Computational Complexity (`/tda_bg/material/guias/reducciones/`)**
   - *Official Scope*: Decision vs. optimization problems, polynomial-time verifiers, classes $\text{P}$, $\text{NP}$, $\text{co-NP}$, Karp/Cook reductions ($\le_P$), NP-hardness & NP-completeness, Cook–Levin theorem overview, canonical reductions (SAT $\to$ 3-SAT $\to$ Independent Set $\leftrightarrow$ Vertex Cover $\leftrightarrow$ Clique; 3-SAT $\to$ Set Cover / Hitting Set; 3-SAT $\to$ 3-Coloring; 3-SAT $\to$ Directed/Undirected Hamiltonian Cycle $\to$ TSP; 3-SAT $\to$ Subset Sum $\to$ Knapsack / Partition; Subgraph Isomorphism; $k$-Cycle), 2-SAT in linear time via SCCs, Time/Space hierarchy overview ($\text{PSPACE}$, $\text{EXP}$).
   - *Additions Needed Beyond Official Baseline*: Formal Turing machine definition of $\text{NP}$ and $\text{co-NP}$, Karp–Lipton theorem & Polynomial Hierarchy ($\Sigma_k^P, \Pi_k^P$), strong vs. weak NP-completeness, PCP Theorem & inapproximability reductions, and Fine-Grained reductions (SETH, 3SUM, APSP).

8. **Theme 8: Approximation Algorithms (`/tda_bg/material/guias/aprox/`)**
   - *Official Scope*: Multiplicative approximation ratio $\alpha(n)$, greedy 2-approximation for Vertex Cover (maximal matching), greedy $\ln n$-approximation for Set Cover, greedy $2$-approximation and $(4/3 - \frac{1}{3m})$ LPT scheduling for Load Balancing (Graham's list scheduling), Christofides–Serdyukov $3/2$-approximation for Metric TSP ( vs. $2$-approx MST doubling), inapproximability of general TSP without triangle inequality, FPTAS for 0/1 Knapsack via value scaling, LP rounding for Weighted Vertex Cover, PTAS vs. FPTAS vs. APX.
   - *Additions Needed Beyond Official Baseline*: Primal–Dual schema for Set Cover / Feedback Vertex Set / Steiner Forest, Local Search for Max-Cut and $k$-Median, Randomized Rounding for Set Cover and Max-SAT, and SDP Goemans–Williamson $0.878$-approximation bridge.

9. **Theme 9: Randomized Algorithms (`/tda_bg/material/guias/randomizados/`)**
   - *Official Scope*: Las Vegas vs. Monte Carlo algorithms, linearity of expectation, Randomized Quicksort $O(n \log n)$ expected comparisons, Randomized Quickselect $O(n)$ expected time, Karger's randomized min-cut contraction algorithm ($\ge \frac{2}{n(n-1)}$ success probability) and Karger–Stein $O(n^2 \log^3 n)$, randomized $1/2$-approximation for Max-Cut and $7/8$-approximation for Max-3SAT, Universal Hashing, Miller–Rabin / Fermat primality testing, Freivalds' $O(n^2)$ matrix multiplication verification, Markov and Chebyshev inequalities, Chernoff–Hoeffding bounds.
   - *Additions Needed Beyond Official Baseline*: Method of Conditional Expectations for derandomization, Polynomial Identity Testing (Schwartz–Zippel lemma), Robin Karp rolling hash / fingerprinting, Lovász Local Lemma (Moser–Tardos constructive version), and expander walk / Martingale Azuma–Hoeffding concentration.

---

## 4. Mandatory Coverage Matrix

| Subject | Local Material (`ayed/`, `tda/`, `teoria/`) | Official Website (`algoritmos` & `tda_bg`) | Missing Content | New Destination |
| :--- | :--- | :--- | :--- | :--- |
| **Mathematical Foundations & Proof Techniques** | Scattered across `ayed/material/Clases/teorica/T02*.pptx` and `tda/clases/prePRIMERparcial/1_Complejidad.pptx`; no unified foundational text. | Covered in AyED FAQ and TDA introductory slides (asymptotics, recurrences). | Formal treatments of induction (weak/strong/structural), invariants, exchange arguments, discrete probability, and linear algebra for TCS. | `00-prerequisites/mathematical-foundations/` |
| **Core Data Structures (Stacks, Queues, Lists, Hash Tables, BST, AVL, B-Trees, Heaps, Union-Find)** | `ayed/estructuras/` (50 `.go` files), `ayed/guia/3..6`, `ayed/material/apuntes/*.pdf`, 45 `.pptx` decks. | Full 6-guide sequence on `/algoritmos/material/guias/` + 5 PDF notes (in Go). | Complete Python implementations with type hints and amortized/probabilistic proofs in English. | `00-prerequisites/data-structures/` & `python/algorithms/data_structures/` |
| **Graph Foundations & Elementary Algorithms (BFS, DFS, Topological Sort, SCC, Dijkstra, Bellman-Ford, MST, Sorting)** | `ayed/estructuras/grafo/` (`.py`), `ayed/guia/4_ordenamientos`, `ayed/guia/7_grafos/ejercicios.md`, `ayed/tps/tp3`. | Guides 4 & 7 on `/algoritmos/material/guias/` + Parcial 3 practice slides. | Unified English proofs of Tarjan's SCC/biconnectivity, comparison sorting lower bound $\Omega(n \log n)$, and non-comparative sorting analysis. | `00-prerequisites/graph-foundations/`, `00-prerequisites/elementary-algorithms/` |
| **01. Divide and Conquer** | `ayed/guia/2_divisionYConquista` (Go), `tda/guia/1_dyc` (16 `.py`), `tda/rpl/1_dyc` (15 `.py`), `tda/clases/prePRIMERparcial/2..4*.pptx`. | `/algoritmos/material/guias/dyc/` & `/tda_bg/material/guias/dyc/`. | Akra–Bazzi theorem, Fast Fourier Transform (FFT), deterministic $O(n)$ Median-of-Medians selection, Strassen matrix multiplication proof. | `01-core-tda/divide-and-conquer/` & `slides/core-tda/01-divide-and-conquer.html` |
| **02. Greedy Algorithms** | `tda/guia/2_greedy` (16 `.py`), `tda/rpl/2_greedy` (16 `.py`), `tda/tps/tp1`, `tda/clases/prePRIMERparcial/5..7*.pptx`. | `/tda_bg/material/guias/greedy/`. | Formal taxonomy of proof templates (Greedy Stays Ahead vs. Exchange Argument vs. Matroids) and systematic counterexample gallery. | `01-core-tda/greedy/` & `slides/core-tda/02-greedy-algorithms.html` |
| **03. Backtracking & Branch and Bound** | `tda/rpl/3_backtracking` (19 working `.py`; `guia/3_backtracking` has 18 empty 0B files), `tda/clases/prePRIMERparcial/8..12*.pptx`. | `/tda_bg/material/guias/bt/`. | Formal complexity bounding of search trees, Dancing Links / Exact Cover, and connection between Branch & Bound and LP relaxations. | `01-core-tda/backtracking/` & `slides/core-tda/03-backtracking-and-branch-and-bound.html` |
| **04. Dynamic Programming** | `tda/rpl/4_pd` (17 working `.py`), `tda/investigacion/pd_triangular_cm/` (52-file research paper), `tda/tps/tp2`, `tda/clases/prePRIMERparcial/13..15*.pptx`. | `/tda_bg/material/guias/pd/`. | English translation of the $\Theta(n^2)$ triangular pyramid digraph research paper, tree DP, bitmask DP (Held-Karp), and Knuth/D&C DP optimizations. | `01-core-tda/dynamic-programming/` & `slides/core-tda/04-dynamic-programming.html` |
| **05. Linear Programming & Duality** | `tda/guia/5_pl` (9 `.py`), `tda/rpl/5_pl` (6 `.py`), `tda/clases/prePRIMERparcial/16_Programacion Lineal.pptx`. | `/tda_bg/material/guias/pl/`. | Official course only covers LP/ILP modeling; missing Weak/Strong Duality, Farkas' Lemma, Complementary Slackness, Total Unimodularity, Integrality Gaps, and Separation/Optimization equivalence. | `01-core-tda/linear-programming/` & `slides/core-tda/05-linear-programming.html` |
| **06. Network Flows** | `tda/guia/6_flujo` (14 files), `tda/rpl/6_flujo` (4 `.py`), `tda/clases/preSEGUNDOparcial/1..5*.pptx`, `teoria/unidad_01` & `unidad_08`. | `/tda_bg/material/guias/flujo/`. | Dinic's $O(E\sqrt{V})$ unit-network proof, Push-Relabel, Min-Cost Max-Flow, and mathematically corrected Time-Expanded Dynamic Flows (fixing `teoria/unidad_01` errors). | `01-core-tda/network-flows/` & `slides/core-tda/06-network-flows.html` |
| **07. Reductions & Complexity Classes** | `tda/guia/7_reducciones` (7 exercises + 3 empty `basura.py`), `tda/tps/tp3`, `tda/clases/preSEGUNDOparcial/6..19*.pptx`. | `/tda_bg/material/guias/reducciones/`. | Complete English proofs of Cook–Levin and Karp's 21 reductions, $\text{co-NP}$, $\text{PSPACE}$, $\text{EXP}$, Polynomial Hierarchy, Approximation Hardness, and Fine-Grained reductions. | `01-core-tda/reductions-and-complexity/` & `slides/core-tda/07-reductions-and-complexity.html` |
| **08. Approximation Algorithms** | `tda/clases/preSEGUNDOparcial/20..22*.pptx`, `tda/parciales/2_Parcial2`, `tda/tps/tp3` (`tda/guia/8_aproximaciones` is empty!). | `/tda_bg/material/guias/aprox/`. | Entire Python implementation suite and 15–20 exercise bank (`problems.md` & `solutions.md`) covering Greedy approx, LP rounding, Primal-Dual, Local Search, Christofides, PTAS/FPTAS, and PCP connections. | `01-core-tda/approximation-algorithms/` & `slides/core-tda/08-approximation-algorithms.html` |
| **09. Randomized Algorithms** | `tda/clases/preSEGUNDOparcial/23_Algoritmos Randomizados.pptx`, `tda/parciales/2_Parcial2` (`tda/guia/9_randomizados` and `rpl/7_algoRandom` are empty!). | `/tda_bg/material/guias/randomizados/`. | Entire Python implementation suite and 15–20 exercise bank covering Las Vegas/Monte Carlo, Karger-Stein, QuickSelect/QuickSort, Universal Hashing, Freivalds, Schwartz-Zippel, Chernoff bounds, and Derandomization. | `01-core-tda/randomized-algorithms/` & `slides/core-tda/09-randomized-algorithms.html` |
| **Advanced TDA, Beyond TDA & Research Frontier** | `teoria/unidad_01` through `unidad_26` (`54` Spanish Markdown files with mathematical errors and `estilista` contamination). | Out of scope of undergraduate FIUBA websites. | Complete mathematical remediation, English translation, removal of `estilista` and `Level 6` fabrications, and integration of verified 2022–2026 STOC/FOCS/SODA literature. | `02-advanced-tda/`, `03-beyond-tda/`, `04-research-frontier/` |
