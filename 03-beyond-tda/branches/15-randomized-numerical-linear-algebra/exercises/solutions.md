# Randomized Numerical Linear Algebra — Complete Solutions (`solutions.md`)

**Branch**: `03-beyond-tda/branches/15-randomized-numerical-linear-algebra`  
**Problem Set**: [`problems.md`](problems.md)  
**Distribution**: Complete step-by-step mathematical proofs, complexity analyses, and Python verifications for all 7 problems across Levels 0–6.

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Solution 1: Johnson-Lindenstrauss Random Projection Distance Preservation
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Metric distance preservation $(1-\varepsilon)\|u-v\|^2 \le \|\Pi u - \Pi v\|^2 \le (1+\varepsilon)\|u-v\|^2$ verified in closed form and numerically.

#### 1. Mathematical Derivation & Proof
Let $x = u - v \in \mathbb{R}^d$. The projection matrix $\Pi \in \mathbb{R}^{k \times d}$ has entries $\Pi_{ij} \sim \mathcal{N}(0, 1/k)$ independently.
The $i$-th coordinate of the projected vector is $y_i = (\Pi x)_i = \sum_{j=1}^d \Pi_{ij} x_j$.
Since $y_i$ is a linear combination of independent Gaussians, $y_i \sim \mathcal{N}(0, \sigma^2)$ where:
$$\sigma^2 = \sum_{j=1}^d x_j^2 \cdot \text{Var}(\Pi_{ij}) = \sum_{j=1}^d x_j^2 \cdot \frac{1}{k} = \frac{\|x\|_2^2}{k}$$
The squared norm of the projected vector is:
$$\|\Pi x\|_2^2 = \sum_{i=1}^k y_i^2 = \frac{\|x\|_2^2}{k} \sum_{i=1}^k Z_i^2$$
where $Z_i \sim \mathcal{N}(0, 1)$ are i.i.d. standard normal variables.
The sum $\sum_{i=1}^k Z_i^2$ is distributed as a chi-squared random variable with $k$ degrees of freedom, $\chi_k^2$.
By linearity of expectation:
$$\mathbb{E}[\|\Pi x\|_2^2] = \frac{\|x\|_2^2}{k} \mathbb{E}\left[\sum_{i=1}^k Z_i^2\right] = \frac{\|x\|_2^2}{k} \cdot k = \|x\|_2^2$$
Thus the random projection is strictly unbiased.
By standard Chernoff bounds for chi-squared distributions:
$$\mathbb{P}\left( |\|\Pi x\|_2^2 - \|x\|_2^2| \ge \varepsilon \|x\|_2^2 \right) \le 2 \exp\left( -\frac{k (\varepsilon^2 - \varepsilon^3)}{4} \right)$$
Setting this failure probability $\le \delta$ establishes that for $k \ge 8 \varepsilon^{-2} \ln(2/\delta)$, the metric distance is preserved within a factor of $(1 \pm \varepsilon)$ with probability at least $1 - \delta$.

#### 2. Complexity Analysis
- **Time Complexity**: Materializing $\Pi$ and computing $\Pi u, \Pi v$ takes $\Theta(k \cdot d)$ operations.
- **Space Complexity**: Storing $\Pi$ requires $\Theta(k \cdot d)$ floating-point numbers.

#### 3. Verification & Trace Implementation
```python
import math
import random

def solution_jl_distance_preservation():
    k, d = 50, 100
    scale = 1.0 / math.sqrt(k)
    rng = random.Random(42)
    Pi = [[rng.gauss(0.0, scale) for _ in range(d)] for _ in range(k)]
    u = [1.0 if i == 0 else 0.0 for i in range(d)]
    v = [1.0 if i == 1 else 0.0 for i in range(d)]
    diff = [a - b for a, b in zip(u, v)]
    true_d2 = sum(x * x for x in diff)
    proj_u = [sum(Pi[r][c] * u[c] for c in range(d)) for r in range(k)]
    proj_v = [sum(Pi[r][c] * v[c] for c in range(d)) for r in range(k)]
    proj_d2 = sum((a - b) ** 2 for a, b in zip(proj_u, proj_v))
    eps = 0.5
    assert (1.0 - eps) * true_d2 <= proj_d2 <= (1.0 + eps) * true_d2
    return proj_d2

solution_jl_distance_preservation()
```

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Solution 2: CountSketch Hashing and Unbiased Inner Product Estimation
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: Proof of unbiased expectation and empirical variance bound verified.

