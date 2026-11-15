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
| *R11* | **Strongly Polynomial Negative SSSP Beyond $O(mn)$** | **Landmark Breakthrough (Resolved 2024–2026)** | Fractional Hop Reduction & Cycle Bounding | Real-weight directed SSSP in $\tilde{O}(mn^{8/9})$ time, breaking Bellman-Ford 1958 barrier. | Fineman (STOC 2024 [`10.1145/3618260.3649614`](https://doi.org/10.1145/3618260.3649614)), Huang et al. (2025), Li et al. (2026) |
| *R12* | **Optimal Non-Reordering Hash Tables** | **Landmark Breakthrough (Resolved 2024)** | Elastic & Funnel Hashing | $O(1)$ amortized probe time with $O(\log \delta^{-1})$ worst-case, disproving Yao's 1985 conjecture. | Farach-Colton, Krapivin, Kuszmaul (FOCS 2024 [`10.1109/FOCS61266.2024.00045`](https://doi.org/10.1109/FOCS61266.2024.00045)) |
| *R13* | **Deterministic Undirected Min-Cut in Near-Linear Time** | **Landmark Breakthrough (Resolved 2024)** | Expander Decompositions & Tree Packing | Undirected weighted minimum cut in $O(m^{1+o(1)})$ deterministic time. | Henzinger, Li, Rao, Wang (SODA 2024 [`10.1137/1.9781611977912.111`](https://doi.org/10.1137/1.9781611977912.111)) |
| *R14* | **Asymptotically Good Quantum LDPC Codes & $c^3$-LTCs** | **Landmark Breakthrough (Resolved 2022)** | Left-Right Cayley Complexes & HDX | Constructed $[[n, \Theta(n), \Theta(n)]]$ stabilizer codes and $c^3$-locally testable codes. | Panteleev-Kalachev (STOC 2022), Leverrier-Zémor (FOCS 2022), Dinur et al. (STOC 2022) |
| *R15* | **Sensitivity Conjecture Disproof** | **Landmark Breakthrough (Resolved 2019)** | Signed Hypercube Adjacency & Interlacing | Proved $s(f) \ge \sqrt{\deg(f)}$, resolving 30-year Nisan-Szegedy sensitivity conjecture. | Hao Huang (Annals of Mathematics 2019 [`10.4007/annals.2019.190.3.6`](https://doi.org/10.4007/annals.2019.190.3.6)) |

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
  - Josh Alman et al. (`[alman2025more]`, SODA 2025): Current world record:
    $$\omega < 2.37155.$$

### 4. Known Structural Barriers & Impossibility Results
1. **The Classical CW Laser Barrier**: Ambainis, Filmus, and Le Gall (`[ambainis2015fast]`, STOC 2015) proved that the classical laser method applied to powers of the Coppersmith-Winograd tensor cannot prove $\omega < 2.3078$.
2. **The Higher-Power CW Laser Barrier**: Josh Alman and Virginia Vassilevska Williams (FOCS 2018) proved that the laser method applied to *any* tensor power of the CW tensor cannot prove $\omega \le 2.168$.
3. **The Group-Theoretic Barrier**: Cohn, Kleinberg, Szegedy, and Umans (2005) proposed realizing matrix multiplication via non-abelian group algebras. Blasiak et al. (2017) proved that abelian group constructions hit structural limits above $\omega \ge 2.11$.

### 5. Contemporary State-of-the-Art & Best Known Bounds (through Nov 2026)
- **World Record Upper Bound**: $\omega < 2.37155$ (`[alman2025more]`, SODA 2025).
- **Dual Padding & Combination**: Williams et al. (`[williams2024new]`, SODA 2024) introduced dual padding to cancel negative diagonal cross-terms.
- **Unconditional Lower Bound**: $\omega \ge 2$ trivially (input size is $2n^2$). No non-trivial lower bound $\omega \ge 2 + \varepsilon$ is known!
- **Unresolved Frontier**: Breaking past the 2.168 tensor power barrier or discovering an entirely new tensor family.

### 6. Status Audit & Resolved vs. Open Boundary
- **Resolved**: Exponent $\omega$ is strictly less than 2.37155. Laser method on CW tensor cannot reach 2.168 (`[ambainis2015fast]`).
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

### 14. Curriculum & Workspace Cross-Links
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
