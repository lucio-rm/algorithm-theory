# Level 6 Frontier Research Dossiers (`level-6-frontier-dossiers.md`)

**Stage**: `04 — Research Frontier & PhD Preparation`  
**Difficulty Classification**: **Level 6 — Frontier Research Challenges** (per [`AGENTS.md`](../../AGENTS.md) Rule 8)  
**Execution & Verification Cutoff Date**: November 15, 2026  
**Synchronized With**: [`phd-pathways/level-5-doctoral-thesis-assignments.md`](../phd-pathways/level-5-doctoral-thesis-assignments.md), [`open-problems/README.md`](README.md), [`data/references.json`](../../data/references.json), [`docs/bibliography.md`](../../docs/bibliography.md), and [`research-ledger/ledger.md`](../../research-ledger/ledger.md)

---

## Epistemic Charter & Pedagogical Calibration (Level 6 vs. Level 5)

Under [`AGENTS.md`](../../AGENTS.md) Rule 8:
- **Level 5** prepares doctoral candidates through literature mastery, rigorous proof reconstruction, standard-library baseline replication, and structured research assignments.
- **Level 6** is an internal classification reserved exclusively for **genuine Frontier Research Challenges** involving unresolved scientific questions, structural impossibility barriers, and candidate machinery capable of breaking historical plateaus.

Level 6 dossiers do not promise that an open problem is easily solvable, nor do they conflate approximation bounds with exact results. Every dossier below executes the exhaustive **14-Point Intellectual Specification**:
1. Title & Classification
2. Precise Mathematical Problem Formulation
3. Historical Origin & Foundational Predecessors
4. Known Structural Barriers & Impossibility Results
5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
6. Status Audit & Resolved vs. Open Boundary
7. Theoretical Impact & Structural Consequences
8. Plausible Research Attack Vectors & Candidate Machinery
9. Why Classical & Known Modern Paradigms Fail
10. Concrete Micro-Conjectures & Intermediate Stepping Stones
11. Necessary Advanced Mathematical Machinery & Prerequisites
12. Required Computational Models & Axiomatic Assumptions
13. Verified Bibliographic Anchors (with DOIs/arXiv IDs)
14. Curriculum & Workspace Cross-Links

---

## Authoritative Status Audit Table: Unresolved Frontiers vs. Resolved Breakthroughs (2019–2026)

The following matrix strictly separates unresolved open problems from recently resolved landmark breakthroughs per [`AGENTS.md`](../../AGENTS.md) Rules 4 & 8:

