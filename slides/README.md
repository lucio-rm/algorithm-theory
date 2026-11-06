# Theory of Algorithms — Interactive HTML Lecture Slide System (`slides/`)

Welcome to the interactive HTML lecture slide deck system for the **Theory of Algorithms (Teoría de Algoritmos)** repository. Every deck in this directory is a self-contained, zero-dependency, 100% offline academic presentation engineered for university lectures, self-paced mastery, and PDF handout generation.

---

## 1. Architectural Highlights & Pedagogical Design

- **Zero External Dependencies (100% Offline)**: All presentation styling (`slides/shared/slides.css`) and interactive controller logic (`slides/shared/slides.js`) reside locally in `slides/shared/`. No external CDNs, fonts, or network requests are required.
- **University-Grade Pedagogical Arc**: Each lecture deck contains **12 to 16 rich, independent slides** structured around:
  1. **Learning Objectives & Motivating Question**
  2. **Concrete Worked Example with Inline SVG Diagrams**
  3. **Why Naive / Greedy / Unpruned Approaches Fail (Counterexamples)**
  4. **Formal Mathematical Model & Structural Invariants**
  5. **Step-by-Step Visual Algorithm Trace**
  6. **Clean Python Reference Implementation**
  7. **Progressive Step-by-Step Mathematical Proofs (`.fragment`)**
  8. **Asymptotic Complexity Comparison Tables**
  9. **Interactive Self-Assessment Quiz Cards with Instant Verification**
  10. **Connections Across Paradigms & Research Frontier Preview**

---

## 2. Keyboard Shortcuts & Interactive Controls

Open any `.html` file directly in any modern browser (`file://` or local static server).

| Shortcut / Control | Action |
| :--- | :--- |
| `ArrowRight` / `Space` / `PageDown` | Reveal next progressive proof/trace step (`.fragment`), or advance to the next slide |
| `ArrowLeft` / `PageUp` | Hide the last revealed `.fragment` step, or return to the previous slide |
| `Home` / `End` | Jump to the first slide (`Home`) or final slide (`End`) of the deck |
| `T` or **Theme Button** | Toggle between **Dark Mode** (deep slate/indigo) and **Light Mode** (clean university ivory/ink), persisted via `localStorage` |
| `O` or **Overview Button** | Open the interactive **Slide Overview Grid** showing all slides and fragment counts for instant navigation |
| `N` or **Notes Button** | Open the **Pedagogical & Speaker Notes Drawer** displaying lecture commentary, board tips, and common student pitfalls |
| `Escape` | Close the Slide Overview Grid or Pedagogical Notes Drawer |
| **Click Quiz Option** | Immediately verify self-assessment answers with mathematical explanations |

---

## 3. Printing Lecture Decks to PDF (`@media print`)

Every slide deck includes dedicated `@media print` rules in `slides/shared/slides.css`:
1. Open the desired `.html` lecture deck in Chromium, Chrome, Firefox, or Safari.
2. Press `Ctrl+P` (or `Cmd+P` on macOS) to open the system Print dialog.
3. Select **Save as PDF**, **Landscape** orientation, and enable **Background graphics**.
4. All slides automatically unroll sequentially with one slide per page, all progressive `.fragment` proof steps expanded to full visibility, and speaker notes appended cleanly beneath each slide.

---

## 4. Complete Index of Lecture Slide Decks

### Shared Presentation Engine (`slides/shared/`)
- [`shared/slides.css`](shared/slides.css) — Academic theme stylesheet, mathematical typography (`.math`, `.frac`, `.theorem-box`, `.proof-box`, `.invariant-box`, `.counterexample-box`), SVG theming, and `@media print` rules.
- [`shared/slides.js`](shared/slides.js) — Vanilla JavaScript presentation controller (keyboard navigation, `.fragment` reveal, Overview Grid `[O]`, Speaker Notes `[N]`, Theme Switcher `[T]`, offline Python syntax highlighter, and Quiz Engine).
- [`shared/template.html`](shared/template.html) — Documented starter template showcasing all slide components.

### Stage I: Prerequisites & Mathematical Foundations (`slides/prerequisites/`)
- [`prerequisites/00-foundations-and-data-structures.html`](prerequisites/00-foundations-and-data-structures.html) — **Foundations, Proof Techniques, Amortized Analysis & Core Data Structures** (Induction, contradiction, invariants, asymptotic hierarchy, aggregate/accounting/potential amortization, universal hashing, AVL & binary heaps, BFS/DFS/Dijkstra/Kruskal/Prim visual tour).

