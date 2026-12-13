# Personal Exercise Notebooks (`workspace/my-solutions/`)

Dedicated personal derivation logs, step-by-step proofs, and Python verification notebooks organized across Stages 00–03 of the **Theory of Algorithms** curriculum (50 topic workspaces total: 5 prerequisites + 9 core + 11 advanced + 25 beyond-TDA branches).

Use these templates to attempt each problem independently before consulting the reference hints and solutions under the corresponding canonical module.

---

## Stage 00 — Mathematical & Algorithmic Prerequisites (5 Modules)

| ID | Workspace Notebook | Focus |
| :--- | :--- | :--- |
| `00.1` | [`00-prerequisites/00.1-mathematical-foundations.md`](00-prerequisites/00.1-mathematical-foundations.md) | Proof techniques, recurrences, asymptotics, discrete probability |
| `00.2` | [`00-prerequisites/00.2-data-structures.md`](00-prerequisites/00.2-data-structures.md) | Heaps, balanced BSTs (AVL), Union-Find, amortized hashing |
| `00.3` | [`00-prerequisites/00.3-graph-foundations.md`](00-prerequisites/00.3-graph-foundations.md) | BFS, DFS, topological order, MSTs, shortest paths |
| `00.4` | [`00-prerequisites/00.4-elementary-algorithms.md`](00-prerequisites/00.4-elementary-algorithms.md) | Sorting lower bounds, order statistics, basic search |
| `00.5` | [`00-prerequisites/00.5-diagnostic-exercises.md`](00-prerequisites/00.5-diagnostic-exercises.md) | Readiness diagnostic suite prior to Stage 01 |

---

## Stage 01 — Core Theory of Algorithms (9 Modules)

| ID | Workspace Notebook | Focus |
| :--- | :--- | :--- |
| `01.01` | [`01-core-tda/01.01-divide-and-conquer.md`](01-core-tda/01.01-divide-and-conquer.md) | Akra–Bazzi, Karatsuba, FFT, closest pair, D&C recurrences |
| `01.02` | [`01-core-tda/01.02-greedy.md`](01-core-tda/01.02-greedy.md) | Exchange arguments, Huffman codes, interval & matroid scheduling |
| `01.03` | [`01-core-tda/01.03-backtracking.md`](01-core-tda/01.03-backtracking.md) | Branch-and-bound pruning, $N$-Queens, exact CSP/SAT search |
| `01.04` | [`01-core-tda/01.04-dynamic-programming.md`](01-core-tda/01.04-dynamic-programming.md) | Optimal substructure, Convex Hull Trick, Knuth–Yao Monge speedups |
| `01.05` | [`01-core-tda/01.05-linear-programming.md`](01-core-tda/01.05-linear-programming.md) | Two-phase Simplex, strong duality, Farkas lemma, complementary slackness |
| `01.06` | [`01-core-tda/01.06-network-flows.md`](01-core-tda/01.06-network-flows.md) | Max-flow min-cut, Dinic, push-relabel, bipartite matching, min-cost flow |
| `01.07` | [`01-core-tda/01.07-reductions-and-complexity.md`](01-core-tda/01.07-reductions-and-complexity.md) | Cook–Levin, Karp reductions, $\mathbf{P}/\mathbf{NP}/\mathbf{co\text{-}NP}$, exponential barriers |
| `01.08` | [`01-core-tda/01.08-approximation-algorithms.md`](01-core-tda/01.08-approximation-algorithms.md) | PTAS/FPTAS, LP rounding, primal-dual, Christofides TSP, Max-Cut SDP |
| `01.09` | [`01-core-tda/01.09-randomized-algorithms.md`](01-core-tda/01.09-randomized-algorithms.md) | Concentration bounds, Karger min-cut, randomized quicksort, derandomization |

---

## Stage 02 — Advanced Algorithmic Paradigms (11 Modules)

