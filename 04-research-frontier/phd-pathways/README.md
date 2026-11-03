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
1. **Chen, Kyng, Liu, Peng, Probst Gutenberg & Sachdeva (FOCS 2022)**: *Maximum Flow and Minimum-Cost Flow in Almost-Linear Time* ($m^{1+o(1)}$).
2. **Bernstein, Nanongkai & Wulff-Nilsen (FOCS 2022)**: *Negative-Weight Single-Source Shortest Paths in Near-Linear Time*.
3. **Fineman (STOC 2024)**: *Single-Source Shortest Paths with Negative Real Weights in $\tilde{O}(mn^{8/9})$ Time*.
4. **Henzinger, Li, Rao & Wang (SODA 2024)**: *Deterministic Min-Cut in Near-Linear Time*.
5. **Duan, Mao, Mao, Shu & Yin (STOC 2025)**: *Breaking Dijkstra's Sorting Barrier: Directed SSSP in $O(m \log^{2/3} n)$ Deterministic Time*.

### 6. Actionable Starter Research Questions
- *Question 1.1*: Can the randomized low-diameter decomposition in Bernstein et al. (2022) be derandomized to yield a deterministic near-linear time negative SSSP algorithm for integer weights?
- *Question 1.2*: Can Fineman's $\tilde{O}(mn^{8/9})$ algorithm for real-weighted SSSP be accelerated to $\tilde{O}(mn^{3/4})$ by combining multi-level hop reduction with dynamic decremental reachability data structures?
- *Question 1.3*: Can the almost-linear $m^{1+o(1)}$ bound for min-cost flow be improved to pure polylogarithmic overhead $\tilde{O}(m) = O(m \log^k n)$?

---

## Track 2: Space-Bounded Computation, Catalytic Space & Derandomization
**Focus**: Logarithmic space complexity, catalytic computation, branching programs, and deterministic space-time simulations.

### 1. Prerequisites (Stages 00–01)
- [`00.1 Discrete Mathematics`](../../00-prerequisites/mathematical-foundations/): Finite automata, regular expressions, Turing machines.
- [`01.07 Reductions & Complexity`](../../01-core-tda/reductions-and-complexity/): Time and space complexity classes ($\text{L}, \text{NL}, \text{P}, \text{PSPACE}$), Savitch's Theorem, Immerman-Szelepcsényi Theorem ($\text{NL} = \text{coNL}$).
- [`01.09 Randomized Algorithms`](../../01-core-tda/randomized-algorithms/): Random walks on undirected graphs, universal traversal sequences.

### 2. Graduate Coursework (Stages 02–03)
- [`02.09 Fine-Grained Complexity`](../../02-advanced-tda/fine-grained-complexity/): Time-space trade-offs, pebbling games.
- [`03.03 Computability Theory`](../../03-beyond-tda/computability-theory/): Oracle separations, relativization.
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
1. **Cook & Mertz (STOC 2024)**: *Catalytic Logspace and the Tree Evaluation Problem* (Sublinear space TEP).
2. **Ryan Williams (STOC 2025)**: *Deterministic Time Simulation in Square-Root Space* ($\text{TIME}[t] \subseteq \text{SPACE}[O(\sqrt{t \log t})]$).
3. **Hoza & Zuckerman (FOCS 2021 / 2023)**: *Hitting Sets for Read-Once Branching Programs and Pseudorandomness for Small Space*.
4. **Garg, Pyne & Vadhan (STOC 2024)**: *Derandomizing Space-Bounded Computation via PRGs with Near-Optimal Seed Length*.
5. **Mertz (CCC 2023)**: *On the Power of Reversible and Catalytic Register Automata*.

### 6. Actionable Starter Research Questions
- *Question 2.1*: Can Ryan Williams' $\text{TIME}[t] \subseteq \text{SPACE}[O(\sqrt{t \log t})]$ simulation be extended to non-deterministic time ($\text{NTIME}[t]$) using catalytic non-deterministic guess-and-check registers?
- *Question 2.2*: What is the exact catalytic space complexity of Permutation Branching Programs of width $w$? Can they be simulated in clean $O(\log n)$ space with $O(w)$ catalytic registers?
- *Question 2.3*: Can the seed length of Nisan's PRG for read-once branching programs of width $w$ and length $n$ be reduced from $O(\log^2 n)$ to $o(\log^2 n)$ for unrestricted constant-width programs?

---

