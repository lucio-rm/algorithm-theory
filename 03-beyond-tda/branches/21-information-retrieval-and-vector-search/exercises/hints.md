# Information Retrieval, Metric Indexing & Vector Search — Pedagogical Hints (`hints.md`)

**Branch**: `03-beyond-tda/branches/21-information-retrieval-and-vector-search`  
**Problem Set**: [`problems.md`](problems.md)

---

## Hints for Exercise 1: Okapi BM25 Term Saturation, Concavity, and Length Normalization
- **Tier 1 (Conceptual Clue)**: Rewrite the rational saturation fraction $\frac{x(k_1 + 1)}{x + K(d)}$ as $(k_1 + 1)\left(1 - \frac{K(d)}{x + K(d)}\right)$.
- **Tier 2 (Structural Clue)**: Differentiate $(1 - K/(x+K))$ twice with respect to $x \ge 0$ to obtain $s'(x) = \operatorname{IDF}(t)\frac{(k_1+1)K}{(x+K)^2} > 0$ and $s''(x) = -\operatorname{IDF}(t)\frac{2(k_1+1)K}{(x+K)^3} < 0$.
- **Tier 3 (Analytical Clue)**: For $N=4, \operatorname{df}=2$, $\operatorname{IDF}(t) = \ln(1 + 2.5/2.5) = \ln 2 \approx 0.69315$, and $K(d_2) = 1.2(0.25 + 0.75 \cdot 8/5) = 1.74$.

---

## Hints for Exercise 2: Charikar's SimHash Random Hyperplane LSH & Cosine Collision Law
- **Tier 1 (Conceptual Clue)**: A random hyperplane through the origin separates $u$ and $v$ iff its unit normal falls in one of the two angular wedges of width $\theta$ between $u^\perp$ and $v^\perp$.
- **Tier 2 (Structural Clue)**: In the 2D plane $\operatorname{span}(u, v)$, the projected Gaussian vector $r$ has uniformly distributed angle on $[0, 2\pi)$, giving disagreement probability $\frac{2\theta}{2\pi} = \frac{\theta}{\pi}$.
- **Tier 3 (Analytical Clue)**: Because the $k$ bits in a table are independent, single-table collision probability is $(1 - \theta/\pi)^k$, and across $L$ independent tables the probability of at least one collision is $1 - (1 - (1 - \theta/\pi)^k)^L$.

---

## Hints for Exercise 3: Broder's WAND (Weak AND) Pivot Pruning Invariant
- **Tier 1 (Conceptual Clue)**: Active cursors are sorted in ascending order of their current document ID: $c_0.\text{doc} \le c_1.\text{doc} \le \dots$.
- **Tier 2 (Structural Clue)**: Any document $d < d_{\text{piv}} = c_p.\text{doc}$ cannot appear in any posting list $i \ge p$ because list $i$ has already advanced to $c_i.\text{doc} \ge d_{\text{piv}} > d$.
- **Tier 3 (Analytical Clue)**: Therefore $\operatorname{BM25}(Q, d) \le \sum_{i < p} q_i U_{t_i} < \theta$ by minimality of pivot index $p$, proving no top-$k$ candidate is ever skipped.

---

## Hints for Exercise 4: Datar–Immorlica–Indyk–Mirrokni Euclidean $p$-Stable LSH (E2LSH)
- **Tier 1 (Conceptual Clue)**: For $a \sim \mathcal{N}(0, I_d)$, the 1D projection $\langle a, u - v \rangle$ is distributed as $c Z$ where $c = \|u - v\|_2$ and $Z \sim \mathcal{N}(0, 1)$.
- **Tier 2 (Structural Clue)**: Given $|c Z| = t < w$, a uniform shift $b \sim U[0, w)$ keeps both points in the same width-$w$ bucket with probability $1 - t/w$.
- **Tier 3 (Analytical Clue)**: Integrate $\int_0^{w/c} \frac{2}{\sqrt{2\pi}} e^{-z^2/2}(1 - \frac{c}{w}z)\,dz$ using $\int_0^r z e^{-z^2/2} dz = 1 - e^{-r^2/2}$.

---