| # | Topic / Conjecture | Epistemic Status | Governing Paradigm / Barrier | Landmark Breakthrough or Definitive Frontier | Primary Literature Reference |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **01** | **Deterministic Input-Sparsity Low-Rank Approximation** | **Unresolved Open Problem** | Subspace Embedding Barrier | Can $(1+\varepsilon)$-SVD be computed deterministically in $O(\text{nnz}(A)) + \text{poly}(k/\varepsilon)$? | Clarkson-Woodruff (STOC 2013), Nelson-Nguyên (FOCS 2013) |
| **02** | **Dynamic Worst-Case Optimal Joins** | **Unresolved Open Problem** | OMv Conjecture ($\Omega(n^{1-o(1)})$ update barrier) | Can general cyclic joins be maintained in sublinear worst-case update time? | Henzinger et al. (STOC 2015), Ngo et al. (J. ACM 2018) |
| **03** | **Kinodynamic Canny-Reif Non-Holonomic Planning** | **Unresolved Open Problem** | PSPACE-completeness & Non-linear BVP | Can optimal non-holonomic trajectories amidst polyhedral obstacles be computed in polynomial time? | Reif (SFCS 1979), Canny et al. (SICOMP 1993), Karaman-Frazzoli (2011) |
| **04** | **Subquadratic Exact Edit Distance & Pangenome Alignment** | **Unresolved Open Problem** | SETH Conditional Lower Bound ($\Omega(n^{2-o(1)})$) | Bypassing quadratic time requires refuting SETH; exact pangenome graph alignment is SETH-hard. | Backurs-Indyk (STOC 2015), Equi et al. (ICALP 2019) |
| **05** | **Adaptive Submodular Maximization vs. Value Oracle** | **Unresolved Open Problem** | Value Oracle Query Complexity | Achieving $(1-1/e)$ in strictly $o(\log n)$ adaptive rounds under general matroid constraints. | Nemhauser et al. (1978), Călinescu et al. (2011), Balkanski-Singer (2018) |
| **06** | **Strongly Polynomial Linear Programming (Smale's 9th)** | **Unresolved Open Problem** | Self-Concordance & Dimension Independence | Does there exist an LP algorithm taking $\text{poly}(m, n)$ arithmetic ops independent of coefficient bit-length? | Khachiyan (1979), Tardos (1986), Smale (1998), Vladu (STOC 2025) |
| **07** | **Matrix Multiplication Exponent $\omega = 2$** | **Unresolved Open Problem** | Laser Method & Border Rank Barriers | Can two $n \times n$ matrices be multiplied in $O(n^{2+o(1)})$ operations? CW tensor laser barrier at $\approx 2.168$. | Strassen (1969), Coppersmith-Winograd (1990), Alman et al. (SODA 2025) |
| **08** | **Eliminating Catalytic Space ($\text{CL} \stackrel{?}{=} \text{L}$)** | **Unresolved Open Problem** | Superposition Register Incompressibility | Can auxiliary catalytic memory be completely eliminated without increasing clean space? | Buhrman et al. (STOC 2014), Cook et al. (STOC 2025) |
| **09** | **Unconditional Lower Bounds for $\text{THR}^{\circ 3}$ ($\text{NP} \not\subseteq \text{TC}^0$)** | **Unresolved Open Problem** | Natural Proofs & CAPP Algorithmics | Separating $\text{NP}$ from depth-3 linear threshold circuits or separating $\text{NP}$ from $\text{TC}^0$. | Razborov-Rudich (1997), Kane-Williams (2016), Chen-Tal-Wang (STOC 2026) |
| **10** | **The Quantum PCP Conjecture** | **Unresolved Open Problem** | No-Cloning & Monogamy of Entanglement | Is estimating ground state energy of local Hamiltonians within $\varepsilon n$ QMA-complete? | Bravyi et al. (2010), Aharonov et al. (2013), Anshu et al. (STOC 2023) |
| **11** | **The Dynamic Optimality Conjecture for Binary Search Trees** | **Unresolved Open Problem** | Wilber Interleave / Funnel Lower Bounds & Arboral Geometry | Are Splay Trees or GreedyBST $O(1)$-competitive with $\mathrm{OPT}(X)$ on all access sequences? | Sleator-Tarjan (J. ACM 1985), Wilber (SICOMP 1989), Demaine et al. (2007, 2009) |
| **12** | **Khot's Unique Games Conjecture & Optimal Inapproximability** | **Unresolved Open Problem** | Perfect-Completeness $(1-\varepsilon)$ vs. Imperfect $2$-to-$2$ Gap & Subexponential SoS | Upgrading $2$-to-$2$ Games completeness from $1/2-\varepsilon$ to $1-\varepsilon$ for 1-to-1 bijections. | Khot (STOC 2002), Khot-Minzer-Safra (FOCS 2018), Dinur et al. (Annals of Math 2023) |
| **13** | **Deterministic Polynomial Identity Testing ($\text{PIT} \in \text{P}$) & Algebraic Circuit Lower Bounds** | **Unresolved Open Problem** | Kabanets-Impagliazzo Lower-Bound Equivalence & GCT Multiplicity Obstructions | Does white-box or black-box PIT admit a deterministic polynomial-time algorithm for general circuits? | Schwartz (J. ACM 1980), Kabanets-Impagliazzo (2004), Limaye et al. (2021), Andrews (2024, 2025) |
| **14** | **Existence of EFX Allocations for General Monotone & Additive Valuations ($n \ge 4$)** | **Unresolved Open Problem** | Non-Monotonicity of Champion Envy Graphs & Zero-Charity Completeness | Does an exact EFX allocation with zero discarded goods always exist for $n \ge 4$ agents? | Caragiannis et al. (2019), Plaut-Roughgarden (2020), Chaudhury et al. (2020), Akrami et al. (2023) |
| **15** | **Asynchronous Byzantine Consensus & DAG-BFT Latency/Communication Barriers** | **Unresolved Open Problem** | FLP Bivalence, Dolev-Reischuk $\Omega(n^2)$ Barrier & Adaptive-Adversary Common Coins | Achieving $3\delta$ good-case latency, $O(1)$ asynchronous rounds, and optimal adaptive communication without trusted setup. | Fischer-Lynch-Paterson (1985), Abraham et al. (PODC 2019), Spiegelman et al. (2022), Babel et al. (2025) |
| **16** | **Super-Polynomial Lower Bounds for $\text{AC}^0[p]$-Frege, $\text{TC}^0$-Frege & Extended Frege** | **Unresolved Open Problem** | Breakdown of Switching Lemmas, Feasible Interpolation Failure & Meta-Complexity | Proving super-polynomial proof-size lower bounds for $\text{AC}^0[p]$-Frege, $\text{TC}^0$-Frege, or Frege on any tautology. | Cook-Reckhow (1979), Haken (1985), Beame et al. (1992), Krajíček (1995), Lu-Santhanam-Tzameret (2025) |
| **17** | **The Statistical-to-Computational Gap & Overlap Gap Property (OGP) Universality** | **Unresolved Open Problem** | Topological Solution Disconnection (Branching-OGP) vs. Non-Stable Algebraic Algorithms | Characterizing when OGP rules out *all* polynomial-time algorithms beyond Lipschitz / low-degree classes. | Gamarnik-Sudan (2017), Gamarnik (PNAS 2021), El Alaoui et al. (2021), Huang-Sellke (CPAM 2025) |
| **18** | **Parameterized Complexity of Optimal E-Graph Extraction, Non-Affine Polyhedral Compilation & Applied Frontiers** | **Unresolved Open Problem** | Cyclic E-Graph Treewidth Hardness, Non-Affine Farkas Breakdown, Worst-Case Graph ANN & Indefinite Helmholtz AMG | Exact FPT DAG extraction on cyclic E-graphs, non-affine polyhedral compilation, sublinear worst-case graph ANN, and wavenumber-independent Helmholtz AMG. | Feautrier (1992), Willsey et al. (POPL 2021), Zhang et al. (PLDI 2023), Indyk-Xu (NeurIPS 2023), Xu-Zikatanov (2017) |
| *R1* | **Almost-Linear Minimum-Cost Flow** | **Landmark Breakthrough (Resolved 2022–2025)** | $\ell_1$-IPM & Dynamic Min-Ratio Cycles | Exact min-cost flow solved in $m^{1+o(1)} \log U \log C$ time, shattering $\Omega(m^{3/2})$ barrier. | Chen et al. (FOCS 2022 [`10.1109/FOCS54457.2022.00064`](https://doi.org/10.1109/FOCS54457.2022.00064) / J. ACM 2025) |
| *R2* | **Deterministic Negative SSSP in Directed Graphs** | **Landmark Breakthrough (Resolved 2026)** | Low-Diameter Decomposition & Path Covers | Solved in $\tilde{O}(m \log(nW))$ deterministic time, eliminating randomized scaling. | Haeupler, Jiang, Saranurak (STOC 2026, `arXiv:2603.01123`) |
| *R3* | **Deterministic Gomory-Hu Cut Trees** | **Landmark Breakthrough (Resolved 2025)** | Deterministic Isolating Cuts & Expanders | All-pairs minimum cuts computed in $m^{1+o(1)}$ deterministic time, breaking randomized barrier. | Abboud, Krauthgamer, Trabelsi (FOCS 2025, `arXiv:2504.08911`) |
| *R4* | **Super-Quadratic Depth-2 Threshold Lower Bounds** | **Landmark Breakthrough (Resolved 2026)** | Algorithmic Method & CAPP for Thresholds | Proved $n^{2.5-\varepsilon}$ lower bound for explicit function in $\text{E}^\text{NP}$ against $\text{THR} \circ \text{THR}$. | Chen, Tal, Wang (STOC 2026, `ECCC TR26-039`) |
| *R5* | **Derandomization of Catalytic Space ($\text{CBPL} = \text{CL}$)** | **Landmark Breakthrough (Resolved 2025)** | Compress-or-Random & Branching Programs | Unconditional proof that catalytic randomized logspace equals deterministic catalytic space. | Cook, Li, Mertz, Pyne (STOC 2025, `ECCC TR24-106`) |
| *R6* | **Deterministic Time in Square-Root Space** | **Landmark Breakthrough (Resolved 2025)** | Block-Respecting Graphs & Tree Evaluation | $\text{TIME}[t(n)] \subseteq \text{SPACE}[\sqrt{t(n) \log t(n)}]$, breaking 48-year HPV 1977 barrier. | Ryan Williams (STOC 2025 [`10.1145/3717823.3718225`](https://doi.org/10.1145/3717823.3718225)) |
| *R7* | **Breaking Dijkstra's Sorting Barrier for Directed SSSP** | **Landmark Breakthrough (Resolved 2025)** | Frontier Relaxation & Hierarchical Buckets | Directed real-weight SSSP computed in $O(m \log^{2/3} n)$ deterministic time. | Duan, Mao, Mao, Shu, Yin (STOC 2025, `arXiv:2411.05590`) |
| *R8* | **Reconfiguration Inapproximability Hypothesis (RIH)** | **Landmark Breakthrough (Resolved 2024)** | Probabilistically Checkable Reconfiguration | Settled PSPACE analogue of the PCP Theorem: Maxmin 3-SAT Reconfig is $(1-\varepsilon)$-hard. | Hirahara, Ohsaka (STOC 2024 [`10.1145/3618260.3649667`](https://doi.org/10.1145/3618260.3649667)) |
| *R9* | **Breaking the $\Omega(\sqrt{n})$ IPM Self-Concordance Barrier** | **Landmark Breakthrough (Resolved 2025)** | Non-Self-Concordant Barriers & M-Matrices | Solved symmetric $M$-matrix LPs in $\tilde{O}(n^{1/3})$ Newton iterations, bypassing 1994 barrier. | Adrian Vladu (STOC 2025, `arXiv:2504.20619`) |
| *R10* | **Sublinear-Space Tree Evaluation** | **Landmark Breakthrough (Resolved 2024)** | Catalytic Register Polynomial State | Solved Tree Evaluation in $O(\log n \log\log n)$ space, disproving 14-year pebbling conjecture. | Cook, Mertz (STOC 2024 [`10.1145/3618260.3649664`](https://doi.org/10.1145/3618260.3649664)) |
| *R11* | **Strongly Polynomial Negative SSSP Beyond $O(mn)$** | **Landmark Breakthrough (Resolved 2024–2026)** | Fractional Hop Reduction & Cycle Bounding | Real-weight directed SSSP in $\tilde{O}(mn^{8/9})$ time, breaking Bellman-Ford 1958 barrier. | Fineman (STOC 2024 [`10.1145/3618260.3649614`](https://doi.org/10.1145/3618260.3649614)); follow-up improvements (`arXiv` preprints 2025–2026) |
| *R12* | **Optimal Non-Reordering Hash Tables** | **Landmark Breakthrough (Resolved 2024)** | Elastic & Funnel Hashing | $O(1)$ amortized probe time with $O(\log \delta^{-1})$ worst-case, disproving Yao's 1985 conjecture. | Farach-Colton, Krapivin, Kuszmaul (FOCS 2024 [`10.1109/FOCS61266.2024.00045`](https://doi.org/10.1109/FOCS61266.2024.00045)) |
| *R13* | **Deterministic Undirected Min-Cut in Near-Linear Time** | **Landmark Breakthrough (Resolved 2024)** | Expander Decompositions & Tree Packing | Undirected weighted minimum cut in $O(m^{1+o(1)})$ deterministic time. | Henzinger, Li, Rao, Wang (SODA 2024 [`10.1137/1.9781611977912.111`](https://doi.org/10.1137/1.9781611977912.111)) |
| *R14* | **Asymptotically Good Quantum LDPC Codes & $c^3$-LTCs** | **Landmark Breakthrough (Resolved 2022)** | Left-Right Cayley Complexes & HDX | Constructed $[[n, \Theta(n), \Theta(n)]]$ stabilizer codes and $c^3$-locally testable codes. | Panteleev-Kalachev (STOC 2022), Leverrier-Zémor (FOCS 2022), Dinur et al. (STOC 2022) |
| *R15* | **Sensitivity Conjecture Proof** | **Landmark Breakthrough (Resolved 2019)** | Signed Hypercube Adjacency & Interlacing | Proved $s(f) \ge \sqrt{\deg(f)}$, resolving 30-year Nisan-Szegedy sensitivity conjecture. | Hao Huang (Annals of Mathematics 2019 [`10.4007/annals.2019.190.3.6`](https://doi.org/10.4007/annals.2019.190.3.6)) |
| *R16* | **The $2$-to-$2$ Games Theorem (Imperfect Completeness)** | **Landmark Breakthrough (Resolved 2018–2023)** | Grassmann Graph Pseudorandom Expansion | Proved $(1/2-\varepsilon, \delta)$ NP-hardness of $2$-to-$2$ Games via zoom-in/zoom-out structure theorem. | Khot, Minzer, Safra (FOCS 2018), Dinur et al. (Annals of Math 2023 [`10.4007/annals.2023.198.1.1`](https://doi.org/10.4007/annals.2023.198.1.1)) |
| *R17* | **Low-Depth Algebraic Circuit Bounds & $\text{VNC}^0$ HSGs** | **Landmark Breakthrough (Resolved 2021–2025)** | Set-Multilinearization & Algebraic Newton Iteration | First superpolynomial constant-depth arithmetic lower bounds and $\text{VNC}^0$-computable hitting sets. | Limaye, Srinivasan, Tavenas (FOCS 2021), Andrews-Wigderson (FOCS 2024), Andrews (CCC 2025) |
| *R18* | **Tight Lipschitz Hardness for Mean-Field Spin Glasses** | **Landmark Breakthrough (Resolved 2021–2025)** | Branching-OGP on Ultrametric Trees & IAMP | Proved no Lipschitz algorithm exceeds the extended Parisi threshold $\mathrm{ALG}$ achieved by IAMP. | El Alaoui, Montanari, Sellke (2021), Huang & Sellke (CPAM 2025 [`10.1002/cpa.22230`](https://doi.org/10.1002/cpa.22230)) |
| *R19* | **Uncertified 3-Round DAG-BFT Consensus Latency** | **Landmark Breakthrough (Resolved 2025)** | Implicit DAG Voting & Certificateless Commit Rules | Eliminated per-vertex DAG availability certificates to reach the tight 3-message-delay commit bound. | Babel, Chursin, Danezis, Kichidis, Kokoris-Kogias, Koshy, Sonnino, Tian (EuroSys 2025, `arXiv:2310.14821`) |

---

<a id="dossier-1-deterministic-input-sparsity-low-rank-matrix-approximation"></a>
## Dossier 1: Deterministic Input-Sparsity Low-Rank Matrix Approximation

### 1. Title & Classification
- **Formal Title**: Deterministic $(1 + \varepsilon)$-Relative-Error Truncated Singular Value Decomposition in Input-Sparsity Time.
- **Classification**: Frontier Research Challenge (Level 6). Primary Branch: [`Branch 15 — Randomized Numerical Linear Algebra (RandNLA)`](../../03-beyond-tda/branches/15-randomized-numerical-linear-algebra/README.md) & [`02.08 Streaming Algorithms`](../../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md).

### 2. Precise Mathematical Problem Formulation
Given an arbitrary matrix $A \in \mathbb{R}^{m \times n}$ with $\text{nnz}(A)$ nonzero entries, target rank $k \in [\min(m, n)]$, and error parameter $\varepsilon \in (0, 1/2)$, compute factor matrices $U \in \mathbb{R}^{m \times k}$ and $V \in \mathbb{R}^{n \times k}$ deterministically such that:
$$\|A - U V^\top\|_F \le (1 + \varepsilon) \|A - A_k\|_F,$$
where $A_k = \arg\min_{\text{rank}(X) \le k} \|A - X\|_F$ is the optimal Eckart-Young rank-$k$ truncated SVD, in deterministic runtime:
$$T(m, n, k, \varepsilon) = O(\text{nnz}(A)) + \text{poly}(k, \varepsilon^{-1}, \log(\min(m, n))).$$

### 3. Historical Origin & Foundational Predecessors
- Classical exact truncated SVD requires $O(m n \min(m, n))$ dense operations via Golub-Reinsch bidiagonalization.
- Krylov subspace iterations (Lanczos, Arnoldi) require $O(\text{nnz}(A) \cdot k \cdot \text{gap}^{-1})$ operations, which degrade catastrophically on singular spectrum clusters.
- Randomized breakthrough: Clarkson & Woodruff (`[clarkson2013low]`, STOC 2013) proved that randomized CountSketch transforms yield an oblivious subspace embedding (OSE) running in $O(\text{nnz}(A)) + \tilde{O}(k^3 / \varepsilon^4)$ time with constant success probability.
- Sparser embeddings: Nelson & Nguyên (`[nelson2013osnap]`, FOCS 2013) introduced OSNAP, achieving $s = O(\varepsilon^{-1} \log(k/\delta))$ nonzeros per column.
- Trace inequalities: Cohen (`[cohen2016nearly]`, SODA 2016) tightened OSE row dimensions via matrix exponential inequalities.

### 4. Known Structural Barriers & Impossibility Results
1. **The Oblivious Subspace Embedding Impossibility**: Any deterministic linear map $S \in \mathbb{R}^{r \times m}$ that preserves the $\ell_2$ norm of all vectors in a $k$-dimensional subspace up to $(1 \pm \varepsilon)$ must satisfy $r \ge \Omega(k / \varepsilon^2)$. If $S$ is oblivious to $A$, there exists an adversarial subspace $W \subset \ker(S)$ unless $r = \Omega(m)$. Hence, deterministic input-sparsity sketching cannot rely on oblivious linear sketches.
2. **The Potential Evaluation Bottleneck**: Classical derandomization paradigms (the Method of Conditional Expectations or pessimistic estimators) require evaluating the conditional potential function:
   $$\Phi(S) = \text{Tr}\left(\exp\left(\lambda (U^\top S^\top S U - I_k)\right)\right).$$
   Evaluating $\Phi(S)$ requires explicit orthonormal bases $U$, which takes $\Omega(\text{nnz}(A) \cdot k)$ or dense matrix operations to extract, immediately blowing past input-sparsity time.
3. **The Frequent Directions Limitation**: Deterministic streaming methods like Frequent Directions (`[ghashami2016frequent]`, SICOMP 2016) achieve covariance-error bounds $\|A^\top A - B^\top B\|_2 \le \varepsilon \|A\|_F^2$ in $O(n \cdot \text{nnz}(A) / \varepsilon)$ time, but cannot deliver relative-error $(1+\varepsilon)$ Frobenius norm guarantees in $O(\text{nnz}(A)) + \text{poly}(k/\varepsilon)$ time.

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **Randomized Upper Bound**: $O(\text{nnz}(A)) + \tilde{O}(k / \varepsilon + k^2 / \varepsilon^2)$ randomized arithmetic operations (`[clarkson2013low]`, `[cohen2016nearly]`).
- **Deterministic Dense Bound**: $O(mn k)$ via randomized-to-deterministic rank-revealing QR factorizations (Gu & Eisenstat 1996).
- **Deterministic Sparse State-of-the-Art**: $O(\text{nnz}(A) \cdot k) + \text{poly}(k, \varepsilon^{-1})$ via deterministic power iteration with Chebyshev polynomial filtering.
- **Unresolved Frontier**: Closing the $k$-factor gap between $O(\text{nnz}(A) \cdot k)$ and $O(\text{nnz}(A))$ deterministically.

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: Randomized input-sparsity low-rank approximation is completely solved (`[clarkson2013low]`, `[woodruff2014sketching]`). Deterministic additive-error covariance sketching is solved (`[ghashami2016frequent]`).
- **Strictly Open**: Whether $(1+\varepsilon)$-relative-error rank-$k$ approximation can be computed in strictly $O(\text{nnz}(A)) + \text{poly}(k, \varepsilon^{-1})$ deterministic time.

### 7. Theoretical Impact & Structural Consequences
A positive resolution would establish the first deterministic algorithmic bridge between combinatorial graph algorithms (which achieve input-sparsity via BFS/DFS) and numerical linear algebra, eliminating random oracle requirements in high-assurance numerical certification, embedded avionics, and cryptographic lattice reduction.

### 8. Plausible Research Attack Vectors & Candidate Machinery
1. **Derandomized Expander Walks over Hypergraphs**: Construct a deterministic pseudorandom generator (PRG) that fools polynomial threshold functions of sparse matrix products, seeded by deterministic degree-sequence invariants of $A$.
2. **Adaptive Greedy Leverage Score Sampling**: Compute coarse row and column $\ell_1$-norm marginals in $O(\text{nnz}(A))$ time, using deterministic priority de-clustering to approximate statistical leverage scores without explicit projection.
3. **Recursive Bipartitioning via Spectral Hypergraph Cut Fill-In**: Decompose $A$ into hierarchical block-diagonal components using almost-linear deterministic expander decompositions (Henzinger et al. SODA 2024), computing independent low-rank sketches per cluster.

### 9. Why Classical & Known Modern Paradigms Fail
- *Johnson-Lindenstrauss*: Inherently distributional; deterministic isometric embeddings require exponential dimension.
- *Kaczmarz & Coordinate Descent*: Convergence depends on condition number $\kappa(A)$, which can be arbitrarily large.
- *Pebbling & Register Traversal*: Low-rank approximation requires global metric alignment that cannot be computed from isolated local register walks.

### 10. Concrete Micro-Conjectures & Intermediate Stepping Stones
- **Micro-Conjecture 1.1**: For matrices with entries in $\{0, 1\}$, a deterministic $(1+\varepsilon)$-relative-error rank-1 approximation can be computed in $O(\text{nnz}(A) + \varepsilon^{-2})$ time.
- **Micro-Conjecture 1.2**: There exists a deterministic algorithm that outputs an orthonormal matrix $Q \in \mathbb{R}^{m \times O(k/\varepsilon)}$ satisfying $\|A - Q Q^\top A\|_F \le (1+\varepsilon)\|A - A_k\|_F$ in time $O(\text{nnz}(A) \log k) + \text{poly}(k/\varepsilon)$.

### 11. Necessary Advanced Mathematical Machinery & Prerequisites
Matrix concentration inequalities, Lieb's Concavity Theorem, spectral graph sparsification (Batson-Spielman-Srivastava 2012), derandomization via bounded-independence hash families, and low-degree polynomial approximations.

### 12. Required Computational Models & Axiomatic Assumptions
Real RAM model with unit-cost standard arithmetic operations $(+, -, \times, /)$ or Word RAM with $w = \Theta(\log(mn \|A\|_{\max}))$.

### 13. Verified Bibliographic Anchors
- `[clarkson2013low]`: Clarkson & Woodruff (STOC 2013), DOI: [`10.1145/2488608.2488620`](https://doi.org/10.1145/2488608.2488620).
- `[nelson2013osnap]`: Nelson & Nguyên (FOCS 2013), DOI: [`10.1109/FOCS.2013.21`](https://doi.org/10.1109/FOCS.2013.21).
- `[cohen2016nearly]`: Cohen (SODA 2016), DOI: [`10.1137/1.9781611974331.ch21`](https://doi.org/10.1137/1.9781611974331.ch21).
- `[ghashami2016frequent]`: Ghashami et al. (SICOMP 2016), DOI: [`10.1137/15M1009718`](https://doi.org/10.1137/15M1009718).

### 14. Curriculum & Workspace Cross-Links
- Level 5 Assignment: [`level-5-doctoral-thesis-assignments.md#assignment-1`](../phd-pathways/level-5-doctoral-thesis-assignments.md#assignment-1).
- Stage 03 Branch: [`03-beyond-tda/branches/15-randomized-numerical-linear-algebra/`](../../03-beyond-tda/branches/15-randomized-numerical-linear-algebra/README.md).
- Capstone Project: [`workspace/projects/07-randnla-sketch-engine/`](../../workspace/projects/07-randnla-sketch-engine/README.md).

---

<a id="dossier-2-dynamic-worst-case-optimal-joins-vs-the-omv-conjecture"></a>
## Dossier 2: Dynamic Worst-Case Optimal Joins vs. the OMv Conjecture

### 1. Title & Classification
- **Formal Title**: Dynamic Relational Join Maintenance Under Fractional Hypergraph Width vs. the Online Matrix-Vector Multiplication Barrier.
- **Classification**: Frontier Research Challenge (Level 6). Primary Branch: [`Branch 16 — Database Theory & Worst-Case Optimal Joins`](../../03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/README.md) & [`02.11 Fine-Grained Complexity`](../../02-advanced-tda/fine-grained-complexity/README.md).

### 2. Precise Mathematical Problem Formulation
Let $Q$ be a full conjunctive query over relational schema $\mathcal{D} = (R_1, \dots, R_m)$ with hypergraph $\mathcal{H} = (V, \mathcal{E})$ and database size $N = \sum_{e \in \mathcal{E}} |R_e|$. Maintain the exact output $Q(\mathcal{D})$ or count $|Q(\mathcal{D})|$ under a continuous stream of single-tuple insertions and deletions $\Delta R_e = \{ \pm t \}$.
Does there exist a dynamic join algorithm supporting single-tuple updates in worst-case time:
$$t_{\text{update}} = O(N^{\rho^*(\mathcal{H}) - 1 - \delta}) \quad \text{for some constant } \delta > 0,$$
where $\rho^*(\mathcal{H})$ is the fractional edge cover number of $\mathcal{H}$, or does the OMv Conjecture unconditionally forbid $t_{\text{update}} \le O(N^{1/2 - \varepsilon})$ for cyclic queries?

### 3. Historical Origin & Foundational Predecessors
- The AGM Bound: Atserias, Grohe, and Marx (`[atserias2013size]`, FOCS 2008 / JACM 2013) proved that the maximum result size of a conjunctive query is bounded by $|Q(\mathcal{D})| \le \prod_{e \in \mathcal{E}} |R_e|^{x_e^*}$, where $x^*$ is the optimal fractional edge cover.
- Static Optimality: Ngo, Porat, Ré, and Rudra (`[ngo2018worst]`, PODS 2012 / JACM 2018) and Veldhuizen (`[veldhuizen2014leapfrog]`, 2014) designed Leapfrog Triejoin, evaluating any static join in time $O(|\mathcal{H}| + N^{\rho^*(\mathcal{H})})$.
- Dynamic Hardness: Henzinger, Krinninger, Nanongkai, and Saranurak (`[henzinger2015unifying]`, STOC 2015) formulated the Online Matrix-Vector Multiplication (OMv) conjecture, showing that dynamic triangle enumeration requires $\Omega(N^{1-o(1)})$ amortized time per edge insertion.

### 4. Known Structural Barriers & Impossibility Results
1. **The OMv Barrier for Triangle Joins**: Triangle query $Q_\triangle = R(A, B) \bowtie S(B, C) \bowtie T(C, A)$ has $\rho^* = 3/2$ and AGM bound $N^{3/2}$. Under OMv, any algorithm that detects whether $Q_\triangle \ne \emptyset$ dynamically requires $\Omega(n^{1-o(1)})$ update time or query time, ruling out worst-case $O(N^{1/2 - \varepsilon})$ per update.
2. **The Amortized vs. Worst-Case Chasm**: Factorized databases (Olteanu & Závodný `[olteanu2015size]`, 2015) and dynamic D-representations achieve $O(1)$ or $O(N^{\text{fhtw}-1})$ amortized update time for hierarchical queries, but a single adversarial deletion can force $\Omega(N)$ tuple materializations in the worst case.
3. **The Yannakakis Tree Decomposition Barrier**: While acyclic queries admit linear-time static evaluation via Yannakakis (1981), dynamic acyclic joins with projections require $\Omega(N^{1/2})$ per update under 3SUM or OMv.

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **Static Upper Bound**: $O(N^{\rho^*(\mathcal{H})})$ exact worst-case optimal runtime (`[ngo2018worst]`, `[veldhuizen2014leapfrog]`).
- **Dynamic Amortized Upper Bound**: $O(N^{\text{fhtw}-1})$ amortized time per update for bounded fractional hypertree width decompositions (`[abokhamis2016faq]`).
- **Dynamic Worst-Case Lower Bound**: $\Omega(N^{1/2 - o(1)})$ per update under the OMv conjecture for triangle detection (`[henzinger2015unifying]`).
- **Unresolved Gap**: Can dynamic worst-case optimal joins achieve worst-case per-update time matching the amortized bound $O(N^{\rho^* - 1})$ without triggering OMv violations?

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: Static worst-case optimal joins are completely resolved (`[ngo2018worst]`). Conditional lower bounds for dynamic matrix-vector and dynamic triangle queries are established (`[henzinger2015unifying]`).
- **Strictly Open**: Deriving worst-case (non-amortized) dynamic join maintenance algorithms that match the fractional hypertree width bound for arbitrary cyclic schemas.

### 7. Theoretical Impact & Structural Consequences
Resolving this tension will determine the architectural limits of real-time transactional stream-processing engines (Flink, DuckDB, Materialize), governing whether modern streaming databases can maintain real-time joins without unbounded memory spikes or lag degradation.

### 8. Plausible Research Attack Vectors & Candidate Machinery
1. **Adaptive Trie De-amortization via Lazy Tiering**: Implement multi-scale leapfrog iterators with persistent balanced search trees (AVL/treap indexes) where structural splits are delayed across $O(N^\alpha)$ steps.
2. **Sublinear Maintenance via Approximate Marginal Sketches**: Instead of exact relation materialization, maintain linear sketch projections (Count-Min, AMS sketches) of the hyperedge intersections, querying join counts in sub-linear time.
3. **Hypergraph Expander Decompositions**: Partition relational hypergraphs into high-conductance cores and tree-like fringes, applying exact dynamic WCOJ on the fringes while maintaining the cores via randomized incremental solvers.

### 9. Why Classical & Known Modern Paradigms Fail
- *Classical RDBMS Binary Joins*: System-R dynamic programming produces intermediate cartesian products of size $\Theta(N^2) \gg N^{3/2}$, causing catastrophic buffer overflow.
- *Standard Delta Rules*: Incremental view maintenance (IVM) computes $\Delta Q = \Delta R \bowtie S \bowtie T$, which can produce $\Theta(N)$ results for a single inserted tuple.

### 10. Concrete Micro-Conjectures & Intermediate Stepping Stones
- **Micro-Conjecture 2.1**: For $4$-cycle queries $Q_{C_4} = R(A, B) \bowtie S(B, C) \bowtie T(C, D) \bowtie U(D, A)$, dynamic maintenance with worst-case update time $O(N^{1/2})$ is achievable without violating OMv.
- **Micro-Conjecture 2.2**: Triangle count $|Q_\triangle|$ can be maintained dynamically in worst-case update time $O(N^{1/2})$ if all vertex degrees are bounded by $O(N^{1/2})$.

### 11. Necessary Advanced Mathematical Machinery & Prerequisites
Hypergraph transversal theory, fractional edge covers, linear programming duality, treewidth, hypertree width, fine-grained reductions, and incremental view maintenance algebra.

### 12. Required Computational Models & Axiomatic Assumptions
Word RAM with $w = \Theta(\log N)$, standard hash table access in $O(1)$ expected time, and the Online Matrix-Vector Multiplication (OMv) hypothesis.

### 13. Verified Bibliographic Anchors
- `[atserias2013size]`: Atserias, Grohe, Marx (SICOMP 2013), DOI: [`10.1137/110859440`](https://doi.org/10.1137/110859440).
- `[ngo2018worst]`: Ngo et al. (J. ACM 2018), DOI: [`10.1145/3180143`](https://doi.org/10.1145/3180143).
- `[henzinger2015unifying]`: Henzinger et al. (STOC 2015), DOI: [`10.1145/2746539.2746609`](https://doi.org/10.1145/2746539.2746609).
- `[veldhuizen2014leapfrog]`: Veldhuizen (ICDT 2014), arXiv: [`1210.0481`](https://arxiv.org/abs/1210.0481).

### 14. Curriculum & Workspace Cross-Links
- Level 5 Assignment: [`level-5-doctoral-thesis-assignments.md#assignment-2`](../phd-pathways/level-5-doctoral-thesis-assignments.md#assignment-2).
- Stage 03 Branch: [`03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/`](../../03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/README.md).
- Capstone Project: [`workspace/projects/08-wcoj-triangle-query-engine/`](../../workspace/projects/08-wcoj-triangle-query-engine/README.md).

---

<a id="dossier-3-kinodynamic-canny-reif-polytope-barrier-and-optimal-non-holonomic-planning"></a>
## Dossier 3: Kinodynamic Canny-Reif Polytope Barrier and Optimal Non-Holonomic Planning

### 1. Title & Classification
- **Formal Title**: Complexity of Optimal Non-Holonomic Motion Planning in Polytopic Configuration Spaces vs. the Canny-Reif Intractability Barrier.
- **Classification**: Frontier Research Challenge (Level 6). Primary Branch: [`Branch 17 — Algorithmic Robotics & Motion Planning`](../../03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/README.md) & [`01.07 Reductions & Complexity`](../../01-core-tda/reductions-and-complexity/README.md).

### 2. Precise Mathematical Problem Formulation
Let $\mathcal{C} \subset \mathbb{R}^d$ be a configuration space with polyhedral obstacles $\mathcal{C}_{\text{obs}} = \bigcup_{i=1}^m P_i$. Consider a dynamical control system governed by:
$$\dot{q}(t) = f(q(t), u(t)), \quad q(0) = q_{\text{start}}, \quad q(T) \in \mathcal{Q}_{\text{goal}}, \quad u(t) \in \mathcal{U} \subset \mathbb{R}^m,$$
subject to non-holonomic velocity constraints $\omega_i(q) \cdot \dot{q} = 0$ ($i \in [k]$) and bounded dynamic acceleration $\|\ddot{q}(t)\| \le a_{\max}$.
Determine whether an exact, time-optimal trajectory minimizing $J(u) = \int_0^T 1 \, dt$ can be computed in time polynomial in the geometric complexity $(m, d)$ and logarithmic in precision $\log(1/\varepsilon)$, or prove that finding a $(1+\varepsilon)$-approximation is PSPACE-complete even in dimension $d = 3$.

### 3. Historical Origin & Foundational Predecessors
- PSPACE-Hardness of the Mover's Problem: John H. Reif (`[reif1979complexity]`, SFCS 1979) proved that classical collision-free motion planning of an articulated linkage amidst 3D polyhedral obstacles is PSPACE-hard.
- Kinodynamic Hardness: Canny, Donald, Reif, and Xavier (`[canny1987new]`, FOCS 1988 / SICOMP 1993) proved that time-optimal kinodynamic planning in 3D is NP-hard, developing the first polynomial-time $\varepsilon$-approximation algorithm via configuration-time grids.
- Sampling-Based Revolution: Karaman & Frazzoli (`[karaman2011sampling]`, IJRR 2011) formulated $\text{RRT}^*$ and $\text{PRM}^*$, proving asymptotic optimality almost surely for holonomic systems: $\lim_{n \to \infty} \Pr[c(\sigma_n) \le (1+\varepsilon) c(\sigma^*)] = 1$.
- Non-Holonomic Asymptotics: Janson et al. (`[janson2015fast]`, IJRR 2015) designed FMT*, and Kleinbort et al. (`[kleinbort2019probabilistic]`, IEEE L-RA 2019) analyzed probabilistic completeness under differential constraints.

### 4. Known Structural Barriers & Impossibility Results
1. **The Two-Point Boundary Value Problem (BVP) Wall**: For non-holonomic systems (e.g. Dubins car, car with trailers, quadrotors), computing the geodesic connecting two states $q_1, q_2 \in \mathcal{C}$ without obstacles requires solving an optimal control problem with non-linear differential equations. In the presence of polyhedral obstacles, Pontryagin's Minimum Principle produces piecewise-analytic trajectories whose switching surfaces generate exponential algebraic complexity.
2. **The Metric Non-Euclidean Distortion Barrier**: The sub-Riemannian Carnot-Carathéodory distance $d_{\text{CC}}(q_1, q_2)$ defined by non-holonomic vector fields satisfies non-isotropic scaling (e.g. Ball-Box Theorem where displacements orthogonal to allowed velocities scale as $\varepsilon^2$ or $\varepsilon^3$). Standard $k$-d trees and Euclidean nearest-neighbor search fail to identify true dynamic neighbors.
3. **The Discrete Labeled Roadmap Barrier**: Constructing an exact semi-algebraic cylindrical algebraic decomposition (Collins 1975, Canny 1988) takes $O(m^{2^{O(d)}})$ time, which is computationally intractable for $d \ge 4$.

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **Holonomic Asymptotically Optimal Sampling**: $\text{RRT}^*$ and $\text{FMT}^*$ converge to optimal cost with connection radius $r(n) = \gamma (\log n / n)^{1/d}$ in $\tilde{O}(n \log n)$ time (`[karaman2011sampling]`, `[janson2015fast]`).
- **Kinodynamic Heuristic Sampling**: Kinodynamic $\text{RRT}^*$ (Webb & van den Berg 2013) using linearized LQR steering computes asymptotic approximations, but convergence rates depend exponentially on system eigenvalues.
- **Unresolved Complexity Gap**: Whether kinodynamic trajectory optimization in fixed dimension $d=3$ amidst polyhedral obstacles admits a Fully Polynomial Time Approximation Scheme (FPTAS).

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: PSPACE-hardness of general holonomic motion planning (`[reif1979complexity]`). Asymptotic optimality of sampling-based planners for holonomic and linear-kinodynamic systems (`[karaman2011sampling]`).
- **Strictly Open**: Complexity of exact time-optimal steering under non-holonomic constraints with obstacles; existence of an FPTAS for 3D kinodynamic planning with bounded acceleration.

### 7. Theoretical Impact & Structural Consequences
Resolving this problem closes the fundamental gap between computational geometry (exact obstacle avoidance) and control theory (differential dynamics), directly governing autonomous robotic navigation, orbital rendezvous, and surgical robotics.

### 8. Plausible Research Attack Vectors & Candidate Machinery
1. **Sub-Riemannian Nilpotent Lie Algebra Approximations**: Approximate non-holonomic control systems by their nilpotent Lie bracket truncations (Bellaïche 1996), solving local BVPs in closed algebraic form.
2. **Sum-of-Squares (SoS) Convex Barrier Certificates**: Formulate collision avoidance as non-negative polynomials over semi-algebraic obstacle sets, solving optimal control via the Lasserre hierarchy.
3. **Reachability Funnel Composition**: Pre-compute invariant Lyapunov funnels off-line and compose them via discrete automaton graph search, achieving deterministic bounded sub-optimality.

### 9. Why Classical & Known Modern Paradigms Fail
- *Classical Dijkstra / $A^*$:* Requires a finite discrete graph; configuration spaces are continuous and uncountably infinite.
- *Potential Fields:* Suffer from local minima traps with probability 1 in non-convex obstacle environments.
- *Standard PRM:* Connects samples with straight lines, which violate non-holonomic differential constraints $\omega_i(q) \cdot \dot{q} = 0$.

### 10. Concrete Micro-Conjectures & Intermediate Stepping Stones
- **Micro-Conjecture 3.1**: Time-optimal planning for a point mass with bounded velocity and acceleration in a 2D plane amidst $m$ convex polygonal obstacles admits a $(1+\varepsilon)$-approximation in $O(m \varepsilon^{-2} \log(1/\varepsilon))$ time.
- **Micro-Conjecture 3.2**: For Dubins car dynamics with minimum turning radius $\rho > 0$, testing whether there exists a collision-free path of length $\le L$ in 2D polyhedral environments is NP-complete.

### 11. Necessary Advanced Mathematical Machinery & Prerequisites
Differential geometry, sub-Riemannian geometry, Lie groups and Lie algebras, Pontryagin's Minimum Principle, semi-algebraic sets, and sampling measure theory.

### 12. Required Computational Models & Axiomatic Assumptions
Real RAM with trigonometric and square-root operations; configuration obstacles given as finite collections of linear inequalities $A x \le b$.

### 13. Verified Bibliographic Anchors
- `[reif1979complexity]`: Reif (SFCS 1979), DOI: [`10.1109/SFCS.1979.10`](https://doi.org/10.1109/SFCS.1979.10).
- `[canny1987new]`: Canny (FOCS 1987), DOI: [`10.1109/SFCS.1987.42`](https://doi.org/10.1109/SFCS.1987.42).
- `[karaman2011sampling]`: Karaman & Frazzoli (IJRR 2011), DOI: [`10.1177/0278364911406761`](https://doi.org/10.1177/0278364911406761).
- `[janson2015fast]`: Janson et al. (IJRR 2015), DOI: [`10.1177/0278364915577958`](https://doi.org/10.1177/0278364915577958).

### 14. Curriculum & Workspace Cross-Links
- Level 5 Assignment: [`level-5-doctoral-thesis-assignments.md#assignment-3`](../phd-pathways/level-5-doctoral-thesis-assignments.md#assignment-3).
- Stage 03 Branch: [`03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/`](../../03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/README.md).

---

<a id="dossier-4-subquadratic-exact-edit-distance-and-pangenome-alignment-vs-seth"></a>
## Dossier 4: Subquadratic Exact Edit Distance and Pangenome Alignment vs. SETH

### 1. Title & Classification
- **Formal Title**: Subquadratic Exact Sequence Edit Distance and Pangenome Variation Graph Alignment vs. the Strong Exponential Time Hypothesis.
- **Classification**: Frontier Research Challenge (Level 6). Primary Branch: [`Branch 18 — Computational Biology & Genomics`](../../03-beyond-tda/branches/18-computational-biology-and-genomics/README.md) & [`02.11 Fine-Grained Complexity`](../../02-advanced-tda/fine-grained-complexity/README.md).

### 2. Precise Mathematical Problem Formulation
Given two strings $x, y \in \Sigma^n$ over a finite alphabet $\Sigma$, the unit-cost **Edit Distance** (Levenshtein distance) $\text{ED}(x, y)$ is the minimum number of character insertions, deletions, and substitutions required to transform $x$ into $y$.
For sequence-to-graph alignment, given a directed acyclic variation graph $G = (V, E)$ labeled with sequence characters and a query string $s \in \Sigma^m$, compute the minimum edit distance between $s$ and any path in $G$.
Can exact edit distance $\text{ED}(x, y)$ or exact sequence-to-graph alignment be computed in $O(n^{2-\varepsilon})$ time for any constant $\varepsilon > 0$?

### 3. Historical Origin & Foundational Predecessors
- Classical Dynamic Programming: Needleman & Wunsch (1970) and Wagner & Fischer (1974) provided the classical $O(n^2)$ dynamic programming algorithm.
- Four Russians Speedup: Masek & Paterson (1980) achieved $O(n^2 / \log^2 n)$ for constant alphabets using lookup tables.
- The SETH Hardness Breakthrough: Arturs Backurs and Piotr Indyk (`[backurs2015edit]`, STOC 2015) proved that an $O(n^{2-\varepsilon})$ algorithm for edit distance would refute the Strong Exponential Time Hypothesis (SETH), which posits that $k$-SAT cannot be solved in $(2 - \delta)^n$ time for all $k$.
- Sequence-to-Graph Hardness: Equi, Grossi, Mäkinen, and Tomescu (`[equi2019complexity]`, ICALP 2019) proved that sequence-to-graph alignment requires quadratic time under SETH even on planar directed acyclic graphs of maximum degree 2.

### 4. Known Structural Barriers & Impossibility Results
1. **The SETH Orthogonal Vectors Reduction**: Backurs & Indyk reduced the Orthogonal Vectors (OV) problem—given two sets $A, B \subseteq \{0, 1\}^d$ of size $N$ with $d = \omega(\log N)$, decide if there exist $u \in A, v \in B$ with $\langle u, v \rangle = 0$—to edit distance on strings of length $n = N \cdot d$. Since OV requires $N^{2-o(1)}$ time under SETH, edit distance requires $n^{2-o(1)}$ time.
2. **The Constant-Factor Approximation Barrier**: Abboud, Backurs, and Vassilevska Williams (FOCS 2015) proved that computing any $(1+\varepsilon)$-approximation for edit distance in subquadratic time also refutes SETH or requires breaking circuit lower bound barriers.
3. **The Pangenome Graph Topology Barrier**: Sequence alignment to compressed de Bruijn graphs or variation graphs cannot bypass quadratic time by graph index compression because string paths encode arbitrary boolean formula evaluations.

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **Exact Linear Time for Small Distance**: $O(n + k^2)$ via Landau-Vishkin (1989), where $k = \text{ED}(x, y)$.
- **Subquadratic Approximations**: Andoni, Krauthgamer, and Onak (FOCS 2018) gave a $(\log n)^{O(1/\varepsilon)}$ approximation in $O(n^{1+\varepsilon})$ time.
- **Quantum Speedup**: $O(n^{1.5})$ quantum time using Grover search over diagonal blocks.
- **Unresolved Frontier**: Bypassing the $n^2$ barrier under weaker conjectures, or proving whether exact edit distance requires $n^2$ on average-case random strings (Brakensiek & Rubinstein STOC 2020).

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: Conditional impossibility of subquadratic exact edit distance under SETH (`[backurs2015edit]`). Hardness of exact sequence-to-graph alignment (`[equi2019complexity]`).
- **Strictly Open**: Refuting SETH via subquadratic edit distance, or establishing unconditional circuit lower bounds implied by subquadratic algorithms; determining the exact approximation ratio achievable in truly subquadratic $O(n^{1.99})$ time.

### 7. Theoretical Impact & Structural Consequences
A subquadratic exact algorithm would simultaneously dismantle SETH, provide $2^{(1-\delta)n}$ algorithms for CNF-SAT, and revolutionize computational genomics by accelerating pangenomic read-mapping across hundreds of mammalian genomes.

### 8. Plausible Research Attack Vectors & Candidate Machinery
1. **Pangenome Run-Length Compressed Indexing ($r$-index)**: Deploy Gagie, Navarro, and Prezza's (`[gagie2020fully]`, JCSS 2020) $r$-index to collapse repetitive variation graphs into $O(r)$ runs, performing banded alignment solely across non-identical variant bubbles.
2. **Metric Embedding into $\ell_1$ via Low-Stretch Tree Partitions**: Embed edit distance into normed vector spaces, computing approximate alignments via randomized nearest neighbor search.
3. **Smoothed Analysis of Sequence Divergence**: Analyze string alignment under random evolutionary mutation channels (Jukes-Cantor, Kimura models) to prove subquadratic runtime with high probability over biological distributions.

### 9. Why Classical & Known Modern Paradigms Fail
- *Standard Dynamic Programming*: Fills an $n \times n$ matrix whose entries have non-trivial global dependencies; no sub-block can be skipped in the worst case.
- *Fast Fourier Transform (FFT)*: Solves exact string matching with wildcards in $O(n \log n)$ time, but cannot handle dynamic coordinate insertions and deletions.

### 10. Concrete Micro-Conjectures & Intermediate Stepping Stones
- **Micro-Conjecture 4.1**: There exists an algorithm that computes exact edit distance between two strings of length $n$ in $O(n^{1.99})$ time if the alphabet size is $|\Sigma| = 2$ and the strings are drawn uniformly at random.
- **Micro-Conjecture 4.2**: Sequence-to-graph alignment on variation graphs with treewidth $\text{tw}(G) \le k$ can be solved in $O(n \cdot m \cdot k / \log n)$ time.

### 11. Necessary Advanced Mathematical Machinery & Prerequisites
Fine-grained complexity reductions, SETH, Orthogonal Vectors hypothesis, Burrows-Wheeler Transform, run-length compressed suffix trees ($r$-index), and metric distortion embeddings.

### 12. Required Computational Models & Axiomatic Assumptions
Word RAM with standard $w = \Theta(\log n)$ bit-parallel operations; Strong Exponential Time Hypothesis (SETH).

### 13. Verified Bibliographic Anchors
- `[backurs2015edit]`: Backurs & Indyk (STOC 2015), DOI: [`10.1145/2746539.2746612`](https://doi.org/10.1145/2746539.2746612).
- `[equi2019complexity]`: Equi et al. (ICALP 2019), DOI: [`10.4230/LIPIcs.ICALP.2019.55`](https://doi.org/10.4230/LIPIcs.ICALP.2019.55).
- `[gagie2020fully]`: Gagie et al. (J. ACM 2020), DOI: [`10.1145/3375890`](https://doi.org/10.1145/3375890).
- `[ferragina2000opportunistic]`: Ferragina & Manzini (FOCS 2000), DOI: [`10.1109/SFCS.2000.892127`](https://doi.org/10.1109/SFCS.2000.892127).

### 14. Curriculum & Workspace Cross-Links
- Level 5 Assignment: [`level-5-doctoral-thesis-assignments.md#assignment-4`](../phd-pathways/level-5-doctoral-thesis-assignments.md#assignment-4).
- Stage 03 Branch: [`03-beyond-tda/branches/18-computational-biology-and-genomics/`](../../03-beyond-tda/branches/18-computational-biology-and-genomics/README.md).
- Stage 02 Core: [`02-advanced-tda/fine-grained-complexity/`](../../02-advanced-tda/fine-grained-complexity/README.md).

---

<a id="dossier-5-adaptive-submodular-maximization-vs-value-oracle-barrier"></a>
## Dossier 5: Adaptive Submodular Maximization vs. Value Oracle Barrier

### 1. Title & Classification
- **Formal Title**: Parallel Round Complexity of Submodular Function Maximization Under Matroid Constraints in the Value Oracle Model.
- **Classification**: Frontier Research Challenge (Level 6). Primary Branch: [`Branch 19 — Operations Research & Combinatorial Optimization`](../../03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/README.md) & [`02.01 Matroid & Submodular Optimization`](../../02-advanced-tda/matroid-and-submodular-optimization/README.md).

### 2. Precise Mathematical Problem Formulation
Let $V$ be a ground set of $n$ elements and $f: 2^V \to \mathbb{R}_{\ge 0}$ a non-negative, monotone submodular function ($f(A \cup \{e\}) - f(A) \ge f(B \cup \{e\}) - f(B)$ for all $A \subseteq B$). Access to $f$ is provided exclusively via a black-box **Value Oracle** returning $f(S)$ for queried $S \subseteq V$.
In an **$r$-round adaptive algorithm**, the algorithm makes parallel batches of value queries, where all queries in round $i$ are chosen based on responses from rounds $1, \dots, i-1$.
Can an algorithm achieve an optimal $(1 - 1/e - \varepsilon)$-approximation for maximizing $f(S)$ subject to a matroid constraint $\mathcal{M} = (V, \mathcal{I})$ in strictly $O(1)$ or $o(\log n)$ adaptive rounds using $\text{poly}(n)$ total queries?

### 3. Historical Origin & Foundational Predecessors
- Seminal Greedy Bound: Nemhauser, Wolsey, and Fisher (`[nemhauser1978analysis]`, 1978) proved that sequential greedy achieves a $(1 - 1/e)$ approximation for cardinality constraints, but requires $n$ sequential adaptive rounds.
- Continuous Greedy on Matroids: Călinescu, Chekuri, Pál, and Vondrák (`[calinescu2011maximizing]`, FOCS 2007 / SICOMP 2011) and Vondrák (`[vondrak2008optimal]`, STOC 2008) introduced the continuous greedy algorithm over the multilinear extension $F(x) = \sum_{S \subseteq V} f(S) \prod_{i \in S} x_i \prod_{j \notin S} (1 - x_j)$, proving $(1 - 1/e)$ for general matroids via pipage rounding.
- Hardness of Approximation: Uriel Feige (`[feige1998threshold]`, JACM 1998) proved that approximating Max $k$-Cover beyond $(1 - 1/e)$ is NP-hard.
- Initiation of Adaptive Submodularity: Eric Balkanski and Yaron Singer (STOC 2018) established the adaptive complexity model, proving that cardinality maximization requires $\Omega(\log n / \log\log n)$ rounds to achieve $(1/2 + \varepsilon)$.

### 4. Known Structural Barriers & Impossibility Results
1. **The Information-Theoretic Value Oracle Barrier**: In the black-box value oracle model, any algorithm querying $f(S)$ without knowing its analytic structure cannot compute gradients or subgradients directly; estimating the multilinear extension $F(x)$ requires sampling exponentially many subsets, requiring $\Omega(\text{poly}(n))$ queries per step.
2. **The Adaptivity Lower Bound**: Balkanski & Singer (STOC 2018) proved that any algorithm achieving an approximation factor better than $O(1/\log n)$ for monotone submodular maximization under a cardinality constraint requires at least $\Omega(\log n / \log\log n)$ adaptive rounds.
3. **The Matroid Contention Resolution Gap**: Chekuri, Vondrák, and Zenklusen (`[chekuri2014submodular]`, SICOMP 2014) showed that rounding fractional points in the matroid base polytope requires contention resolution schemes that inherently introduce correlation across elements, which is difficult to parallelize in $O(1)$ rounds.

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **Cardinality Upper Bound**: $(1 - 1/e - \varepsilon)$ in $O(\log n)$ adaptive rounds using $O(n \log n)$ value queries (Balkanski, Rubinstein, Singer STOC 2019).
- **Cardinality Lower Bound**: $\Omega(\log n / \log\log n)$ rounds for any factor $> 1/2$.
- **General Matroid Upper Bound**: $(1 - 1/e - \varepsilon)$ in $O(\log^2 n)$ rounds via parallelized continuous greedy.
- **Unresolved Frontier**: Achieving $(1 - 1/e - \varepsilon)$ under general matroid constraints in strictly $O(\log n)$ adaptive rounds.

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: Tightness of $(1 - 1/e)$ approximation for polynomial-time algorithms (`[feige1998threshold]`, `[calinescu2011maximizing]`). Tight $O(\log n)$ adaptivity for cardinality constraints.
- **Strictly Open**: The exact optimal adaptivity round threshold for general matroid constraints; achieving $(1 - 1/e)$ in $o(\log^2 n)$ rounds over intersection of $k$ matroids.

### 7. Theoretical Impact & Structural Consequences
Resolving parallel adaptivity bounds submodular optimization on massively distributed architectures (MapReduce, Spark, GPU clusters), determining the exact parallel latency floor for massive-scale viral marketing, sensor placement, and active machine learning data selection.

### 8. Plausible Research Attack Vectors & Candidate Machinery
1. **Pessimistic Threshold Filtering**: Instead of infinitesimal continuous greedy steps, perform geometric threshold sweeps with exponential step sizes, filtering elements whose marginal contributions drop simultaneously across parallel batches.
2. **Local Spectral Expansion on Matroid Complexes**: Leverage Anari et al.'s (`[anari2019logconcave]`, STOC 2019) log-concavity and high-dimensional expander walks to sample base exchanges in parallel rounds.
3. **Stochastic Continuous Greedy with Chebyshev Variance Reduction**: Estimate multilinear gradients using antithetic variates and control variates, slashing query batch sizes by factors of $n$.

### 9. Why Classical & Known Modern Paradigms Fail
- *Classical Greedy:* Strictly sequential; adding the single best element $e^* = \arg\max f(S \cup \{e\})$ requires $n$ sequential decisions.
- *Standard Gradient Descent:* Operates on continuous concave functions; submodular set functions have discrete combinatorial curvature whose continuous extensions are non-concave everywhere outside special paths.

### 10. Concrete Micro-Conjectures & Intermediate Stepping Stones
- **Micro-Conjecture 5.1**: There exists an algorithm achieving $(1 - 1/e - \varepsilon)$ for graphic matroids in $O(\log n)$ adaptive rounds.
- **Micro-Conjecture 5.2**: Non-monotone submodular maximization subject to a cardinality constraint can achieve $1/e - \varepsilon$ in $O(\log n)$ adaptive rounds.

### 11. Necessary Advanced Mathematical Machinery & Prerequisites
Submodular analysis, Lovász extension, multilinear relaxation, matroid theory, concentration inequalities on martingales, and high-dimensional expanders.

### 12. Required Computational Models & Axiomatic Assumptions
Value Oracle Model: evaluation of $f(S)$ costs $O(1)$ time; parallel rounds count synchronization barriers.

### 13. Verified Bibliographic Anchors
- `[nemhauser1978analysis]`: Nemhauser, Wolsey, Fisher (Math. Prog. 1978), DOI: [`10.1007/BF01588971`](https://doi.org/10.1007/BF01588971).
- `[calinescu2011maximizing]`: Călinescu et al. (SICOMP 2011), DOI: [`10.1137/080733991`](https://doi.org/10.1137/080733991).
- `[feige1998threshold]`: Feige (J. ACM 1998), DOI: [`10.1145/285055.285059`](https://doi.org/10.1145/285055.285059).
- `[chekuri2014submodular]`: Chekuri et al. (SICOMP 2014), DOI: [`10.1137/110839655`](https://doi.org/10.1137/110839655).

### 14. Curriculum & Workspace Cross-Links
- Level 5 Assignment: [`level-5-doctoral-thesis-assignments.md#assignment-5`](../phd-pathways/level-5-doctoral-thesis-assignments.md#assignment-5).
- Stage 03 Branch: [`03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/`](../../03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/README.md).
- Stage 02 Core: [`02-advanced-tda/matroid-and-submodular-optimization/`](../../02-advanced-tda/matroid-and-submodular-optimization/README.md).

---

<a id="dossier-6-strongly-polynomial-linear-programming-smales-9th-problem"></a>
## Dossier 6: Strongly Polynomial Linear Programming (Smale's 9th Problem)

### 1. Title & Classification
- **Formal Title**: Existence of a Strongly Polynomial Time Algorithm for General Linear Programming (Smale's 9th Problem).
- **Classification**: Frontier Research Challenge (Level 6). Primary Track: [`Track 1 — Modern Graph & Continuous Algorithms`](../phd-pathways/README.md#track-1-modern-graph--continuous-algorithms) & [`01.05 Linear Programming`](../../01-core-tda/linear-programming/README.md).

### 2. Precise Mathematical Problem Formulation
Given matrix $A \in \mathbb{R}^{m \times n}$, vector $b \in \mathbb{R}^m$, and objective vector $c \in \mathbb{R}^n$, solve the standard-form linear program:
$$\min \quad c^\top x \quad \text{subject to} \quad A x = b, \quad x \ge 0.$$
Does there exist an algorithm that finds an exact optimal basic feasible solution $x^*$ (or correctly detects infeasibility/unboundedness) such that:
1. The total number of elementary arithmetic operations $(+, -, \times, /)$ in the Real RAM model is bounded by $\text{poly}(m, n)$—independent of the bit-length of the coefficients $\langle A, b, c \rangle$.
2. The space used is bounded by $\text{poly}(m, n)$.

### 3. Historical Origin & Foundational Predecessors
- Simplex Method: George Dantzig (1947) developed the Simplex algorithm, but Klee & Minty (1972) constructed exponential counterexamples for standard pivot rules.
- Weakly Polynomial Solvability: Leonid Khachiyan (1979) proved polynomial-time solvability using the Ellipsoid method in $O(n^4 L)$ time, where $L$ is input bit-length. Karmarkar (1984) introduced Interior Point Methods (IPM) in $O(n^{3.5} L)$ time.
- Strongly Polynomial Breakthroughs on Special Cases:
  - Éva Tardos (`[tardos1986strongly]`, Oper. Res. 1986) proved that LP is strongly polynomial when constraint matrix $A$ is independent of $b$ and $c$ (e.g. combinatorial network flows).
  - Nimrod Megiddo (1984) developed strongly polynomial algorithms for fixed dimension $d$.
- Smale's Formalization: Steve Smale (1998) designated strongly polynomial linear programming as **Problem 9** on his list of 18 Great Mathematical Problems for the 21st Century.

### 4. Known Structural Barriers & Impossibility Results
1. **The Self-Concordance Lower Bound Barrier**: Nesterov & Nemirovski (1994) established that standard interior point methods following the central path with self-concordant barrier functions require at least $\Omega(\sqrt{n})$ Newton steps. Because each Newton step updates variables continuously according to the current residual scale, convergence depends on $\log(1/\varepsilon) = \Theta(L)$.
2. **The Simplex Diameter Barrier**: The polynomial Hirsch conjecture posits that the edge-vertex graph diameter of any polytope is polynomial in $m, n$. Francisco Santos (Annals of Math 2012) disproved the Hirsch conjecture, showing diameters exceeding $m - n$.
3. **The Conditioning Parameter Barrier**: Vavasis & Ye (1996) and Dadush et al. (STOC 2020) developed IPMs bounded by $O(n^{3.5} \log \bar{\chi}(A))$, where $\bar{\chi}(A)$ is the Vavasis-Ye condition number. For general polyhedra, $\log \bar{\chi}(A)$ can be arbitrarily large ($\Omega(L)$).

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **Almost-Linear Min-Cost Flow**: Chen, Kyng, Liu, Peng, Probst Gutenberg, and Sachdeva (`[chen2022almost]`, FOCS 2022 / JACM 2025) achieved $m^{1+o(1)} \log U \log C$ for network flows via $\ell_1$-IPMs.
- **Breaking the Self-Concordance Barrier**: Adrian Vladu (`[vladu2025breaking]`, STOC 2025) achieved $\tilde{O}(n^{1/3})$ Newton iterations for symmetric $M$-matrix LPs, bypassing the 30-year $\Omega(\sqrt{n})$ barrier via adaptive non-self-concordant potential drops.
- **Unresolved Frontier**: Extending sub-$\sqrt{n}$ iteration counts or parameter-independent bounds to general unstructured constraint matrices $A$.

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: Strongly polynomial solvability for network flows, bipartite matching, shortest paths, and bounded-dimension LPs (`[tardos1986strongly]`). Bypassing $\Omega(\sqrt{n})$ for $M$-matrices (`[vladu2025breaking]`).
- **Strictly Open**: General Linear Programming in strongly polynomial time independent of bit-length $L$ or conditioning parameters $\bar{\chi}(A)$.

### 7. Theoretical Impact & Structural Consequences
A strongly polynomial algorithm for LP would resolve Smale's 9th Problem, complete the unification of continuous optimization with discrete combinatorics, and settle the computational status of polyhedral geometry over the real field.

### 8. Plausible Research Attack Vectors & Candidate Machinery
1. **Curvature-Constrained Shadow Vertex Simplex**: Exploit Dadush-Hähnle-Montes-Végh (SODA 2024) geometric curvature decompositions to follow curved central paths using discrete basis swaps.
2. **Dynamic Minimum-Ratio Subspace Elimination**: Generalize Chen et al.'s $\ell_1$-potential cycle canceling to general subspaces, detecting active constraint sets in $O(\text{poly}(m, n))$ steps.
3. **Tropical / Polyhedral Geometry Deformations**: Deform the LP into a tropical linear program where solutions correspond to shortest paths in directed metric hypergraphs.

### 9. Why Classical & Known Modern Paradigms Fail
- *Standard Simplex:* Can cycle or visit an exponential number of vertices on perturbed Klee-Minty cubes.
- *Standard $\ell_2$ Central Path IPM:* Decreases duality gap at rate $(1 - 1/\sqrt{n})$ per iteration, requiring $\Omega(\sqrt{n} L)$ iterations to reach precision $2^{-L}$.

### 10. Concrete Micro-Conjectures & Intermediate Stepping Stones
- **Micro-Conjecture 6.1**: Two-commodity network flow can be solved in strongly polynomial time.
- **Micro-Conjecture 6.2**: Linear programs where each column of $A$ has at most two nonzeros can be solved in strongly polynomial time.

### 11. Necessary Advanced Mathematical Machinery & Prerequisites
Polyhedral geometry, convex optimization, self-concordant barrier theory, condition numbers ($\bar{\chi}$, Grassmann condition metrics), Riemannian metrics on polyhedra, and matroid intersections.

### 12. Required Computational Models & Axiomatic Assumptions
Real RAM model with exact arithmetic operations $(+, -, \times, /)$ at unit cost; no bit-manipulation or floor operations allowed.

### 13. Verified Bibliographic Anchors
- `[tardos1986strongly]`: Tardos (Oper. Res. 1986), DOI: [`10.1287/opre.34.2.250`](https://doi.org/10.1287/opre.34.2.250).
- `[chen2022almost]`: Chen et al. (FOCS 2022), DOI: [`10.1109/FOCS54457.2022.00064`](https://doi.org/10.1109/FOCS54457.2022.00064).
- `[vladu2025breaking]`: Vladu (STOC 2025), arXiv: [`2504.20619`](https://arxiv.org/abs/2504.20619).
- `[nesterov-nemirovski-1994]`: Nesterov & Nemirovski (SIAM 1994), ISBN: `978-0-89871-323-7`.

### 14. Curriculum & Workspace Cross-Links
- Level 5 Assignment: [`level-5-doctoral-thesis-assignments.md#assignment-6`](../phd-pathways/level-5-doctoral-thesis-assignments.md#assignment-6).
- Stage 01 Core: [`01-core-tda/linear-programming/`](../../01-core-tda/linear-programming/README.md) & [`01-core-tda/network-flows/`](../../01-core-tda/network-flows/README.md).
- Stage 02 Core: [`02-advanced-tda/dynamic-and-nearly-linear-flows/`](../../02-advanced-tda/dynamic-and-nearly-linear-flows/README.md).

---

<a id="dossier-7-matrix-multiplication-exponent-omega--2-and-the-laser-method-barrier"></a>
## Dossier 7: Matrix Multiplication Exponent $\omega = 2$ and the Laser Method Barrier

### 1. Title & Classification
- **Formal Title**: The Asymptotic Exponent of Matrix Multiplication $\omega = 2$ vs. Border Rank and Laser Method Barriers.
- **Classification**: Frontier Research Challenge (Level 6). Primary Branch: [`04-research-frontier/open-problems/`](README.md) & [`01.01 Divide-and-Conquer`](../../01-core-tda/divide-and-conquer/README.md).

### 2. Precise Mathematical Problem Formulation
Let $\omega \ge 2$ denote the infimum over all real numbers $\tau$ such that two $n \times n$ matrices over an arbitrary field $\mathbb{F}$ can be multiplied using $O(n^\tau)$ field arithmetic operations.
Equivalently, $\omega = \inf \{ \tau : R(\langle n, n, n \rangle) = O(n^\tau) \}$, where $R(\langle n, n, n \rangle)$ is the bilinear tensor rank of matrix multiplication.
Does $\omega = 2$?

### 3. Historical Origin & Foundational Predecessors
- Volker Strassen (`[strassen1969gaussian]`, 1969) broke the classical $O(n^3)$ barrier by computing $2 \times 2$ matrix multiplication with 7 multiplications, proving $\omega \le \log_2 7 \approx 2.807355$.
- Bini, Capovani, Lotti, and Romani (1979) introduced **border rank** $\underline{R}$, proving that approximate border tensor decompositions yield valid asymptotic upper bounds on $\omega$.
- Schönhage (1981) proved the **Asymptotic Sum Inequality**, enabling disjoint matrix products.
- Coppersmith & Winograd (`[coppersmith1990matrix]`, 1990) introduced the **Laser Method** on the CW tensor $T_{\text{CW}}$, proving $\omega < 2.3755$.
- Modern Laser Descent (2012–2025):
  - Virginia Vassilevska Williams (STOC 2012): $\omega < 2.372864$.
  - François Le Gall (ISSAC 2014): $\omega < 2.3728639$.
  - Josh Alman & Virginia Vassilevska Williams (SODA 2021): $\omega < 2.3728596$.
  - Ran Duan, Hongxun Wu, Renfei Zhou (`[duan2022fast]`, FOCS 2022): $\omega < 2.37188$.
  - Virginia Vassilevska Williams et al. (`[williams2024new]`, SODA 2024): $\omega < 2.37156$.
  - Josh Alman et al. (`[alman2025more]`, SODA 2025): Peer-reviewed upper bound:
    $$\omega < 2.371339.$$
  - `[Preprint (arXiv)]` Emilien Dupont, Marvin Eisenberger, Borislav Kozlovskii, Abbas Mehrabian, Francisco J. R. Ruiz, Abigail See, Renfei Zhou, Josh Alman, Virginia Vassilevska Williams, and Matej Balog (`[dupont2026improving]`, arXiv:2608.16884, 2026): Latest preprint bound via Sinkhorn combination-loss optimization and AlphaEvolve:
    $$\omega < 2.371177.$$

### 4. Known Structural Barriers & Impossibility Results
1. **The Classical CW Laser Barrier**: Ambainis, Filmus, and Le Gall (`[ambainis2015fast]`, STOC 2015) proved that the classical laser method applied to powers of the Coppersmith-Winograd tensor cannot prove $\omega < 2.3078$.
2. **The Higher-Power CW Laser Barrier**: Josh Alman and Virginia Vassilevska Williams (FOCS 2018) proved that the laser method applied to *any* tensor power of the CW tensor cannot prove $\omega \le 2.168$.
3. **The Group-Theoretic Barrier**: Cohn, Kleinberg, Szegedy, and Umans (2005) proposed realizing matrix multiplication via non-abelian group algebras. Blasiak et al. (2017) proved that abelian group constructions hit structural limits above $\omega \ge 2.11$.

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **Peer-Reviewed World Record Upper Bound**: $\omega < 2.371339$ (`[alman2025more]`, SODA 2025).
- **Latest Preprint Bound (`[Preprint (arXiv)]`)**: $\omega < 2.371177$ (`[dupont2026improving]`, `arXiv:2608.16884`, Aug 2026).
- **Dual Padding & Combination**: Williams et al. (`[williams2024new]`, SODA 2024) introduced dual padding to cancel negative diagonal cross-terms.
- **Unconditional Lower Bound**: $\omega \ge 2$ trivially (input size is $2n^2$). No non-trivial lower bound $\omega \ge 2 + \varepsilon$ is known!
- **Unresolved Frontier**: Breaking past the 2.168 tensor power barrier or discovering an entirely new tensor family.

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: Exponent $\omega$ is strictly less than $2.371339$ (peer-reviewed, SODA 2025; and `< 2.371177` in `[Preprint (arXiv)]` `dupont2026improving`). Laser method on CW tensor cannot reach 2.168 (`[ambainis2015fast]`).
- **Strictly Open**: Whether $\omega = 2$.

### 7. Theoretical Impact & Structural Consequences
$\omega$ dictates the theoretical speed limit of virtually all dense linear algebra: matrix inversion, determinant calculation, QR factorization, boolean matrix multiplication, finding shortest cycles in graphs, parsing context-free grammars, and linear programming Newton updates.

### 8. Plausible Research Attack Vectors & Candidate Machinery
1. **Higher-Degree Tensor Compositions**: Search for non-CW core tensors whose border rank slice ranks exhibit higher asymmetry, utilizing representation-theoretic character varieties.
2. **Tensor Border Rank via Polynomial Moment Methods**: Formulate border rank upper bounds as optimization problems over the moment varieties of algebraic tensors.
3. **Hypergraph Matching over Finite Fields**: Replace Salem-Spencer arithmetic progressions with cap sets and sunflower-free subsets over $\mathbb{F}_p^n$ to prevent zero-sum collisions.

### 9. Why Classical & Known Modern Paradigms Fail
- *Classical Strassen Recursion:* Operates on small fixed tensors ($2 \times 2, 3 \times 3$), hitting limits at $\approx 2.77$.
- *Laser Method on CW Tensor:* Relies on zeroing out lower-degree garbage blocks; as tensor power $k \to \infty$, the proportion of usable diagonal matrix products decays exponentially due to the Alman-Williams barrier.

### 10. Concrete Micro-Conjectures & Intermediate Stepping Stones
- **Micro-Conjecture 7.1**: There exists an explicit tensor $T \in \mathbb{F}^N \otimes \mathbb{F}^N \otimes \mathbb{F}^N$ outside the CW lineage capable of proving $\omega < 2.30$.
- **Micro-Conjecture 7.2**: Border rank of $3 \times 3$ matrix multiplication satisfies $\underline{R}(\langle 3, 3, 3 \rangle) \le 19$.

### 11. Necessary Advanced Mathematical Machinery & Prerequisites
Multilinear algebra, algebraic geometry, tensor rank and border rank, representation theory of $\mathrm{SL}_n$, slice rank, Salem-Spencer sets, and asymptotic spectra of tensors (Strassen 1987).

### 12. Required Computational Models & Axiomatic Assumptions
Algebraic Complexity Model (arithmetic circuits over field $\mathbb{F}$ with unit cost operations).

### 13. Verified Bibliographic Anchors
- `[strassen1969gaussian]`: Strassen (Numer. Math. 1969), DOI: [`10.1007/BF02165411`](https://doi.org/10.1007/BF02165411).
- `[coppersmith1990matrix]`: Coppersmith & Winograd (JSC 1990), DOI: [`10.1016/S0747-7171(08)80013-2`](https://doi.org/10.1016/S0747-7171(08)80013-2).
- `[ambainis2015fast]`: Ambainis et al. (STOC 2015), DOI: [`10.1145/2746539.2746554`](https://doi.org/10.1145/2746539.2746554).
- `[alman2025more]`: Alman et al. (SODA 2025), DOI: [`10.1137/1.9781611978322.63`](https://doi.org/10.1137/1.9781611978322.63).
- `[Preprint (arXiv)]` `[dupont2026improving]`: Dupont, Eisenberger, Kozlovskii, Mehrabian, Ruiz, See, Zhou, Alman, Vassilevska Williams, Balog (arXiv 2026), arXiv: [`2608.16884`](https://arxiv.org/abs/2608.16884).

### 14. Curriculum & Workspace Cross-Links
- Branch 26 Core: [`26-algebraic-complexity-and-tensor-rank/`](../../03-beyond-tda/branches/26-algebraic-complexity-and-tensor-rank/README.md).
- Level 5 Assignment: [`level-5-doctoral-thesis-assignments.md#assignment-8`](../phd-pathways/level-5-doctoral-thesis-assignments.md#assignment-8).
- Stage 01 Core: [`01-core-tda/divide-and-conquer/`](../../01-core-tda/divide-and-conquer/README.md).
- Stage 04 Survey: [`04-research-frontier/open-problems/README.md`](README.md).

---

<a id="dossier-8-eliminating-catalytic-space-cl--l-and-cbpl--cl-extensions"></a>
## Dossier 8: Eliminating Catalytic Space ($\text{CL} = \text{L}$) and $\text{CBPL} = \text{CL}$ Extensions

### 1. Title & Classification
- **Formal Title**: Eliminating Catalytic Auxiliary Memory ($\text{CL} = \text{L}$) and Unconditional Space-Bounded Derandomization.
- **Classification**: Frontier Research Challenge (Level 6). Primary Track: [`Track 2 — Space-Bounded Computation & Catalytic Space`](../phd-pathways/README.md#track-2-space-bounded-computation-catalytic-space--derandomization) & [`01.07 Reductions & Complexity`](../../01-core-tda/reductions-and-complexity/README.md).

### 2. Precise Mathematical Problem Formulation
A **Catalytic Logspace Turing Machine** ($\text{CL}$), introduced by Buhrman, Cleve, Koucký, Loff, and Speelman (`[buhrman2014catalytic]`, STOC 2014), is equipped with:
1. A read-only input tape of length $n$.
2. A clean work tape of size $O(\log n)$.
3. An auxiliary catalytic work tape of size $2^{O(\log n)} = \text{poly}(n)$, initially filled with an arbitrary string $w \in \{0, 1\}^{\text{poly}(n)}$.
At the end of the computation, the machine must halt with its catalytic work tape restored **identically bit-for-bit to its initial state $w$**.
Can catalytic space be eliminated? That is, does:
$$\text{CL} = \text{L}?$$
Furthermore, does catalytic randomized logspace derandomize unconditionally ($\text{CBPL} = \text{CL}$), and does standard randomized logspace equal deterministic logspace ($\text{BPL} = \text{L}$)?

### 3. Historical Origin & Foundational Predecessors
- Reversible Computation: Charles Bennett (1973) proved that time-space reversible computing can avoid thermodynamic erasure penalties.
- Definition of $\text{CL}$: Buhrman et al. (`[buhrman2014catalytic]`, STOC 2014) showed that register arithmetic over finite fields allows computing $\text{TC}^1$ functions in catalytic logspace ($\text{TC}^1 \subseteq \text{CL}$), showing that dirty scratchpads can compute far beyond clean logspace.
- The Tree Evaluation Breakthrough: Cook & Mertz (`[cook2024catalytic]`, STOC 2024) solved the Tree Evaluation problem in $O(\log n \cdot \log\log n)$ clean space via catalytic registers, disproving the 14-year-old pebbling conjecture (`[cook2012pebbles]`).
- Time-Space Breakthrough: Ryan Williams (`[williams2025deterministic]`, STOC 2025) reduced general multi-tape time simulation to catalytic tree evaluation, proving $\text{TIME}[t(n)] \subseteq \text{SPACE}[\sqrt{t(n) \log t(n)}]$.
- Landmark Derandomization Breakthrough: Cook, Li, Mertz, and Pyne (`[cook2025structure]`, STOC 2025) proved that catalytic randomized logspace derandomizes unconditionally:
  $$\text{CBPL} = \text{CL} \quad \text{and} \quad \text{CL} \cap \text{P} = \text{CPL}.$$

### 4. Known Structural Barriers & Impossibility Results
1. **The Reversible Superposition Barrier**: In clean logspace $\text{L}$, intermediate values cannot be stored across subtrees without incurring stack frames of size $\Omega(h \log d)$. In $\text{CL}$, values are stored as polynomial shifts in the catalytic memory: $\tau \mapsto \tau + P(x)$. Removing the catalytic tape forces either recomputing subtrees from scratch (causing exponential time blowup) or allocating clean stack frames (causing $\Omega(\log^2 n)$ space).
2. **The Non-Determinism Asymmetry**: While Savitch's theorem guarantees $\text{NL} \subseteq \text{SPACE}[\log^2 n]$, catalytic non-determinism ($\text{CNL}$) is currently only known to reside in $\text{PSPACE}$. We do not even know if $\text{CNL} = \text{CL}$.
3. **The Immerman-Szelepcsényi Obstacle**: In clean $\text{NL}$, inductive counting proves $\text{NL} = \text{coNL}$. In catalytic non-deterministic space, inductive counting cannot easily verify whether catalytic memory was restored across non-deterministic branches.

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **Catalytic Derandomization**: $\text{CBPL} = \text{CL}$ unconditionally (`[cook2025structure]`, STOC 2025).
- **Time Simulation**: $\text{TIME}[t(n)] \subseteq \text{SPACE}[\sqrt{t(n) \log t(n)}]$ (`[williams2025deterministic]`, STOC 2025).
- **Class Inclusions**: $\text{L} \subseteq \text{BPL} \subseteq \text{CL} \subseteq \text{P}$, and $\text{TC}^1 \subseteq \text{CL}$.
- **Unresolved Frontier**: Does $\text{CL} = \text{L}$, or does $\text{CL} = \text{P}$?

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: $\text{CBPL} = \text{CL}$ (`[cook2025structure]`). Tree Evaluation in sublinear space (`[cook2024catalytic]`). $\text{TIME}[t] \subseteq \text{SPACE}[\sqrt{t \log t}]$ (`[williams2025deterministic]`).
- **Strictly Open**: Proving $\text{CL} = \text{L}$ (which would imply $\text{TC}^1 \subseteq \text{L}$), or proving $\text{CL} \ne \text{L}$. Unconditional $\text{BPL} = \text{L}$ without catalytic tape.

### 7. Theoretical Impact & Structural Consequences
If $\text{CL} = \text{L}$, then $\text{TC}^1 \subseteq \text{L}$, resolving a 40-year open question by proving that log-depth threshold circuits can be simulated in deterministic logspace. If $\text{CL} = \text{P}$, then every polynomial-time algorithm can be simulated in space $O(\sqrt{t \log t})$!

### 8. Plausible Research Attack Vectors & Candidate Machinery
1. **Compress-or-Compute De-catalyzation**: Extend Cook et al.'s compress-or-compute framework: if the catalytic register state can be compressed via deterministic lossy sketch encoders, the entire catalytic tape can be simulated by clean logspace pointers.
2. **Vandermonde Register Inversion Elimination**: Prove that higher-degree polynomial interpolation over finite fields $\mathbb{F}_{2^w}$ can be evaluated using branching programs of clean width $O(1)$.
3. **Pseudorandom Generators for Read-Once Catalytic Branching Programs**: Construct PRGs fooling catalytic state transitions with seed length $O(\log n)$.

### 9. Why Classical & Known Modern Paradigms Fail
- *Nisan's PRG (1992):* Requires $O(\log^2 n)$ seed length to fool clean read-once branching programs; it cannot fool catalytic branching programs because the catalytic memory allows unbounded read-write cycles.
- *Savitch's Theorem:* Requires squaring the space to perform recursive midpoint searching, which destroys logspace efficiency.

### 10. Concrete Micro-Conjectures & Intermediate Stepping Stones
- **Micro-Conjecture 8.1**: $\text{CL} \subseteq \text{SPACE}[O(\log^2 n)]$.
- **Micro-Conjecture 8.2**: Catalytic logspace with 1 catalytic register ($\text{CL}_1$) equals ordinary deterministic logspace $\text{L}$.

### 11. Necessary Advanced Mathematical Machinery & Prerequisites
Finite field arithmetic, multilinear polynomial interpolation, algebraic branching programs, circuit complexity, Kolmogorov complexity, and pseudorandom generators.

### 12. Required Computational Models & Axiomatic Assumptions
Multi-tape Turing machines with clean work tape $O(\log n)$ and arbitrary, restored catalytic tape of size $\text{poly}(n)$.

### 13. Verified Bibliographic Anchors
- `[buhrman2014catalytic]`: Buhrman et al. (STOC 2014), DOI: [`10.1145/2591796.2591874`](https://doi.org/10.1145/2591796.2591874).
- `[cook2024catalytic]`: Cook & Mertz (STOC 2024), DOI: [`10.1145/3618260.3649664`](https://doi.org/10.1145/3618260.3649664).
- `[williams2025deterministic]`: Williams (STOC 2025), DOI: [`10.1145/3717823.3718225`](https://doi.org/10.1145/3717823.3718225).
- `[cook2025structure]`: Cook et al. (STOC 2025), `ECCC TR24-106`.

### 14. Curriculum & Workspace Cross-Links
- Level 5 Assignment: [`level-5-doctoral-thesis-assignments.md#assignment-7`](../phd-pathways/level-5-doctoral-thesis-assignments.md#assignment-7).
- Stage 04 Survey: [`04-research-frontier/research-areas/space-bounded-computation-and-catalytic-computing.md`](../research-areas/space-bounded-computation-and-catalytic-computing.md).
- Python Replication: [`04-research-frontier/frontier_replications.py`](../frontier_replications.py).

---

<a id="dossier-9-unconditional-super-polynomial-lower-bounds-for-depth-3-threshold-circuits-np-not-subseteq-tc0"></a>
## Dossier 9: Unconditional Super-Polynomial Lower Bounds for Depth-3 Threshold Circuits ($\text{NP} \not\subseteq \text{TC}^0$)

### 1. Title & Classification
- **Formal Title**: Unconditional Super-Polynomial Lower Bounds Against Depth-3 Linear Threshold Circuits and Separating $\text{NP}$ from $\text{TC}^0$.
- **Classification**: Frontier Research Challenge (Level 6). Primary Track: [`Track 5 — Complexity Barriers & Circuit Lower Bounds`](../phd-pathways/README.md#track-5-complexity-barriers-circuit-lower-bounds--meta-complexity) & [`01.07 Reductions & Complexity`](../../01-core-tda/reductions-and-complexity/README.md).

### 2. Precise Mathematical Problem Formulation
A **linear threshold gate** $\text{THR}: \{0, 1\}^n \to \{0, 1\}$ computes:
$$\text{THR}(x_1, \dots, x_n) = \mathbf{1}\left\{\sum_{i=1}^n w_i x_i \ge \theta\right\} \quad \text{for weights } w_i \in \mathbb{R} \text{ and threshold } \theta \in \mathbb{R}.$$
Let $\text{THR} \circ \text{THR} \circ \text{THR}$ denote the class of depth-3 linear threshold circuits.
Prove unconditionally that there exists an explicit boolean function $f \in \text{NP}$ (or even $f \in \text{E}^\text{NP}$) that cannot be computed by depth-3 linear threshold circuits of size $\text{poly}(n)$:
$$\text{NP} \not\subseteq \text{TC}^0 \quad \text{or} \quad \text{Size}(\text{THR} \circ \text{THR} \circ \text{THR}) \ge n^{\omega(1)}.$$

### 3. Historical Origin & Foundational Predecessors
- Razborov (1987) and Smolensky (1987) established exponential circuit lower bounds for $\text{AC}^0[p]$ (circuits with $\text{MOD}_p$ gates for prime $p$) using low-degree polynomial approximations.
- The $\text{TC}^0$ Wall: Adding majority or linear threshold gates resisted all algebraic approximation techniques, because a single threshold gate can compute $\text{PARITY}$ and $\text{MOD}_m$ for all $m$.
- The Natural Proofs Barrier: Razborov & Rudich (`[razborov1997natural]`, JCSS 1997) proved that under standard cryptographic assumptions (existence of pseudorandom functions), any "natural" proof property cannot prove super-polynomial lower bounds against $\text{TC}^0$.
- The 10-Year Quadratic Barrier: Kane & Williams (STOC 2016) proved an $n^{2-o(1)}$ lower bound for depth-2 linear threshold circuits ($\text{THR} \circ \text{THR}$). For 10 years, no method could surpass $n^2$.
- Landmark 2026 Breakthrough: Lijie Chen, Avishay Tal, and Yichuan Wang (`[chen2026superquadratic]`, STOC 2026) broke the quadratic barrier, proving that an explicit function in $\text{E}^\text{NP}$ requires depth-2 threshold circuits of size:
  $$n^{2.5 - \varepsilon} \quad \text{for any constant } \varepsilon > 0.$$

### 4. Known Structural Barriers & Impossibility Results
1. **The Natural Proofs Barrier**: Razborov-Rudich rules out combinatorial properties of truth tables that are both "large" (satisfied by a $2^{-O(n)}$ fraction of functions) and "constructive" (decidable in $2^{O(n)}$ time).
2. **The Algebrization Barrier**: Aaronson & Wigderson (2009) proved that arithmetization techniques relativize over low-degree polynomial extensions, preventing separations between $\text{P}$ and $\text{TC}^0$ through classical IP/PCP machinery.
3. **The Linear Threshold Concentration Barrier**: Standard random restrictions fail because a linear threshold function on $n$ variables does not simplify to a constant under restrictions unless almost all variables are fixed.

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **Depth-2 Lower Bound**: $n^{2.5-\varepsilon}$ against $\text{THR} \circ \text{THR}$ for explicit functions in $\text{E}^\text{NP}$ (`[chen2026superquadratic]`, STOC 2026).
- **Depth-3 Lower Bound**: Current best known lower bound against depth-3 threshold circuits ($\text{THR}^{\circ 3}$) is only **near-linear**: $\Omega(n)$!
- **Unresolved Frontier**: Any super-linear lower bound ($n^{1+\delta}$) against depth-3 threshold circuits, or any super-quadratic bound for an explicit function inside $\text{NP}$.

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: Breaking the quadratic barrier for depth-2 circuits (`[chen2026superquadratic]`). Lower bounds for $\text{AC}^0[p]$ (Razborov-Smolensky).
- **Strictly Open**: Depth-3 threshold lower bounds; proving $\text{NP} \not\subseteq \text{TC}^0$; proving $\text{P} \ne \text{TC}^0$.

### 7. Theoretical Impact & Structural Consequences
Separating $\text{NP}$ from $\text{TC}^0$ would be the greatest advance in circuit complexity since the 1980s, isolating the exact computational power of neural networks and threshold gates from non-deterministic search.

### 8. Plausible Research Attack Vectors & Candidate Machinery
1. **The Algorithmic Method via CAPP for Thresholds**: Ryan Williams' Algorithmic Method connects non-trivial circuit analysis algorithms to lower bounds. Chen, Tal, and Wang designed a CAPP algorithm running in $2^{n - n^{\Omega(\varepsilon)}}$ time for depth-2 circuits. Designing a non-trivial CAPP or derandomized SAT algorithm for depth-3 threshold circuits would immediately imply lower bounds against $\text{E}^\text{NP}$.
2. **Meta-Complexity & MCSP Hardness**: Reduce the Minimum Circuit Size Problem for threshold circuits ($\text{TC}^0\text{-MCSP}$) to average-case learning, exploiting Hirahara's meta-complexity duality (`[hirahara2025np]`).
3. **Anti-Concentration of Linear Forms via Littlewood-Offord Theory**: Sharpen anti-concentration bounds for random weighted sums over the boolean hypercube to force correlation decay across depth-3 layers.

### 9. Why Classical & Known Modern Paradigms Fail
- *Random Restrictions (Håstad Switching Lemma):* Linear threshold gates cannot be switched into low-degree DNFs.
- *Polynomial Approximations:* The sign function $\text{sgn}(x)$ requires degree $\Omega(\sqrt{n})$ polynomials over $\mathbb{R}$, which is too high to produce circuit lower bounds.

### 10. Concrete Micro-Conjectures & Intermediate Stepping Stones
- **Micro-Conjecture 9.1**: There exists a non-trivial deterministic satisfiability algorithm for depth-3 threshold circuits with $n^{1.01}$ wires running in $2^{n - n^{0.001}}$ time.
- **Micro-Conjecture 9.2**: Depth-2 linear threshold circuits with integer weights of magnitude $\le n$ cannot compute the Inner Product function mod 2 in size $n^{2.99}$.

### 11. Necessary Advanced Mathematical Machinery & Prerequisites
Boolean function analysis, hypercontractivity, Littlewood-Offord anti-concentration, Williams' Algorithmic Method, Derandomization & CAPP, and Razborov-Rudich Natural Proofs.

### 12. Required Computational Models & Axiomatic Assumptions
Boolean circuits with fan-in unbounded linear threshold gates; standard Turing machine complexity classes ($\text{NP}, \text{E}^\text{NP}, \text{NEXP}$).

### 13. Verified Bibliographic Anchors
- `[razborov1997natural]`: Razborov & Rudich (JCSS 1997), DOI: [`10.1006/jcss.1997.1494`](https://doi.org/10.1006/jcss.1997.1494).
- `[chen2026superquadratic]`: Chen, Tal, Wang (STOC 2026), `ECCC TR26-039`.
- `[hirahara2025np]`: Hirahara (Annals of Math 2025), `arXiv:2204.09270`.
- `[impagliazzo2001complexity]`: Impagliazzo & Paturi (JCSS 2001), DOI: [`10.1006/jcss.2000.1727`](https://doi.org/10.1006/jcss.2000.1727).

### 14. Curriculum & Workspace Cross-Links
- Level 5 Assignment: [`level-5-doctoral-thesis-assignments.md#assignment-9`](../phd-pathways/level-5-doctoral-thesis-assignments.md#assignment-9).
- Stage 04 Survey: [`04-research-frontier/research-areas/complexity-barriers-and-circuit-lower-bounds.md`](../research-areas/complexity-barriers-and-circuit-lower-bounds.md).
- Stage 01 Core: [`01-core-tda/reductions-and-complexity/`](../../01-core-tda/reductions-and-complexity/README.md).

---

<a id="dossier-10-the-quantum-pcp-conjecture-and-high-dimensional-coboundary-expansion"></a>
## Dossier 10: The Quantum PCP Conjecture and High-Dimensional Coboundary Expansion

### 1. Title & Classification
- **Formal Title**: The Quantum PCP Conjecture, Local Hamiltonian Inapproximability, and High-Dimensional Coboundary Expansion.
- **Classification**: Frontier Research Challenge (Level 6). Primary Track: [`Track 3 — High-Dimensional Expanders & Quantum Information`](../phd-pathways/README.md#track-3-high-dimensional-expanders-coding-theory--information-theory) & [`03.04 Quantum Computation`](../../03-beyond-tda/branches/04-quantum-computation-and-information/README.md).

### 2. Precise Mathematical Problem Formulation
A **$k$-local Hamiltonian** on $n$ qubits is a Hermitian operator $H = \sum_{j=1}^m H_j$, where each $H_j$ acts non-trivially on at most $k$ qubits and satisfies $0 \le H_j \le I$. The **ground state energy** is $E_0(H) = \lambda_{\min}(H) = \min_{|\psi\rangle, \|\psi\|=1} \langle \psi | H | \psi \rangle$.
**The Quantum PCP Conjecture**: There exists a universal constant $\varepsilon_0 > 0$ such that deciding whether $E_0(H) \le a$ or $E_0(H) \ge a + \varepsilon_0 m$ is **QMA-complete**, even for $O(1)$-local Hamiltonians with constant degree interaction graphs.

### 3. Historical Origin & Foundational Predecessors
- The Classical PCP Theorem: Arora, Lund, Motwani, Sudan, and Szegedy (`[arora1998proof]`, JACM 1998) and Irit Dinur (`[dinur-pcp-2007]`, JACM 2007) proved that Max-3-SAT is NP-hard to approximate within $(1 - \varepsilon)$.
- Kitaev's Quantum Cook-Levin Theorem: Alexei Kitaev (1999) proved that finding ground state energy within additive error $1/\text{poly}(n)$ is QMA-complete.
- Formulation of Quantum PCP: Aharonov, Arad, Landau, and Vazirani (2009, 2013) formalized the QPCP conjecture, articulating the deep physics-complexity correspondence: macroscopic entanglement at constant temperature.
- The NLTS Theorem: Anurag Anshu, Nikolas Breuckmann, and Chinmay Nirkhe (`[anshu2023nlts]`, STOC 2023) proved the **NLTS (No Low-Energy Trivial States) Conjecture**, showing that local Hamiltonians can have ground states that cannot be prepared by constant-depth quantum circuits—a mandatory prerequisite for QPCP.
- The HDX & qLDPC Revolution: Panteleev & Kalachev (`[panteleev2022asymptotically]`, STOC 2022) and Leverrier & Zémor (`[leverrier2022efficient]`, FOCS 2022) constructed asymptotically good quantum LDPC codes using left-right Cayley complexes. Hsieh, Lubotzky, Mohanty, Reiner, and Rachel Yun Zhang (`[hsieh2025explicit]`, 2025) constructed explicit lossless vertex expanders.

### 4. Known Structural Barriers & Impossibility Results
1. **The Quantum No-Cloning & Monogamy of Entanglement Barrier**: Classical PCPs rely on the verifier reading independent copies of encoded proof bits. In quantum mechanics, quantum states cannot be cloned, and monogamy of entanglement prevents a single qubit from being maximally entangled with multiple verifier checks simultaneously.
2. **Measurement Disturbance & Non-Commutativity**: Measuring an operator $H_i$ collapses the state, perturbing the expectation value of overlapping operators $H_j$ ($[H_i, H_j] \ne 0$). Classical Dinur gap amplification via graph random walks fails because walking across edges destroys quantum superpositions.
3. **The 1D & 2D Free-Energy Triviality**: Hastings (2007) and Brandão & Horodecki (2013) proved that 1D local Hamiltonians admit matrix product states (MPS) computable in polynomial time, and 2D commuting Hamiltonians admit thermal states with classical representations, ruling out QPCP in low spatial dimensions.

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **NLTS Resolved**: Unconditional proof that there exist Hamiltonians whose $\varepsilon$-approximate ground states require circuit depth $\Omega(\log n)$ (`[anshu2023nlts]`, STOC 2023).
- **Good qLDPC Codes**: Asymptotically good stabilizer codes $[[n, \Theta(n), \Theta(n)]]$ constructed via high-dimensional expanders (`[panteleev2022asymptotically]`, `[leverrier2022efficient]`).
- **Linear-Time Quantum Decoders**: Dinur, Hsieh, Lin, and Vidick (`[dinur2023good]`, STOC 2023) constructed linear-time decoders for good qLDPC codes.
- **Unresolved Frontier**: Full Quantum PCP Conjecture remains completely open!

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: NLTS Theorem is proven (`[anshu2023nlts]`). Good quantum LDPC codes are proven (`[panteleev2022asymptotically]`).
- **Strictly Open**: The full Quantum PCP Conjecture; whether constant-factor approximation of ground state energy is QMA-hard or contained in NP / BQP.

### 7. Theoretical Impact & Structural Consequences
Proving QPCP would confirm that quantum entanglement is robust against constant thermal fluctuations at macroscopic scales, revolutionizing condensed matter physics (topological order) and certifying the hardness of finding quantum ground states.

### 8. Plausible Research Attack Vectors & Candidate Machinery
1. **High-Dimensional Coboundary Expansion**: Construct chain complexes $C_2 \xrightarrow{\partial_2} C_1 \xrightarrow{\partial_1} C_0$ over finite groups with non-abelian coefficients exhibiting linear coboundary expansion, forcing topological syndrome confinement.
2. **Quantum Locally Testable Codes ($q\text{-LTCs}$)**: Build quantum codes where any state $|\psi\rangle$ whose syndrome weight is small is guaranteed to be close to a code state, amplifying energy gaps via geometric Tanner complexes.
3. **Coset Geometric Gap Amplification**: Deform quantum Hamiltonians over the Ramanujan complexes of Hsieh et al. (`[hsieh2025explicit]`, 2025), replacing classical graph squarings with higher-dimensional cellular homology operations.

### 9. Why Classical & Known Modern Paradigms Fail
- *Classical Dinur Gap Amplification:* Relies on replacing alphabet $\Sigma$ with $\Sigma^{t}$ via power graphs; quantum states cannot be grouped into tensored subsystems without violating Hamiltonian locality.
- *Arora-Safra Low-Degree Testing:* Requires polynomial evaluation tables that verifiers can read repeatedly without destroying the witness.

### 10. Concrete Micro-Conjectures & Intermediate Stepping Stones
- **Micro-Conjecture 10.1 (Commuting QPCP)**: Approximating the ground state energy of **commuting** 4-local Hamiltonians within constant relative error $\varepsilon_0$ is NP-complete.
- **Micro-Conjecture 10.2 (Asymptotically Good $q\text{-LTC}$)**: There exists a family of stabilizer codes with dimension $k = \Theta(n)$, distance $d = \Theta(n)$, and locality $O(1)$ that is an asymptotically good quantum locally testable code with linear soundness.

### 11. Necessary Advanced Mathematical Machinery & Prerequisites
Quantum mechanics, stabilizer formalism, local Hamiltonians, QMA complexity, algebraic topology, cellular chain complexes, high-dimensional expanders, coboundary expansion, and Ramanujan complexes.

### 12. Required Computational Models & Axiomatic Assumptions
Quantum Turing machine / Quantum Circuit model with unitary gates and projective measurements; QMA verifier interactive proof system.

### 13. Verified Bibliographic Anchors
- `[arora1998proof]`: Arora et al. (J. ACM 1998), DOI: [`10.1145/278298.278306`](https://doi.org/10.1145/278298.278306).
- `[panteleev2022asymptotically]`: Panteleev & Kalachev (STOC 2022), DOI: [`10.1145/3519935.3520017`](https://doi.org/10.1145/3519935.3520017).
- `[leverrier2022efficient]`: Leverrier & Zémor (FOCS 2022), DOI: [`10.1109/FOCS54457.2022.00117`](https://doi.org/10.1109/FOCS54457.2022.00117).
- `[anshu2023nlts]`: Anshu, Breuckmann, Nirkhe (STOC 2023), DOI: [`10.1145/3564246.3585114`](https://doi.org/10.1145/3564246.3585114).
- `[hsieh2025explicit]`: Hsieh, Lubotzky, Mohanty, Reiner, Rachel Yun Zhang (2025), arXiv: [`2504.15087`](https://arxiv.org/abs/2504.15087).

### 14. Curriculum & Workspace Cross-Links
- Level 5 Assignment: [`level-5-doctoral-thesis-assignments.md#assignment-10`](../phd-pathways/level-5-doctoral-thesis-assignments.md#assignment-10).
- Stage 03 Branch: [`03-beyond-tda/branches/04-quantum-computation-and-information/`](../../03-beyond-tda/branches/04-quantum-computation-and-information/README.md).
- Stage 04 Survey: [`04-research-frontier/research-areas/high-dimensional-expanders-and-coding-theory.md`](../research-areas/high-dimensional-expanders-and-coding-theory.md).

---

<a id="dossier-11-the-dynamic-optimality-conjecture-for-binary-search-trees"></a><span id="dossier-11-dynamic-optimality-conjecture-for-binary-search-trees"></span>
## Dossier 11: The Dynamic Optimality Conjecture for Binary Search Trees

### 1. Title & Classification
- **Formal Title**: The Dynamic Optimality Conjecture for Self-Adjusting Binary Search Trees (Splay Trees and Geometric GreedyBST) in the Rotation Pointer-Machine Model.
- **Classification**: Frontier Research Challenge (Level 6). Primary Track: [`Track 4 — Modern Data Structures, Online Optimization & Amortization`](../phd-pathways/README.md#track-4-modern-data-structures-online-optimization--amortization) & [`00.02 Data Structures`](../../00-prerequisites/data-structures/README.md).

### 2. Precise Mathematical Problem Formulation
Let $[n] = \{1, 2, \dots, n\}$ be a static universe of totally ordered keys and let $X = (x_1, x_2, \dots, x_m) \in [n]^m$ be an online sequence of search requests with $m \ge n$. In the **Binary Search Tree (BST) rotation model** (`[wilber1989lower]`, `[demaine2007dynamic]`), an algorithm starts with an initial BST $T_0$ on $[n]$ and serves request $x_t$ at time $t$ by executing a sequence of unit-cost tree operations (moving a single finger from parent to child, child to parent, or performing a rotation on an edge incident to the finger) that visits node $x_t$, producing tree $T_t$. Let $\mathrm{OPT}(X)$ denote the minimum total operation cost over all valid **offline** BST execution schedules serving $X$.
**The Dynamic Optimality Conjecture** (`[sleator1985self]`, `[demaine2009geometry]`): Does there exist an **online** BST algorithm $\mathcal{A}$ (and specifically, do Sleator–Tarjan **Splay Trees** or Demaine et al.'s online **GreedyBST**) satisfy:
$$\mathrm{Cost}_{\mathcal{A}}(X) \le O(\mathrm{OPT}(X) + n) \quad \text{for every access sequence } X \in [n]^m?$$

### 3. Historical Origin & Foundational Predecessors
- Static Optimal BSTs: Knuth (`[knuth1971optimum]`, Acta Informatica 1971) gave an $O(n^2)$ dynamic programming algorithm constructing the optimal static BST matching the Shannon entropy bound $O(m + \sum_{i=1}^n f_i \log(m/f_i))$ up to additive linear terms.
- Self-Adjusting Splay Trees: Sleator and Tarjan (`[sleator1985self]`, J. ACM 1985) introduced bottom-up splaying (`zig`, `zig-zig`, `zig-zag`), proved the Access Lemma, Static Optimality, Working-Set Theorem, and Balance Theorem, and conjectured that Splay Trees are $O(1)$-competitive with $\mathrm{OPT}(X)$ on all access sequences.
- Combinatorial Lower Bounds on $\mathrm{OPT}(X)$: Wilber (`[wilber1989lower]`, SICOMP 1989) proved two offline lower bounds—the **Interleave Bound** $\mathrm{IB}(P, X)$ relative to a fixed reference tree $P$ and the **Funnel Bound** $\mathrm{FB}(X)$.
- $O(\log\log n)$-Competitive Online BSTs: Demaine, Harmon, Iacono, and Pătrașcu (`[demaine2007dynamic]`, FOCS 2004 / SICOMP 2007) invented **Tango Trees**, partitioning the reference tree $P$ into preferred paths maintained via auxiliary balanced BSTs to achieve $O(\log\log n) \cdot \mathrm{OPT}(X)$.
- Geometric Arboral Satisfaction Dual: Demaine, Harmon, Iacono, Kane, and Pătrașcu (`[demaine2009geometry]`, SODA 2009) proved that valid BST executions on $X$ are in exact cost-preserving bijection with **arborally satisfied point sets** $S \supseteq P_X = \{(x_t, t)\}$ in $\mathbb{R}^2$, showing that Munro's offline greedy heuristic becomes an online BST algorithm (**GreedyBST**).

### 4. Known Structural Barriers & Impossibility Results
1. **The Reference-Tree Dependence of Wilber's First Bound**: Any fixed reference tree $P$ used in $\mathrm{IB}(P, X)$ can lose an $\Omega(\log\log n)$ factor against $\mathrm{OPT}(X)$ because an adversary can adaptively align accesses with the current tree topology of $\mathrm{OPT}$ while alternating across $P$. Thus, no algorithm that merely tracks a static reference tree (like Tango Trees) can break $O(\log\log n)$-competitiveness.
2. **Non-Tightness and Asymmetry of Known Lower Bounds**: While the signed-greedy / funnel / independent-rectangle lower bounds approximate $\mathrm{OPT}(X)$ within $O(\log\log n)$, constructing a single unified combinatorial lower bound $\mathrm{LB}(X) = \Theta(\mathrm{OPT}(X))$ that admits a local potential-function amortization for Splay or GreedyBST has resisted 40 years of attack.
3. **NP-Hardness of Exact Offline Arboral Point-Set Minimization**: Demaine et al. (`[demaine2009geometry]`) showed that finding the exact minimum-cardinality arborally satisfied superset for a general 2D point set (when multiple points share time coordinates) is NP-hard, blocking simple dynamic-programming characterizations of $\mathrm{OPT}(X)$.

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **Best Proven Online Competitive Ratio**: $O(\log\log n)$-competitive via **Tango Trees** (`[demaine2007dynamic]`), **Multi-Splay Trees** (Wang, Derryberry, Sleator, SODA 2006), and **Chain-Splay Trees** (Georgakopoulos 2008), which simultaneously achieve $O(\log n)$ amortized access time and $O(\log\log n)\,\mathrm{OPT}(X)$.
- **Special-Case $O(1)$-Optimality**: Splay Trees and GreedyBST satisfy the **Sequential Access Theorem** ($O(n)$ total time for $1, 2, \dots, n$, Tarjan 1985), the **Dynamic Finger Theorem** ($O(m + \sum_t \log(1 + |x_t - x_{t-1}|))$, Cole 2000), and $O(1)$-competitiveness on **deque sequences** and **pattern-avoiding (separable) permutation sequences** (Chalermsook et al., FOCS 2015; Goyal & Gupta, FOCS 2023).
- **Adjacent Breakthroughs in Instance/Universal Optimality**: Haeupler, Hladík, Rozhoň, Tarjan, and Tetěk (`[haeupler2024universally]`, FOCS 2024) established universal optimality for Dijkstra priority-queue structures, and Farach-Colton, Krapivin, and Kuszmaul (`[bender2024optimal]`, FOCS 2024) disproved Yao's open-addressing conjecture via Elastic Hashing.
- **Unresolved Frontier**: Improving the general online BST competitive ratio below $O(\log\log n)$, or proving $O(1)$-competitiveness for either Splay Trees or GreedyBST.

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: Static optimality, Working-Set property, Dynamic Finger Theorem, Sequential Access Theorem, $O(\log\log n)$-competitiveness of Tango / Multi-Splay trees (`[sleator1985self]`, `[demaine2007dynamic]`), and exact geometric equivalence between BST executions and arborally satisfied 2D point sets (`[demaine2009geometry]`).
- **Strictly Open**: Whether Splay Trees, GreedyBST, or *any* online rotation-based BST algorithm achieves $O(1)$-competitiveness on *all* access sequences $X \in [n]^m$; whether offline $\mathrm{OPT}(X)$ can be approximated within $O(1)$ in polynomial time.

### 7. Theoretical Impact & Structural Consequences
An affirmative proof of Dynamic Optimality would crown forty years of amortized data-structure theory, demonstrating that a completely parameter-free, stateless local heuristic (Splay or GreedyBST) automatically matches *every* conceivable tree-structured access pattern without knowing the pattern class in advance.

### 8. Plausible Research Attack Vectors & Candidate Machinery
1. **Forbidden 2D Permutation-Pattern Hierarchy on Arboral Point Sets**: Extend the pattern-avoidance framework of Chalermsook, Goswami, Kozma, Mehlhorn, and Saranurak (FOCS 2015): prove that GreedyBST's execution cost on $X$ is bounded by $O(m \cdot \alpha_k(n))$ whenever $P_X$ avoids a size-$k$ grid pattern, and bridge to general sequences via Marcus–Tardos extremal matrix decompositions.
2. **Smooth / Potential-Based Relaxation of Wilber's Funnel Bound**: Formulate an adaptive fractional packing LP over unsatisfied empty rectangles in $\mathbb{R}^2$ whose dual potential updates locally under horizontal GreedyBST sweeps.
3. **Learning-Augmented / Advice-Free Bootstrap**: Analyze how many bits of per-request lookahead advice suffice to reduce Tango Trees' $O(\log\log n)$ overhead to $O(1)$, then eliminate the advice via online regret minimization over reference-tree rotations.

### 9. Why Classical & Known Modern Paradigms Fail
- *Sleator–Tarjan Sum-of-Logs Potential $\Phi(T) = \sum_x \lfloor \log_2 s(x) \rfloor$:* Assigns static node weights $w(x)$; any static weight assignment is lower-bounded by static entropy $\Omega(\sum f_i \log(m/f_i))$, which can exceed dynamic $\mathrm{OPT}(X)$ by an $\Omega(\log n)$ factor (e.g., on sequential scans!).
- *Tango Preferred-Path Auxiliaries (`[demaine2007dynamic]`):* Pays $O(\log\log n)$ per preferred-child switch to search inside a depth-$O(\log n)$ balanced tree; flattening the auxiliary tree violates the BST rotation model.
- *Cell-Probe Predecessor Techniques (`[patrascu2006time]`):* Rely on word-level bit manipulation and hashing prohibited in the pointer-machine comparison-rotation BST model.

### 10. Concrete Micro-Conjectures & Intermediate Stepping Stones
- **Micro-Conjecture 11.1 (Equivalence of Splay and GreedyBST)**: There exists a universal constant $C > 0$ such that for every access sequence $X \in [n]^m$, $\frac{1}{C} \mathrm{Cost}_{\mathrm{GreedyBST}}(X) - O(n) \le \mathrm{Cost}_{\mathrm{Splay}}(X) \le C \cdot \mathrm{Cost}_{\mathrm{GreedyBST}}(X) + O(n)$.
- **Micro-Conjecture 11.2 (Polynomial-Time Offline $O(1)$-Approximation)**: The minimum cardinality of an arborally satisfied superset $S \supseteq P_X$ for a permutation point set $P_X$ can be approximated within a constant factor $O(1)$ in deterministic polynomial time via LP rounding over independent empty rectangles.

### 11. Necessary Advanced Mathematical Machinery & Prerequisites
Amortized potential analysis, extremal combinatorics on 0-1 matrices (Marcus–Tardos theorem, Davenport–Schinzel sequences), planar orthogonal range geometry, competitive online analysis, and information-theoretic entropy bounds.

### 12. Required Computational Models & Axiomatic Assumptions
Pointer-machine comparison-based Binary Search Tree model with unit-cost child/parent pointer traversals and single-edge tree rotations; no external arrays, bit-tricks, or hash tables permitted outside the single active BST.

### 13. Verified Bibliographic Anchors
- `[sleator1985self]`: Sleator & Tarjan (J. ACM 1985), DOI: [`10.1145/3828.3835`](https://doi.org/10.1145/3828.3835).
- `[wilber1989lower]`: Wilber (SICOMP 1989), DOI: [`10.1137/0218004`](https://doi.org/10.1137/0218004).
- `[demaine2007dynamic]`: Demaine, Harmon, Iacono, Pătrașcu (SICOMP 2007), DOI: [`10.1137/050630713`](https://doi.org/10.1137/050630713).
- `[demaine2009geometry]`: Demaine, Harmon, Iacono, Kane, Pătrașcu (SODA 2009), DOI: [`10.1137/1.9781611973068.55`](https://doi.org/10.1137/1.9781611973068.55).
- `[knuth1971optimum]`: Knuth (Acta Informatica 1971), DOI: [`10.1007/BF00264289`](https://doi.org/10.1007/BF00264289).
- `[patrascu2006time]`: Pătrașcu & Thorup (STOC 2006), DOI: [`10.1145/1132516.1132551`](https://doi.org/10.1145/1132516.1132551).
- `[bender2024optimal]`: Farach-Colton, Krapivin, Kuszmaul (FOCS 2024), DOI: [`10.1109/FOCS61266.2024.00045`](https://doi.org/10.1109/FOCS61266.2024.00045).

### 14. Curriculum & Workspace Cross-Links
- Level 5 Assignment: [`level-5-doctoral-thesis-assignments.md#assignment-11`](../phd-pathways/level-5-doctoral-thesis-assignments.md#assignment-11).
- Stage 00 Core: [`00-prerequisites/data-structures/`](../../00-prerequisites/data-structures/README.md).
- Stage 04 Survey: [`04-research-frontier/research-areas/modern-data-structures-and-online-optimization.md`](../research-areas/modern-data-structures-and-online-optimization.md).

---

<a id="dossier-12-khot-s-unique-games-conjecture-and-optimal-inapproximability"></a><span id="dossier-12-unique-games-conjecture-and-grassmann-expansion"></span>
## Dossier 12: Khot's Unique Games Conjecture and Optimal Inapproximability

### 1. Title & Classification
- **Formal Title**: Khot's Unique Games Conjecture (UGC), Perfect vs. Imperfect Completeness in Grassmann Expansion, and the Subexponential Sum-of-Squares Frontier.
- **Classification**: Frontier Research Challenge (Level 6). Primary Track: [`02.03 Convex Hierarchies, SDP & Sum-of-Squares`](../../02-advanced-tda/convex-hierarchies-sdp-and-sos/README.md) & [`01.08 Approximation Algorithms`](../../01-core-tda/approximation-algorithms/README.md).

### 2. Precise Mathematical Problem Formulation
A **Unique Game** instance $\mathcal{G} = (G=(V, E), [k], \{\pi_e\}_{e \in E})$ consists of a regular constraint graph $G$, an alphabet $[k] = \{1, \dots, k\}$, and a bijection $\pi_e: [k] \to [k]$ for every directed edge $e = (u, v) \in E$. The value of $\mathcal{G}$ is the maximum fraction of constraints satisfied by any vertex labeling $\sigma: V \to [k]$:
$$\mathrm{val}(\mathcal{G}) = \max_{\sigma: V \to [k]} \frac{1}{|E|} \sum_{e=(u, v) \in E} \mathbf{1}\big\{\pi_e(\sigma(u)) = \sigma(v)\big\}.$$
**Khot's Unique Games Conjecture (`[khot2002power]`, STOC 2002)**: For every pair of constants $\varepsilon, \delta > 0$, there exists a sufficiently large constant alphabet size $k = k(\varepsilon, \delta) \in \mathbb{N}$ such that deciding whether a Unique Game instance $\mathcal{G}$ over alphabet $[k]$ satisfies $\mathrm{val}(\mathcal{G}) \ge 1 - \varepsilon$ or $\mathrm{val}(\mathcal{G}) \le \delta$ is **NP-hard**.

### 3. Historical Origin & Foundational Predecessors
- The Classical PCP Theorem: Arora, Lund, Motwani, Sudan, and Szegedy (`[arora1998proof]`, FOCS 1992 / J. ACM 1998) and Dinur (`[dinur-pcp-2007]`, J. ACM 2007) proved the PCP Theorem, leading to Håstad's optimal $7/8 + \varepsilon$ inapproximability for Max-3SAT and $1/2 + \varepsilon$ for Max-3XOR.
- The Goemans–Williamson SDP Gap: Goemans and Williamson (`[goemans1995improved]`, J. ACM 1995) achieved $\alpha_{\mathrm{GW}} \approx 0.878567$ for Max-Cut via hyperplane rounding, while classical PCP reductions stopped at $16/17 \approx 0.941$.
- Formulation of UGC & Optimal CSP Dichotomy: Subhash Khot (`[khot2002power]`, STOC 2002) formulated UGC; Khot, Kindler, Mossel, and O'Donnell (SIAM J. Comput. 2007) proved UGC implies $\alpha_{\mathrm{GW}}$ is optimal for Max-Cut; and Raghavendra (STOC 2008) proved that under UGC, the basic SDP relaxation achieves the exact optimal approximation ratio for *every* Constraint Satisfaction Problem (CSP).
- The 2-to-2 Games Breakthrough: Khot, Minzer, and Safra (`[khot2018pseudorandom]`, FOCS 2018) and Dinur, Khot, Kindler, Minzer, and Safra (`[dinur2023pseudorandom]`, Annals of Math 2023) proved the **2-to-2 Games Theorem with Imperfect Completeness** ($\mathrm{val} \ge 1/2 - \varepsilon$ vs. $\le \delta$ is NP-hard), characterizing all non-expanding subsets of the Grassmann graph $\mathrm{Gr}(\mathbb{F}_2^n, \ell)$.

### 4. Known Structural Barriers & Impossibility Results
1. **The Perfect-Completeness Barrier for 1-to-1 Bijections**: In a 1-to-1 Unique Game, given a connected component and a single vertex's label $\sigma(u) \in [k]$, every other vertex's label along a spanning tree is uniquely forced in $O(|V| + |E|)$ time! Thus, Unique Games with *exact* completeness $\mathrm{val}(\mathcal{G}) = 1$ is in $\mathrm{P}$ via simple BFS propagation. Any NP-hardness reduction for UGC must inherently sacrifice perfect completeness ($1 - \varepsilon < 1$), whereas classical Outer-PCP + Inner-Long-Code reductions lose a constant factor (dropping completeness to $1/2 - \varepsilon$ in the Grassmann 2-to-2 reduction) whenever they enforce 1-to-1 consistency.
2. **The Subexponential Algorithm Barrier (`Arora–Barak–Steurer` 2010)**: Arora, Barak, and Steurer (FOCS 2010) proved that $(1-\varepsilon, \delta)$-Unique Games can be solved in subexponential time $\exp(k \cdot n^{O(\varepsilon^{1/3})})$ via spectral threshold rank and subspace enumeration. By contrast, NP-complete problems like 3-SAT and $(1-\varepsilon, \delta)$-Max-3XOR require $2^{\Omega(n)}$ time under the Exponential Time Hypothesis (ETH). Consequently, any polynomial-time reduction from 3-SAT of size $N$ to Unique Games of size $n$ with completeness $1-\varepsilon$ **must blow up the instance size to $n \ge N^{\Omega(1/\varepsilon^{1/3})}$** if ETH holds!
3. **High-Degree Sum-of-Squares (SoS) Refutation of Candidate Hard Instances**: Every known candidate family of integrality-gap instances for Unique Games—including the Khot–Vishnoi noisy hypercube and Short-Code Grassmann instances—is solved by $n^{o(1)}$ or $\mathrm{poly}(\log n)$ rounds of the Lasserre / Sum-of-Squares SDP hierarchy (Barak, Raghavendra, Steurer, FOCS 2011; Barak et al., STOC 2012).

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **Resolved Half-UGC (2-to-2 Games)**: Distinguishing $(1/2 - \varepsilon)$-satisfiable 2-to-2 (or 2-to-1) games from $\delta$-satisfiable instances is unconditionally NP-hard (`[khot2018pseudorandom]`, `[dinur2023pseudorandom]`), unconditionally implying $(\sqrt{2}-\varepsilon)$-inapproximability of Vertex Cover and new hardness for Khot's $k$-coloring problems.
- **Best Algorithmic Upper Bound**: Subexponential $2^{n^{O(\varepsilon^{1/3})}}$ deterministic/randomized time (Arora–Barak–Steurer 2010) and polynomial-time $O(\sqrt{\log n})$-approximation on expanders (`[arora2009expander]`).
- **Unresolved Frontier**: Whether full $(1-\varepsilon, \delta)$ 1-to-1 Unique Games is NP-hard, or admits a polynomial-time (or quasi-polynomial $n^{\mathrm{polylog}(n)}$) algorithm via Sum-of-Squares.

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: The 2-to-2 Games Conjecture with imperfect completeness ($1/2 - \varepsilon$ vs. $\delta$) is a proven theorem (`[dinur2023pseudorandom]`). Equivalence between UGC and optimal SDP inapproximability for all CSPs is proven (Raghavendra STOC 2008).
- **Strictly Open**: Full $(1-\varepsilon, \delta)$-Unique Games Conjecture; $(2-\varepsilon)$ NP-hardness of Vertex Cover; $0.87856\dots$ unconditional NP-hardness of Max-Cut; whether degree-$O(1)$ or degree-$\mathrm{polylog}(n)$ Sum-of-Squares refutes UGC.

### 7. Theoretical Impact & Structural Consequences
Resolving UGC either way reshapes theoretical computer science:
- **If UGC is True**: A single elementary semidefinite program (`[goemans1995improved]`, Raghavendra 2008) is the mathematically ultimate polynomial-time approximation algorithm for all constraint satisfaction problems.
- **If UGC is False**: The Sum-of-Squares hierarchy (`[blekherman2012semidefinite]`) or high-dimensional spectral subspace methods yield dramatic new algorithmic breakthroughs for Max-Cut, Sparsest Cut (`[arora2009expander]`), and graph partitioning beyond classical spectral barriers.

### 8. Plausible Research Attack Vectors & Candidate Machinery
1. **High-Dimensional Coboundary & Grassmannian HDX Gap Amplification**: Replace the flat Grassmann consistency test of `[dinur2023pseudorandom]` with a multi-layered cosystolic/coboundary expander over symplectic or Bruhat–Tits buildings where local 1-to-1 affine permutations survive Gaussian noise without losing the $1/2$ completeness fraction.
2. **Degree-$O(\log n)$ Sum-of-Squares Algorithmic Refutation via Global Correlation Rounding**: Prove that on graphs whose threshold rank at eigenvalue $1 - O(\varepsilon)$ exceeds $n^\delta$, conditioning degree-$d$ SoS pseudo-expectations on $O(d)$ anchor seeds collapses global mutual information below $\delta$ in $n^{O(\log k / \varepsilon)}$ time.
3. **Hardness from Average-Case / Planted Short-Code Hypotheses**: Construct candidate hard Unique Games instances over non-abelian group representations that evade noisy-hypercube Fourier concentration while fooling degree-$n^\delta$ SoS pseudo-expectations.

### 9. Why Classical & Known Modern Paradigms Fail
- *Dinur's Expander Gap Amplification (`[dinur-pcp-2007]`):* Amplifies $\varepsilon$ to $1-\delta$ by taking $t$-step graph walks, which increases the alphabet to $[k]^t$ and turns 1-to-1 bijections into $k^{t-1}$-to-$k^{t-1}$ many-to-many relations, destroying the Unique Game property!
- *Long Code / Reed–Muller PCPs (`[arora1998proof]`):* Require multi-query linearity/low-degree checks ($q \ge 3$ queries), whereas Unique Games permits only $q = 2$ queries with a bijective constraint.
- *Grassmann 2-to-2 Test (`[khot2018pseudorandom]`):* Achieves 2-to-2 relations because two $\ell$-subspaces differing in a codimension-1 intersection admit 2 affine extensions; forcing 1-to-1 collapses the test to a global linear system solvable by Gaussian elimination.

### 10. Concrete Micro-Conjectures & Intermediate Stepping Stones
- **Micro-Conjecture 12.1 (2-to-1 / 2-to-2 Games vs. Imperfect-Completeness UGC)**: It is NP-hard to distinguish whether a 2-to-2 Game instance has completeness $1$ vs. soundness $\le \delta$ (whereas Dinur–Khot–Kindler–Minzer–Safra proved the $(1/2-\varepsilon, \delta)$ 2-to-2 Games Theorem giving $\sqrt{2}-\varepsilon$ Vertex Cover hardness, and $(1-\varepsilon, \delta)$ UGC would immediately imply $2 - \varepsilon$ Vertex Cover hardness!).
- **Micro-Conjecture 12.2 (Degree-4 SoS Integrality Gap for Unique Games)**: There exists an explicit family of Unique Game instances $\mathcal{G}_n$ with $\mathrm{val}(\mathcal{G}_n) \le \delta$ for which the degree-$4$ (and degree-$\log n$) Sum-of-Squares relaxation has value $\ge 1 - \varepsilon$.

### 11. Necessary Advanced Mathematical Machinery & Prerequisites
Fourier analysis on Boolean hypercubes and Grassmannians, hypercontractivity (Bonami–Beckner and non-commutative extensions), Gaussian noise stability (Mossel's Invariance Principle), semidefinite programming duality, and Lasserre / Sum-of-Squares pseudo-expectations (`[blekherman2012semidefinite]`).

### 12. Required Computational Models & Axiomatic Assumptions
Standard polynomial-time many-one / randomized Karp reductions; Exponential Time Hypothesis (`[impagliazzo2001complexity]`) as a structural constraint on reduction size blowups.

### 13. Verified Bibliographic Anchors
- `[khot2002power]`: Khot (STOC 2002), DOI: [`10.1145/509907.510017`](https://doi.org/10.1145/509907.510017).
- `[khot2018pseudorandom]`: Khot, Minzer, Safra (FOCS 2018), DOI: [`10.1109/FOCS.2018.00009`](https://doi.org/10.1109/FOCS.2018.00009).
- `[dinur2023pseudorandom]`: Dinur, Khot, Kindler, Minzer, Safra (Annals of Math 2023), DOI: [`10.4007/annals.2023.198.1.1`](https://doi.org/10.4007/annals.2023.198.1.1).
- `[goemans1995improved]`: Goemans & Williamson (J. ACM 1995), DOI: [`10.1145/227683.227684`](https://doi.org/10.1145/227683.227684).
- `[arora1998proof]`: Arora, Lund, Motwani, Sudan, Szegedy (J. ACM 1998), DOI: [`10.1145/278298.278306`](https://doi.org/10.1145/278298.278306).
- `[dinur-pcp-2007]`: Dinur (J. ACM 2007), DOI: [`10.1145/1255443.1255453`](https://doi.org/10.1145/1255443.1255453).
- `[blekherman2012semidefinite]`: Blekherman, Parrilo, Thomas (SIAM 2012), DOI: [`10.1137/1.9781611972290`](https://doi.org/10.1137/1.9781611972290).
- `[arora2009expander]`: Arora, Rao, Vazirani (J. ACM 2009), DOI: [`10.1145/1502793.1502794`](https://doi.org/10.1145/1502793.1502794).

### 14. Curriculum & Workspace Cross-Links
- Level 5 Assignment: [`level-5-doctoral-thesis-assignments.md#assignment-12`](../phd-pathways/level-5-doctoral-thesis-assignments.md#assignment-12).
- Stage 02 Core: [`02-advanced-tda/convex-hierarchies-sdp-and-sos/`](../../02-advanced-tda/convex-hierarchies-sdp-and-sos/README.md).
- Stage 01 Core: [`01-core-tda/approximation-algorithms/`](../../01-core-tda/approximation-algorithms/README.md).

---

<a id="dossier-13-deterministic-polynomial-identity-testing-and-algebraic-circuit-lower-bounds"></a><span id="dossier-13-deterministic-polynomial-identity-testing-and-circuit-lower-bound-equivalence"></span>
## Dossier 13: Deterministic Polynomial Identity Testing and Algebraic Circuit Lower Bounds

### 1. Title & Classification
- **Formal Title**: Deterministic Polynomial-Time Polynomial Identity Testing ($\mathrm{PIT} \in \mathrm{P}$), the Kabanets–Impagliazzo Hardness-to-Randomness Equivalence, and Valiant's $\mathrm{VP}$ vs. $\mathrm{VNP}$ Problem.
- **Classification**: Frontier Research Challenge (Level 6). Primary Track: [`Track 5 — Complexity Barriers, Circuit Lower Bounds & Meta-Complexity`](../phd-pathways/README.md#track-5-complexity-barriers-circuit-lower-bounds--meta-complexity) & [`01.09 Randomized Algorithms`](../../01-core-tda/randomized-algorithms/README.md).

### 2. Precise Mathematical Problem Formulation
Let $\mathbb{F}$ be a field (e.g., $\mathbb{Q}$ or $\mathbb{F}_q$) and let $C$ be an $n$-variate arithmetic circuit of size $s$ over $(\mathbb{F}, +, \times)$ computing a polynomial $P_C(x_1, \dots, x_n) \in \mathbb{F}[x_1, \dots, x_n]$ of formal degree $d \le \mathrm{poly}(s)$.
- **White-Box PIT**: Given the explicit circuit DAG $C$, decide deterministically in $\mathrm{poly}(n, s, \log d)$ field/bit operations whether $P_C(x_1, \dots, x_n) \equiv 0$ (the zero polynomial in $\mathbb{F}[x_1, \dots, x_n]$).
- **Black-Box PIT (Hitting Set Construction)**: Given only $(n, s, d)$ and evaluation oracle access to $P_C$, deterministically construct in $\mathrm{poly}(n, s, d)$ time a hitting set $\mathcal{H} \subseteq \mathbb{F}^n$ of cardinality $|\mathcal{H}| \le \mathrm{poly}(n, s, d)$ such that every non-zero $P_C$ satisfies $P_C(\vec{\alpha}) \ne 0$ for at least one $\vec{\alpha} \in \mathcal{H}$.

### 3. Historical Origin & Foundational Predecessors
- Randomized $\mathrm{coRP}$ Algorithm: DeMillo–Lipton (1978), Zippel (1979), and Schwartz (`[schwartz1980fast]`, J. ACM 1980) proved that evaluating $P_C$ on random points from $S^n$ ($|S| = 2d$) errs with probability $\le 1/2$.
- Valiant's Algebraic Complexity Classes: Leslie Valiant (`[valiant1979complexity]`, TCS 1979) introduced $\mathrm{VP}$ (polynomially bounded degree and circuit size, captured by symbolic determinants via completeness of $\det$) and $\mathrm{VNP}$ (captured by the matrix permanent $\mathrm{perm}_n$), conjecturing $\mathrm{VP} \ne \mathrm{VNP}$.
- The Kabanets–Impagliazzo Equivalence: Kabanets and Impagliazzo (`[kabanets2004derandomizing]`, STOC 2003 / Comput. Complex. 2004) proved that derandomizing PIT is **necessary and sufficient** for proving circuit lower bounds: white-box $\mathrm{PIT} \in \mathrm{NSUBEXP}$ implies $(\mathrm{NEXP} \not\subseteq \mathrm{P}/\mathrm{poly}) \lor (\mathrm{perm} \notin \mathrm{VP})$, and black-box $\mathrm{PIT} \in \mathrm{P}$ for degree-$d$ size-$s$ circuits is equivalent to explicit multivariate polynomials requiring arithmetic circuits of superpolynomial size!
- Low-Depth Breakthroughs (2021–2025): Limaye, Srinivasan, and Tavenas (`[limaye2021superpolynomial]`, FOCS 2021) proved the first superpolynomial lower bounds against general constant-depth arithmetic circuits ($\Sigma\Pi\Sigma$ and $\Delta_d$) over characteristic zero; Andrews and Wigderson (`[andrews2024constant]`, FOCS 2024) showed polynomial GCD, resultant, and matrix determinant/nullspace lie in constant-depth $\mathrm{AC}^0_{\mathbb{F}}$; and Andrews (`[andrews2025algebraic]`, CCC 2025) constructed unconditional $\mathrm{VNC}^0$-computable hitting set generators for constant-depth arithmetic circuits.

### 4. Known Structural Barriers & Impossibility Results
1. **The Kabanets–Impagliazzo Lower-Bound Barrier (`[kabanets2004derandomizing]`)**: One *cannot* design a deterministic polynomial-time (or even subexponential-time) algorithm for PIT without simultaneously proving a flagship complexity lower bound ($\mathrm{NEXP} \not\subseteq \mathrm{P}/\mathrm{poly}$ or $\mathrm{VP} \ne \mathrm{VNP}$) that has resisted proof since 1979!
2. **Depth-3 and Depth-4 Chasm (Agrawal–Vinay 2008 & Koiran 2012)**: Unlike boolean circuits where $\mathrm{AC}^0$ is exponentially weaker than $\mathrm{P}/\mathrm{poly}$, Agrawal and Vinay (FOCS 2008) proved a **Depth Reduction Chasm** for arithmetic circuits: any size-$\mathrm{poly}(n)$ degree-$n$ arithmetic circuit of arbitrary depth can be compressed into a **depth-4 $\Sigma\Pi\Sigma\Pi$ circuit** (or depth-3 $\Sigma\Pi\Sigma$ over characteristic zero, Gupta–Kamath–Kayal–Saptharishi 2016) of subexponential size $n^{O(\sqrt{n})}$! Thus, subexponential-time black-box PIT for just **depth-4 $\Sigma\Pi\Sigma\Pi$ circuits** immediately yields $\mathrm{VP} \ne \mathrm{VNP}$ and derandomizes *all* of $\mathrm{VP}$!
3. **Geometric Complexity Theory (GCT) Occurrence-Obstruction Failure (`[burgisser2019no]`)**: Mulmuley and Sohoni proposed separating $\mathrm{VP}$ from $\mathrm{VNP}$ by finding irreducible $\mathrm{GL}_{m^2}$-representations occurring in the coordinate ring of the permanent orbit closure $\overline{\mathrm{GL}_{m^2} \cdot x_1^{m-n}\mathrm{perm}_n}$ but vanishing in the determinant orbit closure $\overline{\mathrm{GL}_{m^2} \cdot \det_m}$. Bürgisser, Ikenmeyer, and Panova (`[burgisser2019no]`, FOCS 2016 / JAMS 2019) proved unconditionally that **no such occurrence obstructions exist** for $m \ge n^{25}$, forcing GCT to analyze exact representation *multiplicities* (#P-hard Kronecker/plethysm coefficients).

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **Randomized Upper Bound**: $O(s)$ arithmetic operations in $\mathrm{coRP}$ using $n$ random field elements (`[schwartz1980fast]`).
- **Resolved Special-Class Deterministic PIT**:
  - Sparse polynomials ($\Sigma\Pi$, Klivans–Spielman 2001): $\mathrm{poly}(n, s, d)$ deterministic black-box PIT.
  - Depth-3 $\Sigma\Pi\Sigma(k)$ circuits with bounded top fan-in $k$ (Kayal–Saxena 2007; Saxena–Seshadhri 2012): $\mathrm{poly}(n, d^k)$ deterministic PIT.
  - Read-Once Oblivious Algebraic Branching Programs (ROABPs, Raz–Shpilka 2005; Forbes–Shpilka 2013): $\mathrm{poly}(n, w, d)$ white-box and $n^{O(\log n)}$ black-box PIT.
  - Constant-depth low-individual-degree circuits ($\mathrm{char} = 0$): Subexponential hitting sets via `[limaye2021superpolynomial]` and $\mathrm{VNC}^0$-computable HSGs via `[andrews2025algebraic]`.
- **Unresolved Frontier**: Polynomial-time (or $2^{n^{o(1)}}$-time) deterministic PIT for general depth-3 $\Sigma\Pi\Sigma$, depth-4 $\Sigma\Pi\Sigma\Pi$, general Algebraic Branching Programs (ABPs / symbolic determinants), or general arithmetic circuits.

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: Equivalence between derandomizing PIT and circuit lower bounds (`[kabanets2004derandomizing]`); superpolynomial lower bounds and hitting sets for constant-depth arithmetic circuits in characteristic zero (`[limaye2021superpolynomial]`, `[andrews2025algebraic]`); constant-depth circuits for polynomial GCD/resultant (`[andrews2024constant]`); impossibility of GCT occurrence obstructions (`[burgisser2019no]`).
- **Strictly Open**: Whether $\mathrm{PIT} \in \mathrm{P}$ (or $\mathrm{PIT} \in \mathrm{SUBEXP}$); whether $\mathrm{VP} \ne \mathrm{VNP}$; whether deterministic polynomial-time algorithms exist for bipartite perfect matching in parallel $\mathrm{NC}$ (Fenner–Gurjar–Thierauf 2016 gave quasi-NC $O(\log^2 n)$ time and $n^{O(\log n)}$ processors via isolation, leaving true $\mathrm{NC}$ open).

### 7. Theoretical Impact & Structural Consequences
Proving $\mathrm{PIT} \in \mathrm{P}$ would simultaneously resolve one of the deepest derandomization questions in computer science (derandomizing symbolic determinant matching, primality/factoring identities, and algebraic graph algorithms) AND establish superpolynomial lower bounds for the permanent ($\mathrm{VP} \ne \mathrm{VNP}$) or boolean circuits ($\mathrm{NEXP} \not\subseteq \mathrm{P}/\mathrm{poly}$).

### 8. Plausible Research Attack Vectors & Candidate Machinery
1. **Lopsided Shifted Partial-Derivative Measures for Depth-4 $\Sigma\Pi\Sigma\Pi$**: Strengthen the set-multilinearization and relative-rank measure of Limaye, Srinivasan, and Tavenas (`[limaye2021superpolynomial]`) from $2^{n^\varepsilon}$ lower bounds to $n^{\omega(\sqrt{n})}$ at depth 4, crossing the Agrawal–Vinay depth-reduction threshold to separate $\mathrm{VP}$ from $\mathrm{VNP}$.
2. **Algebraic Natural Proofs Evasion & Meta-Complexity**: Unlike boolean Natural Proofs (`[razborov1997natural]`), the existence of "Algebraic Natural Proofs" barriers remains unproved; designing white-box meta-algorithms that exploit the circuit DAG structure of $C$ (via Baur–Strassen Jacobian rank and Andrews–Wigderson Newton iteration `[andrews2024constant]`) could achieve white-box PIT without black-box hitting sets.
3. **Geodesic Convex Optimization & Brascamp–Lieb Scaling (Operator Sinkhorn)**: Generalize Garg, Gurvits, Oliveira, and Wigderson's (FOCS 2016 / J. ACM 2020) deterministic operator-scaling algorithm for non-commutative rational identity testing ($\text{ Edmonds' problem } \in \mathrm{P}$) to commutative symbolic determinants via geometric group invariants.

### 9. Why Classical & Known Modern Paradigms Fail
- *Naive Polynomial Expansion:* An $n$-variate degree-$d$ polynomial has $\binom{n+d}{d}$ monomials; expanding the circuit takes exponential time.
- *Univariate Kronecker Substitution ($x_i \mapsto t^{(d+1)^{i-1}}$):* Preserves non-zeroness but inflates the univariate degree to $(d+1)^n$, requiring exponentially many evaluation points or exponential bit-length unless the polynomial is sparse.
- *Non-Commutative Operator Scaling (Garg et al. 2016):* Solves symbolic matrix singularity in deterministic polynomial time when variables **do not commute** ($x_i x_j \ne x_j x_i$), because non-commutativity prevents cross-term cancellations; commutative cancellations ($x_1 x_2 - x_2 x_1 = 0$) collapse the operator capacity lower bound!

### 10. Concrete Micro-Conjectures & Intermediate Stepping Stones
- **Micro-Conjecture 13.1 (Polynomial-Time Black-Box PIT for Read-Once ABPs)**: There exists a deterministic $\mathrm{poly}(n, w, d)$-time black-box hitting set generator for width-$w$, degree-$d$, $n$-variate Read-Once Oblivious Algebraic Branching Programs (improving Forbes–Shpilka's $n^{O(\log n)}$ quasi-polynomial bound to $\mathrm{poly}(n)$).
- **Micro-Conjecture 13.2 (Unconditional Depth-3 $\Sigma\Pi\Sigma$ Lower Bound Over Finite Fields)**: Prove a superpolynomial $n^{\omega(1)}$ size lower bound against general depth-3 $\Sigma\Pi\Sigma$ arithmetic circuits over finite fields $\mathbb{F}_q$ of fixed characteristic (matching `[limaye2021superpolynomial]` over characteristic zero).

### 11. Necessary Advanced Mathematical Machinery & Prerequisites
Algebraic geometry (Hilbert's Nullstellensatz, Noether normalization, resultants, Wronskians/Jacobians), representation theory of $\mathrm{GL}_n$, partial-derivative spaces (Nisan–Wigderson, shifted partial derivatives), and hardness-vs-randomness PRG constructions.

### 12. Required Computational Models & Axiomatic Assumptions
Arithmetic circuits and Algebraic Branching Programs (ABPs) over fields $\mathbb{F}$; Turing machine complexity classes $\mathrm{P}, \mathrm{coRP}, \mathrm{NP}, \mathrm{NEXP}$ and Valiant's classes $\mathrm{VP}, \mathrm{VNP}, \mathrm{VNC}^0$.

### 13. Verified Bibliographic Anchors
- `[schwartz1980fast]`: Schwartz (J. ACM 1980), DOI: [`10.1145/322217.322225`](https://doi.org/10.1145/322217.322225).
- `[kabanets2004derandomizing]`: Kabanets & Impagliazzo (Comput. Complex. 2004), DOI: [`10.1007/s00037-004-0182-6`](https://doi.org/10.1007/s00037-004-0182-6).
- `[valiant1979complexity]`: Valiant (TCS 1979), DOI: [`10.1016/0304-3975(79)90044-6`](https://doi.org/10.1016/0304-3975(79)90044-6).
- `[burgisser2019no]`: Bürgisser, Ikenmeyer, Panova (JAMS 2019), DOI: [`10.1090/jams/908`](https://doi.org/10.1090/jams/908).
- `[limaye2021superpolynomial]`: Limaye, Srinivasan, Tavenas (FOCS 2021), DOI: [`10.1109/FOCS52979.2021.00083`](https://doi.org/10.1109/FOCS52979.2021.00083).
- `[andrews2024constant]`: Andrews & Wigderson (FOCS 2024), DOI: [`10.1109/FOCS61266.2024.00138`](https://doi.org/10.1109/FOCS61266.2024.00138).
- `[andrews2025algebraic]`: Andrews (CCC 2025), arXiv: [`2505.10675`](https://arxiv.org/abs/2505.10675).

### 14. Curriculum & Workspace Cross-Links
- Level 5 Assignment: [`level-5-doctoral-thesis-assignments.md#assignment-13`](../phd-pathways/level-5-doctoral-thesis-assignments.md#assignment-13).
- Stage 01 Core: [`01-core-tda/randomized-algorithms/`](../../01-core-tda/randomized-algorithms/README.md).
- Stage 04 Survey: [`04-research-frontier/research-areas/complexity-barriers-and-circuit-lower-bounds.md`](../research-areas/complexity-barriers-and-circuit-lower-bounds.md).

---

<a id="dossier-14-existence-of-efx-allocations-for-general-monotone-valuations"></a><span id="dossier-14-efx-existence-for-four-or-more-agents"></span>
## Dossier 14: Existence of EFX Allocations for General Monotone Valuations ($n \ge 4$)

### 1. Title & Classification
- **Formal Title**: Universal Existence and Query/Computational Complexity of Complete Envy-Free up to Any Good (EFX) Allocations of Indivisible Goods for $n \ge 4$ Agents.
- **Classification**: Frontier Research Challenge (Level 6). Primary Branch: [`Branch 01 — Economics, Market Design & Fair Division`](../../03-beyond-tda/branches/01-economics-and-market-design/README.md) (`03.01.02`).

### 2. Precise Mathematical Problem Formulation
Let $N = \{1, 2, \dots, n\}$ be a set of $n \ge 4$ agents and $M = \{g_1, g_2, \dots, g_m\}$ be a set of $m$ indivisible goods. Each agent $i \in N$ possesses a monotone valuation function $v_i: 2^M \to \mathbb{R}_{\ge 0}$ satisfying $v_i(\emptyset) = 0$ and $v_i(S) \le v_i(T)$ whenever $S \subseteq T$ (in the primary benchmark case, $v_i$ is **additive**: $v_i(S) = \sum_{g \in S} v_i(\{g\})$ with $v_i(\{g\}) > 0$).
A **complete allocation** $\mathcal{A} = (A_1, A_2, \dots, A_n)$ is a partition of $M$ ($\bigsqcup_{i=1}^n A_i = M$, with zero discarded/charity items) that is **Envy-Free up to Any Good (EFX)** if for every pair of agents $i, j \in N$ and **every** good $g \in A_j$ with positive marginal value $v_i(A_j) - v_i(A_j \setminus \{g\}) > 0$:
$$v_i(A_i) \ge v_i(A_j \setminus \{g\}).$$
**The EFX Existence Conjecture (`[caragiannis2019unreasonable]`, `[plaut2020almost]`, `[chaudhury2020efx]`)**: Does a complete EFX allocation always exist for every $n \ge 4$ and every profile of additive (or general monotone) valuations $(v_1, \dots, v_n)$?

### 3. Historical Origin & Foundational Predecessors
- EF1 and Maximum Nash Welfare: Lipton, Markakis, Mossel, and Saberi (EC 2004) proved that **Envy-Free up to One Good (EF1)**—where *there exists* some $g \in A_j$ whose removal eliminates $i$'s envy—always exists for general monotone valuations via envy-graph cycle elimination. Caragiannis, Kurokawa, Moulin, Procaccia, Shah, and Wang (`[caragiannis2019unreasonable]`, EC 2016 / ACM TEAC 2019) proved that maximizing the **Nash Social Welfare** $\prod_{i=1}^n v_i(A_i)$ simultaneously achieves EF1 and Pareto Optimality, and introduced the strictly stronger **EFX** axiom.
- Resolution for $n = 2$ and Identical Valuations: Plaut and Roughgarden (`[plaut2020almost]`, SODA 2018 / SIDMA 2020) proved via the **leximin++ potential** that EFX always exists for $n$ agents with identical general monotone valuations (hence for $n=2$ agents with arbitrary monotone valuations via cut-and-choose).
- Resolution for $n = 3$ Additive Agents: Chaudhury, Garg, and Mehlhorn (`[chaudhury2020efx]`, EC 2020 / J. ACM 2024) proved that complete EFX allocations always exist for $n = 3$ agents with additive valuations!
- Partial EFX with Sublinear Charity: Chaudhury, Kavitha, Mehlhorn, and Sgouritsa (SODA 2020) showed partial EFX exists with at most $n-1$ unallocated "charity" goods (where no agent envies the charity pool), and Akrami, Alon, Chaudhury, Garg, Mehlhorn, and Mehta (`[akrami2023efx]`, EC 2023) simplified the $n=3$ proof and improved charity bounds via the **rainbow cycle number**.

### 4. Known Structural Barriers & Impossibility Results
1. **Non-Monotonicity of Social Welfare Potentials Beyond $n=3$**: For EF1, every step of Lipton et al.'s algorithm allocates a good to an unenvied source of the envy graph, monotonically increasing the vector of agent utilities $\vec{v}(\mathcal{A}) = (v_1(A_1), \dots, v_n(A_n))$. In EFX, maintaining the stronger invariant requires **champion-edge swaps** (where an agent exchanges their current bundle for a strict subset of an envied bundle plus unallocated pool items). For $n=3$, Chaudhury, Garg, and Mehlhorn (`[chaudhury2020efx]`) proved that a 3-component lexicographic potential $\Phi(\mathcal{A})$ can be made strictly increasing via careful case analysis of 3-vertex champion graphs. For $n \ge 4$, swapping along a champion cycle of length $\ge 2$ can simultaneously **decrease** one agent's utility while increasing another's, creating cyclic potential stalls!
2. **Failure of Maximum Nash Welfare and Leximin for Heterogeneous Valuations**: Neither the Maximum Nash Welfare allocation (`[caragiannis2019unreasonable]`) nor the global Leximin allocation satisfies EFX when $n \ge 3$ agents have distinct additive valuations (explicit 3-agent, 4-good counterexamples exist where every MNW and every Pareto-optimal allocation violates EFX!).
3. **Exponential Value-Query Lower Bound (`[plaut2020almost]`)**: Even for $n = 2$ agents with identical submodular valuations where EFX is guaranteed to exist, Plaut and Roughgarden (`[plaut2020almost]`) proved that finding an EFX allocation requires $\Omega(\exp(m))$ value oracle queries in the worst case! For $n=2$ additive agents, finding EFX is PLS-complete under local search dynamics (Goldberg, Hollender, Igarashi, Manurangsi, Suksompong 2023).

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **Complete EFX ($0$ Charity)**: Proven for $n = 2$ general monotone valuations (`[plaut2020almost]`), $n = 3$ additive (and nice-cancelable) valuations (`[chaudhury2020efx]`, `[akrami2023efx]`), and arbitrary $n$ when agents have at most 2 distinct valuation types or binary/2-value additive utilities $\{a, b\}$ (Amanatidis et al. 2021).
- **Partial EFX with Charity**: For general $n \ge 4$ monotone agents, partial EFX allocations exist with at most $n - 2$ unallocated goods (`[akrami2023efx]`), and sublinear $O(n^{2/3})$ charity under rainbow cycle bounds.
- **Approximate EFX**: Complete $(1 - \varepsilon)$-EFX with sublinear charity and complete $(\phi - 1) \approx 0.618$-EFX allocations exist for all $n$ (Plaut–Roughgarden 2020; Amanatidis, Markakis, Ntokos 2020).
- **Unresolved Frontier**: Exact complete EFX (zero charity, factor $1$) for **$n = 4$ additive agents** remains completely open!

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: EFX existence for $n \le 3$ additive agents (`[chaudhury2020efx]`), partial EFX with bounded charity (`[akrami2023efx]`), and proportional Participatory Budgeting up to one project (EJR-1) via the polynomial-time Method of Equal Shares (`[peters2020proportionality]`, `[peters2021proportional]`).
- **Strictly Open**: Complete EFX existence for $n = 4$ additive agents; complete EFX existence for $n = 3$ general monotone (non-additive) agents; polynomial-time algorithm for exact EFX even when $n = 3$ additive!

### 7. Theoretical Impact & Structural Consequences
Proving or refuting EFX for $n \ge 4$ will settle what Procaccia (CACM 2020) termed "fair division's most enigmatic open problem," determining whether discrete indivisible resource allocation admits an exact, uncompromising analogue of continuous cake-cutting envy-freeness without discarding resources.

### 8. Plausible Research Attack Vectors & Candidate Machinery
1. **Topological Fixed-Point / Sperner Reduction via Continuous Fractional Interpolations**: Embed discrete bundles into a simplicial complex of fractional allocations with bounded support size $\le n-1$; apply a discrete KKM / Scarf / PPA fixed-point theorem where EFX corresponds to zero-envy rounding of a competitive Fisher equilibrium with personalized virtual rebates.
2. **Rainbow Cycle Collapse via Multi-Tier Champion Graphs**: Extend Akrami et al.'s (`[akrami2023efx]`) most-envious-agent champion graph by tracking *second-order* champion edges that bound the number of backward utility drops across 4-agent swap chains.
3. **Computer-Assisted Extremal Search / SAT-Modulo-Theories for $n=4, m \le 12$**: Formulate the non-existence of EFX for $n=4$ as a quantified linear arithmetic formula over relative bundle orderings to either discover a finite counterexample or extract an inductive discharging invariant.

### 9. Why Classical & Known Modern Paradigms Fail
- *Lipton et al. Envy-Cycle Elimination:* Eliminates directed envy cycles by rotating entire bundles, which preserves EF1 when appending a single arbitrary good $g$ to a source agent, but appending $g$ can make the recipient's bundle strictly violate EFX if $g$ has tiny marginal value $v_i(g) \ll v_i(g_{\max})$!
- *Competitive Equilibrium from Equal Incomes (CEEI / Fisher Market):* Requires divisible goods or identical budgets; rounding fractional CEEI bundles can leave an agent envying another bundle even after removing its smallest item.
- *Rainbow Cycle Number (`[akrami2023efx]`):* Guarantees progress only while the unallocated pool $|P|$ exceeds the rainbow cycle threshold $R(d)$; once $|P| = 1$ and $n = 4$, no disjoint rainbow cycle is guaranteed to exist.

### 10. Concrete Micro-Conjectures & Intermediate Stepping Stones
- **Micro-Conjecture 14.1 (Complete EFX for $n=4$ Additive Agents)**: Every 4-agent instance with positive additive valuations admits a complete EFX allocation with $|P| = 0$ discarded goods.
- **Micro-Conjecture 14.2 (EFX with 1 Charity Good for All $n$)**: For every $n \ge 4$ and all monotone valuations, there exists a partial EFX allocation leaving at most **one** unallocated item ($|P| \le 1$) that no agent envies.

### 11. Necessary Advanced Mathematical Machinery & Prerequisites
Algorithmic game theory (`[nisan2007algorithmic]`, `[roughgarden2016twenty]`), directed graph theory (rainbow cycles, bipartite matchings, Hall's condition), combinatorial optimization, PLS/PPAD local-search complexity, and topological fixed-point theorems.

### 12. Required Computational Models & Axiomatic Assumptions
Exact Rational RAM for additive valuations $v_i(g) \in \mathbb{Q}_{>0}$; Value Oracle model (`[plaut2020almost]`) for general monotone valuations $v_i: 2^M \to \mathbb{R}_{\ge 0}$.

### 13. Verified Bibliographic Anchors
- `[caragiannis2019unreasonable]`: Caragiannis, Kurokawa, Moulin, Procaccia, Shah, Wang (ACM TEAC 2019), DOI: [`10.1145/3355902`](https://doi.org/10.1145/3355902).
- `[plaut2020almost]`: Plaut & Roughgarden (SIDMA 2020), DOI: [`10.1137/19M128362X`](https://doi.org/10.1137/19M128362X).
- `[chaudhury2020efx]`: Chaudhury, Garg, Mehlhorn (EC 2020), DOI: [`10.1145/3391403.3399511`](https://doi.org/10.1145/3391403.3399511).
- `[akrami2023efx]`: Akrami, Alon, Chaudhury, Garg, Mehlhorn, Mehta (EC 2023), DOI: [`10.1145/3580507.3597799`](https://doi.org/10.1145/3580507.3597799).
- `[aziz2017justified]`: Aziz, Brill, Conitzer, Elkind, Freeman, Walsh (Soc. Choice Welf. 2017), DOI: [`10.1007/s00355-016-1019-3`](https://doi.org/10.1007/s00355-016-1019-3).
- `[peters2020proportionality]`: Peters & Skowron (EC 2020), DOI: [`10.1145/3391403.3399465`](https://doi.org/10.1145/3391403.3399465).
- `[peters2021proportional]`: Peters, Pierczyński, Skowron (NeurIPS 2021), arXiv: [`2008.13276`](https://arxiv.org/abs/2008.13276).

### 14. Curriculum & Workspace Cross-Links
- Level 5 Assignment: [`level-5-doctoral-thesis-assignments.md#assignment-14`](../phd-pathways/level-5-doctoral-thesis-assignments.md#assignment-14).
- Stage 03 Branch: [`03-beyond-tda/branches/01-economics-and-market-design/`](../../03-beyond-tda/branches/01-economics-and-market-design/README.md).
- Python Baseline: [`03-beyond-tda/branches/01-economics-and-market-design/market_design.py`](../../03-beyond-tda/branches/01-economics-and-market-design/market_design.py).

---

<a id="dossier-15-asynchronous-byzantine-consensus-and-dag-bft-latency-barriers"></a>
## Dossier 15: Asynchronous Byzantine Consensus and DAG-BFT Latency Barriers

### 1. Title & Classification
- **Formal Title**: Tight Latency, Quadratic Word-Complexity, and Setup-Free Adaptive Security Barriers in Asynchronous and Uncertified DAG-Based Byzantine Fault-Tolerant Consensus.
- **Classification**: Frontier Research Challenge (Level 6). Primary Branch: [`Branch 03 — Distributed Systems & Consensus`](../../03-beyond-tda/branches/03-distributed-systems-and-consensus/README.md) (`03.03.02`).

### 2. Precise Mathematical Problem Formulation
Consider a distributed network of $n = 3f + 1$ processes, of which an adaptive adversary may corrupt up to $f < n/3$ Byzantine processes, communicating over asynchronous point-to-point authenticated channels (with unknown actual message delay $\delta$). A **State Machine Replication (SMR) / Validated Byzantine Agreement** protocol must satisfy:
1. **Safety (Agreement & External Validity)**: No two honest processes commit different values/logs, and any committed value satisfies an external validity predicate.
2. **Liveness (Termination)**: Every valid transaction proposed by an honest process is committed in finite expected rounds even under full asynchrony.
**The Frontier Question**: Does there exist an asynchronous (or hybrid optimistic-partial-synchrony + asynchronous-fallback) DAG-BFT protocol achieving:
- **Optimal Good-Case Commit Latency** of **$3\delta$ message delays** (matching the uncertified DAG bound of `[babel2025mysticeti]`),
- **Optimal Asynchronous Liveness** in **$O(1)$ expected rounds** and **$O(n^2)$ expected words** (`[abraham2019asymptotically]`),
against a **strongly adaptive adversary** (capable of after-the-fact message clawback or immediate corruption upon message transmission) **without trusted dealer setup** or $\Omega(n^3)$ distributed key generation per epoch?

### 3. Historical Origin & Foundational Predecessors
- FLP Impossibility: Fischer, Lynch, and Paterson (`[fischer1985impossibility]`, J. ACM 1985) proved that no deterministic protocol can achieve consensus in an asynchronous network even with a single crash failure ($f = 1$).
- Partial Synchrony & Classical Leader BFT: Dwork, Lynch, and Stockmeyer (`[dwork1988consensus]`, J. ACM 1988) circumvented FLP via partial synchrony (Global Stabilization Time, GST); Castro and Liskov (`[castro1999practical]`, OSDI 1999) designed PBFT ($O(n^2)$ normal-case, $O(n^3)$ view-change), and Yin et al. (`[hotstuff-2019]`, PODC 2019) introduced HotStuff achieving linear $O(n)$ view changes at the cost of a 3-phase ($6\delta$–$7\delta$) pipeline.
- Randomized Asynchronous BFT & VABA: Bracha (`[bracha1987asynchronous]`, Inf. Comput. 1987) introduced reliable broadcast reducing Byzantine faults to crash-like faults for $n \ge 3f+1$; Abraham, Malkhi, and Spiegelman (`[abraham2019asymptotically]`, PODC 2019) designed VABA, achieving asymptotically optimal $O(n^2)$ expected word complexity and $O(1)$ expected rounds using threshold signatures and a common coin.
- Certified to Uncertified DAG-BFT (2022–2025): Danezis, Kokoris-Kogias, Sonnino, and Spiegelman (`[danezis2022narwhal]`, EuroSys 2022) decoupled mempool dissemination from consensus in **Narwhal and Tusk**; Spiegelman et al. (`[spiegelman2022bullshark]`, CCS 2022) added a 2-round partially synchronous fast path in **Bullshark** ($6\delta$ commit latency due to 3-round vertex certificates); and Babel et al. (`[babel2025mysticeti]`, EuroSys/NDSS 2025) designed **Mysticeti**, stripping per-vertex certificates to commit blocks in **$3\delta$ message delays**!

### 4. Known Structural Barriers & Impossibility Results
1. **The Dolev–Reischuk Quadratic Communication Lower Bound ($\Omega(f^2) = \Omega(n^2)$)**: Dolev and Reischuk (J. ACM 1985) proved that *any* deterministic or randomized Byzantine agreement protocol tolerating $f = \Theta(n)$ faults must exchange $\Omega(n^2)$ messages/signatures in the worst case against an adaptive adversary that silences elected leaders. Even with threshold signatures, an adaptive adversary can corrupt $f$ leaders sequentially unless leader identity is hidden until after messages are delivered.
2. **The 3-Message-Delay Good-Case Latency Lower Bound for $n = 3f + 1$**: For $n = 3f + 1$ (as opposed to $n \ge 5f - 1$ fast-path protocols), committing a block in $2\delta$ delays while guaranteeing safety across asynchronous views/waves is impossible (Abraham et al., PODC 2021): $3\delta$ message delays (`Propose -> Vote -> Certify/Commit`, achieved by PBFT in normal case and Mysticeti `[babel2025mysticeti]` on uncertified DAGs) is a hard mathematical lower bound!
3. **The Uncertified Equivocation vs. Asynchronous Common-Coin Tension**: In certified DAGs (`[danezis2022narwhal]`, `[spiegelman2022bullshark]`), Bracha-style reliable broadcast ensures no two honest nodes accept different vertices `(r, p)`, making asynchronous common-coin wave elections straightforward. In uncertified DAGs (`[babel2025mysticeti]`), a Byzantine node can equivocate (`B1 != B2` at `(r, p)`), so honest nodes may observe different DAG topologies at round $r+1$ until round $r+2$ certificates form—complicating $O(1)$-round asynchronous common-coin fallback without re-introducing a $3\delta$ certification barrier!

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **Partially Synchronous Uncertified DAG Latency**: **$3\delta$ message delays** in the normal case and $O(1)$ amortized multi-leader commit throughput (`[babel2025mysticeti]`, EuroSys 2025).
- **Certified Hybrid DAG-BFT**: **$6\delta$ fast-path latency** ($2$ DAG rounds $\times 3\delta$ per certified vertex) and **$O(1)$ expected asynchronous rounds** with threshold coin (`[spiegelman2022bullshark]`, CCS 2022).
- **Asynchronous VABA Word Complexity**: **$O(n^2)$ expected words** and **$O(1)$ expected time** under trusted threshold key setup (`[abraham2019asymptotically]`, PODC 2019).
- **Unresolved Frontier**: Unifying uncertified $3\delta$ good-case latency with setup-free, adaptively secure $O(1)$-round asynchronous liveness and $O(n^2)$ worst-case expected words without trusted threshold cryptography.

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: FLP asynchronous deterministic impossibility (`[fischer1985impossibility]`); $O(n^2)$ expected word VABA under threshold setup (`[abraham2019asymptotically]`); 3-round uncertified DAG-BFT commit under partial synchrony (`[babel2025mysticeti]`).
- **Strictly Open**: Setup-free asynchronous VABA and uncertified DAG-BFT achieving $O(n^2)$ expected communication and $O(1)$ expected latency against *strongly adaptive* adversaries (or quantum-adaptive adversaries without pairings/trusted dealers); tight worst-case latency-communication trade-offs for uncertified DAG garbage collection under extended asynchronous partitions.

### 7. Theoretical Impact & Structural Consequences
Resolving the tension between uncertified $3\delta$-latency DAGs and setup-free asynchronous common coins directly governs next-generation high-throughput distributed ledgers, Geo-replicated financial state machines, and post-quantum fault-tolerant coordination engines.

### 8. Plausible Research Attack Vectors & Candidate Machinery
1. **Virtual Certified Overlay Inside Uncertified DAGs**: Run uncertified 1-delay round progression (`[babel2025mysticeti]`) continuously while interpreting every 3-round causal cone (`Round r -> r+1 -> r+2`) as a *virtual reliable-broadcast certificate*, feeding an asynchronous common-coin wave anchor selector over virtual cones with zero extra message delays!
2. **Information-Theoretic / Lattice-Based Asynchronous Common Coins via Graded Consensus**: Replace pairing-based BLS threshold common coins (which are broken by Shor's algorithm and require trusted/DKG setup) with post-quantum secret sharing or graded-agreement weak coins over the DAG causal history itself.
3. **Topological Sheaf / Simplicial Complex Invariants (`[herlihy-shavit-1999]`)**: Analyze uncertified DAG equivocation visibility graphs as 2-dimensional asynchronous protocol complexes to derive tight round bounds for simultaneous fast-path and asynchronous-fallback commit rules.

### 9. Why Classical & Known Modern Paradigms Fail
- *Monolithic Single-Leader BFT (`[castro1999practical]`, `[hotstuff-2019]`):* Couples data dissemination to the single leader's critical path, causing throughput collapse during leader rotation or tail-latency spikes.
- *Per-Vertex Certified DAGs (`[danezis2022narwhal]`, `[spiegelman2022bullshark]`):* Require 3 message delays (`Propose -> Echo/Ack -> Certificate`) just to advance the DAG by 1 round, forcing a $2$-round consensus wave to take $6\delta$ message delays!
- *Non-Adaptive Committee Subsampling ($O(n \operatorname{polylog} n)$ words):* Electing a $O(\log n)$-size committee fails against an adaptive adversary that corrupts the entire committee of size $\ll f$ the moment its members speak.

### 10. Concrete Micro-Conjectures & Intermediate Stepping Stones
- **Micro-Conjecture 15.1 (Uncertified Asynchronous Fallback in $6\delta$ Expected Time)**: An uncertified DAG-BFT protocol can simultaneously achieve $3\delta$ deterministic commit latency after GST and $O(1)$ expected message-delay commit latency during arbitrary asynchronous periods (before GST) with zero certificate messages on the fast path.
- **Micro-Conjecture 15.2 (Post-Quantum Setup-Free $O(n^2)$ VABA)**: There exists a Validated Asynchronous Byzantine Agreement protocol assuming only a Public-Key Infrastructure (PKI) and post-quantum collision-resistant hashes/signatures (no trusted dealer, no pairings) achieving $O(n^2 \operatorname{polylog} n)$ expected word complexity and $O(1)$ expected rounds against an adaptive adversary for $n = 3f + 1$.

### 11. Necessary Advanced Mathematical Machinery & Prerequisites
Distributed computing theory (`[fischer1985impossibility]`, `[dwork1988consensus]`), combinatorial quorum systems, martingale concentration on adversarial stopping trees, algebraic topology of asynchronous protocol complexes (`[herlihy-shavit-1999]`), and threshold / post-quantum cryptography.

### 12. Required Computational Models & Axiomatic Assumptions
Asynchronous message-passing model with authenticated point-to-point links; $n \ge 3f + 1$ processes with up to $f$ Byzantine faults; global stabilization time (GST) for optimistic partial-synchrony fast-path analysis.

### 13. Verified Bibliographic Anchors
- `[fischer1985impossibility]`: Fischer, Lynch, Paterson (J. ACM 1985), DOI: [`10.1145/3149.214121`](https://doi.org/10.1145/3149.214121).
- `[bracha1987asynchronous]`: Bracha (Inf. Comput. 1987), DOI: [`10.1016/0890-5401(87)90054-X`](https://doi.org/10.1016/0890-5401(87)90054-X).
- `[dwork1988consensus]`: Dwork, Lynch, Stockmeyer (J. ACM 1988), DOI: [`10.1145/42282.42283`](https://doi.org/10.1145/42282.42283).
- `[castro1999practical]`: Castro & Liskov (OSDI 1999), DOI: [`10.5555/296806.296824`](https://doi.org/10.5555/296806.296824).
- `[abraham2019asymptotically]`: Abraham, Malkhi, Spiegelman (PODC 2019), DOI: [`10.1145/3293611.3331612`](https://doi.org/10.1145/3293611.3331612).
- `[hotstuff-2019]`: Yin et al. (PODC 2019), DOI: [`10.1145/3293611.3331595`](https://doi.org/10.1145/3293611.3331595).
- `[danezis2022narwhal]`: Danezis, Kokoris-Kogias, Sonnino, Spiegelman (EuroSys 2022), DOI: [`10.1145/3492321.3519594`](https://doi.org/10.1145/3492321.3519594).
- `[spiegelman2022bullshark]`: Spiegelman, Giridharan, Sonnino, Kokoris-Kogias (CCS 2022), DOI: [`10.1145/3548606.3559361`](https://doi.org/10.1145/3548606.3559361).
- `[babel2025mysticeti]`: Babel et al. (EuroSys/NDSS 2025), arXiv: [`2310.14821`](https://arxiv.org/abs/2310.14821).
- `[herlihy-shavit-1999]`: Herlihy & Shavit (J. ACM 1999), DOI: [`10.1145/331524.331529`](https://doi.org/10.1145/331524.331529).

### 14. Curriculum & Workspace Cross-Links
- Level 5 Assignment: [`level-5-doctoral-thesis-assignments.md#assignment-15`](../phd-pathways/level-5-doctoral-thesis-assignments.md#assignment-15).
- Stage 03 Branch: [`03-beyond-tda/branches/03-distributed-systems-and-consensus/`](../../03-beyond-tda/branches/03-distributed-systems-and-consensus/README.md).
- Capstone Project: [`workspace/projects/03-distributed-consensus/`](../../workspace/projects/03-distributed-consensus/README.md).

---

<a id="dossier-16-super-polynomial-lower-bounds-for-ac0-p-frege-and-tc0-frege"></a><span id="dossier-16-propositional-proof-complexity-frege-and-extended-frege-lower-bounds"></span>
## Dossier 16: Super-Polynomial Lower Bounds for $\text{AC}^0[p]$-Frege, $\text{TC}^0$-Frege, and Extended Frege

### 1. Title & Classification
- **Formal Title**: Unconditional Super-Polynomial Proof-Size Lower Bounds for $\mathrm{AC}^0[p]$-Frege, $\mathrm{TC}^0$-Frege, Frege, and Extended Frege Propositional Proof Systems.
- **Classification**: Frontier Research Challenge (Level 6). Primary Branch: [`Branch 10 — Proof Complexity & Verifiable Computation`](../../03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/README.md) (`03.10.01`) & [`Track 5 — Complexity Barriers`](../phd-pathways/README.md#track-5-complexity-barriers-circuit-lower-bounds--meta-complexity).

### 2. Precise Mathematical Problem Formulation
In the **Cook–Reckhow framework (`[cook-reckhow-1979]`)**, a propositional proof system for $\mathrm{TAUT}$ (or equivalently, a refutation system for $\mathrm{UNSAT}$) is a polynomial-time computable function $P: \{0, 1\}^* \to \mathrm{TAUT}$. A **Frege system** operates over propositional formulas using a finite complete set of schematic axiom rules and Modus Ponens ($A, A \to B \vdash B$); restricting all proof lines to depth-$d$ formulas over $\{\land, \lor, \neg, \mathrm{MOD}_p\}$ defines **$\mathrm{AC}^0[p]$-Frege**, restricting proof lines to depth-$d$ threshold formulas defines **$\mathrm{TC}^0$-Frege**, and allowing extension axioms $e \leftrightarrow \Phi$ (abbreviating sub-formulas by new variables) defines **Extended Frege (EF)**.
**The Frontier Challenge**: Prove unconditionally that there exists a family of tautologies $\{\tau_n\}_{n \ge 1}$ of size $\mathrm{poly}(n)$ requiring super-polynomial proof size $S(\tau_n) \ge n^{\omega(1)}$ (or exponential size $2^{n^{\Omega(1)}}$) in:
1. **$\mathrm{AC}^0[p]$-Frege** (for any fixed prime $p$),
2. **$\mathrm{TC}^0$-Frege**, and ultimately
3. **General Frege** ($\mathrm{NC}^1$-Frege) and **Extended Frege (EF)**.

### 3. Historical Origin & Foundational Predecessors
- Cook–Reckhow Program: Stephen Cook and Robert Reckhow (`[cook-reckhow-1979]`, JSL 1979) proved that $\mathrm{NP} = \mathrm{coNP}$ if and only if there exists a polynomially bounded propositional proof system, establishing proof-system lower bounds as a systematic progression toward $\mathrm{P} \ne \mathrm{NP}$.
- Resolution & Bounded-Depth $\mathrm{AC}^0$-Frege Breakthroughs: Armin Haken (`[haken1985intractability]`, TCS 1985) proved $2^{\Omega(n)}$ Resolution lower bounds for the Pigeonhole Principle $\mathrm{PHP}_n^{n+1}$. Ajtai (FOCS 1988) proved superpolynomial lower bounds for $\mathrm{AC}^0$-Frege on $\mathrm{PHP}_n^{n+1}$, and Beame, Impagliazzo, Krajíček, Pitassi, Pudlák, and Woods (`[beame1992exponential]`, STOC 1992) proved exponential $2^{n^{\Omega(1/d)}}$ lower bounds for depth-$d$ $\mathrm{AC}^0$-Frege.
- Bounded Arithmetic & Feasible Interpolation: Jan Krajíček (`[krajicek1995bounded]`, 1995) linked propositional proof systems to Paris–Wilkie / Buss bounded arithmetic theories ($S_2^1, V^0, V^1$) and formalized **feasible interpolation**, reducing proof lower bounds for Cutting Planes and Resolution to monotone circuit lower bounds.
- Algebraic Proof Systems: Clegg, Edmonds, and Impagliazzo (`[clegg1996using]`, STOC 1996) introduced **Polynomial Calculus (PC)** via Gröbner bases, and Grochow and Pitassi (J. ACM 2018) introduced the **Ideal Proof System (IPS)**, proving that superpolynomial lower bounds against IPS imply both $\mathrm{VP} \ne \mathrm{VNP}$ and superpolynomial Extended Frege lower bounds!
- 2025 Meta-Complexity Barrier: Jiaqi Lu, Rahul Santhanam, and Iddo Tzameret (`[lu2025ac0frege]`, ECCC TR25-134, 2025) proved that $\mathrm{AC}^0[p]$-Frege cannot efficiently prove that constant-depth algebraic circuit lower bounds are hard.

### 4. Known Structural Barriers & Impossibility Results
1. **Collapse of Random-Restriction Switching Lemmas at $\mathrm{AC}^0[p]$-Frege**: For boolean *circuits*, Razborov (1987) and Smolensky (1987) proved exponential lower bounds against $\mathrm{AC}^0[p]$ by approximating $\land/\lor$ gates with low-degree polynomials over $\mathbb{F}_p$. However, for **$\mathrm{AC}^0[p]$-Frege proofs**, low-degree polynomial approximation fails catastrophically: a proof can contain intermediate lines whose errors accumulate across $S$ Modus Ponens steps, and no switching lemma can collapse $\mathrm{MOD}_p$ gates to constants without trivializing the tautology itself!
2. **Failure of Feasible Interpolation Above $\mathrm{TC}^0$-Frege Under Cryptographic Assumptions**: Krajíček and Pudlák (JSL 1998) and Bonet, Pitassi, and Raz (SICOMP 2000) proved that if factoring integers or Diffie–Hellman is hard (or if secure pseudorandom generators exist in $\mathrm{TC}^0$), then $\mathrm{TC}^0$-Frege, Frege, and Extended Frege can efficiently prove the soundness of the PRG, which **unconditionally rules out feasible interpolation** for these proof systems!
3. **Short Proofs of Classical Hard Tautologies ($\mathrm{PHP}_n^{n+1}$ and Tseitin)**: The two flagship tautology families that defeated Resolution and $\mathrm{AC}^0$-Frege **have polynomial-size proofs** in the next systems up:
   - Tseitin parity tautologies $\mathrm{Ts}(G, \sigma)$ have polynomial-size proofs in $\mathrm{AC}^0[2]$-Frege (via mod-2 Gaussian elimination)!
   - The Pigeonhole Principle $\mathrm{PHP}_n^{n+1}$ has polynomial-size $O(n^3)$ proofs in $\mathrm{TC}^0$-Frege (via threshold counting), Frege (Buss 1987), and Extended Frege (`[cook-reckhow-1979]`)!

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **$\mathrm{AC}^0$-Frege**: Exponential $2^{n^{\Omega(1/d)}}$ lower bounds for depth-$d$ $\mathrm{AC}^0$-Frege on $\mathrm{PHP}_n^{n+1}$ and Tseitin expanders (`[beame1992exponential]`; Pitassi, Beame, Impagliazzo 1993; Håstad FOCS 2017).
- **Algebraic & Semi-Algebraic Proof Systems**: Exponential lower bounds for Nullstellensatz, Polynomial Calculus (`[clegg1996using]`, Razborov 1998), Cutting Planes (Pudlák 1997), and bounded-degree Sum-of-Squares.
- **Restricted IPS Subsystems**: Superpolynomial lower bounds for read-once ABP-IPS, multilinear-formula IPS, and constant-depth IPS (Forbes, Shpilka, Tzameret, Wigderson 2021; Govindasamy, Hakoniemi, Tzameret FOCS 2022), plus the 2025 unprovability of algebraic circuit lower bounds in $\mathrm{AC}^0[p]$-Frege (`[lu2025ac0frege]`).
- **Unresolved Frontier**: **Zero** super-polynomial lower bounds are known for **$\mathrm{AC}^0[p]$-Frege**, **$\mathrm{TC}^0$-Frege**, **Frege**, or **Extended Frege** on *any* explicit or non-explicit tautology family!

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: Exponential lower bounds for Resolution (`[haken1985intractability]`), Polynomial Calculus (`[clegg1996using]`), Cutting Planes, and bounded-depth $\mathrm{AC}^0$-Frege (`[beame1992exponential]`); unprovability of algebraic circuit hardness inside $\mathrm{AC}^0[p]$-Frege (`[lu2025ac0frege]`).
- **Strictly Open**: Super-polynomial size lower bounds for $\mathrm{AC}^0[p]$-Frege (a 35-year open problem even though $\mathrm{AC}^0[p]$ *circuit* lower bounds were solved in 1987!), $\mathrm{TC}^0$-Frege, general Frege, and Extended Frege.

### 7. Theoretical Impact & Structural Consequences
Proving a superpolynomial lower bound for $\mathrm{AC}^0[p]$-Frege would overcome the longest-standing blockade in propositional proof complexity, while lower bounds for Frege or Extended Frege would establish that every modern CDCL+DRAT SAT solver—even equipped with arbitrary extension variables and linear-algebraic reasoning—requires exponential time on explicit unsatisfiable formulas.

### 8. Plausible Research Attack Vectors & Candidate Machinery
1. **Circuit Lower-Bound / Meta-Complexity Tautologies ($\mathrm{tt}(f_n, s)$)**: Study the truth-table tautologies expressing that a hard function $f_n$ (e.g., $\mathrm{MOD}_q$ for prime $q \ne p$ or permanent) does not have size-$s$ circuits, extending `[lu2025ac0frege]` from bounded-depth unprovability to direct proof-size lower bounds in $\mathrm{AC}^0[p]$-Frege.
2. **Reduction of $\mathrm{AC}^0[p]$-Frege to Bounded-Depth Ideal Proof Systems ($\mathrm{AC}^0_{\mathbb{F}_p}\text{-IPS}$)**: Translate depth-$d$ $\mathrm{AC}^0[p]$-Frege refutations of $\mathrm{MOD}_q$-Tseitin formulas ($q \ne p$) into constant-depth algebraic IPS certificates over $\mathbb{F}_p$, then apply the Limaye–Srinivasan–Tavenas (`[limaye2021superpolynomial]`) relative-rank lower-bound machinery!
3. **Non-Standard Models of Bounded Arithmetic ($V^0(p)$ and $V\mathrm{TC}^0$)**: Construct forcing extensions of countable non-standard models of $V^0(p)$ (`[krajicek1995bounded]`) where a generic bipartite graph satisfies $\mathrm{PHP}_n^{n+1}$ or $\mathrm{MOD}_q$-charging locally while violating global counting.

### 9. Why Classical & Known Modern Paradigms Fail
- *Håstad's Switching Lemma (`[beame1992exponential]`):* A random restriction $\rho$ simplifies DNF/CNF formulas to depth-2 decision trees with high probability, but $\mathrm{MOD}_p(x_1, \dots, x_n)$ remains a non-constant $\mathrm{MOD}_p$ function on all surviving unrestricted variables until $100\%$ of its inputs are fixed!
- *Razborov–Smolensky Polynomial Method:* Approximates a single $\mathrm{AC}^0[p]$ circuit on $1 - \varepsilon$ of $\{0, 1\}^n$. In a proof of length $S = n^k$, each of the $S$ derived formulas may fail the approximation on a different $\varepsilon$-fraction of assignments; the union bound loses $S \cdot \varepsilon \gg 1$ unless $\varepsilon < 1/S$, which forces polynomial degree $\Omega(\log^d S)$ too large for Smolensky's modulus bound.

### 10. Concrete Micro-Conjectures & Intermediate Stepping Stones
- **Micro-Conjecture 16.1 (Exponential Lower Bound for $\mathrm{AC}^0[2]$-Frege on $\mathrm{MOD}_3$-Tseitin / $\mathrm{PHP}_n^{n+1}$)**: Any constant-depth $\mathrm{AC}^0[2]$-Frege proof of the Pigeonhole Principle $\mathrm{PHP}_n^{n+1}$ (or the $\mathrm{MOD}_3$-Tseitin contradiction on a 4-regular expander) requires size $n^{\omega(1)}$.
- **Micro-Conjecture 16.2 (Separation of Frege and Extended Frege)**: Extended Frege is strictly stronger than Frege: there exists a tautology family $\{\tau_n\}$ (such as the matrix-inversion commutativity tautology $A B = I_n \to B A = I_n$ or random 3-XOR refutations) with polynomial-size Extended Frege proofs that requires super-polynomial Frege proofs.

### 11. Necessary Advanced Mathematical Machinery & Prerequisites
Propositional proof complexity (`[cook-reckhow-1979]`, `[krajicek1995bounded]`), model theory of bounded arithmetic, switching lemmas and sunflower/container methods, Gröbner bases and Nullstellensatz/IPS algebraic geometry (`[clegg1996using]`), and meta-complexity (`[lu2025ac0frege]`).

### 12. Required Computational Models & Axiomatic Assumptions
Cook–Reckhow propositional proof systems over De Morgan + $\{\mathrm{MOD}_p, \mathrm{THR}\}$ connectives; algebraic circuits over $\mathbb{F}_p$ and $\mathbb{Q}$ for Ideal Proof Systems (IPS).

### 13. Verified Bibliographic Anchors
- `[cook-reckhow-1979]`: Cook & Reckhow (JSL 1979), DOI: [`10.2307/2273446`](https://doi.org/10.2307/2273446).
- `[haken1985intractability]`: Haken (TCS 1985), DOI: [`10.1016/0304-3975(85)90144-6`](https://doi.org/10.1016/0304-3975(85)90144-6).
- `[beame1992exponential]`: Beame, Impagliazzo, Krajíček, Pitassi, Pudlák, Woods (STOC 1992), DOI: [`10.1145/129712.129733`](https://doi.org/10.1145/129712.129733).
- `[krajicek1995bounded]`: Krajíček (Cambridge Univ. Press 1995), DOI: [`10.1017/CBO9780511526048`](https://doi.org/10.1017/CBO9780511526048).
- `[clegg1996using]`: Clegg, Edmonds, Impagliazzo (STOC 1996), DOI: [`10.1145/237814.237860`](https://doi.org/10.1145/237814.237860).
- `[lu2025ac0frege]`: Lu, Santhanam, Tzameret (ECCC 2025), Report `TR25-134`.
- `[razborov1997natural]`: Razborov & Rudich (JCSS 1997), DOI: [`10.1006/jcss.1997.1494`](https://doi.org/10.1006/jcss.1997.1494).

### 14. Curriculum & Workspace Cross-Links
- Level 5 Assignment: [`level-5-doctoral-thesis-assignments.md#assignment-16`](../phd-pathways/level-5-doctoral-thesis-assignments.md#assignment-16).
- Stage 03 Branch: [`03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/`](../../03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/README.md).
- Python Baseline: [`03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/proof_complexity_and_ip.py`](../../03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/proof_complexity_and_ip.py).

---

<a id="dossier-17-the-statistical-to-computational-gap-and-overlap-gap-property-universality"></a><span id="dossier-17-overlap-gap-property-and-algorithmic-spin-glass-thresholds"></span>
## Dossier 17: The Statistical-to-Computational Gap and Overlap Gap Property Universality

### 1. Title & Classification
- **Formal Title**: Universality of the Overlap Gap Property (OGP), Algorithmic Thresholds in Random CSPs and Spin Glasses, and Bridging Low-Degree/Lipschitz Barriers to Worst-to-Average-Case Complexity.
- **Classification**: Frontier Research Challenge (Level 6). Primary Branch: [`Branch 11 — Statistical Physics & Random Structures`](../../03-beyond-tda/branches/11-statistical-physics-and-random-structures/README.md) (`03.11.01`).

### 2. Precise Mathematical Problem Formulation
Let $\mathcal{P}_N$ be a sequence of random combinatorial optimization problems over $\Sigma^N = \{-1, +1\}^N$ with random disorder $J \sim \mathcal{D}_N$ (e.g., random $k$-SAT at clause density $\alpha = m/N$, Maximum Independent Set on random $d$-regular graphs, or the mixed $p$-spin glass Hamiltonian $H_N(\vec{\sigma})$). Let:
- $\mathrm{OPT} = \lim_{N \to \infty} \frac{1}{N} \mathbb{E}_J[\max_{\vec{\sigma} \in \Sigma^N} H_N(\vec{\sigma})]$ denote the information-theoretic / existential optimum, and
- $\mathrm{ALG}_{\mathrm{poly}} = \sup_{\mathcal{A} \in \mathrm{BPP}} \liminf_{N \to \infty} \frac{1}{N} \mathbb{E}_J[H_N(\mathcal{A}(J))]$ denote the best objective value achievable by any randomized polynomial-time algorithm.
Whenever $\mathrm{ALG}_{\mathrm{poly}} < \mathrm{OPT}$, the model exhibits a **statistical-to-computational gap**.
**The Frontier Question**:
1. Does the **multi-instance / branching Overlap Gap Property (OGP)** (`[gamarnik-ogp-2021]`, `[huang2025tight]`)—the non-existence of constellations of high-energy configurations matching prescribed ultrametric overlap trees across correlated instances—**universally characterize** the exact polynomial-time threshold $\mathrm{ALG}_{\mathrm{poly}}$ for all non-linear random CSPs (specifically random $k$-SAT, random graph coloring, and sparse spin glasses)?
2. Can OGP / low-degree polynomial lower bounds be connected via worst-to-average-case reductions to standard complexity hypotheses ($\mathrm{P} \ne \mathrm{NP}$ or ETH), or characterize precisely when non-stable algebraic algorithms bypass OGP?

### 3. Historical Origin & Foundational Predecessors
- Replica Symmetry Breaking & Survey Propagation: Mézard, Parisi, and Zecchina (`[mezard-cavity-2002]`, Science 2002) and Achlioptas & Coja-Oghlan (FOCS 2008) identified the **shattering / dynamic 1-RSB transition** $\alpha_d(k) \approx \frac{2^k \ln k}{k}$ in random $k$-SAT, well below the existential satisfiability threshold $\alpha_s(k) \approx 2^k \ln 2$ later proven rigorously by Ding, Sly, and Sun (`[ding-sly-sun-2015]`, STOC 2015 / Annals of Math 2015).
- Discovery of the Overlap Gap Property: Gamarnik and Sudan (`[gamarnik2017limits]`, ITCS 2014 / Ann. Appl. Probab. 2017) proved that on sparse $d$-regular random graphs, any independent set of density above $(1 + 1/\sqrt{2})\frac{\ln d}{d}$ exhibits an overlap gap that blocks all local (factor-of-i.i.d.) algorithms, improved to $(1/2 + \varepsilon)\frac{\ln d}{d}$ via multi-copy $m$-OGP (Rahman & Virág 2017; Wein 2022).
- Mean-Field Spin-Glass Algorithmic Threshold Resolved (2021–2025): El Alaoui, Montanari, and Sellke (`[elalaoui2021optimization]`, Ann. Probab. 2021) constructed **Incremental Approximate Message Passing (IAMP)** achieving an extended Parisi functional value $\mathrm{ALG}$ for mean-field spin glasses. Huang and Sellke (`[huang2025tight]`, FOCS 2022 / CPAM 2025) introduced **branching-OGP** over continuous ultrametric trees of correlated Hamiltonians, proving that **no Lipschitz-continuous algorithm** can exceed $\mathrm{ALG}$!

### 4. Known Structural Barriers & Impossibility Results
1. **The Algebraic Instability Counterexample ($k$-XOR-SAT / Finite-Field Linear Systems)**: Random $k$-XOR-SAT ($k \ge 3$) at clause density $\alpha \in (\alpha_d, \alpha_s)$ exhibits the **exact same 1-RSB clustering and multi-instance Overlap Gap Property** as random $k$-SAT (`[gamarnik-ogp-2021]`), blocking all local algorithms, Belief/Survey Propagation, Langevin dynamics, and degree-$O(N)$ polynomials. Yet **Gaussian elimination over $\mathbb{F}_2$** solves $k$-XOR-SAT in $O(N^3)$ deterministic polynomial time right up to the existential threshold $\alpha_s$! This proves that OGP alone **cannot** unconditionally rule out all polynomial-time algorithms without a structural hypothesis separating non-linear CSPs from linear/abelian group equations.
2. **Inability of Current OGP Proofs to Rule Out All of $\mathrm{P}$**: OGP hardness proofs (`[gamarnik2017limits]`, `[gamarnik-ogp-2021]`, `[huang2025tight]`) rely on an algorithm $\mathcal{A}$ being **insensitive / stable / Lipschitz** under small perturbations of the disorder $J$ (or being representable as a low-degree polynomial of degree $D = O(N / \log N)$). A general polynomial-time Turing machine can use adaptive branching, sorting, or integer lattice basis reduction (LLL) whose input-to-output Lipschitz constant is $\exp(\Omega(N))$.
3. **Lack of Random Self-Reducibility in Sparse Random CSPs**: Unlike lattice problems (Ajtai 1996) or permanent evaluation (`[valiant1979complexity]`), sparse random $k$-SAT and Erdős–Rényi $\mathcal{G}(N, d/N)$ lack worst-to-average-case reductions, preventing conditional hardness proofs from $\mathrm{P} \ne \mathrm{NP}$.

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **Mean-Field Mixed $p$-Spin Glasses**: Exact algorithmic threshold $\mathrm{ALG}$ characterized for all Lipschitz and low-degree polynomial algorithms via IAMP (`[elalaoui2021optimization]`) and branching-OGP (`[huang2025tight]`, CPAM 2025).
- **Random $k$-SAT (Large $k$)**: Existential threshold is $\alpha_s(k) = 2^k \ln 2 - O(1)$ (`[ding-sly-sun-2015]`). Best polynomial-time algorithm succeeds up to $\alpha_{\mathrm{alg}}(k) = (1 - o_k(1)) \frac{2^k \ln k}{k}$ (Coja-Oghlan 2010), and $m$-OGP holds above $\alpha_{\mathrm{OGP}}(k) \approx 1.71 \frac{2^k \ln k}{k}$ (Bresler & Huang, FOCS 2021), ruling out low-degree polynomials above $\Theta(2^k \ln k / k)$.
- **Sparse Random Regular Independent Set**: Existential optimum $\approx \frac{2 \ln d}{d}$; best algorithm achieves $\approx \frac{\ln d}{d}$; $m$-OGP rules out local and low-degree algorithms above $\frac{\ln d}{d}$.
- **Unresolved Frontier**: Closing the constant-factor gap ($1.0$ vs. $1.71$) for random $k$-SAT algorithmic thresholds; proving that $\mathrm{SoS}$ / general $\mathrm{BPP}$ algorithms cannot beat the branching-OGP threshold; explaining rigorously why non-abelian / non-linear CSPs cannot admit an algebraic Gaussian-elimination bypass.

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: Existential $k$-SAT threshold for large $k$ (`[ding-sly-sun-2015]`); constructive LLL up to $\sim 2^{k-1}/(e k)$ (`[moser-tardos-2010]`); tight Lipschitz & low-degree algorithmic threshold $\mathrm{ALG}$ for mean-field spin glasses via IAMP and branching-OGP (`[elalaoui2021optimization]`, `[huang2025tight]`).
- **Strictly Open**: Proving that **no polynomial-time algorithm** ($\mathcal{A} \in \mathrm{BPP}$) exceeds $\frac{2^k \ln k}{k}$ for random $k$-SAT or $\frac{\ln d}{d}$ for random $d$-regular independent set; characterizing the exact algorithmic threshold $\alpha_{\mathrm{alg}}(3)$ for random **3-SAT** ($\alpha_d \approx 3.86$ vs. Survey Propagation empirical $\approx 4.25$ vs. $\alpha_s \approx 4.267$); establishing a formal dichotomy separating CSP predicates that admit OGP-bypassing algebraic algorithms (like XOR / affine equations) from those where OGP implies true low-degree / SoS / computational hardness.

### 7. Theoretical Impact & Structural Consequences
Resolving OGP universality will establish a unified average-case complexity theory linking statistical physics phase transitions, high-dimensional statistics (planted clique, sparse PCA, tensor PCA), and combinatorial optimization—explaining *why* nature's disordered energy landscapes resist efficient computation.

### 8. Plausible Research Attack Vectors & Candidate Machinery
1. **Symmetric / Universal Branching-OGP for Sparse Random Graphs**: Port Huang and Sellke's (`[huang2025tight]`) dense Gaussian ultrametric branching tree to sparse Poisson/Erdős–Rényi graphs via Lindeberg exchange and local-neighborhood coupling, closing the $1.71$ constant gap in random $k$-SAT.
2. **Polymorphism / Universal-Algebra Dichotomy for OGP Bypass**: Combine Bulatov–Zhuk CSP algebraic polymorphism theory with OGP: prove that any CSP predicate lacking Mal'tsev / affine polymorphisms cannot support high-degree cancellation, forcing any polynomial-time algorithm to be approximable by low-degree polynomials in the noisy average-case regime.
3. **Equivalence Between Branching-OGP and Subexponential Sum-of-Squares Lower Bounds**: Show that whenever an ensemble satisfies $T$-branching OGP, the canonical pseudo-expectation moment matrix over the ultrametric tree witnesses degree-$N^{\Omega(1)}$ SoS integrality gaps.

### 9. Why Classical & Known Modern Paradigms Fail
- *Worst-Case NP-Completeness (`[cook1971complexity]`):* Uses rigid gadget reductions that have probability $2^{-\Omega(N)}$ under the uniform random $k$-SAT or Gaussian spin-glass measure.
- *Simple 2-Instance OGP (`[gamarnik2017limits]`):* Only looks at pairs of solutions $(\vec{\sigma}^{(1)}, \vec{\sigma}^{(2)})$, which stops at intermediate energy thresholds strictly above the true algorithmic limit $\mathrm{ALG}$ (e.g., $1 + 1/\sqrt{2} \approx 1.707$ vs. $1.0$ in independent set) because star/tree constellations of $m \to \infty$ solutions vanish before pairs vanish!
- *Survey Propagation (`[mezard-cavity-2002]`):* Empirically solves random 3-SAT near $\alpha \approx 4.25$, yet for large $k$ no message-passing or local decimation scheme has been proven to exceed $\Theta(2^k \ln k / k)$ due to frozen cluster condensation.

### 10. Concrete Micro-Conjectures & Intermediate Stepping Stones
- **Micro-Conjecture 17.1 (Exact Low-Degree / OGP Threshold for Random $k$-SAT)**: For sufficiently large $k$, the branching-OGP threshold for random $k$-SAT asymptotically matches the shattering threshold $\alpha_{\mathrm{OGP}}(k) = (1 + o_k(1)) \frac{2^k \ln k}{k}$, ruling out all degree-$O(N / \log N)$ polynomial algorithms above $(1 + \varepsilon)\frac{2^k \ln k}{k}$.
- **Micro-Conjecture 17.2 (Algebraic-vs-OGP CSP Dichotomy)**: A random planted or unplanted Boolean CSP exhibits an OGP-bypassing polynomial-time algorithm in the 1-RSB gap regime **if and only if** its constraint relations are affine over an abelian group (or reducible to Gaussian elimination / Mal'tsev polymorphisms).

### 11. Necessary Advanced Mathematical Machinery & Prerequisites
Guerra–Talagrand replica-symmetry-breaking interpolation, Parisi variational formula (`[elalaoui2021optimization]`), ultrametric branching trees (`[huang2025tight]`), Hermite/Fourier low-degree polynomial projection, cavity method and Belief/Survey Propagation (`[mezard-cavity-2002]`, `[ding-sly-sun-2015]`).

### 12. Required Computational Models & Axiomatic Assumptions
Average-case randomized / low-degree polynomial / Lipschitz algorithmic classes over Gaussian and discrete Erdős–Rényi disorder distributions.

### 13. Verified Bibliographic Anchors
- `[gamarnik2017limits]`: Gamarnik & Sudan (Ann. Appl. Probab. 2017), DOI: [`10.1214/16-AOP1114`](https://doi.org/10.1214/16-AOP1114).
- `[gamarnik-ogp-2021]`: Gamarnik (PNAS 2021), DOI: [`10.1073/pnas.2108492118`](https://doi.org/10.1073/pnas.2108492118).
- `[elalaoui2021optimization]`: El Alaoui, Montanari, Sellke (Ann. Probab. 2021), DOI: [`10.1214/21-AOP1519`](https://doi.org/10.1214/21-AOP1519).
- `[huang2025tight]`: Huang & Sellke (CPAM 2025), DOI: [`10.1002/cpa.22230`](https://doi.org/10.1002/cpa.22230).
- `[mezard-cavity-2002]`: Mézard, Parisi, Zecchina (Science 2002), DOI: [`10.1126/science.1073287`](https://doi.org/10.1126/science.1073287).
- `[ding-sly-sun-2015]`: Ding, Sly, Sun (Annals of Math 2015), DOI: [`10.4007/annals.2015.182.3.4`](https://doi.org/10.4007/annals.2015.182.3.4).
- `[moser-tardos-2010]`: Moser & Tardos (J. ACM 2010), DOI: [`10.1145/1667053.1667060`](https://doi.org/10.1145/1667053.1667060).

### 14. Curriculum & Workspace Cross-Links
- Level 5 Assignment: [`level-5-doctoral-thesis-assignments.md#assignment-17`](../phd-pathways/level-5-doctoral-thesis-assignments.md#assignment-17).
- Stage 03 Branch: [`03-beyond-tda/branches/11-statistical-physics-and-random-structures/`](../../03-beyond-tda/branches/11-statistical-physics-and-random-structures/README.md).
- Python Baseline: [`03-beyond-tda/branches/11-statistical-physics-and-random-structures/statistical_physics_and_random_structures.py`](../../03-beyond-tda/branches/11-statistical-physics-and-random-structures/statistical_physics_and_random_structures.py).

---

<a id="dossier-18-parameterized-complexity-of-optimal-e-graph-extraction-and-non-affine-polyhedral-compilation"></a><span id="dossier-18-applied-algorithmic-frontiers-graph-ann-and-high-wavenumber-multigrid"></span>
## Dossier 18: Parameterized Complexity of Optimal E-Graph Extraction, Non-Affine Polyhedral Compilation, and Applied Algorithmic Frontiers

### 1. Title & Classification
- **Formal Title**: Parameterized Complexity of Sharing-Aware Cyclic E-Graph Extraction & Non-Affine Polyhedral Compilation (Branch 20), Worst-Case Guarantees for Proximity-Graph Vector ANN (Branch 21 / Part 18A), and Wavenumber-Independent Multigrid for Indefinite Wave PDEs (Branch 23 / Part 18B).
- **Classification**: Frontier Research Challenge (Level 6). Primary Branches: [`Branch 20 — Compilers & Polyhedral Optimization`](../../03-beyond-tda/branches/20-compilers-and-polyhedral-optimization/compilers_and_polyhedral.py), [`Branch 21 — Information Retrieval & Vector Search`](../../03-beyond-tda/branches/21-information-retrieval-and-vector-search/ir_and_vector_search.py), and [`Branch 23 — Scientific Computing & PDE Solvers`](../../03-beyond-tda/branches/23-scientific-computing-and-pde-solvers/scicomp_and_pde_solvers.py).

### 2. Precise Mathematical Problem Formulation
This dossier synthesizes three tightly coupled algorithmic frontiers emerging from Branches 20, 21, and 23:
1. **Optimal Cyclic E-Graph Extraction & Non-Affine Polyhedral Co-Optimization (Branch 20)**:
   Given an E-graph $G = (U, M, H)$ with $|U|$ E-classes, $|M|$ E-nodes, positive node costs $c(n) > 0$, root class $c_{\mathrm{root}}$, and underlying undirected E-class incidence treewidth $\mathrm{tw}(G) = w$, find an **acyclic** representative selection $\{n_c \in M[c]\}_{c \in S}$ ($c_{\mathrm{root}} \in S$) minimizing the sharing-aware deduplicated DAG cost $\sum_{c \in S} c(n_c)$. Is minimum-cost **cyclic** E-graph DAG extraction Fixed-Parameter Tractable (FPT) in single-exponential time $2^{O(w \log d)} \cdot \mathrm{poly}(|M|)$, or does enforcing acyclicity across E-class cycles force $\mathrm{W}[1]$-hardness / $w^{\Omega(w)}$ complexity? Furthermore, can the **Affine Farkas Lemma** (`[feautrier1992some]`, `[bondhugula2008practical]`) be extended to synthesize provably optimal schedules when loop bounds and array subscripts contain **non-affine / data-dependent sparse indirection** $A[\mathrm{idx}[i]]$ interleaved with E-graph algebraic rewrites?
2. **Part 18A — Worst-Case & Distributional Sublinear Guarantees for Graph-Based Vector ANN (Branch 21)**:
   Given an $n$-point dataset $P \subset \mathbb{R}^D$ with doubling / intrinsic dimension $d \ll D$ and approximation factor $c > 1$, does there exist a practical **navigable proximity-graph index** (extending HNSW `[malkov2020efficient]` and DiskANN/Vamana `[subramanya2019diskann]`) that achieves **near-linear construction time** $O(n \operatorname{polylog} n)$, **sublinear worst-case / smoothed query time** $O(c^{-d} \operatorname{polylog} n)$ (evading the $\Omega(n)$ worst-case greedy-routing counterexamples of Indyk & Xu `[indyk2023worstcase]`), and **certified recall under high-churn dynamic deletions**?
3. **Part 18B — Grid- and Wavenumber-Independent Algebraic Multigrid for Indefinite Helmholtz PDEs (Branch 23)**:
   Given the discretized 2D/3D **Helmholtz wave equation** $(-\Delta_h - k^2 I) u = f$ with wavenumber $k \gg 1$ and mesh width $h$ satisfying the pollution condition $k^3 h^2 \le O(1)$ ($N = \Theta(k^{3d/2})$ unknowns), does there exist a purely algebraic or hierarchical multigrid/FMM solver (`[greengard1987fast]`, `[xu2017algebraic]`) achieving **$O(N \operatorname{polylog} N)$ work** and **$O(1)$ iteration count independent of both $h \to 0$ and $k \to \infty$**?

### 3. Historical Origin & Foundational Predecessors
- Compiler Congruence Closure, E-Graphs & Polyhedral Scheduling: Nelson and Oppen (`[nelson-oppen-1979]`, `[nelson1980fast]`, J. ACM 1980) introduced fast congruence closure; Feautrier (`[feautrier1992some]`, 1992) and Bondhugula et al. (`[bondhugula2008practical]`, PLDI 2008, Pluto) used the Affine Farkas Lemma to reduce loop scheduling and tiling to LP/ILP; Tate et al. (`[tate2009equality]`, POPL 2009), Willsey et al. (`[willsey2021egg]`, POPL 2021, `egg`), and Zhang et al. (`[zhang2023better]`, PLDI 2023, `egglog`) established modern equality saturation.
- High-Dimensional ANN & Proximity Graphs: Indyk and Motwani (`[indyk1998approximate]`, STOC 1998) and Andoni and Razenshteyn (`[andoni2015optimal]`, STOC 2015) established LSH with optimal Euclidean exponent $\rho = 1/(2c^2-1)$; Malkov and Yashunin (`[malkov2020efficient]`, TPAMI 2020) and Subramanya et al. (`[subramanya2019diskann]`, NeurIPS 2019) introduced HNSW and DiskANN/Vamana; and Indyk and Xu (`[indyk2023worstcase]`, NeurIPS 2023) gave the first rigorous worst-case analysis of graph ANN.
- Fast Multipole & Algebraic Multigrid: Brandt (`[brandt1977multilevel]`, 1977), Ruge and Stüben (`[ruge1987algebraic]`, 1987), and Greengard and Rokhlin (`[greengard1987fast]`, 1987) founded multigrid and FMM; Xu and Zikatanov (`[xu2017algebraic]`, Acta Numerica 2017) proved the exact XZ subspace-correction convergence identity for SPD elliptic operators.

### 4. Known Structural Barriers & Impossibility Results
1. **Cyclic E-Graph Acyclicity vs. Treewidth & Non-Affine Farkas Breakdown (Branch 20)**:
   - On *acyclic* E-graphs, treewidth-parameterized DP tracks local bag selections in $2^{O(w \log d)}$ time. However, equational theories with commutativity ($a+b = b+a$) or identities ($x = x + 0$) create dense directed cycles across E-classes; ensuring global acyclicity of the extracted subgraph across a tree decomposition requires tracking **connectivity / topological rank permutations** inside each bag of size $w$, incurring a $w^{O(w)}$ or global feedback-arc bottleneck!
   - Simultaneously, when loop bounds or array indices depend on runtime sparsity arrays ($A[\mathrm{row\_ptr}[i] \dots \mathrm{row\_ptr}[i+1]]$), the dependence domain is no longer a convex polyhedron, invalidating Farkas' Lemma (`[feautrier1992some]`).
2. **The Indyk–Xu Worst-Case $\Omega(n)$ Greedy Routing Barrier in Graph ANN (Part 18A / Branch 21)**:
   - Under the Orthogonal Vectors Hypothesis / SETH, exact nearest neighbor in $D = \omega(\log n)$ requires $n^{2-o(1)}$ time (`02-fine-grained`).
   - Even in low intrinsic dimension $d = O(1)$, Indyk and Xu (`[indyk2023worstcase]`, NeurIPS 2023) proved that while *slow-preprocessing* DiskANN ($\Omega(n^2)$–$O(n^3)$ exhaustive $\alpha$-RNG pruning) guarantees $O(\log_{\alpha} \Delta)$ greedy query hops ($O(\alpha^d \log_{\alpha} \Delta)$ degree/query bound) for $(\frac{\alpha+1}{\alpha-1})$-ANN, **HNSW (`[malkov2020efficient]`), NSG, and fast-preprocessing DiskANN ($O(n \log n)$ greedy-neighborhood pruning) suffer $\Omega(n)$ worst-case query time** because omitted long-range chords trap beam search in local metric pockets!
3. **The Helmholtz Indefinite Spectral & Phase-Velocity Pollution Barrier (Part 18B / Branch 23)**:
   - The Xu–Zikatanov identity (`[xu2017algebraic]`) relies critically on the operator $A$ being **Symmetric Positive Definite (SPD)** so that $\|I - B^{-1}A\|_A < 1$ in the $A$-energy norm. For the Helmholtz operator $A = -\Delta_h - k^2 I$, eigenvalues span both negative and positive intervals $[-k^2, 4d/h^2 - k^2]$:
     - Standard Jacobi / Gauss–Seidel smoothers are **unstable** on negative eigenmodes (amplifying error!).
     - Coarse grids with mesh spacing $H > \pi / k$ cannot resolve oscillatory waves of wavelength $\lambda = 2\pi / k$ by the Nyquist limit, and shifted-Laplacian preconditioners $-\Delta_h - (k^2 + i \beta k^2)I$ require shift $\beta = \Omega(1)$ for multigrid stability, which degrades Krylov outer convergence to $\Omega(k)$ iterations!

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **Compiler E-Graphs & Polyhedral**: Zero-delay Datalog+E-graph saturation (`[zhang2023better]`, PLDI 2023); ILP and treewidth heuristic extractors (Yang et al., MLSys 2021; Goharshady et al., OOPSLA 2024); affine Pluto tiling (`[bondhugula2008practical]`).
- **Graph-Based Vector ANN**: Data-dependent LSH achieves $\rho = 1/(2c^2-1)$ in high $D$ (`[andoni2015optimal]`); slow-preprocessing DiskANN achieves $O(\alpha^d \log \Delta)$ query time in doubling dimension $d$ (`[indyk2023worstcase]`).
- **Multigrid & PDE Solvers**: $O(N)$ work and $O(1)$ mesh-independent convergence for SPD elliptic PDEs via AMG (`[xu2017algebraic]`) and SDD Laplacian solvers (`[spielman2014nearly]`); $O(N \log N)$ directional FMM / sweeping preconditioners for structured constant-medium Helmholtz, but $\Omega(k)$ iterations on general heterogeneous 3D media.

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: Deferred congruence closure in `egg` (`[willsey2021egg]`) and Datalog unification in `egglog` (`[zhang2023better]`); Affine Farkas scheduling (`[feautrier1992some]`, `[bondhugula2008practical]`); slow-preprocessing DiskANN worst-case approximation bound vs. HNSW worst-case counterexamples (`[indyk2023worstcase]`); exact XZ convergence identity for SPD AMG (`[xu2017algebraic]`).
- **Strictly Open**:
  1. Single-exponential $2^{O(w)}$ FPT exact DAG extraction on general **cyclic** E-graphs and unified polyhedral-E-graph tensor scheduling.
  2. Near-linear $O(n \operatorname{polylog} n)$ construction of a proximity graph with **provable polylogarithmic worst-case (or smoothed) query time** and dynamic deletion robustness.
  3. Wavenumber-independent $O(N)$ algebraic multigrid for 3D high-frequency heterogeneous Helmholtz/Maxwell systems.

### 7. Theoretical Impact & Structural Consequences
Progress across these three applied algorithmic frontiers directly determines: (1) compile-time vs. kernel optimality in deep-learning compilers (MLIR/XLA/Triton), (2) tail-latency guarantees and live index maintenance in billion-scale retrieval-augmented generation (RAG) vector databases, and (3) $O(N)$ full-waveform seismic, acoustic, and electromagnetic simulation without high-frequency dispersion collapse.

### 8. Plausible Research Attack Vectors & Candidate Machinery
1. **Cut&Count / Rank-Based Algebraic Determinants for Cyclic E-Graph Treewidth (Branch 20)**: Apply Cygan et al.'s (FOCS 2011) Cut&Count technique or Bodlaender et al.'s (J. ACM 2015) determinant-based rank reductions over tree decompositions to enforce acyclicity of extracted E-graph sub-DAGs in $O^*(c^w)$ single-exponential time rather than $w^{O(w)}$. Combine with **uninterpreted function Farkas certificates** (SMT-backed polyhedral constraints) for sparse loop nests.
2. **Randomized $\alpha$-Net Spanner Augmentation for Fast-Preprocessing DiskANN (Part 18A / Branch 21)**: Augment fast-preprocessing Vamana (`[subramanya2019diskann]`) with a lightweight hierarchical $2^{-i}\Delta$-net spanner Backbone (`02-embeddings`), restoring the Indyk–Xu (`[indyk2023worstcase]`) $\alpha$-progression property in $O(n \cdot 2^{O(d)} \log \Delta)$ construction time while bounding dynamic deletion degree distortion via local $\alpha$-RNG repair certificates.
3. **Wave-Ray Phase-Factorized Algebraic Multigrid & Butterfly FMM Compression (Part 18B / Branch 23)**: Factor high-frequency oscillatory modes locally as $u(x) = \sum_{m=1}^M A_m(x) e^{i k \Phi_m(x)}$ where eikonal phases $\Phi_m$ are tracked geometrically and smooth amplitudes $A_m(x)$ are coarsened via standard SPD Algebraic Multigrid (`[xu2017algebraic]`).

### 9. Why Classical & Known Modern Paradigms Fail
- *Bottom-Up Tree-Cost DP in `egg` (`[willsey2021egg]`):* Treats every occurrence of a shared E-class $c$ as an independent tree copy, overcharging common subexpressions by an exponential factor on deep diamond DAGs.
- *High-Dimensional LSH (`[indyk1998approximate]`, `[andoni2015optimal]`):* Provides worst-case $n^\rho$ guarantees in arbitrary dimension $D$, but fails to adapt to low intrinsic manifold dimension $d \ll D$ where proximity graphs empirically achieve $O(\log n)$ steps.
- *Standard Galerkin Coarsening $A_c = P^\top A P$ on Helmholtz (`[ruge1987algebraic]`):* Coarsening oscillatory eigenvectors with piecewise-linear prolongation $P$ aliases high-frequency negative modes onto positive coarse modes, causing near-zero eigenvalues on intermediate grids to explode!

### 10. Concrete Micro-Conjectures & Intermediate Stepping Stones
- **Micro-Conjecture 18.1 (Single-Exponential Treewidth FPT for Cyclic E-Graph DAG Extraction)**: Minimum-cost sharing-aware DAG extraction on cyclic E-graphs of E-class treewidth $w$ and maximum class size $d = O(1)$ can be solved deterministically in $O^*(2^{O(w)})$ time via rank-based dynamic programming.
- **Micro-Conjecture 18.2 (Near-Linear Construction of Worst-Case Polylogarithmic Proximity Graphs)**: For any $n$-point metric space of doubling dimension $d$, an $\alpha$-RNG proximity graph guaranteeing $( \frac{\alpha+1}{\alpha-1} + \varepsilon )$-ANN in $O(\alpha^d \log \Delta)$ worst-case greedy steps (`[indyk2023worstcase]`) can be constructed in $O(n \cdot \alpha^{O(d)} \log^2 \Delta)$ randomized time (improving $O(n^3)$ slow preprocessing to near-linear time).
- **Micro-Conjecture 18.3 (Wavenumber-Robust Two-Grid Helmholtz Preconditioner)**: A two-grid algebraic preconditioner augmented with $O(1)$ local plane-wave prolongation vectors per coarse node achieves a spectral radius $\rho(I - B^{-1}A) \le 1 - \Omega(1)$ independent of $k$ for 2D constant-medium Helmholtz under $k^2 h = O(1)$.

### 11. Necessary Advanced Mathematical Machinery & Prerequisites
Parameterized complexity and treewidth (`02.02`), polyhedral convex geometry and Farkas' Lemma (`[feautrier1992some]`), metric embeddings and doubling-dimension nets (`02.09`, `[indyk2023worstcase]`), subspace-correction operator theory (`[xu2017algebraic]`), and harmonic multipole expansions (`[greengard1987fast]`).

### 12. Required Computational Models & Axiomatic Assumptions
Word RAM / Real RAM for E-graph union-find, rational Farkas LP, Euclidean/metric distance oracle access in $\mathbb{R}^D$, and sparse matrix-vector arithmetic over $\mathbb{R}^N / \mathbb{C}^N$.

### 13. Verified Bibliographic Anchors
- `[nelson1980fast]`: Nelson & Oppen (J. ACM 1980), DOI: [`10.1145/322186.322198`](https://doi.org/10.1145/322186.322198).
- `[feautrier1992some]`: Feautrier (IJPP 1992), DOI: [`10.1007/BF01407835`](https://doi.org/10.1007/BF01407835).
- `[bondhugula2008practical]`: Bondhugula, Hartono, Ramanujam, Sadayappan (PLDI 2008), DOI: [`10.1145/1375581.1375595`](https://doi.org/10.1145/1375581.1375595).
- `[tate2009equality]`: Tate, Stepp, Tatlock, Lerner (POPL 2009), DOI: [`10.1145/1480881.1480915`](https://doi.org/10.1145/1480881.1480915).
- `[willsey2021egg]`: Willsey et al. (POPL 2021), DOI: [`10.1145/3434304`](https://doi.org/10.1145/3434304).
- `[zhang2023better]`: Zhang et al. (PLDI 2023), DOI: [`10.1145/3591239`](https://doi.org/10.1145/3591239).
- `[andoni2015optimal]`: Andoni & Razenshteyn (STOC 2015), DOI: [`10.1145/2746539.2746555`](https://doi.org/10.1145/2746539.2746555).
- `[subramanya2019diskann]`: Subramanya et al. (NeurIPS 2019), pp. 13771–13781.
- `[malkov2020efficient]`: Malkov & Yashunin (IEEE TPAMI 2020), DOI: [`10.1109/TPAMI.2018.2889473`](https://doi.org/10.1109/TPAMI.2018.2889473).
- `[indyk2023worstcase]`: Indyk & Xu (NeurIPS 2023), arXiv: [`2310.19126`](https://arxiv.org/abs/2310.19126).
- `[greengard1987fast]`: Greengard & Rokhlin (J. Comput. Phys. 1987), DOI: [`10.1016/0021-9991(87)90140-9`](https://doi.org/10.1016/0021-9991(87)90140-9).
- `[ruge1987algebraic]`: Ruge & Stüben (SIAM 1987), DOI: [`10.1137/1.9781611971057.ch4`](https://doi.org/10.1137/1.9781611971057.ch4).
- `[xu2017algebraic]`: Xu & Zikatanov (Acta Numerica 2017), DOI: [`10.1017/S0962492917000083`](https://doi.org/10.1017/S0962492917000083).

### 14. Curriculum & Workspace Cross-Links
- Level 5 Assignment: [`level-5-doctoral-thesis-assignments.md#assignment-18`](../phd-pathways/level-5-doctoral-thesis-assignments.md#assignment-18).
- Stage 03 Branch 20 (Compilers & Polyhedral): [`03-beyond-tda/branches/20-compilers-and-polyhedral-optimization/compilers_and_polyhedral.py`](../../03-beyond-tda/branches/20-compilers-and-polyhedral-optimization/compilers_and_polyhedral.py).
- Stage 03 Branch 21 (Vector Search & ANN): [`03-beyond-tda/branches/21-information-retrieval-and-vector-search/ir_and_vector_search.py`](../../03-beyond-tda/branches/21-information-retrieval-and-vector-search/ir_and_vector_search.py) & [`workspace/projects/11-vector-ann-and-lsh-router/`](../../workspace/projects/11-vector-ann-and-lsh-router/README.md).
- Stage 03 Branch 23 (Scientific Computing & Multigrid): [`03-beyond-tda/branches/23-scientific-computing-and-pde-solvers/scicomp_and_pde_solvers.py`](../../03-beyond-tda/branches/23-scientific-computing-and-pde-solvers/scicomp_and_pde_solvers.py).
