# Randomized Numerical Linear Algebra — Pedagogical Hints (`hints.md`)

**Branch**: `03-beyond-tda/branches/15-randomized-numerical-linear-algebra`  
**Problem Set**: [`problems.md`](problems.md)

---

## Hints for Exercise 1: Johnson-Lindenstrauss Random Projection Distance Preservation
- **Tier 1 (Conceptual Clue)**: Each coordinate $y_i = \sum_{j=1}^d \Pi_{ij} x_j$ is a linear combination of independent Gaussians, hence $y_i$ is normally distributed with mean 0 and variance $\|x\|_2^2 / k$.
- **Tier 2 (Structural Clue)**: The sum $k \|\Pi x\|_2^2 / \|x\|_2^2 = \sum_{i=1}^k Z_i^2$ follows a chi-squared distribution with $k$ degrees of freedom $\chi^2(k)$, where $Z_i \sim \mathcal{N}(0, 1)$ are i.i.d. standard normals.
- **Tier 3 (Analytical Clue)**: Expected value $\mathbb{E}[\|\Pi x\|_2^2] = \|x\|_2^2$. The variance decays as $2/k$. Using standard chi-squared Chernoff concentration bounds, setting $k \ge 8 \varepsilon^{-2} \ln(2/\delta)$ guarantees distortion within $\pm \varepsilon$ with failure probability at most $\delta$.

---

## Hints for Exercise 2: Count-Sketch Streaming Operator
- **Tier 1 (Conceptual Clue)**: Expand the inner product of sketched vectors as $\langle S u, S v \rangle = \sum_{b=1}^k (S u)_b (S v)_b$.
- **Tier 2 (Structural Clue)**: Each coordinate $(S u)_b = \sum_{i: h(i)=b} s(i) u_i$. Multiply out $(S u)_b (S v)_b = \sum_{i, j: h(i)=h(j)=b} s(i) s(j) u_i v_j$.
- **Tier 3 (Analytical Clue)**: If $i \ne j$, $\mathbb{E}[s(i) s(j)] = 0$ by pairwise independence of the random signs. If $i = j$, $s(i)^2 = 1$. Summing over all buckets $b$ preserves only the diagonal terms $\sum_i u_i v_i = \langle u, v \rangle$, ensuring unbiasedness with variance bounded by $\frac{2}{k}\|u\|_2^2 \|v\|_2^2$.

---

## Hints for Exercise 3: Subsampled Randomized Hadamard Transform (SRHT) Fast Butterfly
- **Tier 1 (Conceptual Clue)**: The normalized Walsh-Hadamard transform $H_d$ spreads the energy of any coordinate-localized vector uniformly across all $d$ dimensions, eliminating spatial coherence.
- **Tier 2 (Structural Clue)**: The butterfly network operates in $\log_2 d$ stages. At stage $h$, pair element $j$ with $j + h$ and replace them with $(x+y)$ and $(x-y)$. Scaling by $1/\sqrt{d}$ preserves the Euclidean norm because $H_d$ is strictly orthonormal ($H_d^T H_d = I_d$).
- **Tier 3 (Analytical Clue)**: The diagonal Rademacher matrix $D$ randomizes phases, guaranteeing that with high probability, $\|H_d D x\|_\infty \le O(\sqrt{\log(d)/d}) \|x\|_2$. Uniformly subsampling $k$ rows with scaling factor $\sqrt{d/k}$ ensures $\mathbb{E}[\|\Pi x\|_2^2] = \frac{d}{k} \cdot k \cdot \frac{\|x\|_2^2}{d} = \|x\|_2^2$.

---

## Hints for Exercise 4: Randomized SVD via Randomized Range Finder (Halko-Martinsson-Tropp)
- **Tier 1 (Conceptual Clue)**: Instead of computing the SVD of the full $m \times n$ matrix $A$, project $A$ onto a low-dimensional random subspace of dimension $l = k + p$ that captures the dominant action of $A$.
- **Tier 2 (Structural Clue)**: Multiply $A$ by Gaussian test matrix $\Omega \in \mathbb{R}^{n \times l}$. Perform subspace power iterations $Y = (A A^T)^q A \Omega$ with QR orthonormalization at each step to amplify top singular values relative to the tail spectrum $\sigma_{k+1}, \dots$.
- **Tier 3 (Analytical Clue)**: Extract orthonormal basis $Q = \text{qr}(Y)$. Form the small $l \times n$ matrix $B = Q^T A$. Compute the compact SVD $B = \tilde{U} \Sigma V^T$, and reconstruct left singular vectors as $U = Q \tilde{U}$. The approximation error satisfies $\|A - Q Q^T A\|_2 \le (1 + \sqrt{k/p}) \sigma_{k+1}(A)$ with high probability.