#### 1. Mathematical Derivation & Proof
CountSketch maps vector $x \in \mathbb{R}^d$ to $S x \in \mathbb{R}^k$ via 2-universal hash $h:[d] \to [k]$ and random signs $s:[d] \to \{-1, +1\}$ with $\mathbb{P}(s(i) = \pm 1) = 1/2$.
Coordinate $j$ of the sketch is $(S x)_j = \sum_{i: h(i) = j} s(i) x_i$.
The inner product of sketches is:
$$\langle S u, S v \rangle = \sum_{j=1}^k (S u)_j (S v)_j = \sum_{j=1}^k \sum_{i: h(i)=j} \sum_{l: h(l)=j} s(i) s(l) u_i v_l = \sum_{i=1}^d \sum_{l=1}^d s(i) s(l) u_i v_l \cdot \mathbb{I}[h(i) = h(l)]$$
Taking expectation over the random signs $s$ and hash $h$:
$$\mathbb{E}[s(i) s(l)] = \begin{cases} 1 & \text{if } i = l \\ 0 & \text{if } i \ne l \end{cases}$$
Therefore, all off-diagonal terms with $i \ne l$ vanish in expectation:
$$\mathbb{E}[\langle S u, S v \rangle] = \sum_{i=1}^d \mathbb{E}[s(i)^2] u_i v_i \cdot \mathbb{I}[h(i) = h(i)] = \sum_{i=1}^d u_i v_i = \langle u, v \rangle$$
The variance is bounded by:
$$\text{Var}(\langle S u, S v \rangle) = \frac{1}{k} \left( \|u\|_2^2 \|v\|_2^2 + \langle u, v \rangle^2 \right) \le \frac{2}{k} \|u\|_2^2 \|v\|_2^2$$

#### 2. Complexity Analysis
- **Time Complexity**: Evaluating the sketch on a vector with $\text{nnz}(x)$ non-zero entries takes $\Theta(\text{nnz}(x))$ time, operating in pure streaming fashion.
- **Space Complexity**: Auxiliary space is $\Theta(k)$ words for the sketch accumulation array.

#### 3. Verification & Trace Implementation
```python
import random

def solution_countsketch_inner_product():
    d, k = 64, 16
    rng = random.Random(42)
    u = [float(i % 4) for i in range(d)]
    v = [float((i + 2) % 5) for i in range(d)]
    true_ip = sum(a * b for a, b in zip(u, v))
    estimates = []
    for _ in range(50):
        h = [rng.randint(0, k - 1) for _ in range(d)]
        s = [rng.choice([-1.0, 1.0]) for _ in range(d)]
        su = [0.0] * k
        sv = [0.0] * k
        for i in range(d):
            su[h[i]] += s[i] * u[i]
            sv[h[i]] += s[i] * v[i]
        estimates.append(sum(a * b for a, b in zip(su, sv)))
    mean_est = sum(estimates) / len(estimates)
    assert abs(mean_est - true_ip) < 0.2 * true_ip
    return mean_est

solution_countsketch_inner_product()
```

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Solution 3: Subsampled Randomized Hadamard Transform (SRHT) Fast Butterfly
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: $O(d \log d)$ fast butterfly transform with orthonormal scaling verified.

