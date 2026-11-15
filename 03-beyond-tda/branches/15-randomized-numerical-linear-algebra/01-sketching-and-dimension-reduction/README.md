# Sub-Branch 15.1 — Sketching and Dimension Reduction

> **Parent Treatise**: [Branch 15 Monograph](../../15-randomized-numerical-linear-algebra.md) | [Branch Folder](../README.md)  
> **Companion Modules**: [`randomized_nla.py`](../randomized_nla.py) (`JohnsonLindenstrauss`, `CountSketch`, `SubsampledRandomizedHadamardTransform`) | [`randomized_linear_algebra.py`](../randomized_linear_algebra.py)  
> **Exercises**: [`problems.md`](../exercises/problems.md) (Exercises 1–3, 6) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

High-dimensional vectors arising in text corpora, genomics, or kernel feature maps live in ambient dimension $d \sim 10^6$, yet pairwise similarity search or least-squares regression involves only $N$ vectors or an $r$-dimensional subspace ($r \ll n$). Heuristic coordinate selection collapses whenever adversarial data concentrates on dropped coordinates. **Linear sketching** avoids coordinate bias by compressing every input vector through an oblivious random operator $S \in \mathbb{R}^{k \times d}$ ($k \ll d$). Depending on whether speed per vector or minimal output dimension $k$ matters most, practitioners choose between:

1. **Dense Gaussian Projections**: Maximum geometric concentration per projected coordinate, achieving optimal target dimension $k = \Theta(\varepsilon^{-2} \ln N)$.
2. **Subsampled Randomized Hadamard Transforms (SRHT)**: Orthogonal butterfly rotation preceded by random $\pm 1$ diagonal sign flips so peak coordinates spread out evenly across $[d]$, enabling uniform row subsampling in $O(d \log d)$ operations.
3. **Count-Sketch Hashing**: Sparse streaming projection that hashes each non-zero entry to exactly one bucket with a random $\pm 1$ sign, executing in **input-sparsity time** $O(\text{nnz}(A))$.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $d, n, r, k \in \mathbb{Z}_{>0}$ | Ambient vector dimension $d$ (or matrix rows $n$), subspace rank $r$, and reduced sketch dimension $k \ll d, n$. |
| $\varepsilon \in (0, 1/2],\, \delta \in (0, 1)$ | Multiplicative distortion tolerance and maximum allowed failure probability. |
| $\text{nnz}(A)$ | Total number of nonzero entries of matrix $A \in \mathbb{R}^{n \times d}$. |
| $\Pi \in \mathbb{R}^{k \times d}$ | Gaussian JL projection matrix with $\Pi_{ij} \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, 1/k)$. |
| $H_d, D, P$ | Unnormalized $d \times d$ Walsh–Hadamard matrix ($d = 2^t$, $H_d^T H_d = d I_d$); random diagonal sign matrix $D = \operatorname{diag}(\pm 1)$; uniform row-sampling matrix $P \in \mathbb{R}^{k \times d}$. |
| $h: [d] \to [k],\, s: [d] \to \{-1,+1\}$ | $2$-universal bucket hash family and $4$-wise independent Rademacher sign hash defining Count-Sketch $(Sx)_b = \sum_{j: h(j)=b} s(j)x_j$. |

