# Definitive Five-Stage Curriculum Map (`docs/curriculum-map.md`)

**Repository**: `theory-of-algorithms`  
**Last Updated**: November 3, 2026

---

## 1. Architectural Philosophy

The **`theory-of-algorithms`** curriculum is structured as a directed acyclic dependency graph (with bidirectional paradigm bridges) spanning five progressive academic stages:

```mermaid
flowchart TD
    S0["Stage 00: Prerequisites & Foundations\n(Discrete Math, Proofs, Data Structures, Graphs, Sorting)"]
    S1["Stage 01: Core Theory of Algorithms (TDA)\n(9 Classical Paradigms: D&C, Greedy, BT, DP, LP, Flows, NP, Approx, Rand)"]
    S2["Stage 02: Advanced TDA & Mastery\n(Matroids/Submodular, FPT/Treewidth, SDP/SoS, Cuts, m^{1+o(1)} Flows, Online, Cell-Probe, Streaming, Sublinear, Embeddings, Fine-Grained)"]
    S3["Stage 03: Beyond TDA & Neighboring Disciplines\n(Algorithmic Game Theory, Information Theory, Computability/Logic, Spectral/OCO/Lattices/Privacy/Topology)"]
    S4["Stage 04: Research Frontier & PhD Preparation\n(STOC/FOCS/SODA 2022–2026 Breakthroughs, Open Problems, Paper Database, PhD Pathways)"]

    S0 --> S1
    S1 --> S2
    S1 --> S3
    S2 --> S4
    S3 --> S4
```

Every topic directory is self-contained, English-only, Python-backed, and linked both to its HTML slide deck in [`slides/`](../slides/) and to its node in the interactive root dashboard ([`index.html`](../index.html) / [`data/study-path.json`](../data/study-path.json)).

---

## 2. Detailed Stage-by-Stage Curriculum Map

### Stage 00: Prerequisites and Foundations (`00-prerequisites/`)

Designed to solidify every mathematical and computational prerequisite required before starting Theory of Algorithms.

| Module | Directory | Core Topics Covered | Prerequisites | Unlocks |
| :--- | :--- | :--- | :--- | :--- |
| **00.1 Mathematical Foundations & Proof Techniques** | `00-prerequisites/mathematical-foundations/` | Propositional/predicate logic, proof by contradiction & contrapositive, weak/strong/structural induction, loop invariants, potential functions & amortized analysis, asymptotic notation ($O, \Omega, \Theta, o, \omega$), recurrence relations (substitution, recursion trees, Master Theorem), discrete probability (expectation, variance, Markov/Chebyshev/Chernoff preview), linear algebra foundations. | High-school algebra & calculus | All of Stage 00 and Stage 01 |
| **00.2 Core Data Structures** | `00-prerequisites/data-structures/` | ADTs vs. concrete implementations, dynamic stacks & linked queues, singly/doubly linked lists & iterators, Separate Chaining & Open Addressing hash tables (FNV-1a, tombstones, load factor $\alpha$), BSTs, AVL trees, Red-Black & B-tree principles, Binary Heaps ($O(n)$ Floyd `heapify`), Disjoint-Set Union-Find ($\alpha(n)$ path compression + union by rank). | `00.1` | `00.3`, `00.4`, `01.02` (Greedy), `01.06` (Flows) |
| **00.3 Graph Foundations** | `00-prerequisites/graph-foundations/` | Graph representations (adjacency list, matrix, edge list), BFS & shortest unweighted paths, bipartiteness & odd cycles, DFS edge classification, topological sort (Kahn & DFS), Tarjan's SCCs, articulation points & bridges, Dijkstra's algorithm, Bellman-Ford, Prim's & Kruskal's MST algorithms. | `00.1`, `00.2` | `01.02` (Greedy), `01.03` (Backtracking), `01.04` (DP), `01.06` (Flows), `01.07` (Reductions) |
| **00.4 Elementary Algorithms & Sorting** | `00-prerequisites/elementary-algorithms/` | Binary search on arrays and monotone predicates, Merge Sort, Quicksort, Heapsort, $\Omega(n \log n)$ decision-tree lower bound, Counting Sort, LSD/MSD Radix Sort, Bucket Sort, streaming Top-$K$ selection. | `00.1`, `00.2` | `01.01` (Divide & Conquer), `01.09` (Randomized) |
| **00.5 Diagnostic Assessment** | `00-prerequisites/diagnostic-exercises/` | 20 cumulative diagnostic problems testing proof writing, recurrence solving, data-structure invariants, and graph modeling prior to Stage 01. | `00.1`–`00.4` | Readiness check for Stage 01 |