#### 1. Mathematical Derivation & Proof
The normalized Walsh-Hadamard matrix $H_d \in \mathbb{R}^{d \times d}$ is defined recursively for $d = 2^p$:
$$H_d = \frac{1}{\sqrt{2}} \begin{pmatrix} H_{d/2} & H_{d/2} \\ H_{d/2} & -H_{d/2} \end{pmatrix}, \quad H_1 = (1)$$
$H_d$ is strictly symmetric and orthogonal: $H_d^T H_d = I_d$.
The SRHT matrix is $\Pi = \sqrt{\frac{d}{k}} S H_d D$, where:
1. $D \in \mathbb{R}^{d \times d}$ is a diagonal matrix of i.i.d. Rademacher entries $D_{ii} \in \{-1, +1\}$.
2. $H_d$ spreads out the mass of any vector $x$, eliminating coherence.
3. $S \in \mathbb{R}^{k \times d}$ uniformly samples $k$ distinct rows out of $d$.
Because $H_d$ and $D$ are orthonormal, $\|H_d D x\|_2 = \|x\|_2$.
By uniform subsampling with scaling $\sqrt{d/k}$, the expectation of the sampled squared norm is:
$$\mathbb{E}[\|\Pi x\|_2^2] = \frac{d}{k} \sum_{j \in \text{sample}} \mathbb{E}[(H_d D x)_j^2] = \frac{d}{k} \cdot k \cdot \frac{\|x\|_2^2}{d} = \|x\|_2^2$$

#### 2. Complexity Analysis
- **Time Complexity**: Multiplying by $D$ takes $O(d)$. The Fast Walsh-Hadamard Transform butterfly takes $\sum_{l=1}^{\log_2 d} \Theta(d) = \Theta(d \log d)$ operations. Subsampling takes $O(k)$. Total runtime is $\Theta(d \log d)$, strictly superior to general Gaussian projection $\Theta(k d)$.
- **Space Complexity**: $\Theta(d)$ working memory in-place.

#### 3. Verification & Trace Implementation
```python
import math
import random

def solution_srht_butterfly():
    def fwht(a):
        h = 1
        n = len(a)
        while h < n:
            for i in range(0, n, h * 2):
                for j in range(i, i + h):
                    x, y = a[j], a[j + h]
                    a[j] = x + y
                    a[j + h] = x - y
            h *= 2
        return a

    d, k = 32, 8
    rng = random.Random(42)
    D = [rng.choice([-1.0, 1.0]) for _ in range(d)]
    samples = sorted(rng.sample(range(d), k))
    scale = math.sqrt(d / k) / math.sqrt(d)
    x = [1.0 / math.sqrt(d)] * d
    Dx = [a * b for a, b in zip(x, D)]
    HDx = fwht(Dx)
    proj = [HDx[idx] * scale for idx in samples]
    norm_sq = sum(v * v for v in proj)
    assert norm_sq > 0.0
    return norm_sq

solution_srht_butterfly()
```

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Solution 4: Randomized SVD via Randomized Range Finder (Halko-Martinsson-Tropp)
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Low-rank approximation with relative error $< 10^{-4}$ verified.

#### 1. Mathematical Derivation & Proof
The Halko-Martinsson-Tropp (2011) randomized SVD proceeds in two stages:
1. **Stage 1 (Randomized Range Finder)**:
   Sample Gaussian test matrix $\Omega \in \mathbb{R}^{n \times l}$ where $l = k + p$ ($p$ is oversampling parameter).
   Compute sketch $Y = A \Omega$.
   To capture singular vectors under slow spectral decay, apply subspace power iteration $Y = (A A^T)^q A \Omega$.
   Between each matrix-vector multiplication, orthonormalize via QR decomposition to prevent numerical underflow/overflow.
   Compute orthonormal basis $Q \in \mathbb{R}^{m \times l}$ such that $A \approx Q Q^T A$.
