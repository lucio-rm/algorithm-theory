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
Audit and replicate the existing pure-Python baselines in [`03-beyond-tda/branches/15-randomized-numerical-linear-algebra/randomized_nla.py`](../../03-beyond-tda/branches/15-randomized-numerical-linear-algebra/randomized_nla.py), specifically `CountSketch`, `SubsampledRandomizedHadamardTransform`, and `RandomizedSVD`. Verify experimentally on dense and sparse synthetic matrices ($m = 200, n = 80, k = 6$) that:
1. `RandomizedSVD` with $q = 0$ achieves the Halko-Martinsson-Tropp expected error bound $(1 + \sqrt{k/(p-1)})\|A - A_k\|_F$, and subspace power iterations ($q = 1, 2$) suppress flat-spectrum tail amplification.
2. `CountSketch` with $s = 1$ nonzero per column executes in $O(\text{nnz}(A))$ scalar updates without densifying sparse coordinate lists.

### 8. Theoretical Proof/Derivation Task
1. **Second-Moment OSE Proof for Sparse Hashing**: Prove cleanly that a CountSketch matrix $S \in \mathbb{R}^{r \times m}$ with $s = 1$ nonzero per column, 4-wise independent signs $\sigma_i \in \{-1, +1\}$, and pairwise independent bucket hashes $h: [m] \to [r]$ satisfies $\mathbb{E}[\|U^\top S^\top S U - I_d\|_F^2] \le \frac{2 d^2}{r}$ for any orthonormal $U \in \mathbb{R}^{m \times d}$. Deduce via Markov's inequality that $r = O(d^2 / (\varepsilon^2 \delta))$ suffices for an $(\varepsilon, \delta, d)$-OSE.
2. **Reduction from Sketching to $(1 + \varepsilon)$-Frobenius Low-Rank Approximation**: Using the Projection-Cost Preservation / AMM + OSE decomposition of `[clarkson2013low]` and `[woodruff2014sketching]`, prove that if $S$ is an $(\varepsilon_0, \delta, k)$-OSE for $\text{col}(A_k)$ and simultaneously satisfies $(\sqrt{\varepsilon/k}, \delta)$-AMM with $(A - A_k)$ and $U_k$, then projecting $A$ onto $\text{rowspan}(SA)$ (or solving $\min_{\text{rank}(X) \le k} \|SA - SX\|_F$ via a second right sketch $R$) yields $\|A - \tilde{A}_k\|_F \le (1 + O(\varepsilon))\|A - A_k\|_F$.
3. **Deterministic Contrast (Frequent Directions)**: Derive the invariant of Ghashami, Liberty, Phillips, and Woodruff (SICOMP 2016) showing that shrinking squared singular values by $\sigma_\ell^2$ on an $\ell$-row sketch yields $\|A^\top A - B^\top B\|_2 \le \frac{1}{\ell - k}\|A - A_k\|_F^2$ deterministically in $O(mn\ell)$ time, and pinpoint why this violates input-sparsity $O(\text{nnz}(A))$ time when $k$ grows slowly with $n$.