---

### Stage 01: Core Theory of Algorithms (`01-core-tda/`)

The nine foundational families of undergraduate Theory of Algorithms, expanded beyond the FIUBA baseline with rigorous proofs, counterexamples, 15–20 graded exercises (Levels 0–5), and tested Python implementations.

| ID | Subject | Directory | Core Concepts & Canonical Algorithms | Direct Prerequisites | Unlocks in Stages 01–04 |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **01.01** | **Divide and Conquer** | `01-core-tda/divide-and-conquer/` | Master Theorem & Akra-Bazzi, Counting Inversions, Closest Pair of Points in $\mathbb{R}^2$, Karatsuba & Toom-Cook multiplication, Strassen matrix multiplication, Median-of-Medians $O(n)$ selection, Fast Fourier Transform (FFT). | `00.1`, `00.4` | `01.04` (DP), `02.10` (Fine-Grained), `02.07` (Sublinear) |
| **01.02** | **Greedy Algorithms** | `01-core-tda/greedy/` | Greedy Stays Ahead, Exchange Arguments, Interval Scheduling & Partitioning, Minimizing Maximum Lateness, Huffman Coding, Fractional Knapsack, Dijkstra/Prim/Kruskal optimality, Matroid foundations, systematic failure counterexamples. | `00.1`–`00.3` | `01.08` (Approx), `02.01` (Matroids & Submodular), `02.06` (Online) |
| **01.03** | **Backtracking & Branch and Bound** | `01-core-tda/backtracking/` | State-space trees, feasibility vs. optimality pruning, Branch and Bound relaxations, $N$-Queens, Graph Coloring, Max Independent Set / Vertex Cover, Hamiltonian Cycle, Subset Sum, Exact Cover / Sudoku, DPLL SAT solving. | `00.1`–`00.3` | `01.04` (DP), `01.07` (Reductions), `02.02` (FPT & Treewidth) |
| **01.04** | **Dynamic Programming** | `01-core-tda/dynamic-programming/` | Bellman's Principle of Optimality, DAG view of DP, memoization vs. bottom-up & space compression, Weighted Interval Scheduling, Segmented Least Squares, 0/1 Knapsack (pseudo-polynomial time), Subset Sum, Edit Distance, Matrix Chain, Optimal BST, Bellman-Ford/Floyd-Warshall, Held-Karp bitmask DP, and the $\Theta(n^2)$ Stratified Triangular Pyramid Digraph case study. | `00.1`–`00.3`, `01.01`, `01.03` | `01.08` (FPTAS), `02.02` (Treewidth DP), `03.04` (Tropical Geometry / MaxEnt IRL) |
| **01.05** | **Linear Programming** | `01-core-tda/linear-programming/` | Standard/canonical forms, convex polytopes & extreme points, Simplex method, Weak & Strong Duality, Farkas' Lemma, Complementary Slackness, ILP modeling, LP relaxations, Integrality Gaps, Total Unimodularity (Hoffman-Kruskal), Ellipsoid/Interior-Point & Separation-Optimization equivalence. | `00.1`, `01.04` | `01.06` (Flows), `01.08` (LP Rounding & Primal-Dual), `02.03` (SDP/SoS), `02.04` (Cutting Planes) |
| **01.06** | **Network Flows** | `01-core-tda/network-flows/` | Flow networks, residual graphs, Ford-Fulkerson, Max-Flow Min-Cut Theorem, Edmonds-Karp $O(VE^2)$, Dinic $O(V^2E)$ / $O(E\sqrt{V})$, Push-Relabel, Bipartite Matching, Menger's Disjoint Paths, Project Selection, Baseball Elimination, Circulations with demands & lower bounds, Min-Cost Flow, Time-Expanded Dynamic Flows. | `00.3`, `01.02`, `01.05` | `01.07` (Reductions), `02.05` (Dynamic & $m^{1+o(1)}$ Flows), `03.01` (Market Equilibria) |
| **01.07** | **Reductions & Complexity** | `01-core-tda/reductions-and-complexity/` | Decision vs. optimization problems, $\text{P}$, $\text{NP}$, $\text{co-NP}$, polynomial-time verifiers, Karp/Cook reductions, Cook-Levin Theorem, 3-SAT, Independent Set, Vertex Cover, Clique, Set Cover, Hitting Set, Dominating Set, 3-Coloring, Hamiltonian Cycle/Path, TSP, Subset Sum, Knapsack, 2-SAT in $O(V+E)$, $\text{PSPACE}$, $\text{EXP}$, Polynomial Hierarchy, PCP & Fine-Grained preview. | `01.03`–`01.06` | `01.08` (Approx), `01.09` (Randomized), `02.02` (FPT), `02.11` (Fine-Grained), `03.03` (Computability) |
| **01.08** | **Approximation Algorithms** | `01-core-tda/approximation-algorithms/` | Approximation ratio $\alpha$, Vertex Cover 2-approx, Set Cover $\ln n$-approx, Load Balancing (LPT $4/3$-approx), Metric TSP (2-approx & Christofides $3/2$-approx), Knapsack FPTAS, LP Rounding, Primal-Dual schema, Local Search, Randomized Rounding, PTAS/FPTAS/APX & PCP hardness. | `01.02`, `01.04`, `01.05`, `01.07` | `02.01` (Submodular), `02.03` (SDP Goemans-Williamson), `02.10` (Metric Embeddings) |
| **01.09** | **Randomized Algorithms** | `01-core-tda/randomized-algorithms/` | Las Vegas vs. Monte Carlo, Randomized Quicksort & Quickselect, Karger & Karger-Stein Min-Cut, Markov/Chebyshev/Chernoff-Hoeffding bounds, Universal Hashing, Freivalds' verification, Schwartz-Zippel PIT, Miller-Rabin primality, Randomized Max-Cut/Max-3SAT, Conditional Expectations Derandomization, Lovász Local Lemma. | `00.1`, `00.4`, `01.01`, `01.07`, `01.08` | `02.08` (Streaming), `02.09` (Sublinear), `02.10` (FRT Trees), `03.02` (Information Theory) |