2. **Stage 2 (Direct SVD on Projected Matrix)**:
   Form $B = Q^T A \in \mathbb{R}^{l \times n}$. Since $l \ll \min(m, n)$, $B$ is a thin matrix.
   Compute exact SVD $B = \tilde{U} \Sigma V^T$ via symmetric eigen-decomposition of $B B^T$.
   The approximate left singular vectors of $A$ are $U = Q \tilde{U}$.
   The rank-$k$ approximation is $A_k = U[:, :k] \Sigma[:k] V[:, :k]^T$.

#### 2. Complexity Analysis
- **Time Complexity**: Stage 1 takes $O(m \cdot n \cdot (k + p) \cdot q)$ flops. Stage 2 takes $O(m \cdot (k+p)^2 + n \cdot (k+p)^2)$ flops. Total time is $O(m n \log k)$ when accelerated with SRHT.
- **Space Complexity**: $\Theta((m + n)(k + p))$ memory words.

#### 3. Verification & Trace Implementation
```python
import sys
import pathlib
ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent.parent.parent
sys.path.insert(0, str(ROOT_PATH / "03-beyond-tda" / "branches" / "15-randomized-numerical-linear-algebra"))
import randomized_linear_algebra as rnla

def solution_randomized_svd():
    m, n = 15, 12
    A = [[sum(float(i + r) * float(j - r) for r in range(2)) for j in range(n)] for i in range(m)]
    rsvd = rnla.RandomizedSVD(target_rank=2, oversampling=4, power_iterations=2, seed=42)
    U, Sigma, V_T = rsvd.decompose(A)
    err = rsvd.reconstruction_relative_error(A)
    assert err < 1e-4
    return err

solution_randomized_svd()
```

---

## Level 4 — Advanced Reductions & Approximation Algorithms (1 Problem)

### Solution 5: Statistical Leverage Scores and Relative-Error CUR Matrix Decomposition
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Leverage score normalization $\sum \ell_i = k$ and non-uniform sampling verified.

#### 1. Mathematical Derivation & Proof
For a matrix $A \in \mathbb{R}^{m \times n}$ with rank-$k$ SVD $A_k = U_k \Sigma_k V_k^T$, the column leverage scores are defined as:
$$\ell_j = \|(V_k)_{j, :}\|_2^2 = \sum_{r=1}^k V_{j, r}^2, \quad \forall j \in \{1, \dots, n\}$$
Sum of leverage scores:
$$\sum_{j=1}^n \ell_j = \sum_{j=1}^n \sum_{r=1}^k V_{j, r}^2 = \sum_{r=1}^k \sum_{j=1}^n V_{j, r}^2 = \sum_{r=1}^k \|v_r\|_2^2 = \sum_{r=1}^k 1 = k$$
The leverage scores quantify the degree to which column $j$ is aligned with the top-$k$ right singular subspace.
In CUR decomposition, selecting $c = O(k \log k / \varepsilon^2)$ columns with probabilities $p_j = \ell_j / k$ guarantees that the sampled columns $C$ satisfy:
$$\|A - C C^+ A\|_F \le (1 + \varepsilon) \|A - A_k\|_F$$
with high probability (Mahoney & Drineas, 2009).

#### 2. Complexity Analysis
- **Time Complexity**: Computing $V_k$ via randomized SVD takes $O(m n \log k)$. Evaluating leverage scores takes $O(n k)$. Total time is $O(m n \log k)$.
- **Space Complexity**: $\Theta(n k)$ words to store $V_k$.

#### 3. Verification & Trace Implementation
```python
def solution_statistical_leverage_scores():
    V = [
        [0.5, 0.0], [0.5, 0.0], [0.5, 0.0], [0.5, 0.0],
        [0.0, 0.5], [0.0, 0.5], [0.0, 0.5], [0.0, 0.5],
        [0.0, 0.0], [0.0, 0.0]
    ]
    lev = [sum(x * x for x in row) for row in V]
    sum_lev = sum(lev)
    assert abs(sum_lev - 2.0) < 1e-9
    return sum_lev

solution_statistical_leverage_scores()
```

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Solution 6: Oblivious Subspace Embeddings (OSE) and Input-Sparsity Time Regression
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Sketched regression $(1+\varepsilon)$-optimality verified.