- **Distributional $(\varepsilon, \delta)$-JL Transform**: Random matrix $\Pi$ guarantees $\mathbb{P}[|\|\Pi x\|_2^2 - \|x\|_2^2| > \varepsilon\|x\|_2^2] \le \delta$ for any fixed $x \in \mathbb{R}^d$.
- **$(\varepsilon, \delta)$-Oblivious Subspace Embedding (OSE)**: Random $S \in \mathbb{R}^{k \times n}$ preserves *every* vector inside any fixed $r$-dimensional subspace $W = \operatorname{col}(U)$ ($U^T U = I_r$) simultaneously:
  $$\mathbb{P}_S\big[(1-\varepsilon) I_r \preceq U^T S^T S U \preceq (1+\varepsilon) I_r\big] \ge 1 - \delta.$$

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Johnson–Lindenstrauss Chernoff Proof via $\chi^2(k)$ MGF (JL 1984; Larsen–Nelson 2017)
1. Fix unit vector $\hat{x} = x / \|x\|_2$. Each coordinate $Y_i = \sqrt{k}(\Pi \hat{x})_i$ is a linear combination of independent standard normals with variance $\sum_j \hat{x}_j^2 = 1$, so $W = k\|\Pi\hat{x}\|_2^2 = \sum_{i=1}^k Y_i^2 \sim \chi^2(k)$.
2. Integrating the Gaussian MGF yields $\mathbb{E}[e^{\theta W}] = (1 - 2\theta)^{-k/2}$ for $\theta < 1/2$.
3. Applying Markov's inequality $\mathbb{P}[W \ge k(1+\varepsilon)] \le e^{-\theta k(1+\varepsilon)} (1-2\theta)^{-k/2}$ and choosing $1-2\theta = \frac{1}{1+\varepsilon}$ gives $((1+\varepsilon)e^{-\varepsilon})^{k/2} = \exp\big(\frac{k}{2}(\ln(1+\varepsilon)-\varepsilon)\big) \le \exp(-k\varepsilon^2/6)$ for $\varepsilon \in (0, 1/2]$.
4. Combining with the lower tail $\mathbb{P}[W \le k(1-\varepsilon)] \le \exp(-k\varepsilon^2/4)$ and union-bounding over all $\binom{N}{2}$ pairs requires $k \ge 8\varepsilon^{-2}\ln(N(N-1)/\delta)$—which **Larsen & Nelson (2017)** proved optimal up to constants even among arbitrary nonlinear maps.

### B. Count-Sketch Variance & Input-Sparsity OSE (Clarkson–Woodruff 2013)
1. Writing $\delta_{ij} = \mathbf{1}[h(i)=h(j)]$, expand $\langle Su, Sv \rangle = \langle u, v \rangle + \sum_{i \neq j} \delta_{ij} s(i) s(j) u_i v_j$. Pairwise independence gives $\mathbb{E}[s(i)s(j)] = 0$, proving unbiasedness $\mathbb{E}[\langle Su, Sv \rangle] = \langle u, v \rangle$.
2. Squaring the error $Z = \langle Su, Sv \rangle - \langle u, v \rangle$ under $4$-wise sign independence kills every cross term except $\{p,q\} = \{i,j\}$:
   $$\operatorname{Var}(\langle Su, Sv \rangle) = \sum_{i \neq j} \mathbb{E}[\delta_{ij}] (u_i^2 v_j^2 + u_i v_j u_j v_i) \le \frac{1}{k}\big(\|u\|_2^2 \|v\|_2^2 + \langle u, v \rangle^2\big) \le \frac{2}{k}\|u\|_2^2 \|v\|_2^2.$$
3. Applying this across all $r^2$ orthonormal basis pairs $(u_a, u_b)$ of $U \in \mathbb{R}^{n \times r}$ yields $\mathbb{E}[\|U^T S^T S U - I_r\|_F^2] \le \frac{2r^2}{k}$; setting $k = \frac{2r^2}{\varepsilon^2 \delta}$ and applying Markov's inequality establishes $(1\pm\varepsilon)$ OSE with probability $\ge 1 - \delta$ in $O(\text{nnz}(A))$ time.

---

## 4. Worked Numerical Trace