---

## Hints for Exercise 5: Statistical Leverage Scores and Relative-Error CUR Matrix Decomposition
- **Tier 1 (Conceptual Clue)**: Statistical leverage scores measure how influential each column or row is in spanning the top-$k$ singular subspace. Columns with high leverage must be sampled with higher probability.
- **Tier 2 (Structural Clue)**: From thin SVD $A_k = U_k \Sigma_k V_k^T$, row $j$ of $V_k$ corresponds to column $j$ of $A$. The $j$-th leverage score is $\ell_j = \|(V_k)_{j, :}\|_2^2 = \sum_{r=1}^k V_{j, r}^2$.
- **Tier 3 (Analytical Clue)**: Summing over all $n$ columns: $\sum_{j=1}^n \ell_j = \sum_{r=1}^k \sum_{j=1}^n V_{j, r}^2 = \sum_{r=1}^k \|v_r\|_2^2 = \sum_{r=1}^k 1 = k$. Sampling columns according to probabilities $p_j = \ell_j / k$ satisfies matrix Chernoff concentration, guaranteeing relative-error bound $\|A - C C^+ A\|_F \le (1+\varepsilon)\|A - A_k\|_F$ with $c = O(k \log k / \varepsilon^2)$ columns.

---

## Hints for Exercise 6: Oblivious Subspace Embeddings (OSE) and Input-Sparsity Time Regression
- **Tier 1 (Conceptual Clue)**: An oblivious subspace embedding preserves the Euclidean norm of all vectors in a fixed low-dimensional subspace simultaneously, without needing to know the subspace in advance.
- **Tier 2 (Structural Clue)**: Apply the $(1\pm \varepsilon)$ isometry property $(1-\varepsilon)\|z\|_2 \le \|S z\|_2 \le (1+\varepsilon)\|z\|_2$ to $z = A \tilde{x} - b$ and $z^* = A x^* - b$, where both vectors lie in $\mathcal{W} = \text{span}(A, b)$. Chain the inequalities using the optimality of $\tilde{x}$ for the sketched system: $\|S(A \tilde{x} - b)\|_2 \le \|S(A x^* - b)\|_2$.
- **Tier 3 (Analytical Clue)**: Dividing by $(1-\varepsilon)$ yields $\|A \tilde{x} - b\|_2 \le \frac{1+\varepsilon}{1-\varepsilon} \|A x^* - b\|_2 \le (1 + 4\varepsilon) \|A x^* - b\|_2$. When $S$ is Count-Sketch with $k = O(d^2 / \varepsilon^2)$, $S A$ can be formed in $O(\text{nnz}(A))$ time by hashing each nonzero entry $A_{ij}$ into bucket $h(i)$ with sign $s(i)$, achieving input-sparsity runtime $O(\text{nnz}(A) + d^3/\varepsilon^2)$.

---

## Hints for Exercise 7: Communication Barriers and Lower Bounds for Distributed Low-Rank Approximation
- **Tier 1 (Conceptual Clue)**: In a distributed system, low-rank approximation requires agreeing on a global $k$-dimensional subspace. If each server has private data, can they find this subspace without communicating full matrices?
- **Tier 2 (Structural Clue)**: Use communication complexity: reduce from two-party Set Disjointness or Indexing where Alice holds a boolean matrix $M \in \{0, 1\}^{d \times k}$. Any protocol that approximates the top-$k$ subspace must transmit information proportional to the rank times dimension, yielding an $\Omega(d k)$ barrier per server and $\Omega(s \cdot d \cdot k)$ across $s$ servers.
- **Tier 3 (Analytical Clue)**: Because linear sketching is linear: $S A = \sum_{i=1}^s S A_i$ (or stacked row sketches). Each server independently computes $S A_i \in \mathbb{R}^{k' \times d}$ using identical random hash seeds, requiring zero server-to-server communication during sketching. Only the sketches (size $s \cdot k' \cdot d$ words) are sent to the coordinator, achieving communication $O(s \cdot d \cdot k / \varepsilon)$, which is optimal up to $1/\varepsilon$ factors.
