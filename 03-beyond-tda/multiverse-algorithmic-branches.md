# The Algorithmic Multiverse: Central Spine, 27 Canonical Branches & 9 Connected Monographs

## 0. Theoretical Epistemology: The Unified Multiverse Architecture

Theory of Algorithms is often taught as a linear sequence: Divide and Conquer (`01.01`) $\to$ Greedy (`01.02`) $\to$ Backtracking (`01.03`) $\to$ Dynamic Programming (`01.04`) $\to$ Linear Programming (`01.05`) $\to$ Network Flows (`01.06`) $\to$ Reductions & Complexity (`01.07`) $\to$ Approximation (`01.08`) $\to$ Randomized Algorithms (`01.09`).

In reality, algorithmic theory is a **branching intellectual multiverse**. At specific mathematical junction points along the **Sacred Timeline (Stages 00–02)**, foundational assumptions are perturbed, generalized, or coupled with distinct scientific and mathematical structures—giving rise to **27 Canonical Stage 03 Branches (`03.01`–`03.27`)** and **9 Connected Cross-Disciplinary Monographs (`other-fields/`)**:

- Strategic incentives, equilibrium & markets $\to$ **03.01 Economics & Market Design**, **03.02 Algorithmic Game Theory**
- Asynchronous fault-tolerant vs. synchronous graph locality/bandwidth/sublinear-memory parallelism $\to$ **03.03 Distributed Systems & Consensus**, **03.27 Distributed & Massively Parallel Graph Algorithms**
- Unitary Hilbert-space vs. continuous Riemannian/Wasserstein geometry $\to$ **03.04 Quantum Computation**, **03.05 Continuous Optimization & Manifolds**
- Deductive proof systems, logic & computability limits $\to$ **03.06 Formal Verification & Program Logics**, **03.10 Proof Complexity & Verifiable Computation**, **03.14 Computability Theory & Mathematical Logic**
- Algebra, lattices, information, geometry, physics & arithmetic complexity $\to$ **03.07 Algebra, Number Theory & Crypto**, **03.08 Information Theory & Coding**, **03.09 Computational Geometry & TDA**, **03.11 Statistical Physics & Random Structures**, **03.26 Algebraic Complexity & Tensor Rank**
- Adaptive biological, cognitive, numerical & OR optimization $\to$ **03.12 Evolutionary & Nature-Inspired Search**, **03.13 Cognitive Science & RL**, **03.15 Randomized Numerical Linear Algebra**, **03.19 Operations Research & Combinatorial Optimization**
- Intensive algorithmic systems & scientific domains $\to$ **03.16 Database Theory & WCOJ**, **03.17 Algorithmic Robotics & Motion Planning**, **03.18 Computational Biology & Genomics**, **03.20 Compilers & Polyhedral Optimization**, **03.21 Information Retrieval & Vector Search**, **03.22 Computer Networks & Routing Algebras**, **03.23 Scientific Computing & PDE Solvers**, **03.24 Parallel & Cache-Oblivious Algorithms**, **03.25 String Algorithms & Suffix Structures**

---

## 1. Visual Multiverse Map: The Central Spine & All 27 Canonical Branches + 9 Monographs