Let $d = 4$, $k = 2$, $u = (2, -1, 3, 0)^T$, $v = (1, 2, -1, 4)^T$. True inner product: $\langle u, v \rangle = 2(1) - 1(2) - 3(1) + 0 = -3$; $\|u\|_2^2 = 14$, $\|v\|_2^2 = 22$.
- **Count-Sketch** with $h = (0, 1, 0, 1)$ and $s = (+1, +1, -1, +1)$:
  - Bucket $0$ ($\{0, 2\}$): $(Su)_0 = (+1)(2) + (-1)(3) = -1$, $(Sv)_0 = (+1)(1) + (-1)(-1) = 2$.
  - Bucket $1$ ($\{1, 3\}$): $(Su)_1 = (+1)(-1) + (+1)(0) = -1$, $(Sv)_1 = (+1)(2) + (+1)(4) = 6$.
  - Sketched inner product: $\langle Su, Sv \rangle = (-1)(2) + (-1)(6) = -8$.
  - Error decomposition: $-8 = \underbrace{-3}_{\langle u, v \rangle} + \underbrace{s(0)s(2)(u_0 v_2 + u_2 v_0)}_{=(-1)(-2 + 3) = -1} + \underbrace{s(1)s(3)(u_1 v_3 + u_3 v_1)}_{=(+1)(-4 + 0) = -4}$.
- **SRHT Butterfly** on $x = (4, 0, 0, 0)^T$ ($\|x\|_2^2 = 16$) with $D = \operatorname{diag}(1, -1, 1, 1)$: Stage 1 maps $(4,0,0,0) \mapsto (4,4,0,0)$; Stage 2 maps $(4,4,0,0) \mapsto (4,4,4,4)$. Scaling by $1/\sqrt{4} = 1/2$ gives $(2, 2, 2, 2)^T$, preserving squared norm $16$ while reducing peak squared entry from $16$ to $4$.
- **Sketch-and-Precondition Numerical Check**: Suppose a coarse $\varepsilon_0 = 1/3$ OSE produces $SA = Q_S R_S$. Every vector $z \in \mathbb{R}^r$ satisfies $\frac{1}{\sqrt{1+1/3}}\|z\|_2 \le \|A R_S^{-1} z\|_2 \le \frac{1}{\sqrt{1-1/3}}\|z\|_2$, locking condition number $\kappa(A R_S^{-1}) \le \sqrt{2} \approx 1.414$. Because Conjugate Gradient reduces $(A^TA)$-error by $\frac{\kappa-1}{\kappa+1} \le 0.172$ per pass, $16$ CGLS iterations attain $10^{-12}$ accuracy regardless of $\kappa(A)$.

---

## 5. Complexity Comparison Table

| Sketch Operator | Target Dimension $k$ (OSE on $n \times r$) | Application Time ($A \in \mathbb{R}^{n \times d}$) | Storage / Structural Property |
| :--- | :--- | :--- | :--- |
| **Gaussian JL** | $O\big((r + \ln(1/\delta))/\varepsilon^2\big)$ | $O(\text{nnz}(A) \cdot k)$ | Dense $k \times n$ matrix; optimal $k$ |
| **SRHT** | $O\big(\varepsilon^{-2} (r + \ln(n/\delta))\ln(nr/\delta)\big)$ | $O(nd \log n)$ (butterfly) | $O(n)$ diagonal signs; avoids dense matrix |
| **Count-Sketch** | $O\big(r^2 / (\varepsilon^2 \delta)\big)$ | $O(\text{nnz}(A))$ | $O(n)$ hash/sign; single-pass turnstile updates |
| **Count-Sketch + Gaussian** | $O\big((r + \ln(1/\delta))/\varepsilon^2\big)$ | $O(\text{nnz}(A)) + O(r^3 \varepsilon^{-4})$ | Best of both: input-sparsity + optimal $k$ |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Sampling Without Preconditioning**: Dropping SRHT rotation $H_d D$ before sampling $k$ rows loses all mass on $e_1 e_1^T$ with probability $1 - k/n$. Hoeffding's bound guarantees $\|H_d D x\|_\infty / \sqrt{d} \le \sqrt{2\ln(2d/\delta)/d}$, flattening high coherence before subsampling.
2. **Sign Omission**: Setting $s(j) \equiv +1$ creates systematic positive bias $\sum_{i \neq j} u_i v_j / k$.
3. **Unpadded Non-Power-of-Two Dimensions**: Applying FWHT directly when $d \neq 2^t$ corrupts orthogonality; [`SubsampledRandomizedHadamardTransform`](../randomized_nla.py) zero-pads inputs up to $2^{\lceil \log_2 d \rceil}$ before running `.fwht()`.
4. **Algorithm Recipe & Non-Asymptotic Budget**:
   - Draw $S \in \mathbb{R}^{k \times n}$ via Count-Sketch (if $A$ is sparse and $r \ll n$) or SRHT (if $A$ is dense).
   - Compute $SA$ and $Sb$ in $1$ pass; solve the small $k \times r$ system $\hat{x} = \arg\min_x \|SAx - Sb\|_2$.
   - *Concrete sizing*: For $N = 10^5$ points, $\varepsilon = 0.2$, $\delta = 0.01$, Gaussian JL uses $k = \lceil 8 \cdot 25 \cdot \ln(10^{10}/0.01) \rceil = 5{,}527$ dimensions—beneficial only when ambient $d \gg 5{,}527$.