## Hints for Exercise 5: Ding–Suel Block-Max WAND (BMW) & Block-Skip Mechanics
- **Tier 1 (Conceptual Clue)**: Standard WAND uses a single global maximum $U_t$ for the entire posting list, which can be artificially inflated by one short outlier document.
- **Tier 2 (Structural Clue)**: Block-Max WAND checks $\sum_{i=0}^{\text{last\_piv}} q_i U_{t_i, b(i, d_{\text{piv}})}$ using only the local blocks covering $d_{\text{piv}}$.
- **Tier 3 (Analytical Clue)**: Whenever this local sum is $< \theta$, no document up to the earliest block end $\min_{i \le \text{last\_piv}} \operatorname{maxdoc}(b_i)$ (or next cursor $c_{\text{last\_piv}+1}.\text{doc} - 1$) can reach $\theta$, allowing the cursor to leap past the entire block.

---

## Hints for Exercise 6: Product Quantization (PQ) & Asymmetric Distance Computation (ADC)
- **Tier 1 (Conceptual Clue)**: Orthogonal subspace decomposition splits $\|q - \hat{x}\|_2^2$ into the sum of $m$ squared norms over $d_{\text{sub}}$-dimensional subvectors.
- **Tier 2 (Structural Clue)**: Precompute $T[s][j] = \|q^{(s)} - C^{(s)}_j\|_2^2$ for all $s \in [m]$ and $j \in [K]$ in $O(dK)$ operations.
- **Tier 3 (Analytical Clue)**: For each database vector code $(c_0, \dots, c_{m-1})$, summing $\sum_{s=0}^{m-1} T[s][c_s]$ takes $m$ additions and equals $\|q - \hat{x}\|_2^2$ identically.

---

## Hints for Exercise 7: HNSW Skip-List Level Distribution & Memory Bound
- **Tier 1 (Conceptual Clue)**: For $U \sim \operatorname{Uniform}(0, 1]$, $-\ln(U)$ follows an $\operatorname{Exponential}(1)$ distribution.
- **Tier 2 (Structural Clue)**: $\mathbb{P}[\lfloor -\ln(U) / \ln M \rfloor \ge k] = \mathbb{P}[-\ln(U) \ge k \ln M] = \mathbb{P}[U \le M^{-k}] = M^{-k}$.
- **Tier 3 (Analytical Clue)**: Sum expected upper-layer memberships $\sum_{k=1}^\infty M^{-k} = \frac{1}{M - 1}$ and multiply by maximum degree $M$ (plus $2M$ at layer $0$).

---

## Hints for Exercise 8: Relative Neighborhood Graph (RNG) Diversity vs. Naive $k$-NN Disconnection
- **Tier 1 (Conceptual Clue)**: Inside a tight cluster $C_1$ of $6$ nodes, every intra-cluster distance is $\le 0.2$, whereas any node in $C_2$ is at distance $\approx 10.0$.
- **Tier 2 (Structural Clue)**: Naive $M=4$ nearest-neighbor selection fills all $4$ slots with nodes from $C_1$, creating zero edges between $C_1$ and $C_2$.
- **Tier 3 (Analytical Clue)**: Under RNG pruning (`l2_dist_sq(e, r) < l2_dist_sq(base, e)`), once one neighbor $r \in C_1$ is chosen, other intra-cluster points $e \in C_1$ lying closer to $r$ than to `base` are pruned, leaving degree budget for a node in $C_2$.

---

## Hints for Exercise 9: Indyk–Motwani LSH Amplification Theorem & Optimal $(k, L)$ Sizing
- **Tier 1 (Conceptual Clue)**: Choose $k$ so that a far point's per-table collision probability $p_2^k$ drops to $\le 1/n$.
- **Tier 2 (Structural Clue)**: Substitute $k = \log_{1/p_2} n$ into the near-point collision probability $p_1^k = p_1^{\ln n / \ln(1/p_2)} = n^{-\ln(1/p_1)/\ln(1/p_2)} = n^{-\rho}$.
- **Tier 3 (Analytical Clue)**: Using $L = \lceil p_1^{-k} \ln(1/\delta) \rceil = O(n^\rho \ln(1/\delta))$ independent tables bounds false negatives by $(1 - p_1^k)^L \le \delta$.

---

## Hints for Exercise 10: Vamana Two-Pass $\alpha$-RNG `RobustPrune` ($\alpha = 1.0$ vs. $\alpha > 1.0$)
- **Tier 1 (Conceptual Clue)**: On a 1D line $x_i = i$, for $p = 0$ and first neighbor $p^* = 1$, any $m \ge 2$ has $|1 - m| = m - 1$ and $|0 - m| = m$.
- **Tier 2 (Structural Clue)**: When $\alpha = 1.0$, $\alpha(m - 1) = m - 1 \le m$ always holds, so *every* $m \ge 2$ is occluded by $1$!
- **Tier 3 (Analytical Clue)**: When $\alpha = 2.0$, occlusion requires $2(m - p^*) \le m \iff m \le 2p^*$. Thus the first surviving point after $p^*$ is $m = 2p^* + 1$, generating the exponential sequence $1, 3, 7, 15, \dots, 2^k - 1$.