## Track 3: High-Dimensional Expanders, Coding Theory & Information Theory
**Focus**: Quantum LDPC codes, locally testable codes (LTCs), simplicial complexes, Ramanujan complexes, and matroid expansion.

### 1. Prerequisites (Stages 00–01)
- [`00.1 Discrete Mathematics`](../../00-prerequisites/mathematical-foundations/): Linear algebra over $\mathbb{F}_2$, group theory, Cayley graphs.
- [`01.07 Reductions & Complexity`](../../01-core-tda/reductions-and-complexity/): Error-correcting codes, Hamming distance, Shannon capacity.
- [`01.09 Randomized Algorithms`](../../01-core-tda/randomized-algorithms/): Expander graphs, random walks, Kazhdan's property (T).

### 2. Graduate Coursework (Stages 02–03)
- [`02.01 Matroids & Greedy Invariants`](../../02-advanced-tda/matroid-and-submodular-optimization/): Matroid bases, independent sets, rank functions.
- [`03.02 Information Theory`](../../03-beyond-tda/information-theory/): Entropy, mutual information, channel capacity, LDPC codes.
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
2. **Leverrier & Zémor (FOCS 2022 / IEEE TIT 2023)**: *Efficient Decoding of Good Quantum LDPC Codes*.
3. **Dinur, Evra, Livne, Lubotzky & Mozes (STOC 2022)**: *Locally Testable Codes with Constant Rate, Distance, and Locality*.
4. **Anari, Liu, Oveis Gharan & Vinzant (STOC 2019 / Annals of Math 2021)**: *Log-Concave Polynomials and Matroid Base Counting*.
5. **Dinur, Harsha, Kaufman, Navon & Ta-Shma (STOC 2023)**: *High-Dimensional Expanders from Fiber Products and Explicit Coboundary Expansion*.

### 6. Actionable Starter Research Questions
- *Question 3.1*: Can Panteleev-Kalachev quantum LDPC codes be decoded in linear time $O(n)$ with parallel local-checking cellular automata while tolerating adversarial qubit errors?
- *Question 3.2*: Can explicit $c^3$-LTCs be constructed over small alphabets (specifically binary $\mathbb{F}_2$) without requiring large Cayley group product lifts?
- *Question 3.3*: Can completely log-concave polynomials be extended to sample from the independent sets of intersections of three or more matroids in polynomial time?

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
1. **Bender, Farach-Colton, Kuszmaul, Kuszmaul & Liu (FOCS 2024)**: *Optimal Bounds for Open Addressing Without Reordering* (Elastic Hashing).
2. **Haeupler, Hladík, Rozhoň, Tarjan & Tetěk (FOCS 2024)**: *Universally Optimal Shortest Paths and Dijkstra's Algorithm*.
3. **Bender, Farach-Colton, Kuszmaul & Kuszmaul (STOC 2022)**: *Online Paging with Machine Learning Advice: Beyond the Worst Case*.
4. **Iacono & Langerman (SODA 2023)**: *The Geometry of Binary Search Trees and Equivalence to Independent Sets*.
5. **Rozhoň, Tetěk & Tarjan (STOC 2025)**: *Instance-Optimal Predecessor Search on Non-Uniform Key Distributions*.

### 6. Actionable Starter Research Questions
- *Question 4.1*: Can Elastic Hashing be made deterministic using explicit pseudo-random permutations while retaining $O(1)$ expected lookup and $O(\log \delta^{-1})$ worst-case insertion?
- *Question 4.2*: Can Haeupler et al.'s universal optimality result for Dijkstra distance-ordering be generalized to All-Pairs Shortest Paths (APSP)?
- *Question 4.3*: Does there exist a learning-augmented binary search tree that matches the Wilber First Lower Bound when predictions are accurate and falls back gracefully to $O(\log n)$ when predictions are adversarial?

---

## Track 5: Complexity Barriers, Circuit Lower Bounds & Meta-Complexity
**Focus**: Structural complexity, Natural Proofs barrier, algebrization, Ryan Williams' algorithmic method, and Minimum Circuit Size Problem (MCSP).

### 1. Prerequisites (Stages 00–01)
- [`00.1 Discrete Mathematics`](../../00-prerequisites/mathematical-foundations/): Diagonalization, boolean logic, propositional calculus.
- [`01.07 Reductions & Complexity`](../../01-core-tda/reductions-and-complexity/): Cook-Levin theorem, Karp reductions, polynomial hierarchy ($\text{PH}$), non-uniform circuits ($\text{P/poly}$).
- [`01.09 Randomized Algorithms`](../../01-core-tda/randomized-algorithms/): BPP, RP, derandomization basics.