---

### Stage 02: Advanced Theory of Algorithms and Mastery (`02-advanced-tda/`)

Each module follows the mandatory 10-point analytical structure (classical origin, why classical fails, new mathematics, algorithmic mechanism, assumptions, complexity guarantees, limitations, lower bounds, cross-paradigm connections, and active research directions) plus an explicit **Mastery Checklist**.

| ID | Advanced Module | Directory | Extends Core Paradigm | Key Theorems & Algorithms |
| :---: | :--- | :--- | :--- | :--- |
| **02.01** | **Matroid & Submodular Optimization** | `02-advanced-tda/matroid-and-submodular-optimization/` | `01.02` Greedy, `01.08` Approx | Rado-Edmonds theorem, Matroid Intersection, Nemhauser-Wolsey $(1-1/e)$ greedy bound, Multilinear Extension $F(x)$ & Vondrák's Continuous Greedy, Feige's $(1-1/e)$ hardness. |
| **02.02** | **Parameterized Algorithms & Treewidth** | `02-advanced-tda/parameterized-algorithms-and-treewidth/` | `01.03` Backtracking, `01.04` DP, `01.07` NP | FPT vs. XP, Bounded Search Trees, Kernelization (Crown & Nemhauser-Trotter for Vertex Cover), Nice Tree Decompositions, Treewidth DP, Courcelle's Theorem, $W$-hierarchy ($W[1], W[2]$). |
| **02.03** | **Convex Hierarchies: SDP & Sum-of-Squares** | `02-advanced-tda/convex-hierarchies-sdp-and-sos/` | `01.05` LP, `01.08` Approx | PSD cone, Goemans-Williamson $0.87856$ Max-Cut rounding, Lovász $\vartheta$-function, Lasserre / Sum-of-Squares (SoS) hierarchy, Pseudo-expectations, Grigoriev/Schoenebeck degree-$\Omega(n)$ 3-XOR lower bound, Barak et al. Planted Clique bounds. |
| **02.04** | **Cutting Planes & Lift-and-Project Hierarchies** | `02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies/` | `01.05` LP/ILP | Gomory fractional cuts, Chvátal-Gomory closure & rank (corrected $K_n$ Odd Set rank), Balas-Ceria-Cornuéjols, Lovász-Schrijver ($N, N_+$) & Sherali-Adams hierarchies, Rothvoss $2^{\Omega(n)}$ matching extension complexity. |
| **02.05** | **Dynamic & Nearly-Linear-Time Network Flows** | `02-advanced-tda/dynamic-and-nearly-linear-flows/` | `01.05` LP, `01.06` Flows | Ford-Fulkerson Temporally Repeated Flows (Quickest Flow), Electrical Flows & Graph Laplacians (Spielman-Teng), $\ell_1$-Interior Point Methods & Dynamic Min-Ratio Cycles (Chen et al. FOCS 2022 $m^{1+o(1)}$ exact min-cost flow), Bernstein et al. FOCS 2022 combinatorial decremental SSR. |
| **02.06** | **Online & Learning-Augmented Algorithms** | `02-advanced-tda/online-and-learning-augmented-algorithms/` | `01.02` Greedy, `01.09` Rand | Competitive analysis, Ski Rental, Marking & $H_k$ randomized paging (Fiat et al.), Primal-Dual online framework (Buchbinder-Naor), Learning-Augmented Consistency vs. Robustness pareto frontier (Lykouris-Vassilvitskii, Purohit et al.). |
| **02.07** | **Dynamic Graph Algorithms & Cell-Probe Complexity** | `02-advanced-tda/dynamic-graph-algorithms-and-cell-probe/` | `00.2` Data Structures, `00.3` Graphs | Euler Tour Trees (Henzinger-King), Holm-de Lichtenberg-Thorup $O(\log^2 n)$ amortized connectivity, Kapron-King-Mountjoy $\ell_0$-sampling connectivity, Yao's Cell-Probe model, Pătrașcu-Demaine $\Omega(\log n)$ dynamic connectivity lower bound. |
| **02.08** | **Streaming Algorithms & Linear Sketches** | `02-advanced-tda/streaming-algorithms-and-linear-sketches/` | `01.09` Randomized | Morris counter, Flajolet-Martin / HyperLogLog $F_0$, Alon-Matias-Szegedy $F_2$ sketch, Count-Min & Count-Sketch heavy hitters, Turnstile $\ell_p$-sampling, Adversarial Robust Streaming (Ben-Eliezer et al., Hassidim et al.). |
| **02.09** | **Sublinear Algorithms & Property Testing** | `02-advanced-tda/sublinear-algorithms-and-property-testing/` | `01.09` Randomized | Blum-Luby-Rubinfeld linearity test, Goldreich-Goldwasser-Ron dense graph testing vs. Szemerédi Regularity Tower, Bounded-degree graph testing (Goldreich-Ron), Valiant-Valiant $\Theta(n/\log n)$ support & entropy estimation. |
| **02.10** | **Metric Embeddings: Bourgain & FRT Trees** | `02-advanced-tda/metric-embeddings-bourgain-and-frt/` | `01.08` Approx, `01.09` Rand | Fréchet embeddings, Bourgain's $O(\log n)$ $\ell_2$/$\ell_p$ embedding (with corrected probability analysis), Linial-London-Rabinovichexpander $\Omega(\log n)$ lower bound, Bartal & Fakcharoenphol-Rao-Talwar (FRT) $O(\log n)$ probabilistic tree embeddings, Johnson-Lindenstrauss lemma. |
| **02.11** | **Fine-Grained Complexity** | `02-advanced-tda/fine-grained-complexity/` | `01.01` D&C, `01.04` DP, `01.07` NP | ETH & SETH (Impagliazzo-Paturi), Williams' $O(2^n/\sqrt{n})$ Orthogonal Vectors to Edit Distance / LCS / Fréchet $\Omega(n^{2-o(1)})$ reductions, 3SUM conjecture, All-Pairs Shortest Paths (APSP) & Negative Triangle equivalence (Williams-Williams), OMv conjecture (Henzinger et al.). |