---

## Hints for Exercise 11: DiskANN Hybrid Architecture: In-RAM PQ Routing + SSD Full-Precision Reranking
- **Tier 1 (Conceptual Clue)**: During beam search with pool size $L_{\text{search}}$, at most $L_{\text{search}}$ nodes are popped and expanded.
- **Tier 2 (Structural Clue)**: Each expanded node's SSD page provides both its $R$ neighbor IDs (scored in RAM via PQ-ADC) and its exact float vector.
- **Tier 3 (Analytical Clue)**: Reranking the $\le L_{\text{search}}$ visited nodes using their exact vectors repairs local PQ quantization inversions among the top-$k$ candidates.

---

## Hints for Exercise 12: Subspace Correlation Trap & Orthogonal Pre-Rotation (OPQ / JL-PQ)
- **Tier 1 (Conceptual Clue)**: If all variance is in subspace $0$, subspaces $1..m-1$ encode only zeros while subspace $0$ is limited to $K$ centroids.
- **Tier 2 (Structural Clue)**: An orthogonal matrix $Q \in O(d)$ ($Q^T Q = I_d$) is an exact Euclidean isometry ($\|Qx - Qy\|_2 = \|x - y\|_2$) that mixes all $d$ coordinates evenly.
- **Tier 3 (Analytical Clue)**: Quantizing $Qx$ distributes the high-variance dimensions across all $m$ codebooks ($K^m$ effective product centroids), drastically reducing reconstruction MSE.

---

## Hints for Exercise 13: Orthogonal Vectors Hypothesis (OVH / SETH) Reduction to Exact High-Dimensional NN
- **Tier 1 (Conceptual Clue)**: Expand $\|a - \bar{b}\|_2^2 = \|a\|_2^2 + \|\bar{b}\|_2^2 - 2\langle a, \mathbf{1} - b \rangle$ for $a, b \in \{0, 1\}^d$.
- **Tier 2 (Structural Clue)**: Since $a_j \in \{0, 1\}$, $\|a\|_2^2 = \sum a_j = \langle a, \mathbf{1} \rangle = w$, so $\|a - \bar{b}\|_2^2 = \|\bar{b}\|_2^2 - w + 2\langle a, b \rangle$.
- **Tier 3 (Analytical Clue)**: Because $\langle a, b \rangle \ge 0$ for binary vectors, the minimum squared distance across $a \in A_w$ equals $\|\bar{b}\|_2^2 - w$ if and only if some $a \in A_w$ is orthogonal to $b$ ($\langle a, b \rangle = 0$).

---

## Hints for Exercise 14: Data-Independent vs. Data-Dependent LSH Exponents ($\rho = 1/c$ vs. $\rho = 1/(2c^2 - 1)$)
- **Tier 1 (Conceptual Clue)**: Random points on a high-dimensional unit sphere $S^{d-1}$ are nearly orthogonal, lying at Euclidean distance $\approx \sqrt{2}$ from one another.
- **Tier 2 (Structural Clue)**: Therefore on a sphere of radius $cr / \sqrt{2}$, far points at distance $\ge cr$ behave like orthogonal random vectors rather than worst-case antipodal points.
- **Tier 3 (Analytical Clue)**: Gaussian cap hashing on the sphere achieves collision exponent $\rho = \frac{1 - (r/\text{rad})^2/2 \dots}{...} \to \frac{1}{2c^2 - 1}$, strictly beating $1/c$ for all $c > 1$.

---

## Hints for Exercise 15: Indyk–Xu (2023) Worst-Case Proximity-Graph Guarantees vs. Fast-Build Local Minimum Traps
- **Tier 1 (Conceptual Clue)**: Under slow preprocessing, `robust_prune(u, P \ {u}, alpha)` inspects *every* point in the dataset, including the true nearest neighbor $p^*$.
- **Tier 2 (Structural Clue)**: Therefore $p^*$ can be excluded from $N_{\text{out}}(u)$ only if some kept neighbor $v \in N_{\text{out}}(u)$ satisfies $\alpha \|v - p^*\|_2 \le \|u - p^*\|_2$.
- **Tier 3 (Analytical Clue)**: Under fast preprocessing with small `L_build`, `greedy_search` during graph construction can miss distant cluster nodes entirely, so $p^*$ never enters the candidate pool passed to `robust_prune`.