### 2. Graduate Coursework (Stages 02–03)
- [`02.09 Fine-Grained Complexity`](../../02-advanced-tda/fine-grained-complexity/): ETH, SETH, 3SUM hypothesis, APSP conjecture.
- [`03.03 Computability Theory`](../../03-beyond-tda/computability-theory/): Oracle relativization, arithmetization ($\text{IP} = \text{PSPACE}$).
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
1. **Liu & Pass (FOCS 2020 / STOC 2022)**: *On One-Way Functions and Kolmogorov Complexity* (OWFs $\iff$ average-case $K^t$ hardness).
2. **Hirahara (STOC 2022)**: *Non-Black-Box Worst-Case to Average-Case Reductions for NP via Meta-Complexity*.
3. **Chen, Hirahara, Oliveira, Pich, Rajgopal & Santhanam (FOCS 2022)**: *Hardness Magnification and the Frontiers of Circuit Lower Bounds*.
4. **Bürgisser, Ikenmeyer & Panova (JAMS 2019)**: *No Occurrence Obstructions in Geometric Complexity Theory for BIP and VP vs VNP*.
5. **Williams (CCC 2024)**: *Circuit Lower Bounds for NEXP Against Symmetric Circuits and Modular Quantifiers*.

### 6. Actionable Starter Research Questions
- *Question 5.1*: Can Ryan Williams' algorithmic method be extended to prove $\text{NEXP} \not\subset \text{TC}^0$ (threshold circuits of constant depth) by developing a $2^{n - n^\epsilon}$ satisfiability algorithm for $\text{TC}^0$ circuits?
- *Question 5.2*: Can the equivalence between One-Way Functions and $K^t$ average-case hardness be extended to public-key cryptography and key exchange?
- *Question 5.3*: Can hardness magnification prove super-polynomial formula lower bounds for $\text{MCSP}$ without hitting the Natural Proofs barrier?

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
1. **Hastings (2019 / 2021)**: *Classical and Quantum Bounded-Depth Circuits and Limitations of QAOA on Max-Cut*.
2. **Yamakawa & Zhandry (FOCS 2022)**: *Verifiable Quantum Advantage Without Structure* (Random oracle quantum separation).
3. **Anshu, Landau & Liu (STOC 2022)**: *Polynomial-Time Classical Algorithm for 1D Quantum Many-Body Systems*.
4. **Marwaha (COLT 2022)**: *Provable Performance Guarantees for QAOA on Bounded Degree Graphs*.
5. **Cai & Lu (2022 / Journal of the ACM)**: *Dichotomy for Counting Graph Homomorphisms and Holographic Reductions*.

### 6. Actionable Starter Research Questions
- *Question 6.1*: Can QAOA at depth $p=1$ achieve an approximation ratio strictly exceeding the classical Goemans-Williamson $0.87856$ factor on 3-regular graphs, or does Hastings' locality obstruction prevent it?
- *Question 6.2*: Can Yamakawa-Zhandry's unstructured quantum advantage be instantiated in the plain model using concrete post-quantum cryptographic primitives (such as LWE)?
- *Question 6.3*: Does there exist a polynomial-time classical algorithm for approximating the permanent of non-negative matrices with constant relative error, matching the quantum optical sampling bounds?

---

## Track 7: Evolutionary & Metaheuristic Algorithmics
**Focus**: Rigorous runtime analysis of randomized search heuristics, drift theorems, black-box query complexity, self-adjusting parameter control, and population genetics dynamics.

### 1. Prerequisites (Stages 00–01)
- [`00.1 Discrete Mathematics`](../../00-prerequisites/mathematical-foundations/): Markov chains, ergodicity, transition matrices, coupon collector bounds.
- [`01.08 Approximation Algorithms`](../../01-core-tda/approximation-algorithms/): Combinatorial optimization, PTAS, local search heuristics.
- [`01.09 Randomized Algorithms`](../../01-core-tda/randomized-algorithms/): Chernoff bounds, martingales, Wald's identity, conditional expectations.

### 2. Graduate Coursework (Stages 02–03)
- [`03.04 Evolutionary Algorithms`](../../03-beyond-tda/evolutionary-algorithms/): Genetic algorithms, Differential Evolution, CMA-ES, Simulated Annealing, Ant Colony Optimization.
- [`03.01 Algorithmic Game Theory`](../../03-beyond-tda/algorithmic-game-theory/): No-regret learning, multi-agent dynamics.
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