---

### Stage 03: Beyond Theory of Algorithms (`03-beyond-tda/`)

Explores both upstream foundational disciplines (Computability, Information Theory) and sister/downstream fields deeply connected to algorithm design.

| Branch | Directory / Files | Relationship to TDA | Core Topics Covered |
| :--- | :--- | :--- | :--- |
| **03.01 Algorithmic Game Theory** (Mandatory) | `03-beyond-tda/algorithmic-game-theory/` | Combines optimization, LP duality, and complexity ($\text{PPAD}$) with strategic incentives. | Strategic games, Nash Equilibrium & $\text{PPAD}$-completeness (Daskalakis-Goldberg-Papadimitriou), Price of Anarchy/Stability (Roughgarden-Tardos selfish routing, $(4/3)$ linear latency), Mechanism Design (VCG, Myerson's Lemma), Fair Division (EF1, EFX, Round-Robin, Envy-Cycle Elimination), Nash Social Welfare & Eisenberg-Gale Convex Program, No-Regret Learning & Coarse Correlated Equilibria. |
| **03.02 Information Theory** (Mandatory) | `03-beyond-tda/information-theory/` | Provides unconditional lower-bound machinery for sorting, streaming, data structures, and distributed algorithms. | Shannon Entropy $H(X)$, KL Divergence & Pinsker's Inequality, Mutual Information & Fano's Inequality, Source Coding (Kraft-McMillan, Huffman, Shannon-Fano-Elias), Channel Capacity (Shannon's Noisy Channel Theorem), Kolmogorov Complexity & Incompressibility Method, Yao's Communication Complexity (Disjointness $\Omega(n)$, Index $\Omega(n)$) and streaming lower bounds. |
| **03.03 Computability Theory, Logic & Formal Verification** (Mandatory) | `03-beyond-tda/computability-theory/` | Establishes the absolute limits of computation before time/space complexity begins. | Turing Machines, Church-Turing Thesis, Universal TM, Diagonalization & Halting Problem, Rice's Theorem, Many-One ($\le_m$) & Turing ($\le_T$) reducibility, Post's Correspondence Problem, Arithmetical Hierarchy, Büchi Automata, Rabin's Tree Theorem ($S2S$), Parity Games (Calude et al. quasi-polynomial algorithm), Curry-Howard Isomorphism, Dependent Types & Lean 4 formal verification. |
| **03.04 Connected Theoretical Fields** | `03-beyond-tda/other-fields/` | Specialized mathematical and algorithmic intersections audited and rebuilt from the legacy corpus. | 1. `spectral-graph-theory-and-geometric-layouts.md` (Graph Laplacians, Cheeger's Inequality, Fiedler vector, Barnes-Hut octrees)<br>2. `online-convex-optimization-and-mirror-descent.md` (Bregman divergences, Mirror Descent, Optimistic OMD, Tsallis entropy)<br>3. `lattice-algorithms-and-cryptography.md` (Euclidean lattices, Gram-Schmidt, LLL $2^{(n-1)/2}$ basis reduction, Babai's Nearest Plane, Regev LWE)<br>4. `tropical-geometry-and-min-plus-algebra.md` (Min-plus semiring, Karp's minimum mean cycle, Newton polytopes, Allamigeon et al. tropical simplex counterexamples)<br>5. `differential-privacy-and-continual-observation.md` (Laplace/Gaussian mechanisms, Advanced Composition, Binary Tree Continual Observation $O(\log^{1.5} T)$, Fingerprinting lower bounds)<br>6. `distribution-free-uncertainty-and-conformal-prediction.md` (Exchangeability, Split Conformal, CQR, Barber et al. conditional coverage impossibility)<br>7. `stochastic-control-and-restless-bandits.md` (MDPs, Gittins & Whittle indices, Papadimitriou-Tsitsiklis PSPACE-hardness)<br>8. `inverse-reinforcement-learning-and-maxent.md` (MaxEnt IRL, Soft Bellman equations, DAG flow networks)<br>9. `computational-topology-and-persistent-homology.md` (Simplicial complexes, boundary matrices, Vietoris-Rips persistence, Bottleneck stability, Hodge Laplacians) |

---

### Stage 04: Research Frontier and PhD Preparation (`04-research-frontier/`)

Investigates the active theoretical computer science frontier up to **November 3, 2026**, strictly grounded in verified STOC, FOCS, SODA, ICALP, ITCS, COLT, and journal publications.

| Subdirectory | Contents & Scope |
| :--- | :--- |
| **`04-research-frontier/research-areas/`** | Deep research maps across 6 active frontier areas:<br>1. `modern-graph-and-flow-algorithms.md` (Chen et al. FOCS 2022 $m^{1+o(1)}$ min-cost flow; Fineman STOC 2024 $\tilde{O}(mn^{8/9})$ negative-weight SSSP; Duan, Mao, Mao, Shu & Yin STOC 2025 $O(m \log^{2/3} n)$ deterministic directed SSSP)<br>2. `space-bounded-computation-and-catalytic-computing.md` (Cook & Mertz STOC 2024 Tree Evaluation in $O(\log n \log \log n)$ space; Ryan Williams STOC 2025 `TIME[t] ⊆ SPACE[√(t log t)]`)<br>3. `high-dimensional-expanders-and-coding-theory.md` (Panteleev-Kalachev & Leverrier-Zémor 2022 cLTCs & good quantum LDPC codes; Dinur et al. STOC 2022/2023 HDX local-to-global expansion)<br>4. `modern-data-structures-and-sorting-optimality.md` (Bender, Farach-Colton, Kuszmaul, Kuszmaul & Liu FOCS 2024 optimal hash tables; Haeupler, Hladík, Rozhoň, Tarjan & Tetěk FOCS 2024 universally optimal Dijkstra)<br>5. `complexity-barriers-and-circuit-lower-bounds.md` (Relativization, Natural Proofs, Algebrization, Williams' algorithmic method for $\text{NEXP} \not\subset \text{ACC}^0$, Meta-complexity MCSP)<br>6. `quantum-algorithms-and-counting-complexity.md` (Quantum walks, QAOA provable bounds & Hastings counterexamples, Yamakawa-Zhandry FOCS 2022, Holographic Matchgates & #P dichotomy) |
| **`04-research-frontier/research-papers/`** | Annotated paper guides and reading notes for landmark classical and contemporary papers (1936–2026), synchronized with [`docs/bibliography.md`](bibliography.md) and [`data/references.json`](../data/references.json). |
| **`04-research-frontier/open-problems/`** | Structured catalogue of genuine open problems, major conjectures ($\text{P vs. NP}$, $\text{VP vs. VNP}$, Unique Games Conjecture, Dynamic Optimality of Splay Trees, Deterministic Polynomial Identity Testing, Matrix Multiplication exponent $\omega=2$, Strongly Polynomial Linear Programming), conditional vs. unconditional lower-bound gaps, and newly emerging 2025–2026 research questions. |
| **`04-research-frontier/phd-pathways/`** | Realistic PhD preparation roadmaps across major specializations (Graph & Continuous Optimization, Complexity & Fine-Grained Theory, Randomized/Streaming/Sublinear Algorithms, Algorithmic Game Theory & Economics, Quantum & Lattice Cryptography). |
