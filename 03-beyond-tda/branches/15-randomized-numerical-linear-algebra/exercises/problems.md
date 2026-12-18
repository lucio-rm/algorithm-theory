# Randomized Numerical Linear Algebra — Standardized Exercise Set (`problems.md`)

**Branch**: `03-beyond-tda/branches/15-randomized-numerical-linear-algebra`  
**Companion Implementation**: `../randomized_linear_algebra.py`  
**Distribution**: Exactly 7 problems across the 7-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 1, `Level 3`: 1, `Level 4`: 1, `Level 5`: 1, `Level 6`: 1).  
**Instructions**: Attempt each problem independently and record derivations in `workspace/my-solutions/03-beyond-tda/` before consulting [`hints.md`](hints.md) and [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Johnson-Lindenstrauss Random Projection Distance Preservation
- **Difficulty**: `Level 0`
- **Problem Focus**: Verify the Johnson-Lindenstrauss projection lemma empirically on explicit small-dimensional vectors and prove unbiased distance preservation.
- **Audit Criteria**: Gaussian random matrix generation $\Pi_{ij} \sim \mathcal{N}(0, 1/k)$, expectation proof $\mathbb{E}[\|\Pi x\|_2^2] = \|x\|_2^2$, chi-squared concentration, and numerical distortion evaluation.
- **Statement**:
  Let $u = (1, 0, 0, \dots, 0)^T \in \mathbb{R}^d$ and $v = (0, 1, 0, \dots, 0)^T \in \mathbb{R}^d$ with $d = 100$, giving squared Euclidean distance $\|u - v\|_2^2 = 2.0$. Let $x = u - v$.
  Construct a random projection matrix $\Pi \in \mathbb{R}^{k \times d}$ ($k = 50$) with i.i.d. Gaussian entries $\Pi_{ij} \sim \mathcal{N}(0, 1/k)$.
  1. Prove that for any coordinate $y_i = (\Pi x)_i$, $y_i \sim \mathcal{N}(0, \|x\|_2^2 / k)$, and that the scaled norm $k \|\Pi x\|_2^2 / \|x\|_2^2$ is distributed as a chi-squared random variable $\chi^2(k)$.
  2. Prove that $\mathbb{E}[\|\Pi u - \Pi v\|_2^2] = \|u - v\|_2^2$, establishing that Gaussian random projection is strictly unbiased.
  3. Derive the Chernoff concentration bound showing that for target distortion $\varepsilon \in (0, 1)$ and failure probability $\delta$, choosing $k \ge 8 \varepsilon^{-2} \ln(2/\delta)$ guarantees $(1-\varepsilon)\|u-v\|_2^2 \le \|\Pi u - \Pi v\|_2^2 \le (1+\varepsilon)\|u-v\|_2^2$ with probability at least $1-\delta$.
  4. Implement the random projection in Python and verify that the projected distance between $u$ and $v$ falls within $[(1-\varepsilon)\|u-v\|_2^2, (1+\varepsilon)\|u-v\|_2^2]$ for $\varepsilon = 0.5$.

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Count-Sketch Streaming Operator
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement the Count-Sketch streaming hash matrix and verify unbiasedness of the inner product estimator with variance bounded by $O(1/k)$.
- **Audit Criteria**: 2-universal hash mapping $h: [d] \to [k]$, Rademacher sign hash $s: [d] \to \{-1, +1\}$, inner product expectation proof $\mathbb{E}[\langle S u, S v \rangle] = \langle u, v \rangle$, variance bound $\text{Var}(\langle S u, S v \rangle) \le \frac{2}{k} \|u\|_2^2 \|v\|_2^2$, and $O(\text{nnz}(x))$ streaming execution.
- **Statement**:
  For two vectors $u, v \in \mathbb{R}^d$, Count-Sketch uses a 2-universal hash function $h: [d] \to [k]$ and a sign hash $s: [d] \to \{-1, +1\}$ with $\mathbb{P}(s(i) = \pm 1) = 1/2$. The sketch $S x \in \mathbb{R}^k$ accumulates coordinates via $(S x)_b = \sum_{i: h(i)=b} s(i) x_i$.
  1. Expand the inner product $\langle S u, S v \rangle = \sum_{b=1}^k (S u)_b (S v)_b$ into double summation form, and prove that $\mathbb{E}[\langle S u, S v \rangle] = \langle u, v \rangle$ by showing that off-diagonal terms vanish in expectation under pairwise sign independence.
  2. Prove that the variance of the inner product estimate satisfies $\text{Var}(\langle S u, S v \rangle) = \frac{1}{k} (\|u\|_2^2 \|v\|_2^2 + \langle u, v \rangle^2) \le \frac{2}{k} \|u\|_2^2 \|v\|_2^2$.
  3. Analyze the streaming time complexity: explain why sketching a sparse vector $x$ takes $\Theta(\text{nnz}(x))$ time and $\Theta(k)$ auxiliary space.
  4. Write a Python verification function that computes repeated Count-Sketch inner products between test vectors and asserts that the empirical average converges to $\langle u, v \rangle$ within $20\%$ relative error.

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Exercise 3: Subsampled Randomized Hadamard Transform (SRHT) Fast Butterfly
- **Difficulty**: `Level 2`
- **Problem Focus**: Implement the Fast Walsh-Hadamard Transform butterfly and construct the Subsampled Randomized Hadamard Transform (SRHT) operator for $O(d \log d)$ dimension reduction.
- **Audit Criteria**: Recursive definition of normalized Walsh-Hadamard matrix $H_d$, orthogonality proof $H_d^T H_d = I_d$, Rademacher diagonal signing, uniform subsampling with scaling $\sqrt{d/k}$, expectation proof $\mathbb{E}[\|\Pi x\|_2^2] = \|x\|_2^2$, and $O(d \log d)$ butterfly implementation.
- **Statement**:
  Let $d = 2^p$ for integer $p \ge 1$. The normalized Walsh-Hadamard matrix $H_d \in \mathbb{R}^{d \times d}$ is defined recursively by:
  $$H_d = \frac{1}{\sqrt{2}} \begin{pmatrix} H_{d/2} & H_{d/2} \\ H_{d/2} & -H_{d/2} \end{pmatrix}, \quad H_1 = (1)$$
  The Subsampled Randomized Hadamard Transform (SRHT) matrix is defined as $\Pi = \sqrt{\frac{d}{k}} S H_d D \in \mathbb{R}^{k \times d}$, where $D \in \mathbb{R}^{d \times d}$ is a diagonal matrix of i.i.d. Rademacher random variables $D_{ii} \in \{-1, +1\}$, $H_d$ is the Walsh-Hadamard matrix, and $S \in \mathbb{R}^{k \times d}$ samples $k$ distinct coordinates uniformly at random.
  1. Prove by induction that $H_d$ is symmetric and orthonormal: $H_d^T H_d = I_d$, and conclude that $\|H_d D x\|_2 = \|x\|_2$ for any $x \in \mathbb{R}^d$.
  2. Explain the coherence-flattening property: why does multiplying by $H_d D$ transform any coordinate-concentrated vector (e.g., standard basis vector $e_1$) into a dense vector where $\max_i |(H_d D x)_i| \le O(\sqrt{\log(d)/d}) \|x\|_2$ with high probability?
  3. Prove that the subsampled projection is unbiased: $\mathbb{E}[\|\Pi x\|_2^2] = \|x\|_2^2$.
  4. Implement the in-place Fast Walsh-Hadamard Transform (FWHT) butterfly algorithm in Python running in $\Theta(d \log d)$ time, compose it with diagonal signing $D$ and subsampling $S$, and verify that the sketch preserves norm on test vectors.

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Exercise 4: Randomized SVD via Randomized Range Finder (Halko-Martinsson-Tropp)
- **Difficulty**: `Level 3`
- **Problem Focus**: Implement the Halko-Martinsson-Tropp (2011) two-stage randomized singular value decomposition using randomized range finding and subspace power iterations.
- **Audit Criteria**: Stage 1 range-finder projection $Y = A \Omega$ with Gaussian test matrix $\Omega \in \mathbb{R}^{n \times (k+p)}$, power iterations $Y = (A A^T)^q A \Omega$ with QR orthonormalization, Stage 2 projection $B = Q^T A$, compact SVD $B = \tilde{U} \Sigma V^T$, left singular vector reconstruction $U = Q \tilde{U}$, and reconstruction relative error bound $\|A - \hat{A}\|_F / \|A\|_F < 10^{-4}$.
- **Statement**:
  Let $A \in \mathbb{R}^{m \times n}$ be an input matrix with target approximation rank $k$.
  1. Describe the two stages of the Halko-Martinsson-Tropp (2011) randomized SVD framework:
     - **Stage 1**: Construct an orthonormal matrix $Q \in \mathbb{R}^{m \times l}$ with $l = k + p$ ($p \ge 2$ oversampling parameter) such that $A \approx Q Q^T A$.
     - **Stage 2**: Form the thin projected matrix $B = Q^T A \in \mathbb{R}^{l \times n}$, compute its exact compact SVD $B = \tilde{U} \Sigma V^T$, and set $U = Q \tilde{U}$ to obtain the approximate rank-$k$ factorization $A \approx U_k \Sigma_k V_k^T$.
  2. Analyze the role of subspace power iterations $Y = (A A^T)^q A \Omega$. Show that if the singular values of $A$ are $\sigma_1 \ge \sigma_2 \ge \dots$, power iteration amplifies the ratio between the $j$-th and $(k+1)$-th singular values by $(\sigma_j / \sigma_{k+1})^{2q+1}$, isolating the top eigenspace when spectral decay is slow.
  3. Derive the computational complexity of Randomized SVD in terms of $m, n, k, p, q$, contrasting it with the $O(m n \min(m, n))$ cost of classical Golub-Kahan bidiagonalization.
  4. Implement `RandomizedSVD` (or utilize `randomized_linear_algebra.RandomizedSVD`) with $k=2, p=4, q=2$ in Python on a synthetic low-rank matrix, and verify that the reconstruction relative Frobenius error is strictly less than $10^{-4}$.

---

## Level 4 — Advanced Reductions & Approximation Algorithms (1 Problem)

### Exercise 5: Statistical Leverage Scores and Relative-Error CUR Matrix Decomposition
- **Difficulty**: `Level 4`
- **Problem Focus**: Formulate column and row statistical leverage scores from singular subspaces, prove leverage normalization, and establish relative-error bounds for CUR matrix decompositions.
- **Audit Criteria**: Leverage score definition $\ell_j = \|(V_k)_{j, :}\|_2^2$, normalization proof $\sum_{j=1}^n \ell_j = k$, leverage-score importance sampling distribution $p_j = \ell_j / k$, CUR relative-error Frobenius bound $\|A - C C^+ A\|_F \le (1+\varepsilon)\|A - A_k\|_F$, and numerical verification of leverage sums.
- **Statement**:
  Let $A \in \mathbb{R}^{m \times n}$ have rank-$k$ truncated SVD $A_k = U_k \Sigma_k V_k^T$ where $V_k \in \mathbb{R}^{n \times k}$ has orthonormal columns ($V_k^T V_k = I_k$).
  1. Define the statistical leverage score of column $j \in \{1, \dots, n\}$ as $\ell_j = \|(V_k)_{j, :}\|_2^2 = \sum_{r=1}^k V_{j, r}^2$. Provide the geometric interpretation of $\ell_j$ as the squared Euclidean length of the projection of standard basis vector $e_j$ onto the top-$k$ right singular subspace.
  2. Prove analytically that the leverage scores sum to the rank:
     $$\sum_{j=1}^n \ell_j = k$$
  3. Explain why uniform column sampling fails to provide relative-error guarantees on adversarial or high-coherence matrices (e.g., when a single column contains the entire energy of a singular direction).
  4. State the Mahoney-Drineas (2009) CUR matrix decomposition theorem: show that selecting $c = O(k \log k / \varepsilon^2)$ columns according to probabilities $p_j \ge \beta \ell_j / k$ guarantees $\|A - C C^+ A\|_F \le (1+\varepsilon)\|A - A_k\|_F$ with high probability.
  5. Write a Python verification routine that evaluates column leverage scores for an explicit orthonormal basis matrix $V_k$ and validates that their sum equals $k$ within floating-point tolerance $10^{-9}$.

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Exercise 6: Oblivious Subspace Embeddings (OSE) and Input-Sparsity Time Regression
- **Difficulty**: `Level 5`
- **Problem Focus**: Formulate Oblivious Subspace Embeddings (OSE), prove the $(1+\varepsilon)$-approximation guarantee for sketched overdetermined linear regression, and derive input-sparsity time bounds.
- **Audit Criteria**: Definition of $(1\pm \varepsilon)$-subspace embedding for $\text{span}(A, b)$, projection error chain $\|A \tilde{x} - b\|_2 \le \frac{1+\varepsilon}{1-\varepsilon} \|A x^* - b\|_2 \le (1 + 4\varepsilon) \|A x^* - b\|_2$, complexity $O(\text{nnz}(A) + d^3/\varepsilon^2)$, and Python verification asserting bounded sketched residual.
- **Statement**:
  Consider an overdetermined linear system $\min_{x \in \mathbb{R}^d} \|A x - b\|_2$ where $A \in \mathbb{R}^{n \times d}$ with $n \gg d$, and let $x^* = \arg\min_{x \in \mathbb{R}^d} \|A x - b\|_2$ be the unconstrained least-squares solution.
  Let $S \in \mathbb{R}^{k \times n}$ be an oblivious $\varepsilon$-subspace embedding for the $(d+1)$-dimensional subspace $\mathcal{W} = \text{span}(A, b)$, meaning that for all $w \in \mathcal{W}$:
  $$(1 - \varepsilon) \|w\|_2 \le \|S w\|_2 \le (1 + \varepsilon) \|w\|_2$$
  Let $\tilde{x} = \arg\min_{x \in \mathbb{R}^d} \|S A x - S b\|_2$ be the solution to the sketched regression problem.
  1. Prove that for any $x \in \mathbb{R}^d$, the vector $A x - b$ belongs to $\mathcal{W}$, and use the definition of subspace embedding and the optimality of $\tilde{x}$ on the sketched system to prove that:
     $$\|A \tilde{x} - b\|_2 \le \frac{1+\varepsilon}{1-\varepsilon} \|A x^* - b\|_2 \le (1 + 4\varepsilon) \|A x^* - b\|_2$$
  2. When $S$ is a Count-Sketch matrix with $k = O(d^2 / \varepsilon^2)$, prove that the sketched matrix $S A$ and vector $S b$ can be formed in $O(\text{nnz}(A))$ time, where $\text{nnz}(A)$ is the number of non-zero entries of $A$.
  3. Derive the total runtime $O(\text{nnz}(A) + d^3 / \varepsilon^2)$ to compute $\tilde{x}$ using normal equations or QR decomposition on $S A$, and contrast this with the classical dense $\Omega(n d^2)$ QR lower bound.
  4. Write a Python implementation using `CountSketch` to sketch an overdetermined regression problem, compute the sketched normal equations solution, and verify that the objective value $\|A \tilde{x} - b\|_2^2 \le 2 \|A x^* - b\|_2^2 + 1.0$.

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Exercise 7: Communication Barriers and Lower Bounds for Distributed Low-Rank Approximation
- **Difficulty**: `Level 6`
- **Problem Focus**: Analyze communication complexity barriers for distributed low-rank matrix approximation, prove the $\Omega(s \cdot d \cdot k)$ bit lower bound in the coordinator model, and demonstrate sketch-merge optimality.
- **Audit Criteria**: Distributed coordinator model definition ($s$ servers, arbitrary partition $A = \sum A_i$ or row partition), Set Disjointness / Indexing reduction proof sketch, linear sketch upper bound $O(s \cdot d \cdot k / \varepsilon)$, and distributed sketch-merge simulation in Python.
- **Statement**:
  In large-scale distributed computing, an $n \times d$ data matrix $A$ is distributed across $s$ independent worker servers $S_1, \dots, S_s$. In the arbitrary-partition model, each server holds a private matrix $A_i$ such that $A = \sum_{i=1}^s A_i$; in the row-partitioned model, each server holds a subset of $n_i$ rows. The servers communicate with a central coordinator to compute a rank-$k$ orthogonal projection matrix $P \in \mathbb{R}^{d \times d}$ such that:
  $$\|A - A P\|_F^2 \le (1 + \varepsilon) \min_{\text{rank}(X) \le k} \|A - X\|_F^2$$
  1. **Communication Lower Bound (Woodruff et al., 2014)**:
     Formalize a reduction from the two-party Set Disjointness or Indexing problem to distributed low-rank approximation. Show that communicating a $k$-dimensional subspace embedded in $\mathbb{R}^d$ across $s$ servers requires sending $\Omega(d \cdot k)$ bits per server, establishing an overall communication lower bound of $\Omega(s \cdot d \cdot k)$ bits.
  2. **Linear Sketching Optimality**:
     Explain how oblivious linear sketching achieves this barrier: if each server applies an oblivious linear sketch $S \in \mathbb{R}^{k' \times n_i}$ with $k' = O(k / \varepsilon)$ to its local data, each server transmits only $S A_i \in \mathbb{R}^{k' \times d}$ to the coordinator. Show that the total communication is $O(s \cdot d \cdot k / \varepsilon)$ words, matching the information-theoretic lower bound up to polynomial factors in $1/\varepsilon$.
  3. **Barrier Analysis**:
     Discuss why deterministic row selection algorithms (such as distributed greedy QR with column pivoting) fail to achieve this optimal communication without multiple rounds of communication, and explain the trade-offs between one-pass sketch-merge protocols and iterative multi-pass distributed Lanczos/power methods.
  4. **Simulation**:
     Implement a distributed sketch-and-merge simulation in Python with $s = 3$ worker nodes and $d = 10$, where each server sketches its local partition using `CountSketch` and the coordinator merges the sketches into a centralized representation, asserting that exactly $s \cdot k'$ sketched rows are collected.