```mermaid
flowchart TD
    subgraph SacredTimeline["THE SACRED TIMELINE (Stage 00 + Stage 01 Core TDA 01.01–01.09)"]
        direction LR
        ST0["00.1–00.5 Prerequisites"] --> ST1["01.01 Divide & Conquer"]
        ST1 --> ST2["01.02 Greedy"]
        ST2 --> ST3["01.03 Backtracking & B&B"]
        ST3 --> ST4["01.04 Dynamic Programming"]
        ST4 --> ST5["01.05 Linear Programming"]
        ST5 --> ST6["01.06 Network Flows"]
        ST6 --> ST7["01.07 Reductions & NP"]
        ST7 --> ST8["01.08 Approximation"]
        ST8 --> ST9["01.09 Randomized Alg."]
    end

    ST5 -.->|"Duality, Equilibria & Contracts"| C1["Cluster I: Strategic & Markets\n03.01 Econ & Markets · 03.02 AGT"]
    ST6 -.->|"Fault Tolerance & Graph Locality"| C2["Cluster II: Distributed & Parallel Graphs\n03.03 Consensus · 03.24 Parallel/IO · 03.27 LOCAL/CONGEST/MPC"]
    ST1 -.->|"Algebra, Hilberts, Circuits & Tensors"| C3["Cluster III: Quantum, Algebraic & Crypto\n03.04 Quantum · 03.07 Algebra/Lattices · 03.26 Alg. Complexity"]
    ST7 -.->|"Logic, Proofs & Decidability"| C4["Cluster IV: Logic, Proofs & Verification\n03.06 Verification · 03.10 Proof Complexity · 03.14 Computability"]
    ST9 -.->|"Entropy, Manifolds, Sketching & Spin Glasses"| C5["Cluster V: Info, Geometry, Physics & RandNLA\n03.05 ContOpt · 03.08 InfoTheory · 03.09 Geom/TDA · 03.11 StatPhys · 03.15 RandNLA"]
    ST4 -.->|"Search, Bio, OR & Adaptive Systems"| C6["Cluster VI: Bio, CogSci, Robotics & OR\n03.12 Evolutionary · 03.13 CogSci/RL · 03.17 Robotics · 03.18 Genomics · 03.19 OR"]
    ST2 -.->|"Indexing, Joins, Compilers, IR & PDEs"| C7["Cluster VII: Algorithmic Systems & SciComp\n03.16 WCOJ · 03.20 Compilers · 03.21 Vector IR · 03.22 Networks · 03.23 SciComp · 03.25 Strings"]
    ST9 -.->|"Compact Cross-Disciplinary Monographs"| OF["other-fields/ (9 Monographs)\nSpectral · OCO · Lattice · Tropical · Privacy · Conformal · Bandits · MaxEnt IRL · Persistence"]
```

---

## 2. Canonical Epistemological Index Across All 27 Stage 03 Branches (`03.01`–`03.27`)