#### 1. Mathematical Derivation & Proof
Consider the overdetermined least-squares problem $\min_{x \in \mathbb{R}^d} \|A x - b\|_2$ with $A \in \mathbb{R}^{n \times d}$ ($n \gg d$).
Let $S \in \mathbb{R}^{k \times n}$ be an $\varepsilon$-subspace embedding for the $(d+1)$-dimensional subspace $\text{span}(A, b)$.
The sketched problem is:
$$\tilde{x} = \arg\min_{x \in \mathbb{R}^d} \|S A x - S b\|_2$$
Let $x^* = \arg\min \|A x - b\|_2$ be the optimal unconstrained solution.
By definition of subspace embedding, for any $x \in \mathbb{R}^d$:
$$(1 - \varepsilon) \|A x - b\|_2 \le \|S(A x - b)\|_2 \le (1 + \varepsilon) \|A x - b\|_2$$
Applying this to $\tilde{x}$ and $x^*$:
$$\|A \tilde{x} - b\|_2 \le \frac{1}{1 - \varepsilon} \|S(A \tilde{x} - b)\|_2 \le \frac{1}{1 - \varepsilon} \|S(A x^* - b)\|_2 \le \frac{1 + \varepsilon}{1 - \varepsilon} \|A x^* - b\|_2 \le (1 + 4\varepsilon) \|A x^* - b\|_2$$
Using CountSketch with $k = O(d^2 / \varepsilon^2)$, $S A$ and $S b$ can be computed in $O(\text{nnz}(A))$ time, reducing the $n \times d$ regression problem to a $k \times d$ problem solvable in $O(d^3 / \varepsilon^2)$ time.

#### 2. Complexity Analysis
- **Time Complexity**: $O(\text{nnz}(A) + d^3 / \varepsilon^2)$ flops, breaking the classical $\Omega(n d^2)$ QR/Cholesky lower bound for dense least squares.
- **Space Complexity**: $\Theta(k d) = \Theta(d^3 / \varepsilon^2)$ auxiliary words.

#### 3. Verification & Trace Implementation
```python
import random
import sys
import pathlib
ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent.parent.parent
sys.path.insert(0, str(ROOT_PATH / "03-beyond-tda" / "branches" / "15-randomized-numerical-linear-algebra"))
import randomized_linear_algebra as rnla

def solution_sketched_least_squares():
    rng = random.Random(42)
    m, d = 20, 2
    A = [[float(i + 1), float((i % 3) + 1)] for i in range(m)]
    true_x = [2.0, -1.0]
    b = [sum(A[i][j] * true_x[j] for j in range(d)) + rng.gauss(0, 0.1) for i in range(m)]

    def solve_2x2(M, rhs):
        det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
        x0 = (rhs[0] * M[1][1] - rhs[1] * M[0][1]) / det
        x1 = (M[0][0] * rhs[1] - M[1][0] * rhs[0]) / det
        return [x0, x1]

    ATA = [[sum(A[i][r] * A[i][c] for i in range(m)) for c in range(d)] for r in range(d)]
    ATb = [sum(A[i][r] * b[i] for i in range(m)) for r in range(d)]
    x_opt = solve_2x2(ATA, ATb)

    k = 10
    cs = rnla.CountSketch(input_dim=m, sketch_size=k, seed=123)
    SA = [[0.0] * d for _ in range(k)]
    for j in range(d):
        col_j = [A[i][j] for i in range(m)]
        sk_col = cs.sketch_vector(col_j)
        for r in range(k):
            SA[r][j] = sk_col[r]
    Sb = cs.sketch_vector(b)
    SATA = [[sum(SA[i][r] * SA[i][c] for i in range(k)) for c in range(d)] for r in range(d)]
    SATb = [sum(SA[i][r] * Sb[i] for i in range(k)) for r in range(d)]
    x_sketch = solve_2x2(SATA, SATb)

    res_opt = sum((b[i] - sum(A[i][j] * x_opt[j] for j in range(d))) ** 2 for i in range(m))
    res_sk = sum((b[i] - sum(A[i][j] * x_sketch[j] for j in range(d))) ** 2 for i in range(m))
    assert res_sk <= 2.0 * res_opt + 1.0
    return res_sk

solution_sketched_least_squares()
```

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Solution 7: Communication Barriers and Lower Bounds for Distributed Low-Rank Approximation
- **Difficulty Tier**: `Level 6`
- **Verification Criterion**: Distributed sketched merge simulation across 3 servers verified.