### Stage II: Core Theory of Algorithms (`slides/core-tda/`) — *Mandatory 9-Lecture Sequence & Modular Deep-Dives*
1. [`core-tda/01-divide-and-conquer.html`](core-tda/01-divide-and-conquer.html) — **Lecture 01: Divide and Conquer (Consolidated)** (Recurrence relations, Master Theorem & Akra-Bazzi recursion tree SVG, Counting Inversions merge trace, Closest Pair of Points 7-neighbor strip geometry SVG, Karatsuba & Strassen algebraic decompositions, FFT roots of unity).
   - [`core-tda/01a-divide-and-conquer-foundations.html`](core-tda/01a-divide-and-conquer-foundations.html) — **Lecture 01a: Divide & Conquer: Recurrences, Inversions & Selection** (Master Theorem 3 cases & recursion tree level sums SVG, Akra-Bazzi continuous asymptotics, Merge Sort & Counting Inversions trace, BFPRT deterministic $O(n)$ Median-of-Medians 30% quadrant SVG).
   - [`core-tda/01b-divide-and-conquer-geometry-and-transforms.html`](core-tda/01b-divide-and-conquer-geometry-and-transforms.html) — **Lecture 01b: Geometric Partition & Algebraic Transforms** (2D Closest Pair $\delta$-strip 8-box geometry SVG, Karatsuba integer multiplication $O(n^{1.585})$, Strassen matrix product $O(n^{2.807})$, Cooley-Tukey FFT butterfly signal graph & complex roots of unity SVG).