| ID | Workspace Notebook | Focus |
| :--- | :--- | :--- |
| `02.01` | [`02-advanced-tda/02.01-matroid-and-submodular.md`](02-advanced-tda/02.01-matroid-and-submodular.md) | Matroid intersection, submodular maximization, continuous greedy |
| `02.02` | [`02-advanced-tda/02.02-parameterized-algorithms.md`](02-advanced-tda/02.02-parameterized-algorithms.md) | FPT kernelization, color coding, bounded treewidth DP |
| `02.03` | [`02-advanced-tda/02.03-convex-hierarchies.md`](02-advanced-tda/02.03-convex-hierarchies.md) | Goemans–Williamson SDP, Sum-of-Squares (SoS), Sherali–Adams |
| `02.04` | [`02-advanced-tda/02.04-cutting-planes.md`](02-advanced-tda/02.04-cutting-planes.md) | Chvátal–Gomory closure, Lovász–Schrijver, total unimodularity |
| `02.05` | [`02-advanced-tda/02.05-dynamic-flows.md`](02-advanced-tda/02.05-dynamic-flows.md) | Electrical flows, Laplacian SDD solvers, interior-point flows |
| `02.06` | [`02-advanced-tda/02.06-online-algorithms.md`](02-advanced-tda/02.06-online-algorithms.md) | Competitive analysis, Yao principle, k-server, learning-augmented caching |
| `02.07` | [`02-advanced-tda/02.07-dynamic-graphs.md`](02-advanced-tda/02.07-dynamic-graphs.md) | Euler tour trees, link-cut trees, decremental shortest paths |
| `02.08` | [`02-advanced-tda/02.08-streaming-algorithms.md`](02-advanced-tda/02.08-streaming-algorithms.md) | AMS moments, Count-Min, HyperLogLog, $L_p$ linear sketches |
| `02.09` | [`02-advanced-tda/02.09-sublinear-algorithms.md`](02-advanced-tda/02.09-sublinear-algorithms.md) | Property testing, distribution testing, sublinear local computation |
| `02.10` | [`02-advanced-tda/02.10-metric-embeddings.md`](02-advanced-tda/02.10-metric-embeddings.md) | Johnson–Lindenstrauss, Bourgain embedding, FRT probabilistic trees |
| `02.11` | [`02-advanced-tda/02.11-fine-grained-complexity.md`](02-advanced-tda/02.11-fine-grained-complexity.md) | SETH, 3SUM, APSP conjectures, conditional quadratic barriers |

---

## Stage 03 — Beyond TDA Disciplinary Multiverse (27 Branches: `03.01`–`03.27`)