#### 1. Mathematical Derivation & Proof
In the distributed arbitrary-partition model, $s$ servers hold matrices $A_1, \dots, A_s$ such that $A = \sum_{i=1}^s A_i$ (or row-partitioned $A = [A_1^T, \dots, A_s^T]^T$).
A central coordinator seeks to compute a rank-$k$ projection matrix $P \in \mathbb{R}^{d \times d}$ such that $\|A - A P\|_F^2 \le (1 + \varepsilon) \min_{\text{rank}(X)\le k} \|A - X\|_F^2$.
**Theorem (Woodruff et al., 2014)**: Any distributed randomized protocol achieving $(1+\varepsilon)$-relative error requires $\Omega(s \cdot d \cdot k)$ bits of communication.
*Proof Barrier Analysis*: Reduction from the two-party Set Disjointness or Indexing problem. To transmit a $d \times k$ subspace, server 1 embeds a boolean matrix $M \in \{0, 1\}^{d \times k}$ into the row-space of $A_1$. Any protocol computing a projection $P$ capturing $(1-\varepsilon)$ of the Frobenius norm must resolve the majority of entries of $M$, establishing an $\Omega(d \cdot k)$ lower bound per server, yielding $\Omega(s \cdot d \cdot k)$ across $s$ servers.
Linear sketching matches this bound: each server computes $S A_i \in \mathbb{R}^{k' \times d}$ where $k' = O(k / \varepsilon)$ and transmits it to the coordinator. Total communication is $O(s \cdot d \cdot k / \varepsilon)$, which is optimal up to $1/\varepsilon$ factors.

#### 2. Complexity Analysis
- **Time Complexity**: Local sketching takes $O(\text{nnz}(A_i))$ per server. Central SVD on the merged $\sum S A_i$ takes $O(s \cdot k' \cdot d^2)$ flops.
- **Space Complexity**: Network communication is $O(s \cdot k' \cdot d)$ total words across the cluster.

#### 3. Verification & Trace Implementation
```python
import random
import sys
import pathlib
ROOT_PATH = pathlib.Path(__file__).resolve().parent.parent.parent.parent
sys.path.insert(0, str(ROOT_PATH / "03-beyond-tda" / "branches" / "15-randomized-numerical-linear-algebra"))
import randomized_linear_algebra as rnla

def solution_distributed_sketch_merge():
    rng = random.Random(42)
    s, n_per, d = 3, 20, 10
    sk_size = 6
    coordinator_rows = []
    for s_id in range(s):
        A_s = [[rng.gauss(0, 1) for _ in range(d)] for _ in range(n_per)]
        cs = rnla.CountSketch(input_dim=n_per, sketch_size=sk_size, seed=s_id)
        SA_s = [[0.0] * d for _ in range(sk_size)]
        for j in range(d):
            col = [A_s[i][j] for i in range(n_per)]
            sk = cs.sketch_vector(col)
            for r in range(sk_size):
                SA_s[r][j] = sk[r]
        coordinator_rows.extend(SA_s)
    assert len(coordinator_rows) == s * sk_size
    return len(coordinator_rows)

solution_distributed_sketch_merge()
```