2. [`core-tda/02-greedy-algorithms.html`](core-tda/02-greedy-algorithms.html) — **Lecture 02: Greedy Algorithms & Matroid Foundations (Consolidated)** (Interval Scheduling timeline SVG, "Greedy Stays Ahead" structural induction, Exchange Argument for Minimizing Maximum Lateness, Optimal Caching / Belady's Farthest-in-Future, Huffman prefix tree SVG, Counterexample gallery, Matroid Rado-Edmonds theorem).
   - [`core-tda/02a-greedy-interval-scheduling-and-exchange.html`](core-tda/02a-greedy-interval-scheduling-and-exchange.html) — **Lecture 02a: Greedy Invariants, Scheduling & Exchange Arguments** (Interval Scheduling EFT timeline SVG, "Greedy Stays Ahead" structural induction, Interval Partitioning depth bound, Minimizing Maximum Lateness adjacent inversion swap SVG, Belady's Farthest-in-Future reduced schedule caching).
   - [`core-tda/02b-greedy-matroids-and-spanning-trees.html`](core-tda/02b-greedy-matroids-and-spanning-trees.html) — **Lecture 02b: Huffman Coding, Spanning Trees & Matroid Theory** (Huffman binary prefix tree SVG, Sibling Exchange Lemma, Minimum Spanning Trees, Cut & Cycle duality safe edge SVG, Kruskal & Prim, Matroid exchange axiom, Rado-Edmonds Theorem).
3. [`core-tda/03-backtracking-and-branch-and-bound.html`](core-tda/03-backtracking-and-branch-and-bound.html) — **Lecture 03: Backtracking & Branch and Bound (Consolidated)** (State-space search tree SVG, Feasibility vs. Optimality pruning trace, $N$-Queens bitmask symmetry breaking, Graph Coloring forward checking, Maximum Independent Set & TSP Branch-and-Bound LP/1-tree relaxations, Dancing Links DLX).
   - [`core-tda/03a-backtracking-state-space-search.html`](core-tda/03a-backtracking-state-space-search.html) — **Lecture 03a: Backtracking & State-Space Search** (Solution vectors, Cartesian space, feasibility bounding predicate, 4-Queens state-space tree & pruning SVG, $O(1)$ bitmask collision checks, state undo contracts, Graph Coloring MRV fail-first heuristic, Maximum Independent Set branch-and-reduce $O(1.1996^n)$, DPLL 3-SAT unit propagation, Warnsdorff's Knight's Tour, symmetry breaking).
   - [`core-tda/03b-branch-and-bound-and-pruning.html`](core-tda/03b-branch-and-bound-and-pruning.html) — **Lecture 03b: Branch and Bound & Optimization** (Land & Doig formulation, dual continuous relaxations, the 3 fathoming conditions, Dantzig fractional LP bound, 0/1 Knapsack B&B tree with fathomed nodes SVG, TSP Held-Karp 1-tree relaxation, DFS vs. Best-First A* memory tradeoffs, modern Branch-and-Cut MIP).
4. [`core-tda/04-dynamic-programming.html`](core-tda/04-dynamic-programming.html) — **Lecture 04: Dynamic Programming (Consolidated)** (Bellman Principle of Optimality & DAG topological view SVG, Weighted Interval Scheduling binary-search trace, 0/1 Knapsack table & pseudo-polynomial complexity, Edit Distance alignment grid, Bellman-Ford vs. Floyd-Warshall, Tree/Bitmask DP, and the $\Theta(n^2)$ **Stratified Triangular Pyramid Digraph** case study SVG).
   - [`core-tda/04a-dynamic-programming-foundations.html`](core-tda/04a-dynamic-programming-foundations.html) — **Lecture 04a: Dynamic Programming Foundations** (Overlapping subproblems, memoization vs. bottom-up, Fibonacci redundant tree SVG, 0/1 Knapsack 2D table fill SVG, Edit Distance alignment matrix SVG, Matrix Chain Multiplication diagonal wavefront SVG).
   - [`core-tda/04b-dynamic-programming-advanced-and-dag.html`](core-tda/04b-dynamic-programming-advanced-and-dag.html) — **Lecture 04b: Advanced Dynamic Programming & DAG Reductions** (General DAG topological wavefront SVG, Tree DP subtree aggregation SVG, Bitmask DP for TSP, and the $\Theta(n^2)$ Stratified Triangular Pyramid Digraph case study SVG).
5. [`core-tda/05-linear-programming.html`](core-tda/05-linear-programming.html) — **Lecture 05: Linear Programming & Duality Theory (Consolidated)** (2D polytope & Simplex vertex-walk SVG, Standard/Slack forms, Weak & Strong Duality theorems, Farkas' Lemma geometric separation, Complementary Slackness primal-dual optimality conditions, Total Unimodularity Hoffman-Kruskal theorem, Vertex Cover integrality gap on $K_n$).
   - [`core-tda/05a-linear-programming-polyhedra-simplex.html`](core-tda/05a-linear-programming-polyhedra-simplex.html) — **Lecture 05a: Linear Programming: Polyhedra & Simplex** (2D polytope geometry with objective level curves SVG, 3D Simplex vertex-walk SVG, Standard & Slack forms, Basic Feasible Solutions, pivot operations, Bland's anti-cycling rule).
   - [`core-tda/05b-linear-programming-duality-and-farkas.html`](core-tda/05b-linear-programming-duality-and-farkas.html) — **Lecture 05b: Linear Programming: Duality & Farkas' Lemma** (Farkas' separating hyperplane SVG, Weak and Strong Duality, Complementary Slackness balance scale SVG, Hoffman-Kruskal Total Unimodularity, Integrality gap on $K_n$).
6. [`core-tda/06-network-flows.html`](core-tda/06-network-flows.html) — **Lecture 06: Network Flows, Cuts & Matchings (Consolidated)** (Flow conservation & Residual Graph $G_f$ backward-edge SVG, Why naive path packing fails zig-zag counterexample SVG, Ford-Fulkerson & Max-Flow Min-Cut 3-way equivalence proof, Edmonds-Karp $O(VE^2)$ vs. Dinic's blocking flow $O(V^2E)$, Bipartite Matching $O(E\sqrt{V})$, Project Selection closure).
   - [`core-tda/06a-network-flows-foundations.html`](core-tda/06a-network-flows-foundations.html) — **Lecture 06a: Network Flows Foundations** (Flow conservation, Residual Graph $G_f$ forward and backward arcs SVG, $s$-$t$ cut boundary crossing SVG, Ford-Fulkerson method, Max-Flow Min-Cut 3-way equivalence proof, Edmonds-Karp $O(VE^2)$ shortest-path augmentation).
   - [`core-tda/06b-network-flows-dinic-and-matching.html`](core-tda/06b-network-flows-dinic-and-matching.html) — **Lecture 06b: Dinic's Algorithm, Unit Networks & Combinatorial Reductions** (Layered level DAG $L_G$ & edge pruning SVG, Dinic's blocking flow with `ptr[]` optimization $O(V^2E)$, Unit capacity networks & Hopcroft-Karp $O(E\sqrt{V})$ bipartite matching, König's min-cut equivalence SVG, Hall's Marriage Theorem, Vertex splitting & Menger's paths, Circulations with demands, Project Selection maximum-weight closure).
7. [`core-tda/07-reductions-and-complexity.html`](core-tda/07-reductions-and-complexity.html) — **Lecture 07: Polynomial-Time Reductions & NP-Completeness (Consolidated)** (Complexity landscape Euler diagram SVG of $\text{P}, \text{NP}, \text{co-NP}, \text{NP-hard}, \text{NP-complete}$, Reduction directionality trap, Cook-Levin tableau overview, 3-SAT $\to$ Independent Set $\leftrightarrow$ Vertex Cover $\to$ Clique gadget SVGs, 3-SAT $\to$ 3-Coloring & Subset Sum base-$B$ table, 2-SAT SCCs vs. 3-SAT phase transition).
   - [`core-tda/07a-reductions-and-p-vs-np.html`](core-tda/07a-reductions-and-p-vs-np.html) — **Lecture 07a: Reductions & P vs. NP Foundations** (Optimization vs Decision self-reduction, Deterministic P & Invariance Thesis, Non-deterministic NP & Short Certificates, Karp reductions $A \le_P B$ & directionality trap SVG, Complexity landscape Euler diagram SVG, Cook-Levin computation tableau SVG, 3-SAT to Independent Set gadget SVG, Graph Equivalence Triangle IS = VC = Clique SVG, Python verifiers for 3-SAT & IS).
   - [`core-tda/07b-space-complexity-and-fine-grained.html`](core-tda/07b-space-complexity-and-fine-grained.html) — **Lecture 07b: Space Complexity, 2-SAT, ETH & Industrial SAT** (Karp's 21 problems reduction tree SVG, Weak vs Strong NP-completeness & pseudo-polynomial time, 2-SAT linear time in P via Implication Digraph & SCC Condensation DAG SVG, Savitch's Theorem $\mathbf{PSPACE}=\mathbf{NPSPACE}$, TQBF & 2-player games, Exponential Time Hypothesis ETH/SETH conditional lower bounds, Modern CDCL solvers & 2-watched literals, Ladner's theorem & Relativization barrier).
8. [`core-tda/08-approximation-algorithms.html`](core-tda/08-approximation-algorithms.html) — **Lecture 08: Approximation Algorithms & Inapproximability (Consolidated)** (PTAS/FPTAS/APX taxonomy, Vertex Cover 2-approximation maximal matching SVG vs. naive max-degree counterexample, Set Cover $H_n \approx \ln n$ harmonic dual charging, Metric TSP 2-approx vs. Christofides-Serdyukov $3/2$-approx Eulerian tour SVG, Knapsack FPTAS value scaling, Deterministic & Randomized LP rounding).
   - [`core-tda/08a-approximation-foundations-and-greedy.html`](core-tda/08a-approximation-foundations-and-greedy.html) — **Lecture 08a: Approximation Algorithms: Greedy, Dual Charging & Inapproximability** (Approximation ratios, Vertex Cover maximal matching 2-approx SVG, Set Cover harmonic dual charging $H_n$, Metric TSP 2-approx vs Christofides-Serdyukov $3/2$-approx Eulerian tour SVG, Knapsack FPTAS dynamic programming value scaling, Inapproximability thresholds & PCP theorem).
   - [`core-tda/08b-lp-rounding-and-primal-dual.html`](core-tda/08b-lp-rounding-and-primal-dual.html) — **Lecture 08b: LP Rounding, Primal-Dual Schema & Semidefinite Programming** (Continuous LP relaxation & integrality gap, Deterministic threshold rounding for Vertex Cover, Randomized LP rounding for Set Cover & Max-SAT with Chernoff concentration bounds, Primal-Dual schema with dual complementary slackness, Semidefinite Programming SDP & Goemans-Williamson $0.87856$ hyperplane rounding SVG).
9. [`core-tda/09-randomized-algorithms.html`](core-tda/09-randomized-algorithms.html) — **Lecture 09: Randomized Algorithms & Concentration Inequalities (Consolidated)** (Las Vegas vs. Monte Carlo probability amplification diagram, Randomized Quicksort $2n \ln n$ indicator analysis, Karger's Min-Cut edge contraction SVG & Karger-Stein $O(n^2 \log^3 n)$, Markov/Chebyshev/Chernoff tail bounds, Freivalds' $O(n^2)$ matrix verification & Schwartz-Zippel PIT, Method of Conditional Expectations derandomization).
   - [`core-tda/09a-randomized-las-vegas-and-monte-carlo.html`](core-tda/09a-randomized-las-vegas-and-monte-carlo.html) — **Lecture 09a: Randomized Algorithms: Las Vegas, Monte Carlo, Tail Bounds & Karger's Min-Cut** (Las Vegas vs. Monte Carlo probability amplification, Randomized Quicksort harmonic expectations, Karger's Min-Cut multigraph edge contraction SVG, Markov/Chebyshev/Chernoff concentration inequalities).
   - [`core-tda/09b-derandomization-and-probabilistic-method.html`](core-tda/09b-derandomization-and-probabilistic-method.html) — **Lecture 09b: Derandomization, Freivalds & The Probabilistic Method** (Karger-Stein $O(n^2 \log n)$ recursive branching, Freivalds $O(n^2)$ matrix verification & nullspace projection SVG, Erdős 1947 Ramsey lower bound & Max-Cut expectation, Method of Conditional Expectations decision tree SVG, and Randomized Complexity Classes ZPP/RP/BPP & P = BPP conjecture).

### Stage III: Advanced Algorithmic Paradigms (`slides/advanced-tda/`)
- [`advanced-tda/01-advanced-algorithmic-paradigms.html`](advanced-tda/01-advanced-algorithmic-paradigms.html) — **Submodular Optimization, Treewidth, SDP Rounding, Cell-Probe Lower Bounds, Streaming, Metric Embeddings & Fine-Grained Complexity** (Nemhauser-Wolsey $(1-1/e)$ & Continuous Greedy, Nice Tree Decompositions & Courcelle's Theorem, Goemans-Williamson $0.87856$ SDP hyperplane rounding SVG, Pătrașcu cell-probe bounds, Count-Min/AMS sketches, Bourgain & FRT tree embeddings, SETH/OV/3SUM/APSP hardness web).

### Stage IV: Beyond TDA — Multiverse Branches & Theoretical Foundations (`slides/beyond-tda/`)
- [`beyond-tda/01-game-theory-information-and-computability.html`](beyond-tda/01-game-theory-information-and-computability.html) — **Algorithmic Game Theory, Information Theory, Communication Complexity & Computability** (Nash Equilibria, PPAD, Price of Anarchy in Pigou/Braess networks SVG, VCG truthfulness, EF1/EFX/MMS fair division, Shannon entropy & Kraft inequality, Set Disjointness $\Omega(n)$ communication lower bound, Turing diagonalization, Rice's theorem, Safra's Büchi determinization & Parity Games).
- [`beyond-tda/02-proof-complexity-and-verification.html`](beyond-tda/02-proof-complexity-and-verification.html) — **Proof Complexity, Interactive Proofs & Automated Formal Verification** (Cook-Reckhow program, Resolution size-width trade-offs, Cutting Planes, Frege systems, Polynomial Calculus, interactive proof hierarchy $\text{IP}=\text{PSPACE}$ & Arthur-Merlin, SMT DPLL(T) architecture, Hoare Logic, Separation Logic frame rule, and Program Synthesis CEGIS).
- [`beyond-tda/03-statistical-physics-and-continuous-opt.html`](beyond-tda/03-statistical-physics-and-continuous-opt.html) — **Statistical Physics, Spin Glasses & Riemannian Continuous Optimization** (Ising and Potts models, Gibbs measures, random constraint satisfaction phase transitions, replica symmetry breaking, Overlap Gap Property (OGP), self-concordant barrier interior-point methods, Riemannian manifolds & geodesics, natural gradient descent, and Jordan-Kinderlehrer-Otto (JKO) Wasserstein gradient flows).

### Stage V: Research Frontier & Millennium Problems (`slides/research-frontier/`)
- [`research-frontier/01-contemporary-breakthroughs-2022-2026.html`](research-frontier/01-contemporary-breakthroughs-2022-2026.html) — **Contemporary Breakthroughs in Theoretical Computer Science (2022–2026)** (Chen et al. FOCS 2022 $m^{1+o(1)}$ Min-Cost Flow dynamic $\ell_1$-IPM, Fineman STOC 2024 $\tilde{O}(mn^{8/9})$ Negative-Weight Shortest Paths, Duan et al. STOC 2025 $O(m \log^{2/3} n)$ deterministic SSSP bypassing the sorting barrier, Cook-Mertz STOC 2024 Tree Evaluation & Williams STOC 2025 $\text{TIME}[t] \subseteq \text{SPACE}[\sqrt{t \log t}]$, Bender et al. FOCS 2024 Elastic & Funnel Hashing).
- [`research-frontier/02-post-phd-millennium-frontiers.html`](research-frontier/02-post-phd-millennium-frontiers.html) — **Post-PhD Millennium Frontiers & Structural Hardness** (Smale's 9th problem & strongly polynomial LP, Dynamic Optimality conjecture & Splay trees, Unique Games Conjecture (UGC) & Khot's threshold, Random 3-SAT satisfiability threshold $\alpha_s \approx 4.267$, Structural barrier theorems: Baker-Gill-Solovay Relativization, Razborov-Rudich Natural Proofs, Aaronson-Wigderson Algebrization, and the MIP* = RE undecidability revolution).
