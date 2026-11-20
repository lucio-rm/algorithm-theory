# PhD Preparation Pathways & Specialization Roadmaps (`phd-pathways/README.md`)

**Stage**: `04 — Research Frontier & PhD Preparation`  
**Scope**: Actionable Doctoral Preparation Roadmaps Across 7 Specializations in Theoretical Computer Science  
**Synchronized With**: [`04-research-frontier/research-areas/`](../research-areas/), [`04-research-frontier/research-papers/`](../research-papers/), and [`docs/bibliography.md`](../../docs/bibliography.md)  
**Verification Cutoff Date**: November 3, 2026

---

## 1. Structure of Doctoral Preparation in Theoretical Computer Science

Theoretical Computer Science (TCS) PhD programs demand a transition from passive coursework mastery to active, independent mathematical research. Unlike applied fields where empirical experimentation guides initial inquiry, theoretical research requires constructing rigorous proofs, discovering structural invariants, and navigating formidable complexity barriers.

Every track below is organized into a standardized 6-phase curriculum:
$$\text{Stage 00–01 Prerequisites} \longrightarrow \text{Stage 02–03 Coursework} \longrightarrow \text{Graduate Mathematics} \longrightarrow \text{Foundational Canon} \longrightarrow \text{Frontier Literature} \longrightarrow \text{Starter Problems}$$

```mermaid
flowchart LR
    P["Phase 1:\nStages 00–01\nPrerequisites"] --> C["Phase 2:\nStages 02–03\nGraduate Coursework"]
    C --> M["Phase 3:\nGraduate\nMathematics"]
    M --> F["Phase 4:\nFoundational Canon\n(5 Classic Papers)"]
    F --> R["Phase 5:\nFrontier Papers\n(2021–2026)"]
    R --> S["Phase 6:\nActionable Starter\nResearch Questions"]
```

### 1.1 Core Research Deliverables (Levels 5 & 6)
- **Level 5 Doctoral Assignments**: See [`level-5-doctoral-thesis-assignments.md`](level-5-doctoral-thesis-assignments.md) for **18 comprehensive doctoral thesis assignments** across Tracks 1–7 and Stage 03 Branches following the 15-point specification (`#assignment-1`..`#assignment-18`).
- **Level 6 Frontier Dossiers**: See [`../open-problems/level-6-frontier-dossiers.md`](../open-problems/level-6-frontier-dossiers.md) for **18 exhaustive research dossiers** investigating unresolved scientific questions following the 14-point specification (`#dossier-1`..`#dossier-18`).

