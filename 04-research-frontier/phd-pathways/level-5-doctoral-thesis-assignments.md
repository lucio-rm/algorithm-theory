# Level 5 Doctoral Preparation & Thesis-Style Assignments (`level-5-doctoral-thesis-assignments.md`)

**Stage**: `04 — Research Frontier & PhD Preparation`  
**Difficulty Classification**: **Level 5 — Doctoral Preparation and Research Training** (per [`AGENTS.md`](../../AGENTS.md) Rule 8)  
**Verification Cutoff Date**: November 15, 2026  
**Synchronized With**: [`phd-pathways/README.md`](README.md), [`open-problems/level-6-frontier-dossiers.md`](../open-problems/level-6-frontier-dossiers.md), [`data/references.json`](../../data/references.json), [`research-ledger/ledger.md`](../../research-ledger/ledger.md), and [`frontier_replications.py`](../frontier_replications.py)

---

## Scope and Pedagogical Calibration (Level 5 vs. Level 6)

Under [`AGENTS.md`](../../AGENTS.md) Rule 8, **Level 5** represents doctoral-level preparation and research training: reading primary STOC/FOCS/SODA/PODS/JACM/SICOMP literature, reconstructing non-trivial proofs, replicating core algorithmic mechanisms in verifiable pure Python 3 standard-library prototypes, conducting controlled ablation studies, diagnosing asymptotic and numerical failure modes, and formulating disciplined research extensions.

Level 5 assignments are **not** unresolved Frontier Research Challenges (**Level 6**), which are documented separately in [`../open-problems/level-6-frontier-dossiers.md`](../open-problems/level-6-frontier-dossiers.md). Every assignment below connects backward to Stages 00–03, anchors every mathematical claim to verified primary sources, and specifies pure Python 3 standard-library implementation boundaries so no existing repository baselines are duplicated.