| Branch | Workspace Notebook | Discipline |
| :--- | :--- | :--- |
| `03.01` | [`03-beyond-tda/03.01-economics-and-market-design.md`](03-beyond-tda/03.01-economics-and-market-design.md) | Economics & Market Design |
| `03.02` | [`03-beyond-tda/03.02-algorithmic-game-theory.md`](03-beyond-tda/03.02-algorithmic-game-theory.md) | Algorithmic Game Theory & Mechanism Design |
| `03.03` | [`03-beyond-tda/03.03-distributed-systems-and-consensus.md`](03-beyond-tda/03.03-distributed-systems-and-consensus.md) | Distributed Systems & Consensus |
| `03.04` | [`03-beyond-tda/03.04-quantum-computation-and-information.md`](03-beyond-tda/03.04-quantum-computation-and-information.md) | Quantum Computation & Information |
| `03.05` | [`03-beyond-tda/03.05-continuous-optimization-and-manifolds.md`](03-beyond-tda/03.05-continuous-optimization-and-manifolds.md) | Continuous Optimization & Manifolds |
| `03.06` | [`03-beyond-tda/03.06-formal-verification-and-program-logics.md`](03-beyond-tda/03.06-formal-verification-and-program-logics.md) | Formal Verification & Program Logics |
| `03.07` | [`03-beyond-tda/03.07-algebra-number-theory-and-cryptography.md`](03-beyond-tda/03.07-algebra-number-theory-and-cryptography.md) | Algebra, Number Theory & Cryptography |
| `03.08` | [`03-beyond-tda/03.08-information-theory-and-coding.md`](03-beyond-tda/03.08-information-theory-and-coding.md) | Information Theory & Coding |
| `03.09` | [`03-beyond-tda/03.09-computational-geometry-and-tda.md`](03-beyond-tda/03.09-computational-geometry-and-tda.md) | Computational Geometry & TDA |
| `03.10` | [`03-beyond-tda/03.10-proof-complexity-and-verifiable-computation.md`](03-beyond-tda/03.10-proof-complexity-and-verifiable-computation.md) | Proof Complexity & Verifiable Computation |
| `03.11` | [`03-beyond-tda/03.11-statistical-physics-and-random-structures.md`](03-beyond-tda/03.11-statistical-physics-and-random-structures.md) | Statistical Physics & Random Structures |
| `03.12` | [`03-beyond-tda/03.12-evolutionary-and-nature-inspired-search.md`](03-beyond-tda/03.12-evolutionary-and-nature-inspired-search.md) | Evolutionary & Nature-Inspired Search |
| `03.13` | [`03-beyond-tda/03.13-cognitive-science-and-reinforcement-learning.md`](03-beyond-tda/03.13-cognitive-science-and-reinforcement-learning.md) | Cognitive Science & Reinforcement Learning |
| `03.14` | [`03-beyond-tda/03.14-computability-theory-and-mathematical-logic.md`](03-beyond-tda/03.14-computability-theory-and-mathematical-logic.md) | Computability Theory & Mathematical Logic |
| `03.15` | [`03-beyond-tda/03.15-randomized-numerical-linear-algebra.md`](03-beyond-tda/03.15-randomized-numerical-linear-algebra.md) | Randomized Numerical Linear Algebra |
| `03.16` | [`03-beyond-tda/03.16-database-theory-and-worst-case-optimal-joins.md`](03-beyond-tda/03.16-database-theory-and-worst-case-optimal-joins.md) | Database Theory & Worst-Case Optimal Joins |
| `03.17` | [`03-beyond-tda/03.17-algorithmic-robotics-and-motion-planning.md`](03-beyond-tda/03.17-algorithmic-robotics-and-motion-planning.md) | Algorithmic Robotics & Motion Planning |
| `03.18` | [`03-beyond-tda/03.18-computational-biology-and-genomics.md`](03-beyond-tda/03.18-computational-biology-and-genomics.md) | Computational Biology & Genomics |
| `03.19` | [`03-beyond-tda/03.19-operations-research-and-combinatorial-optimization.md`](03-beyond-tda/03.19-operations-research-and-combinatorial-optimization.md) | Operations Research & Combinatorial Optimization |
| `03.20` | [`03-beyond-tda/03.20-compilers-and-polyhedral-optimization.md`](03-beyond-tda/03.20-compilers-and-polyhedral-optimization.md) | Compilers, Polyhedral Scheduling & Equality Saturation |
| `03.21` | [`03-beyond-tda/03.21-information-retrieval-and-vector-search.md`](03-beyond-tda/03.21-information-retrieval-and-vector-search.md) | Information Retrieval & Vector Similarity Search |
| `03.22` | [`03-beyond-tda/03.22-computer-networks-and-routing-algebras.md`](03-beyond-tda/03.22-computer-networks-and-routing-algebras.md) | Computer Networks, Algebraic Routing & Congestion Control |
| `03.23` | [`03-beyond-tda/03.23-scientific-computing-and-pde-solvers.md`](03-beyond-tda/03.23-scientific-computing-and-pde-solvers.md) | Scientific Computing, Fast Multipole & Multigrid PDE Solvers |
| `03.24` | [`03-beyond-tda/03.24-parallel-and-cache-oblivious-algorithms.md`](03-beyond-tda/03.24-parallel-and-cache-oblivious-algorithms.md) | Parallel, External-Memory & Cache-Oblivious Algorithms |
| `03.25` | [`03-beyond-tda/03.25-string-algorithms-and-suffix-structures.md`](03-beyond-tda/03.25-string-algorithms-and-suffix-structures.md) | String Algorithms, Pattern Matching & Combinatorics on Words |
| `03.26` | [`03-beyond-tda/03.26-algebraic-complexity-and-tensor-rank.md`](03-beyond-tda/03.26-algebraic-complexity-and-tensor-rank.md) | Algebraic Complexity, Arithmetic Circuits & Tensor Rank |
| `03.27` | [`03-beyond-tda/03.27-distributed-and-parallel-graph-algorithms.md`](03-beyond-tda/03.27-distributed-and-parallel-graph-algorithms.md) | Distributed & Massively Parallel Graph Algorithms (LOCAL, CONGEST & MPC) |