| Canonical Code & Branch | Nexus Junction (`00`–`02`) | Epistemological Distance | Core Theoretical Tooling |
| :--- | :--- | :--- | :--- |
| **[`03.01` Economics & Market Design](branches/01-economics-and-market-design/README.md)** | `01.05` LP, `01.06` Flows | **Near-Core** | Arrow–Debreu, Eisenberg–Gale, EF1/EFX, MES/EJR, Contract Theory |
| **[`03.02` Algorithmic Game Theory](branches/02-algorithmic-game-theory/README.md)** | `01.05` LP, `01.07` NP, `02.06` Online | **Near-Core** | Minimax, Nash & PPAD, $(\lambda,\mu)$-Smoothness PoA, VCG, Myerson, CFR |
| **[`03.03` Distributed Systems & Consensus](branches/03-distributed-systems-and-consensus/README.md)** | `00.3` Graphs, `01.06` Flows | **Asynchronous / Fault-Tolerant** | FLP Impossibility, Lamport/Vector Clocks, Paxos/Raft, PBFT ($3f+1$), Self-Stabilization |
| **[`03.04` Quantum Computation & Info](branches/04-quantum-computation-and-information/README.md)** | `01.01` FFT, `01.09` Randomized | **Unitary Hilbert Paradigm** | QFT/QPE, Shor, Grover & BBBV $\Omega(\sqrt{N})$, Stabilizer QEC, QMA |
| **[`03.05` Continuous Opt. & Manifolds](branches/05-continuous-optimization-and-manifolds/README.md)** | `01.05` LP, `02.03` SDP/SoS | **Differential Interface** | Nesterov Acceleration, Mirror Descent, Riemannian Manifolds, Sinkhorn OT |
| **[`03.06` Formal Verification & Logics](branches/06-formal-verification-and-program-logics/README.md)** | `01.03` Backtracking, `01.07` SAT | **Logical Meta-Algorithmic** | CDCL, DPLL(T) SMT, Cousot Abstract Interpretation, Hoare & Separation Logic, Lean 4 |
| **[`03.07` Algebra, Number Theory & Crypto](branches/07-algebra-number-theory-and-cryptography/README.md)** | `01.01` D&C, `01.07` Reductions | **Algebraic Core Extension** | AKS Primality, LLL, Babai CVP, Regev LWE, ML-KEM/ML-DSA, Buchberger Gröbner |
| **[`03.08` Information Theory & Coding](branches/08-information-theory-and-coding/README.md)** | `00.1` Discrete, `01.02` Huffman | **Upstream Lower-Bound Engine** | Shannon Entropy, Fano/Pinsker, Polar & LDPC Codes, Kolmogorov & Yao CC |
| **[`03.09` Computational Geometry & TDA](branches/09-computational-geometry-and-tda/README.md)** | `01.01` D&C, `02.10` Embeddings | **Continuous-Discrete Interface** | Bowyer–Watson Delaunay, Vietoris–Rips Persistent Homology, Bottleneck Stability |
| **[`03.10` Proof Complexity & Verifiable Comp.](branches/10-proof-complexity-and-verifiable-computation/README.md)** | `01.07` Reductions, `02.03` SoS | **Ultra-Deep Theoretical Core** | Cook–Reckhow, Haken Resolution, Sum-Check ($\mathbf{IP}=\mathbf{PSPACE}$), PCP, FRI/PLONK |
| **[`03.11` Statistical Physics & Random Struct.](branches/11-statistical-physics-and-random-structures/README.md)** | `01.09` Randomized | **Equilibrium Isomorphism** | Gibbs Measures, Belief Propagation, Moser–Tardos LLL, OGP & $k$-SAT Thresholds |
| **[`03.12` Evolutionary & Nature-Inspired](branches/12-evolutionary-and-nature-inspired-search/README.md)** | `01.02` Greedy, `01.09` Randomized | **Stochastic Black-Box Search** | Additive/Multiplicative Drift, Level-Based Analysis, CMA-ES, Black-Box Lower Bounds |
| **[`03.13` Cognitive Science & RL](branches/13-cognitive-science-and-reinforcement-learning/README.md)** | `01.04` DP, `02.06` Online | **Near-Core Sequential Decision** | Bellman Operators, UCB1/EXP3 Bandits, Hopfield / Modern Attention, Multi-Agent RL |
| **[`03.14` Computability & Math. Logic](branches/14-computability-theory-and-mathematical-logic/README.md)** | `01.07` Reductions | **Upstream Foundations** | Turing Machines, Rice's Theorem, PCP, Büchi/Safra Automata, Zielonka Parity Games |
| **[`03.15` Randomized Numerical Linear Algebra](branches/15-randomized-numerical-linear-algebra/README.md)** | `01.09` Randomized, `02.05` Flows | **Numerical Sketching** | JL Lemma, CountSketch, SRHT, Halko–Martinsson–Tropp RSVD, Spielman–Srivastava |
| **[`03.16` Database Theory & WCOJ](branches/16-database-theory-and-worst-case-optimal-joins/README.md)** | `01.05` LP, `02.02` Treewidth, `02.11` OMv | **Hypergraph Query Complexity** | Yannakakis Acyclic Joins, Shearer/AGM Bound, Leapfrog Triejoin WCOJ, Factorized DBs |
| **[`03.17` Algorithmic Robotics & Planning](branches/17-algorithmic-robotics-and-motion-planning/README.md)** | `00.3` Graphs, `01.09` Rand, `03.09` Geom | **Kinematic / Dynamical Search** | $\mathcal{C}$-Spaces, Reif PSPACE-Hardness, Canny Roadmap, RRT/RRT\*, Dubins Geodesics |
| **[`03.18` Computational Biology & Genomics](branches/18-computational-biology-and-genomics/README.md)** | `01.04` DP, `02.11` SETH, `03.25` Strings | **Sequence & Assembly Theory** | Gotoh Affine DP, Hirschberg, BWT/FM-Index, de Bruijn Eulerian Assembly, Backurs–Indyk |
| **[`03.19` Operations Research & Comb. Opt.](branches/19-operations-research-and-combinatorial-optimization/README.md)** | `01.05` LP, `02.01` Matroids, `02.05` IPM | **Polyhedral Combinatorial Core** | Lovász Extension, Nemhauser–Wolsey $(1-1/e)$, Continuous Greedy, $\ell_1$-IPM Flows |
| **[`03.20` Compilers & Polyhedral Opt.](branches/20-compilers-and-polyhedral-optimization/README.md)** | `00.2` DSU, `01.05` Farkas, `01.07` NP | **Program Equivalence & Polyhedra** | Lengauer–Tarjan SSA, Chordal Register Coloring, E-Graphs/`egg`, Feautrier/Pluto Scheduling |
| **[`03.21` Information Retrieval & Vector Search](branches/21-information-retrieval-and-vector-search/README.md)** | `01.09` Hashing, `02.10` Metrics, `02.11` OVH | **High-Dim Approximate Retrieval** | BM25 & WAND/BMW, E2LSH/SimHash, Product Quantization, HNSW & Vamana/DiskANN |
| **[`03.22` Computer Networks & Routing Algebras](branches/22-computer-networks-and-routing-algebras/README.md)** | `00.3` Shortest Paths, `01.06` Flows, `02.10` FRT | **Algebraic Policy & Rate Control** | Sobrinho Algebras, BGP Stable Paths, Kelly NUM & BBR, Valiant Fat-Tree, Räcke Oblivious |
| **[`03.23` Scientific Computing & PDE Solvers](branches/23-scientific-computing-and-pde-solvers/README.md)** | `01.01` D&C, `02.05` SDD Laplacians | **Multiscale Operator Compression** | Barnes–Hut, Greengard–Rokhlin FMM, Ruge–Stüben AMG, Xu–Zikatanov Identity, PCG |
| **[`03.24` Parallel & Cache-Oblivious Alg.](branches/24-parallel-and-cache-oblivious-algorithms/README.md)** | `00.4` Sorting, `01.01` D&C | **Hierarchy & Work-Span Models** | Brent's Theorem, Blelloch Prefix Scan, Aggarwal–Vitter I/O Bound, vEB & Funnelsort |
| **[`03.25` String Algorithms & Suffix Struct.](branches/25-string-algorithms-and-suffix-structures/README.md)** | `00.2` Tries, `01.04` DP, `02.11` SETH | **Exact Text Indexing & Words** | KMP/Z/Aho–Corasick, Ukkonen Suffix Tree, SA-IS, Kasai LCP, Lyndon/Duval, BWT, $\langle O(n), O(1)\rangle$ LCE |
| **[`03.26` Algebraic Complexity & Tensor Rank](branches/26-algebraic-complexity-and-tensor-rank/README.md)** | `01.01` Strassen, `01.07` NP, `01.09` Rand | **Polynomial & Bilinear Circuit Model** | Baur–Strassen, Berkowitz vs. Ryser ($\mathbf{VP}$ vs. $\mathbf{VNP}$), Border Rank, Laser $\omega$, PIT, LST & GCT |
| **[`03.27` Distributed & Parallel Graph Alg.](branches/27-distributed-and-parallel-graph-algorithms/README.md)** | `00.3` MST/BFS, `01.09` Rand, `03.08` CC | **Graph Locality, Bandwidth & `MPC`** | Cole–Vishkin, Linial $O(\Delta^2)$ & $\Omega(\log^* n)$, Luby MIS, GHS/Das Sarma `CONGEST`, `MPC` Exponentiation |