| # | Assignment Title | Primary Branch / Track | Core Literature Anchor | Linked Level 6 Dossier |
| :-: | :--- | :--- | :--- | :--- |
| **1** | Input-Sparsity Subspace Embeddings & Randomized Low-Rank Approximation | Branch 15 (RandNLA) | `[clarkson2013low]`, `[halko2011finding]`, Nelson & Nguyên (FOCS 2013) | [Dossier 1](../open-problems/level-6-frontier-dossiers.md#dossier-1-deterministic-input-sparsity-low-rank-matrix-approximation) |
| **2** | Worst-Case Optimal Joins, AGM Bounds & Hypertree Width | Branch 16 (Database Theory) | `[atserias2013size]`, `[ngo2018worst]`, `[veldhuizen2014leapfrog]` | [Dossier 2](../open-problems/level-6-frontier-dossiers.md#dossier-2-dynamic-worst-case-optimal-joins-vs-the-omv-conjecture) |
| **3** | Asymptotically Optimal Sampling-Based Motion Planning ($\text{RRT}^* / \text{PRM}^* / \text{FMT}^*$) | Branch 17 (Algorithmic Robotics) | `[karaman2011sampling]`, Janson et al. (IJRR 2015) | [Dossier 3](../open-problems/level-6-frontier-dossiers.md#dossier-3-kinodynamic-canny-reif-polytope-barrier-and-optimal-non-holonomic-planning) |
| **4** | Run-Length Compressed Pangenome Indexing & Sequence-to-Graph Alignment | Branch 18 (Computational Genomics) | `[ferragina2000opportunistic]`, Gagie et al. (JACM 2020), Equi et al. (ICALP 2019) | [Dossier 4](../open-problems/level-6-frontier-dossiers.md#dossier-4-subquadratic-exact-edit-distance-and-pangenome-alignment-vs-seth) |
| **5** | Continuous Greedy, Multilinear Extensions & Matroid Contention Resolution | Branch 19 (Operations Research) | `[vondrak2008optimal]`, `[calinescu2011maximizing]`, Chekuri et al. (SICOMP 2014) | [Dossier 5](../open-problems/level-6-frontier-dossiers.md#dossier-5-adaptive-submodular-maximization-vs-value-oracle-barrier) |
| **6** | $\ell_1$-Interior Point Methods & Dynamic Min-Ratio Cycle Flows | Track 1 (Graph & Continuous Algorithms) | `[chen2022almost]`, `[chen2025maximum]`, `[vandenbrand2024almost]` | [Dossier 6](../open-problems/level-6-frontier-dossiers.md#dossier-6-strongly-polynomial-linear-programming-smales-9th-problem) |
| **7** | Catalytic Tree Evaluation & $\sqrt{t \log t}$-Space Deterministic Time Simulation | Track 2 (Space Complexity) | `[buhrman2014catalytic]`, `[cook2024catalytic]`, `[williams2025deterministic]` | [Dossier 8](../open-problems/level-6-frontier-dossiers.md#dossier-8-eliminating-catalytic-space-cl--l-and-cbpl--cl-extensions) |
| **8** | Fine-Grained SETH/OMv Reductions & Laser-Method Matrix Multiplication Bounds | Track 5 (Complexity & Fine-Grained) | `[backurs2015edit]`, `[alman2025more]`, Henzinger et al. (STOC 2015) | [Dossier 2](../open-problems/level-6-frontier-dossiers.md#dossier-2-dynamic-worst-case-optimal-joins-vs-the-omv-conjecture) & [Dossier 4](../open-problems/level-6-frontier-dossiers.md#dossier-4-subquadratic-exact-edit-distance-and-pangenome-alignment-vs-seth) |
| **9** | Algebraic Proof Complexity, Sum-Check & Transparent Polynomial IOPs (FRI) | Branch 10 (Proof Complexity) | `[shamir-ip-pspace-1992]`, Ben-Sasson et al. (ICALP 2018; EUROCRYPT 2019) | — (Cross-cuts algebraic derandomization & circuit lower bounds) |
| **10** | Good Quantum LDPC Codes, Left-Right Cayley Complexes & High-Dimensional Expanders | Track 3 (HDX & Coding Theory) | `[panteleev2022asymptotically]`, `[leverrier2022efficient]`, `[dinur2022locally]` | — (Cross-cuts quantum PCP & explicit lossless expansion) |
| **11** | Dynamic Optimality of Binary Search Trees & Splay/Greedy Geometry | Track 4 (Modern Data Structures) | `[sleator1985self]`, `[wilber1989lower]`, `[demaine2007dynamic]`, `[demaine2009geometry]` | [Dossier 11](../open-problems/level-6-frontier-dossiers.md#dossier-11-the-dynamic-optimality-conjecture-for-binary-search-trees) |
| **12** | Unique Games Conjecture, High-Dimensional Expanders & Grassmann Expansion | Stage 02 (`02-sdp-sos`) & Track 5 | `[khot2002power]`, `[khot2018pseudorandom]`, `[dinur2023pseudorandom]`, `[goemans1995improved]` | [Dossier 12](../open-problems/level-6-frontier-dossiers.md#dossier-12-khot-s-unique-games-conjecture-and-optimal-inapproximability) |
| **13** | Polynomial Identity Testing (PIT), Algebraic Derandomization & VP vs VNP | Stage 01 (`01-rand`) & Track 5 | `[schwartz1980fast]`, `[kabanets2004derandomizing]`, `[limaye2021superpolynomial]`, `[andrews2024constant]`, `[andrews2025algebraic]` | [Dossier 13](../open-problems/level-6-frontier-dossiers.md#dossier-13-deterministic-polynomial-identity-testing-and-algebraic-circuit-lower-bounds) |
| **14** | Envy-Free Allocation of Indivisible Goods (EFX) & Participatory Budgeting (MES/EJR) | Branch 01 (Economics & Market Design) | `[caragiannis2019unreasonable]`, `[chaudhury2020efx]`, `[akrami2023efx]`, `[peters2020proportionality]`, `[peters2021proportional]` | [Dossier 14](../open-problems/level-6-frontier-dossiers.md#dossier-14-existence-of-efx-allocations-for-general-monotone-valuations) |
| **15** | Uncertified DAG-BFT Consensus Latency vs Optimal Asynchronous VABA | Branch 03 (Distributed Consensus) | `[fischer1985impossibility]`, `[abraham2019asymptotically]`, `[danezis2022narwhal]`, `[spiegelman2022bullshark]`, `[babel2025mysticeti]` | [Dossier 15](../open-problems/level-6-frontier-dossiers.md#dossier-15-asynchronous-byzantine-consensus-and-dag-bft-latency-barriers) |
| **16** | Propositional Proof Complexity, Bounded-Depth Frege & Algebraic IPS Lower Bounds | Branch 10 (Proof Complexity) & Track 5 | `[cook-reckhow-1979]`, `[haken1985intractability]`, `[beame1992exponential]`, `[clegg1996using]`, `[lu2025ac0frege]` | [Dossier 16](../open-problems/level-6-frontier-dossiers.md#dossier-16-super-polynomial-lower-bounds-for-ac0-p-frege-and-tc0-frege) |
| **17** | Overlap Gap Property (OGP) & Low-Degree Polynomial Barriers in Random Optimization | Branch 11 (Statistical Physics) | `[gamarnik2017limits]`, `[gamarnik-ogp-2021]`, `[elalaoui2021optimization]`, `[huang2025tight]` | [Dossier 17](../open-problems/level-6-frontier-dossiers.md#dossier-17-the-statistical-to-computational-gap-and-overlap-gap-property-universality) |
| **18** | Equality Saturation (E-Graphs), Treewidth-Parameterized Extraction & Polyhedral Farkas Scheduling | Branch 20 (`03-compilers`) & Applied Frontiers | `[nelson1980fast]`, `[cytron1991efficiently]`, `[feautrier1992some]`, `[bondhugula2008practical]`, `[willsey2021egg]`, `[zhang2023better]` | [Dossier 18](../open-problems/level-6-frontier-dossiers.md#dossier-18-parameterized-complexity-of-optimal-e-graph-extraction-and-non-affine-polyhedral-compilation) |

---

<a id="assignment-1"></a>
## Assignment 1: Input-Sparsity Subspace Embeddings and Randomized Low-Rank Matrix Approximation

### 1. Title
**Input-Sparsity Oblivious Subspace Embeddings and Power-Iterated Randomized Low-Rank Approximation**

### 2. Research Area and Branch
- **Primary Branch**: [`Branch 15 — Randomized Numerical Linear Algebra (RandNLA) & Linear Sketching`](../../03-beyond-tda/branches/15-randomized-numerical-linear-algebra/README.md) (`03.15`)
- **Cross-Cutting Stage 02/04 Connections**: [`02-advanced-tda/streaming-algorithms-and-linear-sketches/`](../../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md) and [`Level 6 Dossier 1`](../open-problems/level-6-frontier-dossiers.md#dossier-1-deterministic-input-sparsity-low-rank-matrix-approximation)

### 3. Prerequisites
- [`00-prerequisites/mathematical-foundations/`](../../00-prerequisites/mathematical-foundations/README.md): Matrix inner products, singular value decomposition (SVD), spectral and Frobenius norms, Markov/Chebyshev concentration bounds.
- [`01-core-tda/randomized-algorithms/`](../../01-core-tda/randomized-algorithms/README.md): Pairwise and $k$-wise independent hash families, Chebyshev and Chernoff bounds.
- [`02-advanced-tda/streaming-algorithms-and-linear-sketches/`](../../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md): Johnson-Lindenstrauss lemma and CountSketch frequency estimation.

### 4. Problem Context
Computing an exact truncated rank-$k$ SVD of a matrix $A \in \mathbb{R}^{m \times n}$ takes $O(mn \min(m, n))$ arithmetic operations via classical dense orthogonal transformations, or $O(\text{nnz}(A) \cdot k)$ operations per Krylov pass while destroying sparsity through dense orthogonal fill-in. Clarkson and Woodruff (`[clarkson2013low]`, STOC 2013) demonstrated that oblivious sparse sketching (CountSketch) reduces overdetermined regression $\min_x \|Ax - b\|_2$ and $(1 + \varepsilon)$-Frobenius low-rank approximation to **input-sparsity time** $O(\text{nnz}(A)) + \text{poly}(k / \varepsilon)$. Subsequent refinements—including OSNAP (Nelson & Nguyên, FOCS 2013) and trace-inequality tightening (Cohen, SODA 2016)—sharpened sketch row counts from $O(d^2 / \varepsilon^2)$ toward $O((d \log d)/\varepsilon^2)$ while preserving sparsity.

### 5. Required Reading List
1. **`[clarkson2013low]`**: Kenneth L. Clarkson and David P. Woodruff (2013). *Low Rank Approximation and Regression in Input Sparsity Time*. Proceedings of the 45th Annual ACM Symposium on Theory of Computing (STOC 2013), pp. 81–90. DOI: [`10.1145/2488608.2488620`](https://doi.org/10.1145/2488608.2488620), arXiv: [`1207.6365`](https://arxiv.org/abs/1207.6365).
2. **`[woodruff2014sketching]`**: David P. Woodruff (2014). *Sketching as a Tool for Numerical Linear Algebra*. Foundations and Trends in Theoretical Computer Science, Vol. 10, No. 1–2, pp. 1–157. DOI: [`10.1561/0400000060`](https://doi.org/10.1561/0400000060), arXiv: [`1411.4357`](https://arxiv.org/abs/1411.4357).
3. **`[halko2011finding]`**: Nathan Halko, Per-Gunnar Martinsson, and Joel A. Tropp (2011). *Finding Structure with Randomness: Probabilistic Algorithms for Constructing Approximate Matrix Decompositions*. SIAM Review, Vol. 53, No. 2, pp. 217–288. DOI: [`10.1137/090771806`](https://doi.org/10.1137/090771806), arXiv: [`0909.4061`](https://arxiv.org/abs/0909.4061).
4. **External Verified Reference**: Jelani Nelson and Huy L. Nguyên (2013). *OSNAP: Faster Numerical Linear Algebra Algorithms via Sparser Subspace Embeddings*. Proceedings of the 54th Annual IEEE Symposium on Foundations of Computer Science (FOCS 2013). DOI: [`10.1109/FOCS.2013.21`](https://doi.org/10.1109/FOCS.2013.21).
5. **External Verified Reference**: Michael B. Cohen (2016). *Nearly Tight Oblivious Subspace Embeddings by Trace Inequalities*. Proceedings of the 27th Annual ACM-SIAM Symposium on Discrete Algorithms (SODA 2016). DOI: [`10.1137/1.9781611974331.ch21`](https://doi.org/10.1137/1.9781611974331.ch21).
6. **External Verified Reference**: Mina Ghashami, Edo Liberty, Jeff M. Phillips, and David P. Woodruff (2016). *Frequent Directions: Simple and Deterministic Matrix Sketching*. SIAM Journal on Computing (SICOMP), Vol. 45, No. 5, pp. 1762–1792. DOI: [`10.1137/15M1009718`](https://doi.org/10.1137/15M1009718), arXiv: [`1501.01711`](https://arxiv.org/abs/1501.01711).

### 6. Mathematical Formulation
Let $A \in \mathbb{R}^{m \times n}$ have $\text{nnz}(A)$ nonzero entries, target rank $k \ge 1$, accuracy $\varepsilon \in (0, 1/2)$, and failure probability $\delta \in (0, 1/2)$. Let $A_k = \arg\min_{\text{rank}(X) \le k} \|A - X\|_F$ denote the optimal Eckart-Young rank-$k$ matrix.
- **Oblivious Subspace Embedding (OSE)**: A distribution $\mathcal{D}$ over $S \in \mathbb{R}^{r \times m}$ is an $(\varepsilon, \delta, d)$-OSE if for every fixed $d$-dimensional subspace $W \subseteq \mathbb{R}^m$ (represented by an orthonormal basis $U \in \mathbb{R}^{m \times d}$ with $U^\top U = I_d$),
  $$\Pr_{S \sim \mathcal{D}}\Big[\,\|U^\top S^\top S U - I_d\|_2 \le \varepsilon\,\Big] \ge 1 - \delta.$$
- **Approximate Matrix Multiplication (AMM)**: For matrices $B, C$ with $m$ rows, $\mathcal{D}$ satisfies $(\varepsilon, \delta)$-AMM if $\Pr[\|B^\top S^\top S C - B^\top C\|_F \le \varepsilon \|B\|_F \|C\|_F] \ge 1 - \delta$.
- **Sparse OSNAP Embedding**: Each column $j \in [m]$ of $S \in \mathbb{R}^{r \times m}$ contains exactly $s$ nonzero entries $\pm 1 / \sqrt{s}$ placed either in disjoint blocks of size $r/s$ or sampled uniformly without replacement.
- **Input-Sparsity Low-Rank Objective**: Compute factors $U \in \mathbb{R}^{m \times k}, \Sigma \in \mathbb{R}^{k \times k}, V \in \mathbb{R}^{n \times k}$ in $O(\text{nnz}(A)) + \text{poly}(k, \varepsilon^{-1}, \log n)$ operations satisfying
  $$\|A - U \Sigma V^\top\|_F \le (1 + \varepsilon)\|A - A_k\|_F.$$

### 7. Baseline Replication Task
Audit and replicate the existing pure-Python baselines in [`03-beyond-tda/branches/15-randomized-numerical-linear-algebra/randomized_linear_algebra.py`](../../03-beyond-tda/branches/15-randomized-numerical-linear-algebra/randomized_linear_algebra.py), specifically `CountSketch`, `SubsampledRandomizedHadamardTransform`, and `RandomizedSVD`. Verify experimentally on dense and sparse synthetic matrices ($m = 200, n = 80, k = 6$) that:
1. `RandomizedSVD` with $q = 0$ achieves the Halko-Martinsson-Tropp expected error bound $(1 + \sqrt{k/(p-1)})\|A - A_k\|_F$, and subspace power iterations ($q = 1, 2$) suppress flat-spectrum tail amplification.
2. `CountSketch` with $s = 1$ nonzero per column executes in $O(\text{nnz}(A))$ scalar updates without densifying sparse coordinate lists.

### 8. Theoretical Proof/Derivation Task
1. **Second-Moment OSE Proof for Sparse Hashing**: Prove cleanly that a CountSketch matrix $S \in \mathbb{R}^{r \times m}$ with $s = 1$ nonzero per column, 4-wise independent signs $\sigma_i \in \{-1, +1\}$, and pairwise independent bucket hashes $h: [m] \to [r]$ satisfies $\mathbb{E}[\|U^\top S^\top S U - I_d\|_F^2] \le \frac{2 d^2}{r}$ for any orthonormal $U \in \mathbb{R}^{m \times d}$. Deduce via Markov's inequality that $r = O(d^2 / (\varepsilon^2 \delta))$ suffices for an $(\varepsilon, \delta, d)$-OSE.
2. **Reduction from Sketching to $(1 + \varepsilon)$-Frobenius Low-Rank Approximation**: Using the Projection-Cost Preservation / AMM + OSE decomposition of `[clarkson2013low]` and `[woodruff2014sketching]`, prove that if $S$ is an $(\varepsilon_0, \delta, k)$-OSE for $\text{col}(A_k)$ and simultaneously satisfies $(\sqrt{\varepsilon/k}, \delta)$-AMM with $(A - A_k)$ and $U_k$, then projecting $A$ onto $\text{rowspan}(SA)$ (or solving $\min_{\text{rank}(X) \le k} \|SA - SX\|_F$ via a second right sketch $R$) yields $\|A - \tilde{A}_k\|_F \le (1 + O(\varepsilon))\|A - A_k\|_F$.
3. **Deterministic Contrast (Frequent Directions)**: Derive the invariant of Ghashami, Liberty, Phillips, and Woodruff (SICOMP 2016) showing that shrinking squared singular values by $\sigma_\ell^2$ on an $\ell$-row sketch yields $\|A^\top A - B^\top B\|_2 \le \frac{1}{\ell - k}\|A - A_k\|_F^2$ deterministically in $O(mn\ell)$ time, and pinpoint why this violates input-sparsity $O(\text{nnz}(A))$ time when $k$ grows slowly with $n$.

### 9. Algorithmic Implementation Task
Implement a standalone pure Python 3 standard-library module `sparse_randnla_lab.py` (using only `math`, `random`, `collections`, `time`) representing sparse matrices natively in Compressed Sparse Row / coordinate dictionary format `(m, n, entries)` without instantiating dense $m \times n$ arrays for sparse inputs:
1. `class OSNAPSketch`: Supports configurable column sparsity $s \in [1, r]$ using deterministic 4-wise independent hash evaluations (via degree-3 polynomials over a Mersenne prime $\mathbb{F}_p$, $p = 2^{61}-1$) and block-partitioned buckets of size $r/s$.
2. `def sparse_countsketch_low_rank(sparse_A, k, r_sketch, s_sparsity=1, oversample=10, seed=42) -> Tuple[List[List[float]], List[float], List[List[float]]]`: Implements the two-sided Clarkson-Woodruff / Woodruff input-sparsity low-rank solver: compute $S A$ in $O(s \cdot \text{nnz}(A))$ time, apply a second sketch $R$ on the right (or dense QR/Jacobi eigensolver on the $r_{\text{sketch}} \times n$ sketch via `qr_decomposition` and `jacobi_symmetric_eigen` imported from `randomized_linear_algebra.py`), and reconstruct the rank-$k$ factors.
3. `def frequent_directions_deterministic(rows, sketch_rows) -> List[List[float]]`: Pure-Python deterministic Frequent Directions implementation for exact empirical comparison against randomized sketches.

### 10. Experimental Protocol
1. **Sparse Spiked-Covariance Matrices**: Construct sparse matrices $A \in \mathbb{R}^{2000 \times 400}$ of rank $k^* = 8$ corrupted by sparse Gaussian/Rademacher noise at densities $\rho \in \{0.005, 0.02, 0.10\}$ ($\text{nnz}(A) \in [4 \times 10^3, 8 \times 10^4]$).
2. **High-Coherence / Heavy-Row Pathological Regime**: Construct an adversarial sparse matrix whose spectral energy is concentrated in $k$ sparse leverage rows ($\ell_i \approx 1$) vs. a flat-spectrum Wigner-like sparse matrix.
3. **Parameter Sweep**: Vary sketch dimension $r \in \{2k, 4k, k^2, 2k^2\}$, column sparsity $s \in \{1, 2, 4, 8\}$, and compare:
   - CountSketch ($s=1$) vs. OSNAP ($s \in \{2, 4\}$) vs. Gaussian RandSVD (`RandomizedSVD`) vs. Frequent Directions.
   - Run 20 independent trials per configuration with fixed reproducible seeds.

### 11. Evaluation Metrics
1. **Relative Frobenius Reconstruction Ratio**: $\frac{\|A - \tilde{A}_k\|_F}{\|A - A_k\|_F} - 1$ (verifying empirical convergence inside $(0, \varepsilon]$).
2. **Subspace Principal Angle Distortion**: $\|(I - \tilde{U}\tilde{U}^\top) U_k\|_2$ measuring top-$k$ singular subspace alignment.
3. **Sparse Arithmetic Operation Count**: Exact count of scalar multiply-add operations vs. $\text{nnz}(A)$ and dense $mnk$.
4. **Empirical Failure Rate**: Fraction of trials violating $(1+\varepsilon)\|A - A_k\|_F$ as a function of $s$ and $r$ on high-coherence matrices.

### 12. Expected Failure Modes and Subtleties
1. **Hash Collision Blowup on High-Leverage Rows ($s=1$)**: When $s=1$ and $r < k^2 / \varepsilon^2$, two high-leverage rows colliding in the same CountSketch bucket distort singular values by $\Omega(1)$; increasing $s = O(\log d / \varepsilon)$ (OSNAP) suppresses collision variance without dense multiplication.
2. **4-Wise Independence Sensitivity**: Replacing 4-wise independent sign hashes with weak 2-wise linear congruential hashes breaks the fourth-moment bound $\mathbb{E}[\sigma_{i_1}\sigma_{i_2}\sigma_{i_3}\sigma_{i_4}] = 0$, causing systematic bias on structured adversarial signs.
3. **Jacobi Eigensolver Conditioning**: Computing $V$ via Gram matrix $B^\top B$ squares the condition number $\kappa(B)^2$; orthonormalizing $B^\top$ via modified Gram-Schmidt / Householder QR prior to SVD avoids catastrophic precision loss when $\sigma_k / \sigma_1 < 10^{-7}$.

### 13. Extension/Generalization Question
In the two-pass vs. single-pass streaming regime, suppose the input matrix $A$ is revealed row-by-row over a stream where $\text{nnz}(A)$ is small, and we permit **one-pass** sketch updates plus deterministic post-processing. Can OSNAP with $s = O(\varepsilon^{-1} \log(k/\delta))$ be combined with a deterministic Frequent Directions summary of the sketched matrix $S A$ to reduce final output sketch size to $O(k / \varepsilon)$ rows while keeping pass-time $O(\text{nnz}(A) \cdot \varepsilon^{-1} \log k)$? Prove exact spectral-Frobenius error bounds for this hybrid sketch, and contrast it against the **Level 6** barrier of eliminating randomness completely in input-sparsity time ([Dossier 1](../open-problems/level-6-frontier-dossiers.md#dossier-1-deterministic-input-sparsity-low-rank-matrix-approximation)).

### 14. Expected Deliverables
1. Complete LaTeX/Markdown derivations for all three parts of Section 8 (Second-Moment OSE, AMM-to-LRA reduction, Frequent Directions deterministic bound).
2. Pure Python 3 stdlib module `sparse_randnla_lab.py` plus deterministic unit test suite verifying $\text{nnz}$-proportional operation counts and exact orthogonality of reconstructed singular factors.
3. Reproducible benchmark log and ablation tables across sparsity $\rho$, column sparsity $s$, and high-coherence stress instances.

### 15. What Should Not Be Reinvented
- Reuse `dot_product`, `frobenius_norm`, `qr_decomposition`, `jacobi_symmetric_eigen`, `CountSketch`, and `RandomizedSVD` from [`03-beyond-tda/branches/15-randomized-numerical-linear-algebra/randomized_linear_algebra.py`](../../03-beyond-tda/branches/15-randomized-numerical-linear-algebra/randomized_linear_algebra.py) as the dense small-sketch linear algebra kernel and comparison baselines.
- Do not import NumPy, SciPy, or external BLAS libraries; the entire assignment runs under standard-library Python 3.

---

<a id="assignment-2"></a>
## Assignment 2: Worst-Case Optimal Joins, AGM Bounds, and Hypertree Width Decompositions

### 1. Title
**Worst-Case Optimal Joins via Fractional Hypertree Decompositions and Semi-Ring FAQ Aggregation**

### 2. Research Area and Branch
- **Primary Branch**: [`Branch 16 — Database Theory & Worst-Case Optimal Joins (WCOJ)`](../../03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/README.md) (`03.16`)
- **Cross-Cutting Stage 01/02/04 Connections**: [`01-core-tda/linear-programming/`](../../01-core-tda/linear-programming/README.md), [`02-advanced-tda/parameterized-algorithms-and-treewidth/`](../../02-advanced-tda/parameterized-algorithms-and-treewidth/README.md), and [`Level 6 Dossier 2`](../open-problems/level-6-frontier-dossiers.md#dossier-2-dynamic-worst-case-optimal-joins-vs-the-omv-conjecture)

### 3. Prerequisites
- [`01-core-tda/linear-programming/`](../../01-core-tda/linear-programming/README.md): Weak and strong LP duality, complementary slackness, fractional covering and packing.
- [`02-advanced-tda/parameterized-algorithms-and-treewidth/`](../../02-advanced-tda/parameterized-algorithms-and-treewidth/README.md): Tree decompositions, treewidth, Yannakakis acyclic query evaluation.
- [`03-beyond-tda/branches/08-information-theory-and-coding/`](../../03-beyond-tda/branches/08-information-theory-and-coding/README.md): Shannon entropy, chain rule, submodularity of entropy, Shearer's lemma.

### 4. Problem Context
Classical relational optimizers evaluate multi-way conjunctive queries through trees of binary joins, incurring $\Omega(N^2)$ intermediate materializations on cyclic queries such as triangles ($Q_\Delta$) whose true maximum output size is $O(N^{3/2})$. The Atserias-Grohe-Marx (AGM) theorem (`[atserias2013size]`) tied worst-case output size tightly to the fractional edge cover $\rho^*(\mathcal{H})$ of the query hypergraph $\mathcal{H}$, and NPRR (`[ngo2018worst]`) plus Leapfrog Triejoin (`[veldhuizen2014leapfrog]`) matched $O(|\mathcal{H}| N^{\rho^*(\mathcal{H})} \log N)$ runtime. However, on sparse or large cyclic-plus-acyclic queries (e.g., $4$-cycles attached to trees or barbell graphs), running global WCOJ directly incurs $N^{\rho^*}$ even when structural decomposition yields a strictly smaller **fractional hypertree width** $\text{fhtw}(\mathcal{H}) \ll \rho^*(\mathcal{H})$ or **submodular width** $\text{subw}(\mathcal{H})$ (Marx 2013; Khamis-Ngo-Rudra 2016).

### 5. Required Reading List
1. **`[atserias2013size]`**: Albert Atserias, Martin Grohe, and Dániel Marx (2013). *Size Bounds and Query Plans for Relational Joins*. SIAM Journal on Computing, Vol. 42, No. 4, pp. 1737–1767. DOI: [`10.1137/110859440`](https://doi.org/10.1137/110859440).
2. **`[ngo2018worst]`**: Hung Q. Ngo, Ely Porat, Christopher Ré, and Atri Rudra (2018). *Worst-case Optimal Join Algorithms*. Journal of the ACM, Vol. 65, No. 3, Article 14, pp. 1–40. DOI: [`10.1145/3180143`](https://doi.org/10.1145/3180143), arXiv: [`1310.3314`](https://arxiv.org/abs/1310.3314).
3. **`[veldhuizen2014leapfrog]`**: Todd L. Veldhuizen (2014). *Leapfrog Triejoin: A Simple, Worst-Case Optimal Join Algorithm*. Proceedings of the 17th International Conference on Database Theory (ICDT 2014), pp. 214–224. DOI: [`10.5441/002/ICDT.2014.13`](https://doi.org/10.5441/002/ICDT.2014.13), arXiv: [`1210.0481`](https://arxiv.org/abs/1210.0481).
4. **`[olteanu2015size]`**: Dan Olteanu and Jakub Závodný (2015). *Size Bounds for Factorised Representations of Query Results*. ACM Transactions on Database Systems, Vol. 40, No. 1, Article 2, pp. 1–44. DOI: [`10.1145/2656335`](https://doi.org/10.1145/2656335).
5. **External Verified Reference**: Georg Gottlob, Nicola Leone, and Francesco Scarcello (2002). *Hypertree Decompositions and Tractable Queries*. Journal of Computer and System Sciences (JCSS), Vol. 64, No. 3, pp. 579–627. DOI: [`10.1006/jcss.2001.1809`](https://doi.org/10.1006/jcss.2001.1809), arXiv: [`cs/9812022`](https://arxiv.org/abs/cs/9812022).
6. **External Verified Reference**: Dániel Marx (2013). *Tractable Hypergraph Properties for Constraint Satisfaction and Conjunctive Queries*. Journal of the ACM, Vol. 60, No. 6, Article 42. DOI: [`10.1145/2535926`](https://doi.org/10.1145/2535926).
7. **External Verified Reference**: Mahmoud Abo Khamis, Hung Q. Ngo, and Atri Rudra (2016). *FAQ: Questions Asked Frequently*. Proceedings of the 35th ACM SIGMOD-SIGACT-SIGAI Symposium on Principles of Database Systems (PODS 2016), pp. 13–28. DOI: [`10.1145/2902251.2902280`](https://doi.org/10.1145/2902251.2902280).

### 6. Mathematical Formulation
Let $Q$ be a full or quantified conjunctive query over variable set $V$ and hypergraph $\mathcal{H} = (V, \mathcal{E})$, where each hyperedge $e \in \mathcal{E}$ corresponds to relation $R_e$ of size $N_e = |R_e| \le N$.
- **Fractional Edge Cover & AGM Bound**:
  $$\rho^*(\mathcal{H}) = \min\left\{\sum_{e \in \mathcal{E}} x_e : x_e \ge 0,\; \sum_{e \ni v} x_e \ge 1 \;\forall v \in V\right\}, \qquad |Q(D)| \le \prod_{e \in \mathcal{E}} |R_e|^{x_e^*}.$$
- **Tree Decomposition & Fractional Hypertree Width ($\text{fhtw}$)**: A tree decomposition $(T, \{\chi(t)\}_{t \in V(T)})$ of $\mathcal{H}$ has bags $\chi(t) \subseteq V$ satisfying edge coverage and running intersection. Its **fractional hypertree width** is
  $$\text{fhtw}(\mathcal{H}) = \min_{(T, \chi)} \max_{t \in V(T)} \rho^*(\mathcal{H}[\chi(t)]),$$
  where $\rho^*(\mathcal{H}[\chi(t)])$ is the fractional edge cover of the bag $\chi(t)$ by edges of $\mathcal{H}$.
- **Submodular Width ($\text{subw}$)**: Define $\mathcal{S}(\mathcal{H})$ as the set of edge-dominated polymatroids $h: 2^V \to \mathbb{R}_{\ge 0}$ ($h(\emptyset) = 0$, $h$ monotone submodular, and $h(e) \le 1$ for all $e \in \mathcal{E}$). Then
  $$\text{subw}(\mathcal{H}) = \sup_{h \in \mathcal{S}(\mathcal{H})} \min_{(T, \chi)} \max_{t \in V(T)} h(\chi(t)) \le \text{fhtw}(\mathcal{H}).$$
- **Hybrid Evaluation Complexity**: Decompose $\mathcal{H}$ into bags of width $\text{fhtw}$, materialize each bag using Leapfrog Triejoin in $\tilde{O}(N^{\rho^*(\chi(t))})$ time, and execute Yannakakis semi-join reductions over $T$ in $\tilde{O}(N^{\text{fhtw}(\mathcal{H})})$ total time.

### 7. Baseline Replication Task
Replicate and benchmark the Leapfrog Triejoin iterator and AGM fractional LP estimator in [`03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/worst_case_optimal_joins.py`](../../03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/worst_case_optimal_joins.py) (`RelationTrie`, `LeapfrogTrieJoin`, `compute_agm_bound`, `solve_fractional_edge_cover_lp`). Verify:
1. For the triangle query $Q_\Delta$, `LeapfrogTrieJoin` matches $|Q_\Delta| \le N^{3/2}$ work on worst-case $K_{\sqrt{N},\sqrt{N}}$-plus-matching instances while binary hash joins incur $\Theta(N^2)$ intermediate tuples.
2. For a $4$-cycle query $C_4$, notice that pure WCOJ takes $O(N^2 \log N)$ while a 2-bag tree decomposition also yields width $2$, whereas on a **barbell query** ($K_3$ joined to $K_3$ via a bridge edge), $\rho^* = 3$ globally while $\text{fhtw} = 3/2$.

### 8. Theoretical Proof/Derivation Task
1. **Shearer-Entropy Proof of Generalized AGM Bound**: Prove that for any polymatroid $h$ induced by the uniform distribution over $Q(D)$ ($H(X_S)$ over sub-tuples on $S \subseteq V$), the dual fractional independent set LP matches the primal fractional edge cover LP, and construct an explicit adversarial database instance $D^*$ showing that $|Q(D^*)| = \Omega\big(\prod_e |R_e|^{x_e^*}\big)$ up to constant factors when domain sizes are powers of integers.
2. **Complexity Separation Between $\rho^*$, $\text{fhtw}$, and $\text{subw}$**: Construct an explicit family of queries (specifically the 4-cycle $C_4$ and Marx's $k \times k$ grid/cycle-chord query) and prove:
   - For the $2$-triangle barbell query $B_3$, $\rho^*(B_3) = 3$, whereas $\text{fhtw}(B_3) = 3/2$.
   - For $C_4$, $\text{fhtw}(C_4) = 2$, whereas degree-splitting (heavy/light vertex partitioning as in Marx 2013 and InsideOut/PANDA) evaluates $C_4$ Boolean / aggregate queries in $O(N^{3/2})$ time—matching $\text{subw}(C_4) = 3/2$ or treewidth-bounded decompositions depending on projection! Derive the exact heavy/light threshold proof for $C_4$ triangle-like degree splitting.
3. **Semiring Factorized Extension**: Prove that in a commutative semiring $(\mathbb{S}, \oplus, \otimes)$, counting queries ($+, \times$) and tropical shortest-path queries ($\min, +$) commute with variable elimination along a tree decomposition of bounded $\text{fhtw}$, preserving $\tilde{O}(N^{\text{fhtw}})$ complexity without enumerating $Q(D)$.

### 9. Algorithmic Implementation Task
Build a pure Python 3 stdlib module `hypertree_wcoj_engine.py` (using only `bisect`, `collections`, `itertools`, `math`, `time`) that implements:
1. `compute_fhtw_tree_decomposition(hyperedges, max_bags_search=True)`: For queries on $|V| \le 10$ attributes, enumerates variable elimination orderings / chordal triangulations to find a tree decomposition minimizing $\max_t \rho^*(\mathcal{H}[\chi(t)])$ using `solve_fractional_edge_cover_lp` from `worst_case_optimal_joins.py`.
2. `class HybridFHTWExecutor`:
   - Solves each bag $t \in V(T)$ via `LeapfrogTrieJoin` over the relations assigned to cover $\chi(t)$.
   - Performs bottom-up and top-down Yannakakis semi-join reductions along the tree $T$ to prune dangling bag tuples before materializing or aggregating over arbitrary commutative semirings `(zero, one, add, mul)` (e.g., Boolean, Count, Tropical).
3. `evaluate_c4_submodular_degree_split(R1, R2, R3, R4)`: Implements Marx's / Alon-Yuster-Zwick degree-partitioning join plan for $C_4$ splitting vertices into heavy ($\deg \ge \theta$) and light ($\deg < \theta$) sets, choosing optimal $\theta = N^{1/2}$ to beat $O(N^2)$ for $C_4$ counting!

### 10. Experimental Protocol
1. **Query Suite**: Test 4 query families at relation sizes $N \in \{200, 500, 1000, 2000\}$:
   - $Q_\Delta$ (Triangle, $\rho^* = 1.5, \text{fhtw} = 1.5$)
   - $B_3$ (Two triangles connected by an edge, $\rho^* = 3.0, \text{fhtw} = 1.5$)
   - $C_4$ (4-cycle with skewed bipartite hubs vs sparse cycle, $\rho^* = 2.0, \text{fhtw} = 2.0$, degree-split $O(N^{3/2})$ for Boolean/count)
   - $K_4$ (4-clique, $\rho^* = 2.0, \text{fhtw} = 2.0$)
2. **Adversarial & Realistic Data Distributions**: Compare (a) worst-case AGM-tight grid instances, (b) $K_{N/2, N/2}$ false-positive intermediate explosion instances, and (c) power-law Zipfian degree distributions.

### 11. Evaluation Metrics
1. **Empirical Runtime Exponent**: Log-log slope $\hat{\alpha}$ of step count / wall time vs. $N$, comparing Naive Binary Join, Pure `LeapfrogTrieJoin`, `HybridFHTWExecutor`, and Degree-Split $C_4$.
2. **Peak Intermediate Materialization Size**: Maximum number of tuples allocated across intermediate tables divided by $|D| + |Q(D)|$.
3. **Leapfrog Comparison & Seek Overhead**: Total `seek()` calls vs. theoretical $O(|\mathcal{H}| \cdot N^{\text{fhtw}} \log N)$ budget.

### 12. Expected Failure Modes and Subtleties
1. **Global Variable Ordering Mismatch Across Bags**: A single global trie attribute ordering $(A_1, \dots, A_k)$ can be worst-case optimal for bag $t_1$ yet induce $\Omega(N^2)$ Cartesian expansion inside bag $t_2$ unless relations are re-indexed or sliced per bag schema.
2. **Bag Materialization vs. Lazy Enumeration**: Materializing an entire bag $\chi(t)$ when the output of $Q$ is Boolean or small breaks output-sensitive bounds if Yannakakis semi-join filtering is deferred until after full bag joins.
3. **Dynamic Updates Breaking Static Preprocessing**: Rebuilding prefix tries after single-tuple insertions destroys $O(N^{\text{fhtw}})$ amortized efficiency under online updates—motivating the dynamic OMv lower-bound analysis in [Level 6 Dossier 2](../open-problems/level-6-frontier-dossiers.md#dossier-2-dynamic-worst-case-optimal-joins-vs-the-omv-conjecture).

### 13. Extension/Generalization Question
Suppose the database undergoes single-tuple insertions and deletions while maintaining the count $|Q(D)|$ for a query $Q$ of fractional hypertree width $\text{fhtw}(Q) = w$. Derive the exact trade-off between **worst-case update time** $u(N)$ and **query/enumeration delay** $q(N)$ for cyclic queries like $C_4$ and $K_3$ under heavy-light degree thresholds $\theta = N^\alpha$, and identify precisely where the Online Matrix-Vector (OMv) conjecture blocks $O(N^{1/2 - \varepsilon})$ amortized update time ([Level 6 Dossier 2](../open-problems/level-6-frontier-dossiers.md#dossier-2-dynamic-worst-case-optimal-joins-vs-the-omv-conjecture)).

### 14. Expected Deliverables
1. Complete proofs of the AGM dual tight construction, barbell $\rho^*$ vs. $\text{fhtw}$ separation, $C_4$ degree-split bound, and semiring Yannakakis correctness.
2. Pure Python 3 stdlib implementation `hypertree_wcoj_engine.py` with full unit tests comparing exact outputs across binary joins, `LeapfrogTrieJoin`, and `HybridFHTWExecutor`.
3. Empirical log-log scaling plots/tables proving sub-$N^2$ runtime on $B_3$ and $C_4$ counting.

### 15. What Should Not Be Reinvented
- Directly import `RelationTrie`, `LinearKeyIter`, `leapfrog_search`, `LeapfrogTrieJoin`, `solve_fractional_edge_cover_lp`, and `compute_agm_bound` from [`03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/worst_case_optimal_joins.py`](../../03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/worst_case_optimal_joins.py).
- Do not write external SQL parsers or install third-party LP solvers (use the pure-Python solver already provided).

---

<a id="assignment-3"></a>
## Assignment 3: Asymptotically Optimal Sampling-Based Motion Planning ($\text{RRT}^*$, $\text{PRM}^*$, and $\text{FMT}^*$)

### 1. Title
**Asymptotic Optimality, Shrinking-Ball Percolation, and Fast Marching Trees in Configuration-Space Motion Planning**

### 2. Research Area and Branch
- **Primary Branch**: [`Branch 17 — Algorithmic Robotics & Motion Planning`](../../03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/README.md) (`03.17`)
- **Cross-Cutting Stage 01/02/04 Connections**: [`01-core-tda/randomized-algorithms/`](../../01-core-tda/randomized-algorithms/README.md), [`03-beyond-tda/branches/09-computational-geometry-and-tda/`](../../03-beyond-tda/branches/09-computational-geometry-and-tda/README.md), and [`Level 6 Dossier 3`](../open-problems/level-6-frontier-dossiers.md#dossier-3-kinodynamic-canny-reif-polytope-barrier-and-optimal-non-holonomic-planning)

### 3. Prerequisites
- [`00-prerequisites/graph-foundations/`](../../00-prerequisites/graph-foundations/README.md): Dijkstra's shortest path algorithm, priority-queue relaxation invariants.
- [`01-core-tda/randomized-algorithms/`](../../01-core-tda/randomized-algorithms/README.md): Borel-Cantelli lemmas, Poisson point processes, concentration of random geometric graphs.
- [`03-beyond-tda/other-fields/computational-topology-and-persistent-homology.md`](../../03-beyond-tda/other-fields/computational-topology-and-persistent-homology.md): Manifolds, configuration space topology, clearance and homotopy classes.

### 4. Problem Context
Reif (FOCS 1979) proved that generalized multi-body motion planning is $\text{PSPACE}$-hard, and Canny (`[canny1987new]`) established singly-exponential $(n d)^{O(k)}$ exact roadmap complexity in dimension $k$. Sampling-based planners (`[kavraki1996probabilistic]` PRM, `[lavalle2001randomized]` RRT) bypassed algebraic decomposition via collision-checking oracles, yet Karaman and Frazzoli (`[karaman2011sampling]`, IJRR 2011) proved a striking negative theorem: **standard RRT converges to a strictly suboptimal path with probability 1**. They introduced $\text{RRT}^*$ and $\text{PRM}^*$ using a shrinking connection radius $r_n = \gamma (\frac{\log n}{n})^{1/d}$, proving almost-sure convergence to the optimal path cost $c^*$. Subsequently, Janson, Schmerling, Clark, and Pavone (IJRR 2015) introduced the Fast Marching Tree ($\text{FMT}^*$), performing lazy dynamic-programming wavefront expansion directly over $n$ pre-sampled configurations to reduce collision-checking calls dramatically in higher dimensions.

### 5. Required Reading List
1. **`[karaman2011sampling]`**: Sertac Karaman and Emilio Frazzoli (2011). *Sampling-based Algorithms for Optimal Motion Planning*. The International Journal of Robotics Research, Vol. 30, No. 7, pp. 846–894. DOI: [`10.1177/0278364911406761`](https://doi.org/10.1177/0278364911406761), arXiv: [`1105.1186`](https://arxiv.org/abs/1105.1186).
2. **`[kavraki1996probabilistic]`**: Lydia E. Kavraki, Petr Švestka, Jean-Claude Latombe, and Mark H. Overmars (1996). *Probabilistic Roadmaps for Path Planning in High-Dimensional Configuration Spaces*. IEEE Transactions on Robotics and Automation, Vol. 12, No. 4, pp. 566–580. DOI: [`10.1109/70.508439`](https://doi.org/10.1109/70.508439).
3. **`[lavalle2001randomized]`**: Steven M. LaValle and James J. Kuffner Jr. (2001). *Randomized Kinodynamic Planning*. The International Journal of Robotics Research, Vol. 20, No. 5, pp. 378–400. DOI: [`10.1177/02783640122067453`](https://doi.org/10.1177/02783640122067453).
4. **`[canny1987new]`**: John F. Canny (1987). *A New Algebraic Method for Motion Planning and Real Geometry*. Proceedings of the 28th Annual IEEE Symposium on Foundations of Computer Science (FOCS 1987), pp. 39–48. DOI: [`10.1109/SFCS.1987.35`](https://doi.org/10.1109/SFCS.1987.35).
5. **External Verified Reference**: John H. Reif (1979). *Complexity of the Mover's Problem and Generalizations*. Proceedings of the 20th Annual Symposium on Foundations of Computer Science (FOCS 1979). DOI: [`10.1109/SFCS.1979.10`](https://doi.org/10.1109/SFCS.1979.10).
6. **External Verified Reference**: Lucas Janson, Edward Schmerling, Ashley Clark, and Marco Pavone (2015). *Fast Marching Tree: A Fast Marching Sampling-Based Method for Optimal Motion Planning in Many Dimensions*. The International Journal of Robotics Research, Vol. 34, No. 7, pp. 883–921. DOI: [`10.1177/0278364915577958`](https://doi.org/10.1177/0278364915577958).
7. **External Verified Reference**: Michal Kleinbort, Kiril Solovey, Zakary Littlefield, Kostas E. Bekris, and Dan Halperin (2019). *Probabilistic Completeness of RRT for Geometric and Kinodynamic Planning with Forward Propagation*. IEEE Robotics and Automation Letters, Vol. 4, No. 2, pp. 277–283. DOI: [`10.1109/LRA.2018.2888947`](https://doi.org/10.1109/LRA.2018.2888947) (Erratum: Vol. 8, No. 2, pp. 1149–1150, 2023, DOI: [`10.1109/LRA.2023.3236496`](https://doi.org/10.1109/LRA.2023.3236496)).

### 6. Mathematical Formulation
Let $\mathcal{C} \subset [0, 1]^d$ be a $d$-dimensional compact configuration space with Lebesgue measure $\mu(\mathcal{C}_{\text{free}}) > 0$ and obstacle region $\mathcal{C}_{\text{obs}}$. A path $\sigma: [0, 1] \to \mathcal{C}_{\text{free}}$ is **$\delta$-robustly feasible** if the closed $\delta$-tube $\{q \in \mathcal{C} : \inf_{t \in [0, 1]} \|q - \sigma(t)\|_2 \le \delta\}$ lies wholly inside $\mathcal{C}_{\text{free}}$. Define cost $c(\sigma) = \int_0^1 \|\dot{\sigma}(t)\|_2\,dt$ (arc length) and $c^* = \inf \{ c(\sigma) : \sigma \text{ robustly feasible with } \sigma(0)=q_{\text{start}}, \sigma(1) \in \mathcal{X}_{\text{goal}}\}$.
- **Critical Connection Radius**: Let $\zeta_d = \frac{\pi^{d/2}}{\Gamma(d/2 + 1)}$ be the volume of the unit ball in $\mathbb{R}^d$. Karaman and Frazzoli's radius threshold is:
  $$r_n = \gamma \left( \frac{\log n}{n} \right)^{1/d}, \qquad \gamma > \gamma_{\text{RRT}^*}^* = 2 \left( 1 + \frac{1}{d} \right)^{1/d} \left( \frac{\mu(\mathcal{C}_{\text{free}})}{\zeta_d} \right)^{1/d}.$$
- **Suboptimality of RRT**: Let $Y_n^{\text{RRT}}$ denote the shortest path cost found by RRT after $n$ samples. Even when $q_{\text{start}}$ and $q_{\text{goal}}$ can be joined by a straight line segment of cost $c^*$, $\Pr[\liminf_{n \to \infty} Y_n^{\text{RRT}} > c^*] = 1$.
- **Asymptotic Optimality of $\text{RRT}^*$ and $\text{FMT}^*$**: $\Pr[\limsup_{n \to \infty} Y_n = c^*] = 1$, and for $\text{FMT}^*$ with radius $r_n = \gamma_{\text{FMT}^*} \left(\frac{\log n}{n}\right)^{1/d}$ ($\gamma_{\text{FMT}^*} > 2 (1/d)^{1/d} (\mu(\mathcal{C}_{\text{free}})/\zeta_d)^{1/d}$), the collision-check complexity per $n$ samples improves from $O(n \log n)$ rewiring checks in $\text{RRT}^*$ to at most one edge collision check per node in $V_{\text{unvisited}}$!

### 7. Baseline Replication Task
Audit and benchmark `ConfigurationSpace2D`, `RRTPlanner`, and `RRTStarPlanner` in [`03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/robotics_motion_planning.py`](../../03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/robotics_motion_planning.py):
1. Verify empirically on an obstacle-free $[0, 10]^2$ domain with $q_{\text{start}} = (1, 1), q_{\text{goal}} = (9, 9)$ that `RRTPlanner` stabilizes permanently above $c^* = 8\sqrt{2} \approx 11.3137$, whereas `RRTStarPlanner` converges monotonically toward $c^*$ as $n \to 3000$.
2. Instrument `is_collision_free_segment` call counts in `RRTStarPlanner` to measure the quadratic-to-$n \log n$ collision-checking overhead as radius $\gamma$ varies above and below $\gamma^*$.

### 8. Theoretical Proof/Derivation Task
1. **Almost-Sure Suboptimality Proof of Standard RRT**: Following Karaman & Frazzoli (`[karaman2011sampling]`, Theorem 22), prove in complete detail why on a 2D obstacle-free square, if the first branch reaching an $\varepsilon$-ball around $q_{\text{goal}}$ avoids a neighborhood of the straight line segment, standard RRT preserves that initial parent topology forever, forcing $\Pr[\liminf_{n \to \infty} Y_n^{\text{RRT}} > c^*] = 1$.
2. **Borel-Cantelli Shrinking-Ball Optimality Proof for $\text{RRT}^*$ / $\text{PRM}^*$**: Construct a sequence of overlapping balls $B_1, \dots, B_{M_n}$ of radius $\beta r_n$ spaced by $\theta r_n$ along a $\delta$-clear optimal path $\sigma^*$. Derive the exact condition on $\gamma > \gamma^*$ so that $\sum_{n=1}^\infty \Pr[\exists i \in [M_n] : B_i \cap V_n = \emptyset] < \infty$, apply the first Borel-Cantelli Lemma, and show that triangle-inequality rewiring enforces $Y_n^{\text{RRT}^*} \to c^*$ almost surely.
3. **$\text{FMT}^*$ Lazy Collision Checking Guarantee**: Prove Janson et al.'s (2015) lemma showing that in $\text{FMT}^*$, once a node $x \in V_{\text{unvisited}}$ is connected to its minimum-cost collision-free neighbor in $V_{\text{open}} \cap B(x, r_n)$ and moved to $V_{\text{open}}$, it never needs to be revisited or rewired, reducing total segment collision checks across all $n$ nodes to $O(n)$ in expectation under uniform sampling!

### 9. Algorithmic Implementation Task
Implement a pure Python 3 stdlib module `optimal_motion_planners_lab.py` (using only `math`, `random`, `heapq`, `collections`, `time`) extending `robotics_motion_planning.py` to support arbitrary dimension $d \ge 2$ (`ConfigurationSpaceND` with $d$-dimensional hyper-spherical and box obstacles) and implementing:
1. `class PRMStarPlanner`: Multi-query $\text{PRM}^*$ roadmap construction with shrinking radius $r_n = \gamma (\frac{\log n}{n})^{1/d}$, spatial grid hashing / $k$-d tree in pure Python for $O(n \log n)$ neighbor queries, and Dijkstra shortest-path extraction.
2. `class FMTStarPlanner`: Janson et al. (2015) Fast Marching Tree over $n$ uniform/Halton points in $[0, 1]^d$, maintaining $V_{\text{open}}$ as a `heapq` min-heap, $V_{\text{unvisited}}$, and $V_{\text{closed}}$, performing lazy local minimum-cost parent selection with single-pass collision verification.
3. `class HaltonSampler`: Deterministic low-discrepancy quasi-Monte Carlo Halton sequence generator (via prime bases $2, 3, 5, \dots$) for comparing deterministic sampling vs. uniform i.i.d. sampling in $\text{PRM}^*$ and $\text{FMT}^*$.

### 10. Experimental Protocol
1. **High-Dimensional Scalability Benchmark ($d \in \{2, 3, 4, 6\}$)**: Evaluate $\text{RRT}$, $\text{RRT}^*$, $\text{PRM}^*$, and $\text{FMT}^*$ on a $d$-dimensional unit hypercube $[0, 1]^d$ containing a central spherical obstacle and a narrow double-slit baffle wall across sample budgets $n \in \{250, 500, 1000, 2000, 4000\}$.
2. **Critical Radius Phase Transition Sweep**: Fix $d = 3, n = 1500$ and sweep $\gamma \in \{0.25\gamma^*, 0.5\gamma^*, 0.9\gamma^*, 1.05\gamma^*, 1.5\gamma^*, 2.5\gamma^*\}$ to observe the sharp percolation disconnection phase transition below $\gamma^*$ and the collision-check blowup above $\gamma^*$.
3. **Quasi-Random vs. Uniform Sampling Ablation**: Compare i.i.d. uniform vs. Halton samples on $\text{FMT}^*$ and $\text{PRM}^*$ across 25 seeds for i.i.d. runs.

### 11. Evaluation Metrics
1. **Normalized Suboptimality Gap**: $(c_{\text{alg}}(n) - c^*) / c^*$ vs. sample budget $n$ and runtime.
2. **Collision-Check Efficiency**: Total `is_collision_free_segment` calls required to reach suboptimality $< 5\%$ and $< 1\%$.
3. **Connectivity & Success Probability**: Empirical probability of finding a valid path across narrow passages as a function of $\gamma / \gamma^*$ and $d$.

### 12. Expected Failure Modes and Subtleties
1. **Subcritical Disconnection Below $\gamma^*$**: Choosing $\gamma < (1/d)^{1/d} (\mu(\mathcal{C}_{\text{free}})/\zeta_d)^{1/d}$ causes the random geometric graph to lose giant-component percolation along the optimal path corridor, causing $\text{FMT}^*$ and $\text{PRM}^*$ failure rates to jump discontinuously toward 1.
2. **Curse of Dimensionality in Pure-Python Neighbor Search**: Brute-force $O(n^2)$ neighbor scans dominate runtime for $n > 2000$; grid-cell hashing fails when $r_n$ shrinks unevenly or $d \ge 6$ ($3^d$ neighboring grid cells!), requiring a $k$-d tree with branch-and-bound radius pruning.
3. **Kinodynamic / Non-Holonomic Two-Point BVP Trap**: Applying Euclidean straight-line `steer()` and rewiring to a Dubins car or differential-drive vehicle produces dynamically infeasible kinks—highlighting the fundamental kinodynamic frontier in [Level 6 Dossier 3](../open-problems/level-6-frontier-dossiers.md#dossier-3-kinodynamic-canny-reif-polytope-barrier-and-optimal-non-holonomic-planning).

### 13. Extension/Generalization Question
Implement and analyze an **Informed $\text{RRT}^*$ / Ellipsoidal Rejection Sampler** in $d$ dimensions: once an initial path of cost $c_{\text{best}}$ is found from $q_{\text{start}}$ to $q_{\text{goal}}$, restrict subsequent sampling uniformly to the prolate hyperspheroid $\{x \in \mathcal{C} : \|x - q_{\text{start}}\|_2 + \|x - q_{\text{goal}}\|_2 \le c_{\text{best}}\}$. Quantify analytically how the effective Lebesgue volume $\mu(\mathcal{X}_{\text{informed}})$ shrinks the critical $\gamma^*$ constant and accelerates convergence as $d$ grows, and explain precisely why constructing an analogous tight "informed reachable set" fails under general non-holonomic drift dynamics ([Level 6 Dossier 3](../open-problems/level-6-frontier-dossiers.md#dossier-3-kinodynamic-canny-reif-polytope-barrier-and-optimal-non-holonomic-planning)).

### 14. Expected Deliverables
1. Proofs of RRT suboptimality, $\text{RRT}^*$ Borel-Cantelli optimality, and $\text{FMT}^*$ single-check invariant.
2. Pure Python 3 stdlib module `optimal_motion_planners_lab.py` (with $d$-dimensional $k$-d tree, $\text{PRM}^*$, $\text{FMT}^*$, Halton sampler, and Informed $\text{RRT}^*$ extension) and unit test suite.
3. Benchmark report detailing the percolation phase transition at $\gamma^*$ and collision-check savings of $\text{FMT}^*$ over $\text{RRT}^*$.

### 15. What Should Not Be Reinvented
- Reuse `CircularObstacle`, `RectangularObstacle`, `ConfigurationSpace2D`, `TreeNode`, `euclidean_distance`, `RRTPlanner`, and `RRTStarPlanner` from [`03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/robotics_motion_planning.py`](../../03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/robotics_motion_planning.py) for 2D comparisons and baseline verification.
- Do not depend on SciPy `KDTree`, Shapely, or OMPL.

---

<a id="assignment-4"></a>
## Assignment 4: Run-Length Compressed Pangenome Indexing and Sequence-to-Graph Alignment

### 1. Title
**Run-Length BWT ($r$-Index) Locate Queries and Exact vs. Seeded Alignment on Pangenome Variation Graphs**

### 2. Research Area and Branch
- **Primary Branch**: [`Branch 18 — Computational Biology & Genomics`](../../03-beyond-tda/branches/18-computational-biology-and-genomics/README.md) (`03.18`)
- **Cross-Cutting Stage 01/02/04 Connections**: [`01-core-tda/dynamic-programming/`](../../01-core-tda/dynamic-programming/README.md), [`02-advanced-tda/fine-grained-complexity/`](../../02-advanced-tda/fine-grained-complexity/README.md), [`03-beyond-tda/branches/08-information-theory-and-coding/`](../../03-beyond-tda/branches/08-information-theory-and-coding/README.md), and [`Level 6 Dossier 4`](../open-problems/level-6-frontier-dossiers.md#dossier-4-subquadratic-exact-edit-distance-and-pangenome-alignment-vs-seth)

### 3. Prerequisites
- [`01-core-tda/dynamic-programming/`](../../01-core-tda/dynamic-programming/README.md): Needleman-Wunsch, Smith-Waterman, DAG topological shortest paths.
- [`02-advanced-tda/fine-grained-complexity/`](../../02-advanced-tda/fine-grained-complexity/README.md): Orthogonal Vectors (OV), Strong Exponential Time Hypothesis (SETH), and Backurs-Indyk edit distance hardness.
- [`03-beyond-tda/branches/08-information-theory-and-coding/`](../../03-beyond-tda/branches/08-information-theory-and-coding/README.md): Empirical entropy $H_k(T)$, run-length encoding, prefix sums and rank/select bitvectors.

### 4. Problem Context
When indexing thousands of human haplotypes in a pangenome ($N \sim 10^{12}$ total bases across $10^3$ individuals that differ in $< 0.5\%$ of positions), the classical FM-Index (`[ferragina2000opportunistic]`) still requires $O(N H_k + \frac{N}{s} \log N)$ bits for its Suffix Array (`SA`) sample table to support `locate()` queries, blowing up linearly with the number of genomes $K$. Gagie, Navarro, and Prezza (J. ACM 2020) resolved this bottleneck via the **$r$-index**, proving that both `count(P)` and `locate(P)` execute in $O(r)$ words of space—where $r$ is the number of equal-letter runs in $\text{BWT}(T)$—completely independent of $N$! Simultaneously, aligning reads onto variation graphs (`[garrison2018variation]`) faces a fundamental computational cliff: Equi, Grossi, Mäkinen, and Tomescu (ICALP 2019) proved that even *exact* pattern matching of a string of length $m$ against a general labeled graph with $|E|$ edges requires $\Omega(m |E|^{1 - o(1)})$ time under SETH!

### 5. Required Reading List
1. **`[ferragina2000opportunistic]`**: Paolo Ferragina and Giovanni Manzini (2000). *Opportunistic Data Structures with Applications*. Proceedings of the 41st Annual IEEE Symposium on Foundations of Computer Science (FOCS 2000), pp. 390–398. DOI: [`10.1109/SFCS.2000.892127`](https://doi.org/10.1109/SFCS.2000.892127).
2. **`[pevzner2001eulerian]`**: Pavel A. Pevzner, Haixu Tang, and Michael S. Waterman (2001). *An Eulerian Path Approach to DNA Fragment Assembly*. Proceedings of the National Academy of Sciences (PNAS), Vol. 98, No. 17, pp. 9748–9753. DOI: [`10.1073/pnas.171285098`](https://doi.org/10.1073/pnas.171285098).
3. **`[garrison2018variation]`**: Erik Garrison, Jouni Sirén, Adam M. Novak, Glenn Hickey, Jordan M. Eizenga, Eric T. Dawson, William Jones, Shilpa Garg, Charles Markello, Michael F. Lin, Benedict Paten, and Richard Durbin (2018). *Variation Graph Toolkit Improves Read Mapping by Representing Genetic Variation in the Reference*. Nature Biotechnology, Vol. 36, No. 9, pp. 875–879. DOI: [`10.1038/nbt.4227`](https://doi.org/10.1038/nbt.4227).
4. **`[backurs2015edit]`**: Arturs Backurs and Piotr Indyk (2015). *Edit Distance Cannot Be Computed in Strongly Subquadratic Time (Unless SETH Fails)*. Proceedings of the 47th Annual ACM Symposium on Theory of Computing (STOC 2015), pp. 51–58. DOI: [`10.1145/2746539.2746612`](https://doi.org/10.1145/2746539.2746612), arXiv: [`1412.0348`](https://arxiv.org/abs/1412.0348).
5. **External Verified Reference**: Travis Gagie, Gonzalo Navarro, and Nicola Prezza (2020). *Fully-Functional Suffix Trees and Optimal Text Searching in BWT-Runs Bounded Space*. Journal of the ACM (JACM), Vol. 67, No. 1, Article 2. DOI: [`10.1145/3375890`](https://doi.org/10.1145/3375890).
6. **External Verified Reference**: Massimo Equi, Roberto Grossi, Veli Mäkinen, and Alexandru I. Tomescu (2019). *On the Complexity of String Matching for Graphs*. Proceedings of the 46th International Colloquium on Automata, Languages, and Programming (ICALP 2019), LIPIcs Vol. 132, Article 55. DOI: [`10.4230/LIPIcs.ICALP.2019.55`](https://doi.org/10.4230/LIPIcs.ICALP.2019.55).

### 6. Mathematical Formulation
Let $T \in \Sigma^n$ be a repetitive text (e.g., concatenation of $K$ mutated haplotypes $H_1 \# H_2 \# \dots \# H_K \$$) with Burrows-Wheeler Transform $\text{BWT}(T)$ decomposed into $r$ maximal equal-character runs:
$$r = 1 + |\{ i \in \{1, \dots, n-1\} : \text{BWT}[i] \ne \text{BWT}[i-1] \}|.$$
Let $\text{SA}[0 \dots n-1]$ be the Suffix Array and $\Phi(j) = \text{SA}[(\text{ISA}[j] - 1) \bmod n]$ be the **toehold / predecessor function** returning the text position immediately above position $j$ in the suffix array.
- **Run-Boundary Sampling Theorem**: Store only $\text{SA}[i]$ at indices $i$ where $\text{BWT}[i]$ starts or ends a run (at most $2r$ entries total) plus a predecessor structure mapping run heads to their $\Phi$ targets. For any index $j = \text{SA}[p]$ inside a BWT run where $\text{BWT}[p] = \text{BWT}[p-1] = c$, the LF-step preserves adjacency: $\text{LF}(p) = \text{LF}(p-1) + 1$, hence
  $$\Phi(\text{SA}[p]) = \Phi(\text{SA}[p] - 1) + 1 \quad \text{whenever } \text{SA}[p] \text{ is not a run-boundary sample!}$$
- **Pangenome Variation Graph Alignment**: Given a directed acyclic variation graph $G = (V, E, \ell)$ with node labels $\ell(v) \in \Sigma^+$ and query read $P \in \Sigma^m$, compute either exact walk matching or minimum-cost edit-distance alignment $\min_{\pi \text{ walk in } G} \text{ED}(P, \ell(\pi))$ in $O(m |E|)$ time via layered DAG DP, or accelerate via $k$-mer MEM seeds extracted from an $r$-index over linearized haplotypes.

### 7. Baseline Replication Task
Replicate and stress-test `DeBruijnGraph`, `burrows_wheeler_transform`, `inverse_bwt`, and `FMIndex` in [`03-beyond-tda/branches/18-computational-biology-and-genomics/computational_biology.py`](../../03-beyond-tda/branches/18-computational-biology-and-genomics/computational_biology.py):
1. Construct a synthetic 50-haplotype pangenome where each haplotype of length $L = 400$ mutates $1\%$ of bases from a common ancestor ($N = 20{,}000$).
2. Measure the full dense Suffix Array and `FMIndex` memory footprint vs. the exact number of BWT runs $r$, confirming empirically that $r = O(L + K \cdot \mu L)$ grows sublinearly relative to $N$ at low mutation rate $\mu$.

### 8. Theoretical Proof/Derivation Task
1. **Proof of the $\Phi$-Function Run-Adjacency Lemma (Gagie, Navarro, Prezza J. ACM 2020)**: Prove rigorously that if $p$ and $p - 1$ lie in the same equal-letter run of $\text{BWT}(T)$ (so $T[\text{SA}[p] - 1] = T[\text{SA}[p-1] - 1] = c$), then $\text{LF}(p-1) = \text{LF}(p) - 1$, and therefore $\text{SA}[\text{LF}(p) - 1] = \text{SA}[\text{LF}(p-1)] = \text{SA}[p-1] - 1 = \Phi(\text{SA}[p]) - 1$. Conclude that storing $\text{SA}$ only at the $2r$ run boundaries suffices to evaluate $\Phi$ on *any* text position via a single predecessor query on the $r$ sampled SA values, yielding $O(r)$-space `locate(P)`!
2. **Toehold Backward Search Invariant**: Derive how maintaining the single suffix-array entry $\text{SA}[sp]$ (the "toehold") during each step of backward search over $P[m-1 \dots 0]$ yields the exact coordinate of $\text{SA}[ep-1]$ (or $\text{SA}[sp]$) at termination, from which all $\text{occ} = ep - sp$ occurrences are extracted by iterating $\Phi$ exactly $\text{occ} - 1$ times without storing the full $\text{SA}$ array.
3. **Conditional Lower Bound for Graph Pattern Matching (Equi et al. ICALP 2019)**: Outline the fine-grained reduction from Orthogonal Vectors ($N$ vectors in $\{0, 1\}^d$) to exact string-to-graph pattern matching on a directed graph with $|E| = O(N d)$ edges and pattern length $m = O(N d)$ (or vice versa balancing $|E|$ and $|P|$), demonstrating why $O((|E||P|)^{1-\varepsilon})$ exact graph alignment would refute SETH even for constant alphabet $\Sigma = \{A, C, G, T\}$.

### 9. Algorithmic Implementation Task
Implement a pure Python 3 stdlib module `pangenome_rindex_lab.py` (using only `bisect`, `collections`, `time`, `random`) containing:
1. `class RunLengthBWT`: Encodes $\text{BWT}(T)$ as a list of `(char, run_length)` pairs, builds $O(r)$-space rank support via `bisect` over per-character run-prefix arrays, and implements backward search `count(P)` in $O(m \log r)$ time (or $O(m \log \sigma)$ with small alphabet rank tables).
2. `class RIndex(RunLengthBWT)`: Stores *only* the run-start and run-end $\text{SA}$ samples (`sa_head`, `sa_tail`) and sorted `(sa_val, pred_sa_val)` predecessor table of size $O(r)$, implementing the toehold backward search + $\Phi$-chain `locate(P)` returning exact coordinates in $O(m \log r + \text{occ} \log r)$ time using zero $O(N)$ arrays after construction!
3. `class VariationGraphAligner`: Constructs a DAG pangenome variation graph (reference backbone + SNP/indel bubbles) and implements (a) exact banded/full DAG Myers/Needleman-Wunsch edit distance alignment in $O(m(|V| + |E|))$ time, and (b) $r$-index Maximal Exact Match (MEM) seed-and-extend alignment onto haplotype paths.

### 10. Experimental Protocol
1. **Repetitive Pangenome Scaling**: Generate synthetic pangenome collections with $K \in \{1, 5, 10, 25, 50, 100\}$ haplotypes of length $L = 1000$ under SNP/indel mutation rates $\mu \in \{0.001, 0.005, 0.02, 0.10\}$.
2. **Space vs. Locate Latency Comparison**: Compare `FMIndex` (full `SA` + `Occ` table) against `RIndex` ($O(r)$ space) on exact `count(P)` and `locate(P)` queries of lengths $m \in \{15, 30, 60\}$ with varying $\text{occ} \in [1, 100]$.
3. **Variation Graph Alignment Accuracy vs. Speed**: Compare exact DAG alignment against `RIndex` MEM seed-and-extend on noisy PacBio/Illumina synthetic reads ($1\%$ and $5\%$ error rates) across bubble-rich pangenome DAGs.

### 11. Evaluation Metrics
1. **Compression Ratio ($N / r$) and Index Space**: Memory footprint (counted via explicit array lengths in `RIndex` vs. `FMIndex`).
2. **Toehold & $\Phi$-Locate Correctness**: $100\%$ exact set equality between `RIndex.locate(P)` and naive `FMIndex.locate(P)` across all queries.
3. **Seeded Alignment Sensitivity & Speedup**: Fraction of reads recovering the exact optimal DAG edit-distance score alongside speedup factor over $O(m |E|)$ full DP.

### 12. Expected Failure Modes and Subtleties
1. **Off-by-One Wrap-Around at Sentinel `$` in $\Phi$**: When $\text{SA}[p] = 0$, $\text{SA}[p] - 1$ wraps modulo $n$ to $n - 1$ (pointing to `$`). Failing to handle cyclic index arithmetic or multiple `#` haplotype separators corrupts $\Phi$-chains across haplotype boundaries.
2. **High Divergence Collapse ($r \to N$)**: When mutation rate $\mu$ rises toward $10\%$, $\text{BWT}$ runs fragment so $r = \Theta(N)$, erasing the $r$-index space advantage relative to succinct wavelet-tree FM-indices.
3. **Combinatorial Bubble Explosion in Variation Graphs**: Naive seed extension across densely clustered SNP bubbles generates exponentially many candidate paths unless dynamic-programming DAG pruning is restricted to localized topological windows—reflecting the fundamental quadratic barrier analyzed in [Level 6 Dossier 4](../open-problems/level-6-frontier-dossiers.md#dossier-4-subquadratic-exact-edit-distance-and-pangenome-alignment-vs-seth).

### 13. Extension/Generalization Question
Given a pangenome DAG $G = (V, E)$ formed by $K$ aligned haplotypes containing $B$ localized variation bubbles (where bubble vertices have bounded feedback/pathwidth $w$), derive a **path-width-parameterized exact edit-distance algorithm** running in $O(m \cdot |V| \cdot f(w))$ time or characterize when transforming $G$ into an **Elastic Founder Graph** eliminates exponential path explosion while preserving exact read-mapping sensitivity. Contrast your bounded-width regime against Equi et al.'s (ICALP 2019) general SETH barrier in [Level 6 Dossier 4](../open-problems/level-6-frontier-dossiers.md#dossier-4-subquadratic-exact-edit-distance-and-pangenome-alignment-vs-seth).

### 14. Expected Deliverables
1. Complete proof of the $\Phi$-function run-adjacency lemma, toehold invariant, and Equi et al. SETH graph-matching reduction sketch.
2. Pure Python 3 stdlib module `pangenome_rindex_lab.py` with automated equivalence unit tests against `computational_biology.py`.
3. Empirical report comparing $O(r)$ memory scaling, `locate` correctness, and DAG vs. seeded pangenome alignment performance.

### 15. What Should Not Be Reinvented
- Reuse `DeBruijnGraph`, `burrows_wheeler_transform`, `inverse_bwt`, and `FMIndex` from [`03-beyond-tda/branches/18-computational-biology-and-genomics/computational_biology.py`](../../03-beyond-tda/branches/18-computational-biology-and-genomics/computational_biology.py) as verification oracles and baseline structures.
- Do not build external Cython extensions or call `pysam`/`biopython`.

---

<a id="assignment-5"></a>
## Assignment 5: Continuous Greedy, Multilinear Extensions, and Matroid Contention Resolution

### 1. Title
**Continuous Greedy Optimization of the Multilinear Extension with Pipage Rounding and Contention Resolution Schemes**

### 2. Research Area and Branch
- **Primary Branch**: [`Branch 19 — Algorithmic Operations Research & Combinatorial Optimization`](../../03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/README.md) (`03.19`)
- **Cross-Cutting Stage 02/04 Connections**: [`02-advanced-tda/matroid-and-submodular-optimization/`](../../02-advanced-tda/matroid-and-submodular-optimization/README.md) and [`Level 6 Dossier 5`](../open-problems/level-6-frontier-dossiers.md#dossier-5-adaptive-submodular-maximization-vs-value-oracle-barrier)

### 3. Prerequisites
- [`01-core-tda/greedy/`](../../01-core-tda/greedy/README.md): Rado-Edmonds matroid greedy theorem for linear objectives.
- [`02-advanced-tda/matroid-and-submodular-optimization/`](../../02-advanced-tda/matroid-and-submodular-optimization/README.md): Matroid rank axioms, matroid polytope $P(\mathcal{M})$, Nemhauser-Wolsey-Fisher $(1 - 1/e)$ greedy theorem for cardinality constraints.
- [`01-core-tda/randomized-algorithms/`](../../01-core-tda/randomized-algorithms/README.md): Chernoff concentration bounds and randomized rounding.

### 4. Problem Context
While the discrete greedy algorithm achieves the optimal $1 - 1/e$ approximation for monotone submodular maximization under a uniform cardinality constraint (`[nemhauser1978analysis]`), it degrades to $1/2$ over a general **matroid constraint** $\mathcal{M} = (V, \mathcal{I})$. Vondrák (`[vondrak2008optimal]`, STOC 2008) and Călinescu, Chekuri, Pál, and Vondrák (`[calinescu2011maximizing]`, SICOMP 2011) closed this gap to the information-theoretically and $\text{NP}$-hard optimal $1 - 1/e$ by lifting $f: 2^V \to \mathbb{R}_{\ge 0}$ to its **multilinear extension** $F(x) = \mathbb{E}_{R \sim x}[f(R)]$ over the matroid polytope $P(\mathcal{M})$, solving a Frank-Wolfe-style **Continuous Greedy** differential equation, and rounding the fractional solution $x^* \in P(\mathcal{M})$ losslessly via **Pipage Rounding** or **Swap Rounding**. Chekuri, Vondrák, and Zenklusen (SICOMP 2014) subsequently unified rounding across matroid intersections and knapsack constraints via **Contention Resolution Schemes (CRS)**.

### 5. Required Reading List
1. **`[nemhauser1978analysis]`**: George L. Nemhauser, Laurence A. Wolsey, and Marshall L. Fisher (1978). *An Analysis of Approximations for Maximizing Submodular Set Functions—I*. Mathematical Programming, Vol. 14, No. 1, pp. 265–294. DOI: [`10.1007/BF01588971`](https://doi.org/10.1007/BF01588971).
2. **`[vondrak2008optimal]`**: Jan Vondrák (2008). *Optimal Approximation for Submodular Maximization over a Matroid*. Proceedings of the 40th Annual ACM Symposium on Theory of Computing (STOC 2008), pp. 67–74. DOI: [`10.1145/1374376.1374389`](https://doi.org/10.1145/1374376.1374389).
3. **`[calinescu2011maximizing]`**: Gruia Călinescu, Chandra Chekuri, Martin Pál, and Jan Vondrák (2011). *Maximizing a Monotone Submodular Function Subject to a Matroid Constraint*. SIAM Journal on Computing, Vol. 40, No. 6, pp. 1740–1766. DOI: [`10.1137/080733991`](https://doi.org/10.1137/080733991).
4. **`[oxley2011matroid]`**: James Oxley (2011). *Matroid Theory (2nd Edition)*. Oxford University Press. DOI: [`10.1093/acprof:oso/9780198566946.001.0001`](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001).
5. **External Verified Reference**: Uriel Feige (1998). *A threshold of ln n for approximating set cover*. Journal of the ACM (JACM), Vol. 45, No. 4, pp. 634–652. DOI: [`10.1145/285055.285059`](https://doi.org/10.1145/285055.285059).
6. **External Verified Reference**: Chandra Chekuri, Jan Vondrák, and Rico Zenklusen (2014). *Submodular Function Maximization via the Multilinear Relaxation and Contention Resolution Schemes*. SIAM Journal on Computing (SICOMP), Vol. 43, No. 6, pp. 1831–1879. DOI: [`10.1137/110839655`](https://doi.org/10.1137/110839655).

### 6. Mathematical Formulation
Let $\mathcal{M} = (V, \mathcal{I})$ be a matroid of rank $r$ on ground set $V = [n]$ with rank function $\text{rk}_{\mathcal{M}}$ and base/independent-set polytope
$$P(\mathcal{M}) = \{ x \in \mathbb{R}_{\ge 0}^n : x(S) \le \text{rk}_{\mathcal{M}}(S) \;\forall S \subseteq V \}.$$
Let $f: 2^V \to \mathbb{R}_{\ge 0}$ be monotone submodular with $f(\emptyset) = 0$. Its **multilinear extension** $F: [0, 1]^n \to \mathbb{R}_{\ge 0}$ is:
$$F(x) = \sum_{S \subseteq V} f(S) \prod_{i \in S} x_i \prod_{j \notin S} (1 - x_j) = \mathbb{E}_{R \sim x}[f(R)].$$
- **Concavity Along Non-Negative Directions**: $\frac{\partial F}{\partial x_i}(x) = \mathbb{E}[f(R \cup \{i\}) - f(R \setminus \{i\})] \ge 0$ (by monotonicity), and $\frac{\partial^2 F}{\partial x_i \partial x_j}(x) \le 0$ for all $i \ne j$ (by submodularity), while $F$ is linear along each coordinate axis ($\frac{\partial^2 F}{\partial x_i^2} = 0$).
- **Continuous Greedy Trajectory**: Starting at $x(0) = 0$, evolve $\frac{dx}{dt} = v(x(t))$ for $t \in [0, 1]$, where
  $$v(x) = \arg\max_{v \in P(\mathcal{M})} \langle v, \nabla F(x) \rangle,$$
  computed exactly at each discretized step $t_k = k \Delta t$ via Edmonds' greedy algorithm on $\mathcal{M}$ with Monte Carlo gradient estimates $\hat{g} \approx \nabla F(x)$.

### 7. Baseline Replication Task
Inspect and run `SubmodularFunction`, `SetCoverageFunction`, `FacilityLocationFunction`, `greedy_submodular_maximization`, and `lazy_greedy_submodular_maximization` in [`03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/combinatorial_optimization.py`](../../03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/combinatorial_optimization.py). Construct an explicit **partition matroid** instance (two parts $V_1, V_2$, selecting at most $1$ element per part) showing that the discrete greedy algorithm returns only $\frac{1}{2}\text{OPT} + \varepsilon$ while a fractional solution in $P(\mathcal{M})$ captures $(1 - 1/e)\text{OPT}$.

### 8. Theoretical Proof/Derivation Task
1. **Directional Concavity & Continuous Greedy ODE Bound**: Prove rigorously from $F(x) = \mathbb{E}_{R \sim x}[f(R)]$ that for any $x \in [0, 1]^n$ and $d \ge 0$, the function $\phi(\xi) = F(x + \xi d)$ is concave on $[0, 1]$. Deduce that for any optimal discrete set $OPT \in \mathcal{I}$, the directional derivative along $y = \mathbf{1}_{OPT} \vee x - x$ satisfies $\langle \mathbf{1}_{OPT}, \nabla F(x) \rangle \ge F(OPT \vee x) - F(x) \ge f(OPT) - F(x)$. Solve the differential inequality $\frac{d}{dt} F(x(t)) \ge f(OPT) - F(x(t))$ to prove $F(x(1)) \ge (1 - 1/e) f(OPT)$, and analyze the discretization error of step size $\Delta t = 1/T$ plus Monte Carlo gradient variance with $M$ samples.
2. **Exactness of Pipage Rounding / Swap Rounding on Matroid Polytopes**: Prove that for any two coordinates $i, j$ inside a tight constraint set $S$ ($x(S) = \text{rk}_{\mathcal{M}}(S)$) of $P(\mathcal{M})$, moving along $e_i - e_j$ preserves feasibility in $P(\mathcal{M})$ and convexity of $g(t) = F(x + t(e_i - e_j))$ implies $\max(F(x + t^+ (e_i - e_j)), F(x - t^- (e_i - e_j))) \ge F(x)$! Prove that deterministic or randomized **Swap Rounding** over a convex combination of matroid bases $x = \sum_{\ell=1}^T \frac{1}{T} \mathbf{1}_{B_\ell}$ produces an integral basis $B \in \mathcal{B}(\mathcal{M})$ satisfying $\mathbb{E}[f(B)] \ge F(x)$ in $O(T \cdot r)$ exchanges!
3. **Matroid CRS Guarantees**: Define a $(b, c)$-balanced Contention Resolution Scheme (Chekuri, Vondrák, Zenklusen 2014) and prove how combining $c_1$-CRS for $\mathcal{M}_1$ and $c_2$-CRS for $\mathcal{M}_2$ immediately yields a $(c_1 c_2)$-selectable scheme for the matroid intersection $\mathcal{M}_1 \cap \mathcal{M}_2$.

### 9. Algorithmic Implementation Task
Create a pure Python 3 stdlib module `continuous_greedy_matroid.py` (using only `math`, `random`, `heapq`, `collections`, `time`) providing:
1. `class Matroid(ABC)` with concrete implementations: `PartitionMatroid`, `GraphicMatroid` (spanning forest via Union-Find), and `UniformMatroid`, each supporting `is_independent(S)`, `max_weight_basis(weights)`, and `exchange_circuit_element(B1, B2)` for basis swap moves.
2. `def continuous_greedy(f, matroid, steps=50, mc_samples=200, seed=42) -> Tuple[List[float], List[Set[int]]]`: Estimates $\nabla F(x)$ via independent Bernoulli samples $R \sim x$ (storing the explicit convex decomposition $x = \frac{1}{T}\sum_{t=1}^T \mathbf{1}_{B_t}$ of greedy bases $B_t$).
3. `def swap_rounding(bases, matroid, f, rng) -> Set[int]`: Implements Chekuri-Vondrák-Zenklusen randomized **Swap Rounding** directly on the $T$ basis indicators generated by `continuous_greedy`, merging bases pair-by-pair via matroid strong basis exchange without computing submodular polymatroid tight-set separations.
4. `def monotonic_crs_intersection(x, matroid1, matroid2, rng)`: Implements a Monte Carlo / greedy Contention Resolution Scheme over the intersection of a graphic matroid and a partition matroid.

### 10. Experimental Protocol
1. **Tight $1/2$ Greedy Counterexample & Beyond**: Test `greedy_submodular_maximization` vs. `continuous_greedy` + `swap_rounding` on (a) adversarial 2-part partition matroids, (b) Maximum Coverage over graphic matroids (choosing acyclic sensor communication trees maximizing target coverage), and (c) Matroid Intersection (`GraphicMatroid` $\cap$ `PartitionMatroid`) with $n \in \{20, 40, 80\}$.
2. **Discretization & Variance Sensitivity**: Sweep step count $T \in \{10, 25, 50, 100\}$ and Monte Carlo samples $M \in \{20, 100, 500\}$ across 30 trials per setting.

### 11. Evaluation Metrics
1. **Empirical Approximation Ratio**: $f(S_{\text{alg}}) / f(S_{\text{OPT}})$ (against brute-force/branch-and-bound exact optimum on $n \le 24$ instances, and against LP/multilinear upper bounds on $n > 24$).
2. **Swap Rounding Loss**: $f(B_{\text{rounded}}) - \hat{F}(x)$ verifying zero expected rounding degradation.
3. **Value-Oracle Query Complexity**: Total calls to `f.evaluate(S)` vs. $(1 - 1/e) - \varepsilon$ convergence.

### 12. Expected Failure Modes and Subtleties
1. **Non-Monotone $f$ Breaking Directional Monotonicity**: On non-monotone submodular functions (e.g., Graph Max-Cut), $F(x(1))$ can fall below $1 - 1/e$ unless coordinates are upper-bounded by measured continuous greedy (`Measured Continuous Greedy`, Feldman-Naor-Schwartz FOCS 2011) or coordinates are restricted by $(1 - x_i)$ damping.
2. **Dependent Gradient Estimation Bias**: Reusing the same random sample $R \sim x$ across all $n$ coordinates without clamping $R \setminus \{i\}$ vs. $R \cup \{i\}$ creates positive correlation or variance spikes; using common random numbers reduces variance while maintaining unbiasedness per coordinate.
3. **Sequential Oracle Bottleneck**: `continuous_greedy` executes $T$ inherently sequential Euler steps, motivating the adaptive-round barrier analyzed in [Level 6 Dossier 5](../open-problems/level-6-frontier-dossiers.md#dossier-5-adaptive-submodular-maximization-vs-value-oracle-barrier).

### 13. Extension/Generalization Question
Suppose the submodular maximization problem operates over **stochastic item realizations** (Adaptive Submodularity of Golovin & Krause, JAIR 2011) or a **parallel low-adaptivity value-oracle model** (Balkanski & Singer, STOC 2018). Derive an $O(\log n)$-round parallel adaptive sampling variant of Continuous Greedy over a uniform matroid, quantify its approximation ratio vs. $1 - 1/e - \varepsilon$, and pinpoint why extending sublogarithmic adaptive rounds to general matroid intersections runs into the value-oracle barrier detailed in [Level 6 Dossier 5](../open-problems/level-6-frontier-dossiers.md#dossier-5-adaptive-submodular-maximization-vs-value-oracle-barrier).

### 14. Expected Deliverables
1. Complete proofs of multilinear directional concavity, $(1 - 1/e - O(1/T))$ Continuous Greedy convergence, Swap Rounding martingale preservation, and product CRS bounds.
2. Pure Python 3 stdlib module `continuous_greedy_matroid.py` with unit tests verifying matroid exchange axioms and approximation guarantees.
3. Benchmark report contrasting discrete greedy ($1/2$) against Continuous Greedy + Swap Rounding ($1 - 1/e$) and CRS intersections.

### 15. What Should Not Be Reinvented
- Reuse `SubmodularFunction`, `SetCoverageFunction`, `FacilityLocationFunction`, `greedy_submodular_maximization`, and `lazy_greedy_submodular_maximization` from [`03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/combinatorial_optimization.py`](../../03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/combinatorial_optimization.py).
- Do not call `scipy.optimize`, CVXPY, or Gurobi.


---

<a id="assignment-6"></a>
## Assignment 6: Almost-Linear Minimum-Cost Flow and Dynamic Interior-Point Graphs

### 1. Title
**$\ell_1$-Interior Point Methods, Dynamic Minimum-Ratio Cycles, and Almost-Linear Minimum-Cost Flow**

### 2. Research Area and Branch
- **Primary Track**: [`Track 1 — Graph Algorithms, Flows, and Continuous Optimization`](README.md#track-1-modern-graph--continuous-algorithms) & [`04-research-frontier/research-areas/modern-graph-and-flow-algorithms.md`](../research-areas/modern-graph-and-flow-algorithms.md)
- **Cross-Cutting Stage 01/02/04 Connections**: [`01-core-tda/network-flows/`](../../01-core-tda/network-flows/README.md), [`01-core-tda/linear-programming/`](../../01-core-tda/linear-programming/README.md), [`02-advanced-tda/dynamic-and-nearly-linear-flows/`](../../02-advanced-tda/dynamic-and-nearly-linear-flows/README.md), and [`Level 6 Dossier 6`](../open-problems/level-6-frontier-dossiers.md#dossier-6-strongly-polynomial-linear-programming-smales-9th-problem)

### 3. Prerequisites
- [`01-core-tda/network-flows/`](../../01-core-tda/network-flows/README.md): Residual graphs, augmenting paths, Dinic blocking flows, Goldberg-Tarjan push-relabel, minimum-mean cycle canceling.
- [`01-core-tda/linear-programming/`](../../01-core-tda/linear-programming/README.md): Primal-dual LP optimality, complementary slackness, KKT conditions.
- [`02-advanced-tda/dynamic-and-nearly-linear-flows/`](../../02-advanced-tda/dynamic-and-nearly-linear-flows/README.md): Graph Laplacians $B^\top W B$, electrical flows, $\ell_2$ interior point methods (`[madry2016navigating]`), and multiplicative weights updates.

### 4. Problem Context
Classical combinatorial flow algorithms hit the $\tilde{\Omega}(\min(m^{3/2}, m n^{2/3}))$ augmenting-path barrier (`[edmonds1972theoretical]`, `[dinic1970algorithm]`, `[goldberg1988new]`), while classical $\ell_2$-barrier Interior Point Methods (`[nesterov-nemirovski-1994]`, `[spielman2014nearly]`, `[madry2016navigating]`) required $\tilde{\Omega}(\sqrt{m})$ or $\tilde{\Omega}(m^{1/3})$ Laplacian linear solves. Chen, Kyng, Liu, Peng, Probst Gutenberg, and Sachdeva (`[chen2022almost]` / `[chen2025maximum]`, FOCS 2022 / J. ACM 2025) shattered the $\tilde{O}(m^{1+1/3})$ ceiling by designing an **almost-linear** $m^{1+o(1)} \log U \log C$ algorithm for exact Minimum-Cost Flow with polynomially bounded integer capacities and costs. Their breakthrough replaced $\ell_2$ Newton steps with an **$\ell_1$-IPM** whose subproblems reduce to **dynamic minimum-ratio cycles** maintained under oblivious and eventually deterministic dynamic low-stretch tree embeddings (`[vandenbrand2023deterministic]`, `[chen2024almost]`, `[vandenbrand2024almost]`), while Adrian Vladu (`[vladu2025breaking]`, STOC 2025) recently pushed symmetric $M$-matrix IPMs past the $\tilde{O}(\sqrt{n})$ self-concordant barrier to $\tilde{O}(n^{1/3})$ iterations.

### 5. Required Reading List
1. **`[chen2022almost]`**: Li Chen, Rasmus Kyng, Yang P. Liu, Richard Peng, Maximilian Probst Gutenberg, and Sushant Sachdeva (2022). *Maximum Flow and Minimum-Cost Flow in Almost-Linear Time*. Proceedings of the 63rd Annual IEEE Symposium on Foundations of Computer Science (FOCS 2022), pp. 612–623. DOI: [`10.1109/FOCS54457.2022.00064`](https://doi.org/10.1109/FOCS54457.2022.00064), arXiv: [`2203.00671`](https://arxiv.org/abs/2203.00671). (Journal synthesis: `[chen2025maximum]`, J. ACM 2025, DOI: [`10.1145/3728631`](https://doi.org/10.1145/3728631)).
2. **`[vandenbrand2023deterministic]`**: Jan van den Brand, Li Chen, Rasmus Kyng, Yang P. Liu, Richard Peng, Maximilian Probst Gutenberg, Sushant Sachdeva, and Aaron Sidford (2023). *A Deterministic Almost-Linear Time Algorithm for Minimum-Cost Flow*. Proceedings of the 64th Annual IEEE Symposium on Foundations of Computer Science (FOCS 2023). DOI: [`10.1109/FOCS57990.2023.00037`](https://doi.org/10.1109/FOCS57990.2023.00037), arXiv: [`2309.16629`](https://arxiv.org/abs/2309.16629).
3. **`[chen2024almost]`**: Li Chen, Rasmus Kyng, Yang P. Liu, Simon Meierhans, and Maximilian Probst Gutenberg (2024). *Almost-Linear Time Algorithms for Incremental Graphs: Cycle Detection, SCCs, s-t Shortest Path, and Minimum-Cost Flow*. Proceedings of the 56th Annual ACM Symposium on Theory of Computing (STOC 2024). DOI: [`10.1145/3618260.3649745`](https://doi.org/10.1145/3618260.3649745).
4. **`[vandenbrand2024almost]`**: Jan van den Brand, Li Chen, Rasmus Kyng, Yang P. Liu, Simon Meierhans, Maximilian Probst Gutenberg, and Sushant Sachdeva (2024). *Almost-Linear Time Algorithms for Decremental Graphs: Min-Cost Flow and More via Duality*. Proceedings of the 65th Annual IEEE Symposium on Foundations of Computer Science (FOCS 2024). DOI: [`10.1109/FOCS61266.2024.00120`](https://doi.org/10.1109/FOCS61266.2024.00120).
5. **`[madry2016navigating]`**: Aleksander Mądry (2016). *Navigating Central Path with Electrical Flows: From Flows to Matchings, and Back*. SIAM Journal on Computing, Vol. 45, No. 6, pp. 1910–1964. DOI: [`10.1145/3006385`](https://doi.org/10.1145/3006385).
6. **`[vladu2025breaking]`**: Adrian Vladu (2025). *Breaking the Barrier of Self-Concordant Barriers: Faster Interior Point Methods for M-Matrices*. Proceedings of the 57th Annual ACM Symposium on Theory of Computing (STOC 2025), arXiv: [`2504.20619`](https://arxiv.org/abs/2504.20619).
7. **External Verified Reference**: Ittai Abraham and Ofer Neiman (2012). *Using Petal-Decompositions to Build a Low Stretch Spanning Tree*. Proceedings of the 44th Annual ACM Symposium on Theory of Computing (STOC 2012), pp. 395–406. DOI: [`10.1145/2213977.2214015`](https://doi.org/10.1145/2213977.2214015).

### 6. Mathematical Formulation
Consider directed Minimum-Cost Flow on $G = (V, E)$ with $|V| = n, |E| = m$, edge-vertex incidence matrix $B \in \mathbb{R}^{m \times n}$, demand vector $d \in \mathbb{Z}^n$ ($\mathbf{1}^\top d = 0$), lower/upper capacities $\ell, u \in \mathbb{Z}^m$, and edge costs $c \in \mathbb{Z}^m$ bounded by $U = \|u\|_\infty, C = \|c\|_\infty$:
$$\min_{f \in \mathbb{R}^m} \; c^\top f \quad \text{s.t.} \quad B^\top f = d, \qquad \ell_e \le f_e \le u_e \quad \forall e \in E.$$
Define the logarithmic potential $\Phi(f)$ parameterized by target objective upper bound $F$ (initially via a known large gap):
$$\Phi(f) = 20 m \log(c^\top f - F^*) + \sum_{e \in E} \Big((u_e - f_e)^{-\alpha} + (f_e - \ell_e)^{-\alpha}\Big), \qquad \alpha = \frac{1}{1000 \log(m U C)}.$$
Defining the **gradient** $g(f)_e = [\nabla \Phi(f)]_e$ and **edge lengths** $\ell(f)_e = (u_e - f_e)^{-1-\alpha} + (f_e - \ell_e)^{-1-\alpha}$ (plus scaling weights), each outer step seeks a circulation $\Delta f$ ($B^\top \Delta f = 0$) solving the **undirected/directed Minimum-Ratio Cycle (MRC)** subproblem:
$$\min_{B^\top \Delta = 0} \frac{\langle g(f), \Delta \rangle}{\|\mathbf{L}(f) \Delta\|_1}, \qquad \text{where } \|\mathbf{L}(f)\Delta\|_1 = \sum_{e \in E} \ell(f)_e |\Delta_e|.$$
Because $\Phi(f)$ is stable under small $\ell_1$-steps ($\|\mathbf{L}(f)\Delta\|_1 \le \kappa \approx O(1/m^{o(1)})$), any circulation achieving a constant-factor approximation to the optimal MRC reduces $\Phi(f)$ by $\Omega(m^{-o(1)})$, yielding $m^{1+o(1)}$ total IPM iterations—provided $g(f), \ell(f)$ change slowly enough (the *stability* invariant) that fundamental cycles of a tree-chain data structure resolve updates in $m^{o(1)}$ amortized time!

### 7. Baseline Replication Task
Inspect and run `EdmondsKarp`, `Dinic`, `PushRelabel`, `MinCostMaxFlow` in [`01-core-tda/network-flows/python/network_flows.py`](../../01-core-tda/network-flows/python/network_flows.py) and `DynamicFlowNetwork`, `ElectricalFlowSolver`, `MWUElectricalMaxFlow` in [`02-advanced-tda/dynamic-and-nearly-linear-flows/algorithm.py`](../../02-advanced-tda/dynamic-and-nearly-linear-flows/algorithm.py):
1. Verify exact objective parity between `MinCostMaxFlow` (successive shortest augmenting paths) and integer-scaled `MWUElectricalMaxFlow` on bipartite and grid networks ($n \le 200$).
2. Measure the Laplacian CG / Cholesky iteration count in `ElectricalFlowSolver` as edge weights span $10^0$ to $10^8$ near the end of an IPM path.

### 8. Theoretical Proof/Derivation Task
1. **$\ell_1$-vs-$\ell_2$ Potential Drop Lemma**: Using Taylor expansion of $x^{-\alpha}$ for $\alpha = o(1/\log m)$, prove rigorously why enforcing the $\ell_1$ trust-region bound $\sum_{e} \ell_e |\Delta_e| \le \varepsilon_{\text{step}}$ (or $\|\mathbf{L}\Delta\|_\infty \le 1/100$) bounds the second-order barrier increase across all edges simultaneously, even though $\ell_1$-steps allow concentrated large updates on a handful of bottleneck edges where $\ell_2$-IPMs stall.
2. **Reduction from Circulation MRC to Simple Cycles**: Prove that for any linear functional $g \in \mathbb{R}^m$ and positive lengths $\ell \in \mathbb{R}_{>0}^m$, the minimum ratio $\min_{B^\top \Delta = 0} \frac{g^\top \Delta}{\|\mathbf{L}\Delta\|_1}$ is attained by a **single simple directed cycle** $C$ in $G \cup G^{\text{rev}}$:
   $$\min_{\Delta : B^\top \Delta = 0} \frac{g^\top \Delta}{\sum_e \ell_e |\Delta_e|} = \min_{\text{simple cycles } C} \frac{\sum_{e \in C} \vec{g}_e}{\sum_{e \in C} \ell_e}$$
   (via cycle decomposition of circulations and mediant inequality $\frac{\sum a_i}{\sum b_i} \ge \min_i \frac{a_i}{b_i}$).
3. **Low-Stretch Tree Cycle-Routing Approximation**: Given an Abraham-Neiman (2012) spanning tree $T$ with $\sum_{e=(u,v) \in E} \frac{\ell(T[u,v])}{\ell_e} \le \tilde{O}(m \log n)$, prove by Markov/reweighting over positive weights $w_e$ that with high probability over a distribution of $O(\log n)$ trees (or deterministic multiplicative weights over edges), at least one off-tree edge $e = (u,v)$ closes a **fundamental cycle** $e \cup T[u,v]$ whose ratio is within $m^{o(1)}$ (or $\tilde{O}(\log n)$) of the optimal circulation ratio whenever the hidden circulation has bounded stretch!

### 9. Algorithmic Implementation Task
Create a pure Python 3 stdlib module `l1_ipm_mincost_flow_lab.py` (using only `math`, `random`, `heapq`, `collections`, `fractions`, `time`) containing:
1. `class LowStretchSpanningTreeBuilder`: Implements deterministic Kruskal-with-reweighted-stretch and randomized star/petal-style low-stretch tree sampling (`stretch(e, T) = dist_T(u,v) / ell(e)`) plus heavy-light path decomposition for $O(\log^2 n)$ cycle-sum queries and flow updates along fundamental tree cycles.
2. `class DynamicMinRatioCycleOracle`: Maintains an ensemble of $k = O(\log n)$ edge-reweighted low-stretch trees (via Multiplicative Weights over edge stretch penalties) supporting `update_edge(e, new_g, new_ell)` and `query_approx_mrc()` returning the best fundamental cycle $C$ (and optional local cycle contraction/branching check).
3. `def l1_ipm_mincost_flow(n, edges, demands, max_iters=5000, tol=1e-6)`: Runs the Chen et al. (`[chen2022almost]`) $\ell_1$-potential IPM from a feasible dummy-edge starting flow, dynamically querying `DynamicMinRatioCycleOracle`, taking clamped steps along the returned cycle, updating only edges whose `(g_e, ell_e)` shifted by $> 10\%$ (*lazy stability filtering*), and rounding the final near-optimal fractional flow to an exact integral optimum via cycle-canceling cleanup.

### 10. Experimental Protocol
1. **Sparse Flow Families**: Test on (a) random planar/grid min-cost transshipment graphs ($n \in \{50, 100, 250, 500\}$, $m \le 2000$), (b) dense bipartite assignment graphs, and (c) hard high-aspect-ratio capacity graphs ($U \in \{10^2, 10^4, 10^6\}$) where Edmonds-Karp degrades.
2. **Stability Churn Measurement**: Log how many edges change $(g_e, \ell_e)$ by $> 10\%$ per IPM iteration to verify empirically that the $\ell_2$-bounded gradient/length drift triggers sublinear ($o(m)$) average updates per step across the trajectory.
3. **Baseline Comparison**: Benchmark `l1_ipm_mincost_flow` vs. `MinCostMaxFlow` and `MWUElectricalMaxFlow` (`[madry2016navigating]`-style $\ell_2$ steps).

### 11. Evaluation Metrics
1. **Exact Integer Cost Optimality**: Verify $c^\top f_{\text{IPM-rounded}} = c^\top f_{\text{exact}}^*$ on $100\%$ of feasible benchmark instances.
2. **Total Cycle Operations & Edge Re-evaluations**: Total fundamental cycle queries, tree rebuilds, and lazy edge updates per factor-2 reduction of potential $\Phi$.
3. **Empirical Iteration Scaling**: Slope of $\log(\text{IPM iterations})$ vs. $\log m$ across fixed dynamic precision.

### 12. Expected Failure Modes and Subtleties
1. **Initial Gap Without Known $F^*$**: If $F^*$ is unknown a priori, binary search over $F$ or homotopy potential scaling is required; setting $F$ too high stalls progress, while setting $F > c^\top f^*$ drives $\log(c^\top f - F)$ undefined!
2. **High-Stretch Bottleneck Edge Trapping**: Without updating edge weights in the Multiplicative Weights tree distribution (or rebuilding when cumulative congestion blows up), a single adversarial off-tree edge can repeatedly fail to appear on low-stretch trees, collapsing potential progress.
3. **Bit-Complexity Dependency vs. Strong Polynomiality**: Because $\alpha^{-1} = \Theta(\log(m U C))$, the Chen et al. (`[chen2022almost]`) iteration count remains weakly polynomial in $\log U, \log C$ rather than purely dependent on $(m, n)$—directly connecting to Smale's 9th Problem ([Level 6 Dossier 6](../open-problems/level-6-frontier-dossiers.md#dossier-6-strongly-polynomial-linear-programming-smales-9th-problem)).

### 13. Extension/Generalization Question
Analyze why the $\ell_1$-IPM framework solves minimum-cost **network flow** ($B^\top f = d$, constraint matrix totally unimodular) in $m^{1+o(1)} \log(UC)$ time, yet **general Linear Programming** ($\min c^\top x : Ax = b, x \ge 0$) remains stuck at $\tilde{O}(n^\omega)$ or $O(m^{1+1/3+\dots})$ unless $A$ has network/graph sparsity, and explain how the straight-line complexity of the central path (Allamigeon, Dadush, Loho, Natura, Végh, FOCS 2022) and Vladu's $M$-matrix acceleration (`[vladu2025breaking]`, STOC 2025) illuminate the barrier toward a strongly polynomial LP solver in [Level 6 Dossier 6](../open-problems/level-6-frontier-dossiers.md#dossier-6-strongly-polynomial-linear-programming-smales-9th-problem).

### 14. Expected Deliverables
1. Complete proofs of the $\ell_1$ potential drop lemma, simple-cycle MRC equivalence, and probabilistic low-stretch fundamental cycle bound.
2. Pure Python 3 stdlib module `l1_ipm_mincost_flow_lab.py` with automated equivalence unit tests against `MinCostMaxFlow`.
3. Empirical report detailing potential trajectories, lazy update rates, and tree-ensemble stretch statistics.

### 15. What Should Not Be Reinvented
- Reuse `FlowEdge`, `EdmondsKarp`, `Dinic`, and `MinCostMaxFlow` from [`01-core-tda/network-flows/python/network_flows.py`](../../01-core-tda/network-flows/python/network_flows.py) and `DynamicFlowNetwork`, `ElectricalFlowSolver`, `MWUElectricalMaxFlow` from [`02-advanced-tda/dynamic-and-nearly-linear-flows/algorithm.py`](../../02-advanced-tda/dynamic-and-nearly-linear-flows/algorithm.py) as verification oracles and baseline solvers.
- Do not call `scipy.optimize.linprog`, `ortools`, or `networkx`.

---

<a id="assignment-7"></a>
## Assignment 7: Catalytic Space, Tree Evaluation, and Square-Root-Space Time Simulation

### 1. Title
**Catalytic Register Machines, the Cook-Mertz Tree Evaluation Algorithm, and Williams' $O(\sqrt{t \log t})$-Space Simulation**

### 2. Research Area and Branch
- **Primary Track**: [`Track 2 — Space Complexity, Derandomization, and Catalytic Computation`](README.md#track-2-space-bounded-computation-catalytic-space--derandomization) & [`04-research-frontier/research-areas/space-bounded-computation-and-catalytic-computing.md`](../research-areas/space-bounded-computation-and-catalytic-computing.md)
- **Cross-Cutting Stage 01/03/04 Connections**: [`01-core-tda/reductions-and-complexity/`](../../01-core-tda/reductions-and-complexity/README.md), [`03-beyond-tda/branches/14-computability-theory-and-mathematical-logic/`](../../03-beyond-tda/branches/14-computability-theory-and-mathematical-logic/README.md), [`04-research-frontier/frontier_replications.py`](../frontier_replications.py), and [`Level 6 Dossier 8`](../open-problems/level-6-frontier-dossiers.md#dossier-8-eliminating-catalytic-space-cl--l-and-cbpl--cl-extensions)

### 3. Prerequisites
- [`01-core-tda/reductions-and-complexity/`](../../01-core-tda/reductions-and-complexity/README.md): Turing machines, time/space complexity classes ($\mathsf{L}, \mathsf{NL}, \mathsf{P}, \mathsf{PSPACE}$), Savitch's theorem ($\mathsf{NL} \subseteq \mathsf{SPACE}[\log^2 n]$).
- [`00-prerequisites/mathematical-foundations/`](../../00-prerequisites/mathematical-foundations/README.md): Finite fields $\mathbb{F}_p$, multilinear/univariate polynomial interpolation, reversible straight-line arithmetic.
- [`04-research-frontier/research-papers/paper-reading-notes.md`](../research-papers/paper-reading-notes.md): Overview of Cook-Mertz (STOC 2024) and Williams (STOC 2025).

### 4. Problem Context
For nearly 50 years, the Hopcroft-Paul-Valiant simulation (`[hopcroft1977time]`, J. ACM 1977) stood unbroken: any deterministic time-$t(n)$ multitape Turing machine can be simulated in space $O(t(n) / \log t(n))$, and many complexity theorists conjectured $\mathrm{TreeEval}_{d,h}$ required $\Omega(h \log d)$ space (`Cook, McKenzie, Wehr, Braverman, Santhanam`, ACM TOCT 2012). First, Buhrman, Cleve, Koucký, Loff, and Speelman (`[buhrman2014catalytic]`, STOC 2014) introduced **catalytic space** ($\mathsf{CL}$): equipping an $O(\log n)$-space machine with a $2^{O(\log n)}$-bit *full* auxiliary memory whose arbitrary initial contents must be **bit-for-bit restored** at termination, and showed $\mathsf{TC}^1 \subseteq \mathsf{CL}$ using reversible register arithmetic. Next, Cook and Mertz (`[cook2024catalytic]`, STOC 2024) converted this mechanism into *clean* sub-logarithmic-squared space, solving Tree Evaluation in $O(\log n \cdot \log\log n)$ clean space! In 2025, two breakthroughs reshaped structural complexity: Cook, Li, Mertz, and Pyne (`[cook2025structure]`, STOC 2025 / ECCC TR24-106) proved unconditionally that catalytic randomized logspace derandomizes ($\mathsf{CBPL} = \mathsf{CL}$), and Ryan Williams (`[williams2025deterministic]`, STOC 2025) reduced general time-$t(n)$ multitape simulation to implicit Tree Evaluation via **block-respecting time graphs**, proving $\mathrm{TIME}[t(n)] \subseteq \mathrm{SPACE}[\sqrt{t(n) \log t(n)}]$!

### 5. Required Reading List
1. **`[hopcroft1977time]`**: John Hopcroft, Wolfgang Paul, and Leslie Valiant (1977). *On Time Versus Space*. Journal of the ACM (JACM), Vol. 24, No. 2, pp. 332–337. DOI: [`10.1145/322015.322018`](https://doi.org/10.1145/322015.322018).
2. **`[buhrman2014catalytic]`**: Harry Buhrman, Richard Cleve, Michal Koucký, Bruno Loff, and Florian Speelman (2014). *Computing with a Full Memory: Catalytic Space*. Proceedings of the 46th Annual ACM Symposium on Theory of Computing (STOC 2014), pp. 857–866. DOI: [`10.1145/2591796.2591874`](https://doi.org/10.1145/2591796.2591874), arXiv: [`1210.4849`](https://arxiv.org/abs/1210.4849).
3. **`[cook2024catalytic]`**: James Cook and Ian Mertz (2024). *Tree Evaluation Is in Space $O(\log n \cdot \log\log n)$*. Proceedings of the 56th Annual ACM Symposium on Theory of Computing (STOC 2024), pp. 1268–1278. DOI: [`10.1145/3618260.3649664`](https://doi.org/10.1145/3618260.3649664), ECCC: `TR23-174`.
4. **`[cook2025structure]`**: James Cook, Jiatu Li, Ian Mertz, and Edward Pyne (2025). *The Structure of Catalytic Space: Capturing Randomness and Time via Compression*. Proceedings of the 57th Annual ACM Symposium on Theory of Computing (STOC 2025), pp. 554–564, ECCC: [`TR24-106`](https://eccc.weizmann.ac.il/report/2024/106/).
5. **`[williams2025deterministic]`**: R. Ryan Williams (2025). *Simulating Time With Square-Root Space*. Proceedings of the 57th Annual ACM Symposium on Theory of Computing (STOC 2025). DOI: [`10.1145/3717823.3718225`](https://doi.org/10.1145/3717823.3718225), arXiv: [`2502.17779`](https://arxiv.org/abs/2502.17779).
6. **External Verified Reference**: Stephen Cook, Pierre McKenzie, Dustin Wehr, Mark Braverman, and Rahul Santhanam (2012). *Pebbles and Branching Programs for Tree Evaluation*. ACM Transactions on Computation Theory (TOCT), Vol. 3, No. 2, Article 4. DOI: [`10.1145/2077336.2077337`](https://doi.org/10.1145/2077336.2077337).
7. **External Verified Reference**: James Cook and Ian Mertz (2020). *Catalytic Approaches to the Tree Evaluation Problem*. Proceedings of the 52nd Annual ACM Symposium on Theory of Computing (STOC 2020), pp. 752–760. DOI: [`10.1145/3357713.3384316`](https://doi.org/10.1145/3357713.3384316).

### 6. Mathematical Formulation
- **Catalytic Machine Model**: A deterministic machine has read-only input tape $x \in \{0,1\}^n$, clean work tape of size $s(n)$, and catalytic tape $\tau \in \Sigma^{c(n)}$ initialized with an arbitrary string $\tau_0$. Computation is valid iff for every input $x$ and *every* initial $\tau_0 \in \Sigma^{c(n)}$:
  1. The machine halts and outputs the correct value $f(x)$; and
  2. At halting, the catalytic tape contains $\tau_0$ identically!
  Class $\mathsf{CL} = \mathsf{CSPACE}[O(\log n)]$ sets $s(n) = O(\log n)$ and $c(n) = 2^{O(\log n)} = \mathrm{poly}(n)$.
- **Tree Evaluation Problem ($\mathrm{TreeEval}_{d, h, k}$)**: Given a complete $d$-ary tree of height $h$ where leaves hold values in $[k]$ and each internal node $u$ stores an explicit lookup table $f_u: [k]^d \to [k]$ (total input bit-size $N = \Theta(d^h k^d \log k)$), compute the root value $v_{\text{root}} \in [k]$.
- **Reversible Clean-Add Register Invariant**: Let registers $R_1, \dots, R_m \in \mathbb{F}_p$ hold arbitrary unknown initial values $\tau_1, \dots, \tau_m$. Over a univariate/low-degree interpolation window of $m$ registers storing coefficients of $P(z) = \sum_{j=0}^{m-1} c_j z^j$, executing the clean-add instruction
  $$R_j \leftarrow R_j + \text{eval\_node}(u, x + z_j \Delta) \pmod p$$
  across evaluation points $z_0, \dots, z_{D}$ recovers $\Delta v_{\text{root}}$ from the *difference* between post- and pre-states of the catalytic window while recursively uncomputing children so every register returns strictly to $\tau_j$!

### 7. Baseline Replication Task
Inspect and run `CatalyticRegisterMachine` and `catalytic_tree_eval_node` in [`04-research-frontier/frontier_replications.py`](../frontier_replications.py):
1. Verify exact bit-for-bit restoration of an arbitrary randomized catalytic vector $\tau \in \mathbb{F}_p^m$ across $100$ distinct random initial states $\tau_0$ for height-$h$ binary trees ($h \in \{3, 4, 5\}$) over $\mathbb{F}_p$.
2. Verify why naive recursive catalytic evaluation would incur $k^{\Omega(h)}$ time without **polynomial encoding / Lagrange interpolation** over clean-add registers.

### 8. Theoretical Proof/Derivation Task
1. **Reversible Straight-Line Program Equivalence (Buhrman et al. STOC 2014)**: Let $C$ be a uniform $\mathsf{NC}^1$ / $\mathsf{TC}^1$ arithmetic circuit over a finite ring $\mathbb{Z}_m$ (or $\mathbb{F}_2$). Construct a clean-add register program over catalytic vector $\tau$ demonstrating why $R_i \leftarrow R_i + R_j \cdot R_k$ can be compiled into a sequence of reversible swaps/additions where $\tau$ returns cleanly to $\tau_0$, proving $\mathsf{NL} \subseteq \mathsf{TC}^1 \subseteq \mathsf{CL}$!
2. **Cook-Mertz Clean Space Derivation ($O(\log n \cdot \log\log n)$)**: Derive the recursion for clean space $S(h, b)$ in the Cook-Mertz algorithm (`[cook2024catalytic]`) when encoding $b$-bit node values into vectors over $\mathbb{F}_p$ via low-degree extensions (with interpolation degree bounded by $O(\log k)$ per coordinate or small prime fields $\mathbb{F}_2$ / $\mathbb{F}_p$). Prove why storing only $O(\log d + \log\log k)$ local pointer/index bits per level while passing the *same* recycled catalytic workspace down to all $d$ children achieves total clean space $O(h \log\log k + \log k)$ (hence $O(\log N \cdot \log\log N)$ for balanced parameters $N \approx k^d$, $d = 2, h \approx \log k$)!
3. **Williams' Block-Respecting Reduction to Implicit TreeEval (STOC 2025)**: Explain the Hopcroft-Paul-Valiant block-respecting multitape Turing machine partition into $T/B$ time-blocks of size $B$ on $m$ tapes, construct the directed computation DAG (of dependency in-degree $O(1)$ and size $O(T/B)$), and prove how splitting the block DAG at optimal block size $B = \sqrt{t \log t}$ converts the $t$-step simulation into an **implicit TreeEval** instance solved in total space $O(\sqrt{t \log t})$!

### 9. Algorithmic Implementation Task
Create a pure Python 3 stdlib module `catalytic_and_sqrt_space_lab.py` (using only `math`, `random`, `collections`, `time`) containing:
1. `class BoundedMultitapeTM`: Clean pure-Python simulator of a $k$-tape deterministic Turing machine running in exact steps $T$ on input $x$, logging per-step tape-head block transitions (`block_size = B`) and exporting the **block-dependency DAG**.
2. `def compile_tm_to_implicit_tree_eval(tm_trace_spec, B) -> Dict`: Implements the deterministic block-respecting DAG flattening (`[williams2025deterministic]`) showing explicitly how each block's output state + tape-block contents are computed from at most $k+1$ predecessor blocks without storing all $T/B$ blocks simultaneously.
3. `def cook_mertz_polynomial_tree_eval(tree_instance, field_prime=17)`: Implements the **polynomial interpolation version** of Cook-Mertz over $\mathbb{F}_p$ (replacing brute-force enumeration with degree-$D$ polynomial root-evaluation via Lagrange/Newton differences across clean-add registers), explicitly counting clean workspace bits, catalytic register reads/writes, and verifying exact catalytic restoration (`tau_after == tau_before`) for every call!

### 10. Experimental Protocol
1. **Catalytic Restoration Stress Test**: Generate $50$ arbitrary random catalytic tapes $\tau_0 \in \mathbb{F}_p^m$ alongside binary and ternary trees ($h \in \{2, 3, 4, 5\}$, alphabet $k \in \{3, 4, 7\}$) and verify $100\%$ output accuracy AND $100\%$ exact catalytic restoration.
2. **Space Trade-off Sweep for Block-Respecting TM Simulation**: Simulate deterministic sorting / addition / palindrome-check TMs of step counts $T \in \{64, 256, 1024\}$ and sweep block size $B \in \{2, \lceil T^{1/3} \rceil, \lceil \sqrt{T} \rceil, \lceil T/\log T \rceil\}$ to measure total clean space $O(B + (T/B)\text{-tree space})$ vs. simulated runtime blowup.

### 11. Evaluation Metrics
1. **Strict Catalytic Restoration Rate**: Exact equality $\tau_{\text{final}} = \tau_{\text{initial}}$ verified at every recursive exit ($100\%$ required).
2. **Peak Clean-Space Bit Footprint**: Maximum clean bits stored simultaneously outside the catalytic tape (explicitly tracking stack height $\times$ frame size).
3. **Time Overhead Factor**: Ratio of catalytic/TreeEval steps vs. $T$ as tree depth $h$ and block size $B$ scale.

### 12. Expected Failure Modes and Subtleties
1. **Clean-Space Stack Leak**: Using standard Python recursion where each call frame caches intermediate node values $O(\log k)$ bits per level secretly consumes $\Omega(h \log k)$ clean space—violating the $o(\log^2 n)$ budget! Stack frames must pass only loop indices/small finite-field interpolation indices $O(\log\log k)$ bits, reading and resetting via the shared catalytic buffer.
2. **Field Characteristic Collision**: Choosing a prime modulus $p \le \deg(P) + 1$ makes evaluation points collide modulo $p$, breaking Lagrange interpolation uniqueness.
3. **Single-Tape vs. Multitape Separation**: Williams' $O(\sqrt{t \log t})$ bound holds for **multitape** Turing machines (and implies $\mathrm{TIME}[t] \subseteq \mathrm{SPACE}[\sqrt{t \log t}]$); naively assuming this collapses catalytic logspace to logspace confuses general time-space tradeoffs with the open $\mathsf{CL} \stackrel{?}{=} \mathsf{L}$ question ([Level 6 Dossier 8](../open-problems/level-6-frontier-dossiers.md#dossier-8-eliminating-catalytic-space-cl--l-and-cbpl--cl-extensions)).

### 13. Extension/Generalization Question
Explain the Cook-Li-Mertz-Pyne (`[cook2025structure]`, STOC 2025) *compress-or-random* framework proving $\mathsf{CBPL} = \mathsf{CL}$ unconditionally: why can catalytic space exploit an arbitrary catalytic string $\tau_0$ either directly as a **pseudo-random seed** when incompressible or compress it to free clean working space when compressible, and why does this argument **not** yet prove $\mathsf{CL} = \mathsf{L}$ (or $\mathsf{BPL} = \mathsf{L}$) without a catalytic tape? Connect your analysis directly to [Level 6 Dossier 8](../open-problems/level-6-frontier-dossiers.md#dossier-8-eliminating-catalytic-space-cl--l-and-cbpl--cl-extensions).

### 14. Expected Deliverables
1. Proofs of reversible $\mathsf{TC}^1 \subseteq \mathsf{CL}$ register compilation, Cook-Mertz clean-space recursion, and Williams' block-DAG reduction.
2. Pure Python 3 stdlib module `catalytic_and_sqrt_space_lab.py` with explicit clean-space accounting and restoration assertions.
3. Benchmark report measuring peak clean bits vs. time blowup across block sizes $B$.

### 15. What Should Not Be Reinvented
- Reuse `CatalyticRegisterMachine` and `catalytic_tree_eval_node` from [`04-research-frontier/frontier_replications.py`](../frontier_replications.py) and Turing machine primitives from [`03-beyond-tda/branches/14-computability-theory-and-mathematical-logic/turing_machine.py`](../../03-beyond-tda/branches/14-computability-theory-and-mathematical-logic/turing_machine.py).
- Do not write simulated pointer leaks outside explicitly tracked clean-register stacks.

---

<a id="assignment-8"></a>
## Assignment 8: Fine-Grained SETH/OMv Conditional Lower Bounds and Laser-Method Matrix Multiplication

### 1. Title
**Fine-Grained Reductions from SETH/OMv and Asymmetric Laser-Method Analysis for $\omega$**

### 2. Research Area and Branch
- **Primary Track**: [`Track 5 — Fine-Grained Complexity, Algebraic Complexity, and Matrix Multiplication`](README.md) & [`02-advanced-tda/fine-grained-complexity/`](../../02-advanced-tda/fine-grained-complexity/README.md)
- **Cross-Cutting Stage 01/03/04 Connections**: [`01-core-tda/divide-and-conquer/`](../../01-core-tda/divide-and-conquer/README.md), [`01-core-tda/dynamic-programming/`](../../01-core-tda/dynamic-programming/README.md), [`Level 6 Dossier 2`](../open-problems/level-6-frontier-dossiers.md#dossier-2-dynamic-worst-case-optimal-joins-vs-the-omv-conjecture), and [`Level 6 Dossier 4`](../open-problems/level-6-frontier-dossiers.md#dossier-4-subquadratic-exact-edit-distance-and-pangenome-alignment-vs-seth)

### 3. Prerequisites
- [`01-core-tda/divide-and-conquer/`](../../01-core-tda/divide-and-conquer/README.md): Strassen's $O(n^{\log_2 7})$ matrix multiplication (`[strassen1969gaussian]`) and master-theorem recurrences.
- [`02-advanced-tda/fine-grained-complexity/`](../../02-advanced-tda/fine-grained-complexity/README.md): Exponential Time Hypothesis (ETH), Strong ETH (SETH), Sparsification Lemma (`[impagliazzo2001complexity]`), Orthogonal Vectors (OV), 3SUM, and APSP equivalences (`[williams2018subcubic]`).

### 4. Problem Context
Fine-grained complexity explains why polynomial-time barriers—such as $n^{2 - o(1)}$ for Edit Distance (`[backurs2015edit]`), $n^{3 - o(1)}$ for dynamic Online Matrix-Vector Multiplication (`Henzinger, Krinninger, Nanongkai, Saranurak`, STOC 2015), and $n^{3 - o(1)}$ combinatorial bounds for All-Pairs Shortest Paths (`[williams2018subcubic]`)—persist despite decades of algorithmic innovation. Meanwhile, algebraic algorithms bypass combinatorial cubic barriers via low-rank tensor decompositions of the **Coppersmith-Winograd tensor** (`Coppersmith & Winograd`, 1990), pushing the matrix multiplication exponent downward through asymmetric hashing (`Duan, Wu, Zhou`, FOCS 2023, $\omega < 2.371866$), higher-power alpha-to-omega optimization (`[williams2024new]`, SODA 2024, $\omega \le 2.371552$), fully asymmetric laser analysis (`[alman2025more]`, SODA 2025, $\omega < 2.371339$), and modern optimization with AlphaEvolve (`Dupont et al.`, arXiv:2608.16884, 2026, $\omega < 2.371177$)—all while encountering fundamental structural barriers proved by Ambainis, Filmus, and Le Gall (STOC 2015) and Alman and Vassilevska Williams (FOCS 2018).

### 5. Required Reading List
1. **`[impagliazzo2001complexity]`**: Russell Impagliazzo, Ramamohan Paturi, and Francis Zane (2001). *Which Problems Have Strongly Exponential Complexity?*. Journal of Computer and System Sciences (JCSS), Vol. 63, No. 4, pp. 512–530. DOI: [`10.1006/jcss.2000.1727`](https://doi.org/10.1006/jcss.2000.1727).
2. **`[williams2018subcubic]`**: Virginia Vassilevska Williams (2018). *Subcubic Equivalences Between Path, Matrix, and Triangle Problems*. Journal of the ACM (JACM), Vol. 65, No. 5, Article 27. DOI: [`10.1145/3186893`](https://doi.org/10.1145/3186893).
3. **`[williams2024new]`**: Virginia Vassilevska Williams, Yinzhan Xu, Zixuan Xu, and Renfei Zhou (2024). *New Bounds for Matrix Multiplication: from Alpha to Omega*. Proceedings of the 2024 Annual ACM-SIAM Symposium on Discrete Algorithms (SODA 2024), pp. 3792–3835. DOI: [`10.1137/1.9781611977912.134`](https://doi.org/10.1137/1.9781611977912.134), arXiv: [`2307.07970`](https://arxiv.org/abs/2307.07970).
4. **`[alman2025more]`**: Josh Alman, Ran Duan, Virginia Vassilevska Williams, Yinzhan Xu, Zixuan Xu, and Renfei Zhou (2025). *More Asymmetry Yields Faster Matrix Multiplication*. Proceedings of the 2025 Annual ACM-SIAM Symposium on Discrete Algorithms (SODA 2025). DOI: [`10.1137/1.9781611978322.63`](https://doi.org/10.1137/1.9781611978322.63), arXiv: [`2404.16349`](https://arxiv.org/abs/2404.16349).
5. **`[fischer2025new]`**: Nick Fischer, Ce Jin, and Yinzhan Xu (2025). *New Applications of 3SUM-Counting in Fine-Grained Complexity and Pattern Matching*. Proceedings of the 2025 Annual ACM-SIAM Symposium on Discrete Algorithms (SODA 2025). DOI: [`10.1137/1.9781611978322.9`](https://doi.org/10.1137/1.9781611978322.9), arXiv: [`2410.20764`](https://arxiv.org/abs/2410.20764).
6. **External Verified Reference**: Monika Henzinger, Sebastian Krinninger, Danupon Nanongkai, and Thatchaphol Saranurak (2015). *Unifying and Strengthening Hardness for Dynamic Problems via the Online Matrix-Vector Multiplication Conjecture*. Proceedings of the 47th Annual ACM Symposium on Theory of Computing (STOC 2015), pp. 21–30. DOI: [`10.1145/2746539.2746609`](https://doi.org/10.1145/2746539.2746609), arXiv: [`1511.06773`](https://arxiv.org/abs/1511.06773).
7. **External Verified Reference**: Don Coppersmith and Shmuel Winograd (1990). *Matrix multiplication via arithmetic progressions*. Journal of Symbolic Computation, Vol. 9, No. 3, pp. 251–280. DOI: [`10.1016/S0747-7171(08)80013-2`](https://doi.org/10.1016/S0747-7171(08)80013-2).
8. **External Verified Reference**: Andris Ambainis, Yuval Filmus, and François Le Gall (2015). *Fast Matrix Multiplication: Limitations of the Coppersmith-Winograd Method*. Proceedings of the 47th Annual ACM Symposium on Theory of Computing (STOC 2015), pp. 585–593. DOI: [`10.1145/2746539.2746554`](https://doi.org/10.1145/2746539.2746554), arXiv: [`1411.5414`](https://arxiv.org/abs/1411.5414).
9. **External Verified Preprint**: Emilien Dupont, Marvin Eisenberger, Borislav Kozlovskii, Abbas Mehrabian, Francisco J. R. Ruiz, Abigail See, Renfei Zhou, Josh Alman, Virginia Vassilevska Williams, and Matej Balog (2026). *Improving the matrix multiplication exponent with modern optimization and AlphaEvolve*. Preprint, arXiv: [`2608.16884`](https://arxiv.org/abs/2608.16884).

### 6. Mathematical Formulation
- **Online Matrix-Vector Multiplication (OMv) Conjecture**: Given an $n \times n$ Boolean matrix $M \in \{0,1\}^{n \times n}$ preprocessed in polynomial time, followed by $n$ online vectors $v_1, \dots, v_n \in \{0,1\}^n$ arriving one by one where the algorithm must output $M v_t \pmod 2$ (Boolean matrix-vector product) *before* seeing $v_{t+1}$, no algorithm achieves total time $O(n^{3 - \varepsilon})$ for any $\varepsilon > 0$ with bounded error probability.
- **Tensor Rank, Schönhage Asymptotic Sum Inequality, and the Laser Method**: For an $n \times m \times p$ matrix multiplication tensor $\langle n, m, p \rangle$, the asymptotic exponent $\omega$ satisfies Schönhage's $\tau$-theorem: if $\bigoplus_{i=1}^s \langle n_i, m_i, p_i \rangle$ degenerates from a tensor $T$ of border rank $\underline{R}(T) \le r$, then
  $$\sum_{i=1}^s (n_i m_i p_i)^{\omega / 3} \le r.$$
  For the order-$q$ Coppersmith-Winograd tensor $\mathrm{CW}_q$ (with $\underline{R}(\mathrm{CW}_q) = q + 2$), zeroing out subsets via **Salem-Spencer arithmetic-progression-free sets** in the **Laser Method** isolates independent matrix multiplication blocks $\langle A_i, B_i, C_i \rangle$, yielding an explicit convex/nonlinear optimization program over block probability distributions and **hole-repair / asymmetric-hashing weights** (`Duan, Wu, Zhou` FOCS 2023; `[alman2025more]` SODA 2025).

### 7. Baseline Replication Task
Replicate and verify `ThreeSumSolver`, `OrthogonalVectors`, `SETHToOVReduction`, and `APSPAndNegativeTriangle` in [`02-advanced-tda/fine-grained-complexity/algorithm.py`](../../02-advanced-tda/fine-grained-complexity/algorithm.py) alongside `fast_sym_and_multipoint_eval` in [`04-research-frontier/frontier_replications.py`](../frontier_replications.py):
1. Trace `SETHToOVReduction` on small $k$-CNF instances ($n = 8, 10$ variables) and confirm exact satisfiability correspondence with `OrthogonalVectors`.
2. Benchmark Ryan Williams' $\mathrm{SYM} \circ \mathrm{AND}$ multipoint evaluation speed against $2^n$ brute force on polynomial circuits over $\mathbb{F}_2$ / $\mathbb{Z}$ as a warm-up for algebraic matrix multiplication gadgets (`Williams`, STOC 2014).

### 8. Theoretical Proof/Derivation Task
1. **SETH $\to$ Edit Distance Gadget Proof**: Reconstruct the core coordinate-gadget and OR-gadget alignment proof of Backurs and Indyk (`[backurs2015edit]`, STOC 2015) reducing $N$-vector Orthogonal Vectors ($\{0,1\}^d$) to exact Edit Distance between two strings of length $O(N \cdot \mathrm{poly}(d))$, proving rigorously how two vectors $a_i, b_j$ have $\langle a_i, b_j \rangle = 0$ if and only if the corresponding substring gadget achieves strictly smaller edit cost, and explaining why any $O(n^{2-\varepsilon})$ exact Edit Distance algorithm implies $O(N^{2-\varepsilon}\mathrm{poly}(d))$ OV and thus refutes SETH!
2. **OMv $\to$ Dynamic $s$-$t$ Reachability / Dynamic Triangle Counting Reduction**: Following Henzinger et al. (STOC 2015), prove the fine-grained reduction from $n \times n$ OMv (and $\gamma$-OMv for bipartite unbalanced sizes) to dynamic directed $s$-$t$ shortest path / incremental triangle counting, explicitly tracking preprocessing time vs. $O(n)$ edge-flip update phases vs. query time.
3. **Schönhage's Asymptotic Sum Inequality & Salem-Spencer Construction**: Prove Schönhage's $\tau$-theorem ($\sum_i (n_i m_i p_i)^{\omega/3} \le r$) by taking Kronecker tensor powers $T^{\otimes k}$, and derive the Coppersmith-Winograd $q = 5$ first-power bound $\omega < 2.41$ via Salem-Spencer 3-AP-free subsets modulo $M$—then formulate analytically why **global** vs. **split** compatibility constraints force asymmetric hashing losses in higher powers $\mathrm{CW}_q^{\otimes 2^k}$ (`Duan-Wu-Zhou` FOCS 2023; `[alman2025more]` SODA 2025).

### 9. Algorithmic Implementation Task
Create a pure Python 3 stdlib module `fine_grained_and_laser_lab.py` (using only `math`, `random`, `itertools`, `time`) implementing:
1. `def backurs_indyk_ov_to_edit_distance(A_vecs, B_vecs) -> Tuple[str, str, int, int]`: Exact runnable Backurs-Indyk (`[backurs2015edit]`) gadget compiler mapping any two OV lists $A, B \subseteq \{0,1\}^d$ to concrete strings $(S_A, S_B)$ plus calibrated threshold $\tau$ such that $\mathrm{ED}(S_A, S_B) < \tau$ iff $\exists i,j: \langle A_i, B_j \rangle = 0$ (verified against an exact Wagner-Fischer $O(|S_A||S_B|)$ DP oracle!).
2. `def strassen_and_rectangular_mm(A, B)` + `def asymmetric_laser_exponent_solver(q=5, power=1)`: Numerically computes Schönhage's $\tau$-equation root $\omega$ for $\mathrm{CW}_q^{\otimes 1}$ and $\mathrm{CW}_q^{\otimes 2}$ by building the exact 3D index partition table $I, J, K$ of $\mathrm{CW}_q$, optimizing level-weight probability vectors $(p_0, p_1, p_2)$ via projected coordinate descent / grid search, and comparing symmetric ($p_A = p_B$) vs. asymmetric ($p_A \ne p_B$) distributions!
3. `def verify_omv_to_dynamic_subgraph(M, v_stream)`: Concrete gadget verifier showing $n \times n$ Boolean `OMv` solved via dynamic $s$-$t$ shortest-path queries in a $3$-layer graph, confirming output bit equality on every online step.

### 10. Experimental Protocol
1. **Gadget Exactness Verification**: Test `backurs_indyk_ov_to_edit_distance` over $200$ random OV instances ($|A|=|B| \in \{4, 8, 12\}$, $d \in \{3, 6\}$) containing planted orthogonal pairs and all-intersecting hard pairs, verifying $100\%$ exact decision equivalence against `OrthogonalVectors`.
2. **Laser-Method Numerical Ablation**: Sweep $q \in \{2, 3, 4, 5, 6, 7\}$ for first- and second-power CW tensors; compare symmetric weight optimization vs. asymmetric ($w_I \ne w_J$) weight optimization and plot $\omega(q)$ exhibiting the well-known $\mathrm{CW}_5$ / $\mathrm{CW}_6$ sweet spot before polynomial $q$-degradation!

### 11. Evaluation Metrics
1. **Reduction Soundness & Completeness Rate**: $100\%$ exact agreement between gadget Edit Distance / dynamic graph queries and ground-truth OV / OMv answers.
2. **Computed Schönhage Exponent $\omega$**: Verify exact agreement to 4 decimal places with classical $\mathrm{CW}_q^{\otimes 1}$ bounds ($\omega < 2.404$ at $q=6$ for first power) and measure gap reductions unlocked by relaxing symmetry constraints on $\mathrm{CW}_q^{\otimes 2}$.

### 12. Expected Failure Modes and Subtleties
1. **OV-to-Edit-Distance Length Inflation**: Naive gadget padding adds extra characters per coordinate; if separator character lengths are miscalibrated, false positive alignments cross between adjacent vector blocks, breaking completeness!
2. **Confusion Between Tensor Rank and Matrix Multiplication Complexity**: Lowering $\omega$ via high-power $\mathrm{CW}_q^{\otimes 16}$ or $\mathrm{CW}_q^{\otimes 32}$ produces huge hidden constant factors (galactic algorithms), whereas practical speedups depend on small base tensors like Strassen $\langle 2,2,2; 7\rangle$ or Pan's trilinear schemes.
3. **Why $\mathrm{CW}_q$ Cannot Prove $\omega = 2$**: Even ignoring constant blowup, Ambainis, Filmus, and Le Gall (STOC 2015) proved a hard lower bound $\omega_{\text{CW}, 2} > 2.3725$ on fixed-power Coppersmith-Winograd laser bounds and Alman-Vassilevska Williams (FOCS 2018) proved broader structural limits on known laser groups.

### 13. Extension/Generalization Question
Explain why the **3-way compatibility loss** in symmetric hashing of $\mathrm{CW}_q^{\otimes 2}$ penalizes unbalanced terms differently from asymmetric hashing (`Duan, Wu, Zhou`, FOCS 2023) and asymmetric level weights (`[alman2025more]`, SODA 2025): formulate mathematically how relaxing $w_{I,J} = w_{J,I}$ increases the set of admissible marginals in Schönhage's theorem, and connect the fine-grained limits of OMv and SETH directly to [Level 6 Dossier 2](../open-problems/level-6-frontier-dossiers.md#dossier-2-dynamic-worst-case-optimal-joins-vs-the-omv-conjecture) and [Level 6 Dossier 4](../open-problems/level-6-frontier-dossiers.md#dossier-4-subquadratic-exact-edit-distance-and-pangenome-alignment-vs-seth).

### 14. Expected Deliverables
1. Complete proofs of the Backurs-Indyk OV-to-ED gadget, Henzinger et al. OMv reduction, and Schönhage's $\tau$-theorem.
2. Pure Python 3 stdlib module `fine_grained_and_laser_lab.py` with unit tests and numerical CW exponent optimization.
3. Ablation report demonstrating symmetric vs. asymmetric laser bounds across $q \in [2, 7]$.

### 15. What Should Not Be Reinvented
- Reuse `OrthogonalVectors`, `SETHToOVReduction`, `ThreeSumSolver`, and `APSPAndNegativeTriangle` from [`02-advanced-tda/fine-grained-complexity/algorithm.py`](../../02-advanced-tda/fine-grained-complexity/algorithm.py) and `fast_sym_and_multipoint_eval` from [`04-research-frontier/frontier_replications.py`](../frontier_replications.py).
- Do not rely on `numpy`, `scipy.optimize`, or `cvxpy`.

---

<a id="assignment-9"></a>
## Assignment 9: Algebraic Proof Complexity, Sum-Check, and Transparent Polynomial IOPs (FRI)

### 1. Title
**Polynomial Calculus Degree Bounds, Interactive Sum-Check, and Fast Reed-Solomon IOPs of Proximity (FRI)**

### 2. Research Area and Branch
- **Primary Branch**: [`Branch 10 — Proof Complexity & Verifiable Computation`](../../03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/README.md) (`03.10`) and [`03-succinct-arguments-and-snarks/`](../../03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/03-succinct-arguments-and-snarks/README.md)
- **Cross-Cutting Stage 01/03/04 Connections**: [`01-core-tda/randomized-algorithms/`](../../01-core-tda/randomized-algorithms/README.md), [`03-beyond-tda/branches/08-information-theory-and-coding/`](../../03-beyond-tda/branches/08-information-theory-and-coding/README.md), and [`04-research-frontier/research-papers/README.md`](../research-papers/README.md)

### 3. Prerequisites
- [`01-core-tda/randomized-algorithms/`](../../01-core-tda/randomized-algorithms/README.md): Schwartz-Zippel lemma over finite fields $\mathbb{F}_q$ and Merkle hash commitments.
- [`03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/01-propositional-proof-complexity/`](../../03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/01-propositional-proof-complexity/README.md): Cook-Reckhow proof systems (`[cook-reckhow-1979]`), Resolution, Polynomial Calculus (PC), Nullstellensatz.
- [`03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/02-interactive-proofs-and-pcps/`](../../03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/02-interactive-proofs-and-pcps/README.md): Shamir's $\mathsf{IP} = \mathsf{PSPACE}$ (`[shamir-ip-pspace-1992]`), Sum-Check protocol, and the PCP Theorem (`[arora1998proof]`, `[dinur-pcp-2007]`).

### 4. Problem Context
How do modern verifiable computation systems convince a verifier in *polylogarithmic* time that an $N$-step computation executed validly, without trusted setups (unlike KZG pairing commitments, `Kate, Zaverucha, Goldberg` ASIACRYPT 2010)? Two mathematical pillars converge here: algebraic proof systems—such as Clegg-Edmonds-Impagliazzo Polynomial Calculus (`Clegg, Edmonds, Impagliazzo`, STOC 1996) linking Gröbner basis refutation complexity to Hilbert Nullstellensatz degrees—and **Interactive Oracle Proofs (IOPs)** (`Ben-Sasson, Chiesa, Spooner`, TCC 2016). Combining Shamir's univariate/multivariate Sum-Check (`[shamir-ip-pspace-1992]`) with the **Fast Reed-Solomon IOP of Proximity (FRI)** (`Ben-Sasson, Bentov, Horesh, Riabzev`, ICALP 2018) yields *transparent, post-quantum* succinct non-interactive arguments (STARKs / Aurora, EUROCRYPT 2019), reducing low-degree testing over domain $D \subset \mathbb{F}_q$ to $O(\log |D|)$ binary foldings of a Reed-Solomon codeword!

### 5. Required Reading List
1. **`[cook-reckhow-1979]`**: Stephen A. Cook and Robert A. Reckhow (1979). *The Relative Efficiency of Propositional Proof Systems*. Journal of Symbolic Logic, Vol. 44, No. 1, pp. 36–50. DOI: [`10.2307/2273446`](https://doi.org/10.2307/2273446).
2. **`[shamir-ip-pspace-1992]`**: Adi Shamir (1992). *IP = PSPACE*. Journal of the ACM (JACM), Vol. 39, No. 4, pp. 869–877. DOI: [`10.1145/146585.146609`](https://doi.org/10.1145/146585.146609).
3. **`[arora1998proof]`**: Sanjeev Arora, Carsten Lund, Rajeev Motwani, Madhu Sudan, and Mario Szegedy (1998). *Proof Verification and the Hardness of Approximation Problems*. Journal of the ACM (JACM), Vol. 45, No. 3, pp. 501–555. DOI: [`10.1145/278298.278306`](https://doi.org/10.1145/278298.278306).
4. **`[dinur-pcp-2007]`**: Irit Dinur (2007). *The PCP Theorem by Gap Amplification*. Journal of the ACM (JACM), Vol. 54, No. 3, Article 12. DOI: [`10.1145/1255443.1255453`](https://doi.org/10.1145/1255443.1255453).
5. **External Verified Reference**: Matthew Clegg, Jeffery Edmonds, and Russell Impagliazzo (1996). *Using the Groebner basis algorithm to find proofs of unsatisfiability*. Proceedings of the 28th Annual ACM Symposium on Theory of Computing (STOC 1996), pp. 174–183. DOI: [`10.1145/237814.237860`](https://doi.org/10.1145/237814.237860).
6. **External Verified Reference**: Eli Ben-Sasson, Alessandro Chiesa, and Nicholas Spooner (2016). *Interactive Oracle Proofs*. Theory of Cryptography (TCC 2016-B), LNCS Vol. 9986, pp. 31–60. DOI: [`10.1007/978-3-662-53644-5_2`](https://doi.org/10.1007/978-3-662-53644-5_2).
7. **External Verified Reference**: Eli Ben-Sasson, Iddo Bentov, Yinon Horesh, and Michael Riabzev (2018). *Fast Reed-Solomon Interactive Oracle Proofs of Proximity*. Proceedings of the 45th International Colloquium on Automata, Languages, and Programming (ICALP 2018), LIPIcs Vol. 107, Article 14. DOI: [`10.4230/LIPIcs.ICALP.2018.14`](https://doi.org/10.4230/LIPIcs.ICALP.2018.14).
8. **External Verified Reference**: Eli Ben-Sasson, Alessandro Chiesa, Michael Riabzev, Nicholas Spooner, Madars Virza, and Nicholas P. Ward (2019). *Aurora: Transparent Succinct Arguments for R1CS*. Advances in Cryptology — EUROCRYPT 2019, LNCS Vol. 11476, pp. 103–128. DOI: [`10.1007/978-3-030-17653-2_4`](https://doi.org/10.1007/978-3-030-17653-2_4).
9. **External Verified Reference**: Aniket Kate, Gregory M. Zaverucha, and Ian Goldberg (2010). *Constant-Size Commitments to Polynomials and Their Applications*. Advances in Cryptology — ASIACRYPT 2010, LNCS Vol. 6477, pp. 177–194. DOI: [`10.1007/978-3-642-17373-8_11`](https://doi.org/10.1007/978-3-642-17373-8_11).

### 6. Mathematical Formulation
- **Polynomial Calculus (PC) over $\mathbb{F}$**: Given unsatisfiable constraints $P_1(x) = 0, \dots, P_m(x) = 0$ together with Boolean axioms $x_i^2 - x_i = 0$, a PC proof derives $1 = 0$ via linear combinations $\alpha P + \beta Q$ and variable multiplications $x_i P$. Degree complexity $d_{\text{PC}}$ satisfies size bounds via Clegg-Edmonds-Impagliazzo: $S_{\text{PC}} \le n^{O(d_{\text{PC}})}$.
- **Fast Reed-Solomon IOPP (FRI)**: Let $L_0 \subset \mathbb{F}_q$ be a smooth multiplicative subgroup of order $|L_0| = 2^k$ (or additive coset over $\mathbb{F}_{2^m}$) and let $\mathrm{RS}[\mathbb{F}_q, L_0, \rho]$ denote evaluations of polynomials $f(X)$ of degree $< \rho |L_0|$ (rate $\rho = 2^{-\ell}$). Decompose $f(X)$ into even and odd terms:
  $$f(X) = f_{\text{even}}(X^2) + X \cdot f_{\text{odd}}(X^2), \qquad \deg(f_{\text{even}}), \deg(f_{\text{odd}}) < \frac{\deg(f)}{2}.$$
  On verifier challenge $\alpha \in \mathbb{F}_q$, define the folded oracle over squared domain $L_1 = \{ x^2 : x \in L_0 \}$ ($|L_1| = |L_0|/2$):
  $$f^{(1)}(y) = \text{Fold}_\alpha(f)(y) = \frac{f(x) + f(-x)}{2} + \alpha \cdot \frac{f(x) - f(-x)}{2x} = f_{\text{even}}(y) + \alpha f_{\text{odd}}(y), \quad \text{where } y = x^2.$$
  Repeating $r \approx k - \ell$ rounds yields a constant-size polynomial verified directly, checked via Merkle-committed collinearity queries!

### 7. Baseline Replication Task
Inspect and execute `SumcheckProtocol`, `ResolutionProver`, and `GraphNonIsomorphismIP` in [`03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/proof_complexity_and_ip.py`](../../03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/proof_complexity_and_ip.py):
1. Verify `SumcheckProtocol` completeness and Schwartz-Zippel soundness on random degree-3 multivariate polynomials over $\mathbb{F}_p$.
2. Benchmark `ResolutionProver` exponential/refutation growth on small Pigeonhole Principle instances $\mathrm{PHP}_n^{n+1}$ ($n \in \{2, 3, 4\}$) to contrast Resolution width/size barriers against low-degree algebraic proofs (e.g., $\sum_{j} x_{i,j} = 1$).

### 8. Theoretical Proof/Derivation Task
1. **Polynomial Calculus Degree vs. Pigeonhole Refutation**: Construct an explicit $O(1)$-degree Nullstellensatz / Polynomial Calculus proof of $\neg \mathrm{PHP}_n^{n+1}$ in the **counting formulation** ($\sum_{j=1}^n x_{i,j} - 1 = 0$ over characteristic $0$ or large $\mathbb{F}_p$), then prove why adding **functionality axioms** over $\mathbb{F}_2$ or removing $\sum_j x_{i,j} = 1$ forces degree $\Omega(n)$ or size $2^{\Omega(n)}$ in standard PC!
2. **FRI Folding Correctness & Distance Preservation**: Prove rigorously that:
   - *(Completeness)*: If $f \in \mathrm{RS}[\mathbb{F}_q, L_0, \rho]$, then for every $\alpha \in \mathbb{F}_q$, the folded function $f^{(1)}(x^2)$ defined pointwise from $f(x), f(-x)$ equals the evaluation of a unique polynomial of degree $< \deg(f)/2$ on $L_1$.
   - *(Local Collinearity & Soundness Intuition)*: Prove the single-round distance lemma up to the unique-decoding radius $\delta < (1 - \rho)/2$ (and state precisely how Ben-Sasson et al. ICALP 2018 / subsequent correlated-agreement theorems analyze the Johnson bound $1 - \sqrt{\rho}$): if $\Delta(f, \mathrm{RS}) = \delta$, quantify why a random $\alpha \in \mathbb{F}_q$ prevents malicious cancellations between $f_{\text{even}}(X^2)$ and $f_{\text{odd}}(X^2)$ with probability $\ge 1 - \frac{|L_0|}{q}$ up to proximity gaps!
3. **Aurora / R1CS Sum-Check Compilation**: Derive how checking an arbitrary Rank-1 Constraint System ($A z \circ B z = C z$) reduces to an interactive univariate **lincheck + univariate sumcheck** over multiplicative domain $H \subset \mathbb{F}_q$ using the identity $\sum_{a \in H} f(a) = |H| \cdot f(0)$ modulo vanishing polynomial $Z_H(X) = X^{|H|} - 1$ (`Ben-Sasson et al.`, EUROCRYPT 2019).

### 9. Algorithmic Implementation Task
Create a pure Python 3 stdlib module `transparent_iop_and_fri_lab.py` (using only `hashlib`, `math`, `random`, `time`) implementing:
1. `class SmoothDomainNTT`: Generates prime fields $\mathbb{F}_p$ with large $2^k \mid (p - 1)$ (e.g. Goldilocks prime $p = 2^{64} - 2^{32} + 1$ or baby-bear $p = 2^{31} - 2^{27} + 1$), primitive $2^k$-th roots of unity $\omega$, iterative radix-2 NTT / INTT in $O(N \log N)$ time.
2. `class MerkleTree`: SHA-256 pure-stdlib Merkle tree returning root digest, authentication paths, and deterministic verification.
3. `class TransparentFRIProverVerifier`: Complete non-interactive (Fiat-Shamir via `hashlib.sha256`) **FRI low-degree test** for rate $\rho = 1/4, 1/8$: commits oracle evaluations over $L_0$, iteratively folds with verifier/Fiat-Shamir scalars $\alpha_i$, performs $s$ symmetric coset queries $(x, -x) \mapsto x^2$, and verifies every fold identity and Merkle path—plus an adversarial corrupted-codeword test verifying rejection of high-degree polynomials!
4. `def r1cs_univariate_sumcheck_prove_verify(...)`: Compiles a small $R1CS$ circuit trace ($N = 2^k$ constraints) into univariate quotient $Q(X)$ + FRI low-degree proof!

### 10. Experimental Protocol
1. **FRI Soundness vs. Perturbation Radius**: Inject $t \in \{1, 2, 5, \lfloor \delta_{\text{UD}} |L_0| \rfloor, \lfloor 0.4 |L_0| \rfloor\}$ adversarial errors (or replace a low-degree polynomial with degree $d = \rho |L_0| + 1$) over domain sizes $|L_0| \in \{256, 512, 1024, 2048\}$ and sweep query count $s \in \{1, 2, 4, 8, 16, 32\}$.
2. **Prover/Verifier Asymptotics**: Measure NTT time, Merkle hashing time, proof size in bytes, and verifier runtime as $|L_0|$ doubles.

### 11. Evaluation Metrics
1. **Completeness & Adversarial Soundness Rejection Rate**: $100\%$ acceptance on valid witnesses; empirical rejection probability $(1 - (1 - \delta)^s)$ matching theoretical bounds on forged high-degree traces.
2. **Concrete Proof Size Scaling**: Byte size of Merkle authentication paths + folded evaluation pairs demonstrating $O(\log^2 |L_0|)$ proof scaling.
3. **Verifier Arithmetic Work**: Total field operations and SHA-256 calls independent of $N$ up to $O(\log^2 N)$ factor.

### 12. Expected Failure Modes and Subtleties
1. **Coset vs. Subgroup Vanishing Root Clash**: Evaluating FRI directly on $L_0$ containing $0$ causes $1/(2x)$ division by zero, and using the same subgroup for both trace interpolation $H$ and LDE domain $L_0$ leaks witness values unless $L_0 = g H$ is a shifted coset disjoint from $H$!
2. **Fiat-Shamir Domain Separation Bug**: Failing to hash the round index and commitment root into the transcript before sampling $\alpha_i$ lets a grinding prover choose low-degree perturbations matching predetermined challenges.
3. **Rate Blowup vs. Prover Cost**: Decreasing rate $\rho$ from $1/2$ to $1/16$ strengthens single-query soundness linearly in $1-\rho$ while blowing up FFT/NTT and Merkle costs by $8\times$.

### 13. Extension/Generalization Question
Compare **univariate FRI-based IOPs** (`Aurora` / `STARK`) against **multilinear Sum-Check + tensor-code / Brakedown / WHIR** polynomial commitment schemes over small characteristic fields ($\mathbb{F}_{2^{128}}$ or M31): quantify analytically when eliminating the $O(N \log N)$ NTT bottleneck via linear-time encodable expander codes (building toward [Assignment 10](#assignment-10)) outperforms Reed-Solomon FRI, and state rigorously what assumptions are required for Fiat-Shamir security in the Quantum Random Oracle Model (QROM).

### 14. Expected Deliverables
1. Complete proofs of PC Pigeonhole counting vs. standard degree gap, FRI even-odd folding invariant, and R1CS univariate sumcheck reduction.
2. Pure Python 3 stdlib module `transparent_iop_and_fri_lab.py` with NTT, Merkle, FRI, and R1CS tests.
3. Benchmark table showing proof sizes ($O(\log^2 N)$), verifier work, and soundness rejection curves.

### 15. What Should Not Be Reinvented
- Reuse `SumcheckProtocol`, `SumcheckRoundMessage`, `SumcheckTranscript`, `ResolutionProver`, and `GraphNonIsomorphismIP` from [`03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/proof_complexity_and_ip.py`](../../03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/proof_complexity_and_ip.py).
- Do not depend on `py_ecc`, `starkware`, or external cryptographic libraries beyond `hashlib`.

---

<a id="assignment-10"></a>
## Assignment 10: Good Quantum LDPC Codes, Left-Right Cayley Complexes, and High-Dimensional Expanders

### 1. Title
**Balanced-Product / Quantum Tanner Codes over Left-Right Cayley Complexes and High-Dimensional Expansion**

### 2. Research Area and Branch
- **Primary Track**: [`Track 3 — High-Dimensional Expanders, Quantum LDPC Codes, and Coding Theory`](README.md#track-3-high-dimensional-expanders-coding-theory--information-theory) & [`04-research-frontier/research-areas/high-dimensional-expanders-and-coding-theory.md`](../research-areas/high-dimensional-expanders-and-coding-theory.md)
- **Cross-Cutting Stage 02/03/04 Connections**: [`03-beyond-tda/branches/08-information-theory-and-coding/`](../../03-beyond-tda/branches/08-information-theory-and-coding/README.md), [`03-beyond-tda/branches/04-quantum-computation-and-information/`](../../03-beyond-tda/branches/04-quantum-computation-and-information/README.md), and [`04-research-frontier/research-papers/paper-reading-notes.md`](../research-papers/paper-reading-notes.md)

### 3. Prerequisites
- [`03-beyond-tda/branches/08-information-theory-and-coding/`](../../03-beyond-tda/branches/08-information-theory-and-coding/README.md): Classical linear codes $[n, k, d]$, parity-check matrices $H$, Tanner graphs, and Sipser-Spielman expander codes (`Sipser & Spielman`, IEEE TIT 1996).
- [`03-beyond-tda/branches/04-quantum-computation-and-information/`](../../03-beyond-tda/branches/04-quantum-computation-and-information/README.md): Stabilizer formalism, CSS codes ($H_X H_Z^\top = 0$), and surface codes (`Bravyi, Poulin, Terhal` PRL 2010).
- [`00-prerequisites/mathematical-foundations/`](../../00-prerequisites/mathematical-foundations/README.md): Chain complexes $C_2 \xrightarrow{\partial_2} C_1 \xrightarrow{\partial_1} C_0$, spectral gap $\lambda_2$, and Cayley graphs of finite groups $\mathrm{PSL}_2(\mathbb{F}_q)$.

### 4. Problem Context
Classical asymptotically good Low-Density Parity-Check (LDPC) codes—rate $k/n = \Theta(1)$, distance $d = \Theta(n)$, check weight $O(1)$—were constructed from expander graphs by Sipser and Spielman (1996). In the quantum CSS setting, however, stabilizers must commute ($H_X H_Z^\top = 0$), creating severe geometric tension: 2D topological surface codes satisfy the Bravyi-Poulin-Terhal (2010) bound $k d^2 = O(n)$ ($d = O(\sqrt{n})$ at constant rate), and for over two decades breaking the $\sqrt{n} \operatorname{polylog} n$ quantum distance barrier seemed formidable. In 2021–2022, Panteleev and Kalachev (`[panteleev2022asymptotically]`, STOC 2022) proved the **qLDPC conjecture**, constructing **asymptotically good quantum LDPC codes** ($k = \Theta(n), d = \Theta(n), w = O(1)$) alongside good **locally testable codes ($c^3$-LTCs)** (`[dinur2022locally]`, STOC 2022) via **left-right Cayley complexes**. Leverrier and Zémor (`[leverrier2022efficient]`, FOCS 2022) simplified this into **Quantum Tanner Codes**, Dinur, Hsieh, Lin, and Vidick (STOC 2023) provided **linear-time decoders**, Golowich and Guruswami (`[golowich2025asymptotically]`, STOC 2025) realized transversal non-Clifford gates on asymptotically good codes, and Hsieh, Lubotzky, Mohanty, Reiner, and Rachel Yun Zhang (2025, `arXiv:2504.15087`) constructed explicit lossless vertex expanders!

### 5. Required Reading List
1. **`[panteleev2022asymptotically]`**: Pavel Panteleev and Gleb Kalachev (2022). *Asymptotically Good Quantum and Locally Testable Classical LDPC Codes*. Proceedings of the 54th Annual ACM Symposium on Theory of Computing (STOC 2022), pp. 375–388. DOI: [`10.1145/3519935.3520017`](https://doi.org/10.1145/3519935.3520017), arXiv: [`2111.03654`](https://arxiv.org/abs/2111.03654).
2. **`[leverrier2022efficient]`**: Anthony Leverrier and Gilles Zémor (2022). *Quantum Tanner Codes*. Proceedings of the 63rd Annual IEEE Symposium on Foundations of Computer Science (FOCS 2022), pp. 872–883. DOI: [`10.1109/FOCS54457.2022.00117`](https://doi.org/10.1109/FOCS54457.2022.00117), arXiv: [`2202.13641`](https://arxiv.org/abs/2202.13641).
3. **`[dinur2022locally]`**: Irit Dinur, Shai Evra, Ron Livne, Alexander Lubotzky, and Shahar Mozes (2022). *Locally Testable Codes with Constant Rate, Distance, and Locality*. Proceedings of the 54th Annual ACM Symposium on Theory of Computing (STOC 2022), pp. 357–374. DOI: [`10.1145/3519935.3520024`](https://doi.org/10.1145/3519935.3520024), arXiv: [`2111.04808`](https://arxiv.org/abs/2111.04808).
4. **`[anari2019logconcave]`**: Nima Anari, Kuikui Liu, Shayan Oveis Gharan, and Cynthia Vinzant (2019). *Log-Concave Polynomials II: High-Dimensional Walks and an FPRAS for Counting Bases of a Matroid*. Proceedings of the 51st Annual ACM Symposium on Theory of Computing (STOC 2019), pp. 1–12. DOI: [`10.1145/3313276.3316385`](https://doi.org/10.1145/3313276.3316385) (expanded journal version: Annals of Mathematics 2024, DOI: [`10.4007/annals.2024.199.1.4`](https://doi.org/10.4007/annals.2024.199.1.4)).
5. **`[golowich2025asymptotically]`**: Louis Golowich and Venkatesan Guruswami (2025). *Asymptotically Good Quantum Codes with Transversal Non-Clifford Gates*. arXiv preprint [`2408.09254`](https://arxiv.org/abs/2408.09254).
6. **External Verified Reference**: Michael Sipser and Daniel A. Spielman (1996). *Expander Codes*. IEEE Transactions on Information Theory, Vol. 42, No. 6, pp. 1710–1722. DOI: [`10.1109/18.556667`](https://doi.org/10.1109/18.556667).
7. **External Verified Reference**: Sergey Bravyi, David Poulin, and Barbara M. Terhal (2010). *Tradeoffs for Reliable Quantum Information Storage in 2D Systems*. Physical Review Letters, Vol. 104, No. 5, 050503. DOI: [`10.1103/PhysRevLett.104.050503`](https://doi.org/10.1103/PhysRevLett.104.050503), arXiv: [`0909.5200`](https://arxiv.org/abs/0909.5200).
8. **External Verified Reference**: Irit Dinur, Min-Hsiu Hsieh, Ting-Chun Lin, and Thomas Vidick (2023). *Good Quantum LDPC Codes with Linear Time Decoders*. Proceedings of the 55th Annual ACM Symposium on Theory of Computing (STOC 2023), pp. 905–918. DOI: [`10.1145/3564246.3585101`](https://doi.org/10.1145/3564246.3585101), arXiv: [`2206.07750`](https://arxiv.org/abs/2206.07750).
9. **External Verified Reference**: Izhar Oppenheim (2018). *Local Spectral Expansion Approach to High Dimensional Expanders Part I: Descent of Spectral Gaps*. Discrete & Computational Geometry, Vol. 59, pp. 293–330. DOI: [`10.1007/s00454-017-9948-x`](https://doi.org/10.1007/s00454-017-9948-x).
10. **External Verified Preprint**: Jun-Ting Hsieh, Alexander Lubotzky, Sidhanth Mohanty, Assaf Reiner, and Rachel Yun Zhang (2025). *Explicit Lossless Vertex Expanders*. Preprint, arXiv: [`2504.15087`](https://arxiv.org/abs/2504.15087).

### 6. Mathematical Formulation
- **Left-Right Cayley Complex** $X = \mathrm{Cay}^2(G; A, B)$ (`[dinur2022locally]`, `[leverrier2022efficient]`): Let $G$ be a finite group with two symmetric generating sets $A = A^{-1}, B = B^{-1}$ of constant size $\Delta = |A| = |B|$ satisfying the **Total No-Conjugacy (TNC)** condition: $a g \ne g b$ for all $a \in A, b \in B, g \in G$.
  - **Vertices $V$**: Bipartite copy $V = V_0 \sqcup V_1$, or vertex set $G$ partitioned into $V_{00}, V_{01}, V_{10}, V_{11}$.
  - **Edges $E$**: Left generators yield $A$-edges $\{g, ag\}$; right generators yield $B$-edges $\{g, gb\}$.
  - **Squares $Q$**: Commuting 4-tuples $[g, ag, gb, agb]$ indexed by $(g, a, b) \in G \times A \times B$ (each vertex $v$ sees link $L_v \cong K_{\Delta, \Delta}$!).
- **Quantum Tanner Code (CSS Chain Complex)**: Place physical qubits on the squares $Q$ ($|Q| = |G| \Delta^2 / 4$ in the 4-partite cover). Choose two local binary linear codes $C_A \subseteq \mathbb{F}_2^{\Delta}, C_B \subseteq \mathbb{F}_2^{\Delta}$.
  - At $V_{00}$ (resp. $V_{11}$) vertices, enforce parity checks belonging to the **dual tensor code** $(C_A \otimes C_B)^\perp$ acting on the $\Delta \times \Delta$ incident square neighborhood ($H_X$).
  - At $V_{01}$ (resp. $V_{10}$) vertices, enforce parity checks belonging to $(C_A^\perp \otimes C_B^\perp)^\perp$ ($H_Z$).
  By commutativity of left and right actions ($a(gb) = (ag)b$), any $X$-check and $Z$-check share at most a single row/column along an edge where $(C_A \otimes C_B)^\perp$ and $(C_A^\perp \otimes C_B^\perp)^\perp$ are orthogonal, guaranteeing $H_X H_Z^\top = 0 \pmod 2$!

### 7. Baseline Replication Task
Inspect and run `LDPCDecoder` and `LDPCDecodeResult` in [`03-beyond-tda/branches/08-information-theory-and-coding/information_and_coding.py`](../../03-beyond-tda/branches/08-information-theory-and-coding/information_and_coding.py):
1. Verify classical parity-check construction and belief-propagation / bit-flip decoding on an explicit Sipser-Spielman expander code built from a regular bipartite graph (`|V| <= 60`).
2. Implement CSS commutativity verification ($H_X H_Z^\top \equiv 0 \pmod 2$) and compute exact logical qubit count $k = n - \mathrm{rank}_{\mathbb{F}_2}(H_X) - \mathrm{rank}_{\mathbb{F}_2}(H_Z)$ via Gaussian elimination over $\mathbb{F}_2$ on a hypergraph product of classical LDPC codes.

### 8. Theoretical Proof/Derivation Task
1. **Proof of CSS Commutativity on Left-Right Cayley Complexes (`[leverrier2022efficient]`)**: Using the local link structure $K_{\Delta, \Delta}$ at each vertex and the TNC condition ($a g \ne g b$), prove step-by-step why any $X$-generator supported on vertex $v \in V_{00}$ and $Z$-generator supported on adjacent vertex $w \in V_{01}$ intersect precisely along a single $1$-dimensional column (or row) of squares $\{ (x, b) : b \in B \}$ where $X$-support lies in $C_B^\perp$ and $Z$-support lies in $C_B$, proving $H_X H_Z^\top = 0 \pmod 2$ identically!
2. **Product Expansion $\implies$ Linear Quantum Distance**: Define **robustness / product expansion** (`[panteleev2022asymptotically]`, `[leverrier2022efficient]`) of a tensor code $C_A \otimes C_B$: every matrix $M \in C_A \otimes C_B$ decomposition satisfies $\|M\|_0 \ge \rho ( \|c\|_0 + \|r\|_0 )$. Derive how combining product expansion of $(C_A, C_B)$ with spectral expansion $\lambda = O(\sqrt{\Delta})$ of the Ramanujan Cayley graphs $\mathrm{Cay}(G, A), \mathrm{Cay}(G, B)$ prevents low-weight irreducible logical operators $e \in \ker(H_X) \setminus \mathrm{im}(H_Z^\top)$, proving $d_{\min} = \Omega(n)$!
3. **Oppenheim's Trickling-Down Theorem (`Oppenheim` 2018)**: Prove the 1-step spectral descent inequality on a $d$-dimensional simplicial complex: if the 1-skeleton of every link is connected and every $(d-2)$-link has spectral gap $\lambda \le \frac{1}{2}$, then the global 1-skeleton spectral gap satisfies $\lambda_0 \le \frac{\lambda}{1 - \lambda}$, and explain how Anari, Liu, Oveis Gharan, and Vinzant (`[anari2019logconcave]`) utilized this local-to-global bound to prove rapid mixing of basis-exchange walks on matroids!

### 9. Algorithmic Implementation Task
Create a pure Python 3 stdlib module `quantum_tanner_and_hdx_lab.py` (using only `math`, `random`, `collections`, `itertools`, `time`) containing:
1. `class LeftRightCayleyComplex`: Constructs $X = \mathrm{Cay}^2(G; A, B)$ for finite non-abelian groups (e.g. $G = S_4, A_5$, or $\mathrm{PSL}_2(\mathbb{F}_p)$ for $p \in \{5, 7\}$ represented via exact matrix/permutation arithmetic in pure Python), verifies TNC ($a g \ne g b$), builds the bipartite cover $V_{00} \sqcup V_{01} \sqcup V_{10} \sqcup V_{11}$, enumerates all squares $Q$ and links $K_{\Delta, \Delta}$, and computes spectral eigenvalues $\lambda_2(\mathrm{Cay}(G,A)), \lambda_2(\mathrm{Cay}(G,B))$ via power iteration.
2. `class QuantumTannerCode`: Builds local codes $C_A, C_B \subseteq \mathbb{F}_2^\Delta$ (with checkable Hamming/random-MDS local distance + dual product-expansion diagnostic), constructs sparse matrices $H_X, H_Z$ over $\mathbb{F}_2$, verifies $H_X H_Z^\top = 0 \pmod 2$ exhaustively, computes exact $k = |Q| - \mathrm{rk}(H_X) - \mathrm{rk}(H_Z)$ via exact $\mathbb{F}_2$ Gaussian elimination, and estimates/computes exact minimum quantum distance on small complexes ($|Q| \le 48$) or syndrome-decoding performance via sequential flip decoder!
3. `def verify_oppenheim_trickling_down(complex_simplices)`: Pure-Python spectral verifier for 2-dimensional simplicial complexes (such as finite projective-plane/complete-partite complexes) computing every vertex link's adjacency normalized eigenvalues and checking Oppenheim's $\lambda_0 \le \frac{\lambda_{\text{link}}}{1 - \lambda_{\text{link}}}$ inequality empirically.

### 10. Experimental Protocol
1. **Group & Complex Construction Sweep**: Build left-right Cayley complexes over $G = S_4$ ($\Delta = 3, 4$), $G = A_5$ ($\Delta = 5, 6$), and $G = \mathrm{PSL}_2(\mathbb{F}_5)$ ($\Delta = 5, 6$), plus baseline 2D Toric/Surface codes ($n = 2L^2, k = 2, d = L$) and Hypergraph Product codes ($[n_0^2, k_0^2, d_0]$).
2. **Sequential Small-Flip Decoder Benchmark**: Inject random $X$-errors of weight $w \in [1, 0.05|Q|]$ onto the constructed Quantum Tanner Code and execute a Leverrier-Zémor / Dinur-Hsieh-Lin-Vidick style greedy small-set vertex flip decoder, recording residual syndrome weight per pass.

### 11. Evaluation Metrics
1. **Exact Commutativity & Rate Verification**: $100\%$ check $H_X H_Z^\top \equiv 0 \pmod 2$ alongside measured CSS rate $k / |Q|$ and check weights $w_X, w_Z$.
2. **Spectral Expansion vs. Flip-Decoder Threshold**: Maximum error fraction decoded to zero (or minimal-weight stabilizer equivalent) as a function of Cayley spectral ratio $\lambda_2 / \Delta$.
3. **Oppenheim Bound Tightness**: Ratio $\lambda_0 / \frac{\lambda_{\max}}{1 - \lambda_{\max}}$ across tested simplicial complexes.

### 12. Expected Failure Modes and Subtleties
1. **Abelian / Conjugacy Collisions Violating TNC**: Choosing $a$ and $b$ conjugate inside $G$ ($g^{-1} a g = b$) collapses squares into degenerate $2$-cycles/double-edges, destroying local $K_{\Delta, \Delta}$ link structure and creating weight-2 logical traps!
2. **Trivial Local Duals Destroying Logical Rate**: Choosing overly dense $C_A, C_B$ can satisfy $H_X H_Z^\top = 0$ while yielding $\mathrm{rk}(H_X) + \mathrm{rk}(H_Z) = |Q|$ ($k = 0$ empty code!); local rates $\rho_A + \rho_B$ must be balanced around $1/2$ so $\dim(C_A) \dim(C_B)$ leaves positive logical dimension $k > 0$.
3. **Why Quantum Tanner Codes Are *Not* Known to Yield Quantum PCPs**: Good qLDPC codes achieve constant rate and linear distance, yet do **not** establish the **Quantum PCP Conjecture** (whose proof would require local-Hamiltonian gap amplification/soundness against arbitrary entangled states—still an open frontier problem!).

### 13. Extension/Generalization Question
Explain clearly what separates (a) asymptotically good **qLDPC codes** (`[panteleev2022asymptotically]`, `[leverrier2022efficient]`), (b) **linear-time decoders** (`Dinur et al.`, STOC 2023), and (c) **transversal non-Clifford gates** (`[golowich2025asymptotically]`, STOC 2025) from the unresolved **Quantum PCP Conjecture** and from **explicit lossless vertex expanders beyond spectral methods** (`Hsieh, Lubotzky, Mohanty, Reiner, and Rachel Yun Zhang`, 2025, `arXiv:2504.15087`). Why does spectral gap $\lambda_2 \le O(\sqrt{\Delta})$ alone saturate at vertex expansion $\Delta/2$ (Kahale's barrier) rather than lossless $(1 - \varepsilon)\Delta$ expansion?

### 14. Expected Deliverables
1. Complete proofs of CSS commutativity on $\mathrm{Cay}^2(G; A, B)$, product expansion distance argument, and Oppenheim's trickling-down lemma.
2. Pure Python 3 stdlib module `quantum_tanner_and_hdx_lab.py` with automated algebraic group tests, commutativity tests, and small-set flip decoding benchmarks.
3. Empirical report contrasting rate-distance scaling across Surface, Hypergraph Product, and Quantum Tanner codes.

### 15. What Should Not Be Reinvented
- Reuse `LDPCDecoder` and `LDPCDecodeResult` from [`03-beyond-tda/branches/08-information-theory-and-coding/information_and_coding.py`](../../03-beyond-tda/branches/08-information-theory-and-coding/information_and_coding.py) and `Hypergraph`/combinatorial utilities already present in the coding branch.
- Do not depend on `numpy`, `scipy`, `stim`, or `ldpc`.

---

<a id="assignment-11"></a>
## Assignment 11: Dynamic Optimality, Wilber Lower Bounds, and Geometric Binary Search Trees

### 1. Title
**Dynamic Optimality for Binary Search Trees: Splay Potential Analysis, Wilber Bounds, Tango Trees, and GreedyBST**

### 2. Research Area and Branch
- **Primary Track**: [`Track 4 — Modern Data Structures, Online Optimization & Amortization`](README.md#track-4-modern-data-structures-online-optimization--amortization) & [`04-research-frontier/research-areas/modern-data-structures-and-online-optimization.md`](../research-areas/modern-data-structures-and-online-optimization.md)
- **Cross-Cutting Stage 00/02/04 Connections**: [`00-prerequisites/data-structures/`](../../00-prerequisites/data-structures/README.md), [`02-advanced-tda/online-and-learning-augmented-algorithms/`](../../02-advanced-tda/online-and-learning-augmented-algorithms/README.md), and [`Level 6 Dossier 11`](../open-problems/level-6-frontier-dossiers.md#dossier-11-the-dynamic-optimality-conjecture-for-binary-search-trees)

### 3. Prerequisites
- [`00-prerequisites/data-structures/`](../../00-prerequisites/data-structures/README.md): Binary search tree rotations, AVL height invariants, potential-method amortization.
- [`00-prerequisites/mathematical-foundations/`](../../00-prerequisites/mathematical-foundations/README.md): Entropy bounds for static optimal BSTs (`[knuth1971optimum]`), prefix-free codes, and telescoping potential sums.
- [`02-advanced-tda/online-and-learning-augmented-algorithms/`](../../02-advanced-tda/online-and-learning-augmented-algorithms/README.md): Competitive ratio against an offline oblivious/adaptive adversary.

### 4. Problem Context
Static balanced BSTs (such as AVL and Red-Black trees) guarantee $O(\log n)$ worst-case access cost per query, while Knuth's $O(n^2)$ dynamic programming (`[knuth1971optimum]`) constructs an optimal *static* BST for known access frequencies. However, real access sequences exhibit strong temporal locality, working-set skew, and sequential patterns. Sleator and Tarjan (`[sleator1985self]`, J. ACM 1985) introduced **Splay Trees**—performing bottom-up zig, zig-zig, and zig-zag rotations without explicit balance metadata—and proved the Access Lemma, Static Optimality, Working-Set Theorem, and Dynamic Finger conjecture foundation, culminating in the **Dynamic Optimality Conjecture**: Splay Trees are $O(1)$-competitive with the offline optimal rotation BST $\mathrm{OPT}(X)$ on every sequence $X$. Wilber (`[wilber1989lower]`, SICOMP 1989) established two combinatorial lower bounds on $\mathrm{OPT}(X)$, Demaine, Harmon, Iacono, and Pătrașcu (`[demaine2007dynamic]`, SICOMP 2007) constructed **Tango Trees** achieving $O(\log\log n)$-competitiveness against Wilber's interleave bound, and Demaine, Harmon, Iacono, Kane, and Pătrașcu (`[demaine2009geometry]`, SODA 2009) reformulated BST execution into **arborally satisfied 2D point sets**, yielding the online **GreedyBST** algorithm.

### 5. Required Reading List
1. **`[sleator1985self]`**: Daniel D. Sleator and Robert E. Tarjan (1985). *Self-Adjusting Binary Search Trees*. Journal of the ACM (J. ACM), Vol. 32, No. 3, pp. 652–686. DOI: [`10.1145/3828.3835`](https://doi.org/10.1145/3828.3835).
2. **`[wilber1989lower]`**: Robert Wilber (1989). *Lower Bounds for Accessing Binary Search Trees with Rotations*. SIAM Journal on Computing, Vol. 18, No. 1, pp. 56–67. DOI: [`10.1137/0218004`](https://doi.org/10.1137/0218004).
3. **`[demaine2007dynamic]`**: Erik D. Demaine, Dion Harmon, John Iacono, and Mihai Pătrașcu (2007). *Dynamic Optimality—Almost*. SIAM Journal on Computing, Vol. 37, No. 1, pp. 240–251. DOI: [`10.1137/050630713`](https://doi.org/10.1137/050630713).
4. **`[demaine2009geometry]`**: Erik D. Demaine, Dion Harmon, John Iacono, Daniel Kane, and Mihai Pătrașcu (2009). *The Geometry of Binary Search Trees*. Proceedings of the 20th Annual ACM-SIAM Symposium on Discrete Algorithms (SODA 2009), pp. 496–505. DOI: [`10.1137/1.9781611973068.55`](https://doi.org/10.1137/1.9781611973068.55).
5. **`[knuth1971optimum]`**: Donald E. Knuth (1971). *Optimum Binary Search Trees*. Acta Informatica, Vol. 1, No. 1, pp. 14–25. DOI: [`10.1007/BF00264289`](https://doi.org/10.1007/BF00264289).
6. **`[tarjan1983data]`**: Robert E. Tarjan (1983). *Data Structures and Network Algorithms*. SIAM (CBMS-NSF Regional Conference Series in Applied Mathematics). DOI: [`10.1137/1.9781611970265`](https://doi.org/10.1137/1.9781611970265).
7. **`[patrascu2006time]`**: Mihai Pătrașcu and Mikkel Thorup (2006). *Time-Space Trade-Offs for Predecessor Search*. Proceedings of the 38th Annual ACM Symposium on Theory of Computing (STOC 2006), pp. 232–240. DOI: [`10.1145/1132516.1132551`](https://doi.org/10.1145/1132516.1132551).
8. **`[bender2024optimal]`**: Martín Farach-Colton, Andrew Krapivin, and William Kuszmaul (2024). *Optimal Bounds for Open Addressing Without Reordering*. Proceedings of the 65th Annual IEEE Symposium on Foundations of Computer Science (FOCS 2024), pp. 820–831. DOI: [`10.1109/FOCS61266.2024.00045`](https://doi.org/10.1109/FOCS61266.2024.00045), arXiv: [`2501.02305`](https://arxiv.org/abs/2501.02305).

### 6. Mathematical Formulation
Let keys be $[n] = \{1, \dots, n\}$ and let $X = (x_1, \dots, x_m) \in [n]^m$ be an access sequence. In the **BST rotation model** (`[wilber1989lower]`, `[demaine2007dynamic]`), an algorithm maintains a pointer initialized at the root; each unit-cost operation either moves the pointer to parent/left/right child or performs a single rotation between the current node and its parent. A valid execution visits $x_t$ at step $t$. Let $\mathrm{OPT}(X)$ be the minimum total pointer+rotation cost of any valid BST execution serving $X$.
- **Sleator–Tarjan Access Lemma**: For arbitrary positive node weights $w(x) > 0$, define subtree weight $s(x) = \sum_{y \in T_x} w(y)$, rank $r(x) = \lfloor \log_2 s(x) \rfloor$, and potential $\Phi(T) = \sum_{x \in T} r(x)$. Splaying $x$ to root $t$ has amortized cost at most $3(r(t) - r(x)) + 1$.
- **Wilber's Interleave Bound $\mathrm{IB}(P, X)$**: Fix a static reference tree $P$ over $[n]$. At each internal node $y \in P$, mark accesses $x_t$ falling in $y$'s left or right subtree (`L`/`R`), and let $\Lambda(y, X)$ count alternations between `L` and `R` (the *interleave count*). Then $\mathrm{OPT}(X) \ge \frac{1}{2} \sum_{y \in P} \Lambda(y, X) - n$ (`[wilber1989lower]`).
- **Arborally Satisfied Point Sets (`[demaine2009geometry]`)**: Represent $X$ as $P_X = \{(x_t, t) : t \in [m]\}$. A superset $S \supseteq P_X$ is *arborally satisfied* iff every pair $p, q \in S$ with $p.x \ne q.x$ and $p.y \ne q.y$ contains at least one third point $r \in S$ inside the closed axis-aligned rectangle $[p, q]$. Then $\mathrm{OPT}(X) = \Theta(\min\{|S| : S \supseteq P_X \text{ arborally satisfied}\})$.

### 7. Baseline Replication Task
Inspect and benchmark `BST` and `AVLTree` in [`00-prerequisites/data-structures/python/data_structures.py`](../../00-prerequisites/data-structures/python/data_structures.py):
1. Instrument pointer traversals and rotations on `BST` and `AVLTree` for $n \in \{128, 512, 1024\}$ across (a) uniform random accesses, (b) Zipfian working-set accesses ($w \in \{4, 16\}$), and (c) bit-reversal permutation accesses.
2. Verify empirically that `AVLTree` pays $\Theta(\log n)$ per access regardless of working-set size $w$, failing to adapt to localized $O(\log w)$ patterns.

### 8. Theoretical Proof/Derivation Task
1. **Access Lemma & Working-Set Theorem (`[sleator1985self]`)**: Derive the exact potential change $\Delta \Phi$ for zig, zig-zig, and zig-zag steps using convexity of $\log_2$ (specifically $r'(x) + r'(y) - r(x) - r(y) \le 2(r'(x) - r(x)) - 2$ in the zig-zig case when $r'(x) = r(y)$), and deduce both Static Optimality ($O(m + \sum_i f_i \log(m/f_i))$) and the Working-Set bound ($O(n \log n + \sum_{t=1}^m \log(1 + w_t))$).
2. **Wilber's Interleave Lower Bound (`[wilber1989lower]`)**: Prove why every `L`-to-`R` transition at reference node $y \in P$ forces the dynamic BST's *transition point* (highest node in the BST with both left-subtree and right-subtree nodes of $y$ in its dynamic subtree) to be touched at least once between consecutive alternations, yielding $\mathrm{OPT}(X) \ge \frac{1}{2} \sum_y \Lambda(y, X) - O(n)$.
3. **Geometric BST Equivalence (`[demaine2009geometry]`)**: Prove the forward direction showing that the trace of nodes touched at each time $t$ in *any* valid rotation-based BST execution forms an arborally satisfied superset $S \supseteq P_X$ of cardinality equal to total execution cost.

### 9. Algorithmic Implementation Task
Implement a standalone pure Python 3 stdlib module `dynamic_bst_and_wilber_lab.py` (using only `math`, `random`, `collections`, `time`):
1. `class SplayTree`: Pure-Python bottom-up Splay Tree with explicit pointer-step and rotation counters (`access(key) -> int`), supporting `insert`, `search`, and `verify_bst_invariant()`.
2. `class TangoTree`: Implements Demaine et al.'s (`[demaine2007dynamic]`) reference tree $P$ decomposition into preferred paths stored in auxiliary balanced trees (depth $O(\log\log n)$ per preferred-path cut/join), returning exact total node touches.
3. `def compute_wilber_interleave_bound(n, accesses)` and `def greedy_bst_geometric(n, accesses)`: Computes Wilber's first lower bound over a balanced reference tree $P$ and simulates the online GreedyBST sweeps over horizontal time slices $t = 1, \dots, m$, counting $|S|$ and verifying arboral satisfaction exhaustively on $m \le 200$.

### 10. Experimental Protocol
1. **Workload Suite ($n = 511, m = 4000$)**: Compare `AVLTree` (from `data_structures.py`), `SplayTree`, `TangoTree`, and `GreedyBST` against $\mathrm{IB}(P, X)$ across:
   - *Sequential scan* ($1, 2, \dots, n$ repeated).
   - *Working-set shift* (blocks of size $k = 16$ shifting periodically).
   - *Bit-reversal permutation* (worst-case $\Omega(m \log n)$ Wilber interleave).
   - *Separable / pattern-avoiding access sequences*.
2. **Offline Arboral ILP/DP Oracle ($n \le 12, m \le 20$)**: Compute exact minimum arborally satisfied point set $|S^*|$ via backtracking/branch-and-bound on tiny instances to measure concrete competitive ratios $|S_{\text{Greedy}}| / |S^*|$.

### 11. Evaluation Metrics
1. **Empirical Wilber Ratio**: $\mathrm{Cost}_{\text{alg}}(X) / \mathrm{IB}(P, X)$ across all workload classes.
2. **Sequential & Working-Set Amortization**: Mean cost per access vs. theoretical $O(1)$ (sequential) and $O(\log k)$ (working set).
3. **Arboral Satisfaction Verification**: $100\%$ exact geometric satisfaction pass rate for `greedy_bst_geometric`.

### 12. Expected Failure Modes and Subtleties
1. **Tango Tree Overhead on Easy Sequences**: Tango Trees are $O(\log\log n)$-competitive against $\mathrm{IB}(P, X)$ even on worst-case sequences, yet incur $\Omega(\log\log n)$ cost on sequential scans where Splay achieves $O(1)$!
2. **Reference Tree Rotation Traps in Wilber's Bound**: Choosing an unbalanced reference tree $P$ underestimates $\mathrm{IB}(P, X)$ on uniform workloads; conversely, Wilber's funnel bound (`[wilber1989lower]`) can strictly exceed $\mathrm{IB}(P, X)$ on structured permutations.
3. **Top-Down vs. Bottom-Up Splay Potential Nuances**: Naive single-rotation move-to-root heuristics break the zig-zig potential telescoping inequality and incur $\Omega(n)$ amortized cost on sequential accesses.

### 13. Extension/Generalization Question
Explain why **Dynamic Optimality** remains open for both `Splay` and `GreedyBST`, whereas **universal optimality** was recently achieved for Dijkstra's priority queue (`Haeupler et al.`, FOCS 2024) and **Elastic Hashing** broke Yao's open-addressing conjecture (`[bender2024optimal]`). Formulate a precise structural separation between *comparison-model pointer-rotation trees* and *word-RAM predecessor/hash structures* (`[patrascu2006time]`), and state the concrete arboral-satisfaction conjecture on forbidden 2D permutation patterns ([Level 6 Dossier 11](../open-problems/level-6-frontier-dossiers.md#dossier-11-the-dynamic-optimality-conjecture-for-binary-search-trees)).

### 14. Expected Deliverables
1. Complete proofs of the Access Lemma, Working-Set bound, Wilber's Interleave Lower Bound, and BST-to-Arboral-Point-Set reduction.
2. Pure Python 3 stdlib module `dynamic_bst_and_wilber_lab.py` with unit tests verifying BST invariants, Tango cut/join correctness, and exhaustive arboral satisfaction checks.
3. Benchmark comparison table contrasting `AVLTree`, `SplayTree`, `TangoTree`, and `GreedyBST` against $\mathrm{IB}(P, X)$.

### 15. What Should Not Be Reinvented
- Reuse `AVLTree` and `BST` from [`00-prerequisites/data-structures/python/data_structures.py`](../../00-prerequisites/data-structures/python/data_structures.py) as the static-balance baseline.
- Do not depend on `numpy`, `scipy`, or external tree/ILP packages.

---

<a id="assignment-12"></a>
## Assignment 12: Unique Games Conjecture, Grassmann Expansion, and Sum-of-Squares Hierarchies

### 1. Title
**Unique Games Inapproximability, Grassmann Graph Expansion in the 2-to-2 Theorem, and Sum-of-Squares (SoS) Lower Bounds**

### 2. Research Area and Branch
- **Primary Track**: [`02-advanced-tda/convex-hierarchies-sdp-and-sos/`](../../02-advanced-tda/convex-hierarchies-sdp-and-sos/README.md) & [`Track 5 — Complexity Barriers, Circuit Lower Bounds & Meta-Complexity`](README.md#track-5-complexity-barriers-circuit-lower-bounds--meta-complexity)
- **Cross-Cutting Stage 01/02/04 Connections**: [`01-core-tda/approximation-algorithms/`](../../01-core-tda/approximation-algorithms/README.md), [`02-advanced-tda/metric-embeddings-bourgain-and-frt/`](../../02-advanced-tda/metric-embeddings-bourgain-and-frt/README.md), and [`Level 6 Dossier 12`](../open-problems/level-6-frontier-dossiers.md#dossier-12-khot-s-unique-games-conjecture-and-optimal-inapproximability)

### 3. Prerequisites
- [`01-core-tda/approximation-algorithms/`](../../01-core-tda/approximation-algorithms/README.md): PCP Theorem (`[arora1998proof]`, `[dinur-pcp-2007]`), Max-Cut, Vertex Cover, hardness of approximation.
- [`02-advanced-tda/convex-hierarchies-sdp-and-sos/`](../../02-advanced-tda/convex-hierarchies-sdp-and-sos/README.md): Goemans–Williamson SDP (`[goemans1995improved]`), pseudo-expectation operators $\tilde{\mathbb{E}}$, Lasserre/SoS hierarchy (`[blekherman2012semidefinite]`).
- [`00-prerequisites/mathematical-foundations/`](../../00-prerequisites/mathematical-foundations/README.md): Fourier analysis on $\{-1, 1\}^n$ and vector spaces over $\mathbb{F}_2$.

### 4. Problem Context
While the PCP Theorem (`[arora1998proof]`, `[dinur-pcp-2007]`) yielded tight inapproximability for Max-3SAT (`7/8`), fundamental 2-CSP and cut problems—Max-Cut ($0.87856\dots$ via `[goemans1995improved]`), Vertex Cover ($2$), and Sparsest Cut (`[arora2009expander]`)—remained separated by persistent approximation gaps. Khot (`[khot2002power]`, STOC 2002) proposed the **Unique Games Conjecture (UGC)**, positing that distinguishing $(1-\varepsilon)$-satisfiable from $\delta$-satisfiable 2-CSPs with bijective constraints over alphabet $[k]$ is NP-hard. Raghavendra (STOC 2008) later proved that under UGC, the basic SDP relaxation achieves the optimal polynomial-time approximation ratio for *every* CSP. On the algorithmic front, Arora, Barak, and Steurer (FOCS 2010) solved Unique Games in $2^{n^{O(\varepsilon)}}$ subexponential time, and high-degree **Sum-of-Squares (SoS)** hierarchies became the central battleground for testing UGC. On the hardness front, Khot, Minzer, and Safra (`[khot2018pseudorandom]`, FOCS 2018) and Dinur, Khot, Kindler, Minzer, and Safra (`[dinur2023pseudorandom]`, Annals of Math 2023) proved the **2-to-2 Games Theorem** (with imperfect completeness $1/2 - \varepsilon$), establishing "half-UGC" by characterizing non-expanding sets in the **Grassmann graph** $\mathrm{Gr}(\mathbb{F}_2^n, \ell)$.

### 5. Required Reading List
1. **`[khot2002power]`**: Subhash Khot (2002). *On the Power of Unique 2-Prover 1-Round Games*. Proceedings of the 34th Annual ACM Symposium on Theory of Computing (STOC 2002), pp. 767–775. DOI: [`10.1145/509907.510017`](https://doi.org/10.1145/509907.510017).
2. **`[khot2018pseudorandom]`**: Subhash Khot, Dor Minzer, and Muli Safra (2018). *Pseudorandom Graphs in the Grassmann Graph and the 2-to-2 Games Conjecture*. Proceedings of the 59th Annual IEEE Symposium on Foundations of Computer Science (FOCS 2018), pp. 1–11. DOI: [`10.1109/FOCS.2018.00009`](https://doi.org/10.1109/FOCS.2018.00009), arXiv: [`1801.04605`](https://arxiv.org/abs/1801.04605).
3. **`[dinur2023pseudorandom]`**: Irit Dinur, Subhash Khot, Guy Kindler, Dor Minzer, and Muli Safra (2023). *Pseudorandom Sets in Grassmann Graph Have Near-Perfect Expansion*. Annals of Mathematics, Vol. 198, No. 1, pp. 1–92. DOI: [`10.4007/annals.2023.198.1.1`](https://doi.org/10.4007/annals.2023.198.1.1).
4. **`[goemans1995improved]`**: Michel X. Goemans and David P. Williamson (1995). *Improved Approximation Algorithms for Maximum Cut and Satisfiability Problems Using Semidefinite Programming*. Journal of the ACM (J. ACM), Vol. 42, No. 6, pp. 1115–1145. DOI: [`10.1145/227683.227684`](https://doi.org/10.1145/227683.227684).
5. **`[arora1998proof]`**: Sanjeev Arora, Carsten Lund, Rajeev Motwani, Madhu Sudan, and Mario Szegedy (1998). *Proof Verification and the Hardness of Approximation Problems*. Journal of the ACM (J. ACM), Vol. 45, No. 3, pp. 501–555. DOI: [`10.1145/278298.278306`](https://doi.org/10.1145/278298.278306).
6. **`[dinur-pcp-2007]`**: Irit Dinur (2007). *The PCP Theorem by Gap Amplification*. Journal of the ACM, 54(3):12-es. DOI: [`10.1145/1255443.1255453`](https://doi.org/10.1145/1255443.1255453).
7. **`[blekherman2012semidefinite]`**: Grigoriy Blekherman, Pablo A. Parrilo, and Rekha R. Thomas (2012). *Semidefinite Optimization and Convex Algebraic Geometry*. SIAM (MOS-SIAM Series on Optimization). DOI: [`10.1137/1.9781611972290`](https://doi.org/10.1137/1.9781611972290).
8. **`[arora2009expander]`**: Sanjeev Arora, Satish Rao, and Umesh Vazirani (2009). *Expander Flows, Geometric Embeddings, and an $O(\sqrt{\log n})$-Approximation to Sparsest Cut*. Journal of the ACM (J. ACM), Vol. 56, No. 2, Article 5, pp. 1–37. DOI: [`10.1145/1502793.1502794`](https://doi.org/10.1145/1502793.1502794).
9. **External Verified Reference**: Sanjeev Arora, Boaz Barak, and David Steurer (2010). *Subexponential Algorithms for Unique Games and Related Problems*. Proceedings of the 51st Annual IEEE Symposium on Foundations of Computer Science (FOCS 2010) / J. ACM 2015. DOI: [`10.1145/2775105`](https://doi.org/10.1145/2775105).
10. **External Verified Reference**: Prasad Raghavendra (2008). *Optimal Algorithms and Inapproximability Results for Every CSP?* Proceedings of the 40th Annual ACM Symposium on Theory of Computing (STOC 2008). DOI: [`10.1145/1374376.1374414`](https://doi.org/10.1145/1374376.1374414).

### 6. Mathematical Formulation
- **Unique Game Instance $\mathcal{G} = (G=(V, E), \Sigma, \{\pi_e\}_{e \in E})$**: Alphabet $\Sigma = [k]$ and bijection $\pi_e : [k] \to [k]$ for each edge $e = (u, v) \in E$. Assignment $\sigma: V \to [k]$ satisfies $e = (u, v)$ iff $\pi_e(\sigma(u)) = \sigma(v)$; $\mathrm{val}(\mathcal{G}) = \max_\sigma \Pr_{e \sim E}[\pi_e(\sigma(u)) = \sigma(v)]$.
- **Sum-of-Squares (SoS) Degree-$d$ Pseudo-Expectation**: A linear functional $\tilde{\mathbb{E}}: \mathbb{R}[x]_{\le d} \to \mathbb{R}$ satisfying $\tilde{\mathbb{E}}[1] = 1$, $\tilde{\mathbb{E}}[p^2] \ge 0$ for $\deg(p) \le d/2$, and $\tilde{\mathbb{E}}[q \cdot g] = 0$ for constraint polynomials $g = 0$ with $\deg(q g) \le d$.
- **Grassmann Graph $\mathrm{Gr}(\mathbb{F}_2^n, \ell)$**: Vertices are $\ell$-dimensional subspaces $L \le \mathbb{F}_2^n$; $(L, L')$ is an edge iff $\dim(L \cap L') = \ell - 1$. A set $S \subseteq V(\mathrm{Gr})$ is $(r, \varepsilon)$-pseudorandom if for every zooming-in/zooming-out subcube restriction $\mathcal{S}_{Q, W} = \{L : Q \subseteq L \subseteq W\}$ with $\dim(Q) + \mathrm{codim}(W) \le r$, $\mu(S \mid \mathcal{S}_{Q, W}) \le \varepsilon$.

### 7. Baseline Replication Task
Audit and execute `GoemansWilliamsonMaxCut` and `PseudoExpectationVerifier` in [`02-advanced-tda/convex-hierarchies-sdp-and-sos/algorithm.py`](../../02-advanced-tda/convex-hierarchies-sdp-and-sos/algorithm.py) alongside `max_cut_local_search` in [`01-core-tda/approximation-algorithms/python/approximation_algorithms.py`](../../01-core-tda/approximation-algorithms/python/approximation_algorithms.py):
1. Verify `PseudoExpectationVerifier` checks degree-2/4 PSD moment matrices $\tilde{\mathbb{E}}[v v^\top] \succeq 0$ on small Max-Cut and 3-XOR instances.
2. Benchmark `GoemansWilliamsonMaxCut` vs. `max_cut_local_search` on balanced bipartite vs. expander-like graphs ($n \le 40$) to observe the $0.878$ vs. $0.5$ threshold empirically.

### 8. Theoretical Proof/Derivation Task
1. **Goemans–Williamson Rounding & UGC Gap Connection**: Derive the exact identity $\mathbb{E}[\mathbf{1}\{\mathrm{sgn}\langle r, v_i \rangle \ne \mathrm{sgn}\langle r, v_j \rangle\}] = \frac{\arccos(\langle v_i, v_j \rangle)}{\pi}$ and prove the minimum $\alpha_{\mathrm{GW}} = \min_{\theta \in [0, \pi]} \frac{2}{\pi} \frac{\theta}{1 - \cos\theta} \approx 0.878567$. Then prove how reducing Unique Games to Max-Cut via the Gaussian noise-stability Dictatorship test (`KKMO` 2007) hits the exact $\alpha_{\mathrm{GW}}$ threshold under Majority Is Stablest.
2. **Low-Degree SoS vs. 3-XOR Integrality Gap (Grigoriev / Schoenebeck Intuition)**: For a random sparse 3-XOR system $A x = b \pmod 2$ over $n$ variables and $m = \Delta n$ clauses with local girth/expansion $(r, c)$-uniqueness, prove why the degree-$d$ ($d = \Omega(n)$) SoS pseudo-expectation $\tilde{\mathbb{E}}[\chi_S(x)]$ defined by local linear-algebraic consistency ($\tilde{\mathbb{E}}[\chi_S] = 0$ unless $S$ lies in the span of $\le d$ local clauses) satisfies $\tilde{\mathbb{E}}[p^2] \ge 0$ while the true $\mathrm{OPT} \approx \frac{1}{2} + O(\sqrt{1/\Delta})$.
3. **Grassmann Non-Expansion Characterization (`[khot2018pseudorandom]`, `[dinur2023pseudorandom]`)**: Prove from first principles that canonical *zoom-in* subfamilies $\{L : v \in L\}$ and *zoom-out* subfamilies $\{L : L \subseteq H\}$ in $\mathrm{Gr}(\mathbb{F}_2^n, \ell)$ have constant expansion $\Phi(S) \le 1/2$, and explain why the Grassmann Expansion Theorem proves that *every* non-expanding set must correlate with a bounded-order zoom-in/zoom-out structure.

### 9. Algorithmic Implementation Task
Build a standalone pure Python 3 stdlib module `ugc_grassmann_sos_lab.py` (using only `math`, `random`, `fractions`, `collections`, `itertools`, `time`):
1. `class UniqueGameInstance`: Generates random, expander-backed, and planted $(1-\varepsilon)$-satisfiable Unique Games over $\mathbb{Z}_k$ ($k \in \{3, 5, 7, 11\}$), runs spectral label-propagation / Arora–Barak–Steurer subspace enumeration on small graphs ($n \le 24$), and computes exact brute-force $\mathrm{OPT}$ for $n \le 10$.
2. `class GrassmannGraphExplorer`: Constructs $\mathrm{Gr}(\mathbb{F}_2^n, \ell)$ for $n \in \{4, 5, 6\}, \ell \in \{2, 3\}$ using bitmask Gaussian elimination over $\mathbb{F}_2$, computes edge expansion $\Phi(S)$ of arbitrary subsets $S$, zoom-in sets, zoom-out sets, and random sets, and verifies spectral gap $\lambda_2$ via power iteration.
3. `class ExactRationalSoSVerifier`: Builds degree-2 and degree-4 moment matrices over small boolean instances ($n \le 6$) and checks positive semidefiniteness via exact LDL$^T$ Sylvester minor checks (`fractions.Fraction`) or Cholesky tolerance diagnostics.

### 10. Experimental Protocol
1. **Grassmann Expansion Spectrum Sweep**: Over $\mathrm{Gr}(\mathbb{F}_2^5, 2)$ ($155$ vertices) and $\mathrm{Gr}(\mathbb{F}_2^6, 3)$ ($1395$ vertices), compare edge expansion $\Phi(S)$ across (a) zoom-in sets $\{L : v \in L\}$, (b) zoom-out sets $\{L : L \le W\}$, (c) intersections of zoom-in/zoom-out, and (d) pseudorandom balanced sets of matching density $\mu(S)$.
2. **Unique Games Alphabet & Spectral Threshold Sweep**: Vary alphabet size $k \in \{2, 3, 5, 7\}$, noise $\varepsilon \in \{0.02, 0.10, 0.25\}$, and base graph spectral gap $1 - \lambda_2(G)$ to test when spectral rounding recovers planted assignments vs. fails.

### 11. Evaluation Metrics
1. **Grassmann Expansion Gap**: Measured $\Phi(S)$ vs. zoom-in/zoom-out density $\mu(S)$ and spectral Cheeger upper bound.
2. **Unique Games Objective Gap**: Planted value $1-\varepsilon$ vs. spectral/SDP rounded value vs. random $1/k$ baseline.
3. **SoS Pseudo-Expectation PSD Margin**: Minimum eigenvalue / Sylvester pivot of the degree-4 moment matrix on unsatisfiable 3-XOR instances.

### 12. Expected Failure Modes and Subtleties
1. **Bitmask Basis Non-Uniqueness in $\mathrm{Gr}(\mathbb{F}_2^n, \ell)$**: Failing to canonicalize subspaces into **Reduced Row Echelon Form (RREF)** counts the same $\ell$-dimensional subspace $\prod_{i=0}^{\ell-1} (2^\ell - 2^i)$ times!
2. **Imperfect Completeness in 2-to-2 vs. UGC**: The 2-to-2 theorem (`[dinur2023pseudorandom]`) only reaches completeness $1/2 - \varepsilon$, which breaks UGC reductions (such as Vertex Cover $2-\varepsilon$) that require completeness $1-\varepsilon$!
3. **Numerical Drift in Floating-Point SoS Verification**: Tiny negative eigenvalues ($-10^{-11}$) in floating-point Cholesky checks can falsely accept infeasible SoS relaxations; exact `fractions.Fraction` LDL$^T$ checks on small instances prevent false certificates.

### 13. Extension/Generalization Question
Analyze why the **2-to-2 Games Theorem** (`[khot2018pseudorandom]`, `[dinur2023pseudorandom]`) fails to establish full $(1-\varepsilon, \delta)$-Unique Games hardness, and explain how Arora–Barak–Steurer's $2^{n^{\varepsilon}}$ algorithm and **Barak–Raghavendra–Steurer** subexponential SoS hierarchy interact with candidate reductions from **2-to-1 Games** or **Short Code** tests ([Level 6 Dossier 12](../open-problems/level-6-frontier-dossiers.md#dossier-12-khot-s-unique-games-conjecture-and-optimal-inapproximability)).

### 14. Expected Deliverables
1. Complete derivations of Goemans–Williamson $\alpha_{\mathrm{GW}}$, 3-XOR SoS integrality gap intuition, and Grassmann zoom-in/zoom-out non-expansion bounds.
2. Pure Python 3 stdlib module `ugc_grassmann_sos_lab.py` with RREF Grassmann tests, SoS verification tests, and Unique Games benchmarks.
3. Empirical report contrasting expansion of structured vs. pseudorandom subsets in $\mathrm{Gr}(\mathbb{F}_2^n, \ell)$.

### 15. What Should Not Be Reinvented
- Reuse `Vector`, `GoemansWilliamsonMaxCut`, and `PseudoExpectationVerifier` from [`02-advanced-tda/convex-hierarchies-sdp-and-sos/algorithm.py`](../../02-advanced-tda/convex-hierarchies-sdp-and-sos/algorithm.py) and `max_cut_local_search` from [`01-core-tda/approximation-algorithms/python/approximation_algorithms.py`](../../01-core-tda/approximation-algorithms/python/approximation_algorithms.py).
- Do not depend on `cvxpy`, `scipy`, `numpy`, or `scs`.

---

<a id="assignment-13"></a>
## Assignment 13: Polynomial Identity Testing (PIT), Algebraic Derandomization, and VP vs. VNP

### 1. Title
**Deterministic Polynomial Identity Testing (PIT), Kabanets–Impagliazzo Hardness-to-Randomness Equivalence, and Low-Depth Algebraic Circuit Derandomization**

### 2. Research Area and Branch
- **Primary Track**: [`Track 5 — Complexity Barriers, Circuit Lower Bounds & Meta-Complexity`](README.md#track-5-complexity-barriers-circuit-lower-bounds--meta-complexity) & [`01-core-tda/randomized-algorithms/`](../../01-core-tda/randomized-algorithms/README.md)
- **Cross-Cutting Stage 01/03/04 Connections**: [`03-beyond-tda/branches/07-algebra-number-theory-and-cryptography/`](../../03-beyond-tda/branches/07-algebra-number-theory-and-cryptography/README.md), [`04-research-frontier/research-areas/complexity-barriers-and-circuit-lower-bounds.md`](../research-areas/complexity-barriers-and-circuit-lower-bounds.md), and [`Level 6 Dossier 13`](../open-problems/level-6-frontier-dossiers.md#dossier-13-deterministic-polynomial-identity-testing-and-algebraic-circuit-lower-bounds)

### 3. Prerequisites
- [`01-core-tda/randomized-algorithms/`](../../01-core-tda/randomized-algorithms/README.md): Schwartz–Zippel Lemma (`[schwartz1980fast]`), Freivalds' matrix product verification, polynomial interpolation over finite fields $\mathbb{F}_q$.
- [`03-beyond-tda/branches/07-algebra-number-theory-and-cryptography/`](../../03-beyond-tda/branches/07-algebra-number-theory-and-cryptography/README.md): Polynomial rings $\mathbb{F}[x_1, \dots, x_n]$, resultants, and deterministic primality testing via polynomial identities (`aks_primality_test`).
- [`01-core-tda/reductions-and-complexity/`](../../01-core-tda/reductions-and-complexity/README.md): Algebraic complexity classes $\mathrm{VP}$ (polynomially bounded determinant/circuit families) and $\mathrm{VNP}$ (permanent family, `[valiant1979complexity]`).

### 4. Problem Context
Given an arithmetic circuit $C$ over a field $\mathbb{F}$ computing an $n$-variate polynomial $P(x_1, \dots, x_n)$ of formal degree $d \le \mathrm{poly}(n)$, **Polynomial Identity Testing (PIT)** asks whether $P \equiv 0$. By the **Schwartz–Zippel Lemma** (`[schwartz1980fast]`, J. ACM 1980), evaluating $C$ at a random point $\vec{\alpha} \in S^n$ ($|S| \ge 2d$) places PIT in $\mathrm{coRP}$, underlying randomized bipartite matching (Tutte/Edmonds matrices), multiset equality, and interactive proofs (`[shamir-ip-pspace-1992]`). Kabanets and Impagliazzo (`[kabanets2004derandomizing]`, STOC 2003 / Comput. Complex. 2004) proved a landmark equivalence: **derandomizing PIT into deterministic polynomial (or even subexponential) time is mathematically equivalent to proving circuit lower bounds**—specifically, $\mathrm{PIT} \in \mathrm{NSUBEXP}$ implies either $\mathrm{NEXP} \not\subseteq \mathrm{P}/\mathrm{poly}$ or the matrix permanent is not in $\mathrm{VP}$ (`[valiant1979complexity]`). While Geometric Complexity Theory hit the occurrence-obstruction barrier (`[burgisser2019no]`, JAMS 2019), recent breakthroughs established the first superpolynomial lower bounds for **constant-depth arithmetic circuits** over characteristic zero (`[limaye2021superpolynomial]`, FOCS 2021), proved that polynomial GCD, resultant, and squarefree decomposition lie in constant-depth $\mathrm{AC}^0_{\mathbb{F}}$ (`[andrews2024constant]`, FOCS 2024), and constructed unconditional $\mathrm{VNC}^0$-computable hitting set generators for constant-depth circuits (`[andrews2025algebraic]`, CCC 2025)!

### 5. Required Reading List
1. **`[schwartz1980fast]`**: Jacob T. Schwartz (1980). *Fast Probabilistic Algorithms for Verification of Polynomial Identities*. Journal of the ACM (J. ACM), Vol. 27, No. 4, pp. 701–717. DOI: [`10.1145/322217.322225`](https://doi.org/10.1145/322217.322225).
2. **`[kabanets2004derandomizing]`**: Valentine Kabanets and Russell Impagliazzo (2004). *Derandomizing Polynomial Identity Testing Means Proving Circuit Lower Bounds*. Computational Complexity, Vol. 13, No. 1–2, pp. 1–46 (Preliminary STOC 2003). DOI: [`10.1007/s00037-004-0182-6`](https://doi.org/10.1007/s00037-004-0182-6).
3. **`[valiant1979complexity]`**: Leslie G. Valiant (1979). *The Complexity of Computing the Permanent*. Theoretical Computer Science, Vol. 8, No. 2, pp. 189–201. DOI: [`10.1016/0304-3975(79)90044-6`](https://doi.org/10.1016/0304-3975(79)90044-6).
4. **`[burgisser2019no]`**: Peter Bürgisser, Christian Ikenmeyer, and Greta Panova (2019). *No Occurrence Obstructions in Geometric Complexity Theory for BIP and VP vs VNP*. Journal of the American Mathematical Society (JAMS), Vol. 32, No. 2, pp. 331–366 (Conference: FOCS 2016). DOI: [`10.1090/jams/911`](https://doi.org/10.1090/jams/911), arXiv: [`1604.06431`](https://arxiv.org/abs/1604.06431).
5. **`[limaye2021superpolynomial]`**: Nutan Limaye, Srikanth Srinivasan, and Sébastien Tavenas (2021). *Superpolynomial Lower Bounds Against Low-Depth Algebraic Circuits*. Proceedings of the 62nd Annual IEEE Symposium on Foundations of Computer Science (FOCS 2021). DOI: [`10.1109/FOCS52979.2021.00083`](https://doi.org/10.1109/FOCS52979.2021.00083).
6. **`[andrews2024constant]`**: Robert Andrews and Avi Wigderson (2024). *Constant-Depth Arithmetic Circuits for Linear Algebra Problems*. Proceedings of the 65th Annual IEEE Symposium on Foundations of Computer Science (FOCS 2024), pp. 2367–2386. DOI: [`10.1109/FOCS61266.2024.00138`](https://doi.org/10.1109/FOCS61266.2024.00138), arXiv: [`2404.10834`](https://arxiv.org/abs/2404.10834).
7. **`[andrews2025algebraic]`**: Robert Andrews (2025). *Algebraic Pseudorandomness in $\mathrm{VNC}^0$*. Proceedings of the 40th Computational Complexity Conference (CCC 2025). arXiv: [`2505.10675`](https://arxiv.org/abs/2505.10675).
8. **External Verified Reference**: Manindra Agrawal and Somenath Biswas (2003). *Primality and Identity Testing via Chinese Remaindering*. Journal of the ACM, Vol. 50, No. 4, pp. 429–443. DOI: [`10.1145/792538.792540`](https://doi.org/10.1145/792538.792540).

### 6. Mathematical Formulation
Let $\mathbb{F}$ be a field and $\mathcal{C}(n, d, s)$ be a class of $n$-variate arithmetic circuits of size $\le s$ and syntactic degree $\le d$.
- **Schwartz–Zippel Bound (`[schwartz1980fast]`)**: For any non-zero polynomial $P \in \mathbb{F}[x_1, \dots, x_n]$ of total degree $\deg(P) \le d$ and any finite subset $S \subseteq \mathbb{F}$,
  $$\Pr_{\vec{\alpha} \sim \mathrm{Unif}(S^n)}\big[P(\vec{\alpha}) = 0\big] \le \frac{d}{|S|}.$$
- **Black-Box Hitting Set Generator (HSG)**: A deterministic map $\mathcal{G}: \mathbb{F}^\ell \to \mathbb{F}^n$ ($\ell \ll n$) or finite set $\mathcal{H} \subseteq \mathbb{F}^n$ is a hitting set for $\mathcal{C}(n, d, s)$ if for every non-zero $P \in \mathcal{C}(n, d, s)$, there exists $\vec{a} \in \mathcal{H}$ such that $P(\vec{a}) \ne 0$.
- **Symbolic Determinant & Edmonds/Tutte Matrix**: For a bipartite graph $G = (U, V, E)$ with $|U| = |V| = n$, let $A_G(x)$ have $(A_G)_{u, v} = x_{u, v}$ if $(u, v) \in E$ and $0$ otherwise. Then $\det(A_G(x)) \not\equiv 0$ over $\mathbb{F}[x]$ iff $G$ contains a perfect matching, while the **permanent** $\mathrm{perm}(A) = \sum_{\pi \in S_n} \prod_{i=1}^n A_{i, \pi(i)}$ is $\mathrm{VNP}$-complete (`[valiant1979complexity]`).
- **Sparse Polynomial Kronecker / Vandermonde Hitting Set**: If $P(x_1, \dots, x_n)$ has at most $m$ non-zero monomials and individual degree $< d$, the univariate substitution $x_i \mapsto t^{r_i \bmod p}$ over prime $p = O(m n \log d)$ yields a poly-size deterministic hitting set.

### 7. Baseline Replication Task
Audit and execute `freivalds_verify` in [`01-core-tda/randomized-algorithms/python/randomized_algorithms.py`](../../01-core-tda/randomized-algorithms/python/randomized_algorithms.py) and `aks_primality_test` in [`03-beyond-tda/branches/07-algebra-number-theory-and-cryptography/algebra_and_cryptography.py`](../../03-beyond-tda/branches/07-algebra-number-theory-and-cryptography/algebra_and_cryptography.py):
1. Verify how `freivalds_verify` checks matrix identity $A B - C = 0$ via random vector projection $(A B - C)\vec{r} = \vec{0}$ with error $\le 2^{-k}$, and show how `aks_primality_test` derandomizes the polynomial identity $(X + a)^n \equiv X^n + a \pmod{X^r - 1, n}$ deterministically!
2. Measure the empirical false-positive probability of Schwartz–Zippel PIT over $\mathbb{F}_p$ ($p \in \{17, 97, 1009\}$) as a function of degree $d/|S|$.

### 8. Theoretical Proof/Derivation Task
1. **Schwartz–Zippel Induction & Sparse Hitting Set Lower Bound (`[schwartz1980fast]`)**: Prove the Schwartz–Zippel Lemma by induction on $n$ via Euclidean polynomial division $P(x_1, \dots, x_n) = \sum_{j=0}^{d_1} x_1^j P_j(x_2, \dots, x_n)$, construct an explicit product of linear forms $\prod_{k=1}^d (x_1 - s_k)$ where the bound $d/|S|$ holds with **exact equality**, and prove via simple linear algebra that any black-box hitting set for $n$-variate degree-$d$ polynomials with $\le s$ terms needs $|\mathcal{H}| \ge s$.
2. **Kabanets–Impagliazzo Theorem (`[kabanets2004derandomizing]`)**: Reconstruct the proof that if deterministic polynomial-time (or $\mathrm{NSUBEXP}$) white-box PIT exists for arithmetic circuits, then either (a) $\mathrm{NEXP} \not\subseteq \mathrm{P}/\mathrm{poly}$ or (b) $\mathrm{perm}_n \notin \mathrm{VP}$, using the **Nisan–Wigderson algebraic PRG** and **downward self-reducibility of the permanent** ($P(A) = \sum_{j=1}^n A_{1, j} P(A_{-1, -j})$ tested as an arithmetic polynomial identity!).
3. **Depth-3 $\Sigma\Pi\Sigma(k)$ & Sparse PIT via Wronskian/Vandermonde Rank**: Prove why a black-box hitting set for $m$-sparse polynomials (depth-2 $\Sigma\Pi$) of degree $d$ can be constructed deterministically in $\mathrm{poly}(n, m, \log d)$ time using Vandermonde evaluation points $(\omega^{i \cdot v_1}, \dots, \omega^{i \cdot v_n})$ modulo small primes $p$ where weight vectors $v_j$ avoid collisions among the $m$ exponent vectors.

### 9. Algorithmic Implementation Task
Create a standalone pure Python 3 stdlib module `pit_and_algebraic_circuits_lab.py` (using only `math`, `random`, `fractions`, `itertools`, `collections`, `time`):
1. `class ArithmeticCircuitDAG`: Represents white-box and black-box arithmetic circuits ($+$, $\times$, scalar gates) over $\mathbb{F}_p$ (prime $p$) and $\mathbb{Q}$ (`fractions.Fraction`), supporting syntactic degree tracking, random Schwartz–Zippel PIT, and partial derivative evaluation $\partial P / \partial x_i$ via Baur–Strassen backward differentiation in $O(\mathrm{size}(C))$ operations!
2. `class DeterministicSparseAndROABPPIT`: Implements (a) deterministic Vandermonde/Klivans–Spielman hitting sets for $m$-sparse polynomials ($\Sigma\Pi$ circuits), and (b) exact white-box deterministic PIT for **Read-Once Oblivious Algebraic Branching Programs (ROABPs)** via layer-by-layer Nisan partial-derivative matrix rank truncation over $\mathbb{F}_p$.
3. `def permanent_vs_determinant_edmonds_pit(bipartite_adj, p=1000003)`: Implements randomized Edmonds-matrix determinant PIT for bipartite perfect matching alongside Ryser's $O(2^n n)$ inclusion-exclusion permanent evaluator to verify permanent downward self-reducibility identities on $n \le 10$.

### 10. Experimental Protocol
1. **Schwartz–Zippel vs. Deterministic Hitting Set Benchmark**: Over $\mathbb{F}_{65537}$, test (a) identically zero algebraic identities (e.g., Lagrange interpolation identities, Vandermonde determinant factorizations, $(x+y)^d - \sum \binom{d}{k} x^k y^{d-k}$) and (b)planted near-zero sparse polynomials ($m \in \{10, 50, 100\}$ terms) where one coefficient is perturbed by $1 \bmod p$.
2. **ROABP White-Box Rank Truncation**: Construct width-$w$ ($w \in \{4, 8, 16\}$) non-zero and identically-zero ROABPs of length $n = 20$ and benchmark deterministic layer-by-layer basis pruning against $O(w^n)$ brute expansion.

### 11. Evaluation Metrics
1. **Zero-Error Completeness & Soundness**: $100\%$ acceptance of true algebraic identities and $100\%$ deterministic detection of non-zero $m$-sparse / width-$w$ ROABP polynomials.
2. **Hitting Set Query Complexity**: Number of black-box circuit evaluations $|\mathcal{H}|$ vs. theoretical $O(m n \log d)$ bound.
3. **Baur–Strassen Gradient Efficiency**: Ratio of all-variable partial-derivative evaluations $\nabla P(\vec{a})$ to forward evaluation cost (verifying $\le 5\times$ overhead independent of $n$).

### 12. Expected Failure Modes and Subtleties
1. **Field Characteristic Cancellation ($\mathrm{char}(\mathbb{F}) \le d$)**: Evaluating $P(x) = x^p - x$ over $\mathbb{F}_p$ yields $P(a) = 0$ for **all** $a \in \mathbb{F}_p$ even though $P(x)$ is formally non-zero! One must pass to an extension field $\mathbb{F}_{p^k}$ or prime $p > 2d$.
2. **Syntactic vs. Semantic Degree Blowup**: Repeated squaring in a depth-$L$ circuit creates degree $2^L$, causing modular overflow or requiring field size $p > 2^{2^L}$ unless evaluated modulo random primes or restricted to polynomially bounded degree ($\mathrm{VP}$).
3. **Permanent vs. Determinant Characteristic-2 Collapse**: Over $\mathbb{F}_2$ ($\mathrm{char} = 2$), $\mathrm{perm}(A) \equiv \det(A) \pmod 2$, so permanent hardness (`[valiant1979complexity]`) requires $\mathrm{char}(\mathbb{F}) \ne 2$!

### 13. Extension/Generalization Question
Explain why **Limaye, Srinivasan, and Tavenas** (`[limaye2021superpolynomial]`, FOCS 2021) succeeded in proving superpolynomial lower bounds for constant-depth arithmetic circuits ($\Sigma\Pi\Sigma$ / $\Delta_d$) via set-multilinearization and the lopsided partial-derivative measure, and analyze how **Andrews & Wigderson** (`[andrews2024constant]`, FOCS 2024) and **Andrews** (`[andrews2025algebraic]`, CCC 2025) construct constant-depth circuits for polynomial GCD/resultants and $\mathrm{VNC}^0$ hitting-set generators without resolving general depth-4 $\Sigma\Pi\Sigma\Pi$ PIT ([Level 6 Dossier 13](../open-problems/level-6-frontier-dossiers.md#dossier-13-deterministic-polynomial-identity-testing-and-algebraic-circuit-lower-bounds)).

### 14. Expected Deliverables
1. Complete proofs of the Schwartz–Zippel tight example, Kabanets–Impagliazzo downward self-reducibility reduction, and Vandermonde sparse hitting-set correctness.
2. Pure Python 3 stdlib module `pit_and_algebraic_circuits_lab.py` with Baur–Strassen differentiation, sparse HSG, ROABP white-box PIT, and Ryser permanent unit tests.
3. Empirical benchmark report contrasting randomized Schwartz–Zippel, sparse HSGs, and white-box ROABP rank truncation.

### 15. What Should Not Be Reinvented
- Reuse `freivalds_verify` from [`01-core-tda/randomized-algorithms/python/randomized_algorithms.py`](../../01-core-tda/randomized-algorithms/python/randomized_algorithms.py) and `aks_primality_test` from [`03-beyond-tda/branches/07-algebra-number-theory-and-cryptography/algebra_and_cryptography.py`](../../03-beyond-tda/branches/07-algebra-number-theory-and-cryptography/algebra_and_cryptography.py).
- Do not depend on `sympy`, `sage`, `numpy`, or external computer algebra packages.

---

<a id="assignment-14"></a>
## Assignment 14: Envy-Free Allocation of Indivisible Goods (EFX) and Participatory Budgeting (MES/EJR)

### 1. Title
**Envy-Free up to Any Good (EFX) Allocations and Proportional Participatory Budgeting via the Method of Equal Shares**

### 2. Research Area and Branch
- **Primary Branch**: [`Branch 01 — Economics, Market Design & Fair Division`](../../03-beyond-tda/branches/01-economics-and-market-design/README.md) (`03.01.02`)
- **Cross-Cutting Stage 01/02/04 Connections**: [`01-core-tda/network-flows/`](../../01-core-tda/network-flows/README.md), [`01-core-tda/approximation-algorithms/`](../../01-core-tda/approximation-algorithms/README.md), and [`Level 6 Dossier 14`](../open-problems/level-6-frontier-dossiers.md#dossier-14-existence-of-efx-allocations-for-general-monotone-valuations)

### 3. Prerequisites
- [`03-beyond-tda/branches/01-economics-and-market-design/`](../../03-beyond-tda/branches/01-economics-and-market-design/README.md): Fisher markets, EF1 (Envy-Free up to One Good), Envy-Graph Cycle Elimination, Nash Social Welfare.
- [`00-prerequisites/graph-foundations/`](../../00-prerequisites/graph-foundations/README.md): Directed cycles, topological sorting, bipartite matchings.
- [`01-core-tda/reductions-and-complexity/`](../../01-core-tda/reductions-and-complexity/README.md): $\mathrm{NP}$-hardness and $\mathrm{coNP}$-completeness of committee verification axioms.

### 4. Problem Context
When allocating indivisible goods among $n$ agents with additive valuations, **Envy-Freeness up to One Good (EF1)** always exists via Lipton et al.'s envy-cycle elimination and is simultaneously Pareto optimal under **Maximum Nash Welfare (MNW)** (`[caragiannis2019unreasonable]`, ACM TEAC 2019). Yet EF1 can leave substantial disparity when a single high-value item creates envy, prompting Caragiannis et al. to ask whether **Envy-Free up to Any Good (EFX)**—removing *any* positively valued item eliminates envy—always exists. Plaut and Roughgarden (`[plaut2020almost]`, SIDMA 2020) proved EFX for $n=2$ general valuations and identical valuations; Chaudhury, Garg, and Mehlhorn (`[chaudhury2020efx]`, EC 2020) proved EFX for $n=3$ additive agents; and Akrami et al. (`[akrami2023efx]`, EC 2023) introduced rainbow cycle bounds to obtain partial EFX with bounded charity, while $n \ge 4$ remains open. In parallel, multi-winner elections and **Participatory Budgeting (PB)** replaced naive utilitarian/welfarist voting—which exhibits majoritarian tyranny—with axiomatic proportionality: **Justified Representation (JR)** and **Extended Justified Representation (EJR)** (`[aziz2017justified]`), and the polynomial-time **Method of Equal Shares (MES)** (`[peters2020proportionality]`, EC 2020; `[peters2021proportional]`, NeurIPS 2021) satisfying **EJR-1** for arbitrary additive PB costs and adopted in municipal PB deployments across Europe.

### 5. Required Reading List
1. **`[caragiannis2019unreasonable]`**: Ioannis Caragiannis, David Kurokawa, Hervé Moulin, Ariel D. Procaccia, Nisarg Shah, and Junxing Wang (2019). *The Unreasonable Fairness of Maximum Nash Welfare*. ACM Transactions on Economics and Computation (TEAC), Vol. 7, No. 3, Article 12. DOI: [`10.1145/3355902`](https://doi.org/10.1145/3355902).
2. **`[plaut2020almost]`**: Benjamin Plaut and Tim Roughgarden (2020). *Almost Envy-Freeness with General Valuations*. SIAM Journal on Discrete Mathematics, Vol. 34, No. 2, pp. 1039–1068. DOI: [`10.1137/19M128362X`](https://doi.org/10.1137/19M128362X).
3. **`[chaudhury2020efx]`**: Bhaskar Ray Chaudhury, Jugal Garg, and Kurt Mehlhorn (2020). *EFX Exists for Three Agents*. Proceedings of the 21st ACM Conference on Economics and Computation (EC 2020), pp. 1–19. DOI: [`10.1145/3391403.3399511`](https://doi.org/10.1145/3391403.3399511), arXiv: [`2002.05119`](https://arxiv.org/abs/2002.05119).
4. **`[akrami2023efx]`**: Hannaneh Akrami, Noga Alon, Bhaskar Ray Chaudhury, Jugal Garg, Kurt Mehlhorn, and Ruta Mehta (2023). *EFX: A Simpler Approach and an (Almost) Optimal Guarantee via Rainbow Cycle Number*. Proceedings of the 24th ACM Conference on Economics and Computation (EC 2023), p. 61. DOI: [`10.1145/3580507.3597799`](https://doi.org/10.1145/3580507.3597799).
5. **`[aziz2017justified]`**: Haris Aziz, Markus Brill, Vincent Conitzer, Edith Elkind, Rupert Freeman, and Toby Walsh (2017). *Justified Representation in Approval-Based Committee Voting*. Social Choice and Welfare, Vol. 48, No. 2, pp. 461–485. DOI: [`10.1007/s00355-016-1019-3`](https://doi.org/10.1007/s00355-016-1019-3).
6. **`[peters2020proportionality]`**: Dominik Peters and Piotr Skowron (2020). *Proportionality and the Limits of Welfarism*. Proceedings of the 21st ACM Conference on Economics and Computation (EC 2020), pp. 793–794. DOI: [`10.1145/3391403.3399465`](https://doi.org/10.1145/3391403.3399465), arXiv: [`1911.11747`](https://arxiv.org/abs/1911.11747).
7. **`[peters2021proportional]`**: Dominik Peters, Grzegorz Pierczyński, and Piotr Skowron (2021). *Proportional Participatory Budgeting with Additive Utilities*. Advances in Neural Information Processing Systems 34 (NeurIPS 2021), pp. 12726–12737. arXiv: [`2008.13276`](https://arxiv.org/abs/2008.13276).
8. **`[nisan2007algorithmic]`**: Noam Nisan, Tim Roughgarden, Éva Tardos, and Vijay V. Vazirani (2007). *Algorithmic Game Theory*. Cambridge University Press. DOI: [`10.1017/CBO9780511800481`](https://doi.org/10.1017/CBO9780511800481).
9. **`[roughgarden2016twenty]`**: Tim Roughgarden (2016). *Twenty Lectures on Algorithmic Game Theory*. Cambridge University Press. DOI: [`10.1017/CBO9781316672839`](https://doi.org/10.1017/CBO9781316672839).

### 6. Mathematical Formulation
- **EFX Allocation**: Given agents $N = [n]$, indivisible goods $M$, and monotone valuations $v_i: 2^M \to \mathbb{R}_{\ge 0}$, a partition $(A_1, \dots, A_n)$ (or partial allocation with charity pool $P = M \setminus \bigcup_i A_i$) is **EFX** iff for all $i, j \in N$ and **every** $g \in A_j$ with $v_i(A_j) - v_i(A_j \setminus \{g\}) > 0$,
  $$v_i(A_i) \ge v_i(A_j \setminus \{g\}).$$
- **Participatory Budgeting & EJR-1 (`[peters2021proportional]`)**: Given voters $N$ ($|N|=n$), projects $C$ with costs $\mathrm{cost}(c) > 0$, budget $B > 0$, and additive voter utilities $u_i(c) \ge 0$, a voter group $S \subseteq N$ is *$(\alpha, T)$-cohesive* for project subset $T \subseteq C$ and vector $\alpha \in \mathbb{R}_{\ge 0}^{|T|}$ if $\frac{|S|}{n} B \ge \sum_{c \in T} \mathrm{cost}(c)$ and $u_i(c) \ge \alpha_c$ for all $i \in S, c \in T$. Outcome $W \subseteq C$ ($\mathrm{cost}(W) \le B$) satisfies **EJR-1** (Extended Justified Representation up to 1 project) if for every $(\alpha, T)$-cohesive group $S$, there exists $i \in S$ and $c' \in T$ with $\sum_{c \in W} u_i(c) > \sum_{c \in T \setminus \{c'\}} \alpha_c$ (or exact $\ge \sum_{c \in T} \alpha_c - \max_{c \in T} \alpha_c$).
- **Method of Equal Shares (MES) (`[peters2020proportionality]`, `[peters2021proportional]`)**: Initialize every voter's virtual budget $b_i = B / n$. Iteratively select project $c \notin W$ that is **$\rho$-affordable**, meaning $\sum_{i \in N} \min(b_i, \rho \cdot u_i(c)) \ge \mathrm{cost}(c)$, minimizing $\rho \ge 0$; debit $b_i \leftarrow b_i - \min(b_i, \rho \cdot u_i(c))$ and add $c$ to $W$.

### 7. Baseline Replication Task
Inspect and run `FairDivisionEF1`, `FisherMarket`, and `run_tests` in [`03-beyond-tda/branches/01-economics-and-market-design/market_design.py`](../../03-beyond-tda/branches/01-economics-and-market-design/market_design.py):
1. Verify `FairDivisionEF1` produces EF1 allocations via envy-cycle elimination on additive instances, and construct a concrete 3-agent / 5-good instance where envy-cycle EF1 fails **EFX**.
2. Compute exact Maximum Nash Welfare on small instances ($n=3, m \le 7$) and verify it can fail EFX even while guaranteeing EF1 + Pareto optimality.

### 8. Theoretical Proof/Derivation Task
1. **Plaut–Roughgarden Leximin++ EFX Proof for Identical Valuations (`[plaut2020almost]`)**: Prove rigorously that maximizing the leximin++ vector $(v(A_{\pi(1)}), |A_{\pi(1)}|, \dots, v(A_{\pi(n)}), |A_{\pi(n)}|)$ over all partitions of $M$ under identical submodular/general monotone valuations $v$ produces an exact EFX allocation.
2. **Rainbow Cycle Number Bound for Partial EFX with Charity (`[akrami2023efx]`)**: Formulate the *most-envious-agent* update rule on an envy graph with unallocated pool $P$, define the **rainbow cycle number** $R(d)$, and prove that whenever a partial EFX allocation has no unenvied agent outside a bounded charity set ($|P| < R(n)$), either an augmenting path or rainbow cycle strictly increases a lexicographic potential vector $(v_1(A_1), \dots, v_n(A_n))$.
3. **Priceability & EJR-1 Proof for Method of Equal Shares (`[peters2020proportionality]`, `[peters2021proportional]`)**: Prove via a double-counting money-conservation argument that any outcome $W$ of the **Method of Equal Shares** is **priceable** (every voter starts with $B/n$ and pays at most $\rho \cdot u_i(c)$ per funded project), and deduce why priceability implies EJR-1 for additive PB (while any welfarist rule maximizing $\sum_i f(u_i(W))$ fails EJR even under unit costs!).

### 9. Algorithmic Implementation Task
Create a standalone pure Python 3 stdlib module `efx_and_equal_shares_lab.py` (using only `fractions`, `math`, `random`, `collections`, `itertools`, `time`):
1. `def efx_2_agents_cut_and_choose(v1, v2, goods)` and `def efx_3_agents_additive(valuations)`: Implements Plaut–Roughgarden leximin++ + cut-and-choose for $n=2$ and Chaudhury–Garg–Mehlhorn (`[chaudhury2020efx]`) / Akrami et al. (`[akrami2023efx]`) champion-graph EFX for $n=3$ additive agents, returning verified EFX partitions with $0$ discarded goods.
2. `def partial_efx_rainbow_charity(valuations)`: Implements the partial EFX with bounded charity algorithm via most-envious-agent augmenting paths and rainbow-cycle elimination for $n \ge 4$, checking exact EFX and Pareto-dominance invariants.
3. `class MethodOfEqualShares`: Exact rational (`fractions.Fraction`) implementation of **MES** for both approval voting and general additive participatory budgeting utilities, alongside an **EJR / EJR-1 / Priceability auditor** and a **Phragmén / Utilitarian Greedy** baseline for comparison.

### 10. Experimental Protocol
1. **Fair Division Stress Suite**: Generate 200 random additive instances for $n \in \{2, 3, 4, 5\}$ and $m \in [n, 3n]$ (uniform, skewed, and identical-with-tiebreakers), comparing `FairDivisionEF1` (from `market_design.py`), `efx_3_agents_additive`, `partial_efx_rainbow_charity`, and Maximum Nash Welfare (for $m \le 10$).
2. **Participatory Budgeting Polarization Sweep**: Construct $n=200$ voter instances partitioned into disjoint factions ($50\%, 30\%, 20\%$) with heterogeneous project costs ($\sum \mathrm{cost}(c) > 3B$), comparing Utilitarian Greedy, Phragmén, and `MethodOfEqualShares` (with vs. without completion phase).

### 11. Evaluation Metrics
1. **EFX Violation Rate & Charity Pool Size**: $0\%$ EFX violations on all returned allocations; distribution of $|P|$ for $n \ge 4$.
2. **Minority Proportionality & EJR-1 Satisfaction**: Fraction of cohesive voter groups receiving $\ge$ EJR-1 utility vs. Utilitarian Greedy's majoritarian collapse.
3. **Budget Exhaustion Ratio**: $\mathrm{cost}(W) / B$ before and after MES completion (e.g. Phragmén / additive-scale completion).

### 12. Expected Failure Modes and Subtleties
1. **MES Budget Under-Spending**: Pure MES halts when no remaining project is affordable from remaining group budgets, often spending only $60\%$–$80\%$ of $B$; a proportional completion pass (e.g. decreasing per-voter initial endowment or sequential Phragmén) must preserve EJR-1!
2. **Floating-Point Ties in $\rho$-Affordability**: Near-equal $\rho = (\mathrm{cost}(c) - \sum_{i \text{ capped}} b_i) / \sum_{i \text{ uncapped}} u_i(c)$ values break determinism and EJR proofs unless computed with `fractions.Fraction`.
3. **Leximin vs. EFX Non-Monotonicity Under Non-Identical Valuations**: Applying leximin maximization directly to heterogeneous agents fails even EF1 unless combined with cut-and-choose or champion-graph swaps.

### 13. Extension/Generalization Question
Formulate precisely why **Chaudhury–Garg–Mehlhorn's $n=3$ EFX proof** (`[chaudhury2020efx]`) relies on a bounded case analysis of envy-graph topologies that explodes combinatorially for $n=4$, and analyze what barrier separates **bounded-charity EFX** (`[akrami2023efx]`) from exact zero-charity EFX for $n=4$ additive agents ([Level 6 Dossier 14](../open-problems/level-6-frontier-dossiers.md#dossier-14-existence-of-efx-allocations-for-general-monotone-valuations)).

### 14. Expected Deliverables
1. Complete proofs of leximin++ EFX (identical valuations), rainbow-cycle charity potential termination, and MES priceability $\implies$ EJR-1.
2. Pure Python 3 stdlib module `efx_and_equal_shares_lab.py` with automated EFX, priceability, and EJR-1 test suites.
3. Empirical report comparing Utilitarian Greedy, Phragmén, and MES on polarized participatory budgeting benchmarks.

### 15. What Should Not Be Reinvented
- Reuse `FairDivisionEF1` and `FisherMarket` from [`03-beyond-tda/branches/01-economics-and-market-design/market_design.py`](../../03-beyond-tda/branches/01-economics-and-market-design/market_design.py).
- Do not depend on `pabutools`, `mip`, `numpy`, or `scipy`.

---

<a id="assignment-15"></a>
## Assignment 15: Uncertified DAG-BFT Consensus Latency vs. Optimal Asynchronous VABA

### 1. Title
**Validated Asynchronous Byzantine Agreement (VABA) and Uncertified DAG-BFT Commit Latency at the 3-Round Limit**

### 2. Research Area and Branch
- **Primary Branch**: [`Branch 03 — Distributed Systems & Consensus`](../../03-beyond-tda/branches/03-distributed-systems-and-consensus/README.md) (`03.03.02`)
- **Cross-Cutting Stage 01/03/04 Connections**: [`01-core-tda/randomized-algorithms/`](../../01-core-tda/randomized-algorithms/README.md), [`03-beyond-tda/branches/07-algebra-number-theory-and-cryptography/`](../../03-beyond-tda/branches/07-algebra-number-theory-and-cryptography/README.md), and [`Level 6 Dossier 15`](../open-problems/level-6-frontier-dossiers.md#dossier-15-asynchronous-byzantine-consensus-and-dag-bft-latency-barriers)

### 3. Prerequisites
- [`03-beyond-tda/branches/03-distributed-systems-and-consensus/`](../../03-beyond-tda/branches/03-distributed-systems-and-consensus/README.md): FLP impossibility (`[fischer1985impossibility]`), PBFT (`[castro1999practical]`), HotStuff (`[hotstuff-2019]`), $n \ge 3f + 1$ quorum intersection.
- [`01-core-tda/randomized-algorithms/`](../../01-core-tda/randomized-algorithms/README.md): Common-coin randomization, geometric stopping times, adversary scheduling.
- [`00-prerequisites/graph-foundations/`](../../00-prerequisites/graph-foundations/README.md): Causal DAGs, transitive closure, topological linearization.

### 4. Problem Context
Fischer, Lynch, and Paterson (`[fischer1985impossibility]`, J. ACM 1985) proved that no deterministic asynchronous protocol solves consensus under even a single crash fault, leading to two main workarounds: (1) **partial synchrony** (`[dwork1988consensus]`, J. ACM 1988), powering PBFT (`[castro1999practical]`) and linear-view-change HotStuff (`[hotstuff-2019]`), and (2) **asynchronous randomization** via common coins (`[bracha1987asynchronous]`, Inf. Comput. 1987). For decades, multi-valued Validated Asynchronous Byzantine Agreement (VABA) incurred $O(n^3)$ communication until Abraham, Malkhi, and Spiegelman (`[abraham2019asymptotically]`, PODC 2019) achieved optimal **$O(n^2)$ expected words** and **$O(1)$ expected asynchronous rounds**. Subsequently, **DAG-based BFT** separated data dissemination from zero-message consensus ordering: **Narwhal/Tusk** (`[danezis2022narwhal]`, EuroSys 2022) and **Bullshark** (`[spiegelman2022bullshark]`, CCS 2022) used certified DAG rounds (reliable broadcast certificates costing 3 rounds per DAG vertex), whereas **Mysticeti** (`[babel2025mysticeti]`, EuroSys/NDSS 2025) eliminated per-vertex certificates altogether, embedding PBFT-style implicit voting inside an **uncertified DAG** to achieve the tight **3-message-round** commit latency!

### 5. Required Reading List
1. **`[fischer1985impossibility]`**: Michael J. Fischer, Nancy A. Lynch, and Michael S. Paterson (1985). *Impossibility of Distributed Consensus with One Faulty Process*. Journal of the ACM, 32(2):374–382. DOI: [`10.1145/3149.214121`](https://doi.org/10.1145/3149.214121).
2. **`[bracha1987asynchronous]`**: Gabriel Bracha (1987). *Asynchronous Byzantine Agreement Protocols*. Information and Computation, Vol. 75, No. 2, pp. 130–143. DOI: [`10.1016/0890-5401(87)90054-X`](https://doi.org/10.1016/0890-5401(87)90054-X).
3. **`[dwork1988consensus]`**: Cynthia Dwork, Nancy Lynch, and Larry Stockmeyer (1988). *Consensus in the Presence of Partial Synchrony*. Journal of the ACM (J. ACM), Vol. 35, No. 2, pp. 288–323. DOI: [`10.1145/42282.42283`](https://doi.org/10.1145/42282.42283).
4. **`[castro1999practical]`**: Miguel Castro and Barbara Liskov (1999). *Practical Byzantine Fault Tolerance*. Proceedings of the 3rd USENIX Symposium on Operating Systems Design and Implementation (OSDI '99), pp. 173–186. DOI: [`10.5555/296806.296824`](https://doi.org/10.5555/296806.296824).
5. **`[abraham2019asymptotically]`**: Ittai Abraham, Dahlia Malkhi, and Alexander Spiegelman (2019). *Asymptotically Optimal Validated Asynchronous Byzantine Agreement*. Proceedings of the 2019 ACM Symposium on Principles of Distributed Computing (PODC 2019), pp. 337–346. DOI: [`10.1145/3293611.3331612`](https://doi.org/10.1145/3293611.3331612), arXiv: [`1811.01332`](https://arxiv.org/abs/1811.01332).
6. **`[hotstuff-2019]`**: Maofan Yin, Dahlia Malkhi, Michael K. Reiter, Guy Golan Gueta, and Ittai Abraham (2019). *HotStuff: BFT Consensus with Linearity and Responsiveness*. Proceedings of the 2019 ACM Symposium on Principles of Distributed Computing (PODC '19), pp. 347–356. DOI: [`10.1145/3293611.3331595`](https://doi.org/10.1145/3293611.3331595), arXiv: [`1803.05069`](https://arxiv.org/abs/1803.05069).
7. **`[danezis2022narwhal]`**: George Danezis, Lefteris Kokoris-Kogias, Alberto Sonnino, and Alexander Spiegelman (2022). *Narwhal and Tusk: A DAG-based Mempool and Efficient BFT Consensus*. Proceedings of the 17th European Conference on Computer Systems (EuroSys 2022), pp. 34–50. DOI: [`10.1145/3492321.3519594`](https://doi.org/10.1145/3492321.3519594), arXiv: [`2105.11827`](https://arxiv.org/abs/2105.11827).
8. **`[spiegelman2022bullshark]`**: Alexander Spiegelman, Neil Giridharan, Alberto Sonnino, and Lefteris Kokoris-Kogias (2022). *Bullshark: DAG BFT Protocols Made Practical*. Proceedings of the 2022 ACM SIGSAC Conference on Computer and Communications Security (CCS 2022), pp. 2705–2718. DOI: [`10.1145/3548606.3559361`](https://doi.org/10.1145/3548606.3559361), arXiv: [`2201.05677`](https://arxiv.org/abs/2201.05677).
9. **`[babel2025mysticeti]`**: Kushal Babel, Andrey Chursin, George Danezis, Anastasios Kichidis, Lefteris Kokoris-Kogias, Arun Koshy, Alberto Sonnino, and Mingwei Tian (2025). *Mysticeti: Reaching the Limits of Latency with Uncertified DAGs*. Proceedings of the 20th European Conference on Computer Systems (EuroSys 2025) / NDSS 2025. arXiv: [`2310.14821`](https://arxiv.org/abs/2310.14821).
10. **`[herlihy-shavit-1999]`**: Maurice Herlihy and Nir Shavit (1999). *The Topological Structure of Asynchronous Computability*. Journal of the ACM, 46(6):858–923. DOI: [`10.1145/331524.331529`](https://doi.org/10.1145/331524.331529).

### 6. Mathematical Formulation
Consider $n = 3f + 1$ validators, of which at most $f$ are Byzantine, communicating over authenticated asynchronous point-to-point links scheduled by an adversary (with optional GST stabilization for partial-synchrony fast paths).
- **Quorum Intersection**: Any two quorums $Q_1, Q_2 \subseteq [n]$ of size $\ge 2f + 1$ satisfy $|Q_1 \cap Q_2| \ge 2(2f+1) - (3f+1) = f + 1$, guaranteeing at least one honest validator in $Q_1 \cap Q_2$.
- **Certified DAG-BFT (Narwhal / Bullshark)**: Each vertex $v = (r, p, \mathrm{txs}, \mathrm{parents}, \sigma_{\mathrm{cert}})$ at round $r$ carries a $(2f+1)$-threshold certificate of availability and references $\ge 2f+1$ certified vertices at round $r-1$. In Bullshark, odd rounds designate an anchor $A_r$; $A_r$ is committed directly if $\ge f+1$ round-$(r+1)$ vertices reference $A_r$ (each certified vertex takes 3 message delays $\implies$ 6 delays per 2-round wave).
- **Uncertified DAG-BFT (Mysticeti)**: Remove $\sigma_{\mathrm{cert}}$! Each round-$r$ block $B = (r, p, \mathrm{txs}, H(\mathrm{parents}_{r-1}))$ is broadcast in 1 message delay. A block $B$ at round $r$ receives an implicit *vote* from $B' \in \mathrm{Round}(r+1)$ if $B \in B'.\mathrm{parents}$, and a *certificate* from $\mathrm{Round}(r+2)$ if $2f+1$ round-$(r+1)$ voters cite $B$. Indirect commit rules linearize skipped anchors via causal history $\mathrm{hist}(A_{r'})$.

### 7. Baseline Replication Task
Audit and execute `PBFTConsensusSimulator` and `VectorClock` in [`03-beyond-tda/branches/03-distributed-systems-and-consensus/distributed_consensus.py`](../../03-beyond-tda/branches/03-distributed-systems-and-consensus/distributed_consensus.py):
1. Verify `PBFTConsensusSimulator` safety and liveness for $n = 4, f = 1$ and $n = 7, f = 2$ under message reordering and equivocating leader faults.
2. Measure the round-by-round message count ($O(n^2)$) and leader-bottleneck latency in `PBFTConsensusSimulator` as $n$ scales from $4$ to $16$.

### 8. Theoretical Proof/Derivation Task
1. **FLP Bivalence & Asynchronous Impossibility (`[fischer1985impossibility]`)**: Reconstruct the complete FLP proof: define configurations, 0-valent / 1-valent / bivalent states, prove existence of an initial bivalent configuration, and prove the step-extension lemma showing an infinite admissible schedule avoiding univalence forever under 1 crash fault.
2. **Bullshark / Mysticeti Safety via Causal Quorum Intersection (`[spiegelman2022bullshark]`, `[babel2025mysticeti]`)**: Prove formally that in an uncertified DAG where a block $B_r$ at round $r$ satisfies the direct-commit rule (at least $2f+1$ round-$(r+2)$ blocks each reference $\ge 2f+1$ round-$(r+1)$ blocks voting for $B_r$), *every* round-$(r+3)$ or higher block chosen by any honest node along an indirect-commit chain must causally include $B_r$ in its transitive history $\mathrm{hist}(\cdot)$, preventing conflicting commits even under equivocation!
3. **VABA $O(n^2)$ Word Complexity & $O(1)$ Expected Latency (`[abraham2019asymptotically]`)**: Prove why running $n$ parallel view-instances with cryptographic leader election via a threshold common coin (`[abraham2019asymptotically]`) ensures that with probability $\ge 2/3$ per view-epoch, the elected leader's pre-promoted value already holds a lock across $2f+1$ replicas, achieving $O(1)$ expected rounds and $O(n^2)$ expected word complexity (matching Dolev–Reischuk $\Omega(n^2)$!).

### 9. Algorithmic Implementation Task
Build a standalone pure Python 3 stdlib module `dag_bft_and_vaba_lab.py` (using only `hashlib`, `random`, `collections`, `dataclasses`, `time`):
1. `class AsyncNetworkAdversary`: Event-driven discrete-time asynchronous message scheduler supporting arbitrary delay distributions, partition windows, and Byzantine equivocation (sending distinct blocks $B, B'$ at the same `(round, author)` slot).
2. `class BullsharkCertifiedDAG`: Simulates certified-vertex reliable broadcast + Bullshark wave anchor commit and deterministic topological causal-history ordering (`linearize_committed_dag()`).
3. `class MysticetiUncertifiedDAG`: Implements uncertified round-by-round block broadcast, implicit voting/certification rules over 3 rounds ($r, r+1, r+2$), equivocation-tolerant weak/strong links, and indirect commit wave unwinding, plus a `VABASimulator` using a simulated threshold coin oracle.

### 10. Experimental Protocol
1. **Latency & Message-Delay Comparison**: Compare `PBFTConsensusSimulator` (from `distributed_consensus.py`), `BullsharkCertifiedDAG`, and `MysticetiUncertifiedDAG` for $n \in \{4, 7, 10, 16\}$ ($f = \lfloor (n-1)/3 \rfloor$) under (a) synchronous-like uniform delays, (b) skewed WAN tail latencies, and (c) $f$ silent/equivocating Byzantine validators.
2. **VABA Adversarial View-Stoppage Sweep**: Run `VABASimulator` across 100 adversarial message-drop trials to verify $O(1)$ expected rounds ($\approx 1.5$–$3$ views) and quadratic word complexity scaling.

### 11. Evaluation Metrics
1. **Commit Latency in Message Delays**: Mean and p99 round/message-delay latency from block proposal to linearizable commit (verifying $3\delta$ fast-path in Mysticeti vs. $6\delta$ in Bullshark).
2. **Total Ordering Consistency (Safety)**: $100\%$ identical committed transaction log prefixes across all $n - f$ honest validators under equivocation attacks.
3. **Word Complexity Scaling**: Total serialized block/vote bytes per committed slot vs. $n^2$.

### 12. Expected Failure Modes and Subtleties
1. **Uncertified Equivocation Split**: Without per-vertex certificates, a Byzantine author $p$ can send two blocks $B_1, B_2$ at `(r, p)`; if an implementation indexes parents solely by `(round, author)` rather than content hash `sha256(B)`, causal histories diverge and break safety!
2. **Missing Indirect-Commit Anchor Recursion**: Only checking direct-commit rules causes liveness stalls when an odd-round anchor is delayed by the adversary; recursive ancestor-reachability checking from the newest committed anchor is mandatory.
3. **Weak vs. Common-Coin Dependence**: Replacing an unpredictable threshold common coin with deterministic round-robin anchor selection lets an asynchronous adversary stall every anchor indefinitely without violating the network model.

### 13. Extension/Generalization Question
Explain the exact complexity boundary between **uncertified 3-round DAG-BFT** (`[babel2025mysticeti]`) and **fully asynchronous $O(n^2)$-word VABA** (`[abraham2019asymptotically]`): why does Mysticeti rely on partial synchrony (or fallback synchronization) for its 3-round liveness, and what open barriers prevent achieving $O(1)$ expected rounds, $3\delta$ good-case latency, and $o(n^2)$ amortized communication simultaneously under adaptive Byzantine corruptions ([Level 6 Dossier 15](../open-problems/level-6-frontier-dossiers.md#dossier-15-asynchronous-byzantine-consensus-and-dag-bft-latency-barriers))?

### 14. Expected Deliverables
1. Complete proofs of FLP bivalence, Mysticeti causal quorum safety under equivocation, and VABA $O(1)$-round expected termination.
2. Pure Python 3 stdlib module `dag_bft_and_vaba_lab.py` with automated safety/equivocation/liveness tests.
3. Quantitative benchmark report contrasting commit delays ($3\delta$ vs. $6\delta$) and word complexity across $n \in \{4, 7, 10, 16\}$.

### 15. What Should Not Be Reinvented
- Reuse `PBFTConsensusSimulator`, `VectorClock`, and `LogEntry` from [`03-beyond-tda/branches/03-distributed-systems-and-consensus/distributed_consensus.py`](../../03-beyond-tda/branches/03-distributed-systems-and-consensus/distributed_consensus.py) for the classical leader-based baseline.
- Do not depend on `asyncio` external networking frameworks, `cryptography`, or third-party BFT libraries.

---

<a id="assignment-16"></a>
## Assignment 16: Propositional Proof Complexity, Bounded-Depth Frege, and Algebraic IPS Lower Bounds

### 1. Title
**Cook–Reckhow Proof Systems, Haken–Ben-Sasson–Wigderson Resolution Width, Polynomial Calculus / Gröbner Bases, and Bounded-Depth Frege Lower Bounds**

### 2. Research Area and Branch
- **Primary Branch**: [`Branch 10 — Proof Complexity & Verifiable Computation`](../../03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/README.md) (`03.10.01`)
- **Cross-Cutting Stage 01/03/04 Connections**: [`01-core-tda/reductions-and-complexity/`](../../01-core-tda/reductions-and-complexity/README.md), [`Track 5 — Complexity Barriers, Circuit Lower Bounds & Meta-Complexity`](README.md#track-5-complexity-barriers-circuit-lower-bounds--meta-complexity), and [`Level 6 Dossier 16`](../open-problems/level-6-frontier-dossiers.md#dossier-16-super-polynomial-lower-bounds-for-ac0-p-frege-and-tc0-frege)

### 3. Prerequisites
- [`03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/`](../../03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/README.md): Propositional resolution, Cook–Reckhow theorem (`[cook-reckhow-1979]`), Pigeonhole Principle ($\mathrm{PHP}_n^{n+1}$), and Tseitin expanders.
- [`03-beyond-tda/branches/07-algebra-number-theory-and-cryptography/`](../../03-beyond-tda/branches/07-algebra-number-theory-and-cryptography/README.md): Multivariate polynomial ideals, Hilbert's Nullstellensatz, and Gröbner bases (`[clegg1996using]`).
- [`00-prerequisites/mathematical-foundations/`](../../00-prerequisites/mathematical-foundations/README.md): Propositional logic, De Morgan laws, and linear algebra over $\mathbb{F}_2$ and $\mathbb{F}_p$.

### 4. Problem Context
Cook and Reckhow (`[cook-reckhow-1979]`, JSL 1979) launched propositional proof complexity by proving that **$\mathrm{NP} = \mathrm{coNP}$ if and only if there exists a polynomially bounded propositional proof system**. Proving superpolynomial proof-size lower bounds for progressively stronger systems forms the main step-by-step program toward $\mathrm{NP} \ne \mathrm{coNP}$ (and hence $\mathrm{P} \ne \mathrm{NP}$). Haken (`[haken1985intractability]`, TCS 1985) proved the first exponential $2^{\Omega(n)}$ lower bound for **Resolution** on the Pigeonhole Principle $\mathrm{PHP}_n^{n+1}$, later unified by Ben-Sasson and Wigderson (J. ACM 2001) via the **Size–Width trade-off** $S(\mathcal{F} \vdash \bot) \ge \exp(\Omega((W(\mathcal{F} \vdash \bot) - W(\mathcal{F}))^2 / N))$. Moving up the hierarchy, Beame, Impagliazzo, Krajíček, Pitassi, Pudlák, and Woods (`[beame1992exponential]`, STOC 1992) proved exponential lower bounds for **bounded-depth $\mathrm{AC}^0$-Frege** on $\mathrm{PHP}_n^{n+1}$ via switching lemmas, while Clegg, Edmonds, and Impagliazzo (`[clegg1996using]`, STOC 1996) introduced **Polynomial Calculus (PC)** via Gröbner bases. Yet **$\mathrm{AC}^0[p]$-Frege**, **$\mathrm{TC}^0$-Frege**, general **Frege** ($\mathrm{NC}^1$-Frege), and **Extended Frege (EF)** remain unbroken, and Lu, Santhanam, and Tzameret (`[lu2025ac0frege]`, ECCC 2025) recently established a meta-complexity barrier showing $\mathrm{AC}^0[p]$-Frege cannot efficiently prove that constant-depth algebraic circuit lower bounds are hard!

### 5. Required Reading List
1. **`[cook-reckhow-1979]`**: Stephen A. Cook and Robert A. Reckhow (1979). *The Relative Efficiency of Propositional Proof Systems*. Journal of Symbolic Logic, Vol. 44, No. 1, pp. 36–50. DOI: [`10.2307/2273446`](https://doi.org/10.2307/2273446).
2. **`[haken1985intractability]`**: Armin Haken (1985). *The Intractability of Resolution*. Theoretical Computer Science, Vol. 39, pp. 297–308. DOI: [`10.1016/0304-3975(85)90144-6`](https://doi.org/10.1016/0304-3975(85)90144-6).
3. **`[beame1992exponential]`**: Paul Beame, Russell Impagliazzo, Jan Krajíček, Toniann Pitassi, Pavel Pudlák, and Alan R. Woods (1992). *Exponential Lower Bounds for the Pigeonhole Principle*. Proceedings of the 24th Annual ACM Symposium on Theory of Computing (STOC 1992), pp. 200–220. DOI: [`10.1145/129712.129733`](https://doi.org/10.1145/129712.129733).
4. **`[krajicek1995bounded]`**: Jan Krajíček (1995). *Bounded Arithmetic, Propositional Logic, and Complexity Theory*. Cambridge University Press (Encyclopedia of Mathematics and its Applications, Vol. 60). DOI: [`10.1017/CBO9780511526048`](https://doi.org/10.1017/CBO9780511526048).
5. **`[clegg1996using]`**: Matthew Clegg, Jeffery Edmonds, and Russell Impagliazzo (1996). *Using the Groebner Basis Algorithm to Find Proofs of Unsatisfiability*. Proceedings of the 28th Annual ACM Symposium on Theory of Computing (STOC 1996), pp. 174–183. DOI: [`10.1145/237814.237860`](https://doi.org/10.1145/237814.237860).
6. **`[lu2025ac0frege]`**: Jiaqi Lu, Rahul Santhanam, and Iddo Tzameret (2025). *$AC^0[p]$-Frege Cannot Efficiently Prove That Constant-Depth Algebraic Circuit Lower Bounds Are Hard*. Electronic Colloquium on Computational Complexity (ECCC), Report TR25-134.
7. **`[razborov1997natural]`**: Alexander A. Razborov and Steven Rudich (1997). *Natural Proofs*. Journal of Computer and System Sciences (JCSS), Vol. 55, No. 1, pp. 24–35. DOI: [`10.1006/jcss.1997.1494`](https://doi.org/10.1006/jcss.1997.1494).
8. **External Verified Reference**: Eli Ben-Sasson and Avi Wigderson (2001). *Short Proofs Are Narrow—Resolution Made Simple*. Journal of the ACM, Vol. 48, No. 2, pp. 149–169. DOI: [`10.1145/375827.375835`](https://doi.org/10.1145/375827.375835).
9. **External Verified Reference**: Joshua A. Grochow and Toniann Pitassi (2018). *Circuit Complexity, Proof Complexity, and Polynomial Identity Testing: The Ideal Proof System*. Journal of the ACM, Vol. 65, No. 6, Article 37. DOI: [`10.1145/3230742`](https://doi.org/10.1145/3230742).

### 6. Mathematical Formulation
- **Cook–Reckhow Proof System (`[cook-reckhow-1979]`)**: A polynomial-time computable surjection $f: \{0, 1\}^* \to \mathrm{TAUT}$. System $P_1$ **$p$-simulates** $P_2$ if a polynomial-time translator $g$ maps any $P_2$-proof $\pi$ of $\varphi$ to a $P_1$-proof $g(\pi)$ of $\varphi$.
- **Resolution Size–Width Theorem (`Ben-Sasson & Wigderson` 2001)**: For an unsatisfiable $k$-CNF $\mathcal{F}$ over $N$ variables, let $W(\mathcal{F}) = \max_{C \in \mathcal{F}} |C|$ and $W(\mathcal{F} \vdash \bot)$ be the minimum over all resolution refutations $\Pi$ of $\max_{C \in \Pi} |C|$. Any general resolution refutation $\Pi$ of size $S$ satisfies:
  $$W(\mathcal{F} \vdash \bot) \le W(\mathcal{F}) + O\big(\sqrt{N \ln S}\big) \implies S \ge \exp\!\left(\Omega\!\left(\frac{(W(\mathcal{F} \vdash \bot) - W(\mathcal{F}))^2}{N}\right)\right).$$
- **Tseitin Parity Contradictions $\mathrm{Ts}(G, \sigma)$**: Given a $d$-regular connected graph $G = (V, E)$ and odd-weight charge function $\sigma: V \to \{0, 1\}$ ($\sum_{v \in V} \sigma(v) \equiv 1 \pmod 2$), introduce one variable $x_e$ per edge $e \in E$ and encode $\bigoplus_{e \ni v} x_e = \sigma(v)$ in $2^{d-1}$ clauses of width $d$.
- **Ideal Proof System (IPS, `Grochow & Pitassi` 2018)**: Given unsatisfiable polynomial equations $f_1(\vec{x}) = \dots = f_m(\vec{x}) = 0$ over $\mathbb{F}$ with boolean axioms $x_i^2 - x_i = 0$, an **IPS certificate** is an algebraic circuit $C(\vec{x}, \vec{y}, \vec{z})$ such that $C(\vec{x}, \vec{0}, \vec{0}) \equiv 0$ and $C(\vec{x}, f_1(\vec{x}), \dots, f_m(\vec{x}), x_1^2-x_1, \dots, x_n^2-x_n) \equiv 1$.

### 7. Baseline Replication Task
Audit and execute `ResolutionProver`, `ResolutionStep`, and `ResolutionAnalysis` in [`03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/proof_complexity_and_ip.py`](../../03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/proof_complexity_and_ip.py):
1. Run `ResolutionProver` on $\mathrm{PHP}_2^3, \mathrm{PHP}_3^4, \mathrm{PHP}_4^5$ and verify empirically how proof size and minimum refutation width grow monotonically with $n$, while Gaussian elimination over $\mathbb{F}_2$ / Polynomial Calculus solves Tseitin parity systems in polynomial time!
2. Inspect `ResolutionAnalysis` width tracking on horn-clause vs. pigeonhole formulas.

### 8. Theoretical Proof/Derivation Task
1. **Cook–Reckhow Theorem & Extended Frege $p$-Simulation of IPS (`[cook-reckhow-1979]`, `Grochow & Pitassi` 2018)**: Prove the Cook–Reckhow Theorem ($\mathrm{NP} = \mathrm{coNP} \iff \exists$ polynomially bounded proof system), and prove that any polynomially bounded **Extended Frege (EF)** proof of an unsatisfiable CNF $\mathcal{F}$ translates into a polynomial-size **Ideal Proof System (IPS)** algebraic circuit certificate (so superpolynomial IPS lower bounds imply superpolynomial Extended Frege lower bounds!).
2. **Ben-Sasson–Wigderson Width Lower Bound on Tseitin Formulas (`[haken1985intractability]`, `Ben-Sasson & Wigderson` 2001)**: For a $d$-regular expander graph $G = (V, E)$ with edge expansion $h(G) \ge c$, define sub-formula complexity $\mu(C)$ of a clause $C$ as the minimum number of parity axioms needed to semantically imply $C$. Prove that at the first clause $C^*$ in a resolution refutation where $\mu(C^*) \in [|V|/3, 2|V|/3]$, the boundary $\partial V_{C^*}$ must have all its edges mentioned in $C^*$, yielding $W(\mathrm{Ts}(G, \sigma) \vdash \bot) \ge c |V|/3 = \Omega(N)$ and $S \ge 2^{\Omega(N)}$!
3. **Feasible Interpolation & $\mathrm{AC}^0[p]$-Frege Meta-Complexity (`[krajicek1995bounded]`, `[lu2025ac0frege]`)**: Explain how Krajíček's **feasible interpolation method** reduces proof-size lower bounds for split tautologies $A(\vec{x}, \vec{z}) \lor B(\vec{y}, \vec{z})$ to monotone/boolean circuit lower bounds, why feasible interpolation fails against Frege under cryptographic PRG assumptions (`Bonet, Pitassi, Raz` 2000), and how Lu, Santhanam, and Tzameret (`[lu2025ac0frege]`) prove unprovability of constant-depth algebraic circuit lower bounds inside $\mathrm{AC}^0[p]$-Frege.

### 9. Algorithmic Implementation Task
Build a standalone pure Python 3 stdlib module `frege_pc_and_ips_lab.py` (using only `math`, `random`, `collections`, `itertools`, `time`):
1. `def generate_tseitin_cnf(adj_list, charges)` and `def generate_php_cnf(n_pigeons, n_holes)`: Generates exact CNF and polynomial equation systems for $\mathrm{Ts}(G, \sigma)$ and $\mathrm{PHP}_n^{n+1}$ (with optional Extended Frege extension variables $e_{i,j}$ reducing $\mathrm{PHP}_n^{n+1}$ to $\mathrm{PHP}_{n-1}^n$ in $O(n^3)$ size!).
2. `class BoundedWidthResolutionAndGroebnerPC`: Implements (a) width-$w$ bounded resolution saturation measuring exact minimum refutation width $W(\mathcal{F} \vdash \bot)$, and (b) degree-$d$ **Polynomial Calculus / Gröbner basis** refutation over $\mathbb{F}_2$ and $\mathbb{F}_p$ (`[clegg1996using]`), demonstrating degree-1 ($O(N^3)$) refutation of Tseitin contradictions where Resolution requires exponential size!
3. `class ExtendedFregePHPReducer`: Explicitly constructs Cook's $O(n^4)$-size **Extended Frege** refutation of $\mathrm{PHP}_n^{n+1}$ via extension axioms $e^{(k)}_{i, j} \leftrightarrow (p_{i, j} \lor (p_{i, k} \land p_{k, j}))$ and verifies every Frege/Resolution step after extension!

### 10. Experimental Protocol
1. **Proof System Separation Benchmark ($\mathrm{PHP}_n^{n+1}$ vs. $\mathrm{Ts}(G, \sigma)$)**:
   - Compare general `ResolutionProver` (from `proof_complexity_and_ip.py`), Width-Bounded Resolution, Polynomial Calculus over $\mathbb{F}_2$ vs. $\mathbb{F}_3$, and `ExtendedFregePHPReducer` across $\mathrm{PHP}_n^{n+1}$ ($n \in \{2, 3, 4, 5\}$) and Tseitin formulas on 3-regular expanders ($|V| \in \{6, 8, 10, 12\}$).
2. **Expansion vs. Resolution Width Correlation**: Vary graph connectivity from cycle $C_n$ (expansion $2/n$) to random 3-regular expanders and plot exact refutation width $W(\mathrm{Ts}(G, \sigma) \vdash \bot)$ against the graph Cheeger cut width.

### 11. Evaluation Metrics
1. **Refutation Size & Width Separation**: Exponential growth of Resolution size/width on $\mathrm{Ts}(G, \sigma)$ and $\mathrm{PHP}_n^{n+1}$ vs. polynomial $O(N^3)$ Gröbner/PC refutation on $\mathrm{Ts}(G, \sigma)$ over $\mathbb{F}_2$ and $O(n^4)$ Extended Frege refutation on $\mathrm{PHP}_n^{n+1}$.
2. **Characteristic Sensitivity in Polynomial Calculus**: Contrast PC degree on $\mathrm{Ts}(G, \sigma)$ over $\mathbb{F}_2$ (degree $1$) vs. $\mathbb{F}_3$ (degree $\Omega(N)$ where mod-2 parities do not linearize!).
3. **100% Proof Verification Soundness**: Independent line-by-line checking of all generated Resolution, PC, and Extended Frege refutations.

### 12. Expected Failure Modes and Subtleties
1. **Extension Variable Soundness Violation**: If an Extended Frege implementation allows arbitrary clauses on $e$ rather than strictly hierarchical definitions $e \leftrightarrow \Phi(\text{existing vars})$, it can trivially assert $e \land \neg e$ and become unsound!
2. **Gröbner Monomial Ordering Blowup**: Using lexicographic (`lex`) ordering instead of graded reverse lexicographic (`grevlex`) in Buchberger's algorithm (`[clegg1996using]`) causes intermediate polynomial degrees to exceed the minimum PC refutation degree.
3. **Tseitin Parity Sum Parity Bug**: If $\sum_{v \in V} \sigma(v) \equiv 0 \pmod 2$ on a connected graph $G$, $\mathrm{Ts}(G, \sigma)$ is **satisfiable**—test generators must enforce $\sum_v \sigma(v) \equiv 1 \pmod 2$!

### 13. Extension/Generalization Question
Explain why **Extended Frege** admits polynomial-size proofs of the Pigeonhole Principle $\mathrm{PHP}_n^{n+1}$ and Tseitin tautologies (rendering both useless for separating EF from $\mathrm{coNP}$), and analyze what candidate hard tautologies—such as **random $k$-CNFs**, **circuit lower-bound tautologies ($\mathrm{tt}(f, s)$)** (`[lu2025ac0frege]`), or **reflection principles**—remain plausible candidates for separating $\mathrm{AC}^0[p]$-Frege, $\mathrm{TC}^0$-Frege, and Frege ([Level 6 Dossier 16](../open-problems/level-6-frontier-dossiers.md#dossier-16-super-polynomial-lower-bounds-for-ac0-p-frege-and-tc0-frege)).

### 14. Expected Deliverables
1. Complete proofs of Cook–Reckhow equivalence, EF-to-IPS simulation, and Ben-Sasson–Wigderson Tseitin width lower bound.
2. Pure Python 3 stdlib module `frege_pc_and_ips_lab.py` with automated Resolution width, Gröbner PC, and Extended Frege PHP verification tests.
3. Empirical report contrasting Resolution, $\mathbb{F}_2$/$\mathbb{F}_3$ Polynomial Calculus, and Extended Frege on PHP and Tseitin instances.

### 15. What Should Not Be Reinvented
- Reuse `ResolutionProver`, `ResolutionStep`, `ResolutionAnalysis`, and `SumcheckProtocol` from [`03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/proof_complexity_and_ip.py`](../../03-beyond-tda/branches/10-proof-complexity-and-verifiable-computation/proof_complexity_and_ip.py).
- Do not depend on `pysat`, `z3`, `sympy`, or external SAT/CAS libraries.

---

<a id="assignment-17"></a>
## Assignment 17: Overlap Gap Property (OGP) and Low-Degree Polynomial Barriers in Random Optimization

### 1. Title
**The Overlap Gap Property (OGP), Interpolated Replica-Symmetry Breaking Landscapes, and Algorithmic Thresholds in Random Spin Glasses and CSPs**

### 2. Research Area and Branch
- **Primary Branch**: [`Branch 11 — Statistical Physics & Random Structures`](../../03-beyond-tda/branches/11-statistical-physics-and-random-structures/README.md) (`03.11.01`)
- **Cross-Cutting Stage 01/02/04 Connections**: [`01-core-tda/randomized-algorithms/`](../../01-core-tda/randomized-algorithms/README.md), [`02-advanced-tda/convex-hierarchies-sdp-and-sos/`](../../02-advanced-tda/convex-hierarchies-sdp-and-sos/README.md), and [`Level 6 Dossier 17`](../open-problems/level-6-frontier-dossiers.md#dossier-17-the-statistical-to-computational-gap-and-overlap-gap-property-universality)

### 3. Prerequisites
- [`03-beyond-tda/branches/11-statistical-physics-and-random-structures/`](../../03-beyond-tda/branches/11-statistical-physics-and-random-structures/README.md): Gibbs measures, Ising spin glasses, Belief Propagation, Survey Propagation (`[mezard-cavity-2002]`), and the Lovász Local Lemma (`[moser-tardos-2010]`).
- [`01-core-tda/randomized-algorithms/`](../../01-core-tda/randomized-algorithms/README.md): First and second moment methods, Gaussian concentration, and Erdős–Rényi random graphs.
- [`00-prerequisites/mathematical-foundations/`](../../00-prerequisites/mathematical-foundations/README.md): Chebyshev/Hermite orthogonal polynomials, Lipschitz continuity, and ultrametric trees.

### 4. Problem Context
Across random constraint satisfaction and disordered statistical physics models—random $k$-SAT (`[mezard-cavity-2002]`, `[ding-sly-sun-2015]`), Maximum Independent Set on sparse $d$-regular random graphs (`[gamarnik2017limits]`), number partitioning, and mean-field $p$-spin glasses—a pervasive **statistical-to-computational gap** separates the existential optimum $\mathrm{OPT}$ from the best value achievable by any known polynomial-time algorithm $\mathrm{ALG} < \mathrm{OPT}$. Classical NP-hardness is worst-case and cannot explain average-case barriers over natural random distributions. Gamarnik and Sudan (`[gamarnik2017limits]`, ITCS 2014 / Ann. Appl. Probab. 2017) and Gamarnik (`[gamarnik-ogp-2021]`, PNAS 2021) discovered that these models exhibit a topological disconnection in solution geometry called the **Overlap Gap Property (OGP)**: for energy levels above $\mathrm{ALG}$, any two near-optimal solutions $\vec{\sigma}^{(1)}, \vec{\sigma}^{(2)}$ have normalized overlap $\frac{1}{n}|\langle \vec{\sigma}^{(1)}, \vec{\sigma}^{(2)} \rangle|$ confined to $[0, \nu_1] \cup [\nu_2, 1]$ with a forbidden interval $(\nu_1, \nu_2)$. Because stable algorithms (local walks, message passing, low-degree polynomials, Langevin dynamics) deform outputs continuously along correlated instance paths, OGP traps them below $\mathrm{ALG}$. For mean-field spin glasses, El Alaoui, Montanari, and Sellke (`[elalaoui2021optimization]`, Ann. Probab. 2021) designed ** Incremental Approximate Message Passing (IAMP)** reaching an extended Parisi variational value $\mathrm{ALG}$, and Huang and Sellke (`[huang2025tight]`, FOCS 2022 / CPAM 2025) introduced **branching-OGP** over ultrametric trees of correlated instances to prove that *no* Lipschitz algorithm can surpass $\mathrm{ALG}$!

### 5. Required Reading List
1. **`[gamarnik2017limits]`**: David Gamarnik and Madhu Sudan (2017). *Limits of Local Algorithms over Sparse Random Graphs*. Annals of Applied Probability, Vol. 27, No. 4, pp. 2390–2423 (Preliminary ITCS 2014). DOI: [`10.1214/16-AOP1114`](https://doi.org/10.1214/16-AOP1114), arXiv: [`1304.1831`](https://arxiv.org/abs/1304.1831).
2. **`[gamarnik-ogp-2021]`**: David Gamarnik (2021). *The Overlap Gap Property: A Topological Barrier to Combinatorial Optimization*. Proceedings of the National Academy of Sciences (PNAS), Vol. 118, No. 41, e2108492118. DOI: [`10.1073/pnas.2108492118`](https://doi.org/10.1073/pnas.2108492118), arXiv: [`2103.01633`](https://arxiv.org/abs/2103.01633).
3. **`[elalaoui2021optimization]`**: Ahmed El Alaoui, Andrea Montanari, and Mark Sellke (2021). *Optimization of Mean-Field Spin Glasses*. Annals of Probability, Vol. 49, No. 6, pp. 2922–2960. DOI: [`10.1214/21-AOP1519`](https://doi.org/10.1214/21-AOP1519), arXiv: [`2001.00904`](https://arxiv.org/abs/2001.00904).
4. **`[huang2025tight]`**: Brice Huang and Mark Sellke (2025). *Tight Lipschitz Hardness for Optimizing Mean Field Spin Glasses*. Communications on Pure and Applied Mathematics (CPAM), Vol. 78, No. 1, pp. 60–119 (Preliminary FOCS 2022). DOI: [`10.1002/cpa.22230`](https://doi.org/10.1002/cpa.22230), arXiv: [`2110.07847`](https://arxiv.org/abs/2110.07847).
5. **`[mezard-cavity-2002]`**: Marc Mézard, Giorgio Parisi, and Riccardo Zecchina (2002). *Analytic and Algorithmic Solution of Random Satisfiability Problems*. Science, Vol. 297, No. 5582, pp. 812–815. DOI: [`10.1126/science.1073287`](https://doi.org/10.1126/science.1073287).
6. **`[ding-sly-sun-2015]`**: Jian Ding, Allan Sly, and Nike Sun (2015). *Proof of the Satisfiability Conjecture for Large $k$*. Annals of Mathematics, Vol. 182, No. 3, pp. 1–78. DOI: [`10.4007/annals.2015.182.3.4`](https://doi.org/10.4007/annals.2015.182.3.4), arXiv: [`1411.0650`](https://arxiv.org/abs/1411.0650).
7. **`[moser-tardos-2010]`**: Robin A. Moser and Gábor Tardos (2010). *A Constructive Proof of the General Lovász Local Lemma*. Journal of the ACM, Vol. 57, No. 2, Article 11, pp. 1–15. DOI: [`10.1145/1667053.1667060`](https://doi.org/10.1145/1667053.1667060), arXiv: [`0903.0544`](https://arxiv.org/abs/0903.0544).

### 6. Mathematical Formulation
- **Ensemble & Interpolated Path**: Let $\{H_N(\vec{\sigma})\}_{\vec{\sigma} \in \{-1, +1\}^N}$ be a random Hamiltonian (e.g., mixed $p$-spin glass $H_N(\vec{\sigma}) = N^{-(p-1)/2} \sum_{i_1,\dots,i_p} J_{i_1,\dots,i_p} \sigma_{i_1}\cdots\sigma_{i_p}$ or sparse random graph independent set objective). For two independent Disorder realizations $J^{(0)}, J^{(1)}$, define the continuous interpolation $J^{(t)} = \sqrt{1-t}\,J^{(0)} + \sqrt{t}\,J^{(1)}$ for $t \in [0, 1]$.
- **Paired / Coupled Overlap Gap Property ($\mu$-OGP, `[gamarnik-ogp-2021]`)**: The ensemble satisfies $(\mu, \nu_1, \nu_2)$-OGP ($0 < \nu_1 < \nu_2 < 1$) if with high probability over the path $\{J^{(t)}\}_{t \in [0, 1]}$, for every pair $t_1, t_2 \in [0, 1]$ and any two configurations $\vec{\sigma}^{(1)}, \vec{\sigma}^{(2)} \in \{-1, +1\}^N$ satisfying $H_N^{(t_1)}(\vec{\sigma}^{(1)}) \ge \mu N$ and $H_N^{(t_2)}(\vec{\sigma}^{(2)}) \ge \mu N$, their normalized overlap $R(\vec{\sigma}^{(1)}, \vec{\sigma}^{(2)}) = \frac{1}{N} \langle \vec{\sigma}^{(1)}, \vec{\sigma}^{(2)} \rangle$ satisfies:
  $$R(\vec{\sigma}^{(1)}, \vec{\sigma}^{(2)}) \notin (\nu_1, \nu_2),$$
  and when $t_1 = 0, t_2 = 1$ (independent instances), $R(\vec{\sigma}^{(1)}, \vec{\sigma}^{(2)}) \le \nu_1$.
- **Branching-OGP & Extended Parisi $\mathrm{ALG}$ (`[elalaoui2021optimization]`, `[huang2025tight]`)**: For mixed $p$-spin model with covariance $\xi(s) = \sum_{p \ge 2} c_p^2 s^p$, the algorithmic threshold achieved by IAMP and matched by branching-OGP is:
  $$\mathrm{ALG} = \inf_{\gamma \in \mathcal{U}} \int_0^1 \sqrt{\xi''(q)}\,\gamma(q)\,dq + \text{Parisi PDE boundary terms},$$
  strictly below $\mathrm{OPT}$ whenever the full Parisi measure fails to be continuous on $[0, 1]$ (i.e., when replica symmetry breaking exhibits a gap!).

### 7. Baseline Replication Task
Audit and execute `IsingSpinGlass`, `SpinGlassThermodynamics`, `FactorGraphBP`, `SurveyPropagationKSAT`, and `MoserTardosLLL` in [`03-beyond-tda/branches/11-statistical-physics-and-random-structures/statistical_physics_and_random_structures.py`](../../03-beyond-tda/branches/11-statistical-physics-and-random-structures/statistical_physics_and_random_structures.py):
1. Run `IsingSpinGlass` and `SurveyPropagationKSAT` across increasing clause density $\alpha = m/n \in [3.0, 4.3]$ for random 3-SAT and observe empirically how local Belief Propagation / Moser–Tardos resampling (`MoserTardosLLL`) converges rapidly in the replica-symmetric low-density phase but stalls once clusters shatter above the algorithmic threshold!
2. Compute exact partition functions and overlap histograms $P(R) = \Pr[R(\vec{\sigma}, \vec{\sigma}') = q]$ on small Sherrington–Kirkpatrick / 3-spin instances ($N \le 16$) via `IsingSpinGlass`.

### 8. Theoretical Proof/Derivation Task
1. **First-Moment vs. Second-Moment Pair-Counting Proof of 2-OGP (`[gamarnik-ogp-2021]`)**: In the random $p$-spin glass ($p \ge 4$) or sparse random $d$-regular Maximum Independent Set problem:
   - Compute the expected number of pairs $(\vec{\sigma}^{(1)}, \vec{\sigma}^{(2)})$ at overlap $R(\vec{\sigma}^{(1)}, \vec{\sigma}^{(2)}) = \rho \in (0, 1)$ both achieving energy $\ge \mu N$: $\mathbb{E}[N_2(\mu, \rho)] = \binom{N}{((1+\rho)/2)N} 2^N \Pr[H^{(t_1)}(\vec{\sigma}^{(1)}) \ge \mu N, H^{(t_2)}(\vec{\sigma}^{(2)}) \ge \mu N]$.
   - Prove that for $\mu \in (\mu_{\mathrm{OGP}}, \mathrm{OPT})$, the binary entropy + bivariate Gaussian tail exponent $\Psi(\mu, \rho)$ is **strictly negative** on an interior interval $\rho \in (\nu_1, \nu_2)$, which by Markov's inequality + union bound over an $\varepsilon$-net of $t_1, t_2 \in [0, 1]$ implies $(\mu, \nu_1, \nu_2)$-OGP with high probability!
2. **Topological Intermediate-Value Obstruction Against Stable Algorithms (`[gamarnik2017limits]`, `[gamarnik-ogp-2021]`)**: Let $\mathcal{A}$ be any algorithm mapping disorder $J \mapsto \mathcal{A}(J) \in [-1, 1]^N$ that is $(L, \delta)$-stable along the interpolated path $J^{(t)}$ ($\|\mathcal{A}(J^{(t_{k+1})}) - \mathcal{A}(J^{(t_k)})\|_2 / \sqrt{N} < (\nu_2 - \nu_1)/2$). Prove via the discrete Intermediate Value Theorem on $g(t) = R(\mathcal{A}(J^{(0)}), \mathcal{A}(J^{(t)}))$ that because $g(0) = 1 > \nu_2$ and $g(1) \le \nu_1$, there must exist a step $t^*$ where $g(t^*) \in (\nu_1, \nu_2)$, contradicting $(\mu, \nu_1, \nu_2)$-OGP and proving $\mathcal{A}$ cannot achieve energy $\ge \mu N$!
3. **Why Algebraic Algorithms Bypass OGP on Random $k$-XOR-SAT (`[gamarnik-ogp-2021]`)**: Prove that random $k$-XOR-SAT ($k \ge 3$) at densities $\alpha \in (\alpha_{\mathrm{cond}}, 1)$ exhibits OGP in its solution space, yet **Gaussian elimination over $\mathbb{F}_2$** solves it in $O(N^3)$ time! Pinpoint why Gaussian elimination over $\mathbb{F}_2$ violates the OGP stability hypothesis (a single flipped bit in $J$ alters $O(N)$ output bits).

### 9. Algorithmic Implementation Task
Create a standalone pure Python 3 stdlib module `ogp_and_spin_glass_lab.py` (using only `math`, `random`, `collections`, `itertools`, `time`):
1. `class InterpolatedPSpinLandscape`: Constructs exact $p$-spin ($p \in \{2, 3, 4\}$) and sparse $d$-regular Independent Set interpolated paths $J^{(t)} = \sqrt{1-t}\,J^{(0)} + \sqrt{t}\,J^{(1)}$ ($N \le 18$), exhaustively enumerates all $2^N$ states above threshold $\mu N$, computes the empirical pairwise overlap spectrum $\{R(\vec{\sigma}^{(1)}, \vec{\sigma}^{(2)})\}$, and detects the exact forbidden OGP gap $(\nu_1, \nu_2)$!
2. `class IncrementalAMPSolver`: Pure-Python implementation of discrete/continuous **Approximate Message Passing (AMP) / IAMP** (`[elalaoui2021optimization]`) with Onsager reaction term vs. greedy Glauber dynamics on $N \in [30, 120]$ Sherrington–Kirkpatrick ($p=2$, no OGP gap!) and 3-spin / 4-spin glasses ($p \ge 3$, OGP gap!).
3. `def trace_interpolated_stability_barrier(landscape, solver_fn, num_steps=40)`: Evaluates a candidate solver $\mathcal{A}(J^{(t_k)})$ across a fine grid $0 = t_0 < t_1 < \dots < t_M = 1$, measuring step-to-step overlap jumps $|R(\mathcal{A}(J^{(0)}), \mathcal{A}(J^{(t_k)}))|$ versus the OGP forbidden zone $(\nu_1, \nu_2)$.

### 10. Experimental Protocol
1. **Exact Overlap Histogram & Bimodality Transition ($N = 16, p \in \{2, 3, 4\}$)**:
   - Sweep energy threshold $\mu / \mathrm{OPT} \in \{0.60, 0.75, 0.88, 0.95\}$ across 30 random disorder pairs $(J^{(0)}, J^{(1)})$ and record the distribution of cross-overlaps and self-overlaps, contrasting $p=2$ (unimodal/continuous overlap) against $p=4$ (bimodal overlap with an empty gap $(\nu_1, \nu_2)$!).
2. **Interpolated Path Trajectory Tracking ($N = 64$)**: Run `IncrementalAMPSolver`, Simulated Annealing (`IsingSpinGlass`), and Local Greedy Ascent along 40 interpolation steps $t \in [0, 1]$ to observe where stable trajectories either drop below $\mu_{\mathrm{OGP}}$ or experience discontinuous chaos jumps.

### 11. Evaluation Metrics
1. **Empirical OGP Gap Width**: Measured empty overlap interval $\nu_2(\mu) - \nu_1(\mu)$ as a function of energy threshold $\mu$ and degree $p$.
2. **Algorithmic Energy Ratio**: Achieved energy $H_N(\mathcal{A}(J)) / (N \cdot \mathrm{OPT})$ for IAMP, Simulated Annealing, and Local Search vs. theoretical $\mathrm{ALG}/\mathrm{OPT}$.
3. **Interpolation Continuity Modulus**: Maximum overlap jump $\max_k |R(\mathcal{A}(J^{(t_{k+1})}), \mathcal{A}(J^{(t_k)})) - 1|$ along the path $t \in [0, 1]$.

### 12. Expected Failure Modes and Subtleties
1. **Missing Onsager Reaction Term in AMP**: Omitting the Onsager memory correction in iterative message passing causes self-feedback amplification on dense Gaussian couplings $J_{ij}$, failing to converge even in the replica-symmetric regime!
2. **Finite-Size Fluctuations Smearing the OGP Gap at Small $N$**: At $N \le 12$, variance $O(1/\sqrt{N})$ partially populates $(\nu_1, \nu_2)$ unless $p \ge 4$ or multi-copy $m$-OGP ($m \ge 3$ correlated instances) is measured.
3. **Confusing Worst-Case NP-Hardness with Average-Case OGP**: OGP is a statement about high-probability geometric disconnection of near-optima over a random distribution, which neither implies nor is implied by $\mathrm{P} \ne \mathrm{NP}$.

### 13. Extension/Generalization Question
Explain how **Huang and Sellke** (`[huang2025tight]`, FOCS 2022 / CPAM 2025) upgrade 2-instance path-OGP to **branching-OGP** over an infinite-depth ultrametric tree of correlated disorder instances to match the exact extended Parisi value $\mathrm{ALG}$ (`[elalaoui2021optimization]`), and analyze what open obstacles prevent extending OGP lower bounds from Lipschitz / low-degree-polynomial algorithms to *all* polynomial-time algorithms on random $k$-SAT and planted clique ([Level 6 Dossier 17](../open-problems/level-6-frontier-dossiers.md#dossier-17-the-statistical-to-computational-gap-and-overlap-gap-property-universality)).

### 14. Expected Deliverables
1. Complete proofs of the first-moment pair-counting 2-OGP bound, intermediate-value stability obstruction, and $k$-XOR-SAT Gaussian elimination instability explanation.
2. Pure Python 3 stdlib module `ogp_and_spin_glass_lab.py` with exact overlap gap detectors, IAMP solver, and stability path trackers.
3. Empirical report contrasting $p=2$ (SK model) vs. $p=4$ spin-glass overlap histograms and algorithmic energy plateaus.

### 15. What Should Not Be Reinvented
- Reuse `IsingSpinGlass`, `SpinGlassThermodynamics`, `FactorGraphBP`, `SurveyPropagationKSAT`, and `MoserTardosLLL` from [`03-beyond-tda/branches/11-statistical-physics-and-random-structures/statistical_physics_and_random_structures.py`](../../03-beyond-tda/branches/11-statistical-physics-and-random-structures/statistical_physics_and_random_structures.py).
- Do not depend on `numpy`, `scipy`, `torch`, or external scientific libraries.

---

<a id="assignment-18"></a>
## Assignment 18: Equality Saturation (E-Graphs), Treewidth-Parameterized Extraction, and Polyhedral Farkas Scheduling

### 1. Title
**Deferred-Rebuilding Equality Saturation (`egg`), Treewidth-Parameterized Minimum-Cost DAG Extraction, and Affine Farkas Polyhedral Loop Scheduling**

### 2. Research Area and Branch
- **Primary Branch**: [`Branch 20 — Compilers, Polyhedral Scheduling & Equality Saturation`](../../03-beyond-tda/branches/20-compilers-and-polyhedral-optimization/compilers_and_polyhedral.py) (`03.20`)
- **Cross-Cutting Stage 01/02/03/04 Connections**: [`01-core-tda/linear-programming/`](../../01-core-tda/linear-programming/README.md), [`02-advanced-tda/parameterized-algorithms-and-treewidth/`](../../02-advanced-tda/parameterized-algorithms-and-treewidth/README.md), [`03-beyond-tda/branches/06-formal-verification-and-program-logics/`](../../03-beyond-tda/branches/06-formal-verification-and-program-logics/README.md), [`03-beyond-tda/branches/21-information-retrieval-and-vector-search/`](../../03-beyond-tda/branches/21-information-retrieval-and-vector-search/ir_and_vector_search.py), [`03-beyond-tda/branches/23-scientific-computing-and-pde-solvers/`](../../03-beyond-tda/branches/23-scientific-computing-and-pde-solvers/scicomp_and_pde_solvers.py), and [`Level 6 Dossier 18`](../open-problems/level-6-frontier-dossiers.md#dossier-18-parameterized-complexity-of-optimal-e-graph-extraction-and-non-affine-polyhedral-compilation)

### 3. Prerequisites
- [`00-prerequisites/data-structures/`](../../00-prerequisites/data-structures/README.md): Disjoint-Set Union-Find with path compression and rank, hash consing, and directed acyclic graphs.
- [`01-core-tda/linear-programming/`](../../01-core-tda/linear-programming/README.md): Farkas' Lemma, strong LP duality, and Integer Linear Programming (ILP).
- [`02-advanced-tda/parameterized-algorithms-and-treewidth/`](../../02-advanced-tda/parameterized-algorithms-and-treewidth/README.md): Tree decompositions, nice tree decompositions (Leaf, Introduce, Forget, Join bags), and fixed-parameter tractable (FPT) dynamic programming.

### 4. Problem Context
Modern optimizing compilers for machine-learning tensor graphs (XLA, MLIR, TVM) and hardware synthesis face two classic intractability walls: (1) **the phase-ordering problem** in destructive term rewriting (applying rule $A \to B$ can destroy the pattern needed for a more profitable rule $C \to D$), and (2) **polyhedral loop scheduling** across nested affine iteration spaces. Tate, Stepp, Tatlock, and Lerner (`[tate2009equality]`, POPL 2009) introduced **Equality Saturation**, storing all equivalent program terms simultaneously inside an **E-graph** (extending Nelson–Oppen congruence closure `[nelson-oppen-1979]`, `[nelson1980fast]`). Willsey et al. (`[willsey2021egg]`, POPL 2021) achieved orders-of-magnitude speedups in **`egg`** via *deferred amortized congruence rebuilding*, and Zhang et al. (`[zhang2023better]`, PLDI 2023) unified Datalog with equality saturation in **`egglog`**. However, extracting a minimum-cost **DAG** (accounting for shared common subexpressions rather than tree cost) from a saturated E-graph is **NP-hard**! Meanwhile, for loop nest parallelization and locality tiling, Feautrier (`[feautrier1992some]`, IJPP 1992) and Bondhugula et al. (`[bondhugula2008practical]`, PLDI 2008, **Pluto**) demonstrated that the **Affine Farkas Lemma** reduces universally quantified affine causality constraints $\forall (\vec{i}, \vec{j}) \in \mathcal{P}_{S \to T}: \Theta_T(\vec{j}) - \Theta_S(\vec{i}) \ge 1$ over integer polyhedra into finite linear/integer programs!

### 5. Required Reading List
1. **`[nelson1980fast]`**: Greg Nelson and Derek C. Oppen (1980). *Fast Decision Procedures Based on Congruence Closure*. Journal of the ACM (J. ACM), Vol. 27, No. 2, pp. 356–364. DOI: [`10.1145/322186.322198`](https://doi.org/10.1145/322186.322198).
2. **`[cytron1991efficiently]`**: Ron Cytron, Jeanne Ferrante, Barry K. Rosen, Mark N. Wegman, and F. Kenneth Zadeck (1991). *Efficiently Computing Static Single Assignment Form and the Control Dependence Graph*. ACM Transactions on Programming Languages and Systems (TOPLAS), Vol. 13, No. 4, pp. 451–490. DOI: [`10.1145/115372.115320`](https://doi.org/10.1145/115372.115320).
3. **`[chaitin1981register]`**: Gregory J. Chaitin, Marc A. Auslander, Ashok K. Chandra, John Cocke, Martin E. Hopkins, and Peter W. Markstein (1981). *Register Allocation via Coloring*. Computer Languages, Vol. 6, No. 1, pp. 47–57. DOI: [`10.1016/0096-0551(81)90048-5`](https://doi.org/10.1016/0096-0551(81)90048-5).
4. **`[feautrier1992some]`**: Paul Feautrier (1992). *Some Efficient Solutions to the Affine Scheduling Problem, Part I: One-Dimensional Time & Part II: Multidimensional Time*. International Journal of Parallel Programming, Vol. 21, No. 5–6, pp. 313–347 & 389–420. DOI: [`10.1007/BF01407835`](https://doi.org/10.1007/BF01407835).
5. **`[bondhugula2008practical]`**: Uday Bondhugula, Albert Hartono, J. Ramanujam, and P. Sadayappan (2008). *A Practical Automatic Polyhedral Parallelizer and Locality Optimizer*. Proceedings of the 29th ACM SIGPLAN Conference on Programming Language Design and Implementation (PLDI 2008), pp. 101–113. DOI: [`10.1145/1375581.1375595`](https://doi.org/10.1145/1375581.1375595).
6. **`[tate2009equality]`**: Ross Tate, Michael Stepp, Zachary Tatlock, and Sorin Lerner (2009). *Equality Saturation: A New Approach to Optimization*. Proceedings of the 36th Annual ACM SIGPLAN-SIGACT Symposium on Principles of Programming Languages (POPL 2009), pp. 264–276. DOI: [`10.1145/1480881.1480915`](https://doi.org/10.1145/1480881.1480915), arXiv: [`1012.1802`](https://arxiv.org/abs/1012.1802).
7. **`[willsey2021egg]`**: Max Willsey, Chandrakana Nandi, Yisu Remy Wang, Oliver Flatt, Zachary Tatlock, and Pavel Panchekha (2021). *egg: Fast and Extensible Equality Saturation*. Proceedings of the ACM on Programming Languages (POPL 2021), Vol. 5, Article 23, pp. 1–29. DOI: [`10.1145/3434304`](https://doi.org/10.1145/3434304), arXiv: [`2004.03082`](https://arxiv.org/abs/2004.03082).
8. **`[zhang2023better]`**: Yihong Zhang, Yisu Remy Wang, Oliver Flatt, David Cao, Philip Zucker, Eli Rosenthal, Zachary Tatlock, and Max Willsey (2023). *Better Together: Unifying Datalog and Equality Saturation*. Proceedings of the ACM on Programming Languages (PLDI 2023), Vol. 7, Article 125. DOI: [`10.1145/3591239`](https://doi.org/10.1145/3591239), arXiv: [`2304.04332`](https://arxiv.org/abs/2304.04332).

### 6. Mathematical Formulation
- **E-Graph Congruence Invariant (`[nelson1980fast]`, `[willsey2021egg]`)**: An E-graph $G = (U, M, H)$ maintains a union-find partition $U$ over E-class IDs, an E-class map $M[c]$ of E-nodes $f(c_1, \dots, c_k)$, and a hashcons table $H$. Congruence closure requires that $\mathrm{canonical}(f(c_1, \dots, c_k)) = \mathrm{canonical}(f(c'_1, \dots, c'_k))$ whenever $\mathrm{find}(c_i) = \mathrm{find}(c'_i)$ for all $i$, restored in bulk via `rebuild()` worklists after each rewrite batch.
- **Tree-Cost vs. Sharing-Aware DAG-Cost Extraction**:
  - *Additive Tree Cost* (solvable in polynomial time via Knuth/Bellman–Ford fixed point): $C_{\mathrm{tree}}(c) = \min_{n = f(c_1,\dots,c_k) \in M[c]} \big(\mathrm{cost}(f) + \sum_{i=1}^k C_{\mathrm{tree}}(c_i)\big)$.
  - *Sharing-Aware DAG Cost* (NP-hard via Set Cover / Vertex Cover): Select one representative E-node $n_c \in M[c]$ for each reachable class $c \in S$ (containing root $c_{\mathrm{root}}$) such that the induced subgraph is acyclic and $\sum_{c \in S} \mathrm{cost}(n_c)$ is minimized (each shared class $c \in S$ is paid for **once**!).
- **Affine Farkas Scheduling Lemma (`[feautrier1992some]`, `[bondhugula2008practical]`)**: Given a non-empty dependence polyhedron $\mathcal{P} = \{\vec{z} \in \mathbb{R}^p : A_k \vec{z} + b_k \ge 0 \text{ for } k \in [m]\}$, an affine schedule delay $\Delta(\vec{z}) = \Theta_T(\vec{j}) - \Theta_S(\vec{i}) - 1$ is non-negative everywhere on $\mathcal{P}$ **if and only if** there exist non-negative Farkas multipliers $\lambda_0 \ge 0, \vec{\lambda} \in \mathbb{R}_{\ge 0}^m$ such that:
  $$\Delta(\vec{z}) \equiv \lambda_0 + \sum_{k=1}^m \lambda_k (A_k \vec{z} + b_k),$$
  equating coefficients of each variable $z_r$ and the constant term to eliminate universal quantification $\forall \vec{z} \in \mathcal{P}$!

### 7. Baseline Replication Task
Audit and execute `EGraph`, `ENode`, `nelson_oppen_congruence_closure`, `PolyhedralDomain`, `AffineDependence`, `verify_farkas_certificate`, `synthesize_affine_schedule`, and `check_pluto_tilability` in [`03-beyond-tda/branches/20-compilers-and-polyhedral-optimization/compilers_and_polyhedral.py`](../../03-beyond-tda/branches/20-compilers-and-polyhedral-optimization/compilers_and_polyhedral.py):
1. Verify `EGraph` deferred rebuilding vs. immediate rebuilding on strength-reduction rewrites (`(a * 2) / 2 -> a`, `(x << 1) == x * 2`), and construct an expression with shared sub-DAGs (e.g., `(x + y) * (x + y) + (x + y)`) where bottom-up tree-cost extraction overcounts shared nodes compared to true DAG cost!
2. Run `synthesize_affine_schedule` and `verify_farkas_certificate` on 1D/2D loop kernels (e.g., 1D heat stencil $A[t, i] = A[t-1, i-1] + A[t-1, i] + A[t-1, i+1]$) and verify that the Farkas dual multipliers certify $\Theta(t, i) - \Theta(t-1, i \pm 1) \ge 1$.

### 8. Theoretical Proof/Derivation Task
1. **NP-Hardness & Treewidth-FPT Algorithm for Minimum-Cost E-Graph DAG Extraction (`[tate2009equality]`, `[willsey2021egg]`)**:
   - Prove by direct polynomial-time reduction from **Minimum Set Cover** (or Vertex Cover) that finding an acyclic selection of E-nodes minimizing total deduplicated DAG cost $\sum_{c \in S} \mathrm{cost}(n_c)$ is NP-hard even on acyclic E-graphs of depth 3.
   - Prove that if the E-class incidence graph of an acyclic E-graph has **treewidth** $\mathrm{tw} \le w$, minimum-cost DAG extraction is fixed-parameter tractable (FPT) in time $O^*(2^{O(w \log d)})$ (where $d = \max_c |M[c]|$) via dynamic programming over a nice tree decomposition tracking active class states and selected E-nodes!
2. **Deferred Rebuilding Amortized Invariant (`[willsey2021egg]`)**: Prove formally why deferring upward parent re-canonicalization until the end of a rewrite batch preserves soundness of `find(c1) == find(c2)` during `merge`, and quantify why batch deduplication of the `worklist` reduces redundant congruence repairs from $O(R \cdot |\text{parents}|)$ to $O(|\text{unique dirty classes}|)$ per iteration.
3. **Affine Farkas Coefficient-Matching Derivation & Pluto Tiling Hyperplane Condition (`[feautrier1992some]`, `[bondhugula2008practical]`)**: Derive the exact Farkas linear system $M \vec{\lambda} = \vec{c}_{\Theta}$ for the 2D Gauss–Seidel stencil ($S(i, j)$ depending on $S(i-1, j)$ and $S(i, j-1)$ over $1 \le i, j \le N$), solve for the minimum-latency 1D affine schedule $\Theta(i, j) = i + j - 2$, and prove why two linearly independent schedule hyperplanes $\phi_1, \phi_2$ permit valid rectangular **cache-oblivious/Pluto tiling** if and only if $\phi_k(\vec{j}) - \phi_k(\vec{i}) \ge 0$ for all dependences and $k \in \{1, 2\}$ (`[bondhugula2008practical]`).

### 9. Algorithmic Implementation Task
Build a standalone pure Python 3 stdlib module `egraph_treewidth_and_polyhedral_lab.py` (using only `fractions`, `math`, `collections`, `itertools`, `time`):
1. `class SharingAwareEGraphExtractor`: Implements three E-graph extractors on top of `EGraph` from `compilers_and_polyhedral.py`:
   - `extract_tree_cost_dp()`: Fast $O(|E| \log |V|)$ Knuth/Dijkstra tree-cost baseline.
   - `extract_exact_dag_branch_and_bound()`: Exact minimum-cost deduplicated DAG extractor with cycle-freedom verification (topological ordering witness $t(c) > t(c_i)$) and lower-bound pruning.
   - `extract_treewidth_fpt_dp(tree_decomposition)`: Exact DP over a nice tree decomposition of the E-class dependency graph for bounded-treewidth acyclic E-graphs.
2. `class FarkasMultidimPolyhedralScheduler`: Extends `synthesize_affine_schedule` and `verify_farkas_certificate` from `compilers_and_polyhedral.py` to compute lexicographically positive **multidimensional Feautrier schedules** + **Pluto permutability bands** ($\phi_k(\vec{j}) - \phi_k(\vec{i}) \ge 0$), outputting exact `fractions.Fraction` Farkas dual witnesses $(\lambda_0, \vec{\lambda}) \ge 0$ for each schedule dimension.

### 10. Experimental Protocol
1. **Tree-Cost vs. DAG-Cost Extraction Benchmark**: Construct algebraic/polynomial and matrix-chain E-graphs containing common subexpressions (e.g., Horner vs. expanded polynomials, 2D stencil reuse, and synthetic Set-Cover gadget E-graphs with $|V| \in [10, 40]$ E-classes), comparing `extract_tree_cost_dp`, greedy common-subexpression extraction, `extract_treewidth_fpt_dp`, and `extract_exact_dag_branch_and_bound`.
2. **Deferred vs. Immediate E-Graph Rebuilding Ablation**: Measure hashcons rebuild count and wall-clock runtime across 5–8 saturation iterations on associative/commutative/distributive rules.
3. **Polyhedral Loop Kernel Suite**: Synthesize and verify Farkas schedules and tiling bands for (a) 1D Jacobi stencil, (b) 2D Gauss–Seidel wavefront, and (c) MatMul $(i, j, k)$ loop nests.

### 11. Evaluation Metrics
1. **DAG Cost Savings Ratio**: $1 - \mathrm{Cost}_{\mathrm{DAG}}(E_{\mathrm{exact}}) / \mathrm{Cost}_{\mathrm{DAG}}(E_{\mathrm{tree\text{-}dp}})$ measuring real deduplicated operation savings when common subexpressions are shared.
2. **Deferred Rebuild Speedup**: Ratio of total upward `repair()` operations under immediate congruence closure vs. deferred batch `rebuild()`.
3. **Farkas Certificate Exactness**: $100\%$ exact rational polynomial identity match $\Delta(\vec{z}) \equiv \lambda_0 + \sum_k \lambda_k (A_k \vec{z} + b_k)$ with $\lambda_k \ge 0$.

### 12. Expected Failure Modes and Subtleties
1. **Cyclic Extraction Trap in E-Graphs with Self-Equivalences**: Rewrite rules like $x \to x + 0$ create cycles inside an E-class; a DAG extractor that checks only local E-node costs without enforcing a strict topological rank $r(c) > \max_i r(c_i)$ among selected representatives can select a self-referential cycle of cost 0!
2. **Tree-Cost Greedy Blindness to Diamond Sharing**: In a diamond E-graph where expression $A$ uses $(S, S)$ (cost 4 if shared, 7 if unshared) while expression $B$ uses $(U_1, U_2)$ (cost 6 unshared), bottom-up tree-cost DP picks $B$ ($6 < 7$) even though $A$'s true deduplicated DAG cost is $4 < 6$!
3. **Farkas Lemma Inapplicability on Empty Dependence Polyhedra**: Farkas' Lemma holds only when the dependence domain $\mathcal{P}_{S \to T}$ is **non-empty**; applying Farkas dualization to a vacuously empty dependence polyhedron adds spurious constraints that make valid schedules appear infeasible!

### 13. Extension/Generalization Question
Analyze the theoretical complexity of unifying **Equality Saturation (E-graphs)** and **Polyhedral Affine Scheduling** in a single tensor-compiler pass, and compare how this structural barrier parallels the applied algorithmic frontiers in **Graph-Based Vector ANN (`[indyk2023worstcase]`, Branch 21)** and **High-Wavenumber Indefinite Multigrid PDE Preconditioning (`[xu2017algebraic]`, Branch 23)**: specifically, can optimal sharing-aware E-graph DAG extraction be solved in $O^*(c^{\mathrm{tw}})$ single-exponential FPT time on **cyclic** E-graphs, and how do non-affine data-dependent sparse loop bounds break the Affine Farkas Lemma ([Level 6 Dossier 18](../open-problems/level-6-frontier-dossiers.md#dossier-18-parameterized-complexity-of-optimal-e-graph-extraction-and-non-affine-polyhedral-compilation))?

### 14. Expected Deliverables
1. Complete proofs of NP-hardness of DAG E-graph extraction, treewidth-FPT DP correctness, deferred rebuilding soundness, and Affine Farkas coefficient matching.
2. Pure Python 3 stdlib module `egraph_treewidth_and_polyhedral_lab.py` with tree-cost vs. exact DAG extraction tests, cyclic E-graph cycle-prevention tests, and rational Farkas schedule verifiers.
3. Empirical report quantifying deduplicated DAG savings and deferred-rebuilding speedups.

### 15. What Should Not Be Reinvented
- Reuse `ENode`, `EGraph`, `nelson_oppen_congruence_closure`, `LinearInequality`, `PolyhedralDomain`, `AffineDependence`, `verify_farkas_certificate`, `solve_lp_fraction`, `synthesize_affine_schedule`, `synthesize_multidim_schedule`, and `check_pluto_tilability` from [`03-beyond-tda/branches/20-compilers-and-polyhedral-optimization/compilers_and_polyhedral.py`](../../03-beyond-tda/branches/20-compilers-and-polyhedral-optimization/compilers_and_polyhedral.py).
- Do not depend on `z3`, `egglog`, `islpy`, `scipy`, or external ILP solvers.