5. **Python Implementation Walkthrough**:
   - `JohnsonLindenstrauss(input_dim, target_dim, seed)`: builds $\Pi_{ij} \sim \mathcal{N}(0, 1/k)$ and checks all $\binom{N}{2}$ pairs in `.verify_distance_preservation(vectors, eps)`.
   - `CountSketch(input_dim, sketch_size, seed)`: exposes `.sketch_vector(v)`, `.sketch_matrix(A)`, and `.estimate_inner_product(u, v)` in $O(\text{nnz})$ time.
   - `SubsampledRandomizedHadamardTransform(input_dim, target_dim, seed)`: executes iterative in-place `.fwht(vec)` and scaled row selection in `.transform(vec)`.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 02 Link**: [`streaming-algorithms-and-linear-sketches`](../../../../02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md) | [`metric-embeddings-bourgain-and-frt`](../../../../02-advanced-tda/metric-embeddings-bourgain-and-frt/README.md).
- **Verified References**: Johnson & Lindenstrauss (1984, DOI `10.1090/conm/026/737400`); Clarkson & Woodruff (2013, DOI `10.1145/2488608.2488620`); Woodruff (2014, DOI `10.1561/0400000060`); Larsen & Nelson (2017, DOI `10.1109/FOCS.2017.64`).
- **Mastery Check**:
  - [ ] Derive $(1 - 2\theta)^{-k/2}$ as the exact $\chi^2(k)$ MGF and choose optimal $\theta$ for both upper and lower JL tails.
  - [ ] Show exactly which cross-terms vanish under $2$-wise vs $4$-wise sign independence in Count-Sketch.
  - [ ] Prove via Hoeffding's inequality why $\frac{1}{\sqrt{d}}H_d D x$ bounds $\|z\|_\infty$ independently of input spike location.
  - [ ] Prove the OSE regression guarantee $\|A\hat{x}-b\|_2 \le \sqrt{\frac{1+\varepsilon}{1-\varepsilon}}\|Ax^*-b\|_2$ directly from $(1-\varepsilon)\|y\|_2^2 \le \|Sy\|_2^2 \le (1+\varepsilon)\|y\|_2^2$ on $\operatorname{col}([A\;\;b])$.
  - [ ] Compute when Gaussian JL becomes cheaper than exact coordinates and when `Sketch-and-Precondition` dominates `Sketch-and-Solve` ($\varepsilon < 10^{-3}$).
  - [ ] Run [`randomized_nla.py`](../randomized_nla.py) and verify pairwise distance bounds on $u, v$ for $d=100, k=50, \varepsilon=0.5$.