| # | Level 5 Doctoral Thesis Assignment (15-Point Specification) | Primary Track / Stage 03 Branch | Paired Level 6 Frontier Research Dossier (14-Point Specification) |
| :-: | :--- | :--- | :--- |
| **01** | [Assignment 1: Input-Sparsity Subspace Embeddings & Randomized Low-Rank Approximation](level-5-doctoral-thesis-assignments.md#assignment-1) | Branch 15 (RandNLA) | [Dossier 1: Deterministic Input-Sparsity Low-Rank Matrix Approximation](../open-problems/level-6-frontier-dossiers.md#dossier-1-deterministic-input-sparsity-low-rank-matrix-approximation) |
| **02** | [Assignment 2: Worst-Case Optimal Joins, AGM Bounds & Hypertree Width](level-5-doctoral-thesis-assignments.md#assignment-2) | Branch 16 (Database Theory) | [Dossier 2: Dynamic Worst-Case Optimal Joins vs. the OMv Conjecture](../open-problems/level-6-frontier-dossiers.md#dossier-2-dynamic-worst-case-optimal-joins-vs-the-omv-conjecture) |
| **03** | [Assignment 3: Asymptotically Optimal Sampling-Based Motion Planning ($\text{RRT}^* / \text{PRM}^* / \text{FMT}^*$)](level-5-doctoral-thesis-assignments.md#assignment-3) | Branch 17 (Algorithmic Robotics) | [Dossier 3: Kinodynamic Canny-Reif Polytope Barrier & Optimal Non-Holonomic Planning](../open-problems/level-6-frontier-dossiers.md#dossier-3-kinodynamic-canny-reif-polytope-barrier-and-optimal-non-holonomic-planning) |
| **04** | [Assignment 4: Run-Length Compressed Pangenome Indexing & Sequence-to-Graph Alignment](level-5-doctoral-thesis-assignments.md#assignment-4) | Branch 18 (Computational Genomics) | [Dossier 4: Subquadratic Exact Edit Distance & Pangenome Alignment vs. SETH](../open-problems/level-6-frontier-dossiers.md#dossier-4-subquadratic-exact-edit-distance-and-pangenome-alignment-vs-seth) |
| **05** | [Assignment 5: Continuous Greedy, Multilinear Extensions & Matroid Contention Resolution](level-5-doctoral-thesis-assignments.md#assignment-5) | Branch 19 (Operations Research) | [Dossier 5: Adaptive Submodular Maximization vs. Value Oracle Barrier](../open-problems/level-6-frontier-dossiers.md#dossier-5-adaptive-submodular-maximization-vs-value-oracle-barrier) |
| **06** | [Assignment 6: $\ell_1$-Interior Point Methods & Dynamic Min-Ratio Cycle Flows](level-5-doctoral-thesis-assignments.md#assignment-6) | Track 1 (Graph & Continuous Algorithms) | [Dossier 6: Strongly Polynomial Linear Programming (Smale's 9th Problem)](../open-problems/level-6-frontier-dossiers.md#dossier-6-strongly-polynomial-linear-programming-smales-9th-problem) |
| **07** | [Assignment 7: Catalytic Tree Evaluation & $\sqrt{t \log t}$-Space Deterministic Time Simulation](level-5-doctoral-thesis-assignments.md#assignment-7) | Track 2 (Space Complexity) | [Dossier 8: Eliminating Catalytic Space ($\text{CL} = \text{L}$) & $\text{CBPL} = \text{CL}$ Extensions](../open-problems/level-6-frontier-dossiers.md#dossier-8-eliminating-catalytic-space-cl--l-and-cbpl--cl-extensions) |
| **08** | [Assignment 8: Fine-Grained SETH/OMv Reductions & Laser-Method Matrix Multiplication Bounds](level-5-doctoral-thesis-assignments.md#assignment-8) | Track 5 (Complexity & Fine-Grained) | [Dossier 7: Matrix Multiplication Exponent $\omega = 2$ & the Laser Method Barrier](../open-problems/level-6-frontier-dossiers.md#dossier-7-matrix-multiplication-exponent-omega--2-and-the-laser-method-barrier) |
| **09** | [Assignment 9: Algebraic Proof Complexity, Sum-Check & Transparent Polynomial IOPs (FRI)](level-5-doctoral-thesis-assignments.md#assignment-9) | Branch 10 (Proof Complexity) & Track 5 | [Dossier 9: Unconditional Super-Polynomial Lower Bounds for Depth-3 Threshold Circuits ($\text{NP} \not\subseteq \text{TC}^0$)](../open-problems/level-6-frontier-dossiers.md#dossier-9-unconditional-super-polynomial-lower-bounds-for-depth-3-threshold-circuits-np-not-subseteq-tc0) |
| **10** | [Assignment 10: Good Quantum LDPC Codes, Left-Right Cayley Complexes & High-Dimensional Expanders](level-5-doctoral-thesis-assignments.md#assignment-10) | Track 3 (HDX & Coding Theory) | [Dossier 10: The Quantum PCP Conjecture & High-Dimensional Coboundary Expansion](../open-problems/level-6-frontier-dossiers.md#dossier-10-the-quantum-pcp-conjecture-and-high-dimensional-coboundary-expansion) |
| **11** | [Assignment 11: Dynamic Optimality of Binary Search Trees & Splay/Greedy Geometry](level-5-doctoral-thesis-assignments.md#assignment-11) | Track 4 (Modern Data Structures) | [Dossier 11: The Dynamic Optimality Conjecture for Binary Search Trees](../open-problems/level-6-frontier-dossiers.md#dossier-11-the-dynamic-optimality-conjecture-for-binary-search-trees) |
| **12** | [Assignment 12: Unique Games Conjecture, High-Dimensional Expanders & Grassmann Expansion](level-5-doctoral-thesis-assignments.md#assignment-12) | Stage 02 (`02-sdp-sos`) & Track 5 | [Dossier 12: Khot's Unique Games Conjecture & Optimal Inapproximability](../open-problems/level-6-frontier-dossiers.md#dossier-12-khot-s-unique-games-conjecture-and-optimal-inapproximability) |
| **13** | [Assignment 13: Polynomial Identity Testing (PIT), Algebraic Derandomization & VP vs VNP](level-5-doctoral-thesis-assignments.md#assignment-13) | Stage 01 (`01-rand`) & Track 5 | [Dossier 13: Deterministic Polynomial Identity Testing & Algebraic Circuit Lower Bounds](../open-problems/level-6-frontier-dossiers.md#dossier-13-deterministic-polynomial-identity-testing-and-algebraic-circuit-lower-bounds) |
| **14** | [Assignment 14: Envy-Free Allocation of Indivisible Goods (EFX) & Participatory Budgeting (MES/EJR)](level-5-doctoral-thesis-assignments.md#assignment-14) | Branch 01 (Economics & Market Design) | [Dossier 14: Existence of EFX Allocations for General Monotone Valuations](../open-problems/level-6-frontier-dossiers.md#dossier-14-existence-of-efx-allocations-for-general-monotone-valuations) |
| **15** | [Assignment 15: Uncertified DAG-BFT Consensus Latency vs Optimal Asynchronous VABA](level-5-doctoral-thesis-assignments.md#assignment-15) | Branch 03 (Distributed Consensus) | [Dossier 15: Asynchronous Byzantine Consensus & DAG-BFT Latency Barriers](../open-problems/level-6-frontier-dossiers.md#dossier-15-asynchronous-byzantine-consensus-and-dag-bft-latency-barriers) |
| **16** | [Assignment 16: Propositional Proof Complexity, Bounded-Depth Frege & Algebraic IPS Lower Bounds](level-5-doctoral-thesis-assignments.md#assignment-16) | Branch 10 (Proof Complexity) & Track 5 | [Dossier 16: Super-Polynomial Lower Bounds for $\text{AC}^0[p]$-Frege & $\text{TC}^0$-Frege](../open-problems/level-6-frontier-dossiers.md#dossier-16-super-polynomial-lower-bounds-for-ac0-p-frege-and-tc0-frege) |
| **17** | [Assignment 17: Overlap Gap Property (OGP) & Low-Degree Polynomial Barriers in Random Optimization](level-5-doctoral-thesis-assignments.md#assignment-17) | Branch 11 (Statistical Physics) | [Dossier 17: The Statistical-to-Computational Gap & Overlap Gap Property Universality](../open-problems/level-6-frontier-dossiers.md#dossier-17-the-statistical-to-computational-gap-and-overlap-gap-property-universality) |
| **18** | [Assignment 18: Equality Saturation (E-Graphs), Treewidth-Parameterized Extraction & Polyhedral Farkas Scheduling](level-5-doctoral-thesis-assignments.md#assignment-18) | Branch 20 (`03-compilers`) & Applied Frontiers | [Dossier 18: Parameterized Complexity of Optimal E-Graph Extraction & Non-Affine Polyhedral Compilation](../open-problems/level-6-frontier-dossiers.md#dossier-18-parameterized-complexity-of-optimal-e-graph-extraction-and-non-affine-polyhedral-compilation) |

---

## Track 1: Modern Graph & Continuous Algorithms
**Focus**: Almost-linear flows, dynamic graph algorithms, spectral sparsification, interior point methods, and shortest paths.

### 1. Prerequisites (Stages 00–01)
- [`00.1 Discrete Mathematics`](../../00-prerequisites/mathematical-foundations/): Graph theory (trees, cuts, Eulerian/Hamiltonian graphs, planar graphs).
- [`01.02 Graph Algorithms`](../../00-prerequisites/graph-foundations/): Dijkstra, Bellman-Ford, Floyd-Warshall, Johnson's reweighting.
- [`01.05 Linear Programming`](../../01-core-tda/linear-programming/): LP duality, complementary slackness, simplex tableau.
- [`01.06 Network Flows`](../../01-core-tda/network-flows/): Ford-Fulkerson, Edmonds-Karp, Dinic's blocking flows, push-relabel.
- [`01.09 Randomized Algorithms`](../../01-core-tda/randomized-algorithms/): Karger's min-cut, Chernoff bounds, martingales.

### 2. Graduate Coursework (Stages 02–03)
- [`02.05 Dynamic & Nearly-Linear Flows`](../../02-advanced-tda/dynamic-and-nearly-linear-flows/): Electrical flows, $\ell_1$-IPMs, dynamic trees.
- [`02.08 Streaming & Linear Sketches`](../../02-advanced-tda/streaming-algorithms-and-linear-sketches/): Count-min sketch, graph sketching.
- [`03.04 Spectral Graph Theory`](../../03-beyond-tda/other-fields/spectral-graph-theory-and-geometric-layouts.md): Graph Laplacians, Cheeger's inequality, spectral clustering.
- [`03.05 Online Convex Optimization`](../../03-beyond-tda/other-fields/online-convex-optimization-and-mirror-descent.md): Mirror descent, regret bounds, Frank-Wolfe.

### 3. Required Graduate Mathematics
- **Matrix Analysis & Spectral Theory**: Rayleigh quotients, Courant-Fischer theorem, matrix concentration inequalities (Tropp).
- **Convex Analysis & Interior Point Methods**: Self-concordant barriers, Dikin ellipsoids, Newton steps, Fenchel duality.
- **Metric Geometry & Embeddings**: Bourgain's embedding theorem, low-stretch spanning trees, Bartal-Fakcharoenphol-Rao-Talwar (FRT) trees.

### 4. Foundational Canon (5 Classic Papers)
1. **Ford & Fulkerson (1956)**: *Maximal Flow Through a Network* (Max-flow min-cut theorem).
2. **Karger (2000 / STOC 1996)**: *Minimum Cuts in Near-Linear Time* (Randomized skeleton sparsification).
3. **Spielman & Teng (STOC 2004 / 2014)**: *Nearly-Linear Time Algorithms for Graph Laplacians* (SDD solvers).
4. **Christiano, Kelner, Madry, Spielman & Teng (STOC 2011)**: *Electrical Flows, Laplacian Systems, and Faster Approximations to Maximum Flow*.
5. **Madry (FOCS 2013 / 2016)**: *Navigating Central Paths with Augmented Electrical Flows: $m^{4/3+o(1)}$ Max Flow*.

### 5. Frontier Literature (2021–2026)
1. **Chen, Kyng, Liu, Peng, Probst Gutenberg & Sachdeva (FOCS 2022 / J. ACM 2025)**: *Maximum Flow and Minimum-Cost Flow in Almost-Linear Time* ($m^{1+o(1)}$).
2. **Haeupler, Jiang & Saranurak (STOC 2026)**: *Deterministic Negative-Weight Shortest Paths in Nearly Linear Time via Path Covers* ($\tilde{O}(m)\log(nW)$).
3. **Abboud, Kyng, Li, Panigrahi, Probst Gutenberg, Saranurak, Yuan & Yuan (FOCS 2025)**: *Deterministic Almost-Linear-Time Gomory-Hu Trees* ($m^{1+o(1)}$ all-pairs min-cut).
4. **Duan, Mao, Mao, Shu & Yin (STOC 2025 Best Paper)**: *Breaking Dijkstra's Sorting Barrier: Directed SSSP in $O(m \log^{2/3} n)$ Deterministic Time*.
5. **Fineman (STOC 2024 Best Paper)** & **Huang, Jin & Quanrud (SODA 2025)**: *Negative Real-Weight SSSP in $\tilde{O}(mn^{8/9})$ and $\tilde{O}(mn^{4/5})$ Time*.
6. **Li, Li, Rao & Zhang (STOC 2026)**: *Shortcutting for Negative-Weight Shortest Path* ($\tilde{O}(n^{2.5})$ time).
7. **Holm, Nadara, Rotenberg & Sokołowski (STOC 2025)**: *Fully Dynamic Biconnectivity in $\tilde{O}(\log^2 n)$ Amortized Time*.
8. **Vladu (STOC 2025)**: *Breaking the Barrier of Self-Concordant Barriers: Faster Interior Point Methods for M-Matrices* ($\tilde{O}(n^{1/3})$ iterations).

### 6. Actionable Starter Research Questions
- *Question 1.1 [Resolved & Frontier Extension]*: Question 1.1 regarding derandomizing negative SSSP was affirmatively resolved for integer weights by Haeupler, Jiang, and Saranurak (STOC 2026) using *path covers*. **Open Frontier**: Can directed path covers be constructed in purely deterministic near-linear time for *real* edge weights, bypassing the bit-length logarithmic dependence $\log(nW)$?
- *Question 1.2*: Can the proper hop distance framework of Huang, Jin, and Quanrud ($\tilde{O}(mn^{4/5})$) be combined with directed expander shortcuts to achieve $\tilde{O}(m \sqrt{n})$ or near-linear time for general real weights?
- *Question 1.3*: Can the $\tilde{O}(n^{1/3})$ iteration complexity of adaptive-step IPMs (Vladu STOC 2025) be generalized beyond M-matrices to general linear programs and semidefinite programming?
- *Question 1.4*: Can deterministic dynamic biconnectivity be improved from $\tilde{O}(\log^2 n)$ to worst-case $O(\log n)$ update time?


---

## Track 2: Space-Bounded Computation, Catalytic Space & Derandomization
**Focus**: Logarithmic space complexity, catalytic computation, branching programs, and deterministic space-time simulations.

### 1. Prerequisites (Stages 00–01)
- [`00.1 Discrete Mathematics`](../../00-prerequisites/mathematical-foundations/): Finite automata, regular expressions, Turing machines.
- [`01.07 Reductions & Complexity`](../../01-core-tda/reductions-and-complexity/): Time and space complexity classes ($\text{L}, \text{NL}, \text{P}, \text{PSPACE}$), Savitch's Theorem, Immerman-Szelepcsényi Theorem ($\text{NL} = \text{coNL}$).
- [`01.09 Randomized Algorithms`](../../01-core-tda/randomized-algorithms/): Random walks on undirected graphs, universal traversal sequences.

### 2. Graduate Coursework (Stages 02–03)
- [`02.09 Fine-Grained Complexity`](../../02-advanced-tda/fine-grained-complexity/): Time-space trade-offs, pebbling games.
- [`03.14 Computability Theory and Mathematical Logic`](../../03-beyond-tda/branches/14-computability-theory-and-mathematical-logic/): Oracle separations, relativization.
- [`03.04 Spectral Graph Theory`](../../03-beyond-tda/other-fields/spectral-graph-theory-and-geometric-layouts.md): Expander graphs, zig-zag product, spectral gap.

### 3. Required Graduate Mathematics
- **Algebraic Field Theory**: Arithmetic over finite fields $\mathbb{F}_q$, low-degree polynomials, Schwartz-Zippel lemma.
- **Combinatorial Graph Theory**: DAG pebbling numbers, graph separators (Lipton-Tarjan planar separator theorem).
- **Pseudorandomness**: Pseudorandom generators (PRGs) for space-bounded computation (Nisan's PRG), pairwise and $k$-wise independence.

### 4. Foundational Canon (5 Classic Papers)
1. **Savitch (1970)**: *Relationships Between Nondeterministic and Deterministic Tape Complexities* ($\text{NSPACE}[s] \subseteq \text{DSPACE}[s^2]$).
2. **Hopcroft, Paul & Valiant (1977)**: *On Time Versus Space* ($\text{TIME}[t] \subseteq \text{SPACE}[O(t / \log t)]$).
3. **Nisan (1992)**: *Pseudorandom Generators for Space-Bounded Computation* ($O(\log^2 n)$ space PRG).
4. **Reingold (2008 / STOC 2005)**: *Undirected Connectivity in Log-Space* ($\text{SL} = \text{L}$).
5. **Buhrman, Cleve, Koucký, Loff & Speelman (STOC 2014)**: *Catalytic Computing* ($\text{TC}^1 \subseteq \text{CLOGSPACE}$).

### 5. Frontier Literature (2021–2026)
1. **Cook & Mertz (STOC 2024 / SICOMP 2024)**: *Tree Evaluation is in Space $O(\log n \cdot \log \log n)$*.
2. **Ryan Williams (STOC 2025 Best Paper)**: *Simulating Time with Square-Root Space* ($\text{TIME}[t] \subseteq \text{SPACE}[O(\sqrt{t \log t})]$).
3. **Cook, Li, Mertz & Pyne (STOC 2025)**: *The Structure of Catalytic Space: Capturing Randomness and Time via Compression* ($\text{CBPL} = \text{CL}$ and $\text{CL} \cap \text{P} = \text{CPL}$).
4. **Hoza & Zuckerman (FOCS 2021 / J. ACM 2023)**: *Hitting Sets for Read-Once Branching Programs and Pseudorandomness for Small Space*.
5. **Garg, Pyne & Vadhan (STOC 2024)**: *Derandomizing Space-Bounded Computation via PRGs with Near-Optimal Seed Length*.

### 6. Actionable Starter Research Questions
- *Question 2.1*: Can Ryan Williams' $\text{TIME}[t] \subseteq \text{SPACE}[O(\sqrt{t \log t})]$ simulation be sharpened to $o(\sqrt{t})$ space, or does the pebbling game on computation DAGs establish an unconditional $\Omega(\sqrt{t})$ barrier?
- *Question 2.2*: Can Cook et al.'s compress-or-compute framework be extended to show $\text{CNL} = \text{CL}$ (catalytic nondeterministic logspace equals deterministic catalytic logspace)?
- *Question 2.3*: Can the space complexity of the Tree Evaluation Problem be brought down from $O(\log n \cdot \log \log n)$ to pure logarithmic space $O(\log n)$, thereby separating $\text{L}$ from $\text{NC}^1$ under the KRW conjecture?

---

## Track 3: High-Dimensional Expanders, Coding Theory & Information Theory
**Focus**: Quantum LDPC codes, locally testable codes (LTCs), simplicial complexes, Ramanujan complexes, and matroid expansion.

### 1. Prerequisites (Stages 00–01)
- [`00.1 Discrete Mathematics`](../../00-prerequisites/mathematical-foundations/): Linear algebra over $\mathbb{F}_2$, group theory, Cayley graphs.
- [`01.07 Reductions & Complexity`](../../01-core-tda/reductions-and-complexity/): Error-correcting codes, Hamming distance, Shannon capacity.
- [`01.09 Randomized Algorithms`](../../01-core-tda/randomized-algorithms/): Expander graphs, random walks, Kazhdan's property (T).

### 2. Graduate Coursework (Stages 02–03)
- [`02.01 Matroids & Greedy Invariants`](../../02-advanced-tda/matroid-and-submodular-optimization/): Matroid bases, independent sets, rank functions.
- [`03.08 Information Theory and Coding`](../../03-beyond-tda/branches/08-information-theory-and-coding/): Entropy, mutual information, channel capacity, LDPC codes.
- [`03.04 Spectral Graph Theory`](../../03-beyond-tda/other-fields/spectral-graph-theory-and-geometric-layouts.md): Expander mixing lemma, Cheeger bounds, Alon-Boppana bound.
- [`03.07 Quantum Computation`](../../04-research-frontier/research-areas/quantum-algorithms-and-counting-complexity.md): Qubits, stabilizer formalism, CSS quantum codes.

### 3. Required Graduate Mathematics
- **Algebraic Topology & Homology**: Simplicial complexes, chain complexes, boundary operators $\partial_k$, coboundary expansion, cosystolic expansion.
- **Representation Theory & Group Cohomology**: Hecke algebras, Bruhat-Tits buildings, Ramanujan complexes (Lubotzky-Samuels-Vishne).
- **High-Dimensional Probability & Polynomials**: Completely log-concave polynomials, Lorentzian polynomials (Brändén-Huh).

### 4. Foundational Canon (5 Classic Papers)
1. **Shannon (1948)**: *A Mathematical Theory of Communication*.
2. **Sipser & Spielman (1996)**: *Expander Codes* (Linear-time decodable LDPC codes).
3. **Calderbank & Shor (1996) / Steane (1996)**: *Good Quantum Error-Correcting Codes Exist* (CSS Codes).
4. **Lubotzky, Samuels & Vishne (2005)**: *Ramanujan Complexes* (Explicit high-dimensional expanders).
5. **Dinur (J. ACM 2007)**: *The PCP Theorem by Gap Amplification*.

### 5. Frontier Literature (2021–2026)
1. **Panteleev & Kalachev (STOC 2022 / IEEE TIT 2022)**: *Asymptotically Good Quantum LDPC Codes*.
2. **Dinur, Evra, Livne, Lubotzky & Mozes (STOC 2022)**: *Locally Testable Codes with Constant Rate, Distance, and Locality*.
3. **Hirahara & Ohsaka (STOC 2024)**: *Probabilistically Checkable Reconfiguration Proofs and Inapproximability of Reconfiguration Problems* (Resolving the Reconfiguration Inapproximability Hypothesis RIH).
4. **Golowich & Guruswami (STOC 2025)**: *Asymptotically Good Quantum Codes with Transversal Non-Clifford Gates* (Transversal CCZ gates on good quantum LDPC codes).
5. **Dinur, Harsha, Kaufman, Navon & Ta-Shma (STOC 2023)**: *High-Dimensional Expanders from Fiber Products and Explicit Coboundary Expansion*.

### 6. Actionable Starter Research Questions
- *Question 3.1*: Can asymptotically good quantum LDPC codes with transversal CCZ gates (Golowich & Guruswami 2025) be efficiently decoded in parallel linear time $O(n)$ under adversarial Pauli noise?
- *Question 3.2*: Can the PCRP theorem of Hirahara & Ohsaka be scaled to deterministic verifiers without blowing up proof length, yielding combinatorial derandomizations of PSPACE reconfiguration?
- *Question 3.3*: Can the 2-to-2 Games half-completeness theorem be boosted to full Unique Games $(1-\varepsilon, \delta)$ hardness using higher-dimensional coboundary expansion on Grassmannian complexes?

---

## Track 4: Modern Data Structures, Online Optimization & Amortization
**Focus**: Universal optimality, splay trees and dynamic optimality, open-addressing hash tables, and learning-augmented data structures.

### 1. Prerequisites (Stages 00–01)
- [`00.1 Discrete Mathematics`](../../00-prerequisites/mathematical-foundations/): Amortized analysis (aggregate, accounting, potential methods).
- [`00.2 Fundamental Data Structures`](../../00-prerequisites/data-structures/): Heaps, AVL trees, Red-Black trees, hash tables (chaining, linear probing).
- [`01.02 Graph Algorithms`](../../00-prerequisites/graph-foundations/): Priority queue usage in Dijkstra and Prim.
- [`01.04 Dynamic Programming`](../../01-core-tda/dynamic-programming/): Memoization, state transitions.

### 2. Graduate Coursework (Stages 02–03)
- [`02.06 Online & Learning-Augmented Algorithms`](../../02-advanced-tda/online-and-learning-augmented-algorithms/): Competitive analysis, paging, ski rental, ML predictions.
- [`02.09 Fine-Grained Complexity`](../../02-advanced-tda/fine-grained-complexity/): Cell-probe lower bounds (Pătrașcu-Thorup).
- [`03.05 Online Convex Optimization`](../../03-beyond-tda/other-fields/online-convex-optimization-and-mirror-descent.md): Multiplicative weights update, follow-the-regularized-leader.

### 3. Required Graduate Mathematics
- **Information Theory & Communication Complexity**: Yao's Minimax Principle, cell-probe model, asymmetric communication complexity.
- **High-Dimensional Probability**: Concentration of measure, Chernoff bounds with $k$-wise independent random variables, martingale stopping times.

### 4. Foundational Canon (5 Classic Papers)
1. **Yao (1985)**: *Uniform Hashing Is Optimal* (Probing lower bounds).
2. **Sleator & Tarjan (J. ACM 1985)**: *Self-Adjusting Binary Search Trees* (Splay trees & Dynamic Optimality Conjecture).
3. **Fredman & Tarjan (J. ACM 1987)**: *Fibonacci Heaps and Their Uses in Improved Network Optimization Algorithms*.
4. **Demaine, Harmon, Iacono & Pătrașcu (FOCS 2004)**: *Dynamic Optimality—Almost* (Tango trees & Wilber bounds).
5. **Pătrașcu & Thorup (STOC 2006 / 2010)**: *Randomization Does Not Help for Searching Predecessors* (Cell-probe lower bounds).

### 5. Frontier Literature (2021–2026)
1. **Farach-Colton, Krapivin & Kuszmaul (FOCS 2024)**: *Optimal Bounds for Open Addressing Without Reordering* (Elastic Hashing).
2. **Haeupler, Hladík, Rozhoň, Tarjan & Tetěk (FOCS 2024)**: *Universally Optimal Shortest Paths and Dijkstra's Algorithm*.
3. **Van der Hoog, Rotenberg & Rutschmann (2025)**: *Simpler Universally Optimal Dijkstra via Timestamp Heaps*.
4. **Bender, Farach-Colton, Kuszmaul & Kuszmaul (STOC 2022)**: *Online Paging with Machine Learning Advice: Beyond the Worst Case*.
5. **Dütting, Kesselheim, Lucier, Reiffenhäuser & Singla (FOCS 2024)**: *Online Combinatorial Allocations and Auctions with Few Samples*.

### 6. Actionable Starter Research Questions
- *Question 4.1*: Can Elastic Hashing be made deterministic using explicit expander-based permutation generators while preserving $O(1)$ expected lookup and $O(\log \delta^{-1})$ worst-case insertion?
- *Question 4.2*: Can universal optimality be proven for dynamic tree maintenance and dynamic minimum spanning trees?
- *Question 4.3*: Does there exist a learning-augmented binary search tree matching Wilber's First Lower Bound while providing certified robustness against adversarial corruption?

---

## Track 5: Complexity Barriers, Circuit Lower Bounds & Meta-Complexity
**Focus**: Structural complexity, Natural Proofs barrier, algebrization, Ryan Williams' algorithmic method, and Minimum Circuit Size Problem (MCSP).

### 1. Prerequisites (Stages 00–01)
- [`00.1 Discrete Mathematics`](../../00-prerequisites/mathematical-foundations/): Diagonalization, boolean logic, propositional calculus.
- [`01.07 Reductions & Complexity`](../../01-core-tda/reductions-and-complexity/): Cook-Levin theorem, Karp reductions, polynomial hierarchy ($\text{PH}$), non-uniform circuits ($\text{P/poly}$).
- [`01.09 Randomized Algorithms`](../../01-core-tda/randomized-algorithms/): BPP, RP, derandomization basics.

### 2. Graduate Coursework (Stages 02–03)
- [`02.09 Fine-Grained Complexity`](../../02-advanced-tda/fine-grained-complexity/): ETH, SETH, 3SUM hypothesis, APSP conjecture.
- [`03.14 Computability Theory and Mathematical Logic`](../../03-beyond-tda/branches/14-computability-theory-and-mathematical-logic/): Oracle relativization, arithmetization ($\text{IP} = \text{PSPACE}$).
- [`04.5 Complexity Barriers`](../research-areas/complexity-barriers-and-circuit-lower-bounds.md): Natural proofs, algebrization, meta-complexity.

### 3. Required Graduate Mathematics
- **Boolean Analysis**: Fourier analysis on the boolean hypercube $\{-1, 1\}^n$, hypercontractivity (Bonami-Beckner), noise sensitivity.
- **Algebraic Complexity**: Polynomial degree, partial derivatives matrix (Nisan-Wigderson), algebraic branching programs.

### 4. Foundational Canon (5 Classic Papers)
1. **Baker, Gill & Solovay (1975)**: *Relativizations of the P =? NP Question*.
2. **Razborov & Rudich (JCSS 1997 / STOC 1994)**: *Natural Proofs*.
3. **Aaronson & Wigderson (ACM TOCT 2009)**: *Algebrization: A New Barrier in Complexity Theory*.
4. **Williams (J. ACM 2014 / STOC 2011)**: *Non-Uniform ACC Circuit Lower Bounds via Algorithmic Methods* ($\text{NEXP} \not\subset \text{ACC}^0$).
5. **Kabanets & Impagliazzo (STOC 2004)**: *Derandomizing Polynomial Identity Testing Means Proving Circuit Lower Bounds*.

### 5. Frontier Literature (2021–2026)
1. **Chen, Tal & Wang (STOC 2026 / ECCC TR26-039)**: *Super-quadratic Lower Bounds for Depth-2 Linear Threshold Circuits* ($n^{2.5-\varepsilon}$ lower bound for $\text{E}^{\text{NP}}$ against $\text{THR} \circ \text{THR}$).
2. **Fischer, Jin & Xu (SODA 2025)**: *New Applications of 3SUM-Counting in Fine-Grained Complexity and Pattern Matching* (Deterministic equivalence of #3SUM and 3SUM).
3. **Ryan Williams (STOC 2024)**: *Self-Improvement for Circuit-Analysis Problems*.
4. **Hirahara & Ilango (FOCS 2025)**: *NP-hardness of the Minimum Circuit Size Problem from Well-Studied Assumptions*.
5. **Chen, Hirahara, Oliveira, Pich, Rajgopal & Santhanam (FOCS 2022)**: *Hardness Magnification and the Frontiers of Circuit Lower Bounds*.

### 6. Actionable Starter Research Questions
- *Question 5.1*: Can the $n^{2.5-\varepsilon}$ lower bound for $\text{THR} \circ \text{THR}$ circuits in $\text{E}^{\text{NP}}$ (Chen, Tal & Wang 2026) be pushed to $\Omega(n^3)$ or super-polynomial bounds, or does a structural barrier emerge at cubic size?
- *Question 5.2*: Can faster satisfiability algorithms ($2^{n - n^\delta}$) be designed for depth-3 threshold circuits ($\text{THR} \circ \text{THR} \circ \text{THR}$), yielding unconditional lower bounds against $\text{TC}^0$?
- *Question 5.3*: Does the deterministic fine-grained equivalence between 3SUM and #3SUM (Fischer et al. 2025) generalize to $k$-SUM and $k$-OV for all $k \ge 4$?

---

## Track 6: Quantum Algorithms, Quantum Information & Counting Complexity
**Focus**: Quantum query complexity, QAOA limitations, Hamiltonian simulation, holographic matchgates, and #P dichotomies.

### 1. Prerequisites (Stages 00–01)
- [`00.1 Discrete Mathematics`](../../00-prerequisites/mathematical-foundations/): Complex numbers, unitary matrices, tensor products, eigenvalues.
- [`01.04 Dynamic Programming`](../../01-core-tda/dynamic-programming/): Counting states, recurrence relations.
- [`01.07 Reductions & Complexity`](../../01-core-tda/reductions-and-complexity/): Class BQP, class #P, polynomial hierarchy.

### 2. Graduate Coursework (Stages 02–03)
- [`03.06 Lattices & Post-Quantum Cryptography`](../../03-beyond-tda/other-fields/lattice-algorithms-and-cryptography.md): LWE, Shor's factoring, CVP.
- [`03.07 Quantum Computation & Counting`](../../04-research-frontier/research-areas/quantum-algorithms-and-counting-complexity.md): Quantum walks, Grover search, holographic algorithms.

### 3. Required Graduate Mathematics
- **Quantum Information Theory**: Density matrices, quantum channels, trace distance, Von Neumann entropy, completely positive maps.
- **Algebraic Combinatorics & Pfaffians**: Grassmann numbers, exterior algebra, Kasteleyn orientations, matchgates.

### 4. Foundational Canon (5 Classic Papers)
1. **Shor (1994 / 1997)**: *Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer*.
2. **Grover (1996)**: *A Fast Quantum Mechanical Algorithm for Database Search*.
3. **Valiant (SIAM J. Comput. 2008 / FOCS 2004)**: *Holographic Algorithms*.
4. **Farhi, Goldstone & Gutmann (2014)**: *A Quantum Approximate Optimization Algorithm (QAOA)*.
5. **Aharonov, Jones & Landau (STOC 2006 / 2009)**: *A Polynomial Quantum Algorithm for Approximating the Jones Polynomial*.

### 5. Frontier Literature (2021–2026)
1. **Low & Su (FOCS 2024 / SICOMP 2026)**: *Quantum Eigenvalue Processing* (QEVT and QEVE for non-normal operators via Faber polynomials).
2. **Montanaro & Shao (STOC 2024)**: *Quantum and Classical Query Complexities of Functions of Matrices*.
3. **Low & Su (2024)**: *Quantum Linear System Algorithm with Optimal Queries to Initial State Preparation* ($\Theta(1/\sqrt{p})$ query optimality).
4. **Golowich & Guruswami (STOC 2025)**: *Asymptotically Good Quantum Codes with Transversal Non-Clifford Gates*.
5. **Yamakawa & Zhandry (FOCS 2022 / SICOMP 2024)**: *Verifiable Quantum Advantage Without Structure*.

### 6. Actionable Starter Research Questions
- *Question 6.1*: Can Quantum Eigenvalue Transformation (QEVT) be generalized to solve non-linear and non-normal matrix differential equations with unbounded pseudospectra?
- *Question 6.2*: Can transversal CCZ gates on good quantum LDPC codes enable fault-tolerant quantum phase estimation with constant asymptotic spacetime overhead?
- *Question 6.3*: What is the exact quantum query complexity of testing matrix positive semidefiniteness in the block-encoding model?

---

## Track 7: Evolutionary & Metaheuristic Algorithmics
**Focus**: Rigorous runtime analysis of randomized search heuristics, drift theorems, black-box query complexity, self-adjusting parameter control, and population genetics dynamics.

### 1. Prerequisites (Stages 00–01)
- [`00.1 Discrete Mathematics`](../../00-prerequisites/mathematical-foundations/): Markov chains, ergodicity, transition matrices, coupon collector bounds.
- [`01.08 Approximation Algorithms`](../../01-core-tda/approximation-algorithms/): Combinatorial optimization, PTAS, local search heuristics.
- [`01.09 Randomized Algorithms`](../../01-core-tda/randomized-algorithms/): Chernoff bounds, martingales, Wald's identity, conditional expectations.

### 2. Graduate Coursework (Stages 02–03)
- [`03.12 Evolutionary and Nature-Inspired Search`](../../03-beyond-tda/branches/12-evolutionary-and-nature-inspired-search/): Genetic algorithms, Differential Evolution, CMA-ES, Simulated Annealing, Ant Colony Optimization.
- [`03.02 Algorithmic Game Theory`](../../03-beyond-tda/branches/02-algorithmic-game-theory/): No-regret learning, multi-agent dynamics.
- [`04.01 Evolutionary & Metaheuristic Complexity`](../research-areas/evolutionary-and-metaheuristic-complexity.md): Additive/multiplicative drift, black-box complexity.

### 3. Required Graduate Mathematics
- **Stochastic Processes & Martingales**: Stopping times, Doob's optional stopping theorem, Azuma-Hoeffding inequality.
- **Drift Analysis Frameworks**: Additive drift (He & Yao), multiplicative drift (Doerr, Johannsen & Winzen), variable drift (Johannsen).
- **Convex Analysis & Geometry**: Coordinate-free covariance updates, natural gradients on Riemannian manifolds (Information-Geometric Optimization).

### 4. Foundational Canon (5 Classic Papers)
1. **Holland (1975)**: *Adaptation in Natural and Artificial Systems* (Formalization of Schema Theorem and genetic search).
2. **Hajek (1988)**: *Cooling Schedules for Optimal Annealing* (Logarithmic cooling condition $T_k \ge \frac{d^*}{\ln(k+1)}$ for asymptotic global convergence).
3. **Hansen & Ostermeier (2001)**: *Completely Derandomized Self-Adaptation in Evolution Strategies* (CMA-ES formulation).
4. **He & Yao (2001 / IEEE TEVC)**: *Drift Analysis and Average Time of Evolutionary Algorithms*.
5. **Droste, Jansen & Wegener (2002 / Theoretical Computer Science)**: *On the Analysis of the (1+1) Evolutionary Algorithm* (Rigorous runtime bounds on OneMax, LeadingOnes).

### 5. Frontier Literature (2021–2026)
1. **Doerr & Neumann (2020 / Springer)**: *Theory of Evolutionary Computation: Recent Advances in Search Heuristics*.
2. **Lengler & Riedi (FOCS 2021)**: *Runtime Analysis of Evolutionary Multi-Objective Optimization on Monotone Objectives*.
3. **Antipov, Buzdalov & Doerr (Algorithmica 2022)**: *Fast Genetic Algorithms: Heavy-Tailed Mutation Overcomes Combinatorial Valleys*.
4. **Lissovoi, Oliveto & Warwicker (Artificial Intelligence 2023)**: *Simple Hyper-Heuristics Control Exploration and Exploitation Online*.
5. **Doerr & Zheng (GECCO 2024 / TCS 2025)**: *Tight Bounds for Parallel Black-Box Optimization via Unbiased Variation Operators*.

### 6. Actionable Starter Research Questions
- *Question 7.1*: Can multiplicative drift theorems be extended to non-separable pseudo-Boolean functions where the distance to the optimum cannot be monotonically mapped to Hamming weight?
- *Question 7.2*: What is the exact unconditional black-box query complexity of the $(1+\lambda)$ EA on the $Jump_k$ benchmark under power-law heavy-tailed mutation rates $\beta \in (1, 3)$?
- *Question 7.3*: Can CMA-ES convergence rates on ill-conditioned convex quadratics be proven unconditionally without assuming infinite population size or isotropic noise?

---

## 7. Guide to Peer-Reviewed Theoretical Computer Science Venues

Unlike other scientific fields that prioritize journals, **Theoretical Computer Science is a conference-driven discipline**: the most prestigious breakthroughs appear in archival conference proceedings with competitive double-blind peer review.

### 7.1 Tier-1 Flagship Venues

| Venue | Full Title | Sponsoring Body | Scope & Profile | Typical Notification Cycle |
| :--- | :--- | :--- | :--- | :--- |
| **STOC** | Annual ACM Symposium on Theory of Computing | ACM SIGACT | Premier broad-spectrum TCS venue; accepts breakthroughs across all algorithms, complexity, and foundations. | Submission: Nov / Decision: Feb / Event: June |
| **FOCS** | Annual IEEE Symposium on Foundations of Computer Science | IEEE TCMF | Premier broad-spectrum TCS venue; alternating with STOC as the flagship annual milestone. | Submission: April / Decision: July / Event: October |
| **SODA** | ACM-SIAM Symposium on Discrete Algorithms | ACM / SIAM | Premier conference dedicated specifically to discrete algorithms and data structures. | Submission: July / Decision: Oct / Event: January |
| **ICALP** | International Colloquium on Automata, Languages, and Programming | EATCS | Flagship European conference; Track A (Algorithms, Complexity, Games) is equivalent to Tier-1. | Submission: Feb / Decision: April / Event: July |
| **ITCS** | Innovations in Theoretical Computer Science | ACM SIGACT | Conceptual, non-traditional, and forward-looking theoretical frameworks. | Submission: Sept / Decision: Nov / Event: January |
| **CCC** | Computational Complexity Conference | Computational Complexity Foundation | Focused exclusively on computational complexity theory, circuit lower bounds, and derandomization. | Submission: Feb / Decision: April / Event: July |
| **COLT** | Conference on Learning Theory | Association for Computational Learning | Premier conference for theoretical machine learning, statistical learning, and bandit algorithms. | Submission: Feb / Decision: April / Event: June |
| **QIP** | Conference on Quantum Information Processing | International Steering Committee | Premier annual milestone for quantum algorithms, quantum complexity, and quantum information. | Submission: Sept / Decision: Dec / Event: February |
| **EC** | ACM Conference on Economics and Computation | ACM SIGecom | Flagship venue for algorithmic game theory, mechanism design, and social choice. | Submission: Feb / Decision: April / Event: July |

### 7.2 Premier Archival Journals
While conference proceedings establish priority, extended versions with complete proofs are traditionally published in top journals:
- **Journal of the ACM (J. ACM)**: Covers landmark results of exceptional significance across all computing.
- **SIAM Journal on Computing (SICOMP)**: The premier archival journal for theoretical computer science.
- **Combinatorica**: Premier journal for combinatorics, discrete mathematics, and randomized algorithms.
- **Theory of Computing (ToC)**: Premier open-access, peer-reviewed journal for TCS.
- **IEEE Transactions on Information Theory (IEEE TIT)**: Premier archival journal for coding theory and information theory.

---

## 8. Five-Year Doctoral Milestone Architecture

```mermaid
flowchart TD
    Y1["Year 1: Breadth, Graduate Math, and Tool Acquisition\n• Master Stages 00–03 completely\n• Take Measure Theory, Modern Algebra, Spectral Graph Theory\n• Reconstruct 8 flagship proofs in paper-reading-notes.md"]
    Y2["Year 2: Depth, Advisor Alignment, and First Paper\n• Select 1 of 7 tracks\n• Deep dive into 15 recent arXiv papers\n• Target first SODA/ICALP submission on a starter question"]
    Y3["Year 3: Major Breakthrough Pursuit (STOC/FOCS Focus)\n• Attack an adjacent frontier problem\n• Publish in STOC/FOCS/SODA\n• Present at TCS summer schools"]
    Y4["Year 4: Expanding the Research Program\n• Establish independence: multi-institution collaborations\n• Author 2nd and 3rd major papers\n• Prepare journal versions for SICOMP / J. ACM"]
    Y5["Year 5: Dissertation Synthesis & Placement\n• Write doctoral dissertation\n• Academic job market / Postdoctoral applications\n• Defend thesis"]

    Y1 --> Y2 --> Y3 --> Y4 --> Y5
```