### 9. Algorithmic Implementation Task
Implement a standalone pure Python 3 standard-library module `sparse_randnla_lab.py` (using only `math`, `random`, `collections`, `time`) representing sparse matrices natively in Compressed Sparse Row / coordinate dictionary format `(m, n, entries)` without instantiating dense $m \times n$ arrays for sparse inputs:
1. `class OSNAPSketch`: Supports configurable column sparsity $s \in [1, r]$ using deterministic 4-wise independent hash evaluations (via degree-3 polynomials over a Mersenne prime $\mathbb{F}_p$, $p = 2^{61}-1$) and block-partitioned buckets of size $r/s$.
2. `def sparse_countsketch_low_rank(sparse_A, k, r_sketch, s_sparsity=1, oversample=10, seed=42) -> Tuple[List[List[float]], List[float], List[List[float]]]`: Implements the two-sided Clarkson-Woodruff / Woodruff input-sparsity low-rank solver: compute $S A$ in $O(s \cdot \text{nnz}(A))$ time, apply a second sketch $R$ on the right (or dense QR/Jacobi eigensolver on the $r_{\text{sketch}} \times n$ sketch via `qr_decomposition` and `jacobi_symmetric_eigen` imported from `randomized_nla.py`), and reconstruct the rank-$k$ factors.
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
- Reuse `dot_product`, `frobenius_norm`, `qr_decomposition`, `jacobi_symmetric_eigen`, `CountSketch`, and `RandomizedSVD` from [`03-beyond-tda/branches/15-randomized-numerical-linear-algebra/randomized_nla.py`](../../03-beyond-tda/branches/15-randomized-numerical-linear-algebra/randomized_nla.py) as the dense small-sketch linear algebra kernel and comparison baselines.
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
- [`03-beyond-tda/information-theory/`](../../03-beyond-tda/information-theory/README.md): Shannon entropy, chain rule, submodularity of entropy, Shearer's lemma.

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
- **Cross-Cutting Stage 01/02/04 Connections**: [`01-core-tda/dynamic-programming/`](../../01-core-tda/dynamic-programming/README.md), [`02-advanced-tda/fine-grained-complexity/`](../../02-advanced-tda/fine-grained-complexity/README.md), [`03-beyond-tda/information-theory/`](../../03-beyond-tda/information-theory/README.md), and [`Level 6 Dossier 4`](../open-problems/level-6-frontier-dossiers.md#dossier-4-subquadratic-exact-edit-distance-and-pangenome-alignment-vs-seth)

### 3. Prerequisites
- [`01-core-tda/dynamic-programming/`](../../01-core-tda/dynamic-programming/README.md): Needleman-Wunsch, Smith-Waterman, DAG topological shortest paths.
- [`02-advanced-tda/fine-grained-complexity/`](../../02-advanced-tda/fine-grained-complexity/README.md): Orthogonal Vectors (OV), Strong Exponential Time Hypothesis (SETH), and Backurs-Indyk edit distance hardness.
- [`03-beyond-tda/information-theory/`](../../03-beyond-tda/information-theory/README.md): Empirical entropy $H_k(T)$, run-length encoding, prefix sums and rank/select bitvectors.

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
Replicate and stress-test `DeBruijnGraph`, `burrows_wheeler_transform`, `inverse_bwt`, and `FMIndex` in [`03-beyond-tda/branches/18-computational-biology-and-genomics/computational_genomics.py`](../../03-beyond-tda/branches/18-computational-biology-and-genomics/computational_genomics.py):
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
2. Pure Python 3 stdlib module `pangenome_rindex_lab.py` with automated equivalence unit tests against `computational_genomics.py`.
3. Empirical report comparing $O(r)$ memory scaling, `locate` correctness, and DAG vs. seeded pangenome alignment performance.

### 15. What Should Not Be Reinvented
- Reuse `DeBruijnGraph`, `burrows_wheeler_transform`, `inverse_bwt`, and `FMIndex` from [`03-beyond-tda/branches/18-computational-biology-and-genomics/computational_genomics.py`](../../03-beyond-tda/branches/18-computational-biology-and-genomics/computational_genomics.py) as verification oracles and baseline structures.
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
Inspect and run `SubmodularFunction`, `SetCoverageFunction`, `FacilityLocationFunction`, `greedy_submodular_maximization`, and `lazy_greedy_submodular_maximization` in [`03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/submodular_optimization.py`](../../03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/submodular_optimization.py). Construct an explicit **partition matroid** instance (two parts $V_1, V_2$, selecting at most $1$ element per part) showing that the discrete greedy algorithm returns only $\frac{1}{2}\text{OPT} + \varepsilon$ while a fractional solution in $P(\mathcal{M})$ captures $(1 - 1/e)\text{OPT}$.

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
- Reuse `SubmodularFunction`, `SetCoverageFunction`, `FacilityLocationFunction`, `greedy_submodular_maximization`, and `lazy_greedy_submodular_maximization` from [`03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/submodular_optimization.py`](../../03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/submodular_optimization.py).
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
- **Cross-Cutting Stage 01/03/04 Connections**: [`01-core-tda/reductions-and-complexity/`](../../01-core-tda/reductions-and-complexity/README.md), [`03-beyond-tda/computability-theory/`](../../03-beyond-tda/computability-theory/README.md), [`04-research-frontier/frontier_replications.py`](../frontier_replications.py), and [`Level 6 Dossier 8`](../open-problems/level-6-frontier-dossiers.md#dossier-8-eliminating-catalytic-space-cl--l-and-cbpl--cl-extensions)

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
- Reuse `CatalyticRegisterMachine` and `catalytic_tree_eval_node` from [`04-research-frontier/frontier_replications.py`](../frontier_replications.py) and Turing machine primitives from [`03-beyond-tda/computability-theory/turing_machine.py`](../../03-beyond-tda/computability-theory/turing_machine.py).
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
- **Cross-Cutting Stage 01/03/04 Connections**: [`01-core-tda/randomized-algorithms/`](../../01-core-tda/randomized-algorithms/README.md), [`03-beyond-tda/information-theory/`](../../03-beyond-tda/information-theory/README.md), and [`04-research-frontier/research-papers/README.md`](../research-papers/README.md)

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
- **Cross-Cutting Stage 02/03/04 Connections**: [`03-beyond-tda/information-theory/`](../../03-beyond-tda/information-theory/README.md), [`03-beyond-tda/branches/04-quantum-computation-and-information/`](../../03-beyond-tda/branches/04-quantum-computation-and-information/README.md), and [`04-research-frontier/research-papers/paper-reading-notes.md`](../research-papers/paper-reading-notes.md)

### 3. Prerequisites
- [`03-beyond-tda/information-theory/`](../../03-beyond-tda/information-theory/README.md): Classical linear codes $[n, k, d]$, parity-check matrices $H$, Tanner graphs, and Sipser-Spielman expander codes (`Sipser & Spielman`, IEEE TIT 1996).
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