---

## 3. Systematic Guide Across the 27 Canonical Branches & 9 Connected Monographs

- **Foundational & Complexity Pillars (`03.06`, `03.08`, `03.10`, `03.14`, `03.26`, `03.27`)**:
  - `03.14` establishes decidability and infinite-word automata before polynomial-time bounds; `03.08` supplies information-theoretic and communication-complexity lower bounds (`Fano`, `Pinsker`, `Yao DISJ`); `03.06` & `03.10` connect SAT/SMT and Curry–Howard verification (`Lean 4`) to Cook–Reckhow proofs and transparent IOPs (`Sum-Check`, `FRI`, `PLONK`).
  - **`03.26` Algebraic Complexity & Tensor Rank** separates $\det_n \in \mathbf{VP}$ (`Berkowitz`) from $\mathbf{VNP}$-complete $\operatorname{perm}_n$ (`Valiant 1979`), develops Strassen's rank-7 tensor and Bini's border rank (`Schönhage 1981`, `Alman et al. SODA 2025` $\omega < 2.371339$, `[Preprint (arXiv)]` `Dupont et al. 2026` $\omega < 2.371177$), and bridges Schwartz–Zippel PIT (`Kabanets–Impagliazzo`) to `LST 2025` constant-depth bounds and `BIP 2019` GCT barriers.
  - **`03.27` Distributed & Massively Parallel Graph Algorithms** isolates synchronous graph locality (`LOCAL`: Cole–Vishkin, Linial, Luby, Rozhoň–Ghaffari `STOC 2020`), $O(\log n)$-bit bandwidth (`CONGEST`: GHS/Kutten–Peleg vs. Das Sarma et al. $\tilde{\Omega}(\sqrt{n}+D)$), and sublinear-memory `MPC` (`Andoni et al. FOCS 2018`, `1-vs-2-Cycle`, `Ghaffari–Kuhn–Uitto FOCS 2019`).
- **Strategic, Physical, Continuous & Optimization Branches (`03.01`–`03.05`, `03.07`, `03.09`, `03.11`–`03.13`, `03.15`, `03.19`)**:
  - Connect Core `01.05` LP / `01.06` Flows / `01.09` Randomized Algorithms into strategic mechanism design (`03.01`, `03.02`), fault-tolerant SMR consensus (`03.03`), quantum gates/QEC (`03.04`), Riemannian/OT optimization (`03.05`), post-quantum ML-KEM/lattices (`03.07`), computational topology (`03.09`), statistical physics & OGP (`03.11`), drift theory (`03.12`), RL bandits (`03.13`), RandNLA sketching (`03.15`), and polyhedral OR/submodularity (`03.19`).
- **Algorithmic Systems & Scientific Computing Branches (`03.16`–`03.18`, `03.20`–`03.25`)**:
  - Extend Core & Advanced TDA into WCOJ/AGM (`03.16`), motion planning (`03.17`), genomics/pangenomes (`03.18`), E-graphs & Farkas scheduling (`03.20`), vector ANN/BM25 (`03.21`), Sobrinho routing/NUM/Räcke (`03.22`), Barnes–Hut/FMM/AMG/XZ (`03.23`), Brent/Blelloch/Aggarwal–Vitter/vEB (`03.24`), and KMP/Ukkonen/SA-IS/BWT/LCE (`03.25`).
- **9 Connected Field Monographs (`03-beyond-tda/other-fields/`)**:
  1. [`spectral-graph-theory-and-geometric-layouts.md`](other-fields/spectral-graph-theory-and-geometric-layouts.md) (`03.OF.7`)
  2. [`online-convex-optimization-and-mirror-descent.md`](other-fields/online-convex-optimization-and-mirror-descent.md) (`03.OF.6`)
  3. [`lattice-algorithms-and-cryptography.md`](other-fields/lattice-algorithms-and-cryptography.md) (`03.OF.5`)
  4. [`tropical-geometry-and-min-plus-algebra.md`](other-fields/tropical-geometry-and-min-plus-algebra.md) (`03.OF.9`)
  5. [`differential-privacy-and-continual-observation.md`](other-fields/differential-privacy-and-continual-observation.md) (`03.OF.2` — including Binary Tree Continual Observation, Moments Accountant, Rényi DP, and Gaussian $f$-DP)
  6. [`distribution-free-uncertainty-and-conformal-prediction.md`](other-fields/distribution-free-uncertainty-and-conformal-prediction.md) (`03.OF.3`)
  7. [`stochastic-control-and-restless-bandits.md`](other-fields/stochastic-control-and-restless-bandits.md) (`03.OF.8`)
  8. [`inverse-reinforcement-learning-and-maxent.md`](other-fields/inverse-reinforcement-learning-and-maxent.md) (`03.OF.4`)
  9. [`computational-topology-and-persistent-homology.md`](other-fields/computational-topology-and-persistent-homology.md) (`03.OF.1`)

---

## 4. Student Navigation Protocol

1. **Master the Trunk First (`00`–`01`)**: Complete `00.1`–`00.5` and `01.01`–`01.09` before diving deeply into Stage 03 branches.
2. **Follow Canonical Codes & Interdisciplinary Boundaries (`R3(F)`)**: Each Stage 03 branch `README.md` (`03.01`–`03.27`) explicitly isolates **What Is Genuinely Algorithmic**, **Required Mathematical Foundations**, **Topics Belonging to a Separate Discipline**, and **Mastery Verification Checklists**.
3. **Check Epistemic Status (`04-research-frontier/`)**: Before assuming any bound is optimal, consult the branch's `Stages M & N` section and [`04-research-frontier/open-problems/level-6-frontier-dossiers.md`](../04-research-frontier/open-problems/level-6-frontier-dossiers.md).
